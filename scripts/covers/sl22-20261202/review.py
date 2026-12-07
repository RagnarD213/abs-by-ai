#!/usr/bin/env python3
"""Shuffle SL-22 Shorts 1, 2 & 3 covers once with blind.py, pair IG + YT + 3:4 grid crops, build neutral review page."""
from pathlib import Path
import hashlib
import html
import json
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
O = Path("/Users/danrrose/Projects/_edit_work/SL-22-setup/review-pack")
P = O / "page"
I = P / "img"
I.mkdir(parents=True, exist_ok=True)

all_rows = json.loads((O / "manifest-private.json").read_text())
tool = ROOT / ".claude/skills/_shared/blind-image/blind.py"

SHORTS_META = {
    "S1": {
        "anchor": "short1",
        "short_label": "Short 1",
        "title": "Buy Salmon Before You Fund Your 401k",
        "blind_video": "Buy Salmon Before You Fund Your 401k (SL-22-1)",
        "slot": "Monday, February 15, 2027 at 9:00 AM Central (Phase 4 kitchen Short slot, after parent RO-20C releases Wed Dec 16, 2026 and after SL-21 Feb 8/10/12)",
        "ai_flag": "Off (100% real camera footage and approved real stock inserts; zero AI clips)",
        "engagement": "Do you spend more on good food each month or on your retirement account?",
        "desc": """Eating healthy gets way easier when you actually look forward to your meals. When I eat $20 a pound salmon, $30 a pound steak, or $30 a pound tuna, meal prep feels like a privilege instead of a sacrifice.

I know plenty of people who say they can't afford $30 a week for salmon while contributing to a 401k every month. If you neglect your health to save a few extra bucks, that retirement money ends up going straight to hospital visits and medication in your 60s and 70s.

Max out your health spending before worrying about funding a retirement account.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=what-to-buy&utm_content=sl22-short1

Full video on this channel: What To Buy For Your Health At Every Income Level

This is my opinion, not medical or financial advice.

#HealthyEating #Salmon #NutritionTips #FatLoss #Shorts""",
    },
    "S2": {
        "anchor": "short2",
        "short_label": "Short 2",
        "title": "Pick The Gym With The Most Ripped People",
        "blind_video": "Pick The Gym With The Most Ripped People (SL-22-2)",
        "slot": "Wednesday, February 17, 2027 at 9:00 AM Central (Phase 4 kitchen Short slot, after parent RO-20C releases Wed Dec 16, 2026)",
        "ai_flag": "Off (100% real camera footage, real Dan October 23 gym B-roll, and real stock inserts; zero AI clips)",
        "engagement": "Do you train harder at a gym with fit people around you or at home?",
        "desc": """Training around bodybuilders and fitness models changes your mentality fast. Even if you never talk to them, you absorb their energy and standards just by being in the same room.

You become like the people you spend the most time around, and that includes the people training in your environment. That is why a good gym membership is worth $80 to $120 a month even if you already have a home gym setup.

Don't pick the most expensive gym or the one with the fanciest equipment. Pick the gym with the most ripped people.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=what-to-buy&utm_content=sl22-short2

Full video on this channel: What To Buy For Your Health At Every Income Level

#GymTips #FitnessMotivation #WorkoutEnvironment #GetRipped #Shorts""",
    },
    "S3": {
        "anchor": "short3",
        "short_label": "Short 3",
        "title": "Healthy Food Is Cheaper Than Junk Food",
        "blind_video": "Healthy Food Is Cheaper Than Junk Food (SL-22-3)",
        "slot": "Friday, February 19, 2027 at 9:00 AM Central (Phase 4 kitchen Short slot, after parent RO-20C releases Wed Dec 16, 2026)",
        "ai_flag": "On (approved Short 3 includes one labeled AI-generated clip from RO-20C round 6)",
        "engagement": "What is your go-to cheap healthy meal when you are on a tight budget?",
        "desc": """Healthy food is going to save you money compared to eating the standard American diet. If you are broke right now, you do not need luxury or organic groceries.

Get a Costco membership and buy chicken thighs, drumsticks, or chicken breasts, a little bit of rice, and cruciferous vegetables like broccoli, Brussels sprouts, or cabbage. Want to save even more money and get leaner faster? Skip the rice and stick to chicken and vegetables.

Stop saying you don't have enough money for healthy food. Start thinking instead: I don't have enough money to buy junk food.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=what-to-buy&utm_content=sl22-short3

Full video on this channel: What To Buy For Your Health At Every Income Level

This video includes a labeled AI-generated clip.

#BudgetFitness #HealthyFood #CostcoFinds #FatLoss #Shorts""",
    },
}

neutral_manifest = {}
blocks_html = []

for sk in ("S1", "S2", "S3"):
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
<title>What To Buy Shorts (SL-22): Blind Cover &amp; Packaging Review</title>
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
<h1>What To Buy Shorts (SL-22): Blind Cover &amp; Packaging Review</h1>
<p>Eight blind cover choices (X1 to X8) for each of your three approved Look C Shorts. Every option shows its Instagram layout, YouTube Shorts layout, and Instagram 3:4 profile grid crop. Tap any image to view it full size.</p>
<p><strong>Reply in chat with your pick for Short 1 (X1 to X8), Short 2 (X1 to X8), and Short 3 (X1 to X8)</strong> plus any edits to the titles, descriptions, pinned questions, or release slots below. You can also pick different covers for Instagram and YouTube.</p>
<p class="status">All three finalized Look C masters, SRT captions, and gate records are SHA-256 verified on your Mac, Extreme drive, Expansion drive, and public Google Drive (https://drive.google.com/open?id=1hNIVsMttXPfIH-Y5MC6pncNnyL3vXBeA). Nothing has been uploaded to Blotato or scheduled yet.</p>

<nav class="top">
  <a href="#short1">Short 1: Buy Salmon Before Your 401k</a>
  <a href="#short2">Short 2: Most Ripped People Gym</a>
  <a href="#short3">Short 3: Healthy Food Is Cheaper</a>
</nav>

{''.join(blocks_html)}
</main>
</body>
</html>
"""

assert "\u2014" not in page_html and "\u2013" not in page_html, "em/en dash found"
(P / "index.html").write_text(page_html)
(O / "manifest-neutral.json").write_text(json.dumps(neutral_manifest, indent=2) + "\n")
print("Built neutral SL-22 Shorts 1-3 review page:", P)
