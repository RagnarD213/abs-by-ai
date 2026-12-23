# GAT Upsell 3 AD R3

AD · Great Again T Upsell 3: Electro-Creatine (WV-06) · November 21, 2026

**Start now in a new Codex chat. Suggested model: GPT-6.2 Sol, High.** Dan asked for this handoff after choosing the Round 2 assets. The next chat owns the full film and works on the M2. The [Round 2 review](http://127.0.0.1:9916/) is the selected-asset reference.

## Start on the M2

- M2 project: `/Users/danielrose/Projects/Claude/Projects/Abs By AI`. Work folder: `/Volumes/Extreme/_edit_work/WV-06/`. From the M6 use `ssh m2` or the project’s `.claude/skills/_shared/editroute/resume.py run WV-06 -- …`. Keep job I/O on the M2.
- Read live `AGENTS.md`, `.claude/skills/_shared/VIDEO-RULES.md`, the ad-editing skill, and the [original transfer](handoff-20261120-wv06-transfer-to-codex.md). Read `round3/owner-inputs/dan-request.txt` and `decisions.json` on the M2. The Round 3 decisions supersede the Round 2 suggestions and the old pause note. The overnight batch for Round 1 remains terminal.
- Check ownership with `resume.py check WV-06`, acquire the M2 edit slot as Codex for this round, and post the plan to the existing ETA helper. The slot was released after Round 2. Use a separate Round 3 work area and keep the existing review playable.
- The current cut is 444.6108 s, 1080×1920 at 30000/1001. Use W1 Wood Kitchen, Matched colour, House Bass and the accepted house key. All 13 keyed plates A–M have plate-export receipts. Reuse the take map, dialogue timing, pacing and framing. Burn the corrected captions from `film/recipe/captions.py`. The late research and guarantee captions were restored against the isolated film audio. Preserve the recommended cards, existing study cards, guarantee and multi-package offer while replacing the two product-only full-screen treatments. Exclude the unselected optional graphics and clips.

## Locked edit decisions

Times below are on the 444.61-second cut and should follow the spoken cues.

| Beat | Selection and source |
| --- | --- |
| **SB1 · about 1:45–1:48** | Add the Storyblocks plate-loading insert on “you can lift more weight.” Approved Storyblocks item **353105834**, [Add a plate](https://www.storyblocks.com/video/stock/close-up-athletes-hands-put-heavy-metal-plates-on-barbell-bodybuilding-powerlifting-weightlifting-353105834). Cue 105.038–107.958 s; select the clean portion with the plate visibly going onto the bar. |
| **P01 · 4:16–4:23** | **P-A** at the product reveal. Use the real tub next to the mixed drink. Source `round2/product/P-A/push.mp4`. Picture slot 256.0892–263.0628 s. Keep the product name reveal on its spoken cue. |
| **P02 · 4:25–4:34** | **P-B** on the ingredient line. Use `round2/product/P-B/push.mp4`. Left to right the illustrative dishes are creatine monohydrate, sodium, potassium and magnesium. The checked context runs the product insert 265.2316–273.64 s, then returns to Dan. The original P02 card lasts to 275.0414 s; remove it for the entire original slot so it cannot flash back in. |
| **X1 · 4:39–4:40** | Use `round2/veo/X1-review-base.mp4`, conformed from `X1F-api-t1.mp4` native frames **0–28**. Verified approval context 278.790–279.991 s, on “It mixes perfectly.” The approved excerpt is the quick initial pour. Return to Dan for the intervening line. |
| **SB3 · about 4:44–4:46** | Add the approved Storyblocks lemon-water close-up as illustration on “A cold lemon drink.” Item **353895348**, [Cold lemon close-up](https://www.storyblocks.com/video/stock/the-freshness-of-lemon-slices-in-clear-water-closeup-action-citrus-natural-drink-with-a-lot-of-vitamin-c-concept-of-healthy-and-fresh-353895348). Cue 283.570–285.783 s. Keep a clean cut back before R01. |
| **R01 · 4:46–4:50** | Dan’s only workout insert is the **shirtless overhead press**. Start with verified real clip **B0449**, where Dan is poolside and seated, pressing two dumbbells overhead. This is the source for the same shirtless press requested for the Great Again T VSL; the library calls it a seated dumbbell overhead press. The reviewed leg press is superseded by Dan’s last sentence. Source and framing reference below. |
| **R02 · 4:50–4:55** | Dan approved the after-state prospect **hammer-curl frame pair**, `round2/prospect/R02/START.png` → `END-v4.png`, on the last critical reps line. Generate and review motion from this exact pair. |
| **R03 · 4:58–5:04** | Dan approved the after-state prospect **fitted-tee frame pair**, `round2/prospect/R03/START.png` → `END-v2.png`, on the broader shoulders/chest and arms line. Generate and review motion from this exact pair. |

**Workout source.** B0449 lives at `/Volumes/Extreme/_asset_library_stage/Abs By AI - Video Asset Library/03 B-Roll - Real Footage/dan-filmed/B0449_dan-seated-dumbbell-overhead-press-poolside_16x9_9s.mp4`. Library SHA-256 `736bd06e675f8aa8258e1ef0d60b5ee0474be6b710e309167598121a3ae92049`. Its decoded contact sheet shows Dan shirtless, seated, with both weights visible through the overhead motion. Use a full active rep; around 1.02 s into this source is a starting point. The VSL job’s `/Volumes/Extreme/_edit_work/WV-03/round9/sources/press-vertical.mp4` and `round9/recipe/real_sources.py` are framing references. Reframe against the actual upsell caption placement, keep the weights in shot at lockout, colour match it, and verify the result. The identified footage uses dumbbells. No standing barbell military-press clip matched the library search.

**Optional choices.** Use SB1 and SB3 only. Drop SB2 and optional AI1/AI2. Keep the new prospect scenes as the two approved workout-block replacements. Leave the remaining beats on Dan unless a selected existing graphic covers them.

## Build and deliver

1. Use the Storyblocks connector to retrieve the licensed originals for the two selected IDs. These were shortlisted in Round 2 and are now approved for the edit. Save the full originals and license receipts in Round 3 job storage under the usual private handling. Check the exact preview content before setting final in/out points. Mute stock sound, colour-correct the selected footage, and inspect the exact final composite. Preserve the viewed proportion and action in portrait.
2. Re-verify the R02 and R03 endpoint hashes/stamps and attempt Google Flow on the subscription first. Use the existing motion wrapper and its current runbook, with the exact approved pairs and matching frame specs. Independent motion checks must clear anatomy, grip, actual rep, still-background continuity and natural movement. Archive every generated original and record approvals. Show the two checked motion shots in context for Dan before full assembly under the existing approval rule. Dan approved the pictured endpoints, and there is no motion yet. Initial generation spend to date is $3.60 from the six archived drink takes. The earlier Flow access limitation was specific to that chat. See `round2/decisions/flow-access.txt` and `round2/veo/archive-receipt.json`. Add `AI-GENERATED` on the two prospect inserts and keep it clear of his face and exercise action.
3. Prepare a Round 3 manifest from the existing `film/work/graphics_manifest.json`. The renderer reads the active `graphics` entries, so filter those rows as well as recording `plan` flags. Replace P01/P02, R01/R02/R03 and add selected X1, SB1 and SB3. Keep `film/work/edl/edl_tight.json` and the accepted picture/voice inputs. The audition helper `round2/context.py` shows how to override active layers without changing the source manifest. Record exact sources, hashes and true frame ranges for each insert. Conform the selected footage to BT.709 at 1080×1920 and 30000/1001 without artificial end holds.
4. After the remaining motion approval, run the full W1 build through `renderq.py run --group WV-06`, with full placement and a versioned output under `round3/`:
   ```bash
   FULL_PLACE=1 python3 .claude/skills/_shared/renderq/renderq.py run --group WV-06 --label wv06-r3-full -- \
     python3 /Volumes/Extreme/_edit_work/WV-06/film/recipe/render_film.py W1 --t0 0 --end 444.6108 --out "/Volumes/Extreme/_edit_work/WV-06/round3/GAT Upsell 3 AD R3 - Full Film.mp4"
   ```
   Select the prepared Round 3 manifest in the renderer before launching. Snapshot the original inputs and prevent accidental rebuilds from silently re-enabling optional assets.
5. Run the shared exact-file audio gate with the untreated lav baseline, picture/chroma and head clearance, continuity and freeze checks, full delivery gate, and an independent full-film review. The previous first-minute mix had House Bass tone and early-decay flags. Report what the new exact-file gates actually find and keep the user-selected voice and thresholds intact. Verify every insert and boundary, captions, package pricing, and the end instruction pointing to the button below the video.
6. Deliver the checked full film via the managed review server mirrored to the M6 and as the hash-identical copy in `Videos to Review/`. Test HTTP media ranges, picture, seeking and silent playback, then leave the players paused and sound-ready. Include the changed watch ranges in the delivery message. Set the edit queue to `delivered` only on checked full-film delivery and release the slot. Scope ends at review delivery. No upload, scheduling or covers.

`round3/owner-inputs/approved.sha256` pins the already accepted inputs. From the M2 job root, run `shasum -a 256 -c round3/owner-inputs/approved.sha256`.

## Ready-to-paste prompt

> AD. Name this chat “GAT Upsell 3 AD R3.” On the M2, take over WV-06 Great Again T Upsell 3: Electro-Creatine. Read AGENTS.md, the shared VIDEO-RULES.md, and Handoffs/handoff-20261121-wv06-round3-full-render.md. Run the handoff through the checked full-film review. Use P-A at the reveal, P-B for the ingredients, X1 for the drink, Storyblocks SB1 and SB3 only, and the shirtless poolside press for R01. Generate and check motion from my approved R02 and R03 frames and show any motion approval required by the workflow before assembling the film. Keep the current pacing, Matched colour, House Bass and the approved key. Deliver the full review, run the gates and independent review, and update the edit queue. Do not upload, schedule or make covers.
