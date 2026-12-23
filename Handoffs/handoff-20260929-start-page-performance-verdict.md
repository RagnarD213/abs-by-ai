# /start page: performance review and keep-or-fold verdict

Created 2026-09-29 by Dan's /prioritize session. Recommended model: **Opus 5.5, High effort** (analysis + judgment, no build).
This is an ANALYSIS task. Deliver a verdict and the numbers behind it. Do not edit the site, pause campaigns or change budgets.

## The question Dan wants answered

`absbyai.com/start` has been the paid-traffic landing page since 2026-09-09. Nobody has bought from it. Dan is deciding
whether to keep /start at all, or fold everything into the new main VSL sales page (design C2 "Video + Offer Hybrid",
locked 2026-09-28, video WV-01, sales letter draft v1) and stop advertising /start.

Two things make the trial unfair and must be weighed, not ignored:
1. /start never had its own VSL. Its video slot (`window.ABS_START_VIDEO` in `public/site-video.js`) has played
   Muhammad's Ad 1 16:9 (`lf46ytHacss`), a YouTube AD, since 2026-09-10. The dedicated /start VSL (WV-02) is not cut yet.
2. The funnel ends in a free AI generation, and generation cost per visitor is high. Dan's standing rule
   (AGENTS.md, 2026-09-24): generation stays a member feature, not the entry hook, and paid traffic is judged on
   **cost per trial and cost per paying customer**, not a mid-funnel action.

## Read first

- `Docs/VSL_LANDING.md` (page mechanics, variants `control`/`analysis`, `landing_variant` property, handoff to `/?from=vsl`).
- `Docs/DGEN_CONVERSION_CAMPAIGN.md`, `Docs/GOOGLE_ADS_API.md` (which campaigns/ad groups point at /start and since when).
- Memory: `vsl-landing-page`, `proven-direct-response-only`, `web-cart-pay-first`, `google-ads-api-client`.
- Secrets: `~/.absbyai-secrets.env` (PostHog key, `DATABASE_URL`, Stripe). Never paste values into chat or files.

## What to pull (2026-09-09 to today)

1. **Spend and traffic to /start:** Google Ads by campaign/ad group whose final URL is /start
   (`node scripts/ads/api/client.js ...`), plus any Meta traffic. Clicks, cost, CPC.
2. **Funnel from PostHog, split by `landing_variant`:** /start pageview → video play (and watch depth if tracked) →
   CTA tap → photo upload → `generation_started` → generation complete → cart/checkout view → trial start → paid.
   Name the step where most people leave.
3. **Money:** Stripe trials and paid conversions whose first touch was /start (UTM or PostHog person). Expected: zero paid.
4. **Generation cost:** generations triggered from /start traffic × current per-generation provider cost
   (check the actual provider bills or cost logs, not an estimate). Cost per /start visitor and per trial.
5. **Comparison baseline:** the same numbers for traffic landing on `/` (organic) and for the post-lock-in analysis page,
   so Dan can see whether /start is worse or the whole offer is.

## Deliverable

A short Artifact page (private) Dan can read on his phone:
- One-line verdict at the top: **Fold /start into the VSL page**, **Keep /start with changes**, or **Not enough data**.
- The funnel table and the money table.
- A fairness call: would the right video plausibly have changed the result, given where people actually dropped?
  (Example: if 90% leave before pressing play, the video was not the problem.)
- If the verdict is fold: which /start URLs in Google Ads must be repointed to the new VSL page, and when (after the VSL page is live, not before).
- If keep: the one test worth running next, named after which top DR player runs it (V Shred, MadMuscles, BetterMe, Noom).
  No invented funnels.
- No compliance commentary.

## Done when

Artifact published, link given to Dan in chat with a numbered action list at the bottom. Then delete this row from
`Handoffs/README.md` and the HANDOFFS line in `AI_COORDINATION.md`. Nothing else changes.
