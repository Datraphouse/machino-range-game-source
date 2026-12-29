# python refcam_cmp.py <id> <out.jpg>   ref | model | 50% blend + outline difference (red = model sticks out, blue = missing) + silhouette IoU
import json, sys, numpy as np
from PIL import Image, ImageFilter
g, out = sys.argv[1:3]; K = json.load(open(f'refcam/{g}_cam.json')); a = Image.open(K['ref']).convert('RGB'); m = Image.open(f'refcam/{g}_r.png').convert('RGBA'); w = Image.new('RGB', a.size, 'white'); w.paste(m, mask=m.split()[3])
A = np.asarray(a).astype(int); bg = np.median(np.concatenate([A[:8].reshape(-1, 3), A[-8:].reshape(-1, 3)]), 0)
ma = Image.fromarray(((A.min(2) < bg.min() - 60) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)); from PIL import ImageDraw; ma = ma.convert('L'); [ImageDraw.floodfill(ma, q, 128) for q in ((0, 0), (ma.width - 1, 0), (0, ma.height - 1), (ma.width - 1, ma.height - 1)) if ma.getpixel(q) == 0]
big = np.asarray(ma).copy(); hole = Image.fromarray(((big == 0) * 255).astype('uint8')).filter(ImageFilter.MinFilter(21)).filter(ImageFilter.MaxFilter(31))   # real see-through holes are large
RA = (big == 255) | ((big == 0) & (np.asarray(hole) == 0)); RB = np.asarray(m.split()[3]) > (24 if g == 'icx' else 127)
import os
if os.path.exists(f'refcam/{g}_mask.png'):   # hand-made photo mask (gradient backdrop, shadow, hologram left out)
    RA = np.asarray(Image.open(f'refcam/{g}_mask.png').convert('L')) > 127; KP = np.ones(RA.shape, bool); KP[0:150, 735:905] = g not in ('ptx', 'dbx', 'imq', 'tmq', 'liq', 'hxq', 'fbq'); KP[0:128, 762:935] = g not in ('imq', 'tmq', 'liq', 'hxq', 'fbq'); RA &= KP; RB = RB & KP
d = np.full(A.shape, 255, 'uint8'); d[RA & RB] = 205; d[RB & ~RA] = (230, 60, 50); d[RA & ~RB] = (50, 90, 230)
print(f'{g} silhouette IoU {(RA & RB).sum() / (RA | RB).sum():.3f}  extra {(RB & ~RA).sum() / RA.sum():.3f}  missing {(RA & ~RB).sum() / RA.sum():.3f}')
W, H = a.size; T = [a, w, Image.blend(a, w, .5), Image.fromarray(d)]; cols = 1 if W > 2.6 * H else 2; r = Image.new('RGB', (W * cols, H * (4 // cols)), 'white')
for i, t in enumerate(T): r.paste(t, ((i % cols) * W, (i // cols) * H))
r.thumbnail((1900, 1950)); r.save(out, quality=92)
