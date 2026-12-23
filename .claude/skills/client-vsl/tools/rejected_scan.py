#!/usr/bin/env python3
"""Find candidate reuses of rejected footage in an entire export, without speaker playback."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

from delivery_gate import fingerprint, load_json, sha256, write_json

BIN = Path(__file__).resolve().parents[4] / "Media/video_edit/bin"
RATE = 2
THRESHOLD = .92


def frames(path, start=0, stop=None):
    duration = float(subprocess.check_output([
        BIN / "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=duration", "-of", "csv=p=0", path], text=True).strip())
    end = duration if stop is None else stop
    if not 0 <= start < end <= duration + .001:
        raise ValueError(f"invalid reference interval for {path}")
    args = [BIN / "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-threads", "2",
            "-ss", str(start), "-i", path, "-t", str(end-start), "-map", "0:v:0",
            "-an", "-vf", f"fps={RATE},scale=96:54:flags=area,format=gray",
            "-pix_fmt", "gray", "-f", "rawvideo", "-"]
    raw = subprocess.check_output(args)
    a = np.frombuffer(raw, np.uint8).reshape(-1, 54, 96)
    if not len(a) or abs(len(a) - RATE * (end-start)) > 1:
        raise ValueError(f"incomplete decode of {path}")
    return a


def unit(a):
    x = a[:, 12:41, 7:89].reshape(len(a), -1).astype("float32")
    x -= x.mean(1, keepdims=True)
    norm = np.linalg.norm(x, axis=1, keepdims=True)
    if not np.any(norm > 1):
        raise ValueError("no usable picture detail")
    return x / np.maximum(norm, 1)


def candidates(film, ref):
    # Ignore lower captions. Include flipped copies and a moderate centre punch-in.
    views = [ref, ref[:, :, ::-1]]
    y = np.rint(np.linspace(4, 49, 54)).astype(int)
    x = np.rint(np.linspace(7, 88, 96)).astype(int)
    cropped = ref[:, y][:, :, x]
    views += [cropped, cropped[:, :, ::-1]]
    refs = np.concatenate([unit(a) for a in views])
    # Direct dot products avoid spurious Accelerate matmul warnings on Apple Silicon.
    scores = np.concatenate([np.einsum("ij,kj->ik", film[i:i+256], refs, optimize=False).max(axis=1)
                             for i in range(0, len(film), 256)])
    if not np.isfinite(scores).all() or scores.max() > 1.001:
        raise ValueError("unreliable similarity score")
    return [round((int(i)+.5)/RATE, 3) for i in np.flatnonzero(scores >= THRESHOLD)]


def scan(video, register):
    digest = sha256(video)
    spec = fingerprint(register)
    refs = load_json(register)
    if not refs:
        raise ValueError("no rejected references supplied")
    film = unit(frames(video))
    results = {}
    for row in refs:
        ref = Path(row["path"])
        if row["id"] in results or sha256(ref) != row["sha256"]:
            raise ValueError("duplicate rejection ID or changed reference")
        results[row["id"]] = candidates(film, frames(ref, row["start"], row["end"]))
    if spec != fingerprint(register) or digest != sha256(video):
        raise ValueError("input changed during scan")
    return {"sha256": digest, "register": spec, "samples": len(film), "fps": RATE,
            "threshold": THRESHOLD, "hits": results,
            "limits": "Candidate search only. Short or transformed shots can escape it. Inspect motion separately."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ["video", "register", "out"]:
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    try:
        if args.out.resolve() in {args.video.resolve(), args.register.resolve()}:
            raise ValueError("use a separate output file")
        report = scan(args.video, args.register)
        write_json(args.out, report)
        print(json.dumps(report["hits"]))
        sys.exit(int(any(report["hits"].values())))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"INCOMPLETE: {exc}", file=sys.stderr)
        sys.exit(2)
