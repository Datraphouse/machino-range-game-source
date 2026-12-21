"""Sungun (sgn) Mythic sounds -> dist/anim/sfx/myth/sgn_*.wav
Deep solar boom, roaring flare, ember tail; core dims on reload and re-ignites."""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'sgn_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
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
def ratchet(dur, rate=34.0, seed=5):
    rng = np.random.default_rng(seed); n = int(dur * SR); o = np.zeros(n)
    for k in range(int(dur * rate)):
        i = int(k / rate * SR); m = min(n - i, 600)
        if m > 0: o[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / 90) * (0.7 + 0.3 * rng.random())
    return o - lp(o, 0.08)
def nz(d, seed): return np.random.default_rng(seed).standard_normal(int(d * SR))
def moan(d, f=174.0, up=1.0):
    """hollow soul voice: three detuned breathy tones through a slow vibrato, 'oo' formant noise underneath"""
    t = np.arange(int(d * SR)) / SR; o = np.zeros(len(t))
    for m, a, v in ((1.0, 1.0, 4.7), (1.498, .5, 5.3), (2.02, .28, 6.1)):
        o += a * np.sin(2 * np.pi * np.cumsum(f * m * (1 + up * 0.18 * (t / d) + 0.022 * np.sin(2 * np.pi * v * t))) / SR)
    g = nz(d, 61); br = lp(g, 0.09) - lp(g, 0.03); return (o * 0.5 + br / np.abs(br).max() * 0.8) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.8
def inhale(d):                                    # reversed decay: air being pulled back into the cylinder
    t = np.arange(int(d * SR)) / SR; g = nz(d, 62); return (lp(g, 0.3) - lp(g, 0.06)) * np.exp((t - d) * 7) * np.minimum(1, (d - t) / 0.02)
def ping(d, f): t = np.arange(int(d * SR)) / SR; return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * q) for m, a, q in ((1, 1, 14), (2.76, .5, 22), (5.4, .25, 34)))

def crackle(d, dens, seed, q=70):                  # random spark clicks
    rng = np.random.default_rng(seed); n = int(d * SR); o = np.zeros(n)
    for _ in range(int(d * dens)):
        i = int(rng.random() ** 1.4 * n); m = min(n - i, 500); o[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / q) * rng.random()
    return o - lp(o, 0.25)
def whine(d, f0, f1):                              # capacitor charging / dying
    t = np.arange(int(d * SR)) / SR; f = f0 * (f1 / f0) ** (t / d); p = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(p + 1.6 * np.sin(p * 2.01)) + 0.4 * np.sin(p * 3.02)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.6
def snap(d, f0, f1, seed):                         # FM arc snap: pitch dive + buzz at 120 Hz
    t = np.arange(int(d * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-t * 38); p = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(p + 3.0 * np.sin(p * 0.51)) * np.exp(-t * 26) * (0.65 + 0.35 * np.sign(np.sin(2 * np.pi * 120 * t))) + crackle(d, 160, seed) * np.exp(-t * 14) * 0.5
def roar(d, seed, hi=0.22, q=5.0):                 # turbulent fire: band noise breathing at a few Hz over a sub rumble
    t = np.arange(int(d * SR)) / SR; g = nz(d, seed); b = lp(g, hi) - lp(g, 0.015); w = lp(nz(d, seed + 1), 0.0012); w = 0.65 + 0.35 * w / np.abs(w).max()
    return (b / np.abs(b).max() * w + 0.35 * np.sin(2 * np.pi * 52 * t + 2 * w)) * np.exp(-t * q) * np.minimum(1, t / 0.012)
def sunhum(d, f0, f1):                              # warm core chord, fifth + octave, slow beat
    t = np.arange(int(d * SR)) / SR; f = f0 * (f1 / f0) ** (t / d); p = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(p) + .6 * np.sin(p * 1.503) + .35 * np.sin(p * 2.006) + .15 * np.sin(p * 4.01)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7
sn = load('sfx_src/nhk/gun_rifle_sniper_shot_01.wav'); lh = load('sfx_src/obr/lowhit.wav'); st = load('dist/anim/sfx/myth/slj_tail.wav')
ck = load('sfx_src/nhk/gun_semi_auto_rifle_cock_02.wav'); fr = load('sfx_src/foley/gunreload1.wav'); eq = load('sfx_src/foley/equipmentclicks.wav')
save('crack', mix((pitch(cut(sn, 0.0, 0.4, fo=0.2), 0.82), 1.0), (pitch(cut(lh, 0.0, 0.36, fo=0.18), 0.66), 1.0), (roar(0.4, 81, 0.4, 9), 0.4)))
save('flare', mix((roar(0.95, 83), 1.0), (sunhum(0.5, 300, 110), 0.3)), 0.8)
save('tail', mix((pitch(cut(st, 0.0, 1.5, fo=0.8), 0.8), 0.8), (roar(1.6, 85, 0.12, 2.4), 0.45), (crackle(1.4, 22, 86) * np.linspace(1, 0, int(1.4 * SR)), 0.2)), 0.6)
save('core', mix((sunhum(0.8, 98, 196), 1.0), (roar(0.8, 87, 0.15, 2), 0.3)), 0.5)
save('rack', mix((pitch(cut(ck, 0.0, 0.5, fo=0.1), 0.8), 1.0), (ping(0.4, 820), 0.22)))
save('out', mix((pitch(cut(fr, 0.0, 0.45, fo=0.1), 0.88), 1.0), (roar(0.6, 89, 0.5, 5), 0.45), (sunhum(0.6, 220, 70), 0.3)))
save('in', mix((pitch(cut(fr, 1.08, 1.5, fo=0.12), 0.9), 1.0), (roar(0.5, 91, 0.3, 6), 0.45), (sunhum(0.6, 110, 330), 0.35)))
save('equip', mix((cut(eq, 0.08, 0.42, fo=0.1), 1.0), (sunhum(0.9, 110, 220), 0.4), (roar(0.8, 93, 0.12, 3), 0.25)))
