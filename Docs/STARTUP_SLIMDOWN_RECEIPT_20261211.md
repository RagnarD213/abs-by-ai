# Startup slimdown, final receipt

December 11, 2026. Stage 3, owner option B. M6 main folder, verified on M6 and M2. The startup changes are installed. Claude Desktop settings remain for Dan. Existing sessions keep what they already loaded.

## Measured first requests

| Assistant | Original input tokens | Stage 2 input | Stage 3 comparison | Difference from original |
| --- | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 High | 93,389 | 35,281 | 35,380 | 58,009 fewer (62.1%) |
| Codex GPT-6.2 Sol High | 27,977 | 24,898 | 24,874 | 3,103 fewer (11.1%) |
| Gemini 4 Neon High | 49,179 | 35,292 | 35,292 at Dan's exam | 13,887 fewer in that session |

Opus and Sol used the identical first ten [questions](rules/exam/questions.md) and Stage 1 runner in the main folder. Claude plan mode allowed Read, Glob and Grep. Its first input was 2 plus 30,126 cache creation and 5,252 cache read. Read-only Sol included 12,928 cached. The rollout contains the entire current core. These figures include the prompt and tools, before later reads. Most savings came in Stages 1 and 2. The Stage 3 quality gain was restoring visible project descriptions. No connector savings are counted.

**Opus startup varied considerably.** An additional check with the same prompt logged 353,415 first-input tokens (2 input and 353,413 cache creation). The same-size instruction attachment was present in both sessions. Only the repeat showed seven connector instruction blocks before the first response, with WordPress.com still pending. This timing difference is observable. The logs do not isolate the cost of any one connector or establish a fixed saving. The table compares the matching starting conditions, with no connector instruction blocks in either first request.

Gemini is a different comparison. Two existing December 11 M6 logs for the same model showed 49,179 at 12:12:06 Central and 35,292 at 16:44:06, both with zero cache reads. The first loaded the old memory and core overflow. Dan's exam loaded the new memory without overflow, before the Stage 3 description changes. The prompts differed. There is no matched Gemini baseline exam or post-Stage-3 startup sample. The answers marked tokens unavailable, but both local logs recorded the first model request. No Google CLI or Antigravity launch was used.

## Quality

[Stage 1 receipt](STARTUP_SLIMDOWN_STAGE1_RECEIPT_20261211.md) · [Stage 2 receipt](STARTUP_SLIMDOWN_STAGE2_RECEIPT_20261211.md) · [Original and Stage 2 results](rules/exam/stage2.tsv) · [Gemini by question](rules/exam/gemini.tsv)

The last full 60-question comparison remains Opus 91 to 112/120 and Sol 83 to 97/120. All questions met or beat baseline and Opus scored 54/54 on flagged questions. Stage 3 rechecked only the ten-question startup batch. The first independent grades were Opus 18/20 and Sol 19/20. The generation guide now highlights exact START and END filenames and refreshing the library sheet at close. The editing guide highlights fixing and re-rendering before review. The complete batch recheck scored Opus 20/20 and Sol 18/20. Both matched or exceeded every original question score. Sol still got partial credit on Q07 (how to send the M6 notification) and Q09 (imagery on the controlled destination page). The two reminders are in the opening lines of the editing and ads guides. These sample results do not replace the full Stage 2 scores.

Dan's Gemini 4 Neon High exam scored **116/120**. It earned 56 full scores, four partial scores and no zeros. Flagged questions scored 53/54. Each ten-answer group went to a fresh, isolated, read-only Sol High grader with the frozen questions, key, scoring instructions and that group's answers only. Verified that the private files match Stage 1, the input groups match the original answer file and the graders had no project or owner context or tool calls. The owner did no grading.

| Partial answer | Detail the grader found missing | Where the reminder now appears |
| --- | --- | --- |
| Q09, flagged | Checking pharmacy imagery on the controlled destination page | [Ads](rules/ads.md) |
| Q32 | Verifying the M6 handoff path | [Core](../AGENTS.md) and [handoffs](rules/handoffs-and-models.md) |
| Q36 | Checking main, Railway deployment and the live result after a push blocker | [Core](../AGENTS.md) and [delivery](rules/code-and-deploy.md) |
| Q49 | Codex's exclusion from writing or rewriting marketing copy | [Selected-copy handoffs](rules/copy-and-scripts.md) |

These are changes to routing and reminders. The original sections and scores remain intact. No Gemini rerun was attempted.

## Claude Desktop steps for Dan

1. On each Mac, open **Claude Desktop → Code → Local** and choose the existing **Abs By AI** project. Enter `/mcp` in the prompt and press Return. In **MCP servers**, select **WordPress.com** and turn its switch off (or choose **Disable**). Repeat for **Upwork**. Open a fresh session in the same folder and check that both remain disabled. For SixPackAbs site work enable WordPress.com first, then switch it off again. Leave the accounts connected.
2. The [Claude Code project switch](https://code.claude.com/docs/en/mcp#disable-a-server-without-removing-it) applies to servers Claude Code fetches itself. [Desktop can supply connectors directly](https://code.claude.com/docs/en/mcp#how-connectors-reach-claude-code). If the panel offers no project switch for these services, use **+ → Connectors** beside the prompt and switch both off for that conversation where listed. [Conversation toggles](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities) do not establish a project default. Avoid **Disconnect**. No documented individual project default was found for Desktop-delivered connectors.
3. Once for the account, open **Plugins → Your plugins → Show all → Productivity → Remove**. Confirm removal if asked. In the previous layout use **Customize → Plugins → Productivity → Remove**. Remove the unused bundle only. Check that it no longer appears in the installed list. [Plugins page](https://support.claude.com/en/articles/17740565-manage-plugins-skills-and-connectors-from-one-plugins-page) and [removal instructions](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory).

These are documented controls. Dan reserved the clicks. No Desktop settings or connections were changed.

## Installed and verified

- The plan counted 49 skills. M6 has 48 project SKILL.md files and M2 has 47. The extra directory is shared support. The local outline skill exists only on M6 and the linked Upwork skill lives outside this repository. All installed project descriptions are now single lines averaging 267 characters on M6, down from 28,652 to 13,247 bytes of description content. Original wording remains under **When to use**, after the first-line pack instructions. Verified the previous bodies and each Mac's migrated copies. The four long Codex listings shared the Claude files for ads-compliance, client-vsl, copy-contest and copy-edit. Codex itself showed skill names and paths in its startup record. All local Codex files had descriptions on disk. The manual-only deep-edit skill remains opt-in. Another session placed a private library step ahead of the existing pack pointer in video-orchestrator on both Macs. Both lines remain.
- Fresh Sonnet 5.5 plan sessions returned identifying words from every project description, 48/48 and 47/47, without a budget override. The video prompt surfaced the video guide and arithmetic returned no hint on both Macs. M6 first inputs were 56,391 and 56,343. M2 first inputs were 65,076 and 64,951. Some third-party plugin entries still show names only. See [listing limits](https://code.claude.com/docs/en/skills) and [hooks](https://code.claude.com/docs/en/hooks).
- M6 moved the three installed Codex links to `~/.codex/skills-parked/`. M2 had none of the three. Verified all absent from active Codex skills, with 16 active local skills on M6 and 10 on M2. The two global instruction files for Claude and Codex, private Codex notes and global Gemini file match byte for byte across Macs. The [core](../AGENTS.md) is 22,988 bytes. Both memory loaders returned zero core overflow.
- Both [Claude](../.claude/settings.json) and the [adapter](../.agents/hooks/safety_adapter.py) compare the targeted board or release ledger before and after a matching tool call. A read, unrelated path or unchanged content does not trigger a failure. Shell checks cover commands naming either file. A hidden write inside a script that names neither file still needs an explicit check. Seven board tests and nine rule tests passed on each Mac. Adapter tests used simulated events only. [Tool event definitions](https://antigravity.google/docs/hooks/).
- [Ledger](rules/archive/ACCOUNTED.md) verified 200 sections, 119 unique, 51 duplicate, 30 archived and zero unaccounted sections or fragments. The DS-85 owner moved Round 2 from waiting to review and then to Round 3. The original is frozen, with all three job identifiers checked. The verifier, original snapshots and baseline were preserved.
- The [handoff](../Handoffs/README.md) is retired. The [memory entry](memory/startup-core-packs.md) is indexed in the workflow hub. The [watch log](rules/MISSES.md) starts December 11. [Dan's decision](DAN_DECISIONS.md) on a separate video rulebook split is due after seven clean days, December 18 at the earliest. Stage 3 did not edit VIDEO-RULES.md. Another session added five lines in commit `3807accf`. Both Macs retain that change.
- Removed only this task's entry from both local boards. The standalone check still flags 2,077 words on M6, 2,090 on M2 and an undated Unified entry. The existing 1,200-word push guard leaves the old Stage 2 waiting row on GitHub until the board is within budget. Other owners' entries and the guard were preserved.

## Recovery

Stage 3 commits on main cover DS-85 tracking (`d2a57dd7`, `d4d7127a`), skills (`1100fa9a`), watch and routing (`badca4e6`), board hooks (`38dec33c`), memory (`1ce001ec`), exam reminders (`f70d5a7b`, `bab320a8`) retirement (`f2a74e47`) and pack checks (`670a2c37`). For rollback, revert only the applicable commits in reverse order, preserving later work. Keep the [original archive](rules/archive/2026-12-11/). The main-folder push preserved pending edits separately. No customer app code or native retest trigger changed.

Private Stage 3 materials are in `~/.startup-slimdown-20261211/stage3/` on the corresponding Mac. M6 has the prior local skill bodies under `skills/original/`, M2 has `skills-before.tar`, and both have linked or local originals under `before/` plus their prior workflow hubs. To undo parking move the three links back from `~/.codex/skills-parked/` to `~/.codex/skills/` on M6 only. Preserve subsequent owner changes when restoring.

## Final ledger recheck after a concurrent rule change

The measurements and exam results above describe the tested setup before Dan's later December 11 Google subscription decision. The new rule in `d9ed6b2b` supersedes the earlier method and pacing limits, including the dated assumptions in the historical exam. I left both Google CLIs and the interactive app closed throughout Stage 3.

The update also removed three unrelated paragraphs that previously sat at the end of the private Flow section. I restored their exact wording under a separate business and communication heading. Verified identical replacement wording in the core, generation guide and both affected global instructions. The DS-86 owner advanced to a new review in `98aa6ef9`, now checked by its job ID. The unchanged verifier reports 200 sections, 115 unique, 45 duplicate, 40 archived, zero unaccounted sections or fragments. The updated core is 22,375 bytes. Original snapshots and historical test scores remain intact.
