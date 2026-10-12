import hashlib
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ConsolidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.check_call(["python3", "consolidation/scripts/consolidate.py"], cwd=ROOT)
        cls.first = digest(ROOT / "consolidation/catalogue/citations-consolidees.jsonl")
        cls.export_first = digest(ROOT / "consolidation/export/citations.jsonl")
        subprocess.check_call(["python3", "consolidation/scripts/consolidate.py"], cwd=ROOT)
        cls.second = digest(ROOT / "consolidation/catalogue/citations-consolidees.jsonl")
        cls.export_second = digest(ROOT / "consolidation/export/citations.jsonl")

    def test_repeat_is_stable(self):
        self.assertEqual(self.first, self.second)
        self.assertEqual(self.export_first, self.export_second)

    def test_identifiers_and_statuses(self):
        rows = [json.loads(line) for line in (ROOT / "consolidation/catalogue/citations-consolidees.jsonl").read_text().splitlines()]
        ids = [row["consolidation_id"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(row["cluster_id"] for row in rows))
        self.assertFalse(any(row["personal_use_status"] == "PUBLIC_DOMAIN_CONFIRMED" for row in rows))
        self.assertTrue(all(row["public_distribution_status"] == "PUBLIC_DISTRIBUTION_REVIEW_REQUIRED" for row in rows))
        export = (ROOT / "consolidation/export/citations.jsonl").read_text().splitlines()
        self.assertEqual(len(export), len(rows))
        self.assertTrue(all(line.encode("utf-8") for line in export))

    def test_contested_originals_kept(self):
        rows = {
            row["consolidation_id"]: row
            for row in (json.loads(line) for line in (ROOT / "consolidation/catalogue/citations-consolidees.jsonl").read_text().splitlines())
        }
        notes = [json.loads(line) for line in (ROOT / "consolidation/audits/qualifications.jsonl").read_text().splitlines() if line.strip()]
        self.assertGreaterEqual(len(notes), 16)
        for note in notes:
            self.assertEqual(note["decision"], "keep_original")
            self.assertEqual(rows[note["consolidation_id"]]["text_witness"], note["original_text"])
        montaigne = rows["cons-grok_bot-w2-dd7d84e7dd98fbd8368e80da"]
        self.assertEqual(montaigne["text_witness"], "Je veux que la mort me trouve plantant mes choux.")
        self.assertEqual(montaigne["personal_use_status"], "SOURCE_OR_RIGHTS_BLOCKED")


if __name__ == "__main__":
    unittest.main()
