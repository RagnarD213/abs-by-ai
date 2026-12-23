# Handoff: Thorough Multi-Device Test Transactions on All American Greens Funnel (iPhone, Android & Desktop)

**Date:** 2026-12-10
**Project:** sixpackabs.com / shop.sixpackabs.com / Abs By AI (`All American Greens` live Stripe test-mode funnel)
**Business goal this serves:** Profitability & technical excellence (prove real buyers on iPhone Safari, Android Chrome, and macOS Desktop Chrome can complete every checkout, upsell, decline, 3DS, and account self-service flow with zero friction before switching to real money)

---

## Objective

Run a thorough, real-device end-to-end transaction QA suite across **iPhone (via iPhone Mirroring)**, **Dan's connected Android phone**, and **Desktop Chrome (macOS)** against the live Stripe test-mode All American Greens funnel (`https://shop.sixpackabs.com/greens` -> `https://absbyai.com/api/aag/*`). Test a wide matrix of real buyer journeys (free trial vs. one-time, accept/decline combinations, Upsell 1 monthly checkbox unchecked vs. checked, declined card recovery, different billing address, 3DS authentication, page reloads/back button, and account self-service skip/card-update/cancel), verify every corresponding Stripe test object, Shopify test order, Postgres row, and Resend email, and fix any UI, responsiveness, or checkout bugs discovered.

---

## Current State

- **Funnel live in Stripe TEST mode (`LAUNCHED = False`, `noindex`):**
  - Entry URL: `https://shop.sixpackabs.com/greens` (301 redirects to `/pages/greens`, preserving `utm_*` and `gclid` into `localStorage['aag_attr']`).
  - Sales page: `https://shop.sixpackabs.com/pages/greens` (design finalized and approved by Dan on 2026-12-10).
  - Quiz: `https://shop.sixpackabs.com/pages/greens-quiz`
  - Order cart: `https://shop.sixpackabs.com/pages/greens-order` (Stripe Elements mounted, `TEST MODE` banner visible).
  - Post-purchase upsells (approved by Dan 2026-12-10): `https://shop.sixpackabs.com/pages/greens-offer-1` .. `-4`
  - Order confirmation: `https://shop.sixpackabs.com/pages/greens-thank-you?o=<orderId>`
  - Account self-service: `https://shop.sixpackabs.com/pages/greens-account?o=<orderId>&k=<hmac>`
- **Backend live on Railway (`https://absbyai.com/api/aag/*`):**
  - `GET /api/aag/config` returns `mode: "test"`, `open: true`, `upsells: true`.
  - Stripe test webhook `we_1UkvxOAC3gM1rghlD58Ya7Gj` -> `/api/aag/stripe-webhook` (API `2023-10-16`).
  - All test Shopify orders are created with `test: true`, tag `aag-test`, and `"TEST ORDER, do not ship"` (no real variant ID, so the warehouse cannot fulfill them).
  - Prior Playwright desktop/390px smoke checks passed on 2026-12-09 (Shopify test orders `#1032` to `#1055`), **but NO real iPhone Safari, real Android Chrome, 3DS, different-billing-address, keep-monthly-checked, or account self-service browser tests have been run yet.**
- **Device access on Dan's M6 Mac:**
  - **iPhone Mirroring:** Standing authorization from Dan (never ask permission in chat, just warn briefly before taking over the screen if Dan is at the desk). App bundle `com.apple.ScreenContinuity`; window usually sits on the second monitor. Note: Wispr Flow overlay can block drags near the very bottom of the phone screen.
  - **Connected Android phone:** Dan has a physical Android phone connected. Note that `adb` was not in the default shell PATH on M6 during handoff prep (`~/Library/Android/sdk` exists from TWA setup; check `~/Library/Android/sdk/platform-tools/adb` or Homebrew `android-platform-tools` / `scrcpy`, or Chrome `chrome://inspect/#devices`). Only ask Dan if the phone needs him to unlock the screen or tap "Allow USB debugging."

---

## Key Decisions Already Made

- **Test mode ONLY (never touch live Great Again T):** Confirm `GET https://absbyai.com/api/aag/config` returns `"mode": "test"` BEFORE entering any card on any device. Never touch `/pages/great-again-t*` or `/api/gat/*`.
- **Safe test email:** Use `delivered@resend.dev` (or a tagged alias Dan prefers if inspecting inbox rendering; `delivered@resend.dev` succeeds cleanly in Resend without spamming Dan's inbox, and Dan's real inbox can be used on 1 transaction if you want to verify live email rendering).
- **Fix real bugs if found:** If a device test uncovers a real bug in `scripts/greens-funnel/` (theme JS/CSS) or `aag-checkout.js` / `aag-offers.js`, fix it in the generator/backend, redeploy ONLY `aag*` files, and re-test the failing device flow until it passes cleanly. Never hand-edit generated Shopify theme files.

---

## Detailed Test Matrix & Plan

### Step 1: Preflight & Device Connection Check
1. Verify `curl -s https://absbyai.com/api/aag/config` returns `"mode":"test","open":true,"upsells":true`.
2. Verify **iPhone Mirroring** opens and shows Dan's iPhone screen cleanly.
3. Verify **Android** connection:
   - Check `~/Library/Android/sdk/platform-tools/adb devices -l` (or install `android-platform-tools` via `brew` if `adb` is missing, and check `chrome://inspect/#devices` in Chrome).
   - If the phone is connected via USB and shows `unauthorized`, ask Dan once to tap "Allow USB debugging" on the Android screen.
   - Use `adb shell am start -a android.intent.action.VIEW -d "..." com.android.chrome`, `adb exec-out screencap -p`, and `adb shell input tap/text/swipe` (or Chrome DevTools remote debugging via `chrome://inspect` / Playwright CDP over forwarded port) to drive real Chrome on the Android phone and capture real device screenshots + console logs!

### Step 2: Execute Core Multi-Device Transaction Matrix

Run **at least these 6 distinct transactions** across all three platforms (record every `orderId`, Shopify test order `#`, Stripe invoice/subscription IDs, statement descriptor, and screenshot of key steps):

| # | Device | Entry & Plan | Card / Payment Variation | Upsell Path | Must Verify |
|---|---|---|---|---|---|
| **T1** | **Desktop Chrome (macOS)** | `/greens?utm_source=qa_desk&gclid=qaDesk1` -> Quiz -> Sales (`?revealed=1` + letter CTA) -> **Free Month (`$9.99`)** | **Declined card first** (`4000 0000 0000 0002`), verify inline error, then retry **same order** with `4242 4242 4242 4242` | **U1:** 6 tubs (`$199`), monthly box **UNTICKED**<br>**U2:** 6+6 (`$247`)<br>**U3:** 6 bottles (`$149`)<br>**U4:** `$67` lifetime | Same `orderId` reused after decline (no orphan pending orders); Stripe subscription **canceled** after U1; total `$671.99`; receipt shows `Replaced by prepaid pack (no monthly charges)`, all 4 offers, shipping timeline, mixing directions; 5 Shopify test orders (`aag-test`); every charge descriptor = `SIXPACKABS.COM`; `aag_orders.attribution` saved `gclid=qaDesk1`. |
| **T2** | **iPhone Safari (iPhone Mirroring)** | `/greens?utm_source=qa_ios&gclid=qaIos2` -> Sales -> **One tub, one time (`$97`)** | `4242 4242 4242 4242` (real iOS keyboard, autofill/input scroll, Stripe Elements tap targets) | Verify **U1 HIDES monthly checkbox** -> **Decline U1, U2, U3, U4** | Trial terms & checkbox hidden on checkout; zero horizontal scroll or zoom-trap on iOS Safari inputs (font-size >= 16px so Safari doesn't auto-zoom awkwardly); receipt shows `$97.00`, Recurring `No`, `No added offers.`, 1 Shopify test order. |
| **T3** | **iPhone Safari (iPhone Mirroring)** | `/greens?utm_source=qa_ios&gclid=qaIos3` -> **Free Month (`$9.99`)** | `4242 4242 4242 4242` + **Billing address different from shipping** | **U1:** 3 tubs (`$177`), monthly box **TICKED** (`keepMonthly=true`)<br>**U2:** Skip<br>**U3:** 1 bottle (`$39`) (verify mystery guard above `U3-L5` first!)<br>**U4:** Skip | Different billing address saved in `aag_orders.bill` and Shopify `billingAddress`; Stripe subscription stays **`trialing`** (NOT canceled!); receipt shows active `$67/mo` next charge date + U1 (`$177`) + U3 (`$39`) = `$225.99`; 3 Shopify test orders. |
| **T4** | **Connected Android (Chrome)** | `/greens?utm_source=qa_and&gclid=qaAnd4` -> Quiz -> Sales -> **Free Month (`$9.99`)** | `4242 4242 4242 4242` | **U1:** 9 tubs (`$299`), monthly box **UNTICKED**<br>**U2:** 1+1 (`$97`)<br>**U3:** 3 bottles (`$89`)<br>**U4:** `$67` lifetime | Smooth mobile rendering, Stripe Elements focus & card input on Android Chrome, U2-L5 3-bottle visual fit, U3 mystery guard pre-reveal, U1 cancels monthly sub, receipt `$561.99`, 5 Shopify test orders. |
| **T5** | **Connected Android (Chrome)** | `/greens?utm_source=qa_and&gclid=qaAnd5` -> **Free Month (`$9.99`)** | **3DS / SCA test card** (`4000 0025 0000 3155`, complete Stripe 3DS modal) | **U1:** Accept 6 tubs (`$199`, complete 3DS if prompted) -> **Back button / reload mid-funnel** -> decline U2-U4 | 3DS challenge modal renders cleanly inside Android Chrome (not clipped); back button / page refresh after U1 redirects forward to U2 and **never double-charges**; Shopify order created once per invoice. |
| **T6** | **Desktop or Mobile** | **Validation, Account Self-Service & Edge Cases** | Test missing fields, bad ZIP, unticked trial checkbox; use signed account link from **T3** (active trial) | Open `/pages/greens-account?o=<T3>&k=<hmac>`:<br>1. Test tampered `k` -> 403 error<br>2. Click **Skip a month** -> verify `trial_end` shifts +30 days in Stripe<br>3. Click **Update card** -> verify Stripe Billing Portal loads cleanly<br>4. Click **Cancel** -> verify Stripe subscription cancels & cancel email triggers | All client & server validations work cleanly; skip, portal redirect, and cancel all succeed on the real Stripe test subscription; reload Thank-You page -> verify `/api/aag/order/:id/tracked` returns `first: false` (no duplicate Google Ads / PostHog purchase event). |

### Additional buyer paths for the same QA pass (not yet verified)

Keep T1–T6 unchanged. Check for a newer receipt first and reuse it if it proves the exact cases below. These are launch QA checks, not new creative review rounds.

| # | Buyer path | Evidence to capture |
|---|---|---|
| **T7** | **First monthly refill.** Create a separate test-only $9.99 trial, decline all offers, and leave the subscription unchanged. If the existing Stripe sandbox clock path is safely available, advance this customer's isolated clock through the first bill. Do not reuse the T3/T6 subscription that is skipped and canceled. | One positive **$67 day-30 invoice**, shipping included, with the original subscription linked to exactly one matching Shopify **test** refill order, one completed app charge and the correct test receipt. Confirm no duplicate order on normal webhook reprocessing; match by invoice ID, not by amount alone. A trialing status, invoice preview or synthetic event is not end-to-end evidence. |
| **T8** | **One-time iPhone buyer takes the pack.** Start a fresh $97 one-time purchase, view the actual WV-09 video on Upsell 1, accept one offered prepaid pack, and decline later offers. | The buyer is not told to use the hidden monthly checkbox or replace a subscription they do not have. Check the pack price and quantity against the approved test offer, one matching test order/receipt line for the pack, and no subscription or scheduled renewal. If WV-09 is not installed yet, record the checkout and video checks separately and leave the video check pending. |

For these two cases, verify Stripe test mode, test-only Shopify orders/non-fulfillment, a test email, and no paid-ad conversion or production purchase reporting before proceeding. The checkout source already has a test-only clock attachment; confirm the deployed sandbox configuration without exposing keys. If safe isolation or a test clock is unavailable, record T7 as pending rather than changing the live setup or substituting a synthetic event. Do not change the offer, publish video, or touch Great Again T for these checks.

### Step 3: Backend & Cross-System Verification (Read-Only Checks)
For each completed test case, query and reconcile across the systems below:
1. **Postgres (`DATABASE_PUBLIC_URL` from `~/.absbyai-secrets.env`):** Check `aag_orders`, `aag_subscriptions`, `aag_charges`, and `aag_offer_choices` rows: exact cents, `status='paid'`, `attribution` JSON, `replaced_at` vs `canceled_at`, `email_sent_at IS NOT NULL`, `last_error IS NULL`.
2. **Stripe Test Mode (`STRIPE_TEST_SECRET_KEY`):** Verify every charge has `calculated_statement_descriptor === 'SIXPACKABS.COM'`, zero unexpected open/unvoided invoices, subscriptions canceled where expected and `trialing` (then shifted +30d, then canceled) on T3/T6.
3. **Shopify Admin (`1yar3v-ie.myshopify.com`):** Verify every paid invoice created exactly **one** Shopify test order (`test: true`, tag `aag-test`, zero duplicate orders, zero shipping charge on upsells, `$9.99` shipping on trial first order, `$0.00` shipping on `$97` single order).
4. **Railway logs (`railway logs --service abs-by-ai`):** Verify zero unhandled 500s, zero `AAG ... failed` errors, and zero rate-limit false positives during the test burst.
5. **Visual & UX audit on real devices:** Flag any iOS Safari zoom/scroll quirks, sticky bar overlaps, tap-target issues, font clipping, or slow Stripe Elements load times; fix any clear bugs in `scripts/greens-funnel/`, redeploy only `aag*` files, and re-verify.

### Step 4: Write Test Receipt
Save a clear receipt at `Docs/AAG_DEVICE_QA_RECEIPT_20261210.md` summarizing T1–T8, exact test order IDs, passed, failed or pending checks, any bugs fixed, and key real-device screenshots saved in the workspace/artifact folder (never commit private screenshots or secrets to the public git repo).

---

## Things to Avoid / Lessons Learned

- **NEVER run test cards against Great Again T** (`/pages/great-again-t-order` is in Stripe LIVE mode). Always verify the URL is `/pages/greens*` and the `TEST MODE` banner is showing.
- **NEVER flip `AAG_STRIPE_*` to live keys or `LAUNCHED = True`** in this task.
- **Warn Dan briefly before driving iPhone Mirroring** if his cursor/screen is active. Remember Wispr Flow can block drags at the very bottom edge of the mirrored iPhone window.
- **Never commit secrets or private screenshots** to the public `Abs By AI` repository.
- **If you fix a theme bug**, edit `scripts/greens-funnel/build_live.py` or `scripts/greens-funnel/live/*.js` (never hand-edit generated Shopify files), deploy via `scripts/greens-funnel/deploy_live.sh` (pushes ONLY `aag*` files to live theme `#196663869762`), and commit only your files.

---

## Relevant Files & Locations

- **Funnel entry URL (test mode):** `https://shop.sixpackabs.com/greens`
- **Backend API (test mode):** `https://absbyai.com/api/aag/config`
- **Backend source:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/aag-checkout.js`, `aag-offers.js`
- **Theme generator & frontend JS:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/scripts/greens-funnel/` (`build_live.py`, `deploy_live.sh`, `live/aag.js`, `live/aag-pay.js`, `live/aag-upgrades.js`)
- **Existing API proof script (reference for DB/Stripe queries):** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/scripts/greens-funnel/proof-deployed.js`
- **Build receipt:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Docs/AAG_FUNNEL_LIVE_BUILD_RECEIPT_20261209.md`
- **Android SDK path:** `~/Library/Android/sdk`
- **Local secrets (never print):** `~/.absbyai-secrets.env` (`STRIPE_TEST_SECRET_KEY`, `DATABASE_PUBLIC_URL`, `GAT_SHOPIFY_*`)

---

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **Assigned by Dan (explicit)** | **Codex (current flagship model), high effort** |
| **If Claude usage is low right now** | Codex (current flagship model), high effort (Dan requested Codex; involves multi-device automation across iPhone Mirroring, Android ADB/Chrome, Desktop Chrome, plus Stripe/Shopify/Postgres reconciliation) |
| **If Claude usage is high / approaching a limit** | **Codex (current flagship model), high effort** |

---

## Starter Prompt for the Next Task

> Read and execute `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261210-aag-funnel-device-test-transactions.md`.
>
> First confirm `https://absbyai.com/api/aag/config` is in Stripe `test` mode (never touch live Great Again T), and check iPhone Mirroring + the connected Android phone (`adb` / Chrome inspect). Then run the full multi-device test transaction matrix (`T1` through `T6`) across **Desktop Chrome**, **iPhone Safari (via iPhone Mirroring)**, and **connected Android Chrome**:
> - `$9.99` Free Month Trial with declined card recovery + all 4 upsells (U1 6 tubs unticked cancels monthly sub)
> - `$97` One-Time tub (verify U1 hides monthly checkbox) + skip all 4
> - `$9.99` Free Month Trial with different billing address + U1 3 tubs with monthly checkbox TICKED (verify monthly sub stays active) + U3 mystery guard + mixed accept/skip
> - `$9.99` Free Month Trial on Android with U1 9 tubs + all 4 upsells, plus a 3DS card (`4000 0025 0000 3155`) and back-button/reload double-charge test
> - Account self-service (`/pages/greens-account`) skip-a-month, card-update portal, cancel, and invalid-token check
>
> Reconcile every order across Postgres (`aag_*`), Stripe test mode (`SIXPACKABS.COM` descriptor), Shopify test orders (`aag-test`), and Railway logs. Fix any real bugs you find, re-test, and write the QA receipt to `Docs/AAG_DEVICE_QA_RECEIPT_20261210.md`.
