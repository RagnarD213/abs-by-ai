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
                                self.assertEqual(names,target)
                                self.assertEqual(p,('antigravity' if google else 'claude-max') if 'opus' in names else None)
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
        names,policy=c.route('astra','critical',None,'VSL','',c.EARLY)
        token=c.CONTEXT.set(policy)
        try:
            with patch.object(c,'now',return_value=c.RESET):
                self.assertTrue(x.command('opus',self.base,'',{})[0].endswith('/agy'))
                with patch.object(c,'paused',return_value=True),self.assertRaises(ValueError):c.guard('opus')
        finally:c.CONTEXT.reset(token)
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
