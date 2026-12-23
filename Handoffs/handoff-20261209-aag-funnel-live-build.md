# Handoff: Build & Deploy Live All American Greens Funnel at `shop.sixpackabs.com/greens`

**Date:** 2026-12-09
**Project:** sixpackabs.com / Abs By AI (`All American Greens`)
**Business goal this serves:** Profitability (launch the complete live direct-response supplement funnel with one-page Stripe checkout and 4 one-click post-purchase upsells)

---

## Objective

Code and deploy the finalized, Dan-approved **All American Greens** funnel live on **`https://shop.sixpackabs.com/greens`**, mirroring the proven Great Again T production architecture (Shopify Online Store theme templates in `SixPackAbs Shop Theme` + Stripe Elements / Stripe Invoices / Shopify Admin API order sync / one-click saved-card upsells in the Abs By AI Node/Express backend at `https://absbyai.com`). Preserve the locked design, layout, assets, and copy word for word from `Contest/approved/all-american-greens-funnel-final-20261209/`.

---

## Current State

- **Locked visual & copy master (approved by Dan on 2026-12-09):**
  - Folder: `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Contest/approved/all-american-greens-funnel-final-20261209/`
  - Lock doc: `Contest/approved/all-american-greens-funnel-final-20261209/APPROVED.md`
  - Complete working static HTML/CSS/JS prototype + all 41 verified assets in `Contest/approved/all-american-greens-funnel-final-20261209/prototype/`:
    - `index.html`: Prequiz (`#quiz`), Great Again T-modeled one-page Order Cart (`#checkout`), and Order Confirmation screen (`#receipt`) with shipping/tracking and mixing directions.
    - `letter.html` + `letter-data.js`: Main Sales Page (Pre-Reveal & `?revealed=1` Revealed states, 20 verified PubMed studies, cleaned YouTube abs screenshot, updated studio founder portrait, 31-ingredient two-tier table, no Supplement Facts graphic in L19).
    - `upsell.html` + `upsell-data.js`: All 4 full-length post-purchase upsell pages (`?u=1..4`, Option A staged reveal, always-visible verbatim letters, synchronized Offer Cards, unified `Yes, Upgrade My Order` buttons, airtight Upsell 3 mystery guard, 7 real Abs By AI app screens, editorial ingredient photos).
    - `content.js`: Shared funnel configuration and pricing.
    - `assets/` & `letter-art/`: All approved product packshots (`web-front.png`, `web-three-quarter.png`, `eternal-burn-am.webp`, `eternal-burn-pm.webp`, `acv-detox-gummies.png`), Dan's studio portrait (`dan-avatar.jpg` / `story-after-2.jpg`), cleaned `channel-exercise.jpg`, 7 real Abs By AI app screens (`app-taco-bowls.jpg`, `app-salmon.gif`, `app-workout-day.jpg`, `app-exercise.jpg`, `app-home.jpg`, `app-sleep-briefing.jpg`, `goal-lock-screen.jpg`), 3 editorial ingredient photos (`garcinia-fruit.jpg`, `apples-acv.jpg`, `vinegar-cabinet.jpg`), and `archivo.ttf`.
- **Live reference preview (still running locally):** `http://127.0.0.1:11120/` (served from `Contest/greens-funnel-integrated-20261208/`).
- **Proven production stack already running for Great Again T (reuse this exact pattern):**
  - Shopify theme generator reference: `.claude/skills/design-sales-page/reference/gat-letter/build_live.py`, `onepage.py`, `live/gat.js`, `live/gat-pay.js`, `live/gat-upgrades.js`
  - Shopify theme repo: `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme`
  - Live backend on `https://absbyai.com` (Railway): `/Users/danrrose/Projects/Claude/Projects/Abs By AI/gat-checkout.js`, `gat-offers.js`, `gat-invoice-tax.js`

---

## Key Decisions Already Made

- **Target entry URL is `https://shop.sixpackabs.com/greens`:** Shopify Online Store pages live under `/pages/<handle>`; configure a clean Shopify URL Redirect (`/greens` -> `/pages/greens`, preserving all `utm_*` and `gclid` query params) so `shop.sixpackabs.com/greens` is the canonical share/ad URL, or route via whatever custom proxy/redirect is already configured on `shop.sixpackabs.com` (verify existing redirects on the store first).
- **Design F + 9 selections is locked:** Do not alter the visual design, typography (Archivo 18 px phone / 19 px desktop, serif only for studies), colors, or section structure.
- **Copy is 100% locked:** Never edit or rewrite sales letter or upsell letter copy. Source Google Doc for upsells: `https://docs.google.com/document/d/1j4AgUPVSxzakSX0N1UPBxxXTzHX_sxUmtbK8tmO_mlQ/edit` (already compiled verbatim into `upsell-data.js` with zero `[P]` tags, zero gold notes, and zero em/en dashes).
- **One-page Stripe Checkout (`Free Month's Supply $9.99 shipping + $67/mo` OR `One tub, one time $97`):** Uses Stripe Elements (card numbers never touch our server) + Stripe Invoices (so statement descriptor reads `SIXPACKABS.COM`) + Shopify Admin API paid order sync so fulfillment ships automatically.
- **Exact post-purchase upsell flow (zero extra shipping charge on all 4):**
  1. **Upsell 1 (All American Greens Prepaid Packs):** 3 tubs `$177`, 6 tubs `$199` (pre-selected Most Popular), 9 tubs `$299`. Unchecked checkbox *"Keep my monthly $67 shipments on top of this package"* shown **ONLY** for `$9.99 + $67/mo` recurring buyers; leaving it unchecked cancels the monthly Stripe subscription automatically. Hide the checkbox for `$97` one-time buyers.
  2. **Upsell 2 (Eternal Burn AM + PM):** 1+1 `$97`, 3+3 `$147`, 6+6 `$247` (pre-selected Best Value).
  3. **Upsell 3 (ACV Detox Gummies, ROC930, replacing Great Again T):** 1 bottle `$39`, 3 bottles `$89`, 6 bottles `$149` (pre-selected Best Value). **Strict mystery guard:** zero mentions of "apple cider vinegar", "ACV", or "gummies" and zero bottle artwork above `U3-L5` before the video reveal timestamp.
  4. **Upsell 4 (Abs By AI Lifetime Access):** Single payment `$67` for life. Accepting grants instant lifetime access via the existing `grantLifetime` hook in `absbyai.com` (mirroring GAT Upsell 4).
- **Option A staged reveal on main sales page and all 4 upsells:** Top offer card stays hidden until the video reaches its reveal timestamp; full written letter below is ALWAYS visible immediately with working `Yes, Upgrade My Order` buttons and skip links.
- **Order Confirmation screen:** Shows `Order Confirmed` badge, compact Order Summary (base order, charged today, recurring status updating if Upsell 1 replaced monthly, accepted upsells), `SIXPACKABS.COM` statement descriptor note, **When your order will arrive** (2 to 5 business days to ship, 5 to 10 business days arrival, emailed live tracking link), and **How to use All American Greens** (mix 1 scoop into 8 to 12 ounces of cold water, stir or shake until dissolved, and drink). No "Change base choice" or "Start over" buttons.
- **Google Ads & compliance guardrails:** All study lists omit paper titles; keep `noindex` (`LAUNCHED = False`) until Dan confirms live launch; never commit secrets or private media to the public `abs-by-ai` repo.

---

## Detailed Plan

### Step 1: Audit existing Shopify shop & backend wiring (read-only first)
1. Inspect `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme` to confirm current branch, theme layout (`layout/gat.liquid`), and how Great Again T pages/redirects are deployed (`deploy_live.sh`).
2. Inspect `/Users/danrrose/Projects/Claude/Projects/Abs By AI/gat-checkout.js`, `gat-offers.js`, and `server.js` (where `createGatCheckout` is mounted) to confirm how `/api/gat/*` routes, Postgres tables, Stripe keys, Shopify Admin API credentials, Resend emails, and `grantLifetime` work.
3. Check Shopify Admin for existing All American Greens (`ROC937`), Eternal Burn AM + PM, and ACV Detox Gummies (`ROC930`) product/variant IDs and existing URL redirects on `shop.sixpackabs.com`.

### Step 2: Build the All American Greens Shopify Theme Generator & Pages
1. Create a clean build script (mirroring `build_live.py`, e.g. `scripts/greens-funnel/build_live.py`) that reads directly from `Contest/approved/all-american-greens-funnel-final-20261209/prototype/` and generates into `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme`:
   - `layout/aag.liquid` (bare funnel layout, no default Shopify header/footer, loads `Archivo`, PostHog, and `noindex` while `LAUNCHED = False`)
   - `templates/page.aag-sales.liquid` -> `/pages/greens` (main sales page: video + staged reveal + full letter + 20 studies + studio avatar + policy modal)
   - `templates/page.aag-quiz.liquid` -> `/pages/greens-quiz` (4-question prequiz routing to `/pages/greens`)
   - `templates/page.aag-order.liquid` -> `/pages/greens-order` (GAT-modeled one-page checkout with real Stripe Elements mounted into Card number, Expiration, CVV)
   - `templates/page.aag-upsell-1.liquid` .. `page.aag-upsell-4.liquid` -> `/pages/greens-offer-1` .. `/pages/greens-offer-4` (full-length upsells 1 to 4 with Option A video reveal timer, one-click `Yes, Upgrade My Order` API call using the saved order/offerToken, recurring-only checkbox on Upsell 1, airtight Upsell 3 mystery guard, and skip links advancing cleanly)
   - `templates/page.aag-thanks.liquid` -> `/pages/greens-thank-you` (Order Confirmation screen pulling live order & accepted upsells from `/api/aag/order/:id`, rendering `When your order will arrive` and `How to use All American Greens`)
   - `templates/page.aag-account.liquid` -> `/pages/greens-account` (self-service monthly delivery skip / card update / cancel page, mirroring `onepage.py`'s `account_body`)
   - Information/policy pages (`questions`, `contact`, `shipping-and-returns`, `privacy-policy`, `terms`) or reuse shared SixPackAbs.com info pages with All American Greens copy.
   - All verified assets copied into `SixPackAbs Shop Theme/assets/` with `aag-` prefix.
2. Create the Shopify URL Redirect **`/greens` -> `/pages/greens`** (and verify `https://shop.sixpackabs.com/greens?utm_source=test&gclid=test123` preserves query parameters into `localStorage` attribution).
3. Keep `LAUNCHED = False` (`noindex`) until Dan gives the go-ahead for live ad traffic.

### Step 3: Build Backend Checkout, One-Click Upsells & Order Sync (`/api/aag/*`)
1. Mirror `gat-checkout.js` and `gat-offers.js` into `aag-checkout.js` and `aag-offers.js` (keep `aag-*` modules isolated or strictly tested so live Great Again T checkout is never broken).
2. Wire endpoints on `https://absbyai.com`:
   - `GET /api/aag/config`: returns publishable key, mode (`test`/`live`), and verified prices (`single: 9700`, `shipping: 999`, `monthly: 6700`).
   - `POST /api/aag/order`: creates Stripe customer + invoice/subscription (`SIXPACKABS.COM` descriptor), returns `clientSecret`, `orderId`, and signed `offerToken` stored in `sessionStorage`.
   - `POST /api/aag/order/:id/upgrade`: charges the saved payment method one-click for Upsell 1 (`177`/`199`/`299`, canceling monthly Stripe subscription if `keepMonthly === false` on trial orders), Upsell 2 (`97`/`147`/`247`), Upsell 3 (`39`/`89`/`149`), and Upsell 4 (`67`, calling `grantLifetime` to provision instant Abs By AI Lifetime Access + welcome email). Zero extra shipping charged on all 4 upsells.
   - Stripe webhook handler syncing initial paid order, upsell add-ons (adding line items or linked paid orders in Shopify Admin API so fulfillment ships them), and monthly refills.
   - `GET /api/aag/order/:id` & `POST /api/aag/order/:id/tracked`: powers `/pages/greens-thank-you` live receipt, PostHog purchase tracking, and Google Ads conversion firing once per order.
   - `GET/POST /api/aag/account/:id`: powers `/pages/greens-account` skip/update-card/cancel.
   - Resend transactional emails (order confirmation with mixing directions + 2 to 5 business day ship estimate, 7-day pre-refill reminder, Abs By AI lifetime activation email).
3. Confirm exact Railway env vars needed (reuse existing Stripe/Shopify/Resend keys or add `AAG_SHOPIFY_VARIANT_ID`, `AAG_UPSELL_ACV_VARIANT_ID`, `AAG_UPSELL_EB_AM_VARIANT_ID`, `AAG_UPSELL_EB_PM_VARIANT_ID`, etc.) and run full test-mode verification BEFORE switching to live keys.

### Step 4: Flag & Wire Open Pre-Launch Items (`OPEN:`)
- **OPEN (Video embeds & reveal timestamps):** Final edited videos (`WV-08` main VSL and `WV-09` to `WV-12` upsells 1 to 4) are still in video editing. Build the player module to accept YouTube IDs or MP4 URLs + exact `revealAt` seconds in one central config dict (matching `build_live.py`'s `CFG['video']` and `CFG['revealAt']`), keeping the poster stand-in + `?revealed=1` preview override working until final video IDs are dropped in.
- **OPEN (Shopify SKU / Variant IDs):** Confirm live Shopify variant IDs for All American Greens (`ROC937`), Eternal Burn AM, Eternal Burn PM, and ACV Detox Gummies (`ROC930`) before flipping from test mode to live mode.
- **OPEN (Front-end film stills & $97 store listing capture):** Main letter retains clean labeled placeholder frames (`L2, L9, L10-L14, L15, L16 glass, L17 trio, L18, L23`). Wire clean config slots so they drop straight in once exported.
- **OPEN (Copy/supplier confirmations from Upsell Doc Part E):** Remind Dan before live ad traffic to confirm: (a) Rocktomic ROC937 restock window (8 to 12 weeks) and shelf life (1 year), (b) Rocktomic ROC930 "GMP-certified" vs. "GMP-compliant", (c) Google Ads conversion label for All American Greens.
- **OPEN (Pre-launch check on `L20b` buyer reviews):** Keep hidden at launch until real verified buyer reviews exist.

### Step 5: Automated & Visual End-to-End Verification
1. Verify all built pages locally AND on Shopify staging/live preview across **360 px, 390 px, 768 px, and 1440 px** with Playwright (`channel="chrome"`):
   - Zero console errors, zero HTTP 4xx/5xx, zero broken images, zero horizontal overflow.
   - Upsell 3 pre-reveal mystery guard: zero occurrences of `apple cider`, `vinegar`, `acv`, or `gumm` above `U3-L5`.
   - Zero `[P]` tags, zero gold notes, zero em/en dashes in upsell copy.
   - All upsell buy buttons read `Yes, Upgrade My Order`.
2. Run a complete **Stripe test-mode end-to-end purchase** (`4242 4242 4242 4242`) for BOTH base plans:
   - **Flow A (`$9.99` Free Month Trial):** Buy -> Upsell 1 (accept 6 tubs `$199` with checkbox unchecked -> verify monthly Stripe subscription is canceled) -> Upsell 2 (accept 6+6 `$247`) -> Upsell 3 (accept 6 bottles `$149`) -> Upsell 4 (accept `$67` -> verify Abs By AI lifetime granted) -> Order Confirmation shows all accepted items, `Replaced by prepaid pack (no monthly charges)`, shipping timeline, and mixing directions.
   - **Flow B (`$97` One-Time):** Buy -> verify Upsell 1 hides monthly checkbox -> skip all 4 -> Order Confirmation shows `$97`, `No` recurring, `No added offers.`, shipping timeline, and mixing directions.
3. Verify `https://shop.sixpackabs.com/greens` loads cleanly and preserves `utm_*` / `gclid` params.
4. Commit and push cleanly using `scripts/git/safe-push.sh` (never commit secrets or private media; never break live Great Again T routes).

---

## Things to Avoid / Lessons Learned

- **Never touch or regress live Great Again T (`gat-checkout.js`, `gat-offers.js`, `/pages/great-again-t*`):** Great Again T is live in production. Keep All American Greens routes, templates, assets, and Stripe/Shopify metadata cleanly namespaced (`aag-*`, `/api/aag/*`, `/pages/greens*`).
- **Do not hand-edit generated Shopify theme files:** Follow `build_live.py`'s generator pattern so updates never get overwritten on rebuild.
- **Upsell 3 mystery guard is strict:** Never show the pinned top bar, page `<title>`, header badge, progress label, or top offer card with ACV/gummies text before the video reveal timestamp.
- **Mobile 3-bottle reveal overflow trap:** In `U2-L5`, All American Greens + Eternal Burn AM + Eternal Burn PM side-by-side overflowed 360/390 px until constrained with `max-height: min(155px, 34vw); max-width: 47%` on mobile. Keep those exact responsive rules from locked `prototype/upsell.html`.
- **Never leak model or designer names** anywhere in comments, HTML, filenames, or meta tags.
- **Playwright on Dan's Mac:** Launch Chromium with `channel="chrome"` (installed Chrome; default `chrome-headless-shell` is not installed).
- **Safe git pushes only:** Use `scripts/git/safe-push.sh -m "<msg>" -- <files>` in the `Abs By AI` repo. Never run `git add -A` or `git pull --rebase`.

---

## Relevant Files & Locations

- **Locked design & copy master:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Contest/approved/all-american-greens-funnel-final-20261209/` (`APPROVED.md` + `prototype/`)
- **Live local preview:** `http://127.0.0.1:11120/` (source: `Contest/greens-funnel-integrated-20261208/`)
- **Upsell copy Google Doc:** `https://docs.google.com/document/d/1j4AgUPVSxzakSX0N1UPBxxXTzHX_sxUmtbK8tmO_mlQ/edit`
- **Shopify theme repo:** `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme`
- **GAT live generator reference:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/design-sales-page/reference/gat-letter/` (`build_live.py`, `onepage.py`, `live/gat.js`, `live/gat-pay.js`, `live/gat-upgrades.js`)
- **GAT live backend reference:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/gat-checkout.js`, `gat-offers.js`, `gat-invoice-tax.js`
- **Target live URL:** `https://shop.sixpackabs.com/greens`

---

## Model, Effort & Swarm Split (Dan's Chosen Setup: Opus Orchestrating Neon)

**Chosen execution mode:** Antigravity `/swarm` with **Claude Opus** orchestrating and owning the high-stakes billing backend, and a **Gemini 4 Neon** worker owning the Shopify theme, front-end templates, assets, and visual/Playwright checks. No global Settings changes are needed.

### Exact Ownership Split

| Owner | Model | Scope of Work |
|---|---|---|
| **Coordinator + Billing Backend** | **Claude Opus** (coordinator of the `/swarm` chat) | 1. Inspect `gat-checkout.js`, `gat-offers.js`, `gat-invoice-tax.js`, `server.js`, and Shopify Admin product/variant IDs.<br>2. Build & wire isolated `/api/aag/*` backend (`aag-checkout.js`, `aag-offers.js`): Stripe Elements, Stripe Invoices (`SIXPACKABS.COM` descriptor), 30-day recurring trial (`$9.99` -> `$67/mo`), one-time `$97`, one-click saved-card upsells 1 to 4 (zero extra shipping), Upsell 1 automatic monthly subscription cancellation when checkbox is unchecked, Upsell 4 `grantLifetime` for Abs By AI, Shopify Admin API paid order sync, Resend emails, and `/pages/greens-account` self-service.<br>3. Run full Stripe test-mode end-to-end flows (`4242 4242 4242 4242`) for both `$9.99` trial and `$97` one-time paths.<br>4. Audit the final git diff to verify zero regressions on live Great Again T (`gat-*` / `/pages/great-again-t*`). |
| **Theme, Front-End & Visual QA Worker** | **Gemini 4 Neon** (spawned via `swarm` `add`, picking the Neon model listed by `swarm` `models`) | 1. Build the All American Greens Shopify theme generator (`scripts/greens-funnel/build_live.py`) from the locked prototype at `Contest/approved/all-american-greens-funnel-final-20261209/prototype/`.<br>2. Generate `layout/aag.liquid`, all `templates/page.aag-*.liquid` pages (quiz, sales, one-page order cart, upsells 1 to 4, thank-you confirmation, account, info/policy pages), and `aag-*` assets inside `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme`.<br>3. Wire front-end Stripe Elements mount + `/api/aag/*` endpoints defined by Opus, Option A staged video reveal, and the `/greens` -> `/pages/greens` Shopify URL redirect (preserving `utm_*` and `gclid`).<br>4. Run Playwright (`channel="chrome"`) across 360 px, 390 px, 768 px, and 1440 px verifying 0 console errors, 0 broken images, 0 overflow, strict Upsell 3 mystery guard above `U3-L5`, and pixel parity with the locked prototype. |

*Fallback if started in a Neon chat instead of Opus:* The coordinator calls `swarm(action="models")` and spawns an **Opus** worker to own all Stripe/Shopify backend & billing code and perform the final audit while Neon owns the Shopify theme and front-end build.

### Standard Reference Table (if running solo instead of `/swarm`)

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | **Claude Opus, extended thinking** |
| **If Claude usage is high / approaching a limit** | **Codex (current flagship model), high effort** or **Gemini 4 Neon, high** |

---

## Starter Prompt for the Next Task (Paste into a New Antigravity Chat)

**How to launch:** Open a **New Conversation** in Antigravity, select **Claude Opus** in the model dropdown at the bottom of the chat box (no Settings change needed), and paste the prompt below starting with `/swarm`:

> /swarm Read and execute the complete coding handoff at:
> `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261209-aag-funnel-live-build.md`
>
> You are orchestrating the live build of the locked All American Greens funnel to `https://shop.sixpackabs.com/greens` from `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Contest/approved/all-american-greens-funnel-final-20261209/prototype/`.
>
> Follow the exact Opus + Neon split in the handoff:
> 1. Run `swarm(action="models")` first to see exact available model names.
> 2. **Opus (you, or an Opus worker if this chat started on Neon) owns all billing and backend plumbing:** `aag-checkout.js`, `aag-offers.js`, Stripe Elements + Stripe Invoices (`SIXPACKABS.COM`), 30-day recurring trial (`$9.99` -> `$67/mo`) vs. `$97` one-time, Upsell 1 automatic monthly subscription cancel when unchecked, one-click Upsells 1 to 4 with zero extra shipping, Upsell 4 `grantLifetime`, Shopify Admin API order sync, Resend emails, account self-service endpoints, Stripe test-mode end-to-end verification, and final audit confirming zero regressions on live Great Again T.
> 3. **Spawn a Gemini 4 Neon worker to own the Shopify theme and front-end build:** `scripts/greens-funnel/build_live.py`, `layout/aag.liquid`, all `templates/page.aag-*.liquid` pages and `aag-*` assets in `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme`, the `/greens` -> `/pages/greens` Shopify URL redirect preserving `utm_*`/`gclid`, strict Upsell 3 mystery guard, and Playwright (`channel="chrome"`) visual + responsive verification across 360 px, 390 px, 768 px, and 1440 px.
>
> Preserve the locked visual design, product artwork, and every word of sales and upsell copy verbatim. Keep `LAUNCHED = False` (`noindex`) and Stripe test mode active until verified, and report any missing Shopify SKU variant IDs or video embeds needed before flipping live.
