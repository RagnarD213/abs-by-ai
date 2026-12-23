# Handoff — approved Ad 3 square R2.1 to YouTube and Google Ads

> **SUPERSEDED 2026-09-16 by Dan’s later instruction to upload as-is.** Execute `handoff-20260916-ad3-square-upload-as-is.md`. Checker repair is separate in `handoff-20260916-video-checker-repair.md`; it must not delay the authorized upload. The older hold below is preserved as history, not current instructions.

**2026-09-16 · NOT EXECUTED.** Dan approved the full square R2.1 and requested this separate setup task. The approval is for the finished creative; the existing shared gate still has unresolved findings. Preserve that distinction. No uploads or account changes were made while preparing this handoff.

## Goal and scope

Set up the **approved full Ad 3 square R2.1** as an unlisted video on Abs by AI’s YouTube channel, then add this square asset to the existing Ad 3 Demand Gen ad groups, subject to the delivery checks below. Reuse the established title, description, thumbnail treatment, ad copy and destination variants. Keep the approved picture and audio unchanged. Do not publish organically, rebuild the ad, upload the optional short square, create new campaigns, or change budgets, bids or audiences.

Project root: `/Users/danielrose/Documents/Claude/Projects/Abs By AI`.

## Read first

1. This entire handoff, current `AGENTS.md` and `AI_COORDINATION.md`; check ownership before claiming setup.
2. `.claude/skills/ad-setup/SKILL.md` completely. This is an additional format for an existing ad; use its variant path, not first-time campaign setup. Prefer existing API scripts over UI.
3. `Muhammad Ad Videos/stop paying human trainers - ad 3/notes-square-r2.md`, including the new approval section, and `recipe-square-r2/verification/independent/r2_1-final-review.md` in that folder.
4. `.claude/skills/_shared/deliver/README.md`, `.claude/skills/_shared/audio/README.md`, `Docs/AD_VIDEO_IDS.md`, `Docs/DGEN_CONVERSION_CAMPAIGN.md`, `Docs/GOOGLE_ADS_API.md` and `scripts/ads/api/dgen-ads/ad3.json`.
5. Inspect the current upload/ad scripts and their arguments before calling them. Existing account IDs below are a recorded snapshot, not proof of current live state.

## Exact approved asset — do not substitute another export

Folder: `/Users/danielrose/Documents/Claude/Projects/Abs By AI/Muhammad Ad Videos/stop paying human trainers - ad 3/`

- **Master:** `stop paying human trainers | claude | 1x1 R2.1 | ad 3.mp4`
- **SHA-256:** `a46861e9d1e3c5f4f517f0b9018d5f129807b9b6f2408382a38492121788646b`
- 328,520,062 bytes; 1080×1080; 7,948 frames at 30000/1001 fps; 265.198267 seconds; H.264 High, yuv420p, BT.709, faststart; about 9.584 Mbps.
- Approved full vertical AAC stream copied exactly: MD5 `db408fd0bc0ba2a44245df947cb7e1f3`.
- Review: `stop paying human trainers | REVIEW 540p 1x1 | 1x1 R2.1 | ad 3.mp4` — review only, never the upload source.
- Motion proof: `stop paying human trainers | R1 vs R2.1 motion comparison | ad 3.mp4`.
- Evidence and recipe: `recipe-square-r2/`; native build `/Volumes/Extreme/_edit_work/ad3-sq-r2/`. Private recipe branch `codex/ad3-square-20260914`, build commit `e993a9f`.

R1 and the first rejected R2 must not be uploaded. The latter lost transition flashes and is preserved under `rejected-r2-missing-flashes/`. R2.1 restores all 142 flash frames. Tight tracking and all other approved content remain intact; 27 wider shots now hold horizontally.

The finished short stays unchanged: `stop paying human trainers | claude | 1x1 59s | ad 3.mp4`, SHA-256 `f317d2541916e5a8bc7d84a2204d6bfc771999929907df7bf0505818213e22a2`. No short-square upload is requested here.

## Dan’s approval and remaining checks

Dan, 2026-09-16:

> This looks excellent, really great work here. The wide shots look far better than what Claude was doing with that movement tracking around and the tight shots, where you kept that movement. Everything looks great with that ad.

This resolves the outstanding creative/motion approval. Do not ask him to approve the same edit again. It does **not** create a missing gate PASS or establish Google policy eligibility.

Existing exact-file evidence: structural QC 20/20; verbatim audio PASS; independent review complete, with no remaining new defect at the documented inspection scales. Shared delivery gate v1.2.0 remains **24 measured PASS, 3 N/A, 2 FAIL, 6 NOT MEASURED**, overall FAIL:

- Baked app-label template matching: 139 low/missing matches, zero wrong labels; supporting native inspection exists.
- An uncertain inherited bathroom-scene concern at 74.074 and 77.744 seconds (shirt lifted, downward look at belly). This is a review finding, not a confirmed policy violation. Dan approved the whole creative after receiving the report; no separate ruling on platform policy was obtained.
- Four unmeasured shared framing rows plus caption clearance/sync limitations; this compositor uses PNG captions and the shared tools cannot measure all these cases. Separate checks support them but do not erase the missing rows.

**Before upload:** verify the exact master hash and current shared-gate requirements. Resolve the measurement gaps through the existing quality workflow where possible, without altering approved media or weakening thresholds. Complete any current policy assessment needed for the inherited scene. If the required PASS cannot be obtained, report the concrete blocker and needed decision; do not bypass an upload check, forge a stamp, invent an exception mechanism, or treat creative approval as a waiver. A change to shared gate code, thresholds or settings requires the entire regression corpus before commit. Re-render only if Dan authorizes a new creative revision. Preserve the editor AAC.

## Existing setup to reuse and verify live

- YouTube channel **Abs by AI**, ID `UC236gjadarHAhEhOMYNGJ9g`.
- Demand Gen campaign **24243839443**.
- Ad 3 groups: `/start` **199782847163**; home **199360345839**.
- Most recent documented campaign budget is **$40/day**, budget ID `15862488218`. Older skill text says $20/day. **Read the live value and preserve it**, along with status, bidding, audiences and destination settings.
- Existing videos: clean 16:9 `86jbUhqBTUQ`; full vertical `xlC-tigurnA`; short vertical `-wTErCSi640`. Preserve these ads and assets.
- Superseded smoke-overlay 16:9 `QWW1oumpNg4` has paused ads; do not reactivate it merely because the config still contains it.
- Failed upload husk `J-fOMvEJwDs` is not a usable asset. Do not delete it as part of this task.

Do not assume that no square exists: inspect the channel, Ads inventory and local logs first. Reuse a verified existing upload of this exact export if already present, and avoid duplicate ads on retry.

## Execution sequence

1. Verify the master identity and resolve the delivery prerequisite above. Check current official Google specifications when assessing placement eligibility; do not infer paid placement rules from organic Shorts classification.
2. Read current YouTube/Ads state and record pre-change IDs/settings. Check destination URLs, redirects and tracking parameters against the existing working Ad 3 ads.
3. Prepare upload metadata using title **Stop Paying Human Trainers! Use AI Instead** and existing `youtube-description.md` in the Ad 3 folder. Speech and duration are unchanged; review existing chapters rather than commissioning another transcription. Reuse the approved Ad 3 thumbnail and verify the actual file/readability. Keep required AI disclosure consistent with the content and current API support.
4. Use `scripts/youtube/upload.js` with the exact master, **unlisted**, category 26, not made for kids and the appropriate synthetic-content disclosure. Inspect current CLI syntax first. Use `scripts/youtube/set-thumbnail.js` for the approved thumbnail. Wait for successful processing and verify channel, title, privacy, duration, resolution, thumbnail and embeddability. If an upload fails, inspect for a partial upload before retrying.
5. Add only this square video through `scripts/ads/api/dgen-add-ad.js` and an appropriately scoped config. Inspect idempotency: the base `ad3.json` contains old videos, including the superseded paused one. A run must not recreate or enable them. First run validate-only/dry-run; inspect the proposed **two new ads in the existing groups**, one per destination. Apply only the intended variant. Use a unique square-R2.1 version label and UTM consistent with existing naming. Keep all existing copy unchanged unless the API rejects a specific field.
6. Read back both ad resource IDs, video asset, group, destination, UTM, status and policy review state. Confirm no unrelated ads were paused/re-enabled and campaign budget/bidding/audiences stayed unchanged. Check YouTube playback and both landing pages. If Google is still reviewing, report that accurately; do not claim eligibility before approval.
7. Update `Docs/AD_VIDEO_IDS.md`, `Docs/DGEN_CONVERSION_CAMPAIGN.md`, the maintained Ad 3 config and setup records with actual IDs and readback evidence. Follow project commit/delivery rules for non-sensitive operational changes. Keep footage, photos, secrets and private trial evidence out of the public repository. Retire this handoff only when setup is complete; if blocked, record the exact blocker and next action.

No editor messaging, dashboard row, public organic post, other ad upload or campaign spending change is included. Handle any policy follow-up using the normal ad-setup workflow and truthful pending status.

## Next action and starter prompt

**Recommended model: GPT-6 Astra, High effort.**

Read `/Users/danielrose/Documents/Claude/Projects/Abs By AI/Handoffs/handoff-20260916-ad3-square-youtube-google-ads.md` completely and execute the Ad 3 square setup. Use only the exact Dan-approved R2.1 master. Resolve the documented delivery-gate prerequisite honestly, then upload unlisted to YouTube and add the square variant to the two existing Ad 3 Google Ads groups. Preserve the approved audio, finished short and current campaign settings. Verify live readbacks and record the resulting IDs; do not duplicate existing assets or bypass failed checks.

## Execution attempt — 2026-09-16, Codex 01a0aab8

Preflight completed; **upload held at the required delivery gate**. Exact master hash confirmed; current verifier refuses the recorded FAIL. No media, gate or account mutations. Live budget $40/day, six enabled Ad 3 ads APPROVED/REVIEWED, two superseded ads still PAUSED. Metadata dry run passed; no matching Ad 3 square found. Operational summary: `Docs/AD3_SQUARE_SETUP_20260916.md`. Full private assessment, readbacks and prepared metadata: `output/ad3-square-setup-20260916/ASSESSMENT.md` and `setup-manifest.json`. Next: repair unsupported measurements through the shared workflow and resolve the retained source-content concern before the exact-file PASS and upload. If resolution needs a creative change, obtain Dan’s authorization for that revision. This handoff remains open.
