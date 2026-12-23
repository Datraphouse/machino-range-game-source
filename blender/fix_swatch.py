# python fix_swatch.py <assets folder> [bake log]: cleans the shared tiny-part swatches (top strip of each atlas, see tiny_uv in build_gun.py): one flat colour, neutral normal, open AO
import sys, os, numpy as np
from PIL import Image
d = sys.argv[1]
if len(sys.argv) > 2 and 'tiny faces' not in open(sys.argv[2], errors='ignore').read(): sys.exit('no swatches')
for g in ('upper', 'lower', 'attach'):
    P = {k: os.path.join(d, f'{g}_{k}.png') for k in ('color', 'normal', 'orm')}
    if not all(map(os.path.exists, P.values())): continue
    A = {k: np.asarray(Image.open(p).convert('RGB')).copy() for k, p in P.items()}; H = A['color'].shape[0]; top = int(.0195 * H); n = 0
    for i in range(45):
        c, v, r, q = int((.012 + i * .0215) * H), int(.011 * H), int(.0035 * H), int(.0095 * H)
        if A['color'][v - r:v + r, c - r:c + r].std() == 0: continue
        n += 1
        for k in ('color', 'orm'):
            m = np.median(A[k][v - r:v + r, c - r:c + r].reshape(-1, 3), 0); m[0] = 240 if k == 'orm' else m[0]; A[k][0:top, max(0, c - q):c + q] = m
    A['normal'][0:top] = (128, 128, 255)
    for k, p in P.items(): Image.fromarray(A[k]).save(p)
    print(g, n, 'swatches')
