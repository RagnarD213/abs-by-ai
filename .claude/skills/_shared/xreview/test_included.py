"""Offline cases. No account calls or live reviews."""
import datetime as dt
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import budget
import conservation as c
import xreview as x

class Included(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file=Path(tmp.name)/'video.mp4'
        self.file.write_bytes(b'fixture')
        self.at=c.VIDEO_ACCESS+dt.timedelta(minutes=15)
        self.reset=(self.at+dt.timedelta(days=2)).isoformat()
        self.u={'seven_day':dict(utilization=70,resets_at=self.reset),
                'limits':[dict(scope_key='fable',group='weekly',percent=98,resets_at=self.reset)],
                'extra_usage':dict(is_enabled=False)}
        for p in (patch.object(c,'paused',return_value=False),patch.object(c,'now',return_value=self.at)):
            p.start()
            self.addCleanup(p.stop)

    def route(self,key='demo',kind='clip',editor='astra',only=None):
        return c.route(editor,'critical',only,key,kind,self.at,number=2,
                       source=str(self.file),digest=x.sha(self.file),video_fable=not only)

    def test_assign(self):
        for key,kind in [('RO-1','content'),('SL-26','short'),('SRM-test','client'),('WV-7','website'),
                         ('AD-2','ad'),('OTHER','demo'),('WV-11','upsell'),('EDIT','vsl')]:
            for editor in ('astra','sol','opus','neon'):
                names,policy=self.route(key,kind,editor)
                self.assertEqual(set(names)-c.AV,{'fable'})
                self.assertTrue(c.AV.intersection(names))
                self.assertEqual(policy['provider'],'claude-max')
                m=dict(review_route=policy,reviewed_at=policy['at'],tier='critical',round=2,sha256=x.sha(self.file))
                self.assertEqual(x.receipt_route(m,editor,key),names)
                policy['job']='other'
                with self.assertRaises(ValueError):
                    x.receipt_route(m,editor,key)
        self.assertEqual(self.route(only='fable')[0],['fable'])
        self.assertEqual(self.route(only='astra,neon')[0],['astra','neon'])
        with self.assertRaises(ValueError):self.route(editor='fable')
        with self.assertRaises(ValueError):self.route(only='opus,fable')

    def test_main(self):
        for key,(title,n) in c.MAIN.items():
            names,p=c.route('astra','critical',None,key,title,self.at,number=n+1,source=self.file,digest=x.sha(self.file))
            self.assertEqual(names,['neon','astra','fable'])
            self.assertTrue(p['video_fable'])

    def test_launch_and_receipt(self):
        _,p=self.route()
        p.update(file=str(self.file))
        token=c.CONTEXT.set(p)
        self.addCleanup(c.CONTEXT.reset,token)
        with patch.object(budget,'usage_reading',return_value=(self.at,self.u)) as read:
            self.assertEqual(c.guard('fable'),'claude-max')
            self.assertFalse(read.called)
            self.assertEqual(c.guard('fable',True),'claude-max')
            read.assert_called_once()
            rec=dict(allowance=p['allowance'],started_at=self.at.isoformat())
            x.verify_allowance(rec)
            rec['allowance']['usage_credits']=True
            with self.assertRaises(ValueError):x.verify_allowance(rec)
            self.u['limits'][0]['percent']=100
            with self.assertRaises(c.Exhausted):c.guard('fable',True)
            p['digest']='c'*64
            with self.assertRaisesRegex(ValueError,'scope'):c.guard('fable',True)

    def test_limits(self):
        for key in ('extra_usage','limits','seven_day'):
            with self.assertRaises((KeyError,ValueError)):c.included(self.at,{k:v for k,v in self.u.items() if k!=key},self.at)
        for field in ('spend','extra_usage'):
            with self.assertRaises(ValueError):c.included(self.at,dict(self.u,**{field:{'is_enabled':True,'enabled':True}}),self.at)
        with self.assertRaises(ValueError):c.included(self.at,self.u,self.at+dt.timedelta(minutes=2))
        with self.assertRaises(ValueError):c.included(self.at,dict(self.u,limits=[]),self.at)
        with self.assertRaises(c.Exhausted):c.included(self.at,dict(self.u,seven_day=dict(utilization=100,resets_at=self.reset)),self.at)
        with self.assertRaises(c.Exhausted):c.included(self.at,dict(self.u,five_hour=dict(utilization=100,resets_at=self.reset)),self.at)
        self.u['limits'][0]['percent']=100
        with self.assertRaises(c.Exhausted):c.included(self.at,self.u,self.at)
        self.u['limits'][0]['percent']=0
        self.assertEqual(c.included(self.at,self.u,self.at)['limits']['fable']['used'],0)
