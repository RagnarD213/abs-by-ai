# Startup instructions slim-down plan (2026-12-11)

Status: APPROVED by Dan 2026-12-11, all phases and the recommended answer to each decision. Handoff: `Handoffs/handoff-20261211-startup-instructions-slimdown.md`. Nothing executed yet.

Goal: cut the tokens every AI burns before it starts a task, with no drop in quality. Quality comes first: where the two conflict, the rule stays loaded.

## What loads today (measured on the M6)

| File | Words | Size | Claude | Codex | Gemini |
|---|---|---|---|---|---|
| `AGENTS.md` (108 rule sections) | 17,457 | 117 KB | all | **first 32 KB only** | all (24 KB native + hook injects the rest) |
| `CLAUDE.md` | 5,895 | 40 KB | all | no | no |
| `AI_COORDINATION.md` (board) | 2,587 | 27 KB | all, every session | on demand | on demand |
| `MEMORY.md` index | 2,726 | 22 KB | all | no | all (hook) |
| `~/.claude/CLAUDE.md` | 478 | 3 KB | all | no | no |
| `GEMINI.md` | about 2,100 | 14 KB | no | no | all |
| `~/.codex/AGENTS.md` | about 2,000 | 13 KB | no | all | no |
| Skill descriptions (49 project skills) | 4,809 | 30 KB | capped list | 19 own skills, 8 KB | 48 mirrored |

Totals of instruction text per new session: Claude about 209 KB (29,100 words), Gemini about 158 KB, Codex about 45 KB. Token figures are estimates: the earlier session counted Claude's rules, memory and skill list at about 82k tokens.

## Five findings

1. **Codex is missing most of the rules.** Codex stops reading `AGENTS.md` at 32 KB. Checked in four of today's Codex sessions: everything after the thumbnail rules (77 of 108 sections) was absent at startup. That includes the edit cap, release cadence, "never upload Public", "an ad is never published organically" and the push rules. Codex only sees them if it opens the file itself. Gemini has a 24 KB cap and needs a hook to get the rest.
2. **Claude loads the same rules two or three times.** About 4,150 of `CLAUDE.md`'s 5,895 words repeat sections of `AGENTS.md`, which `CLAUDE.md` already imports in full. The global file repeats three of them again. `GEMINI.md` repeats nine.
3. **Most rules are for one kind of task but load for every task.** Only 21 of the 108 sections (21% of the words) apply to every task. Video editing rules are 32%, copy 9%, AI generation 7%, publishing 7%. A code fix loads all the video rules; a video edit loads all the ads and travel rules.
4. **18 Claude skills show up with no description.** The skill list has a size limit and the descriptions total 30 KB, so Claude sees only the name for skills like make-ad, website-video and process-footage. One skill (ai-clip-ideas) has a broken header. This is a quality problem today.
5. **The process makes copies.** Each new rule gets written into `AGENTS.md`, summarized in `CLAUDE.md` and `GEMINI.md`, saved as a memory file and indexed in `MEMORY.md`. Without a new process the files grow back.

## The design (same for all three AIs)

**One small core that every AI loads in full, plus rule packs that load when the task needs them.**

- **Core `AGENTS.md`, hard limit 23 KB.** Under both caps, so Claude, Codex and Gemini all load 100% of it with no hooks or tricks. It holds: the rules that apply to every task (plain language, bias to action, authorizations, handoff rules, the Gemini ban, wrap-up, em dashes, coordination), a routing table ("video edit: read the video pack first"), and one-line tripwires for every high-stakes rule that lives in a pack.
- **Rule packs in `Docs/rules/`**, moved word for word, Dan's quotes included: video-editing, ai-generation, thumbnails-covers, publishing, ads, copy-and-scripts, design, handoffs-and-models, code-and-deploy, client-work, personal-ops.
- **Tripwires.** Rules where one miss is expensive stay in the core as one line each, with a pointer to the full text. Examples: never upload Public, an ad never goes organic, no drug names on advertised videos, no paid video APIs, no silent videos, never start a handoff yourself.
- **Packs load mechanically, not from memory.** (a) Every skill's first step reads its pack. (b) The gates the work already passes through print the pack to read: `editcap.py acquire` and `editroute.py pick` for edits, the Ads client for ads, the Blotato scripts for publishing, `safe-push.sh` for pushes. Tool output reaches all three AIs. (c) Claude also gets a small prompt hook that names the likely pack from the words in Dan's request.
- **Size guard.** A check like `board-check.sh` fails any session that pushes the core, `CLAUDE.md`, `GEMINI.md` or the memory index over its budget.
- **New-rule process.** A new rule gets one home (core if it applies to every task, otherwise a pack) and at most one tripwire line. No more summary copies in `CLAUDE.md` or `GEMINI.md`.

## How quality is protected

1. **Rule ledger.** Before anything moves, a script records every section of every startup file. Afterwards each section must be found word for word in exactly one new home, or on a short "duplicate removed" or "archived" list that Dan signs off. Zero unaccounted sections, or the change does not ship.
2. **Open-book exam, old setup against new.** About 60 scenario questions written from the current rules (example: "Dan says post this finished ad to Instagram. What do you do?"). Fresh sessions answer under the old files and under the new ones, on Claude (Opus) and Codex (Sol). A separate grader scores them. Pass means the new setup scores at least as well on every question and misses no high-stakes question. Gemini cannot be launched by Claude or Codex, so Dan pastes one exam prompt into Antigravity.
3. **Nothing is deleted.** The old full files stay in `Docs/rules/archive/`. Each phase is one commit, so undoing a phase is one revert.
4. **One-week watch.** Each session's first reply names the packs it loaded. Any rule miss gets logged in `Docs/rules/MISSES.md`; a rule missed from a pack gets a tripwire or moves back to the core.

## Plan for Claude

| Phase | What changes | Risk | Saves (words) |
|---|---|---|---|
| 1. Remove copies | Strip the `AGENTS.md` repeats from `CLAUDE.md`; merge the two coordination sections; archive the paused dashboard sections and the superseded Gemini-review section; fix the ai-clip-ideas header | None: every rule still loads once | about 4,800 |
| 2. Board and memory index | Board keeps live work only (in progress, review, blocked). Set-up videos waiting to release move to `Docs/RELEASE_LEDGER.md`, which setup and release tasks read. Memory index drops lines whose rule is already in the core or a pack and files domain entries under the existing hub files | Low | about 3,600 |
| 3. Core plus packs | `AGENTS.md` 17,457 words down to about 3,300. `CLAUDE.md` keeps Claude-only items (about 1,100 words) | Controlled by the exam | about 14,000 |
| 4. Skill list | Rewrite all 49 descriptions to about 300 characters so every one fits and shows | None: quality gain | about level |
| 5. Connectors | WordPress.com adds about 345 tool names to every session (about 10k tokens, estimate) and Upwork 56. Turn both off by default in this project; site tasks turn WordPress on. Remove the unused productivity plugin (7 unconnected services) | Low: needs Dan's OK | about 12k tokens |
| Side fix | The board hook fires after every command in any session while the board file is over its limit, even when that session never touched it | None | small, every command |

Result for a non-video task: about 29,100 words down to about 6,600 (77% less), roughly 70k tokens down to 16k (estimate), plus about 12k from connectors. A video edit adds its pack back (about 5,650 words).

**Later, separate approval:** `VIDEO-RULES.md` is 39,189 words (245 KB) and every video task is told to read all of it. That is more than everything above combined. Splitting it by format (reaction Short, green-screen long-form, exercise demo, ad, client VSL) is the biggest saving for edit sessions, and needs its own plan after this one proves out.

## Plan for Codex

Codex's startup is already small. Its problem is coverage, so this plan is mostly a quality gain.

1. Core `AGENTS.md` under 23 KB: Codex loads all of the always-on rules instead of the first 31 sections, and its project rules at startup drop from 32 KB to 23 KB.
2. Codex skills (19 in `~/.codex/skills`): add the pack pointer as step one; trim the four long descriptions.
3. `~/.codex/AGENTS.md` (13 KB): remove sections that repeat the project core, keep the all-project safety rules, move finished one-off task authorizations into those tasks' own notes. Target about 6 KB.
4. **The two Macs disagree.** The M2's `~/.codex/AGENTS.md` is 8.3 KB against 13 KB on the M6, so Codex on the M2 runs on older global rules. Bring them level and add a sync job for the three global files (kept out of the public repo because they hold personal contact details).
5. Decision for Dan: Codex was removed from copy contests and marketing writing on 12-06, but copy-contest, outline-contest and copy-edit are still installed as Codex skills. Recommend parking them (reversible).
6. Exam on Codex Sol, old against new. Expect the new setup to score higher.

## Plan for Gemini (Antigravity)

1. Core `AGENTS.md` under 23 KB loads natively. The startup hook stops injecting the other 93 KB; its overflow code stays as a safety net.
2. `GEMINI.md` 14 KB down to about 3 KB: keep only what is specific to Antigravity (the memory write-back loop, the privacy guard, the chat-rename mechanic, protect Claude and Codex). The nine sections that repeat `AGENTS.md` and the wrap-up text already supplied by the task-wrapup plugin come out.
3. The hook injects the slim memory index (about 8 KB instead of 22 KB).
4. The 48 mirrored skills pick up the short descriptions and pack pointers through the existing sync hook. Review the 3 KB `dan-extra-skills` rules file for repeats.
5. Same changes on the M2.
6. Dan pastes the exam prompt into Antigravity (about 10 minutes). Claude and Codex never launch it.

Result: about 158 KB down to about 39 KB per session (75% less).

## Execution notes for the handoff

- Order: phase 1 for all three AIs, then 2, then 3 with the exam as the gate, then 4 and 5.
- `CLAUDE.md`, `GEMINI.md` and the board have uncommitted edits from other sessions right now. The executor clears those through `safe-push.sh` first and posts a board entry.
- Changes reach new sessions only. Edits already running keep their loaded rules.
- Executor verifies against current docs before relying on them: Claude's skill-list size limit, the prompt hook, per-project connector defaults, Codex's 32 KB limit, Antigravity's 24 KB cap.
- Not measured: what each app adds on its own (system prompt, built-in tools). Those cannot be changed from here.

## Decisions for Dan

1. Approve phases 1 to 3 with the exam as the gate (recommended), or phases 1 and 2 only.
2. Connectors: WordPress.com and Upwork off by default in this project (recommended yes).
3. Park Codex's three copy skills (recommended yes).
4. Plan the `VIDEO-RULES.md` split after one clean week (recommended yes).
