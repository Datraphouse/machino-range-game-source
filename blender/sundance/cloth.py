# Cloth rest shapes, shared by Blender, the texture painter and the game (JSON). Blender axes: metres, Z up, face -Y.
import numpy as np, json, os, sys
def cat(P, n):
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, d[-1], n); out = []
    m = np.gradient(P, d, axis=0)
    for q in t: i = min(max(np.searchsorted(d, q) - 1, 0), len(d) - 2); h = d[i + 1] - d[i]; s = (q - d[i]) / h; out.append((2 * s**3 - 3 * s**2 + 1) * P[i] + (s**3 - 2 * s**2 + s) * h * m[i] + (-2 * s**3 + 3 * s**2) * P[i + 1] + (s**3 - s**2) * h * m[i + 1])
    return np.array(out)
def ell(a, z, d=0.): a = np.radians(a); s, c = np.sin(a), np.cos(a); e = 2 / 2.25; return [(.165 + d) * np.sign(s) * abs(s)**e, -(.124 + d) * np.sign(c) * abs(c)**e, z]
def panel(top, bot, nu, nv, bell=.02, pleat=.0, npl=5, ph=0., phase=0):
    T = cat(top, nu); B = cat(bot, nu); t = np.linspace(0, 1, nv)[:, None, None]; G = T[None] * (1 - t) + B[None] * t
    r = G.copy(); r[..., 2] = 0; r /= np.maximum(np.linalg.norm(r, axis=2, keepdims=True), 1e-6); u = np.linspace(0, 1, nu)[None, :, None]
    G += r * (bell * 4 * t * (1 - t) * .5 + pleat * np.sin(u * npl * 2 * np.pi + ph) * np.clip(t * 1.6, 0, 1)); return G      # [row][col][xyz]
mx = lambda G: G * np.array([-1, 1, 1])
def panels():
    P = {}
    P['coatL'] = panel([ell(a, z) for a, z in ((24, 1.035), (45, 1.045), (68, 1.055), (92, 1.062), (118, 1.068), (142, 1.07), (162, 1.07), (179.4, 1.065))],
        [(.082, -.158, .925), (.108, -.158, .850), (.142, -.150, .775), (.188, -.122, .700), (.232, -.055, .625), (.262, .030, .545), (.266, .110, .445), (.222, .172, .365), (.130, .205, .300), (.016, .214, .230)], 17, 13, .016, .0085, 5, .6)
    P['coatR'] = mx(panel([ell(a, z) for a, z in ((30, 1.040), (48, 1.046), (68, 1.055), (92, 1.062), (118, 1.068), (142, 1.07), (162, 1.07), (179.4, 1.065))],
        [(.094, -.160, .910), (.126, -.162, .820), (.168, -.150, .715), (.214, -.125, .600), (.262, -.075, .490), (.298, -.005, .418), (.288, .085, .405), (.226, .165, .362), (.130, .205, .300), (.016, .214, .230)], 17, 13, .016, .0085, 5, .9))
    P['flapR'] = mx(panel([ell(a, z, -.008) for a, z in ((24, 1.03), (42, 1.035), (60, 1.04), (76, 1.045))], [(.128, -.136, .524), (.170, -.134, .532), (.212, -.122, .546), (.250, -.085, .560)], 6, 11, .010, .004, 1.5, .4))
    P['loinL'] = panel([(.0045, -.142, 1.0), (.028, -.141, 1.0), (.052, -.139, 1.0), (.074, -.134, 1.0)], [(.0045, -.158, .540), (.030, -.157, .563), (.057, -.154, .588), (.084, -.148, .612)], 5, 12, .004, .0016, 1, .5)
    P['loinR'] = mx(P['loinL'])
    P['drapeL'] = panel([ell(a, z, .006) for a, z in ((20, 1.03), (30, 1.035), (40, 1.04), (52, 1.045))], [(.080, -.172, .915), (.108, -.182, .868), (.138, -.172, .880), (.168, -.148, .945)], 8, 8, .012, .017, 1.5, 0.)
    return P
def up(G, k):
    """bicubic (Catmull-Rom) refinement, the same the game does"""
    def ax(A):
        n = A.shape[0]; E = np.concatenate([2 * A[:1] - A[1:2], A, 2 * A[-1:] - A[-2:-1]]); out = []
        for i in range(n - 1):
            for j in range(k): t = j / k; a, b, c, d = E[i], E[i + 1], E[i + 2], E[i + 3]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t**3))
        return np.array(out + [A[-1]])
    return ax(ax(G).transpose(1, 0, 2)).transpose(1, 0, 2)
# atlas rectangles in the 2048 cloth sheet: x, y, w, h (pixels); the back tails get the most room
RECT = dict(coatL=(8, 8, 1000, 1240), coatR=(1040, 8, 1000, 1240), flapR=(8, 1264, 420, 776), loinL=(444, 1264, 300, 776), loinR=(760, 1264, 300, 776), drapeL=(1076, 1264, 420, 380))
