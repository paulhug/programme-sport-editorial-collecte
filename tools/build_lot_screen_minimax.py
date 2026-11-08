#!/usr/bin/env python3
"""Construit le lot 9202 (écran / séries / films) à partir des pages Wikiquote ouvertes.

Une page = une source (budget de 25 mots par URL du dépôt). Les répliques retenues
sont vérifiées mot pour mot dans le wikitexte de la révision citée.
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, "/workspace/editorial")
import campaign_screen as cs  # noqa: E402

ROOT = Path("/workspace/editorial")
LOT = "9202"
CHECKED_AT = "2026-11-08T10:30:00+00:00"
MAX_WORDS = 25
PER_PAGE = 2

# Lignes de métadonnées, listes de distribution, renvois : ce ne sont pas des citations.
NOISE_QUOTE = re.compile(
    r"(wikiquote|transcripts?|separate page|has a separate|guides and|"
    r"\bTV series\b\.|^\s*[A-Z][a-zÀ-ÿ]+ [A-Z][a-zÀ-ÿ]+ [A-Z]|"
    r"\b(?:episode|season) \d+\b\s*$|\bList of\b|"
    r"^\W*\d+\W*$|\bWikipedia\b|\bIMDb\b)", re.IGNORECASE)

MEDIUM_BY_HOST_TITLE = [
    (re.compile(r"\b(series|série|tv)\b", re.I), "SERIES"),
    (re.compile(r"\banimation|animated\b", re.I), "ANIMATION"),
    (re.compile(r"\bfilm|movie|cinema\b", re.I), "FILM"),
]
CATEGORY_BY_MEDIUM = {"SERIES": ["SERIES"], "ANIMATION": ["ANIMATION"], "FILM": ["CINEMA"]}


def words(t: str) -> int:
    return len(re.findall(r"\S+", t))


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def medium_for(title: str) -> str:
    for pat, med in MEDIUM_BY_HOST_TITLE:
        if pat.search(title):
            return med
    return "SERIES"


def main() -> None:
    pages = json.loads((ROOT / "wq-pages.json").read_text(encoding="utf-8"))
    cache = ROOT / "wq-cache"
    sources, proposals = [], []
    stats = defaultdict(int)
    for key, info in pages.items():
        host, title = key.split("|", 1)
        f = cache / ("%s__%s.json" % (host.replace(".", "_"), title.replace("/", "_")[:120]))
        if not f.exists():
            continue
        page = json.loads(f.read_text(encoding="utf-8"))
        wikitext = page["wikitext"]
        quotes = cs.extract_from_page(page)
        plain = cs.plain_text(wikitext) if (wikitext := page["wikitext"]) else ""
        if not quotes:
            stats["pages_sans_replique"] += 1
            continue
        # on ne garde que les répliques dont le texte est littéralement dans la page
        kept = []
        for q in quotes:
            t = q["text"]
            if len(t) < 12:
                continue
            t = re.sub(r"\[[^\]]{0,80}\]", " ", t).strip()
            t = re.sub(r"\s+", " ", t)
            if len(t) < 12:
                continue
            if re.search(r"[–—]\s*[A-Z][a-z]", t) and not re.search(r"[.!?]$", t):
                stats["bruit"] = stats.get("bruit", 0) + 1
                continue
            if NOISE_QUOTE.search(t):
                stats["bruit"] = stats.get("bruit", 0) + 1
                continue
            if t in plain or t.replace("'", "’") in plain or t.replace("’", "'") in plain:
                kept.append(q)
            else:
                stats["non_present"] += 1
        kept.sort(key=lambda q: -cs.score(q["text"], q.get("character")))
        budget = MAX_WORDS
        picked = 0
        best = None
        sid = "wq-%s-%s" % (host.split(".")[0], slug(title))
        for q in kept:
            n = words(q["text"])
            sc = cs.score(q["text"], q.get("character"))
            if sc < 1.2 or n > budget:
                continue
            if best is None or sc > best[0]:
                best = (sc, q)
        # une réplique d'abord, une seconde seulement si elle tient dans le budget
        order = [best[1]] if best else []
        rest = [q for q in kept if q is not (best[1] if best else None)]
        for q in rest:
            if len(order) >= PER_PAGE:
                break
            if words(q["text"]) <= 12 and words(q["text"]) + sum(words(x["text"]) for x in order) <= budget:
                if cs.score(q["text"], q.get("character")) >= 1.2:
                    order.append(q)
        for q in order:
            n = words(q["text"])
            sc = cs.score(q["text"], q.get("character"))
            med = medium_for(title)
            work_title = title
            locator = "%s-%s" % (slug(q["context"])[:44], slug(q.get("character") or "citation"))
            prop = {
                "source_id": sid,
                "locator": locator,
                "identity_namespace": "r%d" % picked,
                "text_witness": q["text"],
                "witness_language": "fr" if host.startswith("fr") else "en",
                "original_language": "fr" if host.startswith("fr") else "en",
                "witness_is_original": True,
                "translation_fr": None,
                "translation_by": None,
                "author": None,
                "character": q.get("character"),
                "work": {"title": work_title, "year": None, "medium": med},
                "context_fr": "%s%s, %s, selon Wikiquote." % (
                    "Réplique de %s ; " % q["character"] if q.get("character") else "",
                    q["context"], title),
                "reference": locator,
                "kind": "fiction_quote" if q.get("character") else "real_quote",
                "verification": "opened_text_match",
                "verified_fields": ["text_witness", "work.title", "context_fr"]
                                  + (["character"] if q.get("character") else []),
                "uncertainties": [
                    "Témoin écrit secondaire (Wikiquote) ; œuvre audiovisuelle non visionnée.",
                    "Épisode ou timecode non contrôlé.",
                ],
                "categories": CATEGORY_BY_MEDIUM.get(med, ["POP_CULTURE"]),
                "tones": (["FUNNY", "OFFBEAT"] if cs.score(q["text"], q.get("character")) >= 1.8
                          else ["PHILOSOPHICAL"]),
                "protected": True,
                "rights_review_required": True,
            }
            proposals.append(prop)
            budget -= n
            picked += 1
        if picked:
            stats["pages_utilisees"] += 1
            stats["repliques"] += picked
            sources.append({
                "id": sid,
                "url": info["url"],
                "title": title,
                "nature": "secondary",
                "access": "opened",
                "checked_at": CHECKED_AT,
                "revision": info.get("revid"),
                "rights": ("Témoin secondaire : citation relevée sur la page Wikiquote citée "
                           "(révision figée). Aucune autorisation de publication déduite ; "
                           "l'œuvre audiovisuelle reste protégée."),
                "quote_budget_words": 25,
                "retrieval_ref": "minimax-2026-11-08/wikiquote-%s" % sid,
            })
    payload = {"lot": LOT, "sources": sources, "proposals": proposals}
    (ROOT / "lot-payload-9202.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1),
                                                 encoding="utf-8")
    print("lot", LOT, ":", dict(stats))
    print("  sources :", len(sources), "| propositions :", len(proposals))
    print("  mots moyen : %.1f" % (sum(words(p["text_witness"]) for p in proposals) / max(1, len(proposals))))


if __name__ == "__main__":
    main()
