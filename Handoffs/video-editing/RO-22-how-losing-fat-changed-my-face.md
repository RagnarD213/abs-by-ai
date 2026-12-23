**LFC.** Task name: `Losing Fat Face LFC R1`.

# RO-22: "How Losing Fat Changed My Face", first cut from raw footage

**Organic long-form · 10/15 shoot · FINALIZED.** Added 2026-10-16 at Dan's request. Read `00-RULES.md` first.

## Source (10/15 shoot, called the 10/17 shoot in the planning docs)
Folder: `/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/`
Read `Docs/SHOOT_1015_FOOTAGE_REPORT.md` first (roll map, measurements, editor warnings). Format: Sony FX30 4K 29.97p **S-Cinetone** (grade as Rec.709). The lav is on the **left channel only**; use `pick_lav.py`'s map. **The lav flat-tops at -0.49 dBFS on loud words**: listen to emphatic lines and prefer a clean take. Every roll has a sidecar beside it (`roll_sidecar.py show`): full transcript, takes, contact sheet.
Scripts: the editing copy with every cue is the shoot doc `1gt8Fi_wUaNaksa8sAdMoBvcdlBhZLek82EpBr-leq-0`; what Dan read is Teleprompter 2 - Green Screen `1KvL0_IilRCxlofnY5luTfRvjiseGGpGGXU4sAsjbgzQ`.

## This video
Rolls: **C1725; Clavicular reaction pieces C1730 0:07 to about 2:25 (portrait)**.
Set: Green screen, 16:9. Key it; the screen falls off left to right (0.43 to 0.55) with creases low in the frame, so use a garbage matte.
Deliverable: 16:9 long-form, 1920x1080 or 4K per /longform-edit; round method (graphics, AI frames and first minute approved before the full render). Shorts come later from the approved film (`/shorts`), nothing else.

- B-roll on this shoot: the pool demos and equipment (C1732 to C1754, listed in the report). Clip library first for anything else.
- B-roll not filmed yet: the six skincare products and using them; eyebrow threading, haircut, salty restaurant meal (nice to have).
- The reaction pieces were filmed on the portrait green screen roll; key them like the rest.

## Starter prompts
**Claude (Opus 5.5, high):**
> Read `Handoffs/video-editing/00-RULES.md`, then execute `Handoffs/video-editing/RO-22-how-losing-fat-changed-my-face.md`: cut "How Losing Fat Changed My Face" from 10/15 roll C1725-C1730 with /longform-edit. Best take of every line, every gate, independent audit, deliver, send me the review copy, update the master list.

**Codex (GPT-6 Sol, high):**
> Read `Handoffs/video-editing/00-RULES.md` (Codex column + environment table), then execute `Handoffs/video-editing/RO-22-how-losing-fat-changed-my-face.md` with `$long-form-content-edit`. Deliver, send Dan the review copy, update `00-MASTER.md`.

## Release plan (Dan approved 2026-10-28)
- **Release:** Wed Nov 25, 2026 (conditional swap), 9 AM America/Chicago on YouTube; dated calendar `Docs/LONGFORM_RELEASE_CALENDAR.md`.
- **Edit deadline:** Edited and approved by Sun Nov 22. If it misses, Home On A Budget (RO-06) keeps Nov 25 and this film takes the next free January blitz slot (Fri Jan 29 or Sun Jan 31).
- **Footage:** Green screen: key with the house chroma key and use the locked long-form green-screen background template (`.claude/skills/_shared/greenscreen-bg/`). Not kitchen footage.
- **Model:** Claude Opus 5.5, high effort, or Codex `gpt-6.1-sol`, high effort (the newest Sol; ignore older "GPT-6 Sol" wording in the prompts above). A video stays with the AI it starts on.
- **Edit cap:** run `python3 .claude/skills/_shared/editcap/editcap.py acquire <JOB>` before the first render; at most 5 edits at once.
