#!/usr/bin/env python3
"""Build interactive DS-106 background comparison review page from rendered clips and stills."""
from pathlib import Path
import html
import json
import sys

REV_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/Users/danrrose/Projects/_edit_work/four-content-setup/ds106-bg-review")
manifest = json.loads((REV_DIR / "manifest.json").read_text())

cards_html = []
for idx, opt in enumerate(manifest):
    oid = html.escape(opt["id"])
    title = html.escape(opt["title"])
    subtitle = html.escape(opt["subtitle"])
    clip = html.escape(opt["clip"])
    s_wide = html.escape(opt["stills"]["wide"])
    s_tin = html.escape(opt["stills"]["tin"])
    s_gfx = html.escape(opt["stills"]["gfx"])
    badge = "CURRENT" if oid == "baseline_blue" else opt["title"].split(":")[0].upper()
    badge_cls = "badge baseline" if oid == "baseline_blue" else ("badge new" if oid.startswith("opt_h_") or oid.startswith("opt_i_") else "badge")
    cards_html.append(f"""
    <article class="card {'is-baseline' if oid == 'baseline_blue' else ''}" id="{oid}">
      <div class="card-head">
        <span class="{badge_cls}">{badge}</span>
        <h2>{title}</h2>
        <p class="sub">{subtitle}</p>
      </div>
      <div class="video-wrap">
        <video controls playsinline preload="metadata" poster="{s_wide}">
          <source src="{clip}" type="video/mp4">
        </video>
      </div>
      <div class="stills-row">
        <button class="still-btn" onclick="openBox('{s_wide}', '{title} (0:02 Wide)')">
          <img src="{s_wide}" alt="{title} wide">
          <span>0:02 Wide</span>
        </button>
        <button class="still-btn" onclick="openBox('{s_tin}', '{title} (0:20 Holding Tin)')">
          <img src="{s_tin}" alt="{title} holding tin">
          <span>0:20 Holding Tin</span>
        </button>
        <button class="still-btn" onclick="openBox('{s_gfx}', '{title} (0:32 Graphic Card)')">
          <img src="{s_gfx}" alt="{title} lower-third graphic">
          <span>0:32 Graphic</span>
        </button>
      </div>
    </article>
    """)

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DS-106 Background Options - The Best Protein Snack Costs $2 And Comes In A Can</title>
<style>
  :root {{
    --bg: #0c1017;
    --panel: #141a24;
    --border: #243044;
    --text: #eef3fb;
    --muted: #9eb0c9;
    --accent: #38bdf8;
    --gold: #fbbf24;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    line-height: 1.45;
  }}
  header {{
    max-width: 1480px;
    margin: 0 auto;
    padding: 24px 20px 10px;
  }}
  h1 {{
    margin: 0 0 8px;
    font-size: 26px;
    letter-spacing: -0.02em;
  }}
  .lead {{
    margin: 0;
    color: var(--muted);
    font-size: 15px;
    max-width: 920px;
  }}
  .pill-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 14px;
  }}
  .pill {{
    background: #182232;
    border: 1px solid var(--border);
    color: #cfe4ff;
    padding: 5px 11px;
    border-radius: 999px;
    font-size: 13px;
  }}
  main {{
    max-width: 1480px;
    margin: 14px auto 44px;
    padding: 0 20px;
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 18px;
  }}
  @media (max-width: 1120px) {{
    main {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  }}
  @media (max-width: 720px) {{
    main {{ grid-template-columns: 1fr; }}
  }}
  .card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 16px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }}
  .card.is-baseline {{
    border-color: #364152;
    opacity: 0.94;
  }}
  .card-head {{
    padding: 14px 16px 12px;
  }}
  .badge {{
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    padding: 3px 9px;
    border-radius: 999px;
    background: rgba(56, 189, 248, 0.16);
    color: var(--accent);
    margin-bottom: 8px;
  }}
  .badge.baseline {{
    background: rgba(148, 163, 184, 0.16);
    color: #cbd5e1;
  }}
  .badge.new {{
    background: rgba(251, 191, 36, 0.18);
    color: var(--gold);
  }}
  .card h2 {{
    margin: 0 0 6px;
    font-size: 17px;
    line-height: 1.28;
  }}
  .sub {{
    margin: 0;
    color: var(--muted);
    font-size: 13px;
    min-height: 38px;
  }}
  .video-wrap {{
    background: #000;
    padding: 0 12px;
    display: flex;
    justify-content: center;
  }}
  video {{
    width: 100%;
    max-height: 540px;
    aspect-ratio: 9 / 16;
    object-fit: contain;
    background: #000;
    border-radius: 10px;
  }}
  .stills-row {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    padding: 12px;
  }}
  .still-btn {{
    background: #0f151f;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 4px;
    color: var(--muted);
    cursor: pointer;
    text-align: center;
    transition: border-color 0.15s, transform 0.15s;
  }}
  .still-btn:hover {{
    border-color: var(--accent);
    color: var(--text);
    transform: translateY(-1px);
  }}
  .still-btn img {{
    width: 100%;
    aspect-ratio: 9 / 16;
    object-fit: cover;
    border-radius: 6px;
    display: block;
  }}
  .still-btn span {{
    display: block;
    font-size: 11px;
    margin-top: 4px;
  }}
  #lightbox {{
    position: fixed;
    inset: 0;
    background: rgba(5, 8, 13, 0.92);
    display: none;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    z-index: 999;
    padding: 20px;
  }}
  #lightbox.open {{ display: flex; }}
  #lightbox img {{
    max-height: 86vh;
    max-width: 92vw;
    border-radius: 12px;
    box-shadow: 0 18px 60px rgba(0, 0, 0, 0.7);
  }}
  #lightbox .cap {{
    margin-top: 12px;
    color: #dbeafe;
    font-size: 15px;
    font-weight: 600;
  }}
</style>
</head>
<body>
<header>
  <h1>DS-106 Background Options: The Best Protein Snack Costs $2 And Comes In A Can</h1>
  <p class="lead">
    Each clip below shows your exact approved opening (0:00 to 0:06, wide shot plus tight punch-in) with your approved R2 audio, title bar, and captions. Click any still underneath to inspect full size, including holding the sardine tin (0:20) and the glass graphic card (0:32).
  </p>
  <div class="pill-row">
    <span class="pill">Cut &amp; R2 Audio: Approved</span>
    <span class="pill">Cover X7: Saved</span>
    <span class="pill">Pick Option H, I, F, G, or A through E to re-render full 59s Short and schedule</span>
  </div>
</header>
<main>
{"".join(cards_html)}
</main>
<div id="lightbox" onclick="closeBox()">
  <img id="lb-img" src="" alt="">
  <div class="cap" id="lb-cap"></div>
</div>
<script>
  const vids = Array.from(document.querySelectorAll('video'));
  vids.forEach(v => {{
    v.addEventListener('play', () => {{
      vids.forEach(other => {{ if (other !== v && !other.paused) other.pause(); }});
    }});
  }});
  function openBox(src, cap) {{
    document.getElementById('lb-img').src = src;
    document.getElementById('lb-cap').textContent = cap;
    document.getElementById('lightbox').classList.add('open');
  }}
  function closeBox() {{
    document.getElementById('lightbox').classList.remove('open');
  }}
  document.addEventListener('keydown', e => {{ if (e.key === 'Escape') closeBox(); }});
</script>
</body>
</html>
"""

(REV_DIR / "index.html").write_text(page)
print("WROTE", REV_DIR / "index.html")
