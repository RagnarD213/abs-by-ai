---
name: ytads-retired-manual-management
description: "2026-12-13: [1.2K VIEWS] runs on real Video Views (Target CPV) In-Feed campaigns ($20 US + $20 Tier 1, 48h/<500 In-Stream rescue, 72h 1.2K SLA) via hourly Ads Script -> video-views.js; Demand Gen v2.js owns [SUBSCRIBERS] ($10 US + $10 Tier 1) + r2 clickbait self-heal"
metadata:
  type: project
  modified: 2026-12-13T15:18:00-06:00
---

**Updated 2026-12-13 (Dan):** Demand Gen `[1.2K VIEWS]` (`24611435493`, `24611435691`) are PAUSED permanently. Split into two engines ($60/day total, zero Geo Tier 2):

1. **`[1.2K VIEWS]` Video Views (Target CPV) Engine (`scripts/ads/ytads/video-views.js` + hourly Google Ads Script `video-views-script.js` -> `/api/ytads/video-views/sync`):**
   - Separate **US (`24634217434`, $20/d)** and **Tier 1 (`24623167563`, $20/d)** In-Feed ONLY Video Views campaigns (Warm YT Viewers $0.06 tCPV + High-Intent Fitness Men $0.05 tCPV).
   - Newest-First Spotlight (1 long-form video at a time), hard stop at **1,200 live YouTube views**, 48h closed-loop CPV pacing (+$0.01 every 6h if behind & underspending, cap $0.12 US / $0.10 Tier 1, resets on new spotlight), **72h (3 full days) 1.2K SLA**.
   - **Last-resort In-Stream Rescue:** activates ONLY if spotlight is `>= 48h` old AND `< 500` views (swapping that geo's $20/d from In-Feed to Skippable In-Stream until 1,200 views).
   - **Auto Clickbait self-heal:** pauses any `APPROVED_LIMITED` / `DISAPPROVED` (or high-CPV stalled) ad and launches a fresh `r2` flat-copy ad automatically.
2. **`[SUBSCRIBERS]` Demand Gen Engine (`scripts/ads/ytads/v2.js`, `YTADS_V2=1` on Railway):**
   - Auto-adds all new long-form (in-feed only) + Shorts to `subs-us` (`24422704023`, $10/d) and `subs-tier1` (`24163535721`, $10/d).
   - Every 15m auto-heals any `APPROVED_LIMITED` / `DISAPPROVED` ad by pausing it and creating a fresh `r2` tame-copy ad.
   - Every 60m prunes to Top 3 lowest cost/sub (>= $10 spend) + testing ads (< $10 spend & < 60d).
- Detail: `Docs/YTADS.md` and [[engagement-ads-all-campaigns]].
