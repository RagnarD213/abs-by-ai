# Claude's scheduled tasks, moved to Gemini / Antigravity (2026-11-29)

All Claude schedules are stopped. Nothing below runs until Dan starts it in Antigravity on the M6.

| file | job | schedule | advice |
|---|---|---|---|
| 01-social-queue-top-up.md | Social queue: daily video and photo top-up | daily 6:20 AM | Move first. Waiting videos stop being queued until this runs. |
| 02-sixpackabs-articles.md | sixpackabs.com: an article for every new video | daily 10:30 AM | Move. |
| 03-youtube-pinned-comments.md | YouTube: pinned comment on every new video | daily 9:40 AM | Move. |
| 04-video-model-watch.md | Monthly check for a better or cheaper video model | 1st of the month 8:00 AM (next: Dec 1) | Move. |
| 05-follow-back-instagram.md | Follow-back review: Facebook followers on Instagram | daily 6:45 AM | Move if still wanted. |
| 06-follow-back-tiktok.md | Follow-back review: Facebook followers on TikTok | daily 7:30 AM | Move if still wanted. |
| private/07-upwork-proposals.md | Upwork: 5 proposal drafts a day | daily 7:00 AM | Dan's call: it needs a reply from him every day. |
| private/08-house-sale-replies.md | House sale: check replies | Mon to Sat 8 AM, noon, 5 PM | Do not move. It expired Nov 4. |
| private/09-daily-todo-refresh.md | Daily to-do list refresh | daily 6:00 AM | Do not move. The dashboard is paused. |

Not moved: `resume-routines-after-claude-reset` (one-time, already ran) and the August "Morning brief" cloud routine (already off).

Private files (`private/`) are kept out of git because the repo is public.

## Starter prompt (paste into Antigravity, project folder open)

> Set up my scheduled jobs from `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/gemini-scheduled-tasks-20261129/README.md`. Do files 01 to 06 in order, one at a time: read the file, check what it needs, do one run while I watch, then create the automation it describes. Do not set up 07, 08 or 09 unless I say so. Report what is running at the end.

Model: the newest Gemini Pro model in the app (Gemini 4 Neon, High, was used on Nov 27). Scheduled runs may be locked to a Flash model; check the automation screen and tell Dan which model each job will use.
