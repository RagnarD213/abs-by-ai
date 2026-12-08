#!/usr/bin/env python3
"""Build 5 distinct Round 2 cover alternatives (R2-A through R2-E) for DS-82 ("The Only 3 Leg Exercises I Do Every Week").
Uses Dan's photorealistically retouched, rich-color real gym exercise photos (R2_legpress, R2_glutebridge, R2_hamcurl)
across 5 genuinely different non-stack layouts, paired for YouTube (9:16) and Instagram (3:4 grid-safe).
"""
from pathlib import Path
import json
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "Media/ds82-setup-20261206"
RET = W / "retouched"
SRC = W / "sources"
OUT = W / "rendered_r2"
OUT.mkdir(parents=True, exist_ok=True)

CUTOUT = ROOT / "photos/finalized social media photos/_cutouts/studio-blue-247_CUTOUT.png"
IMPACT = "/System/Library/Fonts/Supplemental/Impact.ttf"
POPPINS_BOLD = str(ROOT / ".claude/skills/_shared/hyperframes/assets/Poppins-Bold.ttf")
if not Path(POPPINS_BOLD).exists():
    POPPINS_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

LINE1 = "The Only 3 Leg"
LINE2 = "Exercises I Do"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(path, text, max_w, max_size, min_size=44):
    for s in range(max_size, min_size - 1, -2):
        f = load_font(path, s)
        box = f.getbbox(text)
        if box[2] - box[0] <= max_w:
            return f
    return load_font(path, min_size)


def draw_centered_text(draw, y, text, font, fill, stroke_w=0, stroke_fill=(0, 0, 0), shadow=None):
    box = font.getbbox(text)
    tw, th = box[2] - box[0], box[3] - box[1]
    x = round((1080 - tw) / 2) - box[0]
    yy = y - box[1]
    if shadow:
        sx, sy, sfill = shadow
        draw.text((x + sx, yy + sy), text, font=font, fill=sfill)
    if stroke_w > 0:
        draw.text((x, yy), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=stroke_fill)
    else:
        draw.text((x, yy), text, font=font, fill=fill)
    return th


def fit_cover(im, w, h, anchor_x=0.5, anchor_y=0.5):
    iw, ih = im.size
    scale = max(w / iw, h / ih)
    nw, nh = round(iw * scale), round(ih * scale)
    r = im.resize((nw, nh), Image.LANCZOS)
    x0 = max(0, min(nw - w, round((nw - w) * anchor_x)))
    y0 = max(0, min(nh - h, round((nh - h) * anchor_y)))
    return r.crop((x0, y0, x0 + w, y0 + h))


def paste_rounded_card(canvas, img, box, radius=22, border_color=(255, 212, 59), border_w=5,
                       anchor_x=0.5, anchor_y=0.5, label=None, label_bg=(12, 14, 18),
                       label_fg=(255, 212, 59), label_pos="bl", badge_num=None, badge_bg=(206, 20, 24)):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    card = fit_cover(img, w, h, anchor_x=anchor_x, anchor_y=anchor_y).convert("RGBA")

    # Rounded mask
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)

    # Subtle bottom dark gradient inside card when label is at bottom
    if label:
        arr = np.zeros((h, w, 4), dtype=np.uint8)
        arr[:, :, :3] = 8
        ys = np.arange(h)
        gh = min(130, int(h * 0.42))
        if label_pos in ("bl", "br", "bc"):
            start = h - gh
            t = np.clip((ys - start) / max(1, gh), 0.0, 1.0)
            arr[:, :, 3] = (205 * (t ** 1.35)).astype(np.uint8)[:, None]
        else:
            t = np.clip(1.0 - ys / max(1, gh), 0.0, 1.0)
            arr[:, :, 3] = (205 * (t ** 1.35)).astype(np.uint8)[:, None]
        card = Image.alpha_composite(card, Image.fromarray(arr))

    # Draw outer border on canvas first
    rgba = canvas.convert("RGBA")
    if border_w > 0 and border_color is not None:
        bd = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        ImageDraw.Draw(bd).rounded_rectangle(
            [x0 - border_w, y0 - border_w, x1 + border_w, y1 + border_w],
            radius=radius + border_w, fill=border_color + (255,)
        )
        rgba = Image.alpha_composite(rgba, bd)

    layer = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    layer.paste(card, (x0, y0), mask)
    rgba = Image.alpha_composite(rgba, layer)

    if label:
        d = ImageDraw.Draw(rgba)
        fsize = 30 if w < 540 else 36
        lf = fit_font(POPPINS_BOLD, label, w - 48, fsize, 22)
        lb = lf.getbbox(label)
        lw, lh = lb[2] - lb[0], lb[3] - lb[1]
        pad_x, pad_y = 14, 8
        if label_pos == "bl":
            px0 = x0 + 16
            py0 = y1 - lh - pad_y * 2 - 12
        elif label_pos == "tl":
            px0 = x0 + 16
            py0 = y0 + 14
        elif label_pos == "br":
            px0 = x1 - lw - pad_x * 2 - 16
            py0 = y1 - lh - pad_y * 2 - 12
        else:
            px0 = x0 + round((w - lw - pad_x * 2) / 2)
            py0 = y1 - lh - pad_y * 2 - 12
        d.rounded_rectangle([px0, py0, px0 + lw + pad_x * 2, py0 + lh + pad_y * 2],
                            radius=10, fill=label_bg + (235,))
        d.text((px0 + pad_x - lb[0], py0 + pad_y - lb[1]), label, font=lf, fill=label_fg + (255,))

    if badge_num is not None:
        d = ImageDraw.Draw(rgba)
        r = 28
        cx, cy = x0 + 42, y0 + 42
        d.ellipse([cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3], fill=(255, 255, 255, 255))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=badge_bg + (255,))
        nf = load_font(IMPACT, 38)
        nb = nf.getbbox(str(badge_num))
        nw, nh = nb[2] - nb[0], nb[3] - nb[1]
        d.text((cx - nw // 2 - nb[0], cy - nh // 2 - nb[1]), str(badge_num), font=nf, fill=(255, 255, 255, 255))

    return rgba.convert("RGB")


def save_pair(opt_id, ig_im, yt_im):
    ig_png = OUT / f"{opt_id}-ig.png"
    ig_jpg = OUT / f"{opt_id}-ig.jpg"
    yt_png = OUT / f"{opt_id}-yt.png"
    yt_jpg = OUT / f"{opt_id}-yt.jpg"
    ig_im.save(ig_png)
    ig_im.save(ig_jpg, quality=92)
    yt_im.save(yt_png)
    yt_im.save(yt_jpg, quality=90)
    assert yt_jpg.stat().st_size < 1_900_000, (opt_id, yt_jpg.stat().st_size)
    return {
        "id": opt_id,
        "ig_png": str(ig_png),
        "ig_jpg": str(ig_jpg),
        "yt_png": str(yt_png),
        "yt_jpg": str(yt_jpg),
    }


def load_retouched():
    lp = Image.open(RET / "R2_legpress.png").convert("RGB")
    gb = Image.open(RET / "R2_glutebridge.png").convert("RGB")
    hc = Image.open(RET / "R2_hamcurl.png").convert("RGB")
    return lp, gb, hc


def make_r2a(lp, gb, hc):
    """R2-A: 1 Big Hero Top (Leg Press) + 2 Side-by-Side Bottom (Glute Bridge + Hamstring Curls), Obsidian & Gold."""
    bg = Image.open(SRC / "C5_slate_bg.png").convert("RGB")
    outs = {}
    for mode in ("ig", "yt"):
        canvas = fit_cover(bg, 1080, 1920)
        d = ImageDraw.Draw(canvas)
        if mode == "ig":
            ty = 262
            f1 = fit_font(IMPACT, LINE1, 980, 144)
            f2 = fit_font(IMPACT, LINE2, 980, 144)
            h1 = draw_centered_text(d, ty, LINE1, f1, (255, 214, 62), stroke_w=4, stroke_fill=(8, 10, 14))
            h2 = draw_centered_text(d, ty + h1 + 18, LINE2, f2, (255, 255, 255), stroke_w=4, stroke_fill=(8, 10, 14))
            ry = ty + h1 + 18 + h2 + 22
            d.rectangle([38, ry, 1042, ry + 7], fill=(255, 214, 62))
            hero_y0, hero_y1 = ry + 26, ry + 564
            bot_y0, bot_y1 = hero_y1 + 24, 1666
        else:
            ty = 76
            f1 = fit_font(IMPACT, LINE1, 1000, 154)
            f2 = fit_font(IMPACT, LINE2, 1000, 154)
            h1 = draw_centered_text(d, ty, LINE1, f1, (255, 214, 62), stroke_w=4, stroke_fill=(8, 10, 14))
            h2 = draw_centered_text(d, ty + h1 + 20, LINE2, f2, (255, 255, 255), stroke_w=4, stroke_fill=(8, 10, 14))
            ry = ty + h1 + 20 + h2 + 28
            d.rectangle([38, ry, 1042, ry + 8], fill=(255, 214, 62))
            hero_y0, hero_y1 = ry + 32, ry + 850
            bot_y0, bot_y1 = hero_y1 + 28, 1848

        canvas = paste_rounded_card(canvas, lp, (38, hero_y0, 1042, hero_y1), radius=24,
                                    border_color=(255, 214, 62), border_w=5, anchor_x=0.62, anchor_y=0.58,
                                    label="1. LEG PRESS", label_bg=(12, 14, 18), label_fg=(255, 214, 62))
        canvas = paste_rounded_card(canvas, gb, (38, bot_y0, 526, bot_y1), radius=24,
                                    border_color=(255, 214, 62), border_w=5, anchor_x=0.72, anchor_y=0.42,
                                    label="2. GLUTE BRIDGE", label_bg=(12, 14, 18), label_fg=(255, 214, 62))
        canvas = paste_rounded_card(canvas, hc, (554, bot_y0, 1042, bot_y1), radius=24,
                                    border_color=(255, 214, 62), border_w=5, anchor_x=0.40, anchor_y=0.55,
                                    label="3. HAMSTRING CURLS", label_bg=(12, 14, 18), label_fg=(255, 214, 62))
        outs[mode] = canvas
    return save_pair("R2-A", outs["ig"], outs["yt"])


def make_r2b(lp, gb, hc):
    """R2-B: Dynamic Slanted / Diagonal Sports-Poster Panels, Cream Header Band + Black/Crimson Impact."""
    outs = {}
    for mode in ("ig", "yt"):
        canvas = Image.new("RGBA", (1080, 1920), (16, 16, 20, 255))
        if mode == "ig":
            band_y0, band_y1 = 240, 588
            top_a, top_b = 594, 965
            mid_a, mid_b = 965, 1320
            bot_a, bot_b = 1320, 1678
            slant = 52
        else:
            band_y0, band_y1 = 0, 396
            top_a, top_b = 404, 910
            mid_a, mid_b = 910, 1410
            bot_a, bot_b = 1410, 1920
            slant = 68

        # Define 3 interlocking slanted polygons spanning full width!
        poly1 = [(0, top_a), (1080, top_a), (1080, top_b - slant), (0, top_b + slant)]
        poly2 = [(0, top_b + slant), (1080, top_b - slant), (1080, mid_b + slant), (0, mid_b - slant)]
        poly3 = [(0, mid_b - slant), (1080, mid_b + slant), (1080, bot_b), (0, bot_b)]

        specs = [
            (lp, poly1, top_a, top_b + slant, 0.62, 0.56, "1", "LEG PRESS", (28, top_a + 18)),
            (gb, poly2, top_b - slant, mid_b + slant, 0.52, 0.44, "2", "GLUTE BRIDGE", (28, top_b + slant + 16)),
            (hc, poly3, mid_b - slant, bot_b, 0.36, 0.52, "3", "HAMSTRING CURLS", (28, bot_b - 76)),
        ]
        for im, poly, py0, py1, ax, ay, num, lbl, lbl_xy in specs:
            ph = max(200, py1 - py0)
            crop_im = fit_cover(im, 1080, ph, anchor_x=ax, anchor_y=ay).convert("RGBA")
            layer = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
            layer.paste(crop_im, (0, py0))
            mask = Image.new("L", (1080, 1920), 0)
            ImageDraw.Draw(mask).polygon(poly, fill=255)
            clipped = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
            clipped.paste(layer, (0, 0), mask)
            canvas = Image.alpha_composite(canvas, clipped)

        d = ImageDraw.Draw(canvas)
        # Bold angled slash dividers (crimson core + crisp white edge)
        for p_start, p_end in [((0, top_b + slant), (1080, top_b - slant)),
                               ((0, mid_b - slant), (1080, mid_b + slant))]:
            d.line([p_start, p_end], fill=(255, 255, 255, 255), width=16)
            d.line([p_start, p_end], fill=(214, 24, 30, 255), width=8)

        # Clean numbered athletic tags on each panel
        lf = load_font(POPPINS_BOLD, 34)
        nf = load_font(IMPACT, 36)
        for _, _, _, _, _, _, num, lbl, (lx, ly) in specs:
            lb = lf.getbbox(lbl)
            lw, lh = lb[2] - lb[0], lb[3] - lb[1]
            # Crimson circle + dark pill
            d.rounded_rectangle([lx, ly, lx + 64 + lw + 26, ly + 56], radius=28, fill=(14, 16, 20, 232))
            d.ellipse([lx + 4, ly + 4, lx + 52, ly + 52], fill=(214, 24, 30, 255))
            nb = nf.getbbox(num)
            d.text((lx + 28 - (nb[2] - nb[0]) // 2 - nb[0], ly + 28 - (nb[3] - nb[1]) // 2 - nb[1]),
                   num, font=nf, fill=(255, 255, 255, 255))
            d.text((lx + 64 - lb[0], ly + 28 - lh // 2 - lb[1]), lbl, font=lf, fill=(255, 255, 255, 255))

        # Cream editorial header band
        d.rectangle([0, band_y0, 1080, band_y1], fill=(247, 245, 238, 255))
        d.rectangle([0, band_y1, 1080, band_y1 + 8], fill=(214, 24, 30, 255))
        f1 = fit_font(IMPACT, LINE1, 980, 144)
        f2 = fit_font(IMPACT, LINE2, 980, 144)
        b1, b2 = f1.getbbox(LINE1), f2.getbbox(LINE2)
        h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
        gap = 20
        top = band_y0 + round((band_y1 - band_y0 - (h1 + gap + h2)) / 2)
        draw_centered_text(d, top, LINE1, f1, (18, 18, 22))
        draw_centered_text(d, top + h1 + gap, LINE2, f2, (214, 24, 30))

        outs[mode] = canvas.convert("RGB")
    return save_pair("R2-B", outs["ig"], outs["yt"])


def make_r2c(lp, gb, hc):
    """R2-C: Real Shredded Cutout Dan Foreground + 3 Retouched Exercise Cards Framed Around Him, Classic Yellow Band."""
    cut = Image.open(CUTOUT).convert("RGBA")
    cut = cut.crop(cut.getchannel("A").getbbox())
    # Warm rich color boost on real cutout so it harmonizes with retouched gym shots (preserving original real pixels!)
    rgb_c = cut.convert("RGB")
    rgb_c = ImageEnhance.Contrast(rgb_c).enhance(1.10)
    rgb_c = ImageEnhance.Color(rgb_c).enhance(1.12)
    rgb_c = ImageEnhance.Sharpness(rgb_c).enhance(1.15)
    cut = Image.merge("RGBA", (*rgb_c.split(), cut.getchannel("A")))

    def add_keyline(rgba, width=6):
        a = rgba.getchannel("A")
        dil = a.filter(ImageFilter.MaxFilter(width * 2 + 1))
        border = Image.new("RGBA", rgba.size, (255, 255, 255, 0))
        border.putalpha(dil)
        return Image.alpha_composite(border, rgba)

    bg = Image.open(SRC / "C5_slate_bg.png").convert("RGB")
    outs = {}
    for mode in ("ig", "yt"):
        canvas = fit_cover(bg, 1080, 1920)
        if mode == "ig":
            band_y0, band_y1 = 240, 584
            # 3 crisp exercise cards on left + top-right, shredded Dan standing large on bottom-right!
            c1_box = (26, 610, 536, 944)       # Leg Press top-left
            c2_box = (554, 610, 1054, 944)     # Glute Bridge top-right
            c3_box = (26, 964, 536, 1300)      # Hamstring Curls mid-left
            # Add a crisp stat / 3-exercise callout or expand cards cleanly:
            # Better: Stack ALL THREE cleanly down the LEFT 54% column (no empty bottom-left gap!) while shredded Dan stands BIG on the RIGHT 52% foreground!
            c1_box = (26, 608, 594, 946)
            c2_box = (26, 964, 594, 1302)
            c3_box = (26, 1320, 594, 1664)
            dan_h = 1090
            dan_x = 516
            dan_y = 656
        else:
            band_y0, band_y1 = 0, 392
            c1_box = (28, 422, 606, 892)
            c2_box = (28, 914, 606, 1384)
            c3_box = (28, 1406, 606, 1878)
            dan_h = 1420
            dan_x = 468
            dan_y = 540

        canvas = paste_rounded_card(canvas, lp, c1_box, radius=20, border_color=(255, 224, 51), border_w=4,
                                    anchor_x=0.58, anchor_y=0.56, label="1. LEG PRESS", label_bg=(12, 14, 18), label_fg=(255, 224, 51))
        canvas = paste_rounded_card(canvas, gb, c2_box, radius=20, border_color=(255, 224, 51), border_w=4,
                                    anchor_x=0.48, anchor_y=0.45, label="2. GLUTE BRIDGE", label_bg=(12, 14, 18), label_fg=(255, 224, 51))
        canvas = paste_rounded_card(canvas, hc, c3_box, radius=20, border_color=(255, 224, 51), border_w=4,
                                    anchor_x=0.38, anchor_y=0.55, label="3. HAMSTRING CURLS", label_bg=(12, 14, 18), label_fg=(255, 224, 51))

        # Place shredded real Dan cutout prominently on the right with subtle dark vignette + crisp white keyline
        cw, ch = cut.size
        nw = round(cw * dan_h / ch)
        c_res = cut.resize((nw, dan_h), Image.LANCZOS)
        c_key = add_keyline(c_res, width=5)
        rgba = canvas.convert("RGBA")
        # Soft drop shadow behind cutout for 3D depth
        shadow = Image.new("RGBA", c_key.size, (0, 0, 0, 0))
        sh_a = c_key.getchannel("A").filter(ImageFilter.GaussianBlur(14))
        shadow.putalpha(sh_a.point(lambda p: int(p * 0.65)))
        rgba.alpha_composite(shadow, (dan_x - 10, dan_y + 10))
        rgba.alpha_composite(c_key, (dan_x, dan_y))
        canvas = rgba.convert("RGB")

        d = ImageDraw.Draw(canvas)
        if mode == "ig":
            d.rectangle([0, 0, 1080, band_y0], fill=(12, 12, 14))
        d.rectangle([0, band_y0, 1080, band_y1], fill=(255, 224, 51))
        d.rectangle([0, band_y1, 1080, band_y1 + 8], fill=(14, 14, 18))
        f1 = fit_font(IMPACT, LINE1, 980, 142)
        f2 = fit_font(IMPACT, LINE2, 980, 142)
        b1, b2 = f1.getbbox(LINE1), f2.getbbox(LINE2)
        h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
        gap = 20
        top = band_y0 + round((band_y1 - band_y0 - (h1 + gap + h2)) / 2)
        draw_centered_text(d, top, LINE1, f1, (14, 14, 18))
        draw_centered_text(d, top + h1 + gap, LINE2, f2, (14, 14, 18))
        outs[mode] = canvas
    return save_pair("R2-C", outs["ig"], outs["yt"])


def make_r2d(lp, gb, hc):
    """R2-D: Staggered Editorial Offset Cards with Big Glowing Numbers (01 / 02 / 03), Soft Blue Light Navy/Cyan."""
    outs = {}
    for mode in ("ig", "yt"):
        arr = np.zeros((1920, 1080, 3), dtype=np.uint8)
        ys = np.linspace(0.0, 1.0, 1920)[:, None]
        arr[:, :, 0] = np.round(6 + 10 * np.sin(ys * 3.14159)).astype(np.uint8)
        arr[:, :, 1] = np.round(18 + 26 * np.sin(ys * 3.14159)).astype(np.uint8)
        arr[:, :, 2] = np.round(42 + 46 * np.sin(ys * 3.14159)).astype(np.uint8)
        canvas = Image.fromarray(arr, "RGB")
        d = ImageDraw.Draw(canvas)

        if mode == "ig":
            ty = 264
            f1 = fit_font(POPPINS_BOLD, LINE1, 980, 120)
            f2 = fit_font(POPPINS_BOLD, LINE2, 980, 120)
            h1 = draw_centered_text(d, ty, LINE1, f1, (255, 255, 255), shadow=(0, 6, (4, 10, 24)))
            h2 = draw_centered_text(d, ty + h1 + 20, LINE2, f2, (125, 211, 252), shadow=(0, 6, (4, 10, 24)))
            ry = ty + h1 + 20 + h2 + 24
            d.rectangle([34, ry, 1046, ry + 7], fill=(56, 189, 248))
            y0 = ry + 24
            ch, gap = 330, 22
        else:
            ty = 78
            f1 = fit_font(POPPINS_BOLD, LINE1, 1000, 128)
            f2 = fit_font(POPPINS_BOLD, LINE2, 1000, 128)
            h1 = draw_centered_text(d, ty, LINE1, f1, (255, 255, 255), shadow=(0, 6, (4, 10, 24)))
            h2 = draw_centered_text(d, ty + h1 + 22, LINE2, f2, (125, 211, 252), shadow=(0, 6, (4, 10, 24)))
            ry = ty + h1 + 22 + h2 + 28
            d.rectangle([34, ry, 1046, ry + 8], fill=(56, 189, 248))
            y0 = ry + 32
            ch, gap = 468, 28

        # Staggered alternating left / right / left wide cards with big editorial 01 / 02 / 03 numbers in opposite margin!
        nf = load_font(IMPACT, 126 if mode == "yt" else 108)
        rows = [
            (lp, "01", "LEG PRESS", (30, y0, 884, y0 + ch), (904, y0 + ch // 2), 0.62, 0.56, "bl"),
            (gb, "02", "GLUTE BRIDGE", (196, y0 + ch + gap, 1050, y0 + 2 * ch + gap), (36, y0 + ch + gap + ch // 2), 0.50, 0.44, "br"),
            (hc, "03", "HAMSTRING CURLS", (30, y0 + 2 * (ch + gap), 884, y0 + 3 * ch + 2 * gap), (904, y0 + 2 * (ch + gap) + ch // 2), 0.38, 0.52, "bl"),
        ]
        for im, num, lbl, box, (nx, ncy), ax, ay, lpos in rows:
            canvas = paste_rounded_card(canvas, im, box, radius=24,
                                        border_color=(56, 189, 248), border_w=5, anchor_x=ax, anchor_y=ay,
                                        label=lbl, label_bg=(7, 20, 44), label_fg=(125, 211, 252), label_pos=lpos)
            d = ImageDraw.Draw(canvas)
            nb = nf.getbbox(num)
            nw, nh = nb[2] - nb[0], nb[3] - nb[1]
            tx = nx + round((146 - nw) / 2) - nb[0]
            ty_n = ncy - nh // 2 - nb[1]
            d.text((tx, ty_n + 6), num, font=nf, fill=(4, 12, 26))
            d.text((tx, ty_n), num, font=nf, fill=(56, 189, 248))
        outs[mode] = canvas
    return save_pair("R2-D", outs["ig"], outs["yt"])


def make_r2e(lp, gb, hc):
    """R2-E: Split-Around-Center Headline Ribbon (Leg Press + Glute Bridge ABOVE, Center Cut Title, Wide Hamstring Curls BELOW)."""
    outs = {}
    for mode in ("ig", "yt"):
        canvas = Image.new("RGB", (1080, 1920), (12, 14, 18))
        if mode == "ig":
            top_y0, top_y1 = 250, 742
            mid_y0, mid_y1 = 766, 1110
            bot_y0, bot_y1 = 1134, 1668
        else:
            top_y0, top_y1 = 26, 650
            mid_y0, mid_y1 = 678, 1076
            bot_y0, bot_y1 = 1104, 1888

        # Top Twin Cards (Leg Press + Glute Bridge) with clean head-safe framing
        canvas = paste_rounded_card(canvas, lp, (28, top_y0, 528, top_y1), radius=22,
                                    border_color=(255, 184, 34), border_w=4, anchor_x=0.78, anchor_y=0.58,
                                    label="1. LEG PRESS", label_bg=(12, 14, 18), label_fg=(255, 198, 56))
        canvas = paste_rounded_card(canvas, gb, (552, top_y0, 1052, top_y1), radius=22,
                                    border_color=(255, 184, 34), border_w=4, anchor_x=0.74, anchor_y=0.40,
                                    label="2. GLUTE BRIDGE", label_bg=(12, 14, 18), label_fg=(255, 198, 56))

        # Bottom Wide Showcase Card (Hamstring Curls)
        canvas = paste_rounded_card(canvas, hc, (28, bot_y0, 1052, bot_y1), radius=22,
                                    border_color=(255, 184, 34), border_w=4, anchor_x=0.40, anchor_y=0.54,
                                    label="3. HAMSTRING CURLS", label_bg=(12, 14, 18), label_fg=(255, 198, 56))

        # Bold Center-Cut Headline Ribbon
        d = ImageDraw.Draw(canvas)
        d.rectangle([0, mid_y0, 1080, mid_y1], fill=(14, 16, 22))
        d.rectangle([0, mid_y0, 1080, mid_y0 + 7], fill=(255, 184, 34))
        d.rectangle([0, mid_y1 - 7, 1080, mid_y1], fill=(255, 184, 34))
        f1 = fit_font(IMPACT, LINE1, 1000, 146)
        f2 = fit_font(IMPACT, LINE2, 1000, 146)
        b1, b2 = f1.getbbox(LINE1), f2.getbbox(LINE2)
        h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
        gap = 18
        top = mid_y0 + round((mid_y1 - mid_y0 - (h1 + gap + h2)) / 2)
        draw_centered_text(d, top, LINE1, f1, (255, 255, 255), stroke_w=4, stroke_fill=(0, 0, 0))
        draw_centered_text(d, top + h1 + gap, LINE2, f2, (255, 196, 46), stroke_w=4, stroke_fill=(0, 0, 0))

        outs[mode] = canvas
    return save_pair("R2-E", outs["ig"], outs["yt"])


def main():
    lp, gb, hc = load_retouched()
    builders = [
        ("R2-A", make_r2a, "Hero + Twin Grid (Big Leg Press hero on top, Glute Bridge + Hamstring Curls side by side below; obsidian & gold)"),
        ("R2-B", make_r2b, "Diagonal Sports-Poster Slashes (Dynamic angled full-bleed panels with crimson slash dividers; cream/black/red header)"),
        ("R2-C", make_r2c, "Shredded Foreground Dan + 3 Exercise Showcase (Real studio cutout on right beside all 3 retouched exercises; bold yellow band)"),
        ("R2-D", make_r2d, "Staggered Editorial Offset Cards (Alternating left/right wide cards with oversized 01/02/03 numbers; Soft Blue Light navy/cyan)"),
        ("R2-E", make_r2e, "Center-Cut Headline Ribbon (Leg Press + Glute Bridge above, bold title cutting across the middle, wide Hamstring Curls below)"),
    ]
    manifest = []
    for cid, fn, desc in builders:
        row = fn(lp, gb, hc)
        row["desc"] = desc
        manifest.append(row)
        print("BUILT", cid, flush=True)
    (W / "manifest-r2.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print("ALL_5_R2_COVERS_BUILT", flush=True)


if __name__ == "__main__":
    main()
