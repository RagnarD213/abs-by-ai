#!/usr/bin/env python3
"""DS-98 The Only 5 Machines You Need At The Gym — 8-option blind cover builder.

Builds paired Instagram (safe inside y=240..1620 for 3:4 profile crop) and
YouTube Shorts (full 1080x1920, no dead top cap) covers for 5 Codex designs
(A, B, C, D, E) and 3 native Antigravity/Gemini designs (G1, G2, G3).
Real studio cutout pixels (studio-white-49_CUTOUT.png) are preserved unaltered
on design C (marked comparison_eligible=False for blind.py).
"""
from pathlib import Path
import hashlib
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Users/danrrose/Projects/_edit_work/DS-98-setup")
S = W / "sources"
O = ROOT / "Short-form video content/covers/review/ds98-five-machines-20261129"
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


def crop_frac_and_fit(im: Image.Image, y0_frac: float, y1_frac: float, target_size: tuple[int, int], cx: float = 0.5, cy: float = 0.5) -> Image.Image:
    w, h = im.size
    sub = im.crop((0, int(h * y0_frac), w, int(h * y1_frac)))
    return ImageOps.fit(sub, target_size, method=Image.Resampling.LANCZOS, centering=(cx, cy)).convert("RGBA")


def place_below_band(raw: Image.Image, band_bottom: int, y0_frac: float, y1_frac: float, cy: float = 0.35) -> Image.Image:
    target_h = 1920 - band_bottom
    p = crop_frac_and_fit(raw, y0_frac, y1_frac, (1080, target_h), cy=cy)
    canvas = Image.new("RGBA", SIZE, (10, 12, 16, 255))
    canvas.alpha_composite(p, (0, band_bottom))
    return canvas


def build_all():
    records = []
    # Top 2-line headline (Title Case, Dan 2026-10-28 rule)
    L1 = "The Only 5 Machines"
    L2 = "You Need At The Gym"
    # Bottom 3-line balanced headline (Dan 2026-10-27 bottom-title rule)
    B1 = "The Only 5"
    B2 = "Machines You Need"
    B3 = "At The Gym"

    # Real studio cutout for Design C (original real pixels preserved; full lower edge flush to canvas bottom)
    cut_path = ROOT / "photos/finalized social media photos/_cutouts/studio-white-49_CUTOUT.png"
    real_cut_orig = Image.open(cut_path).convert("RGBA")
    bbox = real_cut_orig.getchannel("A").getbbox()
    real_cut_tight = real_cut_orig.crop(bbox)

    designs = ["A", "B", "C", "D", "E", "G1", "G2", "G3"]

    for k in designs:
        for platform in ("instagram", "youtube"):
            ig = platform == "instagram"
            t = 258 if ig else 96
            mask = Image.new("L", SIZE, 0)
            boxes = []

            if k == "A":
                # Yellow top band + DIN Condensed black & red over AI Dan holding 5 fingers + all 5 machines
                raw = load_raw("A")
                if ig:
                    band_top = 242
                    band_bottom = 574
                    im = place_below_band(raw, band_bottom, 0.36, 1.0, cy=0.28)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "din", 162, 540, band_top + 26, width=990, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "din", 162, 540, band_top + 174, width=990, color="#b91f26"))
                else:
                    # YouTube Shorts: flush yellow band from y=0 (no dead black cap), text safely below y=72
                    band_bottom = 428
                    im = place_below_band(raw, band_bottom, 0.34, 1.0, cy=0.28)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "din", 166, 540, 74, width=990, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "din", 166, 540, 228, width=990, color="#b91f26"))

            elif k == "B":
                # Dark moody lat pull-down + vertical cyan accent bar + left-aligned white/cyan DIN (DS-78 X1 family)
                raw = load_raw("B")
                im = crop_frac_and_fit(raw, 0.0 if ig else 0.09, 1.0, SIZE, cy=0.5)
                ramp(im, t - 40, t + 365, alpha=245, col=(3, 9, 18))
                ImageDraw.Draw(im).rectangle((56, t - 4, 68, t + 292), fill="#42c8f2")
                boxes.append(draw_text(im, mask, L1, "din", 150, 96, t + 2, width=930, anchor="lt", color="#ffffff", stroke=2))
                boxes.append(draw_text(im, mask, L2, "din", 150, 96, t + 148, width=930, anchor="lt", color="#55d4f9", stroke=2))

            elif k == "C":
                # Real studio cutout (original pixels preserved, crisp white keyline, FLUSH to bottom y=1920)
                raw_bg = load_raw("Cbg")
                im = crop_frac_and_fit(raw_bg, 0.02 if ig else 0.12, 1.0, SIZE, cy=0.5)
                cut = real_cut_tight.copy()
                # Scale so head sits cleanly below the top title block and thighs run flush to y=1920 (abs well above y=1680)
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
                cx = (1080 - cut.width) // 2 + 16
                cy = 1920 - cut.height
                im.alpha_composite(ol, (cx, cy))
                im.alpha_composite(cut, (cx, cy))
                ramp(im, t - 40, t + 345, alpha=240, col=(7, 11, 18))
                ImageDraw.Draw(im).rectangle((54, t - 4, 70, t + 286), fill="#ec3e3a")
                boxes.append(draw_text(im, mask, L1, "heavy", 128, 96, t + 8, width=930, anchor="lt", color="#ffffff", stroke=2))
                boxes.append(draw_text(im, mask, L2, "heavy", 128, 96, t + 146, width=930, anchor="lt", color="#ffd836", stroke=2))

            elif k == "D":
                # Big bottom-title layout (Dan 2026-10-27 rule: larger picture, no eyebrow pill, huge 3-line bottom text, abs clear)
                raw = load_raw("D")
                if ig:
                    # Seamless 9:16 framing: pad top cleanly with soft blurred ceiling from the same photo so hair sits below y=275
                    p_ig = crop_frac_and_fit(raw, 0.01, 0.78, (1080, 1460), cy=0.20)
                    top_pad = p_ig.crop((0, 0, 1080, 220)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
                    im = Image.new("RGBA", SIZE, (6, 10, 16, 255))
                    im.alpha_composite(top_pad, (0, 0))
                    im.alpha_composite(p_ig, (0, 210))
                    # Subtle top vignette so top 240 blends naturally on 9:16
                    ramp(im, 0, 240, alpha=140, col=(6, 10, 16))
                else:
                    im = crop_frac_and_fit(raw, 0.02, 0.84, SIZE, cy=0.25)
                y = 1218 if ig else 1375
                ramp(im, y - 165, y + 40, alpha=248, bottom=True, col=(6, 10, 16))
                s_scale = 0.87 if ig else 1.0
                boxes.append(draw_text(im, mask, B1, "heavy", int(146 * s_scale), 540, y, width=970, color="#ffffff", stroke=3))
                boxes.append(draw_text(im, mask, B2, "heavy", int(152 * s_scale), 540, y + int(134 * s_scale), width=970, color="#55d4f9", stroke=3))
                boxes.append(draw_text(im, mask, B3, "heavy", int(146 * s_scale), 540, y + int(272 * s_scale), width=970, color="#ffffff", stroke=3))

            elif k == "E":
                # Dark 5-spotlight gym hall + centered Impact white & cyan (DS-01 winning look)
                raw = load_raw("E")
                im = crop_frac_and_fit(raw, 0.0 if ig else 0.11, 1.0, SIZE, cy=0.5)
                ramp(im, t - 40, t + 365, alpha=248, col=(3, 8, 16))
                boxes.append(draw_text(im, mask, L1, "impact", 122, 540, t + 8, width=980, color="#ffffff", stroke=4))
                boxes.append(draw_text(im, mask, L2, "impact", 122, 540, t + 148, width=980, color="#4ce0ff", stroke=4))

            elif k == "G1":
                # Native Antigravity #1: sunlit chest fly machine + deep warm top fade + high-contrast ivory & bright gold serif
                raw = load_raw("G1")
                im = crop_frac_and_fit(raw, 0.0 if ig else 0.09, 1.0, SIZE, cy=0.5)
                ramp(im, t - 30, t + 425, alpha=250, col=(14, 11, 8))
                boxes.append(draw_text(im, mask, L1, "serif", 106, 540, t + 10, width=970, color="#ffffff", stroke=4, stroke_fill="#120d08"))
                boxes.append(draw_text(im, mask, L2, "serif", 106, 540, t + 136, width=970, color="#ffd454", stroke=4, stroke_fill="#120d08"))
                ImageDraw.Draw(im).rectangle((320, t + 278, 760, t + 286), fill="#ffd454")

            elif k == "G2":
                # Native Antigravity #2: leg press + 5 fingers, cleanly framed below solid cobalt header bar
                raw = load_raw("G2")
                if ig:
                    band_top = 242
                    band_bottom = 572
                    im = place_below_band(raw, band_bottom, 0.23, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#133ea8")
                    boxes.append(draw_text(im, mask, L1, "impact", 120, 540, band_top + 28, width=980, color="#ffffff"))
                    boxes.append(draw_text(im, mask, L2, "impact", 120, 540, band_top + 168, width=980, color="#ffe047"))
                else:
                    # YouTube Shorts: flush cobalt bar from y=0 (no dead black sliver), text safely below y=72
                    band_bottom = 424
                    im = place_below_band(raw, band_bottom, 0.21, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#133ea8")
                    boxes.append(draw_text(im, mask, L1, "impact", 122, 540, 74, width=980, color="#ffffff"))
                    boxes.append(draw_text(im, mask, L2, "impact", 122, 540, 218, width=980, color="#ffe047"))

            elif k == "G3":
                # Native Antigravity #3: kneeling cable crunch + big bottom-title layout (gold accent, abs clear, seamless full-bleed)
                raw = load_raw("G3")
                if ig:
                    # Seamless 9:16: keep original dark cable column at top, hair cleanly around y=380, abs at y=680..950, bottom text at y=1218..1610
                    im = crop_frac_and_fit(raw, 0.0, 0.96, SIZE, cy=0.35)
                else:
                    im = crop_frac_and_fit(raw, 0.0, 1.0, SIZE, cy=0.35)
                y = 1218 if ig else 1375
                ramp(im, y - 165, y + 40, alpha=248, bottom=True, col=(6, 9, 14))
                s_scale = 0.87 if ig else 1.0
                boxes.append(draw_text(im, mask, B1, "impact", int(132 * s_scale), 540, y, width=970, color="#ffffff", stroke=4))
                boxes.append(draw_text(im, mask, B2, "impact", int(134 * s_scale), 540, y + int(132 * s_scale), width=970, color="#ffd836", stroke=4))
                boxes.append(draw_text(im, mask, B3, "impact", int(132 * s_scale), 540, y + int(268 * s_scale), width=970, color="#ffffff", stroke=4))

            # Geometry assertions (enforced in code)
            min_y = min(b["box"][1] for b in boxes)
            max_y = max(b["box"][3] for b in boxes)
            min_x = min(b["box"][0] for b in boxes)
            max_x = max(b["box"][2] for b in boxes)
            assert min_x >= 35 and max_x <= 1045, f"{k} {platform} horizontal overflow: {min_x}..{max_x}"
            if ig:
                assert min_y >= 240 and max_y <= 1620, f"{k} IG vertical out of safe band 240..1620: {min_y}..{max_y}"
            else:
                assert min_y >= 70 and max_y <= 1850, f"{k} YT vertical out of safe band 70..1850: {min_y}..{max_y}"

            out_png = OUT / f"{k}-{platform}.png"
            rgb = im.convert("RGB")
            rgb.save(out_png)
            mask.save(OUT / f"{k}-{platform}.mask.png")
            out_jpg = out_png.with_suffix(".jpg")
            rgb.save(out_jpg, quality=93, subsampling=0)
            assert out_jpg.stat().st_size < 2_000_000, f"{out_jpg} exceeds 2MB"

            records.append(
                {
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

    (O / "manifest-private.json").write_text(json.dumps(records, indent=2) + "\n")

    # Editor-only visual QC contact sheets (pre-blind, kept in internal workdir)
    for platform in ("instagram", "youtube"):
        sheet = Image.new("RGB", (2160, 1040), "#101824")
        d = ImageDraw.Draw(sheet)
        for i, k in enumerate(designs):
            im = Image.open(OUT / f"{k}-{platform}.png")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            x = (i % 4) * 540 + 10
            y = (i // 4) * 515 + 28
            sheet.paste(im, (x, y))
            d.text((x + 4, y - 20), f"{k} ({platform})", fill="white")
            if platform == "instagram":
                grid = Image.open(OUT / f"{k}-{platform}.png").crop((0, 240, 1080, 1680))
                grid.thumbnail((240, 320), Image.Resampling.LANCZOS)
                sheet.paste(grid, (x + 280, y + 60))
                d.text((x + 284, y + 40), "IG 3:4 grid", fill="#9ad8ff")
        sheet.save(W / f"qc-sheet-{platform}.jpg", quality=94)

    print("Built 16 paired DS-98 covers + QC sheets in:", O)


if __name__ == "__main__":
    build_all()
