import importlib.util
import io
from pathlib import Path
import unittest
from PIL import Image

spec = importlib.util.spec_from_file_location('cover_release', Path(__file__).with_name('cover-release.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def png(color, size=(108, 192)):
    out = io.BytesIO()
    Image.new('RGB', size, color).save(out, format='PNG')
    return out.getvalue()


class CoverReleaseTests(unittest.TestCase):
    def video(self, **changes):
        v = {'snippet': {'channelId': m.CHANNEL, 'title': 'Approved title',
                         'description': 'https://absbyai.com/?utm_medium=short&utm_content=test-slug'},
             'processingDetails': {'processingStatus': 'succeeded'},
             'status': {'privacyStatus': 'public'}}
        v.update(changes)
        return v

    def test_only_exact_title_slug_and_owner_match(self):
        c = {'title': 'Approved title', 'slug': 'test-slug'}
        self.assertTrue(m.matches(c, self.video()))
        for key, value in [('title', 'Similar title'), ('channelId', 'other'),
                           ('description', 'utm_content=test-slug-extra')]:
            v = self.video();v['snippet'][key] = value
            self.assertFalse(m.matches(c, v))

    def test_verified_short_without_tracking_link(self):
        c = dict(title='Approved title', slug='example', content_type='organic',
                 approved_by='Dan', verified_short_schedules={'youtube': '123'},
                 main='2027-02-18T15:00:00.000Z', youtube_description='Exact text')
        v = self.video()
        v['snippet'].update(description='Exact text', publishedAt='2027-02-18T15:01:00Z')
        self.assertTrue(m.matches(c, v))
        self.assertFalse(m.matches(dict(c, verified_short_schedules={}), v))
        for k, value in [('description', 'Changed'), ('title', 'Changed'),
                         ('channelId', 'other'), ('publishedAt', '2027-02-19T15:00:00Z'),
                         ('publishedAt', 'invalid')]:
            self.assertFalse(m.matches(c, self.video(snippet=dict(v['snippet'], **{k: value}))))

    def test_never_write_before_processing_or_to_unlisted_ads(self):
        self.assertTrue(m.eligible(self.video()))
        self.assertFalse(m.eligible(self.video(processingDetails={'processingStatus': 'processing'})))
        self.assertFalse(m.eligible(self.video(processingDetails={})))
        self.assertFalse(m.eligible(self.video(status={'privacyStatus': 'unlisted'})))
        self.assertTrue(m.eligible(self.video(status={'privacyStatus': 'private', 'publishAt': '2027-01-01T15:00:00Z'})))

    def test_landscape_api_thumbnail_cannot_verify_a_shorts_cover(self):
        self.assertEqual(m.pixel_error(png('red'), png('red', (192, 108))), float('inf'))

    def test_same_portrait_artwork_passes_different_pixels_fail(self):
        self.assertLess(m.pixel_error(png('red'), png('red')), 8)
        self.assertGreater(m.pixel_error(png('red'), png('blue')), 8)


if __name__ == '__main__':
    unittest.main()
