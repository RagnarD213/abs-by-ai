# Trial campaign: install the new ad thumbnails (Claude)

**Written 2026-10-01 by Claude (Opus 5.5), on Dan's instruction.** Recommended: **Sonnet 5, Medium** (a checklist job:
12 uploads and read backs). Name this session `Trial Campaign AD Thumbnails Setup`.

**Fire only after** the Codex task `handoff-20261001-trial-campaign-ad-thumbnails-codex.md` has finished and Dan has
picked. If `picks.json` (below) does not exist, stop and say so. Do not design, regenerate or alter any image here.

## What this does

Puts Dan's chosen thumbnail on each of the 12 YouTube videos behind the six ads in Google Ads Demand Gen campaign
`24316364155` (`[DAN] [DGEN] [TRIAL] VSL page | 6 ads`). In the YouTube feed and on Shorts the video's own thumbnail
is the ad image, so this is what changes the ad. Nothing in Google Ads itself is edited.

## Inputs

- `social media graphics/youtube/thumbnails/_trial-campaign-20261001/picks.json`: per YouTube video id, the final
  file, the option Dan picked, any challenger for a later test.
- Final files: `social media graphics/youtube/thumbnails/<ad folder>/trial-20261001/<ad> | <aspect> | FINAL.jpg`.

## The 12 videos (all Unlisted; they stay Unlisted)

| ad | aspect | YouTube id |
|---|---|---|
| Ad 13 The Cost Of Getting Abs | 16:9 | `-SuKGXGcbIg` |
| RA-01 AI Got Me Abs | 16:9 | `OUw788sF1KY` |
| RA-01 AI Got Me Abs | 9:16 | `rfCsWNxuNV0` |
| Ad 10 Busy Dad Fitness | 16:9 | `Sg3vcEY2P_8` |
| Ad 10 Busy Dad Fitness | 9:16 | `4nDWFmdjzQQ` |
| Ad 10 Busy Dad Fitness | 9:16 59s | `CR4WAVmSuXY` |
| Ad 4 Stop Wasting Money On Supplements | 16:9 | `R08TPEtkjuQ` |
| Ad 3 Stop Paying Human Trainers | 16:9 | `86jbUhqBTUQ` |
| Ad 3 Stop Paying Human Trainers | 9:16 | `xlC-tigurnA` |
| Ad 3 Stop Paying Human Trainers | 9:16 59s | `-wTErCSi640` |
| Ad 3 Stop Paying Human Trainers | 1:1 | `DXRkrfvcJEM` |
| Ad 6 You're Not Too Old | 16:9 | `Je2yvk00SHE` |

If verticals or squares of Ads 13, 4 or 6 have been uploaded since (check `Docs/AD_VIDEO_IDS.md` and the live ads in
the campaign), and Codex exported that aspect, install on those too and say so.

## Steps

1. Read `.claude/skills/_shared/VIDEO-RULES.md` and `.claude/skills/ad-setup/SKILL.md` sections 4 and 5.
2. Check `picks.json` against the table: every video id has a file, the file exists, is JPG or PNG under 2 MB, and
   its shape matches the video (16:9 file on a 16:9 video, 9:16 on 9:16, 1:1 on 1:1). Look at each image once:
   whole head with hair, abs visible, a standing pool photo cropped at the waistband, text readable at phone size,
   no em dash, not the word "trick". A file that fails goes back to Codex; do not fix it here.
3. Save the current thumbnail of every video first, so the change can be undone:
   `node scripts/youtube/set-thumbnail.js --video <id> --read-only --out "<ad folder>/trial-20261001/before-<id>.jpg"`
4. Install and read back, one video at a time:
   `node scripts/youtube/set-thumbnail.js --video <id> --file "<FINAL.jpg>" --out "<ad folder>/trial-20261001/readback-<id>.jpg"`
   Open each read back and confirm it is the new image. YouTube may crop a 9:16 or 1:1 image to its own frame; if
   the read back cuts the head or the text, stop on that video and report it.
5. Confirm nothing else changed: each video is still Unlisted with the same title and description
   (`node scripts/youtube/status.js`), and the campaign's ads are still enabled:
   `node scripts/ads/api/client.js policy 24316364155`. A new thumbnail can send an ad back into review; record the
   status of all ads now.
6. Add a PostHog annotation if the stored key allows it (it lacked the permission on 2026-10-01; skip if refused),
   and record the install time, since click-through is compared before and after this moment.
7. Docs: the new thumbnail per video in `Docs/AD_VIDEO_IDS.md`; a dated section in `Docs/DGEN_CONVERSION_CAMPAIGN.md`
   with a table of video, option picked, before and read back file paths, policy status, and any challenger held
   for a later test. Push with `scripts/git/safe-push.sh` (thumbnails themselves are git-ignored).
8. Remove this handoff's rows from `Handoffs/README.md` and `AI_COORDINATION.md`. Put one short board entry up:
   recheck policy the next day, and compare click-through 7 days after the install against the 7 days before.

## Rules

- Never change a video's visibility. An ad is never posted organically; nothing here goes to a social account.
- If Google limits or disapproves an ad after the change, follow memory `ad-retry-rule-and-no-trick`, and tell Dan
  which thumbnail it was. The `before-<id>.jpg` file restores the old one with the same command.
- No em dashes in anything written.

## Done when

All 12 videos show the picked thumbnail (read back and looked at), visibility and copy are unchanged, policy status
is recorded, docs are pushed, and the result is reported in chat with a numbered action list.

## Starter prompt

Read `Handoffs/handoff-20261001-trial-campaign-ad-thumbnails-install-claude.md` and execute it. Name this session
`Trial Campaign AD Thumbnails Setup`. Codex has exported the thumbnails I picked; install each one on its YouTube
video for the six ads in Google Ads campaign 24316364155, read every one back, confirm the videos are still Unlisted
and the ads still running, and report.
