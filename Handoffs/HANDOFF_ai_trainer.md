# Abs By AI — AI Trainer + Membership Handoff (July 7, 2026)

## Executive Summary
Planning is **complete**; **nothing is built yet**. This is the design spec for the next major feature: an **AI personal trainer** (60-second intake → personalized 4-week program → interactive workout view) plus a **pivot to a single monthly membership** ($9.99/mo or $59.99/yr) that gates all premium features. Existing one-off credit purchases stay for the photo lead magnet but convert to membership value at $1/credit. Build order and all product decisions are locked below — a fresh session can start coding from the top of the "Build Order" section.

## The Business Model Pivot (decided in planning)
The site moves from **pay-per-generation credits** to a **single membership** that unlocks everything (transformations, meal tracker, AI trainer).

- **Price:** **$9.99/mo** and **$59.99/yr** (annual ≈ $5/mo equivalent, the anti-churn lever). Sits just under the Fitbod/FitnessAI cluster — impulse-level for a brand with zero reviews yet.
- **Access model — freemium taste + paywall, NOT a card-required trial:**
  - Free photo transformation stays free forever (it's the lead magnet / email capture / viral loop — gating it strangles the funnel).
  - Trainer **intake is free for everyone** (answering 8 personal questions is invested effort → sunk cost). The program **actually generates for real**.
  - **Preview paywall:** results page shows the personalized "why this works for you" paragraph + 4-week structure at a glance + **Day 1 fully unlocked (free workout)**. Weeks beyond that are visible-but-locked. Paywall copy sits right there.
  - Meal tracker: free users get a taste (~3 analyses); members unlimited.
  - **7-day money-back guarantee** replaces a trial — same "risk-free" feeling, none of the funnel damage, no trial-state code.
- **Credit conversion (must-have so early buyers aren't punished):** existing credits convert at **$1 each** toward membership when a holder subscribes. Implement as a Stripe customer balance credit (or coupon) at subscribe time. UI shows "Your N credits = $N off."
- **Credit packs:** the **$4.99 Starter Pack survives as a decoy** (serves photo-only buyers, makes membership look like the obvious deal). Consider retiring the $14.99 Power Pack. Existing packs live in `CREDIT_PACKS` (server.js ~line 84).
- Trade-off acknowledged: freemium converts a lower % than card-up-front trials, but with current traffic, maximizing funnel volume beats conversion-per-visitor. A/B a trial later once volume exists.

## The Intake (the "interview")
Goal: deep-enough context to design a real program, short enough that people finish. **~8 tap-through screens, one question per screen, progress bar, target < 60 seconds.** Minimize free-typing; use tap options with an optional "add detail" field only where it matters (injuries).

Questions to capture:
1. **Primary goal** (lose fat / build muscle / get abs-visible / general fitness / recomp)
2. **Training location + equipment** (home no equipment / home some dumbbells / full gym) — drives the exercise whitelist filter
3. **Days per week** (2 / 3 / 4 / 5+)
4. **Session length** (20 / 30 / 45 / 60 min)
5. **Experience level** (never trained / on-and-off / consistent lifter)
6. **Injuries / limitations** — tap chips (knees, lower back, shoulders, wrists, none) **+ optional free-text** "anything else we should know"
7. **Body basics** (age range, height, weight, sex) — for load/volume defaults, kept light
8. **"What made you quit before?"** (no time / got bored / didn't see results / got hurt / never started) — used in the personalized paragraph + program framing

**Photo tie-in (decided: use both photos, with consent):**
- With an explicit consent toggle, Claude **vision reads their BEFORE photo** for starting-point context (rough build/starting fitness) that informs the program.
- The program is **framed as the path to their generated AFTER image** ("here's how you get to that photo"). This emotional hook is unique to Abs by AI — no other trainer app has the user's future-self image.

## The Output (the program)
Claude generates a **structured JSON 4-week block** — never free-form prose for the workout itself (must be renderable + trackable). Suggested shape:
```
{
  whyThisWorks: "personalized paragraph referencing their answers, injuries, photo, and quit-reason",
  weeks: [ { week: 1, days: [
    { day: 1, focus: "Full body + abs", warmup:[...],
      main: [ { exerciseId, sets, reps, restSec, cues:"one-liner", commonMistake:"...", swapId } ],
      absFinisher: [...] }
  ] } ]
}
```
- **Exercises constrained to a fixed whitelist (~60 moves)** so nothing is hallucinated. Whitelist entries are filtered by the user's available equipment. Each entry has: `id`, `name`, `equipment`, `curated YouTube URL`, cached `detail sheet` (setup / execution / common mistakes), and default `swapId`.
- Every exercise carries a **pre-baked swap** (one tap to substitute — e.g. knee pain → swap the movement).
- Opens with the **"why this works for you"** paragraph (personalized, references their actual intake answers).

**Exercise form learning (decided): text cues + Claude-curated YouTube links.** Claude writes the cues and detail sheets; each whitelisted exercise maps to **one hand-picked YouTube video** (curated by Claude, ~a weekend of work — see Build Order step 4). NOT raw YouTube search links, NOT text-only.

## Program UX (decided: interactive workout view)
- New **"My Program"** tab in the member hub (member hub already exists — see commit `3416396` "Add accounts + member hub").
- **Day view:** warm-up → main work → ab finisher, with **tap-to-check-off sets**, **one-tap exercise swap**, and **exercise detail sheets** (video + cues + common mistakes).
- **Free vs member gating:** free users see intake + preview + **Day 1**; members get the full 4-week block.
- **Week-4 check-in = the retention loop:** at end of block, a short check-in ("too easy / just right / too hard", what got skipped) **regenerates the next block using completion data**. This is the habit engine, not a nice-to-have.
- Optional later: **workout-day push notifications** (push infra already exists — `/api/push/*` in server.js).

## Build Order (start here — each gates the next)
1. **Membership infrastructure** — Stripe **subscription** products ($9.99/mo, $59.99/yr) alongside existing one-off products; member state on the user record; **credit → membership conversion at $1/credit**; paywall UI component. *Everything else gates on member state, so build this first.* Reuse the existing Stripe webhook (`/api/stripe/webhook` server.js line 19) and auth/account system (commit `3416396`, `/api/auth/*`, `/api/account/*`).
2. **Intake flow + program generation endpoint + preview/paywall page** — tap-through UI, `POST /api/generate-program` (structured JSON output, whitelist-constrained, optional before-photo vision), results page with Day 1 unlocked + locked weeks + paywall.
3. **Interactive workout view** — "My Program" tab, set check-off, swaps, detail sheets. Persist progress (follow the meal-log / GitHub-JSON or DB pattern already in the repo).
4. **Exercise library curation** — build the ~60-move whitelist: name, equipment tag, hand-picked YouTube URL, detail sheet, default swap. This is content work (~a weekend).
5. **Week-4 check-in loop + workout-day push notifications** — regeneration endpoint using completion data; reuse `/api/push/*`.

## Codebase Anchors (what to reuse)
- **Stripe:** webhook `server.js:19`, credit checkout `/api/stripe/create-credits-checkout` (~2002), product checkout `/api/stripe/create-checkout` (~2172), `CREDIT_PACKS` (~84), `session-status` (~2042).
- **Credits store:** `creditsStore` pattern (~1658), `getCredits`/`fulfillCreditsSession` (~1694–1713), gating example in `/api/generate-image` (~1570).
- **Auth / accounts / member hub:** commit `3416396`; `/api/auth/signup|login|logout|me` (~1857–1920), `/api/account/transformation` (~1925), `/api/meals` (~1951), `requireAuth` middleware. Postgres/pgmem via `db.js` — see [[accounts-member-hub]] memory.
- **Meal analysis pattern** (structured JSON output via raw fetch, no SDK) — `/api/analyze-meal` (~1408) is the template for `/api/generate-program`.
- **Push:** `/api/push/*` (~918–1103). **Front end:** single-page `index.html` (3600 lines) + member hub.

## Testing Notes (same as macro tracker)
- **Local Anthropic key is invalid** — test Claude endpoints on **prod** (Railway auto-deploys from main) or with a real key. Local boots with dummy keys for UI work: `PORT=3456 ANTHROPIC_API_KEY=dummy GEMINI_API_KEY=dummy node server.js`. `.claude/launch.json` has an `abs-by-ai` preview config.
- **Deploy:** push to `main` → Railway auto-deploys absbyai.com. See [[railway-deploy-workflow]]. Auto-commit+push is authorized (no users yet) — see [[auto-commit-push]].

## Model Decisions (to confirm at build time)
- **Program generation:** a frontier reasoning model (Sonnet/Opus-class) with **structured JSON output** — program design rewards reasoning quality more than meal-photo estimation did. Confirm against the `/api/analyze-meal` structured-output approach. Vision-capable model needed for the before-photo read.
- Keep the exercise whitelist authoritative in code — the model **selects and sequences** from it, it does not invent exercises.

## Marketing Angle (keep honest)
- The hook is the **future-self image as the destination** — "We built the plan to get you to that photo." No other trainer app has it.
- Sell the **personalized paywall moment**, not a trial: the plan already exists with their name/injuries/goal on it, Day 1 is free — pay to keep going.
- "Personalized by AI to your body, goals, and injuries" is TRUE as built. Never imply a proprietary model; the pipeline (intake → constrained generation → curated library) is the proprietary part.
