# REFINED WARBEAST cable pump shotgun (game id rwb, build id rwx). Traced through its solved photo camera, on Rare Grade/Refined Warbeast.jpg. Maker words and marks are our own.
# Moving: Pump, Trigger. Glow: GlowCyan (reticles); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'rwx_vp.py'\""))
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
    F += [tuple(range(n)), tuple((len(ST) - 1) * n + i for i in range(n))[::-1]]; o = mat(_mesh('pl', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return bevel(o, b, 1, 14) if b else o
def zsym(H): return [(y, z) for y, z in H] + [(-y, z) for y, z in H[::-1]]
def ycyl(x, z, y0, y1, r, m, c=.6, n=40): d = 1 if y1 > y0 else -1; return lathe3(at3(x, y0, z), at3(x, y1, z), [(0, 0), (0, r - c), (c / abs(y1 - y0), r), (1 - c / abs(y1 - y0), r), (1, r - c), (1, 0)], m, n)
def weave(L, r, m, dk):                                                                     # copper sleeve: two counter-wound sets of flat strands over a dark core
    C = smooth_([tuple(q) for q in L], 5); C = [at3(*(lambda q: (q[0], y, q[1]))(CAM.at_y(u, v, y))) for u, v, y in C]; k = (at3(1, 0, 0) - at3(0, 0, 0)).length; out = [mat(tube_path('wc', C[::2] + ([C[-1]] if len(C) % 2 == 0 else []), r * .84, dk, 10), dk)]; N = None; D = 0; fr = []
    for i, c in enumerate(C):
        a = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); N = (a.orthogonal() if N is None else N - a * N.dot(a)).normalized(); D += (c - C[i - 1]).length / k if i else 0; fr.append((c, N.copy(), a.cross(N), D))
    for sg in (1, -1):
        for h in range(5): ph = 2 * math.pi * h / 5; out.append(mat(tube_path('ws', [c + (n * math.cos(ph + sg * d * .42) + b * math.sin(ph + sg * d * .42)) * r * .84 * k for c, n, b, d in fr], r * .27, m, 3), m))
    q = join('wv', out); q2 = q.copy(); q2.data = q.data.copy(); bpy.context.collection.objects.link(q2); flipy(q2); bm = bmesh.new(); bm.from_mesh(q2.data); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(q2.data); bm.free(); return [q, q2]
def build_brake():                                                                          # octagon brake: side windows straight through, ports on the slanted flats
    G, D, K, A = M['stl'], M['gud'], M['blk'], M['stl2']; p = []; a = 18.3; t = a * math.tan(math.pi / 8); O8 = [(a, t), (t, a), (-t, a), (-a, t), (-a, -t), (-t, -a), (t, -a), (a, -t)]
    o = xprism(O8, 0, -65, G); o = cut(o, lx(0, 0, [(9, 0), (9, 14.4), (-2, 13.4), (-56, 13.2), (-56, 0)], M['drk'], 64)); o = cut(o, yprism([(-8.4, 1.6), (-8.4, -1.8), (-10.4, -4.4), (-12.6, -5.0), (-42.6, -5.0), (-45.4, -4.2), (-46.6, -1.8), (-46.6, 1.6), (-45.4, 4.4), (-42.6, 5.0), (-12.6, 5.0), (-10.4, 4.6)], -40, 40, D))
    for x in (-12, -26.5, -41):
        for s in (1, -1):
            for z in (1, -1):
                c = 1 / math.sqrt(2); d = Vector((0, s * c, z * c)); q = Vector((1, 0, 0)); w = Vector((0, -s * z * c, c)); P = [((abs(math.cos(k * math.pi / 12)) ** .55 * (1 if math.cos(k * math.pi / 12) > 0 else -1) * 4.2 + z * math.sin(k * math.pi / 12) * 1.1), math.sin(k * math.pi / 12) * 5.8) for k in range(24)]; V = []
                for h in (8, 26): V += [tuple(at3(x + z * u_ if 0 else x + u_, s * c * h - s * z * c * v_ * (z), z * c * h + c * v_ * 1.0 * (1 if 1 else 0)) if 0 else at3(x + u_, s * (c * h - c * v_), z * (c * h + c * v_))) for u_, v_ in P]
                F = [tuple(range(24)), tuple(range(47, 23, -1))] + [(i, 24 + i, 24 + (i + 1) % 24, (i + 1) % 24) for i in range(24)]; k_ = mat(_mesh('pt', V, F, D), D); bm = bmesh.new(); bm.from_mesh(k_.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(k_.data); bm.free(); o = cut(o, k_)
    for s in (1, -1):
        for z in (1, -1): o = cut(o, beam((-58, s * a, z * t), (-61, s * a, z * t), 6, 3, D))
    p.append(bevel(tidy(o), .8, 1, 25)); p.append(lx(0, 0, [(-55.5, 0), (-55.5, 13.6), (-57, 13.6), (-57, 0)], K, 48))
    p.append(lx(0, 0, [(-64.6, 8), (-64.6, 17.2), (-68, 17.6), (-69, 16.6), (-70, 16.6), (-71, 17.9), (-75.4, 17.9), (-76.4, 16.8), (-76.4, 8)], G, 96)); p.append(lx(0, 0, [(-76, 0), (-76, 15.6), (-104, 15.6), (-104, 0)], D, 96))
    return J('Brake', [q for q in p if q])
def build_shroud():                                                                         # faceted upper shroud with a raised rear hump
    B, BL, BD, G, D, K, W_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['whd']; p = []; f = lambda zf, zt, w=26, k=1: [(w, 3), (w, zf), (14.5 * k, zt - 2.4), (9 * k, zt)]
    o = ploft([(-71, [(20, 3), (21, 14), (16, 30), (7.5, 34.4)]), (-75, [(23.4, 3), (23.6, 16), (17.4, 30.2), (8.4, 35.2)]), (-84, f(18.4, 34.6)), (-291, f(18.4, 33.6)), (-299, f(18.6, 35.2)), (-317, f(25, 39.6)), (-323, f(27, 40)), (-441, f(26.4, 39.8)), (-447, [(24, 3), (24, 26), (13.5, 37.6), (8.4, 39.6)])], B, .9)
    o = cut(o, xprism([(-17.5, -4), (17.5, -4), (17.5, 14), (9.5, 26), (-9.5, 26), (-17.5, 14)], -60, -150, K)); o = cut(o, xprism([(-22.6, -4), (22.6, -4), (22.6, 17), (12, 29), (-12, 29), (-22.6, 17)], -149, -452, K))
    o = cut(o, yprism([(-370, -6), (-370, 3.6), (-374, 4.4), (-381, 8), (-404, 30.4), (-470, 30.4), (-470, -6)], -60, 60, D)); p.append(tidy(o)); T = tree(p[0])
    p.append(ploft([(-402, [(21, 22), (25, 26), (25, 30.2), (10, 30.6)]), (-446, [(21, 21), (24.6, 26), (24.6, 30.2), (10, 30.6)])], G, .9)); p.append(ploft([(-374, [(20, 5), (24.4, 5.4), (24.4, 7), (20, 8)]), (-400, [(20, 27), (24.4, 28), (24.4, 30), (20, 30.6)])], D, .6))
    for s in (1, -1):
        for L, w in (([(571, 213), (583, 230), (591, 249), (591, 286)], 1.3), ([(583, 229.6), (721, 225), (734, 208)], 1.2), ([(843, 190), (860, 219), (860, 273)], 1.2)):
            for a_, b_ in zip(L, L[1:]): addp(p, lnC(T, [a_, b_], s, K, w, .16, 5))
        for L in ([(294, 262), (583, 248.6)], [(592, 248), (750, 242.6)], [(752, 242.6), (798, 220.4)], [(800, 220.4), (944, 216)], [(272, 268), (258, 236)], [(735, 207), (784, 190.6)]): addp(p, lnC(T, L, s, BL, .55, .14, 6))
        for L in ([(576, 235), (580, 243)], [(593, 234.5), (597, 242.5)], [(577, 279.6), (585, 279.2)], [(597, 278.6), (605, 278.2)]): addp(p, lnC(T, L, s, K, 1.6, .16, 3))
        p.append(txs('RWB-31 // LOT-12', (755, 268), (852, 263.5), 26, s, W_, 13, 1)); drape(p[-1], T, s, .16)
        p.append(pl([(429, 294), (437, 284), (477, 282.6), (485, 292)], 26.1, .5, .3, D, s, .3))
        for u, v in ((320, 292), (560, 282), (660, 275), (880, 262)): sr2(p, u, v, T, s, 1.5)
    return J('Shroud', [q for q in p if q])
def build_chin():                                                                           # boat-shaped chin guard and the long lower rail that grows out of it
    B, BL, BD, G, D, K, W_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['whd']; p = []
    H = [(16, -60), (25, -39), (26, -30), (26, -15.2), (20, -14.6)]; o = ploft([(-56, H), (-214, H)], B, 0)
    o = cut(o, yprism([(-40, 0), (-64, 0), (-66, -15), (-72, -23), (-106, -61.5), (-106, -90), (-40, -90)], -60, 60, B)); o = cut(o, yprism([(-186.5, 0), (-189, -15.4), (-176, -39), (-160.5, -60.5), (-160, -90), (-240, -90), (-240, 0)], -60, 60, B)); o = cut(o, xprism([(-18, -8), (18, -8), (18, -26), (10, -34), (-10, -34), (-18, -26)], -40, -260, K)); o = bevel(tidy(o), 2.2, 1, 28); p.append(o); T = tree(o)
    for d, y, m in ((.5, 13.5, K), (1.4, 11.4, M['cag'])): sx, sz = .75 * d, .66 * d; p.append(yprism([(-75 + sx, -25 - sz), (-100 + sx, -54 - sz), (-103, -52), (-78, -23)], -y, y, m))
    r = ploft([(-190, [(17, -23), (23.6, -21), (24, -18), (24, -17), (18, -16)]), (-198, [(17, -24), (24.6, -22.6), (25.4, -14), (24, -10.6), (18, -10.4)]), (-440, [(17, -23), (24.6, -21.6), (25.4, -14.2), (24, -11), (18, -10.6)]), (-449, [(17, -20), (23, -19), (23.6, -14.4), (22, -11.6), (18, -11.2)])], B, .8); r = cut(r, xprism([(-15, -4), (15, -4), (15, -40), (-15, -40)], -100, -470, B)); p.append(r); TR = tree(r)
    for s in (1, -1):
        for L in ([(350, 353), (350, 373), (396, 424), (386, 460)],):
            for a_, b_ in zip(L, L[1:]): addp(p, lnC(T, [a_, b_], s, K, 1.3, .16, 4))
        addp(p, lnC(T, [(359, 371), (374, 386)], s, K, 1.8, .16, 3))
        for L in ([(327, 413), (505, 400.4)], [(300, 355), (394, 349)], [(449, 344), (530, 338.6)], [(293, 386), (325, 413), (343, 461)]):
            for a_, b_ in zip(L, L[1:]): addp(p, lnC(T, [a_, b_], s, BL, .6, .14, 5))
        p.append(pl([(394, 350), (448, 346), (442, 356), (402, 358.6)], 26.2, .5, .3, D, s, .3)); addp(p, lnC(TR, [(566, 322), (1000, 300)], s, BL, .5, .14, 8))
        for u, v in ((312, 372), (470, 380), (430, 440)): sr2(p, u, v, T, s, 1.6)
        for u, v in ((620, 334), (800, 322), (930, 313)): sr2(p, u, v, TR, s, 1.6)
    return J('Chin', [q for q in p if q])
def build_barrel():                                                                         # barrel, cable run, clamp blocks, magazine tube and its ported blue end
    B, BL, BD, G, D, K, H, A, CO, W_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['cop'], M['whd']; p = []
    p.append(lx(0, 0, [(-100, 0), (-100, 13), (-395, 13), (-395, 0)], D, 72)); p.append(lx(0, 8, [(-372, 0), (-372, 15), (-376, 17), (-425, 17), (-429, 15), (-429, 0)], G, 96)); p.append(lx(0, 4, [(-428, 0), (-428, 19.6), (-431, 21), (-446, 21), (-446, 0)], G, 96))
    p.append(xprism([(-15, -14), (15, -14), (15, 6), (-15, 6)], -100, -446, H)); p.append(lx(0, 1, [(-200, 0), (-200, 19), (-203, 20), (-206, 20), (-206, 0)], D, 64))
    for s in (1, -1):                                                                       # ribbed clamp block at the front of the cable run
        o = xprism([(s * 14, -14.4), (s * 26, -14.4), (s * 29.4, -11.6), (s * 29.4, .4), (s * 26, 3), (s * 14, 3)], -75, -134, G)
        for ua, ub in ((334.5, 345), (363.5, 374), (393, 403.5)): xa, xb = CAM.at_y(ua, 325, 29.4)[0], CAM.at_y(ub, 325, 29.4)[0]; o = cut(o, xprism([(s * 25.6, -20), (s * 40, -20), (s * 40, 10), (s * 25.6, 10)], xa, xb, D))
        p.append(bevel(o, 1.0, 1, 28)); q = ycyl(-133, -8 + 4, s * 20, s * 28.6, 3.4, K); p.append(q)
        q = band([(672, 284), (836, 275.4), (838, 305), (697, 313.6)], 22, 28.6, G, s); p.append(bevel(q, 1.3, 1, 28)); TQ = tree(p[-1]); [addp(p, lnC(TQ, L, s, m_, w, .2, 4)) for L, m_, w in (([(823, 284), (823, 304)], K, 2.0), ([(834, 280), (834, 303)], K, .8), ([(688, 287), (818, 280)], A, .5), ([(688, 288), (700, 311)], A, .5))]
    U1 = [(423, 326, 27), (440, 331, 27), (468, 332, 27), (492, 329, 27), (512, 317, 26.6), (532, 303, 26), (554, 296, 25.6), (600, 296, 25.6), (660, 293, 25.4), (720, 291, 24), (836, 286, 24), (880, 281, 25), (930, 276, 25), (958, 268, 24.6), (974, 254, 24), (978, 238, 23), (975, 226, 21)]; U2 = [(518, 334, 21), (530, 324, 24), (548, 313, 25.4), (572, 309, 25.6), (620, 310, 25.6), (680, 309, 25), (730, 306, 23), (836, 299, 23), (880, 296, 25), (940, 293, 25), (970, 285, 24.6), (990, 268, 24), (999, 248, 23), (997, 228, 21)]
    p += weave(U1, 2.6, CO, M['brs']); p += weave(U2, 2.6, CO, M['brs'])
    for s in (1, -1): p.append(one([(x, s * y, z) for x, y, z in smooth_([V3(*q) for q in ((424, 305, 25), (450, 306, 25), (478, 300, 25), (500, 292, 23))], 5)], 1.3, K, 8)); p.append(fit((470, 306, 21), (504, 301, 21), 4.6, [(0, 0), (0, .8), (.2, 1), (1, 1), (1, 0)], D, s, 28))
    # magazine tube
    zt = -38.5; p.append(lx(0, zt, [(-150, 0), (-150, 10.6), (-151, 11.4), (-350, 11.4), (-350, 0)], G, 80)); p.append(lx(0, zt + 14, [(-150, 0), (-150, 3.6), (-352, 3.6), (-352, 0)], D, 32))
    HT = lambda e: [(12 + e, -52 - e), (18 + e, -46 - e * .5), (18 + e, -31 + e * .5), (13 + e, -25 + e)]
    p.append(ploft([(-334, HT(-1)), (-336, HT(0)), (-396, HT(0)), (-398, HT(-1))], G, .8)); TG = tree(p[-1]); o = ploft([(-398.6, HT(-.8)), (-400, HT(.2)), (-440, HT(.2))], B, .8)
    for u in (951, 973, 994): P = [(x, z) for x, z in mx([(u - 7.8, 344), (u - 7, 340), (u - 4, 338), (u - .8, 339.6), (u + .6, 343), (u + 8.2, 369), (u + 8, 373), (u + 5, 375.6), (u + 1.8, 374), (u + .2, 370.6)], 18)]; o = cut(o, yprism(P, 14, 30, K)); o = cut(o, yprism(P, -30, -14, K))
    p.append(tidy(o)); p.append(xprism([(-9, -57), (9, -57), (11, -50), (-11, -50)], -350, -446, D))
    for i in range(10): p.append(beam((-356 - i * 9, 0, -57.6), (-361 - i * 9, 0, -57.6), 14, 1.6, D))
    for s in (1, -1): p.append(txs('REFINED', (883, 357), (915, 354.6), 18, s, W_, 8, 1)); p.append(txs('WARBEAST R-31', (883, 367), (925, 363.6), 18, s, W_, 8, 1)); addp(p, lnC(TG, [(862, 337), (930, 331)], s, A, .4, .12, 4))
    return J('Barrel', [q for q in p if q])
def build_receiver():                                                                       # grey collar, blue upper, grey lower, side box on the left
    B, BL, BD, G, D, K, H, A, W_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd']; p = []
    C_ = lambda e: [(15 - e, -59 + e), (24 - e, -48 + e * .5), (27.4 - e, -32), (28 - e, -19), (26.4 - e, -16), (26.6 - e, 1), (28 - e, 3), (22 - e, 17), (13 - e, 26 - e)]
    p.append(ploft([(-445, C_(4)), (-449, C_(.6)), (-452, C_(0)), (-470, C_(0)), (-473, C_(1.2))], G, .6)); TC = tree(p[-1]); p.append(ploft([(-442, C_(6)), (-446, C_(5))], K, 0))
    up = [(27.6, -22.6), (27.6, 11), (20, 18.6), (12, 24.6)]; o = ploft([(-455, [(25, -20), (26, 10.6), (19.6, 18), (12, 23.6)]), (-458, up), (-600, up), (-622, [(27.4, -22.6), (27.4, 9), (20, 17), (12, 22)]), (-640, [(27, -22.4), (27, 1), (20, 10), (11, 15)]), (-646, [(25.6, -21.6), (25.6, -3), (18, 6), (10, 11)])], B, 1.0)
    WN = mx([(1189, 255), (1276, 251), (1288, 260), (1289, 286), (1189, 291.4)], 27.6); EP = mx([(1084, 252), (1176, 246), (1187, 254), (1188, 276), (1084, 279)], 27.6)
    for Q in (WN, EP): o = cut(o, yprism(tri(Q), 19, 40, K))
    o = cut(o, yprism(tri(WN), -40, -19, K)); p.append(tidy(o)); T = tree(p[-1])
    p.append(xprism([(-24.9, -17), (24.9, -17), (24.9, 3), (-24.9, 3)], -574, -628, K)); p.append(lx(0, -5.4, [(-552, 0), (-552, 24.4), (-618, 24.4), (-618, 0)], D, 80)); p.append(lx(0, 1.5, [(-478, 0), (-478, 23), (-530, 23), (-531, 24.6), (-538, 24.6), (-539, 23), (-552, 23), (-552, 0)], H, 72))
    p.append(ploft([(-540, [(14, -56), (24, -49), (27.4, -36), (27.4, -23)]), (-622, [(14, -56), (24, -49), (27.4, -36), (27.4, -23)]), (-623, [(13, -55), (23, -48.4), (26.4, -36), (26.4, -23)])], G, .8)); TL = tree(p[-1]); p.append(ploft([(-622.6, [(13, -55.6), (23.6, -48.6), (27, -36), (27, -23)]), (-638, [(12, -55), (22, -47.6), (26, -36), (26, -22)]), (-652, [(12, -54), (20.6, -46.6), (24, -35), (24, -20)])], G, .8)); TE = tree(p[-1]); p.append(lx(0, -32, [(-646, 0), (-646, 19), (-660, 18), (-669, 15), (-669, 0)], D, 64))
    # silver port frame
    L = [V3(*q) for q in ((1080, 277, 27.6), (1080, 250.4, 27.6), (1100, 248.6, 27.6), (1172, 243.6, 27.6), (1182, 246, 27.6), (1187.6, 254, 27.6), (1188.6, 274, 27.6))]; p.append(one(L, 1.9, A, 10))
    # left side box with front wing and lid
    bx = [(26, -65), (31, -64.6), (37.4, -57.4), (38, -54), (38, -20), (31.4, -3.6), (26, -2.8)]; o = xprism(bx, -483, -559.5, B); o = cut(o, yprism([(-552, -80), (-566, -80), (-566, -50)], 10, 60, B)); p.append(bevel(o, 1.4, 1, 25)); TX = tree(p[-1])
    o = xprism([(24, -60), (32, -58), (38.6, -50), (38.6, 1), (36, 5.6), (24, 6.4)], -466.5, -484, B); p.append(bevel(o, 1.4, 1, 25)); TW = tree(p[-1]); p.append(bevel(xprism([(27, 4), (35.4, 4), (35.4, 14.4), (27, 14.4)], -468, -478, D), 1.4, 1, 28))
    for L, w in (([(1096, 291), (1106, 308), (1112, 308), (1101, 282)], 1.1), ([(1105, 281), (1118, 307), (1182, 302.6), (1168, 278)], 1.1), ([(1176, 278), (1187, 301.4), (1197, 300.6), (1184, 277)], 1.1), ([(1096, 355), (1108, 354), (1137, 334), (1138, 318)], 1.1), ([(1115, 340), (1134, 326)], 1.6), ([(1212, 316), (1206, 318), (1205, 332), (1210, 345)], 1.0)):
        for a_, b_ in zip(L, L[1:]): addp(p, lnC(TX, [a_, b_], 1, K, w, .16, 3))
    for L in ([(1100, 312), (1210, 304)], [(1131, 392), (1183, 388), (1191, 379)], [(1099, 312), (1099, 319), (1136, 316.6)]):
        for a_, b_ in zip(L, L[1:]): addp(p, lnC(TX, [a_, b_], 1, BL, .7, .14, 3))
    for L in ([(1093, 262), (1093, 310)], [(1081, 343), (1088, 368), (1099, 379)]):
        for a_, b_ in zip(L, L[1:]): addp(p, lnC(TW, [a_, b_], 1, BL, .7, .14, 3))
    cx, cy = 1161, 349                                                                      # own mark: hex cell with three leaf orbits
    for r in (8.0, 5.2):
        Q = [(cx + r * .86 * math.cos(k * math.pi / 3), cy + r * math.sin(k * math.pi / 3)) for k in range(7)]; [addp(p, lnC(TX, [a_, b_], 1, W_, .5, .16, 2)) for a_, b_ in zip(Q, Q[1:])]
    for k in range(3):
        g = k * math.pi / 3 + .52; Q = []
        for i in range(25): h = i * math.pi / 12; e, w = 33 * math.cos(h), 9.4 * math.sin(h) * (1 - .35 * math.cos(h) ** 2); Q.append((cx + .8 * (e * math.cos(g) - w * math.sin(g)), cy + e * math.sin(g) + w * math.cos(g)))
        [addp(p, lnC(TX, [a_, b_], 1, W_, .5, .16, 2)) for a_, b_ in zip(Q, Q[1:])]
    bolt(1105, 383, 37.6, 2.2, 1, p); sr2(p, 1206, 375, TX, 1, 1.8)
    # far side cover plate
    p.append(bevel(xprism([(-26, -60), (-30, -56), (-30.6, -50), (-30.6, -8), (-28, -4), (-26, -4)], -470, -556, B), 1.2, 1, 25)); TF = tree(p[-1])
    for L in ([(1100, 300), (1190, 295)], [(1100, 370), (1190, 365)], [(1130, 300), (1112, 368)], [(1150, 299), (1132, 367)]): addp(p, lnC(TF, L, -1, K, 1.2, .16, 5))
    p += [disc(u, v, 30.8, r_, .7 + h_, -1, m_, 24) for u, v in ((1090, 294), (1136, 291), (1090, 374), (1136, 370)) for r_, h_, m_ in ((2.4, 0, K), (1.8, .3, A))]; p.append(bevel(xprism([(-28, -50), (-32.4, -47), (-32.4, -17), (-28, -13)], -478, -546, BL if 0 else B), .9, 1, 28))
    for s in (1, -1):
        q = band([(1190, 257), (1223.6, 255.6), (1223.6, 288), (1190, 290)], 22, 26.4, G, s); p.append(bevel(q, .6, 1, 28)); p += [disc(1206, 272, 26.5, 5.4, 1, s, K, 40), disc(1206, 272, 28.2, 4.8, 2.6, s, A, 40)]; p.append(pl([(1203, 279), (1207, 265), (1209, 265.6), (1205, 279.6)], 28.25, .3, .02, K, s, .1))
        for i in range(5): p.append(txs(('BREACH LOAD', 'CLASS NINE TWO', 'KEEP DRY', 'NO STEP', 'UNIT 31')[i], (1231, 262 + i * 5), (1231 + (24, 28, 20, 18, 16)[i], 261 + i * 5), 25, s, W_, 4, 1))
        for L in ([(1191, 239), (1270, 235), (1284, 246)], [(1191, 239), (1191, 254)]):
            for a_, b_ in zip(L, L[1:]): addp(p, lnC(T, [a_, b_], s, K, 1.0, .16, 4))
        addp(p, lnC(T, [(1222, 302), (1316, 296)], s, BL, .7, .14, 5)); addp(p, lnC(T, [(1046, 226), (1100, 226), (1140, 236)], s, BL, .5, .14, 5)) if s < 0 else None
        for v0 in (317.5, 325, 332.5): addp(p, lnC(TL, [(1217, v0 + 1.6), (1283, v0 - 2.4)], s, K, 2.4, .16, 4))
        for i in range(5): p.append(txs(('PROOF 8', 'LOT TWELVE', 'RWB SERIES', 'HANDLE WITH CARE', 'MADE LOUD')[i], (1298, 315 + i * 3.6), (1298 + (15, 18, 20, 24, 22)[i], 314 + i * 3.4), 26, s, W_, 3.2, 1)); drape(p[-1], TE, s, .16)
        for i in range(4): p.append(txs(('CHAMBER 12', 'FULL LOAD ONLY', 'CHECK SEAL', 'RWB-31')[i], (1022, 338 + i * 4.4), (1022 + (18, 26, 22, 16)[i], 337.4 + i * 4.4), 27, s, W_, 3.4, 1)); drape(p[-1], TC, s, .16)
        q = band([(1046, 288), (1055, 287.4), (1055, 324), (1046, 325)], 20, 27.6, K, s); p.append(q)
        for u, v in ((1300, 262), (1244, 243), (1306, 340)): sr2(p, u, v, T if v < 300 else TE, s, 1.8)
    # top rail
    o = xprism([(-11, 22), (11, 22), (13, 26), (13, 28.4), (-13, 28.4), (-13, 26)], -452, -600, D)
    for i in range(14): o = cut(o, beam((-458 - i * 10, 0, 29), (-463 - i * 10, 0, 29), 40, 3.4, K))
    p.append(tidy(o)); return J('Receiver', [q for q in p if q])
def build_optic():                                                                          # open holographic sight with a side battery bay, cross tube and rear lever
    B, BL, BD, G, D, K, H, A, W_, C = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd'], M['cya']; p = []
    S8 = [(24.4, 29.4), (24.4, 76), (21, 82.6), (14.5, 86.6)]; o = xprism(zsym(S8), -470, -570, B)
    o = cut(o, xprism(zsym([(20.6, 51), (21.2, 53), (21.2, 74), (18, 79.6), (13, 82.8)]), -460, -580, K)); PR = [(-430, 100), (-500.5, 100), (-500.5, 86.7), (-498, 78), (-485, 49), (-485, 20), (-430, 20)]; PB = [(-535, 100), (-535, 86.6), (-540, 80), (-543.5, 67), (-554, 57.4), (-555, 29), (-555, 10), (-600, 10), (-600, 100)]
    for Q in (PR, PB): o = cut(o, yprism(Q, -60, 60, B))
    o = cut(o, yprism(mx([(1083, 171), (1122, 169.4), (1131, 182), (1140, 202), (1060, 210), (1060, 176)], 24.4), 16, 40, D)); o = cut(o, yprism(mx([(1083, 171), (1122, 169.4), (1131, 182), (1140, 202), (1060, 210), (1060, 176)], 24.4), -40, -16, D)); p.append(bevel(tidy(o), .9, 1, 28)); T = tree(p[-1])
    p.append(xprism([(-17, 29), (17, 29), (17, 50), (-17, 50)], -487, -550, D)); p.append(bevel(xprism([(-20.4, 49), (20.4, 49), (20.4, 52), (-20.4, 52)], -492, -546, D), .5, 1, 28))
    # dark inner bezel and blue frame light, clear pane
    F = lambda e: zsym([(20.4 - e, 52.6 + e), (20.8 - e, 73.6 - e * .4), (17.6 - e * .8, 79 - e * .8), (12.6 - e * .6, 82.2 - e)]); o = xprism(F(0), -506, -511, K); o = cut(o, xprism(F(2.6), -496, -520, K)); p.append(o)
    Q = F(3.0); xg = -505.8
    for a_, b_ in zip(Q, Q[1:] + Q[:1]): GLW.append(one([(xg, *a_), (xg, *b_)], .6, C, 6))
    GPN.append(xprism(F(2.8), -508, -508.8, M['lens'])); zc = 67.9; xr = -507.4
    ring_ = [(6.4 * math.cos(k * math.pi / 24), zc + 6.4 * math.sin(k * math.pi / 24)) for k in range(49)]
    for k in range(48):
        if k % 12 not in (0, 11): GLW.append(one([(xr, *ring_[k]), (xr, *ring_[k + 1])], .3, C, 5))
    for a_, b_ in (((-11, zc + .8), (-6, zc + .8)), ((-11, zc - .8), (-6, zc - .8)), ((11, zc + .8), (6, zc + .8)), ((11, zc - .8), (6, zc - .8)), ((0, zc + 6), (0, zc + 10)), ((0, zc - 6), (0, zc - 12)), ((-2, zc - 9), (2, zc - 9))): GLW.append(one([(xr, *a_), (xr, *b_)], .3, C, 5))
    GLW.append(lx(0, zc, [(xr + .2, 0), (xr + .2, .5), (xr - .2, .5), (xr - .2, 0)], C, 12)); OPX['x'] = xr; OPX['c'] = (0, zc); print('OPTIC', xr, zc)
    for s in (1, -1):
        q = band([(1107, 172), (1122, 171.4), (1127, 182), (1084, 184)], 14, 23.4, B, s) if 0 else band([(1085, 172), (1122, 170.6), (1124, 181.6), (1086, 183.4)], 14, 23.6, B, s); p.append(bevel(q, .5, 1, 28)); q = band([(1065, 189), (1080, 188), (1085, 184), (1097, 183.6), (1097, 205), (1068, 206)], 12, 24.8, B, s); p.append(bevel(q, .8, 1, 28)); q = band([(1102, 188), (1119, 187), (1119, 204), (1102, 205)], 10, 19, A, s); p.append(bevel(q, 1.4, 2, 28)); q = band([(1122, 186), (1131, 185), (1138, 204), (1122, 205)], 10, 21, D, s); p.append(q)
        # battery bay
        q = band([(1151, 146), (1155, 142), (1173, 141.4), (1178, 147), (1178, 172), (1172, 178.6), (1151, 179)], 20, 24.9, K, s); p.append(q); q = band([(1154, 147), (1172, 145), (1174.6, 170), (1171, 175.6), (1154, 176)], 20, 25.2, D, s); p.append(q); p += [disc(1161.4, 161.4, 25.3, 3.7, .8, s, K, 36), disc(1161.4, 161.4, 26.4, 3.2, 1.6, s, A, 36)]; p.append(pl([(1162.6, 153), (1164, 153), (1164, 170), (1162.6, 170)], 26.45, .3, .02, K, s, .1))
        for u, v, r in ((1090.6, 176, 1.8), (1144, 173, 1.8), (1087, 194.6, 2.3), (1158.6, 192.4, 2.3)): bolt(u, v, 24.8 if u < 1140 else 24.4, r, s, p)
        for L in ([(1109, 104.4), (1134, 104.2)], [(1139, 104), (1155, 104), (1154.6, 116)], [(1109, 104.4), (1106, 122)], [(1101, 132), (1101, 146.6), (1115, 146)], [(1096, 152.4), (1114, 151.6)], [(1123, 152), (1142, 127)]):
            for a_, b_ in zip(L, L[1:]): q = lnC(T, [a_, b_], s, W_, .42, .14, 4); addp(p, q)
        addp(p, lnC(T, [(1142, 126.4), (1166, 125.6)], s, BD, .7, .14, 4)); addp(p, lnC(T, [(1101, 97), (1083, 160)], s, BL, .6, .14, 5))
        # rear lever clamp
        q = band([(1202, 173), (1217, 172), (1219, 218), (1204, 219)], 8, 25.6, B, s); p.append(bevel(q, .8, 1, 28)); p += [disc(1231, 201, 25, 8.2, 3, s, D, 48), disc(1231, 201, 27.6, 7.6, 4.4, s, A, 48)]; p.append(pl([(1223, 191.6), (1225.6, 189.6), (1240, 205), (1238, 208)], 27.7, .4, .02, K, s, .1))
    p.append(bevel(xprism([(-20, 22), (20, 22), (22.4, 25.4), (22.4, 28), (19, 30), (-19, 30), (-22.4, 28), (-22.4, 25.4)], -482, -556, D), .8, 1, 28))
    p.append(ploft([(-550, [(18, 24), (20, 28), (20, 38), (14, 42)]), (-584, [(18, 24), (20, 28), (20, 41), (14, 44.6)]), (-604, [(18, 22), (20.6, 26), (20.6, 39), (14, 42.4)]), (-611, [(18, 21), (20, 23), (20, 33), (14, 36)])], B, 1.0)); p.append(ploft([(-597, [(15, 21), (22, 23), (22, 33), (15, 36)]), (-622, [(15, 21), (22, 23), (22, 32.6), (15, 35.4)]), (-626, [(14, 22.4), (20, 24), (20, 31), (14, 33)])], B, 1.2))
    # cross tube
    p.append(lathe3(at3(-466, -5, 42), at3(-466, 24, 42), [(0, 0), (0, 9.6), (.03, 11), (.97, 11), (1, 9.6), (1, 0)], D, 48)); p.append(xprism([(-4, 33), (23.4, 33), (23.4, 52.4), (-4, 52.4)], -467, -489, D)); p.append(xprism([(-18, 27), (18, 27), (16, 36), (-16, 36)], -458, -488, D))
    p.append(lathe3(at3(-466, 23.6, 42), at3(-466, 25, 42), [(0, 0), (0, 10.4), (.5, 10.4), (1, 9.6), (1, 0)], G, 48))
    return J('Optic', [q for q in p if q])
def build_pump():                                                                           # rubber pump grip with hand stop, side block and finger scallops
    D, K, G, A, R1, R2 = M['gud'], M['blk'], M['gry'], M['stl2'], M['rbn'], M['rbk']; p = []
    P = [(564, 426), (565, 470), (570, 506), (581, 524), (593, 523), (600, 509), (607, 497), (620, 487), (640, 481), (652, 482), (664, 484.6), (682, 483), (694, 477), (704, 475), (716, 479), (730, 480), (746, 478), (757, 472), (770, 472), (784, 475.4), (802, 472), (816, 466), (834, 464), (850, 468), (862, 481), (870, 492), (878, 497), (888, 494), (898, 482), (905, 464), (910, 440), (912, 412), (904, 399), (888, 386), (852, 350), (836, 340), (620, 352), (596, 374), (572, 382), (568, 400)]
    q = plate(P, 20, 20, -1, R1, 0); bevel(q[0], 7, 5, 30); o = q[0]
    for pt in ((676, 478), (742, 474), (800, 466)): a_ = V3(pt[0] + 6, pt[1] - 46, 20); b_ = V3(pt[0], pt[1] + 8, 20); [None for _ in ()]
    p += q; T = tree(o); PN = [(720, 384), (724, 379), (740, 377.6), (832, 371), (842, 373), (884, 422), (887, 432), (886, 456), (882, 474), (877, 483), (871, 484), (862, 474), (852, 463), (836, 459), (816, 461), (802, 467), (786, 471), (768, 468), (756, 469), (740, 475), (720, 474), (704, 471), (690, 477), (668, 480), (640, 476), (618, 484), (624, 464), (646, 432), (654, 428), (704, 423), (714, 416), (718, 402)]
    q = plate(PN, 21.4, 21.4, -1, R2, 0); bevel(q[0], 5.2, 4, 30); p += q; TP = tree(q[0])
    for s in (1, -1):
        for a_, b_ in zip(PN, PN[1:] + PN[:1]): addp(p, lnC(T, [a_, b_], s, K, 1.5, .5, 5)) if 0 else None
        for u in (690, 750, 808):                                                          # finger scallops: raised lozenges with a dark lee side
            q = band([(u, 434 - (u - 690) * .16), (u + 18, 432.6 - (u - 690) * .16), (u + 22, 446 - (u - 690) * .16), (u + 12, 470 - (u - 690) * .1), (u - 4, 474 - (u - 690) * .1), (u - 1, 452 - (u - 690) * .14)], 18, 23.8, M['bdn'], s); p.append(bevel(q, 1.8, 2, 28)); addp(p, lnC(TP, [(u - 3, 436 - (u - 690) * .16), (u - 5, 452 - (u - 690) * .14), (u - 10, 472 - (u - 690) * .1)], s, M['drk'], 3.4, .25, 4))
        # side module in its pocket
        q = band([(574, 383.4), (700, 376), (710, 382), (711, 402), (700, 412), (576, 420.6)], 16, 20.6, K, s); p.append(q)
        q = band([(572, 392), (580, 388), (620, 385), (624, 392), (624, 412), (616, 415), (580, 419), (573, 415)], 18, 25, G, s); p.append(bevel(q, 1.2, 1, 28)); q = band([(627, 386), (640, 385), (641, 411), (628, 413)], 18, 23.4, D, s); p.append(bevel(q, .6, 1, 28)); q = band([(652, 384), (694, 381.4), (698, 386), (698, 402), (692, 406), (652, 410)], 18, 25, G, s); p.append(bevel(q, 1.2, 1, 28)); q = band([(669, 387), (694, 385.4), (694, 402), (669, 404)], 20, 25.6, A, s); p.append(bevel(q, .5, 1, 28))
        for v in (391, 395, 399): p.append(pl([(671, v), (690, v - 1.2), (690, v + .4), (671, v + 1.6)], 25.65, .3, .05, K, s, .1))
        p.append(pl([(587, 413), (601, 411.4), (601, 413.4), (587, 415)], 25.05, .3, .05, A, s, .1)); q = band([(635, 357), (664, 354), (670, 362), (670, 374), (641, 377)], 14, 20.8, R2, s); p.append(bevel(q, 1, 1, 28)); addp(p, lnC(T, [(610, 366), (636, 364)], s, K, .8, .14, 4)); addp(p, lnC(T, [(672, 364), (830, 354)], s, K, .8, .14, 4))
    # front latch in the hand stop
    xf = V3(570, 450, 20)[0]; p.append(bevel(xprism([(-12, -82), (12, -82), (13, -70), (12, -50), (-12, -50), (-13, -70)], xf + 1.6, xf - 9, K), 1.2, 1, 28)); p.append(bevel(xprism([(-8, -80), (8, -80), (9.6, -67), (-9.6, -67)], xf + 3.6, xf - 4, D), .8, 1, 28)); p.append(xprism([(-5, -76), (5, -76), (5, -70.6), (-5, -70.6)], xf + 3.9, xf, K)); p.append(bevel(xprism([(-6, -65), (6, -65), (7, -53), (-7, -53)], xf + 3.4, xf - 4, G), .8, 1, 28)); [p.append(bevel(xprism([(s * 5.4, -64), (s * 9.6, -64), (s * 9.6, -53), (s * 5.4, -53)], xf + 4.6, xf - 4, D), .7, 1, 28)) for s in (1, -1)]
    q = plate([(886, 392), (904, 402), (912, 414), (910, 434), (902, 456), (896, 470)], 13, 13, -1, D, 1.6); p += q
    return J('Pump', [q for q in p if q])
def build_grip():                                                                           # pistol grip in a grey frame, trigger bow
    B, BL, BD, G, D, K, A, R1, R2 = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['stl2'], M['rbn'], M['rbk']; p = []
    P = [(1226, 372), (1294, 364), (1293, 374), (1291, 390), (1291, 406), (1298, 424), (1309, 436), (1351, 526), (1352, 535), (1345, 545), (1306, 578), (1294, 587.5), (1282, 587), (1279, 580), (1277, 569), (1290, 554), (1258, 441), (1240, 436), (1232, 424), (1230, 418), (1236, 396)]
    q = plate(P, 13.6, 13.6, -1, G, 0); bevel(q[0], 3.4, 2, 40); p += q; T = tree(q[0]); p += plate([(1220, 368), (1296, 361), (1292, 371), (1226, 379)], 14.6, 14.6, -1, D, 1.0)
    RB_ = [(1248, 416), (1267, 412.6), (1280, 421), (1307, 492), (1322, 496), (1335, 521), (1332, 536), (1308, 561), (1302, 558), (1291, 557), (1261, 443), (1240, 438), (1234, 432), (1240, 426)]; q = plate(RB_, 15.6, 15.6, -1, R1, 0); bevel(q[0], 4.2, 3, 40); p += q; TR = tree(q[0])
    for s in (1, -1):
        hexes(p, [(1256, 424), (1272, 422), (1290, 456), (1320, 526), (1312, 550), (1294, 553), (1284, 530), (1268, 470)], TR, s, K, 2.6, 5.0, .34)
        for i in range(8): addp(p, lnC(TR, [(1263 + i * 3.5, 450 + i * 12.6), (1269 + i * 3.5, 448.4 + i * 12.6)], s, K, 1.1, .2, 3))
        for L in ([(1249, 416), (1267, 412), (1281, 421), (1308, 492), (1323, 495.6), (1336, 520)],):
            for a_, b_ in zip(L, L[1:]): addp(p, lnC(T, [a_, b_], s, K, 1.0, .16, 3))
        for L in ([(1311, 466), (1317, 456)], [(1320, 488), (1326, 478)]): addp(p, lnC(T, L, s, K, 1.5, .16, 3))
        addp(p, lnC(T, [(1308, 563), (1329, 545), (1333, 550)], s, K, 1.2, .16, 3)); q = band([(1231, 381), (1236, 382), (1237, 394), (1233, 416), (1225, 419), (1229, 398)], 10, 14, D, s); p.append(bevel(q, .8, 1, 28))
    q = V3(1304, 426, 0); p.append(lathe3(at3(q[0] + 11, 0, q[2]), at3(q[0] - 4, 0, q[2] - 1), [(0, 0), (0, 7), (.6, 7), (.9, 5), (1, 0)], D, 32))
    BO = [(1137, 408), (1148, 430), (1166, 437), (1208, 431), (1214, 424), (1214, 419), (1172, 427), (1163, 425), (1155, 408), (1156, 398), (1128, 400)]; q = plate(BO, 7.4, 7.4, -1, D, 0); bevel(q[0], 1.8, 2, 35); p += q
    p += plate([(1200, 398), (1230, 380), (1230, 418), (1212, 426), (1206, 420)], 7, 7, -1, K, .8); return J('Grip', [q for q in p if q])
def build_trigger():
    D, A = M['gud'], M['stl2']; p = plate([(1190, 398), (1204, 396), (1202, 412), (1197, 420), (1188, 420), (1190, 410)], 3.6, 3.6, -1, D, 1.0); T = tree(p[0]); [addp(p, lnC(T, [(1199, 401), (1198, 412), (1195, 418)], s, A, .4, .1, 3)) for s in (1, -1)]; return J('Trigger', [q for q in p if q])
def build_stock():                                                                          # collapsible stock: blue spine, padded cheek rest, grey strut, rubber butt
    B, BL, BD, G, D, K, H, A, R1, R2 = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['rbn'], M['rbk']; p = []
    p.append(lx(0, -4, [(-640, 0), (-640, 15), (-655, 16), (-700, 16), (-700, 0)], D, 64)); p.append(lx(0, -4, [(-690, 0), (-690, 8.6), (-800, 8.6), (-800, 0)], G, 56))
    # blue spine and its folded rear arm
    SP = lambda e: [(15 - e, .4), (17 - e, 3), (17.4 - e, 12), (13 - e, 19.6), (7 - e, 22.6 - e)]
    o = ploft([(-700, SP(0)), (-776, SP(0)), (-788, SP(1.2)), (-797, [(14, .4), (15, 3), (15, 9), (10, 15), (6, 17)])], B, 1.0); o = cut(o, xprism([(-12.6, -10), (12.6, -10), (12.6, 6), (-12.6, 6)], -640, -760, K)); p.append(o); T = tree(o)
    AR = [(1470, 238), (1478, 235), (1500, 214), (1504, 226), (1519, 256), (1530, 274), (1528, 290), (1518, 299), (1504, 292)]
    for s in (1, -1):
        q = band(AR, 11, 17.4, B, s); p.append(bevel(q, 1.4, 1, 28)); TA = tree(p[-1]); addp(p, lnC(TA, [(1475, 238), (1504, 284)], s, BL, .8, .14, 4)); p += [disc(1520, 280, 17.6, 7.4, 3, s, B, 48), disc(1520, 280, 18.4, 6.4, 1.0, s, BL, 48), disc(1521, 281, 18.8, 3.0, 1.0, s, A, 32)]
        addp(p, lnC(T, [(1406, 237.6), (1450, 236)], s, BL, .5, .14, 4)); addp(p, lnC(T, [(1430, 225), (1466, 223)], s, BD, .5, .14, 4))
        sr2(p, 1481, 222, T, s, 1.5); p += [disc(u, v, 17.5, 1.3, .6, s, K, 20) for u, v in ((1497, 236), (1504, 250))]
        # clamp strap down to the lower tube
        q = band([(1373, 262), (1396, 260), (1391, 283), (1382, 320), (1376, 338), (1360, 343), (1348, 342), (1360, 330)], 12, 17.6, B, s); p.append(bevel(q, 1.2, 1, 28)); addp(p, lnC(tree(p[-1]), [(1375, 265), (1361, 332)], s, BL, .5, .14, 4))
        # grey sling plate
        o_ = band([(1331, 266), (1360, 265), (1356, 288), (1350, 293), (1323, 294)], 12, 16.4, G, s); o_ = cut(o_, yprism(mx([(1334, 273), (1350, 271.6), (1348, 283), (1331, 284)], 16.4), s * 14.6 if s > 0 else -40, 40 if s > 0 else -14.6, K)); p.append(bevel(o_, .7, 1, 28))
    p.append(xprism([(-13, -46), (13, -46), (15, -40), (-15, -40)], -676, -696, D)); p.append(lx(0, -30, [(-650, 0), (-650, 12), (-702, 12), (-702, 0)], K, 48))
    # cheek pad
    CP = lambda e: [(15 - e, -6.4), (18.6 - e, -5), (18.8 - e, 10), (14.6 - e, 20.4), (8 - e, 25.4 - e)]
    o = ploft([(-640, CP(.4)), (-700, CP(0)), (-708, CP(1.2)), (-713, [(13, -5), (15.6, -3), (15.6, 8), (11, 15), (6, 18)])], R2, 1.4); o = cut(o, yprism([(-600, -20), (-600, 40), (-626, 40), (-641, 24), (-664, 9), (-668, -20)], -50, 50, R2)); o = cut(o, xprism([(-13, -20), (13, -20), (13, 6), (8, 12), (-8, 12), (-13, 6)], -600, -720, K)); p.append(tidy(o)); TC = tree(p[-1])
    for s in (1, -1): bolt(1334, 252, 18.7, 2.0, s, p); bolt(1388.6, 250.6, 18.5, 2.0, s, p); addp(p, lnC(TC, [(1327, 233), (1396, 230)], s, R1, .8, .14, 6)); addp(p, lnC(TC, [(1375, 201), (1383, 230)], s, K, .8, .14, 4))
    # grey lower strut
    LS = [(1380, 296), (1398, 276), (1446, 274), (1478, 272), (1500, 288), (1516, 300), (1490, 306), (1478, 318), (1466, 334), (1432, 333), (1400, 334), (1374, 331)]; q = plate(LS, 13, 13, -1, G, 0); bevel(q[0], 4.2, 3, 40); p += q; TS = tree(q[0]); p.append(xprism([(-8, -26), (8, -26), (8, -14), (-8, -14)], -716, -766, D))
    FR = [(1431, 332), (1466, 330), (1484, 308), (1522, 304), (1534, 312), (1534, 420), (1520, 422), (1512, 421), (1472, 370), (1470, 348), (1462, 346)]; HL = [(1474, 333), (1485, 316), (1529, 313), (1528, 385), (1517, 393), (1494, 366)]; q = plate(FR, 10.6, 10.6, -1, G, 1.4, holes_=(HL,)); p += q; TF = tree(q[0])
    p += plate([(1471, 347), (1475, 346), (1477, 364), (1520, 420), (1513, 421), (1472, 370)], 11.6, 11.6, -1, G, 1.4)
    for s in (1, -1):
        q = band([(1477, 352), (1480, 352), (1488, 376), (1492, 377), (1494, 392), (1508, 416), (1505, 416), (1478, 366)], 8, 10.9, D, s); p.append(q); addp(p, lnC(TF, [(1470, 350), (1485, 376)], s, A, .6, .14, 3)); addp(p, lnC(TF, [(1494, 394), (1506, 418)], s, A, .6, .14, 3)); addp(p, lnC(TS, [(1448, 276), (1448, 330)], s, D, .7, .14, 4)); addp(p, lnC(TS, [(1412, 280), (1412, 330)], s, D, 1.6, .14, 4)); addp(p, lnC(TS, [(1402, 324), (1462, 322)], s, A, .5, .14, 4))
        for u, v in ((1430, 300), (1470, 296), (1522, 330), (1522, 400)): sr2(p, u, v, TS if v < 310 else TF, s, 1.6)
    p.append(xprism([(-8, -80), (8, -80), (8, -42), (-8, -42)], -799, -802, K) if 0 else None)
    # rubber butt with ribs down the back
    BU = [(1504, 214), (1526, 212), (1542, 214), (1554, 219), (1564, 230), (1569, 242), (1569.6, 256), (1564, 290), (1559, 304), (1556, 346), (1554, 392), (1546, 412), (1537, 422), (1508, 423), (1536, 416), (1538, 340), (1536, 314), (1524, 302), (1530, 288), (1531, 272), (1520, 258), (1520, 236)]; q = plate(BU, 15, 15, -1, R1, 0); bevel(q[0], 5, 3, 40); p += q; TB = tree(q[0]); p += plate([(1520, 421), (1533, 414), (1535, 330), (1531, 309), (1522, 301), (1530, 300), (1541, 316), (1542, 410), (1534, 422)], 13, 13, -1, K, 1.2)
    for i in range(11): q = V3(1559 - i * .45, 302 + i * 9, 15); p.append(bevel(yprism([(q[0] - 1.2, q[2] + 1.5), (q[0] + 4, q[2] + 1.5), (q[0] + 4, q[2] - 1.5), (q[0] - 1.2, q[2] - 1.5)], -11, 11, R1), .5, 1, 28))
    for s in (1, -1): addp(p, lnC(TB, [(1540, 300), (1541, 408)], s, K, 1.0, .16, 5)); addp(p, lnC(TB, [(1520, 214), (1521, 240)], s, K, .7, .16, 3))
    return J('Stock', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('rwx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#5e7482', '#546976', {'metal': 0.1, 'rough': 0.52, 'wear': '#d3dadd', 'patch': 0.12, 'pits': 0.05, 'scratch': 0.6, 'dirt': 0.5, 'edge': 1.5}), ('bll', '#c3cacd', '#b2babd', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100800 + i, **k)
    energy('cya', '#8ff0ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('rwx_frs_gls', '#7fe6e6', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Shroud', build_shroud), ('Chin', build_chin), ('Barrel', build_barrel), ('Receiver', build_receiver), ('Optic', build_optic), ('Pump', build_pump), ('Grip', build_grip), ('Trigger', build_trigger), ('Stock', build_stock)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1262, 470, 0); pr('TRIG', 1196, 410, 0); pr('FORE', 750, 450, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'REFINED WARBEAST', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(1198, 398, 0)), 'Pump': at3(*V3(720, 420, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
