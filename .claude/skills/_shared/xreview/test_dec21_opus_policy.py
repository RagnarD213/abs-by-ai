import datetime as dt
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import conservation as c
import xreview as x

class AllOpusPolicy(TestCase):
    def test_current_and_historical_routes(self):
        old=c.ALL_OPUS_AT-dt.timedelta(seconds=1)
        with TemporaryDirectory() as root, patch.object(c,'paused',return_value=False):
            source=Path(root)/'cut.mp4'
            source.touch()
            for job,n,at,model in [
                ('WV-08',12,c.ALL_OPUS_AT,'opus'), ('SRM-JV-R5',40,c.ALL_OPUS_AT,'opus'),
                ('WV-11',12,c.ALL_OPUS_AT,'opus'), ('RA-36',3,c.ALL_OPUS_AT,'opus'),
                ('RA-47',6,c.ALL_OPUS_AT,'opus'), ('RO-40',2,c.ALL_OPUS_AT,'opus'),
                ('DS-95',1,c.ALL_OPUS_AT,'opus'), ('WV-12',5,c.ALL_OPUS_AT,None),
                ('RO-40',2,old,'duet'), ('SRM-JV-R5',40,old,'opus')]:
                for editor in ('astra','opus','neon'):
                    names,stamp=c.route(editor,'critical',None,job,'',at,number=n,digest='a'*64,source=str(source))
                    self.assertEqual(set(names)-c.AV,{model} if model else set())
                    if at>=c.ALL_OPUS_AT:
                        self.assertEqual(stamp['provider'],'claude-max' if model else None)
                    receipt=dict(review_route=stamp,tier='critical',round=n,sha256='a'*64,reviewed_at=at.isoformat())
                    self.assertEqual(x.receipt_route(receipt,editor,job),names)
            for denied in ('duet','fable'):
                with self.assertRaises(ValueError):
                    c.route('astra','critical',denied,'RA-47','',c.ALL_OPUS_AT,number=6,digest='a'*64,source=str(source))
    def test_high_effort(self):
        import inspect
        self.assertIn("'--effort','high'",inspect.getsource(x))
    def test_newest_opus_and_earlier_receipts(self):
        self.assertEqual(x.MODELS['opus'],'claude-opus-5-6')
        sub=dict(authMethod='claude.ai',apiProvider='firstParty',subscriptionType='max')
        for m,ok in (('claude-opus-5-6',1),('claude-opus-5-5',1),('claude-opus-5-4',0)):
            r=dict(provider='claude-max',model=m,returned_model=m,subscription=sub)
            if ok: x.verify_direct(r,'opus')
            else:
                with self.assertRaises(ValueError): x.verify_direct(r,'opus')
