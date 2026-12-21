"""The Olden Days (old) Mythic sounds -> dist/anim/sfx/myth/old_*.wav
Sonniss GDC 2020 M1919 single report (pitched) + local zap layer for the glow cells, MG42 cover + CC0 rifle reload foley.
usage: python -I mkold.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'old_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
import numpy as np
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
mg = load('sfx_src/vld/m1919_burst.wav'); cv = load('sfx_src/vld/mg42_cover.wav'); rl = load('sfx_src/foley/assaultriflereload1_0.wav'); zp = load('sfx_src/lsk/zap.wav')
save('crack', mix((pitch(cut(mg, 0.0, 0.16, fo=0.05), 0.9), 1.0), (cut(zp, 0.0, 0.18, fo=0.1), 0.25)))
save('tail', pitch(cut(mg, 25.93, 27.4, fi=0.02, fo=0.7), 0.92), 0.75)
n = len(rl) / SR
save('out', cut(rl, 0.0, min(0.5, n * 0.3), fo=0.08))
save('in', cut(rl, n * 0.4, min(n, n * 0.4 + 0.45), fo=0.08))
save('rack', cut(cv, 2.10, 2.50, fo=0.1))
save('spin', cut(load('sfx_src/lsk/buzz.wav'), 0.58, 0.95, fo=0.12), 0.45)
save('equip', cut(cv, 1.45, 1.70, fo=0.08), 0.7)
