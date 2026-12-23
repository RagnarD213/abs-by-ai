import json,os,sys,unittest,tempfile,time
from pathlib import Path
from unittest.mock import patch
import reuse as r
class Reuse(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        self.s=dict.fromkeys(r.SCOPE,'fixture');self.s.update(kind='AD',format='16:9')
        self.f=self.root/'fixture';self.f.write_bytes(b'neutral')
        self.row=dict(dict.fromkeys(r.LOCAL,'v1'),trim=[1,3],timing=2,lead=0,tail=0,frames=5,
           headroom=10,minimum_headroom=5,safe=(0,0,100,100),real_photo=True,credit='Real Photo of Me',
           client=True,picked='A',selection='A',stage='excerpt',approved_stage='excerpt',
           assets=[dict(type='native',path=str(self.f),sha=r.sha(self.f))],captions=[dict(words_sha='a',**{'in':0,'out':2})],
           words_sha='a',mistakable_generated_person=False,disclosure=None,boxes=[dict(rect=[1,1,10,10],time=[0,2])])
    def test_preset(self):
        r.preset(self.root,self.s,dict(layout=1),{'3':dict(layout=2)})
        self.assertEqual(r.preset(self.root,self.s,shot=3),dict(layout=2))
        for k in ('client','shoot','camera','approvals','offer','project'):
            with self.assertRaises(FileNotFoundError):r.preset(self.root,dict(self.s,**{k:'other'}))
    def test_ingest(self):
        src=dict(self.s,**dict.fromkeys(r.SETUP,'fixed'),source_sha='a',calibration='c',
                 edge_pass=True,shadow_pass=True,motion_pass=True,prop_pass=True)
        v=dict(src,source_sha='b',verified_against='c')
        groups=r.ingest([src,v,dict(v,lighting='changed'),dict(v,edge_pass=False)])
        self.assertEqual([[x['action'] for x in g] for g in groups.values()],[['calibrate','reuse','calibrate'],['calibrate']])
    def test_disclosure_context(self):
        person=dict(self.row,real_photo=False,mistakable_generated_person=True,
                    full_screen=True,entirely_ai_generated=True,disclosure='gray-person')
        r.preflight([person])
        self.assertRaises(ValueError,r.preflight,[dict(person,disclosure=None)])
        for change in (dict(full_screen=False),dict(live_presenter=True),dict(entirely_ai_generated=False)):
            mixed=dict(person,**change)
            self.assertRaises(ValueError,r.preflight,[mixed])
            r.preflight([dict(mixed,disclosure=None)])

    def test_negative(self):
        for change in [dict(selection='B'),dict(stage='full'),dict(trim=[4,6]),dict(words_sha='b'),dict(headroom=1),
                       dict(mistakable_generated_person=True),dict(disclosure='gray-person'),dict(credit=''),
                       dict(boxes=self.row['boxes']*2),dict(boxes=[dict(time=[0,1],rect=[0,0,101,50])])]:
            self.assertRaises(ValueError,r.preflight,[dict(self.row,**change)])
        self.f.write_bytes(b'changed')
        self.assertRaises(ValueError,r.preflight,[self.row])
    def test_evidence(self):
        calls=[]
        def decode(src,dst):calls.append(1);dst.write_bytes(src.read_bytes())
        def one():
            return r.evidence(self.root,self.s,self.f,dict.fromkeys('method software version range resolution channels'.split(),1),decode,lambda p:True)
        p,_=one();self.assertTrue(one()[1]);self.assertEqual(len(calls),1)
        p.chmod(0o600);p.write_bytes(b'broken');self.assertFalse(one()[1])
        report=dict(assignment='one',complete=True,motion=True,audio=True,sha=r.sha(self.f))
        for k in ('motion','complete','audio'):self.assertFalse(r.review_identity(self.f,'one',dict(report,**{k:False})))
        self.assertFalse(r.review_identity(self.f,'two',report))
        self.f.write_bytes(b'changed');self.assertFalse(one()[1]);self.assertFalse(r.review_identity(self.f,'one',report))
    def test_revisions(self):
        for kind,fmt in [('AD','16:9'),('AD','ad-square'),('AD','ad-vertical'),('AD','ad-minute'),('CLIENT','16:9'),('CONTENT','16:9'),('CONTENT','short')]:
            s=dict(self.s,kind=kind,format=fmt)
            g=dict.fromkeys('encoder rate audio loudness music software'.split(),'v1')
            rows=[dict(self.row,source=str(i)) for i in range(12)]
            def make(rows,global_state=g):
                tokens=list(r.sections(s,rows,global_state))
                out=self.root/os.urandom(8).hex()
                def raw(i):return bytes.fromhex(tokens[i])[:rows[i]['timing']*4]
                hits=r.assemble(self.root/'cache',s,rows,global_state,lambda i,p:p.write_bytes(raw(i)),lambda i,p:p.read_bytes()==raw(i),out,2,1,2)
                self.assertEqual((out/'picture.raw').read_bytes(),b''.join(raw(i)[:x['timing']*2] for i,x in enumerate(rows)))
                self.assertEqual((out/'audio.pcm').read_bytes(),b''.join(raw(i)[x['timing']*2:] for i,x in enumerate(rows)))
                return hits.count(False)
            self.assertEqual(make(rows),12)
            self.assertEqual(make(rows),0)
            for indexes,field,value in [([2],'caption','fixed'),([9],'layout','changed'),([4],'source','replace'),([2,7,11],'graphic','new')]:
                updated=[dict(row,**{field:value}) if i in indexes else row for i,row in enumerate(rows)]
                self.assertEqual(make(updated),len(indexes))
            self.assertEqual(make([dict(rows[0],timing=3)]+rows[1:]),12)
            self.assertEqual(make([dict(rows[0],tail=1)]+rows[1:]),2)
            self.assertEqual(make(rows,dict(g,loudness='new')),12)
            with patch.dict(os.environ,EDIT_NO_REUSE='1'):self.assertEqual(make(rows),12)
    def test_graphic(self):
        sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hyperframes'))
        import from_plan as hp
        calls=[]
        def build(argv,**kwargs):
            calls.append(1);(Path(argv[-2])/'fixture.mov').write_bytes(b'exact')
        with patch.object(hp.subprocess,'run',side_effect=build):
            def run():return hp.render_scene('cycle',dict(id='fixture',photo=str(self.f)),self.root,False)[0]
            a=run();run();self.assertEqual(len(calls),1)
            a.write_bytes(b'bad');run();self.f.write_bytes(b'new');run();self.assertEqual(len(calls),3)
    def test_rational_audio(self):
        # Nonintegral samples per frame, stereo s16, deliberately uneven cut points.
        rows=[dict(self.row,timing=n,trim=[0,n],frames=n) for n in (2,4,5,7,8,11)]
        g=dict.fromkeys('encoder rate audio loudness music software'.split(),'v')
        ends=[sum(r['timing'] for r in rows[:i]) for i in range(len(rows)+1)]
        def sample(f):return (f*8008+2)//5
        video=bytes(range(ends[-1]))
        audio=b''.join(i.to_bytes(4,'little') for i in range(sample(ends[-1])))
        def data(i):
            a,b=ends[i:i+2]
            return video[a:b]+audio[4*sample(a):4*sample(b)]
        for n in (0,1):
            out=self.root/str(n)
            hits=r.assemble(self.root,self.s,rows,g,lambda i,p:p.write_bytes(data(i)),
                lambda i,p:p.read_bytes()==data(i),out,1,(8008,5),4)
            self.assertEqual(hits,[bool(n)]*len(rows))
            self.assertEqual((out/'picture.raw').read_bytes(),video)
            self.assertEqual((out/'audio.pcm').read_bytes(),audio)
    def test_relative(self):
        with patch.object(Path,'cwd',return_value=self.root):
            cur=os.getcwd()
            try:
                os.chdir(self.root)
                first=r.scene_signature({'photo':'fixture'},[])
                self.f.write_bytes(b'new')
                self.assertNotEqual(first,r.scene_signature({'photo':'fixture'},[]))
            finally:os.chdir(cur)
