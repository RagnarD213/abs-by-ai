AD | All American Greens | Add the three missing finalized ads to the live campaign

# All American Greens | Finish L01, S05 and S08 and add them to the campaign

December 21, 2026. M6. **Antigravity, Gemini 4 Neon, High.** Dan starts this himself.

## Starter for Dan

> Start now on the M6. Name this chat "AAG Add Finalized Ads". Read and execute /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261221-aag-add-finalized-ads-gemini.md. My thumbnail picks: L01 = X_, S05 = X_, S08 = X_. Upload each ad Unlisted, install my pick and add it to the All American Greens campaign. If a pick is blank, finish the others and ask me for that one.

## What was found (live read, December 21, 5:27 PM Central)

Campaign `24652323751`, account `342-717-0837`, ENABLED, $5/day. It has 11 ads, all enabled and approved:

- In-Stream group `204592528764`: L02, L04, L05, L06, L08.
- Shorts group `202992926797`: S01, S02, S03, S04, S06, S09.

**S04 is the only finalized Greens quiz ad and it is already in** (ad `835396435888`, sent to `/pages/greens-quiz`). Leave it alone. S11 also pitches the quiz, but its edit has not started.

Every finalized Greens ad was compared with that list. **Three are missing.** All three films are approved. None has a YouTube upload or a thumbnail pick on record.

| Ad | Job | Group | Round | Thumbnail page |
|---|---|---|---|---|
| L01: Top 3 Superfoods That Detox Your Body | RA-36 | In-Stream `204592528764`, 16x9 | 5 | http://127.0.0.1:24361/ |
| S05: Top 3 Superfoods | RA-47 | Shorts `202992926797`, 9x16 | 6 | http://127.0.0.1:24158/ |
| S08: Why 90% Of Americans Must Detox | RA-50 | Shorts `202992926797`, 9x16 | 4 | http://127.0.0.1:24950/ |

None of the three mentions the quiz. All three send people to the free video, so they go to `/pages/greens`.

## Ownership

Dan asked for one Gemini handoff covering every missing finalized ad. This task takes over those three setups **from the thumbnail pick onward**, including L01, which was first assigned to Claude. The earlier chats stopped at the pick. Before each upload, check the board, that ad's `Setup` folder, YouTube Studio and the live campaign. If an earlier chat has already uploaded the film or created the ad, reuse it. Never upload a film twice.

Details, captions, backups and disclosure notes for each film are in its own handoff. Use them as reference and do not start them separately:

- [L01](handoff-20261221-ra36-aag-l01-claude-ad-setup.md)
- [S05](handoff-20261221-ra47-aag-s05-gemini-ad-setup.md)
- [S08](handoff-20261221-ra50-aag-s08-ad-setup.md)

## Approved masters (hashes rechecked December 21)

| Ad | Folder | SHA-256 |
|---|---|---|
| L01 | `Codex Ad Videos/All American Greens L01 - Top 3 Superfoods That Detox Your Body - RA-36/R5 Full Cut/` | `a424bfbedd21305fbbec00cc533e58094767e10f7d1c3dddaf78e24cc538b518` |
| S05 | `Codex Ad Videos/All American Greens S05 - Top 3 Superfoods - RA-47/R6 Full Cut/` | `066c5ba9f00617fac3eb5247a5cb2b9e47931cfa11a5cadd823071a9abcb33ce` |
| S08 | `Gemini Ad Videos/All American Greens S08 - Why 90% Of Americans Must Detox - RA-50/R4 Final/` | `fb3e92e2fb2eb712ff7666c81d12c57a7ed95f353ab88ac527e81ffc6d7a42ba` |

No re-edit, re-encode, new format or new thumbnail round.

## Steps, one ad at a time

1. Read `AGENTS.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `.claude/skills/ad-setup/SKILL.md`, and `ads.md`, `publishing.md` and `thumbnails-covers.md` in `Docs/rules/`. Remove this file's line from OPEN in `Handoffs/README.md` and take the three board entries.
2. Record Dan's pick with `blind.py pick`. The blind sets are in `Setup/private/blindset` for L01 and S05 and in `Setup/blind` for S08. The pages are blind, so do not reveal which tool made an option.
3. Upload the approved master once to the SixPackAbs channel `UC236gjadarHAhEhOMYNGJ9g`, **Unlisted from creation**. Install the picked thumbnail and the English captions. Neutral title and description with no drug, pharmacy or medical wording. L01 has a drafted description at `Setup/youtube-description.md`. Verify HD, visibility, embedding, captions and the served thumbnail.
4. Prepare the ad config in `scripts/ads/api/dgen-ads/`. `ra36-aag-l01.json` exists and only needs the YouTube ID. Create `ra47-aag-s05.json` and `ra50-aag-s08.json` in the same shape, codes `s05` and `s08`. All text must pass the tame lint: no toxin, detox, weight loss, hunger, medical or clickbait wording, and no em or en dashes.
5. Run `node scripts/ads/api/dgen-aag-add-ad.js --config <json>` as a dry run, then with `--apply`. Tracked links:
   - L01: `https://shop.sixpackabs.com/pages/greens?utm_source=google&utm_medium=video_ad&utm_campaign=aag-l01&utm_content=16x9-r5`
   - S05: `https://shop.sixpackabs.com/pages/greens?utm_source=google&utm_medium=video_ad&utm_campaign=aag-s05&utm_content=9x16-r6`
   - S08: `https://shop.sixpackabs.com/pages/greens?utm_source=google&utm_medium=video_ad&utm_campaign=aag-s08&utm_content=9x16-r4`
6. Read back each ad: ID, group, link, status and policy (`node scripts/ads/api/client.js policy 24652323751`).

## Leave alone

Campaign budget, bids, targeting, exclusions, Optimized Targeting OFF, campaign status and the 11 existing ads. Dan manages this campaign himself. Do not touch the Great Again T campaign, the quiz page or the store. No Public video, no organic posting, no Blotato, no paid generation.

## Done looks like

14 enabled ads: 6 In-Stream and 8 Shorts, each film in exactly one group, budget still $5/day. Ads in Google review count as added; say which are still in review.

Save one receipt per ad in `Docs/`, named like the existing `RA44_AAG_S02_AD_SETUP_RECEIPT_20261221.md`. Update `Docs/AD_VIDEO_IDS.md`, `Docs/DGEN_CONVERSION_CAMPAIGN.md` and the organic exclusions. After each ad is verified run `python3 scripts/edit-queue/queue.py set RA-xx uploaded --by Gemini --note "<verified receipt>"`. Finish with the two wrap-up boxes.
