"""The voice chain never clips before its final write. Synthetic sound, offline, nothing played.

  python3 -B -m unittest discover -s .claude/skills/_shared/audio
"""
import contextlib, io, json, os, subprocess, sys, tempfile, unittest
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C
import voice_chain as V

EQ = "highpass=f=70,equalizer=f=1755:t=q:w=1.3:g=+4.00,equalizer=f=2775:t=q:w=1.3:g=+5.00,treble=g=+3.00:f=6500:width_type=q:width=0.6"
FULL = 32767 / 32768


def syllables(seconds=12):
    """Voiced bursts with harmonics into the presence bands, peaking just under full scale."""
    t = np.arange(seconds * C.SR) / C.SR; rng = np.random.default_rng(52)
    tone = sum(np.sin(2 * np.pi * 130 * k * t + rng.uniform(0, 6.28)) / k ** .7 for k in range(1, 40))
    beat = (t * 2.5) % 1
    x = tone * np.where(beat < .6, np.sin(np.pi * beat / .6) ** .5, 0) + rng.standard_normal(len(t)) * .002
    return .97 * x / np.abs(x).max()


class VoiceChain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(); cls.addClassCleanup(cls.tmp.cleanup)
        x = syllables()
        cls.loud, cls.quiet = (os.path.join(cls.tmp.name, n) for n in ("loud.wav", "quiet.wav"))
        V.write_wav(cls.loud, x); V.write_wav(cls.quiet, x / 4)

    def test_eq_has_headroom(self):
        old = C.pcm(self.loud, af=EQ)
        self.assertGreater((np.abs(old) >= FULL).sum(), 100, "the input no longer reproduces the clipping")
        new = C.pcm(self.loud, af=f"{V.FLOAT},{EQ}")
        self.assertGreater(np.abs(new).max(), 1.05)
        self.assertLess(np.abs(new - 4 * C.pcm(self.quiet, af=f"{V.FLOAT},{EQ}")).max(), .001)

    def test_a_hot_take_ends_up_like_the_same_take_recorded_lower(self):
        done = []
        for src in (self.loud, self.quiet):
            out = src[:-4] + "_out.wav"
            p = subprocess.run([sys.executable, "-B", os.path.join(HERE, "voice_chain.py"), "--in", src, "--out", out, "--eq", EQ,
                                "--no-expander-because", "level test: the expander depends on level by design",
                                "--work", os.path.join(self.tmp.name, "work")], capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            with open(out + ".voice_chain.json") as f: log = json.load(f)
            self.assertTrue(log["voice"].startswith(V.FLOAT + ","))
            self.assertEqual(log["eq"], EQ)
            self.assertAlmostEqual(log["lufs"], -14, delta=.3)
            self.assertLessEqual(log["tp_pcm"], -2.3)
            done.append(C.pcm(out, ac=2))
        self.assertLess(np.abs(done[0] - done[1]).max(), .003)

    def test_the_fit_measures_the_same_floating_point_chain(self):
        ref = dict(bands=[0.0] * 10); seen = []; real = C.pcm
        def pcm(path, af="anull", **kw):
            seen.append(af); return real(path, af=af, **kw)
        C.pcm = pcm
        try:
            with contextlib.redirect_stdout(io.StringIO()): V.fit_eq(self.loud, ref, self.tmp.name, iters=1)
        finally: C.pcm = real
        fitted = [af for af in seen if "highpass" in af]
        self.assertTrue(fitted and all(af.startswith(V.FLOAT + ",") for af in fitted))


if __name__ == "__main__": unittest.main()
