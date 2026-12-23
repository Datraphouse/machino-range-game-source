# FALCON-56 long-range sniper (game id fal, build id fcx). Traced through the photo camera (refcam/fcx_vp.py) on Rare Grade/Falcon-56.jpg. Maker words and marks are our own.
# Moving: Mag, Trigger. Glow: GlowCyan; panels: PlasmaPanel; glass: OpticFrostHolo, OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'fcx_vp.py'\""))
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


PNL = []; FRO = []; xf_ = -464.5
def slab_free(ROWS, pw, m, n=56, sub=5):                                                   # hand form: rounded sections between the traced front and back edges, smoothed along the length
    A = [CAM.at_y(*r[0], 0) + CAM.at_y(*r[1], 0) + (r[2],) for r in ROWS]; A = [tuple(2 * a - b for a, b in zip(A[0], A[1]))] + A + [tuple(2 * a - b for a, b in zip(A[-1], A[-2]))]; C = []
    for i in range(1, len(A) - 2):
        for j in range(sub + (i == len(A) - 3)): t = j / sub; C.append([.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*A[i - 1:i + 3])])
    V = []
    for fx_, fz, bx, bz, w in C:
        for i in range(n): t = 2 * math.pi * i / n; e = lambda q: math.copysign(abs(q) ** (2 / pw), q); g = e(math.cos(t)); V.append(tuple(at3((fx_ + bx) / 2 + (fx_ - bx) / 2 * g, w * e(math.sin(t)), (fz + bz) / 2 + (fz - bz) / 2 * g)))
    K_ = len(C); F = [(n * k + i, n * k + (i + 1) % n, n * k + n + (i + 1) % n, n * k + n + i) for k in range(K_ - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(n * (K_ - 1) + i for i in range(n))]
    return fix_(mat(_mesh('gf', V, F, m), m))
def skin_(sec, P, Y, m, x0=20, x1=-1300): return cut(xprism(sec() if callable(sec) else sec, x0, x1, m), yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT')      # layer that follows the section, cut to a traced side outline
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
def build_brake():                                                                         # octagonal brake: grey front, blue rear sleeve
    A, B, K, H = M['gry'], M['blu'], M['gyd'], M['drk']; p = []; oc = lambda e=0: hs([(12 + e * .5, 26 + e), (25 + e, 11.8 + e * .4), (25 + e, -12 - e * .4), (12 + e * .5, -26 - e)])
    o = xprism(oc(), 0, -150, A); o = cut(o, lx(0, 0, [(5, 0), (5, 15), (0, 14.2), (-1.4, 13.2), (-140, 13.2), (-140, 0)], K, 72))
    for a, b in ((101, 147), (165, 201)): o = cut(o, xprism(hs([(9, 21), (20, 10), (20, -10), (9, -21)]), Xp(a, 350, 25), Xp(b, 350, 25), K))
    for W in ([(101, 321), (105, 317), (133, 317), (140, 324), (147, 335), (147, 374), (141, 381), (132, 390), (104, 391), (98, 385), (98, 326)], [(161, 318), (165, 315), (184, 314), (193, 322), (201, 331), (201, 370), (193, 380), (185, 386), (166, 387), (164, 376), (164, 330)]): o = cut(o, yprism(tri(mx(W, 25)), -40, 40, K))
    p.append(bevel(tidy(o), .9, 2, 28)); o = xprism(oc(.7), -90, -196, B); Q = mx([(206, 299)], 8) + mx([(221, 309)], 14) + mx([(261, 325), (261, 367)], 25) + mx([(219, 392), (206, 396)], 14); Q += mx([(321, 386)], 12) + mx([(332.6, 360), (332.6, 322)], 25) + mx([(320, 297)], 12); o = cut(o, yprism(tri(Q), -40, 40, B), op='INTERSECT'); p.append(bevel(tidy(o), 1.0, 2, 28)); T = tree(p[-1])
    for s in (1, -1):
        for v in (329, 354): q = pl(pill((320, v + 1.6), (324, v - 1.2), 1.7), 25.9, .5, .1, H, s, .1); p.append(q)
        p.append(lnC(T, [(264, 326), (327, 321)], s, M['blh'], .5, .05, 5))
    p.append(lx(0, 0, [(-122, 0), (-122, 13.6), (-128, 13.6), (-128, 0)], H, 48)); p.append(lx(0, 0, [(-100, 0), (-100, 17.2), (-470, 16.8), (-470, 0)], M['gu3'], 96)); T = tree(p[-1])
    p.append(bevel(lx(0, 0, [(-455, 0), (-455, 20), (-457, 22), (-467, 22.6), (-467, 0)], M['gyd'], 88), .8, 2, 28)); p.append(lx(0, 0, [(-451, 0), (-451, 19), (-456, 19), (-456, 0)], M['drk'], 72)); return J('Brake', p)
def us(e=0): return hs([(17 + e * .5, 49.6 + e), (31 + e, 26.8 + e * .3), (31 + e, 14)])
def ls(e=0): return hs([(27, -17), (31 + e, -20.6), (20 + e * .6, -45.4 - e)])
def build_hand():                                                                          # handguard: blue upper and lower shells, grey spine, vent bezel
    A, B, B2, K, H, G2, D = M['gry'], M['blu'], M['bl2'], M['chr'], M['drk'], M['gr2'], M['gyd']; p = []; xf = -464.5; Y = 31
    core = xprism(hs([(15, 47), (24, 26), (24, -18), (16, -42)]), xf - 9, Xp(1108, 280, 31), H); p.append(core)
    o = skin_(us(), [(716, 200), (1100, 190), (1100, 231), (1109, 264), (1038, 270), (716, 290.6)], Y, B); BZ = [(753, 246), (757, 244), (923, 234.6), (944, 253.6), (943, 256), (773, 266), (766, 262)]; T0 = tree(o); o = sink(o, T0, BZ, 2.4, H); p.append(bevel(tidy(o), 1.0, 2, 26))
    W = ([(760, 248.4), (799, 246), (811, 256), (809, 260.4), (774, 262), (769, 259)], [(820, 245), (860, 242.6), (871, 252.4), (869, 256.6), (833, 258.6), (828, 255)], [(880, 241.8), (919, 239.6), (929, 249), (927, 252.6), (890, 254.8), (885, 251.4)])
    for q in fp(T0, BZ, -2.3, .6, A):
        for w in W:
            for c in fp(T0, w, -6, 6, H): q = cut(q, c)
        p.append(bevel(tidy(q), .4, 2, 28))
    for w, L in zip(W, ([(764, 257.6), (790, 255.6)], [(824, 254.6), (849, 252.4)], [(884, 251), (907, 249)])): GLW.extend(fp(T0, [(L[0][0], L[0][1] - 2), (L[1][0], L[1][1] - 2), (L[1][0] + 2, L[1][1] + 1.6), (L[0][0] + 4, L[0][1] + 2)], -2.2, -1.3, M['cya']))
    o = skin_(ls(), [(716, 330), (960, 312), (1112, 300), (1112, 330), (1040, 340), (1000, 352), (893, 358.6), (880, 376), (857, 400), (716, 400)], Y, B); p.append(bevel(tidy(o), 1.0, 2, 26)); T1 = tree(p[-1])
    # front frame with its dark face and light slit
    fr = hs([(17.6, 50.4), (31.8, 27), (31.8, 15.2), (31.8, -20.6), (20.6, -46)]); inn = hs([(10.4, 42), (22.6, 24.4), (22.6, -17), (14, -38.6)]); o = xprism(fr, xf, xf - 15, B); o = cut(o, xprism(inn, xf + 9, xf - 30, B)); o = cut(o, xprism([(-60, 15), (60, 15), (60, -19.6), (-60, -19.6)], xf + 9, xf - 30, B)); p.append(bevel(tidy(o), 1.0, 2, 28)); p.append(bevel(xprism(hs([(11, 43), (23.4, 25), (23.4, -18), (14.6, -39.6)]), xf - 3, xf - 9, D), .4, 1, 28)); GLW.append(xprism([(-1.3, 41), (1.3, 41), (1.3, 25), (-1.3, 25)], xf - 2.6, xf - 3.4, M['cya'])); p.append(xprism([(-4, 41.6), (4, 41.6), (4, 24), (-4, 24)], xf - 2.8, xf - 3.4, H))
    # grey spine
    sp = hs([(8.6, 60.4), (16.8, 49.6), (16.8, 45)]); o = xprism(sp, xf - 4, -706, A); o = cut(o, yprism([(xf + 5, 49), (xf - 2, 49), (xf - 15, 60.6), (xf - 15, 90), (xf + 40, 90)], -40, 40, A)); p.append(bevel(tidy(o), .8, 2, 28))
    p.append(bevel(xprism(hs([(9, 55.6), (16.8, 49.6), (16.8, 45)]), -700, -1062, A), .6, 2, 28))
    # chin plate and bipod shoe
    o = skin_(hs([(27.6, -28), (22.6, -48.6), (12, -57)]), [(776, 356), (893, 348), (893, 359), (883, 367), (879, 379), (857, 402), (740, 402)], 26, B); p.append(bevel(tidy(o), .9, 2, 26))
    p.append(bevel(xprism(hs([(13, -42), (13, -54), (10, -57)]), -487, -618, K), 1, 2, 28)); p.append(bevel(xprism(hs([(17, -54), (17, -62), (13, -66)]), -512, -604, D), 1.4, 2, 28)); p.append(bevel(xprism(hs([(9, -60), (9, -74)]), -520, -592, H), 1, 2, 28))
    for s in (1, -1):
        p.append(lnC(tree(p[1]), [(709, 274), (900, 263), (1100, 251.6)], s, M['blh'], .45, .04, 5)); q = pl([(712, 282.4), (720, 282), (720, 285), (712, 285.6)], 31.2, .6, .1, H, s, .1); p.append(q)
    T = tree(p[1]); p += lay(T, [(931.4, 229.6), (952, 246), (969, 261), (976, 272)], [(949, 228.6), (970, 245), (984.6, 260), (995, 271)], M['wht'], 5) + lay(T, [(958.6, 228), (979, 244), (995, 259), (1004, 270.4)], [(1004, 225), (1023, 241), (1038.6, 256.6), (1047, 268)], M['wht'], 9)
    p += lay(T1, [(974, 326.4), (968, 337), (958, 351.4)], [(989, 325.4), (983, 336), (975, 350.6)], M['wht'], 5) + lay(T1, [(1000.6, 324.6), (995, 334.6), (986, 350)], [(1047, 321.6), (1041, 332), (1034, 341)], M['wht'], 9); return J('Hand', p)
def build_side():                                                                          # recessed energy window along the handguard, with its grey end block
    A, G2, H, D, K = M['gry'], M['gr2'], M['drk'], M['gyd'], M['blk']; p = []; Y = 29.4
    q = cq([(701, 292), (755, 290), (761, 295), (761, 335), (757, 339), (701, 343)], 30.2, 30.2, 2, A, r=.8)
    for a, b in ((727.6, 733), (745.6, 752)): q = cut(q, yprism(tri(mx([(a, 280), (b, 280), (b, 350), (a, 350)], 30.2)), 26.6, 50, H)); q = cut(q, yprism(tri(mx([(a, 280), (b, 280), (b, 350), (a, 350)], 30.2)), -50, -26.6, H))
    q = cut(q, xprism(hs([(23.6, 60), (23.6, -60)]), 0, xf_ - 9, H)); p.append(bevel(tidy(q), .8, 2, 28)); p.append(cq([(718, 288), (1045, 262), (1010, 330), (718, 350)], 25.4, 25.4, .2, H, r=.2))
    q = cq([(1036, 268), (1046, 268), (1022, 321), (1008, 322)], 30.4, 30.4, 1.6, G2, r=.6); p.append(bevel(q, .6, 2, 28))
    PNL.append(cq([(759, 292), (1040, 271), (1012, 318), (1003, 321), (760, 340)], 26.4, 26.4, .4, M['tgl'], r=.3))
    CE = ([(770, 294), (802, 291.4), (806, 296), (806, 324), (798, 332), (768, 334), (772, 318)], [(812, 288), (858, 284), (861, 288), (858, 294), (816, 297)], [(866, 283.6), (908, 280.4), (912, 284), (908, 290), (870, 292.4)], [(918, 279.6), (958, 276.6), (962, 280), (957, 286), (922, 288.4)], [(970, 276), (1020, 272.4), (1023, 277), (1007, 306), (1000, 312), (970, 314), (968, 296)], [(812, 319), (856, 315.6), (861, 319), (858, 325), (814, 329)], [(866, 315), (908, 311.6), (912, 315), (908, 320.6), (870, 324)], [(918, 310.6), (958, 307.4), (961, 311), (957, 316), (922, 319)])
    for s in (1, -1):
        for c in CE: PNL.append(pl(cr(c, 1, .1), 26.9, .8, .2, M['tdk'], s, .3))
        for a in ([(780, 297), (800, 295.4), (800, 306.6), (786, 308)], [(784, 310), (799, 308.6), (799, 311), (785, 312.4)], [(813, 298.6), (912, 291), (912, 296), (813, 304.4)], [(813, 306), (912, 298), (912, 299.8), (813, 308)], [(917, 288), (978, 283), (978, 288.6), (917, 294)], [(917, 296), (978, 291), (978, 292.8), (917, 298)], [(996, 286.6), (1017, 284.4), (1011, 298), (997, 299.6)], [(973, 312.6), (985, 311.6), (985, 312.8), (973, 313.8)]): GLW.append(pl(a, 27.3, .7, .15, M['cya'], s, .1))
        for w, a, b in (('KX56-RAIL-07', (816, 315), (850, 312.4)), ('FEED LINE CHARGE CELL', (890, 308), (956, 303))): GLW.append(txs(w, a, b, 27.1, s, M['cya'], 2.4, 1.2))
        rg = cr([(976, 283), (981, 279), (990, 278.6), (994, 283), (994, 302), (989, 308), (980, 308.6), (976, 304)], 1, .3); GLW.append(rim(rg, 27.4, s, M['cya'], .35)); PNL.append(pl(cr([(979, 285), (991, 284), (991, 303), (979, 304.6)], 1, .2), 27.4, .8, .2, M['tgl'], s, .3)); GLW.append(txs('07', (980, 296), (990, 295.2), 27.6, s, M['cya'], 5, 1.0))
        p.append(rim([(762, 293.6), (1035, 273), (1009, 317), (1002, 319.6), (762, 338)], 28.0, s, M['tea'], .8))
        for u in (809, 863, 915, 965): PNL.append(pl([(u - 2, 290 - (u - 809) * .075), (u + 2, 289.6 - (u - 809) * .075), (u + 1.2, 294 - (u - 809) * .075), (u - 1.2, 294 - (u - 809) * .075)], 27.4, .9, .2, M['tgl'], s, .2))
    return J('Side', p)
RSC = lambda e=0: hs([(17 + e, 46), (24.6 + e, 37), (30.6 + e, 9.6), (30.6 + e, -42)])
def build_receiver():                                                                      # grey receiver with its large energy window, magazine well and rear shroud
    A, B, B2, G2, H, D, K = M['gry'], M['blu'], M['bl2'], M['gr2'], M['drk'], M['gyd'], M['chr']; p = []; Y = 30.6
    P = [(1104, 238), (1240, 226), (1262, 217), (1290, 215), (1300, 262), (1251, 312), (1236, 328), (1110, 338.6), (1099, 326), (1097, 317), (1010, 322), (1040, 277), (1109, 272), (1111, 264)]
    o = skin_(RSC(), P, Y, A); T0 = tree(o); W = cr([(1117, 243.6), (1120, 242), (1219, 237), (1230, 244), (1236, 260), (1236, 297), (1231, 302), (1138, 307.4), (1138, 272)], 1, .1)
    for s in (1, -1): o = cut(o, yprism(tri(mx(W, 30.6)), 21 if s > 0 else -60, 60 if s > 0 else -21, H))
    BX = [(1109, 284), (1112, 280), (1122, 278.6), (1137, 278), (1137, 302), (1114, 305), (1110, 301)]
    for s in (1, -1): o = cut(o, yprism(tri(mx(BX, 30.6)), 26 if s > 0 else -60, 60 if s > 0 else -26, H))
    p.append(bevel(tidy(o), 1.0, 2, 26)); PNL.append(yprism(tri(mx(cr([(1114, 238), (1256, 229), (1256, 305), (1134, 312), (1134, 272)], 1, .02), 22)), -21.6, 21.6, M['tgl'])); T = tree(p[-1])
    for s in (1, -1):
        p.append(rim(W, 30.0, s, D, 1.0)) if 0 else None
        PNL.append(pl([(1134, 268), (1215, 262), (1215, 296), (1141, 302)], 22.2, .8, .2, M['tdk'], s, .2))
        for L, w in (([(1126, 256), (1138, 262), (1160, 279), (1214, 274)], 1.0), ([(1124, 264), (1136, 268), (1157, 284), (1213, 279.6)], 1.2), ([(1130, 258), (1192, 253), (1203, 268)], .7), ([(1192, 250), (1197, 247), (1206, 262)], .5)):
            q = [CAM.at_y(u, v, 22.8) for u, v in L]; GLW.append(one([(x, s * 22.8, z) for x, z in q], w, M['cya'], 6))
        for i, w in enumerate(('K56', '07A', 'C41', '88F', '2D0', 'E93')): GLW.append(txs(w, (1212, 268 + i * 5.4), (1221, 267.4 + i * 5.4), 22.9, s, M['cya'], 3.0, 1.0))
        for u, v in ((1138, 258), (1195, 252)): GLW.append(disc(u, v, 23.0, 2.0, .8, s, M['cya'], 20))
        p.append(pl(cr(BX, 1, .06), 26.2, .5, .1, H, s, .1)); p.append(disc(1113.6, 282.6, 27.6, 4, 1.6, s, D, 28)); GLW.append(pl([(1124, 285), (1135, 284), (1135, 298), (1124, 299)], 27, 1, .2, M['cya'], s, .1))
        for u in (1127.6, 1131.4): PNL.append(pl([(u - .4, 284), (u + .4, 284), (u + .4, 299), (u - .4, 299)], 27.2, .4, .1, M['tdk'], s, .05))
        for v in (289, 293.6): PNL.append(pl([(1123, v), (1136, v - 1), (1136, v), (1123, v + 1)], 27.2, .4, .1, M['tdk'], s, .05))
        p.append(lnC(T, [(1077, 269.6), (1082, 277), (1082, 316)], s, H, .5, .0, 5))
        for v in (281.6, 304.6): p.append(pl(pill((1088, v + 1.6), (1091, v - 1.6), 1.4), 30.8, .4, .1, H, s, .05))
        p.append(lnC(T, [(1240, 266), (1294, 262.6)], s, M['lgt'], .45, .04, 4))
    p += [bevel(q, .5, 2, 28) for q in fp(T, [(1232, 236), (1267, 232), (1272, 247), (1247, 249)], -1, .8, B2)]; GLW.extend(fp(T, [(1276, 245.6), (1292, 244.4), (1292, 247.6), (1276.6, 248.8)], -.6, .5, M['cya']))
    q = xprism(hs([(16.6, 50.4), (25.4, 39.4), (24.4, 36)]), Xp(1090, 230, 20), Xp(1256, 222, 20), B); q = cut(q, yprism(tri(mx([(1098, 180), (1300, 180), (1300, 210), (1252, 214), (1247, 228), (1100, 236)], 21)), -40, 40, B), op='INTERSECT'); p.append(bevel(tidy(q), .7, 2, 28)); q = cq([(1250, 216), (1294, 211), (1297, 217), (1256, 222)], 17.6, 17.6, 2, B2, r=.8); p.append(bevel(q, .6, 2, 28))
    # rear shroud steps
    for P2, w, m in (([(1286, 222), (1296, 212.6), (1314, 213.6), (1322, 218), (1330, 232), (1300, 236)], 15, G2), ([(1298, 226), (1326, 222), (1333, 231), (1334, 238), (1302, 243)], 19.6, A), ([(1296, 243), (1334, 238), (1339, 244), (1337, 249), (1298, 252)], 25, A)): q = cq(P2, w, w, 4, m, r=1.2); p.append(bevel(q, 1.0, 3, 28))
    # magazine well
    MW = [(990, 336.4), (1096, 328), (1108, 339.6), (1238, 329.6), (1239, 402), (1234, 410), (1226, 411.6), (1104, 382), (1096, 380), (1080, 349), (1070, 344), (990, 351)]; o = skin_(hs([(30.6, -20), (30.8, -44), (29, -60), (23, -110)]), MW, Y, B); T1 = tree(o); o = sink(o, T1, [(1121, 350), (1124, 348), (1223, 340.6), (1227, 344), (1225, 393), (1221, 398), (1210, 395), (1124, 373), (1121, 369)], 1.8, B2); p.append(bevel(tidy(o), 1.0, 2, 26))
    for s in (1, -1): p.append(lnC(T1, [(1122, 370), (1124, 373), (1210, 395), (1222, 398)], s, M['blh'], .8, .05, 6)); p.append(lnC(T1, [(1110, 340.6), (1236, 331)], s, M['blh'], .4, .05, 5))
    p.append(xprism(hs([(13, 22), (13, -64)]), -1000, -1118, H)); p.append(cq([(1216, 404), (1226, 409), (1231, 430), (1227, 435), (1217, 432)], 8, 8, 1.6, B2, r=1)); return J('Receiver', p)
def build_fore():                                                                          # moulded grey palm rest ahead of the magazine
    A, H = M['gry'], M['drk']; p = []; P = [(893, 358), (1000, 351.4), (1070, 345), (1080, 349), (1100, 377), (1105, 386), (1103, 404), (1097, 410.6), (1080, 410), (1062, 405.6), (1010, 378), (978, 381), (880, 390), (873, 387), (881, 379), (886, 366)]
    sec = hs(spl_([(28.6, -28), (29, -42), (27.4, -54), (23, -65), (17.6, -78), (13, -100)], 3)); o = skin_(sec, P, 27, A); T0 = tree(o); 
    for du in (0, 26, 52):
        for s in (1, -1): o = cut(o, yprism(tri(mx(cr([(910 + du, 386 - du * .08), (917 + du, 371 - du * .08), (921 + du, 368 - du * .08), (926.4 + du, 369.6 - du * .08), (919 + du, 385 - du * .08)], 1, .12), 28)), 24.4 if s > 0 else -60, 60 if s > 0 else -24.4, H))
    p.append(bevel(tidy(o), 1.4, 3, 28)); p += lay(T0, [(984.6, 354), (980, 366), (975, 377)], [(1033, 350.6), (1022, 364), (1010.6, 376)], M['wht'], 8, .2); return J('Fore', p)
def build_tube():                                                                          # rear energy cell under the cheek rest
    D, H, A = M['gyd'], M['drk'], M['gry']; p = []; x0, x1 = -1066, Xp(1493, 260, 23); q = lx(0, 3.4, [(x0, 0), (x0, 24), (x1 + 4, 24), (x1 + 1, 22.6), (x1, 20), (x1, 0)], M['tgl'], 96); PNL.append(q); T = tree(q)
    for s in (1, -1):
        for L, w in (([(1297, 272), (1344, 270), (1351, 262), (1365, 251.8), (1420, 249.6), (1478, 247), (1485, 249), (1488, 256), (1487, 268), (1482, 279), (1412, 284)], .9), ([(1296, 279), (1345, 276), (1353, 268), (1366, 254)], .7), ([(1290, 283.6), (1346, 279.4), (1360, 269.6), (1452, 264), (1458, 269)], .6), ([(1282, 293), (1335, 289)], .9), ([(1352, 243), (1395, 241.4)], .6), ([(1351, 243), (1356, 251), (1345, 266)], .4), ([(1440, 262), (1456, 261), (1469, 272)], .4)): gl(T, L, w)
        for w, a, b in (('CELL 56 / 12 KV', (1394, 260.6), (1424, 258.8)), ('RAIL CHARGE STORE', (1380, 267), (1424, 264.4)), ('F-56', (1453, 279), (1471, 278))): GLW.append(txs(w, a, b, 25.4, s, M['cya'], 3 if w != 'F-56' else 6.5, 1.2))
    p.append(lx(0, 3.4, [(x1 + 3, 0), (x1 + 1, 23), (x1 - 3, 23), (x1 - 3, 0)], D, 88)); p.append(lx(0, 3.4, [(x0 + 2, 0), (x0 + 2, 25), (x0 - 4, 25), (x0 - 4, 0)], D, 88)); return J('Tube', p)
def build_stock():
    A, B, B2, G2, H, D, K = M['gry'], M['blu'], M['bl2'], M['gr2'], M['drk'], M['gyd'], M['chr']; p = []
    ck = hs(spl_([(3, 41), (11, 39.4), (18.6, 35.4), (24, 29.6), (26.8, 20), (27, 6)], 3)); P = [(1366, 227), (1367, 221), (1375, 216), (1495, 209.6), (1510, 212.6), (1521, 224), (1524, 234), (1522, 240.6), (1420, 249.6), (1407, 237), (1396, 230.6), (1372, 232.6)]; o = skin_(ck, P, 26.6, B); p.append(bevel(tidy(o), 1.6, 3, 28)); T = tree(p[-1])
    p += lay(T, [(1482, 214), (1487, 226), (1482, 243)], [(1491, 213.6), (1497, 225), (1493, 242)], M['wht'], 5, .15) + lay(T, [(1497, 213.4), (1503, 225), (1498.6, 241.6)], [(1512, 217), (1521, 227), (1520, 239.6)], M['wht'], 6, .15)
    for s in (1, -1):
        for u in (1427.6, 1448.4): p.append(lnC(T, [(u, 232), (u + .4, 241)], s, H, 1.4, .02, 4)); p.append(lnC(T, [(u + 1.6, 232), (u + 2, 241)], s, B2, .4, .1, 4))
    Y = 20; OUT = [(1334, 294), (1340, 285), (1402, 281), (1413, 291), (1494, 283.6), (1519, 243), (1523, 225), (1541, 222.6), (1547, 238), (1547, 270), (1543, 285), (1541, 428), (1514, 426), (1519, 414), (1518, 375), (1458, 379), (1422, 427), (1413, 417), (1447, 365), (1432, 338), (1420, 306), (1338, 306.6)]; o = cq(OUT, Y, Y, 3, B, r=1.2); o = cut(o, yprism(tri(mx([(1440, 312), (1519, 304), (1524, 300), (1527, 303), (1527, 345), (1522, 360), (1456, 366), (1449, 356), (1436, 332)], Y)), -40, 40, B)); p.append(bevel(tidy(o), 1.0, 2, 28)); T1 = tree(p[-1])
    p += lay(T1, [(1451, 289.6), (1441, 305)], [(1465, 288.6), (1455, 304)], M['wht'], 4, .15) + lay(T1, [(1470, 288), (1461, 303.6)], [(1497, 286), (1490, 301.6)], M['wht'], 6, .15) + lay(T1, [(1499, 280), (1519, 247)], [(1500, 283), (1521, 249)], M['wht'], 5, .15) if 0 else lay(T1, [(1452, 288.4), (1443, 304)], [(1465, 287.6), (1456, 303.4)], M['wht'], 4, .15) + lay(T1, [(1471, 287.4), (1462, 303)], [(1496, 285.4), (1489, 301.4)], M['wht'], 6, .15)
    q = cq([(1494, 283), (1518, 244), (1524, 243), (1502, 283)], 20.8, 20.8, 1, M['wht'], r=.4); p.append(q); q = cq([(1433, 338), (1446, 319), (1448, 326), (1448, 356), (1444, 362)], 16, 16, 1, M['wht'], r=.4); p.append(q)
    for s in (1, -1): p.append(lnC(T1, [(1385.6, 284.6), (1386, 302)], s, H, .5, .0, 4)); p.append(pl(cr([(1534, 320), (1540, 318), (1539, 340), (1533, 342)], 1, .1), 20.3, .8, .2, H, s, .2)); p.append(disc(1530.6, 367, 21, 5, 2, s, B2, 32)); p.append(disc(1530.6, 367, 21.4, 2.6, 1, s, H, 24)); p.append(lnC(T1, [(1500, 285), (1542, 281.6)], s, M['blh'], .4, .05, 4))
    # charge boxes in the frame window
    p.append(cq([(1434, 308), (1528, 300), (1528, 362), (1450, 368)], 3, 3, .4, H, r=.4))
    for P2 in ([(1449, 317), (1471, 313.4), (1470.6, 354), (1450, 358)], [(1475, 312.6), (1490, 309), (1512, 307), (1512, 351), (1500, 360), (1475, 365)]): q = cq(P2, 14, 14, 3, A, r=1); p.append(bevel(q, .9, 2, 28))
    for s in (1, -1):
        for a in ([(1457, 315.6), (1467, 314.4), (1467, 316), (1457, 317)], [(1459, 352), (1466, 351), (1466, 352.6), (1459, 353.6)], [(1491, 350), (1507, 346.6), (1507, 349), (1491, 352.6)]): GLW.append(pl(a, 14.4, .7, .1, M['cya'], s, .1))
        for w, a, b in (('A12', (1494, 316), (1505, 315)), ('07-X', (1493, 347), (1506, 345.4))): GLW.append(txs(w, a, b, 14.2, s, M['cya'], 3.4, 1.1))
        p.append(pl([(1476, 316), (1488, 313), (1488, 358), (1476, 361)], 14.5, .8, .3, D, s, .3))
    p.append(cq([(1452, 360), (1522, 354), (1522, 360), (1456, 366)], 12, 12, .8, M['tea'], r=.4))
    # lower battery drum
    bs_ = hs([(9, -84), (17.4, -96), (17.4, -128), (10, -150)]); BP = [(1417, 424), (1446, 384), (1478, 380), (1510, 376), (1518, 386), (1517, 428), (1509, 434), (1438, 442), (1427, 438)]; q = skin_(bs_, [(a, b + (12 if b > 420 else -8 if b < 390 else 0)) for a, b in BP], 17.4, A); p.append(bevel(tidy(q), 1.2, 2, 28)); T2 = tree(p[-1])
    for a, b, m, e in ((1480, 1493, K, 1.0), (1511, 1518, B, .8)): x0, x1 = Xp(a, 410, 17.4), Xp(b, 410, 17.4); q = xprism(hs([(9 + e * .5, -84 + e), (17.4 + e, -96), (17.4 + e, -128), (10 + e * .5, -150 - e)]), x0, x1, m); p.append(bevel(q, .7, 2, 28))
    for s in (1, -1):
        for i, w in enumerate(('7C', 'F56', '0A2')): GLW.append(txs(w, (1458, 393 + i * 6), (1465, 392.6 + i * 6), 18.4, s, M['cya'], 5, 1.0))
        GLW.append(txs('0056', (1458, 422), (1469, 421), 18.4, s, M['cya'], 5, 1.0))
        for i in range(4): p.append(pl([(1498, 396 + i * 6), (1503, 395.6 + i * 6), (1503, 397 + i * 6), (1498, 397.4 + i * 6)], 17.8, .7, .1, H, s, .1))
    q = cq([(1440, 372), (1520, 366), (1520, 384), (1440, 390)], 9, 9, 1, K, r=.6); p.append(q)
    p.append(xprism(hs([(8, -86), (13, -94), (13, -130), (8, -142)]), Xp(1440, 410, 17), Xp(1530, 410, 17), K)); q = xprism(hs([(12, 27), (17, 20), (17, -20)]), Xp(1490, 250, 20), Xp(1530, 250, 20), B); p.append(bevel(q, 1, 2, 28))
    # butt pad and catch
    q = cq([(1536, 224), (1541, 222), (1556, 222.6), (1567, 231), (1571, 246), (1564, 300), (1565, 396), (1554, 425), (1528, 428), (1541, 396), (1541, 280), (1547, 250), (1545, 232)], 18.4, 18.4, 4, G2, r=1.4); p.append(bevel(q, 1.4, 3, 28)); T3 = tree(p[-1]); q = cq([(1557, 226), (1567, 234), (1570, 247), (1563, 300), (1564, 395), (1553, 424), (1546, 424), (1555, 394), (1554, 300), (1561, 250)], 19.4, 19.4, 4, K, r=1.4); p.append(bevel(q, 1.2, 3, 28))
    for s in (1, -1): p.append(lnC(T3, [(1551, 224), (1555.6, 245), (1549, 290), (1549, 395), (1538, 427)], s, H, .5, .0, 6)); p.append(bevel(pl(cr([(1530, 259), (1540, 256), (1550, 257.6), (1550, 273.6), (1539, 274.6), (1531, 270)], 1, .1), 21.4, 6, 1, A, s, 1), .6, 2, 28)); GLW.append(txs('3', (1532.4, 269), (1535, 268.6), 21.6, s, M['drk'], 4, 1.0)) if 0 else p.append(txs('3', (1532, 268.6), (1535.6, 268.2), 21.5, s, H, 4, 1.0))
    q = cq([(1508, 426), (1520, 380), (1530, 376), (1540, 390), (1538, 420)], 12, 12, 1, H, r=.6); p.append(q); return J('Stock', p)
def build_frame():                                                                         # trigger housing, thumbhole frame, grip
    A, B, B2, G2, H, D, K, R_ = M['gry'], M['blu'], M['bl2'], M['gr2'], M['drk'], M['gyd'], M['chr'], M['rub']; p = []
    q = cq([(1236, 331), (1250, 312), (1258, 306), (1340, 298), (1416, 300), (1416, 308), (1357, 312), (1330, 322), (1326, 331), (1319, 343), (1239, 351)], 19, 19, 2.6, G2, r=1.2); p.append(bevel(q, 1.0, 2, 28)); q = cq([(1240, 300), (1420, 288), (1420, 300), (1240, 316)], 14, 14, 1, K, r=.6); p.append(q)
    G_ = [(1238, 350), (1318, 343), (1327, 330), (1326, 374), (1337, 400), (1347, 425), (1353, 448), (1363, 454), (1346, 480), (1334, 501), (1322, 499), (1318, 488), (1322, 474), (1331, 474), (1342, 464), (1345, 448), (1334, 411), (1324, 398.6), (1310, 397.6), (1284, 399), (1246, 402), (1237, 410), (1226, 412), (1226, 400), (1237, 396)]; o = cq(G_, 15, 15, 2.4, B, r=1); o = cut(o, yprism(tri(mx(cr([(1240, 354), (1262, 351.6), (1290, 349), (1292, 352), (1290, 375), (1281, 389), (1270, 391), (1242, 393)], 1, .08), 15)), -40, 40, B)); p.append(bevel(tidy(o), 1.0, 2, 28)); T = tree(p[-1])
    OU = [(1322, 345), (1327, 334), (1334, 324), (1343, 319), (1357, 316), (1360, 310), (1412, 305), (1422, 310), (1433, 335), (1446, 362), (1433, 375), (1422, 402), (1405, 428), (1379, 447), (1362, 454), (1355, 447), (1343, 420), (1336, 400), (1325, 377)]; IN = [(1336, 333), (1344, 326), (1360, 318), (1396, 313.6), (1411, 332), (1418.6, 354), (1416, 373), (1401, 401), (1381, 427), (1364, 430), (1355, 424), (1344, 398), (1331, 372), (1328, 350)]
    o = cq(OU, 17.6, 17.6, 3, A, r=1.2); o = cut(o, yprism(tri(mx(cr(IN, 1, .12), 17.6)), -40, 40, D)); p.append(bevel(tidy(o), 1.8, 3, 28))
    q = cq([(1352, 452), (1364, 454), (1398, 434), (1415, 409), (1428, 421), (1411, 441), (1400, 446), (1389, 460), (1383, 474), (1356, 492), (1337, 499)], 11.6, 11.6, 2.4, A, r=1.2); p.append(bevel(q, 1.0, 2, 28))
    for s in (1, -1): p.append(disc(1371, 465.6, 14.4, 8, 5, s, A, 48)); p.append(disc(1371, 465.6, 15.2, 5.4, 2, s, B2, 40)); p.append(disc(1371, 465.6, 15.6, 3, 1.2, s, H, 32)); p.append(disc(1303, 330, 23.4, 7, 6, s, G2, 40)); p.append(disc(1303, 330, 24, 5.4, 2, s, D, 40)); p.append(bevel(pl(pill((1308, 328), (1322, 327), 4), 22, 3.6, 1, M['tea'], s, .8), .5, 2, 28)); p.append(disc(1292, 331, 19.4, 1.4, .8, s, H, 20)); p.append(lnC(T, [(1309, 352), (1309, 396)], s, M['blh'], .4, .05, 4)); p.append(lnC(T, [(1242, 398), (1280, 395), (1291, 384)], s, M['blh'], .4, .05, 4)); p.append(txs('57', (1339, 490), (1344, 487), 15.3, s, M['wht'], 4, 1.0))
    q = slab_free([((1288, 398), (1328, 396), 13), ((1289, 412), (1336, 409), 14.6), ((1293, 424), (1340, 421), 14.8), ((1303, 432), (1343, 432), 14.4), ((1309, 452), (1345, 450), 14.8), ((1312, 468), (1341, 466), 14.6), ((1314, 477), (1333, 476), 13.6)], 2.7, G2); p.append(q); q = slab_free([((1331, 477), (1343, 474), 15.2), ((1330, 488), (1346, 484), 15.4), ((1333, 500), (1340, 500), 14.4)], 3, B); p.append(q); return J('Frame', p)
def build_trigger():
    q = cq([(1262, 351), (1272, 350), (1278, 354), (1278, 373)] + spl_([(1277, 374), (1272, 384), (1267, 389)], 3) + spl_([(1258, 387), (1263, 376), (1264, 363)], 3), 4.6, 4.6, 1.4, M['gyd'], r=1); return J('Trigger', [bevel(q, 1.0, 3, 28)])
def build_mag():
    A, G2, B, H, D = M['gry'], M['gr2'], M['blu'], M['drk'], M['gyd']; p = []; q = cq([(1112, 372), (1217, 398), (1217, 466), (1116, 470), (1114, 420)], 16, 16, 2.4, G2, r=1); p.append(bevel(q, 1.0, 2, 28)); T = tree(p[-1])
    for s in (1, -1):
        for a, b in ((1118, 1143), (1147, 1196)): q = pl([(a, 380 + (a - 1112) * .16), (b, 380 + (b - 1112) * .16), (b, 463.6), (a, 466)], 16.7, 2, .6, A, s, .5); p.append(bevel(q, .5, 2, 28))
        p.append(lnC(T, [(1205, 404), (1205, 464)], s, H, .5, .0, 4))
    q = cq([(1106, 447), (1114, 446), (1120, 466), (1213, 460.6), (1220, 465), (1221, 480), (1216, 485), (1113, 484), (1106, 479)], 18, 18, 2.6, B, r=1.2); p.append(bevel(q, 1.2, 3, 28)); T1 = tree(p[-1])
    for s in (1, -1): p.append(lnC(T1, [(1111, 473), (1216, 467.6)], s, M['bl2'], .5, .0, 5))
    return J('Mag', p)
def build_scope():                                                                         # electro-optic scope: hooded housing, round window, eyepiece, dial and mount
    A, B, B2, G2, H, D, K = M['gry'], M['blu'], M['bl2'], M['gr2'], M['drk'], M['gyd'], M['chr']; p = []; zc = 100; ho = lambda e=0: hs([(13 + e * .5, 142 + e), (20.6 + e * .7, 137 + e), (26.6 + e, 121), (25.6 + e, 92)])
    bore = lambda r, a, b: lx(0, zc, [(a, 0), (a, r), (b, r), (b, 0)], H, 72)
    o = skin_(ho(), [(1066, 110), (1076, 107), (1120, 97.4), (1205, 97), (1213, 103), (1264, 105), (1273, 119), (1274, 129), (1218, 130), (1188, 157), (1096, 157.6)], 24, A); hx = lambda e: hs([(20 - e, 134 - e), (26.6 - e, 121), (25.6 - e, 60)]); o = cut(o, xprism(hs([(15.4, 126.6), (23, 119), (22.6, 60)]), -780, -872, M['tea'])); o = cut(o, bore(21, -700, -1200)); p.append(bevel(tidy(o), 1.0, 2, 28)); T = tree(p[-1])
    o = skin_(ho(.9), [(1150, 110), (1160, 100), (1213, 99), (1266, 100), (1274, 119), (1273, 126), (1218, 127), (1187, 156), (1142, 157), (1154, 121)], 25, B); o = cut(o, xprism(hs([(10, 160), (13, 141), (20.4, 136.6), (26.4, 121), (25.4, 80)]), -800, -1200, B)); o = cut(o, bore(22, -700, -1200)); p.append(bevel(tidy(o), .5, 1, 28)); T1 = tree(p[-1])
    # window housing
    o = xprism(cR(-25.6, 65.6, 25.6, 124, 8, 5) if 0 else [(y, zc + z) for y, z in [(-25.6, -26), (-18, -34), (18, -34), (25.6, -26), (25.6, 17), (18, 25), (-18, 25), (-25.6, 17)]], -836, -864, K); o = cut(o, bore(21, -700, -1200)); p.append(bevel(tidy(o), 1.2, 3, 28)); p.append(lx(0, zc, [(-837, 20.6), (-835, 21), (-835, 23), (-839, 23), (-839, 20.6)], M['tea'], 72)); q = xprism([(-19, 126), (19, 126), (19, 121), (-19, 121)], -816, -930, M['tea']); p.append(q)
    o = cq([(1094, 150), (1188, 150), (1218, 131), (1273, 130), (1274, 168), (1240, 190), (1106, 194), (1094, 188)], 22.6, 22.6, 5, D, r=1.2); o = cut(o, bore(21, -700, -1200)); p.append(bevel(tidy(o), 1.2, 2, 28))
    o = cq([(1188, 157), (1219, 131), (1273, 130), (1273, 166), (1190, 169)], 24.6, 24.6, 1.6, A, r=1); o = cut(o, bore(21.4, -700, -1200)); p.append(bevel(tidy(o), .7, 2, 28)); o = cq([(1118, 158), (1187, 156), (1187, 181), (1118, 184)], 24.6, 24.6, 1.6, A, r=1); o = cut(o, bore(21.4, -700, -1200)); p.append(bevel(tidy(o), .7, 2, 28))
    for s in (1, -1):
        L = cr([(1124, 163), (1127, 161.4), (1180, 160.6), (1182, 163), (1181, 169), (1178, 170.6), (1127, 171), (1124, 169)], 1, .1); p.append(pl(L, 24.9, .6, .1, H, s, .1)); PNL.append(pl([(1127, 163), (1156, 162.4), (1156, 169), (1127, 169.6)], 25.2, .6, .1, M['tgl'], s, .1)); p.append(pl([(1159, 162.6), (1180, 162), (1180, 168.6), (1159, 169)], 25.3, .6, .1, G2, s, .1))
        for i in range(9): u = 1128.6 + i * 3.2; GLW.append(pl([(u, 163.4), (u + 1.8, 163.4), (u + 1.8, 169), (u, 169)], 25.5, .5, .1, M['cya'], s, .1))
        q = pl(cr([(1238, 140), (1241, 138), (1252, 137), (1252, 165), (1240, 165), (1238, 162)], 1, .1), 25.4, 1.2, .4, G2, s, .3); p.append(bevel(q, .3, 1, 28)); p.append(disc(1261, 150, 33, 10.4, 9, s, D, 56)); p.append(disc(1261, 150, 34.2, 9, 3, s, A, 56))
        for i in range(22): t = 2 * math.pi * i / 22; c = CAM.at_y(1261, 150, 33); p.append(one([(c[0] + 10.4 * math.cos(t), s * 25.6, c[1] + 10.4 * math.sin(t)), (c[0] + 10.4 * math.cos(t), s * 32.4, c[1] + 10.4 * math.sin(t))], .7, D, 6))
        p.append(lnC(T, [(1075, 109), (1082, 122), (1104, 151), (1118, 150.6)], s, H, .55, .0, 6)); q = pl(cr([(1104, 145), (1117, 144.4), (1118, 149), (1106, 150)], 1, .1), 26.4, .8, .2, H, s, .2); p.append(q); GLW.append(pl([(1107, 146.4), (1115, 146), (1115, 147.4), (1107, 148)], 26.7, .5, .1, M['cya'], s, .1)); p.append(lnC(T1, [(1179, 141), (1184, 151)], s, H, .7, .0, 3)); p.append(lnC(T1, [(1156, 121.4), (1271, 119.8)], s, M['blh'], .4, .05, 5))
    # eyepiece
    o = lx(0, zc, [(-1022, 21), (-1022, 24.6), (-1034, 25.6), (-1062, 25.6), (-1064, 24.4), (-1068, 24.4), (-1068, 21)], A, 96); p.append(o); o = xprism(hs([(14, zc + 27), (25.6, zc + 13), (25.6, zc - 12), (14, zc - 26)]), -1068, -1088, G2); o = cut(o, bore(18.4, -1000, -1200)); p.append(bevel(tidy(o), 2.6, 3, 28))
    GLW.append(lx(0, zc, [(-1064.6, 24.2), (-1064.6, 25.2), (-1067.2, 25.2), (-1067.2, 24.2)], M['cya'], 72))
    for s in (1, -1):
        for v in (130, 160): q = pl(cr([(1274, v - 5), (1284, v - 6), (1285, v + 3), (1275, v + 4)], 1, .1), 24, 5, .8, D, s, .6); p.append(bevel(q, .5, 2, 28))
    GPN.append(lx(0, zc, [(-836.5, 0), (-836.5, 21), (-837.3, 21), (-837.3, 0)], M['lens'], 64)); GPN.append(lx(0, zc, [(-1083, 0), (-1083, 18.6), (-1083.8, 18.6), (-1083.8, 0)], M['lens'], 64)); OPX['x'] = -1083; OPX['c'] = (0, zc)
    for r, w in ((15.6, .35),): GLW.append(mat(tube_path('rt', [at3(-835.8, r * math.cos(2 * math.pi * i / 48), zc + r * math.sin(2 * math.pi * i / 48)) for i in range(49)], w, M['cya'], 6), M['cya']))
    for a, b in ((-21, -2), (2, 21)): GLW.append(one([(-835.8, a, zc), (-835.8, b, zc)], .3, M['cya'], 5)); GLW.append(one([(-835.8, 0, zc + a), (-835.8, 0, zc + b)], .3, M['cya'], 5))
    # mount and rail
    q = cq([(1138, 190), (1248, 184), (1248, 200), (1138, 203)], 11, 11, 1.6, K, r=1); p.append(bevel(q, .8, 2, 28)); q = cq([(1178, 196), (1251, 193), (1251, 208), (1178, 212)], 16.4, 16.4, 2, A, r=1); p.append(bevel(q, .9, 2, 28)); q = cq([(1170, 197), (1180, 196), (1180, 212), (1170, 213)], 14, 14, 1, H, r=.6); p.append(q)
    for s in (1, -1):
        for u, v in ((1191, 203), (1240, 200.6)): bolt(u, v, 16.6, 4.6, s, p, D)
    xa, xb = -744, -1064; q = xprism(hs([(8.4, 61.6), (10.8, 59.4), (10.8, 56), (8, 53.6)]), xa, xb, K)
    for i in range(30): x = xa - 6 - i * 10.4; q = cut(q, xprism(hs([(20, 80), (20, 58.8)]), x, x - 5, H))
    p.append(bevel(tidy(q), .4, 1, 28)); q = cq([(1268, 197), (1277, 197.6), (1286, 211), (1284, 218), (1266, 219)], 10.6, 10.6, 1, K, r=.6); p.append(q)
    # projector bar and its display pane
    q = cq([(957, 213), (1017, 206), (1022, 208), (1023, 217), (1019, 220), (961, 223)], 6.4, 6.4, 2, G2, r=1.2); p.append(bevel(q, .9, 3, 28)); FRO.append(yprism(tri(mx([(952, 213), (952, 182), (968, 164.6), (1070, 162.6), (1073, 166), (1073, 194), (1056, 209.6)], 0)), -.4, .4, M['hol'])); 
    E = [(952, 213), (952, 182), (968, 164.6), (1070, 162.6)]; L3 = [CAM.at_y(u, v, 0) for u, v in E]; GLW.append(one([(x, 0, z) for x, z in L3], .35, M['cya'], 6))
    for s in (1, -1): GLW.append(txs('RANGE 1400', (974, 191), (994, 190), .7, s, M['cya'], 3, 1.0)); GLW.append(txs('WIND 02', (974, 198), (988, 197.4), .7, s, M['cya'], 3, 1.0))
    return J('Scope', p)
def build_bipod():                                                                         # folded bipod: twin legs, pivot heads, feet, light lines and hose
    A, G2, D, H, K = M['gry'], M['gr2'], M['gyd'], M['drk'], M['chr']; p = []; Y = 40
    p.append(bevel(xprism(hs([(30, -68), (34, -72), (34, -84), (28, -88)]), -536, -592, D), 1.6, 2, 28))
    p += side([(521, 459), (640, 440), (731, 427), (738, 418), (780, 413), (786, 403.6), (838, 402), (846, 420), (838, 440), (832, 447), (775, 453), (745, 441), (690, 446), (684, 453.6), (578, 468), (570, 482), (531, 488)], Y, 28, 40, A, 1.2) + side([(528, 486), (569, 480), (580, 466), (692, 451), (692, 470), (568, 493), (546, 496.6)], 38, 29, 38, K, 1.0) + side([(746, 440), (776, 452), (790, 451), (788, 462), (776, 468), (752, 464)], 38, 29, 38, K, .8)
    p += side([(838, 403.6), (851, 402.6), (862, 411), (865, 424), (856, 440), (842, 442), (836, 428)], Y, 29, 39.4, G2, 1.4) + side([(800, 463), (838, 444), (842, 456), (826, 482), (812, 488.6), (800, 490.6), (795, 484), (802, 474)], Y, 29, 39.6, G2, 1.2)
    p += side(cr([(503, 455), (506, 450), (511, 447.6), (515, 450), (530, 486), (531, 498), (526, 508), (520, 517), (512, 514), (508, 500)], 1, .06), 45, 32, 45, D, 2.0) + side([(509, 448.6), (515, 449), (531, 486), (531, 494), (526, 494)], 45.4, 34, 45.4, A, .5)
    ch = side([(511, 452), (534, 455), (548, 494), (528, 503)], 38, 27, 38, D, 1); p += ch
    T = tree(p[1])
    for s in (1, -1):
        x0, x1 = Xp(692, 465, 34), Xp(744, 463, 34); z = Zp(715, 465, 34); p.append(mat(_cyl(at3(x0, s * 34, z), at3(x1, s * 34, z + 0), 8.8, G2), G2)); p.append(mat(_cyl(at3(x0 + 5, s * 34, z), at3(x0 - 5, s * 34, z), 9.8, D), D)); p.append(mat(_cyl(at3(x1 + 3, s * 34, z), at3(x1 - 3, s * 34, z), 9.4, D), D))
        GLW.append(pl([(588, 472), (680, 459.6), (680, 461.6), (586, 475)], 38.2, .5, .1, M['tea'], s, .1)) if 0 else GLW.append(pl([(590, 471.6), (684, 458.6), (684, 460.4), (589, 474)], 38.3, .5, .1, M['cya'], s, .1))
        for L in ([(695, 441), (727, 437), (730, 440), (728, 444), (696, 448.6), (694, 445)], [(752, 425), (775, 421.6), (773, 425), (750, 429)], [(841, 410), (853, 408.6), (858, 427), (846, 429)]): p.append(pl(cr(L, 1, .08), 40.4, .7, .1, H, s, .1)); c = (sum(q[0] for q in L) / len(L), sum(q[1] for q in L) / len(L)); GLW.append(pl([(c[0] + (u - c[0]) * .84, c[1] + (v - c[1]) * .7) for u, v in L], 40.9, .6, .1, M['cya'], s, .1))
        GLW.append(pl([(806, 455), (815, 453.6), (815, 457), (806, 458.6)], 40.0, .6, .1, M['cya'], s, .1))
        c = CAM.at_y(822, 424, 40); f = lambda r, w, m, y: one([(c[0] + r * math.cos(2 * math.pi * i / 40), s * y, c[1] + r * math.sin(2 * math.pi * i / 40)) for i in range(41)], w, m, 8)
        p.append(disc(822, 424, 41, 10.6, 3, s, D, 48)); GLW.append(f(9.0, .8, M['cya'], 41)); GLW.append(f(6.4, .45, M['cya'], 41)); p.append(disc(822, 424, 41.8, 4.6, 2, s, A, 36)); p.append(disc(822, 424, 42, 2.8, .8, s, H, 28))
        L = [CAM.at_y(u, v, 35) for u, v in [(742, 463), (757, 466), (767, 478), (780, 483.6), (802, 483)]]; q = smooth_([(x, s * 35, z) for x, z in L]); GLW.append(one(q, 3.0, M['cya'], 14)); a, b = L[-1], L[-2]; p.append(mat(_cyl(at3(a[0] + 3, s * 35, a[1]), at3(a[0] - 6, s * 35, a[1]), 5, D), D))
        for L in ([(521, 465), (540, 463), (547, 477), (531, 480)],): p.append(pl(L, 40.5, .8, .3, G2, s, .3))
        for a, b in (((556, 457), (566, 465)), ((585, 460), (588, 452)), ((779, 431), (786, 443))): p.append(pl(pill(a, b, 1.6), 40.2, .5, .1, H, s, .05))
        p.append(lnC(T, [(524, 461), (733, 429)], s, M['lgt'], .4, .05, 6)) if s > 0 else None
    return J('Bipod', p)
def smooth_(P, n=5):
    out = []; Q = [P[0]] + list(P) + [P[-1]]
    for i in range(1, len(Q) - 2):
        for k in range(n): t = k / n; out.append(tuple(.5 * (2 * Q[i][j] + (Q[i + 1][j] - Q[i - 1][j]) * t + (2 * Q[i - 1][j] - 5 * Q[i][j] + 4 * Q[i + 1][j] - Q[i + 2][j]) * t * t + (3 * Q[i][j] - Q[i - 1][j] - 3 * Q[i + 1][j] + Q[i + 2][j]) * t ** 3) for j in range(3)))
    return out + [tuple(P[-1])]
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('fcx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#2d4c8e', '#284583', {'metal': 0.08, 'rough': 0.42, 'wear': '#6f8bc0', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.25, 'patch': 0.01, 'pits': 0}), ('bl2', '#1f3768', '#1a2f5a', {'metal': 0.08, 'rough': 0.45, 'wear': '#4a66a0', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.25, 'patch': 0, 'pits': 0}), ('blh', '#6f93d6', '#668ac9', {'metal': 0.08, 'rough': 0.4, 'wear': '#9db6e6', 'edge': 0.2, 'patch': 0, 'pits': 0}), ('gry', '#868e94', '#7c848a', {'metal': 0.15, 'rough': 0.46, 'wear': '#98a2ac', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.3, 'patch': 0.01, 'pits': 0}), ('gr2', '#69727a', '#60696f', {'metal': 0.15, 'rough': 0.48, 'wear': '#87919b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.3, 'patch': 0.01, 'pits': 0}), ('lgt', '#8b9299', '#80878e', {'metal': 0.15, 'rough': 0.5, 'wear': '#b4bac0', 'edge': 0.4, 'dirt': 0.25, 'patch': 0, 'pits': 0}), ('chr', '#34373a', '#2d3033', {'metal': 0.08, 'rough': 0.6, 'wear': '#505356', 'edge': 0.6, 'dirt': 0.3, 'patch': 0, 'pits': 0}), ('rub', '#1d1e20', '#18191b', {'metal': 0.02, 'rough': 0.7, 'wear': '#3a3c3f', 'edge': 0.4, 'patch': 0, 'pits': 0}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#3c3e41', 'edge': 0.5}), ('drk', '#0d0e0f', '#0a0b0c', {'metal': 0, 'rough': 0.9, 'wear': '#1c1d1e', 'edge': 0.2}), ('gun', '#40454b', '#373b41', {'metal': 0.6, 'rough': 0.4, 'wear': '#73777d', 'edge': 0.8, 'dirt': 0.3}), ('gu3', '#6b7178', '#60666c', {'metal': 0.45, 'rough': 0.32, 'wear': '#5c6065', 'edge': 0.4, 'dirt': 0.2}), ('gyd', '#4e555c', '#454c52', {'metal': 0.4, 'rough': 0.45, 'wear': '#84898e', 'edge': 0.7}), ('stl', '#8a9094', '#7c8286', {'metal': 0.85, 'rough': 0.28, 'wear': '#c6cacd'}), ('stl2', '#9aa0a5', '#8c9297', {'metal': 0.9, 'rough': 0.3, 'wear': '#dfe2e4'}), ('tea', '#3f7f93', '#377286', {'metal': 0.1, 'rough': 0.35, 'wear': '#7fb4c4', 'edge': 0.4, 'patch': 0}), ('wht', '#e2e5e8', '#d9dde0', {'metal': 0, 'rough': 0.5, 'wear': '#b9bec2', 'edge': 0.1, 'scratch': 0.15, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('bed', '#b6b9b7', '#a3a6a4', {'metal': 0.6, 'rough': 0.42, 'dirt': 0.15}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 99600 + i, **k)
    energy('cya', '#1fe9e6', 1.1); energy('tgl', '#1d5c60', .5); energy('tdk', '#12393d', .35); M['hol'] = simple('fcx_frs_hol', '#7fe6ea', rough=.1)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('fcx_frs_gls', '#8fb4cc', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Hand', build_hand), ('Side', build_side), ('Receiver', build_receiver), ('Fore', build_fore), ('Tube', build_tube), ('Stock', build_stock), ('Frame', build_frame), ('Trigger', build_trigger), ('Mag', build_mag), ('Scope', build_scope), ('Bipod', build_bipod)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('PlasmaPanel', PNL), ('OpticFrostHolo', FRO), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1322, 435); pr('TRIG', 1270, 372); pr('FORE', 960, 380); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'FALCON-56', {}, {'Trigger': at3(Xp(1270, 352), 0, Zp(1270, 352)), 'Mag': at3(Xp(1165, 420), 0, Zp(1165, 420))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
