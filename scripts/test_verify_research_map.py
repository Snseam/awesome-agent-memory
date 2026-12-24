"""Research map integrity and malformed-input regressions."""
import copy
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from verify_research_map import main, validate_research_map


def fixture():
    return {
        'schema_version': '1.0', 'snapshot_date': '2026-01-01', 'scope': 'Navigation only',
        'selection': [{'id': 'sel', 'source_id': 's', 'url': 'https://example.com/paper',
                       'decision': 'included', 'reason': 'primary source', 'checked_at': '2026-01-01',
                       'discovery_method': 'citation search'}],
        'milestones': [{'id': 'm1', 'title': 'Earlier', 'first_publication_year': 2020,
                        'kind': 'precursor', 'source_ids': ['s'], 'claim_ids': ['c'], 'boundary': 'limited'},
                       {'id': 'm2', 'title': 'Later', 'first_publication_year': 2021,
                        'kind': 'evaluation', 'source_ids': ['s'], 'claim_ids': ['h'], 'boundary': 'limited'}],
        'lineage_edges': [{'id': 'e', 'from': 'm1', 'to': 'm2', 'type': 'chronological',
                           'source_refs': [{'source_id': 's', 'locator': 'Section 1'}],
                           'scope': 'dates only', 'causal_proof': False}],
        'debates': [{'id': 'd', 'question': 'Does it help?', 'question_ids': ['RQ01'],
                     'positions': [{'label': 'conditional', 'claim_ids': ['c'], 'conditions': 'fixed model'}],
                     'counterclaim_ids': ['h'],
                     'comparison': dict.fromkeys(('task', 'data', 'model', 'budget', 'metric', 'design'), 'unmatched'),
                     'verdict': 'insufficient_comparable_evidence', 'conclusion': 'Unresolved', 'unresolved': 'need controls'}],
        'course_checks': [{'lesson_id': 'lesson-01', 'claim_ids': ['c'], 'verdict': 'already_bounded',
                           'boundary': 'synthetic only', 'action': 'retain limitation'}]}


class ResearchMapTests(unittest.TestCase):
    ledger = {'sources': [{'id': 's'}], 'claims': [{'id': 'c'}, {'id': 'h'}]}
    curriculum = {'lessons': [{'id': 'lesson-01'}]}

    def validate(self, document):
        return validate_research_map(document, self.ledger, self.curriculum)

    def test_valid_and_empty_sections(self):
        self.assertEqual(self.validate(fixture()), [])
        document = fixture()
        for section in ('selection', 'milestones', 'lineage_edges', 'debates', 'course_checks'):
            document[section] = []
        self.assertEqual(self.validate(document), [])

    def test_malformed_values_return_errors_without_crashing(self):
        for value in (None, [], 1, 'bad', {}, {'milestones': [None, {'id': []}]}):
            with self.subTest(value=value):
                self.assertTrue(self.validate(value))
        document = fixture()
        for section in ('selection', 'milestones', 'lineage_edges', 'debates', 'course_checks'):
            for value in (None, {}, [None], [{'id': []}]):
                broken = copy.deepcopy(document)
                broken[section] = value
                with self.subTest(section=section, value=value):
                    self.assertTrue(self.validate(broken))

    def test_references_types_duplicates_dates_and_boundaries(self):
        cases = [
            ('selection', 0, 'source_id', 'missing'), ('selection', 0, 'checked_at', '2026-02-01'),
            ('selection', 0, 'url', 'file:///etc/passwd'), ('selection', 0, 'decision', []),
            ('milestones', 0, 'source_ids', ['missing']), ('milestones', 0, 'claim_ids', ['missing']),
            ('milestones', 0, 'claim_ids', ['c', 'c']), ('milestones', 0, 'first_publication_year', True),
            ('milestones', 0, 'first_publication_year', 2027), ('milestones', 0, 'boundary', ''),
            ('lineage_edges', 0, 'from', 'missing'), ('lineage_edges', 0, 'causal_proof', True),
            ('lineage_edges', 0, 'source_refs', [{'source_id': 's', 'locator': 'full text'}]),
            ('lineage_edges', 0, 'source_refs', [{'source_id': 'missing', 'locator': 'Section 1'}]),
            ('debates', 0, 'positions', []), ('debates', 0, 'counterclaim_ids', []),
            ('debates', 0, 'question_ids', ['RQ99']), ('debates', 0, 'comparison', {}),
            ('debates', 0, 'verdict', 'proven'), ('course_checks', 0, 'lesson_id', 'missing'),
        ]
        for section, index, field, value in cases:
            document = fixture()
            document[section][index][field] = value
            with self.subTest(section=section, field=field, value=value):
                self.assertTrue(self.validate(document))
        document = fixture()
        document['milestones'][0]['first_publication_year'] = 2022
        self.assertTrue(any('chronology' in e for e in self.validate(document)))
        document = fixture()
        document['milestones'][1]['id'] = 'm1'
        self.assertTrue(any('duplicate ID' in e for e in self.validate(document)))
        document = fixture()
        document['course_checks'] *= 2
        self.assertTrue(any('duplicate lesson' in e for e in self.validate(document)))

    def test_cli_malformed_json_and_nonobject_fail_cleanly(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'evidence').mkdir()
            (root / 'docs/learning').mkdir(parents=True)
            (root / 'evidence/claims.json').write_text(json.dumps(self.ledger))
            (root / 'docs/learning/curriculum.json').write_text(json.dumps(self.curriculum))
            for body in ('{', 'null', '[]'):
                (root / 'evidence/research-map.json').write_text(body)
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    self.assertEqual(main(['--root', folder]), 1)
                self.assertIn('FAIL:', output.getvalue())


if __name__ == '__main__':
    unittest.main()
