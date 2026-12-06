#!/usr/bin/env python3
"""Shuffle SL-29 Round 2 (5 video-screenshot reaction covers per Short) via blind.py and build neutral review page."""
from pathlib import Path
import hashlib
import html
import json
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
O = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup/r2/review-pack")
P = O / "page"
I = P / "img"
I.mkdir(parents=True, exist_ok=True)

all_rows = json.loads((O / "manifest-private.json").read_text())
tool = ROOT / ".claude/skills/_shared/blind-image/blind.py"

SHORTS_META = {
    "S1": {
        "anchor": "short1",
        "short_label": "Short 1",
        "title": "Why Amy Schumer Quit Ozempic For Zepbound",
        "blind_video": "Why Amy Schumer Quit Ozempic For Zepbound (SL-29-1)",
        "duration": "58.84 s (approved 1.123x)",
        "ai_flag": "Off (zero AI video clips; real Howard Stern clip, real @amyschumer photo, NEJM 2025 study card)",
        "engagement": "Have you tried Ozempic or Zepbound, and how were the side effects for you?",
    },
    "S2": {
        "anchor": "short2",
        "short_label": "Short 2",
        "title": "How To Avoid Ozempic Face On Weight-Loss Meds",
        "blind_video": "How To Avoid Ozempic Face On Weight-Loss Meds (SL-29-2)",
        "duration": "59.76 s (approved 1.023x)",
        "ai_flag": "On (contains labeled moving AI newspaper clip at 0:51.7 to 0:54.7)",
        "engagement": "Do horror stories like Sharon Osbourne's make you hesitant to try weight-loss meds?",
    },
    "S3": {
        "anchor": "short3",
        "short_label": "Short 3",
        "title": "Why Stopping Ozempic Brings The Weight Back",
        "blind_video": "Why Stopping Ozempic Brings The Weight Back (SL-29-3)",
        "duration": "50.58 s (approved 1.000x)",
        "ai_flag": "Off (zero AI video clips; real Oprah interview clip, JAMA 2024 trial graph)",
        "engagement": "If you took a GLP-1 to get lean, would you stay on a tiny maintenance microdose?",
    },
}

neutral_manifest = {}
blocks_html = []

for sk in ("S1", "S2", "S3"):
    meta_s = SHORTS_META[sk]
    rows = all_rows[sk]
    B = O / f"blind-set-r2-{sk.lower()}"
    if not (B / ".blind-key.json").exists():
        for r in rows:
            if r["platform"] != "instagram":
                continue
            subprocess.run(
                [
                    sys.executable,
                    str(tool),
                    "add",
                    str(B),
                    "--source",
                    r["source"],
                    "--file",
                    r["path"],
                    "--note",
                    r["design"],
                ],
                check=True,
                capture_output=True,
            )
        subprocess.run(
            [
                sys.executable,
                str(tool),
                "build",
                str(B),
                "--kind",
                "cover",
                "--video",
                meta_s["blind_video"],
                "--shot",
                "Round 2 video-screenshot reaction covers",
            ],
            check=True,
        )

    key = json.loads((B / ".blind-key.json").read_text())
    labels_sorted = sorted(key["labels"].keys(), key=lambda x: int(x[1:]))

    items = []
    sheet = Image.new("RGB", (1350, 420), "#0f1724")
    sd = ImageDraw.Draw(sheet)

    for idx, label in enumerate(labels_sorted):
        km = key["labels"][label]
        design = km["note"]
        by_plat = {r["platform"]: r for r in rows if r["design"] == design}
        obj = {"label": label, "files": {}}
        for plat, r in by_plat.items():
            src = Path(r["path"])
            dst_png = I / f"{sk.lower()}-{label}-{plat}.png"
            im = Image.open(src).convert("RGB")
            im.save(dst_png)
            obj["files"][plat] = {
                "file": dst_png.name,
                "sha256": hashlib.sha256(dst_png.read_bytes()).hexdigest(),
                "bytes": dst_png.stat().st_size,
                "size": list(im.size),
            }
            if plat == "youtube":
                dst_jpg = I / f"{sk.lower()}-{label}-youtube.jpg"
                im.save(dst_jpg, quality=93, subsampling=0)
                obj["files"]["youtube_jpg"] = {
                    "file": dst_jpg.name,
                    "sha256": hashlib.sha256(dst_jpg.read_bytes()).hexdigest(),
                    "bytes": dst_jpg.stat().st_size,
                    "size": list(im.size),
                }

        ig_im = Image.open(I / f"{sk.lower()}-{label}-instagram.png")
        grid = ig_im.crop((0, 240, 1080, 1680))
        grid.save(I / f"{sk.lower()}-{label}-grid.jpg", quality=94)

        sm = grid.copy()
        sm.thumbnail((250, 334), Image.Resampling.LANCZOS)
        gx = idx * 270 + 10
        gy = 48
        sheet.paste(sm, (gx, gy))
        sd.text((gx + 6, gy - 26), f"{meta_s['short_label']} {label}", fill="#ffffff")
        items.append(obj)

    sheet_name = f"{sk.lower()}-all-options.jpg"
    sheet.save(I / sheet_name, quality=94)
    neutral_manifest[sk] = items

    subnav = "".join(f'<a href="#{sk.lower()}-{r["label"]}">{r["label"]}</a>' for r in items)
    sections = []
    for r in items:
        l = r["label"]
        sections.append(
            f'<section id="{sk.lower()}-{l}">'
            f'<h3>{meta_s["short_label"]} - {l}</h3>'
            f'<div class="pair">'
            f'<figure><figcaption>Instagram (9:16)</figcaption><a href="img/{sk.lower()}-{l}-instagram.png"><img src="img/{sk.lower()}-{l}-instagram.png" alt="{meta_s["short_label"]} {l} Instagram" loading="lazy"></a></figure>'
            f'<figure><figcaption>YouTube Shorts (9:16)</figcaption><a href="img/{sk.lower()}-{l}-youtube.png"><img src="img/{sk.lower()}-{l}-youtube.png" alt="{meta_s["short_label"]} {l} YouTube Shorts" loading="lazy"></a></figure>'
            f'<figure class="crop"><figcaption>Instagram Profile Grid (3:4 crop)</figcaption><a href="img/{sk.lower()}-{l}-grid.jpg"><img src="img/{sk.lower()}-{l}-grid.jpg" alt="{meta_s["short_label"]} {l} Instagram profile grid" loading="lazy"></a></figure>'
            f"</div>"
            f"</section>"
        )

    blocks_html.append(
        f"""
<div class="short-block" id="{meta_s['anchor']}">
  <h2>{meta_s['short_label']}: {html.escape(meta_s['title'])}</h2>
  <div class="subnav">{subnav}</div>
  <details class="overview" open>
    <summary>{meta_s['short_label']}: All Five Reaction Choices Side By Side (3:4 Grid Crops)</summary>
    <a href="img/{sheet_name}"><img src="img/{sheet_name}" alt="{meta_s['short_label']} all five reaction choices"></a>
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
<title>Celebrity Ozempic Shorts (SL-29): Round 2 Video-Screenshot Reaction Covers</title>
<style>
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:76px}}
body{{margin:0;background:#0d1521;color:#f3f6fb;font:16px/1.5 -apple-system,BlinkMacSystemFont,Arial,sans-serif}}
main{{max-width:1280px;margin:auto;padding:14px}}
h1{{font-size:24px;line-height:1.18;margin:8px 0 10px}}
h2{{margin:24px 0 10px;font-size:22px;color:#ffd836;border-bottom:2px solid #2b4260;padding-bottom:6px}}
h3{{margin:0 0 12px;font-size:20px}}
p{{color:#c8d5e4;max-width:920px;margin:8px 0}}
.status{{color:#9ce8c2;font-weight:600}}
nav.top{{position:sticky;top:0;display:flex;flex-wrap:wrap;gap:8px;padding:10px 0;background:#0d1521;z-index:10;border-bottom:1px solid #223246}}
nav.top a{{color:#111418;background:#ffd836;border-radius:8px;padding:7px 14px;text-decoration:none;font-weight:700}}
nav.top a:hover{{background:#ffe675}}
.subnav{{display:flex;flex-wrap:wrap;gap:6px;padding:8px 0}}
.subnav a{{color:#e7f0ff;border:1px solid #4b6583;border-radius:7px;padding:6px 13px;text-decoration:none;font-weight:600}}
.subnav a:hover{{background:#1e3048}}
section{{scroll-margin-top:76px;margin:18px 0;padding:14px;background:#172334;border:1px solid #33465f;border-radius:12px}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
figure{{margin:0}}
figcaption{{margin-bottom:6px;font-size:13px;color:#cad6e6}}
img{{display:block;width:100%;height:auto;border-radius:5px;border:1px solid #2a3c54}}
.crop{{grid-column:1 / -1;max-width:460px}}
.overview{{margin:12px 0;padding:10px;background:#121d2d;border:1px solid #2a3c54;border-radius:10px}}
.overview summary{{cursor:pointer;font-weight:700;margin-bottom:10px}}
.reply-box{{background:#142031;border:1px solid #3c5a7c;border-radius:12px;padding:14px;margin:22px 0}}
textarea{{width:100%;min-height:110px;background:#0b121e;color:#f3f6fb;border:1px solid #466487;border-radius:8px;padding:10px;font:15px/1.45 -apple-system,BlinkMacSystemFont,Arial,sans-serif}}
button{{margin-top:8px;background:#ffd836;color:#111418;border:none;border-radius:8px;padding:8px 16px;font-weight:700;font-size:15px;cursor:pointer}}
@media(min-width:960px){{.pair{{grid-template-columns:1fr 1fr 0.85fr}}.crop{{grid-column:auto;max-width:none}}}}
</style>
</head>
<body>
<main>
  <h1>Celebrity Ozempic Shorts (SL-29): Round 2 Video-Screenshot Reaction Covers</h1>
  <p class="status">Round 2 rebuilt to look like real paused screenshots straight from each Short: full-screen reacted-to clip in the background, video-matched foreground reaction with zero white sticker outline, and the video's Soft Blue title header. Nothing uploaded or scheduled yet.</p>
  <p>Each Short has <strong>5 shuffled blind reaction options (X1 to X5)</strong> showing a different foreground reaction. Pick your favorite X1 to X5 for each Short.</p>
  <nav class="top">
    <a href="#short1">Short 1: Amy Schumer</a>
    <a href="#short2">Short 2: Ozempic Face</a>
    <a href="#short3">Short 3: Weight Regain</a>
    <a href="#reply">Reply Template</a>
  </nav>
  {''.join(blocks_html)}
  <div class="reply-box" id="reply">
    <h3>Quick Reply Template</h3>
    <textarea id="r">Short 1 (Amy Schumer): X
Short 2 (Ozempic Face): X
Short 3 (Weight Regain): X
Any tweaks:</textarea>
    <button type="button" onclick="navigator.clipboard.writeText(document.getElementById('r').value)">Copy reply</button>
  </div>
</main>
</body>
</html>
"""

(P / "index.html").write_text(page_html)
(P / "manifest.json").write_text(json.dumps(neutral_manifest, indent=2) + "\n")
print("Wrote Round 2 neutral blind review page to:", P / "index.html")
