"""Negative contract cases; these tests never edit evidence files."""
import copy
import json
from pathlib import Path
import unittest
from verify_evidence_atlas import validate

ROOT = Path(__file__).resolve().parents[1]


class AtlasContractTests(unittest.TestCase):
    def setUp(self):
        self.concepts = json.loads((ROOT / 'evidence/concepts.json').read_text())
        self.ledger = json.loads((ROOT / 'evidence/claims.json').read_text())

    def errors(self):
        return '\n'.join(validate(self.concepts, self.ledger, ROOT))

    def test_checked_snapshot(self):
        self.assertEqual(self.errors(), '')

    def test_duplicate_ids(self):
        self.ledger['claims'].append(copy.deepcopy(self.ledger['claims'][0]))
        self.assertIn('duplicate ID', self.errors())

    def test_unlocated_claim(self):
        self.ledger['claims'][0]['source_refs'][0]['locator'] = '全文'
        self.assertIn('locator must identify', self.errors())

    def test_unknown_reference_and_enum(self):
        self.ledger['claims'][0]['source_refs'][0]['source_id'] = 'missing'
        self.ledger['claims'][0]['status'] = 'peer_reviewed_therefore_true'
        result = self.errors()
        self.assertIn('unknown source_id', result)
        self.assertIn('invalid enum', result)

    def test_local_paths(self):
        self.ledger['sources'][0]['canonical_path'] = '../outside.md'
        self.ledger['sources'][1]['canonical_path'] = 'papers/nonexistent-atlas-test.md'
        result = self.errors()
        self.assertIn('stay inside repository', result)
        self.assertIn('missing local file', result)

    def test_hypothesis_is_not_causal_proof(self):
        claim = next(c for c in self.ledger['claims'] if c['status'] == 'curator_hypothesis')
        claim['causal_proof'] = True
        claim['claim_type'] = 'causal'
        result = self.errors()
        self.assertIn('causal_proof must be false', result)
        self.assertIn('retain hypothesis type', result)
        self.assertIn('causal_design', result)

    def test_contradiction_requires_comparable_evidence(self):
        self.ledger['relations'][0]['type'] = 'contradicts'
        result = self.errors()
        self.assertIn('comparison_basis', result)
        self.assertIn('hypothesis/note-only', result)

    def test_teaching_run_cannot_be_reproduction(self):
        relation = self.ledger['relations'][0]
        relation['type'] = 'reproduces'
        relation['run'] = {'artifact_path': 'evidence/claims.json', 'target_source_id': 'src-longmemeval-v2',
                           'result': 'matched', 'conditions': 'synthetic fixture only', 'provenance': 'teaching_demo'}
        self.assertIn('cannot be independent reproduction', self.errors())

    def test_reproduction_requires_artifact(self):
        self.ledger['claims'][0]['independently_reproduced'] = True
        self.assertIn('.run: expected object', self.errors())

    def test_unknown_concept_and_relation_endpoint(self):
        self.ledger['claims'][0]['concept_ids'] = ['unknown']
        self.ledger['relations'][0]['to'] = 'missing'
        result = self.errors()
        self.assertIn('unknown reference', result)
        self.assertIn('unknown claim endpoint', result)

    def test_missing_structure(self):
        del self.ledger['claims'][0]['scope']
        self.ledger['claims'][1]['source_refs'] = []
        result = self.errors()
        self.assertIn('missing scope', result)
        self.assertIn('requires source_refs', result)

    def test_invalid_crosswalk(self):
        self.concepts['source_taxonomies'][0]['mapping'] = 'author_said_my_teaching_labels'
        self.assertIn('invalid enum', self.errors())

    def test_malformed_types_report_errors_without_crashing(self):
        self.ledger['claims'][0]['status'] = []
        self.ledger['relations'][0]['type'] = {}
        self.ledger['sources'][0]['url'] = 'https://[invalid'
        result = self.errors()
        self.assertIn('invalid enum', result)
        self.assertIn('invalid source URL', result)

    def test_unhashable_read_scope_reports_errors_without_crashing(self):
        for read_scope in ([], {}):
            with self.subTest(read_scope=read_scope):
                self.ledger['sources'][0]['read_scope'] = read_scope
                result = self.errors()
                self.assertIn('.read_scope: invalid enum', result)
                self.assertIn('checked claim requires primary text', result)

    def test_repository_note_cannot_promote_checked_claim(self):
        self.ledger['sources'][0]['read_scope'] = 'repository_note_only'
        self.assertIn('checked claim requires primary text', self.errors())

    def test_abstract_check_cannot_claim_section_reading(self):
        self.ledger['claims'][0]['source_refs'][0]['locator'] = 'Section 5.1'
        self.assertIn('abstract-only source', self.errors())


if __name__ == '__main__':
    unittest.main()
