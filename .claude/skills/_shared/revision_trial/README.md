# Editor workflow for the three pre-review checks

Follow [the shared rule](../VIDEO-RULES.md#three-checks-before-dan-sees-a-draft-dan-2026-12-11). This is part of ordinary production for new edits. No extra reviewers, background work, uploads or new owner approval rounds. Use the same techniques on later revisions. Existing delivery tests, xreview, technical thresholds, client checks and approval boundaries remain in force. The helpers read text, never watch media and never authorize delivery.

## Before the first cut

Run the trial start command below for each new film. Build the scene list from the approved decisions and spoken plan before picking sources. Verify a real, correct, visible action and the intended source range. Include a separate placement for each repeat. Use the existing [continuity report](../CUT-CONTINUITY-QC.md) and same-shoot benchmark as working evidence. Correct defects at source. Keep the previously approved look and choices.

## At editor review

From the project root use a fresh private notes path per exact candidate, outside any blind packet. Work from the existing locked edit sheet and final digest. Reuse existing audit evidence by specific local file and row references. No extra media reads by this tool.

```sh
QC=.claude/skills/_shared/revision_trial
python3 -B "$QC/review_notes.py" prepare "$SHEET" "$NOTES"
# Fill the observations in NOTES during the existing editorial checks.
python3 -B "$QC/review_notes.py" editor "$SHEET" "$NOTES"
```

Use the [edit sheet](../edit-sheet/README.md) where available. A preview or format without one can export this small JSON projection from its existing locked timeline. Times are seconds on the delivered cut. Include the first segment at zero, every subsequent segment, every actual insert (including picture-in-picture, transitions and repeat uses), and any internal or audio-only joins missing from the picture cuts. If needed put extra_joins on a **private copy** of the sheet. Never change the original schema. Example structure, with the digest to be replaced:

```json
{"job":"JOB-ID","video":{"sha256":"<actual 64 lowercase hex characters>","duration":12},
 "edl":[{"out_in":0},{"out_in":7}],"extra_joins":[4.1],
 "pictures":[{"id":"demo-1","t0":2,"t1":5}]}
```

- Compare the list with the plan AND the delivered picture. Add omissions to the working inventory. An empty pictures list is valid only for a real no-insert cut. State the reason in required_scenes_reconciled. Include approval evidence for any hold or excluded shot.
- For each placement record the spoken cue, what is actually visible throughout, source and trim, and color on entry and exit. Record approved_reference with the exact master, shoot and format. Record measurements and native comparison in presenter_match. If the reference is missing, leave the comparison open and locate it within the existing workflow.
- Keep a timed observation or precise continuity-report pointer at each boundary. Include the start and end, the separate full-cut listen with method, time span, heard evidence and any in-take restarts, the opening premise and natural ending. Do not infer sound from text. Explicitly authorized silent exceptions keep their own rules. Document the exact permission instead of claiming speech.
- Preserve each finding and repair or disposition in issues. Example format is `{"start":2,"end":3,"observation":"...","outcome":"repaired","evidence":"..."}`. Outcomes are repaired, false_alarm or creative. State how the final cut was verified or why the item was retained. Leave unresolved items open. Rebuild the notes for changed bytes and preserve prior history. The tool reports missing entries, stale timing or unresolved notes. It cannot judge the truth of observations.

## Independent review

Use the regular [xreview](../xreview/README.md) once per required file. Preserve all roster, listening, hash and plan checks. Never supply NOTES to a reviewer. The live VIDEO-RULES.md goes into the existing isolated reviewer packet. Reviewers follow the three labeled sections there using the existing report format. Only use the following command **after** all reports and required responses are present. For critical work also add `--critical`.

```sh
python3 -B "$QC/review_notes.py" reviewed "$SHEET" "$NOTES" \
  --merged "$JOB/round$N/xreview/merged.json" --round "$N" --editor "$MODEL" --brief "$BRIEF"
```

For variants use their own job directories. Read the actual independent evidence and match coverage against the placement and join inventory. Save the counts and named watchers beside the existing editor receipt. Incomplete evidence remains with the editor for completion. Recheck any disagreement against original sound and picture. For each finding on unchanged bytes, include its current finding_id (such as F1) and overlapping timestamp in issues as well as the required xreview answer. Only a verified false alarm or a genuine creative choice can be retained. A real defect requires a repair and fresh review. Use the existing xreview check for actual file clearance. Queued workers do the editor step before returning a candidate. The runner owns independent review. Never launch a duplicate. The responsible session does the reviewed step on return before sharing with Dan. Preserve draft-only queue stages and approval stops. A checklist does not authorize another render or override locked decisions.

## One private tally across both Macs

This applies to the next 20 newly started video edits, including Shorts, long-form, paid ads and site films. Use the stable queue ID. For sibling Shorts use SL-12-A, SL-12-B, etc. Use the same ID for all revisions, options, crops, editors and exports of one film. Exclude jobs already underway when adopted, setup, library work and tests. A queue retry repeats the same ID. Keep edits beyond 20 on normal checks. No action for Dan.

Run on the M6 from its main project. From an authorized M2 editing session invoke the same commands over the existing m6 SSH connection using the M6 project root. Keep one tally only. Use short private receipt IDs, never scripts, media or review text. If the M6 is unavailable, save the pending operation with the job and reconcile in start order on reconnect. Do not hold up a review for logging.

```sh
T=.claude/skills/_shared/revision_trial/trial.py
python3 -B "$T" start "$ID" "$START_RECEIPT"
# On Dan's normal feedback, once per affected film, include all applicable codes.
python3 -B "$T" note "$ID" "$DECISION" R2 scene cut
# Only after explicit final acceptance and all feedback has been logged.
python3 -B "$T" close "$ID" "$APPROVAL_RECEIPT"
python3 -B "$T" status
```

The note example records two causes in one requested correction round. Use a stable next-round key, e.g. R2. For a shared Shorts revision use the same batch key such as SL-12:R2 for each affected sibling. Each job and code can be replayed safely. Source locators must lead back to the actual decision. Count owner-requested preventable rounds once, regardless of attempts or issues. Exclude internal repairs. Capture a pure choice as choice, a confirmed unrelated preventable correction as other, and any added owner review required by this process as extra. Combine extra with a correction code if appropriate. Keep unrelated creative choices out of the defect counts. Do not count a stale player, a repeated message or an unreviewed film as another decision.

The script uses a lock and atomic writes at `~/.absbyai-editroute/revision-trial-20261211/trial.json` on the M6. No service or timer. Pending outcomes remain visible. The session receiving report_due=true at the 20th close must review the linked decisions and private check records, consolidate repeats, identify false alarms and misses, and report the results and specific refinements in Dan's chat. Keep applying the checks after the trial. Changes to automated gates still require the full regression process.

Targets for 20 films are zero wrong, missing or blocked inserts (scene), zero junk, restart or context errors (cut), at most one color-mismatch revision (color), zero additional owner reviews (extra) and at least 50% fewer preventable rounds per film. The provisional historical reference is 35 distinct documented correction rounds in 80 films. Four or fewer rounds in 20 meets that relative target. Report all causes, separate choices, sample mix and missing feedback. The reference comes from a selected archive with uneven coverage. Do not claim measured improvement before the trial finishes.

Offline text tests from the project root: `python3 -B .claude/skills/_shared/revision_trial/test_notes.py`. They exercise only fabricated records and temporary ledgers.
