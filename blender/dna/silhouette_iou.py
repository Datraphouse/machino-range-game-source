import glob, os, numpy as np, json
from PIL import Image
def mask(p, W=512, H=176):
    im = np.asarray(Image.open(p).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([im[:4].reshape(-1, 3), im[-4:].reshape(-1, 3)]), axis=0)
    m = np.abs(im - bg).sum(-1) > 30
    ys, xs = np.where(m)
    if len(xs) < 50: return None
    m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H))) > 127
me = mask('renders/harrow/left.png')
res = []
for p in glob.glob('renders/dna/shots/*__side.jpg'):
    j = p.replace('__side.jpg', '.json')
    if not os.path.exists(j): continue
    r = mask(p)
    if r is None: continue
    for flip in (False, True):
        rr = r[:, ::-1] if flip else r
        iou = (me & rr).sum() / (me | rr).sum()
        res.append((iou, os.path.basename(p)[:-9], flip))
res.sort(reverse=True)
for r in res[:8]: print('%.3f %s %s' % r)
print('median %.3f' % np.median([r[0] for r in res]))
