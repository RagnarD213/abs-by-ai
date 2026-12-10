---
name: engagement-ads-all-campaigns
description: "2026-12-09 V2: 5 clean sixpackabs.com Demand Gen ad groups ($60/day): 3 [1.2K VIEWS] long-form campaigns (pause at 1,200 YT views, 48h Tier 2 rescue) + 2 [SUBSCRIBERS] campaigns (Top 3 + $10/60d pruning); remarketing paused"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-09T18:10:00-06:00
---

Updated 2026-12-09 (Dan): replaced the old mixed-format + remarketing setup with 5 clean `sixpackabs.com`-only Demand Gen ad groups ($60/day total, all optimized for YouTube channel subscriptions):

- **`views-us` (`24611435493`, ag `202408687363`, $25/day):** `[1.2K VIEWS] [DGEN] MU 18-65+ | in-feed | US ONLY | LONG FORM` (long-form only, in-feed only, pauses at 1,200 YouTube views).
- **`views-tier1` (`24611435691`, ag `208402008888`, $10/day):** `[1.2K VIEWS] [DGEN] MU 18-65+ | in-feed | geo tier 1 | LONG FORM` (long-form only, in-feed only, pauses at 1,200 YouTube views).
- **`views-tier2` (`24122099676`, ag `205816771194`, $5/day, $0.05 tCPA):** `[1.2K VIEWS] [DGEN] [EMERGENCY] MU 18-65+ | in-feed | geo tier 2 | LONG FORM` (existing Tier 2 campaign; old mixed ad group `197884856303` paused; new long-form ads start PAUSED, auto-enable at 48h if < 1,200 views, auto-pause at 1,200 views).
- **`subs-us` (`24422704023`, ag `200521202857`, $10/day):** `[SUBSCRIBERS] [DGEN] MU 18-65+ | in-feed & shorts | US ONLY | ALL CONTENT` (existing US campaign; old mixed ad group `201123318425` paused; all new long-form + Shorts added ENABLED, keeps Top 3 lowest cost/sub >= $10 spend + ads < $10 spend & < 60 days old, pauses the rest).
- **`subs-tier1` (`24163535721`, ag `199955027502`, $10/day):** `[SUBSCRIBERS] [DGEN] MU 18-65+ | in-feed & shorts | geo tier 1 | ALL CONTENT` (existing Tier 1 campaign; old mixed ad group `206274722584` paused; same Top 3 + $10 / 60-day rules).
- **Engagement remarketing paused:** `24316408288` (Tier 1) and `24437265255` (US) are PAUSED (were $2.24-$2.76/sub).

Automation: `scripts/ads/ytads/v2.js` (`YTADS_V2=1` on Railway `abs-by-ai`, replacing `instant.js` + `sunday.js`). Detail: `Docs/YTADS.md`.
