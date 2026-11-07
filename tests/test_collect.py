import copy
import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import collect


class CollectTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = dict(id="test", url="https://example.org/excerpt", title="Synthetic fixture",
                           nature="secondary", access="opened", checked_at="2026-10-10T19:00:00Z",
                           revision=None, rights="Synthetic test only", quote_budget_words=25, retrieval_ref=None)
        self.p = dict(source_id="test", locator="fragment-1", text_witness="Synthetic fixture about a blue teapot.",
                      witness_language="en", original_language="en", witness_is_original=True,
                      translation_fr="Une fixture synthétique.", translation_by="test", author=None,
                      character="Synthetic character", work=dict(title="Synthetic work", year=None, medium="BOOK"),
                      context_fr="Fixture, not a cultural quotation.", reference="fragment-1", kind="fiction_quote",
                      verification="opened_text_match", verified_fields=["text_witness"], uncertainties=[],
                      categories=["HUMOR"], tones=["FUNNY"], protected=True, rights_review_required=True)

    def ingest(self, proposals=None, sources=None):
        return collect.ingest({"sources": sources or [self.source], "proposals": proposals or [self.p]}, self.root)

    def test_replay_idempotent_and_different_locator_duplicate_rejected(self):
        self.ingest()
        before = (self.root / "data/candidates.jsonl").read_bytes()
        self.ingest()
        self.assertEqual(before, (self.root / "data/candidates.jsonl").read_bytes())
        duplicate = dict(self.p, locator="rediscovery-2")
        self.ingest([duplicate])
        self.assertEqual(1, len(collect.read_rows(self.root / "data/rejected.jsonl")))
        collect.verify(self.root)

    def test_identity_does_not_depend_on_translation(self):
        self.assertEqual(collect.candidate_id(self.p), collect.candidate_id(dict(self.p, translation_fr="Corrigée")))

    def test_same_batch_identity_collision_is_rejected_before_writes(self):
        other = dict(self.p, text_witness="Another synthetic sentence.")
        with self.assertRaisesRegex(ValueError, "Repeated proposal identity"):
            self.ingest([self.p, other])
        self.assertFalse((self.root / "data/candidates.jsonl").exists())

    def test_existing_candidate_cannot_be_silently_corrected(self):
        self.ingest()
        with self.assertRaisesRegex(ValueError, "explicit correction"):
            self.ingest([dict(self.p, translation_fr="New translation")])

    def test_official_subtext_and_apostrophes(self):
        row = {"id": "fixture", "fingerprints": [collect.fingerprint("Prefix. Here’s a longer synthetic teapot fixture. Suffix.")]}
        self.assertEqual(["fixture"], collect.exact_matches(collect.fingerprint("Here's a longer synthetic teapot fixture."), [row]))
        self.assertEqual([], collect.exact_matches(collect.fingerprint("Completely unrelated orange forest."), [row]))

    def test_quoted_words_budget_across_same_url_roles(self):
        second_source = dict(self.source, id="other-role", nature="primary")
        first = dict(self.p, text_witness=" ".join(["word"] * 14))
        second = dict(self.p, source_id="other-role", locator="second", text_witness=" ".join(["other"] * 14))
        with self.assertRaisesRegex(ValueError, "quotation budget"):
            self.ingest([first, second], [self.source, second_source])
        self.assertFalse((self.root / "data/candidates.jsonl").exists())

    def test_search_snippet_cannot_claim_opened_verification(self):
        with self.assertRaisesRegex(ValueError, "not an opened page"):
            self.ingest(sources=[dict(self.source, access="search_only")])

    def test_translated_witness_cannot_claim_original_language(self):
        with self.assertRaisesRegex(ValueError, "cannot become an original"):
            self.ingest([dict(self.p, original_language="ja")])

    def test_tampered_excerpt_is_rejected_offline(self):
        self.ingest()
        path = self.root / "data/candidates.jsonl"
        row = collect.read_rows(path)[0]
        row["text_witness"] = "Tampered synthetic prose."
        collect.write_rows(path, [row])
        with self.assertRaises(ValueError):
            collect.verify(self.root)

    def test_secondary_proof_cannot_be_promoted_without_source(self):
        self.ingest()
        path = self.root / "data/candidates.jsonl"
        row = collect.read_rows(path)[0]
        row["proof"]["nature"] = "primary"
        collect.write_rows(path, [row])
        with self.assertRaisesRegex(ValueError, "Proof/source inconsistency"):
            collect.verify(self.root)

    def test_one_fragment_per_song(self):
        first = dict(self.p, kind="lyric", text_witness="First synthetic chorus.")
        second = dict(first, locator="second", text_witness="Second synthetic chorus.")
        with self.assertRaisesRegex(ValueError, "one fragment per protected song"):
            self.ingest([first, second])
        self.assertFalse((self.root / "data/candidates.jsonl").exists())

    def test_reports_preserve_old_lot_and_cumulative_counts(self):
        self.ingest()
        old_bytes = (self.root / "data/candidates.jsonl").read_bytes()
        source = dict(self.source, id="test2", url="https://example.org/second")
        proposal = dict(self.p, source_id="test2", text_witness="An unrelated synthetic orange umbrella.")
        collect.ingest({"lot": "002", "sources": [source], "proposals": [proposal]}, self.root)
        self.assertTrue((self.root / "data/candidates.jsonl").read_bytes().startswith(old_bytes))
        report = collect.report(self.root, "002")
        self.assertEqual(1, report["candidates"])
        self.assertEqual(2, report["total_candidates"])
        self.assertEqual(2, collect.report(self.root)["candidates"])
        self.assertEqual([collect.candidate_id(proposal)], collect.read_json(self.root / "batches/lot-002.json", {})["candidate_ids"])

    def test_index_matches_reference_scan(self):
        rows = [{"id": "a", "fingerprints": [collect.fingerprint("Synthetic orange umbrella in a blue forest.")]},
                {"id": "b", "fingerprints": [collect.fingerprint("Synthetic violet teapot.")]}]
        index = collect.FingerprintIndex(rows)
        self.assertEqual(["a"], index.matches(collect.fingerprint("orange umbrella in a blue forest")))
        self.assertEqual(["b"], index.matches(collect.fingerprint("Synthetic violet teapot.")))
        self.assertEqual([], index.matches(collect.fingerprint("Unrelated distinctive railway.")))

    def test_retry_after_seconds_and_date_no_retry(self):
        now = datetime(2026, 10, 10, 19, 0, tzinfo=timezone.utc)
        self.assertEqual("2026-10-10T19:00:45+00:00", collect.retry_after("45", now).isoformat())
        self.assertEqual("2026-10-10T19:02:00+00:00", collect.retry_after("Sat, 10 Oct 2026 19:02:00 GMT", now).isoformat())
        self.assertIsNone(collect.retry_after("invalid", now))

    def test_unspaced_script_counts_characters_not_one_token(self):
        self.assertEqual(1, collect.words("よだかは、実にみにくい鳥です。"))
        self.assertEqual(13, collect.substantive_chars("よだかは、実にみにくい鳥です。"))
        self.assertTrue(collect.uses_unspaced_budget("よだかは、実にみにくい鳥です。", "ja"))
        self.assertFalse(collect.uses_unspaced_budget("A spaced English sentence.", "en"))
        source = dict(self.source, id="ja", url="https://example.org/ja", quote_budget_words=25)
        short = dict(self.p, source_id="ja", locator="ja-1", witness_language="ja", original_language="ja",
                     text_witness="あ" * 30, translation_fr="Court.")
        more = dict(short, locator="ja-2", text_witness="い" * 30)
        with self.assertRaisesRegex(ValueError, "Unspaced-script page budget"):
            self.ingest([short, more], [source])
        self.assertFalse((self.root / "data/candidates.jsonl").exists())
        self.ingest([short], [source])
        self.assertEqual(1, len(collect.read_rows(self.root / "data/candidates.jsonl")))
        audit = collect.unspaced_page_audit(self.root)
        self.assertEqual(0, audit["over_budget"])

    def test_lot_730_identities_stay_frozen(self):
        root = Path(__file__).resolve().parents[1]
        rows = collect.read_rows(root / "data/candidates.jsonl")
        frozen = []
        for candidate in rows:
            if candidate["id"] == collect.candidate_id(candidate):
                self.assertNotIn(candidate["id"], collect.FROZEN_LOT_730_IDENTITIES)
                continue
            self.assertTrue(collect.identity_matches(candidate))
            frozen.append(candidate["id"])
            moved = dict(candidate, locator=candidate["locator"] + " (déplacé)")
            self.assertFalse(collect.identity_matches(moved))
        self.assertEqual(sorted(collect.FROZEN_LOT_730_IDENTITIES), sorted(frozen))


if __name__ == "__main__":
    unittest.main()
