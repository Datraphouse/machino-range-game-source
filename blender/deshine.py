# python deshine.py <id> [min_rough=.46]: raise roughness of near-black texels in the baked ORM (glossy black mirrors the sky white at first-person angles)
import sys, numpy as np; from PIL import Image
i = sys.argv[1]; lo = float(sys.argv[2]) if len(sys.argv) > 2 else .46
for g in ('upper', 'lower', 'attach'):
    d = '../game/assets_leg_%s/%s_' % (i, g); im = Image.open(d + 'orm.png'); m = im.mode; o = np.asarray(im.convert('RGB')).astype(float); c = Image.open(d + 'color.png').convert('RGB').resize(im.size); c = np.asarray(c).astype(float)
    w = np.clip((62 - c.max(-1)) / 18, 0, 1); r = o[..., 1]; print(g, 'black share %.2f' % (w > .5).mean(), 'rough before', round(r[w > .5].mean() / 255, 2), end=' ')
    o[..., 1] = r + w * np.maximum(0, lo * 255 + (r - r[w > .5].mean()) * .6 - r); o[..., 2] *= 1 - .6 * w; n = Image.fromarray(np.clip(o, 0, 255).astype('uint8')); print('after', round(o[..., 1][w > .5].mean() / 255, 2))
    n.save(d + 'orm.png'); n.save(d + 'orm.webp', quality=90)
