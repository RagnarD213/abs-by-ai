#!/usr/bin/env python3
"""Celebrity Diets Gemini Antigravity Cut — 5 Codex/Claude-style paired covers (IG 1080x1920 + YT Shorts 1080x1920).
Exact visual families copied from Dan's approved covers (SL-13, DS-109, DS-33):
  1. Yellow Band Top (SL-13 Protein X3): #FFD51A band, DIN Condensed Bold black/red, real Dan photo below
  2. Reaction Screenshot Frame (DS-109 B): #0D2A42 navy header, Impact white/cyan, cyan-bordered DS-38 news/reaction panel + real Dan cutout foreground
  3. Dark Charcoal + Red Bar Serif (DS-33 Ronaldo): Dark top fade, Georgia Bold white line 1 + white-on-crimson-bar line 2, real Dan cutout
  4. Bottom-Title Layout (SL-13 Eat Less X4 / Oct 27 rule): Large real Dan photo on top, dark bottom ramp, bold white/cyan stacked title at bottom
  5. Left-Sidebar Editorial Split (SL-13 Steps X3): Dark navy left column with yellow rule + stacked DIN Condensed white/yellow, full-height real Dan on right
Test only — no scheduling or publishing.
"""
from pathlib import Path
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import numpy as np

P = Path(__file__).resolve().parents[3]
OUT_ROOT = Path("/Volumes/Extreme/Short-form video content/covers/review/Celebrity Diets Gemini Antigravity Cut")
CUT = P / "photos/finalized social media photos/_cutouts"
PH = P / "photos/finalized social media photos"
DS38_FRAMES = Path("/Volumes/Extreme/_edit_work/DS-38/r3/analysis/independent-off")

W, H = 1080, 1920
SUP = "/System/Library/Fonts/Supplemental/"
IMPACT = (SUP + "Impact.ttf", 0)
DIN = (SUP + "DIN Condensed Bold.ttf", 0)
GEORGIA = (SUP + "Georgia Bold.ttf", 0)
AVENIR = ("/System/Library/Fonts/Avenir Next Condensed.ttc", 8)

WHITE = (255, 255, 250)
INK = (14, 18, 24)
YEL = (255, 213, 26)
RED_TXT = (205, 24, 24)
RED_BAR = (185, 38, 34)
CYAN = (102, 221, 255)
NAVY = (13, 42, 66)
DARK_SIDE = (14, 21, 30)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def font(spec, size: int):
    return ImageFont.truetype(spec[0], size, index=spec[1])


def fit(txt: str, spec, start: int, maxw: int, stroke: int = 0):
    for size in range(start, 24, -2):
        f = font(spec, size)
        b = f.getbbox(txt, stroke_width=stroke)
        if b[2] - b[0] <= maxw:
            return f
    raise ValueError(f"Could not fit: {txt}")


def common(lines, spec, start: int, maxw: int, stroke: int = 0):
    return font(spec, min(fit(l, spec, start, maxw, stroke).size for l in lines))


def draw_text(canvas, mask, xy, txt, f, fill, stroke=0, sf=(8, 11, 15), anchor="la"):
    ImageDraw.Draw(canvas).text(xy, txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf, anchor=anchor)
    ImageDraw.Draw(mask).text(xy, txt, font=f, fill=255, stroke_width=stroke, stroke_fill=255, anchor=anchor)


def ramp(canvas, y0, y1, alpha, top_dark=True, col=(8, 10, 14)):
    a = np.zeros((H, W, 4), dtype=np.uint8)
    a[:, :, :3] = col
    for y in range(H):
        t = (y1 - y) / (y1 - y0) if top_dark else (y - y0) / (y1 - y0)
        a[y, :, 3] = int(alpha * min(1.0, max(0.0, t)) ** 0.9)
    canvas.alpha_composite(Image.fromarray(a, "RGBA"))


def crop_cutout(path: Path, crop_bottom_ratio: float = 0.85):
    raw = Image.open(path).convert("RGBA")
    b = raw.getchannel("A").getbbox()
    max_y = min(b[3], int(raw.height * crop_bottom_ratio))
    return raw.crop((b[0], b[1], b[2], max_y))


def paste_rgba(canvas, sub: Image.Image, x: int, y: int, keyline: bool = False):
    pad = 24 if keyline else 0
    if keyline:
        box_img = Image.new("RGBA", (sub.width + 2 * pad, sub.height + 2 * pad), (0, 0, 0, 0))
        box_img.alpha_composite(sub, (pad, pad))
        alpha = box_img.getchannel("A")
        sh = Image.new("RGBA", box_img.size, (0, 0, 0, 255))
        sh.putalpha(alpha.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.35)))
        canvas.alpha_composite(sh, (x - pad + 8, y - pad + 10))
        line = Image.new("RGBA", box_img.size, WHITE + (255,))
        line.putalpha(alpha.filter(ImageFilter.MaxFilter(15)))
        canvas.alpha_composite(line, (x - pad, y - pad))
        canvas.alpha_composite(box_img, (x - pad, y - pad))
    else:
        canvas.alpha_composite(sub, (x, y))


def build_option(opt: str, ig: bool):
    mask = Image.new("L", (W, H), 0)

    if opt == "1":
        # Style 1 (SL-13 Protein X3): Solid #FFD51A yellow band + DIN Condensed Bold black & red + real pool photo below
        top = 248 if ig else 96
        lines = ["Blended Oats", "Don't Work"]
        f = common(lines, DIN, 195, 960)
        step = round(f.size * 0.90)
        band_h = 34 + 2 * step + 28
        panel_y = top + band_h
        im = Image.new("RGBA", (W, H), (146, 178, 214, 255))
        src = PH / "photo-247_FINAL_PRIMARY.jpg"
        raw = Image.open(src).convert("RGB")
        raw = raw.crop((0, 0, raw.width, round(raw.height * 0.84)))
        fitted = ImageOps.fit(raw, (W, H - panel_y), method=Image.Resampling.LANCZOS, centering=(0.5, 0.14)).convert("RGBA")
        im.alpha_composite(fitted, (0, panel_y))
        ImageDraw.Draw(im).rectangle((0, top, W, panel_y), fill=YEL)
        ImageDraw.Draw(mask).rectangle((0, top, W, panel_y), fill=255)
        for i, ln in enumerate(lines):
            draw_text(im, mask, (48, top + 28 + i * step), ln, f, INK if i == 0 else RED_TXT)
        info = {"style": "SL-13 Protein X3 (Yellow Band Top)", "source": str(src), "source_pixels_preserved": True}

    elif opt == "2":
        # Style 2 (DS-109 Approved B): Navy header + Impact white/cyan + cyan-bordered DS-38 news/reaction panel + real Dan cutout foreground
        im = Image.new("RGBA", (W, H), NAVY + (255,))
        top = 250 if ig else 96
        l1 = "TikTok Oats:"
        l2 = "Blended Oats"
        l3 = "Don't Work."
        f1 = fit(l1, IMPACT, 118, 940)
        f2 = fit(l2, IMPACT, 146, 960)
        f3 = fit(l3, IMPACT, 162, 960)
        y1 = top
        y2 = y1 + f1.size + 14
        y3 = y2 + f2.size + 14
        panel_top = y3 + f3.size + 42
        panel_bot = 1650 if ig else 1790
        # Build cyan-bordered reaction panel from actual DS-38 news/oats + TikTok reaction frames
        news_src = Image.open(DS38_FRAMES / "candidate-1.png").convert("RGB")
        # Top oats/lime/water news strip (rows 90..660, clean crop above "THE OATZEMPIC CRAZE" bar to stay 100% drug-term free!)
        oats_strip = news_src.crop((0, 92, 1080, 560))
        panel_w = W - 260
        panel_h = panel_bot - panel_top
        panel_img = ImageOps.fit(oats_strip, (panel_w, panel_h), method=Image.Resampling.LANCZOS).convert("RGBA")
        # Slightly darken right/bottom for pop
        d = ImageDraw.Draw(im)
        px0, py0 = 236, panel_top
        d.rounded_rectangle((px0 - 6, py0 - 6, px0 + panel_w + 6, py0 + panel_h + 6), radius=20, outline=CYAN, width=6, fill=(10, 22, 34))
        im.alpha_composite(panel_img, (px0, py0))
        # Real Dan cutout in lower-left foreground (DS-109 composition)
        cut = crop_cutout(CUT / "studio-white-49_CUTOUT.png", 0.78)
        target_h = 780 if ig else 880
        cut = cut.resize((round(cut.width * target_h / cut.height), target_h), Image.Resampling.LANCZOS)
        paste_rgba(im, cut, 12, panel_bot - cut.height + 24, keyline=False)
        draw_text(im, mask, (W // 2, y1), l1, f1, WHITE, anchor="ma")
        draw_text(im, mask, (W // 2, y2), l2, f2, WHITE, anchor="ma")
        draw_text(im, mask, (W // 2, y3), l3, f3, CYAN, anchor="ma")
        info = {"style": "DS-109 Approved B (Reaction Frame)", "source": str(CUT / "studio-white-49_CUTOUT.png"), "source_pixels_preserved": True}

    elif opt == "3":
        # Style 3 (DS-33 Ronaldo Approved): Dark charcoal studio + Georgia Bold white line 1 + white on crimson red bar line 2 + real Dan cutout
        im = Image.new("RGBA", (W, H), (14, 15, 18, 255))
        d = ImageDraw.Draw(im)
        # Subtle red studio rim glow matching DS-33
        d.rectangle((0, 760, 42, 1680), fill=(120, 18, 22, 255))
        d.rectangle((W - 42, 760, W, 1680), fill=(120, 18, 22, 255))
        im = im.filter(ImageFilter.GaussianBlur(28))
        top = 264 if ig else 104
        l1 = "Blended Oats"
        l2 = "Do They Work?"
        f1 = fit(l1, GEORGIA, 118, 960)
        f2 = fit(l2, GEORGIA, 118, 900)
        y1 = top
        y2 = y1 + f1.size + 44
        b2 = f2.getbbox(l2, anchor="ma")
        bar_y0 = y2 + b2[1] - 20
        bar_y1 = y2 + b2[3] + 22
        cut = crop_cutout(CUT / "studio-blue-192_CUTOUT.png", 0.82)
        target_h = 1140 if ig else 1320
        cut = cut.resize((round(cut.width * target_h / cut.height), target_h), Image.Resampling.LANCZOS)
        paste_rgba(im, cut, (W - cut.width) // 2, bar_y1 + 36, keyline=False)
        ramp(im, 0, bar_y1 + 140, 215, top_dark=True, col=(10, 11, 14))
        ImageDraw.Draw(im).rectangle((64, bar_y0, W - 64, bar_y1), fill=RED_BAR)
        ImageDraw.Draw(mask).rectangle((64, bar_y0, W - 64, bar_y1), fill=255)
        draw_text(im, mask, (W // 2, y1), l1, f1, WHITE, anchor="ma")
        draw_text(im, mask, (W // 2, y2), l2, f2, WHITE, anchor="ma")
        info = {"style": "DS-33 Ronaldo Approved (Serif + Red Bar)", "source": str(CUT / "studio-blue-192_CUTOUT.png"), "source_pixels_preserved": True}

    elif opt == "4":
        # Style 4 (SL-13 Eat Less X4 / Oct 27 Bottom-Title Rule): Full-bleed real Dan photo on top, dark bottom ramp, 3-line stacked Impact/Avenir white + cyan
        src = PH / "photo-223_FINAL_PRIMARY.jpg"
        raw = Image.open(src).convert("RGB")
        raw = raw.crop((0, 0, raw.width, round(raw.height * 0.72)))
        im = ImageOps.fit(raw, (W, H), method=Image.Resampling.LANCZOS, centering=(0.5, 0.12)).convert("RGBA")
        ramp(im, 1020 if ig else 1120, 1420 if ig else 1500, 245, top_dark=False, col=(6, 9, 14))
        lines = ["Blended Oats", "Won't Make", "You Lean"]
        f = common(lines, IMPACT, 148, 960, stroke=5)
        step = round(f.size * 0.98)
        limit = 1604 if ig else 1610
        b_last = f.getbbox(lines[-1], stroke_width=5, anchor="ma")
        y_last = limit - b_last[3]
        ys = [y_last - (len(lines) - 1 - i) * step for i in range(len(lines))]
        for i, (ln, y) in enumerate(zip(lines, ys)):
            draw_text(im, mask, (W // 2, y), ln, f, WHITE if i < 2 else CYAN, stroke=5, anchor="ma")
        info = {"style": "SL-13 Eat Less X4 (Oct 27 Bottom Title)", "source": str(src), "source_pixels_preserved": True}

    else:
        # Style 5 (SL-13 Steps X3): Left dark navy editorial sidebar + yellow horizontal rule + stacked DIN Condensed white/yellow + tall real Dan on right
        im = Image.new("RGBA", (W, H), DARK_SIDE + (255,))
        split_x = 410
        src = PH / "photo-241_FINAL_PRIMARY.jpg"
        raw = Image.open(src).convert("RGB")
        fitted = ImageOps.fit(raw, (W - split_x, H), method=Image.Resampling.LANCZOS, centering=(0.5, 0.22)).convert("RGBA")
        im.alpha_composite(fitted, (split_x, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, split_x, H), fill=DARK_SIDE)
        top = 420 if ig else 280
        d.rectangle((48, top, 250, top + 10), fill=YEL)
        lines = ["Blended", "Oats", "Don't", "Work"]
        f = common(lines, DIN, 168, split_x - 84)
        step = round(f.size * 0.96)
        for i, ln in enumerate(lines):
            draw_text(im, mask, (48, top + 34 + i * step), ln, f, WHITE if i < 3 else YEL)
        info = {"style": "SL-13 Steps X3 (Left Sidebar Editorial)", "source": str(src), "source_pixels_preserved": True}

    b = mask.getbbox()
    assert b is not None, f"Empty mask for {opt}"
    if opt != "1":
        assert b[0] >= 24 and b[2] <= 1056, f"Horizontal overflow {opt}/{ig}: {b}"
    assert b[1] >= (240 if ig else 70) and b[3] <= 1620, f"Vertical bounds fail {opt}/{ig}: {b}"
    return im.convert("RGB"), mask, b, info


def build_all():
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    pub = OUT_ROOT / "public"
    pub.mkdir(parents=True, exist_ok=True)
    records = []
    tiles = {}

    labels = {
        "1": "Option 1: Yellow Band Top (SL-13 Protein X3 Style)",
        "2": "Option 2: Reaction Frame + Real Dan Foreground (DS-109 B Style)",
        "3": "Option 3: Dark Studio Serif + Red Bar (DS-33 Ronaldo Style)",
        "4": "Option 4: Bottom-Title Stack (SL-13 Eat Less X4 / Oct 27 Rule)",
        "5": "Option 5: Left Sidebar Editorial Split (SL-13 Steps X3 Style)",
    }

    for opt in "12345":
        for platform in ["instagram", "youtube"]:
            ig = platform == "instagram"
            out_dir = OUT_ROOT / "layouts" / opt / platform
            out_dir.mkdir(parents=True, exist_ok=True)
            im, mask, bbox, info = build_option(opt, ig)
            png_path = out_dir / "cover.png"
            jpg_path = out_dir / "cover.jpg"
            im.save(png_path)
            im.save(jpg_path, quality=92)
            assert jpg_path.stat().st_size < 2_000_000, f"JPEG too large: {jpg_path}"
            mask.save(out_dir / "text-mask.png")
            im.save(pub / f"option_{opt}_{platform}.jpg", quality=92)
            records.append({
                "option": opt,
                "label": labels[opt],
                "platform": platform,
                "png": str(png_path),
                "jpg": str(jpg_path),
                "jpg_bytes": jpg_path.stat().st_size,
                "sha256_png": sha(png_path),
                "sha256_jpg": sha(jpg_path),
                "text_bbox": list(bbox),
                **info,
            })
            tiles[(opt, platform)] = im.resize((270, 480), Image.Resampling.LANCZOS)

    tw, th = 270, 480
    sheet = Image.new("RGB", (5 * (tw + 16) + 16, 2 * (th + 40) + 16), (18, 20, 24))
    sd = ImageDraw.Draw(sheet)
    for i, opt in enumerate("12345"):
        x = 16 + i * (tw + 16)
        sheet.paste(tiles[(opt, "instagram")], (x, 36))
        sd.text((x + 6, 10), f"Option {opt} - Instagram (3:4)", fill=(255, 255, 255))
        sheet.paste(tiles[(opt, "youtube")], (x, 36 + th + 40))
        sd.text((x + 6, 10 + th + 40), f"Option {opt} - YouTube Shorts", fill=(255, 255, 255))
    sheet_path = OUT_ROOT / "REVIEW_Celebrity_Diets_Gemini_Antigravity_Cut.jpg"
    sheet.save(sheet_path, quality=94)

    cards = []
    for opt in "12345":
        cards.append(f"""
        <section class="card">
          <h2>{labels[opt]}</h2>
          <div class="pair">
            <figure>
              <figcaption>Instagram (1080x1920, 3:4 grid safe)</figcaption>
              <img src="option_{opt}_instagram.jpg" alt="Option {opt} Instagram">
            </figure>
            <figure>
              <figcaption>YouTube Shorts (1080x1920, top y=96)</figcaption>
              <img src="option_{opt}_youtube.jpg" alt="Option {opt} YouTube">
            </figure>
          </div>
        </section>
        """)
    html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Celebrity Diets Gemini Antigravity Cut (Editing Test Only)</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; background: #111317; color: #f4f6f8; margin: 0; padding: 20px; }}
  h1 {{ font-size: 1.4rem; margin: 0 0 8px; }}
  p.meta {{ color: #a7b1be; margin: 0 0 20px; font-size: 0.95rem; }}
  .card {{ background: #1a1e25; border-radius: 14px; padding: 16px; margin-bottom: 20px; }}
  .card h2 {{ font-size: 1.05rem; margin: 0 0 12px; }}
  .pair {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; }}
  figure {{ margin: 0; }}
  figcaption {{ font-size: 0.85rem; color: #c7d0db; margin-bottom: 6px; }}
  img {{ width: 100%; max-width: 340px; height: auto; border-radius: 10px; display: block; }}
</style>
</head>
<body>
  <h1>Celebrity Diets Gemini Antigravity Cut — 5 Codex/Claude-Style Cover Options</h1>
  <p class="meta">Editing test only (not scheduled or published). Paired Instagram and YouTube Shorts layouts built with exact Codex/Claude cover styles.</p>
  {''.join(cards)}
</body>
</html>
"""
    (pub / "index.html").write_text(html_doc, encoding="utf-8")
    (OUT_ROOT / "layout-manifest.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    print(f"SUCCESS: Built {len(records)} paired covers at {sheet_path}")


if __name__ == "__main__":
    build_all()
