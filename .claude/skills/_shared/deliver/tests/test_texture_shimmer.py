#!/usr/bin/env python3
"""ai:texture_shimmer on synthetic film: steady texture, glittering texture, stills and incomplete plans."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, SKILLS)
from _shared.deliver import common as C, formats as FMT, gate  # noqa: E402
from _shared.framecheck import sparkle, texture as T  # noqa: E402

W, H, N, FPS = 270, 480, 24, 24
KEY = "ai:texture_shimmer"
RECT = [80, 120, 100, 120]


def picture(kind, n):
    """A drifting textured head. `glitter` redraws a little of its finest detail every frame, as the upscaler did."""
    rng = np.random.default_rng(7)
    base = cv2.GaussianBlur(rng.normal(128, 60, (H + 80, W + 80)).astype('f'), (0, 0), 2.2) * 1.6 - 76
    shift = 0 if kind == 'still' else n
    out = base[shift:shift + H, 20:20 + W].copy()
    if kind == 'glitter':
        x, y, w, h = RECT
        out[y:y + h, x:x + w] += np.random.default_rng(100 + n).normal(0, 16, (h, w))
    grain = 0 if kind == 'still' else np.random.default_rng(900 + n).normal(0, 1.5, (H, W))
    return np.repeat(np.clip(out + grain, 0, 255).astype(np.uint8)[..., None], 3, 2)


def film(path, kinds, repeat=1, rate=FPS):
    frames = [picture(k, n) for k in kinds for n in range(N) for _ in range(repeat)]
    subprocess.run([C.FF, '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                    '-r', str(rate), '-i', '-', '-t', '5', '-c:v', 'libx264', '-crf', '8', '-pix_fmt', 'yuv420p', path],
                   input=b''.join(f.tobytes() for f in frames), check=True)
    return path


class Shimmer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        # Four-second fixtures: do not stand in the render queue behind real edits.
        env = patch.dict(os.environ, GATE_OFF='1')
        env.start()
        cls.addClassCleanup(env.stop)
        cls.d = cls.tmp.name
        # seconds 0-1 camera, 1-2 steady AI, 2-3 glittering AI, 3-4 a photograph held still
        cls.video = film(os.path.join(cls.d, 'final.mp4'), ['camera', 'steady', 'glitter', 'still'])
        cls.sha = C.sha256(cls.video)

    def row(self, work=None, **plan):
        plan['_sha256'] = self.sha
        kind, fn = gate.ROWS[KEY]
        self.assertEqual(kind, 'work')
        return fn(KEY, None, FMT.FORMATS['ad9x16']['rows'][KEY], plan, self.video, work or self.d)

    def ai(self, *beat, **kw):
        return dict(name='plate', beat=list(beat), rect=RECT, **kw)

    ref = dict(beat=[0, 1], rect=RECT)

    def test_same_number_as_sparkle(self):
        f = T.Film(C.FF, self.video)
        frames = [cv2.cvtColor(cv2.resize(x, (1080, 1920), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY)
                  for x in f.read(48, 10)]
        box = [RECT[1] * 4, (RECT[1] + RECT[3]) * 4, RECT[0] * 4, (RECT[0] + RECT[2]) * 4]
        want = sparkle.flicker(frames, box)[0]
        got = T.measure(f, [2, 2 + 10 / FPS], RECT)
        self.assertEqual((got['pairs'], got['held']), (9, 0))
        self.assertAlmostEqual(got['median'] / want, 1, delta=.01)
        y0, y1, x0, x1 = box
        seen = np.percentile(T.residual(frames[0], frames[1])[y0:y1, x0:x1], 99)
        self.assertAlmostEqual(float(seen), sparkle.flicker(frames[:2], box)[0], places=3)

    def test_verdicts(self):
        r = self.row(ai_people=[self.ai(1, 2)], camera_ref=self.ref)
        self.assertIs(r.ok, True, r.detail)
        r = self.row(ai_people=[self.ai(1, 2), self.ai(2, 3)], camera_ref=self.ref)
        self.assertIs(r.ok, False, r.detail)
        self.assertIn('at 2.00s', r.detail)
        self.assertNotIn('at 1.00s', r.detail)
        self.assertEqual([s['beat'] for s in r.value['segments']], [[1, 2], [2, 3]])
        json.dumps(r.value)          # goes into the stamp

    def test_imagery_of_dan_is_included_once(self):
        r = self.row(ai_inserts=[self.ai(2, 3)], camera_ref=self.ref)
        self.assertIs(r.ok, False)
        r = self.row(ai_people=[self.ai(1, 2)], ai_inserts=[dict(name='same', beat=[1.0, 2.0])], camera_ref=self.ref)
        self.assertEqual(len(r.value['measured']), 1)
        self.assertIs(r.ok, True, r.detail)

    def test_repeated_frames_do_not_hide_glitter(self):
        video = film(os.path.join(self.d, 'sixty.mp4'), ['glitter'], repeat=3, rate=72)
        got = T.measure(T.Film(C.FF, video), None, RECT)
        self.assertGreater(got['held'], got['pairs'])
        steady = T.measure(T.Film(C.FF, self.video), [0, 1], RECT)
        self.assertGreater(got['median'] / steady['median'], 1.35)

    def test_real_person_cannot_stand_in_for_the_generated_one(self):
        wide = os.path.join(self.d, 'two.mp4')
        frames = [np.hstack([picture('steady', n), picture('glitter', n)]) for n in range(N)]
        subprocess.run([C.FF, '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s',
                        f'{W * 2}x{H}', '-r', str(FPS), '-i', '-', '-t', '5', '-crf', '8', '-pix_fmt', 'yuv420p', wide],
                       input=b''.join(f.tobytes() for f in frames), check=True)
        big, small = (70, 130, 110, 110), (W + 95, 150, 70, 60)
        with patch.object(T, 'faces', lambda frame: [big, small]):
            one, worst = (T.measure(T.Film(C.FF, wide), None, None, everyone=e) for e in (False, True))
        self.assertEqual(worst['people'], 2)
        self.assertGreaterEqual(worst['rect'][0], W)
        self.assertGreater(worst['median'], one['median'] * 1.35)

    def test_two_people_in_one_beat(self):
        calm = dict(name='left', beat=[2, 3], rect=[180, 20, 80, 80])
        r = self.row(ai_people=[calm], ai_inserts=[self.ai(2, 3)], camera_ref=self.ref)
        self.assertEqual(len(r.value['measured']), 2)
        self.assertIs(r.ok, False, r.detail)

    def test_one_bad_second_in_a_steady_beat(self):
        video = film(os.path.join(self.d, 'burst.mp4'), ['steady', 'steady', 'steady', 'glitter'])
        whole, ref = (T.measure(T.Film(C.FF, video), b, RECT) for b in (None, [0, 1]))
        cfg = FMT.FORMATS['ad9x16']['rows'][KEY]
        self.assertLess(whole['median'] / ref['median'], cfg['max_ratio'])
        self.assertGreater(whole['peak'] / ref['median'], cfg['max_ratio'])
        with patch.object(T, 'measure', side_effect=[dict(whole, peak=ref['median'] * 2.1), ref]):
            r = self.row(ai_people=[self.ai(1, 2)], camera_ref=self.ref)
        self.assertIs(r.ok, False, r.detail)
        self.assertIn('for a second', r.detail)

    def test_variable_rate_stays_inside_the_beat(self):
        # 24 glittering frames at 12 a second, then 24 camera frames at 48
        video = os.path.join(self.d, 'vfr.mp4')
        frames = [picture(k, n) for k in ('glitter', 'camera') for n in range(N)]
        subprocess.run([C.FF, '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                        '-r', '48', '-i', '-', '-vf', "setpts='if(lt(N,24),N/12,2+(N-24)/48)/TB'", '-fps_mode', 'vfr',
                        '-t', '5', '-crf', '8', '-pix_fmt', 'yuv420p', video],
                       input=b''.join(f.tobytes() for f in frames), check=True)
        f = T.Film(C.FF, video)
        self.assertFalse(f.steady)
        first, count = f.span([1.6, 2.0])          # the last tenths of the glittering shot, which ends at 2.0 s
        got = list(f.read(first, count))
        self.assertGreater(len(got), 3)
        for g in got:
            error = [np.abs(g.astype(int) - picture(k, n)).mean() for k in ('glitter', 'camera') for n in range(N)]
            self.assertLess(int(np.argmin(error)), N)

    def test_photograph_needs_no_camera(self):
        r = self.row(ai_inserts=[self.ai(3, 4)])
        self.assertIs(r.ok, True, r.detail)
        self.assertTrue(r.value['measured'][0]['still'])

    def test_missing_input_is_never_a_pass(self):
        other = os.path.join(self.d, 'gone.mp4')
        for plan, word in [
            (dict(ai_people=[self.ai(1, 2)]), 'no camera footage'),
            (dict(ai_people=[self.ai(1, 2)], camera_ref=dict(beat=[1.5, 2.5], rect=RECT)), 'overlaps an AI beat'),
            (dict(ai_people=[self.ai(1, 2)], camera_ref=dict(video=self.video, rect=RECT)), 'names no beat'),
            (dict(ai_people=[self.ai(1, 2)], camera_ref=dict(video=other)), 'not on disk'),
            (dict(ai_people=[self.ai(1, 2)], camera_ref=dict(beat=[3, 4], rect=RECT)), 'moving frame pair'),
            (dict(ai_people=[dict(name='back of head', beat=[1, 2])], camera_ref=self.ref), 'no face found'),
            (dict(label_tracks=[dict(kind='ai', beat=[1, 2])]), '`label_tracks`'),
        ]:
            with self.subTest(word):
                r = self.row(**plan)
                self.assertIsNone(r.ok, r.detail)
                self.assertIn(word, r.detail)
        r = self.row(ai_people=[self.ai(2, 3), dict(beat=[1, 2])], camera_ref=self.ref)
        self.assertIs(r.ok, False)                 # a confirmed failure is not softened by a blind one
        self.assertIn('NOT MEASURED', r.detail)

    def test_generated_clips_must_be_sorted(self):
        with tempfile.TemporaryDirectory() as work:
            with open(os.path.join(work, 'placeholders.json'), 'w') as f:
                json.dump(dict(items=[dict(id='AI-1', type='ai_motion')]), f)
            self.assertIsNone(self.row(work).ok)
            self.assertIsNone(self.row(work, ai_inserts=[]).ok)         # an old plan's empty list says nothing here
            self.assertIs(self.row(work, ai_people=[]).ok, True)

    def test_generated_footage_is_refused_as_the_camera(self):
        real = T.measure
        loud = lambda f, b, *a, **k: dict(real(f, b, *a, **k), **({} if k else dict(median=16.0)))  # noqa: E731
        with patch.object(T, 'measure', loud):
            r = self.row(ai_people=[self.ai(2, 3)], camera_ref=self.ref)
        self.assertIsNone(r.ok, r.detail)
        self.assertIn('camera_ref itself flickers', r.detail)

    def test_a_marked_person_cannot_be_declared_away(self):
        plan = os.path.join(self.d, 'away.json')
        for people, ok in (([self.ai(2, 3)], False), ([], True)):
            with open(plan, 'w') as f:
                json.dump(dict(declare={KEY: 'no AI footage'}, ai_people=people, camera_ref=self.ref), f)
            rows = gate.run(self.video, 'ad9x16', plan, [KEY])[2]
            self.assertIs(rows[0].ok, ok, rows[0].detail)

    def test_plans_without_ai_are_unchanged(self):
        for plan in ({}, dict(ai_inserts=[], real_photos=[])):
            r = self.row(**plan)
            self.assertIs(r.ok, True)
            self.assertTrue(r.na_reason)
            self.assertEqual(r.value['segments'], [])
        self.assertEqual(FMT.audit(), {})
        for name, f in FMT.FORMATS.items():
            self.assertEqual(f['rows'][KEY]['max_ratio'], 1.35, name)

    def test_plan_paths_resolve_beside_the_plan(self):
        plan = os.path.join(self.d, 'plan.json')
        with open(plan, 'w') as f:
            json.dump(dict(camera_ref='cam/a.mp4', ai_people=[dict(beat=[1, 2], camera_ref=dict(video='b.mp4'))]), f)
        got = gate.load_plan(plan, self.video)
        self.assertEqual(got['camera_ref']['video'], os.path.join(self.d, 'cam/a.mp4'))
        self.assertEqual(got['ai_people'][0]['camera_ref']['video'], os.path.join(self.d, 'b.mp4'))


if __name__ == '__main__':
    unittest.main()
