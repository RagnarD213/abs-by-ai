AD | All American Greens Upsell 1: Pre-Paid Packs
# Website setup for Codex on the M6

Prepared December 16, 2026. Recommended model is GPT-6.3 Astra, High effort. Dan starts the setup in a separate chat. This document alone does not launch work or authorize an upload. Follow the scope of his actual starter. The suggested starter requests one Unlisted YouTube upload, a backup image and a tested website preview. Leave the live storefront and checkout unchanged. This is the first post-purchase offer, not an acquisition ad or public channel release.

## Approval and media

Dan approved the two inserts and assembly first. After reviewing the full private Round 5 cut on December 16, he wrote

> Okay this looks good. Give me the handoff for setup. This video will be going on the website. Actually do we even need setup? Do we just need to upload this to YouTube as an unlisted video or is any thumbnail even necessary here?

Use the locked, original-speed export. No alternate cut, new editing round, re-encoding, audio or caption change. The M2 was the sole editing Mac. M6 has the verified delivery copy.

- M6 folder `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Codex Ad Videos/All American Greens Upsell 1 - Pre-Paid Packs/`
- `AAG Upsell 1 AD R5 - FINAL.mp4`, 494,850,034 bytes, SHA-256 `919210f7054fcc7f7bbe3c0b3eb50dfc6321b557e37ab46ac9f22c9f4a911120`. 1080 × 1920, 30000/1001 fps, 556.589 s, H.264, stereo AAC at 48 kHz.
- `AAG Upsell 1 AD R5 - English captions.srt`, 34,677 bytes, SHA-256 `e57b6eff1edc74b31dac3b81db72663ef02d7b5763700ee4a18485788655b988`. Keep as a sidecar. English captions are already visible throughout the picture. Avoid duplicate captions.
- Read `ROUND-5-APPROVAL.json` and `ROUND-5-DELIVERY.md` beside them. Production originals over SSH on m2 under `/Volumes/Extreme/_edit_work/WV-09/r5/` include `WV-09 R5 full 1080p.mp4`, `gate/film.srt`, `plan/full-approval.json`, `gate/REVIEW.md`, `film/identity.json` and the preserved excerpt `page/media/Pre-Paid-Packs-R5.mp4`. No review service is needed for setup.
- Retain the approved belt and poolside sequence at 0:25.926 to 0:31.932, its small disclosure and all other Round 4 picture, audio, prices, graphics and ending. The small elbow crop at 8:32 is unchanged. Private Astra and Neon picture and sound reviews completed. Astra passed. Neon reported two problems disproved on the exact master, see M2 `../round5/xreview/answers.json` and `gate/findings-check.json`. Original automatic delivery and audio checks returned FAIL. The documented exceptions and missing measurements remain recorded, including voice comparison, planned silent close, presenter framing, cuts, fade and text timing. No new technical pass is implied. Do not rerun reviews on identical bytes or change the approved file. Preserve the existing reviewer restrictions and receipts.

## First checks

Read current AGENTS.md, the relevant sections of Docs/rules/video-editing.md on setup and final approval, publishing.md, ads.md, thumbnails-covers.md, ai-generation.md, handoffs-and-models.md and the full .claude/skills/_shared/VIDEO-RULES.md. Follow the website autoplay branch and the standing silent testing instructions in ~/.codex/notes/standing-task-authorizations.md. Use the live rules in effect at setup. Read AI_COORDINATION.md, the release ledger and current Git state. Check for an existing upload, backup, fallback image, setup receipt or active funnel owner before creating anything. Verify both sizes and SHA-256 above. Use only approved wording verbatim. No marketing writing or new headline. Extra spend $0.

[First upsell page](https://shop.sixpackabs.com/pages/greens-offer-1) on December 16 served a 9:16 stage, the shared `aag-presentation.jpg` still and “Tap for sound”. Both served scripts had empty YouTube, MP4, phone and desktop fields for `upsell-1` and `revealAt: 0`. The player is wired for muted inline autoplay and a tap restarts from zero with sound. The video has not been connected. No thumbnail pick is pending. Check current served files again.

## Hosting and fallback image

1. Use the Daniel Rose channel, @danrosefit, `UC236gjadarHAhEhOMYNGJ9g`, after verifying it against the current account. Check Studio uploads, drafts, channel inventory, local receipts and backup folders by title, runtime, original filename, file size and recorded digest. Resume existing verified work. Never upload twice. Historical hosting reference only, [website setup receipt](../Docs/WV03_VSL_SETUP_RECEIPT_20261130.md). Never copy its product, ID or timing.
2. Keep verified M2 and M6 originals. Verify the private media backup according to the website workflow, including master, SRT and final fallback art. If Dan authorizes a Drive backup, use the existing restricted folder, verify the copy by size and checksum, no public sharing. Record any pending backup separately. Keep review materials private.
3. For the authorized upload use **Unlisted** from the beginning, allow embedding, suppress subscriber notices, use English, general audience (not made for kids) and the appropriate altered-content setting for realistic generated scenes. Use exactly “All American Greens Upsell 1: Pre-Paid Packs” for the title. Leave optional description and tags blank unless Dan has supplied approved text. No pinned comment, social posts, ad campaign, organic page, playlist, schedule, waitlist or public release. Read back channel, file details, processing, HD, visibility, embeddability and language. Verify playback signed out and exactly one visible caption layer.
4. Make one clean fallback image, installed without a selection round. Use the approved presenter and accurate product reference, compose for the vertical stage, leave the sound control clear. Use an included route only and typeset any approved title in code. No new copy. Use the same design for the YouTube preview and the website poster with suitable crops. Check the actual served YouTube image and page poster. The website's separate poster is visible while the iframe is hidden, so changing YouTube alone does not replace it. [YouTube thumbnail reference](https://support.google.com/youtube/answer/72431?hl=en).

## Website preview and verification

Use a private isolated preview from the latest verified theme and source. See [funnel build record](../Docs/AAG_FUNNEL_LIVE_BUILD_RECEIPT_20261209.md) for architecture only. Check for changes since that build, particularly the later payment recovery and single-unit offers. Do not run a broad deploy, overwrite concurrent edits, edit the live theme, open checkout, place orders or submit transactions.

- In a staging copy of `scripts/greens-funnel/build_live.py`, populate only `CFG['videos']['upsell-1']` with the verified YouTube ID, poster and reveal time. Leave alternative video sources blank. The generator writes the configuration into multiple scripts. Check the actual page uses the correct ID through `scripts/greens-funnel/live/aag-upgrades.js` and shared `live/aag.js`. The upsell template currently prints `assets/presentation.jpg` directly. Point just step 1's template image to its own vertical fallback and verify the asset resolves. Never replace the shared image across the funnel. The build generator can remove existing aag files, so isolate its output, compare changes and keep a rollback copy.
- Keep the full written offer, choices and skip links immediately accessible. The upper offer card should appear during the spoken presentation. Use the established funnel cue if one exists. Otherwise stage **459.192 seconds (7:39.192)** as a proposed timing, when Dan starts explaining the optional checkbox. Verify the card by the checkbox instruction at 7:42.495 and the first scroll instruction at 7:50.403. Check again at 8:58.671. This is a staging recommendation, not a new decision by Dan. Preserve the ended fallback and ensure muted preview time alone never reveals the card.
- Verify three additional tubs at $177, six at $199 selected by default and nine at $299. The $67 monthly option is initially unchecked for recurring buyers and absent for one-time buyers. Preserve the existing purchase flow, decline path, approved wording, variant logic and tracking. Use test fixtures only.
- On phone and desktop test muted autoplay, blocked autoplay with `?noautoplay=1`, cold load, fit, legibility, tap restart, seeking, pause, offer timing and ending. Use silent isolated testing with no speaker playback. Check the sound transition through instrumented player events or silent capture. Never change Mac volume or unmute playing media in automated checks. Verify pause before leaving normal sound ready for the owner. Ensure the staging preview works without an order token or real purchase, remains private and is reachable on M6.

## Closeout

Save a dated setup receipt under Docs with master and poster verification, backup state, Studio and watch links, embed ID, read-back results, timing and device evidence, preview link, exact staged changes and remaining rollout step. Verify the original live page remains unchanged. Reconcile the existing edit queue and Drive status for WV-09 under the website completion rule. Keep finalized until the required setup checks succeed. Do not mark a preview as live or scheduled. Update the handoff index and only your own coordination entry. Report the verified state with the preview first and leave live rollout to Dan.

## Suggested starter

```text
AD | All American Greens Upsell 1: Pre-Paid Packs
Start now on the M6. Read /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261216-wv09-aag-pre-paid-packs-website-setup.md. Upload the approved cut to YouTube as Unlisted, install one backup image and test the first upsell in preview. Keep the live site unchanged.
```
