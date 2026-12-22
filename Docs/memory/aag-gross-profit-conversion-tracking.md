---
name: aag-gross-profit-conversion-tracking
description: "2026-12-18 All American Greens Google Ads conversion value tracks Gross Profit ($50 projected for active subscription, dropped if replaced by Upsell 1 or bought one-time at $97) via immediate checkout browser fire + server-side RESTATEMENT sweep"
metadata:
  node_type: memory
  type: reference
  modified: 2026-12-18T14:33:00-06:00
---

Dan (2026-12-18): All American Greens optimizes Google Ads campaign `24652323751` for **Conversions** (`All American Greens Purchase`, `7948474222`, `WEBPAGE`), while tracking **Gross Profit** as the Conversion Value using Option 1 (immediate browser fire at checkout success + server-side `RESTATEMENT` adjustment after upsells):

- **Browser fire (`assets/aag.js` + `assets/aag-pay.js`):** Preloads `gtag.js` (`AW-18361229851`, `allow_enhanced_conversions: true`) on `/pages/greens-order`. Immediately on Stripe payment success (before redirecting to Upsell 1, preventing the 15-30% upsell tab-close leak), sets Enhanced Conversions `user_data` and fires `gtag('event', 'conversion', ...)` with `transaction_id: orderId` and initial Gross Profit (`$50` for Free First Month, `$68` for One Tub `$97`). Thank-you page keeps a deduped fallback only if checkout did not fire.
- **Server-side `RESTATEMENT` (`aag-checkout.js` hourly `sweep()` -> `restateGoogleAdsGrossProfit()`):** 3+ hours after payment (once the 2-hour upsell window closes), computes final Gross Profit and calls Google Ads v25 `uploadConversionAdjustments` (`RESTATEMENT`) on `7948474222` whenever final Gross Profit differs from initial Gross Profit. Retries `CONVERSION_NOT_FOUND` up to 48 hours, then retires organic/non-ad orders cleanly.
- **Per-item Gross Profit table (`GROSS_PROFIT` in `aag-checkout.js`):**
  - Free First Month (`$9.99`, monthly active): `+$50` projected gross profit
  - Free First Month Tub 1 when replaced by Upsell 1 Prepaid Pack: `-$18` (drops the `$50` subscription projection and nets cleanly against the pack profit)
  - One Tub One-Time (`$97`, no subscription): `+$68`
  - Upsell 1 Prepaid Packs: 3 tubs (`$177`) = `+$102`, 6 tubs (`$199`) = `+$68`, 9 tubs (`$299`) = `+$102`; `$47` extra tub downsell = `+$21`
  - Upsell 2 Eternal Burn AM + PM: 1 set (`$97`) = `+$68`, 3 sets (`$147`) = `+$80`, 6 sets (`$247`) = `+$120`
  - Upsell 3 ACV Detox Gummies: 1 bottle (`$39`) = `+$18`, 3 bottles (`$89`) = `+$36`, 6 bottles (`$149`) = `+$54`
  - Upsell 4 Abs By AI Lifetime (`$67`): `+$65`
  - Receipt Add-on Great Again T (`$47`): `+$30`
