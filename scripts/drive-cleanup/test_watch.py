import tempfile, unittest
from unittest.mock import patch,Mock
import reclaim,watch,duplicates
from watch import *

def status(d,n):
    return {'disks':{d:{'actual':n,'projected':n,'short':max(0,LIMIT[d][1]-n)}},'live':[],'proof':{},'errors':{}}

class Watch(unittest.TestCase):
    def test_limits(self):
        for d,(start,goal) in LIMIT.items():
            for delta in [1,0,-.001]:
                now=status(d,start+delta)
                self.assertEqual(bool(due(now,{})),delta<0)
            now=status(d,start+1)
            now['disks'][d]['projected']=start-.01
            self.assertEqual(due(now,{}),[d])
            s={}
            settle(now,s)
            self.assertFalse(due(now,json.loads(json.dumps(s))))
            self.assertFalse(due(dict(now,disks={}),s))
            self.assertIn(d,s['incidents'])
            self.assertFalse(due(status(d,start),s))
            self.assertEqual(due(now,s),[d])

    def test_priority_and_retries(self):
        now=status('M2',100)
        now['disks']['M6']=dict(actual=100,projected=101)
        self.assertEqual(due(now,{}),['M6','M2'])
        now['disks']['Extreme']=dict(actual=71,projected=-1)
        self.assertEqual(due(now,{})[0],'Extreme')
        s={}
        settle(now,s)
        now['live']=['j']
        self.assertFalse(due(now,s))
        now['live']=[]
        self.assertTrue(due(now,s))
        settle(now,s)
        now['disks']['M2']=dict(actual=75,projected=63)
        self.assertTrue(due(now,s))

    def test_booking(self):
        row=dict(host='m2',free={'Extreme':320},booked={'Job':{'drive':'Extreme','remaining_gb':4}},live={'Job':'waiting'},
                 locations={'Job':['Extreme']},waiting={'Job':dict(since=1,need_gb=15)},proof=[],errors={},
                 extra=[dict(id='job',drive='Extreme',placement='m2',workdir=None,need_gb=15,additional_gb=5),
                        dict(id='Other',drive='Extreme',placement='m2',workdir=None,need_gb=15,additional_gb=None)])
        self.assertEqual(project([row,row])['disks']['Extreme']['projected'],296)
        self.assertTrue(due(project([row]),{}))

    def test_mismatch(self):
        with patch.object(subprocess,'check_output',return_value=plistlib.dumps({'VolumeUUID':'wrong'})):
            with self.assertRaises(ValueError):local(EXT,'expected')

    def test_failure_and_questions(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(watch,'ROOT',Path(tmp)),patch.object(watch,'notify') as n:
            p=Path(tmp)
            s={'running':'stale'}
            for i in range(4):failure(s,'failed')
            self.assertNotIn('running',s)
            self.assertGreater(s['retry'],time.time()+3500)
            n.assert_called_once()
            item=dict(paths=['/test'],identity='test',count=1,gb=1,unclear='why',copies=[],consequence='test',recommendation='keep')
            write(p/'questions.json',[item])
            a={}
            k=pending(p,a)[0]
            self.assertEqual(a[k]['state'],'pending')
            self.assertFalse(pending(p,a))
            decision(k,'approve',a)
            self.assertFalse(pending(p,a))
            with self.assertRaises(ValueError):decision(k,'keep',a)

    def test_safety(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(reclaim,'ROOT',Path(tmp).resolve()):
            p=Path(tmp).resolve()
            a,b=p/'src',p/'copy'
            a.write_bytes(b'abcd')
            b.write_bytes(b'efgh')
            with self.assertRaises(ValueError):relocate(a,b,lambda:None,True)
            self.assertEqual(a.read_bytes(),b'abcd')
            def broken():
                if (p/'partial').exists():raise InterruptedError()
            with self.assertRaises(InterruptedError):relocate(a,p/'partial',broken)
            self.assertFalse(a.is_symlink())
            def change():
                if (p/'change').exists():a.write_bytes(b'changed')
            with self.assertRaises(ValueError):relocate(a,p/'change',change)
            self.assertEqual(a.read_bytes(),b'changed')
            (p/'link').symlink_to(p/'missing')
            with self.assertRaises(ValueError):stamp(p/'link')
            with self.assertRaises(ValueError):relocate(a,p/'blocked',lambda:require(False,'active'))
            relocate(a,p/'good',lambda:None)
            self.assertTrue(a.samefile(p/'good'))
            c=p/'duplicate'
            c.write_bytes(b'changed')
            relocate(c,p/'good',lambda:None,True)
            self.assertTrue(c.samefile(a))
            for f in ('one','two'):
                (p/f).mkdir()
                (p/f/'item').write_bytes(b'hello')
            duplicates.same(p/'one',p/'two')
            (p/'two'/'extra').touch()
            with self.assertRaises(ValueError):duplicates.same(p/'one',p/'two')

    @patch.object(watch,'archive_window',return_value=False)
    def test_launch(self,window):
        with tempfile.TemporaryDirectory() as tmp,patch.object(watch,'ROOT',Path(tmp)),patch.object(watch,'notify') as send,patch.object(watch,'archives',return_value=contextlib.nullcontext(None)):
            p=Path(tmp)
            (p/'routine.md').write_text('fixture')
            now=status('M6',121)
            def fake(prompt,folder,peer,fixture):
                (folder/'receipt.md').write_text('test')
                return 'OK'
            with patch.object(watch,'snapshot',return_value=now),patch.object(watch,'launch',side_effect=fake) as model:
                work()
                work()
                model.assert_called_once()
                send.assert_called_once()
                self.assertTrue((p/'latest.txt').is_file())
                with mutex(p/'worker.lock'):
                    with self.assertRaises(BlockingIOError):work()
                work()
                model.assert_called_once()
                store={'batch':dict(state='pending',item={'identity':'unchanged','paths':['fixture']})}
                decision('batch','approve',store)
                write(p/'approvals.json',store)
                work()
                self.assertEqual(model.call_count,2)
                self.assertEqual(read(p/'approvals.json')['batch']['state'],'reviewed')
                self.assertEqual(read(Path(read(p/'state.json')['receipt'])/'approved.json')['batch']['identity'],'unchanged')
                work()
                self.assertEqual(model.call_count,2)

    def test_disposable(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp).resolve()
            a=d/'tmp_pack_123456'
            a.write_bytes(b'PACKfixture')
            os.utime(a,(1,1))
            with patch.object(reclaim,'ROOT',d),patch.object(reclaim,'HOME',d),patch.object(reclaim,'garbage',return_value={a}),patch.object(reclaim,'busy',return_value=str(a)),patch.object(subprocess,'run') as cmd:
                reclaim.disposable()
                self.assertTrue(a.exists())
                with patch.object(reclaim,'busy',return_value=''):
                    reclaim.disposable()
                self.assertFalse(a.exists())
                cmd.assert_called_once()

if __name__=='__main__':unittest.main()
