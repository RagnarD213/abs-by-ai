---
name: seagate-expansion-corrupting
description: 2026-12-21 the Seagate (Expansion, M2) silently corrupts stored files; never count it as a backup until rescued and reformatted
metadata:
  type: project
---

On 2026-12-21 the 24 TB Seagate "Expansion" (exFAT) was found with 24 unopenable folders and files whose contents changed after a verified copy (C1697.MP4 from the 9/23 shoot had an exFAT directory entry written into the middle; archived edit files had blanked ends). Same size and date, so only a checksum shows it.

**Why:** size or name checks pass on damaged files, and a repair or new writes can destroy what is still recoverable.
**How to apply:** no writes, deletes, fsck or erase until its contents are copied to a new drive and checked by hash. The Google Drive copies of all camera shoots passed on 2026-12-21. `com.absbyai.jobarchive` was booted out on both Macs and must be reloaded (`launchctl bootstrap`) only after the drive is replaced. Evidence: `~/space_cleanup_20261221/` on the M2.
