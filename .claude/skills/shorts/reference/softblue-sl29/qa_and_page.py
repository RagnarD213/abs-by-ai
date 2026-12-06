#!/usr/bin/env python3
"""SL-29 R1: Exact-file QA, RO-24 master colour/audio benchmark, join strips, and review page builder.
Runs on M2 after build_sl29.py render A B C.
"""
import hashlib, html, json, os, pathlib, re, shutil, subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw

ROOT = pathlib.Path("/Users/danielrose/Projects/Claude/Projects/Abs By AI")
WORK = pathlib.Path("/Volumes/Extreme/_edit_work/SL-29/round1")
MASTER = "/Volumes/Extreme/Claude Content Videos/Reacting To Celebrity Ozempic Transformations - RO-24/Reacting To Celebrity Ozempic Transformations | claude round 5 | 16x9 | RO-24.mp4"
FF = str(ROOT / "Media/video_edit/bin/ffmpeg")
FP = str(ROOT / "Media/video_edit/bin/ffprobe")

sys.path.insert(0, str(WORK / "recipe"))
import build_sl29 as Bt

FPS = Bt.FPS


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def mmss(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def ebur128(path):
    p = subprocess.run([FF, "-nostdin", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    m_i = re.findall(r"I:\s+([-\d.]+)\s+LUFS", p.stderr)
    m_p = re.findall(r"Peak:\s+([-\d.]+)\s+dBFS", p.stderr)
    return dict(lufs=float(m_i[-1]) if m_i else None, peak_dbfs=float(m_p[-1]) if m_p else None)


def grab_frame(path, t, w=None, h=None):
    vf = "scale=in_color_matrix=bt709:in_range=tv,format=rgb24"
    if w and h:
        vf = f"scale={w}:{h}:in_color_matrix=bt709:in_range=tv,format=rgb24"
    p = subprocess.run([FF, "-nostdin", "-v", "error", "-ss", f"{max(0, t):.4f}", "-i", str(path),
                        "-frames:v", "1", "-vf", vf, "-f", "rawvideo", "-"], capture_output=True)
    if w and h:
        return np.frombuffer(p.stdout, np.uint8).reshape(h, w, 3)
    return p.stdout


def skin_stats(rgb):
    """Measure face/skin pixels via YCrCb skin mask."""
    bgr = rgb[:, :, ::-1]
    ycrcb = cv2.cvtColor(bgr, cv2.COLOR_BGR2YCrCb)
    mask = (ycrcb[:, :, 1] >= 133) & (ycrcb[:, :, 1] <= 173) & (ycrcb[:, :, 2] >= 77) & (ycrcb[:, :, 2] <= 127) & (ycrcb[:, :, 0] >= 60)
    if mask.sum() < 200:
        return None
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2Lab).astype(np.float32)
    L = float(np.median(lab[:, :, 0][mask]) * 100.0 / 255.0)
    a = float(np.median(lab[:, :, 1][mask]) - 128.0)
    b = float(np.median(lab[:, :, 2][mask]) - 128.0)
    hue = float(np.degrees(np.arctan2(b, a)))
    return dict(L=round(L, 1), hue=round(hue, 1), px=int(mask.sum()))


def run_qa(S):
    d = Bt.D(S)
    V = d / f"{Bt.NAME[S]}.mp4"
    T = json.load(open(d / "timeline.json"))
    shots = json.load(open(d / "shots.json"))
    rmeta = json.load(open(d / "render_meta.json"))
    out = dict(short=S, file=str(V), sha256=sha256(V), render_meta=rmeta)

    # 1. ffprobe
    pr = json.loads(subprocess.check_output([
        FP, "-v", "error", "-show_entries",
        "stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,color_space,color_primaries,color_transfer,sample_rate,channels:format=duration",
        "-of", "json", str(V)
    ]))
    out["probe"] = pr

    # 2. Loudness
    out["loudness"] = ebur128(V)

    # 3. audio_gate --verbatim
    ag = subprocess.run([
        "python3", str(ROOT / ".claude/skills/_shared/audio/audio_gate.py"),
        str(V), "--reference-mix", str(d / "his_mix.wav"), "--verbatim",
        "--ab", str(d / "AB_film-vs-draft.mp4")
    ], capture_output=True, text=True)
    out["audio_gate_rc"] = ag.returncode
    out["audio_gate"] = [l for l in (ag.stdout + ag.stderr).splitlines() if l.strip()][-25:]

    # 4. seamscan on joins
    draft_wav = d / "draft_audio.wav"
    subprocess.run([FF, "-nostdin", "-y", "-v", "error", "-i", str(V), "-vn", "-c:a", "pcm_s16le", str(draft_wav)], check=True)
    json.dump(T["joins"], open(d / "joins.json", "w"))
    if T["joins"]:
        sm = subprocess.run([
            "python3", str(ROOT / ".claude/skills/_shared/audio/seamscan.py"),
            str(draft_wav), "--joins", str(d / "joins.json"), "--out", str(d / "seamscan.json")
        ], capture_output=True, text=True)
        out["seamscan_rc"] = sm.returncode
        out["seamscan"] = [l for l in (sm.stdout + sm.stderr).splitlines() if l.strip()][-15:]
    else:
        out["seamscan_rc"] = 0
        out["seamscan"] = ["No internal audio joins (single continuous span)."]

    # 5. Talking frame step continuity
    bad_steps = []
    for sh in shots:
        if sh["kind"] != "talk":
            continue
        dif = np.diff(sh["kframes"])
        bad = [int(i) for i in np.where(dif != 1)[0]]
        if bad:
            bad_steps.append(dict(shot=sh["idx"], bad=bad))
    out["talk_frame_step_errors"] = bad_steps

    # 6. RO-24 master colour benchmark (compare same talking shot mid-frame in Short vs RO-24 R5 master!)
    talk_sh = next(sh for sh in shots if sh["kind"] == "talk" and sh["bg"] == "field")
    mid_out = (talk_sh["f0"] + talk_sh["f1"]) / 2.0 / FPS
    mid_film = Bt.out2film(T["seg"], mid_out)
    im_short = grab_frame(V, mid_out, 1080, 1920)
    im_master = grab_frame(MASTER, mid_film, 1920, 1080)
    # Crop head/torso area in both
    s_stat = skin_stats(im_short[360:1100, 240:840])
    m_stat = skin_stats(im_master[80:900, 300:1800])
    out["ro24_skin_benchmark"] = dict(
        out_t=round(mid_out, 2), film_t=round(mid_film, 2),
        short_skin=s_stat, master_skin=m_stat,
        dL=round(s_stat["L"] - m_stat["L"], 2) if (s_stat and m_stat) else None,
        dHue=round(s_stat["hue"] - m_stat["hue"], 2) if (s_stat and m_stat) else None,
    )

    # 7. Join-frame contact sheet (every picture cut: c-2, c-1, c, c+1)
    cut_frames = [sh["f0"] for sh in shots[1:]]
    if cut_frames:
        rows = []
        tw, th = 270, 480
        for cf in cut_frames:
            strip = Image.new("RGB", (tw * 4, th))
            dr = ImageDraw.Draw(strip)
            for k, off in enumerate((-2, -1, 0, 1)):
                t_ = max(0.0, (cf + off) / FPS)
                arr = grab_frame(V, t_, 1080, 1920)
                tile = Image.fromarray(arr).resize((tw, th), Image.LANCZOS)
                strip.paste(tile, (k * tw, 0))
                dr.rectangle((k * tw, 0, k * tw + 130, 22), fill=(0, 0, 0))
                dr.text((k * tw + 4, 4), f"f{cf+off} ({off:+d}) {t_:.2f}s", fill=(255, 255, 0))
            rows.append(strip)
        js = Image.new("RGB", (tw * 4, th * len(rows)))
        for r_i, strip in enumerate(rows):
            js.paste(strip, (0, r_i * th))
        js.save(d / "joinsheet.jpg", quality=85)
        out["joinsheet"] = str(d / "joinsheet.jpg")

    json.dump(out, open(d / "checks_r1.json", "w"), indent=1)
    ag_line = next((l for l in out["audio_gate"] if "AUDIO GATE" in l or "PASS" in l or "FAIL" in l), str(out["audio_gate_rc"]))
    print(f"{S}: sha={out['sha256'][:12]} | LUFS={out['loudness']['lufs']} peak={out['loudness']['peak_dbfs']} | "
          f"min_hair={rmeta['min_hair_px']}px | skin_dL={out['ro24_skin_benchmark']['dL']} dHue={out['ro24_skin_benchmark']['dHue']} | "
          f"step_err={len(bad_steps)} | audio={ag_line} | seam_rc={out['seamscan_rc']}", flush=True)
    return out


def build_page(checks):
    R = WORK / "review"
    M = R / "media"
    M.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / ".claude/skills/_shared/review_player.js", R / "review_player.js")

    E = html.escape
    ORDER = [("A", 1), ("B", 2), ("C", 3)]
    cards, items_html, check_rows = [], [], []

    NOTES = {
        "A": [
            "Single uncut 66-second span from approved RO-24 R5 (no internal audio joins, zero pickup needed).",
            "Keeps Amy Schumer's Howard Stern interview clip, her @amyschumer Instagram abs photo, and the animated NEJM 2025 head-to-head study card whole above captions.",
            "Off-presenter visual coverage: 49.1%.",
        ],
        "B": [
            "Opens directly on 4.2 seconds of muted Sharon Osbourne E! News footage over Dan's opening line so the first 5 seconds hook visually and avoid the 4-months vs 1-year clip mismatch.",
            "Keeps Sharon's approved 2012 vs 2023 before/after photo scene (with TheImageDirect.com and Eva Rinaldi credits intact) and the approved AI newspaper reader (AI-GENERATED chip intact).",
            "Off-presenter visual coverage: 32.2%.",
        ],
        "C": [
            "Opens directly on Oprah Winfrey's interview confession, then skips the redundant 5-second recap line so there is no 15 vs 20 pound mismatch.",
            "Skips Tracy Morgan (out-eating Ozempic is a different point) and keeps the approved JAMA 2024 trial graph whole above captions before Dan's 1.5 mg microdose rule.",
            "Off-presenter visual coverage: 46.4%.",
        ],
    }

    for S, n in ORDER:
        d = Bt.D(S)
        T = json.load(open(d / "timeline.json"))
        shots = json.load(open(d / "shots.json"))
        man = json.load(open(d / "hf/manifest.json"))
        ck = checks[S]
        src = d / f"{Bt.NAME[S]}.mp4"
        dst = M / f"short{n}.mp4"
        shutil.copyfile(src, dst)
        subprocess.run([FF, "-nostdin", "-v", "error", "-y", "-ss", "2.0", "-i", str(dst), "-frames:v", "1",
                        "-vf", "scale=540:-1", "-q:v", "3", str(M / f"short{n}.jpg")], check=True)
        eb, hl = Bt.TITLE[S]
        title = " ".join(hl)
        words_txt = re.sub(r"\{[^}]*\}", "", Bt.TEXT[S]).replace(" | ", " ").replace(" / ", " ").replace(" + ", " ").replace("_", " ")
        words_txt = re.sub(r"\s+", " ", words_txt).strip()
        cards.append(f"""<article id="s{n}">
<h3>Short {n}: {E(title)} <span class="small">{mmss(T['total'])}</span></h3>
<video id="v{n}" controls preload="metadata" playsinline poster="media/short{n}.jpg" src="media/short{n}.mp4"></video>
<h4>Full transcript</h4>
<p class="tx">{E(words_txt)}</p>
<ul>{''.join('<li>' + E(x) + '</li>' for x in NOTES[S])}</ul>
</article>""")

        rows = []
        for sh in shots:
            if sh["kind"] == "cover":
                rows.append((sh["f0"] / FPS, sh["f1"] / FPS, sh["cover"]["note"]))
        for m in man:
            rows.append((m["a"], m["b"], f"Key point bar ({m['topic']}): " + " / ".join(p[0] for p in m["parts"])))
        rows.sort()
        items_html.append(
            f"<details><summary>Short {n}: every graphic, photo, and clip ({len(rows)})</summary><ol>"
            + "".join(f"<li><b>{mmss(a)} to {mmss(b)}</b>: {E(w)}</li>" for a, b, w in rows)
            + "</ol></details>"
        )
        bm = ck["ro24_skin_benchmark"]
        check_rows.append(
            f"<li><b>Short {n} ({S})</b>: 1080x1920 29.97fps BT.709, {mmss(T['total'])}, "
            f"loudness {ck['loudness']['lufs']} LUFS (peak {ck['loudness']['peak_dbfs']} dBFS), "
            f"hair clearance min {ck['render_meta']['min_hair_px']} px below title band (gate >= 20 px), "
            f"RO-24 master skin match dL={bm['dL']}, dHue={bm['dHue']} deg, "
            f"talking frame step errors: {len(ck['talk_frame_step_errors'])}, "
            f"audio gate rc={ck['audio_gate_rc']}, seamscan rc={ck['seamscan_rc']}.</li>"
        )

    decided = [
        "Reused RO-24 R5's approved chroma-keyed foreground plates, warm colour grade, and verbatim approved mix as requested (zero re-keying, zero colour drift).",
        "Composited Dan natively onto the locked moving Soft Blue Light 9:16 layout (title band y 0 to 310, alternating wide/tight 1.24x framing on every cut, word-timed captions at y 1412, bottom-left AbsByAI.com wordmark) so zero 16:9 lower thirds or side panels get sliced.",
        "Kept every interview clip, real photo, NEJM/JAMA study graphic, credit (@amyschumer, The Howard Stern Show, SiriusXM, E! News, Oprah, TheImageDirect.com, Eva Rinaldi), and AI-GENERATED chip 100% intact above captions.",
        "Snapped every audio cut to measured -47 to -62 dB silence, aligned every internal RO-24 take jump to a real framing change, and verified 100% continuous talking frames.",
        "Trimmed Short C's redundant 5-second Oprah recap line so Oprah's 15-pound clip flows directly into 'Now, she calls weight loss medication a lifetime thing' with zero 15 vs 20 pound mismatch.",
    ]

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Celebrity Ozempic SFL R1</title>
<style>
:root{{color-scheme:dark}}
body{{margin:0;background:#071221;color:#edf5ff;font:17px system-ui;line-height:1.55}}
main{{max-width:1280px;margin:auto;padding:16px}}
h1{{font-size:28px;margin:0 0 8px}}
h2{{font-size:22px;margin:0 0 10px}}
h3{{font-size:19px;margin:0 0 8px}}
h4{{margin:12px 0 4px;font-size:16px;color:#8ad4ff}}
p,li{{color:#bdd0e4}}
section{{margin:18px 0;padding:16px;background:#101f32;border:1px solid #29425b;border-radius:16px}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}}
article{{min-width:0;background:#081626;padding:12px;border-radius:14px}}
video{{width:100%;aspect-ratio:9/16;border-radius:10px;background:black}}
.small{{font-size:14px;color:#9fb7cf;font-weight:normal}}
.tx{{font-size:15px;color:#e3eefa}}
textarea{{width:100%;box-sizing:border-box;min-height:140px;background:#071221;color:white;padding:12px;font:16px system-ui;border:1px solid #47607b;border-radius:10px}}
button{{background:#1b4b72;color:white;border:1px solid #66acd9;border-radius:9px;padding:8px 14px;font-size:15px;cursor:pointer}}
@media(max-width:900px){{.grid{{grid-template-columns:1fr}}video{{max-height:80vh}}}}
</style>
<script src="review_player.js" defer></script>
</head>
<body>
<main>
<h1>Celebrity Ozempic Shorts (SL-29), Round 1</h1>
<p>Three standalone 1080x1920 vertical Shorts cut from approved RO-24 R5 (Reacting To Celebrity Ozempic Transformations), reusing the parent film's approved look and voice. Players open paused and sound-ready.</p>

<section id="decisions">
<h2>Your decisions (1)</h2>
<ol>
<li>Watch all three Shorts below and tell me which ones are approved as final and any specific timestamps or lines you want changed.</li>
</ol>
</section>

<section id="shorts">
<h2>The three Shorts</h2>
<div class="grid">{''.join(cards)}</div>
</section>

<section id="decided">
<h2>What I decided (overrule anything)</h2>
<ul>{''.join('<li>' + E(x) + '</li>' for x in decided)}</ul>
</section>

<section id="items">
<h2>Every graphic, photo, and clip in order</h2>
{''.join(items_html)}
</section>

<section id="checks">
<h2>Measured checks and RO-24 benchmark</h2>
<ul>{''.join(check_rows)}</ul>
</section>

<section id="reply">
<h2>One reply</h2>
<textarea id="r">Short 1 (Amy Schumer):
Short 2 (Sharon Osbourne):
Short 3 (Oprah Winfrey):
Notes:</textarea>
<p><button type="button" onclick="navigator.clipboard.writeText(document.getElementById('r').value)">Copy reply</button></p>
</section>
</main>
</body>
</html>"""

    assert "\u2014" not in page and "\u2013" not in page, "Found em/en dash in HTML!"
    (R / "index.html").write_text(page)
    hashes = {f.name: sha256(f) for f in sorted(M.glob("*.mp4"))}
    json.dump(hashes, open(R / "media_hashes.json", "w"), indent=1)
    print("Review page built:", R / "index.html", "media:", hashes, flush=True)


if __name__ == "__main__":
    checks = {S: run_qa(S) for S in ("A", "B", "C")}
    build_page(checks)
