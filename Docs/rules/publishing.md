# Visibility, site removal, schedules and shared queues

Read `Docs/memory/hub-publishing.md`, `Docs/memory/hub-ads.md`. Read `.claude/skills/_shared/VIDEO-RULES.md` in full before video, photo, thumbnail, cover, audio or publishing work. Read Docs/RELEASE_LEDGER.md, ads.md, thumbnails-covers.md and the two setup handoff sections in video-editing.md.

Check `Docs/LONGFORM_RELEASE_CALENDAR.md` and `scripts/blotato/release_phases.py`, then inspect the live Blotato YouTube queue. Long-form checklist: one YouTube release per day at 9 AM America/Chicago. For kitchen content check the phase 1 and 3 exclusions, phase 2 (never Christmas Day), phase 4 (Sunday only) and salad exceptions. Verify the YouTube video is public before the other platforms release the next day at noon. If it is not, postpone those posts. Re-read every saved schedule after a move.

- YouTube AI upload disclosure: deception risk only (Dan, 2026-12-18)
- A video made private comes off sixpackabs.com the same day (Dan, 2026-11-18)
- Organic engagement after ManyChat (Dan, 2026-11-17)
- Long-form YouTube release cadence (Dan, 2026-10-28, replaces 2026-10-17)
- Shorts release cadence (Dan, 2026-10-28, replaces 2026-10-17)
- One routine queues waiting videos (Dan, 2026-10-11)
- An AD is never published organically (Dan, 2026-09-17)
- YouTube visibility — never upload Public (Dan, 2026-09-16)

## YouTube AI upload disclosure: deception risk only (Dan, 2026-12-18)

Standing rule for Antigravity, Claude, and Codex (supersedes the 2026-09-27 upload AI-label rule). Default YouTube's **AI use** / `containsSyntheticMedia` flag (and Blotato `ai_generated`) to **false / No**. Set it to **true / Yes** ONLY when a video contains a realistic-looking fabricated scene or person with real deception risk:
- **Keep ON (`true`):** AI-modifying Dan to look fatter, skinnier, or more muscular than he is in reality (beyond normal photo touch-ups); AI-modifying another person or focusing on a realistic AI person transforming; or a realistic fabricated scene viewers could mistake for a real-world event.
- **Keep OFF (`false`):** All VSLs and post-purchase upsells on funnel pages, AI B-roll of objects/food/products/sets, AI background music, AI-touched-up real photos, labeled AI goal stills, thumbnails, captions, graphics, and color grading.

Full rule: `.claude/skills/_shared/VIDEO-RULES.md` ("AI label on uploads"). Memory: `no-youtube-ai-label-vsl-upsells`.

## A video made private comes off sixpackabs.com the same day (Dan, 2026-11-18)

Standing rule for Claude and Codex. Whenever any video is made private (also unlisted or deleted) on YouTube, whoever does it, or whoever notices it, takes its page off sixpackabs.com in the same step: set its `spa_video` post (and any article post for it) to **draft**, never delete, then check sixpackabs.com's home page and /videos/ for the title and confirm the page returns 404 or is gone. A private video shows a broken player to every visitor but Dan. The hourly sync drafts pages whose video leaves the public feed (`Docs/SIXPACKABS_SITE.md`), but do not wait for it: do it by hand immediately. A page drafted by hand stays draft; restore it (publish) only when the video is public again. Verify the video's real YouTube privacy first (`curl` the oEmbed URL: 200 = public or unlisted, 401 = private). Memory: `private-video-comes-off-the-site`.

## Organic engagement after ManyChat (Dan, 2026-11-17)

Choose one specific question or reason to follow for each post. Use the post's topic and the platform's language. Include the matching spoken line on future shoots when it fits. Publishing, comment verification, and measurement follow [Docs/PINNED_COMMENTS.md](Docs/PINNED_COMMENTS.md).

## Long-form YouTube release cadence (Dan, 2026-10-28, replaces 2026-10-17)

Dan, 2026-10-28: "Okay, let's do this schedule. Let's release Daily Salad on the planned release date coming up soon, and then the shorts right after that, as we planned. All other kitchen content: fit as much as you can into the Thanksgiving to Christmas period. After the Daily Salad release and the shorts coming out from that, I want everything released before Thanksgiving to be not in the kitchen. If we do have some leftover kitchen shorts to release later, that's okay." Approved the same day: two Shorts a day from Thanksgiving to Christmas; unedited kitchen Shorts wait for February; edited studio Shorts swap into November; Pushup Masterclass out of January; the January blitz opens Sat Dec 26 with Shorts and its first long-form Sun Dec 27. Evidence record: `Docs/CONTENT_STRATEGY_RECOMMENDATION_20261028.md`.

- Organic long-forms release through Blotato at 9 AM America/Chicago, one per day, on the weekdays of the dated phase (single source: `scripts/blotato/release_phases.py`): **phase 1** Oct 29 to Nov 25: Sunday + Wednesday; **phase 2** Nov 26 to Dec 25: Sunday + Wednesday + Friday (never Christmas Day); **phase 3** Dec 26 to Jan 31: Sunday + Wednesday + Friday; **phase 4** from Feb 1: Sunday only. Never another weekday, never two long-forms on one day. A revised replacement upload uses one slot.
- **Kitchen content (Dan on the fridge/cabinet kitchen set, checked by frame, not by topic) is held out of phases 1 and 3.** The only kitchen exceptions are How I Make My Daily Salad (RO-05, Sun Nov 1) and its six Shorts. Kitchen films go to phase 2 (Thanksgiving to Christmas); any that does not fit goes to phase 4. Phase 3 (the January blitz) takes fat-loss, beginner, gym and workout content, strongest first. January topics are held back from phases 1 and 2. If a film's slot is not approved in time, put an edited non-kitchen Short there; never fill it with kitchen or January films.
- The dated calendar is `Docs/LONGFORM_RELEASE_CALENDAR.md` (use the date it gives the video; its table at the bottom records where each video was filmed). Within a phase Sundays get the strongest available film, Wednesdays the weakest (memory `longform-strength-ranking`). A film not on the calendar goes on the next free long-form day of an allowed phase.
- Before scheduling, inspect the live Blotato YouTube queue, not just a local receipt.
- YouTube goes first. Facebook, Instagram and TikTok follow the next day at noon (Monday after Sunday, Thursday after Wednesday, Saturday after Friday); 9 AM those days is a Shorts slot. Never at the same time as YouTube. Verify the YouTube video is public before the other platforms release; if it is not, postpone those posts.
- Re-read every saved schedule after a move. This binds Claude and Codex for setup, queue edits, handoffs and direct Blotato actions; `/video-setup`, `scripts/blotato/longform_queue.py`, `video_topup.py` and `release_phases.py` enforce it.

## Shorts release cadence (Dan, 2026-10-28, replaces 2026-10-17)

- Shorts post to all four platforms (YouTube, Facebook, Instagram @danrosefit, TikTok), America/Chicago, by phase: **phase 1** (Oct 29 to Nov 25) Mon, Tue, Thu, Fri, Sat at 9 AM, no kitchen footage except the salad family; **phase 2** (Nov 26 to Dec 25) 9 AM and 6 PM on every day without a long-form (two a day), kitchen Shorts first; **phase 3** (Dec 26 to Jan 31) 9 AM and 6 PM on Mon, Tue, Thu, Sat (8 a week, Sat Dec 26 included), no kitchen Shorts, Oct 23 gym how-tos held for here; **phase 4** (from Feb 1) Mon to Sat at 9 AM, leftover kitchen Shorts allowed. A long-form day whose film is not approved becomes a Short day (one 9 AM Short).
- Dedicated and cut Shorts share the same slots (the old Thursday-only rule for dedicated Shorts is retired). Never before the parent long-form is public. Each new long-form gets 3 Shorts. Every Short with a public parent gets YouTube's Related Video link to it. Unedited kitchen Shorts are not scheduled for editing now; if they are edited later they go to February.
- Adding a 6 PM Short on long-form days in January: only as a two-week test, and only when (1) at least 14 days of approved, set-up Shorts are ready and (2) the median 7-day organic engaged views per Short (December two-a-day month versus November, at least 10 mature Shorts per comparison) has not fallen more than 20%. Remove the extras if total organic engaged views do not rise.
- Dated plan, open slots and editing deadlines: `Docs/SHORTS_RELEASE_CALENDAR.md`.

## One routine queues waiting videos (Dan, 2026-10-11)

- When Blotato is full, a finished video goes on `scripts/blotato/video_waitlist.json`. The daily `social-queue-daily-refresh` routine (`scripts/blotato/video_topup.py`) queues waiting videos as room frees: long-forms on the long-form days and Shorts in the Short slots of the dated phase (`scripts/blotato/release_phases.py`), videos before photo posts. Waitlist entries carry `kitchen` / `gym` flags so no kitchen entry lands in phases 1 or 3. Never create a scheduled task or routine that queues a single video; they conflict. Claude and Codex both. Detail: `/video-setup`.

## An AD is never published organically (Dan, 2026-09-17)

- **An ad video never goes out on an organic channel — not Facebook, not Instagram (either account), not
  TikTok, not Blotato, not YouTube Public — no matter how the request is phrased.** An ad lives as an
  UNLISTED YouTube upload that Google Ads points at (`/ad-setup`), and nowhere else. Organic distribution is
  for content videos (`/video-setup`).

Full rule: read `.claude/skills/_shared/VIDEO-RULES.md`.

## YouTube visibility — never upload Public (Dan, 2026-09-16)

- **Never upload any video to YouTube as Public, and never use YouTube's native scheduling/publish-at path.** This applies to API uploads, Studio uploads, scripts and manual work. The upload-time visibility must always be non-public.

Full rule: read `.claude/skills/_shared/VIDEO-RULES.md`.
