---
name: aag-auto-add-ads-to-campaign
description: "2026-12-18 standing rule for Claude, Codex, and Gemini: auto-add every finished All American Greens ad to Google Ads campaign 24652323751 (16:9 -> 204592528764 In-Stream, 9:16 -> 202992926797 Shorts) with SixPackAbs.com branding and tame-linted copy"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-18T14:07:00-06:00
---

Dan (2026-12-18): Every new finished All American Greens paid video ad (once finalized, uploaded Unlisted HD to YouTube, and fitted with Dan's approved thumbnail) must be added automatically by Claude, Codex, or Gemini to Google Ads Demand Gen campaign `24652323751` (`[AAG] [DGEN] [PURCHASE] MU 35-65+ | US excl Naperville | DR VSL Competitors`, account `342-717-0837`):

- **16:9 horizontal / long-form ads:** ad group `204592528764` (`Long-Form 16x9 | In-Stream`, YouTube In-Stream ONLY).
- **9:16 vertical / short-form ads:** ad group `202992926797` (`Shorts 9x16 | Shorts`, YouTube Shorts ONLY).
- **Script:** `node scripts/ads/api/dgen-aag-add-ad.js --config <json>` (dry run first, then `--apply`).
- **Fixed branding & destination:** Business name `SixPackAbs.com`, square logo asset `449578767152`, CTA `LEARN_MORE` (`449678381521`), final URL `https://shop.sixpackabs.com/pages/greens?utm_source=google&utm_medium=video_ad&utm_campaign=aag-<code>&utm_content=<16x9|9x16>-r<round>`.
- **Copy rule:** Strictly tame (`scripts/ads/ytads/lint.js` with `{ tame: true }`), zero em/en dashes, zero medical/toxin/detox/weight-loss/hunger/clickbait claims.
- **Guardrails:** Campaign `24652323751` is manually managed by Dan (2026-12-18): AIs ONLY auto-add newly finished ads and NEVER auto-pause ads, alter bids, or change budget/targeting/exclusions/`Optimized Targeting: OFF`. Morning Brief (`scripts/brief/aag_ad_watch.js`) flags any enabled ad above `$200` spend with `0` purchases with a direct link for Dan to review manually. Never post ads organically. Read back the created ad ID and policy status.
