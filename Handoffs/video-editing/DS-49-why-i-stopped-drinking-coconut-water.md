**SFC.** Task name: `Coconut Water SFC R1`.

# DS-49: "Why I Stopped Drinking Coconut Water", first cut from raw footage

**Dedicated short · 10/15 shoot · FINALIZED.** Added 2026-10-16 at Dan's request. Read `00-RULES.md` first.

## Source (10/15 shoot, called the 10/17 shoot in the planning docs)
Folder: `/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/`
Read `Docs/SHOOT_1015_FOOTAGE_REPORT.md` first (roll map, measurements, editor warnings). Format: Sony FX30 4K 29.97p **S-Cinetone** (grade as Rec.709). The lav is on the **left channel only**; use `pick_lav.py`'s map. **The lav flat-tops at -0.49 dBFS on loud words**: listen to emphatic lines and prefer a clean take. Every roll has a sidecar beside it (`roll_sidecar.py show`): full transcript, takes, contact sheet.
Scripts: the editing copy with every cue is the shoot doc `1gt8Fi_wUaNaksa8sAdMoBvcdlBhZLek82EpBr-leq-0`; what Dan read is Teleprompter 3 - Outside By The Pool `1yc2xg1sG4lTncvcAmkA17SN-JZnQSsbB9Q-fpEbXotg`.

## This video
Rolls: **C1758 2:32 to the end, C1759 0:00 to 1:42**.
Set: Pool, **portrait roll** (rotation -90, decodes 2160x3840; do not add a transpose), shirtless, hard afternoon sun. **Outdoor video: round 1 shows Dan colour, audio and crop options** (VIDEO-RULES, 2026-10-14). The lav hangs on a cord in the centre of his chest in every take.
Deliverable: 1080x1920, 45 to 66 s, J2 captions, Soft Blue Light HyperFrames graphics. A dedicated short: nothing is derived from it. Cover images are a separate setup task.

- B-roll on this shoot: the pool demos and equipment (C1732 to C1754, listed in the report). Clip library first for anything else.
- B-roll not filmed yet: the coconut water bottle and the electrolyte powder (prop shots).

## Starter prompts
**Claude (Opus 5.5, high):**
> Read `Handoffs/video-editing/00-RULES.md`, then execute `Handoffs/video-editing/DS-49-why-i-stopped-drinking-coconut-water.md`: cut "Why I Stopped Drinking Coconut Water" from 10/15 roll C1758-C1759 with /shorts. Best take of every line, every gate, independent audit, deliver, send me the review copy, update the master list.

**Codex (GPT-6 Sol, high):**
> Read `Handoffs/video-editing/00-RULES.md` (Codex column + environment table), then execute `Handoffs/video-editing/DS-49-why-i-stopped-drinking-coconut-water.md` with `$long-form-content-edit` for take selection/audio/colour and `.claude/skills/shorts/SKILL.md` for vertical finishing. Deliver, send Dan the review copy, update `00-MASTER.md`.

## R2 finalized (2026-10-29)

Dan: "Finalize it". Exact R2 master SHA-256 `40e0c4d5a2fd4f6daa8a31124b87da0e705120eff76045ef20eb30fc89d342b0` (50.617 s) is final: colour V, voice B, crop 1; 0:10 card with the 1 L bottle photo in the top third; replacement treadmill clip (Pexels 6454301). Scripted only: no off-the-cuff take was filmed.
Package: `Short-form video content/Coconut Water - DS-49/` (identical backup on the Extreme drive). Approval: `DS-49-R2-approval.json`. Work: `/Volumes/Extreme/_edit_work/DS-49/round2/`. Independent review SHIP; gate 2.6.2 raw FAIL on four known rows only.
Setup handoff: `Handoffs/handoff-20261029-ds49-coconut-water-setup.md`. Edit slot released, VLC copies and review pages removed. No further edit authorized.
