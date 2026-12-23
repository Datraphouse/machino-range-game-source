from mathutils import Vector
# BABY FIRST BLASTER pump shotgun (game id bfb, build id bfx). Traced through the solved photo camera (refcam/bfx_vp.py) on Uncommon Grade/Baby First Blaster.jpg. Maker marks are our own.
# Moving: Pump, Trigger.
_h = open(os.path.join(_d, 'tmi_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]; _h = _h[_h.index('_p0 ='):]
exec(_h.replace("'tmi_vp.py'", "'bfx_vp.py'"))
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
def build_shield():
    G, N, K, W, E, S = M['gry'], M['grn'], M['blk'], M['wht'], M['chp'], M['gun']; p = []; Y = 16.3; zr = Zn(100, 365.4, Y); SH_ = lambda e: hs([(6.2 + .4 * e, 22.2 + e), (Y + e, zr + .4 * e), (Y + e, -40)]); IN_ = lambda e: [(-5 - e, 20.2 + e), (5 + e, 20.2 + e), (Y - 2.7 + e, zr - .6 + .5 * e), (Y - 2.7 + e, -60), (-Y + 2.7 - e, -60), (-Y + 2.7 - e, zr - .6 + .5 * e)]
    o = xprism(SH_(0), Xn(41.5, 372, Y), Xn(583, 335, Y), G); cut(o, xprism(IN_(0), 20, -400, K))
    both(o, [(75, 417.4), (225, 403.4), (326, 394.6), (383, 389.8), (435, 384.8), (480, 380), (566, 372.4), (572, 371.6), (578, 366), (582.6, 355), (584, 320), (640, 320), (640, 560), (0, 560), (0, 380), (41.6, 384), (42.6, 401), (45.6, 409), (52, 414.4), (62, 417.6)], Y, G)
    both(o, [(334, 280), (336, 316), (343, 319), (346, 325), (350, 349), (353, 356.4), (358.4, 358.8), (440, 352.6), (450, 349.6), (453.6, 344), (453, 338), (447, 318), (443, 311), (436, 309), (436, 280)], Y, G)
    both(o, [(180.6, 392.4), (224.6, 389), (224.6, 400), (180.6, 403.4)], Y, G); both(o, [(327, 380.4), (383, 376), (383, 386), (327, 390.8)], Y, G); both(o, [(435, 371.4), (480, 367.4), (480, 375.6), (435, 380.4)], Y, G)
    PD = ([(73, 430), (73, 401), (80, 395), (168, 387.6), (176, 390), (180, 398), (180, 430)], [(226.6, 420), (225, 391), (231, 384), (315, 375.4), (323, 377.4), (327, 384), (327, 420)], [(383, 410), (383, 379), (388, 375), (429, 371), (434, 373), (435, 377), (435, 410)], [(480.6, 400), (480, 368), (486, 362), (558, 355), (565.4, 356.6), (567, 362), (567, 400)])
    for s in (1, -1): [side2(o, RP(q, Y), Y - 1.8, s, N) for q in PD]
    HX = [(99.4, 379.2, 10.0, 8.6), (151.5, 375, 9.6, 8.4), (202.8, 370.6, 9.3, 8.5), (252.8, 366.6, 9.2, 8.4), (301.6, 362.4, 8.9, 8.3), (502.4, 346.6, 8.2, 8.0), (545.4, 342.8, 7.9, 7.9)]; HS = [(69, 353, 9.8, 7.8), (122, 349.4, 9.4, 7.8), (174, 345.2, 9.2, 7.8), (224, 341.4, 9.0, 7.7), (273.6, 338, 8.8, 7.6), (324.4, 334, 8.6, 7.6), (477, 323, 8.0, 7.0), (520.6, 319.6, 7.8, 7.0), (563.6, 316, 7.4, 7.0)]
    for s in (1, -1):
        for u, v, w, h_ in HX: cut(o, yprism(mx(hexp(u, v, w, h_), Y), 5 if s > 0 else -90, 90 if s > 0 else -5, G))
        for u, v, w, h_ in HS: cut(o, yprism(mx(hexp(u, v, w, h_), 11.6), 5 if s > 0 else -90, 90 if s > 0 else -5, G))
    for x in (-35.5, -79.5, -102, -147.6, Xn(492, 305, 0), Xn(538, 302, 0)): cut(o, lathe3(at3(x, 0, 15), at3(x, 0, 30), [(0, .1), (0, 4.9), (1, 4.9), (1, .1)], G, 6))
    p.append(bevel(o, .35, 1)); T = tree(o); yv = lambda v: 6.2 + (Y - 6.2) * min(1, max(0, (v - 302) / 28.5)); PV = lambda L: [(u, v, yv(v)) for u, v in L]
    for L, m in (([(533.4, 294), (539, 294), (538.6, 303), (536, 315), (529, 331), (522.6, 345), (516, 358.4), (510, 359), (517, 345), (523.6, 331), (530.6, 315), (533, 303)], W), ([(544.6, 294), (561.4, 294), (561, 301), (559, 314), (555.4, 325), (552, 332), (540, 356.6), (521, 358), (528, 347), (533, 340), (540, 329.6), (543, 315), (544.4, 303)], W), ([(553.4, 330.8), (590, 327.8), (590, 400), (538.6, 400), (538.6, 356.8), (547, 345)], N)):
        c = xprism(SH_(.14), Xn(490, 340, Y), Xn(582.8, 335, Y), m); cut(c, xprism([(-5.8, 21.9), (5.8, 21.9), (Y - .2, zr - .25), (Y - .2, -60), (-Y + .2, -60), (-Y + .2, zr - .25)], 20, -400, m)); cut(c, yprism(mx(PV(L), Y), -90, 90, m), op='INTERSECT'); both(c, [(566, 372.8), (572, 372), (578, 366.4), (582.6, 355.4), (584, 320), (640, 320), (640, 560), (400, 560), (400, 384)], Y, m); both(c, PD[3], Y, m)
        for u, v, w, h_ in HX[5:] + HS[7:]: both(c, hexp(u, v, w, h_), Y if (u, v, w, h_) in HX else 11.6, m)
        p.append(c)
    for s in (1, -1):
        p += [tx('DIRECT BLAST', (395, 361.4), (433, 358.4), Y, s, W, 5.4), tx('TYPE 12', (398, 367), (415, 365.6), Y, s, W, 4.6), plt(RP([(386, 361.4), (393, 360.8), (389.6, 367.6)], Y), s, Y - .1, W, .25), tx('FIRST BLASTER', (513, 366), (544, 363), Y - 1.8, s, W, 5.0), tx('SAFE-12 SHIELD', (511, 372), (544, 368.6), Y - 1.8, s, W, 4.6), plt(RP([(500, 374), (505.6, 365), (510, 364.6), (504.6, 373.6)], Y - 1.8), s, Y - 1.9, W, .25)]
        for u, v in ((391.6, 382.6), (424, 379.6)): p += bl(u, v, Y - 1.8, s, 2.1, .4)
        p += [Lz([(43, 369.6), (347, 346)], Y - .1, s, E, .22), Lz([(455, 338), (522, 332.6)], Y - .1, s, E, .22)]
    return J('Shield', [q for q in p if q])
def build_barrel():
    S, D, K, G = M['brl'], M['dk'], M['blk'], M['gry']; p = []; X = lambda u, v=360, y=0: Xn(u, v, y); xe = X(664)
    p.append(lx(0, 0, [(-46, .4), (-46, 11.3), (-1.2, 11.3), (0, 12.2), (0, 12.9), (-1.4, 14.0), (X(360), 14.0), (X(361), 12.5), (X(362.6), 12.5), (X(363.4), 14.2), (xe, 14.2), (xe, .4)], S, 72)); p.append(lx(0, 0, [(-44, .3), (-44, 11.2), (-45.4, 11.2), (-45.4, .3)], K, 48))
    p.append(lx(0, 0, [(X(44), 13), (X(44), 14.15), (X(345), 14.15), (X(345), 13)], K, 72)); p.append(lx(0, 0, [(X(452), 13), (X(452), 14.35), (X(581), 14.35), (X(581), 13)], K, 72)); p.append(cq([(364, 328), (383, 317.4), (446, 312.6), (446, 328)], 5, 5, 1.6, S, r=1)); p.append(cq([(583, 330), (650, 319), (664, 318), (664, 350), (657, 360), (583, 364)], 14.6, 14.6, 5, D, r=1))
    p.append(cq([(664, 318), (674, 317), (674, 366), (664, 368)], 14.5, 14.5, 1.2, M['gun'], r=1)); f = cq([(675, 317.4), (698, 315.6), (698, 360), (675, 364)], 13.6, 13.6, 1.0, D, r=1); p.append(f)
    for s in (1, -1):
        for v in (327, 345): c = R_(689.4, v, 13.6); p += [yc(c[0], c[1], q, s, 11, 13.6 + h, m, 28) for q, h, m in ((4.4, .2, K), (3.8, 1.5, M['gun']))]
    zc = (Zn(715, 321, 0) + Zn(715, 350, 0)) / 2 + 1.4; r = 9.6; a, b = X(698, 335), X(757, 330); L = a - b
    p.append(lx(0, zc, [(a + 2, 2), (a + 2, r - 1), (a - .12 * L, r - 1), (a - .14 * L, r), (a - .44 * L, r), (a - .46 * L, r - 1.2), (a - .5 * L, r - 1.2), (a - .52 * L, r + .3), (a - .70 * L, r + .3), (a - .72 * L, r - .8), (a - .76 * L, r - .8), (a - .78 * L, r + .6), (b + 2, r + .6), (b, r - 1), (b, 2)], M['gun'], 56)); p.append(lx(0, zc + 1, [(b + 3, 2), (b + 3, 8.4), (X(835, 325), 8.4), (X(835, 325), 2)], D, 40))
    p.append(cq([(750, 300), (836, 296), (836, 322), (752, 318)], 9, 9, 1, K, r=1)); p.append(cq([(696, 304), (735, 300), (735, 317), (696, 321)], 8, 8, 1, K, r=1)); p.append(cq([(698, 355), (742, 351), (742, 362), (698, 364)], 9, 9, 1, D, r=1)); p.append(cq([(735, 341), (742, 339), (764, 337), (765, 358), (744, 360), (736, 350)], 8, 8, 2, K, r=1)); p.append(cq([(764, 337), (795, 334), (802, 340), (842, 335), (842, 354), (764, 358)], 12.6, 12.6, .8, M['gun'], r=1)); p.append(cq([(781, 324), (788, 332), (800, 335), (840, 332), (840, 326), (795, 327.6)], 11.6, 11.6, .6, M['wst'], r=1))
    return J('Barrel', [q for q in p if q])
def build_tube():
    S, D, K, R_b = M['brl'], M['dk'], M['blk'], M['rub']; p = []; X = lambda u, v=455, y=0: Xn(u, v, y); x0 = -20.6; r = 12.1; x1, x2 = X(73, 455), X(106.6, 455)
    p.append(lx(0, BZ, [(x0, .3), (x0, 6.0), (x0 - .8, 8.4), (x0 - 3, 10.4), (x0 - 6, 11.8), (x1, r - .1), (x1 - .8, r - .9), (x2 + .8, r - .9), (x2, r - .2), (x2 - 1, r - 1), (x2 - 1, .3)], R_b, 72))
    for i in range(48): a = 2 * math.pi * i / 48; p.append(fix_(_mesh('fl', [tuple(at3(x, q * math.cos(a + d), BZ + q * math.sin(a + d))) for q, w in ((r - 1.6, .046), (r, .028)) for x, d in ((x1 - .3, -w), (x2 + .3, -w), (x2 + .3, w), (x1 - .3, w))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], R_b)))
    p.append(lx(0, BZ, [(x2 + 2, 4), (x2 + 2, 10.9), (x2 - 2, 10.9), (x2 - 2.6, 10.3), (X(620, 405), 10.3), (X(621, 405), 11.95), (X(654, 400), 11.95), (X(656, 400), 10.4), (X(690, 400), 10.4), (X(690, 400), 4)], S, 64)); p.append(cq([(104, 411), (140, 408), (140, 446), (106, 450)], 7.4, 7.4, 1.4, S, r=1)); p.append(cq([(100.6, 414), (104, 413), (104, 434), (101, 430)], 6, 6, .8, D, r=.6))
    xr = X(141, 455); p.append(lx(0, BZ, [(xr, 9), (xr, 12.6), (xr - 1, 13.4), (xr - 7, 13.4), (xr - 8, 12.6), (xr - 8, 9)], K, 56)); p.append(cq([(642, 418.6), (658, 417), (660, 446), (654, 446), (652.6, 441.6), (645, 443), (642, 440)], 10, 10, 1.2, M['gry'], r=1)); T = tree(p[-1])
    for s in (1, -1): p += [plt(RP([(u + 2.4 * math.cos(k * math.pi / 6), v + 5 * math.sin(k * math.pi / 6)) for k in range(12)], 10), s, 10, K, .1) for u, v in ((646.4, 428), (655, 433))]
    return J('Tube', [q for q in p if q])
def build_pump():
    P_, K, S, D, E = M['pol'], M['blk'], M['brl'], M['dk'], M['chp']; p = []; W, U, B_ = 18.4, 14.6, 10.6; z0 = Zn(190, 409.6, U); z1 = Zn(190, 429, U); z2 = Zn(190, 453, W); z3 = Zn(190, 479, W); z4 = Zn(190, 504, B_) - 1.6; print('PUMP z', z0, z1, z2, z3, z4)
    sec = lambda d, e=0: hs([(U - 2.4 - e, z0 - e), (U - e, z0 - 2.4 - e), (U - e, z1), (W - d - e, z2 - .55 * d), (W - d - e, z3 + .3 * d), (B_ - .35 * d - e, z4 + d + e)]); X = lambda u: Xn(u, 460, W); ST = [(X(168.6), sec(0, 1.4)), (X(171), sec(0))]
    for a in (212.6, 256, 297, 337, 376.6, 416, 455, 493): k = 1 - (a - 212) * .0003; ST += [(X(a), sec(0)), (X(a + 2.4 * k), sec(3.6)), (X(a + 12.6 * k), sec(3.6)), (X(a + 16.4 * k), sec(0))]
    ST += [(X(540), sec(0)), (X(548), sec(1.4, .8)), (X(553), sec(4.6, 2.6))]; o = rloft(ST, P_); cut(o, xprism([(12.2 * math.cos(i * math.pi / 20), BZ + 12.2 * math.sin(i * math.pi / 20)) for i in range(40)], X(140), X(215), K)); p.append(o); T = tree(o)
    zt = z0 - 1.5; h_ = xprism([(-9, zt), (9, zt), (14.4, zt - 6), (15.6, zt - 12), (15.6, z3 + 1), (12, z3 - 4), (-12, z3 - 4), (-15.6, z3 + 1), (-15.6, zt - 12), (-14.4, zt - 6)], X(161), X(168.4), M['wst']); cut(h_, xprism([(11.8 * math.cos(i * math.pi / 20), BZ + 11.8 * math.sin(i * math.pi / 20)) for i in range(40)], 0, -200, K)); p.append(bevel(h_, .4, 1))
    b = cq([(530, 385), (570, 378.6), (690, 366), (690, 388), (580, 398), (571, 397), (566, 400), (530, 403)], 11.4, 11.4, 1.6, D, r=1); [side2(b, RP([(556, 389.6), (664, 379), (664, 381.8), (556, 392.4)], 11.4), 9.6, s, K) for s in (1, -1)]; p.append(b)
    for s in (1, -1): p += [Lz([(548, 383.6), (656, 373)], 11.4, s, E, .26), None]
    return J('Pump', [q for q in p if q])
def build_cover():
    G, D, K, W, E, S, R_l = M['gry'], M['dk'], M['blk'], M['wht'], M['chp'], M['gun'], M['ral']; p = []; Y = 17.0; X = lambda u, v=310: Xn(u, v, Y); H = lambda r, t=23.4, w=Y: hs([(11.6, t), (w, r), (w, -24), (11, -24)])
    b = rloft([(X(578), H(11.4, 21.8, 15.4)), (X(604), H(11.4, 21.8, 15.4)), (X(604.4), H(12, 22.4, 16.2)), (X(609), H(14.6, 23.4)), (X(664), H(14.6)), (X(672), H(12.0)), (X(735), H(12.0)), (X(745), H(14.4)), (X(792), H(14.4)), (X(808), H(11.4)), (X(1016), H(11.4))], G)
    both(b, [(560, 326), (608.8, 323), (609, 322), (665, 318), (733, 312.6), (795, 308), (815, 306), (825, 311), (830.6, 319), (833, 337), (838, 345), (846, 350), (852, 351), (1060, 329), (1060, 520), (560, 520)], Y, D); [side2(b, RP([(974, 286), (1016, 282), (1016, 300.6), (975.6, 304)], Y), Y - 2.2, s, G) for s in (1, -1)]; p.append(bevel(b, .45, 1)); T = tree(b)
    p.append(cq([(632, 294), (633, 281), (640, 280), (646, 284.6), (832, 271), (833, 281), (646, 295)], 7.8, 7.8, .8, R_l, r=1))
    for i in range(13): u = 634 + 16.1 * i - .03 * i * i; v = 281.2 - .078 * (u - 634); p.append(cq([(u, v + 8), (u, v + 1), (u + 1.6, v - .8), (u + 9, v - 1.4), (u + 10.6, v), (u + 10.6, v + 7)], 9.0, 9.0, .8, R_l, r=.8))
    pl = [(876.4, 284), (889, 267), (900, 264.6), (912, 262), (919, 258), (924, 253), (934, 241), (938, 239.6), (950, 240), (957, 246), (963, 256), (966, 266), (966, 278)]
    p.append(cq([(868, 286), (873, 273), (966, 263), (966, 279)], 12.3, 12.3, .8, G, r=1)); p.append(cq([(871, 280), (884, 266), (900, 264), (905, 268), (905, 280)], 11.6, 11.6, .8, G, r=1))
    for s in (1, -1):
        q = cq(pl, 12.4, 1.7, .6, G, r=1.6, y=s * 10.7); (both(q, [tuple(CAM.proj(*(lambda e: (e[0], 12.4, e[1]))(CAM.at_y(u, v, -12.4)))) for u, v in ((912, 254), (918, 244), (926, 243.4), (927, 256), (913, 257))], 12.4, G) if s < 0 else None); p.append(q)
        c = R_(943.6, 258.4, 12.4); p += [yc(c[0], c[1], r, s, 10, 12.4 + h, m, 40) for r, h, m in ((7.6, .5, K), (6.9, 2.4, S), (4.6, 2.6, D), (3.9, 3.2, S), (1.7, 3.35, K))]; c = R_(913.4, 269, 12.4); p += [yc(c[0], c[1], r, s, 10, 12.4 + h, m, 20) for r, h, m in ((2.6, .15, E), (2.1, .3, K))]
        p += [Lz([(612, 313.6), (664, 309.6)], Y - .4, s, E, .22), Lz([(812, 304.2), (970, 292.4)], Y - .4, s, E, .24)]
        p += comp(859, 317.6, 14.5, Y, s, W, G, .9, 12)
        p += [tx('VANTAGE', (842, 338.6), (877, 334.6), Y, s, W, 7.0), tx('BF-UA-0112', (885, 310.6), (966, 302.4), Y, s, W, 11.4)]
    return J('Cover', [q for q in p if q])
def build_receiver():
    G, N, D, K, W, E, S = M['gry'], M['grn'], M['dk'], M['blk'], M['wht'], M['chp'], M['gun']; p = []; Y = 17.4
    b = cq([(655, 385), (670, 372), (671, 366), (800, 354.4), (838, 351), (1042, 330), (1042, 364), (1033, 363.4), (1021, 366.4), (1011.6, 374), (1006, 384), (1003.6, 391), (999, 395), (838, 411), (824, 413), (808, 408), (707, 418.6), (700, 425), (696, 437), (692, 446), (660, 449), (655.6, 446)], Y, Y, 3.6, G, r=1.5)
    for s in (1, -1): side2(b, RP([(716, 391), (720, 389), (776, 385.6), (775, 403), (738, 409.6), (718, 411)], Y), Y - 2.6, s, M['grd']); side2(b, RP([(868, 382), (949, 373), (949, 384), (868, 393)], Y), Y - 4, s, K)
    p.append(b); T = tree(b); g = cq([(799, 356), (838, 352.4), (850, 354), (1041, 334), (1040, 346.6), (1022, 352), (1008, 364), (1001.6, 378), (997.6, 386), (839, 402.6), (832, 397), (799, 366)], Y + .9, Y + .9, 1.0, N, r=1.2)
    for s in (1, -1): side2(g, RP([(870, 383.6), (947.6, 375.2), (947, 383), (870, 391.6)], Y + .9), Y - 3, s, K)
    p.append(g); p.append(cq([(671, 367), (799, 355.4), (799, 364.6), (671, 376.4)], Y + .7, Y + .7, .8, G, r=1)); T2 = tree(g)
    for s in (1, -1):
        p += [lnC(T, L, s, K, r_, .04, 5) for L, r_ in (([(671, 377.6), (798, 366.4), (832, 398.4), (840, 404.6), (996, 388)], .7),)]; p += [lnC(T2, [(861, 353.6), (861.6, 370), (864, 377), (870, 379.4), (924, 374.4), (930, 371.4), (932, 366), (933, 346)], s, K, .5, .04, 4)]
        p += [Lz([(842, 406.6), (994, 390.4)], Y - .3, s, E, .24), Lz([(674, 379.4), (796, 368.4)], Y - .2, s, E, .24), Lz([(740, 408.4), (772, 403.6)], Y - .2, s, E, .3)]
        p.append(cq([(716.6, 391), (720, 389.4), (734, 389), (736.4, 392), (736, 408), (733, 410), (719, 411), (716.6, 408)], Y + 1.4, 1.6, .5, D, r=1, y=s * Y)); p += [cq([(719.6, v), (734, v - 1), (734, v + 1), (719.6, v + 2)], Y + 2.1, .6, .25, D, r=.4, y=s * (Y + 1.6)) for v in (392, 395.6, 399.2, 402.8, 406.4)]
        p += bl(685, 411.4, Y, s, 3.6, .5) + bl(849, 384.6, Y + .9, s, 3.4, .5) + bl(909, 357.6, Y + .9, s, 3.1, .5); p.append(cq([(834, 354.6), (864, 352), (865, 363.6), (836, 366.6)], Y + 2.2, 1.8, .5, S, r=.8, y=s * (Y + 1))); p += [plt(RP([(851, 356.4 + k), (863, 355.4 + k), (863, 358 + k), (851, 359 + k)], Y + 2.2), s, Y + 2.1, W, .2) for k in (0, 4.6)]
        p += [tx('LOW RECOIL TRAINER', (683, 370.6), (735, 365), Y + .7, s, W, 4.0), tx('CAL. 12GA', (951, 352.6), (1006, 346.6), Y + .9, s, W, 8.0), tx('VANTAGE WORKS', (951, 361.6), (1004, 355.6), Y + .9, s, W, 6.4)]
    p.append(cq([(842, 408), (862, 406), (862, 413), (842, 414)], 8, 8, 1, D, r=1)); return J('Receiver', [q for q in p if q])
def build_strap():
    S, K, E = M['stp'], M['blk'], M['chp']; p = []; Y = 20.0
    b = xprism(hs([(8, 25.4), (13.5, 24.4), (17.6, 21), (19.6, 16), (Y, 11), (Y, -30), (Y - 2, -32)]), Xn(894, 330, Y), Xn(1057, 300, Y), S)
    both(b, [(870, 180), (1008, 180), (1008.4, 262), (1014, 267), (1019, 276), (1020.8, 286), (1020.6, 298), (1017.4, 306), (1011, 311), (1002, 313.2), (907, 321.6), (902.4, 323.8), (899.4, 328), (898.6, 334), (900.6, 340), (906, 344.2), (1040, 331.8), (1047, 328), (1052.4, 320), (1055, 308), (1055.4, 292), (1053.6, 279), (1050, 270), (1044, 264), (1040, 180), (1110, 180), (1110, 420), (870, 420)], Y, S)
    cut(b, xprism([(-17.1, -80), (-17.1, 13), (-13, 21.4), (13, 21.4), (17.1, 13), (17.1, -80)], 0, -1200, S))
    for s in (1, -1): side2(b, RP([(943, 323.4), (1016, 315.8), (1022, 311.6), (1025, 306), (1026, 297), (1031, 293.4), (1049, 291.4), (1050, 306), (1047, 318), (1040, 326.4), (943, 339.4)], Y), Y - 2.4, s, M['dk'])
    p.append(bevel(b, .6, 2)); p.append(cq([(978, 264.6), (1012, 260.4), (1014, 267), (976, 270)], 8, 8, .8, S, r=1))
    for s in (1, -1): p += [Lz([(906, 322.6), (1002, 314.2)], Y - .3, s, E, .24), Lz([(944, 340), (1038, 330.4)], Y - .2, s, E, .24), Lz([(943, 322.8), (1015, 315.2), (1022, 311), (1025.4, 303), (1027, 296), (1032, 292.8), (1048, 291)], Y - .1, s, E, .2)]
    return J('Strap', [q for q in p if q])
def chk(P_, Y, s): return [cq(P_, Y + .5, 2.3, .4, M['pad'], r=1.4, y=s * (Y - 1.4))] + field(tree(cq(P_, Y + .5, .5, .1, M['pad'], r=1.4, y=Y)), P_, s, M['pdt'], 4.7, 2.25, 2.1, .55, -.05, .6)
def build_grip():
    G, D, K, E = M['gry'], M['dk'], M['blk'], M['chp']; p = []; Y = 14.4
    g = cq([(942, 401), (998, 394), (1005, 405), (1078, 540), (1076, 546), (1030, 564), (1010, 572.6), (1002, 572.6), (993, 570), (988.6, 561), (987.8, 543), (984, 528), (970, 501), (966, 494), (955, 487), (951, 479), (950.4, 462), (946, 453)], Y, Y, 6.4, G, r=3); bevel(g, 3.0, 4); p.append(g); T = tree(g); PG = [(977.6, 447), (979.6, 441), (998, 430), (1004, 428), (1009, 432.6), (1060.6, 519), (1061, 529), (1055, 536.6), (1032, 549), (1026, 549), (1021, 544)]
    for s in (1, -1): cp_ = PG; side2(g, RP([(1019 + (u - 1019) * 1.08, 489 + (v - 489) * 1.045) for u, v in cp_], Y), Y - 2.2, s, K); q = chk(cp_, Y, s); p += q
    o = cq([(851, 408), (851, 438), (852.4, 446), (855.6, 452), (860, 456.4), (868, 458.6), (874, 458.6), (936, 452), (943, 451), (943, 400)], 4.8, 4.8, 1.3, D, r=1); both(o, [(864, 398), (864, 440), (865.6, 446), (869, 449), (875, 449.8), (918, 445.4), (925, 441.6), (929.6, 434), (931, 427), (931, 398)], 4.8, D); p.append(bevel(o, .5, 1)); return J('Grip', [q for q in p if q])
def build_stock():
    G, N, D, K, W, E, S = M['gry'], M['grn'], M['dk'], M['blk'], M['wht'], M['chp'], M['gun']; p = []; Y = 15.0
    b = cq([(1024, 270), (1060, 273), (1085, 280), (1105, 287), (1117, 290.6), (1131, 289), (1141, 296), (1150, 300), (1187, 321), (1259, 315), (1259, 360), (1257, 400), (1249, 419.6), (1240, 418), (1190, 402), (1120, 380), (1036, 363.4), (1024, 361)], Y, Y, 8.5, N, r=2); SL = [(1192, 333), (1250, 327), (1272, 325), (1281, 329), (1280, 366), (1260, 371), (1222, 378), (1190, 369)]
    for s in (1, -1): side2(b, RP(SL, Y), Y - 1.9, s, N); side2(b, RP([(1105 + (u - 1105) * 1.05, 336 + (v - 336) * 1.09) for u, v in [(1080, 306), (1133.6, 327), (1145, 357), (1141, 359.6), (1059, 344)]], Y), Y - 2.2, s, K); side2(b, RP([(1243, 329), (1259, 326), (1259, 373), (1250, 375), (1243, 368)], Y), Y - 5, s, K)
    bevel(b, .6, 2); p.append(b); T = tree(b); c = cq([(1131, 289), (1140, 277), (1150, 267.4), (1165, 265), (1296, 256), (1332, 255), (1341, 288), (1341, 307.6), (1187, 321), (1150, 300), (1141, 296)], Y - .2, Y - .2, 8.6, G, r=2); bevel(c, .5, 2); p.append(c); TC = tree(c)
    r_ = cq([(1258, 315.6), (1341, 307.6), (1339, 350), (1330, 416), (1318, 437), (1300, 436), (1234, 416), (1234, 318)], Y + .1, Y + .1, 8.0, G, r=1.5); both(r_, [(1180, 250), (1258.4, 250), (1258.8, 326), (1257, 400), (1249.6, 421), (1246, 520), (1180, 520)], Y, N)
    for s in (1, -1): side2(r_, RP([(1250, 327), (1272, 325), (1281, 329), (1280, 366), (1260, 371), (1250, 373)], Y), Y - 4.4, s, M['grd'])
    bevel(r_, .6, 1); p.append(r_); TR = tree(r_)
    yc_ = lambda v: 6.4 + (Y - 6.6) * min(1, max(0, (v - 257) / 13))
    VS = [225, 240, 249, 257, 263, 270, 279, 289, 300, 311, 345]; ed = lambda E_, v: float(_np.interp(v, [e[1] for e in E_], [e[0] for e in E_])) - (max(0, v - E_[-1][1]) * .55)
    pt = lambda u, v: at3(Xn(u, v, yc_(v)), 0, Zn(u, v, yc_(v)))
    for A_, B_, m in (([(1299, 240), (1299.4, 257), (1301, 270), (1296.4, 290), (1286, 312.4)], [(1314, 240), (1314.6, 257), (1316, 268), (1312, 289), (1300.6, 311)], W), ([(1318, 240), (1319, 260), (1319.4, 270), (1315.4, 288), (1304, 311)], [(1322, 240), (1323, 260), (1323.6, 269), (1320, 288), (1308.6, 310.4)], W), ([(1325, 240), (1325.6, 270), (1322, 289), (1311, 311)], None, N)):
        for v0, v1 in zip(VS, VS[1:]):
            u = [ed(A_, v0), ed(A_, v1)]; w = [ed(B_, v0), ed(B_, v1)] if B_ else [1400, 1400]; Q = [pt(u[0], v0), pt(w[0], v0), pt(w[1], v1), pt(u[1], v1)]; C_ = sum(Q, Q[0] * 0) / 4; bm = bmesh.new(); bm.from_mesh(c.data); bm.normal_update()
            for x in bm.verts: x.co += x.normal * .12
            for i in range(4):
                P0, P1 = Q[i], Q[(i + 1) % 4]; n = Vector((P1.z - P0.z, 0, P0.x - P1.x)).normalized()
                if n.dot(C_ - P0) > 0: n = -n
                bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=P0, plane_no=n, dist=1e-5, clear_outer=True)
            if not bm.faces: bm.free(); continue
            me = bpy.data.meshes.new('stp'); bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(m); me.polygons.foreach_set('material_index', [0] * len(me.polygons)); q = bpy.data.objects.new('stp', me); bpy.context.collection.objects.link(q); p.append(q)
    for s in (1, -1):
        p.append(cq([(1252.6, 327.6), (1259.6, 327), (1258.4, 373), (1251, 374)], Y - .6, 1.6, .6, D, r=1, y=s * (Y - 2.6))); SP = [(1080, 306), (1133.6, 327), (1145, 357), (1141, 359.6), (1059, 344)]; None; p += chk(SP, Y, s)
        p += [q for q in (lnC(TR, [(1258, 318), (1259, 326)], s, K, .5, .03, 3), lnC(TR, [(1258, 375), (1256.6, 400), (1250, 418)], s, K, .5, .03, 4), lnC(TC, [(1141, 295), (1150, 299), (1186, 319.4)], s, K, .5, .03, 4)) if q]; p += [lnC(T, [(1190, 370), (1222, 379), (1250, 375.6)], s, E, .3, .05, 4)]
        SH = [(1298.4, 325.4), (1330, 322), (1328, 356), (1312, 374.6), (1297, 361)]; p += [Lz(SH + SH[:1], Y + .1, s, W, .55)]; p += comp(1313, 344, 10, Y + .1, s, W, G, .86, 12); p += [Lz([(1303, 361), (1312.4, 369), (1323, 357)], Y + .1, s, W, .9)]
        p += [tx(st, a, b_, Y - 1.9, s, W, 2.9) for st, a, b_ in (('HANDLE WITH', (1194, 339.6), (1218, 337)), ('LOVE / BF-01', (1197, 343.6), (1218, 341.4)), ('PADDED STOCK', (1197, 347.6), (1218, 345.4)))]
        for u, v in ((1254, 378.6), (1333, 298)): c_ = R_(u, v, Y); p.append(yc(c_[0], c_[1], 1.1, s, Y - 1, Y + .25, K, 14))
    q = cq([(1236, 415), (1262, 422), (1302, 434), (1301.6, 440.6), (1297, 441.4), (1260, 432.6), (1244, 427)], 7.0, 7.0, 1.4, D, r=1); p.append(q); pass
    o = J('Stock', [q for q in p if q]); xs = [Xn(u, 330, Y) for u in (1280, 1215, 1165, 1110, 1075, 1040)]; ks = [1.0, .97, .86, .76, .80, .97]; o.data.update(); mx_ = max(abs(v.co.x) for v in o.data.vertices); g_ = .001 if mx_ < 10 else 1.0; X_ = [at3(x, 0, 0).x for x in xs]; s_ = 1 if X_[0] < X_[-1] else -1; sc = 1.0 if (abs(X_[0]) > 10) == (mx_ > 10) else .001
    bm = bmesh.new(); bm.from_mesh(o.data)
    for a_, b_ in zip(X_, X_[1:]):
        for k_ in range(4): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=((a_ + (b_ - a_) * k_ / 4) * sc, 0, 0), plane_no=(1, 0, 0), dist=1e-6)
    bm.to_mesh(o.data); bm.free(); o.data.update()
    for v in o.data.vertices: v.co.y *= float(_np.interp(v.co.x * s_, [q * s_ * sc for q in X_], ks))
    return o
def build_butt():
    b = cq([(1331, 255.6), (1339, 256.4), (1347, 259), (1353, 264), (1357.4, 272), (1359.6, 284), (1360, 300), (1358, 335), (1354, 380), (1350.4, 412), (1348, 423), (1343, 432), (1337, 437), (1329, 438.4), (1300, 437), (1310, 256)], 15.8, 15.8, 6.0, M['rub'], r=1.5); bevel(b, .8, 3); both(b, [(1280, 200), (1331, 200), (1331.4, 255.6), (1341, 288), (1341, 310), (1338, 350), (1329, 418), (1318, 438), (1318, 520), (1280, 520)], 15.8, M['rub']); p = [b]; T = tree(b)
    for s in (1, -1): q = lnC(T, [(1342, 288), (1342, 310), (1339, 350), (1330, 417), (1320, 436)], s, M['blk'], .5, .03, 4); p += [q] if q else []
    return J('Butt', p)
def tryf(f, n):
    try: return f()
    except Exception:
        import traceback; e = traceback.format_exc().strip().split('\n'); print('BAD', n, [q.strip() for q in e if '<string>' in q][-2:], e[-1]); return cq([(700, 400), (710, 400), (710, 410), (700, 410)], 3, 3, .5, M['dk'])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bfx_' + n, a, b, **{**dict(metal=.1, rough=.5, wear='#b8bcbe', edge=.5, scratch=.06, dirt=.25, patch=.05, pits=.05, rust=.0), **k}, seed=sd)
    M['gry'] = W_('gry', '#677077', '#5d666d', 94401, rough=.5, wear='#a9b0b3', edge=.55, scratch=.12, dirt=.4); M['grd'] = W_('grd', '#525a60', '#484f55', 94402, rough=.55, edge=.4); M['grn'] = W_('grn', '#486150', '#405747', 94403, rough=.5, wear='#86937f', edge=.5, scratch=.1, dirt=.4); M['wht'] = W_('wht', '#dfe1e1', '#d2d4d4', 94404, metal=0, edge=0, scratch=.12, patch=0, dirt=.1); M['chp'] = W_('chp', '#c4c8ca', '#b2b6b8', 94405, metal=.4, rough=.4, edge=.1)
    M['brl'] = W_('brl', '#66656a', '#57565b', 94406, metal=.6, rough=.36, wear='#9a989a', edge=.8, scratch=.4, dirt=.5, patch=.3); M['gun'] = W_('gun', '#6b6a6e', '#5b5a5e', 94407, metal=.6, rough=.38, wear='#a3a1a3', edge=.8, scratch=.3); M['dk'] = W_('dk', '#444347', '#38373b', 94408, metal=.45, rough=.45, wear='#7c7a7c', edge=.7); M['blk'] = W_('blk', '#0f0f10', '#0b0b0c', 94409, rough=.8, edge=.05, scratch=.02, dirt=.05, patch=0); M['pol'] = W_('pol', '#535357', '#48484c', 94410, metal=0, rough=.75, wear='#78787a', edge=.4, scratch=.05, dirt=.4)
    M['rub'] = W_('rub', '#4c4b4f', '#414044', 94411, metal=0, rough=.72, wear='#69686a', edge=.4, dirt=.4); M['ral'] = W_('ral', '#4a4b4f', '#3e3f43', 94412, metal=.4, rough=.45, wear='#7f7f82', edge=.8); M['stp'] = W_('stp', '#5b5a5f', '#4d4c51', 94413, metal=.55, rough=.42, wear='#a19d9e', edge=1.0, scratch=.3, dirt=.5); M['pad'] = W_('pad', '#5e5d62', '#525156', 94414, metal=0, rough=.8, edge=.2); M['pdt'] = W_('pdt', '#2c2b2f', '#252428', 94415, metal=0, rough=.7, edge=.2); M['wst'] = W_('wst', '#77777a', '#68686b', 94416, metal=.7, rough=.32, edge=.6)
    M['stl'] = M['gun']; M['pin'] = M['dk']; O = {}
    for n, f in (('Shield', build_shield), ('Barrel', build_barrel), ('Tube', build_tube), ('Pump', build_pump), ('Cover', build_cover), ('Receiver', build_receiver), ('Strap', build_strap), ('Grip', build_grip), ('Stock', build_stock), ('Butt', build_butt)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons), flush=True)
    O['Trigger'] = J('Trigger', [cq([(894, 398), (917, 396), (914, 406), (912, 416), (911, 425), (906, 436), (900, 444), (894.6, 443.6), (896.4, 440), (902, 430), (903.6, 418), (901, 411)], 3.4, 3.4, 1.0, M['dk'], r=1)]); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 990, 470); pr('TRIG', 907, 425); pr('FORE', 350, 484); pr('SIGHT', 924, 250); tri_report(O)
    return finish(O, 'BABY FIRST BLASTER', {}, {'Trigger': P3(*R_(908, 402, 0)), 'Pump': P3(*R_(350, 440, 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Tube', 'Barrel') else _nrm0(o, 42) if n in ('Grip', 'Stock', 'Butt', 'Strap') else _nrm0(o, 16) if n in ('Shield', 'Pump') else _nrm0(o, *a, **k)
