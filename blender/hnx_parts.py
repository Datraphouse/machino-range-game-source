# HARD N STIFF energy pump shotgun (game id hns, build id hnx). Traced through the photo camera (refcam/hnx_vp.py) on Rare Grade/Hard N Stiff.jpg. Maker words and marks are our own.
# Moving: Mag, Trigger. Glow: GlowCyan; panels: none; glass: OpticFrostHolo.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'hnx_vp.py'\""))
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
def build_barrel():                                                                        # plain steel muzzle tube, perforated collar, knurled collar
    S_, H, D = M['stl'], M['drk'], M['gud']; p = []; r = 18.7
    o = lx(0, 0, [(0, 0), (0, 16.6), (-.9, 17.6), (-3.4, r), (-107, r), (-107, 0)], S_, 112); o = cut(o, lx(0, 0, [(9, 0), (9, 12.6), (0, 12.6), (-3, 11), (-60, 11), (-60, 0)], H, 72)); p.append(o)
    p.append(lx(0, 0, [(-55, 0), (-55, 11.4), (-60, 11.4), (-60, 0)], H, 48)); p.append(lx(0, 0, [(-106, 0), (-106, r - .8), (-108.4, r - .8), (-108.4, 0)], H, 96)); o = lx(0, 0, [(-108.2, 0), (-108.2, r - .3), (-108.8, r), (-142, r), (-142, 0)], S_, 112); o = cut(o, lx(0, 0, [(-90, 0), (-90, 15.4), (-150, 15.4), (-150, 0)], H, 80)); n = 18
    for i in range(3):
        for j in range(n):
            x = -113.6 - i * 11.6 - (5.8 if j % 2 else 0)
            if x > -139: t = 2 * math.pi * (j + .15) / n; o = cut(o, lathe3(at3(x, 12 * math.cos(t), 12 * math.sin(t)), at3(x, 24 * math.cos(t), 24 * math.sin(t)), [(0, 0), (0, 2.95), (1, 2.95), (1, 0)], H, 18))
    p.append(o); p.append(lx(0, 0, [(-107, 0), (-107, 14.9), (-144, 14.9), (-144, 0)], H, 64)); p.append(lx(0, 0, [(-141.6, 0), (-141.6, r + .1), (-142.4, r + .5), (-145.4, r + .5), (-146.2, r - .1), (-157, r - .1), (-158, r - 1), (-158, 0)], M['gun'], 112))
    for j in range(64):
        t = 2 * math.pi * j / 64
        for x0, x1 in ((-147, -151), (-152, -156.4)): a = at3(x0, (r + .1) * math.cos(t), (r + .1) * math.sin(t)); b = at3(x1, (r + .1) * math.cos(t), (r + .1) * math.sin(t)); p.append(_cyl(a, b, .62, M['stl2'] if j % 9 < 5 else M['gud']))
    p.append(lx(0, 0, [(-156, 0), (-156, 15), (-190, 15), (-190, 0)], H, 72)); return J('Barrel', p)
def build_shroud():                                                                        # dark wedge block round the barrel root
    D, H, G, L = M['chr'], M['drk'], M['gud'], M['stl2']; p = []; P_ = [(357, 300), (363, 287), (401, 285), (440, 279.6), (505, 274.6), (520, 280), (528, 293), (529, 303), (522, 319), (470, 330), (408, 341), (378, 345), (353, 335)]; a, b = X_(357, 310, 16), X_(403, 310, 23)
    o = skm(hs([(8, 15), (18, 13.6), (23.6, 8), (23.6, -10), (18, -16.4), (8, -18)]), mx(P_, 23), G); o = nose(o, [(a + 2, 11), (a, 14), (b, 23.6)], G); W = [(453, 291), (494, 287), (500, 302), (500, 317), (458, 319)]; T = tree(o)
    for s in (1, -1): o = cut(o, yprism(tri(mx(W, 23.6)), 13 if s > 0 else -60, 60 if s > 0 else -13, H))
    p.append(bevel(tidy(o), 1.1, 2, 26))
    for s in (1, -1):
        bolt(426.6, 306, 23.6, 3.6, s, p, G)
        q = pl([(454, 291.6), (493, 287.6), (478, 303), (459, 303)], 20, 5, .4, D, s, .4); p.append(q)
        p.append(pl([(354, 334), (358, 327), (368, 336), (378, 345.4), (366, 344)], 21, 3, .6, D, s, .4))
    return J('Shroud', p)
def build_rails():                                                                         # blue upper and lower channel shells, black comb, grey under rail
    B, H, K, G, D = M['blu'], M['drk'], M['chr'], M['gun'], M['gud']; p = []; xe = X_(975, 270, 27) - 14; NZ = [(-138.5, 8), (-140, 13), (-146, 18.6), (-156, 23.4), (-170, 26.6), (-184, 27.6)]
    U = hs(spl_([(6, 26.2), (13, 25.4), (19.5, 22.8), (24.6, 18.8)], 4) + [(27.4, 15.4), (27.4, 13.6), (25, 12.2), (12, 12)]); NX = [(0, .46, .55), (1.5, .52, .66), (6, .64, .8), (13, .78, .92), (22, .9, 1), (34, .97, 1), (48, 1, 1)]; o = xl(U, [(-140 - d, a, b, 24 if 0 else 20) for d, a, b in NX] + [(xe, 1, 1, 20)], B); p.append(bevel(tidy(o), .8, 2, 26)); T = tree(p[-1])
    LW = hs([(12, -16.4), (25, -16.4), (27.6, -18.6), (27.6, -20.6)] + spl_([(25.6, -23.2), (21, -25.8), (15, -27.4), (6, -28)], 4)); o = xl(LW, [(-141 - d, a, b, -17) for d, a, b in NX] + [(xe, 1, 1, -17)], B); p.append(bevel(tidy(o), .8, 2, 26)); T2 = tree(p[-1])
    p.append(xprism(hs([(17, 18), (19.6, 10), (19.6, -12), (17, -22)]), -166, xe, H))
    Q = [(306, 262), (308, 256), (317, 247), (330, 246), (431, 239), (438, 232), (447, 230.4), (550, 224), (560, 225), (606, 241), (600, 247), (330, 266), (308, 268)]; o = cq(sil(Q, 9, lambda u, v: u < 325), 11, 11, 2.2, K, r=.8); p.append(bevel(tidy(o), .9, 2, 28)); T3 = tree(p[-1])
    for s in (1, -1): p.append(lnC(T3, [(332, 249), (430, 242), (440, 234.6), (548, 227.6)], s, M['gud'], .5, .06, 8))
    # grey under rail with pierced front
    R_ = [(376, 367), (560, 347), (700, 335), (976, 311), (978, 320), (700, 345.6), (536, 364.6), (524, 367), (502, 387), (456, 381.4), (449, 391), (420, 394.6), (382, 394.4), (368.6, 392), (369.6, 379)]; o = cq(R_, 17, 17, 4, G, r=.8)
    p += [disc(u, v, 16.6, 1.7, 5, s, H, 16) for s in (1, -1) for u, v in ((376, 374), (374.6, 383))]
    p.append(bevel(tidy(o), .8, 2, 28)); q = cq([(332, 362), (337, 376), (341, 384), (348, 386), (372, 377), (384, 360)], -10, 8, 1.6, D, y=-10, r=.8); p.append(q); p.append(xprism(hs([(12, -30), (15, -33), (15, -38), (10, -39.6)]), -235, xe - 40, H)); p.append(xprism(hs([(9, -30), (12, -34), (12, -46), (8, -48)]), X_(712, 345, 12), xe - 30, H)); return J('Rails', p)
CLX = [(558, 298), (671, 291), (784, 274), (885, 264)]
def build_emitter():                                                                       # steel accelerator tube with light slits and four clamps
    S_, G, H, D, C = M['stl'], M['gun'], M['drk'], M['gud'], M['cya']; p = []; xe = X_(975, 270, 27) - 14; r = 23.8
    o = lx(0, 0, [(X_(527, 300, 24), 0), (X_(527, 300, 24), 22.4), (X_(530, 300, 24), r), (xe, r), (xe, 0)], S_, 112); xg = X_(938, 262, r); o = cut(o, lx(0, 0, [(xg, r - 1), (xg, r + 3), (xg - 1.2, r + 3), (xg - 1.2, r - 1)], H, 96)); T = tree(o)
    SL = [X_(u, 290, r) for u in (584, 609, 634, 696, 720, 744, 803, 825, 849)]
    for x in SL:
        w = pill((x, 11), (x, -13.4), 3.9)
        for s in (1, -1): o = cut(o, yprism(tri(w), 17 if s > 0 else -60, 60 if s > 0 else -17, M['gla']))
    p.append(tidy(o)); p.append(lx(0, 0, [(X_(560, 300, 24), 0), (X_(560, 300, 24), 21.6), (X_(870, 270, 24), 21.6), (X_(870, 270, 24), 0)], M['gla'], 96))
    for x in SL:
        q = lx(0, 0, [(x + 2.7, 20), (x + 2.7, 23.5), (x - 2.7, 23.5), (x - 2.7, 20)], C, 112); q = cut(q, xprism([(-40, 11.4), (40, 11.4), (40, -13.4), (-40, -13.4)], x + 9, x - 9, C), op='INTERSECT'); GLW.append(q)
    for s in (1, -1): p.append(lnC(T, [(980, 243), (972, 245), (968, 249), (956, 251), (951, 257), (953, 271), (962, 275), (967, 280), (980, 279)], s, H, .7, .0, 5))
    CP = mx([(528, 272), (530, 263), (537, 259.6), (552, 261), (566, 265), (574, 272), (579, 287), (584, 312), (582.6, 324), (576, 331), (566, 335), (550, 335.4), (543, 330), (536, 308)], 29); xc = X_(*CLX[0], 30); sec = hs([(14, 24), (23, 23), (28.4, 19), (30.4, 12), (30.8, -2), (30.6, -15), (28.8, -21.6), (24, -26.6), (14, -29)])
    for u, v in CLX:
        d = X_(u, v, 30) - xc; q = skm(sec, [(a + d, b) for a, b in CP], S_); W = [(a + d, b) for a, b in mx(pill((555, 276), (562, 318), 7), 30)]
        for s in (1, -1): q = cut(q, yprism(tri(W), 28.2 if s > 0 else -60, 60 if s > 0 else -28.2, M['gla']))
        p.append(bevel(tidy(q), 1.3, 3, 26))
        for s in (1, -1):
            g = yprism(tri([(a + d, b) for a, b in mx(pill((555.4, 278), (561.6, 316), 5.2), 30)]), 27.6 if s > 0 else -29.6, 29.6 if s > 0 else -27.6, C); GLW.append(g)
            for L_, z in ([(534, 260), (536, 256), (546, 254), (551, 258), (553, 263)], 0), ([(552, 333), (553, 338), (557, 341), (563, 339), (565, 333)], 0): q = yprism(tri([(a + d, b) for a, b in mx(L_, 26)]), 22 if s > 0 else -27, 27 if s > 0 else -22, G); p.append(bevel(q, .5, 2, 28))
    return J('Emitter', p)
def build_light():                                                                         # blue canister light under the muzzle with its bracket and rods
    B, S_, H, D, G = M['blu'], M['stl'], M['drk'], M['gud'], M['gun']; p = []; cz = CAM.at_y(404, 446.6, 0)[1] + 2.2; x = lambda u: X_(u, 446.6 - (u - 404) * .1); r = 21; a = x(364)
    o = lx(0, cz, [(a, 0), (a, 11.4), (a - 1.4, 13.2), (a - 14, 13.2), (a - 14, 0)], S_, 80); p.append(o); p.append(lx(0, cz, [(a - 8, 0), (a - 8, 15.4), (a - 20, 15.4), (a - 20, 0)], H, 72)); c = x(382)
    o = lx(0, cz, [(c, 0), (c, 15.8), (c - 1, 16.8), (x(394), r), (x(404), r), (x(404), 0)], B, 104); o = cut(o, lx(0, cz, [(c + 9, 0), (c + 9, 14.6), (c - 7, 14.6), (c - 7, 0)], H, 72)); p.append(o)
    p.append(lx(0, cz, [(x(400), 0), (x(400), r - .7), (x(407), r - .7), (x(407), 0)], H, 96)); p.append(lx(0, cz, [(x(405.4), 0), (x(405.4), r), (x(443), r), (x(444), r - .5), (x(445), r), (x(463), r), (x(463), 0)], B, 104)); p.append(lx(0, cz, [(x(462), 0), (x(462), r - .5), (x(465), r - .5), (x(465), 0)], H, 96))
    p.append(lx(0, cz, [(x(464.6), 0), (x(464.6), r), (x(499), r), (x(499.6), r - .8), (x(501.4), r - .8), (x(502), r), (x(514), r - .4), (x(520), r - 3), (x(522), r - 7), (x(522), 0)], S_, 104))
    q = cq([(384, 394), (466, 383), (466, 380), (488, 378), (490, 388), (505, 387), (508, 396), (400, 408), (386, 402)], 9, 9, 1.4, D, r=.8); p.append(q); q = cq([(467, 379), (489, 377), (490, 391), (468, 392)], 13, 13, 1.2, S_, r=.6); p.append(bevel(q, .5, 2, 28)); b = X_(600, 420)
    for y, z in ((7, cz + 11), (-7, cz + 11), (0, cz + 4)): p.append(_cyl(at3(x(515), y, z), at3(b, y, z), 3.4, M['blk']))
    c2 = CAM.at_y(560, 428, 0)[1]; o = lx(0, c2 + 1, [(X_(560, 428), 0), (X_(560, 428), 10), (X_(560, 428) - 3, 13.6), (X_(612, 420), 13.6), (X_(612, 420), 15.4), (X_(618, 420), 15.4), (X_(618, 420), 0)], G, 72); p.append(o)
    # carrier blocks
    q = cq([(533.6, 361), (568, 358), (573, 361), (573.6, 391), (548, 394.4), (534.6, 393)], 14, 14, 1.8, M['gr2'], r=.8)
    for W in ([(536, 367), (540, 366.6), (540, 371), (536, 371.4)], [(567, 374.6), (571, 374), (571, 380), (567, 380.6)]): q = cut(q, yprism(tri(mx(W, 14)), -30, 30, H))
    p.append(bevel(tidy(q), .8, 2, 28)); q = cq([(572, 358), (700, 344), (700, 380), (662, 384), (640, 400), (600, 409), (574, 409)], 12.4, 12.4, 1.8, M['chr'], r=.8); p.append(q); T = tree(p[-1])
    for s in (1, -1):
        p.append(lnC(T, [(576, 385), (640, 377)], s, D, .6, .1, 5)); p.append(txs('HNS PUMP 12', (581, 374), (640, 366.6), 12.5, s, M['wht'], 3.4, .7)); p.append(txs('ARC FIELD V/', (581, 380), (638, 373), 12.5, s, M['wht'], 3.4, .7))
    for u in (478, 492): p.append(disc(u, 404 - (u - 478) * .1, 12, 2, 1.2, 1, M['wht'], 6)) if 0 else None
    return J('Light', p)
def build_pump():                                                                          # hollow oval fore-end, thumb scoop, ribs
    R_, H, D, G = M['pol'], M['drk'], M['chr'], M['gun']; p = []; TP = mx([(652, 396), (657, 384), (672, 371), (690, 364), (960, 331.6), (990, 329), (1005, 333), (1015, 344), (1021, 358)], 20); BT = mx([(630, 484), (650, 484.6), (700, 482.6), (780, 473), (830, 460), (880, 443), (905, 434), (918, 432.6), (932, 435), (950, 441), (968, 444), (990, 440), (1006, 432), (1014, 418)], 0)
    f = lambda L, x: float(np.interp(-x, [-a for a, b in L], [b for a, b in L])); xa, xb = X_(655, 440, 29), X_(1024, 390, 27) - 4; ST = []; n = 30
    for i in range(n + 1): t = i / n; x = xa + (xb - xa) * t; e = min(1, (1 - t) * n / 3 + .0); w = (29.4 - 1.6 * math.sin(t * math.pi) - 2 * t) * (1 - .12 * (1 - min(1, (1 - t) * 14)) ** 2) * (1 - .05 * (1 - min(1, t * 16)) ** 2); ST.append((x, w, f(TP, x), f(BT, x)))
    o = oval(ST, R_, 56, 2.45); T0 = tree(o); q = ST[0]; mid = (q[2] + q[3]) / 2; h = (q[2] - q[3]) / 2; o = cut(o, oval([(xa + 9, 24.4, mid + h - 5, mid - h + 5), (xa - 9, 24.4, mid + h - 5, mid - h + 5)], H, 48, 2.8)); p.append(bevel(tidy(o), 1.6, 3, 34)); p.append(oval([(xa - 6, 23, mid + h - 6, mid - h + 6), (xa - 9.6, 23, mid + h - 6, mid - h + 6)], D, 40, 2.8))
    o = oval([(xa - 1.5, 15, mid + h - 10, mid - 6), (xa - 10, 15, mid + h - 10, mid - 6)], D, 36, 2.4); p.append(o); T = tree(p[0])
    U = [752, 770, 789, 807, 825, 843, 861, 879, 897, 914, 931, 947, 962, 976]; VB = [443, 440, 438, 434, 431, 426, 421, 415, 409, 402, 394, 391, 392, 400]
    for s in (1, -1):
        for u, vb in zip(U, VB): vt = 380 - (u - 752) * .111; p.append(lnC(T, [(u, vt), (u + 3.4, (vt + vb) / 2), (u + 5, vb)], s, R_, 2.4, .55, 7)); p.append(lnC(T, [(u + 3.0, vt + 1), (u + 6.4, (vt + vb) / 2), (u + 8, vb)], s, H, .8, .0, 7))
        p.append(lnC(T, [(750, 373.6), (992, 346.6)], s, M['gud'], 2.2, 1.3, 9)); p.append(lnC(T, [(992, 346.6), (999, 352), (1000, 400), (992, 418)], s, D, .8, .1, 6)); p.append(lnC(T, [(672, 374), (660, 388), (656, 402), (661, 440), (667, 484)], s, D, .9, .1, 6))
        for i in range(10): u = 704 + i * 19.6; v = 475.6 - i * .6 - max(0, i - 3) ** 1.75 * 1.25; p.append(lnC(T, [(u, v), (u + 6, v - 9), (u + 10, v - 12)], s, D, 2.0, .3, 5))
        for u, v in ((693, 379.6), (677.6, 398)): h_ = hit(T, u, v); q = lathe3(mir(h_[0] - h_[1] * .002, s), mir(h_[0] + h_[1] * .0012, s), [(0, 0), (0, 2.6), (.8, 2.6), (1, 2.1), (1, 0)], M['gud'], 28) if h_[0] is not None and 0 else disc(u, v, 28.6, 2.6, 2.4, s, M['gud'], 28); p.append(q); p.append(disc(u, v, 29.1, 1.2, 1.2, s, H, 6))
    return J('Pump', p)
def build_cowl():                                                                          # blue and white cowl, top rail, steel collar
    B, W_, H, K, G, D = M['blu'], M['whi'], M['drk'], M['chr'], M['gun'], M['gud']; p = []; x0, x1 = X_(990, 268, 30), X_(1097, 260, 30); sec = hs(spl_([(7, 30.6), (17, 29.4), (24, 24.6), (28.4, 15), (30.4, 2), (30.8, -14), (29, -28), (23, -37.4), (13, -41), (6, -41.6)], 3)); WP = [(1061, 228), (1140, 219), (1140, 330), (1000, 332), (1006, 321), (1016, 306), (1023, 290), (1030, 277)]; PR = yprism(tri(mx(WP, 30)), -60, 60, W_)
    o = xprism(sec, x0, x1, B); o = cut(o, PR); i_ = xprism(hs([(20, 26), (26, 14), (27.6, -14), (22, -33)]), x0 + 5, x0 - 5, H); o = cut(o, i_); p.append(bevel(tidy(o), 1.0, 2, 30)); T = tree(p[-1]); PR = yprism(tri(mx(WP, 30)), -60, 60, W_); o = cut(xprism(sec, x0 - 1, x1, W_), PR, op='INTERSECT'); p.append(bevel(tidy(o), .9, 2, 30)); T1 = tree(p[-1]); p.append(xprism(hs([(18, 25), (25, 14), (26.6, -14), (21, -32)]), x0 - 4, x1 + 6, H))
    for s in (1, -1):
        p.append(lnC(T, [(991, 207), (1002, 218.6), (1058, 213.6), (1064, 211), (1064, 205), (1060, 201)], s, M['bld'], .7, .0, 6))
        for a in range(0, 180, 45): c, d_ = math.cos(math.radians(a)), math.sin(math.radians(a)); p.append(lnC(T, [(1007 - 4.4 * c, 282.6 - 5 * d_), (1007 + 4.4 * c, 282.6 + 5 * d_)], s, M['wht'], .8, .08, 2))
    # rail on top
    R1 = [(924, 214), (927, 206), (934, 203), (948, 203), (1080, 193), (1092, 196), (1106, 200), (1106, 208), (1092, 213), (1040, 210), (960, 217)]; o = cq(R1, 9, 9, 1.8, D, r=.8); p.append(bevel(o, .6, 2, 28)); q = cq([(927, 214), (929, 206), (936, 202.6), (953, 201.6), (958, 206), (959, 217)], 11, 11, 1.8, K, r=1); p.append(bevel(q, .8, 2, 28))
    # collar
    bs = hs([(6, 28.6), (15, 27.4), (22, 22.4), (27, 13), (28.4, 4), (29, -30), (22, -37), (8, -39)]); x2 = X_(1121, 268, 29); o = xprism(bs, x1 + 2, x2, G); p.append(bevel(o, 1.2, 2, 28))
    for s in (1, -1):
        q = pl(cr([(1101, 235), (1119, 233.4), (1121.6, 238), (1121.6, 268), (1099, 270), (1099.6, 250)], 1, .1), 30.6, 3, .8, G, s, .5); p.append(bevel(q, .5, 2, 28))
        for r_, m, y in ((5.4, M['wht'], 31), (4.4, G, 31.3), (3.0, M['wht'], 31.6), (1.4, H, 31.9)): p.append(disc(1108.4, 254, y, r_, 1, s, m, 40))
        p.append(pl(pill((1116, 275), (1115.6, 294), 5), 29.6, 1.4, .3, H, s, .2))
    return J('Cowl', p)
def build_receiver():
    B, W_, H, K, G, D = M['blu'], M['whi'], M['drk'], M['chr'], M['gun'], M['gud']; p = []; x1, x2 = X_(1119, 268, 29), X_(1328, 250, 25)
    sec = hs(spl_([(6, 27), (15, 26), (22, 21.4), (26.4, 12), (28, 0), (28, -22), (26.6, -34)], 3)); p.append(xprism(hs([(10, 22), (18, 15), (21, 4), (21, -28), (16, -34)]), x1 + 8, x2 + 8, H))
    A = [(1094, 206), (1130, 208), (1147, 212), (1153, 218), (1150, 228), (1140, 240), (1132, 248), (1132, 268), (1148, 271.6), (1157, 279), (1250, 270), (1256, 274), (1258, 290), (1100, 310), (1121, 268), (1108, 233)]; o = skm(sec, mx(A, 27), W_, -640, -900); p.append(bevel(tidy(o), 1.1, 2, 28)); T = tree(p[-1])
    for s in (1, -1): p.append(lnC(T, [(1123, 288), (1254, 274.6)], s, M['whd'], .5, .0, 6))
    q = skm(hs([(8, 27.6), (18, 26), (23, 21), (26.6, 11), (27.6, 0), (27.6, -24)]), mx([(1132, 248), (1140, 243), (1158, 242), (1160, 272), (1140, 270), (1132, 266)], 27), G); p.append(bevel(tidy(q), .8, 2, 28))
    for s in (1, -1): p.append(disc(1144.6, 257, 27.7, 2.9, 1.2, s, H, 28)); p.append(disc(1144.6, 257, 28, 1.5, 1.2, s, D, 6))
    C = [(1147, 199), (1152, 197.6), (1238, 190), (1239, 199), (1242, 211), (1250, 217), (1252, 233), (1252, 254), (1248, 262), (1243, 269.6), (1226, 268.6), (1219, 262.6), (1159, 267), (1154, 240), (1152, 214)]; cs = hs([(8, 33), (16.4, 32.4), (28, 20.6), (31.4, 4), (31.4, -15), (27.6, -20)]); o = skm(cs, mx(C, 30), B); p.append(bevel(tidy(o), 1.1, 2, 26)); T2 = tree(p[-1])
    for s in (1, -1): p.append(txs('HNS-12', (1163, 259.6), (1192, 256.6), 31.3, s, M['wht'], 7.4, .7)); bolt(1224, 252, 30.6, 1.5, s, p, B); bolt(1251 - 8, 221, 27.6, 1.5, s, p, B); p.append(lnC(T2, [(1158, 261), (1220, 255.6), (1247, 252.6)], s, M['bld'], .5, .0, 6)); p.append(lnC(T2, [(1230, 258), (1232, 264), (1240, 264.4), (1243, 257)], s, M['bld'], .5, .0, 4))
    q = cq([(1158, 268), (1250, 260), (1254, 270), (1160, 281)], 25, 25, 1, K, r=.6); p.append(q)
    b2 = hs(spl_([(6, 24.6), (14, 23.4), (21, 18), (25, 8), (26.6, -4), (27, -20), (26, -34)], 3)); BB = [(1238, 200), (1250, 207), (1264, 212), (1288, 217), (1291, 226), (1291, 262), (1287, 281), (1258, 285), (1257, 262), (1250, 254), (1249, 218), (1241, 211)]; o = skm(b2, mx(BB, 26), B); p.append(bevel(tidy(o), .9, 2, 28)); T3 = tree(p[-1])
    for s in (1, -1):                                                                      # own wing mark: three swept bars and a wedge
        for k in range(3):
            for g in (-1, 1): p.append(lnC(T3, [(1276 + g * 2.2, 246 - k * 5.6), (1276 + g * (6 + k * 2.4), 239 - k * 6.2)], s, M['wht'], 1.7, .1, 4))
        p.append(lnC(T3, [(1276, 243), (1276, 257)], s, M['wht'], 2.4, .1, 4)); p.append(txs('HNS', (1269.6, 266.6), (1284, 265), 27.1, s, M['wht'], 4.6, .7))
    w2 = hs(spl_([(5, 21.4), (13, 19.6), (19.6, 13), (23.6, 3), (25, -8), (25, -26), (23, -34)], 3)); WW = [(1286, 208), (1306, 211), (1318, 219), (1327, 233), (1329, 246), (1329, 266), (1324, 273), (1316, 277), (1284, 283), (1290, 262)]; o = skm(w2, mx(WW, 24.6), W_); p.append(bevel(tidy(o), 1.2, 2, 28)); T4 = tree(p[-1])
    for s in (1, -1):
        for u, v in ((1303, 236), (1314, 235.4)): h_ = disc(u, v, 24.4, 2.4, 3.2, s, M['whd'], 24); p.append(h_); p.append(disc(u, v, 24.8, 1.1, 1.2, s, D, 6))
        p.append(lnC(T4, [(1292, 247), (1304, 245.6), (1304, 263)], s, M['whd'], .6, .0, 4))
    q = cq([(1240, 203), (1256, 201), (1274, 203.6), (1278, 207), (1270, 213), (1250, 211)], 9, 9, 1.4, D, r=.8); p.append(bevel(q, .6, 2, 28)); [p.append(disc(1260, 204.6, 9.2, 1.8, .8, s, H, 20)) for s in (1, -1)]; return J('Receiver', p)
def build_lower():
    B, H, K, G, D, P_ = M['blu'], M['drk'], M['chr'], M['gun'], M['gud'], M['pol']; p = []
    LR = [(1118, 298), (1250, 284), (1328, 273.6), (1345, 276), (1347, 290), (1339, 311), (1329, 314), (1318, 326), (1300, 328), (1286, 334), (1140, 347.6), (1118, 346)]; o = cq(LR, 24, 24, 8.5, P_, r=1.2); T0 = tree(o)
    for W, d in (([(1212, 313), (1234, 310.6), (1232, 318), (1227, 325.6), (1210, 327.6)], 14),):
        for s in (1, -1): o = cut(o, yprism(tri(mx(W, 24)), d if s > 0 else -60, 60 if s > 0 else -d, H))
    p.append(bevel(tidy(o), .9, 2, 28)); T = tree(p[-1])
    for s in (1, -1):
        p.append(lnC(T, [(1198.6, 292), (1200, 304), (1204, 310.6), (1298, 300.6), (1303, 297), (1304, 280)], s, H, .7, .0, 6)); p.append(lnC(T, [(1304, 296), (1302, 314), (1296, 326)], s, H, .7, .0, 5))
        for i in range(3): p.append(lnC(T, [(1221 + i * 3, 296.4 + i * 4.3), (1297, 287.6 + i * 4.3)], s, H, 1.0, .0, 6))
        q = disc(1146, 314, 26.6, 5, 4, s, G, 40); p.append(bevel(q, .8, 2, 28)); p.append(disc(1213.6, 324, 20, 1, 1, s, D, 10))
        LV = [(1094, 324), (1096, 310), (1104, 300.6), (1112, 298), (1122, 301), (1132, 314), (1137, 330), (1146.6, 364), (1145, 374), (1138, 377), (1123, 368), (1108, 357), (1098, 344)]; q = pl(cr(LV, 1, .12), 34, 5, 1, G, s, .8); p.append(bevel(q, .8, 2, 28)); p.append(disc(1112.6, 322, 34.6, 5.4, 1.6, s, D, 44)); p.append(disc(1112.6, 322, 35, 4.2, 1.6, s, G, 40)); p.append(disc(1112.6, 322, 35.3, 2.2, 1.6, s, H, 28)); p.append(disc(1140, 367, 34.2, 1.8, .8, s, H, 20)); p.append(lnC(tree(q), [(1137, 330), (1122, 347), (1110, 357)], s, M['stl2'], .5, .1, 4))
    # tube housing between pump and receiver
    q = cq([(1000, 326), (1098, 316), (1122, 312), (1124, 350), (1096, 359), (1064, 366), (1046, 362), (1040, 340), (1000, 342)], 20, 20, 5, K, r=1); p.append(q)
    q = xprism(hs([(6, -47), (13, -50), (16, -56), (13, -62), (6, -65)]), X_(985, 350, 16), X_(1078, 345, 16), M['stl']); p.append(bevel(q, .8, 2, 28)); q = xprism(hs([(14, -40), (22, -43), (22, -50), (14, -52)]), X_(1040, 330, 22), X_(1092, 330, 22), G); p.append(bevel(q, .8, 2, 28))
    # guard and frame
    o = cq(sil([(1161, 344), (1262, 333), (1294, 330), (1262, 358), (1260, 372), (1244, 380), (1240, 394), (1226, 391), (1212, 384.6), (1196, 385), (1180, 383), (1168, 375), (1163, 362)], 9, lambda u, v: cl((1190 - u) / 14)), 11, 11, 4, P_, r=1.2); I = [(1193, 346), (1212, 343.6), (1212, 344), (1236, 341), (1241, 352), (1240, 368), (1235, 374), (1215, 376), (1198, 374.6), (1191.6, 367), (1191, 356)]; o = cut(o, yprism(tri(mx(sil(I, 9, lambda u, v: .6 * max(cl((u - 1226) / 10), cl((v - 370) / 5))), 11)), -40, 40, H)); p.append(bevel(tidy(o), 1.2, 3, 28)); return J('Lower', p)
def build_grip():
    B, W_, P_, D = M['blu'], M['whi'], M['pol'], M['chr']; p = []
    o = slab_free([((1246, 378), (1286, 362), 13), ((1248, 396), (1290, 376), 14.4), ((1253, 432), (1303, 430), 15.4), ((1260, 466), (1322, 456), 15.4), ((1260, 482), (1326, 472), 15.8), ((1258, 492), (1326, 482), 16.2)], 2.4, P_); p.append(o)
    W1 = [(1290, 331), (1307, 327.6), (1300, 345), (1298, 371), (1311, 376), (1313, 386), (1330, 438), (1341, 462), (1328, 465), (1318, 442), (1302, 434), (1284, 380), (1278, 374), (1263, 374), (1258, 368), (1262, 360), (1280, 344)]; o = cq(W1, 14.6, 14.6, 5, W_, r=1.2); p.append(bevel(tidy(o), 1.0, 2, 28)); T = tree(p[-1])
    for s in (1, -1): p.append(lnC(T, [(1312, 388), (1311, 420), (1308, 429)], s, M['whd'], .5, .0, 5)); p.append(disc(1309.6, 428, 14.7, 1.4, .6, s, M['whd'], 16))
    q = slab_free([((1262, 488), (1338, 460), 15.4), ((1259, 492), (1338, 464), 17), ((1259, 498), (1337, 472), 17.2), ((1268, 505), (1338, 482), 15.6)], 3.4, B, 56, 4); p.append(q); return J('Grip', p)
def build_trigger():
    p = [bevel(cq([(1212, 340), (1228, 338), (1229, 352), (1226, 366), (1220, 375), (1211, 377), (1213, 366), (1213.6, 354)], 4.6, 4.6, 1.2, M['gun'], r=1), .9, 2, 28)]
    for s in (1, -1): p.append(pl([(1218, 346), (1225, 345), (1224, 362), (1218, 370)], 4.9, .6, .2, M['drk'], s, .1))
    return J('Trigger', p)
def build_sight():                                                                         # projector dome and floating screen
    K, H, D, C = M['chr'], M['drk'], M['gud'], M['cya']; p = []; q = cq([(1096, 193), (1120, 191), (1160, 186), (1172, 187.6), (1200, 188), (1208, 193), (1206, 197), (1150, 205), (1112, 199)], 11, 11, 1.4, D, r=.8); p.append(bevel(q, .6, 2, 28)); p.append(bevel(cq([(1168, 187), (1186, 185.4), (1188, 192), (1170, 194)], 7, 7, 1, K, r=.6), .5, 2, 28))
    sec = hs(spl_([(4, 58), (10, 56.4), (13.4, 51), (14.6, 42), (15, 28)], 4)); a, b = X_(1124, 175, 8), X_(1166, 172, 13); o = xprism(sec, a, b, M['tea']); o = cut(o, xprism(hs([(3, 55), (8.6, 53.6), (11, 49), (11.6, 40), (11.6, 32)]), a + 9, a - 8, H)); p.append(bevel(tidy(o), 1.6, 3, 28)); q = xprism(hs([(5, 51), (8, 48), (8.6, 36)]), a - 6.6, a - 8.4, C); GLW.append(q); T = tree(p[-1])
    for s in (1, -1): p.append(lnC(T, [(1127, 185), (1166, 181)], s, M['cyd'], .8, .06, 5))
    # floating screen
    cx, _ = CAM.at_y(1047, 124, 0); z0, z1 = CAM.at_y(1047, 175, 0)[1], CAM.at_y(1047, 73, 0)[1]; w = 53; zc = (z0 + z1) / 2; h = (z1 - z0) / 2; fr = [(-w + 3, z1), (w - 6, z1), (w, z1 - 6), (w, z0 + 4), (w - 4, z0), (-w + 3, z0), (-w, z0 + 3), (-w, z1 - 3)]; FRO.append(xprism(fr, cx + .4, cx - .4, M['lens'])); L = lambda P, r=.35: GLW.append(one([(cx - .5, y, z) for y, z in P], r, C, 5)); [L([a, b], .55) for a, b in zip(fr, fr[1:] + fr[:1])]
    i_ = [(-w + 4, z1 - 5), (w - 9, z1 - 5), (w - 4, z1 - 10), (w - 4, z0 + 12), (w - 10, z0 + 8), (22, z0 + 8), (18, z0 + 4), (-18, z0 + 4), (-22, z0 + 8), (-w + 4, z0 + 8)]; [L([a, b], .25) for a, b in zip(i_, i_[1:] + i_[:1])]; c = lambda r: [(r * math.cos(2 * math.pi * k / 56), zc + r * math.sin(2 * math.pi * k / 56)) for k in range(57)]; L(c(23), .35)
    for a, b in (((-46, 0), (-18, 0)), ((18, 0), (46, 0)), ((0, 14), (0, 25)), ((0, -25), (0, -14))): L([(a[0], zc + a[1]), (b[0], zc + b[1])], .45)
    for a, b in (((-14, 0), (-2.4, 0)), ((2.4, 0), (14, 0)), ((0, -12), (0, -2.4)), ((0, 2.4), (0, 9))): L([(a[0], zc + a[1]), (b[0], zc + b[1])], .2)
    for k in (1, 2, 3): L([(-2, zc - 3 * k), (2, zc - 3 * k)], .2)
    GLW.append(one([(cx - .5, -.7, zc), (cx - .5, .7, zc)], .7, C, 8))
    for s in (1, -1): L([(s * 28, z1 - 3), (s * 46, z1 - 3)], .8); L([(s * 38, z0 + 3.4), (s * 47, z0 + 3.4)], .9); L([(s * (w - 2.4), zc + 6), (s * (w - 2.4), zc + 15)], .7); L([(s * (w - 2.4), zc - 15), (s * (w - 2.4), zc - 8)], .7); [L([(s * 27, zc + 22 - 4 * k), (s * 46, zc + 22 - 4 * k)], .14) for k in range(4)]
    OPX['x'] = cx; OPX['c'] = (0, zc)
    # light cone from the dome to the screen, two thin panes, and hidden carrier strut inside the light
    ax, az = X_(1180, 188), CAM.at_y(1180, 188, 0)[1]
    for s in (1, -1): V = [at3(cx - .6, s * (w - .6), z1 - 6), at3(cx - .6, s * (w - .6), z0), at3(ax, s * 8, az), at3(ax, s * 8, az + 1), at3(cx - .6, s * (w - 1.2), z1 - 6), at3(cx - .6, s * (w - 1.2), z0), at3(ax, s * 7.4, az), at3(ax, s * 7.4, az + 1)]; FRO.append(mat(_mesh('cone', [tuple(v) for v in V], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M['lens']), M['lens']))
    return J('Sight', p)
def build_stock():
    B, H, K, G, D, P_ = M['blu'], M['drk'], M['chr'], M['gun'], M['gud'], M['pol']; p = []; xr = X_(1314, 228, 0); zt = 4.6
    o = lx(0, -1.6, [(xr + 6, 0), (xr + 6, 19), (xr + 4, 21.4), (xr - 6, 21.4), (xr - 8, 19.4), (xr - 8, 0)], K, 96); p.append(o)
    for j in range(56):
        t = 2 * math.pi * j / 56
        for d in (1, -1): p.append(_cyl(at3(xr + 4, 21.4 * math.cos(t), -1.6 + 21.4 * math.sin(t)), at3(xr - 6, 21.4 * math.cos(t + d * .2), -1.6 + 21.4 * math.sin(t + d * .2)), .55, D))
    p.append(lx(0, zt, [(xr + 10, 0), (xr + 10, 9), (X_(1500, 200), 9), (X_(1500, 200), 0)], G, 72)); p.append(lx(0, zt - 13, [(X_(1345, 240), 0), (X_(1345, 240), 7.4), (X_(1500, 235), 7.4), (X_(1500, 235), 0)], M['blk'], 56))
    o = cq([(1322, 268), (1330, 256), (1336, 238), (1346, 233), (1380, 230), (1390, 236), (1390, 292), (1352, 297), (1338, 302), (1326, 290)], 13, 13, 2.4, K, r=1); o = cut(o, yprism(tri(mx([(1357, 262), (1361, 247), (1367, 240), (1375, 239), (1374, 262)], 13)), -40, 40, H)); o = cut(o, yprism(tri(mx([(1336, 262), (1343, 243), (1348, 240), (1342, 263)], 13)), 5, 60, H)); p.append(bevel(tidy(o), 1, 2, 28))
    as_ = hs([(6, 32), (11, 31.6), (18, 24.4), (18, -58), (11.4, -65), (6, -66)])
    A1 = [(1352, 206), (1354, 194), (1362, 186.6), (1385, 183.6), (1470, 177.6), (1482, 180), (1491, 190), (1494, 202), (1476, 216), (1462, 214.6), (1406, 216.6), (1398, 222), (1390, 226), (1375, 224), (1374, 208)]
    A2 = [(1374, 200), (1404, 200), (1406, 216.6), (1399, 221), (1394, 234), (1379, 294), (1374, 304), (1364, 308), (1354, 307), (1353, 299), (1361, 292), (1368, 262), (1374, 232)]; A3 = [(1456, 200), (1490, 188), (1502, 215), (1514, 233), (1519, 247), (1516, 256), (1506, 261), (1496, 258), (1470, 219)]
    for Q in (A1, A2, A3): o = skm(as_, mx(Q, 17.6), B); p.append(bevel(tidy(o), 1.2, 3, 28)); T = tree(p[-1]) if Q is A1 else T
    for s in (1, -1):
        p.append(txs('MACHINO', (1427, 206.6), (1466, 203.4), 18.2, s, M['wht'], 7.6, .8)); [p.append(lnC(T, [(1415, 204 + k * 3.4), (1423 - k * 2, 203.4 + k * 3.4)], s, M['wht'], 1.5, .1, 3)) for k in range(3)]
        q = disc(1508, 247, 20, 8, 5, s, G, 52); p.append(bevel(q, .9, 2, 28)); p.append(disc(1508, 247, 20.4, 5.2, 1.2, s, D, 40)); p.append(disc(1508, 247, 20.8, 2.4, 1.2, s, H, 6))
    LA = [(1372, 292), (1394, 272), (1402, 252), (1465, 242), (1482, 244), (1521, 262), (1521, 274), (1476, 276), (1466, 288), (1454, 294), (1440, 293), (1400, 294)]; o = cq(LA, 16, 16, 7, P_, r=1.4); p.append(bevel(tidy(o), 1.2, 2, 28)); T2 = tree(p[-1]); 
    for s in (1, -1):
        q = pl([(1403, 256), (1409, 250), (1464, 243.6), (1460, 254), (1412, 258.6), (1406, 262)], 17.2, 2.4, .8, G, s, .6); p.append(bevel(q, .5, 2, 28)); p.append(txs('HNS PUMP 12', (1414, 269), (1460, 264), 16.2, s, M['wht'], 4, .6)); p.append(txs('ARC FIELD V/', (1414, 275.6), (1457, 271), 16.2, s, M['wht'], 4, .6))
    ST = [(1429, 290), (1456, 289), (1476, 326), (1490, 340), (1503, 337), (1512, 345), (1508, 361), (1491, 361), (1476, 361), (1469, 357), (1440, 318), (1434.6, 304), (1430, 302)]; o = cq(ST, 11, 11, 5.4, K, r=1.2); p.append(bevel(tidy(o), 1, 2, 28)); T3 = tree(p[-1])
    for s in (1, -1): p.append(lnC(T3, [(1452, 303), (1476, 326), (1480, 336), (1492, 354)], s, D, .7, .12, 5)); p.append(lnC(T3, [(1436, 306), (1452, 304), (1460, 290)], s, D, .7, .12, 5))
    FR = [(1490, 187), (1512, 184.6), (1529, 187), (1531, 250), (1525, 340), (1521, 354), (1508, 360), (1505, 346), (1511, 328), (1515, 280), (1515, 258), (1508, 240), (1494, 205)]; o = cq(FR, 17, 17, 7, K, r=1.4); p.append(bevel(tidy(o), 1.2, 2, 28))
    PD = [(1526, 184), (1543, 188), (1552, 199), (1555, 212), (1553, 226), (1539, 338), (1533, 350), (1525, 358), (1516, 358), (1520, 344), (1527, 250)]; o = cq(PD, 19.6, 19.6, 8, B, r=1.6); p.append(bevel(tidy(o), 1.8, 3, 28)); T4 = tree(p[-1])
    for s in (1, -1):
        for k in range(26):
            v = 196 + k * 6.2; e = (v - 200) * .115
            for g in (1, -1): a, b = (1531 - e * .55, v), (1549 - e, v + 9 * g - 2); p.append(lnC(T4, [a, b], s, M['bld'], .7, .12, 4)) if 194 < b[1] < 345 and 194 < v < 340 else None
    return J('Stock', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('hnx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    M['lens'] = simple('hnx_frs_scr', '#3fdfe8', rough=.08)
    for i, (n, a, b, k) in enumerate([('blu', '#26509f', '#20458a', {'metal': 0.5, 'rough': 0.27, 'wear': '#7f9fd6', 'edge': 0.35, 'scratch': 0.2, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('bld', '#12295a', '#0f234d', {'metal': 0.3, 'rough': 0.5, 'wear': '#4a66a0', 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whi', '#d8dbe0', '#ced2d8', {'metal': 0.05, 'rough': 0.42, 'wear': '#f0f2f5', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#8f949c', '#858a92', {'metal': 0.1, 'rough': 0.5, 'edge': 0.1, 'patch': 0, 'pits': 0}), ('gun', '#808287', '#74767b', {'metal': 0.7, 'rough': 0.38, 'wear': '#b4b7bd', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.2}), ('gud', '#4b4d52', '#424449', {'metal': 0.55, 'rough': 0.42, 'wear': '#8a8d94', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.2}), ('gr2', '#5d5f64', '#54565b', {'metal': 0.5, 'rough': 0.42, 'wear': '#9b9ea5', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.2}), ('gyd', '#55575b', '#4c4e52', {'metal': 0.4, 'rough': 0.45, 'wear': '#8a8d92', 'edge': 0.6}), ('chr', '#36383d', '#2f3136', {'metal': 0.35, 'rough': 0.48, 'wear': '#6c6f77', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('pol', '#45474c', '#3e4045', {'metal': 0.05, 'rough': 0.62, 'wear': '#74777e', 'edge': 0.45, 'scratch': 0.15, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('rub', '#26272a', '#212225', {'metal': 0.02, 'rough': 0.7, 'wear': '#4a4b4f', 'edge': 0.3, 'patch': 0, 'pits': 0}), ('blk', '#1c1d20', '#17181a', {'metal': 0.3, 'rough': 0.5, 'wear': '#46484d', 'edge': 0.5}), ('gla', '#1d5fae', '#174f95', {'metal': 0.2, 'rough': 0.35, 'wear': '#5fa8e8', 'edge': 0.2, 'patch': 0, 'pits': 0}), ('tea', '#1f7f8c', '#1a6d79', {'metal': 0.1, 'rough': 0.25, 'wear': '#6fd0da', 'edge': 0.4, 'patch': 0, 'pits': 0}), ('cyd', '#63d6e2', '#57c4d0', {'metal': 0, 'rough': 0.4, 'patch': 0, 'pits': 0}), ('drk', '#0c0c0d', '#090a0a', {'metal': 0, 'rough': 0.9, 'wear': '#1c1c1d', 'edge': 0.2}), ('stl', '#a6a8ad', '#989a9f', {'metal': 0.8, 'rough': 0.26, 'wear': '#c9ccd2', 'edge': 0.4, 'scratch': 0.25, 'dirt': 0.15}), ('stl2', '#aeb1b7', '#a2a5ab', {'metal': 0.85, 'rough': 0.28, 'wear': '#e0e3e8'}), ('wht', '#eef1f4', '#e6e9ed', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.05, 'dirt': 0.05, 'patch': 0, 'pits': 0}), ('bed', '#b6b9b7', '#a3a6a4', {'metal': 0.6, 'rough': 0.42, 'dirt': 0.15}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 99800 + i, **k)
    energy('cya', '#1fe9e6', 1.1); energy('tgl', '#1d5c60', .5); energy('tdk', '#12393d', .35); M['hol'] = simple('hnx_frs_hol', '#58e4ea', rough=.1)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('hnx_frs_gls', '#8fb4cc', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Shroud', build_shroud), ('Rails', build_rails), ('Emitter', build_emitter), ('Light', build_light), ('Pump', build_pump), ('Cowl', build_cowl), ('Receiver', build_receiver), ('Lower', build_lower), ('Grip', build_grip), ('Trigger', build_trigger), ('Sight', build_sight), ('Stock', build_stock)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticFrostHolo', FRO)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1282, 430); pr('TRIG', 1219, 360); pr('FORE', 830, 462); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'HARD N STIFF', {}, {'Trigger': at3(Xp(1220, 342), 0, Zp(1220, 342)), 'Pump': at3(Xp(830, 400), 0, Zp(830, 400))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
