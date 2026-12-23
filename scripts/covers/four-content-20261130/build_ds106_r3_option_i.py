#!/usr/bin/env python3
"""Build full 59.43s DS-106 R3 (The Best Protein Snack Costs $2 And Comes In A Can) on idle M2
with Dan's approved Option I moving background (bright blue tiny sardine bait ball, seamless
crossfaded loop across all talking shots with matching 1.14x zoom on tight cuts), exact house
Stage 1 + Stage 1.5 chroma-key (one stretch at a time on M2 fast internal SSD /tmp/ds106_r3),
exact r5warm grade, exact light-wrap, exact framing crops, exact G01-G04 frosted-glass lower-thirds,
exact K1/B1/B3 preserved from R1 composite, updated B2 (A0188) with Dan's reaffirmed 2026-12-06
bottom-centered 'Dramatization - AI-generated animation' disclosure, exact captions.ass, and
exact approved R2 audio mix (round2/main/mix-balanced.wav).
"""
from __future__ import annotations
from pathlib import Path
from multiprocessing import Pool
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import numpy as np
import cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont

REPO = Path("/Users/danielrose/Projects/Claude/Projects/Abs By AI")
R1 = Path("/Volumes/Extreme/_edit_work/DS-106/r1")
REC = R1 / "recipe"
MAIN = R1 / "main"
R2_AUDIO = Path("/Volumes/Extreme/_edit_work/DS-106/round2/main/mix-balanced.wav")
RAW_ROLL = Path("/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/C1908.MP4")
A0188_SRC = Path("/Volumes/Extreme/_asset_library_stage/Abs By AI - Video Asset Library/04 AI-Generated Clips/food-nutrition/A0188_lean-man-eats-sardines-leans-back_16x9_4s.mp4")

TMP = Path("/tmp/ds106_r3")
TMP.mkdir(parents=True, exist_ok=True)
SEGS = TMP / "segs"
SEGS.mkdir(parents=True, exist_ok=True)
OUT_DIR = Path("/Volumes/Extreme/_edit_work/DS-106/round3/review")
OUT_DIR.mkdir(parents=True, exist_ok=True)

PLATE_Q = TMP / "plate_q.npy"
OPTION_I_MP4 = TMP / "pexels_34046687.mp4"
os.environ["KEY_PLATE"] = str(PLATE_Q)

sys.path.insert(0, str(REPO / ".claude/skills/_shared/hyperframes"))
sys.path.insert(0, str(REPO / ".claude/skills/_shared"))
sys.path.insert(0, str(REC))

import composite as CM  # noqa: E402
import keylib  # noqa: E402
import softblue as B  # noqa: E402
import scene_disclosure as SD  # noqa: E402
from grade import LOOKS_DAN  # noqa: E402

FF = str(REPO / "Media/video_edit/bin/ffmpeg.real")
FP = str(REPO / "Media/video_edit/bin/ffprobe")
CM.FF = FF


def _cm_matrix(path: str) -> str:
    if path in CM._MAT:
        return CM._MAT[path]
    r = subprocess.run(
        [FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_space", "-of", "json", path],
        capture_output=True, text=True, check=True,
    )
    st = json.loads(r.stdout or "{}").get("streams") or [{}]
    cs = st[0].get("color_space") or "bt470bg"
    CM._MAT[path] = {"bt709": "bt709", "bt470bg": "bt601", "smpte170m": "bt601"}.get(cs, "bt709")
    return CM._MAT[path]


CM.matrix = _cm_matrix
FONT_MEDIUM = str(REPO / "Media/video_edit/fonts/Poppins-Medium.ttf")

FPS = 30000.0 / 1001.0
CW, CH, DROP = 1080, 1920, 310
PIC_H = CH - DROP  # 1610
Y_GARBAGE = 480
Y_BOTTOM = 3840
SCALE_CACHE = 0.75
OW, OH = int(2160 * SCALE_CACHE), int(round(Y_BOTTOM * SCALE_CACHE))  # 1620 x 2880
MIN_FRAG, EDGE, HAZE = 900, 4, 4.5
WRAP, WRAP_SIG = 0.12, 10
GRADE = LOOKS_DAN["r5warm"]
TITLE = ("PROTEIN SNACK", ["The Best Protein Snack Costs", "$2 And Comes In A Can"])
WORKERS = int(os.environ.get("WORKERS", "6"))


def u8(x: np.ndarray) -> np.ndarray:
    return (np.clip(x, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)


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
    return _FK[k] * (1.0 - u) + _FK[k + 1] * u


def with_band(f8: np.ndarray, t: float) -> np.ndarray:
    fl = blue_field(t)[: DROP + 2]
    col, al = BAND
    top = fl * (1.0 - al) + col * al
    out = f8.copy()
    out[: DROP - 1] = u8(top[: DROP - 1])
    out[DROP - 1 : DROP + 1] = u8(
        top[DROP - 1 : DROP + 1] * al[DROP - 1 : DROP + 1]
        + f8[DROP - 1 : DROP + 1] / 255.0 * (1.0 - al[DROP - 1 : DROP + 1])
    )
    return out


def build_option_i_loop() -> tuple[Path, int]:
    """Precompute Option I seamless 147-frame (4.9s) crossfade loop (wide & 1.14x tight) on /tmp."""
    loop_wide_p = TMP / "opt_i_loop_wide.npy"
    loop_tight_p = TMP / "opt_i_loop_tight.npy"
    N_RAW = 192
    XFADE = 45  # 1.5s crossfade
    L = N_RAW - XFADE  # 147 frames
    if loop_wide_p.exists() and loop_tight_p.exists():
        print(f"Reusing Option I loop ({L} frames)", flush=True)
        return TMP, L

    print(f"Building Option I seamless {L}-frame loop from {OPTION_I_MP4}...", flush=True)
    vf = (
        f"fps=30000/1001,"
        f"scale={CW}:{PIC_H}:force_original_aspect_ratio=increase,"
        f"crop={CW}:{PIC_H},"
        f"format=rgb24"
    )
    p = subprocess.Popen(
        [FF, "-v", "error", "-ss", "4.20", "-i", str(OPTION_I_MP4), "-frames:v", str(N_RAW), "-vf", vf, "-f", "rawvideo", "-"],
        stdout=subprocess.PIPE,
        bufsize=CW * PIC_H * 3,
    )
    fb = CW * PIC_H * 3
    yy, xx = np.mgrid[0:PIC_H, 0:CW].astype(np.float32)
    dx = (xx - CW * 0.5) / (CW * 0.5)
    dy = (yy - PIC_H * 0.45) / (PIC_H * 0.55)
    vig_m = (1.0 - 0.12 * np.clip(dx * dx + dy * dy, 0.0, 2.0) * 0.5)[..., None]

    raw_styled = []
    for _ in range(N_RAW):
        b = p.stdout.read(fb)
        assert len(b) == fb, f"short read at {len(raw_styled)}"
        arr = np.frombuffer(b, np.uint8).reshape(PIC_H, CW, 3).astype(np.float32) / 255.0
        arr = cv2.GaussianBlur(arr, (0, 0), 1.6)
        arr = np.clip(arr * 0.90 * vig_m, 0.0, 1.0)
        raw_styled.append(arr)
    p.wait()

    # Crossfade tail (147..191) smoothly into head (0..44)
    z = 1.14
    cx, cy = CW * 0.5, PIC_H * 0.42
    M = np.array([[z, 0.0, cx - z * cx], [0.0, z, cy - z * cy]], np.float32)

    wide_u8 = np.empty((L, PIC_H, CW, 3), dtype=np.uint8)
    tight_u8 = np.empty((L, PIC_H, CW, 3), dtype=np.uint8)
    for k in range(L):
        if k < L - XFADE:
            f = raw_styled[XFADE + k]
        else:
            j = k - (L - XFADE)
            u = (j + 1) / float(XFADE + 1)
            f = raw_styled[L + j] * (1.0 - u) + raw_styled[j] * u
        wide_u8[k] = u8(f)
        ft = cv2.warpAffine(f, M, (CW, PIC_H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        tight_u8[k] = u8(ft)

    np.save(loop_wide_p, wide_u8)
    np.save(loop_tight_p, tight_u8)
    del raw_styled, wide_u8, tight_u8
    print(f"Saved Option I wide & tight loops ({L} frames each)", flush=True)
    return TMP, L


def _stage1_worker(args):
    i, out_dir, raw_u16_bytes = args
    out_p = Path(out_dir) / f"f{i:04d}.npy"
    if out_p.exists():
        return i
    cv2.setNumThreads(1)
    P = np.frombuffer(raw_u16_bytes, np.uint16).reshape(3840, 2160, 3).astype(np.float32) / 65535.0
    a, Sc = keylib.key(P)
    a[:Y_GARBAGE] = 0
    A = a[..., None]
    Fp = np.clip(P - (1.0 - A) * Sc, 0.0, None) * np.clip(A * 25.0, 0.0, 1.0)
    Fp, _ = keylib.despill(Fp)
    if keylib.TIN is not None and keylib.TIN.any():
        Fp[keylib.TIN] = P[keylib.TIN] * a[keylib.TIN][:, None]
    Fp = np.ascontiguousarray(Fp[:Y_BOTTOM])
    a = np.ascontiguousarray(a[:Y_BOTTOM])
    Fd = cv2.resize(Fp, (OW, OH), interpolation=cv2.INTER_AREA)
    ad = cv2.resize(a, (OW, OH), interpolation=cv2.INTER_AREA)
    np.save(out_p, np.concatenate([Fd, ad[..., None]], -1).astype(np.float16))
    return i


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
    a_new = np.where(far, np.clip((a - 0.15) / 0.85, 0.0, 1.0), a)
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
    Fr = np.clip(cv2.resize(Fc, (tw, th), interpolation=interp), 0.0, None)
    ar = np.clip(cv2.resize(ac, (tw, th), interpolation=interp), 0.0, 1.0)
    G = np.where(ar[..., None] > 0.01, Fr / np.maximum(ar[..., None], 1e-3), 0.0)
    G = GRADE(np.clip(G, 0.0, 1.0))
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
    comp = ga * A + reg * (1.0 - A)
    if wrap:
        sg = max(2.0, wrap_sig * min(1.0, s / 0.87))
        inv = 1.0 - aa
        bb = cv2.GaussianBlur(reg * inv[..., None], (0, 0), sg)
        cover = cv2.GaussianBlur(inv, (0, 0), sg)[..., None]
        wm = wrap * cover * A
        comp = comp * (1.0 - wm) + bb / np.maximum(cover, 1e-3) * wm
    out[Y0:Y1, X0:X1] = comp
    return out


def key_stretch(name: str, t0: float, dur: float) -> Path:
    """Key one stretch of C1908.MP4 using exact Stage 1 + Stage 1.5, returning c2 dir."""
    c1 = TMP / f"c1_{name}"
    c2 = TMP / f"c2_{name}"
    wdir = TMP / f"w_{name}"
    c1.mkdir(parents=True, exist_ok=True)
    c2.mkdir(parents=True, exist_ok=True)
    wdir.mkdir(parents=True, exist_ok=True)

    # Ensure plate_out.npy exists for stage15_temporal.py
    plate_out = wdir / "plate_out.npy"
    if not plate_out.exists():
        q = np.load(PLATE_Q)
        zy, zx = OH / q.shape[0], OW / q.shape[1]
        po = np.stack([ndi.zoom(q[..., c], (zy, zx), order=1) for c in range(3)], -1).astype(np.float32)
        np.save(plate_out, po)

    # Decode exact 4K rgb48le stream ONCE and also downscale to src_u8 in-flight so Stage 1 & Stage 1.5 match 100%
    st0 = time.time()
    vf_4k = "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb48le"
    cmd = [
        FF, "-v", "error", "-ss", f"{t0:.4f}", "-i", str(RAW_ROLL), "-t", f"{dur:.4f}",
        "-vf", vf_4k, "-fps_mode", "passthrough", "-f", "rawvideo", "-",
    ]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=2160 * 3840 * 6)
    fb = 2160 * 3840 * 6
    src_frames_u8 = []

    def gen():
        idx = 0
        while True:
            b = p.stdout.read(fb)
            if len(b) < fb:
                break
            # Build matching u8 1620x2880 frame for stage15_temporal
            u8_4k = (np.frombuffer(b, np.uint16).reshape(3840, 2160, 3) >> 8).astype(np.uint8)
            src_frames_u8.append(cv2.resize(u8_4k, (OW, OH), interpolation=cv2.INTER_AREA))
            yield (idx, str(c1), b)
            idx += 1

    n_frames = 0
    with Pool(WORKERS) as pool:
        for idx in pool.imap(_stage1_worker, gen(), chunksize=1):
            n_frames = max(n_frames, idx + 1)
    p.wait()
    print(f"  [{name}] Stage 1 done: {n_frames} frames in {time.time() - st0:.1f}s", flush=True)

    src_npy = wdir / "src.npy"
    np.save(src_npy, np.stack(src_frames_u8, axis=0))
    del src_frames_u8

    st1 = time.time()
    n15 = min(WORKERS, 6)
    env = dict(os.environ, MIN_N="40", WORKERS=str(n15), KEY_PLATE=str(PLATE_Q))
    subprocess.run(
        ["python3", str(REC / "stage15_temporal.py"), str(c1), str(src_npy), str(c2)],
        env=env,
        check=True,
    )
    print(f"  [{name}] Stage 1.5 done in {time.time() - st1:.1f}s", flush=True)
    shutil.rmtree(c1, ignore_errors=True)
    shutil.rmtree(wdir, ignore_errors=True)
    return c2


def decode_base_frame(g: int) -> np.ndarray:
    """Decode one exact frame g from DS-106/r1/main/base.mp4 for alignment check."""
    raw = subprocess.check_output([
        FF, "-v", "error", "-i", str(MAIN / "base.mp4"),
        "-vf", f"select=eq(n\\,{g}),format=rgb24", "-vsync", "0", "-frames:v", "1", "-f", "rawvideo", "-",
    ])
    return np.frombuffer(raw, np.uint8).reshape(CH, CW, 3).astype(np.float32) / 255.0


def find_exact_offset(c2_dir: Path, shot: dict, edl: dict, crops: dict) -> int:
    """Verify exact frame offset between c2_dir and base.mp4 on the shot's first frame (0-frame drift!)."""
    g = shot["n0"]
    pc = next(p for p in edl["pieces"] if p["id"] == shot["piece"])
    t_roll = pc["start"] + (g - pc["n0"]) / FPS
    k_name, k_t0 = next((n, t0) for n, t0, d in edl["key"]["T"] if t0 - 1e-6 <= t_roll < t0 + d - 3.5 / FPS)
    nominal = int(round((t_roll - k_t0) * FPS))
    base_rgb = decode_base_frame(g)
    x, y, cw, ch = crops[shot["id"]][0]
    sc = CW / cw
    blue0 = blue_field(g / FPS)
    n_c2 = len(list(c2_dir.glob("f*.npy")))
    best_i, best_err = nominal, 1e9
    for cand in range(max(0, nominal - 4), min(n_c2, nominal + 5)):
        Fp, a = clean_matte(np.load(c2_dir / f"f{cand:04d}.npy"))
        comp = place(blue0.copy(), Fp, a, sc, -x * sc, DROP - y * sc)
        err = float(np.abs(comp[450:1200, 260:820] - base_rgb[450:1200, 260:820]).mean())
        if err < best_err:
            best_err, best_i = err, cand
    delta = best_i - nominal
    print(f"  [{shot['id']}] align g={g} ({k_name}): nominal={nominal} -> best={best_i} (delta={delta:+d}, L1={best_err:.4f})", flush=True)
    return delta


def render_talk_shot(shot: dict, seg_path: Path, c2_dir: Path, k_t0: float, delta: int, edl: dict, crops: dict, comp_gfx, loop_w: np.ndarray, loop_t: np.ndarray, loop_len: int):
    if seg_path.exists():
        print(f"  [{shot['id']}] reusing {seg_path.name}", flush=True)
        return
    pc = next(p for p in edl["pieces"] if p["id"] == shot["piece"])
    is_tight = shot.get("size") == "T"
    n0, n1 = shot["n0"], shot["n1"]
    n_c2 = len(list(c2_dir.glob("f*.npy")))

    enc = subprocess.Popen(
        [
            FF, "-nostdin", "-v", "error", "-y",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{CW}x{CH}", "-framerate", "30000/1001", "-i", "-",
            "-an",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "4",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            str(seg_path),
        ],
        stdin=subprocess.PIPE,
    )
    bg_full = np.zeros((CH, CW, 3), np.float32)
    for j, g in enumerate(range(n0, n1)):
        t = g / FPS
        t_roll = pc["start"] + (g - pc["n0"]) / FPS
        idx = int(np.clip(int(round((t_roll - k_t0) * FPS)) + delta, 0, n_c2 - 1))
        Fp, a = clean_matte(np.load(c2_dir / f"f{idx:04d}.npy"))
        x, y, cw, ch = crops[shot["id"]][j]
        sc = CW / cw
        bg_pic = (loop_t if is_tight else loop_w)[g % loop_len].astype(np.float32) / 255.0
        bg_full[DROP:] = bg_pic
        comp_f = place(bg_full.copy(), Fp, a, sc, -x * sc, DROP - y * sc)
        f8 = u8(comp_f)
        if comp_gfx is not None:
            f8 = comp_gfx.apply(f8, g)
        f8 = with_band(f8, t)
        enc.stdin.write(np.ascontiguousarray(f8).tobytes())
    enc.stdin.close()
    assert enc.wait() == 0, f"Encode failed for {shot['id']}"
    print(f"  [{shot['id']}] rendered {n1 - n0} frames -> {seg_path.name}", flush=True)


def render_preserved_shot(shot: dict, seg_path: Path):
    """Extract exact non-talking shot (K1, B1, B3) directly from R1 composite.mp4."""
    if seg_path.exists():
        print(f"  [{shot['id']}] reusing {seg_path.name}", flush=True)
        return
    n0, n1 = shot["n0"], shot["n1"]
    subprocess.run(
        [
            FF, "-nostdin", "-v", "error", "-y",
            "-i", str(MAIN / "composite.mp4"),
            "-vf", f"trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-an",
            "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "4",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            str(seg_path),
        ],
        check=True,
    )
    print(f"  [{shot['id']}] preserved {n1 - n0} frames from R1 composite -> {seg_path.name}", flush=True)


def render_b2_a0188(shot: dict, seg_path: Path):
    """Rebuild B2 (A0188) cleanly with Dan's reaffirmed 2026-12-06 bottom-centered AI disclosure
    ('Dramatization - AI-generated animation', no old top-left AI-GENERATED corner pill!)."""
    if seg_path.exists():
        print(f"  [{shot['id']}] reusing {seg_path.name}", flush=True)
        return
    n0, n1 = shot["n0"], shot["n1"]
    n_out = n1 - n0
    # Decode A0188 square card matching prep_media.py (ss=0.4, crop=1080:1080:420:0, 24fps)
    raw = subprocess.check_output([
        FF, "-v", "error", "-ss", "0.4", "-i", str(A0188_SRC), "-t", "3.8",
        "-vf", "crop=1080:1080:420:0,scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24",
        "-f", "rawvideo", "-",
    ])
    a_frames = np.frombuffer(raw, np.uint8).reshape(-1, 1080, 1080, 3)

    # Render bottom-centered disclosure using exact 2026-12-06 scene_disclosure.py spec
    disc_text = SD.scene_text(motion=True) if hasattr(SD, "scene_text") else "Dramatization - AI-generated animation"
    fs = SD.font_size(CW, CH) if hasattr(SD, "font_size") else 46
    bottom_margin = getattr(SD, "BOTTOM_MARGIN", 0.032)
    font = ImageFont.truetype(FONT_MEDIUM, fs)
    disc_layer = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    draw = ImageDraw.Draw(disc_layer)
    bbox = draw.textbbox((0, 0), disc_text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (CW - tw) // 2
    ty = CH - round(CH * bottom_margin) - th
    # Subtle drop shadow + dark edge + light-gray #C8CDD1 Poppins Medium text
    draw.text((tx, ty + 2), disc_text, font=font, fill=(0, 0, 0, 189), stroke_width=2, stroke_fill=(0, 0, 0, 189))
    draw.text((tx, ty), disc_text, font=font, fill=(0xC8, 0xCD, 0xD1, 255), stroke_width=2, stroke_fill=(0, 0, 0, 210))
    da = np.asarray(disc_layer).astype(np.float32) / 255.0
    d_rgb, d_a = da[..., :3], da[..., 3:4]

    enc = subprocess.Popen(
        [
            FF, "-nostdin", "-v", "error", "-y",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{CW}x{CH}", "-framerate", "30000/1001", "-i", "-",
            "-an",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "4",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            str(seg_path),
        ],
        stdin=subprocess.PIPE,
    )
    for j, g in enumerate(range(n0, n1)):
        t = g / FPS
        k = min(j, len(a_frames) - 1)
        out = blue_field(t).copy()
        out[DROP + 10 : DROP + 10 + 1080] = a_frames[k].astype(np.float32) / 255.0
        out = out * (1.0 - d_a) + d_rgb * d_a
        f8 = with_band(u8(out), t)
        enc.stdin.write(np.ascontiguousarray(f8).tobytes())
    enc.stdin.close()
    assert enc.wait() == 0, "Encode failed for B2 A0188"
    print(f"  [{shot['id']}] rebuilt {n_out} frames with bottom-centered '{disc_text}' -> {seg_path.name}", flush=True)


def main():
    t_start = time.time()
    edl = json.loads((MAIN / "edl.json").read_text())
    shots = json.loads((MAIN / "shots.json").read_text())
    crops = json.loads((MAIN / "framing-frames.json").read_text())
    man = json.loads((MAIN / "graphics-manifest.json").read_text())
    comp_gfx = CM.Compositor(man, wh=(CW, CH)) if man else None
    total_frames = edl["total_frames"]

    # 1. Build Option I seamless 147-frame moving loop
    _, loop_len = build_option_i_loop()
    loop_w = np.load(TMP / "opt_i_loop_wide.npy", mmap_mode="r")
    loop_t = np.load(TMP / "opt_i_loop_tight.npy", mmap_mode="r")

    # Map each talking shot to its key stretch in edl['key']['T']
    stretch_shots: dict[str, list[tuple[int, dict]]] = {name: [] for name, _, _ in edl["key"]["T"]}
    stretch_meta = {name: (t0, dur) for name, t0, dur in edl["key"]["T"]}
    seg_paths = []
    for idx, s in enumerate(shots):
        sp = SEGS / f"seg_{idx:02d}_{s['id']}.mp4"
        seg_paths.append((idx, s, sp))
        if s["kind"] == "talk":
            pc = next(p for p in edl["pieces"] if p["id"] == s["piece"])
            t_roll = pc["start"] + (s["n0"] - pc["n0"]) / FPS
            k_name = next(n for n, t0, d in edl["key"]["T"] if t0 - 1e-6 <= t_roll < t0 + d - 3.5 / FPS)
            stretch_shots[k_name].append((idx, s))

    # 2. Render non-talking shots first (instant!)
    print("\n=== Rendering non-talking shots (K1, B1, B2 with new disclosure, B3) ===", flush=True)
    for idx, s, sp in seg_paths:
        if s["kind"] == "talk":
            continue
        if s["id"] == "B2":
            render_b2_a0188(s, sp)
        else:
            render_preserved_shot(s, sp)

    # 3. Key & render each talking stretch one at a time, cleaning cache right after!
    for k_name, (k_t0, k_dur) in stretch_meta.items():
        s_list = stretch_shots[k_name]
        if all((SEGS / f"seg_{idx:02d}_{s['id']}.mp4").exists() for idx, s in s_list):
            print(f"\n=== Stretch {k_name}: all segments already rendered ===", flush=True)
            continue
        print(f"\n=== Stretch {k_name} (t0={k_t0}, dur={k_dur}, shots={[s['id'] for _, s in s_list]}) ===", flush=True)
        c2_dir = key_stretch(k_name, k_t0, k_dur)
        # Verify exact frame alignment against R1 base.mp4 on first shot of this stretch
        delta = find_exact_offset(c2_dir, s_list[0][1], edl, crops)
        for idx, s in s_list:
            sp = SEGS / f"seg_{idx:02d}_{s['id']}.mp4"
            render_talk_shot(s, sp, c2_dir, k_t0, delta, edl, crops, comp_gfx, loop_w, loop_t, loop_len)
        shutil.rmtree(c2_dir, ignore_errors=True)
        print(f"  [{k_name}] cleaned temp matte cache", flush=True)

    # 4. Concatenate all 14 segments into composite_r3.mp4 and verify exact 1781 frame count
    print("\n=== Concatenating all 14 segments ===", flush=True)
    lst = TMP / "concat.txt"
    lst.write_text("".join(f"file '{sp}'\n" for _, _, sp in seg_paths))
    comp_mp4 = TMP / "composite_r3.mp4"
    subprocess.run(
        [FF, "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(comp_mp4)],
        check=True,
    )
    nb = int(subprocess.check_output([
        FP, "-v", "error", "-count_packets", "-select_streams", "v:0",
        "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(comp_mp4),
    ], text=True).strip())
    assert nb == total_frames, f"Frame count mismatch: {nb} vs {total_frames}"
    print(f"Concatenated composite_r3.mp4: {nb}/{total_frames} frames OK", flush=True)

    # 5. Burn exact captions.ass + mux Dan's exact approved R2 audio mix
    master = OUT_DIR / "Protein Snack Can SFC R3.mp4"
    subprocess.run(
        [
            FF, "-nostdin", "-v", "error", "-y",
            "-i", str(comp_mp4), "-i", str(R2_AUDIO),
            "-map", "0:v:0", "-map", "1:a:0",
            "-vf", f"ass='{MAIN}/captions.ass'",
            "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-threads", "6",
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
            "-frames:v", str(total_frames),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-movflags", "+faststart",
            str(master),
        ],
        check=True,
    )

    # 6. Write full 30-cue SRT + 20-frame visual QC sheet
    def secs(x):
        h, m, s_ = x.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s_)

    def stamp(x):
        ms = round(x * 1000)
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"

    cues = []
    for line in (MAIN / "captions.ass").read_text().splitlines():
        if line.startswith("Dialogue:"):
            f_ = line.split(",", 9)
            cues.append((secs(f_[1]), secs(f_[2]), re.sub(r"\{[^}]*\}", "", f_[9])))
    srt_p = OUT_DIR / "Protein Snack Can SFC R3.srt"
    srt_p.write_text("".join(f"{i+1}\n{stamp(a)} --> {stamp(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(cues)))

    qc_sheet = OUT_DIR / "qc_sheet_20frames.jpg"
    subprocess.run(
        [FF, "-v", "error", "-y", "-i", str(master), "-vf", "fps=1/3,scale=360:-2,tile=5x4", "-frames:v", "1", str(qc_sheet)],
        check=True,
    )
    # Also grab clean full-res frames at A0188 (28.0s), G01 (32.0s), G03 (51.0s), and ending (58.0s)
    for tag, ts in [("a0188", "28.0"), ("g01", "32.0"), ("g03", "51.0"), ("end", "58.0")]:
        subprocess.run([FF, "-v", "error", "-y", "-ss", ts, "-i", str(master), "-frames:v", "1", "-q:v", "2", str(OUT_DIR / f"qc_{tag}.jpg")], check=True)

    sha = hashlib.sha256(master.read_bytes()).hexdigest()
    meta = {
        "master": str(master),
        "bytes": master.stat().st_size,
        "sha256": sha,
        "frames": total_frames,
        "srt": str(srt_p),
        "srt_cues": len(cues),
        "background": "Option I - Bright Blue Tiny Sardine Bait Ball (pexels_34046687.mp4, 147-frame seamless crossfade loop)",
        "audio": str(R2_AUDIO),
        "elapsed_min": round((time.time() - t_start) / 60.0, 2),
    }
    (OUT_DIR / "BUILD_META.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(f"\nDS106_R3_OPTION_I_DONE sha256={sha} bytes={master.stat().st_size} elapsed={meta['elapsed_min']}min", flush=True)


if __name__ == "__main__":
    main()
