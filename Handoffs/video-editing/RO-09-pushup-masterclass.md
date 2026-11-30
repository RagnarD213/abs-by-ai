CONTENT · organic long-form (LFC) · RO-09 · Editor: Gemini

**BLOCKED 2026-11-30: do not run.** Dan rejected the music-only R2 cut. Silent videos are not edited when narration is missing: it needs a script and Dan's narration or filmed A-roll first. The 8/28 raw footage may be moved to the Seagate and Drive meanwhile. The starter command below is withdrawn.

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

### Restore note (8/28 raw files archived 2026-11-30)

The 8/28 raw shoot was verified and cleared off the Extreme drive on 2026-11-30 (`Docs/CLEAR_828_SHOOT_RECEIPT_20261130.md`). All `.roll.md` / `.roll.json` / `.roll/` transcript and contact-sheet sidecars stayed on Extreme, and the Level 1 clip (`10:15` shoot `C1732.MP4`) stayed put on Extreme.

Once Dan provides narration and RO-09 is unblocked, restore the files below (about 14.8 GB for the primary 6 MP4s + sidecars; add `GP010044.MP4` + `GP010044.LRV` if GoPro 1 chapter 2 is needed) from either copy and verify SHA-256 before editing:

- **Seagate:** `/Volumes/Expansion/Abs By AI Raw Footage/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/`
- **Google Drive (note fullwidth `／` in `8／28`):** `gdrive_backup:Abs By AI Raw Footage/abs by ai 8／28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content`

| Relative path | Size (bytes) | SHA-256 |
| :--- | ---: | :--- |
| `main camera/C1680.MP4` | 4,832,200,023 | `3616ebc27d292f2486df16c1d866c64af60c3ab84c2d06fdffb7576a1c721a7c` |
| `main camera/C1680M01.XML` | 2,109 | `3df6a8ab80c11b02d5f0e4a9e7c530ee59039a823d285387c7f15cbe5605b7db` |
| `main camera/C1681.MP4` | 1,074,033,251 | `c37bf543f6da994c33a3addc73d5ea70701bd8c03f0950c757d6b240ac35e2ba` |
| `main camera/C1681M01.XML` | 2,109 | `4cbce026f34e3fc33a9c9650fefd36517a088a396283ac4fa7840b91d6ec95df` |
| `main camera/C1684.MP4` | 738,484,003 | `d1edfc3422ce437b9e6506fea45c7a37c21b144f90cbdcf9352d010f458ca9fe` |
| `main camera/C1684M01.XML` | 2,109 | `30e4c6ec021052595463a708bfc8ec95aa2eb05972ec044981cbbc1bf6d3298d` |
| `regular gopro 1/GOPR0044.MP4` | 4,002,133,274 | `c030574e06431838e20edf544949b0b6e5a938b89a418caa0a74e9c8aad1d127` |
| `regular gopro 1/GOPR0044.THM` | 15,234 | `fbacc587e464eebd512c1f7bd14ea5b557ba75f0d8e265e3c150e7e037bb168a` |
| `regular gopro 1/GOPR0044.LRV` | 178,275,142 | `eb54f49c78e86d063a829e0606a03cd70e1304b6f2d2d6bc417c5dee27b64842` |
| `regular gopro 2/GH010276.MP4` | 3,559,443,156 | `bfcdf557a5592b2e7d21deae1fb0606fe71333909b033740733ee5d85441d72e` |
| `regular gopro 2/GH010276.THM` | 22,690 | `5a646b56bf4337a9cb91410fa6dfb4b70b2b34b28deb32e948163408d5248146` |
| `regular gopro 2/GH010277.MP4` | 388,081,461 | `9b463aa8cf1ec915070469d69eb32cbeed37034573af91cc851697cccb808f66` |
| `regular gopro 2/GH010277.THM` | 16,027 | `cfb2a518eec8401a96404df70b5cb11e3ea25ca9af1c20620f37a97b5c52a4bc` |
| *(Optional GoPro 1 ch. 2)* `regular gopro 1/GP010044.MP4` | 2,826,045,616 | `e625375daa172f6ce1fa2ab406f9814548506af30877c1ba81b095d59c2d9d25` |
| *(Optional GoPro 1 ch. 2)* `regular gopro 1/GP010044.LRV` | 125,875,218 | `ef5c32d0b7dde46bdbc8a60d14f23c368e1c3f8e804e84bdc15571d752ad57b6` |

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
