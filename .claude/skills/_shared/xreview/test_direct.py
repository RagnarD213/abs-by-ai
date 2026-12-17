import io
import json
import os
from pathlib import Path
from types import SimpleNamespace
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import xreview as x
import conservation as c
from test_xreview import report

class DirectReview(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        for mock in (patch.object(c,'paused',return_value=False),patch.object(c,'now',return_value=c.DIRECT)):
            mock.start()
            self.addCleanup(mock.stop)

    def test_jobs(self):
        for job,kind in [('SRM-JV-OTO1-R2','Joint Vigor VSL upsell test'),('WV-09','All American Greens upsell'),
                         ('SRM-JV-R5','Joint Vigor downsell'),('RA-40','All American Greens ad'),
                         ('WV-08','upsell'),('OTHER','client VSL'),('RO-12','content'),('WV-11','website')]:
            for editor in x.PAIRS:
                names,p=c.select(editor,'critical',job,kind,c.DIRECT,number=40)
                self.assertTrue(c.AV.intersection(names))
                self.assertEqual((names[-1],p),('opus','claude-max'))
                self.assertFalse({'duet','fable'}.intersection(names))
                self.assertIsNone(c.select(editor,'critical',job,kind,c.DIRECT,True,number=40)[1])
        self.assertEqual(c.route('astra','critical','neon','WV-08','VSL',c.DIRECT,number=12)[0],['neon'])

    def test_main_scope(self):
        for key,(title,n) in c.MAIN.items():
            for number in (n,n+1,n+50):
                names,p=c.select('astra','critical',key,title,c.DIRECT,number=number)
                self.assertEqual((names,p),(['neon','astra','fable'],'claude-max'))
            self.assertNotIn('fable',c.select('astra','critical',key,title,c.DIRECT,number=n-1)[0])
            for bad in ['upsell 1','OTO1','Downsell','content','short','square']:
                self.assertIsNone(c.main_film(key,bad))
            with patch.object(c,'grant',side_effect=ValueError),self.assertRaises(ValueError):
                c.route('astra','critical','fable',key,title,c.DIRECT,title,n,'a'*64,source='/tmp/not-a-film.mp4')

    def test_direct_launch(self):
        _,policy=c.route('astra','critical',None,'RA-40','ad',c.DIRECT,number=1)
        token=c.CONTEXT.set(policy)
        self.addCleanup(c.CONTEXT.reset,token)
        with patch.dict(os.environ,{'ANTHROPIC_API_KEY':'test','CLAUDE_CODE_USE_VERTEX':'1','CLAUDE_CODE_OAUTH_TOKEN':'test'}):
            env=x.clean_env()
            self.assertFalse({'ANTHROPIC_API_KEY','CLAUDE_CODE_USE_VERTEX','CLAUDE_CODE_OAUTH_TOKEN'} & env.keys())
        auth=dict(loggedIn=True,authMethod='claude.ai',apiProvider='firstParty',subscriptionType='max')
        with patch.object(x.sp,'run') as run:
            for change in [dict(loggedIn=False),dict(apiProvider='vertex'),dict(subscriptionType=None),
                           dict(authMethod='apiKey'),dict(apiKeySource='env')]:
                run.return_value=SimpleNamespace(returncode=0,stdout=json.dumps(dict(auth,**change)))
                with self.assertRaises(ValueError):x.command('opus',self.root,'',env)
            run.return_value=SimpleNamespace(returncode=0,stdout=json.dumps(auth))
            args=x.command('opus',self.root,'',env)
            self.assertEqual(args[:4],['claude','-p','--model',x.MODELS['opus']])
            self.assertNotIn('--fallback-model',args)
            self.assertNotIn('loggedIn',policy['subscription'])
            with patch.object(c,'paused',return_value=True),self.assertRaises(ValueError):c.guard('opus',True)

    def test_direct_receipt(self):
        for name in ('opus','fable'):
            rec=dict(provider='claude-max',subscription=dict(authMethod='claude.ai',apiProvider='firstParty',subscriptionType='max'))
            event=dict(is_error=False,modelUsage={x.MODELS[name]:{}},result=json.dumps(report(name=name)))
            for change in [dict(is_error=True),dict(modelUsage={'other':{}}),dict(is_extra_usage=True),dict(billing_source='api')]:
                with self.assertRaises(ValueError):x.response(name,io.StringIO(json.dumps(dict(event,**change))),rec)
            x.response(name,io.StringIO(json.dumps(event)),rec)
            x.verify_direct(rec,name)
            for change in [dict(subscription={}),dict(provider='antigravity'),dict(returned_model='other')]:
                with self.assertRaises(ValueError):x.verify_direct(dict(rec,**change),name)

    def test_historical_receipts(self):
        for job in ('SRM-JV-R5','WV-08'):
            _,stamp=c.route('astra','critical',None,job,'VSL',c.RESET,number=35,digest='a')
            stamp.update(policy=c.OLD_POLICY,at=c.DIRECT.isoformat())
            m=dict(tier='critical',review_route=stamp,reviewed_at=stamp['at'],round=35,sha256='a')
            self.assertEqual(x.receipt_route(m,'astra',job),stamp['approved'])
            stamp['policy']=c.POLICY
            with self.assertRaises(ValueError):x.receipt_route(m,'astra',job)

    def test_standing_scope_and_revocation(self):
        with patch.object(c,'HOME',self.root),patch.object(c,'APPROVAL_HASHES',{c.hashlib.sha256(b'fixture').hexdigest()}):
            proof=self.root/'main-vsl-approval.json'
            for key,(title,n) in c.MAIN.items():
                clip=self.root/'_edit_work'/key/('r'+str(n))/'main.mp4'
                clip.parent.mkdir(parents=True)
                clip.write_bytes(b'offline')
                digest=x.sha(clip)
                def route():
                    return c.route('astra','critical',None,key,title,c.DIRECT,title,n,digest,str(clip))
                self.assertNotIn('fable',route()[0])
                turn=dict(role='user',id='offline',text='fixture')
                proof.write_text(json.dumps(dict(user_turn=turn,scope={k:v[1] for k,v in c.MAIN.items()},
                    model=x.MODELS['fable'],provider='claude-max',active=True,user_turn_sha256=x.fingerprint(turn))))
                names,stamp=route()
                self.assertIn('fable',names)
                for job,kind,r,path in [(key,title,n+1,clip),('RA-40',title,n,clip),(key,'upsell',n,clip),
                                        (key,title,n,self.root/'clip.mp4'),(key,title,n,clip.parent/'oto1.mp4')]:
                    self.assertIsNone(c.standing(job,kind,r,digest,path))
                token=c.CONTEXT.set(dict(stamp,file=str(clip)))
                try:
                    self.assertEqual(c.guard('fable'),'claude-max')
                    proof.unlink()
                    with patch.object(c,'grant',side_effect=ValueError),self.assertRaises(ValueError):
                        c.guard('fable',consume=True)
                finally:
                    c.CONTEXT.reset(token)
