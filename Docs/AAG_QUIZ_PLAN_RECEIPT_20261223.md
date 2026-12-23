# All American Greens: four-question quiz and detox plan under the sales video

**Status: LIVE since 2026-12-23 23:22 UTC (5:22 PM Central) on theme `196663869762`.** Dan, 2026-12-23: "Let's go with version 1. Their goal, that's approved. Go ahead and install version 1."
Closes `Handoffs/handoff-20261211-aag-quiz.md`. The Codex follow-up "Install approved Greens quiz" was already PAUSED and has nothing left to do.

## What is live

- `/pages/greens-quiz`: the four questions Dan approved December 11 (4, 3, 5 and 3 answers). No product picture or product name; page title is "Quiz".
- `/pages/greens`: visitors who took the quiz see a short plan section directly under the video. Everyone else sees the page as before. Once the offer opens, the plan moves below the offer.
- Version 1: question 1 (goal) sets the headline and two points, question 3 (obstacle) one point, question 2 one point, question 4 the line above "Back To The Video". The opening sentence repeats answers 1, 2 and 3.
- Dan's rules for it: never name the five superfoods, no smoothie recipe, short on the phone, a picture beside every point, never a page between the quiz and the video.
- "Superfood #1 to #4" follows the spoken order in the R12 video. If the video is recut in another order, change `num` in the PLAN data in `aag.js`.
- Version 2 (obstacle) is still in the script: change `PLAN_MODE` from `goal` to `obstacle` in `scripts/greens-funnel/live/aag.js`.
- Events: `aag_plan_view`, `aag_plan_video_click`. Answers stay in the browser tab and are never sent.

## Install

- Google review: the enabled quiz ad `835396435888` (Greens S04) read APPROVED / REVIEWED on every line just before the install.
- Live files re-read right before the push and unchanged. Pushed 22 files: 20 pictures `aag-plan-*.jpg`, then `assets/aag.js` and `templates/page.aag-quiz.liquid`. All 22 read back identical. Page 172150882626 title changed from "All American Greens Quiz" to "Quiz".
- **Rollback:** previous versions are on the M2 in `~/aagplan_20261223/live-backup-before-install/`. Push back `assets/aag.js` and `templates/page.aag-quiz.liquid`, and restore the page title. The pictures can stay.
- Source: `scripts/greens-funnel/build_live.py`, `live/aag.js`, `live/pages.json`, `live/plan/`. A full rebuild in a test folder gave the live `aag.js`, quiz and sales templates, first-screen CSS and all 20 pictures byte for byte. The layout still differs by its share-preview tags, as before (see `GAT_QUIZ_PLAN_SCREEN_RECEIPT_20261221.md`).

## Tested

- Preview theme `197756453186` first, then the live pages: quiz to video on an upright phone, a sideways phone and a computer, with Back and a refresh. Ad tags kept, film plays with sound, "Back To The Video" works, no page errors.
- All 20 goal and obstacle pairs on the live page at 390 wide: 20 different plans, 4 of 4 pictures, nothing too wide, 868 to 946 px tall. All 180 answer combinations checked in the wording test.
- No section without the quiz. Offer open: video, research line, offer, plan.
- Chrome only. **Not done: a real iPhone, an order.** On a 390x664 screen the last answer to question 3 ends 43 px below the first screen.

## Open

- Ads S04 and S11 also promise a smoothie recipe. Dan wants no recipe on the page.
