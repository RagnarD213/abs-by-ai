# All American Greens live funnel: build receipt (2026-12-09)

Handoff: `Handoffs/handoff-20261209-aag-funnel-live-build.md`. Locked source: `Contest/approved/all-american-greens-funnel-final-20261209/prototype/` (SHA-256 checksums re-verified unchanged after the build). Spend: $0 (Stripe test mode, no AI generation).

**State: BUILT, IN STRIPE TEST MODE, NOINDEX, NOT LAUNCHED.** Great Again T is unchanged and still in live mode.

## What is live (test mode)

- Entry: https://shop.sixpackabs.com/greens 301s to `/pages/greens` and keeps `utm_*` and `gclid` (stored in `localStorage['aag_attr']`).
- 14 Shopify pages: `/pages/greens`, `greens-quiz`, `greens-order`, `greens-offer-1` to `-4`, `greens-thank-you`, `greens-account`, `greens-questions`, `greens-contact`, `greens-shipping-and-returns`, `greens-privacy-policy`, `greens-terms`. Theme files are `layout/aag.liquid`, `templates/page.aag-*.liquid`, `assets/aag-*` on live theme `#196663869762` (theme repo commit `0a495be`, aag files only).
- Generator: `scripts/greens-funnel/build_live.py` (central `CFG`: `LAUNCHED=False`, per-page `videos`/`revealAt`, `filmStills` slots, `showBuyerReviews=False`), `deploy_live.sh` (pushes only `aag*` files from the M2), `setup_shopify.py` (pages + redirect).
- Backend: `aag-checkout.js` + `aag-offers.js`, mounted in `server.js` after Great Again T (wrapped so a failure cannot take down the app). Routes `https://absbyai.com/api/aag/`: `config`, `order`, `order/:id`, `order/:id/offers` (alias `/upgrade`), `order/:id/tracked`, `account/:id` (+ `card`/`skip`/`cancel`), `stripe-webhook`, `test/sweep`. Tables `aag_orders`, `aag_subscriptions`, `aag_charges`, `aag_offer_choices`. Stripe prices by lookup key `aag_monthly_6700`, `aag_single_9700`, `aag_ship_999`.
- Railway settings (names only): `AAG_STRIPE_SECRET_KEY`, `AAG_STRIPE_PUBLISHABLE_KEY`, `AAG_STRIPE_WEBHOOK_SECRET` (all TEST), `AAG_LINK_SECRET`, `AAG_TEST_KEY`, `AAG_UPSELL_EB_AM_VARIANT_ID`, `AAG_UPSELL_EB_PM_VARIANT_ID`, `AAG_PACK_VARIANTS`. Shopify app and Resend key fall back to the `GAT_*` ones. Local copies in `~/.absbyai-secrets.env`.
- Stripe test webhook `we_1UkvxOAC3gM1rghlD58Ya7Gj` to `/api/aag/stripe-webhook` (API 2023-10-16, five events).

## Proofs (all passed)

| Proof | Result |
|---|---|
| `node scripts/greens-funnel/test-aag-backend.js` (offline) | Both flows, all four offers, box ticked/unticked, live-mode grant, variant lines add up to every price |
| `node scripts/greens-funnel/proof-stripe-test.js` (real Stripe test + Shopify test orders) | Flow A #1032-#1036, Flow B #1037; declined card then retry reuses the order; every charge `SIXPACKABS.COM`; Upsell 1 unticked cancels the plan |
| `node scripts/greens-funnel/proof-deployed.js` (deployed API) | Flow A #1038-#1042 (webhook made the order), Flow B #1043; tracked fires once; foreign origin refused |
| Browser E2E on shop.sixpackabs.com, 4242 card, 390 px | Flow A #1044 receipt $671.99, `Replaced by prepaid pack (no monthly charges)`, 4 offers, timeline, mixing directions; Flow B #1049 $97, recurring No, `No added offers.` |
| Playwright 360/390/768/1440 | 47/47 checks: 0 overflow, 0 broken images, 0 page errors, Upsell 3 mystery guard, all buy buttons `Yes, Upgrade My Order`, no em/en dashes or `[P]` |

Shopify test orders #1032-#1049 are marked test, "do not ship", with no product variant, so the warehouse cannot receive them.

## Before going live (open)

1. **Shopify products missing:** All American Greens (ROC937) and ACV Detox Gummies (ROC930) do not exist in Shopify yet. Set `AAG_SHOPIFY_VARIANT_ID` and `AAG_UPSELL_ACV_VARIANT_ID` (and 3/6/9 pack variants in `AAG_PACK_VARIANTS` if the warehouse ships packs). The live order form stays closed until the base variant exists. Eternal Burn AM/PM single + 3/6 packs are wired.
2. **Videos:** WV-08 (main) and WV-09 to WV-12 (upsells) IDs plus reveal seconds go into `CFG['videos']`/`CFG['revealAt']` in `build_live.py`, then build and `deploy_live.sh`.
3. **Film stills:** L2, L9, L10-L14, L15, L16 glass, L17 trio, L18, L23 store slots in `CFG['filmStills']`.
4. **Switch to live:** set the three `AAG_STRIPE_*` to the live keys plus a live webhook to `/api/aag/stripe-webhook`, set `AAG_UPSELLS_OPEN=1`, flip `LAUNCHED=True`, rebuild, deploy.
5. Dan to confirm: ROC937 restock window and shelf life, ROC930 "GMP-certified" vs "GMP-compliant", Google Ads conversion label for All American Greens. L20b buyer reviews stay hidden until real reviews exist.
6. Upsell 4 lifetime access is granted only in live mode (by design; the test run proves the path with a stand-in, so no fake member rows were created in production).

## Found along the way (Great Again T, not changed)

The Great Again T order form's rate limits key on Railway's proxy address (`trust proxy` is off), so all buyers share one bucket: 20 order attempts per 10 minutes across the whole site. The All American Greens form keys on each visitor's address instead. Great Again T should get the same one-line fix (`keyGenerator: clientIp, validate: false`) before ad traffic scales. `gat-checkout.js` also has another session's uncommitted edits on disk, so it was left alone.
