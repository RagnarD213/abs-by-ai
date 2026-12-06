#!/usr/bin/env python3
"""Generate 9 Codex video-matched foreground reaction stills for SL-29 Round 2 (3 per Short: R1, R2, R3).
Matches Dan's REAL video appearance (s1_talk.jpg / s1_02s.jpg: rectangular dark-rimmed glasses,
fitted black or white athletic tank top, natural flat video-camera lighting, ZERO studio sheen,
ZERO sticker outline) so every cover looks like a genuine paused screenshot straight out of the video.
"""
import concurrent.futures
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup/r2")
SRC = W / "sources"
LOGS = W / "logs"
PROMPTS = W / "prompts"
for d in (SRC, LOGS, PROMPTS):
    d.mkdir(parents=True, exist_ok=True)

REF_BLACK = W / "refs/dan_video_blacktank.jpg"
REF_WHITE = W / "refs/dan_video_whitetank.jpg"
CODEX_SH = ROOT / ".claude/skills/_shared/codex-image.sh"

VIDEO_REALISM = (
    "Create a 4:5 portrait photorealistic RAW VIDEO CAMERA STILL FRAME (like a paused 1080p green-screen "
    "YouTube Short frame, NOT a glossy studio thumbnail or fitness photoshoot). "
    "Use the attached REAL video frame ONLY as the exact identity, outfit, glasses, skin tone, and lighting reference for Dan: "
    "exact same Asian man in his early forties, exact same short black fade haircut, exact same dark rectangular glasses, "
    "natural everyday video-camera skin texture, soft even diffused indoor video lighting (NOT high-contrast glossy studio lighting, "
    "NOT oily skin, NOT overly sharpened HDR). Lean athletic build matching the reference frame. "
    "Framed from mid-torso/waist up with his lower torso reaching cleanly to the bottom edge of the frame, "
    "positioned against a completely plain, uniform, flat solid neutral gray green-screen studio backdrop (#c8cdd6) "
    "with zero background clutter so he can be keyed cleanly into a video with NO outline. "
    "STRICTLY NO text, letters, logos, labels, outlines, or watermarks anywhere. Coherent natural hands with five fingers."
)

ITEMS = [
    # ================= SHORT 1: Amy Schumer =================
    (
        "S1_R1",
        REF_BLACK,
        f"{VIDEO_REALISM} Wearing the exact plain matte black athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, looking UPWARD and to the right as if watching Amy Schumer talk above him in a reaction Short. "
        "Big natural shocked jaw-drop reaction: wide eyes behind his glasses, eyebrows raised high, mouth dropped open in genuine "
        "'whoa, that is brutal' disbelief, shoulders slightly pulled back. Natural unposed paused-video feel.",
    ),
    (
        "S1_R2",
        REF_WHITE,
        f"{VIDEO_REALISM} Wearing the exact plain white ribbed athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, looking UPWARD and to the right as if watching someone describe severe nausea above him in a reaction Short. "
        "Expressive cringing/wincing 'oof, that sounds awful' reaction: squinted wincing eyes behind glasses, tense grimacing mouth, "
        "one hand slightly raised near shoulder height palm-out in an instinctive recoil. Natural paused-video feel.",
    ),
    (
        "S1_R3",
        REF_BLACK,
        f"{VIDEO_REALISM} Wearing the exact plain matte black athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, looking UPWARD and to the right toward the clip above him. "
        "Genuine 'oh no, that's rough' disbelief reaction: eyebrows raised high behind glasses, wide concerned eyes, "
        "bringing his right hand up near his chin/lower cheek (keeping his glasses, eyes, and nose completely clear and visible). Natural paused-video feel.",
    ),
    # ================= SHORT 2: Sharon Osbourne =================
    (
        "S2_R1",
        REF_BLACK,
        f"{VIDEO_REALISM} Wearing the exact plain matte black athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, staring UPWARD and to the right at someone's gaunt face on screen above him. "
        "Dramatic alarmed jaw-drop reaction: eyes wide in shock behind glasses, eyebrows high, mouth open in stunned disbelief. "
        "Natural paused-video screenshot feel.",
    ),
    (
        "S2_R2",
        REF_BLACK,
        f"{VIDEO_REALISM} Wearing the exact plain matte black athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, looking UPWARD and to the right toward the clip above him. "
        "Concerned wincing expression reacting to Ozempic face: eyebrows furrowed, mouth slightly open in a cringe, "
        "one hand gently touching the side of his own jawline/cheek while keeping his glasses and face completely clear. Natural paused-video feel.",
    ),
    (
        "S2_R3",
        REF_WHITE,
        f"{VIDEO_REALISM} Wearing the exact plain white ribbed athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, looking UPWARD and to the right toward the clip above him. "
        "Serious disappointed head-shake reaction: deeply furrowed brow behind glasses, pressed/frowning lips, "
        "intense 'this was completely avoidable' expression, hands relaxed low. Natural paused-video feel.",
    ),
    # ================= SHORT 3: Oprah Winfrey =================
    (
        "S3_R1",
        REF_BLACK,
        f"{VIDEO_REALISM} Wearing the exact plain matte black athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, looking UPWARD and to the right toward Oprah speaking above him. "
        "Animated 'yep, listen to what she just said!' reaction: raised eyebrows, alert wide eyes behind glasses, "
        "mouth slightly open mid-reaction, pointing his right index finger clearly upward toward the top-right corner without blocking his face. Natural paused-video feel.",
    ),
    (
        "S3_R2",
        REF_BLACK,
        f"{VIDEO_REALISM} Wearing the exact plain matte black athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, looking UPWARD and to the right toward Oprah above him. "
        "Surprised 'whoa, 15 pounds back!' reaction: wide eyes, raised eyebrows behind glasses, mouth open in an animated 'oof!' reaction. "
        "Natural paused-video feel.",
    ),
    (
        "S3_R3",
        REF_WHITE,
        f"{VIDEO_REALISM} Wearing the exact plain white ribbed athletic tank top and dark rectangular glasses from the reference. "
        "Angled slightly right, looking UPWARD and to the right toward Oprah above him. "
        "Skeptical knowing listening reaction: head slightly tilted, one eyebrow raised higher behind his glasses, "
        "knowing tight-lipped half-smirk like 'yep, I knew that was coming.' Natural paused-video feel.",
    ),
]


def run_one(item):
    key, ref_img, prompt = item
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
        "--image",
        str(ref_img),
    ]
    res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    (LOGS / f"{key}.log").write_text((res.stdout or "") + "\n--- STDERR ---\n" + (res.stderr or ""))
    ok = res.returncode == 0 and out.exists() and out.stat().st_size > 10_000
    print(f"{'OK' if ok else 'FAIL'} {key} rc={res.returncode} stdout={res.stdout.strip()[:120]}", flush=True)
    return {"key": key, "ok": ok, "rc": res.returncode, "file": str(out)}


def main():
    print(f"Generating {len(ITEMS)} Codex Round 2 video-matched reactions (gpt-6.2-sol high, $0 API)...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        results = list(ex.map(run_one, ITEMS))
    (W / "codex_r2_results.json").write_text(json.dumps(results, indent=2) + "\n")
    ok_cnt = sum(1 for r in results if r.get("ok") or r.get("status") == "skipped")
    print(f"Done: {ok_cnt}/{len(ITEMS)} succeeded.", flush=True)
    if ok_cnt != len(ITEMS):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
