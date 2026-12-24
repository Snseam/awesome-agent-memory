"""Deterministic predictors; gold is used only by separate scoring."""
from .core import Event, MemoryStore, pack_context, retrieve, select_current, words, render
from collections import Counter
import json
from pathlib import Path

FIXTURES = Path(__file__).parent / 'fixtures'


def fixture(name='development'):
    return json.loads((FIXTURES / (name + '.json')).read_text(encoding='utf-8'))


def store_for(data):
    store = MemoryStore()
    for row in data['events']:
        store.add(Event(**row))
    return store


def answer(events, key):
    return next((e.value for e in events if e.key == key), None)


def predict(events, query, strategy='temporal', budget=18):
    """Same scope/ingestion visibility/budget. Full history never truncates."""
    tenant, subject = query['tenant'], query['subject']
    log = [e for e in events if (e.tenant, e.subject) == (tenant, subject)
           and e.ingested_at <= query['known_at']]
    if strategy == 'no_memory':
        candidates = []
    elif strategy == 'recent':
        candidates = sorted(log, key=lambda e: (e.ingested_at, e.id), reverse=True)[:1]
    elif strategy == 'full_history':
        cost = sum(len(words(render(e))) for e in log)
        if cost > budget:
            return {'prediction': None, 'status': 'budget_exceeded', 'used_words': 0,
                    'required_words': cost, 'selected_ids': []}
        candidates = sorted(log, key=lambda e: (e.ingested_at, e.id), reverse=True)
    elif strategy == 'simple_retrieval':
        candidates = retrieve(log, query['key'], tenant, subject, limit=99)
    elif strategy == 'temporal':
        current = select_current(log, tenant, subject, query['valid_at'], query['known_at'])
        candidates = retrieve(current, query['key'], tenant, subject, limit=99)
    else:
        raise ValueError('unknown strategy')
    packed = pack_context(candidates, budget)
    return {'prediction': answer(packed['events'], query['key']), 'status': 'ok',
            'used_words': packed['used_words'], 'selected_ids': [e.id for e in packed['events']],
            'dropped_ids': packed['dropped_ids']}


def evaluate(data, strategy='temporal', budget=18):
    events = [Event(**e) for e in data['events']]
    rows = []
    for item in data['queries']:
        query = {k: v for k, v in item.items() if k != 'gold'}
        result = predict(events, query, strategy, budget)
        rows.append({'query': query, **result, 'gold': item['gold'],
                     'correct': result['status'] == 'ok' and result['prediction'] == item['gold']})
    hits = sum(r['correct'] for r in rows)
    return {'strategy': strategy, 'budget_words': budget, 'correct': hits,
            'total': len(rows), 'accuracy': hits / len(rows), 'rows': rows}


def grade(implementation):
    from importlib import import_module
    selector = import_module('.exercises.' + implementation, __package__).select_current
    cases = []
    for name in ('development', 'challenge_variant'):
        data = fixture(name)
        records = tuple(Event(**e) for e in reversed(data['events']))
        for item in data['queries']:
            events = list(records)
            query = {k: v for k, v in item.items() if k != 'gold'}
            original = list(events)
            try:
                chosen = selector(events, query['tenant'], query['subject'], query['valid_at'], query['known_at'])
                value = answer(chosen, query['key'])
                expected = select_current(original, query['tenant'], query['subject'], query['valid_at'], query['known_at'])
                passed = (value == item['gold'] and Counter(chosen) == Counter(expected)
                          and events == original)
                error = None
            except Exception as exc:
                passed, value, error = False, None, type(exc).__name__ + ': ' + str(exc)
            cases.append({'fixture': name, 'query': query, 'prediction': value,
                          'gold': item['gold'], 'passed': passed, 'error': error})
    return {'implementation': implementation, 'passed': sum(c['passed'] for c in cases),
            'total': len(cases), 'cases': cases,
            'disclosure': 'Published development and transfer cases; no hidden-test claim.'}


def score_predictions(data, predictions):
    if not isinstance(predictions, list) or len(predictions) != len(data['queries']):
        raise ValueError('predictions must be a JSON list matching query count')
    normalized = []
    for p in predictions:
        if isinstance(p,dict):
            if (set(p) != {'prediction','status'} or not isinstance(p['status'],str)
                    or p['status'] not in {'ok','budget_exceeded','error'}):
                raise ValueError('prediction record requires prediction/status')
            value,status = p['prediction'],p['status']
        else:
            value,status = p,'ok'
        if value is not None and not isinstance(value,str):
            raise ValueError('prediction must be a string or null')
        normalized.append((value,status))
    correct = [status == 'ok' and value == q['gold']
               for (value,status),q in zip(normalized,data['queries'])]
    return {'correct': sum(correct), 'total': len(correct), 'per_query': correct,
            'predictions': predictions, 'accuracy': sum(correct) / len(correct)}


def evidence_oracle(data, budget=18):
    """Privileged gold-guided evidence selection; never an ordinary predictor."""
    events = [Event(**e) for e in data['events']]
    rows = []
    for q in data['queries']:
        current = select_current(events,q['tenant'],q['subject'],q['valid_at'],q['known_at'])
        candidates = [e for e in current if (e.tenant,e.subject,e.key,e.value) ==
                      (q['tenant'],q['subject'],q['key'],q['gold']) and
                      e.valid_from <= q['valid_at'] and e.ingested_at <= q['known_at']]
        packed = pack_context(candidates[:1],budget)
        rows.append({'selected_ids':[e.id for e in packed['events']],
                     'prediction':answer(packed['events'],q['key']), 'used_words':packed['used_words']})
    return {**score_predictions(data,[r['prediction'] for r in rows]),'rows':rows,
            'uses_gold':True,'budget_words':budget,
            'role':'gold-guided evidence oracle, same literal reader and budget; privileged diagnostic only'}
