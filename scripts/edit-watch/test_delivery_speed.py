import unittest
from delivery_speed import report,timing

class Metrics(unittest.TestCase):
    def test_matched(self):
        a=dict(job='a',started=10,review=200,posted=210,link='url')
        details=dict(job='a',posted=210,checked=True,visible_seconds=60,revision_size='small',
                     intervals=[['compute',10,110],['review',110,210],['generation',10,70],['human',10,30]])
        def run(d):
            return report({'1':a,'2':a,'3':dict(a,posted=0)},dict(a=dict(group='Short-form ads')),220,d)['ads']
        x=run({})
        self.assertEqual((x['posted'],x['checked'],x['decisions'],x['minutes_per_visible_minute']),(1,0,0,{}))
        y=run({'1':details})
        self.assertEqual(y['minutes_per_visible_minute']['small']['compute']['median'],.67)
        self.assertEqual(sum(timing(10,210,details['intervals']).values()),200)
        self.assertRaises(ValueError,run,{'1':dict(details,job='stale')})
