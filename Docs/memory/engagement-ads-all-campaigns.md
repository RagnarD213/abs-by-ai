---
name: engagement-ads-all-campaigns
description: "2026-12-13 V3: [1.2K VIEWS] moved off Demand Gen to separate US ($20/d) + Tier 1 ($20/d) In-Feed Video Views (Target CPV) campaigns + paused 48h/<500 In-Stream Rescue; [SUBSCRIBERS] stays on 2 Demand Gen campaigns ($10/d each) with auto r2 policy self-heal; Geo Tier 2 permanently PAUSED"
metadata:
  type: feedback
  modified: 2026-12-21T10:04:00-06:00
---

Updated 2026-12-21 (7-day check complete): Real Video Views In-Feed went 3 for 3 on clean fitness videos (`-YVGqBSwpZM` 1,617, `4a55jDzpPL0` 2,401, `JcHZYuqyn0M` 1,708 views) at $0.017 to $0.040/view (~10x cheaper than Demand Gen, 0 Tier 2, 0 policy flags). Two videos were silently shadow-throttled to 0 impressions despite showing `APPROVED` across In-Feed, In-Stream Rescue, and Subscribers: `qvNGMIko6qQ` (TRT, testosterone, hormones metadata + shirtless split thumbnail; unlisted and drafted off sixpackabs.com) and `TsFfHZvQHx0` (car crash dashcam footage and crash/death/accident metadata; kept public on YouTube, skipped in `skiplist.json`). Server-side REST API (`routes.js` + `video-views.js`) creates `VIDEO_RESPONSIVE_AD`s with `SixPackAbs.com` + logo asset `447257134735` while the hourly script owns campaign/adGroup status.

Updated 2026-12-13 (Dan): Demand Gen `[1.2K VIEWS]` (`24611435493` US, `24611435691` Tier 1) switched to `YOUTUBE_FOLLOW_ON_VIEWS` logged 0 conversions and bled $0.44 to $1.22/view. Both are **PAUSED**. Replaced by real **Video Views (Target CPV)** campaigns ($40/day views + $20/day subs = **$60/day total**, **zero Geo Tier 2**):

- **`[1.2K VIEWS] [VIDEO IN-FEED] US ONLY | $20/day` (`24634217434`):** Video Views Target CPV, **In-Feed ONLY**, YouTube ONLY, US Presence, English. Two ad groups (Optimized Targeting OFF): `High-Intent Fitness Men | In-Feed` (`202897296636`, $0.05 tCPV) + `Warm YT Viewers | In-Feed` (`203131818215`, $0.06 tCPV, 540d viewers/subs/likers).
- **`[1.2K VIEWS] [VIDEO IN-FEED] Tier 1 | $20/day` (`24623167563`):** Video Views Target CPV, **In-Feed ONLY**, YouTube ONLY, UK/CA/AU/NZ/IE Presence + US Excluded, English. Two ad groups: `High-Intent Fitness Men | In-Feed` (`199796823301`, $0.05 tCPV) + `Warm YT Viewers | In-Feed` (`202502092309`, $0.06 tCPV).
- **Last-Resort In-Stream Rescue (starts PAUSED):** US (`24627807761`, ag `202868845597`) + Tier 1 (`24627814454`, ag `207972897572`) Skippable In-Stream ONLY ($20/day each). Auto-enabled by the hourly script ONLY if a spotlight video is `>= 48h` old AND `< 500` live YouTube views (pausing that geo's In-Feed campaign during rescue so total spend stays strictly $40/day), then auto-paused at 1,200 views.
- **`subs-us` (`24422704023`, ag `200521202857`, $10/day) & `subs-tier1` (`24163535721`, ag `199955027502`, $10/day):** Demand Gen `[SUBSCRIBERS]` (all new long-form + Shorts, Top 3 lowest cost/sub >= $10 spend + < $10 & < 60d, plus automatic `r2` tame-copy replacement on `APPROVED_LIMITED` / `DISAPPROVED`).
- **Paused permanently:** Demand Gen `views-us` (`24611435493`), Demand Gen `views-tier1` (`24611435691`), Geo Tier 2 (`24122099676`), and both remarketing campaigns (`24316408288`, `24437265255`).

Automation: `scripts/ads/ytads/video-views.js` + hourly Google Ads Script (`video-views-script.js` -> `/api/ytads/video-views/sync`) for `[1.2K VIEWS]`; `scripts/ads/ytads/v2.js` (`YTADS_V2=1` on Railway) for `[SUBSCRIBERS]` + policy self-healing; `scripts/ads/ytads/daily-monitor.js` for 72h (3 full days) 1.2K SLA checks. Detail: `Docs/YTADS.md`.
