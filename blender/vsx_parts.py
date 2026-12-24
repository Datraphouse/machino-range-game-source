# VEIST SERPENT bolt sniper (game id vsp, build id vsx). Traced through its solved photo camera, on Rare Grade/Veist Serpent.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (scope rings); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'vsx_vp.py'\""))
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

SZ = 92.5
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
def build_brake():                                                                          # heat-tinted box brake: two big ports with slanted baffles, hex hole, nut
    B, T2_, T3, D, K, A, G = M['vb2'], M['tn1'], M['tn2'], M['gyk'], M['blk'], M['stl2'], M['slg']; p = []
    P = [(28, 284), (33, 280.6), (225, 283), (271, 281), (271, 332), (225, 338), (33, 334), (28, 330)]; W1 = rcq([(45, 287), (110.4, 287), (110.4, 328.6), (45, 328)], 5); W2 = rcq([(146, 288.6), (213, 289), (213, 330.6), (146, 330)], 5); HX = [(235, 302), (241, 293), (249, 290), (257, 296), (260, 306), (257, 319), (249, 327), (241, 321), (235, 312)]
    p.append(tidy(pb(P, 20, B, 2.4, (W1, W2, HX), 1))); T = tree(p[-1]); x0, x1 = V3(33, 300, 20)[0], V3(225, 300, 20)[0]
    p.append(xprism([(-4, -17.4), (4, -17.4), (4, 16.4), (-4, 16.4)], x0 - 3, x1 - 30, M['drk'])); p.append(xprism([(-12, -17.4), (12, -17.4), (12, 16.4), (-12, 16.4)], x1 + 3, x1 - 1.4, K)); p.append(lx(0, 0, [(-20, 0), (-20, 8.4), (-212, 8.4), (-212, 0)], M['drk'], 32))
    for u0, u1 in ((45, 110), (146, 213)):
        for s in (1, -1):
            a, b = V3(u0, 300, 20)[0], V3(u1, 300, 20)[0]; p.append(hull3([(a - .5, s * 18, -15), (a - .5, s * 18, 14), (a - 24, s * 3, -15), (a - 24, s * 3, 14), (a - .5, s * 3, -15), (a - .5, s * 3, 14)], M['vb3'])); p.append(axl((b + 9, s * 5, 0), (.25, s, 0), [(-3, 14.4), (7, 11), (13, 8.4), (13, 6.6), (4, 6)], M['drk'], 32))
    for W in (W1, W2): ln(p, T, [(q[0] + (-.8 if q[0] < 78 or 140 < q[0] < 180 else .8), q[1] + (-.7 if q[1] < 308 else .7)) for q in W + W[:1]], A, .7)
    ln(p, T, [(34.6, 283), (34.6, 332)], K, 1.8); ln(p, T, [(226, 285), (226, 336)], T2_, .8)
    # heat tint
    for (a, b), m in (((112.5, 119), T3), ((119, 137), T2_), ((137, 143.4), T3), ((215.5, 224), T3)): p += ps([(a, 285.6), (b, 285.8), (b, 332.6), (a, 332)], 18, 20.16, m, 0)
    p += ps(rcq([(122, 287), (133, 287), (135, 312), (128, 326), (120, 310)], 5), 18, 20.24, M['tn3'], 0); p.append(bevel(hull([(-46, 9, 17.5), (-46, 7, 20.4), (-200, 9, 17.5), (-200, 7, 20.4)], D), .5, 1, 24))
    p.append(lx(0, 0, [(.0, 4.6), (0, 8.6), (-1.6, 11), (-9, 11), (-10, 9), (-20, 9), (-20, 4.6), (0, 4.6)], D, 48)); p.append(lx(0, 0, [(-9, 0), (-9, 4.7), (-10, 4.7), (-10, 0)], K, 24)); p += [axl((-3 - 0, 0, 0), (0, math.cos(a), math.sin(a)), [(9, 1.3), (11.3, 1.3)], K, 10) for a in [k * math.pi / 3 for k in range(6)]]
    return J('Brake', [q for q in p if q])
def build_barrel():                                                                         # long silver shroud: round crown, flat vented flanks, dark keel, rear collar
    G, D, K, A, H = M['slb'], M['gyk'], M['blk'], M['stl2'], M['sl2']; p = []
    h = lambda e=0: [(13, -12.4), (16 - e, -11.6), (16.4 - e, -9), (16.4 - e, 12.6), (14.6 - e, 17), (10.4 - e, 22), (5.4, 25.2 - e), (1.6, 26 - e)]
    o = ploft([(-216, h(2.4)), (-218.6, h()), (-404, h()), (-465, [(q[0] + .4 if q[1] > 0 else q[0], q[1] + (1.6 if q[1] > 14 else 0)) for q in h()])], G, 0); o = cut(o, xprism([(-13, -30), (13, -30), (13, 11), (8, 20), (-8, 20), (-13, 11)], -222, -500, K))
    for i in range(13):
        u, v = 340 + i * 15.35, 293 + i * .16; o = cut(o, yprism(mx(pill(u + .6, v, u + 12.4, v + 26.4, 6.6), 16.4), -60, 60, K))
    for q in (pill(296, 296, 296, 312, 4.6), pill(563, 319.6, 583, 319.8, 5.6)): o = cut(o, yprism(mx(q, 16.4), 14, 60, K)); o = cut(o, yprism(mx(q, 16.4), -60, -14, K))
    p.append(bevel(fl(tidy(o)), .5, 1, 28)); T = tree(p[-1])
    p.append(lx(0, 0, [(-205, 0), (-205, 7), (-470, 7), (-470, 0)], D, 32)); p.append(xprism([(-14, -13), (14, -13), (14, -8), (-14, -8)], -219, -464, D))
    kl = lambda zb: [(5, zb), (9, zb + .6), (14.6, -12.8), (14.6, -10)]; p.append(bevel(ploft([(-224, kl(-14)), (-262, kl(-15.2)), (-300, kl(-16)), (-380, kl(-19)), (-440, kl(-21.4)), (-462, kl(-21.8)), (-474, [(8, -28), (13, -26.6), (17, -18), (17, -10)]), (-498, [(8, -29), (14, -27.6), (18, -18), (18, -10)])], D, 0), .5, 1, 28))
    # raised sleeve over the rear half of the crown
    s2 = lambda e=0: [(15.6, 13), (17.4 - e, 14.6), (15.4 - e, 18.6), (11 - e, 23.4 - e), (5.6, 27.2 - e), (1.6, 28.2 - e)]; p.append(bevel(ploft([(-402, s2(1.6)), (-406, s2()), (-424, s2()), (-440, [(y + (.6 if z < 15 else 0), z - (4 if z < 15 else 0)) for y, z in s2()]), (-502, [(y + (.6 if z < 15 else 0), z - (4 if z < 15 else 0)) for y, z in s2()])], G, 0), .5, 1, 28))
    p.append(lx(0, -8.6, [(-466, 0), (-466, 17), (-467.4, 18.4), (-473, 20.4), (-502, 20.8), (-502, 0)], H, 72)); p.append(lx(0, -8.6, [(-477, 20.3), (-477, 21.2), (-480, 21.2), (-480, 20.3)], D, 72)); [p.append(axl((-496, 0, -8.6), (0, s * math.cos(a), math.sin(a)), [(19, 1.1), (21.4, 1.1)], K, 10)) for s in (1, -1) for a in (.75, .15)]
    ln(p, T, [(590, 299), (593.4, 329), (330, 327.6), (276, 325)], D, .9); ln(p, T, [(285, 290.4), (505, 290.8)], H, .7); ln(p, T, [(299, 292), (299, 298)], K, .7)
    p += ps([(306.6, 315.8), (330.4, 315.8), (330.4, 321.4), (306.6, 321)], 15, 16.65, M['yel'], .1); p += ps([(331.6, 315.4), (333.6, 315.4), (333.6, 322), (331.6, 322)], 15, 16.7, M['whd'], .1); [p.append(txs('COLD BLOODED', (556, 308.6), (585, 309), 16.5, s, M['whd'], 4, 1)) for s in (1, -1)]
    for q in (pill(296, 296, 296, 312, 6), pill(563, 319.6, 583, 319.8, 7)): ln(p, T, q + q[:1], H, .7)
    return J('Barrel', [q for q in p if q])
def build_clamp():                                                                          # barrel clamp stack, light module and the slotted dark hand guard
    B, B2, G, H, D, K, A, O, W_ = M['vbl'], M['vb3'], M['slg'], M['sl2'], M['gyk'], M['blk'], M['stl2'], M['olk'], M['whd']; p = []
    p.append(pb([(640, 250), (645, 244.4), (691, 244.4), (691, 292), (641, 299)], 17, G, 1.8)); p.append(pb([(690, 245.4), (697, 245), (697, 290), (690, 292)], 16.2, B2, .8)); [scw(p, u, 263.6, 17, 3.5, A) for u in (659.4, 676.8)]
    p.append(xprism([(-15, -24), (15, -24), (15, 24), (-15, 24)], -500, -541, D)); p.append(pb([(638, 335), (690, 335), (690, 362), (640, 362), (637, 350)], 22, G, 1.2)); T = tree(p[-1]); ln(p, T, [(642, 340), (682, 338.6), (684, 343), (683.6, 355), (678, 358.6), (677, 361)], K, .9); ln(p, T, [(642, 340), (640.6, 359)], H, .8); p += ps(pill(676, 345, 676, 349, 3.2), 21, 22.4, K, .1)
    p.append(pb([(638, 362), (691, 361), (691, 376), (675, 376), (666, 386), (638, 386)], 20, H, .8)); p.append(pb([(636, 388), (639, 384), (666, 384.4), (674, 374.4), (691, 374), (691, 428), (682, 437), (642, 437), (637, 431)], 21, B, 1.6)); T = tree(p[-1]); p += ps([(650, 408), (680.6, 408), (681, 429), (677, 433), (651, 433)], 20, 22.2, G, .7); p += ps([(637.6, 407), (647.6, 407), (647.6, 434), (643, 434.4), (638, 430)], 20, 21.7, B, .5); p += [dsc(685.6, 415.4, 21.1, 2.1, .7, s, K, 14) for s in (1, -1)]; ln(p, T, [(639, 384), (666, 384), (674, 374), (690, 374)], A, .9)
    # slotted dark hand guard, blue strip above it
    S1, S2_ = pill(704, 373, 818, 374.6, 8.6), pill(704, 411, 818, 413, 8.6); q = pb([(691, 353), (832, 356), (832, 436), (700, 433.6), (691, 428)], 19, O, 2.4); 
    for z_ in (S1, S2_): q = cut(q, yprism(mx(z_, 19), 15.6, 60, K)); q = cut(q, yprism(mx(z_, 19), -60, -15.6, K))
    p.append(tidy(q)); T = tree(p[-1]); [ln(p, T, z_ + z_[:1], M['olh'], .9) for z_ in (pill(704, 373, 818, 374.6, 10), pill(704, 411, 818, 413, 10))]; p.append(pb([(694, 341), (838, 343), (838, 355), (694, 353)], 18, B2, .7)); p += ps([(745, 343), (751, 343), (757, 353), (740, 353)], 17, 18.5, M['rst'], .1)
    rr = random.Random(5)
    for _ in range(46): u = rr.uniform(704, 800); v = rr.uniform(382, 402) if rr.random() < .7 else rr.uniform(357, 366); ln(p, T, [(u, v), (u + rr.uniform(-1.6, 1.6), min(404, v + rr.uniform(3, 11)))], M['olh'], .28, .08, 2)
    for i in range(5): x = -552 - i * 17; p.append(bevel(hull([(x, 9, -69), (x - 9, 9, -69), (x, 8, -74.6), (x - 9, 8, -74.6)], D), .6, 1, 24))
    # light module
    q = pb([(570, 367), (574, 364.4), (590, 363.6), (590, 361.8), (637, 362), (637, 433), (612, 433), (605, 430), (578, 429), (573, 424), (572, 404), (570, 398)], 13, M['blp'], 2.2); p.append(q); T = tree(p[-1]); p += ps([(572, 367), (617, 367), (618, 374), (610, 386), (602, 395), (600, 406), (573, 404)], 12, 13.8, M['blp'], .8); p += knurl([(575, 407), (598, 407), (599, 426), (577, 426)], 13, D, 5.2, 1.0); ln(p, T, [(602, 405), (605, 422)], K, 1); ln(p, T, [(620, 368), (620, 424)], K, 1.8); p.append(xprism([(-10, -72), (10, -72), (10, -38), (-10, -38)], -486, -510, D)); p.append(lx(0, -56, [(-449, 0), (-449, 8), (-451, 9.4), (-474, 9.4), (-474, 0)], D, 32)); p.append(lx(0, -56, [(-448.6, 0), (-448.6, 7), (-452, 7), (-452, 0)], M['blp'], 32))
    return J('Clamp', [q for q in p if q])
def build_canopy():                                                                         # faceted blue armour: rear roof, two raking arms, front jaws
    B, BL, B2, G, H, D, K, A, W_ = M['vbl'], M['vbh'], M['vb3'], M['slg'], M['sl2'], M['gyk'], M['blk'], M['stl2'], M['whd']; p = []
    ed = lambda q, dz: [q[0], q[1], q[2] - dz]
    RF = [V3(832, 235.4, 14), V3(888, 254.6, 24), V3(1058, 251.6, 24), V3(1046, 230.4, 10), V3(880, 230.4, 8)]; q = hull([tuple(a) for a in RF] + [tuple(ed(a, 3.4)) for a in RF[1:3]] + [(RF[0][0], 12, 40), (RF[3][0], 8, 40)], B); p.append(bevel(q, .5, 1, 24)); RF_ = p[-1]; p.append(bevel(hull([(-672, 22.6, 36.6), (-786, 22.6, 38), (-672, 21, 33), (-786, 21, 34)], B2), .4, 1, 24))
    p.append(bevel(hull([V3(808, 236, 9), V3(832, 233, 10), V3(814, 250, 16), V3(786, 260, 15), V3(804, 234.6, 5), (-625, 8, 36), (-640, 14, 38)], G), .5, 1, 24)); p += [txs('VX-114 SBR', (934, 246.6), (987, 246.6), 20, s, W_, 7, 1) for s in ()]
    # raking arms
    PL = ((718, 310, 27), (888, 254.4, 24), (692, 291, 14)); TP = [onpl(PL, q) for q in ((826, 243), (836, 238), (716, 303), (694, 300))]; BT = [V3(*q) for q in PL]; BT = [(x, y - 1, z - 3.6) for x, y, z in BT]
    p += [bevel(hull3([(x, s * y, z) for x, y, z in [V3(*q) for q in list(PL) + TP] + BT + [(V3(*TP[1])[0], TP[1][2] - 2, V3(*TP[1])[2] - 4)]], BL), .5, 1, 24) for s in (1, -1)]; p += hp([(719, 312.6, 26), (886, 258.6, 23), (886, 263, 21), (720, 319, 22), (724, 316, 16), (880, 262, 14)], B2, .3)
    # front jaws
    p += hp([(645, 300, 20), (660, 292, 14), (692, 290.6, 14), (716, 304, 27), (640, 309, 27), (640, 303, 25), (718, 309, 27), (650, 306, 14)], BL, .5)
    for s in (1, -1):
        L = [V3(*q) for q in ((640, 309.4, 27), (717, 309.4, 27), (712, 327, 27), (639, 327, 27), (640, 337, 22), (717, 337.6, 22), (640, 309.4, 14), (717, 309.4, 14), (640, 337, 14), (717, 337, 14))]; o = hull3([(x, s * y, z) for x, y, z in L], G); zc_ = V3(674, 317.6, 27); o = cut(o, yprism(mx(pill(649, 317.4, 699, 317.6, 7.2), 27), min(s * 24, s * 60), max(s * 24, s * 60), K)); p.append(bevel(tidy(o), .5, 1, 24))
    p += ps(pill(649, 317.4, 699, 317.6, 7.2), 18, 24.6, D, .1); p += hp([(712, 314, 26.6), (719, 312, 26), (718, 334, 21), (713, 327, 26.6), (712, 318, 20), (718, 334, 18)], B2, .2)
    # rear cheek plate of the canopy
    CP = [(1031, 258), (1060, 256), (1078, 277), (1078, 304), (1031, 304)]; p.append(pb(CP, 23, B, 1.2)); T = tree(p[-1]); ln(p, T, [(1061, 259), (1076, 278), (1076, 302)], M['vbh'], .9); p += [txs('VX-9', (1036, 270), (1049, 269.6), 23.1, s, W_, 4, 1) for s in (1, -1)] + [txs('SPITFANG', (1036, 274.6), (1050, 274.2), 23.1, s, W_, 2.6, 1) for s in (1, -1)]
    RB = bvh(RF_); p += [drape(txs('VX-114 SBR', (934, 247), (987, 247), 19, s, W_, 9.6, 1), RB, s) for s in (1, -1)]
    # tie rod under the arms
    p.append(lx(0, 33.4, [(-534, 0), (-534, 8.2), (-543, 8.2), (-543, 9.6), (-566, 9.6), (-566, 7.6), (-636, 7.6), (-636, 0)], D, 40)); p.append(lx(0, 33.4, [(-567, 0), (-567, 8.3), (-606, 8.3), (-606, 0)], A, 40)); p += [txs('KEEP COILED', (729, 263), (765, 263), 7.9, s, W_, 4, 1) for s in ()]
    return J('Canopy', [q for q in p if q])
def build_plate():                                                                          # grey skeleton side plates over the dark action core
    G, H, D, K, A, W_ = M['slg'], M['sl2'], M['gyk'], M['blk'], M['stl2'], M['whd']; p = []
    P = [(718, 316), (790, 293), (790, 303), (834, 304.6), (847, 320), (866, 320), (873, 311), (873, 281), (870, 268), (884, 262), (889, 262), (889, 346), (897, 348), (897, 409), (893, 412), (876, 412), (870, 404), (838, 348), (822, 329.6), (806, 329.6), (803, 340), (720, 337)]
    p += ps(P, 15.4, 21, G, .9); T = tree(join('tp', [q for q in ps(P, 15.4, 21, G, .9)])) if 0 else tree(p[-2]); T1 = tree(p[-1])
    dn = lambda L, m, w: [poly_(p, T, L, 1, m, w), poly_(p, T1, L, -1, m, w)]
    dn([(791, 304), (834, 305.6), (847, 321), (866, 321), (873.6, 312)], A, .8); dn([(722, 336), (802, 338.6)], H, .9); dn([(842, 354), (895, 355)], K, .8); dn([(840, 349), (873, 407)], K, .7); dn([(888, 268), (888, 345)], H, .7)
    p += ps(pill(889, 366, 889, 391, 5.6), 20, 21.3, K, .1); p += ps([(876, 277), (886, 277), (886, 285), (876, 285)], 20, 21.6, H, .4); p += ps([(878, 279), (884, 279), (884, 283), (878, 283)], 20, 21.9, K, .1)
    p += [txs(t_, (787, 312.6 + i * 5), (835, 313 + i * 5), 21.1, s, W_, 3.6, 1) for i, t_ in enumerate(('DO NOT KISS THE SNAKE', 'IT KISSES BACK HARDER')) for s in (1, -1)] + [txs('COILSPRING', (852, 361), (881, 361.4), 21.1, s, W_, 3.4, 1) for s in (1, -1)]
    P2 = [(830, 344), (842, 352), (872, 406), (876, 414), (876, 457), (872, 459), (832, 459), (830, 455)]; p += ps(P2, 13, 19.4, G, .8); Ta, Tb = tree(p[-2]), tree(p[-1]); L = [(834, 393), (864, 393), (866, 398), (866, 444), (862, 449), (835, 449), (834, 393)]; poly_(p, Ta, L, 1, K, .9); poly_(p, Tb, L, -1, K, .9); p += [dsc(868, 455, 19.5, 1.6, .5, s, K, 12) for s in (1, -1)]
    # dark core, spring and barrel nut behind the opening
    p.append(xprism([(-13, -80), (13, -80), (15.6, -60), (15.6, -20), (-15.6, -20), (-15.6, -60)], -636, -676, D)); p.append(xprism([(-15.6, -26), (15.6, -26), (15.6, 6), (8, 14), (-8, 14), (-15.6, 6)], -541, -640, M['drk'])); p.append(lx(0, 4, [(-596, 0), (-596, 14), (-640, 14), (-640, 16.4), (-649, 16.4), (-649, 13), (-680, 13), (-680, 0)], D, 56)); p.append(lx(0, 4, [(-641, 16), (-641.6, 17.4), (-648, 17.4), (-648.6, 16)], A, 56))
    for i in range(7): x = -604 - i * 5; p.append(lx(0, 4, [(x, 13.8), (x - .6, 15), (x - 2.2, 15), (x - 2.8, 13.8)], M['stl'], 48))
    p.append(xprism([(-12, 20), (12, 20), (12, 34), (-12, 34)], -640, -790, D)); p.append(xprism([(-15, -30), (15, -30), (15, -12), (-15, -12)], -640, -766, M['drk'])); p.append(xprism([(-14, 24), (14, 24), (9, 42), (-9, 42)], -640, -790, M['drk'])); return J('Plate', [q for q in p if q])
def build_action():                                                                         # exposed steel canister, top lugs, long receiver tube with port and bolt channel
    B, B2, G, H, D, K, A, S_, W_ = M['vbl'], M['vb3'], M['slg'], M['sl2'], M['gyk'], M['blk'], M['stl2'], M['cns'], M['whd']; p = []; zc = 1.8
    p.append(lx(0, zc, [(-674, 0), (-674, 15.4), (-684, 15.4), (-684, 17), (-696, 17), (-697, 16), (-702, 16), (-702, 0)], D, 72)); o = lx(0, zc, [(-699, 0), (-699, 17.6), (-701, 19.3), (-764, 19.3), (-767, 17.8), (-775, 17.4), (-775, 0)], S_, 96)
    for a, b in ((960, 981), (998.6, 1011)): o = cut(o, yprism(mx([(a, 295), (b, 295), (b, 338), (a, 338)], 19), 15.4, 40, K)); o = cut(o, yprism(mx([(a, 295), (b, 295), (b, 338), (a, 338)], 19), -40, -15.4, K))
    p.append(rnd(o, .5)); [p.append(lx(0, zc, [(x, 19), (x - .4, 19.75), (x - 1.4, 19.75), (x - 1.8, 19)], A, 96)) for x in (-701, -752, -761)]; [p.append(txs(t_, (983, 306 + i * 4.6), (995, 306 + i * 4.6), 19.35, s, W_, h_, 1)) for s in (1, -1) for i, (t_, h_) in enumerate((('HEAT', 3), ('SAFE', 3), ('0X9', 4.4)))]
    for a, b, m, w, v1 in ((892, 903, D, 17, 278), (902, 926, G, 18, 286), (924, 993, B, 17.4, 286), (992, 1003, M['rsg'], 18, 285), (1002, 1018, H, 17.6, 284), (1017, 1032, D, 17, 286)): p.append(pb([(a, 259), (b, 259), (b, v1), (a, v1)], w, m, .8))
    p += ps([(908.6, 257), (921.4, 257), (921.4, 273), (909, 274)], 17, 20, G, .7); p += ps([(996, 257), (1009, 257), (1009, 273), (996, 274)], 17, 20, G, .7); p += [dsc(1022.6, 269, 17.1, 1.5, .6, s, K, 12) for s in (1, -1)]
    # receiver tube
    h = lambda e=0: [(15 - e, 6), (17 - e, 10), (17 - e, 20), (13 - e, 27), (6, 31 - e), (1.6, 31.6 - e)]; o = ploft([(-792, h()), (-915, h()), (-916, h(.6)), (-938, h(.6)), (-940, h(0))], M['rcs'], 0); PT = [(1094, 268), (1246, 268), (1244, 283), (1236, 292), (1100, 292), (1093, 284)]; o = cut(o, yprism(mx(PT, 16), 9, 60, K)); o = cut(o, yprism(mx(PT, 16), -60, -9, K)); p.append(bevel(fl(tidy(o)), .5, 1, 28)); T = tree(p[-1])
    p.append(lx(0, 20.6, [(-800, 0), (-800, 9.6), (-896, 9.6), (-896, 0)], A, 56)); ln(p, T, [(1246, 270), (1243, 285), (1236, 292.6), (1130, 292.4)], M['slh'], .8); ln(p, T, [(1289, 270), (1287, 299)], M['slh'], .8)
    p.append(ploft([(-938, h(.4)), (-1000, h(.4))], G, 0)); p += [txs('UNIT 9-EVE 01', (1337, 284.6), (1384, 284.6), 17, s, W_, 5, 1) for s in ()]
    # bolt channel and steel rail beneath the tube
    p.append(xprism([(-15, -20), (15, -20), (15, 8), (-15, 8)], -776, -944, M['drk'])); p += ps([(1088, 300), (1255, 300), (1266, 306), (1264, 311), (1084, 311), (1080, 304)], 14, 16.8, M['rcs'], .6); p += ps(pill(1112, 315.6, 1164, 315.6, 9), 14, 16.6, G, .7); p += ps([(1170, 311), (1262, 311), (1262, 321), (1172, 321)], 14, 15.8, D, .5); p += ps([(1044, 309), (1090, 309), (1096, 334), (1050, 336)], 13, 15.4, D, .6); p += [dsc(1062, 325, 15.4, 3.6, .8, s, K, 20) for s in (1, -1)]
    # small upper rod with a knurled cap
    p.append(lx(0, 35.4, [(-962, 0), (-962, 7.4), (-1010, 7.4), (-1010, 0)], D, 40)); p.append(lx(0, 35.4, [(-946.4, 0), (-946.4, 5.4), (-948.4, 6.7), (-960, 6.7), (-962, 6), (-962, 0)], D, 40)); p += [one([(-949, 6.6 * math.cos(a), 35.4 + 6.6 * math.sin(a)), (-959.4, 6.6 * math.cos(a), 35.4 + 6.6 * math.sin(a))], .55, K, 5) for a in [k * math.pi / 12 for k in range(24)]]
    return J('Receiver', [q for q in p if q])
def build_chassis():                                                                        # blue chassis: mag well, long rail, trigger housing, stock pocket
    B, BL, B2, G, H, D, K, A, W_ = M['vbl'], M['vbh'], M['vb3'], M['slg'], M['sl2'], M['gyk'], M['blk'], M['stl2'], M['whd']; p = []
    MW = [(900, 350), (917, 344.6), (1007, 344.6), (1031, 369), (1031, 407), (900, 405)]; p.append(pb(MW, 20, B, 1.4)); T = tree(p[-1]); ln(p, T, [(917, 346), (1007, 346), (1030, 370)], M['rsg'], 1.0); ln(p, T, [(902, 398), (1030, 400)], B2, 1.4)
    for u, v in ((917.6, 354), (1000, 353.4)): p += [dsc(u, v, 20.1, r, h_, s, m, 16) for r, h_, m in ((2.4, .5, M['rst']), (1.6, .8, K)) for s in (1, -1)]
    p += ps(pill(915, 381.6, 939, 382, 12), 19, 20.5, K, .2); p += ps(pill(923, 381.6, 938, 382, 7), 19, 22.4, A, .9); p += ps([(910, 376.6), (918, 376.6), (918, 387), (910, 387)], 19, 21.6, D, .6)
    # own mark: twin fangs over a bar
    for a in (979.6, 991.6): p += ps([(a, 364), (a + 5, 364), (a + 5, 376), (a + 2.6, 385), (a, 376)], 19, 20.35, W_, 0)
    p += ps([(972, 371.6), (1004, 371.6), (1004, 376), (972, 376)], 19, 20.36, W_, 0); p += [txs('VENOM', (972, 389.4), (1004, 389.6), 20.1, s, W_, 7.4, 1) for s in (1, -1)]
    CH = [(1010, 346), (1034, 341), (1036, 322), (1043, 322), (1049, 336), (1157, 339), (1178, 321.6), (1290, 322), (1420, 322), (1420, 358), (1290, 357.6), (1135, 354.6), (1031, 353)]; p.append(pb(CH, 19.4, B, 1.2)); T = tree(p[-1]); ln(p, T, [(1037.6, 324), (1043, 324), (1050, 337.6), (1157, 340.4), (1178.6, 323), (1262, 323.4)], BL, .9); ln(p, T, [(1040, 351), (1290, 355), (1412, 356)], B2, 1.2)
    p.append(prof_([(-834, -22), (-985, -20), (-985, -28), (-834, -28)], -12, 12, D)); p += ps([(1300, 356), (1312, 356), (1314, 367), (1302, 366)], 10, 14, D, .5)
    # warning plate with chevrons and code
    p += ps([(1179, 327), (1206, 327), (1206, 352.6), (1179, 352)], 18, 19.6, M['vb4'], .1); p += ps([(1182, 328.4), (1195, 328.4), (1195, 333), (1182, 333)], 18, 19.9, W_, 0); [p.extend(ps([(1198.6, 330 + i * 4), (1205, 326.8 + i * 4), (1205, 329 + i * 4), (1198.6, 332.2 + i * 4)], 18, 19.9, W_, 0)) for i in range(6)]
    for i, (a, b) in enumerate(((1182, 337), (1189, 337), (1182, 344.6), (1189, 344.6))): ln(p, T, [(a, b), (a + 5, b), (a + 5, b + 5.6), (a, b + 5.6), (a, b)] if i != 2 else [(a, b), (a + 5, b + 5.6)], W_, .5, .5)
    p += [txs('FANG 114', (1242, 326.6), (1264, 327), 19.5, s, W_, 3.6, 1) for s in (1, -1)]
    # trigger housing and guard
    HO = rcq([(1058, 366), (1120, 366), (1128, 388), (1118, 404), (1060, 403)], 14, 6); TH = [(1031, 352), (1136, 354), (1136, 414), (1090, 415), (1052, 414), (1036, 392), (1031, 384)]; p.append(tidy(pb(TH, 9.4, B, 1.2, (HO,), 1))); T = tree(p[-1]); ln(p, T, HO + HO[:1], BL, .8); scw(p, 1047.4, 365, 9.4, 3.6, A); scw(p, 1048.6, 418, 9, 3.4, D); p += ps([(1034, 396), (1048, 412), (1058, 412), (1084, 409), (1096, 409), (1082, 420), (1060, 422), (1042, 432), (1034, 424)], 0, 8.6, D, .8)
    LP = [(1036, 428), (1058, 422), (1082, 412), (1092, 411), (1083, 422), (1078, 436), (1064, 444), (1048, 452), (1038, 450)]; p.append(tidy(pb(LP, 5, D, 1, (chk([(1043, 433), (1066, 422.6), (1070, 427), (1070, 433), (1050, 443), (1044, 442)], 1),), 1)))
    # selector plate, checkered patch, long capsule box with its grey bracket
    p += ps([(1270, 306), (1280, 300), (1356, 300), (1356, 342), (1280, 342), (1270, 334)], 18, 22, B, .8); p += [dsc(1276, 316.6, 22.1, 2.6, .9, s, H, 18) for s in (1, -1)]; p += ps([(1292, 301.4), (1331, 301.4), (1331, 342.4), (1292, 342)], 20, 22.6, M['pol'], .5); p += knurl([(1293, 303), (1330, 303), (1330, 341), (1293, 341)], 22.7, M['pol'], 3.6, .8); T0 = p
    CB = [(1354, 300), (1470, 300), (1482, 303), (1490, 312), (1493, 324), (1489, 337), (1480, 344), (1468, 347), (1354, 346)]; p += ps(CB, 18, 27.4, B, 2.2); Ta, Tb = tree(p[-2]), tree(p[-1]); L = [(1357, 307), (1470, 308), (1482, 313)]; poly_(p, Ta, L, 1, BL, 1); poly_(p, Tb, L, -1, BL, 1); L = [(1357, 342.6), (1468, 343.4), (1480, 340)]; poly_(p, Ta, L, 1, M['rsg'], .9); poly_(p, Tb, L, -1, M['rsg'], .9); p += [dsc(1470.6, 327, 27.5, r, h_, s, m, 18) for r, h_, m in ((2.9, .5, A), (2.1, .8, K)) for s in (1, -1)]
    BK = [(1363, 300), (1380, 278), (1385, 276.6), (1468, 276.6), (1473, 300)]; p += ps(BK, 14, 24, G, 1.0); p += ps([(1411, 300), (1416, 284), (1434, 284), (1436, 300)], 20, 24.5, D, .3); p += ps([(1404, 300), (1407, 284), (1413, 284), (1408, 300)], 20, 25.4, H, .5); p += ps([(1434, 284), (1440, 284), (1446, 300), (1438, 300)], 20, 25.4, H, .5)
    return J('Chassis', [q for q in p if q])
def build_mag():                                                                            # broad blue box magazine: sunk windows, seam rib, stepped foot
    B, BL, B2, G, H, D, K, A, W_ = M['vbl'], M['vbh'], M['vb3'], M['slg'], M['sl2'], M['gyk'], M['blk'], M['stl2'], M['whd']; p = []
    P = [(899, 404), (1021, 406), (1021, 440), (1004, 440.6), (1017, 453), (1015, 474), (1029, 514), (1029, 541), (961, 557), (887, 556), (887, 486), (899, 468)]; o = pb(P, 16, B, 2.0)
    WN = [[(929, 467), (946, 467), (945, 499), (923, 498)], [(957, 468), (972, 468), (971, 500.4), (955, 500)]]
    for q in WN: o = bcut(o, rcq(q, 2.6), 16, 13.4, M['mgf'])
    p.append(tidy(o)); T = tree(p[-1]); p += ps([(911.6, 410), (919, 410), (919, 535), (911.6, 535)], 15, 16.7, B, .5); ln(p, T, [(910.4, 411), (910.4, 535)], K, 1.2); ln(p, T, [(920.4, 411), (920.4, 535)], K, 1.0); [ln(p, T, rcq(q, 2.6) + rcq(q, 2.6)[:1], H, .6) for q in WN]
    for q in WN: a, b = q[0][0], q[1][0]; [p.append(dsc(a + 2 + (b - a - 3) * (i % 3) / 2.2, 474 + (i // 3) * 5, 13.3, 1.2, .5, s, K, 8)) for i in range(12) for s in (1, -1)]
    p.append(pb([(877, 420), (881, 416), (900, 410), (900, 470), (888, 488), (876, 465)], 12.6, B2, 1.4)); ln(p, T, [(1000, 443), (1015, 454), (1013, 474), (1027, 515), (1027, 540)], BL, 1.0); ln(p, T, [(903, 412), (1020, 414.6)], A, .9); ln(p, T, [(899, 468), (889, 487)], BL, .9)
    p.append(pb([(885, 535), (889, 533.4), (943, 539), (959, 553.6), (959, 561), (890, 557), (884, 552)], 18, B, 1.0)); T3 = tree(p[-1]); ln(p, T3, [(888, 536.6), (942, 541), (957, 555)], BL, .8); p += [txs('5 RDS .338 MAMBA', (890, 543.4), (941, 546.6), 18.1, s, W_, 4, 1) for s in (1, -1)]
    for u, v, r in ((940, 420, 4.0), (928.6, 434, 2.4), (928.4, 511.6, 2.4)): p += [dsc(u, v, 16.1, r_, h_, s, m, 24) for r_, h_, m in ((r, .4, H if r > 3 else B2), (r * .74, .7, D if r > 3 else K), (r * .4, .9, H if r > 3 else K)) for s in (1, -1)]
    [p.append(txs('SERPENT', (927, 453.6), (988, 455), 16.1, s, M['sil'], 13.4, 1)) for s in (1, -1)]
    rr = random.Random(11)
    for _ in range(26): u = rr.choice((rr.uniform(972, 984), rr.uniform(1008, 1018), rr.uniform(925, 1000))); v = rr.uniform(508, 535); p += ps([(u, v), (u + rr.uniform(.6, 2.2), v - rr.uniform(0, 1)), (u + rr.uniform(.6, 2), v + rr.uniform(.6, 1.6))], 15.4, 16.12, M['rst'], 0)
    for i in range(3): p.append(axl((-690 + i * 0 - 8, 0, -58 + i * 0 + 6 - i * 7), (-1, 0, 0), [(0, 1.6), (12, 3.2), (16, 6.2), (52, 6.6), (52, 5.2)], M['brs2'], 20)) if i == 0 else None
    return J('Mag', [q for q in p if q])
def build_trigger():
    G, D = M['pol'], M['gyk']; L = [(1086, 364), (1120, 364), (1127, 378), (1126, 392), (1115, 394), (1109, 404), (1101, 405), (1104, 392), (1102, 380), (1096, 372), (1087, 370)]; p = [pb(L, 5.4, G, 1.2)]; p += ps([(1110, 368), (1120, 372), (1124, 382), (1118, 390), (1112, 380)], 4, 6.0, D, .4); p += [dsc(1116, 389, 6.1, 1.6, .6, s, M['blk'], 12) for s in (1, -1)]; return J('Trigger', [q for q in p if q])
def build_bolt():                                                                           # turned-down bolt handle on the near side
    D, A, G, K = M['gyk'], M['stl2'], M['pol'], M['blk']; c = (V3(1100, 319, 16)[0], 14, V3(1100, 319, 16)[2]); e = V3(1082, 321, 50); d = tuple(b - a for a, b in zip(c, e)); L = math.sqrt(sum(q * q for q in d)); p = [axl(c, d, [(0, 9.4), (5, 9.4), (7, 8.4), (11, 6), (L - 14, 5), (L - 12, 6.8), (L - 9, 7.4), (L - 2, 7.4), (L - .6, 6.6), (L, 5.4)], D, 36), axl(tuple(a + b * .985 for a, b in zip(c, d)), d, [(0, 5.8), (1.6, 5.8), (2, 5.2)], M['slh'], 36)]
    p.append(lx(0, 20.6, [(-800, 0), (-800, 9.9), (-822, 9.9), (-822, 0)], A, 40)); p.append(axl((c[0], 4, c[2] + 4), (0, 1, -.2), [(0, 6), (12, 6)], D, 20)); return J('Bolt', [q for q in p if q])
def build_scope():                                                                          # big armoured scope: tapered bell under a blue cover, turret block, ribbed ring, glowing eyepiece
    B, BL, B2, G, H, D, K, A, C, GL = M['vbl'], M['vbh'], M['vb3'], M['scp'], M['sl2'], M['gyk'], M['blk'], M['stl2'], M['cya'], M['lens']; p = []; z = SZ
    p.append(lx(0, z, [(-594, 34.4), (-594, 36), (-596, 37.6), (-601, 38.2), (-636, 38.2), (-650, 34.6), (-680, 26), (-702, 25.6), (-702, 20), (-660, 22), (-610, 34.4), (-594, 34.4)], G, 112)); p.append(lx(0, z, [(-600, 38.0), (-600.4, 38.7), (-601.4, 38.7), (-601.8, 38.0)], M['rst'], 112)); p.append(lx(0, z, [(-634, 38), (-634.4, 38.6), (-635.4, 38.6), (-636, 38)], D, 112)); p.append(lx(0, z, [(-680, 25.8), (-680.4, 26.5), (-681.4, 26.5), (-682, 25.6)], D, 96))
    GPN.append(lx(0, z, [(-603, 0), (-601.6, 20), (-600.6, 34.4), (-602, 34.4), (-603.4, 20), (-604.4, 0)], GL, 72)); GLW.append(lx(0, z, [(-598, 33.6), (-598, 34.5), (-599.6, 34.5), (-599.6, 33.6), (-598, 33.6)], C, 96)); p.append(lx(0, z, [(-612, 0), (-612, 33), (-614, 33), (-614, 0)], K, 48)); [GLW.append(q) for q in arc_(-597, -601, 38.75, -28, 14, C, z, 16, .8) + arc_(-600.8, -604.6, 38.75, -19, 7, C, z, 12, .8)]
    # blue cover, cut to the traced outline
    R_ = 39.6; o = lx(0, z, [(-590, 38.2), (-591, 38.8), (-594, R_), (-716, R_), (-724, 38), (-730, 33), (-731, 31), (-724, 31), (-716, 37.3), (-640, 38.2), (-590, 38.2)], B, 128); OL = [cyR(u, v, R_) for u, v in ((776, 133), (801, 157), (827, 158.6), (885, 183), (912, 181), (918, 165), (926, 149.6), (962, 141.6))] + [(-716, 104), (-728, 102), (-740, 104), (-740, 150), (-597, 150), (-596, 131)]; o = cut(o, yprism(OL, -60, 60, B), op='INTERSECT')
    for u in (794, 804, 814): a, b = cyR(u, 116, R_), cyR(u - 6.6, 129, R_); d_ = Vector((b[0] - a[0], b[1] - a[1])); n_ = Vector((-d_[1], d_[0])).normalized() * 1.7; SL = [(a[0] + n_[0], a[1] + n_[1]), (b[0] + n_[0], b[1] + n_[1]), (b[0] - n_[0], b[1] - n_[1]), (a[0] - n_[0], a[1] - n_[1])]; o = cut(o, yprism(SL, -60, 60, K))
    p.append(rnd(o, .5)); T = tree(p[-1]); ln(p, T, [(829, 131), (826, 157)], BL, .9); ln(p, T, [(973, 112), (966, 126), (962, 139)], BL, .9); ln(p, T, [(778, 136), (801, 158), (827, 159.4), (885, 184), (911, 182), (918, 166), (926, 151), (960, 143)], BL, .7) if 0 else None; ln(p, T, [(868, 114.6), (902, 119)], M['slh'], .5); q = cyR(905.6, 173.4, R_); [p.append(axl((q[0], s * (math.sqrt(R_ ** 2 - (q[1] - z) ** 2) - 2), q[1]), (0, s, (q[1] - z) / 40), [(0, r), (h_, r)], m, 20)) for s in (1, -1) for r, h_, m in ((3.4, 2.4, K), (2.7, 3.0, H), (1.3, 3.2, K))]
    # sunshade fin
    q = prof_([V3(u, v, 9)[::2] for u, v in ((766, 99), (822, 97), (838, 107.6), (834, 114), (781, 116), (766, 105.6))], -9, 9, G); q = cut(q, prof_([V3(u, v, 9)[::2] for u, v in ((791, 102), (811, 102), (811, 106.4), (789, 106.4))], -30, 30, K)); p.append(rnd(q, .8))
    # mount ring and turret block
    p.append(lx(0, z, [(-698, 24), (-698, 28.4), (-700, 29.6), (-722, 29.6), (-724, 28.4), (-724, 24), (-698, 24)], D, 96)); p.append(lx(0, z, [(-722, 0), (-722, 31.6), (-726, 32.4), (-732, 31), (-735, 27), (-735, 0)], K, 96)); q = xprism([(y, z + w) for y, w in ((-27, -12), (-14, -27), (14, -27), (27, -12), (27, 12), (14, 27.6), (-14, 27.6), (-27, 12))], -738, -778, G); p.append(bevel(q, 2.2, 1, 24)); p.append(lx(0, z, [(-730, 0), (-730, 24), (-740, 27.4), (-776, 27.4), (-787, 22.4), (-787, 0)], G, 96))
    p.append(lx(0, z, [(-785, 0), (-785, 21.6), (-822, 21.6), (-824, 22.4), (-827, 25), (-829, 25.7), (-872, 25.7), (-872, 0)], G, 96)); p.append(lx(0, z, [(-786, 21.4), (-786.6, 22.3), (-788, 22.3), (-788.6, 21.4)], D, 96)); p.append(lx(0, z, [(-831, 25.5), (-831.4, 26.2), (-832.2, 26.2), (-832.6, 25.5)], M['rst'], 96)); [GLW.append(q) for q in [axl((-781.6, s * 23, z - 1), (0, s, 0), [(0, 1.3), (3.4, 1.3), (3.8, .8)], C, 12) for s in (1, -1)]]
    # elevation drum
    x = -763; Z_ = lambda L, m, n=48: p.append(axl((x, 0, z), (0, 0, 1), L, m, n)); Z_([(20, 16.4), (30, 16.4), (34.6, 15.6)], H); Z_([(32.6, 16.6), (33.4, 18.2), (37.4, 18.2), (38.6, 17), (39.2, 14), (39.2, 0)], D); [p.append(one([(x + 18.1 * math.cos(a), 18.1 * math.sin(a), z + 33.6), (x + 18.1 * math.cos(a), 18.1 * math.sin(a), z + 37.2)], .62, K, 5)) for a in [k * math.pi / 22 for k in range(44)]]; [p.append(one([(x + 16.4 * math.cos(a), 16.4 * math.sin(a), z + 29.6), (x + 16.4 * math.cos(a), 16.4 * math.sin(a), z + 32.4)], .26, M['whd'], 4)) for a in [k * math.pi / 16 for k in range(32)]]
    # windage drums each side
    for s in (1, -1):
        Y_ = lambda L, m, n=48: p.append(axl((x, 0, z), (0, s, 0), L, m, n)); Y_([(24, 16.6), (28.6, 16.6), (30, 15.4)], M['bzl']); Y_([(28, 14.6), (38, 14.6), (39, 13.8)], D); Y_([(38, 13.2), (41, 12.6), (41.6, 11.4), (41.6, 0)], G); [p.append(one([(x + 14.6 * math.cos(a), s * 30, z + 14.6 * math.sin(a)), (x + 14.6 * math.cos(a), s * 38, z + 14.6 * math.sin(a))], .5, K, 5)) for a in [k * math.pi / 18 for k in range(36)]]; p.append(bevel(yprism([(x + 6.4, z + 8), (x + 8.2, z + 6.4), (x - 6.4, z - 9), (x - 8.2, z - 7.4)], min(s * 41, s * 42.2), max(s * 41, s * 42.2), K), .3, 1, 24)); [p.append(one([(x + 10.2 * math.cos(a0 + i * .12), s * 41.7, z + 10.2 * math.sin(a0 + i * .12)) for i in range(7)], .22, M['whd'], 4)) for a0 in (.3, 3.4)]
    # illumination dial at an angle
    d = (0, .6, .8); c = (V3(1180, 122, 17)[0], 0, z); Q_ = lambda L, m, n=40, l=p: l.append(axl(c, d, L, m, n)); Q_([(20, 11.6), (29, 11.6)], D); Q_([(25, 13.4), (26, 14.6), (31, 14.6), (32.4, 13.4), (32.4, 0)], M['blp']); Q_([(32.2, 9.4), (32.9, 9.4), (32.9, 0)], G); d_ = Vector(d); e_, f_ = Vector((1, 0, 0)), Vector(d).cross(Vector((1, 0, 0))); GLW.append(one([tuple(Vector(c) + d_ * 32.7 + (e_ * math.cos(a) + f_ * math.sin(a)) * 10.8) for a in [k * math.pi / 18 for k in range(37)]], .75, C, 6)); [p.append(axl(tuple(Vector(c) + d_ * 25.6 + (e_ * math.cos(a) + f_ * math.sin(a)) * 14.3), d, [(0, .8), (5.4, .8)], K, 6)) for a in [k * math.pi / 15 for k in range(30)]]
    p += hp([(1142, 133, 18), (1160, 133, 18), (1160, 158.6, 25.4), (1142, 158.6, 25.4), (1142, 158.6, 20), (1160, 135, 12), (1142, 135, 12), (1160, 158.6, 20)], G, .5); p += hp([(1187, 133, 18), (1204, 133, 18), (1204, 158.6, 25.4), (1186, 158.6, 25.4), (1186, 158.6, 20), (1204, 135, 12), (1187, 135, 12), (1204, 158.6, 20)], G, .5)
    # ribbed focus ring, glow ring, eyepiece
    p.append(lx(0, z, [(-868, 0), (-868, 26.6), (-870, 27.6), (-885, 27.6), (-888, 26), (-889, 24.6), (-889, 18), (-868, 18)], M['blp'], 96)); [p.append(hull3([(xx, r_ * math.cos(a + da), z + r_ * math.sin(a + da)) for xx in (-869.6, -885) for r_, da in ((27, -.07), (27, .07), (28.7, -.05), (28.7, .05))], D)) for a in [k * math.pi / 13 for k in range(26)]]
    GLW.append(lx(0, z, [(-889.2, 20.4), (-889.2, 24.8), (-890.6, 25.2), (-892.6, 24), (-892.6, 20.4), (-889.2, 20.4)], C, 96)); p.append(lx(0, z, [(-889, 0), (-889, 20.6), (-893, 20.6), (-894.6, 19), (-900, 19), (-901, 20.8), (-908, 20.8), (-910, 19.4), (-910, 17), (-904, 16), (-904, 0)], M['blp'], 96)); GPN.append(lx(0, z, [(-906.6, 0), (-906, 10), (-904.6, 16.2), (-905.2, 16.2), (-907, 10), (-907.8, 0)], GL, 64)); GLW.append(lx(0, z, [(-904.6, 0), (-904.6, 14.2), (-905.0, 14.2), (-905.0, 0)], C, 64)) if 0 else None; GLW.append(lx(0, z, [(-905.8, 14.4), (-905.8, 16.4), (-906.6, 16.4), (-906.6, 14.4), (-905.8, 14.4)], C, 72))
    OPX['x'] = -905; OPX['c'] = (0, z); print('OPTIC', -905, z); return J('Scope', [q for q in p if q])
def build_mount():                                                                          # scope feet and the dark top rail
    D, K, G, H, A = M['gyk'], M['blk'], M['mtg'], M['sl2'], M['stl2']; p = []
    q = pb([(1074, 196), (1106, 196), (1112, 203), (1139, 243), (1074, 243)], 11.4, G, 1.0); PK = rcq([(1083, 207), (1095, 206), (1111, 236), (1083, 236)], 3.4); q = cut(q, yprism(mx(PK, 11.4), 8, 40, K)); q = cut(q, yprism(mx(PK, 11.4), -40, -8, K)); p.append(tidy(q)); T = tree(p[-1]); ln(p, T, PK + PK[:1], K, .8); ln(p, T, [(1086, 236.8), (1108, 237)], H, .8)
    p.append(pb([(944, 190), (980, 190), (982, 206), (988, 220), (994, 226), (1010, 227), (1026, 234), (930, 236), (943, 229)], 14, G, 1.2)); RL = [(1046, 246), (1054, 241.6), (1182, 241.6), (1194, 246), (1200, 251), (1200, 264), (1190, 267.6), (1066, 267.6)]; p.append(pb(RL, 18.6, D, 1.8)); T = tree(p[-1]); ln(p, T, [(1054, 251), (1186, 251), (1198, 250)], H, .9); p += ps([(1192.6, 255), (1198.6, 255), (1198.6, 263), (1192.6, 264)], 16, 19, K, .3); ln(p, T, [(1186, 252), (1186, 266)], K, 1.2); p.append(pb([(1170, 266), (1213, 266.6), (1222, 272), (1220, 276), (1170, 276)], 13, D, 1.0))
    [p.append(bevel(hull([(x, 11, 54), (x - 5, 11, 54), (x, 9, 58), (x - 5, 9, 58)], D), .5, 1, 24)) for x in [-790 - i * 10 for i in range(0)]]
    return J('Mount', [q for q in p if q])
def build_grip():                                                                           # one-piece polymer thumbhole grip with checkered panels
    R1, R2, D, K = M['pol'], M['pok'], M['gyk'], M['blk']; p = []
    P = [(1134, 366), (1138, 362), (1222, 362), (1222, 366.4), (1211, 368), (1202, 376), (1197.6, 387), (1199, 398), (1231, 451), (1242, 460), (1258, 458), (1290, 442), (1300, 440), (1300, 460), (1380, 462), (1392, 481), (1330, 492), (1250, 508), (1206, 517.6), (1186, 519), (1180, 514), (1181.6, 501), (1163, 462), (1150, 455), (1149.6, 444), (1149, 428), (1142, 411), (1134, 409)]; p.append(pb(P, 13, R1, 4.2, (), 3)); T = tree(p[-1])
    A_ = rcq([(1155, 408), (1168, 399), (1194, 408), (1235, 484), (1212, 502), (1200, 492)], 13, 6); B_ = rcq([(1249, 463), (1282, 446.6), (1295, 465), (1342, 467), (1349, 482), (1268, 498)], 6, 4)
    for L in (A_, B_): p += ps(L, 11, 13.3, R2, .3); ln(p, T, L + L[:1], K, .8, .4); p += knurl([(sum(q[0] for q in L) / len(L) + (u - sum(q[0] for q in L) / len(L)) * .95, sum(q[1] for q in L) / len(L) + (v - sum(q[1] for q in L) / len(L)) * .95) for u, v in L], 13.35, R1, 3.5, .75)
    ln(p, T, [(1290, 444), (1294, 456), (1300, 462)], K, .8); p += [dsc(u, v, 12.8, 1.2, .5, s, K, 10) for u, v in ((1186, 511), (1218, 511)) for s in (1, -1)]; return J('Grip', [q for q in p if q])
def build_stock():                                                                          # blue skeleton stock: round comb, raked strut, layered rear panels, thick ribbed pad
    B, BL, B2, G, H, D, K, A, R1, W_ = M['vbl'], M['vbh'], M['vb3'], M['slg'], M['sl2'], M['gyk'], M['blk'], M['stl2'], M['pad'], M['whd']; p = []
    h = lambda e=0: [(18.4 - e, -21), (20 - e, -18), (20 - e, 26), (17 - e, 36), (11 - e, 43.6), (4, 47.6 - e), (1.4, 47.8 - e)]; o = ploft([(-960, h()), (-1040, h()), (-1043, h(1.4))], B, 0); o = cut(o, yprism([(-940, -60), (-940, 60), (-985, 60), (V3(1411, 241, 4)[0], 49), (V3(1385, 277, 19)[0], 26), (V3(1363, 299, 19)[0], 13), (V3(1363, 299, 19)[0], -60)], -60, 60, K), op='DIFFERENCE') if 0 else o; WE = [(-930, 13), (-968, 13), (-977, 26), (-992, 48.4), (-992, 70), (-930, 70)]; o = cut(o, yprism(WE, -60, 60, K)); p.append(bevel(fl(tidy(o)), .8, 1, 26)); T = tree(p[-1]); ln(p, T, [(1494, 244), (1495, 300)], M['rst'], 1.0); ln(p, T, [(1400, 262), (1388, 277)], M['slh'], .7)
    ST = [(1286, 356), (1415, 357.6), (1416, 378), (1386, 404), (1383, 436), (1366, 457), (1300, 457.6), (1293, 450), (1293, 438), (1330, 396), (1337, 386), (1335, 377), (1326, 369.6), (1286, 367)]; GV = rcq([(1314, 434), (1367, 363), (1395, 361), (1341, 430), (1340, 441), (1315, 441)], 3.4); q = pb(ST, 14.6, B, 1.6); q = bcut(q, GV, 14.6, 12.2, B2); p.append(tidy(q)); T = tree(p[-1]); ln(p, T, GV + GV[:1], K, .8); ln(p, T, [(1294, 438), (1331, 396), (1338, 386)], BL, .8)
    # layered rear panels
    p.append(xprism([(-13, -84), (13, -84), (13, 0), (-13, 0)], -985, -1046, D)); p.append(pb([(1424, 350), (1498, 350), (1498, 371), (1424, 371)], 18.6, B, .8)); p.append(pb([(1422, 374), (1499, 372.6), (1486, 388.4), (1417, 387)], 18, B, .7)); p += [dsc(1432.6, 380.4, 18.1, 2.2, .7, s, K, 14) for s in (1, -1)]
    H1 = rcq([(1411, 482.6), (1424, 482.6), (1430, 494), (1417, 494)], 1.4); H2 = rcq([(1441.6, 483), (1476, 483), (1476, 499.6), (1450, 498.6)], 4); RP = [(1502, 371), (1518, 396), (1518, 452), (1498, 479), (1498, 512), (1480, 511.4), (1480, 482), (1364, 479), (1361, 462), (1389, 433), (1390, 416), (1416, 390), (1486, 390.6)]
    SL = pill(1424, 425.6, 1471, 426.4, 13.6); q = pb(RP, 19.6, B, 1.4, (), 1); p.append(tidy(pb([(1396, 476), (1490, 478), (1490, 511.6), (1440, 509), (1434.6, 501), (1411, 500)], 9, B2, 1.0, (H1, H2), 1)));
    q = bcut(q, SL, 19.6, 16.6, M['rsv']); q = bcut(q, [(1378, 451), (1489, 453.6), (1489, 476), (1372, 473)], 19.6, 17.2, B)
    p.append(tidy(q)); T = tree(p[-1]); ln(p, T, SL + SL[:1], A, .8); ln(p, T, [(1390, 441), (1495, 445), (1495, 476)], B2, 1.4); ln(p, T, [(1378, 450), (1489, 452.4), (1490, 476)], BL, .8); ln(p, T, [(1503, 373), (1486.6, 392), (1417, 391.6), (1391.6, 417)], BL, .8); p += ps([(1449.6, 405), (1476, 405.6), (1476, 401), (1478, 401), (1478, 411), (1449.6, 410)], 18.6, 20, K, .2); ln(p, T, [(1450, 411.6), (1477, 412.4)], BL, .7)
    p += [dsc(1427, 401, 19.7, r, h_, s, m, 20) for r, h_, m in ((3.6, .5, H), (2.7, .8, D), (1.4, 1.0, K)) for s in (1, -1)]; p += [dsc(u, v, 19.7, 2.2, .5, s, K, 14) for u, v in ((1501, 457.6), (1487, 495.6)) for s in (1, -1)]; p += [dsc(u, v, 19.6, 1.3, .8, s, D, 10) for u, v in ((1501, 457.6), (1487, 495.6)) for s in (1, -1)]
    # butt pad
    PD = [(1501, 242), (1507, 236.6), (1540, 234.6), (1556, 241), (1563.6, 255), (1562.6, 280), (1550, 345), (1546, 398), (1549, 440), (1548.6, 495), (1541, 507), (1529, 516), (1498, 514), (1498, 480.6), (1520, 453), (1520, 396), (1500, 367), (1498, 330)]; p.append(pb(PD, 19.6, R1, 5.0, (), 3)); T = tree(p[-1]); ln(p, T, [(1501, 246), (1498.6, 330), (1500, 366)], K, 1.6)
    bk = [V3(u, v, 0) for u, v in ((1564, 290), (1558, 320), (1552, 350), (1549, 380), (1548, 410), (1550, 440), (1550.6, 470))]
    for i in range(17):
        v = 294 + i * 10.4; f = (v - 290) / 30; k = min(5, int(f)); u = [1564, 1558, 1552, 1549, 1548, 1550, 1550.6]; uu = u[k] + (u[k + 1] - u[k]) * (f - k); a = V3(uu + 4.6, v, 0); p.append(bevel(hull([(a[0] + 9, 16.6, a[2] + 2.5), (a[0] + .8, 15.4, a[2] + 2.3), (a[0], 13, a[2] + 1.6), (a[0] + 9, 16.6, a[2] - 2.5), (a[0] + .8, 15.4, a[2] - 2.3), (a[0], 13, a[2] - 1.6)], M['pad']), .7, 1, 24))
    # rust blooms along the pad seam and capsule box
    rr = random.Random(3)
    for _ in range(60):
        u, v = 1497 - abs(rr.gauss(0, 7)), rr.uniform(248, 344); y = 20; z_ = V3(u, v, 20)[2]
        if z_ > 26: continue
        w = rr.uniform(.4, 1.7); p += ps([(u - w, v), (u, v - w * 1.3), (u + w, v), (u, v + w * 1.2)], 19, 20.12, M['rst'] if rr.random() < .6 else M['rsg'], 0)
    return J('Stock', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('vsx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101300 + i, **k)
    energy('cya', '#00b4aa', 1.0)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('vsx_frs_gls', '#3a98aa', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Barrel', build_barrel), ('Clamp', build_clamp), ('Canopy', build_canopy), ('Plate', build_plate), ('Receiver', build_action), ('Chassis', build_chassis), ('Mag', build_mag), ('Trigger', build_trigger), ('Bolt', build_bolt), ('Scope', build_scope), ('Mount', build_mount), ('Grip', build_grip), ('Stock', build_stock)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1184, 450, 0); pr('TRIG', 1108, 388, 0); pr('FORE', 765, 425, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'VEIST SERPENT', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(1108, 366, 0)), 'Mag': at3(*V3(955, 430, 0)), 'Bolt': at3(*V3(1100, 319, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
