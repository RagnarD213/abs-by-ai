# Handoff: Resolve iOS third rejection (1.1 body-morphing + 2.1(b) IAP not submitted) and resubmit

**Date:** 2026-08-21
**Project:** Abs By AI (iOS App Store)
**Business goal this serves:** App adoption (iOS remains the only fully-blocked distribution channel)

## Objective

Get iOS build past Apple's **third** rejection (review date 2026-08-20, submission `be7d8b49-7cc5-49b2-ba60-72b779437e77`, version reviewed `1.0 (2)`, devices iPhone 17 Pro Max + iPad Air 11-inch M3) and back to Waiting for Review. Two guidelines cited:

1. **Guideline 1.1 — Safety / Objectionable Content:** "your app morphs body parts in photos." A reviewer pattern-matched Abs by AI into Apple's banned "body editor" category.
2. **Guideline 2.1(b) — App Completeness:** "the app includes references to subscription but the associated In-App Purchase products have not been submitted for review." Procedural: the subscription products exist but were never formally submitted with the version. Apple explicitly requires an App Review screenshot on each IAP **and a new binary upload**.

## Current State

- App Store Connect status: Rejected (third time). Rejection thread: `https://appstoreconnect.apple.com/apps/6794097836/distribution/reviewsubmissions/details/be7d8b49-7cc5-49b2-ba60-72b779437e77`
- **IAP infrastructure is fully built and tested.** Subscription group `22294450`: annual `6799227966` ($69.99/yr), monthly `6799231479` ($19.99/mo), both US-only, 7-day free trial. RevenueCat project `355f4b52`, entitlement `membership`, offering `default`, webhook live on prod + sandbox. Server commit `0cd337c` (`/api/revenuecat/webhook`, `/api/apple/sync`, `users.membership_source`); client paywall `#iapSection` in `public/index.html` commit `108d8bf`.
- **Dan confirmed (2026-08-21) the end-to-end sandbox purchase test WAS completed** on a real device with a sandbox tester account and a fresh (non-comp) app account, and membership unlocked. Apple did NOT flag the purchase flow as broken — only that the products weren't in the review package. A full re-test is not required; a quick smoke check on the new build is cheap insurance (see plan step 6).
- Build `1.0 (2)` is what Apple reviewed; a new binary (`1.0 (3)` or build 3) must be archived and uploaded per Apple's 2.1(b) instructions.
- Listing copy lives in `app-store-assets/LISTING_COPY.md`. Current description contains body-editor-sounding language, notably: "our AI will transform it into an image of YOU with a ripped body and six pack abs" — this is what likely fed the 1.1 flag, along with before/after screenshots.
- Prior fixes already live and in our favor for the 1.1 argument: AI-processing consent modal (native-only, commit `f07b2f5`), privacy policy face-data sections, "illustrative goals, not guarantees" disclaimer, comp demo reviewer account (`danroseconsulting+applereview@gmail.com`).
- Prior App Review replies/drafts are in `app-store-assets/` (`APP_REVIEW_REPLY_20260807.md`, `APP_REVIEW_REPLY_20260817_G21.md`, `APP_REVIEW_NOTES_20260817.md`).

## Key Decisions Already Made

- **1.1 strategy: fight and reframe, do NOT remove the photo feature.** Two prongs: (a) rewrite metadata so the app reads as a fitness-coaching product with a goal-visualization feature, not a body editor; (b) send a direct App Review reply arguing the case. Agreed with Dan 2026-08-21.
- **The 1.1 argument rests on:** users can only morph THEMSELVES (not other people — the harassment/body-shaming vector Apple's crackdown targets); explicit AI-processing consent modal; images labeled as illustrative AI goals; the product is coaching (trainer/nutritionist/tracking), the image is the motivation hook; comparable self-photo fitness visualization apps are live on the store.
- **Escalation ladder if rejected on 1.1 again:** formal appeal to the App Review Board first; iOS-only repositioning/gating of the photo feature is the LAST resort and must not be done preemptively (per platform-scoped-compliance rule, changes stay iOS-only anyway).
- **Real StoreKit IAP is the settled 3.1.1 path.** Two earlier approaches (hiding buy buttons; browser link-out) already failed — never re-propose them.
- **No full sandbox re-test required** — Dan already ran it successfully; smoke-check only.
- Listing rewrite gets Dan's approval before it goes live in App Store Connect (storefront brand voice is his call).

## Detailed Plan

1. **Rewrite the App Store metadata** (draft first, get Dan's sign-off in chat before pasting into App Store Connect):
   - Description: lead with coaching (AI trainer, nutritionist, progress tracking); recast the photo feature as "visualize your fitness goal" with explicit "AI-generated, illustrative" language; remove "transform it into an image of YOU with a ripped body"-style body-editor phrasing. Keep subtitle "Visualize Yourself With Abs" unless review of the whole reads badly — subtitle is likely fine.
   - Screenshots: reorder so coaching screens lead; keep at most one clearly-labeled goal-image screenshot, not a before/after morph as the hero. Same reorder for the 13-inch iPad set (required for universal builds). Existing sets in `app-store-assets/6.9-inch/` and `app-store-assets/13-inch-ipad/`. Remember: uploads land in completion order, not filename order — drag one at a time; flatten PNGs (no alpha).
   - Update `app-store-assets/LISTING_COPY.md` to match so the repo copy stays canonical.
2. **Attach App Review screenshots to both IAP products** in App Store Connect (Monetization → Subscriptions → each product → App Review Information): a screenshot of the in-app paywall (`#iapSection` plan cards). Capture from the iOS simulator signed into a NON-comp account (comp account shows no paywall by design). Then set both products to be submitted with the app version (they should appear in the version's "In-App Purchases and Subscriptions" section — add them there if not).
3. **Bump the build and upload a new binary.** In `ios-app/`: increment build number (1.0 build 3), archive, validate (`altool --validate-app` was the clean path last time), upload, and attach the new build to the version in App Store Connect. Build details in the `ios-capacitor-app` memory / `HANDOFF_iOS_APP_STORE.md`. No code changes are required for the binary — the paywall and consent modal ship from the live site; the new binary is purely Apple's 2.1(b) requirement.
4. **Write the App Review reply for 1.1** (draft in `app-store-assets/APP_REVIEW_REPLY_20260821_G11.md`, get Dan's OK, then he or the session pastes it into the rejection thread's message box). Content: the four-point argument from Key Decisions, plus a sentence noting the metadata was revised to make the fitness-coaching purpose unmistakable, and that the IAP products are now submitted per 2.1(b).
5. **Resubmit:** confirm the version has the new binary, revised metadata/screenshots, and both IAPs attached; press Add for Review / Submit. Gotchas from prior submissions: Price and App Availability fields are easy to miss; US-only availability stays as-is.
6. **Smoke check (cheap insurance, not a full re-test):** after the new build is on TestFlight, open the paywall on a non-comp account and confirm StoreKit plan cards render with live prices. No need to complete another purchase.
7. **Verify and record:** submission status flips to Waiting for Review; update `AI_COORDINATION.md` iOS status line; check this task off on the Victory Dashboard (via `/dashboard-tasks`).

OPEN: none — the plan is settled; only Dan's copy approval (step 1) and any credential-gated App Store Connect clicks are human steps.

## Things to Avoid / Lessons Learned

- **Do not remove or preemptively gate the photo-generation feature.** Reply + reframe first; App Review Board appeal second; feature changes are a last resort and iOS-only.
- **Don't re-litigate the IAP approach** — hiding buy buttons and browser link-out both already failed rejections 1–2.
- **Don't capture the paywall screenshot on the comp demo account** — it shows no purchase UI by design.
- **App Store Connect gotchas (all hit before):** iPad 13-inch screenshots (2064×2752) are required; PNGs with alpha are silently rejected; screenshot slots fill in upload-completion order; 6.5-inch mirrors 6.9-inch automatically; Price/Availability fields don't error when empty.
- **Credentials are Dan's** — Apple ID sign-ins and any password entry are his steps; walk him through them one step at a time (per the explain-simply pattern).
- Fresh Debug simulator builds can fail to launch on a second simulator (RunningBoard 163) — use a known-good App.app if that bites during screenshot capture.
- The wrapper loads the live site, so any web-side copy tweaks reach the app on Railway deploy — no binary rebuild needed for those.

## Relevant Files & Locations

- Rejection thread: `https://appstoreconnect.apple.com/apps/6794097836/distribution/reviewsubmissions/details/be7d8b49-7cc5-49b2-ba60-72b779437e77`
- `app-store-assets/LISTING_COPY.md` — current listing copy (rewrite target)
- `app-store-assets/6.9-inch/`, `app-store-assets/13-inch-ipad/` — screenshot sets
- `app-store-assets/APP_REVIEW_REPLY_20260807.md`, `APP_REVIEW_REPLY_20260817_G21.md` — prior reply drafts (tone/format reference)
- `public/index.html` — `#iapSection` paywall (commit `108d8bf`), consent modal (`f07b2f5`)
- `server.js` — RevenueCat webhook + apple sync (commit `0cd337c`)
- `ios-app/` — Capacitor wrapper (build/upload from here)
- Handoffs with full history: `handoff-20260812-ios-second-rejection-resolution.md`, `handoff-20260812-ios-iap-purchase-audit.md`
- Memories: `ios-appstore-prep`, `ios-capacitor-app`, `native-app-iap-gating`, `platform-scoped-compliance`
- `AI_COORDINATION.md` — update iOS status line on completion

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Opus, standard thinking (extended not needed) — the listing rewrite and the 1.1 reply are brand-voice + persuasion writing where being wrong costs another 1–2 week review cycle. |
| **If Claude usage is high / approaching a limit** | Still Claude (not Codex) — this is an always-Claude task (App Store copy + a persuasion reply to Apple). Drop to Claude Sonnet 5, standard thinking; the mechanical steps (build bump, Connect clicks) need no heavy reasoning. |

Always-Claude override applies: the deliverables that decide this rejection are marketing/brand-voice writing and a high-stakes argument to Apple — not routine implementation — so Codex is not a good fit at any usage level.

## Starter Prompt for the Next Task

> Execute the iOS third-rejection fix. Read `Handoffs/handoff-20260821-ios-third-rejection-fix.md` first — it has the full plan and history. Short version: Apple rejected build 1.0(2) on 2026-08-20 under Guideline 1.1 ("app morphs body parts in photos") and 2.1(b) (subscription IAP products never submitted for review). The strategy is settled: keep the photo feature, rewrite the App Store description/screenshot order so the app reads as fitness coaching with a labeled goal-visualization feature, submit both existing subscription products with App Review screenshots of the paywall (non-comp account!), upload a new binary (1.0 build 3), and send a reply to Apple arguing the 1.1 case (self-only photos, consent modal, AI-labeled illustrative goals, coaching product). The sandbox purchase test already passed — do NOT redo it; just smoke-check the paywall renders on the new TestFlight build. Start by drafting the revised listing copy and the 1.1 reply for my approval, then walk me through the App Store Connect steps one at a time. Finish by resubmitting, updating `AI_COORDINATION.md`, and checking the task off on the Victory Dashboard.
