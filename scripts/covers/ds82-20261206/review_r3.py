#!/usr/bin/env python3
"""Build Round 3 cover review page for DS-82 ("The Only 3 Leg Exercises I Do Every Week"):
3 full-body diagonal variations of R2-B (R3-A, R3-B, R3-C) paired for YouTube (9:16) and Instagram (3:4 grid crop).
"""
from pathlib import Path
import html
import json
import shutil
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "Media/ds82-setup-20261206"
PAGE = W / "review-page-r3"
IMG = PAGE / "img"
TITLE = "The Only 3 Leg Exercises I Do Every Week"


def main():
    manifest = json.loads((W / "manifest-r3.json").read_text())
    if PAGE.exists():
        shutil.rmtree(PAGE)
    IMG.mkdir(parents=True, exist_ok=True)

    cards_html = []
    for row in manifest:
        lbl = row["id"]
        desc = row["desc"]
        yt_src = Image.open(row["yt_jpg"]).convert("RGB")
        ig_src = Image.open(row["ig_jpg"]).convert("RGB")
        grid_crop = ig_src.crop((0, 240, 1080, 1680))
        yt_src.save(IMG / f"{lbl}-yt.jpg", quality=90)
        ig_src.save(IMG / f"{lbl}-ig.jpg", quality=90)
        grid_crop.save(IMG / f"{lbl}-grid.jpg", quality=90)

        cards_html.append(f'''
        <article class="card">
          <div class="card-head">
            <div>
              <h2>{lbl}</h2>
              <p class="muted" style="margin:2px 0 0">{html.escape(desc)}</p>
            </div>
            <button type="button" class="pick-btn" data-pick="{lbl}">Select {lbl}</button>
          </div>
          <div class="pair">
            <figure>
              <figcaption>YouTube Shorts (9:16)</figcaption>
              <a href="img/{lbl}-yt.jpg" target="_blank"><img src="img/{lbl}-yt.jpg" alt="{lbl} YouTube layout"></a>
            </figure>
            <figure>
              <figcaption>Instagram Grid Crop (3:4)</figcaption>
              <a href="img/{lbl}-ig.jpg" target="_blank"><img src="img/{lbl}-grid.jpg" alt="{lbl} Instagram grid layout"></a>
            </figure>
          </div>
        </article>''')

    page_html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Round 3 Cover Options: {html.escape(TITLE)} (DS-82)</title>
<style>
:root{{color-scheme:dark;--bg:#0f1724;--panel:#182436;--ink:#f1f5f9;--muted:#a9bacf;--accent:#7dd3fc}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 -apple-system,system-ui,sans-serif}}
main{{max-width:1380px;margin:0 auto;padding:24px 20px 64px}}
h1{{margin:0 0 8px;font-size:clamp(24px,3.2vw,36px);line-height:1.12}}
h2{{margin:0;font-size:22px}}
.intro,.meta-box{{background:var(--panel);border-radius:14px;padding:16px 18px;margin-bottom:20px}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}}
.card{{background:var(--panel);border-radius:14px;padding:14px;border:2px solid transparent}}
.card.selected{{border-color:var(--accent)}}
.card-head{{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;margin-bottom:10px}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:8px;align-items:start}}
figure{{margin:0}}
figcaption{{font-size:12px;color:var(--muted);margin-bottom:6px;text-align:center}}
img{{width:100%;display:block;border-radius:8px;background:#080c12}}
button{{font:inherit;font-size:13px;font-weight:650;cursor:pointer;border:0;border-radius:8px;background:var(--accent);color:#091523;padding:8px 12px;white-space:nowrap}}
.muted{{color:var(--muted);font-size:13px}}
textarea{{width:100%;min-height:84px;font:inherit;padding:12px;border-radius:10px;background:#0b121d;color:var(--ink);border:1px solid #2b3f57}}
@media(max-width:1100px){{.grid{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<main>
  <h1>{html.escape(TITLE)} (Round 3 Covers - R2-B Refinements)</h1>
  <section class="intro">
    <p><strong>3 full-body variations of R2-B (R3-A, R3-B, R3-C)</strong> &middot; Keeping the exact cream/black/crimson diagonal style and your two bottom exercises while bringing your full body cleanly into view on the Leg Press.</p>
    <p class="muted"><strong>R3-A &amp; R3-B:</strong> Leg Press reversed (you on the left in the deeper part of the diagonal cut, sled and weights on the right). <strong>R3-C:</strong> Natural un-flipped Leg Press with the diagonal slashes reversed so Panel 1 opens deep on the right underneath your full body.</p>
  </section>

  <div class="grid">
    {"".join(cards_html)}
  </div>

  <section class="meta-box" style="margin-top:22px">
    <h2>Your Pick</h2>
    <textarea id="reply" aria-label="Cover pick">Cover: R3-A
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
    print("R3_REVIEW_PAGE_READY", PAGE / "index.html")


if __name__ == "__main__":
    main()
