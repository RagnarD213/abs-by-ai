AD
# Great Again T | Warm-up campaign: get all 18 finished ads in and reviewed

December 21, 2026. M6. **Antigravity, Gemini 4 Neon, High.** Dan starts this himself. It replaces the start instruction in `handoff-20261219-gat-finished-ads.md` (written for Codex, never run). That file stays the reference for the inventory and links.

## Starter for Dan

> Start now on the M6. Name this chat "GAT Warm-Up Campaign". Read and execute /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261221-gat-warmup-campaign-gemini.md. Add the ten missing Great Again T ads to the existing $5/day campaign. Turn on the four that are ready and leave the six quiz-plan ads paused. Do not touch the Greens campaign or any budget.

## Goal

By January, every finished Great Again T ad has been through Google review and the campaign has some delivery history. This is the warm-up. It is not the January scale-up.

**The warm-up campaign already exists and is running.** Use it. Do not create a second one: the same videos would split a tiny budget and restart learning.

| Setting | Value (read live December 21, 5:15 PM Central) |
|---|---|
| Account | `3427170837` |
| Campaign | `24648468645`, `[GAT] [DGEN] [PURCHASE] MU 35-65+ \| US excl Naperville \| DR VSL Competitors`, ENABLED |
| Budget | $5/day total, shared by both ad groups. Do not change it. |
| Vertical ads | Ad group `211419118308`, YouTube Shorts only |
| Horizontal ads | Ad group `211419119268`, YouTube In-Stream only |
| Purchase goal | Custom goal `6460640403`, action `7907328453` Great Again T Purchase |
| Delivery so far | Dec 19 and 20: 954 impressions, 28 clicks, $10.20, **0 purchases**. The 4 conversions on Dec 19 are "YouTube follow-on views" (action `7717762944`), not sales. Never report them as sales. |
| Ads in it | 8. Two APPROVED (L04, L05). Six APPROVED_LIMITED, topic UNAPPROVED_SUBSTANCES (L01, L02, S01, S02, S03, S04). |

## The ten to add

Exact links and tracking tags for each are in the December 19 file under "Entry links for the ten missing placements".

**Add and enable these four:**

| Ad | YouTube ID | Group | Goes to |
|---|---|---|---|
| L22 The Scene, The Rewind, The Explanation | `gOEPpw2CI5I` | In-Stream | Quiz |
| L30 3 Roots Men Have Used For Centuries | `oeesmYgOzqA` | In-Stream | Sales page |
| S05 3 Swaps, 10 Seconds | `8AAo_Kjr0ZA` | Shorts | Quiz |
| S13 How To Keep Your Gut After 40 | `N36HQt874qM` | Shorts | Sales page |

**Add these six PAUSED.** The December 19 audit found that each one promises the viewer a personal result or plan from the quiz. The live quiz (`gat.js`) asks four questions and then opens the sales page with no result. They stay paused until the plan screen is live (`handoff-20261221-gat-quiz-plan-screen-gemini.md`, a separate task that turns them on after Dan approves it).

| Ad | YouTube ID | Group |
|---|---|---|
| L07 Your Low-Fat Diet Is Lowering Your Testosterone | `L9cTsS4Pw8Y` | In-Stream |
| L17 Fix This Hormone | `FKqp3dn4ZnU` | In-Stream |
| L20 Men Over 40: Fight Aging And Lose Your Belly Fat | `_pd1V3eEwc8` | In-Stream |
| L23 The Frog Study | `YbgfXjzXO1s` | In-Stream |
| S11 3 Male Health Warning Signs | `YinvfN_xFFE` | Shorts |
| S21 The Frog Study In 45 Seconds | `V5attF4ZvVo` | Shorts |

## How to do it

1. Read `AGENTS.md`, `Docs/rules/ads.md` and the December 19 handoff. Re-query the campaign and all its ads first, including paused and recently removed ones. Match on YouTube ID so nothing goes in twice.
2. `scripts/ads/api/dgen-aag-add-ad.js` is the working pattern, but its campaign, ad groups and page are hard-coded to **Greens**. Never run it for these ads. Copy it to `scripts/ads/api/dgen-gat-add-ad.js` with the Great Again T campaign, groups and links above, plus a `status` field (ENABLED or PAUSED). Keep its dry run, lint and read-back.
3. Reuse from the live Great Again T ads: business name `SixPackAbs.com`, logo asset `449578767152`, call-to-action asset `450017206626`.
4. Ad text: 5 headlines (40 characters or less), 3 long headlines and 3 descriptions (90 or less). Follow the plain style already live, for example "Food Choices With Daniel Rose", "Great Again T Product Overview", "The product page lists the available purchase options and pricing." Change only the lines that name the topic. No testosterone, hormone, belly fat, muscle, sex, ageing or medical wording in ad text, even when the video title has it. No em or en dashes. Must pass `scripts/ads/ytads/lint.js` with `{ tame: true }`. The old text in the draft JSON files is reference only.
5. Before each ad: the video is still Unlisted, HD, the right shape, and carries Dan's approved thumbnail. The link opens on phone and desktop and keeps its tags. Never click a live ad. Do not upload any video again.
6. Dry run, then apply, one ad at a time. If one fails, record why and carry on with the rest. If a call times out, re-query before retrying.
7. Read back every ad: ID, YouTube ID, group, link, status, policy result. Then run `node scripts/ads/api/client.js policy 24648468645`.

## The six limited ads

Google's note is about the ingredient name "Tongkat Ali" on the sales page. The two ads that open the quiz page were approved without a limit. Report the current policy evidence and what the limit is doing to delivery. Do not remove or hide the ingredient, repoint the limited ads at the quiz to get around the limit, file an appeal, or edit the site.

## Limits

- No budget, bid, audience, goal, placement or campaign status changes. No new campaign. Nothing in the Greens campaign `24652323751`.
- The profitability model suggests a $60 first look and a hard stop at $200 of ad spend or 10 paying customers. At $5/day the first look falls around January 1. Report spend against those numbers. Do not pause anything yourself.
- Never post these videos on an organic channel.

## Done means

- 18 unique videos in the campaign: 10 In-Stream, 8 Shorts. 12 enabled, 6 paused. Any exception named with its reason.
- Receipt at `Docs/GAT_WARMUP_CAMPAIGN_RECEIPT_20261221.md` with one row per ad: ID, status, policy result.
- "In review" reported as in review, never as approved.
- Remove this file's line from the OPEN section of `Handoffs/README.md`.
- Finish in chat with the two wrap-up boxes and the [campaign link](https://ads.google.com/aw/ads?campaignId=24648468645).
