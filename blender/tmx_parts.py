# TEAMAKER bipod battle rifle (game id tmk, build id tmx). Traced through its solved photo camera, on Rare Grade/Teamaker.jpg. Maker words and marks are our own.
# Moving: Pump, Trigger. Glow: GlowCyan (reticles); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'tmx_vp.py'\""))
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
def build_barrel():                                                                         # pronged flash hider, hex nut, twin-tube yoke
    G, D, K, A = M['gry'], M['bdk'], M['blk'], M['stl2']; p = []
    o = lx(0, 0, [(0, 0), (0, 10.2), (-1, 11.6), (-10, 12.0), (-31, 11.4), (-31, 0)], G, 72); o = cut(o, lx(0, 0, [(9, 0), (9, 8.6), (-1, 8.2), (-29, 7.4), (-29, 0)], M['drk'], 48))
    for a in range(4):
        t = a * math.pi / 2; c, s_ = math.cos(t), math.sin(t); q = hull([(9, 0, 5.4), (0, 0, 4.6), (-22, 0, 1.0)], K, None, 0) if 0 else None
        P_ = [(9, -5.2), (-1, -4.4), (-20, -1.3), (-21.4, 0), (-20, 1.3), (-1, 4.4), (9, 5.2)]
        o = cut(o, yprism(P_, 5, 30, K) if a == 0 else yprism(P_, -30, -5, K) if a == 2 else zpr([(x, y * .62) for x, y in P_], *((5, 30) if a == 1 else (-30, -5)), K))
    p.append(bevel(tidy(o), .5, 1, 30)); p.append(lx(0, 0, [(-28, 0), (-28, 12.4), (-29, 13.2), (-31.6, 13.2), (-32.4, 11.8), (-33.4, 11.8), (-34.2, 14), (-37, 15), (-38, 15), (-38, 0)], A, 72))
    p.append(bevel(xl(rg(0, 0, 16.8, 6), [(-37, .9, .9, 0), (-39, 1, 1, 0), (-50, 1, 1, 0), (-52, .92, .92, 0)], A), .5, 1, 25)); p.append(lx(0, 0, [(-50, 0), (-50, 13.2), (-56, 13.2), (-56, 0)], K, 64)); p.append(lx(0, 0, [(-54, 0), (-54, 12), (-352, 12), (-352, 0)], G, 64))
    H = [(18.6 * math.sin(math.radians(a)), 42 - 18.6 * math.cos(math.radians(a))) for a in range(180, 59, -12)] + [(13.4, 27), (12.8, 21), (13.4, 15)] + [(15.8 * math.sin(math.radians(a)), -15.8 * math.cos(math.radians(a))) for a in range(110, -1, -11)]
    p.append(bevel(ploft([(-54, [(max(0, a - 1.6), (b - 21) * .95 + 21) for a, b in H[::-1]]), (-56, H[::-1]), (-88, H[::-1]), (-90, [(max(0, a - 1.2), (b - 21) * .97 + 21) for a, b in H[::-1]]), (-132, [(max(0, a - 1.2), (b - 21) * .97 + 21) for a, b in H[::-1]])], G, 0), .5, 1, 40))
    p.append(lx(0, 42, [(-51, 0), (-51, 14.4), (-55, 14.4), (-55, 0)], K, 72)); p.append(lx(0, 42, [(-52, 7.6), (-43, 7.6), (-42.2, 8.4), (-42.2, 11.4), (-43.4, 12.6), (-52, 12.6), (-52, 7.6)], A, 80)); p.append(lx(0, 42, [(-50.6, 0), (-50.6, 8), (-52, 8), (-52, 0)], K, 48))
    for s in (1, -1): p.append(bevel(xprism([(s * 13, 22), (s * 15.6, 24), (s * 15.6, 30), (s * 13, 32)], -92, -122, D), .5, 1, 24))
    return J('Barrel', [q for q in p if q])
def hd(e=0, zt=74.5, zb=28.5): return [(19 - e, zb), (22 - e, zb + 3), (22 - e, 49), (18.6 - e, 67 - e * .5), (15 - e, zt - e - 1), (4, zt - .4 - e)]
def build_hood():                                                                           # long folded-steel hood: bright front frame, blue skin, strap, long slot
    B, BL, D, G, K, A, S_, W_ = M['blu'], M['bll'], M['bdk'], M['gud'], M['blk'], M['stl2'], M['slv'], M['whd']; p = []
    o = ploft([(-92, hd(.8)), (-94, hd()), (-300, hd()), (-392, hd())], S_, 0); I_ = [(-19, 0), (19, 0), (19.4, 47), (15.6, 65), (12.8, 71.6), (-12.8, 71.6), (-15.6, 65), (-19.4, 47)]; o = cut(o, xprism(I_, 0, -500, K)); o = cut(o, yprism([(-286, 44.5), (-289, 42), (-420, 42), (-420, 49.6), (-289, 49.6), (-286, 47)], -60, 60, K))
    o = cut(o, yprism([(-80, 10), (-126, 10), (-126, 29.5), (-134, 36), (-420, 36), (-420, 10)], -60, 60, S_), op='DIFFERENCE') if 0 else o; p.append(fl(tidy(o)))
    for s in (1, -1): p.append(bevel(xprism([(s * 18.6, 64.9), (s * 22.6, 49), (s * 23, 49), (s * 19.2, 67.2)], -95, -121, M['whs']), .3, 1, 24))
    q = ploft([(-125, [(12, 39), (22.7, 39.4), (22.7, 49), (19.4, 67.2), (15.6, 74.2), (4, 74.8)]), (-280, [(12, 39), (22.7, 39.4), (22.7, 49), (19.4, 67.2), (15.6, 74.2), (4, 74.8)])], B, 0); q = cut(q, xprism([(-21.6, 0), (21.6, 0), (21.6, 49), (18.4, 66.6), (14.8, 73.2), (-14.8, 73.2), (-18.4, 66.6), (-21.6, 49)], 0, -500, K)); p.append(fl(tidy(q)))
    q = ploft([(-281.4, [(12, 37), (22.5, 37.4), (22.5, 49), (19.2, 67.0), (15.4, 74), (4, 74.6)]), (-394, [(12, 37), (22.5, 37.4), (22.5, 49), (19.2, 67.0), (15.4, 74), (4, 74.6)])], B, 0); q = cut(q, xprism([(-21.4, 0), (21.4, 0), (21.4, 49), (18.2, 66.4), (14.6, 73), (-14.6, 73), (-18.2, 66.4), (-21.4, 49)], 0, -500, K)); q = cut(q, yprism([(-287, 45), (-289, 42.6), (-420, 42.6), (-420, 49), (-289, 49), (-287, 47)], -60, 60, K)); p.append(fl(tidy(q)))
    p.append(xprism([(-20.4, 40), (20.4, 40), (20.4, 51), (-20.4, 51)], -284, -480, K)); T = tree(p[0])
    # strap
    q = ploft([(-213, [(12, 57), (23.8, 58), (21.4, 68), (16.8, 76.6), (4, 77.8)]), (-240, [(12, 55.4), (24, 56.4), (21.6, 68), (16.8, 76.6), (4, 77.8)])], S_, 0); q = cut(q, xprism([(-21.6, 40), (21.6, 40), (21.6, 52), (18.6, 67), (14.6, 75.6), (-14.6, 75.6), (-18.6, 67), (-21.6, 52)], 0, -500, K)); p.append(bevel(fl(tidy(q)), .6, 1, 30))
    p.append(xprism([(-12, 75.4), (12, 74), (11, 75), (-11, 75)], -372, -391, K)); p.append(bevel(xprism([(-11, 75), (11, 74), (9.6, 76.2), (-9.6, 76.2)], -243, -378, B), .8, 1, 24)); p.append(xprism([(-9, 75.6), (9, 74), (9, 74.7), (-9, 74.7)], -106, -150, K))
    scw(p, 357, 245, 21.8, 4.6)
    for s in (1, -1):
        p.append(txs('TEA FRAME // BATCH 7-A', (413, 228), (521, 219.4), 22.8, s, W_, 7.4, 1))
        for u, v in ((391.5, 228), (641.5, 209)): p.append(pl([(u - 1.3, v - 4), (u + 1.3, v - 4), (u + 1.3, v + 3.4), (u - 1.3, v + 3.4)], 22.8, .5, .2, K, s, .2))
        for L in ([(376, 189), (380, 214), (382, 232), (388, 237), (600, 221)],): poly_(p, tree(p[2 + 0]), L, s, K, .8)
    # long polished strip that carries the hood, with two notches at the back
    P = [(384, 268), (398, 252), (640, 233.6), (880, 213.6), (892, 213), (908, 225.6), (900, 230), (860, 242.6), (822, 246), (819, 236), (811, 230), (780, 234.4), (500, 257.4)]
    for s in (1, -1):
        o = yprism(tri(mx(P, 21)), min(s * 17, s * 21), max(s * 17, s * 21), M['whs'])
        for N in ([(829.6, 214), (837.6, 214), (838.6, 234), (834, 234)], [(868.6, 211), (876.4, 211), (877.4, 230.6), (872.6, 230.6)]): o = cut(o, yprism(mx(N, 21), -60, 60, K))
        p.append(bevel(tidy(o), .9, 1, 24))
    return J('Hood', [q for q in p if q])
def build_guard():                                                                          # slotted steel tray with the wire loom above it
    G, B, D, K, A, CO, BZ = M['brz'], M['blu'], M['bdk'], M['blk'], M['stl2'], M['cpb'], M['glb']; p = []
    N = [(15, -24), (20.6, -14.6), (21, 8), (18, 15)]; o = ploft([(-92, [(a - .8, b) for a, b in N]), (-94, N), (-345, N)], G, 0); o = cut(o, xprism([(-13.4, -21.6), (13.4, -21.6), (18.4, -13.4), (18.6, 8), (16, 40), (-16, 40), (-18.6, 8), (-18.4, -13.4)], 0, -420, K))
    SL = [pill(370, 312, 407, 309.6, 15), pill(424, 308, 459.6, 305.4, 15), pill(475, 302.8, 509.6, 300.2, 15), pill(526, 300, 559.6, 296, 15), pill(574, 294, 608, 291.4, 14), pill(622, 288, 655.4, 285.4, 14), pill(343.6, 347, 381, 344, 13.6), pill(397, 341.4, 433.4, 338.6, 13.6), pill(448.6, 335.8, 484, 333, 13.6), pill(500, 330.4, 534.6, 327.6, 13.4), pill(549, 325, 583, 322.4, 13), pill(598, 319.6, 631.4, 317, 13), pill(645, 314, 677.6, 311, 13)]
    for Q in SL: o = cut(o, yprism(mx(Q, 20.8), -60, 60, K))
    p.append(tidy(o)); T = tree(p[0]); p.append(xprism([(-12.6, -20.6), (12.6, -20.6), (17.4, -13), (17.6, 7), (15, 10), (-15, 10), (-17.6, 7), (-17.4, -13)], -110, -342, K))
    for s in (1, -1): poly_(p, T, [(333.6, 307), (353.6, 305.4), (354, 325.6), (333.2, 327), (333.6, 307)], s, K, .8); poly_(p, T, [(672, 278), (709.6, 274.6), (709.6, 288.6), (672, 292), (672, 278)], s, K, .8)
    p.append(xprism([(-12, 10), (12, 10), (14, 14), (14, 34), (-14, 34), (-14, 14)], -110, -382, M['drk']))
    for s in (1, -1):
        Y = lambda y: s * y; p.append(bevel(yprism(tri(mx([(330, 276), (410, 269), (432, 266), (444, 268), (444, 278), (420, 281), (330, 290), (318, 292)], 17)), min(Y(12), Y(17)), max(Y(12), Y(17)), G), 1, 1, 24))
        for u in (443, 516, 585, 653, 714, 781): p.append(yprism(mx([(u - 2.4, 262 - (u - 443) * .095), (u + 2.4, 262 - (u - 443) * .095), (u + 2.4, 276 - (u - 443) * .095), (u - 2.4, 276 - (u - 443) * .095)], 18.4), min(Y(12), Y(18.4)), max(Y(12), Y(18.4)), D))
        F = lambda L: [(x, s * y, z) for x, y, z in L]; C = lambda L, r=1.15, m=CO: p.append(one(F([V3(*q) for q in smooth_(L, 5)]), r, m, 8))
        for i in range(4):
            j = i * 2.7; C([(446, 262 + j, 17), (470, 268 + j, 18), (492, 267 + j * .9, 18), (516, 258 + j, 17.4), (548, 257 + j, 17), (585, 252 + j, 17), (620, 250 + j, 16.4), (653, 247 + j, 17), (690, 240 + j * .8, 17), (714, 237 + j * .8, 17), (750, 236 + j * .8, 16.6), (783, 233 + j * .9, 16.4)])
            C([(446, 264 + j, 18), (460, 272 + j, 20), (472, 285 + j * .8, 22.6), (486, 295 + j * .6, 23.2), (506, 297 + j * .7, 21.6), (510, 298 + j * .7, 17)])
            C([(590 + j, 250, 17.6), (603 + j * .7, 256, 20), (606 + j * .7, 270, 22.8), (598 + j * .7, 284 + j * .4, 23), (584, 290 + j * .5, 21.6), (578, 291 + j * .5, 17)]) if i < 3 else None
            C([(657, 246 + j * .6, 17.4), (640 + j * .4, 252 + j * .6, 19.6), (630 + j * 1.2, 262, 22.4), (628 + j * 1.3, 274, 23), (627 + j * 1.3, 288, 22)])
        # brass harness clamps
        p.append(bevel(yprism(mx([(624, 264), (638.6, 262.6), (638.6, 273), (624, 274.4)], 24.4), min(Y(20), Y(24.8)), max(Y(20), Y(24.8)), BZ), .7, 1, 24)); [p.append(disc(u, 268.4, 24.8, 1.5, .5, s, K, 14)) for u in (628, 634.6)]
        [p.append(one(F([V3(538 + k * 8, 265, 22), V3(538.4 + k * 8, 280, 23.4), V3(538 + k * 8, 294, 23)]), 1.25, BZ, 10)) for k in (0, 1)]; C([(531, 270, 20), (536, 263, 22.4), (544, 265, 23), (551, 262, 22)], 1.1, BZ)
        p.append(bevel(yprism(mx([(527, 296), (534, 291), (548, 292), (559, 297), (558, 311), (546, 313), (528, 313)], 22.4), min(Y(19), Y(22.4)), max(Y(19), Y(22.4)), BZ), .7, 1, 24)); [p.extend([disc(u, v, 22.6, 2.5, 1.4, s, BZ, 20), disc(u, v, 23.2, 1.0, 1.3, s, K, 12)]) for u, v in ((531, 307), (541.6, 303), (552.6, 304))]
    BK = [(718, 263), (757, 256.6), (765, 261), (766, 300), (763, 322), (750, 326), (712, 328.6), (711, 322), (716, 306)]; p += ps(BK, 10, 24, B, 1.8); p += ps([(722, 300), (762, 296), (760, 320), (718, 324)], 14, 24.8, B, .8); scw(p, 736.6, 276.6, 23.8, 4.6)
    p.append(xprism([(-16, -21), (16, -21), (16, 12), (-16, 12)], -340, -384, D)); return J('Guard', [q for q in p if q])
def ub(x, zt, zb, w=22, zs=-64): return [(max(2, w * .34), zb), (w * .78, zb + (zs - zb) * .34), (w, zs), (w, zt - 13 if zt - 13 > zs + 1 else zs + 1), (w * .66, zt - 1), (4, zt)]
def build_under():                                                                          # under-barrel module: split shell, open tube window, louvres, knurled nose ring
    B, BL, D, G, K, A, BZ, W_ = M['blu'], M['bll'], M['bdk'], M['gud'], M['blk'], M['stl2'], M['brz'], M['whd']; p = []
    U = [(-114, ub(0, -29, -66, 21, -65)), (-116, ub(0, -28, -67, 22, -65)), (-292, ub(0, -29.6, -67, 22, -65)), (-340, ub(0, -30.4, -67, 22, -65)), (-356, ub(0, -34, -66, 21, -65)), (-362, ub(0, -40, -66, 19, -65))]
    o = ploft(U, B, 0); W = [(-163, -10), (-172, -31), (-196, -58), (-284, -58), (-298, -51), (-306, -40), (-296, -28), (-286, -10)]; o = cut(o, yprism(W, -60, 60, K)); o = cut(o, lx(0, -54, [(-100, 0), (-100, 16.8), (-320, 16.8), (-320, 0)], K, 48)); p.append(fl(tidy(o)))
    L = [(-119, [(8, -69), (14, -68.4), (21.4, -67), (21.8, -66), (16, -65.4), (4, -65.2)])] + [(x, [(5, zb), (15, zb + (-66 - zb) * .22), (21, zb + (-66 - zb) * .62), (22, -66.4), (16, -65.6), (4, -65.4)]) for x, zb in ((-140, -77), (-168, -88), (-200, -98.6), (-216, -102.6), (-262, -104), (-312, -103.6), (-325, -100), (-334, -93), (-352, -89), (-363, -86))]
    q = ploft(L, B, 0)
    for i, u in enumerate((481, 499.4, 517.6, 536, 554, 571, 588)):
        v = 428 - i * 1.9; q = cut(q, yprism(mx([(u - 2.4, v), (u, v - 2), (u + 2.6, v), (u + 2.6, v + 21), (u, v + 23), (u - 2.4, v + 21)], 22), -60, 60, K)); a, c = u + 9, v + 14; q = cut(q, yprism(tri(mx([(a - 2, c), (a + 1, c - 2), (a + 3, c), (a + 2.6, c + 10), (a - 1, c + 21), (a - 5, c + 26), (a - 8, c + 26), (a - 4.6, c + 18), (a - 2.4, c + 9)], 20.6)), -60, 60, K))
    q = cut(q, yprism(mx([(633, 450), (637, 440), (643, 437.6), (686, 431), (690, 433), (688, 443), (683, 446), (637, 453)], 21.6), -60, 60, K)); p.append(fl(tidy(q))); T, T2 = tree(p[0]), tree(p[1])
    p.append(xprism([(-15, -92), (15, -92), (17, -70), (-17, -70)], -196, -330, M['drk'])); 
    for s in (1, -1): p += [pl([(667 + k * 6, 437 - k), (671.6 + k * 6, 436.2 - k), (671.6 + k * 6, 443 - k), (667 + k * 6, 443.8 - k)], 15.4, 1.6, .3, A, s, .2) for k in range(3)]
    # tube seen in the window
    p.append(lx(0, -54, [(-120, 0), (-120, 16), (-262, 16), (-264, 14.8), (-268, 14.8), (-270, 16), (-277, 16), (-284, 11), (-287, 9.4), (-306, 9.4), (-306, 0)], G, 72)); TT = tree(p[-1])
    for s in (1, -1):
        p.append(bevel(band([(496, 384), (574, 376), (581, 379), (584, 394), (580, 397), (504, 403), (497, 398)], 11, 16.6, K, s), .8, 1, 24)); F = lambda L_: [(x, s * y, z) for x, y, z in L_]
        for k in range(4): p.append(one(F([V3(524, 383 + k * 4.6, 16.8), V3(578, 378 + k * 4.4, 16.8)]), .9, (M['cpb'], M['stl2'], M['cpd'], BZ)[k], 8))
        for k in range(5): p.append(ycx3(499 + k * 5, 502 + k * 5, 393 - k * .5, s * 13, 5.4 if k % 2 else 4.4, A))
        p.append(txs('04 08 15 16', (527, 400.6), (572, 396.6), 17.4, s, M['whd'], 3.6, 1)); poly_(p, TT, [(512, 366), (520, 375), (560, 371), (566, 361)], s, K, .8)
        poly_(p, T, [(612.6, 399), (614, 420), (613, 466)], s, K, .9); poly_(p, T2, [(612.6, 402), (614.6, 430), (612, 466)], s, K, .9); p.append(pl([(616, 403), (620, 403), (620, 425), (616, 427)], 22.1, .6, .2, D, s, .2)); p.append(pl([(396, 402.6), (405, 401.6), (406, 411.6), (397, 412.8)], 22.1, .6, .3, D, s, .3)); p.append(pl([(624, 406), (626.6, 406), (626.6, 416), (624, 416)], 22.3, .4, .1, W_, s, .1))
        [p.append(txs(t_, (629, 408.6 + i * 3.6), (629 + w_, 405.8 + i * 3.6), 22.3, s, W_, 2.6, 1)) for i, (t_, w_) in enumerate((('KEEP LOUVRES CLEAR', 30), ('STEEP 4 MIN MAX', 27), ('TMK UNDER UNIT', 25)))]; [p.append(txs(t_, (695, 365 + i * 5), (725, 362 + i * 5), 21.2, s, W_, 3.8, 1)) for i, t_ in enumerate(('HOT WATER', 'BATCH 7-A', 'LOT 012'))]
        poly_(p, T, [(676, 392), (746, 383), (748, 356), (741, 344)], s, K, .8)
    scw(p, 735.6, 416, 21.8, 2.6)
    # nose: knurled ring, socket, small tube
    r = lx(0, -59, [(-103, 17), (-103, 21.4), (-104.4, 22.8), (-107, 22.8), (-108, 22), (-119, 22), (-120, 22.8), (-122.4, 22.8), (-123, 21), (-126, 20), (-126, 0), (-112, 0), (-112, 17), (-103, 17)], G, 96); p.append(r)
    for i in range(48):
        a = 2 * math.pi * i / 48
        for g in (1, -1): p.append(one([(-108.4 - k * 2.55, 22.0 * math.cos(a + g * k * .085), -59 + 22.0 * math.sin(a + g * k * .085)) for k in range(5)], .55, G, 4))
    p.append(lx(0, -59, [(-92, 7), (-92, 10.6), (-93, 11.8), (-99, 11.8), (-100, 13.4), (-113, 13.4), (-113, 0), (-96, 0), (-96, 7), (-92, 7)], G, 64)); p.append(lx(0, -59, [(-122, 0), (-122, 16), (-138, 15), (-150, 13), (-150, 0)], BZ, 48))
    # bronze rear ring
    p.append(lx(0, -69, [(-357, 0), (-357, 27.6), (-358.6, 29.4), (-366, 29.4), (-367.6, 27.8), (-370, 27), (-370, 0)], BZ, 80))
    return J('Under', [q for q in p if q])
def ycx3(a, b, v, y, r, m, n=20): A_, B__ = V3(a, v, abs(y)), V3(b, v, abs(y)); return lathe3(at3(A_[0], y, A_[2]), at3(B__[0], y, A_[2]), [(0, 0), (0, r), (1, r), (1, 0)], m, n)
def build_bipod():
    B, D, G, K, A = M['blu'], M['bdk'], M['gud'], M['blk'], M['stl2']; p = [pb([(342, 482), (350, 474), (396, 460), (399, 466), (398, 486), (374, 500), (353, 503), (345, 494)], 13, B, 1.8)]; p += ps([(379, 480), (396, 471), (396, 479), (380, 488)], 9, 13.6, K, .4)
    for s in (1, -1):
        P0, P1, P2 = (-106, s * 15.5, -90), (-23, s * 34.6, -121), (40, s * 48.6, -146); d = [(b - a) for a, b in zip(P0, P2)]; at = lambda t, dz=0, dy=0: (P0[0] + d[0] * t, P0[1] + d[1] * t + dy, P0[2] + d[2] * t + dz)
        p.append(bevel(beam(at(0), at(.6), 9.4, 14, B, c=.3), .4, 1, 24)); p.append(bevel(beam(at(.54), at(.99), 13.4, 19, B, c=.32), .5, 1, 24)); p.append(bevel(beam(at(.535), at(.565), 14.6, 20.4, B, c=.3), .4, 1, 24)); p.append(bevel(beam(at(.545), at(.69, 2.2), 14.4, 14, B, c=.3), .5, 1, 24))
        for t in (.16, .40): p.append(bevel(beam(at(t, -.6), at(t + .09, -.6), 10.4, 6.4, K, c=.2), .3, 1, 24)); p.append(beam(at(t + .02, -.6), at(t + .07, -.6), 10.9, 3.4, D, c=.2))
        p.append(beam(at(.97), at(1.1), 8, 11, D, c=.3)); n = (.86, s * .19, -.34)
        q = lambda a, h: (at(1.05)[0] + n[0] * (a + 3) + .36 * (h - 5), at(1.05)[1] + n[1] * (a + 3), at(1.05)[2] + n[2] * (a + 3) + .93 * (h - 5))
        p.append(bevel(beam(q(0, 21), q(0, -25), 17, 6, B, up=n, c=.3), .6, 1, 24)); p.append(bevel(beam(q(4.6, 17), q(4.6, -21), 14, 8, D, up=n, c=.3), .8, 1, 24)); p.append(bevel(beam(q(9, 11), q(9, -15), 10, 6, G, up=n, c=.35), .7, 1, 24))
        p += [disc(363, 487.6, 13.2, 6.2, 1.4, s, K, 32), disc(363, 487.6, 14.2, 5.2, 2.4, s, A, 32), disc(363, 487.6, 14.8, 3.6, 2.2, s, G, 32)]; p.append(bevel(xprism([(s * 9, -98), (s * 18, -98), (s * 18, -84), (s * 9, -84)], -101, -124, B), 1.6, 1, 24))
    p.append(xprism([(-10, -92), (10, -92), (10, -78), (-10, -78)], -104, -130, D)); return J('Bipod', [q for q in p if q])
def build_receiver():                                                                       # forked upper, flat receiver, side box, rear tubes and rear block
    B, BL, D, G, K, A, BZ, S_, W_, DB = M['blu'], M['bll'], M['bdk'], M['gud'], M['blk'], M['stl2'], M['brz'], M['slv'], M['whd'], M['blu2']; p = []
    UP = [(790, 163), (836, 160.6), (884, 149.6), (945, 134.6), (975, 128), (1019, 125.4), (1026, 104), (1044.4, 103.6), (1048, 118), (1052, 134), (1058, 145.4), (1070, 143), (1070, 172), (1072, 206), (984, 212), (944, 219), (905, 222), (884, 211), (790, 219)]
    for s in (1, -1):
        q = yprism(tri(mx(UP, 22)), min(s * 10.5, s * 22), max(s * 10.5, s * 22), B); q = cut(q, yprism(mx(pill(640, 218, 926, 194.6, 13), 22), -60, 60, K)); p.append(bevel(tidy(q), 3.0, 1, 30))
        p.append(bevel(yprism(tri(mx([(800, 172), (842, 163.6), (900, 149), (950, 137), (985, 130), (1022, 127), (1028, 106.4), (1042.6, 106), (1046, 122), (1056, 146), (980, 151), (930, 160), (850, 181), (800, 184)], 23)), min(s * 18, s * 22.9), max(s * 18, s * 22.9), M['bll']), 1.2, 1, 24))
        p.append(bevel(yprism(mx([(984, 180), (1080, 173.4), (1086, 184), (1083, 204.6), (983, 212)], 24.6), min(s * 14, s * 24.6), max(s * 14, s * 24.6), B), 1.2, 1, 24)); T = tree(p[-1]); p.append(pl(pill(1047, 191, 1075, 189, 11), 24.7, .6, .3, K, s, .3)); poly_(p, T, [(1001, 184), (1034, 182), (1034, 203), (1000, 205.6), (1001, 184)], s, K, .7)
        for L in ([(1008, 189), (1018, 194), (1025, 201)], [(1010, 188), (1020, 192), (1027, 199)], [(1008, 200), (1013, 196)], [(1014, 201), (1017, 197)], [(1020, 202), (1021, 198)]): poly_(p, T, L, s, W_, 1.1)
        [p.append(txs(t_, (960, 164 + i * 4), (980, 162.4 + i * 4), 22.4, s, W_, 3, 1)) for i, t_ in enumerate(('TMK-09', 'POUR', 'SLOWLY'))]
        TU = tree(p[1] if s > 0 else p[-1]); 
        for u in (1025.6, 1042.4): p.append(pl([(u - 2.4, 153), (u + 1.4, 152), (u + 5, 174), (u + 1, 175)], 23, .8, .3, M['whs'], s, .3))
        for L in ([(1027, 122), (1030, 133), (1036, 140)], [(1042, 121), (1040, 132), (1036, 140)], [(1031, 121), (1034.6, 128), (1034.6, 136)], [(1038, 121), (1037, 128), (1036.6, 136)]): p += [pl([(a[0] - .7, a[1]), (a[0] + .7, a[1]), (c[0] + .7, c[1]), (c[0] - .7, c[1])], 23, .4, .1, W_, s, .1) for a, c in zip(L, L[1:])]
    p.append(bevel(yprism(tri([(x, z + (4.5 if z > 62 else 0)) for x, z in mx([(804, 164), (945, 134.6), (975, 128), (1019, 125.4), (1019, 170), (804, 186)], 22)]), -21, -13, B), 1.6, 1, 30))
    p.append(xprism([(-11.5, 22), (11.5, 22), (11.5, 60), (-11.5, 60)], -386, -616, D)); p.append(bevel(xl([(-9, 60), (9, 60), (9, 63), (-9, 63)], [(-394, 1, 1, 60), (-600, 1, 1, 60)], K), .4, 1, 24)); p.append(xprism([(-10.8, 60), (10.8, 60), (10.8, 80.4), (-10.8, 80.4)], -506, -586, D))
    # flat receiver body
    q = pb([(764, 238), (880, 224), (984, 208), (1096, 206), (1114, 236), (1130, 282), (1100, 300), (1060, 300), (925, 332), (800, 322), (766, 324)], 17, B, 2.0); p.append(q); T = tree(q); ln(p, T, [(800, 304), (846, 306), (925, 326), (1062, 280), (1100, 268)], K, 1.0)
    for s in (1, -1): p += [disc(1099, 252, 17.2, 3.4, .5, s, K, 24), disc(1099, 252, 17.4, 2.7, .6, s, B, 24)]
    p += ps([(1029, 256), (1041, 254), (1046, 248), (1068, 248), (1070, 254), (1063, 266), (1045, 267), (1040, 261), (1029, 262)], 12, 19.6, A, .7); p += ps([(1047, 253), (1061, 252), (1058, 262), (1048, 262)], 14, 20.4, K, .4)
    # rear tubes
    p.append(lx(0, 58, [(-618, 0), (-618, 8.4), (-632, 8.4), (-632, 0)], D, 40)); p.append(lx(0, 58, [(-628, 0), (-628, 12), (-630, 13.4), (-778, 13.4), (-784, 12), (-784, 0)], B, 72)); p.append(bevel(lx(0, 58, [(-666, 13), (-667, 14.6), (-742, 14.6), (-743, 13), (-666, 13)], M['brz'], 72), .3, 1, 30))
    p.append(lx(0, 36, [(-610, 0), (-610, 13.6), (-612, 15.6), (-694, 15.6), (-694, 0)], B, 80)); p.append(lx(0, 36, [(-690, 0), (-690, 13), (-760, 13), (-760, 0)], BZ, 64)); p.append(lx(0, 36, [(-678, 15.4), (-678, 15.9), (-679, 15.9), (-679, 15.4), (-678, 15.4)], K, 64)); o = lx(0, 36, [(-692, 0), (-692, 15.6), (-776, 15.6), (-776, 0)], B, 80)
    for s in (1, -1): o = cut(o, yprism([(-700, 27), (-704, 24), (-744, 24), (-744, 45), (-712, 45), (-704, 40), (-700, 34)], 4 if s > 0 else -60, 60 if s > 0 else -4, K))
    p.append(tidy(o)); 
    for s in (1, -1): poly_(p, tree(p[-1]), [(1190, 184), (1236, 178)], s, K, .6) if 0 else None; p.append(bevel(xprism([(s * 6, 26), (s * 14, 28), (s * 14, 35), (s * 6, 36)], -706, -742, BZ), .6, 1, 24)); p.append(bevel(xprism([(s * 6, 37), (s * 13, 37.6), (s * 11, 43), (s * 6, 44)], -704, -742, BZ), .6, 1, 24))
    # rear block
    RB = [(1100, 214), (1140, 210), (1240, 196), (1240, 160), (1262, 152), (1270, 136), (1280, 135), (1284, 150), (1276, 252), (1250, 256), (1240, 252), (1168, 256), (1110, 236)]; q = pb(RB, 16.6, B, 2.4); p.append(q); T = tree(q); p += ps([(1145, 212.6), (1238, 204), (1237, 219), (1226, 221), (1141, 229)], 12, 19.4, BZ, 1.6); p += ps([(1102, 214), (1144, 209), (1140, 230), (1096, 233)], 10, 18.2, B, 1.6); p += ps([(1174, 230), (1258, 221), (1254, 250), (1240, 247), (1170, 254)], 10, 18, B, .8)
    for s in (1, -1): p += [disc(1267, 193, 16.8, 6.4, 1.6, s, K, 36), disc(1267, 193, 17.4, 5.6, 2.2, s, BZ, 36), disc(1267, 193, 19.4, 3.4, .6, s, D, 36), disc(1267, 193, 19.8, 2.3, .7, s, BZ, 36)]; p += [txs('TMK 7-A', (1214, 235.6), (1236, 233), 18.1, s, W_, 4, 1), txs('LOT 012', (1214, 241), (1236, 238.4), 18.1, s, W_, 3.4, 1)]; ln(p, T, [(1240, 165), (1262, 162)], K, .8) if s > 0 else None
    for u, v in ((1246, 173), (1272, 173), (1238, 159)): scw(p, u, v, 16.5, 1.7)
    p.append(pb([(1240, 156), (1265, 148), (1266, 131), (1250, 130), (1238, 134)], 11, B, 1)); return J('Receiver', [q for q in p if q])
def build_side():                                                                           # charging assembly on the near side, plain cover on the far side
    B, D, G, K, A, BZ, BR, S_ = M['blu'], M['bdk'], M['gud'], M['blk'], M['stl2'], M['gld'], M['gld'], M['slv']; p = []; zc, yc = 17, 27; C = lambda ST, m, n=48: p.append(lathe3(at3(ST[0][0], yc, zc), at3(ST[-1][0], yc, zc), [((x - ST[0][0]) / (ST[-1][0] - ST[0][0]), r) for x, r in ST], m, n))
    C([(-363, 0), (-363, 5), (-364, 6), (-374, 6), (-375, 5), (-375, 0)], S_); C([(-374, 0), (-374, 4.6), (-420, 4.8), (-445, 11), (-450, 12.4), (-452, 12.4), (-452, 0)], G); C([(-451, 0), (-451, 11), (-453, 12.6), (-457, 12.6), (-459, 11), (-459, 0)], A); C([(-458, 0), (-458, 11.6), (-536, 11.6), (-536, 0)], K)
    for a in range(8):
        t = math.pi / 8 + a * math.pi / 4; c, s_ = math.cos(t), math.sin(t); m = (A, G, D, G, D, G, D, G)[a]
        p.append(bevel(xprism([(yc + c * 10 - s_ * 4.2, zc + s_ * 10 + c * 4.2), (yc + c * 12.6 - s_ * 4.6, zc + s_ * 12.6 + c * 4.6), (yc + c * 12.6 + s_ * 4.6, zc + s_ * 12.6 - c * 4.6), (yc + c * 10 + s_ * 4.2, zc + s_ * 10 - c * 4.2)], -461, -533, m), .5, 1, 24))
    p.append(bevel(xprism([(yc - 4, zc + 12), (yc + 4, zc + 12), (yc + 4, zc + 14.6), (yc - 4, zc + 14.6)], -462, -532, S_), .4, 1, 24)); p += [xprism([(yc - 2.4, zc + 14), (yc + 2.4, zc + 14), (yc + 2.4, zc + 15), (yc - 2.4, zc + 15)], -466 - i * 6.6, -469.6 - i * 6.6, K) for i in range(10)]
    C([(-535, 0), (-535, 12), (-537, 12.6), (-542, 12.6), (-544, 11), (-546, 11.4), (-560, 7), (-562, 5), (-562, 0)], G); C([(-543, 0), (-543, 12), (-545, 12), (-545, 0)], A)
    p.append(bevel(xprism([(yc + 9, zc - 6), (yc + 15, zc - 6), (yc + 15, zc + 5), (yc + 9, zc + 5)], -512, -538, K), .8, 1, 24)); [p.append(bevel(xprism([(yc + 10, zc + z0), (yc + 16.4, zc + z0), (yc + 16.4, zc + z0 + 3), (yc + 10, zc + z0 + 3)], -511, -540, S_), .5, 1, 24)) for z0 in (3.4, -6.6)]
    p.append(bevel(xprism([(yc + 2, zc - 14.6), (yc + 11, zc - 14.6), (yc + 11, zc - 11.6), (yc + 2, zc - 11.6)], -462, -524, S_), .5, 1, 24))
    o = yprism(tri(mx([(782, 262), (884, 249), (886, 262), (880, 276), (874, 285), (826, 291), (802, 286), (787, 276)], 20)), 16, 20, S_); o = cut(o, yprism(mx([(832, 256), (860, 252), (861, 261), (857, 265), (836, 267), (832, 263)], 20), 10, 60, K)); p.append(bevel(tidy(o), .8, 1, 24))
    p.append(bevel(yprism(tri(mx([(876, 260), (984, 236), (1016, 226), (1048, 222), (1048, 243), (1040, 251), (1000, 264), (940, 270), (880, 279)], 19.6)), 15, 19.6, BZ), .8, 1, 24)); p += [disc(1040, 230, 19.8, 1.8, .6, 1, S_, 16), disc(998, 258, 19.8, 1.6, .5, 1, K, 16)]
    p += [bevel(yprism(mx([(942 + k * 5, 264), (946 + k * 5, 263.4), (944.6 + k * 5, 275), (941 + k * 5, 275)], 21), 18, 21, BZ), .4, 1, 24) for k in range(3)]; p.append(txs('TEAMAKER', (899, 275), (926, 270), 19.8, 1, K, 5, 1))
    LV = [(922, 299), (923, 295), (934, 294), (932, 290), (944, 284), (950, 281), (958, 281), (964, 284), (1006, 278.4), (1010, 284), (1009, 291), (1003, 298), (970, 302), (964, 303), (960, 308), (954, 308), (946, 303), (936, 301), (934, 299)]
    for s in (1, -1):
        o = yprism(tri(mx(LV, 20.6)), min(s * 16, s * 20.6), max(s * 16, s * 20.6), BZ); o = cut(o, yprism(tri([(V3(955, 294.6, 20.6)[0] + 3.4 * math.cos(a * math.pi / 8), V3(955, 294.6, 20.6)[2] + 3.9 * math.sin(a * math.pi / 8)) for a in range(16)]), -60, 60, K)); p.append(bevel(tidy(o), .7, 1, 24)); p += [disc(1003, 288.6, 20.8, 3, .6, s, K, 20), disc(1003, 288.6, 21, 2.2, .8, s, BZ, 20), disc(975, 290, 20.8, 2.2, 1, s, S_, 18)]
        [p.append(pl([(966 + k * 9, 298.6 - k), (972 + k * 9, 298 - k), (972 + k * 9, 300 - k), (966 + k * 9, 300.6 - k)], 20.8, .4, .1, K, s, .1)) for k in range(3)]
    p += ps([(782, 258), (890, 246), (1046, 226), (1046, 246), (1000, 264), (880, 279), (826, 288), (790, 278)], 14, 20.4, B, 1.4, S=(-1,)); scw(p, 800, 268, 20.2, 2.4, S=(-1,)); scw(p, 1030, 240, 20.2, 2.4, S=(-1,)); p += ps([(840, 262), (980, 246), (980, 256), (840, 272)], 16, 21, D, .8, S=(-1,)); return J('Side', [q for q in p if q])
def build_frame():                                                                          # skeleton lower: struts, guard loop, grip with rubber pads
    B, BL, D, G, K, A, BZ, W_, R1 = M['blu'], M['bll'], M['bdk'], M['gud'], M['blk'], M['stl2'], M['brz'], M['whd'], M['rbg']; p = []
    FR = [(756, 366), (800, 316), (846, 306), (925, 326), (1062, 280), (1108, 264), (1116, 284), (1036, 313), (1034, 336), (1041, 360), (1055, 386), (1066, 416), (1070, 445), (1069, 473), (1060, 484), (1056, 499), (985, 512.6), (970, 507), (951, 512.6), (925, 500), (760, 439)]
    HO = chk([(862, 407), (866, 394), (876, 376), (892, 364), (946, 344), (962, 346), (957, 380), (1000, 390), (1012, 408), (1020, 430), (1023, 452), (1018, 474), (1003, 492), (972, 480), (959, 461), (944, 454), (928, 455), (874, 429), (866, 420)], 1); WN = [(766, 322), (800, 320), (846, 322), (884, 331), (885, 343), (878, 350), (766, 371)]
    q = pb(FR, 13, B, 3.4, (HO,), 2); 
    for s in (1, -1): q = cut(q, yprism(tri(mx(WN, 13)), 7.6 if s > 0 else -60, 60 if s > 0 else -7.6, D))
    p.append(tidy(q)); T = tree(p[-1]); p += ps([(766, 327), (843, 329), (842, 346), (766, 361)], 4, 10.4, BZ, 1); p += [q_ for k in range(3) for q_ in ps([(800 + k * 6, 329), (803 + k * 6, 329), (804 + k * 6, 346), (801 + k * 6, 346)], 8, 10.9, K, .3)]
    # raised strut, bright facet, grey inlay
    p += ps([(762, 374), (886, 340), (925, 331), (1100, 272), (1112, 280), (1036, 311), (960, 339), (880, 364), (864, 404), (762, 420)], 9, 16, B, 2.0); TS = tree(p[-2]); p += ps([(762, 394), (912, 336), (920, 344), (880, 357), (762, 405)], 12, 17.2, BL, .9); p += ps([(916, 334), (1064, 284), (1096, 276), (1094, 281), (922, 342)], 12, 17.0, BZ, .8); p += ps([(859, 361), (870, 356), (872, 363), (861, 367)], 14, 17.7, M['whd'], .2)
    for s in (1, -1):
        p.append(txs('TEA FRAME // BATCH 7-A', (772, 379), (835, 356), 16.2, s, W_, 5, 1)); p += [disc(862, 339.6, 13.2, 5, .6, s, K, 30), disc(862, 339.6, 13.4, 4.2, .8, s, B, 30), disc(807, 402.6, 16.2, 2.6, .5, s, K, 20), disc(807, 402.6, 16.4, 1.9, .6, s, B, 20)]
        [p.append(pl([(u, v), (u + 9, v - 2), (u + 9.6, v + 6), (u + .6, v + 8)], 14, 2, .4, D, s, .2)) for u, v in ((786, 421), (834.6, 412))]
    p += ps([(829, 459), (841, 453), (929, 487), (929, 497), (922, 500)], 8, 14, B, 1.0); ln(p, T, [(829, 459), (841, 453), (929, 487), (928, 498)], K, .9); ln(p, T, [(872, 442), (936, 474)], D, .5); ln(p, T, [(866, 424), (873, 434), (958, 474), (976, 494), (974, 506)], BL, .6)
    p += [bevel(hull([V3(u, v, y) for u, v, y in ((926, 458, 9), (944, 455, 8), (960, 462, 9), (978, 490, 9), (974, 505, 12), (951, 511, 11), (930, 497, 13), (926, 470, 14), (957, 473, 14.6))], B), .6, 1, 24)]
    # grip
    GP = [(956, 344), (996, 340), (1038, 316), (1040, 338), (1048, 360), (1061, 387), (1070, 416), (1073, 445), (1071, 474), (1058, 486), (1006, 498), (992, 490), (1006, 474), (1011, 452), (1009, 430), (1000, 408), (990, 389), (960, 386)]; p.append(pb(GP, 14.6, B, 5.4, (), 3)); TG = tree(p[-1])
    for Q in ([(991, 387), (998, 383), (1008, 380), (1018, 387), (1022, 398), (1010, 410), (1002, 412)], [(1003, 417), (1010, 415), (1022, 407), (1028, 412), (1038, 447), (1030, 459), (1014, 466), (1010, 465), (1013, 452), (1010, 432)], [(1006, 334), (1031, 320), (1033, 340), (1041, 362), (1052, 384), (1043, 392), (1036, 390), (1029, 371), (1006, 362), (1002, 348)], [(1042, 406), (1055, 392), (1064, 415), (1068, 444), (1067, 460), (1058, 468), (1051, 464)]):
        Q = chk(Q, 2); p += ps(Q, 6, 16.4, R1, 2.0); ln(p, TG, Q[::2] + Q[:1], K, 1.7)
    p += ps([(950, 345), (962, 343), (995, 342), (996, 356), (965, 376), (956, 385), (950, 382)], 6, 15.6, B, 1.6); p += ps([(950, 345), (962, 344), (962, 384), (953, 385), (949, 381)], 6, 16.4, K, 1.0); ln(p, TG, [(985, 491), (1000, 501), (1056, 492)], BL, .8)
    for u, v in ((770, 430), (905, 480), (780, 366)): [srs(p, u, v, T, s, 1.4, 13) for s in (1, -1)]
    # magwell
    MB = [(1108, 238), (1168, 232), (1254, 250), (1256, 330), (1190, 345), (1130, 340), (1122, 300)]; p.append(pb(MB, 17, B, 2.4)); TB = tree(p[-1]); q = [(1118, 306), (1126, 308), (1176, 302.6), (1184, 307), (1187, 330), (1195, 337), (1232, 309), (1246, 268), (1256, 256), (1270, 253.4), (1267, 331), (1254, 341), (1242, 377.6), (1142, 361), (1128, 355), (1124, 336)]; p.append(pb(q, 21, B, 2.8)); TM = tree(p[-1])
    p.append(pb([(1118, 305), (1130, 306), (1140, 314), (1146, 334), (1146, 361), (1127, 355), (1122, 333)], 22, BZ, 3.4, (), 2)); p += ps([(1170, 256), (1240, 249), (1238, 275), (1232, 280), (1168, 287), (1163, 280), (1166, 256)], 10, 19.4, B, 1.0); p += ps([(1124, 243), (1160, 238), (1160, 260), (1133, 271)], 12, 19.6, B, 1.2); ln(p, TB, [(1111, 236), (1127, 290), (1184, 290)], K, 1.0)
    for s in (1, -1):
        p += [pl(pill(1193, 303, 1219, 298, 14), 17.2, .9, .3, D, s, .3), txs('05', (1200, 304), (1213, 301.6), 18.2, s, W_, 7, 1)]; p += [disc(1229.6, 347, 21.2, 7.4, .5, s, K, 36), disc(1229.6, 347, 21.4, 6.6, .7, s, B, 36)]; p.append(txs('HOOK 7', (1212, 262), (1236, 259), 19.6, s, W_, 5, 1)); poly_(p, TM, [(1100, 308), (1176, 302.8), (1184, 307), (1187, 330), (1195, 337), (1232, 309), (1246, 270)], s, BL, 1.0) if 0 else None
    p += ps([(1151, 327), (1166, 325), (1167, 335), (1152, 337.6)], 16, 23, A, .8); p += ps([(1143, 283), (1156, 282), (1158, 293), (1145, 294)], 14, 18.4, D, .6); return J('Frame', [q for q in p if q])
def build_stock():
    BZ, D, K, A, B, G, R1 = M['brz'], M['bdk'], M['blk'], M['stl2'], M['blu'], M['gud'], M['rbg']; p = [pb([(1282, 137), (1292, 133), (1303, 137), (1304, 162), (1300, 208), (1292, 238), (1284, 252), (1254, 254), (1258, 214), (1262, 160), (1268, 140)], 13, BZ, 2.6)]
    p.append(lx(0, 44, [(-776, 0), (-776, 5.4), (-846, 5.4), (-846, 0)], A, 32)); p.append(pb([(1268, 254), (1282, 253), (1284, 262), (1280, 296), (1300, 318), (1296, 334), (1262, 334), (1266, 300)], 9, A, 1.4)); p.append(lx(0, -72, [(-792, 0), (-792, 5), (-840, 5), (-840, 0)], G, 32))
    BC = [(1315, 119.5), (1322, 146), (1318, 184), (1310, 224), (1306, 262), (1305, 300), (1301, 336)]; st_ = lambda a, b, e=0: [(u + a, v + (e if k == 0 else -e if k == 6 else 0)) for k, (u, v) in enumerate(BC)] + [(u + b, v + (e if k == 0 else -e if k == 6 else 0)) for k, (u, v) in reversed(list(enumerate(BC)))]
    p.append(pb(st_(-8, 1), 14.6, A, 1.6)); p.append(pb(st_(-3, 24, 3), 13.4, K, .3)); p += [pb(st_(a, a + 4.8), 15.8, BZ, 1.0) for a in (1.6, 8, 14.4)]; p.append(pb([(1312, 125), (1320, 123), (1322, 140), (1312, 138)], 13, BZ, 2)); p.append(pb([(1286, 334), (1296, 327), (1306, 330), (1302, 338), (1292, 339)], 13, BZ, 1.6))
    p.append(pb([(1330, 118), (1354, 119), (1363, 145), (1361, 172), (1352, 206), (1348, 240), (1346, 300), (1343, 329), (1332, 335), (1322, 336), (1326, 300), (1327, 262), (1331, 224), (1339, 184), (1343, 146), (1336, 119)], 16.6, BZ, 3.4, (), 2)); return J('Stock', [q for q in p if q])
def build_mag():
    BZ, D, K, A, BR, G = M['brz'], M['bdk'], M['blk'], M['stl2'], M['brs2'], M['gud']; p = []; BD = [(1132, 345), (1224, 360), (1209, 425), (1197, 478), (1192, 502), (1164, 497), (1108, 483)]; q = pb(BD, 12.6, BZ, 2.8)
    W = [(1192, 380), (1208, 376), (1192, 440), (1186, 460), (1178, 464), (1173, 456), (1184, 420)]
    for s in (1, -1): q = cut(q, yprism(tri(mx(W, 12.6)), 7 if s > 0 else -60, 60 if s > 0 else -7, K))
    p.append(tidy(q)); T = tree(p[0]); q = pb([(1103, 480), (1110, 481), (1193, 501), (1194, 507), (1190, 522), (1166, 518), (1122, 501), (1102, 491)], 15, BZ, 2); p.append(q)
    for s in (1, -1):
        for i in range(3): p.append(lathe3(at3(*[c * k for c, k in zip(V3(1187 - i * 3.6 + 1, 387 + i * 15, 9.4), (1, s, 1))]), at3(*[c * k for c, k in zip(V3(1200 - i * 3.6, 388.4 + i * 15, 9.4), (1, s, 1))]), [(0, 0), (0, 3.6), (.7, 3.6), (1, 2.6), (1, 0)], BR, 18))
        for i in range(6): p.append(one([(x, s * y, z) for x, y, z in (V3(1177 - i * .8, 436 + i * 4.4, 7.4), V3(1187 - i * 1.6, 433 + i * 4.4, 7.4))], .7, A, 6))
        p.append(txs('TEA', (1170, 470), (1180, 471), 12.8, s, M['whd'], 0.1, 1)) if 0 else None
    for j in range(4):
        v = 392 + j * 27; u = 1127 - j * 6.6; p += ps([(u, v), (u + 30, v + 7), (u + 52, v + 3), (u + 56, v + 9), (u + 44, v + 17), (u + 30, v + 15), (u - 2, v + 8)] if j in (0, 3) else [(u, v), (u + 28, v + 8), (u + 50, v + 20), (u + 32, v + 18), (u - 2, v + 8)], 4, 14.2, BZ, 1.1)
    p += ps([(1158, 372), (1168, 374), (1160, 420), (1158, 460), (1146, 484), (1138, 482), (1150, 456), (1152, 420)], 8, 13.8, BZ, .9); ln(p, T, [(1186, 380), (1168, 452), (1152, 490)], K, .9); p += ps([(1163, 478), (1172, 473), (1181, 475), (1180, 496), (1160, 491)], 8, 13.6, BZ, .8)
    for s in (1, -1): p += [disc(u, v, 14.4, 2, .5, s, K, 6) for u, v in ((1140, 426), (1133, 454))]
    return J('Mag', [q for q in p if q])
def build_trigger():
    D, A, K = M['brz'], M['stl2'], M['blk']; L = [(928, 354), (933, 370), (928, 382), (920, 390), (922, 394), (931, 394), (938, 385), (942, 368), (941, 350)]; p = [pb(L, 5, D, 1.4), pb([(934, 346), (958, 342), (958, 352), (944, 356), (936, 362)], 5.4, D, 1)]; return J('Trigger', [q for q in p if q])
def build_optic():                                                                          # square hood optic, open front to back, thin glass and hologram
    B, G, K, A, C, GL, D = M['blu'], M['gud'], M['blk'], M['stl2'], M['cya'], M['lens'], M['bdk']; p = []; zc = 96.0; x0, x1 = -523, -575
    R_ = lambda w, h, c: [(w, -h + c), (w - c * .3, -h + c * .3), (w - c, -h), (-w + c, -h), (-w + c * .3, -h + c * .3), (-w, -h + c), (-w, h - c), (-w + c * .3, h - c * .3), (-w + c, h), (w - c, h), (w - c * .3, h - c * .3), (w, h - c)]; Z = lambda q: [(y, z + zc) for y, z in q]
    o = xl(Z(R_(15.4, 14.4, 5)), [(x0 + 1, .96, .96, zc), (x0, 1, 1, zc), (x0 - 16, 1, 1, zc)], G); o = cut(o, xprism(Z(R_(12.6, 11.6, 4)), 0, -900, K)); p.append(bevel(tidy(o), .6, 1, 30)); o = xl(Z(R_(14.8, 13.8, 4.6)), [(x0 - 17.6, 1, 1, zc), (x1 + 1, 1, 1, zc), (x1, .95, .95, zc)], A); o = cut(o, xprism(Z(R_(12.6, 11.6, 4)), 0, -900, K)); p.append(bevel(tidy(o), .6, 1, 30)); T = tree(p[-1]); o = xprism(Z(R_(14.4, 13.4, 4.4)), x0 - 15, x0 - 19, K); p.append(cut(o, xprism(Z(R_(12.6, 11.6, 4)), 0, -900, K)))
    p.append(xprism([(-10.4, 78), (10.4, 78), (10.4, 83), (-10.4, 83)], x0 - 4, x1 + 2, D)); q = hull([(-526, 5, 109.6), (-526, 4, 117.4), (-548, 4, 117.4), (-564, 6, 109.6)], G); p.append(bevel(q, .5, 1, 24)); GLW.append(xprism([(-1.6, 111.6), (1.6, 111.6), (1.6, 116), (-1.6, 116)], -525.2, -526.4, C)); p.append(xprism([(-3, 110.4), (3, 110.4), (3, 117), (-3, 117)], -525.4, -526.6, K))
    for s in (1, -1):                                                                        # contour-map engraving on the side wall
        for i in range(11):                                                                  # nested chevrons laid straight on the wall, so nothing can cross the window
            for L in ([(998 + i * 1.2, 82 + i * 4.2), (1006 + i * .5, 87 + i * 4.0), (1014, 95 + i * 3.6)], [(1014, 95 + i * 3.6), (1021, 88 + i * 3.6), (1027, 80 + i * 3.8), (1033, 77 + i * 3.4)]):
                L = [q for q in smooth_([(u, v, 0) for u, v in L], 3) if 79 < q[1] < 116 and 997 < q[0] < 1034]
                if len(L) > 1: p.append(one([(x, s * 14.75, z) for x, _, z in (V3(u, v, 14.8) for u, v, _ in L)], .32, M['whs'], 5))
        p += [disc(u, v, 15, 1.6, .6, s, K, 16) for u, v in ((1018, 97), (1012.6, 107.4), (1036, 96.6))]
    xr = x0 - 6; GPN.append(xprism(Z(R_(12.8, 11.8, 4)), xr, xr - .6, GL)); N = 28; cr_ = lambda r, w, gaps=(): [GLW.append(one([(xr + .8, r * math.cos(k * 2 * math.pi / N), zc + r * math.sin(k * 2 * math.pi / N)), (xr + .8, r * math.cos((k + 1) * 2 * math.pi / N), zc + r * math.sin((k + 1) * 2 * math.pi / N))], w, C, 5)) for k in range(N) if k not in gaps]
    cr_(6.6, .34, (0, 27, 13, 14, 7, 6, 20, 21)); cr_(3.2, .2, (3, 10, 17, 24)); GLW.append(lx(0, zc, [(xr + 1, 0), (xr + 1, .55), (xr + .6, .55), (xr + .6, 0)], C, 14))
    for y0, z0, y1, z1 in ((4.6, 0, 10, 0), (-4.6, 0, -10, 0), (0, -4.6, 0, -9.6), (0, 4.6, 0, 8.4), (-2, -9.6, 2, -9.6)): GLW.append(one([(xr + .8, y0, zc + z0), (xr + .8, y1, zc + z1)], .3, C, 5))
    OPX['x'] = xr; OPX['c'] = (0, zc); print('OPTIC', xr, zc); return J('Optic', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('tmx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101100 + i, **k)
    energy('cya', '#8ff0ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('tmx_frs_gls', '#3a98aa', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Hood', build_hood), ('Guard', build_guard), ('Under', build_under), ('Bipod', build_bipod), ('Receiver', build_receiver), ('Side', build_side), ('Frame', build_frame), ('Stock', build_stock), ('Mag', build_mag), ('Trigger', build_trigger), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1022, 432, 0); pr('TRIG', 930, 380, 0); pr('FORE', 560, 478, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'TEAMAKER', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(945, 350, 0)), 'Mag': at3(*V3(1160, 370, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
