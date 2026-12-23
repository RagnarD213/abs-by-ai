# Abs By AI — Email Capture & Autoresponder Handoff (July 3, 2026)

## Executive Summary
Email **collection is built, deployed, and verified live on prod** (absbyai.com): when a visitor enters their email on the download screen, it's stored in our own repo AND synced into MailerLite's "Abs by AI Users" group automatically. **Sending is NOT set up** — there are **0 automations** in the MailerLite account, so subscribers currently just sit in the list and receive nothing. The single remaining task is building the 5-email welcome autoresponder in the MailerLite web UI (copy is written and ready) and authenticating the sending domain. The full strategy + all email copy lives in [`EMAIL_MARKETING_PLAN.md`](EMAIL_MARKETING_PLAN.md).

## Decision Context (why MailerLite)
Chosen for **best-tested deliverability at lowest cost under 10k subscribers**, with automations included free from day one (EmailTooltester 2026: ~94.4% avg deliverability, industry-leading sustained). Architecture principle: **we always own the raw list** (stored in our repo independent of MailerLite) and push to the ESP for sending — so switching providers later is trivial. Decided against ever selling the list; legitimate monetization is list-rental/sponsored-sends at scale only.

## Architecture (how email flows)
1. **Frontend** (`index.html`, `emailForm` submit handler ~line 2408): on submit, saves to `localStorage['absbyai_email']`, fires PostHog `email_subscribed`, and `POST`s `{email, deviceId}` to `/api/subscribe` — **fire-and-forget** so a network failure never blocks the user's path to the product screen. A consent line sits under the input ("We'll email you your image plus fitness tips and offers. Unsubscribe anytime.") — this is the legal basis for later promotional/affiliate sends.
2. **Backend** (`server.js`, `POST /api/subscribe`): validates email format, stores it in `subscribers-data.json` (persisted to the GitHub repo via contents API — **same pattern as credits-data.json**; repo must stay private, contains PII), then upserts to MailerLite via `POST https://connect.mailerlite.com/api/subscribers` with the group ID.
3. **Resilience:** entries are stored with `synced: true/false`. If MailerLite is unreachable or the key is missing, the email is still saved locally with `synced:false`, and a **boot-time re-sync** loop pushes all unsynced addresses to MailerLite on the next server start. Nothing is ever lost. (This is how the address captured before the env vars were set got healed automatically.)

## What's Done ✅ (pushed to main, live via Railway auto-deploy)
- **`POST /api/subscribe`** in `server.js` — validate + local store + MailerLite upsert, idempotent (skips re-push if already `synced`).
- **`subscribersStore` + `loadSubscribersStore()` / `persistSubscribersStore()`** — GitHub-JSON persistence (`subscribers-data.json`).
- **`pushToMailerLite(email)`** helper + boot-time re-sync loop (heals `synced:false` entries on startup).
- **Frontend wiring** — `/api/subscribe` call, PostHog `email_subscribed` event, consent line under the form.
- **Railway env vars SET** (via Railway CLI): `MAILERLITE_API_KEY`, `MAILERLITE_GROUP_ID`.
- **MailerLite group created** via API: "Abs by AI Users", ID `192011440348988551`.
- **Verified live end-to-end on prod:** real subscribe → address appears in group; boot re-sync healed a pre-config address. Test `@example.com` addresses were deleted from MailerLite afterward (fake addresses = bounce risk to a fresh sender). Group is clean (0 real subscribers so far — no real visitor has signed up yet).

## Key Commit
- `3ec2c83` — Add email capture: `/api/subscribe` stores locally + syncs to MailerLite (server.js + index.html + EMAIL_MARKETING_PLAN.md)

## What's NOT Done ❌ (priority order — all MailerLite web UI, cannot be done via API)
1. **Build the autoresponder automation.** This is the blocker — without it, collected emails receive nothing.
   - MailerLite → Automations → Create → trigger **"When subscriber joins a group" → Abs by AI Users**.
   - Steps, alternating: **Email 1** → delay **1 day** → **Email 2** → delay **2 days** → **Email 3** → delay **2 days** → **Email 4** → delay **2 days** → **Email 5**.
   - Paste subject / preview text / body for Emails 1–5 from [`EMAIL_MARKETING_PLAN.md`](EMAIL_MARKETING_PLAN.md) §4. Use a plain text-style template (better inboxing than heavy HTML).
   - Toggle the automation **On**.
2. **Authenticate the sending domain** — MailerLite → Settings → Domains → authenticate **absbyai.com** (add the DKIM/SPF DNS records it provides). **Do this before real sends** or emails risk spam. Set sender to a real replied-to mailbox (e.g. dan@absbyai.com).
3. **Final real test** — run a real personal email through the live flow on absbyai.com (generate → "Love it" → enter email); confirm the address lands in the group and Email 1 arrives in the **inbox, not spam**.
4. **Affiliate emails (later)** — Emails 6–8 are written in EMAIL_MARKETING_PLAN.md §5 with `[AFFILIATE_LINK]` placeholders + disclosure footer. Append them to the same automation only after being approved for affiliate programs (meal delivery, MacroFactor, supplements, Amazon Associates).
5. **Privacy policy** — add/update a page covering email collection (there's a `legal forms/` folder in the repo) before scaling promotional sends.

## Reference / Credentials
- **MailerLite group:** "Abs by AI Users", ID `192011440348988551`.
- **MailerLite API key:** stored as Railway var `MAILERLITE_API_KEY` (JWT). ⚠️ It was pasted in chat during setup — consider rotating it (MailerLite → Integrations → API) and re-running `railway variables --set`.
- **MailerLite account:** on a **14-day trial** as of 2026-07-03 — pick a plan before it lapses or sending pauses.
- **Local store file:** `subscribers-data.json` in repo `RagnarD213/abs-by-ai` (private).

## Railway CLI (deploys & env vars — now available to automate)
- CLI installed at `~/.npm-global/bin/railway` (v5.23.3). That dir is **not on PATH**, so prefix commands: `export PATH="$HOME/.npm-global/bin:$PATH"`.
- Dan completed `railway login` (browser OAuth) once; session persists in his home dir, so a session on this Mac can run Railway commands directly.
- Project `invigorating-liberation` (id `f44b4c7e-78af-4c82-8138-37b035088dbf`), env `production`, service `abs-by-ai` → absbyai.com. Already linked in the repo dir.
- Set vars: `railway variables --set "KEY=VALUE"` (auto-redeploys). List names: `railway variables --kv | cut -d= -f1`. Logs/status: `railway logs`, `railway status`.

## Testing Notes
- **Local server can't test MailerLite sync** — local boots with dummy keys and no `MAILERLITE_API_KEY`, so subscribes store locally only (logs "subscriber stored locally only"). Test the real sync path against **prod**: `curl -X POST https://absbyai.com/api/subscribe -H "Content-Type: application/json" -d '{"email":"...","deviceId":"..."}'`, then check MailerLite.
- **Always delete `@example.com` / fake test addresses from MailerLite after testing** — bounces hurt a new sender's reputation.
- `.claude/launch.json` has an `abs-by-ai` preview config (dummy keys, port 3000) for UI-only work.
