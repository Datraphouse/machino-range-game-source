"""Fireworks (fwk) Mythic sounds -> dist/anim/sfx/myth/bdx_*.wav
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'ltl_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
import numpy as np
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
rk = load('sfx_src/fsk/rocket.wav'); ht = load('sfx_src/fsk/hit.wav')
def whistle(dur, seed):                                  # rising firework whistle
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    f = 1400 + 1800 * t / dur; ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.1) * 0.6 + rng.standard_normal(n) * 0.08
def crackle(dur, seed, rate=60):                         # sparkler crackle: dense random pops decaying
    rng = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n)
    for k in range(int(dur * rate)):
        p = int(rng.uniform(0, dur) * SR); L = 300
        if p < n - L: t = np.arange(L) / SR; x[p:p + L] += rng.standard_normal(L) * np.exp(-t * 600) * np.exp(-p / n * 2.5)
    return x
fi = load('sfx_src/mbz/0003_Shotgun_Fire_3.wav'); pu = load('sfx_src/mbz/0019_Shotgun_Pump_Action_1.wav')
save('boom', mix((pitch(cut(fi, 0.44, 0.9, fo=0.12), 0.95), 1.0), (whistle(0.4, 2), 0.35), (crackle(0.5, 21, 90), 0.4)))
save('rack', cut(pu, 0.0, 0.75, fo=0.1))
save('whoosh', whistle(0.9, 5), 0.5)
save('tail', crackle(1.4, 3), 0.6)
save('impact', mix((cut(ht, 0.0, 1.2, fo=0.5), 1.0), (crackle(2.0, 8, 120), 0.8)))
save('out', cut(load('sfx_src/foley/real_handgun_reload.wav'), 0.5, 0.95, fo=0.1))
save('load', cut(load('sfx_src/foley/gunreload1.wav'), 1.08, 1.5, fo=0.12))
save('close', cut(load('sfx_src/mbz/0019_Shotgun_Pump_Action_1.wav'), 0.36, 1.0, fo=0.12))
save('equip', mix((crackle(0.5, 11, 40), 0.7), (cut(load('sfx_src/foley/equipmentclicks.wav'), 0.08, 0.42, fo=0.1), 0.8)), 0.7)
