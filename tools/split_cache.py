#!/usr/bin/env python3
"""Découpe les reçus de preuve regroupés en un fichier par source.

Le dépôt éditorial attend `cache/<source_id>.json`. La publication passe par un seul
fichier (taille d'envoi du connecteur) ; ce script reconstitruit la forme attendue.

    python3 tools/split_cache.py cache/minimax-lot-9201.part-01.json cache/minimax-lot-9201.part-02.json
"""
import json
import sys
from pathlib import Path

def main():
    out = Path("cache")
    out.mkdir(exist_ok=True)
    n = 0
    for path in sys.argv[1:]:
        for sid, receipt in json.loads(Path(path).read_text(encoding="utf-8")).items():
            (out / ("%s.json" % sid)).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                                                encoding="utf-8")
            n += 1
    print("reçus écrits :", n)

if __name__ == "__main__":
    main()
