# Photo camera from the gun itself: vanishing point of the long edges + focal (from a round muzzle's ellipse) + lateral slope. Gives exact photo-px -> gun-mm.
import json, math, numpy as np
class Cam:
    def __init__(s, ref, vp, f, lat, pp, org_px, mmpx0, x0, z0=0., y0=0.):
        # vp: where +rearward long edges meet; lat: image down-slope of the direction toward the viewer; org_px: photo px of the bore axis at the muzzle; mmpx0: photo px per mm there; x0: gun X of the muzzle
        W, H = pp[0] * 2, pp[1] * 2; s.f, s.pp, s.ref = f, pp, ref
        X = -np.array([vp[0] - pp[0], vp[1] - pp[1], f], float); X /= np.linalg.norm(X)
        a, b = 1.0, lat; c = -(X[0] * a + X[1] * b) / X[2]; Y = np.array([a, b, c]); Y /= np.linalg.norm(Y)
        Z = np.cross(X, Y); Z = Z if Z[1] < 0 else -Z                    # up is -y in the image
        s.X, s.Y, s.Z = X, Y, Z; d = f / mmpx0; O = np.array([(org_px[0] - pp[0]) / f * d, (org_px[1] - pp[1]) / f * d, d]); s.T = O - X * x0 - Y * y0 - Z * z0
    def proj(s, x, y, z):
        q = s.T + s.X * x + s.Y * y + s.Z * z; return (s.pp[0] + s.f * q[0] / q[2], s.pp[1] + s.f * q[1] / q[2])
    def ray(s, px, py): return np.array([(px - s.pp[0]) / s.f, (py - s.pp[1]) / s.f, 1.0])
    def at_y(s, px, py, y):                                               # photo px on the plane y = const -> (x, z) mm
        r = s.ray(px, py); A = np.array([s.X, s.Z, -r]).T; q = np.linalg.solve(A, -(s.T + s.Y * y)); return float(q[0]), float(q[1])
    def at_x(s, px, py, x):                                               # photo px on the plane x = const -> (y, z) mm
        r = s.ray(px, py); A = np.array([s.Y, s.Z, -r]).T; q = np.linalg.solve(A, -(s.T + s.X * x)); return float(q[0]), float(q[1])
    def save(s, fn, W, H):                                                # for refcam_render.py / refcam_cmp.py
        B = np.array([s.X, s.Y, s.Z]); pos = -B @ s.T; R = [B[:, 0].tolist(), B[:, 1].tolist(), B[:, 2].tolist()]
        json.dump({'R': R, 'pos': pos.tolist(), 'f': s.f, 'cx': s.pp[0], 'cy': s.pp[1], 'W': W, 'H': H, 'ref': s.ref}, open(fn, 'w'))
