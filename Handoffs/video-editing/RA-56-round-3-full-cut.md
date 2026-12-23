AD | All American Greens L09: Is Your Pan Poisoning You? | Round 3

# Full landscape ad from Dan's Round 2 picks

**State (2026-12-23): approved and finalized.** Dan: "Approved. Gemini handoff for setup". Setup belongs to Gemini: [handoff](../handoff-20261223-ra56-aag-l09-gemini-ad-setup.md). Filed under `Claude Ad Videos/All American Greens L09 - Is Your Pan Poisoning You - RA-56/R3 Full Cut/`. The note below is the state before approval.

**State (2026-12-22): built, waiting for Dan's review.** Review page: http://127.0.0.1:10156/. Film: M2 `/Volumes/Extreme/_edit_work/RA-56/r3/film.mp4`, 2:43.8, sha256 `fd1f2c5ed0c5e439c5e1433630b4a15213f478a54c19227d6fda1a3182ad9335`. Changes continue in the same chat ("AAG L09 AD R3").

## Round 3 result

- The approved opening keeps its picture, sound, words and picks. Only its caption timing changed (every caption now starts with its first word, `recipe/capsync3.py`).
- The caption at 0:38.9 is "to high." because Dan's script says "We crank the burner to high". It sounds the same as "too high" and every transcript gets it wrong. Never change it from a transcript.
- A chopped scrap of "day" at 1:49.44 (head of the invite take) is replaced with room sound in `recipe/sound3.py`. Whisper, the audio gate and the join check all missed it. Neon heard it. `joins.py` style check: look for voice between a join and the first word.
- New stock clips after "bad news": aisle recropped (Christmas tree), shampoo 8830106, spraying 7913071, microscope 3196600, jogger library B0098. Values in `plan/body-clips.json`, the first set in `plan/body-clips-early.json`.
- G03 and G04 start a third of a second before their headline (`recipe/cards3.py`, `gfx/r3/`).
- Rebuild order: `_scratch/fixall.sh` (everything) or `_scratch/fixcap.sh` (captions in the opening only), then `chka`, `chkb`, `chkf`. The body picture is stream copied, so it stays identical when only the opening changes.
- After approval only: file under `Claude Ad Videos/`, mark `finalized`, write the Codex setup handoff, register keepers with `clip_library.py add`.

## How this round started

Dan starts this round himself after he picks on the [Round 2 review page](http://127.0.0.1:9956/). This file starts nothing by itself. Continue in the original chat ("AAG L09 AD R1") if it is still open. Otherwise use Claude Opus 5.6, High. Claude is the editor by Dan's choice, and the edit imitates Codex's All American Greens style (`plan/CODEX-STYLE.md` in the job folder).

## What Dan has decided

- Round 1, his words: "for the counter, I like 3 the best, but I want you to show me a few variations of 3 where it's blocking slightly less of my body." "Let's go with C: warmer, more contrast for the color." "Generate both options for all four AI clips."
- **Settled:** colour C.
- **Open until he answers Round 2:** the counter version (3B, 3C, 3D, 3E, or setup 3 as it was), Option 1 or 2 or no clip for each of the four AI clips, and the opening. Paste his reply here word for word before any production.

## Dan's Round 2 reply (2026-12-22, word for word)

> Is Your Pan Poisoning You, round 2
> Pans on the counter: 3C. Open Middle
> AI clip: the empty pan starts to smoke: Option 2
> AI clip: he leaves the pan to get the eggs: Option 1
> AI clip: the stove fan pulls the steam up: Option 2
> AI clip: the push-up and the dog: Don't use either, use existing AI clips of prospect dad bod guy making face after eating egg whites then struggling when jogging
> Opening with these picks: approved
> Notes:

Built from it: the approved opening stays frame for frame. The push-up slot is now library clips A0402 (egg whites) on "Listen, if you've been trying hard" and A0400 (sidewalk) on "to get in shape, but it's been a struggle".

- He has not commented on the voice (E is in use) or on the Round 1 previews of the rest of the ad. The Round 2 page says both stay unless he objects.
- If he leaves a choice blank after his review: counter 3C, smoking pan Option 2, egg walk Option 1, stove fan Option 2, push-up Option 2.

## Where everything is

- Job RA-56 on the **M2**, `/Volumes/Extreme/_edit_work/RA-56/`. Use `ssh m2`, never an M6 mount. Read `RESUME.md` there first. Leave `review/` (Round 1) and `r2/review/` (Round 2) unchanged and make `r3/` for new exports.
- Every resume: `editroute/resume.py check RA-56`, then `editcap.py acquire RA-56` on the M2. Round 2 released its slot for review.
- Round 2 opening: `r2/review/opening.mp4`, 1883 frames, 62.83 s, sha256 `98dc73306f4310f24dbda3ee40c4314ff601630a6bc32387fa8eaa55657b0278`. It uses colour C, counter 3C and the default clip picks above.
- AI clips in the ad: `r2/review/ai/A{1..4}{p,q}.mp4` (p is Option 1, q is Option 2). Finished frames per clip: `work-r2/ai/<key>/`. Source takes, scripts (`conform.py` holds the exact take, start frame and grade of every clip) and the repaired takes: `gen/ai-r2/`. The push-up clips now come from the calmer takes `A4p1` and `A4q1-nocollar`. The first ones (`A4p2`, `A4q2`) shimmered in the hair on the fast head drop: do not go back to them.
- Counter versions: layers in `sets/r2/{now,3B,3C,3D,3E,plates}.npy` (3A, the same pans with only the crop, was dropped because it still covered 32% of him), playable tests in `r2/review/sets/`.
- Builder: `recipe/film2.py`. It holds the new framing (more of his body, lower counter) and colour C. `film2.py dan open|body SHOT...` draws him, `film2.py mix OUT LAYER open|body A B` exports. AI clips go in through the `CLIPS` variable, see `_scratch/open2.sh` and `_scratch/ctx.sh`. `plates` is the covered foods layer, already moved to the new framing.
- Checks: `recipe/filecheck2.sh` (cuts, hair room, stray marks, sound). Page: `recipe/page2.py`.
- Round 1 page stays at http://127.0.0.1:9859/. The link serves a cached copy, so rerun `review_server.py 9956 .../r2/review` after any page change, and name every file in the page itself or it is not copied.
- Rest of the ad: 2866 talk frames, then the flag end screen. Whole ad about 2:44. Plans: `plan/body-shots.json`, `plan/body-clips.json`, `plan/body.json`. Captions: `audio/captions.ass` and `audio/body-captions.ass`, compared word for word with the script in Round 1.
- Cutouts: `key/plates/` is full quality for the opening. `key/draft/` is a quick draft for the rest and must be redone at full quality.
- Answer keys for the shuffled options (`gen/key-private.txt`, `ai/rv-key-private.json`) stay hidden unless Dan asks. Do not tell him which AI made which picture or clip.

## Still to do in the full render

1. Apply his picks. A new counter pick means one new `mix` of the opening. He does not need redrawing.
2. Redo the cutout for the rest of the ad at full quality, then draw it with `film2.py dan body`.
3. Shorten the pause at body frames 1159 to 1177 by about 7 frames, then redo captions and cuts after it. The push-up clip sits after that point, so move its slot (2138 to 2248) by the same amount.
4. From the Round 2 reviews: tighten the cutout edge slightly at his neck and ears, and remove the faint gray fringe on the right side of his hair in the tight framing, without thinning the hair. If the hand still feels parked on the fan button, shorten that hold. If Dan picks push-up Option 1, watch the dog's front leg at the step onto the man at normal speed. The gray AI line already has its soft shadow (built into the clip frames).
5. Optional ideas from the Round 1 reviewers, for the editor to judge: a gold lower third that states the promise at about 9.5 to 12.5 s, and a rules card that grows as each rule lands.
6. When the clips are picked, register the keepers with `clip_library.py add`. All 22 takes and the five repaired copies are already filed in the source archive (`gen/ai-r2/archive-receipt.json`).

## Rules that already bite on this film

- In 3B, 3D and 3E the captions sit over the handle of a flat pan in the wide shots. If he picks one, move or turn that pan before the full render.
- The first smoke in both pan clips came out violet-blue, like flame. `gen/ai-r2/smokegray.py` makes it neutral gray. Use `work-r2/ai/A1p` and `A1q` as they are, not the raw takes.
- Nothing on the counter moves, slides or vanishes. The pans change to the five covered foods while the phone fills the screen.
- Pointing lands on the named item: cast iron and stainless steel sit on camera right.
- Smoothie line: the approved sip only. Never show a tub, scoop or powder. Never name the five foods.
- Behind the covered foods, use wide and tight shots only. The medium shot cuts the cloths off at the bottom edge.
- The egg walk and push-up clips carry the one small gray AI line. The pan and fan clips carry none.
- Run `framecheck/sparkle.py` on every take that shows a person, before choosing one. Real camera footage in this ad scores about 5.3. The first push-up takes scored 9.8.
- Egg walk Option 2 uses the repaired copy ending in `-nosteam-hair` (tap steam removed, hair shimmer calmed) and runs source frames 5 to 108 and must end before 112: after that he lifts a carton while an identical one stays on the shelf. Egg walk Option 1 runs source frames 4 to 107 and must end before 108, where the carton lid opens by itself. The fan clips are new takes from new frames: Option 1 is `A3p3-flow-t3` from source frame 14, Option 2 is `A3q3-flow-t2-rise` from source frame 10, so the reach, the press and the rising steam all show. Do not go back to the older fan takes, where the finger already rests on the button.
- `clipcheck.py` reports false movement on smooth black plastic, window glass and the plain lamp in these clips. Measure the flagged area directly before you reject a take. Look for steam or smoke that starts somewhere other than the pan: two takes had it at the sink tap and the tool missed it.
- Full-screen and card text in Title Case. No em dashes. Captions never touch a graphic.
- The flag end screen runs its full 10 seconds. The last caption ends on the cut to the flag.
- Short excerpts fail the room and tone rows of the sound check, and so do pieces of the approved soup ad. Judge the voice on the whole ad.
- Do not copy anything to `Videos to Review/` while it points at the Seagate drive (Expansion), which is corrupting files. Two Round 1 copies went there by mistake on Dec 21. Do not use them.

## Finish

1. Render, then run the watch pass, `gate.py --format ad16x9`, `audio_gate.py`, the edit sheet, the smudge check, hair clearance, the asset delivery check and a native-size comparison with an approved Codex ad.
2. Run `xreview.py run` and `check` on the exact file, on the **M6** (Opus cannot sign in over ssh on the M2). Keep `XREVIEW_NATIVE_WINDOWS=1 XREVIEW_SMALL_WINDOWS=1 XREVIEW_WAIT_FOR_CLI=5400`: Neon cannot open one file over about 40 MB. Reviewers are Opus and Neon. Astra is paused until Sat Dec 26, 3:59 PM Central unless Dan asks. Answer every finding.
3. Serve the full ad with `_shared/review_server.py`, notify Dan on the M6, post the link in chat, update the queue, release the slot, and stop for his approval.
4. Only after Dan says it is final: file it under `Claude Ad Videos/`, set `finalized`, and write the Codex setup handoff. Vertical, square, one-minute version, thumbnails and upload are separate jobs.

## Starter for Dan

```text
AD | All American Greens L09: Is Your Pan Poisoning You? | Round 3
Name this chat "AAG L09 AD R3". Start now on the M2. Follow "/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/video-editing/RA-56-round-3-full-cut.md". I reviewed Round 2. My picks: [paste the reply from the review page]. Build and check the full 16:9 ad, send me the review link and stop for my approval.
```
