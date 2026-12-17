AD | All American Greens L04: Gummy Bears vs. Greens Powder | Round 4 | M6

# Carry the locked counter into the 16:9 review cut

Dan starts this round himself in a new Codex chat on M6. Use GPT-6.3 Astra, Max effort. Name it **AAG L04 R4 Gummy Bears vs Greens**. This document does not launch the round. Round 3 stopped without a full render. Only proceed with a full review render when Dan's new starter expressly requests it. Follow any narrower instructions he gives.

## Dan’s choice on December 16, 2026

> Let's go with 2. Lock that in and give me the handoff for the next round.

[Round 3](http://127.0.0.1:23941/) **2, Soft-edged oval**, is final for the gummy pile. The earlier recommendation of 1 is superseded. Keep [Counter 01 and the entire right side](http://127.0.0.1:23941/01-greens.jpg) from Round 2. Verify against the selected [wide](http://127.0.0.1:23941/2-wide.jpg), [close-up](http://127.0.0.1:23941/2-candy.jpg) and [sweep](http://127.0.0.1:23941/2-sweep.jpg). No more counter or pile choices. This decision covers the setup only. The complete ad still needs Dan’s review.

## M6 pickup

Project root is `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. Read current AGENTS.md, the video-editing, ai-generation, ads, publishing and handoffs-and-models packs, shared VIDEO-RULES.md in full, ad-edit instructions, PRE-RENDER-APPROVAL, 00-RULES.md, the original [film brief](RA-39-all-american-greens-l04-gummy-bears-vs-greens-powder.md) and Docs/SHOOT_1208_FOOTAGE_REPORT.md. Apply “When to ask Dan for video review” and current review routing. Rounds 1 to 3 are historical. Inspect Git and coordination. Remove this handoff’s OPEN line on pickup. Confirm the recorded narration. Run editroute/resume.py check RA-39, editroute.py pick RA-39 and editcap.py acquire RA-39 on M6. Confirm admission before editing. Follow the wait and verified restart procedure if full. Use renderq for RA-39. Mark the queue and board in progress after admission.

```sh
J='/Volumes/SSK SSD/_edit_work/RA-39'
R="$J/r1"
P="$J/r2/v2"
D="$J/r3"
```

Work separately under `$J/r4`. Preserve all prior files, reviews and receipts. Read `$R/decisions.json`, `$R/feedback-20261215/Dan-R1.txt`, `$J/r2/feedback-20261216/Dan-R2.txt`, `$J/r2/feedback-20261216/counter-01-lock.json`, `$D/counter-checkpoint.json` and `$D/feedback-20261216/oval-2-lock.json`. Verify the lock hashes before use. Check inherited output paths and links before running any copied recipe.

## Use the selected image exactly

- Use `$D/assets/oval2.png` at 1920 × 1080 RGBA. SHA-256 `a4b7141d87c1c16abc51f50aa2a7b188c6e4189d2c797210b64535a37a845f3d`. It already contains the selected bears on Counter 01. No regeneration, second candy layer, rescaling individual props, sharpening or new arrangement.
- Follow `$D/recipe/movies.py`, `compose.py` and `stage.py`. Keep `Set(0)` for Counter 01 and load the selected oval2 image as its base. Retain the original overlay, detail, glass motion, lighting, depth and camera transforms. Never use Set(1), set02.png or the old set01 candy. The uncompressed image must match `$P/assets/set01.png` exactly outside x[36,735), y[872,1045). Keep the white quartz, bowl and powder, glass size, condensation and settling, all five greens, both spoons, fruit and shadows.
- `$D/review/ovals.mp4` shows 2 at frames [1172,1758) captioned and [1758,2344) clean. Check the opening double point, 0:04.9 to 0:06.4 punch, return, 0:31.6 to 0:33.7 insert and 1:46.5 to 1:51.3 sweep. Keep the bears stationary and the hand behind the foreground objects. Check these same relationships wherever the framing returns.

## Complete the review when Dan starts it

- Use the original December 8 camera and lav in `$J/footage/C1997.MP4`, 3840 × 2160 Rec.709 at 30000/1001. Deliver 1920 × 1080 at that rate. Check `$R/plan/C1997.roll.json`, `selects15.json`, `excerpts15.json`, words, recorded takes and the selected script against the full spoken read. The filmed wording wins. Preserve every scripted point, both invitations if present, and the natural end. No new copy.
- Use `$P/recipe/movies-rim.py`, `$J/r2/camera` and the opening, drink and offer excerpts in `$P/review` for timing. Cover the middle omitted between drink and offer and check the entire ending. Build from source. The R2 excerpts and R3 comparison contain partial passages, repeats and local audio edits. Never stitch them into the film or reuse the comparison mix.
- Keep A Warm daylight, F Warm voice, white kitchen, key, alternating fixed wide and close shots, click repair near 0:28.4, music, captions and existing graphics. Keep the Grüns-style single packet at 0:09.7 to 0:12.1, 0:13.1 to 0:26.3 and 0:38.3 to 0:40. Keep the serving comparison and final down arrow timed to the double point. Check clearance.
- Preserve the proposed A0446 sip and smile and its small gray disclosure. Check `$R/plan/sip.json`, `$R/placeholders.json` and applicable reuse permissions. Dan’s pile pick grants no separate clip approval. Keep the actual record intact. Resolve routine reuse under the current rules. Honor any still-required permission before rendering. No new generation, paid routes, adaptations, setup, upload or publishing.
- If Dan has requested the complete cut and no required permission or critical decision remains, finish it in this round. Check the whole actual export at native and phone sizes, including timing, key, sound, sync, caption and graphic clearance, camera continuity, all props and ending. Run current technical and independent audiovisual reviews on this export and resolve findings. Earlier checks cover excerpts only. Keep automated checks silent. Verify pause before enabling owner sound. Never change Mac volume.
- Deliver one tested private M6 review link in the requesting chat with useful timestamps. Follow the checked review copy, queue, master, board, notification and slot release procedures. Stop for Dan’s review. Do not start another round.
