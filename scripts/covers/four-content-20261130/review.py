#!/usr/bin/env python3
"""Shuffle DS-50, DS-106, and DS-51 covers once with blind.py, pair IG + YT + 3:4 grid crops, build neutral review page."""
from pathlib import Path
import hashlib
import html
import json
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
O = Path("/Users/danrrose/Projects/_edit_work/four-content-setup/review-pack")
P = O / "page"
I = P / "img"
I.mkdir(parents=True, exist_ok=True)

all_rows = json.loads((O / "manifest-private.json").read_text())
tool = ROOT / ".claude/skills/_shared/blind-image/blind.py"

SHORTS_META = {
    "DS50": {
        "anchor": "ds50",
        "short_label": "DS-50",
        "title": "Why I Sleep At 63 Degrees",
        "blind_video": "Why I Sleep At 63 Degrees (DS-50)",
        "status_badge": "Technically cleared (ready after cover pick)",
        "status_class": "ok",
        "status_note": (
            "Same-shoot audit against approved sister Short DS-49 (Coconut Water) confirms all 5 delivery-gate rows "
            "are known house-rule/checker mismatches (Fuller Bass tone lift, Nov 15 original portrait framing, low caption band, "
            "and one repeated-word ASR match on 'as'), with 25/25 independent watch images clear and 0 defects. "
            "Master + full SRT are already hash-verified across Expansion, Extreme, and Google Drive. "
            "Optional quick check: R2 thermostat inset at 0:00-0:08 on http://127.0.0.1:9815/."
        ),
        "slot": "Thursday, February 11, 2027 at 9:00 AM Central (or shared waitlist if Blotato is full)",
        "ai_flag": "On (includes two labeled AI clips: thermostat 63 and waking up sweating)",
        "engagement": "What temperature do you set your thermostat to at night?",
        "desc": """Crank your AC down to 63 degrees every night. Don't care about what the AC haters say. Making your bedroom super cold is proven to make you sleep better.

Studies show that when your bedroom is hot, you wake up more, and you get less deep sleep and less REM sleep. A cold bedroom can also help you burn fat. In one study, men who slept in a 66 degree room grew 42% more brown fat, the good fat that burns calories to keep you warm.

I'm a hot sleeper and used to wake up sweating all the time. Now I sleep at 63 degrees and take 3 grams of glycine about an hour before bed, which took my Oura sleep score from around 70-75 to 75-80. Set your thermostat as low as you can stand it tonight.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=sleep-63-degrees&utm_content=ds50

This video includes labeled AI-generated clips.

This is general fitness information, not medical advice.

#SleepTips #FatLoss #BetterSleep #FitnessTips #Shorts""",
    },
    "DS106": {
        "anchor": "ds106",
        "short_label": "DS-106",
        "title": "The Best Protein Snack Costs $2 And Comes In A Can",
        "blind_video": "The Best Protein Snack Costs $2 And Comes In A Can (DS-106)",
        "status_badge": "Audio hold (1 decision needed before publish)",
        "status_class": "hold",
        "status_note": (
            "Picture is bit-for-bit identical to your approved R1 cut. R2 fixed EQ clipping and tone (12/13 audio rows PASS), "
            "but early room decay measures 83 ms against the 80 ms limit because the raw mic take sits at 85.3 ms "
            "(approved dereverb creates artifacts). Listen to 0:24-0:28 and 0:49-0:53 at http://127.0.0.1:9814/ and tell me: "
            "(A) Ship R2 audio as-is (I will finish the watch-image check and publish with your cover pick), or "
            "(B) Hold for Claude audio repair."
        ),
        "slot": "Saturday, February 13, 2027 at 9:00 AM Central (after hold clears; shared waitlist if full)",
        "ai_flag": "On (includes labeled AI clip A0188 on the binge-eating line)",
        "engagement": "Have you tried sardines as a high-protein snack, or do you stick to protein bars?",
        "desc": """Here's why sardines beat protein bars and why I eat them every day.

One can of sardines has about 16 to 23 grams of protein depending on the brand. A Quest bar has 21 grams, but a protein bar is a candy bar with protein powder in it. Sardines are fish and nothing else, plus you get Omega-3s from them, the same thing people pay for in fish oil capsules.

They're also hard to overeat, and you don't need a fridge. Keep cans in your desk, your car, or your gym bag. After a workout when I don't have chicken ready, I grab a can and a plastic fork for an easy 20 grams of protein. Stop paying extra for protein in a wrapper and grab a can of sardines instead.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=protein-snack-can&utm_content=ds106

This video includes a labeled AI-generated clip.

#HighProtein #Sardines #ProteinSnack #FatLoss #Shorts""",
    },
    "DS51": {
        "anchor": "ds51",
        "short_label": "DS-51",
        "title": "3 Ways To Lose Fat Without Losing Muscle",
        "blind_video": "3 Ways To Lose Fat Without Losing Muscle (DS-51)",
        "status_badge": "Audio hold (1 decision needed before publish)",
        "status_class": "hold",
        "status_note": (
            "All four R2 picture fixes are rendered and cleared by the independent watch judge (49/49 images, 0 defects; 59.86 s under 1 minute). "
            "Audio gate fails tone (known +3 dB Fuller Bass lift mismatch, same as Coconut Water) and artifacts flux by 1% (0.096 vs raw 0.095). "
            "Listen at http://127.0.0.1:9817/ (film + Audio A/B) and pick: "
            "(A) Keep V1 Fuller Bass as-is and ship with your cover pick, "
            "(B) Hold for Claude audio rebuild with V2 (+1.5 dB bass), or "
            "(C) Hold for Claude audio rebuild with V3 (no bass lift)."
        ),
        "slot": "Monday, February 15, 2027 at 9:00 AM Central (after hold clears; shared waitlist if full)",
        "ai_flag": "On (includes labeled AI clips on the snack and sleep lines)",
        "engagement": "Which of these three is the hardest one for you when cutting: protein, lifting daily, or sleep?",
        "desc": """Most guys who diet lose a quarter of the weight as muscle. Here are three ways to make sure yours comes off as fat.

1. Eat more protein: at least 0.8 grams per pound of lean body mass, with a big serving of meat, fish, or eggs at every meal and high-protein snacks like sardines and hard-boiled eggs. In one study, guys on a high-protein diet who lifted weights gained 2.6 pounds of muscle while losing 10.6 pounds of fat in four weeks.
2. Lift weights every day while dieting. Even 15 minutes a day tells your body to hold onto muscle.
3. Prioritize sleep. Dieters who slept 5.5 hours lost 55% less fat than when they slept 8.5 hours, and more of what they lost was muscle.

Do all three and the weight you lose comes off as fat.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=lose-fat-not-muscle&utm_content=ds51

This video includes labeled AI-generated clips.

#FatLoss #KeepMuscle #HighProtein #SixPackAbs #Shorts""",
    },
}

neutral_manifest = {}
blocks_html = []

for sk in ("DS50", "DS106", "DS51"):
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
  <h2>{meta_s['short_label']}: {html.escape(meta_s['title'])} <span class="badge {meta_s['status_class']}">{html.escape(meta_s['status_badge'])}</span></h2>
  <div class="holdbox {meta_s['status_class']}">{html.escape(meta_s['status_note'])}</div>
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
<title>Three Content Shorts (DS-50, DS-106, DS-51) - Blind Cover &amp; Packaging Review</title>
<style>
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:76px}}
body{{margin:0;background:#0d1521;color:#f3f6fb;font:16px/1.5 -apple-system,BlinkMacSystemFont,Arial,sans-serif}}
main{{max-width:1220px;margin:auto;padding:14px}}
h1{{font-size:24px;line-height:1.18;margin:8px 0 10px}}
h2{{margin:28px 0 10px;font-size:21px;color:#ffd836;border-bottom:2px solid #2b4260;padding-bottom:6px;display:flex;flex-wrap:wrap;align-items:center;gap:10px}}
h3{{margin:0 0 12px;font-size:20px}}
h4{{margin:0 0 8px;font-size:17px;color:#9cd6ff}}
p{{color:#c8d5e4;max-width:920px;margin:8px 0}}
.badge{{font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;letter-spacing:.02em}}
.badge.ok{{background:#144d33;color:#9ce8c2;border:1px solid #2a8a5e}}
.badge.hold{{background:#523210;color:#ffd98a;border:1px solid #a86a1f}}
.holdbox{{border-radius:10px;padding:12px 14px;margin:10px 0 14px;font-size:14px;line-height:1.5}}
.holdbox.ok{{background:#112921;border:1px solid #286a4c;color:#d6f5e4}}
.holdbox.hold{{background:#2b1e10;border:1px solid #8c5a1f;color:#ffe6b3}}
.sl36box{{background:#15253a;border:1px solid #355275;border-radius:10px;padding:12px 14px;margin:12px 0;font-size:14px;color:#dbe9fa}}
.pkg{{background:#142031;border:1px solid #304560;border-radius:12px;padding:14px;margin:14px 0}}
.pkg pre{{white-space:pre-wrap;font:14px/1.48 -apple-system,BlinkMacSystemFont,Arial,sans-serif;background:#0c1420;padding:12px;border-radius:8px;border:1px solid #25364c;color:#e6eef8;margin:8px 0}}
.kv{{font-size:14px;margin:6px 0;color:#dce6f3}}
.kv strong{{color:#ffffff}}
nav.top{{position:sticky;top:0;display:flex;flex-wrap:wrap;gap:8px;padding:10px 0;background:#0d1521;z-index:10;border-bottom:1px solid #223246}}
nav.top a{{color:#111418;background:#ffd836;border-radius:8px;padding:7px 14px;text-decoration:none;font-weight:700;font-size:14px}}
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
  h1{{font-size:32px}}
  .pair{{grid-template-columns:1fr 1fr .72fr;gap:18px}}
  .crop{{grid-column:auto;max-width:none}}
}}
</style>
</head>
<body>
<main>
<h1>Three Content Shorts: Blind Cover &amp; Packaging Review</h1>
<p>Eight blind cover choices (X1 to X8) for each of the three remaining Shorts. Every option includes its Instagram layout, YouTube Shorts layout, and Instagram 3:4 profile grid crop. Tap any image to view it full size.</p>
<div class="sl36box">
  <strong>Man Boobs Shorts (SL-36) Status:</strong> Shorts 1 &amp; 2 are already scheduled across all four platforms (Tue Feb 2 &amp; Thu Feb 4, 2027, 9 AM CT).
  Short 3 (<em>Why Diet Won't Fix True Gynecomastia</em>) already has its 8 blind covers live at <a href="http://127.0.0.1:9983/" target="_blank">http://127.0.0.1:9983/</a> (preserved unchanged).
</div>
<p><strong>Reply in chat with your cover picks (X1 to X8) for DS-50, DS-106, DS-51, and SL-36 Short 3</strong>, plus your audio call on DS-106 and DS-51. Nothing for these four Shorts has been uploaded or scheduled yet.</p>

<nav class="top">
  <a href="#ds50">DS-50: Sleep At 63 Degrees</a>
  <a href="#ds106">DS-106: $2 Protein Snack</a>
  <a href="#ds51">DS-51: Lose Fat, Not Muscle</a>
  <a href="http://127.0.0.1:9983/" target="_blank">SL-36 Short 3 Covers (9983)</a>
</nav>

{''.join(blocks_html)}
</main>
</body>
</html>
"""

(P / "index.html").write_text(page_html)
(O / "manifest-neutral.json").write_text(json.dumps(neutral_manifest, indent=2) + "\n")
print("Built neutral 3-Short review page:", P)
