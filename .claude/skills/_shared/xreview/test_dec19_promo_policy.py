import datetime as dt
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import conservation as c
import xreview as x

AT=c.PROMO_POLICY_AT+dt.timedelta(minutes=4)
DIGEST='a'*64
EXHAUSTED=dict(source='signed-in-claude-duet',promo_exhausted=True,paid_usage_credits=False,
               checked_at=c.PROMO_POLICY_AT.isoformat())

class OpusDuetPolicy(TestCase):
    def check_route(self,key,expected,exhaustion=None,hold=False,n=1,editor='astra'):
        with TemporaryDirectory() as root:
            source=Path(root)/'test.mp4'
            source.touch() # Routing only, no model launch.
            with patch.object(c,'paused',return_value=hold), patch.object(c,'promo_exhaustion',return_value=exhaustion):
                names,stamp=c.route(editor,'critical',None,key,'',AT,number=n,digest=DIGEST,source=str(source))
            self.assertEqual(set(names)-c.AV,{expected} if expected else set())
            self.assertTrue(set(names)&c.AV)
            self.assertEqual(stamp['provider'],{'opus':'claude-max','duet':'duet-promo-only',None:None}[expected])
            m=dict(review_route=stamp,tier='critical',round=n,sha256=DIGEST,reviewed_at=AT.isoformat())
            self.assertEqual(x.receipt_route(m,editor,key),names)
            return m

    def test_revenue_categories_and_playback(self):
        for key in ['WV-08','SRM-JV-R5','SRM-JV-OTO1-R2','WV-11','RA-37','RA-46']:
            for editor in ['astra','sol','neon','opus']:
                self.check_route(key,'opus',editor=editor)
        self.check_route('WV-12',None,n=5)
        self.check_route('RA-37',None,hold=True)
        self.check_route('UNKNOWN',None)

    def test_content_before_and_after_verified_exhaustion(self):
        for key in ['RO-40','DS-95','SL-02']:
            self.check_route(key,'duet')
            self.check_route(key,'opus',EXHAUSTED)
            self.check_route(key,'duet',dict(EXHAUSTED,paid_usage_credits=True))
            self.check_route(key,'duet',dict(EXHAUSTED,checked_at=(AT+dt.timedelta(days=1)).isoformat()))

    def test_opus_content_receipt_requires_exhaustion_evidence(self):
        m=self.check_route('RO-40','opus',EXHAUSTED)
        m['review_route']['duet_exhaustion']=None
        with self.assertRaises(ValueError):
            x.receipt_route(m,'astra','RO-40')

    def test_fable_stays_off(self):
        with patch.object(c,'paused',return_value=False):
            with self.assertRaisesRegex(ValueError,'Fable reviews are paused'):
                c.route('astra','critical','fable','WV-08','',AT,number=12,digest=DIGEST)
