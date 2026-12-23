# Celebrity Diets R6: YouTube and engagement-ad receipt

Verified November 15, 2026. Dan approved the final video and yellow single-line Choice 4, then explicitly authorized upload, one new ad in every engagement campaign, pausing other ads and re-enabling every engagement campaign.

- YouTube: https://youtu.be/cbWKs5CuQd0 (Daniel Rose channel UC236gjadarHAhEhOMYNGJ9g, same as the original). Unlisted, 1080p HD processed, 8:43, not made for kids, AI-use Yes verified in Studio. Automatic chapters and concepts disabled so new terms are not appended to the description.
- Original upload OFObz4wuj0k was read back Private at execution time; it was not changed by this upload phase.
- Exact video: 304,604,222 bytes, SHA-256 `31d66e34bbb033a23c95df000e40d23580cce29cded83795b64b08c06e2628eb`. Uploaded byte count matches owner file.
- Exact approved thumbnail: SHA-256 `54ec6f2ae3dc1e34b198a6a7a368034e9d8dabb84bac3f3d134d79f3d447fd50`, 385,682 bytes. Served 1280x720 thumbnail compared with approved file: mean channel difference 2.082/255 after YouTube recompression.
- Title: Reacting to Celebrity Diets. Description and tags read back exactly (tag order normalized). No medication names, weight-loss medication terms or result promises in title, description, tags or new ad copy. Existing ad copy mostly retained; lines asserting what celebrities skipped or got wrong replaced with neutral topic descriptions. Standard and tame ad-copy lint passed.
- Google Ads account 342-717-0837: six new ads, exactly one per campaign as requested. All 145 other nonremoved engagement ads are Paused; 61 were enabled and paused in this step. All six campaigns Enabled after ad readback, with budgets unchanged at $75/day total. Non-engagement campaigns were not changed. Long-form in-feed-only preferences verified.
- This one-off instruction includes legacy remarketing campaign 24169507109, previously retired; its existing ad group 203082125721 was also enabled. For each two-group remarketing campaign, its existing website-visitor group was selected (higher prior 30-day spend), leaving the other group's existing ads paused. No audience or targeting edits. This one-ad-per-campaign request does not change the standing future-video automation.

| Campaign | Ad group | New ad | Readback |
|---|---|---|---|
| 24122099676 | 197884856303 | 831657291087 | Enabled, review pending |
| 24316408288 | 200887799219 | 831657291108 | Enabled, review pending |
| 24422704023 | 201123318425 | 831657291111 | Enabled, review pending |
| 24437265255 | 201297112505 | 831657291114 | Enabled, review pending |
| 24169507109 | 203082125721 | 831657291093 | Enabled, review pending |
| 24163535721 | 206274722584 | 831657291090 | Enabled, review pending |

All six new ads report REVIEW_IN_PROGRESS / UNKNOWN, with no reported policy topics yet. This is submission and activation, not a claim of Google approval or unrestricted delivery. The actual approved video still contains medication references.

Local evidence: `/Users/danrrose/Projects/_edit_work/RO24-thumbnail-r6/upload/` (YouTube readback, copy audit, API operations and results, all-ad and campaign final readbacks, Studio proof). The API client logged mutations in its normal ledger. PostHog annotation was attempted but returned HTTP 403; no access settings changed.

## Public release, November 15 follow-up

Dan explicitly requested public visibility after seeing the video was absent from the channel. Changed cbWKs5CuQd0 from Unlisted to Public in YouTube Studio, with All changes saved confirmed. This is an explicit override of the normal unlisted ad-upload default, not a second upload. Registered a per-video manual_setup_complete skip event so the public-feed ad creator does not add extra ads beyond the six Dan requested. Existing ads and clean metadata are preserved.
