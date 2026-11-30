CONTENT · organic dedicated Short (SFC) · DS-29 · Editor: Gemini

# DS-29: "Robot Lawn Mower" (dedicated Short, first cut from raw footage)

Task name `Robot Lawn Mower SFC R1`. **Rewritten for Gemini 2026-11-30.** Replaces the Claude and Codex versions (history in git).

## For Gemini

- **Dan starts you in the Antigravity app on the M6**, project folder open, Gemini 4 Neon High. You are the one editor; where a rule says "Claude" or "Codex" as editor, that is you. No Claude, Codex or paid API. Start no other handoff.
- The drives are on the M2. Do footage work there over `ssh m2` (project folder `/Users/danielrose/Projects/Claude/Projects/Abs By AI`). If its copy of this file is older than the M6 copy, the M6 copy wins.
- First prove you can read the footage, run `Media/video_edit/bin/ffmpeg`, `python3` and `~/.npm-global/bin/hyperframes`, view frames and serve a page. If not, stop and say what is missing. Never describe work you did not do.
- Read in full: `AGENTS.md`, `GEMINI.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `Handoffs/video-editing/00-RULES.md`, `.claude/skills/shorts/SKILL.md`, `.claude/skills/ad-edit/SKILL.md` Steps 0.4 to 4, `Docs/SHOOT_923_FOOTAGE_REPORT.md`. Memory is in `Docs/memory/`.
- Do not attach videos over 15 MB or more than 5 images in one turn. Write Python to a file.
- Before rendering: read `AI_COORDINATION.md` for another owner, run `editroute.py pick DS-29 --kind SFC --round 1`, `editcap.py acquire DS-29`, `renderq.py workdir DS-29 --need 15`, `queue.py set DS-29 in_progress --by Gemini --editor Gemini`, and add one 3-line board entry.

## Source (raw footage is read-only)

- **Talking take:** `/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/C1720.MP4` (sidecars beside it). Sony FX30 4K 29.97 **S-Cinetone**: grade as Rec.709, never the 8/28 log LUT. **Portrait roll** (stored 3840x2160, rotation -90): it decodes to 2160x3840, do not add a transpose. One dual-mono lav, use `pick_lav.py`'s map. Dark and soft; dereverb only above the chain's 55 ms threshold. Glasses reflection and a visible lav clip are known.
- **Scripts:** teleprompter doc `1qt47J2sWcdLXIQYQ055dooKPad8cOJrFMsYhj0VWrIQ`; script and B-roll cues `1tTPTksuG_YwifjMWohtmXpelrjTFdo8KzjfxyuVvxq4`.
- **Dan's real mower footage (use it, no label; keep the Mammotion badge).** Portrait originals for 9:16, in `/Volumes/Expansion/_edit_work/RO-18/round3-plan/assets/` on the Seagate: `mower-IMG_1006-open-lawn.MOV` (best; close passes 0-6 s and 16-24 s), `mower-IMG_1005-dock-exit.MOV` (leaves dock 0-9 s; glare after about 10 s), `mower-IMG_1009-landscape-main.MOV` (close passes, stripes, deer about 148-185 s). They are HLG HDR: tone-map to SDR with the recipe in `/Volumes/Expansion/_edit_work/RO-18/round3-plan/decisions.json`, grade to sit with Dan's talking shots, and check the rendered result. IMG_1007/1008 are not usable.
- Library copies (16:9 crops, B0726 to B0729) are in `/Volumes/Extreme/_asset_library_stage/Abs By AI - Video Asset Library/03 B-Roll - Real Footage/dan-filmed/`.

## Deliverable and checks

- 1080x1920, 45-66 s. Best take of every line, tight, no naked jump cuts. J2 word-timed captions, Soft Blue Light graphics with real motion. Use Dan's final numbers ($100-$200 a visit, about $3,000 a year), not the script's. No cover image.
- **Match the other 9/23 Shorts.** "AI Job" (DS-32) is cut from the same roll by Codex and its R2 uses a brighter warm vivid colour and voice A; "Wispr Flow" (DS-26) R2 uses colour B. Read their build recipes (read-only), compare side by side for colour, voice, framing, graphics and pacing, and fix any gap before Dan sees yours. Offer colour and level-matched voice choices.
- If narration for any line is missing, stop and tell Dan. Never ship a silent or music-only substitute.
- Run `deliver/gate.py` (dedicated short) on the exact file; a check that did not run is a fail; never change a gate. Then a fresh Antigravity subagent audits without your notes.
- Deliver per `00-RULES.md` section 4, verify SHA-256 on any Seagate copy, serve a 1080p review page with `review_server.py`, and confirm it opens on the M6.
- `queue.py set DS-29 delivered --by Gemini --review-url <link>` (this notifies Dan), `editcap.py release DS-29 --review`, push only your own text files with `safe-push.sh`. No upload or scheduling.

## Starter prompt (paste into Antigravity)

```text
Robot Lawn Mower SFC R1. Read and execute Handoffs/video-editing/DS-29-robot-lawn-mower-short.md exactly. Do the whole edit yourself on the M2 (ssh m2), finish at the review page and report to me.
```
