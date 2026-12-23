# Abs by AI — Android Internal Testing (step-by-step)

Goal: get the app onto your own Android phone through the Play Store's private
"Internal testing" track, so you can test the real thing before submitting for
public release. This tests exactly what real users will get.

**What you need:** a Google account, a one-time $25 payment, an Android phone,
and about 30–45 minutes. The app file you'll upload is already built and signed:

```
android/app/build/outputs/bundle/release/app-release.aab
```

Key facts you'll be asked for along the way:
- **App name:** Abs by AI
- **Package name:** `com.absbyai.app`
- **Privacy policy URL:** https://absbyai.com/privacy

---

## 1. Create your Play Console account (one time)

1. Go to https://play.google.com/console and sign in with your Google account.
2. Choose account type **Personal** (fastest) and pay the **$25 one-time** fee.
3. Google may ask you to verify your identity (photo ID) and, for a personal
   account, may ask you to run a small closed test later before public launch.
   That's fine — internal testing (this guide) is separate and available now.

## 2. Create the app

1. In Play Console, click **Create app** (top right).
2. Fill in:
   - App name: **Abs by AI**
   - Default language: English (US)
   - App or game: **App**
   - Free or paid: **Free**
3. Tick the two declaration checkboxes (developer program policies, US export laws).
4. Click **Create app**.

## 3. Turn on Internal testing and upload the app

1. Left menu → **Testing** → **Internal testing**.
2. Click **Create new release**.
3. **Play App Signing:** when prompted, click **Continue / Use Play App Signing**
   (accept it — this is Google's default and is fine). ⚠️ This is the step that
   creates the "address bar" gotcha handled in Section 6 — don't skip Section 6.
4. Under **App bundles**, click **Upload** and select the file:
   `android/app/build/outputs/bundle/release/app-release.aab`
5. Release name: type `1.0 internal` (or anything).
6. Release notes: type something like `First internal test build.`
7. Click **Next / Save**, then **Review release**, then
   **Start rollout to Internal testing** → confirm.

> If Play blocks you with a checklist ("complete these before releasing"), do the
> minimum items it insists on — usually: **Privacy policy** (paste the URL above),
> **App access** (choose "All functionality available without special access", or
> add a test login if it asks), **Ads** (No ads), **Content rating** (fill the
> short questionnaire — Health & Fitness, body-image content, answer honestly),
> **Target audience** (adults, not children), and **Data safety** (see note below).
> For internal testing you can leave the full store listing/screenshots for later.

**Data safety quick answers:** you collect analytics/usage data (PostHog),
account info (email), and photos are processed for the AI feature. Say data is
encrypted in transit and describe photos as processed, not sold. (I can draft the
exact Data safety answers separately if the form is fiddly — just ask.)

## 4. Add yourself as a tester

1. Still on the **Internal testing** page, open the **Testers** tab.
2. Click **Create email list**, name it e.g. "Me", and add your Google account
   email (the one on your phone: danroseconsulting@gmail.com or whichever your
   phone uses). Save.
3. Tick that list so it's selected for this track.
4. Copy the **Join on the web** link (under "How testers join your test").

## 5. Install it on your phone

1. On your Android phone, open the **Join** link from step 4 and tap
   **Become a tester / Accept**.
2. Tap the **Download it on Google Play** link → it opens the Play Store on the
   app's page → tap **Install**. (It can take a few minutes after rollout for the
   build to appear — if it's not there yet, wait 10–15 min and refresh.)
3. Open the app.

## 6. ⚠️ Fix the "address bar" issue (do this once)

Because you turned on Play App Signing in step 3, Google re-signed the app with
**its own** key — which is different from the key currently trusted by the
website. If nothing is done, the app opens with a Chrome address bar across the
top instead of clean full-screen.

To fix it:
1. In Play Console → **Setup** (left menu) → **App integrity** → **App signing**.
2. Find **App signing key certificate** → copy the **SHA-256 certificate fingerprint**.
3. Send me that fingerprint. I'll add it to the site's `assetlinks.json` alongside
   the existing one and redeploy (takes a minute). Then reinstall/reopen the app
   and it'll be full-screen.

(You can do steps 1–5 first and test everything else; the address bar is cosmetic
and won't block your testing. Just get me the fingerprint when you have it.)

## 7. What to check on your phone

- [ ] App opens **full-screen, no address bar** (after Section 6 fix)
- [ ] Add a photo (camera + gallery) and generate a result
- [ ] **Physical print checkout** works and looks normal (Stripe)
- [ ] **Compliance check:** on the credits paywall and the Membership screen you
      see the "not available for purchase in the app" note and **no buy buttons**
- [ ] Log in / create account works
- [ ] Back button and moving between screens behave normally

---

## Troubleshooting

- **App not showing in Play Store on the phone:** make sure the phone's Google
  account matches the tester email; wait 10–15 min after rollout; open the Join
  link again.
- **"You're not a tester" / no access:** re-open the Join web link and accept.
- **Address bar at the top:** that's Section 6 — send me the Play app-signing
  fingerprint.
- **Something looks broken that works on the website:** tell me what screen — since
  the app loads the live site, it's likely a real web bug I can fix and redeploy.
