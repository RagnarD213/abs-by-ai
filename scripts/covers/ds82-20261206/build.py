#!/usr/bin/env python3
"""Compose all 8 distinct DS-82 cover designs (IG 3:4-safe + YT full 9:16) with code-set Title Case copy.
Every option uses the exact same headline ("The Only 3 Leg / Exercises I Do") with 8 genuinely different layouts,
palettes, and visual treatments. Real cutout C3 preserves 100% original person pixels.
"""
from pathlib import Path
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "Media/ds82-setup-20261206"
SRC = W / "sources"
OUT = W / "rendered"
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


def fit_font(path, text, max_w, max_size, min_size=48):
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


def fit_cover(im, w, h, anchor_y=0.5):
    iw, ih = im.size
    scale = max(w / iw, h / ih)
    nw, nh = round(iw * scale), round(ih * scale)
    r = im.resize((nw, nh), Image.LANCZOS)
    x0 = max(0, round((nw - w) / 2))
    y0 = max(0, min(nh - h, round((nh - h) * anchor_y)))
    return r.crop((x0, y0, x0 + w, y0 + h))


def add_top_gradient(canvas, y_start, y_end, color=(8, 12, 18), max_alpha=245):
    grad = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    arr = np.zeros((1920, 1080, 4), dtype=np.uint8)
    arr[:, :, 0] = color[0]
    arr[:, :, 1] = color[1]
    arr[:, :, 2] = color[2]
    ys = np.arange(1920)
    a = np.zeros(1920, dtype=np.float32)
    a[ys <= y_start] = max_alpha
    mid = (ys > y_start) & (ys < y_end)
    t = (ys[mid] - y_start) / max(1, (y_end - y_start))
    a[mid] = max_alpha * ((1.0 - t) ** 1.45)
    arr[:, :, 3] = np.clip(a, 0, 255).astype(np.uint8)[:, None]
    grad = Image.fromarray(arr, "RGBA")
    return Image.alpha_composite(canvas.convert("RGBA"), grad).convert("RGB")


def add_bottom_gradient(canvas, y_start, y_end, color=(8, 11, 16), max_alpha=245):
    arr = np.zeros((1920, 1080, 4), dtype=np.uint8)
    arr[:, :, 0] = color[0]
    arr[:, :, 1] = color[1]
    arr[:, :, 2] = color[2]
    ys = np.arange(1920)
    a = np.zeros(1920, dtype=np.float32)
    a[ys >= y_end] = max_alpha
    mid = (ys > y_start) & (ys < y_end)
    t = (ys[mid] - y_start) / max(1, (y_end - y_start))
    a[mid] = max_alpha * (t ** 1.35)
    arr[:, :, 3] = np.clip(a, 0, 255).astype(np.uint8)[:, None]
    grad = Image.fromarray(arr, "RGBA")
    return Image.alpha_composite(canvas.convert("RGBA"), grad).convert("RGB")


def save_pair(opt_id, ig_im, yt_im):
    ig_png = OUT / f"{opt_id}-ig.png"
    ig_jpg = OUT / f"{opt_id}-ig.jpg"
    yt_png = OUT / f"{opt_id}-yt.png"
    yt_jpg = OUT / f"{opt_id}-yt.jpg"
    ig_im.save(ig_png)
    ig_im.save(ig_jpg, quality=90)
    yt_im.save(yt_png)
    yt_im.save(yt_jpg, quality=88)
    assert yt_jpg.stat().st_size < 1_900_000, (opt_id, yt_jpg.stat().st_size)
    return {
        "id": opt_id,
        "ig_png": str(ig_png),
        "ig_jpg": str(ig_jpg),
        "yt_png": str(yt_png),
        "yt_jpg": str(yt_jpg),
    }


def make_c1():
    """C1 (Codex AI Dan #1): Active leg press in dark moody gym, white + electric cyan Impact on dark top fade."""
    src = Image.open(SRC / "C1_legpress_dark.png").convert("RGB")
    outs = {}
    for mode in ("ig", "yt"):
        canvas = Image.new("RGB", (1080, 1920), (8, 12, 18))
        if mode == "ig":
            # Keep Dan + leg press centered cleanly inside y=540..1670 (3:4 grid safe!)
            photo = fit_cover(src, 1080, 1520, anchor_y=0.68)
            canvas.paste(photo, (0, 240))
            canvas = add_top_gradient(canvas, 500, 740, color=(7, 11, 18), max_alpha=245)
            d = ImageDraw.Draw(canvas)
            f1 = fit_font(IMPACT, LINE1, 980, 146)
            f2 = fit_font(IMPACT, LINE2, 980, 146)
            h1 = draw_centered_text(d, 274, LINE1, f1, (255, 255, 255), stroke_w=5, stroke_fill=(4, 8, 14), shadow=(0, 8, (0, 0, 0)))
            draw_centered_text(d, 274 + h1 + 26, LINE2, f2, (56, 205, 255), stroke_w=5, stroke_fill=(4, 8, 14), shadow=(0, 8, (0, 0, 0)))
        else:
            photo = fit_cover(src, 1080, 1920, anchor_y=0.62)
            canvas.paste(photo, (0, 0))
            canvas = add_top_gradient(canvas, 340, 620, color=(7, 11, 18), max_alpha=240)
            d = ImageDraw.Draw(canvas)
            f1 = fit_font(IMPACT, LINE1, 1000, 154)
            f2 = fit_font(IMPACT, LINE2, 1000, 154)
            h1 = draw_centered_text(d, 104, LINE1, f1, (255, 255, 255), stroke_w=5, stroke_fill=(4, 8, 14), shadow=(0, 8, (0, 0, 0)))
            draw_centered_text(d, 104 + h1 + 28, LINE2, f2, (56, 205, 255), stroke_w=5, stroke_fill=(4, 8, 14), shadow=(0, 8, (0, 0, 0)))
        outs[mode] = canvas
    return save_pair("C1", outs["ig"], outs["yt"])


def make_c2():
    """C2 (Codex AI Dan #2): 3-fingers confident gym portrait, DS-46 cream band + black/crimson Impact."""
    src = Image.open(SRC / "C2_three_fingers_gym.png").convert("RGB")
    outs = {}
    for mode in ("ig", "yt"):
        canvas = Image.new("RGB", (1080, 1920), (16, 13, 12))
        if mode == "ig":
            # Cream band y=240..600, Dan fills cleanly right below band (head ~640, abs ~1000-1420, 3:4 safe!)
            band_y0, band_y1 = 240, 600
            photo = fit_cover(src, 1080, 1520, anchor_y=0.92)
            canvas.paste(photo, (0, 400))
        else:
            band_y0, band_y1 = 0, 400
            photo = fit_cover(src, 1080, 1740, anchor_y=0.86)
            canvas.paste(photo, (0, 180))
        d = ImageDraw.Draw(canvas)
        d.rectangle([0, band_y0, 1080, band_y1], fill=(247, 245, 239))
        f1 = fit_font(IMPACT, LINE1, 980, 144)
        f2 = fit_font(IMPACT, LINE2, 980, 144)
        b1, b2 = f1.getbbox(LINE1), f2.getbbox(LINE2)
        h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
        gap = 22
        tot = h1 + gap + h2
        top = band_y0 + round((band_y1 - band_y0 - tot) / 2)
        draw_centered_text(d, top, LINE1, f1, (18, 18, 20))
        draw_centered_text(d, top + h1 + gap, LINE2, f2, (206, 20, 24))
        outs[mode] = canvas
    return save_pair("C2", outs["ig"], outs["yt"])


def make_c3():
    """C3 (Codex Real Photo Cutout): 100% original studio-blue-247 cutout with white keyline on Codex gym bg + yellow band."""
    bg = Image.open(SRC / "C3_gym_bg.png").convert("RGB")
    cut = Image.open(CUTOUT).convert("RGBA")
    bbox = cut.getchannel("A").getbbox()
    cut = cut.crop(bbox)

    def add_white_keyline(rgba, width=7):
        alpha = rgba.getchannel("A")
        dilated = alpha.filter(ImageFilter.MaxFilter(width * 2 + 1))
        border = Image.new("RGBA", rgba.size, (255, 255, 255, 0))
        border.putalpha(dilated)
        return Image.alpha_composite(border, rgba)

    outs = {}
    for mode in ("ig", "yt"):
        canvas = fit_cover(bg, 1080, 1920, anchor_y=0.58)
        if mode == "ig":
            band_y0, band_y1 = 240, 600
            target_h = 1280
            head_y = 636
        else:
            band_y0, band_y1 = 0, 400
            target_h = 1480
            head_y = 456
        d = ImageDraw.Draw(canvas)
        if mode == "ig":
            d.rectangle([0, 0, 1080, band_y0], fill=(12, 12, 14))
        d.rectangle([0, band_y0, 1080, band_y1], fill=(255, 214, 34))
        d.rectangle([0, band_y1, 1080, band_y1 + 8], fill=(18, 18, 20))

        cw, ch = cut.size
        nw = round(cw * target_h / ch)
        c_res = cut.resize((nw, target_h), Image.LANCZOS)
        c_key = add_white_keyline(c_res, width=6)
        cx = round((1080 - nw) / 2)
        rgba = canvas.convert("RGBA")
        rgba.alpha_composite(c_key, (cx, head_y))
        canvas = rgba.convert("RGB")

        d = ImageDraw.Draw(canvas)
        f1 = fit_font(IMPACT, LINE1, 980, 142)
        f2 = fit_font(IMPACT, LINE2, 980, 142)
        b1, b2 = f1.getbbox(LINE1), f2.getbbox(LINE2)
        h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
        gap = 22
        tot = h1 + gap + h2
        top = band_y0 + round((band_y1 - band_y0 - tot) / 2)
        draw_centered_text(d, top, LINE1, f1, (14, 14, 16))
        draw_centered_text(d, top + h1 + gap, LINE2, f2, (14, 14, 16))
        outs[mode] = canvas
    return save_pair("C3", outs["ig"], outs["yt"])


def make_c4():
    """C4 (Codex History-Guided #1): AI Dan 'Stop Squats' story-acting hook, bottom-title layout (Dan 2026-10-27)."""
    src = Image.open(SRC / "C4_stop_squats_story.png").convert("RGB")
    outs = {}
    for mode in ("ig", "yt"):
        canvas = Image.new("RGB", (1080, 1920), (10, 12, 16))
        if mode == "ig":
            # Photo sits cleanly in y=240..1680 so head & abs are huge at top, bottom title sits inside y=1260..1645!
            photo = fit_cover(src, 1080, 1520, anchor_y=0.22)
            canvas.paste(photo, (0, 210))
            canvas = add_bottom_gradient(canvas, 1130, 1440, color=(8, 10, 14), max_alpha=248)
            d = ImageDraw.Draw(canvas)
            f1 = fit_font(IMPACT, LINE1, 980, 144)
            f2 = fit_font(IMPACT, LINE2, 980, 144)
            h1 = draw_centered_text(d, 1300, LINE1, f1, (255, 255, 255), stroke_w=6, stroke_fill=(0, 0, 0), shadow=(0, 8, (0, 0, 0)))
            draw_centered_text(d, 1300 + h1 + 24, LINE2, f2, (255, 206, 46), stroke_w=6, stroke_fill=(0, 0, 0), shadow=(0, 8, (0, 0, 0)))
        else:
            photo = fit_cover(src, 1080, 1920, anchor_y=0.22)
            canvas.paste(photo, (0, 0))
            canvas = add_bottom_gradient(canvas, 1250, 1580, color=(8, 10, 14), max_alpha=248)
            d = ImageDraw.Draw(canvas)
            f1 = fit_font(IMPACT, LINE1, 1000, 154)
            f2 = fit_font(IMPACT, LINE2, 1000, 154)
            h1 = draw_centered_text(d, 1430, LINE1, f1, (255, 255, 255), stroke_w=6, stroke_fill=(0, 0, 0), shadow=(0, 8, (0, 0, 0)))
            draw_centered_text(d, 1430 + h1 + 26, LINE2, f2, (255, 206, 46), stroke_w=6, stroke_fill=(0, 0, 0), shadow=(0, 8, (0, 0, 0)))
        outs[mode] = canvas
    return save_pair("C4", outs["ig"], outs["yt"])


def make_c5():
    """C5 (Codex History-Guided #2): DS-54-style Real 3-Exercise Action Showcase on Codex dark slate backdrop."""
    bg = Image.open(SRC / "C5_slate_bg.png").convert("RGB")
    p1 = Image.open(SRC / "real_legpress.png").convert("RGB")
    p2 = Image.open(SRC / "real_glutebridge.png").convert("RGB")
    p3 = Image.open(SRC / "real_hamcurl.png").convert("RGB")
    panels = [
        (p1, "1. LEG PRESS"),
        (p2, "2. GLUTE BRIDGE"),
        (p3, "3. HAMSTRING CURLS"),
    ]
    outs = {}
    for mode in ("ig", "yt"):
        canvas = fit_cover(bg, 1080, 1920, anchor_y=0.5)
        d = ImageDraw.Draw(canvas)
        if mode == "ig":
            ty = 266
            f1 = fit_font(IMPACT, LINE1, 980, 144)
            f2 = fit_font(IMPACT, LINE2, 980, 144)
            h1 = draw_centered_text(d, ty, LINE1, f1, (250, 210, 74))
            h2 = draw_centered_text(d, ty + h1 + 20, LINE2, f2, (250, 248, 242))
            rule_y = ty + h1 + 20 + h2 + 24
            d.rectangle([36, rule_y, 1044, rule_y + 8], fill=(250, 210, 74))
            y_cur = rule_y + 24
            card_h = 312
            gap = 20
        else:
            ty = 82
            f1 = fit_font(IMPACT, LINE1, 1000, 152)
            f2 = fit_font(IMPACT, LINE2, 1000, 152)
            h1 = draw_centered_text(d, ty, LINE1, f1, (250, 210, 74))
            h2 = draw_centered_text(d, ty + h1 + 22, LINE2, f2, (250, 248, 242))
            rule_y = ty + h1 + 22 + h2 + 28
            d.rectangle([36, rule_y, 1044, rule_y + 8], fill=(250, 210, 74))
            y_cur = rule_y + 30
            card_h = 442
            gap = 24
        label_f = load_font(POPPINS_BOLD, 34 if mode == "ig" else 38)
        for im, lbl in panels:
            card_w = 1008
            img_r = fit_cover(im, card_w, card_h, anchor_y=0.5)
            # Crisp gold border around each real exercise frame
            d.rectangle([32, y_cur - 4, 36 + card_w + 4, y_cur + card_h + 4], fill=(250, 210, 74))
            canvas.paste(img_r, (36, y_cur))
            # Subtle dark pill badge bottom-left of each panel
            lb = label_f.getbbox(lbl)
            lw, lh = lb[2] - lb[0], lb[3] - lb[1]
            px0, py0 = 52, y_cur + card_h - lh - 26
            d.rounded_rectangle([px0 - 14, py0 - 8, px0 + lw + 16, py0 + lh + 10], radius=10, fill=(14, 16, 20))
            d.text((px0 - lb[0], py0 - lb[1]), lbl, font=label_f, fill=(250, 210, 74))
            y_cur += card_h + gap
        outs[mode] = canvas
    return save_pair("C5", outs["ig"], outs["yt"])


def make_g1():
    """G1 (Native #1): Bright modern gym 3-fingers portrait, Soft Blue Light navy header + cyan accent."""
    src = Image.open(SRC / "G1_three_fingers_bright.jpg").convert("RGB")
    outs = {}
    for mode in ("ig", "yt"):
        canvas = Image.new("RGB", (1080, 1920), (8, 22, 46))
        if mode == "ig":
            photo = fit_cover(src, 1080, 1680, anchor_y=0.65)
            canvas.paste(photo, (0, 240))
            band_y0, band_y1 = 240, 610
        else:
            photo = fit_cover(src, 1080, 1920, anchor_y=0.62)
            canvas.paste(photo, (0, 0))
            band_y0, band_y1 = 0, 440
        d = ImageDraw.Draw(canvas)
        # Soft Blue Light deep navy gradient header
        for y in range(band_y0, band_y1):
            t = (y - band_y0) / max(1, (band_y1 - band_y0))
            r = round(7 + 8 * t)
            g = round(20 + 22 * t)
            b = round(48 + 38 * t)
            d.line([(0, y), (1080, y)], fill=(r, g, b))
        d.rectangle([0, band_y1, 1080, band_y1 + 8], fill=(56, 189, 248))
        f1 = fit_font(POPPINS_BOLD, LINE1, 980, 120)
        f2 = fit_font(POPPINS_BOLD, LINE2, 980, 120)
        b1, b2 = f1.getbbox(LINE1), f2.getbbox(LINE2)
        h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
        gap = 26
        tot = h1 + gap + h2
        top = band_y0 + round((band_y1 - band_y0 - tot) / 2)
        if mode == "yt":
            top = max(top, 82)
        draw_centered_text(d, top, LINE1, f1, (255, 255, 255), shadow=(0, 6, (4, 12, 26)))
        draw_centered_text(d, top + h1 + gap, LINE2, f2, (125, 211, 252), shadow=(0, 6, (4, 12, 26)))
        outs[mode] = canvas
    return save_pair("G1", outs["ig"], outs["yt"])


def make_g2():
    """G2 (Native #2): Dramatic low-angle leg press spotlight + classic proven bold yellow band."""
    src = Image.open(SRC / "G2_legpress_lowangle.jpg").convert("RGB")
    outs = {}
    for mode in ("ig", "yt"):
        canvas = Image.new("RGB", (1080, 1920), (12, 12, 14))
        if mode == "ig":
            photo = fit_cover(src, 1080, 1520, anchor_y=0.68)
            canvas.paste(photo, (0, 320))
            band_y0, band_y1 = 240, 600
        else:
            photo = fit_cover(src, 1080, 1740, anchor_y=0.66)
            canvas.paste(photo, (0, 180))
            band_y0, band_y1 = 0, 400
        d = ImageDraw.Draw(canvas)
        d.rectangle([0, band_y0, 1080, band_y1], fill=(255, 224, 51))
        d.rectangle([0, band_y1, 1080, band_y1 + 8], fill=(16, 16, 18))
        f1 = fit_font(IMPACT, LINE1, 980, 142)
        f2 = fit_font(IMPACT, LINE2, 980, 142)
        b1, b2 = f1.getbbox(LINE1), f2.getbbox(LINE2)
        h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
        gap = 22
        tot = h1 + gap + h2
        top = band_y0 + round((band_y1 - band_y0 - tot) / 2)
        draw_centered_text(d, top, LINE1, f1, (12, 12, 14))
        draw_centered_text(d, top + h1 + gap, LINE2, f2, (12, 12, 14))
        outs[mode] = canvas
    return save_pair("G2", outs["ig"], outs["yt"])


def make_g3():
    """G3 (Native #3): Confident Dan pointing back at 3 sunlit leg machines, dark fade + white/amber Impact."""
    src = Image.open(SRC / "G3_three_machines_showcase.jpg").convert("RGB")
    outs = {}
    for mode in ("ig", "yt"):
        canvas = Image.new("RGB", (1080, 1920), (12, 12, 14))
        if mode == "ig":
            photo = fit_cover(src, 1080, 1560, anchor_y=0.64)
            canvas.paste(photo, (0, 260))
            canvas = add_top_gradient(canvas, 500, 740, color=(12, 12, 14), max_alpha=248)
            d = ImageDraw.Draw(canvas)
            f1 = fit_font(IMPACT, LINE1, 980, 146)
            f2 = fit_font(IMPACT, LINE2, 980, 146)
            h1 = draw_centered_text(d, 274, LINE1, f1, (255, 255, 255), stroke_w=5, stroke_fill=(0, 0, 0), shadow=(0, 8, (0, 0, 0)))
            draw_centered_text(d, 274 + h1 + 24, LINE2, f2, (255, 168, 38), stroke_w=5, stroke_fill=(0, 0, 0), shadow=(0, 8, (0, 0, 0)))
        else:
            photo = fit_cover(src, 1080, 1920, anchor_y=0.60)
            canvas.paste(photo, (0, 0))
            canvas = add_top_gradient(canvas, 340, 620, color=(12, 12, 14), max_alpha=245)
            d = ImageDraw.Draw(canvas)
            f1 = fit_font(IMPACT, LINE1, 1000, 154)
            f2 = fit_font(IMPACT, LINE2, 1000, 154)
            h1 = draw_centered_text(d, 104, LINE1, f1, (255, 255, 255), stroke_w=5, stroke_fill=(0, 0, 0), shadow=(0, 8, (0, 0, 0)))
            draw_centered_text(d, 104 + h1 + 26, LINE2, f2, (255, 168, 38), stroke_w=5, stroke_fill=(0, 0, 0), shadow=(0, 8, (0, 0, 0)))
        outs[mode] = canvas
    return save_pair("G3", outs["ig"], outs["yt"])


def main():
    builders = [
        ("C1", "codex", make_c1, "AI Dan pressing heavy leg press in moody cyan-lit dark gym (white/cyan headline)"),
        ("C2", "codex", make_c2, "AI Dan holding up 3 fingers in red-accented dark gym (cream band, black/red headline)"),
        ("C3", "codex", make_c3, "Real studio photo cutout with white keyline over 3 leg machines gym scene (yellow band)"),
        ("C4", "codex", make_c4, "AI Dan rejecting heavy squat barbell toward leg press (bottom-title white/gold layout)"),
        ("C5", "codex", make_c5, "Real 3-exercise active-rep showcase on dark slate (Leg Press, Glute Bridge, Hamstring Curls)"),
        ("G1", "google", make_g1, "AI Dan holding up 3 fingers in bright modern gym (Soft Blue Light navy/cyan banner)"),
        ("G2", "google", make_g2, "Dramatic low-angle warm-spotlight leg press action (classic bold yellow band)"),
        ("G3", "google", make_g3, "AI Dan pointing back at 3 sunlit leg machines (dark top fade, white/amber headline)"),
    ]
    manifest = []
    for cid, source, fn, desc in builders:
        row = fn()
        row["source"] = source
        row["desc"] = desc
        manifest.append(row)
        print("BUILT", cid, source, flush=True)
    (W / "manifest-private.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print("ALL_8_COVERS_BUILT")


if __name__ == "__main__":
    main()
