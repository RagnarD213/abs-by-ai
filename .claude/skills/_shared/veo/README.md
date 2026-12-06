# AI video generation order: free Google API credits first, then Flow browser (Dan, 2026-12-06)

Standing order across Antigravity, Claude, and Codex (updating the 2026-11-08 subscription-first rule after verifying `gemini-omni-1.2-flash` START+END frame generation via Google's official `/v1beta/interactions` API on Dan's included Google Developer Program monthly credits):

1. **Free monthly Google API developer credits first (`veo.py google-api`):** Default for all eligible clips (including approved START + END frame pairs, 3-10 s, 9:16 or 16:9, `gemini-omni-1.2-flash`). Fast (~20-35 s/clip), parallel, zero Chrome automation, zero "unusual activity" errors, zero account-ban risk.
   - **HARD ZERO-CASH GUARDRAIL:** `veo.py` enforces a locked local monthly free-credit cap (`~/.absbyai-google-api-budget.json`, default **$35.00/mo** with a **+15% safety cushion** per call, adjustable via `veo.py google-budget --set <N>` once Dan confirms whether his Ultra tier is $40/mo or $100/mo; always leave at least a $5-$10 buffer below the real grant). When remaining free credits drop below the clip's conservative estimate, `veo.py google-api` hard-refuses (`FREE_CREDITS_EXHAUSTED`) and `veo.py route` automatically falls back to `flow`. **Never buy API credits or spill onto a credit card.**
   - **Exception (`--veo-only`):** Shirtless/swimwear AI Dan shots that Omni refuses still route straight to Flow (`veo.py route --veo-only`).
2. **Google Flow in Chrome second (`flow` + `FLOW-RUNBOOK.md`):** Once the monthly free Google API credits hit the local safety cap (or for `--veo-only` shots), fall back to Dan's Google AI Ultra subscription in Flow under the 2026-11-29 pacing rules (one tab at a time, 8-20 s varied pauses, 5-10 per run, stop on CAPTCHA).
3. **Paid API fallback third (`veo.py api` on Replicate):** Only after BOTH free paths fail, are unavailable, or fail quality gates, and within Dan's explicit spending authorization/cap. Save attempt evidence first.

## The routine inside an editing task

1. Frames approved and gated as always (`_shared/framecheck/README.md`). Nothing here relaxes frame approval.
2. Check route: `veo.py route [--seconds 8] [--resolution 720p] [--veo-only]`.
   - Returns `google-api` while free monthly developer credits remain below the hard cap; returns `flow` automatically once exhausted (or with `--veo-only`).
   - Check remaining headroom anytime with `veo.py google-budget`.
3. Queue each clip: `veo.py add JOBDIR A1 --start A1-start.png --end A1-end.png --prompt-file A1.txt [--aspect 9:16]`.
   It refuses frames that have not passed the frame gate and reviewer, and stages small JPEG copies.
4. **Run the routed free backend:**
   - **`google-api` (default while free credits remain):** `python3 .claude/skills/_shared/veo/veo.py google-api JOBDIR A1 [--seconds 8] [--resolution 720p]`. Saves `JOBDIR/veo/A1-gapi-tN.mp4`, runs `probe()` + `framecheck()` (opens-on-START), and logs exact token cost + remaining free monthly credits to `~/.absbyai-veo-ledger.jsonl`.
   - **`flow` (after free API credits exhaust or `--veo-only`, one runner at a time, paced):** **Claude:** spawn `flow-veo` (`.claude/agents/flow-veo.md`, Sonnet 5 medium) with `run_in_background: true`. **Codex:** follow `FLOW-RUNBOOK.md` in your own Chrome session.
5. Run `veo.py status JOBDIR`, then the motion gate (`_shared/framecheck/clipcheck.py`) and independent `frame-reviewer` on every take. Only gated takes go on a review page.
6. **Paid fallback (`veo.py api`):** Only if both free paths fail or are exhausted/blocked and within an existing spending authorization: `veo.py api JOBDIR A1 --paid-ok "Dan 2026-11-08 subscription-first fallback; evidence: <path/reason>; budget: <authorization>"`. Ask only if a new authorization or higher cap is needed.

## Mandatory library filing (Dan, 2026-11-16)

Every produced take, including failed-quality and unused alternatives, must be collected and preserved in `07 AI Generation Source Archive` with its source-register entry and verified Drive copy. The parent registers cleared clean keepers in the usable catalog, refreshes the sheet and records IDs in the job docs. Reconcile all job outputs before reporting completion; a review pause still requires archiving the generated sources first. This applies to Flow and API outputs equally. Canonical workflow: `../cliplib/README.md`, "Every generated AI clip is filed".

## Which model and how many takes (Dan, 2026-10-21)

Credits are not the limit on Ultra (about 1,000 Veo Fast clips a month), so when in doubt, generate more, not less. Dan:
*"If you're in doubt as to which one is better, I prefer you generate with both, given that we have the subscription now
and there aren't per-clip generation costs."*

- **Veo 3.1 Quality only when Dan asks for it by name (Dan, 2026-10-25).** Never "just in case", never as a twin of a
  Fast take, never in a bake-off he did not request. Why: 48 Quality clips (100 credits each on Pro rates, 10x Fast)
  used two-thirds of the logged credits when the 10,000 Ultra allowance ran dry in three days (10-20 to 10-23), and Fast
  won or tied every blind test. Dan: *"Okay, let's make that the standing rule."* `veo.py add --model quality` refuses
  without `--dan-asked "<his words>"`.
- **Default:** Veo 3.1 Fast (`--model fast`), one take. Won or tied every pair of the 2026-10-21 blind bake-off.
- **Important clips** (a hook, an ad opener, the first few seconds of any video): **two Veo takes** (`--takes 2`); show
  Dan the better one, or both if they are close.
- **Generate with BOTH Veo and Omni** (queue the Omni twin as `<ID>o`, e.g. `A3` fast + `A3o` omni, same frames and
  prompt) when the clip needs any of:
  1. one continuous shot longer than the currently available Fast duration; check the live Omni duration menu too (the old fixed-eight-second Fast note is obsolete);
  2. a short 4 or 6 s clip where the action must fill the length;
  3. a fix to one detail of an existing clip Dan otherwise likes (Omni can edit a clip from an instruction; still
     generate a fresh Veo take of the same shot alongside it);
  4. a shot built from several reference images (a specific product plus a specific setting).
- **In doubt whether a clip falls in one of these, or which model suits it: generate both.**
- **Exception:** any shot showing Dan's body shirtless or in swimwear is Veo only. Omni refused one twice
  ("reputational risk"); do not spend a run on it.
- Every take of either model goes through the same motion gate and reviewer before Dan sees it. On the review page,
  label which model made each take only after Dan picks, unless he asks.
- **Log every pick (Dan, 2026-10-21).** Whenever Dan chooses between takes of the SAME shot made by different models,
  record it right after his answer: `veo.py pick --video "<title (code)>" --shot "<id short name>"
  --compared veo-3.1-fast,omni-1.1-flash --winner <model|same> --words "<his reason>"`. Two takes of one model are not
  logged. `veo.py picks` prints the running scorecard; the monthly model watch reads it.
- **New models from any company** are tracked by the monthly watch: `Docs/VIDEO_MODEL_WATCH.md` (baseline, test rules,
  standard frame pairs, `bakeoff.py` blind-page builder, verdicts).

**Current UI observation, November 17, 2026:** Fast Frames with both approved START/END offered 4, 6 and 8 seconds; tested Fast 4-second exports contained 94 frames at 24 fps, and Fast displayed 10 credits at 4 and 8 seconds. Omni 1.2 Flash displayed 12 credits at 4 seconds and 24 credits at 8 seconds, and exported 96/192 frames at 24 fps. Record the actual model version and frame count, never pad to the requested label, and re-read current options/prices. The historical tables below are not current availability guarantees. See `FLOW-RUNBOOK.md`.

## Subscription upgraded (Dan, 2026-10-20)

Dan: *"We've upgraded our Google Video Generation subscription. Try it again, and do it on subscription."* The Flow balance read
9,830 credits right after the upgrade (it had been 10 that afternoon, when four editing sessions drained the Pro allowance). At
20 credits a Fast clip that is about 490 clips, so plan retakes on the subscription; the November 8 subscription-first failure rule now controls API fallback. The
Pro figures in the table below are history; read the live balance (`veo.py credits`) before a big batch.

## What the subscription gives (measured 2026-10-17 on Pro, the 5-clip test)

**Ultra since 2026-10-20:** 10,000 credits a month + 50 a day. Live Flow rates on Ultra (read 2026-10-20): **Veo 3.1 Fast 10, Lite 5, Omni 1.1 Flash 12** per 8 s clip, so about 1,000 Fast clips a month. Omni bake-off (`/Volumes/Extreme/_edit_work/omni-bakeoff-20261020/`, blind page on :9071, key in `blind-key.json`): Omni refused the Top 5 Zepbound Tips shirtless 9:16 pair twice ("reputational risk"), Veo made it. **Result (Dan, 2026-10-21, blind):** 2 ties, Veo preferred on the other 3, Omni preferred on none ("very close for all of them"). Decision: **Veo 3.1 Fast stays the default**; Omni only alongside Veo in the cases under "Which model and how many takes".

| | Flow on Google AI Pro | Replicate API (paid) |
|---|---|---|
| Cost | $0 extra; 20 credits a clip (Veo 3.1 Fast); 1,000 credits a month + 50 a day | $0.10/s, $0.80 for 8 s |
| Allowance | about 50 Fast clips a month, plus 2 or 3 a day from the daily 50 | no cap |
| Length | 8 s only in frames mode (trim in the edit) | 4, 6 or 8 s |
| Resolution | 720p generated, 1080p upscaled download (1920x1080, 24 fps) | 1080p |
| Watermark | none visible with "Visible watermarking" off (avatar menu); SynthID always | none visible |
| Speed | 5 clips in about 10 min wall (all submitted in 2 min; about 70 s to generate each; the one-at-a-time 1080p download is the bottleneck) | about 80 to 130 s a take, run in parallel |
| Negative prompt | not supported (prompt must say what must not happen) | supported |

Other models in Flow, if a job asks: Veo 3.1 Lite 10 credits, Veo 3.1 Quality 100, Omni 1.1 Flash 12 (`--model`).

## Files

- `veo.py`: route, add, status, mark, collect (with the opens-on-START check), credits, api, pick, picks. Job state: `JOBDIR/veo/job.json`.
  Account-wide credit and spend log: `~/.absbyai-veo-ledger.jsonl` (Claude and Codex share it on this Mac).
- `bakeoff.py`: blind page for a candidate model against Veo on the standard pairs (see `Docs/VIDEO_MODEL_WATCH.md`).
- `FLOW-RUNBOOK.md`: the click-by-click Flow procedure. Flow changes its interface often; whoever finds a step that no
  longer matches fixes the runbook in the same session.
- `TEST-20261017.md`: the timed 5-clip test and the watermark check.

The background agent itself is not free: the 5-clip test used about 205,000 Sonnet tokens of Claude allowance (about
40,000 a clip, mostly screenshots). Batch clips into one agent run per job rather than one agent per clip.

## Traps (RO-14 round 2, 2026-10-20)

- **Never run two `veo.py api` calls on one job at once.** Each rewrites `job.json` whole, so parallel runs overwrote each other
  (a finished take's record and a just-added clip both vanished). Run paid takes one after another, or in separate job folders.
- **Replicate refuses some frames with E005 ("input or output was flagged as sensitive"), at $0.** Flow accepted the same frames.
  RO-14: a restaurant frame with a low-cut dress failed even START-only, so it went back to Flow; a sports-bar pair passed only
  START-only (the END frame tripped it). Try START-only once, then Flow.
- **Chrome can stop saving Flow downloads mid-job (2026-10-20, about 19:00).** Flow said "downloaded" but nothing reached
  ~/Downloads after a dozen downloads in a row (likely Chrome's "automatic downloads" block for flow.google.com). The agent
  cannot fix it: the media URL is signed, the browser tools hide signed URLs, and a local POST waits on Chrome's local-network
  prompt. Dan has to allow automatic downloads for flow.google.com (address-bar icon), then a fresh agent collects the tiles.
  Download right after each clip finishes rather than batching ten at the end.
- **Veo still fails hand-and-object continuity often.** RO-14 (2026-10-20): about 20 takes (Fast, paid, Quality) for five
  food/prop gags; no full take passed (nuggets merge, a knife becomes a fork, a donut box refills, a straw slides, a lifted
  scale doubles its display). START/END frames whose prop geometry cannot connect (a display on the near corner on the floor,
  on top when held) make it worse. Prefer frames whose action has simple, consistent prop geometry. Preserve every clean native frame and all maximal separate clean ranges; do not impose an automatic 2–3 second crop.

## Traps (SL-06 R6, 2026-10-21): natural holds of a person

- **Never write "smile" in a Veo prompt for a calm face:** it grows into a toothy grin. Say "his face stays exactly as in the first
  frame: same calm, pleasant expression, lips closed and resting, jaw still". Avoid "breath" (mouth breathing) and any speech word.
- **Veo 3.1 Quality holds faces much better than Fast** (mouth stayed closed in most Quality takes, few Fast ones). For a person
  holding still, run 1 Quality + 2 Fast per clip.
- **Raised fists tremble and pointing hands drift to the chest.** Prefer relaxed poses (hand at chest height, elbow down).
- **Downloads:** after about five downloads from one Flow page load Chrome silently stops saving. Navigate freshly to each tile's URL
  and download once per page load; never click Chrome's multiple-downloads prompt.
- Measure tremor and mouth before review: `shorts/reference/softblue-sl06/round6/qc_take.py` and `tremor.py`.
