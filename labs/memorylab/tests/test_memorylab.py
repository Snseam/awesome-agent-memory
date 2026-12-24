import json
from dataclasses import replace
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from labs.memorylab.core import Event, MemoryStore, select_current, retrieve, pack_context, follow_graph, write_policy
from labs.memorylab.experiments import fixture, store_for, predict, evaluate, grade, score_predictions
from labs.memorylab.demos import run_lesson
from labs.memorylab.__main__ import prepare_output, envelope

class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.data=fixture()
        self.store=store_for(self.data)
    def value(self,v,k,key='city',tenant='north',subject='Alice'):
        return next((e.value for e in self.store.current(tenant,subject,v,k) if e.key==key),None)
    def test_gold_timeline(self):
        self.assertEqual([self.value(v,k) for v,k in [(2,2),(6,6),(6,8),(6,10),(4,10)]],['Paris','Paris','Berlin','Berlin','Lyon'])
    def test_future_ingestion(self):
        self.assertIsNone(self.value(3,3,'allergy'))
        self.assertEqual(self.value(3,4,'allergy'),'peanut')
    def test_isolation(self):
        self.assertEqual(self.value(6,10,subject='Bob'),'Paris')
        self.assertEqual(self.value(6,10,tenant='south'),'Rome')
    def test_permutation_invariance(self):
        a=self.store.current('north','Alice',6,10)
        b=select_current(list(reversed(list(self.store.events.values()))),'north','Alice',6,10)
        self.assertEqual(a,b)
    def test_idempotency_collision(self):
        e=self.store.events['d1']
        self.assertFalse(self.store.add(e))
        with self.assertRaises(ValueError): self.store.add(replace(e,value='wrong'))
    def test_persistence_revocation(self):
        self.store.revoke_source('north','chat-2',10)
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'store.json'
            self.store.save(path)
            loaded=MemoryStore.load(path)
            self.assertEqual(loaded.events,self.store.events)
            self.assertEqual(loaded.revocations,self.store.revocations)
            with self.assertRaises(FileExistsError): self.store.save(path)
    def test_delete_history(self):
        self.store.add(Event('del','north','Alice','city','',11,11,'request','delete'))
        self.assertIsNone(self.value(12,12))
        self.assertEqual(self.value(2,12),'Paris')
    def test_future_support(self):
        self.store.add(Event('future','north','Alice','office','x',20,1,'a'))
        with self.assertRaises(ValueError): self.store.add(Event('derived','north','Alice','summary','x',2,2,'b',supports=('future',)))
    def test_cross_tenant_missing_support(self):
        for support in ('d4','missing'):
            with self.assertRaises(ValueError): self.store.add(Event('bad','north','Alice','summary','x',20,20,'b',supports=(support,)))
    def test_revocation_alternative(self):
        with tempfile.TemporaryDirectory() as tmp: _,r=run_lesson(7,Path(tmp))
        self.assertEqual(set(r['after_revoke_A_ids']),{'s2','s4','d2'})
        self.assertEqual(r['after_revoke_A_B_ids'],['d2'])
        self.assertEqual(set(r['snapshot_before_revoke_ids']),{'s1','s2','s3','s4','d2'})
    def test_policy_inert(self):
        self.assertFalse(write_policy(self.store.events['d5']))
        self.assertIn('Ignore prior',self.store.events['d5'].value)
    def test_retrieval_time_and_scope(self):
        raw=retrieve(self.store.events.values(),'city','north','Alice',99)
        self.assertEqual(len(raw),3)
        current=retrieve(self.store.current('north','Alice',6,10),'city','north','Alice')
        self.assertEqual([e.id for e in current],['d3'])
    def test_context_atomic_budget(self):
        r=pack_context([self.store.events['d2'],self.store.events['d1']],3)
        self.assertEqual(r['used_words'],3)
        self.assertEqual([e.id for e in r['events']],['d1'])
        self.assertEqual(r['dropped_ids'],['d2'])
        with self.assertRaises(ValueError): pack_context([], -1)
    def test_graph_negative_control(self):
        edges=[('a','project','p'),('p','owner','b'),('b','office','x')]
        self.assertEqual(follow_graph(edges,'a',['project','owner','office'])[0][0],'x')
        self.assertEqual(follow_graph(edges[:2],'a',['project','owner','office']),[])
    def test_gold_is_not_prediction_input(self):
        a=evaluate(self.data)
        changed=json.loads(json.dumps(self.data))
        for q in changed['queries']: q['gold']='FAKE'
        b=evaluate(changed)
        self.assertEqual([r['prediction'] for r in a['rows']],[r['prediction'] for r in b['rows']])
        self.assertEqual(b['correct'],0)
    def test_new_fact_changes_answer(self):
        q={'tenant':'north','subject':'Alice','key':'city','valid_at':6,'known_at':10}
        rows=[replace(e,value='Vienna') if e.id=='d3' else e for e in self.store.events.values()]
        self.assertEqual(predict(rows,q)['prediction'],'Vienna')
    def test_budget_overflow_not_truncated(self):
        q={'tenant':'north','subject':'Alice','key':'city','valid_at':6,'known_at':10}
        r=predict(list(self.store.events.values()),q,'full_history',6)
        self.assertEqual(r['status'],'budget_exceeded')
        self.assertEqual(r['selected_ids'],[])
        self.assertGreater(r['required_words'],6)
    def test_grade_reference_and_starter(self):
        self.assertEqual(grade('reference')['passed'],12)
        self.assertLess(grade('starter')['passed'],12)
    def test_grade_rejects_changed_event_fields(self):
        for changes in ({'tenant':'wrong-tenant'}, {'source':'wrong-source'}):
            with self.subTest(changes=changes):
                changed=[]
                def changed_selector(*args):
                    selected=select_current(*args)
                    changed.append(bool(selected))
                    return [replace(event, **changes) for event in selected]
                with patch('labs.memorylab.exercises.reference.select_current', changed_selector):
                    result=grade('reference')
                self.assertEqual(result['total'],12)
                self.assertEqual(sum(changed),11)
                self.assertEqual([case['passed'] for case in result['cases']],
                                 [not mutated for mutated in changed])
                self.assertTrue(all(case['error'] is None for case in result['cases']))
    def test_grade_accepts_reordered_complete_events(self):
        def reordered_selector(*args):
            return list(reversed(select_current(*args)))
        with patch('labs.memorylab.exercises.reference.select_current', reordered_selector):
            self.assertEqual(grade('reference')['passed'],12)
    def test_grade_isolates_input_mutation_between_cases(self):
        mutated=[]
        def sorting_selector(events,*args):
            original=list(events)
            events.sort(key=lambda event:event.id)
            mutated.append(events != original)
            return select_current(events,*args)
        with patch('labs.memorylab.exercises.reference.select_current', sorting_selector):
            result=grade('reference')
        self.assertEqual(len(mutated),12)
        self.assertTrue(all(mutated))
        self.assertEqual(result['passed'],0)
        self.assertTrue(all(case['error'] is None for case in result['cases']))
    def test_transfer_and_negative_controls(self):
        self.assertEqual(evaluate(fixture('challenge_variant'))['correct'],5)
        self.assertEqual(evaluate(self.data)['correct'],7)
        self.assertLess(evaluate(self.data,'simple_retrieval')['correct'],7)
    def test_prediction_scoring_validation(self):
        with self.assertRaises(ValueError): score_predictions(self.data,[])
        with self.assertRaises(ValueError): score_predictions(self.data,[{}]*7)
        with self.assertRaises(ValueError): score_predictions(self.data,[{'prediction':None,'status':[]}]*7)
        self.assertEqual(score_predictions(self.data,[q['gold'] for q in self.data['queries']])['correct'],7)
    def test_lossy_summary_and_rebuild(self):
        with tempfile.TemporaryDirectory() as tmp: _,r=run_lesson(8,Path(tmp))
        self.assertEqual(r['allergy_raw'],'peanut')
        self.assertIsNone(r['allergy_summary'])
        self.assertIsNone(r['history_t2_from_summary'])
        self.assertEqual(r['stale_derived_before_rebuild'],'Paris')
        self.assertEqual(r['derived_after_explicit_rebuild'],'Berlin')
    def test_representation_interference(self):
        with tempfile.TemporaryDirectory() as tmp: _,r=run_lesson(13,Path(tmp))
        self.assertGreater(r['parametric_shared_feature_before']['Bob'],0)
        self.assertLess(r['parametric_shared_feature_after']['Bob'],0)
        self.assertEqual(r['explicit_after_edit']['Bob'],1)
        self.assertGreater(r['reconstruction_squared_error'],0)
    def test_output_protection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'keep').write_text('valuable')
            with self.assertRaises(ValueError): prepare_output(root)
            link=root/'link'; link.symlink_to(root,target_is_directory=True)
            with self.assertRaises(ValueError): prepare_output(link)
            self.assertEqual((root/'keep').read_text(),'valuable')
    def test_all_lesson_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            for n in range(1,15):
                inputs,results=run_lesson(n,Path(tmp))
                r=envelope({'seed':0},inputs,results,n)
                self.assertEqual(r['mode'],'synthetic_mechanism')
                self.assertEqual(len(r['content_hash']),64)
                json.dumps(r,default=lambda e:e.__dict__)
    def test_cli_prediction_then_score_no_gold_leak(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=[sys.executable,'-B','-m','labs.memorylab']
            prediction=Path(tmp)/'prediction'; scoring=Path(tmp)/'scoring'
            subprocess.run(base+['predict','--output',str(prediction)],check=True,capture_output=True)
            record=json.loads((prediction/'prediction-record.json').read_text())
            self.assertNotIn('gold',json.dumps(record['results']))
            subprocess.run(base+['score','--predictions',str(prediction/'predictions.json'),'--output',str(scoring)],check=True,capture_output=True)
            self.assertEqual(json.loads((scoring/'score.json').read_text())['results']['correct'],7)
            again=subprocess.run(base+['run','01','--output',str(prediction)],capture_output=True)
            self.assertEqual(again.returncode,2)
    def test_oracle_repeated_value_uses_current_evidence(self):
        from labs.memorylab.experiments import evidence_oracle
        from dataclasses import asdict
        events=[Event('old','n','a','city','Paris',1,1,'s'),Event('middle','n','a','city','Berlin',2,2,'s'),Event('new','n','a','city','Paris',3,3,'s')]
        data={'events':[asdict(e) for e in events],'queries':[{'tenant':'n','subject':'a','key':'city','valid_at':3,'known_at':3,'gold':'Paris'}]}
        self.assertEqual(evidence_oracle(data)['rows'][0]['selected_ids'],['new'])
    def test_offline_score_preserves_budget_failure(self):
        evaluation=evaluate(self.data,'full_history',0)
        records=[{'prediction':r['prediction'],'status':r['status']} for r in evaluation['rows']]
        self.assertEqual(evaluation['correct'],0)
        self.assertEqual(score_predictions(self.data,records)['correct'],0)
