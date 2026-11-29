CONTENT · organic long-form (LFC) · RO-09 · Editor: Gemini

# RO-09: "Pushup Masterclass: 6 Levels From Beginner To Advanced"

Task name `Pushup Masterclass LFC R2`. **Prepared for Gemini 2026-11-29.** This replaces the Claude and Codex versions (older history is in git). Dan 2026-11-17: finish it, so the 8/28 shoot can leave the Extreme drive.

## For Gemini

- Run as `agy`, model `gemini-4-neon-high`, on the M2 (`/Users/danielrose/Projects/Claude/Projects/Abs By AI`). You are the one editor; where any rule says "Claude" or "Codex" as editor, that is you. **No Claude, no Codex, no paid API.** Start no other handoff.
- First prove you can read the footage, run `Media/video_edit/bin/ffmpeg`, `python3` and `~/.npm-global/bin/hyperframes`, view frames and serve a page. If you cannot, stop and say what is missing. Never describe work you did not do.
- Slash commands do not load for you. Read in full: `AGENTS.md`, `GEMINI.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `Handoffs/video-editing/00-RULES.md`, `.claude/skills/longform-edit/SKILL.md`, `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`. Memory is in `Docs/memory/`.
- Do not attach videos over 15 MB or more than 5 images in one turn. Write Python to a file; no multi-line `python3 -c`.
- Before rendering: check `AI_COORDINATION.md` for another owner, `editcap.py acquire RO-09`, `renderq.py workdir RO-09 --need 40` (use the folder it gives), `queue.py set RO-09 in_progress --by Gemini --editor Gemini`, and add one 3-line board entry (leave other entries alone).

## What to build

1. **One more search for the spoken lesson** (intro, why pushups, form rules, when to move up, CTA): the 8/28 rolls, the 10/15 and 10/23 shoot folders and the 9/23 transcripts. Earlier searches of the 8/28 talking rolls C1650 to C1672 found only the separate pushup Short. If you find it, build the scripted teaching film from the outline below.
2. **If you do not find it, do not stall or ask.** Build the demonstration-only film: level title cards (LEVEL 1 to 6), rep or set counters, a "3 sets of 15 clean reps" rule card, and music the project already has cleared (name it; if none is cleared, say so in the review). No made-up narration. Say plainly that the spoken lesson was never located and list what Dan would need to film.
3. **R1 was never approved and its music-led treatment is superseded.** Reuse its source findings only (`Media/video-edits/RO-09/round1/checkpoint.json`; its archived work is under `/Volumes/Expansion/_finished_edit_jobs/m2-Extreme/RO-09` and `/Volumes/Expansion/_archive_from_extreme_20261105/RO-09`, read-only). Do not copy its edit.

## Sources found so far (raw footage is read-only)

- Level 1 (countertop incline): `/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/C1732.MP4`. It is a different shoot: check its format before grading and match it to the rest.
- Level 5 (close-grip on handles): C1680 about 232 to 248 s, matching both GoPro slates.
- Level 6 (decline): C1681 about 24 to 41 s.
- Never fill a level with AI.

## Source (8/28 shoot, main camera, 4K 29.97 S-Log3)
Folder: `/Volumes/Extreme/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/main camera/`

| roll | what is on it | use |
|---|---|---|
| **C1680** (4:24) | The main ladder. Dan on the blue mat by the pool, profile angle, far framing. Knee pushups, standard pushups, then pushups on handles, with kneeling rests between sets (he faces the camera at the start and between sets). Silent: mean audio -78 dB. | levels 2, 3, 4 (and probably 5, verify) |
| **C1681** (0:56) | Elevated pushups, feet on a chair, hands on handles. | level 6 (decline) |
| **C1684** (0:40) | Handstand pushups against a pillar, patio, dim light. | optional bonus "beyond level 6" beat |
| **GoPro 1 `GOPR0044`** (8:53, has audio) | Second camera, low floor angle, same mat session. Dan speaks a slate before every clip: knee pushups, regular pushups, mistakes (half reps, butt in the air, sagging back), regular with handles, **close-grip with handles (level 5, confirmed)**, then the chair. Sidecar with transcript: `regular gopro 1/GOPR0044.roll.md`. | second angle for levels 2 to 6, and the mistake clips; the slates are the map |
| **GoPro 2 `GH010276`** (15:44, has audio) | Same session from a third angle, same slates (knee, regular, mistakes, handles, close-grip, decline off the chair). Sidecar: `regular gopro 2/GH010276.roll.md`. | another angle, same use |
| `GH010277` | Very low close angle of handstand pushups. | bonus angle |

Roll sidecars (`<roll>.roll.md`) sit next to each file with timelines. **C1678 is NOT pushups** (it is ab wheel; the old
shoot report mislabelled it). C1671 (about 2:20 to 3:50) holds the talking for the separate short DS-20; do not lift from it
without checking, it is written for the short.

## Script
Outline: Shoot 5 doc `1yZjcG5pkbw0kPsfTvc7OOr2bX6v0bVYMqquUiRENQ4k`, Section 2, "Pushup Masterclass". Same content in
`1ND_BTQKfIIBdfBC_WJGhxc_SZHtQFh32HI3ksD_dIVo`. It is DEMONSTRATION ONLY: there is no workout-only cut.
The six levels: 1 incline (couch/table/wall), 2 knee, 3 standard floor, 4 standard with handles, 5 close-grip on handles,
6 decline (feet up). Rule for moving up: 3 sets of 15 clean reps.

## Finish

- 16:9 master plus `.srt`, Soft Blue Light graphics with real HyperFrames motion. No AbsByAI.com end mark. Every B-roll clip corrected and checked in the finished render. 8/28 S-Log3 conversion, decoded as BT.709; C1680 is about a stop dimmer than the pool rolls.
- Follow the current first-review rules (colour and framing choices, "What I decided") and say which you applied.
- Run every delivery gate on the exact file; a check that did not run is a fail; never change a gate. Then a fresh `agy` session audits the film without your notes. Fix what it finds.
- Deliver under `claude edited long form content/` naming rules in `00-RULES.md` section 4 (use "gemini" as the editor in the file name), verify SHA-256 after any Seagate copy, and serve a 1080p review page with `review_server.py`. Confirm the link opens on the M6.
- Then `queue.py set RO-09 delivered --by Gemini --review-url <link>`, `editcap.py release RO-09 --review`, and push only your own text files with `safe-push.sh`. No upload, no scheduling, no vertical or square versions.
- Report: review link, what you made and decided, what is missing, time and `/usage` before and after. The pinned Edit Queue page still needs a Claude session to sync it.

This and How To Do M100s (DS-25) are the two edits holding the 8/28 shoot on the Extreme drive.

## Starter command (Dan runs it, or authorizes Claude to)

```bash
ssh m2 'cd "$HOME/Projects/Claude/Projects/Abs By AI"; nohup ~/.local/bin/agy --model gemini-4-neon-high --dangerously-skip-permissions --print-timeout 0 -p "Start Pushup Masterclass LFC R2. Read and execute Handoffs/video-editing/RO-09-pushup-masterclass.md exactly. Do the whole job yourself with zero Claude, Codex or paid API. Finish at the review page and report to me." > "$HOME/Projects/_edit_work/RO-09-agy.log" 2>&1 < /dev/null & echo started'
```
