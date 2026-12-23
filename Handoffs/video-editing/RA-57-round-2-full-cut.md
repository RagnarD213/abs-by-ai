AD | All American Greens L10: How To Age Like A Classic Corvette | Round 2

# Full landscape ad from Dan's Round 1 picks

Dan starts this round himself. He picked on the [first review page](http://127.0.0.1:12557/). All picks are in. This file starts nothing by itself. Continue in the Round 1 chat ("AAG L10 AD R1") if it is still open. Otherwise use Claude Opus 5.6, High. Claude is the editor by Dan's choice.

## Dan's picks

**Reply 1, December 22, word for word:** "Generate both clips for all AI clips, and let's see which one turns out better next round. Let's go with 7, the 1960s restoration studio. The player isn't working for the color, though. Fix that, and then I'll review the rest here."

- **Garage 7 (1960s Service Station) is locked.** Do not offer garages again.
- **All four AI ideas are in, and both looks of each are already animated and checked.** See "The eight AI clips" below. Do not pick for him: Round 2 shows both looks of each idea.
- The color player on the Round 1 page is fixed.

**Reply 2, December 22, word for word:** "Let's go with C warmer for the color. Voice E VSL Studio Mix"

- **Color C (Warmer, more contrast) is locked.** Do not offer colors again and do not drift back toward A, even if a reviewer calls it warmer than the other All American Greens ads. That is his pick.
- **Voice E (VSL Studio Mix) is locked.** Do not offer voices again.
- He gave no other changes. If his starter message lists any, they win over this file.

## Color C and voice E in the build

- **Color:** `LOOKS["C"]` in `recipe/comp57.py`: gains 1.07 / 1.0 / 0.94, saturation 1.08, exposure 1.08, contrast 1.12, applied to Dan only and never to the garage plate. Checked December 22: today's code redraws the exact picture he picked (`tight_C.jpg`).
- **Every shot built so far is in color A.** `comp/g07A` and `comp/later` cannot be reused for any shot with Dan in it. Re-render all of them. The default in `comp57.py` is now C, so shots land in `comp/g07C`. Pass `comp/g07C` to `finish57.py`: the old `line*.sh` scripts still name `comp/g07A`, so do not rerun them as they are.
- The sip and smile shot has its own fixed color (`sip()` in `comp57.py`). Look at it beside the color C shots around it, and at the stock and AI clips with skin in them, so no cut jumps from warm to cool. Match those clips to him, never him to them.
- **Voice:** `recipe/audio57.py` already uses voice E (`voices.STUDIO`, read from `look/voice_fit.json`), the same setting as the sample he heard. Keep it for every line. The tone row passed on the opening film and missed on the 20 second sample alone, so judge it on the full film.

Round 1 approval covers samples only. It does not finalize the ad.

## The eight AI clips (made December 22, included Flow credits)

All on the M2 in `/Volumes/Extreme/_edit_work/RA-57/r2/clips/veo/`, copied on the M6 in `/Users/danrrose/Projects/_edit_work/RA-57/r2-clips/veo/`. Native 1280x720, 24 fps. Each one passed `clipcheck.py` and a blind Neon review; the stamps sit beside the files (`clipcheck.py TAKE [--frames A:B] --verify` must exit 0; use `30:71` for the two roll-out clips and `20:150` for barn X2). Mute their sound.

| Idea | Place in the ad | X1 | X2 | Best part |
|---|---|---|---|---|
| Decades By The Barn | 0:47 to 0:54, about 5 s | `n1X1o-flow-t1.mp4` | `n1X2p-flow-t1.mp4` | X1: any part, the aging runs from about frame 32 to 130. X2: frames 20 to 150 ONLY, because leaves pop onto the glass at frame 157. Start both near frame 20 so "Nobody noticed" plays on the clean car. |
| Two New Corvettes Roll Out | 0:33 to 0:34, about 1.5 s | `n2X1d-flow-t1.mp4` | `n2X2d-flow-t1.mp4` | Frames 30 to 71 only. The cars stand still before that. End on frame 71. |
| Sniffing The Old Milk | 0:28 to 0:30, about 1.5 s | `n3X1o-flow-t1.mp4` | `n3X2o-flow-t1.mp4` | Start a few frames before he recoils: about frame 12 in X1. In X2 use about frames 10 to 45, which ends before a small second shake of the jug. |
| The Owner Who Took Care Of It | 0:41 to 0:44, about 3.5 s | `n4X1o-flow-t1.mp4` | `n4X2o-flow-t1.mp4` | Frames 0 to 84. X1 ends on his smile, X2 ends standing back to look at the car. |

- Fill the 16:9 frame with a plain bicubic resize from these files. Never use Flow's "1080p Upscaled" download: it makes hair glitter. The four clips with men passed `sparkle.py` (0.64 to 0.74 of Dan's own footage).
- Ideas 3 and 4 show realistic men full screen, so each carries the small gray AI line. Ideas 1 and 2 show only cars, so they carry none.
- Backups if he wants a bigger, funnier milk reaction: `n3X1-flow-t1.mp4` and `n3X2-flow-t2.mp4` (motion check passed; run the independent review before showing them).
- Never use `n1X2o-flow-t1.mp4`: it cross-fades from new to ruined. For any new time-lapse also run `framecheck/fadecheck.py`.
- Prompts, all 32 takes and the reasons for each rejection: `prompts/`, `veo/job.json`, `dispositions.json` in the same folder, and the source archive folder "RA-57 R2 AI clips 2026-12-22".
- 332 included Flow credits were shown for these 32 takes. No money was spent.

## Where everything is

- Job RA-57 on the **M2**, `/Volumes/Extreme/_edit_work/RA-57/r1/`. Use `ssh m2`, never the M6 mount. Make `r2/` for new exports and leave reviewed files unchanged.
- Every resume: `editroute/resume.py check RA-57`, then `editcap.py acquire RA-57` on the M2. Round 1 released its slot for review.
- Source: roll C2000 only, landscape, `/Volumes/Extreme/12:08 dan rose fitness shoot - green screen/`. Read only.
- `source/plan.json` (first 53.95 s, 25 shots) and `source/later.json` (later samples), both written by `recipe/plan57.py`. The final take map is below.
- `key/plates/<ID>_fg_straight_alpha_ungraded.mov`: finished cutouts for H1, H2, A1a, A1b, A1c, A3, B1a, B1b, B2, B3, B4, B5, C2a, F4b, F5m, G2, T2. Key the rest with `recipe/lines.sh` as the pattern (`key/chain_piece.sh ID SEEK DUR`).
- `set/`: the twelve garages and the AI picture pairs. The garage key can open now (he picked 7). The AI picture key stays hidden until he picks between the finished clips; then run `blind.py pick`.
- `recipe/comp57.py` builds each shot, `recipe/finish57.py` joins picture, captions and sound, `recipe/audio57.py first later end` builds the mixes, `recipe/gfx57.py` renders the seven graphics, `end/` holds the finished flag end screen.
- `ASSET_PLAN.json` holds the clip library plan. File `ASSET_EDL.json` and run the library delivery check with the full film.
- `recipe/checks57.sh` runs every measured check on an exact export.

## Final take map (seconds into C2000)

H 883.42 to 891.32 · A1+A2 907.78 to 921.92 · A3 926.57 to 930.32 · B1+B2 933.72 to 943.98 · B3+B4 954.30 to 968.16 · B5 985.26 to 989.26 · C1 1027.42 to 1032.0 · C2 1032.58 to about 1054 (trim the pause 1037.2 to 1038.08) · D1 1060.74 to 1066.02 · D2 1070.93 to 1073.33 · D3 1081.89 to 1088.2 · D4 1099.50 to 1101.81 · E1 1102.38 to 1106.6 · E2 1111.15 to 1117.2 · E3 1117.76 to 1123.07 · E4 1144.83 to about 1151.1, then 1154.5 to 1159.45 · F1 1176.94 to 1183.5 · F2 1187.86 to 1192.3 · F3 1207.51 to 1211.5 · F4 1211.71 to 1226.0 (remove the false start 1222.49 to 1222.82) · F5 1226.38 to 1243.40 · G1 1285.33 to 1292.2 · G2 1319.89 to 1323.5 · G3 1339.88 to 1344.82 · Z 1352.20 to 1357.13. Total about 3:30 with the 10 second end screen.

## Rules that already bite on this film

- Before photo: the deck chair and sunglasses picture only. At least three seconds of live Dan between it and the photo at 41, measured on the export.
- Never show the tub, label, scoop or powder near a smoothie mention. Use the approved sip and smile. Never name the five foods.
- The oil change line shows real oil footage.
- The AI label goes only on full-screen, entirely AI-made scenes with a realistic person.
- Full-screen and card text in Title Case. "abs" stays lowercase in captions. No em dashes.
- The cars are 1967 Corvettes: one group of five upright vent slots behind each front wheel, and a fiberglass body (faded, stained, peeling paint, never rusted-through panels). The four close-up and barn pictures are already corrected. Garage 7's background cars are corrected too (`recipe/ventfix.py` removes the crossbar that split each vent; the untouched picture is `set/raw/g07_before_vents.png`). The later samples (items 15 to 23) were rendered before the garage 7 correction, so re-render those shots.
- Stock clips: keep every head inside the frame. The good moments are already set in `recipe/plan57.py`.
- Captions over a lower third sit at y 800 in `finish57.py`, so letters such as "g" clear the green band. A caption that meets a graphic is raised for its whole time, never partway through.
- Clicks and cut-off breaths are repaired at the source in `recipe/audio57.py` (`REP`, in source seconds). Scan the later lines with `keep/scripts/scan.py` and add their repairs to that list, so no join carries half a breath.
- "One of them was expertly maintained" holds the first and last frame of AI idea 4 in the Round 1 draft. The finished clips replace those stills. If Dan drops the idea, the backup is Pexels 4482242 (cottonbro studio, free license, `assets/stock/px_4482242_4k.mp4`), an older man working on a 1960s classic. Register whichever stock ships in the clip library after approval.
- Three captions came up early because speech recognition placed the word too soon. `LATE` in `recipe/plan57.py` times them to his voice. Add three more small ones for the final render: "let's look at" +0.17, "But after decades" +0.12, "it's now rusted" +0.22. Measure every later caption the same way (voice onset on the sound file, not the speech recognition time, which often starts inside the silence before a word).
- A caption lingers one frame past the picture cut at 7.908, 22.055, 25.826, 44.278 and 49.950. End each on the last frame before its cut.
- Draft gate, `--no-stamp`, on the reviewed opening: 36 rows pass. `captions:sync` fails on the timing above. `compliance:labels` fails because the small AI line crosses the stairs man's shoes, not his face or body. Two rows need plan entries (`banned_source`, `negative_events_scan`). `ASSET_EDL.json` is still to be filed. All of this must pass on the full film.
- Green-screen grains: `clean()` in `recipe/comp57.py` removes loose specks below his hair. Two or three faint pixels can remain beside the pointing fingertip (frames 81 and 82 of the opening), joined to the finger by nearly clear pixels. Raise the join threshold from .012 to about .05 for the final render and look at that fingertip again.
- Bench press clip (12.0 to 12.9): the bar leaves the top of the frame as he presses. The source is already shown whole, so start it at a part of the rep where the bar comes down (now `at=0.7`).
- The voice setting that passed the audio check is in `look/voice_fit.json` (the approved L08 setting with a small lift at both ends).

## Finish

1. Build the full ad with one look of each AI idea in place, and put both looks of each idea side by side on the review page, cut into the same few seconds of the film with his voice, captions and color, so he compares them as the viewer sees them. Label them X1 and X2 only. Never say which AI drew which picture. When he picks, swapping a look is one shot each. The clips are ready; generate nothing unless he asks for a change.
2. Render with his picks. Run the watch pass, `gate.py --format ad16x9`, `audio_gate.py`, the edit sheet, the smudge check, hair clearance, the asset delivery check, a native-size comparison against an approved Codex ad, and `xreview.py run` and `check` on the exact file. Answer every finding. Run `xreview.py` on the **M6**, with the film copied to `/Users/danrrose/Projects/_edit_work/RA-57/`: Opus cannot sign in over ssh on the M2. Use `XREVIEW_NATIVE_WINDOWS=1 XREVIEW_SMALL_WINDOWS=1 XREVIEW_WAIT_FOR_CLI=5400`, because Neon refuses the film as one large file.
3. Serve the full ad with `_shared/review_server.py`, copy it to `Videos to Review/`, notify Dan on the M6, post the link in chat, update the queue, release the slot, and stop for his approval.
4. Only after Dan says it is final: file it under `Claude Ad Videos/`, set `finalized`, and write the Codex setup handoff. Vertical, square, one-minute version, thumbnails and upload are separate jobs.

## Starter for Dan

```text
AD | All American Greens L10: How To Age Like A Classic Corvette | Round 2
Name this chat "AAG L10 AD R2". Start now on the M2. Follow "/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/video-editing/RA-57-round-2-full-cut.md". I reviewed Round 1. Garage 7. Show me both versions of all four AI clips inside the ad so I can pick. Color C (warmer), voice E (VSL Studio Mix). Changes: none. Build and check the full 16:9 ad, send me the review link and stop for my approval.
```
