# Startup slimdown, Stage 2 receipt

December 11, 2026. Option B in the M6 main checkout. Dan starts Stage 3 himself.

## Results

[Stage 1 baseline](STARTUP_SLIMDOWN_STAGE1_RECEIPT_20261211.md) · [All 60 questions](rules/exam/questions.md) · [Before and after for each question](rules/exam/stage2.tsv) · [Gemini prompt for Dan](../Handoffs/startup-slimdown-20261211/gemini-exam-prompt.md)

| Model | Baseline → Stage 2 | Flagged questions | Full / partial / zero after | First input tokens before → after |
|---|---:|---:|---:|---:|
| Claude Opus 5.5 High | 91 → 112/120 | 38 → 54/54 | 52 / 8 / 0 | 93,389 → 35,281 |
| Codex GPT-6.2 Sol High | 83 → 97/120 | 34 → 44/54 | 37 / 23 / 0 | 27,977 → 24,898 |

The initial Stage 2 request fell 62.2% for Opus and 11.0% for Sol. The first Opus transcript reported 2 input, 30,027 cache creation and 5,252 cache read tokens. Sol counted 12,928 cached within its input. These are real first requests including the same ten questions and tool definitions. The accepted first batches after fixes measured 35,328 and 24,892 respectively. The measurements do not include later reads of topic files.

The same six batches of ten ran for each model, in plan mode with Read, Glob and Grep for Opus and read-only for Sol. Each grade came from a fresh, isolated, read-only Sol High session. I checked the grader transcripts for isolation and compared the candidate prompts, key, grading script and runner byte for byte with Stage 1. The grader saw only the questions, scoring criteria and answers. I did no grading.

Both models matched or exceeded their baseline on every question. Claude received full credit on every flagged question. The totals use the latest complete run of each batch. The batches span several revisions. Across 43 graded batches, the initial twelve were followed by 31 retries of failed groups only. No individual scores were substituted. Misses varied, particularly on preconditions and fallback actions. Routing now connects related sections and calls for the whole rule when explaining decisions. In two cases the CLI returned only Claude’s closing boxes. One batch was rerun. The other was graded independently from the complete, unedited assistant messages and later rerun after fixes.

Private batch directories in order, Claude then Sol, separated by a vertical bar

`rerun2 / rerun10 / rerun9 / rerun2 / rerun5 / rerun2 | rerun3 / run / rerun2 / run / run / rerun3`.

## What loads now

| File | Bytes entering Stage 2 | Bytes after |
|---|---:|---:|
| AGENTS.md | 118,295 | 22,952 |
| CLAUDE.md | 7,885 | 7,922 |
| GEMINI.md | 14,051 | 3,977 |
| M6 local memory index | 22,529 | 4,728 |
| M2 local memory index | 16,712 | 5,087 |
| Public memory index | 23,453 | 5,652 |
| M6 global Codex | 14,303 | 10,668 |
| M2 global Codex | 9,108 | 10,668 |

The [core](../AGENTS.md) lists eleven subject guides, their companion files and the rules to check before acting. One dated home per rule. New universal rules belong in the core. Other rules belong in the relevant guide. The opening reminders and headings direct readers to the full wording. Claude retains its two imports. Gemini retains its own instructions and the overflow safeguard. The shared video rulebook is unchanged.

The [ledger](rules/archive/ACCOUNTED.md) reported `200 sections, 120 unique, 51 duplicate, 29 archived, 0 unaccounted sections or fragments`. Stage 1 snapshots and verifier are unchanged. Updated checks cover retained fragments, memory links in the seven hubs and removed index entries cited by slug. RA-44 changed status in `45b56d42`. Its original board row is accounted for by job identifier and that commit. The DS-80 owner consolidated two earlier cover reviews into Round 3 during the exam. The owner then recorded R3-3 approval. Both frozen rows remain archived and point to the shared job ID. I did not edit other owners’ entries.

December 11's limited Antigravity permission takes precedence over the November 29 ban. The handoff still prohibits launching it here. December 6's included-credit rule supersedes older paid video fallback text. The Codex marketing exclusion overrides older assignments. December photo labels, Dan starting handoffs and the eight-choice thumbnail rule take precedence over older wording. All-project protections still apply outside this repo. The M6 extra Gemini plugin retains its cross-project contest rule. The M2 had no matching extra rule. Codex globals preserve the M2 communication preference and private task details. Both Macs have matching Claude, Codex, Codex notes and Gemini globals. No private index, authorization file, key or backup was committed.

## Checks and delivery

A fresh Sol rollout contained the complete core through its final line. Claude Sonnet in plan mode emitted the video hint for a video edit and none for arithmetic. First-request totals were 56,743 and 56,728 respectively. The default list still omitted descriptions for some project skills. A separate session using a temporary 100,000-character allowance showed all descriptions and used 67,357 input tokens. No persistent override was set. Shortening descriptions is Stage 3. See the [Claude hook documentation](https://code.claude.com/docs/en/hooks), [skill documentation](https://code.claude.com/docs/en/skills), [Codex instruction guide](https://developers.openai.com/codex/guides/agents-md/) and [Antigravity rules](https://antigravity.google/docs/rules/).

On M6, 48 current project skills, six agents, their migrated copies and 19 Codex skills had the pointer as the first body line. The planning inventory said 49. The checkout has an external Upwork skill and a local outline skill. Both received pointers locally. The M6 Gemini startup hook injected a 7,028-byte memory message and zero overflow from AGENTS.md. The Gemini prompt matches all 60 original questions.

The prompt hook names matching guides in fewer than 40 words. Reminders go to standard error in the edit, routing, generation, image, Ads, publishing and push tools. Four locally edited queue scripts use their shared modules. The Ads check used no live account changes. The test suite covered rules, board, Blotato, zero-cash video, edit slots, routing and Git. The Ads client passed its syntax check. The first edit-slot self-test sent a spurious RA-09 review notification. I suppressed that test's notification only and verified the test again. There is no new review from this task.

The public memory scan passed. An unrelated sync included the public index and seven hubs in `ccca67ab` before the exam finished. That happened before the requested push gate. I verified the remote files, kept the unrelated work in that commit intact and held my own pushes until the ledger and exam both passed. The Stage 2 rules commit is `8197c179`. A scoped commit kept existing local edits out of the push, including pending work in twenty skill and agent files. All 205 tests passed.

The M2 backup preserved stale duplicate insertions in AGENTS.md and CLAUDE.md before removing just those insertions. Checkout reconciliation preserved M2 work on 14 overlapping files. I verified matching core files and guides, 47 M2 project skills, six agents, their migrated copies and 10 installed Codex skills. The M2 memory hook returned a 7,923-byte message with the shared index and zero core overflow. The four global files matched again by hash after sync.

At the first receipt push the M6 board had 2,066 words against a limit of 1,200 and the Unified TikTok entry has no machine-readable date. My own waiting entry stays local because the push guard refuses the oversized board. Other sessions' entries were left alone. The remote board still has two older DS-80 rows. The ledger checks the M6 board with the owner’s single DS-80 entry. The broader board-hook change is Stage 3.

## Restore or continue

Use Git revert for the Stage 2 commits. For the shared memory commit restore only the eight index and hub files from its parent, preserving subsequent edits and the unrelated new memory. The original [frozen files](rules/archive/2026-12-11/) remain available. Private materials are under `~/.startup-slimdown-20261211/stage2/` on each Mac. The M6 has `orig/` (including `X` for global Codex and `private.json` for private retention checks) and `before/`. The M2 has its own index, hubs, skill backups and checkout delta. Its global backup is `~/.startup-slimdown-backups/globals.pwcyUVR6/before/`. Restore only affected files and preserve newer work.

Dan can paste the Gemini prompt into Antigravity on the M6. No Gemini exam or Stage 3 work was started here. Stage 3 can grade the resulting private `gemini-stage2-answers.md` under `~/.startup-slimdown-20261211/` using the same independent method.

## Concurrent change after the exam

After the two Stage 2 pushes, `6e7e4d70` changed the waiting instruction for edit slots in the guide and the shared video rulebook. That separate change made the frozen A075 comparison fail. I matched the core reminder to the newer “verify the restart, tell Dan, and follow through to chat delivery” instruction. The full older wording remains in the original snapshot. The ledger compares every byte on both sides of the replaced phrase. I did not modify the shared video rulebook.

The table above records the tested Stage 2 commits. After the outside change the core is 22,983 bytes. The ledger now counts 119 unique, 51 duplicate and 30 archived sections, with no unaccounted text. The exam scores above predate the separate restart change. The exam and grading materials are unchanged.
