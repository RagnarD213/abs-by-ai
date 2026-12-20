# Video editing — MASTER LIST

**Release dates (Dan approved 2026-10-28):** dated phases in `Docs/LONGFORM_RELEASE_CALENDAR.md` and `Docs/SHORTS_RELEASE_CALENDAR.md`. No kitchen footage before Thanksgiving or in the January blitz (Dec 26 to Jan 31); kitchen Shorts not yet edited wait for February. Dates in the rows below follow that plan where they were updated on 2026-10-28.

**The one list of every video-editing job still owed.** Built 2026-09-16 by checking every raw roll (full transcripts of the
8/28 and 7/8 talking rolls), the script docs, Upwork (Muhammad, Zeeshan, Waleed), the Codex trial and every ad/content folder.
Pinnable page with copy buttons (a 2026-09-16 snapshot; this file is the live status): https://claude.ai/artifact/1r1T8Znf96XH24zHZhybHs
Every job has its own handoff doc in this folder with **two starter prompts, one for Claude and one for Codex.** You choose the order.

**Gemini is a permanent editor (Dan, 2026-12-03).** Every job also carries a Gemini starter prompt (`gemini` in `jobs.json`, Gemini 4 Neon High in the Antigravity app; Dan starts it himself). The page has three copy buttons per job: Codex, Claude, Gemini.
**On Hold (Dan, 2026-12-03):** jobs Dan is keeping but not planning to edit carry `hold` in `jobs.json` (`hold` or `srm`) and show only under the page's **On Hold** and **SRM Portfolio** buttons. The overnight queue never launches them. Held: the SRM portfolio re-edits (SP-01 to SP-08), the cancelled 8/28 Abs By AI ads (RA-02, RA-03, RA-08, RA-10, RA-11) and VSL 2 (WV-02), and every open ad vertical and square (AV/AS). Move one back with `python3 scripts/edit-queue/queue.py hold <ID> --to off`.

**Firing a job:** open its doc, copy the Claude or Codex starter prompt into a fresh session. **Max two video builds on the
machine at once.** The session claims the row and moves it along; the pinned page updates live.
Every doc starts by reading `00-RULES.md`.

Status key: **READY** fire any time · **NEEDS DAN** a call from you first (listed below) · **BLOCKED** waits on the named
thing · **IN PROGRESS → DELIVERED → FINALIZED (you said so) → UPLOADED (set up by /ad-setup or /video-setup)**, set with `scripts/edit-queue/queue.py`, which also keeps `jobs.json` and your pinned page in step.
Size: **S** ≈ one short build · **M** ≈ one full-length ad build · **L** ≈ a long-form (may need two sessions).

Replaces `Handoffs/handoff-20260913-ad-variants-master-queue.md` (jobs J1–J18) and `handoff-20260915-ads-6-14-variants.md`.

---

## Your calls (these unblock jobs)

| job | the decision |
|---|---|
| RA-17 GAT L01 | [Unlisted HD upload with approved revised X2](https://youtu.be/Au-OZ0cgJrw). Choose the Great Again T campaign account and daily budget for paid placement. |
| AS-01 | A square for **Zeeshan's** Ad 1, when Muhammad's Ad 1 square is already live. Still wanted? |

---

## LIST 1 — Raw footage only: needs a first cut

### 1A · Ads (16 short-form ads, 8/28 shoot)
Deliverable: 9:16 master ≤0:59 + 16:9 from the same edit. The square comes after approval, as a List 3 job.

| job | ad | roll | status | size |
|---|---|---|---|---|
| [RA-01](RA-01-ai-trick-that-got-me-abs.md) | The AI Trick That Got Me Abs | C1663 | UPLOADED | S |
| [RA-04](RA-04-top-3-tips-for-getting-abs.md) | Top 3 Tips For Getting Abs | C1664 | UPLOADED | S |
| [RA-05](RA-05-how-ai-can-get-you-real-six-pack-abs.md) | How AI Can Get You REAL Six Pack Abs | C1664 | UPLOADED | S |
| [RA-06](RA-06-whats-the-best-ab-exercise.md) | What's The Best Ab Exercise? | C1664 | UPLOADED | S |
| [RA-07](RA-07-fire-your-trainer.md) | Fire Your Trainer! | C1664 | UPLOADED | S |
| [RA-09](RA-09-do-you-think-ai-is-changing-the-world.md) | Do You Think AI Is Changing The World? | C1666 | UPLOADED | S |
| [RA-12](RA-12-first-step-to-getting-abs-isnt-a-workout.md) | The First Step To Getting Abs Isn't A Workout | C1667 | UPLOADED | S |
| [RA-13](RA-13-why-do-most-guys-never-get-abs.md) | Why Do Most Guys Never Get Abs? | C1667 | UPLOADED | S |
| [RA-14](RA-14-cheat-code-for-six-pack-abs.md) | The Cheat Code For Six Pack Abs | C1667 | UPLOADED | S |
| [RA-15](RA-15-never-pay-a-nutritionist-again.md) | Never Pay A Nutritionist Again | C1668 | UPLOADED | S |
| [RA-16](RA-16-ai-took-my-job.md) | AI Took My Job | C1668 | UPLOADED | S |

### 1B · Organic: dedicated shorts filmed as shorts (25, 8/28 shoot, vertical)

**Talking shorts**

| job | short | roll | status | size |
|---|---|---|---|---|
| [DS-01](DS-01-top-5-ab-exercises.md) | Top 5 Ab Exercises | C1654 | FINALIZED | S |
| [DS-02](DS-02-how-getting-abs-looksmaxxes-your-face.md) | How Getting Abs Looksmaxxes Your Face | C1654 | UPLOADED | S |
| [DS-03](DS-03-3-most-important-supplements-for-men.md) | The 3 Most Important Supplements For Men | C1655 | FINALIZED | S |
| [DS-04](DS-04-only-ab-exercise-that-shrinks-belly-fat.md) | The Only Ab Exercise That Shrinks Your Belly Fat | C1656 | UPLOADED | S |
| [DS-05](DS-05-abs-beat-being-a-fat-millionaire.md) | Why Having Abs Beats Being A Fat Millionaire | C1657 | UPLOADED | S |
| [DS-06](DS-06-what-every-body-fat-percentage-looks-like.md) | What Every Body Fat Percentage Looks Like | C1657 | FINALIZED | S |
| [DS-07](DS-07-top-3-ways-to-use-ai-to-get-abs.md) | Top 3 Ways To Use AI To Get Abs | C1657 + C1658 | FINALIZED | S |
| [DS-08](DS-08-i-was-200-pounds-at-38.md) | I Was 200 Pounds At 38 | C1658 | UPLOADED | S |
| [DS-09](DS-09-how-to-make-time-to-work-out.md) | How To Make Time To Work Out | C1659 | UPLOADED | S |
| [DS-10](DS-10-3-unexpected-ways-zepbound-helped-me.md) | 3 Unexpected Ways Zepbound Helped Me | C1660 | FINALIZED | S |
| [DS-11](DS-11-why-you-must-weigh-yourself-daily.md) | Why You Must Weigh Yourself Daily | C1660 | FINALIZED | S |
| [DS-12](DS-12-top-3-ways-to-looksmax.md) | Top 3 Ways To Looksmax | C1660 | UPLOADED | S |
| [DS-13](DS-13-number-1-change-to-get-abs-at-40.md) | The #1 Change I Made To Get Abs At 40 | C1661 | FINALIZED | S |
| [DS-14](DS-14-3-ways-to-reduce-alcohol.md) | 3 Ways To Reduce Alcohol | C1662 | FINALIZED | S |
| [DS-15](DS-15-does-jiu-jitsu-get-you-abs.md) | Does Jiu Jitsu Get You Abs? | C1662 | UPLOADED | S |
| [DS-16](DS-16-how-to-lose-the-last-ten-pounds.md) | How To Lose The Last Ten Pounds Of Fat | C1662 | FINALIZED | S |

**Workout shorts**

| job | short | roll | status | size |
|---|---|---|---|---|
| [DS-17](DS-17-how-to-jump-rope.md) | How To Jump Rope | C1670 | UPLOADED | S |
| [DS-18](DS-18-how-to-kettlebell-deadlift.md) | How To Kettlebell Deadlift | C1671 | UPLOADED | S |
| [DS-19](DS-19-how-to-use-battle-ropes.md) | How To Use Battle Ropes | C1671 | UPLOADED | S |
| [DS-20](DS-20-five-levels-of-pushups.md) | The Five Levels Of Pushups | C1671 | FINALIZED | S |
| [DS-21](DS-21-how-to-do-hammer-curls.md) | How To Do Hammer Curls | C1672 | UPLOADED | S |
| [DS-22](DS-22-how-to-use-the-ab-wheel.md) | How To Use The Ab Wheel | C1672 | UPLOADED | S |
| [DS-23](DS-23-how-to-do-side-laterals.md) | How To Do Side Laterals | C1672 | UPLOADED | S |
| [DS-24](DS-24-how-to-do-rear-delt-flys.md) | How To Do Rear Delt Flys | C1672 | UPLOADED | S |
| [DS-25](DS-25-how-to-do-m100s.md) | How To Do M100s | C1672 | UPLOADED | S |

### 1C · Organic long-form (9)

| job | video | rolls | status | size |
|---|---|---|---|---|
| [RO-01](RO-01-keep-your-muscle-on-zepbound.md) | How To Keep Your Muscle On Zepbound | 8/14 C1605–08 (27 min) | UPLOADED | L |
| [RO-02](RO-02-the-vacuum-explainer.md) | The Vacuum: Best Ab Exercise For Belly Fat | 8/14 C1614–29 (26 min) | UPLOADED | L |
| [RO-03](RO-03-the-vacuum-workout-only.md) | The Vacuum — Workout Only | 8/14 C1625 | UPLOADED | S |
| [RO-04](RO-04-arms-shoulders-workout-only.md) | Arms & Shoulders — Workout Only | 8/3 C1586 | FINALIZED | S |
| [RO-05](RO-05-how-i-make-my-daily-salad.md) | How I Make My Daily Salad | 8/3 C1533–56 (50 min) | UPLOADED | L |
| [RO-06](RO-06-work-out-at-home-on-a-budget.md) | How To Work Out At Home On A Budget | 8/3 C1557–81 (31 min) | UPLOADED | L |
| [RO-07](RO-07-why-you-must-work-out-every-day.md) | Why You MUST Work Out Every Day | 7/8 C1484–85 (30 min) | UPLOADED | L |
| [RO-08](RO-08-intermittent-fasting.md) | Intermittent Fasting: Best Way To Get Abs | 7/8 C1486 (23 min) | UPLOADED | L |
| [RO-09](RO-09-pushup-masterclass.md) | Pushup Masterclass: 6 Levels From Beginner To Advanced | 8/28 C1680, C1681 (+C1684) | BLOCKED | M |

**9/23 shoot shorts (portrait, C1719-C1720)**

| job | short | roll | status | size |
|---|---|---|---|---|
| [DS-26](DS-26-wispr-flow-short.md) | Wispr Flow | 9/23 C1719 | UPLOADED | S |
| [DS-27](DS-27-home-workouts-short.md) | Home Workouts | 9/23 C1719 | FINALIZED | S |
| [DS-28](DS-28-meal-prep-short.md) | Meal Prep | 9/23 C1720 | UPLOADED | S |
| [DS-29](DS-29-robot-lawn-mower-short.md) | Robot Lawn Mower | 9/23 C1720 | UPLOADED | S |
| [DS-30](DS-30-self-driving-car-short.md) | Self-Driving Car | 9/23 C1720 | FINALIZED | S |
| [DS-31](DS-31-ai-homework-short.md) | AI Homework | 9/23 C1720 | UPLOADED | S |
| [DS-32](DS-32-ai-job-short.md) | AI Job | 9/23 C1720 | FINALIZED | S |

### 1C2 · Organic long-form, 9/23 shoot (9)

| job | video | rolls | status | size |
|---|---|---|---|---|
| [RO-10](RO-10-calories-the-reason-you-re-not-losing-weight.md) | Calories: The Reason You're Not Losing Weight | 9/23 C1704 | UPLOADED | L |
| [RO-11](RO-11-when-calories-don-t-matter-for-fat-loss.md) | When Calories Don't Matter For Fat Loss | 9/23 C1705 | UPLOADED | L |
| [RO-12](RO-12-top-5-zepbound-tips.md) | Top 5 Zepbound Tips | 9/23 C1706 | UPLOADED | L |
| [RO-13](RO-13-can-you-drink-alcohol-and-still-have-abs.md) | Can You Drink Alcohol And Still Have Abs? | 9/23 C1707 | FINALIZED | L |
| [RO-14](RO-14-why-you-re-not-losing-weight.md) | Why You're Not Losing Weight | 9/23 C1708 | UPLOADED | L |
| [RO-15](RO-15-sleep-better-with-glycine.md) | Sleep Better With Glycine | 9/23 C1709 | FINALIZED | L |
| [RO-16](RO-16-if-i-had-belly-fat-here-s-how-i-d-lose-it-in-90-da.md) | If I Had Belly Fat, Here's How I'd Lose It In 90 Days | 9/23 C1710 | UPLOADED | L |
| [RO-17](RO-17-3-healthy-foods-that-made-me-fat.md) | 3 Healthy Foods That Made Me Fat | 9/23 C1713 | UPLOADED | L |
| [RO-18](RO-18-how-to-make-time-for-exercise-nutrition.md) | How To Make Time For Exercise & Nutrition | 9/23 C1714-C1715 | FINALIZED | L |
| [RO-19](RO-19-my-first-spray-tan.md) | My First Spray Tan (old edit scrapped 10-02, redo from scratch) | 8/3 C1512 (31 min) | UPLOADED | L |
| [RO-20](RO-20-invest-more-in-your-health.md) | Why You Should Invest More In Your Health (part 1 of 3 since 10-11; old edit scrapped 10-02) | 8/3 C1511 (69 min) | UPLOADED | L |
| [RO-20B](RO-20-invest-more-in-your-health.md) | What To Cut To Afford Getting In Shape (part 2 of 3, split from RO-20 on 10-11) | 8/3 C1511 (69 min) | FINALIZED | L |
| [RO-20C](RO-20-invest-more-in-your-health.md) | What To Buy For Your Health At Every Income Level (part 3 of 3, split from RO-20 on 10-11) | 8/3 C1511 (69 min) | UPLOADED | L |

### 1C3 · 10/15 shoot (59 jobs, added 2026-10-16): release-ASAP first, then shorts, then long-forms

Roll map and editor warnings: `Docs/SHOOT_1015_FOOTAGE_REPORT.md`. BLOCKED rows marked *not filmed* are on the next shoot's filming document.

**Release ASAP (2): the scripts say "this year"**

| job | video | rolls | status | size |
|---|---|---|---|---|
| [RO-25](RO-25-im-41-i-wasted-my-life.md) | I'm 41. I Wasted My Life. | 10/15 C1767 | UPLOADED | L |
| [RO-28](RO-28-why-zepbound-improves-your-health-even-if-youre-ripped.md) | Why Zepbound Improves Your Health Even If You're Ripped | 10/15 C1771 | UPLOADED | L |

RO-25's exact R7 film was approved by Dan on 2026-10-17. YouTube is scheduled for Sunday October 18 at 9 AM Chicago time, with Facebook and Instagram Monday at noon. The setup receipt is `Docs/RO25_SETUP_RECEIPT_20261017.md`. The separate SL-18 Shorts job can start from this approved master.

**Shorts (43)**

| job | video | rolls | status | size |
|---|---|---|---|---|
| [DS-33](DS-33-cristiano-ronaldo-sells-an-ab-belt-its-harder-than-a-workout.md) | Cristiano Ronaldo Sells An Ab Belt. It's Harder Than A Workout. | 10/15 C1729-C1730 | FINALIZED | S |
| [DS-34](DS-34-surgeons-now-carve-fake-abs-into-belly-fat-dont-do-it.md) | Surgeons Now Carve Fake Abs Into Belly Fat. Don't Do It. | 10/15 C1729-C1730 | UPLOADED | S |
| [DS-35](DS-35-women-say-they-love-the-dad-bod-they-dont.md) | Women Say They Love The Dad Bod. They Don't. | 10/15 C1729-C1730 | UPLOADED | S |
| [DS-36](DS-36-bill-maher-says-fat-shaming-should-come-back-hes-right.md) | Bill Maher Says Fat Shaming Should Come Back. He's Right. | 10/15 C1730 | UPLOADED | S |
| [DS-37](DS-37-dr-mike-says-tirzepatide-is-a-dial-for-your-body-weight-hes.md) | Dr. Mike Says Tirzepatide Is A Dial For Your Body Weight. He's Right. | 10/15 C1730 | FINALIZED | S |
| [DS-38](DS-38-tiktok-says-blended-oats-work-like-ozempic-they-dont.md) | TikTok Says Blended Oats Work Like Ozempic. They Don't. | 10/15 C1730 | FINALIZED | S |
| [DS-39](DS-39-he-hired-chatgpt-as-his-coach-for-a-year-hes-right.md) | He Hired ChatGPT As His Coach For A Year. He's Right. | 10/15 C1730 | FINALIZED | S |
| [DS-40](DS-40-bill-maher-asks-if-youve-ever-seen-a-fat-90-year-old-hes-rig.md) | Bill Maher Asks If You've Ever Seen A Fat 90-Year-Old. He's Right. | 10/15 C1730 | FINALIZED | S |
| [DS-41](DS-41-kevin-james-tried-one-cheat-day-a-week-it-wrecked-his-diet.md) | Kevin James Tried One Cheat Day A Week. It Wrecked His Diet. | 10/15 C1730 | FINALIZED | S |
| [DS-42](DS-42-post-malone-lost-55-pounds-by-cutting-out-one-drink-hes-righ.md) | Post Malone Lost 55 Pounds By Cutting Out One Drink. He's Right. | 10/15 C1730 | UPLOADED | S |
| [DS-43](DS-43-terry-crews-doesnt-eat-until-2-pm-hes-right.md) | Terry Crews Doesn't Eat Until 2 PM. He's Right. | 10/15 C1730 | FINALIZED | S |
| [DS-44](DS-44-alex-hormozi-asks-a-fat-guy-why-he-isnt-200-pounds-heavier-h.md) | Alex Hormozi Asks A Fat Guy Why He Isn't 200 Pounds Heavier. He's Right. | 10/15 C1730 | UPLOADED | S |
| [DS-45](DS-45-mr-olympia-shows-the-vacuum-heres-how-to-do-it-at-home.md) | Mr. Olympia Shows The Vacuum. Here's How To Do It At Home. | 10/15 C1730 | DELIVERED: awaiting Dan | S |
| [DS-46](DS-46-the-only-2-exercises-you-need-for-lower-abs.md) | The Only 2 Exercises You Need For Lower Abs | 10/15 C1755-C1756 | FINALIZED | S |
| [DS-47](DS-47-the-only-2-exercises-you-need-for-a-v-taper.md) | The Only 2 Exercises You Need For A V-Taper | 10/15 C1756 | FINALIZED | S |
| [DS-48](DS-48-why-jump-rope-beats-the-treadmill-for-fat-loss.md) | Why Jump Rope Beats The Treadmill For Fat Loss | 10/15 C1758 | FINALIZED | S |
| [DS-49](DS-49-why-i-stopped-drinking-coconut-water.md) | Why I Stopped Drinking Coconut Water | 10/15 C1758-C1759 | FINALIZED | S |
| [DS-50](DS-50-why-i-sleep-at-63-degrees.md) | Why I Sleep At 63 Degrees | 10/15 C1759 | UPLOADED | S |
| [DS-51](DS-51-3-ways-to-lose-fat-without-losing-muscle.md) | 3 Ways To Lose Fat Without Losing Muscle | 10/15 C1759 | UPLOADED | S |
| [DS-52](DS-52-why-zepbound-is-actually-free.md) | Why Zepbound Is Actually Free | 10/15 C1760-C1761 | FINALIZED | S |
| [DS-53](DS-53-the-only-2-exercises-you-need-for-bigger-arms.md) | The Only 2 Exercises You Need For Bigger Arms | 10/15 C1761 | BLOCKED: cable curl and cable tricep pushdown B-roll (next gym shoot) | S |
| [DS-54](DS-54-the-only-2-kettlebell-exercises-you-need.md) | The Only 2 Kettlebell Exercises You Need | 10/15 C1761-C1765 | FINALIZED | S |
| [DS-55](DS-55-the-3-exercises-id-do-if-i-only-had-5-minutes.md) | The 3 Exercises I'd Do If I Only Had 5 Minutes | 10/15 C1765 | UPLOADED | S |
| [DS-56](DS-56-the-only-ab-exercise-that-hits-all-4-ab-muscles.md) | The Only Ab Exercise That Hits All 4 Ab Muscles | 10/15 C1765-C1766 | READY | S |
| [DS-57](DS-57-why-i-train-with-a-timer-instead-of-counting-reps.md) | Why I Train With A Timer Instead Of Counting Reps | 10/15 C1777 | READY | S |
| [DS-58](DS-58-3-exercises-you-can-do-in-one-commercial-break.md) | 3 Exercises You Can Do In One Commercial Break | 10/15 C1777-C1778 | BLOCKED: home B-roll: the couch when the game cuts to a commercial, then the exercises in front of the projector | S |
| [DS-59](DS-59-how-to-do-towel-rows-a-back-exercise-with-no-equipment.md) | How To Do Towel Rows (A Back Exercise With No Equipment) | 10/15 C1778 | BLOCKED: towel rows demo B-roll (not filmed 10-15) | S |
| [DS-60](DS-60-how-to-do-reverse-lunges.md) | How To Do Reverse Lunges | 10/15 C1779 | READY | S |
| [DS-61](DS-61-how-to-do-bodyweight-squats.md) | How To Do Bodyweight Squats | 10/15 C1780 | FINALIZED | S |
| [DS-62](DS-62-how-to-do-goblet-squats.md) | How To Do Goblet Squats | 10/15 C1781 | READY | S |
| [DS-63](DS-63-how-to-do-overhead-tricep-extensions.md) | How To Do Overhead Tricep Extensions | 10/15 C1782 | FINALIZED | S |
| [DS-64](DS-64-3-rules-for-every-rep.md) | 3 Rules For Every Rep | 10/15 C1783 | READY | S |
| [DS-65](DS-65-theres-now-a-card-that-tells-your-doctor-not-to-weigh-you-bi.md) | There's Now A Card That Tells Your Doctor Not To Weigh You. Bill Maher Is Right. | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-66](DS-66-bert-kreischer-thought-his-billboard-was-photoshopped-it-was.md) | Bert Kreischer Thought His Billboard Was Photoshopped. It Wasn't. | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-67](DS-67-clavicular-says-looks-matter-more-than-personality-hes-right.md) | Clavicular Says Looks Matter More Than Personality. He's Right. | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-68](DS-68-clavicular-says-getting-lean-is-70-of-softmaxxing-hes-right.md) | Clavicular Says Getting Lean Is 70% Of Softmaxxing. He's Right. | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-69](DS-69-clavicular-recommends-retatrutide-hes-wrong.md) | Clavicular Recommends Retatrutide. He's Wrong. | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-70](DS-70-clavicular-says-hair-is-life-hes-right.md) | Clavicular Says Hair Is Life. He's Right. | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-71](DS-71-why-i-only-do-3-sets-per-exercise.md) | Why I Only Do 3 Sets Per Exercise | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-72](DS-72-why-cables-beat-dumbbells-for-building-muscle.md) | Why Cables Beat Dumbbells For Building Muscle | next shoot | BLOCKED: spoken recording still required; cable B-roll ready | S |
| [DS-73](DS-73-why-i-do-a-total-body-workout-every-day.md) | Why I Do A Total Body Workout Every Day | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-74](DS-74-why-i-work-out-first-thing-in-the-morning.md) | Why I Work Out First Thing In The Morning | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |
| [DS-75](DS-75-why-you-must-train-your-abs-every-day.md) | Why You Must Train Your Abs Every Day | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document | S |

**Long-forms (14)**

| job | video | rolls | status | size |
|---|---|---|---|---|
| [RO-21](RO-21-what-every-body-fat-percentage-looks-like-on-me.md) | What Every Body Fat Percentage Looks Like (On Me) | 10/15 C1723-C1724 | FINALIZED | L |
| [RO-22](RO-22-how-losing-fat-changed-my-face.md) | How Losing Fat Changed My Face | 10/15 C1725-C1730 | FINALIZED: thumbnail installed; release package ready, technical hold | L |
| [RO-23](RO-23-i-ranked-every-ab-exercise-from-worst-to-best.md) | I Ranked Every Ab Exercise From Worst To Best | 10/15 C1726 | UPLOADED | L |
| [RO-24](RO-24-reacting-to-celebrity-ozempic-transformations.md) | Reacting To Celebrity Ozempic Transformations | 10/15 C1726 | UPLOADED | L |
| [RO-26](RO-26-im-41-my-life-is-top-1-how-i-did-it.md) | I'm 41. My Life Is Top 1%. How I Did It. | 10/15 C1768 | UPLOADED | L |
| [RO-27](RO-27-its-boring-but-it-got-me-abs-at-40.md) | It's Boring, But It Got Me Abs At 40 | 10/15 C1769-C1770 | UPLOADED | L |
| [RO-29](RO-29-cortisol-belly-is-real-but-tiktok-has-it-wrong.md) | Cortisol Belly Is Real, But TikTok Has It Wrong | 10/15 C1772-C1773 | UPLOADED | L |
| [RO-30](RO-30-the-fastest-way-to-lose-stubborn-love-handles.md) | The Fastest Way To Lose Stubborn Love Handles | 10/15 C1774 | FINALIZED | L |
| [RO-31](RO-31-how-to-get-rid-of-man-boobs.md) | How To Get Rid Of Man Boobs | 10/15 C1775 | UPLOADED | L |
| [RO-32](RO-32-im-41-here-are-the-10-exercises-i-do-every-week.md) | I'm 41. Here Are The 10 Exercises I Do Every Week | 10/15 C1776 + 10/23 gym B-roll | UPLOADED | L |
| [RO-33](RO-33-the-5-minute-no-equipment-workout-for-guys-who-hate-working.md) | The 5-Minute No-Equipment Workout For Guys Who Hate Working Out | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document (the spoken cue track) | L |
| [RO-34](RO-34-10-minute-jump-rope-and-kettlebell-fat-burning-workout.md) | 10-Minute Jump Rope And Kettlebell Fat Burning Workout | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document (the spoken cue track) | L |
| [RO-35](RO-35-20-minute-jump-rope-and-dumbbell-full-body-workout.md) | 20-Minute Jump Rope And Dumbbell Full Body Workout | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document (the spoken cue track) | L |
| [RO-36](RO-36-15-minute-jump-rope-and-abs-workout.md) | 15-Minute Jump Rope And Abs Workout | next shoot | BLOCKED: not filmed 10-15: on the next shoot's filming document (the spoken cue track) | L |


### 1C4 · 10/23 shoot: verified filmed content

Thirty dedicated Shorts and two long-form recordings. Working content sources: Extreme. Exact private source/take maps are linked from each brief; library assets are checked and backed up. No edits launched.

| job | video | roll | status | size |
|---|---|---|---|---|
| [DS-76](DS-76-how-to-do-pull-ups-and-what-to-do-if-you-can-t-do-one.md) | How To Do Pull-Ups (And What To Do If You Can't Do One) | 10/23 C1882 | UPLOADED | S |
| [DS-77](DS-77-how-to-do-t-bar-rows.md) | How To Do T-Bar Rows | 10/23 C1882 | UPLOADED | S |
| [DS-78](DS-78-how-to-do-chest-flies-on-the-machine.md) | How To Do Chest Flies On The Machine | 10/23 C1882 | UPLOADED | S |
| [DS-79](DS-79-how-to-do-chest-flies-with-dumbbells.md) | How To Do Chest Flies With Dumbbells | 10/23 C1882, C1883 | UPLOADED | S |
| [DS-80](DS-80-how-to-do-cable-crunches.md) | How To Do Cable Crunches | 10/23 C1884 | FINALIZED | S |
| [DS-81](DS-81-how-to-do-leg-raises.md) | How To Do Leg Raises | 10/23 C1884 | FINALIZED | S |
| [DS-82](DS-82-the-only-3-leg-exercises-i-do-every-week.md) | The Only 3 Leg Exercises I Do Every Week | 10/23 C1885, C1886 | FINALIZED | S |
| [DS-83](DS-83-how-to-use-the-leg-press-without-wrecking-your-knees.md) | How To Use The Leg Press Without Wrecking Your Knees | 10/23 C1886 | FINALIZED | S |
| [DS-84](DS-84-how-to-do-hamstring-curls.md) | How To Do Hamstring Curls | 10/23 C1887 | UPLOADED | S |
| [DS-85](DS-85-how-to-use-the-glute-bridge-machine.md) | How To Use The Glute Bridge Machine | 10/23 C1887 | UPLOADED | S |
| [DS-86](DS-86-how-to-do-lat-pulldowns.md) | How To Do Lat Pulldowns | 10/23 C1887 | FINALIZED | S |
| [DS-87](DS-87-how-to-do-seated-cable-rows.md) | How To Do Seated Cable Rows | 10/23 C1887 | READY | S |
| [DS-88](DS-88-how-to-use-the-chest-press-machine.md) | How To Use The Chest Press Machine | 10/23 C1887, C1888 | READY | S |
| [DS-89](DS-89-how-to-use-the-shoulder-press-machine.md) | How To Use The Shoulder Press Machine | 10/23 C1888 | READY | S |
| [DS-90](DS-90-how-to-do-dips-and-what-to-do-if-you-can-t-do-one.md) | How To Do Dips (And What To Do If You Can't Do One) | 10/23 C1888 | READY | S |
| [DS-91](DS-91-how-to-do-decline-sit-ups.md) | How To Do Decline Sit-Ups | 10/23 C1889 | READY | S |
| [DS-92](DS-92-how-to-do-incline-dumbbell-press.md) | How To Do Incline Dumbbell Press | 10/23 C1889 | READY | S |
| [DS-93](DS-93-how-to-do-preacher-curls.md) | How To Do Preacher Curls | 10/23 C1889 | READY | S |
| [DS-94](DS-94-how-to-use-the-stairmaster-to-burn-fat.md) | How To Use The Stairmaster To Burn Fat | 10/23 C1891 | READY | S |
| [DS-95](DS-95-what-to-do-your-first-day-at-the-gym.md) | What To Do Your First Day At The Gym | 10/23 C1891 | UPLOADED | S |
| [DS-96](DS-96-how-to-pick-the-right-weight-on-every-exercise.md) | How To Pick The Right Weight On Every Exercise | 10/23 C1891 | READY | S |
| [DS-97](DS-97-how-to-stop-feeling-embarrassed-at-the-gym-when-you-re-fat.md) | How To Stop Feeling Embarrassed At The Gym When You're Fat | 10/23 C1891 | READY | S |
| [DS-98](DS-98-the-only-5-machines-you-need-at-the-gym.md) | The Only 5 Machines You Need At The Gym | 10/23 C1891 | UPLOADED | S |
| [DS-99](DS-99-why-i-use-machines-and-cables-instead-of-barbells-at-41.md) | Why I Use Machines And Cables Instead Of Barbells At 41 | 10/23 C1891 | READY | S |
| [DS-100](DS-100-the-3-gym-exercises-i-never-do.md) | The 3 Gym Exercises I Never Do | 10/23 C1892 | READY | S |
| [DS-101](DS-101-the-only-2-exercises-you-need-for-a-wide-back.md) | The Only 2 Exercises You Need For A Wide Back | 10/23 C1892 | READY | S |
| [DS-102](DS-102-why-i-don-t-do-flat-bench-press.md) | Why I Don't Do Flat Bench Press | 10/23 C1892 | READY | S |
| [DS-103](DS-103-why-you-should-walk-between-your-sets.md) | Why You Should Walk Between Your Sets | 10/23 C1892 | READY | S |
| [DS-104](DS-104-why-you-must-stretch-after-every-workout.md) | Why You Must Stretch After Every Workout | 10/23 C1892 | READY | S |
| [DS-105](DS-105-why-i-wear-a-mouthpiece-for-cardio-and-weightlifting.md) | Why I Wear A Mouthpiece For Cardio And Weightlifting | 10/23 C1790 | FINALIZED | S |
| [RO-37](RO-37-i-m-41-here-s-what-i-d-do-if-i-walked-into-a-gym-for-the-first-t.md) | I'm 41. Here's What I'd Do If I Walked Into A Gym For The First Time | 10/23 C1893, C1894, C1895, C1897 | UPLOADED | L |
| [RO-38](RO-38-the-5-muscles-women-notice-first-and-the-machine-that-builds-eac.md) | The 5 Muscles Women Notice First, And The Machine That Builds Each One | 10/23 C1898, C1899 | UPLOADED | L |

### 1E · Website VSLs, 9/23 shoot (2)

| job | video | rolls | status | size |
|---|---|---|---|---|
| [WV-01](WV-01-vsl-1-analysis-page-video-version-a-version-b-intr.md) | VSL 1: Analysis-page video (version A + version B intro) | C1692-C1700 | FINALIZED | L |
| [WV-01B](../handoff-20261010-wv01-b-claude-1p2x-then-website-test.md) | VSL 1 version B: Fired Them All, full film R5 | C1699 | CANCELED 2026-10-17 (Dan dropped this funnel; staying with the VSL funnel) | L |

### 1D · Housekeeping

| job | what | status | size |
|---|---|---|---|
| [RX-01](RX-01-unmapped-footage-audit.md) | Map the rolls nobody has identified (welcome-video shoot, stray 7/8, 8/3 and 8/28 clips, unchecked b-roll). Adds any video it finds to this list. | FINALIZED 2026-09-18, approved. No unlisted videos found. `Docs/RAW_FOOTAGE_MAP.md` | S |

### 1F · SRM portfolio re-edits (8 top ads from socialresponsemarketing.com, added 2026-11-02)
Dan, 2026-11-02: re-edit the 8 top ads on the SRM site so SRM holds its own copies before the old channels take them down. Source: YouTube downloads in `Media/srm-portfolio-ads/`. Fire each one by hand; the overnight queue never launches `SP` jobs. Each job stops after its re-edit plan for Dan's OK.

| job | ad | source | status | size |
|---|---|---|---|---|
| [SP-01](SP-01-hbi-avoid-proteins-arthritis-pain.md) | Healthy Back Institute: Avoid These Proteins That Can Make Your Arthritis Pain Worse! | 3:50, 1080p | READY | M |
| [SP-02](SP-02-hbi-avoid-proteins-arthritis.md) | Healthy Back Institute: Avoid These Proteins If You Have Arthritis! | 3:36, 1080p | READY | M |
| [SP-03](SP-03-spa-fasting-six-pack.md) | SixPackAbs.com: Burn Fat & Get Six Pack Abs With Fasting | 4:51, 1080p | READY | M |
| [SP-04](SP-04-hbi-five-foods-arthritis.md) | Healthy Back Institute: The Five Foods You Should Avoid Eating If You Have Arthritis | 2:59, 1080p | READY | M |
| [SP-05](SP-05-spa-men-over-40-belly-fat.md) | SixPackAbs.com: How Men Over 40 Can Burn Belly Fat | 4:59, 1080p | READY | M |
| [SP-06](SP-06-spa-5-key-superfoods.md) | SixPackAbs.com: The 5 Key Superfoods You Need To Be Eating | 5:24, 1080p | READY | M |
| [SP-07](SP-07-mindmovies-manifestation.md) | Mind Movies: How To Unlock The Full Power Of Manifestation | 6:33, 1080p | READY | M |
| [SP-08](SP-08-spybriefing-3-rules-fighting-criminals.md) | Spy Briefing: The 3 Rules Of Fighting Criminals | 5:16, 1080p | READY | M |

### 1C5 · 11/13 shoot, green screen (added 2026-11-14)
Roll map and formats: `Docs/SHOOT_1113_FOOTAGE_REPORT.md`. Great Again T ads and sales videos are ADs; the rest is CONTENT.

Dan approved the RO-39 R2 visual pass and Round 2 thumbnail X1 on December 2, 2026. Setup complete and scheduled in Blotato (YouTube Fri Dec 18 9 AM CT `7919637`; FB/IG/TikTok Sat Dec 19 noon CT `7919631`/`7919634`/`7919635`). [Setup receipt](../../Docs/RO39_SETUP_RECEIPT_20261202.md) · [Approved R2 review](http://127.0.0.1:9858/) · [R2 Thumbnail review](http://127.0.0.1:10136/).

| job | video | rolls | status | size |
|---|---|---|---|---|
| [WV-03](WV-03-great-again-t-vsl.md) | Great Again T VSL | C1903 | FINALIZED | L |
| [WV-04](WV-04-great-again-t-upsell-1-prepaid-packs.md) | Great Again T Upsell 1: Prepaid Packs | C1904 | FINALIZED | M |
| [WV-05](WV-05-great-again-t-upsell-2-eternal-burn-am-pm.md) | Great Again T Upsell 2: Eternal Burn AM/PM | C1904 | FINALIZED | M |
| [WV-06](WV-06-great-again-t-upsell-3-electro-creatine.md) | Great Again T Upsell 3: Electro-Creatine | C1904 | UPLOADED | M |
| [WV-07](WV-07-great-again-t-upsell-4-abs-by-ai.md) | Great Again T Upsell 4: Abs By AI | C1904 | FINALIZED | M |
| [RA-17](RA-17-great-again-t-l01-eat-more-of-this-less-of-this.md) | Great Again T L01: Eat More Of This, Less Of This | C1913 + C1911 + C1905 | FINALIZED | M |
| [RA-18](RA-18-great-again-t-l02-3-healthy-foods-that-are-killing-your-test.md) | Great Again T L02: 3 "Healthy" Foods That Are Killing Your Testosterone | C1913 + C1905 | FINALIZED | M |
| [RA-19](RA-19-great-again-t-l03-the-1-diet-food-killing-your-testosterone.md) | Great Again T L03: The 1 "Diet" Food Killing Your Testosterone | C1910 | BLOCKED | M |
| [RA-20](RA-20-great-again-t-l04-stop-throwing-out-the-yolk.md) | Great Again T L04: Stop Throwing Out The Yolk | C1911 | FINALIZED | M |
| [RA-21](RA-21-great-again-t-l05-the-healthy-breakfast-thats-lowering-your.md) | Great Again T L05: The "Healthy" Breakfast That's Lowering Your Testosterone | C1911 | FINALIZED | M |
| [RA-22](RA-22-great-again-t-l07-your-low-fat-diet-is-lowering-your-testost.md) | Great Again T L07: Your Low-Fat Diet Is Lowering Your Testosterone | C1911 | FINALIZED | M |
| [RA-23](RA-23-great-again-t-l17-fix-this-hormone-that-helps-you-attract-wo.md) | Great Again T L17: Fix This Hormone (That Helps You Attract Women) | C1911 | FINALIZED · [Unlisted HD](https://youtu.be/FKqp3dn4ZnU) · Paid draft held · [Setup](../../Docs/RA23_GAT_L17_AD_SETUP_RECEIPT_20261210.md) | M |
| [RA-24](RA-24-great-again-t-l20-men-over-40-fight-aging-and-lose-your-bell.md) | Great Again T L20: Men Over 40: Fight Aging And Lose Your Belly Fat | C1911 | FINALIZED · Dan approved December 4. [Master](https://drive.google.com/file/d/124KAA5wdkTRwQpzkt4SLpGxBU-NStFhN/view) · [Sol setup](../handoff-20261204-ra24-gat-l20-ad-setup.md) · [Unlisted](https://youtu.be/_pd1V3eEwc8) · Paid draft held | M |
| [RA-25](RA-25-great-again-t-l22-the-scene-the-rewind-the-explanation.md) | Great Again T L22: The Scene, The Rewind, The Explanation | C1911 + C1912 | FINALIZED · Round 19 · [Unlisted HD](https://youtu.be/gOEPpw2CI5I) · X1 · Google Ads pending | M |
| [RA-26](RA-26-great-again-t-l23-the-frog-study.md) | Great Again T L23: The Frog Study | C1912 | FINALIZED · [Unlisted HD](https://youtu.be/YbgfXjzXO1s) · Paid draft held · [Setup](../../Docs/RA26_GAT_L23_AD_SETUP_RECEIPT_20261205.md) | M |
| [RA-27](RA-27-great-again-t-l30-3-roots-men-have-used-for-centuries.md) | Great Again T L30: 3 Roots Men Have Used For Centuries | C1913 | FINALIZED: Round 4 · [Codex ad setup](../handoff-20261211-ra27-gat-l30-ad-setup.md) | M |
| [RA-28](RA-28-great-again-t-s01-stop-eating-egg-whites.md) | Great Again T S01: Stop Eating Egg Whites | C1906 | FINALIZED | S |
| [RA-29](RA-29-great-again-t-s02-put-the-potato-back-on-your-plate.md) | Great Again T S02: Put The Potato Back On Your Plate | C1906 | FINALIZED · [Unlisted HD](https://youtu.be/KX9aPLWdOZQ) · Paid draft held · [Setup](../../Docs/RA29_GAT_S02_AD_SETUP_RECEIPT_20261206.md) | S |
| [RA-30](RA-30-great-again-t-s03-less-of-this-meat-more-of-this-meat.md) | Great Again T S03: Less Of This Meat, More Of This Meat | C1906 | FINALIZED | S |
| [RA-31](RA-31-great-again-t-s04-stop-cooking-with-this.md) | Great Again T S04: Stop Cooking With This | C1906 | FINALIZED | S |
| [RA-32](RA-32-great-again-t-s05-3-swaps-10-seconds.md) | Great Again T S05: 3 Swaps, 10 Seconds | C1906 | FINALIZED | S |
| [RA-33](RA-33-great-again-t-s11-3-signs-your-testosterone-is-dropping.md) | Great Again T S11: 3 Signs Your Testosterone Is Dropping | C1906 | FINALIZED | S |
| [RA-34](RA-34-great-again-t-s13-how-to-keep-your-gut-after-40.md) | Great Again T S13: How To Keep Your Gut After 40 | C1906 | FINALIZED | S |
| [RA-35](RA-35-great-again-t-s21-the-frog-study-in-45-seconds.md) | Great Again T S21: The Frog Study In 45 Seconds | C1906 | FINALIZED | S |
| [RO-39](RO-39-i-crashed-my-tesla-because-i-didnt-trust-fsd.md) | I Crashed My Tesla Because I Didn't Trust FSD | C1914 | UPLOADED | L |
| [RO-40](RO-40-im-41-if-i-were-25-again-this-is-exactly-how-id-get-in-shape.md) | I'm 41. If I Were 25 Again, This Is Exactly How I'd Get In Shape. | C1914 + C1915 | R9 · [Background choices and checked repair reel](http://127.0.0.1:10749/) · waiting for Dan’s pick | L |
| [RO-41](RO-41-i-ranked-15-healthy-foods-from-actually-healthy-to-basically.md) | I Ranked 15 "Healthy" Foods From Actually Healthy To Basically Candy | C1915 | BLOCKED | L |
| [RO-42](RO-42-why-bulking-is-a-scam.md) | Why Bulking Is a Scam | C1915 | [R4 review](http://127.0.0.1:10914/) · R5 blocked by Flow Dec 11 | L |
| [RO-43](RO-43-7-fitness-rules-that-are-completely-made-up.md) | 7 Fitness Rules That Are Completely Made Up | C1915 | READY | L |
| [DS-106](DS-106-the-best-protein-snack-costs-2-and-comes-in-a-can.md) | The Best Protein Snack Costs $2 And Comes In A Can | C1908 + C1907 | FINALIZED | S |
| [DS-107](DS-107-your-metabolism-is-not-the-reason-youre-fat.md) | Your Metabolism Is Not The Reason You're Fat | C1908 | FINALIZED | S |
| [DS-108](DS-108-a-money-expert-says-the-fix-for-your-weight-is-smaller-plate.md) | A Money Expert Says The Fix For Your Weight Is Smaller Plates. He's Right. | C1909 | UPLOADED | S |
| [DS-109](DS-109-alex-hormozi-says-youre-not-hungry-youre-bored-hes-right.md) | Hormozi: You're Not Hungry, You're Bored. | C1909 | UPLOADED | S |

---

### 1C6 · 12/08 shoot, green screen (added 2026-12-08)
Roll map and formats: `Docs/SHOOT_1208_FOOTAGE_REPORT.md`.

| job | video | rolls | status | size |
|---|---|---|---|---|
| [WV-08](WV-08-all-american-greens-vsl.md) | All American Greens VSL | C1989 | UPLOADED | L |
| [WV-09](WV-09-all-american-greens-upsell-1-pre-paid-packs.md) | All American Greens Upsell 1: Pre-Paid Packs | C1990 | UPLOADED | M |
| [WV-10](WV-10-all-american-greens-upsell-2-eternal-burn-am-pm.md) | All American Greens Upsell 2: Eternal Burn AM/PM | C1991 | UPLOADED | M |
| [WV-11](WV-11-all-american-greens-upsell-3-acv-detox-gummies.md) | All American Greens Upsell 3: ACV Detox Gummies | C1992 | DELIVERED: awaiting Dan | M |
| [WV-12](WV-12-all-american-greens-upsell-4-abs-by-ai.md) | All American Greens Upsell 4: Abs By AI | C1993 | UPLOADED | M |
| [RA-36](RA-36-all-american-greens-l01-top-3-superfoods-that-detox-your-bod.md) | All American Greens L01: Top 3 Superfoods That Detox Your Body | C1996 | DRAFT: asset choices waiting for Dan | M |
| [RA-37](RA-37-all-american-greens-l02-3-toxin-containing-foods-you-should.md) | All American Greens L02: 3 Toxin-Containing Foods You Should Avoid | C1996 | DRAFT: asset choices waiting for Dan | M |
| [RA-38](RA-38-round-5-open-hands.md) | All American Greens L03: Are Vegans And Vegetarians Healthy? | C1997 | **NEEDS DAN** | M |
| [RA-39](RA-39-all-american-greens-l04-gummy-bears-vs-greens-powder.md) | All American Greens L04: Gummy Bears vs. Greens Powder | C1997 | FINALIZED | M |
| [RA-40](RA-40-all-american-greens-l05-stop-eating-broccoli-eat-this-instea.md) | All American Greens L05: Stop Eating Broccoli! Eat This Instead | C1997 | ASSETS APPROVED: finishing queued | M |
| [RA-41](RA-41-all-american-greens-l06-stop-eating-artichoke-hearts-eat-thi.md) | All American Greens L06: Stop Eating Artichoke Hearts! Eat This Instead | C1998 | DRAFT: asset choices waiting for Dan | M |
| [RA-42](RA-42-all-american-greens-l07-why-90-of-americans-must-detox.md) | All American Greens L07: Why 90% Of Americans Must Detox | C1998 + C1999 | DRAFT: asset choices waiting for Dan | M |
| [RA-43](RA-43-all-american-greens-s01-yes-or-nope-3-viral-detox-hacks.md) | All American Greens S01: Yes or Nope: 3 Viral Detox Hacks | C1994 | FINALIZED | S |
| [RA-44](RA-44-all-american-greens-s02-are-vegans-healthier.md) | All American Greens S02: Are Vegans Healthier? | C1994 | DELIVERED: awaiting Dan | S |
| [RA-45](RA-45-all-american-greens-s03-can-this-green-powder-fight-hunger.md) | All American Greens S03: Can This Green Powder Fight Hunger? | C1994 | FINALIZED | S |
| [RA-46](RA-46-all-american-greens-s04-take-the-detox-quiz.md) | All American Greens S04: Take The Detox Quiz | C1994 | READY | S |
| [RA-47](RA-47-all-american-greens-s05-top-3-superfoods.md) | All American Greens S05: Top 3 Superfoods | C1995 | DRAFT: asset choices waiting for Dan | S |
| [RA-48](RA-48-all-american-greens-s06-3-toxin-containing-foods-you-should.md) | All American Greens S06: 3 Toxin-Containing Foods You Should Avoid | C1995 | READY | S |
| [RA-49](RA-49-all-american-greens-s07-stop-eating-broccoli-eat-this-instea.md) | All American Greens S07: Stop Eating Broccoli! Eat This Instead | C1995 | READY | S |
| [RA-50](RA-50-all-american-greens-s08-why-90-of-americans-must-detox.md) | All American Greens S08: Why 90% Of Americans Must Detox | C1995 | DELIVERED: awaiting Dan | S |
| [RA-51](RA-51-all-american-greens-s09-3-healthy-green-foods-that-dont-actu.md) | All American Greens S09: 3 "Healthy" Green Foods That Don't Actually Detox You | C1995 | IN PROGRESS | S |
| [RA-52](RA-52-all-american-greens-s10-the-bitter-leaf-you-throw-away-that.md) | All American Greens S10: The Bitter Leaf You Throw Away That Beats Bloating | C1995 | READY | S |
| [RA-53](RA-53-all-american-greens-s11-need-all-that-coffee-just-to-make-it.md) | All American Greens S11: Need All That Coffee Just To Make It Through The Afternoon? | C1995 | READY | S |
| [RA-54](RA-54-all-american-greens-s12-top-3-signs-you-need-to-detox.md) | All American Greens S12: Top 3 Signs You Need To Detox | C1995 | READY | S |
| [RA-55](RA-55-all-american-greens-l08-does-your-soup-contain-toxins.md) | All American Greens L08: Does Your Soup Contain Toxins? | C2000 | [Round 4 reviewed](http://127.0.0.1:18960/). Dan starts [Round 5](../handoff-20261214-RA-55-round5-aag-l08.md) on M2 for can and phone choices. Full render held. | M |
| [RA-56](RA-56-all-american-greens-l09-is-your-pan-poisoning-you.md) | All American Greens L09: Is Your Pan Poisoning You? | C2000 | READY | M |
| [RA-57](RA-57-all-american-greens-l10-how-to-age-like-a-classic-corvette.md) | All American Greens L10: How To Age Like A Classic Corvette | C2000 | READY | M |
| [RO-44](RO-44-you-dont-need-200-grams-of-protein-heres-the-real-number.md) | You Don't Need 200 Grams Of Protein. Here's The Real Number. | C2001 | READY | L |

---

## LIST 2 — Organic long-forms that need shorts

| job | long-form | status | size |
|---|---|---|---|
| [SL-01](SL-01-ab-wheel-workout-shorts.md) | Ab Wheel Workout: 3 Sets (Zeeshan, public 09-20) | READY | S |
| [SL-02](SL-02-v1-channel-intro-shorts.md) | V1 Welcome To Abs By AI (channel intro) | READY (low priority) | S |
| [SL-03](SL-03-meal-prep-app-demo-shorts.md) | How I Make My Daily Salad (RO-05, public Oct 18) | FINALIZED | S |
| [SL-04](SL-04-arms-shoulders-shorts.md) | Arms & Shoulders Home Workout (Zeeshan, 11:00) | UPLOADED | S |
| [SL-05](SL-05-stop-deadlifting-shorts.md) | Stop Deadlifting (Zeeshan, 9:16, public Oct 11) | UPLOADED | S |
| [SL-06](SL-06-top-5-zepbound-tips-shorts.md) | Top 5 Zepbound Tips (RO-12, public Oct 25) | UPLOADED | S |
| [SL-07](SL-07-if-i-had-belly-fat-shorts.md) | If I Had Belly Fat, Here's How I'd Lose It In 90 Days (RO-16, public Sun Dec 27 under the 2026-10-28 plan; Shorts Dec 28 to Jan 4) | UPLOADED | S |
| [SL-08](SL-08-calories-not-losing-weight-shorts.md) | Calories: The Reason You're Not Losing Weight (RO-10, YouTube Sun Jan 17 2027 under the 2026-10-28 plan; Shorts Jan 18 to 25) | FINALIZED | S |
| [SL-09](SL-09-oura-ring-review-shorts.md) | My Honest Oura Ring Review (Zeeshan Video 4, public Nov 8) | UPLOADED | S |
| [SL-10](SL-10-alcohol-and-abs-shorts.md) | Can You Drink Alcohol And Still Have Abs? (RO-13, Sun Dec 20 under the 2026-10-28 plan) | FINALIZED | S |
| [SL-11](SL-11-the-vacuum-shorts.md) | The Stomach Vacuum: The Best Ab Exercise For Belly Fat (RO-02, YouTube Fri Jan 15 2027 under the 2026-10-28 plan) | FINALIZED | S |
| [SL-12](SL-12-keep-your-muscle-shorts.md) | How To Keep Your Muscle While You Lose Fat (RO-01, YouTube Dec 6; Shorts held until parent is public) | FINALIZED | S |
| [SL-13](SL-13-calories-dont-matter-shorts.md) | When Calories Don't Matter For Fat Loss (RO-11, YouTube Wed Jan 27 2027 under the 2026-10-28 plan) | FINALIZED | S |
| [SL-14](SL-14-abs-at-40-vs-25-shorts.md) | Getting Abs At 40 vs 25 (Zeeshan Video 5, YouTube Jan 3 2027) | READY; hold release until parent is public | S |
| [SL-15](SL-15-my-first-spray-tan-shorts.md) | My First Spray Tan (RO-19, YouTube Fri Dec 4; 2 Shorts, Dan picked A and C; Dec 5 and Dec 8 6 PM) | UPLOADED | S |
| [SL-16](SL-16-intermittent-fasting-shorts.md) | Intermittent Fasting: The Best Way To Get Abs (RO-08, Fri Nov 27 under the 2026-10-28 plan; Shorts Nov 28, Dec 1, Dec 7, Dec 12 6 PM on the waiting list, setup done 10-27) | FINALIZED | S |

| [SL-17](SL-17-top-1-percent-shorts.md) | Top 1 Percent (RO-26, finalized; release on hold) | UPLOADED | S |
| [SL-18](SL-18-wasted-my-life-shorts.md) | I'm 41. I Wasted My Life. (RO-25, YouTube Sun Oct 18; 3 Shorts, Short 1 airs Mon Oct 26) | UPLOADED | S |
| [SL-19](SL-19-3-healthy-foods-shorts.md) | 3 Healthy Foods That Made Me Fat (RO-17, YouTube Sun Dec 13; 3 Shorts Dec 14, 15, 19) | UPLOADED | S |
| [SL-20](SL-20-invest-in-your-health-shorts.md) | Why You Should Invest More In Your Health (RO-20, YouTube Wed Dec 9; kitchen, so these 3 Shorts wait for February, no editing now) | FINALIZED | S |
| [SL-21](SL-21-what-to-cut-shorts.md) | What To Cut To Afford Getting In Shape (RO-20B Dec 11; 3 Shorts setup complete, February 8/10/12 shared waitlist) | FINALIZED | S |
| [SL-22](SL-22-what-to-buy-shorts.md) | What To Buy For Your Health At Every Income Level (RO-20C, YouTube Wed Dec 16; kitchen, so these 3 Shorts wait for February, no editing now) | FINALIZED | S |
| [SL-23](SL-23-not-losing-weight-shorts.md) | Why You're Not Losing Weight (RO-14, YouTube Sun Jan 3 2027; 3 Shorts, Short 1 airs Mon Jan 4) | DRAFT: asset choices waiting for Dan | S |
| [SL-24](SL-24-arms-shoulders-follow-along-shorts.md) | Arms & Shoulders Workout Only (3 music-led follow-along Shorts; parent YouTube Jan 6, 2027) | READY | S |
| [SL-25](SL-25-make-time-for-exercise-shorts.md) | How To Make Time For Exercise & Nutrition (RO-18, YouTube Wed Jan 13, 2027; 3 Shorts, Short 1 next free slot after Jan 13) | READY: approved parent filed | S |
| [SL-26](SL-26-boring-abs-at-40-shorts.md) | Boring Abs At 40 (RO-27; 3 Shorts; parent Wed Nov 4 target under the 2026-10-28 plan, not booked) | READY | S |

| [SL-27](SL-27-zepbound-even-if-ripped-shorts.md) | Why Zepbound Improves Your Health Even If You're Ripped (RO-28; 3 Shorts; parent Nov18 9AM Central, scheduled) | READY | S |

| [SL-28](SL-28-love-handles-shorts.md) | Love Handles (RO-30; 3 Shorts; parent Jan10,2027 planned, not booked) | READY: propose segments before rendering | S |
| [SL-29](SL-29-celebrity-ozempic-shorts.md) | Reacting To Celebrity Ozempic Transformations (RO-24; 3 Shorts; parent Nov15 9AM Central, scheduled) | FINALIZED | S |
| [SL-30](SL-30-body-fat-percentage-shorts.md) | What Every Body Fat Percentage Looks Like (On Me) (RO-21; 3 Shorts; parent Dec 30 9AM Central planned, waitlist) | READY: propose segments before rendering | S |
| [SL-31](SL-31-ab-exercise-ranking-shorts.md) | Ab Exercise Ranking (RO-23; 3 Shorts; parent Nov22 9AM Central planned, waitlist) | READY: propose segments before rendering | S |
| [SL-32](SL-32-first-time-at-the-gym-shorts.md) | I'm 41. Here's What I'd Do If I Walked Into A Gym For The First Time (RO-37; 3 Shorts; parent Jan 1 9AM Central planned) | READY: propose segments before rendering | S |

| [SL-33](SL-33-losing-fat-face-shorts.md) | How Losing Fat Changed My Face (RO-22; 3 Shorts; parent Nov25 planned, not booked) | REGISTERED: parent technical QA open, no production launched | S |
| [SL-34](SL-34-five-muscles-women-notice-shorts.md) | The 5 Muscles Women Notice First, And The Machine That Builds Each One (RO-38; 3 Shorts; parent Jan 8 9AM Central planned) | READY: propose segments before rendering | S |
| [SL-35](SL-35-cortisol-belly-shorts.md) | Cortisol Belly Is Real, But TikTok Has It Wrong (RO-29; 3 Shorts; parent Jan 20 9AM Central planned) | READY: propose segments before rendering | S |
| [SL-36](SL-36-man-boobs-shorts.md) | How To Get Rid Of Man Boobs (RO-31; 3 Shorts; parent Jan24 9AM Central planned) | UPLOADED | S |
| [SL-37](SL-37-glycine-shorts.md) | Sleep Better With Glycine (RO-15; 3 Shorts; parent Dec 23 9AM Central planned) | READY: propose segments before rendering | S |
| [SL-38](SL-38-ten-exercises-shorts.md) | I'm 41. Here Are The 10 Exercises I Do Every Week (RO-32; 3 Shorts; parent Jan29 9AM Central) | READY: propose segments before rendering | S |
| [SL-39](SL-39-i-crashed-my-tesla-shorts.md) | I Crashed My Tesla Because I Didn't Trust FSD (RO-39; 3 Shorts; parent Dec 18 9AM Central, scheduled) | READY: propose segments before rendering | S |

**Will need shorts once final (no handoff yet; add one when the long-form is approved):**
* Your Belly Fat Is An Emergency (Codex, revision in progress)
* 04 Why You Should Invest More In Your Health (waiting on your pick: dry vs dereverb audio, and which length)
* The Real Reason You Don't Have Abs (reserved for Codex trial phase 07)
* Every RO-01 … RO-08 once approved

**Already have shorts (nothing to cut):** V2 (7) · V3 (11) · V4 1-Minute Ab Workout (5) · V6 3-Minute Total Body (5) ·
01 Spray Tan (6) · 02 Zepbound Update (8) · 03 Supplements (8) · The $17 Ab Wheel (5, queued Oct 27–Nov 5).
V5/V7 are follow-along workouts (no shorts needed). The Zepbound and Supplements shorts' sound match is its own existing
handoff (`handoff-20260909-audio-match-muhammad.md`, waiting on your spray-tan sound OK).

---

## LIST 3 — Ads with a finished 16:9: vertical, vertical ≤0:59, square, square ≤0:59

**Coverage today** (✅ approved · 🟡 delivered, waiting on you · ❌ owed → job)

| ad | 16:9 | 9:16 | 9:16 ≤0:59 | 1:1 | 1:1 ≤0:59 |
|---|---|---|---|---|---|
| RA-39 All American Greens L04: Gummy Bears vs. Greens Powder | [Approved R4](https://youtu.be/ErMLDcSsRNA) | AV-15 held | AV-15 held | AS-15 held | AS-15 held |
| RA-55 All American Greens: Does Your Soup Contain Toxins? | Approved R6 | Pending, not started | Pending, not started | After vertical approval | After vertical approval |
| 1 This Picture Got Me Abs (Muhammad) | ✅ | ✅ | ✅ (uploaded 09-18) | ✅ | ✅ |
| 1 This Picture Got Me Abs (Zeeshan) | ✅ | 🟡 | 🟡 | ❌ AS-01 | ❌ AS-01 |
| 2 Stop Wasting Money On Nutritionists | ✅ | ✅ | ❌ AV-02 | ✅ | ❌ AV-02 |
| 3 Stop Paying Human Trainers | ✅ | ✅ | ✅ | ✅ (R2.1 uploaded 09-16) | ✅ |
| 4 Stop Wasting Money On Supplements | ✅ | ✅ AV-03 | ✅ AV-03 | ✅ AS-02 | ✅ AS-02 |
| 5 Every Diet You've Tried Failed | ✅ | ❌ AV-04 (round 2) | ❌ AV-04 | ❌ AS-03 | ❌ AS-03 |
| 6 You're Not Too Old To Get Abs | ✅ | ✅ AV-05 | ✅ AV-05 | ✅ AS-04 | ✅ AS-04 |
| 7 In 2010 I Photoshopped My Face | ✅ (typo fix owed by Muhammad) | ❌ AV-06 | ❌ AV-06 | ❌ AS-05 | ❌ AS-05 |
| 8 AI Showed Me Two Futures | ✅ (uploaded 09-16) | ✅ (uploaded 10-01) | ✅ (uploaded 10-01) | ❌ AS-08 | ❌ AS-08 |
| 10 My Dad Bod At 38 / 40 | ✅ | ❌ AV-07 | ❌ AV-07 | ❌ AS-06 | ❌ AS-06 |
| 14 I Watched 400 Workout Videos | ✅ (HD arrived 09-16, not yet filed) | ❌ AV-08 | ❌ AV-08 | ❌ AS-07 | ❌ AS-07 |
| 9 I Tried To Get Abs With ChatGPT | ✅ (round 4 finalized 09-21) | ❌ AV-10 | ❌ AV-10 | ❌ AS-09 | ❌ AS-09 |
| 13 I Added Up What Getting Abs Cost | ✅ (round 4 finalized 09-21) | ✅ AV-11 (uploaded 10-04) | ✅ AV-11 (uploaded 10-04) | ✅ AS-10 (uploaded 10-05) | ✅ AS-10 (uploaded 10-05) |
| 15 I Was The Dad Who Swam In A T-Shirt | 🟡 (Claude final fixes in progress 09-21) | ❌ AV-12 | ❌ AV-12 | ❌ AS-11 | ❌ AS-11 |
| RA-01 The AI Trick That Got Me Abs (Claude, 57 s) | ✅ (uploaded 09-18) | ✅ (uploaded 09-18; is ≤0:59) | ✅ (same upload) | ✅ AS-13 uploaded 10-02 (`EfoVnGyAJjk`, trial ad group) | n/a (57 s master is its own 0:59) |

**Verticals (each builds full + ≤0:59)**

| job | ad | status | size |
|---|---|---|---|
| [AV-01](AV-01-ad1-muhammad-vertical-59s.md) | Ad 1 (Muhammad): the 9:16 ≤0:59 only | UPLOADED | S |
| [AV-02](AV-02-ad2-cutdowns-vertical-and-square-59s.md) | Ad 2: 9:16 ≤0:59 + 1:1 ≤0:59 | READY | M |
| [AV-03](AV-03-ad4-vertical-regrade-and-masters.md) | Ad 4: re-grade the vertical + deliver masters | UPLOADED | M |
| [AV-04](AV-04-ad5-vertical-round2-and-regrade.md) | Ad 5: your round-2 revisions + re-grade | READY | M |
| [AV-05](AV-05-ad6-vertical.md) | Ad 6 | UPLOADED | M |
| [AV-06](AV-06-ad7-vertical.md) | Ad 7 | READY | M |
| [AV-07](AV-07-ad10-vertical.md) | Ad 10 | UPLOADED | M |
| [AV-08](AV-08-ad14-vertical.md) | Ad 14 | READY (file the 09-16 HD first) | M |
| [AV-09](AV-09-ad8-vertical.md) | Ad 8: Two Futures | UPLOADED | M |
| [AV-10](AV-10-ad9-vertical.md) | Ad 9: ChatGPT (round 4 source, 09-21) | READY | M |
| [AV-11](AV-11-ad13-vertical.md) | Ad 13: Cost Of Getting Abs (round 4 source, 09-21) | UPLOADED | M |
| [AV-12](AV-12-ad15-vertical.md) | Ad 15: T-Shirt Dad | READY | M |
| [AV-13](AV-13-arms-shoulders-vertical.md) | Arms & Shoulders Home Workout (Zeeshan, ORGANIC, not an ad) | READY | L |
| [AV-14](AV-14-gat-l07-vertical.md) | Great Again T L07: Low-Fat Diet (9:16) | ON HOLD | M |
| [AV-15](AV-15-aag-l04-vertical.md) | All American Greens L04: Gummy Bears vs. Greens Powder (9:16) | ON HOLD | M |

**Squares (each builds full + ≤0:59, from the approved vertical)**

| job | ad | status | size |
|---|---|---|---|
| [AS-01](AS-01-ad1-zeeshan-square.md) | Ad 1 (Zeeshan) | BLOCKED: you approve his vertical + NEEDS DAN (still wanted?) | M |
| [AS-02](AS-02-ad4-square.md) | Ad 4 | UPLOADED | M |
| [AS-03](AS-03-ad5-square.md) | Ad 5 | BLOCKED: AV-04 approved | M |
| [AS-04](AS-04-ad6-square.md) | Ad 6 | UPLOADED | M |
| [AS-05](AS-05-ad7-square.md) | Ad 7 | BLOCKED: AV-06 approved | M |
| [AS-06](AS-06-ad10-square.md) | Ad 10 | UPLOADED | M |
| [AS-07](AS-07-ad14-square.md) | Ad 14 | BLOCKED: AV-08 approved | M |
| [AS-08](AS-08-ad8-square.md) | Ad 8 | READY | M |
| [AS-09](AS-09-ad9-square.md) | Ad 9 | BLOCKED: AV-10 approved | M |
| [AS-10](AS-10-ad13-square.md) | Ad 13 | UPLOADED | M |
| [AS-11](AS-11-ad15-square.md) | Ad 15 | BLOCKED: AV-12 approved | M |
| [AS-12](AS-12-arms-shoulders-square.md) | Arms & Shoulders Home Workout (Zeeshan, ORGANIC, not an ad) | BLOCKED: AV-13 approved | L |
| [AS-13](AS-13-ra01-square.md) | RA-01: The AI Trick That Got Me Abs (1:1 only, 57 s) | UPLOADED | S |
| [AS-14](AS-14-gat-l07-square.md) | Great Again T L07: Low-Fat Diet (1:1) | ON HOLD | M |
| [AS-15](AS-15-aag-l04-square.md) | All American Greens L04: Gummy Bears vs. Greens Powder (1:1) | ON HOLD | M |

Ads 8, 9, 13 and 15 were finalized and installed on YouTube + Demand Gen 09-16; their AV + AS jobs above now carry
the remaining vertical, square and ≤0:59 variants. Also every RA-01 … RA-16 once approved needs its square + any hook variants.

---

## In progress elsewhere: no handoffs, don't duplicate

| who | what |
|---|---|
| Codex | Your Belly Fat Is An Emergency (C1652): revision, waiting on your $0.75 motion-spend answer |
| Codex | Ad 14 trial re-edit (C1603), private; a trial, not a production ad |
| Codex (reserved) | The Real Reason You Don't Have Abs (C1653): trial phase 07's organic video; no edit started |
| Muhammad | Ad 7 typo fix + HD · Ads 8, 9, 13, 15 HDs delivered 09-16 for your check · Ad 3 round-6 re-export only if you send it |
| Zeeshan | nothing: all five batch videos finalized and filed 10-10 |
| Waleed | nothing: contract ended 09-15; his Ad 1 cut stays unfinished |
| not filmed yet | /start VSL (`handoff-20260910-start-vsl-edit-and-install.md`) · Shoot 5 long-form outlines (Zepbound tips, Future Body, Alcohol, Not Losing Weight, Lockscreen Trick, What I Eat) · M100s long-form · Members' Area intro |
