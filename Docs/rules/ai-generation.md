# Generation, source archive and blind comparisons

Read `Docs/memory/hub-clips.md`, `Docs/memory/hub-graphics.md`. Read `.claude/skills/_shared/VIDEO-RULES.md` in full before video, photo, thumbnail, cover, audio or publishing work. The December 6 video rule overrides November paid fallback. For client film masters read client-work.md. Memory: `ai-frames-start-and-end-first`, `blind-google-vs-codex-images`.

Flow Agent: one locked batch prompt for 3 to 5 clips (`--max 5`). For each shot specify “Veo 3.1 Fast, exact START/END filenames, x1, silent video”. Verify the live balance and displayed cost before submitting.

For source filing read “Every generated AI clip is filed before the job closes”. Use the M2 `clip_library.catalog_lock()` for the complete register read/merge/atomic-write transaction. At close register every clean used or unused keeper after approval, then refresh `clip_library.py sheet` and put usable IDs in the job docs.

For every image keep internal source/provenance records even when no on-screen label is needed. For deception risk, real photos and exact moving-scene disclosures read video-editing.md.

Since 2026-12-11 Claude and Codex may use the Google AI subscription (Gemini, Flow) any way that works; see the rule below. Paid Gemini API or Vertex remain forbidden.

For images, keep required Codex subscription comparisons and blind picks. Save the attempt/result and specific failure before switching. Fallback stays within existing task/session spending limits.

- AI video generation: included Flow credits only via Flow Agent batching (Dan, 2026-12-06)
- Google AI subscription: Claude and Codex may use Gemini and Flow any way that works (Dan, 2026-12-11)
- Blind Codex-vs-Google image test (Dan, 2026-10-30)
- Every generated AI clip is filed before the job closes (Dan, 2026-11-16)
- Google AI subscription first for video and images (Dan, 2026-11-08)
- AI clip frames: START and END together from the first step (Dan, 2026-11-05)

## AI video generation: included Flow credits only via Flow Agent batching (Dan, 2026-12-06)

Use Google Flow in Chrome only with available credits included in Dan's existing subscription. Verify the live balance and displayed cost before submitting. If the balance or price is unclear, credits run out, or Flow asks to buy credits, upgrade, or pay, stop and report. Do not use a paid fallback, even for a rush.

- **Preferred Flow submission method (Flow Agent batching):** To avoid repetitive clicking and "unusual activity" blocks, run `veo.py flow-agent-prompt JOBDIR --max 5` to build one locked batch prompt for 3 to 5 clips (explicitly locking Veo 3.1 Fast, exact START/END filenames, x1, silent video, never Quality unless `--dan-asked`). Upload the batch's frames once into a fresh Flow project, toggle Flow's built-in **Agent** ON, paste the single prompt, verify the queued tiles stay on Veo 3.1 Fast, and collect finished clips (`veo.py collect`). Keep single-clip manual clicking (`FLOW-RUNBOOK.md` Section 3B) only as a fallback if Flow Agent mis-pairs frames.
- **Metered video APIs stay blocked (`ZERO_CASH_ONLY`):** `veo.py route` selects Flow, and direct Google Omni and Replicate commands are blocked before reading credentials or contacting a provider. Dan confirmed (Option A, 2026-12-06) that his $40/month Google Developer Program GCP credits are reserved for the live **Abs By AI** app's Gemini API bill (which shares the billing account with prepaid auto-reload enabled) so video generation never drains the app's free buffer or triggers a card reload. Top-ups, billing changes and direct video API calls are not authorized by this workflow.
- **Why the API stays shut:** the old per-Mac $35 cap was not a shared credit balance, and Google issues credits on the activation anniversary, not the calendar-month boundary. Do not re-enable or bypass the API block until a provider-enforced credit-only route is verified for the actual billing project, with shared accounting for both Macs and in-flight requests. Top-ups, billing changes and direct API calls are not authorized by this workflow.
- Pacing limits were lifted 2026-12-11. Preserve the approved-frame and motion gates, independent review and source-archive requirements. See `.claude/skills/_shared/veo/README.md` and `FLOW-RUNBOOK.md`. This applies to the editor's video-generation workflow, not unrelated app or audio services.

## Google AI subscription: Claude and Codex may use Gemini and Flow any way that works (Dan, 2026-12-11; replaces the `agy`-only rule and the 2026-11-29 Flow pacing rule)

Standing rule for Claude, Codex and every project. Dan: *"We found out that it is okay to use other harnesses to call my Gemini subscription... We can now call Flow or Gemini, generally, any way that we want through this harness."*

- **Allowed, any method:** Claude Code, Codex and scripts they launch may use Dan's Google AI subscription however works best. That includes `agy -p`, the `gemini` CLI, `gemini.sh`, Flow in Chrome (page scripts such as the file-input catch included), Flow Agent, batches and parallel jobs. The old limits are lifted: official-`agy`-only, one Flow tab at a time, 8 to 20 second pauses and 5 to 10 items per run. Neon reviews and other Gemini work run automatically.
- **Standing Flow upload & generation authorization (Dan, 2026-12-18):** All AIs (Claude, Codex, Gemini/Antigravity) across all video editing tasks are permanently authorized to upload any needed frames to Google Flow and generate any needed clips using Dan's included Flow credits without ever asking Dan for permission. Never pause to ask permission to upload frames or submit included-credit Flow generations. Keep existing safety guardrails (included credits only, verify live balance and displayed cost, no purchases/upgrades/billing, no automated login/passwords, keep frame gates and source archiving). Memory: `flow-upload-and-generation-always-authorized`.
- **Still in force (spend and account safety):**
  - Use included subscription credits only. No paid Gemini API or Vertex, no buying credits, no top-ups and no plan upgrades unless Dan says so; the spend caps apply.
  - Never automate Google login, passwords, account settings or billing.
  - **Google warnings during editing (Dan, 2026-12-14).** Keep every video edit running on both Macs. A warning from Google, Flow, Gemini or Antigravity requires no edit pause, approval to resume, shared stop file or termination of another job. If a request fails, set aside the affected output and continue other work and reviews. If a required account check actually blocks access, leave that action pending, tell Dan what requires him, and keep working elsewhere. Do not bypass access controls. Existing spend, account, review and approval limits remain in force. This supersedes older warning stops for edits, including in existing handoffs.
- **Practical:** give each parallel Flow job its own Flow project, so frames are never mis-paired.
- Handoffs into the interactive Antigravity app still follow "Never start a handoff yourself".

Memory: `no-google-subscription-from-third-party-apps`.

## Blind Codex-vs-Google image test (Dan, 2026-10-30)

Dan, on the Google AI Ultra upgrade: "two sets of starting frames for all clips going forward, one generated by Google and one by Codex. Don't tell me which is which... Eventually I'll ask, 'Which ones did I choose the most?'" Every AI clip gets a Codex and a Google start frame shown as an unlabeled blind pair; thumbnail and cover sets keep the five Codex designs plus three unlabeled Google options; other image work gets up to three Google alternatives unless impractical (unapproved backgrounds and plates). Apply the November 8 Google-subscription-first rule; keep these subscription comparison sets and blind picks. Never reveal sources until Dan asks for the scorecard. Rule, tool and exceptions: `.claude/skills/_shared/IMAGE-GENERATION.md`, "Blind Google test" (tool `_shared/blind-image/blind.py`). This amends "No outside still-image model" in the thumbnail rules for these test options only.

**Standing approval to delete superseded film masters (Dan, 2026-11-26):** once a newer round of a client film is built and its captioned copies are verified on Drive, the full-length MP4 masters of the older rounds (not the current round, not the one before it, not R18, R14 paced copies, R15, approved openings, sources, audio or review evidence) may be deleted with literal-path `find` commands, without asking again. Record each deletion in the job notes. Dan: "yes" to deleting R22, R23, R24 and treating it as standing for older rounds.

## AI people must be as steady as camera footage (2026-12-19)

- Never cut a person from Flow's "1080p Upscaled" download. It redraws hair and beard on every frame, so they sparkle in motion while stills look sharp. Use the native take enlarged with a plain bicubic resize.
- Run `.claude/skills/_shared/framecheck/sparkle.py CLIP CAMERA_REF` on each AI clip of a person before building with it. 1.35 or less passes.
- List every such beat in the delivery plan under `ai_people`, with a `camera_ref`. The delivery gate measures them and fails above 1.35x. See `_shared/deliver/README.md`.

## Every generated AI clip is filed before the job closes (Dan, 2026-11-16)

For business production footage, every newly generated video take from Flow, a paid API or any other model goes into the existing clip library system, including unused, rejected and unreviewed takes. Preserve each full original promptly in `07 AI Generation Source Archive`, with SHA-256, original path, job/shot/model, generation or collection time and its review disposition; merge its entry into `source-register.json` on the M2 master without replacing other jobs' entries. Use the M2 `clip_library.catalog_lock()` for the complete register read/merge/atomic-write transaction. Duplicate content points to the existing source rather than creating another copy. Keep rejected/unreviewed sources outside the usable catalog.

After the existing quality and approval steps, register every clean used or unused keeper with `clip_library.py add`, preserving full clean footage and separate clean spans, then refresh `clip_library.py sheet` and put usable IDs in the job docs. Approval gates and source restrictions still apply.

Library filing is a required completion check, not a later cleanup task. Reconcile every successful generation output in the job manifest against a source-archive entry and every cleared keeper against a permanent library ID. Verify local and Drive copies by file hashes, the source register and the current human catalog; record the output count, archive references, keeper IDs and verification receipt in the job's final report. Before pausing for review, archive all outputs already generated. A failed/missing collection or mirror stays explicitly incomplete with its exact output IDs and next action; do not claim the job fully filed or complete. No extra permission is needed for this filing. This supersedes older instructions to save only clips used in approved edits or to omit rejected takes entirely. See `.claude/skills/_shared/cliplib/README.md`.

## Google AI subscription first for video and images (Dan, 2026-11-08)

Applies to both Claude and Codex, including exercise demos, editing, marketing and ad hoc generation.
- **Video:** always try Dan's existing Google AI subscription through Flow first. Check its current generation/export options and the actual result; an old note about Flow quality or resolution is not evidence that it fails now.
- **Images:** make an attempt through the Google AI subscription too. Keep required Codex subscription comparisons and blind picks; Codex's subscription remains a cost-saving alternative when needed.
- **Paid API fallback:** only after subscription generation actually fails for the requested asset, is unavailable/out of credits, or produces an output that fails the required quality checks. Save the attempt/result and specific failure before switching. A spending cap, an old API recipe, or the word "rush" alone does not skip the subscription attempt. Dan can explicitly override this rule for a particular job.
- Fallback stays within existing task/session spending limits. State the estimate, track actual spend and explain the fallback; ask only if the applicable authorization or cap does not cover it. No subscription upgrades or credit purchases are implied.
- This supersedes older Codex-only image routing, paid-1080p-first exercise recipes and rush-only API routing in skills, memory and unexecuted handoffs. Preserve required quality gates, source-blind reviews, real-photo pixels and existing approved assets. It does not change the live app's generation for visitors or narration/audio providers.

## AI clip frames: START and END together from the first step (Dan, 2026-11-05)

Dan: "I need to see start and end frames for all these images you're generating going forward in the first step, not just a start frame." Every AI clip idea first reaches Dan as a complete START and END pair; with the blind test, two complete pairs (each END on its own START's model), unlabeled. Each pair passes the frame gate and a fresh frame reviewer first. Rule: `.claude/skills/_shared/VIDEO-RULES.md` (top).
