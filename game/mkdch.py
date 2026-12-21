"""Dead Crow Hunter (dch) Mythic sounds -> dist/anim/sfx/myth/ddg_*.wav
Thunderbird bullpup: AR crack + short sky-thunder tail, procedural crow-screech FM layer; bullpup foley.
usage: python -I mkdch.py"""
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
    s = s / max(1e-6, np.abs(s).max()) * peak; w = wave.open(os.path.join(OUT, 'dch_' + name + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(name, '%.2fs' % (len(s) / SR))

os.makedirs(OUT, exist_ok=True)
def pitch(a, f): return np.interp(np.arange(0, len(a) - 1, f), np.arange(len(a)), a)
def mix(*xs):
    n = max(len(x) for x, g in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x / max(1e-6, np.abs(x).max()) * g
    return o
def lp(a, k):                                                          # one-pole lowpass, k in (0, 1]
    o = np.empty_like(a); y = 0.0
    for i, x in enumerate(a): y += k * (x - y); o[i] = y
    return o
def growl(dur, f0=58.0, am=26.0, seed=7):
    """void-dragon growl: lowpassed noise through a ragged AM throat + a falling sub tone"""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    nz = lp(rng.standard_normal(n), 0.06); nz = nz - lp(nz, 0.004)
    rag = 0.55 + 0.45 * np.sin(2 * np.pi * am * t + 2.0 * np.sin(2 * np.pi * 3.1 * t))
    sub = np.sin(2 * np.pi * np.cumsum(f0 * (1.0 - 0.35 * t / dur)) / SR)
    env = np.minimum(1, t / 0.06) * np.exp(-t * 2.2 / dur) * (1 - t / dur) ** 0.6
    return (nz / np.abs(nz).max() * rag * 0.8 + sub * 0.5) * env
def screech(dur, f0=1900.0, f1=900.0, seed=3):
    """crow caw: FM-buzzed falling tone with a raspy noise layer"""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / dur) ** 0.6; ph = 2 * np.pi * np.cumsum(f) / SR
    car = np.sin(ph + 2.4 * np.sin(ph * 0.5)); rasp = lp(rng.standard_normal(n), 0.3) * 0.35
    env = np.minimum(1, t / 0.02) * (1 - t / dur) ** 1.5
    return (car + rasp) * env
cr = load('C:/Users/USER/AppData/Local/Temp/claude/s/669932849831/scratchpad/sfx_backup/bjx_crack.wav')[int(0.32 * SR):]; st = load('dist/anim/sfx/myth/slj_tail.wav')
save('crack', mix((cut(cr, 0.0, 0.32, fo=0.12), 1.0), (screech(0.12, 2600, 1500, 4), 0.18)))
save('tail', mix((cut(st, 0.0, 1.3, fo=0.6), 0.8), (growl(1.3, 40, 9, 11), 0.4)), 0.6)
save('caw', mix((screech(0.38, 1500, 760, 5), 1.0), (screech(0.3, 1300, 700, 6)[::1], 0.0)), 0.7)
save('rack', cut(load('sfx_src/nhk/gun_semi_auto_rifle_cock_02.wav'), 0.0, 0.5, fo=0.1))
save('out', cut(load('sfx_src/foley/gunreload1.wav'), 0.0, 0.45, fo=0.1))
save('in', cut(load('sfx_src/foley/gunreload1.wav'), 1.08, 1.5, fo=0.12))
save('equip', mix((screech(0.45, 1400, 700, 8), 0.5), (cut(load('sfx_src/foley/equipmentclicks.wav'), 0.08, 0.42, fo=0.1), 1.0)))
