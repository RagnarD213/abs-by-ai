## Review slot sharing (2026-12-12, both Macs)

Keep the configured one M6 and two M2 production slots. Dan starts each round. Only the original editor and already requested waiters continue. Never use a vacancy to launch an editor. Keep the chat and heartbeat active, including during review. Use editroute/resume.py run for remote work so the owner and group follow the command. Use the same job ID and session identity throughout. In noninteractive shells without a chat ID, set EDIT_OWNER to the original thread ID for acquire and all subsequent calls. Batch claims supply their own token. Pre-upgrade and unidentified rounds retain normal scheduling.

1. Run editroute and editcap acquire as usual. On exit 3, keep the same round waiting via editcap.py wait JOB. An exit of 0 can mean a temporary slot. Read the message. Use GATE_GROUP=JOB for tools outside the job folder. Run production including generation under renderq.py run --group JOB -- COMMAND. Never use GATE_OFF, detached children or an outer holder spanning multiple steps or a review.
2. For a bounded, independently saved step use renderq.py run --group JOB --unit-seconds 45 -- COMMAND. Supply a verified upper bound including checkpoint and validation. The limit is 75 seconds, leaving headroom for admission. For splittable long keys use chroma-key/keypieces.run with unit_seconds and a measured frame limit. Verify each padded range and join only the kept frames. Keep fingerprints and verify timestamps, decoded seams, sync and captions. Resume with the same inputs and folder. Nested commands belong to that one unit. Leave an indivisible or unmeasured command unmarked. It waits for ordinary capacity. Do not put a whole build in a bounded wrapper.
3. Use xreview.py run or the existing gate --xreview path, outside a render wrapper. For variant subfolders set EDIT_REVIEW_JOB=JOB. The queue supplies the parent job. Capture the printed review attempt. This is independent review, never release --review. Reviewer results and retries remain tied to the exact file. Only for a lightweight diagnostic use renderq.py run --group JOB --review-check -- COMMAND. Evaluate findings immediately. Incomplete reviews require existing retry or escalation rules. No scheduling event authorizes delivery.
4. For production fixes run python3 .claude/skills/_shared/editcap/editcap.py corrections JOB ATTEMPT and wait for exit 0 immediately before the next production step. It waits at the safe boundary. If finished with no production needed, use clean JOB ATTEMPT instead. These commands confer no review clearance. A new export requires fresh gates and a new review. Use release JOB --review only at the actual handoff to Dan. Cancel with release JOB from the original owner after completing any running step.
5. Rollback on each Mac with python3 .claude/skills/_shared/editcap/editcap.py sharing disable. This stops new loans, lets current steps finish, converts borrowers to ordinary occupancy and retains checkpoints. Complete outstanding correction requests with the installed code. Verify status --json before reverting the runtime. Use sharing enable to opt new rounds back in. Never delete the registry or stop workers. Confirm installed versions using scripts/edit-queue/release.py --project "$PWD" verify and the Edit Desk machine details.

# Active edit cap (`editcap`)

**Temporary limit, December 11, 2026.** One active edit on M6 and two on M2, shared by Claude and Codex.
Existing work finishes in place. There is no automatic reset. The previous limits were two and three.
Use `../editroute/hosts.json` for the current values. Long-running waiters recheck them each time.
`EDITCAP_MAX` still overrides. The render queue limits individual steps separately.

During the switch, `~/.absbyai-editroute/cap-transition-20261211/transition.py` on each Mac holds one
reservation for old wait processes that cached the previous limit. It removes that reservation and exits
when those specific processes finish or the limits are restored. Current readers exclude this hold.

Why: on 2026-10-21 about 12 edits ran at once on the 10-core Mac, the render queue was overbooked (16-18 cores of work
on 8, ~7.8 GB swap), heavy waiters sat 3-5 hours and no video finished all day.

## For editing sessions (Claude and Codex)

`E=.claude/skills/_shared/editcap/editcap.py`

1. **Before the first production step** (render-queue job, AI generation, build) and on every resume:
   `python3 $E acquire RO-27 --title "Boring Abs At 40" --type LFC`
   - exit 0: go. Calling it again later is a harmless heartbeat; do so at each new production stage.
   - exit 3: **waiting.** Do not render, generate, build or spend. Read-only prep (reading the handoff, planning) is
     fine. Tell Dan the place in line and wait for the existing job. Follow the [review handoff](../VIDEO-RULES.md#send-every-review-round-to-the-requesting-chat) through delivery in the requesting chat.
2. **Review page up, awaiting picks, stopping for Dan:** `python3 $E release RO-27 --review --question "Approve the revised opening or list changes." --link http://127.0.0.1:PORT/`. The slot goes to the
   next edit. When Dan's notes arrive, `acquire` again: you go now if a slot is free, otherwise you wait in
   release-date order (front of the line only if your release is soonest).
3. **Edit finished** (final delivered and approved, or handed to setup): `python3 $E release RO-27`.
4. If `release` prints `WAKE claude local_...` lines, a promoted Claude waiter has no auto-start process running:
   send it that message with `mcp__ccd_session_mgmt__send_message` (or `SendMessage`). `WAKE codex <id>` lines are for
   a Codex session (`send_message_to_thread`); a Claude session cannot reach Codex threads, verify [the requesting chat follow-up](../../../../scripts/edit-watch/README.md). `python3 $E wakes --claim --ai claude` lists and claims them.

Exempt (never call it): setup/upload tasks, thumbnail and cover picks, script and doc work, status checks.

**Job names:** use the video's code (`RO-27`, `SL-18`, `DS-44`, `RA-09`), the same one the render queue shows in
`[brackets]`. Render-queue groups like `work:ro27` or `DS-40-codex` map to `RO-27` / `DS-40` automatically.

Footage preparation batches use `SHOOT-YYYYMMDD` in both queues. They count as one active production job;
their render activity renews the lease even when no SFC/LFC/AD type applies.

## The render queue enforces the cap (2026-12-23)

- A heavy or light production step starts only for a video that holds a slot. A video that renders without one joins the
  waiting line by itself (`renderq.py status` shows "no edit slot"). Work already rendering is no longer a way in.
- Setup work (Edit Queue state finalized or uploaded), quick steps and review checks pass. A video that is with Dan keeps
  its review link and may use only a genuinely spare slot.
- If ownership or capacity cannot be verified, `acquire` and `wait` exit 3. Tests: `scripts/edit-watch/test_cap_bypass.py`.
- This replaces the older notes below about counting queued steps and admitting an edit that is already running.

## See it

`python3 $E status` (read-only, no permission needed): the current slots and who holds them, the waiting list in start order
with each release date and where it came from, and edits that are with Dan or stalled. `renderq.py status` prints a
one-line summary at the bottom.

## How it works

- Registry: `/tmp/absbyai-editcap/registry.json` (`/tmp` like renderq: Codex's sandbox can write it), changed only
  under an `flock`. A reboot clears it; edits re-register on their next `acquire` or `wait`.
- **In use** = edits marked active + waiters promoted into a free slot + **any video with a step holding or waiting
  in the render queue right now**, registered or not. So edits that never called `acquire` still count, and an edit
  already running is admitted when it registers, never stopped.
- **Order:** release date from `Docs/LONGFORM_RELEASE_CALENDAR.md` and `Docs/SHORTS_RELEASE_CALENDAR.md` (the earlier
  of the two for a long-form that also has a Short there); a Shorts batch not on the calendar takes the day after its
  parent long-form (parent read from `Handoffs/video-editing/jobs.json`); ads (`RA-`) take the nearest upcoming
  release; the "2027, tentative" list sorts after all 2026 dates; anything else is last. Ties: firing order.
  `--release YYYY-MM-DD` on `acquire` overrides (use when Dan sets a priority).
- **Freeing slots:** `release`; an active edit with no `acquire` and no render-queue activity for 3 hours is marked
  stalled and loses its slot (a render-queue grant counts as activity); a promoted waiter that does not start within
  90 minutes loses its reservation. A stalled edit that comes back simply calls `acquire` again.
- Every call settles the registry (expire, then promote), so each Claude waiter's background `wait` (polls every 30 s)
  and each Codex heartbeat keep the line moving with no central routine.
- **Fail-open:** unreadable registry is set aside and restarted; a lock held over 15 s, an unwritable folder or any
  bug prints a warning and allows the edit (exit 0). Nothing here can deadlock an edit.

Limits: a Claude waiter's background `wait` dies if the app quits; after 90 minutes its reservation passes to the
next edit and `status` shows it stalled. Codex waiters only acquire a slot. Check the original chat separately.

## Files

`editcap.py` (CLI and library), `selftest.py` (`python3 editcap.py selftest`, 26 checks, temporary registry, includes
the end-to-end dry run: five edits active, a sixth waits in a background `wait`, one finishes, the sixth starts itself).
