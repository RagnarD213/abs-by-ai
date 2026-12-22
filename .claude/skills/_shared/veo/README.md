# AI video generation: included Flow credits only via slow Flow Agent batching (Dan, 2026-12-06)

1. Verify the approved START/END frames and existing frame gate.
2. Run `veo.py route` and follow `FLOW-RUNBOOK.md` using only credits included in the signed-in Flow subscription. Read the live included balance and displayed credit cost before submitting. If either is unknown, the balance is insufficient, or payment, top-up or an upgrade is offered, stop and report; never enter billing.
3. Queue the clips with `veo.py add JOBDIR A1 --start A1-start.png --end A1-end.png --prompt-file A1.txt [--aspect 9:16]`. Run one paced Flow session at a time under the existing rules.
4. **Preferred submission method (Flow Agent batching, 3-5 clips per chunk):** Run `veo.py flow-agent-prompt JOBDIR --max 5` to build one locked copy-paste batch prompt (Veo 3.1 Fast, exact START/END filenames, x1, silent video, never Quality unless `--dan-asked`). Upload the batch frames once into a fresh Flow project, toggle Flow's built-in **Agent** ON, paste the single batch prompt, verify the queued tiles stay on Veo 3.1 Fast and match the right frames, and download the finished clips. Keep single-clip manual clicking (`FLOW-RUNBOOK.md` Section 3B) only as fallback if Flow Agent mis-pairs frames.
5. Collect each take with `veo.py collect` (checks opens-on-START automatically), then verify motion and have the existing independent reviewer check it. Only gated takes go on the review page.

**Metered video APIs remain permanently locked (`ZERO_CASH_ONLY`):** Both `google-api` and `api` (Replicate) refuse closed before accessing credentials or sending network requests, including when legacy fallback flags are supplied. Dan confirmed on 2026-12-06 (Option A) that his $40/month Google Developer Program GCP credits are reserved for the live Abs By AI production app's Gemini API bill (which shares the same billing account with prepaid auto-reload enabled), so video generation never drains the app's credits or triggers a card reload. `google-budget` reports that the API is blocked; an old local cap cannot unlock it. Do not treat Google Cloud credits as a guarantee against cash charges. Revisit the API only after verifying provider-enforced credit-only billing on the intended project and shared, grant-aware accounting across both Macs. Historical API notes below do not authorize spend.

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

**Current UI observation, December 22, 2026 (RA-57 Round 2 clips, 32 takes, Ultra; newer than the November 17 note):**
- **Veo 3.1 Fast is no longer in the model menu.** It offered Omni 1.2 Flash, Veo 3.1 Lite and Lite [Lower Priority]. Read the menu before planning; where a rule says "Fast", use an Omni take plus Lite takes and compare. Displayed costs: Lite 5 per take (4 or 8 s), Omni 720p 9 for 3 s, 12 for 4 s, 24 for 8 s.
- **Start and End slots:** type `/animate` in the prompt box. Fill End first, then Start, search the exact file name, then "Add to prompt". The slots clear after each submit; the settings stay. The Omni length slider moves one second per arrow key.
- **Time-lapses: Omni, not Lite.** All four Lite takes of a car aging over decades overshot into ruin and then "healed" back to the END picture. Omni ages in one direction, but look for a hidden cross-fade: one Omni take jumped from new to ruined in 0.67 s with doubled wheels and see-through weeds, and `clipcheck.py` passed it because nothing moved. Run `framecheck/fadecheck.py TAKE` on every time-lapse. The fix was a second-by-second prompt ("Seconds 0 to 2: ... Seconds 2 to 4: ...", "plants grow upward from their roots, they never fade in", "no dissolve, no cross-fade, no double exposure"), four takes.
- **A START/END pair with little difference gives almost no motion.** Two cars rolling out grew 3 % in 4 s. START only, no END, with "already moving on the very first frame and keep coming until the last frame", gave 10 to 19 % in the last 1.7 s. Measure the motion inside the seconds the edit uses, not over the whole take. One of four such takes first rolled backwards: check the direction too.
- **Downloads:** the arrow on a tile saves the native 720p file directly. Several selected tiles save as one `download.zip`; unpack it with Python (`unzip` stops on a non-UTF8 file name).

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

## Traps (RA-56 R2, 2026-12-22): smoke, steam and still kitchens

- **The first puffs of smoke on a gas stove come out violet-blue**, like flame showing through the pan. It happened in both models. Look at the
  first half second frame by frame. Fix: turn whatever was added to the clean pan into gray of the same brightness, inside the pan only
  (RA-56 `gen/ai-r2/smokegray.py`). Subtracting blue alone turns the smoke green.
- **Steam or smoke can start in the wrong place.** Two egg-walk takes steamed at the sink tap, and `clipcheck.py` did not flag it. Ask where every
  wisp starts.
- **`clipcheck.py` reports false movement** on smooth black plastic, window glass and plain lampshades. Measure the flagged area directly
  before rejecting a take.
- **Hair and skin shimmer on a fast head drop, even in the native 720p take.** Run `framecheck/sparkle.py` on every take that shows a person
  before choosing one, with the presenter's own footage as the reference. A take where the person drops and then lies still scored 3.7 to 4.1;
  one with a long fast drop scored 9.8 (camera 5.3). Prefer the still one.
- **An object the hand picks up can leave a copy behind.** An egg carton was lifted while the same carton stayed on the shelf. Compare the shelf
  before and after every pick-up, and end the clip before it if the beat still reads.
- **Start the hand before the contact.** If START already shows the finger on the button, the clip reads as "nothing happens".
  Show the reach in START and the press in END, and build both on one empty-room picture so the room cannot change (RA-56).
- **Steam near a fan can run backwards.** Omni dropped it out of the hood for eight frames before it rose. Read the frames after the
  press one by one. Retiming only the steam region over a clean background fixed it. Veo Lite pressed the wrong button on the same frames.
- **A closed carton can open by itself** a few frames after it is lifted. End the shot on the reach.
- **Create the Drive folder before parallel uploads.** Several `rclone` uploads at once into a new folder each make their own folder with the same name.
