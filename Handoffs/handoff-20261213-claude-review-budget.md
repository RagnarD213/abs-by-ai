# Claude review limits and ChatGPT Dot alerts

December 13, 2026 · Implementation on M6 and M2 · Dan starts this in Codex on M6, GPT-6.3 Astra, High effort. This is a workflow change covering CONTENT and AD reviews. It does not start an editing round.

## Dan’s latest amendment, December 13, 2026 at 1:56:52 p.m. Central

> One change to the plan: after 24 hours let's resume doing Opus reviews on VSLs and upsell tests, only using Gemini Opus. Call the Opus model through Gemini after 24 hours

This supersedes the blanket pause below only for VSLs and upsell tests. The provider restriction for these reviews continues after Thursday. All other decisions stand.

## Earlier instructions, verbatim

> Okay let's implement all the changes you recommend with these exceptions:
>
> - Let's temporarily eliminate Claude reviews until Thursday at 10 am, when it resets, and then go back to doing reviews with Opus.
> - Let's eliminate Fable reviews permanently unless I explicitly request one. No video should ever be reviewed by Fable unless I explicitly request it in the prompt.
> - I want my ChatGPT dot to give me an alert if we are over that usage budget that you establish in D and then to give me the option to disable Opus reviews every time we're over budget.
>
> Yes I think this will be sustainable because I'm not going to use Claude for direct video editing or I'll use it very little for direct video editing going forward. I'll use it mostly for reviews. It's just this week we got to get through.  Okay give me a handoff to go ahead and implement that plan.

## Implement and verify

Dan approved the conservation plan with the changes above. This document incorporates the approved plan. Use the original audit only as evidence if needed, at `/Users/danrrose/Documents/Codex/2026-12-13/Claude usage audit and plan.md` on M6. Its permanent removal of automatic Opus reviews was superseded. Do not re-propose the plan. No Claude calls are needed for implementation or testing.

Start in `/Users/danrrose/Projects/Claude/Projects/Abs By AI` on M6. Inspect Git, AI_COORDINATION.md, current shared rules, Docs/rules/{handoffs-and-models,video-editing,code-and-deploy,client-work}.md and .claude/skills/_shared/VIDEO-RULES.md. Inspect the paired M2 via the configured m2 connection and verify the active production copies on both Macs. Protect concurrent edits. Use the existing release and sync process. Keep one dated source of truth for these new decisions and fix conflicting active defaults at their source. Do not start another session, edit round, contest, marketing writing, upload or publication.

### 1. Change the actual reviewer selection first

Applies to all video work on both Macs, including organic content, long and short videos, ads, VSLs, websites, upsells, client/SRM work, demos, trial runs, comparisons, component checks, revisions, retries and direct reviewer calls. Cover Claude agents, Codex, Gemini, queue workers, custom scripts, scheduled work and current handoffs. A rule change alone will miss calls.

- **Before Monday, December 14, 2026 at 1:56:52.280 p.m. Central** (2026-12-14T19:56:52.280Z, exactly 24 hours after Dan’s message), use the Claude-off column for all videos. No Claude reviewer through any provider. Use this fixed timestamp even if installation is later.
- **From that moment, VSLs and upsell tests only** resume Opus reviews through Dan’s included Google AI Ultra subscription in Gemini/Antigravity. Use Claude Opus 5.5 via Antigravity for the Opus pass. Keep the independent audiovisual review and all other checks. Use the after-reset pairing for these jobs early, with Google-hosted Opus. For a Claude-edited VSL or upsell test, keep Astra and Neon independent and add the requested Google-hosted Opus pass separately. Never treat Opus as a watching reviewer. Determine eligibility from the actual project and test type. An ad, website, ordinary upsell or client label alone does not qualify. A VSL qualifies regardless of its other labels.
- **Provider restriction for eligible work.** At launch verify the live Google model selection, included access and available Antigravity Claude/GPT quota. Dan’s screenshot showed 0% weekly remaining with a rounded one-day reset. The Gemini model balance and five-hour balance cannot establish availability. Verify the returned model and provider and save them with the review. Use the Google subscription only, including retries and after Thursday. No direct Claude account, Claude CLI, paid API, Vertex, Fable, model substitution or extra charges for this pass. If unavailable, continue independent checks, report the pending Opus pass, and retry only that missing pass in the existing authorized job when quota returns. Do not mark it complete, repeat finished reviews, start a new editing round or launch an interactive Antigravity handoff.
- **All other work** uses the Claude-off column until Thursday, December 17, 2026 at 10:00 a.m. America/Chicago (16:00 UTC). At that instant automatically restore normal Opus review positions for other jobs under the after-reset column. Keep the Google-only rule above for VSLs and upsell tests. Replace the old organic-only exception. Apply whichever period is current when installed. No new review of an already completed delivery solely because the time changed.
- **Permanent Fable rule.** Never review a video with Fable unless Dan explicitly requests a Fable review in his own current prompt for that video. No category, model fallback, command flag, old prompt, handoff, task label, generated instruction, budget reset, retry or test authorizes it. The quoted policy is not a request for a review. Enforce this at selection and immediately before launch. With no verifiable explicit request, exclude Fable. Scope any explicit exception to the requested review only, with no carryover to other versions or rounds. The early Google exception authorizes Opus only. No live Fable test.
- A Dan-selected Opus pause takes precedence over both Opus routes. Use the Claude-off column while that pause is active. A budget overrun alone never turns off Opus or pauses editing.

| Editor | Claude off, routine | Claude off, critical | After reset, routine and critical |
|---|---|---|---|
| Codex Astra or Sol | Neon | Neon + Astra | Neon + Opus |
| Gemini Neon | Astra | Astra + Neon | Astra + Opus |
| Claude | Astra + Neon | Astra + Neon | Astra + Neon |

Use fresh blind sessions. Astra and Neon watch and listen end to end. Opus uses frames and audio measurements. Preserve at least one independent audiovisual reviewer, all existing technical and client checks, private delivery and Dan’s approvals. Keep automated checks silent. Use included subscriptions. No purchases, paid fallbacks or changes to account settings.

Inspect .claude/skills/_shared/xreview/{xreview.py,queue_review.py,README.md,test_xreview.py}, reviewer agents, review and delivery gates, client tools, live releases, skill copies and direct Claude CLI launches outside xreview. The existing route inserts Fable on critical jobs, the temporary rule expires, and comparison flags can select individual models. Cover every path. Keep the approved reviewer list and time with each receipt. Validate it against the rule in effect at review time, including across the reset. On failure retry only the missing reviewer if the export, plan, checks and applicable evidence match. Never reuse an approval for a different export. Avoid rerunning completed work solely because routing changed.

### 2. Get current work moving without starting new rounds

Recheck the actual state and owners first. Two M6 follow-ups were ACTIVE for Thursday 10:02 a.m. Central on December 13. Use the Codex automation tool to inspect and update the existing follow-ups in place, retaining their original chats, scope, safeguards and stopping conditions. Verify readback. No duplicate follow-ups or reset-time replay.

- **All American Greens: Does Your Soup Contain Toxins?** Existing M2 revision check `f0552100-6446-4ea6-a438-7c37dc418875` was waiting only for Opus. Preserve valid checks and obtain any now-missing audiovisual review.
- **All American Greens: 3 Toxin-Containing Foods You Should Avoid** Existing M2 review delivery `edbdacc1-0227-4bed-842c-bdfe2919d390` was waiting for Claude. Reconcile Docs/RA37_AAG_L02_R1_CHECKPOINT_20261211.json and the live state.
- **Joint Vigor Upsell 1** Check the pending fourth-round client review and other active Claude-only waits on both Macs. Apply the new reviewer policy to current authorized work. Preserve separate client requirements, verification of each version, any unrelated hold and the original owner.

Once tested and installed, remove obsolete Claude-only waits so existing authorized rounds can proceed under the current route. Do not auto-launch a next round, create a new handoff session or redo already delivered work. Report what actually resumed and remaining blockers by full video title.

### 3. Deliver the budget choice through Dan’s ChatGPT Dot

Use a single account-wide monitor on M6 covering both Macs. Keep Google-hosted Opus usage separate from the direct Claude budget. Use an actual current Claude **weekly total** percentage and reset time from a verified read-only source. Validate against Claude Settings → Usage. Do not use the Fable sublimit, session window, token estimates, Duet credits or old cached samples. The local plan-usage-history.json had gaps. Never spend Claude usage just to poll. Handle missing/stale data visibly, retry safely and never invent an overage or clear a pause from an invalid sample.

- Budget D starts at Thursday 10 a.m. Central. Allow 12 cumulative percentage points per 24 hours, ending at 84% with 16% in reserve. At 10 a.m. Friday through Thursday, thresholds are 12, 24, 36, 48, 60, 72, 84% for the closing week. Use the new week once reset is confirmed. For within-day checks use the elapsed fraction of that daily pace. Alert when actual exceeds budget, never on equality. Compare like-for-like precision. Record actual weekly readings at each daily checkpoint and track the full first week.
- Use the ChatGPT Dot on Dan’s M6. Inspect available notification and reply controls. The Codex automation_update tool supports recurring local heartbeats, but verify actual **Dot** delivery and response handling. A scheduled check, a silent log, a generic Mac banner or a normal chat message alone does not verify Dot. Keep routine checks quiet. If the Dot has no native buttons, provide a direct, actionable reply choice through the alert. Do not claim success without end-to-end evidence. If Dot delivery genuinely cannot be verified, complete all other parts, report the specific limitation and identify any verified fallback separately.
- Alert promptly on each new over-budget crossing and at each new daily checkpoint still over budget while Opus is enabled. Include actual percentage, budget, gap in percentage points, reset time and the choice **Disable Opus reviews until reset** or **Keep Opus reviews on**. Deduplicate repeated polls and both Macs for the same event. A Keep decision never suppresses the next over-budget event. When already paused, report the paused state on each new over-budget event and offer to keep reviews disabled until reset. On initial installation, show the current overage and temporary pause if still applicable.
- A threshold never disables reviews by itself. On Disable, apply to both Macs before the next launch, persist across restarts, confirm both readbacks, use Claude-off routing and automatically resume Opus on the next actual weekly reset. Allow early re-enable by Dan after the initial mandatory pause. Keep or no answer leaves Opus enabled when otherwise eligible. Reject stale replies after reset. Never use Fable as a substitute. Do not block production. Verify one monitor, one alert per event, response handling and next run.

### 4. Reduce other Claude consumption

Use Codex for new main edits by default and Codex or Gemini for routine production, research, administration, troubleshooting, file handling, rendering, measurements, image and footage preparation and bulk testing, subject to existing specific asset rules. Claude is mainly for reviews, occasional difficult editorial decisions and direct editing when Dan chooses it. Respect existing owners and Dan’s choices. Keep marketing writing with its authorized owners. Fable is for explicit requests only. Keep the existing 400K compaction setting. Default to one Claude session per task with a concise brief. Prevent automatic extra Claude agents and automatic Claude test batches. Use isolated offline tests. Log launches on both Macs by job, model, reason, file, timestamp, retries and returned usage, deduplicating copies. Compare missed issues and revision counts with the prior week after seven days. Keep the over-budget alert running beyond that measurement period.

### 5. Acceptance and delivery

Test both machines without real Claude reviews. Simulate immediately before, at and after both the Monday cutover and Thursday reset. Test VSLs, upsell tests, unrelated work, exhausted Google quota, incorrect provider or model, no direct Claude fallback, and a Dan-selected pause. Test every editor and tier, explicit and absent Fable requests, stale authorizations, direct calls, retries, failed reviewers, changed files and old valid receipts. Test meter readings under, at and above budget, missing samples, repeated crossings, consecutive days over budget, both choices, no reply, restart, duplicate suppression and restoration. Verify actual Dot delivery with a clearly labeled test that cannot change real settings. Verify the live queue and deployed versions on both machines, the two follow-ups and all current holds. Preserve other owners’ work. Follow project Git and deployment rules, verify saved automation state and log evidence. Close the open handoff entry once executed. Report what is live, the next reset, any unverified part, and the precise action the Dot offers. Do not claim a future reset already occurred.
