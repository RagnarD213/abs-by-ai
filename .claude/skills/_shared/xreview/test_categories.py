"""Real run/clearance with offline packets, fake providers and no network."""
import contextlib
import datetime as dt
import os
from pathlib import Path
import shutil
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import budget
import conservation as c
import xreview as x
from test_xreview import report

class CategoryTest(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.calls=[]
        self.failed=False
        self.at=c.BY_CATEGORY+dt.timedelta(hours=1)
        reset=(self.at+dt.timedelta(days=1)).isoformat()
        self.usage=dict(seven_day=dict(utilization=10,resets_at=reset),
                        limits=[dict(group='weekly',scope_key='fable',percent=7,resets_at=reset)],
                        extra_usage=dict(is_enabled=False))
        self.offline=patch.object(budget,'usage_reading',return_value=(self.at,self.usage))
        self.read=self.offline.start()
        self.addCleanup(self.offline.stop)
        for p in (patch.object(c,'now',return_value=self.at),patch.object(c,'paused',return_value=False),
                  patch.object(x,'prepare',self.packet),patch.object(x,'review',self.fake),
                  patch.object(x,'loan',return_value=contextlib.nullcontext()),
                  patch.dict(os.environ,{'EDIT_REVIEW_JOB':'','EDIT_BATCH_JOB':'','GATE_GROUP':''})):
            p.start()
            self.addCleanup(p.stop)

    def packet(self,video,packet,brief,checks,*args):
        for f,name in [(brief,'plan.md'),(checks,'checks.md'),(x.SKILLS/'_shared/VIDEO-RULES.md','VIDEO-RULES.md'),
                       (x.HERE/'schema.json','schema.json')]:
            shutil.copyfile(f,packet/name)
        return 'clip.mp4',10

    def fake(self,n,packet,clip,duration,digest,*args):
        self.calls.append(n)
        r=dict(report(name=n),model=x.MODELS[n],seconds=3,usage={},sha256=digest)
        if n in ('fable','opus'):
            c.guard(n)
            provider=c.guard(n,consume=True)
            ctx=c.CONTEXT.get()
            r.update(provider=provider,returned_model=x.MODELS[n],started_at=self.at.isoformat(),
                     subscription=dict(authMethod='claude.ai',apiProvider='firstParty',subscriptionType='max'),
                     allowance=ctx.get('allowance'))
        if n=='neon' and self.failed:
            r.update(error='fixture failed',verdict='INCOMPLETE')
        return r

    def args(self,job):
        root=self.root/'_edit_work'/job/'nested'
        root.mkdir(parents=True,exist_ok=True)
        clip=root/'short.mp4'
        clip.write_bytes(b'short fixture')
        brief=root/'R1-BRIEF.md'
        brief.write_text('plan')
        checks=root/'checks'
        checks.write_text('check')
        return SimpleNamespace(job=root,round=1,video=clip,editor='astra',tier='critical',kind='ad',brief=brief,
            checks=checks,title='Misleading title VSL Opus short ad content',only=None,sha256=None,timeout=5,frozen=None)

    def run_case(self,key,expected):
        a=self.args(key)
        out=a.job/'round1/xreview/merged.json'
        self.assertEqual(x.run(a),0 if expected else 2)
        m=x.read(out)
        self.assertTrue(c.AV.intersection(m['reviewers']))
        self.assertEqual(set(m['reviewers'])-c.AV,{expected} if expected else set())
        if expected:
            x.clearance(out,x.sha(a.video),'astra',True)
            before=len(self.calls)
            self.assertEqual(x.run(a),0)
            self.assertEqual(len(self.calls),before)
        else:
            self.assertIn('claude',m['failures'])
            with self.assertRaises(ValueError):
                x.clearance(out,x.sha(a.video),'astra',True)
        return a

    def test_launch_matrix(self):
        for key in ('WV-08','SRM-JV-R5','WV-03','WV-01B','WV-09','SRM-JV-OTO1-R2','RA-17','RA-38','RA-55','RA-43','RA-35','RA-46'):
            self.run_case(key,'fable')
        for key in ('RO-40','DS-95','SL-29'):
            self.run_case(key,'opus')
        for key in ('UNKNOWN','RA-900','VSL','RA-40 misleading title'):
            self.run_case(key,None)
        self.assertEqual(self.read.call_count,15)

    def test_override_scope(self):
        with patch.dict(c.categories.OVERRIDES,{'RA-38':dict(model='opus',round=1,owner_message='Sentinel_'+'0'*32)}):
            a=self.run_case('RA-38','opus')
            self.assertEqual(c.assignment('RA-38',a.video,2,None)['model'],'fable')
            a.only='fable'
            with self.assertRaises(ValueError):x.run(a)
        with patch.dict(c.categories.OVERRIDES,{'RO-40':dict(model='fable',owner_message='Sentinel_'+'1'*32)}):
            self.run_case('RO-40','fable')
        with patch.dict(c.categories.OVERRIDES,{'RO-40':dict(model='fable')}):
            with self.assertRaises(ValueError):c.assignment('RO-40',None,1,None)

    def test_fail_closed(self):
        a=self.args('RO-40')
        for a.only in ('fable','duet','opus,fable'):
            with self.assertRaises(ValueError):x.run(a)
        a.only=None
        a.fable=True
        with self.assertRaises(ValueError):x.run(a)
        a.fable=False
        with patch.dict(os.environ,{'EDIT_REVIEW_JOB':'RA-38'}),self.assertRaises(ValueError):x.run(a)
        with patch.object(c,'paused',return_value=True):self.run_case('RO-40',None)
        with patch.dict(c.categories.CATEGORIES,{'long-ad':{'RO-40'}}):self.run_case('RO-40',None)
        ad=self.args('RA-43')
        ad.only='opus'
        with self.assertRaises(ValueError):x.run(ad)
        self.read.assert_not_called()
        self.usage['extra_usage']['is_enabled']=True
        for n in ('opus','fable'):
            with self.assertRaises(ValueError):c.included(self.at,self.usage,self.at,n)

    def test_keep_prior_claude_on_viewing_retry(self):
        a=self.args('RA-38')
        self.failed=True
        with patch.object(c,'now',return_value=c.VIDEO_ACCESS):
            self.assertEqual(x.run(a),2)
        self.failed=False
        self.assertEqual(x.run(a),0)
        self.assertCountEqual(self.calls,['neon','opus','neon'])
        self.assertEqual(x.run(a),0)
        self.assertEqual(len(self.calls),3)

    def test_verified_owner_exceptions(self):
        for job,n,model in [('WV-08',12,'opus'),('SRM-JV-OTO1-R2',6,'opus'),('RA-37',6,'opus'),
                            ('WV-12',4,'viewers'),('WV-12',5,'viewers')]:
            a=self.args(job)
            a.round=n
            a.brief=a.brief.rename(a.job/f"R{n}-BRIEF.md")
            self.assertEqual(x.run(a),0)
            path=a.job/f'round{n}/xreview/merged.json'
            self.assertEqual(x.read(path)['review_route']['assignment']['model'],model)
            x.clearance(path,x.sha(a.video),'astra',True)
            if n!=4:
                self.assertIn('fable',c.select('astra','critical',job,'',self.at,number=n+1)[0])
            a.only='fable'
            with self.assertRaises(ValueError):x.run(a)

    def test_existing_viewer_wrappers(self):
        for job,n,scope in [('WV-11',7,dict(job_privacy_hold=True,handoff_sha256=c.categories.PRIVATE_HANDOFF,
                                      restriction='No setup, other upload, publication or scheduling.')),
            ('WV-12',5,dict(owner_restriction=dict(job='WV-12',round=5,thread='01a28596-aef1-71e0-8952-d39897073747',
                                    instruction='Use Astra and Neon reviews only.',claude_hold=True)))]:
            label=job+' '+job
            names,p=c.select('astra','critical',label,'AD',self.at,True,number=n)
            self.assertEqual((names,p),(['neon','astra'],None))
            stamp=dict(policy=c.POLICY,job=label,kind='AD',paused=True,provider=None,editor='astra',tier='critical',
                       approved=names,authorization=None,number=n,at=self.at.isoformat(),digest='a'*64,**scope)
            m=dict(review_route=stamp,round=n,tier='critical',sha256=stamp['digest'],reviewed_at=stamp['at'])
            self.assertEqual(x.receipt_route(m,'astra',job),names)
            stamp.pop(next(iter(scope)))
            with self.assertRaises(ValueError):x.receipt_route(m,'astra',job)

    def test_astra_pause_drops_astra_unless_asked(self):
        with patch.object(c,'now',return_value=c.FABLE_PAUSE),patch.object(x.astra_pause,'paused',return_value=True):
            a=self.args('WV-08')
            out=a.job/'round1/xreview/merged.json'
            self.assertEqual(x.run(a),0)
            self.assertEqual(x.read(out)['reviewers'],['neon'])
            x.clearance(out,x.sha(a.video),'astra',True)
            a=self.args('SRM-JV-R5')
            a.dan_asked_astra='run Astra on this one'
            out=a.job/'round1/xreview/merged.json'
            self.assertEqual(x.run(a),0)
            self.assertIn('astra',x.read(out)['reviewers'])

    def test_pause_keeps_viewing_without_wait_or_substitution(self):
        with patch.object(c,'now',return_value=c.FABLE_PAUSE),patch.object(c,'grant',side_effect=AssertionError):
            for key in ('WV-08','SRM-JV-R5','WV-03','WV-09','SRM-JV-OTO1-R2','RA-36','RA-43'):
                a=self.args(key)
                a.fable=True
                out=a.job/'round1/xreview/merged.json'
                self.assertEqual(x.run(a),0)
                m=x.read(out)
                self.assertEqual(m['reviewers'],['neon','astra'] if key in c.MAIN else ['neon'])
                self.assertNotIn('pending_fable',m)
                self.assertFalse(m['review_route']['video_fable'])
                self.assertIsNone(m['review_route']['provider'])
                x.clearance(out,x.sha(a.video),'astra',True)
                before=self.calls[:]
                self.assertEqual(x.run(a),0)
                for a.only in ('fable','neon,fable','opus'):
                    with self.assertRaises(ValueError):x.run(a)
                self.assertEqual(self.calls,before)
                for editor in x.PAIRS:
                    for hold in (True,False):
                        names,p=c.select(editor,'critical',key,'',c.FABLE_PAUSE,hold,number=99,video_fable=True)
                        self.assertTrue(names and set(names)<=c.AV)
                        self.assertIsNone(p)
        self.read.assert_not_called()

    def test_current_scoped_exceptions(self):
        self.at=c.FABLE_PAUSE
        self.read.return_value=(self.at,self.usage)
        self.usage['seven_day']['resets_at']=(self.at+dt.timedelta(days=1)).isoformat()
        with patch.object(c,'now',return_value=self.at):
            self.test_existing_viewer_wrappers()
            for key in ('RO-40','SL-23','DS-95'):
                self.run_case(key,'opus')
            for key,n,expected in [('WV-08',12,'opus'),('SRM-JV-OTO1-R2',6,'opus'),('RA-37',6,'opus'),
                                   ('WV-12',4,'viewers'),('WV-12',5,'viewers')]:
                a=self.args(key)
                a.round=n
                a.brief=a.brief.rename(a.job/f'R{n}-BRIEF.md')
                self.assertEqual(x.run(a),0)
                file=a.job/f'round{n}/xreview/merged.json'
                self.assertEqual(x.read(file)['review_route']['assignment']['model'],expected)
                x.clearance(file,x.sha(a.video),'astra',True)
            self.assertNotIn('fable',self.calls)
            self.run_case('UNKNOWN',None)

    def test_pause_stale_grants_and_hook(self):
        import guard,hashlib,json,time
        a=self.args('WV-08')
        _,stamp=c.route('astra','critical',None,'WV-08','AD',self.at,number=13,
                        source=a.video,digest=x.sha(a.video))
        self.assertIn('fable',stamp['approved'])
        token=c.CONTEXT.set(dict(stamp,file=str(a.video)))
        self.addCleanup(c.CONTEXT.reset,token)
        with patch.object(c,'now',return_value=c.FABLE_PAUSE),patch.dict(c.categories.OVERRIDES,
                {'WV-08':dict(model='fable',round=13,owner_message='Sentinel_'+'2'*32)}):
            self.assertIsNone(c.standing('WV-08','AD',13,x.sha(a.video),a.video))
            self.assertEqual(c.assignment('WV-08',a.video,13,x.sha(a.video))['model'],'playback')
            with self.assertRaisesRegex(ValueError,'paused'):c.guard('fable',True)
            with self.assertRaisesRegex(ValueError,'paused'):c.grant('title',13,x.sha(a.video),True)
            self.read.assert_not_called()
        data=dict(cwd=str(self.root),hook_event_name='UserPromptSubmit',prompt='old')
        with patch.dict(os.environ,{'ABS_REVIEW_PACKET':str(self.root.resolve())}):
            for model in ('fable','opus'):
                (self.root/'.launch.json').write_text(json.dumps(dict(expires=time.time()+50,
                    prompt=hashlib.sha256(b'old').hexdigest(),model=model)))
                self.assertTrue(guard.block(data,'claude -p --model=claude-fable-5-2 --agent ra-reviewer'))
                self.assertEqual(guard.block(data,'claude -p --model '+x.MODELS[model]+' --agent ra-reviewer'),model=='fable')

    def test_pause_preserves_completed_review_on_av_retry(self):
        a=self.args('RA-36')
        self.failed=True
        self.assertEqual(x.run(a),2)
        folder=a.job/'round1/xreview'
        digest=x.sha(folder/'fable.json')
        shutil.rmtree(folder/'completed')
        self.failed=False
        with patch.object(c,'now',return_value=c.FABLE_PAUSE):
            self.assertEqual(x.run(a),0)
            self.assertEqual(x.sha(folder/'fable.json'),digest)
            self.assertEqual(x.run(a),0)
            self.assertCountEqual(self.calls,['neon','neon','fable'])
            x.clearance(folder/'merged.json',x.sha(a.video),'astra',True)

    def test_pause_drops_unfinished_fable_on_retry(self):
        a=self.args('RA-43')
        def offline(n,*args):
            if n=='fable':
                return dict(error='pending',pending_until='later',seconds=0,usage={},verdict='INCOMPLETE')
            return self.fake(n,*args)
        with patch.object(x,'review',offline):
            self.assertEqual(x.run(a),2)
        file=a.job/'round1/xreview/merged.json'
        self.assertIn('pending_fable',x.read(file))
        with patch.object(c,'now',return_value=c.FABLE_PAUSE):
            self.assertEqual(x.run(a),0)
            self.assertNotIn('pending_fable',x.read(file))
            self.assertEqual(self.calls,['neon'])
            x.clearance(file,x.sha(a.video),'astra',True)
