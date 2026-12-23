# SL-32 recipe: three 9:16 Shorts from native portrait rolls (First Time At The Gym, RO-37), delivered 2026-12-23

Adapted from `softblue-sl36`. `plans.py` holds all the data; `batch.py` builds (words, plan, track, cues, gfx, proof, part, join). Run every step through `drive.sh STEPS.sh`: it checks the edit slot first.

What cost renders here, so the next build avoids it:
- **Open on a moving clip from 0:00** (Dan, 2026-12-22). Plan it before the first render.
- **Measure the reps.** `motion.py covers S` prints movement inside each planned clip window. A run of low numbers is a pause or setup, and both reviewers fail it. Also look at the hands: grabbing handles or releasing a safety stop reads as setup.
- **Check clip edges.** `firstframes.py S` finds stock clips that fade in from black. Rerun it after any change to a clip's start time.
- **Look at AI clips again in the 9:16 crop.** A clip approved in 16:9 can lose an object at the crop edge.
- **The frame judge misreads small tiles.** `judge.py` also gives it full-size crops of every bar and the head room of every shot; false findings stopped after that.
- **`capcheck.py`** fails captions that cross a sentence or flash, and bars that cross a cut. After editing `plans.TEXT`, rerun `batch.py words S`.
- **A running `xreview` lends the edit slot out.** Start it only when all rendering is done. Afterwards: `editcap.py corrections JOB ATTEMPT` (the attempt id is in the xreview log).
- **AI clips need a library ID** or the final gate blocks. File new ones with `clip_library.py add` on the **M2**; the M6 catalog is an old mirror and hands out IDs that are already taken.
- `steady.py` removes AI texture shimmer (from SL-14). `synccheck.py ROLL` proves the portrait roll matches the film's voice.
