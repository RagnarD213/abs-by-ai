# DS-30: "Self-Driving Car (short)", first cut from raw footage

**Dedicated shorts · 9/23 shoot · FINALIZED.** Added 2026-09-24 at Dan's request. Read `00-RULES.md` first.

## Source (9/23 shoot)
Folder: `/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/`
Read `Docs/SHOOT_923_FOOTAGE_REPORT.md` first. Format: Sony FX30 4K 29.97p **S-Cinetone** (grade as Rec.709, never the 8/28 log LUT); one dual-mono lav, use `pick_lav.py`'s map. Footage is dark and soft; dereverb above 55 ms EDT per the chain. Glasses reflection and visible lav clip are known.
Scripts: teleprompter doc `1qt47J2sWcdLXIQYQ055dooKPad8cOJrFMsYhj0VWrIQ` (what Dan read) and scripts + b-roll doc `1tTPTksuG_YwifjMWohtmXpelrjTFdo8KzjfxyuVvxq4` (cues). Dan-edited long-form text: `Docs/SCRIPTS_923_SHOOT_LONGFORM_DAN_EDITED_20260921.md`.

## This video
Roll: **C1720**. Model 3 vs Camry cost lines and look-away lines are intended ad-libs; use his final takes.

Deliverable: 1080x1920, 45-66 s, J2 captions. No cover image (a separate Codex task, Dan 2026-09-25). **Portrait roll**: stored 3840x2160 rotation -90, decodes to 2160x3840; do not add a transpose. No alternate hook takes except Wispr Flow.

## Starter prompts
**Claude (Opus 5.5, high):**
> Read `Handoffs/video-editing/00-RULES.md`, then execute `Handoffs/video-editing/DS-30-self-driving-car-short.md`: cut "Self-Driving Car (short)" from 9/23 roll C1720 with /shorts. Best take of every line, every gate, independent audit, deliver, send me the review copy, update the master list.

**Codex (GPT-6 Astra, high):**
> Read `Handoffs/video-editing/00-RULES.md` (Codex column + environment table), then execute `Handoffs/video-editing/DS-30-self-driving-car-short.md` with `$long-form-content-edit`. Deliver, send Dan the review copy, update `00-MASTER.md`.

## FINALIZED 2026-11-16 (Dan)

Dan: "All right, let's keep color C and voice V1. Proceed to setup if there is nothing else left to do here. Give me a handoff or setup, actually. For Codex"

- Approved master: `Short-form video content/Self-Driving Car - DS-30/Self-Driving Car SFC R1 - complete Short.mp4`, SHA-256 `31dcb750b089c33e01622da845c9bf15281a932b6132e3cb10f66f6f957dc4fc`, 61.96 s, 1080x1920. Colour C, voice V1 (both already in the file; no rebuild).
- Record: `APPROVAL.json` in the delivery folder. Setup (Codex): `Handoffs/handoff-20261116-ds30-self-driving-car-setup.md`.
