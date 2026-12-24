# WHACK EM holo carbine (game id wke, build id wkx). Traced through its solved photo camera, on Rare Grade/WHACK EM.jpg. Maker words and marks are our own.
# Moving: Mag, Trigger. Glow: GlowCyan (light strips, coolant, hologram); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'wkx_vp.py'\""))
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

SZ = 73.0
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
SZ = 73.0
def q2(u, v, y): a = V3(u, v, y); return (a[0], a[2])
def pbm(L, w, m, b=1.4, H=(), segs=1, ang=24):                                             # side profile already in mm, half width w, with holes
    o = yprism(tri(L), -w, w, m)
    for h in H: o = cut(o, yprism(tri(h), -90, 90, m))
    return bevel(tidy(o), b, segs, ang)
def both(L, y0, y1, m, b=.8): return [bevel(prof_(L, s * y0, s * y1, m), b, 1, 24) for s in (1, -1)]
HX_ = lambda r, c=.4142: [(r, -r * c), (r, r * c), (r * c, r), (-r * c, r), (-r, r * c), (-r, -r * c), (-r * c, -r), (r * c, -r)]
SLOTS = [rcq([(402, 288.4), (468, 284.4), (468, 308.6), (402, 313)], 11, 5), rcq([(482, 285), (545, 280.4), (545, 304), (482, 308.8)], 11, 5)]
WIN = rcq([(582, 249), (697, 244), (704, 262), (704, 294), (691, 316), (672, 331), (349, 350.4), (355, 327), (552, 313.6)], 7, 3)
def hgst(e=0):                                                                              # hand guard sections: round shoulders, flat flank, seam, tucked belly
    o = []
    for x, zb, zs in ((-138, -40.6, -21), (-150, -40.8, -21), (-277, -40.8, -21.6), (-290, -41.4, -22), (-303, -44.4, -24), (-318, -50, -29), (-334, -55.6, -34.4), (-350, -59.6, -39), (-362, -60.4, -40.4), (-371, -59.4, -40)):
        o.append((x, [(0, zb - e), (8, zb - e), (15.6 + e * .5, zb + 2.6 - e), (21 + e, zb + 9), (24 + e, zs), (24 + e, 27), (22.6 + e, 34), (18.4 + e * .7, 40.6 + e * .7), (12, 44.4 + e), (5, 45.8 + e), (0, 45.8 + e)]))
    return o
CAV = [(18.6, -30), (18.6, 30), (12, 39), (-12, 39), (-18.6, 30), (-18.6, -30), (-11, -36), (11, -36)]
FRL = [(-176.5, 60), (-176.5, 38.4), (-174, 32), (-148.6, 3.4), (-147, -8.5), (-144, -60)]           # slanted front line of the blue shell
def build_brake():                                                                          # octagonal slotted compensator: open mouth, two windows, cross-cut sleeve, tapered tail
    G, D, K, A, H = M['wgm'], M['gyk'], M['blk'], M['stl2'], M['wgh']; p = []
    o = xprism(HX_(14.4), 4.6, -36.4, G); o = cut(o, xprism(HX_(10.6), 20, -30, M['wgd'])); o = cut(o, xprism(HX_(5), 20, -60, K))
    for s in (1, -1): o = cut(o, prof_([(12, -8), (12, 8), (.4, 8), (-3, 4), (-3, -4), (.4, -8)], s * 5, s * 30, M['wgd'])); o = cut(o, prof_([(-7, -4.4), (-7, 4.4), (-11, 8.8), (-24.6, 9), (-32.4, 3.8), (-32.4, -3.8), (-26, -9), (-11, -8.8)], s * 5, s * 30, M['wgd']))
    for z in (1, -1): o = cut(o, zpr([(12, -4), (12, 4), (0, 4), (-2.4, 1.6), (-2.4, -1.6), (0, -4)], min(z * 5, z * 30), max(z * 5, z * 30), M['wgd'])); o = cut(o, zpr([(-9, -4.4), (-9, 4.4), (-25, 4.4), (-25, -4.4)], min(z * 5, z * 30), max(z * 5, z * 30), M['wgd']))
    p.append(bevel(tidy(o), .9, 1, 24)); o = xprism(HX_(14.8), -35.6, -49.4, G); o = cut(o, xprism(HX_(9.4), -38, -47, M['wgd']))
    for s in (1, -1): o = cut(o, prof_([(-34.6, 9.4), (-42.6, 9.4), (-47.4, 3), (-47.4, -7), (-43, -9.4), (-34.6, -9.4), (-39, -2), (-39, 2)], s * 5, s * 30, M['wgd']))
    p.append(bevel(tidy(o), .8, 1, 24))
    p.append(lx(0, 0, [(-46, 0), (-46, 12.6), (-82, 12.6), (-82, 0)], K, 40)); o = xprism(HX_(17), -49.2, -79.4, G)
    X_ = [(-46, 11.4), (-59, 3), (-67.4, 3), (-82, 12.6), (-82, 6), (-72.4, 0), (-82, -6), (-82, -12.6), (-67.4, -3), (-59, -3), (-46, -11.4), (-46, -4.8), (-53, 0), (-46, 4.8)]
    for a in range(4):
        q = prof_(X_, 11.4, 40, K); q.rotation_euler[0] = a * math.pi / 2; bpy.context.view_layer.update(); o = cut(o, q)
    p.append(bevel(tidy(o), .8, 1, 24)); p.append(xprism(HX_(13.2), -50, -80, M['wgd'])); [p.append(bevel(xprism([(-5.6, z * 16.4), (5.6, z * 16.4), (4.6, z * 18), (-4.6, z * 18)][::int(z)], -50, -76.4, H), .5, 1, 24)) for z in (1, -1)]
    p.append(lx(0, 0, [(-76, 0), (-76, 14.6), (-80, 15.4), (-86, 15), (-88.4, 13.6), (-94.4, 12.9), (-96, 11.8), (-96, 0)], G, 64)); [p.append(axl((-86, 0, 0), (0, math.cos(a), math.sin(a)), [(13.4, 3), (14.95, 3), (15.05, 2.4)], M['wgd'], 6)) for a in [k * math.pi / 2 for k in range(4)]]
    for x in (-30, -33): p.append(lx(0, 0, [(x, 13), (x, 14.9), (x - 1.2, 14.9), (x - 1.2, 13)], H, 8)) if 0 else None
    return J('Brake', [q for q in p if q])
def build_barrel():                                                                         # barrel, sleeve, fluted gas tube with its gas block, thin rod, bayonet hook
    G, D, K, A, H = M['wgm'], M['gyk'], M['blk'], M['wgb'], M['wgh']; p = []
    p.append(lx(0, 0, [(-90, 5), (-90, 9.2), (-124, 9.2), (-126, 11.4), (-300, 11.4), (-300, 0), (-90, 0)], A, 64)); p.append(lx(0, 0, [(-124.6, 9), (-124.6, 12.2), (-128, 12.2), (-128.6, 11.4), (-190, 11.6), (-190, 9)], G, 64)); p.append(tube_path([(-78, 0, 14.8), (-126, 0, 15.1)], 1.1, G, 12) if 0 else lx(0, 15, [(-78, 0), (-78, 1.15), (-132, 1.15), (-132, 0)], H, 14))
    o = lx(0, 34.4, [(-133.4, 0), (-133.4, 5.6), (-135.6, 7.4), (-190, 7.4), (-190, 0)], G, 40); [None for _ in ()]
    for a in (0, math.pi): o = cut(o, axl((-120, 8.6 * math.cos(a), 34.4), (-1, 0, 0), [(0, 3.4), (26, 3.4), (30, 0)], G, 20))
    p.append(bevel(tidy(o), .4, 1, 28)); p.append(bevel(ploft([(-128, [(3, 9), (6.4, 10), (6.4, 20), (4, 23)]), (-137, [(3, 9), (9, 10), (9, 25), (6, 29)]), (-150, [(3, 9), (12, 10), (12, 26), (7, 30.4)]), (-186, [(3, 9), (12, 10), (12, 26), (7, 30.4)])], G, 0), .8, 1, 24))
    for s in (1, -1): p.append(bevel(prof_([(-121, 13.4), (-134.6, 29.4), (-139, 31), (-141, 28.6), (-126.6, 12.6)], s * 5, s * 8.6, H), .6, 1, 24)); p.append(bevel(hull3([(-139, s * 9, 12), (-152, s * 16, 10), (-172, s * 16.6, 14), (-172, s * 16.6, 27), (-150, s * 9, 28), (-139, s * 4, 14), (-172, s * 4, 14), (-172, s * 4, 27)], G), .7, 1, 24))
    p.append(pb([(274, 366), (276, 356), (281, 350), (292, 349), (296, 362), (300, 372), (292, 372), (286, 367), (285, 375), (279, 373)], 3.4, G, .9)); p.append(lx(0, -11, [(-121, 0), (-121, 5), (-170, 6), (-170, 0)], D, 24)); return J('Barrel', [q for q in p if q])
def build_hand():                                                                           # hollow hand guard: slanted collar, through slots, sunk cell window, racing stripes, bellied rear
    B, BL, B2, G, D, K, W_, H = M['wbl'], M['wbh'], M['wb2'], M['wgm'], M['gyk'], M['blk'], M['whp'], M['wgh']; p = []
    body = ploft(hgst(), B, 0); body = cut(body, prof_(FRL + [(-460, -90), (-460, 60)], -60, 60, B), op='INTERSECT'); body = cut(body, xprism(CAV, -100, -262, K))
    for q in SLOTS: body = cut(body, yc_(q, 24, K))
    body = bcut(body, WIN, 24, 20.6, D); body = bcut(body, rcq([(586, 251.6), (694, 247), (700, 262), (700, 290), (693, 303), (556, 311)], 5, 3), 24, 2, D); p.append(bevel(tidy(body), .7, 1, 30)); T = tree(p[-1])
    # wrap-round paint
    for P_ in ([(490, 232), (506, 232), (506.4, 243), (503, 259), (476.4, 318.6), (464.4, 319.6), (491, 259), (495, 244)], [(513, 232), (558, 232), (560.6, 245), (556, 262), (531.4, 314.6), (484, 318), (509, 264), (514.4, 246)], [(451, 344.4), (462, 343.8), (441.4, 379), (431.6, 380)], [(471, 343.2), (519.6, 340.4), (498, 373.4), (451, 379)]):
        o = cut(ploft(hgst(.14), W_, 0), prof_(tri(mx(P_, 24)) if 0 else mx(P_, 24), -60, 60, W_), op='INTERSECT'); o = cut(o, xprism([(23.4, -40), (23.4, 26.6), (21.6, 33.6), (17.6, 39.8), (11.6, 43.6), (-11.6, 43.6), (-17.6, 39.8), (-21.6, 33.6), (-23.4, 26.6), (-23.4, -40)], -100, -500, W_))
        for q in SLOTS: o = cut(o, yc_(q, 24, W_))
        p.append(tidy(o))
    # collar
    CO = [(25.4, -20), (25.4, 28), (23.8, 35.4), (19, 42.4), (12.4, 45.6), (5, 46.6), (-5, 46.6), (-12.4, 45.6), (-19, 42.4), (-23.8, 35.4), (-25.4, 28), (-25.4, -20), (-22.4, -32), (-16.4, -40.4), (-8, -43.4), (8, -43.4), (16.4, -40.4), (22.4, -32)]
    o = xprism(CO, -100, -200, G); o = cut(o, prof_([(-159.4, 70), (-159.4, 38.4), (-156.6, 31.4), (-135.4, 1), (-133.6, -8.5), (-132, -70), (-143.8, -70), (-146.6, -8.5), (-148.2, 3.4), (-173.6, 32), (-176, 38.4), (-176, 70)], -60, 60, G), op='INTERSECT')
    CI = [(18.6, -20), (18.6, 30), (12, 39.6), (-12, 39.6), (-18.6, 30), (-18.6, -20), (-15, -30), (-8, -35.4), (8, -35.4), (15, -30)]; o = cut(o, xprism(CI, -90, -210, M['wb3'])); p.append(bevel(tidy(o), 2.0, 2, 28))
    # seams, underside pads, arrows
    ln(p, T, [(351, 374), (560, 357.6), (590, 356), (604, 358), (640, 371), (672, 383), (692, 386), (703, 385)], K, 1.3); ln(p, T, [(351, 350.8), (480, 343.4), (672, 331.6), (688, 322), (700, 304), (704.6, 290)], BL, 1.0); ln(p, T, [(355, 326), (552, 312.6)], K, .7)
    for u, v in ((382, 388), (446, 384), (506, 379.4), (556, 375)): p += [drape(q, bvh(p[0]), s, .1) for s in (1, -1) for q in [yprism(tri(mx([(u - 8, v), (u + 8, v - 1), (u + 7, v + .7), (u - 9, v + 1.7)], 22)), s * 21 if s > 0 else -22, s * 22 if s > 0 else -21, W_)]]
    for x in (-166, -199, -232, -262): p.append(bevel(ploft([(x, [(4, -42.2), (9, -42.2), (16.4, -39.2), (20.6, -32.4)]), (x - 14, [(4, -42.2), (9, -42.2), (16.4, -39.2), (20.6, -32.4)])], G, 0), .5, 1, 24))
    p += [txs('+', (354, 361), (362, 360.4), 24.05, s, W_, 7, 1) for s in (1, -1)]
    # rear shelf under the tube
    sh = lambda x, zb, zs: (x, [(0, zb), (8, zb), (15.6, zb + 2.6), (21, zb + 9), (24, zs), (24, -10), (15, 5), (0, 5)]); o = ploft([sh(-367, -60, -40.4), sh(-371, -59.4, -40), sh(-380, -56, -37), sh(-392, -51.6, -33), sh(-410, -48.6, -30), (-421, [(0, -47), (9, -46.6), (16, -43), (21, -36), (23, -27), (23, -12), (14.6, -1), (0, -1)]), (-430.6, [(0, -44), (9, -43.4), (15, -41), (19.6, -36), (21.4, -28), (21.4, -16), (14, -9), (0, -9)])], B, 0); p.append(bevel(tidy(o), 1.0, 2, 26)); T2 = tree(p[-1])
    ln(p, T2, [(706, 384.6), (724, 375), (768, 350.6)], K, 1.2); p += [txs('MALLET', (718, 341.6), (765, 337.6), 24.1, s, W_, 9.6, 1) for s in (1, -1)] + [txs('WORKS', (718.6, 351.2), (763, 347.4), 24.1, s, W_, 9.6, 1) for s in (1, -1)]
    for P_ in ([(688, 334), (699, 341), (699, 346), (690, 340.6)], [(691, 343), (699, 349), (699, 353), (693, 348.4)], [(714.6, 332.4), (703, 340.8), (703, 345.6), (712.6, 339)], [(711.6, 341.4), (703, 348.6), (703, 352.6), (709.6, 347)], [(699.4, 354), (703, 353.8), (703, 361), (699.6, 361.2)]): p += [drape(q, bvh(p[0]), s, .1) for s in (1, -1) for q in [yprism(tri(mx(P_, 24)), 23.4 if s > 0 else -24.2, 24.2 if s > 0 else -23.4, W_)]]
    return J('Handguard', [q for q in p if q])
def build_cells():                                                                          # sunk side panel: glass energy drums between collars, dashed light strip
    D, K, G, H, C, W_ = M['gyk'], M['blk'], M['wgm'], M['wgh'], M['cya'], M['whd']; p = []; X = lambda u, v=280, y=20: V3(u, v, y)[0]; zc = 21.0
    def dr(a, b, r, m, n=0): w = r + .4; p.append(bevel(xprism([(w, zc - 24), (w, zc + 5), (w - 2, zc + 11), (w - 7, zc + 15.6), (w - 13, zc + 17), (-w + 13, zc + 17), (-w + 7, zc + 15.6), (-w + 2, zc + 11), (-w, zc + 5), (-w, zc - 24)], X(a), X(b), m), .5, 1, 24))
    for a, b in ((591.6, 610), (612, 631), (651.4, 669.4), (671, 690)): dr(a, b, 19.4, M['cel']); [GLW.append(prof_([(X(a) - 1, V3(a, 299, 20)[2]), (X(b) + 1, V3(b, 298, 20)[2]), (X(b) + 1, V3(b, 303.6, 20)[2]), (X(a) - 1, V3(a, 304.4, 20)[2])], s * 19, s * 20.1, C)) for s in (1, -1)]; [p.append(prof_([(X(a) - .8, V3(a, v0, 20)[2]), (X(b) + .8, V3(b, v0 - 1.2, 20)[2]), (X(b) + .8, V3(b, v1 - 1.2, 20)[2]), (X(a) - .8, V3(a, v1, 20)[2])], s * 19, s * (19.86 + k * .02), m)) for s in (1, -1) for k, (v0, v1, m) in enumerate(((262, 268, M['ce2']), (278, 288, M['ce3']), (292, 298, M['ce3'])))]; p += [txs('CELL 07', (a + 1.6, 283.6), (b - 1.4, 282.4), 19.95, s, M['whd'], 5, 1) for s in (1, -1)]
    for a, b, r in ((585, 591.4, 19.9), (610, 612, 18.8), (631.2, 633, 18.4), (633.4, 650, 19.9), (669.4, 671, 18.8), (690.2, 699, 19.8)): dr(a, b, r, G if r > 19.4 else K)
    p += ps([(556, 310), (584, 253), (590, 252.6), (590, 308)], 12, 20.4, G, .6) + ps([(556, 311.4), (694, 303.6), (690, 311), (672, 316), (552, 322)], 10, 20.9, D, .5)
    T_ = 21.6
    for u, v, r in ((579, 294, 3.6),): p += [dsc(u, v, 20.4, r_, h, s, m, k) for r_, h, m, k in ((r, .3, K, 24), (r * .8, .6, H, 24), (r * .4, .8, K, 6)) for s in (1, -1)]
    cv = lambda u: 336 - (u - 361) * .0696
    for a, b in ((361, 403.4), (414.6, 457), (468, 508), (520, 557), (570, 607.4), (618, 654), (665, 677)):
        o = rcq([(a - 2.4, cv(a) - 6), (b + 2.4, cv(b) - 6), (b + 2.4, cv(b) + 6), (a - 2.4, cv(a) + 6)], 3, 2); p += ps(o, 19, 20.9, K, .2); GLW.extend(ps(rcq([(a, cv(a) - 3.9), (b, cv(b) - 3.9), (b, cv(b) + 3.9), (a, cv(a) + 3.9)], 2, 2), 19.6, 21.6, C, .4))
        if b < 660: p += ps([(b + 3, cv(b) - 1.4), (b + 9, cv(b + 9) - 1.4), (b + 9, cv(b + 9) + 1.4), (b + 3, cv(b) + 1.4)], 19, 20.85, M['wgd'], .1)
    return J('Cells', [q for q in p if q])
def build_receiver():                                                                       # blue upper tube and rear housing with side panel, status strip, charging slider
    B, BL, B2, G, D, K, W_, H, C = M['wbl'], M['wbh'], M['wb2'], M['wgm'], M['gyk'], M['blk'], M['whp'], M['wgh'], M['cya']; p = []
    tb = lambda e=0: [(0, 24.4 + e), (10, 24.4 + e), (14 - e, 28), (14 - e, 33), (12 - e, 38), (7, 41 - e), (0, 41.8 - e)]
    p.append(bevel(ploft([(-398.4, tb()), (-470, tb())], B, 0), .8, 2, 26)); p.append(bevel(ploft([(-366, tb(.5)), (-398.2, tb(.5))], M['wgs'], 0), .7, 2, 26))
    SC = [(0, 6), (22.4, 6), (23, 8), (23, 25), (20, 29), (15.4, 30.8), (14.6, 34), (12.6, 39), (7, 42.8), (0, 43.6)]; o = ploft([(-557, SC), (-690, SC)], B, 0); o = cut(o, prof_([(-540, 0), (-540, 60), (-618, 60), (-627, 43.6), (-638, 41), (-649, 35.4), (-662, 26.4), (-674, 17.6), (-690, 17), (-690, 0)], -60, 60, B), op='INTERSECT'); p.append(bevel(tidy(o), .9, 2, 26)); T = tree(p[-1])
    RB = [(980, 266), (1100, 262), (1110, 268), (1112, 294), (1106, 302), (1092, 335), (1084, 333), (1070, 328.6), (1058, 323), (980, 325)]; p.append(pb(RB, 22.8, B, 1.2)); T1 = tree(p[-1])
    G1 = rcq([(976, 298.4), (1070, 290.6), (1097, 288), (1095, 310), (1086, 325), (1078, 329.4), (1068, 323), (1058, 320.6), (980, 325)], 4, 3); p += ps(G1, 20, 24.0, G, .7); T3 = tree(p[-2]); ln(p, T3, [(1066, 291.4), (1074, 292), (1074, 316), (1066, 322)], K, .8); ln(p, T3, [(978, 299.6), (1066, 292)], H, .8); ln(p, T3, [(979, 300), (986, 306), (987, 316), (979, 323)], K, .7)
    SL = rcq([(993, 307), (1069, 302), (1069, 308.4), (993, 314.6)], 3, 3); p += ps(SL, 22, 24.2, K, .2); GLW.extend(ps(rcq([(994.4, 308), (1063, 303.2), (1063, 308), (994.4, 313.4)], 2.4, 3), 22.4, 24.7, C, .4)); p += [txs('KEEP HAMMERING IT', (1000, 303.4), (1058, 299.4), 24.1, s, W_, 3.8, 1) for s in (1, -1)] + [txs('NO REFUNDS ON TEETH', (1001, 317.6), (1053, 314), 24.1, s, W_, 3.6, 1) for s in (1, -1)]
    p += [txs('MW-77 WHACK LINE', (982, 281.6), (1017, 279), 23.1, s, W_, 4.4, 1) for s in (1, -1)] + [txs('BOLT COLD', (982, 288), (1005, 286.4), 23.1, s, W_, 4.4, 1) for s in (1, -1)]
    CT = [(1027, 271), (1084, 268), (1084, 283), (1068, 288), (1027, 280)]; p += ps(CT, 21, 23.2, K, .3); [p.extend(ps([(1069 + i * 0, 272 + i * 2.6), (1079, 271.4 + i * 2.6), (1079, 272.6 + i * 2.6), (1069, 273.2 + i * 2.6)], 22, 23.7, H, .1)) for i in range(4)]
    for s in (1, -1): p.append(bevel(hull3([(x, s * y, z) for x, y, z in [V3(*q) for q in ((1027, 276, 24.4), (1040, 271.6, 27.4), (1052, 269, 29), (1064, 269, 29), (1068, 273, 28), (1068, 285, 28), (1062, 288, 29), (1040, 286, 28), (1028, 281, 25))] + [(V3(1030, 278, 22)[0], 21, V3(1030, 278, 22)[2]), (V3(1066, 278, 22)[0], 21, V3(1066, 278, 22)[2])]], G), .9, 2, 26)); [p.append(bevel(prof_([(V3(u, 270, 29)[0], V3(u, 270, 29)[2] + 1), (V3(u, 270, 29)[0] - 1.1, V3(u, 270, 29)[2] + 1), (V3(u, 286, 29)[0] - 1.1, V3(u, 286, 29)[2]), (V3(u, 286, 29)[0], V3(u, 286, 29)[2])], s * 28, s * 29.6, D), .3, 1, 24)) for u in (1058, 1061.4, 1064.8)]
    ln(p, T, [(1022, 226), (1036, 232), (1041, 240), (1044, 252), (1050, 268)], K, 1.6); ln(p, T1, [(1101, 265), (1102, 287)], B2, .7); return J('Receiver', [q for q in p if q])
def build_clamp():                                                                          # grey saddle strap over the receiver: legs, open window, cooling fins, slotted rail
    G, D, K, H = M['wgm'], M['gyk'], M['blk'], M['wgh']; p = []
    W1 = [(822, 243), (962, 236), (967, 258), (978, 290), (977, 321), (972, 324.6), (845, 334.4), (837, 330), (836.4, 280), (828, 258)]; WN = rcq([(845, 263.4), (955, 257.6), (962, 270), (967, 296.6), (854, 301.4), (852, 282)], 5, 4); o = join('strap', [bevel(tidy(cut(yprism(tri(mx(W1, 26)), min(s * 21.8, s * 26), max(s * 21.8, s * 26), G), prof_(mx(WN, 26), s * 10, s * 60, G))), 1.2, 1, 24) for s in (1, -1)]); p.append(o); T = tree(p[-1])
    ST_ = [(0, 32), (26, 32), (26, 36.4), (22.4, 41), (15, 46.4), (10, 49.6), (0, 49.6)]; o = ploft([(-440, ST_), (-566, ST_)], G, 0); o = cut(o, prof_([(-448, 60), (-448, 46), (-454, 34), (-454, 30), (-556, 30), (-557, 36), (-562, 46), (-566, 60)], -60, 60, G), op='INTERSECT'); p.append(bevel(tidy(o), .9, 1, 24)); T2 = tree(p[-1])
    for i in range(4): p += ps([(858, 306.6 + i * 6.7), (974, 300.8 + i * 6.7 - .8), (974, 302.8 + i * 6.7 - .8), (858, 308.8 + i * 6.7)], 25, 26.15, K, 0); p += ps([(858, 308.8 + i * 6.7), (974, 302.8 + i * 6.7 - .8), (974, 305.6 + i * 6.7 - .8), (858, 311.8 + i * 6.7)], 25, 26.9, H if i else G, .3)
    B_ = bvh(p[1]); ln(p, T, [(824, 247), (880, 244.4)], K, .8)
    for s in (1, -1):
        for a, b in (((825, 246.8), (882, 244.2)), ((882, 244.2), (886, 237.6)), ((886, 237.6), (909, 236.4)), ((909, 236.4), (916, 242.6)), ((916, 242.6), (965, 241))):
            for w, m, dv in ((.9, K, 0), (.7, H, 1.6)):
                q = one([(V3(*a, 26)[0], s * 26, V3(a[0], a[1] + dv, 26)[2]), (V3(*b, 26)[0], s * 26, V3(b[0], b[1] + dv, 26)[2])], w * .55, m, 6); p.append(q)
    # rail
    p.append(bevel(ploft([(-449, [(0, 44), (8, 46), (8, 48.6), (11, 50.4), (11, 53), (9.4, 54.2), (0, 54.2)]), (-572, [(0, 44), (8, 46), (8, 48.6), (11, 50.4), (11, 53), (9.4, 54.2), (0, 54.2)])], G, 0), .6, 1, 24)); [p.append(bevel(zpr([(x, -8), (x, 8), (x - 5, 8), (x - 5, -8)], 53, 54.4, K), .3, 1, 24)) for x in (-460, -476, -546, -559)]; p.append(bevel(xprism([(-7, 40), (7, 40), (7, 50), (-7, 50)], -447, -453, D), 1, 1, 24)); return J('Clamp', [q for q in p if q])
def build_action():                                                                         # trunnion, coolant core, bolt body and blue bolt cap behind the strap, lower housing and guard
    G, D, K, H, B, BL, C, W_ = M['wgm'], M['gyk'], M['blk'], M['wgh'], M['wbl'], M['wbh'], M['cya'], M['whd']; p = []; zc = q2(820, 282, 14)[1]; X = lambda u, y=14: V3(u, 282, y)[0]
    p.append(lx(0, 0, [(-366, 0), (-366, 13.4), (-398, 13.8), (-412, 13.4), (-420, 10), (-440, 10), (-440, 0)], G, 56)); p.append(lx(0, 0, [(-384, 13), (-384, 14.3), (-385.4, 14.3), (-385.4, 13)], K, 56))
    p.append(pb([(746, 262), (806, 258), (806, 275), (750, 278)], 9, D, 1.0)); p.append(pb([(774, 260), (806, 257.6), (806, 275), (775, 275.6)], 17, G, .8)); p += [txs('BONK CORE', (778, 268), (803, 266), 17.1, s, W_, 4.6, 1) for s in (1, -1)]
    p.append(pb([(778, 275), (788, 275), (796, 288), (796, 312), (780, 312), (779, 298)], 15, D, 1.2)); [p.append(axl((X(797), s * 6, zc), (-1, 0, 0), [(0, 9), (1.6, 11), (9, 11), (9, 0)], G, 40)) for s in (1, -1)]
    p.append(pb([(781, 308), (797, 308), (797, 340), (788, 340), (783, 334)], 21, G, 1.2)); p.append(pb([(796, 303), (836, 299), (838, 346), (824, 358), (806, 362), (796, 360)], 21.4, G, 1.4)); p.append(pb([(790, 356), (812, 350), (804, 374), (800, 379), (788, 379)], 12, G, 1.4))
    p.append(lx(9, zc, [(X(790), 0), (X(790), 9.6), (X(885), 9.6), (X(885), 0)], M['wgl'], 40)); p.append(lx(-9, zc, [(X(790), 0), (X(790), 9.6), (X(885), 9.6), (X(885), 0)], M['wgl'], 40)); GLW.extend([lx(s * 9, zc, [(X(807), 8), (X(807), 10.1), (X(870), 10.1), (X(870), 8)], C, 40) for s in (1, -1)])
    for a, b, r, m in ((838, 846, 10.9, K), (869, 873, 11.4, M['wgd']), (873, 881, 10.6, M['wgl']), (881, 884, 11.6, M['wgd'])): p += [lx(s * 9, zc, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], m, 40) for s in (1, -1)]
    p.append(pb([(882, 272), (920, 269.6), (920, 293), (882, 296)], 20, G, 1.4)); p.append(pb([(838, 296), (964, 290), (964, 306), (838, 306)], 19, D, .8)); p.append(pb([(838, 258), (964, 252), (964, 262), (838, 268)], 16, K, .6))
    o = pb(rcq([(914, 263.6), (957, 261), (966, 270), (966, 292), (958, 298), (938, 297.6), (925, 288), (921, 274)], 7, 5), 21.6, B, 3.2, (), 3); p.append(o)
    p.append(xprism([(-10, -34), (10, -34), (10, 26), (-10, 26)], -500, -650, D)); p.append(xprism([(-18, -34), (18, -34), (18, -6), (-18, -6)], -470, -650, D))
    # lower housing, guard
    p.append(pb([(944, 331), (1032, 322), (1034, 338), (1015, 352), (972, 356), (956, 358), (944, 360)], 17, G, 1.2)); T = tree(p[-1]); ln(p, T, [(956, 338), (1026, 333)], K, 1.1); ln(p, T, [(957, 348), (1005, 344.6)], K, 1.4); ln(p, T, [(957, 339.6), (1026, 334.6)], H, .7)
    p.append(pb([(944, 334), (956, 333), (956, 356), (970, 356), (972, 360), (972, 396), (966, 401), (944, 402)], 20.4, G, 1.2)); p.append(pb([(944, 398), (961, 398), (959, 412), (954, 417), (944, 417)], 12, G, 1)); p.append(pb([(1036, 337), (1086, 332), (1091, 337), (1091, 345), (1085, 349), (1038, 356)], 22.4, G, 1.4)); T4 = tree(p[-1]); ln(p, T4, [(1038, 339), (1084, 334.4)], H, .9); p += ps(rcq([(1054, 336), (1070, 334.6), (1068, 341), (1062, 343), (1056, 342)], 2, 2), 21, 22.8, H, .3)
    TG = rcq([(956, 407.6), (956, 402.4), (990, 399), (1005, 391), (1013.6, 377), (1013.6, 362), (1004, 349), (1018, 349), (1021.6, 362), (1020.6, 380), (1013.4, 394), (1000, 403.4), (976, 407.4)], 4, 3); p.append(pb(TG, 6.2, G, 1.3, (), 2)); p.append(pb([(1028, 326), (1062, 321), (1062, 336), (1030, 338)], 15, B, .6)); return J('Action', [q for q in p if q])
def build_well():                                                                           # blue magazine well: chamfered nose, flared skirt, grey side plate, long release lever
    B, BL, B2, G, D, K, W_, H = M['wbl'], M['wbh'], M['wb2'], M['wgm'], M['gyk'], M['blk'], M['whp'], M['wgh']; p = []
    zt, zb = -20, -72; L = [(-441, 15, -46), (-441, 15, zb - 14), (-441, 17, zb), (-448, 23.6, -46), (-446, 23.6, zb), (-463, 23.6, -19), (-458, 16, -22)] + [(-548, 23.6, -23), (-549, 23.6, zb - 8)]; p.append(bevel(hull(L, B), .9, 2, 26)); T = tree(p[-1])
    L2 = [(-440, 17.6, -72), (-434.6, 19, -94.4), (-446, 25.6, -73), (-441.6, 26, -95), (-549, 25.6, -74), (-551, 26, -107.4), (-551, 18, -107.4), (-434.6, 15, -94.4)]; p.append(bevel(hull(L2, B), 1.0, 2, 26)); T2 = tree(p[-1]); BV = bvh(p[-1])
    SP = rcq([(837, 337.4), (941, 330.6), (941, 374.6), (906, 377), (897, 386), (906, 397), (938, 395), (938, 410), (930, 415.6), (846, 411.4), (838, 404)], 4, 3); p += ps(SP, 22, 24.5, G, .7); T3 = tree(p[-2]); ln(p, T, SP + SP[:1], K, 1.8); ln(p, T3, [(841, 339.6), (938, 333)], H, .7)
    LV = rcq([(899, 380), (912, 376.6), (967, 372.4), (967, 388), (905, 395), (899, 389)], 4, 3); p += ps(rcq([(893, 378), (908, 372), (940, 370), (940, 398), (906, 400), (895, 392)], 4, 3), 23, 24.7, K, .4) + ps(LV, 22, 26.8, G, .9); TL = tree(p[-2]); ln(p, TL, [(930, 387), (936, 378), (963, 375.6), (963, 386.4), (930, 390)], K, .8); ln(p, TL, [(902, 392.6), (964, 386.6)], H, .7)
    p += [txs(t, (843, v), (843 + w, v - w * .072), 24.6, s, W_, h, 1) for t, v, w, h in (('ONE MORE WHACK', 345, 54, 6.0), ('FULL FACE, NO MERCY', 352, 45, 4.8), ('5.56 MALLET', 358, 30, 4.6)) for s in (1, -1)]
    for P_ in ([(862, 418.4), (872.4, 418.8), (854.6, 457), (846, 456.6)], [(880, 419), (917.6, 420.4), (900, 458.6), (861.4, 457.4)]): p += [drape(q, BV, s, .1) for s in (1, -1) for q in [yprism(tri(mx(P_, 25.8)), 25 if s > 0 else -26, 26 if s > 0 else -25, W_)]]
    ln(p, T2, [(824, 441), (948, 446)], BL, .8) if 0 else None; ln(p, T, [(941, 334), (944, 340), (944, 372)], B2, 1.6); return J('Magwell', [q for q in p if q])
def build_mag():                                                                            # raked dark magazine with rails, riveted grey boot, tan roller, spare feed lip below
    D, D2, G, K, H = M['wmg'], M['wmh'], M['wgm'], M['blk'], M['wgh']; p = []
    P = [(806, 430), (927, 430), (925, 462), (908, 549), (838, 580), (778, 560), (780, 548)]; p.append(pb(P, 10.6, D, 2.0)); T = tree(p[-1])
    for a, b, w, m in (((812, 458), (789, 550), 1.8, K), ((818, 458), (795, 550), 1.0, D2), ((858, 460), (836, 556), 1.6, K), ((862, 460), (842, 550), .9, D2), ((910, 461), (894, 541), 1.8, K), ((915, 461), (899, 541), .9, D2)): ln(p, T, [a, b], m, w)
    p += ps([(864, 460), (906, 461), (890, 542), (851, 530), (849, 528)], 9, 11.1, D, .4); [p.append(prof_([(q2(797, 459, 0)[0] + 9 + k, -98), (q2(770, 553, 0)[0] + 9 + k, -162), (q2(770, 553, 0)[0] + 5 + k, -162), (q2(797, 459, 0)[0] + 5 + k, -98)], y - 1.6, y + 1.6, D2)) for k in (-8,) for y in (-5.6, 0, 5.6)]
    BT = [(788, 549), (838, 562.4), (849.6, 529), (911.6, 546), (902, 586), (830, 598), (790, 600), (784, 584), (783, 558)]; o = pb(BT, 15.4, G, 1.8, (), 2); o = cut(o, xprism([(-8, -230), (8, -230), (8, -100), (-8, -100)], -380, -431, K)); p.append(tidy(o)); T2 = tree(p[-1])
    p.append(lx(0, 0, [(0, 0), (0, 0), (0, 0)], K, 6)) if 0 else None
    r = yprism([(x, z) for x, z in [(-427.6 + 7 * math.cos(k * math.pi / 12), -171 + 9 * math.sin(k * math.pi / 12)) for k in range(24)]], -8.6, 8.6, M['tan']); p.append(r); [p.append(bevel(prof_([(-416.6 + 0, -160), (-415, -178), (-419, -186), (-428, -188), (-440, -188), (-440, -152), (-424, -150)], s * 8, s * 14.8, G), 2.4, 2, 28)) for s in (1, -1)]; [p.append(axl((-425, s * 7.6, -170), (0, s, 0), [(0, 8), (1.6, 8), (1.6, 0)], H, 28)) for s in (1, -1)]
    ln(p, T2, [(792, 551.6), (838, 564), (850.6, 531.4), (909, 547.6)], H, 1.0); ln(p, T2, [(838, 566), (836, 580), (828, 596)], K, .8)
    for u, v, r in ((808.6, 568, 3.4), (827, 572.4, 3.0), (850, 546, 2.8), (901.6, 558.6, 2.5), (896, 579, 2.4)): p += [dsc(u, v, 15.5, r_, h, s, m, k) for r_, h, m, k in ((r, .3, K, 20), (r * .74, .5, G, 20), (r * .36, .8, K, 6)) for s in (1, -1)]
    p += ps(rcq([(837, 570), (856, 574), (853, 586), (833, 582)], 2, 2), 14, 16.0, K, .3) + ps(rcq([(838, 572.6), (854, 576), (853, 579.4), (837, 576.4)], 1, 2), 14.6, 16.6, G, .3) + ps(rcq([(836, 578.6), (852.6, 582), (851.6, 585), (835, 581.6)], 1, 2), 14.6, 16.6, G, .3)
    p.append(pb([(836, 590), (870, 588), (898, 582), (893, 609), (884, 607), (886, 594), (877, 594), (876, 602), (867, 604), (866, 608.6), (838, 602)], 8.6, D, 1.0)); p.append(xprism([(-10, -150), (10, -150), (10, -60), (-10, -60)], -470, -530, D)); return J('Mag', [q for q in p if q])
def build_trigger():
    G, H = M['wgb'], M['wgh']; L = [(984, 350), (1004, 350), (1000, 364), (997, 378), (991, 391), (984, 395.4), (978.6, 393.6), (984, 382), (986, 369), (984, 357)]; p = [pb(L, 4.6, G, 1.2, (), 2)]; p += ps([(988, 356), (996, 356), (992, 374), (985, 389), (983, 389), (989, 372)], 3, 5.0, H, .3); return J('Trigger', [q for q in p if q])
def build_sight():                                                                          # domed holo sight: open tunnel, thin lens, clamp base; the ring hologram hangs ahead of it
    B, BL, G, D, K, H, W_, C, GL = M['wbl'], M['wbh'], M['wgm'], M['gyk'], M['blk'], M['wgh'], M['whd'], M['cya'], M['lens']; p = []; zc = 72.6
    AR = [(15.6 * math.cos(k * math.pi / 14), 72 + 15.6 * math.sin(k * math.pi / 14)) for k in range(15)]; SC = [(15.6, 52)] + AR + [(-15.6, 52)]; o = xprism(SC, -440, -550, B)
    PR = [(-462.4, 100), (-463.2, 85), (-467, 79), (-470.4, 71), (-471, 52), (-546.6, 52), (-546.6, 62.4), (-529, 63.6), (-519.6, 67), (-513, 73.6), (-507.6, 80.6), (-502, 85.6), (-496, 88), (-493, 100)]; o = cut(o, prof_(PR, -60, 60, B), op='INTERSECT')
    o = cut(o, xprism([(12.4 * math.cos(k * math.pi / 20), zc + 12.6 * math.sin(k * math.pi / 20)) for k in range(40)], -430, -560, K)); p.append(bevel(tidy(o), .7, 1, 30)); p.append(lx(0, zc, [(-474, 12.1), (-474, 13.2), (-476, 13.2), (-476, 12.1)], K, 56))
    GPN.append(lx(0, zc, [(-476.4, 0), (-476.4, 12.6), (-476.9, 12.6), (-476.9, 0)], GL, 48)); GLW.append(lx(0, zc, [(-475.4, 11.6), (-475.4, 12.2), (-475.8, 12.2), (-475.8, 11.6)], C, 56))
    p.append(bevel(xprism([(-15.4, 45), (15.4, 45), (15.4, 53), (-15.4, 53)], -477, -546.6, G), .8, 1, 24)); p.append(bevel(xprism([(-12.4, 46), (12.4, 46), (12.4, 54), (-12.4, 54)], -462, -478, D), .8, 1, 24)); p += ps(rcq([(851, 209.6), (892, 206.4), (892, 203), (924, 200), (924, 217), (851, 222)], 1.6, 2), 14, 16.2, G, .5) + ps([(903, 219), (924, 217.4), (924, 219.6), (903, 221)], 14, 16.4, BL, .2)
    for u, v, r in ((885.6, 214, 3.5), (898, 213.6, 3.5), (917, 207, 4.3)): p += [dsc(u, v, 16.2, r_, h, s, m, k) for r_, h, m, k in ((r, .5, K, 28), (r * .74, 1.3, H, 28), (r * .4, 1.6, K, 6)) for s in (1, -1)]
    p += [txs('TOK-1', (854, 212.4), (866, 211.4), 16.3, s, W_, 4.4, 1) for s in (1, -1)] + [txs('SEE NAIL. HIT NAIL.', (854, 216.4), (872, 215), 16.3, s, W_, 2.4, 1) for s in (1, -1)] + ps([(885, 200.4), (894, 199.8), (894, 201), (885, 201.6)], 15, 15.75, W_, 0)
    # hologram: broken ring, cross ticks, drop ladder, reads right from behind
    xr = -386; g = lambda y0, z0, y1, z1, w=.3: GLW.append(one([(xr, y0, z0), (xr, y1, z1)], w, C, 5)); a_ = lambda r, a0, a1, w: GLW.append(one([(xr, r * math.cos(math.radians(a0 + (a1 - a0) * i / 16)), SZ + r * math.sin(math.radians(a0 + (a1 - a0) * i / 16))) for i in range(17)], w, C, 5))
    for c in (0, 180): a_(26, c - 42, c + 42, .42)
    for c in (90, 270): a_(26, c - 28, c + 28, .5)
    for s in (1, -1): g(s * 12, SZ, s * 23, SZ, .42); g(s * 5, SZ, s * 6.4, SZ, .3)
    GLW.append(one([(xr, .8 * math.cos(k * math.pi / 6), SZ + .8 * math.sin(k * math.pi / 6)) for k in range(13)], .3, C, 5)); g(0, SZ + 5.4, 0, SZ + 7, .3); [g(-2, SZ - z, 2, SZ - z, .3) for z in (5, 10, 15, 20)]
    for i in range(4): GLW.append(htx_(('30', '20', '10', '5')[i], -30, SZ + 12 - i * 8, xr, C)); g(-25, SZ + 12 - i * 8, -26.6, SZ + 12 - i * 8, .26)
    OPX['x'] = xr; OPX['c'] = (0, SZ); print('OPTIC', xr, SZ); return J('Sight', [q for q in p if q])
SEG7 = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '5': 'afgcd', '6': 'afgedc'}
def htx_(t, y, z, x, m, h=3.6, w=2.0):
    o_ = []; n = len(t); G_ = dict(a=((0, 1), (1, 1)), b=((1, 1), (1, .5)), c=((1, .5), (1, 0)), d=((0, 0), (1, 0)), e=((0, 0), (0, .5)), f=((0, .5), (0, 1)), g=((0, .5), (1, .5)))
    for i, ch in enumerate(t):
        y0 = y + (n * (w + 1) - 1) / 2 - i * (w + 1)
        for k in SEG7[ch]: (a, b), (c, d) = G_[k]; o_.append(one([(x, y0 - a * w, z - h / 2 + b * h), (x, y0 - c * w, z - h / 2 + d * h)], .2, m, 5))
    return join('dg', o_)
GST = [(-32, 609, 688, 14.6), (-44, 613, 692, 15.6), (-60, 619, 698.6, 16.4), (-76, 625.6, 707, 17), (-88, 629.4, 716.6, 17.2), (-98, 632, 724, 17.2), (-108, 635, 727.6, 17), (-118, 638, 726, 16.8), (-127, 640.6, 719.6, 16.6), (-136, 643, 713.6, 16.4), (-146, 645.6, 711, 16.4), (-152, 647.4, 708.6, 16.0)]
def gst(e): return [(z, a + 4.0 - e, d - 2.0 + e, w - 2.3 + e) for z, a, d, w in GST]
def build_grip():                                                                           # polymer pistol grip under two overlapping leather wraps, side tag, foot cap
    R1, R2, L1, L2, G, K, W_, B2 = M['wpl'], M['wpl'], M['lth'], M['ltd'], M['wgm'], M['blk'], M['whp'], M['sil']; p = []
    o = zloft(gst(0), R1, 5, 0, 2.35, 40); p.append(o); BG = bvh(o); zc = lambda P_: prof_(mx(P_, 14), -60, 60, L1)
    a = zloft(gst(1.0), L1, 5, 0, 2.35, 40); a = cut(a, zc([(985, 388), (1040, 391.6), (1066, 384.6), (1082, 374), (1098, 356), (1160, 390), (1150, 470), (1088, 469), (1076, 484), (1056, 492.6), (1030, 488), (985, 470)]), op='INTERSECT'); p.append(bevel(tidy(a), .4, 1, 40))
    b = zloft(gst(2.7), L1, 5, 0, 2.35, 40); b = cut(b, zc([(985, 424), (1030, 429), (1070, 436), (1124, 454), (1150, 470), (1116, 466.4), (1070, 469), (1030, 465), (985, 462)]), op='INTERSECT'); p.append(bevel(tidy(b), .5, 1, 40))
    d = zloft(gst(2.0), L1, 5, 0, 2.35, 40); d = cut(d, zc([(1054, 416), (1096, 360), (1160, 390), (1150, 452), (1126, 451), (1084, 437)]), op='INTERSECT'); p.append(bevel(tidy(d), .5, 1, 40))
    q = zloft(gst(3.0), G, 5, 0, 2.35, 40); q = cut(q, zc([(1106, 441.6), (1123, 412), (1160, 420), (1160, 450), (1117, 448)]), op='INTERSECT'); p.append(bevel(tidy(q), .8, 1, 40))
    f = zloft(gst(1.1), R2, 5, 0, 2.35, 40); f = cut(f, zc([(1000, 494), (1040, 500), (1070, 497), (1104, 484), (1150, 470), (1150, 540), (1000, 540)]), op='INTERSECT'); p.append(bevel(tidy(f), .6, 1, 40)); f2 = zloft([(-147, 646.4, 710.8, 16.0), (-154, 649, 708, 15.8), (-159.4, 654, 697, 13.4), (-161.2, 661, 687, 9)], R2, 5, 0, 2.35, 40); p.append(bevel(tidy(f2), .5, 1, 40))
    for s in (1, -1): hexes(p, [(1026, 392), (1066, 387), (1062, 414), (1052, 418), (1080, 435), (1034, 428)], tree(a), s, L2, 1.1, 2.3, .1); hexes(p, [(1088, 380), (1096, 366), (1105, 392), (1113, 414), (1102, 438), (1086, 434), (1100, 410)], tree(d), s, L2, 1.1, 2.3, .1); hexes(p, [(1036, 432), (1110, 454), (1104, 464), (1042, 464)], tree(b), s, L2, 1.1, 2.3, .1)
    BD = bvh(d); TA = [(1067, 412.4), (1085, 388.4), (1091.4, 409), (1077.4, 427)]
    for s in (1, -1):
        for a_, b_ in zip(TA, TA[1:] + TA[:1]): p.append(drape(yprism(tri(mx([a_, b_, (b_[0] + .9, b_[1] + .9), (a_[0] + .9, a_[1] + .9)], 18)), 17 if s > 0 else -18, 18 if s > 0 else -17, W_), BD, s, .14))
        for i in range(5):
            f_ = (i + .8) / 5.6; a_ = (1069.4 + 16.6 * f_, 413 - 21 * f_); 
            for j in range(4): u, v = a_[0] + 1.3 + j * 2.0, a_[1] + 2.0 + j * 2.6; p.append(drape(yprism(tri(mx([(u, v), (u + 1.5, v - 1.9), (u + 2.3, v - .9), (u + .8, v + 1)], 18)), 17 if s > 0 else -18, 18 if s > 0 else -17, W_), BD, s, .14))
        [p.append(drape(yprism(tri(mx([(1052.6 + i * 1.7, 363.4 + j * 2.5 - i * .1), (1053.9 + i * 1.7, 363.2 + j * 2.5 - i * .1), (1053.9 + i * 1.7, 365 + j * 2.5 - i * .1), (1052.6 + i * 1.7, 365.2 + j * 2.5 - i * .1)], 18)), 17 if s > 0 else -18, 18 if s > 0 else -17, W_), BG, s, .12)) for i in range(4) for j in range(5) if (i * 3 + j * 5) % 4]; p.append(drape(txs('AND RIP IT', (1061, 365), (1078, 362.6), 17, s, W_, 3.4, 1), BG, s, .12)); p.append(drape(txs('LOT 77', (1086, 489), (1097, 484), 17, s, W_, 5, 1), bvh(f), s, .12))
    return J('Grip', [q for q in p if q])
def build_stock():                                                                          # skeleton stock: neck with ring, two windows, strap, stripes, curved butt plate
    B, BL, B2, G, D, K, W_, H, R1 = M['wbl'], M['wbh'], M['wb2'], M['wgm'], M['gyk'], M['blk'], M['whp'], M['wgh'], M['rbt']; p = []; Y = 21.0; m_ = lambda L, y=Y: [q2(u, v, y) for u, v in L]
    OUT = [(-672, 14.6), (-700, 17.2), (-905, 17.0), (-908, 8)] + m_([(1325, 300), (1318, 400), (1316, 440), (1312, 456)]) + [(q2(1312, 459, 8)[0] + 6, q2(1300, 459.6, 8)[1])] + m_([(1200, 453), (1130, 446.4)], 8) + [(-712, -113), (-712, -60), (-672, -20)]
    H1 = m_(rcq([(1060, 330), (1092, 330), (1107, 298), (1223.6, 287), (1214.6, 420.6), (1125, 414), (1060, 409)], 9, 5)); H2 = m_(rcq([(1246, 285.4), (1303.4, 281.6), (1299, 376), (1242, 380)], 13, 5))
    def shell_(e, m):
        o = pbm(OUT, Y + e, m, 7.0, (), 6, 24)
        for h in (H1, H2): o = cut(o, prof_(h, -90, 90, m))
        for s in (1, -1): o = cut(o, zpr([(-690, 9.6), (-722, 11), (-756, 21.4), (-756, 40), (-690, 40)] if s > 0 else [(-690, -40), (-756, -40), (-756, -21.4), (-722, -11), (-690, -9.6)], -170, -76, m))
        return tidy(o)
    p.append(bevel(shell_(0, B), .9, 1, 30)); T = tree(p[-1]); BV = bvh(p[-1])
    # neck ring, joint lines
    X = lambda u, v=270: V3(u, v, Y)[0]; sl_ = lambda e, m, a, b, lo=-20: cut(shell_(e, m), xprism([(-60, lo), (60, lo), (60, 60), (-60, 60)], a, b, m), op='INTERSECT'); p.append(sl_(.8, H, X(1159.6), X(1170))); p += [sl_(.25, K, X(a), X(a + 1.5)) for a in (1158, 1170.2)]; p.append(sl_(.16, K, X(1236), X(1237.2), 8))
    ln(p, T, [(1236, 286), (1233, 336)], K, 1.0); ln(p, T, [(1231.6, 360), (1227, 436)], K, 1.0)
    # strap round the post
    xa, xb = X(1218, 348), X(1243.4, 348); zz = q2(1230, 337.6, Y)[1], q2(1230, 358.4, Y)[1]; p.append(bevel(zpr([(xa + 1.6, -22.6), (xa + 1.6, 22.6), (xb - 1, 22.6), (xb - 1, -22.6)], zz[1], zz[0], G), 1.4, 2, 28)); p += [bevel(zpr([(xa + 2.2, y), (xa + 2.2, y + 12), (xa + .6, y + 12), (xa + .6, y)], z, z + 1.6, K), .2, 1, 24) for y, z in ((-19, zz[1] + .8), (6, zz[0] - 2.4), (6, zz[1] + .8))]; ln(p, tree(p[-4]), [(1233.4, 339), (1233, 358)], K, .9)
    # stripes laid on the flank and rounded edges
    for P_ in ([(1300, 346.6), (1321.4, 344.6), (1321, 351), (1300, 353)], [(1268, 372), (1300, 358.6), (1321, 356.2), (1318.6, 389.4), (1279, 393.4), (1269, 380)], [(1268, 383.4), (1270.6, 379), (1280, 392), (1250, 438), (1241, 448), (1230, 462), (1206, 462), (1222, 449), (1232, 440)], [(1260, 379), (1266, 378.6), (1227.6, 439), (1218, 447.6), (1206, 452.6), (1201, 452), (1212, 446.6), (1222, 437)]):
        s_ = shell_(.13, W_); s_ = cut(s_, prof_(mx(P_, Y), -60, 60, W_), op='INTERSECT'); s_ = cut(s_, shell_(-.35, W_)); s_ = cut(s_, xprism([(-20.3, -300), (20.3, -300), (20.3, 13), (-20.3, 13)], -600, -1000, W_)); p.append(tidy(s_))
    p += [txs('HAMMERTIME', (1175, 278), (1204.4, 276), Y + .1, s, W_, 5.6, 1) for s in (1, -1)] + [txs('SHOULDER HERE', (1175, 285), (1204.4, 283), Y + .1, s, W_, 5.0, 1) for s in (1, -1)]
    # butt plate
    PD = [(-903, 17.6), (-909.6, 14.8), (-914.4, 8.6)] + m_([(1334, 290), (1330, 330), (1327.4, 370), (1328, 410), (1329, 440)], 21) + [(q2(1322, 452, 12)[0], q2(1322, 452, 12)[1]), (q2(1311, 459, 8)[0], q2(1311, 459, 8)[1]), (q2(1303, 460, 8)[0], q2(1303, 460, 8)[1])] + m_([(1313, 455), (1317, 440), (1319, 400), (1326, 300), (1327, 275)]); p.append(pbm(PD, Y + .6, G, 3.4, (), 3)); TP = tree(p[-1]); q = pbm([(x + 1.6, z) for x, z in PD], Y - .3, K, 3.2, (), 2); p.append(q)
    p.append(pbm([(-664, 16), (-700, 16), (-700, -6), (-664, -6)], 17, D, 1)); return J('Stock', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('wkx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101400 + i, **k)
    energy('cya', '#1fdcd2', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('wkx_frs_gls', '#3a98aa', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Barrel', build_barrel), ('Handguard', build_hand), ('Cells', build_cells), ('Receiver', build_receiver), ('Clamp', build_clamp), ('Action', build_action), ('Magwell', build_well), ('Mag', build_mag), ('Trigger', build_trigger), ('Sight', build_sight), ('Grip', build_grip), ('Stock', build_stock)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1066, 440, 0); pr('TRIG', 990, 372, 0); pr('FORE', 540, 372, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'WHACK EM', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(996, 352, 0)), 'Mag': at3(*V3(868, 440, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
