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
