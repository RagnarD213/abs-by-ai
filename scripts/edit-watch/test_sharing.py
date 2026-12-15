"""Fixture-only whole-edit admission tests. No launches, no user state."""
import json, os, sys, tempfile, time, unittest, uuid
from pathlib import Path
from unittest.mock import patch
SHARED=Path(__file__).resolve().parents[2]/'.claude/skills/_shared'
sys.path[:0]=[str(SHARED/n) for n in ('editcap','renderq','xreview','chroma-key')]
import editcap as ec
import sharing as sh
import renderq as rq

A,B,C='WV-08','WV-11','RA-55'
class Fixture(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d=d=Path(tmp.name)
        env=patch.dict(os.environ,dict(EDITCAP_DIR=str(d/'ec'),GATE_DIR=str(d/'rq'),EDITROUTE_DIR=str(d),
            EDIT_PRIORITY_DIR=str(d),EDIT_STORAGE_DIR=str(d),EDITROUTE_HOST='m6',EDITCAP_MAX='1',
            GATE_MEM='20,0',GATE_SETTLE='0',GATE_HEADROOM_S='0',GATE_UNMANAGED='0',
            EDIT_OWNER='one',EDIT_BATCH_TOKEN='',EDITCAP_NO_RENDERQ=''))
        env.start();self.addCleanup(env.stop)
        for obj,k,v in [(ec,'DIR',d/'ec'),(rq,'DIR',d/'rq'),(ec,'CAP',1),(ec,'JOBS_FILE',d/'jobs.json')]:
            p=patch.object(obj,k,v);p.start();self.addCleanup(p.stop)
        rq._ensure()
        ec.main(['sharing','enable'])
        self.token='one'
    def rows(self):
        return ec._load()['edits']
    def event(self,action,job=A,**kw):
        return sh.signal(ec,job,action,self.token,**kw)
    def begin(self,j=A):
        return self.event('begin',j,number=3,digest='a'*64)
    def pair(self,m2=False):
        if m2:
            os.environ.update(EDITCAP_MAX='2',EDITROUTE_HOST='m2')
            self.assertEqual(ec.acquire(C)[0],0)
        self.assertEqual(ec.acquire(A)[0],0)
        self.assertEqual(ec.acquire(B)[0],3)
        self.begin()
        self.assertEqual(self.rows()[B]['loan'],A)
    def test_historical_and_handback(self):
        for m2 in (False,True):
            self.pair(m2)
            for name in ('neon','astra','opus','fable'):
                self.event('start',model=name)
            self.assertEqual(len(self.rows()[A]['share']['models']),4)
            self.assertEqual(ec.acquire(A,heartbeat=True)[0],0)
            self.assertEqual(ec.acquire(A)[0],3)
            self.event('feedback')
            self.event('feedback')
            self.assertEqual(self.event('return'),'active')
            self.assertEqual(self.rows()[B]['state'],'paused')
            ec.release(A,review=True)
            self.assertEqual(self.rows()[B]['state'],'active')
            self.assertNotIn('share',self.rows()[A])
            if m2:self.assertEqual(self.rows()[C]['state'],'active')
            ec._save(ec._empty())
    def test_external(self):
        ec.acquire(A);ec.acquire(B)
        def monitor():
            self.assertEqual(self.rows()[B]['loan'],A)
            return 42
        self.assertEqual(sh.external_wait(ec,A,'generation','ack',monitor),42)
        self.assertEqual(self.rows()[A]['state'],'active')
        self.assertEqual(self.rows()[B]['state'],'paused')
        self.assertFalse(sh.permitted(dict(self.rows()[B],state='active',loan=A),dict(owner=sh.owner(ec),epoch=self.rows()[B]['epoch'],pool='heavy',unit=76)))

    def test_clean_and_retry(self):
        self.pair()
        self.event('incomplete')
        with self.assertRaises(ValueError):self.event('clean')
        self.token='two';self.begin()
        with self.assertRaises(ValueError):sh.signal(ec,A,'feedback','one')
        self.event('feedback');self.event('clean')
        self.assertNotIn('loan',self.rows()[B])
        self.assertEqual(self.rows()[A]['state'],'checked')
    def test_disable(self):
        self.pair();ec.main(['sharing','disable'])
        self.assertNotIn('loan',self.rows()[B])
        self.event('feedback')
        self.assertEqual(self.event('return'),'returning')
        ec.release(B);self.assertEqual(self.rows()[A]['state'],'active')
    def test_lost_owner_and_expiry(self):
        self.pair()
        with patch.dict(os.environ,EDIT_OWNER='other'):
            self.assertEqual(ec.acquire(A)[0],3)
            with self.assertRaises(ValueError):self.event('feedback')
        r=ec._load()
        r['edits'][A]['share']['pid']=99999999
        ec.settle(r,time.time(),{},ec.Calendar())
        self.assertEqual(r['edits'][A]['share']['phase'],'incomplete')
        ec.settle(r,time.time()+ec.LEASE_S+10,{},ec.Calendar())
        self.assertFalse(ec.occupancy(r,{}))
    def test_unclaimed_and_legacy(self):
        ec.acquire(A);ec.acquire(B)
        r=ec._load()
        r['edits'][B].update(waiter_pid=os.getpid(),waiter_scheduler_version=5)
        ec._save(r)
        self.assertEqual(self.begin(),'active')
        self.assertEqual(self.rows()[B]['state'],'waiting')
    def test_batch(self):
        with patch.dict(os.environ,EDIT_BATCH_TOKEN='test-token'):
            self.pair()
            self.event('feedback')
            self.assertEqual(self.event('return'),'active')
    def test_deferred_unit(self):
        self.pair()
        for unit,allowed in [(0,False),(30,True),(85,False)]:
            self.assertEqual(sh.permitted(self.rows()[B],dict(rq.fields(B,'heavy',unit),pool='heavy')),allowed)
        with patch.dict(os.environ,GATE_REVIEW_CHECK='1'):
            with rq.slot('sheet',pool='light',group=A):
                self.assertEqual(ec.occupancy(ec._load(),ec.renderq_activity()),{B})
    def test_drain(self):
        ec.acquire(A);ec.acquire(B)
        with rq.slot('existing',group=A):
            self.assertEqual(self.begin(),'active')
            self.assertEqual(self.rows()[B]['state'],'waiting')
        self.event('feedback')
        self.assertEqual(self.rows()[B]['loan'],A)
    def test_restart(self):
        self.pair(); self.event('feedback')
        with rq.slot('piece',group=B,unit=10):
            self.assertEqual(self.event('return'),'returning')
            self.assertEqual(self.rows()[B]['stop_for'],A)
        reg=ec.settle(ec._load(),*ec._context())
        self.assertEqual(reg['edits'][A]['state'],'active')
        self.assertEqual(reg['edits'][B]['state'],'paused')
    def test_no_chain(self):
        self.pair()
        self.token='second';self.begin(B)
        self.assertFalse(ec.occupancy(ec._load(),{}))
        self.assertEqual(ec.acquire(C)[0],0)
        self.assertEqual(self.rows()[C]['loan'],A)
        self.token='one';self.event('feedback')
        self.assertEqual(self.event('return'),'active')
        self.assertEqual(ec.occupancy(ec._load(),{}),{A})

    def test_attempt_context_and_variants(self):
        import xreview,queue_review
        ec.acquire(A)
        with xreview.loan(A,3,'e'*64,30) as event:
            event('start',model='astra')
            self.assertEqual(self.rows()[A]['share']['models'],['astra'])
            event('end',model='astra');event('feedback')
        self.assertEqual(self.rows()[A]['share']['phase'],'feedback')
        with self.assertRaises(RuntimeError):
            with xreview.loan(A,3,'b'*64,30):
                raise RuntimeError('simulated timeout')
        self.assertEqual(self.rows()[A]['share']['phase'],'incomplete')
        request=dict(id=A,directory=str(self.d),report=str(self.d/'out'),round=3,
                     editor='opus',brief='plan',title='test',kind='VSL',videos={'a.mp4':'b'*64})
        with patch.object(queue_review.subprocess,'run') as run:
            run.return_value.returncode=2
            with self.assertRaises(ValueError):queue_review.run(request)
            self.assertEqual(run.call_args.kwargs['env']['EDIT_REVIEW_JOB'],A)

    def test_concurrent_claims(self):
        from concurrent.futures import ThreadPoolExecutor
        ec.acquire(A);self.begin()
        with ThreadPoolExecutor(4) as pool:
            results=list(pool.map(lambda j:ec.acquire(j)[0],['DS-41','DS-42','DS-43','DS-44']))
        self.assertEqual(results.count(0),1)
        self.assertEqual(sum(bool(e.get('loan')) for e in self.rows().values()),1)

    def test_both_returns_and_unclaimed(self):
        os.environ.update(EDITCAP_MAX='2',EDITROUTE_HOST='m2')
        ec.acquire(A);ec.acquire(B);ec.acquire(C);ec.acquire('DS-66')
        self.begin();self.event('feedback')
        self.begin(B);self.event('feedback',B)
        self.assertEqual(len(ec.occupancy(ec._load(),{})),2)
        with patch.object(ec,'renderq_activity',return_value={j:dict(running=1,live=1) for j in [C,'DS-66']}):
            self.assertEqual(self.event('return'),'returning')
            self.assertEqual(self.event('return',B),'returning')
        r=ec.settle(ec._load(),*ec._context())
        self.assertEqual(ec.occupancy(r,{}),{A,B})
        ec.settle(r,time.time()+sh.CLAIM+1,{},ec.Calendar())
        self.assertFalse({A,B}&ec.occupancy(r,{}))

    def test_overrun_and_cancel(self):
        self.pair();self.event('feedback')
        with rq.slot('piece',group=B,unit=45):
            self.assertEqual(self.event('return'),'returning')
            self.assertEqual(self.event('clean'),'checked')
            self.assertFalse(self.rows()[B].get('stop_for'))
        ec.release(A)
        self.assertEqual(self.rows()[B]['state'],'active')

    def test_overrun_measurement(self):
        self.pair();self.event('feedback');self.event('return')
        r=ec._load();e=r['edits'][A]
        sh.started(ec,r,e,{},e['share']['requested']+135)
        self.assertTrue(ec._load()['log'][-1]['overrun'])

    def test_priority_hold_and_no_automatic_wait_after_release(self):
        ec.acquire(A);ec.acquire(B)
        with patch.object(ec,'load_jobs',return_value={B:{'hold':'owner hold'}}):
            self.begin()
            self.assertEqual(self.rows()[B]['state'],'waiting')
        ec.release(A,review=True)
        self.assertEqual(ec.wait(A),3)
        self.assertEqual(self.rows()[A]['state'],'with-dan')

    def test_indivisible_yields_to_bounded(self):
        self.pair()
        with patch.object(ec,'renderq_activity',return_value={B:dict(live=1,running=0,indivisible=True,pending=True)}):
            ec.acquire(C)
            self.assertEqual(self.rows()[B]['state'],'paused')
            self.assertEqual(self.rows()[C]['loan'],A)

if __name__=='__main__':unittest.main()
