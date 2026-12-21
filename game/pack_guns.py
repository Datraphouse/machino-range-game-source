# Packs the six weapons for the Tenna character viewer: copies each GLB and writes 512px WebP copies of its three atlases
# into game/assets_ch as <gun>.glb and <gun>_<group>_<kind>.webp.   Run: python pack_guns.py
import os, shutil
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, 'assets_ch'); os.makedirs(out, exist_ok=True)
GUNS = {'pistol': ('assets', 'sidearm09.glb'), 'shotgun': ('assets_sg', 'shotgun.glb'), 'revolver': ('assets_rv', 'revolver.glb'),
        'rifle': ('assets_ar', 'rifle.glb'), 'sniper': ('assets_sn', 'sniper.glb'), 'charge': ('assets_cr', 'charge.glb')}
total = 0
for gun, (d, glb) in GUNS.items():
    shutil.copyfile(os.path.join(here, d, glb), os.path.join(out, gun + '.glb')); total += os.path.getsize(os.path.join(out, gun + '.glb'))
    for g in ('upper', 'lower', 'attach'):
        for k in ('color', 'normal', 'orm'):
            im = Image.open(os.path.join(here, d, '%s_%s.png' % (g, k))).convert('RGB').resize((512, 512), Image.LANCZOS)
            dst = os.path.join(out, '%s_%s_%s.webp' % (gun, g, k)); im.save(dst, quality=90 if k == 'normal' else 84, method=6); total += os.path.getsize(dst)
print('packed', len(GUNS), 'guns,', round(total / 1e6, 1), 'MB')
