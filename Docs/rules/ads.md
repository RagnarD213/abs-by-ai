# Paid campaigns, ad restrictions and destinations

For an advertised video, check “pharmacy imagery” as well as drug names on each surface, including the final-URL page we control. Read “Advertised videos” before setup and every revision.

Read `Docs/memory/hub-ads.md`, `Docs/memory/hub-publishing.md`. Read `.claude/skills/_shared/VIDEO-RULES.md` in full before video, photo, thumbnail, cover, audio or publishing work. Read publishing.md for the organic prohibition. For editing read video-editing.md.

“No new Abs By AI ads” includes adaptations. Use organic content for future new work. SixPackAbs and client work keep their own instructions. Existing campaigns, published posts and approved schedules keep their recorded state unless Dan requests a change.

- All American Greens finished ads: auto-add to campaign 24652323751 (Dan, 2026-12-18)
- Advertised videos: no Zepbound or GLP-1 imagery in title, description, thumbnail or ad text (Dan, 2026-11-18)
- No new Abs By AI ads (Dan, 2026-11-15)
- YouTube engagement & 1.2K views: Video Views Target CPV ($20 US + $20 Tier 1 In-Feed + paused 48h/<500 In-Stream rescue) + Demand Gen Subscribers ($10 US + $10 Tier 1); Geo Tier 2 & remarketing PAUSED (Dan, 2026-12-13; supersedes 2026-10-18/11-03/11-07)
- Google Ads final URLs within ad groups (Dan, 2026-10-05)

## All American Greens finished ads: auto-add to campaign 24652323751 (Dan, 2026-12-18)

Standing rule for Claude, Codex, and Gemini. Whenever a new **All American Greens** paid video ad is finalized and uploaded Unlisted HD to YouTube with Dan's approved thumbnail installed, automatically add it to Google Ads Demand Gen campaign **`24652323751`** (`[AAG] [DGEN] [PURCHASE] MU 35-65+ | US excl Naperville | DR VSL Competitors`, account `342-717-0837`) in the matching ad group without waiting to ask Dan:

- **16:9 horizontal / long-form ads** go into ad group **`204592528764`** (`Long-Form 16x9 | In-Stream`, YouTube In-Stream ONLY).
- **9:16 vertical / short-form ads** go into ad group **`202992926797`** (`Shorts 9x16 | Shorts`, YouTube Shorts ONLY).
- Use `node scripts/ads/api/dgen-aag-add-ad.js --config <json>` (validateOnly dry run first, then `--apply`).
- Match the ad group domain (`https://shop.sixpackabs.com/pages/greens?utm_source=google&utm_medium=video_ad&utm_campaign=aag-<code>&utm_content=<16x9|9x16>-r<round>`), use business name `SixPackAbs.com`, square logo asset `449578767152`, and the button that matches the ad's promise (Dan, 2026-12-23, replaces `LEARN_MORE`): `WATCH_NOW` (`450017206626`) for an ad that promises the video, `START_NOW` (`401407635767`) for an ad that promises the quiz. Same rule for Great Again T ads. Check list: `Docs/AD_CTA_CHECK_20261223.md`.
- Keep all ad text ultra-conservative and tame: every headline, long headline, and description must pass `scripts/ads/ytads/lint.js` with `{ tame: true }`, with zero em or en dashes and zero medical, toxin, detox, weight-loss, hunger, or clickbait claims.
- Do not change campaign status, budget, bidding, exclusions, or `Optimized Targeting: OFF` when adding an ad. **Campaign `24652323751` is manually managed by Dan (2026-12-18):** never auto-pause ads, adjust bids, or change targeting. Morning Brief (`scripts/brief/aag_ad_watch.js`) flags any enabled ad above `$200` spend with `0` purchases and links Dan directly to it for manual review. Never publish paid ads organically (Unlisted YouTube only). Read back the created ad ID and policy status (`node scripts/ads/api/client.js policy 24652323751`). Memory: `aag-auto-add-ads-to-campaign`.

## Advertised videos: no Zepbound or GLP-1 imagery in title, description, thumbnail or ad text (Dan, 2026-11-18)

Standing rule for Claude and Codex. Google Ads disapproved the Zepbound engagement ads for restricted drug terms (again, Nov 18). So for any video that is, or will be, advertised: never put "Zepbound", other GLP-1 or pharmaceutical drug names, needles, syringes, pens, vials or pharmacy imagery in the YouTube/video title, description, thumbnail image or ad text (headlines, long headlines, descriptions, final-URL page text we control). Use a neutral title and thumbnail from the start (example: "Got Abs? You need to see this."). This applies at setup and in every revision, for every video that may get an "AT ·" engagement ad. Change a title, description or thumbnail to name the drug only once the video is no longer being advertised (all its ads removed or paused for good). The spoken words and in-film graphics are not changed by this rule; if Google flags the video itself, re-edit it slightly so it reads as a new file, and tell Dan the film's own content may still be a risk. Existing approved masters stay as they are. Memory: `ads-no-drug-terms-in-metadata`.

## No new Abs By AI ads (Dan, 2026-11-15)

Dan: "I don't want to do any more ads for Abs By AI." Stop new Abs By AI ad production, including raw ad cuts and vertical/square ad adaptations. Use organic content for the overnight test and future new work. This applies to Abs By AI; SixPackAbs and client work keep their own instructions. Existing campaigns, published posts and approved schedules keep their recorded state unless Dan requests a change.

## YouTube engagement & 1.2K views (Dan, 2026-12-13; supersedes 2026-10-18 / 2026-11-03 / 2026-11-07)

- **1.2K Views (long-form only, $40/day total):** Real Google Ads Video Views (Target CPV) campaigns, **In-Feed ONLY** by default, YouTube only, Presence targeting, Warm YT Viewers ($0.06 tCPV) + High-Intent Fitness Men ($0.05 tCPV), Optimized Targeting OFF: US ONLY (`24634217434`, $20/day) and Tier 1 (`24623167563`, $20/day, UK/CA/AU/NZ/IE, US excluded). Managed by `scripts/ads/ytads/video-views.js` + hourly Google Ads Script (`video-views-script.js` -> `/api/ytads/video-views/sync`): pauses at 1,200 live YouTube views, steps CPV +$0.01 every 6h if behind pace and underspending, auto-heals `APPROVED_LIMITED`/`DISAPPROVED` with fresh `r2` tame copy, and switches that geo's $20/day to its **Last-Resort In-Stream Rescue** campaign (`24627807761` US, `24627814454` Tier 1; both PAUSED by default) ONLY if a spotlight video is `>= 48h` old AND `< 500` views (72h 1.2K SLA).
- **Subscribers (long-form + Shorts, $20/day total):** Demand Gen `subs-us` (`24422704023` / `200521202857`, $10/day) and `subs-tier1` (`24163535721` / `199955027502`, $10/day), managed by `scripts/ads/ytads/v2.js` (`YTADS_V2=1` on Railway): Top 3 lowest cost/sub pruning + automatic `r2` policy self-healing.
- **Paused permanently:** Geo Tier 2 (`24122099676`, paused 2026-12-11 to protect organic Browse CTR), Demand Gen `[1.2K VIEWS]` (`24611435493`, `24611435691`, paused 2026-12-13), and both engagement remarketing campaigns (`24316408288`, `24437265255`). Detail: `Docs/YTADS.md`.

## Google Ads final URLs within ad groups (Dan, 2026-10-05)

- Every new ad must use a final URL on the same top-level domain as the existing ads in its ad group. Check the ad group's existing URLs before creating or editing an ad, and match them.
- If a final URL needs to change, update every ad in the affected ad group or campaign so their destinations stay consistent. Do not leave mixed website domains among active or paused ads.
