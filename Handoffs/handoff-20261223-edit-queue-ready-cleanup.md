# QUEUE MAINTENANCE (not a video edit): clear already-edited videos out of the Edit Queue's Ready section

Written 2026-12-23 by Claude. **Dan starts it.** Claude Code on the M6, Opus 5.6, Medium effort.
Chat name: `Edit Queue Ready Cleanup`. No edit slot needed: nothing is rendered.

## What Dan asked for

> "check the Abs By AI edit queue and to remove anything like this that's already been edited from the ready section."

"Like this" is DS-28, Meal Prep. Dan fired its starter prompt on Dec 22, but he had approved R5 on Oct 17 and it went
public Oct 29 (https://www.youtube.com/watch?v=Inp5SSPxZjs). **DS-28 stays exactly as it is.** Dan: "Leave it".

"Remove from Ready" means giving a job its true status. Keep every record, brief and note; delete nothing.

## Read first

`Docs/rules/video-editing.md`, `Docs/rules/publishing.md`, `.claude/skills/_shared/edit-queue/README.md`,
`Handoffs/video-editing/00-RULES.md` section 5. Load the artifact tools.

Page: https://claude.ai/artifact/1r1T8Znf96XH24zHZhybHs (slug `06d7b8ed-9dd2-4338-b2ee-9b897d08315a`, Dan owns it, public).

## What is already known (checked Dec 23, about 10:40 AM Central)

1. **DS-28 is `uploaded` in all three live copies:** `Handoffs/video-editing/jobs.json`, the Drive status file and the
   page's database. Repo and Drive agree on the state of all 305 jobs. So its status data was not the problem.
2. **Two things in the page can still offer a finished job.** Which one Dan hit is not proven:
   - The page has a built-in `SNAPSHOT` labelled 8 Oct. When neither Drive nor the database loads, it shows only that,
     and jobs finished since then appear as Ready. RO-07 and RO-08 are examples: `ready` in the snapshot, `uploaded` now.
     DS-28's own snapshot row was not read; confirm it.
   - The default filter, "All but Finalized", hides only `finalized`. `uploaded` jobs stay in the list, and `jobEl()`
     gives every job its Codex/Claude/Gemini copy buttons whatever its state.
3. **99 finished jobs have a brief whose header still says READY**, DS-28 included.
4. **`jobs.json` has 58 `ready` jobs.** 24 are On Hold or SRM and never show under Ready. The 34 to check:
   - Dedicated Shorts (19): DS-60, 62, 64, 87, 88, 89, 90, 91, 92, 93, 94, 96, 97, 99, 100, 101, 102, 103, 104
   - Shorts from long-forms (13): SL-01, 02, 26, 27, 28, 30, 31, 34, 35, 37, 38, 39, 40
   - Long-form (2): RO-43, RO-44
5. **First look at those 34 found no finished one, but it was shallow:** a file-name search by job ID on the M6 only
   (`Docs`, `Handoffs`, `scripts/blotato/configs`, `Short-form video content`, `/Volumes/Extreme/_edit_work`).
   Not checked: titles, the M2, Blotato, YouTube, Drive.
6. SL-01 looks genuinely open. The five `abwheel-short1..5` files come from a different parent video; its brief says so.
7. SL-39 and SL-40 use group `Shorts from long-form`; the other SL jobs use `Shorts from long-forms`. The page matches
   groups exactly, so those two may be hidden. Check the page's `LISTS`.

## Do this

1. Re-read `jobs.json` and rebuild the Ready list (`state == "ready"`, `hold` empty). Other chats change it all day.
2. Check each Ready job by **ID and by title** in: receipts and approvals in `Docs/` and `Handoffs/`, `AI_COORDINATION.md`,
   `Docs/RELEASE_LEDGER.md`, `Docs/SHORTS_RELEASE_CALENDAR.md`, `Docs/LONGFORM_RELEASE_CALENDAR.md`, the finished-video
   folders, `_edit_work` on **both** Macs, and Blotato posts (published and scheduled). For SL jobs, look for Shorts cut
   from that parent; the parent being finished does not count.
3. Set the true state with `queue.py set <ID> <state> --by Claude --note "<evidence>"`:
   - `uploaded`: live or scheduled, read back from the platform or a receipt
   - `finalized`: Dan's own approval words are on record
   - `delivered`: a review copy reached Dan and he has not approved it
   - `in_progress`: a chat is actively building it
   - A similar title, a proposal or a partial render is not proof. Leave it Ready and list it for Dan as unsure.
4. Fix the page with `edit_version`, reading every part you change first:
   - Replace `SNAPSHOT` with the current `jobs.json` records and update the "8 Oct" wording.
   - Hide `finalized` and `uploaded` from the default view and rename that button to match, e.g. "Still To Do".
     Both keep their own filter buttons.
   - No starter-prompt buttons on `finalized` or `uploaded` jobs.
   - Correct the SL-39 and SL-40 group if `LISTS` confirms they are hidden.
5. Change READY to the true status in the header line of each finished job's brief. Header line only.
6. Bring the page's database up to date using the README's `pending` and `mark-synced` steps.

## Limits

- Start no edits, uploads or posts. Change no video files. Leave On Hold and SRM jobs alone.
- Leave jobs another chat is working on. If a non-Ready job looks wrong, report it; do not change it.
- `jobs.json`, `00-MASTER.md` and `Handoffs/README.md` hold other chats' uncommitted edits. Use `queue.py`, never a
  whole-file rewrite, and stage only your own changes. Push only with `scripts/git/safe-push.sh`; if it is blocked by
  others' work, say so and leave it.
- Write nothing to the Seagate (Expansion) drive.

## Done means

- Every Ready job has a one-line verdict with its evidence.
- The Ready filter on the live page matches the rebuilt list. Check it in a browser, and check that DS-28 shows only
  under Uploaded, with no starter prompts.
- With live data unavailable, the page no longer shows any finished job as Ready.
- Dan gets a short plain-English list in chat: what moved and why, what is still Ready, anything unsure.
- This handoff is removed from the OPEN list in `Handoffs/README.md`.
