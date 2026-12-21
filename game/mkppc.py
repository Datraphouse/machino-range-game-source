"""Popcorn Popper (ppc) Mythic sounds -> dist/anim/sfx/myth/fsk_*.wav
Airborne Sound cork pop + SoundMorph steampunk launcher thump (shot), 3maze popcorn bag (drum spin), SoundMorph grenade hit (impact); local foley.
usage: python -I mkppc.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'ppc_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
ck = load('sfx_src/ppc/cork.wav'); rk = load('sfx_src/fsk/rocket.wav'); cn = load('sfx_src/ppc/corn.wav'); ht = load('sfx_src/fsk/hit.wav')
import numpy as np
e = np.abs(ck); on = int(np.argmax(e > 0.3 * e.max()))
save('boom', mix((cut(ck, on / SR - 0.005, on / SR + 0.4, fo=0.25), 1.0), (pitch(cut(rk, 0.0, 0.5, fo=0.3), 1.35), 0.55)))
save('whoosh', pitch(cut(rk, 0.12, 0.9, fi=0.03, fo=0.4), 1.3), 0.5)
save('tail', cut(rk, 0.6, 2.4, fi=0.1, fo=1.0), 0.5)
save('zap', cut(cn, 0.0, 0.45, fo=0.15), 0.8)
save('impact', cut(ht, 0.0, 2.0, fo=0.9))
save('out', pitch(cut(load('sfx_src/foley/real_handgun_reload.wav'), 0.5, 0.95, fo=0.1), 0.85))
save('load', mix((cut(cn, 0.3, 0.8, fo=0.2), 0.7), (pitch(cut(load('sfx_src/foley/gunreload1.wav'), 1.08, 1.5, fo=0.12), 0.85), 1.0)))
save('close', pitch(cut(load('sfx_src/nhk/gun_semi_auto_rifle_cock_02.wav'), 0.0, 0.6, fo=0.08), 0.9))
save('equip', mix((pitch(cut(load('sfx_src/foley/equipmentclicks.wav'), 0.08, 0.42, fo=0.1), 0.9), 1.0), (cut(cn, 0.5, 0.9, fo=0.2), 0.5)))
