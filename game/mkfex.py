"""Fined Explosives (fex) Mythic sounds -> dist/anim/sfx/myth/bdx_*.wav
Dark rocket shot (fsk pull pitched to 0.72) + low hit + a reversed low arc-buzz wail; CC0 reload foley.
usage: python -I mkxrr.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'fex_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
import numpy as np
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
lo = load('sfx_src/obr/lowhit.wav'); ht = load('sfx_src/fsk/hit.wav')
def thoomp(seed):                                       # grenade launch: low sine drop + short noise puff + click
    rng = np.random.default_rng(seed); n = int(0.5 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (95 * t - 60 * t * t)) * np.exp(-t * 9)
    puff = rng.standard_normal(n) * np.exp(-t * 28) * 0.5; clk = np.zeros(n); clk[:120] = rng.standard_normal(120) * np.exp(-np.arange(120) / 25)
    return body + puff + clk * 0.8
def ratchet(n_clk, gap, seed):                          # drum index clicks
    rng = np.random.default_rng(seed); x = np.zeros(int((n_clk * gap + 0.1) * SR))
    for k in range(n_clk):
        p = int(k * gap * SR); L = 500; t = np.arange(L) / SR
        x[p:p + L] += np.sin(2 * np.pi * rng.uniform(1800, 2400) * t) * np.exp(-t * 160) + 0.5 * rng.standard_normal(L) * np.exp(-t * 300)
    return x
save('boom', mix((thoomp(3), 1.0), (cut(lo, 0.0, 0.3, fo=0.15), 0.6)))
save('tail', pitch(cut(lo, 0.05, 1.6, fi=0.05, fo=0.8), 0.8), 0.5)
save('index', ratchet(1, 0.1, 9), 0.6)
save('impact', cut(ht, 0.0, 2.2, fo=0.9))
save('out', ratchet(6, 0.07, 4), 0.7)
save('load', cut(load('sfx_src/foley/gunreload1.wav'), 1.08, 1.5, fo=0.12))
save('close', cut(load('sfx_src/mbz/0019_Shotgun_Pump_Action_1.wav'), 0.36, 1.0, fo=0.12))
save('equip', mix((ratchet(3, 0.09, 7), 0.8), (cut(load('sfx_src/foley/equipmentclicks.wav'), 0.08, 0.42, fo=0.1), 0.6)), 0.7)
