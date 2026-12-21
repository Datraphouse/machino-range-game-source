"""Cut the flight sounds (Sonniss GDC 2020: David Dumais Audio Sci-fi Flyby / Air Magic / Spells / Sci-Fi Systems, PMSFX Scifi Passby)
into game-ready mono 44.1 kHz 16-bit wavs in dist/anim/sfx/move/.  usage: python -I mkfly.py <src_dir> <out_dir>"""
import sys, os, wave, numpy as np

SRC, OUT = sys.argv[1], sys.argv[2]
SR = 44100

def load(name):
    w = wave.open(os.path.join(SRC, name)); n = w.getnframes(); sr = w.getframerate(); ch = w.getnchannels(); sw = w.getsampwidth(); raw = w.readframes(n)
    if sw == 3:
        b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.int32); a = b[:, 0] | (b[:, 1] << 8) | (b[:, 2] << 16); a = np.where(a >= 1 << 23, a - (1 << 24), a) / float(1 << 23)
    elif sw == 2:
        a = np.frombuffer(raw, np.int16) / 32768.0
    else:
        a = np.frombuffer(raw, np.int32) / 2.0 ** 31
    a = a.reshape(-1, ch).mean(1)
    if sr != SR:  # linear resample (96k -> 44.1k source is band-limited enough for a whoosh)
        t = np.arange(0, len(a) / sr, 1 / SR); a = np.interp(t, np.arange(len(a)) / sr, a)
    return a

def cut(a, t0, t1, fi=0.004, fo=0.05):
    s = a[int(t0 * SR):int(t1 * SR)].copy(); n = len(s)
    s[:int(fi * SR)] *= np.linspace(0, 1, int(fi * SR)); k = int(fo * SR); s[n - k:] *= np.linspace(1, 0, k) ** 2
    return s

def loop(a, t0, t1, xf=0.45):
    """seamless loop: the tail crossfades (equal power) into the head"""
    s = a[int(t0 * SR):int(t1 * SR)].copy(); k = int(xf * SR); head, body, tail = s[:k], s[k:len(s) - k], s[len(s) - k:]
    x = np.linspace(0, np.pi / 2, k); mix = tail * np.cos(x) + head * np.sin(x)
    return np.concatenate([body, mix])

def save(name, s, peak=0.89):
    s = s / max(1e-6, np.abs(s).max()) * peak
    w = wave.open(os.path.join(OUT, name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
save('fly_ign', cut(load('Vehicle5_BlastOff1.wav'), 0.0, 1.7, fo=0.5))                       # rocket ignition / launch burst
save('fly_push', cut(load('Magic_Spells_CastShort_Push14.wav'), 0.0, 1.0, fo=0.3))           # void punch layered on the launch
save('fly_loop', loop(load('Vehicle1_EngineStartUp3_Med2.wav'), 2.2, 6.4))                   # sustained thruster roar (loop)
save('fly_wind', loop(load('Magic_Ambience_Air19.wav'), 3.0, 7.4), 0.8)                     # airy rush while flying / gliding (loop)
save('fly_glide', cut(load('Magic_Spells_CastShort_Air_Whistling04.wav'), 0.0, 2.0, fo=0.6)) # glide catch
save('fly_pass', cut(load('PM_DSSP_Passby_Designed_Whoosh_Futuristic_Scifi_Airy_Synth_Spaceship_Fast_12.wav'), 0.35, 2.6, fi=0.05, fo=0.7))  # sci-fi whoosh sweetener
save('fly_out', cut(load('PowerDown_DDM19.wav'), 0.0, 0.78, fo=0.15))                        # fuel spent
save('fly_land', cut(load('Magic_Spells_Impact_Air24.wav'), 0.0, 1.5, fo=0.6))               # air-blast landing
