#!/usr/bin/env python3
"""Shuffle DS-82's 8 cover designs once with blind.py (X1..X8), pair YT 9:16 + IG 3:4 grid crop + IG 9:16,
and build a clean neutral phone-first HTML review page with zero source hints.
"""
from pathlib import Path
import html
import json
import shutil
import subprocess
import sys
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "Media/ds82-setup-20261206"
BLIND = W / "blind-set"
PAGE = W / "review-page"
IMG = PAGE / "img"
TOOL = ROOT / ".claude/skills/_shared/blind-image/blind.py"

TITLE = "The Only 3 Leg Exercises I Do Every Week"
FINAL_SHA = "f712796b0e38a3ffa7b65bb32cf08856b6f9758e518156ccbcc8cdc1c973359e"
DRIVE_URL = "https://drive.google.com/open?id=1TxxUAhiu0W1KnAriub-N-l41-FeNCFaa"
ENGAGEMENT = "Which of these 3 leg machines do you already do, or are you still sticking with squats and deadlifts?"

DESCRIPTION = """Stop doing squats and deadlifts. These are the only 3 leg exercises I do every week to build thick legs without the risk of injury:

1. Leg Press (quads and glutes - push through your heels)
2. Lying Hamstring Curls (back of your thighs - pull your toes toward you as you curl)
3. Glute Bridge Machine (glutes - squeeze hard at the top of every rep)

How I run them:
I do one leg exercise per workout and rotate between these three. For each machine, do 1 easy warm-up set of 10 to 15 reps, then 2 strict working sets of 8 to 12 reps with the most weight you can control. Take 2 to 3 seconds on the way down and explode up. If you cannot hit another clean rep, stop the set.

Try Abs By AI free for 7 days:
https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign=leg-exercises&utm_content=ds82

Get all my newest videos at https://sixpackabs.com

#LegDay #LegExercises #LegPress #Fitness #Shorts"""


def main():
    manifest = json.loads((W / "manifest-private.json").read_text())
    by_id = {r["id"]: r for r in manifest}

    # Build blind set cleanly (never re-shuffle if already built unless --fresh)
    key_file = BLIND / ".blind-key.json"
    if BLIND.exists() and "--fresh" in sys.argv:
        shutil.rmtree(BLIND)
    if not key_file.exists():
        BLIND.mkdir(parents=True, exist_ok=True)
        for r in manifest:
            subprocess.run([
                sys.executable, str(TOOL), "add", str(BLIND),
                "--source", r["source"],
                "--file", r["ig_jpg"],
                "--note", r["id"],
            ], check=True)
        subprocess.run([
            sys.executable, str(TOOL), "build", str(BLIND),
            "--kind", "cover",
            "--video", f"{TITLE} (DS-82)",
            "--shot", "DS-82",
        ], check=True)

    # Read private key ONLY to pair the matching YT + IG + 3:4 grid files under neutral X1..X8 names
    key = json.loads(key_file.read_text())
    items = sorted(key["labels"].items(), key=lambda kv: int(kv[0][1:]))

    if PAGE.exists():
        shutil.rmtree(PAGE)
    IMG.mkdir(parents=True, exist_ok=True)

    neutral_map = []
    for label, meta in items:
        row = by_id[meta["note"]]
        # Save neutral stripped copies (no EXIF, no source hints)
        yt_src = Image.open(row["yt_jpg"]).convert("RGB")
        ig_src = Image.open(row["ig_jpg"]).convert("RGB")
        grid_crop = ig_src.crop((0, 240, 1080, 1680))  # exact 3:4 Instagram profile grid crop!
        yt_src.save(IMG / f"{label}-yt.jpg", quality=88)
        ig_src.save(IMG / f"{label}-ig.jpg", quality=88)
        grid_crop.save(IMG / f"{label}-grid.jpg", quality=88)
        neutral_map.append({"label": label})

    cards_html = []
    for item in neutral_map:
        lbl = item["label"]
        cards_html.append(f'''
        <article class="card">
          <div class="card-head">
            <h2>{lbl}</h2>
            <button type="button" class="pick-btn" data-pick="{lbl}">Select {lbl}</button>
          </div>
          <div class="pair">
            <figure>
              <figcaption>YouTube Shorts (9:16)</figcaption>
              <a href="img/{lbl}-yt.jpg" target="_blank"><img src="img/{lbl}-yt.jpg" alt="{lbl} YouTube layout" loading="lazy"></a>
            </figure>
            <figure>
              <figcaption>Instagram Grid Crop (3:4)</figcaption>
              <a href="img/{lbl}-ig.jpg" target="_blank"><img src="img/{lbl}-grid.jpg" alt="{lbl} Instagram grid layout" loading="lazy"></a>
            </figure>
          </div>
        </article>''')

    page_html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cover Options: {html.escape(TITLE)} (DS-82)</title>
<style>
:root{{color-scheme:dark;--bg:#0f1724;--panel:#182436;--ink:#f1f5f9;--muted:#a9bacf;--accent:#7dd3fc}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 -apple-system,system-ui,sans-serif}}
main{{max-width:1360px;margin:0 auto;padding:24px 20px 64px}}
h1{{margin:0 0 8px;font-size:clamp(24px,3.2vw,36px);line-height:1.12}}
h2{{margin:0;font-size:22px}}
.intro,.meta-box{{background:var(--panel);border-radius:14px;padding:16px 18px;margin-bottom:20px}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}}
.card{{background:var(--panel);border-radius:14px;padding:14px;border:2px solid transparent}}
.card.selected{{border-color:var(--accent)}}
.card-head{{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-items:start}}
figure{{margin:0}}
figcaption{{font-size:13px;color:var(--muted);margin-bottom:6px;text-align:center}}
img{{width:100%;display:block;border-radius:8px;background:#080c12}}
button{{font:inherit;font-size:14px;font-weight:650;cursor:pointer;border:0;border-radius:8px;background:var(--accent);color:#091523;padding:8px 14px}}
a{{color:var(--accent)}}
.muted{{color:var(--muted);font-size:14px}}
pre{{white-space:pre-wrap;font:14px/1.5 -apple-system,system-ui,sans-serif;background:#0b121d;padding:14px;border-radius:10px;border:1px solid #2b3f57;margin:8px 0 0}}
textarea{{width:100%;min-height:92px;font:inherit;padding:12px;border-radius:10px;background:#0b121d;color:var(--ink);border:1px solid #2b3f57}}
@media(max-width:840px){{.grid{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<main>
  <h1>{html.escape(TITLE)} (DS-82)</h1>
  <section class="intro">
    <p><strong>8 blind cover options (X1 to X8)</strong> &middot; Same approved headline across all 8: <strong>The Only 3 Leg / Exercises I Do</strong></p>
    <p class="muted">Each option shows the full YouTube Shorts cover (left, 9:16) and the exact Instagram profile grid crop (right, 3:4). Click any image to open full size. Pick one option (or tell me any tweaks) and I will finish packaging and queue all 4 platforms.</p>
    <p class="muted"><strong>Final approved video backed up on all 3 drives:</strong> Project folder, Extreme drive, and <a href="{DRIVE_URL}" target="_blank">Google Drive folder</a> (62.1 s, 1080x1920, SHA-256 <code>{FINAL_SHA[:12]}</code>).</p>
  </section>

  <div class="grid">
    {"".join(cards_html)}
  </div>

  <section class="meta-box" style="margin-top:26px">
    <h2>Planned Upload Details (Ready After Your Pick)</h2>
    <p><strong>YouTube Title:</strong> {html.escape(TITLE)}</p>
    <p><strong>AI-Generated Video Flag:</strong> Off (real gym and pool footage only; cover images do not turn on the synthetic-video flag)</p>
    <p><strong>Engagement Prompt:</strong> {html.escape(ENGAGEMENT)}</p>
    <p><strong>YouTube Description:</strong></p>
    <pre>{html.escape(DESCRIPTION)}</pre>
  </section>

  <section class="meta-box">
    <h2>Your Pick</h2>
    <textarea id="reply" aria-label="Cover pick">Cover: X1
Changes: None, queue all 4 platforms</textarea>
    <p><button type="button" id="copy">Copy reply</button> <span id="copied" class="muted"></span></p>
  </section>
</main>
<script>
document.querySelectorAll(".pick-btn").forEach(btn => {{
  btn.addEventListener("click", () => {{
    const pick = btn.dataset.pick;
    document.querySelectorAll(".card").forEach(c => c.classList.remove("selected"));
    btn.closest(".card").classList.add("selected");
    document.querySelector("#reply").value = `Cover: ${{pick}}\\nChanges: None, queue all 4 platforms`;
    document.querySelector("#reply").scrollIntoView({{behavior: "smooth", block: "center"}});
  }});
}});
document.querySelector("#copy").addEventListener("click", async () => {{
  await navigator.clipboard.writeText(document.querySelector("#reply").value);
  document.querySelector("#copied").textContent = "Copied";
}});
</script>
</body>
</html>
'''
    (PAGE / "index.html").write_text(page_html)
    print("BLIND_REVIEW_PAGE_READY", PAGE / "index.html")


if __name__ == "__main__":
    main()
