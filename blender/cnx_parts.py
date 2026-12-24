# CANNONBLASTER pump shotgun (game id cnb, build id cnx). Traced through its solved photo camera, on Legendary Grade/Cannonblaster.jpg. Maker words and marks are our own.
# Moving: Trigger, Pump. Glow: GlowCyan, Glow2 (hot cores); GlassTubes (chamber glass).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'cnx_vp.py'\""))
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
def paints():
    vc = [(0, '#08030e'), (.3, '#10041a'), (.45, '#1a0628'), (.53, '#200a30'), (.62, '#301248'), (.72, '#4c2668'), (.84, '#765490'), (.93, '#866ca6'), (1, '#2c1844')]
    irid('zvi', vc, nz=.035, sc=4); irid('zvh', vc, nz=.03, sc=4); fade('zvh', -70, -420, 1.35, .32)
    irid('zvl', [(0, '#080a1c'), (.2, '#0a1230'), (.27, '#0c1434'), (.33, '#1c0a30'), (.4, '#2a0a2c'), (.48, '#240a30'), (.55, '#1e0c34'), (.7, '#281638'), (1, '#33223e')], nz=.12, sc=6)
    irid('zpe', [(0, '#7a6a84'), (.25, '#a08ea8'), (.42, '#b8a2bc'), (.52, '#b8b0b0'), (.62, '#bcc6c0'), (.74, '#d0b8d4'), (.88, '#dcd6dc'), (1, '#bcb6c8')], nz=.03, sc=9)
    twill('zcf', 2.3, .3, 2.6)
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

n0 = Vector((0, 36., 17.5)).normalized(); c0 = Vector((0, 32.2, 3.6))
def onsl(u, v): r = CAM.ray(u, v); A = np.array([CAM.X, CAM.Y * n0.z * -1 + CAM.Z * n0.y, -r]).T; q = np.linalg.solve(A, -(CAM.T + CAM.Y * c0.y + CAM.Z * c0.z)); return float(q[0]), float(q[1])       # px -> (x, height along the slope)
def sp(x, t, h, s=1): return (x, s * (c0.y - n0.z * t + n0.y * h), c0.z + n0.y * t + n0.z * h)
def hclip(P, k, lim, sg):                                                                                   # keep the part of an outline with sg * coord k below sg * lim
    o = []
    for a, b in zip(P, P[1:] + P[:1]):
        ia, ib = sg * a[k] <= sg * lim, sg * b[k] <= sg * lim
        if ia: o.append(a)
        if ia != ib: f = (lim - a[k]) / (b[k] - a[k]); o.append(tuple(p + (q - p) * f for p, q in zip(a, b)))
    return o
TLO, THI = -17.4, 17.4
def onslope(P, h0, h1, m, b=.7):                                                                           # plate standing on the long housing slope, both flanks
    Q = hclip(hclip([onsl(*q) for q in P], 1, TLO, -1), 1, THI, 1); out = []
    for s in (1, -1): N_ = len(Q); V_ = [sp(*q, h0, s) for q in Q] + [sp(*q, h1, s) for q in Q]; o = mesh_('os', V_, [tuple(range(N_)), tuple(range(N_, 2 * N_))] + [(i, (i + 1) % N_, N_ + (i + 1) % N_, N_ + i) for i in range(N_)], m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); out.append(bevel(tidy(o), b, 2, 24))
    return out
def onskirt(P, y0, y1, m, b=.7): Q = hclip(hclip(mx(P, 42.6), 1, -15.4, 1), 1, -28.4, -1); return [bevel(tidy(yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), m)), b, 2, 24) for s in (1, -1)]
HS = [(16.5, 20.6), (23.5, 19.6), (41, -12.4), (42, -15), (42, -29), (34, -29), (30, -25), (10, 2), (10, 12)]     # housing wall, near half: rail seat, long slope, flat skirt
def mirp(P): return P + [(-y, z) for y, z in P[::-1]]
def build_housing():                                                                                      # sloped upper shroud: gold rail, slanted nose, four lit windows, rear hump, sight posts
    global GLW, GLB_
    I, G, K, B, TG = M['zvh'], M['zau'], M['zbk'], M['zsi'], M['ztg']; p = []
    o = xprism(mirp([(16.5, 20.6), (23.5, 19.6), (41, -12.4), (42, -15), (42, -29), (22, -29)]), -664, 0, I)
    o = cut(o, zpr([(9, -60), (9, -23.4), (-5, -23.4), (-29, -43), (-29, -60)], -60, 60, I), zpr([(9, 60), (9, 23.4), (-5, 23.4), (-29, 43), (-29, 60)], -60, 60, I))
    o = cut(o, yp([(30, 60), (-2, 60), (-2, -60), (30, -60)], -30, 30, I)); o = cut(o, yp([(-478, -80), (-478, -20.5), (-690, -20.5), (-690, -80)], -70, 70, K)); o = cut(o, yp([(-590, 60), (-590, 28), (-712, 1), (-712, 60)], -70, 70, I))
    o = cut(o, xprism([(-30, -18), (30, -18), (30, -40), (-30, -40)], -700, 20, K)); o = cut(o, *[zpr([(-638, s * 60), (-638, s * 42), (-666, s * 13), (-690, s * 13), (-690, s * 60)], -40, 60, I) for s in (1, -1)]); T0 = tree(o)
    # pod shoulder: the skirt steps up over the side pod
    pod = [(250, 372), (250, 341), (309, 338), (315, 326), (323, 321), (458, 313.5), (480, 326), (512, 346), (512, 372)]; o = cut(o, *[yp(mx(pod, 42), min(s * 33, s * 60), max(s * 33, s * 60), I) for s in (1, -1)])
    W4 = [[(279, 261.5), (358, 258.2), (367, 261), (377, 290), (373, 296), (291, 300), (284, 297), (276, 268)], [(397, 257), (477, 253.4), (485, 256.5), (493, 285), (490, 290), (411, 294.6), (404, 291.6), (394, 263)], [(508, 253), (580, 250), (588, 253), (596, 280.6), (592, 285.6), (523, 290.4), (516, 287), (505.6, 259)], [(612, 249), (679, 246.6), (686, 249.6), (694.6, 275.6), (691, 281), (626, 285), (620, 282), (609.4, 255)]]
    def frus(P0, P1, h0, h1, m, s):
        N_ = len(P0); V_ = [sp(*q, h0, s) for q in P0] + [sp(*q, h1, s) for q in P1]; F = [tuple(range(N_)), tuple(range(N_, 2 * N_))] + [(i, (i + 1) % N_, N_ + (i + 1) % N_, N_ + i) for i in range(N_)]
        q = mesh_('fr', V_, F, m); b = bmesh.new(); b.from_mesh(q.data); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(q.data); b.free(); return q
    CUT = []; WN = []
    for i, P in enumerate(W4):
        Q = rcq([onsl(*q) for q in P], 2.2, 4) if 0 else [onsl(*q) for q in spr(P)]; cx, ct = sum(a for a, _ in Q) / len(Q), sum(b for _, b in Q) / len(Q); x0, x1 = max(a for a, _ in Q), min(a for a, _ in Q); t0, t1 = min(b for _, b in Q), max(b for _, b in Q)
        for s in (1, -1): o = cut(o, frus([(cx + (a - cx) * .9, ct + (b - ct) * .82) for a, b in Q], [(cx + (a - cx) * 1.0, ct + (b - ct) * 1.0) for a, b in Q], -11.6 - .07 * i, .11 + .03 * i, TG, s), frus([(cx + (a - cx) * .999, ct + (b - ct) * .998) for a, b in Q], [(cx + (a - cx) * 1.03, ct + (b - ct) * 1.03) for a, b in Q], -.63 - .05 * i, 7.3, TG, s))
        for s in (1, -1):
            p.append(tubes([[sp(a, b, .15, s) for a, b in Q + Q[:1]]], 1.0, M['zgo'], 8))
            L_ = x0 - x1; a = sp(x0 - 2.5, ct + 3.4, -8.6, s); b_ = sp(x0 - L_ * (.66 - .05 * i), ct + 3.4, -8.6, s); GLW.append(caps_(a, b_, 5.0, M['cya'])); GLB_.append(caps_(tuple(np.array(a) + np.array(sp(-2, 1.6, 2.6, s)) - np.array(sp(0, 0, 0, s))), tuple(np.array(b_) + np.array(sp(3, 1.6, 2.6, s)) - np.array(sp(0, 0, 0, s))), 2.7, M['red']))
            k_ = sp(x1 + L_ * .17, t0 + 6, -10.6, s); [GLW.append(tubes([[k_, q]], .42, M['cya'], 5)) for q in (sp(x1 + L_ * .28, t1 - 4, -10.2, s), sp(x1 + L_ * .10, t1 - 3, -10.2, s), sp(x1 + 4, t0 + 3, -10.4, s), sp(x0 - 6, t0 + 5.6, -10.9, s))]
    T = tree(o); p.append(rnd(o, .8))
    # gold rail with stepped rear and its shadow line
    R_ = [(0, 20), (0, 24.8), (-1, 25.6), (-459, 25.6), (-484, 28.6), (-590, 28.6), (-612, 23.6), (-612, 18), (-486, 18), (-470, 20)]; r = yp(R_, -16.2, 16.2, G); p.append(rnd(r, 1.0)); p.append(bev(yp([(-1.4, 25), (-1.4, 26), (-456, 26), (-456, 25)], -12.6, 12.6, G), .4)); p += flat2([(-486, 18), (-486, 27.8), (-588, 27.8), (-604, 21), (-604, 18)], 15.8, 18.4, G, .8); p.append(bev(yp([(-474, 25.4), (-487, 29.1), (-560, 29.1), (-560, 25.4)], -10, 10, G), .5))
    p.append(bev(xprism([(-17.6, 19.4), (17.6, 19.4), (17.6, 21), (-17.6, 21)], -470, -1, K), .3))
    # rear roof
    rf = hull3([(x, s * y, z) for s in (1, -1) for x, y, z in ((-556, 14, 27), (-556, 19, 21), (-592, 13.6, 27), (-596, 21, 20), (-713, 12, .4), (-713, 17, -4), (-650, 21, 6), (-556, 22, 14), (-713, 12, -12))], I); p.append(rnd(rf, 1.0)); zs = lambda x: 22.5 + (x + 616) * .2266; sp_ = lambda xa, xb, w, up, m, r: p.append(rnd(hull3([(x, s * y, zs(x) + d) for s in (1, -1) for x in (xa, xb) for y, d in ((w, up - .8), (w - .8, up), (w, -2.5))], m), r))
    sp_(-616, -680, 10, 1.5, M['zvi'], .5); p.append(tubes([[(x, y, zs(x) + 1.5) for x, y in ((-618, 8.6), (-678, 8.6), (-678, -8.6), (-618, -8.6), (-618, 8.6))]], .7, G, 6))
    for i in range(6): sp_(-624 - i * 9, -628 - i * 9, 5.6, 2.3, G, .3)
    # sight posts, splayed and engraved
    for s in (1, -1):
        a = [V(954.6, 198, 18)[0], V(963.5, 198, 18)[0]]; b = [V(966, 230, 23.6)[0] - 2, V(975.4, 230, 23.6)[0] - 3]; P_ = [(a[0], 17.6, 43), (a[1], 17.6, 43), (a[0], 14, 43), (a[1], 14, 43), (b[0] + 8, 24.4, 14), (b[1] + 6, 24.4, 14), (b[0] + 8, 17, 16), (b[1] + 6, 17, 16)]; h = rnd(hull3([(x, s * y, z) for x, y, z in P_], G), .7); p.append(h)
        for i in range(5):
            t = (i + .7) / 5.6; c = [(a[0] + a[1]) / 2 * (1 - t) + (b[0] + b[1] + 14) / 2 * t, s * (17.9 + 6.6 * t), 43 - 29 * t]; p.append(tubes([[(c[0] + 2.2 * math.cos(q), c[1] + s * .1 + s * .5 * -math.sin(q) * .9, c[2] + 2.2 * math.sin(q)) for q in [2 * math.pi * j / 12 for j in range(13)]]], .36, M['zbr'], 5))
    # front block with the round emitter
    bk = xprism([(-18, 20.4), (19, 20.4), (22.4, 16), (22.4, -20), (21.6, -30), (13, -30), (13, -25.4), (-13, -25.4), (-13, -30), (-21, -30), (-21.4, -20), (-21.4, 16)], -9, 0, M['zbz']); p.append(rnd(bk, 1.1)); p.append(bev(xprism([(-16, 20.4), (16, 20.4), (16, 26), (-16, 26)], -3, .5, G), .5))
    p.append(rl(lx(0, 0, [(-2, 0), (-2, 15.6), (1.6, 15.6), (2.6, 14.6), (2.6, 13.4), (1.8, 12.6), (1.6, 6.6), (.6, 6), (.6, 0)], M['zgy'], 56))); GLW.append(lx(0, 0, [(0, 0), (0, 5.6), (1.0, 5.6), (1.3, 5), (1.3, 0)], M['cya'], 36)); GLB_.append(lx(0, 0, [(0, 0), (0, 3), (1.7, 3), (1.7, 0)], M['red'], 28)); p.append(ringx(2.6, 14, .4, B, 56))
    for y, z in ((18.6, 14), (18.6, -18.6), (-17.6, 14), (-17.6, -18.6)): p.append(rl(axl((-.4, y, z), (1, 0, 0), [(0, 0), (0, 2), (1, 1.8), (.7, .8), (.7, 0)], B, 14)))
    # gold edges: nose frame, skirt, pod step
    for s in (1, -1):
        A_, B_, C_, D_ = (-4.6, 23.6, 19.4), (-26.6, 41, -12.4), (-28.4, 42.2, -29), (-4.6, 23.6, -29); [p.append(tubes([dens3([(x, s * y, z) for x, y, z in L], 8)], 1.5, G, 6)) for L in ([A_, B_, C_, D_, A_],)]
    gd(p, T, [(252, 338.4), (307, 336), (312, 326), (322, 319.6), (458, 312.4), (467, 317.4), (481, 324)], 1.1)
    gd(p, T, [(198, 251), (500, 243)], .3, .15) if 0 else None
    pt(p, T, [(702, 238.6), (713, 247.4), (793, 244), (796, 235.6)], .42, 'zau'); P_ = [(707, 239.4), (715, 245.4), (791, 242.4), (793, 236.6)]; p += [bev(q, .3) for q in fp(T0, P_, -.4, .5, M['zvl'])]
    pt(p, T0, [(704, 296.6), (838, 290.8)], .5, 'zvi'); [p.append(None)]
    x, z = q2(259, 328, 42); p += [rl(axl((x, s * 41, z), (0, s, 0), [(0, 0), (0, 4.4), (1.7, 4.4), (2.2, 3.9), (2.2, 0)], M['zgy'], 30)) for s in (1, -1)]
    # text strip and two gold medallions
    for u in (844, 860): x, z = q2(u, 298.6, 42); p += flat2([(x + 5.8, z + 6), (x - 5.8, z + 6), (x - 5.8, z - 6), (x + 5.8, z - 6)], 40, 43, G, .5); p += [rl(axl((x, s * 42.8, z), (0, s, 0), [(0, 0), (0, 4.6), (.6, 4.6), (.9, 4), (.5, 3.4), (.5, 1.6), (1, 1.2), (1, 0)], B, 26)) for s in (1, -1)]
    xa, z = q2(762, 300.4, 42); xb = q2(827, 299, 42)[0]; wside(p, 'CB-206-77 0412', xa, xb, z, 42.1, 4.6, 'zwt')
    return J('Housing', [k for k in p if k])
def spr(P): return rcm(P, 3.2)
def caps_(a, b, r, m):                                                                                     # light rod with rounded ends
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a); pf = [(r * (1 - math.cos(math.pi / 2 * i / 5)), r * math.sin(math.pi / 2 * i / 5)) for i in range(6)]; return axl(tuple(a), tuple(d), pf + [(L - x, y) for x, y in pf[::-1]], m, 20)

LW = [(42, -26), (41.4, -89), (40.4, -92), (24.6, -130), (10, -161)]                                       # lower wall, near half: flat flank, then a keel that leans in
def build_body():                                                                                         # flank panels, pearl chevrons, engraved plate, keel and forked jaw
    global GLW, GLB_
    I, L_, G, K, B, PE = M['zvi'], M['zvl'], M['zau'], M['zbk'], M['zsi'], M['zpe']; p = []; low = xprism(mirp(LW), -488, 12, L_)
    J_ = [(-5.6, -96), (6.6, -161), (-23, -161), (-51, -129.4), (-214, -129.4), (-222, -110), (-228, -93), (-420, -93), (-431, -99), (-434, -130), (-482, -130), (-482, -26), (-226, -26), (-30, -26), (-30, -88)]
    o = cut(low, yp(J_, -60, 60, L_), op='INTERSECT')
    # forked jaw trough
    o = cut(o, hull3([(12, s * 28.6, -96) for s in (1, -1)] + [(12, s * 28.6, -40) for s in (1, -1)] + [(12, s * 10.6, -113) for s in (1, -1)] + [(-50, s * 31, -82) for s in (1, -1)] + [(-50, s * 31, -40) for s in (1, -1)] + [(-50, s * 13, -92) for s in (1, -1)], K))
    # nose chamber, open between housing and jaw
    o = cut(o, yp([(20, -20), (-44, -20), (-44, -84), (-29, -88.4), (20, -100)], -28, 28, K)); o = cut(o, *[zpr([(20, s * 60), (20, s * 12), (-35, s * 12), (-35, s * 19), (-47, s * 34), (-47, s * 60)], -86.6, -10, K) for s in (1, -1)])
    # side pod pocket with sloped walls
    out = [(232, 341), (309, 338), (315, 326), (323, 321), (458, 313.5), (480, 326), (512, 346), (514, 351), (513.6, 399), (508, 405.4), (481, 419.4), (330, 435.4), (254, 441.6), (232, 444)]; inn = [(236, 352), (318, 343), (322, 338), (328, 336), (455, 330), (470, 338), (489, 353), (490, 357), (489.6, 392), (485, 396), (468, 405), (330, 418), (270, 424), (236, 428)]
    for s in (1, -1): A_ = mx(out, 42); Bq = mx(inn, 31); N_ = len(A_); q = mesh_('pc', [(x, s * 42.6, z) for x, z in A_] + [(x, s * 30.6, z) for x, z in Bq] + [(x, s * 60, z) for x, z in A_], [tuple(range(N_, 2 * N_)), tuple(range(2 * N_, 3 * N_))] + [(i, (i + 1) % N_, N_ + (i + 1) % N_, N_ + i) for i in range(N_)] + [(i, (i + 1) % N_, 2 * N_ + (i + 1) % N_, 2 * N_ + i) for i in range(N_)], I); b = bmesh.new(); b.from_mesh(q.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(q.data); b.free(); o = cut(o, q)
    # chamber cavity stays open behind the engraved plate
    T = tree(o); p.append(rnd(o, .9))
    p.append(bev(xprism(mirp([(30.4, -27), (30.4, -86), (20, -90)]), -478, -48, I), 1.0))
    # nose chamber: gold uprights, lit side panes, dark throat
    for s in (1, -1):
        p.append(bev(hull3([(x, s * y, z) for x, y, z in [(-34.2, 18.6, z) for z in (-26, -84)] + [(-34.6, 20.4, z) for z in (-26, -84)] + [(-48, 18.6, z) for z in (-26, -84)] + [(-48, 20.4, z) for z in (-26, -84)]], G), .7))
        pn = [(-36.4, 19.8), (-46.8, 32.6)]; GLW.append(mesh_('pn', [(pn[0][0], s * pn[0][1], -32), (pn[1][0], s * pn[1][1], -40), (pn[1][0], s * pn[1][1], -68), (pn[0][0], s * pn[0][1], -66), (pn[0][0] - 2, s * (pn[0][1] - 1), -32), (pn[1][0] - 2, s * (pn[1][1] - 1), -40), (pn[1][0] - 2, s * (pn[1][1] - 1), -68), (pn[0][0] - 2, s * (pn[0][1] - 1), -66)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M['cya']))
        p.append(tubes([[(-36, s * 20.4, -31.4), (-46.6, s * 33.4, -39.6), (-46.6, s * 33.4, -76), (-36, s * 20.4, -72)]], .9, L_, 6)); p.append(bev(hull3([(x, s * y, z) for x, y, z in ((-36, 20, -67), (-47, 33.4, -69), (-36, 20, -84), (-47, 33.4, -84), (-52, 20, -67), (-52, 20, -84))], M['zbz']), .6))
        p += [bev(yp(rcm(mx([(271.4, 376), (283.6, 375), (283.6, 405.6), (272, 407)], 35), 1), min(s * 30, s * 35.6), max(s * 30, s * 35.6), K), .5)]; p.append(tubes([[(x, s * 35.6, z) for x, z in mx([(271.4, 376), (283.6, 375), (283.6, 405.6), (272, 407), (271.4, 376)], 35)]], .7, I, 6))
        for z in (-34, -44, -70): p.append(bev(bx(-36.4, -44, 17.6, z - 3, z + 3, K, .4), .2)) if s > 0 else None
    p.append(bev(xprism([(-18.8, -28), (18.8, -28), (18.8, -86), (-18.8, -86)], -60, -38.4, K), .6))
    # pressed steel pod plate with five lit louvres
    sec = [(33.4, -34), (36, -34), (40, -42), (40, -76.5), (42.6, -80), (42.6, -90), (33.4, -90)]; O_ = [(317.6, 337), (447, 329.4), (452.4, 333), (452.4, 421), (320, 435), (314.6, 428), (311.8, 414), (311, 352)]; gy = M['zgp']
    for s in (1, -1):
        q = cut(xprism([(s * y, z) for y, z in sec], -330, -40, gy), yp(mx(O_, 40), -60, 60, gy), op='INTERSECT'); C = []
        for i in range(5): du = 20.4 * i; dv = -1.55 * i; Q = mx([(343.6 + du, 365.6 + dv), (357.6 + du, 367.6 + dv * 1.06), (358 + du, 405 + dv), (345 + du, 409.6 + dv)], 40); C.append(yp(rcm(Q, 1), min(s * 30, s * 60), max(s * 30, s * 60), gy)); cx = sum(a for a, _ in Q) / 4; cz = sum(b for _, b in Q) / 4; GLW.append(bev(yp([(a, b) for a, b in Q], min(s * 34.2, s * 36), max(s * 34.2, s * 36), M['cya']), .2)); GLB_.append(yp([(cx + (a - cx) * .55 - 1, cz + (b - cz) * .7 + 2) for a, b in Q], min(s * 36, s * 36.5), max(s * 36, s * 36.5), M['red'])); p.append(tubes([[(a, s * 40.15, b) for a, b in Q + Q[:1]]], .5, B, 5))
        for j in range(19): a = j * 2.4; r_ = .98 * math.sqrt(j + .3); x, z = q2(328.6, 407.6, 40); C.append(axl((x + r_ * 1.02 * math.cos(a), s * 37, z + r_ * 1.02 * math.sin(a)), (0, s, 0), [(0, 0), (0, .55), (9, .55), (9, 0)], K, 7))
        q = cut(q, *C); p.append(rnd(q, .6))
        for i in range(12): x, z = q2(445.4, 366 + i * 3.8, 40); p.append(bev(yp([(x + 1.5, z + .5), (x - 1.5, z + .5), (x - 1.5, z - .3), (x + 1.5, z - .3)], min(s * 39.6, s * 40.35), max(s * 39.6, s * 40.35), gy), .12))
    for u, v, Y in ((324, 346, 38), (443, 339.6, 38), (325.6, 428, 42.6), (443.6, 417.4, 42.6)): scrw(p, u, v, Y, 1.7)
    # gold borders of pod and panels
    gdc(p, T, [(310, 338.6), (315, 327), (323, 321.6), (458, 314.4), (481, 326.6), (513, 346.4), (514.6, 351), (514.2, 399.6), (508.6, 406), (481.6, 420), (330, 436), (254, 442.4)][3:4] + [(481, 326.6), (513, 346.4), (514.6, 351), (514.2, 399.6), (508.6, 406), (481.6, 420)], 1.0) if 0 else gd(p, T, [(470, 320.4), (513, 346.4), (514.8, 351), (514.4, 399.6), (508.6, 406.4), (482, 420.6), (330, 436.8), (254, 443)], 1.1)
    gd(p, T, [(490, 331), (569, 326.4)], .8); gd(p, T, [(497, 419.6), (572, 412.4)], .9)
    # keel edges
    for s in (1, -1):
        ed = lambda L, r=1.3: p.append(tubes([dens3([(x, s * y, z) for x, y, z in L], 9)], r, G, 6))
        ed([(-29, 41.6, -88.6), (-5.4, 39.6, -95.4), (6.2, 11, -159.6), (-22.6, 11, -160), (-50.6, 24.8, -129), (-212, 24.8, -129), (-221, 33, -110), (-227.6, 40.6, -93)])
        ed([(-5.4, 39.4, -95.6), (-5, 28.8, -96.4), (-2.6, 11, -112.6), (-2.6, 0, -112.8)], 1.1); ed([(6.2, 11, -159.6), (6.6, 0, -160)], 1.1); ed([(-431, 38.4, -98), (-434, 25, -129.4), (-481.4, 25, -129.4), (-481.4, 33, -110), (-481.4, 41, -90)], 1.2)
    p += [bev(q, .5) for q in fp(T, [(168, 480), (200, 470), (172, 556)], -.2, .4, M['zbz'])] if 0 else []; p.append(bev(hull3([(-1.6 + .19 * -(z + 112) , y, z) for y, z in ((-27, -101), (27, -101), (-11, -115), (11, -115), (-9.6, -156), (9.6, -156))], M['zbz']), .4)) if 0 else None
    jf = [(38.4, -97), (27.6, -97.8), (11, -114), (-11, -114), (-27.6, -97.8), (-38.4, -97), (-10, -159.4), (10, -159.4)]; jx = lambda z, e: -5.6 + (-96 - z) * .1877 + e; N_ = 8; q = mesh_('jf', [(jx(z, e), y, z) for e in (-.6, .35) for y, z in jf], [tuple(range(8)), tuple(range(8, 16))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)], M['zbz']); bm = bmesh.new(); bm.from_mesh(q.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(q.data); bm.free(); p.append(q)
    # own maker crest and serial block
    c = (536.6, 361); crest2(p, T, c, 13.5, 19)
    for i, (t, h) in enumerate((('==============', 0), ('==============', 0))): v = 383.6 + i * 4.6; pt(p, T, [(523.4, v + .5), (551.4, v - 1)], .46, 'zwt')
    for i, t in enumerate(('CANNON WORKS', 'VIOLET SERIES', 'RANGE 0412')): v = 393.4 + i * 5; a = q2(523.4, v, 42); b = q2(551.4 - i * 2, v - 1.6, 42); wside(p, t, a[0], b[0], (a[1] + b[1]) / 2, 41.75, 2.5, 'zwt')
    # pearl chevrons: housing slope, skirt band, upper and lower flank pads
    GH = tree(xprism(mirp([(16.5, 20.6), (23.5, 19.6), (41, -12.4), (42, -15), (42, -29), (22, -29)]), -664, -2, K, )); [bpy.data.objects.remove(q) for q in [q for q in bpy.data.objects if q.name.startswith('zzz')]]
    [bpy.data.objects.remove(q) for q in []]
    p += onslope([(496, 243.4), (567, 240.6), (571, 249.6), (505, 252.6)], -1, 1.2, PE, .6) + onslope([(541, 290.6), (591, 288.2), (598.6, 279.6), (620, 304), (553, 309)], -1, 1.6, PE) + onskirt([(551, 300), (612, 296), (638, 321), (571, 327)], 40, 43.6, PE)
    p += onslope([(578.6, 240), (633.6, 238), (639, 246), (610.6, 247.6), (607.4, 253), (618.6, 283), (624, 287.6), (681, 284), (694, 301), (634, 306), (591.6, 250)], -1, 1.4, PE, .6) + onskirt([(628, 296), (684, 292), (706, 318), (645, 322)], 40, 43.6, PE)
    for L in ([(495, 246), (505, 254)], [(539.6, 291.4), (569.6, 325)], [(569.6, 243), (574, 249)], [(577, 242), (582, 249)], [(601, 270), (641, 320)], [(596.6, 274), (636.6, 321)], [(636, 241), (640, 246.4)], [(682, 284.6), (706, 316)]): gd(p, GH, L, .75, .3)
    U1 = [(575.6, 327.6), (635, 322.6), (659.4, 360), (602, 364.6)]; U2 = [(645, 321.6), (704.6, 317.8), (727.4, 354.6), (671.4, 359)]; L1 = [(603, 373), (658.4, 368.8), (621.6, 423.6), (561, 429.6)]; L2 = [(673, 367.6), (727, 363.4), (690.4, 416.6), (632.4, 421.6)]
    for P in (U1, U2, L1, L2):
        for s in (1, -1): c_ = (sum(a for a, _ in P) / 4, sum(b for _, b in P) / 4); q = yp(mx([(c_[0] + (a - c_[0]) * .965, c_[1] + (b - c_[1]) * .95) for a, b in P], 43), min(s * 38, s * 45), max(s * 38, s * 45), PE); p.append(bevel(tidy(q), 2.4, 3, 24)); p.append(tubes([dens3([(x, s * 42.5, z) for x, z in mx(P + P[:1], 42.5)], 10)], 1.25, G, 6))
    # engraved plate
    EP = [(709.6, 313), (861, 304.6), (862.6, 384.6), (703, 397.6), (733.4, 354)]
    for s in (1, -1): p.append(bev(yp(mx(EP, 43), min(s * 38, s * 43.4), max(s * 38, s * 43.4), M['zen']), .7))
    TE = tree(yp(mx(EP, 43), -43.4, 43.4, K)); hoop3(p, EP, 43.2, 1.5, G); IN = [(719, 322), (854, 312.4), (855.4, 379), (717, 391.6), (741.6, 354)]; hoop3(p, IN, 43.5, .55, G)
    SL = [(769.6, 324.4), (824, 319.6), (767.6, 381.6), (823, 376.4)]
    for i, (u, v) in enumerate(SL):
        k = -1 if i < 2 else 1; O_ = [(u + 6.6 * math.cos(t) - k * 0 + .30 * -k * 11 * math.sin(t) * -1, v + 11 * math.sin(t)) for t in [2 * math.pi * j / 20 for j in range(20)]]; O_ = [(u + 6.0 * math.cos(t) + (3.6 if i < 2 else -3.6) * math.sin(t), v + 10.6 * math.sin(t)) for t in [2 * math.pi * j / 32 for j in range(32)]]; hoop3(p, O_, 43.6, 1.05, G); x, z = q2(u, v, 43.4)
        for s in (1, -1): Q = mx([(u + (a - u) * .8, v + (b - v) * .84) for a, b in O_], 43.4); p.append(yp(Q, min(s * 43, s * 43.65), max(s * 43, s * 43.65), K)); Q = mx([(u + (a - u) * .52 - .6, v + (b - v) * .62 + (1 if i < 2 else -1)) for a, b in O_], 43.4); p.append(bevel(tidy(yp(Q, min(s * 43, s * 45.2), max(s * 43, s * 45.2), B)), .9, 2, 24))
    BG = [((756, 341), 14.5, -1.2, 1), ((756, 369), 14.5, 1.2, -1), ((800, 336.6), 16, -1.9, -1), ((798, 366), 15.5, 1.9, 1), ((840, 331), 11, -2.2, 1), ((840.6, 361.6), 11, 2.2, -1)]
    for c, r, a0, d in BG: pt(p, TE, spir(c, r, a0, 1.75, d, 40, .1), .4); pt(p, TE, spir(c, r * .8, a0 + .25 * d, 1.5, d, 30, .14), .26); leafs(p, TE, c, r, a0, 1.75, d, .22, 9)
    for L in ([(741, 354), (760, 355.4), (778, 352), (800, 351.6), (822, 347), (853, 346)], [(778, 352), (786, 338), (781, 325)], [(778, 352), (785, 366), (780, 382)], [(822, 347), (834, 340), (836, 322), (850, 316)], [(822, 347), (832, 354), (836, 372), (852, 376)]): ptc(p, TE, L, .34)
    filler(p, TE, IN, 6.6, .2, [(*c, r * 1.02) for c, r, _, _ in BG] + [(u, v, 12.4) for u, v in SL], 4); [pt(p, TE, spir(c, 1.3, 0, 1, 1, 6, 1), .4) for c in ((748, 354.6), (778, 352), (822, 347), (848, 346.6), (788, 379.6), (735, 383), (737, 327))]
    # gold ledge under the plate, slotted rod bay
    for s in (1, -1):
        Q = mx([(701, 401.6), (867, 386.6), (868.6, 392.4), (697, 409.6)], 42); p.append(bev(yp(Q, min(s * 38, s * 43.6), max(s * 38, s * 43.6), G), .8)); p.append(tubes([dens3([(x, s * 41.4, z) for x, z in mx([(697, 413), (784, 405.6), (791.6, 409), (793, 449)][:3], 41.4)], 6) + [(-431, s * 38.6, -98)]], 1.1, G, 6))
    # guide rails for the pump
    p.append(bev(xprism([(-22, -90), (22, -90), (22, -108), (-22, -108)], -432, -222, M['zsi']), .8)); p.append(bev(xprism([(-28, -103), (28, -103), (30, -106), (30, -109), (28, -111.6), (-28, -111.6), (-30, -109), (-30, -106)], -434, -222, M['zsi']), .5)); p.append(bev(xprism([(-23, -111), (23, -111), (20, -122), (-20, -122)], -433, -222, M['zgy']), .8))
    for s in (1, -1): p.append(bev(yp([(-346, -93), (-430, -93), (-430, -102), (-346, -102)], min(s * 20, s * 25.6), max(s * 20, s * 25.6), M['zsi']), .5))
    a, b = q2(713, 411.6, 25.6), q2(750, 408.4, 25.6); wside(p, 'CB ACTION', a[0], b[0], a[1] + .4, 25.65, 4.2, 'zbk'); wside(p, 'RAIL 12', a[0] - 1, b[0] + 8, a[1] - 4.4, 25.65, 3, 'zbk')
    return J('Body', [k for k in p if k])
def crest2(p, T, c, w, h):                                                                                 # own mark: horned cannon mouth between swept wings
    P = lambda a, b: (c[0] + a * w, c[1] - b * h - a * w * .06)
    for s_ in (1, -1):
        for L in ([(.1, 1), (.16, .55), (.3, .5), (.34, .95)], [(.2, .3), (.62, .42), (1, .5), (.86, .22), (.26, .1)], [(.3, .22), (.78, .32)], [(.3, .02), (.7, .06), (.62, -.12), (.26, -.12)], [(.12, -.2), (.3, -.5), (.12, -.62)], [(.95, -.34), (.4, -.34), (.4, -.5), (.95, -.5), (.95, -.34)]): pt(p, T, [P(a * s_, b) for a, b in L], .44, 'zwt')
    pt(p, T, [P(.3 * math.cos(t), .1 + .3 * math.sin(t)) for t in [2 * math.pi * i / 14 for i in range(15)]], .5, 'zwt'); pt(p, T, [P(.12 * math.cos(t), .1 + .12 * math.sin(t)) for t in [2 * math.pi * i / 8 for i in range(9)]], .5, 'zwt'); pt(p, T, [P(-.3, -.74), P(.3, -.74)], .5, 'zwt')

def build_shells():                                                                                       # three brass shells racked through the flank, engraved heads, gold tabs, charging bar, faceted gem
    G, BR, K, I = M['zau'], M['zbr'], M['zbk'], M['zvi']; p = []
    for i, (u, v) in enumerate(((939.6, 268), (976.6, 265.6), (1012.6, 264.6))):
        x, _, z = V(u, v, 57)
        for s in (1, -1):
            p.append(rl(axl((x, s * 14, z), (0, s, 0), [(0, 0), (0, 14.8), (28, 14.8), (36, 14.8), (36.6, 14), (37.8, 14), (38.4, 15), (39, 16.2), (42.2, 16.2), (43, 15.4), (43, 14.6), (42.4, 14.2), (42.4, 5.4), (43, 5), (43, 3.4), (41.8, 3), (41.8, 0)], BR, 48))); p.append(rl(axl((x, s * 55, z), (0, s, 0), [(0, 0), (0, 2), (1.6, 1.8), (1.6, 0)], M['zsi'], 18)))
            C = lambda r, a, h=.05: (x + r * math.cos(a), s * (56.4 + h), z + r * math.sin(a))
            for r, w in ((13.2, .3), (7.6, .3), (6.4, .22)): p.append(tubes([[C(r, 2 * math.pi * j / 32) for j in range(33)]], w, G, 5))
            for j in range(12): a = 2 * math.pi * j / 12; p.append(tubes([[C(10.4 + 1.7 * math.cos(q), a + 1.7 * math.sin(q) / 10.4) for q in [2 * math.pi * k / 8 * 1.1 for k in range(9)]]], .24, G, 4)); p.append(tubes([[C(12.4, a + .26), C(11, a + .26)]], .3, G, 4))
            for r0 in range(5):                                                                            # chased pattern on the case wall
                for j in range(20): a = 2 * math.pi * (j + .5 * (r0 % 2)) / 20; y = 43 + r0 * 1.5; p.append(tubes([[(x + 14.9 * math.cos(a + d), s * (y + e), z + 14.9 * math.sin(a + d)) for d, e in ((-.07, 0), (0, 1.1), (.07, 0))]], .22, G, 4)) if math.sin(a) > -.75 else None
            Q = mx([(u + 3.4, v + 12), (u + 10.6, v + 9.6), (u + 18.6, v + 19), (u + 17.6, v + 25), (u + 13, v + 25.4)], 50); p.append(bev(yp(Q, min(s * 40, s * 52), max(s * 40, s * 52), G), .8)); p.append(rl(axl((x, s * 24, z), (0, s, 0), [(0, 0), (0, 16.6), (17.4, 16.6), (18, 16), (18, 0)], K, 40)))
    # charging bar
    for s in (1, -1):
        A_ = [(-448, 4.4), (-520, 6.6), (-520, -8.6), (-455, -9.6)]; p.append(rnd(hull3([(x, s * y, z) for x, y, z in ((-449, 57, 2.6), (-456, 57, -9.4), (-522, 57, 4.4), (-522, 57, -9), (-440, 36, 4), (-447, 36, -8), (-522, 36, 4.4), (-522, 36, -9))], G), .9))
        Q = [(-460.6, 1.4), (-518, 3), (-518, -5.6), (-463.6, -6.6)]; p.append(yp(Q, min(s * 56, s * 57.2), max(s * 56, s * 57.2), M['zbz'])); p.append(tubes([[(a, s * 57.2, b) for a, b in Q + Q[:1]]], .5, G, 5))
        for i in range(-3, 22):
            for d in (1, -1):
                L = []
                for k in range(9): x = -461 - i * 3 - k * 1.05; z = (-6.2 + k * 1.05 if d > 0 else 2.2 - k * 1.05); L.append((x, z))
                L = [(x, z) for x, z in L if -517.6 < x < -462 - (1.4 - z) * .3 and -6.3 + (x + 463) * -.011 < z < 1.6 - (x + 460) * .027]
                if len(L) > 2: p.append(tubes([[(x, s * 57.35, z) for x, z in L]], .3, BR, 4))
        p.append(rnd(hull3([(x, s * y, z) for x, y, z in (V(819, 250, 42), V(886.6, 247.6, 42), V(866, 232, 25), V(858, 232.6, 25), V(828, 259, 40.6), V(879, 258, 40.6), (-450, 12, 0), (-500, 12, 0), (-462, 12, 18), (-486, 12, 18))], I), .7))
        p.append(rnd(hull3([(x, s * y, z) for x in (-508, -636) for y, z in ((16, 16), (31, 12), (39.6, 7), (39.6, -19.6), (16, -19.6))], M['zvh']), 1.2)); p.append(bev(yp([(-512, 5), (-618, 5), (-618, -17), (-512, -17)], min(s * 39, s * 40.4), max(s * 39, s * 40.4), K), .4))
    return J('Shells', [k for k in p if k])

def build_chamber():                                                                                      # see-through plasma chamber: brass cup, silver yoke, coil ring, labelled sleeve
    global GLW, GLB_, GTB
    G, BR, K, B, GY = M['zau'], M['zbr'], M['zbk'], M['zsi'], M['zgy']; p = []; z = -48.6; q = lambda L, m, n=56: p.append(lx(0, z, L, m, n))
    q([(-484, 0), (-484, 24), (-486, 26.6), (-489, 26.6), (-490, 25), (-500, 24.4), (-501, 25.6), (-503, 25.6), (-504, 24), (-522, 23.2), (-523, 24.4), (-526, 24.4), (-527, 22), (-527, 0)], BR); q([(-527, 0), (-527, 9), (-600, 9), (-600, 0)], K, 32)
    GLW.append(lx(0, z, [(-526, 0), (-526, 11), (-530, 12.4), (-600, 12.4), (-604, 11), (-604, 0)], M['cya'], 44)); GLB_.append(lx(0, z, [(-529, 0), (-529, 12.7), (-536, 12.7), (-536, 0)], M['red'], 44))
    for a0 in range(5):                                                                                    # broken brass swirl over the light column
        C = [(-532 - 66 * t, 18.6 * math.cos(a0 * 1.257 + 2.6 * t), z + 18.6 * math.sin(a0 * 1.257 + 2.6 * t)) for t in [i / 18 for i in range(19)]]; p.append(tubes([C], 1.9, (BR, K, G)[a0 % 3], 8))
    p.append(tubes([[(-566 + 15.5 * math.cos(t), 18 + 1.5 * math.sin(2 * t), z + 15.5 * math.sin(t)) for t in [2 * math.pi * i / 32 for i in range(33)]]], 2.3, BR, 10)); p.append(tubes([[(-566 + 15.5 * math.cos(t), -18 - 1.5 * math.sin(2 * t), z + 15.5 * math.sin(t)) for t in [2 * math.pi * i / 32 for i in range(33)]]], 2.3, BR, 10))
    for s in (1, -1):
        for i in range(6): t = i * math.pi / 3; p.append(tubes([[(-566 + r * math.cos(t + e), s * (17.6 + b_), z + r * math.sin(t + e)) for r, e, b_ in ((3, 0, 1), (8, .25, 2), (14, .7, 0))]], 1.1, G, 6))
        for v0, v1 in ((328.4, 322.4), (347.4, 341.6)):
            vv = lambda u: v0 + (v1 - v0) * (u - 893) / 92; bar = lambda ua, ub, h: tri(mx([(ua, vv(ua) - h), (ub, vv(ub) - h), (ub, vv(ub) + h), (ua, vv(ua) + h)], 26.4)); p.append(bev(yp(bar(893, 956, 3.5), min(s * 23, s * 26.4), max(s * 23, s * 26.4), GY), .6)); p.append(bev(yp(bar(948, 985, 4.0), min(s * 23.4, s * 27.4), max(s * 23.4, s * 27.4), B), .6)); a_ = q2(898.6, vv(898.6), 26.4); p.append(rl(axl((a_[0], s * 26, a_[1]), (0, s, 0), [(0, 0), (0, 1.5), (1, 1.3), (1, 0)], B, 12)))
        X_c = [(-490.6, 4.4), (-495, 4.4), (-495, 9), (-502, 9), (-502, 4.4), (-505.6, 4.4), (-505.6, -4.4), (-502, -4.4), (-502, -9.6), (-495, -9.6), (-495, -4.4), (-490.6, -4.4)]; GLW.append(yp([(a, z + b) for a, b in X_c], min(s * 21, s * 25.6), max(s * 21, s * 25.6), M['cya']))
    q([(-603, 0), (-603, 24), (-604.6, 26), (-628, 26.2), (-629, 25), (-629, 0)], GY); q([(-637, 0), (-637, 25.4), (-639, 27), (-648, 27.4), (-652, 26.4), (-662, 26.4), (-662, 0)], B); q([(-655, 26.3), (-655, 27.8), (-657.6, 27.8), (-657.6, 26.3), (-655, 26.3)], GY); q([(-629, 0), (-629, 20), (-637, 20), (-637, 0)], K, 40)
    GLW.append(lx(0, z, [(-630, 0), (-630, 25), (-636, 25), (-636, 0)], M['cya'], 56))
    p.append(bev(xprism([(-3, -20), (3, -20), (3, -86), (-3, -86)], -660, -484, M['ztg']), .4)); p.append(bev(xprism([(-29, -20), (29, -20), (29, -22.4), (-29, -22.4)], -660, -484, M['ztg']), .4))
    for x, a0, a1, w_ in ((-511, -1.35, -.35, 2.6), (-512, .5, 1.5, 2.8), (-534, .55, 2.6, 2.3), (-545, -1.5, .1, 2.2), (-556, .6, 1.5, 2.4), (-578, -1.5, -.3, 2.6), (-586, .5, 1.5, 2.2)):
        for s in (1, -1): GLW.append(tubes([[(x - 5 * math.sin(t), s * 22.6 * math.cos(t), z + 22.6 * math.sin(t)) for t in [a0 + (a1 - a0) * i / 14 for i in range(15)]]], w_, M['cya'], 8)); p.append(tubes([[(x - 6 - 5 * math.sin(t), s * 22 * math.cos(t), z + 22 * math.sin(t)) for t in [a0 + (a1 - a0) * i / 14 for i in range(15)]]], 1.6, K, 6))
    for x in (-598, -590): GLW.append(tubes([[(x - 6 * math.sin(t), 24.4 * math.cos(t), z + 24.4 * math.sin(t)) for t in [2 * math.pi * i / 40 for i in range(41)]]], 2.0, M['cya'], 8))
    for s in (1, -1):                                                                                      # data label on the sleeve
        th = lambda dz: math.sqrt(26.6 ** 2 - dz ** 2); rows = [(-8.6 + 17.2 * i / 8) for i in range(9)]; V_ = [(x, s * th(d), z + d) for d in rows for x in (-606, -628)]; p.append(mesh_('lb', V_, [((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) if s < 0 else (2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i)) for i in range(8)], M['zwt']))
        import random as _r; g = _r.Random(5)
        for bx0 in (-608, -621):
            for i in range(5):
                for j in range(5):
                    if g.random() < .62 or (i in (0, 4) and j in (0, 4)): x = bx0 - i * 1.15; d = 1.6 - j * 1.6; p.append(yp([(x, z + d), (x - 1.1, z + d), (x - 1.1, z + d - 1.5), (x, z + d - 1.5)], min(s * 26.0, s * (th(d) + .22)), max(s * 26.0, s * (th(d) + .22)), K))
        x = -617; p.append(tubes([[(x + 2.8 * math.cos(t), s * 26.9, z - 1.6 + 2.8 * math.sin(t)) for t in [2 * math.pi * i / 16 for i in range(17)]]], .4, K, 4)); p.append(tubes([[(-608, s * th(5.4) + s * .3, z + 5.4), (-622, s * th(5.4) + s * .3, z + 5.4)]], .8, K, 4)) if 0 else None
    # dark bay behind and above the glass
    p.append(bev(xprism([(-30, -19), (30, -19), (30, -22), (-30, -22)], -660, -486, K), .4)); return J('Chamber', [k for k in p if k])

def build_receiver():                                                                                     # rounded cradle under the chamber, front tongue, pearl trigger frame
    I, L_, G, K, B, PE = M['zvi'], M['zvl'], M['zau'], M['zbk'], M['zsi'], M['zpe']; p = []
    C = [(6, -85), (24, -82.4), (29.6, -77.4), (32, -78.4), (33.6, -81.4), (33.6, -86), (31, -90.4), (25, -94), (12, -94.6)]; p.append(rl(bev(xprism(mirp(C), -668, -484, I), .5)))
    Q = mx([(864, 384), (906, 383), (891, 411), (888, 420.6), (858, 425.4), (850, 400)], 25); p.append(rnd(yp(Q, -25, 25, I), 1.6)); p.append(rnd(cut(yp(Q, -28, 28, G), yp([(a, b + 2.6) for a, b in Q], -40, 40, K)), .5)) if 0 else None
    for s in (1, -1): p.append(tubes([dens3([(x, s * 25, z) for x, z in mx([(859, 425.4), (888, 420.8)], 25)], 6)], 1.0, G, 6))
    F = [(888.6, 420), (890.6, 409), (905, 389), (912, 386), (944, 384), (985, 381), (1014, 379.6), (1014, 428), (1006, 428), (998, 424.4), (985, 427.6), (970, 429), (958, 427), (943, 420.4), (930, 418.6)]
    H = [(946, 387), (1002, 383), (1003, 405), (1001, 411), (985, 414.4), (973, 414), (960, 406), (951, 396.6)]
    o = cut(yp(rcm(mx(F, 13), 1.2), -13, 13, PE), yp(rcm(mx(H, 13), 2), -30, 30, B)); T = tree(o); p.append(bevel(tidy(o), 2.2, 2, 24)); p.append(None)
    # swelled rear shoulder that clasps the grip
    p.append(bevel(tidy(yp(rcm(mx([(1006, 383), (1046, 379), (1044.6, 393), (1035, 424), (1029, 437), (1020, 444), (1011, 441), (1006.4, 432), (1005.6, 412)], 17), 3), -17, 17, PE)), 3.2, 3, 24)); p.append(bevel(tidy(yp(rcm(mx([(889, 419), (891, 409.6), (905, 389), (944, 386), (946, 393), (942, 413)], 15), 2), -15, 15, PE)), 2.4, 2, 24))
    # textured insets
    for P, Y in (([(899, 411), (910, 397.4), (940.6, 395), (940.6, 405), (934, 407.4)], 15.1), ([(1016, 387), (1036, 385), (1031, 399), (1021, 412), (1011.6, 416), (1011.6, 412)], 17.1)):
        for s in (1, -1): q = yp(mx(P, Y), min(s * 8, s * (Y + .35)), max(s * 8, s * (Y + .35)), M['zgy']); p.append(q); p.append(tubes([[(x, s * (Y + .35), z) for x, z in mx(P + P[:1], Y)]], .6, B, 5)); p.append(tread(P, Y + .3, s, M['zbk'] if Y < 16 else M['zsi'], 2.9, .95))
    # skeleton rear wall of the guard
    p.append(bev(yp(mx([(1003, 384), (1012, 383), (1012, 414), (1003.4, 413)], 9), -14, 14, B), .6)); [p.append(bev(yp(mx([(1001.6, v), (1006, v - .3), (1006, v + 3.4), (1001.6, v + 3.6)], 9), -14.4, 14.4, K), .3)) for v in (387, 395, 403)]; return J('Receiver', [k for k in p if k])

def build_trigger(): return J('Trigger', [bevel(tidy(yp(spl_(mx([(972, 379), (977.4, 389), (978, 398), (975, 406), (970, 412), (975, 414.4), (983, 413), (987.4, 404), (988, 392), (986, 379)], 0), 3), -4.6, 4.6, M['zsi'])), 1.4, 2, 30)])

def build_grip():                                                                                         # black grip: finger swells in forged carbon, pyramid-chequered rear half
    K, G = M['zgk'], M['zau']; p = []
    ROWS = [((1000, 408), (1040, 386), 15), ((1003, 426), (1047, 404), 16), ((1005.6, 441), (1055, 424), 16.6), ((1007.6, 455), (1062, 441), 17), ((1012, 464), (1067, 452), 16.6), ((1021, 473), (1071, 462), 16), ((1024.6, 484), (1075, 471), 16.4), ((1024, 496), (1079, 481), 17), ((1028, 507), (1078.4, 488), 16.4), ((1040, 512.6), (1071, 496), 14)]
    o = slab_free(ROWS, 2.7, K, 48, 4); T = tree(o); p.append(rl(o))
    P = [(1041, 398), (1074, 481), (1060, 497), (1053, 486), (1046, 466), (1038, 452), (1034, 436)]
    for sl_, st in ((.62, 3.4), (-5.2, 3.4)):
        dv = 1 / math.hypot(1, sl_); du = (dv, sl_ * dv); nn = (-du[1], du[0])
        for k in range(-24, 25):
            c = (1055 + nn[0] * k * st, 450 + nn[1] * k * st); run = [q for q in [(c[0] + du[0] * i * 1.5, c[1] + du[1] * i * 1.5) for i in range(-60, 61)] if inpoly(P, *q)]
            if len(run) > 3: pt(p, T, [run[0], run[len(run) // 3], run[2 * len(run) // 3], run[-1]], .3, 'zck')
    ptc(p, T, [(1042, 396), (1058, 432), (1078, 482)], .5, 'zsi'); return J('Grip', [k for k in p if k])

def build_pump():                                                                                         # carbon fore-grip in a gold tray that rides the keel line
    G, K, C, L_ = M['zau'], M['zbk'], M['zcf'], M['zvl']; p = []
    A_ = [(535, 436), (707, 421), (711.4, 465), (707, 469.4), (519, 487.4)]; hw = [(0, -91), (41, -91), (44, -95), (43.4, -99), (28.6, -132.4), (26, -134.4), (0, -134.4)]
    # tray keeps its photo outline on the leaning face
    n_ = Vector((0, 32.4, -14.8)).normalized(); O_ = [(-214.6, -91), (-374, -91), (-380, -99), (-392, -131), (-392, -134), (-212, -134), (-203, -133), (-212, -99)]
    x0 = lambda u, v, y: q2(u, v, y)[0]; f0, f1 = x0(535, 436, 43), x0(519, 487, 28); r0, r1 = x0(708, 421, 43), x0(711, 466, 28); O_ = [(f0, -90), (f0 - 1, -95), (f1, -134.8), (r1 - 2, -134.8), (r0 - 2, -95), (r0 - 2, -90)]; print('PUMPX', f0, f1, r0, r1)
    o = cut(xprism(mirp(hw), -420, -190, G), yp(O_, -60, 60, G), op='INTERSECT'); p.append(rnd(o, 1.6))
    for s in (1, -1):                                                                                      # carbon pad let into the leaning face, split in four
        A = np.array([0, s * 43.6, -98.6]); B_ = np.array([0, s * 28.8, -131]); U = B_ - A; nn = np.array([0, s * 32.4, -14.8]); nn = nn / np.linalg.norm(nn); at = lambda x, t, h: tuple(A + U * t + nn * h + np.array([x, 0, 0])); fx_ = lambda t: f0 + (f1 - f0) * t; rx = lambda t: r0 + (r1 - r0) * t; N = 4
        for k in range(N):
            a = lambda t, k=k: fx_(t) - 7 + (rx(t) + 5 - fx_(t) + 7) * k / N - (.5 if k else 0); b = lambda t, k=k: fx_(t) - 7 + (rx(t) + 5 - fx_(t) + 7) * (k + 1) / N + (.5 if k < N - 1 else 0)
            V_ = [at(a(.05), .05, h) for h in (-1, 1.3)] + [at(b(.05), .05, h) for h in (-1, 1.3)] + [at(b(.95), .95, h) for h in (-1, 1.3)] + [at(a(.95), .95, h) for h in (-1, 1.3)]; p.append(rnd(hull3(V_, C), .7))
        p.append(tubes([dens3([at(fx_(.02) - 4.6, .02, .5), at(rx(.02) + 3, .02, .5), at(rx(.97) + 3, .97, .5), at(fx_(.97) - 4.6, .97, .5), at(fx_(.02) - 4.6, .02, .5)], 9)], .8, G, 6)); p.append(tubes([dens3([at(fx_(-.02) + .1, -.02, -1.2), at(fx_(1) + .1, 1, -1.2)], 9)], 1.0, L_, 6))
    return J('Pump', [k for k in p if k])

def build_stock():                                                                                        # pearl collar, violet stock with a light line, engraved inlay and bolted cheek plate
    global GLW, GLB_
    I, L_, G, K, B, PE = M['zvi'], M['zvl'], M['zau'], M['zbk'], M['zsi'], M['zpe']; p = []; rs = lambda w, a, b, n=3: [(s_ * (w - i_), z_) for s_, z_, i_ in ()]
    fr = oval([(-652, 27, 3, -92), (-654, 28.6, 5, -93.4), (-664, 29, 7, -94), (-700, 28, 4, -92.4), (-736, 26.4, .6, -91), (-741, 26, 0, -90.4), (-742, 24.6, -1.6, -89)], I, 64, 5.0); T = tree(fr); p.append(rl(fr))
    # pearl skins over the collar
    fr2 = lambda e: oval([(-650.6, 27 + e, 3 + e, -92 - e), (-654, 28.6 + e, 5 + e, -93.4 - e), (-664, 29 + e, 7 + e, -94 - e), (-700, 28 + e, 4 + e, -92.4 - e), (-733, 26.5 + e, .8 + e, -91.2 - e)], PE, 64, 5.0)
    UP = [(1034, 236), (1101, 240), (1106, 299.4), (1040, 303.6), (1030, 280)]; LO = [(1040, 317), (1076, 314.6), (1072, 326), (1071, 364), (1066, 392), (1036, 392)]; hY = lambda P, Y=29: tri(mx(P, Y))
    a = cut(fr2(1.4), yprism(hY([(1030, 236), (1120, 236), (1108, 300.4), (1042, 304.6), (1036, 300)]), -60, 60, PE), op='INTERSECT') if 0 else None
    za, zb = q2(1070, 302, 29.4)[1], q2(1055, 316, 29.4)[1]
    a = cut(fr2(1.4), yp([(-640, 40), (-732, 40), (-732, za), (-640, za)], -60, 60, PE), op='INTERSECT'); TP = tree(a)
    pk = [(1042.6, 268), (1045, 264.4), (1088, 260.6), (1092.6, 264), (1092, 270), (1088, 273.4), (1047, 277), (1043.4, 274)]; a = cut(a, *[yp(mx(pk, 30), min(s * 27.4, s * 50), max(s * 27.4, s * 50), M['zgy']) for s in (1, -1)]); p.append(bev(a, .6)); gdc(p, TP, pk, .7, .4)
    b = cut(fr2(1.2), yp([(-640, zb), (*q2(1077, 315.6, 29),), (*q2(1072, 324, 29),), (*q2(1070.6, 366, 29),), (*q2(1066, 392, 29),), (-640, -120)], -60, 60, PE), op='INTERSECT'); TQ = tree(b); p.append(bev(b, .5))
    for s in (1, -1):
        for (u0, v0, u1, v1, w, gl_) in ((1047, 267.4, 1051, 267.2, 3.4, 1), (1055, 267, 1075, 265.4, 1.7, 1), (1080, 265.4, 1088, 264.8, 2.6, 0)):
            A, B_ = q2(u0, v0, 28), q2(u1, v1, 28); q = yp([(A[0], A[1] + w), (B_[0], B_[1] + w), (B_[0], B_[1] - w), (A[0], A[1] - w)], min(s * 27, s * 28.6), max(s * 27, s * 28.6), M['cya'] if gl_ else M['zsi']); (GLW if gl_ else p).append(q)
    a, b = q2(1046, 294.4, 30), q2(1073, 293, 30); wside(p, 'C-PRIME', a[0], b[0], a[1] + .6, 30.35, 6.0, 'zbk'); a, b = q2(1053, 327, 30), q2(1068, 326, 30); wside(p, 'VIOLET LINE', a[0], b[0], a[1] + 1.2, 30.25, 2.2, 'zbk'); wside(p, 'STOCK MK-IV', a[0], b[0], a[1] - 2.4, 30.25, 2.2, 'zbk'); a = q2(1047, 327.4, 30)
    for s in (1, -1): p.append(yp([(a[0] + 2, a[1] + 2.6), (a[0] - 2.4, a[1] + 2.6), (a[0] - 2.4, a[1] - 2.6), (a[0] + 2, a[1] - 2.6)], min(s * 29, s * 30.3), max(s * 29, s * 30.3), K))
    gd(p, TP, [(1041, 303.4), (1108, 299.4)], .8); gd(p, TQ, [(1041, 317.6), (1077, 315)], .8); gd(p, T, [(1078, 316), (1073, 323), (1071.4, 366)], .8); gd(p, T, [(1078, 316), (1109, 313.4)], .7)
    pw = lambda c: math.copysign(abs(c) ** .4, c); p.append(tubes([[(-651.6, 28.4 * pw(math.cos(t)), -44.6 + 49 * pw(math.sin(t))) for t in [2 * math.pi * (i + .5) / 64 for i in range(65)]]], 1.0, G, 6))
    # stock body
    ST = [(-735, 21, -2, -91.6), (-745, 22, -2.2, -96.4), (-768, 22.4, -2.8, -103.8), (-796, 22.6, -3.4, -113.4), (-824, 23, -4, -121), (-850, 23.2, -4.8, -126), (-866, 23.2, -5.4, -128.2), (-878, 22.8, -6.4, -128.6), (-887, 21.6, -9, -126), (-893, 19.4, -14, -120), (-896, 17, -21, -112)]
    o = oval([(x, w, a, b) for x, w, a, b in ST], I, 64, 4.0)
    for v in o.data.vertices:                                                                              # butt leans back toward the top
        x, y, z = _RV(o.matrix_world @ v.co); k = cl((-x - 835) / 60); v.co = o.matrix_world.inverted() @ Vector(at3(x - k * (z + 68) * .045 - k * 1.5, y, z))
    TS = tree(o); p.append(rl(o))
    p.append(rl(oval([(-736, 24.6, -.4, -93.6), (-738, 26.4, .6, -95), (-742, 26.6, .6, -95.4), (-744.6, 25.4, -.6, -94.4), (-745, 23, -3, -92)], G, 64, 4.4))) if 0 else None
    for x, e in ((-735.4, 1.0), (-742.4, .2)): S_ = 64; pw = lambda c: math.copysign(abs(c) ** (2 / 5), c); p.append(tubes([[(x, (26.6 + e) * pw(math.cos(t)), (-45.2) + (46 + e) * pw(math.sin(t))) for t in [2 * math.pi * (i + .5) / 64 for i in range(65)]]], 1.3, G, 6))
    # light line from chamber to stock
    LN = [(1034, 312.6), (1080, 309.6), (1108, 307.4), (1130, 306), (1139, 307.4), (1147, 313.6), (1166, 334.6), (1184, 354.4), (1191, 360), (1197, 362), (1207, 362)]
    for Tq, sg in ((T, LN[:3]), (TS, LN[3:])): glow(Tq, sg, p, 2.0)
    LN2 = spl_(LN[2:], 3); [GLW.append(tubes([[(x, s * y, z) for x, y, z in (V(1106, 307.6, 28.2), V(1110, 307.4, 28.4), V(1115, 307, 27.4))]], 1.7, M['cya'], 8)) for s in (1, -1)]; glow(TS, [q for q in LN2 if q[0] > 1112], p, 2.0)
    [GLB_.append(lnC(Tq, sg, s, M['red'], .8, 1.6, 4)) for s in (1, -1) for Tq, sg in ((T, LN[:3]), (TS, [q for q in LN2 if q[0] > 1112]))]
    up_ = [(1113, 298.6), (1131, 298), (1141, 299.8), (1151, 306.6), (1170, 327.6), (1188, 347.6), (1195, 353.6), (1206, 354.6)]; dn = [(1113, 314.4), (1132, 313.4), (1140, 317), (1160, 339), (1178, 359), (1188, 367), (1197, 369.4), (1208, 368.6), (1244, 364.4)]; ptc(p, TS, up_, .8, 'zau'); ptc(p, TS, dn, .8, 'zau')
    # engraved inlay
    E_ = [(1115, 283.6), (1212.6, 281), (1203.6, 350), (1196, 347), (1186, 336), (1160, 307.4), (1149, 297.4), (1139, 293.6), (1115, 294.6)]; p += [conf([(1165 + (a - 1165) * .985, 308 + (b - 308) * .97) for a, b in E_], TS, s, .22, M['zen'], 5, .6) for s in (1, -1)]; gdc(p, TS, E_, .4, .4)
    BG = [((1168, 294.6), 10.5, 2.6, 1), ((1196, 298.6), 12.4, -2.4, -1), ((1193, 325), 10.5, 2.2, 1), ((1145, 288.6), 5.4, 0, 1), ((1127, 288.6), 5, 3, -1)]
    pq = lambda L, w: ln(p, TS, [tuple(q) for q in L], M['zgo'], w * 1.45, .75, 4)
    for c, r, a0, d in BG: pq(spir(c, r, a0, 1.6, d, 34, .1), .5); pq(spir(c, r * .78, a0 + .3 * d, 1.3, d, 24, .16), .24)
    pq(spl_([(1117, 289), (1140, 286), (1154, 294), (1168, 307), (1180, 300), (1186, 288), (1198, 284.6), (1208, 290), (1207, 306), (1199, 314)], 5), .62); pq(spl_([(1180, 312), (1190, 313), (1200, 314)], 4), .4)
    import random as _r; g = _r.Random(3)
    for _ in range(900):
        c = (g.uniform(1117, 1211), g.uniform(283, 347))
        if all(inpoly(E_, c[0] + a, c[1] + b) for a, b in ((3, 0), (-3, 0), (0, 3), (0, -3))) and all(math.dist(c, q[0]) > q[1] * 1.05 for q in BG) and all(math.dist(c, q) > 3.7 for q in FL_): FL_.append(c); pq(spir(c, 2.0, g.uniform(0, 6), 1.1, g.choice((1, -1)), 8, .25), .2)
    # cheek plate
    gd(p, TS, [(1254, 279), (1222, 281.4), (1216, 285), (1213.6, 291), (1206.6, 356), (1209, 363), (1214, 366)], .8); pt(p, TS, [(1252, 283), (1223, 285.4), (1218.6, 290), (1211.6, 357), (1215, 361.6), (1245, 358.6)], .4, 'zbk')
    for u, v in ((1221, 292), (1215, 354.6)): x, y, z = V(u, v, 22.6); [p.append(rl(axl((x, s * 21.6, z), (0, s, 0), [(0, 0), (0, 4.4), (1.6, 4.4), (2.2, 3.4), (1.6, 2.4), (1.6, 1.2), (2.1, 1), (2.1, 0)], B, 22))) for s in (1, -1)]
    for i in range(9): zc = -26 - i * 10.4; xr = -898.9 - (zc + 68) * .045; p.append(bev(xprism(rcm([(-14, zc + 3), (14, zc + 3), (14, zc - 3), (-14, zc - 3)], 1.6), xr, -885, K), .5))
    for i in range(7): p.append(bev(xprism(rcm([(-13, -30 - i * 12), (13, -30 - i * 12), (13, -35 - i * 12), (-13, -35 - i * 12)], 1.4), -915.4 - 0 * i, -900, K), .4)) if 0 else None
    o_ = J('Stock', [k for k in p if k]); keep = {o_.name, *(q.name for q in GLW + GLB_ + GPN + GTB if q), 'Housing', 'Body', 'Shells', 'Chamber', 'Receiver', 'Grip', 'Trigger', 'Pump'}
    for q in [q for q in bpy.data.objects if q.type == 'MESH' and q.name not in keep]: print('LEFTOVER', q.name, len(q.data.polygons), [round(v, 1) for v in q.dimensions]); bpy.data.objects.remove(q)
    return o_
FL_ = []
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('cnx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('zgr', '#69754f', '#596543', {'metal': 0.62, 'rough': 0.3, 'wear': '#c4bcae', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgd', '#454f33', '#38412a', {'metal': 0.6, 'rough': 0.32, 'wear': '#968a78', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgx', '#46513a', '#3b4530', {'metal': 0.5, 'rough': 0.4, 'edge': 0, 'scratch': 0.2, 'dirt': 0.4}), ('zrs', '#5c4c40', '#4d3f35', {'metal': 0.8, 'rough': 0.32, 'wear': '#b8aca0', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zrb', '#4c3328', '#3e2a20', {'metal': 0.66, 'rough': 0.38, 'wear': '#96806e', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zdk', '#312b27', '#26211e', {'metal': 0.72, 'rough': 0.36, 'wear': '#7c7066', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.4}), ('zbs', '#85827f', '#74716e', {'metal': 0.9, 'rough': 0.28, 'wear': '#cccac6', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zbn', '#5f5d5f', '#504e50', {'metal': 0.85, 'rough': 0.3, 'wear': '#b4aca4', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zcl', '#35373c', '#2b2d31', {'metal': 0.7, 'rough': 0.34, 'wear': '#7c7e84', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.4}), ('zwt', '#9a9691', '#85817c', {'metal': 0.85, 'rough': 0.34, 'wear': '#e0deda', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3}), ('zor', '#a86c2c', '#925c24', {'metal': 0.4, 'rough': 0.42, 'wear': '#d8a468', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.6}), ('zln', '#e2dac0', '#cfc7ac', {'metal': 0.1, 'rough': 0.5, 'edge': 0.3, 'scratch': 0.5, 'dirt': 0.4}), ('zrp', '#3b3627', '#302c1f', {'metal': 0, 'rough': 0.82, 'wear': '#7c745e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.5}), ('zr2', '#2b271b', '#221f15', {'metal': 0, 'rough': 0.85, 'wear': '#6a624e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.6}), ('zlc', '#70503a', '#5e4330', {'metal': 0.1, 'rough': 0.42, 'wear': '#bc8a62', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('zle', '#604632', '#503a29', {'metal': 0.1, 'rough': 0.42, 'wear': '#aa7450', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.5}), ('zco', '#8a5638', '#74482e', {'metal': 0.85, 'rough': 0.3, 'wear': '#c89470', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.4}), ('zwo', '#6d543b', '#594431', {'metal': 0, 'rough': 0.44, 'wear': '#c09468', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zw2', '#4e3422', '#3f2a1b', {'metal': 0, 'rough': 0.46, 'wear': '#84603f', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('zwg', '#574230', '#473626', {'metal': 0, 'rough': 0.4, 'wear': '#b88c5c', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zsv', '#a3a29b', '#918f88', {'metal': 0.9, 'rough': 0.28, 'wear': '#c8c7c0', 'edge': 0.2, 'scratch': 0.4, 'dirt': 0.4}), ('zbt', '#97895a', '#84774c', {'metal': 0.92, 'rough': 0.24, 'wear': '#ecdc98', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbx', '#7c6248', '#6a533c', {'metal': 0.8, 'rough': 0.34, 'wear': '#c0a88a', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbr', '#9a8454', '#847046', {'metal': 0.92, 'rough': 0.26, 'wear': '#e6d298', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.5}), ('zch', '#8c7f6c', '#786d5c', {'metal': 0.95, 'rough': 0.22, 'wear': '#d8cbb4', 'edge': 0, 'scratch': 0.2, 'dirt': 0.3}), ('ztg', '#a4a4a2', '#929290', {'metal': 0.95, 'rough': 0.22, 'wear': '#e4e4e0', 'edge': 0.7, 'scratch': 0.7, 'dirt': 0.3}), ('zt2', '#4e4a42', '#423e37', {'metal': 0.8, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.2, 'dirt': 0.3}), ('zpp', '#6c6b6c', '#5c5b5c', {'metal': 0.92, 'rough': 0.26, 'wear': '#cfd0d2', 'edge': 0.6, 'scratch': 0.6, 'dirt': 0.4}), ('zp2', '#5f5450', '#504642', {'metal': 0.88, 'rough': 0.3, 'wear': '#bcb2ac', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('zc1', '#b0282e', '#982228', {'metal': 0.45, 'rough': 0.26, 'wear': '#d8a8a4', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.2}), ('zc5', '#74242a', '#621e24', {'metal': 0.7, 'rough': 0.28, 'wear': '#a4525a', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.3}), ('zc2', '#3c7a3a', '#326830', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.2}), ('zc3', '#28327c', '#222a6a', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.1}), ('zc4', '#dfd2ac', '#ccc09a', {'metal': 0.3, 'rough': 0.32, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('zc6', '#b8a476', '#a49066', {'metal': 0.35, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('amk', '#0c0b0b', '#080808', {'metal': 0.3, 'rough': 0.5, 'wear': '#2a2a2a', 'edge': 0.2, 'scratch': 0.05}), ('ams', '#9c968c', '#888278', {'metal': 0.92, 'rough': 0.26, 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.3}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102700 + i, **k)
    for i, (n, a, b, k) in enumerate([('zvi', '#d8d2ea', '#c8c2dc', {'metal': 0.9, 'rough': 0.17, 'wear': '#c8b8f0', 'edge': 0.35, 'scratch': 0.2, 'dirt': 0.08, 'patch': 0, 'pits': 0}), ('zvl', '#d2cce6', '#c2bcd8', {'metal': 0.9, 'rough': 0.2, 'wear': '#a898d0', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.08, 'patch': 0, 'pits': 0}), ('zvh', '#d8d2ea', '#c8c2dc', {'metal': 0.9, 'rough': 0.17, 'wear': '#c8b8f0', 'edge': 0.35, 'scratch': 0.2, 'dirt': 0.08, 'patch': 0, 'pits': 0}), ('zpe', '#f0ecf4', '#e4e0ea', {'metal': 0.55, 'rough': 0.22, 'wear': '#ffffff', 'edge': 0.2, 'scratch': 0.12, 'dirt': 0.05, 'patch': 0, 'pits': 0}), ('zau', '#b0a074', '#9c8c62', {'metal': 0.95, 'rough': 0.26, 'wear': '#e4d09c', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('zbr', '#b8a470', '#a08c5a', {'metal': 0.95, 'rough': 0.27, 'wear': '#e8d090', 'edge': 0.5, 'scratch': 0.4, 'dirt': 0.3, 'patch': 0, 'pits': 0}), ('zgo', '#dcc088', '#c8ac74', {'metal': 0.95, 'rough': 0.26, 'wear': '#f0dcaa', 'edge': 0.2, 'scratch': 0.2, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('zsi', '#b8b8bc', '#a6a6ac', {'metal': 0.95, 'rough': 0.2, 'wear': '#f0f0f4', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('zgy', '#6c6a70', '#5e5c62', {'metal': 0.92, 'rough': 0.26, 'wear': '#b0aeb4', 'edge': 0.5, 'scratch': 0.4, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('zgp', '#8c8a8a', '#7c7a7a', {'metal': 0.94, 'rough': 0.28, 'wear': '#d8d8d8', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('zbk', '#17131f', '#120f19', {'metal': 0.7, 'rough': 0.32, 'wear': '#4a4460', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('zbz', '#4a3f48', '#3e343c', {'metal': 0.92, 'rough': 0.3, 'wear': '#94808c', 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('ztg', '#0a5458', '#084448', {'metal': 0.7, 'rough': 0.16, 'wear': '#2a9a9c', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.05, 'patch': 0, 'pits': 0}), ('zen', '#40284f', '#352042', {'metal': 0.8, 'rough': 0.34, 'wear': '#5a4468', 'edge': 0.2, 'scratch': 0.2, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('zcf', '#5c5c62', '#505056', {'metal': 0.45, 'rough': 0.2, 'wear': '#7a7a80', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.05, 'patch': 0, 'pits': 0}), ('zgk', '#1c1c20', '#141418', {'metal': 0.5, 'rough': 0.24, 'wear': '#4a4a50', 'edge': 0.3, 'scratch': 0.25, 'dirt': 0.1, 'patch': 0.1, 'pits': 0}), ('zck', '#74706a', '#66625c', {'metal': 0.8, 'rough': 0.3, 'wear': '#a8a49a', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('zwt', '#cfc8d0', '#c0b8c2', {'metal': 0.3, 'rough': 0.4, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.08, 'patch': 0, 'pits': 0})]): M[n] = W_(n, a, b, 102900 + i, **k)
    paints(); energy('red', '#38f4ec', 1.0); GLB_.clear()
    energy('cya', '#04c0bc', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('cnx_frs_gls', '#a8e8e8', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Housing', build_housing), ('Body', build_body), ('Shells', build_shells), ('Chamber', build_chamber), ('Receiver', build_receiver), ('Grip', build_grip), ('Trigger', build_trigger), ('Pump', build_pump), ('Stock', build_stock)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('Glow2', GLB_), ('OpticGlass', GPN), ('GlassTubes', GTB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('GRIP', -690, -140); print('TRIG', -640, -105); print('FORE', -290, -118); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'CANNONBLASTER', {}, {k_: v_ for k_, v_ in {'Trigger': at3(-636, 0, -94), 'Pump': at3(-290, 0, -112)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
