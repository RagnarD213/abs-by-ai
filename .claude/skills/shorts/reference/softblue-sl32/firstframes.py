"""first 6 and last 3 frames of every cover as the build reads them: mean luma. A clip that fades from or to black shows here. firstframes.py S..."""
import sys, batch as B, plans as P, numpy as np
for S in sys.argv[1:]:
    for c in P.COVERS[S]:
        n = int(round((c["b"] - c["a"]) * B.FPS))
        s = []
        import subprocess
        for t, k in ((c["t"], 6), (c["t"] + (n - 3) / B.FPS, 3)):
            r = subprocess.run([B.lib.FF, "-nostdin", "-v", "error", "-ss", f"{t:.4f}", "-i", c["src"], "-frames:v", str(k), "-vf", "scale=64:36,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
            s += [round(float(x.mean()), 1) for x in np.frombuffer(r, np.uint8).reshape(-1, 36, 64)]
        bad = min(s) < 0.6 * float(np.median(s)); print(S, c["id"], s, "FADE" if bad else "")
