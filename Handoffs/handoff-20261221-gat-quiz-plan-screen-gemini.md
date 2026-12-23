# Great Again T quiz | Add the personalized plan screen

December 21, 2026. M6. **Antigravity, Gemini 4 Neon, High.** Dan starts this himself. Safe to run beside the warm-up campaign task: this one owns the quiz, that one owns the ads.

## Starter for Dan

> Start now on the M6. Name this chat "GAT Quiz Plan Screen". Read and execute /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261221-gat-quiz-plan-screen-gemini.md. Build the plan screen after question 4 and show me phone and desktop screenshots. Wait for my approval before it goes on the live quiz.

## Why

Six finished ads promise a plan from the quiz. Captions checked December 21 for L17 ("get your personalized plan right now"), L23 ("a personalized plan to boost your testosterone built just for you"), S11 ("a personalized plan built for you") and S21 ("get your individualized plan"). The setup notes record the same promise for L07 (an eating plan) and L20. The live quiz ignores the answers: after question 4 `gat.js` goes straight to the sales page. The ads and videos stay as they are. The quiz has to deliver the plan.

## Build

After the fourth answer, show one screen on the same page, then a button to the free video.

- Heading, then a short plan of 3 to 5 lines that changes with the answers, then one button to the sales page. No email step, no price, no product pitch, no fake loading or "analyzing" animation.
- Keep the four live questions and the Yes / No / Not Sure answers exactly as they are:
  1. Are you over 40 and want to lose belly fat and build muscle?
  2. If a few simple food swaps could naturally increase your T, would you try them?
  3. If there was a way to get your energy and drive back without spending more time in the gym, would that interest you?
  4. Would you like to learn the science-based ways to naturally boost your T?
- Each answer must visibly change the plan. Suggested mapping: Q1 sets the main focus, Q2 sets how many food swaps to start with, Q3 sets the weekly training line, Q4 sets what to watch for in the video. "Not Sure" gets its own sensible line. Write out the full answer-to-plan table in the receipt.
- L07 promises an eating plan, so every version includes at least one specific food swap.
- Source for the advice: Dan's own approved Great Again T scripts and ads only (whole eggs, steak, olive oil and the other swaps he names). Do not invent studies, numbers or results. Plain words, his voice, no em or en dashes. Title Capitalization on headings.
- Match the quiz's current design. Phone first at 390 px, then 1440 px.

## Technical notes

- Source: `.claude/skills/design-sales-page/reference/gat-letter/` (`build_live.py`, `live/gat.js`, `deploy_live.sh`). Working copy: `Media/research/gat-sales-page-contest-20261117/refine/`. Never hand-edit the live theme files.
- Compare the source with the live `gat.js` before changing anything. Other sessions have changed the checkout files since. Merge only the quiz change and keep a backup of the live file.
- Deploy goes through the M2, only the Great Again T files. Do not publish the whole theme.
- Keep `gat_quiz_start`, `gat_quiz_step`, `gat_quiz_finish`, the `gat_quiz_done` flag, and `campaignLink()` so ad tags survive to checkout. Add `gat_quiz_result_view` and `gat_quiz_result_click`. Send no answers to analytics.
- Do not touch the checkout, prices, sales page, Greens pages, or any ad.

## Check before showing Dan

All Yes, all No, all Not Sure and two mixed runs, on phone and desktop. The plans differ, Back and refresh behave, the button opens the sales page with the ad tags intact, no console errors.

## Finish

1. Show Dan screenshots of the phone and desktop screen plus the full plan wording. **Stop there for his approval.** He has not reviewed any wording.
2. After approval, deploy, then repeat the five runs on the live quiz.
3. Re-read campaign `24648468645`. Tell Dan the plan screen is live and list the ad IDs of the six paused ads (L07, L17, L20, L23, S11, S21). His approval of the screen is also the go-ahead to enable those six, with nothing else in the campaign changed. If the warm-up task has not added them yet, leave a note in its receipt instead of adding them here.
4. Receipt: `Docs/GAT_QUIZ_PLAN_SCREEN_RECEIPT_20261221.md`. Remove this file's line from OPEN in `Handoffs/README.md`. Finish with the two wrap-up boxes.
