"""camera audio of each roll run vs the film's voice: lag in ms (0 = the picture map is right)."""
import vbase, plans as P, subprocess, numpy as np, sys
def pcm(p, t, d, extra=()):
    b = subprocess.run([vbase.FF, "-nostdin", "-v", "error", "-ss", f"{t:.5f}", "-t", f"{d:.3f}", "-i", p, *extra, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(b, "<i2").astype(float)
F = vbase.FPS
for r in vbase.RUNS:
    for a, b in vbase.need():
        x, y = max(a, r["f0"], 0), min(b, r["f1"])
        if y - x < 45 or r["roll"] not in sys.argv[1:]: continue
        d = min((y - x) / F, 12); t = (r["k0"] + x - r["f0"]) / F
        v = pcm(f"{vbase.W}/src/voice_A_r4.wav", x / F, d); c = pcm(f"{vbase.W}/src/{r['roll']}.MP4", max(0, t - .25), d + .5, ("-af", "pan=mono|c0=c0"))
        n = len(v); C = np.fft.irfft(np.fft.rfft(c, 2**18) * np.conj(np.fft.rfft(v, 2**18)))[:len(c) - n + 1] if len(c) > n else np.array([0.])
        e = np.sqrt(np.convolve(c**2, np.ones(n), "valid")[:len(C)] * (v**2).sum()); q = np.abs(C) / (e + 1e-9); k = int(q.argmax())
        print(r["roll"], f"film {x/F:7.2f}s len {d:5.1f}  lag {1000*(k/8000-min(.25,t)):+6.1f} ms  corr {q[k]:.2f}")
