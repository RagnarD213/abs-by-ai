#!/usr/bin/env python3
"""Shuffle SL-36 Shorts 1 & 2 covers once with blind.py, pair IG + YT + 3:4 grid crops, build neutral review page."""
from pathlib import Path
import hashlib
import html
import json
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
O = Path("/Users/danrrose/Projects/_edit_work/SL-36-setup/review-pack")
P = O / "page"
I = P / "img"
I.mkdir(parents=True, exist_ok=True)

all_rows = json.loads((O / "manifest-private.json").read_text())
tool = ROOT / ".claude/skills/_shared/blind-image/blind.py"

SHORTS_META = {
    "S1": {
        "anchor": "short1",
        "short_label": "Short 1",
        "title": "Man Boobs Or Chest Fat? Do This Check",
        "blind_video": "Man Boobs Or Chest Fat? Do This Check (SL-36-1)",
        "slot": "Tuesday, January 26, 2027 at 6:00 PM Central (earliest open Phase 3 Short slot; 2 days after parent How To Get Rid Of Man Boobs goes public Sunday, January 24, 2027 at 9:00 AM Central)",
        "ai_flag": "On (approved Short 1 includes two labeled AI clips from the parent video)",
        "engagement": "Follow for more straight answers on losing chest fat and getting lean.",
        "desc": """You think you have man boobs, but you probably just have chest fat, and it comes off the same way your belly fat does.

There are two kinds of man boobs. Chest fat is soft and spread across your whole chest, and it comes from having too much body fat. True gynecomastia is a firm, rubbery disc of gland tissue right under your nipple. That is breast tissue, not fat.

Feel around your nipple: soft and spread out is fat, a firm disc right under the nipple is gland. If you are not sure, it is probably fat. A doctor can tell you for sure in about a minute.

Check yourself today so you know which fix you need.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=man-boobs&utm_content=sl36-short1

Full video on this channel: How To Get Rid Of Man Boobs: Chest Fat vs Gynecomastia

This video includes labeled AI-generated clips.

This is general fitness information, not medical advice.

#ManBoobs #ChestFat #Gynecomastia #FatLoss #Shorts""",
    },
    "S2": {
        "anchor": "short2",
        "short_label": "Short 2",
        "title": "You Can't Spot Reduce Chest Fat",
        "blind_video": "You Can't Spot Reduce Chest Fat (SL-36-2)",
        "slot": "Tuesday, February 2, 2027 at 9:00 AM Central (earliest open Phase 4 Short slot; after parent How To Get Rid Of Man Boobs goes public Sunday, January 24, 2027 at 9:00 AM Central)",
        "ai_flag": "Off (100% real camera footage, real Dan exercise B-roll, real photos, and real stock footage; zero AI clips)",
        "engagement": "Follow for more simple workouts and fat-loss tips that actually work.",
        "desc": """Your chest leans out with the rest of you, and you can't spot reduce it any more than you can spot reduce your belly.

To lose chest fat, drop your overall body fat by cutting every liquid calorie (soda, juice, sweet coffee, and alcohol), tracking your calories with AI, and getting your appetite under control. On Zepbound, I went from 192 to about 175 in about 3 months because I wasn't as hungry.

At the same time, add push-ups and chest flies to your workouts this week so you build the muscle under the fat. As the fat comes off, what is left looks like a real chest instead of a saggy man boob.

Pair push-ups and chest flies with lower calories, and you will be shocked at how different your chest looks in a t-shirt within a few months.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=man-boobs&utm_content=sl36-short2

Full video on this channel: How To Get Rid Of Man Boobs: Chest Fat vs Gynecomastia

This is general fitness information, not medical advice. Ask your doctor before starting any medication.

#ChestFat #ManBoobs #Pushups #FatLoss #Shorts""",
    },
}

neutral_manifest = {}
blocks_html = []

for sk in ("S1", "S2"):
    meta_s = SHORTS_META[sk]
    rows = all_rows[sk]
    B = O / f"blind-set-{sk.lower()}"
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
            if not r["comparison_eligible"]:
                cmd.append("--not-comparison")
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
                meta_s["blind_video"],
                "--shot",
                "Initial cover choices",
            ],
            check=True,
        )

    key = json.loads((B / ".blind-key.json").read_text())
    labels_sorted = sorted(key["labels"].keys(), key=lambda x: int(x[1:]))

    items = []
    sheet = Image.new("RGB", (1080, 960), "#0f1724")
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
        gx = (idx % 4) * 270 + 10
        gy = (idx // 4) * 470 + 44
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
  <div class="pkg">
    <h4>Proposed Organic Short Packaging ({meta_s['short_label']})</h4>
    <div class="kv"><strong>Title:</strong> {html.escape(meta_s['title'])}</div>
    <div class="kv"><strong>Engagement Prompt / Pinned Comment:</strong> {html.escape(meta_s['engagement'])}</div>
    <div class="kv"><strong>Proposed Release Slot:</strong> {html.escape(meta_s['slot'])}</div>
    <div class="kv"><strong>AI-Generated Video Flag:</strong> {html.escape(meta_s['ai_flag'])}</div>
    <div class="kv"><strong>Description / Caption (YouTube UTM shown; Facebook, Instagram, and TikTok use matching UTM links):</strong></div>
    <pre>{html.escape(meta_s['desc'])}</pre>
  </div>
  <div class="subnav">{subnav}</div>
  <details class="overview" open>
    <summary>{meta_s['short_label']}: All Eight Cover Choices At A Glance (3:4 Grid Crops)</summary>
    <a href="img/{sheet_name}"><img src="img/{sheet_name}" alt="{meta_s['short_label']} all eight cover choices"></a>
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
<title>Man Boobs Shorts 1 &amp; 2 - Blind Cover &amp; Packaging Review</title>
<style>
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:76px}}
body{{margin:0;background:#0d1521;color:#f3f6fb;font:16px/1.5 -apple-system,BlinkMacSystemFont,Arial,sans-serif}}
main{{max-width:1220px;margin:auto;padding:14px}}
h1{{font-size:24px;line-height:1.18;margin:8px 0 10px}}
h2{{margin:24px 0 10px;font-size:22px;color:#ffd836;border-bottom:2px solid #2b4260;padding-bottom:6px}}
h3{{margin:0 0 12px;font-size:20px}}
h4{{margin:0 0 8px;font-size:17px;color:#9cd6ff}}
p{{color:#c8d5e4;max-width:880px;margin:8px 0}}
.status{{color:#9ce8c2;font-weight:600}}
.note{{color:#ffd98a;font-size:14px}}
.pkg{{background:#142031;border:1px solid #304560;border-radius:12px;padding:14px;margin:14px 0}}
.pkg pre{{white-space:pre-wrap;font:14px/1.48 -apple-system,BlinkMacSystemFont,Arial,sans-serif;background:#0c1420;padding:12px;border-radius:8px;border:1px solid #25364c;color:#e6eef8;margin:8px 0}}
.kv{{font-size:14px;margin:6px 0;color:#dce6f3}}
.kv strong{{color:#ffffff}}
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
<h1>Man Boobs Shorts 1 &amp; 2: Blind Cover &amp; Packaging Review</h1>
<p>Eight blind cover choices (X1 to X8) for each approved Short. Every option includes its Instagram layout, YouTube Shorts layout, and Instagram 3:4 profile grid crop. Tap any image to view it full size.</p>
<p><strong>Reply in chat with your pick for Short 1 (X1 to X8) and your pick for Short 2 (X1 to X8)</strong> plus any edits to the titles, descriptions, or release slots below. You can also pick different covers for Instagram and YouTube.</p>
<p class="status">Both approved masters, SRT captions, and check records are SHA-256 verified on the project drive, Extreme drive, and public Google Drive. Nothing has been uploaded or scheduled in Blotato yet.</p>
<p class="note">Short 3 (Why Diet Won't Fix True Gynecomastia) is held pending your final render approval at http://127.0.0.1:9819/#s3.</p>

<nav class="top">
  <a href="#short1">Short 1: Man Boobs Or Chest Fat?</a>
  <a href="#short2">Short 2: You Can't Spot Reduce Chest Fat</a>
</nav>

{''.join(blocks_html)}
</main>
</body>
</html>
"""

(P / "index.html").write_text(page_html)
(O / "manifest-neutral.json").write_text(json.dumps(neutral_manifest, indent=2) + "\n")
print("Built neutral SL-36 Shorts 1 & 2 review page:", P)
