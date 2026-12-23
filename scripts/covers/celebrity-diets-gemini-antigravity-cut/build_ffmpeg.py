#!/usr/bin/env python3
"""Celebrity Diets Gemini Antigravity Cut — 5 Codex/Claude-style paired covers (IG 1080x1920 + YT Shorts 1080x1920).
Fixed after visual QA:
- Uses Unicode curly apostrophe (’) so every contraction (Don’t / Won’t) renders crisply in ffmpeg drawtext.
- Option 2 uses the TikTok blended-oats shaker bottle reaction frame (candidate-0.png) instead of zoomed lime.
- Option 4 frames Dan higher so his ripped abs stay fully clear above the bottom title block (matching SL-13 Eat Less X4).
- Option 5 centers Dan cleanly in the right column with all 4 lines (Blended / Oats / Don’t / Work) intact.
Editing test only — no scheduling or publishing.
"""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path("/Users/danrrose/Projects/Claude/Projects/Abs By AI")
FFMPEG = str(ROOT / "Media/video_edit/bin/ffmpeg.real")
OUT_ROOT = Path("/Volumes/Extreme/Short-form video content/covers/review/Celebrity Diets Gemini Antigravity Cut")
CUT = ROOT / "photos/finalized social media photos/_cutouts"
PH = ROOT / "photos/finalized social media photos"
DS38 = Path("/Volumes/Extreme/_edit_work/DS-38/r3/analysis/independent-off")

DIN = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
IMPACT = "/System/Library/Fonts/Supplemental/Impact.ttf"
GEORGIA = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
APOS = "\u2019"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run_ff(args):
    r = subprocess.run([FFMPEG, "-y", "-loglevel", "error"] + args, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{r.stderr}")


def build_option(opt: str, platform: str, out_png: Path, out_jpg: Path):
    ig = platform == "instagram"

    if opt == "1":
        # Style 1 (SL-13 Protein X3): Solid #FFD51A yellow band + DIN Condensed Bold black/red + real pool photo below
        top = 248 if ig else 96
        band_h = 370
        panel_y = top + band_h
        panel_h = 1920 - panel_y
        src = str(PH / "photo-247_FINAL_PRIMARY.jpg")
        fc = (
            f"color=c=#92B2D6:s=1080x1920:d=1[bg];"
            f"[0:v]crop=iw:ih*0.84:0:0,scale=1080:{panel_h}:force_original_aspect_ratio=increase,"
            f"crop=1080:{panel_h}:(iw-1080)/2:0[ph];"
            f"[bg][ph]overlay=0:{panel_y},"
            f"drawbox=x=0:y={top}:w=1080:h={band_h}:color=#FFD51A:t=fill,"
            f"drawtext=fontfile='{DIN}':text='Blended Oats':fontcolor=#0E1218:fontsize=182:x=52:y={top+24},"
            f"drawtext=fontfile='{DIN}':text='Don{APOS}t Work':fontcolor=#CD1818:fontsize=182:x=52:y={top+192}"
        )
        run_ff(["-i", src, "-filter_complex", fc, "-frames:v", "1", str(out_png)])

    elif opt == "2":
        # Style 2 (DS-109 Approved B): Navy header + Impact white/cyan + cyan-bordered DS-38 TikTok oats shaker panel + real Dan cutout foreground
        top = 250 if ig else 96
        panel_top = top + 408
        panel_bot = 1650 if ig else 1790
        panel_h = panel_bot - panel_top
        panel_w = 820
        px = 236
        # candidate-0.png top 1260px shows the TikTok creator + blended oats shaker bottle cleanly above the lower-left reaction insert
        tiktok_src = str(DS38 / "candidate-0.png")
        dan = str(CUT / "studio-white-49_CUTOUT.png")
        dan_h = 840 if ig else 940
        dan_y = panel_bot - dan_h + 24
        fc = (
            f"color=c=#0D2A42:s=1080x1920:d=1[bg];"
            f"[0:v]crop=1080:1240:0:0,scale={panel_w}:{panel_h}:force_original_aspect_ratio=increase,"
            f"crop={panel_w}:{panel_h}:(iw-{panel_w})/2:0[panel];"
            f"[1:v]crop=iw:ih*0.76:0:0,scale=-1:{dan_h}[dan];"
            f"[bg]drawbox=x={px-6}:y={panel_top-6}:w={panel_w+12}:h={panel_h+12}:color=#66DDFF:t=fill[bg1];"
            f"[bg1][panel]overlay={px}:{panel_top}[bg2];"
            f"[bg2][dan]overlay=8:{dan_y},"
            f"drawtext=fontfile='{IMPACT}':text='TikTok Trend\\:':fontcolor=white:fontsize=104:x=(w-text_w)/2:y={top},"
            f"drawtext=fontfile='{IMPACT}':text='Blended Oats':fontcolor=white:fontsize=136:x=(w-text_w)/2:y={top+114},"
            f"drawtext=fontfile='{IMPACT}':text='Don{APOS}t Work.':fontcolor=#66DDFF:fontsize=148:x=(w-text_w)/2:y={top+254}"
        )
        run_ff(["-i", tiktok_src, "-i", dan, "-filter_complex", fc, "-frames:v", "1", str(out_png)])

    elif opt == "3":
        # Style 3 (DS-33 Ronaldo Approved): Dark charcoal studio + Georgia Bold white line 1 + white on crimson red bar line 2 + real Dan cutout
        top = 264 if ig else 104
        bar_y = top + 148
        bar_h = 148
        dan = str(CUT / "studio-blue-192_CUTOUT.png")
        dan_h = 1220 if ig else 1380
        dan_y = bar_y + bar_h + 32
        fc = (
            f"color=c=#0E1014:s=1080x1920:d=1[bg];"
            f"[0:v]crop=iw:ih*0.80:0:0,scale=-1:{dan_h}[dan];"
            f"[bg]drawbox=x=0:y=780:w=22:h=920:color=#8E1418@0.55:t=fill,"
            f"drawbox=x=1058:y=780:w=22:h=920:color=#8E1418@0.55:t=fill[bg1];"
            f"[bg1][dan]overlay=(W-w)/2:{dan_y},"
            f"drawbox=x=64:y={bar_y}:w=952:h={bar_h}:color=#B92622:t=fill,"
            f"drawtext=fontfile='{GEORGIA}':text='Blended Oats':fontcolor=white:fontsize=116:x=(w-text_w)/2:y={top},"
            f"drawtext=fontfile='{GEORGIA}':text='Do They Work?':fontcolor=white:fontsize=112:x=(w-text_w)/2:y={bar_y+18}"
        )
        run_ff(["-i", dan, "-filter_complex", fc, "-frames:v", "1", str(out_png)])

    elif opt == "4":
        # Style 4 (SL-13 Eat Less X4 / Oct 27 Bottom-Title Rule): Full-bleed real Dan (photo-247 framed high so full 6-pack abs sit cleanly above y=1210)
        src = str(PH / "photo-247_FINAL_PRIMARY.jpg")
        y_base = 1215 if ig else 1230
        fc = (
            f"color=c=#06090E:s=1080x1920:d=1[bg];"
            f"[0:v]crop=iw:ih*0.84:0:0,scale=1080:1360:force_original_aspect_ratio=increase,"
            f"crop=1080:1360:(iw-1080)/2:0[ph];"
            f"[bg][ph]overlay=0:0,"
            f"drawbox=x=0:y={y_base-26}:w=1080:h={1920-(y_base-26)}:color=#06090E@0.86:t=fill,"
            f"drawtext=fontfile='{IMPACT}':text='Blended Oats':fontcolor=white:borderw=6:bordercolor=#06090E:fontsize=136:x=(w-text_w)/2:y={y_base},"
            f"drawtext=fontfile='{IMPACT}':text='Won{APOS}t Make':fontcolor=white:borderw=6:bordercolor=#06090E:fontsize=136:x=(w-text_w)/2:y={y_base+134},"
            f"drawtext=fontfile='{IMPACT}':text='You Lean':fontcolor=#4CD9FF:borderw=6:bordercolor=#06090E:fontsize=136:x=(w-text_w)/2:y={y_base+268}"
        )
        run_ff(["-i", src, "-filter_complex", fc, "-frames:v", "1", str(out_png)])

    else:
        # Style 5 (SL-13 Steps X3): Dark navy left sidebar + yellow rule + stacked DIN Condensed white/yellow + tall real Dan on right
        split_x = 400
        right_w = 1080 - split_x
        top = 410 if ig else 260
        src = str(PH / "photo-241_FINAL_PRIMARY.jpg")
        fc = (
            f"color=c=#0E151E:s=1080x1920:d=1[bg];"
            f"[0:v]scale={right_w}:1920:force_original_aspect_ratio=increase,"
            f"crop={right_w}:1920:(iw-{right_w})*0.62:(ih-1920)/4[ph];"
            f"[bg][ph]overlay={split_x}:0,"
            f"drawbox=x=0:y=0:w={split_x}:h=1920:color=#0E151E:t=fill,"
            f"drawbox=x=44:y={top}:w=200:h=10:color=#FFD51A:t=fill,"
            f"drawtext=fontfile='{DIN}':text='Blended':fontcolor=white:fontsize=152:x=44:y={top+36},"
            f"drawtext=fontfile='{DIN}':text='Oats':fontcolor=white:fontsize=152:x=44:y={top+188},"
            f"drawtext=fontfile='{DIN}':text='Don{APOS}t':fontcolor=white:fontsize=152:x=44:y={top+340},"
            f"drawtext=fontfile='{DIN}':text='Work':fontcolor=#FFD51A:fontsize=152:x=44:y={top+492}"
        )
        run_ff(["-i", src, "-filter_complex", fc, "-frames:v", "1", str(out_png)])

    run_ff(["-i", str(out_png), "-q:v", "3", str(out_jpg)])
    assert out_jpg.stat().st_size < 2_000_000, f"JPEG too large: {out_jpg}"


def main():
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    pub = OUT_ROOT / "public"
    pub.mkdir(parents=True, exist_ok=True)
    labels = {
        "1": "Option 1: Yellow Band Top (SL-13 Protein X3 Style)",
        "2": "Option 2: Reaction Frame + Real Dan Foreground (DS-109 B Style)",
        "3": "Option 3: Dark Studio Serif + Red Bar (DS-33 Ronaldo Style)",
        "4": "Option 4: Bottom-Title Stack (SL-13 Eat Less X4 / Oct 27 Rule)",
        "5": "Option 5: Left Sidebar Editorial Split (SL-13 Steps X3 Style)",
    }
    records = []
    ig_jpgs = []
    yt_jpgs = []

    for opt in "12345":
        for platform in ["instagram", "youtube"]:
            out_dir = OUT_ROOT / "layouts" / opt / platform
            out_dir.mkdir(parents=True, exist_ok=True)
            out_png = out_dir / "cover.png"
            out_jpg = out_dir / "cover.jpg"
            build_option(opt, platform, out_png, out_jpg)
            pub_jpg = pub / f"option_{opt}_{platform}.jpg"
            pub_jpg.write_bytes(out_jpg.read_bytes())
            if platform == "instagram":
                ig_jpgs.append(str(out_jpg))
            else:
                yt_jpgs.append(str(out_jpg))
            records.append({
                "option": opt,
                "label": labels[opt],
                "platform": platform,
                "png": str(out_png),
                "jpg": str(out_jpg),
                "jpg_bytes": out_jpg.stat().st_size,
                "sha256_png": sha(out_png),
                "sha256_jpg": sha(out_jpg),
            })

    sheet_path = OUT_ROOT / "REVIEW_Celebrity_Diets_Gemini_Antigravity_Cut.jpg"
    inputs = []
    for p in ig_jpgs + yt_jpgs:
        inputs += ["-i", p]
    scale_parts = [f"[{i}:v]scale=270:480[v{i}]" for i in range(10)]
    fc = (
        ";".join(scale_parts)
        + ";[v0][v1][v2][v3][v4]hstack=inputs=5[row1];"
        + "[v5][v6][v7][v8][v9]hstack=inputs=5[row2];"
        + "[row1][row2]vstack=inputs=2[out]"
    )
    run_ff(inputs + ["-filter_complex", fc, "-map", "[out]", "-frames:v", "1", "-q:v", "3", str(sheet_path)])

    cards = []
    for opt in "12345":
        cards.append(f"""
        <section class="card">
          <h2>{labels[opt]}</h2>
          <div class="pair">
            <figure>
              <figcaption>Instagram (1080x1920, 3:4 grid safe)</figcaption>
              <img src="option_{opt}_instagram.jpg" alt="Option {opt} Instagram">
            </figure>
            <figure>
              <figcaption>YouTube Shorts (1080x1920, top y=96)</figcaption>
              <img src="option_{opt}_youtube.jpg" alt="Option {opt} YouTube">
            </figure>
          </div>
        </section>
        """)
    html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Celebrity Diets Gemini Antigravity Cut (Editing Test Only)</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; background: #111317; color: #f4f6f8; margin: 0; padding: 20px; }}
  h1 {{ font-size: 1.4rem; margin: 0 0 8px; }}
  p.meta {{ color: #a7b1be; margin: 0 0 20px; font-size: 0.95rem; }}
  .card {{ background: #1a1e25; border-radius: 14px; padding: 16px; margin-bottom: 20px; }}
  .card h2 {{ font-size: 1.05rem; margin: 0 0 12px; }}
  .pair {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; }}
  figure {{ margin: 0; }}
  figcaption {{ font-size: 0.85rem; color: #c7d0db; margin-bottom: 6px; }}
  img {{ width: 100%; max-width: 340px; height: auto; border-radius: 10px; display: block; }}
</style>
</head>
<body>
  <h1>Celebrity Diets Gemini Antigravity Cut — 5 Codex/Claude-Style Cover Options</h1>
  <p class="meta">Editing test only (not scheduled or published). Paired Instagram and YouTube Shorts layouts copied from Codex and Claude approved styles.</p>
  {''.join(cards)}
</body>
</html>
"""
    (pub / "index.html").write_text(html_doc, encoding="utf-8")
    (OUT_ROOT / "layout-manifest.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    print(f"SUCCESS: Rebuilt {len(records)} paired covers and contact sheet {sheet_path}")


if __name__ == "__main__":
    main()
