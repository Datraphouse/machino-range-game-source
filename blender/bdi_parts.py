# BOOMDILE crocodile rocket launcher (game id bdl, build id bdi). Traced through its solved photo camera, on Legendary Grade/Boomdile.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (lit slots, sights), GlowAlt (drum cells); GlassTubes (drum cover); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'bdi_vp.py'\""))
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
def paints():
    blotch('zgr', '#7c8a5e', 14, .52, .68); blotch('zgr', '#4a3024', 15, .525, .62); blotch('zgr', '#6e4630', 60, .59, .68); blotch('zgr', '#2a2a1c', 95, .60, .72); blotch('zgr', '#c8c4b4', 130, .66, .73)
    blotch('zgd', '#5a3a28', 20, .52, .64); blotch('zgd', '#1e2016', 80, .58, .72); blotch('zrs', '#66714d', 18, .50, .62); blotch('zrs', '#3a241a', 50, .50, .66); blotch('zrs', '#b4a89a', 120, .62, .72)
    blotch('zrb', '#7a4a30', 40, .52, .68); blotch('zrb', '#261a15', 28, .52, .66); blotch('zdk', '#5a3a28', 40, .55, .70); blotch('zbs', '#5a4034', 34, .52, .66); blotch('zbs', '#c8c6c0', 110, .62, .72); blotch('zbn', '#5a4438', 50, .52, .68); blotch('zcl', '#5a5c60', 60, .60, .74); blotch('zcl', '#4a342a', 30, .60, .70)
    blotch('zwo', '#4a2e1a', 120, .46, .66, .07, 5); blotch('zwo', '#a5835c', 190, .58, .76, .05, 4); blotch('zw2', '#241610', 150, .46, .66, .07, 5); blotch('zwg', '#38220f', 130, .47, .66, 1, 5, .12); blotch('zwg', '#7d5f42', 60, .56, .76, 1, 4, .2)
    for n in ('zrp', 'zr2'): blotch(n, '#1c1a12', 420, .54, .70, 1, 3); blotch(n, '#7a7054', 560, .66, .82, 1, 3)
    blotch('zlc', '#3a2619', 60, .50, .68); blotch('zlc', '#9c7552', 120, .60, .74); blotch('zle', '#3a2619', 50, .50, .68); blotch('zle', '#8f6a4a', 90, .60, .76); blotch('zln', '#7a7258', 70, .58, .70); blotch('zbt', '#6a5628', 60, .52, .70); blotch('zbx', '#4a3422', 60, .52, .70); blotch('zpp', '#5a4840', 26, .54, .68); blotch('zpp', '#c4c4c6', 80, .62, .74); blotch('zp2', '#5c4034', 24, .50, .66); blotch('zor', '#5a3a1c', 40, .5, .66)
    for n in ('zc4', 'zc6'): blotch(n, '#8a6a4a', 90, .58, .74)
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
def sec(a, b_, H, m, b=.8): return oct_([(a, H), (b_, H)], m, b)
def build_muzzle():                                                                           # crocodile head: welded sheet jaws, saw teeth, bore ring, vent face
    G, A, B, D, K, C_ = M['zgr'], M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zbs']; p = []
    up = [(168, 293), (185, 335), (189, 372), (192, 402), (200, 435), (213, 410), (223, 433), (231, 411), (243, 430), (256, 405), (267, 427), (280, 402), (290, 396), (292, 318), (250, 326), (196, 330)]
    p += pl([(186, 335), (190, 372), (192, 402), (200, 435), (213, 410), (223, 433), (231, 411), (243, 430), (256, 405), (267, 427), (280, 402), (296, 396), (296, 312), (240, 322)], (0, 45.5, 0), WLL, -3.4, 0, G, .7)      # cheek with zig-zag teeth
    p += pl([(168, 293), (186, 335), (240, 322), (296, 312), (292, 266), (250, 277), (215, 278)], (0, 45.5, 48), SLP, -3.4, 0, G, .7)      # shoulder sheet
    for P in ([(192, 402), (200, 435), (213, 410), (223, 433), (231, 411), (243, 430), (256, 405), (267, 427), (280, 402), (272, 396), (200, 396)],): p += pl(P, (0, 45.5, 0), WLL, -.4, .5, C_, .3)
    p.append(bevel(tidy(prof_([(2, 67), (2, 69.8), (-60, 71.6), (-60, 68)], -33, 33, A)), .8, 1, 24)); p.append(bevel(tidy(prof_([(-3, 69), (-3, 70.8), (-58, 72.6), (-58, 71)], -29, 29, G)), .5, 1, 24))
    n = (.915, 0, .403)
    for P in ([(84, 275), (110, 279), (98, 292), (65, 330)], [(109, 279), (136, 285), (125, 292), (90, 331)], [(135, 284), (160, 291), (153, 301), (116, 339)]): p += pl(P, (1.5, 0, 70), n, -2.6, 0, M['zbn'], .5, (1,))
    weld(p, [(2.4, -31.5, 70.6), (2.4, 30, 70.6), (2.4, 33.4, 67), (2, 45, 49), (1.6, 45.5, 33)], 1.7, 3, (1,)); weld(p, [tuple(rp(u, v, (0, 45.5, 0), WLL)) for u, v in ((190, 374), (208, 370), (228, 364))], 1.5, 8)
    weld(p, [tuple(rp(u, v, (0, 45, 50), SLP)) for u, v in ((170, 292), (190, 284), (214, 280))], 1.2, 9)
    p += pl([(147, 425), (163, 385), (182, 345), (188, 372), (192, 400), (189, 410)], (0, 46.5, 0), WLL, -2.4, .4, M['zbn'], .5, (1,)); p += pl([(82, 330), (92, 330), (93, 392), (88, 409), (84, 394), (79, 410), (68, 410)], (0, -45, 0), WLL, -2, 1, M['zbn'], .4, (1,))                    # long corner fangs
    lo = [(182, 541), (183, 469), (207, 488), (214, 453), (228, 466), (234, 437), (251, 458), (256, 430), (268, 440), (279, 462), (281, 500), (270, 512), (178, 556)]; p += pl(lo, (0, 46, 0), WLL, -3.4, 0, G, .7); p += pl([(183, 469), (207, 488), (214, 453), (228, 466), (234, 437), (251, 458), (256, 430), (268, 440), (262, 462), (234, 470), (208, 500), (184, 492)], (0, 46, 0), WLL, -.4, .5, C_, .3)
    f = [(63, 516), (63, 462), (85, 518), (85, 480), (107, 522), (108, 483), (131, 530), (131, 478), (166, 540), (178, 556), (80, 531)]; p += pl(f, (12, 0, 0), (1, 0, 0), -3.2, 0, M['zbn'], .6, (1,))
    p.append(bevel(tidy(prof_([(12, -47.6), (12, -44), (-46, -34), (-46, -38)], -46, 46, B)), .8, 1, 24)); weld(p, [(11, -44, -46.4), (12, 0, -46.4), (12, 44, -46.4)], 1.7, 13, (1,)); weld(p, [(10, 46, -45.6), (-36, 46, -37.6)], 1.5, 15); weld(p, [(11.6, 46, -45), (11, 46, -38)], 1.7, 16)
    fr = cut(oct_([(-6, [(36, -36), (41.6, -30), (41.6, 48), (31, 66)]), (-60, [(36, -34), (41.6, -28), (41.6, 48), (31, 66.5)])], B, .8), xprism([(-28, 30), (28, 30), (28, 60), (-28, 60)], -12, 0, K), xprism(rg(0, 0, 29.4, 40), -57, 4, K)); p.append(fr)                       # inner box
    p += [bevel(xprism([(-27, z), (27, z), (27, z + 2.6), (-27, z + 1.4)], -12, -8.4, D), .4, 1, 24) for z in (44, 48, 52, 56)]; p.append(bevel(xprism([(-29, 26), (31, 26), (31, 43), (-29, 43)], -8, -5, D), .8, 1, 24)); p.append(bevel(xprism(rx(-20, 32, 22, 36.6, 2.2), -5.2, -4.6, K), .1, 1, 24))
    p += [bevel(xprism([(s * 31, -30), (s * 37, -30), (s * 37, 44), (s * 31, 44)][::s], -8, -3.4, M['zcl']), .8, 1, 24) for s in (1, -1)]
    lx_ = lambda L, m, k=56: p.append(lx(0, 0, L, m, k)); lx_([(0, 22), (.8, 23), (.8, 27), (-.6, 28.4), (-9, 28.6), (-10, 30), (-60, 30), (-60, 22), (-24, 21.6), (-23, 20), (-3, 20)], M['zbn']); lx_([(-8, 29), (-8, 33.6), (-9.4, 35), (-14, 35), (-15, 33), (-15, 29)], M['zbn']); lx_([(-17, 29), (-17, 36.4), (-24, 36.4), (-24, 29)], M['zbn']); lx_([(-58, 0), (-58, 23), (-60, 23), (-60, 0)], K); lx_([(-22, 15), (-22, 20.6), (-59, 20.6), (-59, 0), (-57, 0), (-57, 19), (-24, 19), (-24, 15)], K); lx_([(-30, 18), (-30, 22.4), (-33, 22.4), (-33, 19)], D)
    for i in range(8): a = i * .785 + .3; p.append(axl((-8, 32 * math.cos(a), 32 * math.sin(a)), (1, 0, 0), [(-1, 0), (-1, 1.3), (.8, 1.1), (.8, 0)], M['ams'], 8))
    for u, v in ((271, 447), (268, 458)): c = V3(u, v, 46); [p.append(lumps([(c[0] + dx, s * 46.4, c[2] + dz) for dx, dz in ((0, 0), (1.4, -1), (-1, -1.6))], 1.7, M['zor'], 4)) for s in (1, -1)]
    rivs(p, [(270, 476), (274, 487)], 46.2, 3.0, M['zwt']); return J('Muzzle', [k for k in p if k])
def scl(p, T, u0, u1, v0, v1, du, dv, m):                                                      # crocodile hide: uneven diamond scales, each outlined by a bowed crease
    g = random.Random(4); J_ = {}
    def nd(i, j):
        if (i, j) not in J_: J_[(i, j)] = (u0 + i * du / 2 + g.uniform(-.16, .16) * du, v0 + j * dv - .21 * i * du / 2 + g.uniform(-.14, .14) * dv)
        return J_[(i, j)]
    for i in range(int((u1 - u0) / du * 2)):
        for j in range(int((v1 - v0) / dv) + 1):
            if (i + j) % 2: continue
            for k in (1, -1):
                a, b_ = nd(i, j), nd(i + 1, j + k); c = ((a[0] + b_[0]) / 2 + 1.2, (a[1] + b_[1]) / 2 + 1.6 * k)
                if g.random() < .86: inl(p, T, [tuple(q) for q in spl_([a, c, b_], 3)], .7 + .4 * g.random(), .1, m, st=4)
def build_body():                                                                             # square rocket tube: folded roof steps, crocodile-hide plate, name plate, lower flanges
    G, A, B, D, K, C_, H = M['zgr'], M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zbs'], M['zgd']; p = []
    p.append(sec(-44, -236, [(37, -31), (41.6, -26), (41.6, 48), (31, 68)], B, .9)); W = lambda g, z, w=33: [(42 + g, 43), (43.4 + g, 45), (43.4 + g, 50), (w + g * .5, z)]
    p += [sec(-44, -61, [(41, 30), (43, 32), (43, 49), (32.4, 70)], G, .7), sec(-60, -98, W(.6, 72.4), G, .9), sec(-62.4, -95, W(1.6, 74, 31), G, .5)]; p.append(sec(-98, -104, W(0, 70), D, .5))
    cr = [(47.4, 40), (48.6, 42.4), (48.2, 52.6), (35.6, 76.4), (30, 77.6)]; o = oct_([(-93, [(47.4, 42), (48.6, 44), (48.2, 52.6), (35.6, 75.4), (30, 77.2)]), (-140, cr), (-180, [(47.4, 40), (49.2, 42.4), (48.6, 53), (36, 78), (30, 79)]), (-226, [(47, 41), (48, 43), (47.4, 53), (35, 78.6), (30, 80)])], G, .9); o = cut(o, xprism([(-60, -20), (60, -20), (45, 40), (45, 49), (32, 76), (-32, 76), (-45, 49), (-45, 40)], -300, -60, B)); p.append(o); T = tree(o)
    scl(p, T, 352, 520, 262, 312, 26, 10, M['zgx']); ln(p, T, [(440, 224), (455, 250), (470, 272)], C_, 1.2, .3, 8); ln(p, T, [(344, 262), (372, 257), (402, 250)], C_, .9, .2, 6); ln(p, T, [(341, 266), (347, 284), (344, 290), (351, 314)], C_, .9, .2, 5); ln(p, T, [(418, 270), (430, 288), (436, 296)], C_, .7, .2, 6); None
    p += pl([(346, 226), (386, 230), (392, 237), (382, 236), (346, 231)], (0, 0, 79), UPV, -1, 1.2, A, .4, (1,)); p.append(bevel(xprism([(-28, 77), (28, 77), (24, 80.4), (-24, 80.4)], -98, -93, A), .7, 1, 24))
    f = sec(-44, -232, [(42, -12), (43.6, -10), (43.6, 32), (42, 34)], G, .6); f = cut(f, *[yprism([V3(u + 1.7 * math.cos(q), v + 1.7 * math.sin(q), 43.6)[::2] for q in [i * .785 for i in range(8)]], min(s * 42.6, s * 50), max(s * 42.6, s * 50), K) for s in (1, -1) for u, v in ((299, 408), (305.4, 406), (312, 404), (318.6, 402), (300, 416), (306.4, 414), (313, 412), (319.6, 410))]) if 1 else f; p.append(f)
    p += pl([(290, 397), (327, 386), (333, 434), (300, 440)], (0, 43.6, 0), WLL, -1, .5, B, .3); p[-2:] = [cut(q, *[yprism([V3(u + 1.6 * math.cos(a), v + 1.8 * math.sin(a), 44)[::2] for a in [i * .785 for i in range(8)]], min(s * 40, s * 50), max(s * 40, s * 50), K) for u, v in ((299, 408), (305.4, 406), (312, 404), (318.6, 402), (300, 416), (306.4, 414), (313, 412), (319.6, 410))]) for q, s in zip(p[-2:], (1, -1))]
    P = [(340, 352), (346, 341), (440, 327), (548, 311), (549, 380), (440, 408), (345, 432), (333, 428), (330, 366)]; pt = pl(P, (0, 47.6, 0), WLL, -3.6, 0, G, .8); p += pt
    for s, q in zip((1, -1), pt):
        Tq = tree(q); a, b_ = ((337, 395), (549, 340)) if s > 0 else ((549, 340), (337, 395)); Y = 47.7
        c = (np.array(V3(*a, Y)) + np.array(V3(*b_, Y))) / 2; d = np.array(V3(*b_, Y)) - np.array(V3(*a, Y)); L_ = np.linalg.norm(d); t = wt('CROCODYLE', (0, 0, 0), (1, 0, 0), (0, 0, 1), 29, M['zln'], .22); xs = [v.co for v in t.data.vertices]; o0 = np.array(at3(0, 0, 0)); kx = (np.array(at3(1, 0, 0)) - o0); k2 = kx @ kx; X_ = [float((np.array(v) - o0) @ kx / k2) for v in xs]; sx = L_ / (max(X_) - min(X_)); bpy.data.objects.remove(t); t = wt('CROCODYLE', (c[0], s * (Y + .12), c[2]), (d[0], 0, d[2]), (0, 0, 1), 29, M['zln'], .22, sx); p.append(cut(t, *[yprism([(x_ - .6, -30), (x_ + .6, -30), (x_ + .6, 60), (x_ - .6, 60)], min(s * 44, s * 52), max(s * 44, s * 52), G) for x_ in [V3(337, 395, Y)[0] + (V3(549, 340, Y)[0] - V3(337, 395, Y)[0]) * f for f in (.060, .287, .407, .522)]]))
    fl_ = [(300, 450), (300, 500), (318, 480), (374, 456), (376, 468), (383, 470), (384, 453), (404, 447), (407, 455), (418, 432), (466, 432), (470, 440), (476, 432), (538, 420), (550, 390), (550, 378)]; p += pl(fl_, (0, 44.4, 0), WLL, -3.4, 0, H, .6); p += pl([(420, 432), (466, 431), (536, 419), (548, 392), (540, 384), (470, 408), (424, 420)], (0, 44.4, 0), WLL, 0, .9, G, .4)
    # block behind the rope and strap
    p.append(sec(-228, -334, [(37, -31), (43, -26), (43, 51), (33, 77)], G, .9)); p.append(sec(-236, -272, [(43, 34), (44.6, 36), (44.6, 51.4), (34, 78.6)], A, .7)); p.append(sec(-296, -331, [(43, 28), (45, 30), (45, 51.6), (34, 79.6)], G, .8)); p.append(sec(-300, -327, [(43, -22), (44.6, -20), (44.6, 24), (43, 26)], B, .7)); p.append(sec(-332, -398, [(37, -31), (42, -26), (42, 53), (33, 80.6)], A, .9)); p.append(sec(-340, -372, [(42, 36), (43.6, 38), (43.6, 53.4), (33.8, 82.6)], G, .7)); p.append(sec(-374, -394, [(42, 40), (43.4, 42), (43.4, 53.4), (33.4, 82)], G, .7))
    p += pl([(565, 440), (584, 433), (590, 450), (573, 456)], (0, 38, 0), WLL, -4, 3, C_, .8); p += pl([(562, 436), (640, 412), (640, 424), (566, 446)], (0, 38, 0), WLL, -4, 1.4, B, .6)
    return J('Body', [k for k in p if k])
def build_shroud():                                                                           # stepped rear roof, rail, ribbed housing, electronics slabs
    G, A, B, D, K, C_, H = M['zgr'], M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zbs'], M['zgd']; p = []
    p.append(sec(-394, -640, [(32, -26), (36, -20), (36, 50), (30, 84)], D, .9)); U = lambda z, y=41, zb=48, w=33, zs=66: [(y - 1.6, zb), (y, zb + 2), (y, zs), (w, z - 1.6), (w - 2, z)]
    p.append(sec(-392, -412, U(83, 41, 60), G, .8)); p.append(sec(-412, -472, U(83, 41.4, 50), G, .9)); p.append(sec(-418, -430, U(84.6, 42.8, 58), A, .6)); p.append(sec(-446, -470, [(37, 62), (38, 64), (36, 74), (31, 85)], C_, .6))
    p.append(sec(-470, -574, U(87, 41.4, 49), G, .9)); p.append(sec(-476, -556, U(90, 40, 72, 31, 78), G, 1.2)); p.append(sec(-556, -566, U(88.6, 43, 60), G, .7)); p.append(sec(-566, -604, U(91, 42, 58), G, .9))
    w_ = M['zln']
    for L in ([(784, 214), (788, 224)], [(790, 210), (788, 226)], [(795, 211), (797, 224)], [(800, 209), (799, 224)], [(782, 219), (804, 212)], [(832, 208), (831, 218)], [(836, 204), (838, 217)], [(842, 204), (842, 216)], [(848, 202), (848, 214)], [(830, 213), (852, 207)], [(851, 203), (846, 211)]): p += [tb([(x, s * 41.9, z) for x, _, z in px3(L, 41.9)], .55, w_, 4) for s in (1, -1)]
    for s in (1, -1): p.append(axl((-404, s * 41, 37), (-1, 0, 0), [(0, 0), (0, 8.4), (1.4, 9.8), (186, 9.8), (188, 8.4), (188, 0)], G, 22)); p += [axl((x, s * 41, 37), (-1, 0, 0), [(0, 9), (0, 10.6), (3, 10.6), (3, 9)], A, 22) for x in (-430, -520, -572)]
    for i in range(6): p += [bevel(prof_([(-578 - 4.2 * i, 14), (-580.6 - 4.2 * i, 14), (-580.6 - 4.2 * i, 62), (-578 - 4.2 * i, 62)], s * 34, s * 40.4, M['zco']), .4, 1, 24) for s in (1, -1)]
    RB = [(38, 46), (40, 48), (40, 56), (40, 72), (33, 89), (30, 91)]; p.append(oct_([(-600, RB), (-800, [(38, 46), (40, 48), (40, 56), (40, 74), (33, 91), (30, 93)]), (-1016, [(38, 46), (40, 48), (40, 56), (40, 76), (34, 93), (31, 95.4)])], G, .9))
    p += [bevel(prof_([(-606, z), (-1012, z + .6), (-1012, z + 4.2), (-606, z + 3.6)], s * 39, s * 42.6, A), 1.0, 1, 24) for z in (54, 60, 66) for s in (1, -1)]; p += pl([(905, 160), (905, 178), (1140, 136), (1137, 122), (1000, 147)], (0, 40, 0), WLL, 0, 1.2, G, .5)
    for a, b_ in ((-640, -700), (-760, -806), (-860, -1008)): p.append(bevel(xprism([(-30, 89), (30, 89), (26, 95), (-26, 95)], b_, a, G), 1.2, 1, 24))
    p.append(sec(-640, -1024, [(30, -4), (34, 0), (34, 44), (31, 48)], D, .9)); p.append(sec(-640, -822, [(24, -30), (28, -26), (28, 0), (24, 2)], M['zcl'], .9))
    p += pl([(1000, 192), (1046, 186), (1144, 167), (1144, 182), (1000, 214)], (0, 34, 0), WLL, 0, 2.4, M['zcl'], .6); st_ = pl([(1096, 186), (1140, 179), (1140, 192), (1096, 202)], (0, 35.4, 0), WLL, 0, 2.6, C_, .5)
    hl = [[(u + 1.5 * math.cos(a), v + 4 * math.sin(a)) for a in [i * .7 for i in range(9)]] for u, v in ((1103, 194.6), (1108, 193.6), (1113, 192.6), (1118, 191.6))] + [[(u + 2.6 * math.cos(a), v + 3 * math.sin(a)) for a in [i * .7 for i in range(9)]] for u, v in ((1127, 189.8), (1135, 187.6))]; p += [cut(q, *[yprism([V3(u, v, 38)[::2] for u, v in h], min(s * 36.6, s * 44), max(s * 36.6, s * 44), K) for h in hl]) for q, s in zip(st_, (1, -1))]
    p += pl([(935, 212), (960, 206), (960, 222), (936, 229)], (0, 34, 0), WLL, 0, 3, M['zcl'], .6); p += pl([(943, 207), (948, 206), (948, 214), (943, 215)], (0, 37, 0), WLL, 0, .6, w_, .2); p += pl([(1036, 206), (1062, 202), (1062, 216), (1036, 222)], (0, 34, 0), WLL, 0, 2.6, D, .5)
    T2 = tree(p[-2]); [p.append(wt('1 1 0 4', (V3(1049, 211, 37)[0], s * 36.8, V3(1049, 211, 37)[2]), (-s, 0, 0), (0, 0, 1), 5.6, w_, .2, .8)) for s in (1, -1)]
    p += pl([(910, 196), (934, 192), (934, 236), (922, 244), (908, 240)], (0, 34, 0), WLL, 0, 1.8, D, .5); p += pl([(938, 240), (995, 226), (998, 240), (968, 250), (964, 247), (942, 254)], (0, 34, 0), WLL, 0, 1.6, B, .5)
    rivs(p, [(1127, 170), (1012, 207)], 36.4, 2.0); rivs(p, [(985, 217)], 34.6, 2.0); return J('Shroud', [k for k in p if k])
def strap_(p, L, zt, Y, w, t, m, tiles=0, so=(0, 49.6, 49), xb=None, k=5):                        # leather belt round the body, croc tiles on top
    P, N = onb(L, zt, Y, so); a = P[0]; P = [np.array((a[0], -Y, -30.)), np.array((a[0], -Y, 40.)), np.array((a[0], -Y + 6, zt - 10))] + P; N = [(0, -1, 0), (0, -1, 0), (0, -.88, .46)] + N; Q, Nq = spn(P, N, k); p.append(rib3(Q, Nq, w, t, m, .5))
    if tiles:
        Q = dens3(Q, 2.2); Nq = [Nq[min(range(len(cr3(P, k))), key=lambda i, q=q: float(np.sum((np.array(cr3(P, k)[i]) - q) ** 2)))] for q in Q[::7]] ; g = random.Random(5)
        for i in range(0, len(Q) - 7, 7):
            n_ = np.array(Nq[i // 7]); T_ = _nv(Q[i + 6] - Q[i]); n_ = _nv(n_ - T_ * (n_ @ T_)); d = np.cross(T_, n_); sp = g.uniform(-.12, .12) * w
            for a_, b_ in ((-w * .45, sp - .5), (sp + .5, w * .45)): V = [Q[i + e] + d * f + n_ * h for h, z in ((t * .4, 0), (t + .9, .7)) for e, f in ((0, a_ + z), (6, a_ + z), (6, b_ - z), (0, b_ - z))]; p.append(mesh3(V, [(0, 1, 2, 3), (7, 6, 5, 4)] + [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j) for j in range(4)], m, .25))
def build_straps():                                                                           # crocodile belts, slotted buckle band, hose clamps, rear leather cross
    L_, C_, K, B, W_ = M['zlc'], M['zbs'], M['amk'], M['zrb'], M['zle']; p = []
    strap_(p, [(497, 191, 'r'), (535, 196, 'r'), (560, 212, 's'), (580, 250, 's'), (595, 300, 'w'), (601, 345, 'w'), (598, 380, 'w'), (582, 412, 'w')], 82, 46.4, 24, 2.2, L_, 1); strap_(p, [(528, 185, 'r'), (570, 190, 'r'), (592, 206, 's'), (612, 246, 's'), (623, 282, 'w'), (627, 302, 'w')], 84, 48.2, 22, 2.2, L_, 1); strap_(p, [(560, 181, 'r'), (600, 187, 'r'), (616, 200, 's')], 83, 46, 20, 2.0, L_, 1)
    for s in (1,):
        P, N = onb([(613, 214, 's'), (625, 224, 's'), (634, 246, 's'), (640, 270, 'w'), (642, 292, 'w')], 84, 47, (0, 49.6, 51)); Q, Nq = spn(P, N, 6); p.append(rib3(Q, Nq, 9.4, 1.2, C_, .3)); D_ = dens3(Q, 2.6)
        for i in range(3, len(D_) - 3): j = min(range(len(Q)), key=lambda e: float(np.sum((Q[e] - D_[i]) ** 2))); T_ = _nv(D_[i + 1] - D_[i - 1]); n_ = _nv(np.array(Nq[j]) - T_ * (np.array(Nq[j]) @ T_)); d = np.cross(T_, n_); p.append(mesh3([D_[i] + d * a + T_ * e + n_ * h for h in (1.0, 1.55) for a, e in ((-3.2, -.55), (3.2, -.55), (3.2, .55), (-3.2, .55))], [(0, 1, 2, 3), (7, 6, 5, 4)] + [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j) for j in range(4)], K))
        p += pl([(612, 220), (617, 218), (633, 219), (637, 225), (633, 233), (620, 235), (613, 229)], (0, 47, 57), SLP, 0, 6, M['zwt'], 1.6, (1,)); p += pl([(628, 291), (653, 290), (653, 294), (628, 295)], (0, 47, 0), WLL, 0, 5, C_, .8, (1,)); p += pl([(642, 282), (650, 285), (650, 306), (642, 303)], (0, 47, 0), WLL, 0, 7, C_, 1.4, (1,)); P, N = onb([(638, 304, 'w'), (642, 330, 'w'), (639, 356, 'w'), (634, 376, 'w')], 80, 46); Q, Nq = spn(P, N, 4); p.append(rib3(Q, Nq, 17, 2.4, L_, .5)); p.append(rib3(Q[2:-3], Nq[2:-3], 9, 3.4, M['zle'], .4))
    for s in (1, -1):                                                                          # two worm clamps over a leather pad on the jaw hinge
        pt = lambda u, v, h=0: (lambda c: (c[0], s * (c[1] + h), c[2]))(V3(u, v, 47)); xs = np.linspace(V3(235, 350, 47)[0], V3(287, 350, 47)[0], 13); bow = lambda x: 50.5 + 5.6 * math.sqrt(max(0, 1 - ((x - xs.mean()) / ((xs[0] - xs[-1]) / 2 + .8)) ** 2)); BZ = lambda z0, z1, g, m, b=.5: mesh3([(x, s * (bow(x) + g), z) for z in (z0, z1) for x in xs] + [(x, s * 44, z) for z in (z0, z1) for x in xs[::-1]], [tuple(list(range(13)) + list(range(26, 39))), tuple((list(range(13, 26)) + list(range(39, 52)))[::-1])] + [(i, i + 1, 14 + i, 13 + i) for i in range(12)] + [(26 + i, 27 + i, 40 + i, 39 + i) for i in range(12)] + [(0, 13, 51, 38), (12, 25, 39, 26)], m, b)
        z0 = V3(260, 402, 47)[2]; z1 = V3(260, 322, 47)[2]; p.append(BZ(z0, z1, 0, M['zle'], .8)); p.append(BZ(z1 - 3.4, z1, 1.2, B, .6)); p.append(BZ(z0, z0 + 3, 1.0, B, .6))
        for v in (344, 374):
            zc = V3(260, v, 47)[2]; p.append(BZ(zc - 6.2, zc + 6.2, 1.5, C_, .5)); xx = np.linspace(xs[1] , xs[-2], 13)
            for x in xx: y = bow(x) + 1.5; p.append(bevel(xprism([(s * (y - .6), zc - 4), (s * (y + .35), zc - 4), (s * (y + .35), zc + 4), (s * (y - .6), zc + 4)][::s], x - .62, x + .62, K), .05, 1, 24))
            c = pt(292, v - 5, 5); p.append(axl(c, (-.2, s * .1, 1), [(-6, 0), (-6, 4.2), (4, 4.2), (4.6, 5.4), (8, 5.4), (8.6, 4.4), (8, 3), (8, 0)], C_, 14)); p.append(axl(c, (-1, 0, 0), [(-8, 0), (-8, 3.4), (5, 3.4), (5.6, 4.6), (8, 4.4), (8, 0)], B, 12))
    # rear leather cross and thongs
    kn = np.array(rp(1085, 190, (0, 45, 0), WLL))
    for L, w in (([(1016, 116, 'r'), (1036, 122, 'r'), (1050, 140, 's'), (1066, 165, 'w'), (1080, 195, 'w'), (1088, 205, 'w')], 14), ([(1035, 114, 'r'), (1072, 118, 'r'), (1080, 135, 's'), (1086, 160, 'w'), (1088, 188, 'w')], 13)): strap_(p, L, 97, 45.6, w, 2.2, W_, 0, (0, 44, 62))
    fl = lambda L, w, Y=48.4: (lambda q: p.append(rib3(*spn([rp(u, v, (0, Y, 0), WLL) for u, v in L], [WLL] * len(L), 5), w, 2.2, W_, .5)))(0)
    fl([(1090, 192), (1112, 172), (1135, 150), (1160, 128)], 9); fl([(1088, 198), (1110, 206), (1135, 214), (1158, 218)], 12); fl([(1086, 196), (1076, 240), (1062, 300), (1044, 340), (1038, 352)], 14); fl([(1088, 200), (1094, 240), (1102, 285), (1108, 312), (1100, 326)], 14); p += rope(cr3([tuple(rp(u, v, (0, 50.4, 0), WLL)) for u, v in ((1118, 166), (1140, 146), (1162, 126))], 4), 2.4, fz=4)
    p.append(rib3(*spn([kn + np.array((9 * math.cos(a), 4.5, 11 * math.sin(a))) for a in [i * .7 for i in range(9)]], [WLL] * 9, 3), 7, 2.4, W_, .5)); p.append(axl(tuple(kn + np.array((0, 2, 0))), (0, 1, 0), [(0, 0), (0, 8), (4, 7.4), (6, 4), (6, 0)], W_, 14))
    p.append(rib3(*spn([rp(u, v, (0, 0, z), UPV) for u, v, z in ((748, 157, 87), (775, 155, 90), (812, 149.5, 92.4), (850, 141, 95), (872, 137, 97))], [UPV] * 5, 4), 26, 3.0, W_, .6)); return J('Straps', [k for k in p if k])
def build_rope():                                                                             # tarred cord: jaw loop, side pairs, body loops, seven knots
    p = []; R = 3.3; SO = (0, 50.5, 50)
    for d in (0, 1): wrp(p, [(154 + 9 * d, 259 - 3 * d, 'r'), (195 + 8 * d, 257 - d, 'r'), (226 + 7 * d, 266 + d, 'r'), (240 + 7 * d, 290 - 2 * d, 's'), (252 + 7 * d, 322, 'w')], 74, 49, 3.7, zb=-34)
    for d in (0, 1): p += rope(cr3([V3(276 + 8 * d, 396, 48), V3(283 + 8 * d, 430, 49), V3(287 + 8 * d, 470, 49), V3(284 + 8 * d, 498, 48), V3(274 + 6 * d, 512, 42), (V3(270, 512, 42)[0], 20, -45), (V3(270, 512, 42)[0], -20, -45), (-40 - 6 * d, -44, -40), (-40 - 6 * d, -48, 0), (-40 - 6 * d, -48, 40)], 4), 3.9, fz=6)
    for s in (1, -1):
        for L, r in (([(288, 331, 51), (345, 320, 50), (420, 309, 50), (500, 296, 50), (550, 287, 50)], R), ([(290, 340, 51), (345, 333, 50.4), (420, 321, 50.4), (500, 309, 50.4), (552, 303, 50)], R), ([(300, 452, 50), (350, 440, 50), (420, 416, 50), (490, 391, 50), (550, 366, 50)], R), ([(302, 462, 50), (352, 450, 50.4), (422, 427, 50.4), (492, 402, 50.4), (552, 378, 50)], R)): p += rope(cr3(px3(L, 50, s), 5), r, fz=5)
        kn2(p, 560, 291, 48, 15, 3.1, -.5, s); kn2(p, 559, 362, 47.5, 16, 3.1, -.75, s); kn2(p, 671, 238, 47, 13.5, 3.0, -.6, s); kn2(p, 671, 330, 47, 17, 3.2, .55, s, 4, 4); kn2(p, 934, 236, 42, 13, 2.8, -.3, s, 3, 3)
    for d in (0, 1):
        wrp(p, [(460 + 10 * d, 205 - 2 * d, 'r'), (515 + 9 * d, 208 - d, 'r'), (532 + 9 * d, 232, 's'), (544 + 9 * d, 262, 's'), (553 + 7 * d, 292, 'w'), (548 + 9 * d, 325, 'w'), (552 + 9 * d, 362, 'w'), (550 + 7 * d, 392, 'w'), (542 + 7 * d, 420, 'w')], 82, 49, 3.6, back=2, so=SO)
        wrp(p, [(590 + 9 * d, 183 - 2 * d, 'r'), (650 + 7 * d, 188 - d, 'r'), (661 + 8 * d, 206, 's'), (666 + 8 * d, 236, 'w'), (669 + 7 * d, 285, 'w'), (668 + 7 * d, 332, 'w'), (656 + 8 * d, 380, 'w'), (636 + 9 * d, 425, 'w'), (606 + 12 * d, 452, 'w')], 86, 48, 3.6, back=2, so=SO)
    p += rope(cr3(px3([(650, 257, 47), (640, 253, 48), (652, 247, 48), (668, 240, 48)], 47), 4), 3.4, fz=3)
    wrp(p, [(826, 134, 'r'), (858, 138, 'r'), (878, 152, 's'), (902, 188, 'w'), (922, 220, 'w'), (936, 240, 'w'), (948, 268, 'w'), (962, 296, 'w')], 96, 44.6, 3.5, so=(0, 43, 70)); wrp(p, [(934, 137, 'r'), (942, 150, 's'), (946, 180, 'w'), (938, 215, 'w'), (930, 240, 'w'), (934, 272, 'w')], 96, 45, 3.0, so=(0, 43, 70))
    for a, zz in ((0, 0), (32, 0), (44, 0)): wrp(p, [(957 + a * .95, 124 - a * .06, 'r'), (978 + a * 1.05, 128 - a * .02, 'r'), (984 + a * 1.1, 146, 's'), (986 + a * 1.12, 172 + a * .2, 'w'), (984 + a, 196, 'w')], 95, 45, 3.0, so=(0, 43, 70))
    p += rope(cr3(px3([(1012, 200, 44), (1022, 225, 46), (1018, 255, 47), (1013, 284, 47)], 45), 4), 3.6, fz=5); p += rope(cr3(px3([(1024, 205, 44), (1030, 222, 46), (1024, 250, 47), (1016, 282, 47)], 45), 4), 3.4, fz=5); return J('Rope', p)
def tag3(p, u, v, Y, L_, W_, tilt, th, m, lines, hs=4.0, big=None):                              # real dog tag: rolled rim, punched hole, raised words running down its length
    c = np.array(V3(u, v, Y), float); ex0 = np.array([-math.cos(th), math.sin(th), 0]); up = np.array([0, 0, 1.]); ex = ex0 * math.cos(tilt) + up * math.sin(tilt); ez = up * math.cos(tilt) - ex0 * math.sin(tilt); n = np.cross(ex, ez); n = n if n[1] > 0 else -n
    O_ = rx(-W_ / 2, -L_ / 2, W_ / 2, L_ / 2, W_ * .40, 5); q = lambda a, b_, h: c + ex * a + ez * b_ + n * h; k = len(O_); o = mesh3([q(a, b_, h) for h in (0, 1.2) for a, b_ in O_], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m); h_ = [(1.9 * math.cos(a), L_ / 2 - 4.4 + 1.9 * math.sin(a)) for a in [i * .6283 for i in range(10)]]; o = cut(o, mesh3([q(a, b_, h) for h in (-3, 4) for a, b_ in h_], [tuple(range(10))[::-1], tuple(range(10, 20))] + [(i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i) for i in range(10)], M['amk'])); p.append(bevel(o, .25, 1, 30))
    p.append(tubes([[q(a, b_, 1.0) for a, b_ in O_ + O_[:1]]], .95, m, 6)); nn = len(lines)
    for i, t in enumerate(lines): p.append(wt(t, q((nn / 2 - .5 - i) * -(-W_ * .74 / max(nn, 1)) if 0 else ((nn - 1) / 2 - i) * W_ * .74 / nn, -3.0, 1.35), -ez, ex, hs, M['zt2'], .3))
    if big: p.append(wt(big, q(-W_ * .20, 1, 1.35), -ez, ex, W_ * .34, M['zt2'], .3))
    return q(0, L_ / 2 - 4.4, .6), n
def chain(p, L, r=1.15, st=3.1):
    C = dens3(cr3([np.array(q, float) for q in L], 6), st); p.append(tubes([C], .5, M['ztg'], 5)); p.append(lumps(C, r * 1.22, M['zch'], 2, nu=6, nv=3))
def build_tags():                                                                             # six dog tags on ball chain, own names only
    p = []; q_ = lambda L, Y: [V3(*a[:2], a[2] if len(a) > 2 else Y) for a in L]; roof = lambda u, v, z: tuple(rp(u, v, (0, 0, z), UPV))
    B_, T_ = M['zbt'], M['ztg']
    a, _ = tag3(p, 616, 392, 53, 51, 29, .0, .10, B_, ['GATOR ONE', 'O NEG', 'NO 77'], 4.2); chain(p, q_([(602, 268, 51.5), (605, 300, 52), (610, 330, 52.6)], 52) + [tuple(a)]); chain(p, q_([(622, 306, 52), (620, 330, 53)], 52) + [tuple(a)])
    b, _ = tag3(p, 709, 248, 50, 50, 28, .22, .16, B_, ['MARSH RAT 21', 'SWAMP UNIT', 'NO 58'], 3.9); chain(p, [roof(620, 176, 89), roof(655, 180, 89.6)] + q_([(676, 188, 38), (685, 202, 46), (693, 212, 49)], 48) + [tuple(b)]); chain(p, [roof(640, 178, 89), roof(668, 181, 89)] + q_([(686, 196, 43), (697, 208, 48.6)], 48) + [tuple(b)])
    c, _ = tag3(p, 702, 372, 47, 49, 29, .02, .42, T_, ['MUD-DOGE'], 6.2, '76'); chain(p, q_([(697, 282, 49), (698, 305, 48), (700, 325, 48)], 48) + [tuple(c)]); chain(p, q_([(704, 288, 49), (703, 308, 49)], 48) + [tuple(c)])
    d, _ = tag3(p, 979, 203, 48, 47, 27, .22, .42, T_, ['MACHINO', 'TYPE O', 'NO 1974'], 3.8); chain(p, [roof(935, 135, 100)] + q_([(955, 146, 42), (966, 160, 46)], 45) + [tuple(d)])
    e, _ = tag3(p, 1020, 181, 48, 46, 27, .20, .46, T_, ['ARMOR WARS', 'CREW 12', 'LOUD', 'PROUD'], 3.4); chain(p, [roof(945, 125, 100), roof(985, 126, 99.6)] + q_([(1003, 136, 42), (1010, 146, 46)], 45) + [tuple(e)])
    f, _ = tag3(p, 996, 266, 49, 50, 30, -.08, .30, M['zbx'], ['KEEP AWAY', 'FROM', 'JAWS'], 4.6); chain(p, q_([(1012, 206, 47), (1010, 218, 48), (1003, 230, 49)], 48) + [tuple(f)]); return J('Tags', p)
def cap3(p, u, v, Y, R_, th, tilt, face, rim, band_, words):                                     # 21-flute crown cap with a printed own-brand face
    c = np.array(V3(u, v, Y), float); n = _nv((math.sin(th), math.cos(th), .06)); ex = _nv((-math.cos(th), math.sin(th), 0)); ez = _nv(np.cross(n, ex)); ez = ez if ez[2] > 0 else -ez; ex, ez = ex * math.cos(tilt) + ez * math.sin(tilt), ez * math.cos(tilt) - ex * math.sin(tilt); N_ = 42; A_ = [2 * math.pi * i / N_ for i in range(N_)]; q = lambda a, b_, h: c + ex * a + ez * b_ + n * h
    V = []; [V.extend(q((r + (w if i % 2 else -w)) * math.cos(a), (r + (w if i % 2 else -w)) * math.sin(a), h) for i, a in enumerate(A_)) for r, h, w in ((R_ * 1.1, 0, .7), (R_ * 1.06, 2.4, .65), (R_ * .99, 5.4, .3), (R_ * .91, 6.6, 0), (R_ * .84, 6.3, 0))]; p.append(mesh3(V, [(a * N_ + i, a * N_ + (i + 1) % N_, (a + 1) * N_ + (i + 1) % N_, (a + 1) * N_ + i) for a in range(4) for i in range(N_)] + [tuple(range(4 * N_, 5 * N_)), tuple(range(N_))[::-1]], M[rim]))
    def dk(P, h, m): k = len(P); p.append(mesh3([q(a, b_, g) for g in (h - .5, h) for a, b_ in P], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m))
    dk([(R_ * .85 * math.cos(a), R_ * .85 * math.sin(a)) for a in A_], 6.75, M[face])
    if band_: dk([(R_ * .82 * math.cos(a), R_ * .82 * math.sin(a)) for a in np.linspace(math.radians(208), math.radians(332), 20)], 6.95, M[band_])
    for t, b_, h, m in words: p.append(wt(t, q(0, b_ * R_, 7.05), ex, ez, h, M[m], .22, .92))
def build_caps():                                                                             # five bottle caps strung below the knot
    p = []; r = lambda L, Y: [V3(u, v, Y) for u, v in L]
    cap3(p, 680, 451, 46, 16.4, .16, .12, 'zc4', 'zbr', 'zc1', [('Mo-Po', .30, 6.4, 'zc3'), ('Glow', -.10, 6, 'zc1'), ('FIZZ', -.56, 3.6, 'zc4')]); cap3(p, 660, 456, 29, 15.6, .9, .1, 'zc4', 'zbr', None, [])
    cap3(p, 686, 511, 47, 16.4, .16, .16, 'zc1', 'zc5', None, [('Bayou', .30, 5.6, 'zc4'), ('Red', -.02, 5.4, 'zc4'), ('Cherry', -.38, 5.2, 'zc4')]); cap3(p, 662, 507, 33, 15.8, .4, .1, 'zc2', 'zbr', None, [('LIME', .1, 5, 'zc4')])
    cap3(p, 685, 562, 44, 15.8, .24, .14, 'zc6', 'zc5', 'zc5', [('Swamp', .30, 5.0, 'zc5'), ('Cola', -.06, 6, 'zc5'), ('OLD TAP', -.54, 3.0, 'zc4')])
    chain(p, r([(676, 352), (671, 385), (664, 412), (668, 424)], 45) + r([(674, 445), (672, 505), (676, 545)], 38)); chain(p, r([(678, 390), (673, 402), (678, 416), (680, 424)], 45)); return J('Caps', p)
PS_, PN_ = (0, 72, 55), (0, .733, .680)
def mirr(o):                                                                                  # true mirrored copy on the other flank
    a, b_ = Vector(at3(0, 0, 0)), Vector(at3(0, 1, 0)); n = (b_ - a).normalized(); q = o.copy(); q.data = o.data.copy(); bpy.context.collection.objects.link(q); w = o.matrix_world.copy(); wi = w.inverted()
    for v in q.data.vertices: c = w @ v.co; v.co = wi @ (c - n * (2 * (c - a).dot(n)))
    q.data.flip_normals(); return q
def build_drum():                                                                             # faceted rocket drum: green shell, recessed charcoal face, sloped shields, side handle, tail fins
    G, A, B, D, K, C_, H, Q_ = M['zgr'], M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zbs'], M['zgd'], M['zcl']; p = []
    hf = [(17, -169), (25, -176.6), (49, -175), (113, -101), (115, -91), (115, -28), (126, -20), (71, 45), (48, 45), (48, -31)]; O_ = hf + [(-y, z) for y, z in hf[::-1]]
    sc_ = lambda f, dz=0: [(y * f, (z + 60) * f - 60 + dz) for y, z in O_]; o = xprism(O_, -550, -398, H); o = bevel(tidy(o), 2.2, 1, 24)
    IN = [(0, -40), (94, -40), (94, -92), (40, -156), (0, -156)]; I2 = IN + [(-y, z) for y, z in IN[:0:-1]]; o = cut(o, xprism(I2, -405, -380, D)); p.append(o)
    PQ = [(0, -44), (88, -44), (88, -90), (36, -150), (0, -150)]; f = bevel(xprism(PQ + [(-y, z) for y, z in PQ[:0:-1]], -406, -401.4, Q_), 1.0, 1, 24); p.append(f)
    for y, z in ((26, -108), (-55, -101), (70, -62), (-78, -62), (0, -138)): p.append(axl((-401.6, y, z), (1, 0, 0), [(0, 5.4), (.9, 5.2), (.9, 4), (.2, 3.8)], M['zdk'], 20)); p.append(axl((-401.6, y, z), (1, 0, 0), [(0, 0), (0, 3.4), (.8, 3.2), (.8, 0)], C_, 16)); p.append(bevel(xprism(rg(y, z, 1.5, 6), -401, -400.6, K), .05, 1, 24))
    for s in (1, -1): p.append(bevel(xprism([(s * 58, -164), (s * 101, -113), (s * 99, -111), (s * 56, -161)][::s], -399, -397.2, A), .4, 1, 24))
    # sloped shields: thick rim, stepped plates, slots, hinge blocks
    n = PN_; rim = [(738, 238), (770, 232), (860, 352), (861, 380), (829, 396), (828, 362)]
    p += pl([(745, 238), (773, 233), (800, 268), (832, 312), (858, 350), (850, 372), (829, 362), (800, 318)], PS_, n, -9, 0, G, 1.4); p += pl([(776, 246), (800, 243), (882, 238), (897, 241), (938, 296), (936, 306), (858, 336), (842, 320), (820, 296)], PS_, n, -9, -2.4, G, 1.2)
    p += pl([(797, 254), (876, 240), (888, 256), (812, 280)], PS_, n, -4, .4, G, .8); p += pl([(814, 282), (900, 258), (927, 290), (846, 318)], PS_, n, -4, .8, G, .8); p += pl([(846, 320), (930, 294), (938, 300), (936, 312), (862, 338)], PS_, n, -5, 1.8, G, 1.4); p += pl([(890, 260), (906, 255), (920, 270), (900, 278)], PS_, n, 0, 4, Q_, .8); p += pl([(872, 250), (893, 244), (900, 254), (880, 259)], PS_, n, -3, 1.0, K, .3)
    for P in ([(752, 251), (764, 262), (770, 262), (784, 284), (784, 294), (790, 300), (776, 284), (762, 268)], [(778, 247), (792, 256), (798, 256), (812, 278), (810, 282), (816, 296), (800, 276), (784, 258)], [(884, 304), (926, 293), (928, 296), (888, 308)], [(842, 318), (853, 313), (854, 317), (844, 321)]): p += pl(P, PS_, n, -2, 1.9 if P[0][0] > 840 else .6, K, .2)
    p += pl([(735, 246), (742, 244), (828, 361), (829, 395), (802, 390), (770, 382), (733, 378)], (-392, 0, 0), (1, 0, 0), -8, 0, H, 1.0, (1,)); p += [mesh3([q * np.array([1, -1, 1]) for q in [rp(u, v, (x, 0, 0), (1, 0, 0)) for x in (-400, -392) for u, v in ((735, 246), (742, 244), (828, 361), (829, 395), (802, 390), (770, 382), (733, 378))]], [tuple(range(7))[::-1], tuple(range(7, 14))] + [(i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i) for i in range(7)], H, 1.0)]
    wl_ = [(x_, y_, z_) for x_, y_, z_ in [tuple(rp(u, v, (-391.6, 0, 0), (1, 0, 0))) for u, v in ((742, 244), (786, 303), (828, 361), (829, 393))]]; p.append(tb(wl_, 1.1, M['zwt'], 5)); p.append(tb([(x, -y, z) for x, y, z in wl_], 1.1, M['zwt'], 5))
    F_ = lambda P, h0, h1, m, b=.6: [p.append(mesh3([rp(u, v, (-392 + h, 0, 0), (1, 0, 0)) * np.array([1, s, 1]) for h in (h0, h1) for u, v in P], [tuple(range(len(P)))[::-1], tuple(range(len(P), 2 * len(P)))] + [(i, (i + 1) % len(P), len(P) + (i + 1) % len(P), len(P) + i) for i in range(len(P))], m, b)) for s in (1, -1)]
    F_([(724, 350), (780, 354), (800, 362), (806, 392), (724, 384)], -2, .8, K, .5); F_([(726, 360), (778, 366), (790, 372), (790, 388), (726, 380)], -1, 1.6, Q_, .8); c = rp(754, 311, (-392, 0, 0), (1, 0, 0)); [p.append(axl((-392, s * c[1], c[2]), (1, 0, 0), [(0, 0), (0, 5), (1.4, 4.6), (.6, 3), (.6, 0)], B, 18)) for s in (1, -1)]
    for L in ([(737, 326), (741, 312), (747, 330)], [(738, 322), (747, 319)], [(747, 330), (749, 314), (754, 324), (757, 312), (760, 332)], [(764, 316), (780, 332)], [(784, 311), (766, 320), (774, 328), (771, 341)]): p.append(tb([tuple(rp(u, v, (-391.4, 0, 0), (1, 0, 0))) for u, v in L], .75, M['zln'], 4))
    # box behind the shield
    for s in (1, -1): bx_ = bevel(tidy(prof_([(-436, -20), (-548, -14), (-556, -20), (-556, -52), (-436, -52)], s * 70, s * 117, G)), 2.6, 1, 24); p.append(bx_)
    p += pl([(886, 383), (928, 370), (928, 373), (890, 386)], (0, 117, 0), WLL, -1, .5, K, .1); p += pl([(866, 352), (946, 326), (950, 334), (868, 362)], (0, 117, 0), WLL, -1, 1.0, G, .5)
    # side handle (left flank only): block, stepped arm, leather grip, hook bracket
    i0 = len(p); q = lambda P, y0, y1, m, b=1.6: bevel(tidy(xprism(P, y0, y1, m)), b, 1, 24); bl = q([(8, -40), (123, -34), (123, -84), (112, -90), (8, -90)], -440, -385, G, 3.0); sl = xprism(rx(30, -70, 98, -58, 4), -389, -380, K); bl = cut(bl, sl); p.append(bevel(bl, .5, 1, 30)); p.append(bevel(xprism(rx(33, -68, 95, -60, 3), -391, -387.6, H), .4, 1, 24)); [p.append(q([(120.4, -38), (125, -40), (125, -84), (120.4, -86)], -438, -392, A, 1.2))]
    p.append(axl((-416, 124, -61), (0, 1, 0), [(0, 0), (0, 15), (1.8, 14.4), (2.2, 13), (1.4, 12.4), (1.4, 0)], G, 26))
    hz = lambda y0, y1, P, m, b=2: bevel(tidy(prof_(P, y0, y1, m)), b, 1, 24); pln = lambda Q, z0, z1, m, b=2.4: bevel(zp_(Q, z0, z1, m), b, 1, 24)
    AR = [(-430, 112), (-430, 156), (-438, 164), (-512, 164), (-512, 134), (-468, 134), (-456, 112)]; p.append(pln(AR, -92, -44, G, 3.0)); p.append(pln([(x, y + (.0 if y < 140 else .9)) for x, y in AR], -52, -49, A, .7)); p.append(pln([(x, y + (.0 if y < 140 else .9)) for x, y in AR], -88, -85, A, .7))
    for x0, x1, g in ((-508, -526, 0), (-526, -607, 2.4), (-607, -613, 1)): p.append(oct2(x0, x1, 149, -69, 14 + g, 22.5 + g, M['zle'] if g > 2 else B if g else G, 3.4 if g > 1 else 1.6))
    for i in range(10): x = -530 - 8 * i; p.append(ringr(x, 149, -69, 16.8, 25, 5, M['zle'], 1.6, 6 + 1.5 * math.sin(i * 2.1), .55))
    p.append(pln([(-604, 161), (-620, 160), (-645, 134), (-645, 22), (-622, 22), (-622, 122), (-604, 138)], -86, -52, H, 2.4)); p.append(pln([(-624, 152), (-641, 133), (-641, 40), (-626, 40), (-626, 126), (-618, 140)], -53, -50, A, .8)); p.append(pln([(-624, 60), (-624, 86), (-548, 86), (-548, 60)], -78, -58, D, 1.6))
    for d in (0, 1, 2): x = -496 - 6.6 * d; p += rope(cr3([(x, 149 + a, -70 + b_) for a, b_ in ((-17, 0), (-17, 24), (-11, 29.6), (0, 30), (12, 29.6), (18.6, 23), (18.6, 0), (18.6, -23), (11, -29.6), (-11, -29.6), (-17, -22), (-17, 0))], 3), 3.2, fz=5)
    p += [mirr(o) for o in p[i0:] if o]
    for s in (1, -1): RL = [(-536, -160), (-612, -160), (-612, -175)] + [(x, z) for k in range(4) for x, z in ((-600 + 18 * k, -175), (-600 + 18 * k, -170), (-593 + 18 * k, -170), (-593 + 18 * k, -175))] + [(-536, -175)]; p.append(bevel(tidy(prof_(RL, s * 26, s * 46, A)), .7, 1, 24))
    # tail: ribs, fins, rear plate with six rocket mouths
    p += [bevel(xprism(sc_(1.012), x - 5, x, A if i % 2 else G), .9, 1, 24) for i, x in enumerate((-428, -490, -546))]
    p += pl([(858, 472), (884, 466), (890, 472), (880, 488), (800, 545), (770, 574), (764, 570), (812, 520)], (0, 52, 0), WLL, -4, 0, C_, .7); p += pl([(870, 498), (900, 490), (902, 500), (806, 552), (788, 562), (782, 556), (830, 528)], (0, 44, 0), WLL, -5, 0, B, .8)
    p.append(bevel(xprism([(-44, -60), (44, -60), (86, -78), (86, -92), (40, -150), (-40, -150), (-86, -92), (-86, -78)], -556, -546, Q_), 1.4, 1, 24))
    for y, z in ((0, -92), (34, -86), (-34, -86), (17, -124), (-17, -124), (62, -86), (-62, -86)): p.append(axl((-556, y, z), (-1, 0, 0), [(0, 14), (3, 14), (3, 11), (-8, 10.6), (-8, 0)], C_, 24)); p.append(axl((-554, y, z), (-1, 0, 0), [(-8, 0), (-8, 9.6), (2, 9.6), (3, 6), (3, 0)], B, 20))
    return J('Drum', [k for k in p if k])
def oct2(x0, x1, yc, zc, a, b_, m, c=2): Q = rx(yc - a, zc - b_, yc + a, zc + b_, 6, 2); return bevel(xprism(Q, min(x0, x1), max(x0, x1), m), c * .5, 1, 24)
def ringr(x, yc, zc, a, b_, r, m, t, w, g): o = bevel(xprism(rx(yc - a, zc - b_, yc + a, zc + b_, 7, 3), x - w / 2, x + w / 2, m), g, 1, 24); return o
def build_forend():                                                                           # oak forend with black inlays and steel cap, hinge block for the front grip
    W_, X_, G, A, D, K, C_, B, H = M['zwo'], M['zw2'], M['zgr'], M['zrs'], M['zdk'], M['amk'], M['zbs'], M['zrb'], M['zgd']; p = []
    fb = [(330, 488), (345, 555), (470, 519), (519, 506), (524, 440), (470, 452)]; q = [V3(u, v, 36)[::2] for u, v in fb]; o = bevel(tidy(prof_(q, -36, 36, W_)), 3.2, 1, 24); p.append(o); T = tree(o)
    for L in ([(348, 500), (420, 482), (510, 466)], [(350, 515), (430, 494), (515, 478)], [(352, 528), (420, 512), (516, 490)], [(350, 541), (440, 520), (516, 498)], [(400, 500), (440, 487), (470, 480)]): ln(p, T, [tuple(a) for a in spl_(L, 4)], X_, .55, .12, 5)
    p += pl([(345, 480), (353, 478), (354, 502), (349, 505), (345, 502)], (0, 36, 0), WLL, -1, .5, K, .2); p += pl([(361, 530), (367, 524), (373, 528), (373, 546), (361, 549)], (0, 36, 0), WLL, -1, .5, K, .2); p += pl([(470, 466), (497, 460), (498, 465), (472, 471)], (0, 36, 0), WLL, -1, 1.6, C_, .6)
    p += pl([(505, 456), (510, 449), (529, 443), (531, 469), (512, 476), (505, 470)], (0, 36, 0), WLL, -1, 3, C_, 1.2); p += pl([(462, 452), (528, 434), (530, 470), (524, 500), (500, 507), (520, 480), (520, 445), (466, 460)], (0, 36, 0), WLL, -2, 1.0, B, .6)
    p.append(bevel(tidy(prof_([(-96, -30), (-236, -30), (-236, -42), (-96, -42)], -30, 30, D)), 1.4, 1, 24))
    # hinge
    p += pl([(533, 426), (532, 512), (537, 526), (547, 535), (557, 530), (562, 516), (563, 492), (578, 478), (590, 450), (584, 428)], (0, 24, 0), WLL, -5, 0, H, 1.2); p.append(bevel(tidy(prof_([(-236, -28), (-302, -28), (-300, -60), (-284, -84), (-266, -100), (-238, -104)], -19, 19, D)), 1.6, 1, 24)); c = V3(547, 513, 24); [p.append(axl((c[0], s * 23, c[2]), (0, s, 0), [(0, 0), (0, 10.6), (1.6, 10.2), (2, 8.6), (1.2, 8), (1.2, 0)], G, 28)) for s in (1, -1)]
    p.append(bevel(tidy(prof_([V3(u, v, 20)[::2] for u, v in ((500, 515), (521, 496), (533, 505), (534, 532), (512, 558), (506, 556))], -20, 20, G)), 1.6, 1, 24)); p.append(bevel(tidy(prof_([(-213, -84), (-230, -84), (-232, -114), (-226, -112), (-216, -102), (-213, -96)], -17, 17, D)), 1.4, 1, 24)); return J('Forend', [k for k in p if k])
GX = lambda z: -233.5 + .277 * (z + 112)
def build_grip():                                                                             # carved octagonal walnut grip with silver key-pattern inlay
    W_, X_, C_, D = M['zwg'], M['zw2'], M['zsv'], M['zdk']; p = []; hs = lambda z, g=0.: [(GX(z) + g, 17.6 + g * .4), (GX(z) - 15 + g * .3, 28 + g), (GX(z) - 44 - g, 28 + g), (GX(z) - 55 - g, 19 + g * .4)]
    def gl(zf, zr, m, g=0., b=1.6):
        V = [];
        for lv in (0, 1): zz = [zf[lv], zf[lv], zr[lv], zr[lv]]; h = [hs(z, g)[i] for i, z in enumerate(zz)]; V += [(x, y, z) for (x, y), z in zip(h, zz)] + [(x, -y, z) for (x, y), z in list(zip(h, zz))[::-1]]
        return mesh3(V, [tuple(range(8))[::-1], tuple(range(8, 16))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)], m, b)
    o = gl((-250, -110), (-226, -92), W_); p.append(bevel(o, .5, 1, 30)); T = tree(o); p.append(gl((-258, -250), (-234, -226), D, -1.6, 1.4)); p.append(gl((-112, -100), (-94, -88), D, -3, 1.0))
    N = [[(480, 568), (512, 574), (543, 556), (594, 738)], [(482, 580), (512, 586), (538, 570), (547, 602), (541, 612), (546, 624), (555, 627), (559, 636), (551, 640), (556, 656), (566, 664), (562, 674), (560, 684), (566, 698), (576, 696), (586, 728), (560, 748)], [(485, 590), (512, 594), (530, 584), (536, 602), (530, 612), (531, 624), (538, 636), (546, 638), (541, 648), (542, 660), (549, 668), (556, 674), (551, 684), (552, 698), (560, 708), (568, 710), (574, 724), (560, 734)], [(536, 742), (560, 748), (592, 736)], [(532, 728), (560, 734), (574, 724)], [(562, 534), (612, 710)], [(572, 540), (600, 640), (604, 650), (616, 690), (620, 684)], [(580, 565), (588, 600), (596, 602), (600, 616), (594, 622), (600, 642)]]
    for L in N: inl(p, T, L, 2.7, .75, C_, st=1.6, ym=17.0)
    inl(p, T, [(549, 541), (603, 737)], 4.2, .5, M['amk']); inl(p, T, [(545, 541), (598, 740)], .9, .6, M['zwo']); inl(p, T, [(554, 540), (608, 734)], .9, .6, M['zwo'])
    for i, (u, v) in enumerate(((500, 606), (507, 626), (513, 645), (518, 664), (523, 681), (529, 700), (535, 716))): h = 9 if i in (0, 6) else 7; inl(p, T, [(u - 1.5, v - h), (u + 2.5, v + h)], 8.4, .6, C_, (1,), st=3)
    return J('Grip', [k for k in p if k])
def build_rear():                                                                             # rear frame, ammo box, black battery, trigger housing and main grip
    G, A, B, D, K, C_, H, Q_ = M['zgr'], M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zbs'], M['zgd'], M['zcl']; p = []
    fr = [(20, -133), (38, -122), (46, -94), (47.6, 40), (40, 93), (28, 99)]; p.append(bevel(xprism(fr + [(-y, z) for y, z in fr[::-1]], -1040, -1026, G), 1.6, 1, 24)); fi = [(y * .985, z * .985) for y, z in fr]; p.append(bevel(xprism(fi + [(-y, z) for y, z in fi[::-1]], -1025.6, -1014, A), 1.0, 1, 24))
    p.append(bevel(tidy(prof_([(-812, 14), (-1020, 8), (-1020, -94), (-930, -88), (-822, -78), (-814, -70)], -40, 40, D)), 2.0, 1, 24)); W = (0, 43, 0)
    for P, h, m in (([(1043, 224), (1062, 218), (1062, 236), (1048, 246), (1048, 312), (1042, 322)], 1.4, G), ([(1050, 216), (1140, 200), (1140, 214), (1106, 232), (1064, 236)], .6, G), ([(1072, 250), (1096, 236), (1108, 232), (1108, 300), (1072, 316)], 1.0, G), ([(1100, 230), (1114, 226), (1116, 294), (1100, 302)], 1.8, M['zor']), ([(1112, 232), (1122, 226), (1123, 288), (1114, 292)], 3.0, A), ([(1124, 222), (1141, 218), (1138, 294), (1122, 298)], .8, G), ([(1044, 322), (1134, 294), (1134, 306), (1098, 328), (1060, 340), (1043, 346)], 1.8, G), ([(1048, 250), (1054, 246), (1056, 262), (1062, 270), (1056, 286), (1048, 290)], .9, K), ([(1066, 246), (1072, 244), (1070, 300), (1062, 310), (1058, 296), (1064, 280)], .7, K), ([(1124, 230), (1134, 226), (1134, 242), (1128, 246), (1124, 244)], 1.2, K), ([(1122, 272), (1130, 268), (1132, 284), (1122, 288)], 1.2, K), ([(1136, 236), (1142, 234), (1141, 256), (1136, 258)], 1.3, K), ([(1070, 314), (1086, 306), (1087, 309), (1072, 318)], 1.4, K)): p += pl(P, W, WLL, -3, h, m, .5)
    p += pl([(1145, 156), (1156, 152), (1156, 172), (1146, 176)], (0, 46, 0), WLL, -1, 1.6, M['zor'], .4); [p.append(axl((lambda c: (c[0], s * 46, c[2]))(V3(1117.6, v, 46)), (0, s, 0), [(0, 0), (0, 2.4), (.8, 2.2), (.3, 1.4), (.3, 0)], K, 12)) for s in (1, -1) for v in (242, 254, 265, 278)]
    # black box ahead of it
    p.append(bevel(tidy(prof_([(-752, -26), (-836, -40), (-846, -83), (-838, -88), (-768, -73), (-756, -60)], -31, 31, D)), 2.2, 1, 24)); p += pl([(988, 302), (1036, 306), (1035, 337), (1028, 344), (990, 336), (984, 328)], (0, 31, 0), WLL, -1, 1.8, Q_, .8); p.append(bevel(tidy(prof_([(-746, 6), (-826, 0), (-826, -44), (-752, -32)], -33, 33, D)), 1.8, 1, 24)); p += pl([(1004, 246), (1036, 238), (1036, 292), (1006, 296)], (0, 33, 0), WLL, -1, 1.6, B, .7)
    p += [bevel(tidy(prof_([(-868, -74), (-906, -80), (-906, -114), (-874, -110)], -34, 34, Q_)), 1.6, 1, 24), bevel(tidy(prof_([(-918, -80), (-962, -84), (-962, -122), (-918, -116)], -36, 36, D)), 1.4, 1, 24), bevel(tidy(prof_([(-906, -84), (-930, -86), (-930, -106), (-906, -102)], -28, 28, B)), 1.0, 1, 24)]; p += pl([(1103, 330), (1116, 325), (1116, 333), (1103, 338)], (0, 36, 0), WLL, -.6, .8, K, .2); p += pl([(1103, 343), (1116, 338), (1116, 347), (1103, 352)], (0, 36, 0), WLL, -.6, .8, K, .2)
    p.append(bevel(tidy(prof_([(-960, -90), (-1026, -90), (-1026, -126), (-996, -124), (-966, -112)], -38, 38, H)), 1.8, 1, 24))
    # trigger housing plates and the main grip, hidden behind the side handle in the photo
    p += pl([(944, 250), (966, 252), (1000, 244), (1002, 300), (992, 322), (978, 334), (962, 338), (960, 306), (946, 300)], (0, 36, 0), WLL, -4, 0, C_, .9); p += pl([(966, 288), (977, 286), (979, 302), (968, 304)], (0, 36, 0), WLL, 0, 4, M['zcl'], 1.0); p += pl([(962, 338), (972, 334), (977, 338), (976, 352), (970, 364), (962, 360)], (0, 36, 0), WLL, -3.4, .8, C_, 1.0); p += pl([(945, 312), (968, 300), (966, 320), (945, 326)], (0, 34, 0), WLL, -3, 0, D, .7)
    LE = M['zle']; pr = lambda L, h, m, b=1.6, g=1: bevel(tidy(prof_(L, -h, h, m)), b, g, 24)
    p.append(pr([(-566, 4), (-760, 4), (-760, -40), (-748, -60), (-566, -62)], 20, D)); p.append(pr([(-566, -30), (-640, -30), (-640, -56), (-566, -56)], 23, A, 1.2)); p.append(pr([(-646, -26), (-690, -26), (-690, -50), (-646, -46)], 25, Q_, 1.4))
    p.append(pr([(-696, -34), (-757, -34), (-756, -62), (-744, -80), (-742, -98), (-694, -98), (-690, -66)], 29, D, 3.0, 2)); [p.append(axl((-725, s * 29, -70), (0, s, 0), [(0, 0), (0, 12), (1.8, 11.4), (2.2, 9.8), (1.2, 9), (1.2, 0)], C_, 28)) for s in (1, -1)]; p.append(pr([(-694, -72), (-710, -72), (-712, -104), (-697, -104)], 22, A, 1.6))
    GD = [(-568, -58), (-574, -82), (-597, -121), (-682, -121), (-700, -101), (-700, -58)]; GI = [(-560, -40), (-576, -66), (-581, -82), (-601, -114.4), (-679, -114.4), (-693, -98), (-693, -40)]; o = cut(prof_(GD, -9, 9, D), prof_(GI, -20, 20, K)); p.append(bevel(tidy(o), 1.4, 1, 24))
    p.append(pr([(-692, -88), (-698, -108), (-742, -176), (-797, -152), (-764, -102), (-746, -84)], 17, M['zwg'], 6, 2))                                          # core
    ax = np.array([-.49, 0, -.872]); fr_ = np.array([.872, 0, -.49]); c0 = np.array([-729., 0, -100.])
    for d, tl, w, hd, hw in ((8, 7, 21, 28.5, 18.6), (22, -9, 20, 28.8, 19.4), (34, 10, 19, 28.6, 19.0), (45, -3, 21, 28.0, 19.8), (56, 11, 18, 27.6, 19.2), (66, -7, 21, 27.2, 20.0), (77, 2, 17, 26.6, 19.4)):
        P, N = [], []
        for k in range(33):
            a = 2 * math.pi * k / 32; ca, sa = math.cos(a), math.sin(a); f_ = lambda v, e: math.copysign(abs(v) ** e, v); jit = .35 * math.sin(3 * a + d)
            P.append(c0 + ax * (d + tl * ca) + fr_ * (hd + jit) * f_(ca, .62) + np.array([0, (hw + jit) * f_(sa, .62), 0])); N.append(_nv(fr_ * f_(ca, .9) / hd + np.array([0, f_(sa, .9) / hw, 0])))
        p.append(rib3(P, N, w, 2.2, LE if d % 2 else M['zlc'], .5))
    BQ = [(-739, -168), (-750, -178), (-766, -214), (-809, -186), (-800, -152)]; o = pr(BQ, 18, A, 1.8); C4 = (-781, -184)
    Q4 = [(-753, -180), (-767, -207), (-802, -185), (-796, -160)]; ce = np.array(C4, float)
    TR = [[tuple(ce + (np.array(q, float) - ce) * f) for q, f in ((Q4[i], .86), (Q4[(i + 1) % 4], .86))] for i in range(4)]
    for (a, b_) in TR:
        m_ = (np.array(a) + b_) / 2; sh = (m_ - ce) / np.linalg.norm(m_ - ce) * 4.6; e_ = (np.array(b_) - a); e_ = e_ / np.linalg.norm(e_) * 3.2; T3 = [tuple(ce + sh), tuple(np.array(a) + e_ + sh * .1), tuple(np.array(b_) - e_ + sh * .1)]
        for s in (1, -1): o = cut(o, prof_(T3, s * 9, s * 30, K))
    p.append(bevel(o, .4, 1, 30)); p.append(pr([tuple(ce + (np.array(q, float) - ce) * .84) for q in Q4], 9.6, K, .2))
    p.append(pr([(-744, -184), (-741, -200), (-737, -221), (-749, -226), (-756, -214), (-762, -200)], 8, C_, 1.6)); return J('Rear', [k for k in p if k])
def build_trigger(): return J('Trigger', [bevel(prof_([(-650, -56), (-684, -56), (-680, -72), (-672, -88), (-660, -101), (-654, -103), (-653, -99), (-660, -86), (-662, -74), (-658, -66)], -4.6, 4.6, M['zbs']), 1.4, 2, 30)])
def pipe(p, P, r, m, k=6, n=28): Q = cr3(P, k); p.append(tubes([Q], r, m, n)); return Q
def coll(p, c, d, r, m, w=9): p.append(axl(c, d, [(0, r - 3), (0, r + 2), (1.2, r + 3.4), (w - 1.2, r + 3.4), (w, r + 2), (w, r - 3)], m, 36))
def build_stock():                                                                            # plumbing stock: two elbows, tee, leather and wood wraps, clamp ring, cord
    I, J_, W_, L_, D, B = M['zpp'], M['zp2'], M['zwo'], M['zle'], M['zdk'], M['zrb']; p = []; R, xv, zt = 21.5, -1358., 62.
    arc = lambda cx, cz, r, a0, a1, n=9: [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 0, cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    p.append(tubes([[(-1034, 0, zt - 1), (-1130, 0, zt), (xv + 40, 0, zt)]], R, I, 32)); p.append(tubes([arc(xv + 30, zt - 30, 30, 90, 180)], R + .6, J_, 32)); p.append(tubes([[(xv, 0, 32), (xv, 0, -106)]], R, I, 32)); coll(p, (xv + 44, 0, zt), (-1, 0, 0), R, J_, 12); coll(p, (xv, 0, 34), (0, 0, -1), R, J_, 11); coll(p, (-1138, 0, zt), (-1, 0, 0), R + .5, I, 12); coll(p, (-1042, 0, zt), (-1, 0, 0), R + 4, D, 12); coll(p, (-1164, 0, zt), (-1, 0, 0), R, J_, 10)
    g = random.Random(9)
    for i in range(9): x = -1180 - 13 * i; p.append(axl((x, 0, zt), (-1, 0, -.05 + .1 * g.random()), [(0, R), (0, R + 2.4 + g.random()), (3, R + 4 + g.random()), (12, R + 3.6 + g.random()), (15.4, R + 2.2), (15.4, R)], L_, 30))
    p.append(tubes([[(-1196, 0, zt - 26), (-1216, 6, zt - 29), (-1240, 9, zt - 27), (-1262, 4, zt - 30)]], 2.0, L_, 6))
    lo = [(-1032, 0, -58), (-1090, 0, -65), (-1150, 0, -84), (-1196, 0, -112), (-1240, 0, -140), (-1290, 0, -153), (-1330, 0, -149), (xv + 4, 0, -128), (xv, 0, -96)]; pipe(p, lo[:4], 19, L_, 6, 28); pipe(p, lo[3:7], R - 1, I, 6, 32); pipe(p, lo[6:], R + 1, J_, 6, 32)
    coll(p, lo[3], (-1, 0, -.68), R - 2, J_, 9); coll(p, (-1318, 0, -151), (-1, 0, .1), R, D, 10); coll(p, (xv, 0, -82), (0, 0, -1), R + 1, I, 9); coll(p, (-1040, 0, -58.6), (-1, 0, -.1), 19, J_, 10); coll(p, (-1120, 0, -73), (-1, 0, -.35), 18, I, 6)
    r = 12.4; p.append(tubes([[(-1034, 0, 12), (xv + 104, 0, 14)]], r - 1, I, 24)); p.append(tubes([[(-1254, 0, 14), (-1254, 0, -146)]], r, I, 24)); [coll(p, c, d, r - 1, J_, w) for c, d, w in (((-1044, 0, 12), (-1, 0, 0), 14), ((-1120, 0, 12), (-1, 0, 0), 30), ((-1200, 0, 13), (-1, 0, 0), 34), ((-1254, 0, 6), (0, 0, -1), 26), ((-1254, 0, -96), (0, 0, -1), 22))]; p.append(axl((-1238, 0, 14), (-1, 0, 0), [(0, 0), (0, r + 3), (34, r + 3), (38, r), (38, 0)], J_, 28)); p.append(tubes([[(-1190, 0, 14), (-1190, 0, 44)]], 5.4, D, 12))
    o = tubes([[(xv, 0, -4), (xv, 0, -42), (xv, 0, -78)]], R + 3.4, M['zwg'], 14); p.append(o); p += [bevel(prof_([(xv - 20, -10), (xv - 28, -10), (xv - 28, -74), (xv - 20, -74)], s * 3, s * 12, M['zw2']), 1.2, 1, 24) for s in (1, -1)]
    p.append(bevel(tidy(prof_([(xv - 20, 14), (xv - 40, 18), (xv - 42, -50), (xv - 36, -72), (xv - 40, -126), (xv - 26, -130), (xv - 19, -60)], -13, 13, M['zw2'])), 2.4, 1, 24)); p.append(bevel(tidy(prof_([(xv + 6, -122), (xv - 26, -118), (xv - 34, -156), (xv - 20, -172), (xv + 16, -166)], -15, 15, M['zw2'])), 2.4, 1, 24))
    p.append(tb([(-1262, 13, 26), (-1300, 24, 0), (xv - 14, 24, -28), (xv - 40, 14, -48), (xv - 44, 0, -52)], 2.4, L_, 8)); p.append(tb([(-1262, -13, 26), (-1300, -24, 0), (xv - 14, -24, -28), (xv - 40, -14, -48), (xv - 44, 0, -52)], 2.4, L_, 8))
    return J('Stock', [k for k in p if k])
def build_sight():                                                                            # flip-up cracked glass: tall steel frame, leather corner wraps, wire cradle, hinge
    global GLW, GLB_, GPN
    G, A, B, D, K, C_, L_ = M['zgr'], M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zbs'], M['zle']; p = []; x = -636.; w, z0, z1 = 22.5, 108., 187.; c = M['cya']; yo = lambda a, g, f: [(-w + g, z0 + g), (w - g, z0 + g), (w - g, z1 - f), (w * .62 - g * .7, z1 - g), (-w * .62 + g * .7, z1 - g), (-w + g, z1 - f)]
    O_, I_ = yo(0, 0, 17), yo(0, 6.4, 19.5); p.append(bevel(tidy(cut(xprism(O_, x - 6, x + 6, D), xprism(I_, x - 9, x + 9, K))), 1.2, 1, 24)); O2, I2 = yo(0, 2, 17.6), yo(0, 5, 19); p.append(bevel(tidy(cut(xprism(O2, x - 7.2, x + 7.2, G), xprism(I2, x - 9, x + 9, K))), .7, 1, 24)); O3 = yo(0, 6.2, 19.4); I3 = yo(0, 7.4, 20.2); GLW.append(cut(xprism(O3, x + 2.4, x + 3.2, c), xprism(I3, x, x + 6, c)))
    GPN.append(xprism(yo(0, 6, 19.4), x - .4, x + .4, M['lens']))
    for z in (112, 122, 134, 150, 162): 
        for s in (1, -1): GLW.append(bevel(xprism([(s * (w - 7), z - .5), (s * (w - 11.4), z - .5), (s * (w - 11.4), z + .5), (s * (w - 7), z + .5)][::-s], x + 1.6, x + 2.4, c), .05, 1, 24))
    ck = [[(6, 140), (1, 134), (-3, 127), (-9, 116)], [(6, 140), (10, 131), (15, 124)], [(6, 140), (4, 152), (7, 166)], [(6, 140), (-4, 143), (-13, 142)], [(1, 134), (4, 126), (2, 116)], [(6, 140), (13, 144), (16, 150)], [(-3, 127), (-10, 129), (-15, 126)]]; p += [tb([(x + .9, y, z) for y, z in L], .22, M['zwt'], 4) for L in ck]
    GLB_ += [axl((x - .8, 0, 142), (-1, 0, 0), [(0, 0), (0, .7), (.5, .7), (.5, 0)], M['red'], 14), tb([(x - 1, 6 * math.cos(a), 142 + 6 * math.sin(a)) for a in [2 * math.pi * i / 28 for i in range(29)]], .22, M['red'], 4)] + [tb([(x - 1, 6 * a, 142 + 6 * b_), (x - 1, 8.6 * a, 142 + 8.6 * b_)], .22, M['red'], 4) for a, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    for s in (1, -1):
        p.append(bevel(tidy(xprism([(s * 14, 104), (s * 25, 104), (s * 25, 131), (s * 16, 131), (s * 16, 113), (s * 14, 113)][::s], x - 10, x + 9, L_)), 1.4, 1, 24)); [p.append(axl((x + 8.6, s * 21.4, z), (1, 0, 0), [(0, 0), (0, 2), (1, 1.8), (.5, 1), (.5, 0)], C_, 12)) for z in (110, 124)]; p.append(tb([(x + 4, s * 27, 128), (x + 4, s * 26.6, 112), (x + 4, s * 24, 101.4), (x + 4, s * 14, 98.4), (x + 4, 0, 98)], 2.6, D, 8)); p.append(tb([(x - 3, s * 27, 126), (x - 3, s * 26.6, 111), (x - 3, s * 24, 100.4), (x - 3, s * 14, 97.4), (x - 3, 0, 97)], 2.4, D, 8))
    p.append(axl((x - 6, -20, 99), (0, 1, 0), [(0, 0), (0, 6), (2, 7), (38, 7), (40, 6), (40, 0)], B, 18)); p.append(bevel(tidy(prof_([(-574, 90), (-660, 90), (-660, 97), (-652, 99.6), (-582, 101.6), (-574, 97)], -21, 21, C_)), 1.4, 1, 24)); [p.append(axl((-592, y, 101), (0, 0, 1), [(0, 0), (0, 3), (.8, 2.6), (.3, 1.6), (.3, 0)], K, 14)) for y in (-10, 10)]
    p.append(bevel(tidy(prof_([(-644, 92), (-684, 92), (-688, 98), (-688, 108), (-680, 111.6), (-670, 111), (-667, 104), (-652, 102)], 6, 25, L_)), 1.6, 1, 24)); p.append(bevel(tidy(prof_([(-640, 90), (-712, 88), (-712, 95), (-640, 99)], -24, 24, B)), 1.2, 1, 24)); p.append(axl((-668, 24, 100), (0, 1, 0), [(0, 0), (0, 5), (2, 4.6), (2, 0)], C_, 16)); o_ = J('Sight', [k for k in p if k]); keep = {o_.name, *(q.name for q in GLW + GLB_ + GPN if q), 'Muzzle', 'Body', 'Shroud', 'Straps', 'Rope', 'Tags', 'Caps', 'Drum', 'Forend', 'Grip', 'Rear', 'Trigger', 'Stock'}
    for q in [q for q in bpy.data.objects if q.type == 'MESH' and q.name not in keep]: print('LEFTOVER', q.name, len(q.data.polygons), [round(v, 1) for v in q.dimensions]); bpy.data.objects.remove(q)
    return o_
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bdi_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('zgr', '#69754f', '#596543', {'metal': 0.62, 'rough': 0.3, 'wear': '#c4bcae', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgd', '#454f33', '#38412a', {'metal': 0.6, 'rough': 0.32, 'wear': '#968a78', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgx', '#46513a', '#3b4530', {'metal': 0.5, 'rough': 0.4, 'edge': 0, 'scratch': 0.2, 'dirt': 0.4}), ('zrs', '#5c4c40', '#4d3f35', {'metal': 0.8, 'rough': 0.32, 'wear': '#b8aca0', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zrb', '#4c3328', '#3e2a20', {'metal': 0.66, 'rough': 0.38, 'wear': '#96806e', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zdk', '#312b27', '#26211e', {'metal': 0.72, 'rough': 0.36, 'wear': '#7c7066', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.4}), ('zbs', '#85827f', '#74716e', {'metal': 0.9, 'rough': 0.28, 'wear': '#cccac6', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zbn', '#5f5d5f', '#504e50', {'metal': 0.85, 'rough': 0.3, 'wear': '#b4aca4', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zcl', '#35373c', '#2b2d31', {'metal': 0.7, 'rough': 0.34, 'wear': '#7c7e84', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.4}), ('zwt', '#9a9691', '#85817c', {'metal': 0.85, 'rough': 0.34, 'wear': '#e0deda', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3}), ('zor', '#a86c2c', '#925c24', {'metal': 0.4, 'rough': 0.42, 'wear': '#d8a468', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.6}), ('zln', '#e2dac0', '#cfc7ac', {'metal': 0.1, 'rough': 0.5, 'edge': 0.3, 'scratch': 0.5, 'dirt': 0.4}), ('zrp', '#3b3627', '#302c1f', {'metal': 0, 'rough': 0.82, 'wear': '#7c745e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.5}), ('zr2', '#2b271b', '#221f15', {'metal': 0, 'rough': 0.85, 'wear': '#6a624e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.6}), ('zlc', '#70503a', '#5e4330', {'metal': 0.1, 'rough': 0.42, 'wear': '#bc8a62', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('zle', '#604632', '#503a29', {'metal': 0.1, 'rough': 0.42, 'wear': '#aa7450', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.5}), ('zco', '#8a5638', '#74482e', {'metal': 0.85, 'rough': 0.3, 'wear': '#c89470', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.4}), ('zwo', '#6d543b', '#594431', {'metal': 0, 'rough': 0.44, 'wear': '#c09468', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zw2', '#4e3422', '#3f2a1b', {'metal': 0, 'rough': 0.46, 'wear': '#84603f', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('zwg', '#574230', '#473626', {'metal': 0, 'rough': 0.4, 'wear': '#b88c5c', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zsv', '#a3a29b', '#918f88', {'metal': 0.9, 'rough': 0.28, 'wear': '#c8c7c0', 'edge': 0.2, 'scratch': 0.4, 'dirt': 0.4}), ('zbt', '#97895a', '#84774c', {'metal': 0.92, 'rough': 0.24, 'wear': '#ecdc98', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbx', '#7c6248', '#6a533c', {'metal': 0.8, 'rough': 0.34, 'wear': '#c0a88a', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbr', '#9a8454', '#847046', {'metal': 0.92, 'rough': 0.26, 'wear': '#e6d298', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.5}), ('zch', '#8c7f6c', '#786d5c', {'metal': 0.95, 'rough': 0.22, 'wear': '#d8cbb4', 'edge': 0, 'scratch': 0.2, 'dirt': 0.3}), ('ztg', '#a4a4a2', '#929290', {'metal': 0.95, 'rough': 0.22, 'wear': '#e4e4e0', 'edge': 0.7, 'scratch': 0.7, 'dirt': 0.3}), ('zt2', '#4e4a42', '#423e37', {'metal': 0.8, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.2, 'dirt': 0.3}), ('zpp', '#6c6b6c', '#5c5b5c', {'metal': 0.92, 'rough': 0.26, 'wear': '#cfd0d2', 'edge': 0.6, 'scratch': 0.6, 'dirt': 0.4}), ('zp2', '#5f5450', '#504642', {'metal': 0.88, 'rough': 0.3, 'wear': '#bcb2ac', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('zc1', '#b0282e', '#982228', {'metal': 0.45, 'rough': 0.26, 'wear': '#d8a8a4', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.2}), ('zc5', '#74242a', '#621e24', {'metal': 0.7, 'rough': 0.28, 'wear': '#a4525a', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.3}), ('zc2', '#3c7a3a', '#326830', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.2}), ('zc3', '#28327c', '#222a6a', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.1}), ('zc4', '#dfd2ac', '#ccc09a', {'metal': 0.3, 'rough': 0.32, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('zc6', '#b8a476', '#a49066', {'metal': 0.35, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('amk', '#0c0b0b', '#080808', {'metal': 0.3, 'rough': 0.5, 'wear': '#2a2a2a', 'edge': 0.2, 'scratch': 0.05}), ('ams', '#9c968c', '#888278', {'metal': 0.92, 'rough': 0.26, 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.3}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102700 + i, **k)
    paints(); energy('red', '#8aff50', 1.0); GLB_.clear()
    energy('cya', '#ff7a20', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('bdi_frs_gls', '#2c4a58', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Muzzle', build_muzzle), ('Body', build_body), ('Shroud', build_shroud), ('Straps', build_straps), ('Rope', build_rope), ('Tags', build_tags), ('Caps', build_caps), ('Drum', build_drum), ('Forend', build_forend), ('Grip', build_grip), ('Rear', build_rear), ('Trigger', build_trigger), ('Stock', build_stock), ('Sight', build_sight)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN), ('GlassTubes', GTB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('GRIP', -746, -128); print('TRIG', -667, -80); print('FORE', -262, -170); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'BOOMDILE', {}, {k_: v_ for k_, v_ in {'Trigger': at3(-668, 0, -58), 'Drum': at3(-490, 0, -60)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
