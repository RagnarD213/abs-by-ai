# RO-17: "3 Healthy Foods That Made Me Fat", first cut from raw footage

**Organic long-form · 9/23 shoot · UPLOADED.** Added 2026-09-24 at Dan's request. Read `00-RULES.md` first.

## Source (9/23 shoot)
Folder: `/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/`
Read `Docs/SHOOT_923_FOOTAGE_REPORT.md` first. Format: Sony FX30 4K 29.97p **S-Cinetone** (grade as Rec.709, never the 8/28 log LUT); one dual-mono lav, use `pick_lav.py`'s map. Footage is dark and soft; dereverb above 55 ms EDT per the chain. Glasses reflection and visible lav clip are known.
Scripts: teleprompter doc `1qt47J2sWcdLXIQYQ055dooKPad8cOJrFMsYhj0VWrIQ` (what Dan read) and scripts + b-roll doc `1tTPTksuG_YwifjMWohtmXpelrjTFdo8KzjfxyuVvxq4` (cues). Dan-edited long-form text: `Docs/SCRIPTS_923_SHOOT_LONGFORM_DAN_EDITED_20260921.md`.

## This video
Roll: **C1713**. C1711, C1712 are prompter false starts.

Deliverable: 16:9 master + SRT to the approved organic standard (Zeeshan's ab wheel videos; C1652 R4 bar). `[FILM]` b-roll cues and cold opens were not filmed: fill from archive/stock, never fake Dan.

## September 25 Phase 2 pilot

Read `Handoffs/handoff-20260924-edit-queue-phase2-ro17-production-pilot.md` and follow its two-stage production requirements. The first queue launch must present one early batch of exact moving source previews, continue the edit with labelled placeholders, write `DRAFT-DELIVERY.json`, and exit. Do not generate unapproved AI motion or start the independent final review in stage one. Keep the global queue pause in place and do not upload or publish this video.

The C1713 roll sidecar is now available beside the source. It identifies a restarted opening around 54.8 seconds and a wrap-up retake around 645.7 seconds. Verify the footage and speech before choosing takes. The spoken Chipotle protein-cup price is about $7, while the written script says $4; any on-screen price must follow the accepted spoken cut or be omitted. The roll is talking footage, so source footage for the planned food demonstrations still needs selection and Dan's approval.

Preflight on September 25: all 70 queue, approval-page and placeholder tests passed when the four test files ran in separate processes. The full QC corpus finished 101/102 as expected. Its one mismatch is the intentionally retained `ds17-r4-final-approved` audio artifact check, documented in that corpus entry as an approved outdoor-lav exception that must stay visible. This is unrelated to RO-17; do not claim a corpus PASS or change any gate threshold. Run every current gate on RO-17's own final file.

## Starter prompts
**Claude (Opus 5.5, high):**
> Read `Handoffs/video-editing/00-RULES.md`, then execute `Handoffs/video-editing/RO-17-3-healthy-foods-that-made-me-fat.md`: cut "3 Healthy Foods That Made Me Fat" from 9/23 roll C1713 with /longform-edit. Best take of every line, every gate, independent audit, deliver, send me the review copy, update the master list.

**Codex (GPT-6 Astra, high):**
> Read `Handoffs/video-editing/00-RULES.md` (Codex column + environment table), then execute `Handoffs/video-editing/RO-17-3-healthy-foods-that-made-me-fat.md` with `$long-form-content-edit`. Deliver, send Dan the review copy, update `00-MASTER.md`.
