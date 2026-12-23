# Joint Vigor VSL R4: collect the AI clips from Flow (Codex or Grokbot)

Category: AD (client VSL, Goldenroots Naturals). Job SRM-JV-R4. Written 2026-11-16 by Claude (Opus 5.5), the editor.

**Dan's authorization:** Dan asked for this edit and set the rule that any step Claude can't do goes to Codex and Grokbot. Do the whole step without asking him. It needs no spend: the clips are already generated on Dan's Google AI subscription.

## Blocked step
Claude's Chrome stopped saving any downloads from flow.google.com after 15:23 today, probably because of Chrome's "automatic downloads" block. Flow says "downloaded", but nothing reaches ~/Downloads.

## Do
1. **Unblock Chrome downloads.** In Dan's Chrome on the M6, open Site settings for flow.google.com and set Automatic downloads to Allow. If that is not possible, use your own browser signed in to Dan's Google account.
2. **Download the chosen takes.** Open the Flow project "SRM-JV-R4 AI clips" (https://flow.google.com/project/27c372ba-6b32-4b88-ac41-2904cbaf0e03). For each need listed in `/Volumes/Extreme/_edit_work/SRM-goldenroots-jointvigor/claude-r4/ai/INDEX.json`, download its start frame and every take at full resolution, as MP4 / PNG.
3. **Save them.** Put each file in `/Volumes/Extreme/_edit_work/SRM-goldenroots-jointvigor/claude-r4/ai/<id>/incoming/`, using the take name INDEX.json gives. Check each file with ffprobe.
4. **Hand back.** Write `ai/COLLECTED.json` listing each file, its size and its SHA-256. Claude's AI-clips agent then gates, reviews and files them.

Do not judge or edit the clips. Do not send anything to the client.

## Collection completed by Codex, 2026-11-16

The index expanded during collection to 18 needs and 37 takes. All 37 original MP4s and all 37 1080p exports were saved to their M2 `ai/<id>/incoming/` folders. All required start frames were preserved as original JPEGs plus pixel-identical PNG conversions; repeated-title candidates are retained, with opening-frame identity matches in the receipt. Nothing was quality-approved or sent to the client.

Canonical receipt on M2: `/Volumes/Extreme/_edit_work/SRM-goldenroots-jointvigor/claude-r4/ai/COLLECTED.json`. It lists all 140 media-file copies, byte sizes, SHA-256, ffprobe records and provenance. All 74 video files are preserved in the existing source archive, merged into the M2 register under `clip_library.catalog_lock()`, and verified against full-file Drive downloads. The first AI-1 pair retains the originating editor's rejected-frame disposition; other takes await Claude's gates and independent review. No usable library IDs were assigned.

M6 receipt mirror: [COLLECTED.json](/Users/danrrose/Projects/_edit_work/SRM-JV-R4-collect/ai/COLLECTED.json). Claude can continue with the canonical receipt now. No further collection action is needed from Dan or Grokbot.

## Follow-up: 12 v2 start-frame candidate images collected, 2026-11-16

Collected the 12 existing original **1K JPEG images only**, two each for AI-3, AI-4, AI-7, AI-8, AI-B4-2 and AI-B4-4, identified by the current INDEX `start_image_v2_candidates`. Saved them on M2 as `ai/<id>/incoming/<id>-start-v2-candidate-<uuid8>.jpg`. All are 1376×768; the original bytes were preserved. No videos or new generations were requested and no image judgment was performed.

All 12 originals are preserved in `07 AI Generation Source Archive`, with source IDs, original paths, Flow asset URLs, collection times and unreviewed dispositions. The M2 source register was merged under `clip_library.catalog_lock()` without replacing other jobs. Incoming, archive and full downloaded Drive copies all passed SHA-256 verification; the Drive source register was read back. No usable keeper IDs were assigned, and the usable catalog remained unchanged.

The canonical `ai/COLLECTED.json` now contains 152 file entries; the previous 140 entries and 37-take collection were preserved unchanged. Its `start_image_v2_collection` section records this follow-up. Exact names, sizes, SHA-256 and archive/Drive references are also in `ai/v2-images-manifest.json`, with checks in `ai/v2-images-verification.json`. M6 report mirror: [v2 image collection report](/Users/danrrose/Projects/_edit_work/SRM-JV-R4-collect/ai/v2-images-collection-report.md).

Chrome Site Settings for `https://flow.google.com` already showed **Automatic downloads: Allow**. Verified it; no setting change was needed. All 12 image downloads reached Downloads successfully.

Collection and filing are complete. The originating Claude agent can continue its existing candidate review from the canonical files; no collection action is needed from Dan.


## Follow-up: nine retake videos collected, archived and verified, 2026-11-16

Collected the nine VIDEO takes specifically requested from `flow_video_titles_retakes`: AI-B4-1a-t2, AI-B4-1b-t2, AI-B4-3a-t2, AI-B4-3b-t2, N1-t2, N3-t3, N3-t4, N2-t3 and N2-t4. Each is in its canonical M2 `ai/<id>/incoming/` folder as `<take>-original-720p.mp4` and `<take>.mp4` (Flow 1080p export). The original files are untouched. Duplicate-title pairs follow displayed/batch order; titles, unique download suffixes and ZIP members are recorded. The preexisting jar original in Downloads was reused. No incoming retake files or retake receipt entries had been saved by the failed attempt.

All 18 files passed byte-size, SHA-256 and ffprobe checks, including fresh ffprobe runs on the canonical M2 copies. All 18 have source archive references in `07 AI Generation Source Archive`; the M2 source register was merged under `clip_library.catalog_lock()` and read back from Drive. Every file's complete Drive download matched its SHA-256. Existing unrelated register entries were preserved. The current human catalog exists; no unreviewed take was added to the usable catalog and no keeper IDs were assigned. No clip judgment, playback review, editing, generation, additional spend or client communication occurred.

The canonical `ai/COLLECTED.json` now has 170 entries, preserving the earlier 152 file entries unchanged. The full listed collection is 46 takes, with 46 original MP4s and 46 1080p exports; no listed original or 1080p export is missing. The `video_retakes_collection` section holds this follow-up's reconciliation and archive IDs. Evidence: `ai/retakes-manifest.json`, `ai/retakes-verification.json`, `ai/retakes-final-audit.json` and `ai/retakes-download-cleanup.json`.

After rechecking their canonical copies, removed 135 matching task downloads and ZIPs from M6 Downloads, including older collections and the duplicate jar download, freeing 878,052,954 bytes. Unrelated downloads were preserved. No known task downloads remain. M6 receipt mirror: [COLLECTED.json](/Users/danrrose/Projects/_edit_work/SRM-JV-R4-collect/ai/COLLECTED.json).

Collection and source filing are complete. The originating Claude editor can continue the existing gates and independent review using the canonical files; Dan has no collection action to take.


## Follow-up: blocked v2 videos and v3/wedding starts collected, 2026-11-16

Resumed the exact blocked collection in `ai/v2-videos-v3-starts-collection-status.json` after the screen was unlocked. Collected all 30 requested files: original 720p MP4 and Flow 1080p MP4 for AI-4-t3/t4, AI-7-t3/t4, AI-8-t3/t4, AI-B4-2a-t2/2b-t2 and AI-B4-4a-t2/4b-t2; plus two original 1K JPEG starts each for AI-3 v3 and A1 through A4. Saved all files in the canonical M2 `ai/<need>/incoming/` folders. Repeated-title pairs retain displayed ZIP-member order and download suffixes. No generation, spend, editing or media judgment occurred.

All 30 files passed ffprobe metadata checks, byte-size and SHA-256 verification on canonical and archive copies, and full-file Drive download hash checks. All are archived and registered as unreviewed in `07 AI Generation Source Archive`; the complete register read/merge/atomic-write transaction used the M2 `clip_library.catalog_lock()`. Unrelated entries were preserved and the Drive register was read back. The current human catalog exists. No unreviewed sources were added to the usable catalog and no keeper IDs were assigned.

The status is now `collected`. `ai/COLLECTED.json` contains 200 file entries, preserving the previous 170 unchanged, with this follow-up in `video_v2_and_start_candidates_collection`. The manifest, verification, cleanup receipt and final audit use the prefix `ai/v2-videos-v3-starts-`. After rechecking canonical and archive hashes, removed 22 matching Downloads files and ZIPs, freeing 148,449,369 bytes; unrelated downloads were preserved. Verified temporary media copies on both Macs were also removed.

M6 mirrors: [collection report](/Users/danrrose/Projects/_edit_work/SRM-JV-R4-collect/ai/v2-videos-v3-starts-collection-report.md), [COLLECTED.json](/Users/danrrose/Projects/_edit_work/SRM-JV-R4-collect/ai/COLLECTED.json). Collection and source filing are complete. The originating Claude editor can continue its existing gates and independent review; no collection action is needed from Dan.


## Follow-up: ten November 17 videos collected, archived and verified

Collected A1-t1/t2, A2-t1/t2, A3-t1/t2, A4-t1/t2 and AI-3-t3/t4 from the same Flow project. Each is saved in the canonical M2 `ai/<need>/incoming/` folder as `<take>-original-720p.mp4` plus `<take>.mp4` (Flow 1080p export). Matching used the requested titles/prompts, November 17 creation date and displayed batch/ZIP-member order; download suffixes are recorded. No media judgment, editing, generation, spend or client communication occurred.

All 20 files passed ffprobe metadata checks and canonical/archive/full-file Drive SHA-256 verification. All are archived and registered as unreviewed in `07 AI Generation Source Archive`; the complete register read/merge/atomic-write transaction used M2 `clip_library.catalog_lock()`, preserved unrelated entries and read back the Drive register. The current human catalog exists. No unreviewed source was promoted and no keeper IDs were assigned.

`ai/COLLECTED.json` now holds 220 file entries, preserving the previous 200 unchanged. This follow-up is in `wedding_motion_collection`; evidence files use `ai/wedding-motion-`. After rechecking canonical and archive copies, deleted 15 matching Downloads files/ZIPs, freeing 139,752,728 bytes. Unrelated downloads were preserved and no known downloads for this collection remain.

M6 mirrors: [collection report](/Users/danrrose/Projects/_edit_work/SRM-JV-R4-collect/ai/wedding-motion-collection-report.md), [COLLECTED.json](/Users/danrrose/Projects/_edit_work/SRM-JV-R4-collect/ai/COLLECTED.json). Collection and source filing are complete; the originating editor can continue existing gates and independent review. No collection action is needed from Dan.

## Follow-up: A2-t3 and A2-t4 collected, November 17

Collected the two newest VIDEO takes from “Slow, serious, realistic moment at a wedding...” as untouched original 720p plus Flow 1080p exports. Displayed batch/ZIP-member order assigns b398d5a0 to A2-t3 and 1d6d6c42 to A2-t4. All four files are in canonical M2 `ai/A2/incoming/`, archived and registered unreviewed with M2 `clip_library.catalog_lock()`, and verified by canonical/archive/full downloaded Drive SHA-256. The Drive source register was read back and unrelated entries preserved. No media judgment or usable-catalog promotion occurred.

`ai/COLLECTED.json` now holds 224 entries, preserving the previous 220. Evidence uses the `ai/a2-retakes-` prefix. Deleted the three verified Downloads files (one original ZIP and two 1080p MP4s), freeing 26,615,561 bytes; unrelated downloads remain untouched. Collection and filing are complete. M6 report: [A2 retakes collection report](/Users/danrrose/Projects/_edit_work/SRM-JV-R4-collect/ai/a2-retakes-collection-report.md). The originating editor may continue the existing gates and independent review; Dan has no collection action.
