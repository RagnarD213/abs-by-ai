"""Public display of review states, including mixed workers and uncertain samples."""
import json, os, subprocess, time, unittest
import test_dashboard as fixtures
import desk_records

class Sharing(unittest.TestCase):
    setUpClass=classmethod(fixtures.Scratch.setUpClass.__func__)
    tearDownClass=classmethod(fixtures.Scratch.tearDownClass.__func__)
    setUp=fixtures.Scratch.setUp
    snap=fixtures.Scratch.snap
    def test_feedback_and_privacy(self):
        now=time.time()
        a=dict(job='WV-08',state='review',title='Greens VSL',owner='PRIVATE',share=dict(
            phase='review',candidate='PRIVATE',pid=os.getpid(),deadline=now+10,models=['neon','PRIVATE'],
            birth=subprocess.check_output(['ps','-p',str(os.getpid()),'-o','lstart='],text=True).strip()))
        b=dict(job='WV-11',state='active',title='Upsell 3',loan='WV-08')
        def sample():
            fixtures.put(self.ec/'registry.json',dict(version=1,edits={e['job']:e for e in (a,b)}))
            s=self.snap()
            self.assertNotIn('PRIVATE',json.dumps(s))
            self.assertEqual(s['used'],1)
            return s
        s=sample()
        self.assertEqual(s['jobs'][0]['models'],['Neon'])
        self.assertEqual(s['jobs'][0]['peer'],'Upsell 3')
        self.assertEqual(s['jobs'][1]['peer'],'Greens VSL')
        a['share']['phase']='feedback'
        self.assertEqual(sample()['jobs'][0]['models'],[])
        a.update(state='returning');a['share'].update(phase='returning',requested=now-125)
        b['stop_for']='WV-08'
        s=sample()
        self.assertEqual(s['jobs'][1]['phase'],'finishing')
        s['route']['line']=['WV-08','WV-11']
        hosts=dict(m6=dict(data=s,age=0),m2=dict(data={'jobs':[]},age=0))
        self.assertEqual(len(desk_records.reconcile(hosts)[3]),1)
        hosts['m6']['error']='unreachable'
        self.assertEqual(desk_records.reconcile(hosts)[0]['m6']['data']['jobs'][0]['phase'],'unknown')
        b['stop_for']='WV-99'
        self.assertIn('Conflicting slot records',sample()['issues'])

    def test_sparse_settings(self):
        fixtures.put(self.rq/'features.json',dict(fairness=True,edit_watch_rotation=True))
        self.assertIs(self.snap()['priorityEnabled'],False)
        fixtures.put(self.rq/'features.json',dict(fairness='yes'))
        self.assertIn('Feature settings unknown',self.snap()['issues'])
