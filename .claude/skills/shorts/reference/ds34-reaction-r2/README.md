# DS-34 Surgeon Fake Abs R2 production notes

This round was delivered for private review after Dan selected B Warm colour and D Fuller Bass voice. The original selection files and round-controller approval hashes remain immutable. Approval of this film is still pending.

## Recovering a completed key after ExFAT cleanup fails
On the Extreme, ExFAT AppleDouble companion names (`._f0000.npy`) can disappear when the corresponding ordinary file is deleted. `shutil.rmtree` may therefore raise FileNotFoundError during scratch-cache cleanup after `keyonce.py` has already written a valid `key.done` stamp.

Do not rerun the key merely because that cleanup command exits nonzero. First verify the stamp against the exact input fingerprint, verify all finished c15 arrays/count/shapes/finite values, then atomically save the piece completion record. Only then delete disposable stage-one/source caches. During cleanup ignore only FileNotFoundError for an already absent entry; propagate other errors. Preserve the finished c15 cache and the original input/approval hashes.

Local reference implementation: `/Users/danielrose/Projects/_edit_work/DS-34/round2/finalize_piece.py`. All three pieces, watch, reply1 and reply2, recovered this way without rerunning or changing any finished matte. This is an operational checkpoint fix, not a keying algorithm or QC threshold change.

## Inspect background openings in glasses through time
A complete key can still briefly fill genuine green seen through a lens. In reply1 kept frames 881–883, real source background inside the left screen-side glasses was filled grey before opening abruptly at 884. Whole-span metrics did not replace inspecting the actual transition.

The narrow correction uses only source-green connected components enclosed by the lens, protected against bright reflections and skin. Apply the independently inspected mask after existing component cleanup, scaling both premultiplied foreground and alpha together; applying it before cleanup can wrongly remove an isolated white reflection. V1 and V2 are retained failed development attempts; only V3 passed source/mask preflight. The exact encoded recheck passed on the final private review movie; see its receipt and independent audit. Never alter the shared key cache, reference equations or thresholds to repair a local defect.

## A zero-sized media-card hole still draws its border
The original Field configuration had a zero-sized hole, but its renderer still drew the card shadow and frame, leaving a tiny pale corner ring. Preserve the original source. The repair continues the same moving field from its immediately adjacent area into the small corner with feathering. Recheck the actual exported corners and preserve continuing motion; do not substitute a static field.

## A stacked talking panel still follows vertical centering
The fixed foreground in output[511,744) let a real lean carry the face roughly 137–144 pixels right for one second, while the generic aggregate gate still passed. The independent full population check exposed this. Do not waive a sustained excursion because its 95th percentile or whole-film average passes. Inspect maxima, invalid detections and contiguous excursions at native size, alongside the full-timeline watch.

The locked vertical land-then-hold method applies to the talking foreground under the report panel too. Measure the exact source cut anchor and the continuous source face positions; follow with shared `cut/landing.py` using the source-space crop width. Keep the report/photo/title/graphic/caption positions fixed. For scale 1.25 of a 1080 px source, source-coverage x placement bounds are [-270, 0]; crossing them would pull the original source edge inside the 1080 px canvas and can expose a hard cut-off arm/body edge. Report motion statistics from the actual rounded/bounded placement, not the requested path. The centered render completed its fresh exact-file independent picture audit with no open confirmed defects; owner approval and release are still pending.
