---
name: ytads-retired-manual-management
description: "Superseded 2026-12-09 by YTADS_V2=1 (scripts/ads/ytads/v2.js): 5-campaign 1,200-view booster + Top-3 subscriber pruning replaces instant.js + sunday.js"
metadata:
  node_type: memory
  type: project
  modified: 2026-12-09T18:10:00-06:00
---

**Superseded 2026-12-09 (Dan):** `instant.js` + `sunday.js` are replaced by `scripts/ads/ytads/v2.js` (`YTADS_V2=1` on Railway `abs-by-ai`).

- New long-form videos auto-add ENABLED (in-feed only, `sixpackabs.com` URL) to `views-us` (`24611435493`), `views-tier1` (`24611435691`), `subs-us` (`24422704023`), `subs-tier1` (`24163535721`), and PAUSED to `views-tier2` (`24122099676`).
- New Shorts auto-add ENABLED to `subs-us` and `subs-tier1` only.
- Every 15m, `v2.js` checks live public YouTube view counts: pauses all 3 `[1.2K VIEWS]` campaigns once `viewCount >= 1200` (never touches `[SUBSCRIBERS]`), and enables `views-tier2` once if age >= 48h and `viewCount < 1200`.
- Every 60m, `v2.js` prunes `subs-us` and `subs-tier1` independently: keeps Top 3 lowest cost/sub ads (>= $10 spend) + ads under $10 spend and under 60 days old; pauses all others.
- Detail: `Docs/YTADS.md` and [[engagement-ads-all-campaigns]].
