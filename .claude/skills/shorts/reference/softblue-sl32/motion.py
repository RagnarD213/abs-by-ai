"""rep motion of every real exercise cover: optical-flow speed per 0.1 s inside the crop, whole source, so a window can be put on a moving stretch.
motion.py ID... prints speed (px/frame at 320 wide, 90th percentile) every 0.25 s; motion.py covers S prints min/median speed inside each planned window"""
import sys, subprocess, numpy as np, cv2, plans as P, batch as B, glob
def speeds(src, a, d, crop=None):
    vf = "fps=10," + (crop + "," if crop else "") + "scale=320:-2,format=gray"
    h = subprocess.run([B.lib.FF, "-nostdin", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src, "-vf", vf, "-f", "image2pipe", "-c:v", "pgm", "-"], capture_output=True).stdout
    fr = []; i = 0
    while i < len(h):
        p = h[i:i + 20].split(b"\n", 3); w, hh = map(int, p[1].split()); off = len(p[0]) + len(p[1]) + len(p[2]) + 3; fr.append(np.frombuffer(h[i + off:i + off + w * hh], np.uint8).reshape(hh, w)); i += off + w * hh
    out = []
    for x, y in zip(fr, fr[1:]):
        f = cv2.calcOpticalFlowFarneback(x, y, None, .5, 3, 15, 3, 5, 1.2, 0); f = f - np.median(f.reshape(-1, 2), 0); out.append(float(np.percentile(np.hypot(f[..., 0], f[..., 1]), 95)))
    return out
def crop_of(c, sz=(3840, 2160)):
    if c.get("fit") == "span": a, b = c["span"]; return f"crop=iw*{b - a:.4f}:ih:iw*{a:.4f}:0"
    return f"crop=ih*{1080 / 1610:.4f}:ih:(iw-ih*{1080 / 1610:.4f})*{c.get('fx', .5)}:0"
if sys.argv[1] == "covers":
    for S in sys.argv[2:]:
        for c in P.COVERS[S]:
            s = speeds(c["src"], c["t"], c["b"] - c["a"], crop_of(c)); print(S, c["id"], c["src"].split("/")[-1][:5], f"t{c['t']} d{c['b'] - c['a']:.2f}", " ".join(f"{v:.1f}" for v in s), flush=True)
else:
    for i in sys.argv[1:]:
        s = speeds(P.f(i), 0, 40); print(i, " ".join(f"{k / 10:.1f}:{np.mean(s[k:k + 5]):.1f}" for k in range(0, len(s), 5)), flush=True)
