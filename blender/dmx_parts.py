# DOMESTIC ASSAULTER energy carbine (game id dom, build id dmx). Traced through the photo camera (refcam/dmx_vp.py) on Rare Grade/Domestic Assaulter.jpg. Maker words and marks are our own.
# Moving: Mag, Trigger. Glow: GlowCyan; glass: GlassTubesCell, OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'dmx_vp.py'\""))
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


GLT = []
def slab_free(ROWS, pw, m, n=56, sub=5):                                                   # hand form: rounded sections between the traced front and back edges, smoothed along the length
    A = [CAM.at_y(*r[0], 0) + CAM.at_y(*r[1], 0) + (r[2],) for r in ROWS]; A = [tuple(2 * a - b for a, b in zip(A[0], A[1]))] + A + [tuple(2 * a - b for a, b in zip(A[-1], A[-2]))]; C = []
    for i in range(1, len(A) - 2):
        for j in range(sub + (i == len(A) - 3)): t = j / sub; C.append([.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*A[i - 1:i + 3])])
    V = []
    for fx_, fz, bx, bz, w in C:
        for i in range(n): t = 2 * math.pi * i / n; e = lambda q: math.copysign(abs(q) ** (2 / pw), q); g = e(math.cos(t)); V.append(tuple(at3((fx_ + bx) / 2 + (fx_ - bx) / 2 * g, w * e(math.sin(t)), (fz + bz) / 2 + (fz - bz) / 2 * g)))
    K_ = len(C); F = [(n * k + i, n * k + (i + 1) % n, n * k + n + (i + 1) % n, n * k + n + i) for k in range(K_ - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(n * (K_ - 1) + i for i in range(n))]
    return fix_(mat(_mesh('gf', V, F, m), m))
def skin_(sec, P, Y, m, x0=20, x1=-1300): return cut(xprism(sec() if callable(sec) else sec, x0, x1, m), yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT')      # layer that follows the section, cut to a traced side outline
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
def build_barrel():                                                                        # ported brake, light ring, barrel and collar
    G, K, D, H, A = M['gun'], M['blk'], M['gyd'], M['drk'], M['gry']; p = []
    o = lx(0, 0, [(-61, 12.4), (0 - 3, 12.4), (-3, 9.2), (0, 9.2), (0, 14.4), (-1, 15.2), (-5, 17.4), (-6.5, 17.8), (-61, 17.8), (-62, 17), (-62, 12.4)], G, 96)
    for a, b in ((67.5, 89.5), (98, 120), (128, 151)): o = cut(o, yprism(tri(mx(cr([(a, 299), (b - 3, 297), (b, 306), (b, 348), (b - 3, 356.6), (a + 4, 356.6), (a, 347)], 2, .3), 14)), -40, 40, K))
    p.append(bevel(tidy(o), .6, 2, 30)); p.append(lx(0, 0, [(-61, 0), (-61, 15.6), (-65, 15.6), (-65, 0)], K, 72))
    o = lx(0, 0, [(-64, 0), (-64, 17.2), (-64.6, 17.8), (-79, 18), (-81, 17.4), (-88, 14.9), (-106, 14.3), (-108, 13.4), (-111, 11), (-111, 0)], G, 96); p.append(bevel(o, .3, 1, 30)); T = tree(p[-1])
    glow(T, [(171, 288.6), (176, 292), (179.4, 299), (181, 309)], p, 1.3); glow(T, [(234, 319), (212, 320), (196, 321.4), (188.6, 325), (185, 333), (182, 344), (176.6, 353.6)], p, 1.4); p.append(lnC(T, [(165, 341), (172, 340.6)], 1, K, .8, .0, 3)); GLW.append(one([(-74.6, 18.1 * math.sin(t), 18.1 * math.cos(t)) for t in [-.55 + 1.1 * i / 10 for i in range(11)]], 1.0, M['cya'], 6))
    p.append(lx(0, 0, [(-3.2, 0), (-3.2, 12), (-3.4, 12.4), (-3.4, 0)], H, 40)) if 0 else None
    p.append(lx(0, 0, [(-50, 0), (-50, 12.5), (-62, 12.5), (-62, 0)], H, 48)); p.append(lx(0, 0, [(-110, 0), (-110, 11), (-112, 11.2), (-220, 11.2), (-220, 0)], M['gu3'], 80))
    p.append(bevel(lx(0, 0, [(-206, 0), (-206, 11.4), (-208, 13), (-213, 15.4), (-216, 16), (-243, 16.2), (-243, 0)], A, 88), .4, 2, 28)); p.append(lx(0, 0, [(-236, 0), (-236, 19), (-238, 21.4), (-243, 21.4), (-243, 0)], M['gr2'], 72)); p.append(lx(0, 0, [(-242, 0), (-242, 22.8), (-262, 22.8), (-262, 0)], K, 72))
    p.append(bevel(xprism(hs([(6, 25.4), (12.2, 23), (12.2, 6), (6, 4)]), -231, -236.5, M['gr2']), .8, 2, 28)); p.append(bevel(xprism(hs([(8, 26.4), (14, 23.4), (14, 6), (6, 4)]), -243, -249, A), .8, 2, 28)); return J('Barrel', p)
def build_block():                                                                         # black counterweight block with seams
    K, H = M['chr'], M['drk']; p = []; o = xprism(hs([(6.5, 44.9), (10.2, 42.2), (11, 24), (9, 18)]), Xp(461, 240, 10), Xp(655, 250, 10), K); o = cut(o, yprism(tri(mx([(603, 215), (603, 222.6), (654, 249), (680, 249), (680, 215)], 10)), -40, 40, K)); 
    p.append(bevel(tidy(o), 2.6, 4, 28)); T = tree(p[-1])
    for s in (1, -1):
        for u, d in ((534.6, 0), (564, 0), (582, 0)): p.append(lnC(T, [(u - 1, 226.4), (u + .8, 230.4), (u + 1.4, 254)], s, H, .5, .0, 3))
        bolt(612, 252.4, 10.8, 2.3, s, p, K)
    p.append(bevel(xprism(hs([(9, 23), (10, 20), (9, 14)]), -262, -345, H), .6, 1, 28)); return J('Block', p)
def bs(e=0): return hs(spl_([(4 + e * .3, 32 + e), (12 + e * .6, 30.2 + e * .9), (19.6 + e * .9, 25.4 + e * .6), (25 + e, 17.4), (27.6 + e, 8), (28.2 + e, -2), (27 + e, -13), (24.4 + e, -23), (20.6 + e, -33 - e)], 3))        # blue body: domed roof into broad cheeks, tucked under
def build_body():
    B, B2, K, H, A, L_ = M['blu'], M['bl2'], M['blk'], M['drk'], M['gry'], M['lgt']; p = []; Y = 27
    o = skin_(bs(), [(655, 234), (988, 222), (992, 234), (1000, 283), (1096, 277), (1096, 298), (1054, 300), (1048, 305), (942, 312), (905, 314.6), (897, 322), (862, 332), (700, 342), (668, 344), (655, 330)], Y, B); p.append(bevel(tidy(o), 1.4, 3, 24)); T = tree(p[-1])
    q = lx(0, -3, [(-259, 0), (-259, 24), (-261, 25.4), (-385, 25.6), (-385, 0)], B, 96); p.append(q); q = xprism(bs(1.0), Xp(642, 260, Y), Xp(660, 260, Y), B2); p.append(bevel(q, 1.2, 3, 24))
    p.append(bevel(xprism(hs([(20, -8), (24, -18), (23.6, -27), (16, -30)]), -238, -385, B2), 1.0, 2, 26))
    for s in (1, -1):
        for L in ([(660, 263.6), (726, 260.2), (729, 256), (728, 250), (722, 242.6)], [(853, 238), (861, 246), (869, 253), (877, 255.4), (957, 251.4)], [(955, 237), (958.6, 246), (958.8, 260), (954, 282), (944, 314)]): p.append(lnC(T, L, s, H, .34, .0, 5))
        p.append(txs('FOUNDRY', (888, 269.6), (941, 266), 28.3, s, M['wht'], 6.4, 1.35)); p.append(txs('PRECISION FIELD ARMS', (888, 275.6), (941, 272.6), 28.3, s, M['wht'], 2.3, 1.2))
        for i, w in enumerate(('AX 02234', 'EC FORWARD UNIT 41', 'R2 7743 SERIES', 'KEEP CELLS DRY')): p.append(txs(w, (690, 315.4 + i * 4.2), (690 + (16, 34, 32, 32)[i], 314.4 + i * 4.2), 27.2 - i * .35, s, M['wht'], 2.2, 1.3))
        q = pl(cr([(966, 296), (988, 293), (992, 296), (991, 303), (985, 306), (968, 306.6), (964, 303)], 1, .2), 28.8, 5, .9, B, s, 1.2); p.append(bevel(q, .6, 2, 26)); p.append(rim(cr([(964.6, 295.4), (988, 291.8), (993, 295), (992, 304), (986, 307.4), (967, 308), (963, 303)], 1, .2), 27.7, s, B2, .3))
    p += lay(T, [(791, 238.4), (793, 247), (791, 258), (777, 299), (753, 333.6)], [(801, 238), (803.4, 247), (801, 259), (786, 299), (763, 333)], M['wht'], 5, .1, True) + lay(T, [(808.6, 237.8), (811.6, 247), (810, 258), (795, 299), (772.6, 332.4)], [(840.6, 236.6), (843, 246), (841, 259), (826, 297), (806.6, 330.6)], M['wht'], 9, .1, True)
    q = cq([(899, 321), (968, 314.6), (971.6, 317), (972, 340), (968, 343), (907, 347)], 27, 27, 3, L_, r=1.2); p.append(bevel(q, 1.0, 2, 26)); q = cq([(890, 312), (1100, 296), (1100, 352), (896, 362)], 21, 21, 2, K, r=.8); p.append(q); q = cq([(960, 230), (1200, 246), (1206, 330), (985, 340)], 17, 17, 2, H, r=.8); p.append(q)
    q = cq([(972, 328), (980, 327.6), (980, 336), (972, 337)], 24, 24, 1, L_, r=.6); p.append(q); return J('Body', p)
def build_lamp():                                                                          # near-side light with its clamp, dial and cable
    A, G2, K, H, C = M['gry'], M['gr2'], M['blk'], M['drk'], M['rub']; p = []; Y = 39
    sq = lambda e: [(20 - e, 12 + e * .4), (23.5 - e * .6, 17.6 + e), (34 + e * .4, 17.6 + e), (39 + e, 11), (39.6 + e, -11), (35 + e * .4, -18.6 - e), (24 - e * .4, -18.6 - e), (20 - e, -12)]
    P = [(486, 273), (553, 270), (557.6, 277), (560.6, 291), (640, 287), (636, 274), (650, 261), (668, 262), (676, 270), (682.6, 292), (683.4, 334), (672, 347), (612, 354), (603, 350.6), (573, 322.6), (561, 330.6), (500, 336.4), (470, 337), (470, 274)]
    o = xprism(sq(0), -249, -400, A); o = cut(o, yprism(tri(mx(cr(P, 1, .1), Y)), 0, 80, A), op='INTERSECT'); o = cut(o, at3 and lx(29.6, 1.6, [(-240, 0), (-240, 8.6), (-262, 7.6), (-262, 0)], H, 40)); p.append(bevel(tidy(o), 2.2, 4, 28)); q = xprism([(21, 14), (36, 14), (39.6, 10), (39.6, -31), (35, -37), (21, -37)], -290, -420, A); q = cut(q, yprism(tri(mx(cr([(566, 300), (683, 291), (683.4, 334), (672, 347), (612, 354), (603, 350.6), (566, 316)], 1, .1), Y)), 0, 80, A), op='INTERSECT'); p.append(bevel(tidy(q), 1.4, 3, 28)); T = tree(join('jj', [_dup2(p[0]), _dup2(p[1])])); bpy.data.objects.remove(bpy.data.objects['jj'], do_unlink=True)
    q = xprism(sq(-1.5), -300, -392, A); q = cut(q, yprism(tri(mx([(556, 275), (640, 271), (640, 330), (556, 330)], Y)), 0, 80, A), op='INTERSECT'); p.append(bevel(tidy(q), .8, 2, 28)); p.append(lx(29.6, 1.6, [(-251.6, 6.2), (-251, 8.4), (-253, 8.6), (-253, 6.2)], K, 40)); p.append(lx(29.6, 1.6, [(-258, 0), (-258, 7.4), (-259, 7.4), (-259, 0)], M['lgt'], 40)); GLW.append(lx(29.6, 1.6, [(-256.6, 0), (-256.6, 4.2), (-258.2, 4.2), (-258.2, 0)], M['cya'], 32))
    ln = lambda L, m=H, r=.36, h=.0, st_=4: p.append(lnC(T, L, 1, m, r, h, st_))
    ln([(487, 304.4), (560, 301), (640, 296.6), (681, 292.6)]); 
    for u in (503, 516.6, 529.6, 541.6): ln([(u - 1.4, 298.4 - (u - 503) * .045), (u + 1, 298 - (u - 503) * .045), (u + 1.2, 303 - (u - 503) * .045)], H, .42)
    ln(cr([(610, 316), (613, 314), (671, 310.4), (674, 313), (674.6, 341), (671, 345), (613, 349), (610.4, 346)], 1, .1) + [(610, 316)], G2, .5)
    for u, v in ((618, 334), (664, 330.6)): q = pl(pill((u, v - 13), (u, v + 9), 3.6), 40.1, 1.2, .3, K, 1, .3); p.append(q); p.append(disc(u, v - 11, 40.4, 2.2, 1.2, 1, G2, 24))
    c = (661, 290); p.append(disc(*c, 43.4, 9.4, 9, 1, G2, 48)); p.append(disc(*c, 44.6, 8.2, 3, 1, M['gyd'], 48)); q = pl([(c[0] - 6, c[1] - 1), (c[0] + 6, c[1] - 3), (c[0] + 5, c[1] + 2), (c[0] - 4, c[1] + 4)], 45.4, 1.6, .5, K, 1, .5); p.append(q)
    q = pl(cr([(650, 260), (657, 259), (661, 268), (660, 280), (651, 282), (648, 270)], 1, .15), 42, 6, 1, G2, 1, .8); p.append(bevel(q, .7, 2, 28)); q = pl(cr([(658, 262), (666, 262), (666, 276), (659, 277)], 1, .15), 41.6, 6, 1, A, 1, .8); p.append(bevel(q, .7, 2, 28)); q = xprism([(8, 17), (25, 17), (25, 11), (8, 11)], -366, -384, K); p.append(q); q = xprism([(8, -8), (24, -8), (24, 2), (8, 2)], -256, -392, K); p.append(q)
    L = [(684, 284.6, 33), (712, 285, 36), (745, 288.6, 38), (780, 296, 38.5), (812, 306, 38), (843, 321, 37.4), (868, 336, 37), (890, 347.6, 37), (915, 355, 36.6), (940, 357, 36), (965, 353.4, 35), (985, 348.4, 34.4), (1004, 344.6, 34), (1020, 341, 31), (1036, 338, 26)]; p.append(pipe(L, 3.4, C, 1, 14))
    a, b = CAM.at_y(988, 347.6, 34.4), CAM.at_y(1012, 342.6, 33); p.append(one([(a[0], 34.4, a[1]), (a[0] - 3, 34.2, a[1] + .3), (b[0], 33, b[1])], 6.2, A, 28)); a = CAM.at_y(684, 284.6, 33); p.append(one([(a[0] + 6, 32, a[1]), (a[0] - 4, 33.6, a[1])], 5.2, M['gyd'], 24)); return J('Lamp', p)
def build_fore():                                                                          # grey lower shell, vents, under bar, bayonet-style front arm and foot
    A, G2, K, H, D = M['gry'], M['gr2'], M['chr'], M['drk'], M['gyd']; p = []; Y = 26
    sec = hs(spl_([(17, -9), (23.6, -13.6), (26.8, -21), (27.6, -31), (26.6, -41), (23, -50.4), (16.6, -58), (8, -62.6)], 3))
    P = [(457, 353)] + [(505, 351), (556, 346), (571, 345), (585, 355.6), (640, 354), (672, 350), (680, 341), (695, 340.6), (697, 384), (688, 379.4), (600, 387.6)] + spl_([(513, 395.6), (507, 404), (497, 410.6), (482, 414), (470, 411.6), (461, 402), (456, 386), (454, 370)], 3)
    o = skin_(sec, P, Y, A); F0 = Xp(454, 380, 26); o = cut(o, zpr([(F0 + 1, -9), (F0 + 1, 9), (F0 - 1.5, 15), (F0 - 6, 20.6), (F0 - 13, 25), (F0 - 24, 28.4), (-900, 28.4), (-900, -28.4), (F0 - 24, -28.4), (F0 - 13, -25), (F0 - 6, -20.6), (F0 - 1.5, -15)], -120, 60, A), op='INTERSECT')
    for v0, us in ((364.6, (631, 654, 677)), (376.6, (630.6, 653.6, 676))):
        for i, u in enumerate(us): v = v0 - i * 2.1; o = cut(o, yprism(tri(mx(cr([(u - 8.6, v - 3.2), (u + 8.6, v - 4), (u + 9, v + 1.6), (u + 6, v + 4), (u - 7, v + 4.4), (u - 9, v + 2)], 1, .15), Y)), 20, 60, H)); o = cut(o, yprism(tri(mx(cr([(u - 8.6, v - 3.2), (u + 8.6, v - 4), (u + 9, v + 1.6), (u + 6, v + 4), (u - 7, v + 4.4), (u - 9, v + 2)], 1, .15), Y)), -60, -20, H))
    p.append(bevel(tidy(o), 1.6, 3, 26)); T = tree(p[-1])
    for s in (1, -1): q = cq([(616, 354), (690, 350), (690, 384), (616, 386)], 20.4, 20.4, .5, H, r=.4) if s > 0 else None; p.append(q)
    p.append(bevel(xprism(hs([(8, -8), (14, -13), (14, -24), (8, -30)]), -223, -245, A), 1.4, 2, 28))
    q = cq([(415, 332), (460, 326), (462, 372), (440, 367), (424, 361)], 9.5, 9.5, 2.2, G2, r=1); p.append(bevel(q, 1.2, 2, 28))
    # under bar
    q = cq([(515, 396), (690, 379), (722, 383), (742, 393), (749, 404), (744, 425), (730, 421.6), (625, 414.4), (617, 407), (576, 400.4), (567, 407.4), (545, 407), (525, 402.6)], 15.5, 15.5, 3, G2, r=1.4); p.append(bevel(q, 1.4, 3, 28)); q = cq([(640, 392), (735, 397.6), (739, 404), (732, 421.6), (645, 417.6), (638, 409)], 16.6, 16.6, 2.4, D, r=1.4); p.append(bevel(q, 1.0, 2, 28)); T2 = tree(p[-1])
    # black foot and slotted arm
    F = [(447, 364), (456, 366), (482, 398), (509, 401), (453, 476), (447, 481), (439, 481.6), (429, 476), (427, 470), (427, 437), (443, 412), (444, 382)]; q = cq(cr(F, 1, .08), 16.6, 16.6, 1.6, K, r=1.4); p.append(bevel(q, 1.4, 3, 28)); T3 = tree(p[-1])
    AR = [(329, 401), (334, 398.6), (393, 393.4), (420, 366.6), (425, 364), (437, 364.4), (445, 371), (445, 411), (431, 434), (425, 435.4), (420, 425), (409, 421), (332, 428.6), (326, 421), (326, 409)]; q = cq(cr(AR, 1, .1), 15.3, 15.3, 1.8, K, r=1.4); q = cut(q, yprism(tri(mx(cr([(330, 410), (336, 406), (400, 400.6), (411, 402), (415, 407), (411, 413), (335, 423), (330, 418)], 1, .15), 15.3)), -40, 40, H)); q = cut(q, yprism(tri(mx(pc((421.6, 387.6), 6, 0, 345, 23), 15.3)), -40, 40, H)); p.append(bevel(tidy(q), 1.2, 3, 28))
    for s in (1, -1): bolt(442, 461.6, 16.5, 4.4, s, p, D); addp(p, lnC(T3, [(446, 382), (446, 414), (429, 440)], s, D, .5, .0, 4))
    return J('Fore', p)
def build_cells():                                                                         # power cells behind the clear cover
    K, H, S, D, C = M['blk'], M['drk'], M['stl'], M['gyd'], M['cya']; p = []; y0 = 7
    def cell(a, b, r, bands):
        (x0, z0), (x1, z1) = CAM.at_y(*a, y0), CAM.at_y(*b, y0); f = lambda t: (x0 + (x1 - x0) * t, z0 + (z1 - z0) * t)
        for t0, t1, k, m in bands:
            (xa, za), (xb, zb) = f(t0), f(t1)
            for s in (1, -1): (GLW if m is C else p).append(mat(_cyl(at3(xa, s * y0, za), at3(xb, s * y0, zb), r * k, m), m))
    cell((698, 361), (874, 346), 11.6, [(0, .05, .86, D), (.05, .08, 1, S), (.08, .14, .8, K), (.14, .165, .98, S), (.165, .355, .9, C), (.355, .375, 1.0, S), (.375, .43, .82, D), (.43, .45, .96, S), (.45, .54, .3, K), (.54, .56, 1, D), (.57, .6, 1.02, K), (.61, .64, 1.0, D), (.64, .71, .8, K), (.71, .73, .98, S), (.73, .9, .92, C), (.9, .92, 1.0, S), (.92, 1, .8, D)])
    for t in range(9): cell((698 + 29.9 + t * 3.6, 361 - (29.9 + t * 3.6) * .085), (698 + 30.9 + t * 3.6, 361 - (30.9 + t * 3.6) * .085), 10.6, [(0, 1, 1, M['tea'])]) if t % 2 == 0 else None
    cell((768, 392.6), (882, 403.6), 12.4, [(0, .1, .5, D), (.1, .24, .34, K), (.24, .3, .5, D), (.3, .42, .72, D), (.42, .5, .98, S), (.5, .53, 1.02, K), (.53, .8, .95, C), (.8, .83, 1.04, S), (.83, .93, .84, D), (.93, 1, .6, S)])
    for s in (1, -1):
        for L, r in (([(777, 347.6), (788, 347), (793, 342)], 1.2), ([(777, 358.6), (790, 358), (795, 361)], 1.2), ([(796, 393), (803, 392), (803, 401), (796, 402)], 1.6), ([(825, 377), (828, 369), (838, 365.6), (845, 368), (849, 376), (856, 381), (881, 377.4), (893, 377)], 1.3), ([(848, 382), (846, 388), (850, 392)], 1.2)): q = [CAM.at_y(u, v, 15.2) for u, v in L]; GLW.append(one([(x, s * 15.2, z) for x, z in q], r, C, 8))
        for L in ([(800, 400), (806, 409), (812, 412)], [(700, 379), (770, 385), (790, 372), (823, 370)]): q = [CAM.at_y(u, v, 15.5) for u, v in L]; p.append(one([(x, s * 15.5, z) for x, z in q], .9, D, 8))
    q = cq([(694, 343), (893, 333), (893, 352), (888, 424), (750, 422), (752, 404), (742, 393), (722, 383), (694, 378)], 1.6, 1.6, .3, H, r=.3); p.append(q); q = cq([(886, 334), (902, 332), (902, 420), (890, 438), (880, 438), (882, 420)], 19, 19, 2, K, r=1); p.append(bevel(q, 1, 2, 28))
    q = cq([(746, 418), (878, 431), (878, 437), (744, 425)], 16, 16, 1.6, D, r=.8); p.append(bevel(q, .8, 2, 28)); q = cq([(690, 339), (890, 329.6), (890, 334.6), (690, 344)], 19, 19, 1, K, r=.6); p.append(q)
    G = cq([(694, 343.6), (893, 333.4), (897, 352), (890, 418), (884, 433), (874, 436.4), (745, 424.4), (752, 410), (750, 402), (741, 391), (720, 382), (697, 379)], 20.6, 20.6, 3, M['cgl'], r=1.6); GLT.append(bevel(G, 1.4, 3, 28)); return J('Cells', p)
def _cyl(a, b, r, m, n=48):
    d = (b - a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); k = (at3(1, 0, 0) - at3(0, 0, 0)).length; e = min((b - a).length * .2, .5 * k); V = []
    for c, q in ((a, r * k - e), (a + d * e, r * k), (b - d * e, r * k), (b, r * k - e)): V += [tuple(c + (u * math.cos(2 * math.pi * i / n) + w * math.sin(2 * math.pi * i / n)) * q) for i in range(n)]
    return fix_(mat(_mesh('cy', V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)] + [tuple(range(n))[::-1], tuple(3 * n + i for i in range(n))], m), m))
def build_receiver():                                                                      # grey upper, blue cap with bracing cut-ins, lower rail and bolt handle
    A, G2, K, H, B, B2, D = M['gry'], M['gr2'], M['chr'], M['drk'], M['blu'], M['bl2'], M['gyd']; p = []
    rs = hs([(10, 34), (17, 32.6), (24, 24), (28.6, 8), (29, -30)]); P = [(989, 246), (997, 226.6), (1061, 226), (1067, 218), (1080, 216.6), (1090, 221), (1171, 220.6), (1183, 227), (1195, 246), (1200, 300), (985, 304), (982, 284)]
    o = skin_(rs, P, 26, A); p.append(bevel(tidy(o), 1.2, 2, 26)); T = tree(p[-1])
    WI = [(1066, 254), (1096, 252), (1096, 271), (1070, 272), (1066, 268)]; o = cut(p.pop(), yprism(tri(mx(WI, 28)), 22, 60, H)); o = cut(o, yprism(tri(mx(WI, 28)), -60, -22, H)); p.append(tidy(o)); 
    for s in (1, -1):
        if s > 0: rk = hs([(10.4, 34.5), (17.5, 33.1), (24.6, 24.2), (29.2, 8), (29.6, -30)]); q = skin_(rk, [(995, 232), (998, 229), (1027, 228.6), (1029, 236), (1064, 232), (1077, 229), (1077, 235), (1031, 242.4), (1021, 251), (997, 252), (994.6, 249)], 26, K); q = cut(q, xprism([(-9, 60), (9, 60), (9, -60), (-9, -60)], 20, -1300, K)); p.append(bevel(q, .3, 1, 28))
        bolt(1016.6, 271, 28.6, 4.4, s, p, G2); bolt(1050.4, 258, 28.4, 4.8, s, p, G2); q = pl([(1068, 256), (1084, 255), (1084, 268), (1070, 269)], 27, 4, .5, M['lgt'], s, .5); p.append(bevel(q, .5, 2, 28))
    q = cq([(1106, 231.6), (1172, 229), (1174, 240), (1106, 243)], 20.6, 20.6, 2, B2, r=1); p.append(bevel(q, .9, 2, 26))
    CS = hs([(15, 24.6), (26, 19.4), (31.4, 10), (31.8, -36)]); CP = [(1091, 242), (1095, 238), (1146, 235), (1170, 234.6), (1186, 243), (1218, 256.6), (1219, 283), (1216, 306), (1210, 309), (1192, 309.6), (1190, 291), (1096, 297.6), (1091.6, 294), (1095, 262)]; o = skin_(CS, CP, 30, B)
    TW = [[(1099, 271), (1119, 270), (1119, 288.6)], [(1123.6, 270), (1144, 269), (1144, 286.6)]]
    T0 = tree(o)
    for W in TW: o = groove(o, lambda e=0: hs([(15 + e, 24.6 + e), (26 + e, 19.4 + e), (31.4 + e, 10), (31.8 + e, -36)]), W, 30, 2.4, B)
    p.append(bevel(tidy(o), 1.4, 3, 26)); T = tree(p[-1])
    for W in TW: p += slope(T0, T, W, 2.6, B2, 3)
    for s in (1, -1):
        for L in ([(1145.6, 237), (1150, 262), (1149.6, 293)], [(1183, 256), (1182.6, 280), (1187, 284.6)], [(1100, 291.4), (1188, 286.6)]): p.append(lnC(T, L, s, H, .4, .0, 4))
        for L in ([(1153.4, 259), (1158, 240.6), (1169, 258)], [(1158.6, 246), (1165, 255.6)], [(1153, 256), (1158.4, 250), (1163, 258)], [(1155, 259.4), (1168, 258.6)]): p.append(lnC(T, L, s, M['wht'], .55, .1, 3))
        p.append(txs('57A', (1153, 281.6), (1162, 281), 32.1, s, M['wht'], 3.6, 1.2)); p.append(txs('MK4', (1153, 284.6), (1162, 284), 32.1, s, M['wht'], 1.6, 1.0))
    # lower rail
    R = [(986, 331), (1004, 326.6), (1050, 323), (1096, 317), (1105, 303.6), (1136, 301), (1168, 298), (1170, 312.6), (1209, 310.4), (1209, 332), (1167, 337), (1162, 347.6), (1032, 360), (1027, 352), (990, 357), (985, 346)]; q = cq(R, 29.6, 29.6, 3, A, r=1); p.append(bevel(q, 1.1, 2, 26)); T = tree(p[-1])
    for s in (1, -1):
        for L in ([(1012, 332), (1126, 323.6)], [(1012, 343.4), (1126, 334.6)]): p.append(lnC(T, L, s, H, .8, .0, 5))
        p.append(lnC(T, [(1106, 312), (1132, 310), (1138, 301)], s, G2, .4, .0, 4)); p.append(lnC(T, [(1170, 330), (1168, 335), (1160, 338.6), (1158, 336)], s, H, .4, .0, 3)); p.append(lnC(T, [(1168, 312), (1168, 300)], s, H, .4, .0, 3)); p.append(disc(1117, 346, 29.9, 1.6, 1, s, H, 20)); p.append(disc(1019, 348.6, 29.9, 1.2, 1, s, H, 20))
        q = pl(cr([(1134, 326), (1154, 324.6), (1158, 328), (1157.6, 338), (1137, 342.4), (1132, 339)], 1, .15), 30.6, 4, .8, A, s, 1); p.append(bevel(q, .6, 2, 28)); p.append(lnC(T, cr([(1133, 325), (1155, 323.4), (1159.6, 327), (1159, 339), (1137, 344), (1131, 340)], 1, .15) + [(1133, 325)], s, H, .4, .0, 3))
        q = pl(cr([(1179, 334.6), (1208, 331.4), (1206, 371), (1183, 375), (1170, 353)], 1, .06), 29.6, 12, 2, A, s, 1.2); p.append(bevel(q, 1.0, 2, 26)); q = cq([(1021, 353), (1027, 353), (1027, 361), (1021, 361)], 24, 24, .6, M['lgt'], r=.5) if s > 0 else None; p.append(q)
        q = pl(cr([(1168, 301), (1190, 300), (1190, 311), (1169, 312)], 1, .08), 27, 6, .8, K, s, .6); p.append(q)
    c = CAM.at_y(1078, 313, 46); 
    for s in (1, -1): p.append(bevel(lathe3 and mat(_cyl(at3(c[0], s * 26, c[1]), at3(c[0], s * 45, c[1]), 7.4, B2), B2), .6, 2, 28)); p.append(mat(_cyl(at3(c[0], s * 44, c[1]), at3(c[0], s * 46.4, c[1]), 6.6, B2), B2)); p.append(mat(_cyl(at3(c[0], s * 46, c[1]), at3(c[0], s * 46.9, c[1]), 3.6, D), D)); p.append(mat(_cyl(at3(c[0], s * 46.6, c[1]), at3(c[0], s * 47.2, c[1]), 1.8, H), H))
    return J('Receiver', p)
SKF = lambda e=0: hs([(17.6 + e, -20), (18 + e, -60), (17.4 + e, -130), (15 + e, -224), (11 + e, -231)])
def build_frame():                                                                         # blue lower frame with trigger hook, thumbhole and stock cheek
    B, B2, K, H, R_, A, G2 = M['blu'], M['bl2'], M['chr'], M['drk'], M['rub'], M['gry'], M['gr2']; p = []; Y = 17.6
    P = [(894, 350), (1168, 344), (1182, 374), (1207, 371), (1210, 331), (1262, 303.6), (1313, 300), (1311, 336), (1302, 344), (1231, 379), (1217, 419), (1114, 466), (1100, 470), (1086, 477), (1077, 500), (1083, 520), (1078, 545), (1067, 577), (1061, 580), (1058, 566), (1061, 555), (1061, 537), (1046, 538), (1037, 519), (1037, 511), (1024, 437), (992, 437), (982, 440), (975, 452), (978, 488), (972, 495), (968, 490), (966, 466), (944, 465), (930, 458), (914, 436), (897, 446), (890, 440), (893, 400)]
    H1 = [(918, 402), (922, 394), (930, 376), (944, 369.6), (990, 368), (1002, 375), (1007, 392), (1002, 410), (988, 420), (972, 427), (958, 441), (946, 448), (935, 445), (922, 431), (918, 415)]; H2 = [(1056, 362), (1148, 353), (1157, 361), (1165, 385), (1162, 406), (1153, 421), (1093, 448), (1050, 425), (1038, 406), (1035, 386), (1041, 372)]
    o = skin_(SKF, P, Y, B); o = cut(o, yprism(tri(mx(cr(H1, 1, .2), Y)), -40, 40, B)); o = flare(o, H1, 16.8, 7, 4.4, B); o = cut(o, yprism(tri(mx(cr(H2, 1, .2), Y)), -40, 40, K)); o = tidy(o); p.append(bevel(o, 1.1, 3, 28)); T = tree(p[-1])
    # black thumbhole liner
    q = yprism(tri(mx(cr([(1050, 352), (1152, 344), (1164, 358), (1171, 385), (1168, 409), (1157, 427), (1093, 455), (1044, 429), (1032, 408), (1029, 386), (1036, 368)], 1, .2), 15.6)), -15.6, 15.6, K); I2 = [(1064, 364), (1122, 357), (1129, 366), (1134, 386), (1131, 401), (1123, 412), (1086, 435), (1058, 419), (1048, 404), (1045, 387), (1050, 374)]; q = cut(q, yprism(tri(mx(cr(I2, 1, .2), 15.6)), -40, 40, K)); q = flare(q, I2, 15.2, 11, 11, K); p.append(tidy(q))
    for s in (1, -1):
        addp(p, lnC(T, H2 + H2[:1], s, B2, .4, .0, 5), lnC(T, [(893, 401.6), (922, 400)], s, H, .4, .0, 4), lnC(T, [(903, 384), (901.6, 390), (904, 394)], s, H, .4, .0, 3), lnC(T, [(920, 384), (919, 390), (921, 394)], s, H, .4, .0, 3), lnC(T, [(1034, 442), (1040, 431), (1046, 429), (1092, 452), (1156, 426)], s, B2, .5, .0, 5), lnC(T, [(1030, 445), (1037, 496), (1042, 502), (1052, 502), (1076, 491)], s, B2, .5, .0, 5), lnC(T, [(1078, 545), (1068, 576)], s, B2, .3, .0, 4))
        q = pl(cr([(1034, 456), (1046, 458), (1050, 470), (1054, 495), (1044, 499)], 1, .08), 18.1, 3, .5, A, s, .6); p.append(bevel(q, .5, 2, 28)); bolt(1074, 520.4, 17.4, 2.8, s, p, G2); L = cr([(1065, 560.6), (1069.6, 561), (1068, 569.6), (1062.6, 569)], 1, .15); q = pl(L, 17.6, 2, .3, M['cya'], s, .3); GLW.append(q)
        q = pl(cr([(1279, 313.6), (1311, 311.4), (1311, 319.6), (1279, 322)], 1, .05), 17.9, 1, .2, H, s, .2); p.append(q); q = pl([(1282, 315), (1302, 313.6), (1302, 319), (1282, 320.6)], 18.0, 1.0, .2, G2, s, .2); p.append(q)
    # stock slot frame
    q = yprism(tri(mx([(1229, 379), (1303, 343), (1306, 376), (1214, 421)], 16)), -15.4, 15.4, K); W = [(1238, 384), (1299, 353), (1300, 371), (1232, 404)]; q = cut(q, yprism(tri(mx(cr(W, 1, .1), 15)), -40, 40, K)); q = flare(q, W, 15.0, 5, 3, K); p.append(tidy(q))
    # hook pad and finger pad
    q = cut(yprism(tri(mx([(886, 438), (893, 444), (905, 440), (914, 434.6), (921, 443), (931, 459), (945, 465), (966, 464), (971, 471)] + spl_([(974, 494), (960, 498), (940, 500), (916, 494.6), (897, 480), (887, 460), (886, 446)]), 18)), -40, 40, R_), xprism(hs([(18, -90), (19.2, -110), (18.6, -146), (14, -158)]), -400, -700, R_), op='INTERSECT'); F0 = Xp(886, 450, 18); q = cut(q, zpr([(F0, -4), (F0, 4), (F0 - 3, 9), (F0 - 9, 14), (F0 - 20, 18), (F0 - 34, 19.8), (-720, 19.8), (-720, -19.8), (F0 - 34, -19.8), (F0 - 20, -18), (F0 - 9, -14), (F0 - 3, -9)], -200, -60, R_), op='INTERSECT'); p.append(bevel(tidy(q), 2.4, 4, 28)); T2 = tree(p[-1])
    for s in (1, -1): bolt(942.6, 475.6, 18.9, 2.7, s, p, R_)
    q = slab_free([((998, 436), (1030, 434), 14.4), ((1003, 470), (1036, 466), 15.4), ((1008, 498), (1041, 494), 15.4), ((1011, 521), (1043, 517), 14.8)], 2.7, R_); p.append(q); q = slab_free([((1012, 517), (1050, 513), 15.8), ((1014, 528), (1056, 524), 15.8), ((1021, 535), (1062, 533), 15.0)], 3, B); p.append(q); q = slab_free([((1027, 534), (1058, 530), 13.0), ((1028, 550), (1062, 545), 13.4), ((1035, 564), (1060, 560), 13)], 2.6, G2); p.append(q)
    for s in (1, -1): q = pl(cr([(1043, 541), (1057, 540.6), (1055, 556), (1050, 563)], 1, .1), 14.2, 3, .6, M['tea'], s, .8); p.append(bevel(q, .6, 2, 28))
    q = slab_free([((1035, 558), (1064, 554), 14.8), ((1036, 568), (1067, 564), 14.8), ((1043, 579), (1067, 573), 14.4), ((1055, 587), (1065, 582), 12)], 2.8, B); p.append(q); return J('Frame', p)
def build_trigger():
    K = M['blk']; q = cq([(950, 372), (992, 368), (994, 380), (986, 389)] + spl_([(986, 389), (976, 396), (971, 407), (970.6, 421)], 3) + [(958, 422)] + spl_([(958, 422), (958, 402), (956, 388), (950, 379)], 3), 5, 5, 1.6, K, r=1.2); return J('Trigger', [bevel(q, 1.2, 3, 28)])
def build_mag():
    A, G2, K, D = M['gry'], M['gr2'], M['chr'], M['gyd']; p = []; q = cq([(1077, 548), (1083, 541), (1098, 507), (1113, 482), (1156, 462), (1157, 480), (1167, 556), (1167, 580), (1145, 606), (1098, 624), (1091, 600)], 14.6, 14.6, 2.6, G2, r=1.4); p.append(bevel(q, 1.2, 3, 28)); T = tree(p[-1])
    q = cq([(1095, 612), (1120, 606), (1164, 574), (1169, 573), (1170, 580), (1156, 598), (1130, 616), (1098, 629), (1095, 624)], 15.8, 15.8, 2.4, A, r=1.4); p.append(bevel(q, 1.0, 2, 28)); PD = [(1103, 500), (1112, 485), (1154, 467), (1149, 480), (1142, 499), (1150, 552), (1165, 556), (1164, 577), (1126, 600), (1120, 596)]
    for s in (1, -1):
        q = pl(cr(PD, 1, .08), 15.8, 3, .9, M['chr'], s, 1.2); p.append(bevel(q, .8, 2, 28)); q = pl(cr([(1149, 484), (1155, 482), (1165, 553), (1154, 555), (1151, 550), (1143, 500)], 1, .08), 15.4, 3, .6, M['tea'], s, .6); p.append(bevel(q, .5, 2, 28)); T2 = tree(p[-2]); L = [(1147, 483), (1142, 492), (1141.4, 500), (1150, 550), (1152.6, 555), (1157, 556)]; q = [CAM.at_y(u, v, 16) for u, v in L]; GLW.append(one([(x, s * 16, z) for x, z in q], .95, M['cya'], 8))
        q = pl(cr([(1094, 548), (1109, 549), (1113, 587), (1106, 599), (1102, 594)], 1, .08), 14.9, 1.0, .3, D, s, .4); p.append(q); q = pl(cr([(1096, 552), (1106, 552.6), (1109, 586), (1104, 592)], 1, .08), 15.1, 1.0, .3, A, s, .4); p.append(q)
    return J('Mag', p)
def build_stock():
    B, B2, A, G2, K, H, D = M['blu'], M['bl2'], M['gry'], M['gr2'], M['chr'], M['drk'], M['gyd']; p = []; Y = 17
    ts = hs(spl_([(3, 12.4), (8, 11.2), (13, 7.4), (16.4, 1), (17.8, -7), (17.6, -30)], 3)); q = skin_(ts, [(1190, 247), (1215, 243), (1290, 238.4), (1304, 240), (1318, 247), (1329, 259), (1335, 269), (1331, 275), (1240, 280), (1219, 292), (1190, 296)], Y, B); p.append(bevel(tidy(q), 1.6, 3, 26)); T = tree(p[-1])
    fs = lambda e=0: hs([(14 + e, 0), (16.6 + e, -10), (16.8 + e, -100), (15.8 + e, -156)]); OUT = [(1206, 314), (1219, 299), (1241, 281), (1330, 274.6), (1335, 277), (1336.4, 300), (1336, 330), (1333, 372), (1327, 392), (1316, 408), (1304, 416), (1293, 418), (1220, 457), (1212, 455), (1204, 441), (1216, 426), (1298, 384), (1311, 374), (1314, 330), (1314, 301), (1262, 304), (1210, 332)]; q = skin_(fs, OUT, Y, A); p.append(bevel(tidy(q), 1.6, 3, 28)); T2 = tree(p[-1])
    q = cq([(1184, 446), (1204, 440), (1213, 455), (1219, 458), (1210, 458), (1194, 453)], 15.4, 15.4, 2, K, r=1); p.append(bevel(q, 1.0, 2, 28)); q = cq([(1270, 411), (1296, 395), (1302, 399), (1303, 416), (1293, 419), (1252, 442), (1262, 420)], 17.4, 17.4, 2, K, r=1); p.append(bevel(q, 1.0, 2, 28)); q = cq([(1160, 446), (1214, 420), (1216, 430), (1206, 440), (1160, 462)], 14, 14, 1.6, A, r=1); p.append(bevel(q, .8, 2, 28))
    q = cq([(1300, 300), (1320, 300), (1316, 372), (1298, 384), (1296, 340)], 12, 12, 1, B2, r=.6); p.append(q); q = cq([(1200, 286), (1330, 268), (1330, 290), (1312, 306), (1262, 306), (1200, 334)], 12, 12, 1, H, r=.6); p.append(q)
    q = cq([(1084, 478), (1112, 462), (1113, 470), (1180, 440), (1206, 428), (1206, 437), (1182, 449), (1158, 458), (1112, 482), (1099, 505), (1080, 548), (1077, 545), (1084, 520), (1077, 500)], 18.6, 18.6, 2, A, r=1); p.append(bevel(q, 1.0, 2, 28)); T3 = tree(p[-1])
    for s in (1, -1):
        for L, t in (([(1220, 263), (1260, 260.4), (1317, 257)], T), ([(1311, 243.6), (1317.6, 251), (1320, 264), (1319, 273)], T), ([(1318, 277), (1318, 298)], T2), ([(1219, 300), (1232, 292.6), (1250, 289.6), (1314, 285)], T2), ([(1318, 298), (1336, 296.6)], T2), ([(1221, 441), (1262, 420)], T2), ([(1208, 440), (1300, 392)], T2)): p.append(lnC(t, L, s, H if L[0][0] != 1208 else M['lgt'], .4, .0, 4))
        for i in range(9): u = 1281.5 + i * 3.3; p.append(lnC(T2, [(u, 280.4 - i * .2), (u + .3, 299.4 - i * .2)], s, H, .62, .0, 4))
        for u, v in ((1328.4, 291), (1330.6, 314), (1329.6, 342.6)): bolt(u, v, 16.8, 3.2, s, p, G2)
    p += lay(T, [(1243.4, 245), (1248.6, 252), (1249, 262), (1243, 278)], [(1251.4, 244.6), (1256.4, 251.6), (1256.4, 262), (1250, 277.6)], M['wht'], 4, .1, True) + lay(T, [(1257.6, 244.4), (1262, 251.4), (1262, 262), (1255.6, 277.2)], [(1279, 243), (1284.4, 250.6), (1283.4, 261), (1277, 276)], M['wht'], 6, .1, True)
    return J('Stock', p)
def build_optic():                                                                         # short rail, blue mount, open hood sight, sensor ramp and the projected grid
    K, H, B, B2, A, D, S2 = M['blk'], M['drk'], M['blu'], M['bl2'], M['gry'], M['gyd'], M['stl2']; p = []
    o = xprism(hs([(14, 45), (17, 43.4), (17, 41.4), (12.4, 38.6), (12.4, 30)]), -655, -727, K); 
    for i in range(6): a = -661 - i * 11.6; o = cut(o, xprism(hs([(20, 60), (20, 42.4)]), a, a - 5, K)) if not -712 < a < -668 else o
    p.append(bevel(tidy(o), .5, 1, 28))
    o = cq([(994, 218), (999, 205.6), (1003, 203), (1010, 188.4), (1024, 187.6), (1029, 200), (1036, 206), (1036, 215), (1031, 217.6)], 13.8, 13.8, 2.2, B, r=1.2); xa, xb, zz = Xp(1000, 188, 12), Xp(1031, 188, 12), Zp(1015, 188, 12); o = cut(o, xprism(hs([(8.6, zz + 6), (8.6, zz - 6.5)]), xa + 14, xb - 14, B)); p.append(bevel(tidy(o), 1.0, 3, 28))
    zt, zb = 81.6, 46; arch = lambda w, z1, n=14: [(w, zb)] + [(w * math.copysign(abs(math.cos(t)) ** .75, math.cos(t)), z1 - w * .95 + w * .95 * abs(math.sin(t)) ** .75) for t in [math.pi * i / n for i in range(n + 1)]] + [(-w, zb)]
    o = xprism(arch(10.4, zt), -681, -697, A); o = cut(o, xprism([(y, z if z > zb else 57) for y, z in arch(7.6, zt - 2.8)], -670, -710, B2)); p.append(bevel(tidy(o), .9, 3, 28)); OPX['x'] = -690; OPX['c'] = (0, 69.5)
    GPN.append(xprism([(y, z if z > zb else 57) for y, z in arch(7.8, zt - 2.6)], -684, -685, M['lens'])); p.append(bevel(xprism([(-8.6, 58), (8.6, 58), (8.6, 50), (-8.6, 50)], -678, -698, B2), .8, 2, 28))
    for s in (1, -1): p.append(disc(1026.6, 194, 16.4, 5.4, 6, s, D, 40)); p.append(disc(1026.6, 194, 17.2, 4.4, 2, s, S2, 40)); q = pl([(1022.6, 193.6), (1031, 192), (1031, 194), (1022.6, 195.6)], 17.5, .8, .1, K, s, .1); p.append(q); p.append(disc(1029, 209.4, 14.0, 2.4, 1, s, H, 24))
    q = cq([(904, 228), (914, 223), (965, 215.4), (971, 218), (972, 236), (905, 238)], 9, 9, 2, M['lgt'], r=1.2); p.append(bevel(q, 1.0, 3, 28)); q = xprism(hs([(5.4, 37.4), (7, 35), (7, 30)]), Xp(899, 228, 5), Xp(910, 228, 5), H); p.append(bevel(q, 1, 2, 28)); GLW.append(xprism(hs([(3.4, 36.2), (3.4, 34)]), Xp(899, 228, 5) + .5, Xp(899, 228, 5) - .5, M['cya']))
    # projected aiming grid: a thin light lattice standing in front of the hood
    xh, zc, W, Hh = -601, 72.5, 33, 33; ln = lambda a, b, r: GLW.append(one([(xh, *a), (xh, *b)], r, M['cya'], 4))
    for i in range(13):
        if i not in (6,): y = -W + 2 * W * i / 12; ln((y, zc - Hh), (y, zc + Hh), .1)
    for i in range(11):
        if i not in (5,): z = zc - Hh + 2 * Hh * i / 10; ln((-W, z), (W, z), .1)
    for a, b in ((-W, -11), (11, W)): ln((a, zc), (b, zc), .75); ln((0, zc + a), (0, zc + b), .75)
    for sy in (1, -1):
        for sz in (1, -1): GLW.append(one([(xh, sy * (W - 5), zc + sz * (Hh + 1)), (xh, sy * (W - 1), zc + sz * (Hh + 1)), (xh, sy * (W + 1), zc + sz * (Hh - 1)), (xh, sy * (W + 1), zc + sz * (Hh - 6))], .6, M['cya'], 6))
    return J('Optic', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('dmx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#34579b', '#2e4f90', {'metal': 0.08, 'rough': 0.42, 'wear': '#6f8bc0', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.25, 'patch': 0.01, 'pits': 0}), ('bl2', '#1f3768', '#1a2f5a', {'metal': 0.08, 'rough': 0.45, 'wear': '#4a66a0', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.25, 'patch': 0, 'pits': 0}), ('gry', '#67727e', '#5e6974', {'metal': 0.15, 'rough': 0.46, 'wear': '#98a2ac', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.3, 'patch': 0.01, 'pits': 0}), ('gr2', '#4f5963', '#48515b', {'metal': 0.15, 'rough': 0.48, 'wear': '#87919b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.3, 'patch': 0.01, 'pits': 0}), ('lgt', '#8b9299', '#80878e', {'metal': 0.15, 'rough': 0.5, 'wear': '#b4bac0', 'edge': 0.4, 'dirt': 0.25, 'patch': 0, 'pits': 0}), ('chr', '#34373a', '#2d3033', {'metal': 0.08, 'rough': 0.6, 'wear': '#505356', 'edge': 0.6, 'dirt': 0.3, 'patch': 0, 'pits': 0}), ('rub', '#1d1e20', '#18191b', {'metal': 0.02, 'rough': 0.7, 'wear': '#3a3c3f', 'edge': 0.4, 'patch': 0, 'pits': 0}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#3c3e41', 'edge': 0.5}), ('drk', '#0d0e0f', '#0a0b0c', {'metal': 0, 'rough': 0.9, 'wear': '#1c1d1e', 'edge': 0.2}), ('gun', '#40454b', '#373b41', {'metal': 0.6, 'rough': 0.4, 'wear': '#73777d', 'edge': 0.8, 'dirt': 0.3}), ('gu3', '#42464c', '#393d42', {'metal': 0.5, 'rough': 0.32, 'wear': '#5c6065', 'edge': 0.4, 'dirt': 0.2}), ('gyd', '#43484d', '#3a3f44', {'metal': 0.4, 'rough': 0.45, 'wear': '#84898e', 'edge': 0.7}), ('stl', '#8a9094', '#7c8286', {'metal': 0.85, 'rough': 0.28, 'wear': '#c6cacd'}), ('stl2', '#9aa0a5', '#8c9297', {'metal': 0.9, 'rough': 0.3, 'wear': '#dfe2e4'}), ('tea', '#3f7f93', '#377286', {'metal': 0.1, 'rough': 0.35, 'wear': '#7fb4c4', 'edge': 0.4, 'patch': 0}), ('wht', '#e2e5e8', '#d9dde0', {'metal': 0, 'rough': 0.5, 'wear': '#b9bec2', 'edge': 0.1, 'scratch': 0.15, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('bed', '#b6b9b7', '#a3a6a4', {'metal': 0.6, 'rough': 0.42, 'dirt': 0.15}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 99530 + i, **k)
    energy('cya', '#1fe9e6', 1.1); M['cgl'] = simple('dmx_frs_cgl', '#8fd4da', rough=.05)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('dmx_frs_gls', '#8fb4cc', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, GLT)]
    for n, f in (('Barrel', build_barrel), ('Block', build_block), ('Body', build_body), ('Lamp', build_lamp), ('Fore', build_fore), ('Cells', build_cells), ('Receiver', build_receiver), ('Frame', build_frame), ('Trigger', build_trigger), ('Mag', build_mag), ('Stock', build_stock), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlassTubesCell', GLT), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1016, 480); pr('TRIG', 964, 400); pr('FORE', 560, 408); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'DOMESTIC ASSAULTER', {}, {'Trigger': at3(Xp(970, 374), 0, Zp(970, 374)), 'Mag': at3(Xp(1130, 500), 0, Zp(1130, 500))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
