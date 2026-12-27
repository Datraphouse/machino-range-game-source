# Evens out the faint cloudy noise that polished metal turns into blotches: only small drifts inside one material are smoothed, real edges stay.
import glob, sys, os, shutil, numpy as np
from PIL import Image, ImageFilter
d = sys.argv[1]
for g in ('upper', 'lower', 'attach'):
    for n, lim in (('orm', 26), ('normal', 34)):
        f = f'{d}/{g}_{n}.png'
        glb = max((os.path.getmtime(q) for q in glob.glob(d + '/*.glb')), default=0)
        if not os.path.exists(f + '.bak') or os.path.getmtime(f + '.bak') < glb: shutil.copy(f, f + '.bak')   # a new bake always replaces the old backup
        im = Image.open(f + '.bak').convert('RGB'); a = np.asarray(im).astype(float); o = a.copy(); C = (1, 2) if n == 'orm' else (0, 1, 2)
        for c in C:
            x = a[..., c]
            for r in ((6, 14) if n == 'orm' else (8, 20, 30)):
                b = np.asarray(Image.fromarray(x.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float); lo = np.asarray(Image.fromarray(x.clip(0, 255).astype('uint8')).filter(ImageFilter.MinFilter(9))).astype(float); hi = np.asarray(Image.fromarray(x.clip(0, 255).astype('uint8')).filter(ImageFilter.MaxFilter(9))).astype(float)
                k = (hi - lo < lim) & (np.abs(b - x) < lim * .6); x = np.where(k, b, x)
            o[..., c] = x
        y, z = int(a.shape[0] * .17), int(a.shape[0] * .07); print(g, n, 'std before/after', [(round(a[y:y+60, z:z+60, c].std(), 2), round(o[y:y+60, z:z+60, c].std(), 2)) for c in C]); Image.fromarray(o.round().clip(0, 255).astype('uint8')).save(f)
