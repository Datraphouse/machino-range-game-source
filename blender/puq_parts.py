# PROPER USE shoulder launcher (game id pru, build id puq). Traced through its solved photo camera, off its Legendary Grade photo.
# Moving: Trigger. Glow: GlowCyan.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'puq_vp.py'\""))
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
px = lambda u, v, Y: q2(u, v, Y)[0]; pz = lambda u, v, Y: q2(u, v, Y)[1]
octs = lambda w, zt, zb, ct, cb: [(w - ct, zt), (w, zt - ct), (w, zb + cb), (w - cb, zb), (cb - w, zb), (-w, zb + cb), (-w, zt - ct), (ct - w, zt)]
def xp_(p, sec, x0, x1, m, b=1., segs=1): p.append(bevel(tidy(xprism(sec, min(x0, x1), max(x0, x1), M[m])), b, segs, 24)); return p[-1]
def dark(p, P, Y, d=.5, m='kkk', S=BOTH):
    for s in S: p.append(yp(Q_(P, Y), min(s * (Y - 1.2), s * (Y + d)), max(s * (Y - 1.2), s * (Y + d)), M[m]))
def txt(p, T, L, w=.55, m='gen'):
    R = random.Random(len(L) * 7 + int(L[0][0][0]))
    for (a, b), (c, d) in L:
        t = 0
        while t < .97: e = min(1, t + R.uniform(.05, .16)); on(p, T, [(a + (c - a) * t, b + (d - b) * t), (a + (c - a) * e, b + (d - b) * e)], w, m, .14); t = e + .035
tbl_ = lambda T: (lambda x: float(np.interp(-x, [-a for a, _ in T], [b for _, b in T])))                       # table along the bore, x listed from the nose back
def along(L, w):                                                                                            # photo line lying on a wall whose half width depends on x
    o = []
    for u, v in L:
        y = 10.
        for _ in range(60): x, z = q2(u, v, y); y = .5 * y + .5 * w(x)
        o.append((x, z))
    return sorted(o, reverse=True)
def runes(p, T, P0, P1, h0, h1, m='gen', w=.42, seed=3, st=1.0, H=.16):                                             # band of invented glyphs between two photo points, height h0 -> h1 px
    R = random.Random(seed); L = math.dist(P0, P1); d = ((P1[0] - P0[0]) / L, (P1[1] - P0[1]) / L); t = 0
    while t < L - 3:
        f = t / L; h = h0 + (h1 - h0) * f; g = h * R.uniform(.55, .95) * st; c = lambda a, b: (P0[0] + d[0] * (t + a * g), P0[1] + d[1] * (t + a * g) - h * b)
        K = R.choice([[[(0, 0), (0, 1), (1, 1)], [(.5, 0), (1, 0), (1, .6)]], [[(0, 1), (1, 1), (1, 0), (0, 0)], [(.3, .5), (1, .5)]], [[(0, 0), (.5, 1), (1, 0)], [(.5, 0), (.5, .5)]], [[(0, 0), (0, 1)], [(.4, 1), (.4, .3), (1, .3), (1, 1)]], [[(1, 1), (0, 1), (0, .5), (1, .5), (1, 0), (0, 0)]], [[(0, 1), (.5, .5), (0, 0)], [(.5, 1), (1, .5), (.5, 0)]], [[(0, 0), (0, 1), (.9, 1), (.9, .4), (.4, .4), (.4, .7)]]])
        for q in K: on(p, T, [c(a, b) for a, b in q], w, m, H)
        t += g + h * .32
def maze(p, T, P, st, w=.4, m='gen', seed=1, h=.18):                                                      # dense engraved labyrinth: quarter arcs and short bars on a small grid
    R = random.Random(seed); U = [a for a, _ in P]; V_ = [b for _, b in P]
    for u in np.arange(min(U), max(U), st):
        for v in np.arange(min(V_), max(V_), st):
            if not all(inpoly(P, u + a * st, v + b * st) for a, b in ((.1, .1), (.9, .1), (.9, .9), (.1, .9))): continue
            k = R.random(); A = [(math.cos(t) * .5, math.sin(t) * .5) for t in np.linspace(0, math.pi / 2, 4)]
            if k < .42: Q = [[(a, b) for a, b in A], [(1 - a, 1 - b) for a, b in A]]
            elif k < .84: Q = [[(1 - a, b) for a, b in A], [(a, 1 - b) for a, b in A]]
            elif k < .92: Q = [[(.5, 0), (.5, 1)], [(0, .5), (.3, .5)]]
            else: Q = [[(0, .5), (1, .5)], [(.5, 0), (.5, .3)]]
            for q in Q: on(p, T, [(u + a * st, v + b * st) for a, b in q], w, m, h)
def tY(T, u, v):                                                                                            # half width of a wall under a photo pixel
    A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized()); o = Vector(at3(0, 0, 0)); e = Vector(at3(0, 1, 0)) - o; return abs((q[0] - o).dot(e) / e.length_squared) if q[0] else 20.
def word_(p, T, t, a, b, h, m):                                                                             # lettering set one sign at a time so it follows the hull
    W_ = {'I': .45, '/': .55, ' ': .5, 'M': 1.2, 'W': 1.3, '1': .7}; w = [W_.get(c, 1.) for c in t]; t0 = 0
    for c, q in zip(t, w):
        f0, f1 = (t0 + .1 * q) / sum(w), (t0 + .9 * q) / sum(w); t0 += q
        if c == ' ': continue
        A_ = tuple(a[i] + (b[i] - a[i]) * f0 for i in (0, 1)); B_ = tuple(a[i] + (b[i] - a[i]) * f1 for i in (0, 1)); u, v = (A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2; y0, y1, yl, yr = tY(T, u, v - 2.4), tY(T, u, v + 2.4), tY(T, *A_), tY(T, *B_); a3, b3, t3, l3 = q3(*A_, yl), q3(*B_, yr), q3(u, v - 2.4, y0), q3(u, v + 2.4, y1); k3 = q3(u, v, (y0 + y1) / 2)
        for s in BOTH:
            f = lambda P, Q: np.array([s * (Q[0] - P[0]), s * s * (Q[1] - P[1]), s * (Q[2] - P[2])]) if 0 else np.array([Q[0] - P[0], s * (Q[1] - P[1]), Q[2] - P[2]])
            ex = f(a3, b3) * s; ez = f(l3, t3); jw = math.dist(a3, b3); ex = ex / np.linalg.norm(ex); ez = ez / np.linalg.norm(ez); g = wt(c, (k3[0], s * (k3[1] + .06), k3[2]), tuple(ex), tuple(ez), h, M[m], .22)
            xs = [float(np.dot(_RV(g.matrix_world @ w_.co), ex)) for w_ in g.data.vertices]; wd = max(xs) - min(xs); bpy.data.objects.remove(g); p.append(wt(c, (k3[0], s * (k3[1] + .06), k3[2]), tuple(ex), tuple(ez), h, M[m], .22, min(1.25, jw / wd) if c not in 'I/1' else 1.))
def cring(p, T, c, r, w, m, n=26, a0=0, a1=2 * math.pi, k=.93):  on(p, T, [(c[0] + r * k * math.cos(a0 + (a1 - a0) * i / n), c[1] + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], w, m, .2)
def sheet(p, T, P, h=.55, m='gld', S=BOTH):                                                                            # gold sheet hugging the hull
    o = []; U = [u for u, _ in P]; n = max(8, int((max(U) - min(U)) / 3.2) + 1); rows = []
    for u in [min(U) + (max(U) - min(U)) * q for q in sorted(set([.004, .012, .03, .97, .988, .996] + list(np.linspace(.05, .95, n))))]:
        vs = []
        for (a, b), (c, d) in zip(P, P[1:] + P[:1]):
            if (a - u) * (c - u) < 0: vs.append(b + (d - b) * (u - a) / (c - a))
        if len(vs) < 2: continue
        r = []
        for t in np.linspace(0, 1, 15):
            A_, B_ = Vector(V3(u, min(vs) + (max(vs) - min(vs)) * t, 80)), Vector(V3(u, min(vs) + (max(vs) - min(vs)) * t, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
            if q[0]: nn = q[1] if q[1].dot(A_ - B_) > 0 else -q[1]; r.append((q[0] + nn * h, q[0] - nn * .4))
        if len(r) == 15: rows.append(r)
    V = [q[0] for r in rows for q in r] + [q[1] for r in rows for q in r]; N_ = len(rows) * 15; F = []
    for i in range(len(rows) - 1):
        for j in range(14): a = i * 15 + j; F += [(a, a + 1, a + 16, a + 15), (N_ + a, N_ + a + 15, N_ + a + 16, N_ + a + 1)]
        for j in (0, 14): a = i * 15 + j; F.append((a, a + 15, N_ + a + 15, N_ + a))
    for i in (0, len(rows) - 1):
        for j in range(14): a = i * 15 + j; F.append((a, a + 1, N_ + a + 1, N_ + a))
    for s in S:
        q = mat(_mesh('blt', [(v.x, s * v.y, v.z) for v in V], F, M[m]), M[m]); b_ = bmesh.new(); b_.from_mesh(q.data); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(q.data); b_.free(); p.append(q)
    return tree(p[-2] if len(S) > 1 else p[-1])

import mathutils as _mu
def inkP(P, r, zc):                                                                                         # photo outline laid on a tube: (x, angle)
    o = []
    for u, v in P:
        y = r * .7
        for _ in range(80): x, z = q2(u, v, y); y = .5 * y + .5 * math.sqrt(max(.05, r * r - (z - zc) ** 2))
        o.append((x, math.asin(max(-1, min(1, (z - zc) / r)))))
    return o
def cyc(P, r, zc, r0, r1, m, S=BOTH, ph=0, raw=0):                                                          # radial prism through (or on) a tube wall from a photo outline
    A = P if raw else inkP(P, r, zc); return [loftc([[(x, s * q * math.cos(a + ph), zc + q * math.sin(a + ph)) for x, a in A] for q in (r0, r1)], m) for s in S]
def onx(P, x, m, d0, d1, b=.4):                                                                             # plate traced on a cross-plane of the gun (seen from the front), full outline
    Q = [CAM.at_x(u, v, x) for u, v in P]; o = xprism(tri(Q), x - d0, x + d1, M[m]); return bevel(tidy(o), b, 1, 24) if b else o
def yzs(L, x0, x1, m, b=.6): o = xprism(L, min(x0, x1), max(x0, x1), M[m]); return bevel(tidy(o), b, 1, 24) if b else o
def rr_(w, h, r, n=5): return [(sx * (w - r) + r * math.cos(a), sz * (h - r) + r * math.sin(a)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in np.radians(np.linspace(a0, a0 + 90, n))]
def jn_(O):
    a = O[0]
    for b in O[1:]: a = hullj(a, b)
    return a
def hullj(a, b):
    n = len(a.data.vertices); V = [v.co[:] for v in a.data.vertices] + [v.co[:] for v in b.data.vertices]; F = [tuple(f.vertices) for f in a.data.polygons] + [tuple(i + n for i in f.vertices) for f in b.data.polygons]; m = a.data.materials[0]; bpy.data.objects.remove(a); bpy.data.objects.remove(b); return mat(_mesh('jn', V, F, m), m)


_on0 = on
def on(p, T, P, w, m, h=.3, k=1, S=BOTH): return _on0(p, T, P, max(.42, w * .74), m, h, k, S)      # w in photo px across (about 1.25 px = 1 mm)
def lxt(x0, L, zc, m, n=64, y=0): return rl(axl((x0, y, zc), (-1, 0, 0), L, M[m], n))

def bv(p, o, b=.8, segs=1, a=28): p.append(bevel(rl(tidy(o)), b, segs, a)); return p[-1]

def pr(p, P, Y, y0, y1, m, b=.8, segs=1): p += [bevel(tidy(yp(Q_(P, Y), min(s * y0, s * y1), max(s * y0, s * y1), M[m])), b, segs, 28) for s in BOTH]

def dq(p, u, v, Y, L, m, n=32, S=BOTH): x, z = q2(u, v, Y); p += [rl(axl((x, s * Y, z), (0, s, 0), L, M[m], n)) for s in S]

def cap_(w, z0, z1, r, n=9):                                                                                   # rounded upright box section
    r = min(r, w, (z1 - z0) / 2); C = [((w - r, z1 - r), 0), ((-w + r, z1 - r), 1), ((-w + r, z0 + r), 2), ((w - r, z0 + r), 3)]; return [(c[0] + r * math.cos(k * math.pi / 2 + a), c[1] + r * math.sin(k * math.pi / 2 + a)) for c, k in C for a in np.linspace(0, math.pi / 2, n)]

def tube_(S0, S1, x0, x1, m): return cut(rl(loftc([[(x, y, z) for y, z in S0] for x in (x1, x0)], m)), rl(loftc([[(x, y, z) for y, z in S1] for x in (x1 - 5, x0 + 5)], m)))

def inset(P, d):                                                                                              # outline moved inward by d px
    A2 = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])); o = []
    for i, c in enumerate(P):
        a, b = P[i - 1], P[(i + 1) % len(P)]; t = np.array([b[0] - a[0], b[1] - a[1]], float); t /= np.hypot(*t) or 1; n = np.array([-t[1], t[0]]) * (1 if A2 > 0 else -1); o.append((c[0] + n[0] * d, c[1] + n[1] * d))
    return o

# ---- PRECISION DEFINED: every outline is in photo pixels, laid through the solved camera
def rs_(w, zt, zb, rt, rb, d=0):                                                                               # body cross-section: rounded shoulders on top, softer belly
    w += d; zt += d; zb -= d; rt = min(rt + d, w - .5); rb = min(rb + d, w - .5); H = [(w - rb + rb * math.sin(a), zb + rb - rb * math.cos(a)) for a in np.linspace(0, math.pi / 2, 8)] + [(w - rt + rt * math.cos(a), zt - rt + rt * math.sin(a)) for a in np.linspace(0, math.pi / 2, 10)]
    return H + [(-y, z) for y, z in H[::-1]]
def tabf(T): return lambda x, d=0: [(x, y, z) for y, z in rs_(*[float(np.interp(-x, [-r[0] for r in T], [r[k] for r in T])) for k in range(1, 6)], d)]
def hx(fn, x0, x1, d, m, n=12, X=()): return rl(loftc([fn(x, d) for x in sorted(set([x0, x1] + [x for x in X if x1 < x < x0] + list(np.linspace(x0, x1, n))), reverse=True)], m))
def lay(P, d, fn, x0, x1, m, Y=32, b=.35, S=None, n=12):                                                        # skin d proud of the body, trimmed to a photo outline
    if S is None: return bevel(rl(tidy(cut(hx(fn, x0, x1, d, m, n), yp(Q_(P, Y), -70, 70, M[m]), op='INTERSECT'))), b, 1, 30)
    return [bevel(rl(tidy(cut(hx(fn, x0, x1, d, m, n), yp(Q_(P, Y), min(s * 6, s * 70), max(s * 6, s * 70), M[m]), op='INTERSECT'))), b, 1, 30) for s in S]
def scr(p, T, u, v, r, m='stl', md='gol'):                                                                     # countersunk socket screw set in whatever wall is there
    try: c, n_ = hit2(T, u, v)
    except Exception: print('SCR MISS', u, v); return
    for s in BOTH:
        C_ = (c[0], s * c[1], c[2]); d = (0, s, 0); p.append(rl(axl(C_, d, [(-1.5, 0), (-1.5, r), (.35, r), (.35, r * .8), (-.1, r * .74), (-.1, 0)], M['kkk'], 28))); p.append(rl(axl(C_, d, [(-1, r * .3), (-1, r * .66), (.2, r * .66), (.35, r * .56), (.35, r * .3), (-1, r * .3)], M[md], 24)))
def full(p, P, Y, w, m, b=1., segs=1, cuts=()):                                                                 # solid block right through the gun
    o = yp(Q_(P, Y), -w, w, M[m]); o = cut(o, *cuts) if cuts else o; p.append(bevel(rl(tidy(o)), b, segs, 28)); return p[-1]
def hyp(P, Y, w=90, m='kkk'): return yp(Q_(P, Y), -w, w, M[m])
def path3(L, n=6):                                                                                             # smooth 3D path through photo points (u, v, y)
    Q = [np.array(q3(*q)) for q in L]; Q = [2 * Q[0] - Q[1]] + Q + [2 * Q[-1] - Q[-2]]; o = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = Q[i - 1:i + 3]; o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [Q[-2]]
def rope(p, L, r, S=BOTH, k=3, pitch=12., n=6, w=.5, off=(0, 0)):                                              # braided cable: dark core, light strands wound both ways
    P = np.array(path3(L, n)); P[:, 1] += off[0]; P[:, 2] += off[1]; D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; N_ = max(8, int(D[-1] / pitch * 5)); t = np.linspace(0, D[-1], N_ + 1); C = np.stack([np.interp(t, D, P[:, i]) for i in range(3)], 1); T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]
    U = np.cross(T_, [0, 1., 0.]); U = np.where(np.linalg.norm(U, axis=1)[:, None] < .2, np.cross(T_, [0, 0, 1.]), U); U /= np.linalg.norm(U, axis=1)[:, None]; V_ = np.cross(T_, U)
    for s in S:
        f = lambda Q: [(q[0], s * q[1], q[2]) for q in Q]; p.append(rl(tubes([f(C[::2] if N_ % 2 == 0 else C)], r * .93, M['cbd'], 10)))
        for h, m in ((1, 'cbl'), (-1, 'cbv')):
            A = 2 * math.pi * t / pitch * h; W = [[C[i] + r * .97 * (U[i] * math.cos(A[i] + 2 * math.pi * j / k) + V_[i] * math.sin(A[i] + 2 * math.pi * j / k)) for i in range(N_ + 1)] for j in range(k)]; p.append(rl(tubes([f(q) for q in W], w, M[m], 3)))
def gl(p, T, L, w=3.4, h=.45, m='gol', n=3): on(p, T, cr_(L, n) if n else L, w, m, h)
def dbl(p, T, L, d=1.5, w=1.1, h=.4, n=3):                                                                     # twin hairline border
    P = np.array(cr_(L, n) if n else L, float); t = np.gradient(P, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None] + 1e-9; N_ = np.c_[-t[:, 1], t[:, 0]]
    for k in (-1, 1): on(p, T, [tuple(q) for q in P + N_ * d * k], w, 'gol', h)
def vine(p, T, L, r0, r1, st, w=1.1, m='gol', h=.4, sd=1, both=1, stem=1):                                     # running acanthus: curls thrown off a stem, each with a leaf
    P = np.array(cr_(L, 6), float); D = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; at = lambda d: np.array([np.interp(d, D, P[:, 0]), np.interp(d, D, P[:, 1])]); n = max(1, int(D[-1] / st))
    if stem: on(p, T, [tuple(q) for q in P], w, m, h)
    for i in range(n):
        d = (i + .5) * D[-1] / n; c = at(d); t = at(min(D[-1], d + 1)) - at(max(0, d - 1)); t /= np.hypot(*t) + 1e-9; k = sd * (1 if i % 2 else -1) if both else sd; N_ = np.array([-t[1], t[0]]) * k; r = r0 + (r1 - r0) * i / max(1, n - 1); C = c + N_ * r * 1.02; a0 = math.atan2(-N_[1], -N_[0])
        on(p, T, spir(tuple(C), r, a0, 1.35, k, 22, .16), w, m, h)
        q = C + N_ * r * .5 + t * r * 1.25; on(p, T, cr_([tuple(c + t * r * .4), tuple(C + t * r * 1.15 - N_ * r * .3), tuple(q)], 3), w * 1.5, m, h)

def glo(T, L, w, n=3, h=.5, m='vio', S=BOTH): on(GLW if m == 'vio' else GLB_, T, cr_(L, n) if n else L, w, m, h, 1, S)
def cps(L, w, n=3):                                                                                           # capsule outline w px wide round a path
    P = np.array(L, float); t = np.gradient(P, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None] + 1e-9; N_ = np.c_[-t[:, 1], t[:, 0]] * w / 2; f = lambda c, d, h: [tuple(c + h * (d * math.cos(a) + np.array([-d[1], d[0]]) * math.sin(a))) for a in np.linspace(math.pi / 2, -math.pi / 2, n + 2)[1:-1]]
    return [tuple(q) for q in P + N_] + f(P[-1], t[-1], w / 2) + [tuple(q) for q in (P - N_)[::-1]] + f(P[0], -t[0], w / 2)
def shs(p, T, P, h=.55, m='gld', S=BOTH):                                                                            # same, lighter mesh for small slots
    o = []; U = [u for u, _ in P]; n = max(5, int((max(U) - min(U)) / 6.5) + 1); rows = []
    for u in [min(U) + (max(U) - min(U)) * q for q in sorted(set([.006, .03, .97, .994] + list(np.linspace(.05, .95, n))))]:
        vs = []
        for (a, b), (c, d) in zip(P, P[1:] + P[:1]):
            if (a - u) * (c - u) < 0: vs.append(b + (d - b) * (u - a) / (c - a))
        if len(vs) < 2: continue
        r = []
        for t in np.linspace(0, 1, 5):
            A_, B_ = Vector(V3(u, min(vs) + (max(vs) - min(vs)) * t, 80)), Vector(V3(u, min(vs) + (max(vs) - min(vs)) * t, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
            if q[0]: nn = q[1] if q[1].dot(A_ - B_) > 0 else -q[1]; r.append((q[0] + nn * h, q[0] - nn * .4))
        if len(r) == 5: rows.append(r)
    V = [q[0] for r in rows for q in r] + [q[1] for r in rows for q in r]; N_ = len(rows) * 5; F = []
    for i in range(len(rows) - 1):
        for j in range(4): a = i * 5 + j; F += [(a, a + 1, a + 6, a + 5), (N_ + a, N_ + a + 5, N_ + a + 6, N_ + a + 1)]
        for j in (0, 4): a = i * 5 + j; F.append((a, a + 5, N_ + a + 5, N_ + a))
    for i in (0, len(rows) - 1):
        for j in range(4): a = i * 5 + j; F.append((a, a + 1, N_ + a + 1, N_ + a))
    for s in S:
        q = mat(_mesh('blt', [(v.x, s * v.y, v.z) for v in V], F, M[m]), M[m]); b_ = bmesh.new(); b_.from_mesh(q.data); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(q.data); b_.free(); p.append(q)
    return tree(p[-2] if len(S) > 1 else p[-1])

import mathutils as _mu
def slot3(p, T, L, w, m='vio', n=3, rim='gol', a=0., b=1., gw=.42):                                              # glowing slot: gold rim, black well, tube of light
    P = np.array(cr_(L, n) if n else L, float); k = len(P); shs(p, T, cps(P, w), .3, rim); shs(p, T, cps(P, w * .72), .45, 'kkk'); Q = P[int(a * k):max(int(math.ceil(b * k)), int(a * k) + 2)]; shs(GLW if m == 'vio' else GLB_, T, cps(Q, w * gw), .7, 'vio' if m == 'vio' else m)

def pad(p, T, u, v, ru, rv, h, m, n=6, a0=0., S=BOTH):                                                          # raised pebble with sloped sides, set in whatever wall is there
    def hit_(T, a, b):
        try: return hit2(T, a, b)
        except Exception: return None
    c = hit_(T, u, v); L = [hit_(T, u + ru * k * math.cos(a0 + 2 * math.pi * i / n), v + rv * k * math.sin(a0 + 2 * math.pi * i / n)) for k in (1, .84) for i in range(n)]
    if c is None or any(q is None for q in L): return
    N_ = Vector(c[1]); N_ = N_ if N_.y > 0 else -N_; V = [Vector(q[0]) - N_ * .25 for q in L[:n]] + [Vector(q[0]) + N_ * h for q in L[n:]]; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))]
    for s in S: p.append(mat(_mesh('pad', [(v.x, s * v.y, v.z) for v in V], F if s > 0 else [f[::-1] for f in F], M[m]), M[m]))
def inpoly(P, u, v): return sum((a[1] > v) != (b[1] > v) and u < (b[0] - a[0]) * (v - a[1]) / (b[1] - a[1]) + a[0] for a, b in zip(P, P[1:] + P[:1])) % 2 == 1

def ck(P, n=2, keep=(), r=.25):                                                                                # corner-cutting: rounds a traced outline, corners listed in keep stay sharp
    K = {tuple(P[i]) for i in keep}
    for _ in range(n):
        o = []
        for i, c in enumerate(P):
            if tuple(c) in K: o.append(c); continue
            a, b = P[i - 1], P[(i + 1) % len(P)]; o += [(c[0] + (a[0] - c[0]) * r, c[1] + (a[1] - c[1]) * r), (c[0] + (b[0] - c[0]) * r, c[1] + (b[1] - c[1]) * r)]
        P = o
    return P

def fil3(p, T, P, w, rmax, m, h=.3):                                                                           # engraved scrollwork: big double-line volutes first, then ever smaller curls until the panel is full
    R = random.Random(int(P[0][0] * 7)); U = [a for a, _ in P]; V_ = [b for _, b in P]; E = np.array(list(zip(P, P[1:] + P[:1])), float); A, B = E[:, 0], E[:, 1]; D = B - A; Q = np.array([(R.uniform(min(U), max(U)), R.uniform(min(V_), max(V_))) for _ in range(2600)]); Q = Q[[inpoly(P, *q) for q in Q]]
    t = np.clip(((Q[:, None] - A) * D).sum(2) / ((D ** 2).sum(1) + 1e-9), 0, 1); d = np.linalg.norm(Q[:, None] - A - t[..., None] * D, axis=2).min(1) - .7; C = []
    while len(C) < 90:
        i = int(np.argmax(d)); r = min(float(d[i]), rmax)
        if r < 1.15: break
        c = Q[i]; C.append((c[0], c[1], r)); d = np.minimum(d, np.linalg.norm(Q - c, axis=1) - r - .15)
    for i, (u, v, r) in enumerate(C):
        o = min((q for q in C if q[:2] != (u, v)), key=lambda q: math.hypot(q[0] - u, q[1] - v) - q[2], default=(u + 1, v, 0)); a = math.atan2(o[1] - v, o[0] - u); k = 1 if i % 2 else -1; big = r > 3.6
        on(p, T, spir((u, v), r * .98, a, 2.1 if big else 1.2, k, 26 if big else 10, .14), w, m, h)
        if big: on(p, T, [(u + r * 1.0 * math.cos(b), v + r * 1.0 * math.sin(b)) for b in np.linspace(a + .5, a + 5.6, 18)], w * .8, m, h)
        if r > 2: s_ = a + k * 2.4; on(p, T, [(u + r * .62 * math.cos(s_), v + r * .62 * math.sin(s_)), (u + r * .34 * math.cos(s_ + .7 * k), v + r * .34 * math.sin(s_ + .7 * k))], w * 1.5, m, h)
    return C

def cw_(P): return P if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) > 0 else P[::-1]
def msh_(V, F, m): o = fix_(mat(_mesh('rf', [tuple(map(float, q)) for q in V], F, m), m)); return o
def roll(p, P, Y, w, R, m, n=7):                                                                                # solid whose edges are truly rounded over: outline stepped in along a quarter circle, both flanks
    P = cw_([tuple(map(float, q)) for q in Q_(P, Y)]); N = len(P); A = np.linspace(0, math.pi / 2, n); S_ = [(R * (1 - math.cos(a)), -w + R - R * math.sin(a)) for a in A][::-1] + [(R * (1 - math.cos(a)), w - R + R * math.sin(a)) for a in A]
    V = [(x, y, z) for d, y in S_ for x, z in inset(P, d)]; F = [(i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j) for i in range(len(S_) - 1) for j in range(N)]
    p.append(rl(msh_(V, F, M[m])))
    for k in (0, len(S_) - 1): q = [(V[k * N + j][0], V[k * N + j][2]) for j in range(N)]; y = V[k * N][1]; p.append(rl(yp(q, min(y, y - .3 * (1 if y > 0 else -1)), max(y, y - .3 * (1 if y > 0 else -1)), M[m])))
def lip(p, H, Y, Rf, D, m, n=9, e=.5):                                                                          # rolled lip round a hole: Rf(angle) = how far the roll reaches out, D = how deep it goes
    P = cw_([tuple(map(float, q)) for q in Q_(H, Y)]); P = np.array(P); c = P.mean(0); t = np.roll(P, -1, 0) - np.roll(P, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None]; nr = np.c_[t[:, 1], -t[:, 0]]; r = np.array([Rf(math.atan2(*(q - c)[::-1])) for q in P]); N = len(P)
    K = [(1 - math.sin(a), 1 - math.cos(a)) for a in np.linspace(0, math.pi / 2, n)]
    for s in BOTH:
        R_ = [(P + nr * (r * f)[:, None], s * (Y - D * g)) for f, g in K] + [(P, s * (Y - D - 3)), (P + nr * (r + e)[:, None], s * (Y - D - 3)), (P + nr * (r + e)[:, None], s * (Y + .02))]
        V = [(x, y, z) for q, y in R_ for x, z in q]; L = len(R_); p.append(rl(msh_(V, [(i * N + j, i * N + (j + 1) % N, ((i + 1) % L) * N + (j + 1) % N, ((i + 1) % L) * N + j) for i in range(L) for j in range(N)], M[m])))
    return [tuple(q) for q in P + nr * r[:, None]]

def pf(T):                                                                                                     # body section law: rows (x, [(half width, z) from keel to crown]), blended along the bore
    X_s = [-r[0] for r in T]; A = np.array([r[1] for r in T], float)
    def f(x, d=0):
        H = [(float(np.interp(-x, X_s, A[:, k, 0])), float(np.interp(-x, X_s, A[:, k, 1]))) for k in range(A.shape[1])]; n = len(H); H = [(w + d, z + (d if i == n - 1 else -d if i == 0 else 0)) for i, (w, z) in enumerate(H)]; return [(x, y, z) for y, z in H + [(-y, z) for y, z in H[::-1]]]
    return f
HGF = tabf([(0, 22.8, 52, -16, 20.4, 3), (-900, 22.8, 52, -16, 20.4, 3)])
HPF = tabf([(-540, 23.6, 53, -12, 20.6, 4), (-640, 23.8, 55, -12, 20.6, 4)])
def _hs(zs, zt):                                                                                               # receiver section: upright flank, crisp shoulder line, dished flute, rounded crown
    return [(21.4, -12), (24, -7), (24, zs - 6), (23.8, zs - 2.4), (22.8, zs - .5), (21, zs + .5), (18.6, zs + 1.), (16.6, zs + 1.9), (15.2, zs + 3.6), (14.4, zt - 5.4), (13, zt - 2.4), (10.4, zt - .6), (6, zt)]
RCF = pf([(-556, _hs(35, 51)), (-581, _hs(38, 52)), (-610, _hs(45, 56.6)), (-638, _hs(51, 63)), (-665, _hs(56.4, 69)), (-690, _hs(56.6, 70)), (-722, _hs(55.6, 70)), (-900, _hs(55.6, 70))])
LOF = pf([(0, [(9, -55), (15.6, -52.6), (19, -45), (19.4, -30), (19.4, 0)]), (-900, [(9, -55), (15.6, -52.6), (19, -45), (19.4, -30), (19.4, 0)])])
def lx_(x, L, y, z, m, n=40, S=(0,)): return [rl(axl((x, s * y if s else y, z), (-1, 0, 0), L, M[m], n)) for s in S]
def rod_(p, x0, x1, y, z, r, m, n=28, S=BOTH, c=.6): p += lx_(x0, [(0, 0), (0, r - c), (c, r), (x0 - x1 - c, r), (x0 - x1, r - c), (x0 - x1, 0)], y, z, m, n, S)
def helix(x0, x1, y, z, r, turns, w, m, a0=0, n=60, S=(1,), k=6): return [rl(tubes([[(x0 + (x1 - x0) * i / n, s * (y + r * math.cos(a0 + 2 * math.pi * turns * i / n)), z + r * math.sin(a0 + 2 * math.pi * turns * i / n)) for i in range(n + 1)]], w, M[m], k)) for s in S]
def braid(p, x0, x1, y, z, r, S=BOTH, pitch=26., k=5, z1=None):                                                     # lit plasma rope: strands lying side by side, glowing, pale and dark ones in turn
    z1 = z if z1 is None else z1; pitch = r * 8.5; N_ = max(12, int(abs(x1 - x0) / pitch * 16)); n = 36; seq = ('vio', 'pnk', 'vio', 'cbd', 'vio', 'cbl', 'cbd', 'vio', 'cbd'); at = lambda i, a: (x0 + (x1 - x0) * i / N_, y + r * .88 * math.cos(a), z + (z1 - z) * i / N_ + r * .88 * math.sin(a))
    for s in S:
        p.append(rl(tubes([[(x0 + (x1 - x0) * i / 6, s * y, z + (z1 - z) * i / 6) for i in range(7)]], r * .88, M['cbd'], 14)))
        for m in ('vio', 'pnk', 'cbl', 'cbd'):
            J_ = [j for j in range(n) if seq[j % 9] == m]; q = rl(tubes([[(c[0], s * c[1], c[2]) for c in (at(i, 2 * math.pi * (j / n + i * abs(x1 - x0) / N_ / pitch)) for i in range(N_ + 1))] for j in J_], r * {'vio': .092, 'pnk': .07, 'cbl': .072, 'cbd': .082}[m], M[m], 4)); (GLW if m == 'vio' else p).append(q)
def obx(A, B, w, h, m, b=1.2, w1=None, h1=None, segs=1):                                                       # square bar between two points in space
    A, B = np.array(A, float), np.array(B, float); d = (B - A) / np.linalg.norm(B - A); u = np.cross(d, [0, 0, 1.]); u /= np.linalg.norm(u); v = np.cross(u, d); w1 = w1 or w; h1 = h1 or h
    return bevel(tidy(hull3([tuple(C + u * a * W + v * c * H) for C, W, H in ((A, w, h), (B, w1, h1)) for a in (-1, 1) for c in (-1, 1)], M[m])), b, segs, 24)
mir = lambda q: (q[0], -q[1], q[2])
def knot(p, T, P, st=9., w=1.1, m='gol', h=.35, bg='kkk'):                                                      # traced panel: black ground, gold border, packed knotwork
    if bg: sheet(p, T, P, .16, bg)
    gl(p, T, P + P[:1], 1.7, .45, m, 0); fil3(p, T, inset(P, 1.5), w * .86, st * 1.05, m)
def chain(p, T, A, B, n, a, w=1.1, m='gol'):                                                                   # woven border band between two photo points
    A, B = np.array(A, float), np.array(B, float); d = B - A; N_ = np.array([-d[1], d[0]]) / np.hypot(*d)
    for k in (0, math.pi): on(p, T, [tuple(A + d * i / (n * 6) + N_ * a * math.sin(math.pi * i / 6 + k)) for i in range(n * 6 + 1)], w, m, .3)
from mathutils.geometry import delaunay_2d_cdt as _cdt
def patch(p, T, P, h, m, holes=(), g=5., S=BOTH, sk=.5):                                                          # photo outline draped on the wall as one closed skin: any shape, holes allowed, follows the curve
    L = [P] + list(holes); V_, E_ = [], []
    for q in L:
        d = []
        for a, b in zip(q, q[1:] + q[:1]): n = max(1, int(math.dist(a, b) / g)); d += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
        k = len(V_); V_ += d; E_ += [(k + i, k + (i + 1) % len(d)) for i in range(len(d))]
    nb = len(V_); U = [a for a, _ in P]; W_ = [b for _, b in P]; inn = lambda u, v: inpoly(P, u, v) and not any(inpoly(q, u, v) for q in holes)
    if g < 90: V_ += [(u, v) for u in np.arange(min(U) + g / 2, max(U), g) for v in np.arange(min(W_) + g / 2, max(W_), g) if inn(u, v) and min(math.hypot(u - a, v - b) for a, b in V_[:nb]) > g * .4]
    vv, _, ff, *_r = _cdt([Vector(q) for q in V_], E_, [], 0, 1e-4); C = [tuple(q) for q in vv]; F = [f for f in ff if inn(sum(C[i][0] for i in f) / 3, sum(C[i][1] for i in f) / 3)]; H = []
    for c in C:
        try: q, n = hit2(T, *c)
        except Exception: q = None
        H.append(None if q is None else (np.array(q), np.array(n)))
    F = [f for f in F if all(H[i] is not None for i in f)]; ed = _cn(tuple(sorted((f[i], f[(i + 1) % 3]))) for f in F for i in range(3)); N_ = len(C); Z = np.zeros(3); top = [(h_[0] + h_[1] * h) if h_ else Z for h_ in H]; bot = [(h_[0] - h_[1] * sk) if h_ else Z for h_ in H]
    G = [tuple(f) for f in F] + [tuple(N_ + i for i in f[::-1]) for f in F] + [(f[(i + 1) % 3], f[i], N_ + f[i], N_ + f[(i + 1) % 3]) for f in F for i in range(3) if ed[tuple(sorted((f[i], f[(i + 1) % 3])))] == 1]
    for s in S:
        o = msh_([(q[0], s * q[1], q[2]) for q in top + bot], [f if s > 0 else f[::-1] for f in G], M[m]); b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.delete(b_, geom=[v for v in b_.verts if not v.link_faces], context='VERTS'); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(o.data); b_.free(); p.append(rl(o))
def taper(p, T, L, w0, w1, m='gol', h=.55, n=5, ball=0., S=BOTH):                                                 # engraved stroke that swells and thins like a graver cut, rounded back, optional curled ball end
    if m in ('gol', 'gdk') and h > .25: w0, w1, h, ball = w0 * 1.02 + .2, w1 * 1.0 + .2, h * 1.6, ball * 1.1
    P = np.array(cr_(L, n) if n else L, float); k = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > .05]; P = P[k]; N_ = len(P); t = np.gradient(P, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None] + 1e-9; nn = np.c_[-t[:, 1], t[:, 0]]; D = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; D /= D[-1]; R = []
    for i in range(N_):
        w = (w0 + (w1 - w0) * D[i]) / 2; r = []
        for a, hh in ((-1, -.25), (-.62, .72), (0, 1.), (.62, .72), (1, -.25)):
            try: q, nv = hit2(T, *(P[i] + nn[i] * w * a)); r.append(np.array(q) + np.array(nv) * h * hh)
            except Exception: r = None; break
        if r: R.append(r)
    if len(R) < 2: return
    if m in ('gol', 'cop') and h > .5:                                                                          # dark burr line left along both sides of the cut
        U_ = []
        for i in range(N_):
            w = (w0 + (w1 - w0) * D[i]) / 2 + .6
            try: U_.append([np.array(q) + np.array(nv) * .07 for q, nv in (hit2(T, *(P[i] + nn[i] * w * a)) for a in (-1, 0, 1))])
            except Exception: pass
        if len(U_) > 1:
            for s in S: p.append(rl(msh_([(q[0], s * q[1], q[2]) for r in U_ for q in r], [f if s > 0 else f[::-1] for i in range(len(U_) - 1) for j in (0, 1) for f in [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3)]], M['bur'])))
            for o in p[-len(S):]:
                b_ = bmesh.new(); b_.from_mesh(o.data)
                if sum(f.normal.y * f.calc_area() for f in b_.faces) * (1 if sum(v.co.y for v in b_.verts) > 0 else -1) < 0: bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data)
                b_.free()
    V = [tuple(q) for r in R for q in r]; F = [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(len(R) - 1) for j in range(4)] + [(0, 1, 2, 3, 4), tuple(range(len(V) - 5, len(V)))[::-1]]
    for s in S:
        o = msh_([(a, s * b, c) for a, b, c in V], F, M[m]); b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(o.data)
        if b_.faces and sum(f.normal.y * f.calc_area() for f in b_.faces) * s < 0: bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data)
        b_.free(); p.append(rl(o))
    if ball: c = P[-1]; pad(p, T, c[0], c[1], ball, ball, h * 1.1, m, 10, 0, S)
def scro(p, T, L, **k):                                                                                        # list of (points, start width, end width[, ball])
    for q in L: taper(p, T, q[0], q[1], q[2], ball=q[3] if len(q) > 3 else 0, **k)
def curl_(p, T, c, r, a0, k, tn=1.15, w0=2.4, w1=1.2, ball=1.7, m='gol'): taper(p, T, spir(c, r, a0, tn, k, 20, .2), w0, w1, m, n=0, ball=ball)

_wt0 = wt
def wt(t, c, ex, ez, h, m, th=.35, jm=1.0):                                                                    # same lettering in a slim DIN face, a touch of tracking
    fl_ = bpy.data.fonts.load; F_ = 'C:/Windows/Fonts/bahnschrift.ttf'
    cu = bpy.data.curves.new('wt', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = th; cu.resolution_u = 2; cu.space_character = 1.08; cu.font = fl_(F_, check_existing=True)
    ob = bpy.data.objects.new('wt', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ex, ez = _nv(ex), _nv(ez); n = np.cross(ex, ez)
    V = [tuple(at3(*(np.array(c, float) + ex * v.co.x * jm + ez * v.co.y + n * v.co.z))) for v in me.vertices]; F = [tuple(q.vertices) for q in me.polygons]; ob.to_mesh_clear(); bpy.data.objects.remove(ob); o = mat(_mesh('wt', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
def blade_(p, P, Y, w, R, m): q = pill(Q_(cr_(P, 3, 1), Y), w, R, m, 6); p += q if isinstance(q, (list, tuple)) else [q]

# ---- PROPER USE: shoulder launcher. px outlines through the solved camera, round parts in real mm
def smooth_ang(o):                                                                                            # same as shade-smooth-by-angle (0.6 rad), straight on the mesh: no scene-wide operator
    b = bmesh.new(); b.from_mesh(o.data)
    for f in b.faces: f.smooth = True
    for e in b.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(9) <= .6
    b.to_mesh(o.data); b.free(); return o
HL = lambda *a: rl(loftc(*a))
def RZ(P, r):                                                                                                 # photo px -> (x, z) where the ray meets a tube of radius r round the bore
    o = []
    for u, v in P:
        R = CAM.ray(u, v); k = np.array([CAM.Y @ R, CAM.Z @ R]); T = -np.array([CAM.Y @ CAM.T, CAM.Z @ CAM.T]); A = k @ k; B = 2 * k @ T; D = max(0, B * B - 4 * A * (T @ T - r * r)); q = R * (-B - math.sqrt(D)) / (2 * A) - CAM.T; o.append((float(CAM.X @ q), float(CAM.Z @ q)))
    return o
def cpt(x, a, r): a = math.radians(a); return (x, r * math.cos(a), r * math.sin(a))
def cst(p, L, w, r, h, m, sk=.4, cl=False):                                                                   # raised bar on the tube: path in (x, degrees), square shoulders with a small chamfer
    P = np.array([(x, math.radians(a) * r) for x, a in L], float); t = np.gradient(P, axis=0) if len(P) > 2 else np.repeat([P[1] - P[0]], 2, 0); t /= np.hypot(*t.T)[:, None]; n = np.c_[-t[:, 1], t[:, 0]]
    if len(P) > 2:
        for i in range(1, len(P) - 1): a = P[i] - P[i - 1]; b = P[i + 1] - P[i]; a = a / np.hypot(*a); b = b / np.hypot(*b); q = np.array([-(a + b)[1], (a + b)[0]]); q = q / (np.hypot(*q) + 1e-9); n[i] = q / max(.45, q @ np.array([-a[1], a[0]]))
    S_ = [[cpt(q[0], math.degrees(q[1] / r), rr) for q, rr in ((c + e * w / 2, r - sk), (c + e * w / 2, r + h * .6), (c + e * w * .36, r + h), (c - e * w * .36, r + h), (c - e * w / 2, r + h * .6), (c - e * w / 2, r - sk))] for c, e in zip(P, n)]
    p.append(HL(S_, m))
def cblk(p, x0, x1, a0, a1, r0, r1, m, b=.5, n=0):                                                            # curved block on the tube
    n = n or max(2, int(abs(a1 - a0) / 5)); S_ = [[cpt(x0, a, r0), cpt(x0, a, r1 - b), cpt(x0 - b, a, r1), cpt(x1 + b, a, r1), cpt(x1, a, r1 - b), cpt(x1, a, r0)] for a in np.linspace(a0, a1, n + 1)]; p.append(HL(S_, m))
def ctx(p, t, x0, x1, a, r, h, m, S=BOTH, th=.3):                                                             # lettering wrapped round the tube, reads right on both sides
    for s in S:
        cu = bpy.data.curves.new('ct', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = th; cu.resolution_u = 2; cu.font = bpy.data.fonts.load('C:/Windows/Fonts/bahnschrift.ttf', check_existing=True); ob = bpy.data.objects.new('ct', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        X = [v.co.x for v in me.vertices]; k = abs(x1 - x0) / (max(X) - min(X)); V = []
        for v in me.vertices: q = cpt((x0 + x1) / 2 - s * v.co.x * k, a + math.degrees(v.co.y / r), r + v.co.z); V.append((q[0], s * q[1], q[2]))
        F = [tuple(q.vertices) for q in me.polygons]; ob.to_mesh_clear(); bpy.data.objects.remove(ob); o = msh_(V, F, M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); p.append(rl(o))
def ring_(p, x, L, m, n=72): p.append(lxt(x, L, 0, m, n))
def drape(p, T, P, h, m, holes=(), e=1.2, g=6., S=BOTH, m2=None):                                              # thick plate following the tube with a stepped, lit edge
    patch(p, T, P, h * .72, m, holes, g, S)
    for q in [P] + list(holes): taper(p, T, q + q[:1], e, e, m2 or 'edg', h * .84, 0, S=S)
def flat_(p, P, Y, h, m, b=.3, S=BOTH, sk=.6):                                                                 # flat raised plate on a side wall
    for s in S: Q = Q_(P, Y); p.append(bevel(yp(Q, min(s * (Y - sk), s * (Y + h)), max(s * (Y - sk), s * (Y + h)), M[m]), b, 1, 28))
def hexs(p, u, v, Y, r, m='stl', S=BOTH):                                                                     # pan screw on a flat wall
    x, z = q2(u, v, Y)
    for s in S: p.append(rl(axl((x, s * (Y - .4), z), (0, s, 0), [(0, 0), (0, r), (.9, r), (1.3, r * .8), (1.3, r * .55), (.5, r * .5), (.5, 0)], M[m], 20))); p.append(rl(axl((x, s * (Y - .5), z), (0, s, 0), [(0, r * 1.02), (0, r * 1.3), (.7, r * 1.3), (.7, r * 1.02), (0, r * 1.02)], M['blk'], 20)))
def tube_o(r, x0, x1, m='prl', n=72): return lxt(x0, [(0, 0), (0, r), (x0 - x1, r), (x0 - x1, 0)], 0, m, n)
def pth(P, Y): return [q3(u, v, Y) for u, v in P]
def rod(p, P, Y, r, m, n=10, sm=4, S=BOTH):                                                                   # pipe through photo points at depth Y
    L = cr3(pth(P, Y), sm) if sm and len(P) > 2 else pth(P, Y)
    for s in S: p.append(rl(tubes([[(a, s * b, c) for a, b, c in L]], r, M[m], n)))

def ftx(p, t, a, b, Y, h, m, bold=.16, S=BOTH):                                                               # bold flat lettering between two photo points, stretched to fit
    A = np.array(q2(*a, Y)); B = np.array(q2(*b, Y)); d = B - A; L_ = np.hypot(*d); d /= L_; c = (A + B) / 2
    for s in S:
        cu = bpy.data.curves.new('ft', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .15; cu.offset = bold; cu.resolution_u = 2; cu.font = bpy.data.fonts.load('C:/Windows/Fonts/bahnschrift.ttf', check_existing=True); ob = bpy.data.objects.new('ft', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        X = [v.co.x for v in me.vertices]; k = L_ / (max(X) - min(X)); n = np.array([d[1], -d[0]]); n = n if n[1] > 0 else -n; V = []
        for v in me.vertices: q = c + d * v.co.x * k * s + n * v.co.y; V.append((q[0], s * (Y + v.co.z), q[1]))
        F = [tuple(q.vertices) for q in me.polygons]; ob.to_mesh_clear(); bpy.data.objects.remove(ob); o = msh_(V, F, M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); p.append(rl(o))
def secs(p, L, m, b=0): o = HL(L, m); p.append(bevel(o, b, 2, 30) if b else o)
def limb(p, rows, m, e=2.5, n=44, sm=5):                                                                      # grip lofted from cross-sections: front/back silhouette points (photo px) + half width; thickness seen by the camera is taken off
    K = cr3([(a, b, c) for a, b, c, d, w in rows], sm); K2 = cr3([(d, w, 0) if 0 else (d, w, 0) for a, b, c, d, w in rows], sm); L = []
    for (fu, fv, bu), (bv_, w, _) in zip(K, K2):
        a, b = np.array(q2(fu, fv, 0)), np.array(q2(bu, bv_, 0)); c = (a + b) / 2; h = (b - a) / 2; A = np.hypot(*h); k = max(A * .45, math.sqrt(max(A * A - (.70 * w) ** 2, 1))) / A; h = h * k; r = []
        for t in np.linspace(0, 2 * math.pi, n, endpoint=False): cs, sn = math.cos(t), math.sin(t); q = c + h * math.copysign(abs(cs) ** (2 / e), cs); r.append((q[0], w * math.copysign(abs(sn) ** (2 / e), sn), q[1]))
        L.append(r)
    o = HL(L, m); p.append(o); return o
def knurl(p, T, P, st, w, m, h, S=BOTH, a1=52, a2=-52):                                                       # raised diamond mesh clipped to an outline
    for a in (a1, a2):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); n = np.array([-d[1], d[0]]); C = np.mean(P, 0); R_ = max(math.dist(q, C) for q in P)
        for o in np.arange(-R_, R_, st):
            run = []
            for t in np.arange(-R_, R_ + 3, 3.):
                q = C + n * o + d * t; ok = inpoly(P, *q)
                if ok: run.append(tuple(q))
                if (not ok or t >= R_) and run:
                    if len(run) > 1: taper(p, T, run, w, w, m, h, 0, S=S)
                    run = []
def build_muzzle():                                                                                           # bronze muzzle ring: keyed mouth, glyph bands, stepped triangles, four long ports
    p = []; o = lxt(0, [(1.5, 43), (0, 44), (0, 49), (1.2, 50), (72, 50), (72, 40), (10, 40), (10, 43)], 0, 'brz', 96); o = rl(o)
    C_ = []
    for a0, a1 in ((33, 47), (-43, -29)):
        for s in BOTH: C_.append(rl(loftc([[(x, s * r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for x, r in ((-7.5, 46.4), (-7.5, 56), (-65.5, 56), (-65.5, 46.4))] for a in np.linspace(a0, a1, 5)], 'brd')))
    o = cut(o, *C_); p.append(bevel(rl(tidy(o)), .5, 2, 32))
    for a0, a1 in ((33, 47), (-43, -29)):
        for s in (0, 1):
            f = (lambda a: a) if not s else (lambda a: 180 - a); b0, b1 = sorted((f(a0), f(a1))); cst(p, [(-9, b0 + 2.2), (-64, b0 + 2.2)], 1.6, 46.4, .8, 'brl'); [cblk(p, -11 - i * 3.3, -13 - i * 3.3, b0 + 3.6, b0 + 6.4, 46, 47.1, 'brl', .25, 1) for i in range(16)]
    # keyed plate set back in the mouth, four notches
    for k in range(4):
        a = np.linspace(k * 90 + 10, k * 90 + 80, 14); p.append(bevel(HL([[cpt(-5, q, 44), cpt(-5, q, 33 + 2.6 * abs(q - k * 90 - 45) / 32), cpt(-6, q, 32 + 2.6 * abs(q - k * 90 - 45) / 32), cpt(-15, q, 32 + 2.6 * abs(q - k * 90 - 45) / 32), cpt(-15, q, 44)] for q in a], 'brz'), .5, 1, 30))
    ring_(p, -11, [(0, 40), (0, 44), (2, 44), (2, 40), (0, 40)], 'brd'); ring_(p, -13, [(0, 38.5), (0, 41), (75, 41), (75, 38.5), (0, 38.5)], 'kkk'); [ring_(p, -26 - i * 14, [(0, 37), (0, 39), (1.6, 39), (1.6, 37), (0, 37)], 'chd', 64) for i in range(4)]; ring_(p, -84, [(0, 0), (0, 40), (3, 40), (3, 0)], 'kkk'); ring_(p, -79, [(0, 0), (1.4, 9), (0, 20), (3, 30), (5, 30), (5, 0)], 'chd', 48)
    # face engraving: two beaded rows
    ring_(p, .6, [(0, 43.4), (0, 49.4), (1, 49.4), (1, 43.4), (0, 43.4)], 'brf', 96)
    for r, n, w in ((48.6, 120, .55), (46.5, 110, 1.05), (44.4, 104, .55)):
        for i in range(n): a = 2 * math.pi * i / n; k = .75 if (i % 4) else .4; p.append(hull3([(x, (r + dr * w * k) * math.cos(a + da), (r + dr * w * k) * math.sin(a + da)) for x in (.4, .85) for dr in (-1, 1) for da in (-.018, .012)], M['brl' if i % 3 else 'brd']))
    for r in (47.7, 45.3): ring_(p, 1.0, [(0, r - .22), (0, r + .22), (1, r + .22), (1, r - .22), (0, r - .22)], 'brd', 96)
    ga = lambda a: not any(lo - 1 < b < hi + 1 for lo, hi in ((33, 47), (-43, -29), (133, 147), (209, 223), (317, 331)) for b in (a, a - 360))
    AR = ((-28, 32), (48, 132), (148, 208), (224, 316))
    for x0, x1 in ((-10.6, -27.6), (-31.4, -50.8)): [cblk(p, x0, x1, a, b, 49.7, 50.16, 'brd', .1) for a, b in AR]
    for x, w in ((-10.2, .7), (-17.4, .8), (-19, .6), (-24.4, .8), (-28.6, 1.), (-30.6, .7), (-52, .8), (-54.6, 1.2), (-66.5, 1.), (-69, 1.)):
        ring_(p, x, [(0, 49.6), (0, 50.35), (w, 50.35), (w, 49.6), (0, 49.6)], 'chd' if w >= .8 else 'brl', 96) if x < -65.6 or x > -8 else [cst(p, [(x, q) for q in np.linspace(a, b, max(3, int((b - a) / 5)))], w, 50, .4, 'chd' if w >= .8 else 'brl') for a, b in ((-28, 32), (48, 132), (148, 208), (224, 316))]
    for k, a in enumerate(np.arange(0, 360, 3.)):                                                              # rows of small stepped glyphs standing out of the dark ground
        if not ga(a) or not ga(a + 2.2): continue
        g3 = k % 4; cblk(p, -11.8, (-15.6, -13.2, -15.6, -14.2)[g3], a, a + 1.9, 49.9, 50.75, ('brz', 'brl', 'brz', 'brz')[g3], .18, 1); g3 == 1 and cblk(p, -14.2, -15.8, a, a + 1.9, 49.9, 50.75, 'brz', .18, 1)
        cblk(p, -20.4, -21.8, a + .2, a + 2.1, 49.9, 50.65, 'brl', .18, 1); (k % 2) and cblk(p, -22.6, -23.8, a, a + 1.6, 49.9, 50.65, 'brz', .18, 1)
        cblk(p, -32., -32.9, a + .3, a + 1.9, 49.9, 50.75, 'brl', .18, 1); cblk(p, -49.3, -50.2, a + .3, a + 1.9, 49.9, 50.75, 'brl', .18, 1)
    for c0, c1 in AR:                                                                                         # nested triangles, solid fan between them, all inside one zone
        n = max(1, round((c1 - c0) / 30)); st = (c1 - c0) / n
        for j in range(n):
            a = c0 + st * (j + .5); H_ = st / 2 - .8
            for i in range(5):
                q = H_ * (1 - i * .19)
                if q > 1.5: cst(p, [(-34.2, a - q), (-34.2 - 14 * q / H_, a), (-34.2, a + q)], 1.35, 50, .85, 'brl' if i in (0, 3) else 'brz')
            for i in range(4):
                q = H_ * (.86 - i * .23)
                for sg in (-1, 1): cst(p, [(-48.4, a + sg * (H_ - .2)), (-48.4 + 14 * (q / H_) * .94, a + sg * (H_ - .2)), (-48.4, a + sg * (H_ - q))][:: 1][1:], 1.2, 50, .75, 'brl' if i == 1 else 'brz')
    return J('Muzzle', p)
def build_tube():                                                                                             # pearl launch tube with seam, bands, firing chamber window, dark collars
    p = []; o = lxt(-71, [(0, 40), (0, 49.4), (.6, 50), (418, 50), (418.6, 49.3), (419.4, 49.3), (420, 50), (731, 50), (731, 40), (0, 40)], 0, 'prl', 96)
    W = RZ([(862, 256), (946, 254), (952, 268), (953, 300), (947, 318), (862, 320)], 50); o = cut(rl(o), yp(W, 10, 70, M['prl'])); p.append(bevel(rl(tidy(o)), .5, 2, 34)); T = tmp_(tube_o(50, -60, -880))
    ring_(p, -802, [(0, 40), (0, 50.3), (5.4, 50.3), (5.4, 40), (0, 40)], 'brz', 96); ring_(p, -807.4, [(0, 40), (0, 49.6), (1, 49.6), (1, 50), (36, 50), (37, 49.4), (37, 40), (0, 40)], 'prl', 96)
    ring_(p, -844, [(0, 38), (0, 50.6), (1, 51.4), (6, 51.4), (7, 50.4), (7, 48.4), (9, 48.4), (9, 49.6), (15, 49.6), (16, 48.6), (16, 38), (0, 38)], 'blu', 96); ring_(p, -860, [(0, 38), (0, 46.6), (2, 46.6), (2, 48.4), (16, 48.4), (17.4, 47.6), (17.4, 45.4), (20, 45.4), (20, 47.4), (27, 47.4), (28, 46.4), (28, 38), (0, 38)], 'chg', 96); ring_(p, -888, [(0, 38), (0, 44.6), (12, 44.6), (12, 38), (0, 38)], 'chd', 96)
    for P in ([(172, 327.5), (190, 326.6)], [(172, 378), (182, 377)], [(540, 351), (572, 349)]): taper(p, T, P, 2.4, 2.4, 'sem', .12, 0)
    # firing chamber: steel frame, plasma core between caps, field coils
    rc_ = lambda P, r: [tuple(q) for q in rcm(P, r)]; FO = [(862, 251.5), (938, 248.4), (947, 254), (953, 270), (954, 300), (949, 317), (940, 322.6), (862, 326)]; FI = [(862, 261.6), (938, 259.4), (943, 263), (945.6, 275), (946, 300), (943.6, 310), (938, 313.6), (862, 316)]; FO = rc_([(812, 254), (941, 248), (954.6, 276), (954, 304), (942, 323), (862, 326), (862, 262), (812, 262)], 7); FI = rc_([(864, 261.6), (942, 259), (946.4, 270), (946.4, 304), (941, 314), (864, 316)], 5)
    patch(p, T, FO, 1.6, 'chg', [FI], 5., (1,)); taper(p, T, FO + FO[:1], 1.4, 1.4, 'edg', 1.5, 0, S=(1,)); taper(p, T, FI + FI[:1], 1.4, 1.4, 'edg', 1.4, 0, S=(1,))
    p.append(lxt(-660, [(0, 0), (0, 25), (150, 25), (150, 0)], 0, 'vdk', 40)); y0 = 34
    GLW.append(rl(tubes([[(-690, y0, 3), (-741, y0, 3)]], 7.6, M['vio'], 24)))
    for a in np.linspace(0, 2 * math.pi, 12, endpoint=False): p.append(rl(tubes([[(-690, y0 + 10 * math.cos(a), 3 + 10 * math.sin(a)), (-742, y0 + 10 * math.cos(a), 3 + 10 * math.sin(a))]], .35, M['chl'], 6)))
    for i in range(4): p.append(rl(axl((-694 - i * 14, y0, 3), (1, 0, 0), [(0, 8.6), (0, 10.4), (1.3, 10.4), (1.3, 8.6), (0, 8.6)], M['chd'], 32)))
    for zz in (-13.6, 19.6): GLW.append(bevel(bx(-690, -742, y0 + 2, y0 + 5.6, zz * .86 - .5, zz * .86 + 1.3, M['vio'], 0), .4)); p.append(rl(tubes([[(-690, y0 + 6, zz * .86 + .4), (-745, y0 + 6, zz * .86 + .4)]], 1., M['chl'], 10)))
    [p.append(rl(axl((x, 0, 3), (-1, 0, 0), [(0, 30), (0, 45), (2.4, 45), (2.4, 30), (0, 30)], M['chd'], 48))) for x in (-766, -774)]
    p.append(rl(axl((-741, y0, 3), (-1, 0, 0), [(0, 0), (0, 12), (2, 14), (4, 14), (5, 11), (9, 11), (13, 8.6), (15.6, 4), (16, 0)], M['chl'], 40))); p.append(rl(axl((-743, y0, 3), (-1, 0, 0), [(0, 13.4), (0, 15.4), (2.4, 15.4), (2.4, 13.4), (0, 13.4)], M['chd'], 36)))
    for i in range(6): a = math.pi / 3 * i; p.append(rl(tubes([[(-746, y0 + 15 * math.cos(a), 3 + 15 * math.sin(a)), (-757, y0 + 11 * math.cos(a), 3 + 11 * math.sin(a))]], 1.3, M['chl'], 8)))
    GLW.append(rl(axl((-757, y0, 3), (-1, 0, 0), [(0, 0), (0, 7), (3, 6), (6, 0)], M['vio'], 24)))
    # right flank: service hatch with latches and a charge light, so the far side is not a bare pipe
    HP = [tuple(q) for q in rcm([(706, 262), (872, 254), (876, 312), (708, 322)], 7)]; patch(p, T, HP, .7, 'prl', g=6., S=(-1,)); taper(p, T, HP + HP[:1], 1.5, 1.5, 'chg', .95, 0, S=(-1,)); taper(p, T, [(730, 306), (806, 301.6)], 5., 5., 'blk', 1.0, 0, S=(-1,)); taper(GLW, T, [(733, 305.8), (803, 301.8)], 2.4, 2.4, 'vio', 1.5, 0, S=(-1,))
    for x in (-556, -650): cblk(p, x, x - 16, 188 - 26, 188 - 12, 49.6, 52.6, 'chg', .7); cblk(p, x - 5, x - 11, 188 - 30, 188 - 10, 49.6, 53.6, 'gun', .6)
    ctx(p, 'VULCAN IV', -588, -642, 9, 50.7, 6., 'chd', S=(-1,), th=.25)
    return J('Tube', p)
VT = [[(1072, 236), (1114, 231.6), (1129, 238), (1135.6, 251), (1130.6, 267), (1112, 268)], [(1132, 236), (1163, 229.6), (1180, 236), (1187, 249), (1182.6, 265), (1163, 266)], [(1184, 233), (1213, 227.6), (1229, 234), (1236, 247), (1230.6, 262), (1212.6, 262.6)], [(1231, 231), (1261, 226), (1276, 231), (1283, 244), (1277, 260), (1261, 260.4)]]
VB = [[(1160, 285.6), (1180, 283.6), (1186, 292), (1186, 304), (1174, 317), (1150, 319), (1138, 314)], [(1211, 282.4), (1230, 280.6), (1235.6, 289), (1235.6, 300), (1224, 312), (1200, 314.6), (1188, 310)], [(1262, 279.6), (1279, 278), (1284, 285), (1284, 296), (1272, 307), (1248, 310), (1236, 306)]]
def build_barrel():                                                                                           # rear tube: bronze maker's band, slashed vents over a carbon liner, domed rear cap
    p = []; ring_(p, -896, [(0, 38), (0, 44.4), (1, 45), (72, 45), (74, 44), (74, 38), (0, 38)], 'brc', 96); T = tmp_(tube_o(45, -890, -975))
    for x in (-899, -902.4, -962, -965.4): ring_(p, x, [(0, 44.6), (0, 45.6), (1.2, 45.6), (1.2, 44.6), (0, 44.6)], 'brl' if x in (-899, -965.4) else 'brd', 96)
    o = lxt(-970, [(0, 36.4), (0, 42), (1, 42.6), (321, 42.6), (321, 36.4), (0, 36.4)], 0, 'bst', 96); C_ = []
    for P in VT + VB:
        Q = RZ(P, 42.6)
        if P in VT: Q = [(x, z + (6 if z > 38 else 0)) for x, z in Q]
        else: Q = [(x, z - (6 if z < -36 else 0)) for x, z in Q]
        C_.append(yp(Q, -70, 70, M['blu']))
    o = cut(rl(o), *C_); p.append(bevel(rl(tidy(o)), .8, 2, 34)); p.append(lxt(-962, [(0, 0), (0, 38.6), (320, 38.6), (320, 0)], 0, 'crb', 96))
    TB = tmp_(tube_o(42.6, -965, -1300)); TL = tmp_(tube_o(38.6, -965, -1300))
    for P in VT: knurl(p, TL, P, 4.2, .8, 'chd', .35)
    for P in VB: [taper(p, TL, [(u, min(b for a, b in P) - 1), (u - 13, max(b for a, b in P) + 2)], 1.6, 1.6, 'chd', .5, 0) for u in np.arange(min(a for a, b in P) + 10, max(a for a, b in P) + 6, 4.4)]
    for P in VT + VB: taper(p, TB, P[(1 if P in VT else 0):] , 1.3, 1.3, 'blu', .35, 0)
    ring_(p, -1291, [(0, 36), (0, 41.8), (1.4, 41.8), (1.4, 42.6), (44, 42.6), (52, 41.4), (57.6, 37.6), (60, 32), (60, 27), (46, 20), (46, 0), (30, 0), (0, 36)], 'bst', 96); p.append(lxt(-1337.6, [(0, 0), (0, 20), (1, 20), (1, 0)], 0, 'kkk', 48))
    TC = tmp_(tube_o(42.6, -1292, -1340)); [taper(p, TC, q, 2.4, 1.6, 'edg', .35, 0) for q in ([(1315, 239), (1343, 237)], [(1314, 295), (1342, 293)], [(1310, 267), (1317, 266.6)])]
    for x in (-990, -1286): ring_(p, x, [(0, 42.4), (0, 43), (.8, 43), (.8, 42.4), (0, 42.4)], 'edg', 96)
    # anvil and flame, our own drawing, raised; maker's name wrapped under it
    A = [(1046, 270), (1052, 269), (1060, 270.4), (1086, 268.6), (1080, 275), (1074, 280), (1073, 287), (1078, 291), (1078, 295), (1060, 296.4), (1059, 292), (1064, 288), (1063, 281), (1057, 280), (1050, 276)]; patch(p, T, A, .7, 'brl', g=4.); taper(p, T, A + A[:1], 1.6, 1.6, 'brd', .85, 0)
    F = [(1056, 265), (1052, 257), (1053, 249), (1050, 243), (1056, 247), (1058, 240), (1055, 235), (1063, 241), (1066, 249), (1069, 246), (1073, 253), (1075, 260), (1070, 266), (1068, 259), (1064, 255), (1060, 260), (1061, 266)]; patch(p, T, F, .6, 'brl', g=4.); taper(p, T, F + F[:1], 1.5, 1.5, 'brd', .8, 0)
    [ctx(p, 'VULCAN IV', -907 - d, -958 - d, -22 - d * .9, 45, 7.8, m, th=t) for d, m, t in ((0, 'rsl', .9), (.7, 'brd', .6))]; [ctx(p, 'SYSTEMS', -914 - d, -950 - d, -34 - d * .7, 45, 4.4, m, th=t) for d, m, t in ((0, 'rsl', .8), (.5, 'brd', .5))]
    # clamp strap that ties the keel to the barrel
    TS = tmp_(tube_o(45.4, -930, -1110)); P = [(1078, 321), (1112, 290), (1138, 288.4), (1143, 291), (1140, 297), (1122, 318.6), (1122, 324)]; patch(p, TS, P, 2., 'blu', g=5.); taper(p, TS, P + P[:1], 1.5, 1.5, 'edg', 2., 0); cst(p, [(-976, -20), (-976, -60)], 5, 42.6, 3, 'chd'); cst(p, [(-976, 200), (-976, 240)], 5, 42.6, 3, 'chd')
    return J('Barrel', p)
def build_rail():                                                                                             # front sight bar, ledge under it, rear rail with carry loop
    p = []; p.append(bevel(bx(-10, -256, -11, 11, 55.4, 79.4, M['gun'], 0), 1.2, 2)); p.append(bevel(bx(3, -262, -11.6, 11.6, 47, 54, M['chd'], 0), .8, 2)); p.append(bevel(bx(-12, -254, -9, 9, 53, 56, M['kkk'], 0), .2))
    p.append(bevel(bx(-9.2, -11, -9.4, 9.4, 57.4, 77.4, M['chg'], 0), .5)); hexs(p, 94, 228.6, 11, 4.4, 'gun')
    for z in (57, 77.6): [p.append(bevel(bx(-14, -250, min(s * 10.6, s * 11.4), max(s * 10.6, s * 11.4), z - .5, z + .5, M['edg'], 0), .15)) for s in BOTH]
    p.append(bevel(bx(-235.6, -266, -12, 12, 79, 90, M['gun'], 0), 1)); p.append(bevel(bx(-234.6, -237, -7, 7, 81, 88, M['kkk'], 0), .3)); [p.append(bevel(bx(-234.4, -240, *sorted((s * 8, s * 12)), 80, 90.4, M['chg'], 0), .6)) for s in BOTH]
    for x0, x1 in ((-664, -842), (-856, -1334)):
        p.append(bevel(bx(x0, x1, -12, 12, 38, 50.4, M['gun'], 0), .9, 2)); p.append(bevel(bx(x0 - 3, x1 + 2, -9.6, 9.6, 50, 53, M['kkk'], 0), .2)); p.append(bevel(bx(x0 - 2, x1, -11.6, 11.6, 52.6, 57.6, M['chg'], 0), .9, 2))
        for s in BOTH: p.append(bevel(bx(x0 - 24, x1 + (18 if x0 > -800 else 120), min(s * 11.2, s * 12.7), max(s * 11.2, s * 12.7), 41, 48.6, M['chd'], 0), .5))
    # carry loop
    L = [(-1220, 56), (-1220, 82), (-1221.6, 85.6), (-1225, 87.4), (-1305, 86.6), (-1310, 84.6), (-1313, 80), (-1332, 56)]; I = [(-1224.6, 56), (-1224.6, 80.6), (-1226.6, 82.8), (-1229, 83.4), (-1302, 82.6), (-1306.4, 80.4), (-1326.4, 56)]; p.append(bevel(yp(L + I[::-1], -11.4, 11.4, M['chg']), 1.1, 2))
    return J('Rail', p)
def build_cover():                                                                                            # rose-gold top cover: rounded shoulders, brown under-chamfer, wedge tail, long recessed strip and a small slot
    p = []; SC = lambda zt, y=24.: [(y - 3.4, 40.5), (y, 53.5), (y, zt - 5), (y - .5, zt - 3), (y - 1.9, zt - 1.3), (y - 4, zt), (-(y - 4), zt), (-(y - 1.9), zt - 1.3), (-(y - .5), zt - 3), (-y, zt - 5), (-y, 53.5), (-(y - 3.4), 40.5)]
    A = lambda fx, zt, y=24.: [(fx(z), yy, z) for yy, z in SC(zt, y)]; g = lambda z: -246.6 - (86.6 - z) * .17 - max(0, 48 - z) * 1.8
    secs(p, [A(lambda z: g(z) + .1, 85.8, 23.2), A(lambda z: g(z) - .9, 86.6), A(lambda z: -552.6 + (86 - z) * .06, 86.6), A(lambda z: -553.4 + (86 - z) * .06, 85.8, 23.2)], 'rsg'); secs(p, [A(lambda z: -554.6 + (86 - z) * .06, 85.6, 23.2), A(lambda z: -555.4 + (86 - z) * .06, 86.4), A(lambda z: -571, 83.5), A(lambda z: -640, 62.6), A(lambda z: -662, 56.2), A(lambda z: -666.4, 54, 22.6)], 'rsg')
    hm = lambda x, e: [(x, s * a, z) for s, L in ((1, ((21., 40.0), (18.3, 40.0), (23.2, 53.4), (24.16, 53.3), (24.2, 52.4))),) for a, z in L]
    for s in BOTH:
        for x0, x1 in ((-268, -552.2), (-556, -664)): secs(p, [[(x, s * a, z) for x, a, z in hm(x, 0)] for x in (x0, x1)], 'rsd')
    p.append(bevel(bx(-245.6, -552, -16, 16, 86.2, 87.4, M['edg'], 0), .5)); T = tmp_(join('tc', [_dup2(k) for k in p[:2]]))
    S0 = [(478, 229.6), (654, 224), (661, 231), (471, 237.6)]; patch(p, T, S0, .35, 'rsd', g=8); patch(p, T, [(480, 233.4), (652, 227.8), (657.5, 231.2), (474, 237)], .55, 'rsl', g=8); taper(p, T, S0 + S0[:1], 1., 1., 'rsl', .75, 0); taper(p, T, [(478, 230.4), (654, 224.8)], 2., 2., 'brd', .62, 0); taper(p, T, [(653.6, 225), (660, 230.6)], 2., 2., 'brd', .62, 0)
    S1 = [(626, 201.6), (660, 200.4), (661, 205.4), (625, 206.6)]; patch(p, T, S1, .35, 'kkk', g=5); taper(p, T, S1 + S1[:1], 1.1, 1.1, 'rsd', .7, 0); taper(p, T, [(642, 204.4), (659.6, 203)], 2.6, 3.2, 'chl', .9, 0)
    flat_(p, [(730, 236), (758, 235), (758, 245.4), (729, 246.4)], 23.6, 2., 'rsd', .6)
    p.append(HL([[(q[0] + 1.4, q[1] * .985, q[2]) for q in A(g, 86.2)], [(q[0] - 2, q[1] * .985, q[2]) for q in A(g, 86.2)]], 'brd')); p.append(bevel(bx(-550, -557, -23.2, 23.2, 44, 84.6, M['brd'], 0), .3)); return J('Cover', p)
def build_sight():                                                                                            # holographic sight on a riser, reticle standing in the beam
    p = []; f = lambda P, y, w, m, b=.7: full(p, P, y, w, m, b)
    p.append(bevel(bx(-648, -712, -13, 13, 50, 79, M['gun'], 0), 1.4, 2)); p.append(bevel(bx(-688, -718, -15, 15, 67, 80, M['chd'], 0), 1)); [hexs(p, u, 204, 15, 2.4, 'chl') for u in (844.6, 853.4)]
    p.append(bevel(bx(-641, -731, -15.4, 15.4, 79.6, 84.4, M['chd'], 0), .8)); p.append(bevel(bx(-645, -726, -12, 12, 76.6, 81, M['kkk'], 0), .3)); p.append(bevel(bx(-640, -732.6, -16.6, 16.6, 83.6, 92.6, M['gun'], 0), 1.2, 2)); p.append(bevel(bx(-633.4, -652, -17.4, 17.4, 84.4, 95.2, M['chg'], 0), 1.2, 2)); p.append(bevel(bx(-632.6, -640, -11, 11, 87, 92, M['kkk'], 0), .4))
    for x, k in ((-654, 9), (-666, 8), (-676, 12)): p.append(bevel(bx(x, x - k, -17.6, 17.6, 85.4, 91.6, M['chd'], 0), .6))
    p.append(bevel(bx(-655, -684, -13, 13, 92, 95, M['chg'], 0), .7)); p.append(bevel(bx(-658, -680, -8, 8, 94, 95.6, M['kkk'], 0), .3)); [hexs(p, u, 184, 16.6, 2.2, 'chl') for u in (835, 844)]
    H = [(-684, 92), (-704.6, 109.4), (-701, 126.4), (-703.6, 128.4), (-719, 127), (-722, 125), (-732.7, 106.4), (-733.4, 92)]; o = yp(H, -17, 17, M['gun']); o = cut(o, bx(-680, -729, -14.2, 14.2, 95.4, 124.6, M['blk'], 0)); p.append(bevel(rl(tidy(o)), 1.3, 2, 32)); p.append(bevel(bx(-717, -720, -15, 15, 94, 125.4, M['kkk'], 0), .2))
    for s in BOTH:
        y = lambda a, b: (min(s * a, s * b), max(s * a, s * b)); p.append(bevel(yp([(-706, 124), (-717, 123.4), (-724.6, 110), (-708, 110)], *y(16.6, 17.5), M['chg']), .4)); p.append(bevel(yp([(-684.6, 93.4), (-705.4, 110.6), (-733, 108), (-732.8, 106), (-706, 108.2), (-687, 92.4)], *y(16.6, 17.8), M['edg']), .3))
        p.append(rl(axl((-722.6, s * 16.6, 100), (0, s, 0), [(0, 0), (0, 7.4), (3.6, 7.4), (4.4, 6.4), (4.4, 4.4), (3.6, 4), (3.6, 0)], M['chd'], 32))); p.append(bevel(bx(-721.4, -723.8, *y(20, 22), 95, 105, M['chl'], 0), .3)); [p.append(bevel(hull3([(-722.6 + (7.2 + d) * math.cos(a + e), s * yy, 100 + (7.2 + d) * math.sin(a + e)) for d in (0, .7) for e in (-.09, .09) for yy in (17.2, 20)], M['chg']), .15)) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
    # lens deep in the hood: dark glass, violet ring of light, small emitter
    GPN.append(bevel(bx(-707, -708.4, -14, 14, 95.6, 124.4, M['lens'], 0), .2)); GLW.append(rl(tubes([[(-709.4, 8 * math.cos(a), 109.6 + 10.4 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 41)]], 1.3, M['vio'], 8))); p.append(rl(axl((-715, 0, 109.6), (1, 0, 0), [(0, 0), (0, 4.4), (3, 4.4), (3, 3), (1.6, 2.6), (1.6, 0)], M['chl'], 24))); GLW.append(rl(axl((-713.6, 0, 109.6), (1, 0, 0), [(0, 0), (0, 2.4), (1.6, 1.6), (1.9, 0)], M['vio'], 16)))
    x = -655; tl = lambda L, r=.42: GLW.append(rl(tubes([[(x, y, z) for y, z in L]], r, M['vio'], 6)))
    for sy in BOTH:
        for zc, sz in ((138, -1), (99, 1)): tl([(sy * 19, zc + sz * 8), (sy * 19, zc), (sy * 12, zc)])
        tl([(sy * 8, 118.6), (sy * 14.6, 118.6)]); tl([(0, 118.6 + sy * 11), (0, 118.6 + sy * 17.4)])
    tl([(11 * math.cos(a), 118.6 + 14 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 49)]); tl([(1.4 * math.cos(a), 118.6 + 1.4 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 13)]); GPN.append(hull3([(xx, y, z) for xx in (x - .4, x - .8) for y, z in ((-20, 141), (20, 141), (-33, 95.4), (33, 95.4))], M['lens'])); p.append(bevel(bx(x + 3, x - 4, -10, 10, 94, 96.4, M['blk'], 0), .5))
    return J('Sight', p)
FRZ = [(230, 320), (300, 316.4), (400, 311.4), (500, 306), (600, 301), (681, 296.6), (683, 302), (680, 322), (672, 344), (660, 366), (640, 374), (560, 379.6), (440, 387), (320, 394.6), (218, 401), (216, 396), (224, 372), (229, 345)]
FRH = [[(263, 331.4), (300, 329), (440, 321.4), (448, 322), (432, 331), (362, 373), (356, 375), (336, 375), (330, 372)], [(250, 338), (254, 336), (260, 338), (326, 381), (322, 389), (246, 396.6), (238, 396), (244, 372), (248, 350)], [(462, 323), (488, 321.4), (494, 324), (548, 363), (548, 371.4), (520, 376.4), (374, 386.6), (366, 384), (376, 374)], [(502, 318.6), (520, 317.2), (640, 309.4), (650, 309), (640, 317), (582, 355), (576, 357.6), (556, 358.6), (550, 356)], [(660, 315), (664, 317), (661, 332), (652, 350), (640, 366), (600, 370.4), (586, 369), (598, 357.6)]]
def STT():                                                                                                    # what the truss lies on: the tube, then straight down past its edge
    P = [(50 * math.cos(math.radians(a)), 50 * math.sin(math.radians(a))) for a in range(40, -19, -6)] + [(46.8, -20), (46.2, -27), (45.8, -36), (45.6, -46), (45.5, -62)]; P = P + [(20, -62), (20, 32)]
    return tmp_(HL([[(x, y, z) for y, z in P] for x in (-60, -880)], 'gun'))
def build_struts():                                                                                           # truss guard over the feed lines, glowing bars set in its top chord
    p = []; T = STT(); drape(p, T, FRZ, 5., 'gun', FRH, 1.1); patch(p, T, [(234, 322.6), (400, 314), (676, 299.6), (676, 303), (400, 317.8), (234, 326)], 4.4, 'chd', g=8)
    for P in ([(304, 325), (412, 318.6)], [(531, 312.6), (625, 307)]):
        a, b = P; taper(p, T, [a, b], 7.4, 7.4, 'kkk', 3.9, 0); taper(GLW, T, [(a[0] + 4, a[1] - .2), (b[0] - 5, b[1] + .3)], 4.2, 4.2, 'vio', 4.7, 0)
    for u, v in ((236, 330), (452, 313.4), (668, 308), (222, 392)): pad(p, T, u, v, 3., 3., 5.2, 'chd', 14); pad(p, T, u, v, 1.5, 1.6, 5.6, 'edg', 6)
    return J('Struts', p)
def KS(k, d=0): return [(30 * k, -38), (41 * k, -49.6), (41 * k, -53), (27 * k, -69 - d), (25 * k, -76 - d), (-25 * k, -76 - d), (-27 * k, -69 - d), (-41 * k, -53), (-41 * k, -49.6), (-30 * k, -38)]
def build_keel():                                                                                             # carbon tray, picatinny rail, copper-tipped lines and coils running through the guard
    p = []; p.append(bevel(bx(-134, -494, -24, 24, -60, -40, M['kkk'], 0), .4)); p.append(bevel(HL([[(x, y, z) for y, z in KS(k, d)] for x, k, d in ((-112, .7, -9), (-121, .96, -2), (-131, 1, 0), (-500, 1, 0))], 'gun'), 1., 1, 28))
    for s in BOTH:
        A = lambda t, e=0: ((40.6 - 13.6 * t) + e * .75, (-53.4 - 15.6 * t) - e * .66)
        p.append(bevel(hull3([(x, s * a, b) for x in (-132, -492) for t in (.02, .96) for e in (-.6, .9) for a, b in [A(t, e)]], M['crt']), .3)); p.append(bevel(hull3([(x, s * y, z) for x in (-126, -494) for y, z in ((38, -48), (44.4, -48.6), (44.8, -51.6), (40, -53.4))], M['chd']), .6)); p.append(bevel(hull3([(x, s * y, z) for x in (-130, -496) for y, z in ((25, -70), (28.6, -71), (28.6, -75), (25, -77))], M['chg']), .6))
        # feed line with couplings along the tray
        L = [(272, 397), (270, 404), (277, 411), (290, 408.6), (304, 406), (440, 397), (560, 388.6), (616, 384)]; rod(p, L, 41, 1.7, 'chl', 10, 3, (s,))
        for u, v in ((292, 407.6), (300, 406.6), (360, 402), (421, 398), (486, 393.6), (547, 389.4), (602, 385)):
            a = np.array(q3(u - 5, v + .4, 41)); b = np.array(q3(u + 5, v - .4, 41)); a[1] *= s; b[1] *= s; p.append(rl(axl(tuple(a), tuple(b - a), [(0, 0), (0, 2.6), (1, 3.1), (4, 3.1), (4.4, 2.6), (6, 2.6), (6.4, 3.1), (9.6, 3.1), (10.4, 2.6), (10.4, 0)], M['chl'], 18)))
        # upper line: glow hose, coil accelerator, nozzle
        rod(p, [(300, 384), (330, 382.6), (400, 376), (520, 368), (548, 366)], 39, 1.6, 'chl', 10, 3, (s,)); rod(GLW, [(252, 396), (256, 389.6), (264, 385.6), (274, 384), (300, 384.6)], 40.5, 3.6, 'vio', 14, 5, (s,))
        a = np.array(q3(300, 384.4, 40)); a[1] *= s; p.append(rl(axl(tuple(a), (-1, 0, 0), [(0, 0), (0, 4.2), (3, 4.2), (3, 3), (6, 3), (6, 3.8), (11, 3.8), (11, 2.8), (17, 2.8), (17, 3.4), (22, 3.4), (22, 0)], M['chd'], 20)))
        a = np.array(q3(398, 374.6, 40)); b = np.array(q3(520, 366.8, 40)); LL = abs(b[0] - a[0]); a[1] *= s; p.append(rl(axl(tuple(a), (-1, 0, 0), [(0, 0), (0, 4), (4, 5.6), (18, 5.6), (18, 4.4), (LL - 20, 4.4), (LL - 20, 5.4), (LL - 12, 5.4), (LL - 11, 3.6), (LL - 6, 3.6), (LL - 5, 2.6), (LL, 1.8), (LL, 0)], M['gun'], 24)))
        n_ = 17
        for i in range(n_):
            x = a[0] - 20.6 - i * (LL - 43) / (n_ - .6); g_ = i in (0, 1, 3, 5, 9, 10, 12, 14, 15, 16); (GLW if g_ else p).append(rl(axl((x, a[1], a[2]), (-1, 0, 0), [(0, 3.6), (0, 6. if g_ else 5.4), (1.9, 6. if g_ else 5.4), (1.9, 3.6), (0, 3.6)], M['vio' if g_ else 'gun'], 22)))
        rod(p, [(577, 365.6), (593, 363.4)], 40, 2.6, 'chl', 12, 0, (s,)); rod(GLW, [(593, 361.6), (614, 355)], 40.5, 4.2, 'vio', 14, 0, (s,)); rod(p, [(612, 356), (622, 352)], 40.5, 4.8, 'chd', 14, 0, (s,))
        for L in ([(620, 356), (626, 353.6), (631, 357), (633, 368), (638, 376), (648, 378.6), (658, 378)], [(624, 360), (624, 370), (630, 379), (642, 382.6), (656, 381)], [(634, 350), (642, 345), (648, 341), (651, 346), (656, 352)], [(640, 356), (646, 350), (654, 349)]): rod(p, L, 53, 2.1, 'chl', 12, 5, (s,))
    # picatinny
    p.append(bevel(bx(-130, -484, -13, 13, -84, -75, M['chd'], 0), .8)); x = -132
    while x > -478: p.append(bevel(hull3([(xx, y, z) for xx in (x, x - 5.4) for y, z in ((-14, -83), (14, -83), (-17.4, -87.4), (17.4, -87.4), (-14, -91.6), (14, -91.6))], M['gun']), .5)); x -= 10.4
    p.append(bevel(hull3([(xx, y, z) for xx in (-112, -132) for y, z in ((-25, -56), (25, -56), (-22, -66 - (xx < -120) * 11), (22, -66 - (xx < -120) * 11))], M['chg']), 1.))
    return J('Keel', p)
def build_foregrip():                                                                                         # clamp and moulded fore grip: finger scallops, carbon pads, light ports, knurled butt cap
    p = []; F = lambda P, y=0: Q_(P, y)
    roll(p, [(518, 402), (600, 398), (604, 402), (605, 416), (600, 428), (580, 438), (560, 441), (530, 438), (516, 431), (513, 424)], 23, 23, 5, 'gun', 7)
    limb(p, [(517, 429, 588, 429, 20), (518, 436, 584, 435, 19), (521, 443, 577, 443, 17), (524, 450, 572.6, 450, 15.6), (524.6, 456, 571.6, 456, 15), (522.6, 465, 573, 464, 15), (519.6, 474, 575.4, 472, 15.4), (520, 479, 576, 478, 15.6), (524, 486, 576.4, 486, 15.6), (525.6, 497, 576.4, 497, 15.6), (524.4, 508, 576.4, 508, 15.6), (526, 521, 576.4, 521, 15.6), (524.6, 536, 576.4, 536, 15.6), (525.6, 550, 576.4, 550, 15.6), (523, 562, 576.4, 562, 15.8), (519.6, 573, 576.4, 573, 16.2), (518.8, 580, 576, 579, 16.2), (519.6, 585, 574.6, 584, 15.4), (524, 586.6, 570, 585.6, 13)], 'gun', 2.6)
    T = tmp_(join('tf', [_dup2(k) for k in p]))
    for P in ([(524.6, 483), (536, 482), (544, 487), (546, 496), (543, 505), (535, 507), (526, 507)], [(526, 511.6), (537, 512), (545, 517), (546, 527), (542, 535), (532, 535.6), (525.4, 535)], [(526, 540), (534, 540), (540, 545), (540, 556), (536, 568), (528, 575), (522, 576), (526, 562)]): patch(p, T, inset(cw_(P), 1.4), .5, 'crg', g=3., S=BOTH); taper(p, T, P + P[:1], 1.2, 1.2, 'edg', .5, 0)
    P = [(556, 484), (566, 483), (573.4, 488), (573.6, 560), (570, 566), (556, 567), (554, 560), (553.6, 490)]; patch(p, T, P, .7, 'crg', g=5.); taper(p, T, P + P[:1], 1.3, 1.3, 'edg', .6, 0)
    taper(GLW, T, [(562.4, 468), (562.6, 482)], 4.4, 4.4, 'vio', .8, 0); patch(p, T, [(554.6, 568.6), (570, 567.6), (570, 582), (555, 583)], .3, 'kkk', g=4.); [taper(GLW, T, [(557, v), (568, v - 1.6)], 3.8, 3.8, 'vio', .9, 0) for v in (573.4, 580)]
    x, z = q2(567, 419, 23)
    for s in BOTH: p.append(rl(axl((x, s * 22.6, z), (0, s, 0), [(0, 0), (0, 7), (1.2, 7), (1.6, 5.6), (.6, 5.2), (.6, 0)], M['blk'], 28))); GLW.append(rl(axl((x, s * 22.8, z), (0, s, 0), [(0, 0), (0, 4.9), (1, 4.7), (2, 2.8), (2.2, 0)], M['vio'], 24)))
    cx, cz = q2(551, 586, 0); p.append(rl(axl((cx, 0, cz + 3), (0, 0, -1), [(0, 0), (0, 13), (4, 13.4), (4, 14.4), (24, 14.4), (26, 13), (26, 0)], M['gun'], 40)))
    for i in range(16): a = math.pi / 8 * i; p.append(bevel(hull3([(cx + (13.8 + d) * math.cos(a + e), (13.8 + d) * math.sin(a + e), zz) for d in (0, 1.1) for e in (-.13, .13) for zz in (cz - 6, cz - 20)], M['chd']), .3))
    return J('Foregrip', p)
BX = [(-498, 40), (-502, 47), (-541, 64), (-545, 66), (-655, 66), (-662, 63), (-662, 36), (-498, 30)]
def build_box():                                                                                              # laser and sensor block on the tube's left flank: raked nose, carbon side, clamp arm reaching round the chamber
    p = []; S1 = (1,); FN = np.array([.40, .917, 0]); D = np.array([-.917, .40, 0]); C0 = np.array([-521.5, 55.4, 0])
    def sec(z, e): return [(x, y, z) for x, y in ((-497 - e * .5, 38), (-501 - e, 46.4 - e * .5), (-506 - e, 48.6 - e), (-537, 62.2 - e), (-544, 65 - e), (-552, 66 - e), (-668 + e, 66 - e), (-668 + e, 36), (-498, 32))]
    secs(p, [sec(-31, 3), sec(-28.4, .7), sec(-26.6, 0), sec(20, 0), sec(23, 1.2), sec(24.6, 4)], 'chg')
    def fp(a, z, h): return tuple(C0 + D * a + FN * h + np.array([0, 0, z]))
    def fbx(a0, a1, z0, z1, h0, h1, m, b=.6, L=p, r=2.4): Q = rcm([(a0, z0), (a1, z0), (a1, z1), (a0, z1)], r) if r else [(a0, z0), (a1, z0), (a1, z1), (a0, z1)]; o = HL([[fp(a, z, h) for a, z in Q] for h in (h0, h1)], m); L.append(bevel(o, b, 2, 30))
    fbx(-20, 19.4, -28, 22, -4, .2, 'gun', .8); fbx(-17.4, 16.4, -6.6, 19.4, 0, 1.8, 'gun', .8, r=4); fbx(-15, 14, -4.4, 17.2, 1, 2.2, 'kkk', .3, r=3); p.append(rl(axl(fp(1, 7, 1.6), tuple(FN), [(0, 0), (0, 6.2), (1.6, 6.2), (2.2, 5.6), (1.4, 5), (.8, 3), (1.8, 0)], M['brl'], 32))); p.append(rl(axl(fp(1, 7, 1.6), tuple(FN), [(0, 7), (0, 8), (1.2, 8), (1.2, 7), (0, 7)], M['chg'], 32))); fbx(8.4, 13, -3.4, .4, 1.6, 2.5, 'vio', .3, GLW, 1.2)
    for i in range(10): fbx(-17 + i * 2.6, -15.5 + i * 2.6, -26, -10, -.5, 1.4, 'chd', .3, r=0)
    fbx(10.6, 16.6, -26, -10, -.5, 1.4, 'gun', .6, r=2.4); fbx(12, 15.2, -24, -12, 1., 2., 'kkk', .3, r=1.4)
    f = lambda P, h, m, b=.5, r=0: flat_(p, [tuple(q) for q in rcm(P, r)] if r else P, 66, h, m, b, S1)
    CP = [(758, 299), (814, 292.4), (820, 296), (829, 312), (853, 310.6), (853, 317), (839, 327), (758, 333)]; f(CP, .5, 'crb', .2)
    L = pth(CP, 66); p.append(rl(tubes([[(a, 66.3, c) for a, b, c in L + L[:1]]], .6, M['kkk'], 6)))
    f([(744, 294.4), (816, 288.4), (821, 292.6), (815.4, 291.4), (756, 296.8), (756, 334), (744, 335)], 1.5, 'chg', .6); f([(745, 292.6), (816, 286.8), (816, 288.6), (745, 294.6)], 1.9, 'chl', .4); f([(821, 279.8), (858, 276.6), (863, 281), (863, 306), (832, 309.6), (825, 303)], 1.8, 'blu', .7); [hexs(p, u, v, 67.8, 2.6, 'chl', S1) for u, v in ((836, 302), (849, 301))]
    # sloped top deck with four raked slots
    dk = lambda x, y: 32.4 - (y - 34) * .33; p.append(bevel(hull3([(x, y, z) for x, y in ((-503, 34), (-598, 34), (-509, 46), (-604, 59)) for z in (dk(x, y), 22)], M['blu']), 1., 2))
    p.append(bevel(hull3([(x, y, z) for x, y in ((-503.4, 34), (-509.4, 46), (-530, 34), (-530, 46)) for z in (24, -22)], M['gun']), .8, 2))
    for x in (-516, -546, -566, -582): Q = [(x, 38), (x - 5, 38), (x - 9.4, 52 if x < -530 else 44), (x - 4.4, 52 if x < -530 else 44)]; p.append(HL([[(a, b, dk(a, b) + h) for a, b in Q] for h in (-.4, .35)], 'kkk')); p.append(rl(tubes([[(a, b, dk(a, b) + .3) for a, b in Q + Q[:1]]], .4, M['edg'], 6)))
    # arm: rises off the deck, folds down over the chamber's front end
    A_ = [(38, 26.6), (64, 26.6), (67.6, 25.4), (69, 22), (69, -22), (67, -26), (62, -27), (62, 19), (38, 19)]
    p.append(bevel(HL([[(x, y, z) for y, z in A_] for x in (-664, -689)], 'chg'), 1.2, 2, 32)); p.append(bevel(yp([(-668, 25), (-662, 25), (-645, 11), (-640, -5), (-668, -6)], 60, 67.6, M['chg']), .8)); p.append(bevel(hull3([(x, y, z) for x in (-612, -664) for y, z in ((44, 27), (56, 24), (44, 20), (56, 20))], M['kkk']), .4)); p.append(rl(tubes([[(-612, 58, 24.9), (-664, 58, 24.9)]], .8, M['edg'], 8)))
    p.append(rl(tubes([[(-689.6, y + .1, z) for y, z in A_[1:7]]], .5, M['edg'], 6))); return J('Box', p)
def build_receiver():                                                                                         # blued upper with lit bolt window, warm steel lower, trigger bow, rear hump
    p = []; Y = 22
    U = [(664, 356), (700, 353), (892, 339.6), (890, 352), (885, 371), (840, 378), (662, 396)]; rc_ = lambda P, r: [tuple(q) for q in rcm(P, r)]; W1 = rc_([(706, 364.4), (795.6, 357), (789, 379.4), (702, 387.6)], 4); W2 = rc_([(815, 356.4), (875, 351), (869.6, 371.4), (809.6, 378)], 4)
    o = yp(Q_(U, Y), -Y, Y, M['blu']); C_ = [yp(Q_(W, Y), 12, 60, M['blu']) for W in (W1, W2)] + [yp(Q_(W, Y), -60, -12, M['blu']) for W in (W1, W2)]; o = cut(o, *C_); p.append(bevel(rl(tidy(o)), 1., 2, 30)); p.append(bx(-508, -740, -12.4, 12.4, -76, -46, M['kkk'], 0)); p.append(bevel(bx(-488, -760, -20, 20, -52, -40, M['gun'], 0), 1))
    for W in (W1, W2):
        for s in BOTH: L = [(a, s * (Y + .1), c) for a, b, c in pth(W, Y)]; p.append(rl(tubes([L + L[:1]], .6, M['chd'], 6)))
    flat_(p, [(812, 357), (873, 352), (868, 371), (811, 376.6)], 15, .6, 'crb', .2)
    for s in BOTH:
        a = np.array(q3(704, 378, 17)); L = 70; a[1] *= s; p.append(rl(axl(tuple(a), (-1, 0, 0), [(0, 0), (0, 5.4), (9, 5.4), (9, 4.4), (11, 4.4), (11, 5.6), (13.4, 5.6), (13.4, 4.4), (15.6, 4.4), (15.6, 5.6), (18, 5.6), (18, 4.4), (20, 4.4), (20, 5.6), (22.4, 5.6), (22.4, 4.4), (24.6, 4.4), (24.6, 5.6), (27, 5.6), (27, 4.6), (34, 4.6), (34, 5), (82, 5), (82, 5.6), (90, 5.6), (90, 3), (96, 3), (96, 0)], M['chl'], 26))); GLW.append(rl(axl((a[0] - 40, a[1], a[2]), (-1, 0, 0), [(0, 5), (0, 6.6), (37, 6.6), (37, 5), (0, 5)], M['vio'], 26)))
    # lower
    LO = [(662, 397), (840, 379), (886, 372), (915, 370), (916, 396), (914.6, 403), (910, 409.4), (903, 413), (895.4, 415.4), (889, 419), (884.4, 425), (881.6, 433), (880.6, 441), (879, 446.4), (874, 448.4), (864, 449), (775, 457.6), (768, 464), (766, 474), (766, 507), (776, 508.6), (776, 519), (754, 519), (754, 474), (750, 463), (744, 458), (700, 438), (663, 424)]
    o = yp(Q_(LO, Y), -Y, Y, M['wst']); bv(p, o, 2., 3, 30)
    p.append(bevel(bx(q2(664, 400, Y)[0] + .6, q2(664, 400, Y)[0] - 5, -19.6, 19.6, -103, -81, M['brs'], 0), .8)); p.append(bevel(bx(q2(754, 480, Y)[0] + .6, q2(754, 480, Y)[0] - 10, -20.4, 20.4, -176, -139, M['brs'], 0), .8)); p.append(bevel(bx(q2(752.6, 512, Y)[0], q2(776, 512, Y)[0], -23, 23, -187.4, -177, M['wst'], 0), 1.4, 2)); p.append(bevel(bx(q2(752.6, 512, Y)[0] - 1.4, q2(776, 512, Y)[0] + 1.4, -22.4, 22.4, -178, -175.6, M['blk'], 0), .3))
    # trigger bow
    B = [(776, 508), (820, 503.6), (827, 498), (829, 486), (829.6, 452), (838, 451), (838, 505), (829, 508.6), (776, 515.6)]; bv(p, yp(Q_(B, 13), -13, 13, M['wst']), 1., 2, 30); p.append(bevel(bx(q2(829, 470, 13)[0] + .6, q2(829, 470, 13)[0] - 5, -12, 12, -176, -141, M['brs'], 0), .8))
    p.append(bevel(yp(Q_([(662, 392.6), (886, 368), (886, 374.4), (662, 399)], Y), -Y - .5, Y + .5, M['edg']), .4)); full(p, [(886, 344), (911, 342), (915, 369), (885, 372)], 19, 19, 'brs', .8)
    # controls: selector, bolt catch, pins, screws
    flat_(p, [(734, 405), (742, 403), (757, 403), (765, 412), (764, 418), (756, 420), (740, 411.6), (734, 409)], Y, 3.2, 'chg', .9); flat_(p, [(733, 404), (741, 402), (758, 402), (767, 412), (765, 420), (755, 422), (739, 413), (732, 409)], Y, .4, 'chd', .2); flat_(p, [(734, 429.6), (758, 427.4), (760, 430), (760, 437), (736, 440.6), (733, 438)], Y, .5, 'blk', .2); flat_(p, [(738, 431.8), (758, 430), (758, 435.6), (738, 437.6)], Y, 2.2, 'chl', .8)
    for u, v, r in ((786, 430.6, 3.6), (806, 442, 3.4)): x, z = q2(u, v, Y); [p.append(rl(axl((x, s * (Y - .4), z), (0, s, 0), [(0, 0), (0, r), (1.1, r), (1.5, r * .8), (1.5, 0)], M['chl'], 24))) or p.append(rl(axl((x, s * (Y - .5), z), (0, s, 0), [(0, r), (0, r * 1.28), (.6, r * 1.28), (.6, r), (0, r)], M['blk'], 24))) for s in BOTH]
    for u, v in ((687, 413.6), (865.6, 434.6)): hexs(p, u, v, Y, 5., 'chg')
    ftx(p, 'KRONOS ARMS', (805, 395.6), (872, 390), Y + .02, 8.6, 'ink', .24); ftx(p, '- HEAVY ORDNANCE UNIT -', (797, 408), (879, 401), Y + .02, 4.8, 'ink', .17); ftx(p, 'SER. [V-IX-4AD]', (813, 416.6), (863, 411.8), Y + .02, 4.8, 'ink', .17)
    return J('Receiver', p)
def build_spine():                                                                                            # rear keel plate with light port, hook, clamp to the barrel
    p = []; Y = 17; K = [(911, 341.6), (1000, 336), (1030, 331), (1122, 324.6), (1124, 327), (1110, 333.6), (1095, 342), (1050, 346.6), (1010, 363.6), (916, 372)]; full(p, K, Y, Y, 'blu', 1.4, 2); full(p, [(905, 338.6), (1000, 333), (1032, 327), (1032, 332), (1000, 338), (911, 344)], Y + 1, Y + 1, 'chg', .7); p.append(bevel(bx(-745, -1010, -9, 9, -56, -40, M['chd'], 0), 1))
    G = [(929, 349), (933, 346.6), (953, 345.6), (957.6, 348), (957, 352), (952, 354.6), (933, 356), (929, 353.6)]; flat_(p, G, Y, .5, 'chl', .2); flat_(p, inset(cw_(G), 1.2), Y, .8, 'kkk', .2)
    for s in BOTH: a, b = q3(935, 351, Y), q3(952, 350, Y); GLW.append(rl(tubes([[(a[0], s * (Y + .4), a[2]), (b[0], s * (Y + .4), b[2])]], 2., M['vio'], 12)))
    flat_(p, [(988, 342), (1019, 340), (1018, 342.6), (995, 345), (988, 345)], Y, .4, 'kkk', .15); flat_(p, [(993, 343), (1018, 341.4), (1017, 343.4), (995, 344.8)], Y, 1.3, 'edg', .4)
    H = [(1035, 350), (1041.6, 350), (1041.8, 370), (1037, 388), (1034, 388), (1031.6, 384), (1036, 369)]; bv(p, yp(Q_(H, 12), -12, 12, M['gun']), .8, 2, 30)
    return J('Spine', p)
def build_grip():                                                                                             # pistol grip: steel neck, blue-black finger-grooved body, diamond knurled panels, slanted base plate
    p = []; bv(p, yp(Q_([(843, 450), (877, 447.6), (880, 460), (881, 470), (866, 492), (856, 508), (843, 509)], 14.4), -14.4, 14.4, M['wst']), 2.4, 3, 28); q0 = len(p)
    g_ = limb(p, [(842, 498, 877, 460, 12), (838, 503, 886, 479, 13.4), (831, 507, 893, 494, 14.6), (829.6, 514, 898, 505, 15.4), (833, 528, 904, 519, 15.8), (836, 541, 910, 533, 16), (838.6, 550, 915, 546, 16), (844, 557, 919, 556, 16), (849, 568, 922, 564, 16), (853, 578, 924.4, 571, 16.4), (855, 586, 925, 577, 16.8), (852.4, 594, 922, 583, 17), (854.4, 602, 909, 595, 16.6), (866, 607, 898, 603, 15.4), (874, 609.6, 890, 607.6, 13)], 'wst', 2.7)
    T = tmp_(join('tg', [_dup2(k) for k in p[q0:]])); g_.data.materials.append(M['blb']); n_ = 44
    for q in g_.data.polygons:
        i = [v % n_ for v in q.vertices]
        if len(i) != 4: q.material_index = 0; continue
        c = math.cos(2 * math.pi * (min(i) + .5 if max(i) - min(i) < n_ / 2 else n_ - .5) / n_); r_ = min(q.vertices) // n_
        if c < -.1 and r_ > 9: q.material_index = len(g_.data.materials) - 1
    P = [(868, 485), (879, 474), (884, 479), (902, 520), (917, 560), (914.6, 568), (898, 580), (886, 583.6), (880, 580), (868, 546), (857.6, 508), (858, 499)]; P = [tuple(q) for q in rcm(P, 3)]; patch(p, T, P, 1.2, 'blk', g=4., sk=1.4); knurl(p, T, inset(cw_(P), 1.6), 4.4, 1., 'chg', 1.6); taper(p, T, P + P[:1], 1.7, 1.7, 'edg', 1.7, 0)
    for P in ([(837, 540), (845, 539), (849, 544), (846, 551), (840, 550)], [(856, 590), (871, 590), (873, 596), (858, 597)]): patch(p, T, P, .6, 'wst', g=3.)
    taper(p, T, [(884, 602), (900, 590.6), (917, 576)], 1.8, 1.8, 'chd', .4, 0); p.append(bevel(bx(q2(836, 480, 13)[0], q2(845, 480, 13)[0], -13.6, 13.6, q2(840, 506, 13)[1], q2(840, 454, 13)[1], M['blk'], 0), .6))
    return J('Grip', p)
def build_trigger():
    p = []; blade_(p, [(796, 452), (799, 466), (798, 480), (793, 490), (789, 493.6), (792, 496), (797, 493), (802, 483), (804, 468), (803, 452)], 0, 4., 2.4, 'chl'); return J('Trigger', p)

def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('puq_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('zgr', '#69754f', '#596543', {'metal': 0.62, 'rough': 0.3, 'wear': '#c4bcae', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgd', '#454f33', '#38412a', {'metal': 0.6, 'rough': 0.32, 'wear': '#968a78', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgx', '#46513a', '#3b4530', {'metal': 0.5, 'rough': 0.4, 'edge': 0, 'scratch': 0.2, 'dirt': 0.4}), ('zrs', '#5c4c40', '#4d3f35', {'metal': 0.8, 'rough': 0.32, 'wear': '#b8aca0', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zrb', '#4c3328', '#3e2a20', {'metal': 0.66, 'rough': 0.38, 'wear': '#96806e', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zdk', '#312b27', '#26211e', {'metal': 0.72, 'rough': 0.36, 'wear': '#7c7066', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.4}), ('zbs', '#85827f', '#74716e', {'metal': 0.9, 'rough': 0.28, 'wear': '#cccac6', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zbn', '#5f5d5f', '#504e50', {'metal': 0.85, 'rough': 0.3, 'wear': '#b4aca4', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zcl', '#35373c', '#2b2d31', {'metal': 0.7, 'rough': 0.34, 'wear': '#7c7e84', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.4}), ('zwt', '#9a9691', '#85817c', {'metal': 0.85, 'rough': 0.34, 'wear': '#e0deda', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3}), ('zor', '#a86c2c', '#925c24', {'metal': 0.4, 'rough': 0.42, 'wear': '#d8a468', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.6}), ('zln', '#e2dac0', '#cfc7ac', {'metal': 0.1, 'rough': 0.5, 'edge': 0.3, 'scratch': 0.5, 'dirt': 0.4}), ('zrp', '#3b3627', '#302c1f', {'metal': 0, 'rough': 0.82, 'wear': '#7c745e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.5}), ('zr2', '#2b271b', '#221f15', {'metal': 0, 'rough': 0.85, 'wear': '#6a624e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.6}), ('zlc', '#70503a', '#5e4330', {'metal': 0.1, 'rough': 0.42, 'wear': '#bc8a62', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('zle', '#604632', '#503a29', {'metal': 0.1, 'rough': 0.42, 'wear': '#aa7450', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.5}), ('zco', '#8a5638', '#74482e', {'metal': 0.85, 'rough': 0.3, 'wear': '#c89470', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.4}), ('zwo', '#6d543b', '#594431', {'metal': 0, 'rough': 0.44, 'wear': '#c09468', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zw2', '#4e3422', '#3f2a1b', {'metal': 0, 'rough': 0.46, 'wear': '#84603f', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('zwg', '#574230', '#473626', {'metal': 0, 'rough': 0.4, 'wear': '#b88c5c', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zsv', '#a3a29b', '#918f88', {'metal': 0.9, 'rough': 0.28, 'wear': '#c8c7c0', 'edge': 0.2, 'scratch': 0.4, 'dirt': 0.4}), ('zbt', '#97895a', '#84774c', {'metal': 0.92, 'rough': 0.24, 'wear': '#ecdc98', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbx', '#7c6248', '#6a533c', {'metal': 0.8, 'rough': 0.34, 'wear': '#c0a88a', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbr', '#9a8454', '#847046', {'metal': 0.92, 'rough': 0.26, 'wear': '#e6d298', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.5}), ('zch', '#8c7f6c', '#786d5c', {'metal': 0.95, 'rough': 0.22, 'wear': '#d8cbb4', 'edge': 0, 'scratch': 0.2, 'dirt': 0.3}), ('ztg', '#a4a4a2', '#929290', {'metal': 0.95, 'rough': 0.22, 'wear': '#e4e4e0', 'edge': 0.7, 'scratch': 0.7, 'dirt': 0.3}), ('zt2', '#4e4a42', '#423e37', {'metal': 0.8, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.2, 'dirt': 0.3}), ('zpp', '#6c6b6c', '#5c5b5c', {'metal': 0.92, 'rough': 0.26, 'wear': '#cfd0d2', 'edge': 0.6, 'scratch': 0.6, 'dirt': 0.4}), ('zp2', '#5f5450', '#504642', {'metal': 0.88, 'rough': 0.3, 'wear': '#bcb2ac', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('zc1', '#b0282e', '#982228', {'metal': 0.45, 'rough': 0.26, 'wear': '#d8a8a4', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.2}), ('zc5', '#74242a', '#621e24', {'metal': 0.7, 'rough': 0.28, 'wear': '#a4525a', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.3}), ('zc2', '#3c7a3a', '#326830', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.2}), ('zc3', '#28327c', '#222a6a', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.1}), ('zc4', '#dfd2ac', '#ccc09a', {'metal': 0.3, 'rough': 0.32, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('zc6', '#b8a476', '#a49066', {'metal': 0.35, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('amk', '#0c0b0b', '#080808', {'metal': 0.3, 'rough': 0.5, 'wear': '#2a2a2a', 'edge': 0.2, 'scratch': 0.05}), ('ams', '#9c968c', '#888278', {'metal': 0.92, 'rough': 0.26, 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.3}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102700 + i, **k)
    for i, (n, a, b, k) in enumerate([('prl', '#f6f2f0', '#f6f2f0', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.08, 'rough': 0.27}), ('sem', '#b0a8ae', '#b0a8ae', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.3, 'rough': 0.4}), ('gun', '#62605d', '#5e5c59', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.85, 'rough': 0.32}), ('chd', '#3a3937', '#343331', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.8, 'rough': 0.38}), ('chg', '#8a8a8c', '#868688', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.9, 'rough': 0.26}), ('blu', '#868c94', '#828890', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.9, 'rough': 0.24}), ('blk', '#1c1c1e', '#18181a', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.6, 'rough': 0.4}), ('edg', '#a6a4a2', '#a6a4a2', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.95, 'rough': 0.22}), ('chl', '#c4c2c0', '#c4c2c0', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 1.0, 'rough': 0.16}), ('wst', '#b0a69e', '#aca29a', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.95, 'rough': 0.27}), ('brs', '#7d6e64', '#786a60', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.8, 'rough': 0.36}), ('ink', '#242220', '#242220', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.2, 'rough': 0.5}), ('rsg', '#e8c4a8', '#e4c0a4', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.62, 'rough': 0.3}), ('rsd', '#94796a', '#8e7364', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.75, 'rough': 0.34}), ('rsl', '#ecd0b8', '#ecd0b8', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.75, 'rough': 0.28}), ('brf', '#86766a', '#807064', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.8, 'rough': 0.4}), ('vdk', '#36107c', '#300e70', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.4, 'rough': 0.25}), ('bst', '#8e8b88', '#8a8784', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.95, 'rough': 0.2}), ('blb', '#3c424c', '#383e48', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.85, 'rough': 0.2}), ('brc', '#a8876f', '#a28169', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.95, 'rough': 0.27}), ('brz', '#86634f', '#805d49', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.9, 'rough': 0.3}), ('brl', '#b08a6c', '#aa8466', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.95, 'rough': 0.28}), ('brd', '#3e2a20', '#38241a', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.7, 'rough': 0.42}), ('crb', '#2a2b2d', '#262729', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.2, 'rough': 0.28}), ('crt', '#2a2b2d', '#262729', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.2, 'rough': 0.28}), ('crg', '#3a3b3d', '#363739', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.3, 'rough': 0.34}), ('kkk', '#0a0a0c', '#08080a', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'metal': 0.3, 'rough': 0.6})]): M[n] = W_(n, a, b, 114500 + i, **k)
    irid('prl', [(0., '#c4bac6'), (.2, '#d4c6d4'), (.36, '#ccc4bc'), (.47, '#c8ccc0'), (.56, '#d4cec8'), (.66, '#d6c8d4'), (.76, '#ccd4d2'), (.88, '#dcd8e2'), (1., '#dedce6')], nz=.05, k=1.14); twill('crb', 2., .3, 1.9); twill('crt', 2.4, .3, 1.9, 62); twill('crg', 2., .3, 1.9)
    paints(); energy('tel', '#50ff90', 1.)
    energy('vio', '#a052ff', 1.); energy('cel', '#b070ff', 1.2)
    energy('cyn', '#c070ff', 1.0); M['lens'] = simple('puq_frs_gls', '#200a58', rough=.05); M['gtb'] = simple('puq_frs_gtb', '#5a18c0', rough=.05); M['pane'] = simple('puq_frs_pane', '#1c0650', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLB_, GTB, GDR, GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Muzzle', build_muzzle), ('Tube', build_tube), ('Barrel', build_barrel), ('Rail', build_rail), ('Cover', build_cover), ('Sight', build_sight), ('Struts', build_struts), ('Keel', build_keel), ('Foregrip', build_foregrip), ('Box', build_box), ('Receiver', build_receiver), ('Spine', build_spine), ('Grip', build_grip), ('Trigger', build_trigger)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('Glow2', GLB_), ('Glow3', GDR), ('OpticGlass', GPN), ('GlassTubes', GTB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('z', 0)), 1)); tri_report(O)
    return finish(O, 'PROPER USE', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*(lambda q: (q[0], 0, q[1]))(q2(800, 454, 0)))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
