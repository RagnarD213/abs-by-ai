---
name: copy-contest-vsl-workflow
description: "2026-12-01 standing VSL workflow (/copy-contest): Dan writes outline + ~1 min verbatim intro, then Fable, Opus, Neon and Astra compete blind section-by-section on an interactive review page and winning sections stitch automatically into one unified VSL"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-01T18:10:00-06:00
---

Dan established `/copy-contest` on 2026-12-01 after stitching the All American Greens VSL from independent Neon, Fable, and Opus drafts ("This was a substantial improvement, and the Neon entry was especially good. I think with Neon, that, and what we have here, we can change our process for VSL.").

## How `/copy-contest` works
1. **Research brief first** (`/vsl-outline` research + verified product facts/label + competitor VSL transcripts).
2. **Dan writes the outline and the opening section (roughly the first minute) verbatim.**
3. **Break everything after Dan's intro into ordered sections** and run **four contestants blind**: **Fable**, **Opus**, **Neon**, and **Astra**.
   - Use the official unmodified `agy -p` on Dan's main subscription for one complete task at a time per Mac (2026-12-11). Stop on any warning, suspension, verification or unusual activity on either Mac and tell Dan. No separate Gemini CLI, gemini.sh, token reuse, proxies, wrappers, tiny-call loops, alternate accounts, paid Gemini API or Vertex. Dan starts interactive handoffs. Codex remains excluded from marketing writing, copy contests and outline contests, including coordination and handoffs.
4. **Interactive blind review page** (`.claude/skills/copy-contest/scripts/build_review.py` served via `_shared/review_server.py`):
   - Per-section randomized blind labels (`Entry A`, `Entry B`, `Entry C`, `Entry D`) with zero model names exposed.
   - On each section, Dan picks the winning entry (with optional light notes) OR clicks `"None of these - revise all"` and writes the exact changes he wants all four contestants to make.
   - Includes live stitched VSL preview and JSON export (`decisions-rN.json`).
5. **Automated stitching** (`.claude/skills/copy-contest/scripts/stitch.py`):
   - Locks winning sections; if any sections are marked `revise_all`, generates a targeted Round N+1 revision brief containing only those unpicked sections and their locked neighboring lines.
   - Once all sections have winners, stitches Dan's verbatim intro + every winning section into one unified markdown draft, runs `voice_check.py`, emits styled Google Docs `batch.json`, and saves the hidden scorecard locally (reveal only if Dan asks).
6. **Learning loop:** Diff Dan's final polished VSL against the stitched draft and log what won and what he changed in `.claude/skills/dan-copywriting/examples/LOG.md`.
