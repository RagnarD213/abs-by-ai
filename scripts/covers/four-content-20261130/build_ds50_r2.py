#!/usr/bin/env python3
"""DS-50 Round 2 ("Why I Sleep At 63 Degrees") — 8 blind covers (Y1-Y8) for Dan's requested bed scene.

Dan's exact Round 2 request (2026-12-01):
  "Okay I don't like any of these for why I sleep at 63°. I want a new image of me and a girl in bed
   and I am sleeping peacefully shirtless, like in DS-50X7. The girl next to me is wearing a winter hat
   and all bundled up and is obviously freezing cold in a hilariou way while I sleep peacefully, like in X7"

5 Codex subscription designs (R2A-R2E) + 3 native Antigravity/Google designs (R2G1-R2G3).
Shuffled via blind.py into a fresh Round 2 blind set with Y1-Y8 labels (never reusing Round 1 key).
"""
from pathlib import Path
import hashlib
import html
import json
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Users/danrrose/Projects/_edit_work/four-content-setup/ds50-r2")
S = W / "sources"
O = W / "review-pack"
OUT = O / "designs"
P = O / "page"
I = P / "img"
for d in (OUT, P, I):
    d.mkdir(parents=True, exist_ok=True)

SUP = "/System/Library/Fonts/Supplemental/"
FONTS = {
    "din": (SUP + "DIN Condensed Bold.ttf", 0),
    "impact": (SUP + "Impact.ttf", 0),
    "serif": (SUP + "Georgia Bold.ttf", 0),
    "heavy": ("/System/Library/Fonts/Avenir Next Condensed.ttc", 8),
}
SIZE = (1080, 1920)
L1, L2 = "Why I Sleep", "At 63 Degrees"
B1, B2, B3 = "Why I Sleep", "At 63", "Degrees"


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
    rx0, ry0 = max(36, tb[0] - pad_x), tb[1] - pad_y
    rx1, ry1 = min(1044, tb[2] + pad_x), tb[3] + pad_y
    d.rectangle((rx0, ry0, rx1, ry1), fill=bg_color)
    d.text((cx, y + pad_y), s, font=f, fill=fg_color, anchor="mt")
    m.rectangle((rx0, ry0, rx1, ry1), fill=255)
    return {"text": s, "box": [int(rx0), int(ry0), int(rx1), int(ry1)], "font": name, "size": f.size}


def ramp(im, y0, y1, alpha=245, bottom=False, col=(4, 9, 17)):
    ar = np.zeros((1920, 1080, 4), dtype=np.uint8)
    ar[:, :, :3] = col
    ys = np.arange(1920, dtype=np.float32)
    t = (ys - y0) / max(1, (y1 - y0)) if bottom else (y1 - ys) / max(1, (y1 - y0))
    ar[:, :, 3] = (np.clip(t, 0.0, 1.0) * alpha).astype(np.uint8)[:, None]
    im.alpha_composite(Image.fromarray(ar))


def load_raw(k: str) -> Image.Image:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = S / f"{k}{ext}"
        if p.exists():
            return Image.open(p).convert("RGB")
    raise FileNotFoundError(f"Missing source plate {k} in {S}")


def crop_fit(im: Image.Image, y0_frac: float, y1_frac: float, target_size: tuple[int, int], cy: float = 0.5) -> Image.Image:
    w, h = im.size
    sub = im.crop((0, int(h * y0_frac), w, int(h * y1_frac)))
    return ImageOps.fit(sub, target_size, method=Image.Resampling.LANCZOS, centering=(0.5, cy)).convert("RGBA")


def place_below_band(raw: Image.Image, band_bottom: int, y0_frac: float, y1_frac: float, cy: float = 0.25) -> Image.Image:
    p = crop_fit(raw, y0_frac, y1_frac, (1080, 1920 - band_bottom), cy=cy)
    canvas = Image.new("RGBA", SIZE, (10, 12, 16, 255))
    canvas.alpha_composite(p, (0, band_bottom))
    return canvas


def build_designs():
    specs = [
        ("R2A", "DS50R2_A", "codex", "bottom_x7"),
        ("R2B", "DS50R2_B", "codex", "yellow_din"),
        ("R2C", "DS50R2_C", "codex", "dark_cyan_din"),
        ("R2D", "DS50R2_D", "codex", "stacked_boxes"),
        ("R2E", "DS50R2_E", "codex", "bottom_gold"),
        ("R2G1", "DS50R2_G1", "google", "bottom_x7"),
        ("R2G2", "DS50R2_G2", "google", "yellow_impact"),
        ("R2G3", "DS50R2_G3", "google", "cobalt_impact"),
    ]
    records = []
    for k, src_key, source, style in specs:
        raw = load_raw(src_key)
        for platform in ("instagram", "youtube"):
            ig = platform == "instagram"
            t = 258 if ig else 96
            mask = Image.new("L", SIZE, 0)
            boxes = []

            if style == "bottom_x7":
                if ig:
                    p_ig = crop_fit(raw, 0.0, 0.80, (1080, 1460), cy=0.22)
                    top_pad = p_ig.crop((0, 0, 1080, 220)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
                    im = Image.new("RGBA", SIZE, (6, 10, 16, 255))
                    im.alpha_composite(top_pad, (0, 0))
                    im.alpha_composite(p_ig, (0, 200))
                    ramp(im, 0, 235, alpha=140, col=(6, 10, 16))
                else:
                    im = crop_fit(raw, 0.0, 0.88, SIZE, cy=0.24)
                y = 1228 if ig else 1375
                ramp(im, y - 155, y + 40, alpha=248, bottom=True, col=(6, 10, 16))
                sc = 0.87 if ig else 1.0
                boxes.append(draw_text(im, mask, B1, "heavy", int(148 * sc), 540, y, width=970, color="#ffffff", stroke=3))
                boxes.append(draw_text(im, mask, B2, "heavy", int(154 * sc), 540, y + int(134 * sc), width=970, color="#55d4f9", stroke=3))
                boxes.append(draw_text(im, mask, B3, "heavy", int(148 * sc), 540, y + int(272 * sc), width=970, color="#ffffff", stroke=3))

            elif style == "bottom_gold":
                if ig:
                    p_ig = crop_fit(raw, 0.0, 0.80, (1080, 1460), cy=0.22)
                    top_pad = p_ig.crop((0, 0, 1080, 220)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14))
                    im = Image.new("RGBA", SIZE, (6, 9, 14, 255))
                    im.alpha_composite(top_pad, (0, 0))
                    im.alpha_composite(p_ig, (0, 200))
                    ramp(im, 0, 235, alpha=140, col=(6, 9, 14))
                else:
                    im = crop_fit(raw, 0.0, 0.88, SIZE, cy=0.24)
                y = 1230 if ig else 1375
                ramp(im, y - 155, y + 40, alpha=248, bottom=True, col=(6, 9, 14))
                sc = 0.87 if ig else 1.0
                boxes.append(draw_text(im, mask, B1, "impact", int(134 * sc), 540, y, width=970, color="#ffffff", stroke=4))
                boxes.append(draw_text(im, mask, B2, "impact", int(138 * sc), 540, y + int(132 * sc), width=970, color="#ffd836", stroke=4))
                boxes.append(draw_text(im, mask, B3, "impact", int(134 * sc), 540, y + int(268 * sc), width=970, color="#ffffff", stroke=4))

            elif style == "yellow_din":
                if ig:
                    band_top, band_bottom = 242, 574
                    im = place_below_band(raw, band_bottom, 0.25, 1.0, cy=0.24)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "din", 162, 540, band_top + 26, width=990, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "din", 162, 540, band_top + 174, width=990, color="#b91f26"))
                else:
                    band_bottom = 428
                    im = place_below_band(raw, band_bottom, 0.22, 1.0, cy=0.24)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "din", 166, 540, 74, width=990, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "din", 166, 540, 228, width=990, color="#b91f26"))

            elif style == "yellow_impact":
                if ig:
                    band_top, band_bottom = 242, 574
                    im = place_below_band(raw, band_bottom, 0.25, 1.0, cy=0.24)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "impact", 118, 540, band_top + 28, width=985, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "impact", 120, 540, band_top + 170, width=985, color="#b91f26"))
                else:
                    band_bottom = 428
                    im = place_below_band(raw, band_bottom, 0.22, 1.0, cy=0.24)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(draw_text(im, mask, L1, "impact", 120, 540, 76, width=985, color="#111418"))
                    boxes.append(draw_text(im, mask, L2, "impact", 122, 540, 224, width=985, color="#b91f26"))

            elif style == "cobalt_impact":
                if ig:
                    band_top, band_bottom = 242, 572
                    im = place_below_band(raw, band_bottom, 0.24, 1.0, cy=0.24)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#133ea8")
                    boxes.append(draw_text(im, mask, L1, "impact", 118, 540, band_top + 28, width=980, color="#ffffff"))
                    boxes.append(draw_text(im, mask, L2, "impact", 120, 540, band_top + 168, width=980, color="#ffe047"))
                else:
                    band_bottom = 424
                    im = place_below_band(raw, band_bottom, 0.20, 1.0, cy=0.24)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#133ea8")
                    boxes.append(draw_text(im, mask, L1, "impact", 120, 540, 74, width=980, color="#ffffff"))
                    boxes.append(draw_text(im, mask, L2, "impact", 122, 540, 218, width=980, color="#ffe047"))

            elif style == "dark_cyan_din":
                im = crop_fit(raw, 0.0 if ig else 0.08, 1.0, SIZE, cy=0.5)
                ramp(im, t - 40, t + 365, alpha=245, col=(3, 9, 18))
                ImageDraw.Draw(im).rectangle((56, t - 4, 68, t + 292), fill="#42c8f2")
                boxes.append(draw_text(im, mask, L1, "din", 150, 96, t + 2, width=930, anchor="lt", color="#ffffff", stroke=2))
                boxes.append(draw_text(im, mask, L2, "din", 150, 96, t + 148, width=930, anchor="lt", color="#55d4f9", stroke=2))

            elif style == "stacked_boxes":
                im = crop_fit(raw, 0.0 if ig else 0.08, 1.0, SIZE, cy=0.5)
                ramp(im, t - 40, t + 370, alpha=235, col=(5, 9, 16))
                boxes.append(draw_pill_text(im, mask, L1, "din", 142, 540, t + 4, "#ffdc00", "#111418", width=980, pad_x=32, pad_y=12))
                boxes.append(draw_pill_text(im, mask, L2, "din", 142, 540, t + 162, "#d61820", "#ffffff", width=980, pad_x=36, pad_y=12))

            min_y = min(b["box"][1] for b in boxes)
            max_y = max(b["box"][3] for b in boxes)
            min_x = min(b["box"][0] for b in boxes)
            max_x = max(b["box"][2] for b in boxes)
            assert min_x >= 35 and max_x <= 1045, f"{k} {platform} X overflow: {min_x}..{max_x}"
            if ig:
                assert min_y >= 240 and max_y <= 1620, f"{k} IG Y out of 240..1620: {min_y}..{max_y}"
            else:
                assert min_y >= 70 and max_y <= 1850, f"{k} YT Y out of 70..1850: {min_y}..{max_y}"

            out_png = OUT / f"DS50R2-{k}-{platform}.png"
            rgb = im.convert("RGB")
            rgb.save(out_png)
            out_jpg = out_png.with_suffix(".jpg")
            rgb.save(out_jpg, quality=93, subsampling=0)
            assert out_jpg.stat().st_size < 2_000_000

            records.append({
                "design": k,
                "platform": platform,
                "path": str(out_png),
                "jpg_path": str(out_jpg),
                "sha256": sha256_file(out_png),
                "jpg_sha256": sha256_file(out_jpg),
                "bytes": out_png.stat().st_size,
                "jpg_bytes": out_jpg.stat().st_size,
                "source": source,
                "comparison_eligible": True,
            })

    # Pre-blind editor QC contact sheets
    for platform in ("instagram", "youtube"):
        sheet = Image.new("RGB", (2160, 1040), "#101824")
        d = ImageDraw.Draw(sheet)
        for i, (k, _, _, _) in enumerate(specs):
            im = Image.open(OUT / f"DS50R2-{k}-{platform}.png")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            x = (i % 4) * 540 + 10
            y = (i // 4) * 515 + 28
            sheet.paste(im, (x, y))
            d.text((x + 4, y - 20), f"{k} ({platform})", fill="white")
            if platform == "instagram":
                grid = Image.open(OUT / f"DS50R2-{k}-{platform}.png").crop((0, 240, 1080, 1680))
                grid.thumbnail((240, 320), Image.Resampling.LANCZOS)
                sheet.paste(grid, (x + 280, y + 60))
                d.text((x + 284, y + 40), "IG 3:4 grid", fill="#9ad8ff")
        sheet.save(W / f"qc-sheet-DS50R2-{platform}.jpg", quality=94)

    (O / "manifest-private.json").write_text(json.dumps(records, indent=2) + "\n")
    return records


def build_blind_page(records):
    tool = ROOT / ".claude/skills/_shared/blind-image/blind.py"
    B = O / "blind-set-ds50-r2"
    if not (B / ".blind-key.json").exists():
        for r in records:
            if r["platform"] != "instagram":
                continue
            subprocess.run([
                sys.executable, str(tool), "add", str(B),
                "--source", r["source"], "--file", r["path"], "--note", r["design"],
            ], check=True, capture_output=True)
        subprocess.run([
            sys.executable, str(tool), "build", str(B),
            "--kind", "cover", "--video", "Why I Sleep At 63 Degrees (DS-50 Round 2)",
            "--shot", "Round 2 freezing partner in bed",
        ], check=True)

    key = json.loads((B / ".blind-key.json").read_text())
    x_labels = sorted(key["labels"].keys(), key=lambda x: int(x[1:]))

    items = []
    sheet = Image.new("RGB", (1080, 960), "#0f1724")
    sd = ImageDraw.Draw(sheet)

    for idx, xlbl in enumerate(x_labels):
        ylbl = f"Y{idx + 1}"
        design = key["labels"][xlbl]["note"]
        by_plat = {r["platform"]: r for r in records if r["design"] == design}
        obj = {"label": ylbl, "blind_x": xlbl, "files": {}}
        for plat, r in by_plat.items():
            src = Path(r["path"])
            dst_png = I / f"ds50-r2-{ylbl}-{plat}.png"
            im = Image.open(src).convert("RGB")
            im.save(dst_png)
            obj["files"][plat] = {
                "file": dst_png.name,
                "sha256": sha256_file(dst_png),
                "bytes": dst_png.stat().st_size,
            }
            if plat == "youtube":
                dst_jpg = I / f"ds50-r2-{ylbl}-youtube.jpg"
                im.save(dst_jpg, quality=93, subsampling=0)
                obj["files"]["youtube_jpg"] = {
                    "file": dst_jpg.name,
                    "sha256": sha256_file(dst_jpg),
                    "bytes": dst_jpg.stat().st_size,
                }
        ig_im = Image.open(I / f"ds50-r2-{ylbl}-instagram.png")
        grid = ig_im.crop((0, 240, 1080, 1680))
        grid.save(I / f"ds50-r2-{ylbl}-grid.jpg", quality=94)

        sm = grid.copy()
        sm.thumbnail((250, 334), Image.Resampling.LANCZOS)
        gx = (idx % 4) * 270 + 10
        gy = (idx // 4) * 470 + 44
        sheet.paste(sm, (gx, gy))
        sd.text((gx + 6, gy - 26), f"DS-50 R2 {ylbl}", fill="#ffffff")
        items.append(obj)

    sheet.save(I / "ds50-r2-all-options.jpg", quality=94)
    (O / "manifest-neutral.json").write_text(json.dumps(items, indent=2) + "\n")

    subnav = "".join(f'<a href="#{r["label"]}">{r["label"]}</a>' for r in items)
    sections = []
    for r in items:
        l = r["label"]
        sections.append(
            f'<section id="{l}">'
            f'<h3>DS-50 Round 2 - {l}</h3>'
            f'<div class="pair">'
            f'<figure><figcaption>Instagram (9:16)</figcaption><a href="img/ds50-r2-{l}-instagram.png"><img src="img/ds50-r2-{l}-instagram.png" alt="DS-50 R2 {l} Instagram" loading="lazy"></a></figure>'
            f'<figure><figcaption>YouTube Shorts (9:16)</figcaption><a href="img/ds50-r2-{l}-youtube.png"><img src="img/ds50-r2-{l}-youtube.png" alt="DS-50 R2 {l} YouTube Shorts" loading="lazy"></a></figure>'
            f'<figure class="crop"><figcaption>Instagram Profile Grid (3:4 crop)</figcaption><a href="img/ds50-r2-{l}-grid.jpg"><img src="img/ds50-r2-{l}-grid.jpg" alt="DS-50 R2 {l} Instagram profile grid" loading="lazy"></a></figure>'
            f"</div></section>"
        )

    page_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Why I Sleep At 63 Degrees (DS-50) - Round 2 Cover Choices (Y1 to Y8)</title>
<style>
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:76px}}
body{{margin:0;background:#0d1521;color:#f3f6fb;font:16px/1.5 -apple-system,BlinkMacSystemFont,Arial,sans-serif}}
main{{max-width:1220px;margin:auto;padding:14px}}
h1{{font-size:24px;line-height:1.18;margin:8px 0 10px}}
h3{{margin:0 0 12px;font-size:20px;color:#ffd836}}
p{{color:#c8d5e4;max-width:900px;margin:8px 0}}
.ok{{background:#112921;border:1px solid #286a4c;color:#d6f5e4;border-radius:10px;padding:12px 14px;margin:12px 0;font-size:14px}}
nav.top{{position:sticky;top:0;display:flex;flex-wrap:wrap;gap:6px;padding:10px 0;background:#0d1521;z-index:10;border-bottom:1px solid #223246}}
nav.top a{{color:#111418;background:#ffd836;border-radius:8px;padding:7px 14px;text-decoration:none;font-weight:700;font-size:14px}}
nav.top a:hover{{background:#ffe675}}
section{{scroll-margin-top:76px;margin:18px 0;padding:14px;background:#172334;border:1px solid #33465f;border-radius:12px}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
figure{{margin:0}}
figcaption{{margin-bottom:6px;font-size:13px;color:#cad6e6}}
img{{display:block;width:100%;height:auto;border-radius:5px;border:1px solid #2a3c54}}
.crop{{grid-column:1/3;max-width:220px}}
.overview{{margin:14px 0;background:#131f2f;border:1px solid #2d4058;border-radius:10px;padding:10px 14px}}
.overview summary{{cursor:pointer;font-weight:600;color:#9cd6ff}}
.overview img{{margin-top:10px}}
@media(min-width:820px){{
  main{{padding:24px}}
  h1{{font-size:32px}}
  .pair{{grid-template-columns:1fr 1fr .72fr;gap:18px}}
  .crop{{grid-column:auto;max-width:none}}
}}
</style>
</head>
<body>
<main>
<h1>Why I Sleep At 63 Degrees (DS-50): Round 2 Covers (Y1 to Y8)</h1>
<p>Eight fresh blind variations of your requested scene: shirtless Dan sleeping peacefully in bed (like Round 1 X7) next to a girl bundled up in a winter hat and coat, hilariously freezing cold. Every option includes its Instagram layout, YouTube Shorts layout, and Instagram 3:4 profile grid crop. Tap any image to view full size.</p>
<div class="ok">
  <strong>Video &amp; Backups Ready:</strong> Master and full 27-cue SRT are already cleared and SHA-256 verified on both drives and Google Drive. Reply in chat with your pick (<strong>Y1 to Y8</strong>) and I will install it and schedule DS-50 across all four platforms right away.
</div>
<nav class="top">{subnav}</nav>
<details class="overview" open>
  <summary>All Eight Round 2 Choices At A Glance (3:4 Grid Crops)</summary>
  <a href="img/ds50-r2-all-options.jpg"><img src="img/ds50-r2-all-options.jpg" alt="DS-50 Round 2 all eight cover choices"></a>
</details>
{''.join(sections)}
</main>
</body>
</html>
"""
    (P / "index.html").write_text(page_html)
    print("Built DS-50 Round 2 blind page:", P)


if __name__ == "__main__":
    recs = build_designs()
    build_blind_page(recs)
    print("ALL_DS50_R2_READY")
