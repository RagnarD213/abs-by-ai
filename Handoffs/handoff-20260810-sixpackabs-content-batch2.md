# Handoff: SixPackABS.com AI-keyword content — batch 2

**Date:** 2026-08-10
**Project:** sixpackabs.com (WordPress.com) — **no change to the abs-by-ai repo or absbyai.com**
**Business goal this serves:** Marketing / free organic traffic → app adoption. This is the compounding counterpart to paid ads: a post that ranks keeps sending people after spend stops.

## Objective

Write and publish **five more blog posts** on sixpackabs.com covering the AI-transformation keyword families that batch 1 (2026-08-09) did not reach. Same template, same voice, same compliance treatment as batch 1 — this is a repeat of a proven, already-verified process, not a new design. Two posts publish immediately, three are scheduled to hold the 2–3/week cadence.

This is the second execution pass of `Handoffs/handoff-20260731-sixpackabs-ai-keyword-content.md`. **Read that doc for the settled voice, thresholds and math rules — do not re-derive them.** This doc covers only what is new for batch 2.

## Current State

Batch 1 shipped and was live-verified on 2026-08-09 (full record in `AI_COORDINATION.md` → "SixPackABS AI-keyword content pivot + abs calculator"). What exists today:

- **The calculator: `https://sixpackabs.com/abs-calculator/`** (page id 584). Self-contained HTML/CSS/JS, no dependencies. Navy tape method or a 5-option estimate picker → a calendar date for faint abs and for a clear six-pack, timeline bar, four stat tiles, share button, email capture, Abs By AI CTA. Result is **not** gated behind email. Verified against an independent Node re-derivation of the formulas across 9 input combinations.
- **Five posts**, all following the batch-1 template:

| slug | post id | status |
|---|---|---|
| `what-would-i-look-like-with-abs` | 591 | live |
| `body-fat-percentage-to-see-abs` | 592 | live |
| `ai-body-transformation-app` | 593 | scheduled 2026-08-11 |
| `abs-filter-vs-ai-transformation` | 594 | scheduled 2026-08-13 |
| `realistic-90-day-body-transformation` | 595 | scheduled 2026-08-15 |

- **"Abs Calculator" is in the site navigation**, so all 113 legacy posts link to it.
- **Conversion layer is live** (shipped 2026-07-31): homepage hero, inline + end-of-post CTAs via the `single` template, two email-capture forms, PostHog sitewide.
- Site facts: WordPress.com Atomic, **blog_id `253647467`**, theme `twentytwentyfive`, WP MCP access confirmed working.

## Key Decisions Already Made

Carried forward from batch 1 and the original handoff — **do not relitigate**:

- **Keep the 113 legacy informational posts.** The conversion layer changes, not the content.
- **The calculator result is never gated behind email.**
- **Label all AI-generated imagery** — batch 1 uses the exact string `AI-GENERATED EXAMPLE — not a real transformation`.
- **Images hotlink `absbyai.com/img/proof/*`**, they are not re-uploaded to the WP media library. Keeps the blog's proof images in sync with the product's own assets and sidesteps a base64 transcription-corruption class of bug hit on 2026-07-31.
- **One email list, on Resend.** Forms POST to `https://absbyai.com/api/subscribe` with `source: "sixpackabs"`. CORS is already confirmed (preflight 204, `access-control-allow-origin: *`).
- **No display ads** under ~50k views/month.
- **Every post carries a "not medical advice / talk to your doctor" line.**
- **Generic fitness content is explicitly out of scope.** If a post could appear on any fitness blog, it is the wrong post for this site right now.
- **Do not rewrite the `single` template to add in-body calculator links to legacy posts.** Deliberately skipped in batch 1: that template renders all 113 post pages, and a transcription slip there breaks every post on the site. The nav link already covers them. New posts carry contextual in-body links.

## Detailed Plan

### 1. The five posts

These are the keyword families listed in `handoff-20260731-sixpackabs-ai-keyword-content.md` step 1 that batch 1 did not cover. The handoff specifies each family gets 1–3 posts.

1. **"see yourself fit / muscular app" + "fitness goal visualization"** — the most direct product-intent query on the whole list; it describes literally what the app does. Angle: what a goal-visualization app is actually for (motivation and a concrete target, not a filter), and why seeing the outcome changes adherence.
2. **"before and after abs — real vs AI examples"** — high volume, and the honest-comparison angle is on-brand and hard for a generic fitness blog to write. **Compliance-sensitive: be explicit about which images are AI-generated and which are not. Do not present any AI image as a real transformation.**
3. **"how long does it take to get visible abs"** — this is the calculator's own query and currently has **no** post feeding it. Strongest internal-link target of the five; the post should hand off to the calculator rather than duplicating its math.
4. **"body fat percentage to see abs — women"** — batch 1 shipped only the men's version, and the original handoff explicitly calls for men/women variants. Reuse the settled thresholds (women 22% faint / 19% clear).
5. **A second post on the money query** — "what would I look like with a six pack" currently has exactly one post. Take a different angle from post 591 (e.g. the question behind the question: what people are actually trying to find out, and what an honest answer looks like).

**OPEN, and it is the executor's call:** verify these five against Google autocomplete / "People also ask" before writing, and swap one out if a clearly stronger sibling query surfaces. The handoff already sanctions autocomplete mining as sufficient at this competition level. Record any swap in `AI_COORDINATION.md`.

### 2. Post template (unchanged from batch 1 — match it exactly)

- The query answered directly in the **first 150 words**.
- Real numbers and honest expectations. 800–1,500 words. No listicle filler.
- One AI-generated example image, hotlinked from `absbyai.com/img/proof/*`, carrying the `AI-GENERATED EXAMPLE — not a real transformation` label.
- An internal link to `/abs-calculator/`.
- CTA to absbyai.com carrying `utm_campaign=post_<slug>` (match batch 1's UTM convention exactly, or the PostHog attribution splits).
- The "not medical advice / talk to your doctor" line.
- Voice: direct, honest, anti-hype. See memory `video-outline-style` and the five live batch-1 posts. **Read post 591 and 592 before writing** — matching the existing voice matters more than any style guidance in this doc.

### 3. Publish schedule

Two published immediately, three scheduled ~2 days apart to continue the 2–3/week cadence past batch 1's last scheduled post (2026-08-15). Suggested: 2026-08-18, 2026-08-20, 2026-08-22.

### 4. Internal linking

Add contextual in-body links between the new posts and the relevant batch-1 posts (the two body-fat posts should link to each other; "how long to get visible abs" should link to both). **Nav is already done — do not touch it.**

### 5. Verify

Non-negotiable, and batch 1 proved why (see Lessons below):

- Every published post returns **200** on its live URL.
- The AI-generated label appears the expected number of times in the **served HTML**, not the editor.
- The calculator link and the UTM'd CTA are present and correct in the served HTML.
- Zero encoded HTML entities where they shouldn't be.
- Render at 375×812 and desktop; no horizontal overflow.
- Batch-1 posts and the calculator page verified **byte-unchanged**.

### 6. Close out

- Update `AI_COORDINATION.md` with the result (posts, ids, schedule, anything swapped).
- Dashboard check-off per Rule 9 — a Key task for this handoff is being added per Rule 8. Check it off only when all five posts are published/scheduled and live-verified.

## Things to Avoid / Lessons Learned

The batch-1 session hit three real bugs, two of which only appear once WordPress has the content — **local testing alone would have shipped a broken page**:

- **WordPress silently encodes `&` inside a `wp:html` block.** Exactly one of three `&&` operators in the calculator's script was rewritten to `&#038;&#038;` and broke the whole script with a `SyntaxError`. The calculator now contains **zero `&` characters**. **If any future block needs JavaScript, avoid `&` entirely — do not assume it round-trips.** (Batch 2 is plain post content, so this should not arise — but it will the moment anyone adds an interactive element.)
- **HTML entities inside `<script>` are raw text.** `&mdash;` / `&middot;` written into JS string literals render **literally**. A `<script>` element's contents are not entity-decoded.
- **`hidden` does not hide** against a `display:flex` rule. Needs an explicit `[hidden]{display:none !important}`.
- **A pre-existing console `SyntaxError` exists on the site** and is NOT from this work — it reproduces on `/about-us/`, a page never touched. Do not chase it as a regression; it is worth a separate look someday.
- **The Drive/WP text export can be stale.** Verify structure against the live served page, and re-read after edits settle.
- **Do not touch the `single` template.** See Key Decisions.
- **Do not delete existing posts or pages** — outside the standing authorization.
- **Do not send email to the list** — outside the standing authorization.

## Relevant Files & Locations

- **Original handoff (voice, thresholds, math, settled decisions):** `Handoffs/handoff-20260731-sixpackabs-ai-keyword-content.md`
- **Conversion-layer handoff (CTAs, email capture, PostHog):** `Handoffs/handoff-20260731-sixpackabs-conversion-layer.md`
- **Batch-1 execution record:** `AI_COORDINATION.md` → "SixPackABS AI-keyword content pivot + abs calculator"
- **Standing authorization for this work:** `AGENTS.md` → "Standing authorization for SixPackAbs.com content and site changes"
- **Site:** `https://sixpackabs.com` — WordPress.com Atomic, blog_id `253647467`, theme `twentytwentyfive`
- **Calculator:** `https://sixpackabs.com/abs-calculator/` (page id 584)
- **Batch-1 posts:** ids 591–595
- **Images:** `https://absbyai.com/img/proof/*` (publicly served, hotlinked)
- **Email endpoint:** `https://absbyai.com/api/subscribe`, `source: "sixpackabs"`
- **Access:** WordPress.com MCP (`wpcom-mcp-content-authoring`), confirmed working
- **Dashboard:** `https://absbyai.com/dashboard`, `/api/todos`, `/api/task-checks`

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | **Claude Sonnet 5, standard thinking.** |
| **If Claude usage is high / approaching a limit** | **Still Claude Sonnet 5** — see the override below. Do not send this to Codex. |

**Task-type override:** this is brand-voice marketing copy, which is an always-Claude task type regardless of usage. Sonnet 5 is the right tier — Opus is not needed, because the template, voice, thresholds and compliance rules are all settled and proven by batch 1; this is execution against a known-good spec, not a judgment-heavy task. If the executor finds itself making genuinely new editorial decisions, that is a signal the scope drifted, not that a bigger model is needed.

## Starter Prompt for the Next Task

> Execute `Handoffs/handoff-20260810-sixpackabs-content-batch2.md` in the Abs By AI project. Goal: write and publish five more posts on sixpackabs.com covering the AI-transformation keyword families that batch 1 didn't reach — "see yourself fit/muscular app", "before and after abs (real vs AI)", "how long does it take to get visible abs", "body fat percentage to see abs (women)", and a second angle on "what would I look like with a six pack". Two publish now, three scheduled ~2 days apart starting 2026-08-18.
>
> First action: read the five live/scheduled batch-1 posts (ids 591–595 on blog_id 253647467) and match their voice, structure and compliance treatment exactly — that matters more than anything in the handoff doc. Then verify the five target queries against Google autocomplete / "People also ask" and swap one if a clearly stronger sibling surfaces.
>
> Template, thresholds, the no-email-gate decision, image hotlinking, AI labelling and the UTM convention are all settled — do not re-derive them. Verify every post on the served HTML (not the editor) before closing out, confirm batch-1 posts and the calculator page are byte-unchanged, then update `AI_COORDINATION.md` and check off the dashboard task per Rule 9.
