## Video setup handoffs go to Codex (Dan, 2026-12-10)

All AIs, including Claude, Codex and Gemini in Antigravity, address every new video setup handoff to Codex. This covers paid ads, organic long-form videos, Shorts/Reels, website videos, VSLs and checkout upsells. Give Dan the verified handoff path and a ready-to-paste Codex starter. Dan starts the setup chat himself. Reuse existing assets, approvals and cover picks, and follow the publishing rules for the video’s category. For setups requiring eight blind thumbnail choices, Codex makes five designs and uses Google Flow in signed-in Chrome for the three Google designs under the existing Flow rules. Codex uses approved marketing wording verbatim and flags missing wording for Dan while continuing technical setup.

## Exercise B-roll shows active reps, not sitting in the machine (Dan, 2026-12-06)

Standing rule for Antigravity, Claude and Codex across all video formats. Always choose exercise B-roll showing active reps from first frame to last frame, never sitting, resting, or pausing in a machine unless Dan is specifically talking about that or there is a very strong reason. Verify trim ranges on dense frame strips before locking the cut. Full rule: `AGENTS.md` and `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `exercise-broll-active-reps-only`.

## Contest task names in the sidebar (Dan, 2026-12-03)

For **contests only** (whenever a task or handoff explicitly says it is a contest of any kind: funnel design, copywriting, label design, packaging, VSL copy, etc.), immediately rename the current Antigravity conversation at the start of the task to `<BRIEF DESCRIPTION> - <MODEL>` in ALL CAPS (e.g., `FUNNEL DESIGN - NEON`, `FUNNEL DESIGN - CARBON`, `LABEL DESIGN - NEON`, `VSL COPY - NEON`; or `<BRIEF DESCRIPTION> - COORDINATOR` for a separate coordinator tab) using `ConversationService/UpdateConversation` (per the `conversations` skill) on `$ANTIGRAVITY_CONVERSATION_ID`. Also include `Name this chat "<BRIEF DESCRIPTION> - <MODEL>".` in every contest handoff starter prompt. Do not use this format for regular non-contest tasks, and keep blind review outputs free of model names. Full rule: `AGENTS.md`. Memory: `contest-task-sidebar-naming`.

## Past-channel credibility

When establishing Dan’s Six Pack Shortcuts or SixPackAbs.com channel history, use the [two-shot desktop YouTube credibility standard](.claude/skills/_shared/VIDEO-RULES.md#sixpackabscom-channel-credibility): Dan speaking, then Dan exercising shirtless, with genuine view and subscriber counts visible in both.

## Transformation photos in every video edit (Dan, December 2, 2026)

Across all formats and editors, including Claude, Codex and Antigravity, show before and after photos separately. Between the last before photo and the first after photo, return to live presenter footage for a few full seconds (aim for three seconds or more). A transition, graphic, or one-frame flash does not count. If the timeline has no suitable camera footage, hold the after photo for a later presenter beat. Verify the separation on the rendered timeline, including shortened and reformatted versions.

Use Dan’s first-person label **Real Photos of Me** for a group and **Real Photo of Me** for a single real photo. This replaces third-person labels and older default wording for these cards. Preserve exact job-specific wording Dan chooses.

# Antigravity Persistent Memory & Improvement Loop (Abs By AI)

This file wires Google Antigravity into the **single shared brain** already used by Claude Code and Codex for the Abs By AI workspace. Do not create separate memory silos (no separate Obsidian vault or disconnected notes).

---

## AI-generated scene disclosures (reaffirmed Dan, 2026-12-06)

For moving AI scenes that require disclosure, use **Dramatization - AI-generated animation** (`scene_text(motion=True)` from `.claude/skills/_shared/scene_disclosure.py`) in small phone-readable light-gray (`#C8CDD1`) Poppins Medium text with a dark edge and subtle shadow, horizontally centered near the bottom of the finished frame for its full duration (clear of captions and watermarks). Never use old top-left `AI-GENERATED` corner pills on any format (including Shorts). Follow the [shared scene disclosure standard](.claude/skills/_shared/VIDEO-RULES.md#ai-generated-scene-disclosures), including for clips inside other footage. It supersedes older moving-scene label examples.

## 1. Full Rules Coverage (Bypassing the 24 KB Per-File Cap)

Antigravity automatically loads the first 24 KB of `AGENTS.md` (roughly lines 1–112) and truncates the rest. To ensure zero standing rules are lost:

- The workspace startup hook (`.agents/hooks.json` → `.agents/hooks/session_start_memory.py`) automatically reads `AGENTS.md` live at the start of every new session and injects the full remainder (past byte 24,000) plus the merged `MEMORY.md` index.
- **Fallback:** If you are in a resumed, compacted, or CLI session where the startup hook message is not present in context, read `AGENTS.md` from line 110 to the end and read `MEMORY.md` before starting any domain task (video, ads, writing, design, publishing, deployments, or machine changes).

---

## 2. Where Shared Memory Lives (Read Before Acting)

| Layer | Location | Purpose |
| :--- | :--- | :--- |
| **Local memory (canonical on Dan's Mac)** | `~/.claude/projects/-Users-danrrose-Projects-Claude-Projects-Abs-By-AI/memory/` (index: `MEMORY.md`) | All 360+ memory files, including private/local-only entries |
| **Repo memory mirror (PUBLIC)** | `Docs/memory/` (index: `Docs/memory/MEMORY.md`) | Public-safe mirror synced via `scripts/sync-memory-to-repo.sh` |
| **Standing rules (all AIs)** | `AGENTS.md` (and `CLAUDE.md` summary) | Non-negotiable business, production, and routing rules |
| **Active coordination board** | `AI_COORDINATION.md` | Open multi-AI work, blockers, ownership (re-read before claiming/editing) |
| **Dan's open decisions** | `Docs/DAN_DECISIONS.md` | Items waiting on Dan |
| **Workflow skills** | `.claude/skills/` and `~/.gemini/config/plugins/migrated-settings/skills/` | Step-by-step procedures, recipes, and quality gates |

**Before starting work in any domain:**
1. Scan the `MEMORY.md` index injected at session start (or read it from disk) and open any memory `.md` file relevant to the task so you never repeat a past mistake.
2. Check `AI_COORDINATION.md` before modifying shared code, schedules, or active video/ad jobs so you never overwrite work owned by Claude or Codex.
3. For any video, photo, thumbnail, cover, audio, or publishing work, read `.claude/skills/_shared/VIDEO-RULES.md` first.

---

## 3. Continuous Improvement Loop (Write Back What You Learn)

Whenever Dan corrects you, gives a new preference or rule, approves a standard, or you discover a non-obvious trap/fix that future sessions should know, **close the loop immediately** so Antigravity, Claude, and Codex all get smarter together:

1. **Put the lesson in the right home:**
   - **Durable preference, feedback, or project fact** → Create or update a Markdown file in the local memory folder (`~/.claude/projects/-Users-danrrose-Projects-Claude-Projects-Abs-By-AI/memory/<slug>.md`) using standard YAML frontmatter (`name`, `description`, `metadata: {node_type: memory, type: feedback|project|user|reference, modified: <ISO-8601>}`) and add a concise 1-line link to `MEMORY.md`.
   - **Standing rule every AI must always obey** → Add a dated `## <Rule Title> (Dan, YYYY-MM-DD)` section near the top of `AGENTS.md` (linking the memory slug) and add a brief matching entry to `CLAUDE.md` if appropriate.
   - **Workflow trap, calibration, or recipe** → Update the relevant skill in `.claude/skills/<skill>/SKILL.md` (and mirror the update to `~/.gemini/config/plugins/migrated-settings/skills/<skill>/SKILL.md` if that copy exists).
   - **Open task state** → Update only your own entry in `AI_COORDINATION.md` (≤3 lines, ≤80 words, dated; delete it once finished and approved; run `scripts/board-check.sh`).
2. **Public Repo Privacy Guard (CRITICAL — `abs-by-ai` is a PUBLIC GitHub repo):**
   - Before syncing any memory entry to `Docs/memory/`, decide if it is private (Dan's personal life, health beyond public videos, money/finances, legal matters, other people's private names/emails, credentials/logins, or live product vulnerabilities).
   - **If private:** Add its slug (without `.md`) to `.repo-private` in the local memory folder so it stays on Dan's Mac only.
   - **If safe for the repo:** Run `scripts/sync-memory-to-repo.sh` (which runs the secret scanner and rebuilds `Docs/memory/`), then push with `scripts/git/safe-push.sh -m "Sync memory: <short topic>" -- Docs/memory` (plus any edited shared files like `AGENTS.md`).
3. **Confirm briefly in chat:** Tell Dan in one plain-English line what lesson was saved and whether it was kept local-only or synced for all AIs.

---

## 4. End-of-Task Wrap-Up (Exact Copy of Claude & Codex, Dan's Preference)

Installed globally on both Macs at `~/.gemini/config/plugins/task-wrapup/` (rule + `Stop` hook `wrapup_check.py`) and repeated here for any session without global plugins.

Whenever a reply finishes a task, finishes a work phase, or stops to wait for Dan (a review, a pick, an approval), end it with exactly these two blockquote boxes, last thing in the message, with nothing after them. Skip them only for a quick question-and-answer reply with no task.

> **What was done**
> One to three short sentences in plain language a non-technical person understands: what actually happened and whether the requested work is finished, partly done, not built yet, blocked or waiting. No file paths, no jargon. Never imply an unverified step is complete.

> **Your next steps**
> 1. Each thing Dan must do, as a command starting with a verb, with the clickable link or location he needs (review page URL, thumbnail page, Google Doc, Drive folder).
> 2. Say plainly whether Dan has reviewed it yet, e.g. "Review the cut (not reviewed yet): <link>".

Rules:
- At most 4 short numbered steps. If Dan has nothing to do, the only step is: `Nothing. This is done.`
- `Your next steps` may only contain what the AI truly cannot do: payment or password entry, Dan's review or approval, irreversible or over-budget actions, or a taste decision with no sensible default. Do everything else yourself first.
- For video work, distinguish rendered, checked, awaiting Dan's review, approved, uploaded and scheduled; mention only relevant stages and claim each only when verified. A rendered preview is not approval or publication. Put the review page link first for an edit, or thumbnail choices first for setup; say whether Dan has reviewed them and exactly what to check or choose. For a few revisions, give timestamps/watch ranges so he need not rewatch everything. If no review link exists, give the available file/location and state what is missing. State any blocker and who must act.
- If a handoff exists, a step says whether to start it now or only after Dan's review, with its starter prompt above the boxes.
- Keep the wrap-up brief, with supporting technical detail above it. Do not use em dashes in the wrap-up.

---

## 5. Always Notify Dan When a Video Is Ready for Review (Dan, 2026-11-29)

- Whenever a video edit, cut, or reviewable round is ready for Dan's review, actively notify him right away: post the review link and wrap-up in chat AND send a macOS desktop notification on his M6 (`python3 .claude/skills/_shared/notify_review.py <JOB> --title "<Title>" --url "<Review URL>"`). `queue.py set <ID> delivered|draft_review` and `editcap.py release <ID> --review` also fire this alert automatically on the M6 (including over SSH from the M2).
- When a chat launches a video edit in the background or remotely on the M2 (for example via `ssh m2 ...`), do not leave it silent after starting: set a recurring check (`schedule`) or background monitor so the chat itself wakes up and notifies Dan as soon as the review page is live.

---

## 6. Benchmark Every Video Against Approved Claude/Codex Masters Before Review (Dan, 2026-11-29)

- **Hard gate before Dan's review (focus especially on colour correction and voice):** never send a video to Dan for review until **colour correction and voice** are double-checked and verified up to Claude and Codex's standards (in addition to framing, cuts, graphics, and B-roll continuity), compared side-by-side by measurement AND by eye at native size against an approved Claude or Codex master from the same shoot/format.
- Always reuse Claude and Codex's proven shoot recipes (for example, on 8/28 pool rolls: Claude's 65-point `ra14/round2/colour/lab.py` LUT with highlight knee, vibrance, S-curve contrast, and skin-only golden hue rotation, plus daylight-matched B-roll, as approved in DS-25 R2 Look A; for voice: `voice_chain.py` fitted EQ first with Dan's October 12 bass lift + smooth mid/treble polish **appended**, never replacing the fitted EQ, verified 12/12 on `audio_gate.py`, as approved in DS-25 R2 Voice A).
- If the comparison shows anything weaker than Claude or Codex would ship, fix and re-render **before** presenting the review page to Dan.

---

## 7. Core Guardrails (Always Active)

- **Plain-English communication:** Dan is a non-technical founder. Explain actions and results simply, in a direct, businesslike tone, and end every task turn with the two wrap-up boxes above.
- **Protect Claude and Codex (`protect-codex-and-other-ais`):** Before any machine-level path, symlink, config, or hook change, verify it does not break Claude Code or Codex. Never turn on Codex fast mode (`service_tier="priority"`) without asking Dan first.
- **Safe git pushes only:** From the main project folder, commit and push ONLY with `scripts/git/safe-push.sh -m "<message>" -- <your files>`. Never run `git pull --rebase`, `git stash`, or `git add -A` here.
- **No secrets or private media in git:** Never commit personal photos, videos, credentials, or private docs to this public repository.
