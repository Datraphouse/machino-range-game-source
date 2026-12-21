# Cuts one clean gunshot out of each "near distance" recording of the CC0 Free Firearm Sound Library
# (Ben Jaszczak, Brian Nelson, Kevin Heras, Matthew Nanney - CC0, no attribution required) and writes small
# web files to dist/anim/sfx/<key>.mp3 (+ manifest.json with per-file length). Run:  python -I make_shot_samples.py <lib dir> <ffmpeg>
import csv, json, os, subprocess, sys
import numpy as np
LIB, FF = sys.argv[1], sys.argv[2]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist', 'anim', 'sfx'); os.makedirs(OUT, exist_ok=True)
SR = 48000
# key -> (folder, tail seconds); keys are what sfx.js asks for
PICK = {
  'ar15': ('AR-15', 1.6), 'ak47': ('AK-47', 1.6), 'sks': ('SKS', 1.6), 'm1917': ('1917', 2.0), 'arisaka': ('Arisaka', 2.0), 'mosin': ('Mosin Nagant', 2.2),
  'savage': ('Savage 10 .300 Blackout', 2.0), 'tikka': ('Tikka', 2.0), 'marlin': ('Marlin 336', 1.8), 'm1894': ('Model 1894', 1.8),
  'ppsh': ('PPSh', 1.2), 'cgm45': ('Carl Gustav M45', 1.2), 'cd': ('CD', 1.6),
  'm1911': ('1911', 1.5), 'ppq': ('Walther PPQ', 1.3), 'bersa': ('Bersa', 1.2), 'mk3': ('Ruger Mark III', 1.1), 'sw642': ('Smith & Wesson 642', 1.5), 'single6': ('Ruger Single Six', 1.4),
  'mossberg': ('Mossberg', 2.0), 'nova': ('Nova', 2.0), 'model12': ('Model 12', 2.0),
}
rows = list(csv.DictReader(open(os.path.join(LIB, 'Prepared Master Sheet.csv'), encoding='utf8', errors='replace')))
def near_single(folder):
    best = None
    for r in rows:
        if r['CD'].strip() != folder: continue
        d = r['Description'].lower()
        if 'near distance' not in d: continue
        score = (0 if 'burst' in d or 'gunshots' in d else 10) + (0 if 'last round' in d else 1)
        if best is None or score > best[0]: best = (score, r['Filename'].strip())
    if best: return best[1]
    fs = sorted(f for f in os.listdir(os.path.join(LIB, folder)) if f.lower().endswith('.wav')); return fs[-1]
def load(path):
    raw = subprocess.run([FF, '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)
man = {}
for key, (folder, tail) in PICK.items():
    fn = near_single(folder); a = load(os.path.join(LIB, folder, fn)); m = np.abs(a).max(1)
    pk = m.max(); on = int(np.argmax(m > pk * 0.25))                       # first shot = first sample above 25 % of peak
    s0 = max(0, on - int(0.004 * SR)); seg = a[s0:s0 + int(tail * SR)].copy()
    n = len(seg); fade = np.ones(n); fl = int(min(0.4, tail * 0.35) * SR); fade[-fl:] = np.linspace(1, 0, fl) ** 2; seg *= fade[:, None]
    seg /= max(1e-6, np.abs(seg).max()) / 0.95                              # normalise every shot to the same peak
    p = os.path.join(OUT, key + '.mp3')
    subprocess.run([FF, '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '160k', p], input=seg.astype(np.float32).tobytes(), check=True)
    man[key] = {'src': folder + '/' + fn, 'dur': round(n / SR, 3)}; print(key, folder, fn, round(n / SR, 2), os.path.getsize(p))
json.dump(man, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
