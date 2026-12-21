# Rectangular detachable grenade drums. Exec'd by a launcher's build script right before run(); everything in mm (x fwd, y left, z up).
# The drum is always ONE object ('Drum' / 'SpinCore') + 'Glow*Drum' + 'DecalsDrum' that travel with it, sized from clearance.py.
import os, math, bpy, bmesh
from mathutils import Vector
RDG, RDD = [], []                                                       # glow pieces, decal pieces of the drum
RD_NAME, RD_GLOW, RD_PIV, RD_SH, RD_SY = 'Drum', 'GlowDrum', None, (0, 0, 0), 1.0
def _lin(h): return tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))) + (1.0,)
_worn0 = worn
def worn(name, base, *a, **k):
    m = _worn0(name, base, *a, **k); m.diffuse_color = _lin(base); return m
def raw(V, F, m, b=0):
    me = bpy.data.meshes.new('rd'); me.from_pydata([tuple(v) for v in V], [], F); o = bpy.data.objects.new('rd', me); COL.objects.link(o)
    q = bmesh.new(); q.from_mesh(me); bmesh.ops.recalc_face_normals(q, faces=q.faces); q.to_mesh(me); q.free(); mat(o, m)
    return mat(bevel(o, b, 1), m) if b else o
def hull(L, m, b=0):
    n = len(L[0]); k = len(L); return raw([v for l in L for v in l], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)] + [tuple(range(n)), tuple(range((k - 1) * n, k * n))], m, b)
def oc(hw, zt, zb, ct, cb): return [(hw - ct, zt), (hw, zt - ct), (hw, zb + cb), (hw - cb, zb), (-hw + cb, zb), (-hw, zb + cb), (-hw, zt - ct), (-hw + ct, zt)]
def ind(s, d): return (s[0] - d, s[1] - d, s[2] + d, max(s[3] - .6 * d, .5), max(s[4] - .6 * d, .5))
def bx(st, m, b=0, yc=0.0): return hull([[(x, y + yc, z) for y, z in oc(*s)] for x, s in st], m, b)          # chamfered box through stations
def collar(x0, x1, s, m, e=2.0, b=.4, yc=0.0): return bx([(x0, ind(s, e)), (x0 + e, s), (x1 - e, s), (x1, ind(s, e))], m, b, yc)
def hol(o, s, t, yc=0.0): cut(o, bx([(-1300, ind(s, t)), (300, ind(s, t))], o.data.materials[0], 0, yc)); return o      # open a collar into a frame
def cage(x0, x1, s, t, m, yc=0.0, b=.6):
    o = bx([(x0, s), (x1, s)], m, b, yc); cut(o, bx([(x0 - 9, ind(s, t)), (x1 + 9, ind(s, t))], m, 0, yc)); return o
def pl(pts, y0, y1, m, b=0): return hull([[(x, y, z) for x, z in pts] for y in (y0, y1)], m, b)              # (x, z) outline through y
def plz(pts, z0, z1, m, b=0): return hull([[(x, y, z) for x, y in pts] for z in (z0, z1)], m, b)             # (x, y) outline through z
def ro(pts, d=3.0, n=1):
    out = []
    for i, p in enumerate(pts):
        p, a, c = Vector(p), Vector(pts[i - 1]), Vector(pts[(i + 1) % len(pts)]); u, v = a - p, c - p; r = min(d, u.length * .45, v.length * .45); A, B = p + u.normalized() * r, p + v.normalized() * r
        for k in range(n + 1): t = k / n; out.append(tuple(A * (1 - t) ** 2 + p * 2 * t * (1 - t) + B * t * t))
    return out
def rr(x0, z0, x1, z1, d=3.0, n=1): return ro([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], d, n)
def sp(pts, s, y, t, m, ch=.8, sink=.8):                                 # plate on a side wall with a chamfered lip
    c = Vector((sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))); w = max(abs(p[0] - c.x) for p in pts); h = max(abs(p[1] - c.y) for p in pts)
    q = [(c.x + (x - c.x) * (1 - ch / w), c.y + (z - c.y) * (1 - ch / h)) for x, z in pts]
    return hull([[(x, s * (y - sink), z) for x, z in pts], [(x, s * (y + t - ch * .7), z) for x, z in pts], [(x, s * (y + t), z) for x, z in q]], m)
def win(o, pts, s, y, d): cut(o, pl(pts, s * (y - d), s * (y + 8), o.data.materials[0])); return o
def tb(P_, r, m, n=6, closed=False):
    P_ = [Vector(p) for p in P_]; k = len(P_); V, F = [], []
    for i, p in enumerate(P_):
        a = P_[i - 1] if (i or closed) else p; b = P_[(i + 1) % k] if (i < k - 1 or closed) else p
        d1, d2 = (p - a), (b - p); d1 = d1.normalized() if d1.length else d2.normalized(); d2 = d2.normalized() if d2.length else d1; T = (d1 + d2).normalized(); f = 1 / max(.5, T.dot(d1))
        N = Vector((0, 1, 0)) if abs(T.y) < .9 else Vector((0, 0, 1)); N = (N - T * N.dot(T)).normalized(); B = T.cross(N)
        for j in range(n): an = 2 * math.pi * (j + .5) / n; V.append(p + N * r * math.cos(an) + B * r * f * math.sin(an))
    for i in range(k if closed else k - 1):
        for j in range(n): q = (i + 1) % k; F.append((i * n + j, i * n + (j + 1) % n, q * n + (j + 1) % n, q * n + j))
    if not closed: F += [tuple(range(n)), tuple(range((k - 1) * n, k * n))]
    return raw(V, F, m)
def rim(pts, s, y, r, m): return tb([(x, s * y, z) for x, z in pts], r, m, 6, True)
def ln(pts, s, y, r, m, n=6): return tb([(x, s * y, z) for x, z in pts], r, m, n)
def xl(prof, y, z, m, n=24): return mat(lathe('rl', prof, n, (y, z)), m)                                     # lathe along x, prof = (x, r)
def ngon(cx, cz, r, n, a0=0.0): return [(cx + r * math.cos(a0 + 2 * math.pi * k / n), cz + r * math.sin(a0 + 2 * math.pi * k / n)) for k in range(n)]
def bolt_(x, z, s, y, r, m, m2=None):                                    # washer + socket head on a side wall
    o = [hull([[(a, s * (y - .5), c) for a, c in ngon(x, z, r * 1.45, 14)], [(a, s * (y + .5), c) for a, c in ngon(x, z, r * 1.45, 14)], [(a, s * (y + .9), c) for a, c in ngon(x, z, r * 1.2, 14)]], m2 or m)]
    o.append(hull([[(a, s * (y + .8), c) for a, c in ngon(x, z, r, 6)], [(a, s * (y + 2.0), c) for a, c in ngon(x, z, r, 6)], [(a, s * (y + 2.5), c) for a, c in ngon(x, z, r * .78, 6)], [(a, s * (y + 2.5), c) for a, c in ngon(x, z, r * .5, 6)], [(a, s * (y + 1.5), c) for a, c in ngon(x, z, r * .44, 6)]], m)); return o
def xbolt(x, d, y, z, r, m): return xl([(x - d * .5, 0), (x - d * .5, r), (x + d * 1.5, r), (x + d * 2.2, r * .7), (x + d * 2.2, 0)] if d > 0 else [(x + d * 2.2, 0), (x + d * 2.2, r * .7), (x + d * 1.5, r), (x - d * .5, r), (x - d * .5, 0)], y, z, m, 6)
def gren(x0, x1, y, z, r, mc, mn, mb, n=22, nose=.36):                   # 40 mm round, tail x0 -> nose x1
    L = x1 - x0; xn = x1 - L * nose; o = [xl([(x0, 0), (x0, r * .5), (x0 + 1, r * .52), (x0 + 1, r * .9), (x0 + 1.8, r), (x0 + 4.2, r), (x0 + 5.4, r * .86), (x0 + 7.4, r * .86), (x0 + 9, r * .97), (xn - 6, r * .97), (xn - 5, r * .9), (xn - 3.4, r * .9), (xn - 2.4, r * .97), (xn, r * .95), (xn, 0)], y, z, mc, n)]
    o.append(xl([(xn - .5, 0), (xn - .5, r * .99), (xn + 3.2, r * .99), (xn + 3.8, r * .9), (xn + 3.8, 0)], y, z, mb, n))
    o.append(xl([(xn + 3, 0), (xn + 3, r * .88)] + [(xn + 3 + (x1 - xn - 3) * t, r * .88 * math.sqrt(max(0, 1 - (t * .93) ** 2.3))) for t in (.25, .45, .62, .78, .9, 1)] + [(x1, 0)], y, z, mn, n)); return o
def plate_holes(x0, x1, s, cells, r, m, mr, yc=0.0, e=1.2):              # end plate with open chamber mouths + rims on the x1 face
    o = collar(x0, x1, s, m, e, .3, yc); cut(o, *[cyl('h', (y, z), r, min(x0, x1) - 9, max(x0, x1) + 9, 'X', 24) for y, z in cells]); f = 1 if x1 > x0 else -1
    return [o] + [xl([(x1 - 2, r - 1.6), (x1 - 2, r + 1.8), (x1 + .8, r + 1.8), (x1 + 1.6, r + .9), (x1 + 1.6, r - .6), (x1 - 2, r - 1.6)], y, z, mr, 24) for y, z in cells]
def cbar(xa, xb, y0, y1, w, zc, h, s, m, b=2.2, xa2=None, xb2=None):      # C-shaped side carry handle, legs rooted in the wall at y0
    xa2, xb2 = xa2 if xa2 is not None else xa + 12, xb2 if xb2 is not None else xb - 12
    q = [(xa, y0 - 2), (xa2 - 3, y1), (xb2 + 3, y1), (xb, y0 - 2), (xb - w * 1.2, y0 - 2), (xb2 - 3, y1 - w), (xa2 + 3, y1 - w), (xa + w * 1.2, y0 - 2)]
    return plz([(x, s * y) for x, y in q], zc - h / 2, zc + h / 2, m, b)
def slats(x0, x1, z0, z1, n, s, y, t, m, lean=0.0):                      # ribs across a wall
    w = (x1 - x0) / (n * 1.8); return [sp([(x0 + (x1 - x0) * (k + .5) / n - w / 2 + lean * a, z) for a, z in ((0, z0),)] + [(x0 + (x1 - x0) * (k + .5) / n + w / 2, z0), (x0 + (x1 - x0) * (k + .5) / n + w / 2 + lean, z1), (x0 + (x1 - x0) * (k + .5) / n - w / 2 + lean, z1)], s, y, t, m, .5) for k in range(n)]
def txt(t, w, xc, z, s, y): return place(text_mesh(t, w), lambda u, v: (xc - s * u, s * (y + .15), z + v))
def latch(x, z, s, y, m, m2, w=20, h=11): return [sp(rr(x - w / 2, z - h / 2, x + w / 2, z + h / 2, 2.5), s, y, 2.6, m), sp(rr(x - w / 2 + 3, z - h / 2 + 2.6, x + w / 2 - 6, z + h / 2 - 2.6, 1.6), s, y + 2.4, 2.4, m2, .7)] + [ln([(x - w / 2 + 5 + 2.4 * k, z - h / 2 + 3.4), (x - w / 2 + 5 + 2.4 * k, z + h / 2 - 3.4)], s, y + 5.0, .5, m) for k in range(3)]
def curls(x0, z0, x1, z1, s, y, m, n=2, r=.5):                            # acanthus: S-stem along the long side, one full spiral per bud
    W, H = x1 - x0, z1 - z0; tall = H > W; L, T = max(W, H), min(W, H); M_ = (lambda a, b: (x0 + b, z0 + a)) if tall else (lambda a, b: (x0 + a, z0 + b)); o = []
    R = min(T * .34, L / n * .36)
    for k in range(n):
        c = L * (k + .5) / n; f = 1 if k % 2 else -1; b = T / 2 + f * (T / 2 - R) * .55; sp_ = [M_(c + R * (1 - t / 17) * math.cos(t * .62), b - f * R * (1 - t / 17) * math.sin(t * .62)) for t in range(16)]
        o += [ln(sp_, s, y, r, m, 4), ln([M_(c + R, b), M_(c + R * .9, b + f * R * .7), M_(min(L, c + R * 1.5), T / 2 - f * T * .3)], s, y, r, m, 4), ln([M_(max(0, c - R * 1.45), T / 2 - f * T * .42), M_(c - R * .9, b - f * R * 1.0), M_(c, b - f * R * 1.15)], s, y, r * .8, m, 4)]
    return o
def braidk(x0, x1, z, h, s, y, m, per=11.0, r=.6):                        # interlaced two-cord knot band
    N = max(6, int((x1 - x0) / 2.6)); return [ln([(x0 + (x1 - x0) * i / N, z + f * h * math.sin((x1 - x0) * i / N / per * 2 * math.pi)) for i in range(N + 1)], s, y + (.25 if f > 0 else 0), r, m, 4) for f in (1, -1)]
_finish0 = finish
def finish(O, rootname, par, origins, *a, **k):                         # hook: add the drum's own nodes just before scaling
    if RD_NAME not in O: O[RD_NAME] = build_drum(); par[RD_NAME] = next(n for n in ('Body', 'Receiver') if n in O); origins = dict(origins, **{RD_NAME: Vector(RD_PIV)})
    host = next(n for n in ('Body', 'Receiver', 'Upper') if n in O)
    if RDG: O[RD_GLOW] = join(RD_GLOW, list(RDG)); par[RD_GLOW] = host
    if RDD: O['DecalsDrum'] = join('DecalsDrum', [mat(o, M['decal']) for o in RDD]); par['DecalsDrum'] = host
    for n in (RD_NAME, RD_GLOW, 'DecalsDrum'):
        if n in O and (any(RD_SH) or RD_SY != 1):
            for v in O[n].data.vertices: v.co += Vector(RD_SH); v.co.y *= RD_SY
    log('RDRUM tris', sum(len(p.vertices) - 2 for p in O[RD_NAME].data.polygons)); return _finish0(O, rootname, par, origins, *a, **k)
