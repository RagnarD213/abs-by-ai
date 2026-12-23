AD | All American Greens Upsell 3: ACV Detox Gummies | Round 11 | Codex on M2

December 20, 2026. Name this chat "AAG WV-11 R11 ACV Detox Gummies". GPT-6.3 Astra, Max effort, Standard speed. Dan starts this round himself in Codex on M6. Edit on M2 with $vsl-edit. Deliver one private review in that chat and wait for Dan's 08 choice. Never upload elsewhere, publish or schedule. No setup, distribution, copy changes, new generation, paid credits or launch of a further round.

## Dan's decision, verbatim

> Okay let's go with your recommendations. Tight shot for 06, hands behind the bottles for 08 and compare that to the tight shot. Cut the dinner shot at 42 seconds. Give me the handoff for the next round.

Dan reviewed the [Round 10 excerpt](http://127.0.0.1:11122/). He likes the revised morning and dinner scene and wants to leave the held palm sooner. Use the Round 10 B gummies in both Round 11 versions. The only open choice is how to show the belt gesture in 08. The previous request to compare dinner with camera is complete.

## Start and sources

- Read the current project AGENTS.md, Docs/rules/video-editing.md, Docs/rules/claude-review-budget.md, shared VIDEO-RULES.md in full and the production workflow at intake. Remove only this Round 11 OPEN entry from M6 Handoffs/README.md when Dan starts it. Check current Git state and ownership. Preserve concurrent work.
- From M6 check `python3 .claude/skills/_shared/editroute/resume.py check WV-11`, `python3 .claude/skills/_shared/editroute/editroute.py where WV-11` and `python3 .claude/skills/_shared/editroute/editroute.py pick WV-11 --kind AD --round 11 --host m2`. M2 is the verified working Mac. The old Round 10 checkpoint is historical.
- Via SSH to `m2`, project `/Users/danielrose/Projects/Claude/Projects/Abs By AI`, run `python3 .claude/skills/_shared/editcap/editcap.py acquire WV-11 --title "All American Greens Upsell 3: ACV Detox Gummies" --type AD` before production. Exit 3 means wait and verify resumption in this chat. Confirm original narration and source media, then use bounded renderq work grouped WV-11.
- Work in a new `/Volumes/Extreme/_edit_work/WV-11/r11` on M2. Paths below are relative to `/Volumes/Extreme/_edit_work/WV-11`. Preserve earlier rounds, sources, pages and M6 copies. Adapt copies of recipes to fresh output paths. Check hardcoded paths and assertions before running.
- Base the comparison on `r10/ready/dinner-B.mp4`, verified SHA-256 `57537f25facf8e5d034410b1b3a6d752373efa7cbd9a7bdd73b1ab463de1cd1e`. Use `r10/R10-DELIVERY.md`, `r10/plan/{finalB,review_B,dinner,ready}.json`, `r10/recipe/{assemble,finishreel,ready,camera,hands,set}.py` and `r1/build/full/plan.json`. The final excerpt includes the stabilized nod. Earlier internal cuts differ. Rebuild changed shots from the original camera layers. Keep `r1/build/full/voice_E.wav` and the identical excerpt audio.

## Edit decisions

All times refer to the 46.51-second Round 10 review, 1394 frames at 30000/1001, 1080 × 1920. Frame ranges are zero-based with the end excluded. In 06 through 09 add 8576 to the review frame for the film frame. Keep the same review clock and length.

### 06 Dinner plate | 0:12.21 to 0:18.22 | review [366,546) | film [8942,9122)

Keep Dan tight on camera throughout in both versions. Extend the clean tight framing through the current wide portion [8989,9110) on P14. Match the incoming shot and check the P14 to P15 join into 07 for a jump, preserving the original performance. Keep the counter and products outside the crop. Use the original camera image before the counter composite so the hands stay natural through “feeling light and comfortable.” Preserve headroom, eye line, captions and grade A. No plate insert. Keep 07 Kitchen lights [9122,9309) untouched.

### 08 Two belt notches | 0:24.46 to 0:31.00 | review [733,929) | film [9309,9505)

Offer two playable versions on the same words. Match source timing, narration, grade, caption text and timing. The current wide portion runs into 08 from 07 and goes tight at film 9420, around review 0:28.16. Preserve 07 and the common tight tail. Use clean original P15 footage.

- **A · Hands behind the bottles.** Keep the wider shot and show the complete belt-buckling movement. Place the ACV bottle, Greens tub and glass in front of Dan's hands throughout the overlap. Keep his wrists and fingertips clear of the counter's back edge, with the gesture visible in the space between products. Adjust Dan's framing only as needed, with a natural join and no visible drift. Keep the approved counter layout 8, dish 1, labels, shadows and ingredients in place. Preserve glass transparency and continuous liquid motion. No swapping depth mid-gesture or moving props.
- **B · Tight shot.** Show the same performance in the established tight presenter framing with the counter out of frame. Use a deliberate cut into the line and flow into the existing tight shot. Avoid a second punch-in or a sliver of wide footage at the join.
- **Why A needs a rebuild.** In `r10/recipe/set.py`, the last step of `props()` subtracts the product image wherever the hand mask is present. `hands.py` also composites fingers over the stone. Solve both in the 08 A branch only. Keep the real hand and shirt together wherever possible and use the real product contours for foreground coverage. Simply reversing the bottle mask would still leave fingers passing through the counter. Check the whole movement, especially review 0:27.3 to 0:28.1 including frame 842 (0:28.09). The older fingertip repair at film [9374,9410) had a small uneven thumb edge. Preserve whole fingers without gaps, chopped wrists, double edges, halos or a hand suddenly appearing through a label. Leave other hand repairs alone.

### 09 Morning and dinner | return to Dan at review 0:42

Keep the live lead-in, morning greens and the existing Round 10 B dinner with two red gummies resting in the palm. Keep dinner from review frame 1141 through 1258 inclusive, film [9717,9835). Cut directly back to the synced camera at review frame **1259** (0:42.009, film **9835**), as he finishes looking up and before the prolonged hold. This replaces the last 15 dinner frames with Dan, moving the old 0:42.51 return about half a second earlier. Do not shorten the voice, captions or timeline.

Match the following camera framing from the first return frame. Check through film 9850 and 9853 for an extra cut. Avoid inserting a half-second of the old A comparison with different framing. Keep the approved card design and wording, adjusting only the exit as needed for a clean cut. Keep the small gray disclosure on the qualifying dinner footage and end it when live Dan resumes. No new dinner choice.

## Locks and delivery

- Preserve all other approvals, including the stabilized 05 smile ending right after the second nod (camera at review frame 70), 07, the 09 morning sequence, remaining film, recorded words, captions, audio, approved grade, product reveals, pricing, seal, graphics, flag and ending. Keep earlier rejected inserts out. No changes elsewhere in the film.
- Compare both exports to the approved baseline and each other. Verify identical narration, frame count and sync. A and B may differ only within 08. Verify unchanged regions, both ends of every edit, legibility and caption placement. Inspect moving picture at native size and phone size, frame by frame through overlaps and at normal speed. Check the source layers and export for smudges, shimmer, hand artifacts and incorrect depth. Keep the existing sparkle check on qualifying footage and record actual results. Keep all task-driven playback silent and preserve Mac volume.
- Follow current production xreview requirements for the exact new exports, with private Astra and Neon audiovisual checks and direct subscription Opus for this upsell under the standing review rules. Round 10's corrected excerpt had local checks only after automatic approval review blocked its external recheck. Do not resubmit that blocked request, bypass a denial or claim earlier checks cleared new files. Record any unavailable check honestly and finish permitted independent work. No Fable or paid credits.
- Serve a fresh private local review on M2, mirrored to M6. Keep port 11122 and previous pages intact. Make 06, 08 and 09 easy to jump to. Move all comparison controls, saved-choice keys, links, replay ranges and decision text to **08**. Give Dan a synchronized A/B switch and replay with the surrounding spoken context. Previewing an option must leave his choice open. Test both variants, jumps, seeking, replay and sync on both Macs, desktop and phone layouts. Leave playback paused with sound ready for Dan.
- Save the edit decisions, source map and verification results in r11. Release the edit slot for review, verify the M6 notification, and deliver the private link first in Dan's chat with short watch ranges, the recommended 08 option and the two wrap-up boxes. Wait for Dan to choose. No publication, scheduling, distribution or next-round launch.

## Starter for Dan

AD | All American Greens Upsell 3: ACV Detox Gummies. Name this chat "AAG WV-11 R11 ACV Detox Gummies". Use GPT-6.3 Astra, Max effort, Standard speed. Read and execute /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/video-editing/WV-11-round-11-Codex-M2.md with $vsl-edit. Start now. Edit on M2. Use the tight shot for 06. For 08 compare my hands behind the bottles against the tight shot. Keep the Round 10 gummies and cut back to me at 0:42. Preserve everything else I approved. Deliver the private review and wait for my choice. Never upload elsewhere, publish or schedule.
