# Ad 6 "You're Not Too Old To Get Abs. I'm Proof.": thumbnails, YouTube and Google Ads for the four new formats

Written 2026-10-04 for **Codex**. Recommended: **GPT-6.1 Sol, High** (matching thumbnails from an approved design, then a
checklist of uploads and API calls). Sidebar name: `You're Not Too Old V/S/Sh Ad Setup`.

Dan approved all four files on 2026-10-04: *"Okay, everything is finalized and approved. Create a handoff document for
Codex to create the thumbnail images matching the other ones and to set this up and upload it. Set this up in YouTube
and Google Ads in a new task."* Recorded with the file hashes in
`/Volumes/Extreme/_edit_work/kit9x16/av05-ad6/approval_20261004.json`.

**Where things are.** This handoff, the four videos and the thumbnail sources are in the MAIN project folder,
`/Users/danielrose/Documents/Claude/Projects/Abs By AI/`, and this handoff is not on GitHub yet (the main folder's push
is stopped, see Traps). If you work in a worktree, read and write the media, thumbnails and this file by that absolute
path; every relative path below is relative to that folder.

Read first: `AGENTS.md`, `.claude/skills/_shared/VIDEO-RULES.md` (in full), `Handoffs/video-editing/00-RULES.md` (Codex
column and environment table), `.claude/skills/ad-setup/SKILL.md` (the method), `Docs/DGEN_CONVERSION_CAMPAIGN.md`
(sections "2026-10-02: new thumbnails on the trial campaign's 12 ad videos" and "2026-10-02: RA-01 1:1 square added to the
trial campaign": that square is the model for this job), `Docs/AD_VIDEO_IDS.md`.

## The four approved files

Folder: `Muhammad Ad Videos/you're not too old to get abs i'm proof - ad 6/` (in the main project folder, not in git).

| file | size, length | sha256 |
|---|---|---|
| `you're not too old to get abs i'm proof \| claude \| 9x16 \| ad 6.mp4` | 1080x1920, 4:33.874 | `1cad0ee97cada04cdc0419d7b3dd2db02582949a816b8fabfadf1b5cbf69f900` |
| `you're not too old to get abs i'm proof \| claude \| 9x16 59s \| ad 6.mp4` | 1080x1920, 0:57.758 | `dbadfb7a62c5bcf35b6677161b463092687ed96bb1b4001c91be9d9a8edf6b26` |
| `you're not too old to get abs i'm proof \| claude \| 1x1 \| ad 6.mp4` | 1080x1080, 4:33.874 | `01dd9dc4ac47bb66182b0ff5a4c82273aacc6f769ecadcc453c0c0ce7aa74dbf` |
| `you're not too old to get abs i'm proof \| claude \| 1x1 59s \| ad 6.mp4` | 1080x1080, 0:57.758 | `c8a829163ae794fd16146afae739335017ee0ddcf7d69415b661bd8801f452e7` |

Each has its delivery gate (2.4.0) and audio gate (2.0.0) stamp beside it, both PASS, and an independent review verdict of
SHIP (`ROUND-2-REVIEW.md` in the folder). **Re-hash all four before uploading. If a hash differs, stop and say so.** Do
not re-encode, trim or re-mux them.

Not deliverables, leave alone: the two `grok provisional` files and `GROK_AV05_PROVISIONAL_PUNCHLIST.md` in that folder
(an old trial), and Muhammad's 16:9 master (already live as `Je2yvk00SHE`).

## Work, in order

1. **Classify from the file.** All four end "Tap the button below to see how amazing you would look with six-pack abs".
   That is an ad: `/ad-setup` only, **Unlisted**, never Public, never organic, never Blotato. Filing is already done.

2. **Titles, descriptions, tags.** The 16:9's description is `youtube-description.md` in the ad folder. The two full
   files share the 16:9's timeline exactly (same 8,208 frames), so its chapters carry over; the two 59 second files get
   no chapters. Write one description file per upload beside the existing one, named the way the Ad 8 and Ad 13 folders
   name theirs. Titles follow the pattern the other ads' verticals and squares use in `Docs/AD_VIDEO_IDS.md`.
   `--synthetic true` on all four (Muhammad's AI clips and the AI goal pictures; the 16:9 is set the same way).

3. **Thumbnails that match the others (Dan's instruction for this ad; no five-choice round).** Every other ad in the
   trial campaign has its approved design in each format it runs: see
   `social media graphics/youtube/thumbnails/_trial-campaign-20261001/FINAL APPROVED/` (`Ad 3 | 9x16`, `Ad 3 | 1x1`,
   `Ad 10 | 9x16`, `RA-01 | 9x16`, `RA-01 | 1x1`). Ad 6 has only `Ad 6 | 16x9 | FINAL.jpg`, which is option **6-R3B**
   (Dan's pick: the studio-blue-171 jeans-and-glasses photo with the approved subtle age edit, warm plate, his wording).
   - Build **`Ad 6 | 9x16 | FINAL.jpg`** and **`Ad 6 | 1x1 | FINAL.jpg`** in that same design: same approved cutout,
     same plate, same type, same accent, laid out for the new shape the way the other ads' 9:16 and 1:1 finals are.
     The build code and sources are in `scripts/covers/trial-campaign-20261001/` (`round3/` holds 6-R3B;
     `round2-square/build.py` is how RA-01's square was made from an existing plate with no new generation).
   - **Reuse the approved 6-R3B cutout exactly. Do not regenerate or re-edit Dan's photo.** If the plate has to be
     extended for a taller or squarer frame, that background extension is the only image generation allowed, and it
     goes through the Codex subscription image tool (`.claude/skills/_shared/codex-image.sh --model gpt-6.1-sol
     --effort high`), never a paid API. Dan's cutout and the type are layered on in code.
   - No new wording and no claims in thumbnail copy: the words are the ones on the approved 16:9.
   - Check each beside the other ads' finals of the same shape: head and text inside the frame, nothing cut, same
     weight and spacing. Save them in `social media graphics/youtube/thumbnails/Ad 6 You're Not Too Old To Get Abs/
     trial-20261001/` and copy them into `_trial-campaign-20261001/FINAL APPROVED/`.
   - The 9:16 thumbnail serves both vertical uploads, the 1:1 serves both square uploads. Do not stop for a pick: Dan
     asked for matching thumbnails and setup in one task. Show him both images in the final report; a thumbnail can be
     swapped later with `scripts/youtube/set-thumbnail.js`.

4. **Upload all four Unlisted** with `scripts/youtube/upload.js --privacy unlisted --synthetic true --thumbnail <file>`
   (the script refuses Public). Read back on each: `privacyStatus: unlisted`, `processingStatus: succeeded`,
   `embeddable: true`, not made for kids, the custom thumbnail served (save a `readback-<id>.jpg` beside the finals,
   as the 10-02 install did). Never use YouTube's scheduling or publish-at path.

5. **Google Ads: the trial campaign `24316364155` only.** Ad 6's group is `204444440607`; its live ad is the 16:9
   `826595554443`.
   - Add four ads to that EXISTING group, one per new video, the way the RA-01 square was added
     (`scripts/ads/api/dgen-ra01-square.js` with `dgen-ads/ra01-square.json`; readback `ra01-square.result.json`).
     Headlines, long headlines and descriptions are **read back from the live ad `826595554443` and reused unchanged**
     (Dan rewrote them himself on 10-01; write no new line). Final URLs follow the campaign's pattern:
     `utm_campaign=dgen-trial-ad6&utm_content=claude-vertical-vsl`, `claude-vertical-59s-vsl`, `claude-square-vsl`,
     `claude-square-59s-vsl` (match the exact spelling the Ad 3 and Ad 10 ads in this campaign use).
   - `validateOnly` first, then apply. Ads ENABLED inside the existing group. **Budget, bids, audience, the 16:9 ad
     and every other ad stay exactly as they are.** Never enable a paused campaign.
   - Then bring the two PAUSED remarketing copies (`24305381214`, `24316408288`) in step, as the doc's "Keeping it in
     step with the cold campaign" note says: `node scripts/ads/api/dgen-rmktg-campaigns.js a --no-frequency-cap
     --apply`. It adds only the missing ads. They stay paused.
   - Leave alone: the old Demand Gen campaign `24243839443` (PAUSED; Ad 6 groups `199737961146`, `200408248299`) and
     Performance Max `24308574894` (it is at its five-video limit with the Ad 6 16:9 among them). If you think a new
     format should replace a video there, say so in the report as an option; do not change it.
   - Run `node scripts/ads/api/client.js policy 24316364155` after the apply and record each new ad's status.

6. **Record it.** `Docs/AD_VIDEO_IDS.md` (four rows), a dated section in `Docs/DGEN_CONVERSION_CAMPAIGN.md` (video ids,
   asset ids, ad ids, URLs, policy status, the recheck date one day later), the Edit Queue (`python3
   scripts/edit-queue/queue.py set AV-05 uploaded` and `set AS-04 uploaded`, then `queue.py push`), your own board line
   in `AI_COORDINATION.md` (delete the Ad 6 line in its HANDOFFS section when done, and this handoff's row in
   `Handoffs/README.md`). Check off a dashboard row only if every ad that row names is now in.

7. **Report to Dan in plain language:** the four YouTube links, the two thumbnails (send the images), what was added
   to which ad group, that the budget is unchanged, that nothing was posted organically, each new ad's policy status,
   and the date of the policy recheck.

## Traps

- **An ad never goes organic and never uploads Public.** "All platforms" in any wording is not authorization.
- Nothing here authorizes pausing, replacing or editing the live 16:9 `Je2yvk00SHE` or its ad.
- A new thumbnail or a new ad can sit in `REVIEW_IN_PROGRESS` for a day; that is normal. If one comes back limited or
  disapproved, follow the retry rule in `Docs/DGEN_CONVERSION_CAMPAIGN.md` (tamer copy is not yours to write here:
  report it).
- Secrets come from `~/.absbyai-secrets.env` and the Railway CLI. Never ask Dan for a key and never paste one.
- The main project folder's push has been stopped by other sessions' uncommitted edits since 10-01 (see the board).
  From a Codex worktree, commit only your own files and push with plain git. Do not touch the unpushed kit commits.
- No em dashes in anything written (titles, descriptions, docs, the report).

## What Dan left open from the review (not part of this task)

He approved the files as they are. The optional polish points listed for him (plank clip start, app demo labels, the
two added white flashes, the nutrition title timing) were not requested; do not act on them.

## Starter prompt

> Read `/Users/danielrose/Documents/Claude/Projects/Abs By AI/Handoffs/handoff-20261004-ad6-formats-thumbnails-and-setup-codex.md`
> and the files it lists. Name this session
> "You're Not Too Old V/S/Sh Ad Setup". Set up the four approved Ad 6 files (9:16, 9:16 59s, 1:1, 1:1 59s): make the
> 9:16 and 1:1 thumbnails that match the approved Ad 6 design and the other ads' thumbnails (use the Codex subscription
> for any image generation), upload all four to YouTube Unlisted, and add them to the Ad 6 group in the trial campaign in
> Google Ads without changing the budget or the live 16:9 ad. Do not post anything organically. No em dashes.

Model and effort: GPT-6.1 Sol, High.
