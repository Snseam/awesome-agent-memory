#!/usr/bin/env python3
"""Course structure and references; not learner effectiveness."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
ROOT = Path(__file__).resolve().parents[1]


def validate_manifest(data, root):
    root = Path(root).resolve()
    course = root / 'docs/learning'
    errors = []
    try:
        registry = (course / data['concept_registry']).resolve()
        if root not in registry.parents:
            raise ValueError('registry escapes repository')
        concepts = {x['id'] for x in json.loads(registry.read_text())['concepts']}
        lessons = data['lessons']
        by_id = {x['id']: x for x in lessons}
        if len(by_id) != len(lessons): errors.append('duplicate lesson id')
        if set(by_id) != {f'{i:02}' for i in range(15)}: errors.append('expected units 00-14')
        if data['run_mode'] != 'synthetic_mechanism': errors.append('invalid run mode')
        paths = set()
        for ident, row in by_id.items():
            path = (course / row['path']).resolve()
            if course not in path.parents or not path.is_file() or path.suffix != '.md':
                errors.append(f'{ident}: invalid chapter path')
            if path in paths: errors.append(f'{ident}: duplicate path')
            paths.add(path)
            if not row['concepts'] or any(c not in concepts for c in row['concepts']):
                errors.append(f'{ident}: unresolved concept')
            if any(p not in by_id for p in row['prerequisites']):
                errors.append(f'{ident}: unresolved prerequisite')
            if row['lab'] != (None if ident == '00' else ident): errors.append(f'{ident}: lab mapping')
            if row['optional'] != (ident in {'13','14'}): errors.append(f'{ident}: optional label')
        visiting, done = set(), set()
        def visit(ident):
            if ident in visiting: raise ValueError('cyclic prerequisites')
            if ident in done or ident not in by_id: return
            visiting.add(ident)
            for dependency in by_id[ident]['prerequisites']: visit(dependency)
            visiting.remove(ident)
            done.add(ident)
        for ident in by_id: visit(ident)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        errors.append(str(exc))
    return errors


def anchors(body):
    # Fenced examples are literal text, not document headings or HTML anchors.
    visible, fence = [], None
    for line in body.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence is None and marker:
            fence = marker.group(1)
            continue
        if fence is not None:
            if marker and marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence) and not line[marker.end():].strip():
                fence = None
            continue
        visible.append(line)
    body = "\n".join(visible)
    result = set(re.findall(r'(?:id|name)=["\']([^"\']+)["\']', body))
    counts = {}
    for title in re.findall(r'^#{1,6}\s+(.+)$', body, re.M):
        title = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', title)
        slug = re.sub(r'[^\w\- ]', '', title.strip().lower()).replace(' ', '-')
        number = counts.get(slug, 0)
        counts[slug] = number + 1
        result.add(slug + (f'-{number}' if number else ''))
    return result


def validate_links(root):
    root = Path(root).resolve()
    errors, checked, files = [], 0, []
    for folder in ('docs/learning','docs/research-atlas','evidence','labs/memorylab'):
        files.extend((root / folder).rglob('*.md'))
    files += [root/'docs/repository-upgrade-plan.md',root/'docs/agent-memory-survey.md']
    for path in files:
        body = path.read_text(encoding='utf-8')
        for url in re.findall(r'\]\(([^\s)]+)\)', body):
            parts = urlsplit(url)
            if parts.scheme or parts.netloc: continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path.resolve()
            checked += 1
            if target != root.resolve() and root.resolve() not in target.parents:
                errors.append(f'{path.relative_to(root)}: target escapes repository {url}')
            elif not target.exists():
                errors.append(f'{path.relative_to(root)}: missing {url}')
            elif parts.fragment and target.is_file() and target.suffix == '.md':
                if unquote(parts.fragment) not in anchors(target.read_text(encoding='utf-8')):
                    errors.append(f'{path.relative_to(root)}: missing fragment {url}')
    return errors, checked


def main():
    try:
        data = json.loads((ROOT/'docs/learning/curriculum.json').read_text())
        errors = validate_manifest(data, ROOT)
        links, count = validate_links(ROOT)
        errors.extend(links)
    except (OSError, ValueError, TypeError) as exc:
        errors, count = [str(exc)], 0
    if errors:
        print('\n'.join(errors))
        return 1
    print(f'verify_learning_path passed: 15 units, 14 labs, {count} local references')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
