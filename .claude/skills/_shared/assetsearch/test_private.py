"""Text-only integration checks. Always set up a disposable home before importing the installed code."""
import importlib.util,json,os,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path

source=Path(__file__).resolve().parent

class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.h=Path(self.t.name)
        self.root=self.h/'project'
        self.base=self.h/'.absbyai-library'
        self.live=self.base/'live'
        self.live.mkdir(parents=True)
        for n in ['events.py','sources.py','library.py','workflow.py','hook.py','search.html']:
            shutil.copy2(source/n,self.live/n)
        self.put(self.base/'config.json',dict(root=str(self.root),role='m2',register=str(self.h/'archive.json'),folders=[],shoot_roots=[str(self.h/'card')]))
        self.put(self.h/'archive.json',dict(archive_sources=[]))
        self.put(self.root/'Media/clip-library/broll-cut-list.json',dict(moments=[]))
        self.put(self.base/'rollout.json',dict(at=0,prior=['OLD-1']))
        (self.base/'key').write_bytes(os.urandom(32))
        (self.h/'clip.txt').write_text('fixture')
        self.cat=dict(updated='1',library_root=str(self.h),clips=[dict(id='B0001',kind='real',description='Cable crunch',library_path='clip.txt',size_bytes=7,status='usable-unused',duration=6,intended_use='correct demonstration')])
        self.put(self.root/'Media/clip-library/catalog.json',self.cat)
        self.d=self.root/'DS-777'
        self.plan=dict(job='DS-777',round=1,version='draft',source='test narration',needs=[dict(key='a',at=5,type='footage',query='cable crunch',pick='B0001')])
        self.edl=dict(job='DS-777',round=1,plan_version='draft',source='test narration',video_sha256='a'*64,uses=[dict(id='B0001',path=str(self.h/'clip.txt'),key='a',at=5,type='footage',inspection='fixture inspected',**{'in':1,'out':2})])
        self.save()
        self.call('events','sync')

    def save(self):
        self.put(self.d/'ASSET_PLAN.json',self.plan)
        self.put(self.d/'ASSET_EDL.json',self.edl)
    def put(self,p,data):
        p.parent.mkdir(exist_ok=True,parents=True)
        p.write_text(json.dumps(data))
    def call(self,tool,*args,fail=False,data=None):
        res=subprocess.run([sys.executable,'-B',str(self.live/(tool+'.py')),*map(str,args)],input=json.dumps(data),text=True,capture_output=True,env={**os.environ,'HOME':str(self.h)})
        self.assertEqual(bool(res.returncode),fail,res.stderr+res.stdout[:150])
        return res.stdout
    def event(self,data):
        self.call('events','event',data=data)
    def results(self,q):
        return json.loads(self.call('library',q))['results']

    def test_plan_changes_and_forgery(self):
        self.call('hook','check',self.d,fail=True)
        self.call('hook','queue','DS-777','test narration')
        self.call('workflow','plan',self.d)
        self.call('hook','check',self.d)
        self.call('hook','delivery',self.d,'a'*64)
        self.call('hook','delivery',self.d,'b'*64,fail=True)
        self.call('hook','finalize','DS-777')
        self.call('hook','finalize','DS-777')
        self.assertEqual(len(self.results('B0001')[0]['uses']),1)
        self.plan['version']='new'
        self.edl.update(plan_version='new',video_sha256='b'*64,uses=[])
        self.plan['needs']=[]
        self.plan['no_inserts']='narration only this time'
        self.save()
        self.call('hook','check',self.d,fail=True)
        self.call('workflow','plan',self.d)
        self.call('hook','delivery',self.d,'b'*64)
        self.call('hook','finalize','DS-777')
        self.assertFalse(self.results('B0001')[0].get('uses'))
        for p in self.base.glob('jobs/*/*.search.json'):
            r=json.loads(p.read_text())
            r['record']['job']='DS-888'
            self.put(p,r)
        self.call('hook','check',self.d,fail=True)

    def test_stale_correction_and_wrong_interval(self):
        self.call('workflow','plan',self.d)
        self.edl['uses'][0]['out']=8
        self.save()
        self.call('hook','check',self.d,fail=True)
        self.edl['uses'][0]['out']=2
        self.save()
        self.event(dict(type='correct',id='B0001',evidence='excluded by test',data=dict(state='excluded')))
        self.call('hook','check',self.d,fail=True)
        self.call('workflow','plan',self.d)
        self.call('hook','check',self.d,fail=True)
        self.assertEqual(self.results('B0001'),[])

    def test_no_match_is_not_failure(self):
        n=self.plan['needs'][0]
        n.pop('pick')
        n['query']='sampleuniquezero'
        self.save()
        self.call('hook','source',self.d,'a',fail=True)
        n['pass_reason']='No matching material in this collection'
        self.save()
        self.call('hook','source',self.d,'a')
        self.assertEqual(self.results('sampleuniquezero'),[])
        (self.base/'current.gz').write_bytes(b'bad')
        self.call('hook','source',self.d,'a',fail=True)
        n['query']=' '
        self.save()
        self.call('workflow','plan',self.d,fail=True)

    def test_offload_interrupt_replay_late_fill(self):
        p=self.h/'card/shoot/.offload-manifest.json'
        a=dict(status='extreme_pending',size=4,verified='date',seagate=str(self.h/'roll1'),card_hash='1'*64)
        b=dict(a,seagate=str(self.h/'roll2'),card_hash='2'*64)
        data=dict(shoot='shoot',clips={'test.mov':a})
        self.put(p,data)
        self.call('hook','offload',data=data)
        rid=self.results('test.mov')[0]['id']
        self.call('hook','offload',data=data)
        self.assertEqual(len(self.results('test.mov')),1)
        self.call('hook','offload',data=dict(shoot='camera2',clips={'test.mov':b}))
        self.assertEqual(len(self.results('test.mov')),2)
        a.update(extreme=str(self.h/'roll3'),status='ok')
        self.put(p,data)
        self.put(self.base/'pending/one.json',dict(type='offload',at=7,data=data))
        self.put(self.h/'archive.json',{})
        self.call('events','sync',fail=True)
        self.assertTrue((self.base/'pending/one.json').exists())
        self.put(self.h/'archive.json',dict(archive_sources=[]))
        self.call('events','sync')
        d=self.root/'Media/footage-index/shoot'
        self.put(d/'test.roll.json',dict(identity=dict(file_name='test.mov',current_path=a['extreme'],shoot='shoot',size_bytes=4,content_key='roll'),takes=[dict(text='sample speech',start=1,end=3)],shots=[dict(action='incorrect',candidate_id='test',start=4,end=8)],human_review={'locked':True,'value':dict(candidates=[dict(id='test',exercise='cable lift',confirmed=True)])}))
        self.put(d/'test.roll/words.json',dict(words=[dict(word='sample',start=1,end=2),dict(word='speech',start=2,end=3)]))
        self.call('hook','close')
        self.assertEqual(self.results('cable lift')[0]['roll'],rid)
        self.assertFalse(self.results('incorrect'))
        r=self.results('"sample speech"')[0]
        self.assertEqual((r['id'],r['start'],r['end']),(rid,1,3))

    def test_delivery_plan_and_protection(self):
        self.call('workflow','plan',self.d)
        decision=self.d/'timeline.json'
        self.put(decision,dict(photos=[],graphics=[dict(name='surprise',beat=[5,6])]))
        self.call('hook','preflight',self.d,'a'*64,self.d/'result.mov',decision,fail=True)
        self.put(decision,dict(broll=[dict(beat=[5,6],path=str(self.h/'clip.txt'))]))
        self.call('hook','preflight',self.d,'a'*64,self.d/'result.mov',decision)
        self.call('hook','handoff','OLD-1')
        self.call('hook','handoff','DS-777',fail=True)
        self.call('hook','resume','DS-777','sample narration')

    def test_queue_first_round_and_export(self):
        import hashlib
        self.plan['round']=self.edl['round']=0
        packet=self.d/'WORK_PACKET.json'
        self.put(packet,dict(job='DS-777',revision_number=0))
        out=self.d/'clip.mp4'
        out.write_bytes(b'text fixture')
        sha=hashlib.sha256(out.read_bytes()).hexdigest()
        self.edl['video_sha256']=sha
        self.save()
        self.call('workflow','plan',self.d)
        self.call('hook','check',self.d)
        self.put(Path(str(out)+'.deliver_gate.json'),dict(sha256=sha,verdict='PASS',bytes=out.stat().st_size))
        args=('hook','exports',self.d,'DS-777','0')
        self.call(*args,data=[str(out)],fail=True)
        self.call('hook','delivery',self.d,sha,out)
        self.call(*args,data=[str(out)])
        out.write_bytes(b'changed')
        self.call(*args,data=[str(out)],fail=True)
        packet.unlink()
        self.call(*args,data=[str(out)],fail=True)
        self.plan['round']=-1
        self.save()
        self.call('workflow','plan',self.d,fail=True)

    def test_peer_enrichment(self):
        a=dict(status='extreme_pending',size=4,verified='date',seagate=str(self.h/'roll1'),card_hash='3'*64)
        self.call('hook','offload',data=dict(shoot='test',clips={'remote.mov':a}))
        rid=self.results('remote.mov')[0]['id']
        record=dict(identity=dict(file_name='remote.mov',current_path=a['seagate'],shoot='test',size_bytes=4,content_key='roll-key'),takes=[dict(text='spoken example',start=1,end=3)])
        self.event(dict(type='sidecar',record=record))
        self.assertEqual(self.results('spoken example')[0]['roll'],rid)
        self.event(dict(type='sidecar',record=record,words=[dict(word='spoken',start=1,end=2),dict(word='example',start=2,end=3)]))
        self.assertEqual(self.results('"spoken example"')[0]['id'],rid)
        self.assertIn("'pending': []",(self.base/'coverage.md').read_text())
        self.assertIn('1 rolls, 1 with text, 1 with word timings',(self.base/'coverage.md').read_text())

    def test_peer_intake(self):
        f=self.h/'incoming/shot.mov'
        self.put(f,{})
        program="""import events as e,json,sys
e.CFG['folders']=[[sys.argv[1],'raw',0]]
inv,x=e.local_intake()
e.sync(False,True,[],x)
print(x[0]['id'])"""
        cmd=[sys.executable,'-B','-c',program,str(f.parent)]
        key=subprocess.check_output(cmd,cwd=self.live,text=True).strip()
        self.assertFalse(self.results(key))
        self.assertEqual(len(json.loads(self.call('library',key,'--history'))['results']),1)
        self.assertEqual(subprocess.check_output(cmd,cwd=self.live,text=True).strip(),key)
        self.assertEqual(len(json.loads(self.call('library',key,'--history'))['results']),1)
        f.unlink()
        subprocess.check_call([sys.executable,'-B','-c','import events as e; e.sync(False,True,[],[])'],cwd=self.live)
        self.assertFalse(json.loads(self.call('library',key,'--history'))['results'])

    def test_revision_proof(self):
        p=self.h/'clip.txt'
        c=self.cat['clips'][0]
        c.update(content_key='old',size_bytes=9,drive_id='original',notes='regraded 2026-01-02')
        self.put(self.root/'Media/clip-library/catalog.json',self.cat)
        proof=dict(id='B0001',expected='old',match=False,key='new',size=7,path=str(p),modified=p.stat().st_mtime_ns,sha256='a'*64)
        v=dict(sha256='b'*64,bytes=7,correctName=True,drive_id='original',modified='2026-01-02',observed=True,matches_format=True)
        proof['replacement']=v
        def result():
            self.put(self.base/'history-results.json',dict(checks=[proof]))
            self.call('events','sync')
            return self.results('B0001')
        self.assertFalse(result())
        v['sha256']='a'*64
        self.assertEqual(result()[0]['earlier_identity'],'old')
        v['context_only']='not a complete demonstration'
        self.assertEqual(result()[0]['state'],'pending')
        c['status']='rejected'
        self.put(self.root/'Media/clip-library/catalog.json',self.cat)
        self.assertFalse(result())

    def test_corrected_filename(self):
        f=self.h/'old-action.txt'
        f.write_text('fixture')
        self.cat['clips'][0].update(exercise='New motion',description='Old action',identity_note='Checked by editor',library_path=f.name)
        self.put(self.root/'Media/clip-library/catalog.json',self.cat)
        self.call('events','sync')
        self.assertEqual(self.results('new motion')[0]['id'],'B0001')
        self.assertFalse(self.results('old'))
        self.assertEqual(self.results('B0001')[0]['path'],str(f))

    def test_historical_checks(self):
        self.cat['clips'][0]['content_key']='saved'
        self.put(self.root/'Media/clip-library/catalog.json',self.cat)
        self.call('events','sync')
        p=self.h/'clip.txt'
        c=dict(id='B0001',expected='saved',path=str(p),size=p.stat().st_size,modified=p.stat().st_mtime_ns,match=False)
        self.put(self.base/'history-results.json',dict(checks=[c]))
        self.call('events','sync')
        self.assertFalse(self.results('B0001'))
        # A superseding record with a new identity cannot inherit the old check.
        self.cat['clips'][0]['content_key']='new'
        self.put(self.root/'Media/clip-library/catalog.json',self.cat)
        self.call('events','sync')
        self.assertTrue(self.results('B0001'))
        folder=self.h/'shoot'
        f=folder/'other.mp4'
        self.put(f,dict(data='test'))
        config=json.loads((self.base/'config.json').read_text())
        config['folders']=[[str(folder),'raw',0]]
        self.put(self.base/'config.json',config)
        self.call('events','full')
        detail=json.loads(self.call('library','other','--history'))['results'][0]
        r=dict(id=detail['id'],file=f.name,path=str(f),scope='business',size=f.stat().st_size,
            modified=f.stat().st_mtime_ns,key='test',shape='portrait',format='test',duration=5,
            result='timed speech candidate',observation='blue skyline',evidence='sample at 1s',
            segments=[dict(text='known phrase',start=1,end=3,words=[dict(word='known',start=1,end=2),dict(word='phrase',start=2,end=3)])])
        self.put(self.base/'history-results.json',dict(rolls=[r]))
        self.call('events','sync')
        self.assertEqual(self.results('"known phrase"')[0]['start'],1)
        self.assertEqual(json.loads(self.call('library','skyline','--mode','action'))['results'][0]['precision'],'observation')
        self.assertFalse(json.loads(self.call('library','phrase','--mode','action'))['results'])
        self.put(f,dict(data='different file'))
        self.call('events','full')
        self.assertFalse(self.results('"known phrase"'))

    def test_concurrent_events(self):
        processes=[]
        for i,kind in enumerate('photo graphic music sound animation screen image template ai stock export demo'.split()):
            e=dict(type='asset',data=dict(id='F'+str(i),scope='business',kind=kind,name='testunique',state='pending',precision='file',origin='events'))
            self.put(self.base/('pending/'+str(i)+'.json'),dict(e,at=i))
        for i in range(2):
            processes.append(subprocess.Popen([sys.executable,str(self.live/'events.py'),'sync'],stdout=subprocess.DEVNULL,env={**os.environ,'HOME':str(self.h)}))
        for p in processes:self.assertEqual(p.wait(),0)
        self.assertEqual(len(json.loads(self.call('library','testunique','--limit','30'))['results']),12)
        for i in range(12):self.put(self.base/('pending/'+str(i)+'.json'),dict(type='correct',id='F'+str(i),at=20+i,evidence='test',data=dict(name='fixed',state='excluded')))
        self.call('events','sync')
        self.assertFalse(self.results('testunique'))
        self.assertEqual(len(json.loads(self.call('library','fixed','--history','--limit','30'))['results']),12)

if __name__=='__main__':unittest.main()
