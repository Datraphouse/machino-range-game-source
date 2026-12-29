# cloth sheet: the pattern is lifted from turn.jpg (white paint on purple), sharpened to vector-like edges and projected on the rest shapes from the view that sees each spot
import numpy as np, cloth; from PIL import Image, ImageFilter; import nd
K = 1.85 / 545; S = 6; N = 2048; src = Image.open('../../refs/sundance/turn.jpg').convert('RGB'); a = np.asarray(src, float) / 255
mx_, mn_ = a.max(2), a.min(2); L = nd.gaussian_filter(a.mean(2), 5); sat = (mx_ - mn_) / (mx_ + .02); m = np.clip((mn_ - .30 - .25 * np.clip(L - .30, 0, 1)) / .22, 0, 1) * np.clip((.46 - sat) / .16, 0, 1)
M = np.asarray(Image.fromarray((m * 255).astype('u1')).resize((src.width * S, src.height * S), 3), float) / 255; M = nd.gaussian_filter(M, 1.6); M = np.clip((M - .36) / .16, 0, 1)
def box(*bs):
    q = np.zeros((src.height, src.width), bool)
    for x0, y0, x1, y1 in bs: q[y0:y1, x0:x1] = 1
    return np.repeat(np.repeat(q, S, 0), S, 1)
def smp(im, px, py): return nd.map_coordinates(im, [np.clip(py * S, 0, im.shape[0] - 1), np.clip(px * S, 0, im.shape[1] - 1)], order=1)
# stripes: traced centre lines in sheet pixels, drawn as clean strokes with the sheet's small breaks
from PIL import ImageDraw
def crv(P, n=14): return cloth.cat(np.c_[np.array(P, float), np.zeros(len(P))], (len(P) - 1) * n)[:, :2]
def draw(paths, w, gaps=(.36, .69), g=.012):
    im = Image.new('L', (src.width * S, src.height * S), 0); d = ImageDraw.Draw(im)
    for k, P in enumerate(paths):
        Q = crv(P); t = np.linspace(0, 1, len(Q)); q = [tuple(p * S) for p in Q]; ww = int(w * S)
        for a, b, u in zip(q, q[1:], t):
            if any(abs(u - (h + .02 * ((k * 7) % 3 - 1))) < g for h in gaps): continue
            d.line([a, b], fill=255, width=ww); r = ww / 2 - .5; d.ellipse([b[0] - r, b[1] - r, b[0] + r, b[1] + r], fill=255)
    return nd.gaussian_filter(np.asarray(im, float) / 255, 1.0)
def off5(P, sp, n=5):
    Q = crv(P); t = np.gradient(Q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); N_ = np.c_[-t[:, 1], t[:, 0]]; w = np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(sp)), sp); return [(Q + N_ * ((k - (n - 1) / 2) * w)[:, None])[::7] for k in range(n)]
mir = lambda L, c: [[(2 * c - x, y) for x, y in P] for P in L]
side = [[(923, 306), (918, 330), (921, 350), (927, 367), (938, 383), (959, 402), (981, 417), (990, 430)], [(928, 304), (925, 330), (928, 350), (933, 365), (945, 382), (960, 394.5), (981, 409), (991, 422)], [(934.5, 302), (933, 330), (935, 349), (940, 362), (951, 377), (961, 386.5), (981, 401), (992, 414)], [(941.5, 300), (940, 330), (942, 349), (948, 362), (961, 379), (981, 393), (993, 406)]]
bl = off5([(500, 364), (505, 388), (513, 400), (521, 407), (533, 418.5), (541, 431), (546.5, 446), (548, 459)], (4.5, 6.2, 6.4, 6.2, 5.2, 5.0))
bu = [[(590.5, 298), (604, 320), (618, 336), (637, 349)], [(594.5, 292), (608, 313), (621, 328), (636, 340)], [(601, 291), (613, 308), (624, 321), (635, 331)], [(607.5, 291), (617, 304), (626, 314), (634, 322)], [(614, 291), (621, 301), (628, 309), (633, 313)], [(620, 291), (625, 298), (632, 305)]]
hip = [[(176, 318), (165, 333.5), (152, 342), (136, 348)], [(173, 308), (162, 325), (151, 334), (137, 341)], [(171, 299), (159, 317), (150, 326), (139, 333)], [(164.5, 297), (154, 312), (147, 320), (140, 325)], [(158.5, 297), (151, 308), (142, 317)], [(152.5, 297), (148, 304), (143, 309)]]
flp = [[(150.5, 400), (161, 417), (164.3, 434), (162, 452)], [(146.5, 405), (157, 420), (160, 435), (158, 451)], [(144, 410.5), (153, 423.5), (156, 437), (154, 450)], [(142, 416), (149.3, 427), (152, 438), (150, 449)], [(141, 422), (146, 431), (148, 440), (146.5, 447)]]
lt = [[(197.5, 320), (191, 334), (177, 344)], [(194.7, 319.5), (187.7, 331.5), (177, 339.8)], [(192, 319), (184.8, 329), (177, 335.8)], [(189.3, 318.5), (182.3, 326.5), (177, 331.8)]]; lb = [[(201, 414.3), (188, 416.5), (177, 424.5)], [(201, 418.2), (190.5, 420.3), (182, 429)], [(198, 421.8), (191.5, 424), (186, 431.5)]]
F1 = draw(hip, 2.9, (.55,)); Fl = draw(flp, 2.1, (.3, .62)); Lo = np.maximum(draw(lt + mir(lt, 201), 1.7, (.52,), .02), draw(lb + mir(lb, 201), 1.5, (.35, .7), .02))
M2 = np.clip((nd.gaussian_filter(M, 2.6) - .40) / .16, 0, 1); Bk = np.maximum(np.maximum(draw(bl + mir(bl, 570.7), 2.6, (.27, .52, .73), .008), draw(bu, 2.5, (.55,))), M2 * box((512, 452, 567, 540), (576, 452, 632, 540)) * (1 - draw(bl + mir(bl, 570.7), 6, ()))); Sd = draw(side, 2.7, (.30, .52, .72), .008)
rng = np.random.default_rng(4); col = np.zeros((N, N, 3)); hgt = np.zeros((N, N)); rgh = np.full((N, N), .84); col[:] = (.20, .11, .29); yy, xx = np.mgrid[0:N, 0:N]
nz = sum(nd.zoom(rng.random((N // f + 2, N // f + 2)), f, order=1)[:N, :N] * w for f, w in ((128, .5), (32, .3), (8, .2)))
for nm, G in cloth.panels().items():
    x, y, w, h = cloth.RECT[nm]; U = cloth.up(G, 6); P = np.stack([nd.zoom(U[..., c], ((h + 12) / U.shape[0], (w + 12) / U.shape[1]), order=1, grid_mode=False) for c in range(3)], 2)[:h + 12, :w + 12]
    du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); n = np.cross(du, dv); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9; c = P.copy(); c[..., 2] = 0; n *= np.sign((n * c).sum(2, keepdims=True)); fx, bx, zy = 201 + P[..., 0] / K, 570 - P[..., 0] / K, 605 - P[..., 2] / K; sx = 934 + P[..., 1] / K
    if nm.startswith('loin'): k = smp(Lo, fx, zy)
    elif nm == 'flapR': k = smp(Fl, fx, zy)
    elif nm == 'drapeL': k = 0 * fx
    else:
        b = smp(Bk, bx, zy); s = smp(Sd, sx, zy); t = np.clip((n[..., 1] - .45) / .25, 0, 1); t = t if nm == 'coatL' else np.where(zy < 350, np.clip((P[..., 1] + .015) / .02, 0, 1), t); f = s if nm == 'coatL' else np.where(zy < 350, smp(F1, fx, zy), s); k = f * (1 - t) + b * t
    V_, U_ = np.mgrid[0:h + 12, 0:w + 12]; su = np.linalg.norm(du, axis=2).mean(); sv = np.linalg.norm(dv, axis=2).mean(); lu, lv = np.linalg.norm(du, axis=2).mean(1, keepdims=True), np.linalg.norm(dv, axis=2).mean(0, keepdims=True)
    ed = np.minimum(np.minimum(U_, w + 11 - U_) * lu, (h + 11 - V_) * lv); hem = np.exp(-((ed - .0125) / .0011)**2); fold = 1 - np.clip(ed / .0125, 0, 1)       # metres from the free edges
    mu, mv = U_ * lu * 1000, V_ * lv * 1000; wv = .5 + .25 * np.sin(mu * 4.2 + mv * 2.1) + .25 * np.sin(mu * 4.2 - mv * 2.1); st = (np.sin(np.where(np.minimum(U_, w + 11 - U_) * lu < (h + 11 - V_) * lv, mv, mu) * 1.5) > -.2) * np.exp(-((ed - .0095) / .0006)**2)
    q = nz[y:y + h + 12, x:x + w + 12]; q = q[:k.shape[0], :k.shape[1]]; H_, W_ = q.shape; k = np.clip(k[:H_, :W_] * (1 - .55 * np.clip((q - .60) / .08, 0, 1)), 0, 1); hem, fold, wv, st = (z[:H_, :W_] for z in (hem, fold, wv, st))
    base = np.array([.215, .115, .315])[None, None] * (.80 + .40 * q[..., None]) * (.93 + .14 * wv[..., None]) * (1 - .45 * hem[..., None]) * (1 + .10 * fold[..., None]); base = base * (1 - .5 * st[..., None]) + np.array([.42, .30, .52]) * .5 * st[..., None]; wh = np.array([.80, .755, .80])[None, None] * (.86 + .18 * q[..., None]) * (.95 + .08 * wv[..., None])
    c_ = base * (1 - k[..., None]) + wh * k[..., None]; sl = (slice(max(0, y - 6), y - 6 + H_), slice(max(0, x - 6), x - 6 + W_)); col[sl] = c_; hgt[sl] = wv * .10 + k * .12 - hem * .55 + fold * .25 + st * .35 + q * .3; rgh[sl] = .86 - .22 * k
Image.fromarray((np.clip(col, 0, 1) * 255).astype('u1')).save('out/cloth_color.png'); gx, gy = np.gradient(hgt, axis=1), np.gradient(hgt, axis=0); nn = np.stack([-gx * 1.5, gy * 1.5, np.ones_like(gx)], 2); nn /= np.linalg.norm(nn, axis=2, keepdims=True); Image.fromarray(((nn * .5 + .5) * 255).astype('u1')).save('out/cloth_normal.png')
Image.fromarray((np.stack([np.ones_like(rgh), rgh, 0 * rgh], 2) * 255).astype('u1')).save('out/cloth_orm.png'); Image.open('out/cloth_color.png').resize((1000, 1000)).save('out/cloth_prev.jpg')
