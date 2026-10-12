import inspect
import json
import sys
import tempfile
import unittest
from pathlib import Path
from random import Random

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from citation_engine import CitationEngine, JsonFileHistory, NoEligibleCitation
from citation_engine.eligibility import is_eligible
from citation_engine.model import Citation


def card(identifier, **extra):
    base = {
        "id": identifier,
        "text_witness": f"Texte {identifier}",
        "cluster_id": f"cluster-{identifier}",
        "author": f"Auteur {identifier}",
        "work_title": f"Œuvre {identifier}",
        "medium": f"Médium {identifier}",
        "franchise": f"Franchise {identifier}",
        "documentary_grade": "A",
        "personal_use_status": "PRIVATE_USE_REVIEWED",
    }
    base.update(extra)
    return base


class EngineTests(unittest.TestCase):
    def test_draw_accepts_no_sport_context(self):
        self.assertEqual(list(inspect.signature(CitationEngine.draw).parameters), ["self"])

    def test_cycle_has_no_repeat(self):
        records = [card(f"c{index}") for index in range(6)]
        engine = CitationEngine(records, rng=Random(1))
        drawn = [engine.draw().citation.id for _ in range(6)]
        self.assertEqual(len(drawn), len(set(drawn)))
        again = engine.draw()
        self.assertTrue(again.new_cycle)
        self.assertIn(again.citation.id, {item["id"] for item in records})

    def test_same_seed_repeats_and_other_seed_does_not(self):
        records = [card(f"c{index}", author=None, work_title=None, medium=None, franchise=None, theme=None) for index in range(8)]
        first = [CitationEngine(records, rng=Random(1)).draw().citation.id for _ in range(1)]
        again = [CitationEngine(records, rng=Random(1)).draw().citation.id for _ in range(1)]
        self.assertEqual(first, again)
        sequences = []
        for seed in (1, 2):
            engine = CitationEngine(records, rng=Random(seed))
            sequences.append([engine.draw().citation.id for _ in range(5)])
        self.assertNotEqual(sequences[0], sequences[1])
        self.assertNotEqual(sequences[0], [item["id"] for item in records])

    def test_author_work_and_theme_are_not_repeated_while_others_exist(self):
        records = [card(f"c{index}") for index in range(5)]
        engine = CitationEngine(records, rng=Random(3))
        drawn = [engine.draw() for _ in range(4)]
        authors = [item.citation.author for item in drawn]
        works = [item.citation.work for item in drawn]
        themes = [item.citation.theme_key for item in drawn]
        self.assertEqual(len(authors), len(set(authors)))
        self.assertEqual(len(works), len(set(works)))
        self.assertEqual(len(themes), len(set(themes)))
        self.assertTrue(all(item.relaxation == 0 for item in drawn))

    def test_variant_waits_until_the_rest_of_the_cycle(self):
        records = [
            card("v1", cluster_id="same", author="Un", work_title="Une"),
            card("v2", cluster_id="same", author="Un", work_title="Une"),
            card("other", cluster_id="other", author="Deux", work_title="Deux"),
        ]
        engine = CitationEngine(records, rng=Random(4))
        drawn = [engine.draw().citation.id for _ in range(3)]
        self.assertEqual(drawn[-1] in {"v1", "v2"}, True)
        self.assertIn("other", drawn[:-1])
        self.assertNotEqual(set(drawn[:2]), {"v1", "v2"})

    def test_variant_relaxes_when_it_is_the_only_choice(self):
        records = [
            card("v1", cluster_id="same"),
            card("v2", cluster_id="same"),
        ]
        engine = CitationEngine(records, rng=Random(5))
        first = engine.draw()
        second = engine.draw()
        self.assertNotEqual(first.citation.id, second.citation.id)
        self.assertGreaterEqual(second.relaxation, 5)

    def test_missing_metadata_does_not_block(self):
        records = [
            card("a", author=None, work_title=None, medium=None, franchise=None),
            card("b", author=None, work_title=None, medium=None, franchise=None),
        ]
        engine = CitationEngine(records, rng=Random(6))
        drawn = [engine.draw() for _ in range(2)]
        self.assertEqual({item.citation.id for item in drawn}, {"a", "b"})
        self.assertTrue(all(item.relaxation == 0 for item in drawn))

    def test_blocked_and_uncertain_are_excluded(self):
        records = [
            card("ok"),
            card("blocked", personal_use_status="SOURCE_OR_RIGHTS_BLOCKED"),
            card("unsure", personal_use_status="RIGHTS_UNCERTAIN"),
            card("bad-grade", documentary_grade="E", personal_use_status="PRIVATE_USE_REVIEWED"),
            card("empty", text_witness="  "),
        ]
        engine = CitationEngine(records, rng=Random(7))
        self.assertEqual(engine.eligible_ids, ("ok",))
        self.assertFalse(is_eligible(Citation.from_record(records[1])))
        self.assertEqual(engine.draw().citation.id, "ok")

    def test_empty_catalog_raises(self):
        engine = CitationEngine([card("blocked", personal_use_status="SOURCE_OR_RIGHTS_BLOCKED")])
        with self.assertRaises(NoEligibleCitation):
            engine.draw()

    def test_single_citation_starts_a_new_cycle(self):
        engine = CitationEngine([card("only")], rng=Random(8))
        first = engine.draw()
        second = engine.draw()
        self.assertEqual(first.citation.id, "only")
        self.assertFalse(first.new_cycle)
        self.assertTrue(second.new_cycle)
        self.assertEqual(second.citation.id, "only")

    def test_history_survives_restart(self):
        records = [card(f"c{index}") for index in range(4)]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "history.json"
            store = JsonFileHistory(path)
            first = CitationEngine(records, store=store, rng=Random(9))
            shown = first.draw().citation.id
            restarted = CitationEngine(records, store=JsonFileHistory(path), rng=Random(9))
            self.assertIn(shown, restarted.cycle_shown)
            self.assertNotEqual(restarted.draw().citation.id, shown)

    def test_new_citation_joins_the_open_cycle(self):
        engine = CitationEngine([card("old")], rng=Random(10))
        engine.draw()
        engine.replace_catalog([card("old"), card("new")])
        self.assertEqual(engine.draw().citation.id, "new")

    def test_blocking_removes_a_citation_from_future_draws(self):
        engine = CitationEngine([card("keep"), card("drop")], rng=Random(11))
        engine.replace_catalog([card("keep"), card("drop", personal_use_status="SOURCE_OR_RIGHTS_BLOCKED")])
        drawn = [engine.draw().citation.id for _ in range(3)]
        self.assertTrue(all(item == "keep" for item in drawn))

    def test_real_export_sample_stays_eligible_and_unique(self):
        path = Path(__file__).resolve().parents[2] / "consolidation/export/citations.jsonl"
        if not path.exists():
            self.skipTest("export absent")
        records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        engine = CitationEngine(records, rng=Random(12))
        self.assertGreater(len(engine.eligible_ids), 100)
        drawn = [engine.draw() for _ in range(30)]
        ids = [item.citation.id for item in drawn]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(item.citation.personal_use_status == "PRIVATE_USE_REVIEWED" for item in drawn))
        self.assertTrue(all(item.citation.grade in {"A", "B"} for item in drawn))


if __name__ == "__main__":
    unittest.main()
