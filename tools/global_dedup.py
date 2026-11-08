#!/usr/bin/env python3
"""Index anti-doublons global du dépôt éditorial + mes citations.

Réutilise la sémantique exacte de `tools/collect.py` du dépôt éditorial
(normalisation, empreinte, index inversé de grams, seuil de voisin 0,65) afin que
les décisions soient compatibles avec celles de l'outil de référence.

Corpus indexés :
  - `reference/official-index.json`      : corpus déjà intégré à l'application (3 374 fiches)
  - `consolidation/export/citations.jsonl`: catalogue consolidé (8 443 fiches)
  - `data/candidates.jsonl` de main / grok / grokbot / mistral-audit
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import collect  # noqa: E402  (l'outil de référence du dépôt éditorial)

EDIT = Path("/workspace/editorial")
MINE = Path("/workspace/collecte-2027/data/lots")


def load_jsonl(path: Path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def build_index():
    """Renvoie (par sha256 -> info, index de grams)."""
    by_sha = {}
    grams = defaultdict(set)
    rows = []

    def add(text, meta):
        if not text:
            return
        fp = collect.fingerprint(text)
        sha = fp["sha256"]
        if sha in by_sha:
            return
        pos = len(rows)
        rows.append((sha, meta, fp["length"], frozenset(fp["grams"])))
        by_sha[sha] = meta
        for g in fp["grams"]:
            grams[g].add(pos)

    oi = json.loads((EDIT / "official-index-main.json").read_text(encoding="utf-8"))
    for r in oi["rows"]:
        for fp in r["fingerprints"]:
            meta = {"corpus": "official-index", "id": r["id"], "work": r.get("work"),
                    "branch": oi.get("branch"), "sha": oi.get("commit"), "text": None}
            sha = fp["sha256"]
            if sha not in by_sha:
                pos = len(rows)
                rows.append((sha, meta, fp["length"], frozenset(fp["grams"])))
                by_sha[sha] = meta
                for g in fp["grams"]:
                    grams[g].add(pos)

    sources = [
        ("consolidation", EDIT / "consol-export-citations.jsonl", "text_witness"),
        ("grokbot", EDIT / "candidates-grokbot.jsonl", "text_witness"),
        ("grok", EDIT / "candidates-grok.json", "text_witness"),
        ("work2", EDIT / "candidates-main.jsonl", "text_witness"),
        ("mistral-audit", EDIT / "candidates-mistral.json", "text_witness"),
    ]
    for corpus, path, field in sources:
        for rec in load_jsonl(path):
            text = rec.get(field)
            if not text:
                continue
            add(text, {"corpus": corpus, "id": rec.get("id"), "work": (rec.get("work") or {}).get("title")
                       if isinstance(rec.get("work"), dict) else rec.get("work_title"),
                       "branch": rec.get("source_branch"), "sha": rec.get("source_commit"),
                       "lot": rec.get("lot")})
    return by_sha, grams, rows


def neighbours(grams, rows, probe_fp, threshold=0.65):
    postings = [grams.get(g, set()) for g in probe_fp["grams"]]
    if not postings:
        return []
    postings.sort(key=len)
    possible = set(postings[0])
    for p in postings[1:]:
        possible &= p
        if not possible:
            break
    out = []
    for pos in possible:
        sha, meta, length, _ = rows[pos]
        if probe_fp["length"] > length:
            continue
        gset = rows[pos][3]
        pset = set(probe_fp["grams"])
        overlap = len(gset & pset)
        sim = overlap / max(1, min(len(gset), len(pset)))
        if sim >= threshold:
            out.append((round(sim, 3), meta))
    out.sort(reverse=True, key=lambda x: x[0])
    return out


def main() -> None:
    print("construction de l'index global…")
    by_sha, grams, rows = build_index()
    print("  textes indexés :", len(by_sha))
    print("  par corpus :", dict(Counter(m["corpus"] for _, m, _, _ in rows)))

    mine = []
    for p in sorted(MINE.glob("lot-*.app.jsonl")):
        for rec in load_jsonl(p):
            mine.append(rec)
    print("  mes citations :", len(mine))

    exact, near, fresh = [], [], []
    for rec in mine:
        fp = collect.fingerprint(rec["t"])
        if fp["sha256"] in by_sha:
            exact.append((rec, by_sha[fp["sha256"]]))
            continue
        nb = neighbours(grams, rows, fp)
        if nb:
            near.append((rec, nb[0][1], nb[0][0]))
        else:
            fresh.append(rec)
    print("\nrésultat du contrôle global :")
    print("  doublons exacts  :", len(exact))
    print("  voisins à revoir :", len(near))
    print("  réellement neuves :", len(fresh))

    Path("/workspace/editorial/global-dedup-report.json").write_text(json.dumps({
        "indexed_texts": len(by_sha),
        "my_candidates": len(mine),
        "exact_duplicates": len(exact),
        "near_neighbours": len(near),
        "new": len(fresh),
        "exact_sample": [{"id": r["id"], "text": r["t"][:80], "match": m} for r, m in exact[:40]],
        "near_sample": [{"id": r["id"], "text": r["t"][:80], "sim": s, "match": m} for r, m, s in near[:40]],
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    # corpus global exporté, pour l'outil de référence
    with open("/workspace/editorial/global-texts.jsonl", "w", encoding="utf-8") as fh:
        for sha, meta, length, gset in rows:
            fh.write(json.dumps({"sha256": sha, "corpus": meta["corpus"], "id": meta["id"],
                                 "work": meta.get("work"), "length": length},
                                ensure_ascii=False) + "\n")
    with open("/workspace/editorial/my-fresh.jsonl", "w", encoding="utf-8") as fh:
        for rec in fresh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("  export : global-texts.jsonl, my-fresh.jsonl")


if __name__ == "__main__":
    main()
