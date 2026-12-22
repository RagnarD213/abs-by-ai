---
name: never-start-handoffs-yourself
description: 11-29: never start/fire a handoff by default; write it, give the starter prompt, wait for Dan to say start
metadata:
  type: feedback
---

Dan, 2026-11-29: "Never start handoffs yourself by default going forward." Then: "Only if I authorize."

**Why:** he decides when work runs; no reason was stated beyond that.

**How to apply:** write the handoff, give the ready-to-paste starter prompt and recommended model, and stop. Start it only when Dan says to start that handoff (or asked for it in the same request). This covers new sessions, background CLI launches (agy, codex, claude), scheduled auto-starts of a handoff, and automatic fresh-task video rounds. Continuing the same task in the same chat is not a handoff.

**2026-12-12 miss (WV-08 round 4):** the Stop hook flagged "start the Codex chat" as work Claude could do, and Claude launched `codex exec` itself. Dan: "Did you start your own task for this? If so, then stop that. I wanted to run this task myself." The Stop hook does NOT override this rule: when it flags a handoff-start step, answer it by keeping the step and citing this rule, never by launching. The Codex edit-queue exception covers only a job the queue registers, not Claude launching a fresh Codex chat. Claude cannot message a Codex thread directly (no send route; a messenger `codex exec` has no thread-messaging tool), so for "tell the Codex chat X" give Dan a one-line paste and put the note at the top of the handoff file.

**2026-12-12 rule change (Dan):** "I don't want you starting the next round on your own because a lot of times this task gets lost, and I don't know how to find it. Just give me the handoff, and I'll start those tasks from now on." The 2026-12-03 Codex edit queue exception is gone: no AI starts any video edit round. Home: AGENTS.md "Never start a handoff yourself". The M6 wrap-up Stop hook now treats "start the ... chat/round" and "starter prompt" steps as Dan's.

**2026-12-22 rule change (Dan):** with the 400K auto-compaction setting, he approved "yes, update the rules for all video edits": same video and same AI stay in the same chat for every round, with `RESUME.md` updated each round. Handoffs only for four reasons (another AI or unreachable Mac, setup, compacted once with a big round ahead, confused chat). He still starts any handoff himself. This replaces the 12-12 handoff after every round. Home: AGENTS.md "Never start a handoff yourself".
