AD | All American Greens S02: Are Vegans Healthier? | Round 5

# Final edit round · Original greens counter and three camera moves

2026-12-20 • OPEN for Dan to start in Codex on the M6 • GPT-6.3 Astra, High
Chat name **AAG S02 R5 Greens Pans**. Job `RA-44`, one native 9:16 ad. Dan starts this round himself. No Round 5 production or clip selection has been made. Final edit round means a review cut. Dan has reserved the clip choice and approval of the finished ad.

## Dan’s decisions

> Yes, remove the green tablets from the old counter too. Let's keep the old counter and improve the realism without changing the arrangement. Give me three new clip options at 0:11 and the handoff for the final round.

> For the green superfoods clip I don't like any of them. I feel like they all look kind of scattered and AI-generated. Also I don't like the green tablets, which kind of imply we're going to sell them as a supplement.

> Give me three more alternatives for this clip in the last round, where it looks less AI-generated, more like real green superfoods on the counter. Maybe if we just pan through the green superfoods on the previous counter, if we go with that, I feel like that would look better than this. This looks like AI-generated stuff at 11 seconds here and we got to make it look real. Title capitalization and end screen look good.

Use one fixed layout. All twelve Round 4 alternatives and all three Round 4 close-ups are out. Do not present new counter choices. The Round 4 request to include five foods is superseded. Remove every green tablet, the small terracotta tablet bowl and the corresponding shadow. Do not replace them with pills, loose chlorella, a different ingredient, another dish or a product. Restore continuous stone and the neighboring shadows through that small opening. Do not move anything else to fill it.

## Verified location and source of truth

Work on M6 in `/Volumes/SSK SSD/_edit_work/RA-44/r1/`. When Dan starts, create sibling `r5/` here and work there. Treat `r3/`, `r4/` and all previous pages as read-only. Use the exact paths below relative to this root.

- **Counter** comes from Round 3b. The “Previous counter” comparison on the [Round 4 page](http://127.0.0.1:14246/#counter0) is `T05`. Check `r4/review/old545.jpg` and `r4/review/old580.jpg` at 18.19 and 19.35 seconds, and `r4/review/old.mp4` for movement. Source plate `r3/gen/codex_A5.png` (1294 × 1294) → `r3/recipe/layers3.py` → `r3/layers/T05.png` → `r3/recipe/assemble3.py` layer, counter and punch functions. Use the original detail, never a blown-up crop of the ad. Reconstruct detail from matching real footage or matched high-resolution views for any close-up the original cannot support. Round 3b reference `r3/out/RA-44_R3_T05.mp4`, SHA-256 `21fec79824fc71151c056f88589848320547bedfb76861a49f225f6036a9a4aa`. Its juice clip and its lower-case titles stay out.
- **Everything locked** comes from `r4/out/RA-44_R4.mp4`, SHA-256 `1c6d5b422fb0408b4f6736b4c3413bbe848e271da6e02976ec0d3d8963176ca3`. This is the timing, audio, opening, sip and graphics reference. Its new green counter is wrong for Round 5. See `r4/recipe/assemble4.py`, `harness.py`, `verify.py`, `context.py` and `r4/work/list.txt`. Adapt copies in r5, including all hard-coded output paths, IDs and captions. Avoid rebuilding the approved graphics.
- Old counter original SHA-256 `9c6e28007dd90c7e5a2a81f741f23922b3df8bdd8a66ecc6f3fc0bf9a221aa9d`. Its transparent layer SHA-256 `520b69c3249cf52b00eebf1ceffbf24892c68ae7800648578512087896b585d0`.
- Presenter is Dan’s real C1994 take, `key/plates/P3_fg_straight_alpha_ungraded.mov`, same house grade A, kitchen, framing and motion. Check `plan/edl.json`, `key/pieces.json`, `look/colour_work/ra44_comp.py`, `r3/ref/window.json` and `r3/layers/layers.json`. **Watch the rear edge.** T05 is at y 1603.6 before the punch. The 673 cached presenter frames in `r4/work/native/` stop at y 1566. Rebuild the needed full-height plate from the original if using that path. Never leave an empty band, stretch the kitchen or shift the chosen layout to compensate.

## First, restore the chosen counter

Keep the generously filled wicker basket of whole artichokes at back left, loose leaves at far left, terracotta wheatgrass tray at back right, dark stone spirulina bowl at front left and loose broccoli sprouts at front right. Keep their proportions, overlaps, height, spacing and silhouette. On the 1294 square source the **small shallow bowl at front center**, approx x 570–896, y 972–1157, contains the tablets. Mask its actual contour and shadow carefully, protecting the overlapping stone bowl, basket, tray and fine sprout roots. This is the only removal.

Improve the composite in place. Match the approved opening quartz color, texture and front edge while retaining the selected arrangement. Match the lens softness and grain to the hands and face. Add believable contact and soft reflections where needed, remove pink fringe from the wheatgrass, and avoid too-perfect powder or repeated grass texture. Preserve the quantity of food. Check the old and new versions overlaid at frames 545 and 580 and the first, last and hand-crossing frames of every return. Keep Dan’s exact punches. No reframing to disguise cutoffs. Check edge contamination and dark clothing at native size, also with shadows lifted.

## Three new shots at 0:11

Use this same corrected, abundant setup in all three. These are three camera moves to produce, not approved clip picks. **1 is the initial recommendation** because the viewer can recognize the same basket and tray immediately after the cut. Let each shot show a natural portion of the arrangement. A close-up need not squeeze every ingredient into the frame.

1. **Basket to wheatgrass.** A low, gentle rightward glide starts on the layered artichoke leaves and woven rim. Reveal the neighboring wheatgrass in its clay tray. Start near the junction so the move stays short and unhurried.
2. **Sprouts to wheatgrass.** From the right side of the same setup, start at sprout height. Tilt up and ease forward past the loose sprouts to the living blades behind them. Use a restrained change in focus that follows the move.
3. **Pull back from the basket.** Start at a high three-quarter angle on the whole artichokes. Drift backward on a shallow diagonal to reveal the nearby dark bowl, sprouts and grass in the existing arrangement. Let the closing view lead into Dan’s wide shot.

No tablets, packaging, person, hands, extra produce, liquid, bottle, glass, blender, pouring or mixing in any of the three. The unchanged later smoothie sip is separate. Food stays planted. Maintain the single light source, counter plane, contact, shadows and natural relative motion of the front and back rows. No drifting ingredients, AI morphs, still-image slides, floating cutouts, focus pulses or magenta. No supplement-style powder hero shot. Do not recycle the scattered Round 4 plates. Use the private library search first, look for matching real material, and use the corrected counter as the exact visual reference for any needed generation. If generating, prepare aligned start and end views together, preserve the food geometry, and use included subscription credits only. Verify live balance and displayed cost before Flow submissions. No paid fallback. Archive all generated outputs, including failed and unused versions, in `07 AI Generation Source Archive`. Keep comparisons blind.

## Frame-accurate assembly

One 1080 × 1920 Rec.709 file at 30000/1001, 1,592 frames, 53.120 seconds. Use zero-based inclusive frame numbers.

| Frames | Required picture |
|---|---|
| 0–332 | Unchanged junk mountain, counter and presenter. |
| 333–383 | New full-frame insert for all 51 frames. Hide the 12.646 s join completely. Keep “green superfoods.” in the same position with its outline. |
| 384–722, 785–1015, 1189–1291 | Corrected original counter on actual footage throughout, wide and tight, same punch timing at 19.15, 23.29, 31.29 and 41.25. |
| 723–784 | Exact Round 4 smoothie sip and gray disclosure. |
| 1016–1188 | Exact approved green-and-gold phone panel including “In the Next Video:” |
| 1292–1591 | Exact approved 300-frame waving flag end screen including “Tap the Button Below” / “to Start the Next Video.” |

Copy locked spans from Round 4 where possible. Verify decoded equality of all 868 locked frames against that export. For reuse see `r4/work/opening.mp4`, `r4/work/sip.mp4`, `r4/phone/next_as_built.mp4` and `r4/phone/endflag_as_built.mp4`. Stream-copy the entire Round 4 AAC track, voice and music including the fade. Verify all 2,491 audio packets and timestamps. AAC payload SHA-256 `262bc32991c098062f2745d9a3915878152f53f4f1d51ee3e8fcdbe8db795027`. Reference mix `audio/options/E_r3bed.wav`. Video stream first. No word changes or new copy.

## Run and deliver only when Dan starts this chat

Read current AGENTS.md, the full shared VIDEO-RULES.md, video-editing, ai-generation, ads, publishing and claude-review-budget packs, the ad-edit skill and Handoffs/video-editing/00-RULES.md. The decisions above supersede earlier conflicting round instructions. Resolve the existing M6 job via resume.py check and editroute.py pick. Acquire the RA-44 edit slot before production, wait if occupied, update the queue in progress, and use renderq. Verify narration and assets. Follow the project’s private asset plan, source and delivery checks for all placements. Compare with the approved same-shoot *All American Greens S03: Can This Green Powder Fight Hunger?* in the M6 project's `Codex Ad Videos/All American Greens S03 - Can This Green Powder Fight Hunger - RA-45/R6 Full Cut/`. The exact reference frame is also in `r4/ref/approved.png`. No Fable.

Perform fresh silent checks on all three moving choices at phone and native size and on the complete export. Declare the generated smoothie man under ai_people with a live camera reference as in `r4/checks/plan.json`. Food-only close-ups and presenter footage have no AI labels. Run fresh audio, watch, independent visual and delivery gates for ad9x16 and the current private xreview route for ads, direct subscription Opus plus assigned audiovisual checks. Never reuse Round 4 verdicts. Review exact copies in `~/ew/RA-44/r5/` using round 5, EDIT_REVIEW_JOB=RA-44, XREVIEW_NATIVE_WINDOWS=1, XREVIEW_SMALL_WINDOWS=1 and XREVIEW_WAIT_FOR_CLI=5400. If the reader rejects a large window, the local `r4/recipe/review_windows.py` method shortens segment targets to six seconds while verifying every original packet. Verify the actual review receipts and resolve findings. Keep playback silent during checks. Pause and verify before leaving normal owner sound enabled.

Show the **whole ad** with the strongest new clip loaded, three numbered playable 0:09–0:14 samples including the cut back to the chosen counter, and matching before/after stills and motion at 0:17–0:21. Label the old stills clearly as the comparison only. One private M6 page on a fresh free port. Preserve previous links. No new counter vote. Confirm seeking, every choice, normal owner playback readiness, and the full-ad hash. Copy the checked cut to `Videos to Review/AAG S02 AD R5 - original greens counter.mp4` and verify. Update the queue, board and handoff index, notify Dan on M6 and in chat with the link and time ranges, then release the slot with --review. Stop for Dan’s clip choice and final review. No automatic new round, finalization, setup, upload, campaign changes, alternate formats or publication.

## Ready-to-paste starter

```text
AD | All American Greens S02: Are Vegans Healthier? | Round 5
Name this chat "AAG S02 R5 Greens Pans". Start now on the M6. Read and execute /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/video-editing/RA-44-round-5-original-counter-and-three-pans.md. Keep the original Round 3 counter arrangement, remove the green tablets and their bowl, and improve the realism. Make three new food-only clips at 0:11 on that same counter. Preserve the approved graphics and end screen, junk food opening, smoothie shot, voice, music and timing. No Fable. Show the whole ad and all three playable options on one private page, then stop for my review.
```
