# SHOT IT skeleton marksman rifle (game id shi, build id shx). Traced through its solved photo camera, on Rare Grade/Shot It.jpg. Maker words and marks are our own.
# Moving: Pump, Trigger. Glow: GlowCyan (reticles); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'shx_vp.py'\""))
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
from mathutils import Vector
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
def weave(L, r, m, dk, na=24, lb=4, tw=.24):                                                 # one solid cable, the diamond braid is relief on its skin; the grooves are dark copper
    C = smooth_([tuple(q) for q in L], 4); C = [Vector((lambda q: (q[0], y, q[1]))(CAM.at_y(u, v, y))) for u, v, y in C]; o = [C[0]]
    for a, b in zip(C, C[1:]):                                                               # even 1.1 mm steps
        while (b - o[-1]).length > 1.1: o.append(o[-1] + (b - o[-1]).normalized() * 1.1)
    C = o; N = None; V = []; F = []; W = []
    for i, c in enumerate(C):
        a = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); N = (a.orthogonal() if N is None else N - a * N.dot(a)).normalized(); B_ = a.cross(N)
        for k in range(na):
            h = 2 * math.pi * k / na; d = i * 1.1 * tw; g = abs(math.sin((lb * h + d * lb / 2) )) * abs(math.sin((lb * h - d * lb / 2))); W.append(g); V.append(c + (N * math.cos(h) + B_ * math.sin(h)) * r * (.84 + .22 * g ** .5))
    n = len(C)
    for i in range(n - 1):
        for k in range(na): F.append((i * na + k, i * na + (k + 1) % na, (i + 1) * na + (k + 1) % na, (i + 1) * na + k))
    out = []
    for s in (1, -1):
        G = F if s > 0 else [f[::-1] for f in F]; q = mat(_mesh('wv', [tuple(at3(v.x, s * v.y, v.z)) for v in V], G, m), m); q.data.materials.append(dk)
        for f, P in zip(G, q.data.polygons): P.material_index = 1 if sum(W[x] for x in f) / 4 < .26 else 0; P.use_smooth = True
        out.append(q)
    return out
UX = lambda u: -(u - 60) * .75
VZ = lambda v: (311 - v) * .75
def pb(P, w, m, b=3, H=(), segs=1, ang=24):                                                  # solid profile body, half width w, chamfered all round, with real openings
    o = plate(P, 0, w, -1, m, 0)[0]
    for h in H: o = cut(o, yprism(tri(mx(h, 0)), -60, 60, m))
    return bevel(tidy(o), b, segs, ang)
def ps(P, y0, y1, m, b=.8): return [bevel(band(P, y0, y1, m, s), b, 1, 24) for s in (1, -1)]    # the same plate on both walls
def ln(p, T, L, m, w, h=.16, k=5): [poly_(p, T, L, s, m, w, h, k) for s in (1, -1)]
def scw(p, u, v, Y, r, m=None):
    for s in (1, -1): p += [disc(u, v, Y, r * 1.3, .8, s, M['blk'], 32), disc(u, v, Y + .9, r, 1.8, s, m or M['gud'], 32), disc(u, v, Y + 1.1, r * .72, 1.8, s, M['stl2'], 32), disc(u, v, Y + 1.3, r * .42, 1.7, s, M['blk'], 6)]
def oct_s(r): t = r * math.tan(math.pi / 8); return [(r, t), (t, r), (-t, r), (-r, t), (-r, -t), (-t, -r), (t, -r), (r, -t)]
def chk(P, n=2):                                                                            # closed corner rounding for moulded openings
    for _ in range(n): P = [q for a, b in zip(P, P[1:] + P[:1]) for q in ((a[0] * .8 + b[0] * .2, a[1] * .8 + b[1] * .2), (a[0] * .2 + b[0] * .8, a[1] * .2 + b[1] * .8))]
    return P
def build_barrel():
    G, D, K, A = M['gud'], M['bdk'], M['blk'], M['stl2']; p = []
    o = lx(0, 0, [(0, 0), (0, 11.4), (-1.6, 15.6), (-4, 16.8), (-9, 17.6), (-64, 17.6), (-64, 0)], G, 96); o = cut(o, lx(0, 0, [(9, 0), (9, 9), (-1, 8.2), (-62, 8.2), (-62, 0)], M['drk'], 48))
    for a, b in ((74, 95), (100, 122)):
        Q = [(a, 300), (a + 5, 292), (b, 292), (b + 1, 297), (b - 6, 299), (b - 8, 306), (b - 8, 316), (b - 5, 325), (b - 3, 329), (a + 8, 330), (a + 1, 322)]; [o := cut(o, yprism(tri(mx(Q, 0)), 10.6 if s > 0 else -40, 40 if s > 0 else -10.6, K)) for s in (1, -1)]; w_ = a + 13; o = cut(o, yprism(mx([(w_ - 1, 299), (w_ + 7, 298), (w_ + 6, 312), (w_ + 8, 325), (w_ - 1, 325), (w_, 312)], 0), -40, 40, K))
        o = cut(o, zpr([(UX(a + 6), -7), (UX(a + 6), 7), (UX(b - 3), 7), (UX(b - 3), -7)], 9, 40, K))
    for s in (1, -1): o = cut(o, xprism([(s * 15.6, -5.2), (s * 30, -5.2), (s * 30, 6), (s * 15.6, 6)], UX(66), UX(141), G))
    p.append(bevel(tidy(o), .5, 1, 30)); p.append(lx(0, 0, [(-61, 0), (-61, 17.4), (-62.5, 19.4), (-69, 19.4), (-70.5, 17.6), (-76, 17.6), (-76, 0)], A, 80))
    for a, b, r, m in ((160, 172, 19.8, G), (172.4, 184, 18.4, G), (184.4, 197.5, 19.8, G)): p.append(bevel(xl(oct_s(r), [(UX(a), .95, .95, 0), (UX(a) - 1, 1, 1, 0), (UX(b) + 1, 1, 1, 0), (UX(b), .95, .95, 0)], m), .4, 1, 25))
    p.append(lx(0, 0, [(-74, 0), (-74, 17.8), (-103, 17.8), (-106, 15.4), (-111, 14.6), (-111, 14.2), (-250, 14.2), (-250, 0)], M['brl'], 96)); p.append(lx(0, 0, [(UX(386), 0), (UX(386), 15), (UX(389), 16.6), (UX(397), 16.6), (UX(397), 0)], A, 72))
    for s in (1, -1): p += [xprism([(s * 17, -4), (s * 20, -4), (s * 20, 4.4), (s * 17, 4.4)], UX(162), UX(170), A)]
    p.append(lx(0, VZ(279.5), [(UX(385), 0), (UX(385), 5), (UX(386.5), 5.8), (UX(400), 5.8), (UX(400), 0)], A, 32)); p.append(lx(0, VZ(357), [(UX(379), 0), (UX(379), 6.4), (UX(381), 7.4), (UX(386), 7.4), (UX(386), 6.2), (UX(396), 6.2), (UX(396), 0)], A, 32)); return J('Barrel', [q for q in p if q])
def build_handguard():                                                                      # vented top guard with rail, dark cable bay
    B, BL, BD, G, D, K, A = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['stl2']; p = []; N = lambda zt, w=11.4, r=22: [(r - 1.6, 8.4), (r, 10), (r, 17.4), (w + 2.2, zt - 5), (w, zt)]
    o = ploft([(UX(393), [(20, 8.4), (21, 10), (21, 17), (13, 28), (10.4, 32.4)]), (UX(405), N(36.6)), (UX(700), N(36.6)), (UX(724), [(20.4, 12), (22, 13.6), (22, 18), (13.6, 31.6), (11.4, 36.6)]), (UX(858), [(20.4, 14), (22, 15), (22, 18.6), (13.6, 31.6), (11.4, 36.6)]), (UX(880), [(19.4, 14), (21, 15), (21, 18), (13.6, 24), (11, 27)]), (UX(893), [(19, 14), (20.4, 15), (20.4, 17.6), (13, 22.6), (11, 25)])], B, 1.0)
    o = cut(o, xprism([(-17, 0), (17, 0), (17, 17), (9, 30), (-9, 30), (-17, 17)], UX(400), UX(850), K))
    for i, u in enumerate((416, 453, 491, 528, 565, 603, 640)): o = cut(o, yprism(mx([(u, 281), (u + 7, 271), (u + 28, 271), (u + 29, 273), (u + 22, 283), (u + 1, 283)], 0), -60, 60, K))
    for u in (398, 481, 517.5, 554, 591, 663.5): o = cut(o, yprism(mx([(u, 302), (u, 294), (u + 2, 292), (u + 9, 292), (u + 11, 294), (u + 11, 302)], 0), -60, 60, K))
    p.append(fl(tidy(o))); p += [xprism([(-4, VZ(276.6)), (4, VZ(276.6)), (4, VZ(267)), (-4, VZ(267))], UX(412), UX(676), K), xprism([(-4, VZ(286)), (4, VZ(286)), (4, VZ(281)), (-4, VZ(281))], UX(448), UX(676), K), xprism([(-5, VZ(286)), (5, VZ(286)), (5, VZ(267)), (-5, VZ(267))], UX(638), UX(676), K)]; T = tree(p[0]); ln(p, T, [(404, 286), (742, 286)], BL, .5, .14); ln(p, T, [(398, 268), (404, 264)], K, .8)
    p.append(bevel(xprism([(-11, 34), (11, 34), (13, 37), (11, 39.4), (-11, 39.4), (-13, 37)], UX(404), UX(866), D), .4, 1, 25)); tooth = [(-10.4, 38.6), (10.4, 38.6), (12.4, 40.4), (10.4, 43), (-10.4, 43), (-12.4, 40.4)]; p.append(bevel(xprism(tooth, UX(406), UX(447), D), .5, 1, 25)); p += [bevel(xprism(tooth, UX(455.5 + i * 16.1), UX(465.5 + i * 16.1), D), .5, 1, 25) for i in range(13)] + [bevel(xprism(tooth, UX(772 + i * 16.3), UX(781 + i * 16.3), D), .5, 1, 25) for i in range(6)] + [pb([(862, 261), (872, 262), (890, 270), (896, 279), (874, 279)], 11, D, .8)]
    p.append(xprism([(-13, -21), (13, -21), (13, 17), (-13, 17)], UX(396), UX(950), M['drk'])); q = ps([(716, 297), (750, 291), (756, 291), (756, 300), (716, 300)], 12, 21, BD, .8); p += q
    for s in (1, -1):
        for i in range(9): p.append(xprism([(s * 13, -20), (s * 13.8, -20), (s * 13.8, 8), (s * 13, 8)], UX(530 + i * 20), UX(536 + i * 20), K))
    for u, v in ((700, 292), (780, 283), (850, 283)): [srs(p, u, v, T, s, 1.5, 21) for s in (1, -1)]
    return J('Handguard', [q for q in p if q])
def build_power():                                                                          # control box, copper couplings and the braided cables
    G, D, K, A, CO, CP = M['gry'], M['gud'], M['blk'], M['stl2'], M['cpb'], M['cpd']; p = []
    q = pb([(396, 299), (474, 298), (476, 300), (476, 337), (474, 339), (398, 338), (395, 335), (395, 302)], 20.6, D, 2.6, (), 2); T = tree(q); p.append(q)
    p += ps([(478, 296.5), (484, 296.5), (484, 338), (474, 338), (474, 298)], 10, 21.6, CP, .8)
    for s in (1, -1):
        W = [(420, 311), (424, 307.6), (456, 307.6), (460, 311), (460, 321), (456, 324.4), (424, 324.4), (420, 321)]; p.append(bevel(band(W, 18, 21.6, A, s), .6, 1, 24)); p.append(band([(422, 312), (425, 309.6), (455, 309.6), (458, 312), (458, 320), (455, 322.4), (425, 322.4), (422, 320)], 20, 21.9, K, s)); p.append(band([(426, 311), (454, 311), (454, 320), (426, 320)], 21, 22.3, M['led'], s)); GLW.append(band([(427, 312), (453, 312), (453, 313), (427, 313)], 22, 22.5, M['cya'], s))
        p.append(pl([(398, 309), (407, 308), (408, 324), (398, 325)], 20.7, .6, .3, K, s, .2))
    for u, v in ((413, 303), (464, 303), (413, 328), (464, 329)): scw(p, u, v, 20.8, 2.0)
    F = lambda L, s: [(x, s * y, z) for x, y, z in L]
    for s in (1, -1):
        for v in (304.6, 316.6, 326.6):
            c = lambda a, b, r, m, y=17: p.append(fit((a, v, s * y), (b, v, s * y), r, [(0, 0), (0, .9), (.1, 1), (.9, 1), (1, .9), (1, 0)], m, s, 24)) if 0 else p.append(ycx(a, b, v, s * y, r, m))
            c(482, 494, 3.7, CO)
            for i in range(8): c(494.4 + i * 2.3, 496.2 + i * 2.3, 3.4 if i % 4 else 2.8, A)
            c(494, 513, 2.7, D); c(512, 526, 2.6, CO); vr = {304.6: 303.4, 316.6: 317, 326.6: 330.4}[v]
            for i in range(7): p.append(ycx(722.6 + i * 2.2, 724.3 + i * 2.2, vr, s * 17, 3.5, A))
            p.append(ycx(720, 740, vr, s * 17, 2.8, D)); p.append(ycx(738, 749, vr, s * 17, 3.9, CO))
        p.append(one(F([V3(520, 316.6, 15.4), V3(722, 317, 15.4)], s), 2.5, CO, 12))
    A_ = [(514, 304.6, 17), (532, 303, 17.4), (548, 303.6, 18.6), (566, 309, 20.4), (582, 316, 21), (600, 324, 20.4), (618, 328, 18.6), (636, 326.6, 16.6), (654, 320, 14.6), (670, 313, 14), (688, 306.4, 15.4), (706, 303.8, 16.8), (724, 303.4, 17)]
    B_ = [(514, 326.6, 17), (532, 328, 16.8), (548, 327.6, 15.4), (566, 322, 14), (582, 315, 13.8), (600, 307.6, 14.8), (618, 304.6, 17), (636, 306, 19.4), (654, 312, 21), (670, 319, 21), (688, 326, 19.4), (706, 330, 17.4), (724, 330.4, 17)]
    for L in (A_, B_): q = weave(L, 3.6, CO, D); p += q if isinstance(q, list) else [q]
    p += ps([(747, 291), (755, 290), (755, 344), (747, 341)], 10, 21.8, CP, .8); return J('Power', [q for q in p if q])
def ycx(a, b, v, y, r, m, n=24): return lathe3(at3(UX(a), y, VZ(v)), at3(UX(b), y, VZ(v)), [(0, 0), (0, r), (1, r), (1, 0)], m, n)
def build_ammo():                                                                           # side ammo counter: a cage with a row of real cartridges
    G, D, K, A, BR = M['gry'], M['gud'], M['blk'], M['stl2'], M['brs2']; p = []
    P = [(755, 291), (944, 290), (948, 294), (948, 340), (944, 345), (757, 344), (755, 340)]; W = [(784, 302), (930, 301), (930, 333), (784, 333)]; o = plate(P, 0, 24.6, -1, D, 0)[0]
    for s in (1, -1): o = cut(o, yprism(mx(W, 0), 17 if s > 0 else -60, 60 if s > 0 else -17, K))
    o = bevel(tidy(o), 1.6, 1, 24); p.append(o); T = tree(o); p += ps([(756, 292), (779, 292), (779, 343), (756, 342)], 14, 25.6, G, 1.1); p += ps([(782, 299), (932, 298), (932, 303), (782, 304)], 18, 26, D, .8); p += ps([(782, 331), (932, 331), (932, 336), (782, 336)], 18, 26, D, .8)
    for i in range(11):
        u = 791 + i * 13.2
        for s in (1, -1): p.append(lathe3(at3(UX(u), s * 20, VZ(331)), at3(UX(u), s * 20, VZ(303)), [(0, 0), (0, 4.2), (.05, 4.2), (.07, 3.6), (.1, 4.0), (.62, 4.0), (.7, 3.2), (.82, 2.8), (.96, 1.1), (1, 0)], BR, 20))
    for s in (1, -1):
        p.append(bevel(band([(783, 316.6), (931, 316.4), (931, 327.6), (783, 328)], 21, 25.2, G, s), .6, 1, 24))
        for v in (299, 335): p += [disc(787 + i * 10.4, v, 26.1, 1.3, .5, s, K, 14) for i in range(14)]
        p += [pl([(762, 304), (770, 306), (772, 311), (764, 309)], 25.7, .5, .2, K, s, .2), pl([(762, 331), (770, 327), (772, 322), (764, 326)], 25.7, .5, .2, K, s, .2)]
        for i in range(4): p.append(pl([(934, 312 + i * 3), (944, 312 + i * 3), (944, 313.4 + i * 3), (934, 313.4 + i * 3)], 24.8, .4, .1, M['whd'], s, .1)) if i != 1 else None
    for u, v in ((761, 297), (774, 338), (938, 295), (938, 340)): scw(p, u, v, 24.8, 1.8)
    ln(p, T, [(931, 292), (931, 344)], K, 1.0); return J('Ammo', [q for q in p if q])
def build_receiver():                                                                       # rear upper: steel tube, port and bolt handle, blue shell
    B, BL, BD, G, D, K, A, W_ = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['stl2'], M['whd']; p = []; R_ = lambda e, r=22.6: [(r - 3 - e, -28), (r - e, -25), (r - e, 6), (r - 4 - e, 13), (12 - e, 24.6 - e), (6, 25.6 - e)]
    p.append(ploft([(UX(878), [(15, 0), (19, 4), (19, 12), (12, 23), (5, 25)]), (UX(1062), [(15, 0), (19, 4), (19, 12), (12, 23), (5, 25)])], M['slv'], .9)); q = ps([(946, 309), (967, 309), (967, 337), (946, 337)], 10, 22.2, M['slv'], .8); p += q
    o = ploft([(UX(964), R_(.6)), (UX(968), R_(0)), (UX(1190), R_(0)), (UX(1236), R_(1.6))], B, 1.0); o = cut(o, yprism(mx([(940, 270), (1062, 270), (1062, 303), (940, 305)], 0), -60, 60, B))
    for s in (1, -1): o = cut(o, yprism(mx([(980, 314), (1072, 313), (1072, 340), (980, 340)], 0), 15 if s > 0 else -60, 60 if s > 0 else -15, K))
    p.append(tidy(o)); T = tree(p[-1])
    for s in (1, -1):
        for Q in ([(976, 308), (1070, 309), (1070, 314), (980, 314), (980, 340), (1070, 340), (1070, 345), (976, 345), (968, 336), (968, 318)],): q = band(Q, 18, 24, D, s); p.append(bevel(q, .7, 1, 24))
        p.append(bevel(band([(1070, 311), (1134, 311), (1140, 316), (1140, 341), (1134, 344), (1070, 344)], 18, 24, D, s), 1, 1, 24)); p.append(pl([(984, 331), (1028, 331), (1030, 328), (1066, 328), (1066, 331), (1031, 332), (1028, 335), (984, 335)], 16, 1.4, .3, A, s, .2)); p.append(disc(995, 338, 16, 3, 1.4, s, A, 20)); p.append(disc(1023, 335, 16, 2.2, 1.6, s, G, 18)); p.append(band([(1000, 316), (1036, 316), (1030, 325), (1000, 325)], 14, 16.4, D, s))
        p.append(bevel(band([(1071, 314), (1108, 315), (1108, 340), (1071, 341)], 20, 27, D, s), 1.6, 1, 24)); p.append(bevel(band([(1072, 315), (1089, 314), (1092, 319), (1092, 336), (1088, 340), (1072, 339)], 24, 33, G, s), 2.2, 2, 24)); [p.append(pl([(1076 + i * 4, 318), (1077.4 + i * 4, 318), (1077.4 + i * 4, 336), (1076 + i * 4, 336)], 33, .5, .1, K, s, .1)) for i in range(3)]
        [p.append(disc(1118 + (i % 5) * 3 + (1.5 if (i // 5) % 2 else 0), 322 + (i // 5) * 2.8, 24, .8, .4, s, W_, 8)) for i in range(20)]
        poly_(p, T, [(1217, 278), (1220, 292), (1219, 306), (1160, 347)], s, K, 1.0); poly_(p, T, [(1232, 279), (1236, 300), (1236, 346)], s, K, .9); poly_(p, T, [(1200, 326), (1209, 318)], s, BL, .7); p.append(pl([(960, 350.4), (1238, 350.4), (1238, 353), (960, 353)], 22, 1, .2, K, s, .1))
    for u, v in ((1135, 316), (1135, 339)): scw(p, u, v, 23.8, 1.4)
    scw(p, 1225, 337.6, 22.4, 5); return J('Receiver', [q for q in p if q])
def build_cheek():
    C, K, D = M['tau'], M['blk'], M['gud']; p = []; P = [(971, 277), (974, 272), (979, 270), (1160, 270), (1169, 274), (1170, 280), (1158, 303), (1155, 305), (1101, 305), (1096, 297.5), (979, 297.5), (976, 290), (976, 279)]
    o = ploft([(UX(970), [(22, 2), (24.6, 5), (24.6, 13), (16, 27), (8, 30.6)]), (UX(1172), [(22, 2), (24.6, 5), (24.6, 13), (16, 27), (8, 30.6)])], C, 0); o = cut(o, yprism(tri(mx(P, 0)), -60, 60, C), op='INTERSECT'); p.append(bevel(tidy(o), 1.6, 2, 24)); T = tree(p[-1])
    for s in (1, -1): p.append(pl([(981, 287), (992, 287), (992, 295), (981, 295)], 24.4, .5, .3, K, s, .3)); p.append(pl([(981, 293), (992, 293), (992, 295), (981, 295)], 24.8, .5, .2, D, s, .2))
    return J('Cheek', [q for q in p if q])
def build_frame():                                                                          # lower chassis: guard, strut, grip frame, lined thumbhole, magwell, stock
    B, BL, BD, G, D, K, A, W_, R1, R2, MG, SH = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['stl2'], M['whd'], M['rbn'], M['rbk'], M['mgw'], M['sho']; p = []
    q = pb([(390, 339), (686, 339), (698, 350), (690, 377), (672, 396), (650, 412), (622, 384), (578, 369), (432, 369), (424, 375), (414, 382), (412, 398), (406, 416), (392, 415), (388, 366)], 22.6, B, 6.4, (), 2); p.append(q); TF = tree(q)
    p.append(pb([(421, 376), (432, 366), (578, 366), (622, 382), (666, 438), (655, 447), (641, 428), (622, 414), (592, 408), (540, 401), (480, 391), (450, 387), (424, 383)], 18.6, R1, 5, (), 2)); TR = tree(p[-1]); ln(p, TR, [(428, 374), (576, 373), (614, 388)], R2, .9)
    for i in range(6): p += ps([(446 + i * 24, 379 + i * 3.4), (458 + i * 24, 380 + i * 3.8), (460 + i * 24, 386 + i * 4), (446 + i * 24, 384 + i * 3.8)], 12, 19.4, R2, .8)
    HT = [(694, 379.6), (764, 380), (764, 404), (750, 420.6), (692, 421), (679, 397)]; HG = [(718, 431), (758, 431), (772, 436), (781, 448), (781, 462), (797, 473), (805, 490), (817, 510), (817, 525), (814, 534), (770, 548), (760, 546), (704, 458), (705, 445)]; TH = [(848, 378), (930, 377.4), (945, 386), (953, 403), (950, 425), (940, 440), (890, 467), (878, 467.6), (868, 458), (858, 437), (834, 408), (833, 390)]
    TH = chk(TH, 2); FR = [(642, 356), (980, 351), (986, 384), (990, 420), (972, 448), (936, 474), (941, 500), (900, 518), (896, 540), (734, 588), (721, 577), (722, 561), (712, 536), (664, 450), (642, 410)]
    q = pb(FR, 16.6, B, 4.6, (HT, HG, TH), 2); p.append(q); T = tree(q); p.append(pb([(696, 350), (984, 350), (986, 372), (962, 366), (950, 361), (838, 361), (824, 366), (812, 378), (704, 378), (692, 366)], 21.4, B, 4, (), 2)); TU = tree(p[-1])
    p.append(pb([(684, 337), (750, 343), (950, 343), (964, 335), (968, 335), (968, 353), (690, 353)], 19.4, B, 1.2)); LN = [(838, 362), (950, 361), (968, 372), (984, 388), (988, 410), (974, 440), (936, 472), (893, 489), (878, 490), (866, 484), (852, 455), (830, 428), (820, 423), (795, 420), (793, 406), (816, 380)]; p.append(pb(chk(LN, 1), 21.6, SH, 7, (TH,), 4)); TL = tree(p[-1]); ln(p, TL, [(836, 366), (948, 365), (978, 386)], K, .6); ln(p, TL, [(918, 454), (924, 474)], K, .7); ln(p, TL, [(923, 451), (929, 470)], K, .5)
    p.append(pb([(757, 431), (778, 425.6), (812, 430), (821, 437), (850, 490), (836, 524), (813, 535), (818.4, 512), (806.6, 490), (798.4, 473), (782.6, 462), (782.6, 448), (773, 436)], 18.4, M['rbg'], 5, (), 3))
    for u, v in ((800, 439), (815, 447), (809, 457), (816, 468), (827, 467), (824, 479), (835, 478), (829, 490), (840, 490), (835, 501), (790, 442), (788, 450)):
        for s in (1, -1): p += [disc(u, v, 18.8, 4.2, .9, s, K, 6), disc(u, v, 19.0, 3.3, 1.0, s, M['rbg'], 6)]
    for s in (1, -1):
        for u, v in ((786, 445), (806, 478), (822, 507)): p += [disc(u + dx * 3, v + dy * 3, 18.7, .9, 1.4, s, K, 10) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
    SHO = [(734, 589), (724, 580), (744, 560), (757, 563.6), (768, 564), (814, 551), (822, 554), (861, 541.6), (864, 526), (899, 515), (894, 541)]; p.append(pb(SHO, 18.6, SH, 4, (), 2)); TS = tree(p[-1])
    ln(p, T, [(658, 396), (746, 553), (766, 558), (820, 543)], BD, 1.4); ln(p, T, [(670, 396), (754, 550), (766, 553), (812, 540)], BL, .6); ln(p, T, [(692, 425.5), (712, 425.5)], K, 1.2); ln(p, T, [(828, 541), (832, 548), (862, 540)], K, 1.0); ln(p, T, [(853, 512), (860, 500), (868, 497), (884, 498)], K, 1.4); ln(p, T, [(884, 502), (887, 513), (862, 519)], BD, .8); ln(p, T, [(856, 455), (868, 484), (880, 494), (894, 492), (934, 474)], K, .8)
    for Q in ([(657, 444), (674, 440), (678, 450), (671, 459), (664, 458)], [(664, 462), (680, 461), (704, 492), (707, 502), (703, 509), (697, 511), (680, 484), (668, 474)], [(697, 512), (712, 511), (723, 526), (720, 534), (712, 535), (701, 522)], [(712, 535), (720, 533), (727, 546), (727, 558), (721, 567), (719, 550)]): p.append(pb(Q, 14.6, R1, 2.4))
    p += ps([(905, 490), (927, 480), (935, 492), (912, 503)], 10, 18.6, D, 1.2); p += ps([(907, 492), (926, 483), (928, 486), (909, 495)], 14, 19.2, A, .4); p.append(pb([(899, 517), (938, 497), (946, 507), (901, 529)], 12, D, 1.6))
    scw(p, 706, 365, 21.9, 5.4); scw(p, 401, 354.4, 23.1, 5.6)
    for s in (1, -1):
        p.append(disc(786, 365, 21.9, 5.6, 1.4, s, K, 28)); p.append(bevel(band([(781, 362), (784, 359.6), (789, 360), (793, 362.6), (808, 362), (809, 368), (793, 368.6), (789, 370.6), (783, 370), (780, 367)], 18, 24, A, s), 1.0, 1, 24))
        for a, b in ((441, 477), (486, 515)): p.append(pl([(a, 347), (a + 2, 345), (b - 2, 345), (b, 347), (b, 352), (b - 2, 354), (a + 2, 354), (a, 352)], 22.7, .5, .3, K, s, .2)); p.append(pl([(a + 3, 347.4), (b - 3, 347.4), (b - 3, 351.6), (a + 3, 351.6)], 23, .5, .2, D, s, .2))
        [p.append(txs(tx, (635, 347 + i * 3.4), (635 + w_, 347 + i * 3.4), 22.7, s, W_, 2.4, 1)) for i, (tx, w_) in enumerate((('AIM FIRST THEN SHOOT IT', 37), ('KEEP CABLES DRY', 28), ('NO USER PARTS INSIDE', 34), ('LOT 08', 14)))]
        poly_(p, TF, [(396, 344), (684, 343), (694, 350), (660, 392)], s, BL, .5, .14, 5); poly_(p, TU, [(702, 353), (976, 354)], s, K, 2.4)
    # magwell housing
    MW = [(976, 384), (1058, 383), (1066, 390), (1095, 434), (1088, 441), (1080, 438), (1070, 433), (1018, 458), (1010, 460), (994, 457), (962, 473), (960, 498), (950, 507), (941, 505), (928, 472), (970, 448), (984, 425), (988, 405)]; o = pb(MW, 24.4, MG, 5.4, (), 2)
    RC = [(998, 395), (1050, 394), (1064, 417), (1014, 447), (992, 442)]
    for s in (1, -1): o = cut(o, yprism(tri(mx(RC, 0)), 22.4 if s > 0 else -60, 60 if s > 0 else -22.4, MG))
    o = cut(o, yprism(tri(mx([(956, 476), (1072, 424), (1100, 446), (960, 515)], 0)), -17.4, 17.4, K)); p.append(tidy(o)); TM = tree(p[-1])
    for s in (1, -1): poly_(p, TM, [(996, 393), (1051, 392), (1067, 418), (1014, 450), (990, 444), (996, 393)], s, K, .9); poly_(p, TM, [(932, 470), (972, 451), (985, 424)], s, W_ if 0 else M['slv'], .9)
    # stock
    ST = [(984, 352), (1238, 352), (1238, 473), (1178, 473), (1170, 468), (1142, 434.6), (1096, 434.6), (1064, 384), (984, 384)]; HS_ = [(1174, 452), (1206, 452), (1206, 463), (1181, 463)]; o = pb(ST, 20.6, B, 6, (HS_,), 2); p.append(o); TK = tree(o)
    p += ps([(976, 350), (1142, 350), (1155, 350), (1141, 358), (1060, 358), (1060, 354), (1012, 354), (1012, 358), (981, 358)], 15, 22.4, B, .8); p += ps([(1092, 383), (1188, 384), (1199, 393), (1167, 409), (1163, 421), (1108, 421)], 14, 21.6, B, .8); p += ps([(1200, 393), (1218, 411), (1218, 432), (1176, 432), (1170, 410)], 14, 22.0, B, 1.0)
    for s in (1, -1):
        poly_(p, TK, [(1089, 386), (1093, 381), (1190, 382), (1220, 410), (1220, 434)], s, K, 1.4); poly_(p, TK, [(1089, 386), (1108, 424)], s, K, .8); p.append(txs('SHI-12 // LOT 08 // SHOOT IT', (1092, 373), (1192, 373), 20.7, s, W_, 8, 1)); p.append(txs('MK I', (1222, 386), (1229, 386), 20.7, s, W_, 2.8, 1)); p.append(pl([(1225, 391), (1233, 391), (1233, 394), (1225, 394)], 20.7, .4, .1, W_, s, .1)); p.append(pl([(1212, 358), (1236, 358), (1236, 380), (1216, 380), (1210, 372)], 20.7, .6, .3, K, s, .3))
    scw(p, 1222, 369.6, 21.6, 7); [scw(p, u, v, 22.0, 2.2) for u, v in ((1098, 391), (1184, 391))]; scw(p, 1096, 421.6, 20.8, 1.8)
    p.append(pb([(936, 338), (1237, 338), (1237, 366), (936, 366)], 19.4, B, .8))                # solid core behind the receiver / stock seam
    p.append(pb([(1088, 432), (1104, 432), (1108, 459), (1097, 459.6)], 8, K, 1.2))
    p.append(pb([(1236, 277.4), (1247, 278), (1247, 473.6), (1236, 473.6)], 21.6, M['slv'], 4.6)); BT = [(1245, 278), (1257, 279), (1271.6, 290), (1270, 312), (1264.6, 345), (1264.6, 382), (1271.6, 455), (1263, 473.6), (1245, 473.6)]; p.append(pb(BT, 20.8, R1, 7, (), 3)); TB = tree(p[-1]); ln(p, TB, [(1251, 282), (1251, 470)], K, .6)
    for u, v in ((720, 366), (760, 372), (830, 372)): [srs(p, u, v, TU, s, 1.4, 21.4) for s in (1, -1)]
    for u, v in ((1000, 372), (1080, 372), (1160, 440), (1226, 440), (1130, 428)): [srs(p, u, v, TK, s, 1.5, 20.6) for s in (1, -1)]
    return J('Frame', [q for q in p if q])
def build_mag():
    D, G, A, K = M['gud'], M['gry'], M['stl2'], M['blk']; p = [pb([(958, 476), (1000, 456), (1072, 422), (1081, 440), (1081, 450), (1060, 464), (1050, 465), (968, 508), (958, 506)], 16.6, D, 4, (), 2)]; T = tree(p[0])
    ln(p, T, [(968, 498), (1076, 444)], A, .9); ln(p, T, [(966, 488), (992, 475), (996, 482)], K, 1.4); p += ps([(966, 480), (988, 469), (994, 478), (970, 490)], 8, 17.4, K, .6); p += ps([(1004, 470), (1040, 453), (1046, 460), (1010, 478)], 8, 17.4, G, .8)
    for i in range(3): p += ps([(1050 + i * 8, 447 - i * 3.8), (1055 + i * 8, 444.6 - i * 3.8), (1058 + i * 8, 450 - i * 3.8), (1053 + i * 8, 452.4 - i * 3.8)], 8, 17.6, K, .5)
    return J('Mag', [q for q in p if q])
def build_trigger():
    D, A, K = M['gud'], M['stl2'], M['blk']; p = [pb([(732, 378), (764, 378), (764, 404), (752, 419), (735, 420), (740, 405), (738, 391)], 6.4, D, 1.4)]
    for s in (1, -1): p += [pl([(746, 387), (757, 387), (757, 398), (747, 398)], 6.5, .5, .2, K, s, .3), pl([(747, 406), (756, 406), (751, 414), (745, 414)], 6.5, .5, .2, A, s, .3)]
    return J('Trigger', [q for q in p if q])
def build_optic():                                                                          # reflex sight with tinted side panes, open front to back
    B, BL, G, D, K, A, C, GL = M['tea'], M['bll'], M['gry'], M['gud'], M['blk'], M['stl2'], M['cya'], M['lens']; p = []
    p.append(pb([(665, 245), (688, 245), (693, 250.6), (732, 250.6), (738, 245), (759, 245), (759, 262), (755, 264), (668, 264), (665, 260)], 18.6, G, 2.0)); TG = tree(p[-1]); p.append(xprism([(-15.6, VZ(251)), (15.6, VZ(251)), (15.6, VZ(243)), (-15.6, VZ(243))], UX(668), UX(757), K))
    o = pb([(666, 228), (668, 225.6), (687, 225.6), (691, 235), (733, 235), (733, 223), (752, 224), (790, 226), (791, 250), (762, 251.6), (760, 243.6), (666, 243.6)], 17.2, B, 1.8); p.append(o); TO = tree(o)
    p.append(bevel(xprism([(-9, VZ(226)), (9, VZ(226)), (8, VZ(222)), (-8, VZ(222))], UX(755), UX(787), G), .5, 1, 24)); p.append(xprism([(-15, VZ(249)), (15, VZ(249)), (15, VZ(227.4)), (-15, VZ(227.4))], UX(787), UX(791.8), K))
    PN = [(668, 226), (675, 190.4), (710, 190.4), (713, 205), (717, 213), (732, 222), (733, 236), (690, 236), (686, 226)]
    for s in (1, -1):
        GPN.append(band([(670, 223), (676, 192.4), (709, 192.4), (712, 206), (716, 214.4), (731, 223.4), (731, 234), (691.6, 234), (688, 223)], 15.4, 16.6, GL, s)); E = [V3(u, v, 16) for u, v in PN]; [p.append(one([(a_[0], s * a_[1], a_[2]), (b_[0], s * b_[1], b_[2])], .85, B, 8)) for a_, b_ in zip(E, E[1:] + E[:1])]
        for u, v in ((676, 235.6), (747, 233.4), (777, 234)): p += [disc(u, v, 17.2, 3.6, .6, s, K, 28), disc(u, v, 17.3, 3.0, .8, s, A if u < 770 else B, 28), disc(u, v, 17.5, 1.4, .8, s, K, 6)]
        for u, v in ((676, 253.6), (748, 253.6)): p += [disc(u, v, 18.6, 3.9, .6, s, K, 28), disc(u, v, 18.8, 3.1, .8, s, D, 28), disc(u, v, 19, 1.6, .8, s, K, 6)]
        poly_(p, TO, [(692, 238), (732, 238)], s, BL, .6); poly_(p, TO, [(758, 243.6), (788, 243.6)], s, K, .9)
    p.append(bevel(xprism([(-16.8, VZ(192.4)), (16.8, VZ(192.4)), (15.4, VZ(189.8)), (-15.4, VZ(189.8))], UX(674.6), UX(710.4), B), .5, 1, 24)); p.append(xprism([(-16, VZ(236)), (16, VZ(236)), (16, VZ(232)), (-16, VZ(232))], UX(690), UX(733), K)); p.append(xprism([(-16, VZ(227)), (16, VZ(227)), (16, VZ(222.6)), (-16, VZ(222.6))], UX(668), UX(690), D))
    # slanted front pane + reticle
    zc = VZ(207); xr = UX(672.6); a_, b_ = V3(669.6, 222.4, 0), V3(675.6, 193, 0); L_ = [(a_[0], -15, a_[2]), (a_[0], 15, a_[2]), (b_[0], 15, b_[2]), (b_[0], -15, b_[2])]; V_ = [at3(*q) for q in L_] + [at3(q[0] - .6, q[1], q[2]) for q in L_]; GPN.append(mat(_mesh('pane', [tuple(v) for v in V_], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], GL), GL))
    for u, w in (((0, 0), None),): GLW.append(lx(0, zc, [(xr - .8, 0), (xr - .8, .55), (xr - 1.2, .55), (xr - 1.2, 0)], C, 14))
    for k in range(20):
        t0, t1 = k * math.pi / 10, (k + 1) * math.pi / 10; GLW.append(one([(xr - 1, 5 * math.cos(t0), zc + 5 * math.sin(t0)), (xr - 1, 5 * math.cos(t1), zc + 5 * math.sin(t1))], .26, C, 5)) if k % 5 not in (4,) else None
    OPX['x'] = xr; OPX['c'] = (0, zc); print('OPTIC', xr, zc); return J('Optic', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('shx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101000 + i, **k)
    energy('cya', '#8ff0ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('shx_frs_gls', '#3a98aa', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Handguard', build_handguard), ('Power', build_power), ('Ammo', build_ammo), ('Receiver', build_receiver), ('Cheek', build_cheek), ('Frame', build_frame), ('Mag', build_mag), ('Trigger', build_trigger), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 810, 480, 0); pr('TRIG', 736, 400, 0); pr('FORE', 520, 385, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'SHOT IT', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(748, 380, 0)), 'Mag': at3(*V3(1015, 470, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
