---
name: All American Greens American flag end screen standard
description: Standing rule (Dan, 2026-12-18): every All American Greens ad across all AIs (long and short formats) ends with the standard waving American flag end screen showing the realistic iPhone playing the destination video or quiz
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-18T18:00:00Z
---

# All American Greens Ad End Screens: Standard American Flag End Screen (Dan, 2026-12-18)

**Rule:** Every All American Greens paid ad across all AIs (Claude, Codex, Gemini) for both long and short formats (16:9 landscape, 9:16 vertical, 1:1 square) must end with our standard waving American flag end screen, built the exact same way as the approved Great Again T ad end screens.

**Dan's exact instruction (2026-12-18, RA-41 Round 2 review):**
> "At the end I want a 10-second end screen with our standard American flag waving in the background. I want the VSL playing in an iPhone frame with the beginning of the video, where the camera pans down and you see the 'Five Most Powerful Detox Superfoods' graphic on the counter. Do the standard end frame the same way as we've done with the other ads for 10 seconds at the end of this... let's make it a rule for our All American Greens ads across all AIs: we always end with our standard American flag waving in the background end screen for long and short formats."

## Exact Reusable Standard and Assets
- **Background flag:** `Media/ad-assets/great-again-t/end-screen/flag-motion.mp4` (starting at `0:21`, horizontally flipped so stars sit on the left, muted grade `eq=brightness=-0.075:contrast=0.79:saturation=0.57,gblur=sigma=2.5` + `motion-grade.png` overlay). Verify against `SHA256SUMS`.
- **16:9 landscape layout:** Match the approved `RA-27/r9-horizontal/build.py` layout (1920x1080 native flag plate, bold white Poppins Bold headline with dark stroke and shadow centered on the left around `x=614`, crisp white downward arrow with dark outline directly under the headline, realistic dark-titanium iPhone mockup on the right at `PHONE=(1250, 84, 1734, 940)` with rounded display aperture `SCREEN=(1276, 134, 1708, 902)`).
- **9:16 vertical layout:** Match the approved `RA-32` Mirrored B vertical layout (`Media/ad-assets/great-again-t/end-screen/gat-quiz-end-screen-9x16.mp4`): bold white Poppins headline above the centered iPhone and white downward arrow below.
- **Phone screen content (VSL ads):** For All American Greens ads inviting viewers to watch the VSL, play the real opening of the finalized All American Greens VSL (`Codex Ad Videos/All American Greens VSL/All American Greens VSL - R12 - FINAL.mp4`) featuring the camera pan down over the 5 numbered covered mystery dishes showing the `"The Five Most Powerful Detox Foods"` graphic on the marble counter (e.g. frames `468..768` / `15.6s..25.6s` for a 10-second hold). For quiz ads, show the actual All American Greens quiz destination inside the iPhone frame.
- **Headline & duration:** Match the bold white CTA headline to the ad's spoken invitation and destination (zero em dashes). Use 10 seconds (300 frames at 29.97 fps) when requested on long ads (or match the ad's approved hold duration), keeping continuous ducked music bed under the end screen with a clean fade-out so audio matches video length with zero dead silence.
- **Scope:** Applies to all new and revised All American Greens ads (long and short formats) going forward. Already-approved/finalized exports stay approved unless Dan asks for a revision.
