#!/usr/bin/env python3
"""Generate 5 Codex subscription source plates for DS-82 ("The Only 3 Leg Exercises I Do Every Week").
Uses Dan's ChatGPT subscription via .claude/skills/_shared/codex-image.sh (--model gpt-6.2-sol --effort high, $0 API).
"""
import concurrent.futures
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "Media/ds82-setup-20261206"
SRC = W / "sources"
LOGS = W / "logs"
PROMPTS = W / "prompts"
for d in (SRC, LOGS, PROMPTS):
    d.mkdir(parents=True, exist_ok=True)

REF = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup/refs/dan_ref_222.jpg")
CODEX_SH = ROOT / ".claude/skills/_shared/codex-image.sh"

ID_CORE = (
    "Use the attached REAL photo only as the identity reference for Dan: recognizably the same "
    "Asian man in his early forties, same short black hairstyle, familiar face, facial structure, "
    "proportions, and thin silver chain necklace. Lean and shredded, not bulky, same build and size "
    "as the reference. Photorealistic high-resolution photography, sharp focus, natural skin texture, "
    "directional gym lighting. No cartoon, no illustration, no CGI look. "
    "STRICTLY NO text, letters, numbers, words, logos, labels, watermarks, or website marks anywhere. "
    "Coherent natural hands with five fingers. Keep complete head and hair comfortably inside the frame."
)

ITEMS = [
    (
        "C1_legpress_dark",
        True,
        f"Create a vertical 9:16 photorealistic cover image plate (not a graphic). {ID_CORE} "
        "Action gym photograph: shirtless lean shredded Dan wearing loose dark green athletic shorts, "
        "actively pressing a heavy 45-degree leg press machine loaded with black iron weight plates in a "
        "dramatic moody dark gym with crisp cool cyan-white rim lighting. His muscular defined quads, "
        "sharp six-pack abs, and focused determined face are all clearly visible from a strong three-quarter "
        "side-front angle. Leave the top 30% dark, clean, and uncluttered (blurred dark gym ceiling/backdrop) "
        "for a headline added later, and keep Dan's body, abs, and legs cleanly inside y=30% to y=86% so they "
        "stay completely visible in a centered 3:4 crop."
    ),
    (
        "C2_three_fingers_gym",
        True,
        f"Create a vertical 9:16 photorealistic cover image plate (not a graphic). {ID_CORE} "
        "Shirtless lean shredded Dan wearing loose black athletic shorts, standing upright in a sleek modern "
        "dark gym with subtle red accent LED lights and a heavy leg press machine softly blurred behind him. "
        "He looks straight into the camera with a warm confident smile, holding up THREE FINGERS cleanly "
        "(index, middle, ring finger clearly separated and anatomically natural) with his right hand at chest height, "
        "while his left hand points downward toward his defined muscular legs. Sharp six-pack abs clearly visible. "
        "Keep the top 32% dark and clean for a headline band added later; keep his head between y=34% and y=52%, "
        "his abs and torso between y=52% and y=80%, and full 3:4 grid safe."
    ),
    (
        "C3_gym_bg",
        False,
        "Create a dramatic vertical 9:16 photorealistic modern gym background plate with NO people, NO hands, "
        "and STRICTLY NO text, letters, numbers, logos, or watermarks anywhere. "
        "A high-contrast, cinematic fitness gym leg-training area showcasing a heavy 45-degree leg press machine "
        "loaded with matte black plates on the left, a glute bridge hip-thrust machine and red-padded lying hamstring "
        "curl machine softly blurred in the mid-ground on the right, with dramatic warm golden amber and cool steel-blue "
        "gym lighting, dark rubber gym floor, shallow depth of field so a foreground person composite pops sharply. "
        "Keep the top 30% clean and darker for a bold headline band added later."
    ),
    (
        "C4_stop_squats_story",
        True,
        f"Create a vertical 9:16 photorealistic cover image plate (not a graphic). {ID_CORE} "
        "Dynamic storytelling gym photograph: shirtless lean shredded Dan wearing loose olive-green athletic shorts "
        "standing in a well-lit modern gym beside a heavily loaded squat-rack barbell on the left. He makes a clear, "
        "expressive 'STOP / NO' flat-palm halt gesture with his left hand toward the heavy barbell with a firm "
        "skeptical brow, while gesturing with his right hand toward a sleek leg press machine illuminated behind him "
        "on the right. Sharp visible six-pack abs and athletic physique. Place Dan's head between y=14% and y=32%, "
        "torso and abs between y=32% and y=64%, and keep the bottom 30% clean dark-shadowed gym floor for a large "
        "bottom headline added later."
    ),
    (
        "C5_slate_bg",
        False,
        "Create a sleek vertical 9:16 dark architectural gym studio backdrop plate with NO people, NO hands, "
        "and STRICTLY NO text, letters, numbers, or logos anywhere. Deep matte charcoal-slate textured concrete "
        "and dark brushed steel with very subtle warm gold overhead rim glow along the upper-middle edges, clean "
        "dark top third for huge bold headline typography, and subtle dark vignette below for framing clean photo cards."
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
        "--prompt-file", str(pf),
        "--out", str(out),
        "--model", "gpt-6.2-sol",
        "--effort", "high",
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
