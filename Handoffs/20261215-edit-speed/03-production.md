# CONTENT and AD infrastructure | 3 of 4 | Repeated production and revisions

Follow [START.md](START.md). Implement items 6, 7, 8 and 9 across the active Claude and Codex workflows. Inspect actual entry points, including `.claude/skills/{ad-edit,longform-edit,website-video,client-vsl,revisions,shorts}`, Codex counterparts under `~/.codex/skills` and `shared/{assetsearch,cliplib,greenscreen-bg,hyperframes,cut,deliver,framecheck,qc_corpus,xreview}`. Keep one shared implementation where possible. Test a real workflow integration with isolated fixtures for each format. A new tool that existing editors never call is incomplete.

## 6. Reusable technical setup

Create versioned presets for supplement ads, recurring organic content and client sales videos. Bind to shoot, camera setup, presenter, offer or client, output format and approvals. Inherit compatible settings for sets, graphics layouts, audio setup, color references, key calibration and catalog searches. Support per-shot exceptions and current directions. Use existing approved components, never write marketing text or invent choices. Select new visual coverage according to the spoken point and preserve the existing variety and asset checks.

Keep client assets, decisions and footage isolated by client and project. No implicit transfer between clients. No copying one shoot's lighting, voice or key blindly to another. Preserve the editor's creative choices, current review milestones, the approved same-shoot master and separate ad versus organic output rules. Confirm overrides persist after restart. Show reuse, recalibration and rejection of a wrong-client or wrong-shoot preset with tests.

## 7. Replace changed sections instead of rebuilding the full video

Record dependencies by source range, trim, layout, timing, approved asset, key version, effect, font, graphic, audio mix, caption and output settings. Reuse verified, full-quality sections. Rebuild the affected section and any dependent neighbors, accounting for overlap, transitions, music, ducking, loudness, animation tails, subtitles and edits that move everything after a cut. Preserve unrelated sections. Reassemble with compatible boundaries and no added compression loss. Use full rebuild when timing or global dependencies require it. Retain prior approved masters and source selections untouched.

Test a caption-only correction, one background change, a replacement shot, an earlier trim shifting later cues, and three unrelated changes spread through a long timeline. Demonstrate no new key work for identical visible footage. Compare each result with a clean build, including exact frame count, lip sync, audio continuity, timing, transitions, quality and every relevant output format. On client work retain the original feedback and choices across rounds, show each requested change in context with the exact feedback and what changed, and keep the required clip picks before full rendering.

## 8. Eliminate duplicate technical work while preserving independent reviews

- Trace repeated steps by exact input bytes, time range, resolution, settings, method, software and version. Same label alone does not establish duplication. Separate required clean and captioned versions, failed checks, retries and genuinely identical requests.
- Consolidate equivalent frame extraction and measurements into a single decode where practical. Keep raw evidence private and immutable. Share only permitted neutral source data. Keep blind reviewers isolated from editor notes, conclusions, prior findings and one another. Never substitute stills or measurements for motion and listening.
- Run already-required independent checks concurrently where resources, approved routes and quotas allow. Preserve every assigned reviewer, client-specific check and retry. Never add a reviewer to test access. Retain completed results only for identical inputs where existing rules allow. A changed export must pass the full required exact-file checks and independent review, including audiovisual coverage. Preserve existing free-only account checks.
- Add early automatic checks for missing assets, wrong trims, caption alignment and safe areas, headroom, missing required disclosures, incorrect disclosures and graphic overlap. Keep real-photo credits and the small gray line only on generated people viewers could mistake for real. Respect approved choices. Catch preventable errors before full export.
- Run the existing regression corpus for any check change. Include negative cases for an altered output under the same filename, corrupt evidence, an incomplete reviewer response, a new reviewer assignment, stale captions, proxy leakage, missing motion or audio and a client choice mismatch. Demonstrate identical or better defect detection and report measured duplicate work removed.

## 9. Reduce setup effort on future shoots

Deliver a short practical filming card in the current shoot-preparation workflow and a reusable technical shoot record in ingest. Cover existing camera and floor marks, presenter distance, fixed exposure, white balance and lighting, a clean empty-screen recording, hand movement and difficult prop samples, and grouping videos by setup. No equipment purchase. Do not assign Dan a new task for this implementation or require a reshoot for existing footage.

Have ingest group compatible recordings and suggest a calibration from the same setup, verify against each new recording's difficult excerpts and recalibrate if lighting, position, wardrobe, props, shadows or edges differ. Use a safe normal path if an empty plate is missing. Validate grouping and deliberately changed settings on existing examples. Record which work was saved. Continue to [phase 4](04-archive.md).
