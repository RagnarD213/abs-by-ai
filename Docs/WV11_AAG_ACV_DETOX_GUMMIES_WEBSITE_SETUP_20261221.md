# WV-11 All American Greens Upsell 3 (ACV Detox Gummies): website setup receipt, 2026-12-21

Status: UPLOADED and installed live. Owner: Claude, M6. Dan approved the full Round 13 film on 2026-12-21.

## YouTube
- Unlisted: https://youtu.be/1FVZds6k1fQ (`1FVZds6k1fQ`), channel Daniel Rose. Title "Take Your Results To The Next Level", empty description.
- Embedding on, not made for kids, AI use No, subscriber notification off. SRT kept private, not uploaded.
- Signed-out checks: isUnlisted true, playable, 8:15, qualities 144p to 1080p.
- Master: `AAG Upsell 3 AD R13 - FINAL.mp4`, 617856777 bytes, sha256 `5cee587182f624f1e28795c834c14d39a4f27db8d339e09302a60bab1815961a`.
- Thumbnail installed through Studio (API quota was exhausted); public readback 1280x720, mean pixel difference under 1.

## Offer page
- Live: https://shop.sixpackabs.com/pages/greens-offer-3 , theme 196663869762.
- Four files only: `assets/aag.js`, `assets/aag-upgrades.js` (upsell-3 video entry), `assets/aag-offer-3-poster.jpg` (new), `templates/page.aag-upsell-3.liquid` (poster image and dimensions).
- `revealAt` 386.15, the start of "Today you can add one for just $39".
- Readback hashes match the staged files. Layout, aag-pay.js and upsell 1, 2 and 4 templates are unchanged.
- Source synced: `scripts/greens-funnel/build_live.py`, `scripts/greens-funnel/live/offer-3-poster.jpg`. Its build produces an identical offer 3 template and passes the mystery guard.
- The generator still omits `launched: true` and the live-mode check now in the live scripts (older drift). Never push a full generated build until that is reconciled.

## Verified live
| Check | Phone 375x812 | Desktop 1440x900 |
|---|---|---|
| Muted autoplay with Tap for sound | pass | pass |
| Tap restarts from 0 with sound on | pass | pass |
| Offer card hidden before the cue | 384.3 s | 384.3 s |
| Offer card appears | 386.25 s | 386.40 s |
| No sideways overflow | pass | pass |

- Live phone: card stays hidden while muted past the cue; video plays to the end (495.42 s); prices $39, $89, $149.
- No product name above the reveal section in the page source. `launched` true, no noindex. Sales, offers 1, 2, 4 and order pages return 200; other video IDs unchanged.
- Decline to offer 4 tested only on an isolated local copy. No buyer session, order, charge or token.
- Tests ran at player volume 0 or muted.
- Headless Chrome stalls after a jump on this video and on live offer 4 alike, so timing was measured in the normal browser pane.

## Rollback
`~/.absbyai-editroute/wv11-setup/rollback/` on the M6 holds the pre-change live files. Restore only the three changed files.

No public release, ad, campaign, schedule or other upload.
