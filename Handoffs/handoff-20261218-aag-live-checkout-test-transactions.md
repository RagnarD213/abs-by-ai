# Handoff: All American Greens Live Checkout & Conversion Tracking Tests (2 Tests)

- **Date:** 2026-12-18
- **Target agent / model:** Codex on M6, **GPT-6.3 Astra**, **Medium effort**, **Standard speed** (do NOT enable priority/fast mode).
- **Goal:** Run **2 real live-mode test transactions** on the All American Greens funnel (`https://shop.sixpackabs.com/pages/greens-order`) to prove end-to-end live Stripe billing, 60-day trial rebill scheduling, backorder Shopify order creation, confirmation page + email 4-to-6-week shipping delay notice, immediate checkout Google Ads Gross Profit conversion tracking (no tab-close leak, no double-fire), and clean refund/cancellation afterward.

---

## Current Live State (Already Deployed & Verified 2026-12-18)

- **Backend commit on `origin/main`:** `c69f8d52` (Railway deployment `a8ac62b6-e6ab-474d-bfc5-8038ffe5edf6` `SUCCESS`; docs/memory synced at `e2ccb621`).
- **Live config (`https://absbyai.com/api/aag/config`):**
  - `mode: "live"`, `open: true`, `upsells: true`, `publishableKey: pk_live_...`
  - `trialDays: 60` (`AAG_TRIAL_DAYS=60`)
  - `backorderDelay: "4 to 6 weeks"` (`AAG_BACKORDER_DELAY="4 to 6 weeks"`, `AAG_BACKORDER_MODE=1`)
  - Dedicated live Stripe webhook: `we_1Uo60uAC3gM1rghlzsmvekTI` -> `https://absbyai.com/api/aag/stripe-webhook`
  - Live Stripe prices: `aag_monthly_6700`, `aag_single_9700`, `aag_ship_999`
- **Live Shopify theme (`#196663869762` on `1yar3v-ie.myshopify.com`):**
  - `launched: true`, `noindex` removed on all Greens pages.
  - Videos live: Main VSL (`M-fQKJHsmgc`), Upsell 1 (`5zL-DM-cGCg` + `aag-packs.jpg`), Upsell 2 (`QIn7LiWXKrM`), Upsell 4 (`65_YpOk2t2w`). Upsell 3 stays active with written copy until `WV-11` finishes.
  - Confirmation page (`/pages/greens-thank-you`) displays the **4 to 6 weeks** temporary shipping delay and **60 days** extended free trial notice.
  - Backorder Shopify orders (`All American Greens` `ROC937` variant `68915171754306` and `ACV Detox Gummies` `ROC930` variant `68915171950914`) use `DECREMENT_IGNORING_POLICY` and get tagged `aag-backorder`.
- **Google Ads Conversion Tracking (Option 1 Gross Profit + Tab-Close Fix):**
  - Account `342-717-0837`, tag `AW-18361229851`, label `j8k8CJn-upwdENvL8JhD` (`All American Greens Purchase`, conversion action `7948474222`).
  - `/pages/greens-order` preloads `gtag.js` with `allow_enhanced_conversions: true`.
  - Immediately upon Stripe payment confirmation (before redirecting to Upsell 1), `aag-pay.js` fires `gtag('set', 'user_data', ...)` + `gtag('event', 'conversion', { send_to, value, currency: 'USD', transaction_id: orderId })` with initial Gross Profit (`$50.00` for Free First Month, `$68.00` for One Tub `$97`).
  - `/pages/greens-thank-you` keeps a deduplicated fallback (`sessionStorage['aag-ads-fired-' + orderId]`) so the conversion does NOT double-fire when the buyer reaches the Thank-You page.
  - Hourly backend sweep (`restateGoogleAdsGrossProfit` in `aag-checkout.js`) adjusts Google Ads conversion value via `uploadConversionAdjustments` (`RESTATEMENT`) 3+ hours later whenever upsells or a prepaid pack replacement change final Gross Profit.

---

## CRITICAL SAFETY RULES (READ BEFORE RUNNING ANY LIVE TEST)

1. **NEVER accept Upsell 2 (Eternal Burn AM/PM) or the Great Again T `$47` receipt add-on during a live test!** Both are fulfilled by **Supliful**, which auto-dispatches paid Shopify orders within seconds and **will physically ship a real bottle**.
2. **NEVER click a live Google Ad to start a test!** Open `https://shop.sixpackabs.com/pages/greens-order` directly in a clean/incognito browser window (no `gclid` parameter) so test conversions do NOT get attributed to live Campaign `24652323751` (`[AAG] [DGEN] [PURCHASE]`).
3. **Never ask Dan to paste his card number in chat.** Open the live checkout page in a visible Chrome window, attach DevTools Network capture (or Google Tag Assistant) BEFORE Dan pays, pre-fill Dan's name/email/phone/shipping address (per `personal-info-form-entry-ok` using distinct aliases `danroseconsulting+aagtest1@gmail.com` and `danroseconsulting+aagtest2@gmail.com`), and pause ONLY for Dan to enter his real card and click Pay.
4. **Refunds MUST be issued in Stripe, NOT only in Shopify.** (Refunding in Shopify marks it refunded in Shopify without moving money in Stripe. Note: Stripe retains its standard ~2.9% + `$0.30` processing fee on refunds, ~`$3.70` total across both base tests.)
5. **Cancel/void the Shopify test orders afterward** so no test order tagged `aag-backorder` accidentally ships once Rocktomic fulfillment is connected in January.

---

## Test Plan (2 Live Transactions + 3-Layer Conversion Verification)

### Layer 0 (Before Dan Enters a Card): Attach Network Capture
- Open a clean Chrome window with DevTools Network logging enabled (`Preserve log` ON, filter ready for `googleadservices.com`, `googletagmanager.com`, `doubleclick.net`, and `absbyai.com/api/aag`).
- Load `https://shop.sixpackabs.com/pages/greens-order` directly (no `preview=1`, no `gclid`).
- Confirm `gtag.js?id=AW-18361229851` preloaded with HTTP `200`, `window.gtag` is defined, live Stripe Elements frames loaded, and there is no `TEST MODE` banner and zero console errors.

### Test 1: Free First Month (`$9.99` today, 60-day rebill -> `$67/mo`) + `$50` Gross Profit Tag Fire
1. Select **Free Month's Supply (`$9.99` shipping today)**, pre-fill Dan's details (`danroseconsulting+aagtest1@gmail.com`), tick the agreement box, and pause for Dan to enter his real card and click Pay (`$9.99`).
2. **Verify Immediate Checkout Conversion Fire (BEFORE moving past Upsell 1):**
   - Inspect the captured Network requests triggered on `/pages/greens-order` right after Stripe confirmation (before `/pages/greens-offer-1` finishes loading).
   - Confirm an outgoing request to `googleadservices.com/pagead/conversion/18361229851/` returned **HTTP `200`** with:
     - `label=j8k8CJn-upwdENvL8JhD`
     - `value=50` (NOT `9.99`)
     - `currency_code=USD`
     - `oid=<orderId>` matching the live `aag_orders.id` returned by `/api/aag/order`
     - Enhanced Conversions hashed `em` (user_data) parameter present
   - This proves the 15-30% upsell tab-close leak is closed.
3. Walk through **Upsell 1 -> Upsell 2 -> Upsell 3 -> Upsell 4**: click **Decline / No thanks** on all four (confirming Upsell 1 video loads cleanly, `$47` extra-tub downsell renders and declines cleanly, and Upsells 2/3/4 advance cleanly to `/pages/greens-thank-you` with zero console/page errors).
4. **Verify No Double-Fire on Confirmation Page (`/pages/greens-thank-you`):**
   - Confirm in DevTools Network log (`Preserve log` ON) that NO second `googleadservices.com/pagead/conversion/18361229851/` request fired on `/pages/greens-thank-you` (deduped via `sessionStorage['aag-ads-fired-' + orderId]`).
5. **Verify Confirmation Page UI (`/pages/greens-thank-you`):**
   - Displays real Shopify order number (`#1xxx`).
   - Charged today: **`$9.99`**.
   - Recurring line + plan terms display **`60 days`** and the exact first `$67` charge date **60 days from today** (~February 16, 2027, NOT 30 days).
   - "When your order will arrive" card clearly displays **"Shipping is temporarily delayed"** and **"4 to 6 weeks"**, plus the **60 days** extended free trial note.
   - Zero console/page errors, clean layout.
6. **Verify Backend, Stripe, Shopify & Email:**
   - **Backend `/api/aag/order/:id` (or Postgres `aag_orders`):** Confirm `initialGrossProfitCents: 5000`, `grossProfitCents: 5000`, `status: 'paid'`.
   - **Stripe live API:** Confirm paid `$9.99` invoice (`SIXPACKABS.COM` descriptor) and subscription status `trialing` with `trial_end` = **60 days** after creation. Confirm live Stripe webhook `we_1Uo60uAC3gM1rghlzsmvekTI` delivered events with HTTP `200`.
   - **Shopify Admin API:** Confirm paid, unfulfilled order `#1xxx` exists with `All American Greens` (`ROC937`, variant `68915171754306`), tag `aag-backorder`, and backorder note.
   - **Confirmation Email (check Gmail for `danroseconsulting+aagtest1@gmail.com`):** Confirm email arrived with **4 to 6 weeks** shipping notice, **60 days** trial extension wording, exact 60-day first charge date, and working **Open My Account Page** link.
   - **Account Page:** Open the account link from the email, confirm it displays the 60-day next charge date, then click **Cancel** on the account page to verify self-service cancellation works and triggers the cancellation email.

### Test 2: One Tub One-Time (`$97`) + `$68` Gross Profit Tag Fire (+ Optional `$47` Backorder Downsell Check)
1. Open `https://shop.sixpackabs.com/pages/greens-order` in a fresh clean/incognito tab with DevTools Network `Preserve log` ON.
2. Select **One tub, one time (`$97`)**, pre-fill Dan's details (`danroseconsulting+aagtest2@gmail.com`), and pause for Dan to enter his real card and click Pay (`$97`).
3. **Verify Immediate Checkout Conversion Fire:**
   - Confirm outgoing `googleadservices.com/pagead/conversion/18361229851/` request returned **HTTP `200`** BEFORE Upsell 1 loaded, with:
     - `label=j8k8CJn-upwdENvL8JhD`
     - `value=68` (NOT `97` and NO `$50` subscription projection)
     - `currency_code=USD`
     - `oid=<orderId>` matching the live order ID
     - Enhanced Conversions hashed `em` present
4. On **Upsell 1 (Pre-Paid Packs)**, ask Dan once whether to:
   - **Default (simplest):** Click **Decline** through Upsells 1-4 to `/pages/greens-thank-you`, **OR**
   - **Optional one-click upsell + Gross Profit math check:** Accept **1 extra tub (`$47`)** on the downsell (a Rocktomic backorder SKU, so nothing auto-ships; adds ~`$1.66` in non-refundable Stripe fees when refunded) and decline Upsells 2, 3, and 4. **(NEVER accept Upsell 2 Eternal Burn AM/PM or the Great Again T `$47` receipt add-on!)**
5. **Verify Confirmation Page, No Double-Fire, Backend, Stripe, Shopify & Email:**
   - Confirm NO second conversion hit fired on `/pages/greens-thank-you`.
   - Confirmation page shows `$97.00` (plus `$47.00` if downsell taken), `Recurring: No`, **4 to 6 weeks** shipping delay notice, and real Shopify order number(s).
   - Backend `/api/aag/order/:id` returns `initialGrossProfitCents: 6800` and `grossProfitCents: 6800` (or `8900` = `$89.00` if the `$47` downsell was taken).
   - Stripe shows paid live invoice(s), zero subscription created.
   - Shopify shows paid, unfulfilled order(s) with `ROC937` variant and tag `aag-backorder`.
   - Gmail received confirmation email(s) with **4 to 6 weeks** shipping delay wording.

### Layer 3: Google Ads Tag Health Check (Post-Test)
- Check Google Ads API / UI for conversion action `7948474222` (`All American Greens Purchase`) to confirm tag status / diagnostics show active pings received (note: UI status update can take a few minutes to a couple hours; direct visits without a `gclid` should NOT record attributed conversions on Campaign `24652323751`).
- Note on `RESTATEMENT` live check: Because direct-visit test orders have no ad-click `gclid`, Google Ads has no ad-attributed conversion to restate on them. Backend `RESTATEMENT` math + Google Ads API v25 `uploadConversionAdjustments` schema were already dry-run verified (`HTTP 200`). Once the first real Google Ads buyer takes an upsell or prepaid pack, spot-check Railway logs and Google Ads 4+ hours later to confirm the live restatement landed.

---

## Mandatory Post-Test Cleanup & Verification

After both tests are verified and recorded:
1. **Stripe (live):**
   - Confirm Test 1 subscription is `canceled` (`status: canceled`).
   - Refund **every** live test charge in Stripe (Test 1 `$9.99`, Test 2 `$97.00`, and `$47.00` if downsell was tested) and verify refund status `succeeded`.
2. **Shopify:**
   - Cancel (do not restock/dispatch) all test Shopify orders created during Tests 1 and 2 via Shopify Admin API (`orderCancel` with `reason: OTHER`, `refund: false` since Stripe already refunded, `restock: false`) so **zero** unfulfilled test orders remain open for Rocktomic later.
3. **Postgres cleanup (if Test 2 accepted the `$47` downsell):**
   - Mark `ads_restated_cents = 6800, ads_restated_at = now()` on the refunded Test 2 `aag_orders` row (or verify `initialGp === finalGp` if no downsell was taken) so the hourly restatement sweep does not waste API retries on a refunded test order.
4. **Final Report to Dan:**
   - Summarize both test order numbers, verified 60-day trial date, verified 4-to-6-week confirmation page + email text, verified `aag-backorder` Shopify order records, verified checkout Google Ads conversion beacons (`value=50` and `value=68`, Enhanced Conversions present, zero double-fire), and verified refunded Stripe charges + canceled subscription + canceled Shopify test orders.
   - Remove this handoff from `Handoffs/README.md` OPEN when complete.
