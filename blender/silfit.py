# python silfit.py <id> : refine refcam/<id>_vp.py camera on the whole outline (needs refcam/<id>_pts.npy from silpts.py)
import json, sys, numpy as np, re
from PIL import Image, ImageFilter
g = sys.argv[1]; K = json.load(open(f'refcam/{g}_cam.json')); src = open('refcam_cmp.py').read().split('\n'); ns = {'np': np, 'Image': Image, 'ImageFilter': ImageFilter}; ref = Image.open(K['ref']).convert('RGB'); A = np.asarray(ref).astype(int); ns['A'] = A; ns['bg'] = np.median(np.concatenate([A[:8].reshape(-1, 3), A[-8:].reshape(-1, 3)]), 0); exec('\n'.join(src[5:7]), ns); RA = (ns['big'] == 255) | ((ns['big'] == 0) & (np.asarray(ns['hole']) == 0))
S = 2; H, W = RA.shape; RA = RA[:H // S * S, :W // S * S].reshape(H // S, S, -1, S).mean((1, 3)) > .5; h, w = RA.shape
P = np.load(f'refcam/{g}_pts.npy') * 1000; P = P[np.random.default_rng(0).permutation(len(P))[:260000]]; R0 = np.array(K['R']); T0 = -R0 @ np.array(K['pos'])
def rot(r): a = np.linalg.norm(r); k = np.array(r) / (a or 1); X = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + np.sin(a) * X + (1 - np.cos(a)) * X @ X
def cam(p): d = p[6]; f = K['f'] * np.exp(d); R = rot(p[:3] * .01) @ R0; T = T0 + np.array([p[3], p[4], 0]) * 3; T = T * np.array([1, 1, 1]); T[2] = T0[2] * np.exp(d) * np.exp(p[5] * .01); return R, T, f
def mask(p):
    R, T, f = cam(p); q = P @ R.T + T; u = ((f * q[:, 0] / q[:, 2] + K['cx']) / S).astype(int); v = ((f * q[:, 1] / q[:, 2] + K['cy']) / S).astype(int); o = (u >= 0) & (v >= 0) & (u < w) & (v < h); m = np.zeros((h, w), 'uint8'); m[v[o], u[o]] = 255; return np.asarray(Image.fromarray(m).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))) > 0
def cost(p): m = mask(p); return 1 - (m & RA).sum() / (m | RA).sum()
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
print('start IoU', 1 - cost(np.zeros(7))); x, f = np.zeros(7), 9
for st in ((3, 3, 1, 3, 3, 2, .15), (2, -2, -1, -2, 2, -2, -.2), (1, 1, .5, 1, -1, 1, .1)): x, f = nm(x, st, 170); print('IoU', round(1 - f, 4), x.round(3))
R, T, fo = cam(x); print('turn deg', np.degrees(np.arcsin(abs(R[2, 0]))).round(1), 'f', fo); m = mask(x); d = np.full((h, w, 3), 255, 'uint8'); d[RA & m] = 205; d[m & ~RA] = (230, 60, 50); d[RA & ~m] = (50, 90, 230); Image.fromarray(d).resize((w * 2, h * 2)).save(sys.argv[2])
t = open(f'refcam/{g}_vp.py').read(); t = re.sub(r'_R = np.array\(\[\[.*?\]\]\)', '_R = np.array(%s)' % R.round(6).tolist(), t); t = re.sub(r'CAM.T = np.array\(\[.*?\]\)', 'CAM.T = np.array(%s)' % T.round(4).tolist(), t); t = re.sub(r'CAM.f, CAM.pp, CAM.ref = [\d.]+', 'CAM.f, CAM.pp, CAM.ref = %.2f' % fo, t); open(f'refcam/{g}_vp.py', 'w').write(t)
