---
name: neon-review-needs-picture-first
description: Neon (Gemini) xreview fails "video unavailable" on files over ~40 MB; fix = render with the picture as stream 0, then run xreview with XREVIEW_NATIVE_WINDOWS=1 XREVIEW_SMALL_WINDOWS=1
metadata:
  type: reference
---
Found on RA-44 R3b (2026-12-18).

- Neon's native reader returns "omitted: unavailable" for any MP4 over about 40 MB, so a whole 1080x1920 ad at CRF 16 (47 MB for 53 s) gets INCOMPLETE.
- `xreview/read_windows.py` splits the exact file into lossless pieces (`XREVIEW_NATIVE_WINDOWS=1`, plus `XREVIEW_SMALL_WINDOWS=1` for <20 MB pieces), but it indexes packets by stream number and the pieces always put picture first. A render whose **audio is stream 0** (ffmpeg `-map 1:a` before `-map 0:v`) fails every time with `Inexact encoded packet view-00.mp4`.
- Fix in the build: list `-map 0:v` before `-map 1:a` so picture is stream 0. Check with `ffprobe -show_entries stream=index,codec_type`.
- Related: [[no-fable-video-reviews]], [[review-page-plays-in-side-pane]].
