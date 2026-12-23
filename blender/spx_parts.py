from mathutils import Vector
# SPLATTERHOUZE gear revolver (game id spz, build id spx). Traced through the solved photo camera (refcam/spx_vp.py) on Rare Grade/Splatterhouze.jpg. Maker marks are our own.
# Moving: Cylinder, Trigger, Hammer.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'spx_vp.py'"))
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
np = _np
def flipy(o): b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data); b_.free()
ZC, RC, XF, ZB = -24.8, 29.5, -221.0, -48.2                                               # cylinder axis, radius and front face, copper brake axis
_n = Vector((0, 14.8, 12.7)).normalized(); _d = Vector((0, 12.7, -14.8)).normalized(); _q = Vector((0, 13.3, 24.8))   # slanted top facet of the shroud
def SL(u, v):                                                                              # photo px -> (x, distance down the slanted facet)
    r = CAM.ray(u, v); B = np.array([CAM.X, CAM.Y, CAM.Z]); o = Vector((-B @ CAM.T).tolist()); d = Vector((B @ r).tolist()); t = (_q - o).dot(_n) / d.dot(_n); h = o + d * t; return h.x, (h - _q).dot(_d)
def slp(P, d0, d1, m, s=1):                                                                # prism standing on that facet
    o = yprism([(x, -w) for x, w in (SL(*q) for q in P)], d0, d1, m); A = Matrix(((1, 0, 0, _q.x), (0, _n.y, -_d.y, _q.y), (0, _n.z, -_d.z, _q.z), (0, 0, 0, 1))); o.data.transform(A)
    if s < 0: o.data.transform(Matrix.Diagonal((1, -1, 1, 1))); flipy(o)
    return o
def gear(u, v, Y, s, r0, r1, nt, th, m, rin=0, arc=None):                                 # toothed wheel facing sideways, r in mm
    c = CAM.at_y(u, v, Y); L = []
    for i in range(nt):
        a = 2 * math.pi * i / nt; w = math.pi / nt
        for f, r in ((-.95, r0), (-.55, r0), (-.38, r1), (.38, r1), (.55, r0)): L.append((c[0] + r * math.cos(a + w * f), c[1] + r * math.sin(a + w * f)))
    o = yprism(L, Y - th if s > 0 else -Y, Y if s > 0 else -Y + th, m); bevel(o, .25, 1)
    if rin: cut(o, ycm(c[0], c[1], rin, s, Y - th - 2, Y + 2, M['blk'], 48))
    return o
def tooth(P, Y, w, m, s, ch=.5): return cq(P, Y, w / 2, ch, m, y=s * (Y - w / 2))
def joincopy(L):
    o = join('tmp_tree', [q.copy() if False else _dup(q) for q in L]); return o
def _dup(q): c = q.copy(); c.data = q.data.copy(); bpy.context.collection.objects.link(c); return c
def build_shroud():
    B, L, D, K, E, G, S = M['blu'], M['blu'], M['dk'], M['blk'], M['edg'], M['gry'], M['stl']; p = []; Y = 26.0
    sec = lambda e=0, t=0: hs([(13.3 - e, 24.8 - e - t), (Y - e, 10 - e - t * .4), (Y - e, -15.6 + e), (22.6 - e, -20.4 + e)])
    x0 = -2.6; xr = Xn(796, 109, 13.3); xe = Xn(824, 172, Y)
    b = rloft([(x0, sec(1.3)), (x0 - 1.5, sec()), (xr, sec()), (xe, sec(0, 9.5))], B)
    W = [(660, 281), (722, 203), (736, 194), (752, 190), (840, 183), (840, 360), (660, 360)]
    for s in (1, -1): side2(b, RP(W, Y), 13.0, s, K)
    # vents through the slanted facet
    VS = [[(u + 30.75 * i, v - 1.22 * i) for u, v in ((389, 126), (393, 122.8), (403, 122.6), (409, 126), (428, 150), (430.4, 157), (427, 163.6), (420, 164.4), (413.6, 160))] for i in range(10)]; VS = [cr(V, 1) for V in VS]; VP_ = [(353, 121.6), (400, 164), (408, 169.6), (418, 171.6), (728, 158.4), (736, 154), (741, 144), (747, 113), (744, 106)]
    for s in (1, -1):
        cut(b, slp(VP_, -1.0, 6, K, s)); pl = slp(VP_, -1.6, -.7, G, s); [cut(pl, slp(V, -3, 6, K, s)) for V in VS]; p.append(bevel(pl, .2, 1))
        for V in VS: cut(b, slp(V, -6.5, 6, K, s))
        for V in VS: q = [SL(*a) for a in V]; pts = [_q + _d * w + Vector((x, 0, 0)) - _n * .7 for x, w in q]; pts = [Vector((a.x, a.y * s, a.z)) for a in pts]; p += [rod(pts[i], pts[(i + 1) % len(pts)], .2, E, 8) for i in range(len(pts))] if 0 else []
    # muzzle recess
    oc = [(9.5, 17.4), (13.4, 15.4), (17.4, 0), (17.4, -24), (13.6, -36), (-13.6, -36), (-17.4, -24), (-17.4, 0), (-13.4, 15.4), (-9.5, 17.4)]; cut(b, xprism(oc, 3, x0 - 6.5, K)); p.append(b); T = tree(b)
    p.append(xprism([(a * .97, z * .985 if z > -30 else z) for a, z in oc], x0 - 5.6, x0 - 7.0, M['pla'])); p.append(lx(0, 0, [(x0 - 9, 7.6), (.6, 7.6), (1.0, 8.2), (1.0, 10.2), (.2, 11.2), (-2.6, 11.5), (-6, 11.5), (x0 - 9, 11.5)], S, 72)); p.append(lx(0, 0, [(-.4, 7.2), (-.4, 7.62), (x0 - 12, 7.62), (x0 - 12, 7.2)], K, 56)); p.append(cq([(262, 306), (330, 303), (330, 330), (262, 336)], 23.4, 23.4, .4, B)); p.append(lx(0, 0, [(x0 - 11.6, .3), (x0 - 11.6, 8), (x0 - 13, 8), (x0 - 13, .3)], K, 40))
    # lower half, stepped outline
    lo = [(262, 306), (268, 303), (664, 279), (672, 282), (728, 334), (744, 342), (821, 337), (827, 344), (827, 396), (675, 409), (627, 373), (610, 369), (400, 380), (386, 385), (358, 421), (348, 428), (240, 437), (232, 432), (232, 374), (260, 352)]
    a = cq(lo, Y, Y, 2.4, B, r=1)
    for s in (1, -1): side2(a, RP([(288 + 10.6 * math.cos(k * math.pi / 10), 336 + 11.6 * math.sin(k * math.pi / 10)) for k in range(20)], Y), Y - 1.6, s, K); side2(a, RP([(808 + 9.4 * math.cos(k * math.pi / 10), 368 + 10.4 * math.sin(k * math.pi / 10)) for k in range(20)], Y), Y - 1.6, s, K)
    p.append(a); Ta = tree(a); k1 = cq([(222, 440), (350, 428), (350, 474), (240, 483), (229, 483)], 21, 21, 4.2, M['blk2'], r=1); p.append(k1); p.append(cq([(660, 400), (827, 390), (826, 402), (820, 424), (700, 437), (680, 416)], 22.5, 22.5, 1.0, M['blk2'], r=1)); p.append(cq([(300, 330), (820, 345), (820, 400), (300, 440)], 20, 20, .5, D))
    # front cheeks either side of the muzzle plate
    for s in (1, -1):
        c1 = cq([(224, 227), (234, 229), (254, 244), (255, 298), (224, 300)], 25.2, 4.4, 1.0, B, r=1, y=s * 20.8); c2 = cq([(226, 306), (240, 309), (257, 317), (258, 350), (231, 371), (226, 372)], 24.6, 4.6, 1.0, B, r=1, y=s * 20.0); p += [c1, c2]
        gv = [(226, 222), (232, 222), (259, 241), (260, 302), (222, 304), (222, 301), (256, 299), (255, 244), (232, 227), (226, 226)]; side2(b, RP(gv, Y), 23.4, s, K) if 0 else None
        addp(p, lnC(T, [(231, 223.6), (258, 243), (259, 290)], s, K, .75, .03, 3), lnC(T, [(233, 226), (253, 245)], s, E, .22, .06, 3))
        addp(p, lnC(T, [(232, 190), (400, 182.6), (600, 173), (820, 163)], s, E, .34, .08, 5), lnC(T, [(222, 132), (232, 189)], s, E, .3, .06, 3), lnC(T, [(262, 287), (450, 277), (663, 264), (716, 204), (734, 192), (820, 184)], s, E, .24, .06, 4), lnC(Ta, [(266, 316), (450, 304), (667, 291), (724, 344), (744, 349), (820, 344)], s, E, .3, .07, 4), lnC(Ta, [(242, 436), (348, 427), (358, 419), (386, 384), (400, 379), (610, 368), (626, 372), (675, 408), (826, 395)], s, E, .22, .06, 4), lnC(Ta, [(264, 320), (264, 352), (237, 374), (237, 430)], s, E, .24, .06, 3))
        p += bl(288, 336, Y - 1.5, s, 2.7, 1.0, S) + bl(808, 368, Y - 1.5, s, 2.5, 1.0, S)
        p += [tx('SW-7-UNIT-4B', (277, 278), (379, 268), Y, s, M['wht'], 14), tx('LOT.901-A', (603, 311), (666, 306), Y, s, M['wht'], 13)]; [p.append(tx(t, (309, 328 + 7 * i), (w, 324.4 + 7 * i), Y, s, M['wht'], 4.4)) for i, (t, w) in enumerate((('BATCH CORE TRANSDUCER', 388), ('BATCH ORIGIN FORGE NINE', 388), ('BATCH LOT 901 A', 361)))]
        # own marks: split triangle and block
        for P in ([(645, 234), (655, 234), (651, 239), (644, 251), (638, 251)], [(657, 235), (663, 249), (658, 252), (651, 240)], [(640, 254), (661, 253), (658, 258), (643, 258)]): p.append(plt(RP(P, Y), s, Y - .1, M['wht'], .25))
        p += [slp(P, -.1, .18, M['wm'], s) for P in ([(777, 126), (786, 122), (799, 128), (788, 134)], [(776, 129), (786, 137), (788, 150), (777, 142)], [(801, 131), (803, 143), (792, 150), (790, 137)])]
        for L_ in ([(318, 217), (331, 240)], [(676, 172), (692, 190), (718, 202)], [(420, 372), (442, 342), (450, 330)], [(296, 381), (326, 437)], [(302, 383), (318, 412)], [(612, 176), (618, 200), (606, 215)]): addp(p, lnC(T if L_[0][1] < 280 else Ta, L_, s, M['blk2'], .16, .03, 3))
    return J('Shroud', [q for q in p if q])
def build_brake():
    C, K, S = M['cop'], M['blk'], M['dk']; p = []; f = lambda r0, L: [(x, r) for x, r in L] + [(L[-1][0], r0), (L[0][0], r0)]
    a = lx(0, ZB, f(8.6, [(0, 14.2), (3.5, 14.2), (5.4, 13.4), (8, 12.7), (10.4, 13.0), (12.4, 14.4), (16.4, 14.6), (18.6, 14.2), (20, 13.4), (28.0, 13.4), (29.6, 14.4), (32.4, 14.6), (33.8, 13.8), (34.8, 12.4)]), C, 96)
    for i in range(4):
        an = math.pi / 2 * i; q = xprism([(8, -7.4), (22, -9.2), (22, 9.2), (8, 7.4)], 28.0, 18.4, C); bevel(q, 1.2, 2); q.data.transform(Matrix.Translation((0, 0, ZB)) @ Matrix.Rotation(an, 4, 'X')); cut(a, q)
    for i in range(6): an = math.pi / 3 * i + .4; cut(a, lathe3(at3(40, 13.8 * math.cos(an), ZB + 13.8 * math.sin(an)), at3(29.4, 13.8 * math.cos(an), ZB + 13.8 * math.sin(an)), [(0, .2), (0, 3.6), (.8, 3.6), (.93, 2.8), (1, 1.4), (1, .2)], C, 28))
    bw = bevel(a, .3, 1); p.append(bw); T = tree(a)
    p.append(lx(0, ZB, f(9, [(-8, 15.4), (-1.4, 15.4), (-.6, 14.9)]), S, 72)); p.append(lx(0, ZB, f(9, [(-3.0, 15.9), (-1.8, 15.9), (-1.4, 15.3)]), M['edg2'], 72)); p.append(lx(0, ZB, [(17, .3), (17, 9.2), (16, 9.2), (16, .3)], K, 40)); p.append(lx(0, ZB, [(-10, .3), (-10, 13), (1, 13), (1, .3)], S, 40))
    p.append(lx(0, ZB, [(-7, .3), (-7, 14.6), (-14, 14.6), (-14, .3)], K, 48)); return J('Brake', p)
def build_mech():
    S, D, K, C, G, E = M['stl'], M['dk'], M['blk'], M['cop'], M['gun'], M['edg2']; p = []; Y = 22.5
    p.append(cq([(660, 200), (828, 186), (828, 346), (660, 346)], 13.4, 13.4, .5, K)); p.append(cq([(826, 250), (900, 246), (900, 412), (826, 412)], 9, 9, .5, K)); p.append(cq([(790, 182), (826, 181), (826, 345), (790, 345)], 15, 15, .5, D))
    for s in (1, -1):
        hy = lambda q: p.append(q)
        hy(cq([(672, 278), (708, 278), (712, 292), (724, 308), (748, 322), (768, 330), (770, 344), (744, 342), (726, 334)], 19, 1.6, .4, G, r=.8, y=s * 17.4)); hy(cq([(668, 272), (684, 256), (698, 254), (698, 270)], 17.6, 1.6, .4, M['bra'], r=.6, y=s * 16)); hy(cq([(684, 252), (724, 208), (742, 198), (810, 195), (810, 200), (748, 203), (724, 218), (710, 240), (706, 254)], 18.2, 1.6, .3, M['bra'], r=.8, y=s * 16.6)); hy(cq([(686, 287.6), (690, 285), (702, 285), (705, 289), (704, 293), (700, 294), (697, 291), (688, 291)], 19.2, .6, .1, K, y=s * 18.7))
        for u, v in ((717.4, 308), (727.8, 315.6), (737.6, 320.6), (748, 323)): c = CAM.at_y(u, v, 19); hy(ycm(c[0], c[1], .9, s, 18, 19.1, K, 16))
        g = gear(760, 264, 19.4, s, 14.4, 15.8, 38, 1.8, M['ger'], 12.6); q = CAM.at_y(760, 264, 19.4)
        for a0 in (-70, 30, 150): cut(g, yprism([(q[0] + 12 * math.cos(math.radians(a0)) + dx * math.cos(math.radians(a0)) - dz * math.sin(math.radians(a0)), q[1] + 12 * math.sin(math.radians(a0)) + dx * math.sin(math.radians(a0)) + dz * math.cos(math.radians(a0))) for dx, dz in ((-5, -.5), (5, -.5), (5, .5), (-5, .5))], min(s * 10, s * 25), max(s * 10, s * 25), K))
        hy(g); hy(gear(761, 264, 20.8, s, 10.9, 12.1, 26, 1.8, C)); c = CAM.at_y(762.5, 263.5, 22)
        for r, y1, m in ((8.6, 22.4, D), (8.0, 23.2, G), (6.6, 23.7, D), (6.2, 24.0, G), (4.3, 24.3, C)): hy(ycm(c[0], c[1], r, s, 17, y1, m, 56))
        hy(cq([(753.6, 254.6), (756.6, 253), (771.4, 271.6), (768.4, 273.4)], 24.35, .1, .02, K, y=s * 24.3)); hy(ycm(c[0], c[1], 6.45, s, 23.4, 23.75, E, 56))
        ba = cq([(793, 204), (812, 202), (820, 206), (822, 218), (828, 230), (828, 246), (792, 246)], 22.6, 2.0, .6, G, r=.8, y=s * 20.6); br = cq([(776, 239), (826, 236), (828, 248), (813, 253), (803, 264), (801, 282), (776, 283)], 22.7, 2.0, .6, G, r=.8, y=s * 20.7); hy(ba); hy(br); p += bl(800, 250, 22.6, s, 1.9, .7, S); Tb = tree(ba); addp(p, lnC(Tb, [(795, 205.6), (812, 203.6), (819, 207.6), (821, 219), (826, 231), (826.6, 244)], s, E, .2, .05, 2))
        # copper worm, rollers, shafts
        zz = lambda u, v, y=17: Zn(u, v, y)
        for (u0, u1, v, r, m) in ((811, 828, 265, 3.4, C), (828, 858, 263.6, 2.6, S), (787, 794, 301, 3.7, C), (794, 818, 300.6, 3.5, S), (818, 827, 300, 3.9, C)):
            y = 17; za = zz((u0 + u1) / 2, v, y); xa, xb = Xn(u0, v, y), Xn(u1, v, y); hy(lx(s * y, za, [(xa, .3), (xa, r - .3), (xa - .3, r), (xb + .3, r), (xb, r - .3), (xb, .3)], m, 28))
            if u0 == 811: [hy(bar((xa - .3, s * y + r * math.cos(t), za + r * math.sin(t)), (xb + .3, s * y + r * math.cos(t), za + r * math.sin(t)), .5, C, 8)) for t in [2 * math.pi * i / 12 for i in range(12)]]
        for v in (247.4, 251.6): hy(lx(s * 16.4, zz(840, v, 16.4), [(Xn(826, v, 16), .2), (Xn(826, v, 16), .55), (Xn(857, v, 16), .55), (Xn(857, v, 16), .2)], S, 12))
        c = CAM.at_y(792, 330, 17); hy(ycm(c[0], c[1] - 2, 5.6, s, 15, 17.6, S, 40)); hy(ycm(c[0], c[1] - 2, 4.8, s, 15, 17.8, D, 40))
    # barrel behind the shroud, crane
    x1 = Xn(827, 200, 14); x2 = Xn(890, 200, 14); p.append(lx(0, 0, [(x1 + 14, .3), (x1 + 14, 13.0), (x1 - 1, 13.0), (x1 - 1, .3)], M['bra'], 56)); p.append(lx(0, 0, [(x1 + .6, .3), (x1 + .6, 13.6), (x1 - .4, 14.4), (x2 + 1, 14.4), (x2 + .2, 13.8), (x2 + .2, .3)], M['blu'], 72)); p.append(lx(0, 0, [(x2 + 2, 6), (x2 + 2, 12.4), (x2 - 1.6, 12.4), (x2 - 1.6, 6)], S, 56)); 
    for s in (1, -1): p.append(cq([(867.4, 163.4), (869, 161.6), (871, 163), (874.4, 176), (873, 178.6), (871, 177.6)], 14.7, .5, .1, K, r=.6, y=s * 13.9))
    zc = ZC + 1; xa = Xn(855, 263, 14); p.append(lx(0, zc, [(xa + 14, .3), (xa + 14, 9), (xa, 9), (xa, .3)], D, 48)); p.append(lx(0, zc, [(xa, .3), (xa, 12.2), (xa - .6, 12.6), (Xn(870, 263, 13), 12.6), (Xn(870, 263, 13), .3)], D, 64)); p.append(lx(0, zc, [(xa + .6, 11.2), (xa + .6, 12.9), (xa, 13.4), (xa - 2.6, 13.4), (xa - 3.0, 12.9), (xa - 3.0, 11.2)], C, 72)); p.append(lx(0, zc, [(Xn(869, 263, 13), .3), (Xn(869, 263, 13), 12.0), (Xn(886, 263, 13), 12.6), (Xn(887, 263, 13), 13.4), (Xn(893, 263, 13), 13.4), (Xn(893, 263, 13), .3)], G, 64))
    for s in (1, -1):
        p.append(cq([(829, 276), (854, 274), (855, 316), (850, 326), (856, 338), (836, 341), (829, 326)], 15.2, 3.2, .8, G, r=1, y=s * 12)); p.append(cq([(862, 288), (884, 285), (884, 326), (886, 334), (882, 342), (866, 342), (858, 318)], 14.4, 3.2, .8, G, r=1, y=s * 11.2)); p.append(cq([(856, 288), (863, 287), (864, 304), (861, 312), (861, 318), (855, 318), (854, 306), (856, 300)], 15.8, 1.6, .5, C, r=1, y=s * 14.2))
        q = cq([(851, 317), (861, 316), (872, 346), (871, 351), (861, 352), (858, 340)], 18.4, 2.2, .8, C, r=1, y=s * 16.2); p.append(q); p += [Lz([(854.6 + 2.2 * k, 319), (862.4 + 2.2 * k, 342)], 18.4, s, K, .16) for k in range(4)]
        p.append(cq([(836, 340), (858, 338), (862, 352), (861, 372), (878, 372), (876, 378), (848, 380), (838, 370)], 16.4, 2.6, .8, G, r=1, y=s * 13.8)); p.append(cq([(842, 358), (846, 355.6), (858, 355), (860.6, 358), (860, 370), (856, 373), (846, 373.6), (843, 370)], 18, 1.6, .4, D, r=1, y=s * 16.4)); p += [q_ for i in range(4) for j in range(4) for q_ in [cq([(844.4 + 4 * i, 358 + 4 * j), (847.2 + 4 * i, 357.8 + 4 * j), (847.2 + 4 * i, 360.6 + 4 * j), (844.4 + 4 * i, 360.8 + 4 * j)], 18.7, .5, .2, S, y=s * 18.2)]]
        p.append(cq([(862, 354), (882, 352), (884, 362), (886, 366), (886, 400), (864, 404), (862, 376), (858, 366)], 15.6, 3.6, 1.2, C, r=1, y=s * 12)); p.append(cq([(834, 378), (862, 378), (862, 404), (838, 408)], 14, 4, .8, S, r=1, y=s * 10)); addp(p, Lz([(864, 360), (884, 357.6)], 15.6, s, K, .3), Lz([(864, 373), (885, 371)], 15.6, s, K, .24))
    return J('Mech', [q for q in p if q])
def build_cyl():
    S, D, K, E = M['stc'], M['dk'], M['blk'], M['edg2']; p = []; xb = XF - 78.5
    n = 96; b = lx(0, ZC, [(XF, .4), (XF, RC - 5.6), (XF - 4.6, RC), (xb + 9, RC), (xb + 1.4, RC - .5), (xb, RC - 1.6), (xb, .4)], S, n)
    for i in range(6):
        a = math.radians(60 * i); c = (RC + 4.6); y, z = c * math.cos(a), ZC + c * math.sin(a); cut(b, lathe3(at3(XF + 6, y, z), at3(XF - 50, y, z), [(0, .3), (0, 9.4), (.72, 9.4), (.84, 8.4), (.94, 6.4), (1, 4.6), (1, .3)], S, 40))
        a = math.radians(60 * i + 30); y, z = 18 * math.cos(a), ZC + 18 * math.sin(a); cut(b, lathe3(at3(XF + 3, y, z), at3(XF - 40, y, z), [(0, .3), (0, 6.6), (1, 6.6), (1, .3)], K, 36)); p.append(lathe3(at3(XF - 38, y, z), at3(XF - 40.5, y, z), [(0, .3), (0, 6.7), (1, 6.7), (1, .3)], K, 24))
        a = math.radians(60 * i + 21); R = Matrix.Translation((0, 0, ZC)) @ Matrix.Rotation(a, 4, 'X'); q = yprism([(xb + 9, -3), (xb + 9, 3.4), (xb + 5, 3.4), (xb + 5, -3)], RC - 2, RC + 3, K); q.data.transform(R); cut(b, q); q = yprism([(xb + 9.2, -2.6), (xb + 13, -2.2), (xb + 16.6, 0), (xb + 13, 2.2), (xb + 9.2, 2.6)], RC - 1.0, RC + 3, S); q.data.transform(R); cut(b, q)
    fd = lx(0, ZC, [(XF + .25, .4), (XF + .25, RC - 6.0), (XF - .6, RC - 6.0), (XF - .6, .4)], K, n)
    for i in range(6): a = math.radians(60 * i + 30); cut(fd, sol(18 * math.cos(a), ZC + 18 * math.sin(a), XF + 3, XF - 3, 6.6, K, 36)); a = math.radians(60 * i); cut(fd, sol((RC + 4.6) * math.cos(a), ZC + (RC + 4.6) * math.sin(a), XF + 3, XF - 3, 9.4, K, 40))
    p.append(fd); p.append(bevel(b, .3, 1)); p.append(lx(0, ZC, [(XF + 3, .3), (XF + 3, 6.4), (XF + 2.4, 7), (XF - 2, 7), (XF - 2, .3)], D, 40)); p.append(lx(0, ZC, [(xb + .5, .3), (xb + .5, 20), (xb - 3, 20), (xb - 3, .3)], S, 48)); 
    return J('Cylinder', p)
def build_frame():
    B, D, K, E, S = M['blu'], M['dk'], M['blk'], M['edg'], M['stl']; p = []; Y = 14.0
    F1 = [cq(q, Y, Y, 1.4, B, r=.8) for q in ([(828, 163), (872, 161), (886, 166), (884, 172), (830, 174)], [(852, 163), (866, 146), (1050, 138), (1106, 135), (1114, 145), (1129, 146), (1130, 157), (1043, 157), (890, 164)], [(1104, 137), (1129, 146), (1132, 166), (1140, 189), (1160, 214), (1198, 235), (1236, 243), (1248, 252), (1250, 280), (1246, 330), (1256, 370), (1240, 440), (1200, 470), (1120, 470), (1104, 400)])]
    p += F1; T = tree(joincopy(F1)); zu = Zn(1000, 159, 14); zl = Zn(980, 360, 14); p.append(yprism([(XF + 4, 5.4), (XF - 82, 5.4), (XF - 82, zu + 1.5), (XF + 4, zu + 1.5)], -11, 11, K)); p.append(yprism([(XF + 4, -55.2), (XF + 4, zl - 1.5), (XF - 82, zl - 1.5), (XF - 82, -55.2)], -11, 11, K)); p.append(lx(0, ZC, [(XF - 79.4, .4), (XF - 79.4, 26.2), (XF - 81, 26.2), (XF - 81, .4)], K, 64))
    lo = cq([(886, 367), (1068, 351), (1078, 353), (1083, 366), (1088, 382), (1100, 384), (1112, 420), (1090, 400), (1050, 390), (1005, 393), (975, 403), (958, 426), (938, 432), (930, 421), (914, 412), (893, 412), (884, 404)], Y, Y, 2.2, B, r=1); p.append(lo); Tl = tree(lo)
    OUT = cr([(904, 410), (930, 420), (939, 434), (931, 455), (931, 474), (935, 497), (955, 518), (1000, 531), (1045, 530), (1084, 513), (1106, 480), (1114, 450), (1124, 424), (1120, 396), (1060, 380), (980, 384)], 1); g = cq(OUT, 8, 8, 1.6, B, r=1); H = cr([(958, 425), (970, 407), (1000, 394), (1040, 389), (1074, 393), (1094, 405), (1109, 426), (1104, 455), (1095, 484), (1075, 505), (1045, 519), (1010, 521), (975, 511), (951, 490), (941, 460), (945, 440)], 1); both(g, H, 8, M['blu']); p.append(bevel(g, .5, 1)); Tg = tree(g)
    p.append(lx(0, ZC, [(XF - 80.5, .4), (XF - 80.5, 24.0), (XF - 81.2, 26.6), (XF - 83, 27.4), (XF - 86, 26), (XF - 90, 18), (XF - 90, .4)], B, 72))
    for s in (1, -1):
        addp(p, lnC(T, [(853, 162), (867, 147), (950, 143), (1050, 139), (1106, 136), (1114, 146), (1129, 147), (1133, 167), (1141, 190), (1161, 215), (1199, 236), (1236, 244)], s, E, .28, .07, 4), lnC(T, [(892, 164.6), (1043, 157.6)], s, E, .3, .06, 4), lnC(Tl, [(892, 372), (1066, 356)], s, E, .3, .1, 5), lnC(T, [(1098, 322), (1103, 340), (1102, 364), (1097, 377), (1086, 383)], s, E, .24, .06, 3), lnC(Tg, [(956, 516), (1000, 529), (1045, 528), (1083, 511), (1104, 480)], s, E, .2, .05, 4))
        for u, v in ((1165, 240), (1165.6, 311)): c = CAM.at_y(u, v, Y); p += [ycm(c[0], c[1], 1.9, s, 12, Y + .1, K, 24), ycm(c[0], c[1], 1.65, s, 12, Y + .2, B, 24)]
        c = CAM.at_y(1058, 363.4, Y); p += [ycm(c[0], c[1], 1.9, s, 12, Y + .1, K, 24), ycm(c[0], c[1], 1.65, s, 12, Y + .24, B, 24)]
        # thumb latch
        p.append(cq([(1128, 284), (1132, 270), (1150, 258), (1160, 252), (1178, 254), (1194, 270), (1196, 280), (1190, 292), (1176, 300), (1166, 299), (1150, 296), (1134, 294)], Y + 1.8, 2, .6, D, r=1, y=s * (Y))); p.append(cq([(1158, 266), (1168, 254), (1178, 254), (1192, 267), (1196, 280), (1188, 293), (1176, 299), (1160, 294)], Y + 4.2, 1.6, .5, S, r=1, y=s * (Y + 2.6))); c = CAM.at_y(1155, 280, Y + 4.4); p += [ycm(c[0], c[1], 4.6, s, Y, Y + 4.0, S, 36)]; p += [ycm(c[0], c[1], 3.5, s, Y + 3, Y + 4.4, K, 36), ycm(c[0], c[1], 3.1, s, Y + 3, Y + 4.9, S, 36)]; p.append(cq([(1154, 270), (1156, 270), (1156.6, 290), (1154.6, 290)], Y + 4.95, .1, .02, K, y=s * (Y + 4.9)))
        DP = [(1170, 257), (1177, 256), (1190, 268), (1194, 280), (1187, 291), (1177, 297), (1173, 280)]; p += hatch(DP, Y + 4.2, s, M['edg2'], 3.4, 45, .34) + hatch(DP, Y + 4.2, s, M['edg2'], 3.4, -45, .34)
        # own mark
        p += [q for q in (Lz([(1129, 332), (1154, 330), (1154, 341), (1142, 360), (1139, 360), (1128, 343), (1129, 332)], Y, s, M['wht'], .2), Lz([(1129, 332), (1141, 354), (1154, 330)], Y, s, M['wht'], .16), Lz([(1133, 335), (1150, 334), (1141, 350), (1133, 335)], Y, s, M['wht'], .14)) if q]
        for L_ in ([(970, 379), (980, 397)], [(935, 391), (941, 398)], [(1010, 208), (1012, 214)]): addp(p, lnC(Tl, L_, s, M['blk2'], .3, .03, 2))
    # rail and rear sight
    zr = Zn(880, 131, 8); p.append(cq([(808, 124), (1090, 112), (1092, 134), (812, 148)], 8.4, 8.4, 1.0, B, r=.8)); p.append(cq([(816, 137), (1100, 126), (1100, 142), (830, 160)], 10.6, 10.6, 1.0, B, r=.8))
    for i in range(6): u = 806 + 28.2 * i; v = 113.2 - .62 * i; p.append(cq([(u, v), (u + 14.6, v - .4), (u + 20, v + 10), (u + 5.4, v + 11)], 8.6, 8.6, 1.4, B))
    p.append(cq([(1093, 110), (1112, 107.6), (1120, 116), (1128, 131), (1128.6, 144), (1117, 145), (1110, 133), (1103, 127), (1093, 128)], 6.4, 6.4, .8, S, r=1)); p.append(cq([(1116, 131), (1128, 130.6), (1128.6, 143), (1116, 144)], 7.4, 7.4, .5, S, r=.8))
    return J('Frame', [q for q in p if q])
def build_fore():
    B, D, K, E, S = M['blu'], M['dk'], M['blk'], M['edg'], M['stl']; p = []; Y = 24.0; YL = 13.4
    lw = cq([(334, 500), (345, 478), (400, 460), (700, 446), (712, 443), (890, 427), (906, 424), (922, 432), (930, 448), (922, 488), (908, 498), (874, 501), (856, 511), (777, 607), (746, 633), (721, 635), (714, 625), (708, 609), (705, 595), (606, 541), (596, 514), (588, 507), (432, 519), (402, 529), (377, 560), (354, 591), (336, 595), (333, 584)], YL, YL, 2.0, B, r=1.4)
    WI = cr([(652, 472), (800, 456), (816, 459), (824, 472), (822, 492), (762, 556), (746, 565), (732, 562), (656, 517), (643, 502), (643, 482)], 1); both(lw, WI, YL, B); p.append(bevel(lw, .4, 1)); T = tree(lw)
    zt = lambda x: None; U1 = [(350, 446), (362, 424), (386, 396), (402, 389), (612, 377), (630, 379), (646, 392), (698, 444), (690, 457), (600, 466), (470, 476), (352, 487), (344, 482)]; up = cq(U1, Y, Y, 3.2, B, r=1.6); p.append(up); Tu = tree(up)
    for s in (1, -1):
        for u, v, r in ((372.6, 503, 2.9), (591.6, 480, 2.9), (906, 456, 2.9)): q = CAM.at_y(u, v, YL); p.append(ycm(q[0], q[1], r + .8, s, YL - 1, YL + .12, K, 36)); p += bl(u, v, YL + .1, s, r - .1, .8, S)
        # side rail panel
        pn = cq([(426, 414), (440, 406), (612, 394), (617, 400), (617, 432), (610, 446), (442, 466), (430, 461), (426, 446)], Y + 2.2, 2.2, .7, B, r=1, y=s * Y); p.append(pn)
        for i in range(6):
            u = (431, 466, 499, 531, 564, 597)[i]; v = 409 - 2.6 * i; w = 451 - 3.0 * i
            p.append(cq([(u, v), (u + 18, v - 1.4), (u + 18.6, v + 13), (u + 16, v + 16), (u + 1, v + 17)], Y + 6.4, 2.4, .8, B, y=s * (Y + 4.0))); p.append(cq([(u + 1, w + 2), (u + 18, w - .4), (u + 18.6, w + 11), (u + 16, w + 13.4), (u + 1, w + 15)], Y + 6.4, 2.4, .8, B, y=s * (Y + 4.0)))
        addp(p, lnC(Tu, [(352, 450), (364, 428), (388, 400), (404, 393.6), (612, 382)], s, E, .3, .08, 4), lnC(Tu, [(632, 382), (648, 396), (696, 443)], s, E, .3, .08, 4), lnC(T, [(712, 447), (890, 431), (906, 428)], s, E, .28, .07, 4), Lz([q for q in WI[::3]] + [WI[0]], YL - .5, s, E, .13), lnC(T, [(402, 530), (432, 520.4), (588, 508.4)], s, E, .2, .05, 4), lnC(T, [(776, 600), (777, 590), (858, 494), (876, 482), (924, 478)], s, K, .24, .03, 4))
        for u, v in ((640, 548), (664, 564), (690, 580)): p.append(plt(RP([(u - 5, v + 5), (u + 8, v - 9), (u + 18, v - 5), (u + 12, v + 7), (u + 4, v + 8)], YL), s, YL - .1, M['blk2'], .25)); addp(p, Lz([(u - 5, v + 5), (u + 4, v + 8), (u + 12, v + 7)], YL, s, E, .18))
    # lower accessory rail
    p.append(cq([(376, 540), (600, 519), (600, 529), (376, 552)], 7.4, 7.4, .8, B)); p.append(cq([(400, 500), (595, 495), (595, 512), (400, 535)], 8, 8, .5, K))
    for i, (a, b) in enumerate(((372, 401), (420, 437), (455, 472), (490, 506), (523, 539), (560, 597))): va = 561 - (a - 372) * .118; p.append(cq([(a - 6, va - 8), (b + 4, va - 10 - (b - a) * .11), (b, va - (b - a) * .1), (a, va)], 7.8, 7.8, .8, B))
    n = cq([(262, 482), (340, 470), (340, 552), (300, 551), (284, 541), (264, 516)], 8.7, 8.7, 1.8, M['blk2'], r=1); cut(n, xprism([(-4.4, -76), (4.4, -76), (4.4, -86), (-4.4, -86)], 4, -26, K)); p.append(n)
    h = hose([(u_, v_, 0) for u_, v_ in [(640, 474), (662, 489), (690, 507), (712, 517), (733, 520), (752, 512), (772, 493), (790, 472)] + [(806, 452)]], 4.3, M['cop'], 0, 3, 28, 1.0); p.append(h)
    Ph = [(640, 474), (662, 489), (690, 507), (712, 517), (733, 520), (752, 512), (772, 493), (790, 472)]; pt = [CAM.at_y(u, v, 0) for u, v in Ph]; C_ = []
    for a, b in zip(pt, pt[1:]):
        for k in range(9): C_.append((a[0] + (b[0] - a[0]) * k / 9, a[1] + (b[1] - a[1]) * k / 9))
    for dr in (1, -1):                                                                     # braided sleeve
        for j in range(10):
            pr = None
            for i, (x, z) in enumerate(C_):
                j2 = min(i + 1, len(C_) - 1); tx_, tz_ = C_[j2][0] - C_[max(i - 1, 0)][0], C_[j2][1] - C_[max(i - 1, 0)][1]; l = math.hypot(tx_, tz_) or 1; nx, nz = -tz_ / l, tx_ / l; an = 2 * math.pi * j / 10 + dr * i * .38; r = 4.45; q = (x + nx * r * math.sin(an), r * math.cos(an), z + nz * r * math.sin(an))
                if pr and i % 1 == 0: p.append(bar(pr, q, .34, M['bra'], 5))
                pr = q
    return J('Fore', [q for q in p if q])
def strip(L, w, Y, s, m, T=None):                                                                  # flat mitred band of w px along a pixel line
    n = len(L); N = []
    for i in range(n):
        a, b = L[max(i - 1, 0)], L[min(i + 1, n - 1)]; l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; N.append((-(b[1] - a[1]) / l * w / 2, (b[0] - a[0]) / l * w / 2))
    out = []
    for i in range(n - 1): (u0, v0), (u1, v1), n0, n1 = L[i], L[i + 1], N[i], N[i + 1]; Ya = Y if T is None else max([h.y for h in (hit(T, *L[i])[0], hit(T, *L[i + 1])[0], hit(T, (u0 + u1) / 2, (v0 + v1) / 2)[0]) if h is not None] or [Y]) + Y; out.append(cq([(u0 + n0[0], v0 + n0[1]), (u1 + n1[0], v1 + n1[1]), (u1 - n1[0], v1 - n1[1]), (u0 - n0[0], v0 - n0[1])], Ya, 1.8, .25, m, y=s * (Ya - 1.8)))
    return out
def build_grip():
    B, D, K, E, S = M['blu'], M['dk'], M['blk'], M['edg'], M['stl']; p = []
    st = [(262, 1213, 1234, 10), (274, 1210, 1235, 15), (290, 1209, 1234, 15.8), (310, 1206, 1232, 16.2), (340, 1195, 1235, 16.6), (365, 1172, 1241, 16.8), (385, 1150, 1252, 16.8), (405, 1133, 1262, 16.8), (430, 1120, 1274, 16.8), (455, 1115, 1282, 16.6), (470, 1115, 1285, 16.2), (482, 1134, 1287, 15.6), (500, 1141, 1289, 15.6), (520, 1140, 1292, 15.8), (536, 1143, 1294, 15.8), (550, 1151, 1296, 15.8), (566, 1155, 1299, 16), (588, 1152, 1303, 16.2), (602, 1155, 1310, 16.4), (620, 1161, 1312, 16.6), (634, 1161, 1295, 16.6), (650, 1161, 1266, 16.6), (664, 1161, 1240, 16.6), (676, 1165, 1214, 16)]
    N = 90; vs = [st[0][0] + (st[-1][0] - st[0][0]) * k / N for k in range(N + 1)]
    def cu(v, c):
        k = max(0, min(len(st) - 2, sum(q[0] <= v for q in st) - 1)); a, b = st[k], st[k + 1]; t = (v - a[0]) / (b[0] - a[0]); m = lambda n: (st[min(n + 1, len(st) - 1)][c] - st[max(n - 1, 0)][c]) / (st[min(n + 1, len(st) - 1)][0] - st[max(n - 1, 0)][0]); d = b[0] - a[0]; h1 = 2 * t ** 3 - 3 * t * t + 1; return h1 * a[c] + (t ** 3 - 2 * t * t + t) * d * m(k) + (1 - h1) * b[c] + (t ** 3 - t * t) * d * m(k + 1)
    g = vloft([(v, cu(v, 1), cu(v, 2), cu(v, 3)) for v in vs], B, e=.62); p.append(g); T = tree(g)
    PX = [(1182, 459), (1191, 441), (1208, 423), (1212, 440), (1225, 449), (1238, 446), (1261, 460), (1268, 475), (1282, 536), (1250, 590), (1242, 629), (1222, 633), (1214, 600), (1213, 575), (1203, 535), (1199, 490), (1191, 470)]; RG = [(1210, 418), (1230, 402), (1240, 403), (1277, 435), (1286, 455), (1296, 500), (1290, 540), (1256, 590), (1248, 628), (1240, 636), (1222, 637)]
    tl = [(1131, 690), (1146, 667), (1165, 679), (1200, 680), (1240, 663), (1320, 615), (1327, 603), (1349, 634)]; bt = [(1131, 696), (1140, 719), (1165, 732), (1200, 731), (1240, 713), (1318, 669), (1343, 652), (1349, 638)]; Yb = 14
    tz = [(Xn(u, v, Yb), Zn(u, v, Yb)) for u, v in tl]; bz = [(Xn(u, v, Yb), Zn(u, v, Yb)) for u, v in bt]; x0, x1 = tz[0][0] - 16, tz[-1][0] - 3; xs = sorted({round(x0 + (x1 - x0) * k / 30, 2) for k in range(31)}, reverse=True)
    def bsec(x):
        t = (x0 - x) / (x0 - x1); w = 19 * (1 - (abs(2 * t - 1)) ** 4.5 * .5); zt, zb = ipl(tz, x), ipl(bz, x); zb = min(zb, zt - 2); h = zt - zb; return hs([(w - 3.2, zt), (w - .2, zt - min(5, h * .4)), (w, zb + min(4, h * .3)), (w - 2.2, zb)])
    bs = rloft([(x, bsec(x)) for x in xs], S)
    for s in (1, -1): side2(bs, RP([(1242, 682), (1306, 645), (1316, 646), (1318, 655), (1250, 694), (1243, 692)], 19), 16.4, s, M['gun'])
    p.append(bs); Tb = tree(bs)
    for s in (1, -1):
        yy = max(hit(T, u, v)[0].y for u, v in ((1230, 480), (1245, 520), (1225, 560), (1235, 600)) if hit(T, u, v)[0] is not None)
        yt = max([h.y for h in (hit(T, 1274, 606)[0], hit(T, 1280, 620)[0], hit(T, 1268, 640)[0]) if h is not None] or [yy])
        p.append(cq(PX, yy + .1, 2.2, .3, M['rub'], r=.8, y=s * (yy - 2.1))); p += hexes([(1186, 457), (1210, 428), (1222, 451), (1238, 449), (1258, 462), (1265, 476), (1279, 535), (1248, 588), (1240, 627), (1223, 630), (1217, 600), (1216, 574), (1206, 534), (1202, 490)], yy + .16, s, M['edgp'], 5.0, .2)
        RI = [(1210, 420), (1212, 440), (1225, 449), (1238, 446), (1262, 460), (1269, 476), (1284, 536), (1251, 590), (1243, 630)]; RO = [(1214, 412), (1230, 401), (1240, 403), (1262, 420)]
        for a, b, m, r in ((RI, None, S, .9),): p += strip(cr(a[:], 1) if 0 else a, 5.6, .45, s, m, T) + strip([(u + 4.6, v + .6) for u, v in a], 2.6, .12, s, K, T)
        for u, v, r in ((1232, 428, 3.4), (1272, 612, 3.0)): yq = (hit(T, u, v)[0].y if hit(T, u, v)[0] is not None else yy) - .3; c = CAM.at_y(u, v, yq); p.append(ycm(c[0], c[1], r + 1.2, s, yq - 3, yq + .7, K, 36)); p.append(ycm(c[0], c[1], r + 2.6, s, yq - 3, yq + .55, S, 40)) if v < 500 else None; p += bl(u, v, yq + .8, s, r - .2, .9, S)
        p.append(cq([(1262, 612), (1266, 602), (1276, 600), (1284, 606), (1290, 632), (1262, 648)], yt + .5, 2, .3, M['gun'], r=1, y=s * (yt - 1.5)))
        addp(p, lnC(T, [(1181, 459), (1168, 473), (1150, 481), (1128, 480)], s, K, .55, .03, 3), lnC(T, [(1181, 460), (1192, 472), (1199, 490), (1201, 535), (1212, 575), (1212, 600), (1220, 634), (1212, 650), (1196, 660), (1176, 661), (1152, 651)], s, K, .5, .03, 3), lnC(T, [(1240, 404), (1262, 420), (1278, 440), (1288, 470), (1296, 520)], s, K, .4, .03, 3), lnC(T, [(1208, 275), (1206, 305), (1194, 338), (1172, 363), (1150, 383), (1134, 403), (1121, 430)], s, E, .4, .1, 3), lnC(T, [(1236, 284), (1232, 330), (1228, 380), (1212, 402)], s, E, .3, .05, 4), lnC(Tb, [(1240, 696), (1250, 698), (1318, 658)], s, M['edg2'], .3, .06, 3))
    p.append(cq([(1243, 330), (1246, 318), (1250, 330), (1262, 362), (1258, 370), (1250, 366), (1244, 350)], 5, 5, 1.5, S, r=1)); return J('Grip', [q for q in p if q])
def build_optic():
    B, G, D, K, E, S = M['blu'], M['gun'], M['dk'], M['blk'], M['edg'], M['stl']; p = []; xf = -243.4; X = lambda u, v: Xn(u, v, 13)
    xs = [(xf, 50.0), (X(1017, 23), 50.0), (X(1024, 30), 47.6), (X(1029, 50), Zn(1029, 50, 13)), (X(1037, 63), Zn(1037, 63, 13)), (X(1054, 84), Zn(1054, 84, 13))]; zb = 25.0
    def sec(zt, e=0): k = (zt - zb) / 25.0; w = 14.2 - 1.6 * k; return hs([(max(2, w - 3.0 * k - e), zt - e), (w - .9 * k - e, zt - .9 * k - e), (w - e, zt - 3.6 * k - e), (14.2 - e, zb + 9 * k), (14.2 - e, zb)])
    h = rloft([(xf, sec(50.0, .9)), (xf - 1, sec(50.0))] + [(x, sec(z)) for x, z in xs[1:]], B); wi = lambda e=0: hs([(8.4 - e, 47.6 - e), (10.4 - e, 46.6 - e), (11.2 - e, 44 - e), (12.2 - e, 33.4 + e), (11.2 - e, 31.8 + e), (9 - e, 31.4 + e)]); cut(h, xprism(wi(), xf + 4, X(1055, 84) - 8, K)); p.append(h); T = tree(h)
    p.append(xprism(wi(-.3), xf - 5.0, xf - 5.5, M['lens'])); fr = xprism(wi(-.1), xf - 3.4, xf - 6.4, D); cut(fr, xprism(wi(1.0), xf, xf - 9, D)); p.append(fr)
    rb = cq([(1046, 74), (1074, 71.6), (1083, 80), (1085, 104), (1046, 107)], 11, 11, 1.6, B, r=1); cut(rb, xprism(hs([(9, 60), (9, 31.4)]), xf + 4, X(1085, 84) - 20, K)); p.append(rb); p.append(cq([(1050, 106), (1083, 104), (1082, 112), (1050, 114)], 10, 10, .6, S)); p.append(cq([(958, 110), (1054, 105), (1054, 126), (1046, 130), (962, 132)], 13.4, 13.4, 1.0, B, r=1))
    for s in (1, -1):
        p.append(cq([(980, 88), (984, 80), (1026, 78), (1033, 84), (1033, 106), (980, 109)], 15.2, 1.4, .7, B, r=1, y=s * 14)); p.append(cq([(983, 90), (987, 84), (1026, 82), (1030.6, 88), (1030.6, 102), (1012, 104), (1006, 106), (983, 107)], 16.2, 1.4, .5, G, r=1, y=s * 14.9)); p += bl(990.4, 93, 16.2, s, 2.1, .6, S) + bl(1024, 92, 16.2, s, 2.1, .6, S)
        p.append(cq([(959, 111), (996, 109.6), (996, 129), (962, 132)], 15.2, 1.6, .8, B, r=1, y=s * 13.8)); p += bl(981.6, 120, 15.2, s, 2.1, .6, S)
        c = CAM.at_y(1044.6, 95, 14.2); p += [ycm(c[0], c[1], 1.5, s, 13, 14.35, M['wht'], 28), ycm(c[0], c[1], 1.15, s, 13, 14.45, B, 28), ycm(c[0], c[1], .5, s, 13, 14.5, M['wht'], 16)]
        addp(p, lnC(T, [(978, 26), (980, 40), (972, 78)], s, E, .28, .07, 3), lnC(T, [(1027, 48), (1036, 62), (1053, 84)], s, E, .24, .06, 3))
    p.append(xprism([(-8.4, 28.6), (3.4, 28.6), (3.4, 27.8), (-8.4, 27.8)], xf + .15, xf - 1.6, K)); return J('Optic', [q for q in p if q])
def build_hammer():
    S, K = M['stl'], M['dk']; h = cq([(1130, 152), (1137, 150), (1142, 158), (1150, 172), (1158, 177), (1168, 173), (1178, 166), (1190, 178), (1178, 184), (1171, 196), (1172, 208), (1190, 216), (1206, 236), (1190, 250), (1150, 230), (1134, 180)], 5.2, 5.2, .9, S, r=1)
    sp = cq([(1158, 176), (1160, 166), (1176, 156), (1196, 150), (1208, 152), (1211, 162), (1200, 167), (1186, 180), (1172, 176)], 7.4, 7.4, 1.0, S, r=1); p = [h, sp]
    for i in range(8): a, z = CAM.at_y(1166 + 5.0 * i, 163.4 - 2.3 * i + .1 * i * i, 7.4); p.append(bar((a, -6.4, z), (a, 6.4, z), .55, M['edg2'], 8))
    return J('Hammer', p)
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-3:], e[-1]); return cq([(700, 300), (710, 300), (710, 310), (700, 310)], 3, 3, .5, M['dk'])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('spx_' + n, a, b, **{**dict(metal=.3, rough=.46, wear='#b9b7b0', edge=.9, scratch=.4, dirt=.5, patch=.2, pits=.1, rust=.0), **k}, seed=sd)
    for n, a, b, k in (('ger', '#565d5b', '#4b5250', dict(metal=.55, rough=.42, edge=.25, scratch=.2)), ('blu', '#637997', '#586d8a', dict(metal=.15, rough=.46, wear='#b4c2d2', edge=1.0, scratch=.5, patch=.25)), ('blk2', '#434e5c', '#3a4451', dict(metal=.2, rough=.5, wear='#8797aa', edge=.6)), ('stl', '#7e7d7a', '#71706d', dict(metal=.7, rough=.36, wear='#cdc9c0')), ('stc', '#86888b', '#787a7d', dict(metal=.75, rough=.33, wear='#d4d0c8', edge=.8)), ('gry', '#8b8d91', '#7f8185', dict(metal=.45, rough=.42)), ('pla', '#7d7a72', '#716e67', dict(metal=.5, rough=.45)), ('gun', '#59605e', '#4e5553', dict(metal=.6, rough=.4, wear='#a8aeaa')), ('cop', '#8d6c56', '#7a5b47', dict(metal=.75, rough=.34, wear='#e0b590', patch=.4)), ('bra', '#8d7460', '#7c6553', dict(metal=.65, rough=.4, wear='#cbb39b')), ('dk', '#33363b', '#2b2e33', dict(metal=.5, rough=.44, wear='#83868a', edge=.6)), ('rub', '#56687e', '#4d5d71', dict(metal=.05, rough=.62, wear='#7f93a9', edge=.3)), ('blk', '#141518', '#101114', dict(metal=.2, rough=.6, wear='#333337', edge=.2)), ('edg', '#a9bbcf', '#9aadc2', dict(metal=.15, rough=.42, edge=.3)), ('edg2', '#c9c5bc', '#b8b4ab', dict(metal=.6, rough=.34, edge=.2)), ('edgp', '#8493a4', '#788797', dict(metal=.05, rough=.55, edge=.2)), ('wht', '#dfe3e6', '#d2d6da', dict(metal=0, rough=.6, edge=.2)), ('wm', '#c3cbd3', '#b7c0c9', dict(metal=0, rough=.6, edge=.2))): M[n] = W_(n, a, b, 98101 + len(n) * 31 + sum(map(ord, n)), **k)
    energy('lens', '#4a6a7a', .25); M['pin'] = M['dk']; M['chp'] = M['edg2']; O = {}
    for n, f in (('Shroud', build_shroud), ('Brake', build_brake), ('Mech', build_mech), ('Cylinder', build_cyl), ('Frame', build_frame), ('Fore', build_fore), ('Grip', build_grip), ('Optic', build_optic), ('Hammer', build_hammer)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    O['Trigger'] = J('Trigger', [cq(cr([(1027, 392), (1028, 406), (1038, 426), (1039, 448), (1034, 470), (1015, 500), (1018, 505), (1029, 506), (1044, 491), (1060, 468), (1067, 441), (1066, 420), (1092, 411), (1080, 398)], 1), 4.6, 4.6, 1.2, M['stl'], r=.6), cq([(1032, 408), (1044, 426), (1046, 448), (1040, 471), (1026, 494), (1030, 496), (1046, 474), (1052, 450), (1051, 426), (1040, 406)], 5.0, 5.0, .5, M['gun'])]); O['Trigger'].name = 'Trigger'
    for n, k in (('OpticGlass', GL), ('Glow', GP)):
        if k: O[n] = join(n, list(k)); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 1150, 520); pr('TRIG', 1028, 440); pr('FORE', 480, 530); pr('SIGHT', 940, 60); tri_report(O)
    return finish(O, 'SPLATTERHOUZE', {}, {'Trigger': P3(*R_(1045, 394, 0)), 'Hammer': P3(*R_(1180, 236, 0)), 'Cylinder': P3(*R_(*CAM.proj(XF - 40, 0, ZC), 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Shroud', 'Cylinder', 'Brake', 'Grip', 'Mech') else _nrm0(o, 32) if n in ('Fore', 'Frame') else _nrm0(o, *a, **k)
