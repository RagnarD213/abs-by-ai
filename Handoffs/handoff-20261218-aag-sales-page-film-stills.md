# All American Greens sales page: fill all 14 pending film stills and graphics from the final R12 film

December 18, 2026. **Start in Codex on the M6 with GPT-6.3 Astra, High effort (Standard speed).** Project root: `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. Theme repo: `/Users/danrrose/Projects/Claude/Projects/SixPackAbs Shop Theme`. No work has been started by this handoff.

## Goal

Replace all **14 pending placeholder slots** (`CFG['filmStills']`: 13 `Film Still Pending` slots and 1 `Store Listing Capture Pending` slot) on the All American Greens sales page (`https://shop.sixpackabs.com/pages/greens`) using real, clean, uncaptioned stills and graphics from the approved WV-08 Round 12 film and its locked source assets. Install them narrowly on the existing prelaunch Shopify theme (`#196663869762`) and verify phone (390 px) and desktop (1440 px) visually.

**Preserve prelaunch state:** keep `LAUNCHED = False`, `noindex,nofollow`, Stripe test mode, `showBuyerReviews = False`, all upsells, `aag-pay.js` (`receiptAddOn`), and the installed WV-08 sales video (`M-fQKJHsmgc`, `aag-sales-poster.jpg`, `revealAt: 1024.5`). No launch, ad activation, checkout orders, or paid credits ($0 spend).

## Approved film & clean source assets (use clean originals first)

1. **Approved R12 master MP4 (M6):** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Codex Ad Videos/All American Greens VSL/All American Greens VSL - R12 - FINAL.mp4` (`1080 × 1920`, SHA-256 `f6267e0dab0f8e5c57b4c55850fd97f66889811f1fe03691bc4ee06783ad1638`). Has burned-in English captions, so only pull frames directly from the MP4 at caption-free moments or where captions sit outside the crop.
2. **Approved R12 source asset EDL (SSK SSD; prefer these clean, uncaptioned, full-res originals):**
   - `/Volumes/SSK SSD/_edit_work/WV-08/r12/clean/ASSET_EDL.json` (213 `uses` entries with `key`, `type`, `at`, `id`, `path`, `inspection`, `in`, `out`)
   - `/Volumes/SSK SSD/_edit_work/WV-08/r12/clean/ASSET_PLAN.json` (`needs` entries with descriptions and timestamps)
   - `/Volumes/SSK SSD/_edit_work/WV-08/r12/clean/plan/timeline.json` and `clean/recipe/` / `clean/work/` (for rendered clean graphics/cards from the approved film, including kitchen counter C and the 49 approved graphics)
3. **Previous setup receipt (live state baseline):** `Docs/WV08_AAG_VSL_WEBSITE_SETUP_20261218.md`.

## All 14 pending slots to fill (`CFG['filmStills']` in `scripts/greens-funnel/build_live.py`)

| Slot key | Page section / placeholder copy | Source guidance & framing |
|---|---|---|
| `L2` | The five detox foods laid out on the kitchen counter (Spirulina, wheatgrass, broccoli sprouts, chlorella, and artichoke leaf in bowls and trays) | Use the approved opening/counter-C five-foods layout from WV-08 R12 (uncaptioned, wide/landscape-friendly crop for `.film-still-fig`). |
| `L9` | Two 1967 Corvettes, split screen (Gleaming maintained 1967 Corvette on the left vs. neglected rusting 1967 Corvette under a tarp on the right) | Pull the approved 1967 Corvettes split-screen visual from R12 (`ASSET_EDL.json` / clean graphic). Ensure both cars read clearly side-by-side on 390 px phone and desktop. |
| `L10` | Detox Food #1: Close-up of deep blue-green spirulina powder | Clean uncaptioned frame from the approved R12 spirulina shot/asset. |
| `L11` | Detox Food #2: Tray of bright green wheatgrass and wheatgrass leaf powder | Clean uncaptioned frame from the approved R12 wheatgrass shot/asset. |
| `L12` | Detox Food #3: Daniel Rose holding up a jar of broccoli sprouts | Clean uncaptioned frame from the approved R12 broccoli sprouts shot (match Dan's actual R12 visual, e.g. sprouts jar / Dan with sprouts). |
| `L13` | Detox Food #4: Bowl of deep green chlorella powder | Clean uncaptioned frame from the approved R12 chlorella shot/asset. |
| `L14` | Detox Food #5: Whole globe artichoke with the outer leaves highlighted | Clean uncaptioned frame from the approved R12 artichoke shot/asset. |
| `L15` | The five detox foods sitting on the kitchen counter (Same counter setup as opening) | Match `L2` or use a distinct clean angle of the five foods on kitchen counter C from R12 so it does not feel lazily duplicated. |
| `L16_glass` | Reveal section: A glass of the mixed All American Greens drink beside the tub | Fits `.reveal-glass-slot.has-img` next to the tub & guarantee seal. Use the clean R12 mixed green drink glass visual (check aspect ratio in `aag-sales.css` so it sits cleanly beside the tub on 390 px phone and 1440 px desktop). |
| `L17_1` | Three-step mixing sequence: `1. Scoop` | Clean frame from the approved R12 scoop-into-glass sequence (`.mini-still-slot.has-img`). |
| `L17_2` | Three-step mixing sequence: `2. Mix` | Clean frame from the approved R12 stirring/mixing sequence. |
| `L17_3` | Three-step mixing sequence: `3. Glass held up` | Clean frame from the approved R12 finished green glass held up / ready to drink. |
| `L18` | Mixed watermelon drink in a glass beside the All American Greens tub (With a slice of fresh watermelon) | Use the clean approved R12 hero shot of the All American Greens Watermelon tub + green glass + fresh watermelon slices (e.g. around `1066.93s` / `1177.37s` or its clean uncaptioned source asset in `ASSET_EDL.json`). |
| `L23_store` | Store Listing Capture Pending: Reserved for verified SixPackAbs.com shop capture of All American Greens at $97 (Product name, approved tub photo, and regular $97 listing price) | Check if a real `shop.sixpackabs.com` product page for All American Greens at $97 exists now, OR check the approved R12 $97 store/price visual (`1181s` / clean graphic). If the live Shopify product page is still missing/unpublished, capture or use the cleanest verified $97 product listing graphic from the approved film/storefront and document clearly in the receipt (do NOT publish a live product or change inventory). |

## Execution rules & steps

1. **Read before editing:** Read `Docs/DESIGN_QUALITY_LESSONS.md`, `Docs/rules/design.md`, and `Docs/WV08_AAG_VSL_WEBSITE_SETUP_20261218.md`. Check `scripts/greens-funnel/build_live.py` (`film_slot`, `L16_glass`, `L17_1..3`, `L23_store`, `find_source_asset`, `copy_optimized_asset`) and `assets/aag-sales.css` for exact slot dimensions and aspect ratios.
2. **Never modify `Contest/approved/all-american-greens-funnel-final-20261209/prototype/`:** It is SHA-256 locked. Place new optimized still assets in `scripts/greens-funnel/live/` (which `find_source_asset` already resolves cleanly) and wire their filenames into `CFG['filmStills']` in `scripts/greens-funnel/build_live.py`.
3. **Clean framing & zero burned-in captions:** Every still must be sharp, natural color, zero burned-in video captions, zero accidental text cutoffs, and cropped to fit its CSS container without awkward head/product clipping on **390 px phone first**, then **1440 px desktop**. Preserve the approved All American Greens Watermelon label (never an older or AI-garbled label). Optimize JPEG/WebP file sizes so mobile page load stays fast.
4. **Preserve live theme & `aag-pay.js`:**
   - Do **not** run `scripts/greens-funnel/deploy_live.sh` wholesale (it deletes/syncs broadly and local `build_live.py` lags live `aag-pay.js` / `ads.label`).
   - First build and verify `python3 scripts/greens-funnel/build_live.py --theme-dir /tmp/aag_stills_test` (all 14 pages + 16 Liquid files + SHA-256 prototype lock must pass).
   - Pull the live `templates/page.aag-sales.liquid` from Shopify theme `#196663869762` before pushing, diff narrowly against the generated `page.aag-sales.liquid` (confirming ONLY the 14 film-still slots change, keeping `aag-sales-poster.jpg` 1080×1920 and all other markup identical), and push **only** `templates/page.aag-sales.liquid` + the new `assets/aag-*.jpg` still files via M2 `shopify theme push --store 1yar3v-ie.myshopify.com --theme 196663869762 --allow-live --nodelete --only ...`.
   - Keep a pre-change backup of `templates/page.aag-sales.liquid` for instant rollback.
5. **Visual QA (phone first, then desktop):**
   - Inspect every single filled slot on the live prelaunch page (`https://shop.sixpackabs.com/pages/greens?revealed=1` and fresh pre-reveal visit) in Playwright at **390 × 844** (mobile) and **1440 × 900** (desktop): 0 broken images (`naturalWidth > 0`), 0 horizontal overflow, 0 remaining `"Film Still Pending"` or `"Store Listing Capture Pending"` strings, clean crops, readable text, and preserved `noindex,nofollow` + `launched: false` + working `M-fQKJHsmgc` VSL player.
   - Verify no `gat-*` files were touched. Commit and push the narrow theme changes to `sixpackabs-shop-theme` `main` (via clean detached worktree if `gat-*` edits are dirty locally) and commit/push `scripts/greens-funnel/` + a short receipt (`Docs/AAG_SALES_FILM_STILLS_RECEIPT_20261218.md`) in `Abs By AI` via `scripts/git/safe-push.sh`. Retire this OPEN entry from `Handoffs/README.md`.
