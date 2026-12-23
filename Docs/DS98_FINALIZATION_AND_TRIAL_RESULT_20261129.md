# DS-98 finalization and trial result, November 29, 2026

Dan reviewed all three Round 2 films, found X1 and X2 nearly equivalent, and preferred both over X3, especially its presenter color. He then explicitly selected X2 for finalization and requested a Gemini setup handoff. Only X2 is owner-approved. X1 and X3 remain preserved comparison alternatives.

## Approved deliverable

- Master: `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Short-form video content/DS-98 The Only 5 Machines You Need At The Gym/The Only 5 Machines You Need At The Gym SFC R2 - FINAL.mp4`
- SHA-256: `100128432a0d902183b33ca8d1e1ec145da61b62077e5dc236168b3bda0a8d2d`
- Verified source-to-final copy: 650,401,744 bytes. 1080×1920, 30000/1001 fps, 51.785067 seconds. No re-encoding.
- SRT beside the master: 53 cues derived from the independently reviewed final frame-cue map; this is a new sidecar, not a change to burned captions.
- Existing independent checks and November 20 silent playback/owner handoff are preserved. This finalization verified file identity and metadata, not a new full-film playback or audible listening pass.
- Project copy (Expansion through a symlink) and original internal checked file are preserved. Extreme and Drive backup completion belongs to setup and remains outstanding.
- Setup handoff: [DS-98 X2 setup](../Handoffs/handoff-20261129-ds98-x2-setup.md). Prepared for Dan to launch manually in the official Antigravity app. No upload or scheduling was performed.
- Queue sync is outstanding: the current local jobs.json contains only a synthetic AV-99 entry and cannot resolve DS-98. Git HEAD retains the delivered job. We did not overwrite unrelated changes or push the malformed registry. Approval is recorded in the private trial and project coordination records; the setup handoff includes reconciliation before synchronization.

## Historical model arrangements and usage

All assigned model roles used High effort. These are the fixed historical trial models, not recommendations to pin future jobs to older versions.

| Film | Arrangement | Total input + output | Cached input included in total | Uncached input | Output |
|---|---|---:|---:|---:|---:|
| X1 | GPT-6 Astra direction/editing and independent review | 422,641,292 | 414,877,696 | 6,932,141 | 831,455 |
| X2 | GPT-6 Astra director/review; separate GPT-6.1 Sol editor | 914,612,025 | 899,634,048 | 12,950,017 | 2,027,960 |
| X3 | GPT-6.1 Sol editing and independent review | 771,916,153 | 756,807,936 | 13,212,936 | 1,895,281 |

Shared coordination adds 570,554,167 tokens separately (562,967,296 cached input). It is not arbitrarily assigned to any arm. X2 consists of 577,541,462 Astra tokens plus 337,070,563 Sol tokens. X2 used 2.16 times X1's total tokens, and X2's Astra work alone exceeded all X1 work by 36.7%. The hybrid did not demonstrate lower Astra usage or lower total usage in this test.

Method: reconcile saved cumulative native-session counters across usage-history snapshots and full-film stage accounting, then use reconciled Round 2 accounting for its 24 sessions. Count each of 51 registered sessions once; subtract inherited fork baselines where recorded and do not double-count CLI/native representations. No registered sessions lack a saved counter. Cache is a subset of input; reasoning is a subset of output. These are recorded counters through the delivered comparison, not a billing statement. Recent owner discussion, finalization and future setup are excluded. Native logs that are no longer present are represented by their saved accounting snapshots. Subscription credits, rate-limit impact and dollar costs are not measured. Render time and provider spend are separate.

Private consolidated evidence: `~/.codex/video-trials/DS-98/round2/usage-comparison-finalized-20261129.json`. Source snapshots are named per session in that file.

The comparison includes multiple rounds, repairs, independent reviews, recovery and administrative overhead. Around 98% of these raw tokens are cached input. Fresh input plus output: X1 7,763,596; X2 14,977,977; X3 15,108,217. That is useful context, not a conversion into subscription cost. This experiment was too operationally expensive to copy as the standard process for a 52-second Short.

## Color finding

Saved presenter recipes:

- X1: `eq=contrast=1.25:gamma=1.22:brightness=0.021:saturation=1.57`.
- X2: `eq=contrast=1.22:brightness=0.010:gamma=1.20:saturation=1.55` (Deep And Vivid).
- X3: `colorbalance=rs=0.018:bs=-0.010:rm=0.015:bm=-0.010,eq=contrast=1.10:brightness=0.012:gamma=1.05:saturation=1.16`.

Sources: `_edit_work/DS-98-blind/all_astra/full-film/edl.json`, `hybrid/recipe/look.py` and `finish_look.py`, and `all_sol/full-film/edl.json` / `qa/source-fidelity.json` under `/Users/danrrose/Projects/`.

The saved final presenter posters support Dan's observation: X3 is less vivid and has less apparent depth. Its recipe uses less contrast and saturation and less midtone lift, with a warm color balance. Filter parameters are not percentages of perceived appearance. Early separate look choices were X1 Rich pool color, X2 Deep and vivid, and X3 Color2; the test did not impose one common grade. The evidence supports a treatment/reference-matching issue, not an inherent Sol inability. Exact causes of the smaller B-roll differences have not been isolated shot by shot; do not apply the presenter explanation indiscriminately to every insert.

A targeted revision could likely match X3 much more closely to X1/X2 by comparing the same presenter source moment, matching skin, neutral objects, midtones, contrast and color, then matching every inserted clip in the finished render. This is not guaranteed until checked, and no X3 revision is authorized or needed after X2 selection. Technical QA passing did not prove the grade was Dan's preferred look.

## Long-term recommendation

Keep the approved X2 look as a visual reference for comparable pool footage, not a universal numeric preset across cameras and lighting. Add actual side-by-side comparison with a known approved film at the first look gate and in the final render. Evaluate skin and presenter/B-roll continuity, not only technical ranges or the label “graded.”

Selecting Sol High does not automatically create X2's separate Astra director. The current documented routine Codex approach is Sol production with the required independent checks; explicitly invoking orchestration creates the paired arrangement. This records the documented workflow, not an audit of every recent job. The historical X3 used Sol 6.1, while current available Sol is 6.2, which also limits comparisons with newer routine work.

Do not make the paired arrangement universal based on this trial. Keep current Sol High for repeatable approved treatments and scoped revisions; use current Astra High for substantial new creative direction or a bounded problem review. For a future paired task, give Astra a defined brief and acceptance stage, avoiding duplicate production work and repeated status-reading. Resume the same production worker and use completion signals rather than model polling. Preserve required independent exact-file gates while reusing valid evidence for unchanged material where the rules allow it.

X2 is the selected finished film; X1 was at least as good to Dan and much more token-efficient in this experiment. That distinction matters. No global model routing or video skill defaults were changed by this finalization.
