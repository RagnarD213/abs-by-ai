"""SL-32 picture base: the RO-37 talking shots rebuilt from the native portrait rolls on the FILM clock.
parent_map.json is the parent's own shot table (r2.shots2(), 14197 frames = the approved R4 master). Film frame f of a shot shows
roll frame round(src0 * FPS) + (f - out_f0). Same decode and grade F as the approved film (round1/recipe/frames.py), no keying.
  vbase.py list                 the chunks the three Shorts need
  vbase.py make K               build chunk K (bounded: at most 120 frames), verify its frame count, then rename into place"""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W = "/Volumes/SSK SSD/_edit_work/SL-32"
FF = "/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"
FPS = 30000 / 1001; CW, CH = 1440, 2560; STEP = 120
GRADE = "eq=contrast=1.25:gamma=1.14:brightness=0.003:saturation=1.75"      # parent grade F, Deep And Vivid
M = json.load(open(f"{W}/src/parent_map.json"))
def _runs():
    out = []
    for s in M["shots"]:
        k0 = int(round(s["src0"] * FPS)); r = dict(roll=s["roll"], f0=s["out_f0"], f1=s["out_f1"], k0=k0)
        p = out[-1] if out else None
        # same take, running on (the parent only changed its zoom). src0 is rounded, so allow one frame and keep the run's own count
        if p and p["roll"] == r["roll"] and abs(p["k0"] + (r["f0"] - p["f0"]) - k0) <= 1: p["f1"] = r["f1"]
        else: out.append(r)
    return out
RUNS = _runs()
def need():
    import plans as P
    return [(int(np.floor(a * FPS)) - 1, int(np.ceil(b * FPS)) + 2) for S in P.SEG for a, b in P.SEG[S]]
def chunks():
    out = []
    for a, b in need():
        for r in RUNS:
            x, y = max(a, r["f0"], 0), min(b, r["f1"])
            while x < y: e = min(x + STEP, y); out.append(dict(roll=r["roll"], f0=x, f1=e, k0=r["k0"] + x - r["f0"])); x = e
    return out
def path(c): return f"{W}/round1/vbase/{c['f0']:06d}_{c['f1']:06d}.mp4"
def make(c):
    p = path(c); os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.exists(p): return "have"
    n = c["f1"] - c["f0"]; t = p[:-4] + ".part.mp4"
    subprocess.run([FF, "-nostdin", "-v", "error", "-y", "-ss", f"{(c['k0'] - 0.5) / FPS:.6f}", "-i", f"{W}/src/{c['roll']}.MP4", "-frames:v", str(n), "-an",
        "-vf", f"scale=in_color_matrix=bt709:in_range=tv:out_color_matrix=bt709:out_range=tv,scale={CW}:{CH}:flags=lanczos,{GRADE},format=yuv420p",
        "-fps_mode", "passthrough", "-c:v", "libx264", "-preset", "fast", "-crf", "10", "-g", "30", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", t], check=True)
    got = int(subprocess.check_output([FF.replace("ffmpeg", "ffprobe"), "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", t]).decode().strip().strip(","))
    assert got == n, (p, got, n); os.replace(t, p); return "made"
class ChunkSeq:
    """get(film frame) -> RGB columns [x0, x1) of the graded portrait picture."""
    def __init__(self, x0=0, x1=CW): self.x0, self.x1 = x0, x1; self.cs = chunks(); self.p = None; self.c = None; self.n = None; self.last = None
    def close(self):
        if self.p: self.p.kill(); self.p.stdout.close(); self.p.wait(); self.p = None
    def get(self, n):
        if self.last is not None and self.n is not None and n == self.n - 1: return self.last
        if self.p is None or not (self.c["f0"] <= n < self.c["f1"]) or n < self.n or n > self.n + 60:
            self.close(); self.c = next(c for c in self.cs if c["f0"] <= n < c["f1"])
            self.p = subprocess.Popen([FF, "-nostdin", "-v", "error", "-ss", f"{max(0, n - self.c['f0'] - 0.5) / FPS:.6f}", "-i", path(self.c), "-fps_mode", "passthrough", "-vf",
                f"crop={self.x1 - self.x0}:{CH}:{self.x0}:0,scale=in_color_matrix=bt709:in_range=tv,format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); self.n = n
        w = self.x1 - self.x0; size = w * CH * 3
        while True:
            b = self.p.stdout.read(size); assert len(b) == size, ("chunk ended early", path(self.c), n)
            self.n += 1
            if self.n - 1 == n: self.last = np.frombuffer(b, np.uint8).reshape(CH, w, 3); return self.last
if __name__ == "__main__":
    cs = chunks()
    if sys.argv[1] == "list": print(len(cs), "chunks", sum(c["f1"] - c["f0"] for c in cs), "frames;", sum(os.path.exists(path(c)) for c in cs), "built"); [print(i, c) for i, c in enumerate(cs)]
    else:                                              # make K..  several chunks in one bounded step; each is saved on its own, and none starts after 45 s
        import time; t0 = time.time()
        for k in sys.argv[2:]:
            if time.time() - t0 > 45: print("time budget reached before", k); sys.exit(4)
            print(k, make(cs[int(k)]), f"{time.time() - t0:.0f}s", flush=True)
