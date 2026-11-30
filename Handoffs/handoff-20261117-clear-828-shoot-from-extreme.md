# Clear the 8/28 raw shoot off the Extreme drive. For Gemini (rewritten 2026-11-30)

**OPEN: Dan starts it himself in the Antigravity app on the M6** (project folder open, Gemini 4 Neon High). Chat name `Clear 8-28 Shoot Setup`. No Claude, Codex or paid API. This replaces the 2026-11-17 Claude version.

## Why it can run now

Dan, 2026-11-30, approved rewriting this to move the **whole** shoot now. "How To Do M100s" (DS-25) is finished and scheduled. "Pushup Masterclass" (RO-09) is **blocked until Dan records narration**, so it no longer holds the footage: its files get copied back when the narration exists. Dan's 2026-11-17 order stands: "Put it on the Seagate and Google Drive." Starting this handoff is the go-ahead; do not ask again once every check passes.

## Goal

Free about 229 GB by removing this one folder from the Extreme, with every file safe on **both** the Seagate and Google Drive.

- Extreme (source): `/Volumes/Extreme/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/`
- Seagate copy: `/Volumes/Expansion/Abs By AI Raw Footage/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/`
- Drive copy: `gdrive_backup:Abs By AI Raw Footage/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content`

The drives are attached to the M2. Run every drive command there with `ssh m2` (`rclone` is `/Users/danielrose/bin/rclone`). The folder name holds `:`, `|` and spaces: quote it everywhere, and put multi-step work in a script file instead of one long command. Long hashing and Drive checks must survive a dropped connection (run them with `nohup` on the M2 and write to a log).

## Checks first. If any fails, stop, remove nothing, and tell Dan which

1. Read `Handoffs/video-editing/jobs.json` and run the `pending_jobs()` logic from `scripts/backup/nightly_footage.py` for this shoot. The only job allowed to appear is **RO-09 in state `blocked`**. Anything else waiting stops the job.
2. `python3 scripts/backup/nightly_footage.py --status` on the M2: the shoot must show `seagate_verified` and `drive_verified`, fingerprint starting `7bfa7435`. If the footage changed since, stop and report.
3. No running work is using the folder: `editcap.py status`, `renderq.py status`, `AI_COORDINATION.md` ACTIVE, and `lsof` on the folder.
4. Re-read, do not trust old receipts (the Seagate corrupted copies on Nov 1 to 3): SHA-256 every file on the Extreme and the same relative file on the Seagate. Same file count, same byte total, every hash equal.
5. `rclone check` of the Extreme folder against the Drive folder (checksum comparison, not size only): zero differences, zero missing.

## Then

6. Save both verification lists to `/Volumes/Extreme/_backup-receipts/` and a summary to `Docs/CLEAR_828_SHOOT_RECEIPT_<date>.md`.
7. Remove only the files on that verified list, one by one from the list. Never `rm -rf` a path. Leave `RAW_FOOTAGE_ARCHIVED.txt` in the folder: date, Seagate path, Drive path, file count, byte total, and how to restore (copy back from the Seagate or with rclone, then compare SHA-256). Keep the folder name unchanged.
8. Add a restore note to `Handoffs/video-editing/RO-09-pushup-masterclass.md` listing the files it needs back, with their hashes: `main camera/C1680.MP4`, `main camera/C1681.MP4`, `main camera/C1684.MP4`, `regular gopro 1/GOPR0044.MP4`, `regular gopro 2/GH010276.MP4`, `regular gopro 2/GH010277.MP4` and their sidecars (about 14 GB). Its level 1 clip is on the 10/15 shoot, which stays put.
9. Search `.claude/skills`, `scripts/` and `Media/clip-library/catalog.json` for the folder name and list any live reference in the receipt (clip-library source paths are history only).
10. Run `nightly_footage.py --status` again and record what it says, plus `df -h /Volumes/Extreme` before and after.
11. Push only your own files with `scripts/git/safe-push.sh -m "Clear 8-28 shoot from the Extreme" -- <files>`. If it stops, leave the commit local and say so.

**Never:** touch another shoot, `_edit_work`, the clip library, another job's files, or the cleanup copy jobs already running. Report to Dan in plain language: space freed, what was checked, anything that failed.

## Starter prompt (paste into Antigravity)

```text
Clear 8-28 Shoot Setup. Read and execute Handoffs/handoff-20261117-clear-828-shoot-from-extreme.md exactly. The drives are on the M2 (ssh m2). Remove nothing unless every check passes; stop and tell me if one fails.
```
