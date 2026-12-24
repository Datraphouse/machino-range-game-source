# RICK BLASCHEZ slab-shroud shotgun (game id rbz, build id rbx). Traced through its solved photo camera, on Rare Grade/Rick Blaschez.jpg. Maker words and marks are our own.
# Moving: Pump, Trigger. Glow: GlowCyan (reticles); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'rbx_vp.py'\""))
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
def build_brake():
    G, D, K, A = M['gud'], M['bdk'], M['blk'], M['stl2']; p = []; a = 19; t = a * math.tan(math.pi / 8); c0 = -1.6; O8 = lambda k: [(y * k, z * k + c0) for y, z in [(a, t), (t, a), (-t, a), (-a, t), (-a, -t), (-t, -a), (t, -a), (a, -t)]]
    o = xl(O8(1), [(0, .8, .8, c0), (-6, 1, 1, c0), (-41.5, 1, 1, c0), (-43.5, .9, .9, c0)], G); o = cut(o, lx(0, 0, [(9, 0), (9, 14.6), (-1, 13.2), (-40, 12.6), (-40, 0)], M['drk'], 64))
    W = lambda e: [(-16 + e, 3 + e * .4), (-19.5 + e * .4, 6.6 + e), (-32 - e * .4, 6.6 + e), (-35.6 - e, 3 + e * .4), (-35.6 - e, -7 - e * .4), (-32 - e * .4, -10.6 - e), (-19.5 + e * .4, -10.6 - e), (-16 + e, -7 - e * .4)]
    o = cut(o, yprism(W(0), -40, 40, K)); [o := cut(o, yprism(W(2.6), s * 17.2, s * 30, G) if s > 0 else yprism(W(2.6), -30, -17.2, G)) for s in (1, -1)]
    for x in (-17, -31.5):
        for z in (1, -1): o = cut(o, zpr([(x + 3.2, -8), (x + 3.2, 8), (x + 1.6, 10), (x - 1.6, 10), (x - 3.2, 8), (x - 3.2, -8), (x - 1.6, -10), (x + 1.6, -10)], 9 if z > 0 else -40, 40 if z > 0 else -9, K))
    for s in (1, -1):
        for z in (1, -1): c = 1 / math.sqrt(2); o = cut(o, beam((4, s * 17.6, z * 17.6 + c0), (-9, s * 23.4, z * 23.4 + c0), 17, 9, G, up=(0, -s * z * c, c)) if 0 else xprism([(s * 15.6, z * 15.6 + c0), (s * 30, z * 6 + c0), (s * 30, z * 30 + c0), (s * 6, z * 30 + c0)], 2, -7.5, G))
    p.append(bevel(tidy(o), .9, 1, 25)); p.append(lx(0, 0, [(-39.5, 0), (-39.5, 12.8), (-41, 12.8), (-41, 0)], K, 40)); p.append(lx(0, c0, [(-42, 0), (-42, 15.4), (-44, 13.6), (-46.6, 13.6), (-48, 15), (-58, 15), (-58, 0)], G, 64))
    p.append(bevel(xl(O8(1), [(-46.4, .9, .9, c0), (-48.6, 1.02, 1.02, c0), (-54.4, 1.02, 1.02, c0), (-56.4, .9, .9, c0)], G), .5, 1, 25)); p.append(lx(0, c0, [(-55, 0), (-55, 14), (-57, 18.6), (-59, 20), (-63, 20), (-64, 18.6), (-66, 18.6), (-67, 17), (-110, 17), (-110, 0)], G, 72)); return J('Brake', [q for q in p if q])
def build_shroud():                                                                         # faceted nose, slanted flanks with five windows, grey diagonal wrap
    B, BL, BD, G, D, K, W_ = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['whd']; p = []; N = lambda r, zr, zt, w, zb=-3: [(r, zb), (r, zr), (w, zt - 1.6), (w * .55, zt)]
    NS = lambda e, x0=-67.5: [(x0, 35.4 + e, -3), (x0, 35.4 + e, 31), (x0, 21.7 + e, 44.2 + e), (-79, 18.6 + e, 52.8 + e), (-79, 10.2, 54.4 + e), (-86.5, 38 + e, -3), (-86.5, 38 + e, 23.6), (-112, 35.4 + e, -3), (-112, 35.4 + e, 33.6), (-112, 19 + e, 52.3 + e), (-112, 10.4, 53.9 + e)]
    n_ = hull(NS(0), B, b=.5); n_ = cut(n_, xprism(zsym([(29, -20), (29, 29), (17, 43)]), -50, -130, K)); n_ = cut(n_, yprism([(-92.4, -10), (-92.4, 18), (-113.4, 34.4), (-130, 34.4), (-130, -10)], -60, 60, B)); p.append(fl(tidy(n_)))
    o = ploft([(-90, N(35.0, 32.8, 49, 17)), (-111.4, N(35.4, 33.6, 51, 18)), (-111.6, N(35.4, 33.6, 53.9, 19)), (-240, N(35, 34.6, 53.2, 20)), (-372, N(34.6, 35.4, 53.6, 20)), (-378, N(33.4, 34.4, 47, 24)), (-381, N(31, 32, 41, 24))], B, .9)
    o = cut(o, xprism(zsym([(29, -20), (29, 31), (17, 46)]), -50, -400, K)); o = cut(o, yprism([(-104, -20), (-104, 15.6), (-165, 11.6), (-176, 27.6), (-300, 27.2), (-374, 25.8), (-400, 25.6), (-400, -20)], -60, 60, D))
    for Q in ([(317, 256), (330, 240), (358, 239), (364, 246), (356, 261), (321, 262)], [(384, 254), (394, 238), (422, 236.6), (427, 242), (419, 257), (388, 259)], [(446, 252), (456, 234.6), (483, 233), (488, 239), (480, 254.6), (449, 257)], [(506, 250), (516, 232), (542, 230.6), (546, 237), (538, 251.6), (510, 253.6)], [(564, 246), (574, 230), (599, 228.6), (602, 233), (594, 248), (568, 250)]): o = cut(o, yprism(mx(Q, 27), 8, 60, K)); o = cut(o, yprism(mx(Q, 27), -60, -8, K))
    p.append(fl(tidy(o))); T = tree(p[1])
    for q in (hull(NS(1, -72), G, b=.01), ploft([(-111.9, N(36.4, 33.6, 54.9, 20)), (-160, N(36.2, 34, 54.4, 20.4))], G, 0)):
        q = cut(q, yprism([(-85.4, -10), (-85.4, 24.8), (-93.6, 33.2), (-113, 54), (-116, 62), (-146, 62), (-141, 52), (-115, 35), (-93.8, 18.4), (-93.8, -10)], -60, 60, G), op='INTERSECT'); q = cut(q, xprism(zsym([(33, -20), (33, 31), (18, 50)]), -50, -400, G)); p.append(fl(bevel(tidy(q), .3, 1, 28)))
    q = ploft([(-65.6, [(22, -39), (34.6, -12), (34.6, 31), (21, 44)]), (-68, [(24, -41), (36.4, -12), (36.4, 31.4), (21.8, 45.4)]), (-79, [(24, -41), (37, -12), (37, 26), (18, 46)])], B, .6); q = cut(q, xprism(zsym([(19, -36), (30.6, -11), (30.6, 28.6), (18.6, 40.6)]), -50, -100, K)); p.append(fl(tidy(q))); p.append(xprism([(-13, 52), (13, 52), (12, 53.7), (-12, 53.7)], -126, -356, K)); p.append(lx(0, 20, [(-120, 0), (-120, 25), (-374, 25), (-374, 0)], D, 48))
    for s in (1, -1):
        q = band([(222, 296), (238, 279), (281, 273), (240, 307), (239, 326), (335, 420), (309, 422), (236, 363), (222, 346)], 30, 36.8, G, s); p.append(bevel(q, .8, 1, 28)); TG = tree(p[-1])
        q = band([(192, 340), (222, 340), (222, 347), (192, 360)], 28, 37.2, B, s); p.append(q)
        # small lattice, recessed tray
        for Q in ([(319, 281), (328, 279), (324, 286)], [(331, 279), (335, 278), (341, 285), (338, 288)], [(343, 279), (357, 278), (350, 288)], [(361, 279), (370, 278), (372, 284), (364, 285)], [(374, 278), (382, 277), (378, 284)], [(334, 297), (343, 289), (347, 297), (338, 303)], [(358, 293), (368, 289), (372, 293), (366, 299)], [(329, 305), (334, 301), (336, 307)], [(341, 308), (351, 299), (361, 306)]): p.append(pl(Q, 35.6, .5, .2, K, s, .2))
        p.append(pl([(266, 310), (274, 292), (312, 291), (322, 310)], 35.5, .4, .3, BD, s, .4)); p.append(pl([(276, 299), (307, 298), (305, 306), (272, 306.6)], 35.8, .5, .3, K, s, .3))
        for L, w in (([(605, 266), (625, 233), (736, 228)], .9), ([(661, 218), (671, 233), (676, 266)], 1.3), ([(313, 281), (326, 311)], .9), ([(380, 312), (397, 280)], .8)): poly_(p, T, L, s, K, w)
        for L in ([(282, 271), (738, 247.6)], [(190, 285), (221, 294.6)], [(180, 254.6), (202, 233)], [(281, 270.6), (318, 233)], [(400, 278.4), (604, 268)]): poly_(p, T, L, s, BL, .55, .14, 6)
        for u, v in ((300, 280), (690, 258), (640, 226)): srs(p, u, v, T, s, 1.4)
        poly_(p, TG, [(240, 307), (240, 326), (334, 420)], s, BL, .7, .14, 5)
    return J('Shroud', [q for q in p if q])
def build_blade():                                                                          # lower side armour running back to the receiver box
    B, BL, BD, G, D, K, W_, A = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['whd'], M['stl2']; p = []
    P = [(241, 326), (262, 319), (364, 314), (397, 350), (441, 350), (456, 334), (540, 325), (553, 337), (650, 328), (660, 316), (705, 314), (763, 354), (765, 372), (759, 385), (500, 398), (336, 420)]
    for s in (1, -1):
        q = band(P, 25, 34.6, B, s); p.append(bevel(q, 1.4, 1, 28)); T = tree(p[-1]); q = band([(352, 320), (366, 317), (392, 336), (452, 335), (456, 346), (444, 358), (398, 358)], 22, 31.4, BD, s); p.append(q)
        for L, w in (([(349, 316), (351, 327), (405, 377), (404, 414)], 1.3), ([(405, 377), (430, 370), (441, 351)], 1.0), ([(498, 396), (513, 377), (702, 367), (718, 386)], 1.6)): poly_(p, T, L, s, K, w)
        for L in ([(262, 320), (363, 315), (397, 350)], [(462, 346), (717, 328), (758, 354)], [(462, 346), (440, 372)], [(242, 327), (336, 418)], [(500, 397), (757, 384)]): poly_(p, T, L, s, BL, .6, .14, 5)
        p.append(pl([(500, 396), (514, 379), (700, 369), (714, 384)], 34.8, .5, .3, BD, s, .3)); p.append(pl([(512, 386), (698, 375), (704, 380), (514, 391)], 35.4, .5, .3, B, s, .3))
        p += [pl(Q, 34.8, .4, .2, K, s, .2) for Q in ([(459.6, 353), (465, 353), (465, 366), (459.6, 366)], [(708, 332), (712.6, 332), (712.6, 344), (708, 344)])]
        p.append(txs('RBZ-08 // SLAB', (273, 336), (330, 332), 34.6, s, W_, 10, 1)); 
        for i, tx in enumerate(('PROPERTY OF NOBODY', '/ RICK B.', 'KEEP FINS CLEAR', 'DO NOT LEAN ON SHROUD')): p.append(txs(tx, (484, 355 + i * 7.4), (484 + (62, 34, 50, 56)[i], 351.4 + i * 7.4), 34.6, s, W_, (5.4, 5.4, 4.2, 4.2)[i], 1))
        p.append(txs('SERIES 08', (362, 381), (398, 378.6), 34.6, s, W_, 4.6, 1)); p.append(txs('LOT 12', (378, 388), (398, 386.6), 34.6, s, W_, 4.6, 1))
        H = [(343, 342), (358, 350), (358, 368), (344, 377), (329, 369), (329, 351)]; poly_(p, T, H + H[:1], s, W_, .7, .16, 2); [poly_(p, T, [H[i], (344, 360)], s, W_, .6, .16, 2) for i in (0, 2, 4)]; p.append(pl([(344, 353), (350, 363), (338, 364)], 34.8, .4, .1, W_, s, .1))
        for u, v in ((300, 372), (372, 408), (470, 390), (740, 346), (560, 356), (640, 350)): srs(p, u, v, T, s, 1.5)
        # steel tray under the pipes
        q = band([(538, 313), (556, 330), (647, 322.6), (653, 301), (686, 298.6), (686, 316), (660, 317), (650, 328), (553, 336), (536, 322)], 22, 35.4, A, s); p.append(bevel(q, .5, 1, 28))
    # chin below the barrel
    C = lambda zb, w=24: [(14, zb), (w, zb + 20), (w + 3, zb + 25), (w + 3, zb + 38)]
    p.append(ploft([(-70, [(15, -46), (22, -44), (24, -40), (24, -30)]), (-72, [(14, -54), (24, -44), (25, -40), (25, -26)]), (-78, C(-63.2)), (-91, C(-62.4)), (-99, [(15, -57.8), (24, -44), (27, -38), (27, -24)]), (-134, [(15, -57), (24, -44), (27, -38), (27, -22)]), (-139, [(15, -54), (24, -43), (27, -38), (27, -22)]), (-162, [(15, -54), (24, -43), (27, -38), (27, -22)])], B, .9)); TC = tree(p[-1])
    o = xprism([(-24, 2), (24, 2), (24, -36), (-24, -36)], -76, -150, D); o = cut(o, lx(0, 0, [(-40, 0), (-40, 21.4), (-120, 21.4), (-120, 0)], K, 48)); p.append(tidy(o))
    for s in (1, -1):
        q = band([(200, 366), (235, 364), (306, 415), (300, 421), (200, 433), (196, 428)], 14, 32, G, s); p.append(bevel(q, 1.6, 1, 28)); TB = tree(p[-1]); D_ = [(222, 380), (232, 381), (240, 389), (240, 403), (233, 410), (223, 412)]; poly_(p, TB, D_ + D_[:1], s, BL, .8, .16, 3); p.append(pl([(224, 383), (231, 383), (237, 390), (237, 402), (232, 407), (225, 409)], 32.1, .4, .2, K, s, .2))
        poly_(p, TB, [(203, 367), (203, 431)], s, BL, .6, .14, 4); q = band([(235, 430), (268, 428), (266, 441), (238, 443)], 20, 29, D, s); p.append(bevel(q, .8, 1, 28)); q = band([(248, 431), (265, 429.6), (264, 438), (248, 439)], 24, 30, G, s); p.append(bevel(q, .5, 1, 28))
        for u, v in ((214, 420), (270, 412)): srs(p, u, v, TB, s, 1.5, 32)
    return J('Blade', [q for q in p if q])
def build_core():                                                                           # barrel, heat-sink fins, bent copper pipes, magazine tube
    B, BL, BD, G, D, K, H, A, CO, BR, W_ = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['cpd'], M['fnb'], M['whd']; p = []
    p.append(lx(0, 0, [(-100, 0), (-100, 16.4), (-560, 16.4), (-560, 0)], D, 64)); p.append(xprism([(-21, -34), (21, -34), (24, -28), (24, 18), (18, 24), (-18, 24), (-24, 18), (-24, -28)], -166, -560, H))
    for s in (1, -1): q = band([(375, 312), (396, 293), (404, 295), (404, 332), (392, 330)], 14, 29, G, s); p.append(bevel(q, .8, 1, 28))
    fin = [(28, -2), (31.4, 1), (31.4, 18.6), (28, 22), (-28, 22), (-31.4, 18.6), (-31.4, 1), (-28, -2)]
    for i in range(11): x = -179.6 - i * 8.0; p.append(bevel(xprism(fin, x, x - 4.8, BR), .8, 1, 28)); p.append(xprism([(y * .88, z) for y, z in fin], x - 4.6, x - 8.1, H))
    for s in (1, -1):
        for i in range(4): p.append(one([V3(536, 285 + i * 5.4, s and 26), V3(568, 283 + i * 5.4, 26)] if s > 0 else [(lambda q: (q[0], -q[1], q[2]))(V3(536, 285 + i * 5.4, 26)), (lambda q: (q[0], -q[1], q[2]))(V3(568, 283 + i * 5.4, 26))], 1.7, CO, 10))
        F = lambda L: [(x, s * y, z) for x, y, z in L]
        for i in range(5): u = 556 + i * 8.6; p.append(one(F(smooth_([V3(u - 5, 273, 22), V3(u, 277, 28), V3(u + 13, 289, 29.4), V3(u + 25, 300, 29.4), V3(u + 28.5, 307, 29.4), V3(u + 28.5, 319 - i * .5, 29.4)], 4)), 1.55, BR if i % 2 else CO, 8)); q = V3(u + 28.5, 319 - i * .5, 29.4); p.append(lathe3(at3(q[0], s * q[1], q[2] - 2), at3(q[0], s * q[1], q[2] + 1), [(0, 0), (0, 2.3), (1, 2.3), (1, 0)], A, 14))
        for i in range(4): u = 616 + i * 7; p.append(one(F([V3(u, 273 - i * .4, 29), V3(u, 317 - i * .5, 29)]), 1.7, BR if i % 2 else CO, 8)); q = V3(u, 317 - i * .5, 29); p.append(lathe3(at3(q[0], s * q[1], q[2] - 2), at3(q[0], s * q[1], q[2] + 1), [(0, 0), (0, 2.4), (1, 2.4), (1, 0)], A, 14))
        for v in (278, 286): p.append(one(F([V3(640, v, 27.4), V3(724, v - 5.4, 27.4)]), 2.0, CO, 12))
        for i in range(7): p.append(one(F([V3(642 + i * 6, 292 - i * .4, 28), V3(645 + i * 6, 289.6 - i * .4, 28)]), .7, G, 6))
        for u, r in ((720, 7.4), (727, 7.0)): x, z = V3(u, 276, 27)[0], V3(u, 276, 27)[2]; p.append(xprism([(s * 20, z - r), (s * 30, z - r), (s * 31.4, z - r + 2), (s * 31.4, z + r - 2), (s * 30, z + r), (s * 20, z + r)], x, x - 2.6, CO if u < 725 else BR))
    # upper tube with rings behind the shroud
    p.append(lx(0, 18, [(-372, 0), (-372, 24), (-388, 24), (-389, 26), (-393, 26), (-394, 24.4), (-404, 24.4), (-405, 27), (-409, 27), (-410, 25), (-556, 25), (-556, 0)], G, 80))
    for s in (1, -1): p.append(pl([(772, 270), (864, 262), (864, 268), (772, 276)], 25.6, .6, .3, BR, s, .3)); p.append(pl([(770, 262), (866, 255), (866, 261), (770, 268)], 25.4, .6, .3, K, s, .3))
    zt = -77.4; p.append(lx(0, zt, [(-132.4, 0), (-132.4, 11), (-133.4, 11.2), (-133.4, 12.8), (-132.2, 13.4), (-133.4, 16.4), (-139, 15.8), (-140, 14.6), (-141, 14.6), (-142, 16.6), (-160, 16.6), (-160, 14), (-490, 14), (-490, 0)], D, 80)); p.append(xprism([(-10, -64), (10, -64), (10, -48), (-10, -48)], -146, -490, H))
    BX = lambda e: [(14 - e, -85.4 + e), (23 - e, -79 + e * .5), (28 - e, -72), (28 - e, -44), (22, -40)]; p.append(ploft([(-486, BX(0)), (-538, BX(0)), (-546, BX(3)), (-560, BX(3))], B, .9)); TX = tree(p[-1])
    for s in (1, -1): p.append(txs('O RBZ TOOL O', (892, 385), (940, 379), 28, s, W_, 4.6, 1)); addp(p, lnC(TX, [(898, 374), (952, 367)], s, BL, .5, .14, 4))
    return J('Core', [q for q in p if q])
def build_cover():                                                                          # side box, sheet cover over the bolt, bolt handle
    B, BL, BD, G, D, K, H, A, W_ = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd']; p = []; F = [(27, -44), (32.6, -40), (34, -34), (34, 11.6), (31, 14.4), (24, 14.8)]
    o = xprism(zsym(F), -347, -568, B); o = cut(o, xprism([(-23, 5), (23, 5), (23, 40), (-23, 40)], -340, -580, K)); o = cut(o, yprism([(-545.6, 40), (-545.6, 12.6), (-563, -27), (-559.6, -34.5), (-552, -42.6), (-550, -60), (-600, -60), (-600, 40)], -60, 60, B)); o = cut(o, yprism([(-347, -1), (-357, -1.4), (-394, -27), (-395, -60), (-330, -60), (-330, -1)], -60, 60, B)); p.append(bevel(tidy(o), 1.1, 1, 28)); T = tree(p[-1])
    for s in (1, -1):
        p.append(pl([(790, 354), (990, 339), (993, 345), (786, 361), (776, 361), (775, 348), (784, 345)], 34.1, .5, .2, K, s, .3)); bolt(783.4, 355.4, 34.6, 3.0, s, p)
        for L in ([(796, 353), (990, 338.4)], [(782, 364.6), (990, 347.6)], [(694, 287), (972, 272.6)], [(974, 274), (994, 334)]): poly_(p, T, L, s, BL, .6, .14, 6)
        p.append(pl([(736, 302), (740, 297), (782, 294), (789, 302), (786, 303), (750, 305), (738, 306)], 34.1, .5, .2, BD, s, .3)); p.append(pl([(748, 313), (756, 306), (780, 304.6), (812, 331), (806, 332), (781, 332), (774, 339)], 34.1, .7, .3, B, s, .5)); poly_(p, T, [(747, 314), (773, 332)], s, K, 1.8); poly_(p, T, [(781, 306), (812, 331)], s, K, 1.2); poly_(p, T, [(730, 318), (752, 295), (784, 291)], s, BL, .5)
        p.append(txs('RBZ-08', (919, 294), (969, 290.6), 34, s, W_, 11, 1)); p.append(txs('CLEAR THE PORT BEFORE FOLDING', (904, 321), (977, 316), 34, s, W_, 5, 1)); p.append(txs('UNIT 08 // HALL 12', (906, 336), (980, 329.6), 34, s, W_, 8, 1)); [p.append(txs(tx, (802, 339 + i * 4.4), (818, 338 + i * 4.4), 34, s, W_, 3.4, 1)) for i, tx in enumerate(('NO STEP', 'TOOL 4'))]
        for u, v in ((708, 296), (830, 330), (890, 284), (960, 345), (840, 362)): srs(p, u, v, T, s, 1.5)
        p.append(fit((900, 257, 30), (938, 254, 30), 5.0, [(0, 0), (0, 1), (1, 1), (1, 0)], G, s, 24)); p.append(fit((936, 254, 30), (980, 252, 30), 8.6, [(0, 0), (0, .8), (.06, 1), (.3, 1), (.32, .86), (.4, .86), (.42, 1), (.84, .98), (.96, .74), (1, .4), (1, 0)], D, s, 28)); q = band([(893, 262), (975, 256), (975, 270), (893, 273)], 20, 29, K, s); p.append(q)
    C = lambda zb, zt, w=30: [(w, zb), (w + .8, zb + 2.4), (w - 4, zt - 6), (w * .45, zt)]; o = ploft([(-384, C(29, 38.6, 28)), (-392, C(27.4, 39.2, 30)), (-452, C(27.2, 38.6)), (-468, C(28, 40.6)), (-486, C(30.4, 46)), (-505, C(33.4, 47.8)), (-530, C(34, 48.4)), (-544, C(34, 46.4)), (-554, C(34, 42.8, 29))], B, .9); p.append(o); TC = tree(o)
    p.append(ploft([(-382, [(24, 26), (28, 28), (25, 37), (12, 41.4)]), (-386, [(24, 26), (29, 27), (26.6, 37), (13, 41.8)])], K, .5))
    for s in (1, -1): poly_(p, TC, [(776, 258), (868, 252), (908, 239), (978, 235)], s, BL, .7, .14, 5)
    return J('Cover', [q for q in p if q])
def build_receiver():
    B, BL, BD, G, D, K, H, A, W_ = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd']; p = []
    R_ = lambda e, zt=42, zb=-77: [(12, zb + e), (22 - e, zb + 11 + e * .5), (29 - e, zb + 32), (29 - e, 21.4), (20 - e * .6, zt - 6.6), (10, zt - e)]
    o = ploft([(-548, R_(5)), (-553, R_(.6)), (-558, R_(0)), (-724, R_(0)), (-744, R_(3, 39, -76)), (-757, R_(8, 32, -69))], M['rcv'], .9); p.append(o); T = tree(o)
    for s in (1, -1):
        for L, w in (([(1002, 259), (1019, 259), (1024, 268), (1024, 370), (1014, 400), (1008, 409)], 1.0), ([(1034, 366), (1044, 372), (1190, 354), (1195, 360), (1188, 382)], 1.0), ([(1118, 351), (1184, 344)], 1.6), ([(1118, 358), (1186, 351)], .8), ([(1040, 338), (1040, 360)], .8)): poly_(p, T, L, s, K, w)
        poly_(p, T, [(1004, 254), (1086, 249.6)], s, BL, .6, .14, 5); p.append(conf([(1031, 384), (1034, 376), (1060, 374), (1056, 387), (1050, 392), (1028, 396)], T, s, .5, K, 12, .2))
        q = band([(992, 273), (1010, 272), (1014, 281), (1010, 294), (1002, 296), (985, 297)], 24, 33.6, D, s); p.append(bevel(q, 1.0, 1, 28)); bolt(1005, 283, 34, 3.2, s, p); q = band([(990, 308), (998, 307), (1002, 318), (996, 324), (990, 322)], 24, 32.6, G, s); p.append(bevel(q, .8, 1, 28)); bolt(996.6, 316, 33, 2.2, s, p)
        q = band([(1003, 297), (1022, 295), (1021, 345), (1012, 352), (1000, 350)], 24, 31.6, G, s); p.append(bevel(q, 1.0, 1, 28)); p.append(pl([(1008, 308), (1018, 307), (1017, 338), (1007, 339)], 31.8, .5, .2, K, s, .3)); p.append(fit((994, 334, 26), (1002, 334, 26), 9, [(0, 0), (0, .9), (.2, 1), (1, 1), (1, 0)], G, s, 32))
        for i in range(3): srs(p, (1046, 1100, 1160)[i], (392, 384, 376)[i], T, s, 1.8)
    p.append(xprism([(-9, 40), (9, 40), (13, 43), (13, 45.4), (-13, 45.4), (-13, 43)], -556, -735, D)); p += [xprism([(-10, 45), (10, 45), (10, 48.4), (-10, 48.4)], -562 - i * 10, -567.4 - i * 10, D) for i in range(5)]
    q = plate([(1190, 336), (1225, 338), (1226, 350), (1236, 369), (1233, 377), (1226, 381), (1210, 379), (1198, 374), (1188, 370)], 9, 9, -1, D, 1.6); p += q
    return J('Receiver', [q for q in p if q])
def build_optic():                                                                          # wedge-shaped holo hood with an open window and lit side lamps
    B, BL, BD, G, D, K, H, A, W_, C = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd'], M['cya']; p = []
    o = xprism(zsym([(22, 38), (25, 42), (29.4, 56), (29.4, 65.4), (26.8, 91), (18.8, 99.4)]), -600, -700, B); o = cut(o, xprism(zsym([(25.6, 67.6), (26.4, 70.6), (24.6, 89.8), (17.4, 97)]), -590, -710, K))
    o = cut(o, yprism([(-560, 110), (-629.6, 110), (-629.6, 99.4), (-625.2, 91), (-613.2, 65.4), (-608, 52), (-611, 38), (-560, 38)], -60, 60, M['bld'])); o = cut(o, yprism([(-671, 110), (-671, 99.4), (-681, 91), (-684.6, 79), (-690, 74.4), (-692, 65), (-692, 30), (-720, 30), (-720, 110)], -60, 60, B))
    for Q in ([(1069, 197), (1099, 195.4), (1112, 219), (1061, 223)], [(1102, 189), (1119, 182), (1138, 181.4), (1138, 218), (1113, 218)]): o = cut(o, yprism(mx(Q, 27), 23.6, 50, D)); o = cut(o, yprism(mx(Q, 27), -50, -23.6, D))
    p.append(bevel(tidy(o), .9, 1, 28)); T = tree(p[-1]); FZ = lambda e: zsym([(25.2 - e, 68 + e), (26 - e, 71 + e * .5), (24.2 - e, 89.4 - e * .4), (17 - e * .7, 96.4 - e)])
    q = xprism(FZ(0), -622, -627, K); q = cut(q, xprism(FZ(2.4), -610, -640, K)); p.append(q); Q = FZ(2.8); xg = -621.7; [GLW.append(one([(xg, *a_), (xg, *b_)], .55, C, 6)) for a_, b_ in zip(Q, Q[1:] + Q[:1])]; GPN.append(xprism(FZ(2.6), -624, -624.8, M['lens'])); zc = 84.0; xr = -623.4
    for L in (((0, 4), (-7, 11)), ((0, 4), (7, 11)), ((-9, -9), (0, -2)), ((9, -9), (0, -2)), ((-9, -14), (0, -7)), ((9, -14), (0, -7))): GLW.append(one([(xr, L[0][0] * .62, zc + L[0][1] * .62), (xr, L[1][0] * .62, zc + L[1][1] * .62)], .32, C, 5))
    GLW.append(lx(0, zc, [(xr + .2, 0), (xr + .2, .5), (xr - .2, .5), (xr - .2, 0)], C, 12)); OPX['x'] = xr; OPX['c'] = (0, zc); print('OPTIC', xr, zc)
    # front lamps and lower face
    for s in (1, -1):
        GLW.append(xprism([(s * 21, 59), (s * 26, 59.6), (s * 26, 55), (s * 22.8, 51.6), (s * 21, 52)], -606.6, -612, C)); p.append(bevel(xprism([(s * 17.6, 62), (s * 28, 62.6), (s * 28, 53), (s * 21, 47), (s * 17.6, 48)], -608, -613, K), .5, 1, 28))
        cx, cy = 1083.6, 157.4; ring_ = [(cx + 8.6 * math.cos(k * math.pi / 14), cy + 10 * math.sin(k * math.pi / 14)) for k in range(29)]; poly_(GLW, T, ring_, s, C, .6, .16, 2)
        for a_, b_ in (((1072, 158), (1079, 157.8)), ((1088, 157.4), (1095, 157)), ((1083.6, 144), (1083.6, 151)), ((1083.6, 164), (1083.6, 171))): poly_(GLW, T, [a_, b_], s, C, .6, .16, 2)
        for L in ([(1070, 139.6), (1130, 138)], [(1056, 179.6), (1098, 178.6), (1135, 157)], [(1068, 190.6), (1099, 189), (1141, 164)], [(1056, 180), (1068, 190)], [(1068, 191), (1061, 217)]): poly_(p, T, L, s, BL, .5, .14, 4)
        p += [disc(1080, 208.6, 24.4, 6.8, 2.6, s, G, 44), disc(1080, 208.6, 25.6, 5.8, 3, s, A, 44), disc(1080, 208.6, 26, 2.2, 1.6, s, K, 6)]; p += [disc(1131.6, 190.4, 24.4, 3.8, 1.6, s, K, 30), disc(1131.6, 190.4, 25.2, 3, 1.8, s, A, 30), disc(1131.6, 190.4, 25.4, 1.3, 1.6, s, K, 6)]
        GLW.append(txs('RBZ OPTIC', (1121, 209), (1134, 208.4), 23.8, s, C, 3.4, 1)); p.append(txs('ZERO 50', (1114, 216), (1132, 215), 23.8, s, W_, 3.4, 1)); p.append(disc(1064, 198.4, 28, 1.4, 1, s, W_, 16)) if 0 else None
    p.append(bevel(xprism([(-8, 47), (8, 47), (8, 55), (5, 58), (-5, 58), (-8, 55)], -607, -612, K), .5, 1, 28)); p.append(xprism([(-23, 42), (23, 42), (23, 63), (-23, 63)], -612.6, -688, D)); p.append(xprism([(-16, 36), (16, 36), (16, 44), (-16, 44)], -606, -700, D))
    p.append(ploft([(-690, [(17, 45), (20, 48), (20, 65), (12, 70)]), (-719, [(17, 45), (20, 48), (20, 65), (12, 69.6)]), (-728, [(16, 45), (19, 48), (19, 60), (11, 64)])], B, .9)); TR = tree(p[-1])
    for s in (1, -1):
        poly_(p, TR, [(1146, 180), (1160, 177), (1176, 185)], s, K, .9); poly_(p, TR, [(1146, 201), (1177, 200)], s, K, .9); [poly_(p, TR, [(1148 + i * 3.4, 185), (1148 + i * 3.4, 195)], s, BD, 1.1) for i in range(4)]
    p.append(xprism([(-8, 42), (8, 42), (8, 47), (-8, 47)], -700, -716, K)); return J('Optic', [q for q in p if q])
def build_pump():                                                                           # crystal pump: six cut chunks under a straight rail, two straps behind
    B, BL, BD, G, D, K, A = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['stl2']; p = []; X = lambda L: [V3(*q) for q in L]
    RL = [(399, 437), (490, 413), (700, 396), (872, 380), (889, 396), (892, 430), (884, 470), (800, 478), (764, 474), (764, 444), (640, 470), (455, 476)]; q = plate(RL, 27, 27, -1, B, 0); bevel(q[0], 2.2, 1, 28); o = cut(q[0], xprism([(-17, -40), (17, -40), (17, -94), (-17, -94)], -100, -520, K)); p.append(o); T = tree(o)
    CH = [
        [(361, 478, 26), (372, 562, 20), (373, 448, 22), (399, 438, 25), (453, 463, 28), (420, 497, 28.6), (418, 528, 22), (400, 537, 17), (361, 538, 28.6), (364, 574, 13), (352, 573, 9), (380, 452, 10)],
        [(421, 497, 28.4), (455, 463, 28.4), (469, 474, 30.6), (471, 510, 30.8), (463, 545, 15), (412, 542, 14), (420, 526, 25)],
        [(470, 474, 30.6), (486, 473, 32), (537, 466, 32.4), (545, 456, 28.6), (546, 508, 30), (512, 516, 33.6), (472, 511, 30.4), (460, 545, 14), (495, 551, 13), (516, 548, 14)],
        [(546, 456, 28.6), (563, 469, 32.4), (616, 462, 32.4), (629, 448, 28.4), (632, 509, 30), (564, 515, 33.6), (546, 509, 29.6), (526, 541, 18), (543, 549, 13), (606, 544, 13)],
        [(630, 448, 28.4), (656, 458, 33.6), (681, 426, 31), (704, 421, 31), (676, 410, 28), (700, 408, 28), (706, 476, 33), (655, 499, 33), (634, 500, 28.6), (616, 532, 16), (639, 534, 13), (676, 517, 15), (692, 510, 21)],
        [(702, 408, 28), (705, 422, 30.6), (763, 444, 28.4), (763, 466, 28.4), (707, 476, 32.4), (693, 510, 22), (755, 484, 18), (765, 482, 18)]]
    for L in CH:
        q = hull(X(L) + [(V3(*L[0])[0] - 2, 6, -78), (V3(*L[-1])[0], 6, -78)], B); p.append(q)
        for f in q.data.polygons:
            if f.normal.z < -.62: pass
    p = [q for q in p if q]
    for s in (1, -1):
        for L, m, r in (([(470, 474, 30.8), (471, 510, 31), (461, 544, 15.4)], K, .8), ([(546, 456, 28.8), (546, 508, 30.2), (526, 541, 18.2)], K, .8), ([(630, 448, 28.6), (634, 500, 28.8), (616, 532, 16.2)], K, .8), ([(703, 409, 28.4), (706, 476, 33.2), (693, 510, 22)], K, .8), ([(421, 497, 28.8), (454, 463, 28.6)], K, .7), ([(420, 498, 28.8), (418, 528, 22.4)], K, .7), ([(471, 474, 31), (486, 473, 32.2), (537, 466, 32.6)], BL, .4), ([(486, 473, 32.2), (512, 516, 33.8), (546, 508, 30.2)], BL, .4), ([(563, 469, 32.6), (616, 462, 32.6)], BL, .4), ([(564, 515, 33.8), (632, 509, 30.2)], BL, .4), ([(656, 458, 33.8), (655, 499, 33.2)], BL, .4), ([(815, 404, 30.7), (818, 397, 30.7), (838, 395, 30.7), (847, 405, 30.7), (849, 468, 30.7)], BL, .4), ([(858, 393, 30.7), (881, 390, 30.7), (889, 402, 30.7), (887, 464, 30.7)], BL, .4), ([(656, 458, 33.8), (681, 426, 31.2), (704, 421, 31.2), (763, 444, 28.6)], BL, .4)):
            for a_, b_ in zip(L, L[1:]): f_ = lambda w: (lambda q: (q[0], s * q[1], q[2]))(V3(*w)); p.append(one([f_(a_), f_(b_)], r, m, 6))
        for L, w in (([(396, 437), (455, 463), (624, 449), (676, 409), (701, 408), (764, 443), (764, 470)], 1.6),): poly_(p, T, L, s, K, w)
        for L in ([(492, 414), (870, 381)], [(399, 438.6), (488, 415)]): poly_(p, T, L, s, BL, .7, .14, 6)
        p.append(pl([(517, 419), (580, 413), (580, 419), (566, 435), (558, 439), (530, 441), (524, 435)], 27.1, .5, .2, K, s, .3)); p.append(pl([(522, 421), (577, 416), (563, 433), (531, 436)], 27.6, .5, .2, BD, s, .3)); p.append(pl([(742, 404), (747, 400), (790, 397), (790, 416), (772, 421)], 27.1, .5, .2, K, s, .3)); p.append(pl([(748, 404), (786, 401), (786, 413), (771, 417)], 27.6, .5, .2, BD, s, .3))
        q = band([(371, 484), (377, 473), (400, 470), (404, 476), (403, 488), (380, 497), (373, 494)], 18, 29.2, D, s); p.append(bevel(q, 1.4, 1, 28))
        for u, v in ((470, 436), (610, 424), (650, 408), (730, 402), (800, 420)): srs(p, u, v, T, s, 1.5)
    ST = lambda e: [(12, -119 + e), (19 - e, -114 + e), (29.8 - e, -100), (30.4 - e, -97), (30.4 - e, -62), (25 - e, -54)]; SB = [(12, -114), (17, -110), (26.4, -98), (27.4, -95), (27.4, -62), (22, -52)]
    p.append(ploft([(-402, [(10, -106), (14, -104), (24, -96), (26, -92), (26, -66), (21, -56)]), (-412, SB), (-488, SB), (-492, [(10, -110), (15, -106), (24, -95), (25, -92), (25, -66), (20, -56)])], B, .8)); [p.append(ploft([(x, ST(1.6)), (x - 2, ST(0)), (x - 21, ST(0)), (x - 23, ST(1.6))], B, .8)) for x in (-433, -464)]; p += [xprism(zsym([(10, -110), (24, -98), (28.6, -94), (28.6, -58), (22, -54)]), a_, b_, K) for a_, b_ in ((-455, -465), (-429, -434))]
    for s in (1, -1): p += [xprism([(s * 24, -104), (s * 31.4, -98), (s * 31.4, -95.6), (s * 24, -98)], x, x - 20, A) for x in (-434.6, -465.6)]
    p.append(ploft([(-491, [(8, -106), (12, -104), (20, -96), (20, -90), (20, -66), (12, -60)]), (-500, [(8, -102), (12, -100), (18, -94), (18, -88), (18, -68), (12, -62)])], G, .6)); return J('Pump', [q for q in p if q])
def build_grip():
    B, BL, BD, G, D, K, A, R1, R2 = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['stl2'], M['rbn'], M['rbk']; p = []
    P = [(1078, 398), (1162, 388), (1150, 408), (1148, 420), (1150, 434), (1158, 447), (1186, 508), (1201, 546), (1202, 558), (1194, 567), (1156, 588), (1140, 602), (1130, 605.6), (1122, 602), (1119, 592), (1122, 580), (1129, 567), (1128, 545), (1119, 515), (1107, 502), (1104, 490), (1105, 477), (1097, 467), (1070, 460), (1070, 452), (1084, 446), (1086, 420)]; q = plate(P, 16, 16, -1, B, 0); bevel(q[0], 7.4, 5, 34); p += q; T = tree(q[0])
    U = [(1100, 469), (1108, 463), (1124, 465), (1133, 470), (1134, 478), (1118, 490), (1108, 499), (1101.6, 494), (1101.6, 482)]; L_ = [(1111, 507), (1122, 501), (1137, 496), (1145, 502), (1156, 532), (1152, 545), (1142, 560), (1130, 566), (1126, 563), (1125.6, 545), (1117, 518)]
    for Q in (U, L_): q = plate(Q, 16.7, 16.7, -1, R1, 0); bevel(q[0], 7, 5, 34); p += q
    BK = [(1106, 409), (1116, 403), (1158, 394), (1149, 412), (1149, 430), (1160, 452), (1191, 526), (1184, 536), (1176, 535), (1168, 526), (1160, 522), (1134, 448), (1126, 444), (1110, 442), (1105, 435)]; q = plate(BK, 16.8, 16.8, -1, G, 0); bevel(q[0], 4.4, 3, 34); p += q; TB = tree(q[0])
    for s in (1, -1):
        for Q, Y in ((U, 17), (L_, 17)):
            pass
        for L, w in (([(1106, 410), (1105, 434), (1111, 443), (1128, 445), (1135, 450), (1160, 522), (1172, 528), (1179, 536)], .9),): poly_(p, T, L, s, K, w)
        poly_(p, TB, [(1158, 470), (1164, 494), (1182, 530)], s, K, .8); poly_(p, TB, [(1114, 411), (1123, 407)], s, K, 1.2); poly_(p, TB, [(1116, 418), (1116, 426)], s, K, 1.0); poly_(p, T, [(1156, 578), (1186, 556), (1194, 565)], s, K, 1.6); poly_(p, T, [(1096, 500), (1118, 494), (1134, 481)], s, BL, .5); poly_(p, T, [(1112, 590), (1138, 588)], s, K, 1.0); p.append(pl([(1128, 590), (1138, 588), (1138, 595), (1128, 597)], 15.4, .5, .2, K, s, .2)); poly_(p, T, [(1076, 456), (1100, 446), (1128, 452)], s, BL, .5)
    p.append(xprism([(-6, -190), (6, -190), (6, -160), (-6, -160)], -740, -742, K) if 0 else None)
    p += plate([(992, 402), (1082, 394), (1082, 403), (1050, 408), (1012, 413), (992, 416)], 11, 11, -1, D, .8); BO = [(990, 404), (992, 440), (999, 453), (1012, 459), (1040, 461), (1064, 455), (1078, 446), (1078, 438), (1066, 446), (1048, 449), (1030, 451), (1018, 449), (1012, 442), (1011, 400)]; q = plate(BO, 11, 11, -1, D, 0); bevel(q[0], 2.6, 2, 34); p += q; TO = tree(q[0]); p += plate([(1062, 398), (1086, 394), (1086, 446), (1068, 446), (1070, 430)], 10.4, 10.4, -1, K, .8); [poly_(p, TO, [(1022, 454), (1050, 453), (1068, 446)], s, BL, .6, .14, 3) for s in (1, -1)]
    return J('Grip', [q for q in p if q])
def build_trigger():
    D, A, K = M['gud'], M['stl2'], M['blk']; p = plate([(1048, 402), (1066, 398), (1067, 420), (1063, 445), (1049, 445), (1051, 425)], 5, 5, -1, D, 1.4); [p.append(disc(1055, v, 5.0, 1.0, .5, s, K, 12)) for v in (412, 423, 434) for s in (1, -1)]; return J('Trigger', [q for q in p if q])
def build_stock():                                                                          # yoke stock: a hinged arm down each side, padded, joined at a tall butt
    B, BL, BD, G, D, K, H, A, W_, R1, R2 = M['blu'], M['bll'], M['bdk'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd'], M['rbn'], M['rbk']; p = []; Y = 37
    ARM = [(1080, 262), (1104, 258), (1140, 300), (1236, 292), (1262, 266), (1276, 250), (1297, 262), (1297, 300), (1284, 322), (1282, 334), (1270, 340), (1248, 338), (1236, 330), (1230, 311), (1112, 322), (1098, 352), (1090, 361), (1076, 361), (1074, 339), (1094, 338), (1094, 289), (1080, 287)]
    for s in (1, -1):
        q = band(ARM, 28.6, Y, B, s); q = cut(q, yprism(mx([(1255, 313), (1277, 311), (1278, 320), (1272, 326), (1260, 327), (1255, 319)], Y), 31 if s > 0 else -60, 60 if s > 0 else -31, K)); p.append(bevel(q, 1.4, 1, 28)); T = tree(p[-1])
        q = band([(1112, 320), (1232, 310), (1236, 330), (1226, 333), (1110, 345)], 28.6, 32, BD, s); p.append(q); [p.append(bevel(band([(1113 + i * 7.6, 332 - i * .5), (1117.6 + i * 7.6, 331.6 - i * .5), (1118 + i * 7.6, 340 - i * .6), (1113.4 + i * 7.6, 340.6 - i * .6)], 30, 34, G, s), .5, 1, 28)) for i in range(8)]; q = band([(1172, 326), (1230, 315), (1234, 329), (1178, 333)], 30, 34.6, B, s); p.append(bevel(q, .8, 1, 28))
        # hinge
        for Q, y1, m, b in (([(1040, 275), (1056, 266), (1078, 266), (1080, 290), (1040, 300)], 34, K, 1.4), ([(1052, 262), (1074, 260), (1086, 284), (1052, 286)], 36, BD, 1.4), ([(1048, 288), (1082, 286), (1082, 338), (1048, 340)], 37.6, D, 1.2), ([(1050, 295), (1070, 293), (1070, 315), (1050, 316)], 39.4, K, 1), ([(1050, 317), (1069, 316), (1069, 328), (1050, 328)], 40, D, 1), ([(1083, 290), (1094, 289), (1094, 335), (1083, 336)], 39.6, G, .9), ([(1044, 338), (1072, 342), (1074, 361), (1056, 366), (1042, 356)], 36, BD, 1.4)): q = band(Q, 26, y1, m, s); p.append(bevel(q, b, 1, 28))
        p.append(disc(1062, 283, 37, 4.2, 2, s, B, 24)); p.append(disc(1067, 356, 36.6, 4.4, 1.2, s, K, 28)); p.append(disc(1067, 356, 37, 2.6, 1.6, s, A, 24)); poly_(p, T, [(1080, 279), (1108, 277)], s, BL, .7); poly_(p, T, [(1098, 290), (1098, 336)], s, K, 1.0)
        # padded cheek roll
        CP = [(1084, 256), (1094, 249), (1104, 248), (1250, 239.6), (1266, 243), (1276, 255), (1274, 270), (1258, 289), (1146, 299), (1138, 302), (1126, 284), (1108, 262), (1096, 258)]; q = band(CP, 26, 43, R1, s); p.append(bevel(q, 4.2, 4, 30)); TP = tree(p[-1]); q = band([(1140, 288), (1256, 279), (1262, 279), (1256, 289), (1148, 299)], 34, 43.6, G, s); p.append(bevel(q, .8, 1, 28)); q = band([(1096, 256), (1110, 262), (1128, 284), (1140, 303), (1149, 299.6), (1134, 280), (1116, 256), (1106, 250)], 34, 43.4, R2, s); p.append(bevel(q, 1.2, 1, 28))
        for i, tx in enumerate(('FOLD LEFT', 'LOCK ARM', 'CHECK PIN')): p.append(txs(tx, (1107, 306 + i * 4), (1121, 305 + i * 4), Y, s, W_, 3.2, 1))
        for L, w in (([(1268, 277), (1281, 275), (1283, 292), (1262, 297)], 1.0), ([(1253, 305), (1284, 303)], 1.6), ([(1232, 311), (1243, 332)], .9)): poly_(p, T, L, s, K, w)
        for u, v in ((1244, 304), (1276, 334), (1104, 296), (1104, 336)): srs(p, u, v, T, s, 1.6, 37)
        p.append(bevel(xprism([(s * 12, -26), (s * 30, -26), (s * 32, -22), (s * 32, 2), (s * 28, 6), (s * 12, 6)], -806, -860, B), 1.2, 1, 28))
        # butt side plates
        LG = [(1284, 345), (1292, 340), (1322, 332), (1330, 250), (1336, 262), (1318, 478), (1302, 484), (1292, 478), (1290, 442), (1295, 426), (1292, 395), (1290, 380), (1294, 366)]; q = band(LG, 11, 16.5, B, s); p.append(bevel(q, 1.4, 1, 28)); TL = tree(p[-1]); q = band([(1300, 262), (1313, 251), (1326, 256), (1328, 290), (1324, 330), (1306, 318), (1300, 300)], 14, 33, B, s); p.append(bevel(q, 1.4, 1, 28)); p += [disc(1316.6, 290, 33.4, 9.4, 3, s, B, 48), disc(1316.6, 290, 34, 7.4, 3, s, BL, 48), disc(1316.6, 290, 34.6, 5.6, 3, s, G, 40), disc(1316.6, 290, 34.8, 4, 3, s, K, 32)]
        q = band([(1290, 252), (1306, 251), (1302, 300), (1288, 312)], 14, 32.6, B, s); p.append(bevel(q, 1.2, 1, 28))
        q = band([(1296, 256), (1303, 266), (1303, 300), (1298, 312), (1294, 310), (1299, 298), (1299, 268), (1292, 258)], 20, 33.4, K, s); p.append(q)
        for L, w in (([(1299, 385), (1300, 420)], 2.4), ([(1297, 438), (1296, 462)], 2.2), ([(1304, 350), (1297, 478)], 3.4), ([(1327, 300), (1316, 470)], 1.0)): poly_(p, TL, L, s, K, w, .2)
        poly_(p, TL, [(1322, 330), (1310, 474)], s, BL, .45); q = band([(1302, 330), (1312, 329), (1311, 340), (1302, 341)], 12, 19, G, s); p.append(bevel(q, .8, 1, 28)); p.append(disc(1297, 361, 16.6, 2.0, 1, s, K, 20))
    LGC = [(1276, 338), (1330, 332), (1320, 481), (1308, 488), (1296, 484), (1291, 470), (1287, 455), (1286, 434), (1291, 416), (1289, 388), (1283, 377), (1285, 358), (1279, 344)]; q = plate(LGC, 13, 13, -1, D, 0); bevel(q[0], 2.4, 2, 32); p += q; p.append(xprism([(-34, -34), (34, -34), (34, 8), (-34, 8)], -846, -868, BD)); p.append(bevel(xprism([(-31, -20), (31, -20), (31, 6), (-31, 6)], -790, -850, D), 1.6, 1, 28)) if 0 else None
    BT = [(1318, 250), (1334, 252), (1347, 262), (1354, 276), (1354, 288), (1345, 350), (1328, 470), (1320, 482), (1314, 486), (1312, 482), (1324, 470), (1332, 350), (1337, 290), (1335, 270)]; q = plate(BT, 24, 24, -1, R1, 0); bevel(q[0], 4.6, 4, 32); p += q; TB = tree(q[0]); [poly_(p, TB, [(1336, 300), (1322, 468)], s, K, .8) for s in (1, -1)]
    return J('Stock', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('rbx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#744c36', '#66422e', {'metal': 0.7, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100900 + i, **k)
    energy('cya', '#8ff0ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('rbx_frs_gls', '#3a98aa', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Shroud', build_shroud), ('Blade', build_blade), ('Core', build_core), ('Cover', build_cover), ('Receiver', build_receiver), ('Optic', build_optic), ('Pump', build_pump), ('Grip', build_grip), ('Trigger', build_trigger), ('Stock', build_stock)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1112, 480, 0); pr('TRIG', 1050, 425, 0); pr('FORE', 560, 500, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'RICK BLASCHEZ', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(1054, 402, 0)), 'Pump': at3(*V3(600, 460, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
