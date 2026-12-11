import json,sys,unittest,time,os,tempfile
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).parent))
import watch as w
tid='11111111-1111-4111-8111-111111111111'
config={'thread':tid,'bindings':{},'since':10}
def row(state='waiting',**kw):
    return dict(dict(key='test',job='RO-42',request=12,since=100,last=100,host='m6',ai='codex',thread=tid,
                     state=state,review=200,link='http://127.0.0.1:10552/'),**kw)
class Continuity(unittest.TestCase):
    def test_bulking(self):
        self.assertEqual(w.classify(row(),850,False,False),'restore-check')
        self.assertEqual(w.classify(row('promoted'),410,False,False),'verify-start')
        self.assertEqual(w.classify(row('stalled'),6000,False,False),'verify-start')
    def test_l22(self):
        self.assertEqual(w.classify(row('active',finished=130,code=0),240,False,False),'check-result')
        self.assertEqual(w.classify(row('active',exit_time=130,code=1),240,False,False),'check-result')
    def test_late_review(self):
        self.assertEqual(w.classify(row('with-dan'),271,False,False),'check-delivery')
        self.assertEqual(w.classify(row('needs-dan'),271,False,False),'check-delivery')
    def test_chest_flies(self):
        records={}
        with patch.object(w,'posted',return_value=567):
            self.assertIsNone(w.assess(row('with-dan'),600,False,True,records,True))
            self.assertEqual(records['test']['delay_seconds'],367)
        with patch.object(w,'posted',return_value=0):
            self.assertEqual(w.assess(row('with-dan',review=1200),1400,False,False,records,True),'follow-up')
    def test_one_retry(self):
        records={};e=row('promoted')
        self.assertEqual(w.assess(e,700,False,False,records,True),'follow-up')
        entry=records['test']['events'][e['action']]
        entry['sent']=701
        self.assertIsNone(w.assess(e,800,False,False,records,True))
        self.assertEqual(w.assess(e,1400,False,False,records,True),'escalate')
        entry['resolved']=1500
        self.assertIsNone(w.assess(e,1600,False,False,records,True))
    def test_active_and_claimed(self):
        self.assertEqual(w.classify(row('active',running=1),6000,False,False),'rendering')
        self.assertEqual(w.classify(row('active',queued=1),6000,False,False),'render-wait')
        self.assertEqual(w.classify(row('claimed'),610,False,False),'worker')
        self.assertEqual(w.classify(row('claimed'),1400,False,False),'check-worker')
        self.assertEqual(w.classify(row('active',reboot=True),1800,False,False),'verify-owner')
        self.assertEqual(w.classify(row('active'),1800,False,False),'check-progress')
    def test_never_start_held_or_duplicate(self):
        local=dict(edits={'RO-42':row()})
        other=dict(edits={})
        for hold in (dict(hold='srm'),dict(state='uploaded')):
            self.assertFalse(w.combine(local,other,{},dict({'RO-42':hold}),config,900)[0])
        self.assertFalse(w.combine(local,local,{},{},config,900)[0])
    def test_batch_over_worker(self):
        local=dict(edits={'RO-42':row()},render={})
        b=dict(enabled=True,jobs={'RO-42-R10':dict(id='RO-42',title='R8',request_thread=tid,queued_at=15,
             status='claimed',executor='codex',placement='m6',visible_round=8,round=10,claim=dict(owner='m6',heartbeat=800))})
        jobs,_=w.combine(local,dict(edits={}),dict(batch=b),{},config,900)
        self.assertEqual(jobs['RO-42']['visible'],8)
        self.assertEqual(jobs['RO-42']['batch'],'batch')
    def test_wrong_job_and_stale(self):
        a=(tid,'test','RO-42','FREQ=MINUTELY;INTERVAL=5',300000,None)
        self.assertTrue(w.verified([a],tid,'RO-42',100))
        self.assertFalse(w.verified([a],tid,'RO-4',100))
        self.assertFalse(w.verified([a],tid,'RO-42',1000))
    def test_disconnect(self):
        with tempfile.TemporaryDirectory() as d, patch.object(w,'ROOT',Path(d)),patch.object(w,'HOST','m6'), \
             patch.object(w,'capture',return_value={}),patch.object(w,'health',return_value=[]), \
             patch.object(w,'ssh',side_effect=TimeoutError('offline')):
            result=w.scan(config,800,False)
            self.assertFalse(result['actions'])
            self.assertIn('Recovery paused',result['alerts'][0])
    def test_trial_keeps_slow_rounds(self):
        results={i:dict(row(),request=i+100,last_seen=90000,posted=i+90000,delay_seconds=620,events={}) for i in range(12)}
        results[2].pop("posted")
        audit=w.trial(results,10,100000)
        self.assertFalse(audit['completed'])
        self.assertEqual(len(audit['rounds']),10)
        self.assertTrue(audit['rounds'][0]['over_target'])
        results[2]['posted']=90200
        self.assertTrue(w.trial(results,10,100000)['completed'])
    def test_low_disk_and_gate(self):
        host=dict(host='m6',free=10,external=100,failed=['claude reviewer'],gate_at=100)
        self.assertEqual(len(w.health([host],105)),2)
        self.assertFalse(w.health([dict(host,free=25,failed=[])],105))
if __name__=='__main__':unittest.main()
