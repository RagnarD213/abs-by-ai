# Abs by AI — iOS App Store Handoff

The iOS app lives in `ios-app/` (Capacitor 8 wrapper around absbyai.com, app ID
`com.absbyai.app`). This doc covers the steps **only you** can do: Apple Developer
enrollment, signing, and the App Store listing.

## 1. Enroll in the Apple Developer Program — do this first (takes 1–2 days)

1. Go to https://developer.apple.com/programs/enroll/
2. Sign in with your Apple ID (or create one), enable two-factor auth.
3. Enroll as an **Individual** (fastest) or as a business (needs a D-U-N-S number).
4. Pay the **$99/year** fee. Apple usually approves within 24–48 hours.

## 2. Install Xcode (if not already done)

Mac App Store → search "Xcode" → Get (~12 GB). Then:

```bash
sudo xcode-select -s /Applications/Xcode.app
sudo xcodebuild -license accept
xcodebuild -downloadPlatform iOS   # iOS simulator runtime
```

## 3. Signing setup (once enrollment is approved)

1. `cd ios-app && npx cap open ios` (opens Xcode)
2. Xcode → Settings → Accounts → add your Apple ID.
3. Select the **App** target → Signing & Capabilities:
   - Check **Automatically manage signing**
   - Team: select your new team
   - Bundle identifier: `com.absbyai.app`

## 4. App Store Connect setup

1. https://appstoreconnect.apple.com → My Apps → **+** → New App
   - Platform: iOS · Name: **Abs by AI** · Bundle ID: `com.absbyai.app` · SKU: `absbyai-ios`
2. Fill in the listing:
   - **Privacy policy URL:** https://absbyai.com/privacy
   - **Category:** Health & Fitness
   - **Age rating questionnaire:** body-image content — answer honestly; expect 12+/17+.
   - **App Privacy:** declare PostHog analytics (usage data, identifiers), photos
     processed for the AI feature (not retained — verify against your backend),
     and purchase info via Stripe for physical goods.
3. Screenshots: 6.9" (iPhone 16 Pro Max) and 6.5" sizes required. Take them from the
   simulator: `xcrun simctl io booted screenshot shot.png` (Cmd+S in Simulator also works).

## 5. Upload a build

In Xcode: Product → Destination → **Any iOS Device (arm64)** → Product → **Archive**
→ Organizer opens → **Distribute App** → App Store Connect → Upload.

Then in App Store Connect → TestFlight: the build appears after processing (~15 min).
Test it on your own iPhone via the TestFlight app before submitting for review.

## 6. Submit for review — important notes for approval

- **Guideline 4.2 (minimum functionality):** the app is web-based; the native layer adds
  haptics, native share/save, splash, status-bar and safe-area integration. In the
  **Review Notes** field, emphasize the app experience: AI photo transformation with
  camera/photo integration, native share sheet, haptics.
- **Payments:** everything sold is a **physical product** (printed posters/canvas shipped
  via Printify), so Stripe checkout is compliant (guideline 3.1.3(e), physical goods).
  Say this explicitly in Review Notes — reviewers sometimes flag Stripe by reflex.
- **⚠️ Future digital goods:** if you ever sell a paid *digital* item (HD download,
  credits, subscription), Apple requires In-App Purchase on iOS. Either hide that
  purchase in the app (`window.Capacitor` check on the site) or implement StoreKit.
- **AI-generated images of people:** mention that the app refuses photos of minors
  (the REFUSED_MINOR guard) and has content moderation on generation.

## 7. After approval

Web changes deploy instantly to the app (it loads absbyai.com). You only need a new
App Store build when you change native code, plugins, icons, or `capacitor.config.json`.
Bump the version in Xcode (App target → General → Version/Build) before each upload.
