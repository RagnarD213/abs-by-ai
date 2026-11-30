# Overnight system stability

**November 30, 2026. Infrastructure stability checks passed on the M6 and M2. Unattended video pilot not run.**

## Release and cause

Both background queues used to run directly from the shared editing checkout and compare its bytes with the latest `origin/main`. Both checkouts had local work in `editroute.py` and `resume.py`. That was enough to block new batch starts. The local routing work was left to its owners.

Both Macs now run approved release `fa864aeab74dc7a82676a5831dcd1aaee2e18a10`, pushed to main and verified against Git objects before promotion. The 63-file manifest SHA-256 is `25bf147a1ecc4d1e42e5d859e067f2b24a4f7c86ea4157640b119a00270c69db`. Each Mac keeps its own executable files under `~/.absbyai-edit-runtime/releases/<commit>/`. An atomic local pointer selects the release for new starts. A new main commit or a dirty checkout no longer changes that selection. An altered or missing installed file fails closed and is named.

The M2 remains the ledger owner. Job and approval files, holds, work folders, review destinations and live limits still come from their original locations. The release pins the scheduler, editor and reviewer launch settings, queue prompts, routing and render helpers, and delivery checks. Workers keep their original release path and use the active M2 coordinator for ledger updates. Current project rules and job briefs are read from the live project or the existing locked batch brief. The Codex launcher moved from GPT-6.1 Sol to GPT-6.2 Sol after checking both client catalogs. Codex stayed at High effort and Claude stayed on Opus 5.5 at High.

## Background file access

The prior M2 receipt recorded a 60-second timeout without a path or operation. It had already been replaced by a passing scheduled check before this repair began. A fresh check through the original agent passed on each Mac, including M2 request `e174043b6fbb420f8b0273da16b1af2b`. No matching filesystem event surfaced in the narrow M2 log search around the reported incident. The old timeout could not be reproduced or attributed to a specific folder, drive or permission. No privacy grants, mounts, thresholds or media were changed.

The probe now reports path resolution, mount identity, creation, write, rename, read-back and cleanup. If an operation times out, the saved result carries the folder, operation and elapsed time and retains completed results. The probe lock prevents overlapping checks. Cleanup uses only the known probe files. A preflight requires an exact fresh reply from the correct agent, interpreter and release, with resolved paths and completed results.

| Check | M6 | M2 |
|---|---|---|
| Saved preflight request | `65c829969a204e9d98549e0a730218d7` | `6bb5809bca70406894591463e5791859` |
| Dispatcher PID in probe result | 26607 | 68567 |
| Required Videos to Review | Pass at `/Volumes/Expansion/_internal-offload-20261031/Videos to Review` | Same resolved folder, pass |
| Required internal work | Pass at `/Users/danrrose/Projects/_edit_work` | Pass at `/Users/danielrose/Projects/_edit_work` |
| Required Extreme work | Pass at `/Volumes/Extreme/_edit_work` | Same resolved folder, pass |
| Optional Expansion work | Pass at `/Volumes/Expansion/_edit_work` | Same resolved folder, pass |
| Scheduled tick after maintenance cleared | 1:41:05 p.m. Central, no start blocker | 1:41:51 p.m. Central, no start blocker |

Each saved probe used the actual dispatcher label `com.absbyai.edit-queue` and `/Library/Developer/CommandLineTools/usr/bin/python3` on the Mac being checked. The review service kept its own prior interpreter and returned HTTP 200 on both Macs after migration. The scheduled dispatcher kept its 120-second interval. The refreshed morning reports showed no source or drive blocker.

## Launcher checks

Every one-turn session returned its exact unique reply from the background launcher. Each exit code was 0.

| Model and role | M6 PID | M2 PID |
|---|---:|---:|
| Claude Opus 5.5 High, editor | 16894 | 66330 |
| Claude Opus 5.5 High, reviewer | 17446 | 66377 |
| GPT-6.2 Sol High, editor | 17834 | 66429 |
| GPT-6.2 Sol High, reviewer | 18750 | 66558 |

Canary IDs are `20261130-133745-1d7bc8` on M6 and `20261130-133746-90c3f5` on M2. Each records the approved release, host, role, PID, result and reply file. These were launch tests using the existing subscriptions.

## Preservation and verification

- Before and after ledger snapshots matched after excluding the refreshed preflight proof and ordinary tick observations. This covered all ten registered batches, their enabled states, rows, holds and attempts. No video was claimed, started, resumed, approved, uploaded or scheduled by this task.
- Both dispatcher changes were made while their periodic processes were idle. Active edit and render groups were left running. Editcap limits stayed at two on M6 and three on M2. The general backlog PAUSE file, group holds, review cap, storage reserves, allowance backoff and previous global starts setting were preserved. The Man Boobs approval record was left intact.
- The 224 queue tests, 93 routing tests and 29 editcap tests passed. Focused fixtures verified later pushed and local edits do not change the installed release, a missing or altered installed file is named, the old release survives promotion and rollback, and a hung rename is reported against its folder. The pinned delivery gate 2.6.3 accepted an exact temporary fixture and refused it after its bytes were changed on both Macs.
- Both local queue review services and the public Abs By AI site returned HTTP 200. Railway recorded successful deployments containing the runtime commit. The Mac services run locally.
- Storage and edit capacity can still delay a production job. At the closing check the M6 had about 28 GiB free internally, below the normal 80 GB reserve. The M2 had about 201 GiB free internally and about 303 GiB on the Extreme, with active editing still using its slots. The earlier M2 timeout remains unexplained. A future occurrence will produce actionable detail.

Raw evidence and original service definitions are under `~/.absbyai-edit-runtime/receipts/20261130/` on both Macs. That folder includes `plists/`, the before and final snapshots, the installed manifest identity, probe results, canary data and the final morning report.

## Update and rollback

Follow the [installed-runtime procedure](../scripts/edit-queue/README.md#installed-runtime-november-30-2026). Set the temporary maintenance marker on both Macs, stage the exact pushed commit, and promote it atomically on each. Keep prior release directories so running helpers remain available. Normal dispatcher ticks adopt the new pointer. Reload the persistent queue review service only when safe if its code needs to adopt the new pointer too.

Recheck both manifests, background canaries, fresh probes and the saved preflight before lifting maintenance. To roll back a later promotion, promote the previous approved commit on both Macs and repeat those checks. To undo the first migration, wait for the dispatcher to be idle before restoring the saved service definitions. The old dispatcher will again compare against the shared checkout. Preserve the live batch ledger and restore only the prior preflight receipt if rolling back to the original launcher.

## Separate pilot proposal

After the M6 has room above its normal reserve and the editor slots are available, choose three unowned organic videos with spoken narration and verified source files. Run a short draft on each Mac and a third job that can reach an independent final review using approved assets. Track actual start, outcome, slot release and review delivery on all three. Start only on Dan's separate authorization. No pilot or new monitoring schedule was created.
