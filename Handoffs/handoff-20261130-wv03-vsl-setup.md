# Great Again T VSL setup

**WV-03 · Main Great Again T sales page · Dan starts Gemini 4 Neon with High thinking in the official Antigravity app on the M6.**

On November 30, 2026, after reviewing the full cut and the final revisions, Dan said “OK. Approved. Gemini handoff for setup”. Round 16 is the finalized edit. Setup is open. Read the project `AGENTS.md` and use the current Great Again T Shopify funnel workflow.

## Approved master

| Item | Verified source |
| --- | --- |
| M6 MP4 for use in setup | `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Videos to Review/Great Again T VSL AD R16 - Full Film.mp4` |
| M2 finalized MP4 and SRT | `/Volumes/Expansion/_edit_work/WV-03/round16/delivery/Great Again T VSL AD R16 - FINAL.mp4` and the matching `.srt`. Access these directly on the M2 over SSH. |
| MP4 identity | 1,216,518,441 bytes. SHA-256 `e058f3f2158b101cdccec2d4e8da9f3baea9cb78c8f1ed36419c850a900abc50` |
| SRT identity | 88,892 bytes and 1,804 cues. SHA-256 `4427ce451a5190a0a0ccab46c6b0da45f642bdb5cc7e4a460d643fc9f2a9adb1` |
| Format | 23:44.356 at **1.0×**. Vertical 1080 × 1920 at 30000/1001 fps, H.264 with stereo 48 kHz AAC and burned-in English captions. |
| Review reference | [Local Round 16 review](http://127.0.0.1:9848/) |

Preserve the approved mobile studies scene, the gray **Dramatization - AI-Generated Animation** disclosure on realistic AI person scenes and the factory dramatization, the real-physique photo credits, the ingredient art without AI badges, the stabilized tablet push-in, the Soft Blue Light CTA, caption timing, original narration and the buying pause. Keep the master at 1.0×.

## Current page and exact offer cue

- On November 30, the [live sales page](https://shop.sixpackabs.com/pages/great-again-t) returned HTTP 200 with `noindex`. The JavaScript it actually served used `video:null` and `revealAt:0`. The live slot shows a static placeholder. No upload, selected backup poster or main VSL host is recorded for this master. Recheck the live state, theme, media library, Drive and any active funnel owner before turning up a second copy.
- The theme creates an inline native video element and expects `CFG.video.phone`, optionally `CFG.video.desk`, and `CFG.video.poster`. The existing behavior is muted autoplay with a “Tap for sound” control that restarts the film from the beginning when the viewer opts into sound. A direct playable media source is required for the current player. The upsells' Unlisted YouTube URLs are useful hosting context if the funnel owner chooses an iframe player for this placement.
- The approved subtitle starts **“so if you” at 00:16:23.917** and **“tap the button” at 00:16:25.685**. Start staging with `revealAt: 983.917` seconds. Verify the actual button appears on the first invitation phrase and is available by “tap the button”. Preserve the existing `?offer=1` path and end-of-video fallback.
- Use the source generator `.claude/skills/design-sales-page/reference/gat-letter/build_live.py` and coordinate with the existing owner of the current GAT theme and checkout. Read the [sales-page build receipt](../Docs/GAT_SALES_PAGE_BUILD_RECEIPT_20261117.md) for generation and routing. Compare against the current theme before regenerating. Keep the order-link behavior, pricing, analytics and funnel launch setting as configured.

## Setup sequence

1. Verify the master and SRT hashes. Find the existing private Google Drive backup path, reuse an exact copy if present, and verify the stored files against the supplied hashes. Check for an authorized private host asset before uploading. Use the current GAT funnel hosting decision and test inline mobile streaming and byte-range seeking. Keep paid API and new service spend at $0. If the only compatible route needs a new subscription or unapproved expense, report that dependency. Use neutral host metadata such as **Great Again T | Daniel Rose**. The film has realistic synthetic footage. If the selected host is YouTube, set altered content to **Yes**, keep the asset **Unlisted** for staging, and verify the setting and embedding before relying on the asset. [YouTube disclosure guidance](https://support.google.com/youtube/answer/14328491)
2. Create **one clean backup poster** for the muted-autoplay player. Use accurate founder likeness and authentic product imagery, and set any headline in code. Install the fallback directly in the staging player. This placement follows the autoplay website rule and needs no blind picks. If the funnel owner instead chooses a customer-visible click-to-play placement, follow the project's blind thumbnail rule before installing its cover.
3. Stage the player on the correct Great Again T sales page in the existing theme preview. Test on a 390 px phone viewport first, then desktop. Check muted autoplay and the blocked-autoplay fallback, tap-for-sound restart, caption readability with one caption layer, seek/recovery, the 16:23.917 reveal and the actual order-page link. Archive the SRT separately unless the player has a reason to use it. Keep automated playback silent. Finish with every test player paused and the review ready for Dan's deliberate sound-enabled Play click.
4. Carry the release findings below to the funnel owner. Complete staging and log the verified launch dependency or queue state using the existing Great Again T rollout. Live customer placement, the launch switch, public posting and paid campaigns need the existing rollout authorization. Save one setup receipt with the media ID or URI, backup proof, poster path and hash, reveal timestamp, phone/desktop evidence, existing owner and actual staging or rollout state. Mark the video uploaded only after a verified upload of the exact asset to the chosen host. Mark a launch scheduled only after a real schedule is confirmed.

## Release findings to carry

- The exact Round 16 independent picture review passed. The film clock, all 66,768 AAC packets and the SRT match Round 15. Browser playback on the private review was verified silently. See the M2 `round16/checks/independent-review.md`, `private-review-receipt.md` and `exact-packet-verification.json`.
- The exact-file audio gate still flags the inherited voice tone (mean error 2.65 dB and peak band error 8.86 dB against its reference). The scoped website check also reported a quiet second at 20:49 inside the intentional 20:48.247–20:51.417 buying pause and used a 1920 × 1080 format preset against the approved 1080 × 1920 master. See `round16/checks/scoped-website-checks.json` and `round16/work/audio.log`. Verify the actual vertical player, preserve the timed pause and carry the open tone finding forward. Creative approval and the independent picture pass are distinct from a release pass. Resolve or obtain the applicable disposition for any open release finding before live enablement.
- Use Gemini only in the official app. Use the app's native built-in generation for the backup poster. Dan starts this handoff himself. Keep the master and narration locked during setup.

## Starter prompt

> Start Great Again T VSL Setup on my M6. Read `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261130-wv03-vsl-setup.md`. I approved the exact WV-03 Round 16 master at 1.0×. Verify and back up the approved files, make one backup poster, then stage the muted-autoplay sales-page player with the offer reveal at 16:23.917. Test the customer player on phone and desktop, carry forward the release findings, and report the exact host, embed, backup and launch status. Keep setup in staging until the existing rollout is authorized and spend $0 extra.
