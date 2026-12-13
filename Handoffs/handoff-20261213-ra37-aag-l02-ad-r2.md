AD | All American Greens: 3 Toxin-Containing Foods You Should Avoid

# Round 2 | Counter selection and opening revision | 13 December 2026

Dan reviewed [Round 1 on M6](http://127.0.0.1:14372/). He starts this task himself in Codex, GPT-6.3 Astra at High. Edit on M2 only. Keep Round 1 intact. Deliver a private counter comparison and revised opening for his decision. Stop there. No full render, alternate formats, setup, upload, publication or automatic next round.

## Starter for Dan

AD | All American Greens: 3 Toxin-Containing Foods You Should Avoid. Name this chat "AAG L02 AD R2". Edit on M2 only. Read and execute /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261213-ra37-aag-l02-ad-r2.md. Show me 12 realistic, lower counter options using the entire wide shot. Keep my approved choices. Stop for my counter pick and opening approval before the full render.

## What Dan decided

- “Opening and pacing · Changes requested”
- “White kitchen and key · Approve”
- “Colour · C · Warmer”
- “Voice · C · Fuller voice”
- “Approve all 12 previews.”
- “We should be using the entire wide shot for the wide shot.”
- “Fix that counter as top priority next round.”

Preserve all 12 approved preview choices, including the kitchen and clearing cues. Replace the counter staging everywhere it appears in the revised samples. The replacement and revised opening need Dan’s decision. Do not ask him to pick the kitchen, key, colour, voice or unchanged previews again. Dan gave no separate line cuts. Preserve his filmed words. The small raised lock of hair visible around 0:21.7 is in C1996. The Round 1 editor recommends keeping the take. Leave the hair alone.

On M2 use /Users/danielrose/Projects/_edit_work/RA-37. Read round2-plan/decisions.json for Dan’s full feedback, choices, scope and media hashes. SHA-256 639a08bec823b603964078afab8de3267462ad9d9254bc63f65b7b1a38c6f4df. All 68 files in round1/R1_REVIEW_SHA256.json matched (manifest SHA-256 efb8ce2eec10fdce0c0640915e33caaa2a88d61b89b9a02592d5d0243dc11122). Paths resolve from r1/. Verify before use. The new decisions override earlier page defaults, pre-review flags and sales video colour and voice references. Use look/LOOK.json and review/page/colour/C.mp4, CM.jpg and CT.jpg for C. Use review/page/voice/C_round.m4a, fm/voice_lock.json and recipe/mix6.py for C.

## Study the counter Dan picked

Open the [record of Dan’s choice](handoff-20261212-RA-45-round3-aag-s03.md) for **All American Greens: Can This Green Powder Fight Hunger?** He said “Okay let's go with X2, the speckled stoneware.” On M2 compare all twelve X1-wide.jpg through X12-wide.jpg in /Volumes/Extreme/_edit_work/RA-45/r2/review/. Inspect X2-wide.jpg, X2-tight.jpg and the first 13.013 seconds of camera.mp4 and study.mp4. See ../plan/set.json, ../work/c02/record.json and ../recipe/prop_v1.py from that directory. Use those files as read-only references.

Replicate the comparison process. In one direction use the X2 visual cues of warm light stone with depth, a visible front lip, shallow speckled stoneware, a soft directional shadow and clear space around the food. Adapt it to this white kitchen, three foods and 16:9 camera. Dan selected X2 for that other ad. He wants to choose this counter separately.

## First build the full wide

1. Start from the complete 3840 × 2160 C1996 image, or its full 2880 × 1620 proportional plate in key/chain_piece.sh. In Round 1, recipe/platecomp.py used a 3200 × 1800 region and recipe/angle_fm.py cropped again to 1808 × 1017 for H06 and FDA. That left about 78.5% of the source width. Remove both crops from every wide. Fit the full frame to 1920 × 1080 without stretching, zooming, cutting off the hands or shrinking Dan separately. Compare the matched original and output at 0:00.73. Mirror only Dan as in Round 1. Keep the approved kitchen and calibrated house chroma key in recipe/keypart.sh.
2. First match the empty counter to the kitchen and camera. Put the rear edge down near waist level, leaving visible working surface between the props and a believable front edge. Check the horizon, perspective, scale against Dan’s hands, light direction, front thickness and focus. Leave his torso, necklace and gestures clear. Reject an elevated shelf or a thin strip at the bottom.
3. Stage a low mound of brown rice on the viewer’s left, a shorter pancake stack on a plate in the centre and a small pyramid of soup cans on the right. Use his pointing for placement. Keep the three distinctive shapes with believable portions and gaps. Give each item a visible base, natural texture, accurate contact shadows and consistent perspective. Check label curvature and readability, plate ellipses, hand overlaps, reflections and shadows at full size. Prefer photographic food or properly lit dimensional assets. Reject floating, repeated or cutout-looking props.
4. Keep Dan, kitchen, counter and props in one camera space. The counter must crop naturally out of the tight shot and return unchanged on the wide. No fixed strip or independent repositioning. Check food close-ups, labels and titles against the new wide. Maintain the clearing cue at “Now, making those three kitchen swaps”.

## What Dan should see next

- Prepare 12 distinct, credible options. Twelve is the editor’s proposed count based on the earlier comparison. Vary actual depth, edge treatment, surface, low serving pieces, portions and spacing. Try warm stone, quiet pale quartz and light wood where they fit. Avoid near-duplicates and cosmetic recolours. Keep the full wide, kitchen, key, C colour, C voice, timing, grades and overlay state identical across options.
- Provide a numbered overview, then selectable full-size matching wides, tights and short 1080p motion comparisons from the actual take. Make switching at the same moment easy. Show the pointing gesture and wide-to-tight cut in 0:00–0:06.31 and the return to wide around 0:15.35. Include a clean unobstructed look and the finished overlay view. Include a labelled Round 1 comparison outside the twelve. Recommend one and explain in one sentence what looks most natural.
- Show the recommended option provisionally through the revised first minute and a separate clearing sample. Check pacing through the opening hook, the return to Dan and the three foods. Preserve natural speech. Log any timing changes. If Dan picks a different option, carry his actual choice forward for opening review. Do not infer approval from a default selection.
- Ask only for his counter choice and any remaining opening or pacing changes. Do not render the full ad in this round.

## Production and verification

Read AGENTS.md, matching Docs/rules packs including claude-review-budget.md, .claude/skills/_shared/VIDEO-RULES.md and PRE-RENDER-APPROVAL.md, .claude/skills/ad-edit/SKILL.md, Handoffs/video-editing/00-RULES.md, Docs/SHOOT_1208_FOOTAGE_REPORT.md, Handoffs/video-editing/RA-37-all-american-greens-l02-3-toxin-containing-foods-you-should.md and Docs/RA37_AAG_L02_R1_CHECKPOINT_20261211.json on M6. R1 chat 01a26ac1-8acd-7381-b23b-47ef64853324. When Dan starts R2, locate the existing M2 job, run editroute.py pick then editcap.py acquire on M2 under the current capacity rules. Keep the superseded batch off. No second worker. Use a separate round2 directory. Keep all checks silent. No paid generation, no new AI motion authorization and no paid fallback. R1 spend $0. Stop Google work on both Macs and notify Dan on any Google warning.

- Use 12/08 C1996 only, landscape Sony 29.97p Rec.709, channel 0 lav. Check sidecar and Script 2. Keep H06. Match r1/fm/fm_edl.json and recipe/angle_fm.py for cut points including the closer study shot at frame 1779. The longer source/take_map_plan.json remains provisional. Never concatenate context samples.
- Use r1/review/cards.json for K01, G01–G08, K02, G09 and G10. Keep graphics/forest, set/detail_motion/shots.json, recipe/bran_lens.py and contexts/reel as references. Preserve the grain diagram at 0:28, clean white rice without a heading at 0:35 and the two cartons flipping at 0:47 with sodium aluminum phosphate highlighted only on the right. Check the approved close-ups remain coherent with the low props.
- Read AAG_VSL_DECISIONS_20261212_R4.md in the job root and ~/ew/WV-08/AAG_VSL_DECISIONS_20261213_R5.md on M2. Match forest/gold T1 graphics and 54% frost where applicable. Use this ad’s C/C choices. Log shared sources and any mismatch at review. Reuse only approved footage that fits the narration, avoid duplicates, keep new VSL shots pending actual approval. No M1/M2 instant mixing or tub on fruit.
- Keep the breath reduction, click repair at 39.22 and ducked Pixabay 10091 instrumental with fade only at the actual end. Clear outgoing captions “loaded with toxins” and “than white rice” one frame earlier at the cuts near 20.721 and 32.132. Recheck against new cut frames.
- Round 1 opening SHA-256 8dc4c0bbcbc4d83c55f950299ffa89bb562fbcb618aa9132b9aef771074cd74f, 1,921 frames, 64.097 seconds. Its 39 checks, 47 stills and Astra and Neon review covered that file only. See round1/xreview/answers.json. Recheck new renders at native size against the source and approved reference, including key edges, framing, counter continuity, food, titles, colour, audio and pacing. Run current gates, stills audit and production cross-family review. Deliver the private review page and checked 1080p VLC copy on M6, notify Dan once, update the master, queue and checkpoint and release the slot. Dan starts any further round himself.
