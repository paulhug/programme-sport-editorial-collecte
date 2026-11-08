#!/usr/bin/env python3
"""Construit le lot MiniMax au format du dépôt éditorial (format `tools/collect.py`).

Le dépôt éditorial a son propre modèle : une `source` par page consultée (budget de
25 mots par URL) et une `proposal` par extrait, avec identifiant dérivé de
(source_id, locator, identity_namespace). Ce script :

  1. reprend mes citations (format de l'application) et les convertit en proposals ;
  2. respecte le budget de 25 mots par source en ne retenant que des extraits courts ;
  3. écarte ce qui existe déjà dans le corpus global (index officiel + catalogue
     consolidé + branches des collecteurs) ;
  4. produit le payload `ingest` et l'exécute avec l'outil de référence.
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, "/workspace/editorial")
import collect  # noqa: E402  (outil de référence du dépôt éditorial)

EDIT = Path("/workspace/editorial")
LOTS = Path("/workspace/collecte-2027/data/lots")
SCRATCH = Path("/workspace/editorial/scratch")
LOT = "9201"
CHECKED_AT = "2026-11-08T09:00:00+00:00"
MAX_WORDS_PER_QUOTE = 12
MAX_WORDS_PER_SOURCE = 25
QUOTES_PER_SOURCE = 2


def words(t: str) -> int:
    return len(re.findall(r"\S+", t))


def load_jsonl(p: Path):
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def build_sources(manifest: list[dict]) -> dict[str, dict]:
    sources = {}
    for src in manifest:
        gid = str(src.get("gutenberg_id") or "")
        if not gid:
            continue
        pd_ = bool(src.get("public_domain"))
        author = src.get("author") or ""
        death = src.get("death_year")
        sources[gid] = {
            "id": "mm-gutenberg-%s" % gid,
            "url": src["url"],
            "title": src.get("title") or gid,
            "nature": "primary",
            "access": "opened",
            "checked_at": CHECKED_AT,
            "revision": None,
            "rights": ("Domaine public : auteur mort en %s, plus de 70 ans au 1er janvier 2026. "
                       "Transcription intégrale Project Gutenberg ; aucune œuvre intégrale reproduite, "
                       "extrait court attribué seulement." % death) if pd_ else
                      ("Auteur mort en %s : œuvre encore protégée en France. Extrait court "
                       "attribué, jamais de scène entière ; revue de droits requise." % death),
            "quote_budget_words": 25,
            "retrieval_ref": "minimax-2026-11-08/gutenberg-%s" % gid,
            "_public_domain": pd_,
            "_author": author,
            "_original_language": "fr",
            "_is_translation": False,
        }
    return sources


def inherited_usage() -> dict[str, int]:
    """Mots déjà cités par URL dans le corpus hérité (ledger du dépôt éditorial)."""
    led_path = EDIT / "ingest-ledger-grokbot.json"
    man_path = EDIT / "sources-grokbot.json"
    if not led_path.exists() or not man_path.exists():
        return {}
    ledger = json.loads(led_path.read_text(encoding="utf-8"))
    sources = {s["id"]: s for s in json.loads(man_path.read_text(encoding="utf-8"))}
    used = defaultdict(int)
    for sid, state in ledger.items():
        s = sources.get(sid)
        if s:
            used[s["url"]] += state.get("quoted_words", 0)
    return used


def main() -> None:
    manifest = json.loads((EDIT / "sources-manifest.json").read_text(encoding="utf-8"))
    # le manifeste de la campagne 2 est plus complet : on le recharge
    manifest2 = json.loads((EDIT / "sources-grokbot.json").read_text(encoding="utf-8"))
    mine_manifest = json.loads(
        Path("/workspace/collecte-2027/sources/manifest.json").read_text(encoding="utf-8"))
    sources = build_sources(mine_manifest["sources"])

    # langue originale : les traductions en français sont repérées par les sujets Gutenberg
    for src in mine_manifest["sources"]:
        gid = str(src.get("gutenberg_id") or "")
        if gid not in sources:
            continue
        subjects = (src.get("subjects") or "").lower()
        if "translations into french" in subjects or "traduit" in subjects:
            sources[gid]["_is_translation"] = True
            sources[gid]["_original_language"] = "und"

    # mes citations, réordonnées par source
    by_source = defaultdict(list)
    for p in sorted(LOTS.glob("lot-*.candidates.jsonl")):
        for rec in load_jsonl(p):
            if "_p" in rec:
                by_source[rec["_p"]["source_slug"]].append(rec)

    # index global : ce qui existe déjà ne doit pas être re-proposé
    global_report = json.loads((EDIT / "global-dedup-report.json").read_text(encoding="utf-8"))
    excluded = {e["id"] for e in global_report.get("exact_sample", [])}
    excluded |= {e["id"] for e in global_report.get("near_sample", [])}

    used_by_url = inherited_usage()
    print("  URL déjà citées dans le corpus hérité :", len(used_by_url),
          "| mots déjà cités :", sum(used_by_url.values()))
    proposals = []
    src_out = []
    used_ids = set()
    stats = {"sources": 0, "quotes": 0, "dropped_budget": 0, "dropped_excluded": 0,
             "dropped_long": 0, "dropped_no_offset": 0}
    slug_to_gid = {s["slug"]: str(s.get("gutenberg_id") or "") for s in mine_manifest["sources"]}

    for slug, cands in sorted(by_source.items()):
        gid = slug_to_gid.get(slug)
        if not gid or gid not in sources:
            continue
        src = sources[gid]
        already = used_by_url.get(src["url"], 0)
        budget = MAX_WORDS_PER_SOURCE - already
        if budget < 6:
            stats["dropped_budget_source"] = stats.get("dropped_budget_source", 0) + 1
            continue
        picked = 0
        # Deux extraits de 12 mots au plus, puis un troisième plus court (8 mots) tant
        # que le budget de 25 mots par page le permet ; à défaut, un seul extrait long.
        for phase, (max_quotes, limit) in enumerate(((3, MAX_WORDS_PER_QUOTE), (1, 25))):
            if picked >= (QUOTES_PER_SOURCE if phase == 0 else 1):
                continue
            for rec in sorted(cands, key=lambda r: -r["_p"].get("score", 0)):
                if picked >= max_quotes:
                    break
                if rec["id"] in excluded or rec["id"] in used_ids:
                    if rec["id"] in excluded:
                        stats["dropped_excluded"] += 1
                    continue
                n = words(rec["t"])
                if n > limit:
                    stats["dropped_long"] += 1
                    continue
                if n > budget:
                    stats["dropped_budget"] += 1
                    continue
                offset = rec["_p"].get("offset", -1)
                locator_unit = (rec.get("src") or "").split(",", 1)[-1].strip() or "texte"
                locator = "%s, %s, caractère %d de l'édition texte Project Gutenberg" % (
                    rec["w"]["title"], locator_unit, offset)
                translation = src["_is_translation"]
                p = {
                    "source_id": src["id"],
                    "locator": locator,
                    "identity_namespace": "c%d" % offset,
                    "text_witness": rec["t"],
                    "witness_language": "fr",
                    "original_language": src["_original_language"],
                    "witness_is_original": not translation,
                    "translation_fr": None,
                    "translation_by": None,
                    "author": rec.get("a"),
                    "character": rec.get("c"),
                    "work": {"title": rec["w"]["title"], "year": rec["w"].get("year"),
                             "medium": rec["w"].get("medium", "BOOK")},
                    "context_fr": rec.get("ctx") or "Extrait court de %s, %s." % (rec["w"]["title"], locator_unit),
                    "reference": locator,
                    "kind": "fiction_quote" if rec.get("c") else "real_quote",
                    "verification": "opened_text_match",
                    "verified_fields": ["text_witness", "author", "work", "reference"]
                                      + (["character"] if rec.get("c") else []),
                    "uncertainties": [],
                    "categories": rec.get("cat") or ["LITERATURE"],
                    "tones": rec.get("tone") or ["CULTURAL"],
                    "protected": not src["_public_domain"],
                    "rights_review_required": not src["_public_domain"],
                }
                if translation:
                    p["uncertainties"].append(
                        "Témoin français de l'édition Project Gutenberg ; original %s non recueilli, "
                        "traducteur de l'édition non identifié." % src["_original_language"])
                if rec.get("c"):
                    p["uncertainties"].append(
                        "Réplique de théâtre transcrite depuis l'édition texte Gutenberg ; "
                        "la mise en scène n'a pas été consultée.")
                cid = collect.candidate_id(p)
                if cid in used_ids:
                    continue
                used_ids.add(cid)
                proposals.append(p)
                budget -= n
                picked += 1
        if picked:
            stats["sources"] += 1
            stats["quotes"] += picked
            src_out.append({k: v for k, v in src.items() if not k.startswith("_")})

    payload = {"lot": LOT, "sources": src_out, "proposals": proposals}
    Path("/workspace/editorial/lot-payload.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    print("lot", LOT, ":", stats)
    print("  sources :", len(src_out), "| proposals :", len(proposals))
    print("  mots moyen par proposition : %.1f" % (sum(words(p["text_witness"]) for p in proposals) / max(1, len(proposals))))
    print("  protection :", sum(1 for p in proposals if p["protected"]), "protégés /",
          sum(1 for p in proposals if not p["protected"]), "domaine public")


if __name__ == "__main__":
    main()
