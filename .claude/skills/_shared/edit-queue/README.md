# Edit queue status: keep Dan's Abs By AI Edit Queue current

Dan's pinned page **https://claude.ai/artifact/1r1T8Znf96XH24zHZhybHs** lists every video-editing job
(`Handoffs/video-editing/`, IDs like `RA-01`, `DS-04`, `RO-02`, `SL-01`, `AV-05`, `AS-04`). It reads each job's
status live. **Any skill or agent (Claude, Codex, Grok Bot) that edits, finalizes or uploads a video on that list
updates its status at the moments below.** The record lives in three places, and `queue.py` keeps the first two equal:

* `Handoffs/video-editing/jobs.json`: the source of truth in git
* **Google Drive `Abs By AI automation/edit-queue-status.json`** (file id `1eCS26zmSuh5weNasVTrAVpHO7xfg8rAU` since 2026-11-15): uploaded
  by `queue.py` on every change via `~/bin/rclone`. The page reads it through Dan's Google Drive connector and
  re-checks every minute, so **any agent's update shows within about a minute of the page being open**
* the artifact db `jobs/<ID>`: a mirror Claude sessions write, used when the Drive read isn't available

**ETAs (2026-11-18):** the page's "Running now" panel and the ETA line on each row come from a second Drive file,
`edit-queue-eta.json`, written every 10 minutes by `.claude/skills/_shared/eta/eta.py` (README beside it). Sessions
report steps with `eta.py`, not `queue.py`. **Page Drive id:** the status file is `1eCS26zmSuh5weNasVTrAVpHO7xfg8rAU`
since 2026-11-15 (the old `1RX-...` copy was trashed; the page read it until 2026-11-18).

## Three editors, On Hold and SRM Portfolio (Dan, 2026-12-03)

* **Gemini is a permanent editor.** Every job carries `gemini` + `geminiModel` (Gemini 4 Neon High in the Antigravity app;
  Dan starts it himself, Claude and Codex never launch it). `queue.py add` fills it from `gemini_prompt()`; the page also
  builds one if a record lacks it. Each row has three copy buttons, **Codex, Claude, Gemini**; every copied prompt names
  the handoff doc (the page prepends the path if a stored prompt lacks it).
* **`hold`**: `""` normal, `"hold"` On Hold, `"srm"` SRM Portfolio (shown under both On Hold and SRM Portfolio). Held jobs
  appear only under those two buttons, never in All/Ready/any status filter, tallies or "Waiting on you"; the dispatcher
  and `queue.py claim` refuse them. Move with `python3 scripts/edit-queue/queue.py hold <ID...> --to hold|srm|off --by Claude`.
* Held on 2026-12-03: SP-01 to SP-08 (srm); RA-02, RA-03, RA-08, RA-10, RA-11, WV-02 (cancelled 11-17, restored to
  `jobs.json` so they stay saved; raw footage is on the Seagate and Drive); every open AV/AS job.

## When to set which status (Dan, 2026-09-16)

| moment | state | who sets it |
|---|---|---|
| a session starts building the job | `in_progress` | the editing session |
| the review copy is delivered to Dan | `delivered` | the editing session |
| **Dan says the video is finalized / approved / done** | `finalized` | the session Dan says it to |
| **the finished video is uploaded and set up**: ads uploaded Unlisted and added to Google Ads (`/ad-setup`); organic uploaded Private + queued in Blotato (`/video-setup`) | `uploaded` | the setup session |
| Dan answers a "needs your call" question, or a blocker clears | `ready` (or `blocked` with the new reason) | whoever learns it |

**`finalized` means Dan's words, never a passed gate.** **`uploaded` only after the upload's visibility was read back
(Unlisted for ads, Private for organic) and, for ads, the Google Ads entry exists.** Never set `uploaded` at finalize time.

**Which job does a video belong to?** Match by the job's title or file in `Handoffs/video-editing/00-MASTER.md`. A
square/vertical of an ad maps to its `AV-`/`AS-` job. If the video isn't on the list (e.g. an editor's own 16:9 final),
there's nothing to update. If a finalized ad now owes variants (Ads 8, 9, 13, 15), add its AV/AS jobs (below).

| the overnight queue finds a claim with no heartbeat for 45 min and a dead process | `stalled` | the dispatcher only |

**`stalled` is never restarted automatically.** Look at the job's work directory first, then
`queue.py release <ID>` and `queue.py set <ID> ready` (or `needs`).

## The overnight queue (2026-09-17)

`scripts/edit-queue/dispatcher.py` launches jobs unattended every 15 minutes and its runner sets `in_progress`,
`delivered` and `needs` itself. **A session launched by the queue does not set `delivered`**: it writes
`DELIVERY.json` in its work directory and the runner sets the state after the cross-review. Routing, stop
conditions, the pause switch and the launch commands: `scripts/edit-queue/README.md`. A hand-fired session follows
the table above as before; while it builds, the dispatcher counts it toward the two-build cap and keeps out of any
job that has a work directory or a line in `AI_COORDINATION.md` ACTIVE.

## How (Claude session)

```bash
python3 scripts/edit-queue/queue.py set AV-05 finalized --by "Claude" --note "Dan finalized 09-18"
```
It updates `jobs.json` + the row in `00-MASTER.md`, uploads the Drive status file (this is what updates the page), and
prints one write entry. Mirror it to the artifact db:

* `Artifact` → `action: "write_db"`, `url: "https://claude.ai/artifact/1r1T8Znf96XH24zHZhybHs"`, `db_op: "set"`,
  `collection: "jobs"`, `doc_id: "<ID>"`, `file_path: <the printed file_path>`
* then `python3 scripts/edit-queue/queue.py mark-synced <ID>`
* commit `Handoffs/video-editing/jobs.json` + `00-MASTER.md` with the task's other changes. Other sessions often leave
  unrelated uncommitted edits; stage only these files.

**Catch up on anything Codex changed:** `python3 scripts/edit-queue/queue.py pending` prints the write entries for every
job whose status changed since the last sync. Send them in one `write_db` `db_op: "batch"` (≤ 50 per call), then
`mark-synced` those IDs. Run it whenever you touch the queue.

**New jobs** (a newly finalized ad's AV/AS pair, a new SL job): write the handoff doc and the `00-MASTER.md` row, put the
job record(s) in a JSON file (same fields as an existing record in `jobs.json`: `id, list, group, sub, title, roll,
size, file, claudeModel, claude, codexModel, codex, state, note`), run `queue.py add <file>`, and send the printed
entries with `write_db` batch. The page shows new IDs automatically.

## How (Codex or Grok Bot session)

Run the same `python3 scripts/edit-queue/queue.py set <ID> <state> --by "Codex"` (or `"Grok Bot"`) and check it prints
`Drive status file … uploaded`. That alone updates Dan's page. Then commit `jobs.json` + `00-MASTER.md`. If the upload
failed, run `queue.py push` once rclone works again, and tell Dan. Skip the `write_db` step: you can't reach the
artifact, and the next Claude session's `queue.py pending` mirrors it.

## If a write fails

⚠ **`write_db` refuses an unpinned write to a document that already exists** (`version_mismatch … carried no
if_version`, found 2026-09-17; the whole batch writes nothing). Read the versions first
(`Artifact read_db`, `db_op: "list"`, `collection: "jobs"`, `query.limit: 200`, with an `out_dir`), then add
`"if_version": <that version>` to each entry for an existing job. Brand-new job IDs need no pin.

A failed `write_db` or Drive upload never blocks the repo update: `jobs.json` still changes. For Drive, `queue.py push`
re-uploads everything. For the db, `syncedRev` stays behind and `pending` picks it up later. ⚠ rclone uses a shared
Google client id that Google is retiring during 2026 (memory `drive-backup-capability`). If uploads start failing
with quota or auth errors, that's why, and Dan needs his own client id set up.


## Display groups and the existing Drive connection

The existing artifact enumerates Dedicated Shorts subgroups. Spoken October23 Shorts use supported `Talking`; preserve actual shoot identity in `roll`, the master section and private intake map. An unsupported `sub` can hide a valid job. Search `10/23` for all30 Shorts and two long-forms. Access note: `Docs/OCTOBER23_SHARED_EDITOR_ACCESS.md`.

`queue.py` defaults to the existing dedicated-client `gdrive_backup:` connection for the same status file. Override with `EDIT_QUEUE_DRIVE_REMOTE` if needed. A successful live Drive display is not a native fallback database write; mirror revisions remain pending until the documented version-guarded native writer succeeds.

## Finished videos on the page (Dan, 2026-12-23)

* The default view is **Still To Do**: `finalized` and `uploaded` jobs show only under their own buttons and carry no starter prompts.
* When Drive is not connected, the page falls back to the artifact db plus `SNAPSHOT` in its own code; the highest `rev` wins per job. The db had stopped at Nov 18 and still called 39 finished videos Ready, so the snapshot was rebuilt from `jobs.json`. Whenever the page is republished, rebuild `SNAPSHOT` and `SNAPSHOT_DATE` again.
* A `merge` that sets `state`, `rev` and `updated` and deletes `note`, `by` and `editor` is enough to correct an old db row: the snapshot or Drive fills in the rest.
