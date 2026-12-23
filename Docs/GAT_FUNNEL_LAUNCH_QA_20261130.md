# Great Again T funnel launch check, November 30, 2026

**Ready for the final human purchase test.** Shopify reports theme `196663869762` as MAIN. Paid upsells are enabled in production. Railway deployment `e382d0f6-b78a-4bbd-9c29-dd3636b99da0` succeeded.

## Customer journey

| Step | Result |
| --- | --- |
| Public address | Opened https://40plus.sixpackabs.com/gat over HTTPS. Shopify redirects to https://shop.sixpackabs.com/pages/great-again-t. The quiz also completed at this sales page. |
| Sales video | The published theme uses the approved video `WRg1qdaf3UA`. The VSL installation receipt documents the offer appearing at 16:23.917. The public browser showed the player and tap-for-sound control. |
| First purchase | The live checkout displayed Stripe card, expiry and security code fields. Switching offers showed $97 with free shipping, or $9.99 shipping today and $67 monthly on the trial. Empty submission displayed field errors. |
| Upsells | All four offer screens are installed in the published theme. All four hosted videos are connected. Verified the Electro Creatine video playing muted inside step 3, at 720×1280 with 16.77 seconds elapsed of 441.34 seconds. The playback observation was made in preview before publication. |
| Order confirmation | The staged preview showed only the accepted offers and their individual prices. Opening the staged thank-you page without an order produced the recovery message. The theme containing that fix is now published. |

## Tests performed

- Browser widths and heights were 320×568, 390×844, 768×1024 and 1440×900. The sales page, checkout and staged offer screens fit the tested widths. No horizontal overflow or broken loaded images were observed. These were browser viewport tests.
- In the browser, accepted a $199 prepaid pack, declined Eternal Burn, accepted a $177 Electro Creatine pack and accepted $67 lifetime app access. Confirmed the final summary. The staging flow does not charge or ship.
- Ran `node scripts/gat/proof-upgrades.js`. All 64 simulated purchase paths passed. These cover the 16 possible accept/decline sequences for each initial offer in both payment-handler modes. Also checked package prices, invalid quantities, invalid and expired sessions, repeat requests, duplicate payment events and unpaid upgrades. Payment, Shopify order creation and app membership calls were simulated.
- Fixed duplicate caption display in the staged sales player and verified the corrected appearance. Corrected staged order recovery and mapped physical bundles to the Shopify variants checked against the store. The trial prepaid-pack flow defaults to ending recurring refills when the customer accepts the pack, with an explicit choice to keep refills.

Dan approved the existing Upsell 2 graphic for live use on November 30. The installation uses the approved videos as supplied.

## Final human test

After exiting the Shopify preview, followed the public offer button into checkout and confirmed that the live shipping and Stripe card fields loaded. The public trial showed $9.99 shipping today and $67 monthly after the trial.

One real purchase remains to verify the charge, receipt email, Shopify fulfillment items and subscription state, plus membership delivery if lifetime app access is purchased. The Stripe test endpoint was unreachable from the test environment. This QA run created no charge, shipment or membership.

[Start the live funnel](https://40plus.sixpackabs.com/gat)
