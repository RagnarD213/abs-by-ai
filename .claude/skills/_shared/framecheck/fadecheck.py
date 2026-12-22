#!/usr/bin/env python3
"""fadecheck.py TAKE.mp4 [...]: is a time-lapse or slow-change AI clip really changing, or just cross-fading START into END?

clipcheck.py cannot see this: nothing moves in a dissolve, so it passes. For every 0.67 s window it asks how much of the middle
frame is left over once the best plain mix of the window's first and last frames is removed (0 = a pure dissolve).
Also prints how much of the whole START to END change lands in the fastest 0.67 s, and whether the change ever runs backwards.

Calibration, RA-57, 2026-12-22, two versions of a car aging beside a barn, both PASS in clipcheck.py:
  n1X2o  share 0.55, leftover 0.12  -> failed independent review: doubled wheels, see-through weeds
  n1X1o  share 0.36, leftover 0.44  -> passed
Exit 1 when the fastest window holds over half of the change or a big window leaves under 0.18. A warning, not a verdict:
look at the frames it names at full size. Only for locked-camera clips.
"""
import sys, warnings
import cv2, numpy as np
warnings.filterwarnings("ignore")
W = 16
bad = 0
for p in sys.argv[1:]:
    c = cv2.VideoCapture(p); f = []
    while True:
        ok, x = c.read()
        if not ok: break
        f.append(cv2.cvtColor(cv2.resize(x, (480, 270), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2LAB).astype(np.float64).ravel())
    if len(f) < 2 * W: sys.exit(f"{p}: only {len(f)} frames read")
    d = f[-1] - f[0]; n = float(np.dot(d, d))
    q = np.array([float(np.dot(x - f[0], d)) / n for x in f])
    g = [q[i + W] - q[i] for i in range(len(q) - W)]; i = int(np.argmax(g))
    r = []
    for k in range(0, len(f) - W, 4):
        u, v, m = f[k], f[k + W], f[k + W // 2]; e = v - u; s = float(np.dot(e, e))
        t = float(np.dot(m - u, e)) / s if s else 0.0
        r.append((s ** .5, float(np.abs(m - (u + t * e)).mean() / max(1e-6, np.abs(e).mean())), k))
    top = sorted(r, reverse=True)[:3]; low = min(top, key=lambda z: z[1])
    fail = g[i] > .5 or low[1] < .18; bad |= fail
    print(f"{'LOOK' if fail else 'ok  '} {p.split('/')[-1]}: fastest 0.67 s holds {g[i]:.2f} of the change (frame {i}); "
          f"leftover vs a plain mix {low[1]:.2f} (frame {low[2]}); runs backwards by {float((np.maximum.accumulate(q) - q).max()):.2f}")
sys.exit(bad)
