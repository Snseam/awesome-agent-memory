"""Offline navigator contracts; fixtures stay in memory, repository inputs stay untouched."""
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import subprocess
import shutil
import sys
import unittest
from unittest.mock import patch

from evidence_navigator import ROOT, load


class NavigatorTests(unittest.TestCase):
    def setUp(self):
        self.nav = load()

    def test_exact_and_filters_and_preserved_records(self):
        claim = next(iter(self.nav.claims.values()))
        result = self.nav.query(question=[claim['question_ids'][0]],
                                concept=[claim['concept_ids'][0]],
                                source=[claim['source_refs'][0]['source_id']], status=[claim['status']])
        self.assertIn(claim, result['claims'])
        for row in result['claims']:
            self.assertEqual(row, self.nav.claims[row['id']])
            self.assertIn(claim['question_ids'][0], row['question_ids'])
            self.assertIn(claim['concept_ids'][0], row['concept_ids'])
            self.assertEqual(row['status'], claim['status'])
        for source in result['sources']:
            self.assertEqual(source, self.nav.sources[source['id']])

    def test_unknown_filters_and_identifiers_fail(self):
        for field in ('question', 'concept', 'source', 'status'):
            for value in ('missing', '../../etc/passwd', ''):
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    self.nav.query(**{field: [value]})
        with self.assertRaises(ValueError):
            self.nav.show('missing')
        with self.assertRaises(ValueError):
            self.nav.impact('missing')

    def test_empty_intersection_is_success_not_fallback(self):
        result = self.nav.query(status=['author_report', 'curator_hypothesis'])
        self.assertEqual(result['match_count'], 0)
        for field in ('claims', 'context_claims', 'relations', 'sources', 'concepts'):
            self.assertEqual(result[field], [])

    def test_every_status_scope_and_flags_are_retained(self):
        for status in {row['status'] for row in self.nav.claims.values()}:
            result = self.nav.query(status=[status])
            self.assertTrue(result['claims'])
            for row in result['claims']:
                self.assertEqual(row, self.nav.claims[row['id']])
                for field in ('scope', 'limitations', 'causal_proof', 'independently_reproduced', 'review'):
                    self.assertEqual(row[field], self.nav.claims[row['id']][field])

    def test_show_includes_complete_endpoint_and_source_context(self):
        relation = next(iter(self.nav.relations.values()))
        result = self.nav.show(relation['from'])
        self.assertIn(relation, result['relations'])
        rows = result['claims'] + result['context_claims']
        self.assertIn(self.nav.claims[relation['to']], rows)
        sources = {row['id'] for row in result['sources']}
        for row in rows + result['relations']:
            self.assertTrue(self.nav.refs(row) <= sources)

    def test_relation_direct_sources_and_no_transitive_expansion(self):
        nav = copy.deepcopy(self.nav)
        source_id = next(iter(nav.sources))
        other_source = next(sid for sid in nav.sources if sid != source_id)
        claims = list(nav.claims.values())[:3]
        for row in nav.claims.values():
            row['source_refs'] = [{'source_id': other_source, 'locator': 'fixture passage'}]
        first = copy.deepcopy(next(iter(nav.relations.values())))
        first.update(id='direct-relation', **{'from': claims[0]['id'], 'to': claims[1]['id']},
                     source_refs=[{'source_id': source_id, 'locator': 'direct relation passage'}])
        second = copy.deepcopy(first)
        second.update(id='unrelated-next-hop', **{'from': claims[1]['id'], 'to': claims[2]['id']},
                      source_refs=[{'source_id': other_source, 'locator': 'other passage'}])
        nav.relations = {row['id']: row for row in (first, second)}
        result = nav.impact(source_id)
        self.assertEqual(result['claims'], [])
        self.assertEqual(result['relations'], [first])
        self.assertEqual(result['relation_reasons'], {'direct-relation': ['direct_relation_source_ref']})
        self.assertEqual({r['id'] for r in result['context_claims']}, {claims[0]['id'], claims[1]['id']})
        self.assertTrue(result['lesson_candidates'])
        for candidate in result['lesson_candidates']:
            self.assertFalse(candidate['confirmed_textual_dependence'])
            self.assertEqual(candidate['basis'], 'conservative_concept_based_candidate')
            self.assertTrue(candidate['matching_concept_ids'])

    def test_impact_endpoint_reason(self):
        relation = next(iter(self.nav.relations.values()))
        source_id = self.nav.claims[relation['from']]['source_refs'][0]['source_id']
        result = self.nav.impact(source_id)
        self.assertIn('endpoint_has_direct_claim_source_ref', result['relation_reasons'][relation['id']])

    def test_cli_deterministic_and_no_input_writes(self):
        paths = [ROOT / path for path in ('evidence/concepts.json', 'evidence/claims.json',
                                          'docs/learning/curriculum.json')]
        def hashes():
            return [hashlib.sha256(path.read_bytes()).hexdigest() for path in paths]
        before = hashes()
        command = [sys.executable, '-B', str(ROOT / 'scripts/evidence_navigator.py'), 'query', '--concept', 'retrieval']
        first = subprocess.run(command, capture_output=True, text=True, check=True)
        second = subprocess.run(command, capture_output=True, text=True, check=True)
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(hashes(), before)
        self.assertEqual(first.stderr, '')
        self.assertEqual(json.loads(first.stdout)['command'], 'query')
        bad = subprocess.run(command + ['--source', '/etc/passwd'], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 2)
        self.assertEqual(bad.stdout, '')
        self.assertIn('unknown source', json.loads(bad.stderr)['error'])

    def test_fixed_inputs_cannot_follow_external_symlinks(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            repo = base / 'repo'
            (repo / 'evidence').mkdir(parents=True)
            outside = base / 'outside.json'
            outside.write_text('{}')
            (repo / 'evidence/concepts.json').symlink_to(outside)
            with self.assertRaisesRegex(ValueError, 'input escapes repository'):
                load(repo)

    def test_manifest_cannot_redirect_registry_read(self):
        read_text = Path.read_text
        def redirected(path, *args, **kwargs):
            body = read_text(path, *args, **kwargs)
            if path == ROOT / 'docs/learning/curriculum.json':
                data = json.loads(body)
                data['concept_registry'] = '/etc/passwd'
                return json.dumps(data)
            return body
        with patch.object(Path, 'read_text', redirected), patch('evidence_navigator.validate_manifest') as verifier:
            with self.assertRaisesRegex(ValueError, 'curriculum must reference'):
                load()
            verifier.assert_not_called()

    def test_cli_rejects_non_object_curriculum_as_json_error(self):
        with tempfile.TemporaryDirectory() as folder:
            repo = Path(folder)
            (repo / 'scripts').mkdir()
            (repo / 'evidence').mkdir()
            (repo / 'docs/learning').mkdir(parents=True)
            for filename in ('evidence_navigator.py', 'verify_evidence_atlas.py', 'verify_learning_path.py'):
                shutil.copy2(ROOT / 'scripts' / filename, repo / 'scripts' / filename)
            for filename in ('concepts.json', 'claims.json'):
                shutil.copy2(ROOT / 'evidence' / filename, repo / 'evidence' / filename)
            for invalid in ([], None, 1, 'not an object'):
                with self.subTest(curriculum=invalid):
                    (repo / 'docs/learning/curriculum.json').write_text(json.dumps(invalid))
                    result = subprocess.run(
                        [sys.executable, '-B', str(repo / 'scripts/evidence_navigator.py'), 'query'],
                        capture_output=True, text=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, '')
                    self.assertEqual(json.loads(result.stderr), {'error': 'curriculum: expected object'})

    def test_map_preserves_status_scope_and_explicit_links_only(self):
        from test_verify_research_map import fixture
        document = fixture()
        claims = list(self.nav.claims.values())[:2]
        source = next(iter(self.nav.sources))
        for row in document['milestones']:
            row['claim_ids'] = [claims[0]['id']]
            row['source_ids'] = [source]
        document['debates'][0]['positions'][0]['claim_ids'] = [claims[0]['id']]
        document['debates'][0]['counterclaim_ids'] = [claims[1]['id']]
        self.nav.research_map = document
        result = self.nav.map(debate='d')
        self.assertEqual(result['research_map']['debates'], document['debates'])
        self.assertEqual(result['research_map']['milestones'], [])
        self.assertEqual(result['research_map']['lineage_edges'], [])
        self.assertEqual(result['relations'], [])
        self.assertEqual(result['context_claims'], [])
        self.assertEqual(result['claims'], sorted(claims, key=lambda row: row['id']))
        for row in result['claims']:
            self.assertEqual(row, self.nav.claims[row['id']])
        for row in result['sources']:
            self.assertEqual(row, self.nav.sources[row['id']])
        milestone = self.nav.map(milestone='m1')
        self.assertEqual(milestone['research_map']['milestones'], [document['milestones'][0]])
        self.assertEqual(milestone['claims'], [claims[0]])
        for kwargs in ({'debate': 'missing'}, {'milestone': 'missing'}, {'debate': 'd', 'milestone': 'm1'}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                self.nav.map(**kwargs)

    def test_map_validation_is_opt_in_and_rejects_malformed_document(self):
        # Existing commands must work even when a fixture has no map file.
        original = Path.read_text
        def missing_map(path, *args, **kwargs):
            if path.name == 'research-map.json':
                raise FileNotFoundError('map intentionally absent')
            return original(path, *args, **kwargs)
        with patch.object(Path, 'read_text', missing_map):
            self.assertTrue(load().claims)
            with self.assertRaises(FileNotFoundError):
                load(include_map=True)
        def invalid_map(path, *args, **kwargs):
            if path.name == 'research-map.json':
                return '[]'
            return original(path, *args, **kwargs)
        with patch.object(Path, 'read_text', invalid_map):
            with self.assertRaisesRegex(ValueError, 'invalid research map'):
                load(include_map=True)

    def test_validation_failure_prevents_navigation(self):
        with patch('evidence_navigator.validate', return_value=['fixture invalid']), self.assertRaises(ValueError):
            load()
        with patch('evidence_navigator.validate_manifest', return_value=['fixture invalid']), self.assertRaises(ValueError):
            load()


if __name__ == '__main__':
    unittest.main()
