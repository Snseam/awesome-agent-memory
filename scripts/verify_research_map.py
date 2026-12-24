#!/usr/bin/env python3
"""Validate research navigation structure; edges do not establish causal support."""
import argparse
from datetime import date
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def validate_research_map(document, ledger, curriculum):
    errors = []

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
            return date.fromisoformat(value)
        except ValueError:
            errors.append(f'{label}: expected ISO date')
            return None

    def rows(value, label, nonempty=False):
        if not isinstance(value, list):
            errors.append(f'{label}: expected list')
            return []
        if nonempty and not value:
            errors.append(f'{label}: expected non-empty list')
        return value

    def ids(value, allowed, label, nonempty=True):
        seen = set()
        for item in rows(value, label, nonempty):
            if not isinstance(item, str) or item not in allowed:
                errors.append(f'{label}: unknown reference {item!r}')
            elif item in seen:
                errors.append(f'{label}: duplicate reference {item}')
            else:
                seen.add(item)

    def index(section, fields):
        result = {}
        for n, value in enumerate(rows(document.get(section), section)):
            label = f'{section}[{n}]'
            row = obj(value, ['id', *fields], label)
            identifier = row.get('id')
            if text(identifier, label + '.id'):
                if identifier in all_ids:
                    errors.append(f'{label}: duplicate ID {identifier}')
                all_ids.add(identifier)
                result[identifier] = row
        return result

    def refs(value, label):
        seen = set()
        for n, value in enumerate(rows(value, label, True)):
            ref = obj(value, ['source_id', 'locator'], f'{label}[{n}]')
            sid, locator = ref.get('source_id'), ref.get('locator')
            if not isinstance(sid, str) or sid not in sources:
                errors.append(f'{label}: unknown source_id {sid!r}')
            if text(locator, label + '.locator') and locator.strip().lower() in {'full text', '全文', 'paper', 'unknown'}:
                errors.append(f'{label}: locator must identify a passage')
            if isinstance(sid, str) and isinstance(locator, str):
                pair = (sid, locator)
                if pair in seen:
                    errors.append(f'{label}: duplicate source reference')
                seen.add(pair)

    document = obj(document, ['schema_version', 'snapshot_date', 'scope', 'selection', 'milestones',
                             'lineage_edges', 'debates', 'course_checks'], 'research_map')
    enum(document.get('schema_version'), {'1.0'}, 'schema_version')
    snapshot = day(document.get('snapshot_date'), 'snapshot_date')
    text(document.get('scope'), 'scope')
    sources = {row['id'] for row in ledger['sources']}
    claims = {row['id'] for row in ledger['claims']}
    lessons = {row['id'] for row in curriculum['lessons']}
    all_ids = set()
    selection = index('selection', ['source_id', 'url', 'decision', 'reason', 'checked_at', 'discovery_method'])
    milestones = index('milestones', ['title', 'first_publication_year', 'kind', 'source_ids', 'claim_ids', 'boundary'])
    edges = index('lineage_edges', ['from', 'to', 'type', 'source_refs', 'scope', 'causal_proof'])
    debates = index('debates', ['question', 'question_ids', 'positions', 'counterclaim_ids', 'comparison',
                              'verdict', 'conclusion', 'unresolved'])
    for identifier, row in selection.items():
        sid = row.get('source_id')
        if sid is not None and (not isinstance(sid, str) or sid not in sources):
            errors.append(f'{identifier}: unknown source_id {sid!r}')
        from urllib.parse import urlparse
        url = row.get('url')
        try:
            parsed = urlparse(url if isinstance(url, str) else '')
            valid = parsed.scheme in {'http', 'https'} and bool(parsed.netloc)
        except ValueError:
            valid = False
        if not valid:
            errors.append(f'{identifier}: invalid URL')
        enum(row.get('decision'), {'included', 'background', 'deferred'}, identifier + '.decision')
        for field in ('reason', 'discovery_method'):
            text(row.get(field), identifier + '.' + field)
        checked = day(row.get('checked_at'), identifier + '.checked_at')
        if snapshot and checked and checked > snapshot:
            errors.append(f'{identifier}: checked_at after snapshot_date')
    for identifier, row in milestones.items():
        for field in ('title', 'boundary'):
            text(row.get(field), identifier + '.' + field)
        year = row.get('first_publication_year')
        if type(year) is not int or not 1 <= year <= (snapshot.year if snapshot else 9999):
            errors.append(f'{identifier}: invalid first_publication_year')
        enum(row.get('kind'), {'precursor', 'agent_system', 'evaluation'}, identifier + '.kind')
        ids(row.get('source_ids'), sources, identifier + '.source_ids')
        ids(row.get('claim_ids'), claims, identifier + '.claim_ids')
    for identifier, row in edges.items():
        for side in ('from', 'to'):
            value = row.get(side)
            if not isinstance(value, str) or value not in milestones:
                errors.append(f'{identifier}: unknown milestone {value!r}')
        enum(row.get('type'), {'chronological', 'cites', 'explicitly_builds_on'}, identifier + '.type')
        refs(row.get('source_refs'), identifier + '.source_refs')
        text(row.get('scope'), identifier + '.scope')
        if row.get('causal_proof') is not False:
            errors.append(f'{identifier}: causal_proof must be false')
        start, end = row.get('from'), row.get('to')
        if isinstance(start, str) and isinstance(end, str) and start in milestones and end in milestones:
            if start == end:
                errors.append(f'{identifier}: self edge')
            years = [milestones[x].get('first_publication_year') for x in (start, end)]
            if row.get('type') == 'chronological' and all(type(y) is int for y in years) and years[0] > years[1]:
                errors.append(f'{identifier}: chronology must move forward')
    for identifier, row in debates.items():
        for field in ('question', 'conclusion', 'unresolved'):
            text(row.get(field), identifier + '.' + field)
        ids(row.get('question_ids'), {f'RQ{i:02}' for i in range(1, 9)}, identifier + '.question_ids')
        ids(row.get('counterclaim_ids'), claims, identifier + '.counterclaim_ids')
        enum(row.get('verdict'), {'direct_comparison', 'conditional_tradeoff', 'measurement_dispute',
                                'insufficient_comparable_evidence'}, identifier + '.verdict')
        labels = set()
        for n, value in enumerate(rows(row.get('positions'), identifier + '.positions', True)):
            label = f'{identifier}.positions[{n}]'
            position = obj(value, ['label', 'claim_ids', 'conditions'], label)
            for field in ('label', 'conditions'):
                text(position.get(field), label + '.' + field)
            name = position.get('label')
            if isinstance(name, str):
                if name in labels:
                    errors.append(f'{label}: duplicate position label')
                labels.add(name)
            ids(position.get('claim_ids'), claims, label + '.claim_ids')
        fields = ('task', 'data', 'model', 'budget', 'metric', 'design')
        comparison = obj(row.get('comparison'), fields, identifier + '.comparison')
        for field in fields:
            text(comparison.get(field), identifier + '.comparison.' + field)
    seen_lessons = set()
    for n, value in enumerate(rows(document.get('course_checks'), 'course_checks')):
        label = f'course_checks[{n}]'
        row = obj(value, ['lesson_id', 'claim_ids', 'verdict', 'boundary', 'action'], label)
        lesson = row.get('lesson_id')
        if not isinstance(lesson, str) or lesson not in lessons:
            errors.append(f'{label}: unknown lesson_id {lesson!r}')
        elif lesson in seen_lessons:
            errors.append(f'{label}: duplicate lesson_id {lesson}')
        else:
            seen_lessons.add(lesson)
        ids(row.get('claim_ids'), claims, label + '.claim_ids')
        enum(row.get('verdict'), {'already_bounded', 'revised', 'open_gap'}, label + '.verdict')
        for field in ('boundary', 'action'):
            text(row.get(field), label + '.' + field)
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args(argv)
    try:
        root = args.root.resolve()
        documents = []
        for relative in ('evidence/research-map.json', 'evidence/claims.json', 'docs/learning/curriculum.json'):
            path = (root / relative).resolve()
            if root not in path.parents:
                raise ValueError(f'input escapes repository: {relative}')
            documents.append(json.loads(path.read_text(encoding='utf-8')))
        errors = validate_research_map(*documents)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        errors = [str(exc)]
    if errors:
        print('\n'.join('FAIL: ' + error for error in errors))
        return 1
    print('PASS: research map structure and references; no causal inference or truth certification')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
