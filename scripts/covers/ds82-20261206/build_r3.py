#!/usr/bin/env python3
"""Build 3 Round 3 variations of R2-B (DS-82) ensuring Dan's full body is clearly visible in all 3 exercises,
especially the Leg Press (both mirrored left-side Dan options + natural-orientation reversed-slash option).
"""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "Media/ds82-setup-20261206"
RET = W / "retouched"
OUT = W / "rendered_r3"
OUT.mkdir(parents=True, exist_ok=True)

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


def draw_centered_text(draw, y, text, font, fill):
    box = font.getbbox(text)
    tw, th = box[2] - box[0], box[3] - box[1]
    x = round((1080 - tw) / 2) - box[0]
    yy = y - box[1]
    draw.text((x, yy), text, font=font, fill=fill)
    return th


def fit_cover_zoom(im, w, h, anchor_x=0.5, anchor_y=0.5, pad_color=(14, 15, 18), zoom=1.0):
    """Fit image to w x h. zoom < 1.0 pulls slightly wider if aspect allows, otherwise clean cover crop."""
    iw, ih = im.size
    scale = max(w / iw, h / ih) * zoom
    nw, nh = round(iw * scale), round(ih * scale)
    r = im.resize((nw, nh), Image.LANCZOS)
    if nw >= w and nh >= h:
        x0 = max(0, min(nw - w, round((nw - w) * anchor_x)))
        y0 = max(0, min(nh - h, round((nh - h) * anchor_y)))
        return r.crop((x0, y0, x0 + w, y0 + h))
    # If zoomed out slightly past one dimension, letterbox seamlessly onto dark gym color
    bg = Image.new("RGB", (w, h), pad_color)
    px = round((w - nw) * anchor_x)
    py = round((h - nh) * anchor_y)
    bg.paste(r, (px, py))
    return bg


def draw_badge(d, lx, ly, num, lbl, align="left"):
    lf = load_font(POPPINS_BOLD, 32)
    nf = load_font(IMPACT, 34)
    lb = lf.getbbox(lbl)
    lw, lh = lb[2] - lb[0], lb[3] - lb[1]
    pw = 60 + lw + 24
    if align == "right":
        lx = 1080 - lx - pw
    d.rounded_rectangle([lx, ly, lx + pw, ly + 52], radius=26, fill=(14, 16, 20, 232))
    d.ellipse([lx + 4, ly + 4, lx + 48, ly + 48], fill=(214, 24, 30, 255))
    nb = nf.getbbox(num)
    d.text((lx + 26 - (nb[2] - nb[0]) // 2 - nb[0], ly + 26 - (nb[3] - nb[1]) // 2 - nb[1]),
           num, font=nf, fill=(255, 255, 255, 255))
    d.text((lx + 58 - lb[0], ly + 26 - lh // 2 - lb[1]), lbl, font=lf, fill=(255, 255, 255, 255))


def render_diagonal_variant(opt_id, lp_img, gb_img, hc_img, cfg_ig, cfg_yt):
    outs = {}
    for mode, cfg in (("ig", cfg_ig), ("yt", cfg_yt)):
        canvas = Image.new("RGBA", (1080, 1920), (16, 16, 20, 255))
        band_y0, band_y1 = cfg["band"]
        y_top = cfg["y_top"]
        s1_l, s1_r = cfg["slash1"]
        s2_l, s2_r = cfg["slash2"]
        y_bot = cfg["y_bot"]

        poly1 = [(0, y_top), (1080, y_top), (1080, s1_r), (0, s1_l)]
        poly2 = [(0, s1_l), (1080, s1_r), (1080, s2_r), (0, s2_l)]
        poly3 = [(0, s2_l), (1080, s2_r), (1080, y_bot), (0, y_bot)]

        panels = [
            (lp_img, poly1, y_top, max(s1_l, s1_r), cfg["p1"]),
            (gb_img, poly2, min(s1_l, s1_r), max(s2_l, s2_r), cfg["p2"]),
            (hc_img, poly3, min(s2_l, s2_r), y_bot, cfg["p3"]),
        ]
        for im, poly, py0, py1, pcfg in panels:
            ph = max(200, py1 - py0)
            crop_im = fit_cover_zoom(
                im, 1080, ph,
                anchor_x=pcfg["ax"], anchor_y=pcfg["ay"], zoom=pcfg.get("zoom", 1.0)
            ).convert("RGBA")
            layer = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
            layer.paste(crop_im, (0, py0))
            mask = Image.new("L", (1080, 1920), 0)
            ImageDraw.Draw(mask).polygon(poly, fill=255)
            clipped = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
            clipped.paste(layer, (0, 0), mask)
            canvas = Image.alpha_composite(canvas, clipped)

        d = ImageDraw.Draw(canvas)
        for p_start, p_end in [((0, s1_l), (1080, s1_r)), ((0, s2_l), (1080, s2_r))]:
            d.line([p_start, p_end], fill=(255, 255, 255, 255), width=15)
            d.line([p_start, p_end], fill=(214, 24, 30, 255), width=7)

        for num, lbl, (bx, by, align) in cfg["badges"]:
            draw_badge(d, bx, by, num, lbl, align=align)

        # Cream header band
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

    ig_png, ig_jpg = OUT / f"{opt_id}-ig.png", OUT / f"{opt_id}-ig.jpg"
    yt_png, yt_jpg = OUT / f"{opt_id}-yt.png", OUT / f"{opt_id}-yt.jpg"
    outs["ig"].save(ig_png)
    outs["ig"].save(ig_jpg, quality=92)
    outs["yt"].save(yt_png)
    outs["yt"].save(yt_jpg, quality=90)
    assert yt_jpg.stat().st_size < 1_900_000
    return {"id": opt_id, "ig_png": str(ig_png), "ig_jpg": str(ig_jpg), "yt_png": str(yt_png), "yt_jpg": str(yt_jpg)}


def main():
    lp_nat = Image.open(RET / "R2_legpress.png").convert("RGB")
    lp_flip = ImageOps.mirror(lp_nat)
    gb = Image.open(RET / "R2_glutebridge.png").convert("RGB")
    hc = Image.open(RET / "R2_hamcurl.png").convert("RGB")

    # R3-A: Reversed Leg Press (Dan on LEFT in deep end of slash, sled on RIGHT), classic R2-B slash angle!
    r3a = render_diagonal_variant(
        "R3-A", lp_flip, gb, hc,
        cfg_ig={
            "band": (240, 574), "y_top": 582,
            "slash1": (1046, 944), "slash2": (1292, 1372), "y_bot": 1678,
            "p1": {"ax": 0.0, "ay": 0.98, "zoom": 1.0},
            "p2": {"ax": 0.50, "ay": 0.44, "zoom": 1.0},
            "p3": {"ax": 0.36, "ay": 0.28, "zoom": 1.0},
            "badges": [
                ("1", "LEG PRESS", (24, 598, "left")),
                ("2", "GLUTE BRIDGE", (24, 1058, "left")),
                ("3", "HAMSTRING CURLS", (24, 1614, "left")),
            ],
        },
        cfg_yt={
            "band": (0, 388), "y_top": 396,
            "slash1": (1012, 886), "slash2": (1368, 1474), "y_bot": 1920,
            "p1": {"ax": 0.0, "ay": 0.98, "zoom": 1.0},
            "p2": {"ax": 0.50, "ay": 0.44, "zoom": 1.0},
            "p3": {"ax": 0.36, "ay": 0.32, "zoom": 1.0},
            "badges": [
                ("1", "LEG PRESS", (26, 414, "left")),
                ("2", "GLUTE BRIDGE", (26, 1026, "left")),
                ("3", "HAMSTRING CURLS", (26, 1846, "left")),
            ],
        },
    )
    r3a["desc"] = "Reversed Leg Press (Dan on left in the deep side of the diagonal cut, sled on right) so your full body, arm, and legs stay completely visible"

    # R3-B: Reversed Leg Press with taller Panel 1 + gentler diagonal angle for maximum full-body breathing room
    r3b = render_diagonal_variant(
        "R3-B", lp_flip, gb, hc,
        cfg_ig={
            "band": (240, 568), "y_top": 576,
            "slash1": (1054, 982), "slash2": (1308, 1364), "y_bot": 1678,
            "p1": {"ax": 0.0, "ay": 0.99, "zoom": 1.0},
            "p2": {"ax": 0.50, "ay": 0.44, "zoom": 1.0},
            "p3": {"ax": 0.36, "ay": 0.26, "zoom": 1.0},
            "badges": [
                ("1", "LEG PRESS", (24, 592, "left")),
                ("2", "GLUTE BRIDGE", (24, 1066, "left")),
                ("3", "HAMSTRING CURLS", (24, 1614, "left")),
            ],
        },
        cfg_yt={
            "band": (0, 382), "y_top": 390,
            "slash1": (1034, 938), "slash2": (1384, 1462), "y_bot": 1920,
            "p1": {"ax": 0.0, "ay": 0.99, "zoom": 1.0},
            "p2": {"ax": 0.50, "ay": 0.44, "zoom": 1.0},
            "p3": {"ax": 0.36, "ay": 0.30, "zoom": 1.0},
            "badges": [
                ("1", "LEG PRESS", (26, 408, "left")),
                ("2", "GLUTE BRIDGE", (26, 1048, "left")),
                ("3", "HAMSTRING CURLS", (26, 1846, "left")),
            ],
        },
    )
    r3b["desc"] = "Reversed Leg Press with taller Panel 1 and gentler diagonal angle for maximum full-body breathing room on all 3 exercises"

    # R3-C: Natural un-mirrored Leg Press + OPPOSITE slash slope (Panel 1 deep on RIGHT under Dan's entire body!)
    r3c = render_diagonal_variant(
        "R3-C", lp_nat, gb, hc,
        cfg_ig={
            "band": (240, 574), "y_top": 582,
            "slash1": (944, 1046), "slash2": (1372, 1292), "y_bot": 1678,
            "p1": {"ax": 1.0, "ay": 0.98, "zoom": 1.0},
            "p2": {"ax": 0.50, "ay": 0.45, "zoom": 1.0},
            "p3": {"ax": 0.36, "ay": 0.28, "zoom": 1.0},
            "badges": [
                ("1", "LEG PRESS", (24, 598, "right")),
                ("2", "GLUTE BRIDGE", (24, 962, "left")),
                ("3", "HAMSTRING CURLS", (24, 1614, "left")),
            ],
        },
        cfg_yt={
            "band": (0, 388), "y_top": 396,
            "slash1": (886, 1012), "slash2": (1474, 1368), "y_bot": 1920,
            "p1": {"ax": 1.0, "ay": 0.98, "zoom": 1.0},
            "p2": {"ax": 0.50, "ay": 0.45, "zoom": 1.0},
            "p3": {"ax": 0.36, "ay": 0.32, "zoom": 1.0},
            "badges": [
                ("1", "LEG PRESS", (26, 414, "right")),
                ("2", "GLUTE BRIDGE", (26, 906, "left")),
                ("3", "HAMSTRING CURLS", (26, 1846, "left")),
            ],
        },
    )
    r3c["desc"] = "Natural (un-flipped) Leg Press with reversed diagonal slash slope so Panel 1 opens deep on the right right underneath your full body (and matches Glute Bridge's natural incline)"

    manifest = [r3a, r3b, r3c]
    (W / "manifest-r3.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print("ALL_3_R3_BUILT", flush=True)


if __name__ == "__main__":
    main()
