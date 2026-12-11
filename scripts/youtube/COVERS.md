# Shorts covers after video processing

YouTube's December 3, 2026 API documentation requires `thumbnails.set` after
`processingDetails.processingStatus == succeeded`. An early set can leave the
landscape thumbnail correct while the public Shorts tile still shows a video frame.

`set-thumbnail.js` now waits for processing and prefers `shortsAspectRatio` readback.
`upload.js` uses that helper and reports an incomplete cover as a failed check,
with the existing video ID so callers retry the cover instead of duplicating video.

Blotato releases remain at their approved times with their existing video and copy.
The M6's `com.absbyai.youtube-covers` LaunchAgent runs `cover-release.py --apply`
every 120 seconds. It finds exact title + utm_content + channel matches from live
organic publishing configs, waits for completed processing, and compares the actual
portrait cover pixels with the saved approved artwork. It repairs missing/wrong
covers, saves source hashes/readbacks, and retries propagation checks. No upload,
visibility, title, description, schedule or unrelated unlisted video changes occur.

This is a post-processing safeguard. A Blotato release can briefly show a video
frame until processing completes and the next check applies its cover. It is not
a guarantee of a correct cover in the first seconds of a new public release.
The M6 must be awake and online. Errors remain in `last-check.json` and the log.

Install or update on M6:

    python3 scripts/youtube/install-cover-release.py --root '/Users/danrrose/Projects/Claude/Projects/Abs By AI'

Readback/state: `~/.absbyai/youtube-covers/last-check.json`, `state.json`, `*-verified.jpg`.
Log: `~/Library/Logs/com.absbyai.youtube-covers.log`.
Tests: `python3 -m unittest discover -s scripts/youtube -p 'test_cover_release.py'`.

Sources:
- https://developers.google.com/youtube/data/reference/rest/v3/thumbnails/set
- https://developers.google.com/youtube/data/reference/rest/v3/thumbnails

## Prepublication replacement, awaiting the Shorts-only policy exception

`shorts_publish.py` prepares the **existing approved video and exact live caption**
privately, waits for processing, sets the approved cover, and compares the served
`shortsAspectRatio` pixels. Only after that succeeds does it remove the original
Blotato YouTube upload schedule and arm native `publishAt` for the same existing
release time. Facebook and Instagram schedules are preserved. A failed check
leaves the replacement private. A failed final check revokes its publication timer.
Uploads are resumable and their session/video IDs are recorded before proceeding.
The exact original Blotato record is backed up in the migration ledger.

This path is **disabled** until `shorts-publishing-policy.json` records Dan's
explicit exception to the older Blotato-only/private-holding/native-scheduling ban.
No exception is inferred from a draft or generated plan. The 2026-12-11 request
requires approval of that conflict before the first private upload or schedule move.

Read-only migration preview:

    python3 scripts/youtube/shorts_publish.py --root '/Users/danrrose/Projects/Claude/Projects/Abs By AI'

After the policy exception is approved and recorded, `--apply` migrates the live
Shorts schedules. `organic_short_queue.py` prepares future Shorts with the same
sequence; `cover_guard.py` blocks accidentally queueing a public Shorts upload
through Blotato. `video_topup.py` includes native Shorts in occupied release slots.
The existing native YouTube snapshot adds them to the queue dashboard.

`install-short-publish.py --root PROJECT` installs a 15-minute M6 retry for unfinished
private preparation. Once a verified native timer is saved, YouTube releases it
without requiring the M6 to be online. No background AI session is launched.
State and original payload receipts: `~/.absbyai/shorts-publish/state.json` (private).
Tests: `python3 -m unittest discover -s scripts/youtube -p 'test_*.py'`.
