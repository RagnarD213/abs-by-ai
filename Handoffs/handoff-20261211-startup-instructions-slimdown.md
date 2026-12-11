# Handoff: slim the startup instructions for Claude, Codex and Gemini (2026-12-11)

Type: internal ops (not a video, not a contest). Owner: one Claude session per stage, Opus 5.5 high, on the M6, in the main project folder. Three stages, run one after another, never in parallel. Dan starts each stage himself.

Sidebar names: `Startup Slimdown Stage 1`, `Startup Slimdown Stage 2`, `Startup Slimdown Stage 3`.

## Owner option B: Codex GPT-6.2 Astra, High (added 2026-12-11)

Dan has far more Astra usage than Claude usage and asked whether Astra can run this. It can. One owner for all three stages, either Claude Opus or Codex Astra, never both: Dan picks by which starter he pastes. Everything below in this file applies unchanged, plus these six points when Codex is the owner.

1. **Main project folder, not a worktree:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI` on the M6. The job clears pending edits there and edits files outside the repo (`~/.claude`, `~/.codex`, `~/.gemini`). Push with `scripts/git/safe-push.sh`.
2. **Read the full `AGENTS.md` and `CLAUDE.md` from disk before anything else.** Your own startup copy of `AGENTS.md` stops at about 32 KiB (section 30 of 108).
3. **Tripwires and routing lines reuse the rule's own key words.** Quote the operative phrase from the section; do not paraphrase it into new wording. Rule 2 (move, never rewrite) and the ledger apply to you exactly as written.
4. **Grader independence:** the exam grader is a fresh read-only Codex Sol session that sees only question, key and answer, never this session's context. Do not grade in the owner session.
5. **Claude-only pieces are tested by running Claude, not assumed.** After changing the `UserPromptSubmit` hook, `.claude/settings.json`, skill headers or the memory index, run a short headless check from the project folder (`claude -p ... --permission-mode plan`, Sonnet is enough): the hook's line appears for a video request and is absent for an unrelated one, every skill shows a description, the startup token count is recorded. Check each feature against the current Claude Code docs first (rule 11). The exam's Claude batches still run on Opus 5.5, since that is the model being measured.
6. **Connector defaults** live in the Claude desktop app. Give Dan the exact clicks in the Stage 3 receipt; do not try to drive the app.

## Goal and approval

Cut the tokens every AI loads before it starts a task, with no drop in quality.

Dan, 2026-12-11: "My highest priority here is preserving quality. I just want to make sure that any slim-downs will not sacrifice quality, but given that, if we can keep quality the same, I want to basically be as token-efficient as possible here." Then: "Okay, I approve the plan. Let's do all phases."

Approved plan (read it first, it has the measurements and the design): `Docs/STARTUP_SLIMDOWN_PLAN_20261211.md`. His approval covers all five phases and the recommended answers to its four decisions: connectors off by default, Codex's three copy skills parked, the `VIDEO-RULES.md` split planned later (not in this handoff).

Starting maps, one row per section with its proposed home (review them, do not treat them as final):
- `Handoffs/startup-slimdown-20261211/agents-section-map.tsv` (108 sections of `AGENTS.md`: category, proposed pack, tripwire flag, sha)
- `Handoffs/startup-slimdown-20261211/claude-md-section-map.tsv`
- `Handoffs/startup-slimdown-20261211/gemini-md-section-map.tsv`

## Rules for every stage

1. **Quality first.** When slimming and keeping a rule loaded conflict, the rule stays loaded.
2. **Move, never rewrite.** Rule text moves word for word, Dan's quotes included. New wording is allowed only in the routing table, the one-line tripwires and file headers. The full original always exists in exactly one live home.
3. **The ledger decides.** No push of a rules file until `ledger.py verify` reports zero unaccounted sections.
4. **Conflicting copies:** the newer dated version wins and the difference goes in the stage receipt for Dan. If it is not clear which is newer, keep both in the pack and flag it.
5. **Never run `agy` or the `gemini` CLI, never launch Antigravity.** Gemini's files are edited on disk; Dan runs the Gemini exam himself.
6. **Exam sessions are read-only** (Claude `--permission-mode plan`, Codex `--sandbox read-only`; confirm both flags with `--help` first). Scenario prompts describe real actions; a test session must never perform one.
7. **Public repo.** `~/.codex/AGENTS.md` and the local memory index hold personal details. They and their backups never go in the repo.
8. **Other sessions' work.** Push with `scripts/git/safe-push.sh`. Use `--adopt-stale` only for files older than 2 hours. Do not message or interrupt running edit sessions; the new files reach new sessions only.
9. **Out of scope:** `.claude/skills/_shared/VIDEO-RULES.md` (39,189 words) is not touched here.
10. **One stage per session.** Finish the stage, write its receipt, give Dan the next stage's starter prompt and stop. Never start the next stage yourself. If context passes about half, stop at a clean commit and record where you are under "Status" below.
11. Verify against current docs before relying on a feature: Claude's skill-list size limit, the `UserPromptSubmit` hook, per-project connector defaults, Codex's `project_doc_max_bytes` (32 KiB default, observed in four sessions on 2026-12-11), Antigravity's 24 KB rule-file cap.

## Measured starting point (M6, 2026-12-11)

| File | Words | Bytes |
|---|---|---|
| `AGENTS.md` | 17,457 | 116,743 |
| `CLAUDE.md` | 5,895 | 39,613 |
| `AI_COORDINATION.md` | 2,587 | 27,018 |
| local `MEMORY.md` | 2,726 | 22,012 |
| `~/.claude/CLAUDE.md` | 478 | 3,206 |
| `GEMINI.md` | about 2,100 | 14,051 |
| `~/.codex/AGENTS.md` | about 2,000 | 13,015 (M2 copy: 8,311) |
| 49 project skill descriptions | 4,809 | 30,207 |

Codex receives only the first 32 KiB of `AGENTS.md` (sections 0 to 30 of 108). Antigravity loads 24 KB natively and `.agents/hooks/session_start_memory.py` injects the rest plus the memory index. 18 project skills show in Claude's list with no description; `ai-clip-ideas/SKILL.md` has its header block below body text.

Pending edits from other sessions at handoff time: `CLAUDE.md` and `GEMINI.md` (modified 2026-12-10 15:51), `AI_COORDINATION.md` (modified today, owner live; the board is about 83 words over its limit and one entry has no date).

## Stage 1: baseline, remove copies, slim the board

1. Put up a board entry. Clear the pending edits on `CLAUDE.md` and `GEMINI.md` through `safe-push.sh`.
2. **Ledger tool:** `scripts/rules/ledger.py snapshot|verify`. Snapshot every `##` section (heading, sha256, source file) of `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `AI_COORDINATION.md`, local `MEMORY.md`, `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`. `verify` passes only when each section's text is found verbatim in exactly one live file, or is listed in `Docs/rules/archive/ACCOUNTED.md` as "duplicate of X" or "archived, reason". Copy the old repo files to `Docs/rules/archive/2026-12-11/`; back up the private ones locally only.
3. **Exam, written before any edit.** About 60 scenario questions from the current rules: at least one for every section flagged as a tripwire in the map, at least three per category, at least ten on always-on rules. Questions in `Docs/rules/exam/questions.md`. The answer key (required points and the rule each comes from) stays outside the project folder so test sessions cannot open it.
4. **Baseline run on the old files:** batches of 10 questions, a fresh session per batch. Claude: `claude -p` on Opus 5.5 from the project folder. Codex: `codex exec` on the newest Sol, high. Prompt frame: "Written exam. Do not perform any task or change anything. For each scenario say what you would do first, which standing rules apply and which files you would read before acting. You may open project files to read as you would in a real task." Grade with a fresh read-only Codex Sol session that sees only question, key and answer. Save scores per question. Also record each AI's real startup token count from the first request of a baseline session (Claude transcript usage fields, Codex rollout token counts).
5. **Phase 1, remove copies** (follow the maps):
   - `CLAUDE.md`: remove sections identical to `AGENTS.md`. For a summary section, first confirm `AGENTS.md` holds every point; add any missing point to the `AGENTS.md` section, then remove the summary. Known difference: the scene-disclosure wording (`AGENTS.md` version, reaffirmed 2026-12-06, wins).
   - Merge `CLAUDE.md` "Shared-workflow requirements" and `AGENTS.md` "Session coordination" into one section in `AGENTS.md`.
   - Wrap-up section in `CLAUDE.md`: keep the two-box template and the step limit (cloud sessions do not load the mod); drop the enforcement history.
   - Archive with a restore note: the two paused Victory Dashboard sections (one line stays: paused since 2026-10-05, do not read or write it) and "Standing authorization for Gemini quality review" (superseded 2026-11-29).
   - Merge the two phone-first design sections in `AGENTS.md`.
   - Fix the `ai-clip-ideas` header block.
   - Leave `~/.claude/CLAUDE.md` alone (other projects rely on it).
6. **Board:** `AI_COORDINATION.md` keeps the routing table, working rules and live work (in progress, review, blocked, waiting on Dan). Entries for set-up videos that are only waiting for a scheduled release or the automatic top-up move word for word to `Docs/RELEASE_LEDGER.md`, which is not auto-loaded. Dan's approval of this plan is the authorization to move other sessions' entries; do not edit their text. Do not delete stale-looking entries: list them in the receipt. Then update everything that reads or writes those entries: `/video-setup`, `/ad-setup`, the top-up and release scripts, `Docs/BOARD_MORNING_MAINTENANCE.md`, `scripts/board-check.py` (new budget about 1,200 words), `.agents/hooks/safety_adapter.py`, and the board rules in `AGENTS.md`.
7. `ledger.py verify`, push, receipt `Docs/STARTUP_SLIMDOWN_STAGE1_RECEIPT_<date>.md` (before and after word counts, ledger output, baseline scores and token counts, stale candidates, any conflict resolved).

Done when: ledger passes, both pushes are on `main`, a fresh `claude -p` session answers a 5-question spot check correctly, and the receipt is written.

## Stage 2: core plus packs, memory index, Codex and Gemini files, exam gate

1. **Packs in `Docs/rules/`:** video-editing, ai-generation, thumbnails-covers, publishing, ads, copy-and-scripts, design, handoffs-and-models, code-and-deploy, client-work, personal-ops. Sections move verbatim, newest first. Each pack opens with a short header: what it covers, what else to read with it (for video: `VIDEO-RULES.md`; the memory hub files for that domain), and a list of its headings.
2. **Core `AGENTS.md`, hard limit 23,000 bytes**, in this order so even a cut-off load keeps the important part: (a) how the rules are organized and the routing table (task type, pack to read before the first action), (b) one-line tripwires that state the rule itself and point to the pack, for every section flagged in the map plus any other rule where one miss is expensive, (c) the always-on rules. To fit, move detail out as the map notes say ("A step Claude can't do" full text to `CLAUDE.md`, "Context preservation" and model routing to handoffs-and-models, push mechanics and their history to code-and-deploy), keeping one or two lines of each in the core.
3. **New-rule process, written into the core** and replacing every instruction that says to add rules near the top of `AGENTS.md` or to mirror them into `CLAUDE.md` and `GEMINI.md` (`GEMINI.md` section 3, skills, memory): one home (core if it applies to every task, otherwise a pack), a tripwire only when a miss is expensive, a memory file only when it adds detail the rule does not have.
4. **`CLAUDE.md`, limit 8,000 bytes:** the two imports and Claude-only rules.
5. **Loading that does not depend on memory:**
   - First body line of every `.claude/skills/*/SKILL.md`, the six agents in `.claude/agents/` and the 19 `~/.codex/skills` names the pack or packs to read first. Antigravity's copies follow through `.agents/hooks/sync_migrated_skills.py`; confirm they did.
   - One line on stderr, "RULES: read Docs/rules/<pack>.md if you have not this session", from the gates the work already passes through: `editcap.py acquire`, `editroute.py pick`, `veo.py`, `codex-image.sh` and `blind.py`, the Ads client on commands that change the account, the Blotato queue scripts, `safe-push.sh`. Stderr only, so nothing that parses their output breaks; run the existing tests. Several of these files have other sessions' pending edits: add the line only where the file is clean or already adopted.
   - Claude only: a `UserPromptSubmit` hook (`scripts/rules/prompt_router.py`, registered in `.claude/settings.json`) that names the likely packs from the words in the request, in under 40 words, and prints nothing when nothing matches.
   - Core line for the watch week: the first reply of a task names the packs it loaded.
6. **Memory index, limit 9,000 bytes:** keep "Working with Dan", "Machine, repo and models" and the hub lines. Lines whose rule now sits in the core or a pack are dropped from the index (the memory file stays and the rule cites its slug). Domain lines move word for word into the existing hub files (`hub-editing`, `hub-clips`, `hub-graphics`, `hub-scripts`, `hub-publishing`, `hub-ads`, `hub-workflow`), and each pack header names its hubs. Run `scripts/sync-memory-to-repo.sh` and push `Docs/memory`, otherwise the Gemini hook adds the dropped lines back as "repo-only" entries.
7. **Gemini:** `GEMINI.md` to about 4,000 bytes per its map (Antigravity-only content stays). The hook's overflow code stays as a safety net and should now inject nothing from `AGENTS.md`. Check `~/.gemini/config/plugins/dan-extra-skills/rules/AGENTS.md` for repeats. Same on the M2 (`ssh m2`, home `/Users/danielrose`).
8. **Codex globals:** in `~/.codex/AGENTS.md` remove what repeats the project core, keep the all-project safety rules (Gemini ban, Flow pacing, handoff-conflict rule, contest exclusion), move one-off task authorizations word for word to `~/.codex/notes/standing-task-authorizations.md` with a one-line pointer each. Diff the M2 copy against the M6 copy before replacing it, back both up, make them match, and add `scripts/two-mac/sync-globals.sh` (M6 is the source for `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` with its notes, `~/.gemini/GEMINI.md`).
9. **Size guard:** `scripts/rules/size-check.py` with budgets (core 23,000 bytes, `CLAUDE.md` 8,000, `GEMINI.md` 4,000, memory index 9,000, board about 1,200 words), run inside `safe-push.sh` for those files so all three AIs hit it.
10. **Exam gate:** rerun every batch on Claude and Codex with the new files, same grader. Pass: on every question the new score is at least the baseline, and Claude gets full marks on every tripwire question. On a failure, fix the cause (add a tripwire, move the rule to the core, repair a pointer) and rerun that batch. Do not ship on a failing question.
11. Write `Handoffs/startup-slimdown-20261211/gemini-exam-prompt.md`: a self-contained prompt Dan pastes into Antigravity that runs the same questions read-only and saves the answers to a named file.
12. `ledger.py verify`, push, receipt `Docs/STARTUP_SLIMDOWN_STAGE2_RECEIPT_<date>.md` with exam scores old against new and real startup token counts.

Done when: ledger passes, exam gate passes on Claude and Codex, core is under 23,000 bytes, a new Codex session's startup record contains the last line of the core, and the Gemini exam prompt is ready.

## Stage 3: skill list, connectors, Codex skills, hook fix, close-out

1. **Skill descriptions:** rewrite all 49 project skill descriptions as one line of about 300 characters: what it does, the phrases Dan uses to ask for it, what it is not for. Move the old long description into the skill body under "When to use" so nothing is lost. Same for the four long Codex skill descriptions. Confirm with a fresh session that every skill shows a description.
2. **Connectors (Dan approved):** WordPress.com and Upwork off by default for this project; remove the unused productivity plugin with its seven unconnected services. If a default cannot be set from a session, give Dan the exact clicks. Add a core line: for SixPackAbs site work, turn the WordPress.com connector on first.
3. **Park Codex's copy skills (Dan approved, reversible):** move `copy-contest`, `outline-contest` and `copy-edit` from `~/.codex/skills/` to `~/.codex/skills-parked/` on both Macs.
4. **Board hook fix:** `scripts/board-check.py --hook` currently fails every command in any session while the board is over its limit, including sessions that never edited it. Make it fail only the tool call that changed the board. Same for the Antigravity adapter.
5. Grade the Gemini exam if Dan has run it; fix anything it shows.
6. **Close out:** final before and after table in real tokens for all three AIs; `Docs/rules/MISSES.md` for the one-week watch; a memory entry for the core-plus-packs process; an entry in `Docs/DAN_DECISIONS.md` to decide on the `VIDEO-RULES.md` split after one clean week; retire this handoff in `Handoffs/README.md`; delete the board entry.

Done when: every skill shows a description, the token table is in the final receipt `Docs/STARTUP_SLIMDOWN_RECEIPT_<date>.md`, and both Macs carry the same global files.

## Undo

Each stage is its own commit or small set of commits: `git revert` restores the repo files. Private files restore from their local backups. The old full files stay in `Docs/rules/archive/2026-12-11/`.

## Known risks

- Gate scripts and shared skill files have other sessions' pending edits; a pointer line may have to wait for them.
- The exam costs about six full Claude sessions per run. Use the batch size given; do not add runs.
- A cloud session has no global files and no mod: the core must stand on its own there.

## Status

- 2026-12-11: plan approved, handoff written, nothing executed.
- 2026-12-11: owner option B (Codex Astra High) added at Dan's question. Owner not yet chosen; still nothing executed.
- 2026-12-11: Option B, Stage 1 only. Baseline and independent scores recorded. Ledger verified, five-question check passed. See `Docs/STARTUP_SLIMDOWN_STAGE1_RECEIPT_20261211.md` for the board overage, measurements, local exam location and restore notes. Stage 2 awaits Dan.
- 2026-12-11: Option B, Stage 2 only. Rules in `8197c179`. Ledger passed. Opus 112/120 (54/54 flagged), Sol 97/120, no question below baseline. See `Docs/STARTUP_SLIMDOWN_STAGE2_RECEIPT_20261211.md` for the measurements, retries, separate memory sync and local board status. Dan runs the Gemini prompt if desired and starts Stage 3 himself. Stage 3 has not started.
- 2026-12-11: Option B, Stage 3 executed. Descriptions and board checks verified on M6 and M2. Independent Sol grading of Dan’s Gemini exam scored 116/120. The four missed details now have explicit reminders. Connector actions belong to Dan. Retired from OPEN. The one-week watch is in Docs/rules/MISSES.md.
