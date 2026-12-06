---
name: PromptSmart Pro uploads always authorized
description: 2026-12-06: Dan permanently authorized uploading any needed teleprompter scripts directly to PromptSmart Pro without asking first; never type passwords if signed out.
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-06T23:49:00Z
---

Dan, 2026-12-06: "Going forward you're always authorized to upload anything you need to the Prompt Smart Pro."

**How to apply:**
- Whenever building or updating teleprompter documents for any shoot (`/teleprompterscripts`), automatically upload the `.docx` exports to PromptSmart Pro (`https://my.promptsmart.com/scripts`) and verify each imported card without asking Dan for permission first.
- Keep the existing credential guardrail: if PromptSmart redirects to a login screen, pause and ask Dan to sign in rather than entering credentials.
- Also preserve Dan's 2026-12-06 teleprompter cue rule: strip all editor-only / `POST:` / virtual-table / study-card notes from teleprompter documents, and keep ONLY talent/gesture directions Dan needs on camera (such as `[GESTURE TO YOUR RIGHT, CAMERA LEFT: ...]`, `[HOLD UP 3 FINGERS]`, or `[WATCH CLIP FIRST, THEN REACT]`).
