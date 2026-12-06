#!/usr/bin/env python3
"""RA-29 (Great Again T S02) Round 2 — 5-option blind 9:16 thumbnail builder.

Title text: "Why Men Over 40 Should Eat Potatoes"
Scene brief: Dan shirtless and ripped digging into a huge delicious loaded baked potato
right in front of him, clearly enjoying it.
Mix: 3 Codex (R2A, R2B, R2C) + 2 Native Antigravity (R2G1, R2G2).
"""
from __future__ import annotations
from pathlib import Path
import hashlib
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Volumes/SSK SSD/_edit_work/RA-29-setup")
S = W / "sources-r2"
O = ROOT / "social media graphics/youtube/thumbnails/Great Again T S02 - Put The Potato Back On Your Plate/r2"
OUT = O / "designs"
OUT.mkdir(parents=True, exist_ok=True)

SUP = "/System/Library/Fonts/Supplemental/"
FONTS = {
    "din": (SUP + "DIN Condensed Bold.ttf", 0),
    "impact": (SUP + "Impact.ttf", 0),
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
    w, h = raw.size
    nh = int(round(h * 1080 / w))
    scaled = raw.resize((1080, nh), Image.Resampling.LANCZOS).convert("RGBA")
    if nh >= 1920:
        return scaled.crop((0, nh - 1920, 1080, nh))
    top_gap = 1920 - nh
    strip_h = min(top_gap + 40, int(nh * 0.18))
    strip = scaled.crop((0, 0, 1080, strip_h)).resize((1080, top_gap + 40), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", SIZE, (34, 22, 12, 255))
    canvas.alpha_composite(strip, (0, 0))
    ar = np.array(scaled, dtype=np.uint8)
    alpha_ramp = np.linspace(0, 255, 40, dtype=np.uint8)
    ar[:40, :, 3] = alpha_ramp[:, None]
    canvas.alpha_composite(Image.fromarray(ar), (0, top_gap))
    return canvas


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
    L1 = "Why Men Over 40"
    L2 = "Should Eat Potatoes"
    B1 = "Why Men Over 40"
    B2 = "Should Eat"
    B3 = "Potatoes"

    specs = [
        ("R2A", "codex", True, "Warm wood kitchen, shirtless ripped Dan lifting loaded baked potato bite, yellow top band"),
        ("R2B", "codex", True, "Moody dark granite kitchen, shirtless ripped Dan digging into giant loaded baked potato, big bottom 3-line"),
        ("R2C", "codex", True, "Sunlit kitchen, shirtless ripped Dan holding giant loaded baked potato plate & digging in, stacked white/red boxes"),
        ("R2G1", "google", True, "Editorial warm wood kitchen, shirtless ripped Dan digging into overflowing loaded baked potato, top white/gold Impact"),
        ("R2G2", "google", True, "Evening bokeh kitchen, shirtless ripped Dan savoring giant loaded baked potato bite, big bottom 3-line DIN"),
    ]

    manifest = []
    for k, source, comp_elig, desc in specs:
        boxes = []

        if k == "R2A":
            raw = load_raw("R2A")
            band_bottom = 416
            p = crop_fit(raw, 0.24, 1.0, (1080, 1920 - band_bottom), cy=0.50)
            im = Image.new("RGBA", SIZE, (20, 14, 10, 255))
            im.alpha_composite(p, (0, band_bottom))
            ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#ffdc00")
            ImageDraw.Draw(im).rectangle((0, band_bottom - 8, 1080, band_bottom), fill="#111418")
            boxes.append(draw_text(im, L1, "din", 174, 540, 52, width=980, color="#111418"))
            boxes.append(draw_text(im, L2, "din", 164, 540, 220, width=980, color="#b91f26"))

        elif k == "R2B":
            raw = load_raw("R2B")
            im = crop_fit(raw, 0.0, 1.0, SIZE, cy=0.44)
            ramp(im, 1280, 1880, alpha=245, bottom=True, col=(8, 10, 14))
            boxes.append(draw_text(im, B1, "impact", 124, 540, 1390, width=980, color="#ffffff", stroke=5, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, B2, "impact", 142, 540, 1536, width=980, color="#ffdc00", stroke=5, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, B3, "impact", 158, 540, 1694, width=980, color="#ffffff", stroke=5, shadow=(0, 6, 180)))

        elif k == "R2C":
            raw = load_raw("R2C")
            im = fit_full_width_bottom(raw)
            ramp(im, 0, 470, alpha=175, bottom=False, col=(18, 12, 8))
            b1 = draw_boxed_line(im, L1, "heavy", 118, 940, 80, "#ffffff", "#111418", pad_x=38, pad_y=16)
            b2 = draw_boxed_line(im, L2, "heavy", 108, 960, b1["box"][3] + 18, "#c81e24", "#ffffff", pad_x=36, pad_y=16)
            boxes.extend([b1, b2])

        elif k == "R2G1":
            raw = load_raw("R2G1")
            im = crop_fit(raw, 0.0, 1.0, SIZE, cy=0.48)
            ramp(im, 0, 460, alpha=230, bottom=False, col=(12, 8, 6))
            boxes.append(draw_text(im, L1, "impact", 132, 540, 68, width=980, color="#ffffff", stroke=5, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, L2, "impact", 114, 540, 218, width=980, color="#ffdc00", stroke=5, shadow=(0, 6, 180)))

        elif k == "R2G2":
            raw = load_raw("R2G2").resize(SIZE, Image.Resampling.LANCZOS).convert("RGBA")
            # Gentle -60px upward shift keeps generous headroom above hair while clearing plate for 3-line bottom text
            im = Image.new("RGBA", SIZE, (12, 8, 6, 255))
            im.alpha_composite(raw, (0, -60))
            ramp(im, 1420, 1880, alpha=250, bottom=True, col=(10, 7, 5))
            boxes.append(draw_text(im, B1, "din", 148, 540, 1478, width=980, color="#ffffff", stroke=4, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, B2, "din", 148, 540, 1616, width=980, color="#ffd166", stroke=4, shadow=(0, 6, 180)))
            boxes.append(draw_text(im, B3, "din", 156, 540, 1752, width=980, color="#ffffff", stroke=4, shadow=(0, 6, 180)))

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
    print(f"Wrote {len(manifest)} Round 2 designs to {O / 'manifest-private.json'}")


if __name__ == "__main__":
    build_all()
