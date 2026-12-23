from mathutils import Vector
# WICKED BUSTER over-under hand cannon (game id wkb, build id wbx). Traced through the solved photo camera (refcam/wbx_vp.py) on Uncommon Grade/Wicked Buster.jpg. Maker marks are our own.
# Moving: Cylinder, Trigger.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'wbx_vp.py'"))
R, ZT = 15.5, 0.0
import numpy as _np
YC, YS, YB, YL, YP, YV, YR_, YG, YO, YK = 20.0, 19.0, 21.0, 18.0, 24.0, 23.0, 20.0, 13.0, 16.6, 15.5
_ct1 = cut
def cut(o, *cs, op='DIFFERENCE'):                                                         # booleans copy the slot NUMBER, so line the cutter's slots up with the body's: cut floors get their own colour
    for c in cs:
        m = c.data.materials[0] if len(c.data.materials) else None
        if m is None or op != 'DIFFERENCE': continue
        L = list(o.data.materials)
        if m not in L: o.data.materials.append(m); L.append(m)
        k = L.index(m); c.data.materials.clear(); [c.data.materials.append(q) for q in L]; c.data.polygons.foreach_set('material_index', [k] * len(c.data.polygons)); c.data.update()
    return _ct1(o, *cs, op=op)
_yp0, _rc0 = yprism, rcut
def yprism(Q, y0, y1, m): return fix_(mat(_yp0(Q, y0, y1, m), m))                         # the cutter keeps its own colour on the cut floor
def rcut(L, r0, r1, m): return mat(_rc0(L, r0, r1, m), m)
def txr(st, a, b, Y, s, m, h):                                                            # text whose baseline follows the traced slope
    p, q = CAM.at_y(*a, Y), CAM.at_y(*b, Y); w = math.hypot(q[0] - p[0], q[1] - p[1]); e = CAM.proj(p[0] - w, Y, p[1]); o = tx(st, a, e, Y, s, m, h); an = math.atan2(q[1] - p[1], p[0] - q[0]); c = at3(p[0], 0, p[1]); d = at3(p[0] - 1, 0, p[1]).x - c.x
    for w_ in o.data.vertices: dx, dz = (w_.co.x - c.x) * d, w_.co.z - c.z; w_.co.x = c.x + (dx * math.cos(an) - dz * math.sin(an)) * d; w_.co.z = c.z + dx * math.sin(an) + dz * math.cos(an)
    return o
def hs(H): return H + [(-y, z) for y, z in H[::-1]]
def hull(P_, m):                                                                          # convex hull of (u, v, y) points, mirrored left/right
    b = bmesh.new()
    for u, v, y in P_:
        p = at_px(u, v, y)
        for s in (1, -1): b.verts.new(mir(p, s))
    r_ = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=list({g for g in r_['geom_interior'] + r_['geom_unused'] if isinstance(g, bmesh.types.BMVert)}), context='VERTS'); bmesh.ops.dissolve_limit(b, angle_limit=.02, verts=b.verts, edges=b.edges); me = bpy.data.meshes.new('hull'); b.to_mesh(me); b.free(); o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o); return fix_(mat(o, m))
_B = _np.array([CAM.X, CAM.Y, CAM.Z]); _O = -_B @ CAM.T
def onc(u, v, r):                                                                         # photo px -> (x, angle) on a round body, angle from the near side upwards
    d = _B @ CAM.ray(u, v); a = d[1] ** 2 + d[2] ** 2; b = _O[1] * d[1] + _O[2] * d[2]; c = _O[1] ** 2 + _O[2] ** 2 - r * r; t = (-b - math.sqrt(max(0, b * b - a * c))) / a; q = _O + d * t; return float(q[0]), math.atan2(q[2], q[1])
def rs(xa, xb, a0, a1, r, k, n=5):                                                        # rounded slot in (x, angle); k = corner radius mm
    h = k / r; c = [(xa - k, a1 - h, 90, 0), (xa - k, a0 + h, 0, -90), (xb + k, a0 + h, -90, -180), (xb + k, a1 - h, 180, 90)]; return [(x + k * math.cos(math.radians(t0 + (t1 - t0) * i / n)), a + h * math.sin(math.radians(t0 + (t1 - t0) * i / n))) for x, a, t0, t1 in c for i in range(n + 1)]
def arcs(t):                                                                              # angle from the top (deg) -> both sides
    a = math.radians(90 - t); return [a, math.pi - a]
def field(T, P_, s, m, du, dv, r, h, sl, sk=.62):
    def inn(u, v):
        c = False; n = len(P_)
        for i in range(n):
            (a, b), (c_, d) = P_[i], P_[(i + 1) % n]
            if (b > v) != (d > v) and u < (c_ - a) * (v - b) / (d - b) + a: c = not c
        return c
    us = [q[0] for q in P_]; vs = [q[1] for q in P_]; out = []; j = 0; v = min(vs)
    while v < max(vs):
        u = min(us) + (du / 2 if j % 2 else 0)
        while u < max(us):
            w = v + sl * (u - min(us))
            if all(inn(u + a * r, w + b * r) for a, b in ((1.1, 0), (-1.1, 0), (0, 1.1), (0, -1.1))):
                k = [hit(T, u + a * r, w + b * r) for a, b in ((-1, 0), (0, -sk), (1, 0), (0, sk))]
                if all(e[0] is not None for e in k) and max((k[0][0] - e[0]).length for e in k) < r * 3: n = k[0][1]; k = [e[0] for e in k]; c0 = sum(k, Vector()) / 4; V = [tuple(mir(e, s)) for e in k] + [tuple(mir(c0 + (e - c0) * .5 + n * h, s)) for e in k]; out.append(fix_(_mesh('st', V, [(4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], m)))
            u += du
        v += dv; j += 1
    return out

def densc(L, k=9.0): return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for a, b in zip(L, L[1:] + L[:1]) for n in [max(1, int(math.dist(a, b) / k))] for i in range(n)]
def bar(L, Y, ch, m, r=1.0, y=0.0): return cq(L, Y, Y, ch, m, r=r)
def hose(L, r, m, rid=0.0, per=3.0, n=12, step=2.0):                                      # smooth tube through (u, v, y) points; rid = height of the coil ridges
    A = [at_px(*q) for q in L]; A = [A[0] * 2 - A[1]] + A + [A[-1] * 2 - A[-2]]; C = []
    for i in range(1, len(A) - 2):
        a, b, c, d = A[i - 1:i + 3]; k = max(2, int((c - b).length / step))
        for j in range(k + (i == len(A) - 3)): t = j / k; C.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    V = []; F = []; N = None; D = 0
    for i, p in enumerate(C):
        T = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); N = (N - T * N.dot(T)).normalized() if N else T.orthogonal().normalized(); B_ = T.cross(N); D += (p - C[i - 1]).length if i else 0; q = r + (rid if int(D / (per / 2)) % 2 else 0)
        V += [tuple(p + (N * math.cos(2 * math.pi * k / n) + B_ * math.sin(2 * math.pi * k / n)) * q) for k in range(n)]
    for i in range(len(C) - 1): F += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(C) - 1) * n, len(C) * n))]; return fix_(_mesh('hose', V, F, m))
def twin_(o, s=-1):                                                                       # mirrored copy on the far side
    q = o.copy(); q.data = o.data.copy(); bpy.context.collection.objects.link(q)
    for v in q.data.vertices: v.co.y *= -1
    q.data.flip_normals(); return q
def rod(u0, u1, vt, vb, u, m, y=0.0, k=0.0, n=40):                                        # round bar along the bore through the silhouette (vt, vb) seen at u
    a, b = Zn(u, vt, y), Zn(u, vb, y); z, r = (a + b) / 2, abs(a - b) / 2 + k; x0, x1 = Xn(u0, (vt + vb) / 2, y), Xn(u1, (vt + vb) / 2, y); return lx(y, z, [(x0, .5), (x0, r - .8), (x0 - .8, r), (x1 + .8, r), (x1, r - .8), (x1, .5)], m, n)
def paint(T, rows, s, m, h=.12, nu=4, nv=4):                                              # painted band: rows of (u left, u right, v[, v right]) draped on the body
    R = []; V = []
    for a, b in zip(rows, rows[1:]): R += [[a[k] + (b[k] - a[k]) * j / nv if k < 3 else (a[3] if len(a) > 3 else a[2]) + ((b[3] if len(b) > 3 else b[2]) - (a[3] if len(a) > 3 else a[2])) * j / nv for k in range(4)] for j in range(nv)]
    a = rows[-1]; R.append([a[0], a[1], a[2], a[3] if len(a) > 3 else a[2]]); L = None; F = []
    for r in R:
        for i in range(nu + 1):
            e = hit(T, r[0] + (r[1] - r[0]) * i / nu, r[2] + (r[3] - r[2]) * i / nu); V.append(None if e[0] is None else tuple(mir(e[0] + e[1] * h, s)))
    n = nu + 1
    for j in range(len(R) - 1):
        for i in range(nu):
            q = [j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i]
            if all(V[k] is not None for k in q) and max((Vector(V[q[0]]) - Vector(V[k])).length for k in q[1:]) < 25: F.append(q if s > 0 else q[::-1])
    return _mesh('pt', [v or (0, 0, 0) for v in V], F, m) if F else None
def hexp(u, v, w, h): return [(u - w, v + .09 * w), (u - w / 2, v - h + .045 * w), (u + w / 2, v - h - .045 * w), (u + w, v - .09 * w), (u + w / 2, v + h - .045 * w), (u - w / 2, v + h + .045 * w)]
BZ = -40.2
XU = lambda u, v=350, y=0: Xn(u, v, y)
def cr(L, n=2, k=.25):                                                                     # corner-cut smoothing of a closed px outline (short corners only)
    for _ in range(n): L = [q for a, b in zip(L, L[1:] + L[:1]) for d in [math.dist(a, b)] for t in [min(k, 6.0 / max(d, .01))] for q in ((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), (b[0] - (b[0] - a[0]) * t, b[1] - (b[1] - a[1]) * t))]
    return L
def dome(W, zt, zb, h, n=9, p=.75): return hs([(W * math.sin(math.pi / 2 * i / n) ** p, zt - h + h * math.cos(math.pi / 2 * i / n) ** p) for i in range(1, n + 1)] + [(W, zb + 2), (W - 2, zb)])
def vloft(ST, m, n=44, e=.62):                                                               # rounded upright body: (v, u front, u back, half width) rings
    V = []; F = []; g = lambda c: math.copysign(abs(c) ** e, c)
    for v, u0, u1, W in ST:
        a, b = (Xn(u0, v, 0), Zn(u0, v, 0)), (Xn(u1, v - .06 * (u1 - u0), 0), Zn(u1, v - .06 * (u1 - u0), 0))
        for i in range(n): t = 2 * math.pi * i / n; k = (1 - g(math.cos(t))) / 2; V.append(tuple(at3(a[0] + (b[0] - a[0]) * k, W * g(math.sin(t)), a[1] + (b[1] - a[1]) * k)))
    for j in range(len(ST) - 1): F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(ST) - 1) * n, len(ST) * n))]; return fix_(_mesh('vl', V, F, m))
def ycm(a, b, r, s, y0, y1, m, n=48): return lathe3(at3(a, s * y0, b), at3(a, s * y1, b), [(0, .3), (0, r), (.9, r), (1, r - .4), (1, .3)], m, n)
def oncz(u, v, r, zc):                                                                    # px -> (x, angle) on a round body whose axis is at height zc
    d = _B @ CAM.ray(u, v); o1, o2 = _O[1], _O[2] - zc; a = d[1] ** 2 + d[2] ** 2; b = o1 * d[1] + o2 * d[2]; c = o1 ** 2 + o2 ** 2 - r * r; t = (-b - math.sqrt(max(0, b * b - a * c))) / a; q = _O + d * t; return float(q[0]), math.atan2(q[2] - zc, q[1])
def Us(o_, i_): return o_ + [(-y, z) for y, z in o_[::-1]] + [(-y, z) for y, z in i_] + i_[::-1]
def ipl(L, x): return float(_np.interp(-x, [-q[0] for q in L], [q[1] for q in L]))
def sqr(W, zt, zb, e=.66, n=48):
    g = lambda c: math.copysign(abs(c) ** e, c); return [(W * g(math.cos(2 * math.pi * i / n)), (zt + zb) / 2 + (zt - zb) / 2 * g(math.sin(2 * math.pi * i / n))) for i in range(n)]
def addp(p, *q):
    for o in q: p += [o] if o is not None else []
def inside(P, u, v):
    c = False
    for (a, b), (d, e) in zip(P, P[1:] + P[:1]):
        if (b > v) != (e > v) and u < (d - a) * (v - b) / (e - b) + a: c = not c
    return c
def bar(a, b, r, m, n=12): return lathe3(at3(*a), at3(*b), [(0, .2), (0, r), (1, r), (1, .2)], m, n)
def sol(y, z, x0, x1, r, m, n=48): return xprism([(y + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], x0, x1, m)
def hatch(P, Y, s, m, step, ang, r, h=.05):                                                 # parallel raised threads clipped to a traced outline
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); cu = sum(q[0] for q in P) / len(P); cv = sum(q[1] for q in P) / len(P); R_m = max(math.hypot(q[0] - cu, q[1] - cv) for q in P); out = []; k = -int(R_m / step)
    while k * step <= R_m:
        run = []
        for i in range(int(2 * R_m) + 1):
            t = i - R_m; u, v = cu + t * ca - k * step * sa, cv + t * sa + k * step * ca
            if inside(P, u, v): run.append((u, v))
            else:
                if len(run) > 3: out.append(Lz([run[0], run[-1]], Y, s, m, r))
                run = []
        if len(run) > 3: out.append(Lz([run[0], run[-1]], Y, s, m, r))
        k += 1
    return [q for q in out if q is not None]
def hexes(P, Y, s, m, R, r):
    out = []; us = [q[0] for q in P]; vs = [q[1] for q in P]; i = 0; u = min(us)
    while u < max(us):
        v = min(vs) + (R * .866 if i % 2 else 0)
        while v < max(vs):
            c = [(u + R * .9 * math.cos(math.pi / 3 * k), v + R * .9 * math.sin(math.pi / 3 * k)) for k in range(6)]
            if all(inside(P, *q) for q in c): out.append(Lz(c + [c[0]], Y, s, m, r))
            v += R * 1.732
        u += R * 1.5; i += 1
    return [q for q in out if q is not None]
def tri(P): return [(round(a, 3), round(b, 3)) for a, b in P]
ZC, RC = -16.0, 30.0                                                                       # cylinder axis height and radius, ZL launcher tube axis
ZL = -81.0
def build_nose():
    S, D, K, E = M['stl'], M['dk'], M['blk'], M['edg2']; p = []; xe = Xn(125, 320, 12.3)
    pr = lambda e=0: hs([(7.4 - e, 27.0 - e), (10.2 - e, 26.0 - e), (12.3 - e, 22.4 - e), (12.3 - e, -6.6 + e), (10.6 - e, -11.4 + e), (8.6 - e, -12.6 + e)])
    b = rloft([(-.4, pr(.8)), (-1.2, pr()), (xe + .5, pr()), (xe, pr(.5))], S); cut(b, sol(0, 0, 4, -40, 8.6, K)); p.append(b); T = tree(b)
    p.append(lx(0, 0, [(-34, 7.6), (1.0, 7.6), (1.6, 8.1), (1.6, 10.1), (.9, 10.8), (-3.6, 10.8), (-3.6, 9), (-34, 9)], M['brl'], 72)); p.append(lx(0, 0, [(-33, .3), (-33, 8), (-34, 8), (-34, .3)], K, 40))
    for s in (1, -1): p += bl(112.7, 370.6, 12.3, s, 1.0, .1, D); addp(p, lnC(T, [(44, 262), (46, 392)], s, E, .22, .05, 4), lnC(T, [(122.4, 252), (124.6, 390)], s, E, .2, .05, 4))
    p.append(xprism(hs([(5.5, 29.0), (5.5, 26)]), -1.2, Xn(745, 231, 5.5), S)); p.append(xprism(hs([(4.2, 29.5), (4.8, 29.2), (4.8, 28)]), -6, Xn(745, 231, 5.5), S))
    r = cq([(38, 236), (38.5, 224), (41, 221), (202, 219.5), (250, 234), (250, 237), (38, 238)], 2.6, 2.6, .5, S); p.append(r); p.append(xprism(hs([(6.2, 30.0), (6.2, 26.4)]), -1.0, -5.4, D))
    return J('Nose', [q for q in p if q])
def build_slide():
    O, S, D, K, E, W, G = M['olv'], M['stl'], M['dk'], M['blk'], M['edgo'], M['wht'], M['gry']; p = []; Y = 13.6
    lo = [(129, 271), (340, 291.5), (430, 302), (445, 306), (458, 313), (470, 323), (480, 336), (488, 351), (493, 366), (495.5, 375.4), (800, 352), (805.6, 346)]; bz = [(Xn(u, v, Y), Zn(u, v, Y)) for u, v in lo]
    def sec(x, zb, e=0): z = min(zb, 21.0); return hs([(5.4 - e, 28.6 - e), (8.8 - e, 27.4 - e), (11.4 - e, 25.0 - e), (12.9 - e, max(21.6, z + .4)), (Y - e, max(18.4, z + .2) if z < 18.2 else z + .2), (Y - e, z), (Y - 2.4 - e, z - (1.4 if z < 10 else .1))])
    xs = [q[0] for q in bz]; xx = sorted({round(q, 2) for q in xs} | {round(xs[0] - 1 - 9.6 * i, 2) for i in range(12)}, reverse=True); xx = [x for x in xx if xs[-1] <= x <= xs[0]]
    a = rloft([(x, sec(x, ipl(bz, x), .5 if x == xx[0] else 0)) for x in xx], O); p.append(a); T = tree(a)
    x1, x2 = Xn(806, 300, Y) + .6, Xn(995, 262, Y); zb = Zn(900, 273.6, Y); b = rloft([(x1, sec(0, zb)), (x2 + 3, sec(0, zb)), (x2, hs([(5, 26), (8, 25), (10.6, 22.6), (12, 20), (12.8, 18), (12.8, zb), (11, zb - .1)]))], O); p.append(b); Tb = tree(b)
    # slotted steel side panel
    q = cq([(130, 262), (486, 268), (486, 338), (300, 344), (131, 352)], 12.4, 12.4, .3, G)
    for L in ([(163, 286), (167, 282.4), (189, 284.4), (195, 289), (231, 331), (228, 337.4), (207, 338.4), (202, 335)], [(215, 291.6), (218, 287.4), (238.5, 289.4), (246, 295), (275.5, 330), (273, 335), (251, 336), (246, 332)], [(263, 295.6), (266.6, 292), (286, 294), (292, 298), (318.7, 326), (316, 332.6), (296, 333.6), (291, 330)], [(311, 300.7), (314.6, 297), (335, 299), (341.6, 304), (359.7, 324.5), (357, 331), (336, 332.4), (331, 328)], [(357, 304), (361, 301), (428, 307.5), (433.4, 311), (439.6, 322), (437, 327.6), (380, 330.4), (375, 327)]):
        for s in (1, -1): side2(q, RP(L, 12.4), 9.4, s, K); addp(p, Lz(L + [L[0]], 12.45, s, M['edg2'], .28))
    p.append(q); q = cq([(131, 349), (470, 331.6), (484, 331), (484, 342), (155, 357.6), (138, 361)], 13.2, 13.2, .7, S); p.append(q)
    for s in (1, -1): p.append(cq([(131.6, 349.6), (154, 348.6), (154, 357.4), (138, 361), (132, 356)], 13.5, .6, .2, M['blu'], r=.6, y=s * 13)); addp(p, Lz([(140, 347.6), (470, 331.8)], 13.25, s, M['edg2'], .25))
    p.append(rloft([(Xn(131, 372, 12), sqr(12.2, -1.6, -12.0)), (Xn(486, 360, 12), sqr(12.2, -1.6, -12.0))], M['brl'])); p.append(xprism(hs([(8.4, -10), (8.4, -19.4)]), -24.1, Xn(640, 392, 8.4), D)); p.append(xprism(hs([(8.8, -11), (8.8, -20)]), Xn(127, 400, 8.4), Xn(127, 400, 8.4) - 1, S))
    for s in (1, -1):
        for R in ([(275, 283, 244), (285, 294, 258)], [(339, 347, 243.4), (350, 358, 257)], [(402, 410, 242.6), (412, 420, 255.6)]): addp(p, paint(T, R, s, M['blu']))
        for R in ([(286, 297, 243.6), (297, 307.6, 258)], [(304, 315, 243.4), (317, 328, 258)], [(349, 360, 242.6), (360, 371, 257)], [(370, 381, 241.6), (383, 393.6, 256)], [(413, 424, 241.4), (424, 434.6, 255.4)], [(433, 444, 241), (447, 458, 255)]): addp(p, paint(T, R, s, K))
        addp(p, paint(T, [(463.6, 537, 238), (466, 543, 246), (470, 546, 255.4)], s, M['blu']), paint(T, [(531, 537, 238), (536, 543, 246), (539, 546, 255)], s, K))
        addp(p, lnC(T, [(463, 238.4), (466, 247), (470, 256), (545, 254)], s, E, .24, .05, 3), lnC(T, [(275, 243.6), (287, 258.4), (308, 258.6)], s, E, .16, .04, 3))
        addp(p, lnC(T, [(429, 290), (455, 293.4), (680, 281.4), (699, 251), (692, 238)], s, E, .6, .3, 4), lnC(T, [(468, 316), (490, 299), (560, 296), (804, 286)], s, K, .34, .03, 4), lnC(T, [(490, 300.2), (804, 287.2)], s, E, .16, .04, 4), lnC(T, [(131, 270), (340, 290.6), (428, 301), (446, 305.4), (459, 312.6), (471, 322.6), (481, 335.6), (489, 351), (494, 367)], s, E, .3, .08, 4), lnC(T, [(499, 374), (798, 351)], s, E, .2, .05, 5), lnC(Tb, [(812, 276.6), (992, 268.4)], s, E, .24, .06, 5))
        for u, v in ((757.5, 304.5), (776.5, 303.6), (757.5, 329), (776, 328)): p += bl(u, v, Y, s, 1.9, .4, G)
        p += bl(281, 274, Y - .4, s, 1.7, .5, G) + bl(983.4, 259, Y - .2, s, 1.6, .5, G); p.append(tx('7705-WKB-3', (598, 315.6), (676, 308), Y, s, W, 4.6))
        for k in (0, 1, 2): p.append(plt(RP([(713, 312 + 11 * k), (734 - 4 * k, 298 + 11 * k), (731 - 4 * k, 308 + 11 * k), (713, 321 + 11 * k), (695 + 4 * k, 310 + 11 * k), (691 + 4 * k, 300 + 11 * k)], Y), s, Y - .1, W, .3))
        p.append(plt(RP([(713, 293), (717.6, 299), (713, 306), (708.4, 299.4)], Y), s, Y - .1, W, .3))
    p.append(cq([(500, 300), (990, 262), (990, 256), (500, 290)], 9, 9, .4, D))
    return J('Slide', [q for q in p if q])
def build_box():
    O, G, D, K, E, H, S = M['olv'], M['gry'], M['dk'], M['blk'], M['edgo'], M['hex'], M['stl']; p = []; Y = 16.6
    # front plate
    f = lambda e: hs([(10 - e, -18.6 - e), (14.2 - e, -19.6 - e), (16.6 - e, -23 - e), (16.6 - e, -48 + e), (14 - e, -53 + e), (10 - e, -54 + e)]); xf = -11.8; xp = Xn(104, 480, 16.6)
    b = rloft([(xf, f(1.0)), (xf - 1.0, f(0)), (xp + .6, f(0)), (xp, f(.6))], D); w = [CAM.at_x(u, v, xf) for u, v in ((67, 463.4), (82.4, 466), (83, 497.4), (69, 490))]; cut(b, xprism([(a, z) for a, z in w], xf + 2, xf - 1.4, G)); p.append(b)
    for u, v in ((61, 432), (84, 440), (65, 515), (89, 529)): a, z = CAM.at_x(u, v, xf); p += [lathe3(at3(xf - .4, a, z), at3(xf + .5, a, z), [(0, .3), (0, 2.6), (.8, 2.6), (1, 2.2), (1, 1.3), (.6, 1.3), (.6, .3)], G, 24), lathe3(at3(xf - .4, a, z), at3(xf + .28, a, z), [(0, .3), (0, 1.35), (1, 1.35), (1, .3)], K, 12)]
    tl = [(108, 415.6), (300, 402.6), (610, 382.6), (628, 385), (645, 401), (707, 465.4), (711.6, 474), (710, 483)]; tz = [(Xn(u, v, 14), Zn(u, v, 14)) for u, v in tl]; bl_ = [(108, 550.4), (250, 541), (640, 492), (710, 484.6)]; bz = [(Xn(u, v, 14), Zn(u, v, 14)) for u, v in bl_]
    def sec(x, e=0): zt, zb = ipl(tz, x) - e, ipl(bz, x) + e; h = max(1.2, (zt - zb)); k = min(1, h / 16); return hs([(10.4 - e, zt), (14.2 - e, zt - .9 * k), (16 - e, zt - 2.6 * k), (Y - e, zt - 5 * k), (Y - e, zb + 4 * k), (14.6 - e, zb + .9 * k), (10 - e, zb)])
    xs = sorted({round(q[0], 2) for q in tz} | {round(tz[0][0] - 12 * i, 2) for i in range(1, 17)}, reverse=True); xs = [x for x in xs if x >= tz[-1][0]]; o = rloft([(x, sec(x, .5 if x == xs[0] else 0)) for x in xs], O)
    for s in (1, -1): side2(o, RP([(651, 490), (652, 474), (656, 463), (662, 459), (668, 462), (669.4, 470), (664, 486), (655, 492)], Y), Y - 3, s, K)
    p.append(o); T = tree(o)
    PG = [(243, 474), (244, 450), (248, 439), (255, 432.6), (263, 430), (505, 408.4), (514, 412), (522, 424), (312, 464), (250, 473)]; PH = [(189, 543), (192, 518), (199, 496), (209, 484.6), (230, 475.4), (312, 463), (545, 420), (560, 430), (560, 508), (320, 533)]; PA = [(524, 421), (590, 407.6), (612, 408), (626, 415), (636, 430), (641, 450), (640, 474), (632, 491), (560, 500)]
    for s in (1, -1):
        for P, m, h in ((PG, G, .5), (PH, H, .7), (PA, G, .5)): p.append(cq(P, Y + h, .9, .3, m, r=.8, y=s * (Y + h - .9)))
        p += hexes([(196, 541), (198, 512), (206, 492), (232, 479), (312, 467), (520, 428), (520, 440), (430, 456), (360, 464), (336, 490), (288, 494), (280, 530)], Y + .7, s, K, 5.6, .16)
        addp(p, Lz([(244, 446), (249, 437), (263, 430), (505, 408.4), (514, 412)], Y + .5, s, E, .28), Lz([(194, 514), (200, 495.6), (210, 484.8), (230, 476), (312, 463.6), (520, 425)], Y + .7, s, M['edg2'], .24), lnC(T, [(112, 420), (120, 545)], s, E, .3, .06, 4), lnC(T, [(628, 386), (646, 403), (706, 465.6), (710, 474)], s, E, .34, .08, 4), lnC(T, [(114, 549), (186, 543)], s, E, .24, .05, 4))
        for q in (Lz([(651, 490), (652, 474), (656, 463), (662, 459), (668, 462)], Y + .05, s, E, .28),): addp(p, q)
    return J('Box', [q for q in p if q])
def build_arm():
    S, G, D, K, E, C = M['stl'], M['gry'], M['dk'], M['blk'], M['edg2'], M['cab']; p = []
    A = [(290, 492), (339, 491), (366, 464), (430, 459), (436, 470), (436, 522), (420, 523), (343, 530), (332, 539), (313, 540), (320, 530), (321, 516), (314, 507.6), (306, 510), (301, 521), (298, 533), (293, 539.6), (274, 539.6), (272, 533), (281, 520), (285, 500)]
    B = [(424, 455), (506, 438), (514, 442), (518, 454), (520, 466), (536, 464), (554, 450), (566, 438), (560, 429), (563, 423), (608, 418.6), (612, 430), (604, 443), (591, 452), (587.5, 462), (587.5, 486), (520, 494), (466, 500), (461, 508), (459, 526), (450, 532), (423, 534), (431, 524), (434, 466)]
    for s in (1, -1):
        a = cq(A, 20.6, 2.6, .9, S, r=1, y=s * 18.0); side2(a, RP([(362.6, 492), (365, 486), (376, 474), (420, 470), (420, 475), (379, 479), (368, 493)], 20.6), 19.2, s, K); p.append(a)
        p.append(cq([(349, 528), (411, 522), (416, 541), (350, 546)], 18.6, 1.4, .3, D, r=.6, y=s * 17.2)); p += [Lz([(u, 531 - .08 * (u - 350)), (u, 545 - .06 * (u - 350))], 18.6, s, K, .3) for u in (364, 367, 381, 384)]
        b = cq(B, 22.2, 3.2, 1.0, S, r=1, y=s * 19.0); side2(b, RP([(551, 474), (575.6, 471), (574.6, 478), (550, 481)], 22.2), 21.2, s, K); side2(b, RP([(422, 479), (434, 478), (434, 489), (422, 489)], 22.2), 20.8, s, K) if 0 else None; p.append(b)
        addp(p, Lz([(452, 451), (459, 463)], 22.25, s, K, .5), Lz([(500, 441), (508, 452)], 22.25, s, K, .5), Lz([(287, 498), (290.4, 493), (339, 492), (366.4, 465), (428, 460.4)], 20.4, s, E, .3), Lz([(435, 466), (506, 440)], 22.2, s, E, .3), Lz([(566, 425), (607, 420.6)], 22.2, s, E, .25), Lz([(467, 500), (520, 493.4), (586, 485)], 22.0, s, E, .22))
        p += bl(579.6, 432.4, 22.2, s, 2.1, .7, G) + bl(604.6, 429.6, 22.2, s, 2.1, .7, G) + bl(511, 484, 22.2, s, .5, .1, K) + bl(511, 489, 22.2, s, .5, .1, K); p.append(cq([(462, 503), (592, 488), (599, 500), (590, 507), (462, 521)], 18.4, 2, 1.2, D, r=.8, y=s * 16.4))
        for L, r in (([(516, 442, 20), (530, 424, 19.4), (541, 404, 18), (552, 384, 12), (558, 366, 9)], 1.15), ([(518, 449, 20), (532, 445, 20), (546, 430, 19.6), (556, 404, 18), (568, 381, 14), (590, 377.6, 13.6), (615, 383, 14), (632, 396, 15), (652, 408, 15)], 1.25), ([(518, 458, 20), (540, 453, 20), (556, 440, 20), (566, 430, 19)], 1.2), ([(598, 450, 19.5), (614, 460, 20), (625, 477, 20.4), (629.4, 498, 20.4), (638, 513, 20.4), (670, 516, 20)], 1.3), ([(592, 468, 19.5), (608, 476, 20), (617, 494, 20.6), (621, 516, 20.6), (634, 529, 20.6), (670, 529.6, 20)], 1.3), ([(588, 477, 19), (598, 489, 19), (600, 503, 18.4), (590, 514, 16)], 1.2)):
            h = hose([(u, v, y) for u, v, y in L], r, C, 0, 3, 12, 1.2); p.append(h if s > 0 else twin_(h)); 
            if s < 0: bpy.data.objects.remove(h, do_unlink=True)
    return J('Arm', [q for q in p if q])
def build_mid():
    G, S, D, K, E = M['gry'], M['stl'], M['dk'], M['blk'], M['edg2']; p = []
    a = cq([(648, 407), (655, 395), (662, 391), (735, 387), (740.4, 391), (741.4, 411), (750, 413), (751, 440), (743, 478), (738, 486), (700, 488), (640, 420)], 15.6, 15.6, 1.4, G, r=1)
    for s in (1, -1): side2(a, RP([(709, 446), (738, 444), (738, 455), (710, 458)], 15.6), 14.2, s, K)
    p.append(a); T = tree(a); c = CAM.at_y(719.6, 421, 15.6)
    for s in (1, -1):
        p += [ycm(c[0], c[1], 3.1, s, 15, 15.75, E, 40), ycm(c[0], c[1], 2.8, s, 15, 15.8, K, 40)]; p += [Lz([(714 + 3.7 * k, 446.6 - .3 * k), (714 + 3.7 * k, 456 - .3 * k)], 14.6, s, M['wht'], .3) for k in range(5)]; addp(p, Lz([(657, 395.6), (663, 391.6), (735, 387.8)], 15.4, s, E, .24))
    p.append(cq([(590, 372), (800, 356), (800, 400), (600, 402)], 9, 9, .6, K)); xa, xb = Xn(631, 375, 11), Xn(664, 373, 11); zs = Zn(648, 375, 11) + 0; p.append(lx(0, zs, [(xa, .4), (xa, 10.6), (xb, 10.6), (xb, .4)], D, 40)) if 0 else None
    for s in (1, -1):
        zr = Zn(690, 371.6, 11.6); y = s * 8.6; q = lx(y, zr, [(xa, .3), (xa, 2.9), (xb, 2.9), (xb, .3)], D, 24); p.append(q)
        for k in range(2): p.append(hose([(631 + 33 * t / 40, 375.2 - 2.0 * t / 40, 8.6) for t in (0, 40)], .2, S, 0, 3, 6, 2)) if 0 else None
        for i in range(9): x = xa + (xb - xa) * (i + .5) / 9; p.append(lx(y, zr, [(x + .45, 2.7), (x + .45, 3.3), (x - .45, 3.3), (x - .45, 2.7)], S, 24))
        p.append(lx(y, zr, [(xb, .3), (xb, 1.5), (Xn(716, 369, 11), 1.5), (Xn(719, 369, 11), 1.0), (Xn(719, 369, 11), .3)], G, 20))
    b = cq([(752, 366), (794, 359), (798, 363), (798.6, 494), (772, 501), (753, 499), (738, 484), (741, 458), (756, 428)], 19.4, 19.4, 2.6, S, r=1)
    for s in (1, -1): side2(b, RP([(760, 377), (768.4, 376), (768.4, 386), (760, 387)], 19.4), 18.4, s, K)
    p.append(b)
    for s in (1, -1): p += [Lz([(762 + 2.4 * k, 378), (762 + 2.4 * k, 385.6)], 18.8, s, G, .22) for k in range(3)]; p += bl(782, 492.6, 19.4, s, .8, .1, D); addp(p, Lz([(757, 376), (796, 370)], 19.4, s, E, .22), Lz([(742, 460), (796, 453)], 19.4, s, K, .16))
    # plate that carries the launcher
    q = cq([(172, 558), (330, 543), (440, 531), (596, 514), (597, 529), (440, 548), (275, 567), (178, 577)], 14.4, 14.4, 1.0, S, r=.8); p.append(q)
    for s in (1, -1): p += bl(245, 557.6, 14.4, s, 1.5, .5, G) + bl(470, 531, 14.4, s, 1.5, .5, G) + bl(551, 517.6, 14.4, s, 1.2, .3, D); addp(p, Lz([(174, 559), (330, 544), (440, 532)], 14.2, s, E, .24), Lz([(180, 575.6), (274, 566)], 14.2, s, E, .18))
    p.append(cq([(180, 540), (600, 496), (600, 512), (180, 562)], 11, 11, .6, D))
    return J('Mid', [q for q in p if q])
def build_cyl():
    S, D, K, E, G = M['stc'], M['dk'], M['blk'], M['edg2'], M['gry']; p = []; xa, xb = Xn(831, 362, 28), Xn(960, 362, 28); xf = Xn(815, 362, 24)
    def pf(R, k=1.0):                                                                      # six flats joined by facets
        o = []
        for i in range(6):
            for d, r in ((-19, 1.0), (19, 1.0), (30, 1.0 - .022 * k)): a = math.radians(60 * i + d); o.append((R * r * math.cos(a), ZC + R * r * math.sin(a)))
        return o
    b = rloft([(xa + 1.5, pf(RC - 4.6)), (xa - 3, pf(RC - .4)), (xa - 7, pf(RC)), (xb + 3, pf(RC)), (xb, pf(RC - 2.4))], S)
    p.append(b); p.append(lx(0, ZC, [(xf, .4), (xf, 20.6), (xf - 1.2, 22), (xa + 1, 25.4), (xa - 1, 25.4), (xa - 1, .4)], D, 60))
    for i in range(6):
        a = math.radians(60 * i); y, z = 16.2 * math.cos(a), ZC + 16.2 * math.sin(a); p.append(lathe3(at3(xf - 1, y, z), at3(xf + 1.6, y, z), [(0, .3), (0, 5.2), (.7, 5.2), (1, 4.6), (1, 3.6), (.55, 3.3), (.55, .3)], M['blu'], 28))
        R = Matrix.Rotation(a, 4, 'X'); Z = Matrix.Translation((0, 0, ZC))
        def put(o): o.data.transform(Z @ R); p.append(o); return o
        x0, x1 = Xn(884, 362, 30), Xn(951, 362, 30); rf = RC * math.cos(math.radians(19))
        fr = yprism([(x0 + 1.0, 8.6), (x1 - .2, 8.6), (x1 - .2, -8.6), (x0 + 1.0, -8.6)], rf - 2, rf + 1.5, G); cut(fr, yprism([(x0 - .8, 6.7), (x1 + 1.4, 6.7), (x1 + 1.4, -6.7), (x0 - .8, -6.7)], rf + .2, rf + 5, K)); put(bevel(fr, .3, 1))
        n = 4; w = (x0 - .8 - x1 - 1.4) / n
        for k in range(n):
            q0 = x0 - .8 - w * k - .25; put(yprism([(q0, 6.6), (q0 - w + .5, 6.6), (q0 - w + .5, -6.6), (q0, -6.6)], rf - 1, rf + .5, M[('ca', 'cb', 'ca', 'cb')[k]])); 
            for z0, z1, m in ((3.6, 5.4, 'cc'), (-2.2, .6, 'cd'), (-6.4, -4.6, 'cb' if k % 2 == 0 else 'ce')): put(yprism([(q0 - .2, z0), (q0 - w + .7, z0), (q0 - w + .7, z1), (q0 - .2, z1)], rf - 1, rf + .62, M[m]))
        sc = yprism([(x0 + 8.4, 3.6), (x0 + 6.6, 7), (x0 + 1, 7.6), (x0 + 1, -7.6), (x0 + 6.6, -7), (x0 + 8.4, -3.6)], rf - 1, rf + .35, D); put(bevel(sc, .3, 1)); put(yprism([(xa - 4, 4.4), (xa - 11, 4), (xa - 11, -4), (xa - 4, -4.4)], rf - 1, rf + .5, G))
        R = Matrix.Rotation(a + math.radians(30), 4, 'X'); r2 = RC * .955; put(bevel(yprism([(xa - 2.5, 2.6), (xa - 5, 4.6), (Xn(900, 335, 30), 4.6), (Xn(906, 335, 30), 2.4), (Xn(906, 335, 30), -2.4), (Xn(900, 335, 30), -4.6), (xa - 5, -4.6), (xa - 2.5, -2.6)], r2 - 2, r2 + 1.0, S), .5, 1)); put(yprism([(Xn(917, 335, 30), 2.4), (Xn(936, 335, 30), 2.4), (Xn(936, 335, 30), -1.6), (Xn(917, 335, 30), -1.6)], r2 - 2, r2 + .62, K)); put(yprism([(Xn(912, 335, 30) + .3, 5.6), (Xn(912, 335, 30) - .3, 5.6), (Xn(912, 335, 30) - .3, -5.6), (Xn(912, 335, 30) + .3, -5.6)], r2 - 2, r2 + .75, K))
    lit = {M[k].name for k in ('ca', 'cb', 'cc', 'cd', 'ce')}; global CELLS; CELLS = [q for q in p if q and q.data.materials and q.data.materials[0].name in lit]
    return J('Cylinder', [q for q in p if q and q not in CELLS])
def build_frame():
    G, S, D, K, E, B = M['gry'], M['stl'], M['dk'], M['blk'], M['edg2'], M['blu']; p = []
    r_ = cq([(948, 264), (990, 262), (996, 240), (1001, 243), (1008, 256), (1012.6, 285), (1018, 300), (1031, 320), (1046, 331.6), (1076, 335), (1084, 340), (1070, 366), (992, 376), (978, 402), (962, 440), (950, 464), (936, 462), (960, 420), (972, 370), (964, 312)], 11, 11, 1.4, G, r=1); p.append(r_); T = tree(r_)
    TR = [(984, 306), (990, 303), (1003, 306), (1026.6, 338), (1026, 346), (1021, 357), (988, 359), (985, 354)]
    for s in (1, -1): p.append(cq(TR, 11.8, .9, .3, G, r=.8, y=s * 11)); p.append(cq([(988, 309), (992, 306.6), (1001, 309), (1021.6, 339), (1019, 352), (989.6, 354)], 12, .3, .05, D, r=.6, y=s * 11.75)); p += bl(1049.4, 348.6, 11, s, 1.4, .3, D); addp(p, lnC(T, [(1003, 247), (1009, 258), (1013.6, 286), (1019, 300), (1032, 320), (1046, 331)], s, E, .24, .05, 3))
    p.append(lx(0, ZC, [(Xn(964, 362, 24), .4), (Xn(964, 362, 24), 23.4), (Xn(970, 362, 27), 24), (Xn(970, 362, 27), .4)], K, 60)); p.append(lx(0, ZC, [(Xn(970, 362, 27), .4), (Xn(970, 362, 27), 27.6), (Xn(972, 362, 27), 28.4), (Xn(980, 362, 27), 28.4), (Xn(982, 362, 27), 27), (Xn(982, 362, 27), .4)], G, 72))
    lf = cq([(790, 458), (925, 440), (962, 430), (968, 445), (952, 474), (925, 463), (790, 480)], 13, 13, 1.4, G, r=1); p.append(lf); Tl = tree(lf); p.append(cq([(795, 440), (950, 420), (950, 440), (795, 458)], 7, 7, .4, K))
    g = cq(cr([(789, 474), (925, 459), (950, 466), (972, 486), (984, 520), (986, 552), (978, 567), (960, 583), (940, 597), (916, 608), (900, 609.6), (846, 601.6), (836, 597), (802, 562), (789, 552)], 1), 9, 9, 1.4, G, r=1); H = cr([(843, 484), (856, 480), (935, 472), (954, 479), (968, 500), (972, 524), (965, 548), (946, 578), (925, 593), (900, 600), (850, 592.6), (838, 586), (828, 566), (823, 540), (824, 510), (832, 493)], 1); both(g, H, 9, B); p.append(bevel(g, .4, 1)); Tg = tree(g)
    for s in (1, -1): p += bl(805.6, 493.6, 9, s, 2.7, .4, D) + bl(925, 446.6, 13, s, 1.3, .3, D); addp(p, lnC(Tl, [(794, 477), (924, 461)], s, K, .24, .04, 4), Lz([(840, 590), (850, 595), (900, 602.6), (924, 596)], 8.9, s, E, .24))
    # folding lever behind the fore grip
    q = cq([(797, 552), (806, 548), (812, 566), (828, 600), (826, 614), (806, 632), (791, 638), (776, 636), (760, 624), (776, 590)], 10, 10, 1.6, G, r=1)
    for s in (1, -1): side2(q, RP([(804, 590), (811, 588), (819, 598), (813, 603), (806, 598)], 10), 8, s, K); side2(q, RP([(782, 598), (788, 594), (806, 612), (796, 628), (786, 628), (776, 616)], 10), 8.4, s, K)
    p.append(q)
    # red-topped tang
    p.append(cq([(1040, 334), (1070, 333.6), (1084, 338), (1090, 350), (1072, 368), (1040, 368)], 7.2, 7.2, 1.4, B, r=1))
    return J('Frame', [q for q in p if q])
def build_launcher():
    S, D, K, E, G, B = M['stl'], M['dk'], M['blk'], M['edg2'], M['gry'], M['blu']; p = []; xf = -26.4; xn = Xn(200, 640, 17.6)
    def ov(r1, r2, z1=ZL - 2.0, z2=-112.6, n=20): return [(r1 * math.cos(a), z1 + r1 * math.sin(a)) for a in [math.pi * i / n for i in range(n + 1)]] + [(r2 * math.cos(a), z2 + r2 * math.sin(a)) for a in [math.pi + math.pi * i / n for i in range(n + 1)]]
    b = rloft([(xf, ov(16.4, 14.2)), (xf - 1.2, ov(17.6, 15.4)), (xn + .4, ov(17.6, 15.4)), (xn, ov(17.0, 14.8))], S); cut(b, xprism(ov(15.4, 13.2), xf + 3, xf - 5, K)); cut(b, sol(0, -84.4, xf + 3, xn - 5, 11.4, K)); cut(b, sol(0, -112.4, xf + 3, xn + 4, 8, K)); p.append(b); T = tree(b)
    for z, r0, r1 in ((-84.4, 10.6, 13.4), (-112.4, 7.6, 9.8)): p.append(lx(0, z, [(xf - 14, r0), (xf + .2, r0), (xf + .9, r0 + .6), (xf + .9, r1 - .6), (xf + .2, r1), (xf - 14, r1)], B, 64)); p.append(lx(0, z, [(xf - 13, .3), (xf - 13, r1 - .4), (xf - 14, r1 - .4), (xf - 14, .3)], K, 40))
    for i in range(12): a = 2 * math.pi * i / 12; p.append(bar((xf - 3, 10.3 * math.cos(a), -84.4 + 10.3 * math.sin(a)), (xf - 12.6, 10.3 * math.cos(a), -84.4 + 10.3 * math.sin(a)), .5, M['cy']))
    p.append(lx(0, -84.4, [(xf - 12.4, .3), (xf - 12.4, 9.8), (xf - 12.9, 9.8), (xf - 12.9, .3)], M['cy'], 40))
    # slotted jacket, windows cut on the round
    R = 16.8; Xo = lambda u, v: oncz(u, v, R, ZL); xr = Xn(507, 590, R); sh = lx(0, ZL, [(xn + .6, 14.6), (xn + .6, R - .5), (xn, R), (xr, R), (xr, 14.6), (xn + .6, 14.6)], S, 96); bw = bmesh.new(); bw.from_mesh(sh.data); bmesh.ops.remove_doubles(bw, verts=bw.verts, dist=.01); bmesh.ops.recalc_face_normals(bw, faces=bw.faces); bw.to_mesh(sh.data); bw.free()
    SL = [[(u + 20.4 * i, v - 2.7 * i) for u, v in ((216.4, 586), (219, 583.4), (223, 584.6), (226.4, 591), (233.6, 609), (233.4, 614.6), (230, 616.6), (226, 612), (218, 594))] for i in range(9)]
    WN = [(253, 635), (262, 630.6), (340, 617.6), (398, 609), (410, 617), (440, 651), (434, 662), (360, 672), (284, 682), (250, 650)]; W2 = [(427, 588), (433, 581), (488, 573.6), (497, 581), (499, 602), (499, 624), (493, 632), (471, 638), (462, 632)]
    for L in SL + [WN, W2]:
        for s in (1, -1):
            A = [Xo(u, v) for u, v in L]; A = A if s > 0 else [(x, math.pi - a) for x, a in A][::-1]; q = rcut(A, 12.6, 30, D); q.data.transform(Matrix.Translation((0, 0, ZL))); cut(sh, q)
    p.append(sh); Ts = tree(sh); X0 = lambda u, v=640: Xn(u, v, 12)
    p.append(lx(0, ZL, [(xn, .4), (xn, 11.6), (xr, 11.6), (xr, .4)], M['cy'], 64))
    for a, b_, r, m in ((240, 270, 13.2, G), (289, 305, 13.6, D), (307, 317, 14.0, G), (320, 331, 13.8, D), (334, 343, 13.6, D), (358, 369, 13.8, G), (408, 420, 13.6, D), (424, 436, 13.6, D), (440, 452, 13.8, G), (456, 459, 13.0, D), (462, 468, 13.4, G), (474, 476, 12.4, D), (484, 487, 12.6, D), (494, 502, 13.2, D)): p.append(lx(0, ZL, [(X0(a), 11), (X0(a), r - .4), (X0(a) - .4, r), (X0(b_) + .4, r), (X0(b_), r - .4), (X0(b_), 11)], m, 64))
    for i in range(24): a = 2 * math.pi * i / 24; p.append(bar((X0(369), 12.0 * math.cos(a), ZL + 12.0 * math.sin(a)), (X0(408), 12.0 * math.cos(a), ZL + 12.0 * math.sin(a)), .8, D))
    for s in (1, -1):
        addp(p, lnC(Ts, WN[:4] + WN[4:6], s, E, .3, .06, 3), lnC(Ts, W2 + [W2[0]], s, E, .28, .06, 3), lnC(Ts, [(284, 684), (250, 650)], s, E, .34, .06, 3), lnC(T, [(166, 570), (170, 600), (172, 660), (166, 700), (166, 780)], s, E, .3, .08, 4)); [addp(p, lnC(Ts, L + [L[0]], s, E, .17, .04, 2)) for L in SL]
        addp(p, lnC(Ts, [(187, 579), (199, 600), (203, 640), (205, 670), (219, 672)], s, K, .4, .03, 3), lnC(Ts, [(219, 668), (219, 640), (224, 632), (252, 630)], s, K, .36, .03, 3), lnC(Ts, [(219, 669), (249, 665)], s, E, .2, .05, 3), lnC(Ts, [(246, 648), (228, 651), (225, 646), (228, 642), (247, 639)], s, E, .22, .05, 3))
    # rear cage
    xq, xw = Xn(520, 590, 17), Xn(603, 580, 15); p.append(lx(0, ZL, [(xr + .5, .4), (xr + .5, 15.4), (Xn(509, 590, 17), 15.8), (Xn(511, 590, 17), 17.4), (Xn(516, 590, 17), 17.4), (Xn(517, 590, 17), 16.4), (xq, 16.4), (xq - .4, 17.8), (Xn(528, 590, 17), 18.0), (Xn(588, 582, 17), 18.0), (Xn(597, 581, 16), 17.0), (xw, 14.6), (Xn(612, 581, 14), 13.6), (Xn(613, 581, 12), 13), (Xn(613, 581, 12), .4)], S, 96)); Tc = tree(p[-1]); xk = Xn(613, 581, 12); p.append(lx(0, ZL, [(xk + 1, .4), (xk + 1, 13.4), (xk - 1, 15.4), (xk - 3, 15.4), (xk - 3.6, 14.4), (xk - 7, 14.8), (xk - 9, 17.4), (xk - 16, 18.6), (xk - 16, .4)], D, 80))
    for s in (1, -1):
        F = [(529, 541), (536, 537), (578, 530), (586, 533), (590, 560), (591, 600), (587, 612), (546, 626), (538, 622), (536, 590)]; addp(p, lnC(Tc, F + [F[0]], s, D, .9, .02, 3), lnC(Tc, F + [F[0]], s, E, .2, .3, 3))
        for a, b_ in (((536, 551.6), (573, 545)), ((541, 565), (581, 557)), ((545, 578.4), (584, 570)), ((547, 592), (585, 583.4)), ((548, 606.6), (585, 598)), ((548, 620), (585, 610.6))):
            (xa, a0), (xb, a1) = oncz(*a, 18.0, ZL), oncz(*b_, 18.0, ZL); am = (a0 + a1) / 2; am = am if s > 0 else math.pi - am; pt = lambda x, R: (x, R * math.cos(am), ZL + R * math.sin(am)); p += [bar(pt(xa, 17.0), pt(xb, 17.0), 1.5, D, 16), bar(pt(xa - 1, 17.75), pt(xb + 1, 17.75), .95, M['cy'], 16)]
        q = cq([(444, 637), (463, 634), (467, 643), (483, 646), (526, 641), (529, 649), (526, 661), (468, 669), (465.6, 678.6), (445, 682.6)], 20.6, 2.4, .7, S, r=.8, y=s * 18.4); p.append(q); p += bl(455.4, 671, 20.6, s, 1.3, .3, D); addp(p, Lz([(446, 638), (462, 635.6)], 20.6, s, E, .28), Lz([(484, 647), (525, 642)], 20.6, s, E, .28), Lz([(485, 654), (525, 649)], 20.6, s, K, .3)); p.append(plt(RP([(451, 664), (456, 655), (459, 663)], 20.6), s, 20.5, K, .25))
    return J('Launcher', [q for q in p if q])
def build_pump():
    P_, D, K, E, G = M['pol'], M['dk'], M['blk'], M['edgp'], M['gry']; p = []; Y = 19.8
    tl = [(205, 716), (211, 704), (222, 697.6), (440, 664.4), (560, 643), (572, 643.6), (578, 652)]; tz = [(Xn(u, v, Y), Zn(u, v, Y)) for u, v in tl]; dz = 2.4; bt = [(178, 806), (186, 820), (194, 825.6), (206, 826), (216, 820), (230, 798), (255, 787), (300, 779), (400, 757), (500, 737), (520, 744), (548, 757.4), (566, 755), (575, 744)]; bz = [(Xn(u, v, 11), Zn(u, v, 11) - dz) for u, v in bt]
    x0, x1 = Xn(205, 760, Y), Xn(577, 690, Y); tz[0] = (x0, tz[0][1]); tz[-1] = (x1, tz[-1][1]); xs = sorted({round(x, 2) for x, z in tz + bz if x1 <= x <= x0} | {round(x0, 2), round(x1, 2)}, reverse=True)
    def sec(x, e=0): zt, zb = ipl(tz, x) - e, ipl(bz, x) + e; return hs([(14 - e, zt), (18.4 - e, zt - .2), (Y - e, zt - 1.6), (Y - e, zb + 13), (18.2 - e, zb + 7), (14.4 - e, zb + 1.8), (10.4 - e, zb)])
    b = rloft([(x, sec(x, .8 if x in (xs[0], xs[-1]) else 0)) for x in xs], P_); p.append(b); T = tree(b)
    p.append(rloft([(Xn(174, 800, 11.6), hs([(14.6, -118), (11.6, -134), (8, -136)])), (x0 - 2, hs([(15.4, -118), (14.4, -136), (10, ipl(bz, x0 - 2))]))], P_))
    IN = [(252, 766), (254, 757), (283, 727), (288, 725), (458, 695.4), (466, 697), (497, 737)]
    for s in (1, -1):
        addp(p, lnC(T, [(222, 699.4), (440, 666.2), (558, 645)], s, E, .34, .06, 4), lnC(T, IN, s, K, .6, .03, 4), lnC(T, [(255, 758), (284, 728.4), (458, 697)], s, E, .22, .06, 4), lnC(T, [(207, 716), (213, 706), (222, 700)], s, E, .3, .06, 3))
        for u, v in ((306, 751), (338, 744.6), (371, 737), (404, 729.6), (437, 722), (468, 715)): addp(p, lnC(T, [(u + 1, v - 13), (u + .4, v), (u - 3, v + 14), (u - 9, v + 24)], s, K, 1.25, .03, 3), lnC(T, [(u - 3.6, v - 10), (u - 4, v), (u - 7, v + 12), (u - 13, v + 24)], s, E, .2, .06, 3))
        p += bl(231, 719.6, Y, s, 3.0, .7, G) + bl(554.6, 684, Y, s, 3.0, .7, G)
    p.append(lx(0, -108, [(x0, .4), (x0, 13), (x1 - 4, 13), (x1 - 4, .4)], D, 40))
    return J('Pump', [q for q in p if q])
def build_fgrip():
    R_, B_, D, K, E, G = M['red'], M['rub'], M['dk'], M['blk'], M['edgr'], M['gry']; p = []; Y = 20.4
    a = cq([(646, 508), (652, 502), (727, 493.4), (734, 497), (755, 520), (790, 516), (794, 522), (794, 540), (646, 556)], 16.4, 16.4, 1.6, R_, r=1); p.append(a)
    p.append(cq([(628, 498), (649, 496), (651, 560), (630, 600), (622, 600)], 17.2, 17.2, 1.0, K)); p.append(cq([(634, 512), (646, 510), (646, 548), (634, 556)], 17.8, 17.8, .6, D))
    L = [(644, 550), (700, 542), (795, 530.6), (799, 535), (799, 556), (795, 567), (776, 590), (774, 613), (768, 627), (754, 634), (690, 659), (640, 690), (579, 729), (579, 663), (585, 658), (610, 651), (641, 612), (646, 590)]; b = cq(L, Y, Y, 3.0, R_, r=2); p.append(b); T = tree(b)
    PD = [(655, 562), (661, 553.6), (727, 546), (733, 549), (753, 571), (753, 613), (735, 618), (716, 630), (690, 648), (616, 688), (612, 682), (612, 662), (622, 646), (650, 622), (655, 602)]
    for s in (1, -1):
        p.append(cq(PD, Y + .5, 1.2, .35, B_, r=.8, y=s * (Y - .7))); p += hatch([(658, 564), (663, 557), (726, 549.4), (750, 572.6), (750, 610), (734, 615), (690, 644.6), (618, 684), (615, 664), (625, 648), (653, 624), (658, 602)], Y + .5, s, M['edgp'], 5.4, 38, .3) + hatch([(658, 564), (663, 557), (726, 549.4), (750, 572.6), (750, 610), (734, 615), (690, 644.6), (618, 684), (615, 664), (625, 648), (653, 624), (658, 602)], Y + .5, s, M['edgp'], 5.4, -52, .3)
        q = cq([(666, 514), (669, 504), (728, 497), (732, 503), (731, 519), (724, 525), (672, 533), (667, 527)], 22.6, 4.4, 2.4, R_, r=1, y=s * 18.2); p.append(q); p += bl(765, 554, Y, s, 2.4, .7, G)
        addp(p, Lz([(650, 503.6), (727, 495), (755, 521.4), (789, 517.4)], 17.5, s, E, .3), lnC(T, [(650, 556), (794, 537)], s, E, .3, .06, 4), lnC(T, [(612, 655), (644, 615), (649, 592)], s, E, .3, .06, 4), lnC(tree(q), [(673, 508), (727, 501.6)], s, E, .3, .06, 4))
    q = cq([(612, 688), (690, 646), (752, 620), (748, 638), (700, 656), (652, 690), (612, 712)], 18.6, 18.6, 3, D, r=1); p.append(q)
    for s in (1, -1):
        for u, v in ((632, 690), (662, 672), (700, 648), (722, 640)): addp(p, lnC(tree(q), [(u + 4, v - 6), (u + 1, v + 6)], s, K, .5, .03, 3))
    return J('Foregrip', [q for q in p if q])
def build_grip():
    R_, B_, D, K, E, S = M['red'], M['rub'], M['dk'], M['blk'], M['edgr'], M['stl']; p = []
    st = [(367, 1000, 1062, 10.6), (372, 992, 1063, 12.4), (385, 986, 1066, 13.6), (400, 980, 1050, 14.4), (420, 974, 1047, 15), (438, 962, 1053, 15.4), (450, 950, 1063, 15.6), (460, 945, 1070, 15.6), (472, 949, 1077, 15.6), (486, 965, 1084, 15.8), (505, 975, 1091, 16), (530, 979, 1098, 16), (552, 975, 1104, 16), (566, 984, 1106, 16.2), (580, 974, 1108, 16.4), (600, 984, 1111, 16.4), (606, 989, 1112, 16), (640, 997, 1114, 16), (670, 1003, 1114, 16), (690, 1000, 1112, 16.2), (706, 998, 1108, 16.4), (722, 996, 1085, 16.4), (736, 996, 1055, 16), (743, 1003, 1039, 15), (746, 1015, 1027, 13)]
    vs = [st[0][0] + (st[-1][0] - st[0][0]) * k / 74 for k in range(75)]
    def cu(v, c):
        k = max(0, min(len(st) - 2, sum(q[0] <= v for q in st) - 1)); a, b = st[k], st[k + 1]; t = (v - a[0]) / (b[0] - a[0]); m = lambda n: (st[min(n + 1, len(st) - 1)][c] - st[max(n - 1, 0)][c]) / (st[min(n + 1, len(st) - 1)][0] - st[max(n - 1, 0)][0]); d = b[0] - a[0]; h1 = 2 * t ** 3 - 3 * t * t + 1; return h1 * a[c] + (t ** 3 - 2 * t * t + t) * d * m(k) + (1 - h1) * b[c] + (t ** 3 - t * t) * d * m(k + 1)
    g = vloft([(v, cu(v, 1), cu(v, 2), cu(v, 3)) for v in vs], R_, e=.72); p.append(g); T = tree(g)
    h = cq([(1050, 372), (1074, 358), (1088, 349), (1093, 352), (1078, 372), (1073, 386), (1060, 398), (1046, 392)], 10, 10, 3.0, R_, r=1); p.append(h)
    PS = ([(1061, 473), (1072, 483), (1080, 502), (1085, 524), (1052, 515), (1047, 503)], [(1033, 539), (1070, 547), (1076, 556), (1086, 606), (1060, 660), (1055, 646)], [(1106, 617), (1111, 626), (1110, 678), (1086, 695), (1080, 680), (1081, 664)])
    for s in (1, -1):
        for P in PS:
            q = [hit(T, u, v)[0] for u, v in P]; yy = max(a.y for a in q if a is not None); c = cq(P, yy, 2.4, .4, B_, r=.8, y=s * (yy - 2.1)); p.append(c); cu = sum(a[0] for a in P) / len(P); cv = sum(a[1] for a in P) / len(P); p += hexes([(cu + (a - cu) * .93, cv + (b - cv) * .93) for a, b in P], yy + .32, s, M['edgp'], 4.4, .2); addp(p, Lz(P + [P[0]], yy + .3, s, K, .34))
        addp(p, lnC(T, [(988, 376), (977, 408), (973.6, 422), (977, 430), (1006, 427.6), (1020, 430), (1038, 439), (1054, 454), (1068, 474), (1084, 508), (1094, 550), (1100, 600), (1112, 624), (1113, 690)], s, K, .5, .03, 4), lnC(T, [(1018, 432), (1024, 462), (1027, 478), (1022, 494), (1030, 540), (1044, 600), (1058, 664), (1067, 712)], s, K, .42, .03, 4), None)
        p.append(cq([(1077, 713), (1108, 694), (1112, 698), (1110, 706), (1085, 723), (1078, 720)], 15.6, 4, .8, D, r=.8, y=s * 13.4))
    return J('Grip', [q for q in p if q])
def build_optic():
    S, G, D, K, E, B = M['stl'], M['gry'], M['dk'], M['blk'], M['edg2'], M['blu']; p = []
    a = cq([(720, 229), (728, 213), (736, 208), (822, 207), (826, 212), (826, 233), (742, 234), (714, 232)], 8.4, 8.4, 1.4, S, r=1)
    for u in (780, 799): both(a, [(u, 205), (u + 7, 205), (u + 13, 214), (u + 6, 214)], 8.4, K)
    p.append(a); q = cq([(940, 206), (952, 208), (966, 232), (930, 234)], 7, 7, .8, S, r=1); p.append(q)
    # hood: a real open frame
    X = lambda u, v: Xn(u, v, 14); Z = lambda u, v: Zn(u, v, 14); xf = -276.0; xs = [(xf, 65.4), (X(868, 117), 65.4), (X(878, 121), 64.4), (X(886, 130), 61.6), (X(896, 154), Z(896, 154)), (X(905, 180), Z(905, 180))]; zb = 41.6
    def sec(zt, e=0): k = (zt - zb) / 24.0; w = 14.8 - 1.8 * k; return hs([(max(2, w - 3.4 * k - e), zt - e), (w - 1.0 * k - e, zt - 1.0 * k - e), (w - e, zt - 3.4 * k - e), (14.8 - e, zb + 1.4), (14.4 - e, zb)])
    h = rloft([(xf, sec(65.4, .7)), (xf - .8, sec(65.4))] + [(x, sec(z)) for x, z in xs[1:]], S); wi = lambda e=0: hs([(9.2 - e, 63.2 - e), (11.0 - e, 62.4 - e), (11.8 - e, 60 - e), (12.9 - e, 45.8 + e), (11.8 - e, 44 + e), (9 - e, 43.6 + e)]); cut(h, xprism(wi(), xf + 4, X(905, 180) - 8, K)); p.append(h); T = tree(h)
    p.append(xprism(wi(-.3), xf - 4.0, xf - 4.5, M['lens'])); fr = xprism(wi(-.1), xf - 3.0, xf - 5.4, D); cut(fr, xprism(wi(1.0), xf, xf - 9, D)); p.append(fr)
    b = cq([(836, 190), (898, 189), (906, 186), (908, 175), (950, 174.6), (957.6, 179), (957.6, 204), (900, 205), (836, 206)], 14.0, 14.0, 1.6, S, r=1); cut(b, xprism(hs([(9.6, 60), (9.6, 42.4)]), xf + 4, X(905, 180) - 20, K)); p.append(b); c = cq([(834, 205), (924, 204.6), (924, 231), (900, 233), (834, 229)], 14.2, 14.2, .9, G, r=1); p.append(c)
    for s in (1, -1):
        addp(p, lnC(T, [(849, 119), (868, 118.4), (878, 122.6), (886, 131), (896, 155), (903, 174)], s, E, .3, .08, 3), Lz([(838, 191), (898, 190)], 14, s, K, .6), Lz([(836, 207), (922, 206)], 14.2, s, E, .22)); p += bl(847.6, 216.6, 14.2, s, 1.9, .5, G) + bl(921, 190.4, 14, s, 1.2, .4, D)
        p.append(cq([(876, 213), (880, 209.6), (903, 210), (903, 222), (878, 222)], 16.4, 1.6, .7, G, r=.8, y=s * 15)); p.append(cq([(904, 205), (917, 205), (917, 224), (904, 225)], 16, 1.4, .3, G, r=.6, y=s * 15)); p += [Lz([(906.4 + 2.7 * k, 206.6), (906.4 + 2.7 * k, 223)], 16, s, K, .28) for k in range(4)]
        q = CAM.at_y(933, 217, 14); p += [ycm(q[0], q[1], 3.9, s, 8, 14.6, S, 40), ycm(q[0], q[1], 3.0, s, 14, 14.9, K, 36), ycm(q[0], q[1], 2.6, s, 14, 15.2, G, 36), ycm(q[0], q[1], 1.3, s, 14, 15.4, K, 6)]; addp(p, lnC(T, [(853, 176), (856, 183), (862, 184), (892, 181)], s, M['blu'], .3, .06, 3))
    p.append(cq([(790, 206), (838, 206), (838, 229), (790, 230)], 7.5, 7.5, .5, D))
    return J('Optic', [q for q in p if q])
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-3:], e[-1]); return cq([(700, 300), (710, 300), (710, 310), (700, 310)], 3, 3, .5, M['dk'])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('wbx_' + n, a, b, **{**dict(metal=.3, rough=.46, wear='#b9b7b0', edge=.9, scratch=.4, dirt=.6, patch=.2, pits=.1, rust=.0), **k}, seed=sd)
    for n, a, b, k in (('stl', '#77736d', '#69655f', dict(metal=.65, rough=.4)), ('stc', '#918d85', '#827e76', dict(metal=.6, rough=.38, wear='#c4c1b9')), ('gry', '#6c6963', '#5f5c57', dict(metal=.55, rough=.44)), ('brl', '#5a524b', '#4b443d', dict(metal=.65, rough=.4, patch=.4)), ('blu', '#33394a', '#2a2f3e', dict(metal=.5, rough=.48, wear='#8f97a5')), ('olv', '#6c6c49', '#606040', dict(metal=.1, rough=.5, wear='#c3c4b6', edge=1.1, patch=.35, scratch=.5)), ('red', '#a4513f', '#924635', dict(metal=.05, rough=.55, wear='#6a6662', edge=.9, patch=.25, dirt=.5)), ('hex', '#55524c', '#4a4742', {}), ('dk', '#413f42', '#363438', dict(metal=.5, rough=.44, wear='#83827f', edge=.7)), ('pol', '#3b3a36', '#31302d', dict(metal=.1, rough=.6, wear='#8b8981', edge=.7, patch=.3)), ('rub', '#33322f', '#292825', dict(metal=0, rough=.7, wear='#6a6862', edge=.3)), ('blk', '#141416', '#101012', dict(metal=.2, rough=.6, wear='#333337', edge=.2)), ('cab', '#5c5a52', '#4f4d46', dict(metal=.3, rough=.42)), ('edg2', '#aeaba3', '#9e9b93', dict(metal=.5, rough=.38, edge=.2)), ('edgo', '#a3a283', '#949374', dict(metal=.1, rough=.5, edge=.3)), ('edgr', '#c98d7c', '#b87c6b', dict(metal=.05, rough=.5, edge=.3)), ('edgp', '#5a5954', '#4e4d49', dict(metal=.1, rough=.55, edge=.2)), ('wht', '#dedcd2', '#d0cec4', dict(metal=0, rough=.6, edge=.2)), ('ca', '#f8e4de', '#f0d8d1', dict(metal=0, rough=.3, edge=.1, dirt=.05)), ('cb', '#d6e2f8', '#c6d5f0', dict(metal=0, rough=.3, edge=.1, dirt=.05)), ('cc', '#7f95cf', '#6d83c0', dict(metal=0, rough=.3, edge=.1, dirt=.05)), ('cd', '#f2bda8', '#e8ae98', dict(metal=0, rough=.3, edge=.1, dirt=.05)), ('ce', '#7fc9b8', '#6db8a7', dict(metal=0, rough=.3, edge=.1, dirt=.05))): M[n] = W_(n, a, b, 97601 + len(n) * 31 + sum(map(ord, n)), **k)
    energy('lens', '#1d4a5c', .35); energy('cy', '#1450e0', .85); M['gun'] = M['stl']; M['pin'] = M['dk']; M['chp'] = M['edg2']; O = {}
    for n, f in (('Nose', build_nose), ('Slide', build_slide), ('Box', build_box), ('Arm', build_arm), ('Mid', build_mid), ('Cylinder', build_cyl), ('Frame', build_frame), ('Launcher', build_launcher), ('Pump', build_pump), ('Foregrip', build_fgrip), ('Grip', build_grip), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    O['PlasmaCells'] = J('PlasmaCells', CELLS); O['PlasmaCells'].name = 'PlasmaCells'
    O['Trigger'] = J('Trigger', [cq(cr([(897, 470), (905, 497), (907, 518), (902.5, 540), (894.6, 556), (882.4, 566), (885, 571), (897, 571.5), (909, 553), (920, 529), (926, 508), (929, 470)], 1), 3.6, 3.6, 1.2, M['blu']), cq([(901, 480), (909, 498), (911, 518), (906, 541), (898, 557), (901, 559), (911, 543), (917, 519), (916, 498), (908, 480)], 4.4, 4.4, .6, M['dk'])]); O['Trigger'].name = 'Trigger'
    for n, k in (('OpticGlass', GL), ('Glow', GP)):
        if k: O[n] = join(n, list(k)); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 985, 560); pr('TRIG', 895, 535); pr('FORE', 400, 790); pr('SIGHT', 860, 153); pr('CYL', 890, 362); tri_report(O)
    return finish(O, 'WICKED BUSTER', {}, {'Trigger': P3(*R_(915, 474, 0)), 'Cylinder': P3(*R_(*CAM.proj(Xn(895, 362, 28), 0, ZC), 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Nose', 'Slide', 'Launcher', 'Arm', 'Grip', 'Box') else _nrm0(o, 32) if n in ('Pump', 'Foregrip', 'Mid') else _nrm0(o, *a, **k)
