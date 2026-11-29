# Space cleanup receipt, 2026-11-29 (M6 internal, M2 internal, and Extreme)

Executed November 29, 2026 from the M6 (using SSH to the M2 for M2 internal, Extreme, and Expansion).
Action logs and SHA-256 manifests are saved in `~/space_cleanup_20261129/` on the M6 and `/Volumes/Expansion/_cleanup_logs_20261129/` on the M2.

## Before and after free space (`df -h`)

| Drive | Free before | Target | Free after | Notes |
| --- | ---: | ---: | ---: | --- |
| **M6 internal (`/`)** | 6.9 GiB | >= 100 GiB | **88 GiB** | **130.1 GiB** freed on M6; active Joint Vigor R27 (`SRM-JV-R5`) wrote ~49 GiB of new build/review output during the run |
| **M2 internal (`/`)** | 68 GiB (63 GiB mid-run) | >= 100 GiB | **196 GiB** | **125.5 GiB** freed; target exceeded by 96 GiB |
| **Extreme (on M2)** | 13 GiB | >= 250 GiB | **269 GiB** | **299.2 GiB** freed from inactive `.npy`/`.npz` caches, minus ~62.2 GiB used as independent second copies for M6 archives; target exceeded by 19 GiB |
| **Expansion (on M2)** | 12 TiB | Archive destination | **12 TiB** | Holds primary verified archives and manifests |

## What was cleared or archived

### 1. M6 internal (130.05 GiB total recovered)

1. **Rebuildable caches and disposable downloads (11.15 GiB, 497 items; log: `m6-phase1-deleted.txt`):**
   - Rebuildable `.npy` chroma-key caches in inactive M6 `~/Projects/_edit_work/WV-07/key` (8.94 GiB; `WV-07` runs on M2 Expansion).
   - Already-installed `~/Downloads/Antigravity.dmg` (231 MiB; `/Applications/Antigravity.app` verified present).
   - Exact SHA-256 duplicate `~/Downloads/IMG_1086 2.MOV` (108 MiB; matched `~/Downloads/IMG_1086.MOV`).
   - Disposable browser/app caches in `~/Library/Caches/` (`Google`, `Mozilla`, `Firefox`, `com.google.GeminiMacOS`, `claude-cli-nodejs`).
2. **Verified-clean stale git worktrees and inactive `.npy` caches (20.77 GiB; logs: `m6-phase2-deleted.txt`, `m6-phase3-worktrees.txt`):**
   - 16 clean (`git status --porcelain` empty) stale Codex worktrees under `~/.codex/worktrees/` from Oct 5 to Nov 5 (12.07 GiB), removed with `git worktree remove` and `git worktree prune`.
   - 7 additional clean stale git worktrees on M6 (`~/Library/Caches/absbyai-git-sync/{ds109-r4-integration,integration}`, `~/Projects/_edit_prep/DS-108-git`, `~/Projects/_edit_work/sl21-cover-records`, `~/Projects/_four_content_r2`, `~/Projects/_infra_worktrees/two-mac-20261114`, `~/Projects/_infra_worktrees/two-mac-publish-20261114`; 5.95 GiB). `DS41-git` was dirty and was left untouched.
   - Rebuildable `.npy`/`.npz` caches in inactive `~/Projects/_edit_work/DS-98-blind` (1.47 GiB) and `~/Projects/_edit_work/SL-36` (1.58 GiB).
3. **SHA-256 verified exact duplicates removed from M6 (35.94 GiB; logs: `m6-phase4-verified-dups.txt`, `m6-phase5-wv07-plates.txt`):**
   - `~/Projects/_edit_work/DS-98-blind/footage/` (15.56 GiB, 7 files): every file matched its Extreme source path in `VERIFIED.json` by SHA-256 before removal.
   - `~/Projects/_edit_work/WV-03/{round5,round7,round8}/` (~9.0 GiB, 397 files): every removed file matched `/Volumes/Extreme/_edit_work/WV-03/` by SHA-256.
   - `~/Projects/_edit_work/WV-07/key/plates/` (11.44 GiB, 32 `.mov` files): every removed file matched `/Volumes/Expansion/_edit_work/WV-07/key/plates/` by SHA-256.
4. **Dual-copy SHA-256 verified archives moved off M6 (62.19 GiB; manifests: `manifest-SRM-JV-R5-clean.json`, `manifest-SRM-JV-R5-head.json`, `manifest-DS-98-blind.json`):**
   - Verified zero open file handles (`lsof`), zero references in active `SRM-JV-R5/full_f2/production/r27`, and zero review-server symlinks pointing into these folders before archiving.
   - Each folder was copied to **two independent volumes** (Expansion and Extreme), hashed across all regular files on all three copies with macOS `F_NOCACHE` direct reread on Expansion, verified 100% identical, and had its `.jobarchive-manifest.json` written to both destinations before removing the M6 copy:
     - `SRM-JV-R5-clean` (4.96 GiB, 2 files) -> `/Volumes/Expansion/_finished_edit_jobs/m6-internal/SRM-JV-R5-clean` and `/Volumes/Extreme/_edit_work/SRM-goldenroots-jointvigor/m6-archive-20261129/SRM-JV-R5-clean`
     - `SRM-JV-R5-head` (46.75 GiB, 11,317 files) -> `/Volumes/Expansion/_finished_edit_jobs/m6-internal/SRM-JV-R5-head` and `/Volumes/Extreme/_edit_work/SRM-goldenroots-jointvigor/m6-archive-20261129/SRM-JV-R5-head`
     - `DS-98-blind` (10.48 GiB, 12,637 files) -> `/Volumes/Expansion/_finished_edit_jobs/m6-internal/DS-98-blind` and `/Volumes/Extreme/_edit_work/DS-98-blind-storage/m6-archive-20261129/DS-98-blind`

### 2. Extreme on M2 (299.15 GiB recovered)

- Removed **299.15 GiB** (321.21 GB, 13,873 files) of rebuildable `.npy`/`.npz` green-screen key caches from inactive/finished jobs on `/Volumes/Extreme/_edit_work/`: `DS-106` (125.36 GB), `DS-107` (107.46 GB), `DS-40-codex` (70.59 GB), `RO-22` (8.57 GB), `REALDEMOS-B08` (7.03 GB), `SL-13` (2.86 GB), `REALDEMOS-B05` (0.46 GB), and `ds40` (0.19 GB). Log: `/Volumes/Expansion/_cleanup_logs_20261129/extreme-npy-deleted.txt`.
- No active jobs (`WV-06`, `WV-03`, `RO-39`, `WV-05`, `SRM-goldenroots-jointvigor`) were touched.

### 3. M2 internal (125.50 GiB recovered)

- Removed **125.50 GiB** (9,149 files) of rebuildable `.npy`/`.npz` caches from inactive/finished jobs in `/Users/danielrose/Projects/_edit_work/`: `SRM-JV-LEAD` (120.64 GiB, idle 22.9 days, already flagged `MOVE` by `jobarchive.py scan`), `SL-21` (3.64 GiB), `DS-39` (0.97 GiB), and `DS-34` (0.18 GiB). Log: `/Volumes/Expansion/_cleanup_logs_20261129/m2-internal-npy-deleted.txt`.

## Verification and protected items

- **Protected untouched:** `SRM-JV-R5` (Joint Vigor R27 active on M6), `WV-03` (Expansion and Extreme), `WV-05` (Extreme and all 97 differing files in M6 `~/Projects/_edit_work/WV-05.moved-to-m2-20261119`), `WV-06` (active on M2 Extreme), `WV-07` (Expansion), `RO-39`, `DS-25`, all raw camera shoot folders, all chat histories (`~/.codex/sessions`, `~/.claude/projects`), and all `AbsByAI Reviews` folders.
- **Active edits verified uninterrupted:** Joint Vigor R27 (`SRM-JV-R5` on M6), `WV-06` and `WV-03` delivery gates on M2 continued running cleanly throughout.
- **Live review servers verified HTTP 200:** `:9831` (WV-03 R9), `:9840` (RO-39), `:9845` (DS-25), `:9878` (WV-07 R1), `:9879` (WV-06 R1), and `:18901` (DS-98 R2).

## Shortfall and deferred candidates (for after Joint Vigor R27 finishes)

- M6 internal ended at **88 GiB** free (12 GiB shy of the 100 GiB target solely because active Joint Vigor R27 wrote ~49 GiB of new build/review output during cleanup).
- **Deferred (protected while Joint Vigor R27 is active):** `~/Projects/_edit_work/SRM-JV-R5/r27-runs/full-f2-r27-v9..v14-20261127` (**163.5 GiB** of superseded R27 iterations). Once Joint Vigor R27 is finished and approved, archiving or deleting those superseded run directories will immediately push M6 above 250 GiB free.
- **Also deferred (not needed today):** `~/.codex/video-trials/DS-98` (16.85 GiB), `~/Library/Application Support/AbsByAI Reviews` (46.8 GiB), and dirty worktree `~/Projects/_edit_work/DS41-git` (0.84 GiB).
