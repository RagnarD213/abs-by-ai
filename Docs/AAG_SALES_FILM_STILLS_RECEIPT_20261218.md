# All American Greens Sales Page: 14 Film Stills & Store Capture Receipt (2026-12-18)

- **Live prelaunch sales page:** https://shop.sixpackabs.com/pages/greens (revealed view: https://shop.sixpackabs.com/pages/greens?revealed=1)
- **Shopify theme:** `SixPackAbs GAT VSL Staging` (`#196663869762`) on `1yar3v-ie.myshopify.com`
- **Status:** All 14 pending `CFG['filmStills']` slots filled, pushed narrowly (`--nodelete`), and live-verified on mobile (390 × 844) and desktop (1440 × 900). **PRELAUNCH HOLD PRESERVED:** `LAUNCHED = False`, `noindex,nofollow`, Stripe test mode, `showBuyerReviews = False`, `M-fQKJHsmgc` VSL player (`aag-sales-poster.jpg` 1080×1920, `revealAt: 1024.5`), upsells, `aag-pay.js` (`receiptAddOn`), and all `gat-*` files untouched. Zero spend ($0).

## All 14 Filled Slots (`scripts/greens-funnel/live/` → Shopify `assets/`)

All images are clean, uncaptioned progressive JPEGs (`loading="lazy" decoding="async"`, 1.70 MB combined across all 14 assets) sourced from approved WV-08 Round 12 clean originals on SSK SSD (`/Volumes/SSK SSD/_edit_work/WV-08/`) and a verified live capture of `https://shop.sixpackabs.com/products/all-american-greens`.

| Slot | Theme Asset | Dimensions | Size | SHA-256 | Clean Source |
|---|---|---:|---:|---|---|
| `L2` | `aag-still-l2-five-foods.jpg` | 1200 × 675 | 56.3 KB | `4cddd76c...` | Approved R12 uncovered 5-foods quartz counter plate (`r5/assets/serving5.png`) composited cleanly over soft-focus white kitchen background (`r2/kitchens/plates/white_2x.png`) |
| `L9` | `aag-still-l9-corvettes.jpg` | 1200 × 560 | 171.2 KB | `87ca6566...` | Horizontal split screen composed from clean R5/R12 Corvette pair (`r5/frames/cars/A/start.png`): gleaming maintained 1967 Corvette left vs. neglected rusting 1967 Corvette right |
| `L10` | `aag-still-l10-spirulina.jpg` | 1080 × 720 | 100.2 KB | `85f3f68a...` | Approved R12 sunlit macro spirulina powder (`r4/assets/photos/spirulina.jpg`, same source as `r10/assets/panels/B_V062/assets/ph_spirulina.jpg`) |
| `L11` | `aag-still-l11-wheatgrass.jpg` | 1080 × 810 | 188.8 KB | `608d5033...` | Approved R12 bright green wheatgrass tray & cut bundle (`r4/assets/photos/wheatgrass.jpg`, same source as `r10/assets/panels/B_V067/assets/ph_wheatgrass.jpg`) |
| `L12` | `aag-still-l12-broccoli-sprouts.jpg` | 1080 × 720 | 145.1 KB | `82ecf816...` | Approved R12 glass jar of fresh broccoli sprouts (`r4/assets/photos/broccoli.jpg`, same source as `r10/assets/panels/V117_A/assets/broccoli.jpg`); caption updated to match actual R12 visual |
| `L13` | `aag-still-l13-chlorella.jpg` | 1080 × 720 | 163.9 KB | `bf79c28d...` | Approved R12 sunlit ceramic bowl of deep green chlorella powder (`r4/assets/photos/chlorella.jpg`) |
| `L14` | `aag-still-l14-artichoke.jpg` | 1080 × 810 | 205.7 KB | `30ffa5a2...` | Approved R12 whole and halved globe artichoke with outer leaves (`r4/assets/photos/artichoke.jpg`, same source as `r10/assets/panels/B_V079/assets/ph_artichoke.jpg`) |
| `L15` | `aag-still-l15-counter-foods.jpg` | 840 × 1447 | 138.9 KB | `c30af746...` | Distinct clean angle from `L2`: Daniel Rose smiling behind all 5 uncovered foods on kitchen counter C (`r3/comp/S071.mov @ 2.0s` + `r5/assets/serving5.png`); centered `max-width: 440px` on desktop |
| `L16_glass` | `aag-still-l16-glass.jpg` | 600 × 800 | 55.9 KB | `87c94bc1...` | Exact 3:4 portrait crop of tall mixed green drink glass on white marble from clean reveal hero (`r4/assets/photos/hero.jpg`), zero tub edge |
| `L17_1` | `aag-still-l17-1-scoop.jpg` | 800 × 600 | 80.9 KB | `d79ef994...` | Exact 4:3 crop from clean mixing start (`r3/mixing/codex/start.png`): hand lifting full scoop of green powder over approved Watermelon tub + clear water glass |
| `L17_2` | `aag-still-l17-2-mix.jpg` | 800 × 600 | 93.1 KB | `10c75b95...` | Exact 4:3 crop from clean mixing mid (`r7/frames/mix6B/middle.png`): hand stirring swirling green powder dissolving in water beside approved Watermelon tub |
| `L17_3` | `aag-still-l17-3-glass.jpg` | 800 × 600 | 77.5 KB | `440cce99...` | Exact 4:3 crop from clean mixing end (`r3/mixing/codex/end.png`): hand holding up finished green drink glass beside approved Watermelon tub |
| `L18` | `aag-still-l18-watermelon.jpg` | 1080 × 810 | 135.0 KB | `f23f8acb...` | Approved R12 Watermelon hero shot (`r5/assets/photos/melonprice.jpg`, same source as `r10/assets/panels/V125_B/assets/watermelon.jpg`): approved Watermelon tub, green drink glass, fresh watermelon wedges, and wheatgrass |
| `L23_store` | `aag-still-l23-store-97.jpg` | 1200 × 821 | 123.3 KB | `1fbe4763...` | Verified live storefront capture of `https://shop.sixpackabs.com/products/all-american-greens` (HTTP 200, 820 px @2x) showing `SIXPACKABS.COM` header, approved tub photo, `ALL AMERICAN GREENS`, and selected `1 tub · $97` listing price (cropped cleanly above the prelaunch `Sold out` button without changing product availability or inventory) |

## Narrow Theme Push & Rollback

- **Generator build verified first:** `python3 scripts/greens-funnel/build_live.py --theme-dir /tmp/aag_stills_test` passed all 14 pages, 16 Liquid files, SHA-256 locked prototype check (prototype untouched), Upsell 3 mystery guard, and 0 em dashes.
- **Pre-change live pull & exact diff:** Pulled live `templates/page.aag-sales.liquid` (`967102050c28f1e1a81bf51d292b5474f288064a4b7fa02aae4034c33dbfbf6a`) and `assets/aag-sales.css` (`b1df74b47beab94ea9da1e93503f25cd58f3a401192e2699b4ff42637acb04c9`) from `#196663869762`; both matched local repo byte-for-byte before editing.
- **Targeted CSS fix (4 lines in `assets/aag-sales.css`):** Fixed `.mini-still-slot.has-img` (`aspect-ratio: auto`, solid theme border, cream caption bar) so `1. Scoop`, `2. Mix`, and `3. Glass held up` do not clip captions or retain gray dashed placeholder borders; refined `.reveal-glass-slot.has-img` gold border; constrained `.film-still-fig[data-film-slot="L15"]` to `max-width: 440px` centered so desktop stays inside one viewport while mobile spans full column width.
- **Narrow 16-file push (`--allow-live --nodelete`):** Pushed only `templates/page.aag-sales.liquid` (`0ed82bb9...`), `assets/aag-sales.css` (`d87959da...`), and the 14 `assets/aag-still-*.jpg` files from an isolated staging directory via M2 Shopify CLI.
- **Theme repo commit:** `57b8e40` on `sixpackabs-shop-theme` `main` (pushed via clean detached worktree; local dirty `gat-*` files untouched).
- **Untouched:** `aag-pay.js` (`receiptAddOn` + `launched: false` verified live), `aag.js` (`M-fQKJHsmgc`, `aag-sales-poster.jpg`, `revealAt: 1024.5`, `launched: false` verified live), `aag-upgrades.js`, `layout/aag.liquid`, all upsell templates, and all `gat-*` files.

## Live Prelaunch Visual QA (Mobile First, Then Desktop)

Verified silently in headless Chrome (`--mute-audio`) against live `https://shop.sixpackabs.com/pages/greens` (fresh pre-reveal visit) and `https://shop.sixpackabs.com/pages/greens?revealed=1&noautoplay=1`:

- **Mobile 390 × 844:** 14/14 `[data-film-slot]` images loaded HTTP 200 (`naturalWidth > 0`), 0 broken images on page, 0 horizontal overflow (`scrollWidth = 390`), 0 `"Film Still Pending"` or `"Store Listing Capture Pending"` strings in HTML or visible text, 0 page errors, `noindex,nofollow` present, `#L20b` hidden, `L16_glass` cleanly paired beside tub & guarantee seal, `L17_1..3` equal height with readable captions, `L23_store` legible inside phone chrome.
- **Desktop 1440 × 900:** 14/14 `[data-film-slot]` images loaded HTTP 200 (`naturalWidth > 0`), 0 broken images, 0 horizontal overflow (`scrollWidth = 1440`), 0 pending strings, 0 page errors, `L15` neatly centered at 440 px, `L23_store` crisp inside 620 px browser frame.
- **Fresh pre-reveal visit (390 × 844 & 1440 × 900):** `#A5` and `#pinned-offer-bar` hidden, `aag-sales-poster.jpg` (1080 × 1920) intact, YouTube `M-fQKJHsmgc` iframe fills 100% of `.player-stage` (`344 × 613` inside `346 × 615`), `noindex,nofollow` and `launched: false` preserved.
