#!/usr/bin/env python3
"""ai:texture_shimmer -- AI-generated people must not glitter.

Why (WV-11 R8/R9, 2026-12-19). Google Flow's "1080p Upscaled" download invents hair and stubble that changes on every
frame. Each still looks sharp, so every gate row, the contact sheets and three reviewers passed it. Dan saw the hair
and beard sparkle at once. Only a frame-to-frame measurement sees it, and only against real camera footage does the
number mean anything, so the plan names both: which beats show an AI person, and where the camera footage is.

The reading is `_shared/framecheck/sparkle.py`, taken on the DELIVERED pixels of each beat.
"""
import os

from ..common import FF, Row, sha256, unmeasured

HOW = ("add `camera_ref` to the plan: {\"beat\": [a, b]} for an on-camera stretch of this film, or "
       "{\"video\": \"camera.mp4\"}, with an optional rect [x, y, w, h]")


def _beat(item):
    a, b = (float(v) for v in item["beat"])
    if not 0 <= a < b:
        raise ValueError(f"beat {item['beat']} is not a time range")
    return a, b


def _undeclared(plan, work):
    """Proof inside the plan itself that this film carries AI footage nobody has sorted into people or not."""
    if any(str(t.get("kind")) == "ai" for t in plan.get("label_tracks") or []):
        return "`label_tracks` carries an AI label"
    packet = plan.get("placeholders") or os.path.join(work, "placeholders.json")
    if os.path.exists(packet):
        import json
        with open(packet) as f:
            if any(i.get("type") == "ai_motion" for i in json.load(f).get("items") or []):
                return f"{os.path.basename(packet)} lists generated motion clips"
    return None


def shimmer(key, pr, cfg, plan, video, work):
    """ai:texture_shimmer -- every beat that shows an AI-generated person is as steady as camera footage."""
    from _shared.framecheck import texture as T
    people = [dict(p) for p in plan.get("ai_people") or []]
    marked = {}
    for p in people:
        marked.setdefault(_beat(p), []).append(list(p.get("rect") or []))
    # `ai_inserts` is AI imagery of Dan, so each one is an AI person whether or not it is listed twice. One beat names
    # a second person only when every rect in it is given and they differ.
    people += [dict(p) for p in plan.get("ai_inserts") or []
               if _beat(p) not in marked or p.get("rect") and all(marked[_beat(p)]) and list(p["rect"]) not in marked[_beat(p)]]
    if not people:
        why = _undeclared(plan, work) if plan.get("ai_people") is None else None
        if why:
            return unmeasured(key, f"{why}, but the plan has no `ai_people`. List the beats that show a generated "
                                   f"person (an empty list says none does)")
        row = Row.na(key, "the plan marks no AI-generated person (`ai_people`, `ai_inserts`)")
        row.value = dict(segments=[])
        return row

    beats = [_beat(p) for p in people]
    segments = [dict(beat=list(b), **({"rect": p["rect"]} if p.get("rect") else {})) for b, p in zip(beats, people)]
    films, refs = {}, {}

    def film(path):
        if path not in films:
            films[path] = T.Film(FF, path)
        return films[path]

    def reference(ref):
        """(reading, None) for a usable stretch of camera footage, else (None, why not)."""
        if not ref:
            return None, f"no camera footage to compare with; {HOW}"
        ref = dict(video=ref) if isinstance(ref, str) else dict(ref)
        path, span = ref.get("video"), _beat(ref) if ref.get("beat") else None
        if path and not os.path.exists(path):
            return None, f"camera_ref video is not on disk: {path}"
        if not path or sha256(path) == plan["_sha256"]:
            path = video
            if not span:
                return None, f"camera_ref names no beat of this film; {HOW}"
            if any(span[0] < b and a < span[1] for a, b in beats):
                return None, f"camera_ref {list(span)} overlaps an AI beat, so it is not camera footage"
        ident = (path, span, tuple(ref.get("rect") or ()))
        if ident not in refs:
            refs[ident] = T.measure(film(path), span, ref.get("rect"), cfg["max_frames"])
        got = refs[ident]
        if got["rect"] is None:
            return None, "no face found in camera_ref; give its rect [x, y, w, h]"
        if got["pairs"] < cfg["min_pairs"]:
            return None, f"camera_ref has {got['pairs']} moving frame pair(s), needs {cfg['min_pairs']}"
        if got["median"] > cfg["max_camera"]:
            return None, (f"camera_ref itself flickers at {got['median']:.1f}, and camera footage reads under "
                          f"{cfg['max_camera']:g}. It is generated, upscaled or very noisy; name a clean camera stretch")
        return got, None

    rows, bad, blind = [], [], []
    for p, b in zip(people, beats):
        name = f"{p.get('name', 'AI person')} at {b[0]:.2f}s"
        got = T.measure(film(video), b, p.get("rect"), cfg["max_frames"], everyone=True)
        entry = dict(name=p.get("name"), beat=list(b), rect=got["rect"], flicker=got["median"], peak=got["peak"],
                     pairs=got["pairs"], held=got["held"])
        rows.append(entry)
        if got["rect"] is None:
            blind.append(f"{name}: no face found; give its rect [x, y, w, h]")
            continue
        if not got["pairs"] and got["held"]:
            entry["still"] = True              # a photograph held on screen has nothing to flicker
            continue
        if got["pairs"] < cfg["min_pairs"]:
            blind.append(f"{name}: {got['pairs']} moving frame pair(s), needs {cfg['min_pairs']}")
            continue
        ref, why = reference(p.get("camera_ref") or plan.get("camera_ref"))
        if why:
            blind.append(f"{name}: {why}")
            continue
        entry.update(camera=ref["median"], ratio=got["median"] / max(ref["median"], 1e-6))
        if entry["ratio"] > cfg["max_ratio"]:
            bad.append(f"{name} flickers {entry['ratio']:.2f}x camera")
        elif got["peak"] and got["peak"] / max(ref["median"], 1e-6) > cfg["max_second"]:
            bad.append(f"{name} flickers {got['peak'] / ref['median']:.2f}x camera for a second (limit "
                       f"{cfg['max_second']}x), though steady on the whole")
    value = dict(segments=segments, measured=rows, max_ratio=cfg["max_ratio"])
    ratios = [r["ratio"] for r in rows if "ratio" in r]
    if bad:
        return Row(key, False, f"{len(bad)} AI shot(s) glitter (limit {cfg['max_ratio']}x): {'; '.join(bad[:4])}. Use "
                               f"the generator's native take enlarged with a plain bicubic resize, never its upscale"
                               + (f"; also NOT MEASURED: {'; '.join(blind[:3])}" if blind else ""), value)
    if blind:
        row = unmeasured(key, "; ".join(blind[:4]))
        row.value = value
        return row
    still = sum(1 for r in rows if r.get("still"))
    return Row(key, True, f"{len(rows)} AI shot(s) as steady as camera: worst {max(ratios):.2f}x (limit "
                          f"{cfg['max_ratio']}x)" if ratios else f"{still} AI still(s), no motion to flicker", value)
