import sys,unittest,tempfile,time
from unittest.mock import patch
from pathlib import Path
shared=Path(__file__).resolve().parents[2]/'.claude/skills/_shared'
sys.path[:0]=[str(shared/k) for k in ('chroma-key','renderq')]
import turns,peer
class Checks(unittest.TestCase):
    def test_pressure(self):
        good=dict.fromkeys('owner permitted ssd away night idle normal clear compatible'.split(),True)
        cost=dict(transfer=1,setup=1,compute=30,verify=1,return_=2,local=60)
        cost['return']=cost.pop('return_')
        for k in good:self.assertFalse(peer.eligible(dict(good,**{k:False}),cost))
        self.assertFalse(peer.eligible(good,dict(cost,compute=76)))
        with tempfile.TemporaryDirectory() as d:
            c=peer.Claim(d)
            a=c.start('a')
            with self.assertRaises(RuntimeError):c.start('a')
            with patch.object(time,'time',return_value=time.time()+35):
                b=c.start('a')
                with self.assertRaises(RuntimeError):c.update(a,'a','old')
                c.update(b,'a','valid')
                with self.assertRaises(RuntimeError):c.update(b,'a','duplicate')
            args=(d,'id',dict(first=15,count=12),cost,lambda:good)
            self.assertIsNone(peer.offer(*args,lambda *a:(_ for _ in ()).throw(OSError()),lambda *a:True))
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(peer.offer(d,*args[1:],lambda t,k,p,s:('ok',(t,k)),lambda p,v:v=='ok'),'ok')
    def test_overrun(self):
        a=dict(group='x',pool='heavy',label='paint.py part T1 0 45',dur=10,peak_mb=100)
        self.assertEqual(turns.estimate(a,[a,a]),10)
        for change in [dict(dur=100),dict(peak_mb=6000),dict(failed=True),dict(label='foo')]:
            self.assertFalse(turns.estimate(a,[a,dict(a,**change)]))
        self.assertFalse(turns.estimate(dict(a,label='paint.py part T1 45 150'),[a,a]))
