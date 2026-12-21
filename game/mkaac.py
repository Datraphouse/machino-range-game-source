"""All-American Compensator (aac) Mythic sounds -> dist/anim/sfx/myth/aac_*.wav
Sonniss 12 ga fire + pump + safety (mbz pull) with a compensator 'crack' layer from the zap; low hit for weight.
usage: python -I mkaac.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'aac_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
import numpy as np
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
fi = load('sfx_src/mbz/0003_Shotgun_Fire_3.wav'); pu = load('sfx_src/mbz/0019_Shotgun_Pump_Action_1.wav'); sw = load('sfx_src/mbz/0023_Shotgun_Safety_Switch_On_Off_2.wav'); lo = load('sfx_src/obr/lowhit.wav'); zp = load('sfx_src/lsk/zap.wav')
save('crack', mix((cut(fi, 0.44, 0.66, fo=0.06), 1.0), (cut(lo, 0.0, 0.25, fo=0.12), 0.5), (pitch(cut(zp, 0.0, 0.12, fo=0.06), 1.4), 0.2)))
save('tail', cut(fi, 0.58, 2.6, fi=0.02, fo=0.9), 0.75)
save('out', cut(sw, 1.74, 2.10, fo=0.08))
save('in', cut(sw, 2.28, 2.60, fo=0.08))
save('rack', cut(pu, 0.36, 1.20, fo=0.12))
save('spin', pitch(cut(load('sfx_src/lsk/buzz.wav'), 0.58, 0.95, fo=0.12), 1.2), 0.45)
save('equip', cut(sw, 0.26, 0.60, fo=0.08), 0.7)
