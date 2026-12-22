AD | All American Greens L09: Is Your Pan Poisoning You? | Round 2

# Full landscape ad from Dan's Round 1 picks

Dan starts this round himself after he picks on the [first review page](http://127.0.0.1:9859/). This file starts nothing by itself. Continue in the Round 1 chat ("AAG L09 AD R1") if it is still open. Otherwise use Claude Opus 5.6, High. Claude is the editor by Dan's choice, and the edit imitates Codex's All American Greens style (`plan/CODEX-STYLE.md` in the job folder).

## Dan's picks

Paste his reply here word for word before any production. Defaults, used for anything he leaves blank after his review: opening approved, setup 3 (Wall of Skillets), colour A, voice E, Option 1 for each of the four AI clips, and the rest of the ad approved. Round 1 approval covers the opening and the previews only. It does not finalize the ad.

## Where everything is

- Job RA-56 on the **M2**, `/Volumes/Extreme/_edit_work/RA-56/`. Use `ssh m2`, never an M6 mount. Read `RESUME.md` there first. Make `r2/` for new exports and leave the reviewed files unchanged.
- Every resume: `editroute/resume.py check RA-56`, then `editcap.py acquire RA-56` on the M2. Round 1 released its slot for review.
- Reviewed opening: `review/open.mp4`, 1883 frames, 62.83 s, sha256 `ac10ab36875eb1358dcd429396afbb245519fa89ed29ce84547cbce924dcfc18`. Previews of the rest: `review/body/{toxins,invite,struggle,ending}.mp4`.
- Rest of the ad: 2866 talk frames, then the flag end screen. Whole ad about 2:44.
- Plans: `plan/shots.json`, `plan/clips.json`, `plan/opening.json` (opening); `plan/body-shots.json`, `plan/body-clips.json`, `plan/body.json` (rest). Captions: `audio/captions.ass` and `audio/body-captions.ass`, already compared word for word with the script.
- Builders: `recipe/film.py` (shots and joins; `PART=body` for the rest), `recipe/gfx.py` (graphics), `recipe/setups.py` (counter setups), `recipe/post.py` (exports, voices, stills), `recipe/filecheck.sh` (measured checks), `recipe/page.py` (review page). Work runs through `recipe/line.sh` and `recipe/steps.txt`, a new ID per step.
- Cutouts: `key/plates/` is full quality for the opening. `key/draft/` is a quick draft for the rest and must be redone at full quality.
- Answer keys for the shuffled options (`gen/key-private.txt`, `ai/rv-key-private.json`) stay hidden unless Dan asks.

## Still to do in the full render

1. Apply his picks. If he picks another setup, rebuild it at full quality with real object sizes and one fixed counter height.
2. Redo the cutout for the rest of the ad at full quality.
3. Shorten the pause at body frames 1159 to 1177 by about 7 frames, then redo captions and cuts after it.
4. AI clips: only START and END pictures exist. No motion was made and no Flow credits were used. Animate only the picked pairs on included credits, one Flow project per pair. Check each take with `framecheck/clipcheck.py` and an independent reviewer. "He leaves the pan" and "push-up and the dog" show a realistic person, so they carry the small gray AI line.
5. Optional ideas from the reviewers, for the editor to judge: a gold lower third that states the promise at about 9.5 to 12.5 s, a rules card that grows as each rule lands, and dark cookware in place of the steel steamer at far left if setup 3 is rebuilt.

## Rules that already bite on this film

- Nothing on the counter moves, slides or vanishes. The pans change to the five covered foods while the phone fills the screen.
- Pointing lands on the named item: cast iron and stainless steel sit on camera right.
- Smoothie line: the approved sip only. Never show a tub, scoop or powder. Never name the five foods.
- Behind the covered foods, use wide and tight shots only. The medium shot cuts the cloths off at the bottom edge.
- Full-screen and card text in Title Case. No em dashes. Captions never touch a graphic.
- The flag end screen runs its full 10 seconds. The last caption ends on the cut to the flag.
- Short excerpts fail the room and tone rows of the audio check, and so do pieces of the approved soup ad. Judge the voice on the whole ad.
- Do not copy anything to `Videos to Review/` while it points at the Seagate drive (Expansion), which is corrupting files. Two Round 1 copies went there by mistake on Dec 21. Do not use them.

## Finish

1. Render, then run the watch pass, `gate.py --format ad16x9`, `audio_gate.py`, the edit sheet, the smudge check, hair clearance, the asset delivery check and a native-size comparison with an approved Codex ad.
2. Run `xreview.py run` and `check` on the exact file, on the **M6** (Opus cannot sign in over ssh on the M2). `recipe/m6xr.sh` is the Round 1 launcher. Keep `XREVIEW_NATIVE_WINDOWS=1 XREVIEW_SMALL_WINDOWS=1 XREVIEW_WAIT_FOR_CLI=5400`: Neon cannot open one file over about 40 MB. Answer every finding.
3. Serve the full ad with `_shared/review_server.py`, notify Dan on the M6, post the link in chat, update the queue, release the slot, and stop for his approval.
4. Only after Dan says it is final: file it under `Claude Ad Videos/`, set `finalized`, and write the Codex setup handoff. Vertical, square, one-minute version, thumbnails and upload are separate jobs.

## Starter for Dan

```text
AD | All American Greens L09: Is Your Pan Poisoning You? | Round 2
Name this chat "AAG L09 AD R2". Start now on the M2. Follow "/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/video-editing/RA-56-round-2-full-cut.md". I reviewed Round 1. My picks: [paste the reply from the review page]. Build and check the full 16:9 ad, send me the review link and stop for my approval.
```
