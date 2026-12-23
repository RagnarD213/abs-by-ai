#!/usr/bin/env python3
"""SL-14 R1 review page: three vertical drafts with titles + full transcripts, colour and voice options, every clip with a jump-to button, what I decided, reply box."""
import html, json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import deliver as Dv, plans as P, batch as Bt
E = html.escape; W = "/Volumes/SSK SSD/_edit_work/SL-14/round1"; R = W + "/review"; FF = Bt.lib.FF
os.makedirs(R + "/media", exist_ok=True)
def mmss(t): return f"{int(t // 60)}:{t % 60:04.1f}"
WHAT = json.load(open(R + "/page_text.json")); ORDER = [("A", 1), ("B", 2), ("C", 3)]
cards, lists = [], []
for S, n in ORDER:
    d = Bt.D(S); T = json.load(open(d + "/timeline.json")); src = Dv.dname(S); dst = f"{R}/media/short{n}.mp4"
    if not os.path.exists(dst) or Dv.sha(dst) != Dv.sha(src): shutil.copyfile(src, dst)
    subprocess.run([FF, "-nostdin", "-v", "error", "-y", "-ss", "6.2", "-i", dst, "-frames:v", "1", "-vf", "scale=540:-1", "-q:v", "3", f"{R}/media/short{n}.jpg"], check=True)
    title = " ".join(P.TITLE[S][1]); tx = re.sub(r"\s+", " ", re.sub(r"\{[^}]*\}", "", P.TEXT[S])).strip()
    tx = E(tx).replace(" | ", ' <span class="skip">[the film skips ahead here]</span> ')
    cards.append(f'<article id="s{n}"><h3>Short {n}: {E(title)} <span class="small">{T["frames"] / Bt.FPS:.0f} seconds</span></h3>'
                 f'<video id="v{n}" controls preload="metadata" playsinline poster="media/short{n}.jpg" src="media/short{n}.mp4"></video>'
                 f'<p class="small"><button data-review-fullscreen data-target="s{n}">Full screen</button></p><h4>Everything you say in it</h4><p class="tx">{tx}</p></article>')
    rows = [(sh["f0"] / Bt.FPS, sh["f1"] / Bt.FPS, WHAT["what"][sh["cover"]["id"]]) for sh in json.load(open(d + "/shots.json")) if sh["kind"] != "talk"]
    rows += [(m["a"], m["b"], "Key point bar: " + " ".join(p[0] for p in m["parts"])) for m in json.load(open(d + "/hf/manifest.json"))]
    lists.append(f'<h3>Short {n}: {E(title)}</h3><ol>' + "".join(f'<li><button class="jump" data-v="v{n}" data-t="{max(0, a - 1.5):.2f}">{mmss(a)}</button> {E(w)}</li>' for a, b, w in sorted(rows)) + "</ol>")
col = "".join(f'<figure><video controls preload="metadata" playsinline class="opt" poster="options/{k}_a.jpg" src="options/{k}.mp4"></video><figcaption><b>{E(t)}</b><br>{E(w)}</figcaption></figure>' for k, t, w in WHAT["colour"])
voi = "".join(f'<figure class="vo"><figcaption><b>{E(t)}</b><br>{E(w)}</figcaption><audio controls preload="metadata" src="options/{k}.m4a"></audio></figure>' for k, t, w in WHAT["voice"])
ul = lambda xs: "<ul>" + "".join(f"<li>{E(x)}</li>" for x in xs) + "</ul>"
page = f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Abs At 40 vs 25 SFC R1</title>
<style>:root{{color-scheme:dark}}body{{margin:0;background:#071221;color:#edf5ff;font:17px system-ui;line-height:1.55}}main{{max-width:1280px;margin:auto;padding:16px}}h1{{font-size:28px;margin:0 0 8px}}h2{{font-size:23px;margin-top:0}}h4{{margin:10px 0 2px}}
p,li,figcaption{{color:#bdd0e4}}b{{color:#edf5ff}}section{{margin:20px 0;padding:16px;background:#101f32;border:1px solid #29425b;border-radius:16px}}.grid,.row3{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}}
article{{min-width:0;background:#081626;padding:12px;border-radius:14px}}video{{width:100%;aspect-ratio:9/16;border-radius:10px;background:black}}video.opt{{aspect-ratio:720/1074}}.small{{font-size:14px;color:#9fb7cf}}.tx{{font-size:15px;color:#e3eefa}}.skip{{color:#68c5ff;font-size:13px}}
figure{{margin:0}}figcaption{{font-size:15px}}.vo{{margin:14px 0}}audio{{width:100%}}ol li{{margin:6px 0}}
textarea{{width:100%;box-sizing:border-box;min-height:200px;background:#071221;color:white;padding:12px;font:16px system-ui;border:1px solid #47607b;border-radius:10px}}button{{background:#1b4b72;color:white;border:1px solid #66acd9;border-radius:9px;padding:8px 12px;font-size:15px;cursor:pointer}}
@media(max-width:900px){{.grid,.row3{{grid-template-columns:1fr}}video{{max-height:80vh}}}}</style>
<main><h1>Abs At 40 vs 25: three Shorts, round 1</h1><p>{E(WHAT["intro"])}</p>
<section id="picks"><h2>Your picks</h2><ol>{"".join(f"<li>{E(x)}</li>" for x in WHAT["questions"])}</ol></section>
<section id="shorts"><h2>The three Shorts</h2><div class="grid">{"".join(cards)}</div></section>
<section id="colour"><h2>Colour options</h2><p>{E(WHAT["colour_intro"])}</p><div class="row3">{col}</div></section>
<section id="voice"><h2>Voice options</h2><p>{E(WHAT["voice_intro"])}</p>{voi}</section>
<section id="items"><h2>Every clip and graphic, in order</h2><p>Press a time to jump there in the Short.</p>{"".join(lists)}</section>
<section id="decided"><h2>What I decided (overrule anything)</h2>{ul(WHAT["decided"])}</section>
<section id="checks"><h2>Checks</h2>{ul(WHAT["checks"])}</section>
<section id="reply"><h2>Your reply</h2><textarea id="r">Colour (C1, C2 or C3):
Voice (V1, V2 or V3):
Short 1 (4 lifts):
Short 2 (never be sore):
Short 3 (2-hour workouts):</textarea><p><button onclick="navigator.clipboard.writeText(document.getElementById('r').value);this.textContent='Copied'">Copy reply</button></p></section></main>
<script>document.querySelectorAll('.jump').forEach(b=>b.onclick=()=>{{const v=document.getElementById(b.dataset.v);document.querySelectorAll('video,audio').forEach(x=>x!==v&&x.pause());v.currentTime=+b.dataset.t;v.scrollIntoView({{block:'center',behavior:'smooth'}});v.play().catch(()=>{{}})}})</script></html>"""
assert chr(8212) not in page and chr(8211) not in page, "dash"
open(R + "/index.html", "w").write(page); print("page ok", len(page))
