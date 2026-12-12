# Automatic drive cleanup

Installed December 12, 2026. The two login agents run at minutes 00, 15, 30 and 45, at login and on mounts. macOS coalesces missed calendar ticks after sleep. Each Mac measures only its own local disks. M6 coordinates the single Codex worker. The M2 agent also signals M6 on a changed mount set or missed tick. Both Macs need their existing logged-in user sessions and SSH connection for a pass.

| Owner | Disk | Start below (decimal GB) | Goal after writes |
|---|---|---:|---:|
| M6 | Internal | 150 | 250 |
| M6 | SSK SSD | 300 | 500 |
| M2 | Internal | 150 | 250 |
| M2 | Extreme | 300 | 500 |
| M2 | Expansion | 1000 | 2000 |

On M6, the latest report is in `~/.absbyai-space/latest.txt`. See `status.json` for the last owner readings, projected free space, unplaced writes and unavailable volumes. A remaining reservation supersedes the same job's original estimate on the same physical disk. Explicit additional needs stack once. An unassigned edit is never charged to every possible drive. No scheduler settings change.

## Controls on M6

```sh
cd ~/.absbyai-space
python3 watch.py status
python3 watch.py pause
python3 watch.py resume
```

Pause holds cleanup on both Macs. Measurements continue. An active worker receives a stop signal. Check its last receipt before resuming. To signal new reclaimable material, touch `~/.absbyai-space/rescan` on the owner. The next low-space check will reconsider it. A new shortage, an edit finishing, a change in verified copies, a new group of abandoned Git packs or significant further decline also reopens a pass. Recovery clears the incident. No language model runs during a healthy check.

## Decisions

The M6 notification points to the report. A new batch also opens the report on M6. Dan can reply in Codex with the item ID and his choice. Codex should look up the ID and exact current item in `~/.absbyai-space/approvals.json`, confirm the reply is explicit and run the appropriate command on M6. Multiple IDs can follow the choice.

```sh
python3 ~/.absbyai-space/watch.py decide approve ITEM_ID
python3 ~/.absbyai-space/watch.py decide keep ITEM_ID
```

Never use the approve command without Dan's explicit decision. The first command queues only those approved items for revalidation. The worker receives approved.json, compares the saved identity and rechecks live use. Inspect the resulting receipt to see what actually changed. Keep closes the item. Silence leaves it pending. Existing items are excluded from new questions.

## Checks and recovery

Read `~/.absbyai-space/watch.log`, `state.json`, `monitor.json` and the latest run directory. A nonzero exit, missing receipt or lost peer causes a delayed retry, starting at 15 minutes and capped at six hours. Repeated failures produce an M6 alert. File locks release on process exit. The worker holds both existing archive locks and avoids the lead-in to 02:15. Nightly settings and independent backup checks remain unchanged.

```sh
launchctl print gui/$(id -u)/com.absbyai.drive-cleanup
launchctl print gui/$(id -u)/com.absbyai.drive-cleanup.worker
ssh m2 'launchctl print gui/$(id -u)/com.absbyai.drive-cleanup'
python3 ~/.absbyai-space/test_watch.py
```

Each owner keeps its own actions.jsonl. For a move, find path, target and sha256 in the verified or linked record. Check the physical volume UUID and make sure the original is still that exact link. Pause cleanup. When the source drive has room after reservations and the work is idle, copy the retained file to a new temporary file beside the link. Sync it, reread both copies and compare both SHA-256 values to the receipt. Replace only the unchanged link atomically and verify the restored path. Leave the retained file until the restore is confirmed. If a transfer stopped before switching, keep the original. A copying record alone proves nothing. Never overwrite an existing file or rely on Expansion alone.

## Installation and maintenance

Each owner's private directory is `~/.absbyai-space`. Copy the Python files and routine.md from here. Keep its local pins.json, approvals and receipts. Never automatically learn replacement disks. Verify volume UUIDs and mount points with diskutil on the physical owner before configuring pins.json. The keys are the owner name in capitals for its internal Data volume and exact volume names for its externals. Use the same Python as the respective jobarchive LaunchAgent. Run watch.py install once per owner, M2 then M6. The installer refuses differing existing agents. Later code-only updates take effect at the next check. Verify local-tick.json on M2 and status.json on M6 from the actual installed jobs.

The fixture command on M6 exercises the real Codex executable with a synthetic low reading and read-only instructions. It writes a separate test receipt and issues one test notification. It never fills disks or changes production incident history. Use it only during an authorized test.
