#!/usr/bin/env python3
"""Two back-to-back cards as ONE continuous plate.

  python3 plate_join.py --hf B/hf --first card_ai_phone_3776 --second card_ai_phone_b_3836 --n1 60 [--square]

Each card beat gets its own media-card plate, so where two cards of one shot (or of one phone demo) sit back to back the
card dressing restarts on the join: the accent line snaps back, the blue field resets, and a phone card's "AbsByAI.com"
heading fades out and in again (Ad 6: 2:08.0 and 4:21.0, judges on both the vertical and the square). This renders the
FIRST card's plate for the length of both, then splits it at frame --n1 into the two plate files the build already
names. The second card takes the first card's hole; both clips must be the same shape (see the note at the end). Run after the graphics
stage (it overwrites two .mov files; the .sha stamps are left, so a later graphics stage keeps them unless a config
changes)."""
import argparse, json, os, pathlib, subprocess, sys
REPO = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO / ".claude/skills/_shared/hyperframes"))
FF = str(REPO / "Media/video_edit/bin/ffmpeg"); FP = FF.replace("ffmpeg", "ffprobe")
FPS = 30000 / 1001


def nframes(p):
    return int(subprocess.run([FP, "-v", "error", "-select_streams", "v", "-count_frames", "-show_entries", "stream=nb_read_frames",
                               "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hf", required=True); ap.add_argument("--first", required=True); ap.add_argument("--second", required=True)
    ap.add_argument("--n1", type=int, required=True); ap.add_argument("--n2", type=int); ap.add_argument("--square", action="store_true")
    ap.add_argument("--plates", help="plates.json to update (default <hf>/plates.json, or <hf>/../plates.json for a square)")
    a = ap.parse_args()
    hf = pathlib.Path(a.hf)
    if a.square:
        import square as M
    else:
        import vertical as M
    c1 = json.load(open(hf / "configs" / f"{a.first}.json"))[0]; c2 = json.load(open(hf / "configs" / f"{a.second}.json"))[0]
    m1, m2 = hf / "renders" / f"{a.first}.mov", hf / "renders" / f"{a.second}.mov"
    n2 = a.n2 or nframes(m2); tail = nframes(m1) - a.n1                       # a square plate carries 0.2 s past its beat
    cfg = dict(c1, id=f"{a.first}_joined", dur=round((a.n1 + n2 + 3) / FPS, 3))
    tpl = pathlib.Path(M.__file__).resolve().parent / "media-card" / "media-card.template.htm"
    movs = (M.SQ if a.square else M).build([(tpl, cfg, ())], hf, render=True, force=True)
    long_ = movs[cfg["id"]]; nl = nframes(long_)
    assert nl >= a.n1 + n2, (nl, a.n1, n2)
    # first half: a stream copy from the start. Second half: decoded and re-encoded by frame index (a copy with -ss
    # carries one packet before the seek point and comes out one frame short; ProRes 4444 12-bit loses nothing visible)
    for dst, args in ((m1, ["-i", str(long_), "-frames:v", str(a.n1 + tail), "-c", "copy"]),
                      (m2, ["-i", str(long_), "-vf", f"trim=start_frame={a.n1}:end_frame={a.n1 + n2},setpts=PTS-STARTPTS",
                            "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p12le", "-r", "30000/1001"])):
        tmp = str(dst) + ".tmp.mov"
        subprocess.run([FF, "-v", "error", "-y"] + args + [tmp], check=True)
        os.replace(tmp, dst); print(dst.name, nframes(dst), "frames")
    assert nframes(m2) == n2, (nframes(m2), n2)
    # prove the split on the pixels: the second file's first frame is the long plate's frame n1
    def fr(p, k):
        import numpy as np
        raw = subprocess.run([FF, "-v", "error", "-i", str(p), "-vf", f"select='eq(n,{k})',scale=270:-2,format=gray", "-frames:v", "1",
                              "-f", "rawvideo", "-"], capture_output=True).stdout
        return np.frombuffer(raw, np.uint8).astype(float)
    d = abs(fr(m2, 0) - fr(long_, a.n1)).mean(); d_prev = abs(fr(m2, 0) - fr(long_, a.n1 - 1)).mean()
    assert d < 0.3 and (d_prev > d or d_prev < 0.05), (d, d_prev)
    print(f"split proven: second[0] vs long[{a.n1}] diff {d:.3f} (vs long[{a.n1 - 1}] {d_prev:.3f})")
    # the second card takes the first card's hole, so both clips are covered into ONE frame at ONE scale. That is only
    # right when the two clips are the same shape. Two lifts of one phone cut from the master with different boxes are
    # not: at one card height the phone in the second is a different size and steps on the join frame (Ad 6 4:21: boxes
    # 4 px apart, phone 0.83 % smaller). Crop the second lift to the first lift's master box first (template-match each
    # lift's first frame in the master to read its box), then join.
    pj = pathlib.Path(a.plates) if a.plates else (hf.parent / "plates.json" if a.square else hf / "plates.json")
    P = json.load(open(pj)); h1 = None
    for v in P.values():
        if v.get("mov", "").endswith(f"/{a.first}.mov"): h1 = v["hole"]
    for v in P.values():
        if v.get("mov", "").endswith(f"/{a.second}.mov") and h1 and v["hole"] != h1:
            print("hole", v["hole"], "->", h1, " ⚠ the two clips are different shapes: crop the second lift to the first's master box")
            v["hole"] = h1
    json.dump(P, open(pj, "w"), indent=1)

if __name__ == "__main__":
    main()
