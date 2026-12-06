# Copy edit as delivered: All American Greens - Selected Short-Form Ad Outlines (2026-12-06)

Doc: https://docs.google.com/document/d/1PB2phm317rVqOzadq9eU4AwIUsiODIa1o24gXBiXNUE/edit (`All American Greens - Selected Short-Form Ad Outlines`)

Model: Gemini 4 Neon (High) in Antigravity. 11 short-form ad scripts (~1,616 spoken words total): first 8 written by Dan below his outlines + 3 added by Dan at the bottom (`Ad 1` through `Ad 3`).

Dan's pre-edit directions:
- Add and standardize green-screen filming cues across all 11 scripts (virtual props, both left/right directions, POST actions) directly in the doc.
- Switch all CTA button wording (`Tap "Watch Now"` / `Tap "Take Quiz"`) to `"Tap the button below"` (preserving the specific payoff) directly in the doc, because these will run on Google Ads.
- Keep `"detoxing foot pads"` in Ad 1.
- Track-suggest softening any risky Google Ads claims across all 11 scripts (minimal word-level diffs, selling strength kept).
- Estimate finished runtime at Dan's normal speaking speed (198 to 222 wpm) and cut only if over 70 seconds. All 11 scripts already ran 33 to 52 seconds (123 to 171 words), so zero length cuts were needed.

Verification:
- Direct edits (45 text replacements + 28 green-screen cue insertions + 1 Heading 1 format on `Take The Detox Quiz`): verified via whole-doc before/after diff (`0` em dashes, `0` en dashes, `0` double periods, `0` remaining `Watch Now` / `Take Quiz` / `leech`).
- Tracked suggestions (33 suggestion cards covering 35 replacements in Google Docs Suggesting mode): verified via Google Docs API readback (`33` insertion IDs, `33` deletion IDs, `reject-all view == post-direct doc` is `True`, `33/33` present in accept-all view, `0` em/en dashes).

## Estimated finished lengths (all 11 scripts)

| # | Script | Before Words | After Words (Accept All) | Est. Finished Length (198 to 222 wpm) | Slow / Unedited (175 wpm) |
|---|---|---:|---:|---:|---:|
| 1 | Yes or Nope: 3 Viral Detox Hacks | 151 | 152 | 41 to 46 sec | 52 sec |
| 2 | Are Vegans Healthier Short Form | 136 | 136 | 37 to 41 sec | 47 sec |
| 3 | Can This Green Powder Fight Hunger? | 128 | 128 | 35 to 39 sec | 44 sec |
| 4 | Take The Detox Quiz | 153 | 148 | 40 to 45 sec | 51 sec |
| 5 | TOP 3 SUPERFOODS SHORT VERSION | 130 | 123 | 33 to 37 sec | 42 sec |
| 6 | 3 Toxin-Containing Foods You Should Avoid | 135 | 141 | 38 to 43 sec | 48 sec |
| 7 | Stop Eating Broccoli! Eat This Instead | 159 | 155 | 42 to 47 sec | 53 sec |
| 8 | Why 90% Of Americans Must Detox | 159 | 166 | 45 to 50 sec | 57 sec |
| 9 | Ad 1: 3 "Healthy" Green Foods That Don't Actually Detox You | 171 | 171 | 46 to 52 sec | 59 sec |
| 10 | Ad 2: The Bitter Leaf You Throw Away That Beats Bloating | 150 | 150 | 41 to 45 sec | 51 sec |
| 11 | Ad 3: Need All That Coffee Just To Make It Through The Afternoon? | 139 | 146 | 39 to 44 sec | 50 sec |

## Direct edits (typed straight in)

### Spoken fixes and CTA updates (35 replacements)
- **Ad 1:** `"They leech out"` -> `"They leach out"`; `"This one that actually works."` -> `"This one actually works."`; `"12 week study"` -> `"12-week study"`; missing period after `"improving your health"`; `"give the recipe"` -> `"give you the recipe"`; 2x `"Watch Now"` -> `"the button below"` (+ missing final period).
- **Ad 2:** missing period after `"easy, convenient, and delicious"`; 2x `"Watch Now"` -> `"the button below"` (+ missing period).
- **Ad 3:** `"twelve week study"` -> `"twelve-week study"`; missing period after `"But I’ve got the solution"`; 2x `"Watch Now"` -> `"the button below"`.
- **Ad 4:** formatted `"Take The Detox Quiz"` as Heading 1; `"Tap “Take Quiz” below to get started."` -> `"Tap the button below to take the quiz."`; `"Tap “Take Quiz” below now to get started."` -> `"Tap the button below to take the quiz now."`.
- **Ad 5:** `"helps to reduce appetite."` -> `"helps reduce appetite."`; 2x `"Watch Now"` -> `"the button below"`.
- **Ad 6:** `"toxin containing foods"` -> `"toxin-containing foods"` (outline + script); 2x `"Watch Now"` -> `"the button below"`.
- **Ad 7:** 2x `"Watch Now"` -> `"the button below"`.
- **Ad 8:** `"give the recipe"` -> `"give you the recipe"`; 2x `"Watch Now"` -> `"the button below"` (+ missing final period).
- **Ad 9:** 2x `"Watch Now"` -> `"the button below"`.
- **Ad 10:** `"six week study"` -> `"six-week study"`; 2x `"Watch Now"` -> `"the button below"`.
- **Ad 11:** `"Tap \"Take Quiz\" below to get started."` -> `"Tap the button below to take the quiz."`.

### Standardized green-screen filming cues (10 existing cues upgraded, 28 cues inserted)
- Standardized virtual green-screen tables/counters, explicit dual-perspective directions (`HIS RIGHT, CAMERA LEFT` / `HIS LEFT, CAMERA RIGHT`), gesture triggers, and `POST:` actions/study callouts across all 11 scripts.

## Tracked suggestions (33 suggestion cards, 35 locations, Suggesting mode)

| # | Ad | Before | Suggested | Reason |
|---|---|---|---|---|
| T01 | Ad 1 | along with the charcoal. | along with the toxins. | Clarity: charcoal binds nutrients alongside toxins |
| T02 | Ad 1 | more benzene toxins from their body | more of an air pollutant called benzene | Google Ads + VSL study accuracy |
| T03 | Ad 2 | easier to lose weight and get healthy. | easier to stay lean and feel healthier. | Google Ads softening (direct weight-loss claim) |
| T04 | Ad 2 | consuming all the superfoods | getting all the superfoods | Plain Dan voice ("getting" over "consuming") |
| T05 | Ads 2, 9, 10 (3 places) | below to get my superfood smoothie recipe. | below to get the full recipe. | Cuts triple back-to-back repeat of "my superfood smoothie recipe" |
| T06 | Ad 3 | can cause a big drop in appetite | helped noticeably curb appetite | Google Ads softening + study precision |
| T07 | Ad 3 | delicious and easy to consume. | delicious and easy to drink every day. | Plain Dan voice over clinical "consume" |
| T08 | Ad 4 | flush out the toxins, losing fat and getting healthy | clean out that buildup, staying lean and feeling healthier | Google Ads softening (detox -> fat-loss promise) |
| T09a | Ad 4 | a unique mix of toxins within your body, | your own mix of everyday buildup, | Linked with T09b: cuts doubled "unique"/"your body" + Google Ads softening |
| T09b | Ad 4 | plan to flush them out. | plan to clear it out. | Linked with T09a: singular agreement with "buildup" + Google Ads softening |
| T10 | Ad 4 | Once you take the quiz, I’ll show you | Inside, I’ll show you | Cuts back-to-back "Once you take" repeat |
| T11 | Ad 4 | for your individual body. You’ll get a full personalized detox plan, and a personalized smoothie recipe | for your body, along with your full personalized detox plan and a custom smoothie recipe | Cuts redundant "individual" and triple "personalized" while keeping every deliverable |
| T12 | Ad 5 | Not only does it detox your body, it also helps reduce appetite. | It supports your body’s natural detox, and it helps curb cravings too. | Google Ads softening + removes "Not only... also" pattern |
| T13 | Ad 5 | it’s a powerful detoxer that can flush benzene and other air pollutants out of your body. | they help your body clear benzene and other air pollutants. | Fixes plural agreement ("broccoli sprouts" -> "they") + Google Ads softening |
| T14 | Ad 5 | consuming these superfoods | getting these superfoods | Plain Dan voice ("getting" over "consuming") |
| T15 | Ad 6 | want to lose weight and get healthier. | want to feel leaner and healthier. | Google Ads softening in opening 0:00-0:05 hook (script body only) |
| T16 | Ad 6 | a leavening agent called aluminum phosphate that’s toxic for your body. | an aluminum-based ingredient called aluminum phosphate you don’t want building up in your body. | Google Ads softening + matches long-form Ad 2 plain wording |
| T17 | Ad 6 | a toxic endocrine disruptor that is terrible for your health. | a chemical from the can lining that has no business in your body. | Google Ads softening + strips clinical jargon ("endocrine disruptor") |
| T18 | Ad 6 | toxins that make you unhealthy. | chemicals that drag your health down. | Google Ads softening (absolute causation) |
| T19 | Ad 7 | detox superfoods in the world. | detox superfoods out there. | Google Ads claims rule (no unsubstantiated "in the world" superlative) |
| T20 | Ad 7 | flushes toxins out of your body. | supports your body’s natural detox. | Google Ads softening |
| T21 | Ad 7 | can massively reduce levels of benzene and other pollutants in your body. | helped people clear far more benzene and other air pollutants. | Google Ads softening + study accuracy + cuts repeated "in your body" |
| T22 | Ad 7 | and I guarantee you’ll love the taste. | and I promise you’ll love the taste. | Standing claims rule ("promise" over "guarantee") |
| T23 | Ad 8 | Over 90% of Americans | Nine out of ten Americans | Study accuracy + VSL alignment (CDC stat is 90.0% missing) |
| T24 | Ad 8 | cause toxin buildup inside your body, along with many other health problems. | leave your body missing the fiber and nutrients it needs to clear everyday buildup. | Google Ads softening + VSL fiber mechanism alignment |
| T25 | Ad 8 | you can flush those toxins out, | you’ll help your body clear that buildup out, | Google Ads softening + keeps "you’ll" certainty |
| T26 | Ad 9 | So if you want to flush toxins out of your body, | So if you want to support your body's natural daily detox, | Google Ads softening |
| T27 | Ad 10 | your liver and help flush toxins out. | healthy digestion and your body's natural detox. | Google Ads softening (organ/liver + flush toxins) |
| T28 | Ad 10 | gave them way more relief than placebo. | left them with noticeably less bloating than placebo. | Google Ads softening (matches Dan's 2026-12-03 ruling replacing "relief") |
| T29 | Ad 11 | once you flush them out, steady energy comes right back. | once you clear out that buildup, you'll feel your steady energy come back. | Google Ads softening while keeping certainty |
| T30 | Ad 11 | You need a personalized detox plan built just for you. | You need a plan built around you. | Cuts exact 7-word repeat with the next paragraph |
| T31 | Ad 11 | for your individual body, and you'll get a personalized smoothie recipe | for your body, plus a custom smoothie recipe | Cuts redundant "individual" and triple "personalized" |
| T32 | Ad 11 | that makes eating your superfoods delicious. | that makes eating your superfoods delicious. Tap the button below to take the quiz now. | Adds missing closing CTA line |

## Dan's rulings (read 2026-12-06, 0 pending suggestions remaining)

- **Direct edits (74 of 74 stood, 100%):** Every typo, hyphen, dropped word, missing period, `"Tap the button below"` CTA update, Heading 1 fix, and all 38 standardized green-screen filming cues stood untouched.
- **Tracked suggestions (33 cards / 35 locations):**
  - **Accepted as written (13 cards / 15 locations):** T01, T02, T03, T04, T05 (all 3 of 3 in Ads 2, 9, 10), T06, T07, T14, T15, T18, T23, T28, T32.
  - **Accepted with Dan's tweaks (2 cards):**
    - T08 (Ad 4): Accepted `"staying lean and feeling healthier"`, put `"toxin"` back in (`"Once you clean out the toxin buildup, staying lean and feeling healthier will be much easier."`).
    - T31 (Ad 11): Kept `"for your individual body"`, accepted `"plus a custom smoothie recipe"`.
  - **Rewritten by Dan (1 card + hook):** On Ad 9 (T26), Dan rewrote the hook (`"Here are the three worst ways to detox, and what you should do instead."`) and the pivot (`"The best way to detox is to eat these five green superfoods you’re seeing right now. But the problem is that those detox superfoods taste awful on their own."`).
  - **Rejected (17 cards):** T09a, T09b, T10, T11, T12, T13, T16, T17, T19, T20, T21, T22, T24, T25, T27, T29, T30.
- **Key calibration rules added (DON'T 18 and DON'T 19 in `/copy-edit` + `copy-polish-direct-edits` memory):**
  1. Google Ads softening targets direct weight/fat-loss promises, drug/treatment wording (`"cause a big drop in appetite"`, `"way more relief"`), and absolute `"make you unhealthy"` claims (all 7 accepted). It does NOT mean replacing core detox mechanism language (`"toxins"`, `"flush toxins out"`, `"detox your body"`, `"support your liver"`) with FDA supplement-label boilerplate (`"support your body's natural detox"`, `"everyday buildup"`) (10 of 10 rejected).
  2. Leave food-villain alarm lines (`"toxic for your body"`, `"toxic endocrine disruptor"`), conversational superlatives (`"one of the most powerful... in the world"`), and smoothie taste guarantees (`"I guarantee you'll love the taste"`) at full strength (4 of 4 rejected).
  3. On quiz ads, leave repeated personalization payoff phrases (`"personalized detox plan"`, `"built just for you"`, `"Once you take the quiz"`, `"for your individual body"`) alone (3 of 3 rejected + kept `"for your individual body"` on T31).
  4. Finalized scripts saved to `.claude/skills/dan-copywriting/examples/all-american-greens-short-ads-final-20261206.txt`.
