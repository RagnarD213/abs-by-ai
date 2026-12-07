#!/usr/bin/env python3
"""SL-22 Round 2 Cover Builder:
- Short 2 (Pick The Gym With The Most Ripped People): 6 blind Venice Beach options (3 Codex: A, B, C; 3 Antigravity: G1, G2, G3)
- Short 3 (Healthy Food Is Cheaper Than Junk Food): 3 blind realistic-food variations of X3 (2 Codex: A, B; 1 Antigravity: G1), all using the approved X3 bottom-title layout.
"""
from pathlib import Path
import hashlib
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Users/danrrose/Projects/_edit_work/SL-22-setup")
S = W / "sources-r2"
O = W / "review-pack-r2"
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


def draw_text(im, mask, s, name, cap, x, y, width=960, color="#ffffff", anchor="mt", stroke=0, stroke_fill="#07101a"):
    f = fit_font(s, name, cap, width)
    d = ImageDraw.Draw(im)
    m = ImageDraw.Draw(mask)
    d.text((x, y), s, font=f, fill=color, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)
    m.text((x, y), s, font=f, fill=255, anchor=anchor, stroke_width=stroke, stroke_fill=255)
    bb = d.textbbox((x, y), s, font=f, anchor=anchor, stroke_width=stroke)
    return {"text": s, "box": [int(v) for v in bb], "font": name, "size": f.size}


def draw_pill_text(im, mask, s, name, cap, cx, y, bg_color, fg_color, width=940, pad_x=30, pad_y=12):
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


def ramp(im, y0, y1, alpha=245, bottom=False, col=(4, 9, 17)):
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


def crop_frac_and_fit(im, y0_frac, y1_frac, target_size, cx=0.5, cy=0.5):
    w, h = im.size
    sub = im.crop((0, int(h * y0_frac), w, int(h * y1_frac)))
    return ImageOps.fit(sub, target_size, method=Image.Resampling.LANCZOS, centering=(cx, cy)).convert("RGBA")


def fit_shifted_down(raw, pad_top, bg_col=(8, 12, 18)):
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


def place_below_band(raw, band_bottom, y0_frac, y1_frac, cy=0.25):
    target_h = 1920 - band_bottom
    p = crop_frac_and_fit(raw, y0_frac, y1_frac, (1080, target_h), cy=cy)
    canvas = Image.new("RGBA", SIZE, (10, 12, 16, 255))
    canvas.alpha_composite(p, (0, band_bottom))
    return canvas


def build_bottom_title(raw, B1, B2, B3, ig, font="heavy", mid_col="#55d4f9", y1_ig=0.78, y1_yt=0.86):
    mask = Image.new("L", SIZE, 0)
    boxes = []
    if ig:
        p_ig = crop_frac_and_fit(raw, 0.0, y1_ig, (1080, 1460), cy=0.20)
        top_pad = p_ig.crop((0, 0, 1080, 220)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
        im = Image.new("RGBA", SIZE, (6, 10, 16, 255))
        im.alpha_composite(top_pad, (0, 0))
        im.alpha_composite(p_ig, (0, 210))
        ramp(im, 0, 240, alpha=140, col=(6, 10, 16))
    else:
        im = crop_frac_and_fit(raw, 0.0, y1_yt, SIZE, cy=0.22)
    y = 1218 if ig else 1375
    ramp(im, y - 165, y + 40, alpha=248, bottom=True, col=(6, 10, 16))
    s_scale = 0.87 if ig else 1.0
    if font == "impact":
        boxes.append(draw_text(im, mask, B1, "impact", int(134 * s_scale), 540, y, width=970, color="#ffffff", stroke=4))
        boxes.append(draw_text(im, mask, B2, "impact", int(138 * s_scale), 540, y + int(132 * s_scale), width=970, color=mid_col, stroke=4))
        boxes.append(draw_text(im, mask, B3, "impact", int(134 * s_scale), 540, y + int(268 * s_scale), width=970, color="#ffffff", stroke=4))
    else:
        boxes.append(draw_text(im, mask, B1, "heavy", int(148 * s_scale), 540, y, width=970, color="#ffffff", stroke=3))
        boxes.append(draw_text(im, mask, B2, "heavy", int(154 * s_scale), 540, y + int(134 * s_scale), width=970, color=mid_col, stroke=3))
        boxes.append(draw_text(im, mask, B3, "heavy", int(148 * s_scale), 540, y + int(272 * s_scale), width=970, color="#ffffff", stroke=3))
    return im, mask, boxes


def build_group(group_key, designs_cfg, top2, bot3):
    records = []
    L1, L2 = top2
    B1, B2, B3 = bot3
    for d in designs_cfg:
        k = d["design"]
        raw = load_raw(f"{group_key}_{k}")
        for platform in ("instagram", "youtube"):
            ig = platform == "instagram"
            t = 258 if ig else 96
            mask = Image.new("L", SIZE, 0)
            boxes = []
            style = d["style"]

            if style == "yellow_din":
                y0_ig, y0_yt = d.get("crop", (0.20, 0.16))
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

            elif style == "yellow_impact":
                y0_ig, y0_yt = d.get("crop", (0.20, 0.16))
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

            elif style == "cyan_fade":
                pad_ig, pad_yt = d.get("pad", (180, 110))
                im = fit_shifted_down(raw, pad_ig if ig else pad_yt, bg_col=(3, 9, 18))
                ramp(im, t - 40, t + 365, alpha=245, col=(3, 9, 18))
                ImageDraw.Draw(im).rectangle((56, t - 4, 68, t + 292), fill="#42c8f2")
                boxes.append(draw_text(im, mask, L1, "din", 150, 96, t + 2, width=930, anchor="lt", color="#ffffff", stroke=2))
                boxes.append(draw_text(im, mask, L2, "din", 150, 96, t + 148, width=930, anchor="lt", color="#55d4f9", stroke=2))

            elif style == "stacked_boxes":
                pad_ig, pad_yt = d.get("pad", (180, 110))
                im = fit_shifted_down(raw, pad_ig if ig else pad_yt, bg_col=(5, 9, 16))
                ramp(im, t - 40, t + 370, alpha=235, col=(5, 9, 16))
                boxes.append(draw_pill_text(im, mask, L1, "din", 142, 540, t + 4, "#ffdc00", "#111418", width=980, pad_x=32, pad_y=12))
                boxes.append(draw_pill_text(im, mask, L2, "din", 142, 540, t + 162, "#d61820", "#ffffff", width=980, pad_x=36, pad_y=12))

            elif style == "bottom_heavy":
                im, mask, boxes = build_bottom_title(raw, B1, B2, B3, ig, font="heavy", mid_col="#55d4f9",
                                                     y1_ig=d.get("y1_ig", 0.78), y1_yt=d.get("y1_yt", 0.86))

            elif style == "bottom_impact":
                im, mask, boxes = build_bottom_title(raw, B1, B2, B3, ig, font="impact", mid_col="#ffd836",
                                                     y1_ig=d.get("y1_ig", 0.82), y1_yt=d.get("y1_yt", 0.90))

            min_y = min(b["box"][1] for b in boxes)
            max_y = max(b["box"][3] for b in boxes)
            min_x = min(b["box"][0] for b in boxes)
            max_x = max(b["box"][2] for b in boxes)
            assert min_x >= 35 and max_x <= 1045, f"{group_key}-{k} {platform} horiz {min_x}..{max_x}"
            if ig:
                assert min_y >= 240 and max_y <= 1620, f"{group_key}-{k} IG vert {min_y}..{max_y}"
            else:
                assert min_y >= 70 and max_y <= 1850, f"{group_key}-{k} YT vert {min_y}..{max_y}"

            out_png = OUT / f"{group_key}-{k}-{platform}.png"
            rgb = im.convert("RGB")
            rgb.save(out_png)
            out_jpg = out_png.with_suffix(".jpg")
            rgb.save(out_jpg, quality=93, subsampling=0)
            assert out_jpg.stat().st_size < 2_000_000, f"{out_jpg} > 2MB"

            records.append({
                "short": group_key,
                "design": k,
                "platform": platform,
                "path": str(out_png),
                "jpg_path": str(out_jpg),
                "sha256": sha256_file(out_png),
                "jpg_sha256": sha256_file(out_jpg),
                "bytes": out_png.stat().st_size,
                "jpg_bytes": out_jpg.stat().st_size,
                "source": "google" if k.startswith("G") else "codex",
                "comparison_eligible": True,
            })

    # Editor-only QC sheets
    cols = min(3, len(designs_cfg))
    rows_n = (len(designs_cfg) + cols - 1) // cols
    for platform in ("instagram", "youtube"):
        sheet = Image.new("RGB", (cols * 540, rows_n * 520), "#101824")
        dr = ImageDraw.Draw(sheet)
        for i, d in enumerate(designs_cfg):
            k = d["design"]
            im = Image.open(OUT / f"{group_key}-{k}-{platform}.png")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            x = (i % cols) * 540 + 10
            y = (i // cols) * 515 + 28
            sheet.paste(im, (x, y))
            dr.text((x + 4, y - 20), f"{group_key}-{k} ({platform})", fill="white")
            if platform == "instagram":
                grid = Image.open(OUT / f"{group_key}-{k}-{platform}.png").crop((0, 240, 1080, 1680))
                grid.thumbnail((240, 320), Image.Resampling.LANCZOS)
                sheet.paste(grid, (x + 280, y + 60))
                dr.text((x + 284, y + 40), "IG 3:4 grid", fill="#9ad8ff")
        sheet.save(W / f"qc-sheet-{group_key}-{platform}.jpg", quality=94)

    return records


def main():
    s2_designs = [
        {"design": "A",  "style": "yellow_din",    "crop": (0.18, 0.14)},
        {"design": "B",  "style": "bottom_heavy",  "y1_ig": 0.78, "y1_yt": 0.86},
        {"design": "C",  "style": "cyan_fade",     "pad": (160, 90)},
        {"design": "G1", "style": "yellow_impact", "crop": (0.18, 0.14)},
        {"design": "G2", "style": "bottom_impact", "y1_ig": 0.82, "y1_yt": 0.90},
        {"design": "G3", "style": "stacked_boxes", "pad": (160, 90)},
    ]
    s3_designs = [
        {"design": "A",  "style": "bottom_heavy", "y1_ig": 0.78, "y1_yt": 0.86},
        {"design": "B",  "style": "bottom_heavy", "y1_ig": 0.78, "y1_yt": 0.86},
        {"design": "G1", "style": "bottom_heavy", "y1_ig": 0.78, "y1_yt": 0.86},
    ]
    all_rec = {
        "S2R2": build_group("S2R2", s2_designs, ("Pick The Gym With", "The Most Ripped People"), ("Pick The Gym", "With The Most", "Ripped People")),
        "S3R2": build_group("S3R2", s3_designs, ("Healthy Food Is Cheaper", "Than Junk Food"), ("Healthy Food", "Is Cheaper Than", "Junk Food")),
    }
    (O / "manifest-private.json").write_text(json.dumps(all_rec, indent=2) + "\n")
    print("Built 18 Round 2 paired covers + 4 QC sheets in:", O)


if __name__ == "__main__":
    main()
