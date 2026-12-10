#!/usr/bin/env python3
"""SL-22 What To Buy Shorts 1, 2 & 3: 8-option blind cover builder per Short.

Builds paired Instagram (safe inside y=240..1620 for 3:4 profile crop) and
YouTube Shorts (full 1080x1920, no dead top cap) covers for:
  - Short 1: Buy Salmon Before You Fund Your 401k
  - Short 2: Pick The Gym With The Most Ripped People
  - Short 3: Healthy Food Is Cheaper Than Junk Food

Each Short has 5 Codex subscription designs (A, B, C, D, E) and 3 native
Antigravity/Google designs (G1, G2, G3). Design C preserves unaltered original
real studio cutout pixels over a generated topic background (marked
comparison_eligible=False for blind.py).
"""
from pathlib import Path
import hashlib
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Users/danrrose/Projects/_edit_work/SL-22-setup")
S = W / "sources"
O = W / "review-pack"
OUT = O / "designs"
OUT.mkdir(parents=True, exist_ok=True)

SUP = "/System/Library/Fonts/Supplemental/"
FONTS = {
    "din": (SUP + "DIN Condensed Bold.ttf", 0),
    "impact": (SUP + "Impact.ttf", 0),
    "serif": (SUP + "Georgia Bold.ttf", 0),
    "sans": ("/System/Library/Fonts/Avenir Next.ttc", 1),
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


def crop_frac_and_fit(im: Image.Image, y0_frac: float, y1_frac: float, target_size, cx: float = 0.5, cy: float = 0.5) -> Image.Image:
    w, h = im.size
    sub = im.crop((0, int(h * y0_frac), w, int(h * y1_frac)))
    return ImageOps.fit(sub, target_size, method=Image.Resampling.LANCZOS, centering=(cx, cy)).convert("RGBA")


def fit_shifted_down(raw: Image.Image, pad_top: int, bg_col=(8, 12, 18)) -> Image.Image:
    """Fit full photo into the area below pad_top and smoothly fill above pad_top with blurred top strip."""
    if pad_top <= 0:
        return crop_frac_and_fit(raw, 0.0, 1.0, SIZE, cy=0.5)
    body_h = 1920 - pad_top
    p = ImageOps.fit(raw, (1080, body_h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.12)).convert("RGBA")
    strip_h = min(pad_top, max(80, body_h // 4))
    top_strip = p.crop((0, 0, 1080, strip_h)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((1080, pad_top + 40), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(20))
    canvas = Image.new("RGBA", SIZE, (*bg_col, 255))
    canvas.alpha_composite(top_strip, (0, 0))
    canvas.alpha_composite(p, (0, pad_top))
    return canvas


def place_below_band(raw: Image.Image, band_bottom: int, y0_frac: float, y1_frac: float, cy: float = 0.30) -> Image.Image:
    target_h = 1920 - band_bottom
    p = crop_frac_and_fit(raw, y0_frac, y1_frac, (1080, target_h), cy=cy)
    canvas = Image.new("RGBA", SIZE, (10, 12, 16, 255))
    canvas.alpha_composite(p, (0, band_bottom))
    return canvas


def load_cutout(rel_path: str) -> Image.Image:
    cut_path = ROOT / rel_path
    real_cut_orig = Image.open(cut_path).convert("RGBA")
    bbox = real_cut_orig.getchannel("A").getbbox()
    return real_cut_orig.crop(bbox)


def build_short(short_key: str, cfg: dict):
    records = []
    L1, L2 = cfg["top2"]
    B1, B2, B3 = cfg["bot3"]
    real_cut_tight = load_cutout(cfg["cutout"])
    designs = ["A", "B", "C", "D", "E", "G1", "G2", "G3"]

    for k in designs:
        src_key = f"{short_key}_{k}"
        for platform in ("instagram", "youtube"):
            ig = platform == "instagram"
            t = 258 if ig else 96
            mask = Image.new("L", SIZE, 0)
            boxes = []

            if k == "A":
                # Yellow top band + DIN Condensed black & red
                raw = load_raw(src_key)
                y0_ig, y0_yt = cfg.get("crop_A", (0.24, 0.20))
                if ig:
                    band_top, band_bottom = 242, 574
                    im = place_below_band(raw, band_bottom, y0_ig, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "din", 162, 540, band_top + 26, width=990, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "din", 162, 540, band_top + 174, width=990, color="#b91f26"))
                else:
                    band_bottom = 428
                    im = place_below_band(raw, band_bottom, y0_yt, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "din", 166, 540, 74, width=990, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "din", 166, 540, 228, width=990, color="#b91f26"))

            elif k == "B":
                # Dark moody top fade + vertical cyan accent bar + left-aligned white/cyan DIN
                raw = load_raw(src_key)
                pad_ig, pad_yt = cfg.get("pad_B", (0, 0))
                pad = pad_ig if ig else pad_yt
                if pad > 0:
                    im = fit_shifted_down(raw, pad, bg_col=(3, 9, 18))
                else:
                    y0_ig, y0_yt = cfg.get("crop_B", (0.0, 0.08))
                    im = crop_frac_and_fit(raw, y0_ig if ig else y0_yt, 1.0, SIZE, cy=0.5)
                ramp(im, t - 40, t + 365, alpha=245, col=(3, 9, 18))
                ImageDraw.Draw(im).rectangle((56, t - 4, 68, t + 292), fill="#42c8f2")
                boxes.append(draw_text(im, mask, L1, "din", 150, 96, t + 2, width=930, anchor="lt", color="#ffffff", stroke=2))
                boxes.append(draw_text(im, mask, L2, "din", 150, 96, t + 148, width=930, anchor="lt", color="#55d4f9", stroke=2))

            elif k == "C":
                # Real studio cutout (original pixels preserved, crisp white keyline, FLUSH to bottom y=1920)
                raw_bg = load_raw(f"{short_key}_Cbg")
                im = crop_frac_and_fit(raw_bg, 0.02 if ig else 0.10, 1.0, SIZE, cy=0.5)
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
                ramp(im, t - 40, t + 345, alpha=240, col=(7, 11, 18))
                ImageDraw.Draw(im).rectangle((54, t - 4, 70, t + 286), fill="#ec3e3a")
                boxes.append(draw_text(im, mask, L1, "heavy", 128, 96, t + 8, width=930, anchor="lt", color="#ffffff", stroke=2))
                boxes.append(draw_text(im, mask, L2, "heavy", 128, 96, t + 146, width=930, anchor="lt", color="#ffd836", stroke=2))

            elif k == "D":
                # Big bottom-title layout (Dan 2026-10-27 rule: larger picture, NO eyebrow pill, huge 3-line bottom text)
                raw = load_raw(src_key)
                if ig:
                    p_ig = crop_frac_and_fit(raw, 0.0, 0.78, (1080, 1460), cy=0.20)
                    top_pad = p_ig.crop((0, 0, 1080, 220)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
                    im = Image.new("RGBA", SIZE, (6, 10, 16, 255))
                    im.alpha_composite(top_pad, (0, 0))
                    im.alpha_composite(p_ig, (0, 210))
                    ramp(im, 0, 240, alpha=140, col=(6, 10, 16))
                else:
                    im = crop_frac_and_fit(raw, 0.0, 0.86, SIZE, cy=0.22)
                y = 1218 if ig else 1375
                ramp(im, y - 165, y + 40, alpha=248, bottom=True, col=(6, 10, 16))
                s_scale = 0.87 if ig else 1.0
                boxes.append(draw_text(im, mask, B1, "heavy", int(148 * s_scale), 540, y, width=970, color="#ffffff", stroke=3))
                boxes.append(draw_text(im, mask, B2, "heavy", int(154 * s_scale), 540, y + int(134 * s_scale), width=970, color="#55d4f9", stroke=3))
                boxes.append(draw_text(im, mask, B3, "heavy", int(148 * s_scale), 540, y + int(272 * s_scale), width=970, color="#ffffff", stroke=3))

            elif k == "E":
                raw = load_raw(src_key)
                pad_ig, pad_yt = cfg.get("pad_E", (0, 0))
                pad = pad_ig if ig else pad_yt
                if pad > 0:
                    im = fit_shifted_down(raw, pad, bg_col=(5, 9, 16))
                else:
                    im = crop_frac_and_fit(raw, 0.0 if ig else 0.08, 1.0, SIZE, cy=0.5)
                if cfg.get("E_style") == "stacked_boxes":
                    ramp(im, t - 40, t + 370, alpha=235, col=(5, 9, 16))
                    boxes.append(draw_pill_text(im, mask, L1, "din", 142, 540, t + 4, "#ffdc00", "#111418", width=980, pad_x=32, pad_y=12))
                    boxes.append(draw_pill_text(im, mask, L2, "din", 142, 540, t + 162, "#d61820", "#ffffff", width=980, pad_x=36, pad_y=12))
                else:
                    ramp(im, t - 40, t + 365, alpha=248, col=(3, 8, 16))
                    boxes.append(draw_text(im, mask, L1, "impact", 122, 540, t + 8, width=980, color="#ffffff", stroke=4))
                    boxes.append(draw_text(im, mask, L2, "impact", 122, 540, t + 148, width=980, color="#4ce0ff", stroke=4))

            elif k == "G1":
                # Native #1: Yellow top band + Impact black & red
                raw = load_raw(src_key)
                y0_ig, y0_yt = cfg.get("crop_G1", (0.26, 0.22))
                if ig:
                    band_top, band_bottom = 242, 574
                    im = place_below_band(raw, band_bottom, y0_ig, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "impact", 118, 540, band_top + 28, width=985, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "impact", 120, 540, band_top + 170, width=985, color="#b91f26"))
                else:
                    band_bottom = 428
                    im = place_below_band(raw, band_bottom, y0_yt, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "impact", 120, 540, 76, width=985, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "impact", 122, 540, 224, width=985, color="#b91f26"))

            elif k == "G2":
                raw = load_raw(src_key)
                if cfg.get("G2_style") == "cobalt_bar":
                    y0_ig, y0_yt = cfg.get("crop_G2", (0.20, 0.16))
                    if ig:
                        band_top, band_bottom = 242, 572
                        im = place_below_band(raw, band_bottom, y0_ig, 1.0, cy=0.25)
                        ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#133ea8")
                        boxes.append(draw_text(im, mask, L1, "impact", 118, 540, band_top + 28, width=980, color="#ffffff"))
                        boxes.append(draw_text(im, mask, L2, "impact", 120, 540, band_top + 168, width=980, color="#ffe047"))
                    else:
                        band_bottom = 424
                        im = place_below_band(raw, band_bottom, y0_yt, 1.0, cy=0.25)
                        ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#133ea8")
                        boxes.append(draw_text(im, mask, L1, "impact", 120, 540, 74, width=980, color="#ffffff"))
                        boxes.append(draw_text(im, mask, L2, "impact", 122, 540, 218, width=980, color="#ffe047"))
                else:
                    pad_ig, pad_yt = cfg.get("pad_G2", (0, 0))
                    pad = pad_ig if ig else pad_yt
                    if pad > 0:
                        im = fit_shifted_down(raw, pad, bg_col=(14, 11, 8))
                    else:
                        im = crop_frac_and_fit(raw, 0.0 if ig else 0.08, 1.0, SIZE, cy=0.5)
                    ramp(im, t - 30, t + 360, alpha=250, col=(14, 11, 8))
                    boxes.append(draw_text(im, mask, L1, "serif", 104, 540, t + 10, width=970, color="#ffffff", stroke=4, stroke_fill="#120d08"))
                    boxes.append(draw_text(im, mask, L2, "serif", 108, 540, t + 136, width=970, color="#ffd454", stroke=4, stroke_fill="#120d08"))
                    ImageDraw.Draw(im).rectangle((320, t + 278, 760, t + 286), fill="#ffd454")

            elif k == "G3":
                # Native #3: big 3-line bottom title (Impact white / gold / white, NO eyebrow pill)
                raw = load_raw(src_key)
                y1_ig, y1_yt, y0_ig_g3 = cfg.get("crop_G3", (0.80, 0.88, 0.0))
                if ig:
                    p_ig = crop_frac_and_fit(raw, y0_ig_g3, y1_ig, (1080, 1460), cy=0.30)
                    top_pad = p_ig.crop((0, 0, 1080, 220)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
                    im = Image.new("RGBA", SIZE, (6, 9, 14, 255))
                    im.alpha_composite(top_pad, (0, 0))
                    im.alpha_composite(p_ig, (0, 210))
                    ramp(im, 0, 240, alpha=140, col=(6, 9, 14))
                else:
                    im = crop_frac_and_fit(raw, 0.0, y1_yt, SIZE, cy=0.30)
                y = 1218 if ig else 1375
                ramp(im, y - 140, y + 40, alpha=248, bottom=True, col=(6, 9, 14))
                s_scale = 0.87 if ig else 1.0
                boxes.append(draw_text(im, mask, B1, "impact", int(134 * s_scale), 540, y, width=970, color="#ffffff", stroke=4))
                boxes.append(draw_text(im, mask, B2, "impact", int(138 * s_scale), 540, y + int(132 * s_scale), width=970, color="#ffd836", stroke=4))
                boxes.append(draw_text(im, mask, B3, "impact", int(134 * s_scale), 540, y + int(268 * s_scale), width=970, color="#ffffff", stroke=4))

            # Geometry assertions (enforced in code)
            min_y = min(b["box"][1] for b in boxes)
            max_y = max(b["box"][3] for b in boxes)
            min_x = min(b["box"][0] for b in boxes)
            max_x = max(b["box"][2] for b in boxes)
            assert min_x >= 35 and max_x <= 1045, f"{short_key}-{k} {platform} horizontal overflow: {min_x}..{max_x}"
            if ig:
                assert min_y >= 240 and max_y <= 1620, f"{short_key}-{k} IG vertical out of 240..1620: {min_y}..{max_y}"
            else:
                assert min_y >= 70 and max_y <= 1850, f"{short_key}-{k} YT vertical out of 70..1850: {min_y}..{max_y}"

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
                }
            )

    # Editor-only visual QC contact sheets (pre-blind, kept in internal workdir)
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
            "top2": ("Buy Salmon Before", "You Fund Your 401k"),
            "bot3": ("Buy Salmon", "Before You Fund", "Your 401k"),
            "cutout": "photos/finalized social media photos/_cutouts/studio-blue-247_CUTOUT.png",
            "E_style": "stacked_boxes",
            "G2_style": "cobalt_bar",
            "crop_A": (0.24, 0.20),
            "pad_B": (230, 150),
            "pad_E": (290, 210),
            "crop_G1": (0.20, 0.20),
            "crop_G2": (0.10, 0.08),
            "crop_G3": (0.92, 0.96, 0.0),
        },
        "S2": {
            "top2": ("Pick The Gym With", "The Most Ripped People"),
            "bot3": ("Pick The Gym", "With The Most", "Ripped People"),
            "cutout": "photos/finalized social media photos/_cutouts/studio-white-49_CUTOUT.png",
            "E_style": "centered_impact",
            "G2_style": "warm_serif",
            "crop_A": (0.24, 0.20),
            "crop_B": (0.0, 0.08),
            "crop_G1": (0.28, 0.24),
            "pad_G2": (360, 240),
            "crop_G3": (0.80, 0.88, 0.0),
        },
        "S3": {
            "top2": ("Healthy Food Is Cheaper", "Than Junk Food"),
            "bot3": ("Healthy Food", "Is Cheaper Than", "Junk Food"),
            "cutout": "photos/finalized social media photos/_cutouts/studio-blue-169_CUTOUT.png",
            "E_style": "stacked_boxes",
            "G2_style": "cobalt_bar",
            "crop_A": (0.24, 0.20),
            "pad_B": (250, 180),
            "pad_E": (160, 80),
            "crop_G1": (0.29, 0.25),
            "crop_G2": (0.25, 0.21),
            "crop_G3": (0.92, 0.96, 0.0),
        },
    }
    all_records = {}
    for sk, cfg in shorts_cfg.items():
        all_records[sk] = build_short(sk, cfg)
    (O / "manifest-private.json").write_text(json.dumps(all_records, indent=2) + "\n")
    print("Built 48 paired SL-22 covers + 6 QC sheets in:", O)


if __name__ == "__main__":
    build_all()
