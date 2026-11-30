# Batch 4 review-page playback repair, November 30, 2026

[Review page](http://127.0.0.1:9818/)

Dan reported a black captain’s-chair player. Reproduced in the existing in-app tab: playback position2.383s, readyState4, 1920×1080 metadata, no console errors, but no visible picture. The original video hashes and HTTP byte-range responses were intact. Reloading the same media restored its picture, establishing a stale browser-player state rather than damaged exported footage.

Added the page-local `b04-player-recovery.js`. Paused decoders refresh on initial load, return after an idle minute, restored-page navigation, and a sleep/wake timer gap. A visible Refresh paused videos control provides the same recovery. It restores the paused position and playback rate, leaves an actively playing video alone, never calls play(), and never sets volume. Start/Finish checks cancel late position-restoration callbacks. The shared audio helper still controls silent checks and paused sound-ready owner handoff; no global helper was changed.

The M2 page generator now retains the repair. The original HTML/generator are backed up in the job’s `page-repair-20261130/` folder. The managed page and its M6 mirror were refreshed at the existing link.

Verified all five pictures during muted playback and native midpoint seeking, plus paused refresh with preserved positions, fresh reload and zero horizontal overflow in the current pane. No audible listening claimed. Finished with every player paused at0, readyState4, 1920×1080, unmuted for Dan’s deliberate Play click. All five served master hashes remain unchanged on both Macs; M2 byte-range206 verification passed. Focus/wake, no-autoplay, active-player exclusion, position restoration, handoff cancellation and zero-volume preservation passed the focused Node test.

Evidence: `output/realdemos-b04-page-repair-20261130/browser-check.json`, `http-m6.json`, and `fixed-player.jpg`; M2 HTTP receipt is in the job’s `page-repair-20261130/http-m2.json`. Existing video/copy approvals remain pending. No video or narration was re-rendered, no library filing or live installation occurred.
