# Legendary Grade prelude = rare_common (anti-slab kit, oloft/belt/kplate, gate-friendly) + shiny metals + energy FX geometry.
# Usage in build_<id>.py:  GID, ASSETS, GLB = 'abd', 'assets_leg_abd', 'abd.glb'; exec(open(.../leg_common.py).read())
# FX parts are named Glow* so they skip the bake and the game drives them (pulse, arcs, sparks: cfg.lfx).
import os, random as _rnd
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

def shiny(tag, body, dark='#24272b', trim='#9a9ea4', seed=0, rough=0.26):
    """Legendary palette: polished painted/plated body, mirror-ish bare steel, polished gunmetal, dark anodised, rubber."""
    M['body'] = worn(tag + '_body', body, None, metal=0.95, rough=rough, wear='#b8bec4', wear_rough=0.14, edge=0.8, patch=0.25, scratch=0.35, dirt=0.35, pits=0.15, gouge=0.15, seed=seed + 1)
    M['gm'] = worn(tag + '_gm', '#3a3e44', '#30343a', metal=1.0, rough=0.28, wear='#c0c4c8', wear_rough=0.14, edge=0.9, patch=0.25, scratch=0.4, dirt=0.35, seed=seed + 2)
    M['an'] = worn(tag + '_an', dark, None, metal=0.85, rough=0.36, wear='#80848a', wear_rough=0.25, edge=0.8, patch=0.25, scratch=0.35, dirt=0.45, seed=seed + 3)
    M['bare'] = worn(tag + '_bare', trim, None, metal=1.0, rough=0.16, wear='#e0e2e4', wear_rough=0.08, edge=0.6, patch=0.2, scratch=0.45, dirt=0.25, seed=seed + 4)
    M['rub'] = worn(tag + '_rub', '#1d1f21', None, metal=0.0, rough=0.8, wear='#45484a', wear_metal=0.0, wear_rough=0.75, edge=0.5, patch=0.3, scratch=0.2, dirt=0.7, grain=0.1, seed=seed + 5)

def energy(key, col, strength=8.0):
    M[key] = simple('E_' + key, col, rough=0.3, emit=col)
    M[key].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = strength
    return M[key]

def bolt(p0, p1, m, seed=0, r=0.7, kinks=9, amp=4.0, fork=True):
    """jagged lightning arc between two mm points (a thin 4-sided tube); optional side fork"""
    R = _rnd.Random(seed); a, b = Vector(p0), Vector(p1); d = b - a
    side = d.cross(Vector((0, 1, 0))); side = side.normalized() if side.length > 1e-6 else Vector((0, 0, 1))
    pts = [a]
    for i in range(1, kinks):
        t = i / kinks; pts.append(a + d * t + side * R.uniform(-amp, amp) + Vector((0, R.uniform(-0.6, 0.6), 0)))
    pts.append(b)
    out = [tube_path('bolt', pts, r, m, 4)]
    if fork and kinks > 4:
        k = R.randint(2, kinks - 3); q = pts[k]; e = q + d.normalized() * d.length * 0.18 + side * R.choice((-1, 1)) * amp * 2.2
        out.append(tube_path('fork', [q, q.lerp(e, 0.5) + side * R.uniform(-2, 2), e], r * 0.7, m, 4))
    return out

def arcs(x0, x1, z0, z1, y, m, n=6, seed=1):
    """a bundle of crackling arcs filling a window (x mm, z mm) at plane y"""
    R = _rnd.Random(seed); out = []
    for i in range(n):
        za, zb = R.uniform(z0, z1), R.uniform(z0, z1)
        out += bolt((x0, y, za), (x1, y, zb), m, seed * 31 + i, r=0.55 + 0.25 * R.random(), kinks=10, amp=(z1 - z0) * 0.22)
    return out

# ---- shared Legendary helpers (from build_ezm): conformed plates on leaning oloft walls, flat boxes, bars ----
def V(px, py, y=0.0): return Vector((X(px), y, Z(py)))
def gbox(n, x0, x1, y0, y1, z0, z1): return _flat_prism(n, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], 'Y', min(y0, y1), max(y0, y1))
def bar(p, q, w):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = max((dx * dx + dy * dy) ** 0.5, 1e-6); nx, ny = -dy / L * w / 2, dx / L * w / 2
    return [(p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), (q[0] - nx, q[1] - ny), (p[0] - nx, p[1] - ny)]
def mkwall(st, crown, sh, belts=()):
    """y of an oloft side wall at (x, z) mm incl. belt insets -> plates/text conform to leaning walls (never float / bury)"""
    def f(x, z):
        prm = None
        for a, b in zip(st, st[1:]):
            if abs(a[0] - b[0]) < 1e-6: continue
            t = (x - a[0]) / (b[0] - a[0])
            if -1e-6 <= t <= 1 + 1e-6: prm = [a[i] + (b[i] - a[i]) * t for i in range(1, 6)]; break
        if prm is None: prm = list(min(st, key=lambda s: abs(s[0] - x))[1:6])
        zt, zb, hw, ct, cb = prm
        R = _osec(hw, zt, zb, ct, cb, crown, sh)[:7]
        y = R[0][0] if z <= R[0][1] else R[-1][0]
        for (y0, z0), (y1, z1) in zip(R, R[1:]):
            if z0 <= z <= z1 and z1 > z0: y = y0 + (y1 - y0) * (z - z0) / (z1 - z0); break
        for zh, zl, ins in belts: y -= ins * min(1.0, max(0.0, (zh - z) / (zh - zl)))
        return y
    return f
def kpw(pts, sgn, wall, t, m, sink=0.35, **kw):
    pl = kplate(pts, sgn, 100.0, t, m, **kw)
    for v in pl.data.vertices:
        d = abs(v.co.y) - 100.0
        v.co.y = sgn * (wall(v.co.x, v.co.z) - sink + d)
    pl.data.update(); return pl
def kpinw(c, sgn, wall, r, m, h=1.8):
    x, z = P(*c); return kpin(c, sgn, wall(x, z) - 0.3, r, m, h)
def textw(s, width, cx_px, z_mm, sgn, wall, lift=0.15):
    """text centred on cx_px, conformed to a wall function"""
    return place(text_mesh(s, width), lambda u, v, sg=sgn: (X(cx_px) - sg * u, sg * (wall(X(cx_px) - sg * u, z_mm + v) + lift), z_mm + v))
