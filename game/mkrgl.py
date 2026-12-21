"""RO9UEL1KE (rgl) Mythic sounds -> dist/anim/sfx/myth/rgl_*.wav
Procedural 8-bit square-wave layers (pew sweep, power-up arpeggio, coin blip) over the local zap/buzz recordings + CC0 foley clicks.
usage: python -I mkrgl.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'rgl_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
import numpy as np
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
def sq(f0, f1, dur, duty=0.5, dec=6.0):
    t = np.arange(int(dur * SR)) / SR; f = f0 * (f1 / f0) ** (t / dur); ph = np.cumsum(f) / SR
    return np.where((ph % 1) < duty, 1.0, -1.0) * np.exp(-dec * t)
def arp(notes, d=0.06, duty=0.25): return np.concatenate([sq(n, n, d, duty, 3.0) for n in notes])
zp = load('sfx_src/lsk/zap.wav'); bz = load('sfx_src/lsk/buzz.wav'); ck = load('sfx_src/foley/equipmentclicks.wav')
save('crack', mix((sq(1400, 260, 0.16, 0.5, 10.0), 0.8), (pitch(cut(zp, 0.0, 0.2, fo=0.08), 1.25), 0.7)))
save('tail', mix((cut(bz, 0.58, 1.3, fi=0.02, fo=0.5), 0.6), (sq(260, 90, 0.5, 0.5, 5.0), 0.25)), 0.6)
save('out', mix((cut(ck, 1.95, 2.25, fo=0.06), 1.0), (sq(660, 330, 0.12, 0.25, 8.0), 0.4)))
save('in', mix((cut(ck, 2.25, 2.55, fo=0.06), 1.0), (arp([523, 784], 0.05), 0.4)))
save('rack', arp([523, 659, 784, 1047], 0.055), 0.6)
save('spin', cut(bz, 0.58, 0.95, fo=0.12), 0.45)
save('equip', arp([988, 1319], 0.07, 0.5), 0.55)
