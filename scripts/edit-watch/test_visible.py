import sys,unittest,tempfile,contextlib,json
from unittest.mock import patch
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'.claude/skills/_shared/chroma-key'))
import keypieces as kp,visible
class Visible(unittest.TestCase):
    def test_opaque(self):
        shot=dict(scope='fixture',source_sha='f'*64,take=1,take_first=0,take_end=200,rate='30000/1001',geometry=[1920,1080],orientation=0,
            colour='709',alpha='straight',recipe='r',calibration='x',tracking='t',software='s',first=10,at=0,length=100)
        cover=dict(start=20,end=60,type='opaque',verified=True,full=True,opacity=1,in_frames=2,out_frames=2)
        mixed=dict(shot,covers=[cover,dict(cover,start=60,end=80,type='reflection')])
        work=visible.plan([mixed],90)
        self.assertEqual([(x['first'],x['end']) for x in work],[(10,32),(68,100)])
        calls=[]
        def build(p,d):calls.append((p['first'],p['count']));(d/'ok').write_text(json.dumps(p))
        def verify(p,d):return json.loads((d/'ok').read_text())==p
        with tempfile.TemporaryDirectory() as td,patch.object(kp.renderq,'held_by_me',return_value=False),patch.object(kp.renderq,'slot',side_effect=lambda *a,**k:contextlib.nullcontext(True)):
            def run(s):return kp.retained('job',td,visible.plan([s],90),[__file__],build,verify)
            run(mixed);self.assertEqual(calls,[(7,28),(65,38)])
            run(shot);self.assertEqual(calls[-1],(29,42))
            run(mixed);self.assertEqual(len(calls),3)
            a=run(dict(shot,first=11));self.assertEqual(calls[-1],(97,7))
            run(dict(shot,take=2));self.assertEqual(len(calls),5)
            (Path(a[0]['cache'])/'ok').write_text('bad')
            run(shot);self.assertEqual(len(calls),6)
            self.assertRaises(ValueError,visible.plan,[dict(shot,speed=2)],90)
    def test_preview(self):
        with tempfile.TemporaryDirectory() as td:
            f=Path(td)/'_internal_preview'/'x';f.parent.mkdir();f.write_text('x')
            self.assertRaises(ValueError,visible.native_file,f)
            self.assertRaises(ValueError,visible.native_file,f.parent/'missing')
    def test_schedule(self):
        from concurrent.futures import Future
        import os
        shot=dict(scope='fixture',source_sha='f'*64,take=1,take_first=0,take_end=200,rate='30000/1001',geometry=[1920,1080],
                  orientation=0,colour='709',alpha='straight',recipe='r',calibration='x',tracking='t',software='s',first=10,at=0,length=100)
        with tempfile.TemporaryDirectory() as td:
            f=Path(td)/'output';f.write_bytes(b'native')
            def submit(work):
                future=Future()
                future.set_result([dict(span=x,type='native',verified=True,sha=visible.sha(f),path=f) for x in work])
                return future
            def layout(work):work[0]['at']=1;return 3
            for switch in ('','1'):
                with patch.dict(os.environ,EDIT_SERIAL_LAYOUT=switch):
                    spans,x=visible.schedule([shot],70,submit,layout)
                    self.assertEqual((spans[0]['span']['at'],spans[0]['span']['end'],x),(0,80,3))
            self.assertRaises(ValueError,visible.schedule,[shot],70,submit,lambda work:f.write_bytes(b'corrupt'))
    def test_overlap_local_hits(self):
        from tempfile import TemporaryDirectory
        import os
        shot=dict(scope='fixture',source_sha='f'*64,take=1,take_first=0,take_end=200,rate='30000/1001',geometry=[1920,1080],
                  orientation=0,colour='709',alpha='straight',recipe='r',calibration='x',tracking='t',software='s',first=10,at=0,length=100)
        def layout(work):return work[0]['end']
        with TemporaryDirectory() as d:
            args=('fixture',d,[shot],90,[__file__],fixture_build,fixture_verify,layout)
            with patch.dict(os.environ,EDIT_SERIAL_LAYOUT='1'),patch.object(kp.renderq,'held_by_me',return_value=False),patch.object(kp.renderq,'slot',side_effect=lambda *a,**k:contextlib.nullcontext(True)):
                old=kp.layout(*args,limit=40)
            with patch.dict(os.environ,EDIT_SERIAL_LAYOUT='',GATE_DIR=str(Path(d)/'queue'),EDITCAP_DIR=str(Path(d)/'capacity')):
                new=kp.layout(*args,limit=40)
            self.assertEqual(old,new)
            self.assertEqual([(x['first'],x['end']) for x in new[0]],[(10,50),(50,90),(90,100)])
            self.assertRaises(ValueError,kp.layout,'fixture',d,[shot,dict(shot,take=2)],90,*args[4:])

def fixture_build(p,d):
    # Only called for the isolated, mocked serial fill. Child must see only hits.
    (d/'presenter.mov').write_bytes(json.dumps(p).encode())

def fixture_verify(p,d):
    return (d/'presenter.mov').read_bytes()==json.dumps(p).encode()
