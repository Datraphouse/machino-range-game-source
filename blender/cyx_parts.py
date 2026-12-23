# CYCLONE heavy revolver (game id cyc, build id cyx). Traced through the solved photo camera (refcam/cyx_vp.py) on Rare Grade/Cyclone.jpg. Maker words and marks are our own.
# Moving: Trigger, Hammer, Cylinder.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'cyx_vp.py'\""))
def _grab(fn, *names):
    t = open(os.path.join(_d, fn), encoding='utf8').read().split('\n')
    for n in names:
        i = next(k for k, l in enumerate(t) if l.startswith('def ' + n + '(')); j = i + 1
        while j < len(t) and t[j].startswith((' ', '\t')): j += 1
        exec('\n'.join(t[i:j]), globals())
_grab('ptx_parts.py', 'st', 'solid', 'soft', 'ibox'); _grab('vgx_parts.py', 'tryf'); _grab('dbx_parts.py', 'brush'); _grab('ltx_parts.py', 'mv', 'plan', 'seam', 'rings', 'dome_', 'xinv', 'braid'); _grab('lox_parts.py', 'solid', 'txs', 'wedge', 'sc', 'gear', 'spl', 'drum_', 'ins2', 'smoothp', 'ball_'); _grab('ptx_parts.py', '_dup2')
XF, XB, XR = -277.0, -307.6, -442.8                                                        # chamber box: front plane, end of the grey band, rear plane
CZ = 0.0; GLW = []; GPN = []; PLH = []; PLC = []; GLB_ = []; GDR = []; OPX = {}
def decal(o, P, Y, m, e=.12):                                                              # paint that follows the surface: slice of the body pushed out a hair
    q = _dup2(o); q = cut(q, yprism(tri(mx(P, Y)), -70, 70, m), op='INTERSECT'); me = q.data; me.update(); k = (at3(1, 0, 0) - at3(0, 0, 0)).length
    n = [v.normal.copy() for v in me.vertices]
    for v, a in zip(me.vertices, n): v.co += a * e * k
    me.materials.clear(); me.materials.append(m)
    for f in me.polygons: f.material_index = 0
    return q
def crown(o, LV, sh=.42):                                                                  # narrows a finished part with height: LV = [(z, width factor)], facets split at every level so plates and screws stay on the surface
    O0, Xa, Ya, Za = at3(0, 0, 0), at3(1, 0, 0), at3(0, 1, 0), at3(0, 0, 1); ex, ey, ez = Xa - O0, Ya - O0, Za - O0; k2 = ez.length_squared; bm = bmesh.new(); bm.from_mesh(o.data)
    for z, _ in LV[:-1]: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=O0 + ez * z, plane_no=ez.normalized(), dist=1e-7)
    for v in bm.verts:
        d = v.co - O0; y, z = d.dot(ey) / k2, d.dot(ez) / k2
        if z <= LV[0][0]: continue
        for (a, fa), (b, fb) in zip(LV, LV[1:]):
            if z <= b or b == LV[-1][0]: g = fa + (fb - fa) * min(1.0, (z - a) / (b - a)); break
        dy = y * (g - 1); v.co += ey * dy - ex * abs(dy) * sh * 0
    bm.normal_update(); bm.to_mesh(o.data); bm.free(); return o
def pill(a, b, w):                                                                         # stadium outline (px) from centre a to centre b, half height w
    t = math.atan2(b[1] - a[1], b[0] - a[0]); return [(a[0] + w * math.cos(t + math.pi / 2 + math.pi * i / 6), a[1] + w * math.sin(t + math.pi / 2 + math.pi * i / 6)) for i in range(7)] + [(b[0] + w * math.cos(t - math.pi / 2 + math.pi * i / 6), b[1] + w * math.sin(t - math.pi / 2 + math.pi * i / 6)) for i in range(7)]
def wing(u, v, k, Y, s, m):                                                                # our own mark: split shield with three stepped feathers a side
    out = [pl([(u - .16 * k, v - .1 * k), (u, v - .42 * k), (u + .16 * k, v - .1 * k), (u + .1 * k, v + .36 * k), (u, v + .55 * k), (u - .1 * k, v + .36 * k)], Y, .25, .02, m, s, .1)]
    for g in (1, -1):
        for i, (a, b) in enumerate(((1.0, -.62), (.8, -.3), (.55, .02))): out.append(pl([(u + g * .22 * k, v + (.02 + i * .16) * k), (u + g * a * k, v + b * k), (u + g * (a - .06) * k, v + (b + .22) * k), (u + g * .22 * k, v + (.13 + i * .16) * k)], Y, .25, .02, m, s, .1))
    return out
def Q3(u, v, y): q = CAM.at_y(u, v, y); return at3(q[0], y, q[1])
def yl(u, v, Y, prof, m, s=1, n=64):                                                        # lathe about a cross axis; prof = [(y mm, r)], centre read on plane Y
    q = CAM.at_y(u, v, Y); y0, y1 = prof[0][0], prof[-1][0]
    if y1 == y0: y1 = y0 + 1e-3
    return lathe3(at3(q[0], s * y0, q[1]), at3(q[0], s * y1, q[1]), [((y - y0) / (y1 - y0), r) for y, r in prof], m, n)
def limb(L, r, m, n=40):                                                                   # rounded strut through (u, v, y[, r]) points with a blended radius, both sides
    out = []
    for s in (1, -1):
        C = smoothp([mir(Q3(*q[:3]), s) for q in L], 8); k = (at3(1, 0, 0) - at3(0, 0, 0)).length; R_ = [(q[3] if len(q) > 3 else r) for q in L]; V = []; F = []; N = None; K_ = len(C)
        for i, p in enumerate(C):
            T = (C[min(i + 1, K_ - 1)] - C[max(i - 1, 0)]).normalized(); N = (N - T * N.dot(T)).normalized() if N else T.orthogonal().normalized(); B_ = T.cross(N); t = i / (K_ - 1) * (len(R_) - 1); j = min(int(t), len(R_) - 2); r_ = (R_[j] + (R_[j + 1] - R_[j]) * (t - j)) * k
            V += [tuple(p + (N * math.cos(2 * math.pi * g / n) + B_ * math.sin(2 * math.pi * g / n)) * r_) for g in range(n)]
        for i in range(K_ - 1): F += [(i * n + g, i * n + (g + 1) % n, (i + 1) * n + (g + 1) % n, (i + 1) * n + g) for g in range(n)]
        F += [tuple(range(n))[::-1], tuple(range((K_ - 1) * n, K_ * n))]; out.append(fix_(mat(_mesh('limb', V, F, m), m)))
    return out
def drape(o, T, s, h=.45):                                                                 # lay a thin sticker on a leaning wall
    k = (at3(0, 1, 0) - at3(0, 0, 0)).length; ys = [abs(v.co.y) for v in o.data.vertices]; mid = (min(ys) + max(ys)) / 2
    for v in o.data.vertices:
        h_ = T.ray_cast(Vector((v.co.x, s * 200 * k, v.co.z)), Vector((0, -s, 0)))
        if h_[0] is not None: v.co.y = h_[0].y + s * k * (h if abs(v.co.y) > mid else -.35)
    return o
def flare(o, L, Y, d, w, m, k=5):                                                          # rounded scoop round a through opening: outline L grows by w over the last d mm of depth
    P = [Vector((a, b)) for a, b in mx(cr(L, 2, .22), Y)]; n = len(P); ar = sum(P[i].x * P[(i + 1) % n].y - P[(i + 1) % n].x * P[i].y for i in range(n)); g = 1 if ar > 0 else -1; N = []
    for i in range(n): t = (P[(i + 1) % n] - P[i - 1]).normalized(); N.append(Vector((t.y, -t.x)) * g)
    N = [(N[i - 1] + N[i] * 2 + N[(i + 1) % n]).normalized() for i in range(n)]; lv = [(w * (1 - math.cos(math.pi / 2 * j / k)), Y - d + d * math.sin(math.pi / 2 * j / k)) for j in range(k + 1)] + [(w, Y + 6)]
    for s in (1, -1):
        V = [tuple(at3((P[i] + N[i] * e).x, s * y, (P[i] + N[i] * e).y)) for e, y in lv for i in range(n)]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(lv) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(lv) - 1) * n, len(lv) * n))]
        b = fix_(mat(_mesh('flr', V, F, m), m)); bm = bmesh.new(); bm.from_mesh(b.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bm.to_mesh(b.data); bm.free(); cut(o, b)
    return o
def strip(L, R_): return [[L[i], R_[i], R_[i + 1], L[i + 1]] for i in range(len(L) - 1)]
def bolt(u, v, Y, r, s, p, m=None): p += [disc(u, v, Y + .1, r * 1.28, 1.2, s, M['blk'], 36), disc(u, v, Y + .7, r, 1.8, s, m or M['stl2'], 36), disc(u, v, Y + .85, r * .5, 1.4, s, M['blk'], 6)]
def _ax(): O0 = at3(0, 0, 0); return O0, at3(1, 0, 0) - O0, at3(0, 1, 0) - O0, at3(0, 0, 1) - O0
def sl(u, v):                                                                              # photo px on the leaning face y + z = 73 -> (x, -t), t = mm down the lean
    r = CAM.ray(u, v); A = np.array([CAM.X, CAM.Z - CAM.Y, -r]).T; q = np.linalg.solve(A, -(CAM.T + CAM.Y * 73.0)); return float(q[0]), -(28.0 - float(q[1])) * math.sqrt(2)
def lean(o, s=1):                                                                          # stand a flat piece (x, height, -t) up on the leaning face
    O0, ex, ey, ez = _ax(); k2 = ez.length_squared; c = math.sqrt(.5)
    for v in o.data.vertices: d = v.co - O0; h, t = d.dot(ey) / k2, -d.dot(ez) / k2; v.co = O0 + ex * (d.dot(ex) / k2) + ey * s * (45 + c * (h + t)) + ez * (28 + c * (h - t))
    return fix_(o)
def slp(P, h0, h1, m, s=1): return lean(yprism(tri([sl(*q) for q in P]), h0, h1, m), s)
def slt(st_, a, b, m, h, s=1): A, B = sl(*a), sl(*b); return lean(txm(st_, A, B, .1, m, h), s)
def txm(st_, A, B, Y, m, h):                                                               # lettering straight in mm on the side plane
    pa, pb = CAM.proj(A[0], Y, A[1]), CAM.proj(B[0], Y, B[1]); return txr(st_, tuple(pa[:2]), tuple(pb[:2]), Y, 1, m, h)
def fx(P, x=None): return [CAM.at_x(u, v, XF if x is None else x) for u, v in P]
def xp2(P, x0, x1, m): return [xprism(P, x0, x1, m), xprism([(-y, z) for y, z in P][::-1], x0, x1, m)]    # both halves
def cylx(y, z, x0, x1, r, m, c=1.0, n=48): return lathe3(at3(x0, y, z), at3(x1, y, z), [(0, 0), (0, r - c), (c / abs(x1 - x0), r), (1 - c / abs(x1 - x0), r), (1, r - c), (1, 0)], m, n)
def tread(P, Y, s, m, st=3.2, r=.75):                                                      # raised pip grid inside an outline: rubber and mesh pads
    Q = mx(P, Y); X_ = [q[0] for q in Q]; Z_ = [q[1] for q in Q]; V, F = [], []
    ins = lambda x, z: sum(((Q[i][1] > z) != (Q[i - 1][1] > z)) and x < (Q[i - 1][0] - Q[i][0]) * (z - Q[i][1]) / (Q[i - 1][1] - Q[i][1]) + Q[i][0] for i in range(len(Q))) % 2
    z, k = min(Z_), 0
    while z < max(Z_):
        x = min(X_) + (k % 2) * st / 2
        while x < max(X_):
            if all(ins(x + a, z + b) for a, b in ((r * 1.3, 0), (-r * 1.3, 0), (0, r * 1.3), (0, -r * 1.3))):
                n = len(V); V += [tuple(at3(x + r * f * math.cos(j * math.pi / 3), s * (Y + e), z + r * f * math.sin(j * math.pi / 3))) for f, e in ((1, -.3), (.62, .5)) for j in range(6)]; F += [(n + j, n + (j + 1) % 6, n + 6 + (j + 1) % 6, n + 6 + j) for j in range(6)] + [tuple(range(n + 6, n + 12))]
            x += st
        z += st * .87; k += 1
    return fix_(mat(_mesh('trd', V, F, m), m))
GDR = []
OC = [(8.3, 25.7), (22.0, 4.6), (22.0, -4.7), (8.3, -25.7)]                                # barrel: half of its eight-sided section
def ohw(z):
    if z > 25.7 or z < -25.7: return 0
    return float(_np.interp(z, [-25.7, -4.7, 4.6, 25.7], [8.3, 22.0, 22.0, 8.3]))
def osf(u, v):                                                                             # photo px -> (x, z) on the near skin of the barrel
    y = 22.0
    while y > 0:
        x, z = CAM.at_y(u, v, y)
        if y <= ohw(z): return x, z
        y -= .2
    return CAM.at_y(u, v, 8.3)
def ocut(o, P, y0, m): Q = tri([osf(*q) for q in P]); return cut(cut(o, yprism(Q, y0, 60, m)), yprism(Q, -60, -y0, m))
def onb(P, h, m, s, r=.35): return mat(tube_path('onb', [(lambda q: at3(q[0], s * (ohw(q[1]) + h), q[1]))(osf(*q)) for q in P], r, m, 6), m)
def cab(L, r, m, dk, both=True):                                                           # braided copper hose on both sides
    p = []
    for s in ((1, -1) if both else (1,)): q = braid(L, r, m, dk); q2 = flipy(braid([(*CAM.proj(CAM.at_y(u, v, y)[0], -y, CAM.at_y(u, v, y)[1]), -y) for u, v, y in L], r, m, dk)); p += [q, q2] if s > 0 else [flipy(q), flipy(q2)]
    return p
def flipy(o):
    for v in o.data.vertices: v.co.y = -v.co.y
    o.data.flip_normals(); return o
def pipe(L, r, m, s, n=12):
    C = smoothp([mir(Q3(*q), s) for q in L], 8); return mat(tube_path('pip', C, r, m, n), m)
def fit(A, B, r, prof, m, s, n=40): return lathe3(mir(Q3(*A), s), mir(Q3(*B), s), [(t, r * k) for t, k in prof], m, n)
_grab('hmr_parts.py', 'zprism')
zpr = zprism

_grab('anx_parts.py', 'crown', 'pill')

def arc(R, zc, n=12): return [(R * math.sin(math.pi / 2 * i / n), zc + R * math.cos(math.pi / 2 * i / n)) for i in range(1, n + 1)]
def SS(e=0): return hs([(10.4 + e * .7, 22.8 + e), (12.4 + e, 21.4 + e * .6), (13.8 + e, 11.6), (13.8 + e, -15.4), (12.6 + e, -18.8 - e * .5), (11.0 + e * .7, -19.6 - e)])                    # square barrel shroud: leaning roof facet, ridge, flat wall
def SC(e=0): return hs([(6 + e * .4, 34.2 + e), (9.8 + e * .7, 33.0 + e), (12.6 + e, 30), (13.6 + e, 25), (14.0 + e, 16), (14.2 + e, 8)])                                                     # top cover
def SE(e=0): return hs([(9.4 + e * .7, 24.6 + e), (10.8 + e, 22.6 + e * .5), (15.4 + e, 12.4), (15.8 + e, 10.4), (15.8 + e, -20), (14.2 + e, -29), (11.6 + e, -36 - e)])                         # eggshell side plates
def SF(e=0): return hs([(8 + e * .4, 31 + e), (11.4 + e * .6, 29.4 + e * .5), (15.6 + e, 11.4), (15.6 + e, -8), (13.6 + e, -24), (10 + e, -40)])                                                                       # bare steel box in front of the cylinder
def skin_(sec, P, Y, m, x0=20, x1=-900): return cut(xprism(sec, x0, x1, m), yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT')      # layer that follows the section, cut to a traced side outline
def groove(o, sec, P, Y, dep, m): c = cut(xprism(sec(4), 30, -900, m), xprism(sec(-dep), 40, -910, m)); return cut(o, cut(c, yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT'))
def widthx(o, L):                                                                          # half width scaled along the gun: L = [(x mm, factor)] front to back
    O0, ex, ey, ez = _ax(); k = ex.length_squared
    for v in o.data.vertices:
        d = v.co - O0; x = d.dot(ex) / k; f = L[0][1] if x >= L[0][0] else L[-1][1]
        for (a, fa), (b, fb) in zip(L, L[1:]):
            if b <= x <= a: f = fa + (fb - fa) * (a - x) / (a - b); break
        v.co += ey * (d.dot(ey) / k) * (f - 1)
    return o
ZC, RC = -15.0, 23.5                                                                       # cylinder axis height and radius
ZT = -32.6                                                                                 # lower tube axis height
def rp(L, r0, r1, m, a0=0.0):                                                              # radial prism on the cylinder: outline in (x mm, angle deg)
    V, F = [], []; Q = []
    for (xa, ta), (xb, tb) in zip(L, L[1:] + L[:1]):
        n = max(1, int(abs(tb - ta) / 4)); Q += [(xa + (xb - xa) * i / n, ta + (tb - ta) * i / n) for i in range(n)]
    n = len(Q)
    for r in (r0, r1): V += [tuple(at3(x, r * math.cos(math.radians(t + a0)), ZC + r * math.sin(math.radians(t + a0)))) for x, t in Q]
    F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    o = _mesh('rp', V, F, m); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return mat(o, m)
def patch(o, L, sd, Y, m, k=1.0, r=5):                                                     # chipped paint: ragged flakes laid on the real skin along a photo line
    R = random.Random(sd); T = tree(o); out = []; kk = (at3(1, 0, 0) - at3(0, 0, 0)).length
    for a, b in zip(L, L[1:]):
        for i in range(int(22 * k)):
            t = R.random(); c = (a[0] + (b[0] - a[0]) * t + R.gauss(0, 1.0), a[1] + (b[1] - a[1]) * t + R.gauss(0, .9)); q = R.uniform(.12, .55) * r * R.random(); n = R.randint(6, 9)
            H = [hit(T, c[0] + q * R.uniform(.7, 1.6) * math.cos(6.283 * j / n), c[1] + q * R.uniform(.3, .8) * math.sin(6.283 * j / n)) for j in range(n)]
            if any(h[0] is None for h in H) or max((h[0] - H[0][0]).length for h in H) > 5 * kk: continue
            for s in (1, -1): V = [tuple(mir(h[0] + h[1] * kk * (.05 + .003 * i), s)) for h in H]; out.append(mat(_mesh('pt', V, [tuple(range(n))] if s < 0 else [tuple(range(n))[::-1]], m), m))
    return out
def build_shroud():                                                                        # blue square shroud with three raked ports, sight fin and steel nose
    B, S, K, H, S2, G = M['blu'], M['stl'], M['blk'], M['drk'], M['stl2'], M['gun']; p = []; Y = 13.8
    P = [(20, 330), (286, 330), (292, 362.4), (314, 363), (334, 369.4), (350.6, 370), (356, 394.6), (357.6, 405), (372, 406.4), (373.4, 410), (268.5, 489.6), (200, 530), (20, 530)]
    o = skin_(SS(), P, Y, B, -1.4, -140); cav = xprism(hs([(8.6, 20.6), (10.8, 18.6), (11.4, 11), (11.4, -13), (9.8, -16.4), (8, -17)]), -7, -72, H); o = cut(o, xprism(hs([(8.0, 20.4), (10.2, 18.6), (11.0, 10.6), (11.0, -12.6), (9.4, -16), (7.6, -16.6)]), 6, -5.2, H)); o = cut(o, lx(0, 0, [(4, 0), (4, 9.2), (-10, 9.2), (-9, 0)], H, 48))
    o = cut(o, xprism([(-8, 17), (8, 17), (6.5, 11.4), (-6.5, 11.4)], 6, -9, H)); o = cut(o, xprism([(-6.5, -11.4), (6.5, -11.4), (7.4, -15), (-7.4, -15)], 6, -9, H)); o = cut(o, cav)
    SL = ([(78, 393.6), (81, 390), (92, 389.4), (96, 393.6), (112, 437), (110.4, 443.4), (103, 446.2), (97, 442.4)], [(106, 392), (109, 388.4), (119, 388), (123.4, 392), (140, 434), (138.2, 441), (130, 444.2), (123.6, 440.4)], [(133, 390), (136, 386.4), (146, 386), (150.4, 390), (168, 432), (166.2, 439), (158, 442.2), (151.6, 438.4)])
    for Q in SL: o = cut(o, yprism(tri(mx(cr(Q, 1, .18), Y)), -60, 60, H))
    o = tidy(o)
    PL = [(58.6, 379), (62, 385), (70, 455), (73, 461), (79, 463.4), (292, 443.8), (300, 441.6), (303, 436), (301.4, 400), (292, 362)]; o = bevel(o, .7, 2, 26); p.append(o); T = tree(o)
    for s in (1, -1):
        addp(p, lnC(T, PL, s, K, .34, .0, 5), lnC(T, [(178, 407.6), (292, 399.4), (299, 398.6)], s, M['bed'], .3, .0, 5), lnC(T, [(306, 398.8), (354, 395)], s, M['bed'], .3, .0, 5), lnC(T, [(62, 415.4), (80, 414.4)], s, M['bed'], .24, .0, 3), lnC(T, [(78, 507), (200, 495.4), (262, 489)], s, M['bed'], .22, .0, 5))
        bolt(77.6, 481.6, Y, 1.0, s, p, H)
        for Q in SL: p.append(rim(cr(Q, 1, .18) + [cr(Q, 1, .18)[0]], Y + .05, s, M['bed'], .16))
    p += patch(o, [(52, 383), (58, 378)], 1, Y, M['chp'], .8, 6) + patch(o, [(51, 412), (53, 440)], 21, Y, M['chd'], 1.6, 7) + patch(o, [(50, 410), (60, 412)], 22, Y, M['rst'], .8, 6) + patch(o, [(66, 502), (120, 500)], 23, Y, M['chd'], 1.2, 5) + patch(o, [(54, 412), (62, 414)], 2, Y, M['chp'], 1.6, 9) + patch(o, [(145, 494), (180, 490)], 3, Y, M['chp'], 1.6, 8) + patch(o, [(250, 447), (300, 432), (299, 408)], 4, Y, M['chp'], 1.5, 11) + patch(o, [(320, 398), (332, 397)], 5, Y, M['chp'], .9, 6)
    # steel nose lip and barrel inside
    q = cut(xprism(SS(-.3), -.7, -5, B), xprism(hs([(8.6, 20.8), (10.8, 18.9), (11.6, 10.6), (11.6, -12.8), (10, -16.4), (8, -17)]), 6, -8, H)); p.append(bevel(q, .5, 2, 28)); 
    p.append(lx(0, 0, [(-18, 0), (-18, 5.8), (-5.0, 5.8), (-4.2, 6.6), (-4.2, 8.0), (-5.4, 8.8), (-12, 8.8), (-12, 0)], G, 56)); p += [xprism([(q * 8.2, 1.2), (q * 9.9, 1.2), (q * 9.9, -1.2), (q * 8.2, -1.2)][::q], -5.6, -8, H) for q in (1, -1)]; p.append(lx(0, 0, [(-10, 0), (-10, 8.7), (-66, 8.7), (-66, 0)], S2, 48)) if 0 else None; p.append(lx(0, 0, [(-40, 0), (-40, 8.6), (-72, 8.6), (-72, 0)], H, 40)); p.append(lx(0, 0, [(-12, 0), (-12, 5.9), (-13.4, 5.9), (-13.4, 0)], K, 40))
    # sight fin on the roof
    q = cq([(76, 380), (107, 356.4), (110, 355), (186, 350.2), (190, 351.6), (196, 363), (204, 372), (150, 376)], 7.6, 6.6, 1.6, B, r=1.0); p.append(bevel(q, .5, 2, 28)); TF = tree(q)
    for s in (1, -1): addp(p, lnC(TF, [(80, 377), (108, 356.6), (186, 351.6)], s, M['bed'], .26, .0, 4)); 
    return J('Shroud', p)
def build_frame():                                                                         # bare steel: core rail, sloped vent tube, box, top strap, lower frame with the gear housing
    S, S2, K, H, G, D = M['stl'], M['stl2'], M['blk'], M['drk'], M['gun'], M['gyd']; p = []
    o = skin_(SS(-1.3), [(262, 330), (470, 330), (470, 440), (420, 490), (330, 520), (262, 520)], 13.8, S, -60, -190); p.append(bevel(tidy(o), .6, 2, 26)); T0 = tree(p[-1])
    o = skin_(SS(-.3), [(351.4, 371), (357, 394.6), (358.6, 405.4), (373, 407.2), (374.4, 410), (270, 490), (330, 486), (460, 372), (470, 355), (352, 366)], 13.8, S, -60, -200); p.append(bevel(tidy(o), .5, 2, 26)); T = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T, [(358, 395), (426, 391)], s, M['bed'], .3, .0, 4), lnC(T, [(352, 371.4), (357, 394)], s, M['bed'], .24, .0, 3))
    # sloped tube with an open scarfed mouth
    tb = lambda a, b, r, m: lathe3(at3(a, 0, 18.3 - (a + 124) * .096), at3(b, 0, 18.3 - (b + 124) * .096), [(0, 0), (0, r), (1, r), (1, 0)], m, 72); o = tb(-90, -186, 12.1, S); o = cut(o, tb(-80, -150, 9.6, H)); o = cut(o, yprism(tri(mx([(300, 300), (300, 372), (351, 371.6), (356, 367), (387, 336.4), (390, 334.2), (396, 300)], 4)), -40, 40, S)); p.append(bevel(tidy(o), .5, 2, 26)); p.append(tb(-138, -141, 9.8, K)); T2 = tree(o) if 0 else tree(p[-2])
    for s in (1, -1): addp(p, lnC(T2, [(364, 368.6), (456, 361)], s, K, .34, .0, 4))
    # steel box ahead of the cylinder: ridge, notch, thin lip
    P = [(647, 318), (690, 318), (694, 338), (709, 371.6), (711, 377), (710.6, 410.4), (690, 419.6), (676, 429), (668, 442), (662, 458), (656, 470), (650.5, 477), (661.5, 446), (663, 430), (663.6, 376.6), (652.6, 345), (647, 341)]
    o = skin_(SF(1.4), P, 17.0, S, -180, -300); o = tidy(o); p.append(bevel(o, .8, 3, 24)); T3 = tree(p[-1]); o = skin_(SF(-.6), [(690, 324), (712, 336), (720, 366), (717, 372), (714.6, 409), (700, 414), (690, 418), (680, 400)], 15.0, S, -200, -300); p.append(bevel(tidy(o), .5, 2, 26))
    for s in (1, -1): addp(p, lnC(T3, [(663, 373.4), (706, 371.6)], s, M['bed'], .34, .0, 4), lnC(T3, [(650, 339.6), (692, 338)], s, M['bed'], .22, .0, 4)); 
    for s in (1, -1): p += [txs('W-7', (672, 379.6), (692, 378.6), 17.05, s, D, 3.4, 1.1), txs('PROOF', (669, 384.6), (694, 383), 17.05, s, D, 2.6, 1.1)]
    # top strap over the cylinder and its rear shoulder
    o = cq([(690, 322), (712, 334), (736, 344), (752, 347), (877, 338), (878, 362), (876, 367), (852, 369.6), (846, 362), (839, 356), (720, 366), (712, 360)], 13.4, 13.4, 1.6, S, r=1.2); p.append(bevel(tidy(o), .7, 2, 26)); T4 = tree(p[-1])
    o = cq([(846, 342), (877, 339.4), (878, 361), (875, 366.6), (854, 368.4), (849, 352)], 15.0, 15.0, 2.2, S, r=1.2); p.append(bevel(o, .7, 3, 26))
    for s in (1, -1): addp(p, lnC(T4, [(752, 346.8), (846, 340.8)], s, M['bed'], .26, .0, 5), lnC(T4, [(750.6, 348), (751, 360)], s, K, .3, .0, 3))
    p.append(lx(0, 25.4, [(-304, 0), (-304, 8.4), (-334, 8.4), (-338, 6.6), (-339, 0)], S, 56)) ; q = cq([(780, 306), (800, 302), (850, 300.6), (858, 305), (864, 312), (866, 330), (780, 330)], 0, 7.4, 2.6, S, r=1.2); p.append(bevel(q, .8, 3, 26))
    p.append(xprism(hs([(9.4, 16), (9.4, 8.95)]), -258, -324, H)); p.append(xprism(hs([(7, 7), (9.6, 0), (11, -26), (11, -47)]), -250, -266.6, G)); p.append(lx(0, 0, [(-230, 0), (-230, 9), (-266.9, 9), (-266.9, 0)], M['stl2'], 48))
    p.append(xprism(hs([(9, 4), (9, -24)]), -205, -252, H))
    q = yprism([(-322.4, 28), (-338, 28), (-340, 12), (-354, 6.5), (-380, 4), (-388, -12), (-388, -30), (-396, -46), (-380, -58), (-356, -72), (-341, -66), (-336, -46), (-322.4, -42)], -9.6, 9.6, G); p.append(bevel(q, 1.6, 1, 28))
    # post between the tube seat and the cylinder window
    o = cq([(687, 416), (701, 410), (702, 430), (702, 476), (706, 487), (711, 494), (709.6, 505), (688, 508)], 10.6, 10.6, 1.4, S, r=1.0); p.append(bevel(o, .6, 2, 26)); TP = tree(p[-1])
    # lower frame plate
    Y = 14.4; P = [(541, 534.6), (541, 529), (556, 524.6), (640, 513), (700, 506.6), (709, 504.6), (711.6, 500), (712, 492), (742, 489), (746, 484.6), (792, 480), (836, 476.4), (852, 474), (872, 470), (872, 505), (850, 507.6), (752, 520.6), (746, 524), (743, 532), (741.6, 552), (738, 563.6), (726, 568.6), (700, 573.6), (693, 578), (690, 588.6), (660, 593.4), (626, 599.4), (617, 593), (607, 578), (598, 561), (588, 548), (572, 540)]
    o = cq(P, Y, Y, 3.2, S, r=1.4); o = widthx(o, [(Xp(541, 530, 0), .5), (Xp(575, 530, 6), .74), (Xp(622, 540, 12), 1.0), (Xp(850, 500, 14), 1.0)]); o = cut(o, lx(0, ZT, [(-100, 0), (-100, 14.0), (-255, 14.0), (-255, 0)], H, 72)); o = cut(o, lx(0, ZC, [(-262, 0), (-262, RC + 1.6), (-319, RC + 1.6), (-319, 0)], H, 96)); o = tidy(o)
    gc = (646, 555); o = cut(o, *[ycm(*CAM.at_y(*gc, Y), 10.6, s, Y - 4.6, Y + 9, H, 72) for s in (1, -1)]); p.append(bevel(tidy(o), .7, 2, 26)); T5 = tree(p[-1])
    for s in (1, -1):
        addp(p, lnC(T5, [(546, 534), (612, 524), (640, 520)], s, M['bed'], .26, .0, 4), lnC(T5, [(640, 512.4), (700, 506)], s, M['bed'], .3, .0, 4), lnC(T5, [(756, 520), (850, 508)], s, M['bed'], .3, .0, 5), lnC(T5, [(628, 599), (688, 589)], s, M['bed'], .22, .0, 4))
        bolt(628.6, 585.6, Y, 1.5, s, p)
        # latch box under the cylinder
        q = pl(cr([(743, 484), (747, 479.6), (791, 474.6), (791.4, 500), (788, 505.6), (756, 510), (750, 508), (744, 500)], 1, .2), Y + 1.4, 5, 1.0, S, s, .8); p.append(bevel(q, .5, 2, 28)); p.append(rim([(743, 483), (744, 500.6), (750, 509)], Y + 1.5, s, K, .3)); p.append(rim([(791.6, 475), (791.6, 501), (780, 507.6)], Y + 1.5, s, K, .3))
        q = pl(cr([(756, 501), (777, 497.6), (778, 508.6), (758, 511.8)], 1, .15), Y + 2.4, 3, .5, S2, s, .6); p.append(bevel(q, .4, 2, 28)); q = pl(cr([(779, 497.4), (789, 496), (789, 500), (780.6, 506.6)], 1, .15), Y + 1.7, 2, .3, K, s, .5); p.append(q)
        q = pl(cr([(746, 478), (791, 473.6), (791, 479), (747, 484)], 1, .15), Y + .4, 9, 1.4, S, s, .6); p.append(bevel(q, .5, 2, 28))
        # rear frame lug below the plate
        q = pl([(853.6, 456), (872, 453), (871, 483), (842, 489), (839, 487), (846, 480), (852, 470)], Y + .4, 9, 1.4, S, s, .8); p.append(bevel(q, .6, 2, 28)); p.append(rim([(842, 489.4), (871, 483.6)], Y + .45, s, M['bed'], .24))
        p += [txs('No 118', (806, 502), (822, 500), Y + .05, s, D, 3.0, 1.0)]
    # rear deck behind the hammer
    o = cq([(872, 340), (878, 344), (890, 351), (903, 365.6), (909, 360.6), (938, 360.4), (948, 364), (950, 368), (948, 374), (905, 384), (880, 384), (868, 372), (866, 350)], 0, 9.8, 2.2, S, r=1.2); o = cut(o, cq([(906, 352), (930, 352), (924, 366), (904, 368)], 0, 3.6, .4, H)); p.append(bevel(tidy(o), .7, 2, 26)); p.append(cq([(846, 372), (884, 372), (890, 448), (846, 452)], 0, 11.6, 1.6, G, r=1.2))
    return J('Frame', p)
def build_cover():                                                                         # blue top cover and eggshell side plates with vents
    B, E_, K, H, G, S, B2 = M['blu'], M['egg'], M['blk'], M['drk'], M['gyd'], M['stl'], M['bl2']; p = []
    P = [(497.4, 300), (800, 296), (806, 304), (822, 312.4), (832, 314.8), (870, 311.4), (874, 315), (875.4, 322), (877, 338.8), (752, 348), (735, 345.6), (712, 335), (691, 323), (647, 324.6), (645.6, 341.6), (640, 356), (440, 372), (457, 360.6), (490, 328)]
    o = skin_(SC(), P, 13.6, B, -100, -360); o = tidy(o); p.append(bevel(o, .5, 2, 24)); T = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T, [(770, 309), (773, 316), (771, 322), (755, 324), (750.6, 328), (750, 346)], s, K, .36, .0, 3), lnC(T, [(691, 323.4), (712, 335.4), (735, 346), (752, 348)], s, M['bed'], .3, .0, 4), lnC(T, [(754, 347.6), (876, 338.4)], s, M['bed'], .3, .0, 5), lnC(T, [(497, 319), (490, 328), (458, 360)], s, K, .34, .0, 4), lnC(T, [(806, 304.6), (822, 313), (832, 315.4), (868, 312)], s, M['bed'], .26, .0, 3))
    p += patch(o, [(494, 336), (520, 329)], 11, 13, M['chp'], 1.0, 6) + patch(o, [(845, 314), (871, 314), (874, 322)], 12, 13, M['chp'], 1.2, 7)
    # eggshell plate with a slot, a convex strip, a blue inlay and a vent grille
    Y = 15.8; P = [(306, 487.4), (325, 470), (342, 452.6), (430, 391), (457, 361.4), (645, 341.6), (651, 345), (662, 376.6), (661, 430), (659, 446), (648, 478.4), (608, 481.8), (600, 480), (572, 466.4), (560, 464.4), (345, 484.4)]
    o = skin_(SE(), P, Y, E_, -80, -280); o = tidy(o)
    SLT = [(495, 366), (498.4, 362), (616, 349.8), (627, 350.4), (631.4, 354), (638, 366.4), (634, 369.8), (504, 378), (499, 376)]
    o = groove(o, SE, SLT, Y - 1.4, 2.6, B2)
    BI = [(350.4, 466), (352, 460.6), (434, 400.6), (438, 399), (540, 393), (556, 391.6), (478, 418), (469.6, 424.6), (465.4, 436), (463.6, 459), (458, 463.8), (356, 473), (351.4, 471)]; o = groove(o, SE, BI, Y, 1.7, B)
    VI = [(477.6, 445), (478.4, 438), (485, 431.4), (583, 397.8), (589.6, 398.4), (592.4, 406), (590.4, 440), (584.6, 446.2), (488, 455), (480.4, 452)]; o = groove(o, SE, VI, Y, 2.0, G)
    for u, v, h in ((498, 440, 18), (518.4, 435.6, 24), (538.4, 430.6, 29.6), (558.4, 427.4, 35.4), (578.6, 423, 40)): o = groove(o, SE, pill((u + (h / 2 - 5.6) * .08, v - h / 2 + 5.6), (u, v + h / 2 - 5.6), 5.6), Y, 5.6, H)
    o = groove(o, SE, pill((645.6, 392), (655, 391.2), 2.5), Y, 2.4, H); o = tidy(o); p.append(bevel(o, .6, 2, 26)); T2 = tree(p[-1])
    for s in (1, -1):
        a, b = (442, 392), (656, 377.4); q = solid([(440, 398.4), (446, 386.4), (655, 371.4), (658, 374), (657.6, 382.6), (560, 389.4), (440, 399.2)], Y, [(14, 13.4), (16.2, 13.0), (17.1, 11.2), (17.1, 8.6), (16.2, 6.6), (14, 6)], M['eg2']) if s > 0 else None
        if q: p.append(bevel(tidy(q), .5, 3, 24))
        addp(p, lnC(T2, SLT + SLT[:1], s, K, .2, .0, 4), lnC(T2, BI + BI[:1], s, K, .3, .0, 5), lnC(T2, VI + VI[:1], s, M['bed'], .24, .0, 4), lnC(T2, [(430, 391.6), (342, 453), (326, 469)], s, M['bed'], .22, .0, 5), lnC(T2, [(646, 342.6), (661.4, 377), (660.6, 430), (648, 478)], s, K, .34, .0, 4), lnC(T2, [(345, 484), (560, 464), (572, 466), (600, 479.6), (609, 481.4), (647, 478)], s, M['bed'], .2, .0, 5))
        for u, v, h in ((498, 440, 18), (518.4, 435.6, 24), (538.4, 430.6, 29.6), (558.4, 427.4, 35.4), (578.6, 423, 40)): Q = pill((u + (h / 2 - 5.6) * .08, v - h / 2 + 5.6), (u, v + h / 2 - 5.6), 5.8); p.append(rim(Q + Q[:1], Y - 1.98, s, G, .2))
        bolt(357.4, 464.4, Y - 1.7, 1.5, s, p, G); bolt(455, 455, Y - 1.7, 1.5, s, p, G)
        q = pl(cr([(325, 471), (328, 465), (341, 460.6), (343, 463), (344, 476), (340, 480), (327, 484), (325.4, 481)], 1, .2), Y + .5, 2, .6, S, s, .7); p.append(bevel(q, .4, 2, 28))
        p += [txs('FR.087 / O-TPP', (603, 437.4), (654, 433.4), Y + .05, s, K, 5.6, 1.25), txs('FIELD RELIABLE', (604, 447.4), (655, 443.4), Y + .05, s, K, 5.6, 1.25)]
        for j in range(3): p.append(txs(('REV C  LOT 22-6', 'BARREL SET CYC-4', 'CAL .50 CHECKED')[j], (404, 452.6 + j * 4), (438, 449.8 + j * 4), Y - 1.66, s, M['bed'], 2.4, 1.0))
    p += patch(o, [(602, 398), (608, 400)], 13, Y, M['chd'], .8, 5) + patch(o, [(556, 455), (566, 456), (590, 470)], 14, Y, M['chd'], 1.0, 7) + patch(o, [(628, 474), (646, 470)], 15, Y, M['rst'], .8, 6)
    # eggshell recoil plate with three bolts
    Y = 14.6; o = cq([(854.6, 371.4), (876, 370.6), (879.6, 374), (884, 379), (955, 371.4), (963, 369.6), (966.6, 376), (967.4, 388), (966, 404), (961.6, 424), (957, 434.6), (930, 446.6), (908.4, 461.4), (898, 455.4), (886, 451.4), (854, 454)], Y, Y, 2.4, E_, r=2.4); o = tidy(soft(o, 1.6, 20)); p.append(o); T3 = tree(o)
    for s in (1, -1):
        addp(p, lnC(T3, [(882, 380), (955, 372.4)], s, M['bed'], .22, .0, 4))
        for u, v in ((917.6, 405), (939, 407.4), (924, 426)): p += [disc(u, v, Y + .1, 2.7, 1.2, s, K, 36), disc(u, v, Y + .35, 2.3, 1.2, s, M['gun'], 36), disc(u, v, Y + .5, 1.3, 1.2, s, H, 24)]
    p += patch(o, [(955, 384), (961, 378), (958, 392)], 16, Y, M['chd'], 1.4, 8) + patch(o, [(893, 440), (909, 459)], 17, Y, M['chd'], 1.2, 5)
    return J('Cover', p)
def build_cylinder():                                                                      # six chambers, deep flutes, hook-shaped front reliefs, ratchet rim
    S, S2, K, H, D = M['cyl'], M['stl2'], M['blk'], M['drk'], M['gun']; p = []; xf, xr = -268.0, -317.6
    o = lx(0, ZC, [(xf, 0), (xf, 21.6), (xf - .8, 22.4), (xf - 3, RC), (xr + 7.4, RC), (xr + 7, RC - .5), (xr + 6.2, RC - .5), (xr + 5.8, RC), (xr + 1.6, RC - .2), (xr, RC - 1.8), (xr, 0)], S, 192)
    ch = lambda k: (15.2 * math.cos(math.radians(90 + 60 * k)), ZC + 15.2 * math.sin(math.radians(90 + 60 * k)))
    for k in range(6): y, z = ch(k); o = cut(o, lx(y, z, [(xf + 4, 0), (xf + 4, 6.0), (xr + 14, 6.0), (xr + 14, 0)], H, 40))
    for k in range(6):
        a = math.radians(60 * k); r = 29.5; y, z = r * math.cos(a), ZC + r * math.sin(a); x0, x1 = -270.5, -309.4; N = 10; pr = [(x0 - 9.5 * (1 - math.cos(math.pi / 2 * i / N)) if 0 else x0 - 7 + 7 * math.cos(math.pi / 2 * i / N), 9.5 * math.sin(math.pi / 2 * i / N)) for i in range(N + 1)] + [(x1 + 11 - 11 * math.sin(math.pi / 2 * i / N), 9.5 * (math.cos(math.pi / 2 * i / N)) ** .8) for i in range(1, N)] + [(x1, 0)]; o = cut(o, lx(y, z, pr, S, 56))
        o = cut(o, rp([(xf + 6, -11.5), (xf - 12.6, -11.5), (xf - 14.6, -10.4), (xf - 15.4, -8.4), (xf - 14.8, -6.4), (xf - 12.6, -4.6), (xf - 11.2, -2), (xf - 10.8, 1), (xf - 11.4, 3.6), (xf - 13.4, 5.4), (xf - 14, 7.4), (xf - 13.2, 9.8), (xf - 11.4, 11), (xf - 9.6, 11.5), (xf + 6, 11.5)], RC - 1.2, RC + 5, M['gun'], 30 + 60 * k))
        o = cut(o, rp([(xr + 11, -3.4), (xr + 6.8, -3.4), (xr + 6.8, 3.4), (xr + 11, 3.4)], RC - 1.0, RC + 4, D, 30 + 60 * k + 0))
    o = tidy(o); p.append(bevel(o, .45, 2, 26)); p.append(lx(0, ZC, [(xf + 3, 0), (xf + 3, 4.6), (xf + 2, 5.6), (xf - 4, 5.6), (xf - 4, 0)], S2, 40)); p.append(lx(0, ZC, [(xr + 2, 0), (xr + 2, 9), (xr - 2.6, 9), (xr - 3.2, 8.2), (xr - 3.2, 0)], S2, 6))
    for k in range(6): y, z = ch(k); p.append(lx(y, z, [(xf - 9, 0), (xf - 9, 1.6), (xf - 10.4, 4.4), (xf - 12, 5.9), (xr + 12, 5.9), (xr + 12, 0)], M['brs'], 28))
    f = lx(0, ZC, [(xf + .35, 0), (xf + .35, 21.0), (xf - .4, 21.4), (xf - .4, 0)], M['gyd'], 96)
    for k in range(6): y, z = ch(k); f = cut(f, lx(y, z, [(xf + 4, 0), (xf + 4, 6.0), (xf - 6, 6.0), (xf - 6, 0)], H, 40))
    p.append(f); return J('Cylinder', p)
def weave(L, r, m, dk):                                                                    # woven sleeve: soft black core with two families of fine crossing threads
    A = [at3(*(lambda q: (q[0], y, q[1]))(CAM.at_y(u, v, y))) for u, v, y in L]; C = smoothp(A, 7); k = (at3(1, 0, 0) - at3(0, 0, 0)).length; out = [mat(tube_path('bc', C, r, dk, 12), dk)]; N = None; D = 0; fr = []
    for i, c in enumerate(C):
        t = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); N = (t.orthogonal() if N is None else N - t * N.dot(t)).normalized(); D += (c - C[i - 1]).length / k if i else 0; fr.append((c, N.copy(), t.cross(N), D))
    for h in range(8):
        for g in (1, -1): ph = 2 * math.pi * h / 8; out.append(mat(tube_path('bs', [c + (n * math.cos(ph + g * d * .2) + b * math.sin(ph + g * d * .2)) * r * k for c, n, b, d in fr], .42, m, 3), m))
    return join('brd', out)
def build_tube():                                                                          # lower recoil tube, collars, black cradle, braided hoses
    S, S2, K, H, D, PB = M['slv'], M['stl2'], M['blk'], M['drk'], M['gun'], M['ply']; p = []; x = lambda u, v=520, y=11: Xp(u, v, y)
    o = lx(0, ZT, [(x(71) , 0), (x(71), 7.6), (x(71) - .8, 8.8), (x(78), 9.4), (x(81), 9.4), (x(82), 11.0), (x(203), 11.6), (x(205), 10.6), (x(208), 10.6), (x(210), 11.8), (x(216), 11.8), (x(217), 10.8), (x(219), 10.8), (x(220), 12.2), (x(262), 12.4), (x(436), 12.8), (x(508), 12.8), (x(512), 12.2), (x(546), 12.2), (x(548), 11.2), (x(550), 11.2), (x(551), 12.8), (x(558), 12.8), (x(560), 11.6), (x(568), 11.8), (x(640), 12.2), (x(662), 12.6), (x(664), 11.4), (x(670), 11.4), (x(671), 13.6), (x(681), 13.6), (x(683), 12.6), (x(690), 10), (x(692), 0)], S, 96)
    o = cut(o, lx(0, ZT, [(8, 0), (8, 6.0), (x(80), 6.0), (x(80), 0)], H, 48)); WN = [(169.6, 511.0), (195.6, 507.8), (196.6, 518.6), (171, 522)]; o = cut(o, *[yprism(tri(mx(WN, 10.6)), min(s * 8.4, s * 20), max(s * 8.4, s * 20), D) for s in (1, -1)]); p.append(bevel(o, .3, 2, 30)); p.append(lx(0, ZT, [(x(74), 0), (x(74), 3), (x(77), 6.1), (x(82), 6.1), (x(82), 0)], D, 40)); T = tree(p[0])
    q = cq([(78, 540), (200, 526), (200, 560.4), (82, 574.4), (78, 566)], 7.4, 7.4, 1.6, S, r=.8); q = cut(q, lx(0, ZT, [(20, 0), (20, 10.4), (-120, 10.4), (-120, 0)], H, 56)); p.append(bevel(tidy(q), .5, 2, 28))
    for s in (1, -1):
        addp(p, lnC(T, [(91, 518.4), (92, 520), (95.6, 561.6), (97, 562.8), (160, 555.6), (161.6, 553), (160, 514), (158, 511.8), (92, 518.4)], s, K, .32, .0, 4), lnC(T, [(268, 503), (269, 540), (272, 542.6), (300, 538.8), (434, 522)], s, K, .32, .0, 5), lnC(T, [(268, 503), (298, 499), (352, 493)], s, K, .24, .0, 5), lnC(T, [(297, 501), (300, 538)], s, D, .3, .0, 4), lnC(T, [(353, 494), (355, 532)], s, D, .3, .0, 4), lnC(T, [(404, 490), (406, 526)], s, D, .34, .0, 4), lnC(T, [(572, 470), (571, 514)], s, D, .26, .0, 4))
        
    # black polymer cradle and collars
    ring = lambda ua, ub, r, m: lx(0, ZT, [(x(ua), 9), (x(ua), r - .8), (x(ua + 1.4), r), (x(ub - 1.4), r), (x(ub), r - .8), (x(ub), 9)], m, 80)
    p.append(ring(231, 258, 14.0, PB)); p.append(ring(434, 506, 14.4, PB)); p.append(ring(457, 489, 15.0, PB)); 
    q = cq([(224, 548), (258, 540), (440, 520), (498, 512), (503, 524), (500, 534), (494, 537.4), (232, 569.6), (227, 568), (225, 560)], 8.4, 8.4, 2.2, PB, r=1.2); q = cut(q, lx(0, ZT, [(20, 0), (20, 13.0), (-260, 13.0), (-260, 0)], H, 72)); p.append(bevel(tidy(q), .6, 2, 28)); q = cq([(214.6, 554), (228, 552.6), (229, 567), (219, 568.4), (216, 563)], 7.0, 7.0, 1.4, S, r=1.0); p.append(q)
    for s in (1, -1): q = pl(cr([(461, 489.4), (486, 486), (488, 513), (463, 517)], 1, .1), 15.7, 7, .6, PB, s, .6); p.append(bevel(q, .5, 2, 28)); p.append(rim([(461, 489.4), (486, 486), (488, 513), (463, 517), (461, 489.4)], 15.75, s, K, .24)); p.append(rim([(236, 568), (494, 536)], 7.2, s, M['gyd'], .24))
    for u in (553, 556): p.append(lx(0, ZT, [(x(u), 11), (x(u), 13.0), (x(u) - .6, 13.0), (x(u) - .6, 11)], S2, 72))
    q = cq([(504, 522), (548, 516), (548, 528), (530, 533), (508, 531)], 6.6, 6.6, 1.4, S, r=1.0); q = cut(q, lx(0, ZT, [(20, 0), (20, 11.6), (-260, 11.6), (-260, 0)], H, 56)); p.append(bevel(tidy(q), .5, 2, 28))
    for y0, L in ((0, [(560, 460, 11.6), (566, 474, 13.4), (577, 500, 15.0), (592, 522, 16.4), (612, 538, 16.6), (627, 545, 16.4)]), (1, [(570, 460, 10.4), (580, 482, 12.6), (592, 500, 14.6), (612, 507.6, 15.6), (640, 515, 16.0), (664, 523.4, 16.0)])):
        q = weave(L, 3.0, M['hos'], K); m2 = _dup2(q)
        for v in m2.data.vertices: v.co = mir(v.co, -1)
        m2.data.flip_normals(); p += [q, m2]
    return J('Tube', p)
def build_gear():                                                                          # side mechanism: toothed wheel in its well, crank arm, link, lever and blue latch
    S, S2, K, H, D, B = M['stl'], M['stl2'], M['blk'], M['drk'], M['gun'], M['bl2']; p = []; Y = 14.4
    arm = lambda A, C, ra, rc, y, th, m, s: pl(hull_([(A[0] + ra * math.cos(t), A[1] + ra * math.sin(t)) for t in [math.pi * i / 10 for i in range(20)]] + [(C[0] + rc * math.cos(t), C[1] + rc * math.sin(t)) for t in [math.pi * i / 10 for i in range(20)]]), y, th, .5, m, s, .2)
    for s in (1, -1):
        p.append(ycm(*CAM.at_y(646, 555, Y), 4, s, Y - 9, Y - 3, D, 32)); p.append(gear(646, 556, Y - 1.4, 9.2, 24, 1.5, s, S2, 2.6)); p.append(disc(646, 556, Y - 1.1, 6.6, 1.2, s, D, 48)); p.append(disc(646, 556, Y - .7, 5.6, 1.2, s, S, 48)); c = CAM.at_y(646, 555, Y); p.append(mat(tube_path('rg', [at3(c[0] + 10.8 * math.cos(q), s * (Y + .02), c[1] + 10.8 * math.sin(q)) for q in [2 * math.pi * i / 48 for i in range(49)]], .3, M['bed'], 6), M['bed']))
        # crank with its hose clamp
        q = arm((648.4, 558), (632, 545), 9.0, 5.6, Y + 1.9, 3.2, S, s); p.append(bevel(q, .5, 2, 28)); 
        for r, m, y in ((3.6, S, 2.5), (2.6, K, 2.65), (2.2, S2, 3.3)): p.append(disc(649.6, 557.6, Y + y, r, 2.4, s, m, 40))
        q = pl(cr([(624, 540), (629, 535), (640, 544), (633, 553), (622, 548)], 1, .15), Y + 3.6, 5, .8, S, s, .6); p.append(bevel(q, .5, 2, 28)); q = pl(cr([(661, 518), (675, 522), (674, 534), (659, 530)], 1, .15), Y + 3.4, 5, .8, S, s, .6); p.append(bevel(q, .5, 2, 28)); p.append(rim([(667, 519.6), (666, 532)], Y + 3.5, s, K, .3))
        # link with two bosses
        q = pl([(678, 536), (681, 546), (676, 556), (668, 562), (666, 572), (676, 576), (681, 566), (686, 555), (689, 545), (692, 536), (688, 528), (680, 528)], Y + 1.6, 3.4, .5, S, s, .6); p.append(bevel(q, .5, 2, 28))
        for (u, v), r in (((685, 533), 3.5), ((672, 569), 3.7)):
            for f, m, y in ((1, S, 2.4), (.76, K, 2.55), (.62, S2, 3.2), (.26, K, 3.3)): p.append(disc(u, v, Y + y, r * f, 2.4, s, m, 40 if f > .3 else 6))
        # lever over the blue latch
        q = pl([(706, 571), (712, 544), (724, 521), (733, 509), (748, 502), (757, 503.4), (756, 510), (748, 518), (742, 531), (738, 548), (735, 566)], Y + 1.4, 3, .7, B, s, .8); p.append(bevel(q, .5, 2, 28)); q = pl([(732, 513), (747, 505), (753, 506), (744, 517), (737, 530), (731, 522)], Y + 2.3, 2, .5, B, s, .7); p.append(bevel(q, .4, 2, 28))
        q = arm((724.6, 551.6), (695, 550), 11.4, 4.0, Y + 3.4, 3.2, S, s); p.append(bevel(q, .5, 2, 28))
        for r, m, y in ((3.1, K, 3.5), (2.7, S2, 4.2)): p.append(disc(725.4, 551.6, Y + y, r, 2.4, s, m, 40))
    return J('Gear', p)
def hull_(P):                                                                              # convex outline
    P = sorted(set((round(a, 3), round(b, 3)) for a, b in P)); cr_ = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); out = []
    for R in (P, P[::-1]):
        h = []
        for q in R:
            while len(h) > 1 and cr_(h[-2], h[-1], q) <= 0: h.pop()
            h.append(q)
        out += h[:-1]
    return out
def build_trigger():
    P = [(790, 505), (821, 503), (821, 522), (816, 542), (808, 560), (798, 575), (790, 581), (783.4, 577.4), (784, 573), (792, 563), (798.6, 549), (799, 537), (793, 525)]; o = cq(cr(P, 1, .25), 0, 3.4, 1.0, M['stl'], r=1.0); return J('Trigger', [soft(o, .8, 24)])
def build_hammer():
    S = M['gun']; P = [(884, 352), (890, 347), (896, 341), (906, 335.6), (916, 333.4), (917.4, 336), (909, 344), (903, 354), (901, 362), (900, 380), (884, 380)]; o = cq(P, 0, 3.8, 1.0, S, r=1.0); p = [soft(o, .7, 24)]
    for i in range(6): t = i / 5; a = Xp(894 + 14 * t, 343.4 - 6.4 * t, 0); z = Zp(894 + 14 * t, 344 - 6.4 * t, 0); p.append(rod(at3(a, -3.4, z + .2), at3(a, 3.4, z + .2), .45, M['stl2'], 8) if 0 else lathe3(at3(a, -3.4, z + .1), at3(a, 3.4, z + .1), [(0, 0), (0, .32), (1, .32), (1, 0)], M['stl'], 8))
    return J('Hammer', p)
def build_guard():                                                                         # open trigger guard with a front web
    S = M['stl']; P = [(672, 590), (690, 586), (692, 578), (700, 573), (728, 567), (738, 560), (742, 530), (750, 518), (850, 505), (851, 530), (851, 556), (847, 573), (835, 588), (818, 595.6), (800, 599.6), (715, 612.4), (703, 612.4), (689, 606), (678, 597)]; P = P[:9] + cr(P[8:18], 2, .28)[2:-1] + P[17:]
    o = cq(P, 4.6, 4.6, 1.2, S, r=1.2); H1 = [(694, 590), (696, 579), (701, 575.6), (724, 571), (756, 590.6), (757, 595), (752, 598), (712, 605), (703, 602)]; H2 = [(746, 540), (748, 533), (754, 529), (836, 519), (843, 526), (845, 540), (843, 560), (836, 575), (822, 585.6), (800, 591), (772, 593.6), (742, 568), (745, 552)]
    for Q in (H1, H2): o = cut(o, yprism(tri(mx(cr(Q, 1, .2), 4.6)), -40, 40, S))
    o = tidy(o); p = [soft(o, .9, 24)]; T = tree(p[0])
    for L in ([(676, 593), (694, 587), (704, 574), (730, 568)], [(752, 521), (849, 508)]):                     # mounting tongues running up inside the frame
        a = [CAM.at_y(u, v, 4.6) for u, v in L]; q = yprism([(x_, z_ - 1) for x_, z_ in a] + [(x_ + (5 if len(L) == 4 else 0), z_ + 9) for x_, z_ in a[::-1]], -4.0, 4.0, S); p.append(bevel(q, .6, 1, 28))
    for s in (1, -1): addp(p, lnC(T, [(700, 610.6), (715, 611), (800, 598), (834, 587)], s, M['bed'], .2, .0, 4))
    return J('Guard', p)
def slab_free(ROWS, pw, m, n=56, sub=5):                                                   # hand form: rounded sections between the traced front and back edges, smoothed along the length
    A = [CAM.at_y(*r[0], 0) + CAM.at_y(*r[1], 0) + (r[2],) for r in ROWS]; A = [tuple(2 * a - b for a, b in zip(A[0], A[1]))] + A + [tuple(2 * a - b for a, b in zip(A[-1], A[-2]))]; C = []
    for i in range(1, len(A) - 2):
        for j in range(sub + (i == len(A) - 3)): t = j / sub; C.append([.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*A[i - 1:i + 3])])
    V = []
    for fx_, fz, bx, bz, w in C:
        for i in range(n): t = 2 * math.pi * i / n; e = lambda q: math.copysign(abs(q) ** (2 / pw), q); g = e(math.cos(t)); V.append(tuple(at3((fx_ + bx) / 2 + (fx_ - bx) / 2 * g, w * e(math.sin(t)), (fz + bz) / 2 + (fz - bz) / 2 * g)))
    K_ = len(C); F = [(n * k + i, n * k + (i + 1) % n, n * k + n + (i + 1) % n, n * k + n + i) for k in range(K_ - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(n * (K_ - 1) + i for i in range(n))]
    return fix_(mat(_mesh('gf', V, F, m), m))
def build_grip():                                                                          # black rubber grip: neck, finger swell, raised textured palm panel, medallion
    R_, K, H, R2 = M['rub'], M['blk'], M['drk'], M['rb2']; p = []
    p.append(slab_free([((874, 436), (921, 436), 10.0), ((873, 449), (914, 449), 10.0), ((872, 470), (903, 474), 10.4), ((863, 494), (894, 500), 10.6), ((856, 520), (890, 527), 10.6), ((851, 546), (885, 549), 10.4), ((852, 557.4), (880, 559.6), 9.6), ((857, 563), (873, 564.4), 8.0)], 3.2, M['ply']))
    ROWS = [((908, 456), (961, 428), 9.6), ((900, 466), (963, 439), 10.6), ((889, 478), (966, 453.4), 12.4), ((881, 494), (971.4, 468), 13.6), ((876, 514), (980, 490), 14.4), ((873, 536), (988.6, 514), 14.8), ((871.6, 554), (997, 537), 14.9), ((869, 570), (1004, 555), 14.9), ((866, 588), (1010, 576), 15.0), ((867, 606), (1017, 599), 15.0), ((879, 619), (1023, 620), 15.0), ((891.6, 640), (1024.4, 634), 15.2), ((898.6, 660), (1024, 645.4), 15.4), ((903.6, 679), (1022, 654.6), 15.4), ((905.4, 695), (1017, 663), 15.0), ((910, 706), (1007, 671), 14.0), ((920, 712), (996, 680), 12.2)]
    o = slab_free(ROWS, 2.7, R_); p.append(o); T = tree(o)
    PN = [(977, 463), (985, 486), (1010, 551), (1036, 622), (1038, 640), (1034, 664), (1022, 666.6), (1000, 673.4), (985, 674.6), (975, 672), (969, 664), (958, 630), (948, 596), (940, 574), (934, 565), (924, 559.6), (912, 557), (904, 552), (902.4, 542), (906, 526), (916, 508), (934, 489), (952, 475), (966, 466)]
    q = decal(o, cr(PN, 1, .2), 13.4, R2, 1.7); q = bevel(tidy(q), .7, 2, 40); p.append(q); T2 = tree(q)
    for s in (1, -1):
        addp(p, lnC(T, [(975, 459), (964, 463.6), (950, 471.6), (932, 486), (913.6, 505.6), (903.4, 525), (899.6, 542), (902, 554), (911, 560), (924, 562.6), (932, 568), (937.4, 576), (945.4, 597), (955.4, 631), (966.4, 665.6), (974, 675), (986, 677.6), (1002, 676.4), (1020, 670)], s, K, .4, .0, 5), lnC(T2, [(950 + 11.6 * math.cos(t), 529 + 14 * math.sin(t)) for t in [2 * math.pi * i / 28 for i in range(29)]], s, K, .4, .16, 3), lnC(T2, [(950 + 8.4 * math.cos(t), 529 + 9.5 * math.sin(t)) for t in [2 * math.pi * i / 24 for i in range(25)]], s, K, .3, .12, 3))
    return J('Grip', p)
def build_optic():                                                                         # toothed rail and an open arched reflex sight on its riser
    G, K, H, S2, D = M['gu4'], M['blk'], M['drk'], M['stl2'], M['opt']; p = []; W = 11.4
    o = xprism(hs([(8.4, 39.6), (10.4, 38.0), (10.4, 36.4), (8.2, 34.2), (8.2, 30)]), Xp(501, 314, 4), Xp(797, 298, 8), G); o = cut(o, yprism(tri(mx([(480, 290), (480, 316), (497, 312), (510, 303), (530, 290)], 6)), -40, 40, G)); xa = Xp(497, 314, 4); o = widthx(o, [(xa, .5), (xa - 9, 1.0), (-400, 1.0)]); p_ = o
    for i in range(16):
        u = 530 + i * 19.0; a = Xp(u, 304, 8); w = 5.0
        if a - w > Xp(792, 298, 8): p_ = cut(p_, xprism(hs([(14, 46), (14, 37.4)]), a, a - w, K))
    p.append(bevel(tidy(p_), .4, 2, 28)); T = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T, [(511, 322), (680, 313)], s, M['gyd'], .24, .0, 6)); bolt(520, 316, 9.4, 1.1, s, p) if 0 else None
    # riser
    o = cq([(684, 291.4), (757, 286.6), (757.8, 302.4), (755, 304.6), (686, 309)], W + .4, W + .4, 1.2, D, r=1.0); p.append(bevel(o, .5, 2, 28)); o = cq([(676, 289.6), (770, 284), (770, 291), (676, 295)], 9.4, 9.4, 1.0, H, r=.8); p.append(o)
    # arched hood
    PS = [(683, 290), (683.6, 262), (687, 237), (687, 214), (703, 214), (706.6, 228), (709, 238), (714, 247), (722, 254.6), (732, 260.6), (742, 263), (742.6, 285.8), (700, 288.6)]
    zb = Zp(700, 288.4, W); zt = 68.2; ah = lambda R, zc, e=0: arc(R - e, zc, 16); OS = ah(W, zt - W); o = solid(PS, W, OS + [(W, zb - 1)], D)
    zw0, zw1 = Zp(682, 271.4, W), zt - 2.4; Rw = W - 2.2; w_ = arc(Rw, zw1 - Rw, 16) + [(Rw, zw0 + 1.4), (Rw - 1.4, zw0)]; o = cut(o, xprism(hs(w_), -200, -330, H)); o = soft(o, .7, 24); p.append(o); T = tree(o); xl = Xp(694, 250, W); OPX['x'] = xl; OPX['c'] = (0, (zw0 + zw1) / 2)
    q = cut(xprism(hs(arc(Rw - .1, zw1 - Rw, 16) + [(Rw - .1, zw0 + 1.4), (Rw - 1.4, zw0 - .1)]), xl + 1.0, xl - 1.4, K), xprism(hs(arc(Rw - 1.0, zw1 - Rw, 16) + [(Rw - 1.0, zw0 + 2.2), (Rw - 2, zw0 + 1.0)]), xl + 5, xl - 6, K)); p.append(q); GPN.append(xprism(hs(arc(Rw - .9, zw1 - Rw, 16) + [(Rw - .9, zw0 + 2.2), (Rw - 1.9, zw0 + .9)]), xl + .4, xl - .4, M['lens']))
    # rear electronics block
    o = cq([(738, 263), (780, 260.6), (785, 262.4), (785.4, 286), (782, 288.6), (742, 290)], 9.8, 9.8, 1.8, D, r=1.0); p.append(bevel(o, .6, 2, 26)); c = (Xp(752, 262, 0), 0); p.append(lathe3(at3(c[0], 0, Zp(752, 262, 5) - 2), at3(c[0], 0, Zp(752, 262, 5) + .7), [(0, 0), (0, 4.6), (1, 4.6), (1, 0)], K, 40)); p.append(lathe3(at3(c[0], 0, Zp(752, 262, 5) - 2), at3(c[0], 0, Zp(752, 262, 5) + .9), [(0, 0), (0, 3.4), (1, 3.0), (1, 0)], D, 6))
    q = cq([(746, 286), (770, 284.6), (770, 292), (746, 294)], 8.6, 8.6, .8, H, r=.8); p.append(q)
    for s in (1, -1):
        q = pl(cr([(696, 275), (698, 270.6), (730, 268), (734, 270.6), (734, 278), (731, 281.4), (700, 283.8), (696.6, 281.6)], 1, .2), W + .7, 2, .6, D, s, .8); p.append(bevel(q, .4, 2, 28)); Q = cr([(695, 275), (697.4, 269.8), (730.6, 267.2), (735, 270), (735, 278.6), (731.6, 282.2), (699.6, 284.6), (695.6, 282)], 1, .2); p.append(rim(Q + Q[:1], W + .1, s, K, .3))
        for u, v in ((705, 276), (725, 274.8)): p.append(disc(u, v, W + 1.1, 1.7, 1.2, s, G, 28)); p.append(disc(u, v, W + 1.2, .9, 1.2, s, H, 20))
        for u, v, r in ((689.4, 280.6, 1.0), (737.4, 279.2, 1.0), (747.4, 275, 1.4)): sc(u, v, W if u < 740 else 9.8, r, s, p)
        sc(692.6, 297.8, W + .4, 2.0, s, p); sc(750, 294.4, W + .4, 2.0, s, p); addp(p, lnC(T, [(684.4, 262), (687.4, 238)], s, M['bed'], .2, .0, 4))
    return J('Optic', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('cyx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#5a6b79', '#4e5e6b', {'metal': 0.35, 'rough': 0.46, 'wear': '#a9b1b8', 'edge': 1.5, 'dirt': 0.7, 'patch': 0.08}), ('bl2', '#383e43', '#2f3438', {'metal': 0.4, 'rough': 0.45, 'wear': '#98a2aa', 'edge': 1.2}), ('stl', '#8b8a84', '#777670', {'metal': 0.78, 'rough': 0.42, 'wear': '#c2bfb6', 'edge': 1.3, 'dirt': 0.75, 'patch': 0.12, 'rust': 0.12}), ('stl2', '#a2a19c', '#8f8e89', {'metal': 0.92, 'rough': 0.32, 'wear': '#e2e0d8'}), ('slv', '#a09e97', '#8b8982', {'metal': 0.85, 'rough': 0.38, 'wear': '#d0cdc2', 'edge': 1.1, 'dirt': 0.7, 'rust': 0.1}), ('cyl', '#8b8a86', '#767571', {'metal': 0.85, 'rough': 0.36, 'wear': '#c9c5b9', 'edge': 1.3, 'dirt': 0.7}), ('gun', '#4b4c4d', '#3e3f40', {'metal': 0.7, 'rough': 0.42, 'wear': '#a5a39b', 'edge': 1.2}), ('gyd', '#45484a', '#3a3d3f', {'wear': '#96958e', 'edge': 1.2}), ('gu4', '#5a5c5d', '#4c4e4f', {'metal': 0.6, 'rough': 0.46, 'wear': '#b0aea6', 'edge': 1.4}), ('opt', '#46494c', '#3a3d40', {'metal': 0.5, 'rough': 0.48, 'wear': '#8f9294', 'edge': 1.2}), ('blk', '#1a1b1c', '#141516', {'metal': 0.4, 'rough': 0.6, 'wear': '#4a4b4b'}), ('drk', '#141516', '#0f1011', {'metal': 0, 'rough': 0.9, 'wear': '#2a2b2b', 'edge': 0.3}), ('egg', '#aec3c1', '#9fb5b3', {'metal': 0.05, 'rough': 0.52, 'wear': '#6d6f69', 'edge': 1.2, 'dirt': 0.7, 'patch': 0.05}), ('eg2', '#b6cac8', '#a8bcba', {'metal': 0.05, 'rough': 0.5, 'wear': '#787a73', 'edge': 0.8, 'dirt': 0.5}), ('ply', '#27292a', '#1f2122', {'metal': 0.1, 'rough': 0.62, 'wear': '#5c5f60', 'edge': 0.9}), ('rub', '#2b2d2f', '#232527', {'metal': 0.03, 'rough': 0.72, 'wear': '#4a4d4e', 'edge': 0.6}), ('rb2', '#313436', '#292c2d', {'metal': 0.03, 'rough': 0.7, 'wear': '#4a4d4e', 'edge': 0.4}), ('hos', '#26292c', '#1d2022', {'metal': 0.05, 'rough': 0.7, 'wear': '#4a4e51', 'edge': 0.5}), ('brs', '#9c8152', '#82693f', {'metal': 0.85, 'rough': 0.38, 'wear': '#e2c88a'}), ('chp', '#8d8f8d', '#6c6d6a', {'metal': 0.6, 'rough': 0.5, 'wear': '#b9b8b0'}), ('chd', '#5f5c55', '#4b4842', {'metal': 0.4, 'rough': 0.6, 'wear': '#8c887c'}), ('rst', '#7a4a2c', '#5d3720', {'metal': 0.05, 'rough': 0.8, 'wear': '#a26a40'}), ('bed', '#b6b9b7', '#a3a6a4', {'metal': 0.6, 'rough': 0.42, 'dirt': 0.15}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 99400 + i, **k)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('cyx_frs_gls', '#8fb4cc', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR)]
    for n, f in (('Shroud', build_shroud), ('Frame', build_frame), ('Cover', build_cover), ('Cylinder', build_cylinder), ('Tube', build_tube), ('Gear', build_gear), ('Trigger', build_trigger), ('Hammer', build_hammer), ('Guard', build_guard), ('Grip', build_grip), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('OpticGlass', GPN),):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 940, 560); pr('TRIG', 794, 560); pr('FORE', 350, 560); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'CYCLONE', {}, {'Trigger': at3(Xp(805, 512), 0, Zp(805, 512)), 'Hammer': at3(Xp(892, 378), 0, Zp(892, 378)), 'Cylinder': at3(-292, 0, ZC)})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
