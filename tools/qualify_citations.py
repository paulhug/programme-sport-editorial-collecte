#!/usr/bin/env python3
"""Non-destructive qualification of MiniMax editorial parts for Android import.

This tool does not change upstream citations, the Android tree, or historical IDs.
It produces review-only reports; passing it is NOT a publication or a rights clearance.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import unicodedata

LO = 9201
HI = 9206


def normalized(text: str) -> str:
    s = unicodedata.normalize("NFKD", text or "").lower()
    return "".join(c for c in s if c.isalnum() and not unicodedata.combining(c))


def hexdigest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def rows_from_jsonl(path: Path):
    for index, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError as e:
            raise ValueError(f"Malformed JSONL: {path}:{index}: {e}") from e
        if not isinstance(obj, dict):
            raise ValueError(f"Not an object: {path}:{index}")
        yield obj


def source_index(root: Path):
    index = {}
    for path in sorted((root / "sources").glob("manifest-minimax*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        sources = d.values() if isinstance(d, dict) else d
        for s in sources:
            if not isinstance(s, dict) or not s.get("id"):
                raise ValueError(f"Invalid source in {path}")
            if s["id"] in index and index[s["id"]].get("url") != s.get("url"):
                raise ValueError(f"Conflicting source id: {s['id']}")
            index[s["id"]] = s
    return index


def baseline_hashes(paths):
    hashes = set()
    count = 0
    for path in paths:
        for r in rows_from_jsonl(path):
            txt = r.get("text_witness") or r.get("t") or r.get("text_fr") or r.get("text")
            if txt:
                hashes.add(hexdigest(normalized(txt)))
                count += 1
    return hashes, count


def qualify(root: Path, baselines: list[Path]):
    sources = source_index(root)
    baseline, baseline_rows = baseline_hashes(baselines)
    official = root / "reference" / "official-index.json"
    official_entries = 0
    if official.is_file():
        j = json.loads(official.read_text(encoding="utf-8"))
        for r in j.get("rows", []):
            official_entries += 1
            for fp in r.get("fingerprints", []):
                if fp.get("sha256"):
                    baseline.add(fp["sha256"])
    seen_ids, seen_texts, observed_batches = set(), set(), defaultdict(set)
    results, problems, per_lot, flags = [], [], Counter(), Counter()
    paths = sorted((root / "data").glob("candidates-minimax*.jsonl"))
    for path in paths:
        for row in rows_from_jsonl(path):
            id_, lot = row.get("id"), str(row.get("lot", ""))
            text = row.get("text_witness") or ""
            proof = row.get("proof") or {}
            hard, review = [], []
            key = hexdigest(normalized(text)) if text else None
            if not id_ or not re.fullmatch(r"w2-[0-9a-f]{24}", id_): hard.append("INVALID_ID")
            if id_ in seen_ids: hard.append("DUPLICATE_ID_IN_MINIMAX")
            seen_ids.add(id_)
            if not text: hard.append("MISSING_TEXT")
            if key in seen_texts: hard.append("DUPLICATE_TEXT_IN_MINIMAX")
            if key: seen_texts.add(key)
            if row.get("verification") != "opened_text_match": hard.append("NOT_TEXT_VERIFIED")
            if not proof.get("url", "").startswith("https://"): hard.append("INVALID_PROOF_URL")
            if proof.get("excerpt_sha256") != hexdigest(text): hard.append("PROOF_DIGEST_MISMATCH")
            src = sources.get(row.get("source_id"))
            if not src: hard.append("SOURCE_NOT_IN_MANIFEST")
            elif src.get("url") != proof.get("url"): hard.append("SOURCE_URL_MISMATCH")
            if key and key in baseline: review.append("DUPLICATE_GLOBAL_EXACT")
            kind = row.get("kind")
            if kind == "real_quote" and not row.get("author"): review.append("REAL_QUOTE_NO_AUTHOR")
            if kind == "fiction_quote" and not row.get("character"): review.append("FICTION_QUOTE_NO_CHARACTER")
            if row.get("protected") or row.get("rights_review_required"): review.append("RIGHTS_REVIEW")
            if proof.get("nature") != "primary": review.append("SECONDARY_WITNESS")
            if "caractère -1" in (row.get("reference") or "").lower(): review.append("NO_EXACT_BOOK_OFFSET")
            if row.get("witness_language") != "fr" and not row.get("translation_fr"): review.append("MISSING_FRENCH_DISPLAY")
            if len(normalized(text)) < 18: review.append("VERY_SHORT_FRAGMENT")
            if any(x in text.lower() for x in (" (seasons ", "various characters", "voiced by")): review.append("MAY_BE_CAST_LIST")
            medium = (row.get("work") or {}).get("medium")
            if medium == "SERIES" and ("(film)" in (row.get("work") or {}).get("title", "").lower() or "film" in proof.get("url", "").split("title=")[-1].lower()):
                review.append("FILM_CLASSIFIED_AS_SERIES")
            if kind == "real_quote" and medium in {"FILM", "SERIES", "ANIMATION"}: review.append("REAL_QUOTE_IN_SCREEN_CATEGORY")
            if not lot.isdecimal() or not (LO <= int(lot) <= HI): hard.append("UNEXPECTED_LOT")
            per_lot[lot] += 1
            observed_batches[lot].add(id_)
            for label in hard + review: flags[label] += 1
            if hard: problems.append({"id":id_,"lot":lot,"hard":hard,"file":path.name})
            results.append({"id":id_,"lot":lot,"hard":hard,"review":review,"source":proof.get("url"),"work":(row.get("work") or {}).get("title"),"text_sha256":hexdigest(text)})
    batches = {}
    for n in range(LO, HI+1):
        path = root / "batches" / f"lot-{n}.json"
        j = json.loads(path.read_text(encoding="utf-8"))
        expected = set(j["candidate_ids"])
        observed = observed_batches[str(n)]
        batches[str(n)] = {"declared":len(j["candidate_ids"]),"observed":per_lot[str(n)],"missing_ids":len(expected-observed),"extraneous_ids":len(observed-expected),"rejected":len(j.get("rejected_ids",[]))}
    summary = {
        "purpose":"REVIEW_ONLY_NOT_FOR_AUTOMATIC_APK_IMPORT",
        "candidate_parts":len(paths),"candidate_rows":len(results),"unique_ids":len(seen_ids),
        "unique_normalized_texts":len(seen_texts),"source_manifest_entries":len(sources),
        "official_index_rows":official_entries,"external_baseline_rows":baseline_rows,
        "cross_corpus_certified":False,
        "warning":"Similarity, translations, current Android shards, cross-branch heritage and rights still require independent review.",
        "lots":batches,"flags":dict(sorted(flags.items())),"hard_error_rows":len(problems),
        "status":"BLOCKED" if problems or any(b["missing_ids"] or b["extraneous_ids"] for b in batches.values()) else "STRUCTURAL_GATE_PASSED_REVIEW_REQUIRED",
    }
    return summary, results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path,help="complete checkout of private editorial repository on MiniMax branch")
    p.add_argument("--baseline",type=Path,action="append",default=[],help="additional exported corpus JSONL, repeat as needed")
    p.add_argument("--output",type=Path,default=Path("/tmp/editorial-intake"))
    args=p.parse_args()
    summary, reviews=qualify(args.root,args.baseline)
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/"summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (args.output/"review.jsonl").open("w",encoding="utf-8") as f:
        for r in reviews: f.write(json.dumps(r,ensure_ascii=False)+"\n")
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    if summary["status"] == "BLOCKED": raise SystemExit(2)

if __name__=="__main__":main()
