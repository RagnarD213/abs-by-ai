# Nightly cleanup of finished edit folders (jobarchive)

Dan, 2026-11-14: keep both Macs' fast drives free so edits always run on the internal drive or the Extreme.

Every night at 2:15 AM a LaunchAgent (`com.absbyai.jobarchive`) on each Mac runs `jobarchive.py run --until 8`:
- It looks at `~/Projects/_edit_work`, `~/_edit_work` and, on the Mac the Extreme is plugged into (the M2),
  `/Volumes/Extreme/_edit_work`. On the M6 it also checks `/Volumes/SSK SSD/_edit_work`. Drives shared over the cable (the M6's SMB mounts) are left to the M2.
- It moves a folder to `/Volumes/Expansion/_finished_edit_jobs/<mac>-<drive>/<JOB>/` only when nothing in it
  changed for 14 days and nothing still uses it (see the script's docstring for every keep rule: edit cap,
  render queue, running processes, review on the board or edit cap, keep.txt, and any skill, script, rule
  or clip-library catalog that points at it).
- It removes the original only after every file is re-read from the Seagate (bypassing the disk cache) with a
  matching SHA-256. Symlinks are listed in the job's `.jobarchive-manifest.json`, not copied (exFAT).
- It warns (log + Mac notification on the M6) when a drive drops under 150 GB free.

Commands: `scan` (dry run), `run`, `list`, `restore JOB [--to DIR]`, `install`, `selftest`.
The LaunchAgent runs a private copy at `~/.absbyai-jobarchive/jobarchive.py`; after editing the script, re-run
`install` on each Mac (`scp` it to the M2 first). Log: `~/.absbyai-jobarchive/jobarchive.log`.

To keep a folder forever, add its name to `keep.txt` beside this file.

## Safety repair, November 14, 2026

The installed program pins the actual Expansion volume UUID at installation. It checks that identity
before/during verification, compares the complete file set and hashes, and writes, syncs and reads back
the full manifest and archive index before source removal. A retry preserves an existing full manifest.
Review protection no longer expires with age; both the repository and installed keep lists apply.

A verified archive is retained together with its source until an independent second copy is verified.
Record an existing second-copy path by original source path in the private
`~/.absbyai-jobarchive/verified-second-copies.json` mapping; every removal rehashes that actual copy.
The copy cannot be the source, inside the source, or on the archive volume. No old sources or destinations
are cleaned automatically by this repair. Unknown reference evidence blocks removal.

Restore verifies the original complete manifest and recreates recorded links. An unresolved link
returns an error and is not a completed restore. Tests: `python3 jobarchive.py selftest` from this source folder.
The installed nightly program runs at 2:15 AM; a successful installation is not a verified overnight run.

## Verified native ranges, December 15

M2 owns the private native-index.json in the existing private installation. The nightly M2 job refreshes it from the finished-job index and verified manifests after normal processing. Run keyvault.py index on M2 for an index-only refresh. No cleanup is needed. Old presenter filenames are candidates only. Require a source-specific native-key.json with byte checks, take bounds, settings, absolute frames, calibration, framing, alpha, proof, project and scope before any hit.

For new calibrated recipes use keypieces.retained with visible.plan spans, a framing constraint and a proof callback. It checks the local range first, then requests only a matching verified piece over SSH, then builds local gaps. Check each callback against the actual recipe on the SSD. An ungraded presenter and its proof can be indexed in place by the normal archive. For a separately cleared completed range outside that archive use keyvault.put only on M2 with its existing verified sidecar. Never run it against an active job. Added bytes are limited to 1 TB decimal including partial files. The native store uses flat files on the verified Expansion volume. Existing archives, second copies, holds and removal policy are independent.

Rollback switches are ~/.absbyai-jobarchive/reuse.off for lookup and nightly indexing and EDIT_NO_ARCHIVE=1 for individual sessions. Restored files are working copies, never approval. Preserve all prior masters and use normal checks.
