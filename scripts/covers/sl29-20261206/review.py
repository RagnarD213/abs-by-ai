#!/usr/bin/env python3
"""Shuffle SL-29 Celebrity Ozempic Shorts 1, 2 & 3 covers once with blind.py, pair IG + YT + 3:4 grid crops, build neutral review page."""
from pathlib import Path
import hashlib
import html
import json
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
O = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup/review-pack")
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
        "sha256": "c6238532f3cc7643ec7fe3690d73b00928fc4256763f61377bbff1590cfc5e4f",
        "slot": "Next open organic Short slot (after parent Reacting to Celebrity Diets, public Nov 15, 2026)",
        "ai_flag": "Off (zero AI video clips; real Howard Stern clip, real @amyschumer photo, NEJM 2025 study card)",
        "engagement": "Have you tried Ozempic or Zepbound, and how were the side effects for you?",
        "desc": """Amy Schumer lost about 30 pounds fast on Ozempic, then quit because she got so sick she couldn't lift her head off the pillow. Later she switched to Mounjaro, which is the same drug as Zepbound, and posted photos of her abs.

I've seen the same pattern with multiple friends and clients who couldn't handle Ozempic's side effects, switched to Zepbound, and got better fat loss with far fewer side effects. In a 2025 New England Journal of Medicine head-to-head trial, people on Zepbound lost about 50 pounds versus 33 on Ozempic's drug, with roughly half as many quitting over stomach side effects.

If Ozempic made you sick, don't write off weight-loss medication. Talk to your doctor about switching to Zepbound and starting on a low dose.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=celebrity-ozempic&utm_content=sl29-short1

Full video on this channel: Reacting to Celebrity Diets

Amy Schumer photo: @amyschumer via Instagram. General fitness information, not medical advice.

#Ozempic #Zepbound #AmySchumer #FatLoss #Shorts""",
    },
    "S2": {
        "anchor": "short2",
        "short_label": "Short 2",
        "title": "How To Avoid Ozempic Face On Weight-Loss Meds",
        "blind_video": "How To Avoid Ozempic Face On Weight-Loss Meds (SL-29-2)",
        "duration": "59.76 s (approved 1.023x)",
        "sha256": "5282c782dacbd622c9fe9008efd9a7236ba1ca01e6af2301ff4bd4a618073c1d",
        "slot": "Next open organic Short slot (after Short 1)",
        "ai_flag": "On (contains labeled moving AI newspaper clip at 0:51.7 to 0:54.7; YouTube containsSyntheticMedia + TikTok isAiGenerated set)",
        "engagement": "Do horror stories like Sharon Osbourne's make you hesitant to try weight-loss meds?",
        "desc": """Sharon Osbourne lost 42 pounds rapidly on Ozempic, dropped under 100 pounds, and said she looked too gaunt. When you lose weight that fast, your face loses fat faster than your skin can keep up.

That outcome is avoidable. Don't stay on high doses once you're losing weight too quickly. If you're already close to seeing your abs, a low dose of 2.5 mg or less per week of Zepbound paired with lifting weights and high protein protects your muscle and your face.

Horror stories scare people away from GLP-1s, but doing it right prevents getting gaunt.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=celebrity-ozempic&utm_content=sl29-short2

Full video on this channel: Reacting to Celebrity Diets

This video includes a labeled AI-generated animation. General fitness information, not medical advice.

#OzempicFace #SharonOsbourne #Zepbound #FatLoss #Shorts""",
    },
    "S3": {
        "anchor": "short3",
        "short_label": "Short 3",
        "title": "Why Stopping Ozempic Brings The Weight Back",
        "blind_video": "Why Stopping Ozempic Brings The Weight Back (SL-29-3)",
        "duration": "50.58 s (approved 1.000x)",
        "sha256": "52d9487a3f61d5cf21123b334e5dc3d3ac2682d6eee35baf894e32300473a3e3",
        "slot": "Next open organic Short slot (after Short 2)",
        "ai_flag": "Off (zero AI video clips; real Oprah interview clip, JAMA 2024 trial graph)",
        "engagement": "If you took a GLP-1 to get lean, would you stay on a tiny maintenance microdose?",
        "desc": """Oprah took herself off weight-loss medication for a year to prove she could keep the weight off without it, and she regained weight. Now she calls it a lifetime medication.

In the 2024 JAMA Zepbound trial, people who came off the medication regained 14% of their body weight within a year, while the people who stayed on kept losing. The good news is you don't need a heavy dose to maintain. A tiny weekly microdose like 1.5 mg lets me keep my abs effortlessly with zero side effects.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=celebrity-ozempic&utm_content=sl29-short3

Full video on this channel: Reacting to Celebrity Diets

General fitness information, not medical advice.

#Ozempic #Oprah #Zepbound #WeightLoss #Shorts""",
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
    <div class="kv"><strong>Approved Master:</strong> {html.escape(meta_s['duration'])} (SHA-256 verified across M2 &amp; Google Drive)</div>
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
<title>Celebrity Ozempic Shorts (SL-29): Blind Cover &amp; Packaging Review</title>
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
  <h1>Celebrity Ozempic Shorts (SL-29): Blind Cover &amp; Packaging Review</h1>
  <p class="status">Approved masters verified on M2 and backed up to Google Drive. Nothing is uploaded to Blotato or scheduled yet. Waiting for your cover picks below.</p>
  <p>Each Short has <strong>8 shuffled blind cover choices (X1 to X8)</strong> with paired Instagram (9:16), YouTube Shorts (9:16), and Instagram Profile Grid (3:4 crop) previews. Every Short includes five reaction-style covers with authentic celebrity frames plus topic-acting and real-photo options.</p>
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
Any title / caption / cover tweaks:</textarea>
    <button type="button" onclick="navigator.clipboard.writeText(document.getElementById('r').value)">Copy reply</button>
  </div>
</main>
</body>
</html>
"""

(P / "index.html").write_text(page_html)
(P / "manifest.json").write_text(json.dumps(neutral_manifest, indent=2) + "\n")
print("Wrote neutral blind review page to:", P / "index.html")
