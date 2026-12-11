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
