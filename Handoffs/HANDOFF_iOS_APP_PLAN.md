# Abs by AI — iOS App Plan & Handoff (July 14, 2026)

**Goal:** ship the existing Capacitor wrapper (`ios-app/`) to the App Store.
**Decisions made today:** keep the wrapper approach (no native rebuild), enroll in the
Apple Developer Program now, upgrade this Mac to macOS 26, and keep digital purchases
(credits/membership) hidden in the app — the app only sells physical prints via Stripe.

This supersedes `HANDOFF_iOS_APP_STORE.md` (kept for reference; its App Store Connect
details are folded in below).

---

## Where things stand

**Done already:**
- Capacitor 8 + SPM wrapper in `ios-app/`, app ID `com.absbyai.app`, loads https://absbyai.com
  live (so web updates reach the app instantly, no rebuild needed).
- Plugins installed: App, Filesystem, Haptics, Keyboard, Share, SplashScreen, StatusBar.
- Icons/splash generated from `img/icon-512.png` via `ios-app/scripts/gen-assets.swift`.
- Native integration script in the site's `index.html` (safe areas, status bar, haptics,
  native share/save) — gated on `window.Capacitor`, already deployed.
- **Phase 0 (shipped July 14):** all digital-purchase UI (credit packs, membership plans,
  manage-membership) is hidden inside the native apps via the `native-app` CSS class +
  JS early-returns. Physical print checkout is untouched. This is what makes the app
  App Store-compliant without In-App Purchase.

**The one blocker:** this Mac is on **macOS 15.5 with no Xcode installed**. App Store
submissions require Xcode 26 (iOS 26 SDK), and Xcode 26 requires macOS 26 (Tahoe).
Nothing can be built or uploaded until the upgrade happens.

**Not started:** Apple Developer enrollment ($99/yr).

---

## The plan, in order

Two things can start **today, in parallel**, because each has a wait built in:
Apple enrollment (24–48 hr approval) and the macOS upgrade (1–2 hr + 12 GB download).

### Phase 1 — Apple Developer enrollment (YOU — start today)

This is the longest lead-time item. Everything in Phases 4–6 waits on it.

1. Go to https://developer.apple.com/programs/enroll/
2. Sign in with your Apple ID (the one on this Mac, signed in as Daniel Rose).
   If it doesn't have two-factor authentication turned on, it will make you enable it.
3. Choose **Individual** enrollment (fastest — no D-U-N-S business number needed).
4. Pay the **$99/year** fee with a card.
5. Wait for the approval email — usually 24–48 hours. Nothing else to do until it arrives.

### Phase 2 — Upgrade the Mac + install Xcode (YOU — start today, parallel with Phase 1)

1. Back up anything important (Time Machine or just confirm your files are synced).
2. Apple menu → **System Settings → General → Software Update** → upgrade to
   **macOS 26 (Tahoe)**. Expect ~1–2 hours including restarts.
3. After the upgrade: open the **App Store** app → search **Xcode** → **Get**
   (~12 GB — leave it downloading; grab a coffee or three).
4. Open Xcode once so it finishes "installing components," then tell Claude it's done.

Claude then runs the command-line setup:

```bash
sudo xcode-select -s /Applications/Xcode.app
sudo xcodebuild -license accept
xcodebuild -downloadPlatform iOS   # simulator runtime
```

### Phase 3 — Build & test in the simulator (CLAUDE — after Phase 2)

1. Build:
   ```bash
   cd ios-app && npx cap sync ios
   xcodebuild -project ios/App/App.xcodeproj -scheme App \
     -destination 'platform=iOS Simulator,name=iPhone 17' build
   ```
   (Fall back to whatever iPhone simulator Xcode 26 ships if that name differs.)
2. Run it in the simulator and verify, screen by screen:
   - Site loads, splash screen and status bar look right, safe areas respected (no
     content under the notch/home bar).
   - **Digital purchases are hidden:** no credit packs, no membership plan cards, no
     "manage membership" button; the neutral "not available in the app" notes show instead.
   - Physical print flow (Printify/Stripe) still reachable.
   - Photo upload works from the simulator photo library.
   - Native share/save works (Capacitor Share/Filesystem).
   - Keyboard doesn't cover inputs (Keyboard plugin, `resize: native`).
3. Fix anything broken (likely candidates: safe-area CSS, status-bar color, anything
   the site changed since June — Trainer, Nutritionist, Sleep Coach, Counsel, Progress
   Log, Coach Brief, and Transformations all shipped after the wrapper was built and
   have never been seen inside the app shell).

### Phase 4 — Signing (YOU + CLAUDE — after enrollment approves)

1. Claude runs `cd ios-app && npx cap open ios` to open Xcode.
2. You: Xcode menu → **Settings → Accounts** → **+** → sign in with your Apple ID.
3. You: click the blue **App** project in the left sidebar → **App** target →
   **Signing & Capabilities** tab:
   - Check **Automatically manage signing**
   - Team: pick your name (your new Individual team)
   - Bundle Identifier: confirm it says `com.absbyai.app`
4. If Xcode shows a signing error, screenshot it and show Claude.

### Phase 5 — App Store Connect listing (YOU, with Claude drafting the copy)

1. Go to https://appstoreconnect.apple.com → **My Apps** → **+** → **New App**:
   - Platform: iOS · Name: **Abs by AI** · Language: English
   - Bundle ID: `com.absbyai.app` · SKU: `absbyai-ios`
2. Listing fields (Claude will draft description, keywords, and promo text for you to paste):
   - **Privacy policy URL:** https://absbyai.com/privacy
   - **Category:** Health & Fitness
   - **Age rating questionnaire:** answer honestly about body-image content; expect 12+ or 17+.
   - **App Privacy section:** declare —
     - PostHog analytics (usage data, identifiers)
     - Photos processed for the AI feature (state retention honestly — verify current
       backend behavior before answering)
     - Purchase info via Stripe (physical goods)
     - Account data (email) for the member hub
3. **Screenshots** (Claude takes these from the simulator once Phase 3 passes):
   - Required sizes: 6.9" (iPhone 16/17 Pro Max class) and 6.5".
   - `xcrun simctl io booted screenshot shot.png`, one per key screen:
     hero/transform, result, trainer, print product, member hub.

### Phase 6 — Upload the build (YOU in Xcode, Claude guiding)

1. Xcode: **Product → Destination → Any iOS Device (arm64)**
2. **Product → Archive** (takes a few minutes)
3. Organizer window opens → **Distribute App** → **App Store Connect** → **Upload**
   → accept defaults → Upload.
4. App Store Connect → **TestFlight** tab: build appears after ~15 min of processing.
   You may need to answer the export-compliance question: the app uses only standard
   HTTPS encryption → answer **"standard encryption, exempt."**
5. Install the **TestFlight** app on your iPhone, add yourself as an internal tester,
   and run the app on your real phone. Re-check the Phase 3 checklist on-device
   (especially camera/photo upload and the purchase gating).

### Phase 7 — Submit for review (YOU, with Claude's review notes)

In the app's version page → add the build → paste these points into **App Review Notes**
(Claude will write the final wording):

- **Guideline 3.1.3(e) / payments:** everything purchasable in the app is a **physical
  product** (printed posters/canvas fulfilled by Printify), sold via Stripe checkout,
  which is compliant for physical goods. Digital items (generation credits, membership)
  are **not offered or purchasable inside the app** — that UI is disabled in the app.
  Say this explicitly; reviewers flag Stripe by reflex.
- **Guideline 4.2 (minimum functionality):** emphasize the native experience — AI photo
  transformation with photo-library integration, native share sheet and save-to-photos,
  haptics, native keyboard/status-bar/safe-area handling.
- **Safety:** the app refuses photos of minors (REFUSED_MINOR guard) and moderates
  AI generation content.
- Provide a **demo account** with comp membership so the reviewer can see the member
  features without paying (Claude can create one in the DB before submission).

Then click **Submit for Review**. Typical review time: 1–3 days.

### Phase 8 — Review outcomes

- **Approved:** release (choose manual or automatic release when submitting).
- **Rejected:** don't panic — first-round rejections are common. Paste the rejection
  text to Claude; most likely candidates and pre-planned responses:
  - *4.2 minimum functionality* → respond citing the native features; if it persists,
    fallback plan is adding one more native capability (push notifications for the
    Daily Coach Brief is the strongest candidate — real value + clearly native).
  - *3.1.1 digital purchases* → point to the gating; make sure no screen in the app
    mentions buying credits/membership or links to the website checkout.
  - *5.1.1 privacy/photos* → confirm the photo-permission usage strings in Info.plist
    are descriptive (Claude will pre-check these in Phase 3).

---

## After approval — how updates work

- **Website changes deploy to the app instantly** (the app loads absbyai.com). No app
  update needed for features, copy, or fixes on the web side.
- A **new App Store build** is only needed when native things change: plugins, icons,
  splash, `capacitor.config.json`, or Xcode project settings. Before each upload, bump
  Version/Build in Xcode (App target → General).
- **Never remove the purchase gating** in `index.html` — it's what keeps the app compliant.
  Any new digital-purchase UI on the site must get the `app-hide-purchase` class + a
  JS `IS_NATIVE_APP` early-return.

## Risks & watch-items

| Risk | Mitigation |
| --- | --- |
| Apple rejects as "repackaged website" (4.2) | Native features in review notes; push-notifications fallback (Coach Brief) |
| Reviewer flags Stripe | Review notes state physical-goods-only + demo account shows gating |
| Age rating lands at 17+ | Acceptable; body-image content — answer questionnaire honestly, don't game it |
| macOS 26 upgrade breaks something else on the Mac | Back up first (Phase 2 step 1) |
| Site features shipped since June look broken in the app shell | Phase 3 full walkthrough before any upload |

## Cost & timeline summary

- **Cost:** $99/yr Apple Developer Program. No other new costs.
- **Elapsed time estimate:** ~1–2 weeks total. Day 1: enrollment + macOS upgrade.
  Days 2–3: enrollment approval, simulator build/test/fixes. Days 3–4: signing, listing,
  TestFlight. Days 4–7: on-device testing, screenshots, submit. Days 7–10: Apple review.
- **Your hands-on time:** roughly 3–4 hours spread across the phases (enrollment,
  upgrade babysitting, Xcode clicks, listing form, on-phone testing).

## Who does what — quick reference

| Phase | Owner |
| --- | --- |
| 1. Apple enrollment | **You** (today) |
| 2. macOS 26 + Xcode install | **You** (today, parallel) |
| 3. Build + simulator test + fixes | Claude |
| 4. Signing in Xcode | You (clicks) + Claude (guidance) |
| 5. App Store Connect listing | You (form) + Claude (copy, screenshots, privacy answers) |
| 6. Archive + upload + TestFlight | You (Xcode clicks) + Claude (guidance) |
| 7. Review notes + demo account + submit | Claude (notes/account) + You (submit) |
| 8. Handle review feedback | Claude drafts responses |
