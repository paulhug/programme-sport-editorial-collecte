import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.qualify_citations import qualify, normalized, hexdigest

class QualificationTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(normalized("Été ! D’accord"), normalized("ete d accord"))

    def test_structural_gate_and_quality_flags(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'data').mkdir(); (root/'sources').mkdir(); (root/'batches').mkdir()
            source = {"id":"test", "url":"https://example.org/source", "nature":"secondary"}
            (root/'sources'/'manifest-minimax-9201.json').write_text(json.dumps([source]))
            phrase = "John DiMaggio: Bender (seasons 1-7), various characters."
            rec = {"id":"w2-"+'a'*24, "lot":"9201", "text_witness":phrase,
                   "verification":"opened_text_match",
                   "proof":{"url":source['url'], "nature":"secondary", "excerpt_sha256":hexdigest(phrase)},
                   "source_id":"test", "kind":"real_quote", "author":None,
                   "protected":True, "work":{"title":"Futurama", "medium":"SERIES"},
                   "reference":"caractère -1"}
            (root/'data'/'candidates-minimax-9201.part-01.jsonl').write_text(json.dumps(rec)+'\n')
            for n in range(9201,9207):
                (root/'batches'/f'lot-{n}.json').write_text(
                    json.dumps({"candidate_ids":[rec['id']] if n==9201 else [], "rejected_ids":[]}))
            report, rows = qualify(root,[])
            self.assertEqual(report['status'], 'STRUCTURAL_GATE_PASSED_REVIEW_REQUIRED')
            self.assertEqual(report['candidate_rows'],1)
            for warning in ('REAL_QUOTE_NO_AUTHOR','MAY_BE_CAST_LIST','RIGHTS_REVIEW','NO_EXACT_BOOK_OFFSET'):
                self.assertIn(warning,rows[0]['review'])

    def test_digest_mismatch_blocks(self):
        with TemporaryDirectory() as directory:
            root=Path(directory)
            (root/'data').mkdir(); (root/'sources').mkdir(); (root/'batches').mkdir()
            rec={"id":"w2-"+'a'*24, "lot":"9201", "text_witness":"A long enough authentic phrase",
                 "verification":"opened_text_match",
                 "proof":{"url":"https://e.org","excerpt_sha256":"bad"}, "source_id":"test"}
            (root/'data'/'candidates-minimax-9201.part-01.jsonl').write_text(json.dumps(rec)+'\n')
            (root/'sources'/'manifest-minimax-9201.json').write_text(
                json.dumps([{"id":"test","url":"https://e.org"}]))
            for n in range(9201,9207):
                (root/'batches'/f'lot-{n}.json').write_text(
                    json.dumps({"candidate_ids":[rec['id']] if n==9201 else []}))
            report, rows = qualify(root,[])
            self.assertEqual(report['status'],'BLOCKED')
            self.assertIn('PROOF_DIGEST_MISMATCH',rows[0]['hard'])

if __name__=="__main__":
    unittest.main()
