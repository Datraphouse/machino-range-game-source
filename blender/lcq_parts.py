# LUCIFER arc-core energy auto rifle (game id lcf, build id lcq). Traced through its solved photo camera, off its Legendary Grade photo. Marks and small print are our own.
# Moving: Trigger, Mag. Glow: GlowCyan (violet arcs), Glow2 (blue-white arcs).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'lcq_vp.py'\""))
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
_nrm00 = normals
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

SZ = 0.0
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
SZ = 0.0
SZ = 0.0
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

def cab(L, y, r, m, n=10): C = spl_(L, 5); return [one([(q[0], s * q[1], q[2]) for q in [V3(u, v, y) for u, v in C]], r, m, n) for s in (1, -1)]
def irid(n, cols, vec=(.12, .45, .88), nz=.10, sc=7, k=2.5):                                    # colour-shift lacquer: hue follows the way each facet leans, softened by noise
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); ab = N('ShaderNodeVectorMath'); ab.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Normal'], ab.inputs[0]); v = Vector(at3(*vec)) - Vector(at3(0, 0, 0)); v.normalize(); ab.inputs[1].default_value = tuple(v)
    vy = N('ShaderNodeVectorMath'); vy.operation = 'DOT_PRODUCT'; w = Vector(at3(0, 1, 0)) - Vector(at3(0, 0, 0)); w.normalize(); vy.inputs[1].default_value = tuple(w); nt.links.new(ge.outputs['Normal'], vy.inputs[0]); aa = N('ShaderNodeMath'); aa.operation = 'ABSOLUTE'; nt.links.new(vy.outputs['Value'], aa.inputs[0])
    zz = N('ShaderNodeVectorMath'); zz.operation = 'DOT_PRODUCT'; w = Vector(at3(0, 0, 1)) - Vector(at3(0, 0, 0)); w.normalize(); zz.inputs[1].default_value = tuple(w); nt.links.new(ge.outputs['Normal'], zz.inputs[0])
    a1 = N('ShaderNodeMath'); a1.operation = 'MULTIPLY_ADD'; nt.links.new(zz.outputs['Value'], a1.inputs[0]); a1.inputs[1].default_value = 1.0; a1.inputs[2].default_value = 0; no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = sc; no.inputs['Detail'].default_value = 3; nt.links.new(ge.outputs['Position'], no.inputs['Vector'])
    a2 = N('ShaderNodeMath'); a2.operation = 'MULTIPLY_ADD'; nt.links.new(no.outputs[0], a2.inputs[0]); a2.inputs[1].default_value = nz * 4; nt.links.new(a1.outputs[0], a2.inputs[2]); a3 = N('ShaderNodeMapRange'); a3.inputs['From Min'].default_value = -1 + nz * 2; a3.inputs['From Max'].default_value = 1 + nz * 2; nt.links.new(a2.outputs[0], a3.inputs['Value'])
    cr = N('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    while len(el) < len(cols): el.new(.5)
    for _ in (0, 1):
        for e, (p_, c) in zip(el, cols): e.position = p_; e.color = (*[((int(c[i:i + 2], 16) * .88 + 20) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    nt.links.new(a3.outputs[0], cr.inputs[0]); bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs[0], mu.inputs[0])
    if bc.links: nt.links.new(bc.links[0].from_socket, mu.inputs[1])
    else: mu.inputs[1].default_value = tuple(bc.default_value)[:3]
    s_ = N('ShaderNodeVectorMath'); s_.operation = 'SCALE'; s_.inputs['Scale'].default_value = k; nt.links.new(mu.outputs[0], s_.inputs[0]); nt.links.new(s_.outputs[0], bc); BAKE[m.name]['color'] = s_.outputs[0]
def weave(n, sc, a, b):                                                                       # twill carbon: fine two-tone cells over the baked tone
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (.785, 0, .785); ck = N('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = sc; ck.inputs[1].default_value = (a, a, a * 1.04, 1); ck.inputs[2].default_value = (b, b, b * 1.04, 1)
    nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], ck.inputs[0]); bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(bc.links[0].from_socket, mu.inputs[0]); nt.links.new(ck.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def blotch(n, col, sc=28, lo=.50, hi=.64, sx=1.0, det=8, sz=1.0):                                     # rust or grime bloom mixed over the worn base colour
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, 1, sz); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = sc; no.inputs['Detail'].default_value = det; no.inputs['Roughness'].default_value = .62
    nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = lo; mr.inputs['From Max'].default_value = hi; nt.links.new(no.outputs[0], mr.inputs['Value']); bc = pb_.inputs['Base Color']; c = [((int(col[i:i + 2], 16)) / 255) ** 2.2 for i in (1, 3, 5)]
    a = N('ShaderNodeVectorMath'); a.operation = 'SUBTRACT'; a.inputs[0].default_value = c; s_ = N('ShaderNodeVectorMath'); s_.operation = 'SCALE'; ad = N('ShaderNodeVectorMath'); ad.operation = 'ADD'
    if bc.links: src = bc.links[0].from_socket; nt.links.new(src, a.inputs[1]); nt.links.new(src, ad.inputs[0])
    else: a.inputs[1].default_value = ad.inputs[0].default_value = tuple(bc.default_value)[:3]
    nt.links.new(a.outputs[0], s_.inputs[0]); nt.links.new(mr.outputs[0], s_.inputs['Scale']); nt.links.new(s_.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], bc); BAKE[m.name]['color'] = ad.outputs[0]
def q2(u, v, y): a = V3(u, v, y); return (a[0], a[2])
xs_ = lambda u: -(u - 300.)
zs_ = lambda u, v: 320 - .011 * (u - 520) - v
sm = lambda L: [(xs_(u), zs_(u, v)) for u, v in L]                                            # turnaround sheet px -> mm (1 mm per px, sheet tilt removed)
sh_ = lambda L, dx=0, dz=0: [(u - dx, v - dz) for u, v in L]                                  # nudge in mm, as measured against the photo
def sb_(L, w, m, b=1.0, segs=1, r=0): return bevel(tidy(prof_(sm(rcq(L, r, 3) if r else L), -w, w, m)), b, segs, 24)
def sp_(L, y0, y1, m, b=.8, r=0): return [bevel(tidy(prof_(sm(rcq(L, r, 3) if r else L), s * y0, s * y1, m)), b, 1, 24) for s in (1, -1)]
def both(f): return [f(1), f(-1)]
def gl_(p, T, L, w=.4, m=None, n=4): ln(p, T, [tuple(q) for q in spl_(L, n)] if n else L, m or M['amk'], w, .1)
def scs(p, u, v, Y, r, m=None, rim=None):
    for s in (1, -1): p += [dsc(u, v, Y, r * 1.25, .5, s, rim or M['amk'], 20), dsc(u, v, Y, r, 1.0, s, m or M['ams'], 18), dsc(u, v, Y, r * .4, 1.15, s, M['amk'], 6)]
def rib_(L, w, y0, y1, m, b=.9):                                                              # strut plate: polyline in sheet px thickened to a constant width
    a, c = [], []
    for i, (u, v) in enumerate(L):
        p0, p1 = L[max(0, i - 1)], L[min(len(L) - 1, i + 1)]; d = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = (-(p1[1] - p0[1]) / d, (p1[0] - p0[0]) / d); w_ = w[i] if isinstance(w, (list, tuple)) else w; a.append((u + n[0] * w_ / 2, v + n[1] * w_ / 2)); c.append((u - n[0] * w_ / 2, v - n[1] * w_ / 2))
    return sp_(a + c[::-1], y0, y1, m, b)
def ell(hw, z0, z1, n=16, k=.72): zc, h = (z0 + z1) / 2, (z1 - z0) / 2; f = lambda t: math.copysign(abs(t) ** k, t); return [(hw * f(math.cos(2 * math.pi * i / n)), zc + h * f(math.sin(2 * math.pi * i / n))) for i in range(n)]
def eloft(ST, m, b=.8, n=16, k=.72):                                                          # soft squared tube through (x, half width, zbottom, ztop)
    vs = []; [vs.extend((x, y, z) for y, z in ell(hw, a, c, n, k)) for x, hw, a, c in ST]; N = len(ST); fs = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(N - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((N - 1) * n + j for j in range(n))]
    me = bpy.data.meshes.new('el'); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('el', me); bpy.context.collection.objects.link(o); import bmesh as bm_; b_ = bm_.new(); b_.from_mesh(me); bm_.ops.recalc_face_normals(b_, faces=b_.faces[:]); b_.to_mesh(me); b_.free(); bpy.context.view_layer.update(); return bevel(o, b, 1, 24) if b else o
def swoosh(p, T, L, w, m=None):                                                              # flat paint band laid on the surface along a photo line, tapered and slightly ragged, both flanks
    C = [tuple(q) for q in spl_(L, 6)]; n = len(C); R_ = random.Random(int(L[0][0] * 31 + L[-1][1])); W5 = (-1, -.5, 0, .5, 1); rows = []
    for i, (u, v) in enumerate(C):
        a, b = C[max(0, i - 1)], C[min(n - 1, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; tp = min(1, .25 + 3.2 * min(i, n - 1 - i) / n) * w * (1.7 if L[0][0] < 290 else 1.3); row = []
        for k in W5:
            j = k * tp * (1 + (R_.uniform(-.16, .16) if abs(k) == 1 else 0)); A_, B_ = Vector(V3(u + nx * j, v + ny * j, 70)), Vector(V3(u + nx * j, v + ny * j, 0)); h = T.ray_cast(A_, (B_ - A_).normalized()); row.append((h[0] + (h[1] if h[1].dot(A_ - B_) > 0 else -h[1]) * .15) if h[0] else None)
        rows.append(row)
    for s in (1, -1):
        vs, ix, fs = [], {}, []
        for i, r in enumerate(rows):
            for k, q in enumerate(r):
                if q: ix[i, k] = len(vs); vs.append((q.x, s * q.y, q.z))
        for i in range(n - 1):
            for k in range(4):
                K4 = [(i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1)]
                if all(q in ix for q in K4) and max((rows[x][y] - rows[i][k]).length for x, y in K4) < 9: g = [ix[q] for q in K4]; fs.append(g if s > 0 else g[::-1])
        if not fs: continue
        me = bpy.data.meshes.new('paint'); me.from_pydata(vs, [], fs); me.materials.append(m or M['amp']); o = bpy.data.objects.new('paint', me); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); nm = me.polygons[0].normal
        if (nm.y * s) < 0: me.flip_normals()
        p.append(tidy(o))
def knurlT(p, T, P, m, st=2.6, h=.7):                                                       # diamond checkering that follows the real surface: every pyramid is ray-cast from the photo camera
    V, F = [], []; us = [q[0] for q in P]; vs = [q[1] for q in P]; j = 0; v = min(vs)
    def hit(u, v):
        A_, B_ = Vector(V3(u, v, 70)), Vector(V3(u, v, 0)); q = T.ray_cast(A_, (B_ - A_).normalized()); return (q[0], q[1] if q[1].dot(A_ - B_) > 0 else -q[1]) if q[0] else None
    while v < max(vs):
        u = min(us) + (j % 2) * st * .5
        while u < max(us):
            if inpoly(P, u, v):
                r = st * .47; c = hit(u, v); K4 = [hit(a, b) for a, b in ((u - r, v), (u, v - r), (u + r, v), (u, v + r))]
                if c and all(K4) and max((q[0] - c[0]).length for q in K4) < r * 3: k = len(V); V += [tuple(q[0] - q[1] * .25) for q in K4]; V.append(tuple(c[0] + c[1] * h)); F += [(k, k + 1, k + 4), (k + 1, k + 2, k + 4), (k + 2, k + 3, k + 4), (k + 3, k, k + 4)]
            u += st
        v += st * .5; j += 1
    for s in (1, -1):
        if not V: break
        o = mat(_mesh('knl', [(x, s * y, z) for x, y, z in V], F, m), m); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(o.data); b.free()
        if (o.data.polygons[0].normal.y * s) < 0: o.data.flip_normals()
        p.append(o)
def JS(n, dx, dz, P):
    o = J(n, P)
    for q in (o if isinstance(o, (list, tuple)) else [o]): q.data.transform(q.matrix_world.inverted() @ __import__('mathutils').Matrix.Translation(tuple(at3(dx, 0, dz))) @ q.matrix_world)
    return o
def emb(p, T, c, r, m, w=.42, tilt=0.0, sq=1.0):                                              # own eight pointed star: paired blades with an open core
    q = lambda a, k: (c[0] + math.cos(a + tilt) * r * k * sq, c[1] - math.sin(a + tilt) * r * k)
    for i in range(8):
        a = math.pi / 2 + i * math.pi / 4; t = 1.0 if i % 4 == 0 else .92 if i % 2 else .66; ln(p, T, [q(a - .36, .36), q(a, t), q(a + .36, .36)], m, w, .1); ln(p, T, [q(a, .20), q(a, t * .78)], m, w * .7, .1)
M_=None
HV = dict(C0=(57,361,0),C1=(51,345,0),C2=(50,328,0),C3=(60,306,0),C4=(97,283,0),C5=(133,262,0),C6=(170,243,0),C7=(235,236,0),C8=(318,238,0),
 N0=(66,362,6),N1=(103,330,12),N2=(80,309,9),N3=(112,304,12),N4=(145,335,22.5),N5=(84,372,10.5),N6=(118,380,18.5),N7=(158,377,27),N8=(196,360,35.5),
 N9=(180,304,21),N10=(213,345,37),N11=(271,359,44),N12=(280,332,43),N13=(250,316,37),N14=(272,274,36),N15=(158,286,12),N16=(205,268,25),N17=(262,257,32),N18=(320,266,40),
 N19=(336,244,33),N20=(318,303,44),N21=(303,398,47),N22=(342,398,46),N23=(363,362,44),N24=(212,240,18),N25=(290,236,25),N26=(230,366,42),N27=(148,277,9),N28=(352,322,45),N29=(205,302,31),N30=(178,262,14))
def pq(L, y0, y1, m, H=(), b=.8):                                                             # photo-traced plate, one each flank
    out = []
    for s in (1, -1):
        o = prof_([q2(u, v, y1) for u, v in L], s * y0, s * y1, m)
        if H: o = cut(o, *[prof_([q2(u, v, y1) for u, v in h], -90, 90, M['amk']) for h in H])
        out.append(bevel(tidy(o), b, 1, 24))
    return out
import time as _tm
_J0 = J; _T0 = [_tm.time()]
def J(n, p): o = _J0(n, p); print('TIME', n, round(_tm.time() - _T0[0], 1)); _T0[0] = _tm.time(); return o
_join0 = join
def _sig(me): return (len(me.vertices), len(me.polygons), sum(p.use_smooth for p in me.polygons), sum(e.use_edge_sharp for e in me.edges), sorted((me.materials[k].name if k < len(me.materials) and me.materials[k] else '-', n) for k, n in _cn(p.material_index for p in me.polygons).items()), [round(sum(v.co[a] for v in me.vertices), 3) for a in (0, 1, 2)])
from collections import Counter as _cn
def join(name, objs):                                                                        # fast merge: one bmesh, material slots remapped, then a single batch removal (bpy.ops join costs ~90 ms per piece)
    objs = [o for o in objs if o]
    if len(objs) < 3: return _join0(name, objs)
    ck = None
    if name in ('Latch', 'Hood'): cp_ = [bpy.data.objects.new('ck', o.data.copy()) for o in objs]; [COL.objects.link(c) for c in cp_]; [setattr(c, 'matrix_world', o.matrix_world.copy()) for c, o in zip(cp_, objs)]; q_ = _join0('ckj', cp_); ck = _sig(q_.data); bpy.data.objects.remove(q_)
    a = objs[0]; inv = a.matrix_world.inverted(); bm = bmesh.new(); ms = []; seen = set()
    for o in objs:
        me = o.data; k = len(bm.faces); nv = len(bm.verts); bm.from_mesh(me); mp = {}
        for i, m in enumerate(me.materials):
            if m not in ms: ms.append(m)
            mp[i] = ms.index(m)
        bm.faces.ensure_lookup_table()
        for f in bm.faces[k:]: f.material_index = mp.get(f.material_index, 0)
        if o is not a and o.matrix_world != a.matrix_world: bm.verts.ensure_lookup_table(); bmesh.ops.transform(bm, matrix=inv @ o.matrix_world, verts=bm.verts[nv:])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in ms]; old = [o.data for o in objs]; a.data = me; bpy.data.batch_remove(objs[1:]); bpy.data.batch_remove([m for m in set(old) if m.users == 0]); a.name = name; me.name = name
    if ck: s_ = _sig(me); print('JOINCHECK', name, 'SAME' if s_ == ck else ('DIFF', s_, ck))
    return a
def wl(z, R=31.5): t = min(abs(z) * (.55 if z > 0 else 1), R * .985); return math.sqrt(R * R - t * t)
def wp(u, v, R=31.5):                                                                         # photo point on the body wall (round below, flatter above)
    y = R
    for _ in range(14): z = V3(u, v, y)[2]; y = .5 * y + .5 * wl(z, R)
    return Vector(V3(u, v, y))
def mesh_(n, V, F, m, b=0, flat=0):
    o = mat(_mesh(n, [tuple(at3(*q)) for q in V], F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o = bevel(o, b, 1, 14) if b else o; return fl(o) if flat else o
def skin(VD, FL, m, cen, th=3.0, b=.7):                                                       # faceted shell from named points (photo u, v, depth y or mm tuple), mirrored and welded on the centre line
    V, ix, F = [], {}, []
    for k, q in VD.items():
        P = Vector(q[1:]) if q[0] == 'm' else Vector(V3(*q))
        if abs(P.y) < .01: ix[k, 1] = ix[k, -1] = len(V); V.append(P)
        else: ix[k, 1] = len(V); V.append(P); ix[k, -1] = len(V); V.append(Vector((P.x, -P.y, P.z)))
    for f in FL:
        for s in (1, -1): g = [ix[k, s] for k in f]; F.append(g if s > 0 else g[::-1])
    N_ = [Vector((0, 0, 0)) for _ in V]; out = []
    for g in F:
        c = sum((V[i] for i in g), Vector((0, 0, 0))) / len(g); n = Vector((0, 0, 0))
        for i in range(len(g)): n += (V[g[i]] - c).cross(V[g[(i + 1) % len(g)]] - c)
        n.normalize(); g = list(g)
        if n.dot(c - Vector((cen[0], 0, cen[1]))) < 0: g = g[::-1]; n = -n
        out.append(g); [N_.__setitem__(i, N_[i] + n) for i in g]
    k = len(V); In = [v - n.normalized() * th if n.length else v for v, n in zip(V, N_)]; E = {}
    for g in out:
        for a, b_ in zip(g, g[1:] + g[:1]): E[a, b_] = 1
    side = [[b_, a, a + k, b_ + k] for a, b_ in E if (b_, a) not in E]; return mesh_('skin', V + In, out + [[i + k for i in g[::-1]] for g in out] + side, m, b, 1)
def feather(p, C, W, R, m, rim, crease=1):                                                    # wing feather: bowed blade wrapped on the body, bright rim, dark quill line, both flanks
    C = [tuple(q) for q in spl_(C, 4)]; n = len(C); K = (-1, -.62, 0, .62, 1); rows = []
    for i, (u, v) in enumerate(C):
        a, b = C[max(0, i - 1)], C[min(n - 1, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; t = i / (n - 1); w = W * (.72 + .28 * min(1, t / .4)) * (1 if t < .5 else max(.06, 1 - ((t - .5) / .5) ** 2.6) ** .5)
        rows.append([wp(u + nx * w * k, v + ny * w * k, R + 1.3 * (1 - k * k)) for k in K])
    for s in (1, -1):
        V = [(q.x, s * q.y, q.z) for r in rows for q in r]; k0 = len(V); V += [(q.x, s * (q.y - 2.2), q.z) for r in rows for q in r]; F = []
        for i in range(n - 1):
            for j in range(4): a, b, c, d = i * 5 + j, (i + 1) * 5 + j, (i + 1) * 5 + j + 1, i * 5 + j + 1; F += [(a, b, c, d), (d + k0, c + k0, b + k0, a + k0)]
            for j in (0, 4): a, b = i * 5 + j, (i + 1) * 5 + j; F.append((a, b, b + k0, a + k0))
        F += [tuple(range(5)) + tuple(range(k0 + 4, k0 - 1, -1)), tuple(range((n - 1) * 5, n * 5)) + tuple(range(k0 + n * 5 - 1, k0 + n * 5 - 6, -1))]; p.append(mesh_('fth', V, F, m))
        p.append(one([(q.x, s * (q.y + .1), q.z) for q in [r[0] for r in rows] + [r[4] for r in rows[::-1]]], .62, rim, 4))
        if crease: p.append(one([(q.x, s * (q.y + .02), q.z) for q in [r[2] for r in rows[2:int(n * .72)]]], .34, M['amk'], 4))
def swp(C, w, r0, r1, m, R=31.5):                                                             # radial cutter following a slanted slot round the tube
    Q = [wp(u, v, R) for u, v in spl_(C, 3)]; Q = [Vector((q.x, math.sqrt(max(4, R * R - q.z ** 2)), q.z)) for q in Q]; out = []
    for s in (1, -1):
        V, F = [], []; n = len(Q)
        for i, q in enumerate(Q):
            q = Vector((q.x, s * q.y, q.z)); a, b = Q[max(0, i - 1)], Q[min(n - 1, i + 1)]; t = Vector((b.x - a.x, s * (b.y - a.y), b.z - a.z)).normalized(); r = Vector((0, q.y, q.z)).normalized(); e = r.cross(t).normalized()
            V += [q + e * w / 2 + r * r0, q - e * w / 2 + r * r0, q - e * w / 2 + r * r1, q + e * w / 2 + r * r1]
        for i in range(n - 1): F += [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for j in range(4)]
        F += [(0, 1, 2, 3), tuple((n - 1) * 4 + j for j in range(4))]; out.append(mesh_('swp', V, F, m))
    return out
def curl(p, c, R, Y, m, r=1.0, turns=1.5, a0=0, d=1, S=(1, -1), k=.2, n=26):                   # filigree scroll in photo px on a wall
    L = [(c[0] + R * (1 - (1 - k) * i / n) * math.cos(a0 + d * turns * 2 * math.pi * i / n), c[1] + R * (1 - (1 - k) * i / n) * math.sin(a0 + d * turns * 2 * math.pi * i / n)) for i in range(n + 1)]
    for s in S: p.append(one([(q[0], s * Y, q[2]) for q in [V3(u, v, Y) for u, v in L]], r, m, 7)); q = V3(*c, Y); p.append(axl((q[0], s * (Y - 3), q[2]), (0, s, 0), [(0, 0), (0, r * 2.2), (3, r * 2), (3.9, r * 1.2), (4.1, 0)], m, 12))
def tooth(p, a, b, r, S=(1, -1), fl_=1.0, m=None):                                             # ivory fang: base and tip in mm
    a, b = Vector(a), Vector(b); d = b - a; L = d.length
    for s in S: p.append(axl((a.x, s * a.y, a.z), (d.x, s * d.y, d.z), [(0, 0), (0, r), (L * .3, r * .93), (L * .55, r * .72), (L * .8, r * .4), (L * .95, r * .14), (L, 0)], m or M['ama'], 12))
_axl0 = axl
def axl(c, d, L, m, n=40):                                                                    # lathe helper that also works along the bore (the plain one collapses there)
    return lx(c[1], c[2], [(c[0] + math.copysign(t, d[0]) if t >= 0 else c[0] - math.copysign(-t, d[0]), r) for t, r in L], m, n) if abs(d[0]) > .99 else _axl0(c, d, L, m, n)
def bx(x0, x1, y, z0, z1, m, b=.6): return bevel(tidy(prof_([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], -y, y, m)), b, 1, 24)
def oct_(ST, m, b=.8): return bevel(tidy(ploft(ST, m, 0)), b, 1, 24)
def nut(p, u, v, y, r, m, mi, S=(1, -1)):                                                     # dished cap screw with a hex socket
    c = V3(u, v, y)
    for s in S: p.append(axl((c[0], s * y, c[2]), (0, s, 0), [(-1, 0), (-1, r), (1.2, r), (1.9, r * .8), (1.3, r * .62), (1.3, 0)], m, 20)); p.append(axl((c[0], s * y, c[2]), (0, s, 0), [(1.2, 0), (1.2, r * .42), (1.6, r * .36), (.6, r * .3), (.6, 0)], mi, 6))
oc = lambda R: [(.383 * R, -.924 * R), (.924 * R, -.383 * R), (.924 * R, .383 * R), (.383 * R, .924 * R)]
def eng(p, T, LL, w=.55, k=5): [ln(p, T, [tuple(q) for q in spl_(L, 5)] if len(L) > 2 else L, M['aml'], w, .12, k) for L in LL]
def ringx(x, r, w, m, n=64): return lx(0, 0, [(x, r - .3), (x, r + .16), (x - w, r + .16), (x - w, r - .3), (x, r - .3)], m, n)
GTB = []; DC = 0                                                                          # drum glass; drum axis height
def hit_(T, u, v): A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); r = T.ray_cast(A_, (B_ - A_).normalized()); return r[0] if r[0] else Vector(V3(u, v, 27))
def slotf(T, L, n, d0=7, d1=9, m=None):                                                       # opening traced on a sloped facet, cut square to that facet on both flanks
    P = [hit_(T, u, v) for u, v in L]; n = Vector(n).normalized(); m = m or M['amk']
    return [hull3([(q.x + n.x * a, s * (q.y + n.y * a), q.z + n.z * a) for q in P for a in (d0, -d1)], m) for s in (1, -1)]
UP, DN, SD = (0, .707, .707), (0, .707, -.707), (0, 1, 0)
el = lambda u, v, a, b, t=0, n=12: [(u + a * math.cos(q) * math.cos(t) - b * math.sin(q) * math.sin(t), v + a * math.cos(q) * math.sin(t) + b * math.sin(q) * math.cos(t)) for q in [2 * math.pi * i / n for i in range(n)]]
def glo(T, L, n, d, m=None, dst=None): (GLW if dst is None else dst).extend(slotf(T, L, n, -d, d + 1.4, m or M['cya']))     # lit strip sunk d below a facet
def seam(p, T, L, w=.6): ln(p, T, L, M['amk'], w, .10, 6); ln(p, T, [(u + .5, v + 1.3) for u, v in L], M['ams'], .26, .10, 6)
rnd_ = random.Random(77)
A3_ = [np.array(at3(*q)) for q in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
def tubes(PS, r, m, n=6):                                                                     # many round tubes in one mesh: twist-free frames, one ring per path point
    V, F, b0 = [], [], 0; ca = np.array([[math.cos(2 * math.pi * j / n), math.sin(2 * math.pi * j / n)] for j in range(n)])
    for P in PS:
        P = np.array([[float(c) for c in q[:3]] for q in P]); k = np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1e-6]; P = P[k]; L = len(P)
        if L < 2: continue
        T = np.empty_like(P); T[1:-1] = P[2:] - P[:-2]; T[0] = P[1] - P[0]; T[-1] = P[-1] - P[-2]; T /= np.linalg.norm(T, axis=1)[:, None] + 1e-12; a = np.array([0, 1., 0]) if abs(T[0][1]) < .9 else np.array([1., 0, 0])
        for i in range(L): a = a - T[i] * (a @ T[i]); a /= np.linalg.norm(a) + 1e-12; b = np.cross(T[i], a); V.append(P[i] + float(r) * (ca[:, :1] * a + ca[:, 1:] * b))
        F += [(b0 + i * n + j, b0 + i * n + (j + 1) % n, b0 + (i + 1) * n + (j + 1) % n, b0 + (i + 1) * n + j) for i in range(L - 1) for j in range(n)] + [tuple(b0 + j for j in range(n))[::-1], tuple(b0 + (L - 1) * n + j for j in range(n))]; b0 += L * n
    V = np.vstack(V); W = A3_[0] + V[:, :1] * (A3_[1] - A3_[0]) + V[:, 1:2] * (A3_[2] - A3_[0]) + V[:, 2:] * (A3_[3] - A3_[0]); return fix_(mat(_mesh('tb', [tuple(map(float, q)) for q in W], F, m), m))
def tb(P, r, m, n=6): return tubes([P if len(P) > 6 else cr3(P, 3)], r, m, n)
_n1 = normals
def normals(o, *a, **k): return _nq(o, 85 if o.name[:4] in ('Rope', 'Wire') else 50 if o.name[:4] in ('Coil', 'Tags', 'Caps') else 32)
def _nq(o, a_): return (_nrm00(o, a_))
def dens3(P, st, closed=False):
    P = [np.array(q, float) for q in P]; P = P + [P[0]] if closed else P; o = []
    for a, b in zip(P, P[1:]): k = max(1, int(round(np.linalg.norm(b - a) / st))); o += [a + (b - a) * i / k for i in range(k)]
    return o + [P[-1]]
def cr3(P, n=5, closed=False):                                                                # smooth 3d curve through points
    P = [np.array(q, float) for q in P]; Q = [P[-1]] + P + [P[0], P[1]] if closed else [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for k in range(n): t = k / n; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [Q[-2]]
def rope(P, R, ms=None, pitch=None, st=4.0, ns=3, nn=5, fz=0):                                    # laid rope: strands wound round one curve, loose fibres
    pitch = pitch or R * 7.0; P = dens3(P, st); ms = ms or [M['zrp'], M['zr2'], M['zrp']]; T = [P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)] for i in range(len(P))]; T = [t / (np.linalg.norm(t) + 1e-9) for t in T]
    N = np.cross(T[0], [.31, .2, .93]); N /= np.linalg.norm(N); L = 0; F = []
    for i, t in enumerate(T):
        N = N - t * (N @ t); N /= np.linalg.norm(N) + 1e-9; L += np.linalg.norm(P[i] - P[i - 1]) if i else 0; F.append((N.copy(), np.cross(t, N), L))
    SP = [[P[i] + R * .52 * (n_ * math.cos(2 * math.pi * k / ns + 2 * math.pi * l / pitch) + b_ * math.sin(2 * math.pi * k / ns + 2 * math.pi * l / pitch)) for i, (n_, b_, l) in enumerate(F)] for k in range(ns)]
    o = [tubes(SP[::2], R * .56, ms[0], nn), tubes(SP[1::2], R * .56, ms[1], nn)]; H_ = []
    for _ in range(fz): i = rnd_.randrange(2, len(P) - 2); a = rnd_.random() * 6.28; d = F[i][0] * math.cos(a) + F[i][1] * math.sin(a); q = P[i] + d * R * .8; H_.append([q, q + d * 2.4 + T[i] * 3, q + d * 3.6 + T[i] * (5 + 3 * rnd_.random())])
    if H_: o.append(tubes(H_, .16, ms[0], 3))
    return o
def knot(u, v, Y, a, R=3.0, s=1, tw=0):                                                       # gathered knot: three interlocked turns
    c = V3(u, v, Y); o = []
    for k, (f, e) in enumerate(((.5, .55), (1.7, .5), (2.7, .62))):
        f += tw; Q = [(c[0] + a * (math.cos(t) * math.cos(f) - e * math.sin(t) * math.sin(f)), s * (Y + 2.2 * k + 3.2 * math.sin(2 * t + f)), c[2] + a * (math.cos(t) * math.sin(f) + e * math.sin(t) * math.cos(f))) for t in [2 * math.pi * i / 14 for i in range(15)]]; o += rope(Q, R, pitch=17, st=2.5, fz=2)
    return o
def px3(L, Y, s=1): return [(lambda c: (c[0], s * c[1], c[2]))(V3(q[0], q[1], q[2] if len(q) > 2 else Y)) for q in L]
def rivs(p, L, Y, r=1.9, m=None, mi=None, S=(1, -1)):                                          # domed rivets with a dished head
    for u, v in L:
        c = V3(u, v, Y)
        for s in S: p.append(axl((c[0], s * Y, c[2]), (0, s, 0), [(-1.4, 0), (-1.4, r * 1.12), (.3, r * 1.12), (.9, r * .86), (1.1, r * .55), (.7, r * .34), (.7, 0)], m or M['ams'], 10))
def row(a, b, n): return [(a[0] + (b[0] - a[0]) * i / (n - 1), a[1] + (b[1] - a[1]) * i / (n - 1)) for i in range(n)]
def rx(y0, z0, y1, z1, r, n=4):                                                               # rounded rectangle in the cross plane
    return [(cy + r * math.cos(math.radians(q0 + 90 * i / n)), cz + r * math.sin(math.radians(q0 + 90 * i / n))) for cy, cz, q0 in ((y1 - r, z1 - r, 0), (y0 + r, z1 - r, 90), (y0 + r, z0 + r, 180), (y1 - r, z0 + r, 270)) for i in range(n + 1)]
def xring(O_, I_, x0, x1, m, b=.8): return bevel(tidy(cut(xprism(O_, min(x0, x1), max(x0, x1), m), xprism(I_, min(x0, x1) - 3, max(x0, x1) + 3, m))), b, 1, 24)
def zp_(P, z0, z1, m): V = [tuple(at3(a, b, z)) for z in (z0, z1) for a, b in P]; n = len(P); return fix_(mat(_mesh('zp', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m), m))
_nv = lambda v: np.array(v, float) / (np.linalg.norm(v) + 1e-12)
def rp(u, v, c, n): a, b_ = np.array(V3(u, v, 0), float), np.array(V3(u, v, 50), float); n = np.array(n, float); return a + (b_ - a) * (((np.array(c, float) - a) @ n) / ((b_ - a) @ n))      # photo point on any plane
def mesh3(V, F, m, b=0, k=24): o = fix_(mat(_mesh('pl', [tuple(at3(*map(float, q))) for q in V], F, m), m)); return bevel(o, b, 1, k) if b else o
def pl(P, c, n, h0, h1, m, b=.7, S=(1, -1)):                                                    # plate traced in photo px on a plane, h0..h1 along its normal
    n = _nv(n); A = [rp(u, v, np.array(c, float) + n * h1, n) for u, v in P]; o = []; k = len(A)
    for s in S: f = np.array([1, s, 1]); o.append(mesh3([(a - n * (h1 - h0)) * f for a in A] + [a * f for a in A], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m, b))
    return o
def lumps(L, r, m, sd=5, sq=(1, 1, 1), nu=7, nv=4):                                                         # welded bead: many uneven droplets in one mesh
    g = random.Random(sd); V, F, b0 = [], [], 0
    for q in L:
        R_ = r * (.55 + .8 * g.random()); a0 = g.random() * 6
        for j in range(nv + 1):
            for i in range(nu): t = math.pi * j / nv; f = a0 + 2 * math.pi * i / nu; V.append(tuple(at3(q[0] + sq[0] * R_ * math.sin(t) * math.cos(f) + .01 * i, q[1] + sq[1] * R_ * math.sin(t) * math.sin(f), q[2] + sq[2] * R_ * math.cos(t))))
        F += [(b0 + j * nu + i, b0 + j * nu + (i + 1) % nu, b0 + (j + 1) * nu + (i + 1) % nu, b0 + (j + 1) * nu + i) for j in range(nv) for i in range(nu)]; b0 += (nv + 1) * nu
    return fix_(mat(_mesh('wd', V, F, m), m))
def weld(p, L, r=1.5, sd=3, S=(1, -1)): [p.append(lumps(dens3([(a, s * b_, c) for a, b_, c in L], r * 1.5), r, M['zwt'], sd + s)) for s in S]
def rib3(P, N, w, t, m, b=.5):                                                                 # strap: flat ribbon that follows points with their own surface normals
    P = [np.array(q, float) for q in P]; V = []; n = len(P)
    for i, q in enumerate(P): T = _nv(P[min(i + 1, n - 1)] - P[max(i - 1, 0)]); n_ = _nv(np.array(N[i], float) - T * (np.array(N[i], float) @ T)); d = np.cross(T, n_) * (w[i] if isinstance(w, list) else w) / 2; V += [q - d - n_ * .6, q + d - n_ * .6, q + d + n_ * t, q - d + n_ * t]
    return mesh3(V, [(0, 1, 2, 3), tuple((n - 1) * 4 + i for i in (3, 2, 1, 0))] + [(i * 4 + j, i * 4 + (j + 1) % 4, (i + 1) * 4 + (j + 1) % 4, (i + 1) * 4 + j) for i in range(n - 1) for j in range(4)], m, b)
def spn(P, N, k=4): Q = cr3(P, k); m = len(P) - 1; return Q, [_nv(np.array(N[min(int(i / k), m)], float) * (1 - (i % k) / k) + np.array(N[min(int(i / k) + 1, m)], float) * ((i % k) / k)) for i in range(len(Q))]
UPV, WLL, SLP = (0, 0, 1), (0, 1, 0), (0, .887, .462)
def onb(L, zt, Y, so=(0, 49.6, 49)):                                                           # px path round the body: 'r' roof, 's' shoulder slope, 'w' wall -> points and normals
    P, N = [], []
    for u, v, k in L: n = {'r': UPV, 's': SLP, 'w': WLL}[k]; c = {'r': (0, 0, zt), 's': so, 'w': (0, Y, 0)}[k]; P.append(rp(u, v, c, n)); N.append(n)
    return P, N
def wrp(p, L, zt, Y, r, xf=None, zb=-32, back=True, fz=8, so=(0, 49.6, 49), **k):                 # rope laid over roof and wall, brought down the hidden flank and under
    P, _ = onb(L, zt, Y, so); P = [tuple(q) for q in P]; a = P[0]
    if back: P = [(P[-1][0], 0, zb - r), (a[0] + 2, -Y + 8, zb - r), (a[0], -Y, zb + 6), (a[0], -Y, 40), (a[0], -Y + 3, zt - 22), (a[0], -Y * .74, zt - 1)] + P + ([(P[-1][0], Y - 8, zb - r), (P[-1][0], 0, zb - r)] if back == 2 else [])
    p += rope(cr3(P, 5), r, fz=fz, **k)
def wt(t, c, ex, ez, h, m, th=.35, jm=1.0):                                                       # lettering on any plane: ex reading direction, ez up, h letter height in mm
    cu = bpy.data.curves.new('wt', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = th; cu.resolution_u = 2
    try: cu.font = bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf', check_existing=True)
    except Exception: pass
    ob = bpy.data.objects.new('wt', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ex, ez = _nv(ex), _nv(ez); n = np.cross(ex, ez) if 0 else np.cross(ex, ez)
    V = [tuple(at3(*(np.array(c, float) + ex * v.co.x * jm + ez * v.co.y + n * v.co.z))) for v in me.vertices]; F = [tuple(q.vertices) for q in me.polygons]; ob.to_mesh_clear(); bpy.data.objects.remove(ob); o = mat(_mesh('wt', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
def ln3(L, r, m, n=4): return tb(L, r, m, n)
WX = lambda x: (x, 46, 0)
_RV = lambda q: (lambda d: np.array([d @ (A3_[1] - A3_[0]), d @ (A3_[2] - A3_[0]), d @ (A3_[3] - A3_[0])]) / ((A3_[1] - A3_[0]) @ (A3_[1] - A3_[0])))(np.array(q, float) - A3_[0])
def inl(p, T, L, w, h, m, S=(1, -1), st=3.0, b=0, ym=None):                                              # inlay strip: every point ray-cast from the photo camera, so it folds over the facets
    D_ = [np.array(q, float) for q in L]; U = []
    for a, b_ in zip(D_, D_[1:]): k = max(1, int(np.linalg.norm(b_ - a) / st)); U += [a + (b_ - a) * i / k for i in range(k)]
    U.append(D_[-1]); P, N = [], []
    for u, v in U:
        a, b_ = Vector(at3(*V3(u, v, 160))), Vector(at3(*V3(u, v, -40))); r = T.ray_cast(a, (b_ - a).normalized())
        if r[0] and (not P or np.linalg.norm(_RV(r[0]) - P[-1]) < 9 + 1.5 * st) and _RV(r[0])[1] > -24: q = _RV(r[0]); n = _nv(_RV(np.array(r[1]) + A3_[0])); P.append(q); vw = _nv(np.array(V3(u, v, 160)) - np.array(V3(u, v, -40))); N.append(n if n @ vw > 0 else -n)
    for s in S:
        K_ = [i for i in range(len(P)) if s > 0 or ym is None or P[i][1] >= ym]
        if len(K_) > 1: p.append(rib3([P[i] * np.array([1, s, 1]) for i in K_], [N[i] * np.array([1, s, 1]) for i in K_], w, h, m, b))
def kn2(p, u, v, Y, a, r, tl, s=1, n1=4, n2=3):                                                  # tight lashing knot: a flat bundle wrapped over a crossing one, both diving into the wall
    c = np.array(V3(u, v, Y), float); X_, Z_ = np.array([-1., 0, 0]), np.array([0, 0, 1.])
    for k_, (th, n, lift, L_) in enumerate(((tl + 1.35, n2, .5, a * 1.12), (tl, n1, 2.4 * r * .8, a))):
        d = X_ * math.cos(th) + Z_ * math.sin(th); e = -X_ * math.sin(th) + Z_ * math.cos(th)
        for i in range(n):
            o_ = (i - (n - 1) / 2) * r * 1.72; j = 1 - .12 * abs(i - (n - 1) / 2); Q_ = [c + d * L_ * j * f + e * (o_ * g + .6 * math.sin(3 * f + i)) + np.array([0, h, 0]) for f, h, g in ((-1.02, -3.2, .8), (-.86, .4 + lift * .5, .9), (-.45, 1.6 + lift, 1), (0, 2.4 + lift, 1.02), (.45, 1.6 + lift, 1), (.86, .4 + lift * .5, .9), (1.02, -3.2, .8))]; p += rope(cr3([(x, s * y, z) for x, y, z in Q_], 4), r, st=3.2, fz=1)
def twill(n, c, lo, hi, rad=None, zc=0):                                                                    # true 2x2 twill: tows counted along the bore and round the tube (rad) or up the wall
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; o0 = Vector(at3(0, 0, zc)); ge = N('ShaderNodeNewGeometry'); sb = N('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; nt.links.new(ge.outputs['Position'], sb.inputs[0]); sb.inputs[1].default_value = tuple(o0 * ks)
    def ma(op, a, b=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    def ax(e): w = Vector(at3(e[0], e[1], zc + e[2])) - o0; w = w / w.length_squared / ks; q = N('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; nt.links.new(sb.outputs[0], q.inputs[0]); q.inputs[1].default_value = tuple(w); return q.outputs['Value']
    X, Y, Z = ax((1, 0, 0)), ax((0, 1, 0)), ax((0, 0, 1)); v = ma('MULTIPLY', ma('ARCTAN2', Z, Y), rad) if rad else Z; a, b = ma('DIVIDE', X, c), ma('DIVIDE', v, c)
    k = ma('LESS_THAN', ma('FLOORED_MODULO', ma('ADD', ma('FLOOR', a), ma('FLOOR', b)), 4), 1.5); fa = ma('ABSOLUTE', ma('SUBTRACT', ma('FRACT', b), .5)); sh = ma('SUBTRACT', 1.0, ma('MULTIPLY', fa, 1.1)); va = ma('ADD', lo, ma('MULTIPLY', ma('MULTIPLY', k, sh), hi - lo))
    cb = N('ShaderNodeCombineXYZ'); [nt.links.new(va, cb.inputs[i]) for i in range(3)]; bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(bc.links[0].from_socket, mu.inputs[0]); nt.links.new(cb.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def rl(o): return smooth_ang(o)
def rcm(P, r): return rcq(P, r, 6)                                                                       # mm outline with rounded corners
def yp(P, y0, y1, m): return yprism(tri(P), y0, y1, m)
def flat2(P, y0, y1, m, b=.8): return [bevel(tidy(yprism(tri(P), min(s * y0, s * y1), max(s * y0, s * y1), m)), b, 1, 24) for s in (1, -1)]
def scm(p, x, z, Y, r, m=None):                                                                           # slotted screw in a dark ring, both flanks
    for s in (1, -1):
        p.append(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r * 1.28), (1.25, r * 1.28), (1.25, 0)], M['amk'], 24)); q = axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r), (1.7, r), (2.1, r * .8), (2.1, 0)], m or M['zst'], 24)
        a = .6; c = [(x + r * 1.2 * math.cos(a) * i - .32 * j * math.sin(a), z + r * 1.2 * math.sin(a) * i + .32 * j * math.cos(a)) for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; p.append(cut(q, yp(c, min(s * (Y + .55), s * (Y + 5)), max(s * (Y + .55), s * (Y + 5)), M['amk'])))
def pt1(p, T, L, w, m, s): poly_(p, T, [tuple(q) for q in L], s, M[m], w * 1.45, .12, 4)
def pt(p, T, L, w=.42, m='zgo'): ln(p, T, [tuple(q) for q in L], M[m], w * 1.45, .12, 4)
def ptc(p, T, L, w=.42, m='zgo'): pt(p, T, spl_(L, 5), w, m)
def word(t, a, b, Y, h, m): return [txm(t, a, b, Y, M[m], h)]
def wside(p, t, x0, x1, z, Y, h, m='zwt'):                                                              # lettering on both walls, readable from each side
    c = ((x0 + x1) / 2, Y, z)
    for s in (1, -1):
        o = wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22); xs = [_RV(o.matrix_world @ v.co)[0] for v in o.data.vertices]; w = max(xs) - min(xs); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22, abs(x1 - x0) / w))
def crest(p, T, c, w, h, m, r=.5, k=1):                                                                  # own mark: faceted shield round a breaching ram "B"
    P = lambda a, b: (c[0] + a * w + b * h * -.02, c[1] - b * h - a * w * .16)
    O_ = [(0, 1), (.42, .78), (1, .74), (.86, .1), (.98, -.42), (.42, -.62), (0, -1), (-.42, -.62), (-.98, -.42), (-.86, .1), (-1, .74), (-.42, .78), (0, 1)]; pt(p, T, [P(*q) for q in O_], r, m); pt(p, T, [P(a * .82, b * .84) for a, b in O_], r * .55, m)
    for L in ([(-.34, .5), (-.34, -.42)], [(-.34, .5), (.16, .5), (.38, .34), (.38, .16), (.18, .03), (-.34, .03)], [(.18, .03), (.44, -.12), (.44, -.28), (.2, -.42), (-.34, -.42)], [(-.12, .28), (.12, .28)], [(-.12, -.2), (.16, -.2)]): [pt1(p, T, [P(a * s + .04 * (1 - s), b) for a, b in L], r * (1.7 if L[0][0] < -.2 or L[0][1] == .03 else .6), m, s) for s in (1, -1)]
    pt(p, T, [P(-.5, -.5), P(0, -.8), P(.5, -.5)], r * .7, m)


def fade(n, x0, x1, a, b):                                                                                # tone runs from a at x0 to b at x1 along the bore
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; O_ = Vector(at3(0, 0, 0)); e = Vector(at3(1, 0, 0)) - O_; ge = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Position'], d.inputs[0]); w = e / e.length_squared / ks; d.inputs[1].default_value = tuple(w); o0 = O_.dot(e) / e.length_squared
    mr = N('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs['From Min'].default_value = o0 + x1; mr.inputs['From Max'].default_value = o0 + x0; mr.inputs['To Min'].default_value = b; mr.inputs['To Max'].default_value = a; nt.links.new(d.outputs['Value'], mr.inputs['Value'])
    s = N('ShaderNodeVectorMath'); s.operation = 'SCALE'; bc = pb_.inputs['Base Color']; nt.links.new(bc.links[0].from_socket, s.inputs[0]); nt.links.new(mr.outputs[0], s.inputs['Scale']); nt.links.new(s.outputs[0], bc); BAKE[m.name]['color'] = s.outputs[0]
def V(u, v, y): return V3(u, v, y)
def bev(o, b=.8): return bevel(tidy(o), b, 1, 24)
def pr(P, Y, y0, y1, m, b=.8): return side(P, Y, y0, y1, m, b)                                             # photo outline read at depth Y, plate from y0 to y1, both flanks
def gd(p, T, L, w=.85, h=.4): ln(p, T, [tuple(q) for q in L], M['zau'], w * 1.45, h, 5)                    # raised gold edge trim
def gdc(p, T, L, w=.85, h=.4): gd(p, T, L + L[:1], w, h)
def scrw(p, u, v, Y, r=3.2, m='zsi'):                                                                      # dished screw with a slot, both flanks
    x, z = q2(u, v, Y); scm(p, x, z, Y, r, M[m])
def spir(c, r, a0, turns, d, n=30, e=.12): return [(c[0] + r * (1 - (1 - e) * i / n) * math.cos(a0 + d * 2 * math.pi * turns * i / n), c[1] + r * (1 - (1 - e) * i / n) * math.sin(a0 + d * 2 * math.pi * turns * i / n)) for i in range(n + 1)]
def leafs(p, T, c, r, a0, turns, d, w, k=5):                                                               # little curled leaves budding off a scroll
    for i in range(k):
        t = (i + .4) / k * .6; a = a0 + d * 2 * math.pi * turns * t; q = r * (1 - .9 * t); s_ = r * (.26 - .1 * t); b = (c[0] + (q + s_ * .9) * math.cos(a), c[1] + (q + s_ * .9) * math.sin(a)); pt(p, T, spir(b, s_, a + math.pi - d * .5, .95, -d, 7, .3), w)
def hoop3(p, P, Y, rr, m): p.extend(tubes([dens3([(x, s * Y, z) for x, z in mx(P + P[:1], Y)], 12)], rr, m, 6) for s in (1, -1))      # mitred gold frame at depth Y
def filler(p, T, P, st, w, avoid, seed=1):                                                                 # small vine curls packed between the big scrolls
    import random as _r; g = _r.Random(seed); us = [q[0] for q in P]; vs = [q[1] for q in P]; v = min(vs) + st * .5; k = 0
    while v < max(vs):
        u = min(us) + st * (.5 + .5 * (k % 2))
        while u < max(us):
            c = (u + g.uniform(-.2, .2) * st, v + g.uniform(-.2, .2) * st)
            if all(inpoly(P, c[0] + a * st * .55, c[1] + b * st * .55) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) and all(math.dist(c, q[:2]) > q[2] for q in avoid): d = g.choice((1, -1)); a0 = g.uniform(0, 6.28); pt(p, T, spir(c, st * .5, a0, 1.1, d, 8, .2), w); e = (c[0] + st * .5 * math.cos(a0), c[1] + st * .5 * math.sin(a0)); pt(p, T, [e, (e[0] + st * .3 * math.cos(a0 - d * 1.2), e[1] + st * .3 * math.sin(a0 - d * 1.2))], w)
            u += st
        v += st * .87; k += 1

def mirp(P): return P + [(-y, z) for y, z in P[::-1]]
def spr(P): return rcm(P, 3.2)
def caps_(a, b, r, m):                                                                                     # light rod with rounded ends
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a); pf = [(r * (1 - math.cos(math.pi / 2 * i / 5)), r * math.sin(math.pi / 2 * i / 5)) for i in range(6)]; return axl(tuple(a), tuple(d), pf + [(L - x, y) for x, y in pf[::-1]], m, 20)

YTW = 1.0
def twill(n, c, lo, hi, rad=None, zc=0):                                                                    # true 2x2 twill: tows counted along the bore and round the tube (rad) or up the wall
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; o0 = Vector(at3(0, 0, zc)); ge = N('ShaderNodeNewGeometry'); sb = N('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; nt.links.new(ge.outputs['Position'], sb.inputs[0]); sb.inputs[1].default_value = tuple(o0 * ks)
    def ma(op, a, b=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    def ax(e): w = Vector(at3(e[0], e[1], zc + e[2])) - o0; w = w / w.length_squared / ks; q = N('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; nt.links.new(sb.outputs[0], q.inputs[0]); q.inputs[1].default_value = tuple(w); return q.outputs['Value']
    X, Y, Z = ax((1, 0, 0)), ax((0, 1, 0)), ax((0, 0, 1)); v = ma('MULTIPLY', ma('ARCTAN2', Z, Y), rad) if rad else (ma('SUBTRACT', Z, ma('ABSOLUTE', Y)) if YTW else Z); a, b = ma('DIVIDE', X, c), ma('DIVIDE', v, c)
    k = ma('LESS_THAN', ma('FLOORED_MODULO', ma('ADD', ma('FLOOR', a), ma('FLOOR', b)), 4), 1.5); fa = ma('ABSOLUTE', ma('SUBTRACT', ma('FRACT', b), .5)); sh = ma('SUBTRACT', 1.0, ma('MULTIPLY', fa, 1.1)); va = ma('ADD', lo, ma('MULTIPLY', ma('MULTIPLY', k, sh), hi - lo))
    cb = N('ShaderNodeCombineXYZ'); [nt.links.new(va, cb.inputs[i]) for i in range(3)]; bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(bc.links[0].from_socket, mu.inputs[0]); nt.links.new(cb.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def rl(o): return smooth_ang(o)
def rcm(P, r): return rcq(P, r, 6)                                                                       # mm outline with rounded corners
def yp(P, y0, y1, m): return yprism(tri(P), y0, y1, m)
def flat2(P, y0, y1, m, b=.8): return [bevel(tidy(yprism(tri(P), min(s * y0, s * y1), max(s * y0, s * y1), m)), b, 1, 24) for s in (1, -1)]
def scm(p, x, z, Y, r, m=None):                                                                           # slotted screw in a dark ring, both flanks
    for s in (1, -1):
        p.append(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r * 1.28), (1.25, r * 1.28), (1.25, 0)], M['amk'], 24)); q = axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r), (1.7, r), (2.1, r * .8), (2.1, 0)], m or M['zst'], 24)
        a = .6; c = [(x + r * 1.2 * math.cos(a) * i - .32 * j * math.sin(a), z + r * 1.2 * math.sin(a) * i + .32 * j * math.cos(a)) for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; p.append(cut(q, yp(c, min(s * (Y + .55), s * (Y + 5)), max(s * (Y + .55), s * (Y + 5)), M['amk'])))
def pt1(p, T, L, w, m, s): poly_(p, T, [tuple(q) for q in L], s, M[m], w * 1.45, .12, 4)
def pt(p, T, L, w=.42, m='zgo'): ln(p, T, [tuple(q) for q in L], M[m], w * 1.45, .12, 4)
def ptc(p, T, L, w=.42, m='zgo'): pt(p, T, spl_(L, 5), w, m)
def word(t, a, b, Y, h, m): return [txm(t, a, b, Y, M[m], h)]
def wside(p, t, x0, x1, z, Y, h, m='zwt'):                                                              # lettering on both walls, readable from each side
    c = ((x0 + x1) / 2, Y, z)
    for s in (1, -1):
        o = wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22); xs = [_RV(o.matrix_world @ v.co)[0] for v in o.data.vertices]; w = max(xs) - min(xs); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22, abs(x1 - x0) / w))
def crest(p, T, c, w, h, m, r=.5, k=1):                                                                  # own mark: faceted shield round a breaching ram "B"
    P = lambda a, b: (c[0] + a * w + b * h * -.02, c[1] - b * h - a * w * .16)
    O_ = [(0, 1), (.42, .78), (1, .74), (.86, .1), (.98, -.42), (.42, -.62), (0, -1), (-.42, -.62), (-.98, -.42), (-.86, .1), (-1, .74), (-.42, .78), (0, 1)]; pt(p, T, [P(*q) for q in O_], r, m); pt(p, T, [P(a * .82, b * .84) for a, b in O_], r * .55, m)
    for L in ([(-.34, .5), (-.34, -.42)], [(-.34, .5), (.16, .5), (.38, .34), (.38, .16), (.18, .03), (-.34, .03)], [(.18, .03), (.44, -.12), (.44, -.28), (.2, -.42), (-.34, -.42)], [(-.12, .28), (.12, .28)], [(-.12, -.2), (.16, -.2)]): [pt1(p, T, [P(a * s + .04 * (1 - s), b) for a, b in L], r * (1.7 if L[0][0] < -.2 or L[0][1] == .03 else .6), m, s) for s in (1, -1)]
    pt(p, T, [P(-.5, -.5), P(0, -.8), P(.5, -.5)], r * .7, m)


def fade(n, x0, x1, a, b):                                                                                # tone runs from a at x0 to b at x1 along the bore
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; O_ = Vector(at3(0, 0, 0)); e = Vector(at3(1, 0, 0)) - O_; ge = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Position'], d.inputs[0]); w = e / e.length_squared / ks; d.inputs[1].default_value = tuple(w); o0 = O_.dot(e) / e.length_squared
    mr = N('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs['From Min'].default_value = o0 + x1; mr.inputs['From Max'].default_value = o0 + x0; mr.inputs['To Min'].default_value = b; mr.inputs['To Max'].default_value = a; nt.links.new(d.outputs['Value'], mr.inputs['Value'])
    s = N('ShaderNodeVectorMath'); s.operation = 'SCALE'; bc = pb_.inputs['Base Color']; nt.links.new(bc.links[0].from_socket, s.inputs[0]); nt.links.new(mr.outputs[0], s.inputs['Scale']); nt.links.new(s.outputs[0], bc); BAKE[m.name]['color'] = s.outputs[0]
def V(u, v, y): return V3(u, v, y)
def bev(o, b=.8): return bevel(tidy(o), b, 1, 24)
def pr(P, Y, y0, y1, m, b=.8): return side(P, Y, y0, y1, m, b)                                             # photo outline read at depth Y, plate from y0 to y1, both flanks
def gd(p, T, L, w=.85, h=.4): ln(p, T, [tuple(q) for q in L], M['zau'], w * 1.45, h, 5)                    # raised gold edge trim
def gdc(p, T, L, w=.85, h=.4): gd(p, T, L + L[:1], w, h)
def scrw(p, u, v, Y, r=3.2, m='zsi'):                                                                      # dished screw with a slot, both flanks
    x, z = q2(u, v, Y); scm(p, x, z, Y, r, M[m])
def spir(c, r, a0, turns, d, n=30, e=.12): return [(c[0] + r * (1 - (1 - e) * i / n) * math.cos(a0 + d * 2 * math.pi * turns * i / n), c[1] + r * (1 - (1 - e) * i / n) * math.sin(a0 + d * 2 * math.pi * turns * i / n)) for i in range(n + 1)]
def leafs(p, T, c, r, a0, turns, d, w, k=5):                                                               # little curled leaves budding off a scroll
    for i in range(k):
        t = (i + .4) / k * .6; a = a0 + d * 2 * math.pi * turns * t; q = r * (1 - .9 * t); s_ = r * (.26 - .1 * t); b = (c[0] + (q + s_ * .9) * math.cos(a), c[1] + (q + s_ * .9) * math.sin(a)); pt(p, T, spir(b, s_, a + math.pi - d * .5, .95, -d, 7, .3), w)
def hoop3(p, P, Y, rr, m): p.extend(tubes([dens3([(x, s * Y, z) for x, z in mx(P + P[:1], Y)], 12)], rr, m, 6) for s in (1, -1))      # mitred gold frame at depth Y
def filler(p, T, P, st, w, avoid, seed=1):                                                                 # small vine curls packed between the big scrolls
    import random as _r; g = _r.Random(seed); us = [q[0] for q in P]; vs = [q[1] for q in P]; v = min(vs) + st * .5; k = 0
    while v < max(vs):
        u = min(us) + st * (.5 + .5 * (k % 2))
        while u < max(us):
            c = (u + g.uniform(-.2, .2) * st, v + g.uniform(-.2, .2) * st)
            if all(inpoly(P, c[0] + a * st * .55, c[1] + b * st * .55) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) and all(math.dist(c, q[:2]) > q[2] for q in avoid): d = g.choice((1, -1)); a0 = g.uniform(0, 6.28); pt(p, T, spir(c, st * .5, a0, 1.1, d, 8, .2), w); e = (c[0] + st * .5 * math.cos(a0), c[1] + st * .5 * math.sin(a0)); pt(p, T, [e, (e[0] + st * .3 * math.cos(a0 - d * 1.2), e[1] + st * .3 * math.sin(a0 - d * 1.2))], w)
            u += st
        v += st * .87; k += 1

def mirp(P): return P + [(-y, z) for y, z in P[::-1]]
def spr(P): return rcm(P, 3.2)
def caps_(a, b, r, m):                                                                                     # light rod with rounded ends
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a); pf = [(r * (1 - math.cos(math.pi / 2 * i / 5)), r * math.sin(math.pi / 2 * i / 5)) for i in range(6)]; return axl(tuple(a), tuple(d), pf + [(L - x, y) for x, y in pf[::-1]], m, 20)

def paints(): pass
GA = lambda o: GDR.append(o)
def dsk(p, u, v, Y, L, m, n=30): x, z = q2(u, v, Y); p += [rl(axl((x, s * (Y - 1), z), (0, s, 0), L, m, n)) for s in (1, -1)]
def allen(p, u, v, Y, r, m='zdk'):                                                                         # socket screw in a dark seat
    x, z = q2(u, v, Y)
    for s in (1, -1): p.append(rl(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r * 1.25), (1.15, r * 1.25), (1.2, r * 1.02), (.9, r), (.9, 0)], M['zkk'], 28))); p.append(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r), (1.5, r), (1.9, r * .8), (1.9, r * .5), (1.1, r * .46), (1.1, 0)], M[m], 24)); p.append(yp([(x + r * .42 * math.cos(a), z + r * .42 * math.sin(a)) for a in [math.pi / 3 * i for i in range(6)]], min(s * Y, s * (Y + .2)), max(s * Y, s * (Y + .2)), M['zkk']))
def cr_(P, n=4, closed=0): return [tuple(q[:2]) for q in cr3([(a, b, 0) for a, b in P], n, bool(closed))]
def arc_(P, n=6): return cr_(P, n)
def pocket(o, P, Y, d, m, r=1.0): Q = mx(P, Y); Q = rcm(Q, r) if r else Q; return cut(o, *[yp(Q, min(s * (Y - d), s * 70), max(s * (Y - d), s * 70), M[m]) for s in (1, -1)])
def bx(x0, x1, y0, y1, z0, z1, m, b=.6): return rnd(yp([(x0, z0), (x0, z1), (x1, z1), (x1, z0)], min(y0, y1), max(y0, y1), m), b)
def both(f): return [f(s) for s in (1, -1)]
def plt(p, P, y0, y1, m, b=.8, r=0, Y=None):                                                                 # traced plate on both flanks
    Q = mx(P, y1 if Y is None else Y); Q = rcm(Q, r) if r else Q; p += [rnd(yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), M[m]), b) for s in (1, -1)]
def hw(z, w0=39.4, zb=8.2, w1=20.6, zt=34.2): return w0 if z <= zb else w0 + (w1 - w0) * (z - zb) / (zt - zb)
def rs(P, off=0, f=hw):                                                                                    # photo points read on the leaning wall of the housing
    o = []
    for u, v in P:
        y = 30.
        for _ in range(40): x, z = q2(u, v, y); y = .5 * y + .5 * (f(z) + off)
        o.append((x, z))
    return o
def layer(p, P, m, h=.7, f=hw, r=0, b=.25, mm=0, d=1.4):                                                     # painted panel standing h proud of the leaning wall
    Q = P if mm else rs(P, h, f); Q = rcm(Q, r) if r else Q; zz = [-60, 8.2, 34.2, 38]; X = [x for x, _ in Q]
    for s in (1, -1): q = xprism([(s * (f(z) + h), z) for z in zz] + [(s * (f(z) - d), z) for z in zz[::-1]], min(X) - 4, max(X) + 4, M[m]); p.append(bev(cut(q, yp(Q, -90, 90, M[m]), op='INTERSECT'), b))
def wsl(p, t, u0, u1, v0, v1, h, m, f=hw, off=.75):                                                          # lettering lying on the leaning wall
    a, b = rs([(u0, v0), (u1, v1)], off, f); c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); y = f(c[1]) + off; d = np.array([f(c[1] + 1) - f(c[1]), 1.]); d /= np.linalg.norm(d)
    for s in (1, -1):
        o = wt(t, (c[0], s * y, c[1]), (-s, 0, 0), (0, s * d[0], d[1]), h, M[m], .25); xs = [_RV(o.matrix_world @ v.co)[0] for v in o.data.vertices]; w = max(xs) - min(xs); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * y, c[1]), (-s, 0, 0), (0, s * d[0], d[1]), h, M[m], .25, abs(a[0] - b[0]) / w))
def gear(cx, cz, r, n, y0, y1, m, hub=.3, holes=(), k=.86):                                                  # spur gear lying on its side, dished web, real gaps between teeth
    P = []
    for i in range(n):
        a = 2 * math.pi * i / n; w = math.pi / n
        for q, rr in ((-.62, k), (-.36, 1), (.36, 1), (.62, k)): P.append((cx + r * rr * math.cos(a + q * w), cz + r * rr * math.sin(a + q * w)))
    o = yp(P, min(y0, y1), max(y0, y1), M[m]); s = 1 if y1 > y0 else -1; c = lambda x, z, q, d: axl((x, y1 - s * d, z), (0, s, 0), [(0, 0), (0, q), (d + 4, q), (d + 4, 0)], M[m], 30); w = cut(c(cx, cz, r * .7, 1.6), c(cx, cz, r * hub, 8)); o = cut(o, w)
    if holes: o = cut(o, *[c(cx + r * d * math.cos(a), cz + r * d * math.sin(a), q * r, 30) for a, d, q in holes])
    return [rnd(o, .3), rl(axl((cx, y1 - s * 1, cz), (0, s, 0), [(0, 0), (0, r * .2), (2.2, r * .2), (2.8, r * .15), (2.8, 0)], M['zst'], 20))]
def coil(x0, x1, y, z, r, n, w, m, k=16): return tubes([[(x0 + (x1 - x0) * i / (n * k), y + r * math.cos(2 * math.pi * i / k), z + r * math.sin(2 * math.pi * i / k)) for i in range(n * k + 1)]], w, M[m], 5)
def sec2(P): return P + [(-y, z) for y, z in P[::-1]]


def spring(x0, x1, z, r, n, w, m, k=16): N = int(n * k); return tubes([[(x0 + (x1 - x0) * i / N, r * math.cos(2 * math.pi * i / k), z + r * math.sin(2 * math.pi * i / k)) for i in range(N + 1)]], w, M[m], 6)
def ring(c, d, L, m, n=40):
    c = Vector(c); d = Vector(d).normalized(); e = Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0)); e = (e - d * e.dot(d)).normalized(); f = d.cross(e); L = L[:-1] if L[0] == L[-1] else L; k = len(L); V = [tuple(c + d * t + (e * math.cos(2 * math.pi * i / n) + f * math.sin(2 * math.pi * i / n)) * q) for t, q in L for i in range(n)]
    return mesh_('ring', V, [(j * n + i, j * n + (i + 1) % n, ((j + 1) % k) * n + (i + 1) % n, ((j + 1) % k) * n + i) for j in range(k) for i in range(n)], M[m] if isinstance(m, str) else m)
def tmp_(o): t = tree(o); bpy.data.objects.remove(o); return t
BOTH = (1, -1)
def on(p, T, P, w, m, h=.25, k=4, S=BOTH): [poly_(p, T, [tuple(q) for q in P], s, M[m], w, h, k) for s in S]
def onc(p, T, P, w, m, h=.25, n=4, S=BOTH): on(p, T, cr_(P, n), w, m, h, 4, S)
def flat_(p, P, Y, y0, y1, m, b=1.0, r=0, S=BOTH, c=0):
    Q = mx(cr_(P, c, 1) if c else P, Y); Q = rcm(Q, r) if r else Q
    for s in S: p.append(rnd(yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), M[m]), b))
def solid(P, Y, w, m, b=1.2, r=0, c=0, segs=1): Q = mx(cr_(P, c, 1) if c else P, Y); Q = rcm(Q, r) if r else Q; return bevel(tidy(yp(Q, -w, w, M[m])), b, segs, 24)
def disk(p, u, v, Y, L, m, n=36, S=BOTH): x, z = q2(u, v, Y); p += [rl((ring if L[0] == L[-1] else axl)((x, s * Y, z), (0, s, 0), L, M[m], n)) for s in S]
def hole(u, v, Y, r, d, m='gkk', S=BOTH, n=28): x, z = q2(u, v, Y); return [axl((x, s * (Y - d), z), (0, s, 0), [(0, 0), (0, r), (d + 30, r), (d + 30, 0)], M[m], n) for s in S]
def stad(u0, v0, u1, v1, r, n=8):                                                                          # rounded slot outline between two photo points, r in px
    a = math.atan2(v1 - v0, u1 - u0); return [(u0 + r * math.cos(a + math.pi / 2 + math.pi * i / n), v0 + r * math.sin(a + math.pi / 2 + math.pi * i / n)) for i in range(n + 1)] + [(u1 + r * math.cos(a - math.pi / 2 + math.pi * i / n), v1 + r * math.sin(a - math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
def secx(H, x0, x1, m, b=0): o = xprism(sec2(H), min(x0, x1), max(x0, x1), M[m]); return bevel(tidy(o), b, 1, 24) if b else o
def lft(ST, m):                                                                                            # facetted loft: stations (x, [(y, z) right half from crown to keel])
    n = len(ST[0][1]) * 2; V, F = [], []
    for x, H in ST: V += [(x, y, z) for y, z in H] + [(x, -y, z) for y, z in H[::-1]]
    L = len(ST); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(L - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((L - 1) * n + j for j in range(n))]; return mesh_('lft', V, F, M[m])
GO = 'ggo'
def text2(p, t, u0, v0, u1, v1, Y, h, m=GO): a, b = q2(u0, v0, Y), q2(u1, v1, Y); wside(p, t, a[0], b[0], (a[1] + b[1]) / 2, Y - .1, h, m)
def rings(cx, cz, r, x, n=40): return [(x, r * math.cos(2 * math.pi * i / n), cz + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]

_rf = random.Random(41)
def fil(p, T, P, w=.42, rmax=15, rmin=3.2, m='ggo', h=.22, n=60, S=BOTH, keep=1.2):                          # scrollwork that fills a traced area: packed spirals, each with a curled leaf
    U = [a for a, _ in P]; V_ = [b for _, b in P]; E = list(zip(P, P[1:] + P[:1])); C = []
    def dE(u, v): return min(math.hypot(u - a - max(0, min(1, ((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9))) * (c - a), v - b - max(0, min(1, ((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9))) * (d - b)) for (a, b), (c, d) in E)
    K = [(u, v, dE(u, v)) for u, v in ((_rf.uniform(min(U), max(U)), _rf.uniform(min(V_), max(V_))) for _ in range(900)) if inpoly(P, u, v)]
    while len(C) < n and K:
        b = max(K, key=lambda q: min([q[2] - keep] + [math.hypot(q[0] - c[0], q[1] - c[1]) - c[2] for c in C])); r = min([b[2] - keep, rmax] + [math.hypot(b[0] - c[0], b[1] - c[1]) - c[2] for c in C])
        if r < rmin: break
        C.append((b[0], b[1], r)); K.remove(b)
    for i, (u, v, r) in enumerate(C):
        o = min((q for q in C if q[:2] != (u, v)), key=lambda q: math.hypot(q[0] - u, q[1] - v) - q[2], default=(u + 1, v, 0)); a = math.atan2(o[1] - v, o[0] - u); d = 1 if i % 2 else -1; L = spir((u, v), r * .95, a, 1.35, d, 13 if r > 6 else 9, .16); on(p, T, L, w, m, h, 3, S)
        if r > 6: b = a + d * 2.2; q = r * .7; on(p, T, [(u + q * math.cos(b), v + q * math.sin(b)), (u + q * .55 * math.cos(b + .5 * d), v + q * .55 * math.sin(b + .5 * d)), (u + q * .2 * math.cos(b + 1.5 * d), v + q * .2 * math.sin(b + 1.5 * d))], w * .9, m, h, 3, S)
    return C
def qm(P): return [q2(u, v, y) for u, v, y in P]
YB = 26.0; YR = 26.0; YG = 16.0
def fB(z): return math.sqrt(max(1.0, YB ** 2 - (z - 12.5) ** 2)) if z > 12.5 else (YB if z > -40 else YB - (-40 - z) * .55)
def gradx(n, st):                                                                                           # colour runs along the bore: [(x mm, hex)]
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; O_ = Vector(at3(0, 0, 0)); e = Vector(at3(1, 0, 0)) - O_; ge = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Position'], d.inputs[0]); w = e / e.length_squared / ks; d.inputs[1].default_value = tuple(w); o0 = O_.dot(e) / e.length_squared
    st = sorted(st); a, b = st[0][0], st[-1][0]; mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = o0 + a; mr.inputs['From Max'].default_value = o0 + b; nt.links.new(d.outputs['Value'], mr.inputs['Value']); cr = N('ShaderNodeValToRGB'); el_ = cr.color_ramp.elements
    while len(el_) < len(st): el_.new(.5)
    for _ in (0, 1):
        for e_, (x, c) in zip(el_, st): e_.position = (x - a) / (b - a); e_.color = (*[(int(c[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    nt.links.new(mr.outputs[0], cr.inputs[0]); bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs[0], mu.inputs[0]); nt.links.new(bc.links[0].from_socket, mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def q3(u, v, y): x, z = q2(u, v, y); return (x, y, z)
def hm(P, m, b=0): Q = [q3(*q) for q in P]; o = hull3(Q + [(x, -y, z) for x, y, z in Q], M[m]); return bevel(tidy(o), b, 1, 20) if b else o
def rsf(P, f, off=0):
    o = []
    for u, v in P:
        y = 18.
        for _ in range(50): x, z = q2(u, v, y); y = .5 * y + .5 * (f(z) + off)
        o.append((x, z))
    return o
ZZ = [-52, -46, -40, -20, 0, 12.5] + [12.5 + 23.6 * math.sin(a) for a in np.linspace(.12, 1.42, 12)]
def skin(p, P, m, h=.8, d=1.6, f=None, b=.25, c=0, S=BOTH, holes=()):                                         # plate that hugs the round-topped body wall
    f = f or fB; Q = rsf(cr_(P, c, 1) if c else P, f, h); X = [x for x, _ in Q]
    for s in S:
        q = xprism([(s * (f(z) + h), z) for z in ZZ] + [(s * (f(z) - d), z) for z in ZZ[::-1]], min(X) - 4, max(X) + 4, M[m]); q = cut(q, yp(Q, -90, 90, M[m]), op='INTERSECT')
        if holes: q = cut(q, *[yp(rsf(k, f, h), -90, 90, M[m]) for k in holes])
        p.append(bev(q, b) if b else q)
def fw(z): return YB
def textS(p, t, a, b, Y, h, m):                                                                             # lettering along a sloping line, readable on each flank
    A_, B_ = np.array(q2(*a, Y)), np.array(q2(*b, Y)); d = (B_ - A_); L_ = np.linalg.norm(d); d = d / L_; c = (A_ + B_) / 2; n = np.array([-d[1], d[0]]); n = n if n[1] > 0 else -n
    for s in BOTH:
        r_ = (s * d[0], 0, s * d[1]); o = wt(t, (c[0], s * Y, c[1]), r_, (n[0], 0, n[1]), h, M[m], .22); xs = [_RV(o.matrix_world @ v.co) for v in o.data.vertices]; pr_ = [v[0] * d[0] + v[2] * d[1] for v in xs]; w = max(pr_) - min(pr_); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * Y, c[1]), r_, (n[0], 0, n[1]), h, M[m], .22, L_ / w))
def pill(Q, w, R, m, n=4, rc=None, sm=3):                                                                         # outline (mm) with rolled edges: every point slides inward until it would meet the far side (medial axis), so corners never fold
    Q = [tuple(q) for q in Q]; Q = [q for i, q in enumerate(Q) if math.dist(q, Q[i - 1]) > .35]; Q = rcm(Q, rc or R + .6) if rc != 0 else Q; A2 = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(Q, Q[1:] + Q[:1])); Q = Q if A2 > 0 else Q[::-1]
    C = np.array(Q + Q[:1], float); L = np.r_[0, np.cumsum(np.hypot(*(C[1:] - C[:-1]).T))]; k = max(12, int(L[-1] / 1.3)); t = np.arange(k) * L[-1] / k; P = np.c_[np.interp(t, L, C[:, 0]), np.interp(t, L, C[:, 1])]
    d = np.roll(P, -1, 0) - np.roll(P, 1, 0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; N_ = np.c_[-d[:, 1], d[:, 0]]; D = np.full(k, 1e9)
    for i in range(k):
        v = P - P[i]; h = v @ N_[i]; ok = h > 1e-3; D[i] = (min(1e9, ((v[ok] ** 2).sum(1) / (2 * h[ok])).min()) if ok.any() else 1e9) * .97
    D = np.minimum(D, R + 2); D = np.min([np.roll(D, q) for q in range(-sm, sm + 1)], 0); D = np.mean([np.roll(D, q) for q in range(-sm, sm + 1)], 0)
    X = np.c_[P, D * .4, N_ * R * .5]; keep = {0, k // 2}; st = [(0, k // 2), (k // 2, k)]                                       # thin out collinear points: dense straight runs make sliver caps that shade as specks
    while st:
        a, b = st.pop()
        if b - a < 2: continue
        A_, B_ = X[a], X[b % k]; u = B_ - A_; q = X[a + 1:b] - A_; h = q - np.outer(np.clip(q @ u / (u @ u + 1e-12), 0, 1), u); h = np.linalg.norm(h, axis=1); i = int(h.argmax())
        if h[i] > .07: i += a + 1; keep.add(i); st += [(a, i), (i, b)]
    ix = sorted(keep); P, N_, D, k = P[ix], N_[ix], D[ix], len(ix)
    T_ = [(w - R + R * math.sin(a), R * (1 - math.cos(a))) for a in np.linspace(0, math.pi / 2, n + 1)]; T_ = [(-y, e) for y, e in T_[::-1]] + T_
    V_ = [(*(P[i] + N_[i] * min(e, D[i])), y) for y, e in T_ for i in range(k)]; V_ = [(a, y, b) for a, b, y in V_]
    F = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(len(T_) - 1) for i in range(k)] + [tuple(range(k))[::-1], tuple((len(T_) - 1) * k + i for i in range(k))]
    o = mesh_('pill', V_, F, M[m]); b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.remove_doubles(b_, verts=b_.verts, dist=.03); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(o.data); b_.free(); return o
def line3(L, r, m, y=-7.0): return tubes([[q3(u, v, y) for u, v in L]], r, M[m], 4)

def scoop(c, s):                                                                                            # long palm hollow, tilted up toward the rear
    ca, sa = math.cos(2.62), math.sin(2.62); P = []
    for i in range(9):
        t = i / 8 * math.pi / 2
        for j in range(36): f = j / 36 * 2 * math.pi; e = (20 * math.sin(t) * math.cos(f), 13.5 * math.sin(t) * math.sin(f)); P.append((c[0] + e[0] * ca - e[1] * sa, s * (YG + 6.1 - 5.9 * math.cos(t)), c[1] + e[0] * sa + e[1] * ca))
    return rl(hull3(P, M['bbl']))
def sector(x0, x1, zc, r0, r1, a0, a1, m, n=9):                                                            # ring sector, angle measured from +y up
    V, F = [], []; k = n + 1
    for x in (x0, x1):
        for r in (r0, r1): V += [(x, r * math.cos(a0 + (a1 - a0) * i / n), zc + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(k)]
    f = lambda a, b, i: a * 2 * k + b * k + i
    for i in range(n): F += [(f(0, 0, i), f(0, 0, i + 1), f(0, 1, i + 1), f(0, 1, i)), (f(1, 0, i), f(1, 1, i), f(1, 1, i + 1), f(1, 0, i + 1)), (f(0, 0, i), f(1, 0, i), f(1, 0, i + 1), f(0, 0, i + 1)), (f(0, 1, i), f(0, 1, i + 1), f(1, 1, i + 1), f(1, 1, i))]
    F += [(f(0, 0, 0), f(0, 1, 0), f(1, 1, 0), f(1, 0, 0)), (f(0, 0, n), f(1, 0, n), f(1, 1, n), f(0, 1, n))]; return mesh_('sector', V, F, M[m])
def grow(q, d):                                                                                              # push a closed photo outline outwards by d px
    cx, cy = sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q); return [(a + (a - cx) / (math.hypot(a - cx, b - cy) or 1) * d, b + (b - cy) / (math.hypot(a - cx, b - cy) or 1) * d) for a, b in q]
YB = 18.5; YR = 20.; YG = 13.
def storm(n, sc=.05):                                                                                       # violet lightning trapped behind glass, painted into the colour map
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; ks = 1. if ks == .001 else ks
    L = (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length; ge = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeVectorMath'); mp.operation = 'SCALE'; nt.links.new(ge.outputs['Position'], mp.inputs[0]); mp.inputs['Scale'].default_value = 1000. if L < .1 else (1000. if ks == 1. else 1.)
    def nz(s, d, ds, off): q = N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = s; q.inputs['Detail'].default_value = d; q.inputs['Distortion'].default_value = ds; a = N('ShaderNodeVectorMath'); a.inputs[1].default_value = off; nt.links.new(mp.outputs[0], a.inputs[0]); nt.links.new(a.outputs[0], q.inputs['Vector']); return q.outputs[0]
    def mt(op, a, b, c=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    A = nz(sc * .9, 4, 1.0, (3, 7, 1)); B = nz(sc * 1.5, 4, 1.3, (9, 2, 5)); ri = lambda x, w: mt('MAXIMUM', mt('SUBTRACT', 1., mt('MULTIPLY', mt('ABSOLUTE', mt('SUBTRACT', x, .5), None), w)), 0.)
    v = mt('ADD', mt('ADD', mt('MULTIPLY', ri(A, 16.), .55), mt('MULTIPLY', ri(B, 20.), .16)), mt('MULTIPLY', mt('SUBTRACT', nz(sc * .8, 2, .3, (1, 1, 8)), .3), 1.05)); cr = N('ShaderNodeValToRGB'); el_ = cr.color_ramp.elements; nt.links.new(v, cr.inputs[0]); st = [(0, '#1a0650'), (.22, '#4a18a8'), (.42, '#7a34e0'), (.62, '#b46cff'), (.82, '#ecb4ff'), (1, '#fff0ff')]
    while len(el_) < len(st): el_.new(.5)
    for _ in (0, 1):
        for e_, (x, c) in zip(el_, st): e_.position = x; e_.color = (*[(int(c[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    nt.links.new(cr.outputs[0], pb_.inputs['Base Color']); BAKE[m.name]['color'] = cr.outputs[0]
def X_(u, v, y): return q2(u, v, y)[0]
def ip(z, T):
    for (z0, y0), (z1, y1) in zip(T, T[1:]):
        if z0 >= z >= z1: return y0 + (y1 - y0) * (z0 - z) / (z0 - z1)
    return T[0][1] if z > T[0][0] else T[-1][1]
WF = [(62, 14.5), (45, 15), (32, 16.6), (27, 19.2), (12, 19.2), (-14, 19.2), (-21, 17), (-27, 13)]; fF = lambda z: ip(z, WF)     # front housing / receiver wall
WL = [(63.6, 9.2), (61.6, 12.2), (47, 19), (43, 19.3), (40.6, 17)]; fL = lambda z: ip(z, WL)                                         # sloping top slab
WC = [(20, 19), (17, 22), (12, 23), (-9, 23), (-17, 21.8), (-25, 18.6), (-32, 13.6), (-37, 8), (-40, 3), (-41, .1)]; fC = lambda z: ip(z, WC)
CI = lambda k, ou, ov, L: [(ou + x / k, ov + y / k) for x, y in L]
c1_ = lambda L: CI(3.75, 0, 180, L); c2_ = lambda L: CI(4.75, 420, 180, L); c3_ = lambda L: CI(4.167, 800, 130, L); c4_ = lambda L: CI(5., 990, 40, L); c5_ = lambda L: CI(3.65, 1180, 250, L); c6_ = lambda L: CI(7.89, 330, 260, L)
def bodyw(P, W, z0, z1, m): H = [(ip(z, W), z) for z in np.arange(z0, z1 + .01, 1.5)]; X = [x for x, _ in P]; return cut(xprism(sec2(H), min(X) - 2, max(X) + 2, M[m]), yp(P, -70, 70, M[m]), op='INTERSECT')
def strip_(T, L, w, h, m):                                                                                  # one continuous raised inlay laid on the real wall, triangular section
    H = [];
    for u, v in L:
        A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
        if q[0]: H.append((q[0], q[1] if q[1].dot(A_ - B_) > 0 else -q[1]))
    out = []; run = H[:1]
    for a, b in zip(H, H[1:]):
        if abs(a[0].y - b[0].y) > max(1.2, .9 * (a[0] - b[0]).length): out.append(run); run = [b]
        elif (a[0] - b[0]).length > .05: run.append(b)
    V = []; F = []
    for run in out + [run]:
        n = len(run)
        if n < 2: continue
        o_ = len(V)
        for i, (c, nn) in enumerate(run):
            d = (run[min(i + 1, n - 1)][0] - run[max(i - 1, 0)][0]).normalized(); s = nn.cross(d); s.normalize(); V += [c + s * w - nn * .14, c + nn * h, c - s * w - nn * .14]
        for i in range(n - 1): a = o_ + i * 3; F += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
        F += [(o_, o_ + 2, o_ + 1), (o_ + n * 3 - 3, o_ + n * 3 - 2, o_ + n * 3 - 1)]
    if not V: return []
    R_ = []
    for s in BOTH: R_.append(mat(_mesh('inl', [(x.x, s * x.y, x.z) for x in V], [f if s > 0 else f[::-1] for f in F], M[m]), M[m]))
    return R_
def on(p, T, P, w, m, h=.22, k=1, S=BOTH):
    Q = [];
    for a, b in zip(P, P[1:]): n = max(1, int(math.dist(a, b) / 9)); Q += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    p += strip_(T, Q + [P[-1]], w * 1.15, h, m)
def inl(p, T, L, r=.3, m='bgl', h=.2, n=3): p += strip_(T, cr_(L, n), r * 1.15, h, m)
def hatch(p, P, T, st, w, m, sl=.8, h=.22):
    U = [u for u, _ in P]; W = [v for _, v in P]
    for d in (1, -1):
        for c in np.arange(min(W) - 80, max(W) + 80, st):
            run = []
            for u in list(np.arange(min(U), max(U) + 1, 1.5)) + [1e6]:
                q = (u, c + d * (u - min(U)) * sl)
                if u < 1e5 and inpoly(P, *q): run.append(q)
                else:
                    if len(run) > 1: on(p, T, [run[0], run[-1]], w, m, h)
                    run = []
def octg(w, h, c, zc): return [(w, zc + h - c), (w - c, zc + h), (-w + c, zc + h), (-w, zc + h - c), (-w, zc - h + c), (-w + c, zc - h), (w - c, zc - h), (w, zc - h + c)]
def plasma(P, fy, seed, G, n=5, r=.55, S=BOTH):                                                              # storm behind glass: branching bolts that follow a wall, plus soft white-pink knots
    R = random.Random(seed); X = [x for x, _ in P]; Z = [z for _, z in P]; x0, x1, z0, z1 = min(X), max(X), min(Z), max(Z); T = []
    for k in range(n):
        x, z = R.uniform(x0, x1), R.uniform(z0, z1); d = R.choice((-1, 1)); L = []; st = max(1.6, (x1 - x0) / 26)
        for i in range(22):
            if inpoly(P, x, z): L.append((x, z))
            elif len(L) > 2: break
            else: L = []
            x += d * st * R.uniform(.5, 1.2); z += R.uniform(-1, 1) * st * .9 + (.5 * (z0 + z1) - z) * .12
        if len(L) > 2: T += [([(a, s * fy(b), b) for a, b in L], r * R.uniform(.5, 1.3)) for s in S]
    for L, w in T[::2] + T[1::2]: G.append(tubes([L], w * .55, M['vio'], 4))
def knots(*a, **k): pass
import mathutils
def rotx(o, a, zc):                                                                                         # turn about the cylinder axis
    c = Vector(at3(0, 0, zc)); d = (Vector(at3(1, 0, zc)) - c).normalized(); R = mathutils.Matrix.Translation(c) @ mathutils.Matrix.Rotation(a, 4, d) @ mathutils.Matrix.Translation(-c); o.data.transform(R); return o
def cyl_line(p, L, r, zc, w, m, n=4):                                                                       # line laid on a round tube, both flanks
    Q = []
    for u, v in cr_(L, n):
        y = r * .8
        for _ in range(40): x, z = q2(u, v, y); y = .5 * y + .5 * math.sqrt(max(.2, r * r - (z - zc) ** 2))
        Q.append((x, y, z))
    p.append(tubes([[(x, s * y, z) for x, y, z in Q] for s in BOTH], w, M[m], 4))
def screw_(p, u, v, Y, r): disk(p, u, v, Y, [(-1.2, 0), (-1.2, r), (.3, r), (.3, r * .82), (0, r * .78), (0, 0)], 'bsl', 32); disk(p, u, v, Y, [(0, 0), (0, r * .74), (.35, r * .66), (.35, 0)], 'bkk', 32); disk(p, u, v, Y + .3, [(0, 0), (0, r * .34), (.12, r * .34), (.12, 0)], 'bsl', 6)

_ax1 = axl
def axl(c, d, L, m, n=40): d = Vector(d).normalized(); return _ax1(c, tuple(d), L, m, n) if abs(d[0]) < .985 or abs(d[0]) > .99999 else _axl0(c, tuple(d), L, m, n)
SS = lambda L: [((246 - u) * 1.129, (136.5 - v) * 1.129) for u, v in L]                                      # dimensioned side sheet -> mm
Q_ = lambda L, Y: [q2(q[0], q[1], q[2] if len(q) > 2 else Y) for q in L]
def rmp(x, T):                                                                                              # smooth table look-up, x falling from muzzle to rear
    if x >= T[0][0]: return T[0][1]
    for (a, p), (b, q) in zip(T, T[1:]):
        if a >= x >= b: t = (a - x) / (a - b); return p + (q - p) * t
    return T[-1][1]
def burnt(n, st, amp=26, sc=.022, blot=.5):                                                                 # heat-stained metal: colour runs along the bore, pushed about by noise
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); o0 = Vector(at3(0, 0, 0)); d = Vector(at3(1, 0, 0)) - o0; L = d.length; d = d.normalized(); k = 1000. if L > .1 else 1.
    ge = N('ShaderNodeNewGeometry'); sc_ = N('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; nt.links.new(ge.outputs['Position'], sc_.inputs[0]); sc_.inputs['Scale'].default_value = k / L; sb = N('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; nt.links.new(sc_.outputs[0], sb.inputs[0]); sb.inputs[1].default_value = tuple(o0 / L)
    dt = N('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; nt.links.new(sb.outputs[0], dt.inputs[0]); dt.inputs[1].default_value = tuple(d)
    def nz(s, dd, ds): q = N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = s; q.inputs['Detail'].default_value = dd; q.inputs['Distortion'].default_value = ds; nt.links.new(sb.outputs[0], q.inputs['Vector']); return q.outputs[0]
    def mt(op, a, b, c=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    x0, x1 = st[0][0], st[-1][0]; v = mt('ADD', dt.outputs['Value'], mt('MULTIPLY', mt('SUBTRACT', nz(sc, 5, .6), .5), amp * 4.)); v = mt('DIVIDE', mt('SUBTRACT', v, float(x0)), float(x1 - x0)); v = mt('ADD', v, mt('MULTIPLY', mt('SUBTRACT', nz(sc * 5, 4, .4), .5), .02))
    cr = N('ShaderNodeValToRGB'); el_ = cr.color_ramp.elements; nt.links.new(v, cr.inputs[0]); S_ = [((x - x0) / (x1 - x0), c) for x, c in st]
    while len(el_) < len(S_): el_.new(.5)
    for _ in (0, 1):
        for e_, (x, c) in zip(el_, S_): e_.position = x; e_.color = (*[(int(c[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    mx_ = N('ShaderNodeMixRGB'); mx_.blend_type = 'MULTIPLY'; mx_.inputs[0].default_value = blot; r2 = N('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position = .36; r2.color_ramp.elements[0].color = (.12, .11, .11, 1); r2.color_ramp.elements[1].position = .58; r2.color_ramp.elements[1].color = (1, 1, 1, 1); nt.links.new(nz(sc * 1.4, 5, .9), r2.inputs[0]); nt.links.new(cr.outputs[0], mx_.inputs[1]); nt.links.new(r2.outputs[0], mx_.inputs[2]); nt.links.new(mx_.outputs[0], pb_.inputs['Base Color']); BAKE[m.name]['color'] = mx_.outputs[0]
def skn(name, G_, m, th, closed=0):                                                                         # skin from a grid of rows (y,z sections at x) with real thickness th inward
    n = len(G_); k = len(G_[0]); A = np.array([[tuple(p) for p in r] for r in G_], float); dx = np.gradient(A, axis=0); ds = np.gradient(A, axis=1); N_ = np.cross(dx, ds); N_ /= np.linalg.norm(N_, axis=2)[..., None] + 1e-9
    c = A.mean(1)[:, None, :]; sg = np.sign((N_ * (A - c)).sum(2).mean()) or 1; B = A - N_ * sg * th; V = [tuple(at3(*p)) for p in A.reshape(-1, 3)] + [tuple(at3(*p)) for p in B.reshape(-1, 3)]; o_ = n * k; F = []
    for i in range(n - 1):
        for j in range(k - 1): a, b, c_, d = i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j; F += [(a, b, c_, d), (a + o_, d + o_, c_ + o_, b + o_)]
    for j in range(k - 1): F += [(j, j + o_, j + 1 + o_, j + 1), ((n - 1) * k + j, (n - 1) * k + j + 1, (n - 1) * k + j + 1 + o_, (n - 1) * k + j + o_)]
    for i in range(n - 1): F += [(i * k, (i + 1) * k, (i + 1) * k + o_, i * k + o_), (i * k + k - 1, i * k + k - 1 + o_, (i + 1) * k + k - 1 + o_, (i + 1) * k + k - 1)]
    o = mat(_mesh(name, V, F, M[m]), M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
def vst(T, L, W, h, m, S=BOTH):                                                                             # conforming strip, width W(t) along its length, both flanks
    n = max(3, int(sum(math.dist(a, b) for a, b in zip(L, L[1:])) / 3.2)); A = np.array(L, float); d = np.r_[0, np.cumsum(np.hypot(*(A[1:] - A[:-1]).T))]; H = []
    for t in np.linspace(0, 1, n):
        u, v = np.interp(t * d[-1], d, A[:, 0]), np.interp(t * d[-1], d, A[:, 1]); A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
        if q[0]: H.append((q[0], q[1] if q[1].dot(A_ - B_) > 0 else -q[1], W(t)))
    if len(H) < 3: return []
    V = []; F = []; k = 5
    for i, (c, nn, w) in enumerate(H):
        d_ = H[min(i + 1, len(H) - 1)][0] - H[max(i - 1, 0)][0]; nn = (H[max(i - 1, 0)][1] + nn + H[min(i + 1, len(H) - 1)][1]).normalized(); s = nn.cross(d_.normalized()); s.normalize(); up = Vector(at3(0, 0, 1)) - Vector(at3(0, 0, 0)); 
        for e in (1, .6, 0, -.6, -1):
            p0 = c + s * w * e; q = T.ray_cast(p0 + nn * 6, -nn, 14); g = q[0] if q[0] else p0; V.append(g + nn * (h * (1 - e * e * .9) - (.12 if abs(e) == 1 else 0)))
    for i in range(len(H) - 1): F += [(i * k + j, i * k + j + 1, i * k + k + j + 1, i * k + k + j) for j in range(k - 1)]
    return [mat(_mesh('vs', [(x.x, s * x.y, x.z) for x in V], [f if s > 0 else f[::-1] for f in F], M[m]), M[m]) for s in S]
def rim_(p, T, L, w, m):
    Q = []
    for u, v in L:
        A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
        if q[0]: Q.append(q[0])
    for s in BOTH: o = tubes([[(0, 0, 0), (1, 0, 0)]], w, M[m], 6); bpy.data.objects.remove(o)
    k_ = (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))); O = Vector(at3(0, 0, 0)); inv = lambda P: (P - O).dot(k_) / k_.length_squared
    J_ = Vector(at3(0, 1, 0)) - O; K_ = Vector(at3(0, 0, 1)) - O; P = [(inv(q), (q - O).dot(J_) / J_.length_squared, (q - O).dot(K_) / K_.length_squared) for q in Q]
    for s in BOTH: p.append(tubes([[(x, s * y, z) for x, y, z in P]], w, M[m], 8))
RT = 34.5
def cyp(u, v, r=RT):                                                                                        # point of the tube under a photo pixel (near side)
    y = r * .8
    for _ in range(60): x, z = q2(u, v, y); y = .5 * y + .5 * math.sqrt(max(.2, r * r - z * z))
    return x, y, z
def slot_(x0, x1, a, w, r0, r1, m, S=BOTH):                                                                 # radial stadium cutter / filler at angle a (0 = side, +90 = top)
    O = []
    for s in S:
        e = (0, s * math.cos(a), math.sin(a)); t = (0, -s * math.sin(a), math.cos(a)); P = [(x0 - w + w * math.cos(b), w * math.sin(b)) for b in np.linspace(-math.pi / 2, math.pi / 2, 7)] + [(x1 + w + w * math.cos(b), w * math.sin(b)) for b in np.linspace(math.pi / 2, 1.5 * math.pi, 7)]
        O.append(hull3([(x, e[1] * r + t[1] * h, e[2] * r + t[2] * h) for x, h in P for r in (r0, r1)], M[m]))
    return O
SL_ = [((960, 262), (1040, 257), 3.4, .55), ((992, 289), (1048, 284), 4.4, .8), ((984, 315), (1040, 309), 3.4, .5), ((1121, 279), (1168, 276), 4.2, .78), ((1225, 243), (1271, 240), 3.6, .6), ((1252, 268), (1280, 266), 4.0, .4), ((1225, 294), (1268, 289), 3.4, .85)]
def sld(p, P, Y, w, m, b=1.2, r=0, segs=1): Q = rcm(Q_(P, Y), r) if r else Q_(P, Y); p.append(bevel(tidy(yp(Q, -w, w, M[m])), b, segs, 24)); return p[-1]
def slb(p, P, Y, y0, y1, m, b=1., r=0, S=BOTH, segs=1, cuts=()):
    Q = rcm(Q_(P, Y), r) if r else Q_(P, Y)
    for s in S: o = yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), M[m]); o = cut(o, *[yp(Q_(c, Y), -90, 90, M[m]) for c in cuts]) if cuts else o; p.append(bevel(tidy(o), b, segs, 24))
def rod(p, a, b, r, m, S=BOTH, n=16): A, B = q3(*a), q3(*b); L = math.dist(A, B); p += [rl(axl((A[0], s * A[1], A[2]), (B[0] - A[0], s * (B[1] - A[1]), B[2] - A[2]), [(0, 0), (0, r), (L, r), (L, 0)] if not isinstance(r, list) else [(t * L, q) for t, q in r], M[m], n)) for s in S]
def bolt_(p, u, v, Y, r, m='lst', S=BOTH):
    x, z = q2(u, v, Y); p += [rl(axl((x, s * Y, z), (0, s, 0), L, M[mm], n)) for s in S for L, mm, n in (([(-1, 0), (-1, r * 1.3), (.35, r * 1.3), (.35, r), (.1, r), (.1, 0)], 'kkk', 24), ([(0, 0), (0, r * .95), (.9, r * .9), (1.2, r * .7), (1.2, r * .42), (.6, r * .4), (.6, 0)], m, 24))]
def crv(P, C, Y, n=5):                                                                                     # traced outline, smooth between the points listed as corners
    P = [(q[0], q[1], q[2] if len(q) > 2 else Y) for q in P]; C = sorted(C); out = []
    for a, b in zip(C, C[1:] + [C[0] + len(P)]):
        run = [P[i % len(P)] for i in range(a, b + 1)]; out += [tuple(q) for q in (cr3(run, n, False) if len(run) > 2 else run)][:-1]
    return Q_(out, Y)
def boltn(p, T, u, v, r, m='lst'):
    c, n = hit2(T, u, v); p += [rl(axl((c[0], s * c[1], c[2]), (n[0], s * n[1], n[2]), L, M[k], 24)) for s in BOTH for L, k in (([(-1, 0), (-1, r * 1.3), (.35, r * 1.3), (.35, r), (.1, r), (.1, 0)], 'kkk'), ([(0, 0), (0, r * .95), (.8, r * .9), (1.1, r * .7), (1.1, r * .42), (.6, r * .4), (.6, 0)], m))]
def soft(o, vox=1.5, it=10, keep=.16):                                                                           # melt a hard loft into one smooth cast shape
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m.use_smooth_shade = True
    m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = it
    m = o.modifiers.new('d', 'DECIMATE'); m.ratio = keep
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); mt = list(o.data.materials); o.modifiers.clear(); o.data = me
    if not me.materials: [me.materials.append(k) for k in mt]
    for f in me.polygons: f.use_smooth = True; f.material_index = 0
    return o
def _bas(): O = Vector(at3(0, 0, 0)); return O, [Vector(at3(*e)) - O for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
def mm_(P): O, B = _bas(); d = P - O; return tuple(d.dot(b) / b.length_squared for b in B)
def ymap(o, f):
    O, B = _bas()
    for v in o.data.vertices: d = v.co - O; x, y, z = (d.dot(b) / b.length_squared for b in B); v.co = O + B[0] * x + B[1] * f(x, y, z) + B[2] * z
    return o
def hit2(T, u, v):
    A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized()); O, B = _bas(); n = q[1] if q[1].dot(A_ - B_) > 0 else -q[1]; n = np.array([n.dot(b) / b.length for b in B]); return np.array(mm_(q[0])), n
def pad_(p, T, P, m, h=1.2, S=BOTH, b=.3):                                                                # flat plate laid on whatever wall is under the photo outline
    H = [hit2(T, u, v) for u, v in P]; n = np.mean([k for _, k in H], 0); n /= np.linalg.norm(n)
    for s in S: o = hull3([(q[0], s * q[1], q[2]) for c, _ in H for q in (c - n * .8, c + n * h)], M[m]); p.append(bevel(tidy(o), b, 1, 24) if b else o)
def tab(x, T): return rmp(x, T)
CR = [(-350, 37.4), (-357, 44.6), (-364.5, 52.6), (-370, 54), (-391, 54.3), (-435, 54.5), (-450, 55.4), (-473, 59.4), (-496, 64.7), (-535, 70.6), (-567, 74.6), (-600, 73), (-640, 69), (-676, 65), (-721, 62), (-767, 54.8), (-814, 45), (-863, 37.3), (-913, 32.3), (-965, 28.6), (-980, 26.5), (-988, 22.5)]
def arch(x, w, zr, zc, e=1.75, k=44, dn=None):
    L = [(x, w * math.copysign(abs(math.cos(a)) ** (2 / e), math.cos(a)), zr + (zc - zr) * abs(math.sin(a)) ** (2 / e)) for a in np.linspace(0, math.pi, k)]; return ([(x, w, dn)] if dn is not None else []) + L + ([(x, -w, dn)] if dn is not None else [])
HWT = [(-350, 31), (-357, 32.4), (-364, 33), (-465, 33), (-493, 30.6), (-531, 26), (-571, 19), (-600, 15), (-640, 13)]; HRT = [(-350, 27), (-364, 27), (-408, 27.6), (-443, 31), (-465, 36), (-493, 47), (-531, 61.6), (-571, 70), (-600, 68.4), (-640, 64)]
def facet(x, w, zr, zc, cr=.62, sh=.34, n=7, it=2):                                                         # side wall, 45-degree shoulder, nearly flat crown; corners just softened
    h = zc - zr; Q = [(w, zr), (w, zr + sh * h), (w * cr, zc - .13 * h), (0, zc)]; H = []
    for a, b in zip(Q, Q[1:]): H += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    F = H + [(0, zc)] + [(-y, z) for y, z in H[::-1]]
    for _ in range(it): F = [F[0]] + [((a[0] + 2 * b[0] + c[0]) / 4, (a[1] + 2 * b[1] + c[1]) / 4) for a, b, c in zip(F, F[1:], F[2:])] + [F[-1]]
    return [(x, y, z) for y, z in F]
def hoodf(x, g=0): return facet(x, rmp(x, HWT) + g, rmp(x, HRT), rmp(x, CR) + g)
CZR = [(-460, 40.6), (-468, 42.2), (-516, 50.3), (-555, 56), (-612, 55.6), (-648, 53)]
def canf(x, g=0): return arch(x, 29.4 + g, rmp(x, CZR), rmp(x, CR) - 2 + g, 2.1)
SWT = [(-636, 28.4), (-700, 27.6), (-760, 25), (-830, 22), (-900, 19.6), (-960, 18.4), (-980, 17), (-988, 14.6)]
def shf(x, g=0): zc = rmp(x, CR) + g; w = rmp(x, SWT) + g; L = facet(x, w, min(26, zc - 14), zc, .58, .3); t = min(26, zc - 14); Z = [-12 + (t + 12) * i / 6 for i in range(6)]; return [(x, w, z) for z in Z] + L + [(x, -w, z) for z in Z[::-1]]
def conf(p, fn, xs, g, P, Y, m, th=1.2): p.append(rl(cut(skn('cf', [fn(x, g) for x in xs], m, th), yp(Q_(P, Y), -90, 90, M[m]), op='INTERSECT')))
AX = -1.2; RS = 22.8
def cy2(u, v, r=RS):
    y = r * .8
    for _ in range(60): x, z = q2(u, v, y); y = .5 * y + .5 * math.sqrt(max(.2, r * r - (z - AX) ** 2))
    return x, y, z
def ang_(u, v, r=RS): x, y, z = cy2(u, v, r); return x, math.atan2(z - AX, y)
def rslot(x0, x1, a, w, r0, r1, m, S=BOTH):
    O = slot_(x0, x1, a, w, r0, r1, m, S); dz = Vector(at3(0, 0, AX)) - Vector(at3(0, 0, 0)); [o.data.transform(mathutils.Matrix.Translation(dz)) for o in O]; return O
def screwz(p, c, d, r, m='lss'):
    p.append(rl(axl(c, d, [(0, 0), (0, r), (r * .4, r * .94), (r * .5, r * .7), (r * .5, 0)], M[m], 14))); p.append(rl(axl(c, d, [(r * .4, 0), (r * .4, r * .42), (r * .56, r * .4), (r * .56, 0)], M['kkk'], 6)))
def loftc(rows, m):
    k = len(rows[0]); V = [tuple(q) for r in rows for q in r]; n = len(rows); F = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k)] + [tuple(range(k))[::-1], tuple(range((n - 1) * k, n * k))]
    o = mesh_('lc', V, F, M[m]); import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def sup(w, zt, zb, e, k=40): zc, h = (zt + zb) / 2, (zt - zb) / 2; return [(w * math.copysign(abs(math.cos(a)) ** (2 / e), math.cos(a)), zc + h * math.copysign(abs(math.sin(a)) ** (2 / e), math.sin(a))) for a in np.linspace(0, 2 * math.pi, k, endpoint=False)]
KS = 1.7; Xs_ = lambda u: (u - 945) * KS; Zs_ = lambda v: (523 - v) * KS; XZ = lambda L: [(Xs_(u), Zs_(v)) for u, v in L]
px = lambda u, v, Y: q2(u, v, Y)[0]; pz = lambda u, v, Y: q2(u, v, Y)[1]
octs = lambda w, zt, zb, ct, cb: [(w - ct, zt), (w, zt - ct), (w, zb + cb), (w - cb, zb), (cb - w, zb), (-w, zb + cb), (-w, zt - ct), (ct - w, zt)]
def xp_(p, sec, x0, x1, m, b=1., segs=1): p.append(bevel(tidy(xprism(sec, min(x0, x1), max(x0, x1), M[m])), b, segs, 24)); return p[-1]
def dark(p, P, Y, d=.5, m='kkk', S=BOTH):
    for s in S: p.append(yp(Q_(P, Y), min(s * (Y - 1.2), s * (Y + d)), max(s * (Y - 1.2), s * (Y + d)), M[m]))
def arc(G, L, r=.7, m='vio', S=BOTH, n=5):                                                                  # free lightning: points (u, v, Y), thin at both ends
    P = cr3([(a, b, c) for a, b, c in L], n, False); k = len(P)
    for s in S:
        Q = [q3(*q) for q in P]; Q = [(x, s * y, z) for x, y, z in Q]
        for a, b, w in ((0, k // 5 + 1, .5), (k // 5, k - k // 5, 1), (k - k // 5 - 1, k, .5)):
            if len(Q[a:b]) > 1: G.append(tubes([Q[a:b]], r * w, M[m], 6))
def txt(p, T, L, w=.55, m='wht'):                                                                          # tiny stamped lines: broken strokes, no readable words
    R = random.Random(len(L) * 7 + int(L[0][0][0]))
    for (a, b), (c, d) in L:
        t = 0
        while t < .97: e = min(1, t + R.uniform(.05, .16)); on(p, T, [(a + (c - a) * t, b + (d - b) * t), (a + (c - a) * e, b + (d - b) * e)], w, m, .14); t = e + .035
def build_barrel():
    p = []; o = xprism(octs(28.4, 27.8, -28.4, 8, 8), -41, 3, M['blu']); o = cut(o, axl((3, 0, 0), (-1, 0, 0), [(0, 0), (0, 17), (4, 17), (9, 14), (36, 14), (36, 0)], M['blu'], 40))
    SL = ([(63, 372), (129, 367), (129.6, 388.6), (64.6, 395)], [(65.4, 403), (130.4, 397.4), (131, 418.6), (66.4, 426)])
    o = cut(o, *[yp(Q_(q, 27.4), min(s * 22, s * 34), max(s * 22, s * 34), M['kkk']) for q in SL for s in BOTH]); p.append(bevel(tidy(o), 1.3, 1, 24))
    slb(p, [(58, 359.6), (131, 354), (133.6, 431), (61, 439)], 28.4, 27.4, 29.1, 'mar', .5, cuts=SL)
    for q in SL:
        dark(p, q, 22); slb(p, [(q[3][0], q[3][1] - 2.4), (q[2][0], q[2][1] - 2.4), q[2], q[3]], 26, 21.6, 27, 'ivo', .3)
        slb(p, [(q[0][0] + 20, q[0][1] - .8), (q[0][0] + 23, q[0][1] - 1), (q[3][0] + 23, q[3][1] - 2), (q[3][0] + 20, q[3][1] - 1.8)], 24, 21.6, 24, 'mar', .3)
    for s in BOTH: p.append(hull3([(x, s * y, z) for x in (1.4, -39.6) for y, z in ((21, 27.6), (21.4, 28.4), (28.2, 20.4), (29, 20.8), (18, 18))], M['ivo']))
    p.append(rl(ring((1.5, 0, 0), (-1, 0, 0), [(0, 17.6), (-1, 16.8), (0, 15.6), (6, 13.4), (10, 13.4), (10, 17)], M['slk'], 48))); p.append(rl(ring((-14, 0, 0), (-1, 0, 0), [(0, 14.4), (0, 11), (14, 10), (14, 14.4)], M['kkk'], 40)))
    GLW.append(axl((-27, 0, 0), (-1, 0, 0), [(0, 0), (0, 10.4), (3, 10.4), (3, 0)], M['vio'], 32))
    for i in range(24): a = i * math.pi / 12; GLB_.append(axl((-13.4, 12.2 * math.cos(a), 12.2 * math.sin(a)), (-1, 0, 0), [(0, 0), (0, .7), (1.4, .7), (1.4, 0)], M['tel'], 6))
    B = xp_(p, octs(21, 23.5, -25, 7, 8), -40, -262, 'brl', 1.2); T = tree(B)
    xp_(p, octs(8, 27.4, 21, 1.5, 1), -37, -150, 'blu', .5); xp_(p, octs(9.4, 25.6, 21, 1, 1), -43, -62, 'slk', .4)
    for L in ([(134, 359), (212, 352), (290, 340)], [(139, 382), (146.6, 381), (148.6, 409)], [(152, 414), (164, 388), (187, 366), (207, 364), (228, 384), (252, 404)], [(138, 410), (200, 403), (276, 394)], [(214, 334), (220, 344), (222, 351)]): on(p, T, L, .55, 'kkk', .25)
    pad_(p, T, [(238, 351), (250, 349.6), (251, 368), (243, 369)], 'kkk', .5); pad_(p, T, [(256, 349), (266, 347.6), (266, 362), (258, 363)], 'kkk', .5); pad_(p, T, [(150, 356), (205, 351), (207, 362), (188, 364), (170, 376), (152, 377)], 'mar', .7)
    pad_(p, T, [(142, 415), (196, 409), (196, 424), (143, 430)], 'brl', 1.); p.append(rl(axl((-60, 0, 0), (1, 0, 0), [(0, 0), (0, 26), (4, 27), (7, 26), (7, 0)], M['kkk'], 8))) if 0 else None
    for L in ([(152, 372), (163, 361), (180, 353), (190, 347), (199, 345), (206, 351), (217, 358), (230, 361), (250, 357), (270, 351), (291, 355)], [(158, 414), (163, 394), (172, 381), (184, 375), (196, 373), (206, 379), (220, 382), (238, 377), (255, 369), (272, 366), (290, 367)], [(178, 430), (190, 415), (206, 406), (230, 396), (250, 385), (266, 380), (280, 379)], [(206, 429), (232, 417), (252, 408), (266, 398), (277, 395)], [(162, 344), (176, 339), (188, 331), (208, 330), (218, 340), (232, 345), (262, 338), (290, 341)]): on(GLW, T, cr_(L, 3), .95, 'vio', .8)
    for L in ([(212, 350), (232, 345), (262, 338), (291, 344)], [(200, 397), (232, 386), (262, 372), (291, 366)], [(196, 352), (186, 362), (170, 368)]): on(GLB_, T, cr_(L, 3), .7, 'tel', .5)
    for L in ([(200, 346, 18), (212, 326, 12), (240, 330, 13), (290, 330, 16)], [(205, 322, 6), (230, 320, 8), (262, 316, 12), (290, 330, 18)]): arc(GLW, L, .6)
    return J('Barrel', p)
def build_collar():
    O = [(21, 47), (31, 32), (31, -17), (35, -21), (35, -45), (22, -53.5)]; I = [(18.6, 42), (26, 30), (26, -17), (30, -21), (30, -42), (20, -48)]; p = []; x0 = px(280, 440, 35) + 1; x1 = px(503, 300, 22) - 1
    P = Q_([(292, 270, 31), (346, 270, 31), (353, 297, 27), (420, 293, 24), (500, 288, 22), (503, 289, 22), (503, 300, 22), (470, 306, 24), (435, 322, 27), (400, 343, 29), (372, 366, 31), (354, 387, 31), (343, 405, 31), (341, 415, 33), (343.6, 467, 35), (343, 490, 35), (281, 500, 35), (278.6, 416, 35), (278, 387, 31), (293, 363, 31), (292, 322, 31), (287, 306, 31)], 31)
    o = cut(xprism(sec2(O), x1, x0, M['red']), xprism(sec2(I), x1 - 4, x0 + 4, M['kkk'])); o = cut(o, yp(P, -80, 80, M['red']), op='INTERSECT'); xr = px(350, 292, 20); o = cut(o, bx(x1 - 5, xr, -17.4, 17.4, 30, 70, M['red'], 0)); C = bevel(tidy(o), .9, 1, 26); p.append(C); T = tree(C)
    xp_(p, sec2([(17, 45), (24, 34), (24, 30), (12, 30)]), xr + 2, px(292, 300, 26) - 4, 'olv', .5); xp_(p, octs(15, 49, 43, 2, 1), xr + 3, px(292, 296, 21) - 3, 'olv', .6)
    for L in ([(314, 312), (346, 309), (350, 325), (355, 324), (356, 316), (379, 313.6), (381, 328), (387, 328), (388, 344)], [(314, 312), (318, 360), (293, 363)], [(279, 387), (341, 380)], [(341, 380), (341, 374), (348, 373)], [(280, 414), (296, 412), (299, 428), (304, 428), (305, 418), (328, 415), (330, 427)], [(402, 340), (402, 319), (432, 316)]): on(p, T, L, .6, 'kkk', .22)
    for a, b in ((448, 440), (454.6, 446.6)): on(p, T, [(284, a), (339, b)], 1.1, 'kkk', .5)
    for u, v in ((386, 303.6), (401, 303), (416, 302), (446, 300), (460, 299)): pad_(p, T, [(u - 3, v - 1.6), (u + 3, v - 2), (u + 3, v + 1.4), (u - 3, v + 1.8)], 'kkk', .4, b=0)
    pad_(p, T, [(426, 298), (435, 297.4), (435, 306), (427, 306.6)], 'mar', 1.); pad_(p, T, [(489, 291), (498, 290.4), (498, 297), (490, 297.6)], 'mar', 1.); boltn(p, T, 315, 444, 2.4, 'slk'); boltn(p, T, 357, 337, 1.4, 'slk')
    pad_(p, T, [(295, 316), (312, 314), (315, 356), (296, 359)], 'red', .8); pad_(p, T, [(283, 419), (294, 418), (296, 434), (284, 436)], 'olv', .8)
    xp_(p, sec2([(20, -26), (28, -28), (30, -40), (19, -49)]), px(330, 450, 30), px(290, 450, 30), 'kkk', .6)
    N = [(212, 443), (246, 439), (290, 434), (290, 466), (250, 465), (214, 472.4)]; sld(p, N, 8, 8, 'mar', 1.4); slb(p, [(217, 446), (243, 443), (243, 462), (217, 468)], 8, 7.6, 8.9, 'red', .4); sld(p, [(208, 446), (214, 445), (214, 470), (208, 468)], 5, 5.4, 'kkk', .6)
    arc(GLW, [(208, 453, 9), (222, 447, 9.6), (234, 450, 9.6), (246, 459, 9.6), (260, 455, 16), (268, 440, 24), (273, 424, 29), (279, 418, 34)], .8); arc(GLW, [(248, 434, 17), (252, 425, 19), (256, 421, 19)], .5)
    return J('Collar', p)
def build_tube():
    ZC = 5; p = []; xe = px(692, 330, 10); o = rl(axl((-190, 0, ZC), (-1, 0, 0), [(0, 0), (0, 23.6), (-190 - px(440, 330, 24), 23.6), (-190 - px(440, 330, 24) + .6, 24.8), (-190 - xe - 17, 24.8), (-190 - xe - 9, 23.6), (-190 - xe - 4, 20.6), (-190 - xe, 15), (-190 - xe, 0)], M['red'], 14)); p.append(o); T = tree(o)
    p.append(rl(axl((-150, 0, ZC), (-1, 0, 0), [(0, 0), (0, 22), (75, 22), (75, 0)], M['brl'], 14)))
    p.append(rl(ring((xe + 1, 0, ZC), (-1, 0, 0), [(0, 23.6), (3, 21.8), (5.4, 17), (5.4, 12), (0, 12)], M['kkk'], 28))); xp_(p, octs(7, 31.6, 26, 1.2, 1), px(500, 303, 8), px(668, 300, 8), 'mar', .5)
    for L in ([(533, 352), (533, 343), (580, 339), (644, 332.6), (645, 343)], [(611, 339), (612, 318), (613, 303)], [(618, 338), (619, 316), (620, 303)], [(404, 344), (420, 331), (428, 332)], [(414, 353), (455, 348), (466, 360)], [(676, 306), (684, 322), (685, 345)], [(500, 337), (532, 334)]): on(p, T, L, .55, 'kkk', .25)
    for q in ([(650, 334), (670, 332), (670, 341), (653, 343)], [(674, 329), (682, 328), (682, 343), (675, 344)], [(471, 334), (479, 333), (481, 346), (473, 347)], [(484, 332), (490, 331), (492, 345), (486, 346)], [(554, 322), (558, 321.6), (558, 332), (554, 332.4)]): pad_(p, T, q, 'kkk', .45)
    pad_(p, T, [(538, 346), (606, 341), (607, 350), (538, 356)], 'red', 1.); pad_(p, T, [(560, 318), (606, 314), (606, 328), (560, 332)], 'mar', .6)
    x1 = px(752, 330, 22); p.append(rl(axl((xe + 4, 0, ZC), (-1, 0, 0), [(0, 0), (0, 18.6), (xe + 4 - x1, 18.6), (xe + 4 - x1, 0)], M['kkk'], 24))); p.append(spring(xe - 5, xe - 28, ZC, 18.4, 7, 1.3, 'cpd'))
    p.append(rl(axl((xe - 31, 0, ZC), (-1, 0, 0), [(0, 0), (0, 21), (3, 23), (12, 23), (12, 25.4), (xe - 31 - x1, 24.6), (xe - 31 - x1, 0)], M['kkk'], 16)))
    for i in range(12): a = i * math.pi / 6 + .26; p.append(bx(xe - 41, xe - 33, -1.6, 1.6, 21, 24.6, M['grd'], 0)); rotx(p[-1], a, ZC) if 0 else p[-1].data.transform((lambda c, d: mathutils.Matrix.Translation(c) @ mathutils.Matrix.Rotation(a, 4, d) @ mathutils.Matrix.Translation(-c))(Vector(at3(0, 0, ZC)), (Vector(at3(1, 0, ZC)) - Vector(at3(0, 0, ZC))).normalized()))
    for L in ([(470, 312), (490, 316), (512, 330), (528, 328)], [(498, 306), (512, 318), (530, 322), (548, 312)], [(560, 340), (572, 322), (590, 314), (606, 324), (624, 326), (634, 316)], [(600, 302), (614, 316), (630, 320), (644, 308), (660, 312), (672, 326)], [(632, 300), (648, 306), (664, 300)], [(660, 330), (670, 318), (680, 308)]): on(GLW, T, cr_(L, 3), .8, 'vio', .7)
    on(GLB_, T, cr_([(500, 337), (520, 326), (536, 316), (556, 306)], 3), 1.3, 'tel', .9)
    arc(GLB_, [(439, 352, 24.6), (452, 341, 27), (464, 322, 27), (479, 308, 24)], 1.4, 'tel'); arc(GLB_, [(357, 371, 30), (374, 368, 27.6), (388, 363, 26), (402, 347, 26.4), (424, 325, 25)], 1.5, 'tel'); arc(GLB_, [(341, 404, 30), (356, 406, 27), (376, 405, 27), (393, 398, 31)], 1.5, 'tel')
    arc(GLB_, [(683, 303, 17), (700, 295, 22), (722, 296, 22), (752, 300, 23), (786, 299, 25), (812, 290, 26), (842, 279, 26)], 1.3, 'tel'); arc(GLB_, [(702, 325, 16), (716, 321, 21), (742, 321, 25)], .7, 'tel'); arc(GLW, [(688, 306, 17), (698, 310, 21), (706, 300, 21), (720, 296, 22)], .5)
    return J('Tube', p)
def build_receiver():
    p = []; xa = px(783, 320, 27); xb = Xs_(596); S_ = [(13, 39), (27, 27), (27, -9), (20, -30)]
    xp_(p, sec2([(12, 36), (25, 26), (25, -14), (19, -31)]), px(741, 330, 25), px(751, 330, 25), 'mar', 1.); xp_(p, sec2([(12, 34), (23, 24), (23, -12), (16, -28)]), px(750, 330, 23), px(760, 330, 23), 'kkk', .6); xp_(p, sec2([(12.4, 37), (26, 26), (26, -11), (20, -20)]), px(759, 330, 26), px(781, 330, 26), 'pur', 1.4)
    R_ = xp_(p, sec2(S_), xa, xb, 'gry', 1.8); T = tree(R_)
    SL = [stad(*q) for q in ()] ; SL = ([(797, 326), (800, 323.6), (828, 320.6), (830, 323), (829, 328), (799, 332)], [(843, 317), (858, 314.4), (860, 317), (860, 325), (857, 327), (843, 328)], [(881, 314), (897, 312), (899, 315), (899, 322), (882, 325.6)])
    slb(p, [(787, 303), (903, 292), (906, 336), (852, 341), (846, 347), (789, 352)], 27, 26.4, 28.6, 'gry', .9, cuts=SL)
    for q in SL: dark(p, q, 27)
    slb(p, [(800, 326.4), (827, 323), (827, 326), (800, 329.6)], 27, 26, 28, 'grd', .4); slb(p, [(846, 319), (856, 317.6), (856, 323.6), (846, 325)], 27, 26, 28.1, 'slk', .4); disk(p, 886, 318, 27.2, [(0, 0), (0, 2), (1, 1.7), (1, 0)], 'slk', 16); slb(p, [(834, 316), (837, 315.6), (837, 331), (834, 331.6)], 28.4, 28, 29.4, 'grd', .3)
    on(p, T, [(800, 301), (811, 313)], .5, 'kkk', .2); on(p, T, [(790, 357), (846, 351), (852, 344), (910, 338)], .7, 'slk', .4)
    U = [(756, 398), (777, 373), (850, 366), (905, 362), (1002, 355), (1002, 372), (925, 383)]; sld(p, U, 25, 25, 'grd', 1.4); T2 = tree(p[-1])
    slb(p, [(781, 376), (915, 366.6), (926, 370), (924, 377), (775, 393)], 25, 24.6, 26.6, 'slk', .7)
    for u, v in ((781, 386), (791.6, 385.6), (804, 384), (888, 377.6), (900, 376)): bolt_(p, u, v, 26.6, 3.6, 'slk')
    slb(p, [(816, 378), (872, 373.4), (878, 378), (858, 381), (818, 386)], 26.6, 26, 27.8, 'grd', .5); bolt_(p, 850, 381.6, 26.6, 2, 'slv')
    sld(p, [(722, 387), (744, 361), (770, 359), (760, 380)], 15, 15, 'kkk', 1.); slb(p, [(728, 385), (746, 364), (756, 363), (741, 383)], 15, 14, 16.6, 'mar', .6)
    F = [(668, 386), (757, 371), (752, 400), (722, 456), (668, 418)]; H = [[(674, 408), (676, 405), (703, 401), (705, 403), (703, 407), (676, 411)], [(720, 401), (722, 398.6), (739, 396), (740, 398), (739, 401), (721, 404)]]; sld(p, [(668, 387), (757, 372), (753, 403), (668, 415)], 11, 11, 'red', 1.2); [dark(p, q, 11) for q in H]; slb(p, [(668, 412), (752, 401), (722, 456), (668, 420)], 17, 8, 17, 'red', 1.3); sld(p, [(672, 400), (752, 388), (748, 402), (722, 448), (674, 416)], 9, 9, 'kkk', .8)
    slb(p, [(676, 390), (748, 377), (747, 380.6), (676, 394)], 11, 10.6, 12.2, 'rdb', .5); slb(p, [(684, 416), (716, 410), (720, 446)], 17, 16.6, 18, 'mar', .5)
    sld(p, [(722, 445), (742, 441), (742, 486), (722, 484)], 18, 18, 'mar', 1.6); slb(p, [(727, 448), (738, 446), (738, 470), (727, 471)], 18, 17.6, 19.2, 'red', .5); bolt_(p, 733, 477, 18.2, 2, 'slk'); xm = px(722, 465, 18); xp_(p, octs(12, -72, -99, 2, 2), xm - 1, xm + 1.4, 'red', .5) if 0 else None
    sld(p, [(722, 486), (739, 484), (739, 501), (733, 517), (720, 520), (716, 512)], 13, 13, 'red', 2.2); bolt_(p, 727, 497.6, 13, 3.4, 'slk')
    arc(GLB_, [(882, 291, 27.6), (866, 297, 28.4), (850, 306, 29), (828, 312, 29)], .9, 'tel'); arc(GLB_, [(906, 324, 30), (899, 329, 29), (893, 334, 28)], .9, 'tel'); arc(GLB_, [(914, 346, 31), (906, 351, 28), (899, 355, 27)], 1., 'tel'); arc(GLB_, [(920, 370, 30), (908, 373, 27), (900, 380, 26)], .9, 'tel'); arc(GLW, [(862, 296, 27.8), (868, 288, 28), (876, 281, 26)], .5); arc(GLW, [(903, 304, 30), (895, 309, 29), (890, 314, 29)], .5); arc(GLB_, [(800, 336, 28.6), (808, 346, 28), (814, 351, 27.6)], .5, 'tel')
    arc(GLW, [(955, 381, 30), (946, 385, 27), (938, 392, 20), (932, 404, 20), (927, 412, 29)], .9); arc(GLB_, [(934, 384, 30), (926, 379, 29), (916, 383, 26)], .8, 'tel'); arc(GLW, [(960, 381, 30), (966, 388, 22), (973, 395, 14)], .7)
    return J('Receiver', p)
def build_cover():
    W_t = [(-330, 21), (-372, 21), (-420, 23.4), (-452, 26), (-500, 28.4), (-560, 29.6), (-625, 29), (-650, 25), (-672, 22.6)]; ZT = [(-330, 49.5), (-372, 50), (-500, 52), (-672, 52.6)]; ZS = [(-330, 40), (-372, 40), (-470, 38), (-540, 35), (-620, 35.4), (-672, 41)]; p = []
    xs = [px(705, 276, 21), -400, -440, -480, -520, -560, -600, -630, -652, px(1077, 250, 22)]; f = lambda g: loftc([[(x, y, z) for y, z in (lambda w, zt, zs: [(12.5 - g * .4, zt - g), (w - g, zs - g * .6), (w - g, -40), (g - w, -40), (g - w, zs - g * .6), (g * .4 - 12.5, zt - g)])(rmp(x, W_t), rmp(x, ZT), rmp(x, ZS))] for x in xs], 'red')
    a = f(0); b = f(4.2); b.data.transform(mathutils.Matrix.Translation(Vector(at3(0, 0, -.6)) - Vector(at3(0, 0, 0)))) ; xe_ = xs[0]
    C_ = Q_([(700, 225, 21), (1085, 225, 22), (1078, 256, 22), (1062, 262, 24), (1042, 271, 27), (1030, 283, 29), (1016, 306, 29), (1000, 331, 29), (971, 382, 29), (927, 384.6, 29), (918, 360, 29), (906, 322, 29), (893, 298, 29), (878, 286, 28), (860, 279.6, 27), (835, 277.6, 25), (780, 280.6, 23), (700, 285, 21)], 29)
    o = cut(a, b); o = cut(o, yp(C_, -90, 90, M['red']), op='INTERSECT'); C = bevel(tidy(o), .9, 1, 26); p.append(C); T = tree(C)
    xp_(p, octs(16, 47, 41, 2, 2), xe_ - 6, -640, 'kkk', .5)
    xp_(p, sec2([(9, 46.4), (13, 43.4), (13, 38.6), (10, 36.4)]), xe_ - 14, Xs_(849), 'red', .8); xp_(p, sec2([(6.6, 47.8), (9.6, 45.4), (9.6, 41)]), xe_ - 4, Xs_(846), 'rdb', .5); xp_(p, octs(10.4, 38, 34, 1, 1), xe_ - 14, Xs_(806), 'kkk', .4)
    xp_(p, octs(11.6, rmp(-420, ZT) + 1.4, 46, 1, 1), -388, -452, 'rdb', .5); xp_(p, octs(11.6, 53.8, 46, 1, 1), -505, -541, 'rdb', .5); xp_(p, octs(11.4, 54, 46, 1, 1), -604, -662, 'rdb', .5)
    for L in ([(730, 264), (734, 281)], [(774, 260), (778, 270), (786, 279)], [(756, 262), (757, 272), (763, 271)], [(990, 246), (997, 257), (1000, 277)], [(893, 293), (908, 291), (910, 297), (914, 296), (913, 288), (928, 286)], [(968, 295), (968, 281), (1000, 277)], [(968, 295), (1012, 292), (1014, 287), (1030, 284)], [(914, 334), (936, 331)], [(1012, 249), (1026, 247), (1036, 268)], [(1012, 249), (1019, 266)], [(900, 270), (908, 280)]): on(p, T, L, .55, 'kkk', .22)
    for u, v in ((807, 265), (817, 264.4), (827, 264), (837, 261), (850, 261.6), (860, 260.6), (870, 260.4), (1040, 250), (1048, 249), (1056, 248), (1064, 246)): boltn(p, T, u, v, 1.1, 'slk')
    pad_(p, T, [(782, 262), (886, 254), (886, 268), (792, 274)], 'red', .7) if 0 else None; pad_(p, T, [(709, 268), (727, 266), (730, 279), (708, 281)], 'red', .9); pad_(p, T, [(971, 283), (1000, 280), (1008, 281), (1006, 290), (972, 293)], 'red', .8)
    pad_(p, T, [(894, 296), (907, 294), (908, 318), (903, 318)], 'red', .8); pad_(p, T, [(1058, 243), (1066, 241), (1072, 252), (1064, 256)], 'slv', .7) if 0 else None
    cu, cv, ax, ay = 952.6, 324.5, 1, 1; E_ = lambda r, t: (cu + r * .7 * math.cos(t), cv + r * 1.0 * math.sin(t) - r * .06 * math.cos(t)); n = 40
    for i in range(n):                                                                                  # winged gear mark
        a, b = [2 * math.pi * k / n for k in (i, i + 1.02)]
        if min(abs(math.sin((a + b) / 2)), 1) < .52: continue
        ro = 26.6 if (i % 5) in (0, 1) else 22.4; pad_(p, T, [E_(18, a), E_(ro, a), E_(ro, b), E_(18, b)], 'wht', .3, b=0)
    for q in ([(937, 311), (944.4, 310.2), (955.4, 336), (952.4, 343)], [(962, 308.4), (968.6, 307.6), (954.8, 343), (951.6, 336)]): pad_(p, T, q, 'wht', .42, b=0)
    for q in ([(917, 304), (936.6, 313.6), (937, 318), (921, 311.6)], [(922.4, 313.4), (936.6, 319.6), (936.6, 324), (927, 320)], [(928, 322), (936.4, 325.6), (936.6, 330), (932, 328)]): pad_(p, T, q, 'wht', .34, b=0); pad_(p, T, [(2 * cu - a, b - (cu - a) * .1) for a, b in q], 'wht', .34, b=0)
    txt(p, T, [((931, 362), (958, 359.6)), ((931, 366.4), (968, 362.6)), ((931, 371), (956, 368.6)), ((931, 375.4), (954, 373))], .8)
    sld(p, [(779, 246, -10), (790, 243, -10), (850, 240, -10), (853, 245), (850, 254), (790, 257)], 11, 11, 'blu', 1.2); slb(p, [(797, 249), (846, 245), (846, 250), (800, 254)], 11, 10.6, 12.2, 'grd', .4); sld(p, [(819, 238.6, -6), (848, 240, -6), (846, 245), (822, 246)], 6, 8, 'kkk', .5)
    rod(p, (775, 243, -9), (852, 239, -9), 2.2, 'cpd'); rod(p, (800, 249, 12), (853, 245, 12), 2.6, 'red')
    for u, v in ((792, 248.6), (806, 248), (831, 247), (849, 246)): rod(p, (u - 2, v + .3, 12), (u + 3, v, 12), 4, 'kkk')
    rod(p, (850, 243.6, 9.6), (930, 239, 9.6), 2, 'cpd')
    return J('Cover', p)
def build_fore():
    p = []; o = yp(Q_([(357, 441), (362, 438), (655, 405), (667, 405), (671, 412), (671, 453), (664, 466), (645, 469), (362, 483), (354, 478), (350, 460)], 27), -27, 27, M['rst']); o = cut(o, xprism(sec2([(24, -29), (27, -33), (27, -56), (14, -84)]), -400, -100, M['rst']), op='INTERSECT'); o = cut(o, *[h for u, v in ((432, 449), (613, 427), (642, 449)) for h in hole(u, v, 27, 4.6, 7, 'kkk')]); R_ = bevel(tidy(o), 2., 2, 24); p.append(R_); T = tree(R_)
    for u, v in ((432, 449), (613, 427), (642, 449)): x, z = q2(u, v, 27); p += [rl(ring((x, s * 26.4, z), (0, s, 0), [(0, 5.8), (1, 5.6), (1, 4.4), (-6, 4.4), (-6, 5.8)], M['slk'], 24)) for s in BOTH]
    on(p, T, [(362, 469), (500, 455), (640, 439), (650, 442), (658, 452), (664, 460)], .7, 'kkk', .3); slb(p, [(366, 445), (420, 440), (420, 456), (366, 464)], 27, 26.6, 27.9, 'rst', .5); slb(p, [(445, 438), (600, 421), (600, 439), (445, 455)], 27, 26.6, 27.9, 'rst', .5); slb(p, [(624, 421), (657, 417), (657, 434), (624, 437)], 27, 26.6, 27.9, 'rst', .5)
    sld(p, [(350, 440), (366, 428), (664, 396), (690, 392), (690, 402), (664, 408), (360, 442)], 20, 20, 'red', 1.); slb(p, [(400, 428), (655, 399), (655, 403), (400, 432)], 20, 19.6, 21.2, 'kkk', .4)
    for u in (458, 463, 551, 556): slb(p, [(u, 424 - (u - 458) * .11), (u + 3, 423.6 - (u - 458) * .11), (u + 3, 429 - (u - 458) * .11), (u, 429.4 - (u - 458) * .11)], 21, 20, 22.6, 'kkk', .3)
    A = [(378, 421), (378, 409), (394, 396), (405, 382), (418, 370), (430, 364), (446, 360), (530, 353), (664, 341), (672, 345), (674.6, 356), (674.6, 389), (668, 394)]; slb(p, A, 31.5, 23, 31.5, 'rdb', 3.); T2 = tree(p[-2])
    slb(p, [(414, 414), (396, 400), (680, 369), (680, 388), (668, 391)], 31, 24, 31, 'red', .5) if 0 else None
    on(p, T2, [(392, 399), (500, 388.4), (674, 369)], .6, 'kkk', .25); on(p, T2, [(383, 409.6), (500, 398), (673, 380)], .5, 'kkk', .22)
    for i in range(34): u = 392 + i * 8.4; v = 399 - (u - 392) * .1062; on(p, T2, [(u, v + 1), (u + .4, v + 19)], .4, 'kkk', .2)
    on(p, T2, [(401, 386.4), (433, 382.6)], .6, 'slv', .25); on(p, T2, [(417, 371), (440, 369.6), (486, 364), (489, 377), (446, 381)], .6, 'slv', .25); boltn(p, T2, 437, 381.6, 3.2, 'red')
    for u, v in ((598, 359), (531, 364), (660, 351)): on(p, T2, [(u - 3, v + 2), (u + 3, v + 1.4)], .5, 'slv', .2)
    for a, b in ((420, 540), (640, 380)): sld(p, [(a, a * 0 + 402), (a + 12, 401), (a + 12, 420), (a, 421)], 22, 24, 'kkk', .8) if a == 640 else None
    sld(p, [(400, 400), (660, 371), (660, 402), (400, 432)], 17, 25, 'kkk', 1.)
    return J('Fore', p)
def build_plates():
    p = []; P = [(716, 411), (800, 401), (902, 389.6), (917, 390.4), (924, 397), (972, 606), (970, 615), (959, 619.6), (948, 615), (716, 437)]; H = [[(818, 491), (833, 466), (851.6, 475), (834.4, 508)], [(839, 512), (857, 481), (872, 497), (857.6, 523)]]
    slb(p, P, 33, 27, 33, 'gry', 2., cuts=H); T = tree(p[0])
    for q in H: dark(p, [(a + (sum(b[0] for b in q) / 4 - a) * -.1, c + (sum(b[1] for b in q) / 4 - c) * -.1) for a, c in q], 27.4, .3)
    slb(p, [(845, 514), (861, 487), (869, 497), (858, 518)], 30, 27, 30.4, 'pur', .5); slb(p, [(822, 490), (828, 480), (842, 487), (834, 501)], 30, 27, 29.6, 'grd', .5)
    sld(p, [(735, 416), (922, 395), (928, 420), (752, 442)], 27, 27.6, 'grd', .8); sld(p, [(903, 400), (922, 395), (934, 402), (975, 606), (960, 612), (904, 560)], 24, 27.4, 'grd', 1.6)
    slb(p, [(718, 412.4), (729, 411), (732, 440), (724, 437.6), (719, 433)], 33, 32.6, 34.4, 'slv', .7); on(p, T, [(752.6, 409), (752.6, 459)], .8, 'kkk', .3); on(p, T, [(736, 412.6), (736.6, 446)], .5, 'kkk', .25)
    on(p, T, [(760, 463.6), (946, 610)], .8, 'slv', .5); on(p, T, [(926, 404), (969, 604)], .6, 'slv', .4)
    slb(p, [(860, 541), (944, 541), (952, 543.6), (957, 550), (968.6, 603), (966, 611), (957, 613.6), (948, 609)], 33, 32.6, 35, 'red', .9); T3 = tree(p[-2]); boltn(p, T3, 914, 553.4, 2.2, 'slk'); boltn(p, T3, 962, 605.6, 2.2, 'slk'); on(p, T3, [(868, 544), (944, 544.4), (952, 548), (962, 598)], .5, 'slv', .25)
    q = [(911, 452.6), (925, 443.6), (929, 447), (942, 498), (940, 502), (927.6, 508), (924, 505)]; i_ = [(915, 456), (925.4, 449.6), (937.4, 498), (928, 503)]; slb(p, q, 33, 32.6, 35, 'brn', .7, cuts=[i_]); dark(p, i_, 33.4, .2)
    for k in range(9): t = (k + .5) / 9; a = [i_[0][j] + (i_[3][j] - i_[0][j]) * t for j in (0, 1)]; b = [i_[1][j] + (i_[2][j] - i_[1][j]) * t for j in (0, 1)]; on(p, tree(p[-1]) if 0 else T, [a, b], .7, 'grd', 1.1)
    for u, v in ((812, 421.6), (877, 413.6)): disk(p, u, v, 33, [(-1, 0), (-1, 6.4), (1.3, 6.2), (1.3, 5), (.4, 4.8), (.4, 0)], 'slk', 32); slb(p, [(u - 1.8, v - 5), (u + 1.8, v - 5.4), (u + 1.8, v + 5), (u - 1.8, v + 5.4)], 33.4, 33, 34.6, 'kkk', .3)
    txt(p, T, [((759, 424.6), (800, 420))], 1.8); textS(p, 'A04//S', (759, 440), (791, 436.6), 33.1, 10.6, 'wht')
    for L in ([(833, 412), (846, 424), (854, 436)], [(856, 467), (884, 453)], [(842, 459), (845, 470)]): on(p, T, L, .35, 'slv', .1)
    sld(p, [(898, 582), (916, 594), (946, 612), (924, 621), (898, 613)], 14, 15, 'blu', 1.2); slb(p, [(911, 595), (918, 597), (918, 616), (911, 614)], 15, 14.6, 16.2, 'mar', .4)
    return J('Plates', p)
def build_frame():
    p = []; O = [(905, 396), (1069, 374), (1074, 392), (1092, 428), (1105, 470), (1113, 512), (1120, 518), (1121, 526), (975, 607), (962, 604)]; H = [(937, 425), (941, 411), (955, 404), (1034, 395.4), (1041, 403), (1043.6, 417), (1038, 428), (1026, 435), (985, 441), (980, 442), (980, 449), (992, 449.6), (1010, 446), (1014, 455, -9), (1015, 480, -9), (1022, 492, -9), (1030, 510, -9), (1033, 527, -11), (1030, 532.6, -12), (984, 555, -4), (970, 562, 13)]
    o = cut(yp(Q_(O, 13), -13, 13, M['grd']), yp(Q_(H, 13), -40, 40, M['grd'])); p.append(bevel(tidy(o), 2.6, 2, 26)); T = tree(p[0])
    FT = [(446, 1013), (456, 1015), (480, 1015.6), (486, 1018), (492, 1022), (510, 1030), (527, 1033), (545, 1036)]; RT_ = [(446, 1078), (470, 1090), (500, 1101), (530, 1106), (545, 1100)]; I_ = lambda T, v: float(np.interp(v, [q[0] for q in T], [q[1] for q in T])); G = []
    for v in (445, 450, 456, 464, 472, 480, 484, 488, 494, 502, 511, 520, 530, 540):
        x0, z0 = q2(I_(FT, v), v, -7); x1, z1 = q2(I_(RT_, v), v, 7); w = float(np.interp(v, [445, 480, 488, 540], [14.6, 15.4, 14.4, 15])); G.append([((x0 + x1) / 2 + (x0 - x1) / 2 * math.copysign(abs(math.cos(t)) ** .72, math.cos(t)), w * math.copysign(abs(math.sin(t)) ** .72, math.sin(t)), z0 + (z1 - z0) * (.5 - .5 * math.cos(t))) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)])
    p.append(rl(loftc(G, 'grd')))
    p.append(rl(pill(rcm(Q_([(1044, 394), (1069, 390), (1090, 428), (1103, 470), (1112, 514), (1096, 526), (1078, 500), (1062, 470)], 14), 4), 15, 6, 'kkk', 4, rc=2, sm=3)))
    BK = [(392, 1071), (410, 1080), (430, 1089.6), (450, 1097), (470, 1103), (490, 1108), (516, 1113)]; bk = lambda v: float(np.interp(v, [a for a, _ in BK], [b for _, b in BK]))
    for i in range(25):
        v = 393 + i * 5.05; l = 1045 + (v - 393) * .215 if v < 468 else 1081 + (v - 472) * .29; r = bk(v); Q = [(l, v + 4), (r, v), (r + .8, v + 2.9), (l + .6, v + 7)]; p.append(bevel(tidy(yp(Q_(Q, 15), -16.6, 16.6, M['brn'])), 1.3, 2, 24))
    sld(p, [(1105, 517), (1114, 513), (1120, 516), (1121, 525), (1108, 533)], 9, 9.6, 'blu', 2, segs=2); bolt_(p, 1115, 521, 9.8, 2.2, 'kkk'); slb(p, [(1080, 542), (1098, 531), (1099, 538), (1082, 549)], 13, 12.4, 14.6, 'mar', .6)
    on(p, T, [(962, 565), (980, 583), (1000, 587), (1040, 566), (1078, 545)], .7, 'slk', .4); on(p, T, [(1000, 442), (1030, 437), (1046, 428)], .6, 'slk', .3); bolt_(p, 978, 592, 13, 1.8, 'slk'); bolt_(p, 965, 397.6, 13, 2, 'slk'); slb(p, [(950, 399), (965, 397), (965, 400), (950, 402)], 13, 12.6, 13.8, 'slk', .3); slb(p, [(925, 432), (934, 430), (937, 440), (928, 442)], 18, 12, 19, 'grd', .5)
    sld(p, [(1003, 398), (1036, 396), (1043, 408), (1042, 422), (1032, 432), (1008, 437)], 4, 6.5, 'kkk', .8)
    return J('Frame', p)
def build_trigger():
    P = [(983, 401), (990, 399), (997, 401), (999, 413), (996, 426), (990, 439), (983, 447), (980, 445), (985, 436), (988.6, 424), (988.6, 412)]; p = [rl(pill(rcm(Q_(P, 6), 1.2), 6.4, 2.4, 'mar', 4, rc=.8, sm=2))]; c = Q_([(1003, 418)], 6)[0]; p += [rl(ring((c[0], -7.2, c[1]), (0, 1, 0), [(0, 13), (14.4, 13), (14.4, 11), (0, 11)], M['mar'], 32))]
    return J('Trigger', p)
def build_rear():
    p = []; G = [(905, 302), (1000, 298), (1152, 285), (1160, 287), (1160, 301), (1150, 304), (1117, 340), (1100, 343.6), (1098, 354), (1055, 359.6), (1045, 352.6), (905, 368)]; sld(p, G, 23, 13, 'kkk', .8)
    H = [[(1046, 303.6), (1116, 297), (1122, 300), (1124, 306), (1120, 313), (1112, 316.6), (1046, 323)], [(1004, 309), (1026, 306), (1026, 325), (1008, 327), (1003, 321)]]; slb(p, G, 23.5, 12, 23.5, 'gry', 1.8, cuts=H); T = tree(p[-2]); slb(p, [(1035, 302), (1042, 301.4), (1042, 333), (1035, 334)], 23.5, 14, 25.6, 'mar', .7); slb(p, [(1046, 312), (1110, 306), (1110, 308), (1046, 314)], 14, 12.8, 14.8, 'slk', .3)
    on(p, T, [(1000, 344), (1040, 340), (1122, 333)], .7, 'slk', .45); on(p, T, [(1000, 334), (1034, 331)], .5, 'kkk', .25); boltn(p, T, 1076, 345, 2, 'slk')
    sld(p, [(915, 374), (1000, 358), (1045, 351), (1056, 360), (1080, 353), (1071, 364), (1069, 377), (915, 398)], 18, 18, 'grd', 1.3)
    for i in range(8): u = 984 + i * 3; slb(p, [(u, 362 - i * .3), (u + 1.6, 361.8 - i * .3), (u + 1.6, 379 - i * .3), (u, 379.2 - i * .3)], 18, 17.6, 19, 'slk', .3)
    xa, xm, xb = px(1030, 265, 21), px(1155, 250, 21), px(1297, 250, 20); A = [(18, 38), (21.5, 34), (21.5, 24), (18, 17)]
    xp_(p, sec2(A), xa, xm, 'red', 1.1); xp_(p, sec2(A), xm, xb, 'brn', 1.1); xp_(p, sec2([(15, 45), (18, 42), (18, 36), (16, 34)]), xa, xm, 'mar', .7); xp_(p, sec2([(15, 45), (18, 42), (18, 36), (16, 34)]), xm, xb, 'grd', .7); xp_(p, sec2([(9, 50.5), (14.6, 48), (14.6, 43)]), xa, xm, 'rdb', .8); xp_(p, sec2([(9, 50.5), (14.6, 48), (14.6, 43)]), xm, xb, 'blu', .8)
    xp_(p, octs(24, 53, 30, 6, 2), xm - 3, xm + 3.4, 'grd', 1.); xp_(p, octs(17, 53.4, 41, 5, 2), px(1094, 246, 16) - 1, px(1094, 246, 16) + 1.4, 'slk', .4); xp_(p, octs(22.6, 54, 36, 7, 2), px(1072, 246, 21) - 3, px(1072, 246, 21) + 2, 'mar', .8)
    slb(p, [(1054, 285.6), (1087, 282.6), (1087, 291), (1054, 294.4)], 21.5, 21, 23.4, 'brn', .5); slb(p, [(1252, 270), (1277, 267.4), (1277, 273), (1252, 276)], 21.5, 21, 22.8, 'slk', .4); slb(p, [(1125, 253), (1129, 252.6), (1129, 260), (1125, 260.4)], 21, 17, 19.6, 'kkk', .3)
    sld(p, [(1160, 288), (1291, 274), (1292, 299), (1267, 300), (1262, 286), (1256, 284), (1165, 293), (1165, 300), (1158, 302)], 17, 17, 'blu', 1.1); sld(p, [(1163, 290), (1280, 279), (1280, 296), (1163, 299)], 9, 10, 'kkk', .5)
    sld(p, [(1096, 240), (1135, 234), (1150, 233), (1150, 243), (1098, 246)], 0, 8, 'grd', .8); sld(p, [(1133, 230), (1146, 219), (1161, 220), (1163, 238), (1135, 240)], 0, 9, 'mar', 1.4); xt = px(1160, 222, 4)
    rod(p, (1158, 221, 0), (1262, 213.6, 0), 1.3, 'slv'); sld(p, [(1204, 225), (1267, 219), (1270, 236), (1204, 242)], 0, 7, 'kkk', .8)
    for i in range(9): u = 1206 + i * 7; sld(p, [(u, 222.6 - i * .55), (u + 4, 222.2 - i * .55), (u + 4, 230 - i * .55), (u, 230.4 - i * .55)], 0, 7.6, 'brn', .5)
    sld(p, [(1250, 220), (1252, 204), (1257, 200), (1279, 200.6), (1282, 206), (1281, 226), (1252, 228)], 0, 7.6, 'blu', 1.6); slb(p, [(1255, 203), (1268, 202), (1268, 214), (1254, 215)], 7.6, 7, 8.8, 'grd', .5)
    B_ = [(1243, 303), (1291, 299), (1294, 376), (1286, 384), (1243, 345)]; sld(p, B_, 25.4, 25.4, 'blu', 2.4); T2 = tree(p[-1]); slb(p, [(1245, 304), (1291, 300), (1293, 364), (1285, 358), (1256, 334), (1246, 340)], 25.4, 25, 26.8, 'mar', .7); slb(p, [(1248, 307.6), (1289, 303.6), (1291, 358), (1258, 331), (1249, 335)], 26.8, 26, 28, 'grd', .6)
    xf, zf = q2(1220, 322, 0); xn = px(1243, 320, 25.4); xf = min(xf, xn); p.append(rl(axl((xn - .6, 0, zf), (1, 0, 0), [(0, 0), (0, 11), (1.6, 10.4), (1.6, 7.6), (.8, 7.4), (.8, 0)], M['grd'], 32))); p.append(rl(axl((xn, 0, zf), (1, 0, 0), [(0, 0), (0, 6), (1.4, 5.2), (1.4, 0)], M['kkk'], 24)))
    p.append(bevel(tidy(bx(xn - 1, xn + 1.6, -21, 21, pz(1243, 306, 25) - 3, pz(1243, 306, 25) - .4, M['mar'], 0)), .4, 1, 24))
    for i in range(6):                                                                                  # stair ribs: a bar across the slope, hooked up both flanks
        a_, b_ = 1247 + i * 7, 349 + i * 6.4; x, z = q2(a_, b_, 25.4); p.append(rl(axl((x, -25, z), (0, 1, 0), [(0, 0), (0, 2.6), (50, 2.6), (50, 0)], M['slk'], 10))); Q = [q3(a_, b_, 25.6), q3(a_ + 5, b_ - 3.4, 26.6), q3(a_ + 8.4, b_ - 9.4, 27.6), q3(a_ + 8, b_ - 14, 27.6)]; p.append(tubes([[(x, s * y, z) for x, y, z in Q] for s in BOTH], 2.1, M['slk'], 8))
    K = [(1276, 217), (1296, 214), (1303, 222), (1303, 270), (1299, 274), (1299, 376), (1291, 380), (1289, 300), (1280, 290), (1278, 250)]; sld(p, K, 22, 23, 'grd', 1.8); slb(p, [(1294, 222), (1300, 226), (1300, 268), (1294, 270)], 23, 22.6, 24.4, 'mar', .5); slb(p, [(1292, 318), (1297, 317), (1298, 370), (1293, 372)], 23, 22.6, 24.4, 'slk', .5)
    U = XZ([(403.6, 480), (405, 476.4), (409, 475), (415, 475.4), (419, 480), (421.4, 492), (422, 520), (422, 556), (424, 563), (424.6, 573), (421, 577), (412, 578.4), (405.6, 577), (404.6, 571), (408, 555), (408.6, 520), (407.6, 500)])
    U = [(x - 5, z) for x, z in U]; p.append(rl(pill(rcm(U, 4), 24.6, 8, 'blu', 6, rc=4, sm=4))); T3 = tree(p[-1]); xp_(p, sec2([(13, 74), (17, 66), (17, -40), (13, -50)]), px(1294, 300, 22), Xs_(414), 'grd', 1.2)
    for L in ([(1321, 200), (1314, 250), (1311, 310), (1311, 370), (1313, 408)], [(1328, 200), (1321, 250), (1317, 310), (1317, 370), (1319, 408)]): on(p, T3, cr_(L, 4), 1., 'kkk', .5)
    return J('Rear', p)
def build_sight():
    p = []; B_ = [(893, 237), (906, 228), (965, 224), (1018, 208), (1034, 208), (1029, 218), (1021, 221), (1020, 231), (1006, 235), (996, 243), (975, 250), (899, 249)]; sld(p, B_, 16, 16.4, 'blu', 1.2); slb(p, [(925, 228), (1000, 222), (1004, 230), (985, 238), (930, 240)], 16.4, 16, 18.4, 'blu', .8); slb(p, [(900, 238), (922, 235), (922, 244), (902, 246)], 16.4, 16, 17.6, 'grd', .5); sld(p, [(1012, 203), (1033, 205), (1033, 209), (1012, 210)], 12, 12, 'brn', .7)
    for i in range(5): u = 1006 + i * 5; sld(p, [(u, 208.6 + i * .2), (u + 2.6, 208.4 + i * .2), (u + 2.6, 217), (u, 218)], 16, 17, 'grd', .4)
    sld(p, [(940, 226), (944, 218), (1000, 211), (1010, 214), (1004, 226), (944, 232)], 15, 15, 'grd', 1.)
    N = [(975.6, 131), (983.4, 131), (986, 141), (989, 150), (993, 176), (997, 200), (1000, 214), (986, 216), (982, 196), (978, 178), (976, 158), (977, 150), (975, 142)]; slb(p, N, 20.4, 17, 20.4, 'grd', .8); slb(p, [(985, 172), (989, 152), (994, 186), (996, 204), (987, 204), (983, 190)], 20.4, 20, 22, 'brn', .6); slb(p, [(976.4, 133), (982.6, 133), (984.6, 141), (976, 142)], 20.4, 20, 21.4, 'slk', .4); bolt_(p, 981, 149, 20.6, 1.3, 'slk')
    K = [(986, 205), (1004, 194), (1011.6, 195.6), (1011, 211), (1003, 222), (993, 222), (988, 216)]; slb(p, K, 22, 15, 23, 'brn', 1.); bolt_(p, 996, 209, 23, 3.2, 'slk'); slb(p, [(1005, 196.6), (1010, 197.4), (1009.6, 208), (1005, 211)], 23, 22.6, 24, 'grd', .4)
    xc = px(996, 208, 20); p.append(rl(axl((xc, -20, pz(996, 209, 20)), (0, 1, 0), [(0, 0), (0, 4.6), (40, 4.6), (40, 0)], M['grd'], 20)))
    x, z = q2(988, 205, 12); Q = [(y, z - 6 + .022 * y * y) for y in np.linspace(-17, 17, 13)]; p.append(bevel(tidy(xprism(Q + [(17, z - 16), (-17, z - 16)], x - 4, x + 4, M['grd'])), .5, 1, 24)); p.append(tubes([[(x + 4.2, a, b) for a, b in Q]], .8, M['slv'], 6))
    return J('Sight', p)
def build_mag():
    p = []; B_ = [(752, 424), (900, 404), (899, 622), (894, 632), (752, 662)]; sld(p, B_, 24, 24, 'mgd', 3.4); T = tree(p[0])
    slb(p, [(752, 566), (822, 553), (829, 546), (829, 600), (822, 612), (752, 627)], 24, 23.6, 25.4, 'mgd', .8, cuts=[[(772, 566), (806, 560), (808, 562), (808, 583), (794, 586), (793, 604), (799, 609), (796, 612), (772, 618)]]); slb(p, [(752, 494), (829, 478), (829, 536), (822, 549), (752, 560)], 24, 23.6, 25.4, 'mgd', .8, cuts=[[(771, 497), (808, 490), (808, 516), (794, 519), (793, 536), (799, 541), (796, 544), (771, 548)]])
    slb(p, [(774, 568), (805, 562.6), (805, 580), (791, 583), (790, 604), (793, 608), (774, 613)], 24, 23.6, 24.7, 'mgd', .4); slb(p, [(833, 536), (876, 527), (876, 602), (848, 609), (836, 607), (832, 598)], 24, 23.6, 25.4, 'mgd', .8); slb(p, [(880, 580), (898, 576), (898, 598), (880, 602)], 24, 23.6, 25.6, 'brn', .6); slb(p, [(878, 604), (898, 600), (898, 612), (879, 616)], 24, 23.6, 26.4, 'grd', .6)
    o = yp(Q_([(748, 632), (825, 615), (836, 613), (900, 602), (900, 622), (895, 633.6), (752, 665)], 25.6), -25.8, 25.8, M['mgd']); p.append(bevel(tidy(o), 2.4, 1, 24)); T2 = tree(p[-1])
    xf = px(752, 540, 24)
    for a, b in ((487, 523), (561, 592)):
        sld(p, [(747, a + .8), (757, a - 1), (757, b - 1.4), (747, b)], 25, 25, 'red', 1.2)
        z0, z1 = pz(750, a, 25), pz(750, b, 25); p.append(bevel(tidy(hull3([(xf - 3, s * 25.4, z) for s in BOTH for z in (z0, z1)] + [(xf + 5, s * 16.4, z) for s in BOTH for z in (z0, z1)], M['mar'])), 1., 1, 24))
    NZ = lambda w, wn, zt, zb, f, m: p.append(bevel(tidy(hull3([(xf - 6, s * w, z) for s in BOTH for z in (zt, zb)] + [(xf + f, s * wn, z) for s in BOTH for z in (zt, zb + 3)], M[m])), .7, 1, 24)); NZ(23.6, 15, pz(752, 430, 24), pz(752, 640, 24), 3, 'mgd'); NZ(25.4, 16.5, pz(752, 630, 25), pz(752, 665.4, 25.6) + .4, 5, 'mgd')
    for a, b in ((560, 552), (627, 618)): on(p, T, [(752, a + 2), (822, a - 11.6)], .8, 'slk', .3) if a == 1 else None
    txt(p, tree(p[1]) if 0 else T, [((774, 571.6), (804, 566)), ((774, 576), (792, 572.6))], .9) ; txt(p, T2, [((760, 639), (784, 634)), ((760, 643.6), (784, 638.6)), ((760, 648.4), (784, 643.4))], .9)
    for L in ([(854, 581), (862, 588)], [(832, 597), (842, 591)], [(870, 633), (876, 624)], [(786, 627), (800, 634), (824, 644)]): on(p, T2 if L[0][1] > 620 else T, L, .35, 'slv', .12)
    return J('Mag', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('lcq_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('zgr', '#69754f', '#596543', {'metal': 0.62, 'rough': 0.3, 'wear': '#c4bcae', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgd', '#454f33', '#38412a', {'metal': 0.6, 'rough': 0.32, 'wear': '#968a78', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgx', '#46513a', '#3b4530', {'metal': 0.5, 'rough': 0.4, 'edge': 0, 'scratch': 0.2, 'dirt': 0.4}), ('zrs', '#5c4c40', '#4d3f35', {'metal': 0.8, 'rough': 0.32, 'wear': '#b8aca0', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zrb', '#4c3328', '#3e2a20', {'metal': 0.66, 'rough': 0.38, 'wear': '#96806e', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zdk', '#312b27', '#26211e', {'metal': 0.72, 'rough': 0.36, 'wear': '#7c7066', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.4}), ('zbs', '#85827f', '#74716e', {'metal': 0.9, 'rough': 0.28, 'wear': '#cccac6', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zbn', '#5f5d5f', '#504e50', {'metal': 0.85, 'rough': 0.3, 'wear': '#b4aca4', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zcl', '#35373c', '#2b2d31', {'metal': 0.7, 'rough': 0.34, 'wear': '#7c7e84', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.4}), ('zwt', '#9a9691', '#85817c', {'metal': 0.85, 'rough': 0.34, 'wear': '#e0deda', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3}), ('zor', '#a86c2c', '#925c24', {'metal': 0.4, 'rough': 0.42, 'wear': '#d8a468', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.6}), ('zln', '#e2dac0', '#cfc7ac', {'metal': 0.1, 'rough': 0.5, 'edge': 0.3, 'scratch': 0.5, 'dirt': 0.4}), ('zrp', '#3b3627', '#302c1f', {'metal': 0, 'rough': 0.82, 'wear': '#7c745e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.5}), ('zr2', '#2b271b', '#221f15', {'metal': 0, 'rough': 0.85, 'wear': '#6a624e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.6}), ('zlc', '#70503a', '#5e4330', {'metal': 0.1, 'rough': 0.42, 'wear': '#bc8a62', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('zle', '#604632', '#503a29', {'metal': 0.1, 'rough': 0.42, 'wear': '#aa7450', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.5}), ('zco', '#8a5638', '#74482e', {'metal': 0.85, 'rough': 0.3, 'wear': '#c89470', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.4}), ('zwo', '#6d543b', '#594431', {'metal': 0, 'rough': 0.44, 'wear': '#c09468', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zw2', '#4e3422', '#3f2a1b', {'metal': 0, 'rough': 0.46, 'wear': '#84603f', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('zwg', '#574230', '#473626', {'metal': 0, 'rough': 0.4, 'wear': '#b88c5c', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zsv', '#a3a29b', '#918f88', {'metal': 0.9, 'rough': 0.28, 'wear': '#c8c7c0', 'edge': 0.2, 'scratch': 0.4, 'dirt': 0.4}), ('zbt', '#97895a', '#84774c', {'metal': 0.92, 'rough': 0.24, 'wear': '#ecdc98', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbx', '#7c6248', '#6a533c', {'metal': 0.8, 'rough': 0.34, 'wear': '#c0a88a', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbr', '#9a8454', '#847046', {'metal': 0.92, 'rough': 0.26, 'wear': '#e6d298', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.5}), ('zch', '#8c7f6c', '#786d5c', {'metal': 0.95, 'rough': 0.22, 'wear': '#d8cbb4', 'edge': 0, 'scratch': 0.2, 'dirt': 0.3}), ('ztg', '#a4a4a2', '#929290', {'metal': 0.95, 'rough': 0.22, 'wear': '#e4e4e0', 'edge': 0.7, 'scratch': 0.7, 'dirt': 0.3}), ('zt2', '#4e4a42', '#423e37', {'metal': 0.8, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.2, 'dirt': 0.3}), ('zpp', '#6c6b6c', '#5c5b5c', {'metal': 0.92, 'rough': 0.26, 'wear': '#cfd0d2', 'edge': 0.6, 'scratch': 0.6, 'dirt': 0.4}), ('zp2', '#5f5450', '#504642', {'metal': 0.88, 'rough': 0.3, 'wear': '#bcb2ac', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('zc1', '#b0282e', '#982228', {'metal': 0.45, 'rough': 0.26, 'wear': '#d8a8a4', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.2}), ('zc5', '#74242a', '#621e24', {'metal': 0.7, 'rough': 0.28, 'wear': '#a4525a', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.3}), ('zc2', '#3c7a3a', '#326830', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.2}), ('zc3', '#28327c', '#222a6a', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.1}), ('zc4', '#dfd2ac', '#ccc09a', {'metal': 0.3, 'rough': 0.32, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('zc6', '#b8a476', '#a49066', {'metal': 0.35, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('amk', '#0c0b0b', '#080808', {'metal': 0.3, 'rough': 0.5, 'wear': '#2a2a2a', 'edge': 0.2, 'scratch': 0.05}), ('ams', '#9c968c', '#888278', {'metal': 0.92, 'rough': 0.26, 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.3}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102700 + i, **k)
    for i, (n, a, b, k) in enumerate([('red', '#923a3e', '#823236', {'dirt': 0.2, 'patch': 0, 'pits': 0.1, 'metal': 1.0, 'rough': 0.3, 'wear': '#d89078', 'edge': 0.8, 'scratch': 0.4}), ('rdb', '#a8423a', '#963a34', {'dirt': 0.15, 'patch': 0, 'pits': 0.1, 'metal': 1.0, 'rough': 0.27, 'wear': '#e8a888', 'edge': 0.8, 'scratch': 0.4}), ('mar', '#4a262c', '#402228', {'dirt': 0.15, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.32, 'wear': '#b07868', 'edge': 0.7, 'scratch': 0.3}), ('brn', '#6e4540', '#5e3a38', {'dirt': 0.2, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.34, 'wear': '#c09884', 'edge': 0.9, 'scratch': 0.4}), ('olv', '#7e6a5a', '#6a5648', {'dirt': 0.2, 'patch': 0, 'pits': 0.1, 'metal': 1.0, 'rough': 0.34, 'wear': '#d8c8b0', 'edge': 0.8, 'scratch': 0.4}), ('gry', '#707880', '#626a72', {'dirt': 0.15, 'patch': 0, 'pits': 0.05, 'metal': 1.0, 'rough': 0.29, 'wear': '#d8dce0', 'edge': 0.9, 'scratch': 0.5}), ('grd', '#40464c', '#363c42', {'dirt': 0.1, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.3, 'wear': '#b0b4b8', 'edge': 0.9, 'scratch': 0.4}), ('blu', '#33485a', '#2a3c4c', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.26, 'wear': '#90a8bc', 'edge': 0.6, 'scratch': 0.3}), ('pur', '#7a6c8c', '#685c7a', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.26, 'wear': '#c8b8d8', 'edge': 0.6, 'scratch': 0.3}), ('brl', '#54404e', '#463642', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.28, 'wear': '#a08898', 'edge': 0.5, 'scratch': 0.3}), ('rst', '#4e4844', '#403a36', {'dirt': 0.3, 'patch': 0.1, 'pits': 0.2, 'metal': 1.0, 'rough': 0.36, 'wear': '#b08c74', 'edge': 1.0, 'scratch': 0.6}), ('mgd', '#28302f', '#222a2a', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.33, 'wear': '#7c8888', 'edge': 0.5, 'scratch': 0.4}), ('ivo', '#d0ccb4', '#bcb8a0', {'dirt': 0.15, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.3, 'wear': '#fffdf0', 'edge': 0.5, 'scratch': 0.4}), ('slk', '#6c7074', '#5c6064', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.27, 'wear': '#d0d4d8', 'edge': 0.5, 'scratch': 0.3}), ('slv', '#b8b8b4', '#a8a8a4', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.24, 'wear': '#ffffff', 'edge': 0.5, 'scratch': 0.3}), ('cpd', '#7c4434', '#6a3a2e', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.28, 'wear': '#d89878', 'edge': 0.5, 'scratch': 0.2}), ('cop', '#c87848', '#b06438', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 1.0, 'rough': 0.24, 'wear': '#ffc898', 'edge': 0.4, 'scratch': 0.2}), ('wht', '#d8d0cc', '#ccc4c0', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 0.5, 'rough': 0.4, 'edge': 0, 'scratch': 0.2}), ('kkk', '#0c0c0e', '#0a0a0c', {'dirt': 0.03, 'patch': 0, 'pits': 0, 'metal': 0.4, 'rough': 0.4, 'edge': 0, 'scratch': 0})]): M[n] = W_(n, a, b, 113100 + i, **k)
    blotch('rst', '#7a4630', sc=60, lo=.52, hi=.66); blotch('red', '#64403c', sc=20, lo=.54, hi=.7); blotch('olv', '#6a2c2a', sc=30, lo=.5, hi=.62); blotch('gry', '#585c60', sc=20, lo=.55, hi=.75); paints(); energy('tel', '#a0dcff', 1.)
    energy('vio', '#d858ff', 1.); energy('cel', '#50f0e4', 1.4)
    energy('cyn', '#c070ff', 1.0); M['lens'] = simple('lcq_frs_gls', '#1c84e0', rough=.05); M['gtb'] = simple('lcq_frs_gtb', '#9070f0', rough=.05); M['pane'] = simple('lcq_frs_pane', '#60e0d8', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLB_, GTB, GDR, GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Collar', build_collar), ('Tube', build_tube), ('Receiver', build_receiver), ('Cover', build_cover), ('Fore', build_fore), ('Plates', build_plates), ('Frame', build_frame), ('Trigger', build_trigger), ('Rear', build_rear), ('Sight', build_sight), ('Mag', build_mag)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('Glow2', GLB_), ('Glow3', GDR), ('OpticGlass', GPN), ('GlassTubes', GTB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('z', 0)), 1)); tri_report(O)
    return finish(O, 'LUCIFER', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*(lambda q: (q[0], 0, q[1]))(q2(1003, 398, 6))), 'Mag': at3(*(lambda q: (q[0], 0, q[1]))(q2(824, 470, 24)))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
