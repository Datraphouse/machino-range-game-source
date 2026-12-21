# Solve the reference photo's camera from point pairs. usage: python refcam_solve.py <id>  (refcam/<id>.json = {ref, pts:[[name,x,y,z(mm),px,py],...]})
import json, sys, math, numpy as np
from PIL import Image
g = sys.argv[1]; J = json.load(open(f'refcam/{g}.json')); W, H = Image.open(J['ref']).size
P = np.array([p[1:4] for p in J['pts']], float); q = np.array([p[4:6] for p in J['pts']], float); C = P.mean(0)
def rot(yaw, pit, rol):                                    # camera basis: right, down, fwd
    f = -np.array([math.sin(yaw) * math.cos(pit), math.cos(yaw) * math.cos(pit), math.sin(pit)]); r = np.cross(f, [0, 0, 1]); r /= np.linalg.norm(r); d = np.cross(f, r)
    c, s = math.cos(rol), math.sin(rol); return np.array([c * r + s * d, -s * r + c * d, f])
def proj(p, X):
    R = rot(*p[:3]); D = 1000 * math.exp(p[3]); f = D * math.exp(p[4]); Q = (X - C) @ R.T; z = Q[:, 2] + D; return np.stack([W / 2 + p[5] + f * Q[:, 0] / z, H / 2 + p[6] + f * Q[:, 1] / z], 1)
def res(p):
    e = (proj(p, P) - q).ravel(); return np.concatenate([e, [(p[3] - .9) * 3, p[2] * 40]])      # weak priors: sane distance, level camera
best = None
for y0 in np.radians([10, 30, 50, -20]):
    for pt in np.radians([-10, 5, 20]):
        p = np.array([y0, pt, 0, .9, 0.3, 0, 0], float); lam = 1e-2; w = None
        for it in range(200):
            e = res(p); a = np.abs(e); w = np.where(a < 12, 1, 12 / np.maximum(a, 1e-9)); c = (w * e * e).sum()
            Jm = np.stack([(res(p + h) - e) / 1e-5 for h in np.eye(7) * 1e-5], 1); A = Jm.T @ (Jm * w[:, None])
            st = np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-9), -Jm.T @ (w * e)); p2 = p + st; e2 = res(p2); c2 = (w * e2 * e2).sum()
            if c2 < c: p = p2; lam = max(lam / 3, 1e-9)
            else: lam = min(lam * 4, 1e6)
        if best is None or c < best[0]: best = (c, p)
p = best[1]; e = proj(p, P) - q; R = rot(*p[:3]); D = 1000 * math.exp(p[3])
print(f'{g} rms {np.sqrt((e ** 2).sum(1).mean()):.1f}px yaw {math.degrees(p[0]):.1f} pitch {math.degrees(p[1]):.1f} roll {math.degrees(p[2]):.1f} dist {D:.0f}mm f {D * math.exp(p[4]):.0f}px')
for n, d in zip(J['pts'], e): print(f'  {n[0]:<16} dx {d[0]:+6.1f} dy {d[1]:+6.1f}')
json.dump({'R': R.tolist(), 'pos': (C - R[2] * D).tolist(), 'f': D * math.exp(p[4]), 'cx': W / 2 + p[5], 'cy': H / 2 + p[6], 'W': W, 'H': H, 'ref': J['ref']}, open(f'refcam/{g}_cam.json', 'w'))
