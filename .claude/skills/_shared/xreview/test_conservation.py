import contextlib,datetime as dt,json,io,tempfile,unittest,shutil,time
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import conservation as c, budget as b, guard, xreview as x
from test_xreview import report

class Review(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        for ctx in (patch.object(c,'HOME',self.base/'logs'),patch.object(c,'paused',return_value=False)):
            ctx.start()
            self.addCleanup(ctx.stop)
    def test_matrix(self):
        for editor in x.PAIRS:
            for tier in ['routine','critical']:
                for job in ['ad','website','client','upsell','VSL ad','upsell test','WV-08','client VSL','test upsell','website video','demo']:
                    google=job in ['VSL ad','upsell test','WV-08','client VSL','test upsell']
                    for boundary in (c.EARLY,c.RESET):
                        for offset in (-1,0,1):
                            t=boundary+dt.timedelta(microseconds=offset)
                            for hold in (True,False):
                                active=not hold and t>=(c.EARLY if google else c.RESET)
                                names,p=c.select(editor,tier,job,'',t,hold)
                                if editor in ('opus','fable'):
                                    target=['astra','neon']+(['opus'] if active and google else [])
                                else:
                                    first,last=('astra','neon') if editor=='neon' else ('neon','astra')
                                    target=[first]+(['opus'] if active else [last] if tier=='critical' else [])
                                if t>=c.JV_RESERVATION and 'opus' in target:
                                    self.assertEqual(names,['duet' if v=='opus' else v for v in target])
                                    self.assertEqual(p,'duet-promo-only')
                                else:
                                    self.assertEqual(names,target)
                                    self.assertEqual(p,('antigravity' if google else 'claude-max') if 'opus' in names else None)
    def test_reservation(self):
        t=c.JV_RESERVATION
        for job in ('SRM-JV-R5','Joint Vigor VSL','Joint-Vigor'):
            self.assertEqual(c.select('astra','critical',job,'VSL',t),(['neon','opus'],'antigravity'))
            self.assertEqual(c.select('astra','critical',job,'VSL',t,True),(['neon','astra'],None))
        self.assertEqual(c.select('astra','critical','OTHER','VSL',t),(['neon','duet'],'duet-promo-only'))
        self.assertEqual(c.select('astra','critical','SRM-JV-OTO1-R2','Joint Vigor Upsell Test VSL',t),
                         (['neon','duet'],'duet-promo-only'))
        self.assertEqual(c.select('astra','critical','OTHER','VSL',t-dt.timedelta(seconds=1)),(['neon','opus'],'antigravity'))
        self.assertEqual(c.select('astra','critical','OTHER','ad',t),(['neon','astra'],None))
        with self.assertRaises(ValueError):c.route('astra','critical','opus','OTHER','VSL',t)
        with self.assertRaises(ValueError):x.command('duet',self.base,'',{})
        names,policy=c.route('astra','critical','astra,neon','OTHER','VSL',t)
        self.assertEqual(names,['astra','neon'])
    def test_only_empty_windows(self):
        t=c.now()
        w=(t+b.DAY*5).isoformat()
        s=(t+dt.timedelta(minutes=100)).isoformat()
        W=dict(id='3p-weekly',window='weekly',remaining_fraction=.5,reset_time=w)
        S=dict(id='3p-5h',window='5h',remaining_fraction=0,reset_time=s)
        usage=dict(status='SUCCESS',command=dict(name='usage',data=dict(groups=[dict(name='Claude and GPT models',buckets=[W,S])])))
        models=c.GOOGLE+'\tClaude Opus 5.5 (High)'
        for a,z,expected in [(.5,0,s),(0,0,w),(0,.75,w)]:
            W['remaining_fraction']=a;S['remaining_fraction']=z
            with self.assertRaises(c.Exhausted) as err:c.quota(models,usage)
            self.assertEqual(err.exception.reset,expected)
        W['remaining_fraction']=.5
        self.assertEqual(c.quota(models,usage)['weekly'],W)
    def test_duet_private_receipt(self):
        p=self.base/'duet-promo-abc.json'
        receipt=dict(report(name='duet'),model=x.MODELS['duet'],provider='duet-promo-only',sha256='abc',round=1,
                     destination_authorized=True,private_channel=True,paid_usage_credits=False,promo_only=True,
                     promo_sufficient=True,paid_usd=0,media_limits='Sampled frames, no audio or playback')
        self.assertIn('error',x.duet_record(self.base,'abc',1,10))
        for k,v in [('sha256','xyz'),('round',2),('provider','antigravity'),('paid_usage_credits',True),
                    ('promo_only',False),('promo_sufficient',False),('paid_usd',1),('destination_authorized',False),
                    ('method','video+audio'),('private_channel',False),('media_limits','')]:
            x.save(p,dict(receipt,**{k:v}))
            self.assertIn('error',x.duet_record(self.base,'abc',1,10))
        x.save(p,receipt)
        self.assertEqual(x.duet_record(self.base,'abc',1,10)['verdict'],'SHIP')
    def test_duet_and_watch_are_independent(self):
        job=self.base/'OTHER'
        job.mkdir()
        video=job/'a.mp4'
        video.write_bytes(b'fixture')
        brief=job/'R1-BRIEF.md'
        brief.write_text('plan')
        checks=job/'check.md'
        checks.write_text('check')
        a=SimpleNamespace(job=str(job),round=1,video=video,editor='astra',tier='critical',kind='VSL',brief=brief,checks=checks,
            title='Sample',only=None,sha256=None,timeout=50,frozen=None)
        calls=[]
        def fake(n,*args):
            calls.append(n)
            return dict(report(name=n),model=x.MODELS[n],seconds=3,usage={},sha256=x.sha(video))
        def prep(video,packet,brief,checks,*args):
            for f,name in [(brief,'plan.md'),(checks,'checks.md'),(x.SKILLS/'_shared/VIDEO-RULES.md','VIDEO-RULES.md'),(x.HERE/'schema.json','schema.json')]:
                shutil.copyfile(f,packet/name)
            return 'clip.mp4',10
        with patch.object(x,'prepare',prep),patch.object(x,'review',fake),patch.object(x,'loan',return_value=contextlib.nullcontext()),patch.object(c,'now',return_value=c.JV_RESERVATION):
            out=job/'round1/xreview'
            self.assertEqual(x.run(a),2)
            self.assertEqual(calls,['neon'])
            self.assertEqual(list(x.read(out/'merged.json')['failures']),['duet'])
            digest=x.sha(video)
            x.save(out/('duet-promo-'+digest+'.json'),dict(report(name='duet'),model=x.MODELS['duet'],
                provider='duet-promo-only',sha256=digest,round=1,destination_authorized=True,
                private_channel=True,paid_usage_credits=False,promo_only=True,promo_sufficient=True,
                paid_usd=0,media_limits='Fixture, sampled pictures only'))
            self.assertEqual(x.run(a),0)
            self.assertEqual(calls,['neon'])
            self.assertEqual(x.read(out/'merged.json')['reviewers'],['neon','duet'])
            x.clearance(out/'merged.json',digest,'astra',True)
            video.write_bytes(b'second fixture')
            self.assertEqual(x.run(a),2)
            self.assertEqual(calls,['neon','neon'])
    def test_standing_free_duet(self):
        t=c.FREE_DUET
        for job in ['other','Joint Vigor VSL','SRM-JV-OTO1-R2','ad','website']:
            self.assertEqual(c.route('astra','critical','duet',job,'',t)[0],['duet'])
        with self.assertRaises(ValueError):c.route('astra','critical','duet','ad','',c.JV_RESERVATION)
        with self.assertRaises(ValueError):c.with_promo(['neon','opus'],'antigravity',c.JV_RESERVATION,True)
        with self.assertRaises(ValueError):c.with_promo(['neon','astra'],None,t,True)
        self.assertEqual(c.with_promo(['astra','neon','opus'],'antigravity',t,True),(['astra','neon','duet'],'duet-promo-only'))
        self.assertEqual(c.select('astra','critical','Joint Vigor VSL','VSL',t),(['neon','opus'],'antigravity'))
        with patch.object(c,'paused',return_value=True):
            with self.assertRaises(ValueError):c.route('astra','critical','duet','ad','',t)
    @patch.dict('os.environ', {'EDIT_REVIEW_JOB':'Joint-Vigor-VSL'})
    def test_use_promo_after_opus_exhausted(self):
        job=self.base/'Joint-Vigor-VSL'
        job.mkdir()
        video=job/'a.mp4'
        video.write_bytes(b'local fixture')
        brief=job/'R1-BRIEF.md'
        brief.write_text('plan')
        checks=job/'check.md'
        checks.write_text('check')
        a=SimpleNamespace(job=str(job),round=1,video=video,editor='astra',tier='critical',kind='VSL',brief=brief,checks=checks,
            title='Joint Vigor VSL',only=None,sha256=None,timeout=50,frozen=None)
        calls=[]
        def fake(n,*args):
            calls.append(n)
            result=dict(report(name=n),model=x.MODELS[n],seconds=3,usage={},sha256=x.sha(video))
            if n=='opus':result.update(error='quota exhausted',pending_until='2026-12-16T00:00:00Z',verdict='INCOMPLETE')
            return result
        def prep(video,packet,brief,checks,*args):
            for f,name in [(brief,'plan.md'),(checks,'checks.md'),(x.SKILLS/'_shared/VIDEO-RULES.md','VIDEO-RULES.md'),(x.HERE/'schema.json','schema.json')]:
                shutil.copyfile(f,packet/name)
            return 'clip.mp4',10
        with patch.object(x,'prepare',prep),patch.object(x,'review',fake),patch.object(x,'loan',return_value=contextlib.nullcontext()),patch.object(c,'now',return_value=c.FREE_DUET):
            out=job/'round1/xreview'
            self.assertEqual(x.run(a),2)
            self.assertEqual(calls,['neon','opus'])
            self.assertEqual(list(x.read(out/'merged.json')['failures']),['opus'])
            digest=x.sha(video)
            rec=dict(report(name='duet'),model=x.MODELS['duet'],provider='duet-promo-only',sha256=digest,round=1,
                    destination_authorized=True,private_channel=True,paid_usage_credits=True,promo_only=True,
                    promo_sufficient=True,paid_usd=0,media_limits='Fixture only')
            f=out/('duet-promo-'+digest+'.json')
            x.save(f,rec)
            self.assertEqual(x.run(a),2)
            self.assertEqual(list(x.read(out/'merged.json')['failures']),['duet'])
            rec['paid_usage_credits']=False
            x.save(f,rec)
            self.assertEqual(x.run(a),0)
            self.assertEqual(x.read(out/'merged.json')['reviewers'],['neon','duet'])
            x.clearance(out/'merged.json',digest,'astra',True)
            production=x.sha(out/'merged.json')
            a.only='duet'
            self.assertEqual(x.run(a),2)  # sampled frames cannot supply a watching reviewer
            comp=next((out/'comparisons').glob('*/merged.json'))
            self.assertEqual(x.read(comp)['stats']['duet']['verdict'],'SHIP')
            self.assertEqual(list(x.read(comp)['failures']),['watch'])
            self.assertEqual(x.sha(out/'merged.json'),production)
            with self.assertRaises(ValueError):
                x.clearance(next((out/'comparisons').glob('*/merged.json')),digest,'astra',True)
            self.assertEqual(calls,['neon','opus'])
    def test_direct(self):
        for model in ('fable','opus'):
            with self.assertRaises(ValueError):x.command(model,self.base,'',{})
            with self.assertRaises(ValueError):c.route('astra','critical',model,'ad','',c.EARLY)
        with self.assertRaises(ValueError):c.route('astra','critical','fable','ad','',c.RESET)
        data={'cwd':'/tmp/Abs By AI','hook_event_name':'UserPromptSubmit'}
        self.assertTrue(guard.block(data,'claude -p --model opus'))
        self.assertFalse(guard.block(data,'claude'))
        self.assertTrue(guard.block(dict(data,tool_name='Agent'),'claude'))
    def test_explicit(self):
        row={'timestamp':c.now().isoformat(),'payload':{'message':'Run one Fable review for My film R2'}}
        for title,r in [('My film',1),('other',2)]:
            with self.assertRaises(ValueError):c.check_grant(row,title,r,'a',False)
        c.check_grant(row,'My film',2,'a',False)
        c.check_grant(row,'My film',2,'a',True)
        with self.assertRaises(ValueError):c.check_grant(row,'My film',2,'b',False)
        with self.assertRaises(ValueError):c.check_grant(dict(row,timestamp='2024-01-01T00:00:00Z'),'My film',2,'a',False)
    def test_google(self):
        week=dict(id='3p-weekly',window='weekly',remaining_fraction=0,reset_time=(c.now()+b.DAY).isoformat())
        data=dict(status='SUCCESS',command=dict(name='usage',data=dict(groups=[dict(name='Claude and GPT models',buckets=[week])])))
        models=c.GOOGLE+'\tClaude Opus 5.5 (High)'
        with self.assertRaises(ValueError):c.quota(models,data)
        week['remaining_fraction']=.1
        c.quota(models,data)
        with self.assertRaises(ValueError):c.quota('Neon',data)
        event=dict(model=c.GOOGLE,provider='antigravity',conversation_id='id',status='SUCCESS')
        c.returned(event)
        for bad in (dict(model='sonnet'),dict(provider='vertex'),dict(provider=None),dict(model=None)):
            with self.assertRaises(ValueError):c.returned(dict(event,**bad))
        names,policy=c.route('astra','critical',None,'SRM-JV-R5','Joint Vigor VSL',c.EARLY)
        token=c.CONTEXT.set(policy)
        try:
            with patch.object(c,'now',return_value=c.RESET):
                with self.assertRaises(ValueError):x.command('opus',self.base,'',{})
                with patch.object(c,'paused',return_value=True),self.assertRaises(ValueError):c.guard('opus')
        finally:c.CONTEXT.reset(token)
    def test_unused_antigravity_after_rollover(self):
        models=c.GOOGLE+'\tClaude Opus 5.5 (High)'
        weekly=dict(id='3p-weekly',window='weekly',remaining_fraction=1)
        short=dict(id='3p-5h',window='5h',remaining_fraction=1)
        def usage(*buckets):
            return dict(status='SUCCESS',command=dict(name='usage',
                data=dict(groups=[dict(name='Claude and GPT models',buckets=buckets)])))
        q=c.quota(models,usage(weekly,short))
        self.assertTrue(q['fully_unused'])
        self.assertEqual(q['weekly'],weekly)
        self.assertNotIn('reset_time',q['weekly'])
        for pair in [(weekly,), (weekly,weekly), (weekly,dict(short,disabled=True)),
                     (weekly,dict(short,remaining_fraction=0)), (dict(weekly,remaining_fraction=.9),short),
                     (dict(weekly,remaining_fraction=None),short), (weekly,dict(short,remaining_fraction=True)),
                     (dict(weekly,reset_time=(c.now()-b.DAY).isoformat()),short)]:
            with self.assertRaises(ValueError):
                c.quota(models,usage(*pair))
        with self.assertRaises(c.Exhausted):
            c.quota(models,usage(dict(weekly,reset_time=(c.now()+b.DAY).isoformat()),dict(short,remaining_fraction=0)))
    def test_neon_and_opus_use_separate_allowances(self):
        reset = (c.now()+b.DAY).isoformat()
        week = dict(id='gemini-weekly', window='weekly', remaining_fraction=.6, reset_time=reset)
        short = dict(id='gemini-5h', window='5h', remaining_fraction=.9, reset_time=reset)
        third = dict(id='3p-weekly', window='weekly', remaining_fraction=0, reset_time=reset)
        groups = [dict(name='Claude and GPT models', buckets=[third]),
                  dict(name='Gemini Models', buckets=[week,short])]
        data = dict(status='SUCCESS', command=dict(name='usage', data=dict(groups=groups)))
        model = x.MODELS['neon']
        models = c.GOOGLE+'\tClaude Opus 5.5 (High)\n'+model+'\tGemini 4 Neon (High)'
        self.assertEqual(c.neon_quota(models,data,model)['weekly'], week)
        renamed = model+'\tGemini Neon (High)'
        self.assertEqual(c.neon_quota(renamed,data,model)['weekly'], week)
        for invalid in (renamed.replace('High', 'XHigh'), renamed.replace('neon-high', 'neon-low')):
            with self.assertRaisesRegex(ValueError, 'Neon High missing'):
                c.neon_quota(invalid,data,model)
        with self.assertRaises(c.Exhausted):
            c.quota(models,data)
        third['remaining_fraction'] = 1
        short['remaining_fraction'] = 0
        self.assertEqual(c.quota(models,data)['weekly'],third)
        with self.assertRaisesRegex(c.Exhausted, 'Gemini quota'):
            c.neon_quota(models,data,model)
        short['disabled'] = True
        self.assertEqual(c.neon_quota(models,data,model)['model'],model)
        for invalid in [dict(remaining_fraction=0),dict(disabled=True),
                        dict(reset_time=(c.now()-b.DAY).isoformat()),dict(remaining_fraction=None)]:
            groups[1]['buckets'] = [dict(week,**invalid)]
            with self.assertRaises(ValueError):
                c.neon_quota(models,data,model)
        groups[1]['buckets'] = [week]
        with self.assertRaises(ValueError):
            c.neon_quota(models.splitlines()[0],data,model)
        with self.assertRaises(ValueError):
            c.neon_quota(models,dict(data,status='ERROR'),model)
        groups.pop()
        with self.assertRaises(ValueError):
            c.neon_quota(models,data,model)

    def test_neon_response(self):
        event=dict(response=report(name='neon'),status='SUCCESS')
        self.assertEqual(x.response('neon',io.StringIO(json.dumps(event)),{'provider':'antigravity'}),event['response'])
    def test_retry(self):
        job=self.base/'RA-1'
        job.mkdir()
        video=job/'a.mp4'
        video.write_bytes(b'abc')
        brief=job/'R1-BRIEF.md'
        brief.write_text('plan')
        checks=job/'check.md'
        checks.write_text('check')
        a=SimpleNamespace(job=str(job),round=1,video=video,editor='astra',tier=None,kind='ad',brief=brief,checks=checks,
            title='Sample',only=None,sha256=None,timeout=50,frozen=None)
        calls=[]
        def fake(n,*args):
            calls.append(n)
            r=dict(report(name=n),model=x.MODELS[n],seconds=3,usage={},sha256=x.sha(video))
            if n=='neon' and calls.count(n)==1:r.update(error='fail',verdict='INCOMPLETE')
            return r
        def prep(video,packet,brief,checks,*args):
            for f,name in [(brief,'plan.md'),(checks,'checks.md'),(x.SKILLS/'_shared/VIDEO-RULES.md','VIDEO-RULES.md'),(x.HERE/'schema.json','schema.json')]:
                shutil.copyfile(f,packet/name)
            return 'clip.mp4',10
        with patch.object(x,'prepare',prep),patch.object(x,'review',fake),patch.object(x,'loan',return_value=contextlib.nullcontext()),patch.object(c,'now',return_value=c.EARLY):
            self.assertEqual(x.run(a),2)
            self.assertEqual(x.run(a),0)
            self.assertEqual(calls.count('astra'),1)
            with patch.object(c,'now',return_value=c.RESET):
                self.assertEqual(x.run(a),0)
                self.assertEqual(len(calls),3)
            path=job/'round1/xreview/merged.json'
            x.clearance(path,x.sha(video),'astra',True)
            for f in [video,brief,checks]:
                f.write_text('changed'+f.name)
                before=len(calls)
                x.run(a)
                self.assertEqual(len(calls),before+2)
    def test_meter(self):
        s={}
        for i in range(1,8):
            at=c.RESET+b.DAY*i-dt.timedelta(seconds=1)
            row=b.evaluate(s,(at,i*12,c.RESET+7*b.DAY),at)
            self.assertEqual(row['budget'],i*12)
            self.assertFalse(s['over'])
        s={}
        def read(hours,amount):
            t=c.RESET+dt.timedelta(hours=hours)
            b.evaluate(s,(t,amount,c.RESET+7*b.DAY),t)
        read(1,0.4)
        read(2,1.0)
        read(3,2.0)
        read(4,2.5)
        self.assertEqual(len(s['pending']),1)
        b.choose(s,s['latest'],'keep',c.RESET+b.DAY)
        read(5,2.5)
        read(6,3.2)
        key=s['latest']
        b.choose(s,key,'disable',c.RESET+b.DAY)
        s=json.loads(json.dumps(s))
        read(24,14)
        read(48,26)
        self.assertEqual(len(s['pending']),2)
        with self.assertRaises(ValueError):read(49,None)
        with self.assertRaises(ValueError):read(1,1)
        self.assertTrue(s['paused'])
        t=c.RESET+b.DAY*7
        b.evaluate(s,(t,0,t+b.DAY*7),t)
        self.assertFalse(s['paused'])
        self.assertEqual(s['closures'][-1]['budget'],84)
        with self.assertRaises(ValueError):b.choose(s,key,'disable',t)
