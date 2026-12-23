from mathutils import Vector
# IRON BLOWER bolt-action sniper (game id irb, build id irx). Traced through the solved photo camera (refcam/irx_vp.py) on Uncommon Grade/Iron Blower.jpg. Maker marks are our own.
# Moving: Bolt, Mag, Trigger.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'irx_vp.py'"))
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
def build_brake():
    S, D, K, E = M['stl2'], M['dk'], M['blk'], M['edg2']; p = []; Y = 31.0; x0 = -15.4; xe = Xn(345, 355, Y); xr = Xn(377, 355, 25)
    pr = lambda W, e=0: hs([(W - 4 - e, 16.8 - e), (W - 1.2 - e, 15.6 - e), (W - e, 13.6 - e), (W - e, -15.4 + e), (W - 1.2 - e, -17.4 + e), (W - 4 - e, -18.6 + e)])
    b = rloft([(x0, pr(Y, 1.4)), (x0 - 1.4, pr(Y)), (xe, pr(Y)), (xr, pr(25.4)), (xr - 1, pr(24.4, .6))], S)
    W1 = [(107.4, 345), (110, 341.6), (114, 340.6), (196, 337), (200, 338.4), (202, 342), (202, 379), (199, 383.6), (194, 385), (114, 389.4), (109, 388), (107.4, 384)]; W2 = [(248, 339), (250, 335.6), (254, 334.4), (330, 331), (334, 332), (336, 336), (336.6, 373), (334, 377), (330, 378), (255, 382.4), (250, 381), (248, 377)]
    for W in (W1, W2): both(b, W, Y, K)
    a = [CAM.at_x(u, v, x0) for u, v in ((69, 352), (71.4, 345), (75, 343), (78, 347), (79, 354), (79, 382), (77, 389), (74, 390), (70.6, 385), (69, 376))]
    for s in (1, -1): cut(b, xprism([(s * y, z) for y, z in a], x0 + 4, x0 - 16, K)); side2(b, RP([(354, 336), (356, 332.6), (365, 331), (367.6, 334), (368.4, 362), (367, 367), (362, 370), (356, 373.4), (354, 369)], 28), 18, s, K)
    p.append(bevel(b, .5, 2)); T = tree(b)
    p.append(lx(0, 0, [(-9, .4), (-9, 7), (-.5, 7), (0, 7.5), (0, 10.4), (-.8, 11.4), (-2, 11.9), (-7, 12.2), (-12, 13), (-15, 14.6), (-17, 15), (-17, .4)], S, 64)); p.append(lx(0, 0, [(-8.6, .3), (-8.6, 6.9), (-9.4, 6.9), (-9.4, .3)], K, 40)); p.append(lx(0, 0, [(xe + 3, 12), (xe + 3, 15), (xe + 2, 16.4), (xe, 16.4), (xe, 12)], D, 48))
    for s in (1, -1):
        for L in (W1, W2): addp(p, lnC(T, [(u + (1.6 if u > 160 and u < 240 or u > 300 else -1.6), v + (1.6 if v > 360 else -1.6)) for u, v in L] + [(L[0][0] - 1.6, L[0][1])], s, E, .16, .04, 4))
        addp(p, lnC(T, [(88, 336.6), (344, 325.6)], s, E, .4, .1, 5), lnC(T, [(88, 396), (344, 385.6)], s, E, .3, .08, 5), lnC(T, [(347, 326), (347.6, 385)], s, E, .3, .08, 5), lnC(T, [(86.6, 339), (87, 395)], s, E, .35, .08, 5))
        for y in (8, 19): p.append(xprism([(s * y - .5, 16.6), (s * y + .5, 16.6), (s * y + .5, 16.95), (s * y - .5, 16.95)], x0 - 12, xe + 20, K))
    return J('Brake', p)
def build_hand():
    S, O, D, K, E, G, P_ = M['stl'], M['olv'], M['dk'], M['blk'], M['edg2'], M['olg'], M['pnt']; p = []; Y = 24.0; X = lambda u, v=340: Xn(u, v, Y); xf = X(385); xe = X(963, 300)
    # steel roof
    st = [(3, 43.0), (10.6, 43.0), (12.6, 41.6), (18.2, 30.8), (21.4, 22.6), (21.6, 4)]
    xq = Xn(958, 280, 19); a = rloft([(xf + 5, hs(st)), (xq, hs([(y, z - 2.6 if z > 5 else z) for y, z in st]))], S); q = xprism(hs([(9, 43.6), (11, 43.6), (13, 41.8), (13, 39), (9, 39)]), xf + 5, Xn(466, 268, 12), S); p.append(bevel(q, .3, 1))
    for L, f in (([(445, 295), (443.4, 291), (449, 280.6), (523, 277.4), (537, 287.4), (491, 288.6), (484, 294.4), (448, 296.4)], 12.6), ([(743, 278.6), (746, 271.6), (798, 269), (803.6, 277)], 12.0), ([(826.6, 281), (828, 271), (870, 266.8), (878, 277), (879, 281.6), (829, 283.8)], 12.0), ([(912, 278), (914.4, 266.4), (956, 264.8), (958, 278), (915, 280.6)], 12.0)):
        for s in (1, -1): side2(a, RP(L, 16), f, s, D)
    for s in (1, -1): side2(a, RP([(566.6, 296), (567, 293), (571, 292), (712, 286.8), (725.4, 307.4), (788, 305), (803, 280.4), (806.6, 280), (791, 308.4), (723, 310.6), (709.6, 290), (571, 295.6)], 21), 18.6, s, D)
    p.append(bevel(a, .35, 1)); T = tree(a)
    for s in (1, -1):
        for L in ([(380, 293.2), (443, 290.6), (448.6, 280), (523, 276.6), (537.4, 287), (700, 281.8), (742, 279.4), (745.6, 270.8), (798.6, 268.2), (804, 277.4), (825.6, 276.8), (827.4, 270), (870.4, 265.8), (879, 276.4), (911, 275), (913.6, 265.6), (955, 264)], [(376, 270), (464, 266)], [(470, 269.6), (950, 254.6)], [(449, 296.8), (484, 295.2), (491, 289.2)], [(829.6, 284.4), (879.4, 282.2)], [(723, 311.4), (791.4, 309.2)]): addp(p, lnC(T, L, s, E, .32, .1, 4))
        addp(p, lnC(T, [(536, 291.6), (543, 294)], s, K, .5, .05, 3))
    # olive shell under the traced top line
    TL = [(385, 310.4), (695, 298), (708, 319.6), (806, 316.4), (823, 292.6), (958, 288.6), (964, 294)]; tz = [(Xn(u, v, 21.6), Zn(u, v, 21.6)) for u, v in TL]; bz = [(xf, -17.0), (X(720), -17.6), (X(806), -19), (X(890), -18.4), (xe, -18.4)]
    def ol(x, e=0):
        zt = ipl(tz, x) - e; k = min(1, max(0, (zt - 4) / 14)); return hs([(21.7 - e, zt), (22.6 - e, zt - 1.4 + .4 * k), (24.2 - e, zt - 3 - 3.2 * k), (24.2 - e, zt - 5 - 5 * k), (23.8 - e, -12.4), (19.6 - e, ipl(bz, x) + e), (4, ipl(bz, x) + e)])
    xs = sorted({round(q[0], 2) for q in tz[1:-1] + bz[1:-1]} | {xf, xf - 1, xe}, reverse=True); o = rloft([(x, ol(x, 1 if x == xf else 0)) for x in xs], O); both(o, [(936, 309), (1010, 304), (1010, 420), (924, 420), (926, 400), (930.6, 340), (930.6, 322)], Y, D)
    for i in range(13):
        u, v = 458 + 15.7 * i, 331.4 - .66 * i; L = [(u - 3.6, v + 1.6), (u - 2, v - 1.6), (u + 1, v - 2), (u + 3, v), (u + 18.6, v + 27.6 - .1 * i), (u + 19, v + 31 - .1 * i), (u + 16.6, v + 33 - .1 * i), (u + 13.6, v + 32 - .1 * i)]
        for s in (1, -1): side2(o, RP(L, Y), 18.4, s, K)
    for s in (1, -1):
        side2(o, RP([(407, 339), (408.6, 336.6), (411.6, 336.6), (413.4, 339), (413.4, 353), (411.6, 356), (408.6, 356), (407, 353)], Y), Y - 2, s, D); side2(o, RP([(899.6, 335), (902, 332.8), (920, 332), (922.4, 334), (922, 337), (919, 338.6), (902, 339.4), (900, 338)], Y), Y - 3, s, K); side2(o, RP([(842.6, 324), (853.6, 306.4), (858, 304.4), (970, 300.6), (970, 307), (861, 311.4), (852, 326), (844, 326.6)], Y), Y - 2.2, s, D)
    p.append(bevel(o, .4, 1)); To = tree(o); p.append(rloft([(Xn(u, 372, 10), hs([(14, -14), (14, z + 5), (8.4, z), (3, z)])) for u, z in ((690, -17.4), (780, -21.6), (872, -27.6), (926, -28.4))], O))
    for s in (1, -1):
        for L in ([(386, 311.4), (694, 299.4), (707, 320.6)], [(700, 330.4), (811, 325.8), (827, 298.6), (960, 292.4)], [(388, 371.8), (926, 344.2)], [(828, 299.4), (962, 294.6)], [(861, 312.2), (930, 309.4)]): addp(p, lnC(To, L, s, E, .3, .08, 4))
        for L in ([(390, 324.6), (668, 314.4), (680, 330.4), (700, 329.4)], [(668, 314.4), (676, 306), (694, 299.6)], [(812, 326), (842, 325.6)]): addp(p, lnC(To, L, s, K, .35, .03, 4))
        p += bl(457.6, 361, Y, s, 1.6, .5); p.append(plt(RP([(422, 359.8), (450, 357.8), (450.4, 362.6), (422, 364.8)], Y - .1), s, Y - .4, M['org'], .6)); p.append(tx('CAUTION HOT', (424, 362.6), (448, 360.8), Y + .25, s, K, 3.2))
        for R in ([(751, 779, 337), (756, 790, 349.6)], [(802, 813, 333), (812, 824, 347.6)], [(825, 853, 332), (835, 862, 346.6)], [(855, 858, 331), (864, 868, 346)], [(863, 893, 330.6), (872, 897, 344)]): addp(p, paint(To, R, s, P_))
    # dark nose frame
    n = xprism(hs([(10.4, 43.4), (13.6, 41.6), (19.0, 30.6), (21.4, 24), (25, 20), (25.4, -13), (20.6, -19.4)]), -193.4, xf - .6, D); p.append(bevel(n, .8, 2)); f = xprism(hs([(9.4, 40), (13.6, 30.8), (15.4, 22)]), -192.6, -196, M['blu']); p.append(bevel(f, .5, 1))
    # muffler tube and its rings
    zc = -12.2; p.append(lx(0, zc, [(X(884, 366), .4), (X(884, 366), 11), (X(916, 366), 17.6), (Xn(928, 340, 16), 18.4), (Xn(929, 340, 16), 17.4), (Xn(930.6, 340, 16), 17.4), (Xn(931, 340, 16), 19), (Xn(933.6, 340, 16), 19), (Xn(934, 340, 16), 17.8), (Xn(936, 340, 16), 17.8), (Xn(936.4, 340, 16), 19.2), (Xn(958, 340, 16), 19.2), (Xn(965, 340, 16), 17.6), (Xn(972, 340, 16), 15), (Xn(972, 340, 16), .4)], M['brl'], 64))
    return J('Hand', p)
def build_barrel():
    S, D, K = M['brl'], M['dk'], M['blk']; X = lambda u: Xn(u, 272, 8); return J('Barrel', [lx(0, 20.6, [(X(960), .4), (X(960), 11.4), (X(1008), 11.4), (X(1008.4), 12.4), (X(1020), 12.4), (X(1021), 11.8), (X(1072), 11.8), (X(1076), 10.4), (X(1096), 10.4), (X(1096), .4)], S, 64), lx(0, 20.6, [(X(1007), 11), (X(1007), 12.7), (X(1019), 12.7), (X(1019), 11)], D, 64)])
def build_frame():
    G, O, D, K, E, P_, S = M['gry'], M['grn'], M['dk'], M['blk'], M['edg2'], M['pnt'], M['stl']; p = []; Y = 26.0
    # clamp over the rear of the handguard
    c = xprism(hs([(8, 42.6), (13, 41.6), (18, 38.4), (21.4, 33.6), (23.4, 27.4), (24.8, 9)]), Xn(963, 280, 23), Xn(1009, 280, 23), G); p.append(bevel(c, .9, 3)); p.append(xprism(hs([(9, 43.2), (13.8, 42.2), (18.8, 39), (22.6, 35), (24.2, 28), (25.4, 0), (22, -8), (5, -8)]), Xn(957, 280, 23), Xn(964, 280, 23), D))
    for s in (1, -1): p += bl(980.6, 276.8, 22.6, s, 3.2, .9, G) + bl(995.8, 276.4, 22.6, s, 3.2, .9, G) + bl(990.4, 293, 23.6, s, 3.2, .9, G)
    # side frame plate
    FP = [(968, 306), (1012, 300.4), (1040, 316.4), (1043, 325), (1094, 302.6), (1100, 311), (1136, 309.6), (1143.4, 322), (1160.4, 322), (1167, 314), (1167.4, 279.6), (1178.6, 278), (1179, 343.4), (1184, 344.4), (1183.4, 394), (1180, 399.6), (1166, 400), (1163, 396), (1125, 331), (1111, 331.4), (1107.4, 341.4), (1042, 345), (978, 349), (978, 320)]
    q = cq(FP, Y, 2.6, .7, G, r=.8, y=Y - 2.6); both(q, [(1173, 361), (1175, 359), (1177, 361), (1177, 382), (1175, 384), (1173, 382)], Y, K); bevel(q, .3, 1); p += [q, twin_(q)]; T = tree(q)
    # diagonal strap, then the olive roof
    d = cq([(966, 307.4), (1012, 300.4), (1050, 284.4), (1118, 256), (1176, 249), (1181, 263.8), (1140, 281), (1043, 325), (1041, 316.4), (978, 320)], Y + 1.0, 2.2, 1.0, G, r=.6, y=Y - 1.2); p += [d, twin_(d)]; Td = tree(d)
    R0 = [(1100, 262, 13, 39), (1118, 252, 15, 41.6), (1180, 249, 15, 41.8), (1284, 246, 15, 41.6), (1292, 252, 13.4, 39.4), (1299, 259.4, 12, 36)]
    p.append(rloft([(Xn(u, 252, 18), hs([(w, zt), (w + 4.6, zt - 1.2), (24 if u < 1295 else 21, 34.4 if u < 1290 else 32), (26.6 if u < 1290 else 23, 31.6 if u < 1290 else 30), (26.6 if u < 1290 else 23, 30.2 if u < 1290 else 28.6)])) for u, _, w, zt in R0], O)); Tr = tree(p[-1])
    for s in (1, -1):
        for R in ([(1051, 1060, 287), (1073, 1082, 306)], [(1062, 1073, 283), (1084, 1094, 301)]): addp(p, paint(Td, R, s, P_))
        for R in ([(1234, 1241, 246), (1246, 1254, 260)], [(1252, 1261, 245.6), (1266, 1276, 259.4)]): addp(p, paint(Tr, R, s, P_))
        addp(p, lnC(Td, [(1044, 324), (1141, 280.4), (1180, 263)], s, E, .34, .1, 4), lnC(Tr, [(1182, 262.8), (1290, 258.6)], s, E, .3, .1, 4), lnC(T, [(1100, 311.8), (1136, 310.4), (1143, 322.8), (1161, 322.8), (1168, 314.6)], s, E, .4, .1, 3), lnC(T, [(1106, 341), (978, 347.6)], s, E, .3, .08, 4), lnC(T, [(1179.4, 285), (1179.6, 343), (1184, 344)], s, E, .3, .08, 4))
        # slotted boss and the pad below it
        b = cq([(978.6, 320), (1041, 316), (1043, 330), (1041, 344), (1036, 345.4), (986, 348), (982, 340), (979, 330)], Y + 2.6, 2.0, .9, G, r=.8, y=s * (Y + .6)); side2(b, RP([(987, 326), (989.4, 323.6), (1031, 321.4), (1034.4, 323), (1034, 326), (1031, 327.4), (990, 329.6), (987.4, 328.6)], Y + 2.6), Y - .6, s, K); p.append(b); p.append(cq([(984, 334), (1040, 331.6), (1040, 344), (986, 347)], Y + 2.4, .5, .1, G, r=.5, y=s * (Y + 2.3))); p.append(plt(RP([(987, 326), (989.4, 323.6), (1031, 321.4), (1034.4, 323), (1034, 326), (1031, 327.4), (990, 329.6), (987.4, 328.6)], Y + 2.6), s, Y + 2.35, K, .4)); addp(p, Lz([(984, 333.6), (1040, 331.2)], Y + 2.7, s, K, .4))
        b = cq([(972, 350.6), (985, 347), (990, 342.4), (1004, 341.6), (1008.6, 347.4), (1016, 347), (1016, 363.6), (1012.6, 366.6), (975, 368.6), (972, 362)], Y + 1.4, 2.6, .8, G, r=.8, y=s * (Y - 1.2)); side2(b, RP([(1005, 350), (1007.6, 349), (1007.6, 360), (1005, 361)], Y + 1.4), Y - .6, s, K); p.append(b); p.append(Lz([(980.6, 349.6), (980.6, 366)], Y + 1.4, s, K, .35))
        p += comp(1156.4, 347, 14, Y, s, M['dk'], G, .92, 9); p += bl(1172.6, 285, Y, s, 2.8, .9); p.append(tx('IRON WORKS', (1102, 315.4), (1118, 314.6), Y, s, M['wht'], 3.4))
    p.append(cq([(1008, 346), (1108, 341), (1126, 334), (1168, 402), (1168, 460), (1150, 442), (1121, 372), (1008, 366)], 15, 15, 1.4, D, r=1)); p.append(cq([(930, 352), (985, 348), (985, 400), (930, 402)], 11, 11, 1, K, r=1)); p.append(cq([(965, 300), (1100, 292), (1108, 341), (968, 350)], 21, 21, 2, D, r=1)) if 0 else None; p.append(cq([(966, 306), (1040, 302), (1040, 352), (966, 356)], 22, 22, 3, D, r=1))
    return J('Frame', [q for q in p if q])
def build_fore():
    R_, G, O, D, K, E, B, S = M['rub'], M['gry'], M['grn'], M['dk'], M['blk'], M['edg2'], M['blu'], M['stl']; p = []; X = lambda u, v=395, y=17: Xn(u, v, y); zt, zb = -26.6, -72.0
    b = rloft([(X(1004), sqr(18, zt, zb)), (X(1113), sqr(18, zt, zb)), (X(1118), sqr(17, zt - 1, zb + 1)), (X(1121), sqr(14, zt - 4, zb + 4))], R_)
    for s in (1, -1):
        for v in (374, 409): side2(b, RP([(1008, v), (1108, v - 5), (1111.4, v - 3), (1111.4, v + 1), (1108, v + 3.4), (1008, v + 8.4)], 18), 16, s, K)
    p.append(b); T = tree(b)
    for s in (1, -1):
        for v in (374, 409): addp(p, lnC(T, [(1014, v + 8.8), (1108, v + 4), (1112, v + 1), (1111.6, v - 3)], s, E, .24, .05, 4))
    c = rloft([(X(961), sqr(17.4, zt - 1, zb - .4)), (X(963.4), sqr(19.2, zt + .4, zb - 1.6)), (X(1009), sqr(19.2, zt + .4, zb - 1.6)), (X(1011), sqr(18.4, zt, zb))], G); p.append(c); Tc = tree(c)
    for s in (1, -1):
        for L, m, h in (([(966, 391), (991, 389.4), (999.4, 379.4), (1011, 378.6), (1012, 409), (967, 412.6)], O, 1.0), ([(967, 412.6), (978, 412), (975.6, 437), (964, 438)], O, .5), ([(1006, 411), (1012.6, 410.4), (1011, 431), (1005.6, 434)], O, .5), ([(979.4, 411.6), (1004, 410), (1005, 433.4), (976.6, 436.6)], G, 1.2)): p.append(cq(L, 19, 1.4, .4, m, r=.6, y=s * (18 + h)))
        p += bl(987.4, 418, 20.4, s, 1.6, .5) + bl(990.4, 421, 20.4, s, 1.6, .5) + bl(990, 430, 20.4, s, 1.2, .4)
        addp(p, Lz([(966, 390.6), (991, 389), (999.4, 379)], 20.4, s, E, .3)); addp(p, Lz([(980, 411), (1004, 409.6)], 20.6, s, E, .3))
    # front pod
    xf = -549.7; q = lambda W, e, a, c_: hs([(W - 5 - e, a - e), (W - 1.4 - e, a - 1.8 - e), (W - e, a - 5.4 - e), (W - e, c_ + 5 + e), (W - 3 - e, c_ + 1 + e), (W - 6 - e, c_ + e)])
    b = rloft([(xf, q(15.2, 1.6, -34, -72)), (xf - 1.6, q(15.2, 0, -34, -72)), (Xn(950, 400, 15), q(15.2, 0, -33.4, -72.4)), (Xn(957, 400, 15), q(14, 1, -34, -72))], D)
    for s in (1, -1): side2(b, RP([(909, 418.6), (912, 417), (936, 415.6), (937, 437), (914, 438.6), (909.6, 434)], 15.2), 13.4, s, G); side2(b, RP([(941, 412), (944, 408), (944, 446), (938, 446), (938.6, 416)], 15.2), 14, s, K)
    p.append(bevel(b, .4, 1)); Tb = tree(b); p.append(xprism(hs([(12.6, -40), (12.6, -52), (9, -57), (3, -58)]), xf + 1.0, xf - 3, D)); p.append(xprism(hs([(13, -59.6), (13, -66), (10, -69.6)]), xf + .7, xf - 3, D)); p.append(xprism(hs([(2, -46), (2, -53)]), xf + 1.3, xf, K))
    for s in (1, -1): addp(p, lnC(Tb, [(911, 386), (915, 383), (950, 380.6)], s, E, .35, .08, 3), lnC(Tb, [(908, 417), (930, 415.4), (938, 410), (940, 402)], s, K, .4, .04, 3)); p.append(tx('NO.7', (926, 435), (934, 434.4), 13.5, s, K, 3))
    # grey housing behind the grip, olive foot
    h = cq([(1088, 350), (1128, 345.6), (1157.4, 396), (1157.4, 433.6), (1121, 436.4), (1112, 436.6), (1112, 380)], 16.7, 16.7, 1.2, G, r=1); p.append(h); h = xprism(hs([(16.7, -28), (16.7, -75.5)]), -709.6, Xn(1135, 400, 16.7), G); p.append(bevel(h, .6, 1)); f = xprism(hs([(17.6, -75), (17.6, -80), (15, -81.4)]), -708.4, Xn(1157.4, 440, 17.6), O); p.append(bevel(f, .5, 1))
    for s in (1, -1):
        p.append(cq([(1125, 386.4), (1131, 386), (1131.4, 424), (1125.4, 424.6)], 17.2, .6, .2, G, r=.8, y=s * 17)); p += bl(1128, 392, 17.5, s, 1.6, .5) + bl(1128, 418.6, 17.5, s, 1.6, .5); p.append(cq([(1132, 429), (1138, 427.6), (1141, 429.4), (1135, 431)], 16.9, .4, .1, K, r=.5, y=s * 16.7)); addp(p, Lz([(1122, 437), (1157, 435)], 17.7, s, E, .35))
    return J('Fore', [q for q in p if q])
def build_receiver():
    O, G, D, K, E, B, S, W = M['grn'], M['gry'], M['dk'], M['blk'], M['edg2'], M['blu'], M['brl'], M['wht']; p = []; Y = 22.0; zd = -5.0; X = lambda u, y=12: Xn(u, 312, y)
    # olive side under the roof with its latches
    b = cq([(1176, 262), (1290, 257), (1300, 263), (1300, 285), (1268, 287), (1250, 289.6), (1187, 292), (1178, 286)], Y, Y, 2.4, O, r=1); p.append(bevel(b, .4, 1)); e_ = cq([(1268, 263), (1297, 260.6), (1303, 268), (1308.6, 280), (1307, 294), (1302, 302.4), (1282, 303.6), (1275, 299), (1270, 289)], 25, 25, 5.0, O, r=2); p.append(bevel(e_, .8, 2))
    for s in (1, -1):
        p.append(cq([(1179, 271), (1187, 270.4), (1187.4, 284), (1180, 285)], 23.4, 2, .7, G, r=.8, y=s * 21.6)); p.append(cq([(1193.6, 271.6), (1202.4, 271), (1202.8, 281), (1194, 281.6)], 23, 1, .4, G, r=.6, y=s * 22)); p.append(cq([(1253, 267), (1269, 266), (1269, 286), (1252.6, 287)], 24, 2, .6, D, r=.8, y=s * 22)); p.append(cq([(1254, 268), (1264, 267.6), (1264.6, 279), (1254, 279.6)], 25, 1.4, .5, G, r=1.4, y=s * 23.8)); p.append(cq([(1253, 281.4), (1268, 280.6), (1268, 286), (1253, 286.8)], 25, 1, .3, G, r=.5, y=s * 23.8)); p.append(cq([(1270.6, 270), (1277, 269.6), (1278.4, 273), (1278, 279.6), (1271, 280)], 26.4, 1.6, .6, G, r=1, y=s * 25)); pass
    # bolt cylinder with its windows
    c = lx(0, zd, [(X(1132), .4), (X(1132), 14), (X(1134), 17), (X(1143), 17), (X(1145), 14.4), (X(1148), 14.4), (X(1149), 16), (X(1152), 16), (X(1153), 14), (X(1172), 14), (X(1178), 13.6), (X(1182), 14.6), (X(1192), 14.6), (X(1193), 15.6), (X(1196), 16.2), (X(1254), 16.2), (X(1262), 15.4), (X(1267), 13), (X(1270), 9), (X(1270), .4)], S, 72)
    for u0, u1 in ((1222, 1236), (1250, 1259)):
        for s in (1, -1): q = rcut(rs(X(u0), X(u1), -.95, .95, 16.2, 1.4) if s > 0 else [(x, math.pi - a) for x, a in rs(X(u0), X(u1), -.95, .95, 16.2, 1.4)][::-1], 13.2, 30, D); q.data.transform(Matrix.Translation((0, 0, zd))); cut(c, q)
    p.append(c)
    p.append(lx(0, zd, [(X(1066), .4), (X(1066), 14), (X(1070), 15.6), (X(1134), 15.6), (X(1134), .4)], D, 64)); p += [lx(0, zd, [(X(u), 15), (X(u), 17.4), (X(u + 5), 17.4), (X(u + 5), 15)], m_, 64) for u, m_ in ((1098, D), (1110, G), (1121, D))]
    for u in (1137, 1174, 1194, 1215, 1240): p.append(lx(0, zd, [(X(u), 13), (X(u), {1137: 17.4, 1174: 14.4, 1194: 16.0, 1215: 16.5, 1240: 16.5}[u]), (X(u + 1.2), {1137: 17.4, 1174: 14.4, 1194: 16.0, 1215: 16.5, 1240: 16.5}[u]), (X(u + 1.2), 13)], G, 72))
    # blue-grey magazine housing
    h = cq([(1187.6, 341), (1258, 336.4), (1264, 341), (1274, 353), (1279, 372), (1285, 391), (1283, 397), (1277, 399.6), (1269, 387), (1252, 387.6), (1200, 390.4), (1188, 395), (1180, 395), (1180, 350)], 20, 20, 3.2, B, r=1)
    for s in (1, -1): side2(h, RP([(1191, 367), (1194, 365), (1210, 363.6), (1215, 366), (1217, 370), (1215, 375), (1210, 377.4), (1194, 379), (1191, 376)], 20), 18, s, D)
    p.append(bevel(h, .5, 2)); T = tree(h)
    for s in (1, -1):
        p.append(cq([(1192, 369), (1210, 367.4), (1213.6, 371), (1210, 375), (1192, 376.6)], 19.8, 1, .4, B, r=1, y=s * 18.6)); p += bl(1194.6, 373.6, 19.6, s, 1.8, .7); p.append(tx('IRB 762-061 / AP.HEAVY', (1194.6, 348.6), (1258, 345), 20, s, W, 7)); p.append(cq([(1272, 356), (1276, 356), (1284, 390), (1281, 396), (1276, 390)], 21.4, 1.2, .5, D, r=.8, y=s * 20.4)); p += bl(1281, 392, 21.4, s, 1.6, .6)
    # inner core and the two dark upper blocks
    p.append(cq([(1100, 262), (1300, 256), (1300, 290), (1180, 294), (1100, 292)], 17, 17, 2, D, r=1)); p.append(cq([(1176, 330), (1270, 328), (1280, 345), (1180, 350)], 15, 15, 1, D, r=1)); p.append(cq([(1064, 263), (1087, 249), (1100, 247.4), (1130, 246), (1130, 268), (1092, 271), (1086, 260)], 9.6, 9.6, 2.0, B, r=1)); p.append(cq([(1062, 263), (1083, 260.4), (1090, 271), (1110, 270), (1110, 290), (1090, 290)], 12.4, 12.4, 1.6, D, r=1))
    q = cq([(1286, 252), (1354, 248.6), (1360, 249), (1365, 255.6), (1365, 267.4), (1360, 272), (1296, 273)], 13.4, 13.4, 3.6, B, r=1); p.append(bevel(q, .5, 2)); q = rloft([(Xn(u, 286, 16), sqr(w, zt, -1, .7)) for u, w, zt in ((1290, 16, 25), (1398, 16, 25), (1406, 15, 24), (1413, 13.4, 22))], B); p.append(q); Tq = tree(q)
    for s in (1, -1): p += bl(1357.6, 263.6, 13.4, s, 2.0, .7); addp(p, lnC(Tq, [(1314, 287), (1395, 283.4)], s, G, 1.0, .5, 4), Lz([(1300, 258), (1362, 255.6)], 13.5, s, E, .3))
    p.append(cq([(1364, 266), (1370, 267), (1370, 275), (1356, 276)], 9, 9, 1, G, r=1))
    # flat rear sight block
    r_ = cq([(1287, 224), (1290, 220.4), (1310, 219.4), (1324, 250), (1284.6, 252)], 7.4, 7.4, .8, B, r=1); p.append(bevel(r_, .4, 1)); p.append(cq([(1276, 224), (1290, 222), (1290, 252), (1274, 252)], 5.6, 5.6, .8, K, r=1))
    for s in (1, -1): p.append(Lz([(1288, 224.6), (1290.4, 221), (1310, 220)], 7.4, s, E, .35)); p.append(tx('2', (1292.6, 230), (1296, 230), 7.4, s, K, 5))
    return J('Receiver', [q for q in p if q])
def build_rail():
    S, D, K, E = M['stl'], M['dk'], M['blk'], M['edg2']; p = []; Y = 9.6
    b = cq([(1074, 244), (1078, 240.4), (1088, 238.4), (1096, 229), (1098, 224.6), (1103, 222.6), (1128, 224), (1264, 219.4), (1267.6, 222.6), (1266, 241), (1262, 244), (1092, 248), (1076, 247)], Y, Y, 1.4, S, r=1)
    for i in range(7): both(b, [(1160 + 10.4 * i, 219 - .1 * i), (1164.6 + 10.4 * i, 219 - .1 * i), (1166.6 + 10.4 * i, 226.2 - .3 * i), (1162 + 10.4 * i, 226.4 - .3 * i)], Y, K)
    p.append(bevel(b, .4, 1)); p.append(cq([(1112, 232), (1262, 226), (1264, 243), (1108, 248)], 12.6, 12.6, 1.6, D, r=1))
    for s in (1, -1):
        for u in (1161, 1207): p.append(cq([(u, 240), (u + 4, 235.6), (u + 24, 234.6), (u + 29, 242.6), (u + 4, 246)], 14.4, 1.6, .7, S, r=.8, y=s * 12.6)); p.append(cq([(u - 1, 238), (u + 3.4, 235), (u + 5, 245.6), (u, 246)], 14, 1.6, .3, K, r=.6, y=s * 12.2))
        p.append(Lz([(1100, 224.6), (1106, 224), (1128, 225.6)], Y, s, E, .4)); p.append(Lz([(1094, 247), (1106, 243), (1112, 237), (1118, 226)], Y, s, E, .35))
    return J('Rail', p)
def build_scope():
    O, D, K, E, S, G, B = M['olv'], M['dk'], M['blk'], M['edg2'], M['blu'], M['gry'], M['stl']; p = []; zc = 86.3; X = lambda u, y=24: Xn(u, 172, y); xf = Xn(971, 172, 0)
    p.append(lx(0, zc, [(xf - 16, 21), (xf - 10, 23), (xf - 9, 24.6), (xf - 1, 26), (xf, 27), (xf, 29), (xf - 1, 30), (xf - 6, 31.4), (xf - 9, 32), (xf - 9, 21)], O, 80))
    p.append(lx(0, zc, [(xf - 8, 26), (xf - 8, 32.2), (X(1005), 33.2), (X(1038), 33.2), (X(1038.6), 32.2), (X(1040), 32.2), (X(1040.6), 33), (X(1044), 32.6), (X(1076), 21.6), (X(1080), 20.8), (X(1116), 20.6), (X(1117), 19.6), (X(1118), 19.4), (X(1119), 17), (X(1136), 17), (X(1158, 15), 17), (X(1160, 15), 19.6), (X(1168, 15), 20.4), (X(1236, 15), 20.4), (X(1240, 15), 17.4), (X(1262, 15), 17.4), (X(1264, 15), 20), (X(1266, 15), 21.6), (X(1272, 15), 22), (X(1280, 15), 22), (X(1281, 15), 23.2), (X(1328, 15), 23.2), (X(1329, 15), 22), (X(1329, 15), 12)], O, 80))
    p.append(lx(0, zc, [(X(1329, 15), 12), (X(1329, 15), 23.6), (X(1342, 15), 22.6), (X(1343, 15), 21), (X(1345, 15), 20.4), (X(1347, 15), 17.8), (X(1351, 15), 17.8), (X(1352, 15), 16.4), (X(1355, 15), 16.4), (X(1356, 15), 17.6), (X(1362, 13), 16.4), (X(1365, 13), 14), (X(1365, 13), 11), (X(1359, 13), 10), (X(1359, 13), .4)], D, 72)); xa, xb = X(1330, 15), X(1342, 15)
    for i in range(30): a = 2 * math.pi * i / 30; p.append(fix_(_mesh('rb', [tuple(at3(x, r * math.cos(a + d), zc + r * math.sin(a + d))) for r, w in ((21.6, .075), (24.2, .06)) for x, d in ((xa, -w), (xb, -w), (xb, w), (xa, w))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], D)))
    p.append(lx(0, zc, [(xf - 1.2, 26.2), (xf - 9, 24.3), (xf - 14, 23.2), (xf - 14, 22), (xf - 9, 23), (xf - 1.6, 25.4)], D, 80)); p.append(lx(0, zc, [(xf - 15, .3), (xf - 15, 22), (xf - 17, 22), (xf - 17, .3)], K, 56)); p.append(lx(0, zc, [(xf - 9, .3), (xf - 9.6, 12), (xf - 11, 21.6), (xf - 11.6, 21.6), (xf - 10, .3)], M['lens'], 56))
    # sun shade: a shell on the bell whose lower edge is traced
    R0 = 34.6; ED = [(990, 126), (1002, 135), (1037, 162.6), (1053, 162.6), (1092, 187), (1108, 183), (1114, 170), (1119, 153.6), (1139, 147.6)]; eg = [oncz(u, v, R0, zc) for u, v in ED]; eg = sorted(eg, reverse=True); ex = [q[0] for q in eg]; x0 = ex[0] + 6; xm = Xn(1122, 119, 0); xl = min(ex)
    h = lx(0, zc, [(x0, R0 - 2), (x0, R0 - .6), (x0 - .8, R0), (xm, R0), ((xm + xl) / 2, R0 - 6), (xl - .5, R0 - 13), (xl - .5, R0 - 15), ((xm + xl) / 2, R0 - 8), (xm, R0 - 2), (x0, R0 - 2)], O, 96); bw = bmesh.new(); bw.from_mesh(h.data); bmesh.ops.remove_doubles(bw, verts=bw.verts, dist=.01); bmesh.ops.recalc_face_normals(bw, faces=bw.faces); print('SHADE open edges', sum(1 for e in bw.edges if not e.is_manifold)); bw.to_mesh(h.data); bw.free()
    zed = [(x, zc + R0 * math.sin(a)) for x, a in eg]; zed = [(x0 + 2, zed[0][1])] + zed + [(xl - 4, zed[-1][1])]
    print('SHADE edge', [(round(x, 1), round(z, 1)) for x, z in zed]); bh = bmesh.new(); bh.from_mesh(h.data)
    for x_ in [q[0] for q in zed] + [(q[0] + w[0]) / 2 for q, w in zip(zed, zed[1:])]:
        bmesh.ops.bisect_plane(bh, geom=bh.verts[:] + bh.edges[:] + bh.faces[:], plane_co=(x_, 0, 0), plane_no=(1, 0, 0), dist=1e-4)
    for (xa, za_), (xb, zb__) in zip(zed, zed[1:]):                                       # slice along each traced edge segment, then drop what lies under it
        if xa - xb < .02: continue
        k = (za_ - zb__) / (xa - xb); G_ = [f for f in bh.faces if xb - 1e-3 <= f.calc_center_median().x <= xa + 1e-3]; ge = list({e for f in G_ for e in f.edges}); gv = list({v for f in G_ for v in f.verts})
        bmesh.ops.bisect_plane(bh, geom=gv + ge + G_, plane_co=(xa, 0, za_), plane_no=(-k, 0, 1), dist=1e-4)
    def ze(x): return float(_np.interp(-x, [-q[0] for q in zed], [q[1] for q in zed]))
    bmesh.ops.delete(bh, geom=[f for f in bh.faces if f.calc_center_median().z < ze(f.calc_center_median().x)], context='FACES'); ol = [e for e in bh.edges if e.is_boundary]; bmesh.ops.holes_fill(bh, edges=ol, sides=0); bh.to_mesh(h.data); bh.free(); fix_(h); print('SHADE zmin', round(min(v.co.z for v in h.data.vertices), 1), 'want', round(min(z for x, z in zed), 1))
    p.append(h); Th = tree(h)
    for s in (1, -1):
        for i in range(3): addp(p, lnC(Th, [(1000 + 9.4 * i, 120), (1008 + 9.4 * i, 124), (1014 + 9.4 * i, 130), (1019.6 + 9.4 * i, 139)], s, K, 1.5, .02, 2)); pass
        addp(p, lnC(Th, [(1003, 135), (1037, 161.6), (1053, 161.6), (1092, 186), (1107, 182)], s, E, .34, .1, 3), lnC(Th, [(1084, 120.6), (1096, 130), (1100, 142), (1101, 164), (1097, 167), (1090, 164), (1058, 146)], s, K, .3, .03, 3), lnC(Th, [(1034, 145.6), (1056, 145), (1053, 160)], s, E, .24, .05, 3)); p += bl(1105.6, 177, 0, s, 2.6, .6) if 0 else []
        q = hit(Th, 1105.6, 176); addp(p, *( [lathe3(mir(q[0] - q[1] * .3, s), mir(q[0] + q[1] * 1.0, s), [(0, .3), (0, 2.6), (.7, 2.6), (1, 2.1), (1, 1.3), (.5, 1.1), (.5, .3)], G, 20)] if q[0] is not None else []))
        for i in range(6): addp(p, lnC(tree(p[1]), [(1026.6, 177.6 + 2.6 * i), (1041.4 - .4 * i, 177 + 2.6 * i)], s, M['wht'], .5, .04, 4))
    # flip tab on the rim
    t = cq([(958, 107), (1008.6, 106), (1016, 112), (1021, 119), (976, 124), (965, 114)], 4.6, 4.6, .8, G, r=.8); both(t, [(985, 109.6), (998, 109), (998.6, 114), (985.4, 114.8)], 4.6, K); p.append(t); p.append(cq([(957, 107), (966, 106.8), (966, 114), (958.6, 114)], 6, 6, .6, D, r=.6))
    # elevation turret
    cx = Xn(1182, 120, 0); L = [(107, .4), (107, 16), (122.4, 15.8), (122.6, 17), (128, 17), (128.4, 16.4), (128.8, 17), (132, 17), (133.6, 15.6), (133.6, .4)]; k = (Zn(1182, 104.6, 0) - 104.6) / (133.6 - 104.6); L = [(104.6 + (z - 104.6) * k, r) for z, r in L]; z0, z1 = L[0][0], L[-1][0]; p.append(lathe3(at3(cx, 0, z0), at3(cx, 0, z1), [((z - z0) / (z1 - z0), r) for z, r in L], D, 64)); za, zb_ = z0 + (z1 - z0) * .6, z0 + (z1 - z0) * .93
    for i in range(24): a = 2 * math.pi * i / 24; p.append(fix_(_mesh('kn', [tuple(at3(cx + r * math.cos(a + d), r * math.sin(a + d), z)) for r, w in ((16.6, .075), (17.8, .055)) for z, d in ((za, -w), (za, w), (zb_, w), (zb_, -w))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], D)))
    for i in range(36): a = 2 * math.pi * i / 36; h_ = .34 if i % 3 == 0 else .18; p.append(fix_(_mesh('tk', [tuple(at3(cx + 16.1 * math.cos(a + d), 16.1 * math.sin(a + d), z0 + (z1 - z0) * z)) for z, d in ((.2, -.012), (.2, .012), (.2 + h_, .012), (.2 + h_, -.012))], [(0, 1, 2, 3)], M['wht'])))
    # windage dial, one each side
    y1 = 40.0; a_, b_ = CAM.at_y(1221.4, 172.6, y1)
    for s in (1, -1):
        p += [ycm(a_, b_, r, s, u, v, m, 64) for r, u, v, m in ((17.4, 16, 28, D), (18.4, 28, 33, D), (17.6, 33, y1 - 2, O), (16.4, y1 - 3, y1, O), (9.6, y1 - 1, y1 + .8, G))]
        for i in range(40): a = 2 * math.pi * i / 40; p.append(fix_(_mesh('kd', [tuple(at3(a_ + r * math.cos(a + d), s * y, b_ + r * math.sin(a + d))) for r, w in ((18.1, .05), (19.0, .035)) for y, d in ((28.4, -w), (32.6, -w), (32.6, w), (28.4, w))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], D)))
        p.append(Lz([(1217.6, 181), (1230.6, 165)], y1 + .8, s, K, 1.3))
    # tilted battery cap on the eyepiece
    for s in (1,):
        d = Vector((-.12, .62, .78)).normalized(); c0 = at3(Xn(1303, 146, 12), 12.5, zc + 16); p.append(lathe3(c0, c0 + d * 14, [(0, .4), (0, 11), (.45, 11), (.5, 13), (.9, 13), (1, 12), (1, .4)], D, 48)); p.append(lathe3(c0 + d * 13.6, c0 + d * 14.6, [(0, .4), (0, 11.4), (.8, 11.4), (1, 10.8), (1, .4)], O, 48)); e = d.orthogonal().normalized(); p.append(tube_path('sl', [c0 + d * 14.7 - e * 9, c0 + d * 14.7 + e * 9], .8, K, 6)); mat(p[-1], K)
        p.append(cq([(1289, 146), (1334, 150), (1333, 162), (1320, 162), (1319, 156), (1308, 156), (1306, 163), (1292, 163)], 22.4, 1.6, .6, G, r=1, y=20.6))
    # two ring mounts
    for u0, u1, v0, f0, f1 in ((1147, 1168, 162, 1134.6, 1156.6), (1250, 1270.6, 160.6, 1236.6, 1258)):
        x0, x1 = Xn(u0, 170, 23), Xn(u1, 170, 23); xa, xb = Xn(f0, 215, 15), Xn(f1, 215, 15)
        r_ = xprism(hs([(8, 108.6), (21.6, 97), (23.4, 94), (23.4, 87.6)]), x0, x1, S); p.append(bevel(r_, .5, 1)); r_ = xprism(hs([(23.4, 86.6), (23.4, 78), (21, 76), (14, 66), (6, 64)]), x0, x1, S); p.append(bevel(r_, .5, 1)); p.append(xprism(hs([(22, 88), (22, 86)]), x0 - .6, x1 + .6, K))
        p.append(rloft([(x0 + (xa - x0) * k + (.0), hs([(15, 78 - 1 * k), (15, 46)])) for k in ()], S)) if 0 else None
        L = cq([(f0 + 4, 192), (f0 + 10, 183), (f1 + 11, 182), (f1 + 2, 193), (f1, 202), (f1, 231), (f0, 232), (f0, 206)], 15, 15, 1.2, S, r=1); p.append(bevel(L, .4, 1))
        for s in (1, -1):
            p += bl((f0 + f1) / 2 - .4, 224.4, 15, s, 2.8, .8); p.append(Lz([(f0 + 3, 206), (f0 + 3, 229)], 14.9, s, E, .3)); p.append(Lz([(u0, 162.6), (u1, 162)], 23.4, s, E, .3))
            for u in (u0 + 1.6, u1 - 5.6): c_ = at3(Xn(u, 157, 18), s * 17.4, 101.4); n_ = Vector((0, s * .65, .76)); p.append(lathe3(c_ - n_ * 1, c_ + n_ * .7, [(0, .3), (0, 2.6), (1, 2.6), (1, .3)], K, 18))
    return J('Scope', [q for q in p if q])
def build_stock():
    O, G, D, K, E, B, R_, S, W = M['grn'], M['gry'], M['dk'], M['blk'], M['edg2'], M['blu'], M['drb'], M['stl'], M['wht']; p = []
    # olive spine with the bolt slot
    a = cq([(1262, 333), (1272, 318), (1276, 303), (1278.6, 303), (1279, 316), (1282, 324), (1288, 328.6), (1350, 326.4), (1354, 323), (1363, 311), (1368, 310), (1418, 308), (1421, 322), (1426, 327), (1498, 324), (1498, 330), (1270, 341)], 17.6, 17.6, 1.4, O, r=1); p.append(bevel(a, .4, 1)); T = tree(a); p.append(cq([(1276, 296), (1330, 294), (1412, 292), (1424, 300), (1424, 326), (1284, 332)], 13.4, 13.4, 1, D, r=1))
    for s in (1, -1): addp(p, lnC(T, [(1279.6, 317), (1283, 325.6), (1289, 329.6), (1350, 327.4), (1355, 324), (1364, 312), (1417, 309.6)], s, E, .34, .1, 3)); p += [tx(t, (1365, v), (1381, v - .6), 17.6, s, W, 3) for t, v in (('SERIAL', 318.4), ('0720-11', 322), ('PROOFED', 325.6))]
    for y in (13.4, 15.2): h = hose([(1326, 315 - (y - 13) * .8, y), (1346, 314 - (y - 13) * .8, y), (1352, 310 - (y - 13), y), (1360, 304.6 - (y - 13), y), (1370, 303 - (y - 13), y), (1412, 301.6 - (y - 13), y)], .9, G, 0, 3, 10, 2); p += [h, twin_(h)]
    # dark lower frame: trigger bow, grip and bridge
    f = cq([(1270, 341), (1500, 330.6), (1502, 345), (1490, 366), (1478, 386), (1466, 411), (1466, 429.6), (1404, 454), (1388, 448), (1366, 424), (1352, 404), (1331, 393.4), (1300, 394.6), (1296, 400), (1291, 402), (1284, 398), (1278, 372)], 13.6, 13.6, 5.0, R_, r=2)
    both(f, cr([(1283, 372), (1283.6, 358), (1288, 352.4), (1300, 351.4), (1336, 350.4), (1341.6, 354), (1342, 362), (1338, 374), (1330, 382.4), (1322, 385), (1290, 385), (1285, 380)], 1), 13.6, D); both(f, cr([(1367, 366), (1369, 355), (1374, 349.4), (1382, 347.6), (1448, 344.4), (1454, 349), (1452, 356), (1430, 394), (1425, 404), (1410, 411), (1397, 413), (1391, 416), (1385, 413), (1379, 402), (1370, 380)], 1), 13.6, B)
    p.append(bevel(f, .8, 2)); Tf = tree(f); g = vloft([(388, 1331, 1364, 11), (394, 1333, 1367, 14.0), (404, 1337, 1373, 15.2), (414, 1341, 1380, 15.6), (426, 1348, 1390, 15.6), (438, 1355, 1397, 15.4), (450, 1359, 1399, 15), (460, 1362, 1394, 14.4), (466, 1364, 1386, 13), (469, 1367, 1379, 10)], M['stk']); p.append(g)
    for s in (1, -1): addp(p, lnC(Tf, [(1331, 393), (1356, 391.6), (1366, 395), (1373, 409), (1383, 428), (1384, 438), (1377, 454), (1364, 463.6), (1352, 465)], s, K, .5, .04, 3)); pass
    # strut
    t = cq([(1464, 340), (1500, 338), (1494, 366), (1480, 390), (1471, 414), (1438, 416), (1436, 408), (1437, 400), (1443, 390), (1463, 352)], 11, 11, 1.6, B, r=1)
    for s in (1, -1): side2(t, RP([(1465, 359), (1470, 360), (1470, 363), (1456, 397), (1447, 397.4)], 11), 9.4, s, K)
    p.append(bevel(t, .4, 1)); p.append(cq([(1410, 408), (1424, 403), (1430, 413), (1466, 411.6), (1466, 428), (1402, 426)], 13.0, 13.0, 2, R_, r=1))
    for s in (1, -1): p.append(cq([(1465.4, 362), (1468.6, 363), (1454, 395), (1449, 395.4)], 10.6, .8, .2, B, r=.6, y=s * 10)); pass
    for s in (1, -1):
        q = cq([(1466, 349.6), (1485, 348.4), (1493, 352), (1490, 364), (1476, 389), (1468, 410), (1438, 412), (1434.4, 407), (1436, 398), (1444, 388)], 15.0, 1.3, .8, B, r=1, y=s * 13.9); side2(q, RP([(1468, 358), (1475, 359), (1476, 362), (1460, 397), (1450, 397.6)], 15), 14.2, s, K); p.append(q); p.append(cq([(1469, 361), (1473, 362), (1458, 394), (1453, 394.6)], 14.8, .5, .2, B, r=.6, y=s * 14.4)); p += bl(1482, 354, 15.2, s, 1.6, .5)
    # buffer tube, cheek riser
    p.append(lx(0, 9.0, [(Xn(1404, 282, 8), .4), (Xn(1404, 282, 8), 11.6), (Xn(1412, 282, 8), 12), (Xn(1428, 282, 8), 9.4), (Xn(1500, 282, 8), 9.4), (Xn(1500, 282, 8), .4)], G, 56))
    q = rloft([(Xn(u, v, w), dome(w, zt, Zn(u, v, w), 12)) for u, v, w, zt in ((1398, 258, 11.4, 32.6), (1400, 262, 13, 34.4), (1405, 264, 13.4, 35.2), (1419, 268.4, 13.4, 35.4), (1431, 271.6, 13.4, 35.6), (1512, 270, 13.4, 35.4))], O); p.append(q); Tk = tree(q)
    for s in (1, -1): addp(p, lnC(Tk, [(1406, 252), (1408, 259), (1420, 264.6), (1433, 267.4), (1476, 266)], s, K, 1.0, .03, 3))
    for s in (1, -1): addp(p, lnC(Tk, [(1416, 251), (1431, 267), (1440, 271.6), (1490, 270.4)], s, E, .3, .08, 3)); addp(p, lnC(Tk, [(1440, 266.4), (1455, 266)], s, K, .5, .04, 3))
    p.append(rloft([(Xn(u, 262, 14), dome(w, z, -20, 13)) for u, w, z in ((1498, 14.4, 34.6), (1535, 15, 34.6), (1545, 15.2, 34.2))], M['stk']))
    # side bar, vents and the raised plate
    b = cq([(1418.6, 303), (1424, 295), (1431, 292.6), (1478, 291), (1483, 293.8), (1545, 290.6), (1552, 295), (1554, 303), (1553, 314), (1546, 321.6), (1480, 325.4), (1432, 327), (1424, 324), (1420, 316)], 20, 20, 1.6, O, r=1)
    for s in (1, -1): side2(b, RP([(1438, 294.4), (1479, 292), (1479, 325), (1438, 326)], 20), 14, s, K)
    p.append(bevel(b, .5, 2)); q = cq([(1480, 292), (1497, 254), (1500, 252.8), (1525, 251.8), (1528, 253.4), (1543, 289), (1543, 300), (1480, 300)], 18.6, 18.6, 1.4, O, r=1); p.append(bevel(q, .5, 2)); Tb = tree(b)
    for s in (1, -1):
        for u0, u1 in ((1441, 1448.6), (1451, 1459), (1462.4, 1469), (1472, 1477)): p.append(cq([(u0, 298), (u0 + 1.4, 295), (u1 - 1, 294.6), (u1, 297), (u1, 321), (u1 - 1.4, 324), (u0 + 1, 324.4), (u0, 322)], 20.6, 3.4, .8, D, r=.8, y=s * 17.4))
        p.append(cq([(1482, 295), (1545, 291.6), (1551, 296), (1552.6, 303), (1551.6, 313.4), (1545.6, 320), (1482, 324)], 20.8, 1, .5, G, r=1, y=s * 20)); side2(p[-1], RP([(1504, 304.4), (1532, 303), (1532, 310), (1504, 311.6)], 20.8), 20.2, s, D); p.append(plt(RP([(1498, 270), (1532, 268.4), (1534, 273), (1496, 274.6)], 18.6), s, 18.5, M['stk'], .35))
        p += bl(1432, 311, 20, s, 2.2, .8) + bl(1494, 309, 21, s, 2.8, .8) + bl(1543.6, 306, 21, s, 2.2, .7) + bl(1550, 305, 20.6, s, 1.8, .7) + bl(1510.6, 288, 18.6, s, 1.6, .5); addp(p, Lz([(1481, 291), (1497.6, 254.4), (1526, 253), (1542, 288)], 18.7, s, E, .35)); addp(p, lnC(Tb, [(1420.4, 303), (1425, 296.6), (1431, 294), (1437, 293.8)], s, E, .3, .06, 3))
    # blue panel stack
    p.append(cq([(1500, 326), (1546, 322), (1546, 440), (1500, 432), (1478, 400)], 12.6, 12.6, 1.4, D, r=1)); q = cq([(1506, 341), (1543.6, 338), (1542, 351.6), (1504, 354)], 15.6, 15.6, 1, B, r=1); p.append(q); q = cq([(1488, 380), (1504, 355.4), (1541, 352.6), (1541.6, 394.6), (1489, 397)], 17, 17, 1.2, B, r=1)
    for s in (1, -1): side2(q, RP([(1501, 385), (1506, 378.4), (1533.4, 376), (1534, 384.4), (1501, 387)], 17), 15.4, s, M['stk'])
    p.append(bevel(q, .4, 1)); p.append(cq([(1476, 398), (1541, 394.6), (1541, 398.4), (1476, 402)], 18.4, 18.4, .5, S, r=.6)); q = cq([(1476, 402), (1540, 398.8), (1535, 421), (1468, 427.6), (1467, 418)], 16.4, 16.4, 1.4, B, r=1); p.append(bevel(q, .4, 1)); p.append(cq([(1524, 422), (1540, 400), (1540, 424), (1530, 441), (1519, 443), (1514, 440), (1527, 436)], 15, 15, 1.2, B, r=1))
    for s in (1, -1):
        p.append(cq([(1490, 426.4), (1507, 424.6), (1500, 437), (1522, 435.6), (1522, 440), (1500, 443.4), (1496, 442)], 15.4, 2.2, .5, S, r=.6, y=s * 12.6)); p += bl(1539.6, 384, 17, s, 1.6, .5) + bl(1511.6, 347, 15.6, s, 1.6, .5); addp(p, Lz([(1489, 378), (1504, 355), (1541, 352.4)], 17.1, s, E, .35)); pass
        c = R_x(1508.4, 365, 17); p.append(ycm(c[0], c[1], 4.2, s, 16.6, 17.4, D, 24)); p.append(ycm(c[0], c[1], 3.0, s, 17, 17.6, B, 24)); p += [Lz([(1523, 362), (1523, 369), (1534.6, 368.4), (1534.6, 361.4)], 17.1, s, K, .5)]
    p.append(cq([(1473, 427), (1488, 426), (1494, 440), (1480, 441.6)], 14, 14, 1, D, r=1))
    # rubber butt
    b = cq(cr([(1532, 241), (1548, 239.6), (1562, 241.6), (1572, 248), (1578, 257), (1580.4, 272), (1577, 296), (1569, 346), (1566.6, 400), (1563.6, 424), (1557, 436), (1547, 441.4), (1530, 442), (1538, 421), (1552, 398), (1553, 360), (1546, 336), (1549, 300), (1549, 272), (1545, 256)], 1), 14.6, 14.6, 5.0, M['btt']); p.append(b); Tn = tree(b)
    q = cq([(1546, 334), (1556, 356), (1555.6, 397), (1541, 418), (1541, 336)], 15.6, 15.6, 1.2, M['stk'], r=1); p.append(q)
    for s in (1, -1): p += bl(1545, 402, 15.6, s, 2, .7); addp(p, lnC(Tn, [(1545, 246), (1553, 258), (1557, 276), (1557, 300), (1553, 334), (1562, 356), (1561, 398), (1544, 424)], s, K, .45, .05, 4), lnC(Tn, [(1569, 262), (1571, 280), (1566, 330), (1562, 372)], s, E, .2, .04, 4))
    return J('Stock', [q for q in p if q])
def R_x(u, v, y): return CAM.at_y(u, v, y)
def build_bolt():
    D, G, S, K = M['dk'], M['gry'], M['stl'], M['blk']; y1 = 44.0; a, b = CAM.at_y(1322, 313.6, y1); p = [ycm(a, b, 8.4, 1, 20, 24, D, 40), ycm(a, b, 9.4, 1, 23, 40, D, 40), ycm(a, b, 8.6, 1, 40, y1 - 1, D, 40), ycm(a, b, 7.0, 1, y1 - 1.6, y1, G, 40), ycm(a, b, 4.4, 1, 8, 22, G, 32)]
    for i in range(30):
        t = 2 * math.pi * i / 30; p.append(fix_(_mesh('kb', [tuple(at3(a + r * math.cos(t + d + sk), y, b + r * math.sin(t + d + sk))) for r, w in ((9.2, .07), (9.9, .03)) for y, d, sk in ((23.6, -w, 0), (39.4, -w, .3), (39.4, w, .3), (23.6, w, 0))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], D)))
    return J('Bolt', p)
def build_mag():
    B, O, D, K, E, G, W = M['blu'], M['grn'], M['dk'], M['blk'], M['edg2'], M['gry'], M['wht']; p = []; Y = 9.0
    b = cq([(1174, 380), (1264, 376), (1267, 400), (1267.6, 438), (1272, 458), (1276, 480), (1276, 499.6), (1232, 519), (1220, 520), (1174.6, 522)], Y, Y, 2.0, B, r=1)
    for s in (1, -1):
        for L in ([(1203, 445.4), (1216, 444.6), (1216, 469.4), (1203, 471)], [(1224, 444), (1236, 443.2), (1236, 469), (1224, 470.4)]): side2(b, RP(L, Y), Y - 1.8, s, M['stk'])
        side2(b, RP([(1193, 396), (1195, 395), (1195, 505), (1193, 505)], Y), Y - 1.6, s, K); side2(b, RP([(1197, 396), (1198, 396), (1198, 505), (1197, 505)], Y), Y - 1.2, s, K)
    p.append(bevel(b, .4, 1)); f = cq([(1173.6, 508), (1216, 506.4), (1222, 510), (1229.6, 517.6), (1228.6, 521), (1174, 526.6)], 10.6, 10.6, .8, O, r=1); p.append(bevel(f, .4, 1)); p.append(cq([(1228, 518.4), (1276, 498), (1277, 500.6), (1230, 521.6)], 9.8, 9.8, .5, D, r=.6))
    for s in (1, -1):
        p.append(cq([(1214, 395), (1222, 394), (1240, 410), (1256, 423), (1267, 424), (1267, 428.4), (1254, 429), (1234, 414)], Y + 1.4, 1, .5, B, r=.8, y=s * (Y + .4))); p += bl(1204.6, 418.6, Y, s, 2.4, .7) + bl(1204.6, 484.6, Y, s, 2.4, .7) + bl(1218.6, 468, Y, s, 1.2, .4)
        p += [Lz([(1202, 472), (1216, 470.4)], Y, s, E, .4), Lz([(1224, 471.4), (1236, 470)], Y, s, E, .4), Lz([(1204, 445), (1216, 444)], Y, s, K, .4), Lz([(1247, 501.6), (1272, 491.6)], Y, s, K, .3), Lz([(1174, 509), (1216, 507.4), (1229, 518)], 10.7, s, E, .35)]
        p += [plt(RP([(1213.6 + 6 * k * math.sin(math.radians(36 * i)), 404 - 6 * k * math.cos(math.radians(36 * i))) for i, k in ((i, 1 if i % 2 == 0 else .45) for i in range(10))], Y), s, Y - .1, W, .4)]
    return J('Mag', [q for q in p if q])
def build_lever():
    g = M['pnl']; return J('Lever', [hose([(1262, 424, 0), (1268, 425.6, 0), (1276, 423, 0), (1284, 416, 0), (1290, 408, 0), (1292, 398, 0)], 2.4, g, 0, 3, 16, 1.5), cq([(1262, 394), (1290, 392), (1296, 397), (1284, 404), (1268, 408)], 7, 7, 1.4, M['dk'], r=1)])
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-2:], e[-1]); return cq([(1200, 300), (1210, 300), (1210, 310), (1200, 310)], 3, 3, .5, M['dk'])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('irx_' + n, a, b, **{**dict(metal=.15, rough=.52, wear='#b4b2a4', edge=.7, scratch=.2, dirt=.5, patch=.12, pits=.08, rust=.0), **k}, seed=sd)
    for n, a, b, k in (('stl', '#6c7174', '#606568', dict(metal=.5, rough=.4, wear='#b6babd', edge=.9)), ('stl2', '#5c5f5e', '#515452', dict(metal=.5, rough=.42, wear='#b0b1ab', edge=1.0, dirt=.6)), ('blu', '#565c5d', '#4b5152', dict(metal=.35, rough=.46, wear='#a3aaaa', edge=.7)), ('olv', '#6c6c59', '#5f5f4c', dict(patch=.2)), ('olg', '#5f5e4a', '#535240', {}), ('grn', '#5f614a', '#53553f', dict(patch=.2, dirt=.6)), ('gry', '#79776c', '#6b6a5f', dict(metal=.35, rough=.44, wear='#bcb9ad', patch=.2)), ('stk', '#5f5c4e', '#535043', {}), ('drb', '#4c4840', '#423f37', dict(metal=.1, rough=.55, wear='#86806f', dirt=.6, patch=.2)), ('btt', '#514c44', '#46423a', dict(metal=0, rough=.66, wear='#77705f', edge=.4)), ('rub', '#454440', '#3a3935', dict(metal=.2, rough=.55, wear='#8b887c', scratch=.5, dirt=.5, patch=.3)), ('brl', '#8e8d88', '#7f7e79', dict(metal=.7, rough=.34, wear='#c6c2b8', edge=.8)), ('dk', '#3a3d3f', '#303335', dict(metal=.4, rough=.48, wear='#7c8082', edge=.6)), ('blk', '#191a1b', '#141516', dict(metal=.2, rough=.6, wear='#36383a', edge=.2)), ('edg2', '#96948a', '#87857c', dict(metal=.5, rough=.4, edge=.2)), ('pnt', '#a3b98f', '#94aa80', dict(metal=0, rough=.6, wear='#76745f', patch=.35, scratch=.4)), ('pnl', '#8a9678', '#7a8669', {}), ('wht', '#d4d4cc', '#c6c6be', dict(metal=0, rough=.6, edge=.2)), ('org', '#c08a30', '#ab7826', dict(metal=0, rough=.6, edge=.3))): M[n] = W_(n, a, b, 96601 + len(n) * 31 + sum(map(ord, n)), **k)
    energy('lens', '#0b1a28', .18); M['gun'] = M['stl']; M['pin'] = M['dk']; M['chp'] = M['edg2']; O = {}
    for n, f in (('Brake', build_brake), ('Hand', build_hand), ('Barrel', build_barrel), ('Frame', build_frame), ('Fore', build_fore), ('Receiver', build_receiver), ('Rail', build_rail), ('Scope', build_scope), ('Stock', build_stock), ('Bolt', build_bolt), ('Mag', build_mag), ('Lever', build_lever)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    O['Trigger'] = J('Trigger', [cq(cr([(1290, 355), (1300, 353), (1322, 352), (1324, 364), (1320, 372), (1314, 374), (1309, 384), (1301, 384.6), (1303, 374), (1302, 364), (1297, 359)], 1), 3.6, 3.6, 1.0, M['blu'])]); O['Trigger'].name = 'Trigger'
    for n, k in (('Lens', GL), ('Glow', GP)):
        if k: O[n] = join(n, list(k)); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 1352, 430); pr('TRIG', 1304, 372); pr('FORE', 1060, 432); pr('SIGHT', 1366, 170); pr('MAG', 1220, 460); tri_report(O)
    return finish(O, 'IRON BLOWER', {}, {'Trigger': P3(*R_(1306, 354, 0)), 'Mag': P3(*R_(1220, 392, 0)), 'Bolt': P3(*R_(1310, 312, 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Barrel', 'Scope', 'Bolt', 'Lever') else _nrm0(o, 34) if n in ('Stock', 'Fore', 'Receiver') else _nrm0(o, *a, **k)
