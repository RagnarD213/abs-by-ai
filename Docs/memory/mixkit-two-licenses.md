---
name: mixkit-two-licenses
description: Mixkit stock clips come under two licenses; the Restricted one does not allow ads or any commercial use, so check each clip page before using it
metadata:
  type: reference
---

Mixkit gives each video either the Free License (ads allowed) or the Restricted License (personal, non-commercial only). Both download the same way and both pages say "Free Stock Video", so the clip looks fine until you check.

How to check: open `https://mixkit.co/free-stock-video/x-<ID>/` and read `data-license`. `videoFree` is fine. `videoRestricted` means never in an ad, sales video or client work.

**Why:** RA-57 Round 2 (2026-12-22) was nearly sent to Dan with four restricted clips (12866, 13080, 29961, 5403), logged as "free license" without checking. All four were replaced and marked excluded in the clip library.

**How to apply:** check the license before a Mixkit clip goes in a cut and write the license in the clip record. Pexels has one license that allows ads, so prefer it. Related: [[clip-library]], [[broll-library-first]].
