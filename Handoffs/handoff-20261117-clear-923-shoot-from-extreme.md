# Clear the 9/23 raw shoot off the Extreme drive. For Gemini (rewritten 2026-11-30)

**OPEN, NOT YET RUNNABLE: waits for Dan to approve "AI Job" (DS-32), "Wispr Flow" (DS-26) and "Robot Lawn Mower" (DS-29).** On 11-30 two are in review and the mower Short is not started. Dan starts this himself in the Antigravity app on the M6 (Gemini 4 Neon High). Chat name `Clear 9-23 Shoot Setup`. No Claude, Codex or paid API.

## Goal

Free about 195 GB by removing this one folder from the Extreme, with every file safe on **both** the Seagate and Google Drive. Dan's 2026-11-17 order covers the move.

- Extreme (source): `/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/`
- Seagate copy: `/Volumes/Expansion/Abs By AI Raw Footage/dan rose fitness 9:23 shoot - vsls, long form content, short form content/`
- Drive copy: `gdrive_backup:Abs By AI Raw Footage/dan rose fitness 9:23 shoot - vsls, long form content, short form content`

Drive commands run on the M2 (`ssh m2`; `rclone` is `/Users/danielrose/bin/rclone`). Quote the folder name everywhere. Put multi-step work in a script, and run long hashing with `nohup` and a log.

## Checks first. If any fails, stop, remove nothing, tell Dan which

1. `pending_jobs()` in `scripts/backup/nightly_footage.py` for this shoot returns nothing: DS-26, DS-29, DS-32 are `finalized` or `uploaded` in `Handoffs/video-editing/jobs.json` on Dan's words. A review page or a passed gate is not approval. (The VSL 2 landing-page video was cancelled on 11-17.)
2. `nightly_footage.py --status` on the M2: the shoot shows `seagate_verified` and `drive_verified`, fingerprint starting `206f58a0`. If the footage changed, stop and report.
3. Nothing running uses the folder: `editcap.py status`, `renderq.py status`, `AI_COORDINATION.md` ACTIVE, `lsof`.
4. Re-read now: SHA-256 every file on the Extreme and its twin on the Seagate (count, bytes and every hash equal).
5. `rclone check` (checksums) of the Extreme folder against Drive: no differences, nothing missing.

## Then

6. List live references to the folder (finished build folders such as RO-14, RO-15 and RO-18, `.claude/skills`, `scripts/`, clip-library source paths, which are history) in the receipt, with a restore note. Do not change another job's build folder.
7. Save both verification lists to `/Volumes/Extreme/_backup-receipts/` and a summary to `Docs/CLEAR_923_SHOOT_RECEIPT_<date>.md`.
8. Remove only the files on the verified list, one by one. Never `rm -rf` a path. Leave `RAW_FOOTAGE_ARCHIVED.txt` in the folder (date, Seagate path, Drive path, count, bytes, how to restore). Keep the folder name.
9. Run `--status` again; record free space before and after. Push your own files with `safe-push.sh`.

**Never:** touch another shoot, `_edit_work`, the clip library or other jobs' files. Report in plain language.

## Starter prompt (paste into Antigravity, only after all three Shorts are approved)

```text
Clear 9-23 Shoot Setup. Read and execute Handoffs/handoff-20261117-clear-923-shoot-from-extreme.md exactly. The drives are on the M2 (ssh m2). Remove nothing unless every check passes; stop and tell me if one fails.
```
