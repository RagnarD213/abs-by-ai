---
name: aac-encode-peak-spike
description: ffmpeg's built-in AAC at 256k can put a spike on one word that the mix does not have; measure the export, use 320k
metadata:
  type: reference
---

12-23, RA-57: the mix peaked at -1.8 dBFS, but the exported ad measured +0.3 dBTP. ffmpeg's built-in `aac` encoder at 256k had added a spike on the first spoken word (0:00.4). The same mix at `-b:a 320k`, or with Apple's `aac_at` at 256k, came out at -1.8.

**Why:** a clean WAV proves nothing about the exported file, and the first word is the worst place for harshness.
**How to apply:** when the audio gate fails only on true peak, compare the export with the WAV first. If only the export is hot, re-encode the sound at 320k and copy the video stream (`-c:v copy`), so the picture stays identical. Do not turn the mix down or add a limiter. Related: [[audio-never-over-strip]].
