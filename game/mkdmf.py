"""Damn Fine (dmf) Mythic sounds -> dist/anim/sfx/myth/dmf_*.wav
Thunder bullpup: Burning Justice crack at 1.0 + loud arc zap snap, rolling thunder tail (pitched-down arc shock); local foley.
usage: python -I mkdmf.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'dmf_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
zp = load('sfx_src/lsk/zap.wav'); sh = load('sfx_src/lsk/shock.wav'); bz = load('sfx_src/lsk/buzz.wav')
br = load('dist/anim/sfx/myth/bjx_crack.wav'); bt = load('dist/anim/sfx/myth/bjx_tail.wav')
save('crack', mix((cut(br, 0.0, 0.3, fo=0.1), 1.0), (pitch(cut(zp, 0.0, 0.16, fo=0.1), 1.3), 0.6)))
save('tail', mix((pitch(cut(bt, 0.0, 1.1, fo=0.5), 0.9), 0.8), (pitch(cut(sh, 1.0, 2.6, fi=0.05, fo=0.9), 0.6), 0.5)), 0.6)
save('rack', mix((pitch(cut(load('sfx_src/nhk/gun_semi_auto_rifle_cock_02.wav'), 0.0, 0.5, fo=0.08), 0.95), 1.0), (cut(bz, 0.26, 0.6, fo=0.15), 0.5)))
save('out', cut(load('sfx_src/foley/gunreload1.wav'), 0.0, 0.45, fo=0.1))
save('in', cut(load('sfx_src/foley/gunreload1.wav'), 1.08, 1.5, fo=0.12))
save('spin', pitch(cut(bz, 0.58, 1.2, fo=0.2), 1.2), 0.75)
save('equip', mix((cut(bz, 0.9, 1.6, fo=0.3), 0.7), (cut(load('sfx_src/foley/equipmentclicks.wav'), 0.08, 0.42, fo=0.1), 1.0)))
