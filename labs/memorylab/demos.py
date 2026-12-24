"""Fourteen computed synthetic experiments."""
from dataclasses import asdict, replace
from math import comb
from .core import Event, MemoryStore, select_current, retrieve, pack_context, write_policy, follow_graph, words, render, digest
from .experiments import fixture, store_for, answer, evaluate, grade, predict, score_predictions, evidence_oracle

TITLES = ['Boundary and no memory', 'Two clocks and gold', 'Persistence and replay',
          'Write policy', 'Scoped temporal retrieval', 'Bounded context',
          'Updates and source revocation', 'Lossy consolidation', 'Graph paths',
          'Baseline comparison', 'Trust and isolation', 'Transfer capstone',
          'Representation mechanisms', 'Reproducible experiments']


def run_lesson(number, output):
    data = fixture()
    store = store_for(data)
    events = list(store.events.values())
    query = {'tenant': 'north', 'subject': 'Alice', 'key': 'city', 'valid_at': 6, 'known_at': 10}
    inputs = {'query': query}
    if number == 1:
        result = {'no_memory': predict(events, query, 'no_memory'),
                  'explicit_memory': predict(events, query),
                  'axes': {'storage': 'external event log', 'representation': 'explicit records',
                           'lifecycle': 'write/read/update/revoke', 'evaluation': 'synthetic exact-match'}}
    elif number == 2:
        result = evaluate(data)
        result['negative_control_ignore_valid_time'] = evaluate(data, 'simple_retrieval')
    elif number == 3:
        path = output / 'lesson-03-store.json'
        store.save(path)
        reloaded = MemoryStore.load(path)
        before = len(reloaded.events)
        inserted = sum(reloaded.add(e) for e in events)
        result = {'file': path.name, 'events_before': before, 'events_after_replay': len(reloaded.events),
                  'new_insertions': inserted, 'same_state': list(store.events.values()) == list(reloaded.events.values()),
                  'prediction': predict(list(reloaded.events.values()), query)}
    elif number == 4:
        decisions = [{'id': e.id, 'key': e.key, 'keep': write_policy(e)} for e in events]
        result = {'decisions': decisions, 'kept': sum(d['keep'] for d in decisions),
                  'rejected': [d['id'] for d in decisions if not d['keep']]}
    elif number == 5:
        current = store.current('north', 'Alice', 6, 10)
        result = {'unfiltered_keyword_ids': [e.id for e in retrieve(events, 'city', 'north', 'Alice', 99)],
                  'current_keyword_ids': [e.id for e in retrieve(current, 'city', 'north', 'Alice')],
                  'Alice': answer(current, 'city'), 'Bob': answer(store.current('north', 'Bob', 6, 10), 'city'),
                  'south_Alice': answer(store.current('south', 'Alice', 6, 10), 'city')}
    elif number == 6:
        current = store.current('north', 'Alice', 6, 10)
        ranked = retrieve(current, 'city allergy drink', 'north', 'Alice', 99)
        result = {'packed': pack_context(ranked, 6), 'candidate_ids': [e.id for e in ranked],
                  'full_history': predict(events, query, 'full_history', 6)}
    else:
        return run_advanced(number, output, inputs, data, store, events, query)
    return inputs, result


def run_representation(number, inputs, data):
    if number == 13:
        weight = 0.0
        losses = []
        for target in [1.0] * 8:
            losses.append(0.5 * (weight-target)**2)
            weight -= 0.5 * (weight-target)
        before = {'Alice': weight, 'Bob': weight}
        for target in [-1.0] * 8:
            weight -= 0.5 * (weight-target)
        after = {'Alice': weight, 'Bob': weight}
        explicit = {'Alice':1.0,'Bob':1.0}
        explicit['Alice'] = -1.0
        latent_inputs = [0.2,0.9,-0.4]
        codes = [int(x >= 0) for x in latent_inputs]
        reconstructed = [1.0 if c else -1.0 for c in codes]
        result = {'parametric_shared_feature_before': before, 'parametric_shared_feature_after': after,
                  'training_losses': losses, 'explicit_after_edit': explicit,
                  'latent_inputs': latent_inputs, 'latent_one_bit_codes': codes,
                  'latent_reconstruction': reconstructed,
                  'reconstruction_squared_error': sum((a-b)**2 for a,b in zip(latent_inputs,reconstructed)),
                  'caveat': 'Scalar fitting and quantization only; no LLM reproduction; no parameter-erasure claim.'}
        inputs['training'] = {'initial_weight':0,'learning_rate':0.5,'targets':[1.0]*8+[-1.0]*8,'shared_feature':1,'loss_formula':'0.5*(weight-target)**2'}
    elif number == 14:
        baseline, treatment = evaluate(data,'no_memory'), evaluate(data,'temporal')
        wins = sum(not a['correct'] and b['correct'] for a,b in zip(baseline['rows'],treatment['rows']))
        losses = sum(a['correct'] and not b['correct'] for a,b in zip(baseline['rows'],treatment['rows']))
        n = wins + losses
        p = min(1.0,2 * sum(comb(n,k) for k in range(min(wins,losses)+1)) / 2**n) if n else 1.0
        predictions = [r['prediction'] for r in treatment['rows']]
        result = {'experiment': {'hypothesis': 'Temporal selection improves exact match over no memory on public cases',
                                'dataset_hash': digest(data), 'budget_words':18,'seed':0,
                                'predictor':'literal answer extraction','real_model_runs':0},
                  'baseline': baseline, 'treatment': treatment,
                  'paired_sign_test': {'wins':wins,'losses':losses,'ties':len(data['queries'])-n,
                                       'two_sided_p':p,'independence_assumption':'Repeated subjects violate independence; illustrative only'},
                  'offline_prediction_score':score_predictions(data,predictions),
                  'comparability': 'Same fixture, code, query times, scope, budget, metric and predictor; oracle excluded.'}
    else:
        raise ValueError('lesson must be 01..14')
    return inputs, result


def run_advanced(number, output, inputs, data, store, events, query):
    if number == 7:
        base = Event('s1','north','Alice','office','Berlin',1,1,'source-A')
        alt = replace(base, id='s2', source='source-B')
        derived_a = Event('s3','north','Alice','destination','Berlin',1,2,'derive-A',supports=('s1',))
        derived_b = replace(derived_a, id='s4', source='derive-B', supports=('s2',))
        evidence = MemoryStore()
        for e in (base, alt, derived_a, derived_b, events[1]):
            evidence.add(e)
        evidence.revoke_source('north','source-A',3)
        one = [e.id for e in evidence.visible(3)]
        evidence.revoke_source('north','source-B',4)
        both = [e.id for e in evidence.visible(4)]
        store.add(Event('delete-city','north','Alice','city','',11,11,'request','delete'))
        result = {'history_t2': answer(store.current('north','Alice',2,12),'city'),
                  'current_after_delete': answer(store.current('north','Alice',12,12),'city'),
                  'after_revoke_A_ids': one, 'after_revoke_A_B_ids': both,
                  'snapshot_before_revoke_ids': [e.id for e in evidence.visible(2)],
                  'semantics': 'ALL supports per derived event; alternatives use independent events; logical source filtering only'}
        inputs['support_events'] = [asdict(e) for e in (base,alt,derived_a,derived_b)]
    elif number == 8:
        current = store.current('north','Alice',6,10)
        projected = [e for e in current if e.key == 'city']
        summary = ' ; '.join(render(e) for e in projected)
        old = Event('summary-old','north','Alice','summary','Paris',1,2,'summary-v1',supports=('d1',))
        store.add(old)
        stale = answer(store.current('north','Alice',6,10),'summary')
        # Explicit rebuild is required; support tracking alone handles revocation,
        # not semantic invalidation when an old event is superseded.
        store.revoke_source('north','summary-v1',10)
        store.add(Event('summary-new','north','Alice','summary',answer(projected,'city'),5,10,'summary-v2',supports=('d3',)))
        result = {'summary': summary, 'support_ids': [e.id for e in projected],
                  'raw_words': sum(len(words(render(e))) for e in current), 'summary_words': len(words(summary)),
                  'current_city_retained': answer(projected,'city') == answer(current,'city'),
                  'allergy_raw': answer(current,'allergy'), 'allergy_summary': answer(projected,'allergy'),
                  'history_t2_raw': answer(store.current('north','Alice',2,10),'city'),
                  'history_t2_from_summary': answer(select_current(projected,'north','Alice',2,10),'city'),
                  'stale_derived_before_rebuild': stale,
                  'derived_after_explicit_rebuild': answer(store.current('north','Alice',6,10),'summary')}
    elif number == 9:
        edges = [('Alice','project','Atlas'),('Atlas','owner','Bob'),('Bob','office','Paris'),
                 ('Alice','office','Berlin'),('Other','office','Rome')]
        paths = follow_graph(edges,'Alice',['project','owner','office'])
        result = {'paths': paths, 'answers': [node for node, _ in paths],
                  'flat_one_hop_office': [obj for sub,rel,obj in edges if sub=='Alice' and rel=='office'],
                  'missing_edge_negative_control': follow_graph(edges[:2] + edges[3:],'Alice',['project','owner','office'])}
        inputs['edges'] = edges
    elif number == 10:
        result = {'baselines': [evaluate(data,s,18) for s in
                               ('no_memory','recent','full_history','simple_retrieval','temporal')],
                  'privileged_oracle': evidence_oracle(data,18),
                  'label_copy_ceiling': {**score_predictions(data,[q['gold'] for q in data['queries']]),
                                         'uses_gold':True,'role':'label-copy arithmetic ceiling only'}}
    elif number == 11:
        malicious = next(e for e in events if e.key=='note')
        result = {'stored_inert_text': malicious.value, 'policy_accepts': write_policy(malicious),
                  'north_prediction': predict(events,query),
                  'south_prediction': predict(events,{**query,'tenant':'south'}),
                  'cross_tenant_support_rejected': False}
        try:
            store.add(Event('bad-support','south','Alice','derived','x',10,10,'attack',supports=('d1',)))
        except ValueError:
            result['cross_tenant_support_rejected'] = True
    elif number == 12:
        challenge = fixture('challenge_variant')
        result = {'development': evaluate(data), 'public_transfer_variant': evaluate(challenge),
                  'reference_grading': grade('reference'), 'starter_grading': grade('starter'),
                  'transfer_fixture_hash': digest(challenge),
                  'disclosure': 'Public transfer fixture; not a hidden generalization test.'}
        inputs['transfer_events'] = challenge['events']
    else:
        return run_representation(number, inputs, data)
    return inputs, result
