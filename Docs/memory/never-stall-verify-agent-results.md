---
name: never-stall-verify-agent-results
description: "12-11 a finished-agent notice is not proof; open its output, resume own stalled work even during /eta, and brief agents never to end on \"still waiting\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: acb4aa37-0def-48cf-8b30-f89a3411d0e1
  modified: 2026-12-11T20:44:07.791Z
---

On WV-08 (All American Greens VSL, 2026-12-11) Dan's review page stalled for over an hour. Dan asked: "why didn't you start. How can we prevent stalls like this in the future".

What went wrong:
1. A background frames agent ended its turn with "Still waiting on the two hand-reveal gates." Its gate commands had in fact failed (`gate.py` called without `--spec`, after waiting 38 min for a queue slot). The harness still reported the agent as "completed".
2. The completion notice arrived together with Dan's /eta. I treated /eta as read-only, told him the frames were "finished and checked" without opening the result, and ended the turn. Nothing was running after that.
3. The agent's `until ! pgrep -f "gate.py start.png"` wait loops matched their own command line, so they never ended.

**Why:** Dan reads an ETA as a promise that work is moving. An idle chat that claims progress costs him hours.

**How to apply:**
- Before calling any agent step done, read its final report and check the files it was meant to produce: gate stamps, review files, renders.
- After answering an /eta, resume this chat's own stalled step in the same turn. The rule is now in the /eta skill.
- In agent briefs, say: never end a turn with "waiting". Block on the work (run_in_background, then wait for the notice), or report a hard failure with the exact error.
- Never use `pgrep -f "<pattern>"` in a wait loop when the loop's own command line contains that pattern. Use the PID (`while kill -0 $PID`).

Related: [[bias-toward-action]], [[notify-when-video-ready-for-review]]
