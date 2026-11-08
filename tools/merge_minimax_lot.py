#!/usr/bin/env python3
"""Fusionne le lot MiniMax dans la réserve éditoriale existante.

Le connecteur GitHub refuse les envois de plus de ~500 Ko : le lot est donc publié en
parties additives, et non en modification de `data/candidates.jsonl`. Ce script fait la
fusion locale, dans l'ordre :

    python3 tools/merge_minimax_lot.py

Il n'écrit que dans `data/`, `sources/` et `cache/` ; les identifiants, sources et
historiques existants sont préservés tels quels.
"""
import json
from pathlib import Path

ROOT = Path(".")


def read_jsonl(path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows),
                    encoding="utf-8")


def main():
    parts = sorted((ROOT / "data").glob("candidates-minimax.part-*.jsonl"))
    mine = []
    for p in parts:
        mine.extend(read_jsonl(p))
    existing = read_jsonl(ROOT / "data/candidates.jsonl")
    known = {c["id"] for c in existing}
    fresh = [c for c in mine if c["id"] not in known]
    write_jsonl(ROOT / "data/candidates.jsonl", existing + fresh)
    print("candidats : %d existants + %d ajoutés = %d" % (len(existing), len(fresh), len(existing) + len(fresh)))

    man_path = ROOT / "sources/manifest-minimax.part-01.json"
    if man_path.exists():
        mine_src = json.loads(man_path.read_text(encoding="utf-8"))
        manifest = json.loads((ROOT / "sources/manifest.json").read_text(encoding="utf-8"))
        have = {s["id"] for s in manifest}
        added = [s for s in mine_src if s["id"] not in have]
        (ROOT / "sources/manifest.json").write_text(
            json.dumps(manifest + added, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("sources : %d existantes + %d ajoutées" % (len(manifest), len(added)))

    for part in sorted((ROOT / "cache").glob("minimax-lot-9201.part-*.json")):
        receipts = json.loads(part.read_text(encoding="utf-8"))
        for sid, receipt in receipts.items():
            (ROOT / "cache" / ("%s.json" % sid)).write_text(
                json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("reçus :", len(receipts), "depuis", part.name)


if __name__ == "__main__":
    main()
