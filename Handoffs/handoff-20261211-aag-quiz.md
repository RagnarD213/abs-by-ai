# All American Greens • four-question quiz

**DONE 2026-12-23. Live, installed by Claude on Dan's instruction. Receipt: `Docs/AAG_QUIZ_PLAN_RECEIPT_20261223.md`. Do not install again.**

Dan approved this on December 11, 2026. Codex on M6, GPT-6.3 Astra, High effort. Work in `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. This is a Shopify quiz installation. No copywriting, ad changes or video work.

## Dan's instruction

> Okay I like these. Give me a handoff to replace existing All American Greens quiz with these four questions and remove the product image and any mention of All American Greens from the quiz page once we complete initial Google review. I feel like these are a little bit more of a compliance risk but essentially set this stuff up locally, have it ready to go, and then schedule this to be installed in the funnel in 10 days

## Release

Local preparation is complete. Earliest release is December 21, 2026 at 6:30 PM America/Chicago. Until then keep the public site and shared funnel source unchanged. The owner is the scheduled follow-up in Dan's original Codex thread. Do not start a second job or duplicate the schedule.

Verify initial Google Ads review for the relevant All American Greens quiz destination using the actual review status or Dan’s explicit confirmation. Time alone is insufficient. If still pending, leave the site unchanged and recheck daily. If rejected, conflicting, or inaccessible after trying available authorized routes, hold and report the exact blocker. On a Google verification or unusual activity prompt, stop and tell Dan. No account or ad changes.

After both conditions are met, install one public version for all visitors, including Google. Keep the destination visible to normal Google review. Use the normal review process for the updated page. No review-specific versions, redirects, delayed client swaps, or targeting by traffic source. Preserve SixPackAbs.com identity, owner, support, terms, privacy and other footer information.

## Exact questions and answers

### Question 1 of 4

Which of these would you most like to accomplish?

- Lose stubborn belly fat
- Have more energy throughout the day
- Look and feel younger
- All of the above

### Question 2 of 4

If there were 5 superfoods you could combine into one delicious smoothie to help you accomplish your goals, would you drink it every morning?

- Yes, absolutely
- Maybe, if it tastes good
- I'd like to learn more

### Question 3 of 4

What’s the biggest thing stopping you from eating more superfoods every day?

- I don't know which ones are best for me
- They're too expensive
- I don't have time to prepare them
- I hate the way they taste
- All of the above

### Question 4 of 4

Would you like to discover how I get all 5 superfoods into one delicious drink in just 7 seconds, without even using a blender?

- Absolutely! Show me how
- I'm skeptical, but I'd like to see it
- Tell me more

## Staged files on M6

- Source patch at `/Users/danrrose/Projects/Codex/2026-12-11/greens-quiz/quiz.patch`. Run `git apply --check` on that file against current sources before applying. It passed against December 11 sources. If later changes overlap, integrate only this quiz change without overwriting other work.
- Local interactive preview at `/Users/danrrose/Projects/Codex/2026-12-11/greens-quiz/quiz.html`. Uses the existing preview styles and local sales page. The header and navigation are from the saved preview. The quiz test uses no live tracking.
- Tested the staged JavaScript in isolation with simulated page controls. All 180 answer combinations lead to the same sales presentation. The preview text has no product card or product name. This was a text and logic check only. Visual and production checks remain.

## Installation and verification

1. Recheck project rules, Git status and AI_COORDINATION.md. Keep both Macs free of heavy work. Zero edit or render slots. No M2, external drives, video work, installs, builds, media processing, Mac browser automation or parallel jobs. Use hosted tools and brief text operations on M6. Preserve unrelated local changes.
2. Apply the staged change to `scripts/greens-funnel/build_live.py`, `scripts/greens-funnel/live/aag.js` and `scripts/greens-funnel/live/pages.json`. Keep the approved prototype intact. The first screen needs four pre-rendered answers. JavaScript must use 4, 3, 5 and 3 answers in order. The old single shared answer list truncated them.
3. Use the current live Shopify quiz template and script as comparison points. Apply just the corresponding quiz sections to the generated quiz template and script using scoped text updates. Preserve current live video, links, analytics and any later unrelated updates. Back up the affected live files and quiz page fields before writing. Use authorized Shopify access from M6 or hosted tools. Do not run deploy_live.sh, the all-page setup script, or a full theme push.
4. Keep the existing handle and template. Remove the entire featured product section, including tub image, alt text, name, flavor and caption. Set the quiz page title to "Quiz" and remove any product-name references from quiz-only metadata or accessibility text. Keep the sales page, payment, upsells, other funnels and ad settings untouched. Preserve the tracking parameters and existing quiz events. Do not collect answer values in analytics.
5. Check phone first at 390px, then desktop at 1440px via hosted preview where available. Verify all text and buttons, Back, progress, initial HTML, title and absence of the product card. Every final answer must go to https://shop.sixpackabs.com/pages/greens from https://shop.sixpackabs.com/pages/greens-quiz. Check the actual live result including page source, loaded script, mobile wrapping and tracking. If installation breaks the quiz, restore only the changed files and fields from backup and verify recovery.
6. Follow project delivery rules for only this task’s files at release. Do not include unrelated edits. If access or resource limits block release, leave the live site intact and report exactly what remains. On verified completion, remove only this OPEN listing from Handoffs/README.md, stop the scheduled follow-up and give Dan the live link and checks.
