# HE GON' LET IT CLANK heavy revolver (game id hgl, build id hgx). Traced through the photo camera (refcam/hgx_vp.py) on Rare Grade/He Gon' Let It Clank.jpg. Maker words and marks are our own.
# Moving: Cylinder, Trigger. Glow: GlowCyan (etched sight mark); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'hgx_vp.py'\""))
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
ZC, RH = -18.9, 30.6; AP = RH * math.cos(math.radians(22.5))                                  # cylinder axis height, hexagon radius, flat distance
def SH(e=0): return hs([(5.2, 28.7 + e), (8.2 + e * .5, 27.6 + e), (10.9 + e, 24.0 + e * .5), (12.0 + e, 19.4), (12.0 + e, -11.6), (9.6 + e, -15.4 - e)])      # upper shell: flat roof, rolled shoulder, wall
def SL(e=0): return hs([(11.0, 9.6 + e), (13.4 + e, 7.4), (13.4 + e, -11.4), (10.4 + e, -16.2 - e)])                                                         # lower step of the shell
def SR(e=0): return hs([(15.6, -18.6 + e), (17.0 + e, -20.2), (17.0 + e, -57.4), (14.6 + e, -84), (12.0 + e, -88.6 - e)])                                      # weight shroud: wall, crease, tucked lower wall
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
    for h in range(6): ph = 2 * math.pi * h / 6; out.append(mat(tube_path('bs', [c + (n * math.cos(ph + d * .3) + b * math.sin(ph + d * .3)) * r * .7 * k for c, n, b, d in fr], r * .42, m, 4), m))
    return join('brd', out)
def scr(u, v, Y, r, s, p): p += [disc(u, v, Y + .06, r * 1.3, 1.6, s, M['blk'], 36), disc(u, v, Y + .5, r * 1.12, 1.8, s, M['stl2'], 36), disc(u, v, Y + .56, r * .9, 1.8, s, M['blk'], 32), disc(u, v, Y + .7, r * .66, 1.9, s, M['stl'], 28), disc(u, v, Y + .75, r * .36, 1.9, s, M['drk'], 6)]
def build_barrel():                                                                        # muzzle brake block with arrow port, crowned muzzle, bore, dark side wall, under rail, rib with raised fin
    G, D, H, K = M['gun'], M['gud'], M['drk'], M['blk']; p = []
    o = xprism(hs([(6.2, 28.6), (10.5, 25.4), (10.5, -9.6), (7.4, -13.8)]), -1.0, -26.4, G)
    A = [(166, 188), (181, 188), (188, 210), (207.6, 237), (208.6, 244), (187, 275), (177, 277), (172, 273), (172, 268), (189, 248), (190, 240), (171.4, 214)]; B = [(194, 188), (212, 188), (214.6, 226), (207, 228.4), (198, 215)]
    for Q in (A, B): o = cut(o, yprism(tri(mx(cr(Q, 1, .14), 10.5)), -30, 30, H))
    o = cut(o, yprism(tri(mx(cr([(u + 15, v) for u, v in A], 1, .14), 10.5)), -30, -7.6, H)); o = cut(o, xprism([(-7.8, 8.6), (7.8, 8.6), (7.8, 22), (-7.8, 22)], Xp(169, 230, 10), Xp(214, 230, 10), H)); o = cut(o, lx(0, 0, [(9, 0), (9, 6.3), (-40, 6.3), (-40, 0)], H, 48)); o = bevel(tidy(o), .7, 2, 28); p.append(o); T = tree(o)
    q = lx(0, 0, [(.7, 6.2), (1.2, 7.0), (1.2, 8.6), (.6, 9.4), (-2, 9.4), (-2, 6.2)], M['gud'], 72); p.append(q); q = lx(0, 0, [(-2, 6.3), (-2, 7.4), (-60, 7.4), (-60, 6.3)], G, 56); p.append(q); p.append(lx(0, 0, [(-50, 0), (-50, 6.6), (-54, 6.6), (-54, 0)], H, 32))
    for s in (1, -1):
        p.append(disc(213.4, 305.4, 10.56, 1.5, 1.4, s, K, 32)); p.append(disc(213.4, 305.4, 10.72, 1.22, 1.4, s, M['stl'], 28)); addp(p, lnC(T, [(151, 206), (151.6, 322)], s, M['bed'], .22, .05, 4), lnC(T, [(221.6, 200), (227, 325)], s, K, .5, .05, 5), lnC(T, [(156, 200), (158, 326)], s, D, .3, .05, 5))
        p.append(rim(cr(A, 1, .14) + A[:1], 10.45, s, M['stl2'], .26)); p.append(rim(cr(B, 1, .14)[1:], 10.45, s, M['stl2'], .26))
    # dark wall seen inside the side cut-out
    o = skin_(SH(-1.5), [(226, 205), (330, 215), (440, 224), (520, 230), (560, 240), (600, 260), (600, 340), (226, 345)], 10.5, D, -20, -160); o = bevel(tidy(o), .6, 2, 28); p.append(o); T2 = tree(o)
    for s in (1, -1): addp(p, lnC(T2, [(232, 318), (400, 306), (572, 294)], s, K, .34, .05, 5), lnC(T2, [(322, 226), (340, 256), (369, 306)], s, M['bed'], .2, .06, 4), lnC(T2, [(238, 288), (256, 302), (276, 316)], s, M['bed'], .16, .06, 4), lnC(T2, [(338, 262), (350, 280)], s, M['bed'], .2, .06, 4), lnC(T2, [(286, 283), (292, 292)], s, M['bed'], .2, .06, 4))
    # under rail
    o = xprism(hs([(8.0, -12), (8.6, -13), (8.6, -17.6), (7.2, -20.4)]), Xp(214, 335, 8), -262, G); p.append(bevel(o, .5, 2, 28)); T3 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T3, [(232, 330), (232, 344)], s, K, .4, .05, 4))
    # rib and raised fin
    o = xprism(hs([(3.4, 29.5), (5.2, 28.9), (5.6, 28.2), (5.6, 26.6)]), -.4, Xp(925, 157, 4), D); p.append(bevel(o, .3, 2, 28)); T4 = tree(p[-1])
    o = cq([(150, 170), (152, 169), (303, 164.2), (308, 164.8), (347, 178), (347, 186), (150, 192)], 3.8, 3.8, 1.2, D, r=.8); p.append(bevel(tidy(o), .4, 2, 28)); T5 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T5, [(155, 174), (302, 167), (338, 177)], s, M['stl'], .24, .05, 5), lnC(T4, [(140, 189), (900, 162)], s, K, .3, .05, 8))
    return J('Barrel', p)
def build_shell():                                                                         # blue upper housing: swept cut-out, lower step, cable port, bracket lip, terminal block, strap over the cylinder
    B, K, H, BD = M['blu'], M['blk'], M['drk'], M['bld']; p = []
    C1 = [(576, 296), (575, 284), (570.6, 273), (563, 262), (552, 251), (540, 244.4), (520, 240), (440, 231.6), (330, 222), (227.4, 215)]
    P = [(227.4, 140), (1000, 100), (1131, 140), (1127, 157), (1129, 168), (1127, 188), (1121, 194), (1087, 197.4), (924, 204.6), (916, 207), (912, 214), (912, 330), (578, 345)] + C1
    o = skin_(SH(0), P, 12, B, -20, -380); o = bevel(tidy(o), .8, 2, 28)
    PL = [(446, 226), (548, 222), (912, 208), (912, 272), (909, 281), (903, 288), (903, 330), (578, 330), (578, 303)] + C1[:7] + [(500, 237.6), (446, 232)]
    PORT = [(648, 345), (648, 253), (652, 248), (660, 245.6), (786, 236), (792, 242), (793, 276), (712, 283), (703, 290), (695, 345)]
    CP = lambda Y: yprism(tri(mx(PORT, 13.4)), Y, 60, BD); CM = lambda Y: yprism(tri(mx(PORT, 13.4)), -60, -Y, BD)
    q = skin_(SL(0), PL, 13.4, B, -40, -300); q = cut(cut(q, CP(7.4)), CM(7.4)); q = bevel(tidy(q), .8, 2, 28); o = cut(cut(o, CP(7.6)), CM(7.6)); p += [o, q]; T, T2 = tree(o), tree(q)
    for s in (1, -1):
        q = pl([(630, 289), (630, 251), (634, 243), (645, 236), (778, 226), (786, 230), (786, 238), (780, 239), (657, 248), (650, 254), (648, 289)], 14.9, 3, 1.0, B, s, .7); p.append(bevel(tidy(q), .45, 2, 28)); p.append(rim([(650, 288), (651, 256), (659, 250), (782, 241)], 14.2, s, M['bed'], .18))
        q = pl([(784, 231), (793, 227), (829, 225), (834, 231), (835, 270), (827, 278.6), (797, 281), (788, 276)], 17.8, 6, 2.4, B, s, 1.0); q = bevel(tidy(q), .7, 2, 28); p.append(q); T3 = tree(q); addp(p, lnC(T3, [(792, 237), (828, 234.4)], s, M['bed'], .3, .05, 4), lnC(T3, [(796, 256), (797.6, 270)], s, M['wht'], .3, .05, 3))
        q = pl([(700, 298), (712, 287), (905, 276), (909, 281), (902, 288), (858, 291)], 13.9, 3, 1.2, B, s, .8); p.append(bevel(tidy(q), .4, 2, 28)); p.append(rim([(711, 287.6), (906, 277)], 13.6, s, M['bed'], .2))
        # screws, seams and edge wear
        p.append(lnC(T2, [(u + 3.0, v - 1.6) for u, v in C1[:6]], s, M['bld'], .5, .05, 4))
        scr(368.6, 215.6, 11.9, 2.1, s, p); scr(1111.6, 185, 11.9, 1.9, s, p)
        addp(p, lnC(T, [(236, 208), (330, 216.6), (440, 226)], s, M['bed'], .2, .05, 5), lnC(T2, [(556, 237), (640, 230), (905, 217.4)], s, M['bed'], .22, .05, 6), lnC(T2, [(553, 253), (571, 275), (577, 296)], s, M['bed'], .24, .05, 4), lnC(T2, [(584, 301), (646, 297)], s, M['bed'], .2, .05, 4), lnC(T, [(930, 203), (1000, 200.4), (1086, 196)], s, M['bed'], .2, .05, 5))
        for a, b in (((452, 219), (482, 187)), ((470, 208), (494, 186)), ((478, 206), (499, 186)), ((615, 238), (598, 288))): p.append(lnC(T if a[1] < 230 else T2, [a, b], s, M['bed'], .16, .06, 3))
        q = pl([(1084, 160), (1118, 158), (1126, 163), (1128, 170), (1127, 188), (1120, 194), (1086, 196)], 12.5, 2, .5, B, s, .8); p.append(bevel(tidy(q), .35, 2, 28)); scr(1111.6, 185, 12.5, 1.9, s, p)
    return J('Shell', [q for q in p if q])
def build_shroud():                                                                        # weight shroud: hollow C-section, raised side panel with two slanted ports, cable bay, sloped tail, front mass block
    B, K, H, BD, G = M['blu'], M['blk'], M['drk'], M['bld'], M['gun']; p = []; W = 17.0
    Q = [(-22.6, -10), (-22.6, -71), (-29.0, -92)] + mx([(300, 600), (432, 557), (463, 523), (580, 510), (594, 490), (598, 440), (590, 433), (735, 423), (803, 415), (809, 409), (810, 400), (806, 392), (704, 319), (696, 315.6)], W) + [(-150, -19.0), (-100, -10)]
    o = xl(SR(), [(-22.4, .84, 1, -50), (-26.2, 1, 1, -50), (-240, 1, 1, -50)], B); o = cut(o, yprism(tri(Q), -90, 90, B), op='INTERSECT')
    zt = -18.0; xe = Xp(500, 340, W)
    for s in (1, -1): w = xl([(s * 17.8, -25.4), (s * 11.2, -18.2), (s * 11.2, -8), (s * 24, -8), (s * 24, -25.4)], [(-10, 1, 1, 0), (xe, 1, 1, 0), (xe - 6, 1.16, 1, 0)], B); o = cut(o, w)
    o = cut(o, xprism(hs([(9.6, -21.4), (13.4, -28), (14.0, -56), (11.4, -76), (8, -80)]), 0, -58, H))
    BAY = [(536, 367), (560, 361), (640, 347), (690, 339), (706, 339.4), (720, 345), (730, 355), (736, 369), (737.4, 390), (736, 408), (731, 418), (722, 413), (590, 425.4)]
    o = cut(cut(o, yprism(tri(mx(BAY, W)), 5.4, 60, H)), yprism(tri(mx(BAY, W)), -60, -5.4, H)); TH = [(630, 290), (704, 290), (712, 362), (630, 366)]
    for s in (1, -1): o = cut(o, yprism(tri(mx(TH, 12)), min(s * 6, s * 14.6), max(s * 6, s * 14.6), H))
    HO = [(757 + 6.4 * math.cos(math.pi * i / 10), 404 + 11.6 * math.sin(math.pi * i / 10)) for i in range(20)]; o = cut(cut(o, yprism(tri(mx(HO, W)), 12.4, 60, K)), yprism(tri(mx(HO, W)), -60, -12.4, K)); SLT = pill((267.6, 380), (280.6, 392), 2.2); o = cut(cut(o, yprism(tri(mx(SLT, W)), W - 1.6, 60, K)), yprism(tri(mx(SLT, W)), -60, 1.6 - W, K))
    o = bevel(tidy(o), .8, 2, 28); p.append(o); T = tree(o)
    # raised panel
    PN = [(287, 574), (288, 520), (289.6, 436), (292, 422), (298, 411), (308, 404.6), (322, 401), (400, 390), (526, 370.6), (531, 372), (597.4, 438.6), (594, 490), (580, 510), (463, 523), (432, 556)]
    q = xprism(SR(1.5), -20, -160, B); q = cut(q, yprism(tri(mx(PN, 18.4)), -90, 90, B), op='INTERSECT')
    S1 = [(309, 480), (308, 474), (312, 468), (320, 465.4), (328, 467), (384, 513), (386, 520), (383, 528), (374, 534), (366, 534)]; S2 = [(393, 447), (392.6, 440), (397, 434.4), (404, 432.6), (411, 434), (465, 478), (467, 485), (464, 494), (455, 502), (446, 502)]
    for Q_ in (S1, S2):
        q = cut(q, yprism(tri(mx(cr(Q_, 1, .2), 18.4)), -60, 60, B)); p[0] = cut(cut(p[0], yprism(tri(mx(cr(Q_, 1, .2), 18.4)), 9, 60, H)), yprism(tri(mx(cr(Q_, 1, .2), 18.4)), -60, -9, H))
    q = bevel(tidy(q), .7, 2, 28); p.append(q); T2 = tree(q)
    for s in (1, -1):
        for Q_ in (S1, S2):
            c = cr(Q_, 1, .2); p.append(rim(c + c[:1], 17.5, s, M['blk'], .3))
        scr(523, 382.4, 18.4, 2.1, s, p); addp(p, lnC(T2, [(294, 478), (420, 465), (594, 442)], s, BD, .4, .05, 5), lnC(T2, [(534, 377), (596, 439)], s, M['bed'], .22, .05, 4), lnC(T2, [(300, 413), (322, 404), (400, 393), (520, 374.4)], s, M['bed'], .16, .06, 5), lnC(T, [(258, 366), (330, 361), (498, 346), (516, 335), (694, 318)], s, M['bed'], .22, .05, 5), lnC(T, [(706, 322), (806, 394)], s, M['bed'], .24, .05, 5), lnC(T, [(250, 380), (249, 480), (252, 530)], s, M['bed'], .2, .05, 5), lnC(T, [(592, 427.6), (728, 415)], s, M['bed'], .16, .05, 5))
        for a, b in (((330, 404), (382, 412)), ((452, 398), (506, 408)), ((486, 424), (512, 430)), ((440, 440), (452, 447)), ((540, 484), (562, 488)), ((490, 498), (548, 420)), ((296, 505), (290, 548)), ((325, 396), (356, 386))): p.append(lnC(T2, [a, b], s, M['bed'], .15, .06, 3))
        p.append(txs('H9', (781, 402), (797, 400), 17.0, s, M['bld'], 3, .7))
    p.append(xprism(hs([(8.2, -24), (8.2, -76)]), -32, -132, H))
    for i in range(4): x = -44 - i * 11; q = xprism(hs([(5.4, -87.4), (5.4, -89.3), (4.4, -89.9)]), x, x - 6.0, BD); p.append(bevel(q, .4, 1, 28))
    # mass block in the mouth
    o = xprism(hs([(11.0, -17.0), (13.4, -19.2), (13.4, -50), (10.0, -54.6)]), -11.4, -18.6, G); q = xprism(hs([(11.0, -17.6), (13.2, -19.6), (13.2, -49.4), (10.2, -54.0)]), -18.4, -32, D_ := M['gud']); p += [bevel(o, .9, 2, 28), bevel(q, .6, 2, 28)]
    o = xprism(hs([(10.0, -18.0), (12.0, -20), (12.0, -48.6), (9.0, -52.6)]), -10.2, -12.4, G); p.append(bevel(o, .6, 2, 28)); p.append(xprism(hs([(13.6, -19.6), (14.2, -20.4), (14.2, -49.4), (10.6, -54.6)]), -19.4, -20.2, K))
    for y, z in ((9.4, -21.6), (9.4, -47.4)):
        for s in (1, -1):
            for r, x, m, n in ((2.0, -10.0, K, 24), (1.6, -9.7, M['stl'], 24), (.8, -9.6, H, 6)): p.append(lx(s * y, z, [(x, 0), (x, r), (x - 2, r), (x - 2, 0)], m, n))
    for zz, h in ((-31.4, .5), (-38.6, .5)): p.append(xprism(hs([(2.6, zz + h), (2.6, zz - h)]), -10.0, -11, K))
    p += [xprism(hs([(3.1, -30.9), (3.1, -39.1), (2.4, -39.1), (2.4, -30.9)][:4]), -10.05, -11, K), xprism(hs([(1.0, -33.4), (1.0, -36.6)]), -10.0, -11, K)]
    for s in (1, -1): p += [disc(206, 372, 14.0, 1.5, 1.6, s, K, 24), disc(207, 450, 14.0, 1.5, 1.6, s, K, 24)]
    return J('Shroud', [q for q in p if q])
def build_cables():                                                                        # braided copper bundle, brass ferrules, thin feed lines, clip
    C, K, R, S2 = M['cab'], M['cad'], M['brs'], M['stl2']; p = []; r = 1.95
    LS = [[(762, 249, 10.6), (730, 247.6, 10.8), (700, 250.6, 11), (680, 259, 11.4), (665, 275, 11.8), (657, 295, 11.8), (654.6, 318, 11.6), (654, 340, 11.4), (646, 358, 11.4), (628, 371, 11.6), (600, 375.6, 11.8), (572, 370, 11.6), (545, 367.6, 11.4)],
          [(764, 259, 11.6), (732, 258, 11.8), (706, 261, 12), (690, 268, 12.4), (678, 284, 12.4), (672, 303, 12), (671.6, 325, 11.6), (672, 348, 11.4), (667, 368, 12), (650, 384, 12.4), (622, 390.6, 12.4), (592, 393, 12), (566, 394.4, 11.8)],
          [(764, 271, 12), (736, 270.6, 12.2), (716, 273, 12.4), (701, 281, 12.4), (691, 294, 12), (686, 312, 10.8), (684, 332, 9.6), (676, 362, 9.4), (664, 386, 10), (640, 402, 11), (610, 411, 11.8), (586, 414.6, 11.8), (560, 417, 11.4)],
          [(714, 373, 11.2), (696, 377, 11.2), (678, 385, 11), (660, 395.6, 10.4), (640, 402, 9), (610, 405, 8.6), (575, 404, 8.6)], [(714, 399, 11.8), (692, 401.6, 11.8), (668, 400, 11.6), (646, 393, 10.6), (630, 380, 9.4), (612, 366, 9), (590, 360.6, 9), (560, 362, 8.6)],
          [(714, 351, 9.4), (700, 352.4, 9.4), (688, 349, 9.2), (678, 340, 8.8), (672, 326, 8.4), (668, 308, 8.4)]]
    for L in LS: p += cab(L, r, C, K)
    FE = [(0, 0), (0, 1.0), (.42, 1.0), (.46, .9), (.56, .9), (.6, 1.12), (.9, 1.12), (.94, .8), (1, .8), (1, 0)]
    for s in (1, -1):
        for A, B in (((752, 249, 10.8), (794, 246, 10.8)), ((752, 271, 12.2), (794, 267.6, 12.2)), ((752, 259, 11.8), (794, 257, 11.8)), ((708, 373.6, 11.2), (738, 372.4, 11.2)), ((708, 399.6, 11.8), (738, 398.4, 11.8)), ((708, 351.4, 9.4), (738, 350, 9.4)), ((558, 368.6, 11.4), (530, 370, 11.4)), ((578, 394, 11.8), (550, 395.6, 11.8))): p.append(fit(A, B, 2.6, FE, R, s))
        # elbow terminal and feed lines
        q = pl(cr([(676, 200), (690, 198.4), (692, 214), (678, 215.6)], 1, .15), 15.6, 5, .8, S2, s, .6); p.append(bevel(q, .4, 2, 28)); p.append(disc(684, 208, 15.7, 1.6, 1, s, K, 24)); p.append(fit((688, 206, 14.4), (712, 203.6, 14.4), 2.5, [(0, 0), (0, 1.1), (.55, 1.1), (.6, .8), (.66, .8), (.7, 1.0), (1, .9), (1, 0)], R, s))
        W2 = [(708, 204, 14.2), (740, 207, 13.8), (780, 209.4, 13.6), (830, 208.6, 13.6), (872, 204, 13.6), (892, 196.4, 13.6), (912, 187.6, 13.6), (935, 183, 13.6), (1000, 180.8, 13.6), (1050, 178.4, 13.6), (1068, 174, 13.8), (1079, 164, 14), (1081, 152, 13.8), (1080, 143, 11)]; p.append(pipe(W2[:4], 1.15, M['chr'], s, 14)); p.append(pipe(W2[2:], 1.15, M['cop'], s, 14))
        p.append(pipe([(846, 242, 15), (862, 244.4, 15), (878, 242.6, 15), (889, 234, 14.8), (895, 220, 14.6), (903, 205, 14), (918, 196, 13.6), (940, 192.6, 13.6), (1000, 190.4, 13.6), (1056, 187.4, 13.6), (1077, 180, 13.8), (1090, 168, 14), (1095, 156, 13.8), (1090, 146, 11)], 1.15, M['chr'], s, 14))
        p.append(fit((832, 243.6, 14.8), (853, 242, 14.8), 2.5, [(0, 0), (0, 1.15), (.3, 1.15), (.36, .85), (.44, .85), (.5, 1.1), (.86, 1.1), (1, .7), (1, 0)], R, s)); q = pl([(937, 178), (949.6, 177.4), (950, 197.4), (938, 198)], 15.4, 3.4, .9, S2, s, .4); p.append(bevel(q, .3, 2, 28)); p.append(rim([(938, 187.4), (950, 187)], 15.4, s, K, .25))
    return J('Cables', p)
def build_cylinder():                                                                      # eight-sided, eight-shot cylinder: vented cartridge windows, chamber mouths, ratchet notches
    S, H, D, K, S2 = M['cyl'], M['drk'], M['gud'], M['blk'], M['stl2']; p = []; xf, xr = -267.4, -331.8
    HX = lambda R, a0=22.5, e=.0: [(R * math.cos(math.radians(a0 + 45 * k + d)), ZC + R * math.sin(math.radians(a0 + 45 * k + d))) for k in range(8) for d in (-3.4, 0, 3.4)]
    o = xl(HX(RH), [(xf, .955, .955, ZC), (xf - 1.4, 1, 1, ZC), (xr + 2, 1, 1, ZC), (xr, .95, .95, ZC)], S)
    zf = lambda u, v: CAM.at_y(u, v, AP); WN = [zf(*q) for q in [(1070, 265.6), (1069, 311), (990, 317.6)] + spl_([(984, 317), (972, 309), (963, 298), (962, 289), (968, 279), (979, 271.4)], 4) + [(988, 270)]]; IN = [zf(*q) for q in [(994, 275), (1066, 269.6), (1064, 306), (996, 311)]]; mz = ZC - sum(z for _, z in IN) / 4
    WN = [(x, z + mz) for x, z in WN]; IN = [(x, z + mz) for x, z in IN]
    x0_, x1_ = max(q[0] for q in IN), min(q[0] for q in IN); hz = (max(q[1] for q in IN) - min(q[1] for q in IN)) / 2; FR = [(x0_ + 1.2, ZC - hz - 1.2), (x0_ + 1.2, ZC + hz + 1.2), (x1_ - 1.2, ZC + hz + 1.2), (x1_ - 1.2, ZC - hz - 1.2)]; Ls = max(q[0] for q in WN) - x0_ + .6; Rs = hz + 2.2
    for k in range(8):
        o = cut(o, rotx(lx(AP + Rs - 4.4, ZC, [(x0_ + Ls * math.sin(math.pi / 2 * a / 8), Rs * math.cos(math.pi / 2 * a / 8) ** .8 if a < 8 else 0) for a in range(8, -1, -1)] + [(x0_ - 1.6, Rs), (x0_ - 1.6, 0)], S, 64), 45 * k)); o = cut(o, rotx(yprism(tri(FR), AP - 3.0, AP + 8, S), 45 * k)); nx = Xp(1040, 255, 24); c = rotx(xprism([(RH - 2.4, ZC - 1.9), (RH - 2.4, ZC + 1.9), (RH + 6, ZC + 1.9), (RH + 6, ZC - 1.9)], nx, nx - 8.4, H), 45 * k + 22.5); o = cut(o, c)
        o = cut(o, rotx(lx(0, ZC + 18.9, [(xf + 4, 0), (xf + 4, 5.3), (xf - 9, 5.3), (xf - 9, 0)], H, 36), 45 * k))
    o = bevel(tidy(o), .7, 2, 28); p.append(o)
    for k in range(8):
        fl = rotx(yprism(tri(IN), AP - 3.0, AP - 1.2, D), 45 * k); p.append(bevel(fl, .25, 1, 28)); x0, x1 = max(q[0] for q in IN), min(q[0] for q in IN); z0, z1 = min(q[1] for q in IN) + .8, max(q[1] for q in IN) - .8; n = 5; w = (x0 - x1 - 1.6) / n
        for i in range(n): a = x0 - .8 - i * w; q = rotx(yprism([(a - .35, z0), (a - .35, z1), (a - w + .35, z1), (a - w + .35, z0)], AP - 1.6, AP - .55, M['chr'] if k % 4 else M['gyd']), 45 * k); p.append(bevel(q, .3, 1, 28))
        if k in (0, 4):
            for i, w_ in enumerate(('602', '603', '472', '74')):
                for n_, ch_ in enumerate(w_): p.append(txs(ch_, (1016.6 + i * 13.4, 288 + n_ * 5.4 - i * .8), (1019.8 + i * 13.4, 287.8 + n_ * 5.4 - i * .8), AP - .5, 1 if k == 0 else -1, M['wht'], 2.6, 1.3))
        p.append(rotx(lx(0, ZC + 18.9, [(xf + .5, 5.0), (xf + .5, 6.3), (xf - .4, 6.8), (xf - 3, 6.8), (xf - 3, 5.0)], M['chr'], 40), 45 * k)); p.append(rotx(lx(0, ZC + 18.9, [(xf - 7, 0), (xf - 7, 2.4), (xf - 9.4, 4.8), (xf - 12, 5.0), (xf - 12, 0)], M['brs'], 28), 45 * k))
    f = xl(HX(RH * .84), [(xf + .3, 1, 1, ZC), (xf - 1, 1, 1, ZC)], M['chr']); 
    for k in range(8): f = cut(f, rotx(lx(0, ZC + 18.9, [(xf + 4, 0), (xf + 4, 5.3), (xf - 4, 5.3), (xf - 4, 0)], H, 36), 45 * k))
    p.append(f); p.append(lx(0, ZC, [(xf + 4, 0), (xf + 4, 5.0), (xf + 3, 6), (xf - 2, 6), (xf - 2, 0)], S2, 40)); p.append(lx(0, ZC, [(xr + 1, 0), (xr + 1, 20), (xr - 2.4, 20), (xr - 2.4, 0)], S2, 12))
    return J('Cylinder', p)
def build_mech():                                                                          # crane block, ejector rod, front frame post, lower lug
    G, D, H, K, S = M['gun'], M['gud'], M['drk'], M['blk'], M['stl']; p = []
    o = xprism(hs([(6, -14), (6.4, -48)]), Xp(640, 340, 6), -262, H); p.append(o)
    o = cq([(742, 329.6), (838, 318.6), (842, 323), (843, 331), (851, 339), (851, 347), (844, 366), (843.6, 398), (838, 408), (816, 412), (742, 418)], 13.4, 13.4, 2.6, G, r=1.0); CI = [(821 + 8.6 * math.cos(math.pi * i / 14), 350 + 10 * math.sin(math.pi * i / 14)) for i in range(28)]; o = pocket(o, CI, 13.4, 4.2, M['gyd']); GR = [(809, 375), (834, 372.6), (835, 387), (810, 389.4)]; o = pocket(o, GR, 13.4, 1.6, H); o = bevel(tidy(o), .5, 2, 28); p.append(o); T = tree(o)
    for s in (1, -1):
        for i in range(6): p.append(rim([(813.4 + i * 3.9, 377.4 - i * .4), (814 + i * 3.9, 387 - i * .4)], 12.5, s, S, .42))
        p.append(rim(CI + CI[:1], 13.3, s, M['bed'], .22)); addp(p, lnC(T, [(740, 334), (838, 323.4)], s, M['bed'], .3, .05, 5), lnC(T, [(820, 408), (842, 404)], s, K, .4, .05, 4), lnC(T, [(843, 340), (851, 339.4)], s, M['stl2'], .3, .05, 3))
        # ejector rod
        p.append(fit((726, 306, 9.4), (832, 296.6, 9.4), 3.3, [(0, 0), (0, .9), (.03, 1.12), (.16, 1.12), (.17, .9), (.2, .9), (.21, 1.15), (.33, 1.15), (.35, .72), (1, .72), (1, 0)], M['chr'], s)); 
        for i in range(5): p.append(rim([(732 + i * 2.6, 301 - i * .2), (732.4 + i * 2.6, 309 - i * .2)], 13.0, s, K, .22))
    o = cq([(700, 300), (728, 298), (728, 326), (700, 330)], 8.8, 8.8, 1, G, r=.8); p.append(o)
    # post in front of the cylinder: chamfered both ways, flared foot
    o = cq([(849, 288), (902, 287), (904, 300), (903, 350), (905, 392), (900, 416), (850, 421.6), (840, 411), (843, 398), (851, 384), (850, 370), (858, 353), (858, 303)], 16.2, 16.2, 3.4, G, r=1.0); p.append(bevel(tidy(o), .6, 2, 28)); T2 = tree(p[-1])
    for s in (1, -1):
        q = pl(cr([(863.6, 306), (872, 305.4), (872.6, 317.6), (864, 318.4)], 1, .16), 16.7, 1.2, .3, M['stl'], s, .3); p.append(q); C_ = cr([(863, 305.4), (872.6, 304.8), (873.2, 318), (863.4, 318.8)], 1, .16); p.append(rim(C_ + C_[:1], 16.3, s, K, .32)); addp(p, lnC(T2, [(860, 303.6), (902, 301)], s, M['stl2'], .3, .05, 4), lnC(T2, [(852, 389), (904, 383.6)], s, K, .3, .05, 4), lnC(T2, [(860, 306), (860, 352), (852, 384)], s, M['bed'], .22, .05, 5))
    o = cq([(845, 414), (897, 410), (897, 431), (863, 440), (858, 437)], 12.6, 12.6, 2.4, D, r=.8); p.append(bevel(tidy(o), .5, 2, 28))
    for s in (1, -1): p.append(disc(892, 424, 12.65, 1.7, 1, s, K, 24)); p.append(disc(892, 425, 12.72, 1.2, 1, s, D, 24))
    return J('Mech', [q for q in p if q])
def build_frame():                                                                         # blue rear frame, recoil shield, lower strap, hammer, rear bracket, spur cap, mark
    B, BD, G, K, H, S = M['blu'], M['bld'], M['gun'], M['blk'], M['drk'], M['stl']; p = []; W = 12.0
    o = cq([(1086, 158), (1127, 157), (1132, 172), (1139.6, 197), (1149, 217), (1161, 236), (1175, 252), (1186, 260), (1200, 265.4), (1219, 266.4), (1205, 287.4), (1186, 290), (1112, 296), (1103, 312), (1098, 330), (1089, 330), (1097, 300), (1096, 262), (1088, 226)], W, W, 1.6, B, r=1.2)
    CI = [(1195.6 + 5 * math.cos(math.pi * i / 12), 277 + 6.4 * math.sin(math.pi * i / 12)) for i in range(24)]; o = pocket(o, CI, W, 2.2, K); o = bevel(tidy(o), .6, 2, 28); p.append(o); T = tree(o)
    o = cq([(904, 384), (1050, 366), (1060, 363), (1073, 361), (1085, 345), (1094, 322), (1101, 305), (1112, 292), (1124, 291), (1118, 330), (1104, 356), (1086, 372), (1076, 388), (904, 407)], 11.4, 11.4, 2.0, BD, r=1.2); p.append(bevel(tidy(o), .6, 2, 28)); T2 = tree(p[-1])
    p += [xprism(hs([(10.4, 13.4), (10.4, 10.4)]), -263, -345, K), xprism(hs([(10.2, -47.9), (10.2, -50.6)]), -264, -340, K), xprism(hs([(10.6, 14), (10.6, -48.6)]), -334.6, -356, K)]
    # recoil shield
    o = xl([(24.0 * math.cos(math.radians(a)), ZC + 26.4 * math.sin(math.radians(a))) for a in range(0, 360, 6)], [(-333.6, 1, 1, ZC), (-336, 1.04, 1.02, ZC), (-341, 1.04, 1.02, ZC), (-343, .98, .98, ZC)], M['gud']); o = cut(o, xprism([(-40, 13), (40, 13), (40, 40), (-40, 40)], -300, -360, S)); p.append(bevel(tidy(o), .5, 2, 28))
    for s in (1, -1):
        p.append(disc(1054, 377, 11.5, 2.0, 1.2, s, K, 32)); p.append(disc(1054, 377.4, 11.6, 1.6, 1.2, s, G, 32)); addp(p, lnC(T2, [(908, 402), (1000, 392), (1072, 383)], s, M['bed'], .2, .05, 5), lnC(T2, [(910, 386), (1052, 368)], s, M['bed'], .16, .05, 5), lnC(T, [(1133, 176), (1141, 199), (1151, 219), (1163, 238), (1177, 253), (1190, 262)], s, M['bed'], .3, .06, 4))
        # maker mark of our own: hexagon round a bell with its clapper
        c = (1126.6, 248); HXO = [(1127, 220.6), (1145, 233.6), (1145.6, 263), (1126, 276.6), (1107, 263.6), (1108, 234)]; IN_ = [(c[0] + (u - c[0]) * .86, c[1] + (v - c[1]) * .86) for u, v in HXO]
        for i in range(6): j = (i + 1) % 6; p.append(pl([HXO[i], HXO[j], IN_[j], IN_[i]], W + .22, .4, .02, M['wht'], s, .05))
        p.append(pl([(1123, 234), (1130, 233.4), (1134, 240), (1135, 254), (1138, 259), (1116, 260.6), (1118.6, 255), (1119, 241)], W + .22, .4, .02, M['wht'], s, .1)); p.append(pl([(1124, 262.6), (1130, 262.2), (1130, 266.4), (1127, 268.4), (1124, 266.8)], W + .22, .4, .02, M['wht'], s, .1)); p.append(pl([(1126.2, 238), (1128, 237.8), (1128.2, 255), (1126.4, 255.2)], W + .3, .4, .02, M['blu'], s, .05))
        p.append(txs('HC-6 //', (1154, 274.6), (1185, 271.4), W + .1, s, M['wht'], 4, 1.0)); p.append(txs('IRON BELL WKS', (1143, 284), (1185, 280.4), W + .1, s, M['wht'], 3, .9))
    # spur cap
    o = cq([(1120, 291), (1205, 287), (1211, 283), (1221, 266), (1236, 268), (1246, 278.6), (1225, 281), (1212, 294), (1204, 296), (1122, 301), (1112, 306)], 11.2, 11.2, 2.2, BD, r=1.0); p.append(bevel(tidy(o), .6, 2, 28)); T3 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T3, [(1123, 298.6), (1204, 294), (1212, 291.4), (1224, 279.6), (1243, 278)], s, M['bed'], .26, .05, 5))
    # hammer
    o = cq([(1126, 178), (1139, 169), (1148, 178), (1152, 194), (1158, 214), (1165, 240), (1168, 256), (1140, 262), (1112, 230), (1112, 190)], 5.2, 5.2, 1.8, S, r=1.0); p.append(bevel(tidy(o), .5, 2, 28))
    # rear sight bracket
    o = cq([(1078, 122), (1131, 120.6), (1132, 159), (1078, 162)], 10.6, 10.6, 1.4, M['gun'], r=.8); CI = [(1117 + 3.8 * math.cos(math.pi * i / 12), 142 + 5.2 * math.sin(math.pi * i / 12)) for i in range(24)]; o = pocket(o, CI, 10.6, 2.4, K); o = cut(o, xprism([(-6.4, Zp(1120, 134, 0)), (6.4, Zp(1120, 134, 0)), (8.2, 60), (-8.2, 60)], -300, -420, D2_ := M['gud'])); p.append(bevel(tidy(o), .5, 2, 28)); T4 = tree(p[-1])
    for s in (1, -1): p.append(rim(CI + CI[:1], 10.6, s, M['stl2'], .24))
    return J('Frame', [q for q in p if q])
def widthx(o, L):                                                                          # half width scaled along the gun: L = [(x mm, factor)] front to back
    O0, ex, ey, ez = _ax(); k = ex.length_squared
    for v in o.data.vertices:
        d = v.co - O0; x = d.dot(ex) / k; f = L[0][1] if x >= L[0][0] else L[-1][1]
        for (a, fa), (b, fb) in zip(L, L[1:]):
            if b <= x <= a: f = fa + (fb - fa) * (a - x) / (a - b); break
        v.co += ey * (d.dot(ey) / k) * (f - 1)
    return o
def build_guard():                                                                         # guard with long front brace, screw boss
    G, K, S = M['gun'], M['blk'], M['stl']; p = []; W = 10.6
    OUT = [(824, 411), (836, 414), (866, 441), (899, 440), (900, 408), (1066, 388), (1080, 388), (1096, 402), (1108, 424), (1112, 452), (1111, 476), (1118, 490), (1110, 502), (1090, 517), (1066, 533), (1046, 543), (1014, 542), (965, 536.4), (936, 523), (900, 492), (868, 461), (826, 424)]
    IN = [(941, 462), (942, 442), (950, 427), (964, 416), (984, 410.4), (1036, 405.6), (1064, 402.6), (1082, 410), (1096, 428), (1104, 452), (1104, 478), (1096, 498), (1080, 516), (1060, 528), (1040, 533), (1012, 532.6), (964, 526), (953, 517), (943, 487)]
    o = cq(OUT, W, W, 2.2, G, r=1.4); o = cut(o, yprism(tri(mx(IN, W)), -40, 40, G)); o = widthx(o, [(Xp(822, 415), .56), (Xp(900, 480), .72), (Xp(960, 530), .92), (Xp(1010, 530), 1.0)]); o = soft(o, .9, 24); p.append(o); T = tree(o)
    for s in (1, -1):
        addp(p, lnC(T, [(902, 445), (939, 461)], s, M['stl2'], .32, .05, 4), lnC(T, [(945, 497), (955, 521), (966, 529.6), (1012, 536), (1040, 537), (1066, 529)], s, M['bed'], .24, .05, 4), lnC(T, [(903, 410), (1000, 398), (1064, 391)], s, M['bed'], .22, .05, 5), lnC(T, [(840, 422), (900, 476), (940, 512)], s, K, .3, .05, 5))
        for r, m, h in ((5.0, K, .1), (4.4, G, .3), (3.7, K, .36), (3.2, S, .6), (2.0, M['gud'], .7), (1.3, S, .9)): p.append(disc(919, 426, W * .755 + h, r, 1.4, s, m, 44))
        for a in (30, 150, 270): p.append(rim([(919 + 5 * math.cos(math.radians(a)), 426 + 6 * math.sin(math.radians(a))), (919 + 8.6 * math.cos(math.radians(a)), 426 + 10 * math.sin(math.radians(a)))], W * .755 + .64, s, K, .3))
    return J('Guard', [q for q in p if q])
def build_trigger():
    P = [(1027, 396), (1064, 392), (1067, 418), (1065, 440), (1059, 463), (1049, 485), (1035, 504), (1028, 506), (1015, 501), (1014, 498), (1028, 482), (1036, 463), (1039, 444), (1036, 424)]; P = [sil([q], 4.2, lambda u, v: .55)[0] if q in ((1036, 424), (1039, 444), (1036, 463), (1028, 482), (1014, 498), (1015, 501)) else q for q in P]; o = cq(cr(P, 1, .25), 4.2, 4.2, 1.5, M['stl'], r=1.0); o = soft(o, .8, 24); T = tree(o); p = [o]
    for s in (1, -1): addp(p, lnC(T, [(1052, 412), (1054, 440), (1048, 466), (1032, 492)], s, M['blk'], .36, .05, 4))
    return J('Trigger', [q for q in p if q])
def build_grip():                                                                          # steel grip frame with leather-grain panels, rubber front strap, lanyard lug
    G, K, R, LE = M['gyg'], M['blk'], M['rub'], M['lea']; p = []
    ROWS = [((1108, 296), (1214, 288), 11.0), ((1104, 312), (1217, 311), 11.6), ((1099, 332), (1212, 330), 12.2), ((1088, 358), (1219, 357), 12.8), ((1078, 384), (1236, 383), 13.2), ((1084, 408), (1252, 407), 13.8), ((1098, 432), (1265, 431), 14.4), ((1110, 462), (1276, 458), 14.8), ((1119, 496), (1286, 490), 15.0), ((1125, 530), (1293, 522), 15.0), ((1140, 562), (1298, 556), 15.0), ((1150, 594), (1301, 590), 15.2), ((1151, 622), (1299, 622), 15.4), ((1145, 648), (1286, 641), 15.4), ((1139, 668), (1262, 654), 15.2), ((1139, 682), (1236, 667), 14.4), ((1150, 690), (1208, 680), 12.4)]
    ROWS = [((a[0] + 1.5 + min(4, max(0, (a[1] - 440) / 18)), a[1]), (b[0] - 1.5 - min(4.5, max(0, (b[1] - 330) / 18)), b[1]), w * (.96 if a[1] < 400 else .86)) for a, b, w in ROWS]; o = slab_free(ROWS, 3.0, G); p.append(o); T = tree(o)
    o = cq([(1112, 299), (1206, 294), (1214, 291), (1226, 280), (1246, 279), (1232, 297), (1222, 312), (1214, 324), (1206, 345), (1196, 362), (1108, 360), (1106, 340)], 13.2, 13.2, 2.6, G, r=1.2); p.append(bevel(tidy(o), .8, 2, 28)); T0 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T0, [(1112, 356), (1112, 340), (1118, 308), (1124, 303), (1206, 298), (1216, 294), (1228, 283)], s, M['bed'], .24, .05, 5))
    A = [(1103, 398), (1120, 373), (1143, 373), (1156, 405), (1148, 422), (1138, 411)]; B = [(1160, 366), (1172, 367), (1186, 374), (1200, 385), (1216, 402), (1230, 424), (1242, 447), (1240, 459), (1233, 471), (1226, 471), (1171, 453), (1167, 440), (1163, 424), (1171, 412)]
    C = [(1121, 501), (1132, 496), (1152, 491), (1168, 491), (1176, 498), (1181, 514), (1187, 540), (1211, 622), (1211, 642), (1204, 656), (1192, 666), (1178, 669), (1156, 668), (1146, 661), (1147, 640), (1152, 610), (1140, 566), (1127, 540)]; E1 = [(1178, 476), (1186, 477), (1219, 487), (1238, 560), (1236, 566), (1213, 612)]; F1 = [(1244, 490), (1256, 492), (1263, 505), (1271, 535), (1276, 580), (1278, 627), (1226, 651), (1220, 641), (1222, 624), (1237, 594), (1249, 560), (1249, 530)]
    q = decal(p[0], cr(C, 1, .2), 13, R, 1.1); p.append(bevel(tidy(q), .5, 2, 40)); p += pips(tree(p[-1]), C, 3.6, .4, R, 9)
    for i, Q in enumerate((A, B, E1, F1)):
        q = decal(p[0], cr(Q, 1, .16), 14, LE, .55); q = bevel(tidy(q), .4, 2, 40); p.append(q); Tq = tree(q); p += pips(Tq, Q, 3.0, .46, LE, i + 3); c = cr(Q, 1, .16)
        for s in (1, -1): p.append(lnC(T, c + c[:1], s, K, .5, .05, 4)); cx, cy = sum(u for u, _ in Q) / len(Q), sum(v for _, v in Q) / len(Q); e = [(cx + (u - cx) * 1.05, cy + (v - cy) * 1.05) for u, v in c]; p.append(lnC(T, e + e[:1], s, M['bed'], .2, .05, 4))
    for s in (1, -1):
        for a, b in (((1185, 408), (1195, 435)), ((1191, 412), (1196, 426))): p.append(lnC(T, [a, b], s, K, .6, .6, 3))
        HX_ = [(1149, 453), (1158, 462), (1157, 478), (1146, 489), (1137, 480), (1138, 463)]; p.append(lnC(T, HX_ + HX_[:1], s, K, .34, .06, 3)); p.append(lnC(T, [(1142, 470), (1148, 463), (1153, 470), (1148, 480), (1142, 470)], s, M['bed'], .3, .06, 3))
        for L in ([(1245, 610), (1264, 601), (1275, 606)], [(1250, 617), (1262, 612), (1272, 618), (1276, 626)]): p.append(lnC(T, L, s, K, .5, .7, 4))
        h = CAM.at_y(1243, 479, 14); p += [disc(1243, 479, 14.6, 2.6, 2.4, s, K, 32), disc(1243, 479, 14.8, 2.0, 2.4, s, M['gud'], 32)]
    o = cq([(1232, 654), (1266, 640), (1272, 653), (1240, 671)], 15.4, 15.4, 1.8, M['stl'], r=.8); p.append(bevel(tidy(o), .5, 2, 28))
    return J('Grip', [q for q in p if q])
def build_optic():                                                                         # boxy open reflex sight on a bolted riser
    B, BD, K, H, G = M['blu'], M['bld'], M['blk'], M['drk'], M['gun']; p = []; W = 16.4; xf = -288.2
    o = xprism(hs([(11.0, 63.8), (W - .6, 59.2), (W, 42.6), (16.0, 37.4)]), xf, -350, B); PS = [(880, 20), (1008, 40), (1014, 67.6), (1048, 108.6), (1049, 116), (1036, 118), (1032, 130), (880, 145)]; o = cut(o, yprism(tri(mx(PS, W)), -60, 60, B), op='INTERSECT')
    WD = lambda e=0: hs([(10.4 - e, 61.4 - e), (13.4 - e, 58.2 - e * .5), (13.4 - e, 44.4 + e * .5), (11.6 - e, 42.0 + e)]); o = cut(o, xprism(WD(), -200, -420, H)); o = bevel(tidy(o), .7, 2, 28); p.append(o); T = tree(o); xl_ = xf - 5.0; OPX['x'] = xl_; OPX['c'] = (0, 51.6)
    q = cut(xprism(WD(-.05), xl_ + 1.2, xl_ - 1.6, K), xprism(WD(.9), xl_ + 5, xl_ - 6, K)); p.append(q); GPN.append(xprism(WD(.7), xl_ + .4, xl_ - .4, M['lens']))
    # base, electronics block, riser
    o = cq([(1036, 109.6), (1069, 106.4), (1104, 105), (1110, 110), (1111, 128), (1104, 131), (1036, 134)], 13.4, 13.4, 1.8, B, r=1.0); p.append(bevel(tidy(o), .6, 2, 28)); T2 = tree(p[-1])
    o = cq([(961, 131.6), (1022, 129), (1024, 131.4), (1066, 129.6), (1106, 127.6), (1107, 138), (1078, 140), (1074, 145), (1073, 154), (962, 158)], 13.6, 13.6, 1.4, B, r=1.0); p.append(bevel(tidy(o), .5, 2, 28)); T3 = tree(p[-1])
    o = cq([(1068, 136), (1106, 134), (1106, 154), (1068, 157)], 11.0, 11.0, .8, H, r=.6); p.append(o); o = xprism(hs([(12.4, 38.6), (13.0, 37.4), (13.0, 28), (8, 26)]), xf - .4, Xp(1106, 140, 12), BD); p.append(bevel(o, .6, 2, 28)); o = cq([(914, 160), (928, 133.6), (966, 132), (966, 162)], 8.4, 8.4, 2.0, BD, r=1.0); p.append(bevel(tidy(o), .6, 2, 28))
    q = xprism(hs([(5.0, Zp(1052, 107, 10) + .7), (5.0, Zp(1052, 107, 10) - 1)]), Xp(1046, 107, 6), Xp(1068, 105.6, 6), K); p.append(q)
    for s in (1, -1):
        scr(982.4, 145.6, 13.6, 2.5, s, p); scr(1057, 143.4, 13.6, 2.5, s, p); scr(1042.6, 119.4, 13.6 if 0 else 14.0, 2.0, s, p); q = pl([(1036, 116), (1050, 110), (1058, 116), (1066, 128), (1036, 130)], 14.0, 1.4, .4, B, s, .5); p.append(q)
        addp(p, lnC(T, [(977, 69.6), (1012, 69), (1046, 109)], s, M['bed'], .24, .05, 4), lnC(T, [(974, 118), (1030, 117)], s, K, .34, .05, 4), lnC(T2, [(1070, 108), (1071, 131)], s, K, .34, .05, 3), lnC(T3, [(966, 134), (1020, 131.6)], s, M['bed'], .22, .05, 4), lnC(T2, [(1052, 111.4), (1104, 109)], s, M['bed'], .18, .05, 4))
    # etched aiming mark behind the pane
    x = xl_ + .55; c = 51.6
    for a in range(4):
        d = [(1.6, 0), (4.4, .7), (4.4, -.7)]; t = math.pi / 2 * a; Q = [(y * math.cos(t) - z * math.sin(t), c + y * math.sin(t) + z * math.cos(t)) for y, z in d]; GLW.append(xprism(Q, x, x - .1, M['cya']))
    GLW.append(mat(tube_path('rt', [at3(x, 2.6 * math.cos(2 * math.pi * i / 40), c + 2.6 * math.sin(2 * math.pi * i / 40)) for i in range(41)], .16, M['cya'], 5), M['cya']))
    return J('Optic', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('hgx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#515d68', '#48535e', {'metal': 0.45, 'rough': 0.4, 'wear': '#a3aeb8', 'edge': 0.7, 'scratch': 0.55, 'dirt': 0.45, 'patch': 0.04, 'pits': 0.05}), ('bld', '#3d464f', '#363f48', {'metal': 0.4, 'rough': 0.45, 'wear': '#8d98a2', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.4}), ('gun', '#7a7975', '#6b6a66', {'metal': 0.75, 'rough': 0.4, 'wear': '#a9a8a2', 'edge': 0.7, 'scratch': 0.5, 'dirt': 0.45}), ('gud', '#50504e', '#464644', {'metal': 0.65, 'rough': 0.45, 'wear': '#7f7e7a', 'edge': 0.7, 'scratch': 0.6, 'dirt': 0.4}), ('gyg', '#6a6964', '#5c5b56', {'metal': 0.65, 'rough': 0.45, 'wear': '#94928a', 'edge': 0.7, 'scratch': 0.45, 'dirt': 0.5}), ('gyd', '#504f4a', '#474641', {'metal': 0.5, 'rough': 0.45, 'wear': '#8a8d92', 'edge': 0.6}), ('cyl', '#858482', '#757472', {'metal': 0.8, 'rough': 0.33, 'wear': '#b7b6b2', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.35}), ('chr', '#2c2d30', '#26272a', {'metal': 0.4, 'rough': 0.42, 'wear': '#6c6f77', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('rub', '#20242b', '#1b1f25', {'metal': 0.02, 'rough': 0.68, 'wear': '#3f434b', 'edge': 0.3, 'patch': 0, 'pits': 0}), ('lea', '#2b313a', '#252a32', {'metal': 0.02, 'rough': 0.6, 'wear': '#59616c', 'edge': 0.4, 'scratch': 0.1, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('blk', '#1c1d20', '#17181a', {'metal': 0.3, 'rough': 0.5, 'wear': '#46484d', 'edge': 0.5}), ('cab', '#93674f', '#7c5441', {'metal': 0.75, 'rough': 0.36, 'wear': '#e0a47e', 'edge': 0.8, 'scratch': 0.1, 'dirt': 0.3, 'patch': 0, 'pits': 0}), ('cad', '#3a1f14', '#2e180f', {'metal': 0.4, 'rough': 0.6, 'patch': 0, 'pits': 0}), ('cop', '#7f5f51', '#6b4e42', {'metal': 0.75, 'rough': 0.32, 'wear': '#d9a488', 'edge': 0.5, 'patch': 0, 'pits': 0}), ('brs', '#a98a52', '#927543', {'metal': 0.85, 'rough': 0.32, 'wear': '#e0c78e', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.35, 'patch': 0}), ('tea', '#1f7f8c', '#1a6d79', {'metal': 0.1, 'rough': 0.25, 'patch': 0, 'pits': 0}), ('drk', '#0c0c0d', '#090a0a', {'metal': 0, 'rough': 0.9, 'wear': '#1c1c1d', 'edge': 0.2}), ('stl', '#8d8c88', '#807f7a', {'metal': 0.8, 'rough': 0.32, 'wear': '#bdbcb6', 'edge': 0.5, 'scratch': 0.35, 'dirt': 0.3}), ('stl2', '#a6a59f', '#99988f', {'metal': 0.85, 'rough': 0.3, 'wear': '#dcdbd6'}), ('wht', '#c3cad0', '#b9c0c7', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('bed', '#9aa3aa', '#8b949b', {'metal': 0.6, 'rough': 0.42, 'dirt': 0.15}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 99900 + i, **k)
    energy('cya', '#58fff0', 1.3)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('hgx_frs_gls', '#22a9ac', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Shell', build_shell), ('Shroud', build_shroud), ('Cables', build_cables), ('Cylinder', build_cylinder), ('Mech', build_mech), ('Frame', build_frame), ('Guard', build_guard), ('Trigger', build_trigger), ('Grip', build_grip), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1180, 470); pr('TRIG', 1045, 440); pr('FORE', 430, 520); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'HE GON LET IT CLANK', {}, {'Trigger': at3(Xp(1050, 402), 0, Zp(1050, 402)), 'Cylinder': at3(-300, 0, ZC)})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
