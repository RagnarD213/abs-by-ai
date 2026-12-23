# Workout completion card

`completion-card.template.htm` is the preserved RO-04 R4 recipe. Do not change it when revising an already reviewed export.

`celebration.template.htm` is the R5 variant, pending Dan approval. It keeps the original left exercise window, countdown and progress geometry; adds a deterministic full-span confetti field behind the window/type; uses centered116px Congratulations! and82px You Completed The Round; right instructions48px. Build via shared `hfbuild.make_scene`, lint/check and HyperFrames0.8.97.

R5 config/recipe/evidence: `Media/video-edits/RO-04/round5/`. Working media: `/Volumes/Extreme/_edit_work/RO-04/round5`. No approval or generic styling lock is implied by the presence of this variant.

Preserve contiguous original audio via packet copy with explicit `-t` and exact video frame count. Composite graphics decoded as BT.601 into the BT.709 camera pipeline. Exclude Apple `._` resource-fork files from every source glob, including compile checks. Use even-aligned YUV analysis crops, especially on the540p export.
