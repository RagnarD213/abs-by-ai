#!/usr/bin/env python3
"""Key DS-106 6.0s opening slice + 2 key stills locally on M6 using DS-106's exact house chroma-key
(keylib.key + despill + teal-tin preservation + stage15_temporal.py), then composite all 5 new
background options + current Soft Blue baseline with exact DS-106 grade, light-wrap, title band,
G01 glass lower-third, captions.ass, and approved R2 audio.
"""
from __future__ import annotations
from pathlib import Path
from multiprocessing import Pool
import json
import os
import subprocess
import sys
import time
import numpy as np
import cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = Path("/Users/danrrose/Projects/Claude/Projects/Abs By AI")
WORK = Path("/Users/danrrose/Projects/_edit_work/four-content-setup/ds106-bg-work")
REC = WORK / "recipe"
MAIN = WORK / "main"
KEY = WORK / "key"
PLATES = WORK / "plates"
REV = WORK / "review"
REV.mkdir(parents=True, exist_ok=True)

os.environ["KEY_PLATE"] = str(KEY / "plate_q.npy")
sys.path.insert(0, str(ROOT / ".claude/skills/_shared/hyperframes"))
sys.path.insert(0, str(ROOT / ".claude/skills/_shared"))
sys.path.insert(0, str(REC))

import keylib  # noqa: E402
import softblue as B  # noqa: E402
import composite as CM  # noqa: E402
from grade import LOOKS_DAN  # noqa: E402

FF = str(ROOT / "Media/video_edit/bin/ffmpeg.real")
FPS = 30000.0 / 1001.0
CW, CH, DROP = 1080, 1920, 310
PIC_H = CH - DROP  # 1610
Y_GARBAGE = 480
Y_BOTTOM = 3840
S = 0.75
OW, OH = int(2160 * S), int(round(Y_BOTTOM * S))  # 1620 x 2880
MIN_FRAG, EDGE, HAZE = 900, 4, 4.5
WRAP, WRAP_SIG = 0.12, 10
GRADE = LOOKS_DAN["r5warm"]
TITLE = ("PROTEIN SNACK", ["The Best Protein Snack Costs", "$2 And Comes In A Can"])

OPTIONS = [
    {
        "id": "opt_a_white_kitchen",
        "title": "Option A: Bright White Kitchen (RA-20 Kitchen)",
        "subtitle": "Same bright modern white kitchen used in your Great Again T RA-20 ad. Soft daylight, clean island, natural camera zoom on tight cuts.",
        "path": str(PLATES / "ra20-white.jpg"),
        "centering": [0.55, 0.45],
        "blur": 4.0,
        "gain": 0.94,
        "vignette": 0.10,
        "tight_zoom": 1.14,
    },
    {
        "id": "opt_b_wood_kitchen",
        "title": "Option B: Warm Wood Kitchen (Great Again T VSL Kitchen)",
        "subtitle": "Same warm wood-cabinet kitchen used in your Great Again T VSL. Warm wood uppers frame your face while your white tank pops cleanly.",
        "path": str(PLATES / "gat-wood-kitchen.png"),
        "centering": [0.50, 0.45],
        "blur": 1.5,
        "gain": 1.00,
        "vignette": 0.06,
        "tight_zoom": 1.14,
    },
    {
        "id": "opt_c_dark_kitchen",
        "title": "Option C: Modern Dark & Walnut Kitchen (Warm Pendants)",
        "subtitle": "Upscale matte charcoal and walnut kitchen with marble backsplash, warm pendant lights, and left window fill matching your face light.",
        "path": str(PLATES / "dark-modern-kitchen.jpg"),
        "centering": [0.50, 0.28],
        "blur": 2.0,
        "gain": 1.06,
        "vignette": 0.05,
        "tight_zoom": 1.14,
    },
    {
        "id": "opt_d_grocery_aisle",
        "title": "Option D: Blurred Grocery Store Pantry Aisle",
        "subtitle": "Softly out-of-focus upscale grocery aisle with warm overhead lights. Immediately reinforces the $2 grocery snack hook on sight.",
        "path": str(PLATES / "grocery-aisle.jpg"),
        "centering": [0.50, 0.34],
        "blur": 2.2,
        "gain": 0.98,
        "vignette": 0.08,
        "tight_zoom": 1.14,
    },
    {
        "id": "opt_e_creator_studio",
        "title": "Option E: Modern Fitness Studio (Wood Slats + Warm Lamp)",
        "subtitle": "Elevated studio set with vertical dark walnut slats, warm lamp on the left matching your lighting, subtle gym hint, and cool blue back glow.",
        "path": str(PLATES / "creator-studio.jpg"),
        "centering": [0.50, 0.24],
        "blur": 1.8,
        "gain": 1.08,
        "vignette": 0.04,
        "tight_zoom": 1.14,
    },
    {
        "id": "baseline_blue",
        "title": "Current Baseline: Plain Soft Blue",
        "subtitle": "Current DS-106 R2 background for direct side-by-side comparison.",
        "current_blue": True,
    },
]


def u8(x):
    return (np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)


def key_one_4k(P: np.ndarray) -> np.ndarray:
    """Exact DS-106 stage1_key math at 4K -> float16 (2880, 1620, 4) premultiplied RGBA."""
    cv2.setNumThreads(1)
    a, Sc = keylib.key(P)
    a[:Y_GARBAGE] = 0
    A = a[..., None]
    Fp = np.clip(P - (1 - A) * Sc, 0, None) * np.clip(A * 25, 0, 1)
    Fp, _ = keylib.despill(Fp)
    if keylib.TIN is not None and keylib.TIN.any():
        Fp[keylib.TIN] = P[keylib.TIN] * a[keylib.TIN][:, None]
    Fp = np.ascontiguousarray(Fp[:Y_BOTTOM])
    a = np.ascontiguousarray(a[:Y_BOTTOM])
    Fd = cv2.resize(Fp, (OW, OH), interpolation=cv2.INTER_AREA)
    ad = cv2.resize(a, (OW, OH), interpolation=cv2.INTER_AREA)
    return np.concatenate([Fd, ad[..., None]], -1).astype(np.float16)


def _stage1_worker(args):
    i, out_dir, raw_bytes = args
    out_p = Path(out_dir) / f"f{i:04d}.npy"
    if out_p.exists():
        return i
    P = np.frombuffer(raw_bytes, np.uint8).reshape(3840, 2160, 3).astype(np.float32) / 255.0
    np.save(out_p, key_one_4k(P))
    return i


def build_stage1_and_15():
    c1 = KEY / "c1_open"
    c2 = KEY / "c2_open"
    wdir = KEY / "w_open"
    c2.mkdir(parents=True, exist_ok=True)
    existing_c2 = sorted(c2.glob("f*.npy"))
    if len(existing_c2) >= 190:
        n_frames = len(existing_c2)
        print(f"Reusing existing Stage 1.5 cache: {n_frames} frames", flush=True)
    else:
        c1.mkdir(parents=True, exist_ok=True)
        wdir.mkdir(parents=True, exist_ok=True)
        plate_out = wdir / "plate_out.npy"
        if not plate_out.exists():
            q = np.load(KEY / "plate_q.npy")
            zy, zx = OH / q.shape[0], OW / q.shape[1]
            po = np.stack([ndi.zoom(q[..., c], (zy, zx), order=1) for c in range(3)], -1).astype(np.float32)
            np.save(plate_out, po)
            print(f"Built plate_out.npy {po.shape}", flush=True)
        slice_mp4 = WORK / "open_raw.mp4"
        t0 = time.time()
        p = subprocess.Popen(
            [
                FF, "-v", "error", "-ss", "2.55", "-i", str(slice_mp4), "-t", "6.50",
                "-vf", "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24",
                "-fps_mode", "passthrough",
                "-f", "rawvideo", "-",
            ],
            stdout=subprocess.PIPE,
            bufsize=2160 * 3840 * 3,
        )
        frame_bytes = 2160 * 3840 * 3

        def gen():
            idx = 0
            while True:
                b = p.stdout.read(frame_bytes)
                if len(b) < frame_bytes:
                    break
                yield (idx, str(c1), b)
                idx += 1

        n_frames = 0
        with Pool(4) as pool:
            for idx in pool.imap(_stage1_worker, gen(), chunksize=1):
                n_frames = max(n_frames, idx + 1)
                if n_frames % 30 == 0:
                    print(f"  stage1: {n_frames} frames ({time.time() - t0:.1f}s)", flush=True)
        p.wait()
        src_npy = wdir / "src.npy"
        if not src_npy.exists():
            p2 = subprocess.Popen(
                [
                    FF, "-v", "error", "-ss", "2.55", "-i", str(slice_mp4), "-t", "6.50",
                    "-vf", f"scale={OW}:{OH}:in_color_matrix=bt709:in_range=tv:out_range=pc:flags=area,format=rgb24",
                    "-fps_mode", "passthrough",
                    "-f", "rawvideo", "-",
                ],
                stdout=subprocess.PIPE,
                bufsize=OW * OH * 3,
            )
            sb = OW * OH * 3
            bufs = []
            for i in range(n_frames):
                b = p2.stdout.read(sb)
                assert len(b) == sb, f"short read at {i}"
                bufs.append(np.frombuffer(b, np.uint8).reshape(OH, OW, 3).copy())
            p2.wait()
            np.save(src_npy, np.stack(bufs, axis=0))
            del bufs
        env = dict(os.environ, MIN_N="40", WORKERS="4", KEY_PLATE=str(KEY / "plate_q.npy"))
        subprocess.run(
            ["python3", str(REC / "stage15_temporal.py"), str(c1), str(src_npy), str(c2)],
            env=env,
            check=True,
        )
        src_npy.unlink(missing_ok=True)

    # Key the 2 single 4K stills (holding tin + lower-third)
    for name in ("still_tin", "still_gfx"):
        out_p = KEY / f"{name}.npy"
        if not out_p.exists():
            im = np.asarray(Image.open(WORK / f"{name}.png").convert("RGB"), np.float32) / 255.0
            np.save(out_p, key_one_4k(im))
            print(f"Keyed {name}.npy", flush=True)
    return n_frames


def clean_matte(d: np.ndarray):
    Fp, a = d[..., :3].astype(np.float32), d[..., 3].astype(np.float32)
    a[2600:, :300] = 0
    Fp[2600:, :300] = 0
    lab, n = ndi.label(a > 0.03)
    if n:
        sizes = ndi.sum(np.ones_like(a), lab, index=np.arange(1, n + 1))
        keep = np.zeros(n + 1, bool)
        keep[1:] = sizes >= MIN_FRAG
        m = ndi.binary_dilation(keep[lab], iterations=EDGE)
        a = np.where(m, a, 0)
        Fp = np.where(m[..., None], Fp, 0)
    far = ndi.distance_transform_edt(a < 0.25) > HAZE
    a_new = np.where(far, np.clip((a - 0.15) / 0.85, 0, 1), a)
    Fp = Fp * np.where(a > 1e-4, a_new / np.maximum(a, 1e-4), 0)[..., None]
    return Fp, a_new


def place(out, Fp, a, s, x0, y0, wrap=WRAP, wrap_sig=WRAP_SIG):
    h, w = a.shape
    vx0, vy0 = max(0, int(np.floor(-x0 / s)) - 2), max(0, int(np.floor(-y0 / s)) - 2)
    vx1, vy1 = min(w, int(np.ceil((CW - x0) / s)) + 2), min(h, int(np.ceil((CH - y0) / s)) + 2)
    if vx1 <= vx0 or vy1 <= vy0:
        return out
    Fc, ac = Fp[vy0:vy1, vx0:vx1], a[vy0:vy1, vx0:vx1]
    ox, oy = x0 + vx0 * s, y0 + vy0 * s
    tw, th = max(1, int(round((vx1 - vx0) * s))), max(1, int(round((vy1 - vy0) * s)))
    interp = cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC
    Fr = np.clip(cv2.resize(Fc, (tw, th), interpolation=interp), 0, None)
    ar = np.clip(cv2.resize(ac, (tw, th), interpolation=interp), 0, 1)
    G = np.where(ar[..., None] > 0.01, Fr / np.maximum(ar[..., None], 1e-3), 0)
    G = GRADE(np.clip(G, 0, 1))
    X0, Y0 = int(round(ox)), int(round(oy))
    X1, Y1 = min(CW, X0 + tw), min(CH, Y0 + th)
    sx, sy = max(0, -X0), max(0, -Y0)
    X0, Y0 = max(0, X0), max(0, Y0)
    if X1 <= X0 or Y1 <= Y0:
        return out
    ga = G[sy : sy + Y1 - Y0, sx : sx + X1 - X0]
    aa = ar[sy : sy + Y1 - Y0, sx : sx + X1 - X0]
    reg = out[Y0:Y1, X0:X1]
    A = aa[..., None]
    comp = ga * A + reg * (1 - A)
    if wrap:
        sg = max(2.0, wrap_sig * min(1.0, s / 0.87))
        inv = 1 - aa
        bb = cv2.GaussianBlur(reg * inv[..., None], (0, 0), sg)
        cover = cv2.GaussianBlur(inv, (0, 0), sg)[..., None]
        wm = wrap * cover * A
        comp = comp * (1 - wm) + bb / np.maximum(cover, 1e-3) * wm
    out[Y0:Y1, X0:X1] = comp
    return out


def make_band_layer():
    im = Image.new("RGBA", (CW, DROP + 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    eyebrow, lines = TITLE
    fe = B.font(34)
    size = 88
    while max(B.text_w(l, B.font(size)) for l in lines) > CW - 2 * 64:
        size -= 2
    fh = B.font(size)
    d.rounded_rectangle((64, 50, 71, 86), 3, fill=B.CYAN)
    x = 88
    for ch in eyebrow:
        d.text((x, 44), ch, font=fe, fill=B.CYAN)
        x += B.text_w(ch, fe) + 4
    y = 86
    for line in lines:
        d.text((64, y), line, font=fh, fill=B.WHITE)
        y += 96
    d.line((0, DROP - 1, CW, DROP - 1), fill=B.GLASS_LINE, width=2)
    a = np.asarray(im).astype(np.float32) / 255.0
    return a[..., :3], a[..., 3:]


BAND = make_band_layer()
_FK = {}


def blue_field(t: float) -> np.ndarray:
    k = int(t / 0.5)
    u = t / 0.5 - k
    for kk in (k, k + 1):
        if kk not in _FK:
            _FK[kk] = np.asarray(B.field(kk * 0.5, CW, CH).convert("RGB"), np.float32) / 255.0
    return _FK[k] * (1 - u) + _FK[k + 1] * u


def with_band(f8: np.ndarray, t: float) -> np.ndarray:
    fl = blue_field(t)[: DROP + 2]
    col, al = BAND
    top = fl * (1 - al) + col * al
    out = f8.copy()
    out[: DROP - 1] = u8(top[: DROP - 1])
    out[DROP - 1 : DROP + 1] = u8(
        top[DROP - 1 : DROP + 1] * al[DROP - 1 : DROP + 1]
        + f8[DROP - 1 : DROP + 1] / 255.0 * (1 - al[DROP - 1 : DROP + 1])
    )
    return out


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


def shift_ass(src_ass: Path, dst_ass: Path, offset_s: float) -> None:
    import re
    def parse_ts(s: str) -> float:
        h, m, sec = s.split(":")
        return int(h) * 3600 + int(m) * 60 + float(sec)
    def fmt_ts(t: float) -> str:
        t = max(0.0, t)
        cs = int(round(t * 100))
        h = cs // 360000
        m = (cs // 6000) % 60
        s = (cs % 6000) / 100.0
        return f"{h}:{m:02d}:{s:05.2f}"
    out_lines = []
    for line in src_ass.read_text().splitlines():
        if line.startswith("Dialogue:"):
            parts = line.split(",", 9)
            t0 = parse_ts(parts[1]) - offset_s
            t1 = parse_ts(parts[2]) - offset_s
            if t1 <= 0.0:
                continue
            parts[1] = fmt_ts(t0)
            parts[2] = fmt_ts(t1)
            out_lines.append(",".join(parts))
        else:
            out_lines.append(line)
    dst_ass.write_text("\n".join(out_lines) + "\n")


_COMP_SHOTS = None
_COMP_CROPS = None
_COMP_BG = None


def _comp_init(shots, crops):
    global _COMP_SHOTS, _COMP_CROPS, _COMP_BG
    _COMP_SHOTS = shots
    _COMP_CROPS = crops
    _COMP_BG = [None if o.get("current_blue") else load_bg_pair(o) for o in OPTIONS]


def _comp_frame_worker(args):
    i, g = args
    s = next(x for x in _COMP_SHOTS if x["n0"] <= g < x["n1"])
    j = g - s["n0"]
    t = g / FPS
    Fp, a = clean_matte(np.load(KEY / "c2_open" / f"f{i:04d}.npy"))
    x, y, cw, ch = _COMP_CROPS[s["id"]][j]
    sc = CW / cw
    is_tight = s.get("size") == "T"
    blue_bg = blue_field(t)
    frames = []
    for bp in _COMP_BG:
        bg = blue_bg if bp is None else (bp[1] if is_tight else bp[0])
        f8 = with_band(u8(place(bg.copy(), Fp, a, sc, -x * sc, DROP - y * sc)), t)
        frames.append(np.ascontiguousarray(f8))
    return i, g, frames


def main():
    n_avail = build_stage1_and_15()
    shots = json.loads((MAIN / "shots.json").read_text())
    crops = json.loads((MAIN / "framing-frames.json").read_text())
    man = json.loads((MAIN / "graphics-manifest.json").read_text())
    local_man = []
    for m in man:
        if m["id"] == "G01":
            m2 = dict(m)
            m2["mov"] = str(MAIN / "G01.mov")
            m2["mask"] = str(MAIN / "G01_mask.mov")
            local_man.append(m2)
    comp_gfx = CM.Compositor(local_man, wh=(CW, CH))
    bg_pairs = [None if o.get("current_blue") else load_bg_pair(o) for o in OPTIONS]

    # Exact verified sync: c2_open[0] == DS-106 film frame 5 (0.166833s, L1=0.00988 vs base.mp4)
    G0 = 5
    OFFSET_S = G0 / FPS
    shifted_ass = MAIN / "captions_shifted.ass"
    shift_ass(MAIN / "captions.ass", shifted_ass, OFFSET_S)

    # Render 6.4s playable clips (192 frames: film frames 5..196 = T1 wide 0:00.17..4:47 + T1b tight 4:47..6:54)
    clip_frames = min(192, n_avail)
    print(f"=== Compositing {clip_frames} frames (film g={G0}..{G0+clip_frames-1}) x {len(OPTIONS)} options with Pool(4) ===", flush=True)
    raw_paths = [REV / f"{o['id']}_raw.mp4" for o in OPTIONS]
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

    stills_map = {o["id"]: {} for o in OPTIONS}
    work_items = [(i, G0 + i) for i in range(clip_frames)]
    with Pool(4, initializer=_comp_init, initargs=(shots, crops)) as pool:
        for i, g, frames in pool.imap(_comp_frame_worker, work_items, chunksize=2):
            for o, f8, pr in zip(OPTIONS, frames, procs):
                pr.stdin.write(f8.tobytes())
                if g == 60:
                    out_jpg = REV / f"{o['id']}_wide.jpg"
                    Image.fromarray(f8).save(out_jpg, "JPEG", quality=93, subsampling=0)
                    stills_map[o["id"]]["wide"] = out_jpg.name
            if (i + 1) % 48 == 0 or i + 1 == clip_frames:
                print(f"  composited {i + 1}/{clip_frames}", flush=True)

    for pr in procs:
        pr.stdin.close()
        assert pr.wait() == 0

    # 2. Render extra stills: 0:20 holding sardine tin (frame 600, T2) + 0:32 G01 glass lower-third (frame 960, T4)
    for tag, g, npy_name in [("tin", 600, "still_tin.npy"), ("gfx", 960, "still_gfx.npy")]:
        s = next(x for x in shots if x["n0"] <= g < x["n1"])
        j = g - s["n0"]
        t = g / FPS
        Fp, a = clean_matte(np.load(KEY / npy_name))
        x, y, cw, ch = crops[s["id"]][j]
        sc = CW / cw
        is_tight = s.get("size") == "T"
        blue_bg = blue_field(t)
        for o, bp in zip(OPTIONS, bg_pairs):
            bg = blue_bg if bp is None else (bp[1] if is_tight else bp[0])
            f8 = u8(place(bg.copy(), Fp, a, sc, -x * sc, DROP - y * sc))
            if tag == "gfx":
                f8 = comp_gfx.apply(f8.copy(), g)
            f8 = with_band(f8, t)
            out_jpg = REV / f"{o['id']}_{tag}.jpg"
            Image.fromarray(f8).save(out_jpg, "JPEG", quality=93, subsampling=0)
            stills_map[o["id"]][tag] = out_jpg.name
        print(f"  wrote {tag} stills (frame {g})", flush=True)

    # 3. Burn shifted exact captions + mux exact-synced approved R2 audio onto each 6.4s clip
    dur = clip_frames / FPS
    results = []
    for o, rp in zip(OPTIONS, raw_paths):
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
        results.append(
            {
                "id": o["id"],
                "title": o["title"],
                "subtitle": o["subtitle"],
                "clip": final_mp4.name,
                "stills": stills_map[o["id"]],
            }
        )

    (REV / "manifest.json").write_text(json.dumps(results, indent=2) + "\n")
    print("\nALL_DS106_BG_LOCAL_DONE", flush=True)


if __name__ == "__main__":
    main()
