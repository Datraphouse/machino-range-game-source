"""Plunderers Treasure (plt) Mythic sounds -> dist/anim/sfx/myth/plt_*.wav"""
import os, wave, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 44100
OUT = os.path.join(H, 'dist', 'anim', 'sfx', 'myth')

def load(p):
    w = wave.open(os.path.join(H, p)); n = w.getnframes(); sr = w.getframerate(); ch = w.getnchannels(); sw = w.getsampwidth(); raw = w.readframes(n)
    if sw == 3:
        b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.int32); a = b[:, 0] | (b[:, 1] << 8) | (b[:, 2] << 16); a = np.where(a >= 1 << 23, a - (1 << 24), a) / float(1 << 23)
    elif sw == 2: a = np.frombuffer(raw, np.int16) / 32768.0
    else: a = np.frombuffer(raw, np.uint8) / 128.0 - 1
    a = a.reshape(-1, ch).mean(1)
    if sr != SR: t = np.arange(0, len(a) / sr, 1 / SR); a = np.interp(t, np.arange(len(a)) / sr, a)
    return a

def cut(a, t0, t1, fi=0.002, fo=0.05):
    s = a[int(t0 * SR):int(t1 * SR)].copy(); n = len(s); k = max(1, int(fi * SR)); s[:k] *= np.linspace(0, 1, k); k = int(fo * SR); s[n - k:] *= np.linspace(1, 0, k) ** 2; return s

def save(name, s, peak=0.92):
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'plt_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
def lp(a, k):                                                          # one-pole lowpass, k in (0, 1]
    o = np.empty_like(a); y = 0.0
    for i, x in enumerate(a): y += k * (x - y); o[i] = y
    return o
def growl(dur, f0=58.0, am=26.0, seed=7):
    """void-dragon growl: lowpassed noise through a ragged AM throat + a falling sub tone"""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    nz = lp(rng.standard_normal(n), 0.06); nz = nz - lp(nz, 0.004)
    rag = 0.55 + 0.45 * np.sin(2 * np.pi * am * t + 2.0 * np.sin(2 * np.pi * 3.1 * t))
    sub = np.sin(2 * np.pi * np.cumsum(f0 * (1.0 - 0.35 * t / dur)) / SR)
    env = np.minimum(1, t / 0.06) * np.exp(-t * 2.2 / dur) * (1 - t / dur) ** 0.6
    return (nz / np.abs(nz).max() * rag * 0.8 + sub * 0.5) * env
def screech(dur, f0=1900.0, f1=900.0, seed=3):
    """crow caw: FM-buzzed falling tone with a raspy noise layer"""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / dur) ** 0.6; ph = 2 * np.pi * np.cumsum(f) / SR
    car = np.sin(ph + 2.4 * np.sin(ph * 0.5)); rasp = lp(rng.standard_normal(n), 0.3) * 0.35
    env = np.minimum(1, t / 0.02) * (1 - t / dur) ** 1.5
    return (car + rasp) * env
def fmzap(dur, f0, f1, idx, seed):
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph + idx * np.sin(ph * 2.71)) + 0.25 * rng.standard_normal(n)
    return x * np.minimum(1, t / 0.002) * np.exp(-t / (dur * 0.35))
def crackle(dur, seed, rate=180):
    rng = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n)
    for _ in range(int(dur * rate)):
        p = rng.integers(0, n - 200); L = rng.integers(20, 160); x[p:p + L] += rng.standard_normal(L) * rng.uniform(0.3, 1.0)
    t = np.arange(n) / SR; return (x - lp(x, 0.3)) * (1 - t / dur) ** 1.6
fr = load('sfx_src/foley/gunreload1.wav'); ar = load('sfx_src/foley/assaultriflereload1_0.wav'); ck = load('sfx_src/foley/equipmentclicks.wav')
def noise(dur, seed, k=0.6, dec=0.05):
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); x = x - lp(x, 0.02)
    return lp(x, k) * np.minimum(1, t / 0.0015) * np.exp(-t / dec)
def thump(dur, f0, f1, seed):
    n = int(dur * SR); t = np.arange(n) / SR; f = f0 * (f1 / f0) ** (t / dur); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (dur * 0.3))
def coins(dur, seed, k=9):
    # gold coin jingle: short inharmonic metallic pings scattered in time
    rng = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n)
    for _ in range(k):
        p = rng.integers(0, int(n * 0.7)); f = rng.uniform(2400, 5200); L = int(0.25 * SR); t = np.arange(L) / SR
        ping = sum(np.sin(2 * np.pi * f * r * t) * g for r, g in ((1, 1), (2.76, 0.5), (5.4, 0.25))) * np.exp(-t / rng.uniform(0.04, 0.1))
        L = min(L, n - p); x[p:p + L] += ping[:L] * rng.uniform(0.4, 1.0)
    return x
save('crack', mix((noise(0.18, 101, 0.7, 0.03), 1.0), (thump(0.16, 180, 60, 102), 0.8), (coins(0.2, 103, 2), 0.18)))
save('tail', mix((noise(0.8, 104, 0.06, 0.25), 0.8), (thump(0.5, 70, 40, 105), 0.3)), 0.55)
save('zap', mix((coins(0.3, 106, 3), 0.6), (noise(0.1, 107, 0.9, 0.02), 0.3)), 0.5)
save('out', mix((cut(fr, 0.0, 0.45, fo=0.1), 1.0), (coins(0.4, 108, 5), 0.35)))
save('in', mix((cut(fr, 1.08, 1.5, fo=0.12), 1.0), (coins(0.35, 109, 4), 0.3)))
save('rack', mix((cut(ar, 0.0, 0.6, fo=0.15), 1.0), (coins(0.5, 110, 4), 0.25)))
save('equip', mix((coins(0.9, 111, 12), 0.7), (cut(ck, 0.0, 0.5, fo=0.15), 0.6)))
