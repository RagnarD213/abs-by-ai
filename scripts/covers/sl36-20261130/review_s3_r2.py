#!/usr/bin/env python3
"""Shuffle SL-36 Short 3 Round 2 covers once with blind.py and update the neutral review page at port 9983."""
from pathlib import Path
import hashlib
import html
import json
import shutil
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
O = Path("/Users/danrrose/Projects/_edit_work/SL-36-setup/review-pack")
B = O / "blind-set-s3-r2"
P = O / "page-s3"
P_R1_BACKUP = O / "page-s3-r1"
I = P / "img"

# Preserve Round 1 page once before replacing with Round 2
if P.exists() and not P_R1_BACKUP.exists():
    shutil.copytree(P, P_R1_BACKUP)

I.mkdir(parents=True, exist_ok=True)
rows = json.loads((O / "manifest-s3-r2-private.json").read_text())
tool = ROOT / ".claude/skills/_shared/blind-image/blind.py"

if not (B / ".blind-key.json").exists():
    for r in rows:
        if r["platform"] != "instagram":
            continue
        cmd = [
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
        ]
        subprocess.run(cmd, check=True, capture_output=True)
    subprocess.run(
        [
            sys.executable,
            str(tool),
            "build",
            str(B),
            "--kind",
            "cover",
            "--video",
            "Why Diet Won't Fix True Gynecomastia (SL-36-3)",
            "--shot",
            "Round 2 shirtless poolside gynecomastia covers",
        ],
        check=True,
    )

key = json.loads((B / ".blind-key.json").read_text())
labels_sorted = sorted(key["labels"].keys(), key=lambda x: int(x[1:]))

items = []
sheet = Image.new("RGB", (810, 960), "#0f1724")
sd = ImageDraw.Draw(sheet)

for idx, label in enumerate(labels_sorted):
    km = key["labels"][label]
    design = km["note"]
    by_plat = {r["platform"]: r for r in rows if r["design"] == design}
    obj = {"label": label, "files": {}}
    for plat, r in by_plat.items():
        src = Path(r["path"])
        dst_png = I / f"s3r2-{label}-{plat}.png"
        im = Image.open(src).convert("RGB")
        im.save(dst_png)
        obj["files"][plat] = {
            "file": dst_png.name,
            "sha256": hashlib.sha256(dst_png.read_bytes()).hexdigest(),
            "bytes": dst_png.stat().st_size,
            "size": list(im.size),
        }
        if plat == "youtube":
            dst_jpg = I / f"s3r2-{label}-youtube.jpg"
            im.save(dst_jpg, quality=93, subsampling=0)
            obj["files"]["youtube_jpg"] = {
                "file": dst_jpg.name,
                "sha256": hashlib.sha256(dst_jpg.read_bytes()).hexdigest(),
                "bytes": dst_jpg.stat().st_size,
                "size": list(im.size),
            }

    ig_im = Image.open(I / f"s3r2-{label}-instagram.png")
    grid = ig_im.crop((0, 240, 1080, 1680))
    grid.save(I / f"s3r2-{label}-grid.jpg", quality=94)

    sm = grid.copy()
    sm.thumbnail((250, 334), Image.Resampling.LANCZOS)
    gx = (idx % 3) * 270 + 10
    gy = (idx // 3) * 470 + 44
    sheet.paste(sm, (gx, gy))
    sd.text((gx + 6, gy - 26), f"Round 2 {label}", fill="#ffffff")
    items.append(obj)

sheet.save(I / "s3r2-all-options.jpg", quality=94)

TITLE = "Why Diet Won't Fix True Gynecomastia"
ENGAGEMENT = "Follow for more straight answers on losing chest fat and getting lean."
SLOT = "Monday, February 8, 2027 at 9:00 AM Central (next open Phase 4 Short slot after Short 1 on Feb 2, Short 2 on Feb 4, and DS-32 on Feb 6; all after parent RO-31 on Sunday, January 24, 2027)"
AI_FLAG = "On (approved Short 3 includes one labeled AI clip, A7, from the parent video)"
DESC = """First, you need to know there are two kinds of man boobs: chest fat, and true gynecomastia, which is a firm, rubbery disc of gland tissue right under your nipple.

Diet won't remove gland tissue. You can get ripped and the disc will still be there. See a doctor first because true gynecomastia has a cause, and you want to know what it is. In about a quarter of cases it is left over from puberty, in another quarter nobody finds a cause, and up to a quarter comes from drugs or other substances like anabolic steroids. Less often it comes from low testosterone, a liver or thyroid problem, or rarely a tumor.

If it has been there a long time, surgery is the fix. So if you feel a firm disc, book the doctor instead of starting another diet.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=man-boobs&utm_content=sl36-short3

Full video on this channel: How To Get Rid Of Man Boobs: Chest Fat vs Gynecomastia

This video includes a labeled AI-generated clip.

This is general fitness information, not medical advice.

#Gynecomastia #ManBoobs #ChestFat #MensHealth #Shorts"""

nav = "".join(f'<a href="#{r["label"]}">{r["label"]}</a>' for r in items)
sections = []
for r in items:
    l = r["label"]
    sections.append(
        f'<section id="{l}">'
        f'<h2>Short 3 Round 2 - {l}</h2>'
        f'<div class="pair">'
        f'<figure><figcaption>Instagram (9:16)</figcaption><a href="img/s3r2-{l}-instagram.png?v=2"><img src="img/s3r2-{l}-instagram.png?v=2" alt="Short 3 Round 2 {l} Instagram" loading="lazy"></a></figure>'
        f'<figure><figcaption>YouTube Shorts (9:16)</figcaption><a href="img/s3r2-{l}-youtube.png?v=2"><img src="img/s3r2-{l}-youtube.png?v=2" alt="Short 3 Round 2 {l} YouTube Shorts" loading="lazy"></a></figure>'
        f'<figure class="crop"><figcaption>Instagram Profile Grid (3:4 crop)</figcaption><a href="img/s3r2-{l}-grid.jpg?v=2"><img src="img/s3r2-{l}-grid.jpg?v=2" alt="Short 3 Round 2 {l} Instagram profile grid" loading="lazy"></a></figure>'
        f"</div>"
        f"</section>"
    )

page_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Why Diet Won't Fix True Gynecomastia (Short 3 Round 2) - Blind Cover Review</title>
<style>
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:70px}}
body{{margin:0;background:#0d1521;color:#f3f6fb;font:16px/1.5 -apple-system,BlinkMacSystemFont,Arial,sans-serif}}
main{{max-width:1220px;margin:auto;padding:14px}}
h1{{font-size:24px;line-height:1.18;margin:8px 0 10px}}
h2{{margin:0 0 12px;font-size:22px}}
h3{{margin:0 0 8px;font-size:17px;color:#9cd6ff}}
p{{color:#c8d5e4;max-width:860px;margin:8px 0}}
.status{{color:#9ce8c2;font-weight:600}}
.pkg{{background:#142031;border:1px solid #304560;border-radius:12px;padding:14px;margin:14px 0}}
.pkg pre{{white-space:pre-wrap;font:14px/1.48 -apple-system,BlinkMacSystemFont,Arial,sans-serif;background:#0c1420;padding:12px;border-radius:8px;border:1px solid #25364c;color:#e6eef8;margin:8px 0}}
.kv{{font-size:14px;margin:6px 0;color:#dce6f3}}
.kv strong{{color:#ffffff}}
nav{{position:sticky;top:0;display:flex;flex-wrap:wrap;gap:6px;padding:10px 0;background:#0d1521;z-index:5;border-bottom:1px solid #223246}}
nav a{{color:#e7f0ff;border:1px solid #4b6583;border-radius:7px;padding:6px 13px;text-decoration:none;font-weight:600}}
nav a:hover{{background:#1e3048}}
section{{scroll-margin-top:64px;margin:18px 0;padding:14px;background:#172334;border:1px solid #33465f;border-radius:12px}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
figure{{margin:0}}
figcaption{{margin-bottom:6px;font-size:13px;color:#cad6e6}}
img{{display:block;width:100%;height:auto;border-radius:5px;border:1px solid #2a3c54}}
.crop{{grid-column:1/3;max-width:220px}}
.overview{{margin:14px 0;background:#131f2f;border:1px solid #2d4058;border-radius:10px;padding:10px 14px}}
.overview summary{{cursor:pointer;font-weight:600;color:#9cd6ff}}
.overview img{{margin-top:10px}}
a{{color:#8acaff}}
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
<h1>Short 3 Round 2: {html.escape(TITLE)}</h1>
<p>Six blind shirtless poolside gynecomastia cover choices (X1 to X6), built from your Round 2 direction. Each option includes its Instagram layout, YouTube Shorts layout, and Instagram 3:4 profile grid crop. Tap any image to view it full size.</p>
<p><strong>Reply in chat with your chosen Round 2 cover label (X1 to X6)</strong> and any edits to the title, description, or release slot below. You can also pick different covers for Instagram and YouTube.</p>
<p class="status">Approved Short 3 master, SRT captions, and check records are SHA-256 verified on the project drive, Extreme drive, and public Google Drive. Nothing for Short 3 has been uploaded or scheduled yet.</p>

<div class="pkg">
  <h3>Proposed Organic Short Packaging (Short 3)</h3>
  <div class="kv"><strong>Title:</strong> {html.escape(TITLE)}</div>
  <div class="kv"><strong>Engagement Prompt / Pinned Comment:</strong> {html.escape(ENGAGEMENT)}</div>
  <div class="kv"><strong>Proposed Release Slot:</strong> {html.escape(SLOT)}</div>
  <div class="kv"><strong>AI-Generated Video Flag:</strong> {html.escape(AI_FLAG)}</div>
  <div class="kv"><strong>Description / Caption (YouTube UTM shown; Facebook, Instagram, and TikTok use matching UTM links):</strong></div>
  <pre>{html.escape(DESC)}</pre>
</div>

<nav>{nav}</nav>

<details class="overview" open>
  <summary>Short 3 Round 2: All Six Cover Choices At A Glance (3:4 Grid Crops)</summary>
  <a href="img/s3r2-all-options.jpg?v=2"><img src="img/s3r2-all-options.jpg?v=2" alt="Short 3 Round 2 all six cover choices"></a>
</details>

{''.join(sections)}
</main>
</body>
</html>
"""

(P / "index.html").write_text(page_html)
(O / "manifest-s3-r2-neutral.json").write_text(json.dumps(items, indent=2) + "\n")
print("Built neutral SL-36 Short 3 Round 2 review page:", P)
