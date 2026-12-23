# DOGGYSHOT coil SMG (game id dog, build id dgx). Traced through the photo camera (refcam/dgx_vp.py) on Rare Grade/Doggyshot.jpg. Maker words and marks are our own.
# Moving: Mag, Trigger. Glow: OrangeRing, PlasmaRods.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'dgx_vp.py'\""))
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


PLR, PLT = [], []
def SU(e=0): return hs([(8 + e * .4, 55.6 + e), (14 + e * .7, 54.8 + e), (18.6 + e, 50), (22.8 + e, 33.2), (24.8 + e, 25), (25.4 + e, 8), (25.2 + e, -34), (23.4 + e, -46), (19.6 + e * .8, -57 - e * .5), (15 + e * .5, -61 - e)])        # receiver and handguard: leaning roof wall, fold, broad waist, tucked belly
def ST(e=0): return hs([(6 + e * .4, 37.2 + e), (11 + e * .7, 36.0 + e * .8), (18.2 + e, 27), (18.2 + e, -34), (14.4 + e, -124), (10 + e * .6, -128 - e)])               # stock and magazine well
def SK(e=0): return hs([(15.6 + e, -26), (12.4 + e, -163), (8.6 + e * .6, -169.8 - e)])                                                                 # black skeleton frame
def spl_(P, n=6):                                                                          # smooth curve through traced points
    P = [(P[0][0] * 2 - P[1][0], P[0][1] * 2 - P[1][1])] + list(P) + [(P[-1][0] * 2 - P[-2][0], P[-1][1] * 2 - P[-2][1])]; o = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]): o += [tuple(.5 * (2 * b[k] + (c[k] - a[k]) * q + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * q * q + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * q ** 3) for k in (0, 1)) for q in [i / n for i in range(n)]]
    return o + [P[-2]]
def skin_(sec, P, Y, m, x0=20, x1=-900): return cut(xprism(sec() if callable(sec) else sec, x0, x1, m), yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT')      # layer that follows the section, cut to a traced side outline
def groove(o, sec, P, Y, dep, m): c = cut(xprism(sec(5), 30, -900, m), xprism(sec(-dep), 40, -910, m)); return cut(o, cut(c, yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT'))
def flare(o, L, Y, d, w, m, k=6, A=50):                                                    # rounded scoop round an opening that meets the wall in a crisp crease, so big flat walls shade cleanly
    P = [Vector((a, b)) for a, b in mx(cr(L, 2, .22), Y)]; n = len(P); ar = sum(P[i].x * P[(i + 1) % n].y - P[(i + 1) % n].x * P[i].y for i in range(n)); g = 1 if ar > 0 else -1
    N = [Vector((q.y, -q.x)) * g for q in [(P[(i + 1) % n] - P[i - 1]).normalized() for i in range(n)]]; N = [(N[i - 1] + N[i] * 2 + N[(i + 1) % n]).normalized() for i in range(n)]; A = math.radians(A); lv = [(w * (1 - math.cos(A * j / k)) / (1 - math.cos(A)), Y - d + d * math.sin(A * j / k) / math.sin(A)) for j in range(k + 1)]; lv.append((lv[-1][0] + 6 * (lv[-1][0] - lv[-2][0]) / (lv[-1][1] - lv[-2][1]) * .5, Y + 3))
    for s in (1, -1):
        V = [tuple(at3((P[i] + N[i] * e).x, s * y, (P[i] + N[i] * e).y)) for e, y in lv for i in range(n)]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(lv) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(lv) - 1) * n, len(lv) * n))]
        b = fix_(mat(_mesh('flr', V, F, m), m)); bm = bmesh.new(); bm.from_mesh(b.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bm.to_mesh(b.data); bm.free(); cut(o, b)
    return o
def slope(T0, T1, L, w, m, k=5):                                                           # sloped shoulder of a pressed recess: from the skin down to the floor, w photo px wide
    P = []; 
    for a, b in zip(L, L[1:] + L[:1]): n = max(1, int(math.dist(a, b) / k)); P += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    n = len(P); ar = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); g = 1 if ar > 0 else -1; A, B = [], []; kk = (at3(1, 0, 0) - at3(0, 0, 0)).length
    for i in range(n):
        a, b = P[i - 2], P[(i + 2) % n]; d = Vector((b[0] - a[0], b[1] - a[1])).normalized(); N = Vector((d.y, -d.x)) * g; h0 = hit(T0, P[i][0] + N.x * .6, P[i][1] + N.y * .6); h1 = hit(T1, P[i][0] - N.x * w, P[i][1] - N.y * w); A.append(None if h0[0] is None else h0[0] + h0[1] * .06 * kk); B.append(None if h1[0] is None else h1[0] + h1[1] * .06 * kk)
    out = []
    for s in (1, -1):
        V, F, ix = [], [], {}
        def vi(k_, i, x):
            if (k_, i) not in ix: ix[(k_, i)] = len(V); V.append(tuple(mir(x, s)))
            return ix[(k_, i)]
        for i in range(n):
            j = (i + 1) % n; q = [A[i], A[j], B[j], B[i]]
            if any(x is None for x in q) or max((q[0] - q[2]).length, (q[1] - q[3]).length) > (w * .5 + 8) * kk: continue
            F.append((vi(0, i, A[i]), vi(0, j, A[j]), vi(1, j, B[j]), vi(1, i, B[i]))[::s * g])
        out.append(mat(_mesh('slp', V, F, m), m))
    return out
def patch(o, L, sd, Y, m, k=1.0, r=5):                                                     # chipped paint: ragged flakes laid on the real skin along a photo line
    R = random.Random(sd); T = tree(o); out = []; kk = (at3(1, 0, 0) - at3(0, 0, 0)).length
    for a, b in zip(L, L[1:]):
        for i in range(int(22 * k)):
            t = R.random(); c = (a[0] + (b[0] - a[0]) * t + R.gauss(0, 1.0), a[1] + (b[1] - a[1]) * t + R.gauss(0, .9)); q = R.uniform(.12, .55) * r * R.random(); n = R.randint(6, 9)
            H = [hit(T, c[0] + q * R.uniform(.7, 1.6) * math.cos(6.283 * j / n), c[1] + q * R.uniform(.3, .8) * math.sin(6.283 * j / n)) for j in range(n)]
            if any(h[0] is None for h in H) or max((h[0] - H[0][0]).length for h in H) > 5 * kk: continue
            for s in (1, -1): V = [tuple(mir(h[0] + h[1] * kk * (.05 + .003 * i), s)) for h in H]; out.append(mat(_mesh('pt', V, [tuple(range(n))] if s < 0 else [tuple(range(n))[::-1]], m), m))
    return out
def wrap(a, b, n=14): return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
def pc(c, r, a0, a1, n=24): return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]       # arc in photo px, angle up from the +u axis
def pebble(T, P, m, sd, n, r0=.35, r1=.75):                                                # moulded pebble grain on a rubber pad
    R = random.Random(sd); xs = [q[0] for q in P]; ys = [q[1] for q in P]; k = (at3(1, 0, 0) - at3(0, 0, 0)).length; V, F = [], []
    for i in range(n):
        u, v = R.uniform(min(xs), max(xs)), R.uniform(min(ys), max(ys))
        if not ins2(P, u, v): continue
        h = hit(T, u, v)
        if h[0] is None: continue
        t1 = h[1].orthogonal().normalized(); t2 = h[1].cross(t1); rr = R.uniform(r0, r1) * k; w = R.uniform(0, 3); e = R.uniform(.6, 1)
        for s in (1, -1):
            b = len(V); V += [tuple(mir(h[0] - h[1] * .05 * k + (t1 * math.cos(q + w) + t2 * math.sin(q + w) * e) * rr, s)) for q in [2 * math.pi * j / 5 for j in range(5)]] + [tuple(mir(h[0] + h[1] * .34 * k, s))]; F += [((b + j, b + (j + 1) % 5, b + 5) if s > 0 else (b + (j + 1) % 5, b + j, b + 5)) for j in range(5)]
    return mat(_mesh('peb', V, F, m), m)
RC_ = (644, 310)                                                                           # centre of the orange ring in the photo
TRIM = [(468, 233), (508, 233), (513, 229), (520, 217.6), (526, 216), (554, 216), (560, 219), (567, 226), (650, 226), (672, 230.6), (690, 240), (706, 256), (718, 277), (724, 300), (724, 322), (718, 345), (704, 367), (684, 384), (655, 395), (571, 395), (562, 402.6), (521, 402.6), (508, 388), (468, 388)]
TRS = TRIM[:9] + spl_(TRIM[9:19]) + TRIM[19:]
def build_brake():                                                                         # muzzle brake with crossed ribs, hex nut and collar
    G, S, K, H, S2 = M['gun'], M['stl'], M['blk'], M['drk'], M['stl2']; p = []; u = lambda q: Xp(q, 312, 0)
    o = lx(0, 0, [(u(42), 9.6), (u(42), 14.0), (u(50), 16.2), (u(133), 16.4), (u(137), 14.6), (u(137), 0), (u(127), 0), (u(127), 9.6)], G, 64); o = tidy(o)
    N1 = [(30, 300), (50, 303.6), (62, 306.6), (72, 305.6), (84, 301.6), (108, 309.6), (109, 316), (84, 323.4), (70, 318.6), (58, 318), (44, 322.4), (30, 324)]; UP = [[(63, 283.4), (117, 283.4), (96, 291.4), (84, 292), (72, 289.6)], [(101, 297), (121, 288), (122.6, 290), (122, 296.6), (116, 302)]]
    LO = [[(63, 341), (117, 341), (98, 331), (88, 330), (74, 335)], [(101.6, 329), (121, 337), (122.4, 334), (121, 325), (116, 320.6)]]; W = lambda P: [CAM.at_y(a, b, 0) for a, b in P]
    for P in [N1] + UP + LO: q = W(P); o = cut(o, yprism(tri(q), -40, 40, H)); o = cut(o, zpr([(x_, z_) for x_, z_ in q], -40, 40, H)) if P is N1 else o
    p.append(bevel(tidy(o), .4, 2, 32)); p.append(lx(0, 0, [(u(120), 0), (u(120), 6.0), (u(126.5), 6.0), (u(126.5), 9.9), (u(129), 9.9), (u(129), 0)], K, 40))
    p.append(lx(0, 0, [(u(134), 0), (u(134), 14.2), (u(143), 14.2), (u(143), 0)], G, 56)); p.append(bevel(lx(0, 0, [(u(140.6), 0), (u(140.6), 15.0), (u(144), 17.6), (u(154), 17.6), (u(157), 15.0), (u(157), 0)], S, 6), .5, 2, 25)); p.append(lx(0, 0, [(u(156), 0), (u(156), 14.6), (u(158), 16.0), (u(160), 14.0), (u(166), 14.0), (u(168), 14.8), (u(174), 14.8), (u(174), 0)], G, 56))
    p.append(lx(0, 0, [(u(190), 0), (u(190), 15), (u(196), 17.8), (u(200), 17.8), (u(201), 14.4), (u(215), 14.4), (u(216), 18.6), (u(219), 18.6), (u(219), 0)], S, 64)); return J('Brake', p)
def build_shell():                                                                         # blue receiver and handguard with the big side window, vents, panel lines
    B, B2, K, H, G, D = M['blu'], M['bl2'], M['blk'], M['drk'], M['gun'], M['gyd']; p = []; Y = 25
    P = [(171.5, 208), (175, 199.6), (842, 199.6), (985.6, 239), (985.6, 352), (800, 352), (735, 384), (655, 394), (571, 394), (508, 387), (171.5, 387)]
    o = skin_(SU(), P, Y, B); WN = [(223, 232.6), (211, 243), (199.6, 257), (194.6, 276), (193, 292), (193, 328), (195.6, 340), (200, 350), (212, 362), (230.6, 377.6), (300, 378.6), (469, 378.6), (509, 388.6)]
    o = cut(o, yprism(tri(mx([(470, 233), (468, 232.6)] [:1] + WN[:12] + [(469, 387)] + TRIM[23:] + TRIM[22:0:-1], Y)), -60, 60, H))
    for a, b in ((239, 294.6), (321.6, 378), (404, 462)): o = cut(o, yprism(tri(mx(pill((a, 220), (b, 220), 5), 21)), -60, 60, H))
    o = tidy(o)
    o = groove(o, SU, cr([(806, 222), (855, 222), (855, 237), (806, 237)], 1, .2), 21, 1.3, B2); o = tidy(o); p.append(bevel(o, .8, 2, 26)); T = tree(p[-1])
    for s in (1, -1):
        addp(p, lnC(T, [(798.4, 200.6), (798.4, 245.6), (984, 245.6)], s, K, .34, .0, 5), lnC(T, [(735, 261.4), (984, 261.4)], s, M['bed'], .22, .0, 6), lnC(T, [(172, 205), (842, 205), (984, 243)], s, M['bed'], .2, .0, 6), lnC(T, cr([(806, 222), (855, 222), (855, 237), (806, 237)], 1, .2) + [(807, 222)], s, K, .34, .0, 3))
        p.append(txs('_', (811, 230.5), (838, 230.5), 21.4, s, M['wht'], 2, .6)) if 0 else None
        h = [hit(T, *q) for q in ((811, 226.4), (838, 226.4), (838, 229.4), (811, 229.4))]; k = (at3(1, 0, 0) - at3(0, 0, 0)).length; f = [tuple(mir(q[0] + q[1] * .1 * k, s)) for q in h]; p.append(mat(_mesh('bar', f, [(0, 1, 2, 3)[::s]], M['wht']), M['wht'])); addp(p, lnC(T, cr([(841, 226), (849, 226), (849, 230), (846, 232.6), (843.6, 232.6), (841, 230)], 1, .2) + [(842, 226)], s, M['wht'], .3, .0, 3))
        Q = [(985.6, 239), (985.6, 352)]; bolt(184, 226.6, 23.4, 2.4, s, p); bolt(957, 271, 24.9, 2.2, s, p, G); bolt(957, 334.4, 25.3, 2.2, s, p, G)
        txs2 = txs('FR-08 / LOT-12', (741, 303), (942, 303), 25.45, s, M['wht'], 11.4, 1.5); p.append(txs2); p.append(txs('PROPERTY OF FIELD LOGISTICS', (741, 318.4), (942, 318.4), 25.5, s, M['wht'], 5.4, 1.4))
        for u0, v0, v1, u1 in ((163, 205, 262, 176), (164, 366, 409, 176)): pass
        for a, b, d in ((236, 298, 0), (318.6, 382, 0), (400.6, 466, 0)): p.append(rim(pill((a + 4.6, 220), (b - 4.6, 220), 5.1) + pill((a + 4.6, 220), (b - 4.6, 220), 5.1)[:1], 20.45, s, M['bed'], .16))
    # dark steel lower beam of the window and the nose pads
    o = skin_(SU(.35), [(171, 352), (199, 349.6), (212, 362), (230.6, 377.6), (469, 378.6), (508, 388.4), (512, 392), (500, 392), (171, 386.6)], Y, M['gu3']); p.append(bevel(tidy(o), .5, 2, 26))
    for v0, v1 in ((205, 262), (366, 409)): q = cq(cr([(163, v0 + 3), (166, v0), (178, v0), (178, v1), (166, v1), (163, v1 - 4)], 1, .2), 15, 15, 3.4, K, r=1.0); p.append(bevel(q, .8, 2, 26))
    p += patch(p[0], [(560, 206), (680, 208)], 38, 20, M['bed'], .8, 4) + patch(p[0], [(174, 250), (178, 330)], 39, 25, M['bed'], .6, 4) + patch(o, [(172, 380), (172, 356)], 31, Y, M['bed'], .6, 5)
    q0 = p[0]; p += patch(q0, [(176, 208), (240, 206)], 32, 20, M['chd'], 1.8, 8) + patch(q0, [(700, 210), (745, 222)], 33, 20, M['bed'], 1.2, 7) + patch(q0, [(740, 262), (790, 268)], 34, 25, M['chd'], 1.0, 7) + patch(q0, [(978, 312), (962, 330)], 35, 25, M['chd'], 1.2, 8) + patch(q0, [(740, 344), (735, 330)], 36, 25, M['chd'], 1.0, 8) + patch(q0, [(845, 262), (950, 262)], 37, 25, M['chp'], 1.0, 4)
    return J('Shell', p)
def build_leg():                                                                           # blue lower beam, front leg, bottom bar and black foot
    B, K, H, G, D = M['blu'], M['blk'], M['drk'], M['gun'], M['gyd']; p = []; Y = 18
    P = [(171.5, 388), (507, 387.6), (521, 403), (562.6, 403), (571.4, 395.6), (655, 395.6), (684, 384.6), (704, 367.6), (715, 350), (985, 350), (985, 377), (762, 377), (734, 404)] + spl_([(632, 405), (612, 418), (597, 440), (595, 455), (603, 490)]) + [ (660, 591), (603, 616), (543, 480), (525, 449), (512, 432), (494, 418), (472, 409.6), (262, 409.6), (260, 429), (203, 429), (197, 437), (190, 452), (186, 454), (178, 454), (174.6, 449), (171.5, 425)]
    sec = lambda e=0: hs([(24.8 + e, 0), (24.6 + e, -42), (18.2 + e, -49.5), (14.4 + e, -152), (10.6 + e, -161)])
    o = skin_(sec, P, 20, B); o = tidy(o); p.append(bevel(o, .9, 2, 26)); T = tree(p[-1])
    for s in (1, -1):
        addp(p, lnC(T, [(634, 405.6), (614, 418), (599, 440), (597, 455), (605, 490), (660, 588)], s, M['bed'], .3, .0, 4), lnC(T, [(174, 389), (506, 388.6)], s, M['bed'], .3, .0, 6), lnC(T, [(200, 398.6), (470, 398.6), (500, 410), (520, 432)], s, M['bl2'], .3, .0, 5), lnC(T, [(985, 376), (764, 376), (735, 403), (636, 404.4)], s, K, .34, .0, 5))
        p.append(txs('FIELD-USE ONLY', (536, 415.4), (588, 415.4), 18.6, s, M['wht'], 4.0, 1.5))
    # under-rail in the beam
    o = xprism(hs([(9, -50), (11, -56), (11, -58), (8, -61), (8, -61)][:4]), Xp(198, 430, 0), Xp(262, 430, 0), K); 
    for i in range(4): a = Xp(205.4 + i * 19.0, 430, 0); o = cut(o, xprism([(-14, -58.6), (14, -58.6), (14, -70), (-14, -70)], a, a - 4.6, K))
    p.append(bevel(tidy(o), .3, 1, 28))
    # bottom bar
    o = skin_(lambda e=0: SK(e + 1.0), [(637, 603)] + spl_([(661, 591.4), (672, 611), (687, 627), (702, 634.4)]) + [ (842, 634.4), (936, 590.4), (945, 605), (851, 648), (838, 652), (660, 652)], 13, B); p.append(bevel(tidy(o), .8, 2, 26)); T2 = tree(p[-1])
    o = skin_(lambda e=0: SK(e + 1.8), [(562, 636), (603, 616.6), (636.6, 603.4), (659.4, 652), (576, 652), (570, 649.4)], 13.6, M['gu3']); p.append(bevel(tidy(o), 1.0, 2, 26)); T3 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T2, [(662, 593), (673, 612), (688, 628), (702, 635.6), (842, 635.6), (934, 592.6)], s, M['bed'], .3, .0, 4), lnC(T3, [(566, 635), (603, 618), (636, 604.6)], s, M['bed'], .34, .0, 4), lnC(T2, [(640, 606), (658, 650)], s, K, .36, .0, 4))
    p += patch(p[2], [(662, 640), (760, 645), (840, 645)], 47, 13, M['chd'], 1.2, 8) + patch(o, [(605, 628), (645, 640)], 48, 13, M['chp'], 1.2, 9) + patch(o, [(580, 640), (600, 645)], 41, 13, M['bed'], .8, 7) + patch(p[0], [(612, 575), (640, 590), (612, 606)], 42, 15, M['chd'], 2.2, 10) + patch(p[0], [(600, 470), (603, 495)], 43, 17, M['chd'], 1.2, 7) + patch(p[0], [(176, 392), (210, 394)], 44, 22, M['chd'], 1.4, 7) + patch(p[0], [(556, 420), (560, 470)], 45, 18, M['chd'], .7, 5)
    for q in p[1:]:
        pass
    p += patch(p[0], [(706, 380), (724, 392)], 46, 22, M['chd'], .8, 5); return J('Leg', p)
def build_frame():                                                                         # black skeleton frame: trigger window, hand hole, pistol grip, rear loop
    K, H, G, D, PB, R_ = M['blk'], M['drk'], M['gun'], M['gyd'], M['ply'], M['rub']; p = []; Y = 14.6
    P = spl_([(632, 406), (612, 419), (598.6, 440), (596.6, 455), (604.4, 490)]) + spl_([(662, 590), (675, 614), (690, 627), (704, 633.4)]) + [ (842, 633.4), (937, 589.4), (947, 605), (1038, 561), (1030, 539), (1046, 492), (1043, 478), (1012, 405), (1003, 389), (986, 378), (965, 372), (762, 372), (735, 404)]
    o = skin_(SK, P, Y, PB); 
    H1 = [(655, 422.6), (646, 425), (638, 432), (636, 440), (640, 455), (647, 468), (653, 474), (661, 476.4), (738, 476.4), (748, 474), (755, 465), (757, 452), (752, 433), (745, 424.6), (737, 422.6)]; H2 = [(674, 486), (663, 488), (655, 497), (653, 508), (700, 603), (712, 616), (728, 622.4), (800, 622.4), (811, 617), (815, 606), (811, 598), (789, 547), (782, 535.6), (773, 528), (773, 517), (775, 508), (771, 498), (764, 489), (752, 486)]; H3 = [(871, 408.6), (958, 408.6), (969, 411.6), (979, 421), (986, 434), (1009, 490), (1012, 498), (1007, 511), (997, 535), (985, 547), (937, 570), (922, 573.4), (910, 571), (901, 562), (897, 550), (880, 510), (858, 474), (847.6, 457), (845, 445), (846, 432), (852, 420), (861, 411.6)]
    for Q, w in ((H1, 2.4), (H2, 4.2), (H3, 4.6)): o = cut(o, yprism(tri(mx(cr(Q, 1, .2), Y)), -40, 40, PB)); o = flare(o, Q, 14.4, 6.5, w, PB)
    o = tidy(o); p.append(bevel(o, .7, 2, 28)); T = tree(p[-1])
    GP = [(783, 484), (785, 477.6), (790, 475.4), (821, 475.4), (832, 479.6), (839, 488), (868, 549), (871, 562), (867, 580), (862, 586), (818, 604.6), (811, 597), (789, 545), (783, 534), (790, 520), (783, 508)]
    q = cut(yprism(tri(mx(cr(GP, 1, .2), 15.4)), -40, 40, R_), xprism(hs([(17.4, -40), (17.0, -120), (13.6, -162)]), 0, -600, R_), op='INTERSECT'); q = bevel(tidy(q), 1.8, 3, 30); p.append(q); T2 = tree(q); p.append(pebble(T2, [(785, 480), (822, 478), (836, 488), (867, 552), (866, 578), (817, 600), (790, 545), (788, 532), (794, 520), (787, 508)], M['rb2'], 7, 1900))
    q = lx(0, 0, [(0, 0)], K, 6) if 0 else None
    for s in (1, -1):
        addp(p, lnC(T, cr(GP, 1, .2) + GP[:1], s, K, .4, .0, 4), lnC(T, [(612, 470), (640, 530), (676, 588), (690, 611)], s, G, .34, .0, 4), lnC(T, [(662, 590), (683, 582)], s, K, .4, .0, 3), lnC(T, [(1014, 495), (1043, 482)], s, M['bed'], .3, .0, 3), lnC(T, [(1014, 496.4), (1044, 483.6)], s, K, .4, .0, 3), lnC(T, [(928, 584), (992, 552), (1012, 530)], s, G, .34, .0, 4))
        for j in range(4): p.append(txs(('PAT. FIELD 734-08', 'KEEP CLEAR OF COIL', 'SER. DGX', 'QA 7')[j], (850, 609 - j * 3.4), (882 - j * 3, 594.6 - j * 3.4 + j * 1.35), 13.2, s, M['bed'], 1.8, 1.0)) if j < 2 else None
        p.append(txs('FIELD-USE ONLY', (769, 430), (820, 430), 15.75, s, M['wht'], 4.0, 1.5)); p.append(txs('SAFE', (815, 400.4), (826, 400.4), 15.5, s, M['wht'], 2.6, 1.2))
        # selector
        c = (780, 397.4); p.append(disc(*c, 15.2, 5.0, 2.4, s, K, 48)); p.append(disc(*c, 17.4, 4.0, 4, s, G, 48)); p.append(rim(pc(c, 6.4, 0, 360, 36), 17.5, s, M['bed'], .16)); q = pl(cr([(784, 392.4), (804, 394.4), (808, 396.4), (808, 400.6), (805, 402.6), (784, 402.8)], 1, .2), 17.0, 2.4, .5, G, s, .6); p.append(bevel(q, .4, 2, 28))
    p += patch(p[0], [(1000, 540), (1016, 560)], 51, 12, M['bed'], .9, 7) + patch(p[0], [(933, 385), (955, 392)], 52, 15, M['bed'], .7, 4) + patch(p[0], [(680, 584), (668, 588)], 53, 12, M['bed'], .7, 4) + patch(p[0], [(940, 590), (1030, 556)], 54, 11, M['gyd'], 1.0, 5)
    return J('Frame', p)
def build_trigger():
    P = [(716, 418), (722, 432), (724.6, 446), (723.6, 459), (717, 471), (716, 474.6), (721, 475.6), (726, 473), (731, 462), (756, 470), (757, 452), (752, 433), (745, 418)]; o = cq(P, 0, 4.6, 1.4, M['ply'], r=1.0); p = [soft(o, .7, 24)]; T = tree(p[0])
    for s in (1, -1): addp(p, lnC(T, [(734, 449.4), (751, 449.4)], s, M['bed'], .3, .0, 3), lnC(T, [(733, 458.6), (747, 458.6)], s, M['bed'], .3, .0, 3), lnC(T, [(724, 424), (730.4, 440), (731, 452), (726, 466)], s, M['gyd'], .4, .0, 3))
    return J('Trigger', p)
def build_fore():                                                                          # black fore handle with rubber pads and a finger hook
    PB, R_, K, G = M['ply'], M['rub'], M['blk'], M['gun']; p = []; Y = 15
    P = [(262, 412), (266, 409.4), (471, 409.4), (492, 418), (512, 432.6), (526, 450), (542, 480), (603, 614), (566, 632.6), (554, 619), (495.6, 492), (485, 481), (471, 474), (455, 471.4), (306, 454), (296, 456.6), (289, 465), (284.6, 477), (281, 484), (277, 486), (269, 486), (265.6, 483), (263, 470)]
    sec = lambda e=0: hs([(15.8 + e, -40), (13.4 + e, -154), (9.6 + e, -162)])
    o = skin_(sec, P, Y, PB); p.append(bevel(tidy(o), 1.6, 3, 28)); T = tree(p[-1])
    for i, (Q, n) in enumerate((([(306, 442), (310, 432), (321, 424), (465, 424), (477, 429), (485, 440), (486, 456), (484.6, 480), (471, 473.4), (455, 470.8), (306.4, 453.6)], 2600), ([(496, 493), (507, 485.4), (518, 484), (528, 489.6), (577, 588), (578, 601), (572, 611), (561, 617), (554, 618)], 1700))):
        W2 = 16.8; s2 = hs([(17.6, -40), (15.4, -152)]); q = cut(yprism(tri(mx(cr(Q, 1, .18), 16)), -40, 40, R_), xprism(s2, 0, -600, R_), op='INTERSECT'); q = bevel(tidy(q), 1.5, 3, 30); p.append(q); T2 = tree(q); p.append(pebble(T2, Q, M['rb2'], 11 + i, n))
        for s in (1, -1): addp(p, lnC(T, cr(Q, 1, .18), s, K, .4, .0, 5))
    for s in (1, -1): bolt(278, 424.6, 15.4, 3.4, s, p, M['stl2']); addp(p, lnC(T, [(263.6, 470), (263, 414), (266, 410.4), (470, 410.4)], s, M['bed'], .24, .0, 5))
    q = cq([(520, 437), (529, 437.6), (536, 448), (543, 468), (541, 477)], 12, 12, 1.2, K, r=.8); p.append(q); q = cq([(582, 562), (588, 563), (596, 578), (604, 604), (601, 612)], 11, 11, 1.2, K, r=.8); p.append(q)
    return J('Fore', p)
def build_trim():                                                                          # steel frame round the reactor, wire clamps, reactor disc
    S, S2, K, H, G, D, C = M['gu3'], M['stl2'], M['blk'], M['drk'], M['gun'], M['gyd'], M['cop']; p = []; Y = 26
    IN = [(468, 241), (520, 240), (650, 239), (672, 244.6), (690, 255.6), (703, 272), (711, 292), (713, 312), (709, 334), (698, 352), (680, 367), (660, 376), (600, 378.6), (468, 379)]
    INS = IN[:2] + spl_(IN[2:12]) + IN[12:]
    o = skin_(lambda e=0: SU(e + 1.1), TRS, Y, S); o = cut(o, yprism(tri(mx(INS, Y)), -60, 60, S)); o = tidy(o); p.append(bevel(o, 1.0, 3, 28)); T = tree(p[-1])
    IR = IN[1:13]; o = skin_(lambda e=0: SU(e - 1.6), [(650, 235.6), (672, 241), (692, 252.6), (706, 270), (714.4, 291), (716.4, 312), (712, 335), (700.6, 354.6), (682, 370), (662, 379.6), (640, 381), (640, 235)], Y, K); o = cut(o, yprism(tri(mx([(630, 243), (650, 242.6), (670, 248), (688, 259), (700, 274), (708, 293), (710, 312), (706, 333), (695, 350), (678, 364), (660, 372.6), (630, 375)], Y)), -60, 60, K)); p.append(bevel(tidy(o), .5, 2, 28))
    p.append(cq([(500, 226), (600, 226), (640, 246), (640, 372), (600, 392), (500, 392), (500, 372), (590, 366), (590, 252), (500, 246)], 9, 9, 1, K, r=.5)); o = cq([(586, 236), (690, 236), (712, 270), (712, 352), (690, 384), (586, 384)], 12, 12, 1, H, r=.5); p.append(o)
    for s in (1, -1):
        addp(p, lnC(T, [(508, 234), (514, 229.6), (521, 218.4), (554, 217), (566, 227)] + [(a + (.9 if a < 690 else -.9), b + (1 if b < 310 else -1)) for a, b in spl_(TRIM[9:19])], s, K, .34, .0, 4), lnC(T, [(470, 242.4)] + [(a, b - .6) for a, b in INS[1:-1]], s, M['bed'], .22, .0, 4))
        # clamps
        for Q, Yq in (([(523, 222), (527, 219.6), (555, 219.6), (557, 224), (557, 243), (551, 247), (527, 247), (523, 243)], 27.8), ([(522, 380), (548, 380), (554, 384), (554, 399), (550, 402), (524, 402), (522, 398)], 27.4)): q = pl(cr(Q, 1, .15), Yq, 9, 1.2, G, s, .8); p.append(bevel(q, .8, 2, 26))
        q = pl(cr([(543, 227.6), (556, 226.6), (556, 244), (552, 246.4), (545, 246), (543, 242)], 1, .15), 29.2, 4, .8, S2, s, .8); p.append(bevel(q, .5, 2, 26)); q = pl(cr([(544, 379), (556, 379), (557, 389), (554, 391), (546, 391), (544, 388)], 1, .15), 28.8, 4, .8, G, s, .8); p.append(bevel(q, .5, 2, 26))
        # reactor disc
        c = CAM.at_y(*RC_, 21); L = pc(RC_, 65, 126, 90, 6) + pc(RC_, 65, 90, -90, 40)[1:] + pc(RC_, 65, 270, 234, 6)[1:] + pc(RC_, 65, 234, 126, 24)[1:]
        q = yprism(tri(mx(L[:-1], 21)), min(s * 10, s * 20.6), max(s * 10, s * 20.6), M['cap']); cc = [(622, 236), (632, 236), (632, 262)] + pc((625, 262), 7, 0, -180, 8) + [(618, 250)]
        for sg in (1, -1): q = cut(q, yprism(tri(mx([(a, 310 + (b - 310) * sg) for a, b in cc], 21)), -40, 40, K))
        p.append(bevel(tidy(q), .8, 2, 28)); Tq = tree(p[-1])
        for r0, r1, a0, a1 in ((47.4, 61.4, 91, -91), (47.6, 61.4, 234, 126)): Q = pc(RC_, r1, a0, a1, 40) + pc(RC_, r0, a1, a0, 34); p.append(st(Q, 20.72, s, M['bur'], .16)); Q = pc(RC_, r1 - 2, a0 - 2.4, a1 + 2.4, 40) + pc(RC_, r0 + 2, a1 + 2.4, a0 - 2.4, 34); PLR.append(yprism(tri(mx(Q, 21)), min(s * 20, s * 21.3), max(s * 20, s * 21.3), M['ora']))
        p.append(st(pc(RC_, 36, 0, 360, 48)[:-1], 20.75, s, M['bur'], .2)); 
        for r, w, y in ((31.4, 1.5, 21.4),): PLR.append(mat(tube_path('rg', [at3(c[0] + r / 2 * math.cos(t), s * y, c[1] + r / 2 * math.sin(t)) for t in [2 * math.pi * i / 64 for i in range(65)]], 1.0, M['ora'], 8), M['ora']))
        p.append(disc(*RC_, 22.0, 14.2, 2.4, s, M['cap'], 72))
        for a in (45, 135, 225, 315):
            for r, l, y, m in ((23.6, 3.8, 22.05, K), (43, 3.6, 20.78, K)): cx, cy = RC_[0] + r * math.cos(math.radians(a)), RC_[1] - r * math.sin(math.radians(a)); e = (math.cos(math.radians(a)), -math.sin(math.radians(a))); n = (-e[1], e[0]); p.append(st([(cx + e[0] * i * l + n[0] * j * 1.8, cy + e[1] * i * l + n[1] * j * 1.8) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], y, s, m, .1))
        # copper feed wires
        for L, r in (([(533, 243, 24), (536, 254, 23), (546, 260, 21), (560, 262, 19), (582, 266, 17), (590, 276, 15)], .9), ([(549, 244, 27), (551, 253, 26.4), (557, 257, 25.4), (585, 253, 24.4), (610, 251, 24.4), (618, 254, 23.6), (624, 264, 20)], 1.1), ([(553, 244, 26), (560, 248, 25.4), (606, 246, 25), (618, 248, 24.6), (626, 256, 23.6), (628, 266, 20)], 1.1), ([(503, 272, 17), (512, 265, 19), (530, 262, 20), (560, 264, 20), (580, 268, 18), (587, 278, 15)], .9), ([(502, 346, 17), (514, 353, 19), (530, 356, 20), (560, 356, 20), (578, 353, 18), (587, 344, 15)], .9),
                     ([(536, 380, 24), (538, 367, 23.4), (546, 360, 22), (560, 361, 21), (586, 358, 17)], 1.1), ([(550, 379, 26.6), (552, 366, 26), (560, 367, 25), (608, 370.6, 24.6), (617, 367, 24), (624, 357, 20)], 1.1), ([(555, 379, 26), (562, 373, 25.4), (608, 373.6, 25), (619, 371, 24.6), (627, 360, 23), (628, 354, 20)], 1.1)): p.append(pipe(L, r, C, s, 8))
    return J('Trim', p)
def ys(o, f):                                                                              # flatten a round part sideways so it stays inside the body
    O0, ex, ey, ez = _ax(); k = ey.length_squared
    for v in o.data.vertices: d = v.co - O0; v.co += ey * (d.dot(ey) / k) * (f - 1)
    o.data.update(); return o
def build_core():                                                                          # heat sink, glass rods, flange, copper bobbin
    K, H, G, S, S2, D, C = M['blk'], M['drk'], M['gun'], M['stl'], M['stl2'], M['gyd'], M['cop']; p = []; u = lambda q: Xp(q, 310, 0); zc = .4; F = .8
    p.append(ys(lx(0, zc, [(u(216), 0), (u(216), 20), (u(219), 24), (u(224), 24), (u(224), 0)], K, 72), F))
    for i in range(6): a = 224 + i * 9.2; r = 31.2; p.append(ys(lx(0, zc, [(u(a), 0), (u(a), r - 1.4), (u(a + 1.2), r), (u(a + 4.2), r), (u(a + 5.0), r - 1.4), (u(a + 5.0), 0)], M['fin'], 96), F))
    p.append(ys(lx(0, zc, [(u(270), 0), (u(270), 29.6), (u(271), 31), (u(279), 31), (u(280), 30), (u(280), 0)], K, 96), F)); p.append(lx(0, zc, [(u(216), 0), (u(216), 12), (u(284), 12), (u(284), 0)], K, 40))
    for i in range(6):
        for s in (1, -1): a = 221 + i * 9.2; q = xprism([(s * 23.6, -9.0), (s * 25.4, -9.0), (s * 25.0, -10.8), (s * 23.2, -10.8)][::s], u(a + .4), u(a + 4), S2); p.append(q)
    R6 = [(10 * c, zc + z) for c, z in ((1, 17), (-1, 17), (1.75, 1.6), (-1.75, 1.6), (1, -14.6), (-1, -14.6))]
    for y, z in R6:
        p.append(lx(y, z, [(u(276), 0), (u(276), 5.0), (u(284), 5.0), (u(285), 4.0), (u(287), 4.0), (u(288), 5.2), (u(296), 5.2), (u(297), 4), (u(302), 4), (u(302), 0)], S, 28)); p.append(lx(y, z, [(u(444), 0), (u(444), 4), (u(449), 4), (u(450), 5.2), (u(458), 5.2), (u(459), 4.2), (u(462), 4.2), (u(463), 5.0), (u(472), 5.0), (u(472), 0)], S, 28)); p.append(lx(y, z, [(u(459.6), 4), (u(459.6), 5.3), (u(461.6), 5.3), (u(461.6), 4)], C, 28))
        PLT.append(lx(y, z, [(u(296), 0), (u(296), 4.6), (u(300), 5.2), (u(446), 5.2), (u(450), 4.6), (u(450), 0)], M['pbl'], 28))
        for a in (18, 24, 30, 150, 156, 162, 75, 250): t = math.radians(a); PLT.append(mat(tube_path('hl', [at3(u(q), y + 5.1 * math.cos(t), z + 5.1 * math.sin(t)) for q in (302, 340, 380, 420, 444)], .75 if a < 170 and a != 75 else .5, M['pwh'], 6), M['pwh']))
        PLT.append(lx(y, z, [(u(300), 0), (u(300), 5.35), (u(306), 5.35), (u(306), 0)], M['pdk'], 28)); PLT.append(lx(y, z, [(u(441), 0), (u(441), 5.35), (u(447), 5.35), (u(447), 0)], M['pdk'], 28))
    p.append(mat(tube_path('rd', [at3(u(270), 0, zc + 27), at3(u(476), 0, zc + 27)], .9, K, 10), K))
    p.append(lx(0, zc, [(u(280), 0), (u(280), 2.6), (u(476), 2.6), (u(476), 0)], K, 20))
    # helix of glowing tube
    KN = [(-.5, 291), (0, 316), (.5, 348), (1, 367.6), (1.5, 399.6), (2, 418.6), (2.5, 452), (2.75, 462)]; C3 = []; N = 150
    for i in range(N + 1):
        t = -.5 + 3.25 * i / N
        for (a, ua), (b, ub) in zip(KN, KN[1:]):
            if a <= t <= b: f = (t - a) / (b - a); f = f - .5 / math.pi * .0 * math.sin(2 * math.pi * f); q = ua + (ub - ua) * f; break
        C3.append(at3(u(q), 21.6 * math.sin(2 * math.pi * t), zc + 25.2 * math.cos(2 * math.pi * t)))
    PLT.append(mat(tube_path('hx', C3, 4.5, M['pbl'], 18), M['pbl'])); k = (at3(1, 0, 0) - at3(0, 0, 0)).length; cc = at3(0, 0, zc)
    for off, m, r in ((0, M['pwh'], .7), (2.4, M['pdk'], .9), (-2.4, M['pwh'], .45)):
        L = []
        for c in C3: d = Vector((0, c.y - cc.y, c.z - cc.z)).normalized(); a = math.radians(off * 18); L.append(c + (d * math.cos(a) + (at3(1, 0, 0) - at3(0, 0, 0)).normalized() * math.sin(a)) * 4.2 * k)
        PLT.append(mat(tube_path('hh', L, r, m, 6), m))
    RN = random.Random(8)
    for i in range(46):
        j = RN.randint(4, N - 8); l = RN.randint(2, 6); f = math.radians(RN.uniform(-70, 70)); m = M[RN.choice(('pdk', 'pdk', 'pwh', 'pw2'))]; L = []
        for c in C3[j:j + l]: d = Vector((0, c.y - cc.y, c.z - cc.z)).normalized(); L.append(c + (d * math.cos(f) + (at3(1, 0, 0) - at3(0, 0, 0)).normalized() * math.sin(f)) * 4.25 * k)
        PLT.append(mat(tube_path('fl', L, RN.uniform(.4, 1.0), m, 6), m))
    for y, z in R6:
        for i in range(9): a = RN.uniform(302, 425); f = math.radians(RN.choice((1, -1)) * RN.uniform(0, 45) + RN.choice((0, 180))); m = M[RN.choice(('pdk', 'pdk', 'pw2'))]; b = a + RN.uniform(6, 26); PLT.append(mat(tube_path('fl', [at3(u(q), y + 4.95 * math.cos(f), z + 4.95 * math.sin(f)) for q in (a, (a + b) / 2, b)], RN.uniform(.5, 1.1), m, 6), m))
    for (a, b, z) in ((276, 298, -25), (452, 474, -23.6)): p.append(lx(0, z, [(u(a), 0), (u(a), 4.4), (u(a + 3), 5.6), (u(b - 3), 5.6), (u(b), 4.6), (u(b), 0)], K, 32))
    p.append(yprism(tri(mx([(496, 252), (592, 252), (592, 370), (496, 370)], 0)), -4, 4, H))
    # flange and bobbin
    p.append(bevel(ys(lx(0, zc, [(u(470), 0), (u(470), 25.4), (u(471.4), 26.4), (u(482), 26.4), (u(483), 25.2), (u(484.6), 25.2), (u(485.6), 26.4), (u(492), 26.4), (u(493.4), 25), (u(493.4), 0)], S, 120), .82), .2, 1, 30)); p.append(ys(lx(0, zc, [(u(493), 0), (u(493), 24), (u(499), 23), (u(499), 0)], C, 96), .82))
    p.append(lx(0, zc, [(u(498), 0), (u(498), 17), (u(500), 18.4), (u(512), 18.4), (u(514), 17), (u(514), 15), (u(569), 15), (u(569), 17), (u(571), 18.4), (u(583), 18.4), (u(586), 17), (u(590), 17), (u(590), 0)], M['bob'], 64)); p.append(lx(0, zc, [(u(536.6), 0), (u(536.6), 17.4), (u(547), 17.4), (u(547), 0)], M['tel'], 64))
    for a, n in ((516.6, 8), (549, 7)):
        for i in range(n): x_ = u(a + i * 2.62); p.append(mat(tube_path('cw', [at3(x_, 17 * math.cos(t), zc + 17 * math.sin(t)) for t in [2 * math.pi * j / 40 for j in range(41)]], .72, C, 6), C))
    # dark brackets holding the flange
    for zz in (1, -1): q = xprism(hs([(14, zz * 38 - .5), (19, zz * 36), (19, zz * 27), (12, zz * 24)]), u(466), u(503), K); p.append(bevel(q, .8, 1, 28)); q = xprism(hs([(8, zz * 30), (10, zz * 28), (10, zz * 22), (6, zz * 20)]), u(460), u(470), G); p.append(q)
    return J('Core', p)
def build_stock():                                                                         # blue stock and well, black panels, bolt slide, cheek rest, loop, butt pad
    B, B2, K, G, H, PB, S = M['blu'], M['bl2'], M['blk'], M['gun'], M['drk'], M['ply'], M['stl']; p = []; Y = 18
    o = skin_(ST, [(980, 239), (988, 238), (1314, 238), (1320, 246), (1320, 533), (1302, 533), (1302, 385), (1298, 372), (1289, 364), (1254, 366), (1150, 366), (1190, 451), (1092, 505), (1100, 526), (1092, 535), (1037, 560), (1028.6, 539), (1046, 492), (1043, 478), (1012, 405), (1002, 387), (988, 376), (980, 376)], Y, B); o = tidy(o)
    T0 = tree(o)
    MP = [(988, 283), (1160, 283), (1176, 286.6), (1196, 300), (1255, 338), (1256.6, 366), (1150, 366), (1140, 357), (992, 356), (988, 350)]; o = groove(o, ST, MP, Y, 3.4, PB)
    TP = [(1196, 285), (1251, 285), (1256, 290), (1257, 321), (1252.6, 326), (1246, 324.6)]; o = groove(o, ST, TP, Y, 3.0, B)
    WP = [(1031, 379), (1121, 379), (1132, 385), (1165.6, 451), (1162, 457), (1076, 500), (1070, 496), (1031, 400)]; o = groove(o, ST, WP, Y, 2.8, B); o = tidy(o); p.append(bevel(o, .8, 2, 26)); T = tree(p[-1])
    p += slope(T0, T, WP, 7, B) + slope(T0, T, TP, 5, B) + slope(T0, T, MP, 3.4, PB)
    CK = [(1003, 230), (1279, 230), (1279, 244), (1257, 270), (1251, 272), (1030, 272), (1022, 268.6), (1003.6, 250)]; o = skin_(lambda e=0: ST(e + .9), CK, Y - 2, M['gu3']); p.append(bevel(tidy(o), 1.0, 3, 26)); T2 = tree(p[-1])
    LP = [(1150, 364), (1290, 364), (1299, 372), (1303, 385), (1303.6, 533), (1247, 533), (1238, 529.6), (1230, 520), (1196, 452), (1184, 430)]; o = skin_(lambda e=0: hs([(15.6, -20), (15.8, -40), (14.4, -80), (12.4, -106), (9.4, -110.6)]), LP, 15, PB); LH = [(1216, 386), (1270, 386), (1280, 390), (1284, 399), (1284, 478), (1280, 486), (1270, 489), (1257, 488), (1248, 481), (1204, 408), (1201.6, 399), (1206, 389)]
    o = cut(o, yprism(tri(mx(cr(LH, 1, .2), 15)), -40, 40, PB)); o = flare(o, LH, 14.6, 5, 3.4, PB); o = cut(o, yprism(tri(mx(pill((1244.6, 516), (1279, 516), 6), 13)), -40, 40, PB)); p.append(bevel(tidy(o), .8, 2, 28)); T3 = tree(p[-1])
    BP = [(1318, 239.6), (1338, 239), (1349, 243), (1355.6, 255), (1356, 268), (1350, 303), (1345, 330), (1342, 380), (1343, 440), (1349.6, 490), (1354.6, 508), (1351, 524), (1340, 533.4), (1315.6, 533.4), (1318, 500)]; o = cut(yprism(tri(mx(cr(BP, 1, .15), 17)), -40, 40, M['rub']), xprism(hs([(10, 37.6), (15, 35), (18.8, 27), (19.8, 0), (19.2, -50), (17, -92), (13, -108), (9, -112)]), -500, -700, M['rub']), op='INTERSECT'); p.append(bevel(tidy(o), 2.2, 3, 28)); T4 = tree(p[-1])
    for s in (1, -1):
        addp(p, lnC(T, [(986, 240), (986, 352)], s, K, .5, .0, 5), lnC(T, [(988, 282), (1160, 282), (1177, 286), (1196, 299), (1256, 337.6)], s, K, .3, .0, 4), lnC(T, [(992, 357), (1139, 357), (1149, 365), (1190, 451)], s, M['bed'], .36, .0, 4), lnC(T, [(1004, 388), (1014, 405), (1045, 478), (1048, 492), (1030.6, 539), (1038, 558)], s, M['bed'], .26, .0, 4), lnC(T, WP + WP[:1], s, M['bl2'], .3, .0, 5), lnC(T, [(1074, 502), (1166, 458)], s, M['bed'], .4, .0, 4), lnC(T, TP + TP[:1], s, M['bed'], .22, .0, 4), lnC(T, [(1004, 252), (1022, 271), (1030, 274), (1252, 274), (1259, 271), (1281, 246)], s, M['bed'], .28, .0, 5), lnC(T2, [(1004, 240), (1005, 250), (1023, 268), (1030, 271), (1251, 271), (1257, 269), (1278, 244)], s, K, .34, .0, 5), lnC(T3, [(1196, 368), (1184, 378), (1181, 392), (1196, 424), (1232, 494), (1244, 505), (1290, 506)], s, M['gyd'], .36, .0, 4), lnC(T4, [(1321, 243), (1321, 530)], s, K, .5, .0, 6))
        # bolt slide in its track
        TR = cr([(998, 297), (1096, 296.4), (1100, 294.6), (1150, 294.6), (1155, 299), (1155, 334), (1150, 337.6), (1098, 337.6), (1096, 334.6), (1002, 334), (998, 330)], 1, .1); q = pl(TR, 17.0, 4, .5, G, s, .5); p.append(bevel(q, .4, 2, 28)); p.append(rim([(999, 299), (1096, 298.6)], 17.05, s, M['bed'], .24)); p.append(rim([(999, 332.6), (1096, 332.6)], 17.05, s, M['bed'], .3))
        p.append(st(cr([(1002, 301), (1096, 300.6), (1096, 330.6), (1002, 330)], 1, .1), 17.05, s, K, .1)); p.append(st(pill((1012, 315.6), (1056, 315.6), 2.6), 17.2, s, H, .1)); p.append(rim(pill((1012, 315.6), (1056, 315.6), 3.0), 17.25, s, M['gyd'], .2))
        q = pl(cr([(1097, 296), (1131, 295.4), (1131, 337), (1097, 337)], 1, .08), 19.4, 5, .8, G, s, .7); p.append(bevel(q, .5, 2, 28)); q = pl(cr([(1130, 295.4), (1150, 295.4), (1154.6, 299.6), (1154.6, 333), (1150, 337), (1130, 337)], 1, .1), 20.8, 6, 1.2, S, s, 1.0); p.append(bevel(q, .7, 2, 28)); q = pl(cr([(1101, 301), (1115, 301), (1115, 329.6), (1101, 329.6)], 1, .08), 22.2, 5, .8, G, s, .7); p.append(bevel(q, .5, 2, 28)); pass
        q = pl(cr([(1156, 345), (1250, 345.6), (1252, 366), (1194, 367), (1162, 366), (1150, 364)], 1, .1), 17.0, 3, .5, PB, s, .6); p.append(bevel(q, .5, 2, 28)); p.append(rim([(1156, 345.4), (1249, 346)], 17.05, s, M['bed'], .22)); p.append(st([(1156, 346.4), (1174, 346.6), (1171, 350), (1157, 349.6)], 17.05, s, H, .1))
        bolt(1304.6, 273.6, 18.4, 3.6, s, p, H); p.append(rim(pc((1304.6, 273.6), 9.4, 0, 360, 36), 18.7, s, M['bed'], .22)); p.append(txs('SN: DGX-734', (1041, 404), (1128, 404), 15.1, s, M['wht'], 8.6, 1.4))
        # catch sleeve round the magazine
    q = cq([(1089.6, 508), (1209, 444.6), (1212, 446), (1232.6, 483), (1230, 486.6), (1122, 541), (1112, 541.4), (1102, 533)], 18.6, 18.6, 2.6, G, r=1.4); p.append(bevel(q, .9, 2, 26)); T5 = tree(p[-1]); q = cq([(1185, 457), (1209, 444.2), (1213, 445.6), (1233, 483), (1230.6, 487), (1207, 498.6)], 19.2, 19.2, 2.6, S, r=1.4); p.append(bevel(q, .9, 2, 26))
    for s in (1, -1): addp(p, lnC(T5, [(1092, 508.6), (1184, 459.4)], s, M['bed'], .36, .0, 4), lnC(T5, [(1091, 510), (1103, 532), (1112, 539.6), (1122, 539.6)], s, M['bed'], .26, .0, 4))
    o0 = p[0]; p += patch(o0, [(1164, 425), (1178, 440)], 61, 17, M['chd'], 1.6, 9) + patch(o0, [(1012, 415), (1040, 470)], 62, 16, M['chd'], 1.4, 5) + patch(o0, [(1272, 326), (1284, 330)], 63, 18, M['bed'], .8, 5) + patch(o0, [(1314, 400), (1315, 430)], 64, 16, M['bed'], 1.0, 6) + patch(o0, [(1250, 276), (1262, 260)], 65, 16, M['chd'], .8, 6) + patch(p[1], [(1010, 246), (1030, 250)], 66, 12, M['bed'], .8, 6) + patch(p[1], [(1030, 262), (1046, 264)], 67, 16, K, .7, 6) + patch(T5 and p[-2] if 0 else o0, [(1040, 545), (1086, 530)], 68, 15, M['chd'], .8, 5)
    return J('Stock', p)
def build_mag():
    K, G, D, H = M['blk'], M['gun'], M['gyd'], M['drk']; p = []; Y = 12
    o = cq([(1016, 408), (1090, 372), (1141, 531), (1153.6, 571), (1151, 575), (1060, 612), (1048, 616.6), (1043.6, 613), (1040, 604), (1043.6, 598), (1041, 585), (1042, 575), (1037, 562)], Y, Y, 2.4, G, r=1.2); o = pocket(o, cr([(1076, 545), (1130, 534), (1136, 552), (1134, 557), (1096, 573), (1088, 572), (1083, 566)], 1, .15), Y, 1.4, K); o = pocket(o, cr([(1040, 562), (1056, 554), (1061, 562), (1058, 573), (1048, 580), (1044, 574)], 1, .15), Y, 1.4, K); p.append(bevel(tidy(o), .7, 2, 26)); T = tree(p[-1])
    q = cq([(1041, 599), (1144, 566), (1153.6, 569), (1154, 573), (1151, 576), (1060, 613), (1047, 617), (1042, 612)], 14, 14, 2, D, r=1.2); p.append(bevel(q, .8, 2, 26)); T2 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T2, [(1046, 602), (1144, 569), (1148, 574)], s, M['bed'], .36, .0, 4), lnC(T, [(1094, 540), (1102, 571)], s, M['gyd'], .5, .0, 3)); 
    p.append(disc(1060, 584, 11.9, 3.6, 1.2, 1, D, 32)); p.append(disc(1060, 584, 11.9, 3.6, 1.2, -1, D, 32)); return J('Mag', p)
def build_optic():                                                                         # toothed rail, riser and an open hooded holographic sight
    K, H, G, D, B, B2 = M['blk'], M['drk'], M['gu3'], M['gyd'], M['blu'], M['bl2']; p = []; W = 15.0; X = lambda q, y=0: Xp(q, 190, y)
    o = xprism(hs([(8.6, 66.4), (10.6, 64.8), (10.6, 62.8), (8.2, 60.4), (8.2, 58.6), (11, 57.4), (11, 53)]), X(175), X(846), K); o = cut(o, yprism(tri(mx([(160, 170), (175, 186.4), (182, 179.6), (190, 170)], 8)), -40, 40, K)); o = cut(o, yprism(tri(mx([(826, 170), (826, 179.4), (846, 199), (870, 199), (870, 170)], 8)), -40, 40, K))
    for i in range(31):
        a = 217 + i * 19.6
        if 217 <= a < 605: o = cut(o, xprism(hs([(14, 80), (14, 62.9)]), X(a), X(a + 8.6), D))
    p.append(bevel(tidy(o), .35, 1, 28)); T = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T, [(177, 196.6), (840, 196.6)], s, D, .3, .0, 8)); bolt(571, 195.6, 10.6, .9, s, p)
    o = cq([(618.6, 172), (787.6, 172), (787.6, 189.6), (620, 190), (618.6, 186)], 14.6, 14.6, 1.8, G, r=1.0); p.append(bevel(o, .7, 2, 26))
    o = cq([(614, 162), (621, 156.4), (640, 154.6), (678, 156), (678, 171), (787, 171), (787, 173.6), (620, 173.6), (618, 182), (614, 178)], 12.4, 12.4, 2.4, G, r=1.2); p.append(bevel(o, .8, 2, 26)); o = cq([(612, 160), (625, 156.4), (627, 158), (627, 171), (620, 184), (614, 180)], 13.2, 13.2, 2, D, r=1.2); p.append(bevel(o, .7, 2, 26))
    PS = [(678, 156), (693, 156), (700, 153.6), (703, 148), (703, 115), (705, 113), (747, 113), (749.6, 115), (752, 121), (784, 149), (787.4, 156), (787.4, 171), (678, 171)]; zt, zb = Zp(720, 113, W), Zp(720, 171, W)
    o = solid(PS, W, [(9.4, zt), (12.6, zt - .8), (14.4, zt - 3.4), (W, zt - 9), (W + .6, zb + 8), (W, zb)], B); zw0, zw1 = Zp(720, 152, W), zt - 2.6; o = cut(o, xprism(hs([(8.6, zw1), (11.2, zw1 - 1.2), (12.4, zw1 - 4), (12.8, zw0 + 1.6), (11.6, zw0)]), X(690), X(800), H)); o = tidy(o); p.append(bevel(o, .9, 2, 26)); T = tree(p[-1]); xl = X(712); OPX['x'] = xl; OPX['c'] = (0, (zw0 + zw1) / 2)
    GPN.append(xprism(hs([(8.4, zw1 + .1), (11.1, zw1 - 1.2), (12.4, zw1 - 4), (12.8, zw0 + 1.6), (11.5, zw0 - .1)]), xl + .4, xl - .4, M['lens'])); L = [(0, zw1), (8.4, zw1), (11.0, zw1 - 1.3), (12.2, zw1 - 4), (12.6, zw0 + 1.6), (11.4, zw0 + .1), (0, zw0 + .1)]; p.append(mat(tube_path('fr', [at3(xl, y, z) for y, z in L + [(-y, z) for y, z in L[::-1]]], .55, K, 6), K))
    for s in (1, -1):
        for u_ in (650, 752.6): sc(u_, 180, 14.6, 3.0, s, p)
        addp(p, lnC(T, [(690, 161), (700, 158), (706, 150), (706, 122)], s, M['bl2'], .3, .0, 4), lnC(T, [(706, 122), (752, 122)], s, M['bed'], .16, .0, 4)); p.append(st([(722, 161.4), (734, 161.4), (734, 169.6), (722, 169.6)], 15.55, s, H, .12)); p.append(st([(681, 157), (682.4, 157), (682.4, 170), (681, 170)], 15.5, s, M['bed'], .1))
    return J('Optic', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('dgx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#50626f', '#445562', {'metal': 0.18, 'rough': 0.48, 'wear': '#a3b0ba', 'edge': 2.2, 'scratch': 0.6, 'dirt': 0.8, 'patch': 0.07}), ('bl2', '#33434f', '#2a3843', {'metal': 0.15, 'rough': 0.52, 'wear': '#7f8d98', 'edge': 1.2}), ('stl', '#8b8a84', '#777670', {'metal': 0.85, 'rough': 0.36, 'wear': '#cac7be', 'edge': 1.3, 'dirt': 0.7, 'patch': 0.1}), ('stl2', '#a2a19c', '#8f8e89', {'metal': 0.92, 'rough': 0.32, 'wear': '#e2e0d8'}), ('gun', '#3e4142', '#323536', {'metal': 0.65, 'rough': 0.44, 'wear': '#a5a39b', 'edge': 1.4}), ('gyd', '#45484a', '#3a3d3f', {'wear': '#96958e', 'edge': 1.2}), ('gu3', '#55585a', '#46494b', {'metal': 0.55, 'rough': 0.46, 'wear': '#a5a6a2', 'edge': 1.5, 'scratch': 0.5}), ('blk', '#1a1b1c', '#141516', {'metal': 0.4, 'rough': 0.6, 'wear': '#4a4b4b'}), ('drk', '#101112', '#0c0d0e', {'metal': 0, 'rough': 0.9, 'wear': '#2a2b2b', 'edge': 0.3}), ('fin', '#202122', '#18191a', {'metal': 0.6, 'rough': 0.42, 'wear': '#6d6e6e', 'edge': 1.0}), ('ply', '#292c2e', '#212426', {'metal': 0.1, 'rough': 0.58, 'wear': '#666a6c', 'edge': 1.0}), ('rub', '#1e2022', '#18191b', {'metal': 0.02, 'rough': 0.78, 'wear': '#44474a', 'edge': 0.7}), ('rb2', '#292c2e', '#222527', {'metal': 0.02, 'rough': 0.72, 'wear': '#44474a', 'edge': 0.4}), ('cop', '#a8653c', '#8a4e2c', {'metal': 0.92, 'rough': 0.3, 'wear': '#eab58a', 'edge': 1.0}), ('bob', '#5a5a58', '#494947', {'metal': 0.7, 'rough': 0.42, 'wear': '#a8a69e'}), ('tel', '#5c7a7c', '#4c6668', {'metal': 0.2, 'rough': 0.35, 'wear': '#a0b8b8'}), ('cap', '#46403d', '#3b3532', {'metal': 0.55, 'rough': 0.46, 'wear': '#9a8c80', 'edge': 1.0}), ('bur', '#5a2408', '#451a06', {'metal': 0.2, 'rough': 0.6, 'wear': '#a04c18'}), ('wht', '#c9ced0', '#b9bec0', {'metal': 0, 'rough': 0.6, 'wear': '#8b9396', 'edge': 0.2, 'dirt': 0.35}), ('chp', '#8d8f8d', '#6c6d6a', {'metal': 0.6, 'rough': 0.5, 'wear': '#b9b8b0'}), ('chd', '#2a2d2f', '#1f2224', {'metal': 0.4, 'rough': 0.6, 'wear': '#6c6f70'}), ('bed', '#b6b9b7', '#a3a6a4', {'metal': 0.6, 'rough': 0.42, 'dirt': 0.15}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 99500 + i, **k)
    energy('ora', '#ffa01a', 1.2); energy('pbl', '#154f92', .5); energy('pw2', '#d6f6ff', 1.1); energy('pwh', '#7ccff6', .95); energy('pdk', '#0a2850', .35)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('dgx_frs_gls', '#8fb4cc', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PLR, PLT)]
    for n, f in (('Brake', build_brake), ('Shell', build_shell), ('Leg', build_leg), ('Frame', build_frame), ('Trigger', build_trigger), ('Fore', build_fore), ('Trim', build_trim), ('Core', build_core), ('Stock', build_stock), ('Mag', build_mag), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('PlasmaRing', PLR), ('PlasmaRods', PLT), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 812, 530); pr('TRIG', 722, 450); pr('FORE', 395, 448); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'DOGGYSHOT', {}, {'Trigger': at3(Xp(740, 422), 0, Zp(740, 422)), 'Mag': at3(Xp(1090, 540), 0, Zp(1090, 540))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
