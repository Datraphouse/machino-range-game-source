# Cuts reload foley out of CC0 OpenGameArt packs (refs/reload_dl): "Handgun Reload Sound Effect", "Gun reload sounds",
# "Shotgun Reload Sound effects", "Equipment Clicks III". Writes dist/anim/sfx/rl_<key>.mp3.
# Run: python -I make_reload_samples.py <reload_dl dir> <ffmpeg>
import os, subprocess, sys
import numpy as np
D, FF = sys.argv[1], sys.argv[2]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist', 'anim', 'sfx')
SR = 48000
CUT = {  # key: (file, start s, length s)
  'pmagout': ('reload.wav', 0.06, 0.42), 'pmagin': ('reload.wav', 0.56, 0.38), 'pslide': ('reload.wav', 1.0, 0.55),
  'rmagout': ('assaultriflereload1_0.wav', 0.22, 0.5), 'rmagin': ('assaultriflereload1_0.wav', 1.0, 0.19), 'rbolt': ('assaultriflereload1_0.wav', 1.18, 0.38),
  'rmagout2': ('gunreload1.wav', 0.04, 0.5), 'rbolt2': ('gunreload1.wav', 1.25, 0.33),
  'pump': ('shotguncock_0.wav', 0.02, 0.45), 'rack': ('sg/ShotgunSounds/Rack.mp3', 0, 0.8), 'shell': ('sg/ShotgunSounds/Subsequent Shells.mp3', 0, 0.6),
  'shell1': ('sg/ShotgunSounds/First Shell.mp3', 0, 0.8),
  'boltup': ('equipment_clicks3.wav', 1.45, 0.4), 'boltback': ('equipment_clicks3.wav', 2.16, 0.45), 'boltfwd': ('equipment_clicks3.wav', 2.78, 0.36), 'boltdown': ('equipment_clicks3.wav', 3.26, 0.4),
  'click1': ('equipment_clicks3.wav', 4.27, 0.25), 'click2': ('equipment_clicks3.wav', 6.39, 0.3),
}
for k, (f, s, n) in CUT.items():
    raw = subprocess.run([FF, '-v', 'error', '-ss', str(s), '-t', str(n), '-i', os.path.join(D, f), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    m = np.abs(a).max(1); on = int(np.argmax(m > m.max() * 0.15)); a = a[max(0, on - int(0.003 * SR)):]   # start on the transient
    fl = min(len(a) // 3, int(0.08 * SR)); a[-fl:] *= np.linspace(1, 0, fl)[:, None] ** 2
    a /= max(1e-6, np.abs(a).max()) / 0.9
    p = os.path.join(OUT, 'rl_' + k + '.mp3')
    subprocess.run([FF, '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '128k', p], input=a.astype(np.float32).tobytes(), check=True)
    print(k, round(len(a) / SR, 2), os.path.getsize(p))
