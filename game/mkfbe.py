"""Flameburst Engine (fbe) Mythic sounds -> dist/anim/sfx/myth/fbe_*.wav
Sonniss rocket shot (from the fsk pull) pitched down + low hit + an engine-rev growl made from the buzz layer; CC0 reload foley.
usage: python -I mkfbe.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'fbe_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
import numpy as np
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
rk = load('sfx_src/fsk/rocket.wav'); ht = load('sfx_src/fsk/hit.wav'); lo = load('sfx_src/obr/lowhit.wav'); bz = load('sfx_src/lsk/buzz.wav')
rev = np.concatenate([pitch(cut(bz, 0.58, 0.95, fo=0.05), f) for f in (0.55, 0.65, 0.78)])
save('boom', mix((pitch(cut(rk, 0.0, 0.7, fo=0.35), 0.85), 1.0), (cut(lo, 0.0, 0.4, fo=0.2), 0.7)))
save('whoosh', pitch(cut(rk, 0.12, 1.4, fi=0.04, fo=0.6), 0.85), 0.8)
save('tail', pitch(cut(rk, 0.5, 3.3, fi=0.1, fo=1.4), 0.85), 0.7)
save('zap', rev, 0.6)
save('impact', cut(ht, 0.0, 2.3, fo=1.0))
save('out', pitch(cut(load('sfx_src/foley/real_handgun_reload.wav'), 0.5, 0.95, fo=0.1), 0.7))
save('load', pitch(cut(load('sfx_src/foley/gunreload1.wav'), 1.08, 1.5, fo=0.12), 0.7))
save('close', pitch(cut(load('sfx_src/mbz/0019_Shotgun_Pump_Action_1.wav'), 0.36, 1.0, fo=0.12), 0.75))
save('equip', mix((rev, 0.6), (cut(load('sfx_src/foley/equipmentclicks.wav'), 0.08, 0.42, fo=0.1), 1.0)), 0.7)
