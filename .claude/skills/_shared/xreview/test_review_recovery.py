"""Synthetic native scopes and expired meter tests. No live calls or permits."""
import io,json,tempfile,time,unittest,urllib.error
from pathlib import Path
from unittest.mock import patch
import budget
import fable_optin as f

class Matching(unittest.TestCase):
    ref='codex:abababab-abab-abab-abab-abababababab'
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.task=self.root/'HANDOFF-SAMPLE-R5.md'
        self.task.write_text('editroute.py pick WV-17 --kind VSL --round 5\neditcap.py acquire WV-17')
        self.row=dict(wake=self.ref.split(':')[1],job='WV-17',ai='codex',state='active')
        self.reg=self.root/'registry.json'
        self.reg.write_text(json.dumps({'edits':{'WV-17':self.row}}))
        self.turns=[('1','Example film Round 5. Start now.\n'+str(self.task)+'\\\n',time.time()),
                    ('2',"You're authorized for two Fable reviews and as many reviews with other AIs as you want",time.time())]
        for m in (patch.object(f,'native_turns',return_value=('Sample R5',self.turns)),
                  patch.object(f,'REGISTRY',self.reg),patch.object(f,'PROJECTS',self.root)):
            m.start()
            self.addCleanup(m.stop)
    def request(self,k='WV-17',n=5):
        return f.find_request(self.ref,k,n)
    def test_latest_replaces_pair(self):
        self.assertEqual(self.request()['exports'],2)
        self.turns.append(('3','I want you to do a Fable review and check every cut.',time.time()))
        self.assertEqual(self.request()['step'],'3')
        self.assertNotIn('exports',self.request())
        self.turns.append(('4','Do not do a Fable review.',time.time()))
        with self.assertRaises(ValueError):self.request()
    def test_wrong_scope(self):
        for k,n in [('WV-17',6),('WV-16',5)]:
            with self.assertRaises(ValueError): self.request(k,n)
        self.reg.write_text(json.dumps({'edits':{'WV-17':self.row,'WV-18':dict(self.row,job='WV-18')}}))
        with self.assertRaises(ValueError):self.request()
    def test_no_grant_from_file(self):
        self.turns.pop()
        self.task.write_text(self.task.read_text()+'\nDo a Fable review.')
        with self.assertRaises(ValueError):self.request()
    def test_mismatched_handoff(self):
        self.task.write_text(self.task.read_text().replace('WV-17','WV-16'))
        with self.assertRaises(ValueError):self.request()
    def test_two_distinct_launches_only(self):
        where=self.root/'WV-17'/'round5'
        where.mkdir(parents=True)
        def proof(i):
            p=where/(str(i)+'.mp4')
            p.write_bytes(str(i).encode())
            return f.make_proof(self.ref,'WV-17',5,f.file_digest(p),p,self.root)
        for i in range(2):
            r=proof(i)
            t=f.reserve(r,self.root)
            self.assertTrue(f.check_reserved(r,t,self.root,r['source'],r['sha256'],'WV-17',5))
            with self.assertRaises(ValueError):proof(i)
        with self.assertRaises(ValueError):proof(2)

class Refresh(unittest.TestCase):
    def err(self,code=401,reason=b'OAuth access token has expired.'):
        return urllib.error.HTTPError('https://example.invalid',code,'test',{},io.BytesIO(reason))
    def test_expired_single_reread(self):
        with patch.object(budget,'_usage_reading',side_effect=[self.err(),('seen','reading')]) as rd,patch.object(budget.sp,'run') as cli:
            self.assertEqual(budget.usage_reading(),('seen','reading'))
            self.assertEqual(rd.call_count,2)
            self.assertEqual(cli.call_count,1)
            self.assertEqual(cli.call_args.kwargs['input'],b'')
            self.assertNotIn('--model',cli.call_args.args[0])
    def test_no_fallback(self):
        for errors in ([self.err(403)],[self.err(401,b'sign in required')],[self.err(),self.err()]):
            with patch.object(budget,'_usage_reading',side_effect=errors),patch.object(budget.sp,'run') as cli:
                with self.assertRaises(urllib.error.HTTPError):budget.usage_reading()
                self.assertEqual(cli.call_count,len(errors)-1)

class Correction(Matching):
    def test_confirmed_pair(self):
        self.turns.append(('4','Do a Fable review. Once that passes, continue.',time.time()-1))
        def get(i,video=b'different'):
            p=self.root/'WV-17'/'r5'/str(i)/'subject.mp4'
            p.parent.mkdir(exist_ok=True,parents=True)
            p.write_bytes(video)
            return f.make_proof(self.ref,'WV-17',5,f.file_digest(p),p,self.root)
        def use(r):
            t=f.reserve(r,self.root)
            self.assertTrue(f.check_reserved(r,t,self.root,r['source'],r['sha256'],'WV-17',5))
        r=get(1,b'first')
        use(r)
        with self.assertRaises(ValueError):get(2)
        def write(verdict):
            row=dict(launch='test',provider='claude-max',file=r['source'],reason='comparison',sha256=r['sha256'],
                model='claude-fable-test',time=f.dt.datetime.now(f.dt.timezone.utc).isoformat(),job='WV-17',round=5)
            (self.root/'launches.jsonl').write_text(json.dumps(dict(row,stage='start'))+'\n'+json.dumps(dict(row,stage='end',verdict=verdict)))
        write('SHIP')
        with self.assertRaises(ValueError):get(2)
        write('DOES NOT SHIP')
        with self.assertRaises(ValueError):get(2,b'first')
        other=get(2)
        self.assertEqual(other['step'],'2')
        self.assertEqual(other['ordinal'],2)
        use(other)
        with self.assertRaises(ValueError):get(3,b'third')
    def test_single_or_revocation(self):
        self.turns.append(('5','Do only one Fable review. Once it passes, go ahead.',time.time()))
        self.assertIsNone(f.find_request(self.ref,'WV-17',5,pair_context=True)[1])
        self.turns.append(('6','Cancel the Fable review.',time.time()))
        self.turns.append(('7','Do a Fable review. After it passes, go ahead.',time.time()))
        self.assertIsNone(f.find_request(self.ref,'WV-17',5,pair_context=True)[1])
