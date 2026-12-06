#!/usr/bin/env python3
"""SL-29 Celebrity Ozempic Shorts (1, 2 & 3): 8-option blind cover builder per Short.

Per standing rules:
- Blind 8-option mix per Short: 5 Codex (A, B, C, D, E) + 3 native Antigravity (G1, G2, G3).
- Reaction-video cover rule (Dan, 2026-11-16): 5 of 8 designs per Short (A, B, E, G1, G2)
  are simulated reaction screenshots using AUTHENTIC celebrity source pixels in the background
  (Amy Schumer / Sharon Osbourne / Oprah Winfrey from RO-24 source clips & photos) and
  varied Dan reaction poses cleanly extracted in the foreground, both faces clear of the title
  and clear of each other.
- Real-photo slot (C): unaltered original real studio cutout pixels over a generated topic
  background, marked comparison_eligible=False for blind.py.
- Topic-acting AI Dan slots (D, G3): Dan's Oct 27 bottom-title layout (larger picture, no
  eyebrow pill, huge 3-line bottom headline, clear abs and headroom).
- Title capitalization (Dan, 2026-10-28): First letter of every word capitalized.
- Paired Instagram (safe inside y=240..1620 for 3:4 grid crop) and YouTube Shorts (full 1080x1920).
"""
from pathlib import Path
import hashlib
import json
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup")
S = W / "sources"
REFS = W / "refs"
CUTS = W / "cutouts"
O = W / "review-pack"
OUT = O / "designs"
CUTOUT_BIN = W / "cutout"

for d in (CUTS, O, OUT):
    d.mkdir(parents=True, exist_ok=True)

SUP = "/System/Library/Fonts/Supplemental/"
FONTS = {
    "din": (SUP + "DIN Condensed Bold.ttf", 0),
    "impact": (SUP + "Impact.ttf", 0),
    "serif": (SUP + "Georgia Bold.ttf", 0),
    "heavy": ("/System/Library/Fonts/Avenir Next Condensed.ttc", 8),
}
SIZE = (1080, 1920)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_font(name: str, size: int) -> ImageFont.FreeTypeFont:
    p, idx = FONTS[name]
    return ImageFont.truetype(p, size, index=idx)


def fit_font(s: str, name: str, cap: int, max_width: int) -> ImageFont.FreeTypeFont:
    for n in range(cap, 24, -1):
        f = load_font(name, n)
        bb = f.getbbox(s)
        if (bb[2] - bb[0]) <= max_width:
            return f
    raise ValueError(f"Could not fit {s!r} into {max_width}px")


def draw_text(
    im: Image.Image,
    mask: Image.Image,
    s: str,
    name: str,
    cap: int,
    x: int,
    y: int,
    width: int = 960,
    color: str = "#ffffff",
    anchor: str = "mt",
    stroke: int = 0,
    stroke_fill: str = "#07101a",
):
    f = fit_font(s, name, cap, width)
    d = ImageDraw.Draw(im)
    m = ImageDraw.Draw(mask)
    d.text((x, y), s, font=f, fill=color, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)
    m.text((x, y), s, font=f, fill=255, anchor=anchor, stroke_width=stroke, stroke_fill=255)
    bb = d.textbbox((x, y), s, font=f, anchor=anchor, stroke_width=stroke)
    return {"text": s, "box": [int(v) for v in bb], "font": name, "size": f.size}


def draw_pill_text(
    im: Image.Image,
    mask: Image.Image,
    s: str,
    name: str,
    cap: int,
    cx: int,
    y: int,
    bg_color: str,
    fg_color: str,
    width: int = 940,
    pad_x: int = 30,
    pad_y: int = 12,
):
    f = fit_font(s, name, cap, width - 2 * pad_x)
    d = ImageDraw.Draw(im)
    m = ImageDraw.Draw(mask)
    tb = d.textbbox((cx, y + pad_y), s, font=f, anchor="mt")
    rx0 = max(36, tb[0] - pad_x)
    ry0 = tb[1] - pad_y
    rx1 = min(1044, tb[2] + pad_x)
    ry1 = tb[3] + pad_y
    d.rectangle((rx0, ry0, rx1, ry1), fill=bg_color)
    d.text((cx, y + pad_y), s, font=f, fill=fg_color, anchor="mt")
    m.rectangle((rx0, ry0, rx1, ry1), fill=255)
    return {"text": s, "box": [int(rx0), int(ry0), int(rx1), int(ry1)], "font": name, "size": f.size}


def ramp(im: Image.Image, y0: int, y1: int, alpha: int = 245, bottom: bool = False, col=(4, 9, 17)):
    ar = np.zeros((1920, 1080, 4), dtype=np.uint8)
    ar[:, :, :3] = col
    ys = np.arange(1920, dtype=np.float32)
    t = (ys - y0) / max(1, (y1 - y0)) if bottom else (y1 - ys) / max(1, (y1 - y0))
    a = np.clip(t, 0.0, 1.0) * alpha
    ar[:, :, 3] = a[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(ar))


def load_raw(k: str) -> Image.Image:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = S / f"{k}{ext}"
        if p.exists():
            return Image.open(p).convert("RGB")
    raise FileNotFoundError(f"Missing source plate for {k} in {S}")


def extract_dan_cutout(src_key: str) -> Image.Image:
    """Run macOS Vision foreground segmentation once, contract 2px to kill gray halo, crop tight."""
    out_cut = CUTS / f"{src_key}_cut.png"
    src_path = None
    for ext in (".png", ".jpg", ".jpeg"):
        p = S / f"{src_key}{ext}"
        if p.exists():
            src_path = p
            break
    if not src_path:
        raise FileNotFoundError(f"Missing reaction Dan source {src_key} in {S}")
    if not out_cut.exists() or out_cut.stat().st_mtime < src_path.stat().st_mtime:
        subprocess.run([str(CUTOUT_BIN), str(src_path), str(out_cut)], check=True, capture_output=True)
    im = Image.open(out_cut).convert("RGBA")
    a = im.getchannel("A")
    a = a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    im.putalpha(a)
    bbox = a.point(lambda v: 255 if v > 16 else 0).getbbox()
    if bbox:
        im = im.crop(bbox)
    return im


def load_real_cutout(rel_path: str) -> Image.Image:
    cut_path = ROOT / rel_path
    real_cut_orig = Image.open(cut_path).convert("RGBA")
    bbox = real_cut_orig.getchannel("A").getbbox()
    return real_cut_orig.crop(bbox)


def paste_cutout_with_keyline(
    canvas: Image.Image,
    cut: Image.Image,
    x: int,
    y: int,
    target_w: int,
    keyline: int = 11,
    key_col=(255, 255, 255, 255),
    shadow: bool = True,
    fade_bottom_px: int = 0,
):
    """Resize cutout to target_w, add drop shadow + clean white keyline (NO white stripe on flat cut bottom), composite."""
    target_h = int(cut.height * target_w / max(1, cut.width))
    c = cut.resize((target_w, target_h), Image.Resampling.LANCZOS)
    pad = max(keyline + 14, 28)
    padded = Image.new("RGBA", (c.width + 2 * pad, c.height + 2 * pad), (0, 0, 0, 0))
    padded.paste(c, (pad, pad))

    # Build keyline mask WITHOUT wrapping white under the flat bottom edge of the torso/laptop
    a_np = np.array(padded.getchannel("A"), dtype=np.uint8)
    bot_row = pad + c.height - 1
    ext_np = a_np.copy()
    if bot_row < ext_np.shape[0] - 1:
        ext_np[bot_row:, :] = a_np[bot_row : bot_row + 1, :]
    ext_a = Image.fromarray(ext_np)

    # Optional smooth fade along bottom edge so IG 9:16 never shows a hard floating torso cutoff
    fade_mult = np.ones((padded.height, 1), dtype=np.float32)
    if fade_bottom_px > 0:
        y_start = max(pad, bot_row - fade_bottom_px)
        for yy in range(y_start, padded.height):
            fade_mult[yy, 0] = max(0.0, 1.0 - (yy - y_start) / max(1.0, (bot_row - y_start)))
    fade_mult[bot_row + 1 :, 0] = 0.0

    if shadow:
        sh_a = ext_a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14))
        sh_np = (np.array(sh_a, dtype=np.float32) * fade_mult * 0.62).clip(0, 255).astype(np.uint8)
        sh = Image.new("RGBA", padded.size, (0, 0, 0, 255))
        sh.putalpha(Image.fromarray(sh_np))
        canvas.alpha_composite(sh, (x - pad, y - pad + 8))

    if keyline > 0:
        kl_a = ext_a.filter(ImageFilter.MaxFilter(keyline if keyline % 2 == 1 else keyline + 1))
        kl_np = (np.array(kl_a, dtype=np.float32) * fade_mult).clip(0, 255).astype(np.uint8)
        kl = Image.new("RGBA", padded.size, key_col)
        kl.putalpha(Image.fromarray(kl_np))
        canvas.alpha_composite(kl, (x - pad, y - pad))

    fg_np = np.array(padded, dtype=np.float32)
    fg_np[:, :, 3] = (fg_np[:, :, 3] * fade_mult).clip(0, 255)
    canvas.alpha_composite(Image.fromarray(fg_np.astype(np.uint8)), (x - pad, y - pad))
    return (x, y, x + target_w, y + target_h)


def make_celeb_full(ref_name: str, box_h: int, centering=(0.5, 0.20), crop_frac=None) -> Image.Image:
    im = Image.open(REFS / ref_name).convert("RGB")
    if crop_frac:
        w, h = im.size
        x0, y0, x1, y1 = crop_frac
        im = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    return ImageOps.fit(im, (1080, box_h), method=Image.Resampling.LANCZOS, centering=centering).convert("RGBA")


def make_celeb_split(left_ref: str, right_ref: str, box_h: int, c_left=(0.5, 0.14), c_right=(0.5, 0.14), crop_left=None, crop_right=None) -> Image.Image:
    half_w = 536
    srcL = Image.open(REFS / left_ref).convert("RGB")
    if crop_left:
        w, h = srcL.size; x0, y0, x1, y1 = crop_left
        srcL = srcL.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    srcR = Image.open(REFS / right_ref).convert("RGB")
    if crop_right:
        w, h = srcR.size; x0, y0, x1, y1 = crop_right
        srcR = srcR.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    imL = ImageOps.fit(srcL, (half_w, box_h), method=Image.Resampling.LANCZOS, centering=c_left)
    imR = ImageOps.fit(srcR, (half_w, box_h), method=Image.Resampling.LANCZOS, centering=c_right)
    out = Image.new("RGBA", (1080, box_h), (255, 255, 255, 255))
    out.paste(imL, (0, 0))
    out.paste(imR, (half_w + 8, 0))
    return out


def crop_frac_and_fit(im: Image.Image, y0_frac: float, y1_frac: float, target_size, cx: float = 0.5, cy: float = 0.5) -> Image.Image:
    w, h = im.size
    sub = im.crop((0, int(h * y0_frac), w, int(h * y1_frac)))
    return ImageOps.fit(sub, target_size, method=Image.Resampling.LANCZOS, centering=(cx, cy)).convert("RGBA")


def build_short(short_key: str, cfg: dict):
    records = []
    L1, L2 = cfg["top2"]
    B1, B2, B3 = cfg["bot3"]
    real_cut_tight = load_real_cutout(cfg["cutout"])
    designs = ["A", "B", "C", "D", "E", "G1", "G2", "G3"]

    for k in designs:
        for platform in ("instagram", "youtube"):
            ig = platform == "instagram"
            t = 258 if ig else 94
            mask = Image.new("L", SIZE, 0)
            boxes = []

            if k == "A":
                # REACTION #1 (Codex): Yellow top band + DIN Condensed black & red + authentic celebrity full bleed + shirtless Dan bottom-left
                band_top = 242 if ig else 0
                band_bottom = 568 if ig else 424
                celeb_h = 1920 - band_bottom
                im = Image.new("RGBA", SIZE, (10, 14, 22, 255))
                bg = make_celeb_full(cfg["celeb_A"], celeb_h, centering=cfg["celeb_A_center"], crop_frac=cfg.get("celeb_A_crop"))
                im.alpha_composite(bg, (0, band_bottom))
                ramp(im, 1520 if ig else 1640, 1920, alpha=215, bottom=True, col=(6, 10, 18))
                dan_cut = extract_dan_cutout(f"{short_key}_A_dan")
                dan_w = 570 if ig else 640
                dan_h = int(dan_cut.height * dan_w / max(1, dan_cut.width))
                dan_y = (1760 - dan_h) if ig else (1925 - dan_h)
                dan_y = max(band_bottom + 430 if ig else band_bottom + 540, dan_y)
                paste_cutout_with_keyline(im, dan_cut, -14, dan_y, dan_w, keyline=11, fade_bottom_px=75 if ig else 0)
                ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#ffdc00")
                if ig:
                    boxes.append(draw_text(im, mask, L1, "din", 156, 540, band_top + 24, width=990, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "din", 156, 540, band_top + 170, width=990, color="#b91f26"))
                else:
                    boxes.append(draw_text(im, mask, L1, "din", 162, 540, 74, width=990, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "din", 162, 540, 224, width=990, color="#b91f26"))

            elif k == "B":
                # REACTION #2 (Codex): Dark navy top header + cyan accent bar + authentic celebrity split below header + tank-top Dan bottom-right
                header_bot = 572 if ig else 412
                im = Image.new("RGBA", SIZE, (7, 15, 28, 255))
                if cfg.get("celeb_B_split"):
                    lref, rref = cfg["celeb_B_split"]
                    bg = make_celeb_split(lref, rref, 1920 - header_bot, cfg["celeb_B_cL"], cfg["celeb_B_cR"], cfg.get("celeb_B_cropL"), cfg.get("celeb_B_cropR"))
                else:
                    bg = make_celeb_full(cfg["celeb_B"], 1920 - header_bot, centering=cfg["celeb_B_center"], crop_frac=cfg.get("celeb_B_crop"))
                im.alpha_composite(bg, (0, header_bot))
                # Soft feather just at top of celebrity strip into navy header (clear of celebrity faces!)
                ramp(im, header_bot - 20, header_bot + 55, alpha=220, col=(7, 15, 28))
                ramp(im, 1540 if ig else 1660, 1920, alpha=215, bottom=True, col=(7, 15, 28))
                dan_cut = extract_dan_cutout(f"{short_key}_B_dan")
                dan_w = 560 if ig else 620
                dan_h = int(dan_cut.height * dan_w / max(1, dan_cut.width))
                dan_y = (1770 - dan_h) if ig else (1925 - dan_h)
                dan_y = max(header_bot + 420 if ig else header_bot + 540, dan_y)
                paste_cutout_with_keyline(im, dan_cut, 1080 - dan_w + 18, dan_y, dan_w, keyline=11, fade_bottom_px=75 if ig else 0)
                ImageDraw.Draw(im).rectangle((54, t - 2, 68, t + 286), fill="#42c8f2")
                boxes.append(draw_text(im, mask, L1, "din", 148, 94, t + 4, width=930, anchor="lt", color="#ffffff", stroke=2))
                boxes.append(draw_text(im, mask, L2, "din", 148, 94, t + 148, width=930, anchor="lt", color="#55d4f9", stroke=2))

            elif k == "C":
                # REAL PHOTO SLOT (Codex topic bg + UNALTERED real studio Dan cutout, comparison_eligible=False)
                raw_bg = load_raw(f"{short_key}_Cbg")
                im = crop_frac_and_fit(raw_bg, 0.02 if ig else 0.08, 1.0, SIZE, cy=0.5)
                cut = real_cut_tight.copy()
                target_h = 1310 if ig else 1450
                target_w = int(cut.width * target_h / cut.height)
                if target_w > 900:
                    target_w = 900
                    target_h = int(cut.height * target_w / cut.width)
                cut = cut.resize((target_w, target_h), Image.Resampling.LANCZOS)
                alpha_ch = cut.getchannel("A")
                outline = alpha_ch.filter(ImageFilter.MaxFilter(15))
                ol = Image.new("RGBA", cut.size, (255, 255, 255, 255))
                ol.putalpha(outline)
                cx = (1080 - cut.width) // 2 + 12
                cy = 1920 - cut.height
                im.alpha_composite(ol, (cx, cy))
                im.alpha_composite(cut, (cx, cy))
                ramp(im, t - 40, t + 345, alpha=242, col=(7, 11, 18))
                ImageDraw.Draw(im).rectangle((54, t - 4, 70, t + 286), fill="#ec3e3a")
                boxes.append(draw_text(im, mask, L1, "heavy", 126, 96, t + 8, width=930, anchor="lt", color="#ffffff", stroke=2))
                boxes.append(draw_text(im, mask, L2, "heavy", 126, 96, t + 146, width=930, anchor="lt", color="#ffd836", stroke=2))

            elif k == "D":
                # TOPIC-ACTING #1 (Codex): Dan's Oct 27 big 3-line bottom title (larger picture, NO eyebrow pill, abs 100% clear above text)
                raw = load_raw(f"{short_key}_D")
                if ig:
                    # Keep generous headroom inside y>=240 while keeping abs completely clear above y=1240!
                    p_ig = crop_frac_and_fit(raw, 0.02, 0.86, (1080, 1580), cy=0.22)
                    top_pad = p_ig.crop((0, 0, 1080, 140)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
                    im = Image.new("RGBA", SIZE, (6, 10, 16, 255))
                    im.alpha_composite(top_pad, (0, 0))
                    im.alpha_composite(p_ig, (0, 110))
                    ramp(im, 0, 230, alpha=130, col=(6, 10, 16))
                else:
                    im = crop_frac_and_fit(raw, 0.0, 0.90, SIZE, cy=0.22)
                y = 1236 if ig else 1380
                ramp(im, y - 150, y + 35, alpha=250, bottom=True, col=(6, 10, 16))
                s_scale = 0.85 if ig else 1.0
                boxes.append(draw_text(im, mask, B1, "heavy", int(146 * s_scale), 540, y, width=970, color="#ffffff", stroke=3))
                boxes.append(draw_text(im, mask, B2, "heavy", int(152 * s_scale), 540, y + int(132 * s_scale), width=970, color="#55d4f9", stroke=3))
                boxes.append(draw_text(im, mask, B3, "heavy", int(146 * s_scale), 540, y + int(268 * s_scale), width=970, color="#ffffff", stroke=3))

            elif k == "E":
                # REACTION #3 (Codex): Stacked yellow/red headline boxes + framed clean celebrity reaction card + Dan at laptop foreground
                im = Image.new("RGBA", SIZE, (8, 22, 42, 255))
                raw_e = Image.open(REFS / cfg["celeb_E"]).convert("RGB")
                if cfg.get("celeb_E_crop"):
                    ew, eh = raw_e.size
                    x0, y0, x1, y1 = cfg["celeb_E_crop"]
                    raw_e = raw_e.crop((int(ew * x0), int(eh * y0), int(ew * x1), int(eh * y1)))
                glow = ImageOps.fit(raw_e, SIZE, method=Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(36))
                im = Image.blend(im.convert("RGB"), glow, 0.28).convert("RGBA")
                card_top = 584 if ig else 442
                card_h = 680 if ig else 830
                card_w = 980
                card_x = (1080 - card_w) // 2
                ImageDraw.Draw(im).rounded_rectangle((card_x - 8, card_top - 8, card_x + card_w + 8, card_top + card_h + 8), radius=24, fill="#42c8f2")
                c_img = ImageOps.fit(raw_e, (card_w, card_h), method=Image.Resampling.LANCZOS, centering=cfg["celeb_E_center"])
                im.paste(c_img, (card_x, card_top))
                ramp(im, 1520 if ig else 1680, 1920, alpha=210, bottom=True, col=(6, 14, 28))
                dan_cut = extract_dan_cutout(f"{short_key}_E_dan")
                dan_w = 640 if ig else 710
                dan_h = int(dan_cut.height * dan_w / max(1, dan_cut.width))
                dan_y = (1755 - dan_h) if ig else (1925 - dan_h)
                dan_y = max(card_top + int(card_h * 0.45), dan_y)
                paste_cutout_with_keyline(im, dan_cut, 16, dan_y, dan_w, keyline=9, fade_bottom_px=55 if ig else 0)
                boxes.append(draw_pill_text(im, mask, L1, "din", 134, 540, t + 4, "#ffdc00", "#111418", width=980, pad_x=28, pad_y=12))
                boxes.append(draw_pill_text(im, mask, L2, "din", 134, 540, t + 156, "#d61820", "#ffffff", width=980, pad_x=32, pad_y=12))

            elif k == "G1":
                # REACTION #4 (Antigravity): Yellow top band + Impact black & red + authentic celebrity full bleed + shirtless Dan bottom-left
                band_top = 242 if ig else 0
                band_bottom = 568 if ig else 424
                celeb_h = 1920 - band_bottom
                im = Image.new("RGBA", SIZE, (10, 14, 22, 255))
                bg = make_celeb_full(cfg["celeb_G1"], celeb_h, centering=cfg["celeb_G1_center"], crop_frac=cfg.get("celeb_G1_crop"))
                im.alpha_composite(bg, (0, band_bottom))
                ramp(im, 1520 if ig else 1640, 1920, alpha=215, bottom=True, col=(6, 10, 18))
                dan_cut = extract_dan_cutout(f"{short_key}_G1_dan")
                dan_w = 540 if ig else 610
                dan_h = int(dan_cut.height * dan_w / max(1, dan_cut.width))
                dan_y = (1765 - dan_h) if ig else (1925 - dan_h)
                dan_y = max(band_bottom + 460 if ig else band_bottom + 560, dan_y)
                paste_cutout_with_keyline(im, dan_cut, -18, dan_y, dan_w, keyline=11, fade_bottom_px=75 if ig else 0)
                ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#ffdc00")
                if ig:
                    boxes.append(draw_text(im, mask, L1, "impact", 112, 540, band_top + 28, width=985, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "impact", 114, 540, band_top + 168, width=985, color="#b91f26"))
                else:
                    boxes.append(draw_text(im, mask, L1, "impact", 116, 540, 76, width=985, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "impact", 118, 540, 222, width=985, color="#b91f26"))

            elif k == "G2":
                # REACTION #5 (Antigravity): Cobalt blue top header bar + authentic celebrity frame/split + tank-top Dan bottom-right
                band_top = 242 if ig else 0
                band_bottom = 568 if ig else 424
                im = Image.new("RGBA", SIZE, (8, 22, 46, 255))
                if cfg.get("celeb_G2_split"):
                    lref, rref = cfg["celeb_G2_split"]
                    bg = make_celeb_split(lref, rref, 1920 - band_bottom, cfg["celeb_G2_cL"], cfg["celeb_G2_cR"])
                else:
                    bg = make_celeb_full(cfg["celeb_G2"], 1920 - band_bottom, centering=cfg["celeb_G2_center"], crop_frac=cfg.get("celeb_G2_crop"))
                im.alpha_composite(bg, (0, band_bottom))
                ramp(im, 1520 if ig else 1640, 1920, alpha=215, bottom=True, col=(6, 14, 28))
                dan_cut = extract_dan_cutout(f"{short_key}_G2_dan")
                dan_w = 550 if ig else 615
                dan_h = int(dan_cut.height * dan_w / max(1, dan_cut.width))
                dan_y = (1770 - dan_h) if ig else (1925 - dan_h)
                dan_y = max(band_bottom + 430 if ig else band_bottom + 540, dan_y)
                paste_cutout_with_keyline(im, dan_cut, 1080 - dan_w + 18, dan_y, dan_w, keyline=11, fade_bottom_px=75 if ig else 0)
                ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#133ea8")
                if ig:
                    boxes.append(draw_text(im, mask, L1, "impact", 112, 540, band_top + 28, width=980, color="#ffffff"))
                    boxes.append(draw_text(im, mask, L2, "impact", 114, 540, band_top + 168, width=980, color="#ffe047"))
                else:
                    boxes.append(draw_text(im, mask, L1, "impact", 116, 540, 74, width=980, color="#ffffff"))
                    boxes.append(draw_text(im, mask, L2, "impact", 118, 540, 218, width=980, color="#ffe047"))

            elif k == "G3":
                # TOPIC-ACTING #2 (Antigravity): Big 3-line bottom title (Impact white / gold / white, NO eyebrow pill, abs 100% clear)
                raw = load_raw(f"{short_key}_G3")
                if ig:
                    p_ig = crop_frac_and_fit(raw, 0.02, 0.86, (1080, 1580), cy=0.22)
                    top_pad = p_ig.crop((0, 0, 1080, 140)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
                    im = Image.new("RGBA", SIZE, (6, 9, 14, 255))
                    im.alpha_composite(top_pad, (0, 0))
                    im.alpha_composite(p_ig, (0, 110))
                    ramp(im, 0, 230, alpha=130, col=(6, 9, 14))
                else:
                    im = crop_frac_and_fit(raw, 0.0, 0.90, SIZE, cy=0.22)
                y = 1242 if ig else 1380
                ramp(im, y - 140, y + 35, alpha=250, bottom=True, col=(6, 9, 14))
                s_scale = 0.85 if ig else 1.0
                boxes.append(draw_text(im, mask, B1, "impact", int(132 * s_scale), 540, y, width=970, color="#ffffff", stroke=4))
                boxes.append(draw_text(im, mask, B2, "impact", int(136 * s_scale), 540, y + int(130 * s_scale), width=970, color="#ffd836", stroke=4))
                boxes.append(draw_text(im, mask, B3, "impact", int(132 * s_scale), 540, y + int(264 * s_scale), width=970, color="#ffffff", stroke=4))

            # Geometry assertions enforced in code
            min_y = min(b["box"][1] for b in boxes)
            max_y = max(b["box"][3] for b in boxes)
            min_x = min(b["box"][0] for b in boxes)
            max_x = max(b["box"][2] for b in boxes)
            assert min_x >= 35 and max_x <= 1045, f"{short_key}-{k} {platform} horizontal overflow: {min_x}..{max_x}"
            if ig:
                assert min_y >= 240 and max_y <= 1620, f"{short_key}-{k} IG vertical out of 240..1620: {min_y}..{max_y}"
            else:
                assert min_y >= 68 and max_y <= 1850, f"{short_key}-{k} YT vertical out of 68..1850: {min_y}..{max_y}"

            out_png = OUT / f"{short_key}-{k}-{platform}.png"
            rgb = im.convert("RGB")
            rgb.save(out_png)
            mask.save(OUT / f"{short_key}-{k}-{platform}.mask.png")
            out_jpg = out_png.with_suffix(".jpg")
            rgb.save(out_jpg, quality=93, subsampling=0)
            assert out_jpg.stat().st_size < 2_000_000, f"{out_jpg} exceeds 2MB"

            records.append(
                {
                    "short": short_key,
                    "design": k,
                    "platform": platform,
                    "path": str(out_png),
                    "jpg_path": str(out_jpg),
                    "sha256": sha256_file(out_png),
                    "jpg_sha256": sha256_file(out_jpg),
                    "bytes": out_png.stat().st_size,
                    "jpg_bytes": out_jpg.stat().st_size,
                    "text_boxes": boxes,
                    "source": "google" if k.startswith("G") else "codex",
                    "comparison_eligible": k != "C",
                    "real_person_pixels_preserved": k == "C",
                    "is_reaction_design": k in ("A", "B", "E", "G1", "G2"),
                }
            )

    # Editor-only visual QC contact sheets (internal only, never shown to Dan)
    for platform in ("instagram", "youtube"):
        sheet = Image.new("RGB", (2160, 1040), "#101824")
        d = ImageDraw.Draw(sheet)
        for i, k in enumerate(designs):
            im = Image.open(OUT / f"{short_key}-{k}-{platform}.png")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            x = (i % 4) * 540 + 10
            y = (i // 4) * 515 + 28
            sheet.paste(im, (x, y))
            d.text((x + 4, y - 20), f"{short_key}-{k} ({platform})", fill="white")
            if platform == "instagram":
                grid = Image.open(OUT / f"{short_key}-{k}-{platform}.png").crop((0, 240, 1080, 1680))
                grid.thumbnail((240, 320), Image.Resampling.LANCZOS)
                sheet.paste(grid, (x + 280, y + 60))
                d.text((x + 284, y + 40), "IG 3:4 grid", fill="#9ad8ff")
        sheet.save(W / f"qc-sheet-{short_key}-{platform}.jpg", quality=94)

    return records


def build_all():
    shorts_cfg = {
        "S1": {
            "top2": ("Why Amy Schumer Quit", "Ozempic For Zepbound"),
            "bot3": ("Why Amy Schumer", "Quit Ozempic", "For Zepbound"),
            "cutout": "photos/finalized social media photos/_cutouts/studio-blue-247_CUTOUT.png",
            "celeb_A": "amy_stern_1.png",
            "celeb_A_center": (0.36, 0.14),
            "celeb_A_crop": (0.14, 0.115, 0.88, 0.96),
            "celeb_B_split": ("amy_before_2023_good-foundation-carnegie-hall.jpg", "amy_after_2026_lorne-premiere.jpg"),
            "celeb_B_cL": (0.45, 0.10),
            "celeb_B_cR": (0.50, 0.08),
            "celeb_E": "amy_stern_2.png",
            "celeb_E_center": (0.50, 0.20),
            "celeb_E_crop": (0.16, 0.115, 0.96, 0.96),
            "celeb_G1": "amy_stern_2.png",
            "celeb_G1_center": (0.34, 0.16),
            "celeb_G1_crop": (0.16, 0.115, 0.86, 0.96),
            "celeb_G2": "amy_after_2026_lorne-premiere.jpg",
            "celeb_G2_center": (0.46, 0.10),
        },
        "S2": {
            "top2": ("How To Avoid Ozempic Face", "On Weight-Loss Meds"),
            "bot3": ("How To Avoid", "Ozempic Face On", "Weight-Loss Meds"),
            "cutout": "photos/finalized social media photos/_cutouts/studio-blue-249_CUTOUT.png",
            "celeb_A": "sharon_enews_1.png",
            "celeb_A_center": (0.36, 0.16),
            "celeb_A_crop": (0.10, 0.02, 0.90, 0.96),
            "celeb_B_split": ("sharon_before_2019_emmys.jpg", "sharon_after_2025_villa_park_announcement.jpg"),
            "celeb_B_cL": (0.52, 0.10),
            "celeb_B_cR": (0.50, 0.12),
            "celeb_B_cropR": (0.28, 0.12, 0.72, 0.68),
            "celeb_E": "sharon_enews_2.png",
            "celeb_E_center": (0.50, 0.22),
            "celeb_E_crop": (0.14, 0.08, 0.86, 0.88),
            "celeb_G1": "sharon_enews_2.png",
            "celeb_G1_center": (0.36, 0.16),
            "celeb_G1_crop": (0.12, 0.02, 0.90, 0.96),
            "celeb_G2_split": ("sharon_before_2019_emmys.jpg", "sharon_after_2024_chateau_marmont.jpg"),
            "celeb_G2_cL": (0.52, 0.10),
            "celeb_G2_cR": (0.50, 0.08),
        },
        "S3": {
            "top2": ("Why Stopping Ozempic", "Brings The Weight Back"),
            "bot3": ("Why Stopping", "Ozempic Brings", "The Weight Back"),
            "cutout": "photos/finalized social media photos/_cutouts/studio-blue-169_CUTOUT.png",
            "celeb_A": "oprah_close_1.png",
            "celeb_A_center": (0.36, 0.14),
            "celeb_A_crop": (0.12, 0.02, 0.84, 0.96),
            "celeb_B_split": ("oprah_before_2022_tiff-sidney-premiere.jpg", "oprah_close_2.png"),
            "celeb_B_cL": (0.48, 0.10),
            "celeb_B_cR": (0.50, 0.14),
            "celeb_B_cropR": (0.28, 0.02, 0.80, 0.94),
            "celeb_E": "oprah_close_1.png",
            "celeb_E_center": (0.50, 0.20),
            "celeb_E_crop": (0.12, 0.08, 0.92, 0.96),
            "celeb_G1": "oprah_close_2.png",
            "celeb_G1_center": (0.36, 0.14),
            "celeb_G1_crop": (0.12, 0.02, 0.84, 0.96),
            "celeb_G2": "oprah_close_1.png",
            "celeb_G2_center": (0.54, 0.14),
            "celeb_G2_crop": (0.12, 0.02, 0.88, 0.96),
        },
    }
    all_records = {}
    for sk, cfg in shorts_cfg.items():
        all_records[sk] = build_short(sk, cfg)
    (O / "manifest-private.json").write_text(json.dumps(all_records, indent=2) + "\n")
    print("Built 48 paired SL-29 covers + 6 QC sheets in:", O)


if __name__ == "__main__":
    build_all()
