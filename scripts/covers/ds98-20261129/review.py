#!/usr/bin/env python3
"""Shuffle DS-98 covers once with blind.py, pair IG + YT + 3:4 grid crops, build neutral review page."""
from pathlib import Path
import hashlib
import html
import json
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
O = ROOT / "Short-form video content/covers/review/ds98-five-machines-20261129"
B = O / "blind-set"
P = O / "page"
I = P / "img"
I.mkdir(parents=True, exist_ok=True)

rows = json.loads((O / "manifest-private.json").read_text())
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
            "The Only 5 Machines You Need At The Gym (DS-98)",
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
    meta = key["labels"][label]
    design = meta["note"]
    by_plat = {r["platform"]: r for r in rows if r["design"] == design}
    obj = {"label": label, "files": {}}
    for plat, r in by_plat.items():
        src = Path(r["path"])
        dst_png = I / f"{label}-{plat}.png"
        # Re-save stripped RGB PNG so no source metadata leaks
        im = Image.open(src).convert("RGB")
        im.save(dst_png)
        obj["files"][plat] = {
            "file": dst_png.name,
            "sha256": hashlib.sha256(dst_png.read_bytes()).hexdigest(),
            "bytes": dst_png.stat().st_size,
            "size": list(im.size),
        }
        if plat == "youtube":
            dst_jpg = I / f"{label}-youtube.jpg"
            im.save(dst_jpg, quality=93, subsampling=0)
            obj["files"]["youtube_jpg"] = {
                "file": dst_jpg.name,
                "sha256": hashlib.sha256(dst_jpg.read_bytes()).hexdigest(),
                "bytes": dst_jpg.stat().st_size,
                "size": list(im.size),
            }

    ig_im = Image.open(I / f"{label}-instagram.png")
    grid = ig_im.crop((0, 240, 1080, 1680))
    grid.save(I / f"{label}-grid.jpg", quality=94)

    sm = grid.copy()
    sm.thumbnail((250, 334), Image.Resampling.LANCZOS)
    gx = (idx % 4) * 270 + 10
    gy = (idx // 4) * 470 + 44
    sheet.paste(sm, (gx, gy))
    sd.text((gx + 6, gy - 26), label, fill="#ffffff")
    items.append(obj)

sheet.save(I / "all-options.jpg", quality=94)

# Proposed organic Short packaging (shown for Dan's review before install)
PKG_TITLE = "The Only 5 Machines You Need At The Gym"
PKG_DESC = """Here are the only five machines you need at the gym if you want to lose your belly fat, build muscle, and get six pack abs. These five machines train your whole body with very low risk of injury:

1. Leg Press (legs)
2. Lat Pull-Down (wide back)
3. Chest Fly Machine (chest)
4. Cable Machine (cable crunches for abs, plus cable curls and tricep push-downs for arms)
5. Bike or StairMaster (15 minutes of cardio)

For each strength machine, do one easy warm-up set of 10 to 15 reps, then two strict working sets of 8 to 12 reps with as much weight as you can hit. Count down to three slowly on the way down, then explode up.

Subscribe to the channel and go to SixPackAbs.com for all my newest videos.

https://sixpackabs.com/?utm_source=youtube&utm_medium=short&utm_campaign=only-5-gym-machines&utm_content=ds98-only-5-gym-machines

#GymMachines #WorkoutTips #SixPackAbs #BuildMuscle #Shorts"""
PKG_PROMPT = "Which of these 5 gym machines is your favorite, or which one would you swap out?"
PKG_SLOT = "Monday, January 25, 2027 at 6:00 PM Central (Phase 3 open Short slot; YouTube, Facebook, Instagram @danrosefit, TikTok)"

nav = "".join(f'<a href="#{r["label"]}">{r["label"]}</a>' for r in items)
sections = []
for r in items:
    l = r["label"]
    sections.append(
        f'<section id="{l}">'
        f'<h2>{l}</h2>'
        f'<div class="pair">'
        f'<figure><figcaption>Instagram (9:16)</figcaption><a href="img/{l}-instagram.png"><img src="img/{l}-instagram.png" alt="{l} Instagram" loading="lazy"></a></figure>'
        f'<figure><figcaption>YouTube Shorts (9:16)</figcaption><a href="img/{l}-youtube.png"><img src="img/{l}-youtube.png" alt="{l} YouTube Shorts" loading="lazy"></a></figure>'
        f'<figure class="crop"><figcaption>Instagram Profile Grid (3:4 crop)</figcaption><a href="img/{l}-grid.jpg"><img src="img/{l}-grid.jpg" alt="{l} Instagram profile grid" loading="lazy"></a></figure>'
        f"</div>"
        f"</section>"
    )

page_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Only 5 Machines You Need At The Gym - Cover &amp; Packaging Review</title>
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
<h1>The Only 5 Machines You Need At The Gym</h1>
<p>Eight blind cover choices (X1 to X8). Each option includes its Instagram layout, YouTube Shorts layout, and Instagram 3:4 profile grid crop. Tap any image to view it full size.</p>
<p><strong>Reply in chat with your chosen cover label (X1 to X8)</strong> and any edits to the title or description below. You can also pick different covers for Instagram and YouTube.</p>
<p class="status">Approved X2 film is preserved byte-for-byte and backed up to Extreme and Google Drive. Nothing has been uploaded or scheduled yet.</p>

<div class="pkg">
  <h3>Proposed Organic Short Packaging</h3>
  <div class="kv"><strong>Title:</strong> {html.escape(PKG_TITLE)}</div>
  <div class="kv"><strong>Engagement Question / Pinned Comment:</strong> {html.escape(PKG_PROMPT)}</div>
  <div class="kv"><strong>Proposed Release Slot:</strong> {html.escape(PKG_SLOT)}</div>
  <div class="kv"><strong>AI-Generated Video Flag:</strong> Off (100% real camera footage in the approved X2 film)</div>
  <div class="kv"><strong>Description / Caption (YouTube link shown; Facebook, Instagram, and TikTok use matching UTM links):</strong></div>
  <pre>{html.escape(PKG_DESC)}</pre>
</div>

<nav>{nav}</nav>

<details class="overview" open>
  <summary>All Eight Cover Choices At A Glance (3:4 Grid Crops)</summary>
  <a href="img/all-options.jpg"><img src="img/all-options.jpg" alt="All eight cover choices overview"></a>
</details>

{''.join(sections)}
</main>
</body>
</html>
"""

(P / "index.html").write_text(page_html)
(O / "manifest-neutral.json").write_text(json.dumps(items, indent=2) + "\n")
print("Built neutral DS-98 review page:", P)
