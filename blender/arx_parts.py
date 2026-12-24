# ARTHURS BLADE relic revolver (game id art, build id arx). Traced through its solved photo camera, on Rare Grade/Arthurs Sword.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (sword light), GlowAlt (gold script); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'arx_vp.py'\""))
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

SZ = 57.0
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
SZ = 57.0
SZ = 57.0
def q2(u, v, y): a = V3(u, v, y); return (a[0], a[2])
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

def paints():
    marble('ast', [(.30, '#4a4a38'), (.42, '#828070'), (.52, '#aeab9a'), (.62, '#8e8c7c'), (.74, '#ccc9b8')], (110, 110, 110), .7, 3.0, 11); marble('arm', [(.32, '#121a04'), (.45, '#26340a'), (.55, '#3c4e12'), (.66, '#5e6e22'), (.76, '#1a2406')], (420, 420, 420), .6, 3.0, 8); marble('arb', [(.30, '#46342a'), (.45, '#7c5e4a'), (.55, '#9c765e'), (.66, '#66623f'), (.78, '#b88c70')], (90, 90, 90), .9, 2.5, 9)
def gl_(p, T, L, w=.4, m=None, n=4): ln(p, T, [tuple(q) for q in spl_(L, n)] if n else L, m or M['arc'], w, .1)
xs_ = lambda u: -(u - 867) * .5
zs_ = lambda v: (243 - v) * .5
sm = lambda L: [(xs_(u), zs_(v)) for u, v in L]                                               # turnaround sheet px -> mm
def sb_(L, w, m, b=1.0, segs=1, r=0): return bevel(tidy(prof_(sm(rcq(L, r, 3) if r else L), -w, w, m)), b, segs, 24)
def sp_(L, y0, y1, m, b=.8): return [bevel(tidy(prof_(sm(L), s * y0, s * y1, m)), b, 1, 24) for s in (1, -1)]
def both(f): return [f(1), f(-1)]
import mathutils.noise as _N
def rock(o, vx=1.35, amp=.9, cell=20, keep=.32, moss=.12, mz=None, seed=0, soft=None):         # weathered stone: broad tilted slabs, thin dark cracks, moss growing out of the hollows
    ob = o; bpy.context.view_layer.update(); m0 = ob.data.materials[0]
    r_ = ob.modifiers.new('rk', 'REMESH'); r_.mode = 'VOXEL'; r_.voxel_size = vx; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); ob.modifiers.clear(); ob.data = me
    sv = Vector((seed * 7.3, seed * 3.1, seed * 5.7)); D = []; at = lambda c: (c + sv, _N.voronoi((c + sv + _N.noise_vector((c + sv) / 14) * 4.0) / cell))
    gm = lambda q, c: _N.noise(q / 17) + .35 * _N.noise(q / 5) > (1 - moss * 2) * .42 + (0 if mz is None else mz(c))
    for v in me.vertices:
        q, (d, pt) = at(v.co); e = d[1] - d[0]; k = 1 if soft is None else soft(v.co); n_ = _N.noise_vector(pt[0] * 9.7); tl = max(-1, min(1, (q / cell - pt[0]).dot(n_) * 2.2)); ck = max(0, 1 - e / .085); ck = ck * ck * (3 - 2 * ck); rs = min(1, e / .26); rs = rs * rs * (3 - 2 * rs)
        D.append(v.normal * (k * (amp * .75 * tl * rs + amp * .45 * n_.x * rs - 1.15 * ck + .22 * _N.noise(q / 5)) + .07 * _N.noise(q / 1.6) + ((.45 + .7 * abs(_N.noise(q / 1.2))) if gm(q, v.co) else 0)))
    for v, dv in zip(me.vertices, D): v.co += dv
    dc = ob.modifiers.new('dc', 'DECIMATE'); dc.ratio = keep; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); ob.modifiers.clear(); ob.data = me
    me.materials.clear(); [me.materials.append(m) for m in (m0, M['arm'], M['ark2'])]
    for f in me.polygons:
        q, (d, pt) = at(f.center); f.material_index = 1 if gm(q, f.center) else 0; f.use_smooth = True
    me.set_sharp_from_angle(angle=math.radians(38)); return ob
def crk(p, T, LL, w=.42):                                                                      # cracks traced off the photo: tapering, wandering, with fine side branches
    R_ = random.Random(len(LL) * 7 + int(LL[0][0][0]))
    for L in LL:
        C = [(u + R_.uniform(-1.1, 1.1), v + R_.uniform(-1.1, 1.1)) for u, v in spl_(L, 4)]; n = len(C); a, b = max(2, n // 4), max(3, n * 3 // 4)
        ln(p, T, C[:a + 1], M['ark2'], w * .6, .09); ln(p, T, C[a:b + 1], M['ark2'], w, .1); ln(p, T, C[b:], M['ark2'], w * .5, .09)
        k = C[n // 2]; ln(p, T, [k, (k[0] + R_.uniform(-7, 7), k[1] + R_.uniform(3, 7))], M['ark2'], w * .45, .09)
def tuft(p, T, c, r, seed=0, m=None, BV=None, h=1.0, ry=.62):                                  # moss cushion hugging a wall: lumpy skin with a ragged rim
    B_ = BV or T
    for s in (1, -1):
        c0 = V3(c[0], c[1], 22); rm = r / 3.3; NA, NR = max(18, int(rm * 5)), max(4, int(rm * 1.5)); vs, y_l = [], None
        def hit(x, z):
            h_ = B_.ray_cast(Vector((x, s * 200, z)), Vector((0, -s, 0)))[0]; return abs(h_.y) if h_ else None
        yc = hit(c0[0], c0[2])
        if yc is None: continue
        for i in range(NR + 1):
            for j in range(NA):
                a = j * 2 * math.pi / NA; rr = rm * i / NR * (1 + .45 * _N.noise(Vector((math.cos(a) * 1.7 + seed, math.sin(a) * 1.7, 3.3))) + .28 * _N.noise(Vector((math.cos(a) * 5 + seed, math.sin(a) * 5, 9.1)))); x, z = c0[0] + rr * math.cos(a), c0[2] + rr * ry * math.sin(a); y = hit(x, z); y = yc if y is None or y < yc - 3.2 else y
                l = h * (1 - (i / NR) ** 2.6) * (.55 + 1.1 * abs(_N.noise(Vector((x / 1.3, z / 1.3, seed))))) - (.25 if i == NR else 0); vs.append((x, s * (y + l), z))
        fs = [(i * NA + j, i * NA + (j + 1) % NA, (i + 1) * NA + (j + 1) % NA, (i + 1) * NA + j) for i in range(NR) for j in range(NA)]; me = bpy.data.meshes.new('moss'); me.from_pydata(vs, [], [q if s > 0 else q[::-1] for q in fs]); me.materials.append(m or M['arm']); ob = bpy.data.objects.new('moss', me); bpy.context.collection.objects.link(ob); [setattr(f, 'use_smooth', True) for f in me.polygons]; bpy.context.view_layer.update(); p.append(ob)
def knot(p, T, a, b, h, n=3, w=.3, m=None, rim=0):                                             # two interlaced ribbons, each drawn as a pair of cut lines, closed at both ends
    L = math.hypot(b[0] - a[0], b[1] - a[1]); dx, dy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; n = max(1.5, round(L / (h * 2.1)) + .5); N_ = int(n * 16); pt = lambda t, o: (a[0] + (b[0] - a[0]) * t - dy * o, a[1] + (b[1] - a[1]) * t + dx * o)
    for ph in (0, math.pi):
        for k in (.36, .56): ln(p, T, [pt(i / N_, h * k * math.sin(i / N_ * n * 2 * math.pi + ph) * min(1, 6 * min(i / N_, 1 - i / N_))) for i in range(N_ + 1)], m or M['arc'], w, .1)
    for i in range(int(2 * n) - 1): c = pt((i + 1) / (2 * n), 0); ln(p, T, [(c[0] - dx * h * .16, c[1] - dy * h * .16), (c[0] + dx * h * .16, c[1] + dy * h * .16)], m or M['arc'], w, .1)
    if rim: ln(p, T, [pt(0, 0), pt(.06, -h * .74), pt(.94, -h * .74), pt(1, 0), pt(.94, h * .74), pt(.06, h * .74), pt(0, 0)], m or M['arc'], w, .1)
def roundel(p, T, c, rx, ry, w=.34, m=None):
    e = lambda k, ph=0, ex=0: [(c[0] + rx * k * math.cos(t) * (1 + ex * math.cos(4 * t + ph)), c[1] + ry * k * math.sin(t) * (1 + ex * math.cos(4 * t + ph))) for t in [i * math.pi / 18 for i in range(37)]]
    for L in (e(1), e(.74, 0, .32), e(.74, math.pi, .32), e(.36), [(c[0], c[1] - ry * 1.45), (c[0] + rx * 1.25, c[1]), (c[0], c[1] + ry * 1.45), (c[0] - rx * 1.25, c[1]), (c[0], c[1] - ry * 1.45)]): ln(p, T, L, m or M['arc'], w, .1)
def blade_(x0, x1, y, z, h, t, m, tw=0):                                                       # four-sided dagger blade, tip at x1
    d = 1 if x1 > x0 else -1; xm = x0 + (x1 - x0) * .42; c, s_ = math.cos(tw), math.sin(tw); q = lambda x, a, b: (x, y + a * c - b * s_, z + a * s_ + b * c)
    return hull3([q(x0, 0, h * .82), q(x0, t, 0), q(x0, 0, -h * .82), q(x0, -t, 0), q(xm, 0, h), q(xm, t, 0), q(xm, 0, -h), q(xm, -t, 0), q(x1, 0, 0)], m)
def star_(x, y, z, r, m):
    o = None
    for k in range(4):
        a = k * math.pi / 4; L = r * (1.0 if k % 2 == 0 else .82); b = hull3([(x + g, y + L * c_, z + L * s_) for g in (-.5, .5) for c_, s_ in ((math.cos(a), math.sin(a)), (-math.cos(a), -math.sin(a)), (.34 * math.cos(a + 1.57), .34 * math.sin(a + 1.57)), (.34 * math.cos(a - 1.57), .34 * math.sin(a - 1.57)))], m); o = b if o is None else cut(o, b, op='UNION')
    return o
OUT = [(0, -33.4), (14.6, -32.6), (21, -24.5), (24, -13), (23.6, 19), (20, 27.6), (15, 32), (0, 33)]
def scs(p, u, v, Y, r, m=None, rim=None):                                                    # slotted button screw in a washer, both flanks
    p += [dsc(u, v, Y, r * q, h, s, mm, n) for s in (1, -1) for q, h, mm, n in ((1.0, .35, rim or M['arl'], 28), (.78, .1 + .3, M['ark'], 24), (.7, 1.0, m or M['arb'], 24), (.3, 1.15, M['ark'], 6))]
def fac(o, L, Y, d, h, up, e=1.5):                                                           # long slanted facet along a traced edge: d mm in from the wall, h mm down from the edge
    E_ = [V3(u, v, Y) for u, v in L]
    for a, b in zip(E_, E_[1:]):
        l = math.hypot(b[0] - a[0], b[2] - a[2]); dx, dz = (b[0] - a[0]) / l * e, (b[2] - a[2]) / l * e
        for s in (1, -1): o = cut(o, hull3([(q[0] + g * dx, s * y, q[2] + g * dz + up * k) for q, g in ((a, -1), (b, 1)) for y, k in ((Y + d * .3, -h * 1.3), (Y - d * 1.3, h * .3), (Y + d * 1.3, h * 1.3))], o.data.materials[0]))
    return o
def cab(L, y, r, m, n=10): C = spl_(L, 5); return [one([(q[0], s * q[1], q[2]) for q in [V3(u, v, y) for u, v in C]], r, m, n) for s in (1, -1)]
def bolt_(a, b, y0, y1, seed, w=.7, n=9):                                                    # jagged lightning between two photo points
    R_ = random.Random(seed); o = []
    for i in range(n + 1): t = i / n; j = math.sin(t * math.pi); o.append((a[0] + (b[0] - a[0]) * t + j * R_.uniform(-2.4, 2.4), a[1] + (b[1] - a[1]) * t + j * R_.uniform(-5, 5)))
    for s in (1, -1): GLW.append(one([(q[0], s * q[1], q[2]) for q in [V3(u, v, y0 + (y1 - y0) * i / n) for i, (u, v) in enumerate(o)]], w, M['cya'], 5))
    return o

def build_muzzle():                                                                         # cracked stone mouth with bronze throat, teeth and vent slots
    A, B, K, C, L = M['ast'], M['arb'], M['ark'], M['arc'], M['arl']; p = []
    o = ploft([(0, [(y * .95, z * .96) for y, z in OUT]), (-3, OUT), (-37, OUT)], A, 0); o = cut(o, xprism([(9, 27.5), (15.8, 19), (16.4, -18), (9.6, -28.6), (-9.6, -28.6), (-16.4, -18), (-15.8, 19), (-9, 27.5)], 8, -50, K))
    sl = []
    for u in (902.5, 915.5, 927.5):
        for s in (1, -1): sl.append(prof_(sm([(u - 2.6, 178), (u + 2.6, 178), (u + 3.4, 190), (u, 192.4), (u - 2.4, 190)]), s * 12, s * 40, K))
    o = rock(o, 1.0, 1.4, 25, .38, .02, lambda c: .3 - .55 * (c.x < -32) - .25 * (c.z < -24), 1, lambda c: .3 if c.x > -6 else 1); o = cut(o, *sl); p.append(o); T = tree(o); tuft(p, T, (420, 262), 26, 41, ry=1.2); tuft(p, T, (380, 345), 16, 42); tuft(p, T, (420, 440), 24, 43, ry=1.1); tuft(p, T, (330, 322), 9, 44); crk(p, T, [[(323, 263), (338, 266), (352, 271), (364, 278), (377, 284)], [(393, 292), (394, 306), (386, 317), (391, 331)], [(419, 298), (410, 313), (406, 327), (396, 333)], [(327, 318), (336, 327), (352, 334), (372, 338)], [(368, 372), (376, 392), (388, 416), (399, 434)], [(399, 434), (408, 412), (420, 392), (424, 378)], [(334, 428), (350, 407), (366, 380)], [(388, 444), (398, 434), (404, 440)], [(352, 306), (366, 303), (378, 312), (388, 322)]])
    p.append(xprism([(9.2, 27.8), (16.2, 19), (16.8, -18), (9.8, -29), (-9.8, -29), (-16.8, -18), (-16.2, 19), (-9.2, 27.8)], -30, -36, K)); f = xprism([(8, 26), (15, 18), (15.4, -17), (9, -27), (-9, -27), (-15.4, -17), (-15, 18), (-8, 26)], -26, -31, B); p.append(bevel(f, .8, 1, 24)); p.append(lx(0, -1, [(-26.4, 0), (-26.4, 5), (-25.2, 5.6), (-25, 4.2), (-25.6, 3.4), (-25.2, 0)], L, 28))
    for s in (1, -1):
        for z in (15.5, 3.4, -7.6, -19.6): p.append(bevel(hull3([(x, s * y, z + h) for x in (2.8, -4) for y in (15.8, 21.6) for h in (-1.4, 1.4)], B), .5, 1, 24))
    q = ploft([(-3.5, [(0, 31), (11, 31), (11.6, 32.4), (8.4, 34.2), (0, 34.6)]), (-8, [(0, 31), (13.6, 31), (14.4, 33), (10.6, 37), (0, 37.4)]), (-36, [(0, 31), (13.6, 31), (14.4, 33), (10.6, 37), (0, 37.4)])], B, .6); p.append(q); ln(p, tree(q), [(322, 236), (420, 234)], L, .5); return J('Muzzle', [q for q in p if q])
def build_daggers():                                                                        # four sword points standing in the mouth
    B, G, L, K, ST = M['arb'], M['ars'], M['arl'], M['ark'], M['arw']; p = []
    for y in (9.25, -9.25):
        for z, tip, m in ((13.5, 21.5, ST), (-15.5, 25, G)):
            p.append(blade_(1.6, tip, y, z, 2.6, 1.5, m)); p.append(hull3([(x, y + a, z + b) for x, k in ((2.4, 1), (tip * .62, .5)) for a, b in ((.5 * k, 2.6), (.5 * k, -2.6), (-.5 * k, 2.6), (-.5 * k, -2.6))], L) if 0 else one([(2.6, y + 1.25, z), (tip * .6, y + .9, z)], .35, L, 5)); p.append(star_(1.0, y, z, 4.9, L)); p.append(lx(y, z, [(2.4, 0), (2.4, 1.6), (.4, 2.6), (-1.6, 2.2), (-27, 2.2), (-27, 0)], B, 20))
            GLW.append(lx(y, z, [(-3, 2.0), (-3, 2.7), (-12, 2.7), (-12, 2.0)], M['cya'], 20))
    return J('Daggers', [q for q in p if q])
def build_body():                                                                           # upper and lower stone around a dark core
    A, K, B, C = M['ast'], M['ark'], M['arb'], M['arc']; p = []
    U_ = lambda k: [(0, 22), (22.4, 22), (24 + k, 25), (21.6 + k, 31.4), (15 + k * .6, 37), (0, 38.6 + k * .4)]
    o = ploft([(xs_(941), U_(-.4)), (xs_(950), U_(.4)), (xs_(1100), U_(0)), (xs_(1240), U_(-.6))], A, 0); p.append(rock(o, 1.15, 1.5, 33, .34, .16, lambda c: .16 - .42 * (c.x > -52) - .34 * (c.z < 27) + .2 * (c.z > 34), 2)); T = tree(p[-1])
    LW = [(0, -33), (13, -32.4), (20.4, -27), (23.6, -17), (23.8, -7), (0, -7)]; o = ploft([(xs_(941), LW), (xs_(1274), LW)], A, 0)
    pk = [(1094, 287), (1122, 275), (1158, 265), (1192, 261), (1240, 268), (1244, 284), (1262, 288), (1262, 299), (1116, 299)]; o = cut(o, *[prof_(sm(pk), s * 15.5, s * 40, K) for s in (1, -1)]); p.append(rock(o, 1.15, 1.5, 33, .34, .16, lambda c: .2 - .5 * (c.x > -72) - .2 * (c.z > -9.5) - .1 * (c.z < -28), 3)); T2 = tree(p[-1])
    p.append(xprism([(-19.6, -21), (19.6, -21), (19.6, 30), (-19.6, 30)], xs_(938), xs_(1276), K)); p += sp_(pk, 12, 15.9, M['arh'], .4)
    un = [(976, 296), (1218, 296), (1214, 310), (1186, 339), (1160, 331), (1125, 323), (1060, 316), (976, 311)]; o = prof_(sm(un), -14, 14, A); o = rock(o, 1.2, .3, 34, .4, .05, lambda c: .2 - .45 * (c.x > -84), 4, lambda c: .3); p.append(o); T3 = tree(o); knot(p, T3, (692, 447), (800, 446), 21, 3, .42, None, 1); ln(p, T3, [(690, 432), (806, 422)], C, .4)
    lg = bevel(tidy(ploft([(xs_(941), [(0, -44), (7, -44), (8.6, -30), (0, -30)]), (xs_(972), [(0, -44), (7, -44), (8.6, -30), (0, -30)]), (xs_(978), [(0, -36), (7.8, -36), (8.6, -30), (0, -30)])], A, 0)), .9, 1, 24); p.append(lg); Tl = tree(lg); ln(p, Tl, [(430, 468), (470, 466), (462, 483), (430, 485), (430, 468)], C, .35); ln(p, Tl, [(430, 468), (446, 476), (462, 483)], C, .35); ln(p, Tl, [(470, 466), (446, 476), (430, 485)], C, .35)
    crk(p, T, [[(541, 250), (532, 260), (515, 262), (500, 260), (488, 272)], [(480, 246), (488, 256), (500, 260)], [(612, 226), (624, 238), (642, 246)], [(625, 266), (636, 252), (648, 256), (656, 266)], [(676, 252), (664, 262), (656, 266)], [(560, 254), (575, 250), (600, 251), (622, 250)], [(790, 262), (806, 256), (820, 248), (838, 250)]]); crk(p, T2, [[(645, 372), (633, 386), (622, 402), (610, 412)], [(633, 386), (646, 399), (664, 412)], [(520, 416), (545, 414), (580, 410), (612, 411)], [(560, 380), (572, 377), (588, 388), (604, 386)], [(672, 408), (690, 404), (708, 402)], [(806, 372), (822, 367), (842, 372), (858, 384)]])
    knot(p, T, (762, 240), (822, 238), 10, 3, .36); return J('Body', [q for q in p if q])
def build_rail():                                                                           # bronze vent strip and the engraved sword-blade bar
    B, K, C, L, G = M['arb'], M['ark'], M['arc'], M['arl'], M['ars']; p = []
    for s in (1, -1):
        o = prof_(sm([(948, 197), (1277, 197), (1277, 224), (948, 224)]), s * 17, s * 24.6, B); h = [prof_(sm(rcq([(a, 204.6), (b, 204.6), (b, 216.4), (a, 216.4)], 5, 4)), s * 14, s * 40, K) for a, b in ((954, 999), (1066, 1195), (1261, 1290))] + [axl((xs_(u), 0, zs_(v)), (0, s, 0), [(14, 0), (14, 2.5), (40, 2.5), (40, 0)], K, 20) for u, v in ((1015, 211), (1033, 204), (1049, 211), (1237, 211))]
        o = cut(o, *h); p.append(bevel(tidy(o), .7, 1, 24)); p.append(prof_(sm([(950, 199), (1276, 199), (1276, 222), (950, 222)]), s * 16, s * 19, K))
        p.append(bevel(xprism([(s * 17, 9), (s * 21.6, 9), (s * 25, 5.4), (s * 25, -4.4), (s * 22.6, -7.4), (s * 17, -7.4)], xs_(952), xs_(1279), G), .4, 1, 24))
    To, Tb = tree(p[0]), tree(p[2]); BV = bvh(p[2]); p += [drape(q, BV, s, .08) for s in (1, -1) for q in [txs("ARTHUR'S BLADE", (613, 344), (798, 339.6), 30, s, C, 11, 1)]]
    knot(p, Tb, (484, 350), (552, 348), 15, 3, .42); knot(p, Tb, (841, 338), (893, 336), 14, 3, .42); ln(p, To, [(480, 281), (890, 276)], L, .5) if 0 else None
    for c, r, sd, y_ in (((500, 316), 26, 3, .5), ((560, 314), 30, 4, .55), ((625, 318), 28, 7, .3), ((562, 285), 13, 5, 1.3), ((826, 294), 11, 6, 1), ((566, 346), 12, 9, 1.2), ((480, 330), 14, 10, .8), ((500, 362), 34, 12, .3), ((655, 322), 18, 13, .25)): tuft(p, To if c[1] < 325 else Tb, c, r, sd, ry=y_)
    return J('Rail', [q for q in p if q])
def build_guard():                                                                          # sword hilt lying along the flank: guard, wrapped handle, pommel
    B, L, C, K, A = M['arb'], M['arl'], M['arc'], M['ark'], M['arg']; p = []
    P = [(945, 190), (956, 194), (950.6, 212), (948.6, 228), (955, 243), (948.6, 257), (950.6, 273), (956, 291), (946, 295.6), (938.6, 272), (936.4, 243), (938.6, 214)]; q_ = sp_(P, 18, 27.4, B, .7); p += q_; T = tree(q_[0]); I_ = [(457, 270), (467, 276), (459.6, 300), (460, 326), (469, 350), (461, 374), (462, 398), (466, 423), (458, 431), (449.6, 398), (448.4, 350), (449.6, 302), (457, 270)]; ln(p, T, I_, L, .45)
    knot(p, T, (455, 282), (455, 345), 8, 4, .34, L); knot(p, T, (455, 356), (456, 420), 8, 4, .34, L)
    for s in (1, -1):
        p.append(lx(s * 21.6, .5, [(xs_(938), 0), (xs_(938), 4.4), (xs_(934), 4.8), (xs_(930), 4.0), (xs_(910), 4.3), (xs_(890), 3.8), (xs_(886), 4.2), (xs_(883), 0)], A, 24)); p += [axl((xs_(890 + i * 5), s * 21.6, .5), (1, 0, .34), [(-.45, 3.6), (-.3, 4.6), (.3, 4.6), (.45, 3.6)], B, 24) for i in range(9)]
        p.append(bevel(hull3([(xs_(a), s * y, zs_(b)) for a, b, y in ((862, 241, 23), (871, 231, 25), (882, 229, 24), (887, 241, 26.6), (882, 254, 24), (871, 252, 25), (874, 241, 29), (884, 233, 20), (884, 250, 20), (868, 241, 20))], B), .5, 1, 24))
    ln(p, tree(p[-1]) if 0 else T, [(340, 336), (330, 352), (342, 370), (354, 353), (340, 336)], L, .4) if 0 else None
    return J('Guard', [q for q in p if q])
def build_sightf():                                                                         # front bead block with a glowing cradle
    B, K = M['arb'], M['ark']; P = [(942, 168), (942, 158), (944, 156.4), (955, 156.4), (960, 161.6), (967, 164), (979, 164), (986, 161.6), (990, 156.4), (1000, 156.4), (1002, 158), (1002, 168)]; o = bevel(tidy(prof_(sm(P), -6.4, 6.4, B)), .6, 1, 24)
    GLW.append(bevel(hull3([(xs_(u), s * y, zs_(v)) for u, v, y in ((962, 162, 3), (984, 162, 3), (966, 158.6, 2), (980, 158.6, 2)) for s in (1, -1)], M['cya']), .4, 1, 24)); return J('Sightf', [o])
def build_clamp():                                                                          # bronze saddle and scope foot
    B, K, L = M['arb'], M['ark'], M['arl']; c = [(0, 24), (24.8, 26.6), (25.4, 28.4), (23.4, 33), (16.6, 39), (9, 41), (0, 41)]; p = [ploft([(xs_(1126), c), (xs_(1160), c)], B, .8)]; T = tree(p[0])
    p.append(sb_([(1112, 166), (1112, 157), (1130, 156), (1134, 158), (1300, 158), (1300, 162), (1222, 161), (1190, 167)], 9, M['ard'], .7)); scs(p, 737, 245.5, 24, 3.0, L, K); return J('Clamp', [q for q in p if q])
SO = [(-8.4, 71), (8.4, 71), (14.6, 64.6), (16.6, 57), (14.6, 48.6), (9, 42.6), (-9, 42.6), (-14.6, 48.6), (-16.6, 57), (-14.6, 64.6)]
def build_scope():                                                                          # hollow rune scope: stone tube, bronze front collar, glowing script
    A, B, K, L, C, GL = M['asc'], M['arb'], M['ark'], M['arl'], M['cya'], M['lens']; p = []; Z = 57; x0, x1 = xs_(1141), xs_(1321)
    k_ = lambda f: [(y * f, Z + (z - Z) * f) for y, z in SO]; bo = lambda: lx(0, Z, [(x0 + 9, 0), (x0 + 9, 13.6), (x1 - 9, 13.6), (x1 - 9, 0)], K, 48)
    o = xprism(SO, x0 - 9, x1, A); o = cut(o, bo()); p.append(bevel(tidy(o), .9, 1, 24)); T = tree(p[0]); o = xprism(k_(1.045), x0, x0 - 11, B); o = cut(o, bo()); p.append(bevel(tidy(o), .8, 1, 24)); T1 = tree(p[1]); p.append(lx(0, Z, [(x0 - 1.4, 13.9), (x0 - .2, 13.6), (x0 - .2, 12.6), (x0 - 3, 12.4), (x0 - 3, 13.9)], K, 48)); p.append(lx(0, Z, [(x1 + 3, 13.9), (x1 + .4, 13.6), (x1 + .4, 12.6), (x1 + 3, 12.4)], K, 48))
    GPN.append(lx(0, Z, [(x0 - 2.2, 0), (x0 - 2.2, 12.7), (x0 - 2.6, 12.7), (x0 - 2.6, 0)], GL, 48))
    pl = [(815, 159), (896, 163), (896, 187), (815, 186)]; q_ = ps(pl, 13, 17.4, M['ard'], .5); p += q_; Tp = tree(q_[0]); [scs(p, u, 172 + (u - 844) * .012, 17.4, 5.2 if 0 else 2.0, L, K) for u in (842, 863, 885)]
    # script: blue runes top and bottom, gold sword and letters along the middle
    pass
    def rn(L_, w, gold):
        n = []; ln(n, T, L_, M['red'] if gold else C, w, .14); (GLB_ if gold else GLW).extend([q for q in n if q])
    for L_ in ([(766, 139), (766, 151), (772, 152)], [(778, 141), (781, 153)], [(785, 142), (779, 148)], [(790, 143), (791, 154)], [(790, 148), (797, 144)], [(803, 147), (805, 153)], [(764, 201), (768, 187), (773, 193)], [(778, 201), (782, 187)], [(780, 194), (786, 190)], [(790, 188), (792, 194), (799, 187)], [(804, 187), (803, 190)], [(816, 144), (884, 147)], [(830, 139), (880, 141.4)], [(817, 140), (822, 136), (826, 141), (829, 137)], [(820, 199), (898, 200)], [(840, 206), (896, 205)], [(824, 203), (828, 208), (832, 203), (836, 207)]): rn(L_, .5, 0)
    for L_ in ([(764, 171), (776, 166), (812, 166)], [(764, 171), (776, 177), (812, 177)], [(757, 171), (762, 171)], [(755, 160), (757, 171), (755, 182)], [(820, 183), (820, 165), (828, 166), (827, 172), (820, 174), (829, 183)], [(900, 167), (912, 168), (906, 184)], [(901, 175), (909, 175)], [(918, 185), (918, 167), (934, 185), (934, 167), (918, 185)]): rn(L_, .75, 1)
    # sword reticle, drawn just behind the front glass so it reads from either end
    xr = x0 - 1.7; h = lambda a, b, w: GLW.append(one([(xr, *a), (xr, *b)], w, C, 5)); h((0, 65.4), (0, 61.8), .5); h((-3.0, 61.8), (3.0, 61.8), .42); h((-.62, 61.4), (-.62, 58.4), .17); h((.62, 61.4), (.62, 58.4), .17); h((-.62, 58.4), (0, Z), .17); h((.62, 58.4), (0, Z), .17); h((0, 66.2), (0, 66.0), .8); OPX['x'] = x0; OPX['c'] = (0, Z)
    # cables from the plate to the rear mount
    cb = lambda L_, y: [one([(q[0], s * y_, q[2]) for q, y_ in zip([V3(u, v, y) for u, v in spl_(L_, 5)], [y] * 99)], .85, M['arn'], 10) for s in (1, -1)]
    p += cb([(845, 176), (854, 186), (868, 214), (888, 236), (915, 244), (934, 238), (950, 218), (968, 204)], 19.4); p += cb([(866, 176), (876, 190), (888, 214), (908, 238), (930, 246), (950, 236), (970, 216), (986, 204)], 20.6); return J('Scope', [q for q in p if q])
def build_ring():                                                                           # rear bronze hood, open so the scope is looked through
    B, K, L, D = M['arb'], M['ark'], M['arl'], M['ard']; p = []
    P = [(1349, 98.4), (1357, 98.4), (1363, 111), (1380, 138), (1398, 148), (1404, 158), (1404, 172), (1300, 172), (1300, 154), (1332, 142), (1349, 141)]; o = prof_(sm(P), -18, 18, B); o = cut(o, xprism([(9.4, 90), (30, 90), (30, 30), (18.2, 30), (18.2, 57), (16, 66)], -200, -300, B), xprism([(-9.4, 90), (-30, 90), (-30, 30), (-18.2, 30), (-18.2, 57), (-16, 66)], -200, -300, B)); o = cut(o, lx(0, 57, [(-200, 0), (-200, 14.8), (-300, 14.8), (-300, 0)], K, 40)); p.append(bevel(tidy(o), .8, 1, 24))
    for u, v in ((970, 202), (988, 202.6), (1006, 204.6)): scs(p, u, v, 18, 1.7, L, K)
    return J('Ring', [q for q in p if q])
def build_strap():                                                                          # top strap, ledges and rear frame around the cylinder window
    B, K, L, D, A, C = M['arb'], M['ark'], M['arl'], M['ard'], M['ast'], M['arc']; p = []
    S1 = [(0, 24), (18, 24), (20.6, 27), (19.6, 32), (14, 37), (0, 38)]; o = ploft([(xs_(1236), S1), (xs_(1403), S1)], B, .8); p.append(o); T = tree(o); tuft(p, T, (885, 232), 40, 11, ry=.35); tuft(p, T, (960, 238), 30, 12, ry=.4); tuft(p, T, (1000, 232), 14, 14)
    p += sp_([(1238, 182), (1386, 182), (1386, 187.6), (1238, 187.6)], 14, 22.8, B, .6); ln(p, tree(p[-2]), [(852, 251.6), (1008, 251)], L, .45); p += sp_([(1276, 188), (1386, 188), (1386, 198), (1276, 198)], 10, 20.6, D, .6)
    p.append(sb_([(1275, 286.6), (1388, 286.6), (1388, 301), (1284, 301), (1275, 296)], 12, D, .8)); p += sp_([(1276, 285.6), (1387, 285.6), (1387, 291), (1276, 291)], 9, 15.4, B, .5)
    rf = [(1386, 181), (1404, 181), (1407, 200), (1416, 226), (1430, 238), (1430, 262), (1384, 262), (1384, 200)]; o = sb_(rf, 18.6, B, 1.6); p.append(o); Tr = tree(o); ln(p, Tr, [(1014, 274), (1029, 274), (1034, 300), (1044, 324), (1038, 330), (1013, 330), (1014, 274)], L, .5); knot(p, Tr, (1021, 278), (1026, 326), 12, 4, .4)
    p.append(sb_([(1388, 262), (1432, 262), (1432, 304), (1404, 326), (1388, 312)], 17, B, 2)); return J('Strap', [q for q in p if q])
def build_cylinder():                                                                       # six dagger rounds in a skeleton drum
    G, B, K, L, W_l = M['ars'], M['arb'], M['ark'], M['arl'], M['arw']; p = []; x = xs_
    o = lx(0, 0, [(x(1279), 7), (x(1279), 20.6), (x(1281), 22.6), (x(1290), 22.6), (x(1291), 22.0), (x(1341), 22.0), (x(1341), 18.4), (x(1294), 18.4), (x(1294), 7)], G, 72); wn = []
    for k in range(6):
        a = math.radians(30 + 60 * k); q = lambda x_, r, d: (x_, r * math.cos(a + d), r * math.sin(a + d)); wn.append(hull3([q(x_, r, d) for r in (12, 30) for x_, d in ((x(1294), .22), (x(1294), -.22), (x(1300), .40), (x(1300), -.40), (x(1350), .40), (x(1350), -.40))], K))
    o = cut(o, *wn); p.append(bevel(tidy(o), .5, 1, 24)); p.append(lx(0, 0, [(x(1278), 0), (x(1278), 8), (x(1382), 8), (x(1382), 0)], K, 32)); p.append(lx(0, 0, [(x(1292), 7), (x(1292), 9.6), (x(1345), 9.6), (x(1345), 7)], M['arh'], 40)); p.append(lx(0, 0, [(x(1360), 7), (x(1360), 19.4), (x(1363), 20.4), (x(1376), 20.4), (x(1380), 18.6), (x(1381), 7)], B, 6)); p.append(lx(0, 0, [(x(1341), 7), (x(1341), 17), (x(1346), 17), (x(1346), 7)], M['ard'], 48))
    for k in range(6):
        a = math.radians(30 + 60 * k); c, s = math.cos(a), math.sin(a); cy, cz = 15.4 * c, 15.4 * s; r = lambda x_, q, t_, b=a: (x_, q * math.cos(b) - t_ * math.sin(b), q * math.sin(b) + t_ * math.cos(b)); a2 = a + math.pi / 6
        p.append(lx(cy, cz, [(x(1328), 0), (x(1328), 5.0), (x(1331), 5.8), (x(1334), 5.0), (x(1360), 5.0), (x(1360), 0)], L, 18)); GLW.append(blade_(x(1330), x(1296), cy, cz, 4.3, 2.4, M['cya'], a + math.pi / 2)); GLB_.append(one([(x(1329), (17.9) * c, 17.9 * s), (x(1314), 17.6 * c, 17.6 * s)], .4, M['red'], 5))
        for x0_, x1_, q0, q1, w_ in ((1333, 1352, 12, 23.4, 5.0), (1350, 1379, 12, 22.2, 6.4)): p.append(bevel(hull3([r(x(X_), q, t_ * w_ * (.82 if q > 15 else 1)) for X_ in (x0_, x1_) for q in (q0, q1) for t_ in (1, -1)]+[r(x(X_), q1 - 2.2, t_ * w_) for X_ in (x0_, x1_) for t_ in (1, -1)], B), .5, 1, 24))
        p.append(bevel(hull3([r(x(X_), q, t_, a2) for X_, t0 in ((1341, 2.0), (1378, 3.0)) for q in (12, 21.2) for t_ in (t0, -t0)], M['ard']), .5, 1, 24))
    return J('Cylinder', [q for q in p if q])
def build_offhand():                                                                        # boot dagger sheathed in the lower stone, lit from inside
    B, L, G, W_l = M['arb'], M['arl'], M['ars'], M['arw']; p = []
    for s in (1, -1):
        Y = s * 19.6; Z = zs_(288); GLW.append(blade_(xs_(1211), xs_(1118), Y, Z, 5.4, 1.8, M['cya'])); GLB_.append(one([(xs_(1210), Y + s * 1.8, Z), (xs_(1174), Y + s * 1.8, Z)], .55, M['red'], 5)); p.append(bevel(hull3([(xs_(u), Y + s * y, zs_(v)) for u, v in ((1209, 273), (1215, 276), (1217, 288), (1214, 300), (1209, 301), (1212, 288)) for y in (-3, 3.2)], B), .7, 1, 24))
        p.append(lx(Y, Z + 3, [(xs_(1215), 0), (xs_(1215), 2.6), (xs_(1240), 2.3), (xs_(1240), 0)], M['arg'], 18)); p += [lx(Y, Z + 3, [(xs_(1218 + i * 4), 2.2), (xs_(1218 + i * 4), 2.95), (xs_(1219.4 + i * 4), 2.95), (xs_(1219.4 + i * 4), 2.2)], L, 18) for i in range(6)]; p.append(lx(Y, Z + 3, [(xs_(1240), 0), (xs_(1240), 3.4), (xs_(1244), 4.0), (xs_(1248), 3), (xs_(1249), 0)], B, 12)); p.append(axl((xs_(1236), Y - s * 5, zs_(298)), (0, s, 0), [(0, 0), (0, 2.8), (6, 2.8), (7.4, 1.8), (7.8, 0)], L, 20)); GLW.append(one([(xs_(1140), Y - s * 3.2, Z - 4), (xs_(1205), Y - s * 3.2, Z - 6)], .9, M['cya'], 6))
    return J('Offhand', [q for q in p if q])
def build_frame():                                                                          # bronze guard frame with scalloped top and slot
    B, K, L, C, D = M['arb'], M['ark'], M['arl'], M['arc'], M['ard']; p = []
    P = [(1214, 303), (1219, 309), (1225, 302), (1232, 301), (1236, 308), (1243, 308.6), (1251, 298.6), (1275, 296), (1276, 305), (1283, 305.6), (1287, 296), (1304, 296), (1303, 303.6), (1301, 311), (1293, 322), (1291, 334), (1294, 347), (1302, 356), (1311, 360.4), (1384, 359), (1392, 354), (1400, 351), (1402, 363.6), (1346, 366), (1332, 371), (1321, 382), (1314.6, 399), (1297, 398.6), (1284, 392.6), (1250, 369), (1215, 350), (1184, 338)]
    o = prof_(sm(P), -7, 7, B); o = cut(o, prof_(sm(rcq([(1263, 346), (1271, 340), (1292, 362), (1291, 370), (1282, 371), (1264, 353)], 3.4, 4)), -30, 30, K)); o = cut(o, *[prof_(sm([(1291, 312), (1410, 312), (1410, 420), (1306, 420), (1300, 362), (1284, 350)]), s * 5.2, s * 30, K) for s in (1, -1)]) if 0 else o; o = bevel(tidy(o), 1.0, 1, 24); p.append(o); T = tree(o)
    for u, v in ((857, 441), (846, 489), (890, 527), (916, 508)): scs(p, u, v, 7, 1.5, L, K)
    ln(p, T, [(780, 479), (800, 462), (815, 463), (815, 474), (810, 489), (782, 483)], C, .4); knot(p, T, (788, 477), (812, 470), 9, 2, .35); tuft(p, T, (838, 452), 12, 21); tuft(p, T, (906, 525), 9, 22); ln(p, T, [(893, 478), (905, 490), (930, 495), (985, 489)], L, .4); return J('Frame', [q for q in p if q])
def build_trigger(): o = sb_([(1348, 298), (1369, 298), (1369, 308), (1367, 318), (1362, 336), (1354, 353), (1349, 355.4), (1343, 354), (1343, 350), (1348, 338), (1350, 322)], 3.4, M['arb'], 1.0); p = [o]; ln(p, tree(o), [(949, 418), (946, 452), (938, 483)], M['arl'], .4); return J('Trigger', [q for q in p if q])
def build_hammer():                                                                         # stone hammer spur
    A, B, C = M['ast'], M['arb'], M['arc']; P = [(1402, 200), (1408, 188), (1414, 186.6), (1420, 196), (1430, 200), (1464, 199.4), (1473, 209), (1460, 215), (1452.6, 224), (1454, 234), (1460, 243), (1420, 246), (1402, 238)]; o = prof_(sm(P), -7.4, 7.4, A); o = rock(bevel(tidy(o), 1.2, 1, 24), .9, .3, 12, .4, .1, None, 7); p = [o]; T = tree(o); ln(p, T, spl_([(1036, 296), (1044, 300), (1047, 292), (1040, 289), (1037, 294)], 3), C, .35); p.append(sb_([(1400, 206), (1414, 206), (1428, 226), (1460, 238), (1484, 247), (1484, 256), (1400, 256)], 13, B, 1.8)); return J('Hammer', [q for q in p if q])
def build_grip():                                                                           # stone handle in a bronze collar, knotwork panels, bronze back strap
    A, B, K, L, C, D = M['ast'], M['arb'], M['ark'], M['arl'], M['arc'], M['ard']; p = []
    ST = [(1404, 362), (1422, 330), (1452, 252), (1478, 256), (1480, 270), (1494, 296), (1503, 330), (1511, 360), (1528, 405), (1540, 426), (1539, 435), (1504, 460), (1454, 484), (1436, 490), (1431, 486), (1434, 466), (1428, 440), (1417, 402), (1410, 376)]; o = bevel(tidy(prof_(sm(ST), -14.4, 14.4, A)), 6, 2, 30); p.append(rock(o, 1.2, .5, 34, .4, .12, lambda c: .16 - .34 * (c.z < -108) - .3 * (c.x < -302 and c.z > -75), 5, lambda c: .3)); T = tree(p[0])
    crk(p, T, [[(1010, 512), (1022, 530), (1018, 548), (1030, 566)], [(1082, 392), (1094, 402), (1088, 416)], [(1030, 590), (1046, 600), (1052, 618)]], .34)
    UP = [(1386, 252), (1410, 246), (1448, 246), (1452, 262), (1449, 292), (1440, 318), (1424, 342), (1404, 356), (1403, 338), (1393, 324)]; o = bevel(tidy(prof_(sm(UP), -19.6, 19.6, B)), 3.4, 2, 24); p.append(o); Tu = tree(o)
    cl = [(1396, 352), (1424, 340), (1446, 318), (1458, 294), (1464, 300), (1455, 326), (1434, 350), (1410, 366), (1397, 370)]; q_ = pb_sheet(cl, 18.4, B, 1.6); p.append(q_); Tc = tree(q_); ln(p, Tc, [(1006, 494), (1040, 487), (1064, 464), (1076, 440)], L, .4)
    bs = [(1486, 292), (1493, 290), (1499, 306), (1510, 338), (1508, 343), (1519, 372), (1538, 414), (1550, 422), (1553.6, 431), (1548, 437), (1530, 445), (1524, 432), (1530, 424), (1517, 384), (1504, 344)]; q_ = pb_sheet(bs, 10.6, B, 2.2); p.append(q_); Tb = tree(q_); 
    ln(p, Tu, [(1020, 422), (1034, 398), (1056, 382), (1064, 400), (1060, 430), (1038, 462), (1022, 440), (1020, 422)], C, .45); roundel(p, Tu, (1041, 416), 16, 21, .34); ln(p, Tu, [(1008, 440), (1027, 472), (1012, 488)], L, .4)
    knot(p, T, (1078, 488), (1080, 580), 30, 3, .5); knot(p, T, (1062, 500), (1084, 572), 22, 2, .5); knot(p, T, (1104, 500), (1122, 580), 16, 4, .42); ln(p, T, [(1102, 490), (1118, 540), (1130, 578)], C, .4)
    for u, v in ((1080, 377), (1091, 461)): scs(p, u, v, 14.6, 2.0, L, K)
    tuft(p, T, (1090, 420), 20, 34, ry=1.5); tuft(p, T, (1090, 470), 16, 35, ry=1.2); tuft(p, T, (1085, 590), 26, 36, ry=1.1); tuft(p, T, (1030, 640), 30, 37, ry=.5); tuft(p, Tu, (1026, 366), 16, 31); tuft(p, Tu, (1052, 346), 14, 32); tuft(p, Tu, (1020, 420), 9, 33); return J('Grip', [q for q in p if q])
def pb_sheet(L, w, m, b): return bevel(tidy(prof_(sm(L), -w, w, m)), b, 1, 24)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('arx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('ast', '#808080', '#767676', {'metal': 0.04, 'rough': 0.77, 'wear': '#b8b6a8', 'edge': 0.25, 'scratch': 0.05, 'dirt': 1.1}), ('asc', '#a4a49c', '#94948c', {'metal': 0.45, 'rough': 0.34, 'wear': '#d8d8d0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.35}), ('arm', '#808080', '#767676', {'metal': 0, 'rough': 0.8, 'wear': '#8a9a3a', 'edge': 0.2, 'scratch': 0, 'dirt': 0.2}), ('arb', '#808080', '#767676', {'metal': 0.92, 'rough': 0.27, 'wear': '#c09a7c', 'edge': 0.9, 'scratch': 0.3, 'dirt': 0.35}), ('ard', '#665040', '#564336', {'metal': 0.88, 'rough': 0.3, 'wear': '#a87850', 'edge': 1.0, 'scratch': 0.35, 'dirt': 0.4}), ('arl', '#a47c5c', '#90694c', {'metal': 0.95, 'rough': 0.22, 'wear': '#f0c090', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.2}), ('ars', '#8c8c88', '#7c7c78', {'metal': 0.95, 'rough': 0.22, 'wear': '#d4d4d0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.3}), ('arw', '#eef4f4', '#e2eaea', {'metal': 0.25, 'rough': 0.3, 'wear': '#ffffff', 'edge': 0.5, 'scratch': 0.1, 'dirt': 0.05}), ('arc', '#1c1a14', '#161410', {'metal': 0.1, 'rough': 0.7, 'edge': 0.1, 'scratch': 0}), ('ark2', '#1c2010', '#161a0c', {'metal': 0, 'rough': 0.8, 'edge': 0.05, 'scratch': 0}), ('ark', '#0c0a08', '#080706', {'metal': 0.1, 'rough': 0.7, 'wear': '#2a2420', 'edge': 0.2}), ('arg', '#4a4a2c', '#3c3c22', {'metal': 0.4, 'rough': 0.45, 'wear': '#8a7a50', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.4}), ('arn', '#4a4a48', '#3c3c3a', {'metal': 0.7, 'rough': 0.3, 'wear': '#a0a09c', 'edge': 0.4}), ('arh', '#28424e', '#20363f', {'metal': 0.3, 'rough': 0.3, 'wear': '#b0e0f8', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101900 + i, **k)
    paints(); energy('red', '#ffc458', 1.0); GLB_.clear()
    energy('cya', '#8ad4ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('arx_frs_gls', '#3a78b8', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Muzzle', build_muzzle), ('Daggers', build_daggers), ('Body', build_body), ('Rail', build_rail), ('Guard', build_guard), ('Sightf', build_sightf), ('Clamp', build_clamp), ('Scope', build_scope), ('Ring', build_ring), ('Strap', build_strap), ('Cylinder', build_cylinder), ('Offhand', build_offhand), ('Frame', build_frame), ('Trigger', build_trigger), ('Hammer', build_hammer), ('Grip', build_grip)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1050, 530, 0); pr('TRIG', 940, 450, 0); pr('FORE', 640, 470, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'ARTHURS BLADE', {}, {k_: v_ for k_, v_ in {'Trigger': at3(-243, 0, -28), 'Cylinder': at3(-230, 0, 0), 'Hammer': at3(-286, 0, 4)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
