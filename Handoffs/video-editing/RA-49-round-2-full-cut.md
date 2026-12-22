AD | All American Greens S07: Stop Eating Broccoli! Eat This Instead | Round 2

# Full vertical ad from Dan's Round 1 picks

**Started December 22, 2026 in the Round 1 chat on Dan's go-ahead. Do not start it again.** Dan starts this round himself on the M6, after he picks on the [first review page](http://127.0.0.1:9649/). This file starts nothing by itself. Continue in the Round 1 chat ("AAG S07 AD R1", session 904ad655) if it is still open. Otherwise use Claude Opus 5.6, High.

## Dan's picks

**Dan, December 22, 2026:** "9 pine crates, white stone for the counter d natural for the color f, full and clear for the voice opening looks good. Proceed with the edit." Then: "Should we do a handoff or proceed here? Give your recommendation, and let's do your recommended option." Running in the original chat, now named "AAG S07 AD R2". Exports: `/Volumes/SSK SSD/_edit_work/RA-49/r2/`.

Paste his reply here word for word before any production: counter number, color letter, voice letter, and any changes with sample times. Round 1 recommended counter 10, color D (Natural) and voice F (Full and clear). Round 1 approval covers samples only. It does not finalize the ad.

## Where everything is

- Existing edit RA-49, M6. Work folder `/Volumes/SSK SSD/_edit_work/RA-49/r1/`. Load it with `. ./env.sh`. Make a separate `r2/` for new exports and leave reviewed files unchanged.
- Run `editroute.py pick RA-49 --kind AD --round 2`, then `editcap.py acquire RA-49`. Round 1 released its slot for review.
- `plan/cut.json`: 14 takes, 1,768 frames (58.99 s), every scripted line. Never add length: the format limit is 59 s.
- `work/key/`, `work/kitchen/`: verified keyed takes in the kitchen. All takes exist in color D. Hook and Regular also exist in A, B and C. Another color needs `recipe/kitchen49.py <take> <letter>` for the other takes, not a new key.
- `work/photo/x01..x12.png`: the twelve finished counters. Any counter works in the film with `--counter N`.
- `audio/mix-base.wav`: the finished mix with voice F. Another voice needs `recipe/mix49.py` from the matching voice, then the audio gate.
- `work/graphics/`: G01, G02, G03, G04. `work/sip/`: the approved sip with its gray line. Flag ending: RA-48 `r1/work/phone-title/endflag.mov`, frames 0 to 272.
- Framing lives in `HOLDS` in `recipe/scene49.py`: wide 1.02 to 1.03, two medium lines (Regular, Awful) 1.22, close 1.38. Do not go past 1.40 times the wide size: the gate's `push_coverage` and `splice_visibility` rows fail, and the food leaves the frame. `plan/captions.json` must be rebuilt with `recipe/caption49.py` after any change there.
- Run `recipe/clear49.py` and record the imagery scan only after every other check has finished, because the parallel checks rewrite `checks/film/plan.json`.
- `recipe/film49.py <dst> --counter N --grade L --audio FILE` renders the whole ad and records a hash for every frame.

## Finish

1. If his picks match the recommendation and he asks for no changes, the Round 1 internal film `work/film/film-10.mp4` already has those exact pictures and sound. Check its hash against `checks/film/`, then reuse it instead of rendering again.
2. Otherwise render with his picks, then run `proof49.py`, `plan49.py`, the watch pass, `gate.py --format ad9x16`, `audio_gate.py`, `asset49.py`, the native-size comparison (`bench49.py`) and `xreview.py run` and `check` on the exact file. Answer every finding.
3. Serve the full ad on a new review page with `_shared/review_server.py`. Copy it to `Videos to Review/`. Notify Dan on the M6. Post the link in chat. Set the queue to `delivered`, release the slot, and stop for his approval.
4. Only after Dan says it is final: file it as `Claude Ad Videos/All American Greens S07 - Stop Eating Broccoli Eat This Instead - RA-49/`, set `finalized`, and write the Codex setup handoff. 16:9, square, thumbnails and upload are separate jobs.

## Starter for Dan

```text
AD | All American Greens S07: Stop Eating Broccoli! Eat This Instead | Round 2
Name this chat "AAG S07 AD R2". Start now on the M6. Follow "/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/video-editing/RA-49-round-2-full-cut.md". My picks: counter __, color __, voice __. Changes: none. Finish and check the full 9:16 ad, send me the review link and stop for my approval.
```
