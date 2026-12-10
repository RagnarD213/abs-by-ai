#!/usr/bin/env python3
"""Shuffle SL-22 Round 2 covers (Short 2 Venice Beach 6 options + Short 3 X3 food realism 3 options) via blind.py."""
from pathlib import Path
import hashlib
import html
import json
import shutil
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
O = Path("/Users/danrrose/Projects/_edit_work/SL-22-setup/review-pack-r2")
P = O / "page"
I = P / "img"
I.mkdir(parents=True, exist_ok=True)

all_rows = json.loads((O / "manifest-private.json").read_text())
tool = ROOT / ".claude/skills/_shared/blind-image/blind.py"

GROUPS = {
    "S2R2": {
        "anchor": "short2",
        "label": "Short 2 (Round 2 - Venice Beach)",
        "title": "Pick The Gym With The Most Ripped People",
        "blind_video": "Pick The Gym With The Most Ripped People (SL-22-2)",
        "shot": "Round 2 Venice Beach covers",
        "note": "Six blind Venice Beach / Muscle Beach outdoor gym cover choices (X1 to X6) with bigger, ultra-ripped bodybuilders around you, majority female.",
    },
    "S3R2": {
        "anchor": "short3",
        "label": "Short 3 (Round 2 - X3 Realistic Food Variations)",
        "title": "Healthy Food Is Cheaper Than Junk Food",
        "blind_video": "Healthy Food Is Cheaper Than Junk Food (SL-22-3)",
        "shot": "Round 2 X3 food realism variations",
        "note": "Three blind variations (X1 to X3) keeping your favorite X3 concept and layout identical while upgrading the food in front of the overweight guy to look like a real candid diner/fast-food photo.",
    },
}

neutral_manifest = {}
blocks_html = []

for gk in ("S2R2", "S3R2"):
    meta = GROUPS[gk]
    rows = all_rows[gk]
    B = O / f"blind-set-{gk.lower()}"
    if not (B / ".blind-key.json").exists():
        for r in rows:
            if r["platform"] != "instagram":
                continue
            subprocess.run([
                sys.executable, str(tool), "add", str(B),
                "--source", r["source"], "--file", r["path"], "--note", r["design"],
            ], check=True, capture_output=True)
        subprocess.run([
            sys.executable, str(tool), "build", str(B),
            "--kind", "cover", "--video", meta["blind_video"], "--shot", meta["shot"],
        ], check=True)

    key = json.loads((B / ".blind-key.json").read_text())
    labels_sorted = sorted(key["labels"].keys(), key=lambda x: int(x[1:]))

    items = []
    cols = 3
    rows_n = (len(labels_sorted) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 320 + 20, rows_n * 470 + 10), "#0f1724")
    sd = ImageDraw.Draw(sheet)

    for idx, label in enumerate(labels_sorted):
        km = key["labels"][label]
        design = km["note"]
        by_plat = {r["platform"]: r for r in rows if r["design"] == design}
        obj = {"label": label, "files": {}}
        for plat, r in by_plat.items():
            src = Path(r["path"])
            dst_png = I / f"{gk.lower()}-{label}-{plat}.png"
            im = Image.open(src).convert("RGB")
            im.save(dst_png)
            obj["files"][plat] = {
                "file": dst_png.name,
                "sha256": hashlib.sha256(dst_png.read_bytes()).hexdigest(),
                "bytes": dst_png.stat().st_size,
            }
            if plat == "youtube":
                dst_jpg = I / f"{gk.lower()}-{label}-youtube.jpg"
                im.save(dst_jpg, quality=93, subsampling=0)
                obj["files"]["youtube_jpg"] = {"file": dst_jpg.name, "bytes": dst_jpg.stat().st_size}

        ig_im = Image.open(I / f"{gk.lower()}-{label}-instagram.png")
        grid = ig_im.crop((0, 240, 1080, 1680))
        grid.save(I / f"{gk.lower()}-{label}-grid.jpg", quality=94)

        sm = grid.copy()
        sm.thumbnail((290, 386), Image.Resampling.LANCZOS)
        gx = (idx % cols) * 320 + 20
        gy = (idx // cols) * 470 + 44
        sheet.paste(sm, (gx, gy))
        sd.text((gx + 6, gy - 26), f"{gk[:2]} {label}", fill="#ffffff")
        items.append(obj)

    sheet_name = f"{gk.lower()}-all-options.jpg"
    sheet.save(I / sheet_name, quality=94)
    neutral_manifest[gk] = items

    subnav = "".join(f'<a href="#{gk.lower()}-{r["label"]}">{r["label"]}</a>' for r in items)
    sections = []
    for r in items:
        l = r["label"]
        sections.append(
            f'<section id="{gk.lower()}-{l}">'
            f'<h3>{html.escape(meta["label"])} - {l}</h3>'
            f'<div class="pair">'
            f'<figure><figcaption>Instagram (9:16)</figcaption><a href="img/{gk.lower()}-{l}-instagram.png"><img src="img/{gk.lower()}-{l}-instagram.png" alt="{l} Instagram" loading="lazy"></a></figure>'
            f'<figure><figcaption>YouTube Shorts (9:16)</figcaption><a href="img/{gk.lower()}-{l}-youtube.png"><img src="img/{gk.lower()}-{l}-youtube.png" alt="{l} YouTube Shorts" loading="lazy"></a></figure>'
            f'<figure class="crop"><figcaption>Instagram Profile Grid (3:4 crop)</figcaption><a href="img/{gk.lower()}-{l}-grid.jpg"><img src="img/{gk.lower()}-{l}-grid.jpg" alt="{l} grid crop" loading="lazy"></a></figure>'
            f"</div>"
            f"</section>"
        )

    blocks_html.append(
        f"""
<div class="short-block" id="{meta['anchor']}">
  <h2>{html.escape(meta['label'])}: {html.escape(meta['title'])}</h2>
  <p>{html.escape(meta['note'])}</p>
  <div class="subnav">{subnav}</div>
  <details class="overview" open>
    <summary>All Options At A Glance (3:4 Grid Crops)</summary>
    <a href="img/{sheet_name}"><img src="img/{sheet_name}" alt="All options"></a>
  </details>
  {''.join(sections)}
</div>
"""
    )

page_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>What To Buy Shorts (SL-22): Round 2 Cover Choices (Shorts 2 &amp; 3)</title>
<style>
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:76px}}
body{{margin:0;background:#0d1521;color:#f3f6fb;font:16px/1.5 -apple-system,BlinkMacSystemFont,Arial,sans-serif}}
main{{max-width:1220px;margin:auto;padding:14px}}
h1{{font-size:24px;line-height:1.18;margin:8px 0 10px}}
h2{{margin:24px 0 10px;font-size:22px;color:#ffd836;border-bottom:2px solid #2b4260;padding-bottom:6px}}
h3{{margin:0 0 12px;font-size:20px}}
p{{color:#c8d5e4;max-width:880px;margin:8px 0}}
.status{{color:#9ce8c2;font-weight:600}}
nav.top{{position:sticky;top:0;display:flex;flex-wrap:wrap;gap:8px;padding:10px 0;background:#0d1521;z-index:10;border-bottom:1px solid #223246}}
nav.top a{{color:#111418;background:#ffd836;border-radius:8px;padding:7px 14px;text-decoration:none;font-weight:700}}
.subnav{{display:flex;flex-wrap:wrap;gap:6px;padding:8px 0}}
.subnav a{{color:#e7f0ff;border:1px solid #4b6583;border-radius:7px;padding:6px 13px;text-decoration:none;font-weight:600}}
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
  h1{{font-size:34px}}
  .pair{{grid-template-columns:1fr 1fr .72fr;gap:18px}}
  .crop{{grid-column:auto;max-width:none}}
}}
</style>
</head>
<body>
<main>
<h1>What To Buy Shorts (SL-22): Round 2 Cover Review (Shorts 2 &amp; 3)</h1>
<p class="status">Short 1 (Buy Salmon Before You Fund Your 401k) is finalized with your X2 pick and queued/verified across all four platforms.</p>
<p><strong>Reply in chat with your pick for Short 2 (X1 to X6) and Short 3 (X1 to X3)</strong> so I can install both and finish setup.</p>
<nav class="top">
  <a href="#short2">Short 2: Venice Beach (X1-X6)</a>
  <a href="#short3">Short 3: X3 Realistic Food (X1-X3)</a>
</nav>
{''.join(blocks_html)}
</main>
</body>
</html>
"""

assert "\u2014" not in page_html and "\u2013" not in page_html, "em/en dash found"
(P / "index.html").write_text(page_html)
(O / "manifest-neutral.json").write_text(json.dumps(neutral_manifest, indent=2) + "\n")
print("Built neutral SL-22 Round 2 review page:", P)
