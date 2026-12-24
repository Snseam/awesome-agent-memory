#!/usr/bin/env python3
"""Local evidence contract checks, not scholarly truth or remote URL validation."""
import argparse
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

STATUSES = {'source_checked', 'author_report', 'curator_hypothesis', 'repository_note_only'}
TYPES = {'descriptive', 'methodological', 'comparative', 'mechanistic', 'causal', 'hypothesis'}
RELATIONS = {'cites', 'similar_to', 'precedes', 'motivates', 'qualifies', 'distinguishes',
             'supports', 'contradicts', 'depends_on', 'extends', 'tests', 'reproduces'}


def validate(concepts, ledger, root):
    errors = []
    root = Path(root).resolve()

    def obj(value, fields, label):
        if not isinstance(value, dict):
            errors.append(f'{label}: expected object')
            return {}
        for field in fields:
            if field not in value:
                errors.append(f'{label}: missing {field}')
        return value

    def text(value, label):
        if not isinstance(value, str) or not value.strip():
            errors.append(f'{label}: expected non-empty string')
            return False
        return True

    def enum(value, allowed, label):
        if not isinstance(value, str) or value not in allowed:
            errors.append(f'{label}: invalid enum {value!r}')

    def day(value, label):
        try:
            if not isinstance(value, str) or len(value) != 10:
                raise ValueError
            date.fromisoformat(value)
        except ValueError:
            errors.append(f'{label}: expected ISO date')

    def rows(value, label):
        if not isinstance(value, list):
            errors.append(f'{label}: expected list')
            return []
        return value

    def path(value, label, nullable=False):
        if value is None and nullable:
            return
        if not text(value, label):
            return
        candidate = Path(value)
        resolved = (root / candidate).resolve()
        if candidate.is_absolute() or root not in resolved.parents:
            errors.append(f'{label}: path must stay inside repository')
        elif not resolved.is_file():
            errors.append(f'{label}: missing local file {value}')

    concepts = obj(concepts, ['schema_version', 'snapshot_date', 'concepts', 'source_taxonomies'], 'concepts')
    ledger = obj(ledger, ['schema_version', 'snapshot_date', 'review_scope', 'sources', 'claims', 'relations'], 'claims')
    for name, doc in [('concepts', concepts), ('claims', ledger)]:
        enum(doc.get('schema_version'), {'1.0'}, name + '.schema_version')
        day(doc.get('snapshot_date'), name + '.snapshot_date')
    text(ledger.get('review_scope'), 'review_scope')
    all_ids = set()

    def index(value, label):
        result = {}
        for n, item in enumerate(rows(value, label)):
            item = obj(item, ['id'], f'{label}[{n}]')
            identifier = item.get('id')
            if not text(identifier, f'{label}[{n}].id'):
                continue
            if identifier in all_ids:
                errors.append(f'{label}: duplicate ID {identifier}')
            all_ids.add(identifier)
            result[identifier] = item
        return result

    cs = index(concepts.get('concepts'), 'concepts')
    ss = index(ledger.get('sources'), 'sources')
    claims = index(ledger.get('claims'), 'claims')
    relations = index(ledger.get('relations'), 'relations')

    def refs(value, label):
        items = rows(value, label)
        if not items:
            errors.append(f'{label}: requires source_refs with locator')
        for n, item in enumerate(items):
            item = obj(item, ['source_id', 'locator'], f'{label}[{n}]')
            sid = item.get('source_id')
            if not isinstance(sid, str) or sid not in ss:
                errors.append(f'{label}: unknown source_id {sid!r}')
            locator = item.get('locator')
            if text(locator, label + '.locator') and locator.strip().lower() in {'全文', 'full text', 'paper', 'unknown'}:
                errors.append(f'{label}: locator must identify a passage')

    def ids(value, allowed, label):
        values = rows(value, label)
        if not values:
            errors.append(f'{label}: expected non-empty IDs')
        for item in values:
            if not isinstance(item, str) or item not in allowed:
                errors.append(f'{label}: unknown reference {item!r}')

    def run(value, label):
        value = obj(value, ['artifact_path', 'target_source_id', 'result', 'conditions', 'provenance'], label)
        path(value.get('artifact_path'), label + '.artifact_path')
        sid = value.get('target_source_id')
        if not isinstance(sid, str) or sid not in ss:
            errors.append(f'{label}: unknown target_source_id')
        enum(value.get('result'), {'matched', 'partial', 'failed', 'inconclusive'}, label + '.result')
        text(value.get('conditions'), label + '.conditions')
        if value.get('provenance') != 'independent_reproduction':
            errors.append(f'{label}: teaching/author run cannot be independent reproduction')

    for cid, concept in cs.items():
        obj(concept, ['label', 'definition', 'kind'], cid)
        text(concept.get('label'), cid + '.label')
        text(concept.get('definition'), cid + '.definition')
        enum(concept.get('kind'), {'teaching_concept'}, cid + '.kind')
    for sid, source in ss.items():
        obj(source, ['title', 'url', 'version', 'evidence_class', 'canonical_path', 'read_scope', 'checked_at'], sid)
        for field in ['title', 'url', 'version']:
            text(source.get(field), sid + '.' + field)
        try:
            parsed = urlparse(source.get('url') if isinstance(source.get('url'), str) else '')
            valid_url = parsed.scheme in {'https', 'http'} and bool(parsed.netloc)
        except ValueError:
            valid_url = False
        if not valid_url:
            errors.append(f'{sid}: invalid source URL')
        enum(source.get('evidence_class'), {'primary_paper', 'method_guidance', 'official_documentation',
             'paper_stub', 'maintainer_synthesis_or_inference', 'independent_reproduction_or_critique'}, sid + '.evidence_class')
        enum(source.get('read_scope'), {'abstract_checked', 'selected_sections_checked', 'full_text_checked', 'repository_note_only'}, sid + '.read_scope')
        day(source.get('checked_at'), sid + '.checked_at')
        path(source.get('canonical_path'), sid + '.canonical_path', nullable=True)
    for cid, claim in claims.items():
        obj(claim, ['statement', 'status', 'claim_type', 'source_refs', 'concept_ids', 'question_ids',
                    'scope', 'limitations', 'causal_proof', 'independently_reproduced', 'review'], cid)
        for field in ['statement', 'scope', 'limitations']:
            text(claim.get(field), cid + '.' + field)
        status = claim.get('status') if isinstance(claim.get('status'), str) else None
        enum(claim.get('status'), STATUSES, cid + '.status')
        enum(claim.get('claim_type'), TYPES, cid + '.claim_type')
        refs(claim.get('source_refs'), cid + '.source_refs')
        source_refs = claim.get('source_refs') if isinstance(claim.get('source_refs'), list) else []
        checked_refs = []
        for ref in source_refs:
            if not isinstance(ref, dict) or not isinstance(ref.get('source_id'), str):
                continue
            source = ss.get(ref['source_id'], {})
            read_scope = source.get('read_scope')
            if isinstance(read_scope, str) and read_scope in {'abstract_checked', 'selected_sections_checked', 'full_text_checked'}:
                checked_refs.append(ref)
            locator = ref.get('locator')
            if source.get('read_scope') == 'abstract_checked' and isinstance(locator, str) and not locator.lower().startswith('abstract'):
                errors.append(f'{cid}: abstract-only source cannot support a detailed section locator')
        if status in {'source_checked', 'author_report'} and not checked_refs:
            errors.append(f'{cid}: checked claim requires primary text, not repository_note_only sources')
        ids(claim.get('concept_ids'), cs, cid + '.concept_ids')
        ids(claim.get('question_ids'), {f'RQ{i:02}' for i in range(1, 9)}, cid + '.question_ids')
        if claim.get('causal_proof') is not False:
            errors.append(f'{cid}: causal_proof must be false in schema 1.0')
        if claim.get('status') == 'curator_hypothesis' and claim.get('claim_type') != 'hypothesis':
            errors.append(f'{cid}: curator_hypothesis must retain hypothesis type')
        if claim.get('claim_type') == 'causal':
            fields = ['intervention', 'comparator', 'outcome', 'identification_assumptions']
            design = obj(claim.get('causal_design'), fields, cid + '.causal_design')
            for field in fields:
                text(design.get(field), cid + '.causal_design.' + field)
        if not isinstance(claim.get('independently_reproduced'), bool):
            errors.append(f'{cid}: independently_reproduced must be boolean')
        elif claim['independently_reproduced']:
            if status in {'curator_hypothesis', 'repository_note_only'}:
                errors.append(f'{cid}: unverified claim cannot claim independent reproduction')
            run(claim.get('run'), cid + '.run')
        review = obj(claim.get('review'), ['state', 'checked_at', 'method'], cid + '.review')
        expected = {'curator_hypothesis': 'hypothesis', 'repository_note_only': 'repository_only'}.get(status, 'source_checked')
        if review.get('state') != expected:
            errors.append(f'{cid}: review state conflicts with claim status')
        day(review.get('checked_at'), cid + '.review.checked_at')
        text(review.get('method'), cid + '.review.method')
    for rid, relation in relations.items():
        obj(relation, ['from', 'type', 'to', 'source_refs', 'scope', 'comparability', 'causal_proof'], rid)
        relation_type = relation.get('type') if isinstance(relation.get('type'), str) else None
        enum(relation.get('type'), RELATIONS, rid + '.type')
        for side in ['from', 'to']:
            endpoint = relation.get(side)
            if not isinstance(endpoint, str) or endpoint not in claims:
                errors.append(f'{rid}: unknown claim endpoint {endpoint!r}')
        refs(relation.get('source_refs'), rid + '.source_refs')
        text(relation.get('scope'), rid + '.scope')
        text(relation.get('comparability'), rid + '.comparability')
        if relation.get('causal_proof') is not False:
            errors.append(f'{rid}: relation is not causal proof')
        if relation_type in {'supports', 'contradicts'}:
            fields = ['task', 'population', 'outcome', 'budget', 'design']
            basis = obj(relation.get('comparison_basis'), fields, rid + '.comparison_basis')
            for field in fields:
                text(basis.get(field), rid + '.comparison_basis.' + field)
            for side in ['from', 'to']:
                endpoint = relation.get(side)
                claim = claims.get(endpoint, {}) if isinstance(endpoint, str) else {}
                status = claim.get('status') if isinstance(claim.get('status'), str) else None
                if status in {'curator_hypothesis', 'repository_note_only'}:
                    errors.append(f'{rid}: hypothesis/note-only endpoint requires motivates/tests')
        if relation.get('type') == 'reproduces':
            run(relation.get('run'), rid + '.run')
    for n, mapping in enumerate(rows(concepts.get('source_taxonomies'), 'source_taxonomies')):
        label = f'source_taxonomies[{n}]'
        mapping = obj(mapping, ['source_id', 'locator', 'axes', 'teaching_concept_ids', 'mapping', 'mapping_note'], label)
        refs([mapping], label)
        ids(mapping.get('teaching_concept_ids'), cs, label + '.teaching_concept_ids')
        enum(mapping.get('mapping'), {'exact_match', 'broader_than', 'narrower_than', 'related_to', 'uncertain'}, label + '.mapping')
        text(mapping.get('mapping_note'), label + '.mapping_note')
        axes = mapping.get('axes')
        if not isinstance(axes, dict) or not axes:
            errors.append(f'{label}: expected non-empty axes object')
        else:
            for axis, members in axes.items():
                text(axis, label + '.axis')
                if not isinstance(members, list) or not members or any(not isinstance(x, str) or not x.strip() for x in members):
                    errors.append(f'{label}: expected non-empty axis member strings')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        concepts = json.loads((args.root / 'evidence/concepts.json').read_text())
        ledger = json.loads((args.root / 'evidence/claims.json').read_text())
    except (OSError, json.JSONDecodeError) as exc:
        print(f'FAIL: {exc}')
        return 1
    errors = validate(concepts, ledger, args.root)
    if errors:
        print('\n'.join('FAIL: ' + error for error in errors))
        return 1
    print(f"PASS: {len(concepts['concepts'])} concepts, {len(ledger['sources'])} sources, "
          f"{len(ledger['claims'])} claims, {len(ledger['relations'])} relations; structure only, no truth certification")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
