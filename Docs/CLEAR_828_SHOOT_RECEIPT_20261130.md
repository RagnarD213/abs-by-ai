# Clear 8/28 Raw Shoot Off Extreme: Receipt (2026-11-30)

- **Date:** 2026-11-30
- **Executed per:** `Handoffs/handoff-20261117-clear-828-shoot-from-extreme.md`
- **Authorization:** Dan, 2026-11-17 ("Put it on the Seagate and Google Drive") and 2026-11-30 (move the whole 8/28 shoot now; DS-25 is scheduled/uploaded and RO-09 is blocked awaiting narration).
- **Result:** **COMPLETE: 207 raw files (244,972,919,458 bytes / 244.97 GB / 228.15 GiB) removed from Extreme** after fresh bit-for-bit SHA-256 verification against Seagate and checksum verification against Google Drive.

## Paths

- **Extreme (cleared of raw files; folder name kept):** `/Volumes/Extreme/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/`
- **Seagate copy (207 raw files verified):** `/Volumes/Expansion/Abs By AI Raw Footage/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/`
- **Google Drive copy (207 raw files verified):** `gdrive_backup:Abs By AI Raw Footage/abs by ai 8／28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content` *(note the fullwidth solidus `／` in `8／28` on Drive, matching `scripts/backup/nightly_footage.py`)*
- **Saved verification lists on Extreme:** `/Volumes/Extreme/_backup-receipts/clear-828-shoot-20261130/`
  - `extreme-vs-seagate-sha256.tsv`: all 207 files with byte sizes and SHA-256 on both drives (all `MATCH`)
  - `extreme-vs-drive-combined.txt`: `rclone check --combined` output (207 `=` lines, 0 mismatches or missing)
  - `extreme-vs-drive-rclone.log`: verbose `rclone check` log
  - `verified-files-list.txt`: exact sorted list of the 207 verified files removed
  - `summary.json` and `verify.log`: run metadata and timing log
- **Archive marker left in shoot folder:** `/Volumes/Extreme/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/RAW_FOOTAGE_ARCHIVED.txt`

## Pre-Flight Checks (All Passed Before Any Deletion)

1. **`pending_jobs()` (`Handoffs/video-editing/jobs.json` via `scripts/backup/nightly_footage.py`):**
   - Returned `['RO-09']` only, with `RO-09` in state `blocked` (2026-11-30: awaiting script + narration/A-roll).
   - `DS-25` confirmed `uploaded` (2026-11-29).
2. **`nightly_footage.py --status` on M2 + live fingerprint:**
   - Recorded status: `seagate_verified: 2026-10-07T22:47:27.516157-05:00`, `drive_verified: 2026-10-09T23:14:01.593848-05:00`, `fingerprint: 7bfa74359ab391b316ad9955f9d1545dcf5eb96fa47cd46504c5e0065739b745`.
   - Live fingerprint of the 207 raw files on Extreme matched `7bfa74359ab391b316ad9955f9d1545dcf5eb96fa47cd46504c5e0065739b745` before verification, after verification, and immediately prior to removal.
3. **No running work using the folder:**
   - `editcap.py status` (M2): only `WV-06` (`11/13` shoot, `C1904`) active; `editcap.py status` (M6): only `SRM-JV-R5` active.
   - `renderq.py status` (M2): 0 of 8 cores in use, all slots free.
   - `AI_COORDINATION.md` ACTIVE: no active edit needs 8/28 raw footage (`DS-26` and `DS-32` are `9/23`, `RO-39` and `WV-06` are `11/13`, `RO-09` is blocked).
   - `lsof +D` on the 8/28 Extreme folder: 0 open files (re-checked immediately before deletion).
   - Existing unrelated `rclone` cleanup copy on M2 (`DS-42` from Seagate to Drive) left untouched.
4. **Live SHA-256 re-read (Extreme vs Seagate, run under `nohup` on M2):**
   - **File count:** 207 on Extreme = 207 non-dot files on Seagate (`.mp4`: 52, `.xml`: 84, `.lrv`: 36, `.insv`: 26, `.thm`: 9).
   - **Byte total:** `244,972,919,458` bytes on Extreme = `244,972,919,458` bytes on Seagate (244.97 GB / 228.15 GiB).
   - **SHA-256 matches:** **207 / 207** (`0` mismatches, `0` missing). Elapsed: `283.2s` Extreme (~865 MB/s), `971.0s` Seagate (~252 MB/s).
5. **Google Drive checksum check (`rclone check --one-way --checksum --files-from verified-files-list.txt`):**
   - **Exit code:** `0` (`0 differences found`, `207 matching files`, `207 =` in `--combined` output). Elapsed: `280.4s`.

## Removal and What Stayed

- Removed **207** files one by one directly from the verified receipt list (`path.unlink()` only; no `rm -rf`).
- Verified `0` raw files remain in the shoot folder (`nightly_footage.raw_files()` returns `[]`).
- **Retained in place:**
  - Folder name unchanged: `abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content`
  - `RAW_FOOTAGE_ARCHIVED.txt` with date, Seagate path, Drive path, counts, byte total, and restore/SHA-256 instructions.
  - 320 roll sidecar files (`*.roll.json`, `*.roll.md`, `*.roll/contact.jpg`, `*.roll/words.json`, `*.MP4.audio_source.json`, ~32.17 MB total) and macOS `._*` metadata files, consistent with prior shoot offloads.

## Disk Space (`df -h /Volumes/Extreme`)

| Stage | Size | Used | Avail | Capacity |
| :--- | ---: | ---: | ---: | ---: |
| **Before** (2026-11-30 12:56 CT) | 3.6Ti | 3.5Ti | **101Gi** | 98% |
| **After** (2026-11-30 13:16 CT) | 3.6Ti | 3.3Ti | **317Gi** | 92% |

- **Raw files freed:** `244,972,919,458` bytes (`244.97 GB` / `228.15 GiB`).
- **Net available increase on Extreme:** `+216 GiB` (`101 GiB -> 317 GiB`; difference reflects concurrent unrelated `WV-06` working files written on Extreme during the 20-minute run).

## `nightly_footage.py --status` After Removal

State file on M2 (`~/Library/Application Support/Abs By AI/nightly-footage.json`) retains the verified record for the 8/28 shoot unchanged:

```json
"abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content": {
  "drive_verified": "2026-10-09T23:14:01.593848-05:00",
  "fingerprint": "7bfa74359ab391b316ad9955f9d1545dcf5eb96fa47cd46504c5e0065739b745",
  "seagate_verified": "2026-10-07T22:47:27.516157-05:00"
}
```

## RO-09 Restore Note Added

Added a restore section with full SHA-256 hashes and Seagate/Drive copy paths to `Handoffs/video-editing/RO-09-pushup-masterclass.md` covering `main camera/C1680.MP4`, `C1681.MP4`, `C1684.MP4`, `regular gopro 1/GOPR0044.MP4` (plus chapter-2 continuation `GP010044.MP4`), `regular gopro 2/GH010276.MP4`, `GH010277.MP4`, and their camera sidecars (`.XML`, `.THM`, `.LRV`). Level 1 (`10:15` shoot `C1732.MP4`) remains on Extreme.

## Reference Audit (`.claude/skills`, `scripts/`, `Media/clip-library/catalog.json`)

### Live / Active References
1. **`.claude/skills/_shared/audio/selftest.sh:49`**: `R828="/Volumes/Extreme/abs by ai 8:28 shoot | jeff | dan | ads, dedicated shorts, b roll, scripted long form content/main camera"`. **Already archive-safe:** its `roll()` helper (line 57) automatically falls back to `/Volumes/Expansion/Abs By AI Raw Footage/...` when a file is not on Extreme.
2. **`scripts/backup/nightly_footage.py:62,63,76`**: `SHOOTS` and `SHOOT_DATES` config entry for the 8/28 shoot (maps local name to Drive fullwidth `8／28` name; intentionally retained).

### Historical Finished-Edit Reference Scripts (`.claude/skills/`, 27 files / 33 hits)
Reference build scripts and metadata from completed edits (not live dependencies):
- `.claude/skills/ad-edit/reference/ra04/ra01lib.py:18`, `s01_env.py:6`
- `.claude/skills/ad-edit/reference/ra05/ra01lib.py:18`, `round2/ra01lib.py:18`
- `.claude/skills/ad-edit/reference/ra06/ra01lib.py:18`, `s06_split.py:16`, `s11_broll_look.py:10`, `round3/s06_split.py:16`, `round3/s06b_split_bake.py:13`, `round3/s06c_split_luts.py:10`, `round4/ra01lib.py:18`, `round4/s06_split.py:16`, `round4/s06_split16.py:15`, `round4/s_sheet06.py:79`
- `.claude/skills/ad-edit/reference/ra07/round2/ra01lib.py:18`
- `.claude/skills/ad-edit/reference/ra09/ra01lib.py:18`
- `.claude/skills/ad-edit/reference/ra12/ra01lib.py:18`
- `.claude/skills/ad-edit/reference/ra13/round2/lav_selection.json:2`, `roll.json:9,10,43,319`
- `.claude/skills/ad-edit/reference/ra14/ra01lib.py:18`, `s00_source.sh:4`, `s01_env.py:6`, `round2/ra01lib.py:18`, `round3/ra01lib.py:18`
- `.claude/skills/ad-edit/reference/ra15/round3/ra01lib.py:18`
- `.claude/skills/longform-edit/reference/ro07/broll_cuts.py:6`
- `.claude/skills/shorts/reference/ds17-r4/build.py:8`, `r4_opening.py:18`
- `.claude/skills/website-video/reference/recipe/edl.py:9`, `rev3/edl.py:9`

### Clip Library Source Provenance (`Media/clip-library/catalog.json`, history only)
18 catalog entries record 8/28 raw source paths as provenance history (their extracted library clips live independently in the clip library): `B0431`, `B0432`, `B0433`, `B0449`, `B0450`, `B0451`, `B0457`, `B0546`, `B0547`, `B0753`, `B0754`, `B0756`, `B0765`, `B0766`, `B0767`, `B0768`, `B0769`, `B0770`.
