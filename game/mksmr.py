"""Saint Marching (smr) Mythic sounds -> dist/anim/sfx/myth/ddg_*.wav
Dragon sniper: heavy sniper crack + low thump body, void-dragon growl layer (procedural AM noise), long room tail; heavy bolt.
usage: python -I mksmr.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'smr_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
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
def flame(dur, seed=4):
    """fire burst: bandpassed noise whose band sweeps up then settles, with crackle pops"""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n); a = lp(nz, 0.25) - lp(nz, 0.03)
    pops = np.zeros(n); idx = rng.integers(0, n, int(dur * 60)); pops[idx] = rng.uniform(-1, 1, len(idx)); pops = pops - lp(pops, 0.3)
    env = np.minimum(1, t / 0.02) * np.exp(-t * 3.0 / dur)
    return (a / np.abs(a).max() + pops * 0.6) * env
def coil(dur, f0=420.0, f1=1900.0):
    """capacitor coil recharge whine rising after the shot"""
    t = np.arange(int(dur * SR)) / SR; f = f0 + (f1 - f0) * (t / dur) ** 1.6
    ph = 2 * np.pi * np.cumsum(f) / SR; s = np.sin(ph) + 0.35 * np.sin(2 * ph) * np.sin(2 * np.pi * 31 * t)
    return s * np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.12)
def ring(dur, f=1760.0):
    t = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) + 0.3 * np.sin(2 * np.pi * f * 5.4 * t)) * np.exp(-t * 9)
def sizzle(dur, seed=11):
    """hot-metal sizzle: highpassed crackly noise with random micro-bursts, slow decay"""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n); hp = nz - lp(nz, 0.35)
    gate = (lp(rng.standard_normal(n), 0.002) > 0.0) * 0.7 + 0.3
    return hp * gate * np.minimum(1, t / 0.01) * np.exp(-t * 2.4 / dur)
def twang(dur, f0=150.0):
    """bowstring release: plucked string (decaying harmonics with slight pitch drop) + thwack"""
    t = np.arange(int(dur * SR)) / SR; f = f0 * (1 + 0.15 * np.exp(-t * 30))
    ph = 2 * np.pi * np.cumsum(f) / SR; s = sum(np.sin(k * ph) / k ** 1.2 * np.exp(-t * (6 + 3 * k)) for k in range(1, 9))
    return s * np.minimum(1, t / 0.002)
def ratchet(dur, rate=34.0, seed=5):
    rng = np.random.default_rng(seed); n = int(dur * SR); o = np.zeros(n)
    for k in range(int(dur * rate)):
        i = int(k / rate * SR); m = min(n - i, 600)
        if m > 0: o[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / 90) * (0.7 + 0.3 * rng.random())
    return o - lp(o, 0.08)
def hum(dur, f=110.0):
    t = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2.01 * f * t) + 0.2 * np.sin(2 * np.pi * 3.02 * f * t)) * np.minimum(1, t / 0.05) * np.exp(-t * 2.5 / dur)
sn = load('sfx_src/nhk/gun_rifle_sniper_shot_01.wav'); lh = load('sfx_src/obr/lowhit.wav'); st = load('dist/anim/sfx/myth/slj_tail.wav')
save('crack', mix((pitch(cut(sn, 0.0, 0.45, fo=0.18), 0.82), 0.9), (pitch(cut(lh, 0.0, 0.35, fo=0.15), 0.85), 0.8), (twang(0.4), 0.35)))
save('twang', twang(0.6), 0.7)
save('tail', mix((pitch(cut(st, 0.0, 1.6, fo=0.8), 0.95), 0.8), (hum(1.4), 0.3)), 0.6)
save('gear', ratchet(0.45), 0.55)
save('rack', mix((pitch(cut(load('sfx_src/nhk/gun_semi_auto_rifle_cock_02.wav'), 0.0, 0.5, fo=0.1), 0.9), 1.0), (ratchet(0.3, 40, 6), 0.3)))
save('out', mix((cut(load('sfx_src/foley/gunreload1.wav'), 0.0, 0.45, fo=0.1), 1.0), (ratchet(0.35, 28, 7), 0.35)))
save('in', mix((cut(load('sfx_src/foley/gunreload1.wav'), 1.08, 1.5, fo=0.12), 1.0), (twang(0.35, 190), 0.25)))
save('equip', mix((cut(load('sfx_src/foley/equipmentclicks.wav'), 0.08, 0.42, fo=0.1), 1.0), (hum(0.7, 130), 0.35), (ratchet(0.4, 30, 8), 0.3)))
