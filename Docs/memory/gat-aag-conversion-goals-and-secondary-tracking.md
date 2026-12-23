---
name: gat-aag-conversion-goals-and-secondary-tracking
description: "2026-12-23 GAT (24648468645) and AAG (24652323751) campaign goals locked to initial-sale custom goals only (all 6 standard goals biddable=false); 16 secondary observation-only conversion actions track $97 sales, free trials, and every upsell/downsell/receipt add-on separately with exact USD values"
metadata:
  node_type: memory
  type: reference
  modified: 2026-12-23T08:05:00-06:00
---

Dan (2026-12-23): Both Demand Gen Purchase campaigns (`24648468645` GAT and `24652323751` AAG, account `342-717-0837`) must optimize ONLY for their own funnel's initial sale ($97 one-time OR Free Trial continuity), NEVER YouTube follow-on views, YouTube subscriptions, or conversions from other funnels.

- **Critical Google Ads API trap when attaching a custom conversion goal:** Updating `conversionGoalCampaignConfig` (`goalConfigLevel: 'CAMPAIGN'`, `customConversionGoal: ...`) does NOT automatically disable the 6 inherited `campaignConversionGoal` rows (`PURCHASE~WEBSITE`, `SIGNUP~WEBSITE`, `SUBSCRIBE_PAID~WEBSITE`, `SUBMIT_LEAD_FORM~WEBSITE`, `ENGAGEMENT~YOUTUBE_HOSTED`, `YOUTUBE_FOLLOW_ON_VIEWS~YOUTUBE_HOSTED`). Every new campaign using a custom conversion goal MUST explicitly set all 6 `campaignConversionGoal` rows to `biddable: false` and verify `biddable = true` count is `0`.
- **Primary optimization goals (account-level `primaryForGoal: false`, active ONLY via each campaign's custom goal):**
  - Campaign `24652323751` (AAG) -> custom goal `6460604319` (`All American Greens | Purchase only`) -> `7948474222` (`All American Greens Purchase`, `AW-18361229851/gn-sCO6ukM4dEJvEqLNE`, Gross Profit `$50`/`$68` + hourly RESTATEMENT).
  - Campaign `24648468645` (GAT) -> custom goal `6460640403` (`Great Again T | Purchase only`) -> `7907328453` (`Great Again T Purchase`, `AW-18361229851/RurWCMWDwbodEJvEqLNE`, initial sale charged USD `$9.99`/`$97.00`).
- **16 Secondary (`primaryForGoal: false`, observation-only, NOT in any bidding goal) conversion actions (`AW-18361229851/<label>`)** report exact USD charged amounts in `All conv.` / `Segment -> Conversion action`:
  - **AAG:**
    - `7958724168` `AAG | $97 One-Time Sale` (`UXMSCMj8gdMdEJvEqLNE`)
    - `7958724171` `AAG | Free Trial Signup` (`t4HpCMv8gdMdEJvEqLNE`)
    - `7958724174` `AAG | Upsell 1 - Prepaid Pack` (`-D8yCM78gdMdEJvEqLNE`)
    - `7958724177` `AAG | Downsell 1 - Extra Tub ($47)` (`QCSCCNH8gdMdEJvEqLNE`)
    - `7958724180` `AAG | Upsell 2 - Eternal Burn` (`8OwhCNT8gdMdEJvEqLNE`)
    - `7958893180` `AAG | Upsell 3 - ACV Gummies` (`yXFVCPykjNMdEJvEqLNE`)
    - `7958893183` `AAG | Upsell 4 - Abs By AI Lifetime` (`-8LxCP-kjNMdEJvEqLNE`)
    - `7958893186` `AAG | Receipt Add-On - Great Again T` (`-jxdCIKljNMdEJvEqLNE`)
  - **GAT:**
    - `7958893189` `GAT | $97 One-Time Sale` (`mFGQCIWljNMdEJvEqLNE`)
    - `7958893192` `GAT | Free Trial Signup` (`yglRCIiljNMdEJvEqLNE`)
    - `7958893195` `GAT | Upsell 1 - Prepaid Pack` (`RvuVCIuljNMdEJvEqLNE`)
    - `7958893198` `GAT | Downsell 1 - Extra Bottle ($47)` (`UHTdCI6ljNMdEJvEqLNE`)
    - `7958893321` `GAT | Upsell 2 - Eternal Burn` (`gWiUCImmjNMdEJvEqLNE`)
    - `7958893324` `GAT | Upsell 3 - Electro Creatine` (`pLkCCIymjNMdEJvEqLNE`)
    - `7958893327` `GAT | Upsell 4 - Abs By AI / Greens` (`0I-FCI-mjNMdEJvEqLNE`)
    - `7958893330` `GAT | Receipt Add-On - All American Greens` (`tfCLCJKmjNMdEJvEqLNE`)
- **Live Shopify theme `#196663869762` (`shop.sixpackabs.com`):** Both funnels preload `gtag.js` with `allow_enhanced_conversions: true`, fire primary + matching secondary initial sale immediately on Stripe payment confirmation with Enhanced Conversions `user_data` (plus deduped thank-you fallback), and fire each upsell/downsell/receipt add-on once paid with exact `charged_cents / 100` and unique `transaction_id`. Zero fires in test or preview mode.
