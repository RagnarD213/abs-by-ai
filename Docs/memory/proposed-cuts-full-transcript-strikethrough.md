---
name: Proposed spoken-line cuts always shown as full transcript with strikethrough
description: Standing rule (Claude, Codex, Antigravity) to present any proposed video cuts as the full continuous word-for-word transcript with strikethrough on the exact words/sentences proposed for removal.
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-02T13:18:00-06:00
---

When proposing spoken-line cuts, trims, or cutdowns for any video edit (dedicated Shorts, Shorts from long-form, short ad cutdowns, long-form, ads, website videos, or VSLs), always paste the **full continuous word-for-word transcript** of the current cut (or candidate segment) and mark every proposed deletion inline with **strikethrough** (`~~cut text~~` in Markdown, `<del>...</del>` on HTML review pages) so Dan can read straight through in one pass and immediately hear how the remaining lines flow together.

**Why:** Dan (2026-12-02, DS-45 Mr. Olympia Vacuum R1 → R2): *"This is hard for me to understand: what you're cutting. What I want is a transcript of the full off-cut video and then strike-through font on the parts you want to cut. Let's modify our video editing skills, the short form from long form, to always make this the approach and also modify this across all AIs, across Claude and Codex as well."*

**How to apply:**
- Never present proposed cuts only as timestamp ranges or bullet summaries of deleted lines.
- Paste the complete transcript from first spoken word to last spoken word, putting `~~...~~` directly on the exact words/sentences proposed for removal (keep opening clip timing noted cleanly in one line if the clip has no speech).
- Below the transcript, give the concise runtime math (current length, seconds cut, `1.0x` length, and accelerated length if speeding up).
- Applies across Claude, Codex, and Antigravity (`AGENTS.md`, `CLAUDE.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `/shorts`, `/shortad-from-longform`, `/longform-edit`, `/ad-edit`, `/client-vsl`, `/website-video`, and Codex video skills).
