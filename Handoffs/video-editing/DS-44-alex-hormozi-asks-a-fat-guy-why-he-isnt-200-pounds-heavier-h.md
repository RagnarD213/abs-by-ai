**SFC.** Task name: `Hormozi Fat Guy SFC R1`.

# DS-44: "Alex Hormozi Asks A Fat Guy Why He Isn't 200 Pounds Heavier. He's Right.", first cut from raw footage

**Dedicated short · 10/15 shoot · UPLOADED.** Added 2026-10-16 at Dan's request. Read `00-RULES.md` first.

## Source (10/15 shoot, called the 10/17 shoot in the planning docs)
Folder: `/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/`
Read `Docs/SHOOT_1015_FOOTAGE_REPORT.md` first (roll map, measurements, editor warnings). Format: Sony FX30 4K 29.97p **S-Cinetone** (grade as Rec.709). The lav is on the **left channel only**; use `pick_lav.py`'s map. **The lav flat-tops at -0.49 dBFS on loud words**: listen to emphatic lines and prefer a clean take. Every roll has a sidecar beside it (`roll_sidecar.py show`): full transcript, takes, contact sheet.
Scripts: the editing copy with every cue is the shoot doc `1gt8Fi_wUaNaksa8sAdMoBvcdlBhZLek82EpBr-leq-0`; what Dan read is Teleprompter 2 - Green Screen `1KvL0_IilRCxlofnY5luTfRvjiseGGpGGXU4sAsjbgzQ`.

## This video
Rolls: **C1730 scripted 37:31, off the cuff 38:38**.
Set: Green screen, **portrait roll** (rotation -90, decodes 2160x3840; do not add a transpose). A laptop edge sits at the bottom of the frame: crop above it. Dan's eyes drop to the laptop while he watches the clip.
Deliverable: 1080x1920, 45 to 66 s, J2 captions, Soft Blue Light HyperFrames graphics. A dedicated short: nothing is derived from it. Cover images are a separate setup task.

- B-roll on this shoot: the pool demos and equipment (C1732 to C1754, listed in the report). Clip library first for anything else.
- B-roll not filmed yet: stepping on the scale.
- Two takes of the reaction exist: the teleprompter script and an off-the-cuff take. Build from the scripted take; put the off-the-cuff take on the round 1 page as the alternative. The clip plays first, with nothing before it (memory `reaction-shorts-clip-first`); clip and times: `10-17 Shoot - Reaction Clips` doc `1BcRpzDQYNCssROEvg10Z9cOL2AtdvBdyqHwvxxwHtQA`.
- **Off-the-cuff version: its own handoff** `Handoffs/handoff-20261023-ds44-hormozi-off-the-cuff-take.md` (DS-44B, C1730 2325.0-2391.0), written before the both-versions rule; the scripted R2 is finalized.

## Starter prompts
**Claude (Opus 5.5, high):**
> Read `Handoffs/video-editing/00-RULES.md`, then execute `Handoffs/video-editing/DS-44-alex-hormozi-asks-a-fat-guy-why-he-isnt-200-pounds-heavier-h.md`: cut "Alex Hormozi Asks A Fat Guy Why He Isn't 200 Pounds Heavier. He's Right." from 10/15 roll C1730 with /shorts. Best take of every line, every gate, independent audit, deliver, send me the review copy, update the master list.

**Codex (GPT-6 Sol, high):**
> Read `Handoffs/video-editing/00-RULES.md` (Codex column + environment table), then execute `Handoffs/video-editing/DS-44-alex-hormozi-asks-a-fat-guy-why-he-isnt-200-pounds-heavier-h.md` with `$long-form-content-edit` for take selection/audio/colour and `.claude/skills/shorts/SKILL.md` for vertical finishing. Deliver, send Dan the review copy, update `00-MASTER.md`.
