# AZAZEL twin-drum void grenade launcher (game id azz, build id azx). Traced through its solved photo camera, on Rare Grade/Azazel.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (violet streaks, reticle), GlowAlt (magenta streaks, aim dot); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'azx_vp.py'\""))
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
def paints():
    marble('amr', [(.28, '#521c1a'), (.46, '#692522'), (.60, '#732a26'), (.72, '#581d1a'), (.84, '#8a3e36')], (34, 34, 34), 1.0, 2.5, 7); marble('amd', [(.30, '#2c1211'), (.46, '#4a201d'), (.60, '#582824'), (.72, '#36171a'), (.82, '#6c3a33')], (30, 30, 30), 1.1, 2.5, 7)
    marble('amg', [(.30, '#383436'), (.48, '#4c4648'), (.62, '#585052'), (.78, '#6e6668')], (40, 40, 40), 1.1, 2.5, 7); marble('amn', [(.30, '#161c20'), (.48, '#263037'), (.62, '#2f3a42'), (.78, '#46545e')], (28, 28, 28), 1.2, 2.5, 7); marble('amt', [(.30, '#1a3236'), (.48, '#2a4a4e'), (.62, '#345a5e'), (.80, '#4c7678')], (26, 26, 26), 1.2, 2.5, 7)
    marble('apu', [(.28, '#3c0678'), (.45, '#7410c8'), (.58, '#981cf0'), (.70, '#4c0a94'), (.82, '#c050ff')], (60, 60, 60), 1.8, 3, 7); marble('amj', [(.28, '#6a0848'), (.45, '#c41468'), (.58, '#f02a80'), (.70, '#7a1080'), (.82, '#ff70b8')], (60, 60, 60), 1.8, 3, 7)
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
xs_ = lambda u: -(u - 412) * 1.5                                                              # turnaround sheet px -> mm (1.5 mm per px)
zs_ = lambda u, v: (242.5 - v) * 1.5
XX = lambda u: -(u - 412) * 1.5
ZZ = lambda v: (242.5 - v) * 1.5
def ph(L, Y): return [tuple(CAM.proj(XX(u), Y, ZZ(v))[:2]) for u, v in L]                       # sheet px -> photo px on a wall at half width Y
def etch(p, T, L, w=.75, n=0): L = [tuple(q) for q in spl_(L, n)] if n else L; ln(p, T, L, M['amk'], w, .07, 14); ln(p, T, [(u, v + 1.25) for u, v in L], M['aml'], w * .42, .06, 14)
def ls(p, T, L, Y, m=None, w=.4, n=0): L = [tuple(q) for q in spl_(L, n)] if n else L; ln(p, T, ph(L, Y), m or M['amk'], w, .1)
def pq(L, y0, y1, m, H=(), b=.8):                                                             # photo-traced plate with real through holes, one each flank
    out = []
    for s in (1, -1):
        o = prof_([q2(u, v, y1) for u, v in L], s * y0, s * y1, m)
        if H: o = cut(o, *[prof_([q2(u, v, y1) for u, v in h], -90, 90, M['amk']) for h in H])
        out.append(bevel(tidy(o), b, 1, 24))
    return out
def o8(w, v0, v1, c=.72, k=.2): a, b = ZZ(v0), ZZ(v1); d = b - a; return [(w * c, a), (w, a + d * k), (w, b - d * k), (w * c, b)]   # chamfered half section between two sheet heights (v0 bottom)
def pf(ST, m, b=.9): return bevel(tidy(ploft(ST, m, 0)), b, 1, 24)
def arcp(yc, zc, r0, r1, a0, a1, x0, x1, m, s, b=.6, n=14):                                    # curved wall plate on a drum: angles in deg, 0 = outboard, 90 = up
    A = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]; Q = [(s * (yc + r1 * math.cos(a)), zc + r1 * math.sin(a)) for a in A] + [(s * (yc + r0 * math.cos(a)), zc + r0 * math.sin(a)) for a in A[::-1]]
    o = xprism(Q, x0, x1, m); return bevel(tidy(o), b, 1, 24) if b else o
def rings(p, x, y, z, r, k, st, t, m):                                                       # wound coil: k wires side by side
    for i in range(k): p.append(lx(y, z, [(x - i * st + t * math.cos(a), r + t * math.sin(a)) for a in [2 * math.pi * j / 6 for j in range(7)]], m, 40))
def build_muzzle():                                                                          # square blast frame, see-through side windows, stepped bore
    G, K, S1, L = M['amn'], M['amk'], M['ams'], M['aml']; p = []
    o = ploft([(XX(412.6), o8(17.4, 257, 228, .8, .12)), (XX(414), o8(19.4, 257.8, 227.2, .8, .12)), (XX(420), o8(19.4, 257.8, 227.2, .8, .12)), (XX(422), o8(18.4, 257, 228, .8, .12)), (XX(505), o8(19.6, 256.4, 228.4, .8, .12)), (XX(512), o8(19.6, 256.4, 228.4, .8, .12))], G, 0)
    W = [(422.6, 234), (470, 234), (484, 237.6), (496, 241.8), (484, 247), (470, 250.4), (422.6, 250.4)]
    o = cut(o, prof_([(XX(u), ZZ(v)) for u, v in rcq(W, 1.4, 2)], -60, 60, K)); o = cut(o, lx(0, 0, [(6, 0), (6, 15), (0, 14.4), (-2.6, 11.4), (-50, 11.4), (-50, 0)], K, 40)); o = cut(o, prof_([(XX(423), ZZ(232.6)), (XX(500), ZZ(232.6)), (XX(500), ZZ(252)), (XX(423), ZZ(252))], -14.6, 14.6, K)); o = cut(o, prof_([(XX(421), ZZ(231)), (XX(444), ZZ(231)), (XX(444), 60), (XX(421), 60)], -7.6, 7.6, K))
    p.append(bevel(tidy(o), .8, 1, 24)); T = tree(p[0]); p += both(lambda s: bevel(prof_([(XX(424), ZZ(233.4)), (XX(500), ZZ(233.4)), (XX(500), ZZ(229)), (XX(424), ZZ(229))], s * 15, s * 19.9, M['amd']), .8, 1, 24)); p += both(lambda s: bevel(prof_([(XX(424), ZZ(256)), (XX(500), ZZ(256)), (XX(500), ZZ(251.2)), (XX(424), ZZ(251.2))], s * 15, s * 19.9, M['amd']), .8, 1, 24)); p.append(lx(0, 0, [(-3, 11.2), (-3, 13), (-8, 13.4), (-20, 13.4), (-20, 11.2), (-3, 11.2)], S1, 40)); p.append(bevel(prof_([(XX(497), ZZ(233)), (XX(508), ZZ(233)), (XX(508), ZZ(252)), (XX(497), ZZ(252))], -15, 15, K), .4, 1, 24))
    p += both(lambda s: bevel(prof_([(XX(431), ZZ(228.6)), (XX(446), ZZ(228.6)), (XX(446), ZZ(226)), (XX(431), ZZ(226))], s * 9, s * 13, K), .5, 1, 24)); p += both(lambda s: bevel(prof_([(XX(424), ZZ(229.4)), (XX(511), ZZ(229.4)), (XX(511), ZZ(227.4)), (XX(424), ZZ(227.4))], s * 13.4, s * 18.4, M['amc']), .5, 1, 24))
    for a in ([(470, 251.8), (486, 248.4), (498, 242)], [(421.4, 230), (421.4, 255)]): ls(p, T, a, 19, M['aml'], .35)
    [scs(p, *ph([(u, v)], 20.6)[0], 20.4, 1.3) for u, v in ((419, 231), (419, 254), (501, 233), (501, 252))]; return JS('Muzzle', -1.6, 1.8, [q for q in p if q])
def build_housing():                                                                         # rifled housing: pale top strip, red bands, long steel side bar, keel with spur
    G, D, K, R_, S1, L, C = M['amn'], M['amd'], M['amk'], M['amr'], M['ams'], M['aml'], M['amc']; p = []
    H = lambda k=1.0: [(9 * k, ZZ(267)), (15 * k, ZZ(262)), (16.6 * k, ZZ(256)), (19 * k, ZZ(254.6)), (19 * k, ZZ(230)), (17 * k, ZZ(228)), (0, ZZ(228))]; p.append(pf([(XX(505), H(.96)), (XX(508), H()), (XX(632), H()), (XX(636), H(.96))], D, .9)); T = tree(p[0])
    for a, b in ((512, 580), (581.5, 612), (613.5, 634)): p += both(lambda s: bevel(prof_([(XX(a), ZZ(237.4)), (XX(b), ZZ(237.4)), (XX(b), ZZ(229.4)), (XX(a), ZZ(229.4))], s * 17, s * 21.6, R_), 1.3, 1, 24)); p += both(lambda s: bevel(prof_([(XX(a), ZZ(255.6)), (XX(b), ZZ(255.6)), (XX(b), ZZ(248.4)), (XX(a), ZZ(248.4))], s * 17, s * 21.6, R_), 1.2, 1, 24)); p += both(lambda s: bevel(prof_([(XX(a), ZZ(229.6)), (XX(b), ZZ(229.6)), (XX(b), ZZ(227.4)), (XX(a), ZZ(227.4))], s * 11, s * 19.6, C), .6, 1, 24))
    p += pq([(258, 359), (470, 338.6), (493.6, 325), (493, 372), (473, 361), (258, 380)], 19, 23.6, G, b=1.0); TB = tree(p[-2]); [scs(p, u, v, 23.6, 1.2) for u, v in ((262, 374),)]; ln(p, TB, [(261, 362), (470, 341)], L, .35); [scs(p, *ph([(u, v)], 21.6)[0], 21.5, 1.0) for u, v in ((519, 233), (571, 232.6), (590, 232), (619, 236), (519, 252), (575, 253), (602, 252.6), (625, 252))]
    p += both(lambda s: bevel(prof_([(XX(568), ZZ(233.6)), (XX(575), ZZ(233.6)), (XX(575), ZZ(230)), (XX(568), ZZ(230))], s * 20, s * 22.4, K), .3, 1, 24)); p.append(sb_([(488, 256), (530, 256), (640, 262), (690, 262), (690, 267), (478, 267), (470, 264.4), (466, 267.6), (445, 258.4), (452, 257)], 8.4, D, 1.4)); TK = tree(p[-1]); ls(p, TK, [(500, 262), (680, 264.6)], 8, L, .4)
    p.append(pf([(XX(u), [(14, ZZ(267.6)), (17.6, ZZ(263)), (17.6, ZZ(257)), (13, ZZ(254)), (0, ZZ(254))]) for u in (634, 752)], D, 1.2)); return J('Housing', [q for q in p if q])
CS = [(441, 3.0, 226.2, 1.6, 225.0), (452, 6.0, 226.4, 3.2, 220.4), (463, 8.6, 226.6, 4.6, 216.2), (480, 10.6, 226.6, 5.6, 215.7), (560, 16.6, 226.6, 7.4, 212.9), (640, 22.8, 226.6, 9.2, 210.1), (700, 29.5, 227.6, 10.2, 208.0), (735, 34.4, 230.6, 10.8, 206.8), (790, 37.6, 231.4, 11.4, 204.9), (833, 38.0, 231.4, 11.8, 203.6), (841, 36.4, 231.0, 11.9, 203.5), (856, 31.4, 220.0, 11.9, 203.4), (862, 30.4, 219.0, 11.9, 203.4), (1000, 30.0, 218.8, 11.9, 203.2), (1016, 28.4, 217.0, 11.2, 203.2), (1037, 18.0, 214.2, 6.0, 213.0)]
def build_cover():                                                                           # the great spear shaped top cover, etched, with the coil arch and rear canopy
    R_, D, K, L, G = M['amr'], M['amd'], M['amk'], M['aml'], M['amn']; p = []
    F = lambda wl, vl, wt, vt: [(wl * .9, ZZ(vl)), (wl, ZZ(vl) + 2.2), (wt + (wl - wt) * .06, ZZ(vt) - .9), (wt, ZZ(vt)), (0, ZZ(vt))]
    o = ploft([(XX(u), F(wl, vl, wt, vt)) for u, wl, vl, wt, vt in CS], R_, 0)
    o = cut(o, prof_([(XX(463.6), ZZ(210)), (XX(462.6), ZZ(216.6)), (XX(464.6), ZZ(219.6)), (XX(468), ZZ(219.6)), (XX(471), ZZ(216.6)), (XX(471.6), ZZ(210))], -20, 20, M['ams'])); o = cut(o, eloft([(XX(690), 26, ZZ(262), ZZ(222)), (XX(716), 24, ZZ(262), ZZ(223)), (XX(735), 20, ZZ(262), ZZ(228))], K, 0, 24, .8)); o = bevel(tidy(o), .8, 1, 24); p.append(o); T = tree(o)
    pth = lambda L, w=.4, m=None, n=0: etch(p, T, L, w * 1.75, n) if m is None else ln(p, T, L, m, w, .1)
    pth([(511, 284.6), (508, 278.4), (600, 270.4), (700, 260), (780, 252), (834, 248), (836, 251), (826, 262.6), (780, 265.6), (700, 272.6), (600, 280.4), (511, 284.6)], .5); pth([(511, 292), (600, 287.6), (700, 280), (826, 276), (831, 279), (837, 295), (760, 301), (700, 306.6), (674, 306), (648, 297), (622, 291.4), (660, 289)], .5); pth([(511, 281.6), (560, 277.6)], .4)
    pth([(560, 280), (569, 274), (592, 272.4), (598, 277)], .45); pth([(612, 274.6), (620, 271.4), (628, 273)], .4); pth([(641, 275), (646, 267), (668, 264.4), (675, 268), (666, 273), (641, 275)], .45)
    for a, b in (((697, 273), (709, 260)), ((702, 273), (714, 260)), ((722, 259), (741, 269.4)), ((727, 258), (746, 269)), ((756, 267.6), (770, 253.6)), ((762, 267), (776, 253)), ((782, 252.4), (799, 264.6)), ((787, 252), (804, 264.2)), ((654, 291), (680, 306)), ((688, 288), (714, 305)), ((694, 287.4), (720, 304.6)), ((750, 301), (766, 281)), ((756, 300), (772, 280.6)), ((776, 280.6), (802, 297.6)), ((782, 280), (808, 297))): pth([a, b], .42)
    for c in ((685, 268), (715, 266), (731, 262), (751, 261), (790, 258), (812, 256), (820, 254), (646, 293), (666, 297), (684, 293), (706, 296), (735, 293), (770, 292), (797, 286), (814, 288)):
        r_ = random.Random(int(c[0] * 7)); q = [(c[0] + r_.uniform(-6, 6), c[1] + r_.uniform(-4, 4)) for _ in range(4)]; pth(q[:2], .4); pth(q[1:3], .4); pth([q[3], (q[3][0] + 4, q[3][1] - 1)], .4)
    # rear canopy: engraved swirls
    pth([(858, 247), (893, 244.6), (882, 260), (868, 262), (858, 247)], .45); pth([(896, 243), (960, 239), (1040, 236), (1050, 243), (1036, 252), (960, 256.6), (884, 260.4)], .45); pth([(1060, 237), (1084, 233), (1097, 236.6), (1050, 241)], .4)
    for i in range(5): pth([(864 + i * 3.6, 249 + i * 2.2), (889 - i * 1.4, 247.6 + i * 2.4)], .35)
    for i in range(15): u = 892 + i * 9.6; v = 258.6 - i * .75; pth([(u, v), (u + 1, v - 8), (u + 6, v - 13), (u + 11, v - 12), (u + 9, v - 7)], .42, None, 4); pth([(u + 5, v), (u + 6, v - 5), (u + 10, v - 8)], .36, None, 3)
    for u, v in ((499, 293), (838, 272), (848, 251), (833, 250)): scs(p, u, v, abs(0) + (15.4 if u < 600 else 24.6 if v > 270 else 20.0), 1.6)
    pth([(838, 246), (855, 270), (846, 292)], .5); pth([(511, 296), (640, 294)], .3, L); return JS('Cover', 2.4, 4.0, [q for q in p if q])
def build_panel():                                                                           # armoured side panel with arch front, etched borders and the raised wedge
    R_, D, K, L = M['amr'], M['amd'], M['amk'], M['aml']; p = []
    P = [(704, 225), (718, 227), (731, 232.4), (739, 241), (743, 252), (743.6, 262.4), (841, 262.4), (841, 230.4), (836, 226), (735, 226)]
    for s in (1, -1): o = prof_([(XX(u), ZZ(v)) for u, v in P], s * 25, s * 36, R_); o = cut(o, hull3([(XX(u), s * y, z) for u, y in ((700, 30.5), (700, 60), (762, 60), (762, 36.4)) for z in (-60, 60)], R_)); p.append(bevel(tidy(o), 1.1, 1, 24))
    T = tree(p[0]); pth = lambda L, w=.42, m=None, n=0: etch(p, T, L, w * 1.75, n) if m is None else ln(p, T, L, m, w, .1)
    pth([(680, 318), (735, 311), (770, 309), (752, 318), (700, 338), (688, 330), (680, 318)]); pth([(778, 309), (838, 306.6), (838, 352), (830, 356), (806, 340), (780, 312)]); pth([(700, 356), (776, 352), (786, 358), (704, 368), (700, 356)]); pth([(784, 309), (838, 349)]); pth([(836, 312), (794, 354)], .42); pth([(831, 309), (788, 351)], .42); pth([(800, 354), (815, 333), (830, 355)], .36, None, 3)
    for i in range(6): pth([(690 + i * 8, 319 - i * 1.1), (697 + i * 8, 327 - i * 1.8)], .32)
    p += pq([(718, 341), (722, 338), (772, 323), (774, 326), (774, 352), (770, 355), (722, 349.4), (718, 346)], 34, 38.4, R_, b=1.3); TW = tree(p[-2]); ln(p, TW, [(722, 340.6), (771, 326)], L, .5); [scs(p, u, v, 36, 1.6) for u, v in ((836, 316),)]; pth([(694, 374), (838, 361.6)], .4, L)
    # slanted cooling fins hanging under the panel
    for i in range(9): u = 752 + i * 10.6; p.append(sb_([(u, 260), (u + 5.6, 260), (u + 2.4, 271.6), (u - 3.4, 271.6)], 24, M['amn'], .8))
    p.append(sb_([(744, 258), (842, 258), (842, 262.6), (744, 262.6)], 26, K, .6)); p.append(sb_([(741, 262), (752, 262), (762, 270), (756, 272.6), (742, 270)], 15, K, .8)); return J('Panel', [q for q in p if q])
def build_core():                                                                            # void reactor: violet glass cylinder wound with wire coils, hot bands between
    V, H, B, K, S1 = M['apu'], M['amj'], M['amb'], M['amk'], M['amc']; p = []; ZC = ZZ(243.6); r = 21.0
    p.append(lx(0, ZC, [(XX(622), 0), (XX(622), 19), (XX(624), 20), (XX(676), 20), (XX(676), 0)], V, 48)); p.append(lx(0, ZC, [(XX(676), 0), (XX(676), r), (XX(746), r), (XX(746), 0)], H, 48)); T = tree(p[0])
    xc = [V3(u, 345, 21)[0] for u in (607, 632, 658.6, 683)]
    for x in xc: rings(p, x + 5.2, 0, ZC, 22.6, 5, 2.6, 1.5, B); p.append(lx(0, ZC, [(x + 7.6, 20), (x + 7.6, 22), (x + 6.8, 22.4), (x + 6.8, 20), (x + 7.6, 20)], S1, 40))
    dv = lambda x0, x1, a, w, L_: [L_.append(one([(x, s * 21.2 * math.cos(math.radians(a)), ZC + 21.2 * math.sin(math.radians(a))) for x in (x0, x1)], w, M['cya'] if L_ is GLW else M['red'], 6)) for s in (1, -1)]
    gaps = [(xc[0] + 22, xc[0] + 8), (xc[0] - 7.4, xc[1] + 8), (xc[1] - 7.4, xc[2] + 8), (xc[2] - 7.4, xc[3] + 8)]
    for i, (a, b) in enumerate(gaps):
        for an, w in ((-4, .8), (13, .5), (34, .55), (-34, .3)): dv(a, b, an, w, GLB_ if (i + int(an)) % 3 or i > 1 else GLW)
        for an in (45, -22): dv(a, b, an, .26, GLW)
    for i in range(16): u = 625 + (i * 37) % 46; dv(XX(u), XX(u + 2.6 + i % 3), -40 + (i * 53) % 88, .7, GLW)
    for i in range(3): dv(XX(624), XX(676), (-14, 8, 30)[i], .22, GLW)
    return J('Core', [q for q in p if q])
def build_lattice():                                                                         # arrowhead guard plate, pierced with bars and cross lattice
    R_, L, C = M['amd'], M['aml'], M['amc']; p = []
    O_ = [(493, 349), (538, 312), (590, 311), (599, 318), (592, 326), (589.4, 337), (589.4, 350), (593, 361), (601, 372), (614, 379), (640, 377), (692, 372), (692, 382), (620, 386), (560, 389), (528, 373)]
    H = [[(513, 349), (525, 338.6), (529.6, 340), (529.6, 357.6)], [(534, 340), (538, 333), (579, 331), (579, 334.6), (575, 336)], [(534, 349), (538, 343.6), (579, 341), (579, 344.6), (575, 346)], [(534, 358), (538, 353.6), (579, 350.6), (579, 354), (575, 355.6)], [(550, 322), (554, 314.4), (559, 321.4)], [(557.6, 313), (567, 312.6), (562, 320.4)], [(566, 320.8), (571, 313.4), (576.6, 319.8)], [(574.4, 312.4), (582.4, 312), (579.6, 318.4)], [(581.8, 319.4), (585.6, 313.4), (589.4, 317.6)], [(550, 368.6), (560, 368), (571, 380.6), (567, 382)], [(569, 367.4), (576, 366), (581.4, 372), (576.6, 377.4)], [(581.6, 365.6), (587, 364.6), (592.4, 370.6), (587.6, 375.6)], [(578, 380), (582.6, 377.6), (586, 381), (579, 382)], [(590, 378.6), (594.6, 374), (598.6, 378.6), (593, 380.4)]]
    p += pq(O_, 24.6, 27.4, R_, H, .5); T = tree(p[0]); ln(p, T, [(495.6, 348.4), (538.6, 313.6), (589, 312.4)], C, .55); ln(p, T, [(496, 350.6), (529, 372), (560, 387.4), (619, 384.6)], L, .4); ln(p, T, [(598, 319), (591, 327), (588.4, 337), (588.4, 350), (592, 362), (600, 373), (613, 380.4), (690, 374)], L, .4); ln(p, T, [(540, 326), (588, 322)], L, .4); ln(p, T, [(533, 364), (590, 360.4)], L, .4)
    for u in (497, 545, 595): p += both(lambda s: axl((q2(u, 351, 24)[0], 0, q2(u, 351 if u < 540 else 361, 24)[1]), (0, s, 0), [(0, 0), (0, 2.6), (25.6, 2.6), (25.6, 0)], M['amn'], 10)) if u != 545 else []
    return J('Lattice', [q for q in p if q])
def build_rail():                                                                            # lower launcher tube: nose block, half round red shell, spur keel, clips and top spine
    R_, D, K, G, L, S1, C = M['amr'], M['amd'], M['amk'], M['amn'], M['aml'], M['ams'], M['amc']; p = []
    p.append(pf([(XX(491.6), o8(9, 287.4, 274.6, .8, .16)), (XX(493.4), o8(11, 288.6, 273.4, .8, .14)), (XX(516), o8(11, 288.6, 273.4, .8, .14))], G, .8)); ST = [(5, ZZ(299.6)), (11, ZZ(296)), (13.4, ZZ(290)), (13.4, ZZ(284)), (11.6, ZZ(280)), (0, ZZ(280))]; SR = [(12.6, ZZ(289.6)), (14.4, ZZ(289)), (14.4, ZZ(283.4)), (12.4, ZZ(279.6)), (0, ZZ(279.4))]
    p.append(pf([(XX(u), ST) for u in (560, 872)], D, .9)); p.append(sb_([(512, 280), (580, 280), (580, 299.4), (574, 300), (564, 297.4), (557, 295.8), (555.6, 299), (550, 300.4), (513, 290)], 10, G, 1.2)); p.append(pf([(XX(u), SR) for u in (511.6, 728.6)], R_, .9)); T = tree(p[-1]); p.append(pf([(XX(u), SR) for u in (730, 868)], R_, .9)); T2 = tree(p[-1]); TD = tree(p[1])
    p.append(pf([(XX(u), [(7, ZZ(280)), (7.6, ZZ(273.4)), (6, ZZ(270.4)), (0, ZZ(270.2))]) for u in (636, 846)], K, .6)); p.append(bevel(prof_([(XX(628), ZZ(280)), (XX(644), ZZ(274)), (XX(706), ZZ(273.6)), (XX(706), ZZ(280))], -8, 8, G), .7, 1, 24)); TS = tree(p[-1]); ls(p, TS, [(646, 279), (654, 275.4), (662, 275.4), (662, 279)], 8, L, .4); ls(p, TS, [(668, 276), (690, 276), (694, 279)], 8, L, .4)
    for a, b in ((708, 746), (748, 776), (778, 800), (804, 838)): p.append(bevel(prof_([(XX(a), ZZ(279.6)), (XX(b), ZZ(279.6)), (XX(b), ZZ(274.4)), (XX(a), ZZ(274.4))], -7.4, 7.4, D if a % 4 else G), .7, 1, 24)); T3 = tree(p[-1]); [ls(p, T3, [(q, 276), (q + 3, 276), (q + 3, 278.4), (q, 278.4)], 7.4, L, .35) for q in range(a + 4, b - 6, 9)]
    p.append(sb_([(530, 274.4), (570, 273.6), (570, 281), (530, 281)], 9.4, K, .7)); p.append(sb_([(514.6, 266), (537.6, 266), (537.6, 280), (514.6, 280)], 11.4, K, .9)); p.append(sb_([(518, 279), (533, 279), (533, 285), (518, 285)], 13.8, K, .8)); [scs(p, *ph([(522, 277)], 11.4)[0], 11.3, 1.6)]
    p.append(sb_([(566, 280.4), (569, 274.4), (577, 273.4), (580, 269.6), (618, 269.6), (624, 273.6), (629, 275.6), (627, 280.4)], 10.6, G, .8)); p.append(sb_([(568, 280), (628, 280), (628, 276), (568, 277)], 14.4, M['amg'], .8)); TC = tree(p[-1]); [p.append(sb_([(u, 266), (u + 9, 266), (u + 8, 271), (u + 1, 271)], 7, K, .5)) for u in (580, 593, 604, 612)]
    for u in (585, 606): p.append(sb_([(u - 3, 275), (u + 3, 275), (u + 3, 285), (u + 1.6, 287.4), (u - 1.6, 287.4), (u - 3, 285)], 16, K, .7)); scs(p, *ph([(u - 5, 277)], 14.8)[0], 14.7, 1.3); scs(p, *ph([(u + 8, 277)], 14.8)[0], 14.7, 1.3)
    ls(p, T, [(514, 281), (726, 281)], 14, L, .4); ls(p, T, [(514, 288.6), (726, 288.8)], 14.4, L, .35); ls(p, T2, [(732, 281), (840, 281)], 14, L, .4); ls(p, TD, [(600, 294), (850, 294)], 13, L, .3); scs(p, *ph([(833, 281.4)], 14)[0], 13.6, 1.6)
    p.append(sb_([(838, 268), (884, 268), (892, 292), (886, 304), (872, 300), (838, 297)], 17, K, 1.2)); return JS('Rail', 5, -3.0, [q for q in p if q])
def build_fore():                                                                            # hand stop grip: steel top, red lower, two strap clamps, curved rear fang
    R_, D, K, G, L, S1 = M['amr'], M['amd'], M['amk'], M['amn'], M['aml'], M['ams']; p = []
    for a, b in ((722, 739), (773, 789), (825, 842)): p.append(sb_([(a, 294), (b, 294), (b - 1.4, 302), (a + 1.4, 302)], 9, K, .7))
    p.append(pf([(XX(708), o8(13, 313, 303, .84, .2)), (XX(710.4), o8(15.4, 314, 301, .82, .18)), (XX(858), o8(15.4, 314, 300.4, .82, .18)), (XX(860.4), o8(12, 313, 301.6, .84, .2))], M['amg'], .9)); T = tree(p[-1]); p.append(pf([(XX(708), o8(10.6, 322, 312, .8, .24)), (XX(710.4), o8(14.4, 323.4, 312, .74, .26)), (XX(830), o8(14.4, 323.4, 312, .74, .26))], D, .9)); TR = tree(p[-1]); p.append(pf([(XX(707.4), o8(13.4, 322.4, 302.4, .84, .16)), (XX(711), o8(15.8, 323.8, 300.8, .82, .14)), (XX(716), o8(15.8, 323.8, 300.8, .82, .14))], G, .8))
    p.append(bevel(sb_([(822, 312), (856, 312), (856, 361), (851, 361), (846, 350), (839, 333), (833, 326), (822, 323)], 10.6, D, 0), 1.8, 2, 24)); TF = tree(p[-1]); p.append(sb_([(853, 303), (860, 303), (859.6, 324), (857.6, 324), (856.4, 361.6), (851.4, 361.6), (852, 340), (853, 324)], 11.6, G, .9))
    for u in (733, 815): p.append(sb_([(u - 3.6, 309), (u - 2, 306), (u + 2, 306), (u + 3.6, 309), (u + 4.6, 324.4), (u - 4.6, 324.4)], 17, D, 1.0)); scs(p, *ph([(u, 309)], 17)[0], 16.9, 2.0)
    ls(p, T, [(712, 303.6), (856, 303.2)], 13, M['amc'], .45); ls(p, T, [(712, 311), (850, 311)], 13.6, M['amc'], .35); ls(p, TR, [(718, 315), (822, 315)], 12.2, L, .35); ls(p, TF, [(826, 322.4), (836, 326), (843, 338), (852, 358)], 10.6, L, .4, 3); ls(p, TF, [(850, 316), (849.6, 356)], 10.6, L, .4); return JS('Fore', 5, -0.4, [q for q in p if q])
def horn(p, L, Y, r0, r1, m, s, n=13):                                                       # ridged horn: overlapping tapered segments along a traced curl
    C = [V3(u, v, Y) for u, v in spl_(L, 6)]; C = [Vector((x, s * y, z)) for x, y, z in C]; D_ = [0]
    for a, b in zip(C, C[1:]): D_.append(D_[-1] + (b - a).length)
    at = lambda d: next((C[i] + (C[i + 1] - C[i]) * ((d - D_[i]) / max(1e-6, D_[i + 1] - D_[i])) for i in range(len(C) - 1) if D_[i + 1] >= d), C[-1]); st = D_[-1] / n
    for i in range(n): a, b = at(i * st), at(min(D_[-1], (i + 1) * st)); d = (b - a).normalized(); r = r0 + (r1 - r0) * i / n; t = (b - a).length; p.append(axl(tuple(a), tuple(d), [(-.6, 0), (-.6, r * .9), (t * .3, r), (t * .7, r), (t + .5, r * .88), (t + .5, 0)], m, 9))
def build_ram():                                                                             # ram skull shield: carved plate each side with curled horns
    R_, D, K, L = M['amr'], M['amd'], M['amk'], M['aml']; p = []
    P = [(846, 300), (853, 291), (879, 271), (906, 269.6), (906.6, 416), (884, 420.6), (845.6, 380)]; Q = [q2(u, v, 36) for u, v in P]; cx = sum(q[0] for q in Q) / 7; cz = sum(q[1] for q in Q) / 7; IN = [(cx + (x - cx) * .86, cz + (z - cz) * .92) for x, z in Q]
    for s in (1, -1): o = prof_(Q, s * 24, s * 36.4, R_); o = cut(o, prof_(IN, s * 34.8, s * 60, D)); p.append(bevel(tidy(o), 1.0, 1, 24))
    p.append(prof_([(cx + (x - cx) * .97, cz + (z - cz) * .97) for x, z in Q], -26, 26, K)); T = tree(p[0]); f = lambda L_, w=.55, m=None, n=4: ln(p, T, [tuple(q) for q in spl_(L_, n)] if n else L_, m or R_, w * 1.5, .7, 9)
    p += pq([(880, 308), (886.6, 308), (894, 314), (893, 322), (897, 327), (899, 331), (893, 335), (891, 343), (888.6, 353), (887.6, 365), (888.4, 374), (883.6, 379), (879.4, 376), (880, 365), (877.4, 352), (875, 344), (870, 338), (867, 330), (872, 325), (875, 319), (874.6, 313)], 33.6, 37.6, R_, b=1.1)
    p += pq([(882, 309), (885, 309), (888, 330), (886.4, 352), (885.6, 372), (882.6, 372), (881.4, 352), (879, 330)], 37, 39.4, R_, b=.9); TS = tree(p[-4]); p += pq([(872, 333), (877.6, 336), (879.6, 342), (875, 340)], 37, 38.0, K, b=.2); p += pq([(890, 336), (896, 331.6), (893.6, 338), (889.6, 341.6)], 37, 38.0, K, b=.2); p += pq([(881, 366), (883, 366), (882.6, 371), (881, 371)], 38.6, 39.7, K, b=.1)
    for s in (1, -1): horn(p, [(877, 316), (875, 304), (867, 300.6), (858, 304), (853, 313), (852, 325), (855, 334)], 35.4, 4.7, 3.4, R_, s, 17); horn(p, [(857, 337), (865, 338), (867, 347), (863, 355), (856, 355), (853, 347), (856, 340)], 34.8, 3.1, 1.6, R_, s, 13); horn(p, [(891, 316), (894, 306), (900, 299), (905, 299)], 35.4, 4.6, 3.8, R_, s, 9); horn(p, [(905.6, 324), (903.6, 333), (904, 343), (905.6, 350)], 34.8, 2.9, 2.0, R_, s, 8)
    for i in range(9): f([(867 + i * 3.4, 285 - (4 - abs(i - 4)) * 1.3), (877 + i * 1.7, 306)], .55, R_, 0)
    f([(864, 292), (872, 283), (884, 280), (896, 281), (903, 286)], .7); f([(861, 297), (872, 296), (880, 305)], .5); f([(889, 305), (896, 293), (903, 288)], .5)
    for i in range(5): f([(853 + i * 2.4, 362 + i * 1), (858 + i * 3.4, 374 + i * 1.6), (869 + i * 2.4, 383 + i * 1), (877 + i * 1.2, 398 - i * 1)], .55)
    for i in range(6): f([(903, 358 + i * 9.4), (894 - i * .3, 368 + i * 8), (888, 382 + i * 5)], .5)
    f([(871, 345), (873, 360), (877, 376), (883, 387), (889, 376), (893, 360), (897, 348)], .7); f([(874, 380), (881, 396), (886, 412)], .55); f([(894, 380), (888, 396), (886, 412)], .55); f([(852, 312), (852, 372), (884, 411.6), (901, 409)], .5, L, 0); return J('Ram', [q for q in p if q])
def build_cell():                                                                            # rear void chamber behind the ram plate, seen from above and through the window
    V, H, B, K, S1, C = M['apu'], M['amj'], M['amb'], M['amk'], M['ams'], M['amc']; p = []
    p.append(eloft([(XX(874), 23, ZZ(233.4), ZZ(224.6)), (XX(944), 23, ZZ(233.4), ZZ(224.6))], V, .6, 24, .8)); p.append(eloft([(XX(874), 25.6, ZZ(282), ZZ(235.4)), (XX(944), 25.6, ZZ(282), ZZ(235.4))], V, 0, 32, .72)); p.append(eloft([(XX(874), 25.9, ZZ(244.6), ZZ(236)), (XX(940), 25.9, ZZ(244.6), ZZ(236))], H, 0, 20, .8)); p += both(lambda s: bevel(prof_([(XX(888), ZZ(266)), (XX(934), ZZ(266)), (XX(934), ZZ(261)), (XX(888), ZZ(261))], s * 24, s * 26.2, H), .4, 1, 24))
    for i in range(7): x = XX(940 + i * 2.1); p.append(eloft([(x, 25.4, ZZ(283), ZZ(223)), (x - .8, 27, ZZ(284), ZZ(222)), (x - 1.8, 27, ZZ(284), ZZ(222)), (x - 2.6, 25.4, ZZ(283), ZZ(223))], B, 0, 28, .8))
    p.append(eloft([(XX(874), 26, ZZ(283), ZZ(222)), (XX(884), 26, ZZ(283), ZZ(222))], K, .6, 24, .8)); p.append(sb_([(884, 220.6), (946, 220.6), (955, 223), (958, 232), (954, 232), (950, 226), (884, 223.6)], 16, K, .6))
    for v, w, L_ in ((238.6, .7, GLB_), (241, .5, GLB_), (230, .6, GLW), (227.4, .5, GLW), (263.6, .9, GLB_), (270, .6, GLW), (275.4, .6, GLW), (260.6, .5, GLW), (278, .5, GLB_)): [L_.append(one([(XX(888), s * y_, ZZ(v)), (XX(938), s * y_, ZZ(v))], w, M['cya'] if L_ is GLW else M['red'], 6)) for s in (1, -1) for y_ in [23.0 if v < 233 and v > 226 else 25.2 if v < 239 else 26.0]]
    return J('Cell', [q for q in p if q])
def build_receiver():                                                                        # grey steel chamber frame, red breech plate, dark lower and stock hinge, drum bracket
    R_, D, K, G, L, W_, C, S1, N_ = M['amr'], M['amd'], M['amk'], M['amn'], M['aml'], M['amw'], M['amc'], M['ams'], M['amg']; p = []
    for s in (1, -1):
        o = prof_([(XX(u), ZZ(v)) for u, v in ((880, 250), (964, 250), (964, 285), (954, 285), (888, 287), (880, 296))], s * 25, s * 30.4, N_); o = cut(o, *[prof_([(XX(u), ZZ(v)) for u, v in rcq(q, 1.2, 2)], s * 10, s * 60, K) for q in ([(889.6, 259.6), (930, 259.6), (930, 280.6), (889.6, 280.6)], [(936.6, 267.4), (954, 267.4), (954, 276), (936.6, 276)])]); p.append(bevel(tidy(o), .9, 1, 24))
        o = prof_([(XX(u), ZZ(v)) for u, v in ((880.6, 243.6), (888, 243.6), (890, 242), (912, 242), (915, 244), (932, 243), (936, 240.6), (961, 240), (961, 250), (936, 252), (882, 252.6))], s * 24, s * 32.4, S1); p.append(bevel(tidy(o), 1.0, 1, 24))
    T, TL = tree(p[0]), tree(p[1]); [ls(p, T, L_, 30.4, C, .4) for L_ in ([(888, 281.6), (888, 258.4), (931.4, 258.4), (931.4, 281.6), (888, 281.6)], [(935.4, 277.4), (935.4, 266), (955.4, 266), (955.4, 277.4), (935.4, 277.4)], [(882, 252.6), (936, 251.6), (962, 249.6)])]; ls(p, T, [(960, 254), (960, 282)], 30.4, K, .5); p += [txs('VOID CHAMBER', ph([(890.6, 257)], 30.4)[0], ph([(924, 256.4)], 30.4)[0], 30.4, s, W_, 3.6, 1) for s in (1, -1)]
    p += both(lambda s: bevel(prof_([(XX(937), ZZ(276)), (XX(944), ZZ(276)), (XX(944), ZZ(267.6)), (XX(937), ZZ(267.6))], s * 24, s * 27.6, M['amj']), .3, 1, 24)); p += both(lambda s: bevel(prof_([(XX(945.6), ZZ(276)), (XX(953), ZZ(276)), (XX(953), ZZ(267.6)), (XX(945.6), ZZ(267.6))], s * 24, s * 28.4, K), .3, 1, 24)); p.append(sb_([(878, 250), (888, 250), (888, 296), (878, 298)], 29, G, .9)); p.append(sb_([(955, 222), (1012, 222), (1012, 286), (955, 286)], 19, K, 1)); p.append(sb_([(932, 284), (1048, 280), (1048, 292), (932, 292)], 22, G, 1))
    # red breech plate
    BP = [(961, 243), (1068.6, 242), (1069, 288), (1064, 291.4), (1053, 290.4), (1041.6, 271), (961, 271.4)]
    for s in (1, -1): o = prof_([(XX(u), ZZ(v)) for u, v in BP], s * 20, s * 31, R_); o = cut(o, prof_([(XX(u), ZZ(v)) for u, v in rcq([(999, 252.4), (1041, 252.4), (1041, 262.4), (1036, 264.6), (1002, 264.6), (999, 262)], 1.6, 2)], s * 25.4, s * 60, K)); p.append(bevel(tidy(o), 1.2, 1, 24))
    TB = tree(p[-2]); ls(p, TB, [(998, 251.2), (1042.4, 251.2), (1042.4, 263), (1037, 266), (1001, 266), (998, 263), (998, 251.2)], 31, L, .45); ls(p, TB, [(963, 245), (1066, 244)], 31, L, .45); ls(p, TB, [(1046, 246), (1046, 276)], 31, K, .45); ls(p, TB, [(964, 269.4), (1040, 269.4)], 31, L, .35)
    p += [txs('AZL-GL 40', ph([(967, 252.6)], 31)[0], ph([(995, 251.8)], 31)[0], 31, s, W_, 4.6, 1) for s in (1, -1)] + [txs('UNIT VOID', ph([(967, 267)], 31)[0], ph([(992, 266.4)], 31)[0], 31, s, W_, 4.6, 1) for s in (1, -1)]
    for i in range(3): ls(p, TB, [(1043, 256 + i * 2.2), (1062 - i * 3, 255.4 + i * 2.2)], 31, W_, .42)
    for a in ([(1059.6, 264), (1059.6, 281)], [(1055, 264.6), (1059.6, 268), (1064.4, 264.6)], [(1057, 262), (1062.4, 262)], [(1056.6, 272), (1062.6, 272)], [(1057.6, 277), (1059.6, 281), (1061.6, 277)]): ls(p, TB, a, 31, W_, .55)
    # dark lower
    p.append(sb_([(950, 286), (994, 270), (1044, 271), (1056, 292), (1066, 292), (1068, 295), (1064, 298), (1058, 303.6), (1052, 304), (1044, 306), (1008, 305), (1004, 300), (955, 304), (950, 298)], 16, G, 1.2)); p += sp_([(988, 271), (1043, 271), (1053, 291), (988, 292)], 14, 24, G, 1.1); TG = tree(p[-2]); p += sp_([(993, 272.6), (1021, 272.6), (1018, 286), (1014, 288), (993, 288)], 22, 26.4, N_, .9); p += sp_([(1024, 275), (1040, 275), (1042, 280), (1041, 284), (1036, 286.6), (1028, 286.6), (1023, 281)], 22, 25.4, D, .9); p.append(sb_([(953, 293), (1033, 291), (1030, 298), (1025, 301), (1012, 300), (953, 299)], 19, N_, .9)); TN = tree(p[-1]); ls(p, TN, [(955, 294.6), (1010, 294)], 19, C, .4)
    p += both(lambda s: axl((XX(1029), 0, ZZ(282)), (0, s, 0), [(0, 0), (0, 5.4), (26.4, 5.4), (27, 4.4), (27, 0)], S1, 24)); p += both(lambda s: bevel(prof_([(XX(1026), ZZ(281)), (XX(1035), ZZ(284)), (XX(1034), ZZ(286.6)), (XX(1025), ZZ(284))], s * 25, s * 28.4, K), .5, 1, 24)); p.append(sb_([(1040, 292), (1068, 292), (1064, 299), (1057, 303.4), (1040, 303)], 13, D, .9)); [scs(p, *ph([(u, v)], 24)[0], 24, 1.6) for u, v in ((991, 289), (1048, 288))]
    # drum bracket
    p.append(sb_([(887, 291), (890, 287), (948, 286), (951, 291), (951, 302), (946, 304), (892, 304), (887, 301)], 27, D, 1.3)); TK = tree(p[-1]); p += sp_([(900, 293), (938, 293), (938, 299.4), (900, 299.4)], 25, 27.6, K, .5); ls(p, TK, [(899, 291.6), (939, 291.6), (939, 300.6), (899, 300.6), (899, 291.6)], 27, L, .4); [scs(p, *ph([(u, v)], 27)[0], 27, 1.6) for u, v in ((893, 291), (945, 291))]; p.append(sb_([(890, 302), (948, 302), (946, 312), (893, 312)], 22, K, 1)); return J('Receiver', [q for q in p if q])
def build_toprail():                                                                         # tooth rail on the canopy plus the two rear pillars
    R_, D, K, L, S1 = M['amr'], M['amd'], M['amk'], M['aml'], M['ams']; p = []
    p.append(pf([(XX(810), [(8, ZZ(205)), (8.6, ZZ(204.2)), (6, ZZ(203.8)), (0, ZZ(203.8))]), (XX(820), [(8.6, ZZ(205)), (9.6, ZZ(202.8)), (8, ZZ(201.8)), (0, ZZ(201.8))]), (XX(1008), [(8.6, ZZ(205)), (9.6, ZZ(202.6)), (8, ZZ(201.6)), (0, ZZ(201.6))]), (XX(1015), [(8, ZZ(205)), (8.6, ZZ(204.2)), (6, ZZ(203.6)), (0, ZZ(203.6))])], D, .5))
    for i in range(24): u = 824 + i * 7.6; p.append(pf([(XX(q), [(8.4, ZZ(202.6)), (10.6, ZZ(201.4)), (10.6, ZZ(200.2)), (8.6, ZZ(199.2)), (0, ZZ(199.2))]) for q in (u, u + 4.4)], R_, .5))
    p.append(sb_([(955, 218), (984, 217), (980, 226), (979, 243), (957, 243), (955, 236), (953, 224)], 22, D, 1.0)); p += sp_([(956, 219), (963, 219), (963, 243), (958, 243), (956, 234)], 20, 26.4, R_, .8); p += sp_([(976, 219), (994, 214), (1000, 213), (1000, 216), (990, 219.4), (984, 225), (981, 234), (980.4, 243), (975, 243)], 20, 28.4, R_, .8); [p.extend(sp_([(966.4, v), (973.6, v), (973.6, v + 3.2), (966.4, v + 3.2)], 21, 23.6, S1, .5)) for v in (222, 227.4, 232.6, 238)]; return JS('Toprail', 2, 3.4, [q for q in p if q])
def build_sight():                                                                           # open reflex sight: thin faceted hood, real window, wide clamp base
    R_, D, K, L, S1, GR = M['amr'], M['amd'], M['amk'], M['aml'], M['ams'], M['cya']; p = []; zb, zt = ZZ(191), ZZ(163.4); zc = (zb + zt) / 2 + 1.5; hw = 14.0
    H = lambda w, a, b: [(w * .62, a), (w, a + (b - a) * .42), (w * .97, a + (b - a) * .55), (w * .60, b), (-w * .60, b), (-w * .97, a + (b - a) * .55), (-w, a + (b - a) * .42), (-w * .62, a)]
    A_, B_ = xprism(H(hw, zb, zt), XX(890), XX(916), R_), xprism(H(hw - 2.0, zb + 3.0, zt - 2.0), XX(880), XX(925), K); o = cut(A_, B_); o = cut(o, prof_([(XX(893.8), zt + 4), (XX(900.4), ZZ(192)), (XX(880), ZZ(192)), (XX(880), zt + 4)], -30, 30, R_)); o = cut(o, prof_([(XX(902.6), zt + 4), (XX(907), ZZ(177)), (XX(911), ZZ(185)), (XX(918), ZZ(188)), (XX(930), ZZ(188)), (XX(930), zt + 4)], -30, 30, R_)); p.append(bevel(tidy(o), .5, 1, 24)); T = tree(p[0])
    xg = XX(899); GPN.append(xprism(H(hw - 1.7, zb + 2.7, zt - 1.7), xg, xg - .8, M['lens'])); xr = xg - 1.2; ar = lambda r, a0, a1, w: GLW.append(one([(xr, r * math.cos(math.radians(a)), zc + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 14)], w, GR, 5)); [ar(5.4, a, a + 64, .22) for a in (13, 103, 193, 283)]; GLB_.append(one([(xr, .5, zc), (xr, -.5, zc)], .5, M['red'], 8)); OPX['x'] = xg; OPX['c'] = (0, zc)
    p.append(sb_([(899, 189), (908, 187.4), (945, 187.8), (949, 189.4), (950, 193), (950, 200), (899, 200)], 11, D, 1.0)); p.append(sb_([(902, 187), (944, 187), (944, 190), (902, 190)], 8, R_, .7)); p.append(sb_([(897, 192.6), (951, 192.6), (951, 197.6), (897, 197.6)], 13.6, R_, 1.0)); p.append(sb_([(903, 196), (936, 196), (932, 206), (928, 207), (906, 207), (903, 204)], 15.4, R_, 1.2)); [scs(p, *ph([(u, v)], 15.4)[0], 15.4, 1.7) for u, v in ((909, 200), (928, 202))]; p += both(lambda s: axl((XX(901), 0, ZZ(195)), (0, s, 0), [(0, 0), (0, 3.6), (17, 3.6), (17.6, 3), (17.6, 0)], D, 16)); p.append(lx(0, ZZ(195), [(XX(894), 0), (XX(894), 2.6), (XX(900), 2.6), (XX(900), 0)], K, 12)); p += both(lambda s: bevel(prof_([(XX(938), ZZ(198)), (XX(947), ZZ(198)), (XX(947), ZZ(193.6)), (XX(938), ZZ(193.6))], s * 12, s * 15.4, S1), .5, 1, 24)); return JS('Sight', 7, 4.6, [q for q in p if q])
def build_bolt():                                                                            # side charging handle sliding in the breech slot
    S1, C, K = M['ams'], M['amc'], M['amk']; p = []
    for s in (1, -1): p.append(bevel(prof_([(XX(1003), ZZ(254.6)), (XX(1018), ZZ(255.4)), (XX(1018), ZZ(261.6)), (XX(1003), ZZ(262))], s * 24, s * 30.2, S1), .8, 1, 24))
    p.append(axl((XX(1014), 26, ZZ(258.4)), (0, 1, 0), [(0, 0), (0, 4), (12, 4), (13, 4.8), (22, 4.8), (23, 4), (23, 0)], C, 20)); return J('Bolt', p)
def build_stock():                                                                           # twin tube upper, slotted dark spine, slanted brace, teal shoulder pad
    R_, D, K, G, L, W_, C, N_, A = M['amr'], M['amd'], M['amk'], M['amn'], M['aml'], M['amw'], M['amc'], M['amg'], M['amt']; p = []
    p.append(pf([(XX(980), o8(13, 229, 220, .7, .3)), (XX(1056), o8(13, 229, 219.6, .7, .3))], N_, .9)); p.append(pf([(XX(1054), o8(14.4, 229.4, 218.8, .7, .3)), (XX(1074), o8(14.4, 229.4, 218.8, .7, .3))], C, .9)); p.append(pf([(XX(1073), o8(15.6, 230, 217.6, .7, .28)), (XX(1076), o8(16.6, 230.4, 217, .7, .28)), (XX(1177), o8(16.6, 230.4, 217, .7, .28)), (XX(1180), o8(15, 229.4, 218, .7, .28))], R_, .9)); T = tree(p[-1])
    p.append(sb_([(980, 229), (1182, 229), (1182, 246), (980, 246)], 13, K, .8)); p += sp_([(982, 231), (1014, 231), (1014, 240), (982, 240)], 12, 17, N_, .8); p.append(pf([(XX(1014), o8(17, 239.4, 230, .9, .12)), (XX(1017), o8(18.8, 240, 229.4, .92, .1)), (XX(1172), o8(18.8, 240, 229.4, .92, .1)), (XX(1175.4), o8(17, 239.4, 230, .9, .12))], R_, .9)); T2 = tree(p[-1]); [p.append(sb_([(u, 238), (u + 6, 238), (u + 6, 242), (u, 242)], 19.4, K, .5)) for u in (1060, 1142)]
    ls(p, T, [(1078, 219.6), (1176, 219.6)], 16, L, .45); ls(p, T, [(1086, 227), (1103, 227)], 16.6, K, .7); ls(p, T2, [(1019, 231), (1172, 231)], 18.8, L, .4); p += [txs('VOID ORDNANCE', ph([(1144, 225)], 16.6)[0], ph([(1174, 224.4)], 16.6)[0], 16.6, s, W_, 3.6, 1) for s in (1, -1)]
    SP = [(1067, 243), (1159, 242), (1159, 247), (1181, 247), (1181, 288.6), (1074, 289.6), (1068, 285)]; o = prof_([(XX(u), ZZ(v)) for u, v in SP], -17, 17, G); o = cut(o, prof_([(XX(u), ZZ(v)) for u, v in [(1083, 257.8), (1096, 251.4), (1161, 250.4), (1168, 250.6), (1163, 256.4)]], -60, 60, K)); p.append(bevel(tidy(o), 1.1, 1, 24)); TS = tree(p[-1])
    p += sp_([(1069, 242.4), (1158.6, 241.4), (1158.6, 249), (1095, 250.2), (1082, 257), (1069, 257)], 14, 22, R_, .9); TR = tree(p[-2]); [p.append(sb_([(1094 + i * 10, 246), (1096.6 + i * 10, 246), (1096.6 + i * 10, 248), (1094 + i * 10, 248)], 22.5, C, .2)) for i in range(7)]; ls(p, TR, [(1071, 244), (1157, 243)], 22, L, .4)
    p += sp_([(1069, 259.4), (1181, 258.6), (1181, 264), (1069, 265.6)], 14, 19.6, D, .9); p += sp_([(1069, 266), (1180, 264.6), (1180, 276), (1134, 278), (1130, 282), (1069, 283)], 14, 20.6, G, 1.0); TD = tree(p[-2]); ls(p, TD, [(1072, 276.6), (1104, 276)], 20.6, K, 1.4); p += sp_([(1070, 283), (1134, 281.6), (1138, 278.6), (1181, 277.6), (1181, 288.8), (1074, 289.8)], 14, 20, D, 1.0); TE = tree(p[-2]); ls(p, TE, [(1074, 284), (1133, 282.8), (1137, 279.8), (1180, 278.8)], 20, L, .4)
    # brace
    BR = [(1048, 338.6), (1171, 306.4), (1181, 306), (1181, 330), (1168, 331), (1053, 361.6), (1048, 362)]; p.append(sb_(BR, 9.4, G, 1.6)); TB = tree(p[-1]); p.append(sb_([(1054, 338.4), (1172, 307.4), (1174, 312), (1055, 343.2)], 11.2, G, 1.1)); ls(p, TB, [(1056, 345), (1174, 314)], 9.4, C, .4); ls(p, TB, [(1056, 358), (1172, 328)], 9.4, L, .35); p.append(sb_([(1046.6, 337), (1052.6, 336.6), (1055.6, 340), (1055.6, 361), (1051, 364.6), (1045, 366)], 12, K, 1)); p.append(sb_([(1171, 288), (1183, 288), (1183, 333), (1175, 331), (1173, 308), (1171, 306)], 11.4, G, 1.1)); [scs(p, *ph([(u, v)], 11)[0], 11.2, 1.8) for u, v in ((1064, 339), (1166, 311))]
    # shoulder pad
    p.append(sb_([(1180, 219), (1190, 218.6), (1192, 222), (1190, 240), (1189, 296), (1191, 333.6), (1181, 333.6), (1181, 246)], 13.4, K, 1.2)); [p.append(sb_([(1183 + i * 2.6, 224), (1184.2 + i * 2.6, 224), (1184.2 + i * 2.6, 330), (1183 + i * 2.6, 330)], 14, G, .4)) for i in range(3)]
    PD = [(1190, 224), (1196, 216.6), (1207, 209.6), (1212.6, 212), (1212, 217), (1203, 232), (1195.6, 246), (1194.6, 262), (1194.8, 296), (1198, 306), (1197.6, 326), (1194.4, 333.4), (1184, 333.8), (1187, 300), (1188.6, 260), (1188.6, 236)]; p.append(sb_(PD, 14.8, A, 4.4, 3, 2)); TP = tree(p[-1]); ls(p, TP, [(1191.6, 230), (1198, 219.6), (1208, 212.6)], 14.4, C, .45, 3); [scs(p, *ph([(1191.6, 305)], 14.8)[0], 14.7, 1.4)]; return JS('Stock', 3.2, -1.8, [q for q in p if q])
def build_grip():                                                                            # pistol grip: red scales in a dark frame, flared heel, thin guard bow
    R_, D, K, G, L = M['amr'], M['amd'], M['amk'], M['amn'], M['aml']; p = []
    p.append(sb_([(1004, 302), (1044, 302), (1040, 311), (1038.6, 321), (1044, 334), (1048, 344), (1047.6, 362), (1042, 368.4), (1021, 370), (1017.6, 367), (1021, 357), (1018, 345), (1009, 324), (1004, 318)], 12.4, G, 4, 2, 2)); T = tree(p[0]); p += sp_([(1012, 308), (1025, 306), (1036, 308), (1034.6, 322), (1040, 336), (1041, 360), (1027, 361), (1023, 345), (1013, 325)], 10, 14.4, D, 1.6, 1.4); TG = tree(p[-2]); p += sp_([(1012, 307), (1026, 306), (1024, 316), (1014, 317)], 12, 15.2, K, .9)
    P = ph([(1016, 324), (1034, 322), (1039, 336), (1040, 357), (1028, 358), (1024, 344)], 14); knurlT(p, TG, P, D, 2.6, .7); p.append(sb_([(1018, 361), (1047.4, 359), (1047.6, 363), (1042, 368.6), (1021, 370.4), (1017, 367)], 13.4, K, 1.4)); p.append(sb_([(979, 320.6), (1000, 320.6), (1010, 320), (1011, 323.8), (979, 324)], 5, K, .8)); p.append(sb_([(979, 302), (983, 302), (983, 324), (979, 324)], 5, K, .8)); return J('Grip', [q for q in p if q])
def build_trigger(): return J('Trigger', [sb_([(994, 296), (1001, 296), (1000, 310), (996, 317), (992.6, 318), (994, 311)], 3.4, M['ams'], 1.0)])
def build_drum():                                                                            # twin drum pack: spoked faces, chamfered rims, open shell bays, red straps, centre feed tower
    G, K, R_, D, C, S1, L, N_, W_ = M['amn'], M['amk'], M['amr'], M['amd'], M['amc'], M['ams'], M['aml'], M['amg'], M['amw']; p = []; ZD = ZZ(346) + 4.0; YD = 64.6
    for s in (1, -1):
        dx, dz = (0, 0) if s > 0 else (21, 12); x0 = XX(870) + dx; z0 = ZD + dz; y0 = s * YD; xe = x0 - 166
        def rim(a, d):                                                                        # a = outer face, d = -1 towards the rear
            o = lx(y0, z0, [(a + d * 2.6, 0), (a + d * 2.6, 51), (a, 53), (a, 40), (a + d * 6, 61.4), (a + d * 9, 62.8), (a + d * 17, 62.8), (a + d * 18, 61.6), (a + d * 18, 0)], G, 44)
            cs = []
            for i in range(6): A = [math.radians(60 * i + 6 + t * 6) for t in range(9)]; cs.append(xprism([(y0 + 46 * math.cos(q), z0 + 46 * math.sin(q)) for q in A] + [(y0 + 27 * math.cos(q), z0 + 27 * math.sin(q)) for q in A[::-1]], a + 5, a + d * 9, K))
            o = cut(o, *cs); p.append(bevel(tidy(o), .7, 1, 24)); p.append(lx(y0, z0, [(a + d * 9.0, 0), (a + d * 9.0, 47), (a + d * 10, 47), (a + d * 10, 0)], K, 48)); p.append(lx(y0, z0, [(a + d * 2.6, 0), (a + d * .4, 0), (a + d * .4, 13), (a + d * 1.4, 14), (a + d * 3, 14)], G, 40)); p.append(lx(y0, z0, [(a + d * 3, 19), (a + d * 1.2, 19), (a + d * 1.2, 20.2), (a + d * 3, 20.2)], N_, 40)); [p.append(lx(y0, z0, [(a + d * 3, r - .5), (a + d * 1.9, r - .5), (a + d * 1.9, r + .5), (a + d * 3, r + .5)], N_, 40)) for r in (25.4, 48.4)]
            [p.append(lx(y0 + r * math.cos(q), z0 + r * math.sin(q), [(a + d * 9, 0), (a + d * 9, 2.2), (a + d * 7.6, 2.2), (a + d * 7.6, 0)], N_, 8)) for i in range(12) for r, q in [(40, math.radians(30 * i + 15))]]
        rim(x0, -1); rim(xe, 1)
        for a, d in ((x0, -1), (xe, 1)): p.append(lx(y0, z0, [(a + d * 9, 62.4), (a + d * 9, 63.4), (a + d * 10.4, 63.4), (a + d * 10.4, 62.4), (a + d * 9, 62.4)], C, 40))
        a_, b_ = x0 - 17, xe + 17; o = lx(y0, z0, [(a_, 0), (a_, 58.6), (b_, 58.6), (b_, 0)], K, 40); o = cut(o, *[arcp(YD, z0, 26, 90, 50, 122, a_ - 16, b_ + 16, K, s, 0)]); p.append(tidy(o)); p.append(arcp(YD, z0, 55, 60.4, -88, 6, a_ + 1, b_ - 1, M['amn'], s, .7)); p.append(arcp(YD, z0, 55, 61.4, 7, 29, a_ + 1, b_ - 1, N_, s, .8)); p.append(arcp(YD, z0, 55, 63.0, 30, 50, a_ + 1, b_ - 1, D, s, 1.0)); p.append(arcp(YD, z0, 55, 60.4, 122, 170, a_ + 1, b_ - 1, D, s, .7)); p.append(arcp(YD, z0, 55, 60.4, 182, 271, a_ + 1, b_ - 1, M['amn'], s, .7))
        xm = (a_ + b_) / 2; p.append(arcp(YD, z0, 58, 60.9, -84, 2, xm + .7, xm - .7, K, s, 0)); [p.append(arcp(YD, z0, 55, 62.2, 51, 121, a_ + 1 - i * (a_ - b_ - 18), a_ - 15 - i * (a_ - b_ - 18), N_, s, .7)) for i in (0, 1)]
        for i, (yy, zz) in enumerate(((-12, 40), (8, 42), (26, 36), (-2, 28))): p.append(lx(y0 + s * yy, z0 + zz, [(a_ - 18, 0), (a_ - 18, 4), (a_ - 24, 8.6), (a_ - 34, 9.4), (b_ + 24, 9.4), (b_ + 23, 10), (b_ + 18, 10), (b_ + 18, 0)], N_ if i % 2 else D, 20))
        for an in (-9, 78, -96, 172):
            q = math.radians(an); cy, cz = YD + 63 * math.cos(q), z0 + 63 * math.sin(q)
            for a, d in ((x0, -1), (xe, 1)):
                p.append(lx(s * cy, cz, [(a + d * 9, 0), (a + d * 9, 3.6), (a + d * 9.6, 4.6), (a + d * 12, 6), (a + d * 13, 6), (a + d * 27, 6), (a + d * 29, 4.6), (a + d * 29, 0)], D if an != -96 else G, 18)); p.append(lx(s * cy, cz, [(a + d * 7.6, 3.4), (a + d * 7.6, 5.6), (a + d * 9.4, 6), (a + d * 9.4, 2.2), (a + d * 8.2, 2.2)], S1, 24))
        if s > 0: TD_ = tree(p[-1])
    for t_, sg in (('40 MM', 1),): pass
    p.append(sb_([(861, 296), (948, 296), (948, 372), (888, 372), (861, 362)], 11.6, K, 2)); p.append(sb_([(858, 300), (866, 300), (866, 356), (858, 350)], 13, G, 1.4)); p.append(sb_([(893, 304), (946, 304), (944, 318), (895, 318)], 30, K, 1.4)); return J('Drum', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('azx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('amr', '#808080', '#767676', {'metal': 0.46, 'rough': 0.38, 'wear': '#96584c', 'edge': 0.9, 'scratch': 0.3, 'dirt': 0.35}), ('amd', '#808080', '#767676', {'metal': 0.55, 'rough': 0.36, 'wear': '#94604e', 'edge': 0.9, 'scratch': 0.3, 'dirt': 0.4}), ('amg', '#808080', '#767676', {'metal': 0.6, 'rough': 0.38, 'wear': '#8c8680', 'edge': 0.9, 'scratch': 0.35, 'dirt': 0.35}), ('amn', '#808080', '#767676', {'metal': 0.75, 'rough': 0.32, 'wear': '#7c8c96', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('amt', '#808080', '#767676', {'metal': 0.4, 'rough': 0.38, 'wear': '#6e9496', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.25}), ('apu', '#808080', '#767676', {'metal': 0.3, 'rough': 0.2, 'edge': 0, 'scratch': 0, 'dirt': 0}), ('amj', '#808080', '#767676', {'metal': 0.3, 'rough': 0.2, 'edge': 0, 'scratch': 0, 'dirt': 0}), ('amb', '#3c3c3a', '#2e2e2e', {'metal': 0.85, 'rough': 0.3, 'wear': '#9a988c', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.3}), ('aml', '#8a5a4c', '#7a4e42', {'metal': 0.7, 'rough': 0.32, 'wear': '#c89a88', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.2}), ('ams', '#84807e', '#74706e', {'metal': 0.95, 'rough': 0.22, 'wear': '#d0ccc8', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.3}), ('amc', '#66625c', '#5a5650', {'metal': 0.65, 'rough': 0.36, 'wear': '#969286', 'edge': 0.5, 'scratch': 0.25, 'dirt': 0.3}), ('amp', '#2a2026', '#221a20', {'metal': 0.4, 'rough': 0.38}), ('amk', '#0c0b0d', '#090809', {'metal': 0.3, 'rough': 0.45, 'wear': '#34343a', 'edge': 0.3, 'scratch': 0.05}), ('amw', '#d8d0bc', '#cac2ae', {'metal': 0, 'rough': 0.5, 'edge': 0, 'scratch': 0, 'dirt': 0.15}), ('ama', '#e0c49a', '#d2b48a', {'metal': 0.2, 'rough': 0.45, 'edge': 0, 'scratch': 0, 'dirt': 0.1}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102100 + i, **k)
    paints(); energy('red', '#ff3ca0', 1.0); GLB_.clear()
    energy('cya', '#b43cff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('azx_frs_gls', '#2c4a58', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Muzzle', build_muzzle), ('Housing', build_housing), ('Cover', build_cover), ('Panel', build_panel), ('Core', build_core), ('Lattice', build_lattice), ('Rail', build_rail), ('Fore', build_fore), ('Ram', build_ram), ('Cell', build_cell), ('Receiver', build_receiver), ('Toprail', build_toprail), ('Sight', build_sight), ('Bolt', build_bolt), ('Stock', build_stock), ('Grip', build_grip), ('Trigger', build_trigger), ('Drum', build_drum)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('GRIP', XX(1024), ZZ(326)); print('TRIG', XX(996), ZZ(310)); print('FORE', XX(775), ZZ(323)); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'AZAZEL', {}, {k_: v_ for k_, v_ in {'Trigger': at3(XX(997), 0, ZZ(303)), 'Bolt': at3(XX(1010), 0, ZZ(258)), 'Drum': at3(XX(910), 0, ZZ(330))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
