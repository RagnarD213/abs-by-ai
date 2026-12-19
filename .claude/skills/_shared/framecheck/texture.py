#!/usr/bin/env python3
"""Texture shimmer on any delivered film: the frame reader, face finder and change map around `sparkle.py`.

`sparkle.py` compares two whole 9:16 clips on a fixed box. The delivery gate and the xreview packet need the same
number on a time range of a finished film at any size, on a face they have to find themselves. The measurement stays
`sparkle.flicker`; this file only feeds it (tests/test_texture.py holds the two to the same result).

Measured 2026-12-19 on WV-11 R8, automatic face box: Flow 1080p upscale 3.31x camera, native 720p 1.21x, against
2.96x and 1.15x on sparkle.py's own box. Measuring only the box plus a 64 px margin changes the third decimal.
Silent: reads pictures only.
"""
import math
import re
import subprocess

import cv2 as cv
import numpy as np

try:
    from . import sparkle
except ImportError:
    import sparkle

SHORT_SIDE = 1080       # sparkle.py compares at 1080x1920; every film is brought to this short side first
MARGIN = 64             # px of context around the box so optical flow is settled at its edges
HELD = 0.2              # mean grey-level change under this is a repeated or frozen frame, not motion. A 24 fps clip on
                        # a 60 fps timeline repeats more than half its frames; counted as calm they would hide shimmer
SMALLEST = .05          # of the short side: a face narrower than this is a figure in the distance, with no hair to judge
SECOND = 24             # pairs in the one-second window behind `peak`. Shorter windows jump on a passing hand


def _probe(ff, video):
    cap = cv.VideoCapture(str(video))
    w, h = int(cap.get(cv.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    fps, n = cap.get(cv.CAP_PROP_FPS), int(cap.get(cv.CAP_PROP_FRAME_COUNT))
    cap.release()
    if not (w and h and fps and n > 0):
        raise ValueError(f'unreadable video {video}')
    # A variable-rate file has no fixed time per frame, so it is read resampled to its own base rate. Otherwise a beat
    # would be measured on frames from the next shot.
    said = subprocess.run([str(ff), '-nostdin', '-hide_banner', '-i', str(video)], capture_output=True, text=True).stderr
    base = re.search(r'Video:.*?([\d.]+)(k?) tbr', said)
    base = min(60.0, float(base[1]) * (1000 if base[2] else 1)) if base else fps
    steady = abs(base - fps) <= .02 * fps
    return dict(width=w, height=h, fps=fps if steady else base, frames=n if steady else round(n / fps * base),
                steady=steady)


class Film:
    """Random access to native frames by index, through ffmpeg so a seek lands on the exact frame."""

    def __init__(self, ff, video):
        self.ff, self.path = str(ff), str(video)
        self.__dict__.update(_probe(ff, video))

    def read(self, first, count):
        w, h = self.width, self.height
        cmd = [self.ff, '-nostdin', '-v', 'error', '-ss', f'{max(0.0, (first - .5) / self.fps):.6f}', '-i', self.path,
               '-map', '0:v:0', '-an', *([] if self.steady else ['-vf', f'fps={self.fps}:start_time=0']),
               '-frames:v', str(count), '-fps_mode', 'passthrough',
               '-pix_fmt', 'bgr24', '-c:v', 'rawvideo', '-f', 'rawvideo', 'pipe:1']
        with subprocess.Popen(cmd, stdout=subprocess.PIPE) as p:
            try:
                for _ in range(count):
                    data = p.stdout.read(w * h * 3)
                    if len(data) != w * h * 3:
                        return
                    yield np.frombuffer(data, np.uint8).reshape(h, w, 3)
            finally:
                p.stdout.close()
                if p.poll() is None:
                    p.kill()

    def span(self, beat):
        """(first frame, number of frames) shown inside [a, b) seconds, limited to the film."""
        a, b = (float(v) for v in beat)
        first = max(0, math.ceil(a * self.fps - 1e-3))
        last = min(self.frames, math.ceil(b * self.fps - 1e-3)) - 1
        return first, max(0, last - first + 1)


_finder = None


def faces(frame):
    """Every face as (x, y, w, h) in frame pixels, largest first. Full-range model: it also sees small, far faces."""
    global _finder
    if _finder is None:
        import mediapipe as mp
        _finder = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=.5)
    h, w = frame.shape[:2]
    found = _finder.process(cv.cvtColor(frame, cv.COLOR_BGR2RGB)).detections or []
    boxes = [d.location_data.relative_bounding_box for d in found]
    return sorted(((b.xmin * w, b.ymin * h, b.width * w, b.height * h) for b in boxes), key=lambda b: -b[2] * b[3])


def head(boxes, width, height):
    """One (x, y, w, h) holding hair, ears and beard for a face followed over several frames. None without a face."""
    if not boxes:
        return None
    x0 = min(x - .20 * w for x, y, w, h in boxes); x1 = max(x + 1.20 * w for x, y, w, h in boxes)
    y0 = min(y - .45 * h for x, y, w, h in boxes); y1 = max(y + 1.20 * h for x, y, w, h in boxes)
    x0, y0, x1, y1 = int(max(0, x0)), int(max(0, y0)), int(min(width, x1)), int(min(height, y1))
    return (x0, y0, x1 - x0, y1 - y0) if x1 - x0 >= 16 and y1 - y0 >= 16 else None


def heads(samples, width, height):
    """One head() box per person, largest face first, from the faces found in several frames of one shot."""
    people = []
    for boxes in samples:
        for x, y, w, h in boxes:
            if w < SMALLEST * min(width, height):
                continue
            near = [p for p in people if abs(p[-1][0] + p[-1][2] / 2 - x - w / 2) < max(w, p[-1][2])
                    and abs(p[-1][1] + p[-1][3] / 2 - y - h / 2) < max(h, p[-1][3])]
            if near:
                near[0].append((x, y, w, h))
            else:
                people.append([(x, y, w, h)])
    people.sort(key=lambda p: -max(b[2] * b[3] for b in p))
    return [r for r in (head(p, width, height) for p in people) if r]


def residual(a, b):
    """Fine detail of grey frame b that does not follow the motion from a: sparkle.flicker's difference, as a picture."""
    h, w = a.shape
    gx, gy = np.meshgrid(np.arange(w, dtype='f'), np.arange(h, dtype='f'))
    flow = cv.calcOpticalFlowFarneback(a, b, None, .5, 4, 25, 3, 7, 1.5, 0)
    warped = cv.remap(b.astype('f'), gx + flow[..., 0], gy + flow[..., 1], cv.INTER_LINEAR)
    fine = lambda g: g - cv.GaussianBlur(g, (0, 0), 1.5)  # noqa: E731
    return np.abs(fine(a.astype('f')) - fine(warped))


def measure(film, beat=None, rect=None, max_frames=150, everyone=False):
    """Flicker of one time range: {median, p90, peak, pairs, held, rect}. rect is (x, y, w, h) in film pixels, or found
    from the largest face. With everyone, each face is measured and the least steady one returned, so a real person
    beside a generated one cannot stand in for them. peak is the median of the worst second.
    rect comes back None when nobody gave one and no face was found, with nothing measured."""
    first, count = film.span(beat) if beat else (0, film.frames)
    out = dict(median=None, p90=None, peak=None, pairs=0, held=0, rect=None)
    if count < 2:
        return out
    if rect is None:
        seen = []
        for i in np.linspace(0, count - 1, min(5, count)):
            for frame in film.read(first + int(i), 1):
                seen.append(faces(frame)[:None if everyone else 1])
        found = heads(seen, film.width, film.height)
        if not found:
            return out
        if everyone and len(found) > 1:
            each = [measure(film, beat, r, max_frames) for r in found]
            return dict(max(each, key=lambda m: (m['median'] or 0, m['held'])), people=len(each),
                        peak=max((m['peak'] for m in each if m['peak']), default=None))
        rect = found[0]
    x, y, w, h = (int(round(float(v))) for v in rect)
    if x < 0 or y < 0 or w < 16 or h < 16 or x + w > film.width or y + h > film.height:
        raise ValueError(f'rect {list(rect)} is outside the {film.width}x{film.height} picture')
    out['rect'] = [x, y, w, h]
    k = SHORT_SIDE / min(film.width, film.height)
    W, H = round(film.width * k), round(film.height * k)
    bx0, by0, bx1, by1 = round(x * k), round(y * k), round((x + w) * k), round((y + h) * k)
    cx0, cy0 = max(0, bx0 - MARGIN), max(0, by0 - MARGIN)
    cx1, cy1 = min(W, bx1 + MARGIN), min(H, by1 + MARGIN)
    box = [by0 - cy0, by1 - cy0, bx0 - cx0, bx1 - cx0]
    # A long range is sampled in five evenly spread runs of consecutive frames, never by skipping frames.
    runs = [(first, count)] if count <= max_frames else [
        (first + round(i * (count - max_frames // 5) / 4), max_frames // 5) for i in range(5)]
    values, peak = [], 0.0
    for start, n in runs:
        last, begun = None, len(values)
        for frame in film.read(start, n):
            if (W, H) != (film.width, film.height):
                frame = cv.resize(frame, (W, H), interpolation=cv.INTER_CUBIC)
            grey = cv.cvtColor(frame[cy0:cy1, cx0:cx1], cv.COLOR_BGR2GRAY)
            if last is not None:
                moved = cv.absdiff(last, grey)[box[0]:box[1], box[2]:box[3]].mean()
                if moved < HELD:
                    out['held'] += 1
                else:
                    values.append(sparkle.flicker([last, grey], box)[0])
            last = grey
        run = values[begun:]
        peak = max([peak] + [float(np.median(run[i:i + SECOND])) for i in range(len(run) - SECOND + 1)])
    out['pairs'] = len(values)
    if values:
        out.update(median=float(np.median(values)), p90=float(np.percentile(values, 90)), peak=peak or None)
    return out
