"""Consecutive full-resolution frames of faces and hair for the blind review packet.

The contact sheets show two small frames a second, so nothing that changes between neighbouring frames is on them.
WV-11 R8/R9 passed three reviewers with hair and beard that sparkled (2026-12-19). For each declared segment, and for
the film's own least steady face shots whether or not anyone declared them, this writes two pictures:

  texture-NN-frames.png   six consecutive frames, native pixels, left to right then down
  texture-NN-change.png   the five changes between them after motion is removed, brightened eight times

Neighbouring stills of a glittering clip look alike. The change picture does not: hair, beard and skin light up.
texture.json maps each pair to its time. Reads pictures only, never sound.

Run as a separate process: {"clip", "ffmpeg", "segments": [{"beat": [a, b], "rect": [x, y, w, h]?}]} on stdin.
"""
import json
import os
from pathlib import Path
import subprocess as sp
import sys

HERE = Path(__file__).resolve().parent
BURST = 6               # consecutive frames shown
CELL = 512              # native pixels a side; three across stays under the size at which viewers shrink a picture
GAIN = 8                # brightening of the change picture
DECLARED, SAMPLED, SAMPLED_BESIDE = 16, 8, 4   # sheet pairs: declared segments, film shots alone, film shots beside them
PROBES = 60             # film shots measured at most
CUT = 18                # mean grey change between half-second samples, or neighbouring frames, that means a new shot


def segments(source, digest, duration):
    """Time ranges from a list, a delivery plan, or a delivery gate stamp. Times and rectangles only, so no name, note
    or verdict of the editor's can reach a blind reviewer."""
    if isinstance(source, dict):
        if 'gate_version' in source:
            if source.get('sha256') != digest:
                return []
            source = ((source.get('rows') or {}).get('ai:texture_shimmer') or {}).get('value', {}).get('segments') or []
        else:
            source = [s for key in ('segments', 'changed', 'ai_people', 'ai_inserts') for s in source.get(key) or []]
    if type(source) != list:
        raise ValueError('Review segments must be a list, a delivery plan or a gate stamp')
    out = []
    for item in source:
        item = item if isinstance(item, dict) else dict(beat=item)
        beat, rect = [float(v) for v in item['beat']], item.get('rect')
        if len(beat) != 2 or not 0 <= beat[0] < beat[1] or beat[0] >= duration:
            raise ValueError(f'Review segment {beat} is outside the film')
        if rect is not None and (len(rect) != 4 or min(rect) < 0):
            raise ValueError(f'Review segment rect {rect} is not [x, y, width, height]')
        clean = dict(beat=[beat[0], min(beat[1], duration)], **({'rect': [int(v) for v in rect]} if rect else {}))
        if clean not in out:
            out.append(clean)
    return out


def emit(clip, ff, wanted):
    """Run in a child process with the video libraries, whichever Python launched the review."""
    request = json.dumps(dict(clip=str(clip), ffmpeg=str(ff), segments=wanted))
    tried = ''
    for python in dict.fromkeys((sys.executable, '/usr/bin/python3')):
        if sp.run([python, '-c', 'import cv2, numpy, mediapipe'], capture_output=True).returncode:
            tried += f' {python} lacks cv2, numpy or mediapipe.'
            continue
        done = sp.run([python, '-B', str(HERE/'texture_frames.py')], input=request, capture_output=True, text=True)
        if done.returncode:
            raise ValueError('Consecutive-frame sheets failed: ' + done.stderr.strip()[-500:])
        return json.loads((Path(clip).parent/'texture.json').read_text())
    raise ValueError('Consecutive-frame sheets unavailable.' + tried)


def build(clip, ff, wanted):
    sys.path.insert(0, str(HERE.parent/'framecheck'))
    import cv2 as cv
    import numpy as np
    import texture as T
    clip = Path(clip)
    film = T.Film(ff, clip)
    grey = lambda f: cv.cvtColor(f, cv.COLOR_BGR2GRAY)  # noqa: E731

    def probe(first, rect=None, need_face=False):
        """One burst, where it is least steady, and how unsteady it is. None across a cut or with nobody in it.
        With several people in the shot and no rect, the least steady one."""
        frames = list(film.read(max(0, min(first, film.frames - BURST)), BURST))
        if len(frames) < 2:
            return None
        g = [grey(f) for f in frames]
        if max(cv.absdiff(a, b).mean() for a, b in zip(g, g[1:])) > CUT:
            return None
        if rect is None:
            found = T.heads([T.faces(f) for f in (frames[0], frames[-1])], film.width, film.height)
            if not found and need_face:
                return None
            return max((look(first, frames, g, r) for r in found or [None]), key=lambda p: p['score'])
        return look(first, frames, g, rect)

    def look(first, frames, g, rect):
        x, y, w, h = rect or (0, 0, film.width, film.height)
        w, h = min(w, film.width - x), min(h, film.height - y)
        if w < 16 or h < 16:
            raise ValueError(f'Review segment rect {rect} is outside the {film.width}x{film.height} picture')
        m = T.MARGIN
        ox, oy = max(0, x - m), max(0, y - m)
        cut = [v[oy:y + h + m, ox:x + w + m] for v in g]
        change = np.zeros((len(g) - 1, film.height, film.width), np.float32)
        for n, (a, b) in enumerate(zip(cut, cut[1:])):
            change[n, oy:oy + a.shape[0], ox:ox + a.shape[1]] = T.residual(a, b)
        # A repeated frame changes nothing and says nothing about steadiness.
        moving = [c for c, a, b in zip(change, g, g[1:])
                  if cv.absdiff(a, b)[y:y + h, x:x + w].mean() >= T.HELD]
        score = float(np.median([np.percentile(c[y:y + h, x:x + w], 99) for c in moving])) if moving else 0.0
        # The crop: centred on a small region, or on the busiest part of a region wider than one crop.
        cw, ch = min(CELL, film.width) // 2 * 2, min(CELL, film.height) // 2 * 2
        def place(start, size, crop, limit, weights):
            if size <= crop:
                at = start + size // 2 - crop // 2
            else:
                total = np.convolve(weights[start:start + size], np.ones(crop), 'valid')
                at = start + int(total.argmax())
            return int(max(0, min(at, limit - crop))) // 2 * 2
        energy = change.mean(0)
        cy = place(y, h, ch, film.height, energy[:, x:x + w].sum(1))
        cx = place(x, w, cw, film.width, energy[cy:cy + ch].sum(0))
        # Only the crops are kept. Whole frames of every shot in a long film would fill a busy Mac's memory.
        area = np.s_[cy:cy + ch, cx:cx + cw]
        return dict(first=max(0, min(first, film.frames - BURST)), frames=[f[area].copy() for f in frames],
                    change=[np.clip(c[area] * GAIN, 0, 255).astype(np.uint8) for c in change], score=score,
                    crop=[cx, cy, cw, ch])

    declared, missed = [], []
    for s in wanted:
        first, count = film.span(s['beat'])
        # Stay inside the beat, so the burst never runs on into the next shot.
        tries = {first + int(n) for n in np.linspace(0, max(count - BURST, 0), max(3, min(
            12, round(count / film.fps * 2) + 1)))}
        best = max(filter(None, (probe(n, s.get('rect')) for n in sorted(tries))), key=lambda p: p['score'], default=None)
        if best:
            declared.append(dict(best, declared=True, beat=s['beat']))
        else:
            missed.append(s['beat'])
    declared.sort(key=lambda p: -p['score'])

    # Shots of the film itself: the middle of each shot, and every ten seconds of a long one.
    small = sp.run([ff, '-nostdin', '-v', 'error', '-i', str(clip), '-an', '-vf', 'fps=2,scale=96:54,format=gray',
                    '-f', 'rawvideo', 'pipe:1'], capture_output=True, check=True).stdout
    small = np.frombuffer(small[:len(small) // 5184 * 5184], np.uint8).reshape(-1, 5184).astype(np.int16)
    edges = [0] + [n for n in range(1, len(small)) if np.abs(small[n] - small[n - 1]).mean() > CUT] + [len(small)]
    middles = []
    for a, b in zip(edges, edges[1:]):
        parts = max(1, round((b - a) / 20))
        middles += [(a + (b - a) * (i + .5) / parts) / 2 for i in range(parts)]
    if len(middles) > PROBES:
        middles = [middles[int(i)] for i in np.linspace(0, len(middles) - 1, PROBES)]
    own = []
    for t in middles:
        if any(a <= t < b for a, b in (s['beat'] for s in wanted)):
            continue
        p = probe(int(t * film.fps), need_face=True)
        if p:
            own.append(p)
    own.sort(key=lambda p: -p['score'])
    room = SAMPLED_BESIDE if wanted else SAMPLED
    shown = declared[:DECLARED] + own[:room]
    if len(own) > room:
        shown.append(dict(own[-1], calmest=True))      # what steady looks like in this same film
    sheets = []
    for n, p in enumerate(shown, 1):
        x, y, w, h = p['crop']
        def sheet(cells, name):
            page = np.zeros((h * 2, w * 3, 3), np.uint8)
            for i, c in enumerate(cells):
                page[i // 3 * h:(i // 3 + 1) * h, i % 3 * w:(i % 3 + 1) * w] = c
            if not cv.imwrite(str(clip.parent/name), page):
                raise ValueError('Could not write ' + name)
            return name
        sheets.append(dict(
            frames=sheet(p['frames'], f'texture-{n:02d}-frames.png'),
            change=sheet([c[..., None] for c in p['change']], f'texture-{n:02d}-change.png'),
            start=round(p['first'] / film.fps, 3), first_frame=p['first'], count=len(p['frames']), crop=p['crop'],
            flicker=round(p['score'], 1),
            why='declared segment' if p.get('declared') else 'calmest face shot' if p.get('calmest') else 'face shot'))
    report = dict(sheets=sheets, declared=len(wanted), face_shots_measured=len(own), not_shown=sorted(
        missed + [p['beat'] for p in declared[DECLARED:]]))
    (clip.parent/'texture.json').write_text(json.dumps(report, indent=1))
    return report


if __name__ == '__main__':
    os.environ.setdefault('GLOG_minloglevel', '3')
    r = json.load(sys.stdin)
    build(r['clip'], r['ffmpeg'], r['segments'])
