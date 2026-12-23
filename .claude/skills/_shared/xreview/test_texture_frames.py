"""Consecutive-frame sheets in the blind packet. No reviewer is started."""
import contextlib
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path[:0] = [str(Path(__file__).resolve().parents[2]), str(Path(__file__).resolve().parents[1]/'deliver/tests')]
import cv2
import numpy as np
import test_texture_shimmer as film
import texture_frames as t
import xreview as x
from _shared.deliver.common import FF


class Segments(unittest.TestCase):
    def test_only_times_and_rectangles_survive(self):
        plan = dict(ai_people=[dict(name='EDITOR: known bad', beat=[1, 2], rect=[4, 6, 80, 90], note='fix')],
                    ai_inserts=[dict(name='x', beat=[3, 99])], changed=[[0, 1]])
        got = t.segments(plan, 'abc', 10)
        self.assertEqual(got, [dict(beat=[0, 1]), dict(beat=[1, 2], rect=[4, 6, 80, 90]), dict(beat=[3, 10])])
        self.assertEqual(t.segments([[1, 2], dict(beat=[1, 2])], 'abc', 10), [dict(beat=[1, 2])])

    def test_gate_stamp(self):
        value = dict(segments=[dict(beat=[1, 2])], measured=[dict(name='private', ratio=2.9)])
        stamp = dict(gate_version='2.7.0', sha256='abc', rows={'ai:texture_shimmer': dict(ok=True, value=value)})
        self.assertEqual(t.segments(stamp, 'abc', 10), [dict(beat=[1, 2])])
        self.assertEqual(t.segments(stamp, 'another export', 10), [])
        self.assertEqual(t.segments(dict(gate_version='2.6.3', sha256='abc', rows={}), 'abc', 10), [])

    def test_bad_input(self):
        for bad in ('text', [[2, 1]], [[11, 12]], [[1, 2, 3]], [dict(beat=[1, 2], rect=[1, 2, 3])]):
            with self.subTest(bad), self.assertRaises(ValueError):
                t.segments(bad, 'abc', 10)


class Sheets(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        # Three-second fixtures: do not stand in the render queue behind real edits.
        env = patch.dict(os.environ, GATE_OFF='1')
        env.start()
        cls.addClassCleanup(env.stop)
        cls.root = Path(tmp.name)
        silent = film.film(str(cls.root/'silent.mp4'), ['camera', 'steady', 'glitter'])
        cls.video = cls.root/'final.mp4'
        sp.run([FF, '-nostdin', '-v', 'error', '-i', silent, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                '-t', '5', '-c:v', 'copy', '-c:a', 'aac', '-shortest', str(cls.video)], check=True)

    def packet(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return Path(tmp.name)

    def test_exact_neighbouring_frames_and_visible_glitter(self):
        folder = self.packet()
        clip = Path(x.clone(self.video, folder/'clip.mp4'))
        steady, bad = (dict(beat=[a, a + 1], rect=film.RECT) for a in (1, 2))
        r = t.emit(clip, FF, [steady, bad])
        self.assertEqual(r['declared'], 2)
        self.assertEqual(r['not_shown'], [])
        sheets = {int(s['start']): s for s in r['sheets']}
        self.assertEqual(set(sheets), {1, 2})
        self.assertEqual(r['sheets'][0]['start'] // 1, 2)                    # least steady first
        s = sheets[2]
        cx, cy, w, h = s['crop']
        page = cv2.imread(str(folder/s['frames']))
        self.assertEqual(page.shape, (h * 2, w * 3, 3))
        cap = cv2.VideoCapture(str(clip))
        frames = [cap.read()[1] for _ in range(72)]
        for i in range(6):
            want = frames[s['first_frame'] + i][cy:cy + h, cx:cx + w].astype(int)
            got = page[i // 3 * h:(i // 3 + 1) * h, i % 3 * w:(i % 3 + 1) * w].astype(int)
            self.assertLess(np.abs(got - want).mean(), 1.5, i)               # this frame, unscaled
            other = frames[s['first_frame'] + i - 1][cy:cy + h, cx:cx + w].astype(int)
            # The frame before it must be clearly further away, or this would pass one frame off.
            self.assertGreater(np.abs(got - other).mean(), 3 * max(np.abs(got - want).mean(), 1), i)
        glow = {k: cv2.imread(str(folder/v['change'])).mean() for k, v in sheets.items()}
        self.assertGreater(glow[2], glow[1] * 1.5)

    def test_every_declared_segment_is_measured_and_the_worst_shown(self):
        folder = self.packet()
        clip = Path(x.clone(self.video, folder/'clip.mp4'))
        many = [dict(beat=[a / 24, a / 24 + .3], rect=film.RECT) for a in range(0, 60, 3)]
        with patch.dict(sys.modules):
            r = t.build(clip, FF, many)
        self.assertEqual(r['declared'], 20)
        self.assertEqual(len(r['sheets']), t.DECLARED)
        self.assertEqual(len(r['not_shown']), 4)
        self.assertTrue(all(b[0] < 2 for b in r['not_shown']), r['not_shown'])

    def test_repeated_frames_do_not_hide_glitter(self):
        folder = self.packet()
        clip = folder/'clip.mp4'
        film.film(str(clip), ['glitter'], repeat=3, rate=72)
        calm = folder/'calm'
        calm.mkdir()
        x.clone(self.video, calm/'clip.mp4')
        bad = t.emit(clip, FF, [dict(beat=[0, 1], rect=film.RECT)])['sheets'][0]
        good = t.emit(calm/'clip.mp4', FF, [dict(beat=[0, 1], rect=film.RECT)])['sheets'][0]
        self.assertGreater(bad['flicker'], good['flicker'] * 1.5)

    def test_least_steady_person_is_the_one_shown(self):
        folder = self.packet()
        clip = Path(x.clone(self.video, folder/'clip.mp4'))
        calm, bad = (190, 320, 60, 60), (100, 170, 60, 60)
        sys.path.insert(0, str(t.HERE.parent/'framecheck'))
        self.addCleanup(sys.path.remove, str(t.HERE.parent/'framecheck'))
        import texture
        with patch.object(texture, 'faces', lambda frame: [calm, bad]):
            r = t.build(clip, FF, [dict(beat=[2, 3])])
            only = t.build(clip, FF, [dict(beat=[2, 3], rect=list(texture.head([calm], film.W, film.H)))])
        self.assertGreater(r['sheets'][0]['flicker'], only['sheets'][0]['flicker'])

    def prepared(self, frames, **kw):
        folder = self.packet()
        for name in ('plan', 'checks'):
            (folder/(name + '-in.md')).write_text(name)
        packet = folder/'packet'
        packet.mkdir()
        x.prepare(self.video, packet, folder/'plan-in.md', folder/'checks-in.md', x.sha(self.video), frames, **kw)
        return packet

    def test_packet_takes_segments_from_the_gate_stamp_and_the_option(self):
        stamp = Path(str(self.video) + '.deliver_gate.json')
        self.addCleanup(lambda: stamp.unlink() if stamp.exists() else None)
        x.save(stamp, dict(gate_version='2.7.0', sha256=x.sha(self.video), rows={'ai:texture_shimmer': dict(
            value=dict(segments=[dict(beat=[2, 3], rect=film.RECT)]))}))
        option = self.root/'changed.json'
        option.write_text(json.dumps([dict(beat=[1, 2], rect=film.RECT)]))
        packet = self.prepared({'opus'}, segments=str(option))
        self.assertEqual(x.read(packet/'texture.json')['declared'], 2)
        self.assertTrue(list(packet.glob('sheet-*.jpg')))
        # Viewers get them too, though they get no contact sheets. Nothing declared still works.
        stamp.unlink()
        packet = self.prepared(set())
        self.assertEqual(x.read(packet/'texture.json')['declared'], 0)
        self.assertFalse(list(packet.glob('sheet-*.jpg')))

    def test_every_reviewer_is_told(self):
        packet = self.prepared({'opus'}, segments=str(self.listed()))
        for name in ('astra', 'neon', 'opus'):
            with self.subTest(name):
                seen = []
                def stop(model, folder, prompt, env):
                    seen.append((prompt, sorted(p.name for p in folder.glob('texture*'))))
                    raise ValueError('stop before launch')
                with (patch.object(x, 'command', stop), patch.object(x.policy_rules, 'guard', return_value='claude-max'),
                      patch.object(x, 'available_google_slot', contextlib.nullcontext),
                      patch.object(x.astra_pause, 'paused', return_value=False)):
                    r = x.review(name, packet, 'clip.mp4', 3.0, x.sha(self.video), 5)
                self.assertEqual(r['error'], 'stop before launch')
                prompt, files = seen[0]
                self.assertIn('shimmers, sparkles', prompt)
                self.assertIn('all 1 pairs of texture-NN-frames.png', prompt)
                self.assertNotIn('Ignore the still sheets', prompt)
                self.assertEqual(files, ['texture-01-change.png', 'texture-01-frames.png', 'texture.json'])

    def listed(self):
        path = self.root/'one.json'
        path.write_text(json.dumps([dict(beat=[2, 3], rect=film.RECT)]))
        return path

    def test_missing_libraries_stop_the_review(self):
        with patch.object(t.sp, 'run', return_value=sp.CompletedProcess([], 1)), \
                self.assertRaisesRegex(ValueError, 'unavailable'):
            t.emit(self.video, FF, [])



class Retained(unittest.TestCase):
    def test_new_segments_reopen_a_finished_review(self):
        import test_conservation as base
        case = base.Review('test_retry')
        case.setUp()
        self.addCleanup(case.doCleanups)
        job = case.base/'RA-1'
        job.mkdir()
        files = {n: job/n for n in ('a.mp4', 'R1-BRIEF.md', 'check.md')}
        for f in files.values():
            f.write_text(f.name)
        a = base.SimpleNamespace(job=str(job), round=1, video=files['a.mp4'], editor='astra', tier=None, kind='ad',
                                 brief=files['R1-BRIEF.md'], checks=files['check.md'], title='Sample', only=None,
                                 sha256=None, timeout=50, frozen=None)       # an existing caller: no segments at all
        calls = []

        def reviewer(name, *args):
            calls.append(name)
            return dict(base.report(name=name), model=x.MODELS[name], seconds=3, usage={}, sha256=x.sha(a.video))

        def prepare(video, packet, brief, checks, digest, frames, segments=None):
            for f, name in [(brief, 'plan.md'), (checks, 'checks.md'), (x.HERE/'schema.json', 'schema.json'),
                            (x.SKILLS/'_shared/VIDEO-RULES.md', 'VIDEO-RULES.md')]:
                x.shutil.copyfile(f, packet/name)
            (packet/'texture.json').write_text(Path(segments).read_text() if segments else '[]')
            return 'clip.mp4', 10

        with (patch.object(x, 'prepare', prepare), patch.object(x, 'review', reviewer),
              patch.object(x, 'loan', return_value=contextlib.nullcontext()),
              patch.object(base.c, 'now', return_value=base.c.EARLY)):
            x.run(a)
            first = len(calls)
            self.assertGreater(first, 0)
            x.run(a)
            self.assertEqual(len(calls), first)                              # nothing new asked, nothing spent
            a.segments = str(job/'segments.json')
            for ranges in ('[[2, 3]]', '[[4, 5]]'):
                Path(a.segments).write_text(ranges)
                before = len(calls)
                x.run(a)
                self.assertEqual(sorted(calls[before:]), sorted(calls[:first]), ranges)
                x.run(a)
                self.assertEqual(len(calls), before + first, ranges)         # the same ranges are not reviewed twice
            a.segments = None
            x.run(a)
            self.assertEqual(len(calls), first * 3)


if __name__ == '__main__':
    unittest.main()
