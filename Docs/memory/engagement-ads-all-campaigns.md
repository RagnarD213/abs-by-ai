---
name: engagement-ads-all-campaigns
description: "2026-12-11 V2: 4 active sixpackabs.com Demand Gen ad groups ($55/day): 2 [1.2K VIEWS] long-form campaigns on YouTube follow-on views (US $25, Tier 1 $10) + 2 [SUBSCRIBERS] campaigns ($10 each); Geo Tier 2 & remarketing PAUSED"
metadata:
  type: feedback
  modified: 2026-12-11T14:25:00-06:00
---

Updated 2026-12-11 (Dan): paused Geo Tier 2 (`24122099676`, $5/day) permanently and switched both `[1.2K VIEWS]` long-form campaigns to **`YouTube follow-on views`** (`YOUTUBE_FOLLOW_ON_VIEWS`, $7 tCPA cap removed). Traffic runs across **4 clean `sixpackabs.com`-only Demand Gen ad groups** ($55/day total):

- **`views-us` (`24611435493`, ag `202408687363`, $25/day):** `[1.2K VIEWS]` US ONLY (long-form only, in-feed only, **YouTube follow-on views**, no tCPA cap, pauses at 1,200 YouTube views via Newest-First Spotlight).
- **`views-tier1` (`24611435691`, ag `208402008888`, $10/day):** `[1.2K VIEWS]` Geo Tier 1 (long-form only, in-feed only, **YouTube follow-on views**, no tCPA cap, pauses at 1,200 YouTube views via Newest-First Spotlight).
- **`subs-us` (`24422704023`, ag `200521202857`, $10/day):** `[SUBSCRIBERS]` US ONLY (all new long-form + Shorts, YouTube channel subscriptions, keeps Top 3 lowest cost/sub >= $10 spend + ads < $10 spend & < 60 days old).
- **`subs-tier1` (`24163535721`, ag `199955027502`, $10/day):** `[SUBSCRIBERS]` Geo Tier 1 (same Top 3 + $10 / 60-day rules independently).
- **Paused permanently:** Geo Tier 2 (`24122099676`, paused 2026-12-11; removed from `v2.js`) and both engagement remarketing campaigns (`24316408288` Tier 1, `24437265255` US).

Automation: `scripts/ads/ytads/v2.js` (`YTADS_V2=1` on Railway `abs-by-ai`, replacing `instant.js` + `sunday.js`). Detail: `Docs/YTADS.md`.
