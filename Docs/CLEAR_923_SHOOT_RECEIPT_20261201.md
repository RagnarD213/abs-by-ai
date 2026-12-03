# Clear 9/23 Raw Shoot Off Extreme: Receipt (2026-12-01)

- **Date:** 2026-12-01
- **Executed per:** `Handoffs/handoff-20261117-clear-923-shoot-from-extreme.md`
- **Authorization:** Dan, 2026-11-17 ("Put it on the Seagate and Google Drive") and 2026-12-01 (executed after DS-26, DS-29, and DS-32 were approved on 2026-11-30).
- **Result:** **COMPLETE: 68 raw files (209,124,371,538 bytes / 209.12 GB / 194.76 GiB) removed from Extreme** after fresh bit-for-bit SHA-256 verification against Seagate and checksum verification against Google Drive.

## Paths

- **Extreme (cleared of raw files; folder name kept):** `/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/`
- **Seagate copy (68 raw files verified):** `/Volumes/Expansion/Abs By AI Raw Footage/dan rose fitness 9:23 shoot - vsls, long form content, short form content/`
- **Google Drive copy (68 raw files verified):** `gdrive_backup:Abs By AI Raw Footage/dan rose fitness 9:23 shoot - vsls, long form content, short form content`
- **Saved verification lists on Extreme:** `/Volumes/Extreme/_backup-receipts/clear-923-shoot-20261201/`
  - `extreme-vs-seagate-sha256.tsv`: all 68 files with byte sizes and SHA-256 on both drives (68/68 `MATCH`)
  - `extreme-vs-drive-combined.txt`: `rclone check --combined` output (68 `=` lines, 0 mismatches or missing)
  - `extreme-vs-drive-rclone.log`: verbose `rclone check` log
  - `verified-files-list.txt`: exact sorted list of the 68 verified files removed
  - `summary.json` and `verify.log`: run metadata and timing log
- **Archive marker left in shoot folder:** `/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/RAW_FOOTAGE_ARCHIVED.txt`

## Pre-Flight Checks (All Passed Before Any Deletion)

1. **`pending_jobs()` (`Handoffs/video-editing/jobs.json` via `scripts/backup/nightly_footage.py`):**
   - Returned `[]` on both M6 and M2.
   - `DS-26` (Wispr Flow): `uploaded` (Dan approved R2 + revised X4 cover 2026-11-30; scheduled Jan 26, 2027 6 PM CT on all 4 platforms).
   - `DS-29` (Robot Lawn Mower): `uploaded` (Dan approved R1 + X5 cover 2026-11-30; scheduled Feb 6, 2027 9 AM CT on all 4 platforms; `Docs/DS29_SETUP_RECEIPT_20261130.md`).
   - `DS-32` (AI Job): `finalized` (Dan approved R2 as-is + X1 cover 2026-11-30; shared waitlist proposed Feb 6, 2027; `Docs/DS32_SETUP_RECEIPT_20261130.md`).
   - All earlier List 1 9/23 jobs (`WV-01`, `WV-01B`, `RO-10` through `RO-18`, `DS-27`, `DS-28`, `DS-30`, `DS-31`) are `finalized` or `uploaded`. VSL 2 (`WV-02`) was cancelled on 2026-11-17. List 2 SFL jobs (`SL-19`, `SL-23`, `SL-25`, `SL-37`) cut from finished long-form masters, not raw camera footage.
2. **`nightly_footage.py --status` on M2 + live fingerprint:**
   - Recorded status: `seagate_verified: 2026-10-07T20:51:47.803487-05:00`, `drive_verified: 2026-10-09T23:01:35.360999-05:00`, `fingerprint: 206f58a08142fe1336e82e659697efb83b5e86b388600504ee655c55bf4a14be`.
   - Live fingerprint of the 68 raw files on Extreme matched `206f58a08142fe1336e82e659697efb83b5e86b388600504ee655c55bf4a14be` before verification, after verification, and immediately prior to removal.
3. **No running work using the folder:**
   - `editcap.py status` (M6): `SRM-JV-R5`, `RA-18` active (`RA-20`, `RA-29` waiting); none use 9/23 raw footage.
   - `editcap.py status` (M2): `DS-45` (Mr Olympia Vacuum SFC R1, 11/13 green screen) active; does not use 9/23 raw footage.
   - `renderq.py status` (M6 and M2): only `SRM-JV-R5`, `RA-18`, and `DS-45` steps running/queued; none use 9/23 raw footage.
   - `AI_COORDINATION.md` ACTIVE: no active edit needs 9/23 raw footage.
   - `lsof +D` on the 9/23 Extreme folder: `0` open files (checked initially and re-checked immediately before removal); `ps aux | grep -i 9:23` returned empty.
4. **Live SHA-256 re-read (Extreme vs Seagate, run under `nohup` on M2):**
   - **File count:** `68` on Extreme = `68` non-dot files on Seagate (`34` `.MP4`, `34` `.XML`: `C1640`, `C1688` through `C1720`).
   - **Byte total:** `209,124,371,538` bytes on Extreme = `209,124,371,538` bytes on Seagate (`209.12 GB` / `194.76 GiB`).
   - **SHA-256 matches:** **68 / 68** (`0` mismatches, `0` missing). Elapsed: `247.2s` Extreme (~846 MB/s), `797.4s` Seagate (~262 MB/s).
5. **Google Drive checksum check (`rclone check --one-way --checksum --files-from verified-files-list.txt`):**
   - **Exit code:** `0` (`0 differences found`, `68 matching files`, `68` `=` lines in `--combined` output; full `rclone lsf -R --files-only` confirmed exact 68-file match with 0 missing and 0 extra). Elapsed: `243.1s`.

## Removal and What Stayed

- Removed **68** verified files one by one directly from `/Volumes/Extreme/_backup-receipts/clear-923-shoot-20261201/verified-files-list.txt` (`path.unlink()` only; never `rm -rf`).
- Verified `0` raw files remain (`nightly_footage.raw_files()` returns `[]`).
- **Retained in place:**
  - Folder name unchanged: `dan rose fitness 9:23 shoot - vsls, long form content, short form content`
  - `RAW_FOOTAGE_ARCHIVED.txt` with archive timestamp, Seagate path, Drive path, counts, exact bytes, receipt location, and restore/SHA-256 instructions.
  - 80 tiny roll sidecar files (`*.roll.json`, `*.roll.md`, `*.roll/contact.jpg`, `*.roll/words.json`, `*.MP4.audio_source.json`; `19,152,704` bytes / ~19.15 MB total) and macOS `._*` metadata files, consistent with the 8/28 shoot offload.

## Disk Space (`df -h /Volumes/Extreme`)

| Stage | Size | Used | Avail | Capacity |
| :--- | ---: | ---: | ---: | ---: |
| **Before** (2026-12-01 11:27 & 11:46 CT) | 3.6Ti | 3.6Ti | **8.3Gi** | 100% |
| **After** (2026-12-01 11:46 CT) | 3.6Ti | 3.4Ti | **203Gi** | 95% |

- **Raw files freed:** `209,124,371,538` bytes (`209.12 GB` / `194.76 GiB`).
- **Net available increase on Extreme:** `+194.7 GiB` (`8.3 GiB -> 203 GiB`).

## `nightly_footage.py --status` After Removal

State file on M2 (`~/Library/Application Support/Abs By AI/nightly-footage.json`) retains the verified record for the 9/23 shoot unchanged:

```json
"dan rose fitness 9:23 shoot - vsls, long form content, short form content": {
  "drive_verified": "2026-10-09T23:01:35.360999-05:00",
  "fingerprint": "206f58a08142fe1336e82e659697efb83b5e86b388600504ee655c55bf4a14be",
  "seagate_verified": "2026-10-07T20:51:47.803487-05:00"
}
```

## Reference Audit & Restore Note

> **How to restore if any historical edit or script ever needs a 9/23 raw roll again:**
> - **From Seagate Expansion (local on M2, fastest):**
>   `cp -p "/Volumes/Expansion/Abs By AI Raw Footage/dan rose fitness 9:23 shoot - vsls, long form content, short form content/<ROLL>.MP4" "/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/"`
> - **From Google Drive (via `rclone` on M2):**
>   `/Users/danielrose/bin/rclone copy "gdrive_backup:Abs By AI Raw Footage/dan rose fitness 9:23 shoot - vsls, long form content, short form content/<ROLL>.MP4" "/Volumes/Extreme/dan rose fitness 9:23 shoot - vsls, long form content, short form content/" --checksum`
> - **Verify integrity:** compare `shasum -a 256` against `/Volumes/Extreme/_backup-receipts/clear-923-shoot-20261201/extreme-vs-seagate-sha256.tsv`.
> - No other job's build folder was modified during this cleanup.

### Active / Tooling References
1. **`scripts/backup/nightly_footage.py:66,67,77,144,145`**: `SHOOTS` and `SHOOT_DATES` config entry for the 9/23 shoot (intentionally retained).
2. **`.claude/skills/_shared/renderq/bench10.py:32`** (and duplicate **`bench10 2.py:28`**): benchmark helper already points to `/Volumes/Expansion/Abs By AI Raw Footage/dan rose fitness 9:23 shoot - vsls, long form content, short form content/C1696.MP4` (archive-safe).

### Finished Build Folders (Untouched History)
Existing finished 9/23 build folders left completely untouched:
- **`/Volumes/Extreme/_edit_work/`:** `DS-30`, `RO-14`, `RO-15`, `RO-18`, `SL-12`, `SL-13`
- **`/Volumes/Expansion/_edit_work/`:** `DS-27`, `DS-30-setup`, `RO-18`, `SL-10`, `SL-19`
- **`/Users/danielrose/Projects/_edit_work/` (M2 internal):** `DS-26`, `DS-29`, `DS-32`

### Historical Finished-Edit Reference Scripts (`.claude/skills/` & `scripts/`, history only)
Reference scripts from completed edits (not live dependencies):
- `.claude/skills/longform-edit/reference/ro10/{edl.py:5, frames.py:7}`
- `.claude/skills/longform-edit/reference/ro11/edl.py:5`
- `.claude/skills/longform-edit/reference/ro12/{edl.py:15, words.py:5}`
- `.claude/skills/longform-edit/reference/ro13/edl.py:5`
- `.claude/skills/longform-edit/reference/ro14/{edl.py:5, hair_pre.py:11}`
- `.claude/skills/longform-edit/reference/ro15/frames.py:9`
- `.claude/skills/longform-edit/reference/ro16/{edl.py:5, frames.py:7}`
- `.claude/skills/longform-edit/reference/ro17/{edl.py:5, frames.py:7, hair_pre.py:11}`
- `.claude/skills/longform-edit/reference/ro18/frames.py:9`
- `.claude/skills/shorts/reference/calories-round3/lib.py:8`, `calories-round4/recipe/lib.py:8`, `calories-round5/recipe/lib.py:8`
- `.claude/skills/shorts/reference/ds27-r1/recipe/look.py:4`, `ds30-self-driving-car/prep.py:24`, `ds31-ai-homework/prep.py:9`
- `.claude/skills/shorts/reference/softblue-sl06/lib.py:8`, `softblue-sl07/lib.py:8`, `softblue-sl10/lib.py:10`, `softblue-sl13/lib.py:8`, `softblue-sl13/round2/lib.py:8`, `softblue-sl19/lib.py:9`
- `scripts/video/proofs/ro17_hyperframes.py:210` (isolated Oct 3 HyperFrames proof script)

### Clip Library Provenance (`Media/clip-library/catalog.json`, history only)
No clip-library entry points into `/Volumes/Extreme/dan rose fitness 9:23 shoot...`. Two entries record 9/23 shoot provenance history while their extracted clips live independently in the clip library:
- `B0730`: Dan's 9/23 iPhone Wispr Flow screen recording (synced to `C1719`).
- `B0731`: Dan's `C1719` 119.0 to 133.6 s Wispr Flow dictation clip (extracted from `RO-18/round4/assets/`).
