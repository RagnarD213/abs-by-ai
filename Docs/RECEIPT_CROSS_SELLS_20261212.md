# Receipt cross-sells, December 12

The two builders include scripts/checkout/receipt-cross-sell.js in their pay scripts. The existing payment response associates the click with the second order in session storage. The server's existing first-report claim gates the PostHog paid event. Neither Google Ads nor the original purchase events change. Inspect receipt_cross_sell_impression, receipt_cross_sell_click and receipt_cross_sell_paid by direction (aag_to_gat or gat_to_aag). Test events have a _test suffix. No payment data appears in the link. A normal same-tab link keeps the receipt in browser history.

## Release

* Greens receipt to Great Again T is enabled in source. The Great Again T single bottle is available through Supliful. The Greens source checkout is still in test mode.
* Great Again T receipt to Greens is disabled in source. After verified fulfillment through Rocktomic for 68915171754306, positive sellable stock and real Greens checkout availability, change the aag product's released flag, rebuild and verify both scripts. Install the product-aware Great Again T upgrade script and catalog together first. See GAT_GREENS_UPGRADE_20261212.md. Do not release unrelated staged offers.
* The browser also checks the destination checkout mode, single variant, sales presentation and product image before displaying the card. The original receipt stays visible if these fail. Paid history must identify all-american-greens, never just step 4. A same-tab marker suppresses the return pitch.
* Scope installation to the verified live baselines. Before any later update re-read the current files and merge only these changes if the originals have moved. The saved Shopify theme includes other unpublished work. Do not publish it wholesale. Revert just the changed files from their matching pre-install backups, retaining any intervening work. No data or billing rollback is involved.

## Checks

65 hosted Chromium cases at 390 and 1440 pixels on storefront receipt layouts with isolated responses. Coverage includes trial, single, direct, pack, extra unit, lifetime membership, paid and declined Greens, missing history, active offers, invalid and pending receipts, stale links, unavailable stock, reload and Back. The two step-four button tests use simulated quote and decision responses. Attribution checks use a simulated second checkout and first-report claim. No live analytics ingestion, payment or fulfillment tests. On M6 see Projects/Codex/2026-12-12/receipt-cross-sells for the preview, test harness, log and Shopify backups.
