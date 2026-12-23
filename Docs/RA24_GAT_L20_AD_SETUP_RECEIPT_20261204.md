# Great Again T L20 setup, December 4, 2026

[December 5 setup receipt](RA24_GAT_L20_AD_SETUP_RECEIPT_20261205.md) records the verified Unlisted upload and paid hold.

**Awaiting final choice from three X3 refinements.** Dan chose the real poolside press frame as the base and asked for slightly more muscle definition and a slightly older look. A, B, and C use the same 3:21 ad thumbnail layout and underlying press frame. Body retouch is local contrast. Facial retouch is localized to age detail. YouTube upload and the paid draft are pending his choice. [Three X3 refinements](http://127.0.0.1:11224/round4/) · [Real-photo options](http://127.0.0.1:11224/round3/)

## Master and account checks

- The approved local MP4 and the Drive metadata match at 77,483,962 bytes and SHA-256 `742efa89e297a0d3cb68bbdd5e745b262de6080c423277268c6d81439af4cbc3`. Drive returned owner-only permissions for the master and its delivery folder. [Approved master](https://drive.google.com/file/d/124KAA5wdkTRwQpzkt4SLpGxBU-NStFhN/view)
- The owner API returned channel `UC236gjadarHAhEhOMYNGJ9g`, Daniel Rose. The last 150 uploads contained no match for L20, RA-24, or Fight Aging. The ad register also had no L20 entry.
- The connected Ads accounts contain no matching L20 ad or Great Again T campaign. The Daniel Rose Marketing and Social Response Marketing managers have no enabled child accounts. Abs by AI `342-717-0837` has auto-tagging on. Its Great Again T Purchase action `7907328453` is enabled and Secondary.

## Live quiz and click tracking

- Tested the public production quiz using four Yes answers and four No answers with separate synthetic click IDs. Both paths displayed the same four questions, went directly to the same sales page and showed the same presentation and offer. Neither path displayed an individualized plan. The live quiz script advances by question count and saves only a completion flag. It does not use the chosen answer to calculate a result. [Live quiz](https://shop.sixpackabs.com/pages/great-again-t-quiz)
- The campaign tags and synthetic click IDs were present on quiz arrival and absent from both sales-page redirects. The live sales-page order links carry no campaign tags or click ID. The order page returns HTTP 200 and loads the payment script that can capture tags when they reach checkout. This test did not verify paid-click attribution through to purchase. No order was placed.
- Hold paid serving until the live quiz delivers the promised individualized plan, the click passes through to checkout, and the intended Great Again T campaign and its budget are confirmed. The approved master, Unlisted upload and paid draft can be prepared independently of paid serving.
