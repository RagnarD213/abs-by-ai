"""Exact reading windows sized from the film itself. Small synthetic films, no reviewer is started."""
import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path[:0] = [str(Path(__file__).resolve().parents[2])]
import read_windows as w
import xreview as x
from _shared.deliver.common import FF, FP

FLAGS = ('XREVIEW_NATIVE_WINDOWS', 'XREVIEW_SMALL_WINDOWS', 'XREVIEW_NATIVE_DETAILS')
real = sp.run


class Windows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        # Tiny fixtures: do not stand in the render queue behind real edits, and ignore a caller's own flags.
        env = patch.dict(os.environ, GATE_OFF='1')
        env.start()
        cls.addClassCleanup(env.stop)
        for flag in FLAGS:
            os.environ.pop(flag, None)
        cls.root = Path(tmp.name)
        cls.film = cls.make('ad.mp4', 40, 2)

    @classmethod
    def make(cls, name, seconds, keyframe, rate='1600k', maps=('0:v', '1:a')):
        out = cls.root/name
        cmd = [str(FF), '-nostdin', '-v', 'error', '-f', 'lavfi', '-i', f'testsrc2=s=320x240:r=30000/1001:d={seconds},noise=alls=60:allf=t',
               '-f', 'lavfi', '-i', f'sine=f=300:r=48000:d={seconds}']
        for m in maps:
            cmd += ['-map', m]
        sp.run(cmd + ['-c:v', 'libx264', '-preset', 'ultrafast', '-b:v', rate, '-maxrate', rate, '-bufsize', rate, '-pix_fmt', 'yuv420p',
                      '-force_key_frames', f'expr:gte(t,n_forced*{keyframe})', '-g', '9999', '-c:a', 'aac', str(out)], check=True)
        return out

    def add(self, film, limit, **env):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        clip = self.folder/'clip.mp4'
        shutil.copyfile(film, clip)
        self.said = io.StringIO()
        with patch.object(w, 'READ_LIMIT', limit), patch.dict(os.environ, env), contextlib.redirect_stdout(self.said):
            return w.add(clip, FF, FP)

    def parts(self):
        return sorted(self.folder.glob('view-*'))

    def exact(self, items, film, limit):
        """Every picture and sound packet once, in order, in parts the readers can open."""
        def packets(p, kind):
            data = sp.check_output([str(FP), '-v', 'error', '-select_streams', kind, '-show_data_hash', 'sha256',
                                    '-show_entries', 'packet=data_hash', '-of', 'json', str(p)])
            return [q['data_hash'] for q in json.loads(data)['packets']]
        self.assertEqual(json.loads((self.folder/'windows.json').read_text()), items)
        self.assertEqual({i['part'] for i in items}, {p.name for p in self.parts()})
        for i in items:
            self.assertLess((self.folder/i['part']).stat().st_size, limit)
        for kind in ('v:0', 'a:0'):
            self.assertEqual([h for i in items for h in packets(self.folder/i['part'], kind)], packets(film, kind))

    def test_real_limit(self):
        self.assertEqual(w.READ_LIMIT, 19500000)

    def test_readable_film_is_left_alone(self):
        self.assertIsNone(self.add(self.film, self.film.stat().st_size + 1))
        self.assertFalse(self.parts())
        self.assertFalse((self.folder/'windows.json').exists())

    def test_large_film_gets_windows_by_itself(self):
        limit = 5000000
        items = self.add(self.film, limit)
        self.assertEqual([round(i['picture']['start']) for i in items], [0, 16, 32])
        self.exact(items, self.film, limit)

    def test_parts_shorten_until_every_one_fits(self):
        limit = 1300000                     # a 16 second part of this film is over 3 MB
        self.assertGreater(self.film.stat().st_size, 5 * limit)
        self.exact(self.add(self.film, limit), self.film, limit)
        self.assertGreater(len(self.parts()), 5)

    def test_uneven_film_is_sized_by_its_heaviest_stretch(self):
        calm, busy, both = self.make('calm.mp4', 20, 2, '200k'), self.make('busy.mp4', 20, 2, '3000k'), self.root/'both.mp4'
        listing = self.root/'both.txt'
        listing.write_text(f"file '{calm}'\nfile '{busy}'\n")
        sp.run([str(FF), '-nostdin', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(listing), '-c', 'copy', str(both)], check=True)
        limit = 2500000
        self.exact(self.add(both, limit), both, limit)

    def test_either_flag_turns_windows_on_and_sets_the_longest_part(self):
        for env, starts in [(dict(XREVIEW_SMALL_WINDOWS='1'), [0, 16, 32]),
                            (dict(XREVIEW_NATIVE_WINDOWS='1', XREVIEW_SMALL_WINDOWS='1'), [0, 16, 32]),
                            (dict(XREVIEW_NATIVE_WINDOWS='1'), [0, 36])]:
            with self.subTest(env):
                items = self.add(self.film, w.READ_LIMIT, **env)
                self.assertEqual([round(i['picture']['start']) for i in items], starts)
                self.exact(items, self.film, w.READ_LIMIT)

    def test_sound_written_before_picture(self):
        film = self.make('sound-first.mp4', 12, 2, maps=('1:a', '0:v'))
        self.exact(self.add(film, 1300000), film, 1300000)

    def test_more_than_a_hundred_parts_stay_in_order(self):
        film = self.make('long.mp4', 104, 1, '1200k')
        items = self.add(film, 230000)
        self.assertGreater(len(items), 100)
        self.exact(items, film, 230000)

    def test_no_keyframe_to_cut_at(self):
        film = self.make('one-keyframe.mp4', 12, 60)
        self.assertIsNone(self.add(film, 1300000))
        self.assertIn('keyframe', self.said.getvalue())
        self.assertFalse(self.parts())
        with self.assertRaisesRegex(ValueError, 'keyframe'):
            self.add(film, 1300000, XREVIEW_SMALL_WINDOWS='1')

    def test_changed_packets_are_never_supplied(self):
        def reencode(cmd, **kw):
            cmd = list(cmd)
            if 'segment' in cmd:
                cmd[cmd.index('copy')+1:cmd.index('copy')+1] = ['-c:v', 'libx264', '-crf', '45']
            return real(cmd, **kw)
        with patch.object(w.sp, 'run', reencode):
            self.assertIsNone(self.add(self.film, 5000000))
            self.assertFalse(self.parts())
            self.assertFalse((self.folder/'windows.json').exists())
            with self.assertRaisesRegex(ValueError, 'Inexact encoded packet'):
                self.add(self.film, 5000000, XREVIEW_SMALL_WINDOWS='1')

    def test_review_packet_includes_them(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = Path(tmp.name)
        for name in ('plan', 'checks'):
            (folder/(name + '-in.md')).write_text(name)
        packet = folder/'packet'
        packet.mkdir()
        with patch.object(w, 'READ_LIMIT', 5000000), contextlib.redirect_stdout(io.StringIO()):
            clip, _ = x.prepare(self.film, packet, folder/'plan-in.md', folder/'checks-in.md', x.sha(self.film), set())
        self.assertEqual(x.sha(packet/clip), x.sha(self.film))
        self.assertEqual(len(x.read(packet/'windows.json')), 3)


if __name__ == '__main__':
    unittest.main()
