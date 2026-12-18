---
name: review-page-plays-in-side-pane
description: "Review pages must play in the Claude app's side browser pane (about 800-1150 px wide), with a video loaded; the app mutes the pane unless launchPreviewSound is on"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ec46c0f2-9c38-4b9e-901e-ab9ba9671c5a
  modified: 2026-11-14T18:56:53.758Z
---

Dan opens review pages in the Claude app's built-in browser pane beside the chat, not only in full-screen Chrome. On 2026-11-14 (Great Again T VSL round 1, port 9760) he wrote "I can't play the video on the review page. Fix that." The page's shared player only became a side panel at 1500 px or wider; in the pane it was a tall, EMPTY sticky box at the top (no video loaded until a Play button far down the page was clicked), so pressing play did nothing and the box covered most of the pane.

**Why:** the wide-monitor layout was the only one tested (headless Chrome at 1920 px). My interpretation: the fault was layout and an empty player, not a broken file; playback itself worked once a source was set.

**How to apply:** on every review page, (1) load the first or most important video into the shared player at page load (`src` plus poster, `preload="none"`), so the native play button works at once; (2) make the player a fixed side panel from about 760 px up (300 px wide is enough for a vertical video), and only stack it on top below that, capped near a third of the screen height; (3) test at about 800 and 1150 px wide in the in-app pane as well as at 1920 px, with a real play and seek in silent check mode, before sending the link. Related: [[review-page-must-seek]], [[review-page-what-i-decided]].

**Full screen (2026-11-16, Great Again T VSL round 6 page, port 9764):** Dan wrote "The full screen controls on the review page video player aren't working. Fix that." Tested in the pane: the native full screen button on a `<video controls>` does nothing there. No `fullscreenchange` and no `fullscreenerror` fires, and `requestFullscreen()` on a real click also does nothing, so the page cannot detect the failure. Fix that worked: hide the dead button (`controlslist="nofullscreen"`) and add a page-level "Full screen" button that makes the player container `position:fixed; inset:0` over the whole pane (video `height: calc(100vh - about 92px)`, the film switches and the note button in one compact row under it), with Esc, the F key, a double-click on the video and an "Exit full screen (Esc)" label to leave; it also calls `requestFullscreen()` so real full screen happens in browsers that allow it. Test it at 800 and about 1370 px. Every review page with a video needs this; the shared `review_player.js` does not provide it yet (my reading, checked by grep on 2026-11-16).

**Full screen (2026-11-16):** the side pane refuses true full screen. The shared review_player.js now sends the video to VLC
(real full screen, same moment, sound) from the page's "Full screen" button, a double-click, the hover chip or the native icon.
Never rely on in-pane enlargement as "full screen". After changing review_player.js / review_server.py run
`.claude/skills/_shared/review_refresh.py` so every existing page gets it. See VIDEO-RULES "Review pages: Full screen opens the video in VLC".

**No sound in the panel (2026-12-18, RA-44 R3; also R2 on 12-17, misdiagnosed then as an old tab):** Dan: "No sound in the review panel again. Fix that. Fix this going forward." Cause: the Claude desktop app mutes every tab of its built-in browser panel at the app level (Electron `setAudioMuted`) unless the preference `launchPreviewSound` is true in `~/Library/Application Support/Claude/claude_desktop_config.json` → `preferences`. The page cannot see it: the player reports unmuted, volume 1, while nothing is heard. File, page and Mac volume were all fine. Fix: (1) preference set true on the M6; `review_server.py` `ensure_panel_sound()` re-sets it whenever a review is published; the app applies it at its next start; (2) `review_player.js` adds a "No sound? Play in VLC with sound" button on every page opened in the panel (user agent contains `Claude/`). **How to apply:** when Dan reports no sound, check that preference first, never blame the page or an old tab without checking it.
