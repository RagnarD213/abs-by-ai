#!/usr/bin/env python3
"""Shuffle RA-29 9:16 paid-ad thumbnails once with blind.py and build phone-first neutral review page."""
from pathlib import Path
import hashlib
import html
import json
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
O = ROOT / "social media graphics/youtube/thumbnails/Great Again T S02 - Put The Potato Back On Your Plate"
B = O / "blind-set"
P = O / "page"
I = P / "img"
I.mkdir(parents=True, exist_ok=True)

rows = json.loads((O / "manifest-private.json").read_text())
tool = ROOT / ".claude/skills/_shared/blind-image/blind.py"

if not (B / ".blind-key.json").exists():
    for r in rows:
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
            "thumbnail",
            "--video",
            "Great Again T S02: Put The Potato Back On Your Plate (RA-29)",
            "--shot",
            "Initial 9:16 ad thumbnail choices",
        ],
        check=True,
    )

key = json.loads((B / ".blind-key.json").read_text())
labels_sorted = sorted(key["labels"].keys(), key=lambda x: int(x[1:]))

items = []
# 4x2 overview contact sheet (clean neutral X1..X8 labels, zero model info)
tw, th = 270, 480
sheet = Image.new("RGB", (4 * tw + 50, 2 * (th + 46) + 20), "#0f1724")
sd = ImageDraw.Draw(sheet)
try:
    lf = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 28)
except Exception:
    lf = None

for idx, label in enumerate(labels_sorted):
    meta = key["labels"][label]
    design = meta["note"]
    r = next(x for x in rows if x["design"] == design)
    src = Path(r["path"])
    dst_png = I / f"{label}.png"
    dst_jpg = I / f"{label}.jpg"
    im = Image.open(src).convert("RGB")
    im.save(dst_png)
    im.save(dst_jpg, quality=93, subsampling=0)
    items.append({
        "label": label,
        "png": dst_png.name,
        "jpg": dst_jpg.name,
        "sha256_png": hashlib.sha256(dst_png.read_bytes()).hexdigest(),
        "sha256_jpg": hashlib.sha256(dst_jpg.read_bytes()).hexdigest(),
        "bytes_jpg": dst_jpg.stat().st_size,
        "size": list(im.size),
    })

    thumb = im.resize((tw, th), Image.Resampling.LANCZOS)
    gx = 10 + (idx % 4) * (tw + 10)
    gy = 10 + (idx // 4) * (th + 46) + 34
    sheet.paste(thumb, (gx, gy))
    sd.text((gx + 8, gy - 32), label, fill="#ffffff", font=lf)

sheet.save(I / "all-options.jpg", quality=93)

SUGGESTED_TITLE = "Put The Potato Back On Your Plate | Great Again T"
SUGGESTED_TAGS = "great again t,food swaps,baked potato,protein bar,men over 40,nutrition tips,daniel rose"
SUGGESTED_DESC = """One of these is working against your goals, and it's not the baked potato.

Watch the free Great Again T video with more simple food swaps for men over 40:
https://40plus.sixpackabs.com/gat?utm_source=youtube&utm_medium=video_ad_description&utm_campaign=gat-s02-potato-plate

If you cut carbs and loaded up on protein bars to lose your gut, you might be doing the exact opposite of what helps. In a 1987 crossover study (Anderson et al.), the same men ate a high-protein, low-carb diet for 10 days and a high-carb diet for 10 days, and saw 26% higher levels on the high-carb phase. Here's why you can put the baked potato back on your plate next to a steak, plus where to see more food swaps like this in the free video.

Chapters
0:00 Protein bar vs baked potato
0:15 What the 10-day diet study found
0:35 Put the potato back on your plate

Disclosure: This video features real camera footage of Daniel Rose with labeled AI-generated food illustrations and a studio background image. This video is for general informational purposes and is not medical advice."""

nav = "".join(f'<a href="#{r["label"]}">{r["label"]}</a>' for r in items)
cards = []
for r in items:
    l = r["label"]
    cards.append(
        f'<article class="card" id="{l}">'
        f'<div class="card-head"><h2>{l}</h2>'
        f'<button type="button" class="pick-btn" data-label="{l}">Select {l}</button></div>'
        f'<a class="img-wrap" href="img/{l}.jpg" target="_blank" rel="noopener">'
        f'<img src="img/{l}.jpg" alt="Thumbnail option {l}" loading="lazy"></a>'
        f'</article>'
    )

page_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Great Again T S02 (RA-29) · 9:16 Ad Thumbnail Review</title>
<style>
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:64px}}
body{{margin:0;background:#0c131f;color:#f3f6fb;font:15px/1.48 -apple-system,BlinkMacSystemFont,Arial,sans-serif}}
main{{max-width:1180px;margin:auto;padding:12px 14px 48px}}
h1{{font-size:21px;line-height:1.2;margin:6px 0 8px}}
h2{{margin:0;font-size:19px}}
h3{{margin:0 0 8px;font-size:16px;color:#9cd6ff}}
p{{color:#c7d4e4;margin:6px 0}}
.badge{{display:inline-block;background:#163026;border:1px solid #2e6b4f;color:#9deec6;padding:3px 10px;border-radius:999px;font-size:13px;font-weight:600;margin-bottom:6px}}
nav{{position:sticky;top:0;display:flex;flex-wrap:wrap;gap:6px;padding:9px 0;background:#0c131f;z-index:10;border-bottom:1px solid #223246}}
nav a{{color:#e7f0ff;border:1px solid #415975;border-radius:7px;padding:5px 12px;text-decoration:none;font-weight:700;font-size:14px}}
nav a:hover{{background:#1c2d42}}
.overview{{margin:14px 0;background:#131e2e;border:1px solid #293c55;border-radius:12px;padding:12px}}
.overview img{{width:100%;height:auto;border-radius:8px;display:block}}
.grid{{display:grid;grid-template-columns:1fr;gap:16px;margin-top:14px}}
@media(min-width:700px){{.grid{{grid-template-columns:repeat(2,1fr)}}}}
@media(min-width:1040px){{.grid{{grid-template-columns:repeat(4,1fr)}}}}
.card{{background:#131e2e;border:2px solid #283a52;border-radius:14px;padding:10px;transition:border-color .15s,box-shadow .15s}}
.card.selected{{border-color:#ffdc00;box-shadow:0 0 0 2px rgba(255,220,0,.28)}}
.card-head{{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px}}
.pick-btn{{background:#1e324a;color:#eef5ff;border:1px solid #496a91;border-radius:8px;padding:6px 12px;font-weight:700;font-size:14px;cursor:pointer}}
.card.selected .pick-btn{{background:#ffdc00;color:#111418;border-color:#ffdc00}}
.img-wrap{{display:block;border-radius:9px;overflow:hidden;background:#080d14}}
.img-wrap img{{width:100%;height:auto;display:block}}
.decision{{margin-top:20px;background:#142235;border:1px solid #355072;border-radius:12px;padding:14px}}
.decision textarea{{width:100%;min-height:84px;background:#0a111c;color:#f3f6fb;border:1px solid #334b68;border-radius:8px;padding:10px;font:14px/1.45 -apple-system,BlinkMacSystemFont,Arial,sans-serif;margin:8px 0}}
.copy-btn{{background:#ffdc00;color:#111418;border:0;border-radius:8px;padding:9px 16px;font-weight:800;font-size:14px;cursor:pointer}}
.pkg{{background:#131e2e;border:1px solid #293c55;border-radius:12px;padding:14px;margin-top:18px}}
.pkg pre{{white-space:pre-wrap;font:13.5px/1.48 -apple-system,BlinkMacSystemFont,Arial,sans-serif;background:#0a111c;padding:11px;border-radius:8px;border:1px solid #23354b;color:#e4edf8;margin:8px 0}}
.kv{{font-size:14px;margin:5px 0;color:#dce6f3}}
.kv strong{{color:#fff}}
</style>
</head>
<body>
<main>
  <span class="badge">Paid Ad Setup · Blind 8-Option Review · Unlisted YouTube Only</span>
  <h1>Put The Potato Back On Your Plate (Great Again T S02 · RA-29)</h1>
  <p>Pick your favorite 9:16 thumbnail (<strong>X1–X8</strong>). Nothing has been uploaded to YouTube or added to Google Ads yet. All options are shown at phone size first (tap any image for full 1080×1920 resolution).</p>
  <nav>{nav}<a href="#overview">All 8</a><a href="#decide">What I decided</a><a href="#packaging">Planned Upload Details</a></nav>

  <section class="grid" aria-label="Thumbnail choices">
    {"".join(cards)}
  </section>

  <section class="overview" id="overview">
    <h3>Side-by-Side Overview (X1–X8)</h3>
    <a href="img/all-options.jpg" target="_blank" rel="noopener"><img src="img/all-options.jpg" alt="All 8 thumbnail options side by side"></a>
  </section>

  <section class="decision" id="decide">
    <h3>What I decided</h3>
    <p>Click <strong>Select</strong> on your pick above (or add revision notes), then paste into chat:</p>
    <textarea id="out" readonly>RA-29 (Great Again T S02) thumbnail pick: (none selected yet)</textarea>
    <button type="button" class="copy-btn" id="copyBtn">Copy decision</button>
    <span id="copied" style="margin-left:10px;color:#9deec6;font-weight:600"></span>
  </section>

  <section class="pkg" id="packaging">
    <h3>Planned Unlisted YouTube Packaging (installed only after your pick)</h3>
    <div class="kv"><strong>Channel:</strong> Daniel Rose (<code>UC236gjadarHAhEhOMYNGJ9g</code>)</div>
    <div class="kv"><strong>Visibility:</strong> Unlisted (paid ad only — never public, never posted organically)</div>
    <div class="kv"><strong>Suggested Title:</strong> {html.escape(SUGGESTED_TITLE)}</div>
    <div class="kv"><strong>Tags:</strong> {html.escape(SUGGESTED_TAGS)}</div>
    <div class="kv"><strong>Planned Description:</strong></div>
    <pre>{html.escape(SUGGESTED_DESC)}</pre>
  </section>
</main>
<script>
const selected = new Set();
const out = document.getElementById('out');
function render(){{
  const arr = Array.from(selected).sort((a,b)=>Number(a.slice(1))-Number(b.slice(1)));
  out.value = arr.length
    ? `RA-29 (Great Again T S02) thumbnail pick: ${{arr.join(', ')}}. Install this thumbnail and finish the Unlisted YouTube + Great Again T paid-ad setup.`
    : 'RA-29 (Great Again T S02) thumbnail pick: (none selected yet)';
}}
document.querySelectorAll('.pick-btn').forEach(btn=>{{
  btn.addEventListener('click', ()=>{{
    const lbl = btn.dataset.label;
    const card = btn.closest('.card');
    if(selected.has(lbl)){{ selected.delete(lbl); card.classList.remove('selected'); btn.textContent = 'Select ' + lbl; }}
    else{{
      selected.clear();
      document.querySelectorAll('.card.selected').forEach(c=>{{ c.classList.remove('selected'); c.querySelector('.pick-btn').textContent = 'Select ' + c.id; }});
      selected.add(lbl); card.classList.add('selected'); btn.textContent = 'Selected ✓';
    }}
    render();
  }});
}});
document.getElementById('copyBtn').addEventListener('click', async ()=>{{
  try{{ await navigator.clipboard.writeText(out.value); document.getElementById('copied').textContent='Copied!'; }}
  catch(_){{ out.select(); document.execCommand('copy'); document.getElementById('copied').textContent='Copied!'; }}
  setTimeout(()=>document.getElementById('copied').textContent='', 2000);
}});
</script>
</body>
</html>
"""

(P / "index.html").write_text(page_html)
(O / "neutral-manifest.json").write_text(json.dumps({"video": "RA-29", "items": items}, indent=2))
print(f"Built neutral review page at {P / 'index.html'} with {len(items)} options: {', '.join(labels_sorted)}")
