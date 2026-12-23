CONTENT (SFL). First Time At The Gym SFL R1.

# Three standalone Shorts from approved RO-37

Registered 2026-11-02 after Dan approved "I'm 41. Here's What I'd Do If I Walked Into A Gym For The First Time" R4 and its thumbnail. Registration only: no Shorts editing has started.

Source: `claude edited long form content/27 - I'm 41. Here's What I'd Do If I Walked Into A Gym For The First Time/I'm 41. Here's What I'd Do If I Walked Into A Gym For The First Time | claude round 4 | 16x9 | RO-37.mp4`, SHA256 `5310603b118c74cb35d1eaa780d50820b3fac396745e4c2d9f01fcfc402a94f1`.

First propose three strong standalone lessons, showing each proposed title and its full word-for-word transcript in cut order, exact source ranges and any needed pickup line. Possible topics, not selections: why 15 minutes every day beats an hour twice a week, the exact day-one workout, why machines and cables only, nobody at the gym is watching you, walk between sets.

Gym footage from the October 23 shoot (no kitchen). Parent is planned for Friday January 1, 2027, 9 AM America/Chicago (`Docs/RO37_SETUP_RECEIPT_20261102.md`). No Short releases before the parent is actually public; January slots are phase 3 (`Docs/SHORTS_RELEASE_CALENDAR.md`).

## Starter prompt

CONTENT (SFL). Name the task First Time At The Gym SFL R1. Read current VIDEO-RULES, `.claude/skills/shorts/SKILL.md` and `Handoffs/video-editing/SL-32-first-time-at-the-gym-shorts.md`. Propose three standalone segments with full transcripts and stop for Dan's picks before rendering. Reuse the approved parent look and voice. Opus 5.5, high effort.

## Round 1 segment proposal (2026-12-22, Claude, chat "First Time At The Gym SFL R1"): DAN PICKED A, B AND C

Nothing rendered, generated or registered in the edit cap. Dan asked to stop for picks before rendering; that overrides the November 16 straight-to-vertical-drafts default for this job. Parent SHA256 re-verified on the Extreme copy. Times are seconds in the R4 master, checked against the parent's clean voice track (`round4/voice_A_r4.wav`, on the M2); lock exact frames at build. No pickup line is needed for any of the three.

| Pick | Working title | Parent ranges (s) | Length at 1.0x |
|---|---|---|---|
| A | Your First Day At The Gym: The Exact 15-Minute Workout | 0.00-8.28, then 148.48-193.80 | about 54 s |
| B | 15 Minutes Every Day Beats An Hour Twice A Week | 42.20-88.80, then 466.30-469.75 | about 50 s |
| C | New To The Gym? Only Use Machines And Cables | 346.90-384.90 | about 38 s |

**A.** If I walked into a gym for the first time today, I wouldn't bench press, I wouldn't squat, and I wouldn't do a two hour workout. Here's exactly what I would do instead. [Skip 0:08 to 2:28.] First, get on the bike and ride for five minutes to warm up. Then I go to three machines, the leg press, the chest press machine, and the seated cable rows. On each machine, you're going to do one easy warm-up set of 10 to 15 reps. Then you're going to do two working sets of 8 to 12 reps. On every rep, take two to three seconds on the way down and then explode up. That's it. That's your whole workout and it takes about 15 minutes. Then come back tomorrow and do it again. Now you might be thinking, wait a minute, I'm doing the same exercises every day. Yes, you're gonna do the same three basic exercises every day. Is that ideal physically? No. But right now, keeping it simple is more important than doing the perfect workout. And these three exercises will give you an effective total body workout in just a few minutes.

**B.** ~~But~~ 15 minute workouts done every day beat hour long workouts done twice a week. And here's why. Number one, you won't get sore with 15 minute workouts, even if you do them every day. When you only do 15 minutes, you're not gonna wake up the next day so sore you can barely walk. So nothing stops you from coming back tomorrow. Second, you won't dread the next workout. An hour in the gym feels like a chore. You're sitting at work thinking about it, and you're already looking for a reason not to go. But 15 minutes doesn't feel like a chore. 15 minutes is easy. Third, you can actually do 15 minutes every day. Even on your busiest day, you can find 15 minutes. But an hour twice a week, that's the plan that gets skipped. Something comes up at work, or you're tired, you get home late, and all of a sudden, you haven't been to the gym in two weeks. [Skip 1:29 to 7:46.] Get into the gym, do your 15 minutes and then do it again tomorrow.

**C.** ~~Next,~~ only work out with machines and cables. Machines and cables are the lowest risk, simplest way to start. You can add barbells and dumbbells later if you want to. But you don't need them to get started. I've been lifting for 20 years and I still never do high-risk barbell lifts like deadlifts. Never. Here's why this matters so much when you're new. An injury when you're first getting started is probably gonna be the end of your fitness journey. I'm just keeping it real with you guys. That's the most common reason why people quit or take a long time off. You get hurt, you're out for a few weeks, and the habit you just built is gone. And a lot of guys will never come back. So when you're new, the safest exercises are the right exercises.

- **Picture source:** the talking rolls C1894, C1895 and C1897 are native portrait, on the M2 Extreme in the October 23 shoot folder. Rebuild from them with the parent's grade, voice and keyed backgrounds instead of cropping the 16:9 master, which has burned graphics. Parent recipe: M2 `/Volumes/Expansion/_edit_work/RO-37/round4/` (`edl4.json`, `bg_plan4.json`). ⚠ That is Seagate: copy what is needed to the Extreme, check hashes, write nothing back.
- **A, whole movements on file:** bike B0566, leg press B0621, chest press machine B0678, seated cable row B0648. All real footage of Dan, 4K landscape. View each in motion before use.
- **B:** the parent's two approved AI clips (sore on the stairs, desk with gym bag) are candidates and need the current disclosure line.
- **C:** show machine and cable reps; no deadlift demo.
- **Overlap to keep apart on the calendar:** B with "Belly Fat 3: Work Out Every Morning, Not 3 Times A Week" (Dec 31); C with "The Only 5 Machines You Need" (DS-98, Jan 25).
- **Left out:** walking between sets (12 s here, and DS-103 is a dedicated Short on it); nobody is watching you (about 20 s, thin on its own).

## Dan's picks (2026-12-22)

"Cut all three". A, B and C approved as proposed, including the two struck words. Reuse the approved parent look and voice (his starting instruction), so no colour or voice alternatives in Round 1.

## Build prep and state (2026-12-22, same chat)

- **Slot:** both Macs full. SL-32 is registered on the M6 from the original chat and holds its place with `editcap.py wait SL-32` in the background. No separate queue worker (Dan's 2026-12-22 same-chat rule). `editroute.py wait` refuses chats; `editcap.py wait` exits 3 on a busy lock (`Errno 35`), so rerun it on that error only.
- **Clip check on A's four exercises (still frames every 0.6 s, not yet watched in motion):** B0566 from 8 s, pedalling throughout; B0621 from 3 s, on the sled, but a second man is on the next machine and Dan looks at the camera in places, so pick the trim on dense frames and crop the man out if the rep allows; B0678 from 4 s, seated chest press; B0648 from 2 s, whole rows with a man at far left, crop him out. All four are dark as stored: apply the parent's gym B-roll grade.
- **Recipe start point:** `shorts/reference/softblue-sl36/` for the vertical build. Presenter from the portrait rolls with the parent's grade F ("Deep And Vivid") and voice A (`round4/voice_A_r4.wav`). The parent's refined mattes are in M2 `RO-37/round3/matte2/`.
- **Exact next action:** when the wait exits 0, run `editcap.py acquire SL-32`, get the work folder from `renderq.py workdir SL-32`, fetch the ranges and check hashes, then plan shots.
