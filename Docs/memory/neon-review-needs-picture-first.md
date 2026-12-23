---
name: neon-review-needs-picture-first
description: Neon (Gemini) cannot open an MP4 over about 20-40 MB; since 2026-12-22 xreview adds exact reading windows by itself, so no flags, private copy or stream order is needed. The export still needs regular keyframes
metadata:
  type: reference
---
Found on RA-44 R3b (2026-12-18), fixed in the shared tool 2026-12-22.

- Neon's native reader returns "omitted: unavailable" for large MP4s, so a whole 1080x1920 ad (47 to 97 MB) used to get INCOMPLETE.
- `xreview/read_windows.py` now adds exact, hash-checked parts under 19.5 MB by itself for any film of 19.5 MB or more. It picks the part length from the film's own packets and keyframes. Do not set `XREVIEW_NATIVE_WINDOWS` / `XREVIEW_SMALL_WINDOWS`, and drop private `shortwindows*.py` copies: they patch text that no longer exists and will stop.
- Picture and sound are found by type, so an export with audio as stream 0 works too.
- An exact copy can only be cut at a keyframe. Export with one at least every 2 seconds (`-g 60`). If one stretch is too big, the run prints "no reading windows" and Neon returns INCOMPLETE as before.
- A Mac whose folder has not synced past 2026-12-22 still has the old tool and still needs both flags.
- Related: [[no-fable-video-reviews]], [[review-page-plays-in-side-pane]].
