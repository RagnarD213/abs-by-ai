# Handoff: Fill no-video days on @danrosefit + @abs.by.ai with image posts

- **Handing off from:** Claude Code
- **Handing off to:** Claude Code (fresh session — execution, not this brainstorming/scoping session)
- **Reason for handoff:** New work not yet executed, per Dan's request 2026-08-26
- **Status:** Ready for implementation

## Note on "VidTao" in Dan's request

Dan asked (voice-dictated) to "schedule in VidTao." **VidTao is a competitor-research tool
(YouTube ad scraping) — it has no scheduling capability** and is not connected to these
Instagram accounts. The actual scheduling platform for both `@danrosefit` and `@abs.by.ai` is
**Blotato** (accountId `67203` and `65632` respectively) — that's almost certainly what he meant
(a Wispr Flow mis-hearing of "Blotato"). This handoff schedules through Blotato. If Dan actually
wants something in VidTao, he'll need to say what — VidTao can't take a scheduled post.

## Goal

Both Instagram accounts currently run a 100%-video queue: `@danrosefit` posts a reel, then
`@abs.by.ai` mirrors the same reel ~24h later (see `AI_COORDINATION.md` "@danrosefit Instagram
queue" entry for the full mirror-migration history). Dan wants **image content added on every
day where an account currently has no video scheduled**, each with its own written caption, so
neither account goes dark and the feed gets some non-video variety.

## Current schedule snapshot (pulled 2026-08-26 — RE-PULL BEFORE EXECUTING, this will have moved)

Every existing entry posts at 22:00 UTC (one exception noted). Pull the live queue first:

```
blotato_list_schedules (paginate with cursor until exhausted)
```
Filter to `accountId` 67203 (`@danrosefit`) and 65632 (`@abs.by.ai`).

As of 2026-08-26, video-scheduled days were:

| Account | Video days (2026) |
|---|---|
| `@danrosefit` | Aug 27, 29, 30, Sep 1, 3, 5, 7, 8, 10, 12, 14, 15, 17, 21, 22 |
| `@abs.by.ai` | Aug 28, 30, 31, Sep 2, 4, 6, 9, 11, 13, 16, 18 |

Computed gap days (no video that day) over the same Aug 26 – Sep 22 window:

| Account | Gap days needing an image post |
|---|---|
| `@danrosefit` | Aug 26, 28, 31, Sep 2, 4, 6, 9, 11, 13, 16, 18, 19, 20 |
| `@abs.by.ai` | Aug 26, 27, 29, Sep 1, 3, 5, 7, 8, 10, 12, 14, 15, 17, 19, 20, 21, 22 |

**Keep the existing mirror rhythm rather than inventing a new one:** post the image originally
on `@danrosefit`'s gap day, then mirror it to `@abs.by.ai` ~24h later with the CTA line rewritten
to point at `@danrosefit` (exactly how the video mirror pattern works — see
`danrosefit_finish_mirror.py` logic in the migration history). Checking the two gap lists above
against each other confirms this holds: every `@danrosefit` gap day + 1 lands on an `@abs.by.ai`
gap day, so there's no day-collision to resolve. `Sep 19`/`Sep 20` are gap days on both accounts
simultaneously (no mirror relationship needed there — just post an original on each, or mirror
normally, either works since both are open).

The **exact day list above will be stale by the time this executes** — the queue keeps extending
and Dan may add/cut videos in the meantime. Re-derive it live: pull the current schedule, walk
day by day from "today" through the end of the current queue, and mark any day with zero
scheduled post on an account as a gap day for that account.

## What to build for each gap day

1. **Source an image.** Do not generate a new photo — use real assets. In rough priority order:
   - Dan's personal photo library already staged for `@danrosefit` in
     `Short-form video content/instagram-danrosefit/` (gitignored — personal photos, not in git).
     This is the same folder Step 1 of the account migration used for bio/highlight images; check
     it first for unused physique/gym/jiu-jitsu shots.
   - Stills pulled from footage already in `/Volumes/Extreme/` (shoot photography, not video
     frames — see memory `cover-photo-selection`: covers/stills use shoot photography, never a
     hunched or soft-abs frame grab).
   - Real transformation/before-after photos ARE fine here (this is organic content, not a paid
     ad — the side-by-side ban is an ad-compliance rule, not an organic one; see
     `shorts-organic-research` memory: ad-only restrictions don't apply to organic posts).
   - Do not reuse a photo already posted/pinned earlier in the `@danrosefit` archive-split without
     checking `Docs/INSTAGRAM_danrosefit_STEP1_AND_WEEK1.md` first for what's already public.
   - If genuinely nothing suitable exists for a given day, say so rather than forcing a weak
     placeholder — better to leave that day's gap open than post something off-brand.

2. **Write a caption.** Match the register already established in the reel captions — direct,
   declarative, benefit-first, no hype-closer, no AI writing tells (see `/scriptfromoutline`
   skill's "no AI tells" section: no em dashes in the caption, no self-answered rhetorical
   questions, no coined compounds). Look at 3–4 of the currently-queued reel captions (full
   report from the 2026-08-26 audit is above / re-pull via `blotato_list_posts` /
   `blotato_list_schedules`) to calibrate tone before writing. CTA: `AbsByAI.com` (camel-case, per
   the locked style — see memory `shorts-production-style`), not a spoken "link in bio" line since
   there's no video to speak it in.
   - `@abs.by.ai` mirror posts reuse the same image with the CTA line rewritten to
     `Full breakdown from @danrosefit 👇` (the exact pattern the video mirrors already use).

3. **Schedule via Blotato**, not VidTao (see note above):
   - `blotato_list_accounts` → confirm `65632` = `abs.by.ai`, `67203` = `danrosefit` (unchanged
     as of 2026-08-26).
   - `blotato_create_post` with the account's `mediaType` requirement — Instagram accounts here
     require `story|reel` per `blotato_list_accounts`'s `requiredFields`; **confirm at execution
     time whether a plain photo/image mediaType is accepted for these two accounts** (it may need
     to go up as `mediaType: "post"` or similar — check the current `blotato_create_post` schema,
     don't assume the reel requirement blocks a photo).
   - Upload the image asset first via `blotato_create_presigned_upload_url` if the create-post
     call needs a hosted URL rather than a local file.
   - Set the scheduled time to the account's usual daily slot (22:00 UTC, matching the existing
     cadence) on that gap day, unless that collides with something newly added to the queue.

## Acceptance criteria

- Every gap day identified in a fresh pull of the live schedule (not just the Aug 26 snapshot
  above) has an image post scheduled on the correct account, with its own caption.
- `@abs.by.ai` image posts mirror `@danrosefit`'s with the CTA line swapped, same as the video
  mirror pattern — no day where `@abs.by.ai` runs a bare "link in bio"-style CTA.
- No side-by-side before/after image is used in a way that reads as a paid ad creative — this is
  organic, but keep it tasteful and consistent with the account's established look.
- Re-read the live Blotato queue after scheduling and confirm every intended post actually landed
  (id, account, scheduled time) — don't trust the create call's 200 alone.
- Report back to Dan: which gap days got filled, which (if any) were skipped for lack of a good
  image, and the exact captions used.

## Risks / cautions

- **This touches Blotato's live posting queue for two real Instagram accounts** — verify each
  scheduled time individually to avoid double-posting on a day that already has a video (the gap
  list must be re-derived live, not copied from this doc).
- Personal photos live outside git (`Short-form video content/instagram-danrosefit/` is
  gitignored) — don't accidentally commit anything from that folder if any script work touches it.
- No production code, no deploy, no native-retest trigger expected from this task — it's pure
  content scheduling.

## Exact next action

Execute this handoff in a fresh session: re-pull the live Blotato schedule for both accounts,
recompute the gap-day list, source images, write captions, and schedule via Blotato. Report the
final fill list to Dan.
