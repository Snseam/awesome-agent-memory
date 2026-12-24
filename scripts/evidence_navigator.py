#!/usr/bin/env python3
"""Read-only, offline navigation of the evidence ledger and curriculum."""
import argparse
import json
from pathlib import Path
import sys

from verify_evidence_atlas import STATUSES, validate
from verify_learning_path import validate_manifest

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = {f'RQ{i:02}' for i in range(1, 9)}
BOUNDARY = ('Navigation only: source checks are not truth certification; author reports, '
            'hypotheses, scopes, limitations and reproduction flags retain their recorded meaning. '
            'Relations do not establish causal proof or transitive support. No input is modified.')


def load(root=ROOT):
    """Read fixed repository inputs only; reject symlinks escaping the repository."""
    root = Path(root).resolve()

    def read(relative):
        path = (root / relative).resolve()
        if root not in path.parents:
            raise ValueError(f'input escapes repository: {relative}')
        return json.loads(path.read_text(encoding='utf-8'))

    concepts = read('evidence/concepts.json')
    ledger = read('evidence/claims.json')
    curriculum = read('docs/learning/curriculum.json')
    if not isinstance(curriculum, dict):
        raise ValueError('curriculum: expected object')
    # The manifest helper follows this reference. Permit only the fixed registry.
    if curriculum.get('concept_registry') != '../../evidence/concepts.json':
        raise ValueError('curriculum must reference ../../evidence/concepts.json')
    errors = validate(concepts, ledger, root) + validate_manifest(curriculum, root)
    if errors:
        raise ValueError('invalid repository inputs: ' + '; '.join(errors))
    return Navigator(concepts, ledger, curriculum)


class Navigator:
    """Navigate validated documents; callers must validate before constructing directly."""
    def __init__(self, concepts, ledger, curriculum):
        self.concepts = {row['id']: row for row in concepts['concepts']}
        self.sources = {row['id']: row for row in ledger['sources']}
        self.claims = {row['id']: row for row in ledger['claims']}
        self.relations = {row['id']: row for row in ledger['relations']}
        self.lessons = curriculum['lessons']
        self.snapshot = ledger['snapshot_date']
        self.review_scope = ledger['review_scope']

    @staticmethod
    def require(values, allowed, label):
        for value in values:
            if value not in allowed:
                raise ValueError(f'unknown {label}: {value}')

    @staticmethod
    def refs(row):
        return {ref['source_id'] for ref in row['source_refs']}

    def response(self, command, claim_ids, relation_ids, **details):
        selected = set(claim_ids)
        relations = [self.relations[rid] for rid in sorted(relation_ids)]
        context = {r[side] for r in relations for side in ('from', 'to')} - selected
        claims = [self.claims[cid] for cid in sorted(selected)]
        context_claims = [self.claims[cid] for cid in sorted(context)]
        source_ids = set()
        for row in claims + context_claims + relations:
            source_ids.update(self.refs(row))
        concept_ids = {c for row in claims + context_claims for c in row['concept_ids']}
        return {
            'schema_version': '1.0', 'command': command, 'snapshot_date': self.snapshot,
            'review_scope': self.review_scope, 'boundary': BOUNDARY,
            'claims': claims, 'context_claims': context_claims, 'relations': relations,
            'sources': [self.sources[sid] for sid in sorted(source_ids)],
            'concepts': [self.concepts[cid] for cid in sorted(concept_ids)], **details,
        }

    def query(self, *, question=(), concept=(), source=(), status=()):
        filters = {'question': sorted(set(question)), 'concept': sorted(set(concept)),
                   'source': sorted(set(source)), 'status': sorted(set(status))}
        for name, allowed in [('question', QUESTIONS), ('concept', self.concepts),
                              ('source', self.sources), ('status', STATUSES)]:
            self.require(filters[name], allowed, name)
        ids = {cid for cid, row in self.claims.items()
               if set(filters['question']) <= set(row['question_ids'])
               and set(filters['concept']) <= set(row['concept_ids'])
               and set(filters['source']) <= self.refs(row)
               and all(value == row['status'] for value in filters['status'])}
        relations = {rid for rid, row in self.relations.items()
                     if row['from'] in ids or row['to'] in ids}
        return self.response('query', ids, relations, filters=filters, match_count=len(ids))

    def show(self, claim_id):
        self.require([claim_id], self.claims, 'claim')
        relations = {rid for rid, row in self.relations.items()
                     if claim_id in (row['from'], row['to'])}
        return self.response('show', {claim_id}, relations, claim_id=claim_id)

    def impact(self, source_id):
        self.require([source_id], self.sources, 'source')
        direct = {cid for cid, row in self.claims.items() if source_id in self.refs(row)}
        reasons = {}
        for rid, row in self.relations.items():
            why = []
            if source_id in self.refs(row):
                why.append('direct_relation_source_ref')
            if row['from'] in direct or row['to'] in direct:
                why.append('endpoint_has_direct_claim_source_ref')
            if why:
                reasons[rid] = why
        endpoints = {self.relations[rid][side] for rid in reasons for side in ('from', 'to')}
        concepts = {c for cid in direct | endpoints for c in self.claims[cid]['concept_ids']}
        candidates = []
        for lesson in sorted(self.lessons, key=lambda row: row['id']):
            overlap = sorted(concepts & set(lesson['concepts']))
            if overlap:
                candidates.append({'lesson': lesson, 'matching_concept_ids': overlap,
                                   'basis': 'conservative_concept_based_candidate',
                                   'confirmed_textual_dependence': False})
        result = self.response('impact', direct, reasons, source_id=source_id,
                               traversal='direct source_refs plus one-hop relation endpoints; no recursion',
                               relation_reasons={rid: reasons[rid] for rid in sorted(reasons)},
                               lesson_candidates=candidates)
        # Keep the requested source visible even when no claim or relation cites it.
        result['sources'] = sorted({row['id']: row for row in result['sources'] +
                                   [self.sources[source_id]]}.values(), key=lambda row: row['id'])
        return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    query = commands.add_parser('query', help='AND exact filters; no filters lists all claims')
    for field in ('question', 'concept', 'source', 'status'):
        query.add_argument('--' + field, action='append', default=[])
    commands.add_parser('show', help='claim and its one-hop relation context').add_argument('claim_id')
    commands.add_parser('impact', help='bounded review candidates for a source').add_argument('source_id')
    args = vars(parser.parse_args(argv))
    command = args.pop('command')
    try:
        navigator = load()
        result = getattr(navigator, command)(**args)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({'error': str(exc)}, ensure_ascii=False, sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
