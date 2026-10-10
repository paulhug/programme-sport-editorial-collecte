import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import audit_discovery
import collect


class DiscoveryTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = dict(title='Synthetic page', url='https://example.org/article%3D1',
                           access='opened', author=None, character=None, work=None,
                           translation_fr=None, quote='Four synthetic words here')

    def save(self):
        collect.write(self.root / 'research/discovery/cycle-001.json',
                      json.dumps(dict(status='PENDING_ATTRIBUTION_REVIEW', sources=[self.source])))

    def test_pending_leads_are_never_candidate_admissions(self):
        self.save()
        self.assertEqual(0, audit_discovery.audit(self.root)['candidates_admitted_automatically'])
        self.assertFalse((self.root / 'data/candidates.jsonl').exists())

    def test_encoded_alias_cannot_evade_combined_source_budget(self):
        self.source['quote'] = ' '.join(['new'] * 10)
        self.save()
        collect.write(self.root / 'sources/manifest.json',
                      json.dumps([dict(id='existing', url='https://example.org/article=1')]))
        collect.write_rows(self.root / 'data/candidates.jsonl',
                           [dict(source_id='existing', text_witness=' '.join(['old'] * 16))])
        with self.assertRaisesRegex(ValueError, 'Combined quotation budget'):
            audit_discovery.audit(self.root)

    def test_automatic_author_claim_is_rejected(self):
        self.source['author'] = 'Invented attribution'
        self.save()
        with self.assertRaisesRegex(ValueError, 'Automatic attribution'):
            audit_discovery.audit(self.root)


if __name__ == '__main__':
    unittest.main()
