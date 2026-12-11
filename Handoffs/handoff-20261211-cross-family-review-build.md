# Build the cross-family video review (Opus, Fable, Astra, Neon)

Written 2026-12-11 by Claude (Opus 5.5). **Owner: Codex GPT-6.2 Sol, High effort, M6, main project folder.** Dan starts it. Then the test runs: `Handoffs/handoff-20261211-cross-family-review-test.md`.

## Goal

Build one command that sends a delivered video to the right independent reviewers, gets one comparable report from each, and merges them into one findings list for the editor. Dan approved the rule on 2026-12-11. It is written as "Video reviews: cross-family reviewers" at the top of `AGENTS.md`. Read that rule first.

| Editor | Routine video | Critical video |
|---|---|---|
| Opus | Astra + Neon | Fable + Astra + Neon |
| Neon | Opus + Astra | Fable + Opus + Astra |
| Astra or Sol | Opus + Neon | Fable + Opus + Neon |

The model families are Claude (Opus, Fable), GPT (Sol, Astra) and Gemini (Neon). A video counts as **critical** if it is client/SRM work, a VSL, an upsell, a website video (`WV-`), a paid ad (`RA-`, `AD`), or anything Dan flags. Everything else is **routine**.

## Decisions already made (do not reopen)

- **Dan lifted the November 29 agy ban on 2026-12-11.** Under Google's December 1 Antigravity terms, Claude, Codex and scripts may run the **official, unmodified `agy -p`** on Dan's main account. Each call does one complete task.
- **Still banned:**
  - the `gemini` CLI and the retired `gemini.sh`
  - reusing OAuth tokens
  - proxies, wrappers, or using agy as a raw model endpoint
  - loops of many tiny calls
  - any second Google account
  - the paid Gemini API or Vertex
- **One agy job at a time per Mac.** Use a lock.
- **If Antigravity shows any warning or suspension notice,** stop all agy calls and tell Dan.
- **All runs use subscriptions only:**
  - Astra: Codex on the ChatGPT subscription
  - Neon: agy on Dan's Google subscription
  - Opus and Fable: Claude Max
- No metered API. Never use Codex's fast or priority tier.
- **The editor's own gates and self bake-off stay as they are.** The new reviewers replace only the independent review step. This build also replaces the old three-review Fable trial.

## Steps

### 1. Prove each reviewer can actually watch and hear a video. Do this first.

Write the method that works into the runner and into `RESULTS`. If a reviewer cannot get real video plus audio through a subscription, stop and report to Dan. Do not fall back silently.

**Astra (`gpt-6.3-astra`, High):**
- `codex exec` only lists `-i/--image`. Find out whether Astra in Codex can take a local MP4 with sound, either as direct input or through a tool inside the session.
- Probe it on a short clip with a known spoken word and a known on-screen event at a known time. Ask Astra for both, with timestamps.
- Only real video plus audio counts as a pass. Frames plus a transcript does not count.

**Neon (`agy -p`):**
- Find the Neon model name with `agy agent` / `--model`.
- Run with `--output-format json`, `--print-timeout`, and `--add-dir <job folder>`.
- Use the same probe as Astra.
- Do not use `--dangerously-skip-permissions` unless the prompt is read-only and the directory is limited to the job folder.

**Opus and Fable:**
- Use the existing `ra-reviewer` agent through `claude -p --model claude-opus-5-5` (Fable: `claude-fable-5-2`), at high effort.
- These two judge from still frames plus offline audio measurements. That is expected.

### 2. Write one shared reviewer brief and one output schema.

- Every reviewer gets the same inputs:
  - the round plan or brief Dan approved
  - the standing video rules (`.claude/skills/_shared/VIDEO-RULES.md`, plus the relevant skill's checks)
  - the delivered file, with its hash checked
- Never send the editor's notes or another reviewer's report.
- Every reviewer returns JSON. Each finding has:
  - `timestamp` (start and end)
  - `category` (picture, colour, audio, captions, graphics, B-roll, pacing, rules, other)
  - `severity` (blocker, should-fix, nit)
  - `finding`
  - `suggested_fix`
  - `confidence`
- The report ends with a SHIP / DOES NOT SHIP verdict.
- Record each reviewer's wall time and whatever usage figure is available.

### 3. Build the router

Suggested path: `.claude/skills/_shared/xreview/xreview.py`.

The command:
```
xreview.py run <JOB> --round N --video <path> --editor opus|fable|neon|astra|sol [--tier routine|critical] [--only opus,astra,...]
```

- **Tier:** default the tier from the job prefix and kind. `--tier` overrides it.
- **Order:** run reviewers in parallel where allowed, but no more than one agy job at a time per Mac.
- **Output:** write each report to `<job>/round<N>/xreview/<model>.json`, plus `merged.json` and `merged.md`.
  - The merge removes duplicate findings that cover the same moment and issue.
  - It keeps which reviewers caught each finding.
- **`--only`:** lets the test force all four reviewers on one video.
- **Claude usage short:** support `--skip-opus-if-short`, which drops the routine Opus review first. It must never drop the only reviewer that watches and listens.
- **Failures:** if a reviewer fails, the merge says so plainly. It never reports a pass for a review that did not run.
- **Tests:** add tests for the routing table, the tier rules, the agy lock and the merge.

### 4. Wire it into the pipeline

- Replace the independent-review step wherever the `ra-reviewer` review is called. Find every call site with grep, including:
  - `.claude/agents/ra-reviewer.md`
  - `VIDEO-RULES.md`
  - `_shared/deliver/`
  - `.claude/skills/client-vsl/tools/delivery_gate.py`, where `CODEX_MODEL` is still `gpt-6.2-sol`
  - the review-round controller
- The editor must fix or answer every merged finding before Dan sees the cut.
- Keep reviewers blind, as the `ra-reviewer` rule requires.

### 5. Sweep the old ban out of other files

Grep for:
- `agy`
- `gemini.sh`
- `Neon packet`
- `never call`
- `no-google-subscription`

Check skills, `VIDEO-RULES.md`, `Docs/memory/`, `~/.gemini/GEMINI.md` and the Antigravity plugin copies. Update anything that says Claude or Codex may not run `agy`, or that Dan must paste a Neon packet. Change it to the new rule: the official `agy -p` is allowed, and everything else listed above stays banned.

Leave history files alone: dated receipts and executed handoffs.

`AGENTS.md`, both `CLAUDE.md` files, `~/.codex/AGENTS.md` and the memory entry are already updated. Do not rewrite them.

### 6. Smoke test, push and report

- Run `xreview.py` once, all four reviewers, on a short throwaway clip. Do not use DS-51 or RO-40; those are for the test.
- Push every shared file with `scripts/git/safe-push.sh`.
- Report in chat:
  - how Astra and Neon receive video
  - the time each reviewer took on the smoke test
  - anything blocked

## Done means

- `xreview.py` routes correctly, its tests pass, and the smoke test produced four comparable reports and a merged list.
- The pipeline calls it for the independent review.
- The old ban text is swept out.
- Everything is pushed.
- The test handoff can run with no further building.
- Remove this handoff from `Handoffs/README.md` OPEN once it is done.
