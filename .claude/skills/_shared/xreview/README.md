## Review slot sharing (2026-12-12)

Run outside a production wrapper. Set EDIT_REVIEW_JOB to the acquired job ID for subfolders. Keep the printed attempt ID for editcap.py corrections JOB ATTEMPT or clean JOB ATTEMPT after evaluation. See [the complete operating instructions](../editcap/README.md#review-slot-sharing-2026-12-12-both-macs). Never use an internal review as an owner handoff or clearance.

# Independent video review

Run assigned Neon High reviews and retries automatically. Never ask Dan for permission to review. See [Automatic Neon reviews](<../../../../Docs/rules/video-editing.md#automatic-neon-reviews-dan-2026-12-14>).

Run after the editor's full gates and self bake-off. Keep the frame, motion, watch, benchmark and client checks. The overnight queue runs this step automatically. For interactive jobs use the full delivery gate with its xreview options, or run directly from the project root.

```sh
XR=.claude/skills/_shared/xreview/xreview.py
python3 "$XR" run "$JOB" --round "$N" --video "$FILE" --editor "$MODEL" --brief "$BRIEF" --sha256 "$HASH" --title "$TITLE"
python3 "$XR" check "$JOB" --round "$N" --video "$FILE" --editor "$MODEL" --brief "$BRIEF"
```

JOB is the job directory or a matching parent ID of FILE. Use the approved blind plan only. The default search covers JOB/roundN, JOB/rN and JOB for JOB-RN-BRIEF.md, ROUND-N-PLAN.md and RN-BRIEF.md. Never pass editor notes, build logs, answers, prior reviews or later decisions. Use --checks for an approved skill checklist when the default skill does not match. For clients include the original client direction in the approved brief and keep separate continuous synchronized verification and the ledger. For multiple variants use separate job subfolders.

Use Docs/rules/claude-review-budget.md and the production xreview route for all video checks, including client work, comparisons, revisions and retries. This supersedes all older model lists and automatic Claude agent instructions.

Use the standard command without forcing a model. Follow [the current Opus High rule](../../../../Docs/rules/claude-review-budget.md): every registered video category uses Opus High on Dan’s included Claude subscription, with no Duet, Fable by default, Gemini Opus, paid credits, or API fallback. Keep independent playback, exact-file receipts, and explicit viewing-only restrictions.

### One explicitly requested Fable review (December 29, 2026)
Fable remains disabled in all default routes. When Dan himself requests one in the video editing task, use the actual native owner conversation ID (not a quoted handoff, assistant message, or new conversation) and the exact job, round and export. Use the saved task title and native user messages to establish the scope; ordinary language such as "You're authorized for one Fable review" works. Dan can simply say “Do a Fable review.” If the title and opening lack the codes, xreview matches this direct instruction to the single registered edit owned by that native conversation at the time of the request. It verifies the owner, round and dates again at launch. If the match is missing or ambiguous, use the exact job and round from Dan’s own message. A question, example or standing preference alone does not request a review. Keep the same one-use limit, included usage check and exact file verification.

```sh
python3 "$XR" run "$JOB" --round "$N" --video "$FILE" --editor "$MODEL" --brief "$BRIEF" --sha256 "$HASH" --title "$TITLE" --only fable --fable-owner-chat 'antigravity:ACTUAL-CONVERSATION-UUID'
```

Use `codex:UUID` for a native Codex task (typically CODEX_THREAD_ID), `claude:UUID` for a native Claude Code session, and `antigravity:UUID` for a Gemini/Antigravity task (native conversation ID). If Dan requests Fable from the Dot, route his exact request through the relevant video task and verify the authenticated request before issuing an exact one-time grant; never pretend a forwarded/generated message is a native user turn. A bare flag is never authorization; if the editor exposes its native chat ID, `--fable` can resolve that ID automatically. Otherwise provide `--fable-owner-chat`. Never use the direct CLI. xreview verifies the owner request in the native log/index, binds the exact export hash, checks included Fable allowance and paid credits off, and consumes a one-use launch permit. A later revocation, wrong job/round/export, missing or already used request, remains blocked. The explicit request supersedes earlier model defaults for this one comparison, never separate privacy restrictions or paid-credit rules. The dedicated comparison receipt is separate from production; keep completed checks. Never start a second attempt automatically. If the owner requests another review, use the new native owner turn. On M2 use the same shared code and local native task; never copy an approval to a different session or machine.

The original shoot and registration categories are in review_categories.py. For new jobs record review_category (vsl, upsell, long-ad, short-ad or content) on the authoritative queue row. The general Short-form ads queue group includes long ads. Missing or conflicting metadata leaves Claude pending. Verify Dan's direct decision before recording a scoped exception in OVERRIDES. Include the authenticated owner message ID, model and any round or export limits. Mirror that reviewed update through the normal two-Mac release. Never derive exceptions from flags, task text or editor model.

Keep the original inputs and resume only missing checks. For a saved packet use --frozen PATH and its packet_hashes.json. The launcher checks direct subscription access, applicable included limits and paid Usage Credits off at launch. If unavailable, leave the pass pending until verified. No provider fallback or automatic rerun.

Review files live in JOB/roundN/xreview. Each run archives prior reports and responses there under history. Inspect merged.md and each cited report. Exit 0 means clean, 1 means findings or a preflight error, and 2 means incomplete review or invalid command arguments. Never treat absent evidence as clearance. Any replacement export needs a new hash-bound review. To answer a finding on unchanged bytes, write answers.json alongside merged.json with the SHA-256 of merged.json and one specific response per finding. Preserve any stricter client requirements. Run check before opening a review page for Dan.

```json
{"merged_sha256":"<hash of merged.json>","answers":{"F1":"<specific evidence resolving this finding>"}}
```

Astra uses ChatGPT at default service tier. Neon uses official agy on the main Google subscription. Use the provider selected by the current review policy. All run at High. No metered provider. No audible playback. The local agy.lock also checks existing CLI processes. Google warnings are informational. Keep edits running on both Macs. A failed or incomplete review remains pending. Preserve explicit manual stops. See the [Google AI subscription rule](../../../../Docs/rules/ai-generation.md).

Run `python3 -B -m unittest discover -s .claude/skills/_shared/xreview` for offline tests. See [verified methods and timings](RESULTS.md).

## Consecutive-frame texture sheets (2026-12-19)

Every packet now holds pairs of sheets that show shimmer, such as hair or beard that sparkles. texture-NN-frames.png is six consecutive native frames. texture-NN-change.png shows what changed between them with motion removed, brightened eight times. texture.json maps each pair to its time. All reviewers are told to open them and to report shimmer on an AI-generated person as a blocker. The film's own least steady face shots are always included, so an undeclared AI clip still surfaces, along with its calmest one for comparison.

A passed delivery gate beside the video supplies the AI people automatically. For changed shots, or a film without a gate stamp, add `--segments FILE`, a JSON list such as `[[12.5, 16.0], {"beat": [30, 34], "rect": [x, y, width, height]}]` or the delivery plan. Asking for new ranges reopens a finished review; the same ranges never cost a second one. Only times and rectangles are read, so no editor note reaches a reviewer. The packet changed, so a partly finished review started before this date repeats its earlier passes once.

## Reading windows for large films (2026-12-22)

The native readers cannot open a file over about 20 MB, and a normal 57 second vertical ad is about 97 MB. A film of 19.5 MB or more now gets reading windows by itself: exact copies of consecutive stretches, view-00.mp4 onward, listed with their film times in windows.json. The complete film stays in the packet. No environment setting or private copy of read_windows.py is needed.

The part length comes from the film's own packet sizes and keyframes. It is 16 seconds when every part fits and shorter when one would not. Every picture and sound packet is still hash-checked against the film, in order, and every part must stay under 19,500,000 bytes. The export needs a keyframe at least every few seconds, because an exact copy can only be cut there. Without one, the packet says so and carries no windows.

XREVIEW_SMALL_WINDOWS=1 or XREVIEW_NATIVE_WINDOWS=1 still request windows on any film. With only the second, parts can run to 35 seconds. A requested set that cannot be made stops the review. An automatic one that cannot be made is reported and the review continues on the whole film as before.

## Optional full-rate frame details

For a blind review that requires native close-ups, set XREVIEW_NATIVE_DETAILS to JSON containing exactly the film's sha256 and a regions array. Each region is an array of six integers in this order, first frame, exclusive end, left, top, width and height. Count from zero. Use even coordinates and dimensions. Use a constant frame rate. Match the hash of the exact file under review. No extra text, file paths or external images are accepted.

The packet keeps the complete film, native viewing windows, standard sheets and audio report. Every selected frame appears unscaled on a lossless sheet. details.json identifies each region and maps consecutive cells to frame, time and pixel hash. Ask the frame reviewer to inspect this index and all native sheets in the approved scope. These sheets cannot clear any watch or listening requirement. Leave the option unset for ordinary reviews.

### Named projects and subscription recovery (December 31, 2026)

For a human-readable Codex title, the native opening must name the round and the local project handoff to start. Exactly one edit registration must point to that conversation. Its job and the handoff's route, round and acquire commands must agree. The file can identify the job only. Permission must still come from the owner's own recent turn. A new request replaces the previous one. When an explicit pair is followed by a direction to continue after a pass, a confirmed failed comparison counts as the first use. Only a changed export of the same work can take the second slot, with the original launch log, both owner turns and no later restriction. An explicit two-review authorization permits separately invoked comparisons of two distinct exports in that round. It never schedules a retry or authorizes any other round.

Only an expired subscription access token triggers one empty-input CLI initialization and a fresh usage reading. Other authorization errors stop the check. A current included allowance and Usage Credits off remain mandatory before reserving a review.

## Verified overlapping playback for long exports

The optional XREVIEW_EXACT_AV_INDEX path points to a private JSON index of adjacent, overlapping MP4 copies. Use it only for a reader that can open each part. The complete file, original hash, smaller native windows and required review scope stay intact. The new transport is independent of the normal 19.5 MB reader. It does not change that limit. If the assigned reader cannot inspect every part, the review remains incomplete.

The index holds sha256 for the original and ordered ranges. Each range contains part (view-0000.mp4 onward beside the index), bytes, sha256, source_start and source_end in original video seconds. Each range also has video and audio objects with zero-based first_packet, packets and overlap_packets. Begin at the first keyframe of each range and retain more than 0.6 seconds of overlap on both tracks at every boundary. Use only original compressed packets. The verifier independently checks every payload, track timing, original coverage and synchronization before the reviewer starts. It sends only neutral playback data to the viewer.

For Astra, every part requires an independent metadata reference and a complete Video Understanding cursor chain with actual images and audio. Neon must inspect the original media with native sound and document its coverage. These transport records alone do not clear a review. The normal evidence, findings, subscription checks and delivery rules still apply.

For large files with the exact packet index, Astra can also cover each part in full using ranges of six seconds starting every five seconds. The last range must extend to the end. Each range needs its own complete cursor chain and actual audio and pictures at 2 fps or higher. Ranges must use the same metadata reference and media settings within the part. A gap, missing tail or unfinished page leaves the part incomplete. The record retains counts and bounds for every range. A whole part with a complete cursor chain remains valid.

### Resume a missing Neon pass on the same export

For a current production review with only playback unfinished, set XREVIEW_RESUME_NEON_SHA256 to the SHA-256 of the current merged.json alongside XREVIEW_EXACT_AV_INDEX. Use the same job, round, source, plan, rules, title, tier and segments. The original direct Opus report and proof stay intact, including any rejection or unresolved findings. The original measurement log belongs to that pass. A newly generated FFmpeg log has different runtime addresses and speed statistics. The retry retains the original proof key and does not assign a new packet to an old review. Mismatched inputs, incomplete Opus work, missing evidence or unsupported routes stop the retry. The normal production checks still apply to the resulting review.

Where the Astra CLI omits large tool results, set XREVIEW_SHORT_PAGES=1 with the exact viewing index. Each 2.5-second window starts two seconds after the previous start. The final one extends through the last sample. This mode retains the resolution, playback sampling, audio and image checks. Its separate proof prevents a partially returned sequence from mixing with other window sizes. A missing tool response still fails the review.

### Decoder output for Neon attachments over the native size limit

Set XREVIEW_NEON_DECODES to the directory of independently prepared decoder views alongside XREVIEW_EXACT_AV_INDEX. This opt-in applies to verified 1080p 30000/1001 YUV420P masters with stereo AAC at 48 kHz. Original packet checks run first. The full movie and all original media windows remain in the packet. Each original part of 50,000,000 bytes or more requires its own subdirectory named for the file stem. Supply slices.json with the original and slice hashes, ordered packet and frame boundaries, offsets and counts, plus the corresponding lossless native-resolution MP4 slices. An optional extended.mp4 for reordered tail frames must start with the unmodified original packets and continue only into the next verified original.

The verifier independently checks every native YUV picture, color metadata, AAC payload and timestamp, the overlaps on both streams and full coverage through the tail. The original and slice manifests are hashed into the Neon evidence. The reviewer opens all smaller originals and every slice in order with sound, identifies each decoder group and reports missing coverage. A missing or mismatched part fails the check. The outer review timeout applies to this longer viewing session. No decoder check alone grants review credit.
