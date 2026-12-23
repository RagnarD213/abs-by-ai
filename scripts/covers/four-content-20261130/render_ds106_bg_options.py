#!/usr/bin/env python3
"""Render DS-106 background comparison clips (0:00-0:10 wide + tight punch-in with approved R2 audio)
and key still frames (wide, holding tin at 20.0s, lower-third graphic at 32.0s) on M2.

Reuses DS-106's exact approved house stage-2 chroma-key mattes (c2_Ka..c2_Kg), exact r5warm grade,
exact light-wrap (0.12, sigma 10), exact framing crops, exact title band, exact HyperFrames graphics,
exact captions.ass, and exact approved R2 audio mix (round2/main/mix-balanced.wav).
"""
from __future__ import annotations
from pathlib import Path
from multiprocessing import Pool
import json
import os
import subprocess
import sys
import numpy as np
import cv2
from PIL import Image, ImageFilter, ImageOps

R = Path("/Users/danielrose/Projects/Claude/Projects/Abs By AI")
W = Path("/Volumes/Extreme/_edit_work/DS-106/r1")
RC = W / "recipe"
O = W / "main"
R2_AUDIO = Path("/Volumes/Extreme/_edit_work/DS-106/round2/main/mix-balanced.wav")
OUT_ROOT = Path("/Volumes/Extreme/_edit_work/DS-106/bg-options")
REV_DIR = OUT_ROOT / "review"
REV_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(R / ".claude/skills/_shared/hyperframes"))
sys.path.insert(0, str(R / ".claude/skills/_shared"))
sys.path.insert(0, str(RC))

import assemble as A  # noqa: E402

FF = str(R / "Media/video_edit/bin/ffmpeg.real")
CW, CH, DROP = A.CW, A.CH, A.DROP
PIC_H = CH - DROP  # 1610
FPS = A.FPS

_OPTS = None
_BG_PAIRS = None


def load_bg_pair(spec: dict):
    im = Image.open(spec["path"]).convert("RGB")
    centering = tuple(spec.get("centering", (0.5, 0.5)))
    pic = ImageOps.fit(im, (CW, PIC_H), method=Image.Resampling.LANCZOS, centering=centering)
    blur = float(spec.get("blur", 0.0))
    if blur > 0:
        pic = pic.filter(ImageFilter.GaussianBlur(blur))
    arr = np.asarray(pic, np.float32) / 255.0
    gain = float(spec.get("gain", 1.0))
    if gain != 1.0:
        arr = np.clip(arr * gain, 0.0, 1.0)
    vig = float(spec.get("vignette", 0.0))
    if vig > 0:
        yy, xx = np.mgrid[0:PIC_H, 0:CW].astype(np.float32)
        dx = (xx - CW * 0.5) / (CW * 0.5)
        dy = (yy - PIC_H * 0.45) / (PIC_H * 0.55)
        r2 = np.clip(dx * dx + dy * dy, 0.0, 2.0)
        arr = np.clip(arr * (1.0 - vig * r2 * 0.5)[..., None], 0.0, 1.0)

    wide = np.zeros((CH, CW, 3), np.float32)
    wide[DROP:] = arr

    z = float(spec.get("tight_zoom", 1.14))
    cx, cy = CW * 0.5, PIC_H * 0.42
    M = np.array([[z, 0.0, cx - z * cx], [0.0, z, cy - z * cy]], np.float32)
    arr_t = cv2.warpAffine(arr, M, (CW, PIC_H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    tight = np.zeros((CH, CW, 3), np.float32)
    tight[DROP:] = np.clip(arr_t, 0.0, 1.0)
    return wide, tight


def init_worker(opts):
    global _OPTS, _BG_PAIRS
    _OPTS = opts
    _BG_PAIRS = [None if o.get("current_blue") else load_bg_pair(o) for o in opts]


def render_all_for_frame(g: int):
    """Decode & clean Dan's keyed frame ONCE, then composite across all options."""
    s = next(x for x in A.shots if x["n0"] <= g < x["n1"])
    j = g - s["n0"]
    t = g / FPS
    assert s["kind"] == "talk", f"Frame {g} is {s['kind']}, not talk"
    pc = next(p for p in A.edl["pieces"] if p["id"] == s["piece"])
    t_roll = pc["start"] + (g - pc["n0"]) / FPS
    x, y, cw, ch = A.crops[s["id"]][j]
    sc = CW / cw
    Fp, a = A.key_frame(t_roll)
    is_tight = s.get("size") == "T"
    blue_bg = A.field(t)

    frames = []
    for bp in _BG_PAIRS:
        bg = blue_bg if bp is None else (bp[1] if is_tight else bp[0])
        f = A.place(bg.copy(), Fp, a, sc, -x * sc, DROP - y * sc)
        f8 = A.u8(f)
        frames.append(A.with_band(f8, t))
    return g, frames


def main():
    opts = json.loads((OUT_ROOT / "options.json").read_text())
    init_worker(opts)

    # 1. Render key stills (wide=60, tin=600, gfx=960 with G01 glass lower-third!)
    print("=== Rendering key stills across all options ===", flush=True)
    stills_map = {o["id"]: {} for o in opts}
    for tag, g in [("wide", 60), ("tin", 600), ("gfx", 960)]:
        s = next(x for x in A.shots if x["n0"] <= g < x["n1"])
        j = g - s["n0"]
        t = g / FPS
        pc = next(p for p in A.edl["pieces"] if p["id"] == s["piece"])
        t_roll = pc["start"] + (g - pc["n0"]) / FPS
        x, y, cw, ch = A.crops[s["id"]][j]
        sc = CW / cw
        Fp, a = A.key_frame(t_roll)
        is_tight = s.get("size") == "T"
        blue_bg = A.field(t)
        for o, bp in zip(opts, _BG_PAIRS):
            bg = blue_bg if bp is None else (bp[1] if is_tight else bp[0])
            f = A.place(bg.copy(), Fp, a, sc, -x * sc, DROP - y * sc)
            f8 = A.gfx(A.u8(f), g)
            out_jpg = REV_DIR / f"{o['id']}_{tag}.jpg"
            Image.fromarray(f8).save(out_jpg, "JPEG", quality=93, subsampling=0)
            stills_map[o["id"]][tag] = out_jpg.name
        print(f"  stills done for {tag} (frame {g})", flush=True)

    # 2. Stream frames 0..298 (10.0s wide T1 + tight T1b, zero HyperFrames graphics in 0..9.98s)
    clip_frames = 299
    print(f"=== Rendering {clip_frames} frames x {len(opts)} options in parallel ===", flush=True)
    raw_paths = [REV_DIR / f"{o['id']}_raw.mp4" for o in opts]
    procs = [
        subprocess.Popen([
            FF, "-nostdin", "-v", "error", "-y",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{CW}x{CH}", "-framerate", "30000/1001", "-i", "-",
            "-an",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-threads", "2",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            str(rp),
        ], stdin=subprocess.PIPE)
        for rp in raw_paths
    ]

    with Pool(4, initializer=init_worker, initargs=(opts,)) as pool:
        for g, frames in pool.imap(render_all_for_frame, range(clip_frames), chunksize=4):
            for p, rgb in zip(procs, frames):
                p.stdin.write(np.ascontiguousarray(rgb).tobytes())
            if (g + 1) % 60 == 0 or g + 1 == clip_frames:
                print(f"  rendered {g + 1}/{clip_frames} frames", flush=True)

    for p in procs:
        p.stdin.close()
        assert p.wait() == 0

    # 3. Burn exact captions.ass + mux approved R2 audio onto each clip
    dur = clip_frames / FPS
    results = []
    for o, rp in zip(opts, raw_paths):
        final_mp4 = REV_DIR / f"{o['id']}_clip.mp4"
        subprocess.run([
            FF, "-nostdin", "-v", "error", "-y",
            "-i", str(rp), "-i", str(R2_AUDIO),
            "-map", "0:v:0", "-map", "1:a:0",
            "-t", f"{dur:.6f}",
            "-vf", f"ass='{O}/captions.ass'",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "4",
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-movflags", "+faststart",
            str(final_mp4),
        ], check=True)
        rp.unlink(missing_ok=True)
        print(f"  DONE {final_mp4.name} ({final_mp4.stat().st_size:,} B)", flush=True)
        results.append({
            "id": o["id"],
            "title": o["title"],
            "subtitle": o["subtitle"],
            "clip": final_mp4.name,
            "stills": stills_map[o["id"]],
        })

    (REV_DIR / "manifest.json").write_text(json.dumps(results, indent=2) + "\n")
    print("\nALL_DS106_BG_PREVIEWS_DONE", flush=True)


if __name__ == "__main__":
    main()
