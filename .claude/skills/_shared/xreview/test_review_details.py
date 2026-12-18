"""Validate optional local crop windows without starting a reviewer."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import review_details as detail


class Details(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.movie = Path(root.name) / 'input.mp4'
        self.movie.write_bytes(b'test')
        self.info = dict(width=1920, height=1080, nb_frames='1000', r_frame_rate='30000/1001',
                         avg_frame_rate='30000/1001')
        self.request = dict(sha256=detail.sha(self.movie), regions=[[0,24,80,120,320,184]])

    def validate(self, request):
        with patch.object(detail.sp, 'check_output',
                          return_value=json.dumps(dict(streams=[self.info])).encode()):
            return detail.validated(request, self.movie, 'ffprobe')

    def test_same_movie_only(self):
        stream, rate, regions = self.validate(self.request)
        self.assertEqual(rate, detail.Fraction(30000,1001))
        self.assertEqual(regions, self.request['regions'])
        self.movie.write_bytes(b'changed')
        with self.assertRaises(ValueError):
            self.validate(self.request)

    def test_only_numeric_regions_inside_movie(self):
        for request in [
            dict(self.request, comment='message'), dict(self.request, regions=[]),
            dict(self.request, regions=[[0,9,12,0,72,'text']]),
            dict(self.request, regions=[[True,9,0,0,72,72]]),
            dict(self.request, regions=[[0,9,1920,0,128,128]]),
            dict(self.request, regions=[[0,9,0,1080,128,128]]),
            dict(self.request, regions=[[1,1,0,0,120,120]]),
            dict(self.request, regions=[[0,1001,0,0,120,120]]),
            dict(self.request, regions=[[-1,2,0,0,120,120]]),
            dict(self.request, regions=[[0,1000,0,0,512,384]]),
            dict(self.request, regions=[[0,1000,0,0,64,64]] * 3),
        ]:
            with self.subTest(request=request), self.assertRaises(ValueError):
                self.validate(request)

    def test_variable_rate_rejected(self):
        self.info['avg_frame_rate']='25/1'
        with self.assertRaises(ValueError):
            self.validate(self.request)
