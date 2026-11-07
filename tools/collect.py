#!/usr/bin/env python3
"""Offline candidate reserve. No Android, network, GitHub or corpus writes."""
import argparse
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"opened_text_match", "opened_metadata_only", "search_snippet_only"}
KINDS = {"real_quote", "fiction_quote", "documented_dialogue", "proverb", "lyric"}


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def normalize(text):
    s = unicodedata.normalize("NFKD", text).lower()
    return "".join(c for c in s if c.isalnum() and not unicodedata.combining(c))


def fingerprint(text):
    s = normalize(text)
    return {"sha256": digest(s), "length": len(s),
            "grams": sorted({digest(s[i:i + 12])[:16] for i in range(max(0, len(s) - 11))})}


def words(text):
    return len(re.findall(r"\S+", text))


# Japanese, Chinese, and other scripts that do not separate words with spaces.
# A whitespace word-count treats a whole sentence as one token.
UNSPACED_CHAR_CAP = 50
UNSPACED_LANGS = {"ja", "zh", "th", "lo", "km", "my"}


def substantive_chars(text):
    """Letters and numbers only: punctuation, spaces and ruby marks do not count."""
    return sum(1 for ch in text if unicodedata.category(ch)[0] in "LN")


def uses_unspaced_budget(text, language):
    lang = (language or "").lower().replace("_", "-")
    if lang in UNSPACED_LANGS or lang.startswith("zh-"):
        return True
    if words(text) <= 1 and any(
        "\u3040" <= ch <= "\u30ff" or "\u3400" <= ch <= "\u9fff" for ch in text
    ):
        return True
    return False


def retry_after(value, now=None):
    """Report earliest retry; never sleep or retry a blocked provider."""
    now = now or datetime.now(timezone.utc)
    try:
        return now + timedelta(seconds=max(0, int(value)))
    except (ValueError, TypeError):
        try:
            date = parsedate_to_datetime(value)
            if date.tzinfo is None:
                date = date.replace(tzinfo=timezone.utc)
            return max(now, date)
        except (ValueError, TypeError):
            return None  # Unknown delay: defer, never guess one.


def read_json(path, default):
    return json.loads(path.read_text()) if path.exists() else default


def read_rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(path)


def write_rows(path, rows):
    write(path, "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows))


def candidate_id(p):
    # Stable across changed wording/translations; corrections retain the locator.
    return "w2-" + digest(p["source_id"] + "\n" + p["locator"] + "\n" + p.get("identity_namespace", ""))[:24]


def validate_proposal(p, source):
    if not p.get("text_witness") or not p.get("locator"):
        raise ValueError("Missing text or stable locator")
    if not p.get("witness_language") or not p.get("original_language"):
        raise ValueError("Language required (use und when unknown)")
    if p["witness_is_original"] and p["witness_language"] != p["original_language"]:
        raise ValueError("A translated witness cannot become an original")
    if p.get("translation_fr") and not p.get("translation_by"):
        raise ValueError("Translation must name its provenance")
    if p.get("kind") not in KINDS or p.get("verification") not in STATUSES:
        raise ValueError("Unknown kind or verification")
    if p["verification"].startswith("opened_") and source["access"] != "opened":
        raise ValueError("A search snippet is not an opened page")
    if p["verification"] == "opened_text_match" and "text_witness" not in p.get("verified_fields", []):
        raise ValueError("Text verification must state the field")
    if p["kind"] == "proverb" and p.get("author"):
        raise ValueError("A proverb has no invented author")
    if not p.get("categories") or not p.get("tones"):
        raise ValueError("Category and tone suggestions required")
    if p.get("protected") and words(p["text_witness"]) > 45:
        raise ValueError("Protected excerpt longer than 45 words")
    if p["kind"] == "lyric" and words(p["text_witness"]) > 10:
        raise ValueError("Lyric longer than conservative 10-word limit")
    if len(p.get("translation_fr") or p["text_witness"]) > 420:
        raise ValueError("Candidate exceeds current review display length")


class FingerprintIndex:
    """Inverted hash/ngram index; built once per ingestion, never per phrase."""
    def __init__(self, official):
        self.exact = defaultdict(set)
        self.grams = defaultdict(set)
        self.rows = []
        for row in official:
            for fp in row["fingerprints"]:
                pos = len(self.rows)
                self.rows.append((row["id"], fp["length"], frozenset(fp["grams"])))
                self.exact[fp["sha256"]].add(row["id"])
                for g in fp["grams"]:
                    self.grams[g].add(pos)

    def matches(self, fp):
        hits = set(self.exact.get(fp["sha256"], ()))
        if fp["length"] >= 24 and fp["grams"]:
            # Start with rarest gram; intersection avoids scanning the corpus.
            postings = sorted((self.grams.get(g, set()) for g in fp["grams"]), key=len)
            possible = set(postings[0])
            for posting in postings[1:]:
                possible.intersection_update(posting)
                if not possible:
                    break
            for pos in possible:
                cid, length, _ = self.rows[pos]
                if fp["length"] <= length:
                    hits.add(cid)
        return sorted(hits)


def exact_matches(fp, official):
    index = official if isinstance(official, FingerprintIndex) else FingerprintIndex(official)
    return index.matches(fp)


def ingest(payload, root=ROOT):
    candidates = read_rows(root / "data/candidates.jsonl")
    rejected = read_rows(root / "data/rejected.jsonl")
    sources = {s["id"]: s for s in read_json(root / "sources/manifest.json", [])}
    official_snapshot = read_json(root / "reference/official-index.json", {"rows": []})
    official = FingerprintIndex(official_snapshot["rows"])
    ledger = read_json(root / "cache/ingest-ledger.json", {})
    existing = {c["id"]: c for c in candidates}
    existing_hashes = {c["dedup"]["sha256"]: c["id"] for c in candidates}
    for s in payload.get("sources", []):
        if s["nature"] not in {"primary", "secondary"} or s["access"] not in {"opened", "search_only"}:
            raise ValueError("Invalid source nature/access")
        if not s["url"].startswith("https://") or not 0 < s["quote_budget_words"] <= 25:
            raise ValueError("Invalid source URL/budget")
        if s["id"] in sources and sources[s["id"]] != s:
            raise ValueError("Source changed: review explicitly, do not overwrite silently")
        sources[s["id"]] = s
    lot = str(payload.get("lot", "001"))
    if not re.fullmatch(r"[0-9]{3,}", lot):
        raise ValueError("Lot must be a numeric identifier with at least three digits")
    batch_path = root / f"batches/lot-{lot}.json"
    batch = read_json(batch_path, {"lot": lot, "candidate_ids": [], "rejected_ids": []})
    prepared = []
    proposal_ids = set()
    used_by_url = Counter()
    for sid, state in ledger.items():
        used_by_url[sources[sid]["url"]] += state["quoted_words"]
    unspaced_chars_by_url = Counter()
    for c in candidates:
        if uses_unspaced_budget(c["text_witness"], c.get("witness_language")):
            unspaced_chars_by_url[c["proof"]["url"]] += substantive_chars(c["text_witness"])
    for p in payload["proposals"]:
        sid = p["source_id"]
        s = sources[sid]
        validate_proposal(p, s)
        cid = candidate_id(p)
        if cid in proposal_ids:
            raise ValueError(f"Repeated proposal identity: {cid}; use distinct locators")
        proposal_ids.add(cid)
        if cid in existing:
            for key in p:
                if p[key] != existing[cid].get(key):
                    raise ValueError(f"Candidate {cid} changed; use an explicit correction")
        key = digest(json.dumps(p, sort_keys=True, ensure_ascii=False))
        state = ledger.setdefault(sid, {"quoted_words": 0, "processed": []})
        if key in state["processed"]:
            continue
        n = words(p["text_witness"])
        # Apply to all proposals, including subsequently rejected duplicates.
        used_by_url[s["url"]] += n
        cap = min(s["quote_budget_words"], 10 if p["kind"] == "lyric" else 25)
        if used_by_url[s["url"]] > cap:
            raise ValueError(f"Source quotation budget exceeded: {sid}")
        if uses_unspaced_budget(p["text_witness"], p.get("witness_language")):
            unspaced_chars_by_url[s["url"]] += substantive_chars(p["text_witness"])
            if unspaced_chars_by_url[s["url"]] > UNSPACED_CHAR_CAP:
                raise ValueError(
                    f"Unspaced-script page budget exceeded ({UNSPACED_CHAR_CAP} characters): {sid}"
                )
        state["quoted_words"] += n
        state["processed"].append(key)
        prepared.append((p, cid, fingerprint(p["text_witness"])))
    by_work = defaultdict(lambda: [0, 0])
    for c in candidates:
        if c["protected"]:
            w = c["work"]["title"]
            by_work[w][0] += 1
            by_work[w][1] += words(c["text_witness"])
    for p, cid, fp in prepared:
        hits = exact_matches(fp, official) + p.get("known_duplicate_ids", [])
        if hits or fp["sha256"] in existing_hashes:
            rejected.append({"id": cid, "source_id": p["source_id"], "locator": p["locator"],
                             "fingerprint": fp["sha256"], "reason": "official_duplicate" if hits else "reserve_duplicate",
                             "matches": sorted(set(hits)) if hits else [existing_hashes[fp["sha256"]]], "lot": lot})
            batch["rejected_ids"].append(cid)
            continue
        if p["protected"]:
            w = p["work"]["title"]
            by_work[w][0] += 1
            by_work[w][1] += words(p["text_witness"])
            if by_work[w][0] > 15 or by_work[w][1] > 400:
                raise ValueError(f"Protected work reserve budget exceeded: {w}")
            if p["kind"] == "lyric" and by_work[w][0] > 1:
                raise ValueError("Only one fragment per protected song")
        s = sources[p["source_id"]]
        c = dict(p, id=cid, lot=lot, status="CANDIDAT_NON_INTEGRE", collected_at=s["checked_at"],
                 text_original=p["text_witness"] if p["witness_is_original"] else None,
                 dedup=dict(fp, official_matches=[], official_commit=official_snapshot.get("commit")),
                 proof={"nature": s["nature"], "url": s["url"], "revision": s["revision"],
                        "excerpt_pointer": "text_witness", "excerpt_sha256": digest(p["text_witness"]),
                        "checked_at": s["checked_at"], "scope": p["verified_fields"],
                        "method": "assistant_read_of_public_web_retrieval", "retrieval_ref": s["retrieval_ref"]})
        # Original is represented by the witness pointer, not duplicated copyrighted text.
        c["text_original"] = {"pointer": "text_witness"} if p["witness_is_original"] else None
        batch["candidate_ids"].append(cid)
        candidates.append(c)
        existing[cid] = c
        existing_hashes[fp["sha256"]] = cid
    write(batch_path, json.dumps(batch, ensure_ascii=False, indent=2) + "\n")
    write_rows(root / "data/candidates.jsonl", candidates)
    write_rows(root / "data/rejected.jsonl", rejected)
    write(root / "sources/manifest.json", json.dumps(list(sources.values()), ensure_ascii=False, indent=2) + "\n")
    write(root / "cache/ingest-ledger.json", json.dumps(ledger, indent=2) + "\n")
    for sid, s in sources.items():
        receipts = [{"candidate_id": c["id"], "excerpt_pointer": f"data/candidates.jsonl#{c['id']}/text_witness",
                     "excerpt_sha256": c["proof"]["excerpt_sha256"]} for c in candidates if c["source_id"] == sid]
        write(root / f"cache/{sid}.json", json.dumps({"source": s, "receipts": receipts}, ensure_ascii=False, indent=2) + "\n")
    return {"candidates": len(candidates), "rejected": len(rejected)}


# Lot 730 (f7288e4) published five ids that are not candidate_id() of the
# saved source_id, locator and identity_namespace. candidate_id() has not
# changed since 987439a, and the lot 729 ids computed the same day do match.
# At f7288e4 each ingest-ledger digest matched the saved proposal body, so
# the fiches are those proposals, but the ids are not what this function
# returns. No separator, apostrophe or namespace variant reproduced them.
# Keep the published ids. A later edit of the source or the locator must fail.
FROZEN_LOT_730_IDENTITIES = {
    "w2-df3b56002948c0efebae7529": (
        "guardian-audrey-niffenegger-2026",
        "L115, dernière phrase de l’entretien",
    ),
    "w2-23ff7af8a3a945119c1a0f5e": (
        "guardian-juliet-stevenson-2026",
        "L95, réponse sur ses talents cachés",
    ),
    "w2-63c87505f1438cebb69d6b62": (
        "guardian-dan-houser-2025",
        "L118, dernière phrase de la réponse sur le public des jeux narratifs solo",
    ),
    "w2-f61860675364e2187600c9b8": (
        "guardian-chris-bush-2025",
        "L117, première phrase citée à propos du théâtre",
    ),
    "w2-3024374fd1d8bbd17e92b06b": (
        "guardian-nima-taleghani-2025",
        "L71, dernière phrase de la réponse sur son tempérament",
    ),
}


def identity_matches(candidate):
    if candidate["id"] == candidate_id(candidate):
        return True
    frozen = FROZEN_LOT_730_IDENTITIES.get(candidate["id"])
    return frozen == (candidate.get("source_id"), candidate.get("locator"))


def unspaced_page_audit(root=ROOT):
    """Cumulative substantive characters per page for scripts without spaces.

    Historical rows stay in the ledger. This only reports pages over the cap
    so a later review can decide; it does not delete or rewrite them.
    """
    candidates = read_rows(root / "data/candidates.jsonl")
    pages = {}
    for c in candidates:
        if not uses_unspaced_budget(c.get("text_witness", ""), c.get("witness_language")):
            continue
        url = c.get("proof", {}).get("url")
        if not url:
            continue
        rec = pages.setdefault(url, {
            "url": url, "chars": 0, "cap": UNSPACED_CHAR_CAP,
            "language": c.get("witness_language"), "lots": [], "candidate_ids": [],
            "fragments": [],
        })
        n = substantive_chars(c["text_witness"])
        rec["chars"] += n
        lot = str(c.get("lot", ""))
        if lot and lot not in rec["lots"]:
            rec["lots"].append(lot)
        rec["candidate_ids"].append(c["id"])
        rec["fragments"].append({
            "id": c["id"], "lot": lot, "chars": n,
            "witness": c["text_witness"],
        })
    rows = sorted(pages.values(), key=lambda r: (-r["chars"], r["url"]))
    over = [r for r in rows if r["chars"] > UNSPACED_CHAR_CAP]
    return {"cap": UNSPACED_CHAR_CAP, "pages": len(rows), "over_budget": len(over), "rows": over}


def verify(root=ROOT):
    candidates = read_rows(root / "data/candidates.jsonl")
    sources = {s["id"]: s for s in read_json(root / "sources/manifest.json", [])}
    seen = set()
    seen_text = set()
    work_counts = defaultdict(lambda: [0, 0])
    for c in candidates:
        validate_proposal(c, sources[c["source_id"]])
        if c["id"] in seen or not identity_matches(c):
            raise ValueError("Duplicate or changed identity")
        seen.add(c["id"])
        fp = fingerprint(c["text_witness"])
        if fp["sha256"] in seen_text or fp["sha256"] != c["dedup"]["sha256"]:
            raise ValueError("Duplicate text or stale fingerprint")
        seen_text.add(fp["sha256"])
        if digest(c["text_witness"]) != c["proof"]["excerpt_sha256"]:
            raise ValueError("Excerpt changed without new proof")
        expected_original = {"pointer": "text_witness"} if c["witness_is_original"] else None
        if c["text_original"] != expected_original:
            raise ValueError("False original text claim")
        source = sources[c["source_id"]]
        if c["proof"]["nature"] != source["nature"] or c["proof"]["url"] != source["url"]:
            raise ValueError("Proof/source inconsistency")
        if c["status"] != "CANDIDAT_NON_INTEGRE":
            raise ValueError("Collector cannot assert selection or adoption")
        receipt = read_json(root / f"cache/{c['source_id']}.json", {})
        if not any(r["candidate_id"] == c["id"] and r["excerpt_sha256"] == c["proof"]["excerpt_sha256"] for r in receipt.get("receipts", [])):
            raise ValueError("Missing cached receipt")
        if c["protected"]:
            wc = work_counts[c["work"]["title"]]
            wc[0] += 1
            wc[1] += words(c["text_witness"])
            if wc[0] > 15 or wc[1] > 400 or (c["kind"] == "lyric" and wc[0] > 1):
                raise ValueError("Work rights budget exceeded")
    audit = unspaced_page_audit(root)
    return {
        "verified_offline": len(candidates),
        "meaning": "integrity_only_not_external_reverification",
        "unspaced_pages_over_50": audit["over_budget"],
    }


def report(root=ROOT, lot=None):
    verify(root)
    all_cs = read_rows(root / "data/candidates.jsonl")
    all_rs = read_rows(root / "data/rejected.jsonl")
    cs = all_cs if lot is None else [c for c in all_cs if c.get("lot", "001") == lot]
    rs = all_rs if lot is None else [r for r in all_rs if r.get("lot", "001") == lot]
    sources = read_json(root / "sources/manifest.json", [])
    verified = [c for c in cs if c["verification"] == "opened_text_match"]
    counts = Counter(c["proof"]["nature"] for c in verified)
    neighbours = []
    postings = defaultdict(list)
    sets = [set(c["dedup"]["grams"]) for c in cs]
    for i, ag in enumerate(sets):
        overlap = Counter(j for g in ag for j in postings[g])
        for j, count in overlap.items():
            similarity = count / max(1, min(len(ag), len(sets[j])))
            if similarity >= .65:
                neighbours.append({"left": cs[j]["id"], "right": cs[i]["id"], "similarity": round(similarity, 3), "decision": "editorial_review_only"})
        for g in ag:
            postings[g].append(i)
    summary = {"lot": lot, "scope": "cumulative" if lot is None else "batch",
               "total_candidates": len(all_cs), "total_rejected_duplicates": len(all_rs), "status": "CANDIDATS_NON_INTEGRES", "candidates": len(cs),
               "sources_with_candidates": len({c["source_id"] for c in cs}), "source_manifest_entries": len(sources),
               "media": dict(Counter(c["work"]["medium"] for c in cs)),
               "lots": dict(Counter(c.get("lot", "001") for c in cs)),
               "distinct_source_urls_with_candidates": len({c["proof"]["url"] for c in cs}),
               "opened_text_proofs": len(verified), "opened_primary_text_proofs": counts["primary"],
               "opened_secondary_text_proofs": counts["secondary"],
               "verification_levels": dict(Counter(c["verification"] for c in cs)),
               "rejected_duplicates": len(rs), "rejection_reasons": dict(Counter(r["reason"] for r in rs)),
               "categories": dict(Counter(cat for c in cs for cat in c["categories"])),
               "tones": dict(Counter(tone for c in cs for tone in c["tones"])),
               "witness_languages": dict(Counter(c["witness_language"] for c in cs)),
               "original_languages": dict(Counter(c["original_language"] for c in cs)),
               "unavailable_originals": [c["id"] for c in cs if not c["witness_is_original"]],
               "near_neighbours": neighbours, "deferred": read_json(root / "sources/deferred.json", []),
               "official_snapshot": {k: v for k, v in read_json(root / "reference/official-index.json", {}).items() if k != "rows"},
               "limits": ["No audio or video watched", "No scan-level comparison", "No legal publication clearance",
                          "Source-page hashes unavailable; stored hashes cover excerpt only",
                          "Exact/subtext dedup only; semantic and translation equivalents need Claude review",
                          "Snapshot dated; Claude may have added candidates since it was read"]}
    report_name = "cumulative" if lot is None else f"lot-{lot}"
    write(root / f"reports/{report_name}.json", json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    output = root / f"reports/{report_name}.tsv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(["id", "texte_fr_ou_pointeur", "auteur_personnage", "oeuvre", "preuve", "nature", "url", "reserves"])
        for c in cs:
            # Source French phrases remain in JSONL only, avoid redundant quotation.
            fr = c["translation_fr"] or f"Voir data/candidates.jsonl#{c['id']}/text_witness"
            writer.writerow([c["id"], fr, c.get("character") or c.get("author") or "Inconnu",
                             c["work"]["title"], c["verification"], c["proof"]["nature"],
                             c["proof"]["url"], " | ".join(c["uncertainties"])])
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["ingest", "verify", "report"])
    parser.add_argument("input", nargs="?")
    parser.add_argument("--lot", help="Report one lot; omission produces the cumulative report")
    args = parser.parse_args()
    if args.command == "ingest":
        if not args.input:
            parser.error("ingest requires a local JSON input")
        result = ingest(read_json(Path(args.input), {}))
    elif args.command == "verify":
        result = verify()
    else:
        result = report(lot=args.lot)
        result = {k: result[k] for k in ["candidates", "sources_with_candidates", "opened_text_proofs", "rejected_duplicates"]}
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
