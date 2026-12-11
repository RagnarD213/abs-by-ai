# Cross-family review results · M6 · December 11, 2026

A blind capability probe used a seven-second H.264/AAC MP4. The only supplied media was the video. The prompt did not include a transcript, spoken words or visual answers. The file SHA-256 was `5158c4535f884c1739f98298ecc4a90ac9263a1d5212325d16fc348294043c32`.

Astra High via ChatGPT used Codex Video Understanding, calling get_metadata on the local file and video_view with frames and audio. The tool trace contained image and audio payloads. It identified “Marigold”, “Seven”, “Lighthouse” at about 1.0, 2.0 and 2.7 seconds. It located the switch from a yellow square on the left to a green one on the right at 3.0 and disappearance at 5.5 seconds.

Neon High via the official agy CLI used native read_file on the local MP4 with its speech audio. It recovered the same three words around 1, 2 and 3 seconds. It placed the switch at 3 and disappearance between 5 and 6. Neon reported one-second visual sampling. This confirms direct audio perception with video, not continuous frame-level synchronization.

Opus 5.5 and Fable 5.2 via Claude Max and ra-reviewer saw the same changes on the one-second probe sheet and read the measured −18.4 LUFS and −1.6 dBFS peak. Neither claimed listening. All checks used non-speaker inspection.

## Four-reviewer smoke run

The first run rejected extra prose following Neon's JSON. Both Claude reviewers also identified the same apparent opening-silence problem. The audio track actually begins 0.976 seconds into the video. We now measure from video time zero, include the original stream timing and enforce the native Neon JSON schema. The corrected run verified silence through 1.004 seconds, with measured sound ending at 3.486 seconds, and no unresolved findings.

| Reviewer | Wall seconds | Method | Verdict |
|---|---:|---|---|
| Opus | 27.36 | Stills and offline measurements | SHIP |
| Fable | 44.27 | Stills and offline measurements | SHIP |
| Astra | 42.72 | Local MP4 via Video Understanding | SHIP |
| Neon | 49.68 | Local MP4 via native read_file | SHIP |

[Raw evidence and provider usage](fixtures/smoke/merged.json) · [Consolidated result](fixtures/smoke/merged.md). Individual JSON files sit alongside the merge. This is a technical fixture. Neither production comparison film was used. No client playback certification or production approval is implied.

## Second Mac

The M2's installed Codex 0.171 build rejected Astra. The official signed 0.177.1 CLI bundle from the M6 passed code signature verification on the M2 and matched the original binary SHA-256. It runs from the queue's private tools folder, using the existing local ChatGPT login. A fresh blind test recovered all three words at 1.0, 2.0 and 2.7 seconds and both visual transitions at 3.0 and 5.5 seconds. The installed ChatGPT application was left unchanged.

## Deployment and verification

The M6 and M2 both verified queue release `0eb4d70f890cbcda048153e766311023bb678183` with identical manifests. Both passed the Claude and Codex editor and reviewer launch checks, storage checks and full queue preflight. Both queues resumed.

The final run passed all 217 automated checks across eight suites. These included 12 independent review tests, 127 queue and release tests, 18 round controller tests, 12 client delivery tests and 48 shared delivery tests. The separate two-video comparison remains open for Dan to start.
