# FINE N GORY drum LMG (game id fng, build id fgx). Traced through the photo camera (refcam/fgx_vp.py) on Rare Grade/Fine N Gory.jpg. Maker words and marks are our own.
# Moving: Mag, Trigger. Glow: GlowCyan; panels: none; glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'fgx_vp.py'\""))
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


PNL = []; FRO = []; xf_ = -309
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
HS = lambda e=0: hs([(9 + e * .3, 58.4 + e), (20.4 + e * .6, 56 + e * .8), (26 + e * .9, 50.4 + e * .6), (31 + e, 41.6), (32.6 + e, 30), (32.6 + e, 17), (28.6 + e, 1.6), (25 + e, -9)])
def para(u0, v0, u1, v1, w=6.4): return [(u0, v0 + 2.2), (u0 + 2, v0 + .6), (u0 + w, v0), (u1, v1 - 2.4), (u1 - 1.4, v1 - .8), (u1 - w, v1)]
def build_barrel():                                                                        # heat-blued perforated can, steel sleeve, gas block, bellows
    K, H, G, R_ = M['blk'], M['drk'], M['gun'], M['chr']; p = []; xa = lambda u, v: bxz(u, v)[0]; r = 18.3
    o = lx(0, 0, [(-1.4, 0), (-1.4, 12.6), (0, 14.2), (0, 16.6), (-1.8, r), (-23.6, r), (-23.6, 0)], M['gud'], 96); o = cut(o, lx(0, 0, [(9, 0), (9, 12.4), (-60, 12.4), (-60, 0)], H, 72)); p.append(o)
    p.append(lx(0, 0, [(-23, 12.4), (-23, 17.2), (-25.4, 17.2), (-25.4, 12.4)], H, 88)); a, b = -24.8, -122.6
    XS = [a + (b - a) * i / 18 for i in range(1, 18)]; o = lx(0, 0, [(a, 0), (a, r)] + [(x, r) for x in XS] + [(b, r), (b - 1.5, r - .3)] + [(b - 1.5 + (-150 - b + 1.5) * i / 5, r - .3 + (12.6 - r + .3) * i / 5) for i in range(1, 5)] + [(-150, 12.6), (-150, 0)], M['h3'], 112); o = cut(o, lx(0, 0, [(9, 0), (9, 14.8), (-126, 14.8), (-126, 0)], H, 96)); n = 14; px = 12.6
    C = []
    for i in range(7):
        for j in range(n):
            x = -35.4 - i * px - (px / 2 if j % 2 else 0); t = 2 * math.pi * (j + .32) / n
            if x < -117: continue
            C.append(lathe3(at3(x, 9 * math.cos(t), 9 * math.sin(t)), at3(x, 26 * math.cos(t), 26 * math.sin(t)), [(0, 0), (0, 3.8), (1, 3.8), (1, 0)], H, 18))
    for c in C: o = cut(o, c)
    HM = ['h%d' % i for i in range(12)]; o.data.materials.clear()
    for k in HM: o.data.materials.append(M[k])
    k0 = (at3(1, 0, 0) - at3(0, 0, 0)).length; ax = (at3(1, 0, 0) - at3(0, 0, 0)).normalized()
    for f in o.data.polygons:
        x = (o.matrix_world @ f.center - at3(0, 0, 0)).dot(ax) / k0; f.material_index = max(0, min(11, int((-24.8 - x) / 125.2 * 12)))
    p.append(o); p.append(lx(0, 0, [(-20, 0), (-20, 14), (-128, 14), (-134, 11), (-134, 0)], H, 64))
    p.append(lx(0, 0, [(-149, 0), (-149, 13.6), (-154, 13.6), (-154, 0)], H, 72)); o = lx(0, 0, [(-151, 0), (-151, 14.4), (-152.4, 16.4), (-200, 16.4), (-200, 0)], M['gud'], 96); p.append(o)
    o = lx(0, 0, [(-196, 0), (-196, 18.6), (-198.4, 22), (-264, 22), (-264, 19.4), (-267.4, 19.4), (-267.4, 21), (-277, 21), (-277, 19), (-280, 19), (-280, 21), (-287, 21), (-287, 0)], M['gud'], 112)
    W = cr([(371, 356), (420, 348), (430, 362), (428, 389), (378, 397), (371, 390)], 1, .22); W = tri(mx(W, 17))
    for s in (1, -1): o = cut(o, yprism(W, 17.6 if s > 0 else -40, 40 if s > 0 else -17.6, M['gu3']))
    p.append(bevel(tidy(o), .5, 2, 30)); pr_ = [(-285, 0)]
    for i in range(11): x = -286 - i * 4.5; e = 21 if i != 7 else 21.6; pr_ += [(x, 19), (x - .7, e - .4), (x - 1.4, e), (x - 2.8, e), (x - 3.5, e - .4), (x - 4.2, 19)]
    pr_ += [(-336, 19), (-336.6, 20.6), (-352, 20.6), (-353, 19.6), (-353, 0)]; p.append(lx(0, 0, pr_, R_, 96)); p.append(lx(0, 0, [(-352.6, 19), (-352.6, 20.9), (-353.8, 20.9), (-353.8, 19)], M['stl'], 96))
    T = tree(p[-3]); 
    for u, v in ((433, 374.6), (434, 382)): p.append(disc(u, v, 20.4, 1.3, 1.4, 1, M['stl'], 20))
    return J('Barrel', p)
def build_gas():                                                                           # sight rail over the barrel, gas tube below
    A, D, H, L = M['gu3'], M['gud'], M['drk'], M['stl2']; p = []; w = 8
    Q = [(306, 328), (312, 324), (498, 303), (520, 300), (520, 322), (500, 327), (470, 334), (452, 336), (444, 333.6), (434, 327.6), (386, 332.6), (377, 343), (340, 347.4), (310, 350), (302, 342)]; o = cq(sil(Q, w, lambda u, v: v < 329 - (u - 306) * .12), w, w, 1.4, D, r=.6); p.append(bevel(tidy(o), .8, 2, 28)); T = tree(p[-1])
    x0, x1 = Xp(311, 328, 8), -330; q = xprism(hs([(5.4, 36.4), (6.8, 35.2), (6.8, 31)]), x0 + 2, x1, A); p.append(bevel(q, .5, 2, 28))
    for s in (1, -1):
        for u, v, r in ((319, 340, 2.0), (367.6, 336, 2.4), (455.6, 325.6, 2.4)): bolt(u, v, w, r, s, p, D)
        for u, v, r in ((349, 338, 5.6), (490, 320, 4.8)): q = disc(u, v, w + 4.4, r, 5, s, L, 48); p.append(bevel(q, .5, 2, 28)); p.append(disc(u, v, w + 1.2, r + 1, 2, s, H, 48))
        p.append(lnC(T, [(312, 333), (376, 325), (430, 319), (492, 312)], s, H, .8, .0, 6)); p.append(lnC(T, [(388, 331), (432, 326)], s, L, .4, .1, 5))
    q = xprism(hs([(7.4, 24), (7.4, 17)]), -200, -229, D); p.append(q); p.append(xprism(hs([(7.4, 24), (7.4, 17)]), -258, -300, D))
    x, z = bxz(512, 401); q = lx(0, z, [(x, 5.4), (x, 9), (x - 1.2, 10.4), (x - 5.6, 10.4), (x - 6.4, 9.4), (x - 6.4, 5.4)], M['stl'], 72); q = cut(q, lx(0, z, [(x + 5, 0), (x + 5, 6), (x - 4, 5.4), (x - 30, 5.4), (x - 30, 0)], H, 56)); p.append(bevel(q, .4, 2, 28)); p.append(lx(0, z, [(x - 5, 0), (x - 5, 8.4), (x - 60, 8.4), (x - 60, 0)], M['bra'], 64))
    p.append(bevel(xprism(hs([(13, -14), (13, z - 2), (8, z - 9)]), x - 14, x - 62, M['blk']), 1.2, 2, 28)); return J('Gas', p)
def build_core():                                                                          # dark inner receiver under the shells
    H, K, D, G = M['drk'], M['blk'], M['gud'], M['gun']; p = []; p.append(xprism(hs([(15, 53), (21, 46), (23, 28), (23, -12), (18, -36)]), -352, -700, H))
    o = xprism(hs([(22, 6), (25.4, -2), (25.4, -28), (20, -40)]), -346, -400, D); W = [(553, 361), (587, 356), (587, 376), (554, 380.6)]
    for s in (1, -1): o = cut(o, yprism(tri(mx(W, 25)), 20 if s > 0 else -60, 60 if s > 0 else -20, H))
    p.append(bevel(tidy(o), 1.2, 2, 28)); o = xprism(hs([(22, 4), (24.6, -4), (24.6, -28), (19, -40)]), -400, -440, K); p.append(o)
    for s in (1, -1): p.append(bevel(pl([(605, 355), (640, 350.6), (640, 359), (606, 363)], 27, 4, 1, G, s, .5), .5, 2, 28)); p.append(disc(607, 372, 25, 2.6, 1.6, s, M['bra'], 28)); p.append(disc(613.6, 374.6, 25, 2.2, 1.6, s, M['bra'], 28))
    o = xprism(hs([(24, 14), (26, 2), (26, -8), (22, -12)]), -585, -668, D); p.append(bevel(o, 1, 2, 28)); return J('Core', p)
def build_shell():                                                                         # blue handguard shell: round shoulders, louvres, vent slots, lower louvre plate
    A, B, H, L, D = M['blu'], M['blu'], M['drk'], M['blh'], M['gud']; p = []; xf = -309
    Q = [(xf, 80), (xf, 20.8), (-343, 19.4), (-343, 1.6)] + mx([(625, 345.6), (642, 329.6), (836, 306), (848, 304)], 30) + [(-612, 80)]; o = skm(HS(), Q, B); T0 = tree(o)
    inn = xprism(hs([(18, 53), (24, 47), (29, 38), (30, 28), (30, 10)]), xf + 9, xf - 40, H); o = cut(o, inn)
    SL = [para(524, 292.6, 550, 313), para(545, 290, 571.6, 310.6), para(566.4, 287, 592, 308), para(587.4, 285.4, 613, 306.4), para(608.4, 283, 634, 304)]
    PI = [pill((654.6, 275), (673.4, 272.8), 4.6), pill((697, 271), (715, 268.6), 4.5), pill((738, 266.8), (755, 264.6), 4.4), pill((777.6, 263.4), (794.6, 261.2), 4.3), pill((816, 259.4), (833, 257.4), 4.2)]
    for q in SL:
        for s in (1, -1): o = cut(o, yprism(tri(mx(q, 29.6)), 23.4 if s > 0 else -60, 60 if s > 0 else -23.4, H))
    for q in PI:
        for s in (1, -1): o = cut(o, yprism(tri(mx(cr(q, 1, .02), 26)), 19 if s > 0 else -60, 60 if s > 0 else -19, H))
    hx = cr([(563, 315), (567, 313.4), (592, 310.8), (595, 314), (594, 321.6), (590, 323.6), (567, 326), (563, 323)], 1, .1)
    for s in (1, -1): o = cut(o, yprism(tri(mx(hx, 32)), 30 if s > 0 else -60, 60 if s > 0 else -30, H))
    p.append(bevel(tidy(o), .7, 2, 28)); T = tree(p[-1])
    for s in (1, -1):
        q = pl(cr([(567, 316), (590, 313.4), (591, 320.6), (568, 323.4)], 1, .1), 31.2, 1.4, .5, D, s, .4); p.append(q)
        for i in range(5): p.append(pl([(570 + i * 4.4, 317), (572 + i * 4.4, 316.8), (572 + i * 4.4, 321.6), (570 + i * 4.4, 321.8)], 31.7, .6, .1, M['lgt'], s, .1))
        for L_ in ([(601.4, 268), (604.6, 277), (608.4, 291), (609.4, 310), (609.4, 326), (607.4, 346)], [(640, 266.4), (644, 276), (647.4, 287), (651, 293.4), (740, 284.6), (838, 273.2)], [(506, 330), (545, 326.4)]): p.append(lnC(T, L_, s, H, .55, .0, 8))
        p.append(lnC(T, [(548, 337), (606, 330), (640, 326), (838, 300)], s, M['bld'], .5, .02, 8))
        for u, v in ((628.6, 312), (633, 311.4), (637.6, 310.6), (642, 310.4), (640, 300), (642.4, 302.6), (640, 316.6), (661, 301.4), (661.4, 305.4), (661.8, 309.4), (662, 313.6)): p.append(disc(u, v, 32.6, .95, .8, s, M['yel'], 14))
        p.append(txs('FINE WORKS', (762, 289), (802, 284.4), 32.6, s, M['wht'], 7.0, .8)); p.append(txs('GORY 84', (762.6, 301), (790, 297.8), 32.5, s, M['wht'], 7.0, .8))
        for q in ([(808, 283.4), (817, 291.4), (828, 280.8), (828, 285), (817, 296), (808, 288)], [(808, 291.4), (817, 299.6), (828, 288.6), (828, 292.8), (817, 304), (808, 296)]): p.append(pl(q, 32.7, .5, .1, M['wht'], s, .1))
    # lower louvre plate
    P2 = [(642, 332), (645, 329.4), (795, 311.2), (801, 318), (801, 337), (795.6, 344.4), (645, 363.2), (641.4, 360)]; q = xprism(hs([(30, 14), (34, 8), (34, -8), (31, -14)]), -400, -600, B); q = cut(q, yprism(tri(mx(P2, 33.4)), -60, 60, B), op='INTERSECT')
    for i in range(6):
        d = 20.2 * i; v = -2.3 * i; W = para(657 + d, 332.6 + v, 682 + d, 355 + v, 7)
        for s in (1, -1): q = cut(q, yprism(tri(mx(W, 33.6)), 27 if s > 0 else -60, 60 if s > 0 else -27, H))
    p.append(bevel(tidy(q), .8, 2, 28))
    for s in (1, -1):
        for u, v in ((655, 358.6), (659.6, 357.8), (664, 357.2), (664, 353)): p.append(disc(u, v, 34, .85, .7, s, M['yel'], 14))
    # raised top strip with its dark channel
    q = xprism(hs([(14.6, 61.6), (14.6, 55)]), -446, -608, H); p.append(q); q = xprism(hs([(9, 64.4), (14, 63.6), (16.6, 61.8), (16.6, 60.6)]), -436, -612, B); q = cut(q, yprism([(-430, 62.6), (-446, 62.6), (-458, 70), (-430, 70)], -40, 40, B)); p.append(bevel(tidy(q), .6, 2, 28))
    q = xprism(hs([(12, 60.6), (18, 57), (18, 50)]), -424, -447, B); p.append(bevel(q, .8, 2, 28)); p.append(bevel(xprism(hs([(10, 61), (16, 57.6), (16, 50)]), -318, -430, M['blk']), 1, 2, 28)); return J('Shell', p)
def build_laser():                                                                         # aiming module on top: nose, ribbed side pads, rail with flip sight, long tail
    A, D, H, L = M['gun'], M['gud'], M['drk'], M['lgt']; p = []; x, z = bxz(446.4, 262); zc = z + .6
    o = lx(0, zc, [(x, 0), (x, 4.4), (x - .8, 5.4), (x - 11, 8.2), (x - 14.4, 9), (x - 14.4, 7.8), (x - 16, 7.8), (x - 16, 9.2), (x - 27, 9.6), (x - 27, 0)], A, 72); o = cut(o, lx(0, zc, [(x + 5, 0), (x + 5, 3), (x - 10, 3), (x - 10, 0)], H, 40)); p.append(o); a, b = x - 20, x - 90
    o = xprism(hs([(6, zc + 12.6), (10.4, zc + 9), (11.4, zc + 5), (11.4, zc - 6), (8, zc - 9.6)]), a, b, D); p.append(bevel(o, 1.1, 2, 28)); T = tree(p[-1]); o = xprism(hs([(5.4, zc + 16.4), (6.4, zc + 15.4), (6.4, zc + 11)]), a - 6, b + 1, A); p.append(bevel(o, .5, 2, 28))
    for s in (1, -1):
        q = pl(cr([(484, 260), (486, 254), (492, 251), (566, 243.6), (575, 244.6), (578.6, 251), (577, 259), (571, 263), (496, 270.6), (488, 269)], 1, .16), 14.6, 4, 1, A, s, .8); p.append(bevel(q, .5, 2, 28))
        for i in range(12): u = 499.6 + i * 6.05; v = 260 - i * .72; q = pl(pill((u, v - 5.4), (u + .4, v + 6), 2.1), 16.4, 2.4, .8, L, s, .8); p.append(q)
        bolt(490, 260.4, 14.6, 2.1, s, p, D); bolt(574, 253.6, 14.6, 2.1, s, p, D); p.append(lnC(T, [(474, 246), (572, 236.6)], s, H, .5, .0, 5))
    # flip sight and lamp box on the module rail
    q = cq([(479, 236), (479, 226), (481, 223.6), (483, 225), (485.6, 231), (485, 238)], 4.4, 4.4, .8, D, r=.6); p.append(bevel(q, .5, 2, 28)); q = cq([(487, 232), (490, 230), (512, 227.6), (516.6, 230), (513, 237.6), (507, 239.6), (490, 241.6)], 7.6, 7.6, 1, A, r=.8); p.append(bevel(q, .6, 2, 28))
    for s in (1, -1): p.append(disc(501.6, 234.6, 8.2, 1.4, 1, s, M['stl2'], 24))
    xt = b; o = lx(0, zc, [(xt + 3, 0), (xt + 3, 10), (xt, 11), (xt - 3, 11), (xt - 3, 9.8), (xt - 4.4, 9.8), (xt - 4.4, 11), (xt - 7, 11), (xt - 7, 9.8), (xt - 8, 9.8), (xt - 8, 10.6), (xt - 20, 7), (xt - 27, 5.2), (xt - 32, 4.8), (xt - 78, 4.8), (xt - 78, 5.4), (xt - 80, 6.6), (xt - 90, 6.6), (xt - 91.4, 5.4), (xt - 91.4, 0)], D, 80); p.append(o); p.append(bevel(xprism(hs([(7, zc - 6), (9, 56)]), a - 2, b + 6, H), .8, 2, 28)); p.append(xprism(hs([(4, zc - 2), (6, 55)]), xt - 60, xt - 70, H)); return J('Laser', p)
def build_rear():                                                                          # blue rear receiver cowl, steel band, bracket plates
    B, H, D, L = M['blu'], M['drk'], M['gud'], M['blh']; p = []; Y = 32
    sec = hs([(8, 70), (15, 68.6), (22, 62), (27.4, 52), (31.6, 40), (33, 28), (33, 12), (30.6, -4)]); Q = [(-600, 56)] + mx([(862, 244.6), (956, 217.4), (996, 212.4)], 17) + mx([(1002, 222), (1021, 222), (1021, 250), (1010, 257), (997, 264), (990, 282), (984, 303), (978, 308), (958, 310), (846, 322.4), (838, 305)], 31.6); o = skm(sec, Q, B); T0 = tree(o)
    RC = [(930, 245.4), (957, 234), (999, 229.6), (1004, 243), (960, 262), (953, 280.6), (934, 283.2)]; o = sink(o, T0, RC, 1.7, B); SLT = [(954, 316), (955.6, 290), (959.6, 278), (963, 275.6), (966, 280), (965, 287), (962, 293), (961, 316)]
    for s in (1, -1): o = cut(o, yprism(tri(mx(SLT, 32)), 20 if s > 0 else -60, 60 if s > 0 else -20, H))
    p.append(bevel(tidy(o), .9, 2, 26)); T = tree(p[-1])
    for s in (1, -1): p.append(txs('FNG-84', (884, 272), (920, 267.4), 33.0, s, M['yel'], 6.4, .8)); p.append(txs('LOT 014', (884, 283.6), (916, 279.4), 33.1, s, M['yel'], 6.4, .8)); p.append(lnC(T0, RC + RC[:1], s, L, .45, .12, 6))
    # steel band round the joint
    q = xprism(HS(2.2), -594.5, -609, D); q = cut(q, xprism([(-60, -1), (60, -1), (60, -40), (-60, -40)], -590, -630, D)); p.append(bevel(tidy(q), 1.0, 2, 28)); q = xprism(HS(.9), -591, -595, H); q = cut(q, xprism([(-60, 1), (60, 1), (60, -40), (-60, -40)], -590, -630, D)); p.append(q)
    for s in (1, -1): p.append(pl(cr([(851, 304), (859, 303), (858, 306), (853, 307)], 1, .1), 32.4, 1.4, .3, H, s, .2))
    # dark ramp up to the sight
    q = cq([(852, 237), (893, 218), (1000, 205), (1000, 230), (862, 246)], 11, 11, 1.4, M['blk'], r=.8); p.append(q); q = cq([(1018, 224), (1021, 220.6), (1030, 220), (1034, 228), (1031, 242), (1021, 246), (1018, 242)], 28, 28, 2, M['gr2'], r=1.4); p.append(bevel(q, 1, 2, 28)); return J('Rear', p)
def build_action():                                                                        # open rear action: dark plates, canister, brass fittings and hoses
    D, G, H, K, L, C, BR, ST = M['gud'], M['gun'], M['drk'], M['blk'], M['stl'], M['cop'], M['bra'], M['stl2']; p = []; R2 = M['gr2']
    q = cq([(998, 226), (1034, 220), (1066, 213.6), (1084, 215), (1087, 232), (1075, 237), (1068.6, 246), (1067, 278), (1046, 285), (1046, 312), (962, 322), (966, 300), (990, 268), (1010, 250)], 19, 19, 4, D, r=1); p.append(bevel(q, .9, 2, 28)); T1 = tree(p[-1])
    q = cq([(1030, 214), (1060, 210.6), (1180, 201.6), (1193, 210), (1190, 243), (1171, 245), (1165, 232.6), (1135, 229), (1128, 232.4), (1077, 238), (1066, 234)], 16, 16, 4.5, R2, r=1); p.append(bevel(q, .9, 2, 28)); T2 = tree(p[-1]); q = cq([(1153, 202), (1157, 199.4), (1170, 196.6), (1178, 197), (1179.6, 200), (1176, 206), (1154, 209)], 9, 9, 1.6, D, r=1); p.append(bevel(q, 1, 2, 28))
    p.append(cq([(1040, 262), (1140, 259), (1168, 236), (1192, 240), (1190, 300), (1040, 316)], 9, 9, 1, K, r=1))
    LB = [(958, 345), (968, 316), (1046, 304), (1190, 288), (1194, 322), (1172, 326.6), (1118, 331), (1040, 337)]; q = cq(LB, 24.6, 24.6, 4.5, D, r=1); 
    for s in (1, -1): q = cut(q, yprism(tri(mx([(999, 318), (1120, 304), (1120, 313), (999, 329)], 24.6)), 23 if s > 0 else -60, 60 if s > 0 else -23, K)); q = cut(q, yprism(tri(mx([(977, 318), (988, 315), (990, 320), (984, 331), (977, 332)], 24.6)), 19 if s > 0 else -60, 60 if s > 0 else -19, H))
    p.append(bevel(tidy(q), 1.0, 2, 28)); T = tree(p[-1])
    q = cq([(1166, 292), (1160, 296), (1185, 285), (1240, 276), (1262, 262), (1300, 258), (1300, 300), (1200, 330), (1176, 326)], 17, 17, 4, D, r=1); p.append(q)
    for s in (1, -1):
        for i in range(3): p.append(lnC(T, [(1000, 320.6 + i * 3), (1118, 306.4 + i * 3)], s, R2, .9, .1, 5))
        q = pl(cr([(1138, 306), (1160, 301.4), (1163, 304), (1163, 313), (1160, 316), (1138, 319)], 1, .08), 26.4, 2.6, .8, R2, s, .6); p.append(bevel(q, .5, 2, 28)); p.append(lnC(T2, [(1078, 217), (1180, 207)], s, H, .7, .0, 5))
        q = pl([(1115, 217), (1130, 215.6), (1140, 230), (1116, 231)], 17.4, 2, .5, D, s, .5); p.append(q); p.append(disc(1180, 220, 17, 7.4, 2, s, K, 40)); p.append(disc(1180, 220, 18.4, 2.2, 2, s, ST, 28))
        q = pl([(1034, 227), (1062, 219), (1070, 216), (1080, 216), (1083, 220), (1072, 221), (1036, 230.6)], 20.4, 2, .5, M['lgt'], s, .5); p.append(bevel(q, .5, 2, 28)); p.append(lnC(T1, [(1045, 285), (1046, 306)], s, H, .5, .0, 4))
        y = 20; P_ = lambda L, r, m, n=16: p.append(pipe(smooth_([(u, v, y_) for u, v, y_ in L], 2), r, m, s, n))
        def ringed(a, b, r, m, k): p.append(mat(lathe3(mir(Q3_(*a), s), mir(Q3_(*b), s), [(0, 0), (0, r * .9)] + [q for i in range(k) for q in ((i / k + .02, r * .86), (i / k + .06, r), ((i + 1) / k - .06, r), ((i + 1) / k - .02, r * .86))] + [(1, r * .9), (1, 0)], m, 24), m))
        # front line: elbow, coupling, bent pipe, bottle
        ringed((1058, 238, 23), (1059, 256, 24), 7.4, BR, 2); p.append(disc(1043, 242, 22, 4.6, 6, s, C, 28)); P_([(1040, 243, 22), (1048, 240, 23), (1057, 240, 23)], 3.6, C); P_([(1058, 252, 24), (1054, 262, 25), (1044, 268, 25), (1036, 270, 25)], 6.0, BR); ringed((1042, 268.6, 25), (1016, 272.6, 25), 7.2, BR, 3)
        P_([(1018, 272.6, 25), (1004, 274, 25), (994, 281, 25), (989, 292, 25), (987, 303, 24)], 4.4, ST); P_([(987, 300, 24), (985, 308, 23), (980, 316, 20)], 5.0, C); ringed((989, 304, 23), (1040, 297, 23), 8.0, L, 3)
        # canister
        p.append(mat(lathe3(mir(Q3_(1082, 253.4, 15), s), mir(Q3_(1150, 246.6, 15), s), [(0, 0), (0, 4), (.03, 7.4), (.09, 10.2), (.2, 11.2), (.36, 11.2)], C, 56), C)); p.append(mat(lathe3(mir(Q3_(1082, 253.4, 15), s), mir(Q3_(1150, 246.6, 15), s), [(.34, 0), (.34, 11.4), (.36, 11.6), (.80, 11.6), (.815, 11.3), (.815, 0)], L, 56), L)); p.append(mat(lathe3(mir(Q3_(1082, 253.4, 15), s), mir(Q3_(1150, 246.6, 15), s), [(.82, 0), (.82, 11.2), (.88, 10.6), (.95, 8), (1, 4.6), (1, 0)], C, 56), C))
        P_([(1064, 253.6, 15), (1074, 254, 15), (1086, 253, 15)], 4.2, C); p.append(disc(1086, 253, 15, 4, 3, s, ST, 24)); p.append(disc(1074, 248, 14, 4, 4, s, C, 24))
        # twin hoses
        P_([(1150, 245, 15), (1158, 250, 18), (1158, 260, 20), (1148, 270, 21), (1130, 275.6, 21), (1110, 277.6, 21)], 5.0, M['hos']); ringed((1114, 277.4, 21), (1088, 279.6, 21), 7.6, BR, 3); P_([(1092, 279.4, 21), (1078, 281.6, 21), (1071, 288, 21), (1069, 296, 20)], 4.8, BR)
        P_([(1180, 232, 12), (1178, 244, 15), (1171, 266, 20), (1160, 284, 22), (1148, 294, 23), (1132, 299, 23), (1114, 301.6, 23)], 5.0, M['hos']); ringed((1118, 301.4, 23), (1094, 304.6, 23), 7.2, BR, 2); P_([(1098, 304.4, 23), (1086, 304, 23), (1074, 299, 22), (1070, 293, 20)], 6.8, BR)
        for u, v in ((1131, 286),): bolt(u, v, 11, 2.2, s, p, ST)
    return J('Action', p)
def Q3_(u, v, y): q = CAM.at_y(u, v, y); return at3(q[0], y, q[1])
def build_stock():
    B, D, G, H, L, R2, K = M['blu'], M['gud'], M['gun'], M['drk'], M['blh'], M['gr2'], M['rub']; p = []
    sq_ = hs([(6, 64), (12.4, 62), (17, 57), (20.4, 49), (20.4, 34), (15.6, -4)]); o = skm(sq_, mx([(1186, 203), (1190, 197), (1212, 196)], 13) + mx([(1216, 217), (1213, 238), (1203, 266), (1200, 278), (1180.6, 281), (1188, 240), (1190, 218)], 19), B); p.append(bevel(tidy(o), 1.0, 2, 28)); T = tree(p[-1])
    for s in (1, -1): p.append(lnC(T, [(1191, 222), (1193, 217), (1190, 206)], s, L, .5, .05, 5)); p.append(lnC(T, [(1203, 262), (1212, 238), (1214, 218)], s, L, .5, .05, 5))
    tb = lambda r, e=0: hs([(r * math.sin(math.radians(a)), 23 + r * math.cos(math.radians(a))) for a in range(4, 97, 8)] + [(r * .97, 14), (r * .9, 7 - e)]); Q = mx([(1212, 190), (1215, 216), (1221, 236), (1232, 254), (1300, 246.4), (1306, 190)], 19); o = skm(tb(19.6), Q, B); p.append(bevel(tidy(o), .9, 2, 30)); T1 = tree(p[-1]); p.append(xprism(tb(17), -990, -1140, H))
    p.append(xprism(tb(18.8), Xp(1300, 235, 19), Xp(1316, 235, 19), M['gr2']))
    bs = hs([(22 * math.sin(math.radians(a)), 23 + 22.6 * math.cos(math.radians(a))) for a in range(4, 90, 8)] + [(23.6, 18), (23.6, 4), (17.8, -48), (16, -54)]); Q = mx([(1272, 212), (1274, 190), (1336, 190), (1346, 222), (1347, 240), (1340, 270), (1340, 305), (1336, 316.6), (1326, 317.6), (1321.6, 300), (1318.6, 272), (1316, 267.4), (1301.6, 266.6), (1300, 249), (1309, 240), (1312, 230), (1307, 221), (1293, 214)], 21); o = skm(bs, Q, B); p.append(bevel(tidy(o), 1.2, 3, 28)); T2 = tree(p[-1])
    bs2 = hs([(20.4 * math.sin(math.radians(a)), 23 + 20.4 * math.cos(math.radians(a))) for a in range(4, 90, 8)] + [(22.6, 18), (22.6, 4), (18, -44), (16, -54)]); Q = mx([(1330, 190), (1345, 190), (1355.6, 224), (1355.6, 231), (1344, 268), (1338, 272), (1343, 240), (1342, 222)], 18); o = skm(bs2, Q, K); p.append(bevel(tidy(o), 2.0, 3, 28))
    for s in (1, -1): q = disc(1336, 273.4, 23, 6.6, 6, s, G, 48); p.append(bevel(q, .8, 2, 28)); p.append(lnC(T2, [(1302, 247), (1312, 235), (1310, 224), (1296, 215)], s, L, .5, .05, 6)); p.append(lnC(T1, [(1233, 252.6), (1297, 246)], s, L, .6, .1, 5))
    q = cq([(1201, 268), (1220, 259), (1296, 251), (1298, 262.6), (1202, 279)], 16.4, 16.4, 4, R2, r=1); p.append(bevel(q, 1, 2, 28)); q = cq([(1172, 284), (1200, 276), (1318, 264), (1324, 320), (1318, 330), (1230, 350), (1206, 330), (1180, 326)], 14.6, 14.6, 4.5, D, r=1); p.append(bevel(q, 1, 2, 28)); T3 = tree(p[-1])
    for s in (1, -1): q = mat(_cyl(at3(*(lambda a: (a[0], s * 17, a[1]))(CAM.at_y(1176, 284.6, 17))), at3(*(lambda a: (a[0], s * 17, a[1]))(CAM.at_y(1218, 279, 17))), 5, G), G); p.append(q); p.append(disc(1224, 279.6, 17, 4.4, 5, s, M['stl2'], 32)); p.append(disc(1228, 293, 15.4, 1.8, 1.4, s, H, 20)); p.append(disc(1181, 299, 17.6, 1.8, 1.4, s, H, 20))
    # blue side panel
    P3 = [(1215, 306), (1230, 301.6), (1238, 297), (1244, 288), (1252, 280), (1312, 271), (1316, 273), (1322, 317), (1319, 327), (1291, 340), (1242, 366), (1236, 367), (1228, 355), (1208, 344), (1212, 330)]; q = xprism(hs([(17, 4), (19.6, -2), (20.4, -14), (19.6, -40), (16, -92)]), -980, -1160, B); q = cut(q, yprism(tri(mx(P3, 19.6)), -60, 60, B), op='INTERSECT')
    for W in (pill((1246.6, 304), (1246, 311.4), 2.2), pill((1245, 324), (1242, 351), 2.4)):
        for s in (1, -1): q = cut(q, yprism(tri(mx(W, 19.6)), 15 if s > 0 else -60, 60 if s > 0 else -15, H))
    p.append(bevel(tidy(q), .9, 2, 28)); T4 = tree(p[-1])
    for s in (1, -1):
        for L_ in ([(1255, 290), (1253, 318), (1250, 357)], [(1258, 289.6), (1256, 318), (1253, 356)], [(1296, 284), (1294, 312), (1290, 339)], [(1258, 289), (1316, 280)]): p.append(lnC(T4, L_, s, M['bld'], .6, .0, 6))
        for q_, r, m, y in ((pill((1199, 326), (1226, 319.4), 16.4), 0, H, 21.6), (pill((1199, 326), (1226, 319.4), 14.6), 0, G, 24)): q = pl(q_, y, 6, 1, m, s, 1); p.append(bevel(q, .7, 2, 28))
        for c in ((1198, 324), (1224, 319.6)): p.append(disc(*c, 24.4, 5.6, 1, s, R2, 40)); p.append(disc(*c, 24.8, 1.7, 1, s, H, 20))
    return J('Stock', p)
def build_frame():                                                                         # skeleton lower: dark spine and grip, blue thumbhole shell, trigger loop
    B, D, G, H, L, R2, K = M['blu'], M['gud'], M['gun'], M['drk'], M['blh'], M['gr2'], M['blk']; p = []
    TH = [(1062, 336.6), (1110, 330.6), (1113, 344), (1114, 360), (1109, 376), (1096, 387), (1076, 394), (1056, 385), (1048.6, 371), (1048, 356), (1053, 345)]
    F1 = [(1000, 406), (1018, 404), (1030, 392), (1076, 404), (1104, 398), (1130, 380), (1150, 330), (1206, 322), (1236, 360), (1290, 340), (1322, 318), (1336, 317), (1335, 340), (1329, 400), (1322, 412), (1312, 414), (1303, 407), (1301, 394), (1296, 360), (1202, 400), (1112, 440), (1096, 466), (1072, 530), (1046, 527), (1032, 511), (1027, 493), (1013, 488)]; o = cq(sil(F1, 12, lambda u, v: u < 1040 and v > 400), 14, 14, 5, D, r=1.2)
    for W in (cr([(1229, 377), (1231, 370), (1264, 358), (1267, 361), (1265, 367), (1231, 381)], 1, .06), cr([(1277, 355), (1279, 351), (1288, 347.6), (1290, 350), (1288, 354), (1279, 359)], 1, .06), pill((1202, 379.6), (1198, 393), 3.4)): o = cut(o, yprism(tri(mx(W, 14)), -40, 40, H))
    for W in ([(1300, 361), (1303, 357), (1308, 356), (1312, 362), (1317, 404), (1313, 408), (1306, 403), (1304, 394)], [(1040, 494), (1060, 491), (1063, 495), (1055, 516), (1044, 516)]):
        for s in (1, -1): o = cut(o, yprism(tri(mx(cr(W, 1, .06), 14)), 8 if s > 0 else -60, 60 if s > 0 else -8, M['chr']))
    o = cut(o, yprism(tri([(a + (a - Xp(1080, 362, 18)) * .1, b + (b - Zp(1080, 362, 18)) * .1) for a, b in mx(sil(TH, 16, lambda u, v: max(cl((u - 1080) / 12), cl((v - 366) / 12))), 18)]), -40, 40, H)); p.append(bevel(tidy(o), 1.6, 3, 28)); T = tree(p[-1])
    q = slab_free([((1010.6, 401), (1030, 398), 13.6), ((1014.6, 430), (1033, 430), 14.8), ((1018.6, 455), (1036, 455), 14.8), ((1023, 487), (1042, 487), 14)], 3.4, M['gu3']); p.append(q)
    BG = [(1018, 358), (1029, 353), (1037, 342), (1062, 336), (1110, 330), (1166, 325.6), (1178, 338), (1186, 352), (1186, 364), (1178, 382), (1160, 392), (1098, 420), (1090, 432), (1082, 448), (1077, 452), (1042, 457.6), (1037.4, 447), (1032.4, 410), (1035, 404), (1031, 388), (1016, 386), (1020, 372)]; o = skm(hs(spl_([(12, 0), (17.6, -40), (18.8, -80), (17.6, -110), (14.6, -170)], 8)), mx(BG, 18), B); xb = Xp(1044, 400, 18); o = cut(o, xprism([(-13, 60), (13, 60), (13, -260), (-13, -260)], 0, xb, D)); p.append(cq(sil([(1019, 360), (1030, 354), (1034, 346), (1031, 356), (1028, 366), (1032, 380), (1044, 394), (1056, 440), (1041, 452), (1034, 410), (1034, 392), (1018, 384)], 12, lambda u, v: cl((1048 - u) / 8)), 13.2, 13.2, 1, D, r=.6)); o = cut(o, yprism(tri(mx(sil(TH, 16, lambda u, v: max(cl((u - 1080) / 12), cl((v - 366) / 12))), 18)), -40, 40, B)); T0 = tree(o); o = flare(o, cr(sil(TH, 16, lambda u, v: max(cl((u - 1080) / 12), cl((v - 366) / 12))), 1, .1), 18.4, 6, 8, B, k=6); p.append(bevel(tidy(o), 1.0, 2, 30))
    for s in (1, -1):
        for u, v in ((1199, 361), (1316, 344), (1075.6, 477), (1065.6, 516)): bolt(u, v, 14, 2.6, s, p, G)
        for W in ([(1229, 377), (1231, 370), (1264, 358), (1267, 361), (1265, 367), (1231, 381), (1229, 377)], [(1277, 355), (1279, 351), (1288, 347.6), (1290, 350), (1288, 354), (1279, 359), (1277, 355)]): p.append(pl(W[:-1], 14, .7, .1, H, s, .1))
    # magazine well lip
    q = cq(sil([(1042, 526), (1068, 531), (1086, 500), (1104, 452), (1114, 437), (1204, 396), (1206, 402), (1118, 446), (1104, 480), (1080, 538), (1068, 545), (1052, 540)], 15, lambda u, v: .45 * (u < 1062)), 16.6, 16.6, 4, K, r=1); p.append(bevel(q, .8, 2, 28))
    # trigger loop
    OU = [(940, 354), (960, 341), (1044, 333), (1040, 344), (1024, 352), (1020, 372), (1013, 390), (1002, 399), (986, 405), (978, 421), (961, 428), (945, 428), (932, 417), (925, 400), (925, 380), (931, 366)]; IN = [(942, 358), (961, 354), (996, 350), (1004, 362), (1001, 376), (990, 385), (967, 389), (957, 397), (949, 406), (938, 409), (931, 401), (930, 385), (934, 372)]
    o = cq(OU, 13.6, 13.6, 3.4, D, r=1.2); o = cut(o, yprism(tri(mx(cr(sil(IN, 12, lambda u, v: .55 * max(cl((u - 950) / 15), cl((v - 392) / 8))), 1, .06), 13.6)), -40, 40, H)); p.append(bevel(tidy(o), 1.4, 3, 28)); q = cq([(1018, 338), (1042, 332), (1040, 341), (1020, 343)], 20, 20, 1, K, r=.8); p.append(q)
    for s in (1, -1): bolt(1028, 337, 20, 2.4, s, p, G)
    return J('Frame', p)
def build_trigger():
    q = cq([(966, 351), (999, 348), (1000, 354)] + spl_([(996, 362), (990, 372), (980, 384)], 3) + [(976, 386), (966, 384)], 5, 5, 1.4, M['blk'], r=1); 
    p = [bevel(q, 1.0, 3, 28)]
    for s in (1, -1):
        for i in range(4):
            for j in range(3): p.append(disc(970 + i * 5.4 - j * 1.2, 357 + j * 6.4 - i * .6, 5.2, .7, .5, s, M['drk'], 10))
    return J('Trigger', p)
def build_mag():
    D, G, H, L, R2, K = M['gud'], M['gun'], M['drk'], M['lgt'], M['gr2'], M['chr']; p = []
    MP = [(1112, 452), (1118, 443), (1202, 400), (1208, 401), (1213, 409), (1215, 478), (1222, 483), (1233, 486), (1235, 497), (1222, 540), (1212, 560), (1200, 566), (1164, 562), (1079, 540), (1078, 535), (1098, 488)]; sec = hs([(15, -100), (17.4, -112), (18.8, -170), (19.4, -230), (16.4, -290)]); o = skm(sec, mx(MP, 18), D); T0 = tree(o)
    o = sink(o, T0, cr([(1119, 452), (1196, 411), (1200, 414), (1202, 486), (1206, 495), (1230, 497), (1218, 538), (1208, 557), (1200, 560), (1090, 533)], 1, .05), 1.2, M['gu3']); p.append(bevel(tidy(o), 3.4, 2, 28)); T = tree(p[-1])
    HX = [[(1113, 479), (1127, 470), (1129, 474), (1119, 508), (1114, 511), (1102, 507)], [(1136, 455), (1152, 444), (1155, 448), (1148, 500), (1141, 518), (1126, 514), (1134, 490)], [(1159, 493), (1174, 494), (1177, 499), (1166, 524), (1160, 525), (1150, 520)], [(1185, 498), (1199, 500), (1201, 505), (1190, 530), (1185, 532), (1174, 527)]]
    for W in HX:
        for q in fp(T, cr(W, 1, .08), -.6, .5, K): p.append(q)
        c = (sum(a[0] for a in W) / len(W), sum(a[1] for a in W) / len(W)); S_ = [(c[0] + (a[0] - c[0]) * .86, c[1] + (a[1] - c[1]) * .9) for a in W]
        for i in range(-9, 10):
            for j in range(-9, 10):
                u, v = c[0] + i * 5.6 + (2.8 if j % 2 else 0), c[1] + j * 4.9
                if inside((u, v), S_):
                    p += fp(T, [(u + 2.85 * math.sin(math.radians(a)), v + 2.95 * math.cos(math.radians(a))) for a in range(0, 360, 60)], -.3, .95, G)
    for W in ([(1108, 541), (1116, 537), (1128, 540), (1129, 545), (1124, 552), (1108, 547)], [(1135, 549), (1143, 544), (1155, 547), (1157, 552), (1150, 559), (1134, 554)], [(1161, 556), (1168, 550), (1179, 552), (1181, 557), (1176, 563), (1160, 561)]): p += fp(T, W, -.7, .4, K)
    for s in (1, -1):
        p.append(lnC(T, [(1108, 541), (1112, 523), (1118, 522), (1184, 538), (1188, 543), (1184, 560)], s, R2, .6, .1, 6)); p.append(lnC(T, [(1118, 446), (1202, 403)], s, L, 1.4, .3, 6)); p.append(lnC(T, [(1204, 412), (1205, 484), (1210, 492), (1230, 493)], s, H, .6, .0, 6)); p.append(lnC(T, [(1207, 535), (1204, 545), (1206, 528), (1213, 526), (1211, 538), (1206, 546)], s, L, .45, .2, 6))
    q = cq([(1204, 460), (1215.6, 463), (1217, 470), (1204, 475)], 4, 4, 1, H, r=.6); p.append(q); return J('Mag', p)
def inside(q, P):
    c = False
    for i in range(len(P)):
        a, b = P[i], P[i - 1]
        if (a[1] > q[1]) != (b[1] > q[1]) and q[0] < (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1]) + a[0]: c = not c
    return c

def build_lower():                                                                         # blue lower handguard, palm swell and front hook
    B, D, G, H, L, R2, K = M['blu'], M['gud'], M['gun'], M['drk'], M['blh'], M['gr2'], M['blk']; p = []
    LS = hs([(22, -8), (26.6, -20), (28.4, -32), (26.6, -44), (20.6, -51.6), (14, -56)]); P1 = [(526, 404), (616, 394.6), (636, 370), (650, 367.4), (800, 348.8), (886, 338.4), (955, 334), (963, 328), (954, 350), (916, 367), (891, 371), (872, 362), (808, 370), (806, 386), (799, 395), (745, 402), (580, 426), (534, 428), (528, 420)]
    o = skin_(LS, P1, 27, B); xn = Xp(526, 404, 10); zz = [(xn + .5, 9), (xn - 4, 17), (xn - 14, 24), (xn - 30, 29), (-900, 31)]; o = cut(o, zpr(zz + [(x, -y) for x, y in zz[::-1]], -90, 20, B), op='INTERSECT'); T0 = tree(o)
    for s in (1, -1): o = cut(o, yprism(tri(mx(pill((819, 357.4), (872, 349.6), 2.8), 27.6)), 25 if s > 0 else -60, 60 if s > 0 else -25, R2))
    p.append(bevel(tidy(o), .9, 2, 26)); T = tree(p[-1])
    for s in (1, -1):
        for L_ in ([(591.4, 398), (592.4, 408), (591.6, 417)], [(628, 381.4), (710, 370.6), (793, 359.4), (808, 369.6)], [(808, 369.6), (806.6, 385), (799, 394)]): p.append(lnC(T, L_, s, H, .55, .0, 7))
        bolt(538.6, 411, 24, 3.2, s, p, G); q = pl(cr([(551, 406), (556, 403.6), (562, 404), (562, 409), (556, 412), (551, 410)], 1, .2), 25.4, 1, .2, H, s, .1); p.append(q)
    q = xprism(hs([(15, -50), (13, -56.4), (10, -57)]), Xp(574, 425, 15), Xp(748, 402, 15), K); p.append(bevel(q, .7, 2, 28))
    # palm swell behind the seam
    PS = [(806, 368), (872, 360), (890, 368), (918, 364), (944, 352), (932, 368), (927, 385), (925, 398), (906, 404), (884, 401), (800, 395)]; o = skin_(hs(spl_([(24, -18), (28, -30), (28.6, -44), (25, -57), (17, -68), (9, -74)], 4)), PS, 27, B); p.append(bevel(tidy(o), 1.2, 3, 28))
    HK = spl_([(884, 397), (889, 412), (896, 429), (907, 444), (923, 455.6), (944, 462)], 3)[:-1] + [(944, 462), (977, 457.6), (982, 450), (977, 427), (973, 424.4), (960, 428.4), (945, 428), (932, 417), (925, 400), (925, 384), (931, 366), (942, 354), (916, 364), (900, 380)]; o = skm(hs(spl_([(27, -36), (28, -60), (26.6, -90), (23, -120), (18, -140)], 4)), mx(HK, 25), B); p.append(bevel(tidy(o), 3.2, 4, 34)); T2 = tree(p[-1])
    for s in (1, -1): h = CAM.at_y(948, 440.6, 22); bolt(948, 440.6, 23.6, 3.6, s, p, G); bolt(914, 372.6, 27.6, 2.8, s, p, G)
    # steel bracket plates
    BP = [(884, 339.6), (894, 336), (907, 321), (913, 315.6), (916, 318), (919, 333), (931, 331.4), (937, 315), (941, 312.6), (947, 328.6), (955, 329), (953, 335.6), (889, 346.6)]
    for s in (1, -1): q = pl(BP, 29.6, 3, .6, M['lgt'], s, .5); p.append(bevel(q, .5, 2, 28)); bolt(909.6, 339, 29.8, 2.4, s, p, G); bolt(937, 334.6, 29.8, 2.4, s, p, G)
    p.append(xprism(hs([(24, 4), (24, -34)]), Xp(886, 338, 28), Xp(958, 335, 28), H)); return J('Lower', p)
def build_sight():                                                                         # boxy digital sight: notched hood, open tunnel, light strips, mount
    B, D, G, H, L, R2, K = M['blu'], M['gud'], M['gun'], M['drk'], M['blh'], M['gr2'], M['blk']; p = []; zc = 104
    fr = [(20, 135.4), (36, 116.7), (40.6, 93.5), (22, 71.3), (-31, 72.2), (-35, 81.3), (-27, 93.9), (-36, 116.3), (-22, 135.4)]; tun = lambda e=0: hs([(13 + e, 126 + e), (25.6 + e, 113), (25.6 + e, 92), (15 + e, 81 - e)]); xf = -663; hole = lambda a, b, m, e=0: xprism(tun(e), a, b, m)
    o = xprism(fr, xf, xf - 15, B); ff = [(17.6, 132.6), (32.6, 115.6), (37, 94), (20, 74.4), (-28.6, 75), (-31.4, 81.6), (-23.4, 94), (-32.6, 115.2), (-19.4, 132.6)]; o = cut(o, xprism(ff, xf + 6, xf - 10, M['tdk'])); o = cut(o, hole(xf + 9, xf - 40, H)); p.append(bevel(tidy(o), .9, 2, 26))
    o = xprism(hs([(19, 122 + 8), (30, 114), (30, 90), (19, 78)]), xf - 4, xf - 9, M['tdk']); o = cut(o, hole(xf + 9, xf - 40, H, 1.4)); p.append(o)
    ms = hs([(20, 136), (34.6, 118), (34.6, 86), (27, 73)]); P = mx([(942, 100), (1066, 100), (1073, 124.6), (1080, 131), (1084, 138), (1081.6, 164)], 31) + mx([(1033, 167), (1001, 196), (1000, 204), (999, 208), (940, 217), (938, 160)], 33); o = skm(ms, [(min(x, xf - 15.6), z) for x, z in P], B); o = cut(o, hole(xf + 9, -1000, H)); p.append(bevel(tidy(o), 1.0, 2, 26)); T = tree(p[-1]); p.append(cut(xprism(hs([(18, 131), (32, 116), (32, 88), (24, 76)]), xf - 13, xf - 18, H), hole(xf + 9, -1000, H)))
    o = cq([(1000, 194), (1034, 164), (1083, 161), (1082, 185), (1034, 189), (1022, 196), (1016, 208), (1013, 224), (996, 224)], 30.4, 30.4, 3.6, R2, r=1); o = cut(o, hole(xf, -1000, H)); p.append(bevel(tidy(o), .9, 2, 28)); T1 = tree(p[-1])
    q = cq([(1018, 184), (1080, 180), (1078, 198), (1068, 206), (1018, 208)], 19, 19, 2, K, r=1); q = cut(q, hole(xf, -1000, H)); p.append(bevel(tidy(q), .9, 2, 28))
    for a, b, e, m in ((-826, -833, -1.4, K), (-833, -846, 0, D)): o = xprism(hs([(17.4 + e, 129.6 + e), (29.4 + e, 122), (29.6 + e, 84), (20 + e, 76 - e)]), a, b, m); o = cut(o, hole(xf, -1000, H)); p.append(bevel(tidy(o), 1.4 if m is D else .5, 3, 28))
    for s in (1, -1):
        GLW.append(pl([(953, 200.6), (992, 195.6), (992, 199), (953, 204.4)], 34.4, 1.2, .2, M['cya'], s, .2)); 
        for i in range(12): p.append(pl([(955.6 + i * 3.1, 200), (956.2 + i * 3.1, 200), (956.2 + i * 3.1, 204), (955.6 + i * 3.1, 204)], 34.8, .5, .1, M['tdk'], s, .05))
        GLW.append(pl([(1006.6, 180), (1031, 158.4), (1033.4, 161.6), (1009, 183)], 35, 1.2, .2, M['cya'], s, .2)); p.append(pl([(1005, 180), (1031, 156.6), (1035, 161.6), (1008.6, 185)], 34.8, 1, .2, M['tdk'], s, .1))
        p.append(lnC(T, [(943, 140), (949, 154)], s, H, 1.1, .0, 4)); p.append(lnC(T, [(940, 160), (980, 156), (1000, 149), (1022, 142.4), (1082, 137.4)], s, L, .45, .1, 8)); q = pl(cr([(942, 185), (953, 183.4), (955.6, 187), (954, 198), (942, 199.6)], 1, .1), 35.4, 1.6, .5, B, s, .5); p.append(bevel(q, .4, 2, 28)); p.append(lnC(T, [(947, 207), (942, 215)], s, H, 1, .0, 3))
        q = pl([(1058, 171.6), (1073, 170.4), (1072, 178), (1058, 179.4)], 30.8, .9, .3, D, s, .3); p.append(q); p.append(lnC(T1, [(1018, 187), (1015, 196)], s, H, 1.2, .0, 3)); p.append(disc(1009.6, 213, 31, 1.6, 1.2, s, M['stl'], 20)); p.append(disc(1012, 202, 31, 1.4, 1, s, H, 20))
        q = mat(_cyl(at3(*(lambda a: (a[0], s * 20, a[1]))(CAM.at_y(1044, 213, 20))), at3(*(lambda a: (a[0], s * 20, a[1]))(CAM.at_y(1076, 209.4, 20))), 5.4, M['stl']), M['stl']); p.append(q); p.append(disc(1045, 204, 21, 2.4, 3, s, M['stl2'], 24))
    p.append(bevel(xprism(hs([(14, 82), (17, 72), (17, 64)]), -700, -840, K), 1, 2, 28))
    GPN.append(xprism(tun(.4), xf - 14, xf - 14.8, M['lens'])); GPN.append(xprism(tun(.4), -840, -840.8, M['lens'])); OPX['x'] = -840; OPX['c'] = (0, zc)
    c = lambda r, y0=0, z0=zc, a=0, b=360: [(xf - 13.4, y0 + r * math.cos(math.radians(a + (b - a) * i / 48)), z0 + r * math.sin(math.radians(a + (b - a) * i / 48))) for i in range(49)]
    GLW.append(one(c(12), .45, M['cya'], 6))
    for a, b in (((-20, 0), (-10, 0)), ((10, 0), (20, 0)), ((0, -18), (0, -6)), ((-8, -14), (8, -14))): GLW.append(one([(xf - 13.4, a[0], zc + a[1]), (xf - 13.4, b[0], zc + b[1])], .4, M['cya'], 5))
    for s in (1, -1): GLW.append(one([(xf - 13.4, s * 22, zc - 3), (xf - 13.4, s * 22, zc + 9), (xf - 13.4, s * 12, zc + 19.6), (xf - 13.4, s * 6, zc + 19.6)], .4, M['cya'], 5))
    return J('Sight', p)
def build_bipod():                                                                         # forward-swept bipod: hinge, telescoping legs, tilted pads
    L_, D, G, H, R2, K = M['leg'], M['gud'], M['gun'], M['drk'], M['gr2'], M['blk']; p = []; hy = 21; hx, hz = CAM.at_y(539, 443, hy + 8)
    p.append(bevel(xprism(hs([(21, -48), (21, hz - 2), (15, hz - 9)]), hx - 4, hx - 26, K), 1.2, 2, 28)); fx_, fz = CAM.at_y(333, 580, 50); up = (.36, 0, .93)
    for s in (1, -1):
        q = disc(539, 443, hy + 8, 9.4, 9, s, R2, 56); p.append(bevel(q, .9, 2, 28)); p.append(disc(541, 443.6, hy + 9, 4.6, 2, s, G, 40)); p.append(disc(542, 443.8, hy + 9.4, 2.2, 1, s, H, 24))
        A = (hx, s * hy, hz); Bq = (fx_, s * 47, fz); t = lambda k: tuple(A[i] + (Bq[i] - A[i]) * k for i in range(3))
        q = beam(t(0), t(.62), 11, 15.6, L_, up); p.append(bevel(q, .5, 2, 28)); q = beam(t(.545), t(.985), 14, 19.4, L_, up); p.append(bevel(q, .7, 2, 28)); p.append(beam(t(.985), t(1.06), 9, 13, K, up)); 
        d = [Bq[i] - A[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in d)); d = [a / n for a in d]
        for k, w in ((.17, 15), (.44, 15)): a, b = t(k), t(k + .075); q = beam((a[0], a[1] + s * 4.2, a[2]), (b[0], b[1] + s * 4.2, b[2]), 3.6, 6.4, D, up); p.append(q)
        # tilted pad
        c = t(1.05); pu = (.42, 0, .91); w = lambda k, h: (c[0] + d[0] * k + pu[0] * h, c[1] + d[1] * k, c[2] + d[2] * k + pu[2] * h - 6)
        q = beam(w(-2, 0), w(4, 0), 20, 40, G, pu, .2); p.append(bevel(q, .8, 2, 28)); q = beam(w(3, 0), w(15, 0), 17, 31, M['rub'], pu, .3); p.append(bevel(q, 1.0, 2, 28))
        for i in range(9): h = -12 + i * 3; q = beam((w(14, h)[0], w(14, h)[1], w(14, h)[2]), (w(16, h)[0], w(16, h)[1], w(16, h)[2]), 14, 1.3, M['rub'], pu, .1); p.append(q)
    return J('Bipod', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('fgx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#53616f', '#495664', {'metal': 0.12, 'rough': 0.44, 'wear': '#8f9ca8', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5, 'patch': 0.03, 'pits': 0.1}), ('bld', '#33404e', '#2c3845', {'metal': 0.1, 'rough': 0.55, 'wear': '#6d8094', 'edge': 0.5, 'dirt': 0.4, 'patch': 0, 'pits': 0}), ('blh', '#8291a0', '#768594', {'metal': 0.2, 'rough': 0.45, 'wear': '#d8dfe5', 'edge': 0.2, 'patch': 0, 'pits': 0}), ('leg', '#6d7478', '#62696d', {'metal': 0.2, 'rough': 0.45, 'wear': '#aab4bb', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5, 'patch': 0.04}), ('gud', '#4a4a48', '#3f3f3e', {'metal': 0.45, 'rough': 0.48, 'wear': '#8c8a86', 'edge': 1.0, 'scratch': 0.5, 'dirt': 0.5, 'patch': 0.02}), ('gun', '#55554f', '#4b4b46', {'metal': 0.5, 'rough': 0.45, 'wear': '#a09c92', 'edge': 1.0, 'scratch': 0.5, 'dirt': 0.5}), ('gu3', '#4d504e', '#434644', {'metal': 0.45, 'rough': 0.42, 'wear': '#8f908c', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.5}), ('gr2', '#6a6b67', '#5f605c', {'metal': 0.45, 'rough': 0.42, 'wear': '#b0aea6', 'edge': 1.0, 'scratch': 0.5, 'dirt': 0.5}), ('lgt', '#8d8e8a', '#82837f', {'metal': 0.5, 'rough': 0.4, 'wear': '#c4c3bd', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('chr', '#2c2d2d', '#262727', {'metal': 0.15, 'rough': 0.6, 'wear': '#5a5a58', 'edge': 0.6, 'dirt': 0.4, 'patch': 0, 'pits': 0}), ('rub', '#242425', '#1f1f20', {'metal': 0.02, 'rough': 0.72, 'wear': '#474747', 'edge': 0.4, 'patch': 0, 'pits': 0}), ('blk', '#1b1c1d', '#161718', {'metal': 0.3, 'rough': 0.55, 'wear': '#444547', 'edge': 0.6}), ('drk', '#0c0c0d', '#090a0a', {'metal': 0, 'rough': 0.9, 'wear': '#1c1c1d', 'edge': 0.2}), ('stl', '#8e8c86', '#807e78', {'metal': 0.85, 'rough': 0.3, 'wear': '#d0cdc6', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.3}), ('stl2', '#a4a6a8', '#969899', {'metal': 0.85, 'rough': 0.28, 'wear': '#dfe1e2'}), ('hos', '#7d838c', '#737982', {'metal': 0.35, 'rough': 0.36, 'wear': '#a8adb5', 'edge': 0.3}), ('bra', '#8f7d57', '#7f6e4c', {'metal': 0.75, 'rough': 0.36, 'wear': '#dcc794', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.4}), ('cop', '#725145', '#61453b', {'metal': 0.8, 'rough': 0.34, 'wear': '#d79a76', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.4}), ('gyd', '#4e4e4c', '#444443', {'metal': 0.4, 'rough': 0.45, 'wear': '#8a8884', 'edge': 0.7}), ('tea', '#3f7f93', '#377286', {'metal': 0.1, 'rough': 0.35, 'wear': '#7fb4c4', 'edge': 0.4, 'patch': 0}), ('h0', '#736666', '#645b6f', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h1', '#625a70', '#515374', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h2', '#505275', '#4d5274', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h3', '#4e5373', '#545770', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h4', '#555870', '#62626f', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h5', '#64636f', '#726e6e', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h6', '#75706e', '#8a7f6f', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h7', '#8c8170', '#99896f', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h8', '#9a896e', '#9f8a6c', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h9', '#a08a6c', '#815a4f', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h10', '#7d5852', '#5b4d68', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('h11', '#594d69', '#4c5074', {'metal': 0.8, 'rough': 0.32, 'wear': '#c2b8ac', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('yel', '#d6cc84', '#cbc178', {'metal': 0, 'rough': 0.55, 'wear': '#b8ae70', 'edge': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e5e8', '#d9dde0', {'metal': 0, 'rough': 0.5, 'wear': '#b9bec2', 'edge': 0.1, 'scratch': 0.15, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('bed', '#b6b9b7', '#a3a6a4', {'metal': 0.6, 'rough': 0.42, 'dirt': 0.15}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 99700 + i, **k)
    energy('cya', '#1fe9e6', 1.1); energy('tgl', '#1d5c60', .5); energy('tdk', '#12393d', .35); M['hol'] = simple('fgx_frs_hol', '#7fe6ea', rough=.1)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('fgx_frs_gls', '#8fb4cc', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Gas', build_gas), ('Core', build_core), ('Shell', build_shell), ('Laser', build_laser), ('Rear', build_rear), ('Action', build_action), ('Stock', build_stock), ('Frame', build_frame), ('Trigger', build_trigger), ('Mag', build_mag), ('Lower', build_lower), ('Sight', build_sight), ('Bipod', build_bipod)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1022, 445); pr('TRIG', 984, 366); pr('FORE', 760, 385); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'FINE N GORY', {}, {'Trigger': at3(Xp(985, 350), 0, Zp(985, 350)), 'Mag': at3(Xp(1165, 470), 0, Zp(1165, 470))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
