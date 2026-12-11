---
name: ytads-retired-manual-management
description: "Superseded by YTADS_V2=1 (scripts/ads/ytads/v2.js): 4 active campaigns ($55/d: US+T1 Follow-On Views 1,200-view spotlight + US+T1 Top-3 subs); Geo Tier 2 paused 2026-12-11"
metadata:
  type: project
  modified: 2026-12-11T14:25:00-06:00
---

**Superseded 2026-12-09 / updated 2026-12-11 (Dan):** `instant.js` + `sunday.js` are replaced by `scripts/ads/ytads/v2.js` (`YTADS_V2=1` on Railway `abs-by-ai`).

- New long-form videos auto-add ENABLED (in-feed only, `sixpackabs.com` URL) to `views-us` (`24611435493`, YouTube follow-on views), `views-tier1` (`24611435691`, YouTube follow-on views), `subs-us` (`24422704023`, subscriptions), and `subs-tier1` (`24163535721`, subscriptions). Geo Tier 2 (`24122099676`) is PAUSED permanently and removed from `v2.js`.
- New Shorts auto-add ENABLED to `subs-us` and `subs-tier1` only.
- Every 15m, `v2.js` checks live public YouTube view counts and runs **Newest-First Spotlight (1 video at a time per campaign)**: pauses `views-us` and `views-tier1` once `viewCount >= 1200` (never touches `[SUBSCRIBERS]`) and keeps ONLY the #1 newest non-disapproved under-1,200 long-form enabled in `views-us` and `views-tier1`, auto-rotating as each video hits 1,200 views.
- Every 60m, `v2.js` prunes `subs-us` and `subs-tier1` independently: keeps Top 3 lowest cost/sub ads (>= $10 spend) + ads under $10 spend and under 60 days old; pauses all others.
- Detail: `Docs/YTADS.md` and [[engagement-ads-all-campaigns]].
