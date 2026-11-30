# DS-26: "Wispr Flow (short)", first cut from raw footage

**Dedicated Short · 9/23 shoot.** Added 2026-09-24 at Dan's request. Read `00-RULES.md` first. The original phone recording was located and verified for R1.

## Source (9/23 shoot)
Folder: `/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/`
Read `Docs/SHOOT_923_FOOTAGE_REPORT.md` first. Format: Sony FX30 4K 29.97p **S-Cinetone** (grade as Rec.709, never the 8/28 log LUT); one dual-mono lav, use `pick_lav.py`'s map. Footage is dark and soft; dereverb above 55 ms EDT per the chain. Glasses reflection and visible lav clip are known.
Scripts: teleprompter doc `1qt47J2sWcdLXIQYQ055dooKPad8cOJrFMsYhj0VWrIQ` (what Dan read) and scripts + b-roll doc `1tTPTksuG_YwifjMWohtmXpelrjTFdo8KzjfxyuVvxq4` (cues). Dan-edited long-form text: `Docs/SCRIPTS_923_SHOOT_LONGFORM_DAN_EDITED_20260921.md`.

## This video
Roll: **C1719**. Alternate hooks on the roll. Use the original Wispr Flow phone recording identified in the November 17 update below.

Deliverable: 1080x1920, 45-66 s, J2 captions. No cover image (a separate Codex task, Dan 2026-09-25). **Portrait roll**: stored 3840x2160 rotation -90, decodes to 2160x3840; do not add a transpose. No alternate hook takes except Wispr Flow.

## Starter prompts
**Claude (Opus 5.5, high):**
> Read `Handoffs/video-editing/00-RULES.md`, then execute `Handoffs/video-editing/DS-26-wispr-flow-short.md`: cut "Wispr Flow (short)" from 9/23 roll C1719 with /shorts. Best take of every line, every gate, independent audit, deliver, send me the review copy, update the master list.

**Codex (GPT-6 Astra, high):**
> Read `Handoffs/video-editing/00-RULES.md` (Codex column + environment table), then execute `Handoffs/video-editing/DS-26-wispr-flow-short.md` with `$long-form-content-edit`. Deliver, send Dan the review copy, update `00-MASTER.md`.

## UPDATE 2026-11-17 (Dan): the demo footage already exists, you are unblocked
Dan: the Wispr Flow demo was used in the long-form "How To Make Time For Exercise & Nutrition: 6 Ways To Get 10+ Hours Back" (RO-18, 9/23 shoot, approved R4 2026-10-27). Both pieces are filed in the clip library (permanent IDs, never re-file):
- **B0730**: the Wispr Flow screen recording, iPhone 1320x2868, 60 fps, 44.6 s, no audio: ChatGPT open, the Wispr keyboard, tap the mic, the "Listening" waveform, then "I need you to make me a restaurant reservation at 7 pm." lands in the box. File: `/Volumes/Extreme/_asset_library_stage/Abs By AI - Video Asset Library/03 B-Roll - Real Footage/screen-recordings/B0730_wispr-flow-dictation-into-chatgpt-iphone_1320x2868_45s.mp4` (Drive id `1gbmpzoClNHL4bkKJZ8zTMlhMiLnZCnh0`, 23,644,718 bytes). Original: `/Volumes/Expansion/_edit_work/RO-18/round3-plan/assets/wispr-flow-screen-recording-20260923.mp4`. **Crop the top 190 px** (iPhone status bar and red recording dot). Real screen recording of Dan's phone, no label.
- **B0731**: Dan dictating to the phone, the C1719 take, 9x16, 14.6 s: `.../03 B-Roll - Real Footage/dan-filmed/B0731_dan-dictates-to-phone-wispr-flow-vertical-set_9x16_15s.mp4` (Drive id `1KBkqyNd5vMWbMJIDzHZwcnXvuj-mw3bG`). The recording is time-synced to the camera roll: **recording time = C1719 time minus 94.8 s**. That mic sounds thinner and brighter than the studio rolls: RO-18 used a corrective EQ (`/Volumes/Expansion/_edit_work/RO-18/round4/fit/c1719_eq.json`) and -4.3 dB; start from it.
- How RO-18 used them (placement, phone card, cut pieces, crop): `/Volumes/Expansion/_edit_work/RO-18/round3-plan/decisions.json` item 2 and `/Volumes/Expansion/_edit_work/RO-18/round4/NOTES-R4.md`. The ScreenFlow demo in the 9/23 report (started at C1719 1:14) is the same one. 
The short itself is still cut from the full C1719 roll (alternate hooks on it), 45-66 s, 1080x1920; put the demo in the frame as the proof beat on the line about installing Wispr Flow and talking instead of typing. Task name `Wispr Flow SFC R1`, Claude Opus 5.5 high. State is `ready`. 9/23 batch: this edit, DS-29 and DS-32 are the three that hold the 9/23 shoot on the Extreme drive.

## 2026-11-30 · Round 1

Codex built the 60.5-second 1080×1920 preview on the M2 from C1719 and the original B0730 phone recording. It uses the “too busy to get in shape” hook, the live six-to-seven correction and the original typed result. The review offers three colour choices and level-matched voice options. The defaults are Colour B and Gentle Bass from the approved Home Workouts Short, shot on the same roll.

[Round 1 review](http://127.0.0.1:9974/). The matching 1080p VLC copy is in `Videos to Review`. The independent visual audit cleared the preview for Dan’s creative review. The default voice differs from the automated tone target. The Reference Match audition meets that target. Dan’s approval and final delivery checks are still open. The M2 working record is `~/Projects/_edit_work/DS-26/round1/RESUME.md`.

## 2026-11-30 · Round 2

Dan chose Colour B and Gentle Bass. At his 0:27 note, the original phone recording now fills the frame. The camera take appears in a small lower-right inset through dictation and the real processing step. The original 7 p.m. message arrives around 0:35. The inset clears after the text appears. The 61.8-second export restores 1.3 seconds of real processing time. Offline checks matched the visible phone sequence to the original with no frame offset and verified the approved voice samples on either side of the pause.

[Round 2 review](http://127.0.0.1:9975/), especially 0:19–0:39. The independently checked 1080p preview is in `Videos to Review`. Exact feedback and verification are in `~/Projects/_edit_work/DS-26/round2/` on the M2.

## November 30, 2026 approval and setup

Dan watched and approved Round 2 and asked to continue setup in the same chat. The Edit Queue is finalized. The exact approved 61.8-second master and SRT were filed in `Short-form video content/Wispr Flow - DS-26/Final/` on the project drive, Extreme and Google Drive. Full Drive downloads matched both local SHA-256 checks.

- Master `Wispr Flow SFC R2 - 1080p.mp4` has SHA-256 `7fc8d2a8fcba1f4917843c1885da5590d80fa7d64205876834e4eb20c7774632` and Drive ID `1zrU2AtepfkUkP9-fy3y8IWlfGOXZuUJF`.
- Captions `Wispr Flow SFC R2.srt` have SHA-256 `c29cd6bef1590cd88212db185548d3e9a5c3dea64428119b38251812e1f2055d` and Drive ID `16-2Bs2c3ZmttCSmVH6VEqwiDtLzH6eCC`.
- Dan picked X4 and supplied **This App MAKES TIME To Work Out**. The revised [cover pair](http://127.0.0.1:10026/#X4) was checked in both platform layouts and the choice was recorded.
- **How I Use Wispr Flow To Make Time For Workouts** is scheduled for Tuesday, January 26, 2027 at 6:00 PM Central on YouTube, Instagram, Facebook and TikTok.

All four saved copies and their requested covers passed readback. The [setup receipt](../../Docs/DS26_SETUP_RECEIPT_20261130.md) records the schedules and release-day checks.
