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
    def test_table(self):
        for editor, pair in [('sol','opus neon'),('astra','opus neon'),
                             ('neon','opus astra'),('opus','astra neon')]:
            self.assertEqual(x.route(editor, 'routine'), pair.split())
            self.assertEqual(x.route(editor, 'critical'), ['fable'] + pair.split())
        self.assertEqual(x.route('fable','critical'), ['astra','neon'])

    def test_short(self):
        for editor in x.PAIRS:
            self.assertTrue(x.WATCH.intersection(x.route(editor,'routine',short=True)))
            self.assertNotIn('opus',x.route(editor,'routine',short=True))
            self.assertEqual(x.route(editor,'critical'),x.route(editor,'critical',short=True))
        self.assertEqual(x.route('opus','routine','opus,fable,astra,neon',True),list(x.MODELS))
        for bad in ('sol','astra,astra','fable,','other'):
            with self.assertRaises(ValueError):
                x.route('opus','routine',bad)

    def test_tiers(self):
        for key in ('AD','AD17','WV-04','RA-09','SRM-JV','Joint Vigor','VSL-1','client',
                    'paid ad','upsell','website video','AV-02','AS-03','ad9x16'):
            self.assertEqual(x.classify(key),'critical',key)
        self.assertEqual(x.classify('RO-12','client'),'critical')
        for key in ('RO-12','DS-23','SL-13','broad','shadow','reader','organic'):
            self.assertEqual(x.classify(key),'routine')

    def test_temporary_codex_organic_routing(self):
        run = x.review_route
        during = x.ORGANIC_PAUSE_START
        after = x.ORGANIC_PAUSE_END
        for editor in ('sol', 'astra'):
            for job, kind in (('DS-85', '9x16'), ('RO-42', '16x9'), ('SL-23', ''), ('variant', 'organic')):
                names, evidence = run(editor, 'routine', None, True, job, kind, during)
                self.assertEqual(names, ['astra', 'neon'])
                self.assertEqual(x.receipt_route(dict(tier='routine', short=True, review_route=evidence),
                                                 editor, job), names)
                self.assertEqual(run(editor, 'routine', None, False, job, kind, after)[0], ['opus', 'neon'])
                self.assertEqual(run(editor, 'routine', None, False, job, kind,
                                      during - x.dt.timedelta(seconds=1))[0], ['opus', 'neon'])
                self.assertEqual(run(editor, 'critical', None, False, job, kind, during)[0], names)
                with self.assertRaises(ValueError):
                    x.receipt_route(dict(tier='routine', short=True, review_route=evidence), editor, 'WV-08')
        for job, kind in (('RA-55', 'ad'), ('WV-08', 'VSL'), ('JV-OTO1', 'client upsell'),
                          ('DS-85', 'paid ad'), ('variant', 'website video')):
            for tier in ('routine', 'critical'):
                self.assertEqual(run('astra', tier, None, False, job, kind, during),
                                 (x.route('astra', tier), None))
        self.assertEqual(run('neon', 'routine', None, False, 'DS-95', '', during)[0], ['opus', 'astra'])
        self.assertEqual(run('sol', 'routine', None, False, 'unknown', '', during)[0], ['opus', 'neon'])
        self.assertEqual(run('sol', 'routine', 'astra,neon', False, 'RO-42', '', during),
                         (['astra', 'neon'], None))
        with self.assertRaises(ValueError):
            run('sol', 'routine', 'opus,neon', False, 'RO-42', '', during)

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
            with patch.object(x,'stop_neon',side_effect=ValueError('stopped')) as stop:
                with self.assertRaisesRegex(ValueError,'stopped'):
                    x.neon_process(['/bin/echo','WARNING: verification required'],folder,{},log,4)
                stop.assert_called_once()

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
            names=x.route('opus','routine')
            reports={n:dict(report(issue()),sha256='abc',model=x.MODELS[n]) for n in names}
            for n,r in reports.items():
                x.save(path.parent/(n+'.json'),r)
            m=dict(x.merge(reports,names),editor='opus',short=False,duration=4,sha256='abc',
                   tier='routine',test_only=False,hashes={n:x.sha(path.parent/(n+'.json')) for n in names})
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
