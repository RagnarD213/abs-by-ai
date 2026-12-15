import sys,tempfile,unittest,json,os
from unittest.mock import patch
from pathlib import Path
import keyvault as v
class Vault(unittest.TestCase):
    def test_interrupt(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'media'
            (p.with_name('media.partial')).write_bytes(b'abc')
            v.transfer(lambda offset,out:out.write(b'abcdef'[offset:]),p,6,v.hashlib.sha256(b'abcdef').hexdigest())
            self.assertEqual(p.read_bytes(),b'abcdef')
            with self.assertRaises(ValueError):v.transfer(None,p,6,'bad')
            with self.assertRaises(ValueError):v.transfer(lambda off,out:out.write(b'abc'),p.with_name('other'),3,'bad')
            self.assertFalse((p.parent/'other').exists())
            self.assertRaises(ValueError,v.relfile,p.parent,'../escape')
    def test_schema(self):
        m=dict(version=1,verified=True,type='native-ungraded',scope=['a','b'],take=['1',0,200],source_sha='a'*64,first=20,count=12,keep=23,length=6,pad=3,rate=30,
               orientation=0,geometry=[1,2],colour='709',alpha='straight',framing='wide',recipe='A',calibration='B',software='C',checks=dict(dict.fromkeys('native ungraded alpha timing pink navy pale motion edges'.split(),True),sha256='b'*64),files={'presenter.mov':[1,'b'*64]})
        k=v.validate(m)
        for field in ('software','recipe','calibration','framing','rate','orientation'):
            self.assertNotEqual(k,v.validate(dict(m,**{field:'other'})))
        for patch_ in [dict(verified=False),dict(take=None),dict(take=[1,23,26]),dict(scope="wrong"),dict(length=16),dict(type='proxy'),dict(software=None),dict(version=0)]:
            self.assertRaises(ValueError,v.validate,dict(m,**patch_))
    def test_budget_and_offline(self):
        with patch.object(v.socket,'gethostname',return_value='m6'):
            self.assertRaises(RuntimeError,v.owner)
        with tempfile.TemporaryDirectory() as t,patch.object(v,'BASE',Path(t)):
            (v.BASE/'_infrastructure_tests').mkdir()
            f=v.BASE/'native-v1-file.partial';f.write_bytes(b'partial')
            self.assertGreaterEqual(v.allocation(),2*1024**2+262144)
            self.assertEqual(v.media('native-v1-'+'a'*64+'-','presenter.mov').parent,v.BASE.resolve())
    def test_relocation_and_corruption(self):
        with tempfile.TemporaryDirectory() as t:
            base=Path(t).resolve()
            state=base/'db';state.mkdir()
            with patch.object(v,'owner',return_value='disk'),patch.object(v.ja,'check_mount'),patch.object(v,'BASE',base),patch.object(v,'STATE',state):
                (base/'_infrastructure_tests').mkdir()
                p=base/'job';p.mkdir()
                movie=p/'presenter.mov';movie.write_bytes(b'checked')
                h=v.sha(movie)
                m=dict(version=1,verified=True,type='native-ungraded',scope=['job','test'],take=['1',0,200],source_sha='a'*64,first=1,count=12,keep=4,length=6,pad=3,rate=30,orientation=0,geometry=[1,2],colour='709',alpha='straight',framing='wide',recipe='A',calibration='B',software='C',checks=dict(dict.fromkeys('native ungraded alpha timing pink navy pale motion edges'.split(),True),sha256=h),files={'presenter.mov':[7,h]})
                side=p/'native-key.json';v.save(side,m)
                v.save(p/'.jobarchive-manifest.json',dict(files={'native-key.json':[side.stat().st_size,v.sha(side)],**m['files']}))
                def update():
                    (base/'index.jsonl').write_text(json.dumps(dict(to=str(p)))+'\n')
                    v.index()
                    self.assertEqual(v.load()['hits'][v.validate(m)][0],p.name)
                update();p=p.rename(base/'moved');update()
                (base/'index.jsonl').write_text('')
                v.index()
                self.assertFalse(v.load()['hits'])
                prefix='native-v1-'+v.validate(m)+'-'
                v.save(base/(prefix+'native-key.json'),m)
                (base/(prefix+'presenter.mov')).write_bytes(b'checked')
                (state/'native-index.json').write_bytes(b'corrupt')
                v.index()
                self.assertEqual(v.load()['hits'][v.validate(m)][0],prefix)
                with patch.object(v,'CAP',1),patch.object(v.storage,'locked',return_value=v.contextlib.nullcontext()):
                    other=dict(m,scope=['new','test'])
                    v.save(p/'native-key.json',other)
                    v.save(state/'native-index.json',dict(version=1,hits={},legacy=[]))
                    self.assertRaisesRegex(RuntimeError,'ceiling',v.put,p,other)
                with patch.object(v.storage,'locked',return_value=v.contextlib.nullcontext()),patch.object(v.storage,'read',return_value={}),patch.object(v.shutil,'disk_usage',return_value=type('Usage',(),{'free':1})):
                    self.assertRaisesRegex(RuntimeError,'reserve',v.put,p,other)
