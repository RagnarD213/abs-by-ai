CONTENT · organic dedicated Short (SFC) · DS-25 · Editor: Gemini

# DS-25: How To Do M100s (dedicated Short, first cut from raw footage)

Task name: `How To Do M100s SFC R1`. **Rewritten for Gemini 2026-11-29** (Dan: "Modify this for gemini"). This replaces the Claude and Codex versions. Do not fire those.

## Who runs it and where

- **Gemini Antigravity (`agy`), model `gemini-4-neon-high`, on the M2.** The footage drives are attached to the M2 and it had 3 free edit slots on 11-29.
- Project folder on the M2: `/Users/danielrose/Projects/Claude/Projects/Abs By AI`. Run every command from there and write to full absolute paths (`agy` can write into an `--add-dir` folder when you did not expect it).
- You are the one editor, start to review page. Where a rule, skill or doc says "Claude" or "Codex" as the editor, read "the editor", which is you.
- **Zero Claude, zero Codex, zero paid API** (`GEMINI_API_KEY`, `GOOGLE_API_KEY`, `ALLOW_API_IMAGE` stay unset). Generate nothing paid.
- Dan is not a coder. Write to him in plain language and call the video by its title.

## Step 0: prove you can do the work

Check that you can read the two source files below, run `Media/video_edit/bin/ffmpeg`, `Media/video_edit/bin/ffprobe`, `python3` and `~/.npm-global/bin/hyperframes`, look at rendered frames, measure audio without playing it aloud, and start a local server. Report what works in a short list. **If something is missing, stop and say exactly what.** Never simulate a step or describe work you did not do.

## Read first, in full

Slash commands will not load for you, so read the files directly.

1. `AGENTS.md` (read past the 24 KB your tool auto-loads) and `GEMINI.md`. On this Mac use `Docs/memory/` for memory entries.
2. `.claude/skills/_shared/VIDEO-RULES.md`. Newer sections at the top win.
3. `Handoffs/video-editing/00-RULES.md`. Its starter prompts and model notes for other AIs do not apply.
4. `.claude/skills/_shared/EDITOR-CARD.md`, `PRE-RENDER-APPROVAL.md`, `CUT-CONTINUITY-QC.md`, `HOOKS.md`, `framing-motion.md`
5. `.claude/skills/ad-edit/SKILL.md` Steps 0.4 to 4 (take selection, audio, zoom cuts)
6. `.claude/skills/shorts/SKILL.md` (vertical captions, graphics, safe areas, junk scan, QC)
7. Memory `shoot-828-slog3-format` and `shorts-organic-research`
8. `.claude/skills/_shared/editcap/`, `renderq/`, `rolls/`, `cliplib/` READMEs

### Gemini tool traps

- Never attach a video over 15 MB or more than 5 images in one turn. Work from measurements and a few contact sheets.
- Do not run multi-line `python3 -c`. Write a `.py` file in your work folder and run it.
- If `hyperframes` cannot find its files, set `HOME=/Users/danielrose` for that command.

## Before the first render

1. Read `AI_COORDINATION.md` from disk. Stop if someone else already owns this video.
2. `python3 .claude/skills/_shared/editcap/editcap.py acquire DS-25`. Exit 3 means wait; do not render.
3. `python3 .claude/skills/_shared/renderq/renderq.py workdir DS-25 --need 12`, and use the folder it gives. The M2 internal drive and the Extreme are both tight.
4. `python3 scripts/edit-queue/queue.py set DS-25 in_progress --by Gemini --editor Gemini`
5. Add one dated entry for this job to `AI_COORDINATION.md` ACTIVE, 3 lines at most. The board is already over its word limit from other entries: leave theirs alone.
6. `python3 .claude/skills/_shared/rolls/roll_sidecar.py show` for both rolls before transcribing anything.

## Source (raw footage is read-only)

**Talking take, 8/28 shoot:** `/Volumes/Extreme/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/main camera/C1672.MP4`, about 7:08 to 9:11 (times are approximate, from a Whisper pass). The range holds the slate ("the video I'm about to film is..."), every take and crew chatter. Transcripts: `/Volumes/Extreme/_edit_work/_transcripts-828-full/`.

- 4K 29.97 S-Log3, four mono tracks. Run `pick_lav.py` on the file; never hard-code a channel.
- Framed horizontal and centre-safe. Check Dan stays inside the vertical crop on every take you use.

**Exercise B-roll, 10/15 shoot:** `/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/C1736.MP4` (squat thrusts, mountain climbers, squat jumps; sidecars beside it). See `Docs/SHOOT_1015_FOOTAGE_REPORT.md` line 58.

- Check this file's format before grading. It is not assumed to be the 8/28 S-Log3.
- Colour correct it, match it to the 8/28 talking shots, and look at the finished render. Flat, washed-out, crushed or neon footage is a defect.

**Script:** Shoot 5 scripts, Drive `1yZjcG5pkbw0kPsfTvc7OOr2bX6v0bVYMqquUiRENQ4k`; local copy `Media/codex-video-trial/05-recipes/candidates/shoot5-notes.txt`, lines 952 to 973 (section 7), B-roll list in section 8.

## Deliverable

**One 1080x1920 Short, 45 to 66 seconds** (66 is a hard ceiling).

- Cold open, no greeting. Best take of every line. Tight pacing, zoom cuts on word onsets, no naked jump cuts.
- Word-timed captions in the J2 tactical style. AbsByAI.com mark where the script cues it. Comment-prompt CTA as filmed.
- Soft Blue Light graphics with real HyperFrames motion for the whole time each one is on screen.
- Every B-roll cue in the script filled, real footage first. Search the clip library before anything else. List any hole on the review page; do not fill it with generated or paid footage.
- Do not caption or show the brand name in "a SixPackShortcuts classic". Leave Dan's spoken words as filmed.
- Colour: the 8/28 S-Log3 conversion, decoded as BT.709.
- Audio: `pick_lav.py`, then `voice_chain.py`, then `audio_gate.py` on the delivered file.
- Labels: follow the current deception-risk rule in `AGENTS.md`.
- No cover image (covers are a separate task).

## Checks and delivery

1. Run `.claude/skills/_shared/deliver/gate.py` with the dedicated-short format on the exact file that goes out. A check that did not run counts as a fail. Never change a gate or threshold.
2. Independent audit: start a fresh `agy` session that gets only the delivered file, the script and the rules, never your notes. Fix what it finds and re-check.
3. Deliver `Short-form video content/ds-25_how-to-do-m100s.mp4` with its gate stamps, `.srt`, `notes.md` (take map and choices) and `recipe/`. Compare SHA-256 after copying to the Seagate.
4. Build a phone-first 1080p review page with `.claude/skills/_shared/review_server.py` showing the whole Short, with colour and level-matched voice choices and a "What I decided" section. The link opens on the M6 as `http://127.0.0.1:PORT/`; confirm that it does.
5. Mark the roll ranges used, then `queue.py set DS-25 delivered --by Gemini --review-url <link>` and `editcap.py release DS-25 --review`.
6. Push only your own text files with `scripts/git/safe-push.sh -m "DS-25 R1 (Gemini)" -- <your files>`. Never media. If it stops on other sessions' files, leave the commit local and say so.

**Stop lines:** no upload, no scheduling, no Blotato, no covers. Do not edit skills, gates, rules or another job's files. Never say done for anything you did not read back.

## Report to Dan

The review page link, what you made, what you decided, anything you could not do, how long it took, and how much Gemini usage it cost (`/usage` before and after). Note that the pinned Edit Queue page still needs a Claude session to sync it.

This is one of the two edits holding the 8/28 shoot on the Extreme drive (the other is Pushup Masterclass, RO-09). The 8/28 clear-out waits for Dan's approval of both.

## Starter command (run in Terminal on the M6)

```bash
ssh m2 'cd "$HOME/Projects/Claude/Projects/Abs By AI" && git pull -q --ff-only; nohup ~/.local/bin/agy --model gemini-4-neon-high --dangerously-skip-permissions --print-timeout 0 -p "Start How To Do M100s SFC R1. Read and execute Handoffs/video-editing/DS-25-how-to-do-m100s.md exactly. Do the whole job yourself with zero Claude, Codex or paid API. Finish at the review page and report to me." > "$HOME/Projects/_edit_work/DS-25-agy.log" 2>&1 < /dev/null & echo started'
```
