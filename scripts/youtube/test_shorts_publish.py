import io
from datetime import datetime, timedelta, timezone
import unittest
from unittest.mock import patch
from PIL import Image
import shorts_publish as m


def png(color, size=(108,192)):
    out=io.BytesIO();Image.new('RGB',size,color).save(out,format='PNG');return out.getvalue()


class PrepublishTests(unittest.TestCase):
    def setUp(self):
        self.when=(datetime.now(timezone.utc)+timedelta(days=2)).isoformat()
        self.post={'target':{'title':'Approved Short'},'content':{'text':'Exact approved description'}}
        self.video={'snippet':{'channelId':m.cover.CHANNEL,'title':'Approved Short','description':'Exact approved description'},
                    'processingDetails':{'processingStatus':'succeeded'},'status':{'privacyStatus':'private'}}

    def test_cover_verified_while_private_can_be_scheduled(self):
        m.assert_ready_to_arm(self.video,self.post,png('red'),png('red'),self.when)

    def test_missing_or_wrong_cover_blocks_publication(self):
        for served in (None,png('blue'),png('red',(192,108))):
            with self.subTest(served=bool(served)),self.assertRaises(ValueError):
                m.assert_ready_to_arm(self.video,self.post,png('red'),served,self.when)

    def test_unfinished_processing_blocks_even_with_correct_cover(self):
        self.video['processingDetails']['processingStatus']='processing'
        with self.assertRaisesRegex(ValueError,'processing'):
            m.assert_ready_to_arm(self.video,self.post,png('red'),png('red'),self.when)

    def test_public_or_unlisted_video_cannot_pass_private_preflight(self):
        for visibility in ('public','unlisted'):
            self.video['status']['privacyStatus']=visibility
            with self.assertRaisesRegex(ValueError,'private'):
                m.assert_ready_to_arm(self.video,self.post,png('red'),png('red'),self.when)

    def test_wrong_channel_or_changed_copy_blocks_release(self):
        for key,value in [('title','Other'),('channelId','Other'),('description','Other')]:
            v={**self.video,'snippet':{**self.video['snippet'],key:value}}
            with self.assertRaisesRegex(ValueError,'differs'):
                m.assert_ready_to_arm(v,self.post,png('red'),png('red'),self.when)

    def test_past_or_imminent_date_never_falls_back_to_publish_now(self):
        for delta in (timedelta(days=-1),timedelta(minutes=1)):
            with self.assertRaisesRegex(ValueError,'too close'):
                m.assert_ready_to_arm(self.video,self.post,png('red'),png('red'),(datetime.now(timezone.utc)+delta).isoformat())

    def test_scheduling_preserves_status_and_stays_private(self):
        current={'privacyStatus':'private','license':'creativeCommon','embeddable':True,
                 'publicStatsViewable':True,'selfDeclaredMadeForKids':False,
                 'containsSyntheticMedia':True,'uploadStatus':'processed'}
        status=m.public_status(current,self.when)
        for key in ('license','embeddable','publicStatsViewable','selfDeclaredMadeForKids','containsSyntheticMedia'):
            self.assertEqual(status[key],current[key])
        self.assertEqual(status['privacyStatus'],'private');self.assertEqual(status['publishAt'],self.when)
        self.assertNotIn('uploadStatus',status)

    def test_standing_rule_exception_required_before_any_write(self):
        with patch.object(m,'enabled',return_value=False),self.assertRaisesRegex(ValueError,'not approved'):
            m.require_approval('/project')

    def test_same_instant_with_different_formats_matches(self):
        self.assertTrue(m.same_time('2027-01-01T15:00:00.000Z','2027-01-01T09:00:00-06:00'))


if __name__=='__main__':unittest.main()
