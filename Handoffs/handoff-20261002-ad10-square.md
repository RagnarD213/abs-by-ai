# Ad 10 "My Dad Bod At 38, My Dad Bod At 40": make the 1:1 square and the 1:1 59 s cutdown for the trial campaign

Created 2026-10-02. Recommended: **Claude Opus 5.5, High** (secondary cut from an approved build).
Session name: `My Dad Bod At 38 S/Sh Ad R1`.

## Why

Ad 10 is one of the six ads in the trial campaign `24316364155` (ad group `202248166482`, "Busy Dad Fitness"). It runs as 16:9
(`Muhammad 16:9`, ad `826635657832`), 9:16 (`4nDWFmdjzQQ`, ad `826635657835`) and 9:16 59s (`CR4WAVmSuXY`, ad `826635657838`).
Dan counts horizontal, vertical, square and the short cutdowns as ONE ad unit, so it still needs the two squares.
The spec is `Handoffs/video-editing/AS-06-ad10-square.md`. Its blocker (the vertical must be approved) is cleared: Dan
approved the AV-07 verticals on 2026-09-25 and they are live.

## Deliver

1. 1:1 (1080x1080) full length, same edit as the approved 9:16 full (181.615 s, 5,443 frames).
2. 1:1 cutdown, same cut as the approved 9:16 cutdown (57.124 s, 1,712 frames; three sections: 0:00-0:30.063, 1:30.223-1:48.175,
   2:52.506-3:01.615). Reuse `cut-plan.json` from the vertical's recipe; do not re-pick the sections.

Names, in `Muhammad Ad Videos/my dad bod at 38 my dad bod at 40 - ad 10/`:
`my dad bod at 38 my dad bod at 40 | claude | 1x1 | ad 10.mp4` and `... | claude | 1x1 59s | ad 10.mp4`, each with a REVIEW 540p
copy, gate JSONs, audio stamp, the audio A/B against Muhammad's mix, `notes-square.md`, `recipe-square/`.

## What a square is here

A 1080x1080 **re-layout of the approved vertical build**, not a third recovery of Muhammad's cut. It keeps the vertical's
timeline, EDL, beats, grade, labels, caption timing and audio **bit for bit**. His approved audio stays untouched in the full
version (memory `editor-audio-untouched`); the cutdown uses only the clean sections joined at the vertical's seams.
Only geometry and the per-beat renderers change.

## Read first

- `.claude/skills/_shared/VIDEO-RULES.md` in full (note the 10-02 rule: **verticals and squares fill as much of the screen as the
  clip allows**, with the three-step fill / centre square / whole-in-a-card rule), then `Handoffs/video-editing/00-RULES.md`.
- `Handoffs/video-editing/AS-06-ad10-square.md` and `AV-07-ad10-vertical.md`.
- `Handoffs/handoff-20260911-square-ads-00-shared-rules.md` (square translation rules).
- `.claude/skills/shortad-from-longform/SKILL.md` [S1] START HERE and `reference/a11_sq_ad1/` (approved Ad 1 square template).
  Newest approved squares: Ad 3 R2.1 (`_edit_work/ad3-sq-r2/`, `notes-square-r2.md` lists what Dan rejected) and RA-01 (AS-13).
- `.claude/skills/_shared/hyperframes/README.md`, section "1:1 layouts (2026-10-02)": `square.py` and `sq_look.py` now exist,
  so the square graphic layouts are NOT missing this time. The Ad 6 square set (round 1 look page, `~/abs-review/av05-ad6/`) is the
  closest example of what Dan reacted to.
- `.claude/skills/_shared/framing-motion.md` (steady wider shots).
- The vertical's own record: `.../ad 10/notes-vertical.md` and `recipe-vertical/` (`cut-plan.json`, `content.json`, `assets.py`,
  `plan_cutdown.py`, `vcutdown_ad10.py`, gate JSONs). The build dir is probably `/Volumes/Extreme/_edit_work/auto-ad10-run2/`
  (also `auto-ad10-run`, `ad10-master`): confirm which one reproduces the delivered vertical hashes before you copy anything:
  `b25b6e50...c32cc6` (full) and `36ae2f6d...dd00f` (cutdown, full hashes in `notes-vertical.md`).
- Memory: `untagged-video-bt601-trap`, `framing-standard-hair-anchored`, `caption-trailing-entry-overprint`,
  `cutdown-seams-single-source`, `before-after-same-person`, `decision-budget-per-video`, `review-page-what-i-decided`.

## This ad's specifics

- Real pictures at 0:08-0:11, 0:27.5-0:30 and 1:46-1:48: the demos show Dan's own before and goal image; keep them, and keep the
  real-picture chip off his face and abs. Before and after must stay the same person.
- No banned email or mismatched-person result screen anywhere (the vertical was checked for this; the square must be too).
- The vertical was built before the 10-02 fill-the-screen rule. The square should obey it. If a beat in the vertical leaves lots of
  blank space and the square's version would fill more, that is a graphics-only change; the timeline and audio stay identical.

## Order of work

1. Claim the queue row (`scripts/edit-queue/queue.py`, AS-06). Copy the verified vertical build to a NEW work folder; never edit the old one.
2. **Disk:** the Extreme drive is at 98 % (about 97 GB free). Work on the internal disk (like `~/abs-review/av05-ad6/`) or clear the
   work folder's scratch as you go; do not start a build that cannot finish. Run at most two video builds at once, and
   check what else is running first (Ad 6 and Ad 13 may hold both slots); use `capwait.sh`-style waiting if so.
3. Per Dan's 10-01 rule, build ONE short square look page first (every square graphic as a still on its real frame plus a short
   moving sample, 3 per row, with "What I decided"), record Dan's answers verbatim in `decisions.json`, then build both files.
   Decide everything you can check yourself; ask Dan only what is a real look choice (`decision-budget-per-video`).
4. Every gate on both delivered files at the current `GATE_VERSION`, three fresh judges per the pre-render method, then an
   independent `ra-reviewer` on both. Square-specific checks: nothing sliced at the edges, captions inside the safe area, the
   CTA pill clear of the last caption (`caption-trailing-entry-overprint`).
5. Queue rows to DELIVERED, update `Handoffs/video-editing/00-MASTER.md` and the board, delete this handoff's README row
   and board line.

## Done when

Two files delivered with gate PASS and a reviewer SHIP, review copies linked in chat with a numbered action list.
Do NOT upload to YouTube or Google Ads. After Dan approves, a separate setup task makes the 1:1 thumbnails (Ad 10's 9:16 pick
was 10-R2A), uploads both Unlisted and adds them to ad group `202248166482` in campaign `24316364155`, as was done for RA-01
(`handoff-20261002-ra01-square-thumbnail-and-ad-setup.md`). Ads never go out organically. No em dashes.

## Starter prompt

> Read `Handoffs/handoff-20261002-ad10-square.md` and the files it lists. Name this session "My Dad Bod At 38 S/Sh Ad R1".
> Build the 1:1 square and the 1:1 59 second cutdown of Ad 10 as a re-layout of the approved 9:16 build (same timeline, grade,
> labels, caption timing and audio), starting with ONE square look page for me, then through every gate, three fresh judges and an
> independent review. Work on the internal disk (the Extreme drive is nearly full) and check what else is building first.
> Send me the review copies with a numbered action list. Do NOT upload anything. No em dashes.

Model and effort: Claude Opus 5.5, High.
