"""Offline synthetic text only. Run from the project root with python3 -B."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path('.claude/skills/_shared/xreview').resolve()))
import xreview as xr
import review_notes as notes
import trial


def sheet():
    return dict(job='SAMPLE', video=dict(sha256='a'*64, duration=7, fps='30/1'),
                edl=[dict(out_in=0), dict(out_f0=90)], extra_joins=[5.25],
                pictures=[dict(t0=1, t1=2, id='repeat'), dict(t0=3, t1=4, id='repeat')])


def filled(s):
    def fill(v):
        if isinstance(v, list):
            return [fill(x) for x in v]
        if isinstance(v, dict):
            return {k:fill(x) for k,x in v.items()}
        return 'synthetic example at 1.5' if v == '' else v
    return fill(notes.inventory(s))


class Inventory(unittest.TestCase):
    def test_repeated_inserts_and_extra_join(self):
        s = sheet()
        n = filled(s)
        self.assertEqual([x['at'] for x in n['joins']], [0,1,2,3,4,5.25,7])
        self.assertEqual(notes.reconcile(s,n)['inserts'], 2)

    def test_omitted_or_blank(self):
        s = sheet()
        for field in ['visible_action','spoken_cue','source_and_trim','colour_in_out']:
            n = filled(s)
            n['pictures'][1][field] = 'PASS'
            self.assertRaises(ValueError, notes.reconcile, s, n)
        for section in ('joins','pictures'):
            n = filled(s)
            n[section].pop()
            self.assertRaises(ValueError, notes.reconcile, s, n)
        self.assertRaises(ValueError, notes.reconcile, s, notes.inventory(s))

    def test_timing_and_stale_source(self):
        s = sheet()
        n = filled(s)
        s['pictures'][0]['id'] = 'other'
        self.assertRaises(ValueError, notes.reconcile, s, n)
        s['pictures'][0]['t1'] = 15
        self.assertRaises(ValueError, notes.inventory, s)

    def test_no_inserts_still_needs_listen(self):
        s = dict(sheet(), pictures=[])
        n = filled(s)
        self.assertEqual(notes.reconcile(s,n)['inserts'], 0)
        n['full_cut_listen'] = 'pending'
        self.assertRaises(ValueError, notes.reconcile, s, n)

    def test_open_finding(self):
        s = sheet()
        n = filled(s)
        issue = dict(start=1, end=2, evidence='clean replacement at 1s',
                     observation='wrong action', outcome='open')
        n['issues'].append(issue)
        self.assertRaises(ValueError, notes.reconcile, s, n)
        issue['outcome'] = 'repaired'
        notes.reconcile(s,n)


class BlindReview(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.plan = self.folder/'plan.md'
        self.plan.write_text('Synthetic test, no footage')
        self.path = self.folder/'merged.json'
        self.n = filled(sheet())

    def make(self, editor='astra', tier='routine', evidence=None, finding=False):
        at=xr.policy_rules.EARLY-xr.dt.timedelta(seconds=1)
        names,stamp=xr.review_route(editor,tier,None,False,'example','',at,number=1,digest='a'*64)
        reports = {}
        hashes = {}
        for name in names:
            f = self.folder/(name+'.json')
            items = []
            if finding and name in xr.WATCH:
                items.append(dict(timestamp=dict(start=1,end=2),category='B-roll',severity='blocker',
                                  finding='obstructed', suggested_fix='replace', confidence=.9))
            report = dict(model=xr.MODELS[name], sha256='a'*64,
                          method='video+audio' if name in xr.WATCH else 'frames+measurements',
                          complete=True, evidence=(evidence or '[SCENES] turn 2 [CUTS] heard 3 [COLOR] face 4')
                          if name in xr.WATCH else 'Stills at 1s, measured audio',
                          findings=items, verdict='DOES NOT SHIP' if items else 'SHIP')
            xr.save(f,report)
            reports[name] = report
            hashes[name] = xr.sha(f)
        merged = dict(xr.merge(reports,names), review_route=stamp, reviewed_at=at.isoformat(), sha256='a'*64, round=1, duration=7, short=False,
                      test_only=False, editor=editor, tier=tier, hashes=hashes,
                      inputs={'plan.md':xr.sha(self.plan)})
        xr.save(self.path,merged)

    def check(self, editor='astra', critical=False):
        return notes.independent(self.n,self.path,editor,1,critical,self.plan)

    def test_three_families(self):
        for editor in ['opus','neon','astra','sol']:
            self.make(editor,'critical')
            self.assertTrue(self.check(editor,True))

    def test_missing_listen_notes(self):
        self.make(evidence='[SCENES] rep at 3 [COLOR] room at 4')
        self.assertRaises(ValueError,self.check)

    def test_finding_without_response(self):
        self.make(finding=True)
        self.assertRaises(FileNotFoundError,self.check)
        xr.save(self.folder/'answers.json',dict(merged_sha256=xr.sha(self.path),answers={'F1':'ok'}))
        self.assertRaises(ValueError,self.check)

    def test_answer_must_be_supported(self):
        self.make(finding=True)
        xr.save(self.folder/'answers.json',dict(merged_sha256=xr.sha(self.path),
                answers={'F1':'Checked the actual visible rep from 1 to 2'}))
        self.assertRaises(ValueError,self.check)
        self.n['issues'] = [dict(start=1,end=2,observation='rep visible',finding_id='F1',
                                 outcome='false_alarm',evidence='unobstructed at 1.4s')]
        self.check()

    def test_critical_ad(self):
        self.n['job'] = 'RA-10'
        self.make()
        self.assertRaises(ValueError,self.check)

    def test_wrong_export_and_plan(self):
        self.make()
        self.n['sha256'] = 'b'*64
        self.assertRaises(ValueError,self.check)
        self.n['sha256'] = 'a'*64
        self.plan.write_text('different')
        self.assertRaises(ValueError,self.check)


class Trial(unittest.TestCase):
    def test_single_tally(self):
        with TemporaryDirectory() as t:
            p = Path(t)
            for job in ['SL-10-A', 'SL-10-B', 'sl-10-b', 'DS-20']:
                trial.transact(p,'start',job=job,source='link')
            for job in ['SL-10-A','SL-10-B']:
                for _ in range(2):
                    trial.transact(p,'note',job=job,source='decision',review='SL-10:R2',codes=['scene','cut'])
            status = trial.transact(p,'note',job='DS-20',source='decision',review='R2',codes=['choice'])
            self.assertEqual(status['enrolled'],3)
            self.assertEqual(status['unique_correction_rounds'],1)
            self.assertEqual(status['affected']['scene'],2)
            self.assertFalse(status['report_due'])

    def test_cap_and_completion(self):
        data = {}
        for i in range(21):
            trial.record(data,'start',str(i),'receipt')
        self.assertEqual(len(data),20)
        self.assertFalse(trial.summary(data)['report_due'])
        for i in range(4):
            trial.record(data,'note',str(i),'source','R2',['other'])
        for job in data:
            trial.record(data,'close',job,'decision')
        result = trial.summary(data)
        self.assertTrue(result['report_due'] and result['targets_met'])
        self.assertEqual(result['reduction_percent'],54.3)
        self.assertRaises(ValueError,trial.record,data,'note','1','source','R3',['scene'])

    def test_repeated_colour_and_extra_reviews(self):
        data = {}
        for i in range(20):
            trial.record(data,'start',str(i),'receipt')
        for r in ['R2','R3']:
            trial.record(data,'note','1','source',r,['color'])
        trial.record(data,'note','2','source','R2',['extra'])
        for job in data:
            trial.record(data,'close',job,'decision')
        result = trial.summary(data)
        self.assertFalse(result['targets_met'])
        self.assertEqual(result['rounds_by_code']['color'],2)
        self.assertEqual(result['unique_correction_rounds'],2)


if __name__ == '__main__':
    unittest.main()
