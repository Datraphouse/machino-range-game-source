# python silfit.py <id> : refine refcam/<id>_vp.py camera on the whole outline (needs refcam/<id>_pts.npy from silpts.py)
import json, sys, numpy as np, re
from PIL import Image, ImageFilter
g = sys.argv[1]; K = json.load(open(f'refcam/{g}_cam.json')); src = open('refcam_cmp.py').read().split('\n'); ns = {'np': np, 'Image': Image, 'ImageFilter': ImageFilter}; ref = Image.open(K['ref']).convert('RGB'); A = np.asarray(ref).astype(int); ns['A'] = A; ns['bg'] = np.median(np.concatenate([A[:8].reshape(-1, 3), A[-8:].reshape(-1, 3)]), 0); exec('\n'.join(src[5:7]), ns); RA = (ns['big'] == 255) | ((ns['big'] == 0) & (np.asarray(ns['hole']) == 0))
S = 2; H, W = RA.shape; RA = RA[:H // S * S, :W // S * S].reshape(H // S, S, -1, S).mean((1, 3)) > .5; h, w = RA.shape
P = np.load(f'refcam/{g}_pts.npy') * 1000; P = P[np.random.default_rng(0).permutation(len(P))[:260000]]; R0 = np.array(K['R']); T0 = -R0 @ np.array(K['pos'])
PT = [q for q in [('cn',345,150.5,31.5,227,395),('cf',345,150.5,-31.5,216.5,391),('cn2',345,150.5,31.5,227,395),('cf2',345,150.5,-31.5,216.5,391),('ctop',345,118.5,0,217,341),('cbot',345,182,0,225,445),('muz',233,150.5,0,10.5,410),('sl1',296,131,2,123.5,369.5),('sl2',301,131,2,132,368),('rib',266,122,2,70,357),('seam',393,150,30.5,308,394),('gem',366,158,30,262,418),('wl',442,147,28,388,376),('wr',487,147,28,458,372),('b1l',510,127,21,499,340),('b1r',526,127,21,514,339),('b2l',554,127,21,558,335),('b2r',566,127,21,572,333),('pl',583,135,28,603,350),('fox',727,172,36,800,388),('earl',706,133,34,774,330),('earr',747,133,34,826,327),('fg',846,162,31,947,358),('rcv',788,134,32,877,323),('rseam',936,133,32,1055,308),('eyeR',860,119,33,967,295),('eyeL',794,119,33,885,300),('btn',1039,197,'a',1160,383),('g1',911,193,'b',1016,393),('g2',942,250,'b',1049,467),('stb',1218,235,'c',1352,418),('stt',1219,124,'c',1354,275),('npl',1032,173,'a',1154,355),('npr',1105,173,'a',1234,349),('mag',971,318,'m',1060,548),('knob',1116,212,'a',1245,397)] if q[0] not in ('cn','cf','cn2','cf2','ctop','cbot')]; YS = dict(a=28.4, b=18, c=24, m=15.5); FIX = dict(fox=34.4, earl=28.6, earr=28.6, seam=29.3, gem=28.6, rcv=28.2, rseam=28.2, eyeR=29, eyeL=29, fg=28, pl=26, b1l=20, b1r=20, b2l=20, b2r=20, wl=27, wr=27); PT = [(n, X, Y, FIX.get(n, YS.get(y, y)), u, v) for n, X, Y, y, u, v in PT]; PW = np.array([(-(X - 233) * .885, y, (150.5 - Y) * .885) for n, X, Y, y, u, v in PT]); PU = np.array([(u, v) for *_, u, v in PT], float)
def rot(r): a = np.linalg.norm(r); k = np.array(r) / (a or 1); X = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + np.sin(a) * X + (1 - np.cos(a)) * X @ X
def cam(p): d = p[6]; f = K['f'] * np.exp(d); R = rot(p[:3] * .01) @ R0; T = T0 + np.array([p[3], p[4], 0]) * 3; T = T * np.array([1, 1, 1]); T[2] = T0[2] * np.exp(d) * np.exp(p[5] * .01); return R, T, f
def SC(p): return np.array([1 + p[7] * .01, 1 + p[8] * .01, 1])
def perr(p):
    R, T, f = cam(p); q = (PW * SC(p)) @ R.T + T; return np.stack([f * q[:, 0] / q[:, 2] + K['cx'], f * q[:, 1] / q[:, 2] + K['cy']], 1) - PU
def mask(p):
    R, T, f = cam(p); q = (P * SC(p)) @ R.T + T; u = ((f * q[:, 0] / q[:, 2] + K['cx']) / S).astype(int); v = ((f * q[:, 1] / q[:, 2] + K['cy']) / S).astype(int); o = (u >= 0) & (v >= 0) & (u < w) & (v < h); m = np.zeros((h, w), 'uint8'); m[v[o], u[o]] = 255; return np.asarray(Image.fromarray(m).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))) > 0
def iou(p): m = mask(p); return (m & RA).sum() / (m | RA).sum()
def cost(p): e = np.linalg.norm(perr(p), axis=1); return 1 - iou(p) + .012 * np.sqrt(1 + (e / 4) ** 2).mean() + .0004 * p[7] ** 2 * .1 + .0015 * p[8] ** 2 * .1
def nm(x, st, it):
    n = len(x); X = [np.array(x, float)] + [np.array(x, float) + np.eye(n)[i] * st[i] for i in range(n)]; F = [cost(q) for q in X]
    for _ in range(it):
        o = np.argsort(F); X = [X[i] for i in o]; F = [F[i] for i in o]; c = np.mean(X[:-1], 0); r = c + (c - X[-1]); fr = cost(r)
        if fr < F[0]: e = c + 2 * (c - X[-1]); fe = cost(e); X[-1], F[-1] = (e, fe) if fe < fr else (r, fr)
        elif fr < F[-2]: X[-1], F[-1] = r, fr
        else:
            k = c + .5 * (X[-1] - c); fk = cost(k)
            if fk < F[-1]: X[-1], F[-1] = k, fk
            else: X = [X[0]] + [X[0] + .5 * (q - X[0]) for q in X[1:]]; F = [F[0]] + [cost(q) for q in X[1:]]
    i = int(np.argmin(F)); return X[i], F[i]
print('start IoU', 1 - cost(np.zeros(9))); x, f = np.zeros(9), 9
for st in ((3, 3, 1, 3, 3, 2, .15, 1, 2), (2, -2, -1, -2, 2, -2, -.2, -1, 2), (1, 1, .5, 1, -1, 1, .1, .5, -1)): x, f = nm(x, st, 300); print('IoU', round(iou(x), 4), x.round(3))
[print(q[0], e.round(1)) for q, e in zip(PT, perr(x))]; R, T, fo = cam(x); print('turn deg', np.degrees(np.arcsin(abs(R[2, 0]))).round(1), 'f', fo); m = mask(x); d = np.full((h, w, 3), 255, 'uint8'); d[RA & m] = 205; d[m & ~RA] = (230, 60, 50); d[RA & ~m] = (50, 90, 230); Image.fromarray(d).resize((w * 2, h * 2)).save(sys.argv[2])
t = open(f'refcam/{g}_vp.py').read(); t = re.sub(r'_R = np.array\(\[\[.*?\]\]\)', '_R = np.array(%s)' % R.round(6).tolist(), t); t = re.sub(r'CAM.T = np.array\(\[.*?\]\)', 'CAM.T = np.array(%s)' % T.round(4).tolist(), t); t = re.sub(r'CAM.f, CAM.pp, CAM.ref = [\d.]+', 'CAM.f, CAM.pp, CAM.ref = %.2f' % fo, t); open(f'refcam/{g}_vp.py', 'w').write(t)
