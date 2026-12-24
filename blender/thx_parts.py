# THUNDERCATS panther-mask grenade launcher (game id thc, build id thx). Traced through its solved photo camera, on Rare Grade/Thundercats.jpg. Maker words and marks are our own.
# Moving: Drum, Trigger. Glow: GlowCyan (coils, hologram); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'thx_vp.py'\""))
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
    for s in ((1, -1) if both else (1,)): q = braid(L, r, m, dk); q2 = flipy(braid([(*CAM.proj(CAM.at_y(u, v, y)[0], -y, CAM.at_y(u, v, y)[1]), -y) for u, v, y in L], r, m, dk)); p += [q] if s > 0 else [flipy(q)]; bpy.data.objects.remove(q2)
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


PNL = []; FRO = []; xf_ = -140
def slab_free(ROWS, pw, m, n=56, sub=5):                                                   # hand form: rounded sections between the traced front and back edges, smoothed along the length
    A = [CAM.at_y(*r[0], 0) + CAM.at_y(*r[1], 0) + (r[2],) for r in ROWS]; A = [tuple(2 * a - b for a, b in zip(A[0], A[1]))] + A + [tuple(2 * a - b for a, b in zip(A[-1], A[-2]))]; C = []
    for i in range(1, len(A) - 2):
        for j in range(sub + (i == len(A) - 3)): t = j / sub; C.append([.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*A[i - 1:i + 3])])
    V = []
    for fx_, fz, bx, bz, w in C:
        for i in range(n): t = 2 * math.pi * i / n; e = lambda q: math.copysign(abs(q) ** (2 / pw), q); g = e(math.cos(t)); V.append(tuple(at3((fx_ + bx) / 2 + (fx_ - bx) / 2 * g, w * e(math.sin(t)), (fz + bz) / 2 + (fz - bz) / 2 * g)))
    K_ = len(C); F = [(n * k + i, n * k + (i + 1) % n, n * k + n + (i + 1) % n, n * k + n + i) for k in range(K_ - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(n * (K_ - 1) + i for i in range(n))]
    return fix_(mat(_mesh('gf', V, F, m), m))
def skin_(sec, P, Y, m, x0=20, x1=-1650): return cut(xprism(sec() if callable(sec) else sec, x0, x1, m), yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT')      # layer that follows the section, cut to a traced side outline
def groove(o, sec, P, Y, dep, m): c = cut(xprism(sec(5), 30, -900, m), xprism(sec(-dep), 40, -910, m)); return cut(o, cut(c, yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT'))
def spl_(P, n=6):                                                                          # smooth curve through traced points
    P = [(P[0][0] * 2 - P[1][0], P[0][1] * 2 - P[1][1])] + list(P) + [(P[-1][0] * 2 - P[-2][0], P[-1][1] * 2 - P[-2][1])]; o = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]): o += [tuple(.5 * (2 * b[k] + (c[k] - a[k]) * q + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * q * q + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * q ** 3) for k in (0, 1)) for q in [i / n for i in range(n)]]
    return o + [P[-2]]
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
def pc(c, r, a0, a1, n=24): return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]       # arc in photo px, angle up from the +u axis

def lay(T, A, B, m, n=7, o=.22, cap=False):                                                 # painted band between two photo lines, laid on the real skin; cap joins the two sides over the top
    kk = (at3(1, 0, 0) - at3(0, 0, 0)).length; out = []; rows = []
    A, B = [spl_(q, 14) for q in (A, B)]
    for a, b in zip(A, B):
        r = [hit(T, a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]; rows.append(None if any(h[0] is None for h in r) else [h[0] + h[1] * o * kk for h in r])
    rows = [r for r in rows if r]
    for s in (1, -1):
        V = [tuple(mir(x, s)) for r in rows for x in r]; w = n + 1; out.append(mat(_mesh('ly', V, [((j * w + i, (j + 1) * w + i, (j + 1) * w + i + 1, j * w + i + 1) if s > 0 else (j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i, j * w + i)) for j in range(len(rows) - 1) for i in range(n)], m), m))
    if cap: V = [tuple(x) for x in rows[0]] + [tuple(mir(x, -1)) for x in rows[0]]; w = n + 1; out.append(mat(_mesh('lc', V, [(i, i + 1, w + i + 1, w + i) for i in range(n)], m), m))
    return out
def one(L, r, m, n=12): return mat(tube_path('on', [at3(*q) for q in L], r, m, n), m)
def glow(T, L, p, w=.8, both=True):                                                        # light strip in a dark groove
    for s in ((1, -1) if both else (1,)): p.append(lnC(T, L, s, M['drk'], w * 1.75, -w * 1.25, 4)); GLW.append(lnC(T, L, s, M['cya'], w, -w * .15, 4))
def _cyl(a, b, r, m, n=48):
    d = (b - a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); k = (at3(1, 0, 0) - at3(0, 0, 0)).length; e = min((b - a).length * .2, .5 * k); V = []
    for c, q in ((a, r * k - e), (a + d * e, r * k), (b - d * e, r * k), (b, r * k - e)): V += [tuple(c + (u * math.cos(2 * math.pi * i / n) + w * math.sin(2 * math.pi * i / n)) * q) for i in range(n)]
    return fix_(mat(_mesh('cy', V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)] + [tuple(range(n))[::-1], tuple(3 * n + i for i in range(n))], m), m))

def fp(T, P, a, b, m, sides=(1, -1)):                                                      # flat plate laid on the facet under a photo outline, from a mm to b mm along its normal
    kk = (at3(1, 0, 0) - at3(0, 0, 0)).length; h = [hit(T, *q) for q in P]; h = [x for x in h if x[0] is not None]; n = h[0][1] * 0
    for x in h: n = n + x[1]
    n = n.normalized(); c = h[0][0]; pts = [x[0] - n * ((x[0] - c) @ n if hasattr(x[0], '__matmul__') else (x[0] - c).dot(n)) for x in h]; out = []
    for s in sides:
        V = [tuple(mir(q + n * a * kk, s)) for q in pts] + [tuple(mir(q + n * b * kk, s)) for q in pts]; N = len(pts); o = mat(_mesh('fp', V, [tuple(range(N)), tuple(range(N, 2 * N))] + [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)], m), m)
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); out.append(o)
    return out
def sink(o, T, P, d, m):                                                                   # recess cut square to the facet
    for c in fp(T, P, -d, 4, m): o = cut(o, c)
    return o
def side(P, Y, y0, y1, m, b=1.0, both=True):                                               # plate between two depths, near photo outline at Y, mirrored
    out = []
    for s in ((1, -1) if both else (1,)): q = yprism(tri(mx(P, Y)), min(s * y0, s * y1), max(s * y0, s * y1), m); out.append(bevel(tidy(q), b, 2, 28) if b else q)
    return out
def gl(T, L, w=.8, s2=(1, -1), h=.35):
    for s in s2: GLW.append(lnC(T, L, s, M['cya'], w, h, 4))
def smooth_(P, n=5):
    out = []; Q = [P[0]] + list(P) + [P[-1]]
    for i in range(1, len(Q) - 2):
        for k in range(n): t = k / n; out.append(tuple(.5 * (2 * Q[i][j] + (Q[i + 1][j] - Q[i - 1][j]) * t + (2 * Q[i - 1][j] - 5 * Q[i][j] + 4 * Q[i + 1][j] - Q[i + 2][j]) * t * t + (3 * Q[i][j] - Q[i - 1][j] - 3 * Q[i + 1][j] + Q[i + 2][j]) * t ** 3) for j in range(3)))
    return out + [tuple(P[-1])]

def skm(sec, Q, m, x0=20, x1=-1300): return cut(xprism(sec, x0, x1, m), yprism(tri(Q), -90, 90, m), op='INTERSECT')      # section solid trimmed by a side outline given in mm
def beam(A, B, w, h, m, up=(0, 0, 1), c=.28):                                                # chamfered bar between two 3D points, w across, h along up
    A, B = at3(*A), at3(*B); k = (at3(1, 0, 0) - at3(0, 0, 0)).length; d = (B - A).normalized(); U = at3(*up) - at3(0, 0, 0); U = (U - d * U.dot(d)).normalized(); W = d.cross(U); a, b = w / 2 * k, h / 2 * k; e = min(a, b) * c * 2
    R = [(a, b - e), (a - e, b), (-a + e, b), (-a, b - e), (-a, -b + e), (-a + e, -b), (a - e, -b), (a, -b + e)]; V = [tuple(P + W * u + U * v) for P in (A, B) for u, v in R]; n = 8
    return mat(_mesh('beam', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m), m)
def sil(P, w, us):                                                                         # left-facing silhouettes come from the far side: re-aim those points onto the near plane
    o = []
    for u, v in P:
        k = float(us(u, v))
        if k: x, z = CAM.at_y(u, v, w * (1 - 2 * k)); u, v = CAM.proj(x, w, z)[:2]
        o.append((u, v))
    return o
cl = lambda x: max(0., min(1., x))
def bxz(u, v, y=0): return CAM.at_y(u, v, y)
def Q3_(u, v, y): q = CAM.at_y(u, v, y); return at3(q[0], y, q[1])

def oval(ST, m, n=44, p=2.7, y=0):                                                         # smooth lengthwise loft: (x, half width, top z, bottom z)
    V, F = [], []; pw = lambda c: math.copysign(abs(c) ** (2 / p), c)
    for x, w, a, b in ST:
        for i in range(n): t = 2 * math.pi * (i + .5) / n; V.append(tuple(at3(x, y + w * pw(math.cos(t)), (a + b) / 2 + (a - b) / 2 * pw(math.sin(t)))))
    for k in range(len(ST) - 1):
        for i in range(n): j = (i + 1) % n; F.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
    F += [tuple(range(n))[::-1], tuple(range((len(ST) - 1) * n, len(ST) * n))]; o = mat(_mesh('oval', V, F, m), m); bpy.context.view_layer.objects.active = o; import bmesh as _b; q = _b.new(); q.from_mesh(o.data); _b.ops.recalc_face_normals(q, faces=q.faces); q.to_mesh(o.data); q.free(); return o
X_ = lambda u, v, y=0: CAM.at_y(u, v, y)[0]
def nose(o, pts, m, top=90, bot=-160):
    pts = pts + [(pts[-1][0] - 6, 40)]
    return cut(o, zpr(pts + [(-900, pts[-1][1]), (-900, -pts[-1][1])] + [(x, -y) for x, y in pts[::-1]], bot, top, m), op='INTERSECT')
def xl(Q, ST, m):                                                                          # section Q(y,z) carried through stations (x, y scale, z scale, z pivot)
    n = len(Q); V = [tuple(at3(x, y * a, zp + (z - zp) * b)) for x, a, b, zp in ST for y, z in Q]; F = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(ST) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(ST) - 1) * n, len(ST) * n))]
    o = mat(_mesh('xl', V, F, m), m); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(o.data); b.free(); return o
ZC = 0.0
def rotx(o, deg, zc=None):                                                                 # turn a part about the cylinder axis
    O0, ex, ey, ez = _ax(); C = at3(0, 0, ZC if zc is None else zc); k2 = ez.length_squared; c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    for v in o.data.vertices: d = v.co - C; y, z = d.dot(ey) / k2, d.dot(ez) / k2; v.co = C + ex * (d.dot(ex) / k2) + ey * (y * c - z * s) + ez * (y * s + z * c)
    o.data.update(); return o
def pips(T, P, st, r, m, seed=1):                                                          # leather grain: small domes scattered on the real skin inside a photo outline
    import random as _r; g = _r.Random(seed); out = []; kk = (at3(1, 0, 0) - at3(0, 0, 0)).length; U, W = [q[0] for q in P], [q[1] for q in P]; V, F = [], []; R0 = []
    ins = lambda x, y: sum(((P[i][1] > y) != (P[i - 1][1] > y)) and x < (P[i - 1][0] - P[i][0]) * (y - P[i][1]) / (P[i - 1][1] - P[i][1]) + P[i][0] for i in range(len(P))) % 2
    y, k = min(W), 0
    while y < max(W):
        x = min(U) + (k % 2) * st / 2
        while x < max(U):
            a, b = x + g.uniform(-.3, .3) * st, y + g.uniform(-.3, .3) * st
            if all(ins(a + i, b + j) for i, j in ((2, 0), (-2, 0), (0, 2), (0, -2))):
                h = hit(T, a, b)
                if h[0] is not None: R0.append((h[0], h[1], r * g.uniform(.75, 1.25), g.uniform(0, 1)))
            x += st
        y += st * .87; k += 1
    for s in (1, -1):
        V, F = [], []
        for c, n, r_, t0 in R0:
            u = n.orthogonal().normalized(); w = n.cross(u); i0 = len(V); V += [tuple(mir(c + (u * math.cos(t0 + j * math.pi * .4) + w * math.sin(t0 + j * math.pi * .4)) * r_ * f * kk + n * e * kk, s)) for f, e in ((1, -.12), (.6, .26)) for j in range(5)]; F += [(i0 + j, i0 + (j + 1) % 5, i0 + 5 + (j + 1) % 5, i0 + 5 + j) for j in range(5)] + [tuple(range(i0 + 5, i0 + 10))]
        out.append(fix_(mat(_mesh('pip', V, F, m), m)))
    return out
def braid(L, r, m, dk):                                                                    # six twisted copper strands over a dark core, kept light
    C = smooth_([tuple(q) for q in L], 5); C = [at3(*(lambda q: (q[0], y, q[1]))(CAM.at_y(u, v, y))) for u, v, y in C]; k = (at3(1, 0, 0) - at3(0, 0, 0)).length; out = [mat(tube_path('bc', C, r * .8, dk, 8), dk)]; N = None; D = 0; fr = []
    for i, c in enumerate(C):
        a = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); N = (a.orthogonal() if N is None else N - a * N.dot(a)).normalized(); D += (c - C[i - 1]).length / k if i else 0; fr.append((c, N.copy(), a.cross(N), D))
    for h in range(6): ph = 2 * math.pi * h / 6; out.append(mat(tube_path('bs', [c + (n * math.cos(ph + d * .24) + b * math.sin(ph + d * .24)) * r * .7 * k for c, n, b, d in fr], r * .42, m, 3), m))
    return join('brd', out)
def scr(u, v, Y, r, s, p): p += [disc(u, v, Y + .06, r * 1.3, 1.6, s, M['blk'], 36), disc(u, v, Y + .5, r * 1.12, 1.8, s, M['stl2'], 36), disc(u, v, Y + .56, r * .9, 1.8, s, M['blk'], 32), disc(u, v, Y + .7, r * .66, 1.9, s, M['stl'], 28), disc(u, v, Y + .75, r * .36, 1.9, s, M['drk'], 6)]
def mq(P): return [CAM.at_y(u, v, y) for u, v, y in P]                                      # traced points, each on its own depth plane -> side outline in mm
def ml(ST, m):                                                                             # loft through full half sections: ST = [(x, [(y, z) top to bottom])]
    Q = [(x, hs(h)) for x, h in ST]; n = len(Q[0][1]); V = [tuple(at3(x, y, z)) for x, q in Q for y, z in q]
    F = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(Q) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(Q) - 1) * n, len(Q) * n))]
    return fix_(mat(_mesh('ml', V, F, m), m))
def widthx(o, L):                                                                          # half width scaled along the gun: L = [(x mm, factor)] front to back
    O0, ex, ey, ez = _ax(); k = ex.length_squared
    for v in o.data.vertices:
        d = v.co - O0; x = d.dot(ex) / k; f = L[0][1] if x >= L[0][0] else L[-1][1]
        for (a, fa), (b, fb) in zip(L, L[1:]):
            if b <= x <= a: f = fa + (fb - fa) * (a - x) / (a - b); break
        v.co += ey * (d.dot(ey) / k) * (f - 1)
    return o
def rep(P, w0, wf):                                                                         # points seen on a wall of varying width, re-aimed onto the plane w0
    out = []
    for u, v in P: w = wf(u); x, z = CAM.at_y(u, v, w); out.append(tuple(CAM.proj(x, w0, z)[:2]))
    return out
def cut2(o, Q, y0, m, y1=60): Q = tri(Q); return cut(cut(o, yprism(Q, y0, y1, m)), yprism(Q, -y1, -y0, m))       # both walls opened down to y0
def fin(o, w=.6): return bevel(tidy(o), w, 2, 28)

_ln0 = lnC
def lnC(T, path, s, *a, **k):                                                               # far side = exact mirror of the near stroke
    q = _ln0(T, path, 1, *a, **k)
    if q is None or s > 0: return q
    for v in q.data.vertices: v.co.y = -v.co.y
    q.data.flip_normals(); return q
def _pm(u, v, Y): a = CAM.at_y(u, v - 5, Y)[1]; b = CAM.at_y(u, v + 5, Y)[1]; return (a - b) / 10     # mm per photo px at this depth
def dk(u, v, Y, r, d, s, m, n): return disc(u, v, Y, r * _pm(u, v, Y), d, s, m, n)
def sr(u, v, Y, r, s, p): return scr(u, v, Y, r * _pm(u, v, Y) * 1.15, s, p)
def conf(P, T, s, h, m, st=3.0, sk=1.6):                                                    # skin-hugging pad: traced outline diced fine and laid on the real surface, with a skirt
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((a, b, 0)) for a, b in P]); U = [a for a, _ in P]; W = [b for _, b in P]
    for ax, lo, hi in ((0, min(U), max(U)), (1, min(W), max(W))):
        c = lo + st
        while c < hi - .3: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(c, 0, 0) if ax == 0 else (0, c, 0), plane_no=(1, 0, 0) if ax == 0 else (0, 1, 0)); c += st
    kk = (at3(1, 0, 0) - at3(0, 0, 0)).length; bm.verts.ensure_lookup_table(); cu, cv = sum(U) / len(U), sum(W) / len(W); H = {}
    for v in bm.verts:
        q = None
        for t in (0, .02, .05, .1, .18): q = hit(T, v.co.x + (cu - v.co.x) * t, v.co.y + (cv - v.co.y) * t); 
        for t in (0, .02, .05, .1, .18):
            q = hit(T, v.co.x + (cu - v.co.x) * t, v.co.y + (cv - v.co.y) * t)
            if q[0] is not None: break
        H[v] = q
    bd = [e for e in bm.edges if e.is_boundary]; bv = {v for e in bd for v in e.verts}
    for v, q in H.items():
        if q[0] is not None: n = q[1] if q[1].y * at3(0, 1, 0).y >= 0 else -q[1]; v.co = q[0] + n * kk * (h * (.55 if v in bv else 1))
    ex = bmesh.ops.extrude_edge_only(bm, edges=bd)['geom']
    for v in ex:
        if isinstance(v, bmesh.types.BMVert): v.co.y -= math.copysign(1, at3(0, 1, 0).y) * kk * sk
    if s < 0:
        for v in bm.verts: v.co.y = -v.co.y
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('conf'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('conf', me); bpy.context.collection.objects.link(o)
    n = sum(1 for _ in me.polygons); c = sum((q.normal.y * (1 if s > 0 else -1) * math.copysign(1, at3(0, 1, 0).y)) * q.area for q in me.polygons)
    if c < 0: me.flip_normals()
    return mat(o, m)

def band(P, Y0, Y1, m, s=1): return yprism(tri(mx(P, (Y0 + Y1) / 2)), min(s * Y0, s * Y1), max(s * Y0, s * Y1), m)
def MM(P, y): return [CAM.proj(x, y, z)[:2] for x, z in P]                                  # mm points -> photo px on plane y, so cq can take either
def holes(Q, T, s, st, r, m):                                                               # perforated sheet: dark round holes in a honeycomb, laid on the real wall
    V, F = [], []; U, W = [a for a, _ in Q], [b for _, b in Q]; kk = (at3(1, 0, 0) - at3(0, 0, 0)).length
    ins = lambda x, y: sum(((Q[i][1] > y) != (Q[i - 1][1] > y)) and x < (Q[i - 1][0] - Q[i][0]) * (y - Q[i][1]) / (Q[i - 1][1] - Q[i][1]) + Q[i][0] for i in range(len(Q))) % 2
    y, k = min(W), 0
    while y < max(W):
        x = min(U) + (k % 2) * st / 2
        while x < max(U):
            if all(ins(x + a, y + b) for a, b in ((1.4, 0), (-1.4, 0), (0, 1.4), (0, -1.4))):
                q = hit(T, x, y)
                if q[0] is not None:
                    n = q[1] if q[1].y * at3(0, 1, 0).y >= 0 else -q[1]; a = n.orthogonal().normalized(); b = n.cross(a); c = q[0] + n * kk * .06; j = len(V)
                    for i in range(8): v = c + (a * math.cos(i * math.pi / 4) + b * math.sin(i * math.pi / 4)) * kk * r; V.append((v.x, v.y * s, v.z))
                    F.append(tuple(range(j, j + 8)) if s > 0 else tuple(reversed(range(j, j + 8))))
            x += st
        y += st * .87; k += 1
    o = mat(_mesh('hol', V, F, m), m); c = sum(q.normal.y * s * math.copysign(1, at3(0, 1, 0).y) for q in o.data.polygons)
    if c < 0: o.data.flip_normals()
    return o
def sr2(p, u, v, T, s, r):                                                                  # small socket screw standing on a leaning wall
    k = _pm(u, v, 24)
    for rr, h, m in ((r, .15, M['blk']), (r * .78, .3, M['stl2']), (r * .36, .42, M['blk'])):
        Q = [(u + rr * math.cos(i * math.pi / 7), v + rr * math.sin(i * math.pi / 7)) for i in range(14)]; q = conf(Q, T, s, h, m, 30, .4); p.append(q)
TT = {}
def on_(u, v, fn):                                                                          # photo px onto a wall whose half width depends on height
    a, b = 0.0, 90.0
    for _ in range(40):
        c = (a + b) / 2; z = CAM.at_y(u, v, c)[1]
        if c < fn(z): a = c
        else: b = c
    x, z = CAM.at_y(u, v, c)[:2]; return (x, c, z)
def V3(u, v, y): x, z = CAM.at_y(u, v, y)[:2]; return (x, y, z)
def nw(P):
    n = Vector((0, 0, 0))
    for a, b in zip(P, P[1:] + P[:1]): n += Vector(a).cross(Vector(b))
    return n.normalized()
def shell(VS, FS, m, t=3.0, b=.7, s=(1, -1), h=0, ax=(0, 0)):                               # folded plate: shared corners, real thickness, sharp chamfered folds
    P = [Vector(v) for v in VS]; N = [Vector((0, 0, 0)) for _ in P]; G = []
    for f in FS:
        c = sum((P[i] for i in f), Vector((0, 0, 0))) / len(f); n = nw([P[i] for i in f])
        if n.dot(Vector((ax[1] if len(ax) > 2 else 0, c.y - ax[0], c.z - ax[1]))) < 0: f = f[::-1]; n = -n
        G.append((f, n))
        for i in f: N[i] += n
    U = []
    for i, p_ in enumerate(P):
        n = N[i].normalized(); d = min([n.dot(q) for f, q in G if i in f] or [1]); U.append(n / max(.55, d))
    k = len(P); W = [tuple(p_ + u * h) for p_, u in zip(P, U)] + [tuple(p_ + u * (h - t)) for p_, u in zip(P, U)]; F = [tuple(f) for f, _ in G] + [tuple(i + k for i in f[::-1]) for f, _ in G]; E = {}
    for f, _ in G:
        for a, c in zip(f, f[1:] + f[:1]): E[(a, c)] = 1
    for (a, c) in E:
        if (c, a) not in E: F.append((c, a, a + k, c + k))
    out = []
    for g in s:
        o = mat(_mesh('sh', [tuple(at3(x, y * g, z)) for x, y, z in W], F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free()
        out.append(bevel(o, b, 1, 14) if b else o)
    return out
def oct_(a, c, zc=0): return [(c, zc + a), (a, zc + c), (a, zc - c), (c, zc - a), (-c, zc - a), (-a, zc - c), (-a, zc + c), (-c, zc + a)]
def plate(P, Y, y1, y0, m, b=.9, holes_=(), both=True):                                     # profile plate traced at depth Y, between half widths y0..y1; y0 < 0 = one solid through the middle
    out = []
    for g in ((1, -1) if y0 >= 0 else (1,)):
        o = yprism(tri(mx(P, Y)), *( (y0, y1) if g > 0 else (-y1, -y0)), m) if y0 >= 0 else yprism(tri(mx(P, Y)), -y1, y1, m)
        for H_ in holes_: o = cut(o, yprism(tri(mx(H_, Y)), -90, 90, m))
        out.append(bevel(tidy(o), b, 1, 28))
    return out
def arcb(r0, r1, z0, z1, xa, xb, m, s, n=8):                                               # strip of tube wall between two heights
    a0, a1 = math.asin(z0 / r1), math.asin(z1 / r1); A = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
    return xprism([(s * r1 * math.cos(a), r1 * math.sin(a)) for a in A] + [(s * r0 * math.cos(a), r0 * math.sin(a)) for a in A[::-1]], xa, xb, m)
def hose(L, y, r, m, amp=0):
    C = spl_([V3(u, v, y)[::2] for u, v in L], 5); n = len(C); return [one([(x, s * (y + amp * math.sin(i / n * 9)), z) for i, (x, z) in enumerate(C)], r, m, 14) for s in (1, -1)]
def hexes(p, P, T, s, m, r=2.0, st=3.9, w=.12):                                             # raised honeycomb lines inside a photo outline
    U = [a for a, _ in P]; W = [b for _, b in P]; k = 1 / _pm(sum(U) / len(U), sum(W) / len(W), 14); R, D = r * k, st * k; y, j = min(W), 0
    ins = lambda x, y: sum(((P[i][1] > y) != (P[i - 1][1] > y)) and x < (P[i - 1][0] - P[i][0]) * (y - P[i][1]) / (P[i - 1][1] - P[i][1]) + P[i][0] for i in range(len(P))) % 2
    while y < max(W) + D:
        x = min(U) + (j % 2) * D / 2
        while x < max(U) + D:
            C = [(x + R * math.cos(i * math.pi / 3 + .52), y + R * math.sin(i * math.pi / 3 + .52)) for i in range(7)]
            for a, b in zip(C, C[1:]):
                if ins(*a) and ins(*b): q = lnC(T, [a, b], s, m, w * 2, .12, 4); q and p.append(q)
            x += D
        y += D * .87; j += 1

def yc_(P, Y, m, a=-60, b=60): return yprism(tri(mx(P, Y)), a, b, m)
def ploft(ST, m, b=1.0):                                                                    # faceted body lofted along the bore; ST = [(x, half outline [(y, z)] bottom to top)], mirrored
    V, F = [], []; n = 2 * len(ST[0][1])
    for x, H_ in ST: V += [tuple(at3(x, y, z)) for y, z in H_] + [tuple(at3(x, -y, z)) for y, z in H_[::-1]]
    for k in range(len(ST) - 1): F += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    F += [tuple(range(n)), tuple((len(ST) - 1) * n + i for i in range(n))[::-1]]; o = mat(_mesh('pl', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return fl(bevel(o, b, 1, 14)) if b else o
def hull(L, m, md=None, b=.7):                                                              # crystal chunk: convex hull of traced points and their mirror images
    bm = bmesh.new(); [bm.verts.new(at3(x, s * y, z)) for x, y, z in L for s in (1, -1)]; r = bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=list({g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert) and g.is_valid}), context='VERTS')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.dissolve_limit(bm, angle_limit=.12, verts=bm.verts[:], edges=bm.edges[:]); me = bpy.data.meshes.new('hull'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o); mat(o, m); return fl(bevel(o, b, 1, 14))
def srs(p, u, v, T, s, r, Y=34.4):                                                          # screw on the wall; a miss would fly off, so it becomes a disc at the known wall depth
    q = []; sr2(q, u, v, T, s, r)
    if all(-1.0 < (o.matrix_world @ c.co).x < .01 and abs((o.matrix_world @ c.co).y) < .08 for o in q for c in o.data.vertices): p += q; return
    for o in q: bpy.data.objects.remove(o, do_unlink=True)
    p += [disc(u, v, Y, r, .5, s, M['gud'], 20), disc(u, v, Y + .3, r * .5, .5, s, M['blk'], 6)]
def fl(o, a=.05):                                                                           # crisp facets: split the mesh at every fold so shading stays flat
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.split_edges(b, edges=[e for e in b.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > a]); b.to_mesh(o.data); b.free(); return o
def zsym(H): return [(y, z) for y, z in H] + [(-y, z) for y, z in H[::-1]]
def poly_(p, T, L, s, m, w, h=.16, k=4): [addp(p, lnC(T, [a_, b_], s, m, w, h, k)) for a_, b_ in zip(L, L[1:])]
def pb(P, w, m, b=3, H=(), segs=1, ang=24, Y=None):                                          # solid profile body traced on its near wall, half width w, chamfered all round
    Y = w if Y is None else Y; o = plate(P, Y, w, -1, m, 0)[0]
    for h in H: o = cut(o, yprism(tri(mx(h, Y)), -90, 90, m))
    return bevel(tidy(o), b, segs, ang)
def ps(P, y0, y1, m, b=.8, S=(1, -1)): return [bevel(yprism(tri(mx(P, y1)), min(s * y0, s * y1), max(s * y0, s * y1), m), b, 1, 24) for s in S]
def ln(p, T, L, m, w, h=.16, k=5): [poly_(p, T, L, s, m, w, h, k) for s in (1, -1)]
def scw(p, u, v, Y, r, m=None, S=(1, -1)):
    for s in S: p += [disc(u, v, Y, r * 1.3, .8, s, M['blk'], 32), disc(u, v, Y + .9, r, 1.8, s, m or M['stl2'], 32), disc(u, v, Y + 1.1, r * .72, 1.8, s, M['gud'], 32), disc(u, v, Y + 1.3, r * .42, 1.7, s, M['blk'], 6)]
def chk(P, n=2):
    for _ in range(n): P = [q for a, b in zip(P, P[1:] + P[:1]) for q in ((a[0] * .8 + b[0] * .2, a[1] * .8 + b[1] * .2), (a[0] * .2 + b[0] * .8, a[1] * .2 + b[1] * .8))]
    return P
def pill(u0, v0, u1, v1, h, n=6):
    r = h * .5; L = math.hypot(u1 - u0, v1 - v0); a, b = (u1 - u0) / L, (v1 - v0) / L; A_, B_ = (u0 + a * r, v0 + b * r), (u1 - a * r, v1 - b * r)
    return [(c[0] + r * (a * math.cos(q) - b * math.sin(q)), c[1] + r * (b * math.cos(q) + a * math.sin(q))) for c, o in ((B_, -math.pi / 2), (A_, math.pi / 2)) for q in [o + math.pi * k / n for k in range(n + 1)]]
def rg(y, z, r, n): return [(y + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
def slope_(o, f):
    I = o.matrix_world.inverted()
    for v in o.data.vertices:
        q = o.matrix_world @ v.co; s = 1 if q.y > 0 else -1; b = abs(q.y); z = q.z; q.y = s * (f(z) + .3 + max(0, min(.4, b - WB_[0]))); v.co = I @ q
    return o
WB_ = [0]
def txw(t_, a, b, Y, s, m, h, f): o = txs(t_, a, b, Y, s, m, h, 1); WB_[0] = min(abs((o.matrix_world @ v.co).y) for v in o.data.vertices); return slope_(o, f)
W8 = lambda z: 41 if z < 17 else 41 - (z - 17) * .985
WL = lambda z: 41 if z > -20.4 else 41 + (z + 20.4) * .396
W9 = lambda z: W8(z) + .52
WS_ = lambda z: 17 if z < 22 else 17 - (z - 22) * .278
def oc(a, zt=38.4, zb=-42, yt=19, yb=32, zu=17, zl=-20): return [(yb * .72, zb - 4), (yb, zb), (a, zl), (a, zu), (yt, zt), (4, zt + .4)]
def octf(a, b): return [(-(b + a * .414 - b), 0)]
def fac(L, m, th=3.4, b=.45):                                                               # one armour facet: photo points at their own depth, thickened toward the bore axis, plus its mirror
    P = [V3(*q) if len(q) == 3 else q for q in L]; c = Vector([sum(q[i] for q in P) / len(P) for i in range(3)]); n = Vector((0, 0, 0))
    for i in range(len(P)):
        a, d = Vector(P[i]) - c, Vector(P[(i + 1) % len(P)]) - c; n += a.cross(d)
    n.normalize(); r = Vector((c.x - 10, 0, c.z * .2)); n = -n if (c - r).dot(n) < 0 else n; o_ = []
    for s in (1, -1):
        V = [tuple(at3(q[0], s * q[1], q[2])) for q in P] + [tuple(at3(q[0] - n.x * th, s * (q[1] - n.y * th), q[2] - n.z * th)) for q in P]; k = len(P)
        o = mat(_mesh('fac', V, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m), m)
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o_.append(bevel(o, b, 1, 26))
    return o_
def build_barrel():                                                                         # wide launch tube: polished lip, stepped bands, ribbed bore
    A, G, D, K, W = M['tub'], M['gyb'], M['gyk'], M['blk'], M['whs']; p = []
    p.append(lx(0, 0, [(-70, 25.2), (-5, 25.2), (-.8, 27.4), (0, 28.4), (0, 33), (-1.2, 34.6), (-9.5, 34.6), (-10.4, 33.6), (-12.4, 33.6), (-13.4, 34.2), (-19, 34.2), (-20, 32.4), (-27, 32.4), (-28, 33.2), (-36, 33.2), (-37.4, 32), (-70, 32), (-70, 25.2)], A, 128))
    p.append(lx(0, 0, [(-1.4, 25.3), (-.4, 27.9), (.12, 28.2), (.12, 28.5), (-1.6, 25.1)], W, 128)); p.append(lx(0, 0, [(-62, 0), (-62, 25.4), (-64, 25.4), (-64, 0)], K, 64)); N = 44
    p.append(lx(0, 0, [(-3.6, 24.5), (-3.6, 25.3), (-63, 25.3), (-63, 24.5), (-3.6, 24.5)], M['drk'], 128))
    for i in range(N): a = 2 * math.pi * i / N; p.append(one([(-4.2, 24.4 * math.cos(a), 24.4 * math.sin(a)), (-62, 24.4 * math.cos(a), 24.4 * math.sin(a))], 1.15, G, 6))
    for x in (-23.5, -41, -46): p.append(lx(0, 0, [(x, 31.8), (x - .5, 33.0), (x - 1.8, 33.0), (x - 2.3, 31.8)], D, 128))
    return J('Barrel', [q for q in p if q])
def build_head():                                                                           # panther mask: every plate is its own facet, traced corner by corner
    H1, H2, H3, G, D, K, W = M['hs1'], M['hs2'], M['hs3'], M['gyb'], M['gyk'], M['blk'], M['whs']; p = []
    n1, nd, n0, b1, m7, m6 = (112.5, 295, 11), (105, 322, 7), (80, 340, 0), (159, 275, 11), (166, 293, 17), (122, 313, 14); mirror = lambda q: (V3(*q)[0], -V3(*q)[1], V3(*q)[2])
    m1, m2, m3, l1, l2, l3, l4 = (139, 329, 22.4), (197.5, 315, 29), (150, 372.5, 25.6), (91, 329, 4), (124, 337, 12.4), (84, 351, 1.5), (82.5, 341, .6); c1, c2, c3, c4, c6, c7, c8 = (161, 297, 18), (245, 295, 37), (271, 327, 42), (244, 331, 40), (250, 351, 41), (210, 351, 34), (302, 290, 44)
    e1, e2_, e3_, ed4 = (257, 274, 36), (231, 291, 33), (185, 291, 21.6), (305, 269, 42); r1, r2, r3, r4, r5, r6 = (172, 259, 13.4), (157, 274, 11), (199, 275, 20.4), (192, 262, 18), (175, 292, 18), (167, 290, 17); d1, d3, d5, d6 = (234, 237, 20.4), (295, 250, 34), (250, 257, 30), (259, 271, 34)
    # solid dark core behind the plates, bored for the tube
    core = [V3(*q) for q in (n1, b1, m1, m2, c2, c3, c6, c7, c8, d1, d3, d5, r1, r4, ed4, e1)]; core = [(x - 3.2, y * .93, z * .955) for x, y, z in core] + [(-88, 40, 34), (-88, 40, 4), (-88, 16, 54), (-60, 41, 4), (-86, 5, 57)]; o = hull(core, D, None, 0); p.append(cut(o, lx(0, 0, [(40, 0), (40, 33.9), (-140, 33.9), (-140, 0)], K, 96)))
    # nose bridge, nostrils and lip
    N1, B1 = V3(*n1), V3(*b1); q = [(N1[0], N1[1], N1[2]), (B1[0], B1[1], B1[2]), (B1[0], -B1[1], B1[2]), (N1[0], -N1[1], N1[2])]; bx = hull([N1, B1, (N1[0] - 2, 10, 44), (B1[0], 11, 47), (N1[0] + 1.6, 7.4, N1[2] - 1)], H1); p.append(bx)
    p.append(hull([V3(110, 299, 10.6), V3(105, 322, 7.4), V3(82, 339, 1.2), (4, 9, 48), (2, 6, 38), (9.6, 5.4, 49.6)], M['nos'])); [p.append(hull([(9.6, s * 2.6, 45.4), (8.6, s * 7, 47), (8.6, s * 7.4, 44.4), (10.2, s * 3.4, 43.4), (6, s * 5, 45)], K, None, 0)) for s in (1,)]
    p += fac([n1, b1, m7, m6], H3, 4); p += fac([m6, m7, c1, m2, m1], H1, 4); p += fac([m6, m1, l2, l1], H1, 4); p += fac([l1, l2, m3, l3, l4], H2, 4); p += fac([l2, m1, m3], H2, 5); p += fac([m1, m2, c7, m3], H3, 4.4)
    p += fac([c1, c2, m2], H1, 4); p += fac([m2, c2, c4], H1, 4); p += fac([c2, c3, c4], H1, 4); p += fac([m2, c4, c3, c6, c7], H2, 5); p += fac([c2, e1, c8, c3], H3, 4.4); p += fac([e1, ed4, c8], H3, 3.6)
    # eye socket: lower lid proud, dark slit behind
    p += fac([c1, r5, e3_, e2_, c2], H1, 3.4); p += fac([e2_, e1, c2], H1, 3.4); p += fac([(184, 291.6, 22), (199, 275, 21.4), (257, 273.6, 36.4), (232, 291.6, 33.8)], M['drk'], 1.6, 0); p += fac([(193, 290, 23), (199, 285, 24), (232, 286, 33.6), (229, 291, 33.6)], D, 1.4, .3)
    [p.append(q_) for q_ in fac([(203, 279, 23.6), (226, 280.4, 28.6), (221, 287.6, 28), (199, 286.4, 23.6)], M['cya'], .5, 0)] if 0 else None
    p += fac([r2, r1, r4, r5, r6], H2, 4); p += fac([r4, r3, r5], H2, 4); p += fac([r4, d5, d6, r3], H2, 4.4); p += fac([r1, d1, d5, r4], H1, 4.4); p += fac([d1, d3, d5], H1, 4.4); p += fac([d5, d3, ed4, d6], H3, 4.4); p += fac([d6, ed4, e1, r3], H2, 3)
    # crown, forehead and nape
    p.append(hull([(-39, 12.6, 68.2), (-78, 12.6, 63), (-36, 19, 65.6), (-56, 27, 63), (-20, 10, 61), (-88, 14, 54.6), (-60, 20, 55), (-24, 12, 56)], H1)); p.append(hull([(-19, 9.4, 60.6), (-30, 10.6, 62.6), (-20, 9.4, 58), (-30, 10, 57)], H2)); p.append(hull([V3(*r1), (-34, 19.6, 65.4), (-19, 9.6, 60.8), (-37, 13, 67), (-20, 11, 57), (-34, 16, 58)], H1))
    p.append(hull([(-56, 21, 60), (-87, 20, 53.6), (-90, 24, 49), (-56, 31, 59), (-86, 34, 49), (-60, 20, 52)], H1)); 
    # ears: raised frame around a dark hollow
    E2, E3, E4, E5, I0, I1, I2 = (319, 265, 40), (380, 258, 45), (386, 276, 47), (362, 325, 47), (320, 296, 45), (376, 269, 45.6), (357, 320, 46.6); p += fac([c8, E2, E3, I1, I0], H1, 4.6); p += fac([E3, E4, E5, I2, I1], H2, 4.6); p += fac([c8, I0, I2, E5, (321, 299, 46)], H2, 4); p += fac([(I0[0], I0[1], 41.6), (I1[0], I1[1], 41.8), (I2[0], I2[1], 42.4)], K, 2, 0); p += fac([(322, 297, 43), (332, 293, 43), (346, 314, 44), (346, 317, 44)], G, 2.4, .3)
    p.append(hull([V3(*c8), V3(*E2), V3(*E3), V3(*E4), V3(*E5), (-60, 30, 52), (-88, 30, 40), (-86, 34, 30)][:1] + [(-60, 30, 52), (-76, 34, 52), (-88, 34, 40), (-86, 38, 32), (-52, 36, 46)], D))
    # cheek guards
    o1, k1, k2, k3, o5, o2, o3, o7 = (321, 299, 46), (334, 329, 47), (346, 362, 47), (332, 375, 47), (319, 409, 46), (365, 342, 46), (369, 372, 45), (330, 430, 44); p += fac([c3, c8, o1, k1, k2, k3], H3, 5); p += fac([o1, E5, o2, k1], H1, 4.4); p += fac([k1, o2, o3, k2], H3, 4.6); p += fac([c3, k3, o5, c6], H2, 5); p += fac([k3, k2, o5], H1, 4); p += fac([k2, o3, o7, o5], H2, 5.6)
    for u, v, y in ((243, 323.6, 39), (268, 318, 41.6), (198.6, 345.6, 31.8), (292, 261, 39), (313, 303, 45.4), (258, 348.6, 41.4), (322, 405, 46.4), (332, 419, 45.6), (357, 375, 46.4)): p += [disc(u, v, y, 1.05, 1.0, s, K, 12) for s in (1, -1)]
    # fangs and teeth
    F = lambda L, m=W: p.extend([bevel(o_, .3, 1, 30) for o_ in [hull3([(x, s * y, z) for x, y, z in L], m) for s in (1, -1)]]); F([V3(122, 366, 14), V3(148, 372, 22), V3(136, 360, 20), V3(140, 402, 15.8), V3(130, 372, 13)], M['fng'])
    for y in (-8.6, -5.2, -1.8, 1.8, 5.2, 8.6): p.append(bevel(xprism([(y - 1.45, 25.6), (y + 1.45, 25.6), (y + 1.5, 33), (y - 1.5, 33)], 9.4 - abs(y) * .2, 5.2, M['fng']), .5, 1, 24))
    # lower jaw
    p.append(cut(prof_([(-4, -30), (-46, -30), (-46, -37), (-28, -44), (-7, -45)], -25, 25, D), lx(0, 0, [(40, 0), (40, 33.95), (-140, 33.95), (-140, 0)], K, 96), op='DIFFERENCE'))
    a, b, d, n, e, f, k = (100, 562, -19), (164, 581, 17), (221, 535, 31), (217, 577, 26), (200, 600, 19), (180, 608, 14.6), (239, 531, 33)
    p.append(hull([V3(*b), V3(*f), V3(183, 574, 20), (V3(*b)[0] - 5, 15, V3(*b)[2] + 1), (-14, 12, -50), (-12, 14, -44)], H2)); p += fac([(164, 581, 17), (183, 574, 20.6), e, f], H2, 5); p += fac([(183, 574, 20.6), d, n, e], H1, 5); p += fac([d, k, (224, 569, 29), n], H2, 5); p.append(hull([V3(155, 584, 14), V3(166, 606, 12), V3(152, 592, 13), (-10, 10, -48)], D))
    p += fac([k, (272, 497, 41), (281, 507, 41.4), (306, 502, 42), (300, 527, 39), (258, 553, 35), (225, 569, 30)], H2, 6); [p.extend(fac(L, H1, 3)) for L in ([k, (264, 492, 39.6), (272, 497, 41), (240, 530, 33.6)],)]
    F([V3(150, 543, 14.2), V3(176, 567, 20), V3(164, 583, 17), V3(158, 576, 11), V3(170, 572, 12)], M['fng'])
    for y in (-8, -4.8, -1.6, 1.6, 4.8, 8): p.append(bevel(xprism([(y - 1.35, -44), (y + 1.35, -44), (y + 1.3, -36.2), (y - 1.3, -36.2)], .6 - abs(y) * .15, -3.6, M['fng']), .5, 1, 24))
    # collar between mask and body
    p.append(bevel(cut(ploft([(-34, oc(38, 36, -34, 18, 26, 16, -16)), (-37, oc(41, 38, -36, 18, 28, 16, -17)), (-62, oc(41, 38, -38, 18, 29, 16, -17)), (-90, oc(38, 36, -38, 18, 28, 16, -17))], G, 0), lx(0, 0, [(40, 0), (40, 33.95), (-70, 33.95), (-70, 0)], K, 96), op='DIFFERENCE') if 0 else ring_(-34, -57, 41, G), .8, 1, 30))
    CL = [(273, 398), (283, 390), (309, 420), (314, 443), (310, 447), (286, 451), (281, 446)]; p += fac([(u, v, 41.6) for u, v in CL], G, 2.4, .7); p += fac([(u, v, 42.4) for u, v in ((292, 443), (313, 439), (312, 443.6), (293, 447))], K, .8, .1); p += fac([(u, v, 41.4) for u, v in ((274, 467), (315, 459), (309, 487), (277, 494), (275, 490))], H2, 3, .8); p += fac([(u, v, 41.8) for u, v in ((275, 494), (309, 487), (305, 501), (281, 507))], H2, 3, .7); p += [disc(u, v, 42.2, 1.1, .8, s, K, 12) for u, v in ((283, 398), (284, 499)) for s in (1, -1)]
    return J('Head', [q for q in p if q])
def hull3(L, m):
    bm = bmesh.new(); [bm.verts.new(at3(*q)) for q in L]; r = bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=list({g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert) and g.is_valid}), context='VERTS'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new('h3'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('h3', me); bpy.context.collection.objects.link(o); return mat(o, m)
def ring_(x0, x1, a, m, zb=-38):                                                             # octagon collar bored for the tube
    o = ploft([(x0, oc(a - 2, 36, zb + 2, 18, 27, 16, -16)), (x0 - 2, oc(a, 38, zb, 18, 28, 17, -17)), (x1, oc(a, 38, zb, 18, 28, 17, -17))], m, 0); B_ = lx(0, 0, [(40, 0), (40, 33.95), (-300, 33.95), (-300, 0)], M['blk'], 96); return tidy(cut(o, B_, op='DIFFERENCE'))
def build_body():                                                                           # octagon launcher body: blue shells, dark core, open wire channel, rail blocks
    B, BL, D, G, K, A, W_, C = M['tbl'], M['tbh'], M['gyk'], M['gyb'], M['blk'], M['stl2'], M['whd'], M['cya']; p = []
    core = xprism([(-15, 36.4), (15, 36.4), (36.4, 15), (36.4, -16), (30, -38), (22, -42), (-22, -42), (-30, -38), (-36.4, -16), (-36.4, 15)], -60, -316, M['drk']); p.append(core)
    up = lambda e=0: [(33, 6.6), (41 - e, 7.4), (41 - e, 17 - e * .4), (20 - e, 38.2 - e), (12, 38.4 - e)]
    o = ploft([(-56, up(1)), (-57.6, up()), (-340, up())], B, 0); o = cut(o, xprism([(-32, 0), (32, 0), (34, 14.6), (15, 35), (-15, 35), (-34, 14.6)], 0, -500, K)); o = cut(o, yprism([(-335.5, 60), (-318, 17), (-318, -10), (-360, -10), (-360, 60)], -60, 60, K)); p.append(bevel(fl(tidy(o)), .5, 1, 30)); T = tree(p[-1])
    lo = lambda e=0: [(24, -42.6 + e), (32.6 - e, -41.6 + e), (41 - e, -20.4), (39.4 - e, -13), (33, -12.4)]
    o = ploft([(-40, lo(1.4)), (-42, lo()), (-340, lo())], B, 0); o = cut(o, xprism([(-34, 0), (34, 0), (34, -19), (27, -39), (-27, -39), (-34, -19)], 0, -500, K)); o = cut(o, yprism([(-54.5, 0), (-54.5, -10), (-41.6, -43), (-41.6, -60), (0, -60), (0, 0)], -60, 60, K)); o = cut(o, yprism([(-318.6, 0), (-318.6, -20.4), (-306, -44), (-306, -60), (-400, -60), (-400, 0)], -60, 60, K))
    for i in range(4):
        u, v = 555 + i * 24.4, 440 - i * 7.6; o = cut(o, yprism(mx(pill(u - 13, v + 21.6, u + 13, v - 18, 8.6), 37.4), -60, 60, K))
    p.append(bevel(fl(tidy(o)), .5, 1, 30)); T2 = tree(p[-1])
    for s in (1, -1): p.append(bevel(xprism([(s * 35, -14), (s * 39.6, -14), (s * 40.4, -10), (s * 40.4, 8), (s * 35, 8)], -53, -72.4, B), .6, 1, 24))
    # white chevrons, lettering
    for s in (1, -1):
        for P in ([(429, 299), (434, 298), (471, 340), (478, 360), (467, 363.4), (460, 344)], [(443, 295), (466, 291.6), (504, 334), (511, 352), (490, 357.6), (483, 340)], [(478, 290.6), (500, 287), (541, 329), (546, 345), (524.6, 350), (517.6, 333)]):
            hi, lw = [q for q in P if q[1] < 335 or q in (P[2], P[5])], None; a0, a1, a2, a3, a4, a5 = P
            p.append(decal_([(a0, 24), (a1, 24), (a2, 41), (a5, 41)], W_, s)); p.append(decal_([(a5, 41), (a2, 41), (a3, 41), (a4, 41)], W_, s))
        rr = random.Random(7)
        for _ in range(70):
            u, v = rr.choice(((rr.uniform(446, 470), rr.uniform(292, 305)), (rr.uniform(482, 506), rr.uniform(288, 306)))); w = rr.uniform(.5, 1.3); y_ = 30
            for _k in range(6): y_ = W8(V3(u, v, y_)[2])
            y_ += .55; p.append(decal_([((u - w, v - w), y_ - .3), ((u + w, v - w * .8), y_ - .3), ((u + w * .8, v + w), y_ + .3), ((u - w, v + w), y_ + .3)], B, s, .1))
        for P in ([(463, 448), (475.5, 444.6), (442, 500), (431, 503)], [(486, 441), (507.4, 435), (476, 488), (454, 495)], [(517, 432), (539.6, 425), (510, 475), (487, 484)]): 
            A_ = lambda p_, q_, f_: (p_[0] + (q_[0] - p_[0]) * f_, p_[1] + (q_[1] - p_[1]) * f_); FF = [i_ / 14 for i_ in range(15)]
            for f0, f1 in zip(FF, FF[1:]): p.append(decw([A_(P[0], P[3], f0), A_(P[1], P[2], f0), A_(P[1], P[2], f1 + .004), A_(P[0], P[3], f1 + .004)], M['wh2'], s, WL, .32))
        for _ in range(80):
            f_ = rr.random() ** .7; e_ = rr.random(); u = 517 - 30 * f_ + e_ * 22; v = 432 + 52 * f_ - e_ * 7.6 + (1 - f_) * 1; w = rr.uniform(.4, 1.2); p.append(decw([(u - w, v - w), (u + w, v - w * .8), (u + w * .8, v + w), (u - w, v + w)], B, s, WL, .42))
        p += [txw('TC-78', (651, 276), (706, 263), 31, s, W_, 17, W8), txw('PRIDE LAUNCHER', (667, 291), (711, 281), 33, s, W_, 4.6, W8)]; p += [txw(t_, (658 - i * .8, 389 + i * 5.4), (658 + w_, 389 + i * 5.4 - w_ * .23), 39 - i * 1.4, s, W_, 3.4, WL) for i, (t_, w_) in enumerate((('KEEP PAWS CLEAR OF', 48), ('THE MOUTH WHEN ARMED', 44), ('40 X 53 CLAW ROUND', 38)))]
        for u, v in ((384, 380), (716, 302)): p += ps1([(u - 6, v - 2.6), (u + 6, v - 5.6), (u + 6, v + 1.8), (u - 6, v + 4.8)], 40.4, 41.5, K, s, .2)
    # glowing wire loom, rods and scale lining inside the channel
    for s in (1, -1):
        Fs = lambda L: [(x, s * y, z) for x, y, z in L]; WR = lambda L, r, m, gl=False: (GLW if gl else p).append(one(Fs([V3(*q) for q in smooth_(L, 5)]), r, m, 9))
        for dv, r, m, g in ((0, 1.35, C, True), (5.4, 1.25, A, False)): WR([(534, 362 + dv, 38.4), (556, 361 + dv, 39), (578, 365 + dv, 39.4), (592, 358 + dv, 39.6), (604, 346 + dv, 39.4), (616, 342 + dv * .7, 39), (636, 339 + dv * .7, 38)], r, m, g)
        WR([(534, 388, 38.8), (560, 381, 39.2), (590, 373, 39.4), (616, 366, 39.2), (636, 362, 38.6)], 1.25, C, True); WR([(536, 396, 38.6), (575, 384, 38.8), (606, 374, 38.8), (634, 367, 38.4)], 2.5, G); [p.append(one(Fs([V3(u, v, 38.8), V3(u + 5, v - 1.6, 38.8)]), 3.1, D, 12)) for u, v in ((538, 395.4), (602, 375.6), (626, 369))]
        for i in range(7):
            for j in range(3): u, v = 540 + i * 13 + (j % 2) * 6, 353 + j * 7 - i * 3.2; p.append(bevel(yprism(tri(mx([(u, v), (u + 10, v - 2.4), (u + 10, v + 3), (u, v + 5.4)], 37)), min(s * 35, s * (36.8 + j * .1)), max(s * 35, s * (36.8 + j * .1)), M['bdg']), .3, 1, 24))
    # ribbed rail blocks
    for s in (1, -1):
        for x0, x1, solid in ((-71.6, -148, 0), (-228, -304.6, 1)):
            z = lambda x: 0; p.append(bevel(xprism([(s * 34, -12), (s * 43.4, -12), (s * 43.4, 7.4), (s * 34, 7.4)], x0 - 2, x1 + 1, K), .5, 1, 24)); L = 21.6; bx0, bx1 = (x0, x0 - L) if not solid else (x1 + L * .86, x1)
            q = hull3([(x, s * y, z_) for x in (bx0, bx1) for y, z_ in ((40, 8.6), (47.4, 8.6), (50, 5.6), (50, -9.6), (47.4, -13), (40, -13))], G); p.append(bevel(q, .9, 1, 24)); xm = (bx0 + bx1) / 2 - 1; o_ = lambda r, y0, y1, m, n: p.append(at_(ycx3_(xm, -2.6, r, s, y0, y1, m, n))); [o_(*k) for k in ((6.2, 48, 50.6, K, 32), (5.2, 48, 51.2, G, 32), (3.8, 48, 51.5, D, 32), (2.2, 48, 51.7, K, 6))]
            a, b = ((bx1 - 3.4, x1) if not solid else (x0, bx0 + 3.4)); n = 5; st = (b - a) / n
            for i in range(n):
                c0 = a + st * (i + .02); c1_ = c0 + st * .56; q = hull3([(x, s * y, z_) for x in (c0, c1_) for y, z_ in ((40, 8.2), (46.6, 8.2), (49, 5.4), (49, -9.4), (46.6, -12.6), (40, -12.6))], G); p.append(bevel(q, .7, 1, 24))
    # cylinder and tray under the shells
    p.append(lx(0, -47, [(-108, 0), (-108, 17), (-110, 18.4), (-222, 18.4), (-224, 17), (-224, 0)], D, 72)); q = ploft([(-104, [(10, -60), (17, -59), (21, -52), (24, -44), (24, -36)]), (-226, [(10, -60), (17, -59), (21, -52), (24, -44), (24, -36)])], D, 0); q = cut(q, xprism([(-60, -42), (60, -42), (60, -20), (-60, -20)], 0, -400, K)) if 0 else q; p.append(bevel(q, .8, 1, 24))
    TR = [(-216, [(12, -66), (22, -63), (29, -54), (30.4, -46), (30.4, -36)]), (-219, [(12, -67), (23, -64), (30, -55), (31.4, -46), (31.4, -36)]), (-322, [(12, -67), (23, -64), (30, -55), (31.4, -46), (31.4, -36)]), (-330, [(12, -64), (22, -61), (28, -54), (30, -46), (30, -36)]), (-380, [(12, -55), (22, -54), (28, -52), (30, -44), (30, -34)])]; p.append(bevel(ploft(TR, G, 0), .9, 1, 24)); scw(p, 678, 441, 30.4, 4.0, G)
    p.append(bevel(xprism([(-9, -74), (9, -74), (11, -71), (11, -60), (-11, -60), (-11, -71)], -92, -334, D), .6, 1, 24))
    for i in range(21): x = -96 - i * 11.3; p.append(bevel(xprism([(-8.4, -78), (8.4, -78), (12.6, -75), (12.6, -71), (9, -67), (-9, -67), (-12.6, -71), (-12.6, -75)], x, x - 5.8, G if i % 1 == 0 else D), .6, 1, 24))
    return J('Body', [q for q in p if q])
def at_(o): return o
def ycx3_(x, z, r, s, y0, y1, m, n): return yprism([(x + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], min(s * y0, s * y1), max(s * y0, s * y1), m)
def ps1(P, y0, y1, m, s, b=.8): return [bevel(yprism(tri(mx(P, y1)), min(s * y0, s * y1), max(s * y0, s * y1), m), b, 1, 24)]
def decw(L, m, s, f, off):                                                                   # painted patch snapped onto a sloped wall y = f(z)
    V = []
    for o_ in (off, -.6):
        for u, v in L:
            y = 38
            for _ in range(8): y = f(V3(u, v, y)[2])
            x, _, z = V3(u, v, y); V.append(tuple(at3(x, s * (y + o_), z)))
    k = len(L); o = mat(_mesh('dw', V, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
def decal_(L, m, s, th=.35):                                                                # painted quad laid on a sloped wall: each corner at its own depth
    P = [V3(u, v, y) for (u, v), y in L]; V = [tuple(at3(x, s * (y + .18), z + .12)) for x, y, z in P] + [tuple(at3(x, s * (y - .5), z - .3)) for x, y, z in P]; k = len(P); o = mat(_mesh('dc', V, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
def build_rail():                                                                           # full-length top rail, slots, picatinny pieces, rear hoop
    G, D, K, A = M['gyb'], M['gyk'], M['blk'], M['stl2']; p = []; R_ = lambda z=50, w=19, zt=52.4: [(w - 1, 34), (w, 36), (w, z - 5), (w - 3, z), (5, zt)]
    p.append(bevel(ploft([(-86, R_(49.6, 18, 53)), (-88, R_(50.6, 19, 54)), (-190, R_(50.6, 19, 54))], G, 0), .7, 1, 24)); o = ploft([(-191.4, R_(49, 19.4)), (-372, R_(49, 19.4))], G, 0)
    for u, v in ((572, 253.6), (630, 244.6), (681.6, 235.6), (725, 228.8)): o = cut(o, yprism(mx(pill(u - 9.6, v + 1.4, u + 9.6, v - 1.4, 9), 19.4), 15.4, 60, K)); o = cut(o, yprism(mx(pill(u - 9.6, v + 1.4, u + 9.6, v - 1.4, 9), 19.4), -60, -15.4, K))
    p.append(bevel(tidy(o), .7, 1, 24)); p.append(xprism([(-18, 34), (18, 34), (18, 45), (-18, 45)], -188, -194, K)); p.append(bevel(ploft([(-373, R_(46.6, 18.4, 49.4)), (-463, R_(46.6, 18.4, 49.4))], D, 0), .7, 1, 24)); p.append(bevel(ploft([(-462, R_(47, 19.4, 48.6)), (-466, R_(48.4, 19.8, 50)), (-541, R_(48.4, 19.8, 50)), (-545, R_(47, 19.4, 48.6))], G, 0), .8, 1, 24))
    p += ps([(396, 284), (478, 272.6), (482, 279.4), (402, 291.4)], 14, 20.6, D, .5); p += [disc(u, v, 19.9, 2.4, .8, s, K, 18) for u, v in ((516, 265), (843, 212)) for s in (1, -1)]
    # raised plate and short toothed rail
    p.append(bevel(hull([(-440, 15, 47), (-446, 13, 52.4), (-520, 13, 52.4), (-526, 15, 50), (-440, 11, 50), (-526, 11, 47)], D), .8, 1, 24)); p.append(xprism([(-9, 52), (9, 52), (9, 53.2), (-9, 53.2)], -450, -516, K)); p.append(bevel(xprism([(-10, 50), (10, 50), (11, 53), (11, 55.4), (-11, 55.4), (-11, 53)], -284, -371, D), .5, 1, 24))
    for i in range(8): x = -286 - i * 10.8; p.append(bevel(xprism([(-12, 54), (12, 54), (12.6, 55.4), (10.4, 58), (-10.4, 58), (-12.6, 55.4)], x, x - 5.6, G), .6, 1, 24))
    # hoop round the back of the shell
    H = lambda e=0: [(24, -30 + e), (36 - e, -24), (43 - e, -9), (43 - e, 18), (21 - e, 41 - e), (4, 42 - e)]; o = ploft([(-544, H(1)), (-546, H()), (-558, H()), (-560, H(1))], G, 0); p.append(bevel(o, .8, 1, 24)); p.append(bevel(hull([(-546, 19, 53), (-560, 19, 44), (-546, 22, 40), (-566, 20, 40), (-538, 18, 46)], G), .8, 1, 24))
    CP = [(914, 268), (930, 263.6), (932, 285), (918, 289), (912, 284)]; p += ps(CP, 36, 44.6, D, 1.2); p += ps([(916, 270.4), (926, 267.6), (927, 282), (918, 284)], 40, 45.2, G, .5); ln(p, tree(p[-1]), [(920, 272), (924, 271), (924.6, 279), (920.4, 280)], K, .6); return J('Rail', [q for q in p if q])
def build_drum():                                                                           # vented round-carrier cassette with glowing coils: the part that comes out on reload
    G, D, K, A, C = M['gyb'], M['gyk'], M['blk'], M['stl2'], M['cya']; p = []; Q = lambda e=0: [(22, -44 + e), (32 - e, -42 + e), (42 - e, -20), (42 - e, 17.4), (20.4 - e, 38.8 - e), (4, 39.4 - e)]
    o = ploft([(-318, Q(1)), (-319.6, Q()), (-393, Q()), (-394.6, Q(1))], G, 0); o = cut(o, xprism([(-14, 34), (14, 34), (36, 14), (36, -18), (27, -38), (-27, -38), (-36, -18), (-36, 14)], -310, -388, K))
    for u, v in ((722.6, 268.6), (741, 264), (760.4, 260)): o = cut(o, yprism(mx(pill(u - 5.4, v - 15, u + 5.4, v + 15, 11), 32), -60, 60, K))
    WN = [(727, 304), (733, 300), (770, 292), (776, 294), (777, 322), (772, 329), (738, 343.6), (727, 344)]; o = cut(o, yprism(tri(mx(WN, 42)), -60, 60, K))
    for u, v in ((727, 372), (745, 366), (762.6, 362)): o = cut(o, yprism(mx(pill(u + 4, v - 12, u - 4, v + 12, 9), 37), -60, 60, K))
    p.append(bevel(fl(tidy(o)), .6, 1, 30)); T = tree(p[-1]); p.append(lx(0, 0, [(-322, 0), (-322, 33), (-324, 34), (-388, 34), (-390, 33), (-390, 0)], M['drk'], 72))
    for i in range(6): x = -328 - i * 11; p.append(lx(0, 0, [(x, 33), (x - .8, 34.8), (x - 3.2, 34.8), (x - 4, 33)], M['bdg'], 72))
    for s in (1, -1):
        Fs = lambda L: [(x, s * y, z) for x, y, z in L]; WR = lambda L, r, m, gl=False: (GDR if gl else p).append(one(Fs([V3(*q) for q in smooth_(L, 5)]), r, m, 9))
        for dv, g in ((0, 1), (5, 0), (18, 1), (24, 0), (32, 1)): WR([(726, 319 + dv, 36), (740, 318 + dv, 37.4), (750, 308 + dv, 38), (758, 303 + dv * .86, 37.6), (778, 300 + dv * .7, 36)], 1.3 if g else 1.6, C if g else A, bool(g))
        [GDR.append(ycx3_(V3(u, v, 36)[0], V3(u, v, 36)[2], 1.1, s, 24, 35.0, C, 12)) for u, v in ((720, 259), (738, 256), (756, 252), (727, 379), (744, 374), (762, 369), (755, 315))]; p += [disc(u, v, 42.2, 1.6, .5, s, K, 14) for u, v in ((783, 294), (782, 330))]
        ln(p, T, [(724, 298), (778, 286), (783, 292), (783, 326), (776, 334), (734, 350)], K, .5) if s == 1 else None
    return J('Drum', [q for q in p if q])
def build_shell():                                                                          # rear blue shell with stepped front panel, port plate, tail collar
    B, BL, D, G, K, A, W_ = M['tbl'], M['tbh'], M['gyk'], M['gyb'], M['blk'], M['stl2'], M['whd']; p = []; Q = lambda e=0: [(26, -27 + e), (34 - e, -25 + e), (41 - e, -10), (41 - e, 17), (20 - e, 38.2 - e), (4, 38.6 - e)]
    p.append(bevel(ploft([(-395.6, Q(1)), (-397, Q()), (-416, Q()), (-417, Q(.8))], B, 0), .5, 1, 24)); p.append(bevel(ploft([(-417.4, Q(.6)), (-418.4, Q(-.4)), (-546, Q(-.4))], B, 0), .5, 1, 24)); T = tree(p[-1]); p.append(bevel(ploft([(-559, Q(.4)), (-575, Q(.4)), (-592, [(20, -20), (29, -19), (36, -8), (36, 15), (18, 33), (4, 33.4)])], B, 0), .7, 1, 24)); p.append(lx(0, 0, [(-590, 0), (-590, 30), (-594, 30), (-594, 0)], K, 48))
    p += ps([(807, 291), (825.6, 290.4), (825.6, 311), (807, 319), (800, 318), (800, 292)], 37, 41.9, B, .9); ln(p, tree(p[-2]), [(806, 291), (826, 290), (826, 312), (806, 320)], K, .8)
    for s in (1, -1):
        for u, v in ((807, 235.6), (896, 218)): p.append(decal_([((u - 14, v - 1), 25), ((u + 8, v - 5.4), 25), ((u + 13, v + 5), 31), ((u - 7, v + 9), 31)], D, s)); p.append(decal_([((u - 7, v + 1.4), 27.4), ((u + 5, v - 1.4), 27.4), ((u + 8, v + 4), 30.6), ((u - 4, v + 6.4), 30.6)], G, s))
        p += [txw('PRIDE', (846, 248), (889, 237), 31, s, W_, 16, W9), txs('CLW-03', (867, 295), (903, 285), 41.5, s, W_, 20, 1)]; p += [txw(t_, (893, 231.6 + i * 5), (893 + w_ * .9, 231.6 + i * 5 - w_ * .22), 25 + i * 2.6, s, W_, 3.4, W9) for i, (t_, w_) in enumerate((('HEAVY LAUNCH', 25), ('LOT 09 MK 3', 22), ('EAR PRO REQD', 27)))]
    # grey lower receiver
    LR = [(-396, [(14, -48), (24, -46), (28.6, -40), (30, -26), (28, -20)]), (-398, [(14, -50), (25, -48), (29.6, -41), (31, -26), (28, -20)]), (-552, [(14, -46), (24, -44), (28.6, -38), (30, -24), (28, -18)]), (-566, [(14, -44), (22, -42), (26, -37), (27, -24), (25, -18)])]; p.append(bevel(ploft(LR, G, 0), .9, 1, 24)); T3 = tree(p[-1]); scw(p, 788.6, 372, 30, 3.0, G)
    for s in (1, -1):
        p += ps1([(809, 370), (827, 364), (827.6, 381), (811, 385)], 24, 32.4, D, s, .8); p += ps1([(813, 371.6), (824, 368), (824, 377), (814, 380.6)], 26, 33, G, s, .5); p += [txs('SAFE', (858, 351), (868, 347), 30.4, s, W_, 4, 1)]; p += [txs(t_, (894, 333 + i * 3.4), (904, 330 + i * 3.4), 29.6, s, W_, 2.4, 1) for i, t_ in enumerate(('CLW 03', 'PRIDE', '40 MM'))]
        p.append(at_(ycx3_(V3(880, 363, 30)[0], V3(880, 363, 30)[2], 6.4, s, 22, 34.4, D, 28))); q = hull3([(x, s * y, z) for x, y, z in [V3(872, 358, 36), V3(872, 367, 36), V3(892, 356, 35), V3(892, 363, 35), V3(872, 358, 31), V3(872, 367, 31), V3(892, 356, 31), V3(892, 363, 31)]], G); p.append(bevel(q, .8, 1, 24)); p += [pl([(u, 382 + i * 1.6 - (u - 777) * .3), (u + 3, 381 + i * 1.6 - (u - 777) * .3), (u + 3, 391 + i * 1.6 - (u - 777) * .3), (u, 392 + i * 1.6 - (u - 777) * .3)], 30, .6, .2, W_, s, .2) for i in range(1) for u in (777, 781.6, 786)]
    # end plate with sling slot
    EP = [(912, 322), (946, 290), (951, 288), (951, 342), (944, 348), (932, 349.6), (911, 346.6)]; p.append(pb(EP, 15, D, 1.6, ([(934, 322), (939, 320), (939.6, 336), (934, 338)],), 1)); return J('Shell', [q for q in p if q])
def build_chin():                                                                           # hinged blue block under the mask with a dark mechanism recess
    B, D, G, K, A = M['tbl'], M['gyk'], M['gyb'], M['blk'], M['stl2']; p = []; P = [(361, 534), (436, 512), (438, 552), (426, 566), (404, 588), (394, 622), (385, 638), (372, 644), (350, 651.6), (360, 612)]
    q = zloft([(-37, 78, 132, 23), (-42, 77, 132, 25), (-62, 78, 125, 25.6), (-72, 79, 113, 24.8), (-82, 80.6, 106, 22.8), (-90, 83, 102, 20), (-95, 87, 98, 16.4)], B, 4.2); x = -78; q = cut(q, xprism([(-19.6, -38), (19.6, -38), (19.6, -61), (15.6, -63), (13.6, -82), (-13.6, -82), (-15.6, -63), (-19.6, -61)], x + 20, x - 19, K)); p.append(tidy(q)); p.append(xprism([(-19, -39), (19, -39), (15, -81.6), (-15, -81.6)], x - 17.6, x - 20, K))
    p.append(bevel(hull([(x - 2, 9, -48), (x - 5, 7, -78), (x - 16, 11, -46), (x - 16, 9, -81), (x - 6, 11, -60)], M['bdg']), .8, 1, 24)); [p.append(bevel(hull3([(x - 3, y - 5, -46), (x - 3, y + 5, -46), (x + 1, y - 4, -50), (x + 1, y + 4, -52), (x - 14, y - 5, -44), (x - 14, y + 5, -52)], G), .6, 1, 24)) for y in (-10, 0, 10)]
    p.append(bevel(xprism([(-20, -38), (20, -38), (24, -44), (24, -52), (-24, -52), (-24, -44)], -86, -128, B), 1.4, 1, 24)); p += [o for s in (1, -1) for o in (disc(381, 560, 25.4, 6.2, .6, s, K, 36), disc(379.6, 560, 25.6, 4.7, .6, s, M['tb2'], 32))]; return J('Chin', [q for q in p if q])
def build_foregrip():                                                                       # upright broomhandle: clamp, finger-grooved rubber, side rail, foot
    B, BL, D, G, K, A, R1 = M['tbl'], M['tbh'], M['gyk'], M['gyb'], M['blk'], M['stl2'], M['rbt']; p = []
    CL = [(516, 526), (570, 505), (571, 536), (558, 550), (546, 562), (516, 560)]; p.append(pb([(500, 531), (550, 517), (570, 505), (571.4, 534), (558, 549), (545, 566), (500, 566)], 20, B, 2.6, (), 2)); p.append(bevel(hull([(-156, 19.6, -66), (-184, 19.6, -68), (-156, 19.6, -78), (-184, 19.6, -82), (-154, 14, -64), (-154, 14, -82), (-184, 12, -90), (-160, 12, -88)], B), 1.4, 1, 24)); p += ps([(516, 536), (548, 524), (548, 549), (536, 552), (516, 560)], 14, 21.4, D, .6); scw(p, 540.6, 542, 21.4, 5.2, G)
    ST = [(-82, 170, 222, 18), (-87, 171, 218.6, 17), (-93, 172, 215.6, 16), (-101, 172.4, 214, 15.6), (-110, 172, 214.6, 16.2), (-122, 171.6, 216.6, 17.6), (-140, 171.8, 218, 18.2), (-170, 172.6, 218.4, 18.2), (-196, 171.4, 217.6, 18.6), (-208, 169.6, 216.4, 19.2), (-220, 168, 213.4, 19.8), (-229, 168.4, 206, 19.4), (-233.6, 169.6, 200, 18.4), (-236, 172, 194, 16)]
    p.append(zloft(ST, B, 0, 0, 3.6, 32)); TG = tree(p[-1])
    # rubber wrap: three finger swells with sharp creases, arched ends, flank panel ending in a clean line
    def at_(z, k):
        for a_, b_ in zip(ST, ST[1:]):
            if a_[0] >= z >= b_[0]: q = (z - a_[0]) / (b_[0] - a_[0]); return a_[k] + (b_[k] - a_[k]) * q
        return ST[-1][k]
    def rub(z0, z1, m, top, bot):
        R_ = []; k = 14
        for i in range(k + 1):
            f_ = i / k; z = z0 + (z1 - z0) * f_; w = math.sin(math.pi * f_) ** .5; e = (max(0, 1 - i / 5) ** 2 if top else 0) + (max(0, 1 - (k - i) / 5) ** 2 if bot else 0); g_ = .35 + .9 * w - .5 * e
            R_.append((z, at_(z, 1) - g_, at_(z, 2) + g_, at_(z, 3) + g_, 190 - 12 * e))
        return zloft(R_, m, 0, 0, 3.6, 32)
    p += [rub(-106, -141.0, R1, 1, 0), rub(-141.0, -171.8, R1, 0, 0), rub(-171.8, -217, R1, 0, 1), zloft([(z, at_(z, 1) - .2, at_(z, 2) + .2, at_(z, 3) + .2, 189) for z in (-137, -141, -145, -168, -172, -176)], M['bdg'], 0, 0, 3.6, 32)]
    # toothed rail on the side wall
    for s in (1, -1):
        p.append(bevel(yprism([(-187, -122), (-206, -122), (-206, -204), (-187, -204)], min(s * 15, s * 19.2), max(s * 15, s * 19.2), D), .8, 1, 24)); p.append(ycx3_(-196.6, -121, 8.4, s, 14, 18.6, D, 28))
        for i in range(6):
            z = -125 - i * 14.2; [p.append(bevel(hull3([(x + a * dx, s * y, zz) for dx in (0, 1) for y, zz in ((17, z), (21.4, z), (22.8, z - 2), (22.8, z - 6), (21.4, z - 7.6), (17, z - 7.6))], G), .5, 1, 24)) for x, a in ((-186.4, -6.4), (-200.4, -6.4))]
        for z in (-133.6, -195): [p.append(ycx3_(-196.6, z, r, s, 17, y1, m, n)) for r, y1, m, n in ((4.6, 19.8, K, 28), (3.8, 20.3, G, 28), (1.8, 20.6, K, 6))]
    p.append(bevel(prof_([(-183, -222), (-186, -212), (-205, -199.6), (-212, -201), (-214.6, -208), (-214, -215), (-206, -218), (-203, -215), (-189, -227)], -19.6, 19.6, D), .9, 1, 24)); p.append(prof_([(-188, -223), (-189, -214), (-205, -203.6), (-208, -206), (-208.6, -213), (-202, -214)], -20.0, 20.0, K)); p += [prof_([(-189, -221.6), (-203, -212), (-203, -213.4), (-189, -223)], s * 18, s * 20.6, A) for s in (1, -1)]; return J('Foregrip', [q for q in p if q])
def zloft(ST, m, c, b=.9, ex=None, n=24):                                                   # upright handle: stations (z, front x, back x, half width) in -x mm; ex = superellipse power for a hand-worn round section
    V, F = [], []
    if ex:
        f = lambda q: math.copysign(abs(q) ** (2 / ex), q); sec = lambda a, d, w: [(-(a + d) / 2 + (d - a) / 2 * f(math.cos(2 * math.pi * i / n)), w * f(math.sin(2 * math.pi * i / n))) for i in range(n)]
    else: n = 12; sec = lambda a, d, w: [(-a, -(w - c)), (-a, w - c), (-a - c * .32, w - c * .32), (-a - c, w), (-d + c, w), (-d + c * .32, w - c * .32), (-d, w - c), (-d, -(w - c)), (-d + c * .32, -(w - c * .32)), (-d + c, -w), (-a - c, -w), (-a - c * .32, -(w - c * .32))]
    for q_ in ST:
        z, a, d, w = q_[:4]; lim = -q_[4] if len(q_) > 4 else -1e9; V += [tuple(at3(max(x, lim), y if x >= lim else y * .9, z)) for x, y in sec(a, d, w)]
    k = len(ST); F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)] + [tuple(range(n)), tuple(range((k - 1) * n, k * n))]; o = mat(_mesh('zl', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return bevel(o, b, 1, 38) if b else o
def build_sight():                                                                          # flip-up frame with a hologram ladder, clamp screw, blue projector box
    B, BL, D, G, K, A, C, GL = M['tbl'], M['tbh'], M['gyk'], M['gyb'], M['blk'], M['stl2'], M['cya'], M['lens']; p = []; xr = -206
    p.append(bevel(hull([(-178, 13, 56), (-181, 15, 58.4), (-181, 15, 52), (-196, 16, 59.6), (-196, 16, 51), (-179, 13, 52)], D), .7, 1, 24)); p.append(bevel(ploft([(-196, [(8, 50), (18, 50), (19.4, 52), (19.4, 60), (17, 64)]), (-236, [(8, 50), (18, 50), (19.4, 52), (19.4, 62), (17, 66)])], D, 0), .7, 1, 24)); p.append(bevel(xprism([(-16.4, 62), (16.4, 62), (16.4, 68), (13, 72), (-13, 72), (-16.4, 68)], -200, -222, D), .8, 1, 24))
    for y in (-10.4, 0, 10.4): p.append(bevel(xprism([(y - 4.4, 62.6), (y + 4.4, 62.6), (y + 4.4, 68), (y - 4.4, 68)], -197.6, -201, G), .6, 1, 24))
    p.append(bevel(xprism([(-14, 70), (14, 70), (12, 74.6), (-12, 74.6)], -203, -214, D), .6, 1, 24))
    for s in (1, -1):
        o = prof_([(-197.4, 60), (-197.8, 72), (-199.6, 80), (-199.2, 108.6), (-200.4, 110), (-212, 110), (-214, 107.6), (-225.6, 73.4), (-228, 66), (-236, 62), (-236, 51), (-197, 51)], s * 17.4, s * 23, D); p.append(bevel(o, 1.0, 1, 24)); p.append(bevel(prof_([(-201.4, 78), (-201.6, 107), (-211.4, 107.6), (-223, 74), (-206, 74)], s * 22, s * 23.7, G), .5, 1, 24)); p.append(bevel(prof_([(-199.2, 101), (-199.2, 108.4), (-205, 108.4), (-205, 101)], s * 14.6, s * 19, D), .8, 1, 24))
        p.append(bevel(prof_([(-198, 52.4), (-198, 63), (-203, 67), (-214, 67.6), (-262, 62.6), (-262, 51.4)], s * 18, s * 21.6, G), .7, 1, 24)); p.append(bevel(prof_([(-244, 50.6), (-244, 62.4), (-263, 62.4), (-263, 51)], s * 18, s * 23, G), .7, 1, 24)); [p.append(ycx3_(x, z, 1.0, s, 22, 23.4, K, 10)) for x in (-247, -260) for z in (53.4, 60)]
        [p.append(ycx3_(-213, 58.6, r, s, y0, y1, m, 36)) for r, y0, y1, m in ((7.4, 18, 22.2, K), (6.6, 18, 24.6, A))]; p.append(prof_([(-209.4, 63), (-208.2, 61.8), (-216.6, 54.2), (-217.8, 55.4)], s * 24, s * 24.95, K)); p.append(txs('TC', (553, 160), (565, 158), 23.9, s, M['whd'], 6, 1))
    o = hull([(-222, 17, 66), (-222, 17, 71), (-226, 13, 74), (-280, 14, 74), (-291, 16.4, 71.4), (-293, 17.6, 67), (-292, 17.6, 51), (-222, 17.6, 51)], B); p.append(bevel(cut(o, zpr([(-224, -12), (-262, -12), (-268, -8), (-268, 8), (-262, 12), (-224, 12)], 65, 90, K)) if 0 else o, .7, 1, 24)); p.append(bevel(hull([(-222, 10.6, 73), (-224, 10, 75), (-262, 10, 75), (-266, 9, 73)], K), .3, 1, 24)); [p.append(ycx3_(-229, 69, r, s, 14, y1, m, 28)) for s in (1, -1) for r, y1, m in ((7, 18.2, D),)]
    [p.append(ycx3_(-281, 57.6, r, s, 16, y1, m, n)) for s in (1, -1) for r, y1, m, n in ((3.8, 18.2, K, 28), (3, 18.8, G, 28), (1.5, 19.1, K, 6))]
    # hologram ladder
    PN = [(-19.8, 76), (19.8, 76), (19.8, 130), (15.4, 135.4), (-15.4, 135.4), (-19.8, 130)]; GPN.append(xprism(PN, xr, xr - .5, GL)); g = lambda y0, z0, y1, z1, w=.3: GLW.append(one([(xr + .5, y0, z0), (xr + .5, y1, z1)], w, C, 5)); [g(*a, *b, .32) for a, b in zip(PN, PN[1:] + PN[:1])]; g(0, 81, 0, 126)
    for i in range(13): z = 81 + i * 3.75; w = 7.4 if i % 4 == 0 else 2.4; g(-w, z, w, z, .26)
    for z, l, r in ((81, '0', '0'), (96, '10', '16'), (111, '20', '25'), (126, '30', '30')):
        for t_, y in ((l, 12.6), (r, -12.6)): GLW.append(htx_(t_, y, z, xr + .5, C))
    GLW.append(one([(xr + .5, 2.2 * math.cos(k * math.pi / 8), 103.5 + 2.2 * math.sin(k * math.pi / 8)) for k in range(17)], .24, C, 5)); OPX['x'] = xr; OPX['c'] = (0, 103.5); print('OPTIC', xr, 103.5); return J('Sight', [q for q in p if q])
def prof_(L, y0, y1, m): return yprism(tri(L), min(y0, y1), max(y0, y1), m)
SEG7 = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '5': 'afgcd', '6': 'afgedc'}
def htx_(t, y, z, x, m, h=3.6, w=2.0):                                                       # small stroke digits that read correctly from behind the sight (left to right = falling y)
    o_ = []; n = len(t); G_ = dict(a=((0, 1), (1, 1)), b=((1, 1), (1, .5)), c=((1, .5), (1, 0)), d=((0, 0), (1, 0)), e=((0, 0), (0, .5)), f=((0, .5), (0, 1)), g=((0, .5), (1, .5)))
    for i, ch in enumerate(t):
        y0 = y + (n * (w + 1) - 1) / 2 - i * (w + 1)
        for k in SEG7[ch]: (a, b), (c, d) = G_[k]; o_.append(one([(x, y0 - a * w, z - h / 2 + b * h), (x, y0 - c * w, z - h / 2 + d * h)], .2, m, 5))
    return join('dg', o_)
def build_frame():                                                                          # pistol grip, trigger guard
    B, BL, D, G, K, A, R1, W_ = M['tbl'], M['tbh'], M['gyk'], M['gyb'], M['blk'], M['stl2'], M['rbt'], M['whd']; p = []
    TP = [(787, 384), (808, 378), (840, 370), (862, 362), (905, 349), (912, 352), (897, 360), (890, 384), (860, 392), (834, 398), (787, 402)]; p.append(pb(TP, 21, B, 2.4, (), 2))
    GP = [(845, 385), (870, 372), (893, 362), (889.6, 384), (890, 404), (894, 425), (905, 455), (914, 492), (921, 530), (923, 548), (908, 562), (894, 580), (868, 590), (874, 574), (871, 545), (867, 520), (861, 497), (858, 480), (858, 465), (846, 452), (838, 430), (836, 404)]; p.append(pb(GP, 15, B, 5.4, (), 3)); TG = tree(p[-1])
    HL = [(870, 586), (892, 580), (900, 566), (922, 548), (923, 555), (908, 574), (892, 592), (877, 600), (873, 594)]; p.append(pb(HL, 15.6, D, 1.6, (), 1)); PD = chk([(871, 447), (878, 439), (892, 453), (902, 480), (914, 530), (912, 540), (895, 557), (890, 554), (883, 510)], 1); p += ps(PD, 8, 16.6, R1, 1.0); ln(p, TG, PD + PD[:1], K, 1.3); p += [disc(859, 451, 15.2, 2.1, .5, s, K, 18) for s in (1, -1)]
    [p.append(txs('TC', (899, 532), (907, 526), 16.8, s, W_, 7, 1)) for s in (1, -1)]; ln(p, TG, [(841, 455), (855, 449), (866, 436), (869, 420), (868, 396), (860, 386)], BL, .9)
    # trigger guard
    GD = [(764, 420), (786, 404), (798, 398), (794, 416), (790, 440), (792, 452), (799, 465), (812, 463), (832, 453), (834, 460), (816, 472), (804, 478), (792, 487), (783, 488), (781, 470), (776, 440), (764, 424)]; p.append(pb(GD, 10.4, G, 1.8, (), 1)); p.append(bevel(hull([V3(764, 416, 14), V3(792, 400, 14), V3(766, 428, 11), V3(790, 420, 11), V3(774, 404, 14)], G), 1, 1, 24)); return J('Frame', [q for q in p if q])
def build_trigger():
    D, G = M['gyk'], M['gyb']; L = [(818, 394), (832, 390), (839, 398), (832, 420), (825, 440), (818, 452), (810, 450), (816, 436), (819, 416)]; p = [pb(L, 6, D, 1.6), pb([(808, 384), (836, 376), (838, 398), (812, 400)], 7, D, 1)]; p += ps([(822, 410), (833, 402), (832, 405), (824, 414), (817, 436), (814, 446), (812, 446), (818, 426)], 3, 6.6, G, .4); return J('Trigger', [q for q in p if q])
def build_stock():                                                                          # collapsible stock: grey buffer, blue cheek shell, open skeleton leg, butt pad
    B, BL, D, G, K, A, R1, W_ = M['tbl'], M['tbh'], M['gyk'], M['gyb'], M['blk'], M['stl2'], M['rbt'], M['whd']; p = []
    p.append(lx(0, 26, [(-585, 0), (-585, 17), (-587, 18.4), (-640, 18.4), (-700, 17), (-700, 0)], G, 72)); p.append(bevel(ploft([(-588, [(8, -30), (13, -29), (15, -26), (15, -4), (13, 2), (8, 4)]), (-760, [(8, -28), (13, -27), (15, -24), (15, -4), (13, 2), (8, 4)])], G, 0), 1, 1, 24)); p += ps([(954, 293), (984, 287), (1000, 268), (1004, 262), (956, 274)], 8, 16.4, G, .9); p += ps([(953, 297), (957, 292.6), (985, 285), (985, 289), (958, 297), (956, 304)], 8, 16.8, K, .3); p += ps([(953, 249), (962, 246), (966, 262), (953, 266)], 8, 17.2, D, .8); p += ps([(956, 252), (961, 250), (963, 259), (957, 261)], 8, 17.8, A, .5)
    S_ = lambda e=0: [(11, -6 + e), (15.6 - e, -4 + e), (17 - e, 2), (17 - e, 22), (12 - e, 40), (8, 44.4 - e), (3, 45 - e)]; S2 = lambda e=0: [(11, 4 + e), (15.6 - e, 6 + e), (17 - e, 12), (17 - e, 23), (12 - e, 40), (8, 44.4 - e), (3, 45 - e)]
    q = ploft([(-600, S2(3)), (-606, S2()), (-650, S2()), (-676, S_()), (-812, S_()), (-838, S_(3.4)), (-842, S_(4.4))], B, 0); p.append(bevel(q, .8, 1, 24)); T = tree(p[-1])
    p += [txw('TC 78', (1007, 204.4), (1027, 199), 14.4, s, W_, 13, WS_) for s in (1, -1)]; p += ps([(987, 235), (995.6, 232.6), (999, 251), (991, 253)], 14, 17.5, W_, .1); p += ps([(999.6, 231.4), (1006.6, 229.6), (1010.6, 247.6), (1002, 250)], 14, 17.5, W_, .1); p += [disc(1051, 233, 17.2, 2.0, .5, s, K, 18) for s in (1, -1)]
    LG = [(966, 318), (996, 311), (1004, 288), (1010, 256), (1050, 244), (1050, 386), (1032, 392), (1024, 391), (1020, 386), (1019, 376), (1008, 346), (1000, 326), (966, 329)]; HO = chk([(1014, 300), (1018, 292), (1030, 288), (1034, 300), (1033, 354), (1030, 359), (1026, 350), (1014, 312)], 1); q = pb(LG, 12, B, 2.8, (HO,), 2); p.append(tidy(q)); T4 = tree(p[-1]); ln(p, T4, [(1010, 318), (1026, 366), (1031, 372)], BL, .9); ln(p, T4, [(1032, 262), (1030, 384)], K, 1.4); p += ps([(1019, 268), (1033, 264), (1034, 280), (1028, 283), (1020, 279)], 8, 14.2, D, .7); p += ps([(1029, 264), (1037, 262), (1037, 280), (1031, 283)], 8, 15, G, .8)
    p.append(bevel(xl([(-12, 0), (12, 0), (15.4, 1), (15.4, 1), (12, 1), (-12, 1)], [(-836, 1, 1, 0)], D), .5) if 0 else pb([(1048, 184), (1054, 190), (1062, 204), (1062.6, 222), (1052.6, 372), (1050, 381), (1040, 388), (1046, 300)], 15.4, R1, 2.0, (), 1)); p.append(pb([(1040, 186), (1052, 190), (1054, 212), (1044, 378), (1036, 388), (1040, 300)], 15, K, 1)); return J('Stock', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('thx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101200 + i, **k)
    energy('cya', '#22dcd4', 1.3)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('thx_frs_gls', '#3a98aa', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Head', build_head), ('Body', build_body), ('Rail', build_rail), ('Drum', build_drum), ('Shell', build_shell), ('Chin', build_chin), ('Foregrip', build_foregrip), ('Sight', build_sight), ('Frame', build_frame), ('Trigger', build_trigger), ('Stock', build_stock)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN), ('GlowDrum', GDR)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 868, 480, 0); pr('TRIG', 818, 420, 0); pr('FORE', 497, 720, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'THUNDERCATS', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(824, 385, 0)), 'Drum': at3(-356, 0, 0)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
