#!/usr/bin/env python3
"""SL-29 R1: Three standalone 1080x1920 vertical Shorts from approved RO-24 R5
(Reacting To Celebrity Ozempic Transformations, SHA 950120846b3b9a3b3d7ad418995a4138a998cefb10deacd281858dfe4703e2d3).

Commands:
  build_sl29.py audio  [A B C]
  build_sl29.py words  [A B C]
  build_sl29.py plan   [A B C]
  build_sl29.py gfx    [A B C]
  build_sl29.py proof  [A B C]
  build_sl29.py render [A B C]
"""
import hashlib, json, math, os, pathlib, re, subprocess, sys, time, wave
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path("/Users/danielrose/Projects/Claude/Projects/Abs By AI")
WORK = pathlib.Path("/Volumes/Extreme/_edit_work/SL-29/round1")
RO24 = pathlib.Path("/Volumes/Expansion/_edit_work/RO-24")
R5 = RO24 / "round5"
FF = str(ROOT / "Media/video_edit/bin/ffmpeg")
FP = str(ROOT / "Media/video_edit/bin/ffprobe")

sys.path.insert(0, str(ROOT / ".claude/skills/_shared"))
sys.path.insert(0, str(ROOT / ".claude/skills/_shared/hyperframes"))
sys.path.insert(0, str(ROOT / ".claude/skills/_shared/greenscreen-bg"))
import softblue as B
import gsbg as G

os.environ["PATH"] = "/usr/local/bin:" + os.environ.get("PATH", "")

W, H, DROP = 1080, 1920, 310
PIC_H = H - DROP  # 1610
CAP_TOP = 1412
FPS = 30000 / 1001
FPSS = "30000/1001"
SR = 48000
ARIAL = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

# Exact snapped silence ranges on approved RO-24 R5 master
SEG = {
    "A": [(227.19, 293.26)],
    "B": [(53.05, 84.72), (97.76, 110.72), (125.12, 141.61)],
    "C": [(369.40, 384.05), (389.56, 393.02), (409.98, 442.44)],
}

NAME = {
    "A": "celebrityozempic-short1_why-amy-schumer-quit-ozempic-for-zepbound",
    "B": "celebrityozempic-short2_how-to-avoid-ozempic-face",
    "C": "celebrityozempic-short3_why-stopping-ozempic-brings-the-weight-back",
}

TITLE = {
    "A": ("OZEMPIC VS ZEPBOUND", ["Why Amy Schumer Quit", "Ozempic For Zepbound"]),
    "B": ("OZEMPIC FACE", ["How To Avoid Ozempic Face", "On Weight-Loss Meds"]),
    "C": ("WEIGHT REGAIN", ["Why Stopping Ozempic", "Brings The Weight Back"]),
}

# Hand-broken verbatim text from RO-24 R5 corrected SRT ( | at audio piece joins, / forced break )
TEXT = {
    "A": (
        "I tried it / and I was vomiting / and I'm in bed / and my son's like, / can you like play tag? / "
        "And I'm like, I can't. / I was like, shriveling. / I lost 30{thirty} pounds / so quick. / "
        "I looked great / and I couldn't lift / my head off the pillow. / So what's the point? / "
        "Amy Schumer lost / about 30{thirty} pounds fast / on Ozempic. / Then she said / she got so sick / "
        "she couldn't lift / her head off the pillow. / So she stopped. / Later she switched / to Mounjaro, / "
        "which is the same drug / as Zepbound, / and she posted / pictures of her abs. / "
        "Now I've personally / seen this / with multiple different / clients and friends / as well. / "
        "They started with Ozempic / and they couldn't take / the side effects. / "
        "Then they switched / to Zepbound / and got amazing / fat loss results / with far fewer / side effects. / "
        "And it's not just / my friends. / Zepbound and the drug / in Ozempic / went head to head / "
        "in the big study / and Zepbound won. / The people on Zepbound / lost about 50{fifty} pounds. / "
        "The people / on Ozempic's drug / lost about 33{thirty three}. / And only about / half as many people / "
        "quit Zepbound / because of stomach / side effects. / "
        "So if you tried Ozempic / and it made you sick, / don't give up / on weight loss medication. / "
        "Switch to Zepbound / and start / on a low dose."
    ),
    "B": (
        "Sharon Osbourne lost / 42{forty two} pounds / in about four months. / She went under / 100{one hundred} pounds / "
        "and then she said, / I'm too gaunt / and I can't put / any weight on. / That's what people call / Ozempic face. / "
        "When you lose weight / that fast / and when you lose / too much weight, / your face loses fat / "
        "faster than your skin / can keep up. / Your face looks deflated / and you look older / instead of younger. / "
        "Sharon's Ozempic face / is 100%{one hundred percent} / her own fault / because it could have / been easily avoided. / "
        "She should have just / reduced her dose / when she started / losing weight too rapidly / "
        "and when she started / becoming underweight. | "
        "That's why I don't / believe in high doses / of Zepbound / unless you are / really overfat. / "
        "For most of you guys / following this channel, / you should be taking / 2.5{two point five} milligrams / or less. / "
        "That's all you need / if you're close / to seeing your abs / right now. | "
        "If you lift weights, / eat a high protein diet, / and take less than / 2.5{two point five} milligrams / per week of Zepbound, / "
        "it's very unlikely / you'd ever get / this gaunt. / Stories like this / are used to scare people / "
        "out of taking Zepbound, / but if you're doing things / the right way, / ending up looking / "
        "like Sharon Osbourne / is not a serious risk."
    ),
    "C": (
        "Yeah, I tried to beat this. / Remember, because I said, / no, I'm going to beat it. / "
        "I'm going to prove to you / that I can do it / without it. / And so I went for / like a year, / "
        "I took myself off / the medications / for a year last year. / And I gained / 15{fifteen} pounds. | "
        "Now, she calls / weight loss medication / a lifetime thing. | "
        "Now, the truth is, / these drugs only work / while you take them. / "
        "In the Zepbound trial, / people who switched / off the drug / gained back 14%{fourteen percent} / "
        "of their body weight / within a year. / The people who / stayed on it / kept losing. / "
        "The bad news is / that nearly everyone / regains the weight / they lost / if they stop taking / "
        "their GLP-1{G L P one} altogether. / So you can never / stop totally. / "
        "But here's the good news. / You only need / a tiny microdose / to maintain your weight. / "
        "I personally take / 1.5{one point five} mg{milligrams} per week / and this dose lets me / maintain my abs / "
        "effortlessly / while having zero / side effects."
    ),
}

# Full-screen / card inserts (film times)
COVERS = {
    "A": [
        dict(id="C_amy", a=227.19, b=243.61, src=str(RO24 / "round3/clips/amy_insert.mp4"), t=0.0,
             box=(0, 550, 1080, 608), border=True, note="Amy Schumer interview clip (The Howard Stern Show / SiriusXM credit kept)"),
        dict(id="P8", a=254.15, b=256.46, src=str(R5 / "hf/renders/P8.mov"), t=0.0,
             pre="crop=900:1080:510:0", box=(100, 335, 880, 1056), border=False,
             note="Amy Schumer Instagram abs photo (@amyschumer credit kept)"),
        dict(id="G06", a=272.12, b=285.85, src=str(R5 / "hf/gfx/renders/G06.mov"), t=0.0,
             pre="crop=1760:920:80:80", box=(8, 560, 1064, 556), border=False,
             note="Approved NEJM 2025 head-to-head study card (Zepbound 50 lb vs Ozempic 33 lb, 2.7% vs 5.6% quit)"),
    ],
    "B": [
        dict(id="C_sharon_open", a=53.05, b=56.55, src=str(RO24 / "round3/clips/sharon_insert.mp4"), t=13.0,
             box=(0, 550, 1080, 608), border=True, note="Sharon Osbourne muted E! News close-up opener (E! News credit kept)"),
        dict(id="P2", a=61.40, b=73.81, src=str(RO24 / "round3/hf/renders/P2.mov"), t=0.0,
             pre="crop=1240:1080:340:0", box=(0, 380, 1080, 940), border=False,
             note="Approved Sharon Osbourne before/after photo scene (TheImageDirect.com + Eva Rinaldi CC BY-SA 2.0 credits kept)"),
        dict(id="A3", a=133.40, b=136.44, src=str(R5 / "ai/inserts/A3.mp4"), t=0.0,
             box=(0, 550, 1080, 608), border=True, note="Approved AI newspaper reader (AI-GENERATED chip + headline kept)"),
    ],
    "C": [
        dict(id="C_oprah", a=369.40, b=384.05, src=str(RO24 / "round3/clips/oprah_insert.mp4"), t=0.0,
             box=(0, 550, 1080, 608), border=True, note="Oprah Winfrey interview clip (Oprah credit kept)"),
        dict(id="G11", a=413.71, b=422.57, src=str(RO24 / "round2/hf/renders/G11.mov"), t=0.0,
             box=(0, 550, 1080, 608), border=True, note="Approved JAMA 2024 Zepbound trial graph (14% regained in 1 year)"),
    ],
}

# Talking framing spans (every adjacent talking cut alternates W <-> T; bars strictly on W)
TALK_LAYOUT = {
    "A": [
        (243.61, 250.90, "W", "amy_bg"),
        (250.90, 254.15, "T", "amy_bg"),
        (256.46, 260.03, "T", "field"),
        (260.03, 272.12, "W", "field"),
        (285.85, 293.26, "W", "field"),
    ],
    "B": [
        (56.55, 61.40, "W", "sharon_bg"),
        (73.81, 80.80, "W", "field"),
        (80.80, 84.72, "T", "field"),
        (97.76, 107.74, "W", "field"),
        (107.74, 110.72, "T", "field"),
        (125.12, 133.40, "W", "field"),
        (136.44, 141.61, "W", "field"),
    ],
    "C": [
        (389.56, 393.02, "W", "oprah_bg"),
        (409.98, 413.71, "T", "field"),
        (422.57, 430.70, "T", "field"),
        (430.70, 442.44, "W", "field"),
    ],
}

# HyperFrames moving key-point bars (every bar sits strictly inside a W shot)
BARS = {
    "A": [
        dict(id="G1", topic="AMY SCHUMER", parts=[["Lost 30 Lb On Ozempic", "30 pounds fast"], ["Couldn't Lift Her Head", "couldn't lift"]], a=-0.1, b=1.4),
        dict(id="G2", topic="REAL RESULTS", parts=[["Switched To Zepbound", "switched to Zepbound"], ["Far Fewer Side Effects", "far fewer"]], a=-0.1, b=1.6),
        dict(id="G3", topic="ACTION STEP", parts=[["Switch To Zepbound", "Switch to Zepbound"], ["Start On A Low Dose", "low dose"]], a=-0.1, b=1.4),
    ],
    "B": [
        dict(id="G1", topic="THE REAL CAUSE", parts=[["100% Avoidable", "100%"], ["Reduce Your Dose Early", "reduced her dose"]], a=-0.1, b=1.0),
        dict(id="G2", topic="ZEPBOUND DOSE", parts=[["2.5 mg Or Less", "you should be taking"], ["All You Need For Abs", "2.5 milligrams"]], a=-0.1, b=1.8),
        dict(id="G3", topic="THE RULE", parts=[["Lift Weights & Eat Protein", "lift weights"], ["Under 2.5 mg Per Week", "less than"]], a=-0.1, b=2.4),
    ],
    "C": [
        dict(id="G1", topic="MAINTENANCE DOSE", parts=[["1.5 mg Per Week", "1.5 mg"], ["Zero Side Effects", "zero side effects"]], a=-0.1, b=1.0),
    ],
}

BG_CLIPS = {
    "amy_bg": str(RO24 / "round3/clips/amy_insert.mp4"),
    "sharon_bg": str(RO24 / "round3/clips/sharon_insert.mp4"),
    "oprah_bg": str(RO24 / "round3/clips/oprah_insert.mp4"),
}


def D(S):
    d = WORK / "build" / S
    d.mkdir(parents=True, exist_ok=True)
    return d


def fr(t):
    return int(round(t * FPS))


def cmd_audio(S):
    d = D(S)
    w = wave.open(str(WORK / "master_audio.wav"))
    assert w.getframerate() == SR and w.getnchannels() == 2
    seg, off = [], 0.0
    parts, raw = [], []
    for i, (a, b) in enumerate(SEG[S]):
        n0 = int(round(a * SR))
        n = int(round((b - a) * SR))
        w.setpos(n0)
        x = np.frombuffer(w.readframes(n), "<i2").astype(np.float32).reshape(-1, 2) / 32768.0
        raw.append(x.copy())
        k_in = int((0.015 if i == 0 else 0.005) * SR)
        k_out = int((0.040 if i == len(SEG[S]) - 1 else 0.005) * SR)
        x[:k_in] *= np.linspace(0, 1, k_in, dtype=np.float32)[:, None]
        x[-k_out:] *= np.linspace(1, 0, k_out, dtype=np.float32)[:, None]
        parts.append(x)
        dur = n / SR
        seg.append(dict(a=a, b=b, o0=round(off, 6), o1=round(off + dur, 6)))
        off += dur
    w.close()
    for fname, xs in (("audio.wav", parts), ("his_mix.wav", raw)):
        o = wave.open(str(d / fname), "w")
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
        o.writeframes((np.clip(np.concatenate(xs), -1, 1) * 32767).astype("<i2").tobytes())
        o.close()
    joins = [round(s["o0"], 4) for i, s in enumerate(seg) if i > 0]
    T = dict(seg=seg, total=round(off, 4), frames=fr(off), joins=joins)
    json.dump(T, open(d / "timeline.json", "w"), indent=1)
    print(f"{S}: {off:.2f}s ({fr(off)} frames), joins={joins}", flush=True)


def out2film(seg, o):
    for s in seg:
        if s["o0"] - 1e-6 <= o < s["o1"]:
            return s["a"] + (o - s["o0"])
    return seg[-1]["b"] - 1e-4


def parse_tokens(S):
    fixed, brk, glue = [], set(), set()
    for pi, part in enumerate(TEXT[S].split(" | ")):
        for m in re.finditer(r"(\S*?\{[^}]*\}\S*|\S+)", part):
            tok = m.group(1)
            if tok == "/":
                brk.add((pi, len([f_ for f_ in fixed if f_[2] == pi])))
                continue
            if tok == "+":
                glue.add((pi, len([f_ for f_ in fixed if f_[2] == pi])))
                continue
            mm = re.match(r"^(.*?)\{(.*)\}(.*)$", tok)
            if mm:
                shown = (mm.group(1) + mm.group(3)).replace("_", " ")
                spoken = mm.group(2)
            else:
                shown, spoken = tok, tok
            fixed.append((shown, spoken, pi))
    return fixed, brk, glue


def cap_lines(txt, size=86, maxw=960):
    f = ImageFont.truetype(ARIAL, size)
    dr = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    if dr.textlength(txt, font=f) <= maxw:
        return [txt]
    ws = txt.split()
    best = None
    for k in range(1, len(ws)):
        a, b = " ".join(ws[:k]), " ".join(ws[k:])
        m = max(dr.textlength(a, font=f), dr.textlength(b, font=f))
        if best is None or m < best[0]:
            best = (m, [a, b])
    assert best[0] <= 1040, f"caption too wide: {txt}"
    return best[1]


def cmd_words(S):
    import torch, torchaudio, scipy.signal as ss
    d = D(S)
    T = json.load(open(d / "timeline.json"))
    w = wave.open(str(d / "his_mix.wav"))
    x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32).reshape(-1, 2).mean(1) / 32768.0
    w.close()
    a16 = ss.resample_poly(x, 16000, SR).astype(np.float32)
    bundle = torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H
    model = bundle.get_model().eval()
    L = {c: i for i, c in enumerate(bundle.get_labels())}
    toks, brk, glue = parse_tokens(S)
    spans = [(s["o0"], s["o1"]) for s in T["seg"]]
    assert len(spans) == len(TEXT[S].split(" | ")), (S, len(spans), len(TEXT[S].split(" | ")))
    out = []
    for pi, (t0, t1) in enumerate(spans):
        ws = [t for t in toks if t[2] == pi]
        seg16 = torch.from_numpy(a16[int(t0 * 16000):int(t1 * 16000)]).unsqueeze(0)
        ids, owner = [], []
        for k, (_, spoken, _) in enumerate(ws):
            n = re.sub(r"[^A-Z' ]", "", re.sub(r"[-]", " ", spoken).upper()).strip()
            for ch in n.replace(" ", "|"):
                ids.append(L[ch]); owner.append(k)
            ids.append(L["|"]); owner.append(-1)
        ids, owner = ids[:-1], owner[:-1]
        with torch.inference_mode():
            em, _ = model(seg16)
            em = torch.log_softmax(em, -1)
        ali, sc = torchaudio.functional.forced_align(em, torch.tensor([ids], dtype=torch.int32), blank=0)
        msp = torchaudio.functional.merge_tokens(ali[0], sc[0].exp())
        ratio = seg16.shape[1] / em.shape[1] / 16000.0
        per = {}
        for ti, sp in enumerate(msp):
            k = owner[ti]
            if k < 0: continue
            a, b = t0 + sp.start * ratio, t0 + sp.end * ratio
            per.setdefault(k, [a, b, []])
            per[k][1] = b
            per[k][2].append(float(sp.score))
        for k, (shown, _, _) in enumerate(ws):
            assert k in per, (S, pi, k, shown)
            out.append(dict(
                w=shown, t=round(per[k][0], 3), e=round(per[k][1], 3), p=pi,
                score=round(float(np.mean(per[k][2])), 2),
                brk=((pi, k) in brk), glue=((pi, k) in glue),
            ))
    for i in range(1, len(out)):
        if out[i]["t"] < out[i - 1]["t"] + 0.02:
            out[i]["t"] = round(out[i - 1]["t"] + 0.02, 3)
        out[i]["e"] = max(out[i]["e"], out[i]["t"] + 0.05)
    json.dump(out, open(d / "words.json", "w"), indent=0)
    low = [f"{o['w']}@{o['t']:.2f}({o['score']})" for o in out if o["score"] < 0.30]
    print(f"{S}: {len(out)} words aligned; low-conf: {' '.join(low[:10]) or 'none'}", flush=True)
    build_cues(S)


def build_cues(S):
    d = D(S)
    words = json.load(open(d / "words.json"))
    T = json.load(open(d / "timeline.json"))
    cuts = []
    if (d / "shots.json").exists():
        shs = json.load(open(d / "shots.json"))
        cuts = [s["f0"] / FPS for s in shs[1:]]
    cues, cur = [], []
    for w in words:
        if cur and (w["brk"] or w["p"] != cur[-1]["p"] or w["t"] - cur[-1]["e"] > 0.65):
            cues.append(list(cur)); cur.clear()
        elif cur and any(cur[-1]["e"] - 0.02 <= c <= w["t"] + 0.05 for c in cuts + T["joins"]):
            cues.append(list(cur)); cur.clear()
        cur.append(w)
    if cur:
        cues.append(list(cur))
    res = []
    for i, c in enumerate(cues):
        a = max(0.0, c[0]["t"] - 0.03)
        e = c[-1]["e"] + 0.25
        if i + 1 < len(cues):
            e = min(e, cues[i + 1][0]["t"] - 0.03)
        for j in T["joins"] + cuts:
            if a + 0.15 < j < e:
                e = j
        e = min(e, T["total"] - 0.02)
        if res and res[-1]["b"] > a:
            res[-1]["b"] = round(a, 3)
        txt = " ".join(x["w"] for x in c)
        if i == 0 or re.search(r"[.!?]$", cues[i - 1][-1]["w"]):
            txt = txt[0].upper() + txt[1:]
        res.append(dict(a=round(a, 3), b=round(max(e, a + 0.18), 3), text=txt, lines=cap_lines(txt)))
    json.dump(res, open(d / "cues.json", "w"), indent=0)
    print(f"{S}: {len(res)} cues ({sum(len(r['lines'])==2 for r in res)} two-line)", flush=True)


def cmd_plan(S):
    d = D(S)
    T = json.load(open(d / "timeline.json"))
    seg = T["seg"]; N = T["frames"]
    edl = json.load(open(R5 / "edl_r5.json"))["items"]
    meta_cache = {}

    def edl_at(f_film):
        for it in edl:
            if it["o0"] <= f_film < it["o1"]:
                return it
        return edl[-1]

    def cover_at(ft):
        for c in COVERS[S]:
            if c["a"] - 1e-4 <= ft < c["b"] - 1e-4:
                return c
        return None

    def talk_at(ft):
        for a, b, fr_, bg_ in TALK_LAYOUT[S]:
            if a - 1e-4 <= ft < b + 1e-4:
                return fr_, bg_
        return "W", "field"

    rows, cur = [], None
    for i in range(N):
        o = (i + 0.5) / FPS
        ft = out2film(seg, o)
        ff = int(round(ft * FPS))
        cv = cover_at(ft)
        if cv is not None:
            key = ("cover", cv["id"])
            item = dict(kind="cover", cid=cv["id"], cover=cv)
            val = cv["t"] + (ft - cv["a"])
        else:
            it = edl_at(ff)
            assert it["kind"] == "shot", (S, i, ft, ff, it)
            fr_, bg_ = talk_at(ft)
            key = ("talk", it["key"], fr_, bg_, sum(o >= j for j in T["joins"]))
            item = dict(kind="talk", plate=it["key"], framing=fr_, bg=bg_, piece=it["piece"])
            if it["key"] not in meta_cache:
                meta_cache[it["key"]] = json.load(open(it["key"] + ".json"))["f0"]
            val = it["src0"] - meta_cache[it["key"]] + (ff - it["o0"])
        if cur is None or cur["key"] != key:
            cur = dict(key=key, f0=i, vals=[], **item)
            rows.append(cur)
        cur["vals"].append(val)

    shots = []
    for k, r in enumerate(rows):
        sh = {kk: vv for kk, vv in r.items() if kk != "key"}
        sh["idx"] = k
        sh["f1"] = r["f0"] + len(r["vals"])
        if sh["kind"] == "talk":
            sh["kframes"] = [int(v) for v in r["vals"]]
            del sh["vals"]
        else:
            sh["raw"] = [round(float(v), 4) for v in r["vals"]]
            del sh["vals"]
        shots.append(sh)

    json.dump(shots, open(d / "shots.json", "w"))
    off_p = sum(s["f1"] - s["f0"] for s in shots if s["kind"] != "talk")
    print(f"{S}: {len(shots)} shots, off-presenter={off_p/N*100:.1f}%", flush=True)
    for sh in shots:
        a, b = sh["f0"] / FPS, sh["f1"] / FPS
        info = f"{sh['cid']}" if sh["kind"] == "cover" else f"{pathlib.Path(sh['plate']).name} {sh['framing']} bg={sh['bg']}"
        print(f"  #{sh['idx']:2d} {sh['kind']:5s} {a:5.2f}-{b:5.2f} ({b-a:5.2f}s) {info}")
    build_cues(S)


def find_phrase(words, phrase, after=0.0):
    nz = lambda s: re.sub(r"[^a-z0-9$%]", "", s.lower())
    want = [nz(x) for x in phrase.split()]
    for i in range(len(words) - len(want) + 1):
        if words[i]["t"] >= after and all(nz(words[i + j]["w"]) == want[j] for j in range(len(want))):
            return i
    raise ValueError(f"phrase not found: {phrase!r}")


_ORIG_LT_BOX = B.lower_third_default_box


def _shifted_lt_box(w, h, lines=1):
    x0, y, x1, bh = _ORIG_LT_BOX(w, h, lines)
    return x0, y + 72, x1, bh


def cmd_gfx(S):
    import vertical as V, hfbuild as Hf
    V.B.lower_third_default_box = _shifted_lt_box

    d = D(S)
    words = json.load(open(d / "words.json"))
    T = json.load(open(d / "timeline.json"))
    shots = json.load(open(d / "shots.json"))
    man = []
    (d / "hf").mkdir(parents=True, exist_ok=True)
    for b in BARS[S]:
        ts = []
        for _, ph in b["parts"]:
            ts.append(words[find_phrase(words, ph, ts[-1] if ts else 0.0)]["t"])
        a = round(ts[0] + b["a"], 3)
        sh = next(s for s in shots if s["f0"] / FPS <= ts[0] < s["f1"] / FPS)
        assert sh["kind"] == "talk" and sh["framing"] == "W", (S, b["id"], "bar not on W talk shot!", sh["idx"], sh.get("framing"))
        a = max(a, round(sh["f0"] / FPS + 0.05, 3))
        end_lim = min(ts[-1] + b["b"], sh["f1"] / FPS - 0.08, T["total"] - 0.12)
        c = dict(id=b["id"], topic=b["topic"], parts=[[l, round(t, 3)] for (l, _), t in zip(b["parts"], ts)], a=a, b=round(end_lim, 3), drift=-4)
        scenes, meta = V.lt_scenes(c)
        assert meta["lines"] <= 2, (S, b["id"], "wraps to", meta["lines"])
        assert meta["box"][1] >= 1128 and meta["box"][3] <= 1380, meta
        movs = []
        for tpl, cfg, assets in scenes:
            pd = Hf.make_scene(tpl, cfg, d / "hf/proj", assets)
            mov = str(d / "hf" / f"{cfg['id']}.mov")
            stamp = mov + ".cfg"
            sig = hashlib.sha256((json.dumps(cfg, sort_keys=True) + open(tpl).read()).encode()).hexdigest()
            if not (os.path.exists(mov) and os.path.exists(stamp) and open(stamp).read() == sig):
                Hf.lint_check(pd)
                Hf.render(pd, mov)
                open(stamp, "w").write(sig)
            movs.append(mov)
        man.append(dict(id=c["id"], kind="glass", a=c["a"], b=c["b"], mov=movs[0], mask=movs[1], band=meta["band"], box=meta["box"], topic=c["topic"], parts=c["parts"]))
        print(f"{S} {c['id']}: {c['a']:.2f}-{c['b']:.2f}s {c['parts']} box={meta['box']}", flush=True)
    json.dump(man, open(d / "hf/manifest.json", "w"), indent=1)


def draw_band(bg, eyebrow, lines):
    dr = ImageDraw.Draw(bg)
    fe = B.font(34)
    size = 88
    while max(B.text_w(l, B.font(size)) for l in lines) > W - 2 * 64:
        size -= 2
    fh = B.font(size)
    dr.rounded_rectangle((64, 50, 71, 86), 3, fill=B.CYAN)
    x = 88
    for ch in eyebrow:
        dr.text((x, 44), ch, font=fe, fill=B.CYAN)
        x += B.text_w(ch, fe) + 4
    y = 86
    for line in lines:
        dr.text((64, y), line, font=fh, fill=B.WHITE)
        y += 96
    dr.line((0, DROP - 1, W, DROP - 1), fill=B.GLASS_LINE, width=2)
    return size


def cap_png(lines, top=CAP_TOP, size=86):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f = ImageFont.truetype(ARIAL, size)
    y = top
    for s in lines:
        w = dr.textlength(s, font=f)
        x = (W - w) / 2
        dr.text((x + 3, y + 3), s, font=f, fill=(0, 0, 0, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255))
        dr.text((x, y), s, font=f, fill=(255, 255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255))
        y += int(size * 1.12)
    return im


def over_box(frame, rgba, box):
    x0, y0, x1, y1 = box
    a = rgba[y0:y1, x0:x1, 3:4].astype(np.float32) / 255.0
    frame[y0:y1, x0:x1] = (frame[y0:y1, x0:x1].astype(np.float32) * (1 - a) + rgba[y0:y1, x0:x1, :3].astype(np.float32) * a + 0.5).astype(np.uint8)


class Seq:
    def __init__(self, path, vf, wh, rate=FPS):
        self.path, self.vf, self.wh, self.rate = str(path), vf, wh, rate
        self.p = None; self.n = None; self.last = None

    def open(self, n):
        self.close()
        self.p = subprocess.Popen(
            [FF, "-nostdin", "-v", "error", "-ss", f"{max(0, (n - 0.3) / self.rate):.4f}", "-i", self.path,
             "-vf", self.vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            stdout=subprocess.PIPE
        )
        self.n = n

    def close(self):
        if self.p:
            self.p.kill(); self.p.stdout.close(); self.p.wait(); self.p = None

    def get(self, n):
        if self.last is not None and n == self.n - 1:
            return self.last
        if self.p is None or n < self.n or n > self.n + 90:
            self.open(n)
        size = self.wh[0] * self.wh[1] * 3
        while True:
            b = self.p.stdout.read(size)
            if len(b) < size:
                assert self.last is not None, (self.path, n)
                return self.last
            self.n += 1
            if self.n - 1 == n:
                self.last = np.frombuffer(b, np.uint8).reshape(self.wh[1], self.wh[0], 3)
                return self.last


def vert_affine(framing, top, cx):
    if framing == "W":
        k = 1.00
        hair_y = 68.0
    else:
        k = 1.24
        hair_y = 52.0
    oy = hair_y - top * k
    if oy + G.PH * k < PIC_H:
        k = max(k, (PIC_H - hair_y) / max(1.0, G.PH - top))
        oy = hair_y - top * k
    ox = W / 2.0 - cx * k
    ox = min(0.0, max(W - G.PW * k, ox))
    return k, ox, oy


def vert_visible(k, ox, oy):
    sx0, sy0 = max(0.0, ox), max(0.0, oy)
    sx1, sy1 = min(float(W), ox + G.PW * k), min(float(PIC_H), oy + G.PH * k)
    px0 = max(0, int(math.floor((sx0 - ox) / k)))
    py0 = max(0, int(math.floor((sy0 - oy) / k)))
    px1 = min(G.PW, int(math.ceil((sx1 - ox) / k)))
    py1 = min(G.PH, int(math.ceil((sy1 - oy) / k)))
    px0 -= px0 % 2; py0 -= py0 % 2; px1 += px1 % 2; py1 += py1 % 2
    px1 = min(G.PW, px1); py1 = min(G.PH, py1)
    x = int(round(px0 * k + ox)); y = int(round(py0 * k + oy))
    w = int(round((px1 - px0) * k)); h = int(round((py1 - py0) * k))
    return (px0, py0, px1 - px0, py1 - py0), (x, y, w, h)


class VertPresenter:
    def __init__(self, plate, kframes, framing):
        meta = json.load(open(plate + ".json"))
        geo = {g[0]: g for g in meta["geo"]}
        k0, k1 = min(kframes), max(kframes) + 1
        top, cx = G.shot_head(geo, k0, k1)
        self.k, self.ox, self.oy = vert_affine(framing, top, cx)
        self.crop, self.rect = vert_visible(self.k, self.ox, self.oy)
        self.plate = plate
        self.p = None; self.cur = None; self.last = None

    def _open(self, kf):
        self.close()
        cx, cy, cw, ch = self.crop
        _, _, w, h = self.rect
        vf = f"crop={cw}:{ch}:{cx}:{cy},premultiply=inplace=1,scale={w}:{h}:flags=area"
        self.p = subprocess.Popen(
            [FF, "-nostdin", "-v", "error", "-ss", f"{max(0, (kf - 0.5) / FPS):.6f}", "-i", self.plate,
             "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgba64le", "-"],
            stdout=subprocess.PIPE
        )
        self.cur = kf

    def get(self, kf):
        if self.last is not None and kf == self.cur - 1:
            return self.last
        if self.p is None or kf < self.cur or kf > self.cur + 90:
            self._open(kf)
        _, _, w, h = self.rect
        nb = w * h * 8
        while True:
            raw = self.p.stdout.read(nb)
            if len(raw) < nb:
                assert self.last is not None, (self.plate, kf)
                return self.last
            self.cur += 1
            if self.cur - 1 == kf:
                a = np.frombuffer(raw, "<u2").reshape(h, w, 4).astype(np.float32) * (1.0 / 65535.0)
                Al = a[..., 3]
                F = a[..., :3] / np.maximum(Al, 1e-4)[..., None]
                F[Al < 2e-3] = 0
                self.last = (np.clip(F, 0, 1), Al)
                return self.last

    def close(self):
        if self.p:
            self.p.kill(); self.p.stdout.close(); self.p.wait(); self.p = None


def compose_vert(bg_f32, F, A, rect, k):
    x, y, w, h = rect
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(PIC_H, y + h)
    if X1 <= X0 or Y1 <= Y0:
        return bg_f32
    F = F[Y0 - y:Y1 - y, X0 - x:X1 - x]
    A = A[Y0 - y:Y1 - y, X0 - x:X1 - x]
    reg = bg_f32[Y0:Y1, X0:X1]
    Gr = G.grade(F, "warm")
    aa = A[..., None]
    out = Gr * aa + reg * (1 - aa)
    sig = max(1.5, G.WRAP_SIG_PLATE * k)
    inv = (1 - A).astype(np.float32)
    bb = cv2.GaussianBlur(np.ascontiguousarray(reg * inv[..., None]), (0, 0), sig)
    cover = cv2.GaussianBlur(inv, (0, 0), sig)[..., None]
    wm = G.WRAP * cover * aa
    out = out * (1 - wm) + bb / np.maximum(cover, 1e-3) * wm
    bg_f32[Y0:Y1, X0:X1] = np.clip(out, 0, 1)
    return bg_f32


class ShortBuilder:
    def __init__(self, S):
        self.S = S
        self.d = D(S)
        self.T = json.load(open(self.d / "timeline.json"))
        self.N = self.T["frames"]
        self.shots = json.load(open(self.d / "shots.json"))
        self.cues = json.load(open(self.d / "cues.json"))
        self.man = json.load(open(self.d / "hf/manifest.json")) if (self.d / "hf/manifest.json").exists() else []

        tsig = hashlib.sha256(json.dumps(TITLE[S]).encode()).hexdigest()[:10]
        kf = self.d / f"field_keys_{tsig}.npy"
        nk = int(self.N / FPS / 0.5) + 3
        if kf.exists() and np.load(kf, mmap_mode="r").shape[0] == nk:
            self.keys = np.load(kf)
        else:
            ks = []
            for k in range(nk):
                bg = B.field(k * 0.5, W, H).convert("RGB")
                draw_band(bg, *TITLE[S])
                ks.append(np.asarray(bg))
            self.keys = np.stack(ks)
            np.save(kf, self.keys)

        f = B.font(30); xy = (64, 1800)
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dd = ImageDraw.Draw(o)
        dd.text((xy[0] + 2, xy[1] + 2), "AbsByAI.com", font=f, fill=(0, 0, 0, 140))
        dd.text(xy, "AbsByAI.com", font=f, fill=(244, 250, 255, 170))
        self.wm = (np.asarray(o), (60, 1796, 400, 1850))

        (self.d / "cap").mkdir(exist_ok=True)
        self.caps = []
        for i, c in enumerate(self.cues):
            im = cap_png(c["lines"], CAP_TOP)
            p = self.d / f"cap/cue{i:03d}.png"
            im.save(p)
            bb = im.getbbox()
            if bb:
                self.caps.append(dict(f0=fr(c["a"]), f1=fr(c["b"]), arr=np.asarray(im), box=bb, png=str(p)))

        self.covers = {}
        self.bgclips = {}
        self.presenters = {}

    def shot_at(self, i):
        return next(sh for sh in self.shots if sh["f0"] <= i < sh["f1"])

    def _cover_seq(self, c):
        if c["id"] not in self.covers:
            bx, by, bw, bh = c["box"]
            pre = (c["pre"] + ",") if c.get("pre") else ""
            vf = f"{pre}fps={FPSS},scale={bw}:{bh}:flags=lanczos:in_color_matrix=bt709,format=rgb24"
            self.covers[c["id"]] = Seq(c["src"], vf, (bw, bh), FPS)
        return self.covers[c["id"]]

    def _bgclip_seq(self, bgname):
        if bgname not in self.bgclips:
            vf = f"fps={FPSS},scale={W}:{PIC_H}:force_original_aspect_ratio=increase:flags=bicubic:in_color_matrix=bt709,crop={W}:{PIC_H},gblur=sigma=18,format=rgb24"
            self.bgclips[bgname] = Seq(BG_CLIPS[bgname], vf, (W, PIC_H), FPS)
        return self.bgclips[bgname]

    def _presenter(self, sh):
        key = sh["idx"]
        if key not in self.presenters:
            for k in list(self.presenters):
                if k != key:
                    self.presenters.pop(k).close()
            self.presenters[key] = VertPresenter(sh["plate"], sh["kframes"], sh["framing"])
        return self.presenters[key]

    def frame(self, i, C=None, graphics=True):
        sh = self.shot_at(i)
        j = i - sh["f0"]
        u = i / FPS / 0.5
        k = int(u); wt = u - k
        fr_rgb = (self.keys[k].astype(np.float32) * (1 - wt) + self.keys[k + 1].astype(np.float32) * wt + 0.5).astype(np.uint8)
        hair_y = None
        if sh["kind"] == "cover":
            c = sh["cover"]
            bx, by, bw, bh = c["box"]
            img = self._cover_seq(c).get(int(np.floor(sh["raw"][j] * FPS + 0.25)))
            fr_rgb[by:by + bh, bx:bx + bw] = img
            if c.get("border"):
                fr_rgb[by - 2:by, bx:bx + bw] = (99, 176, 224)
                fr_rgb[by + bh:by + bh + 2, bx:bx + bw] = (99, 176, 224)
        else:
            bg_f32 = fr_rgb[DROP:].astype(np.float32) * (1.0 / 255.0)
            if sh["bg"] != "field":
                bseq = self._bgclip_seq(sh["bg"])
                bimg = bseq.get((j + 60) % 360).astype(np.float32) * (1.0 / 255.0)
                bimg = G.tint(bimg * 0.42, 0.55)
                bg_f32 = bg_f32 * 0.35 + bimg * 0.65
            pr = self._presenter(sh)
            F, Al = pr.get(sh["kframes"][j])
            top_bg = bg_f32[:300].copy()
            bg_f32 = compose_vert(bg_f32, F, Al, pr.rect, pr.k)
            dd = (np.abs(bg_f32[:300] - top_bg).max(-1) > 14.0 / 255.0).sum(1) >= 3
            if dd.any():
                hair_y = int(np.argmax(dd))
            fr_rgb[DROP:] = (bg_f32 * 255.0 + 0.5).astype(np.uint8)

        if graphics:
            if C is not None:
                fr_rgb = np.ascontiguousarray(C.apply(fr_rgb, i))
            wm, wbox = self.wm
            over_box(fr_rgb, wm, wbox)
            for c in self.caps:
                if c["f0"] <= i < c["f1"]:
                    over_box(fr_rgb, c["arr"], c["box"])
        return fr_rgb, sh, hair_y

    def close(self):
        for seq in list(self.covers.values()) + list(self.bgclips.values()) + list(self.presenters.values()):
            seq.close()


def cmd_proof(S):
    import composite as Cm
    sb = ShortBuilder(S)
    C = Cm.Compositor(sb.man, wh=(W, H)) if sb.man else None
    (sb.d / "proof").mkdir(exist_ok=True)
    want = []
    for sh in sb.shots:
        n = sh["f1"] - sh["f0"]
        want += [(sh["f0"] + 2, f"#{sh['idx']} in"), (sh["f0"] + n // 2, f"#{sh['idx']} mid"), (sh["f1"] - 3, f"#{sh['idx']} out")]
    for m in sb.man:
        want.append((fr(m["b"] - 0.5), m["id"]))
    tiles = []
    hair_min = 9999
    for i, lab in sorted(set(want)):
        i = min(max(i, 0), sb.N - 1)
        f, sh, hy = sb.frame(i, C, graphics=True)
        if hy is not None:
            hair_min = min(hair_min, hy)
        im = Image.fromarray(f).resize((360, 640), Image.LANCZOS)
        dr = ImageDraw.Draw(im)
        dr.rectangle((0, 0, 260, 22), fill=(0, 0, 0))
        info = sh.get("framing", sh.get("cid", ""))
        dr.text((4, 3), f"{lab} {i/FPS:.2f}s {info} hy={hy}", fill=(255, 255, 0))
        tiles.append(im)
    sb.close()
    cols = 6
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (360 * cols, 640 * rows), (10, 10, 10))
    for k, im in enumerate(tiles):
        sheet.paste(im, ((k % cols) * 360, (k // cols) * 640))
    out = sb.d / "proof/proof_all.jpg"
    sheet.save(out, quality=85)
    print(f"{S}: proof saved ({len(tiles)} frames, min_hair_y={hair_min}px below title band)", flush=True)


def cmd_render(S):
    import composite as Cm
    t0 = time.time()
    sb = ShortBuilder(S)
    C = Cm.Compositor(sb.man, wh=(W, H)) if sb.man else None
    out = str(sb.d / f"{NAME[S]}.mp4")
    clean = str(sb.d / "source_picture.mp4")

    def enc(path, extra):
        return subprocess.Popen(
            [FF, "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
             "-framerate", FPSS, "-i", "-"] + extra + [
                "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                "-c:v", "libx264", "-preset", "medium",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-movflags", "+faststart", path
            ], stdin=subprocess.PIPE
        )

    e1 = enc(out, ["-i", str(sb.d / "audio.wav"), "-map", "0:v", "-map", "1:a", "-c:a", "aac_at", "-b:a", "320k", "-crf", "16"])
    e2 = enc(clean, ["-crf", "20"])
    hair_log = []
    for i in range(sb.N):
        f_clean, sh, hy = sb.frame(i, None, graphics=False)
        if hy is not None:
            hair_log.append((i, hy, sh["framing"]))
        e2.stdin.write(f_clean.tobytes())
        f_fin = f_clean.copy()
        if C is not None:
            f_fin = np.ascontiguousarray(C.apply(f_fin, i))
        wm, wbox = sb.wm
        over_box(f_fin, wm, wbox)
        for c in sb.caps:
            if c["f0"] <= i < c["f1"]:
                over_box(f_fin, c["arr"], c["box"])
        e1.stdin.write(f_fin.tobytes())
        if i % 300 == 0:
            print(f"{S}: {i}/{sb.N} ({i/max(0.1, time.time()-t0):.1f} fps)", flush=True)
    for e in (e1, e2):
        e.stdin.close()
        assert e.wait() == 0
    sb.close()
    min_hy = min((x[1] for x in hair_log), default=None)
    json.dump(dict(frames=sb.N, hair_samples=len(hair_log), min_hair_px=min_hy), open(sb.d / "render_meta.json", "w"), indent=1)
    print(f"{S}: RENDER DONE in {time.time()-t0:.1f}s -> {out} (min_hair={min_hy}px)", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    targets = sys.argv[2:] or ["A", "B", "C"]
    if cmd in ("gfx", "proof", "render"):
        import softblue_titlecheck as TC
        for s_ in targets:
            TC.check(draw_band, TITLE[s_], s_)
    for s_ in targets:
        globals()["cmd_" + cmd](s_)
