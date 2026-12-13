# Paid campaigns, ad restrictions and destinations

For an advertised video, check “pharmacy imagery” as well as drug names on each surface, including the final-URL page we control. Read “Advertised videos” before setup and every revision.

Read `Docs/memory/hub-ads.md`, `Docs/memory/hub-publishing.md`. Read `.claude/skills/_shared/VIDEO-RULES.md` in full before video, photo, thumbnail, cover, audio or publishing work. Read publishing.md for the organic prohibition. For editing read video-editing.md.

“No new Abs By AI ads” includes adaptations. Use organic content for future new work. SixPackAbs and client work keep their own instructions. Existing campaigns, published posts and approved schedules keep their recorded state unless Dan requests a change.

- Advertised videos: no Zepbound or GLP-1 imagery in title, description, thumbnail or ad text (Dan, 2026-11-18)
- No new Abs By AI ads (Dan, 2026-11-15)
- YouTube engagement & 1.2K views: Video Views Target CPV ($20 US + $20 Tier 1 In-Feed + paused 48h/<500 In-Stream rescue) + Demand Gen Subscribers ($10 US + $10 Tier 1); Geo Tier 2 & remarketing PAUSED (Dan, 2026-12-13; supersedes 2026-10-18/11-03/11-07)
- Google Ads final URLs within ad groups (Dan, 2026-10-05)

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
