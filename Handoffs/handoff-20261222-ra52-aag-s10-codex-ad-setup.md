AD | All American Greens S10: The Bitter Leaf You Throw Away That Beats Bloating | Paid vertical 9:16 | Codex setup on M6

# All American Greens S10: The Bitter Leaf You Throw Away That Beats Bloating

On December 22, 2026 Dan approved the finished Round 1 ad: "Counter 03 · Warm maple, low plates. Color D · Voice F. I approve the full draft and the boiling pot shot. Use these choices for the final." The draft he watched already used those exact choices, so that file is the final. Setup goes to Codex under the December 10 rule. Use GPT-6.2 Sol, High effort, Standard speed, on the M6. Dan starts the chat himself. Name it "AAG S10 AD Setup".

**First deliverable: one blind review page with eight vertical thumbnail options.** Then wait for Dan's pick. Do not install a thumbnail, upload to YouTube or touch Google Ads before he picks. The film is approved. The thumbnail is still open.

## Do not confuse it with the long version

All American Greens L06 (RA-41, 16:9, 1:57) covers the same artichoke topic and is already live as an ad: YouTube `wD590yuwyNM`, ad `835320965727`, [receipt](../Docs/RA41_AAG_L06_AD_SETUP_RECEIPT_20261221.md). This job is S10 (RA-52), the 9:16 short. It needs its own upload, thumbnail and Shorts ad. Never reuse the L06 upload or change its ad.

## Approved files

Project: `/Users/danrrose/Projects/Claude/Projects/Abs By AI`
Folder: `Claude Ad Videos/All American Greens S10 - The Bitter Leaf You Throw Away That Beats Bloating - RA-52/R1 Full Cut/`

| File | Bytes | SHA-256 | Drive backup (view-only link) |
|---|---|---|---|
| `All American Greens S10 - The Bitter Leaf You Throw Away That Beats Bloating \| claude \| 9x16 \| RA-52.mp4` | 97,108,977 | `d8cd9b71a75845230fd678a0c1cb72dc67fda596c2c49524c32c8083d26fd8f4` | [Master](https://drive.google.com/file/d/1OGjjRTaBqAVb4iykMDDllM2t0nDPIOUq/view) |
| `RA-52 English captions.srt` | 2,429 | `66884d4dd934ea402b860c2bb5cc8bac403b90c5840504e3238cf98afac3b10c` | [Captions](https://drive.google.com/file/d/1yqGfziDBQjw0S_Cd1O_1wls_WCfhX8yo/view) |

Master: H.264 Rec.709, 1080 x 1920, 30000/1001 fps, 1,708 frames, 56.99 s, 48 kHz stereo AAC. Check both hashes before setup and again before upload. Upload the master untouched: no re-edit, transcode, audio change or new edit round.

Captions: 46 cues, all 151 spoken words, 0:00 to 0:49.049. The last cue ("Tap the button below to start the next video.") plays under the flag, where the picture shows a headline instead of burned captions. Music continues to the end.

The folder also holds `Approval.json`, `Finalization.json`, the technical reports and `Evidence/`. Put new work in a sibling `Setup/` folder.

## What is in the film

Filmed December 8, roll C1995, white tank, white kitchen. Artichoke hearts are on the left plate and the tough green outer leaves on the right plate, on warm maple (counter 03). Color D, voice F.

| Time | Content |
|---|---|
| 0:00 | Always bloated after you eat? These weird leaves might be the solution |
| 0:04 | Most people eat the heart and toss the tough outer leaves |
| 0:11 | Six-week study on 247 adults |
| 0:17 | Full-screen study card |
| 0:22 | Pot of leaves boiling over (generated, no person, no label) |
| 0:26 | The superfood smoothie recipe |
| 0:32 to 0:34 | Generated smoothie sip and smile, with the small gray AI disclosure in the picture |
| 0:36 | Tap the button to get the full recipe |
| 0:38 | Next video: the five most powerful green superfoods |
| 0:47 | Waving flag, "Tap" headline and phone playing the real sales video |

## Review record (keep it accurate)

- Claude Opus, Astra and Neon reviewed this exact file. All three said SHIP, with six small notes, all answered.
- Delivery gate: 40 rows pass, 0 fail.
- Left as is and told to Dan: at 0:46 his fingertips leave the sides of the frame for under half a second.
- No new video reviews are needed for setup.

## Setup steps

1. **Read first:** `AGENTS.md`; `.claude/skills/ad-setup/SKILL.md`; `.claude/skills/_shared/VIDEO-RULES.md` in full; and in `Docs/rules/`: publishing.md, thumbnails-covers.md, ads.md, ai-generation.md, video-editing.md, handoffs-and-models.md. The Greens campaign rule in ads.md replaces the ad-setup skill's older Abs By AI campaign, landing page and description defaults. The closest finished example is the [S05 receipt](../Docs/RA47_AAG_S05_AD_SETUP_RECEIPT_20261222.md). Keep checks silent and in the background.
2. **Check for existing work:** Git state, the board, edit queue, `Docs/AD_VIDEO_IDS.md`, recent channel uploads and the live campaign. On December 22 there was no S10 row in the ad register and no thumbnail pick. Recheck, and check again before any retry. When you start, remove this job's OPEN line from `Handoffs/README.md`.
3. **Make eight 9:16 thumbnails (1080 x 1920):**
   - Five Codex designs through `.claude/skills/_shared/codex-image.sh` on the included subscription: two different AI scenes of Dan acting out the topic, one real pool or studio photo cutout with his original pixels, and two guided by his past picks.
   - Three Google designs in Google Flow in Dan's signed-in Chrome, on included credits, in their own Flow project.
   - Codex usage is low this week. Make the five, fix only real defects, and use normal speed. If the allowance runs out, keep what is finished and tell Dan. Do not pay or swap in another source.
   - Headline: "The Bitter Leaf You Throw Away", from the approved ad title, in Title Capitalization, set in code. Show the right foods: pale artichoke hearts and loose, tough green outer artichoke leaves.
   - For reference, Dan's L06 pick is `Gemini Ad Videos/All American Greens L06 - Stop Eating Artichoke Hearts! Eat This Instead - RA-41/Setup/RA-41 R5 Selected X5 FINAL.jpg`: AI Dan leaning over a counter between a plate of hearts and a big pile of leaves, pointing at the leaves with both hands, with yellow, black and green headline strips. Learn from it, but do not just crop it to vertical.
   - No drug names, needles, vials or pharmacy imagery. No paid image tools, top-ups or automated Google sign-in.
   - Check likeness, hands and food at full size and phone size. Archive every generated take, rejects included, in `Setup/07 AI Generation Source Archive/`.
   - Shuffle with `.claude/skills/_shared/blind-image/blind.py`, show `X1` to `X8` together on one tested M6 page through `_shared/review_server.py`, with no hint of which tool made which.
   - Send Dan the link in chat and one M6 notification. **Stop and wait for his pick.** Record it with `blind.py pick`. Back up the original and upload copies with hashes.
4. **YouTube details.** Use this wording verbatim. It reuses the live L06 text, so no new copy is needed.
   - Title: `Artichoke Hearts vs Artichoke Leaves` (neutral, and different from the L06 title).
   - Description:

     ```
     Artichoke hearts are a regular everyday vegetable, while artichoke leaves are a key plant ingredient featured in our daily greens presentation.

     Watch the free All American Greens presentation: https://shop.sixpackabs.com/pages/greens?utm_source=youtube&utm_medium=video_ad_description&utm_campaign=aag-s10&utm_content=9x16-r1

     In this video, Daniel Rose compares artichoke hearts with artichoke leaves, shares human research on artichoke leaf extract, and introduces the five green superfoods covered in the next video.

     Chapters
     0:00 Artichoke Hearts vs. Artichoke Leaves
     0:11 What Human Research Shows
     0:21 The Superfood Smoothie Recipe
     0:38 Five Daily Superfoods Presentation

     This video is for informational purposes only and is not medical advice.
     ```
   - Tags: artichoke leaves, artichoke hearts, green superfoods, all american greens, sixpackabs, daniel rose, smoothie recipe. Category 26, not made for kids. No Abs By AI links.
   - AI use setting: apply the December 18 deception-risk rule in publishing.md. S05 and S06 used the same kind of short labeled sip and were set to No. The boiling pot is an object shot. Record the decision.
5. **Upload after the pick.** Channel `UC236gjadarHAhEhOMYNGJ9g` (Daniel Rose). Upload once, **Unlisted from creation**. Install the picked thumbnail and the English captions. Read back visibility, HD processing, length, embedding, captions, details and the served 9:16 thumbnail, and compare the thumbnail by eye. Never Public, never scheduled, no pinned comment, no organic post, no Blotato and no website video page.
6. **Check the destination** on phone and desktop, muted, with no order placed: `https://shop.sixpackabs.com/pages/greens?utm_source=google&utm_medium=video_ad&utm_campaign=aag-s10&utm_content=9x16-r1`. Confirm the page loads, tracking survives, the video plays and the order page shows its payment fields. The ad promises the full smoothie recipe in the next video, so confirm the page's video delivers it and tell Dan if it does not.
7. **Add the Shorts ad automatically** once Unlisted HD and the picked thumbnail are verified. Dan's December 18 rule already authorizes this:
   - Account `342-717-0837`, campaign `24652323751`, Shorts group `202992926797` only. Never the In-Stream group.
   - Config `scripts/ads/api/dgen-ads/ra52-aag-s10.json`. Layout from `ra47-aag-s05.json`: format `9x16`, job `RA-52`, code `s10`, round `1`, name `RA-52 AAG S10 | Artichoke Hearts vs Leaves | 9x16`, the new YouTube ID, and the final URL from step 6. Copy the headlines, long headlines and descriptions verbatim from `ra41-aag-l06.json`. On December 22 that text passed the tame check again.
   - `SixPackAbs.com`, logo `449578767152`, LEARN_MORE `449678381521`. All text must pass `scripts/ads/ytads/lint.js` with `{ tame: true }`.
   - Run `node scripts/ads/api/dgen-aag-add-ad.js --config <json>` to validate, check for duplicates again, then run it with `--apply`.
   - Leave the campaign's budget, bids, status, targeting, exclusions, Optimized Targeting (OFF) and other ads alone. Dan manages the campaign himself.
   - Read back the ad ID, group, URL and status, and run `node scripts/ads/api/client.js policy 24652323751`.
8. **Record it.** Save `Docs/RA52_AAG_S10_AD_SETUP_RECEIPT_<date>.md` with links, IDs, hashes, the pick, readbacks, AI-use decision, policy status and unchanged budget. Update `Docs/AD_VIDEO_IDS.md` (this keeps the ad out of organic queues), `Docs/DGEN_CONVERSION_CAMPAIGN.md` and the RA-52 row in `.claude/skills/editor-deliveries/state.json`. Only after the upload, thumbnail and ad are all verified, run `python3 scripts/edit-queue/queue.py set RA-52 uploaded --by Codex --note "<receipt>"`. Tell Dan which stages are confirmed. A created ad under review is not yet a serving ad.

Other sessions have uncommitted edits in this folder. Edit only this job's lines in shared files, and push only your own paths with `scripts/git/safe-push.sh`. Do not write to or delete from the Seagate drive (Expansion), including through the `Videos to Review` link.
