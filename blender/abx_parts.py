# ABBADON void-core sniper (game id abd, build id abx). Traced through its solved photo camera, on Rare Grade/Abbadon.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (purple void lightning); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'abx_vp.py'\""))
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
def hull3(L, m):
    bm = bmesh.new(); [bm.verts.new(at3(*q)) for q in L]; r = bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=list({g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert) and g.is_valid}), context='VERTS'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new('h3'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('h3', me); bpy.context.collection.objects.link(o); return mat(o, m)
def at_(o): return o
def ycx3_(x, z, r, s, y0, y1, m, n): return yprism([(x + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], min(s * y0, s * y1), max(s * y0, s * y1), m)
def ps1(P, y0, y1, m, s, b=.8): return [bevel(yprism(tri(mx(P, y1)), min(s * y0, s * y1), max(s * y0, s * y1), m), b, 1, 24)]
def prof_(L, y0, y1, m): return yprism(tri(L), min(y0, y1), max(y0, y1), m)
def zloft(ST, m, c, b=.9, ex=None, n=24):                                                   # upright handle: stations (z, front x, back x, half width) in -x mm; ex = superellipse power for a hand-worn round section
    V, F = [], []
    if ex:
        f = lambda q: math.copysign(abs(q) ** (2 / ex), q); sec = lambda a, d, w: [(-(a + d) / 2 + (d - a) / 2 * f(math.cos(2 * math.pi * i / n)), w * f(math.sin(2 * math.pi * i / n))) for i in range(n)]
    else: n = 12; sec = lambda a, d, w: [(-a, -(w - c)), (-a, w - c), (-a - c * .32, w - c * .32), (-a - c, w), (-d + c, w), (-d + c * .32, w - c * .32), (-d, w - c), (-d, -(w - c)), (-d + c * .32, -(w - c * .32)), (-d + c, -w), (-a - c, -w), (-a - c * .32, -(w - c * .32))]
    for q_ in ST:
        z, a, d, w = q_[:4]; lim = -q_[4] if len(q_) > 4 else -1e9; V += [tuple(at3(max(x, lim), y if x >= lim else y * .9, z)) for x, y in sec(a, d, w)]
    k = len(ST); F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)] + [tuple(range(n)), tuple(range((k - 1) * n, k * n))]; o = mat(_mesh('zl', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return bevel(o, b, 1, 38) if b else o

SZ = 83.0
from mathutils.bvhtree import BVHTree
def dsc(u, v, Y, r, h, s, m, n=40): return disc(u, v, Y + h, r, h + 1.0, s, m, n)
def rcq(P, r, n=4):                                                                         # outline with every corner rounded to a radius (photo px)
    o = []
    for i, b in enumerate(P):
        a, c = P[i - 1], P[(i + 1) % len(P)]; da, dc = math.dist(a, b), math.dist(b, c); k = min(r, da * .45, dc * .45); p0 = (b[0] + (a[0] - b[0]) * k / da, b[1] + (a[1] - b[1]) * k / da); p1 = (b[0] + (c[0] - b[0]) * k / dc, b[1] + (c[1] - b[1]) * k / dc)
        for j in range(n + 1): f = j / n; o.append(tuple((1 - f) ** 2 * p0[q] + 2 * f * (1 - f) * b[q] + f * f * p1[q] for q in (0, 1)))
    return o
def onpl(P3, q):                                                                          # photo point pushed to the depth where it lands on the plane of three others
    a, b, c = [Vector(V3(*k)) for k in P3]; n = (b - a).cross(c - a); f = lambda y: n.dot(Vector(V3(q[0], q[1], y)) - a); f0, f1 = f(0), f(40); return (q[0], q[1], -f0 * 40 / (f1 - f0))
def bvh(o): bpy.context.view_layer.update(); W = o.matrix_world; return BVHTree.FromPolygons([W @ v.co for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
def drape(o, B_, s, lift=.12):                                                              # lay flat lettering on whatever wall lies behind it
    W = o.matrix_world.copy(); I = W.inverted(); ys = [abs((W @ v.co).y) for v in o.data.vertices]; y0 = min(ys)
    for v in o.data.vertices:
        q = W @ v.co; h = B_.ray_cast(Vector((q.x, s * 200, q.z)), Vector((0, -s, 0)))[0]
        if h: q.y = s * (abs(h.y) + lift + min(.35, abs(q.y) - y0)); v.co = I @ q
    return o
def bcut(o, L, Y, d, m):                                                                    # pocket on both flanks, floor colour m
    for s in (1, -1): o = cut(o, yprism(tri(mx(L, Y)), min(s * d, s * 70), max(s * d, s * 70), m))
    return o
def axl(c, d, L, m, n=40):                                                                  # lathe about any axis: c = start (x,y,z), d = direction, L = [(t, r)]
    c = Vector(c); d = Vector(d).normalized(); e = Vector((1, 0, 0)); e = (e - d * e.dot(d)).normalized(); f = d.cross(e); V, F = [], []; k = len(L)
    for t_, r in L: V += [tuple(at3(*(c + d * t_ + (e * math.cos(2 * math.pi * i / n) + f * math.sin(2 * math.pi * i / n)) * max(r, .01)))) for i in range(n)]
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)] + [tuple(range(n)), tuple(range((k - 1) * n, k * n))]; o = mat(_mesh('axl', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return smooth_ang(o)
def smooth_ang(o):
    try:
        bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=.6); o.select_set(False)
    except Exception: pass
    return o
def inpoly(P, u, v):
    c = False
    for (a, b), (d, e) in zip(P, P[1:] + P[:1]):
        if (b > v) != (e > v) and u < (d - a) * (v - b) / (e - b) + a: c = not c
    return c
def knurl(P, Y, m, st=3.3, h=.8, S=(1, -1)):                                                # diamond checkering: one mesh of small pyramids inside a photo outline
    o_ = []; us = [q[0] for q in P]; vs = [q[1] for q in P]
    for s in S:
        V, F = [], []; j = 0; v = min(vs)
        while v < max(vs):
            u = min(us) + (j % 2) * st * .5
            while u < max(us):
                if all(inpoly(P, u + a, v + b) for a, b in ((-1.2, 0), (1.2, 0), (0, -1.2), (0, 1.2))):
                    k = len(V); r = st * .47; V += [tuple(at3(q[0], s * (Y - .3), q[2])) for q in (V3(u - r, v, Y), V3(u, v - r, Y), V3(u + r, v, Y), V3(u, v + r, Y))]; q = V3(u, v, Y); V.append(tuple(at3(q[0], s * (Y + h), q[2]))); F += [(k, k + 1, k + 4), (k + 1, k + 2, k + 4), (k + 2, k + 3, k + 4), (k + 3, k, k + 4), (k + 3, k + 2, k + 1, k)]
                u += st
            v += st * .5; j += 1
        o = mat(_mesh('knl', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o_.append(o)
    return o_
def hp(L, m, b=.6): return [bevel(hull3([(x, s * y, z) for x, y, z in [V3(*q) for q in L]], m), b, 1, 24) for s in (1, -1)]      # convex plate from photo points at their own depth, one each side
def rnd(o, w=.7): return bevel(tidy(o), w, 1, 24)
def cyR(u, v, R_, zc=SZ):                                                                   # photo point on a round body: its real (x, z)
    y = R_ * .8
    for _ in range(12): z = V3(u, v, y)[2]; y = math.sqrt(max(0, R_ * R_ - (z - zc) ** 2))
    q = V3(u, v, y); return (q[0], q[2])
def arc_(x0, x1, r, a0, a1, m, zc=SZ, n=14, th=.6): return [mat(_mesh('arc', [tuple(at3(x, s * R_ * math.cos(a), zc + R_ * math.sin(a))) for x in (x0, x1) for R_ in (r - th, r) for a in [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]], [(k * (n + 1) + i, k * (n + 1) + i + 1, l * (n + 1) + i + 1, l * (n + 1) + i) for k, l in ((0, 1), (1, 3), (3, 2), (2, 0)) for i in range(n)] + [(0, n + 1, 3 * (n + 1), 2 * (n + 1)), (n, 2 * n + 1, 4 * n + 3, 3 * n + 2)], m), m) for s in (1, -1)]
SZ = 83.0
SZ = 83.0
def q2(u, v, y): a = V3(u, v, y); return (a[0], a[2])
def grad(n, ax, a, b, cols, k=4.0, nz=.10, sc=9):                                            # paint that fades along the gun (metres), broken up by soft noise, multiplied into the worn base
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); sp = N('ShaderNodeSeparateXYZ'); nt.links.new(ge.outputs['Position'], sp.inputs[0])
    mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = a; mr.inputs['From Max'].default_value = b; nt.links.new(sp.outputs[ax], mr.inputs['Value']); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = sc; no.inputs['Detail'].default_value = 5; nt.links.new(ge.outputs['Position'], no.inputs['Vector'])
    ad = N('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt.links.new(no.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = nz * 4; ad.inputs[2].default_value = -nz * 2; a2 = N('ShaderNodeMath'); a2.operation = 'ADD'; nt.links.new(mr.outputs[0], a2.inputs[0]); nt.links.new(ad.outputs[0], a2.inputs[1])
    cr = N('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    while len(el) < len(cols): el.new(.5)
    for _ in (0, 1):
        for e, (p_, c) in zip(el, cols): e.position = p_; e.color = (*[((int(c[i:i + 2], 16) * .88 + 20) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    nt.links.new(a2.outputs[0], cr.inputs[0]); bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs[0], mu.inputs[0])
    if bc.links: nt.links.new(bc.links[0].from_socket, mu.inputs[1])
    else: mu.inputs[1].default_value = tuple(bc.default_value)[:3]
    s_ = N('ShaderNodeVectorMath'); s_.operation = 'SCALE'; s_.inputs['Scale'].default_value = k; nt.links.new(mu.outputs[0], s_.inputs[0]); nt.links.new(s_.outputs[0], bc); BAKE[m.name]['color'] = s_.outputs[0]
def marble(n, cols, sc=(18, 18, 18), dist=1.6, k=2.6, det=4):
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = sc; nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1; nz.inputs['Detail'].default_value = det; nz.inputs['Distortion'].default_value = dist
    nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs['Vector']); cr = N('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    while len(el) < len(cols): el.new(.5)
    for _ in (0, 1):
        for e, (p_, c) in zip(el, cols): e.position = p_; e.color = (*[((int(c[i:i + 2], 16) * .88 + 20) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    nt.links.new(nz.outputs[0], cr.inputs[0]); bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs[0], mu.inputs[0])
    if bc.links: nt.links.new(bc.links[0].from_socket, mu.inputs[1])
    else: mu.inputs[1].default_value = tuple(bc.default_value)[:3]
    s_ = N('ShaderNodeVectorMath'); s_.operation = 'SCALE'; s_.inputs['Scale'].default_value = k; nt.links.new(mu.outputs[0], s_.inputs[0]); nt.links.new(s_.outputs[0], bc); BAKE[m.name]['color'] = s_.outputs[0]
def paints():
    X = lambda n, c: grad(n, 0, 0, -1.15, c)
    X('abh', [(.10, '#3a3437'), (.24, '#46393a'), (.34, '#6c3c3c'), (.45, '#a84446'), (.55, '#b44446')]); X('abu', [(.10, '#2a343a'), (.27, '#3a3432'), (.38, '#6a3a3a'), (.48, '#a03e42'), (.55, '#b4485a')]); X('abt', [(.20, '#b4b4aa'), (.40, '#aca29c'), (.50, '#a8827e'), (.56, '#b04c4a')])
    X('abs', [(.76, '#765c60'), (.82, '#5a606a'), (.88, '#465c68'), (.96, '#3a525e')]); X('abq', [(.74, '#c05a58'), (.84, '#a04a4a'), (.90, '#623a3a'), (.96, '#33363a')]); X('abf', [(.54, '#7a6464'), (.66, '#66545a'), (.73, '#5e5054'), (.80, '#4c484e')])
    grad('abm', 2, -.055, -.215, [(0, '#9c4242'), (.22, '#744040'), (.45, '#463c38'), (.8, '#343e3c')]); grad('abv', 2, -.055, -.215, [(0, '#5a3a58'), (.3, '#3c2c48'), (.6, '#243038'), (1, '#20303a')])
    marble('abr', [(.3, '#7a2c30'), (.44, '#b04a4a'), (.55, '#c0585a'), (.66, '#b04078'), (.74, '#983c40')], (7, 7, 9), .5, 3.4, 2); marble('abp', [(.36, '#1c0622'), (.47, '#4a1450'), (.54, '#8a3aa0'), (.58, '#d8a0f0'), (.62, '#7a2c8c'), (.7, '#2a0a32')], (30, 60, 60), 1.1, 3.0, 5)
    marble('abo', [(.35, '#4a1c1e'), (.5, '#6a3432'), (.62, '#4a3a3a'), (.72, '#38302f')], (9, 9, 9), .5, 3.4, 3)
def scs(p, u, v, Y, r, m=None, rim=None):                                                    # slotted button screw in a washer, both flanks
    p += [dsc(u, v, Y, r * q, h, s, mm, n) for s in (1, -1) for q, h, mm, n in ((1.0, .35, rim or M['abc'], 28), (.78, .1 + .3, M['abz'], 24), (.7, 1.0, m or M['abg'], 24), (.3, 1.15, M['abz'], 6))]
def fac(o, L, Y, d, h, up, e=1.5):                                                           # long slanted facet along a traced edge: d mm in from the wall, h mm down from the edge
    E_ = [V3(u, v, Y) for u, v in L]
    for a, b in zip(E_, E_[1:]):
        l = math.hypot(b[0] - a[0], b[2] - a[2]); dx, dz = (b[0] - a[0]) / l * e, (b[2] - a[2]) / l * e
        for s in (1, -1): o = cut(o, hull3([(q[0] + g * dx, s * y, q[2] + g * dz + up * k) for q, g in ((a, -1), (b, 1)) for y, k in ((Y + d * .3, -h * 1.3), (Y - d * 1.3, h * .3), (Y + d * 1.3, h * 1.3))], o.data.materials[0]))
    return o
def cab(L, y, r, m, n=10): C = spl_(L, 5); return [one([(q[0], s * q[1], q[2]) for q in [V3(u, v, y) for u, v in C]], r, m, n) for s in (1, -1)]
def bolt_(a, b, y0, y1, seed, w=.7, n=9):                                                    # jagged lightning between two photo points
    R_ = random.Random(seed); o = []
    for i in range(n + 1): t = i / n; j = math.sin(t * math.pi); o.append((a[0] + (b[0] - a[0]) * t + j * R_.uniform(-2.4, 2.4), a[1] + (b[1] - a[1]) * t + j * R_.uniform(-5, 5)))
    for s in (1, -1): GLW.append(one([(q[0], s * q[1], q[2]) for q in [V3(u, v, y0 + (y1 - y0) * i / n) for i, (u, v) in enumerate(o)]], w, M['cya'], 5))
    return o
def build_barrel():                                                                         # fluted barrel with a notched crown
    G, L, K, D, E = M['abd'], M['abl'], M['abk'], M['abz'], M['abe']; o = lx(0, 0, [(-46, 0), (-46, 10.4), (-9, 10.4), (-6.4, 12.4), (-5.4, 15.6), (-7.4, 17.8), (-150, 17.8), (-150, 0)], G, 72); p = []
    for i in range(8):
        a = math.radians(22.5 + 45 * i); o = cut(o, lx(20.2 * math.cos(a), 20.2 * math.sin(a), [(-13, 0), (-15, 4.4), (-170, 4.4), (-170, 0)], K, 20))
    for i in range(6): a = math.radians(30 + 60 * i); o = cut(o, axl((-4, 13.6 * math.cos(a), 13.6 * math.sin(a)), (-1, 0, 0), [(0, 0), (0, 1.5), (5, 1.5), (5, 0)], D, 12))
    p.append(bevel(tidy(o), .5, 1, 24)); p.append(lx(0, 0, [(-44, 0), (-44, 9.6), (-45.4, 9.6), (-45.4, 0)], D, 32))
    for i in range(8):
        a = math.radians(45 * i); r_, t_ = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a)); p.append(bevel(hull3([(x, r_[0] * h + t_[0] * w, r_[1] * h + t_[1] * w) for x in (-15, -140) for h in (15, 18.0) for w in ((-3.0, 3.0) if i in (1, 3) else (-1.4, 1.4) if i in (5, 7) else (-2.6, 2.6))], L if i in (1, 3, 5, 7) else G), .4, 1, 24)); a += math.radians(22.5); p.append(lx(14.4 * math.cos(a), 14.4 * math.sin(a), [(-16, 0), (-17, 1.5), (-140, 1.5), (-140, 0)], K, 10))
    return J('Barrel', [q for q in p if q])
def build_shroud():                                                                         # angular cowl: slanted front lip, silver shoulder, deep side window
    A, L, K, D, E, G = M['abo'], M['abl'], M['abk'], M['abz'], M['abe'], M['abd']; p = []
    s_ = [(0, -18.6), (13, -18.6), (19.8, -11), (19.8, 12), (11, 21), (0, 21)]; o = ploft([(-40, s_), (-156, s_), (-163, [(0, -18), (12, -18), (18, -11), (18, 11), (10, 18), (0, 18)])], G, 0)
    a, b = q2(187, 366, 19.8), q2(135, 420, 19.8); o = cut(o, yprism(tri([(a[0] + (a[0] - b[0]) * .6, a[1] + (a[1] - b[1]) * .6), (b[0] + (b[0] - a[0]) * .5, b[1] + (b[1] - a[1]) * .5), (30, -40), (30, 50)]), -60, 60, D))
    o = bcut(o, [(178, 399), (206, 371.6), (247, 367.4), (247, 391)], 19.8, 14.6, D); o = bcut(o, [(271, 364.6), (286, 362), (286, 378.6), (271, 380)], 19.8, 15, D); o = bevel(tidy(o), .8, 1, 24); p.append(o); T = tree(o)
    # silver shoulder plates lie on the slanted facet
    P_ = [(-91, 20.4, 12.4), (-138, 20.4, 12.4), (-155, 11.6, 21.4), (-91, 11.6, 21.4)]; nrm = (11 / 14.1 * .8, 8.8 / 14.1 * .8)
    p += [bevel(hull3([(x, s * (y + k * nrm[0]), z + k * nrm[1]) for x, y, z in P_ for k in (-1.2, .5)], L), .35, 1, 24) for s in (1, -1)]
    ln(p, T, [(187, 367), (137, 419)], E, 0.58); ln(p, T, [(178, 400), (206, 371), (248, 366.6), (248, 392)], M['abo'], .7); p += cab([(182, 398), (215, 392), (246, 384)], 15.6, 1.1, M['abl']); ln(p, T, [(262, 358), (268, 392)], A, .6); scs(p, 254, 379, 19.8, 1.7)
    p.append(xprism([(-9, 19), (9, 19), (6.4, 21.8), (-6.4, 21.8)], -97, -150, G)); p += [xprism([(-10, 20), (10, 20), (10, 21.7), (-10, 21.7)], x, x - 3, K) for x in (-104, -112, -120)]; return J('Shroud', [q for q in p if q])
def build_pod():                                                                            # slim pod under the barrel
    K, G, D = M['abk'], M['abd'], M['abz']; z = -30.6; p = [lx(0, z, [(-42, 0), (-42, 3.4), (-36.6, 3.6), (-35.6, 5.4), (-37, 6.6), (-83, 6.6), (-85.4, 5), (-85.6, 2.7), (-94, 2.7), (-94.4, 4.6), (-96, 5.4), (-119, 5.4), (-119.6, 6.0), (-121, 6.6), (-150, 6.6), (-150, 0)], K, 40)]
    for i in range(10): a = i * math.pi / 5; p.append(lx(6.3 * math.cos(a), z + 6.3 * math.sin(a), [(-41, 0), (-42, .8), (-81, .8), (-82, 0)], G, 8))
    p += [lx(0, z, [(x, 5), (x, 6.0), (x - 1.4, 6.0), (x - 1.4, 5)], G, 32) for x in (-98, -102, -115)]; p.append(pb([(238, 409), (270, 404), (270, 440), (252, 437), (243, 430)], 14, D, 2)); p.append(lx(0, z, [(-121, 0), (-121, 7), (-135, 7), (-135, 0)], K, 24)); return J('Pod', [q for q in p if q])
def build_hand():                                                                           # long side rails: open trough with bevelled keel, rounded tail
    A, K, D, E, G, T_ = M['abh'], M['abk'], M['abz'], M['abe'], M['abg'], M['abi']; p = []; Y = 29
    P = [(270, 391), (420, 376.4), (620, 355), (774, 341), (789, 340.6), (805, 344.6), (819, 353.6), (830, 365), (835, 373), (833, 377), (790, 383.6), (700, 394), (560, 409.6), (420, 424.8), (270, 440)]
    o = pb(P, Y, A, 0); o = fac(o, [(272, 440), (700, 394), (832, 378)], Y, 8.5, 8, -1); o = fac(o, [(271, 391), (420, 376.4), (786, 340.8)], Y, 1.8, 1.8, 1); o = cut(o, xprism([(-24.6, -13), (24.6, -13), (24.6, 30), (-24.6, 30)], -100, -640, D)); o = bevel(tidy(o), .7, 1, 24); p.append(o); T = tree(o)
    ln(p, T, [(272, 392.6), (420, 377.8), (776, 342.4), (789, 342), (804, 346), (818, 355), (829, 366)], E, 0.40, .14); ln(p, T, [(308, 389), (310, 397), (321, 399), (321, 403), (304, 405)], D, .5, .1); scs(p, 295, 417, Y, 4.0, M['abR']); scs(p, 812, 361.5, Y, 3.2)
    for u, v in ((345, 394), (334.6, 404), (346, 412)): p += [disc(u, v, Y + .12, 4.4, 1, s, T_, 6) for s in (1, -1)]
    for i, (a, w) in enumerate(((468, 150), (468, 150), (470, 96))): p += [txs(('VOID CORE UNSEALED KEEP HANDS CLEAR OF ARC', 'BLEED FIELD BEFORE SERVICE HOLLOW FOUNDRY', 'LOT 07 ABYSSAL LINE CELL')[i], (a, 380.6 + i * 6.4), (a + w, 380.6 + i * 6.4 - w * .099), Y + .1, s, T_, 4.4, 1) for s in (1, -1)]
    p += [txs('N8 7E', (727, 366.4), (767, 361.6), Y + .1, s, T_, 9, 1) for s in (1, -1)]; ln(p, T, [(782, 344), (783, 383)], D, .5, .1); ln(p, T, [(420, 392), (640, 370)], D, .5, .08) if 0 else None
    for i in range(6): p += [disc(300 + i * 5, 383 + i * 26, Y, 1, 1, s, D, 6) for s in ()]
    p += [lx(s * 27, -9, [(-136, 0), (-136, 1.3), (-148, 1.3), (-148, 0)], K, 10) for s in (1, -1)]; p.append(xprism([(-26, -14), (26, -14), (26, -8), (-26, -8)], -139, -150, K))
    for x in (-150, -196, -455, -490, -528): p.append(bevel(xprism([(-13, -45), (13, -45), (15, -36), (-15, -36)], x, x - 15, K), 1, 1, 24))
    p += [bevel(xprism([(-9, -44), (9, -44), (9, -36.6), (-9, -36.6)], a, b, D), .8, 1, 24) for a, b in ((-146, -152), (-470, -560))]; return J('Handguard', [q for q in p if q])
def build_underrail():                                                                          # wedge-section bipod rail with a hooked foot
    A, K, D, E, G = M['abu'], M['abk'], M['abz'], M['abe'], M['abg']; p = []
    f = lambda t, b, w=16, v=10: [(0, b), (v - 3, b), (v, b + 3), (w, t - 8), (w, t - 3), (w - 3, t), (0, t)]
    o = ploft([(-144, f(-43.4, -64.6, 13, 8)), (-149, f(-41, -68.4)), (-340, f(-43.6, -71)), (-552, f(-46.8, -74.8))], A, .8); p.append(o); T = tree(o)
    ft = pb([(778, 400.4), (836, 396.6), (839, 412), (838, 441), (828, 480), (825, 482.8), (818, 482.4), (815, 478), (800, 440), (794, 435), (778, 434)], 9, A, 0); ft = fac(ft, [(838, 441), (827, 481)], 13.6, 4, 4, -1) if 0 else ft; p.append(bevel(tidy(ft), 2.4, 1, 24)); T2 = tree(p[-1])
    fr = xprism([(-11, -45), (11, -45), (12.6, -49), (7, -62.4), (-7, -62.4), (-12.6, -49)], -142.6, -147, D); p.append(fr); p.append(one([(-143.8, y, z) for y, z in [(-14.2, -51), (-11.6, -44), (11.6, -44), (14.2, -51), (7, -62.6), (-7, -62.6), (-14.2, -51)]], .7, G, 6))
    for i in range(24): u = 285 + i * 20.4; ln(p, T, [(u, 471.6 - (u - 285) * .096), (u + 8, 470.8 - (u - 285) * .096)], M['aba'], .45, .1)
    ln(p, T, [(276, 455.4), (775, 409.4)], D, .6, .1); ln(p, T, [(786, 408), (832, 404)], E, 0.36, .1); ln(p, T2, [(800, 433), (812, 432), (820, 438), (823, 448), (826, 474)], E, 0.43, .14)
    for u, v in ((574, 441), (771, 415)): p += [rnd(o_, .5) for o_ in [q for q in ps(rcq([(u - 4.6, v - 9), (u + 4.6, v - 10), (u + 4.6, v + 9), (u - 4.6, v + 10)], 4, 3), 11, 17.2, D, .5)]]; scs(p, u, v, 16.8, 3.2)
    p += [txs('DARK 5', (278, 462), (302, 459.6), 14.6, s, M['aba'], 5.4, 1) for s in (1, -1)]
    p.append(pb([(832, 383), (884, 378), (884, 390.4), (838, 394.6)], 8, G, 1.4)); p.append(pb([(790, 390), (838, 385), (838, 400), (790, 402)], 11, K, 1.2)); return J('Underrail', [q for q in p if q])
def build_toprail():                                                                            # silver top beam with a hollow nose, blade sight and hood
    A, K, D, E, G, R_, L = M['abt'], M['abk'], M['abz'], M['abe'], M['abd'], M['abr'], M['abl']; p = []
    f = lambda w, b, t, c=8: [(0, b), (w - 1, b), (w, b + 1), (w, t - 4.4), (w - c, t), (0, t)]
    o = ploft([(-253, f(19, 27, 38.6)), (-571, f(19, 26, 39.6))], A, 0); a, b = q2(425, 326, 19), q2(439, 308, 19); o = cut(o, yprism(tri([(a[0] + 2, a[1] - 3), (b[0] - 1, b[1] + 6), (-230, 60), (-230, 10)]), -60, 60, D)); o = bevel(tidy(o), .7, 1, 24); p.append(o); T = tree(o)
    p.append(ploft([(-240, f(8, 29.6, 33.4, 3)), (-248, f(12, 28, 37.4, 5)), (-268, f(17.6, 27.6, 38, 7))], G, .7)); p.append(xprism([(-7, 31), (7, 31), (7, 36), (-7, 36)], -243, -249, D))
    for i in range(3): ln(p, T, [(464, 313.6 + i * 3.1), (545, 305.6 + i * 3.1)], D, .8, .1)
    scs(p, 444, 317.5, 19, 2.8); scs(p, 779.5, 289, 19, 2.8)
    for u, v in ((566, 306.6), (588, 304.6)): p += [txs('07' if u < 570 else '3K', (u - 4, v + 3), (u + 5, v + 2), 19.1, s, M['abi'], 6, 1) for s in (1, -1)]
    ln(p, T, [(556, 311), (556, 300)], D, .4, .1); ln(p, T, [(700, 299), (700, 285)], D, .4, .1); p.append(xprism([(-5, 38), (5, 38), (4, 39.8), (-4, 39.8)], -290, -500, G)); p += [xprism([(-11, 38), (11, 38), (10, 39.7), (-10, 39.7)], x, x - 2, D) for x in (-300, -350, -400, -450)]
    # blade and hood
    p.append(hull([(-500.4, 1.2, 53.4), (-500.4, 1.2, 50.4), (-546, 6.6, 60.4), (-556, 8.4, 60), (-556, 10, 52), (-552, 9, 43), (-540, 6, 46.4)], R_, None, .7)); p.append(pb([(728, 278.6), (734, 276.4), (788, 273.6), (788, 283), (730, 284)], 9, K, 1)); p.append(pb([(780, 252.6), (796, 251), (796, 283), (781, 284.6)], 9.6, D, .8))
    hd = [(0, 36), (13.4, 36), (14, 40), (12.6, 54), (8, 61.4), (0, 61.4)]; o = ploft([(-560, hd), (-600, hd), (-604, [(0, 36), (13.6, 36), (14.4, 40), (13, 50), (8.6, 56), (0, 56)]), (-613, [(0, 36), (14.6, 36), (15, 38), (13.6, 43), (9, 46), (0, 46)])], R_, .8); p.append(o); T3 = tree(o); ln(p, T3, [(801, 254), (801, 279)], E, 0.43); ln(p, T3, [(800, 252), (835, 249.6), (842, 264)], E, 0.36)
    return J('Toprail', [q for q in p if q])
def build_core():                                                                           # exposed void core: boards, cables, glowing cell, coils, wire loom
    P_, K, D, G, L, E, W, Bd, Tn = M['abp'], M['abk'], M['abz'], M['abd'], M['abl'], M['abe'], M['abw'], M['abb'], M['abn']; p = []; Z = 9.0
    p.append(lx(0, Z, [(-160, 0), (-160, 14), (-335, 14), (-336, 16), (-560, 16), (-560, 0)], P_, 48)); p.append(xprism([(-12, -13.4), (12, -13.4), (12, 16), (-12, 16)], -160, -325, D))
    Y = 18
    # front rods, red block, big clamp
    p += [lx(s * 15, z, [(-158, 0), (-158, r), (-206, r), (-206, 0)], m, 14) for s in (1, -1) for z, r, m in ((17.6, 2.2, L), (-6, 1.8, L))]; p += ps([(298, 363), (320, 360), (320, 371), (298, 374)], 8, 17, M['abR'], .8); p += ps([(296, 376), (320, 373), (320, 378), (296, 380)], 8, 18, K, .6)
    p += ps([(321, 352), (340, 350), (341, 378), (323, 380)], 8, Y + 1, M['abo'], 1); p += [txs('X4', (302, 371), (314, 369.6), 17.1, s, M['aba'], 6, 1) for s in (1, -1)]
    c_ = [(0, -14), (18, -14), (21, -10), (21, 19), (13, 27.6), (0, 27.6)]; o = ploft([(-193, c_), (-206, c_)], G, 1); p.append(o); Tc = tree(o); ln(p, Tc, [(343, 344), (359, 342)], E, 0.43); p.append(ploft([(-189, [(0, 10), (15, 10), (15, 18), (10, 25), (0, 25)]), (-194, [(0, 10), (15, 10), (15, 18), (10, 25), (0, 25)])], K, .6))
    # boards with printed rows
    for a, b, t, w, sl, n in ((363, 385, 335, 357, 1.4, 5), (396, 424, 331, 352, 2.0, 5), (398, 424, 352, 371, 2, 4)):
        p += ps([(a, t), (b, t - sl), (b, w - sl), (a, w)], 8, Y, Bd, .5); random.seed(9936 + a)
        for r in range(n):
            u = a + 1.6; v = t + 2.6 + r * (w - t - 3) / n
            while u < b - 3:
                q = random.uniform(1.4, 4.2); p += ps([(u, v), (u + q, v - q * .07), (u + q, v + 1.6 - q * .07), (u, v + 1.6)], Y - .2, Y + random.choice((.3, .7, 1.1)), random.choice((Tn, Tn, L, K)), 0) if random.random() < .86 else []; u += q + 1.1
    for i in range(4): p += cab([(362, 361 + i * 4.4), (374, 362.6 + i * 4.4), (385, 361 + i * 4.4), (398, 357.6 + i * 4.4)], Y - 1.5, 1.35, K if i % 2 else W)
    for i in range(3): p += cab([(400 + i * 5, 352), (403 + i * 5, 362), (409 + i * 5, 374)], Y, 1.0, W)
    p += ps([(426, 351), (450, 348.6), (450, 369), (426, 371.6)], 8, Y + 1.4, K, .9); scs(p, 441, 361, Y + 1.4, 3.0, M['abR'], L); p += ps([(426, 331), (452, 328), (452, 344), (426, 347)], 8, Y, Bd, .5); p += [txs('CELL 07', (429, 342), (449, 340), Y + .1, s, Tn, 5, 1) for s in (1, -1)]; o = ploft([(-271, [(0, -12), (17, -12), (20, -8), (20, 20), (15, 26), (0, 26)]), (-278, [(0, -12), (17, -12), (20, -8), (20, 20), (15, 26), (0, 26)])], G, .8); p.append(o)
    # rounded hose frame with window
    for k, r_ in ((0, 2.5), (7, 1.7)): p += cab([(463, 323 + k), (478, 320.6 + k), (494 - k, 320 + k), (503 - k, 326 + k * .7), (505 - k * 1.2, 338), (500 - k, 350 - k), (488 - k * .4, 358 - k), (464, 361 - k)], Y, r_, K, 12)
    p += ps(rcq([(471, 327), (496, 324.6), (496, 340), (471, 342.6)], 3, 3), 10, Y - 1, K, .8); p += ps(rcq([(475, 330.4), (492, 328.6), (492, 337), (475, 338.8)], 2, 3), 12, Y - .6, Bd, .4)
    p += [lx(0, Z, [(x, 0), (x, 18.6), (x - 1, 19.4), (x - w + 1, 19.4), (x - w, 18.6), (x - w, 0)], m, 48) for x, w, m in ((-337, 7, G), (-399, 9, G), (-468, 5, K))]
    # ribbed sleeve with notches over the cell
    o = lx(0, Z, [(-343, 16.4), (-343, 18.4), (-399, 18.4), (-399, 16.4)], G, 56); o = cut(o, xprism([(-40, -30), (40, -30), (40, 3), (-40, 3)], -346, -397, D))
    for x in (-354, -376): o = cut(o, xprism([(4, 0), (40, 0), (40, 18), (4, 18)], x, x - 5.4, D), xprism([(-40, 0), (-4, 0), (-4, 18), (-40, 18)], x, x - 5.4, D))
    p.append(bevel(tidy(o), .4, 1, 24)); p += ps([(596, 346), (604, 345), (604, 357), (596, 358)], 10, 18, G, .6); p += ps([(486, 366), (490, 343), (494, 343), (492, 366)], 8, 17, K, .4) if 0 else []
    # coils and loom
    for i, x in enumerate((-470, -474.4, -478.8, -492, -496.4, -500.8)): p.append(lx(0, Z, [(x, 14), (x, 18.6), (x - .9, 19.8), (x - 2.4, 19.8), (x - 3.4, 18.6), (x - 3.4, 14)], K if i % 3 else M['abo'], 48))
    for i, (a, b, c, d) in enumerate(((303, 306, 316, 319), (308, 313, 319, 323), (313, 319, 322, 326), (327, 322, 325, 330), (334, 325, 329, 333), (344, 331, 332, 334))): p += cab([(734, a), (744, (a + b) / 2 + 1), (758, b), (774, (b + c) / 2), (790, c), (814, d)], 19 - (i % 3) * 1.6, 1.7, W if i % 2 else K)
    for i in range(3): p += cab([(733, 336 + i * 3), (741, 328 + i * 3), (752, 322 + i * 3), (766, 321 + i * 2.6)], 20.6 - i, 1.3, M['abe'] if i == 1 else W)
    for i in range(6): p += cab([(774.6 + i * 2.9, 301), (774 + i * 2.9, 318), (774.6 + i * 2.9, 340)], 20.6, 1.25, W if i % 2 else M['abo'])
    p.append(ploft([(-560, [(0, -14), (19, -14), (23, -10), (23, 19), (16, 26), (0, 26)]), (-606, [(0, -14), (17, -14), (21, -10), (21, 19), (16, 26), (0, 26)])], K, 1.2)); p += ps(rcq([(817, 315.6), (836, 313), (836, 333), (817, 335.6)], 2, 2), 20, 24, G, .7); p += ps([(820, 318.6), (833, 317), (833, 330), (820, 332)], 23, 24.5, L, .5); p += [txs('II', (822, 329), (831, 328), 24.6, s, D, 8, 1) for s in (1, -1)]
    # tail of the cell behind the rails
    p.append(lx(0, -9, [(-588, 0), (-588, 12), (-630, 12), (-630, 0)], P_, 32)); p += [lx(0, -9, [(x, 11), (x, 13.6), (x - 3, 13.6), (x - 3, 11)], G, 32) for x in (-590, -624)]
    # lightning
    for q in (((638, 314), (700, 336), 1), ((640, 330), (662, 324), 2), ((660, 326), (684, 346), 3), ((684, 346), (704, 336), 4), ((662, 324), (676, 308), 5), ((676, 308), (698, 312), 6), ((508, 346), (546, 340), 7), ((506, 326), (536, 316), 8), ((536, 316), (536, 332), 9), ((640, 318), (660, 312), 14)): bolt_(q[0], q[1], 17.4 if q[2] in (1, 2, 3) else 16.4, 16.6, q[2], .75 if q[2] < 5 else .55)
    for q in (((562, 354), (586, 348), 10), ((612, 350), (622, 346), 11), ((706, 306), (720, 310), 12), ((738, 306), (756, 303), 13), ((478, 366), (492, 364), 15)): bolt_(q[0], q[1], 17.6, 17.6, q[2], 1.1, 6)
    bolt_((836, 366), (866, 362), 12.6, 12.6, 16, .8, 8); bolt_((846, 352), (850, 378), 12.8, 12.8, 17, .6, 7); return J('Core', [q for q in p if q])
def build_receiver():                                                                       # red saddle shell with swept cut-outs, warning panel, rail, rear emitter
    R_, K, D, E, G, L, F, T_ = M['abr'], M['abk'], M['abz'], M['abe'], M['abg'], M['abl'], M['abf'], M['abi']; p = []; Y = 28
    P = [(796, 281), (806, 278), (860, 272), (925, 268), (1008, 262.4), (1013, 266), (1017, 278), (1008, 285), (995, 297), (984, 313), (975, 331), (968, 347), (962, 359.6), (892, 367), (885, 366), (879, 350), (870, 333), (858, 317), (845, 305.6), (828, 299), (808, 297), (803, 292)]
    o = pb(P, Y, R_, 0); o = fac(o, [(796, 280), (860, 272), (1016, 262)], Y, 11, 10, 1, 4); o = fac(o, [(890, 367.2), (962, 359.8)], Y, 2.4, 2.4, -1); o = cut(o, xprism([(-24, -40), (24, -40), (24, 14), (10, 28), (-10, 28), (-24, 14)], -540, -800, D)); o = bevel(tidy(o), .8, 1, 24); p.append(o); T = tree(o)
    p.append(ploft([(-606, [(0, -26), (22, -26), (22, 12), (9, 26), (0, 26)]), (-716, [(0, -26), (22, -26), (22, 12), (9, 26), (0, 26)])], K, 1)); ln(p, T, [(808, 298), (828, 300), (845, 306.8), (858, 318), (870, 334), (879, 351), (885, 365)], E, 0.50); ln(p, T, [(1016, 279), (1007, 286), (994, 298), (983, 314), (974, 332), (961, 358)], E, 0.50); ln(p, T, [(803, 279), (808, 290), (820, 296)], E, 0.36)
    pl_ = [(901.6, 329), (938, 314), (951, 313), (950.4, 343), (938, 344.4), (901.6, 336.6)]; p += ps(pl_, 27, 29.0, R_, .7); Tp = tree(p[-2]); ln(p, Tp, [(904, 330), (938.4, 316), (949, 315), (948.4, 341), (938, 342.4), (904, 335.4), (904, 330)], M['abR'], .8, .16)
    p += [txs(t, (926, 327 + i * 5.6), (946, 325.6 + i * 5.6), 29.1, s, T_, 4, 1) for i, t in enumerate(('ARC FIELD', 'KEEP SHUT', 'VOID 07')) for s in (1, -1)]
    for i, t in enumerate(('LOADED', 'BLEED', 'HOLD FIVE', 'CLEAR', 'TURN')): p += [txw(t, (957, 311 + i * 4.4), (957 + 3 * len(t), 311 + i * 4.4 - .25 * len(t)), 28.05, s, T_, 3.7, lambda q: 0) if 0 else txs(t, (957, 311 + i * 4.4), (957 + 3 * len(t), 311 + i * 4.4 - .25 * len(t)), 28.1, s, T_, 3.7, 1) for s in (1, -1)]
    scs(p, 891, 355.5, Y, 3.0); scs(p, 961, 347.5, Y, 2.4)
    for x, z, y in ((-577, 34.6, 22.6), (-762, 34.0, 22.6)): p += [axl((x, s * y, z), (0, s * .73, .68), [(0, 0), (0, 3), (.6, 3), (.6, 2.2), (1.1, 2.0), (1.1, 0)], G if x < -700 else E, 24) for s in (1, -1)]
    # rail on the roof
    p.append(bevel(xprism([(-9, 40), (9, 40), (9, 44), (6, 45.6), (-6, 45.6), (-9, 44)], -613, -770, K), .5, 1, 24)); p += [bevel(xprism([(-10.4, 42.6), (10.4, 42.6), (8, 47.4), (-8, 47.4)], -616 - i * 7.6, -621 - i * 7.6, G), .5, 1, 24) for i in range(5)]; p += [xprism([(s * 6 - 2.4, 45), (s * 6 + 2.4, 45), (s * 6 + 1.6, 46.8), (s * 6 - 1.6, 46.8)], -656, -700, L) for s in (1, -1)]; p.append(xprism([(-3, 45), (3, 45), (3, 46), (-3, 46)], -656, -700, D))
    # rear emitter
    z = 7.6; p.append(lx(0, z, [(-690, 0), (-690, 17.6), (-776, 17.6), (-778, 19), (-783, 19), (-784, 17.4), (-787, 17.4), (-788, 19), (-796, 19), (-800, 16.4), (-802, 13), (-810, 12), (-812, 9.6), (-818, 8.6), (-822, 5.4), (-825, 5), (-826, 0)], R_, 56)); p += [lx(0, z, [(x, 16), (x, 19.4), (x - 1.2, 19.4), (x - 1.2, 16)], E, 56) for x in (-782, -795)]; p += [lx(0, z, [(-805, 11), (-805, 13), (-808, 13), (-808, 11)], G, 40)]
    p += ps([(980, 316), (1026, 309.6), (1026, 316), (978, 322.6)], 14, 18.4, D, .6); p += ps([(984, 317.4), (1022, 312), (1022, 314), (984, 319.6)], 16, 18.8, M['abb'], .4); p += [txs('HOLLOW FDY', (996, 305), (1032, 299.4), 17.9, s, E, 5.6, 1) for s in (1, -1)]; p.append(xprism([(-17, 4), (17, 4), (18.6, 12), (13, 27), (-13, 27), (-18.6, 12)], -735, -794, R_)); p += [xprism([(-12.8, 20), (12.8, 20), (12.8, 27.3), (-12.8, 27.3)], x, x - 2, D) for x in (-750, -757, -764)]
    # lower charge channel and lightning
    p.append(lx(0, -17, [(-700, 0), (-700, 8), (-775, 8), (-775, 0)], M['abp'], 28))
    for q in (((972, 345), (985, 354), 21), ((985, 354), (1012, 340), 22), ((976, 350), (996, 344), 23), ((1000, 342), (1016, 332), 24)): bolt_(q[0], q[1], 12, 9, q[2], .95, 7)
    return J('Receiver', [q for q in p if q])
def build_scope():                                                                          # two-block sight: square lens tube, taller rear housing, hooked mount
    A, K, D, E, G, L, F = M['abo'], M['abk'], M['abz'], M['abe'], M['abg'], M['abl'], M['abf']; p = []; Z = 83.0; OPX.update(x=-776.0, c=(0, Z))
    f = lambda w, b, t, c=6.5, d=5: [(0, b), (w - d, b), (w, b + d), (w, t - c), (w - c, t), (0, t)]
    X0 = V3(902, 214, 13)[0] - 2.4
    o = ploft([(X0, f(12.6, 67.4, 98.2, 4, 4)), (X0 - 4, f(13.2, 66.4, 99, 4, 4)), (X0 - 40, f(13.2, 66.4, 99.8, 4, 4)), (-724, f(14.6, 64, 100.4, 5, 4))], A, 0); o = cut(o, xprism(tri([(-8, 71.6), (8, 71.6), (9, 73), (9, 92.6), (8, 94), (-8, 94), (-9, 92.6), (-9, 73)]), -600, X0 - 21, D)); o = bevel(tidy(o), .8, 1, 24); p.append(o); T = tree(o)
    hx = lambda w, b, t, c: [(-w + c, b), (w - c, b), (w, b + c), (w, t - c), (w - c, t), (-w + c, t), (-w, t - c), (-w, b + c)]
    fr = xprism(tri(hx(12.8, 66.8, 98.8, 3.6)), X0 + 3, X0 - 1.6, G); fr = cut(fr, xprism(tri(hx(9, 71.4, 94.2, 2)), -640, -670, D)); p.append(bevel(tidy(fr), .9, 1, 24)); p.append(one([(X0 + 3.1, y, z) for y, z in hx(10, 70.4, 95.2, 2.4) + hx(10, 70.4, 95.2, 2.4)[:1]], .6, M['aby'], 6)); p.append(xprism(tri(hx(9.2, 71.2, 94.4, 2)), X0 - 9, X0 - 11, M['abj'])); p.append(xprism(tri(hx(6.4, 74.6, 91, 2)), X0 - 7.6, X0 - 9.4, M['aby']))
    # rear housing, stepped face, rear window
    b_ = ploft([(-715, f(16, 64.6, 99.6, 6)), (-717, f(19.4, 63.4, 101, 8)), (-742, f(20, 63.4, 101.4, 8)), (-772, f(20, 63.4, 100.4, 8)), (-786, f(16.6, 66, 95.4, 6))], A, 0); b_ = cut(b_, xprism(tri(hx(12, 72, 94, 3)), -780, -806, D)); b_ = bcut(b_, [(976, 236), (984, 229), (1016, 228), (1016, 238)], 20, 15, D); b_ = bevel(tidy(b_), .8, 1, 24); p.append(b_); T2 = tree(b_); p.append(xprism(tri(hx(12.4, 71.6, 94.4, 3)), -782, -784, M['abj'])); p.append(one([(-786.3, y, z) for y, z in hx(13, 71, 95, 3.4) + hx(13, 71, 95, 3.4)[:1]], .7, E, 6))
    ln(p, T, [(903.6, 192), (904, 213.4), (903.6, 235)], E, 0.43); ln(p, T, [(904, 213.4), (924, 213), (931, 222), (933, 234)], E, 0.43); ln(p, T, [(924, 213), (932, 205), (931, 188.6)], E, 0.43); ln(p, T2, [(970, 200), (1010, 199)], E, 0.36); ln(p, T2, [(1009, 190), (1010, 199), (1010, 230)], M['abR'], .7); scs(p, 920, 203, 13.4, 1.2, L); scs(p, 923, 208, 13.4, .9, L); scs(p, 921, 219, 13.4, .9, L); p += ps([(960, 194), (967, 200), (967, 251), (960, 252)], 14, 19.4, D, .5)
    lg = [(924, 234), (1022, 230), (1025, 238), (1022, 246), (1010, 255), (992, 261.6), (948, 262.6), (930, 261), (930, 250), (928, 241)]; p.append(pb(lg, 11, A, 1.8)); T4 = tree(p[-1]); ln(p, T4, [(934, 236), (944, 245), (950, 260)], E, 0.50); p += ps([(966, 246), (1008, 240), (1022, 238.6), (1022, 242), (1006, 249), (966, 253)], 10, 17, F, 1); p += ps([(1006, 244), (1024, 238), (1026, 241), (1012, 254)], 11, 15, M['abR'], .8); p.append(pb([(914, 257), (948, 254), (948, 264), (914, 266)], 8, K, 1.2)); scs(p, 978, 256, 11.4, 2.0)
    p.append(xprism([(-7, 100), (7, 100), (6, 101.9), (-6, 101.9)], -728, -758, G)); return J('Scope', [q for q in p if q])
def build_well():                                                                           # big front block: ribbed face, red clamp box, chamfered heel
    A, V_, K, D, E, G, R_ = M['abm'], M['abv'], M['abk'], M['abz'], M['abe'], M['abg'], M['abr']; p = []; Y = 23
    P = [(875.6, 398), (956, 390), (957, 444), (968, 482), (982, 522), (975, 560), (970, 572), (903, 607.4), (872.4, 613.6)]
    o = pb(P, Y, A, 0); o = fac(o, [(872, 612), (903, 606), (971, 571)], Y, 7, 6.4, -1, 5)
    a, b = V3(875.6, 398, Y), V3(872.4, 612, Y)
    for s in (1, -1): o = cut(o, hull3([(q[0] + dx, s * y, q[2] + k) for q, k in ((a, 8), (b, -8)) for dx, y in ((1.6, Y - 6.4), (-6.2, Y + 1.4), (6, Y + 6))], A))
    o = bevel(tidy(o), .8, 1, 24); p.append(o); T = tree(o); xf = lambda z: a[0] + (b[0] - a[0]) * (z - a[2]) / (b[2] - a[2])
    # front face: two flutes, catch, trim line
    fz = [(-68, -190)]; F_ = bevel(tidy(hull3([(xf(z) + k, y, z) for z in (-62, -200) for y in (-16.6, 16.6) for k in (-3, 1.6)], V_)), .8, 1, 24)
    for y in (-7, 7): F_ = cut(F_, hull3([(xf(z) + k, y + w, z) for z in (-126, -192) for w in (-3.6, 3.6) for k in (.2, 6)], D))
    p.append(bevel(tidy(F_), .5, 1, 24)); [p.append(one([(xf(z) + .6, y, z) for z in (-128, -190)], 1.4, V_, 8)) for y in (-7, 7)]; U_ = [(-11, -72), (-11, -108), (-8, -114), (8, -114), (11, -108), (11, -72)]; p.append(one([(xf(z) + 1.8, y, z) for y, z in U_], .55, E, 6))
    p.append(bevel(hull3([(xf(z) + k, y, z) for z in (-70, -96) for y in (-7.6, 7.6) for k in (0, 6.4)], K), 1.4, 1, 24)); p += [axl((xf(z) + 6, 0, z), (1, 0, 0), [(0, 0), (0, 3.6), (1.2, 3.2), (1.2, 1.2), (.6, 1.2), (.6, 0)], M['abR'], 20) for z in (-76, -83, -90)]; p.append(bevel(hull3([(xf(z) + k, y, z) for z in (-60, -68) for y in (-15, 15) for k in (-2, 3.4)], K), 1, 1, 24))
    p += [bevel(hull3([(xf(z) + 2 - .01 * i, y, z + dz) for y in (-5, 5) for dz in (0, 1.4) for z in (-120 - 0 * i,)] + [(xf(-120) - 1, y, -119) for y in (-5, 5)], E), .1, 1, 24) for i in range(1)]
    ln(p, T, [(951.6, 477), (960, 510), (974, 559)], M['abR'], .7); ln(p, T, [(882, 412), (880, 606)], M['abR'], .7)
    bx = [(894, 410), (902, 405.6), (952, 399), (955, 404), (955.4, 440), (959, 470.6), (956, 473), (911, 479), (907, 475), (905, 440), (900, 432.6), (893, 428)]; q_ = ps(bx, 22, 33, R_, 0); q_ = [bevel(tidy(o_), 2.6, 1, 24) for o_ in q_]; p += q_; Tb = tree(q_[0]); ln(p, Tb, [(914, 407), (919, 416), (919, 432), (939, 429.6), (939, 414), (934, 404)], E, 0.43); ln(p, Tb, [(942, 430), (943, 440), (953, 440.6)], E, 0.36); p += ps([(894, 411), (902, 407), (913, 406), (917, 414), (906, 419), (895, 421)], 30, 34, G, 1.4)
    ln(p, Tb, [(908, 446), (954, 440)], D, .5, .1) if 0 else None; scs(p, 933, 495, Y, 3.8); scs(p, 946, 559, Y, 3.8); p += [txs('FIELD CELL', (924, 588), (952, 575), Y + .1, s, M['abi'], 4, 1) for s in ()]; return J('Magwell', [q for q in p if q])
def build_frame():                                                                          # skeleton chassis: bridge, trigger guard, thumbhole grip, saddle to the stock
    F, K, D, E, G, L = M['abf'], M['abk'], M['abz'], M['abe'], M['abg'], M['abl']; p = []
    br = [(879, 370), (890, 366), (1003, 357), (1016, 349), (1031, 337), (1040, 333.6), (1071, 333), (1074.6, 338), (1074.6, 352), (1079, 358), (1077, 364), (1068, 377), (1050, 385), (1034, 389), (1000, 393), (970, 398), (879, 406)]
    o = pb(rcq(br, 3, 2), 20, F, 0); o = fac(o, [(879, 370), (890, 366), (1003, 357), (1016, 349), (1031, 337), (1040, 333.6), (1073, 333)], 20, 3.4, 3.2, 1); o = bcut(o, [(899, 377), (966, 368.6), (966, 394), (882, 403), (882, 392), (897, 390)], 20, 15.4, D); o = bcut(o, [(974, 366), (999, 363), (1000, 386), (974, 390)], 20, 16, D); o = bevel(tidy(o), 1.1, 1, 24); p.append(o); T = tree(o)
    ln(p, T, [(882, 371), (890, 368), (1003, 359.4), (1016, 351.6), (1031, 339.6), (1040, 336), (1070, 335.4)], E, 0.50); ln(p, T, [(972, 367), (972, 392), (1001, 388)], E, 0.50); scs(p, 890, 380, 20, 4.6, M['abR']); p += ps([(931, 378), (962, 374), (962, 383), (936, 386)], 14, 17.4, K, .8); p += cab([(931, 379), (936, 385), (962, 382)], 17.4, .6, E)
    for i in range(6): p += ps([(976, 366.4 + i * 3.4), (982, 365.8 + i * 3.4), (982, 367.8 + i * 3.4), (976, 368.4 + i * 3.4)], 15, 18.8, L, .3)
    # selector wheel
    p += [dsc(1042, 360, 20, r, h, s, m, n) for s in (1, -1) for r, h, m, n in ((12.4, .4, D, 48), (11.4, 1.6, F, 48), (6.4, 2.6, G, 40), (5, 3.2, E, 32), (4, 3.4, D, 32), (2.4, 3.8, L, 6))]; p += cab([(1026, 377), (1023, 366), (1025, 353), (1034, 344), (1044, 342)], 20.4, .8, E); p += ps([(1027, 357), (1036, 358.6), (1036, 362), (1028, 361.6)], 21, 23, M['aba'], .5); p += ps([(1052, 351), (1066, 349), (1068, 352), (1068, 356), (1054, 358)], 19, 21.6, F, .7)
    # grip, guard, strut
    g = [(1003, 390), (1050, 382), (1068, 376), (1060, 383), (1054, 393), (1052, 405), (1055, 416), (1060, 427), (1067, 434.6), (1084, 440), (1100, 434), (1114, 427), (1126, 423), (1135, 424), (1139, 430), (1139.6, 474), (1121, 484.6), (1086, 503), (1053, 519), (1048, 525), (1044, 531.4), (1004, 550), (962, 570), (962, 540), (980, 524), (1004, 526), (1024, 517), (1038, 507), (1045, 494), (1045, 478), (1040, 462), (1030, 448), (1014, 439.4), (1001, 440), (983, 448), (957, 446), (957, 440), (976, 440), (990, 434), (1000, 426), (1003, 410)]
    o = pb(rcq(g, 3, 2), 16.6, F, 0); o = bevel(tidy(o), 4.2, 2, 24); p.append(o); T2 = tree(o)
    ln(p, T2, [(1036, 388), (1047, 396), (1050, 412), (1056, 430), (1070, 456), (1077, 478), (1074, 492), (1056, 512), (1050, 520)], E, 0.50, .16); ln(p, T2, [(1027, 432), (1048, 424), (1052, 414)], E, 0.43); ln(p, T2, [(1130, 414), (1130, 478)], D, 1.0, .12); ln(p, T2, [(1133, 416), (1133, 477)], E, 0.36); ln(p, T2, [(1003, 531), (1003, 540), (1000, 548)], E, 0.43)
    # finger wells either side of the grip root, checkered palm patch
    p += ps(spl_([(1006, 394), (1016, 391), (1026, 393), (1027, 404), (1021, 418), (1013, 424), (1007, 412), (1006, 394)], 3)[:-1], 14, 17.2, K, .8); knb = knurl([(1052, 458), (1066, 462), (1074, 478), (1070, 488), (1056, 492), (1050, 480)], 16.4, F, 3.4, .5); p += knb; scs(p, 994, 535, 16.4, 4.0)
    return J('Frame', [q for q in p if q])
def build_trigger():
    K, E = M['abo'], M['abe']; p = [pb(rcq([(977, 392), (992, 390), (991, 404), (988, 416), (981, 427), (977, 427), (981, 414), (981, 403)], 2.4, 3), 4.4, K, 1.4)]; T = tree(p[0]); ln(p, T, [(983, 404), (983, 414), (980, 424)], E, 0.36); return J('Trigger', p)
def build_bolt():                                                                           # sprung electrode facing the emitter
    R_, G, K, E, D = M['abr'], M['abg'], M['abk'], M['abe'], M['abz']; z = 3.2; p = [lx(0, z, [(-846, 0), (-846, 6), (-850, 7.6), (-856, 8.4), (-862, 10), (-868, 10.6), (-868, 13), (-874, 13), (-874, 0)], R_, 44)]
    GLW.append(lx(0, z, [(-836, 0), (-836.6, 2.4), (-839, 4), (-843, 5), (-848, 5.4), (-848, 0)], M['cya'], 28)); p += [lx(0, z, [(x, 4), (x, r), (x - 1.4, r), (x - 1.4, 4)], E, 40) for x, r in ((-850, 8.4), (-860, 10.4), (-871, 13.4))]
    p.append(pb([(1072, 292), (1076, 275), (1082, 272.6), (1088, 276), (1094, 293)], 3.4, K, 1.2)); scs(p, 1079.6, 277, 3.4, 2.4); GLW.append(one([(-825 - 1.4 * i, .9 * math.sin(i * 2.1), 5.6 - i * .28 + math.sin(i * 1.7)) for i in range(9)], .7, M['cya'], 5)); return J('Bolt', p)
def build_stock():                                                                          # armoured stock: red breech tube, layered side plates, tray, engraved mark, bridging rods
    A, Q, K, D, E, G, L, T_ = M['abs'], M['abq'], M['abk'], M['abz'], M['abe'], M['abg'], M['abl'], M['abi']; p = []; Y = 21
    P = [(1113, 320.4), (1155, 315.4), (1300, 300), (1299, 392), (1284, 400), (1243, 419), (1238, 428), (1156, 463), (1143, 475), (1137, 476), (1132, 470), (1131, 434), (1140, 426), (1144, 412), (1144, 372), (1140, 362), (1131, 357), (1113, 361)]
    o = pb(P, Y, A, 0); o = bevel(tidy(o), 2.2, 1, 24); p.append(o); T = tree(o); ln(p, T, [(1116, 322.6), (1154, 317.6)], E, 0.43); ln(p, T, [(1132, 359.6), (1142, 364), (1146.6, 373), (1146.6, 412), (1141, 428), (1134, 434)], E, 0.50)
    main = [(1157, 317), (1243, 307), (1241, 399), (1239, 413), (1170, 443), (1156, 452), (1153, 455)]; q_ = ps(main, 20, 23.4, A, 0); q_ = [bevel(tidy(o_), 1.6, 1, 24) for o_ in q_]; p += q_; Tm = tree(q_[0]); st2 = ps([(1247, 306.6), (1276, 303.4), (1274, 403), (1243.6, 417)], 20, 24, A, 1.4); p += st2; st3 = ps([(1280, 303), (1297.6, 301), (1296.6, 391), (1278, 400)], 20, 23.0, A, 1.2); p += st3
    ln(p, tree(st2[0]), [(1249, 309), (1273, 306.4), (1271.6, 402)], E, 0.43); ln(p, tree(st3[0]), [(1282, 305.6), (1295, 304), (1294, 389)], E, 0.43); ln(p, Tm, [(1160, 319.6), (1240, 310)], E, 0.43); ln(p, Tm, [(1159, 320), (1156, 449)], E, 0.43)
    scs(p, 1169, 330, 23.4, 3.6); scs(p, 1288, 341, 23.0, 3.0); scs(p, 1261, 395, 24, 3.4); p += [dsc(u, v, 21, 1.4, .2, s, D, 12) for u, v in ((1125.6, 332), (1134, 343)) for s in (1, -1)]; p += ps([(1164, 351), (1168, 350.4), (1168, 359), (1164, 359.6)], 23, 23.6, D, .1); p += ps([(1236, 342), (1239.6, 341.6), (1239.6, 349), (1236, 349.4)], 23, 23.6, D, .1)
    # own mark: dagger under an arch
    e = lambda L_, w=.8, m=E: (ln(p, Tm, L_, D, w * 2.2, .08), ln(p, Tm, [(a_ + .5, b_ + .4) for a_, b_ in L_], G, w * .42, .16))
    for d, m in ((0, E),): [e(L_, w, m) for L_, w in (([(1185, 336), (1190, 330), (1194, 322), (1203, 317), (1212, 320), (1217, 327), (1221, 330)], 1.0), ([(1190, 334), (1195, 327), (1203, 322.6), (1210, 325), (1214, 331)], .7), ([(1185, 336), (1192, 335), (1192, 372), (1194, 383)], .9), ([(1190, 338), (1189.6, 368), (1194, 383)], .7), ([(1221, 330), (1212, 332), (1212, 368), (1208, 381)], .9), ([(1215, 334), (1214.6, 364), (1208, 381)], .7), ([(1173, 352), (1178, 350), (1230, 345), (1232, 343)], 1.0), ([(1173, 352), (1177, 356), (1230, 348.6), (1232, 343)], .7), ([(1201, 326), (1201, 410)], .8), ([(1197, 352), (1197, 394), (1201, 414), (1204, 394), (1204, 351)], .8), ([(1197, 330), (1201, 326), (1206, 329), (1206, 344), (1201, 348), (1197, 345), (1197, 330)], .7), ([(1196, 397), (1201, 404), (1205, 396)], .6))]
    # tray
    tr = [(1146, 462), (1170, 447), (1234, 420), (1242, 424), (1242, 430), (1229, 436.6), (1156, 472), (1146, 478), (1143, 472)]; q_ = ps(tr, 16, 27, M['abt2'], 0); q_ = [bevel(tidy(o_), 2.4, 1, 24) for o_ in q_]; p += q_; ln(p, tree(q_[0]), [(1152, 467), (1236, 427)], K, .8); ln(p, tree(q_[0]), [(1150, 461), (1238, 422.6)], E, 0.36); p += ps([(1232, 405), (1241, 402), (1241, 420), (1232, 423)], 22, 24, D, .4); scs(p, 1234.6, 415.6, 24, 1.6)
    # breech: beam + tube
    bm_ = [(1112, 296), (1122, 292.6), (1172, 291.6), (1290, 288.8), (1301, 288.4), (1302, 299.6), (1160, 314.6), (1112, 320)]; o = pb(bm_, 21.4, Q, 0); o = bevel(tidy(o), 2, 1, 24); p.append(o); Tq = tree(o); ln(p, Tq, [(1120, 294.6), (1172, 293.4), (1299, 290.4)], E, 0.50); ln(p, Tq, [(1121, 296), (1121, 318)], E, 0.36)
    for u, v in ((1175.4, 305), (1260, 296.4)): p += ps([(u - 3.4, v - 3.6), (u + 3.4, v - 4), (u + 3.4, v + 3), (u - 3.4, v + 3.6)], 20.6, 21.7, D, .2)
    sc = lambda w, b, t: [(0, b), (w, b), (w, (b + t) * .5), (w * .9, b + (t - b) * .78), (w * .52, t - 1), (w * .3, t), (0, t)]; o = ploft([(-874, sc(15, -8, 21)), (-880, sc(18, -8, 25.6)), (-925, sc(18, -8, 25.8)), (-929, sc(19, -8, 28.6)), (-944, sc(19, -8, 28.2)), (-948, sc(18, -8, 26)), (-1078, sc(17, -8, 24.4)), (-1084, sc(15, -8, 21.6))], Q, 0); o = bcut(o, [(1136, 281.4), (1168, 277.6), (1170, 281), (1166, 285), (1137, 287)], 18, 12, D); o = bevel(tidy(o), .8, 1, 24); p.append(o); Tr = tree(o)
    p.append(lx(0, 3.4, [(-872, 0), (-872, 14), (-874, 16.4), (-878, 16.4), (-880, 15), (-880, 0)], Q, 48)); p += [lx(0, 5, [(x, 14), (x, 18.4), (x - 2, 18.4), (x - 2, 14)], E, 48) for x in (-884, -892)]; ln(p, Tr, [(1172, 277.6), (1230, 275.4), (1290, 274)], L, 1.1, .3); ln(p, Tr, [(1172, 281), (1290, 277.4)], D, .8, .12); ln(p, Tr, [(1128, 283), (1166, 278)], E, 0.36); p += [xprism([(-6, 27), (6, 27), (5, 29.8), (-5, 29.8)], -930 - i * 5, -932.6 - i * 5, G) for i in range(3)]
    # bridge rods and front box
    p.append(pb([(1002, 322.6), (1040, 319), (1113, 310), (1113, 317), (1042, 326), (1002, 330.4)], 9, M['abo'], 1)); p.append(lx(0, -18.6, [(-760, 0), (-760, 5.6), (-838, 5.6), (-838, 6.6), (-846, 6.6), (-846, 5.6), (-882, 5.6), (-882, 0)], M['aby'], 32)); o = pb([(1083, 325), (1113, 320), (1113, 360.6), (1096, 356), (1086, 351), (1082, 344)], 15.6, K, 2.4); p.append(o); p += ps([(1090, 330), (1106, 328), (1106, 344), (1090, 345)], 14.6, 16.4, D, .6); return J('Stock', [q for q in p if q])
def build_butt():                                                                           # sprung black butt: post, flared top pad, textured plate, lower arm with spike
    K, D, E, G, B_ = M['abk'], M['abz'], M['abe'], M['abg'], M['aby']; p = []
    p.append(pb([(1296, 298), (1312, 292), (1309, 404), (1290, 406), (1280, 402), (1298, 391)], 15, D, 1.4)); o = pb([(1309, 290), (1322, 288), (1315.6, 418), (1313, 420), (1307, 419)], 23, K, 0); o = bevel(tidy(o), 2.6, 1, 24); p.append(o); T = tree(o); ln(p, T, [(1311, 292), (1308.6, 417)], G, .8); ln(p, T, [(1318, 291), (1312.6, 416)], G, .8)
    tp = [(1302, 262), (1306, 250), (1313, 239), (1317, 238), (1333, 239.4), (1329, 262), (1325, 281), (1319, 282), (1316, 273), (1311, 286), (1307, 281), (1303, 270)]; o = pb(tp, 12.6, K, 0); o = bevel(tidy(o), 2.2, 1, 24); p.append(o); T2 = tree(o); p += ps([(1312, 242.6), (1330, 242), (1325, 260), (1308, 261)], 10, 13.3, B_, 1); ln(p, T2, [(1314, 240), (1307.6, 251), (1304, 261)], E, 0.58); p.append(pb([(1292, 268), (1306, 270), (1306, 288), (1293, 287)], 12, M['abl'], .8)); p.append(pb([(1303, 262), (1318, 260), (1314, 300), (1304, 300)], 9, D, 1)); p += ps([(1299, 288), (1305, 287), (1305, 311), (1300, 311)], 17, 24, G, .8); p += ps([(1295, 366), (1301, 368), (1300, 392), (1294, 394)], 18, 24, M['abo'], 1)
    for i in range(14):                                                                      # raised diamonds on the shoulder plate
        for j in range(5):
            z = -4 - i * 7.4; y = -15 + j * 7.5 + (i % 2) * 3.7 - 1.8; q = V3(1322, 288, 23); r = V3(1315.6, 418, 23); x = q[0] + (r[0] - q[0]) * (z - q[2]) / (r[2] - q[2]); p.append(axl((x + .6, y, z), (-1, 0, 0), [(0, 0), (0, 2.6), (1.7, 1.0), (1.7, 0)], G, 6))
    ar = [(1236, 452), (1234, 441), (1243, 427), (1262, 416), (1284, 406), (1311, 396), (1312, 410), (1287, 420), (1283, 430), (1262, 440)]; o = pb(ar, 10, K, 1.6); p.append(o); scs(p, 1267, 429, 10, 1.8); scs(p, 1285, 414, 10, 1.8); sp_ = [(1221, 471), (1226, 446), (1237, 437), (1236, 454), (1261, 458), (1262.6, 460.6), (1244, 466), (1228, 474)]; p.append(pb(sp_, 8.6, K, 1.4)); ln(p, tree(p[-1]), [(1237, 456), (1260, 459.4)], G, .7); return J('Butt', [q for q in p if q])
def build_mag():                                                                            # cell box under the stock with a split base
    A, K, D, E, G = M['abm2'], M['abk'], M['abz'], M['abe'], M['abg']; p = []; Y = 12
    o = pb([(1137, 462), (1218, 424), (1218.4, 483.6), (1137, 497)], Y - .4, A, 0); o = bevel(tidy(o), 2, 1, 24); p.append(o); T = tree(o); p.append(pb([(1139, 495), (1216, 482), (1216, 487), (1139, 500)], Y - 2, D, .6)); o = pb([(1136.6, 499), (1218.6, 485.6), (1217, 506), (1180, 515.6), (1136.6, 521.4)], Y + .4, A, 0); o = fac(o, [(1136.6, 521.4), (1180, 515.6), (1217, 506)], Y + .4, 4, 4, -1); o = bevel(tidy(o), 1.6, 1, 24); p.append(o); T2 = tree(o)
    ln(p, T, [(1184, 462), (1184, 488)], M['abR'], .8); ln(p, T, [(1141, 470), (1141, 495)], E, 0.43); ln(p, T2, [(1140, 501), (1215, 488.6)], E, 0.36); ln(p, T2, [(1205, 491), (1208, 497)], E, 0.43); x0 = V3(1137, 497, 0)[0]
    p += [bevel(xprism([(y - 2.4, -152), (y + 2.4, -152), (y + 2.4, -122), (y - 2.4, -122)], x0 + 1, x0 - 3, K), .6, 1, 24) for y in (-5, 5)]; p += [txs('CELL 5', (1150, 507), (1172, 503.6), Y + .5, s, M['abi'], 5, 1) for s in (1, -1)]; return J('Mag', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('abx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('abh', '#808080', '#767676', {'metal': 0.75, 'rough': 0.3, 'wear': '#b08a80', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abu', '#808080', '#767676', {'metal': 0.75, 'rough': 0.3, 'wear': '#a88078', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abt', '#808080', '#767676', {'metal': 0.92, 'rough': 0.22, 'wear': '#e0dcd2', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abs', '#808080', '#767676', {'metal': 0.78, 'rough': 0.28, 'wear': '#a89a9c', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abq', '#808080', '#767676', {'metal': 0.8, 'rough': 0.26, 'wear': '#c08478', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abf', '#808080', '#767676', {'metal': 0.8, 'rough': 0.28, 'wear': '#b49a9a', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abm', '#808080', '#767676', {'metal': 0.72, 'rough': 0.3, 'wear': '#a87a70', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abv', '#808080', '#767676', {'metal': 0.75, 'rough': 0.28, 'wear': '#8a7a98', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abr', '#808080', '#767676', {'metal': 0.8, 'rough': 0.27, 'wear': '#d08a7c', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abp', '#808080', '#767676', {'metal': 0.5, 'rough': 0.25, 'wear': '#c090d8', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.2, 'rust': 0.05}), ('abo', '#808080', '#767676', {'metal': 0.75, 'rough': 0.3, 'wear': '#a87870', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5, 'rust': 0.05}), ('abm2', '#54484e', '#3c464e', {'metal': 0.75, 'rough': 0.3, 'wear': '#9a8a8c', 'edge': 1.0, 'scratch': 0.5, 'dirt': 0.5}), ('abt2', '#726c64', '#625c54', {'metal': 0.88, 'rough': 0.26, 'wear': '#c8bfae', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.5}), ('abd', '#5c5a64', '#4c4a54', {'metal': 0.9, 'rough': 0.24, 'wear': '#a8a4a8', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.4}), ('abl', '#c0c0b6', '#b0b0a6', {'metal': 0.95, 'rough': 0.2, 'wear': '#e8e6dc', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.4}), ('abk', '#2a2c31', '#202227', {'metal': 0.5, 'rough': 0.36, 'wear': '#5c5e64', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.3}), ('abz', '#0c0a0e', '#08070a', {'metal': 0, 'rough': 0.8, 'wear': '#1a1a1e', 'edge': 0.1}), ('abe', '#a08080', '#8c6e70', {'metal': 0.85, 'rough': 0.28, 'wear': '#e0a898', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.3}), ('abc', '#c08070', '#aa6e60', {'metal': 0.9, 'rough': 0.24, 'wear': '#e8b8a8', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.3}), ('abg', '#6a5e62', '#5a5054', {'metal': 0.88, 'rough': 0.26, 'wear': '#b8a4a4', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.4}), ('abR', '#a83a38', '#92302f', {'metal': 0.7, 'rough': 0.3, 'wear': '#d88a80', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('abi', '#1c1012', '#160c0e', {'metal': 0.1, 'rough': 0.6, 'edge': 0.2, 'scratch': 0.2}), ('aba', '#a86a48', '#925a3c', {'metal': 0.4, 'rough': 0.4, 'edge': 0.3, 'scratch': 0.4, 'dirt': 0.4}), ('abb', '#23262a', '#1c1f22', {'metal': 0.4, 'rough': 0.4, 'wear': '#6a6c68', 'edge': 0.5}), ('abn', '#a8a28a', '#948e78', {'metal': 0.5, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.5, 'dirt': 0.4}), ('abw', '#5c4650', '#4a3842', {'metal': 0.4, 'rough': 0.36, 'wear': '#a88a98', 'edge': 0.5}), ('aby', '#26324a', '#1e283c', {'metal': 0.7, 'rough': 0.26, 'wear': '#7a88a8', 'edge': 0.7}), ('abj', '#101c30', '#0c1626', {'metal': 0.2, 'rough': 0.1, 'edge': 0, 'scratch': 0, 'dirt': 0}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101700 + i, **k)
    paints(); energy('red', '#e0202a', 1.0); GLB_.clear()
    energy('cya', '#cc58ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('abx_frs_gls', '#a9e2f2', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Shroud', build_shroud), ('Pod', build_pod), ('Handguard', build_hand), ('Underrail', build_underrail), ('Toprail', build_toprail), ('Core', build_core), ('Receiver', build_receiver), ('Scope', build_scope), ('Magwell', build_well), ('Frame', build_frame), ('Trigger', build_trigger), ('Bolt', build_bolt), ('Stock', build_stock), ('Butt', build_butt), ('Mag', build_mag)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1046, 470, 0); pr('TRIG', 984, 412, 0); pr('FORE', 700, 442, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'ABBADON', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(986, 392, 0)), 'Mag': at3(*V3(1176, 490, 0)), 'Bolt': at3(*V3(1075, 303, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
