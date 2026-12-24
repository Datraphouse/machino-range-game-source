# WIDOWMAKER thumbhole sniper (game id wdm, build id wdx). Traced through its solved photo camera, on Rare Grade/WIDOWMAKER.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (scope lens reticle); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'wdx_vp.py'\""))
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

SZ = 94.0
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
SZ = 94.0
SZ = 94.0
def q2(u, v, y): a = V3(u, v, y); return (a[0], a[2])
HX_ = lambda r, c=.46: [(r, -r * c), (r, r * c), (r * c, r), (-r * c, r), (-r, r * c), (-r, -r * c), (-r * c, -r), (r * c, -r)]
def slab_(P, y0, y1, m, H=(), b=1.0, segs=1):                                               # one plate per flank, cut through with holes
    o_ = []
    for s in (1, -1):
        o = yprism(tri(mx(P, y1)), min(s * y0, s * y1), max(s * y0, s * y1), m)
        for h in H: o = cut(o, prof_(mx(h, y1), min(s * (y0 - 9), s * (y1 + 9)), max(s * (y0 - 9), s * (y1 + 9)), m))
        o_.append(bevel(tidy(o), b, segs, 24))
    return o_
def hseg(ST, m, b=1.2):                                                                     # convex run through (x, zbottom, halfwidth, zshoulder, ztop, topwidth)
    L = []
    for x, zb, w, zm, zt, wt in ST: L += [(x, w * .8, zb), (x, w, zb + 3.4), (x, w, zm), (x, wt, zt)]
    return bevel(hull(L, m), b, 1, 24)
def build_brake():                                                                          # claw compensator: eight sided tube, open jaws, slanted ports, gas ring
    G, D, K, H = M['wdd'], M['wdd'], M['blk'], M['wdg']; p = []
    o = xprism(HX_(26), 1, -112, G); o = cut(o, xprism(HX_(20.4), 20, -72, D)); o = cut(o, xprism(HX_(8), 20, -140, K))
    C = [[(4, 413), (47, 414.6), (52, 413), (57, 416), (61, 421), (65, 431.6), (73, 431), (84, 417), (88, 420), (95, 440), (107, 450.6), (93, 446), (87, 462), (72, 452), (65, 451), (59, 468), (48, 473.6), (4, 482)],
         [(76, 362), (90, 362), (112, 396), (126, 428), (119, 434.6), (112, 434), (104, 414), (90, 396)], [(104, 362), (117, 362), (134, 395), (146, 415), (143, 422.6), (130, 414), (120, 397)], [(131, 360), (144, 360), (161, 396), (175, 416), (172, 426.6), (160, 427), (152, 410), (143, 395)],
         [(104, 468), (120, 466), (113, 496), (98, 496)], [(135, 452), (143, 451), (145, 460), (138, 473), (130, 496), (118, 496), (126, 466)], [(154, 455), (164, 451), (163, 465), (157, 474), (150, 496), (142, 496), (151, 466)]]
    for s in (1, -1):
        for P in C: o = cut(o, prof_(mx(P, 26), min(s * 5, s * 44), max(s * 5, s * 44), D))
        o = cut(o, prof_(mx([(197, 398), (207, 397), (210.4, 404), (210.4, 462), (199, 466)], 26), min(s * 21, s * 44), max(s * 21, s * 44), K))
    p.append(bevel(tidy(o), .9, 1, 26)); p.append(lx(0, 0, [(-93, 0), (-93, 25.6), (-96, 27), (-113, 27.4), (-117.6, 26), (-118.4, 22), (-118.4, 0)], G, 64)); p.append(lx(0, 0, [(-30, 8), (-30, 15), (-33, 18.6), (-92, 18.6), (-92, 8), (-30, 8)], K, 40))
    for a in range(3): p.append(axl((-105, 0, 0), (0, math.cos(a * 2.094 + .5), math.sin(a * 2.094 + .5)), [(26, 2.4), (27.5, 2.4), (27.7, 1.8)], K, 6))
    return J('Brake', [q for q in p if q])
def knob(p, u, v, Y, r=4.6):                                                                # ball clamp: round nut with a waist and pin above and below
    G, H, K = M['wdg'], M['wdh'], M['blk']
    x, _, z = V3(u, v, Y)
    for s in (1, -1):
        p.append(axl((x, s * (Y - 5), z), (0, s, 0), [(0, 0), (0, r * .8), (2, r), (5, r), (6.4, r * .8), (6.4, r * .5), (7, r * .46), (7, 0)], G, 20))
        for d in (1, -1): p.append(at3(x, s * (Y - 1.4), z) and axl((x, s * (Y - 1.4), z), (0, 0, d), [(r - .6, 1.5), (r + 1, 2.3), (r + 2.4, 2.3), (r + 3, 1.2), (r + 3, 0)], H, 10))
def build_barrel():                                                                         # barrel, strap collars with ball nuts, square sleeve, tapered under bar and upper bright strip
    G, D, K, A, H, O = M['wdg'], M['wdd'], M['blk'], M['wdb'], M['wdh'], M['wdo']; p = []
    p.append(lx(0, 0, [(-110, 0), (-110, 11.8), (-240, 11.8), (-241, 12.6), (-243, 12.6), (-244, 11.8), (-246, 12.8), (-249, 12.8), (-250, 11.4), (-262, 11.4), (-262, 9.4), (-585, 9.4), (-585, 0)], O, 64))
    p.append(xprism(HX_(15.4), -286, -346, G)); p[-1] = bevel(p[-1], 1, 1, 24)
    for x in (-262, -277, -350, -366): p.append(bevel(xprism([(17, -11), (17, 11), (11, 17), (-11, 17), (-17, 11), (-17, -11), (-11, -17), (11, -17)], x + 3, x - 5, D), 1, 1, 24))
    for u, v in ((478, 389), (504, 389), (478, 413), (504, 413), (619, 378), (650, 376), (619, 401), (650, 398)): knob(p, u, v, 21)
    p.append(pb([(250, 391), (465, 378), (476, 377), (448, 386), (250, 407)], 16, H, 1.6)); p.append(pb([(250, 443), (442, 428), (476, 424), (477, 468), (330, 469), (222, 470), (214, 467), (236, 452)], 16, O, 6, (), 2)); T = tree(p[-1])
    ln(p, T, [(256, 447), (440, 432.6), (468, 430)], H, .9); p += [txs(t, (447, v), (471, v - 1.6), 16.05, s, M['whp'], h, 1) for t, v, h in (('STAY BACK', 435.6, 5), ('HOT END', 446, 8)) for s in (1, -1)]; p += [txs('RIFLED IN SPITE', (420, 399.6), (453, 396), 11.9, s, M['whp'], 3.4, 1) for s in (1, -1)]
    p.append(xprism([(-15, -26), (15, -26), (15, 18), (-15, 18)], -258, -575, D)); return J('Barrel', [q for q in p if q])
def build_canopy():                                                                         # long blue upper: needle nose, faceted middle, upswept tail
    B, B2, G, K, W_, H = M['wdc'], M['wd2'], M['wdg'], M['blk'], M['whp'], M['wdh']; p = []
    p.append(hseg([(-94, 19, 8, 21.4, 24, 5), (-126, 17.4, 15, 22, 28.4, 7), (-263, 15, 23.6, 28, 40, 11)], B, 2.8))
    p.append(hseg([(-264.6, 15.4, 24, 30.6, 42.6, 11), (-556, 12.8, 24, 33, 43, 13)], B, 2.6)); T = tree(p[-1])
    p.append(hseg([(-557.4, 12.8, 24, 33, 47, 14), (-597, 12.4, 24, 36, 52, 14)], B)); p.append(hseg([(-596, 12.6, 24, 36, 52, 14), (-657, 22.6, 24, 41, 57, 13)], B)); T2 = tree(p[-1]); p.append(hseg([(-655, 22.6, 24, 41, 57, 13), (-684, 23.6, 24, 43, 58, 13), (-767, 26.6, 22, 38, 57.4, 12), (-781, 31, 15, 40, 54, 9)], B)); T3 = tree(p[-1])
    p.append(pb([(944, 337), (1012, 318), (1040, 322), (1032, 334), (950, 341)], 19, M['wdo'], 1.6)); ln(p, T, [(478, 351), (479, 378)], K, .8)
    p += [txs('WDM-08 LADY', (513, 370), (565, 364.6), 24.1, s, W_, 9, 1) for s in (1, -1)] + [txs('WDM-08 LADY', (907, 336), (951, 331), 24.1, s, W_, 9, 1) for s in (1, -1)] + [txs('EIGHT LEGS', (834, 334), (858, 331.6), 24.1, s, W_, 4, 1) for s in (1, -1)] + [txs('ONE BITE', (834, 340), (858, 337.6), 24.1, s, W_, 4, 1) for s in (1, -1)]
    P = [(857, 287.6), (874, 286), (884, 305), (882, 311), (853, 314)]; p += ps(P, 22, 25.4, G, .7) + ps([(862, 288.6), (873, 287.6), (874, 290), (864, 291)], 24, 25.6, K, .1) + ps([(872, 306.6), (881, 305.6), (881, 308), (872, 309)], 24, 25.6, K, .1)
    p += [dsc(891, 296.6, 24, r, h, s, m, k) for r, h, m, k in ((3.2, .3, K, 20), (2.2, .6, H, 20), (1, .8, K, 6)) for s in (1, -1)]
    for i in range(3): p.append(xprism([(-20, 16), (20, 16), (20, 24), (-20, 24)], -300 - i * 90, -340 - i * 90, B2))
    # own mark: small eight legged spider painted on the receiver plate
    for s in (1, -1):
        p.append(axl((V3(994, 326, 19)[0], s * 18.6, V3(994, 326, 19)[2]), (0, s, 0), [(0, 0), (0, 2.0), (.55, 2.0), (.55, 0)], W_, 14)); x, _, z = V3(994, 326, 19)
        for k in range(4):
            a = math.radians(-50 + 34 * k)
            for d in (1, -1): p.append(one([(x + d * 1.6 * math.cos(a), s * 19.1, z + 1.6 * math.sin(a)), (x + d * 4 * math.cos(a), s * 19.1, z + 4 * math.sin(a) + 1.2), (x + d * 5.4 * math.cos(a), s * 19.1, z + 4.4 * math.sin(a) - .8)], .38, W_, 5))
    return J('Canopy', [q for q in p if q])
def build_shroud():                                                                         # skeleton rail shroud: two pierced side plates, deck, cooling comb, sloped nose, toothed rail
    G, H, D, K = M['wdg'], M['wdh'], M['wdd'], M['blk']; p = []
    OUT = [(336, 319.6), (456, 310.6), (464, 305), (479, 300.4), (600, 292.4), (857, 274), (858, 286), (853, 308), (845, 328.6), (742, 342.4), (740, 331), (734, 321.4), (672, 326), (671, 350), (497, 365), (476, 344.8), (402, 351.6), (380, 350.6), (333, 343.6)]
    HO = [[(354, 325), (388, 322.6), (398, 338), (363, 341)], [(398, 322), (428, 319.4), (438, 335.6), (408, 338)], [(439, 319), (451, 317.6), (463, 333), (450, 335)], [(463, 317), (489, 315), (500, 330.4), (476, 332.4)], [(500, 314), (522, 313), (533, 327.6), (512, 330)], [(552, 308), (637, 302), (657, 317), (653, 334.6), (554, 343.6)], [(756, 293), (825, 288), (833, 298), (826, 316), (776, 320.6), (755, 303)]]
    HO = [rcq(h, 2.4, 3) for h in HO]; pl = slab_(OUT, 22.6, 27, G, HO, 1.2)
    for k_, s in enumerate((1, -1)):
        for (ua, va), (ub, vb) in (((337, 319.4), (456, 310.6)), ((481, 300.3), (600, 292.4)), ((600, 292.4), (856, 274))):
            A, C_ = V3(ua, va, 27), V3(ub, vb, 27); L_ = []
            for q_ in (A, C_): L_ += [(q_[0], s * 27.6, q_[2] - 8), (q_[0], s * 21.6, q_[2] + .6), (q_[0], s * 33, q_[2] + 6), (q_[0], s * 33, q_[2] - 8)]
            pl[k_] = cut(pl[k_], hull3(L_, G))
    p += pl; T = tree(p[0])
    for i, h in enumerate(HO): ln(p, T, h + h[:1], H, .8)
    ln(p, T, [(498, 358), (670, 343.4)], H, 1.4); ln(p, T, [(744, 334.6), (846, 321)], H, 1.2); p += ps([(659, 299.6), (744, 293), (752, 300), (748, 307), (664, 312)], 26, 30, G, 1.4)
    p += slab_([(496, 353), (671, 339), (671, 350.4), (498, 365.6)], 25, 28.6, G, (), 1.1); p += slab_([(741, 333), (848, 319), (845, 328.8), (742, 343)], 25, 28.6, G, (), 1.1)
    zf = lambda x: 63.4 + (x + 284) * .0115
    p.append(xprism([(-12, 40), (12, 40), (12, 56), (-12, 56)], -196, -276, K)); p.append(xprism([(-22.8, 41), (22.8, 41), (22.4, 47), (-22.4, 47)], V3(441, 325, 23)[0], V3(534, 325, 23)[0], K)); p.append(xprism([(-12, 30), (12, 30), (12, 44.6), (-12, 44.6)], -446, -520, K)); p.append(bevel(ploft([(-178, [(0, 52), (23, 52), (23, 53.6), (19, 55), (0, 55)]), (-256, [(0, 53), (23, 53), (23, 56), (18, 58), (0, 58)])], D, 0), .8, 1, 24))
    p.append(bevel(ploft([(-254, [(0, 53), (23, 53), (23, 56), (13, 58.4), (0, 58.4)]), (-268, [(0, 56), (23, 56), (23, 60.6), (13, 66), (0, 66)]), (-284, [(0, 56), (23, 56), (23, 61), (12, 66.6), (0, 66.6)])], G, 0), .8, 1, 24)); p.append(bevel(ploft([(-282, [(0, 55), (23, 55), (23, 58.6), (12, 60.4), (9, 60.6), (9, zf(-282)), (0, zf(-282))]), (-528, [(0, 53), (23, 53), (23, 56.6), (12, 58.6), (9, 59), (9, zf(-528)), (0, zf(-528))])], G, 0), .6, 1, 24)); p.append(bevel(ploft([(-526, [(0, 50), (10, 50), (9, zf(-528)), (0, zf(-528))]), (-752, [(0, 50), (10, 50), (9, zf(-752)), (0, zf(-752))])], G, 0), .6, 1, 24))
    for i in range(47):
        x = -286 - i * 10; z = zf(x); p.append(bevel(xprism([(-8.6, z - 1), (8.6, z - 1), (11.4, z + 1.2), (11.4, z + 2.8), (9.6, z + 4.4), (-9.6, z + 4.4), (-11.4, z + 2.8), (-11.4, z + 1.2)], x, x - 5.4, G), .5, 1, 24))
    xa, xb = V3(552, 325, 23)[0], V3(655, 325, 23)[0]; p.append(xprism([(-15, 40), (15, 40), (15, 57), (-15, 57)], xa, xb, K))
    for i in range(8):
        u = 556 + i * 13; p += slab_([(u, 310), (u + 4, 309.6), (u + 14, 326), (u + 14, 343), (u + 10.4, 343.4), (u + 10, 327.6)], 13, 22.8, G, (), .5)
    p += [x_ for i in range(6) for x_ in slab_([(778 + i * 9, 308), (784 + i * 9, 307.4), (792 + i * 9, 318), (786 + i * 9, 318.6)], 16, 24.6, D, (), .4)]
    return J('Shroud', [q for q in p if q])
def build_hand():                                                                           # under housing: cast frame, layered blue panels, access plates, prow
    B, B2, G, H, D, K, W_ = M['wdc'], M['wd2'], M['wdg'], M['wdh'], M['wdd'], M['blk'], M['whp']; p = []; Y = 27
    FR = [(496, 456), (512, 441), (860, 404), (872, 408), (880, 418), (881, 440), (870, 456), (833, 484.6), (700, 494), (551, 507), (512, 530), (490, 530), (484, 505), (490, 470)]; p.append(pb(FR, Y, G, 5.4)); p.append(pb([(497, 418), (884, 380), (884, 406), (512, 443), (497, 450)], 21.6, B, 3.6)); TU = tree(p[-1])
    x0 = V3(490, 500, Y)[0]; p.append(bevel(hull([(x0 + 3, 20, -44), (x0 + 3, 17, -72), (x0 - 6, 22, -40), (x0 - 6, 20, -76)], D), 1, 1, 24)); p.append(bevel(hull([(x0 + 4, 13, -48), (x0 + 4, 11, -68), (x0, 13, -48), (x0, 11, -68)], K), .8, 1, 24))
    PN = [(B, [(509, 457), (516, 451), (676, 435), (707, 470), (612, 479), (604, 469.6), (508, 479.6)]), (B2, [(508, 483), (603, 472.6), (612, 483), (606, 499), (551, 504), (512, 526), (501, 526), (507, 494)]), (B2, [(615, 482), (708, 473), (714, 489), (610, 498.6)]), (B, [(681, 434), (858, 414.6), (867, 416), (872, 423), (872, 436), (806, 441), (766, 446), (742, 486), (718, 488.6), (711, 471)]), (H, [(769, 449), (804, 444.6), (803, 464), (795, 484.6), (745, 488), (758, 461)]), (D, [(807, 444), (830, 441), (829, 463), (820, 482.6), (799, 484.4), (806, 464)]), (B, [(833, 440), (872, 437.4), (872, 448), (864, 458), (838, 478.6), (824, 481.6), (832, 463)])]
    for m, P in PN: p += ps(P, Y - 5, Y + 1.5, m, 1.0)
    T = tree(p[0]); ln(p, T, [(499, 458), (513, 445), (858, 408), (870, 411)], H, 1.0); ln(p, T, [(493, 470), (490, 505), (492, 524)], H, .9)
    for u, v, r in ((509, 463, 2.6), (670, 446, 2.8), (766, 455.6, 2.2), (863, 422.6, 2.6)): p += [dsc(u, v, Y + 1.5, r_, h, s, m, k) for r_, h, m, k in ((r, .3, K, 20), (r * .78, .6, G, 20), (r * .36, .8, K, 6)) for s in (1, -1)]
    p += [txs('DANGER: SHE BITES', (510, 433), (595, 424), 21.7, s, W_, 10, 1) for s in (1, -1)] + [txs('VENT, THEN RELOAD', (787, 405), (859, 397), 21.7, s, W_, 9, 1) for s in (1, -1)] + [txs('KEEP LEGS CLEAR', (694, 440), (718, 437.6), Y + 1.6, s, W_, 3.6, 1) for s in (1, -1)] + [txs('OF THE WEB', (694, 446), (718, 443.6), Y + 1.6, s, W_, 3.6, 1) for s in (1, -1)]
    for i in range(6): p += ps([(546 + i * 7, 448.6 - i * .7), (550 + i * 7, 448.2 - i * .7), (555 + i * 7, 455 - i * .7), (551 + i * 7, 455.4 - i * .7)], Y, Y + 1.66, W_, 0); p += ps([(814 + i * 6.6, 421.6 - i * .7), (818 + i * 6.6, 421.2 - i * .7), (822 + i * 6.6, 426.6 - i * .7), (818 + i * 6.6, 427 - i * .7)], Y, Y + 1.66, W_, 0)
    for i in range(7): p += ps([(822 + i * 5, 414.4 - i * .55), (824.6 + i * 5, 414 - i * .55), (828 + i * 5, 408.6 - i * .55), (825.4 + i * 5, 409 - i * .55)], Y - .6, Y + .1, W_, 0)
    p += [txs('08-B', (577, 465), (598, 462.4), Y + 1.6, s, W_, 9, 1) for s in (1, -1)]
    BK = [(876, 391), (915, 385), (925, 400), (925, 470), (918, 488), (908, 491.6), (900, 487), (886, 455)]; p.append(pb(BK, 27, G, 6, (), 2)); TB = tree(p[-1]); ln(p, TB, [(884, 436), (898, 442), (910, 460), (915, 484)], D, 1.4)
    for u, v in ((887.6, 399), (912, 407)): p += [dsc(u, v, 27, r_, h, s, m, k) for r_, h, m, k in ((3.6, .3, K, 24), (2.8, .8, H, 24), (1.3, 1, K, 6)) for s in (1, -1)]
    a_, b_ = V3(508, 481, Y), V3(708, 471, Y); sl_ = (b_[2] - a_[2]) / (b_[0] - a_[0])
    import bmesh as bm_
    for q_ in p:
        if not q_: continue
        b_m = bm_.new(); b_m.from_mesh(q_.data)
        bm_.ops.bisect_plane(b_m, geom=b_m.verts[:] + b_m.edges[:] + b_m.faces[:], dist=1e-4, plane_co=a_, plane_no=(-sl_, 0, 1)); b_m.to_mesh(q_.data); b_m.free()
        for v_ in q_.data.vertices:
            d_ = a_[2] + (v_.co.x - a_[0]) * sl_ - v_.co.z
            if d_ > 0 and v_.co.x > V3(872, 440, Y)[0]: v_.co.y *= max(.55, 1 - .021 * d_)
    return J('Handguard', [q for q in p if q])
def build_gas():                                                                            # external recoil cylinders each side: hooked clamp, bright rod, cylinder with end rings, ball nuts
    G, H, D, K, S_ = M['wdg'], M['wdh'], M['wdd'], M['blk'], M['stl2']; p = []; X = lambda u: V3(u, 376, 24)[0]; zc = .6
    for s in (1, -1):
        y = s * 14.6; p.append(lx(y, zc, [(X(700), 0), (X(700), 7.4), (X(727), 7.4), (X(727), 0)], D, 32)); p.append(lx(y, zc, [(X(720), 0), (X(720), 4.6), (X(760), 4.6), (X(760), 0)], S_, 32))
        p.append(lx(y, zc, [(X(755), 5), (X(755), 9.6), (X(757), 10.8), (X(760), 10.8), (X(761), 10), (X(763), 10), (X(764), 11), (X(768), 11), (X(769), 10.2), (X(878), 10.2), (X(879), 11), (X(883), 11), (X(884), 10.2), (X(886), 10.2), (X(887), 11), (X(890), 10.8), (X(893), 9), (X(893), 0), (X(755), 0)], G, 48)); p.append(lx(y, zc, [(X(890), 0), (X(890), 4.4), (X(912), 4.4), (X(912), 5.4), (X(918), 5.4), (X(918), 4.4), (X(934), 4.4), (X(934), 0)], H, 24))
        p.append(bevel(xprism([(s * 5, -6), (s * 5, 8), (s * 21, 8), (s * 21, -6)][::s], X(896), X(908), D), 1, 1, 24))
    knob(p, 903, 352, 24, 4.4); knob(p, 903, 374, 24, 4.4)
    p += slab_([(676, 341), (688, 338.6), (703, 356), (703, 372), (690, 374), (687, 360)], 20, 28, G, (), 1.4) + slab_([(699, 340), (708, 340), (718, 358), (716, 370), (704, 371), (706, 356)], 20, 28, G, (), 1.4) + slab_([(690, 366), (717, 364), (717, 392), (686, 393), (684, 376)], 12, 23, D, (), 1.4) + slab_([(692, 391), (728, 388), (720, 412), (716, 419), (684, 422), (690, 408)], 18, 26, G, (), 1.6)
    p += [dsc(707, 380, 23, r, h, s, m, k) for r, h, m, k in ((7, 2.6, D, 32), (6, 3.8, H, 32), (4.6, 4.2, G, 32)) for s in (1, -1)]
    p += slab_([(676, 329), (730, 325), (730, 340), (676, 345)], 14, 24, D, (), .6) + slab_([(680, 332), (726, 328), (726, 331), (680, 335)], 22, 25, H, (), .3); return J('Gas', [q for q in p if q])
def build_receiver():                                                                       # open cradle round the bolt, pivot lugs, dark inner tray
    G, H, D, K = M['wdg'], M['wdh'], M['wdd'], M['blk']; p = []
    CR = [(927, 367), (950, 364), (951.6, 389), (1037, 380.4), (1039, 362), (1054, 357.6), (1051, 336), (1059, 335), (1065, 344), (1066, 362), (1061, 386), (1052, 392.6), (926, 405), (924.6, 385)]; p += slab_(CR, 13, 22.4, G, (), 2.6); T = tree(p[0]); ln(p, T, [(954, 392), (1040, 383), (1052, 378)], H, .9)
    p.append(pb([(936, 380), (1060, 372), (1060, 396), (930, 407)], 14, D, .6)); p.append(pb([(925, 402), (1050, 391), (1050, 397), (925, 409)], 23.4, G, 1)); p += slab_([(954, 377), (1036, 371), (1036, 380), (954, 389)], 12, 18, G, (), .8); p.append(xprism([(-10.4, -8), (10.4, -8), (10.4, 16), (-10.4, 16)], -555, -612, K)); p.append(pb([(1036, 330), (1062, 328), (1062, 374), (1040, 376)], 13, K, .8)); p.append(pb([(940, 338), (966, 336), (966, 352), (940, 354)], 12, D, .8))
    p += [dsc(939, 376, 22.4, r, h, s, m, k) for r, h, m, k in ((5.4, .4, K, 32), (4.8, 1.8, H, 32), (3.4, 2.1, G, 32)) for s in (1, -1)]
    p += ps([(937, 348), (942, 347), (943, 364), (938, 364)], 12, 16, H, .6); return J('Receiver', [q for q in p if q])
def build_bolt():
    G, H, K, S_ = M['wdg'], M['wdh'], M['blk'], M['stl2']; p = []; z = V3(1000, 350, 12)[2]; X = lambda u: V3(u, 350, 12)[0]
    p.append(lx(0, z, [(X(955), 0), (X(955), 8), (X(958), 9), (X(978), 9), (X(978), 11.4), (X(1036), 11.4), (X(1040), 9.6), (X(1040), 0)], S_, 40)); p += ps([(983, 343), (1008, 339), (1009, 335.6), (1034, 334), (1041, 342), (1038, 354), (1006, 358), (980, 361)], 8, 13, H, 1.2); p += ps([(968, 348), (977, 347.4), (977, 366), (976, 381), (970, 381.6), (967, 364)], 8, 17, H, 1.2); p += ps([(966, 347), (984, 345.6), (984, 349), (966, 351)], 8, 15, H, .6)
    p += [lx(s * 11, V3(990, 367, 11)[2], [(X(950), 0), (X(950), 1.3), (X(1034), 1.3), (X(1034), 0)], S_, 14) for s in (1, -1)]; p += ps([(1009, 351), (1036, 348), (1037, 354), (1009, 357.6)], 11, 13.6, G, .5); return J('Bolt', [q for q in p if q])
def build_well():
    G, H, D, K, O = M['wdg'], M['wdh'], M['wdd'], M['blk'], M['wdo']; p = []; Y = 24
    W1 = [(925, 404), (1051, 392), (1049, 440), (1046.6, 480), (1046.6, 504), (921, 481.4), (924, 450)]; o = pb(W1, Y, G, 4.4)
    PK = [rcq(P, 2.6, 3) for P in ([(928, 411), (952, 409.6), (961, 420), (961, 462.6), (928, 457)], [(972, 408), (1011, 404), (1011, 446), (1005, 451.6), (972, 421)], [(971.6, 437), (977, 435.6), (1009, 467), (1009, 474), (971.6, 467)], [(1020, 403), (1044, 401), (1042, 479.6), (1018, 475.6)])]
    for P in PK: o = bcut(o, P, Y, Y - 2.6, O)
    p.append(o); T = tree(o); [ln(p, T, P + P[:1], H, .9) for P in PK]; p += slab_([(921, 458), (961, 465.6), (1018, 477.6), (1047, 482), (1047, 504.4), (920.6, 482)], 22, 25.4, G, (), 1.2); ln(p, tree(p[-2]), [(923, 479), (1043, 500.6)], H, 1.0); return J('Magwell', [q for q in p if q])
def build_mag():                                                                            # ribbed polymer box magazine: grip slots, feed groove, brace ribs, stepped floor plate
    O, D, K, H = M['wpo'], M['wdd'], M['blk'], M['wpl']; p = []; Y = 16.6
    MO = [(926, 470), (1034, 488), (1031.6, 506), (1031.6, 511), (1029.6, 528), (1025.6, 529), (1016.6, 566), (1019.6, 568), (1016.6, 578), (1013.6, 580), (1011.6, 594), (906, 566), (912, 545), (921, 500)]; o = pb(MO, Y, O, 4.4)
    for P in ([(908, 491), (947, 494.4), (949, 498), (945, 502), (908, 497.6)], [(904, 509.6), (943, 514), (945, 518), (941, 522), (904, 516.6)], [(900, 525), (938, 531.6), (940, 535.6), (936, 539), (900, 533)], [(896, 540), (934, 547), (936, 551), (932, 555), (896, 548)], [(980, 495), (1025, 511), (1024, 520.6), (983, 507.6)], [(968, 531), (1016, 567), (962, 556), (955, 552)], [(972, 527.6), (1021, 528.4), (1013, 560), (1000, 552)]): o = bcut(o, rcq(P, 1.8, 3), Y, Y - 2.4, D)
    p.append(o); T = tree(o); ln(p, T, [(957, 482), (956, 500), (946, 556)], K, 2.0); ln(p, T, [(966, 484), (965, 500), (953, 557)], K, 1.4); ln(p, T, [(961.6, 483), (960.6, 500), (950, 556)], H, 1.4)
    ln(p, T, [(968, 527), (1020, 567)], H, 1.2); ln(p, T, [(971, 525), (1026, 526)], H, 1.2); ln(p, T, [(950, 561), (1016, 575)], H, 1.2)
    for i, v in enumerate((489, 507, 523, 538)): x, _, z = V3(919 - i * 4.0, v, 0); p.append(bevel(xprism([(-13, z - 4.4), (13, z - 4.4), (13, z + 1), (-13, z + 1)], x + 2.6 + i * 2.6, x - 14, O), .8, 1, 24))
    p.append(pb([(905, 566), (1011, 589), (1008, 610.6), (903.4, 582)], Y + 1.4, O, 5, (), 2)); T2 = tree(p[-1]); ln(p, T2, [(906, 573), (922, 577.6), (925, 571), (1000, 591)], K, 1.0); p.append(xprism([(-12, -110), (12, -110), (12, -50), (-12, -50)], -592, -662, D)); return J('Mag', [q for q in p if q])
def build_trigger():
    G, H = M['wdb'], M['wdh']; p = [pb([(1078, 384), (1092, 383), (1092.6, 398), (1089, 412), (1084, 424), (1080, 426), (1075, 424.4), (1082, 412), (1084, 400)], 3.6, G, 1.3, (), 2)]; p += ps([(1084, 390), (1089, 390), (1088, 402), (1080, 420), (1078, 420), (1085, 402)], 2, 4.0, H, .3); return J('Trigger', [q for q in p if q])
TH = [(1152, 375), (1166, 370), (1194, 367), (1210, 375), (1224, 398), (1226, 412), (1218, 430), (1181, 476), (1171, 461), (1160, 440), (1147, 423), (1140.6, 405), (1142, 388)]
def build_chassis():                                                                        # upper lower-receiver with rail, thumbhole grip, guard, side hardware
    O, P2, G, H, D, K, W_ = M['wpo'], M['wpl'], M['wdg'], M['wdh'], M['wdd'], M['blk'], M['whp']; p = []; Y = 14.6
    o = pb([(1056, 332), (1062, 327), (1150, 321), (1160, 318), (1200, 312), (1216, 329), (1219, 346), (1218, 364), (1234, 401), (1248, 414), (1233, 443), (1217, 457), (1200, 478), (1174, 492), (1142, 480), (1116, 434), (1110, 400), (1100, 389), (1060, 387)], Y, O, 5.6, (rcq(TH, 5, 3),), 2); p.append(o); T = tree(o)
    g = pb([(1110, 392), (1142, 384), (1141, 405), (1147, 423), (1160, 440), (1171, 461), (1172, 482), (1167, 516), (1148, 531), (1139, 530), (1132, 517), (1138, 496), (1134, 478), (1115, 436)], 14.4, P2, 7.6, (), 2); p.append(g); TG = tree(g); hexes(p, [(1120, 442), (1130, 438), (1146, 446), (1155, 482), (1150, 500), (1140, 500), (1138, 478)], TG, 1, D, 1.2, 2.3, .16); hexes(p, [(1120, 442), (1130, 438), (1146, 446), (1155, 482), (1150, 500), (1140, 500), (1138, 478)], TG, -1, D, 1.2, 2.3, .16); hexes(p, [(1122, 392), (1138, 390), (1138, 408), (1144, 424), (1122, 428)], T, 1, D, 1.2, 2.3, .16); hexes(p, [(1122, 392), (1138, 390), (1138, 408), (1144, 424), (1122, 428)], T, -1, D, 1.2, 2.3, .16)
    ln(p, TG, [(1114, 431), (1122, 433), (1146, 437), (1152, 442), (1171, 476)], K, 1.0)
    p.append(pb([(1172, 480), (1188, 472), (1204, 466), (1200, 480), (1196, 500), (1167, 517), (1167, 498)], 14.8, O, 2.4, (rcq([(1173, 496), (1191, 480), (1192, 488), (1176, 503)], 2, 2),), 2))
    # rear hump and cast saddle
    p.append(pb([(1134, 316), (1142, 303), (1154, 300), (1180, 298.4), (1192, 300.6), (1202, 308), (1217, 330), (1160, 336), (1134, 332)], 13.6, O, 3.4, (), 3)); p.append(pb([(1153, 301), (1179, 298), (1190, 302), (1191, 333), (1162, 335.6), (1161, 318)], 16.4, G, 4)); 
    zr = lambda u, v: V3(u, v, 9)
    for i in range(12): u = 1042 + i * 9.0; a = zr(u, 319 - i * .72); b = zr(u + 5, 319 - i * .72); p.append(bevel(xprism([(-8, a[2] - 2.4), (8, a[2] - 2.4), (9.4, a[2]), (7.4, a[2] + 2), (-7.4, a[2] + 2), (-9.4, a[2])], a[0], b[0], D), .4, 1, 24))
    p.append(pb([(1036, 322), (1150, 313.6), (1150, 326), (1036, 334)], 9.6, D, 1))
    p.append(pb([(1062, 328), (1158, 321), (1160, 339), (1130, 343), (1084, 348), (1062, 344)], 18.6, G, 1.2)); T3 = tree(p[-1]); p += ps([(1086, 334), (1127, 330.6), (1127, 344), (1086, 349)], 17, 19, K, .3) + ps([(1090, 337), (1127, 334), (1127, 342), (1090, 346)], 17, 19.5, D, .3)
    p += ps(rcq([(1064, 346), (1080, 325), (1085, 329), (1086, 351), (1080, 358)], 3, 4), 17, 23.4, H, 1.4); p += [dsc(1143, 333.6, 18.6, r, h, s, m, 28) for r, h, m in ((3.8, .3, K), (3.2, .9, H)) for s in (1, -1)]
    for i in range(6): u, v = 1066 + i * 12.6, 357.4 - i * 1.5; p += ps(rcq([(u - 5.4, v - 8), (u + 5.4, v - 8.8), (u + 5.4, v + 7), (u - 5.4, v + 7.8)], 4, 4), 14, 20.4, G, 1.1)
    for u, v in ((1097, 374), (1108, 372.6), (1118, 370)): p += ps(rcq([(u - 5, v - 1.6), (u + 5, v - 3), (u + 5, v + 2), (u - 5, v + 3)], 2, 3), 15, 19, H, .8)
    p += [txs('WEBWORK', (1163, 352), (1179, 350), Y + .1, s, W_, 4.4, 1) for s in (1, -1)] + [txs('LOT 8', (1163, 358.4), (1179, 356.6), Y + .1, s, W_, 4.4, 1) for s in (1, -1)]; ln(p, T, [(1130, 346), (1190, 341), (1216, 338)], H, .8)
    p.append(pb(rcq([(1044, 394), (1050.6, 394), (1050.6, 417), (1060, 431), (1089, 428.6), (1100, 420), (1104, 431), (1094, 436.4), (1056, 440.6), (1052, 443), (1051.6, 458.6), (1048, 459), (1044.6, 446)], 2, 2), 8, O, 3, (), 1)); return J('Chassis', [q for q in p if q])
def build_stock():                                                                          # twin rail skeleton stock: sliding cheek rest, spine, lower strut frame, layered butt pad
    O, P2, G, H, D, K, R1 = M['wpo'], M['wpl'], M['wdg'], M['wdh'], M['wdd'], M['blk'], M['rbt']; p = []
    p.append(pb([(1205, 331.6), (1312, 327), (1312, 342), (1205, 346)], 11.6, O, 1.8)); T0 = tree(p[-1]); ln(p, T0, [(1221, 336), (1250, 334.4)], H, .8); p.append(pb([(1205, 344), (1312, 340), (1312, 350), (1205, 354)], 8, K, .4)); p.append(pb([(1205, 352), (1312, 346), (1312, 356), (1205, 361.4)], 11.6, O, 1.6))
    p.append(pb([(1226, 403), (1319, 394.6), (1319, 440), (1301, 441), (1295, 452), (1220, 447), (1229, 436), (1246, 413), (1232, 412)], 11.4, O, 5, (rcq([(1266, 419), (1304, 415), (1305, 431), (1270, 432), (1263, 427)], 3, 3),), 2)); T1 = tree(p[-1]); ln(p, T1, [(1229, 437), (1247, 414), (1310, 409)], K, 1.0); ln(p, T1, [(1262, 434), (1304, 435)], K, 1.0); [ln(p, T1, [a, b], K, w) for a, b, w in (((1265, 409.6), (1270, 409.2), 3), ((1281, 407.6), (1292, 406.6), 2.6), ((1301, 405.6), (1306, 405), 4))]
    p.append(pb([(1303, 331), (1309, 294), (1313, 291), (1324, 291), (1324, 440), (1311, 441), (1311, 396), (1302, 396), (1299, 388), (1305, 356)], 11.4, O, 2.0, (), 2)); T2 = tree(p[-1]); [ln(p, T2, [a, b], K, 4.6) for a, b in (((1315, 334), (1315, 342)), ((1315, 361), (1315, 367)))]
    p.append(pb([(1317, 288), (1331, 285.6), (1331, 452), (1306, 453), (1302, 447), (1319, 438)], 14, D, 4)); p.append(pb([(1326, 287), (1334, 285), (1333, 451), (1326, 452)], 15.6, G, 1.2)); p.append(pb([(1332, 285), (1345, 285), (1353, 294), (1353, 304), (1345, 345), (1343, 395), (1346, 436), (1340, 449), (1332, 452)], 16.4, R1, 6, (), 2)); TB = tree(p[-1]); [ln(p, TB, [(1337, 296 + i * 0), (1335, 440)], K, .9) for i in (0,)]
    c = pb([(1195, 288), (1205, 279.6), (1295, 273), (1312, 285), (1302, 330.6), (1275, 330.6), (1267, 314), (1221, 300)], 13.8, P2, 6.4, (), 2); p.append(c); TC = tree(c); [hexes(p, [(1224, 286), (1296, 280), (1302, 288), (1296, 322), (1280, 324), (1270, 308), (1226, 294)], TC, s, D, 1.2, 2.2, .14) for s in (1, -1)]; ln(p, TC, [(1212, 283), (1218, 291), (1226, 297), (1268, 310), (1278, 327), (1296, 327)], H, .8)
    p.append(pb([(1224, 299), (1244, 303), (1268, 312), (1276, 328), (1298, 328), (1297, 350), (1290, 375), (1277, 374.6), (1272, 352), (1262, 336), (1242, 330), (1240, 309), (1224, 310.6)], 9, D, 1.6)); p.append(pb([(1274, 332), (1298, 331), (1297, 350), (1290, 375), (1278, 374.6)], 11.6, O, 1.6)); T4 = tree(p[-1]); [ln(p, T4, [(1279, 343 + i * 7), (1295 - i, 341 + i * 7)], K, 1.6) for i in range(4)]; p.append(pb([(1251, 354), (1270, 352), (1270, 368), (1258, 369.6)], 6, D, 1.4)); return J('Stock', [q for q in p if q])
def build_scope():                                                                          # digital hood scope: split jaw hood, body, side dial, two turrets, stepped eyepiece, clamp mount
    B, B2, G, H, D, K, W_, C = M['wdc'], M['wd2'], M['wdg'], M['wdh'], M['wdd'], M['blk'], M['whd'], M['cya']; p = []
    Y = 23.5; o = pb([(938, 171), (1050, 166), (1060, 170), (1067, 179), (1067, 222), (968, 224), (957, 209)], Y, B, 0)
    zt_ = lambda u: V3(u, 171 - (u - 938) * .0446, Y)[2]
    def oct_(o_):                                                                          # eight sided hood: long flat facets on both top corners
        for s in (1, -1):
            L_ = []
            for u in (930, 1075): x_ = V3(u, 171, Y)[0]; L_ += [(x_, s * 26, zt_(u) - 10), (x_, s * 14.4, zt_(u) + 1.2), (x_, s * 34, zt_(u) + 8), (x_, s * 34, zt_(u) - 10)]
            o_ = cut(o_, hull3(L_, B))
        return o_
    o = bevel(tidy(oct_(o)), .9, 1, 24); ca = xprism([(-20, 86), (-20, 107), (-12, 118.4), (12, 118.4), (20, 107), (20, 86), (13, 74), (-13, 74)], -560, -640, D); o = cut(o, ca); p.append(o); T = tree(o)
    fr = pb([(938, 171), (950, 170.4), (979, 223), (967, 224), (957, 209)], 24.4, B, 0); fr = bevel(tidy(oct_(fr)), .8, 1, 24); fr = cut(fr, xprism([(-21.4, 86), (-21.4, 108), (-13.4, 119), (13.4, 119), (21.4, 108), (21.4, 86), (15, 70), (-15, 70)], -560, -640, D)); p.append(fr)
    j_ = pb([(938, 253), (951, 236.6), (964, 229), (994, 228), (990, 241), (970, 245.6)], 23.6, B, 1)
    for s in (1, -1):
        xa_, _, za_ = V3(938, 253, Y); xb_, _, zb_ = V3(994, 243, Y); j_ = cut(j_, hull3([(x_, s * y_, z_ + dz) for x_, z_ in ((xa_ + 2, za_), (xb_ - 2, zb_)) for y_, dz in ((26, 9), (14, -1), (34, 9), (34, -8))], B))
    j_ = cut(j_, xprism([(-20.6, 84), (-20.6, 108), (20.6, 108), (20.6, 84), (14, 78.6), (-14, 78.6)], -560, -640, D)); p.append(j_); p.append(pb([(958, 220), (1000, 219), (1000, 230), (962, 232)], 20, D, 1.0)); p[-1] = cut(p[-1], ca) if 0 else p[-1]
    p[-1] = cut(p[-1], xprism([(-14.4, 76), (-14.4, 108), (14.4, 108), (14.4, 76)], -560, -640, D)); p.append(pb([(992, 226), (1066, 222), (1066, 236), (1052, 246), (992, 249)], 13, D, 1)); p += ps([(985, 232), (1006, 230.6), (1008, 238), (986, 240)], 16, 21.4, H, 1)
    p.append(lx(0, 96.4, [(-613, 0), (-613, 19), (-641, 19), (-641, 0)], K, 40)); p.append(lx(0, 96.4, [(-604, 14.6), (-604, 16), (-614, 19), (-614, 14.6)], G, 48)); GPN.append(lx(0, 96.4, [(-608, 0), (-608, 14.8), (-608.6, 14.8), (-608.6, 0)], M['lens'], 48))
    tr = [(9.4 * math.sin(a) * (1 - .32 * max(0, math.cos(a))), 95 + (9.4 if math.cos(a) < 0 else 15) * math.cos(a)) for a in [k * math.pi / 14 for k in range(28)]]; GLW.append(xprism(tr, -610, -613.6, C)); GLW.extend([one([(-607, a, 95), (-607, b, 95)], .5, C, 6) for a, b in ((8.6, 13), (-8.6, -13))]); GLW.extend([one([(-607, 0, 84 - 0 + i * 2.2), (-607, 0, 85 + i * 2.2)], .5, C, 6) for i in range(-1, 5)])
    ln(p, T, [(944, 186), (1006, 183), (1052, 178)], B2, .8); ln(p, T, [(1052, 170), (1052, 221)], K, .8); ln(p, T, [(995, 219), (1021, 192), (1050, 190)], K, .7); ln(p, T, [(940, 173), (968, 222), (994, 221)], H, 1.2)
    for i in range(3): p += ps([(963 + i * 11.6, 179 - i * .5), (969 + i * 11.6, 178.6 - i * .5), (977 + i * 11.6, 186 - i * .5), (971 + i * 11.6, 186.6 - i * .5)], 21, 23.9, K, 0)
    for u in (959, 966): p += ps([(u, 240), (u + 5, 239), (u + 1, 246), (u - 3, 247)], 16, 23.8, K, 0)
    p += [txs('EIGHT EYES', (985, 191), (1007, 189.6), Y + .05, s, W_, 4, 1) for s in (1, -1)] + [txs('OPEN', (985, 196), (1000, 195), Y + .05, s, W_, 4, 1) for s in (1, -1)]; ln(p, T, [(966, 203), (971, 192), (974, 191), (979, 201)], K, 1.4)
    p += ps([(1031, 196), (1052, 195), (1052, 217), (1032, 218.6)], 21, 25.6, G, .8); [p.extend(ps([(1041, 198 + i * 4), (1051, 197.4 + i * 4), (1051, 199 + i * 4), (1041, 199.6 + i * 4)], 23, 26.6, H, .3)) for i in range(5)]
    p.append(bevel(ploft([(V3(977, 164, 0)[0], [(0, 122), (9, 122), (9, 125), (7, 126.6), (0, 126.6)]), (V3(1033, 164, 0)[0], [(0, 122), (9, 122), (9, 125), (7, 126.6), (0, 126.6)])], G, 0), .8, 1, 24))
    # tube and eyepiece
    p.append(lx(0, SZ, [(-676, 0), (-676, 19.4), (-690, 20.4), (-742, 20.4), (-746, 18.6), (-754, 18.6), (-754, 0)], B, 56)); p.append(lx(0, SZ, [(-752, 0), (-752, 19.6), (-755, 20), (-757, 21.4), (-761, 21.4), (-762, 20), (-766, 20), (-767, 21.8), (-774, 21.8), (-775, 20.4), (-778, 20.4), (-780, 21.4), (-784, 21), (-786, 19), (-786, 17), (-776, 16.4), (-776, 0)], K, 56)); p.append(lx(0, SZ, [(-776.4, 0), (-776.4, 16), (-777, 16), (-777, 0)], M['blp'], 40))
    p.append(pb([(1124, 194), (1142, 193), (1142, 210), (1124, 211)], 20.6, G, 1.4)); xs, _, zs = V3(1086, 205.5, 29)
    for s in (1, -1):
        p.append(axl((xs, s * 14, zs), (0, s, 0), [(0, 0), (0, 13.4), (6, 13.4), (6.6, 14.2), (12, 14.2), (12.8, 12.4), (12.8, 11), (15.4, 10.6), (16, 9.8), (16, 0)], D if s > 0 else D, 48)); [p.append(axl((xs + 14 * math.cos(k * math.pi / 14), s * 20.8, zs + 14 * math.sin(k * math.pi / 14)), (0, s, 0), [(0, 0), (0, .9), (5, .9), (5, 0)], H, 6)) for k in range(28)]
        p.append(axl((xs, s * 29.8, zs), (0, s, 0), [(0, 0), (0, 8.8), (.8, 8.4), (.8, 0)], G, 40)); p.append(one([(xs, s * 30.7, zs - 7), (xs, s * 30.7, zs + 7)], .7, K, 6)); [p.append(one([(xs + 7 * math.cos(a), s * 30.6, zs + 7 * math.sin(a)), (xs + 8.2 * math.cos(a), s * 30.6, zs + 8.2 * math.sin(a))], .28, W_, 4)) for a in [k * math.pi / 8 for k in range(16) if k % 8 != 4]]
    def tur(c, d, r):
        p.append(axl(c, d, [(0, 0), (0, r * 1.1), (3, r * 1.1), (3.6, r), (11, r), (12, r * .86), (12, 0)], D, 36)); d_ = Vector(d).normalized(); a_ = d_.orthogonal().normalized(); b_ = d_.cross(a_)
        for k in range(22): w = a_ * math.cos(k * math.pi / 11) * r + b_ * math.sin(k * math.pi / 11) * r + Vector(c); p.append(axl(tuple(w + d_ * 4.4), tuple(d_), [(0, 0), (0, .75), (6, .75), (6, 0)], G, 6))
    tur((V3(1093, 170, 0)[0], 0, SZ + 20), (0, 0, 1), 10); [tur((V3(1118, 184, 14)[0], s * 11, SZ + 11), (0, s * .75, .66), 8.4) for s in (1, -1)]
    # mount
    p.append(pb([(969, 251), (1002, 249), (1048, 246), (1060, 243), (1066, 234), (1092, 232.6), (1092, 260), (1062, 264), (1052, 258), (1013, 262), (1004, 269), (969, 270)], 16.6, G, 1.4)); T5 = tree(p[-1]); p.append(pb([(936, 249), (969, 248), (969, 264), (936, 265)], 12.4, D, 1.2)); ln(p, T5, [(1013, 253), (1050, 250), (1056, 257), (1012, 260.6), (1013, 253)], H, .8); p += [txs('LEVEL WITH ME', (1016, 256), (1048, 253.6), 16.7, s, W_, 3, 1) for s in (1, -1)]
    for u, v in ((986.6, 260), (1078, 254)): p += [dsc(u, v, 16.6, r_, h, s, m, k) for r_, h, m, k in ((3.6, .4, K, 24), (3, 1, H, 24), (1.4, 1.2, K, 6)) for s in (1, -1)]
    OPX['x'] = -608; OPX['c'] = (0, SZ); print('OPTIC', -608, SZ); return J('Scope', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('wdx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101500 + i, **k)
    energy('cya', '#1fdcd2', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('wdx_frs_gls', '#3a98aa', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Barrel', build_barrel), ('Canopy', build_canopy), ('Shroud', build_shroud), ('Handguard', build_hand), ('Gas', build_gas), ('Receiver', build_receiver), ('Bolt', build_bolt), ('Magwell', build_well), ('Mag', build_mag), ('Trigger', build_trigger), ('Chassis', build_chassis), ('Stock', build_stock), ('Scope', build_scope)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1130, 460, 0); pr('TRIG', 1084, 405, 0); pr('FORE', 700, 480, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'WIDOWMAKER', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(1086, 386, 0)), 'Mag': at3(*V3(982, 480, 0)), 'Bolt': at3(*V3(1000, 350, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
