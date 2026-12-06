#!/usr/bin/env python3
"""RA-29 (Great Again T S02: Put The Potato Back On Your Plate) — 8-option blind 9:16 thumbnail builder.

Builds 8 unique 1080x1920 paid-ad thumbnails:
- 5 Codex designs: A, B, C (real unaltered studio cutout studio-white-32), D, E
- 3 Native Antigravity designs: G1, G2, G3

All headlines are set in code (zero claims, zero restricted hormone/drug terms, zero numbers).
"""
from __future__ import annotations
from pathlib import Path
import hashlib
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Volumes/SSK SSD/_edit_work/RA-29-setup")
S = W / "sources"
O = ROOT / "social media graphics/youtube/thumbnails/Great Again T S02 - Put The Potato Back On Your Plate"
OUT = O / "designs"
OUT.mkdir(parents=True, exist_ok=True)

SUP = "/System/Library/Fonts/Supplemental/"
FONTS = {
    "din": (SUP + "DIN Condensed Bold.ttf", 0),
    "impact": (SUP + "Impact.ttf", 0),
    "sans": ("/System/Library/Fonts/Avenir Next.ttc", 1),
    "heavy": ("/System/Library/Fonts/Avenir Next Condensed.ttc", 8),
    "bold": ("/System/Library/Fonts/Avenir Next.ttc", 7),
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
    s: str,
    name: str,
    cap: int,
    x: int,
    y: int,
    width: int = 960,
    color: str = "#ffffff",
    anchor: str = "mt",
    stroke: int = 0,
    stroke_fill: str = "#070b12",
    shadow: tuple[int, int, int] | None = None,
):
    f = fit_font(s, name, cap, width)
    d = ImageDraw.Draw(im)
    if shadow is not None:
        dx, dy, alpha = shadow
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        sd.text((x + dx, y + dy), s, font=f, fill=(0, 0, 0, alpha), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, alpha))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        im.alpha_composite(sh)
        d = ImageDraw.Draw(im)
    d.text((x, y), s, font=f, fill=color, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)
    bb = d.textbbox((x, y), s, font=f, anchor=anchor, stroke_width=stroke)
    return {"text": s, "box": [int(v) for v in bb], "font": name, "size": f.size}


def ramp(im: Image.Image, y0: int, y1: int, alpha: int = 235, bottom: bool = False, col=(8, 10, 14)):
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


def crop_fit(im: Image.Image, y0_frac: float, y1_frac: float, target_size: tuple[int, int], cx: float = 0.5, cy: float = 0.5) -> Image.Image:
    w, h = im.size
    sub = im.crop((0, int(h * y0_frac), w, int(h * y1_frac)))
    return ImageOps.fit(sub, target_size, method=Image.Resampling.LANCZOS, centering=(cx, cy)).convert("RGBA")


def fit_full_width_bottom(raw: Image.Image) -> Image.Image:
    """Scale raw image to full 1080 width preserving 100% horizontal content, anchor at bottom,
    and seamlessly stretch-extend the top clean wood cabinet strip upward to fill 1080x1920."""
    w, h = raw.size
    nh = int(round(h * 1080 / w))
    scaled = raw.resize((1080, nh), Image.Resampling.LANCZOS).convert("RGBA")
    if nh >= 1920:
        return scaled.crop((0, nh - 1920, 1080, nh))
    top_gap = 1920 - nh
    # Mirror-extend top wood cabinetry cleanly so zero horizontal content is lost
    strip_h = min(top_gap + 40, int(nh * 0.18))
    strip = scaled.crop((0, 0, 1080, strip_h)).resize((1080, top_gap + 40), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", SIZE, (42, 26, 14, 255))
    canvas.alpha_composite(strip, (0, 0))
    # Soft seam blend over 40px
    ar = np.array(scaled, dtype=np.uint8)
    alpha_ramp = np.linspace(0, 255, 40, dtype=np.uint8)
    ar[:40, :, 3] = alpha_ramp[:, None]
    canvas.alpha_composite(Image.fromarray(ar), (0, top_gap))
    return canvas


def draw_badge_x(im: Image.Image, cx: int, cy: int, r: int = 44):
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), fill=(255, 255, 255, 235))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(214, 38, 38, 255))
    s = int(r * 0.44)
    d.line((cx - s, cy - s, cx + s, cy + s), fill="#ffffff", width=12)
    d.line((cx + s, cy - s, cx - s, cy + s), fill="#ffffff", width=12)


def draw_badge_check(im: Image.Image, cx: int, cy: int, r: int = 44):
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), fill=(255, 255, 255, 235))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(26, 158, 72, 255))
    pts = [(cx - int(r * 0.46), cy + int(r * 0.02)), (cx - int(r * 0.12), cy + int(r * 0.36)), (cx + int(r * 0.48), cy - int(r * 0.34))]
    d.line(pts, fill="#ffffff", width=12, joint="curve")


def draw_boxed_line(im: Image.Image, text: str, font_name: str, cap: int, max_w: int, y_top: int, bg_hex: str, fg_hex: str, pad_x: int = 34, pad_y: int = 16):
    f = fit_font(text, font_name, cap, max_w - 2 * pad_x)
    d = ImageDraw.Draw(im)
    bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    bw, bh = tw + 2 * pad_x, th + 2 * pad_y
    x0 = (1080 - bw) // 2
    y0 = y_top
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 4, y0 + 8, x0 + bw + 4, y0 + bh + 8), radius=14, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    im.alpha_composite(sh)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=14, fill=bg_hex)
    tx = 540 - (bb[0] + bb[2]) // 2
    ty = y0 + pad_y - bb[1]
    d.text((tx, ty), text, font=f, fill=fg_hex)
    return {"text": text, "box": [int(x0), int(y0), int(x0 + bw), int(y0 + bh)], "font": font_name, "size": f.size}


def build_all():
    L1 = "Put The Potato"
    L2 = "Back On Your Plate"
    B1 = "Put The Potato"
    B2 = "Back On"
    B3 = "Your Plate"

    # Real unaltered studio cutout for Design C
    cut_path = ROOT / "photos/finalized social media photos/_cutouts/studio-white-32_CUTOUT.png"
    real_cut = Image.open(cut_path).convert("RGBA")
    real_cut = real_cut.crop(real_cut.getchannel("A").getbbox())

    specs = [
        ("A", "codex", True, "AI Dan action #1: tossing protein bar in trash, holding baked potato, yellow top band"),
        ("B", "codex", True, "AI Dan action #2: shoving protein bar away, gesturing to potato + steak, dark kitchen bottom 3-line"),
        ("C", "codex", False, "Real studio cutout (studio-white-32 unaltered pixels) over Codex kitchen + potato vs protein bar"),
        ("D", "codex", True, "History-guided #1: video-matched beige tank + glasses, two-finger point up at both foods"),
        ("E", "codex", True, "History-guided #2: sunlit kitchen holding potato+steak plate vs grimacing at protein bar, boxed headline"),
        ("G1", "google", True, "Native Antigravity #1: warm wood kitchen action, gold-yellow top band"),
        ("G2", "google", True, "Native Antigravity #2: dramatic split-light food showdown with Dan pointing + check/X cues"),
        ("G3", "google", True, "Native Antigravity #3: hero wood table plate swap (potato + steak, discarded bar), large bottom 3-line"),
    ]

    manifest = []
    for k, source, comp_elig, desc in specs:
        boxes = []

        if k == "A":
            # Full width preserved (1080x1620 anchored at bottom, zero clipping on plate or trash bin)
            raw = load_raw("A")
            im = fit_full_width_bottom(raw)
            band_bottom = 415
            ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#ffdc00")
            ImageDraw.Draw(im).rectangle((0, band_bottom - 8, 1080, band_bottom), fill="#111418")
            boxes.append(draw_text(im, L1, "din", 174, 540, 54, width=980, color="#111418"))
            boxes.append(draw_text(im, L2, "din", 164, 540, 220, width=980, color="#b91f26"))

        elif k == "B":
            raw = load_raw("B")
            im = crop_fit(raw, 0.0, 1.0, SIZE, cy=0.45)
            ramp(im, 1180, 1860, alpha=245, bottom=True, col=(8, 10, 14))
            boxes.append(draw_text(im, B1, "impact", 138, 540, 1320, width=980, color="#ffffff", stroke=5, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, B2, "impact", 154, 540, 1485, width=980, color="#ffdc00", stroke=5, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, B3, "impact", 154, 540, 1658, width=980, color="#ffffff", stroke=5, shadow=(0, 6, 180)))

        elif k == "C":
            # Keep full width of Cbg (no horizontal clipping of protein bar or baked potato)
            raw_bg = load_raw("Cbg")
            im = fit_full_width_bottom(raw_bg)
            # Shift background slightly up so food sits higher above Dan's shoulders
            bg_shifted = Image.new("RGBA", SIZE, (18, 11, 7, 255))
            bg_shifted.alpha_composite(im, (0, -90))
            im = bg_shifted
            cut = real_cut.copy()
            target_h = 1230
            target_w = int(cut.width * target_h / cut.height)
            if target_w > 900:
                target_w = 900
                target_h = int(cut.height * target_w / cut.width)
            cut = cut.resize((target_w, target_h), Image.Resampling.LANCZOS)
            alpha_ch = cut.getchannel("A")
            outline = alpha_ch.filter(ImageFilter.MaxFilter(13))
            ol = Image.new("RGBA", cut.size, (255, 255, 255, 255))
            ol.putalpha(outline)
            cx = (1080 - cut.width) // 2 - 20
            cy = 1920 - cut.height
            im.alpha_composite(ol, (cx, cy))
            im.alpha_composite(cut, (cx, cy))
            ramp(im, 0, 470, alpha=235, bottom=False, col=(12, 8, 6))
            ImageDraw.Draw(im).rectangle((54, 70, 70, 380), fill="#e63946")
            boxes.append(draw_text(im, L1, "din", 162, 96, 74, width=930, anchor="lt", color="#ffffff", stroke=3, shadow=(0, 5, 160)))
            boxes.append(draw_text(im, L2, "din", 154, 96, 230, width=930, anchor="lt", color="#ffd166", stroke=3, shadow=(0, 5, 160)))

        elif k == "D":
            raw = load_raw("D")
            im = crop_fit(raw, 0.0, 1.0, SIZE, cy=0.48)
            ramp(im, 0, 440, alpha=225, bottom=False, col=(14, 10, 6))
            boxes.append(draw_text(im, L1, "impact", 136, 540, 74, width=980, color="#ffffff", stroke=5, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, L2, "impact", 118, 540, 224, width=980, color="#ffdc00", stroke=5, shadow=(0, 6, 180)))

        elif k == "E":
            # Full width preserved (zero clipping on baked potato+steak plate or protein bar)
            raw = load_raw("E")
            im = fit_full_width_bottom(raw)
            ramp(im, 0, 480, alpha=170, bottom=False, col=(18, 12, 8))
            b1 = draw_boxed_line(im, L1, "heavy", 122, 940, 88, "#ffffff", "#111418", pad_x=40, pad_y=18)
            b2 = draw_boxed_line(im, L2, "heavy", 112, 960, b1["box"][3] + 20, "#c81e24", "#ffffff", pad_x=38, pad_y=18)
            boxes.extend([b1, b2])

        elif k == "G1":
            # G1 is native 9:16; keep the full height with top yellow band flush over top cabinets (head starts ~y=340 -> shift slightly down so band ends cleanly above hair while full counter + protein bar + potato/steak plate show 100%!)
            raw = load_raw("G1").resize(SIZE, Image.Resampling.LANCZOS).convert("RGBA")
            # Crop out just the bottom 4% empty white counter margin and top 1% so image sits cleanly below y=375 band
            band_bottom = 376
            sub = raw.crop((0, int(1920 * 0.10), 1080, int(1920 * 0.94)))  # 1080 x 1613
            sub = sub.resize((1080, 1920 - band_bottom), Image.Resampling.LANCZOS)
            im = Image.new("RGBA", SIZE, (24, 16, 10, 255))
            im.alpha_composite(sub, (0, band_bottom))
            ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#f5c71a")
            ImageDraw.Draw(im).rectangle((0, band_bottom - 8, 1080, band_bottom), fill="#141820")
            boxes.append(draw_text(im, L1, "heavy", 136, 540, 52, width=980, color="#111418"))
            boxes.append(draw_text(im, L2, "heavy", 118, 540, 204, width=980, color="#b31920"))

        elif k == "G2":
            raw = load_raw("G2")
            im = crop_fit(raw, 0.0, 1.0, SIZE, cy=0.50)
            ramp(im, 0, 470, alpha=235, bottom=False, col=(6, 10, 16))
            boxes.append(draw_text(im, L1, "din", 174, 540, 64, width=980, color="#ffffff", stroke=4, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, L2, "din", 158, 540, 232, width=980, color="#ffd166", stroke=4, shadow=(0, 6, 180)))
            draw_badge_x(im, 250, 530, r=44)
            draw_badge_check(im, 835, 575, r=44)

        elif k == "G3":
            raw = load_raw("G3")
            im = crop_fit(raw, 0.0, 1.0, SIZE, cy=0.45)
            ramp(im, 1290, 1860, alpha=245, bottom=True, col=(10, 8, 6))
            boxes.append(draw_text(im, B1, "din", 168, 540, 1380, width=980, color="#ffffff", stroke=4, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, B2, "din", 164, 540, 1542, width=980, color="#ffd166", stroke=4, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, B3, "din", 168, 540, 1702, width=980, color="#ffffff", stroke=4, shadow=(0, 6, 180)))

        out_png = OUT / f"{k}.png"
        out_jpg = OUT / f"{k}.jpg"
        rgb = im.convert("RGB")
        rgb.save(out_png)
        rgb.save(out_jpg, quality=93, subsampling=0)
        manifest.append({
            "design": k,
            "source": source,
            "comparison_eligible": comp_elig,
            "description": desc,
            "path": str(out_png),
            "jpg": str(out_jpg),
            "sha256": sha256_file(out_png),
            "jpg_sha256": sha256_file(out_jpg),
            "bytes": out_png.stat().st_size,
            "jpg_bytes": out_jpg.stat().st_size,
            "size": list(rgb.size),
            "boxes": boxes,
        })
        print(f"Built {k}: {out_png.name} ({rgb.size[0]}x{rgb.size[1]}, jpg {out_jpg.stat().st_size} B)")

    (O / "manifest-private.json").write_text(json.dumps(manifest, indent=2))
    print(f"Wrote {len(manifest)} designs to {O / 'manifest-private.json'}")


if __name__ == "__main__":
    build_all()
