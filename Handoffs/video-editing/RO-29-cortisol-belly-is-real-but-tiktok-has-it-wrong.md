**LFC.** Task name: `Cortisol Belly LFC R1`.

# RO-29: "Cortisol Belly Is Real, But TikTok Has It Wrong", first cut from raw footage

**Organic long-form · 10/15 shoot · UPLOADED.** Added 2026-10-16 at Dan's request. Read `00-RULES.md` first.

## Source (10/15 shoot, called the 10/17 shoot in the planning docs)
Folder: `/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/`
Read `Docs/SHOOT_1015_FOOTAGE_REPORT.md` first (roll map, measurements, editor warnings). Format: Sony FX30 4K 29.97p **S-Cinetone** (grade as Rec.709). The lav is on the **left channel only**; use `pick_lav.py`'s map. **The lav flat-tops at -0.49 dBFS on loud words**: listen to emphatic lines and prefer a clean take. Every roll has a sidecar beside it (`roll_sidecar.py show`): full transcript, takes, contact sheet.
Scripts: the editing copy with every cue is the shoot doc `1gt8Fi_wUaNaksa8sAdMoBvcdlBhZLek82EpBr-leq-0`; what Dan read is Teleprompter 1 - Dark Green Backdrop `1esSBLZldEbmSikeESYaXWo6n4vq1h0Qm8AhqB7Mo8cs`.

## This video
Rolls: **C1772; recap retake C1773**.
Set: Studio, dark green backdrop with two cyan tubes and the desk, 16:9. Studio look and sound are the standard (no options round). Both glasses lenses carry a blue-white reflection.
Deliverable: 16:9 long-form, 1920x1080 or 4K per /longform-edit; round method (graphics, AI frames and first minute approved before the full render). Shorts come later from the approved film (`/shorts`), nothing else.

- B-roll on this shoot: the pool demos and equipment (C1732 to C1754, listed in the report). Clip library first for anything else.
- B-roll not filmed yet: the thermostat turned down to 63, heavy sets (gym).

## Starter prompts
**Claude (Opus 5.5, high):**
> Read `Handoffs/video-editing/00-RULES.md`, then execute `Handoffs/video-editing/RO-29-cortisol-belly-is-real-but-tiktok-has-it-wrong.md`: cut "Cortisol Belly Is Real, But TikTok Has It Wrong" from 10/15 roll C1772-C1773 with /longform-edit. Best take of every line, every gate, independent audit, deliver, send me the review copy, update the master list.

**Codex (GPT-6 Sol, high):**
> Read `Handoffs/video-editing/00-RULES.md` (Codex column + environment table), then execute `Handoffs/video-editing/RO-29-cortisol-belly-is-real-but-tiktok-has-it-wrong.md` with `$long-form-content-edit`. Deliver, send Dan the review copy, update `00-MASTER.md`.

## Release plan (Dan approved 2026-10-28)
- **Release:** Wed Jan 20, 2027 (January blitz), 9 AM America/Chicago on YouTube; dated calendar `Docs/LONGFORM_RELEASE_CALENDAR.md`.
- **Edit deadline:** Name a finish date by Dec 11; suggested finished and approved by Jan 6 so it can be set up before the slot.
- **Footage:** Studio dark-green backdrop (Oct 15), not kitchen.
- **Model:** Claude Opus 5.5, high effort, or Codex `gpt-6.1-sol`, high effort (the newest Sol; ignore older "GPT-6 Sol" wording in the prompts above). A video stays with the AI it starts on.
- **Edit cap:** run `python3 .claude/skills/_shared/editcap/editcap.py acquire <JOB>` before the first render; at most 5 edits at once.
