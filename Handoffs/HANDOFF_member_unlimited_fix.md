# HANDOFF: Fix members being credit-blocked on image generation (+ admin unlimited)

**Date:** July 15, 2026
**Recommended model to execute:** Claude Sonnet 5, medium effort. This is a small, precisely-specified two-file change, but it touches the payment gate, so don't drop to Haiku. Fable/Opus is overkill.

## The bug

A paying monthly member with 0 device credits gets the "Unlock to reveal" paywall on their generated image, as if they were a free user. Members are supposed to generate without consuming credits.

## Root cause (already diagnosed — do not re-investigate)

The server-side gate is correct. `/api/generate-image` (server.js ~line 1746) runs `optionalAuth`, and the credit-consumption block (~line 1831) already skips members:

```js
if (deviceId && !isActiveMembership(req.user)) { ... locked = true ... }
```

The problem is the **frontend never tells the server who's asking**. `callGeminiImage()` in `index.html` (~line 7277) posts to `/api/generate-image` with only a `Content-Type` header — no `Authorization: Bearer` token. So `optionalAuth` never sets `req.user`, `isActiveMembership(undefined)` is `false`, and the member is treated as an anonymous device: credits get burned, and at 0 credits the image comes back `locked: true`.

Proof this is the pattern: the meal-analysis call (`/api/analyze-meal`, index.html ~line 7410) DOES send `...(auth.token ? { Authorization: \`Bearer ${auth.token}\` } : {})` and membership gating works there.

## Change 1 — send the auth token on image generation (the actual fix)

File: `index.html`, function `callGeminiImage` (~line 7277).

Change the headers of the `/api/generate-image` fetch from:

```js
headers: { 'Content-Type': 'application/json' },
```

to:

```js
headers: {
  'Content-Type': 'application/json',
  ...(auth.token ? { Authorization: `Bearer ${auth.token}` } : {}),
},
```

`auth` is the global auth state object defined at index.html ~line 3244 — it's used the same way in ~8 other fetches in this file; copy their exact idiom.

Also check `/api/check-photo` (index.html ~line 7104) and `/api/generate-prompt` (`callGeminiText`, ~line 7266): if either endpoint's server handler cares about membership, add the same header there for consistency. As of this writing they don't gate on credits, so this is optional consistency, not part of the bug.

## Change 2 — unlimited generations for the admin email

Requirement: `danroseconsulting@gmail.com` always generates free/unlimited, regardless of Stripe membership state.

File: `server.js`. There is already an env-driven admin list at ~line 2090:

```js
const ADMIN_EMAILS = (process.env.ADMIN_EMAILS || '') ...
```

Extend `isActiveMembership` (~line 2510) to treat admins as members. Add as the first check after the null guard:

```js
function isActiveMembership(userRow) {
  if (!userRow) return false;
  if (ADMIN_EMAILS.includes(String(userRow.email || '').toLowerCase())) return true;
  ...existing checks unchanged...
}
```

Because every membership-gated feature (image gen, meal analysis, trainer, nutritionist, sleep coach, counsel, coach brief) routes through `isActiveMembership`, this one line makes the admin account unlimited everywhere. The admin must be **logged in** on the device for this to apply — anonymous devices can't be recognized.

**Deploy prerequisite:** confirm the Railway env var `ADMIN_EMAILS` is set and includes `danroseconsulting@gmail.com` (it should already be, for the beta admin panel — verify in Railway dashboard → service → Variables). If it's unset, `ADMIN_EMAILS` is an empty array and the bypass silently does nothing.

## Explicitly OUT of scope (decided July 15)

- No 23-generations-per-month cap. Dan considered it and chose: **members stay unlimited** (matches the "unlimited transformations" pitch on the membership screen).
- No change to free users: they keep 3 lifetime free credits + paid packs.
- No change to server-side gating logic other than the admin bypass.

## Optional polish (do only if quick)

For a logged-in member, the credit counter still shows "✦ N free generations remaining" based on device credits, which is confusing. If desired: add `optionalAuth` to `GET /api/credits` (server.js ~line 5205), return `{ credits, member: isActiveMembership(req.user) }`, send the auth header from `fetchCreditsFromServer()` (index.html ~line 2221), and have `updateCreditDisplay()` hide the counter when `member` is true. Skip if it balloons.

## Verification

Local preview can't exercise membership easily (pgmem + Stripe), so verify on prod after deploy:

1. Commit and push to `main` — Railway auto-deploys absbyai.com (verify deploy finished in Railway dashboard).
2. Log in on absbyai.com as a member account (or the admin email) whose device has **0 credits** (check via `GET /api/credits?deviceId=...` or burn them down).
3. Run a transformation. Expect: image returned **unlocked** (no blur/paywall), and the device credit balance unchanged afterward.
4. Log out (anonymous device with 0 credits), generate again. Expect: still locked + paywall — free-user gating must not regress.
5. Admin check: log in as danroseconsulting@gmail.com with membership_status not active — generation should still come back unlocked.

## Commit

Per project convention: commit and push to `main` without asking (site has no users yet); `git pull --rebase` first.
