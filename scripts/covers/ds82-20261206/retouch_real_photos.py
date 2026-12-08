#!/usr/bin/env python3
"""Photorealistically retouch and color-grade Dan's 3 real Oct 23 gym exercise photos for DS-82 R2 covers.
Uses Codex subscription via .claude/skills/_shared/codex-image.sh (--model gpt-6.2-sol --effort high, $0 API).
"""
import concurrent.futures
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "Media/ds82-setup-20261206"
SRC = W / "sources"
OUT = W / "retouched"
LOGS = W / "logs"
PROMPTS = W / "prompts"
for d in (OUT, LOGS, PROMPTS):
    d.mkdir(parents=True, exist_ok=True)

CODEX_SH = ROOT / ".claude/skills/_shared/codex-image.sh"

RETOUCH_CORE = (
    "Photorealistically retouch and color-grade the attached REAL gym photograph of Dan. "
    "Keep the EXACT same person (Dan's exact real face, hair, expression, proportions, clothing, black tank top, "
    "olive-green shorts, knee sleeve, shoes, and exact gym machine/pose). Do NOT add fake bulk or change his identity. "
    "UPGRADE 1 - MORE RIPPED DEFINITION: Sharpen and deepen natural muscle separation, striation, and vascularity "
    "across his shoulders, delts, biceps, triceps, forearms, quads, calves, and visible legs so he looks noticeably "
    "leaner, harder, and more shredded in crisp magazine-quality focus (remove any motion softness). "
    "UPGRADE 2 - RICH DRAMATIC COLOR CORRECTION: Eliminate the flat greenish fluorescent gym color cast completely. "
    "Give his skin a rich, healthy, warm golden-bronze athletic tan with crisp directional overhead rim highlights "
    "and deep clean muscle shadows. Deepen the gym background and floor into moody, rich dark charcoal/slate shadows "
    "with cinematic contrast so Dan and the machine pop off the frame like a Men's Health editorial shoot. "
    "STRICTLY NO text, letters, numbers, logos, labels, or watermarks added anywhere."
)

ITEMS = [
    (
        "R2_legpress",
        SRC / "real_legpress_close.png",
        f"{RETOUCH_CORE} "
        "Keep the exact 3:2 horizontal composition of Dan actively pressing the heavy 45-degree leg press machine. "
        "Make his quads, calves, delts, biceps, triceps, and forearms visibly super-ripped and vascular with rich warm "
        "golden skin tone and crisp specular sweat highlights. Cleanly remove the other gym-goer in the light-blue shirt "
        "on the adjacent machine in the upper-right background, replacing that background area naturally with softly "
        "blurred dark gym racks/equipment so Dan is the sole focal point. Keep all 45-lb plates dark matte iron."
    ),
    (
        "R2_glutebridge",
        SRC / "real_glutebridge.png",
        f"{RETOUCH_CORE} "
        "Keep the exact wide horizontal composition of Dan at the top peak squeeze of the glute bridge / hip-thrust machine. "
        "Sharpen all motion blur on his face, jawline, hand, quads, calves, glutes, shoulder, and arm so he looks ultra-sharp, "
        "lean, shredded, and intensely focused. Remove the small pink bottle cap on the floor near his shoe. "
        "Enrich the warm golden skin tones and deepen the background gym wall and orange/black equipment into rich cinematic "
        "moody contrast so his physique and the hip-thrust movement pop cleanly."
    ),
    (
        "R2_hamcurl",
        SRC / "real_hamcurl.png",
        f"{RETOUCH_CORE} "
        "Keep the exact wide horizontal composition of Dan curling on the red-padded lying hamstring curl machine. "
        "Make his shoulders, delts, biceps, triceps, forearms, and visible legs/hamstrings look noticeably more ripped, "
        "defined, and vascular with crisp athletic sweat highlights and warm golden-bronze skin tone. "
        "Make the red vinyl pads a rich, deep, glossy crimson red and deepen the dark rubber gym floor and background "
        "equipment into moody, clean, high-contrast studio-like depth so Dan pops dramatically."
    ),
]


def run_one(item):
    key, ref_img, prompt = item
    out = OUT / f"{key}.png"
    pf = PROMPTS / f"{key}.txt"
    pf.write_text(prompt + "\n")
    cmd = [
        str(CODEX_SH),
        "--prompt-file", str(pf),
        "--out", str(out),
        "--model", "gpt-6.2-sol",
        "--effort", "high",
        "--image", str(ref_img),
    ]
    res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    (LOGS / f"{key}.log").write_text((res.stdout or "") + "\n--- STDERR ---\n" + (res.stderr or ""))
    ok = res.returncode == 0 and out.exists() and out.stat().st_size > 10_000
    print(f"{'OK' if ok else 'FAIL'} {key} rc={res.returncode} stdout={res.stdout.strip()[:120]}", flush=True)
    return {"key": key, "ok": ok, "file": str(out)}


def main():
    print(f"Retouching {len(ITEMS)} real gym photos (gpt-6.2-sol high, $0 API)...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        results = list(ex.map(run_one, ITEMS))
    (W / "retouch_results.json").write_text(json.dumps(results, indent=2) + "\n")
    if not all(r["ok"] for r in results):
        raise SystemExit(1)
    print("ALL_3_RETOUCHED_OK", flush=True)


if __name__ == "__main__":
    main()
