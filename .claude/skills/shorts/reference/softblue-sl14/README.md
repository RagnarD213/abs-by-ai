# SL-14: Shorts from Zeeshan's finished 1080p film (Round 1, 2026-12-22)

Working copy of the SL-14 build (Soft Blue Light, from an editor's master, his sound untouched). Paths inside point to the job folder; change them first.
`all.sh S N` renders, judges and gates one Short. `xr.sh S` runs the independent review of the exact file.

Learned here:
- **Clips must move from first frame to last.** Reviewers fail a setup pause, a lockout hold or a man resting on a machine. When the active part is too short, `ffmpeg reverse` joins the rep up and down into one continuous rep (deadlift, squat).
- **Shortening a cover can expose the editor's lower third.** Its fade starts before it is readable, so measure the master's lower-third area before moving a cover's start.
- **A different trim of the same stock clip still counts as a repeat.**
- **Black-and-white-looking stock** reads as ungraded beside Dan whether bright or grey. `squat_grade.py` holds the windows just under white and warms only the midtones.
- **The picture judge can call slow movement "frozen".** `freeze.py` measures it. Re-judge only that batch with the measurement (`judge2.py`) and keep the first report.
- **Run the independent review with nothing else of the job running:** it lends the edit slot. `editcap.py clean` ends production for the round, so make every render, poster and phone copy before it.
- **"Catalog changed" in the last gate** means another session updated the clip library: rerun `final.sh S`.
- **Lock errors:** a busy slot file can lose a finished review; rerunning keeps the Opus half.
