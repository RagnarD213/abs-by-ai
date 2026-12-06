#!/usr/bin/env python3
"""Generate the 15 Codex subscription source plates for SL-29 Celebrity Ozempic Shorts (5 per Short).
Uses Dan's ChatGPT subscription via .claude/skills/_shared/codex-image.sh (--model gpt-6.2-sol --effort high, $0 API).
"""
import concurrent.futures
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup")
SRC = W / "sources"
LOGS = W / "logs"
PROMPTS = W / "prompts"
for d in (SRC, LOGS, PROMPTS):
    d.mkdir(parents=True, exist_ok=True)

REF = W / "refs/dan_ref_222.jpg"
CODEX_SH = ROOT / ".claude/skills/_shared/codex-image.sh"

ID_CORE = (
    "Use the attached REAL photo only as the identity reference for Dan: recognizably the same "
    "Asian man in his early forties, same short black hairstyle, familiar face, facial structure, "
    "proportions, and thin silver chain necklace. Lean and shredded, not bulky, same build and size "
    "as the reference. Photorealistic high-resolution photography, sharp focus, natural skin texture, "
    "directional studio/natural light. No cartoon, no illustration, no CGI look. "
    "STRICTLY NO text, letters, numbers, words, logos, labels, watermarks, or website marks anywhere "
    "(including on any pen, bottle, laptop, or background). Coherent natural hands with five fingers. "
    "Keep complete head and hair comfortably inside the frame with generous margins."
)

CUTOUT_BG = (
    "Isolate the subject cleanly against a completely plain, uniform, solid flat neutral light-gray "
    "studio seamless backdrop (#d8dde6) with zero background clutter, zero shadows on the backdrop, "
    "and razor-sharp edges around his hair, shoulders, and arms for clean foreground extraction."
)

ITEMS = [
    # ================= SHORT 1: Why Amy Schumer Quit Ozempic For Zepbound =================
    (
        "S1_A_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan. {ID_CORE} {CUTOUT_BG} "
        "Shirtless, lean and shredded with sharp natural abs, framed from mid-abdomen up, angled slightly right "
        "and looking UPWARD and to the right as if watching someone speak above him on screen. "
        "Big expressive shocked and cringing 'ooh, that sounds awful' reaction: wide eyes, raised eyebrows, "
        "mouth slightly open in disbelief, both hands raised near chest height with palms slightly forward. "
        "No hands covering his face or abs.",
    ),
    (
        "S1_B_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan. {ID_CORE} {CUTOUT_BG} "
        "Wearing a fitted matte black athletic tank top showing lean muscular shoulders and arms (no logos), "
        "framed from the waist up, angled slightly left looking UPWARD and to the left toward a screen above him. "
        "Confident knowing 'pay attention to this' reaction: raised eyebrows, slight knowing smirk, "
        "pointing his right index finger clearly upward toward the top-left corner while keeping his face completely unobstructed.",
    ),
    (
        "S1_Cbg",
        False,
        "Create a dramatic vertical 9:16 photorealistic background plate with NO people, NO hands, and NO text, letters, logos, or labels anywhere. "
        "Split atmospheric studio environment: on the left side, a dimly lit moody reddish-amber bedroom nightstand with a plain unbranded white "
        "injection pen resting beside a glass of water; transitioning seamlessly on the right side into a bright, energetic sunlit modern fitness "
        "gym with dark matte dumbbells and warm golden rim light. Shallow depth of field so a foreground person will pop sharply. "
        "Keep the top 30% darker and clean for a headline added later.",
    ),
    (
        "S1_D",
        True,
        f"Create a vertical 9:16 photorealistic YouTube Shorts / Instagram Reel cover IMAGE PLATE (not a graphic). {ID_CORE} "
        "Split same-person visual story in one crisp vertical photograph. "
        "LEFT HALF (muted cool-blue dim bedroom lighting): Dan sitting hunched slightly on the edge of a bed in a plain gray t-shirt, "
        "looking pale, exhausted, and miserable with nausea, one hand resting on his forehead, a plain unbranded white injection pen on the nightstand beside him. "
        "RIGHT HALF (bright sunlit modern room): lean, shredded, healthy tanned shirtless Dan with sharp six-pack abs and dark loose athletic shorts, "
        "smiling confidently with a closed-mouth smile, holding a plain unbranded white injection pen cleanly at chest height. "
        "Keep both heads between y=18% and y=38% (plenty of headroom above for 3:4 crop), torsos and abs between y=38% and y=66%, "
        "and keep the bottom 32% darker/clean for a big 3-line bottom title added later.",
    ),
    (
        "S1_E_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan with a laptop. {ID_CORE} {CUTOUT_BG} "
        "Wearing a fitted matte black athletic tank top (no logo), framed chest-up leaning slightly forward behind an open plain silver laptop "
        "(no brand logo on lid, low enough that his chest and face are completely clear). "
        "Shocked, stunned reaction looking slightly upward-right past the screen: wide eyes, mouth open in disbelief, "
        "one hand raised slightly off the desk in a 'wait what?!' gesture.",
    ),
    # ================= SHORT 2: How To Avoid Ozempic Face On Weight-Loss Meds =================
    (
        "S2_A_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan. {ID_CORE} {CUTOUT_BG} "
        "Shirtless, lean and shredded with sharp natural abs, framed from mid-abdomen up, angled slightly right "
        "and looking UPWARD toward someone above him. "
        "Dramatic horrified jaw-drop reaction: wide eyes, eyebrows pulled up in shock, mouth open in disbelief, "
        "one hand lightly touching the side of his own jawline/cheek in an 'oh no, look at her face' gesture while keeping his whole face clearly visible.",
    ),
    (
        "S2_B_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan. {ID_CORE} {CUTOUT_BG} "
        "Wearing a fitted matte black athletic tank top showing lean muscular arms and shoulders (no logo), "
        "framed from waist up, angled slightly left looking UPWARD toward the top-left. "
        "Serious, urgent warning expression with furrowed brow, holding one index finger up clearly in a 'don't make this mistake' gesture, face unobstructed.",
    ),
    (
        "S2_Cbg",
        False,
        "Create a dramatic vertical 9:16 photorealistic background plate with NO people, NO hands, and NO text, letters, logos, or labels anywhere. "
        "High-contrast modern athletic lifestyle background: a clean dark-stone kitchen and home-gym edge bathed in dramatic crisp blue-white and warm amber rim light, "
        "showing a sliced grilled steak and eggs high-protein plate on the left counter, matte black dumbbells on a rack on the right, "
        "and a small plain unbranded white injection pen resting cleanly in soft bokeh. Keep the top 30% clean and dark for a headline added later.",
    ),
    (
        "S2_D",
        True,
        f"Create a vertical 9:16 photorealistic YouTube Shorts / Instagram Reel cover IMAGE PLATE (not a graphic). {ID_CORE} "
        "Two versions of the same man standing side by side in a bright modern bathroom with glass shower and daylight (same-person split). "
        "LEFT version (centered x=28%): gaunt, frail, hollowed-out Dan with sunken cheeks, tired eyes, loose sagging dull skin, thin bony shoulders, "
        "looking 10 years older and weak in baggy dark shorts, holding a plain unbranded white injection pen. "
        "RIGHT version (centered x=72%): lean and shredded healthy tanned Dan, not bulky, same build as reference, vibrant healthy full face, "
        "sharp defined six-pack abs, confident closed-mouth smile, dark loose athletic shorts, holding a matte black dumbbell in one hand and the same plain unbranded white pen in the other. "
        "Keep both heads between y=18% and y=38%, abs cleanly between y=42% and y=66%, and keep the bottom 32% cleanly darkened/uncluttered for a huge 3-line bottom headline added later.",
    ),
    (
        "S2_E_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan with a laptop. {ID_CORE} {CUTOUT_BG} "
        "Wearing a fitted matte black athletic tank top (no logo), framed chest-up leaning over an open plain silver laptop "
        "(no logo on lid, positioned low so chest and face are unobstructed). "
        "Intense stunned 'are you seeing this?' reaction looking slightly up and forward, eyebrows raised high, mouth slightly open, one hand raised in disbelief.",
    ),
    # ================= SHORT 3: Why Stopping Ozempic Brings The Weight Back =================
    (
        "S3_A_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan. {ID_CORE} {CUTOUT_BG} "
        "Shirtless, lean and shredded with sharp natural abs, framed from mid-abdomen up, angled slightly right "
        "looking UPWARD toward someone speaking above him. "
        "Animated 'listen closely, told you so' reaction: wide alert eyes, raised eyebrows, emphatic open expression, "
        "pointing his right index finger straight upward toward the top-right while keeping his face and abs completely unobstructed.",
    ),
    (
        "S3_B_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan. {ID_CORE} {CUTOUT_BG} "
        "Wearing a fitted matte black athletic tank top showing lean muscular shoulders and arms (no logo), "
        "framed from waist up, angled slightly left looking UPWARD toward the top-left. "
        "Skeptical knowing head-tilt expression with raised eyebrows and both hands turned slightly palms-up in a 'here is why it happens' gesture.",
    ),
    (
        "S3_Cbg",
        False,
        "Create a dramatic vertical 9:16 photorealistic background plate with NO people, NO hands, and NO text, letters, numbers, logos, or labels anywhere. "
        "Sleek dark moody studio bathroom and fitness backdrop: on the left side in soft focus, a modern glass bathroom weight scale bathed in a dramatic warning red rim glow; "
        "on the right side in crisp cool-cyan light, a clean marble counter with a tiny plain unbranded white injection pen and matte dumbbells softly blurred behind it. "
        "Keep the top 30% dark and uncluttered for a headline added later.",
    ),
    (
        "S3_D",
        True,
        f"Create a vertical 9:16 photorealistic YouTube Shorts / Instagram Reel cover IMAGE PLATE (not a graphic). {ID_CORE} "
        "Split same-person visual contrast in one crisp vertical photograph. "
        "LEFT HALF (dim cool-red moody bathroom lighting): visibly heavier, softer, bloated version of Dan with noticeable belly fat (no pinching or grabbing fat), "
        "standing barefoot on a plain blank bathroom scale (zero digits or text on display), looking down with a frustrated disappointed expression in dark loose shorts. "
        "RIGHT HALF (bright sunlit crisp modern bathroom): lean, shredded, tanned Dan with razor-sharp six-pack abs and dark loose athletic shorts, "
        "relaxed confident closed-mouth smile, holding a tiny plain unbranded white injection pen effortlessly between two fingers at chest height. "
        "Keep both heads between y=18% and y=38%, torsos/abs cleanly between y=40% and y=66%, and keep the bottom 32% clean/darkened for a huge 3-line bottom headline added later.",
    ),
    (
        "S3_E_dan",
        True,
        f"Create a square 1:1 photorealistic studio foreground reaction cutout photo of Dan with a laptop. {ID_CORE} {CUTOUT_BG} "
        "Wearing a fitted matte black athletic tank top (no logo), framed chest-up leaning forward behind an open plain silver laptop "
        "(no logo on lid, low enough that face and shoulders are fully visible). "
        "Shocked realization expression looking slightly upward-right: wide eyes, eyebrows up, mouth open in an 'oof, yep!' reaction, one hand raised in disbelief.",
    ),
]


def run_one(item):
    key, use_ref, prompt = item
    out = SRC / f"{key}.png"
    if out.exists() and out.stat().st_size > 10_000:
        print(f"SKIP existing {key}", flush=True)
        return {"key": key, "status": "skipped", "file": str(out)}
    pf = PROMPTS / f"{key}.txt"
    pf.write_text(prompt + "\n")
    cmd = [
        str(CODEX_SH),
        "--prompt-file",
        str(pf),
        "--out",
        str(out),
        "--model",
        "gpt-6.2-sol",
        "--effort",
        "high",
    ]
    if use_ref:
        cmd += ["--image", str(REF)]
    log_path = LOGS / f"{key}.log"
    res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    log_path.write_text((res.stdout or "") + "\n--- STDERR ---\n" + (res.stderr or ""))
    ok = res.returncode == 0 and out.exists() and out.stat().st_size > 10_000
    print(f"{'OK' if ok else 'FAIL'} {key} rc={res.returncode} stdout={res.stdout.strip()[:120]}", flush=True)
    return {"key": key, "ok": ok, "rc": res.returncode, "file": str(out), "stdout": res.stdout.strip()}


def main():
    print(f"Generating {len(ITEMS)} Codex images (gpt-6.2-sol high, $0 API) into {SRC}...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        results = list(ex.map(run_one, ITEMS))
    (W / "codex_gen_results.json").write_text(json.dumps(results, indent=2) + "\n")
    ok_cnt = sum(1 for r in results if r.get("ok") or r.get("status") == "skipped")
    print(f"Done: {ok_cnt}/{len(ITEMS)} succeeded.", flush=True)
    if ok_cnt != len(ITEMS):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
