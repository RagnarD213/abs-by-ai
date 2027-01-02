import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import reader_decodes as d
from xreview import sha


class Decoder(unittest.TestCase):
    def setUp(self):
        # 32 native pictures and 50 AAC packets span 1.06773 and 1.06667 seconds.
        self.ref = ([{'width':1920}, {'channels':2}], [
            [(i*1001,1001,3110400,str(i)) for i in range(90)],
            [(i*1024,1024,800,str(i)) for i in range(144)]])
        self.child = (self.ref[0], [self.ref[1][0][32:80], self.ref[1][1][50:125]])
        self.through = [55,85]

    def test_match(self):
        match,ends = d.match(self.ref,self.child,32,self.through)
        self.assertEqual(ends,[80,125])
        self.assertEqual(match['audio_first'],50)

    def test_wrong_data(self):
        for i in (0,1):
            bad = [list(t) for t in self.child[1]]
            bad[i][-1] = (*bad[i][-1][:3],'different')
            with self.assertRaisesRegex(ValueError,'changed pixels'):
                d.match(self.ref,(self.child[0],bad),32,self.through)

    def test_wrong_timing(self):
        t = self.child[1][1]
        t[14] = (t[14][0]+4,*t[14][1:])
        with self.assertRaisesRegex(ValueError,'timing'):
            d.match(self.ref,self.child,32,self.through)

    def test_no_insufficient_overlap(self):
        for through in ([45,85],[55,59],[31,85],[55,49]):
            with self.subTest(through=through), self.assertRaises(ValueError):
                d.match(self.ref,self.child,32,through)

    def test_format(self):
        with self.assertRaisesRegex(ValueError,'format'):
            d.match(self.ref,([{'width':960},{}],self.child[1]),32,self.through)

    def test_tail(self):
        def packets(a,b):
            return ([{},{}],[[(i,i,400,str(i),False) for i in range(a,b)] for _ in range(2)])
        d.check_extension(packets(0,20),packets(0,22),packets(12,26),[0,0])
        for start,stop,offset in [(1,22,0),(0,27,0),(0,22,.05),(0,19,0)]:
            with self.assertRaises(ValueError):
                d.check_extension(packets(0,20),packets(start,stop),packets(12,26),[offset,0])

    def test_readback(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            parent = path/'view-0000.mp4'
            with parent.open('wb') as file:
                file.truncate(d.LIMIT)
            folder = path/'decoded'
            folder.mkdir()
            f = folder/'slice-000.mp4'
            f.write_bytes(b'one')
            manifest = dict(sha256='film', parts=[dict(part=parent.name)])
            data = dict(source='film', windows={parent.name:[dict(file=f.name,sha256=sha(f))]})
            (folder/'index.json').write_text(json.dumps(data))
            d.recheck(path,manifest,data,sha)
            f.write_bytes(b'two')
            with self.assertRaises(ValueError):
                d.recheck(path,manifest,data,sha)
            data['windows'].clear()
            (folder/'index.json').write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                d.recheck(path,manifest,data,sha)

    def test_require_visible_coverage(self):
        meta = dict(windows={'view-0000.mp4':[0,1],'view-0002.mp4':[0]})
        d.confirm(meta,dict(evidence='view-0000.mp4=2, view-0002.mp4=1'))
        for evidence in ('','view-0000.mp4=2','view-0000.mp4=20, view-0002.mp4=1'):
            with self.assertRaises(ValueError):
                d.confirm(meta,dict(evidence=evidence))
