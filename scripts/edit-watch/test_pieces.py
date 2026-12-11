import sys,tempfile,unittest,contextlib
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'.claude/skills/_shared/chroma-key'))
import keypieces as kp
class Resume(unittest.TestCase):
    def test_failure_resume_and_missing_frame(self):
        slots=[]
        @contextlib.contextmanager
        def slot(*args,**kwargs):
            slots.append('enter')
            try:yield True
            finally:slots.append('exit')
        calls=[]
        def build(part,folder):
            calls.append(part['keep'])
            if len(calls)==2:raise ValueError('interruption')
            (folder/'ok').touch()
        def verify(part,folder):return (folder/'ok').is_file()
        with tempfile.TemporaryDirectory() as folder,patch.object(kp.renderq,'slot',slot),patch.object(kp.renderq,'held_by_me',return_value=False):
            def run():return kp.run('DS-01',folder,30,356,[__file__],'source-digest',build,verify)
            with self.assertRaises(ValueError):run()
            rows=run()
            self.assertEqual(calls,[30,180,180,330])
            self.assertEqual(slots,['enter','exit']*4)
            self.assertEqual([i for r in rows for i in range(r['keep'],r['keep']+r['length'])],list(range(30,386)))
            self.assertEqual(rows[1]['offset'],3)
            self.assertEqual(rows[1]['count'],156)
            (Path(rows[0]['cache'])/'ok').unlink()
            run()
            self.assertEqual(calls,[30,180,180,330,30])
if __name__=='__main__':unittest.main()
