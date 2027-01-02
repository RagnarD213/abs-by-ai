# All American Greens Sales Pause Receipt (Unified #212)

- **Date:** 2027-01-02 (America/Chicago)
- **Approval reference:** Unified `#212` (`greens_storefront_20261231`, `Handoff-212-Greens.md`)
- **Status:** Completed and live-verified. Reopening left to Daniel.
- **Safety confirmed:** Zero live charges, zero test orders created, zero order cancellations, zero inventory counts falsified, zero new email capture forms, zero delivery estimates, zero advertising changes, and zero supplier changes.

## 1. Exact Production Changes

### A. Shopify Product & Variants (`1yar3v-ie.myshopify.com` / `https://shop.sixpackabs.com`)
- **Product:** `gid://shopify/Product/15645064659266` (`all-american-greens`, SKU `ROC937`)
  - `title`: `"All American Greens (Backordered)"` -> `"All American Greens"` (removed stale backorder suffix)
  - `status`: `ACTIVE` (preserved; URL `/products/all-american-greens` stays HTTP 200)
  - `tracksInventory`: `true`, `totalInventory`: `0` (unchanged; counts not falsified)
- **Exact 3 variants changed (`inventoryPolicy`: `CONTINUE` -> `DENY`; tracked counts preserved at `0`):**
  - `68915171754306` (`1 tub`, `$97.00`, `ROC937`, inventory item `70908469379394`): `DENY`, qty `0`, `sellableOnlineQuantity: 0`, `availableForSale: false`
  - `68915171787074` (`3 tubs`, `$267.00`, `ROC937, ROC937, ROC937`, inventory item `70908469412162`): `DENY`, qty `0`, `sellableOnlineQuantity: 0`, `availableForSale: false`
  - `68915171819842` (`6 tubs`, `$483.00`, `ROC937` x6, inventory item `70908469444930`): `DENY`, qty `0`, `sellableOnlineQuantity: 0`, `availableForSale: false`
- **Unrelated Shopify products:** All 19 other active products read back unchanged (`CONTINUE`, `availableForSale: true`).

### B. Shopify Live Theme `#198106284354` (`SixPackAbs Live (Speed Dec 30)`)
Pushed only 11 scoped files using `shopify theme push --allow-live --nodelete --only`:

| File | Before SHA-256 (16) | After SHA-256 (16) | Change summary |
|---|---|---|---|
| `sections/home-six.liquid` | `e4b1bbe5532063bd` | `05ef82546be487ec` | Show disabled `Sold out` badge instead of `Choose supply` when unavailable |
| `snippets/product-card.liquid` | `e992e4df5fa1369f` | `08183797fd334029` | Show disabled `Sold out` badge on catalog cards when unavailable |
| `sections/main-product.liquid` | `62f2985c74a4e71a` | `3a6c64825edbf9e1` | Disabled `Sold out` main button, removed hidden `form.notify` email capture, replaced shipnote with `Currently sold out`, rendered disabled `Sold out` mobile sticky bar, and marked unavailable Suggested Supplements `Sold out` |
| `snippets/offer-row.liquid` | `740ad971f521d0a9` | `1e87b49c9e09a9b3` | Show `Sold out` on all 3 pack rows and hide stale savings/free-shipping promises when unavailable |
| `snippets/cart-body.liquid` | `90cec56517733755` | `a5f8933548921827` | Flag stale unavailable cart items `Sold out`, disable `+` and checkout (`Remove sold out items to check out`), keep `Remove` active so shoppers can continue with remaining items |
| `sections/header.liquid` | `40d5980b896b3298` | `daed535efe7a01ad` | Show `Sold out` in desktop mega menu and mobile menu when unavailable |
| `sections/main-search.liquid` | `fad27ddd9afd0e46` | `ae16106d804f8cc5` | Show `Sold out` in search results when unavailable |
| `assets/theme.js` | `961b898c88b82df1` | `6eb427f180995efc` | Guard `add()` against unavailable variants, re-sync button state in `finally`, sync mobile sticky button `.off`/disabled state, and add passive scroll listener for reliable mobile sticky reveal |
| `assets/aag-pay.js` | `34fce634f8b33b21` | `c464d5c7cc058d8b` | Read `/api/aag/config` `soldOut`/`paused`/`!open`, show top `Sold out` banner with link to `/collections/all`, disable all inputs/options/pay button, skip Stripe mount and checkout-lead capture |
| `assets/aag.js` | `9155609d1ad1b055` | `9535614b85f48c0f` | Show `Sold out` banner on `/pages/greens` and `/pages/greens-quiz`, disable all sales CTAs and sticky `#pinned-offer-bar` |
| `assets/aag-upgrades.js` | `7512a04c43f8419f` | `22173e571ca7ef5d` | Show `Sold out` banner on `/pages/greens-offer-1` and disable accept/pinned CTAs while keeping Skip buttons enabled so buyers continue to non-Greens offers |

### C. Separate Checkout Backend (`RagnarD213/abs-by-ai`, Railway `abs-by-ai` `c610eb7c-eece-4ec1-bed0-b5dfdde01417`)
- **Baseline `origin/main` SHA:** `4ee3ed3db0a9f65095843d058514e2f8c0380bbf`
- **Implementation commit SHA:** `2bc68bd289efb240a43d3347f990dfecb628a801`
- **Railway production deployment:** `c4d655a8-23a4-4364-b312-65185cdd3b42` (`SUCCESS`, started `2027-01-02 09:28:11 -06:00`)
- **Code files changed:**
  - `aag-checkout.js`: Added `AAG_SALES_PAUSED` flag; suppresses `backorderDelay` when paused; `/api/aag/config` returns `open: false, paused: true, soldOut: true, backorderDelay: null`; `POST /api/aag/order` blocks fresh trial/single and stale unpaid sessions (`409 All American Greens is currently sold out.`, zero DB/Stripe writes) while preserving `{ resume: true }` for already-paid orders; `available()` blocks steps `0`, `1`, `'extra-unit'` whenever paused even if Shopify inventory later changes above 0. Existing webhooks, order summaries, account self-service, and sweeps remain untouched.
  - `aag-offers.js` & `single-addon.js`: Skip AAG step 1 (3/6/9 bundles) and extra-unit add-on when paused so in-flight buyers continue to Eternal Burn AM+PM, ACV Detox Gummies, Abs By AI, and GAT receipt; block direct POSTs to step 1 accept and extra-unit quote/accept with `409` while preserving settlement of any already-paid invoice.
  - `gat-greens.js`: `available()` returns `false` when `AAG_SALES_PAUSED` is set, causing GAT step 4 to fall back to Abs By AI lifetime access.
  - `receipt-addon.js`: Blocks `GAT -> AAG` receipt add-on whenever `AAG_SALES_PAUSED` is set while preserving already-paid receipts and `AAG -> GAT` receipt add-on (allowing AAG orders that skipped step 1 to still complete steps `[2, 3, 4]`).
  - `funnel-emails.js`: Gates `POST /api/aag/checkout-lead` and AAG abandoned-cart recovery sweep when paused; exposes `aag.paused: true` and `aag.backorderDelay: null` on `/api/funnel-emails/status`; preserves AAG post-purchase retention and all GAT email flows.
  - `scripts/greens-funnel/live/{aag,aag-pay,aag-upgrades}.js`: Synced with live Shopify theme assets.
  - `scripts/checkout/test-aag-pause-212.js`: Added isolated end-to-end backend test suite covering pause enforcement even with live stock simulated at 25 + `CONTINUE`.
- **Railway non-secret environment variable changes (service `abs-by-ai`, env `production`):**
  - `AAG_SALES_PAUSED`: unset -> `1`
  - `AAG_CART_RECOVERY_ENABLED`: `true` -> `false`
  - `AAG_BACKORDER_MODE`: `1` -> deleted
  - `AAG_BACKORDER_DELAY`: `4 to 6 weeks` -> deleted
  - `GAT_RECEIPT_ADDON`: `live:aag:4700:ROC937` -> deleted
  - **Preserved unchanged:** `AAG_UPSELLS_OPEN=1`, `AAG_RECEIPT_ADDON=live:gat:4700:DANIE-MV-6013`, `AAG_RETENTION_EMAILS_ENABLED=true`, `AAG_TRIAL_DAYS=60`, `AAG_SHOPIFY_VARIANT_ID=68915171754306`, `GAT_UPSELLS_OPEN=1`, `GAT_CART_RECOVERY_ENABLED=true`, `GAT_RETENTION_EMAILS_ENABLED=true`, `GAT_GREENS_UPSELL` (unset).

## 2. Verification & Tests Passed

### Automated Backend Suites (all exit 0)
- `scripts/checkout/test-aag-pause-212.js`: Verified pause blocks trial, single, stale unpaid sessions, step 1 bundles (3/6/9), extra-unit quote/accept, GAT step 4 Greens upsell (falls back to Abs By AI), GAT receipt AAG add-on, and AAG checkout-lead/cart-recovery even when Shopify inventory is simulated at qty `25` with `CONTINUE`; verified existing paid orders, account self-service, webhooks, AAG non-Greens upsells (steps 2-4 + GAT receipt), and AAG retention emails stay intact.
- Existing regression suites: `proof-receipt-stock.js`, `test-shopify-greens-notice.js` (4/4), `funnel-emails.test.js` (5/5), `proof-extra-unit.js` (32/32), `proof-greens.js`, `test-aag-backend.js` (11/11).

### Live Production Verification (2027-01-02, safe negative tests only)
1. **Shopify Admin GraphQL readback:** Product `15645064659266` title `"All American Greens"`, `ACTIVE`, `tracksInventory: true`, `totalInventory: 0`; all 3 variants (`68915171754306`, `68915171787074`, `68915171819842`) are `DENY`, qty `0`, `availableForSale: false`; 19 unrelated active products intact (`CONTINUE`, `availableForSale: true`).
2. **Live Backend API (`https://absbyai.com`):**
   - `GET /api/aag/config` -> `200` (`open: false, paused: true, soldOut: true, upsells: true, backorderDelay: null`).
   - `POST /api/aag/order` (trial, single, and stale unpaid session) -> `409 All American Greens is currently sold out.` (no `clientSecret`, zero DB/Stripe writes).
   - `POST /api/aag/checkout-lead` -> `200 { ok: true, gated: true }`.
   - `GET /api/funnel-emails/status` -> `aag.paused: true, aag.cart: false, aag.backorderDelay: null, aag.retention: true`, `gat.cart: true, gat.retention: true`.
   - `GET /api/gat/config` -> `200` (`open: true, upsells: true`).
   - Existing servicing endpoints alive: `/api/aag/order/:id` (404 on unknown ID), `/api/aag/account/:id` (403 on bad token), `/api/aag/stripe-webhook` (400 on bad signature), `/pages/greens-account` & `/pages/greens-thank-you` (HTTP 200).
3. **Live Shopify Storefront (desktop 1440x900 & mobile 390x844, visually inspected via screenshots):**
   - Homepage, catalog (`/collections/all`), mega menu, mobile menu, and search (`/search?type=product&q=greens`) all show `Sold out` for All American Greens while all other 7 visible store products show `Choose supply`.
   - Product page (`/products/all-american-greens` and `?variant=...` for all 3 packs): HTTP 200, title `All American Greens`, all 3 pack radios disabled with `Sold out`, main button disabled `Sold out`, mobile sticky bar reveals on scroll with disabled `Sold out`, shipnote `Currently sold out`, JSON-LD `OutOfStock` x3, zero back-in-stock email form (`form.notify` absent).
   - Direct `/cart/add.js` POSTs for all 3 Greens variants return HTTP `422` (`already sold out`), leaving cart count at `0`.
   - Direct Shopify cart permalinks (`/cart/68915171754306:1`, `68915171787074:1`, `68915171819842:1`) hit Shopify's blocking `Out of stock` modal (`SOLD OUT`, `Return to store`, total `$0.00`).
   - Mixed cart permalink (`/cart/68915171754306:1,68049214570818:1`) flags All American Greens `SOLD OUT`, removes it, and offers `Continue checkout` for Electro Creatine (`$47.00`).
   - Unrelated products (`Electro Creatine`, `Great Again T`, `ACV Detox Gummies`) add to cart (`200`), render normal enabled `Check out` in cart drawer, and were cleared back to `0`.
4. **Live Separate Funnel Pages (desktop & mobile, visually inspected):**
   - `/pages/greens?offer=1`: Top `Sold out` banner with link to `/collections/all`, sticky bar `Currently sold out` + disabled `Sold out`, all 7 order CTAs disabled `Sold out`, zero `4 to 6 weeks` or `backorder` text.
   - `/pages/greens-order` (trial & `?option=single`, desktop & mobile): Top `Sold out` banner, all inputs/radios/pay button disabled (`Sold out`), `0` Stripe iframes mounted, `0` `/api/aag/checkout-lead` calls, zero stale delay promises.
   - `/pages/greens-offer-1?offer=1`: Top `Sold out` banner, all accept/pinned buttons disabled `Sold out`, all 5 Skip buttons enabled.
   - `/pages/greens-quiz`: Top `Sold out` banner shown, zero stale delay promises.
   - `/pages/great-again-t-order`: Unaffected (`Complete My Order` enabled, 6 Stripe iframes mounted, no sold-out banner).

## 3. Remaining Gaps & Scope Notes

1. **`sixpackabs.com` (WordPress marketing site, outside Shopify/checkout scope):** The static supplement grid in `sixpackabs/theme/sixpackabs-child/inc/render.php` still lists a static `$97` card for All American Greens linking to `https://shop.sixpackabs.com/products/all-american-greens` (where it immediately displays `Sold out` and blocks purchase). Left untouched per approved scope.
2. **Pre-existing stale Shopify browser cart:** Because overselling was flipped to `DENY` at `0` inventory before browser verification, a brand-new stale cart containing Greens could not be seeded afterward. That path is covered by (a) live `snippets/cart-body.liquid` blocking checkout and keeping `Remove` active for unavailable items, (b) live mixed permalink verification showing Shopify Checkout removes Greens (`SOLD OUT`) and offers `Continue checkout` for Electro Creatine, and (c) live `409` rejection of stale unpaid sessions on `/api/aag/order`.
3. **Existing order confirmation template (`templates/page.aag-thanks.liquid`):** Retains its existing shipping-delay info card intentionally for customers checking receipts of already-placed orders; new visitors cannot place an order.
4. **Local M6 working copies:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI` and `~/Projects/Claude/Projects/SixPackAbs Shop Theme` had unrelated uncommitted work from other sessions and were left untouched. Backend commits are on GitHub `origin/main` and Railway production; live Shopify theme `#198106284354` was updated directly from its live pull.

## 4. Rollback / Reopen Instructions (For Daniel Only)

Do not execute until Daniel explicitly authorizes reopening All American Greens sales (and confirm whether reopening with real stock > 0 or backorder mode):

1. **Shopify Product `15645064659266` (`all-american-greens`):**
   - If reopening with real inventory: enter verified stock quantities on the 3 variants (`68915171754306`, `68915171787074`, `68915171819842`) and keep `inventoryPolicy: DENY` (recommended) or restore `CONTINUE` only if Daniel explicitly wants backorders again.
   - If restoring exact pre-pause backorder state: set `inventoryPolicy: CONTINUE` on all 3 variants and (if desired) restore title `"All American Greens (Backordered)"`.
2. **Railway Production Variables (service `abs-by-ai`, env `production`):**
   - Delete `AAG_SALES_PAUSED` (or set `AAG_SALES_PAUSED=0`).
   - Set `AAG_CART_RECOVERY_ENABLED=true`.
   - Set `GAT_RECEIPT_ADDON=live:aag:4700:ROC937` (if re-enabling the GAT receipt Greens add-on).
   - Only if reopening in backorder mode: restore `AAG_BACKORDER_MODE=1` and `AAG_BACKORDER_DELAY="4 to 6 weeks"` (or updated window approved by Daniel).
   - Verify Railway redeploy completes `SUCCESS` and `GET https://absbyai.com/api/aag/config` returns `open: true, paused: false, soldOut: false`.
3. **Shopify Live Theme `#198106284354`:**
   - **Normal reopen:** No theme rollback is required. All 11 edited theme files automatically switch back to normal live buying UI (`Choose supply`, `Add to cart`, Stripe checkout, upsells) as soon as Shopify variants are available and `/api/aag/config` returns `open: true` (while keeping the improved sold-out/cart-guard safety for any future stockout).
   - **Exact pre-pause theme rollback (if ever wanted):** Push the pristine pre-pause pull of the 11 files saved on M6 at `/Users/danrrose/.gemini/antigravity/brain/b803e14a-ada9-44ed-993e-a7fabf2aeea7/scratch/shopify-theme-before/` using `shopify theme push --store 1yar3v-ie.myshopify.com --theme 198106284354 --allow-live --nodelete --only ...`.
4. **Backend Code Rollback (if ever wanted):**
   - Simply removing `AAG_SALES_PAUSED` on Railway reopens sales without reverting code. To revert code completely, `git revert 2bc68bd289efb240a43d3347f990dfecb628a801` on `origin/main`.
