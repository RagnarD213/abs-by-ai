# Handoff: Add All American Greens & ACV Detox Gummies to Shopify + Publish Store & SixPackAbs.com Homepage Listings

**Date:** 2026-12-10
**Project:** sixpackabs.com / shop.sixpackabs.com / Abs By AI (`All American Greens` + `ACV Detox Gummies` + `Eternal Burn AM/PM` pricing sync)
**Business goal this serves:** Profitability (unlock real-money Shopify fulfillment for the All American Greens funnel and publish compliant public store listings matching the VSL comparison prices)

---

## Objective

1. Add **All American Greens** (`all-american-greens`, Rocktomic SKU `ROC937`) and **ACV Detox Gummies** (`acv-detox-gummies`, Rocktomic SKU `ROC930`) to the Shopify store (`1yar3v-ie.myshopify.com`) with Rocktomic fulfillment wired, using Dan's confirmed prices (**$97 / $267 / $483** for Greens and **$49 / $135 / $244** for Gummies), and record their live Shopify variant IDs into the Railway backend (`AAG_SHOPIFY_VARIANT_ID`, `AAG_UPSELL_ACV_VARIANT_ID`, `AAG_PACK_VARIANTS`). Keep `AAG_STRIPE_*` in **test mode** until Dan says to flip live.
2. Raise the existing store prices for **Eternal Burn AM** and **Eternal Burn PM** from `$47 / $129 / $234` to **`$67 / $184 / $334`** across Shopify Admin, `SixPackAbs Shop Theme`, and `sixpackabs.com`, so the public store matches Upsell 2's "$67 a bottle / Regular $134 for both" anchor.
3. Build and publish the compliant product pages for All American Greens and ACV Detox Gummies on **`https://shop.sixpackabs.com`** using the **pre-written Neon copy below verbatim** (Codex MUST NOT write or rewrite any marketing copy).
4. Reorder the supplement lineup on **both** homepages (`https://sixpackabs.com/` Supplements row and `https://shop.sixpackabs.com/` homepage grid) in exact left-to-right order:
   1. **All American Greens** (`$97`)
   2. **ACV Detox Gummies** (`$49`)
   3. **Electro Creatine** (`$47`)
   4. Great Again T (`$47`)
   5. Eternal Burn AM (`$67`)
   6. Eternal Burn PM (`$67`)
   7. Carb Curber (`$47`)
   8. Z Shred Support (`$47`)

---

## Current State

- **Shopify store (`1yar3v-ie.myshopify.com`, live theme `#196663869762`):**
  - Currently has 6 supplement products (each with 1/3/6 pack products/variants): `electro-creatine`, `great-again-t`, `eternal-burn-am`, `eternal-burn-pm`, `carb-curber`, `z-shred-support`.
  - **All American Greens (`ROC937`)** and **ACV Detox Gummies (`ROC930`)** are **NOT** in Shopify Admin yet.
  - **Eternal Burn AM & PM** are currently priced at `$47` (1 bottle), `$129` (3 bottles), `$234` (6 bottles) in Shopify Admin (`eternal-burn-am`, `eternal-burn-am-3-bottles`, `eternal-burn-am-6-bottles`, and matching `eternal-burn-pm*` products). Their variant IDs are already wired into Railway (`AAG_UPSELL_EB_AM_VARIANT_ID=68049478943042`, `AAG_UPSELL_EB_PM_VARIANT_ID=68049478582594`, plus `AAG_PACK_VARIANTS` for 1/3/6 packs).
- **All American Greens live funnel (already deployed in Stripe test mode, `noindex`):**
  - Live at `https://shop.sixpackabs.com/greens` -> `/pages/greens` (design approved by Dan 2026-12-10; all 4 upsell pages reviewed and approved by Dan 2026-12-10).
  - Backend `/api/aag/*` (`aag-checkout.js`, `aag-offers.js`) keeps live-mode checkout closed until `AAG_SHOPIFY_VARIANT_ID` is set (and live upsells closed until `AAG_UPSELL_ACV_VARIANT_ID` + `AAG_UPSELLS_OPEN=1` are set).
- **`SixPackAbs Shop Theme` (`/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme`):**
  - Live store theme is `#196663869762` (`SixPackAbs GAT VSL Staging`); `#195457614146` is unpublished.
  - **IMPORTANT:** The theme repo currently has uncommitted edits from another session (`assets/gat-pay.js`, `assets/gat-poster.jpg`, `assets/gat.css`, `assets/gat.js`, `sections/home-opening.liquid`, `snippets/pd.liquid`, `templates/page.gat-*.liquid`, `tools/gen.py`, `tools/products.json`). Inspect `git diff` on `tools/products.json`, `tools/gen.py`, `snippets/pd.liquid`, and `sections/home-opening.liquid` FIRST so you build on top of live store compliance wording without overwriting anyone's work or accidentally pushing unrelated `gat-*` edits.
- **`sixpackabs.com` WordPress child theme (`/Users/danrrose/Projects/Claude/Projects/Abs By AI/sixpackabs/theme/sixpackabs-child/`):**
  - `inc/render.php` -> `spa_shop_products()` defines the homepage Supplements row.
  - `inc/blocks.php` -> `spa_render_supplements()` renders cards linking to `shop.sixpackabs.com/products/<handle>` with `assets/img/shop/<handle>-420.jpg` and `<handle>-840.jpg` (420x345 / 840x690).
  - `assets/css/site.css` line 673 currently sets `.spa-supp__rail` on desktop to `grid-template-columns: repeat(6, 1fr);` (needs updating for 8 products).
  - **IMPORTANT:** `sixpackabs/theme/sixpackabs-child/` also has uncommitted local edits from another session (`inc/render.php`, `inc/blocks.php`, `inc/sync.php`, `templates/front-page.html`, `templates/single.html`, plus stray `site 2.css` / `head 2.php` files). Inspect `git diff` before editing and never include duplicate `* 2.*` files in the upload ZIP.
- **Compliance-checked listing copy is ALREADY WRITTEN by Gemini 4 Neon:**
  - Canonical file: `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/aag-shopify-listings-20261210/LISTING-COPY.md` (and copied verbatim in the **Approved Verbatim Copy** section below).

---

## Key Decisions Already Made (Do Not Relitigate)

- **STRICT COPY RULE (Dan, 2026-12-06 & 2026-12-10):** Codex is removed from marketing writing. **Do NOT write, rewrite, or embellish any product copy.** Install the exact Neon-written copy from `LISTING-COPY.md` / below verbatim.
- **Super-tame Google Ads compliance:** Factual ingredient-and-use descriptions only, identical in restraint to the live Electro Creatine page. Zero health, weight-loss, fat-burning, cleansing, toxin, energy, immunity, gut, hormone, or anti-aging claims. The product name `ACV Detox Gummies` is fixed, but the word `detox` must NEVER appear anywhere else in text copy.
- **Confirmed Pricing (Dan, 2026-12-10):**
  - **All American Greens (`all-american-greens`):** 1 tub **`$97.00`** | 3 tubs **`$267.00`** | 6 tubs **`$483.00`**
  - **ACV Detox Gummies (`acv-detox-gummies`):** 1 bottle **`$49.00`** | 3 bottles **`$135.00`** | 6 bottles **`$244.00`**
  - **Eternal Burn AM & Eternal Burn PM (raised to match Upsell 2):** 1 bottle **`$67.00`** | 3 bottles **`$184.00`** | 6 bottles **`$334.00`**
- **Homepage Order on BOTH `sixpackabs.com` and `shop.sixpackabs.com` (left to right):**
  `all-american-greens`, `acv-detox-gummies`, `electro-creatine`, `great-again-t`, `eternal-burn-am`, `eternal-burn-pm`, `carb-curber`, `z-shred-support`.
- **Do NOT flip Stripe to live mode or set `LAUNCHED = True` in this task:** Keep the All American Greens funnel in Stripe test mode and `noindex` until Dan's device tests, videos, and final go-ahead are complete.

---

## Detailed Plan

### Step 1: Audit Rocktomic Fulfillment + Shopify Admin Product Structure
1. Check Dan's signed-in Shopify Admin (`https://admin.shopify.com/store/1yar3v-ie/products`) and installed fulfillment apps (Supliful + Rocktomic 2.0) to see how existing products are structured (single product with `Supply` 1/3/6 variants vs. separate pack products like `eternal-burn-am-3-bottles` / `eternal-burn-am-6-bottles` created by the fulfillment app).
2. Check Dan's Rocktomic 2.0 membership dashboard (already enrolled Dec 5; see `Handoffs/all-american-greens-rocktomic-sample-20261202/production/STATUS.md`) to see if the Rocktomic Shopify integration is already connected or needs connecting to `1yar3v-ie.myshopify.com`:
   - Connect/sync **ROC937 (All American Greens)** and **ROC930 (ACV Detox Gummies)** through Rocktomic if Rocktomic pushes products directly to Shopify (the same way Supliful pushed the first 6 products), OR create the products cleanly via Shopify Admin / GraphQL Admin API and map them in Rocktomic so paid orders route to Rocktomic fulfillment.
   - **Stop and ask Dan ONLY if** Rocktomic requires a password/2FA, a new paid plan/billing entry, or a supplier label-approval gate that blocks SKU linking in Shopify. If Rocktomic blocks fulfillment linking until label approval completes, still create the Shopify products cleanly (matching `main-product.liquid`'s structure) so the store pages can be built and verified, and report the exact Rocktomic link step remaining.
3. Verify the exact Shopify handles created:
   - `all-american-greens` (1 tub `$97.00`, 3 tubs `$267.00`, 6 tubs `$483.00`)
   - `acv-detox-gummies` (1 bottle `$49.00`, 3 bottles `$135.00`, 6 bottles `$244.00`)
   - If separate pack products are used (matching Supliful's pattern), use exact handles `all-american-greens-3-tubs`, `all-american-greens-6-tubs`, `acv-detox-gummies-3-bottles`, `acv-detox-gummies-6-bottles` because `snippets/price-line.liquid` and `sections/main-product.liquid` look up `<handle>-3-<unit>s` and `<handle>-6-<unit>s` automatically.
4. Record the resulting Shopify ProductVariant numeric IDs into Railway (`abs-by-ai` service, using `--skip-deploys` until all are set, or letting one deploy run):
   - `AAG_SHOPIFY_VARIANT_ID` = All American Greens 1-tub variant ID
   - `AAG_UPSELL_ACV_VARIANT_ID` = ACV Detox Gummies 1-bottle variant ID
   - `AAG_PACK_VARIANTS` = extend the existing JSON (which currently has `"2:1"`, `"2:3"`, `"2:6"` for Eternal Burn) with `"1:3"`, `"1:6"`, `"1:9"` (for 9 tubs: `[<6-pack variant>, <3-pack variant>]` if pack variants exist, otherwise `aag-offers.js` spreads single-unit `AAG_SHOPIFY_VARIANT_ID` across 9 units automatically) and `"3:1"`, `"3:3"`, `"3:6"` if ACV pack variants exist.
   - Do **NOT** change `AAG_STRIPE_SECRET_KEY`, `AAG_STRIPE_PUBLISHABLE_KEY`, or `AAG_UPSELLS_OPEN`. Keep test mode active.

### Step 2: Update Eternal Burn AM & PM Store Pricing to `$67 / $184 / $334`
1. In Shopify Admin (via GraphQL Admin API using `GAT_SHOPIFY_*` credentials from `~/.absbyai-secrets.env`, never printing secrets), update variant prices on:
   - `eternal-burn-am` (`68049478943042`) -> **`$67.00`**
   - `eternal-burn-am-3-bottles` (`68049484251458`) -> **`$184.00`**
   - `eternal-burn-am-6-bottles` (`68049484579138`) -> **`$334.00`**
   - `eternal-burn-pm` (`68049478582594`) -> **`$67.00`**
   - `eternal-burn-pm-3-bottles` (`68049483235650`) -> **`$184.00`**
   - `eternal-burn-pm-6-bottles` (`68049483596098`) -> **`$334.00`**
   - (Also check if `eternal-burn-am` or `eternal-burn-pm` themselves have 3- or 6-bottle variants and update those too if present.)
2. Verify `gat-offers.js` and `aag-offers.js` are unaffected (both price post-purchase upsells from their own fixed server-side cent tables `$97 / $147 / $247`, independent of Shopify catalog price).

### Step 3: Build Product Imagery & `shop.sixpackabs.com` Theme Updates
1. Inspect existing `pm-electro-creatine-*` and `pm-great-again-t-*` images in `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme/assets/` to match exact dimensions, framing, and style.
2. Create clean, transparent/studio product assets for both new products from the **locked approved packshots** (never invent or alter label art):
   - Source packshots:
     - All American Greens: `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Contest/approved/all-american-greens-funnel-final-20261209/prototype/assets/web-front.png` (and `web-three-quarter.png`)
     - ACV Detox Gummies: `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Contest/approved/all-american-greens-funnel-final-20261209/prototype/assets/acv-detox-gummies.png`
     - Supplier label previews (for label view if needed): `Handoffs/all-american-greens-rocktomic-sample-20261202/production/Design02-V2-20261207/ROC937.jpg` (safest is front packshot + 3/4 packshot + clean Supplement Facts rendered by `snippets/pd.liquid`).
   - Upload product images to the Shopify products with the exact alt texts from `LISTING-COPY.md`, and save matching `pm-all-american-greens-*` / `pm-acv-detox-gummies-*` assets if used by `main-product.liquid` (`hero_key = 'pm-' + handle + '-2'`, `how_key = 'pm-' + handle + '-3'`).
3. Update `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme`:
   - **`tools/products.json`:** Add the exact `all-american-greens` and `acv-detox-gummies` JSON entries from `LISTING-COPY.md` (verbatim; do not alter wording), and update `eternal-burn-am` and `eternal-burn-pm` `"price"` fields from `"$47"` to `"$67"`.
   - **`tools/gen.py`:** Add `'all-american-greens'` and `'acv-detox-gummies'` to `HOW_IMG` (and `MEDIA` if needed), and re-run `python3 tools/gen.py` to regenerate `snippets/pd.liquid`. Verify `git diff snippets/pd.liquid` only adds the two new products and preserves existing product compliance copy.
   - **`config/settings_data.json`:** Update `"lineup"` to:
     `"all-american-greens,acv-detox-gummies,electro-creatine,great-again-t,eternal-burn-am,eternal-burn-pm,carb-curber,z-shred-support"`
   - **`sections/home-six.liquid`:** Add `or h == 'all-american-greens'` alongside `if h == 'electro-creatine'` so the wide tub gets `cls = 'wide'` like Electro Creatine.
   - **`sections/home-opening.liquid`:** Update only the factual formula count `"six"` -> `"eight"` (e.g., `"Explore our eight supplement formulas."` and `"See all eight formulas"`). Do not rewrite other copy.
   - **`assets/theme.css`:** Check `.six__grid` at desktop (`>=1100px` / `>=1200px`): switch from `repeat(3, 1fr)` (which leaves 8 items as 3+3+2 with a gap) to `repeat(4, 1fr)` on wide desktop (or `repeat(2, 1fr)` tablet / `repeat(4, 1fr)` desktop) so all 8 cards form two clean balanced rows of 4, with **All American Greens, ACV Detox Gummies, Electro Creatine** as the first three from left to right.
4. Deploy **ONLY** your touched files to live theme `#196663869762` from the M2 (where Shopify CLI is signed in; never push unrelated uncommitted `gat-*` files):
   - `rsync` only your edited files to `m2:~/Projects/Claude/Projects/SixPackAbs Shop Theme/` and run `shopify theme push --store 1yar3v-ie.myshopify.com --theme 196663869762 --allow-live --nodelete --no-color --only ...`.

### Step 4: Update `sixpackabs.com` WordPress Homepage Supplements Row
1. Inspect `git diff` in `/Users/danrrose/Projects/Claude/Projects/Abs By AI/sixpackabs/theme/sixpackabs-child/` first so you do not overwrite another session's work or accidentally pack stray `site 2.css` / `head 2.php` files.
2. Generate matching homepage thumbnail cards from the locked packshots matching the exact dimensions (`420x345` and `840x690`) and warm neutral card styling of `sixpackabs/theme/sixpackabs-child/assets/img/shop/electro-creatine-{420,840}.jpg`:
   - `sixpackabs/theme/sixpackabs-child/assets/img/shop/all-american-greens-420.jpg` & `-840.jpg`
   - `sixpackabs/theme/sixpackabs-child/assets/img/shop/acv-detox-gummies-420.jpg` & `-840.jpg`
3. Update `spa_shop_products()` in `sixpackabs/theme/sixpackabs-child/inc/render.php` to the exact 8-item order and prices:
   ```php
   function spa_shop_products() {
   	return array(
   		array( 'handle' => 'all-american-greens', 'goal' => 'Greens powder', 'name' => 'All American Greens', 'price' => '$97' ),
   		array( 'handle' => 'acv-detox-gummies', 'goal' => 'Dietary supplement', 'name' => 'ACV Detox Gummies', 'price' => '$49' ),
   		array( 'handle' => 'electro-creatine', 'goal' => 'Creatine supplement', 'name' => 'Electro Creatine', 'price' => '$47' ),
   		array( 'handle' => 'great-again-t', 'goal' => 'Dietary supplement', 'name' => 'Great Again T', 'price' => '$47' ),
   		array( 'handle' => 'eternal-burn-am', 'goal' => 'Daytime supplement', 'name' => 'Eternal Burn AM', 'price' => '$67' ),
   		array( 'handle' => 'eternal-burn-pm', 'goal' => 'Evening supplement', 'name' => 'Eternal Burn PM', 'price' => '$67' ),
   		array( 'handle' => 'carb-curber', 'goal' => 'Dietary supplement', 'name' => 'Carb Curber', 'price' => '$47' ),
   		array( 'handle' => 'z-shred-support', 'goal' => 'Dietary supplement', 'name' => 'Z Shred Support', 'price' => '$47' ),
   	);
   }
   ```
4. Update `.spa-supp__rail` desktop CSS in `sixpackabs/theme/sixpackabs-child/assets/css/site.css` (around line 673): change `grid-template-columns: repeat(6, 1fr);` to `grid-template-columns: repeat(4, 1fr);` (2 clean rows of 4 cards on desktop so all 8 cards stay legible and left-to-right order starts with All American Greens, ACV Detox Gummies, Electro Creatine). Update `sizes` in `inc/blocks.php` if helpful (`calc((100vw - 164px) / 4)` at `>=1024px`). Keep the phone swipe rail unchanged.
5. Deploy the updated child theme to `https://sixpackabs.com/` following `Docs/SIXPACKABS_SITE.md` (zip excluding `.DS_Store` and any `* 2.*` stray files -> wp-admin Upload Theme -> submit form via `fetch` -> overwrite -> **Settings -> Caching -> Clear all** -> run `sixpackabs/url-check.sh https://sixpackabs.com`).

### Step 5: Visual, Compliance & Regression Verification (Phone + Desktop)
1. Use Playwright (`channel="chrome"`) at **390 px** and **1440 px** to verify and screenshot:
   - `https://sixpackabs.com/` (Supplements row: first 3 cards left-to-right are All American Greens `$97`, ACV Detox Gummies `$49`, Electro Creatine `$47`; Eternal Burn AM & PM show `$67`; zero broken images, zero horizontal overflow).
   - `https://shop.sixpackabs.com/` (homepage grid order matches; zero broken images, zero overflow).
   - `https://shop.sixpackabs.com/products/all-american-greens` (full Supplement Facts 31 ingredients, `$97` / `$267` / `$483`, tame copy verbatim, zero banned claim words, zero stray "detox" text).
   - `https://shop.sixpackabs.com/products/acv-detox-gummies` (full Supplement Facts, `$49` / `$135` / `$244`, tame copy verbatim, zero banned claim words, zero "detox" outside the product name).
   - `https://shop.sixpackabs.com/products/eternal-burn-am` and `/products/eternal-burn-pm` (show `$67` / `$184` / `$334`).
   - Regression check: `https://shop.sixpackabs.com/greens` and `https://shop.sixpackabs.com/pages/great-again-t` still return HTTP 200 with zero regressions.
2. Commit and push cleanly using explicit file paths (`scripts/git/safe-push.sh` in `Abs By AI`; explicit `git add <your files>` in `SixPackAbs Shop Theme`).

---

## Approved Verbatim Copy (Written by Gemini 4 Neon, Install Word for Word)

Full reference file (also includes image alt-text tables and supplier flags): `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/aag-shopify-listings-20261210/LISTING-COPY.md`.

### 1. All American Greens (`all-american-greens`)

**Shopify Body (HTML):**
```html
<p>6,000 mg organic wheat grass powder and 1,000 mg organic spirulina with 29 additional ingredients in a watermelon drink you mix in cold water.</p>
```

- **SEO Title:** `All American Greens | SixPackAbs.com`
- **SEO Description:** `6,000 mg organic wheat grass powder and 1,000 mg organic spirulina with 29 additional ingredients in a watermelon drink you mix in cold water.`
- **Supply Variants:** `1 tub` (`$97.00`, `SPA-07-1`) | `3 tubs` (`$267.00`, `SPA-07-3`) | `6 tubs` (`$483.00`, `SPA-07-6`)
- **`tools/products.json` entry:** Copy Section `1.1` verbatim from `Handoffs/aag-shopify-listings-20261210/LISTING-COPY.md` (31 ingredients verified against `ROC937-label.png` and `letter-data.js`).

### 2. ACV Detox Gummies (`acv-detox-gummies`)

**Shopify Body (HTML):**
```html
<p>1,000 mg apple cider vinegar with folate, vitamin B12, pomegranate and beet juice powders in two apple-flavored gummies once a day.</p>
```

- **SEO Title:** `ACV Detox Gummies | SixPackAbs.com`
- **SEO Description:** `1,000 mg apple cider vinegar with folate, vitamin B12, pomegranate and beet juice powders in two apple-flavored gummies once a day.`
- **Supply Variants:** `1 bottle` (`$49.00`, `SPA-08-1`) | `3 bottles` (`$135.00`, `SPA-08-3`) | `6 bottles` (`$244.00`, `SPA-08-6`)
- **`tools/products.json` entry:** Copy Section `2.1` verbatim from `Handoffs/aag-shopify-listings-20261210/LISTING-COPY.md` (transcribed verbatim from `ROC930-label.png`).

### OPEN Flags to Confirm with Dan (from Neon's label transcription)
1. **AAG flavor:** Approved front label says `Watermelon`; Rocktomic template `ROC937-label.png` says `Strawberry Watermelon`. Copy uses `Watermelon`.
2. **AAG label text:** Front tub artwork (`web-front.png`) prints `DETOX GREENS POWDER` on the tub graphic itself (text copy never uses "detox").
3. **AAG supplier panel typos (transcribed verbatim):** `Athrospira platensis` (missing `r`) and Spinach Powder `Brassica oleracea acephala` (kale botanical name).
4. **ACV Folate %DV:** `ROC930-label.png` prints `400mcg DFE | 70%` (normally 100% DV); transcribed verbatim as `70%` until final print proof confirms.
5. **ACV label spellings:** `Serving Size: 2 Pieces`, `Included Added Sugars`, `as sodium Citrate`, `Natural Apple Flavour`, `B-Carotene`.

---

## Things to Avoid / Lessons Learned

- **NEVER write or rewrite marketing copy in Codex.** Use the exact Neon copy in `LISTING-COPY.md` verbatim.
- **Never push to unpublished theme `#195457614146`:** Live store theme is `#196663869762`.
- **Never touch or push unrelated `gat-*` uncommitted edits** in `SixPackAbs Shop Theme` or stray `* 2.*` files in `sixpackabs/theme/sixpackabs-child/`.
- **Always clear WordPress.com cache** (`Settings -> Caching -> Clear all`) after uploading the `sixpackabs-child` theme ZIP, or logged-out visitors will see the old 6-card row.
- **Never leak model names** (`neon`, `opus`, `codex`, `claude`, `gemini`) into HTML, comments, filenames, or product metadata.
- **Never commit secrets or private media** to the public `Abs By AI` repo.
- **Playwright on Mac:** launch with `channel="chrome"`.

---

## Relevant Files & Locations

- **Neon verbatim listing copy:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/aag-shopify-listings-20261210/LISTING-COPY.md`
- **Locked packshots:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Contest/approved/all-american-greens-funnel-final-20261209/prototype/assets/` (`web-front.png`, `web-three-quarter.png`, `acv-detox-gummies.png`)
- **Shopify store:** `https://shop.sixpackabs.com` / Admin `https://admin.shopify.com/store/1yar3v-ie/products` (live theme `#196663869762`)
- **Shopify theme repo:** `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme` (`tools/products.json`, `tools/gen.py`, `snippets/pd.liquid`, `config/settings_data.json`, `sections/home-six.liquid`, `sections/home-opening.liquid`, `assets/theme.css`)
- **WordPress theme:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/sixpackabs/theme/sixpackabs-child/` (`inc/render.php`, `inc/blocks.php`, `assets/css/site.css`, `assets/img/shop/`) and deploy guide `Docs/SIXPACKABS_SITE.md`
- **Rocktomic account / sample status:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/all-american-greens-rocktomic-sample-20261202/production/STATUS.md`
- **Backend variant env vars (Railway `abs-by-ai`):** `AAG_SHOPIFY_VARIANT_ID`, `AAG_UPSELL_ACV_VARIANT_ID`, `AAG_UPSELL_EB_AM_VARIANT_ID`, `AAG_UPSELL_EB_PM_VARIANT_ID`, `AAG_PACK_VARIANTS` (keep `AAG_STRIPE_*` in test mode)

---

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **Assigned by Dan (explicit)** | **Codex (current flagship model), high effort** |
| **If Claude usage is low right now** | Codex (current flagship model), high effort (Dan requested Codex; all listing copy is already written by Gemini 4 Neon and locked in `LISTING-COPY.md`) |
| **If Claude usage is high / approaching a limit** | **Codex (current flagship model), high effort** |

*Note: Per Dan's 2026-12-06 rule, Codex does technical/Shopify/theme/WordPress execution only and must install the pre-written Neon copy verbatim without rewriting it.*

---

## Starter Prompt for the Next Task

> Read and execute `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261210-aag-shopify-products-and-listings.md`.
>
> First inspect Shopify Admin (`1yar3v-ie.myshopify.com`), Rocktomic fulfillment status, and uncommitted diffs in `SixPackAbs Shop Theme` and `sixpackabs/theme/sixpackabs-child/`. Then:
> 1. Add All American Greens (`all-american-greens`, ROC937, `$97 / $267 / $483`) and ACV Detox Gummies (`acv-detox-gummies`, ROC930, `$49 / $135 / $244`) to Shopify with Rocktomic fulfillment wired, and save their live variant IDs into Railway (`AAG_SHOPIFY_VARIANT_ID`, `AAG_UPSELL_ACV_VARIANT_ID`, `AAG_PACK_VARIANTS`) while keeping Stripe in test mode.
> 2. Update Eternal Burn AM and Eternal Burn PM store pricing to `$67 / $184 / $334` across Shopify, the shop theme, and `sixpackabs.com`.
> 3. Publish the two new store product pages on `shop.sixpackabs.com` using the pre-written Neon copy in `Handoffs/aag-shopify-listings-20261210/LISTING-COPY.md` verbatim (do NOT write or rewrite any marketing copy).
> 4. Reorder the supplements on BOTH `sixpackabs.com` (homepage Supplements row) and `shop.sixpackabs.com` (homepage grid) to start left-to-right with: 1. All American Greens, 2. ACV Detox Gummies, 3. Electro Creatine (then the rest in existing order), with clean 8-card desktop layout.
> 5. Verify phone (390 px) and desktop (1440 px) with Playwright (`channel="chrome"`), clear WordPress cache, and report any Rocktomic approval blockers or label flags.
