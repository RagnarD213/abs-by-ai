# Handoff: All American Greens Live Checkout Test Transactions (2 Tests)

- **Date:** 2026-12-18
- **Target agent / model:** Codex on M6, **GPT-6.3 Astra**, **Medium effort**, **Standard speed** (do NOT enable priority/fast mode).
- **Goal:** Run **2 real live-mode test transactions** on the newly flipped All American Greens funnel (`https://shop.sixpackabs.com/pages/greens-order`) to prove end-to-end live Stripe billing, 60-day trial rebill scheduling, backorder Shopify order creation, confirmation page + email 4-to-6-week shipping delay notice, and clean refund/cancellation afterward.

---

## Current Live State (Already Deployed & Verified 2026-12-18)

- **Backend commit on `origin/main`:** `637525c5` (Railway deployment `653a904c` `SUCCESS`).
- **Live config (`https://absbyai.com/api/aag/config`):**
  - `mode: "live"`, `open: true`, `upsells: true`, `publishableKey: pk_live_...`
  - `trialDays: 60` (`AAG_TRIAL_DAYS=60`)
  - `backorderDelay: "4 to 6 weeks"` (`AAG_BACKORDER_DELAY="4 to 6 weeks"`, `AAG_BACKORDER_MODE=1`)
  - Dedicated live Stripe webhook: `we_1Uo60uAC3gM1rghlzsmvekTI` -> `https://absbyai.com/api/aag/stripe-webhook`
  - Live Stripe prices: `aag_monthly_6700`, `aag_single_9700`, `aag_ship_999`
- **Live Shopify theme (`#196663869762` on `1yar3v-ie.myshopify.com`):**
  - `launched: true`, `noindex` removed on all Greens pages.
  - Videos live: Main VSL (`M-fQKJHsmgc`), Upsell 1 (`5zL-DM-cGCg` + `aag-packs.jpg`), Upsell 2 (`QIn7LiWXKrM`), Upsell 4 (`65_YpOk2t2w`). Upsell 3 stays active with written copy until WV-11 finishes.
  - Confirmation page (`/pages/greens-thank-you`) displays the **4 to 6 weeks** temporary shipping delay and **60 days** extended free trial notice.
  - Backorder Shopify orders (`All American Greens` `ROC937` variant `68915171754306` and `ACV Detox Gummies` `ROC930` variant `68915171950914`) use `DECREMENT_IGNORING_POLICY` and get tagged `aag-backorder`.

---

## CRITICAL SAFETY RULES (READ BEFORE RUNNING ANY LIVE TEST)

1. **NEVER accept Upsell 2 (Eternal Burn AM/PM) or the Great Again T `$47` receipt add-on during a live test!** Both are fulfilled by **Supliful**, which auto-dispatches paid Shopify orders within seconds and **will physically ship a real bottle**.
2. **Never ask Dan to paste his card number in chat.** Open the live checkout page in a visible browser window, pre-fill Dan's name/email/phone/shipping address (per `personal-info-form-entry-ok` using distinct test email aliases like `danroseconsulting+aagtest1@gmail.com` and `danroseconsulting+aagtest2@gmail.com`), and pause ONLY for Dan to enter his real card and click submit.
3. **Refunds MUST be issued in Stripe, NOT only in Shopify.** (Refunding in Shopify marks it refunded in Shopify without moving money in Stripe.)
4. **Cancel/void the Shopify test orders afterward** so no test order tagged `aag-backorder` accidentally ships once Rocktomic fulfillment is connected in January.

---

## Test Plan (2 Live Transactions Total)

### Test 1: Free First Month (`$9.99` today, 60-day rebill -> `$67/mo`)
1. Open `https://shop.sixpackabs.com/pages/greens-order` in a visible browser window (no `preview=1`).
2. Select **Free Month's Supply (`$9.99` shipping today)**, fill Dan's details (`danroseconsulting+aagtest1@gmail.com`), tick the agreement box, and let Dan enter his real card and pay `$9.99`.
3. Walk through **Upsell 1 -> Upsell 2 -> Upsell 3 -> Upsell 4**: click **Decline / No thanks** on all four (confirming Upsell 1 video loads, `$47` extra-tub downsell renders cleanly and declines cleanly, and Upsells 2/3/4 advance cleanly to `/pages/greens-thank-you` with zero errors).
4. **Verify Confirmation Page (`/pages/greens-thank-you`):**
   - Displays real Shopify order number (`#1xxx`).
   - Charged today: **`$9.99`**.
   - Recurring line + plan terms display **`60 days`** and the exact first `$67` charge date **60 days from today** (~February 16, 2027, NOT 30 days).
   - "When your order will arrive" card clearly displays **"Shipping is temporarily delayed"** and **"4 to 6 weeks"**, plus the **60 days** extended free trial note.
   - No `TEST MODE` banner, zero console/page errors, clean layout.
   - Confirm `/pages/greens-order` preloaded `gtag.js` (`AW-18361229851`) and fired the conversion immediately upon payment confirmation with Gross Profit (`$50` for Free First Month, `$68` for One Tub `$97`, deduplicated by `transaction_id: orderId`).
5. **Verify Backend, Stripe, Shopify & Email:**
   - **Stripe live API:** Confirm paid `$9.99` invoice (`SIXPACKABS.COM` descriptor) and subscription status `trialing` with `trial_end` = **60 days** after creation.
   - **Shopify Admin API:** Confirm paid, unfulfilled order `#1xxx` exists with `All American Greens` (`ROC937`, variant `68915171754306`), tag `aag-backorder`, and backorder note.
   - **Confirmation Email (check Gmail for `danroseconsulting+aagtest1@gmail.com`):** Confirm email arrived with **4 to 6 weeks** shipping notice, **60 days** trial extension wording, exact 60-day first charge date, and working **Open My Account Page** link.
   - **Account Page:** Open the account link from the email, confirm it displays the 60-day next charge date, then click **Cancel** on the account page to verify self-service cancellation works and triggers the cancellation email.

### Test 2: One Tub One-Time (`$97`) + Optional Single Backorder Upsell Check
1. Open `https://shop.sixpackabs.com/pages/greens-order` in a fresh tab/incognito window.
2. Select **One tub, one time (`$97`)**, fill Dan's details (`danroseconsulting+aagtest2@gmail.com`), and let Dan enter his real card and pay `$97`.
3. On **Upsell 1 (Pre-Paid Packs)**, either:
   - Click **Decline** and decline through to `/pages/greens-thank-you` (simplest `$97` one-time check), **OR**
   - If Dan also wants to verify live one-click upsell billing, accept **1 extra tub (`$47`)** on the downsell (a Rocktomic backorder SKU, so nothing auto-ships) and decline Upsells 2, 3, and 4. **(NEVER accept Upsell 2 Eternal Burn AM/PM or the Great Again T `$47` receipt add-on!)**
4. **Verify Confirmation Page, Stripe, Shopify & Email:**
   - Confirmation page shows `$97.00` (plus `$47.00` if downsell taken), `Recurring: No`, **4 to 6 weeks** shipping delay notice, and real Shopify order number(s).
   - Stripe shows paid live invoice(s), zero subscription created.
   - Shopify shows paid, unfulfilled order(s) with `ROC937` variant and tag `aag-backorder`.
   - Gmail received confirmation email(s) with **4 to 6 weeks** shipping delay wording.

---

## Mandatory Post-Test Cleanup & Verification

After both tests are verified and recorded:
1. **Stripe (live):**
   - Confirm Test 1 subscription is `canceled` (`status: canceled`).
   - Refund **every** live test charge in Stripe (Test 1 `$9.99`, Test 2 `$97.00`, and `$47.00` if downsell was tested) and verify refund status `succeeded`.
2. **Shopify:**
   - Cancel (do not restock/dispatch) all test Shopify orders created during Tests 1 and 2 via Shopify Admin API (`orderCancel` with `reason: OTHER`, `refund: false` since Stripe already refunded, `restock: false`) OR archive them cancelled so **zero** unfulfilled test orders remain open for Rocktomic later.
3. **Final Report to Dan:**
   - Summarize both test order numbers, verified 60-day trial date, verified 4-to-6-week confirmation page + email text, verified `aag-backorder` Shopify order records, and verified `$0` net remaining balance + canceled subscription + canceled Shopify test orders.
   - Remove this handoff from `Handoffs/README.md` OPEN when complete.
