#!/usr/bin/env python3
"""Sparkle check: frame-to-frame fine-detail flicker ("glittery" hair, beard, skin) in an AI clip versus real camera.

Why (WV-11 R8/R9, 2026-12-19): Google Flow's "1080p Upscaled" download invents hair and stubble detail that changes
every frame. Still frames look sharp, so contact sheets, the 2 fps 480 px xreview sheets and every reviewer passed it;
Dan saw the hair and beard "go sparkly" at once. The native 720p take was as calm as camera. Measured on the face box:
camera 4.5-4.7, native 720p 4.1-5.4, Flow 1080p upscale 9.2-13.9.

Method: per consecutive pair, warp frame t+1 onto t with dense optical flow (removes real motion), take a 1.5 px
high-pass of both, and record the 99th percentile of their absolute difference inside the box. Report the median and
90th percentile over the clip. Both clips are compared at 1080x1920 (smaller clips are enlarged bicubically first).

usage: sparkle.py CANDIDATE.mp4 REFERENCE_CAMERA.mp4 [--box y0,y1,x0,x1] [--limit 1.35] [--frames 150]
exit 0 PASS, 1 FAIL (candidate median above limit x reference median). Silent: reads video only, never plays audio.
Run it on every AI clip that shows a person, on the exact file the edit uses, before any review page or reviewer.
"""
import argparse, json, sys
import cv2 as cv
import numpy as np


def read(path, limit):
    cap = cv.VideoCapture(path)
    out = []
    while len(out) < limit:
        ok, f = cap.read()
        if not ok:
            break
        if f.shape[:2] != (1920, 1080):
            f = cv.resize(f, (1080, 1920), interpolation=cv.INTER_CUBIC)
        out.append(cv.cvtColor(f, cv.COLOR_BGR2GRAY))
    cap.release()
    if len(out) < 3:
        raise SystemExit(f'{path}: fewer than 3 frames')
    return out


def flicker(frames, box):
    y0, y1, x0, x1 = box
    h, w = frames[0].shape
    gx, gy = np.meshgrid(np.arange(w, dtype='f'), np.arange(h, dtype='f'))
    hp = lambda g: g - cv.GaussianBlur(g, (0, 0), 1.5)
    vals = []
    for a, b in zip(frames[:-1], frames[1:]):
        fl = cv.calcOpticalFlowFarneback(a, b, None, .5, 4, 25, 3, 7, 1.5, 0)
        wb = cv.remap(b.astype('f'), gx + fl[..., 0], gy + fl[..., 1], cv.INTER_LINEAR)
        d = np.abs(hp(a.astype('f')) - hp(wb))[y0:y1, x0:x1]
        vals.append(float(np.percentile(d, 99)))
    return float(np.median(vals)), float(np.percentile(vals, 90))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('candidate'); p.add_argument('reference')
    p.add_argument('--box', default='150,900,150,930', help='y0,y1,x0,x1 at 1080x1920; put it on hair, beard and face')
    p.add_argument('--limit', type=float, default=1.35)
    p.add_argument('--frames', type=int, default=150)
    a = p.parse_args()
    box = [int(v) for v in a.box.split(',')]
    c = flicker(read(a.candidate, a.frames), box)
    r = flicker(read(a.reference, a.frames), box)
    ratio = c[0] / max(r[0], 1e-6)
    ok = ratio <= a.limit
    print(json.dumps(dict(result='PASS' if ok else 'FAIL', ratio=round(ratio, 2), limit=a.limit, box=box,
                          candidate=dict(file=a.candidate, median=round(c[0], 2), p90=round(c[1], 2)),
                          reference=dict(file=a.reference, median=round(r[0], 2), p90=round(r[1], 2))), indent=1))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
