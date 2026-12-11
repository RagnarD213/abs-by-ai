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
    def test_capacity_placeholders(self):
        local=dict(edits={'CAP-HOLD':row('active',job='CAP-HOLD',ai='',thread='')})
        self.assertEqual(w.combine(local,local,{},{},config,900),({},[]))
        self.assertEqual(w.request_time(dict(state='active',since=100,waiting_since=12,active_since=105)),12)
        self.assertEqual(w.request_time(dict(state='active',since=100,request_at=99,waiting_since=12)),99)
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
        results={i:dict(row(),request=i+100,wait_through=90000,last_seen=90000,posted=i+90000,delay_seconds=620,events={}) for i in range(12)}
        results[2].pop("posted")
        audit=w.trial(results,10,100000)
        self.assertFalse(audit['completed'])
        self.assertEqual(len(audit['rounds']),10)
        self.assertTrue(audit['rounds'][0]['over_target'])
        results[2]['posted']=90200
        self.assertTrue(w.trial(results,10,100000)['completed'])
        self.assertFalse(w.trial(results,10,100000)['within_targets'])
        for r in results.values():r.pop('wait_through')
        self.assertFalse(w.trial(results,10,100000)['completed'])
    def test_still_render(self):
        sample={'RO-42':dict(work={'slot':[1,2,300]})}
        w.track_renders(sample,{},100)
        w.track_renders(sample,sample,1301)
        e=row('claimed',running=1,progress_at=sample['RO-42']['progress_at'])
        self.assertEqual(w.assess(e,1301,False,False,{},True),'inspect')
        changed={'RO-42':dict(work={'slot':[1,2,301]})}
        w.track_renders(changed,sample,1302)
        self.assertEqual(changed['RO-42']['progress_at'],1302)
    def test_abandoned_claim(self):
        records={};e=row('promoted')
        self.assertEqual(w.assess(e,700,False,False,records,True),'follow-up')
        records['test']['events'][e['action']].update(token='unknown',claim_until=900)
        self.assertEqual(w.assess(e,901,False,False,records,True),'escalate')
    def test_large_transcript(self):
        import sqlite3
        with tempfile.TemporaryDirectory() as folder,patch.object(w,'HOME',Path(folder)):
            root=Path(folder)/'.codex'
            root.mkdir()
            with sqlite3.connect(root/'state_5.sqlite') as db:
                db.execute('create table threads(id text,rollout_path text)')
                db.execute('insert into threads values(?,?)',(tid,str(root/'log')))
            db.close()
            with (root/'log').open('w') as f:
                def append(second,**payload):
                    print(json.dumps(dict(timestamp='1970-01-01T00:00:%02dZ'%second,type='event_msg',payload=payload)),file=f)
                for i in range(25):append(i,type='tool',value='a'*85000)
                append(25,type='task_complete',last_agent_message='http://localhost/old')
                append(26,type='user_message',message='Where is my review link?')
                append(27,type='task_complete',last_agent_message='[Watch](http://localhost/)')
                append(28,type='tool',value='x'*16500000)
            metrics={}
            self.assertEqual(w.posted(tid,'http://localhost/',20,metrics),27)
            self.assertEqual(metrics['possible_reminders'],1)
            self.assertFalse(w.posted(tid,'http://localhost/',28))
    def test_low_disk_and_gate(self):
        host=dict(host='m6',free=10,external=100,failed=['claude reviewer'],gate_at=100)
        self.assertEqual(len(w.health([host],105)),2)
        self.assertFalse(w.health([dict(host,free=25,failed=[])],105))
if __name__=='__main__':unittest.main()
