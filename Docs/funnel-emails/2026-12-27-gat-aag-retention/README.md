# GAT + AAG Value Retention & Abandoned-Checkout Email Package (Rev 2, 2026-12-27)

Status: **LOCAL DRAFT ONLY (GATED OFF, NOTHING LIVE, NOTHING DEPLOYED, NOTHING SENT)**

Complete local email package for both **Great Again T** and **All American Greens** (20 emails total: 7 value-packed post-purchase emails + 3 abandoned-checkout recovery emails per brand). Written in Dan Rose's voice via `dan-voice-writer`, grounded strictly in Dan's approved VSL scripts, live offer terms, and verified public YouTube videos on Dan's channel.

## Rev 2 Changes (Per Dan's Feedback)

- **Removed Day 23 billing reminder and all pre-bill reminder copy** across every email in both brands (zero upcoming-charge reminders, zero pre-bill heads-ups, zero `{{first_charge_date}}` countdowns).
- **Expanded post-purchase sequences from 5 to 7 high-value emails over 30 days** (Days 0, 3, 6, 10, 14, 20, 27) so customers actually want to open and read every email.
- **Integrated Dan's verified public YouTube videos** as complementary lessons alongside each supplement (sleep/cortisol, smart over-40 lifting, 5-minute daily habit, $4 daily salad prep, ditching seed-oil dressings).

## What Is Inside This Folder

| File / Folder | Purpose |
|---|---|
| `GREAT_AGAIN_T_EMAILS.md` | Full readable copy deck for all 10 Great Again T emails (7 post-purchase value/video emails + 3 cart recovery), with subject lines, alternates, preview text, and CTAs. |
| `ALL_AMERICAN_GREENS_EMAILS.md` | Full readable copy deck for all 10 All American Greens emails (7 post-purchase value/video emails + 3 cart recovery), verified gender-neutral (ages 30 to 60). |
| `RESEND_INTEGRATION_BLUEPRINT.md` | Gated-OFF backend architecture for wiring all 20 emails into `server.js`, `gat-checkout.js`, and `aag-checkout.js` via Resend (`sixpackabs.com`) with zero billing reminders in this package, durable idempotency, and suppression rules. |
| `emails-catalog.json` | Machine-readable structured catalog of all 20 emails ready for template ingestion once approved. |
| `templates/{gat,aag}/*.{html,txt}` | 40 production-ready HTML and plain-text templates with `{{...}}` merge tokens and verified YouTube video callouts. |
| `previews/{gat,aag}/*.{html,txt}` | 40 sample-populated HTML and plain-text previews (sample buyers Mark `#1042` and Alex `#2084`). |

## Verification Summary

- **Total emails:** 20 (10 Great Again T + 10 All American Greens)
- **Billing reminders anywhere in package:** `0`
- **Em dashes / en dashes across every file:** `0`
- **`voice_check.py --hard` hard fails:** `0`
- **All American Greens audience check (zero male-only or over-40-only terms):** `PASS`
- **Verified public YouTube video links:** `100% live on Daniel Rose's channel, zero contradictions`
- **Live server / Railway / Resend changes made:** `None` (zero live files modified, zero emails sent)
