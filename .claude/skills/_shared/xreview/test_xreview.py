import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import xreview as x


def issue(t=2, text='Caption covers the face', severity='nit'):
    return dict(timestamp=dict(start=t, end=t+1), category='captions', finding=text,
                suggested_fix='Lower it', severity=severity, confidence=.85)


def report(*items, name='astra'):
    return dict(method='video+audio' if name in x.WATCH else 'frames+measurements',
                complete=True, evidence='Measured time at 2 s', findings=list(items), verdict='SHIP')


class TestReview(unittest.TestCase):
    def test_physical_video_evidence(self):
        review = report(name='neon')
        review['evidence'] = 'At 4s, green liquid with suspended streaks and tiny bubbles.'
        event = dict(response=review, status='SUCCESS')
        self.assertFalse(x.google_alert('out',json.dumps(event)))
        self.assertFalse(x.google_alert('out',json.dumps(dict(event,response=json.dumps(review)))))
        self.assertTrue(x.google_alert('err',json.dumps(event)))
        self.assertTrue(x.google_alert('out',json.dumps(event)[:-1]))
        self.assertTrue(x.google_alert('out',json.dumps(dict(event, status='FAILURE'))))
        self.assertTrue(x.google_alert('out',json.dumps(dict(event, notice='account suspended'))))
        for msg in ('warning','verify your identity','suspension','account suspended','unusual activity','CAPTCHA','⚠','identity check','verification required'):
            self.assertTrue(x.google_alert('out',json.dumps(dict(event,response=dict(review,evidence=review['evidence'] + ' ' + msg)),ensure_ascii=False)))
            self.assertTrue(x.google_alert('err',msg))
            self.assertTrue(x.google_alert('out',msg))

    def test_tiers(self):
        for key in ('AD','AD17','WV-04','RA-09','SRM-JV','Joint Vigor','VSL-1','client',
                    'paid ad','upsell','website video','AV-02','AS-03','ad9x16'):
            self.assertEqual(x.classify(key),'critical',key)
        self.assertEqual(x.classify('RO-12','client'),'critical')
        for key in ('RO-12','DS-23','SL-13','broad','shadow','reader','organic'):
            self.assertEqual(x.classify(key),'routine')

    @patch('xreview.sp.run')
    def test_agy_exclusion(self, mock):
        mock.return_value.returncode=1
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'agy.lock'
            with x.neon_slot(path):
                with self.assertRaises(BlockingIOError), x.neon_slot(path):
                    self.fail()
            with x.neon_slot(path):
                pass
            mock.return_value.returncode=0
            with self.assertRaises(ValueError), x.neon_slot(path):
                self.fail()
            mock.return_value.returncode=1
            path.with_suffix('.STOP').touch()
            with self.assertRaises(ValueError), x.neon_slot(path):
                self.fail()

    def test_merge(self):
        a=report(issue(),issue(7),issue(2,'Misspelled name'))
        b=report(issue(2.1,'The caption covers the face.', 'blocker'))
        b['verdict']='DOES NOT SHIP'
        m=x.merge(dict(astra=a,neon=b), ['astra','neon'])
        self.assertEqual(len(m['findings']),3)
        self.assertEqual(m['findings'][0]['reviewers'],['astra','neon'])
        self.assertEqual(m['findings'][0]['severity'],'blocker')
        self.assertEqual(m['verdict'],'DOES NOT SHIP')

    def test_incomplete(self):
        for results in ({'astra':report()}, {'astra':report(),'neon':dict(error='No audio')}):
            self.assertEqual(x.merge(results,['astra','neon'])['verdict'],'INCOMPLETE')
        self.assertEqual(x.merge(dict(opus=report(name='opus')),['opus'])['verdict'],'INCOMPLETE')

    def test_smoke_receipts(self):
        folder=x.HERE/'fixtures/smoke'
        m=x.read(folder/'merged.json')
        reports={}
        for name in m['reviewers']:
            path=folder/(name+'.json')
            self.assertEqual(x.sha(path),m['hashes'][name])
            r=reports[name]=x.read(path)
            x.verify({k:r[k] for k in x.read(x.HERE/'schema.json')['required']},name,m['duration'])
        self.assertEqual(x.merge(reports,m['reviewers'])['verdict'],'SHIP')
        self.assertTrue(m['test_only'])

    def test_neon_stream(self):
        with tempfile.TemporaryDirectory() as folder, io.StringIO() as log:
            proc=x.neon_process(['/bin/echo','{"status":"SUCCESS"}'],folder,{},log,4)
            self.assertEqual(proc.returncode,0)
            self.assertEqual(json.loads(log.getvalue())['status'],'SUCCESS')
            # A notice cannot interrupt the CLI, write a stop file or touch a peer.
            notice = 'WARNING: verification required'
            latch = Path(folder)/'agy.lock'
            with patch.object(x,'LOCK',latch), patch.object(x.sp,'run') as peer:
                with io.StringIO() as out:
                    proc=x.neon_process(['/bin/sh','-c','echo "$1" >&2; echo "$2"','sh',
                                         notice,'{"status":"SUCCESS"}'],folder,{},out,4)
                    self.assertEqual(proc.returncode,0)
                    self.assertIn(notice,proc.stderr)
                    self.assertEqual(json.loads(out.getvalue())['status'],'SUCCESS')
                with io.StringIO() as out:
                    proc=x.neon_process(['/bin/sh','-c','echo "$1"; exit 7','sh',notice],folder,{},out,4)
                    self.assertEqual(proc.returncode,7)
                    self.assertIn(notice,out.getvalue())
                self.assertFalse(latch.with_suffix('.STOP').exists())
                peer.assert_not_called()

    def test_schema(self):
        x.verify(report(issue()),'astra',5)
        for r in (report(issue(10)),report(issue(-1)),dict(report(),complete=False),
                  report(name='opus'),report(issue(severity='blocker')),report(dict(issue(),confidence=2)),
                  report(dict(issue(),category='unknown')),dict(report(),verdict='DOES NOT SHIP')):
            with self.assertRaises(ValueError):
                x.verify(r,'astra',5)

    def test_no_transcript_substitution(self):
        partial = json.dumps(dict(type='item.completed',item=dict(type='agent_message',text=json.dumps(report()))))
        with self.assertRaisesRegex(ValueError,'audio'):
            x.response('astra',io.StringIO(partial),{})

    def test_reject_notes_and_other_rounds(self):
        with tempfile.TemporaryDirectory() as t:
            for name in ['R2-BRIEF.md','dan-decisions.json','EDITOR.md','review.md','notes.txt']:
                p=Path(t)/name
                p.write_text('hidden')
                with self.assertRaises(ValueError):
                    x.plan_path(Path(t),1,p)

    def test_clearance(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'merged.json'
            names=x.legacy_route('opus','routine')
            reports={n:dict(report(issue()),sha256='abc',model=x.MODELS[n]) for n in names}
            for n,r in reports.items():
                x.save(path.parent/(n+'.json'),r)
            m=dict(x.merge(reports,names),editor='opus',short=False,duration=4,sha256='abc',
                   tier='routine',reviewed_at='2026-12-12T17:00:00+00:00',test_only=False,hashes={n:x.sha(path.parent/(n+'.json')) for n in names})
            x.save(path,m)
            with self.assertRaises(FileNotFoundError):
                x.clearance(path,'abc','opus')
            x.save(path.parent/'answers.json',dict(merged_sha256=x.sha(path),answers={'F1':'Below chin at full resolution.'}))
            self.assertEqual(len(x.clearance(path,'abc','opus')),4)
            for args in [('bad','opus'),('abc','sol'),('abc','opus',True)]:
                with self.assertRaises(ValueError):
                    x.clearance(path,*args)
            x.save(path,dict(m,findings=[]))
            with self.assertRaises(ValueError):
                x.clearance(path,'abc','opus')
            x.save(path,dict(m,test_only=True))
            with self.assertRaises(ValueError):
                x.clearance(path,'abc','opus')
            x.save(path,m)
            x.save(path.parent/'astra.json',{})
            with self.assertRaises(ValueError):
                x.clearance(path,'abc','opus')


if __name__ == '__main__':
    unittest.main()
