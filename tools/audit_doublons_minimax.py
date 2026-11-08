#!/usr/bin/env python3
"""Audit transversal des doublons de la réserve culturelle.

Sources de vérité croisées :
  - index officiel de l'application (`reference/official-index.json`) : empreintes seules ;
  - catalogue consolidé (`consolidation/catalogue/citations-consolidees.jsonl`) : 8 443 fiches
    (Claude, Work 2, Grok classique, Grok Bot 2), avec original, traduction et grappe ;
  - `data/candidates.jsonl` de `main`, `grok`, `grokbot`, `mistral-audit` : ce qui a été
    produit après l'instantané de consolidation, en particulier les lots 9012-9169 de
    Grok Bot 2 ;
  - mes propres lots déposés.

Relations recherchées :
  1. `doublon_exact`        : texte identique après normalisation ;
  2. `extrait_raccourci`    : l'un des textes est un fragment contiguous de l'autre ;
  3. `variante_transcription`: recouvrement lexical élevé, texte différent ;
  4. `attribution_differente`: texte identique, auteur / personnage / œuvre différents ;
  5. `traduction_equivalente`: même réplique, texte d'un côté et traduction de l'autre.

Aucune fiche n'est supprimée : le produit de l'audit est un **registre** de
rapprochements, avec un niveau de certitude (« certain » ou « à valider »).
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

EDIT = Path("/workspace/editorial")
OUT = EDIT / "audit"


# --------------------------------------------------------------------------- normalisation

def normalize(text: str) -> str:
    """Même normalisation que `tools/collect.py` du dépôt éditorial."""
    s = unicodedata.normalize("NFKD", text).lower()
    return "".join(c for c in s if c.isalnum() and not unicodedata.combining(c))


def grams(text: str, n: int = 12) -> frozenset[str]:
    import hashlib
    s = normalize(text)
    return frozenset(hashlib.sha1(s[i:i + n].encode()).hexdigest()[:16]
                     for i in range(max(0, len(s) - n + 1)))


def words_of(text: str) -> list[str]:
    """Découpage en mots : la normalisation du dépôt efface les espaces (empreinte),
    elle ne convient donc pas à une similarité lexicale."""
    s = unicodedata.normalize("NFKD", text).lower()
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", s)


def tokens(text: str) -> list[str]:
    return words_of(text)


def dice(a: frozenset[str], b: frozenset[str]) -> float:
    if not a or not b:
        return 0.0
    return 2 * len(a & b) / (len(a) + len(b))


# --------------------------------------------------------------------------- corpus

class Entry:
    __slots__ = ("eid", "corpus", "text", "norm", "grams", "tokens", "author", "character",
                 "work", "locator", "source_url", "translation_fr", "text_original",
                 "witness_language", "original_language", "kind", "cluster", "grade", "lot")

    def __init__(self, eid, corpus, text, **kw):
        self.eid = eid
        self.corpus = corpus
        self.text = text or ""
        self.norm = normalize(self.text)
        self.grams = grams(self.text)
        self.tokens = frozenset(tokens(self.text))
        for k in self.__slots__[6:]:
            setattr(self, k, kw.get(k))

    def ref(self) -> dict:
        return {"id": self.eid, "corpus": self.corpus, "work": self.work,
                "author": self.author, "character": self.character, "locator": self.locator,
                "source_url": self.source_url, "lot": self.lot, "grade": self.grade}


def load_official() -> tuple[dict[str, list[dict]], list[Entry]]:
    """Index officiel : empreintes seules, sans le texte."""
    path = EDIT / "official-index-main.json"
    if not path.exists():
        return {}, []
    data = json.loads(path.read_text(encoding="utf-8"))
    by_sha = defaultdict(list)
    entries = []
    for row in data.get("rows", []):
        for fp in row.get("fingerprints", []):
            by_sha[fp["sha256"]].append({"id": row["id"], "work": row.get("work"),
                                         "corpus": "official-index",
                                         "branch": data.get("branch"), "commit": data.get("commit")})
    return by_sha, entries


def load_jsonl(path: Path, corpus: str) -> list[Entry]:
    out = []
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        text = r.get("text_witness") or r.get("text") or r.get("t")
        if not text:
            continue
        work = r.get("work") or {}
        if not isinstance(work, dict):
            work = {"title": str(work)}
        proof = r.get("proof") or {}
        source = r.get("source") or {}
        out.append(Entry(
            r.get("id") or r.get("consolidation_id") or "", corpus, text,
            author=r.get("author"), character=r.get("character"),
            work=work.get("title"), locator=r.get("locator") or r.get("reference"),
            source_url=proof.get("url") or source.get("url") or (r.get("source_url") if isinstance(r.get("source_url"), str) else None),
            translation_fr=r.get("translation_fr"), text_original=r.get("text_original"),
            witness_language=r.get("witness_language"), original_language=r.get("original_language"),
            kind=r.get("kind"), cluster=r.get("cluster_id"),
            grade=r.get("documentary_grade") or r.get("grade"), lot=r.get("lot"),
        ))
    return out


def build_corpus() -> tuple[list[Entry], dict]:
    entries: list[Entry] = []
    official_by_sha, _ = load_official()
    corpora = [
        ("consolidation", EDIT / "consol-catalogue.jsonl"),
        ("grokbot", EDIT / "candidates-grokbot.jsonl"),
        ("grok", EDIT / "candidates-grok.json"),
        ("work2", EDIT / "candidates-main.jsonl"),
        ("mistral-audit", EDIT / "candidates-mistral.json"),
        ("minimax", EDIT / "scratch/data/candidates.jsonl"),
    ]
    for corpus, path in corpora:
        got = load_jsonl(path, corpus)
        entries.extend(got)
        print("  %-14s %6d fiches" % (corpus, len(got)))
    return entries, official_by_sha


# --------------------------------------------------------------------------- audit

def audit(entries: list[Entry], official_by_sha: dict) -> list[dict]:
    registry: list[dict] = []
    seen_pairs = set()

    def add(relation, a: Entry, b: Entry, similarity: float, reason: str, certain: bool,
            extra: dict | None = None):
        key = (relation, a.eid, b.eid) if a.eid <= b.eid else (relation, b.eid, a.eid)
        if key in seen_pairs:
            return
        seen_pairs.add(key)
        row = {
            "relation": relation,
            "certitude": "certain" if certain else "a_valider",
            "similarite": round(similarity, 3),
            "motif": reason,
            "fiche_a": a.ref(),
            "fiche_b": b.ref(),
            "action_proposee": ("conserver les deux, proposition de fusion documentaire "
                                "à valider par un relecteur" if certain else
                                "aucune action automatique ; rapprochement à arbitrer"),
        }
        if extra:
            row.update(extra)
        registry.append(row)

    # --- 1. doublons exacts (empreinte SHA-256 du texte normalisé)
    by_sha = defaultdict(list)
    for e in entries:
        if e.norm:
            by_sha[hash_text(e.text)].append(e)
    exact_groups = 0
    for sha, group in by_sha.items():
        if len(group) < 2:
            continue
        exact_groups += 1
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a, b = group[i], group[j]
                # 4. attribution différente ?
                same_attrib = (a.author or "") == (b.author or "") and \
                              (a.character or "") == (b.character or "") and \
                              (a.work or "") == (b.work or "")
                relation = "attribution_differente" if not same_attrib else "doublon_exact"
                reason = ("texte identique après normalisation" if same_attrib else
                          "texte identique, mais auteur, personnage ou œuvre différents")
                add(relation, a, b, 1.0, reason, True)

    # --- doublons avec l'index officiel (empreintes seules)
    for sha, group in by_sha.items():
        refs = official_by_sha.get(sha)
        if not refs:
            continue
        for e in group:
            for ref in refs:
                registry.append({
                    "relation": "doublon_index_officiel",
                    "certitude": "certain",
                    "similarite": 1.0,
                    "motif": "empreinte identique à une fiche de l'index officiel de l'application",
                    "fiche_a": e.ref(),
                    "fiche_b": {"id": ref["id"], "corpus": "official-index", "work": ref.get("work"),
                                "branch": ref.get("branch"), "commit": ref.get("commit")},
                    "action_proposee": "conserver les deux ; l'index officiel est la référence applicative",
                })

    # --- 2/3. fragments et variantes (index inversé de grams)
    postings = defaultdict(set)
    for i, e in enumerate(entries):
        if not e.norm:
            continue
        for g in e.grams:
            postings[g].add(i)
    candidates = defaultdict(set)
    for e in entries:
        hits = set()
        for g in e.grams:
            hits |= postings.get(g, set())
        candidates[id(e)] = hits
    compared = 0
    for e in entries:
        if not e.norm or len(e.norm) < 25:
            continue
        for j in candidates[id(e)]:
            if j == id(e):
                continue
            o = entries[j]
            if not o.norm or o.norm == e.norm:
                continue
            # fragment contiguous : l'un est contenu dans l'autre
            short, long = (e, o) if len(e.norm) <= len(o.norm) else (o, e)
            if len(short.norm) >= 25 and short.norm in long.norm and \
                    len(short.tokens) >= 5 and len(short.norm) / len(long.norm) >= 0.4:
                add("extrait_raccourci", short, long, len(short.norm) / len(long.norm),
                    "le texte le plus court est un fragment contiguous du plus long", True)
                continue
            sim = dice(e.tokens, o.tokens)
            if sim < 0.85:
                import difflib
                r = difflib.SequenceMatcher(None, e.norm, o.norm).ratio()
                if r >= 0.90:
                    sim = r
            if sim >= 0.85:
                compared += 1
                add("variante_transcription", e, o, sim,
                    "recouvrement lexical de %.2f : même réplique, formulation ou ponctuation différente" % sim,
                    False)
    print("  variantes détectées :", compared)

    # --- 5. traductions équivalentes : le texte d'une fiche vaut la traduction d'une autre
    by_text = defaultdict(list)
    for e in entries:
        orig = e.text_original
        if isinstance(orig, dict):
            orig = None
        for variant, role in ((e.text, "témoin"), (e.translation_fr, "traduction"),
                               (orig, "original")):
            if isinstance(variant, str) and variant.strip():
                by_text[normalize(variant)].append((e, role))
    translation_pairs = 0
    for norm_text, items in by_text.items():
        if len(items) < 2:
            continue
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                (a, role_a), (b, role_b) = items[i], items[j]
                if a is b:
                    continue
                if role_a == role_b == "témoin":
                    continue
                la = a.witness_language or (a.original_language if role_a == "original" else None)
                lb = b.witness_language or (b.original_language if role_b == "original" else None)
                if la and lb and la == lb and role_a != "original" and role_b != "original":
                    continue
                translation_pairs += 1
                add("traduction_equivalente", a, b, 1.0,
                    "le %s de l'une correspond au %s de l'autre : même réplique dans deux langues"
                    % (role_a, role_b), False,
                    {"langues": [la, lb]})
    print("  paires de traduction :", translation_pairs)
    return registry


def hash_text(text: str) -> str:
    import hashlib
    return hashlib.sha256(normalize(text).encode()).hexdigest()


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    print("chargement des corpus…")
    entries, official = build_corpus()
    print("total de fiches indexées :", len(entries))
    print("audit…")
    registry = audit(entries, official)
    with (OUT / "registre-doublons.jsonl").open("w", encoding="utf-8") as fh:
        for row in registry:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    with (OUT / "registre-doublons.tsv").open("w", encoding="utf-8") as fh:
        fh.write("relation\tcertitude\tsimilarite\tcorpus_a\tid_a\tcorpus_b\tid_b\tmotif\n")
        for row in registry:
            fh.write("\t".join([
                row["relation"], row["certitude"], str(row["similarite"]),
                row["fiche_a"]["corpus"] or "", row["fiche_a"]["id"] or "",
                row["fiche_b"]["corpus"] or "", row["fiche_b"]["id"] or "",
                (row["motif"] or "").replace("\t", " "),
            ]) + "\n")
    summary = {
        "fiches_indexees": len(entries),
        "corpus": {c: sum(1 for e in entries if e.corpus == c) for c in sorted({e.corpus for e in entries})},
        "rapprochements": len(registry),
        "par_relation": dict(Counter(r["relation"] for r in registry)),
        "par_certitude": dict(Counter(r["certitude"] for r in registry)),
        "par_couple_de_corpus": dict(Counter(
            "%s↔%s" % tuple(sorted((r["fiche_a"]["corpus"] or "?", r["fiche_b"]["corpus"] or "?")))
            for r in registry).most_common(20)),
        "principe": ("Aucune suppression automatique : les originaux sont préservés et le "
                     "registre propose des rapprochements à valider."),
    }
    (OUT / "audit-resume.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1),
                                            encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "principe"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
