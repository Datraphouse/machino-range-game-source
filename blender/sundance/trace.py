# line trace: python trace.py tag z scale view... -> out/<tag>_tr.jpg ; top: reference lines (cyan) on the render, bottom: render lines (red) on the reference. Same scale, ticks in sheet pixels
import sys, numpy as np; from PIL import Image, ImageDraw, ImageFilter
tag, z, sc, *vs = sys.argv[1:]; z = float(z); sc = float(sc); T = Image.open('../../refs/sundance/turn.jpg').convert('RGB'); CX = dict(f=201, b=570, s=934); W, H = 1000, 1250; s = 545 / 1.85; cols = []
def edges(im, blur, q):
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(blur)), float); a = np.log1p(a) * 40; gx = np.zeros(a.shape[:2]); gy = gx.copy()
    for c in range(3):
        x = np.gradient(a[..., c], axis=1); y = np.gradient(a[..., c], axis=0); m = np.hypot(x, y) > np.hypot(gx, gy); gx[m] = x[m]; gy[m] = y[m]
    g = np.hypot(gx, gy); hor = np.abs(gx) > np.abs(gy); p = np.where(hor, np.roll(g, 1, 1), np.roll(g, 1, 0)); n = np.where(hor, np.roll(g, -1, 1), np.roll(g, -1, 0)); e = (g >= p) & (g >= n) & (g > q)
    return e | np.roll(e, 1, 1) | np.roll(e, 1, 0)
for v in vs:
    a = Image.open(f'out/{tag}_{v}.png').convert('RGB').resize((W, H), 1); h = sc * s; w = h * .8; x0 = CX[v] - w / 2; y0 = 605 - z * s - h / 2
    r = T.transform((W, H), Image.AFFINE, (w / W, 0, x0, 0, h / H, y0), Image.BICUBIC); er, ea = edges(r, 2.2, 1.6), edges(a, 1.6, 2.2)
    A = (np.asarray(a) * .7).astype('u1'); A[er] = (0, 255, 255); R = np.asarray(r).copy(); R[ea] = (255, 50, 50); pr = []
    for q in (A, R):
        q = Image.fromarray(q); d = ImageDraw.Draw(q)
        for k in range(int(x0 // 10) + 1, int((x0 + w) // 10) + 1): x = (k * 10 - x0) * W / w; d.text((x, 0), str(k * 10), fill=(255, 255, 0)); d.line((x, 12, x, 20), fill=(255, 255, 0))
        for k in range(int(y0 // 10) + 1, int((y0 + h) // 10) + 1): y = (k * 10 - y0) * H / h; d.text((0, y - 5), str(k * 10), fill=(255, 255, 0)); d.line((22, y, 30, y), fill=(255, 255, 0))
        pr.append(np.asarray(q))
    cols.append(np.vstack(pr))
im = Image.fromarray(np.hstack(cols)); q = min(1, 2000 / im.width); im.resize((int(im.width * q), int(im.height * q)), 1).save(f'out/{tag}_tr.jpg', quality=90)
