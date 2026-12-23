#!/usr/bin/env python3
"""Composite two MOVING fish tank background options (Option F: Glowing Blue Reef Fish Tank;
Option G: School of Little Silver Fish Tank) onto DS-106's exact approved house Stage 1.5
chroma-key mattes, with realistic shallow depth-of-field blur, matching 1.14x camera zoom on
tight cuts, exact r5warm grade, exact light-wrap, title band, G01 frosted-glass lower-third,
exact shifted captions, and exact approved R2 audio.

Appends Option F and Option G cleanly to the existing DS-106 review page (preserving Options A-E
and the Current Blue Baseline) so Dan can compare all options side-by-side at http://127.0.0.1:9989/.
"""
from __future__ import annotations
from pathlib import Path
from multiprocessing import Pool
import json
import subprocess
import sys
import numpy as np
import cv2
from PIL import Image

ROOT = Path("/Users/danrrose/Projects/Claude/Projects/Abs By AI")
WORK = Path("/Users/danrrose/Projects/_edit_work/four-content-setup/ds106-bg-work")
MAIN = WORK / "main"
KEY = WORK / "key"
REV = WORK / "review"
FISH_DIR = WORK / "fish-stock"

sys.path.insert(0, str(ROOT / "scripts/covers/four-content-20261130"))
import build_ds106_bg_local as B  # noqa: E402

FF = B.FF
CW, CH, DROP, PIC_H, FPS = B.CW, B.CH, B.DROP, B.PIC_H, B.FPS

FISH_OPTIONS = [
    {
        "id": "opt_f_blue_reef_tank",
        "title": "Option F: Moving Blue Reef Fish Tank (Colorful Little Fish)",
        "subtitle": "Real moving blue aquarium with shimmering water surface, coral, and colorful little tropical fish swimming behind you.",
        "video": str(FISH_DIR / "pexels_36004257.mp4"),
        "start_s": 0.5,
        "blur_sigma": 2.4,
        "gain": 0.90,
        "vignette": 0.10,
        "tight_zoom": 1.14,
        "tin_s": 6.0,
        "gfx_s": 10.0,
    },
    {
        "id": "opt_g_silver_school_tank",
        "title": "Option G: Moving School of Little Silver Fish Tank",
        "subtitle": "Real moving teal-blue aquarium packed with a school of little silvery sardine-like fish swimming nonstop behind you.",
        "video": str(FISH_DIR / "pexels_15368987.mp4"),
        "start_s": 2.0,
        "blur_sigma": 1.8,
        "gain": 0.88,
        "vignette": 0.12,
        "tight_zoom": 1.14,
        "tin_s": 12.0,
        "gfx_s": 18.0,
    },
]


def prep_bg_frame(rgb_u8: np.ndarray, spec: dict, is_tight: bool) -> np.ndarray:
    """Apply subtle camera bokeh, brightness balance, vignette, and optional tight-shot zoom."""
    arr = rgb_u8.astype(np.float32) / 255.0
    sig = float(spec.get("blur_sigma", 2.0))
    if sig > 0:
        arr = cv2.GaussianBlur(arr, (0, 0), sig)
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
    if is_tight:
        z = float(spec.get("tight_zoom", 1.14))
        cx, cy = CW * 0.5, PIC_H * 0.42
        M = np.array([[z, 0.0, cx - z * cx], [0.0, z, cy - z * cy]], np.float32)
        arr = np.clip(cv2.warpAffine(arr, M, (CW, PIC_H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 0.0, 1.0)
    out = np.zeros((CH, CW, 3), np.float32)
    out[DROP:] = arr
    return out


def decode_bg_frames(video_path: str, start_s: float, n_frames: int) -> list[np.ndarray]:
    """Decode n_frames at 30000/1001 fps fitted cleanly to 1080x1610 picture area."""
    vf = (
        f"fps=30000/1001,"
        f"scale={CW}:{PIC_H}:force_original_aspect_ratio=increase,"
        f"crop={CW}:{PIC_H},"
        f"format=rgb24"
    )
    cmd = [
        FF, "-v", "error",
        "-ss", f"{start_s:.3f}",
        "-stream_loop", "-1",
        "-i", video_path,
        "-frames:v", str(n_frames),
        "-vf", vf,
        "-f", "rawvideo", "-",
    ]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=CW * PIC_H * 3)
    fb = CW * PIC_H * 3
    frames = []
    for _ in range(n_frames):
        raw = p.stdout.read(fb)
        assert len(raw) == fb, f"Short read on {video_path} at frame {len(frames)}"
        frames.append(np.frombuffer(raw, np.uint8).reshape(PIC_H, CW, 3).copy())
    p.wait()
    return frames


def decode_one_bg_frame(video_path: str, at_s: float) -> np.ndarray:
    vf = f"scale={CW}:{PIC_H}:force_original_aspect_ratio=increase,crop={CW}:{PIC_H},format=rgb24"
    raw = subprocess.check_output([
        FF, "-v", "error", "-ss", f"{at_s:.3f}", "-i", video_path,
        "-frames:v", "1", "-vf", vf, "-f", "rawvideo", "-",
    ])
    return np.frombuffer(raw, np.uint8).reshape(PIC_H, CW, 3).copy()


_SHOTS = None
_CROPS = None


def _init_w(shots, crops):
    global _SHOTS, _CROPS
    _SHOTS = shots
    _CROPS = crops


def _comp_one(args):
    i, g, bg_u8_list = args
    s = next(x for x in _SHOTS if x["n0"] <= g < x["n1"])
    j = g - s["n0"]
    t = g / FPS
    Fp, a = B.clean_matte(np.load(KEY / "c2_open" / f"f{i:04d}.npy"))
    x, y, cw, ch = _CROPS[s["id"]][j]
    sc = CW / cw
    is_tight = s.get("size") == "T"
    outs = []
    for spec, bg_u8 in zip(FISH_OPTIONS, bg_u8_list):
        bg = prep_bg_frame(bg_u8, spec, is_tight)
        f8 = B.with_band(B.u8(B.place(bg, Fp, a, sc, -x * sc, DROP - y * sc)), t)
        outs.append(np.ascontiguousarray(f8))
    return i, g, outs


def main():
    shots = json.loads((MAIN / "shots.json").read_text())
    crops = json.loads((MAIN / "framing-frames.json").read_text())
    G0 = 5
    OFFSET_S = G0 / FPS
    shifted_ass = MAIN / "captions_shifted.ass"
    if not shifted_ass.exists():
        B.shift_ass(MAIN / "captions.ass", shifted_ass, OFFSET_S)

    n_avail = len(list((KEY / "c2_open").glob("f*.npy")))
    clip_frames = min(192, n_avail)
    assert clip_frames >= 180, f"Only {clip_frames} c2_open frames available"

    print(f"=== Decoding {clip_frames} moving aquarium frames x 2 options ===", flush=True)
    bg_seqs = [decode_bg_frames(o["video"], o["start_s"], clip_frames) for o in FISH_OPTIONS]

    print(f"=== Compositing {clip_frames} frames x 2 fish tank options with Pool(4) ===", flush=True)
    raw_paths = [REV / f"{o['id']}_raw.mp4" for o in FISH_OPTIONS]
    procs = [
        subprocess.Popen(
            [
                FF, "-nostdin", "-v", "error", "-y",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{CW}x{CH}", "-framerate", "30000/1001", "-i", "-",
                "-an",
                "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-threads", "2",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                str(rp),
            ],
            stdin=subprocess.PIPE,
        )
        for rp in raw_paths
    ]

    work_items = [(i, G0 + i, [bg_seqs[0][i], bg_seqs[1][i]]) for i in range(clip_frames)]
    with Pool(4, initializer=_init_w, initargs=(shots, crops)) as pool:
        for i, g, outs in pool.imap(_comp_one, work_items, chunksize=2):
            for o, f8, pr in zip(FISH_OPTIONS, outs, procs):
                pr.stdin.write(f8.tobytes())
                if g == 60:
                    Image.fromarray(f8).save(REV / f"{o['id']}_wide.jpg", "JPEG", quality=93, subsampling=0)
            if (i + 1) % 48 == 0 or i + 1 == clip_frames:
                print(f"  composited {i + 1}/{clip_frames}", flush=True)

    for pr in procs:
        pr.stdin.close()
        assert pr.wait() == 0

    # Render tin (frame 600) and G01 frosted-glass lower-third (frame 960) stills
    g_tin = 600
    s_tin = next(x for x in shots if x["n0"] <= g_tin < x["n1"])
    j_tin = g_tin - s_tin["n0"]
    Fp_tin, a_tin = B.clean_matte(np.load(KEY / "still_tin.npy"))
    xt, yt, cwt, cht = crops[s_tin["id"]][j_tin]
    sct = CW / cwt

    g_gfx = 960
    s_gfx = next(x for x in shots if x["n0"] <= g_gfx < x["n1"])
    j_gfx = g_gfx - s_gfx["n0"]
    Fp_gfx, a_gfx = B.clean_matte(np.load(KEY / "still_gfx.npy"))
    xg, yg, cwg, chg = crops[s_gfx["id"]][j_gfx]
    scg = CW / cwg
    t_g01 = g_gfx / FPS - 29.913066666666666
    g01_rgba = np.frombuffer(
        subprocess.check_output([FF, "-v", "error", "-ss", f"{t_g01:.3f}", "-i", str(MAIN / "G01.mov"), "-frames:v", "1", "-vf", "format=rgba", "-f", "rawvideo", "-"]),
        np.uint8,
    ).reshape(CH, CW, 4).astype(np.float32) / 255.0
    g01_mask = np.frombuffer(
        subprocess.check_output([FF, "-v", "error", "-ss", f"{t_g01:.3f}", "-i", str(MAIN / "G01_mask.mov"), "-frames:v", "1", "-vf", "format=gray", "-f", "rawvideo", "-"]),
        np.uint8,
    ).reshape(CH, CW).astype(np.float32) / 255.0

    for o in FISH_OPTIONS:
        bg_tin = prep_bg_frame(decode_one_bg_frame(o["video"], o["tin_s"]), o, s_tin.get("size") == "T")
        f8_tin = B.with_band(B.u8(B.place(bg_tin, Fp_tin, a_tin, sct, -xt * sct, DROP - yt * sct)), g_tin / FPS)
        Image.fromarray(f8_tin).save(REV / f"{o['id']}_tin.jpg", "JPEG", quality=93, subsampling=0)

        bg_gfx = prep_bg_frame(decode_one_bg_frame(o["video"], o["gfx_s"]), o, s_gfx.get("size") == "T")
        base_g = B.place(bg_gfx, Fp_gfx, a_gfx, scg, -xg * scg, DROP - yg * scg)
        blurred = cv2.GaussianBlur(base_g, (0, 0), 14.0)
        m = g01_mask[..., None]
        glass = blurred * 0.48 + np.array([0.04, 0.08, 0.16], np.float32) * 0.52
        with_glass = base_g * (1.0 - m) + glass * m
        ga = g01_rgba[..., 3:4]
        final_f = with_glass * (1.0 - ga) + g01_rgba[..., :3] * ga
        f8_gfx = B.with_band(B.u8(final_f), g_gfx / FPS)
        Image.fromarray(f8_gfx).save(REV / f"{o['id']}_gfx.jpg", "JPEG", quality=93, subsampling=0)
    print("Wrote fish tank tin & gfx stills!", flush=True)

    # Mux exact synced R2 audio + shifted captions onto the 2 new clips
    dur = clip_frames / FPS
    new_entries = []
    for o, rp in zip(FISH_OPTIONS, raw_paths):
        final_mp4 = REV / f"{o['id']}_clip.mp4"
        subprocess.run(
            [
                FF, "-nostdin", "-v", "error", "-y",
                "-i", str(rp), "-ss", f"{OFFSET_S:.6f}", "-i", str(MAIN / "mix-r2.wav"),
                "-map", "0:v:0", "-map", "1:a:0",
                "-t", f"{dur:.6f}",
                "-vf", f"ass='{shifted_ass}'",
                "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "4",
                "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                "-movflags", "+faststart",
                str(final_mp4),
            ],
            check=True,
        )
        rp.unlink(missing_ok=True)
        print(f"  DONE {final_mp4.name} ({final_mp4.stat().st_size:,} B)", flush=True)
        new_entries.append({
            "id": o["id"],
            "title": o["title"],
            "subtitle": o["subtitle"],
            "clip": final_mp4.name,
            "stills": {
                "wide": f"{o['id']}_wide.jpg",
                "tin": f"{o['id']}_tin.jpg",
                "gfx": f"{o['id']}_gfx.jpg",
            },
        })

    # Put the 2 NEW moving fish tank options FIRST at the top of the review page, followed by A-E + baseline!
    man_path = REV / "manifest.json"
    existing = json.loads(man_path.read_text()) if man_path.exists() else []
    new_ids = {e["id"] for e in new_entries}
    kept = [e for e in existing if e["id"] not in new_ids]
    merged = new_entries + kept
    man_path.write_text(json.dumps(merged, indent=2) + "\n")
    print("ALL_FISH_OPTIONS_DONE", flush=True)


if __name__ == "__main__":
    main()
