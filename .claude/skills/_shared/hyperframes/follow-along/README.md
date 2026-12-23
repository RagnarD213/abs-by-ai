# follow-along (SL-24, 2026-12-22): NOT yet approved by Dan as a template

Coaching layer for a music-only exercise Short, 1080 x 1920. A glass card with a live rep counter and one form fix at a time, plus marks that follow the body, a real right-versus-wrong inset (optionally blown up to nearly full picture in a pause between reps) and a recap on the last rep.

- `follow-along.template.htm`: the overlay. Config comes from `cfg()` in the plan file: rep start, top and end times, cues, and every joint position per frame. Cue kinds: `elbow`, `squeeze`, `straight`, `swing`, `delts`, `bend`, `slow`, `recap`. Render it twice, once with `mask` true for the glass blur.
- `example-sl24-plan.py`, `example-sl24-render.py`: the first two films (9 curls, 6 side laterals). Copy and change; the paths point at the SL-24 job folder.
- Joint positions: Apple Vision body pose on every native frame, smoothed.

Rules that bit:
- Check the inset against the wrist track plus the dumbbell's reach over its whole time on screen. A few stills missed it hiding a weight as the arm passed.
- End a path arrow when the hands arrive. Left up, it floats in the air.
- The layout checker compares Poppins line boxes, not letters. Measure the letter gaps, fix them to 8 px or more, then mark only the stacked lines with `data-layout-allow-overlap`.
- Read the hands on the camera original before choosing a cue. SL-24 first taught "Twist Your Wrist", but his palms already faced up at the bottom of every curl. Both reviewers caught it; "Squeeze Hard At The Top" fits the hold the film shows.
- Change the rep number at the first visible lift, not at mid-lift.
- "Lead With Your Elbows" came out of the laterals for the same reason: his hands finish above his elbows. "Slight Bend In Your Elbows" measured true on all six reps (157 to 167 degrees).
- A wrong-way clip from a darker roll needs its own grade. Near the top of the frame, continue the plain roof from a frame where his head is low; mirror only plain texture, never trees.
- "Right" leaves with the last "Wrong" clip. Left up alone it means nothing.
- Blow the wrong-way clip up only once the weights are down, with 2 or 3 frame fades.
- Start the song on a beat between sung words and end after a phrase (`SONG` in the plan). Copying the parent film's song position started one Short in the middle of a word.
- Measure the delivered file's loudness itself. The verbatim audio gate compares the film with its own mix, so a mix that was never levelled passes. A sound run cut short left one 3.3 dB too loud; `example-sl24-sound.py` now writes to a part file and refuses anything off -14 LUFS.
- A vocal separator (torchaudio `HDEMUCS_HIGH_MUSDB_PLUS`, local, free) shows exactly where the singing starts and stops.
