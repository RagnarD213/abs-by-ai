# Automatic drive cleanup for both editing Macs

December 11, 2026. Dan starts the build in Codex on M6, GPT-6.3 Astra, High. Build, install, test and enable the recurring routine. The requested deliverable is a working system. This document alone has not started anything.

## Dan's exact instruction and standing approval

> Okay give me a handoff to build that routine when we get below those thresholds, to clear out space in the same way that you did here and that you've been doing Tell it to just move forward and delete everything it's sure is not essential, or which is backed up somewhere else, or where a mistake is okay. Then for anything where it's not sure, tell it to ask me for approval. But basically for everything you did here, it can do it without approval

Carry those words into the recurring cleanup instructions. Once Dan starts this build, automatically start a Codex cleanup task when due. This authorization covers the first run and future storage cleanups. No approval of a plan, per-file prompt or new permission for the work done on December 11. It does not launch video edits or unrelated handoffs.

Act on every qualifying item in the cleanup pass. Any one of the three grounds is enough when certain. For disposable material, knowing it is unnecessary or that losing it would have a trivial, recoverable impact is sufficient. For material kept elsewhere, verify the retained copy and that removing this instance preserves all needed paths and protection. If unsure, leave that item untouched, finish the clear cases, then ask Dan once for the uncertain batch. Give counts, exact locations, GB, what is unclear, available copies, consequence and recommendation. Wait for an explicit choice for those items only. Recheck before acting. Never treat silence as approval or keep asking about unchanged items.

## When to run

Check every 15 minutes with a lightweight local check, including on installation and after wake or remount. Use decimal GB (1 TB = 1,000 GB). No model call or full scan when healthy.

| Physical drive | Measure on | Start below | Aim for |
|---|---|---:|---:|
| M6 internal | M6 | 150 GB | 250 GB |
| M2 internal | M2 | 150 GB | 250 GB |
| Extreme | M2 | 300 GB | 500 GB |
| SSK SSD | M6 | 300 GB | 500 GB |
| Expansion | M2 | 1,000 GB | 2,000 GB |

Trigger on actual free space or when credible upcoming edit writes would take it below the start level. Use remaining reservations and additional scheduled needs, counting each once. Report actual and projected space separately. Aim for room after upcoming writes, without forcing deletions to reach a number. Preserve the existing edit scheduler's own reserves. Never change its limits, presently one edit on M6 and two on M2, or its temporary holds, automatic restarts, queue or running jobs. Respect later changes Dan makes.

Measure a physical drive once, on its owner. Verify mount identity. A missing or unreadable drive is unavailable, never zero free or an empty directory on the internal disk. Use the M6 checkout at /Users/danrrose/Projects/Claude/Projects/Abs By AI and ssh m2 with its own ~/Projects/Claude/Projects/Abs By AI. Avoid scans over shared mounts. Coordinate one cleanup at a time, combine simultaneous alerts, and prioritize the most urgent editing drive, M6 first for comparable pressure. Keep other healthy drives above their thresholds after moves and reservations.

Persist each incident across restarts. Prevent duplicate launches, races with nightly archiving, retry loops and duplicate notifications. If still low with no safe gains, continue lightweight checks and retry when conditions materially change, such as an edit finishing, verified backup, new reclaimable files or further significant decline. Rearm after recovery. Detect failed launches and stale locks, retry with backoff and report persistent trouble.

## Repeat what worked

Start with the live Git and coordination state, existing storage checks, installed jobs and the evidence below. Use prior paths as examples only. Never replay an old deletion list.

- M6 local report `~/.absbyai-jobarchive/space-20261211/receipt.md` and the same relative log directory on each Mac. See `Handoffs/handoff-20261211-drive-space.md` and `Docs/SPACE_CLEANUP_RECEIPT_20261127.md` for history. December 11 ended with 91.3 GB free on M6, 124.6 on M2 and 286.4 on Extreme. Remeasure before acting.
- Use `.claude/skills/_shared/editroute/storage.py`, `~/.absbyai-editroute/storage.json`, editcap and renderq status, live review records, project and library references, keep lists, open files, processes and active, queued, waiting and paused rounds on both Macs. Check for open deleted files and snapshots when diagnosing growth. Never stop production or restart a Mac. Throttle expensive work around renders.
- Clear confirmed disposable app and package caches, unused scratch exports, decoded frame dumps and arrays, and regenerable green-screen intermediates. Verify corresponding inputs and retained outputs where needed. Check abandoned Git temporary packs against Git's own garbage report, stable identity and open handles, then verify repository connectivity. Remove unused merged clean checkouts only after excluding work, unique commits, untracked or ignored material and live references.
- Deduplicate redundant working copies and move suitable inactive material to a drive with room. Verify by rereading the destination and comparing SHA-256, complete file sets for folders, and source identity immediately before removal. Check cloud copies against actual content hashes. Verify links and reads at original paths, handle interrupted moves safely and keep a recovery record. On December 11, 16 arrays moved to SSK and a 49.7 GB WV-03 staged copy became a tested link to the original on Extreme, also verified against Drive.
- Keep original footage, unique work, deliverables, user files, backups and live review dependencies intact. Do not empty Trash wholesale, follow links into unrelated files, or infer disposability from age, name, extension or size alone. Never restart a paused raw-footage purge. Confirm nothing has become active or changed just before each action.
- Read `.claude/skills/_shared/jobarchive/README.md` and inspect the installed program, logs and both keep lists. Preserve the 2:15 AM job and independent second-copy rule for archived sources. Never rely on Expansion alone. The nine December 11 M6 archives lacked verified independent second copies. Recheck rather than assuming. Keep the working developer Python paths in the scheduled jobs. Diagnose and repair routine access issues within existing permissions, then verify from the actual scheduled environment.

## Acceptance and delivery

1. Exercise the trigger above, at and below each boundary, including projected shortages, already-low drives, two simultaneous alerts, offline volumes, repeat checks and recovery. Test the full automatic launch and completion path with controlled fixtures. No filling real disks to force a trigger.
2. Prove disposable items and verified duplicates are handled automatically. Test changed files, active references, wrong volumes, hash mismatch, broken links, interrupted transfers and uncertain approvals. Verify the original survives a failed transfer and safe work continues.
3. Install on both Macs, verify scheduled access and persistence, and handle any current shortage under the same standing approval. Confirm no queue disruption, no new broken reviews and no change to edit limits. Verify notification and approval delivery to Dan on M6, including how his reply reaches the pending batch.
4. Send one concise completion report per cleanup with before and after space by physical disk, what moved or was removed, verification, remaining shortfall and any decisions. Keep detailed local receipts with retained locations. Document how to check status, pause, resume and recover moved files. Report tested results separately from any future scheduled run. Remove only this handoff's OPEN entry once executed.

## Starter

> Start now on the M6. Read and execute /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261211-automatic-drive-cleanup.md. Build, test and enable the routine on both Macs. Use my standing cleanup approval, ask me about uncertain items, and leave the edit limits alone.
