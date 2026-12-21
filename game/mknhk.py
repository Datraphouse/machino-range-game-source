"""Nighthawk (nhk) Mythic sounds -> dist/anim/sfx/myth/nhk_*.wav
Sonniss GDC 2017 Gamemaster Audio Gun Sound Pack (revolver shot 04, sniper shot 01 tail, semi-auto cock 02) + local CC0 foley.
usage: python -I mknhk.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'nhk_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
save('crack', cut(load('sfx_src/nhk/gun_revolver_pistol_shot_04.wav'), 0.0, 1.4, fo=0.6))
save('tail', cut(load('sfx_src/nhk/gun_rifle_sniper_shot_01.wav'), 0.06, 2.0, fi=0.03, fo=0.9), 0.8)
save('rack', cut(load('sfx_src/nhk/gun_semi_auto_rifle_cock_02.wav'), 0.0, 0.6, fo=0.08))
save('out', cut(load('sfx_src/foley/real_handgun_reload.wav'), 0.5, 0.95, fo=0.1))
save('in', cut(load('sfx_src/foley/gunreload1.wav'), 1.08, 1.5, fo=0.12))
save('spin', cut(load('sfx_src/foley/equipmentclicks.wav'), 3.9, 4.45, fo=0.1))
save('equip', cut(load('sfx_src/foley/equipmentclicks.wav'), 0.08, 0.42, fo=0.1))
