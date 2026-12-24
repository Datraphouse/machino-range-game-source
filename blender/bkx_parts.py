# BLACK CLANKER energy drum shotgun (game id bkc, build id bkx). Traced through its solved photo camera, on Legendary Grade/Black Clanker.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (lit slots, sights), GlowAlt (drum cells); GlassTubes (drum cover); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'bkx_vp.py'\""))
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
def irid(n, cols, vec=(.12, .45, .88), nz=.10, sc=7, k=2.5):                                    # colour-shift lacquer: hue follows the way each facet leans, softened by noise
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); ab = N('ShaderNodeVectorMath'); ab.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Normal'], ab.inputs[0]); v = Vector(at3(*vec)) - Vector(at3(0, 0, 0)); v.normalize(); ab.inputs[1].default_value = tuple(v)
    vy = N('ShaderNodeVectorMath'); vy.operation = 'DOT_PRODUCT'; w = Vector(at3(0, 1, 0)) - Vector(at3(0, 0, 0)); w.normalize(); vy.inputs[1].default_value = tuple(w); nt.links.new(ge.outputs['Normal'], vy.inputs[0]); aa = N('ShaderNodeMath'); aa.operation = 'ABSOLUTE'; nt.links.new(vy.outputs['Value'], aa.inputs[0])
    zz = N('ShaderNodeVectorMath'); zz.operation = 'DOT_PRODUCT'; w = Vector(at3(0, 0, 1)) - Vector(at3(0, 0, 0)); w.normalize(); zz.inputs[1].default_value = tuple(w); nt.links.new(ge.outputs['Normal'], zz.inputs[0])
    a1 = N('ShaderNodeMath'); a1.operation = 'MULTIPLY_ADD'; nt.links.new(zz.outputs['Value'], a1.inputs[0]); a1.inputs[1].default_value = 1.0; a1.inputs[2].default_value = 0; no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = sc; no.inputs['Detail'].default_value = 3; nt.links.new(ge.outputs['Position'], no.inputs['Vector'])
    a2 = N('ShaderNodeMath'); a2.operation = 'MULTIPLY_ADD'; nt.links.new(no.outputs[0], a2.inputs[0]); a2.inputs[1].default_value = nz * 4; nt.links.new(a1.outputs[0], a2.inputs[2]); a3 = N('ShaderNodeMapRange'); a3.inputs['From Min'].default_value = -1 + nz * 2; a3.inputs['From Max'].default_value = 1 + nz * 2; nt.links.new(a2.outputs[0], a3.inputs['Value'])
    cr = N('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    while len(el) < len(cols): el.new(.5)
    for _ in (0, 1):
        for e, (p_, c) in zip(el, cols): e.position = p_; e.color = (*[((int(c[i:i + 2], 16) * .88 + 20) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    nt.links.new(a3.outputs[0], cr.inputs[0]); bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs[0], mu.inputs[0])
    if bc.links: nt.links.new(bc.links[0].from_socket, mu.inputs[1])
    else: mu.inputs[1].default_value = tuple(bc.default_value)[:3]
    s_ = N('ShaderNodeVectorMath'); s_.operation = 'SCALE'; s_.inputs['Scale'].default_value = k; nt.links.new(mu.outputs[0], s_.inputs[0]); nt.links.new(s_.outputs[0], bc); BAKE[m.name]['color'] = s_.outputs[0]
def weave(n, sc, a, b):                                                                       # twill carbon: fine two-tone cells over the baked tone
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (.785, 0, .785); ck = N('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = sc; ck.inputs[1].default_value = (a, a, a * 1.04, 1); ck.inputs[2].default_value = (b, b, b * 1.04, 1)
    nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], ck.inputs[0]); bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(bc.links[0].from_socket, mu.inputs[0]); nt.links.new(ck.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def paints(): weave('amc', 440, .62, 1.75)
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
M_=None
HV = dict(C0=(57,361,0),C1=(51,345,0),C2=(50,328,0),C3=(60,306,0),C4=(97,283,0),C5=(133,262,0),C6=(170,243,0),C7=(235,236,0),C8=(318,238,0),
 N0=(66,362,6),N1=(103,330,12),N2=(80,309,9),N3=(112,304,12),N4=(145,335,22.5),N5=(84,372,10.5),N6=(118,380,18.5),N7=(158,377,27),N8=(196,360,35.5),
 N9=(180,304,21),N10=(213,345,37),N11=(271,359,44),N12=(280,332,43),N13=(250,316,37),N14=(272,274,36),N15=(158,286,12),N16=(205,268,25),N17=(262,257,32),N18=(320,266,40),
 N19=(336,244,33),N20=(318,303,44),N21=(303,398,47),N22=(342,398,46),N23=(363,362,44),N24=(212,240,18),N25=(290,236,25),N26=(230,366,42),N27=(148,277,9),N28=(352,322,45),N29=(205,302,31),N30=(178,262,14))
def pq(L, y0, y1, m, H=(), b=.8):                                                             # photo-traced plate, one each flank
    out = []
    for s in (1, -1):
        o = prof_([q2(u, v, y1) for u, v in L], s * y0, s * y1, m)
        if H: o = cut(o, *[prof_([q2(u, v, y1) for u, v in h], -90, 90, M['amk']) for h in H])
        out.append(bevel(tidy(o), b, 1, 24))
    return out
import time as _tm
_J0 = J; _T0 = [_tm.time()]
def J(n, p): o = _J0(n, p); print('TIME', n, round(_tm.time() - _T0[0], 1)); _T0[0] = _tm.time(); return o
_join0 = join
def _sig(me): return (len(me.vertices), len(me.polygons), sum(p.use_smooth for p in me.polygons), sum(e.use_edge_sharp for e in me.edges), sorted((me.materials[k].name if k < len(me.materials) and me.materials[k] else '-', n) for k, n in _cn(p.material_index for p in me.polygons).items()), [round(sum(v.co[a] for v in me.vertices), 3) for a in (0, 1, 2)])
from collections import Counter as _cn
def join(name, objs):                                                                        # fast merge: one bmesh, material slots remapped, then a single batch removal (bpy.ops join costs ~90 ms per piece)
    objs = [o for o in objs if o]
    if len(objs) < 3: return _join0(name, objs)
    ck = None
    if name in ('Latch', 'Hood'): cp_ = [bpy.data.objects.new('ck', o.data.copy()) for o in objs]; [COL.objects.link(c) for c in cp_]; [setattr(c, 'matrix_world', o.matrix_world.copy()) for c, o in zip(cp_, objs)]; q_ = _join0('ckj', cp_); ck = _sig(q_.data); bpy.data.objects.remove(q_)
    a = objs[0]; inv = a.matrix_world.inverted(); bm = bmesh.new(); ms = []; seen = set()
    for o in objs:
        me = o.data; k = len(bm.faces); nv = len(bm.verts); bm.from_mesh(me); mp = {}
        for i, m in enumerate(me.materials):
            if m not in ms: ms.append(m)
            mp[i] = ms.index(m)
        bm.faces.ensure_lookup_table()
        for f in bm.faces[k:]: f.material_index = mp.get(f.material_index, 0)
        if o is not a and o.matrix_world != a.matrix_world: bm.verts.ensure_lookup_table(); bmesh.ops.transform(bm, matrix=inv @ o.matrix_world, verts=bm.verts[nv:])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in ms]; old = [o.data for o in objs]; a.data = me; bpy.data.batch_remove(objs[1:]); bpy.data.batch_remove([m for m in set(old) if m.users == 0]); a.name = name; me.name = name
    if ck: s_ = _sig(me); print('JOINCHECK', name, 'SAME' if s_ == ck else ('DIFF', s_, ck))
    return a
def wl(z, R=31.5): t = min(abs(z) * (.55 if z > 0 else 1), R * .985); return math.sqrt(R * R - t * t)
def wp(u, v, R=31.5):                                                                         # photo point on the body wall (round below, flatter above)
    y = R
    for _ in range(14): z = V3(u, v, y)[2]; y = .5 * y + .5 * wl(z, R)
    return Vector(V3(u, v, y))
def mesh_(n, V, F, m, b=0, flat=0):
    o = mat(_mesh(n, [tuple(at3(*q)) for q in V], F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o = bevel(o, b, 1, 14) if b else o; return fl(o) if flat else o
def skin(VD, FL, m, cen, th=3.0, b=.7):                                                       # faceted shell from named points (photo u, v, depth y or mm tuple), mirrored and welded on the centre line
    V, ix, F = [], {}, []
    for k, q in VD.items():
        P = Vector(q[1:]) if q[0] == 'm' else Vector(V3(*q))
        if abs(P.y) < .01: ix[k, 1] = ix[k, -1] = len(V); V.append(P)
        else: ix[k, 1] = len(V); V.append(P); ix[k, -1] = len(V); V.append(Vector((P.x, -P.y, P.z)))
    for f in FL:
        for s in (1, -1): g = [ix[k, s] for k in f]; F.append(g if s > 0 else g[::-1])
    N_ = [Vector((0, 0, 0)) for _ in V]; out = []
    for g in F:
        c = sum((V[i] for i in g), Vector((0, 0, 0))) / len(g); n = Vector((0, 0, 0))
        for i in range(len(g)): n += (V[g[i]] - c).cross(V[g[(i + 1) % len(g)]] - c)
        n.normalize(); g = list(g)
        if n.dot(c - Vector((cen[0], 0, cen[1]))) < 0: g = g[::-1]; n = -n
        out.append(g); [N_.__setitem__(i, N_[i] + n) for i in g]
    k = len(V); In = [v - n.normalized() * th if n.length else v for v, n in zip(V, N_)]; E = {}
    for g in out:
        for a, b_ in zip(g, g[1:] + g[:1]): E[a, b_] = 1
    side = [[b_, a, a + k, b_ + k] for a, b_ in E if (b_, a) not in E]; return mesh_('skin', V + In, out + [[i + k for i in g[::-1]] for g in out] + side, m, b, 1)
def feather(p, C, W, R, m, rim, crease=1):                                                    # wing feather: bowed blade wrapped on the body, bright rim, dark quill line, both flanks
    C = [tuple(q) for q in spl_(C, 4)]; n = len(C); K = (-1, -.62, 0, .62, 1); rows = []
    for i, (u, v) in enumerate(C):
        a, b = C[max(0, i - 1)], C[min(n - 1, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; t = i / (n - 1); w = W * (.72 + .28 * min(1, t / .4)) * (1 if t < .5 else max(.06, 1 - ((t - .5) / .5) ** 2.6) ** .5)
        rows.append([wp(u + nx * w * k, v + ny * w * k, R + 1.3 * (1 - k * k)) for k in K])
    for s in (1, -1):
        V = [(q.x, s * q.y, q.z) for r in rows for q in r]; k0 = len(V); V += [(q.x, s * (q.y - 2.2), q.z) for r in rows for q in r]; F = []
        for i in range(n - 1):
            for j in range(4): a, b, c, d = i * 5 + j, (i + 1) * 5 + j, (i + 1) * 5 + j + 1, i * 5 + j + 1; F += [(a, b, c, d), (d + k0, c + k0, b + k0, a + k0)]
            for j in (0, 4): a, b = i * 5 + j, (i + 1) * 5 + j; F.append((a, b, b + k0, a + k0))
        F += [tuple(range(5)) + tuple(range(k0 + 4, k0 - 1, -1)), tuple(range((n - 1) * 5, n * 5)) + tuple(range(k0 + n * 5 - 1, k0 + n * 5 - 6, -1))]; p.append(mesh_('fth', V, F, m))
        p.append(one([(q.x, s * (q.y + .1), q.z) for q in [r[0] for r in rows] + [r[4] for r in rows[::-1]]], .62, rim, 4))
        if crease: p.append(one([(q.x, s * (q.y + .02), q.z) for q in [r[2] for r in rows[2:int(n * .72)]]], .34, M['amk'], 4))
def swp(C, w, r0, r1, m, R=31.5):                                                             # radial cutter following a slanted slot round the tube
    Q = [wp(u, v, R) for u, v in spl_(C, 3)]; Q = [Vector((q.x, math.sqrt(max(4, R * R - q.z ** 2)), q.z)) for q in Q]; out = []
    for s in (1, -1):
        V, F = [], []; n = len(Q)
        for i, q in enumerate(Q):
            q = Vector((q.x, s * q.y, q.z)); a, b = Q[max(0, i - 1)], Q[min(n - 1, i + 1)]; t = Vector((b.x - a.x, s * (b.y - a.y), b.z - a.z)).normalized(); r = Vector((0, q.y, q.z)).normalized(); e = r.cross(t).normalized()
            V += [q + e * w / 2 + r * r0, q - e * w / 2 + r * r0, q - e * w / 2 + r * r1, q + e * w / 2 + r * r1]
        for i in range(n - 1): F += [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for j in range(4)]
        F += [(0, 1, 2, 3), tuple((n - 1) * 4 + j for j in range(4))]; out.append(mesh_('swp', V, F, m))
    return out
def curl(p, c, R, Y, m, r=1.0, turns=1.5, a0=0, d=1, S=(1, -1), k=.2, n=26):                   # filigree scroll in photo px on a wall
    L = [(c[0] + R * (1 - (1 - k) * i / n) * math.cos(a0 + d * turns * 2 * math.pi * i / n), c[1] + R * (1 - (1 - k) * i / n) * math.sin(a0 + d * turns * 2 * math.pi * i / n)) for i in range(n + 1)]
    for s in S: p.append(one([(q[0], s * Y, q[2]) for q in [V3(u, v, Y) for u, v in L]], r, m, 7)); q = V3(*c, Y); p.append(axl((q[0], s * (Y - 3), q[2]), (0, s, 0), [(0, 0), (0, r * 2.2), (3, r * 2), (3.9, r * 1.2), (4.1, 0)], m, 12))
def tooth(p, a, b, r, S=(1, -1), fl_=1.0, m=None):                                             # ivory fang: base and tip in mm
    a, b = Vector(a), Vector(b); d = b - a; L = d.length
    for s in S: p.append(axl((a.x, s * a.y, a.z), (d.x, s * d.y, d.z), [(0, 0), (0, r), (L * .3, r * .93), (L * .55, r * .72), (L * .8, r * .4), (L * .95, r * .14), (L, 0)], m or M['ama'], 12))
_axl0 = axl
def axl(c, d, L, m, n=40):                                                                    # lathe helper that also works along the bore (the plain one collapses there)
    return lx(c[1], c[2], [(c[0] + math.copysign(t, d[0]) if t >= 0 else c[0] - math.copysign(-t, d[0]), r) for t, r in L], m, n) if abs(d[0]) > .99 else _axl0(c, d, L, m, n)
def bx(x0, x1, y, z0, z1, m, b=.6): return bevel(tidy(prof_([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], -y, y, m)), b, 1, 24)
def oct_(ST, m, b=.8): return bevel(tidy(ploft(ST, m, 0)), b, 1, 24)
def nut(p, u, v, y, r, m, mi, S=(1, -1)):                                                     # dished cap screw with a hex socket
    c = V3(u, v, y)
    for s in S: p.append(axl((c[0], s * y, c[2]), (0, s, 0), [(-1, 0), (-1, r), (1.2, r), (1.9, r * .8), (1.3, r * .62), (1.3, 0)], m, 20)); p.append(axl((c[0], s * y, c[2]), (0, s, 0), [(1.2, 0), (1.2, r * .42), (1.6, r * .36), (.6, r * .3), (.6, 0)], mi, 6))
oc = lambda R: [(.383 * R, -.924 * R), (.924 * R, -.383 * R), (.924 * R, .383 * R), (.383 * R, .924 * R)]
def eng(p, T, LL, w=.55, k=5): [ln(p, T, [tuple(q) for q in spl_(L, 5)] if len(L) > 2 else L, M['aml'], w, .12, k) for L in LL]
def ringx(x, r, w, m, n=64): return lx(0, 0, [(x, r - .3), (x, r + .16), (x - w, r + .16), (x - w, r - .3), (x, r - .3)], m, n)
GTB = []; DC = -52.0                                                                          # drum glass; drum axis height
def hit_(T, u, v): A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); r = T.ray_cast(A_, (B_ - A_).normalized()); return r[0] if r[0] else Vector(V3(u, v, 27))
def slotf(T, L, n, d0=7, d1=9, m=None):                                                       # opening traced on a sloped facet, cut square to that facet on both flanks
    P = [hit_(T, u, v) for u, v in L]; n = Vector(n).normalized(); m = m or M['amk']
    return [hull3([(q.x + n.x * a, s * (q.y + n.y * a), q.z + n.z * a) for q in P for a in (d0, -d1)], m) for s in (1, -1)]
UP, DN, SD = (0, .707, .707), (0, .707, -.707), (0, 1, 0)
el = lambda u, v, a, b, t=0, n=12: [(u + a * math.cos(q) * math.cos(t) - b * math.sin(q) * math.sin(t), v + a * math.cos(q) * math.sin(t) + b * math.sin(q) * math.cos(t)) for q in [2 * math.pi * i / n for i in range(n)]]
def glo(T, L, n, d, m=None, dst=None): (GLW if dst is None else dst).extend(slotf(T, L, n, -d, d + 1.4, m or M['cya']))     # lit strip sunk d below a facet
def seam(p, T, L, w=.6): ln(p, T, L, M['amk'], w, .10, 6); ln(p, T, [(u + .5, v + 1.3) for u, v in L], M['ams'], .26, .10, 6)
def build_shroud():                                                                           # octagonal ported shroud: open mouth, cut lightening pattern, gill slits
    global GLW, GLB_
    A, D, B, K, S_ = M['amr'], M['amd'], M['amb'], M['amk'], M['ams']; p = []
    o = oct_([(1.6, oc(30.6)), (0, oc(31.5)), (-62, oc(31.2)), (-172, oc(31)), (-173.6, oc(29.6))], A, .9); o = cut(o, ploft([(6, oc(27.4)), (-3, oc(26.6)), (-200, oc(26.6))], K, 0)); T0 = tree(o)
    UPS = [[(206, 233), (212, 221), (220, 220), (230, 228), (221, 239), (209, 239)], [(251, 229), (257, 218), (262, 218), (283, 233), (281, 237), (258, 237)], [(268, 211), (290, 210), (294, 216), (288, 225), (281, 223)], [(301, 225), (306, 215), (316, 213), (331, 222), (327, 235), (315, 235)], el(341, 214, 8.6, 5.4, .3), el(375, 212, 8.6, 5.4, .3), el(364, 225, 8.4, 5.8, .3), el(350, 233, 5.8, 3.6, .2)]
    DNS = [[(209, 330), (216, 326), (229, 327), (232, 334), (221, 341), (215, 340)], [(253, 331), (262, 322), (283, 321), (284, 327), (264, 337), (255, 336)], [(269, 340), (290, 329), (297, 332), (296, 338), (286, 341)], [(303, 329), (314, 318), (333, 317), (334, 324), (316, 336), (308, 335)], el(352, 316, 6, 3.4, -.3), el(366, 321, 8.4, 5, -.3), el(343, 332, 8, 5, -.3), el(378, 330, 8, 4.8, -.3)]
    WIN = [(163, 278), (182, 261), (217, 259), (238, 270), (238, 294), (218, 309), (187, 312), (163, 296)]; TRI = [(369, 275), (385, 259), (390, 261), (390, 287), (385, 289)]
    C = [c for L in UPS for c in slotf(T0, L, UP)] + [c for L in DNS for c in slotf(T0, L, DN)] + [c for L in (WIN, TRI, pill(299, 278, 340, 275, 9.4)) for c in slotf(T0, L, SD)] + slotf(T0, pill(420, 270.5, 466, 267.5, 9), SD)
    o = cut(o, *C); o = bevel(tidy(o), .7, 1, 30); p.append(o); T = tree(o)
    for k in range(9): du = 8.1 * k; p += both(lambda s: one([(c.x, s * c.y, c.z) for c in [hit_(T0, 405 + du, 207 - .5 * k), hit_(T0, 412 + du, 226 - .5 * k), hit_(T0, 416.5 + du, 241 - .5 * k)]], 1.45, K, 6)); p += both(lambda s: one([(c.x, s * c.y, c.z) for c in [hit_(T0, 408 + du, 296 - .5 * k), hit_(T0, 404 + du, 311 - .5 * k), hit_(T0, 397 + du, 330 - .5 * k)]], 1.45, K, 6))
    glo(T0, pill(300, 278, 326, 276.3, 7), SD, 3); glo(T0, pill(421, 270.4, 456, 268.2, 7), SD, 3); glo(T0, [(256, 326), (264, 324), (264, 327), (256, 329)], DN, 3.4)
    seam(p, T, [(106, 212), (113, 226), (122, 249), (125, 262), (125, 276), (131, 281), (139, 280), (172, 256)]); seam(p, T, [(114, 226), (123, 225.6), (167, 241), (200, 240), (217, 246.6), (226, 246), (242, 220), (242, 212), (234, 207)]); seam(p, T, [(226, 248), (232, 256), (247, 267), (298, 264), (310, 253.4), (333, 252), (346, 261), (369, 260), (381, 247), (396, 208), (394, 200)])
    seam(p, T, [(107, 362), (123, 330), (126, 300), (133, 298), (173, 318)]); seam(p, T, [(115, 349), (125, 349), (172, 330), (208, 327), (226, 318), (244, 341), (241, 348)]); seam(p, T, [(226, 314), (247, 298), (298, 295), (311, 303), (335, 302), (348, 291), (368, 290), (383, 303), (396, 332), (394, 339)]); seam(p, T, [(393, 252), (404, 259), (482, 254)], .5); seam(p, T, [(391, 298), (404, 287), (484, 282)], .5)
    ln(p, T, [(163, 278), (182, 261), (217, 259), (238, 270), (238, 294), (218, 309), (187, 312), (163, 296), (163, 278)], S_, .5, .14, 6)
    p.append(lx(0, 0, [(-22, 14.6), (-22, 17), (-50, 17), (-52, 19.6), (-78, 19.6), (-80, 15), (-200, 15), (-200, 11.4), (-26, 11.4)], M['ams'], 40)); p.append(lx(0, 0, [(-90, 0), (-90, 12), (-96, 12), (-96, 0)], K, 24)); p += [bx(-81, -86, 25.5, -2.5, 2.5, D, .6), bevel(prof_([(-81, -25.5), (-86, -25.5), (-86, 25.5), (-81, 25.5)], -2.5, 2.5, D), .6, 1, 24), bx(-160, -170, 25.8, -3, 3, D, .5)]; GLW.append(lx(0, 0, [(-60, 20.4), (-60, 21), (-72, 21), (-72, 20.4), (-60, 20.4)], M['cya'], 24))
    return J('Shroud', [k for k in p if k])
def build_barrel():                                                                           # faceted barrel housing: lit slots, bolted cooling block, flared neck
    A, D, B, K, S_ = M['amr'], M['amd'], M['amb'], M['amk'], M['ams']; p = []; H = lambda f=1.0, t=27.2: [(13 * f, -24), (27 * f, -12.6), (27 * f, 11.2), (11.4 * f, t)]
    o = oct_([(-170, H(.95, 26)), (-173, H()), (-322, H()), (-342, H(1.03, 28.4)), (-460, H(.96, 26))], A, .9); T0 = tree(o); SL = [[(562 + 49.6 * i, 204 - 2.4 * i), (589 + 49.6 * i, 202.6 - 2.4 * i), (596 + 49.6 * i, 208 - 2.4 * i), (597 + 49.6 * i, 214 - 2.4 * i), (572 + 49.6 * i, 216.6 - 2.4 * i), (565 + 49.6 * i, 212 - 2.4 * i)] for i in range(4)]
    OV = rcq([(810, 240), (820, 230), (842, 227), (858, 228), (862, 264), (824, 266), (811, 258)], 4, 3); o = cut(o, *[c for L in SL for c in slotf(T0, L, UP, 7, 5)], *slotf(T0, OV, SD, 7, 7)); o = bevel(tidy(o), .7, 1, 30); p.append(o); T = tree(o)
    for i in range(4): glo(T0, [(568 + 49.6 * i, 209.6 - 2.4 * i), (585 + 49.6 * i, 208.6 - 2.4 * i), (589 + 49.6 * i, 213 - 2.4 * i), (571 + 49.6 * i, 214.4 - 2.4 * i)], UP, 3.2)
    seam(p, T, [(476, 220), (494, 219), (510, 227), (560, 224), (640, 219.6), (770, 214), (777, 199), (778, 190), (774, 185)]); seam(p, T, [(672, 221), (683, 231), (700, 245), (780, 241), (799, 224), (808, 203), (826, 201)]); seam(p, T, [(668, 292), (684, 282), (701, 266), (780, 261), (798, 275), (808, 290), (850, 288)]); ln(p, T, [(500, 300), (560, 297), (660, 291), (765, 286), (776, 299)], K, .6)
    P = [(490, 252), (502, 243), (655, 233), (663, 236), (678, 252), (676, 262), (660, 283), (503, 294), (491, 285)]; p += ps(P, 24, 30.4, B, 1.6); P2 = [(500, 252), (510, 245), (653, 236), (662, 243), (662, 274), (655, 281), (510, 291), (500, 283)]
    q = ps(P2, 29, 35.4, D, 1.5); G_ = [(539, 546), (555, 561), (570.6, 577), (586.6, 593), (602.6, 609), (618.6, 626)]; p += [cut(k, *[yprism(tri(mx([(a, 230), (b_, 229), (b_, 300), (a, 301)], 35)), min(s * 31.2, s * 50), max(s * 31.2, s * 50), K) for a, b_ in G_]) for k, s in zip(q, (1, -1))]; [nut(p, u, v, 35.2, 4.6, M['ams'], K) for u, v in ((520.6, 266), (648.4, 257))]
    p.append(lx(0, 0, [(-165, 8), (-165, 14), (-176, 14), (-176, 8)], K, 24)); return J('Barrel', [k for k in p if k])
def build_fsight():                                                                           # compact front holo: wedge housing on a clamp base with a slotted turn screw
    global GLW, GLB_
    A, D, B, K, S_ = M['amr'], M['amd'], M['amb'], M['amk'], M['ams']; p = []
    p.append(bevel(tidy(prof_([(-181.595, 24), (-236, 24), (-236, 32.6), (-222, 33.4), (-181.595, 34.4)], -12, 12, D)), 1.2, 1, 24)); p.append(bevel(tidy(prof_([(-186.946, 22), (-218, 22), (-212, 29), (-189.324, 29)], -14.4, 14.4, B)), 1.0, 1, 24)); HF = lambda y, z: [(y, 34), (y, 40), (y - 1.6, z)]
    o = oct_([(-183.973, HF(11.6, 46.6)), (-185.757, HF(12, 47.6)), (-195.865, HF(12, 47.6)), (-203, HF(12, 38))], D, .9); o = cut(o, prof_([(-181, 36.6), (-187.541, 36.6), (-187.541, 45.2), (-181, 45.2)], -9.4, 9.4, K)); p.append(o); GLW.append(xprism([(-9, 37), (9, 37), (9, 44.8), (-9, 44.8)], -187.303, -186.827, M['amc'])); GLW += [bx(-186.351, -186.708, 6.4, 37.8, 39.2, M['cya'], .1), axl((-186.47, 0, 42.2), (1, 0, 0), [(0, 1.0), (0, 2.2), (.4, 2.2), (.4, 1.0), (0, 1.0)], M['cya'], 14)]
    for s in (1, -1): p.append(bevel(prof_([(-189.324, 37.6), (-198.838, 37.6), (-197.054, 44), (-190.514, 45)], s * 11.4, s * 12.6, B), .3, 1, 24)); p.append(bx(-189.919, -197.649, 0, 38.4, 39, S_, .1) if 0 else bevel(prof_([(-189.919, 38.4), (-197.649, 38.0), (-197.649, 38.6), (-189.919, 39)], s * 12, s * 12.9, S_), .1, 1, 24)); p.append(axl((-213.6, s * 11.4, 32.4), (0, s, 0), [(0, 0), (0, 7), (3, 7), (3.6, 6.2), (3.6, 0)], B, 28)); p.append(axl((-213.6, s * 14, 32.4), (0, s, 0), [(0, 0), (0, 5.4), (2, 5.4), (2.6, 4.8), (2.6, 0)], S_, 24)); p.append(bevel(prof_([(-208, 32), (-219, 32), (-219, 32.9), (-208, 32.9)], s * 16, s * 16.9, K), .1, 1, 24)); p += [bevel(prof_([(a, 26), (c_, 26), (c_, 30), (a, 30)], s * 14, s * 15.6, S_), .5, 1, 24) for a, c_ in ((-191.108, -194.676), (-195.27, -204))]
    p += [bx(-222 - 4 * i, -224 - 4 * i, 8, 32, 34, B, .3) for i in range(3)]; return J('FSight', [k for k in p if k])
def build_tube():                                                                             # magazine tube body with gold racetrack slots and a keyed nose
    A, D, B, K, G, U_ = M['amr'], M['amd'], M['amb'], M['amk'], M['amg'], M['amp']; p = []; H = lambda f=1.0: [(9 * f, -40 - 21.5 * f), (20 * f, -40 - 10 * f), (20 * f, -40 + 8.4 * f), (9.6 * f, -40 + 16 * f)]
    o = oct_([(-177, H(.9)), (-179.4, H()), (-198, H()), (-206, H(.985)), (-470, H(.985))], A, 1.1); T0 = tree(o); o = cut(o, lx(0, -24, [(-160, 0), (-160, 8), (-194, 8), (-194, 0)], K, 20)); SLT = [(526, 357), (535, 348), (620, 341.6), (944, 317), (948, 322), (947, 331), (941, 336), (640, 362), (536, 370), (527, 366)]; o = cut(o, *slotf(T0, rcq(SLT, 6, 3), SD, 6, 3.4, K)); p.append(o); T = tree(o)
    I = rcq([(532, 357), (538, 352), (944, 321.6), (943, 330), (538, 364.6), (533, 362)], 3, 3); p += ps(rcq(SLT, 6, 3), 17, 20.9, G, .5); p += ps(I, 20.2, 21.3, U_, .2); ln(p, T, [(485, 340), (487, 390)], K, .6)
    for du, v in [(585 + 11 * i, 322 - .8 * i) for i in range(4)]: p += both(lambda s: one([(c.x, s * c.y, c.z) for c in [hit_(T0, du, v), hit_(T0, du + 7, v + 14)]], 1.2, K, 6))
    for du in (963, 975, 987): p += both(lambda s: one([(c.x, s * c.y, c.z) for c in [hit_(T0, du, 313), hit_(T0, du + 5, 339)]], 1.5, K, 6))
    p.append(bevel(tidy(prof_([(-184, -58), (-240, -58), (-240, -62), (-198, -63.6), (-186, -62), (-183, -60)], -12, 12, D)), 1.4, 1, 24)); p += [bx(-202 - 8 * i, -206 - 8 * i, 10, -65.4, -61, B, .6) for i in range(5)]; return J('Tube', [k for k in p if k])
def build_pump():                                                                             # wrap-round pump: steel cradle frame, carbon flank, checkered palm, gold loops
    A, D, B, K, G, C_ = M['amr'], M['amd'], M['amb'], M['amk'], M['amg'], M['amc']; p = []; H = lambda f, d=0.0: [(15 * f, -90 + d), (27 * f, -79 + d * .6), (30.4 * f, -62), (30.4 * f, -46), (22 * f, -33)]
    I = lambda f: [(10 * f, -82), (20 * f, -73), (23 * f, -61), (23 * f, -20)]; o = oct_([(-227, H(.95, -1)), (-230, H(1, -2)), (-241, H(1, -1)), (-251, H(.94, 5)), (-300, H(.93, 7)), (-342, H(.94, 7)), (-360, H(.98, 3)), (-380, H(.98)), (-384, H(.92))], C_, 1.0); o = cut(o, ploft([(-200, I(1)), (-400, I(1))], K, 0), prof_([(-200, -20), (-254, -20), (-228, -48), (-228, -52), (-200, -52)], -60, 60, K)); p.append(o); T = tree(o)
    FR = [(640, 340), (874, 322), (889, 341), (889, 442), (878, 441), (877, 350), (868, 335), (766, 343), (756, 354), (662, 361), (654, 354), (643, 356), (616, 388), (611, 440), (606, 472), (597, 470), (600, 384), (610, 372)]; p += ps(FR, 26.5, 31.4, A, .9); p.append(oct_([(-226, H(.98, -1)), (-228, H(1.03, -2)), (-235, H(1.03, -2)), (-237, H(1, -1))], A, .8)); p[-1] = cut(p[-1], ploft([(-200, I(1)), (-260, I(1))], K, 0), prof_([(-200, -20), (-260, -20), (-260, -50), (-200, -50)], -60, 60, K))
    p.append(ploft([(-224.6, [(12, -84.6), (22.4, -75.4), (25.6, -61), (25.6, -52)]), (-227.4, [(12, -84.6), (22.4, -75.4), (25.6, -61), (25.6, -52)])], G, 0)); p[-1] = cut(p[-1], ploft([(-200, I(1)), (-260, I(1))], K, 0), prof_([(-200, -40), (-260, -40), (-260, -52), (-200, -52)], -60, 60, K))
    p += ps(pill(668, 353, 755, 346.5, 7), 30.4, 32.2, G, .4); p += ps(pill(672, 352.7, 751, 346.8, 2.4), 31, 32.5, M['amt'], .2); PL = [(640, 440), (652, 416), (670, 396), (690, 390), (822, 379), (842, 384), (862, 402), (866, 436), (812, 431), (700, 443), (645, 450)]
    p += knurlT(p, T, PL, M['ams'] if 0 else C_, 3.2, .7) or []; ln(p, T, PL + PL[:1], K, .9, .2, 7)
    for i in range(3): L = [(678 + 51.5 * i, 446 - 5.6 * i), (686 + 51.5 * i, 430 - 5.6 * i), (690 + 51.5 * i, 410 - 5.6 * i), (694.6 + 51.5 * i, 404.4 - 5.6 * i), (699 + 51.5 * i, 409 - 5.6 * i), (697 + 51.5 * i, 424 - 5.6 * i), (689 + 51.5 * i, 442 - 5.6 * i)]; ln(p, T, [tuple(q) for q in spl_(L, 3)], G, 1.7, .5, 5)
    return J('Pump', [k for k in p if k and not isinstance(k, (list, tuple))])
def build_cowl():                                                                             # sculpted breech cowl with badge, bolted cheeks and two lock keys
    A, D, B, K, G, L_ = M['amr'], M['amd'], M['amb'], M['amk'], M['amg'], M['aml']; p = []; H = lambda t, w=27.6: [(w, -11.6), (w, 13.6), (w - 8, 21), (9, t)]
    o = oct_([(-345, H(28.8, 26.8)), (-348, H(30)), (-362, H(30.6)), (-378, H(32.4)), (-396, H(35.2)), (-414, H(37.6)), (-440, H(38)), (-452, H(37)), (-459, H(35, 27))], D, 1.0); CT = [(700, 170), (781, 178), (822, 182), (834, 200), (839, 222), (840, 231), (856, 250), (865, 251), (874, 263), (904, 262), (908, 267), (912, 330), (700, 330)]
    o = cut(o, prof_([q2(u, v, 27.6) for u, v in CT], -60, 60, K)); p.append(o); T = tree(o); SK = [(831, 200), (884, 199), (960, 172), (998, 169), (990, 150), (840, 160), (790, 176)]
    ln(p, T, [(832, 201), (884, 200), (908, 191), (958, 173), (998, 170)], K, 1.5, .24, 6); ln(p, T, [(838, 207), (900, 205), (1008, 200)], K, 1.0, .14, 7); ln(p, T, [(840, 219), (1008, 211)], M['ams'], .4, .14, 8); ln(p, T, [(1009, 206), (1009, 262)], M['ams'], .5, .16, 6); [nut(p, u, v, 27.6, 1.8, M['ams'], K) for u, v in ((1003, 217), (1003, 254))]
    for L in ([(958, 181), (971, 180), (972, 196), (959, 197)], [(982, 178), (994, 177), (995, 195), (983, 196)]): p += [c for c in slotf(T, L, UP, 1.4, 3, M['ams'])]
    p += [c for c in slotf(T, [(987.4, 178), (989.6, 178), (990.4, 195), (988.2, 195)], UP, 1.9, 1, K)]
    for s in (1, -1): p.append(drape(txs('CLANKER', (937, 227), (994, 223), 27.6, s, L_, 15, 1), T, s)); p.append(drape(txs('FOUNDRY', (937, 247), (993, 243), 27.6, s, L_, 11, 1), T, s))
    BR = [[(898, 224), (910, 229), (915, 238), (906, 235)], [(903, 236), (912, 239), (915, 246), (908, 243)], [(906, 245), (912, 247), (915, 253), (910, 251)], [(916, 230), (920, 236), (916.6, 258), (913, 236)], [(935, 221), (923, 228), (918, 237), (927, 233)], [(930, 233), (921, 238), (918, 245), (925, 242)], [(927, 243), (921, 246), (918, 252), (923, 250)]]; p += [k for L in BR for k in ps(L, 26.6, 27.9, L_, .05)]
    return J('Cowl', [k for k in p if k])
def build_receiver():                                                                         # receiver: top deck and rail, drum bay with gold frame, side plates, trigger housing
    A, D, B, K, G, L_, S_ = M['amr'], M['amd'], M['amb'], M['amk'], M['amg'], M['aml'], M['ams']; p = []
    P = [(1010, 188), (1066, 184), (1102, 196), (1272, 187), (1320, 213), (1320, 259), (1195, 272), (1010, 284)]; o = bevel(tidy(pb(P, 24, D, 0)), 1.6, 1, 24); o = cut(o, prof_([(-486, -40), (-549, -40), (-549, 12.4), (-486, 12.4)], -60, 60, K)); p.append(o); T = tree(o)
    p.append(oct_([(-452, [(25, 6), (25, 15), (11, 34)]), (-487, [(25, 6), (25, 15), (11, 34.4)]), (-506, [(24, 8), (24, 13), (15, 26)]), (-516, [(22, 8), (22, 14), (15, 22.6)]), (-624, [(22, 8), (22, 14), (15, 22)]), (-640, [(21, 4), (21, 8), (14, 16)])], A, 1.0)); p.append(bx(-500, -640, 10.5, 20, 26.6, D, .8)); p += [bx(-510 - 7.6 * i, -514 - 7.6 * i, 10.4, 26, 30.8, B, .7) for i in range(16)]
    p.append(bevel(tidy(prof_([(-440, -24), (-484, -24), (-484, 10), (-458, 12), (-440, 10)], -25.6, 25.6, D)), 1.4, 1, 24)); p.append(lx(0, DC, [(-464, 0), (-464, 30), (-466, 33), (-473, 34), (-476, 31), (-476, 0)], D, 56)); p.append(bevel(tidy(prof_([(-444, -20), (-472, -20), (-472, -66), (-456, -58), (-446, -46)], -25, 25, D)), 4.0, 1, 24)); p += both(lambda s: one([V3(1012, 243, 26)] and [(V3(1012, 243, 26)[0], s * 25.8, V3(1012, 243, 26)[2]), (V3(1038, 242, 26)[0], s * 25.8, V3(1038, 242, 26)[2])], .8, S_, 6))
    p += ps(pill(1031, 258, 1031.6, 292, 9), 24, 26.6, K, .4); [p.extend(ps(pill(1028 + 3.4 * i, 262, 1028.4 + 3.4 * i, 289, 1.4), 26, 27.0, S_, .1)) for i in range(3)]
    FRM = [(1040, 212), (1050, 206), (1150, 204), (1158, 209), (1166, 233), (1156, 233), (1149, 214), (1060, 217), (1056, 222), (1056, 246), (1046, 247), (1043, 238)]; p += ps(FRM, 22, 28.4, G, .9); p.append(bx(-487, -548, 22, 11.4, 13.4, K, .3)); p.append(bevel(tidy(prof_([(-484, -28), (-488, -28), (-488, 12), (-484, 12)], -24, 24, D)), .6, 1, 24))
    p.append(lx(0, DC, [(-549, 46), (-549, 63.6), (-550.6, 65), (-557, 65), (-558.6, 63.6), (-558.6, 46), (-549, 46)], G, 64)); p[-1] = cut(p[-1], bx(-540, -566, 80, 2, 40, K, 0) if 0 else prof_([(-540, 11), (-566, 11), (-566, 40), (-540, 40)], -90, 90, K)); [p.append(xprism([(DC and 58 * math.cos(a) + 6 * math.sin(a), DC + 58 * math.sin(a) - 6 * math.cos(a)), (58 * math.cos(a) - 6 * math.sin(a), DC + 58 * math.sin(a) + 6 * math.cos(a)), (69 * math.cos(a) - 6 * math.sin(a), DC + 69 * math.sin(a) + 6 * math.cos(a)), (69 * math.cos(a) + 6 * math.sin(a), DC + 69 * math.sin(a) - 6 * math.cos(a))], -547, -560, M['amt'])) for a in [math.radians(q) for q in (5, 175, -38, -142, -90)]]
    p.append(lx(0, DC, [(-558, 0), (-558, 52), (-566, 50), (-572, 40), (-572, 0)], D, 48)); GP = [(1162, 218), (1205, 216), (1205, 221), (1202, 222), (1202, 226), (1205, 227), (1205, 233), (1202, 234), (1202, 238), (1205, 239), (1205, 250), (1174, 252)]; p += ps(GP, 23, 26.4, G, .5); c = V3(1183, 236, 26.4)
    for s in (1, -1): p.append(axl((c[0], s * 25.6, c[2]), (0, s, 0), [(0, 0), (0, 5.6), (2, 5.6), (2.8, 4.8), (2.8, 0)], S_, 26)); p.append(bevel(prof_([(c[0] - 1, c[2] - 5), (c[0] + 1, c[2] - 5), (c[0] + 2, c[2] + 5), (c[0], c[2] + 5)], s * 27.6, s * 28.7, K), .1, 1, 24))
    p += ps([(1171, 200), (1274, 192), (1277, 194), (1277, 202), (1172, 214)], 23, 26.6, D, .8); [p.append(drape(txs(t_, a, b_, 24, s, L_, h, 1), T, s)) for s in (1, -1) for t_, a, b_, h in (('MODEL 7 NIGHT CLANKER', (1214, 231), (1294, 224), 5.6), ('TWELVE CELL DRUM / SERIAL 07-BK', (1214, 240), (1307, 233), 4.4))]
    ln(p, T, [(1198, 262), (1280, 253), (1316, 249)], S_, .5, .14, 8); ln(p, T, [(1198, 258), (1280, 249.4), (1316, 245)], K, .7, .12, 8); ln(p, T, [(1270, 188), (1318, 213)], S_, .5, .14, 6)
    Q_ = [(1186, 272), (1285, 266), (1318, 262), (1347, 265), (1345, 288), (1335, 308), (1307, 325), (1299, 340), (1212, 344), (1190, 344)]; o2 = bevel(tidy(pb(Q_, 20, B, 0)), 1.6, 1, 24); p.append(o2); T2 = tree(o2); [ln(p, T2, [(1200, 287 + 9 * i), (1283, 281 + 9 * i)], K, 1.5, .16, 7) for i in range(3)]; [ln(p, T2, [(1200, 290.4 + 9 * i), (1283, 284.4 + 9 * i)], S_, .4, .16, 7) for i in range(3)]; ln(p, T2, [(1285, 268), (1292, 276), (1291, 318), (1284, 340)], K, .9, .16, 6)
    p += ps([(1256, 316), (1281, 314), (1285, 327), (1261, 329)], 19, 23.2, M['amp'], .6); p += ps([(1244, 328), (1255, 314), (1258, 330)], 19.4, 20.5, K, .1); [p.append(axl((V3(1318, 278, 20)[0], s * 19.4, V3(1318, 278, 20)[2]), (0, s, 0), [(0, 0), (0, 3), (1.4, 3), (1.8, 2.4), (1.8, 0)], S_, 18)) for s in (1, -1)]
    p.append(one([(-566, 0, -78), (-575, 0, -90), (-590, 0, -96), (-606, 0, -95)], 3.4, D, 10)); p += [one([(-572, s * 6, -70 - 5 * i), (-580, s * 6, -66 - 5 * i)], 1.3, G, 8) for s in (1, -1) for i in range(3)]; return J('Receiver', [k for k in p if k])
def build_drum():                                                                             # twelve-cell energy drum: dark core, lit cells, six framed glass covers, purple hub
    global GLW, GLB_
    A, D, B, K, G, U_, S_ = M['amr'], M['amd'], M['amb'], M['amk'], M['amg'], M['amp'], M['ams']; p = []; W_ = lambda r, a: (r * math.cos(a), DC + r * math.sin(a))
    sec = lambda x0, x1, r0, r1, a0, a1, m, b=.5, n=6: bevel(tidy(xprism([W_(r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)] + [W_(r0, a1 - (a1 - a0) * i / n) for i in range(n + 1)], min(x0, x1), max(x0, x1), m)), b, 1, 30)
    p.append(lx(0, DC, [(-484, 0), (-484, 40), (-488, 44), (-540, 44), (-546, 40), (-546, 0)], K, 48)); p.append(lx(0, DC, [(-477, 25), (-477, 34), (-479, 35.4), (-485, 35.4), (-485, 25)], U_, 56)); p.append(lx(0, DC, [(-475.4, 21), (-475.4, 24.6), (-477, 25.6), (-484, 25.6), (-484, 21)], M['amt'], 56)); p.append(lx(0, DC, [(-543, 40), (-543, 63), (-547.4, 63), (-547.4, 40)], U_, 56)); GTB.append(lx(0, DC, [(-484, 36), (-485.4, 58), (-488, 62), (-541, 63), (-541, 61.6), (-489, 60.6), (-486.6, 57), (-485.4, 36)], M['lens'], 60))
    for i in range(6):
        a = math.radians(30 + 60 * i); q = math.radians(60 * i); p.append(sec(-486, -543, 57, 65.2, a - .075, a + .075, A, .8, 2)); p.append(sec(-481.6, -490, 40, 65.6, a - .16, a + .16, A, 1.2, 4)); p.append(sec(-480.4, -483, 45, 60, a - .10, a + .10, G if i % 2 else U_, .5, 4)); p.append(sec(-484, -487.4, 52, 62.4, a + .20, a + .846, U_ if i % 2 else S_, .5, 6))
        p.append(sec(-489, -541, 60.6, 62.6, q - .30, q - .26, A, .2, 1)); p.append(sec(-489, -541, 60.6, 62.6, q + .26, q + .30, A, .2, 1)); p.append(sec(-490.6, -493, 60.8, 62.4, q - .28, q + .28, A, .2, 4)); p.append(sec(-537, -539.4, 60.8, 62.4, q - .28, q + .28, A, .2, 4))
        for d in (-.26, .26): c = W_(50, q + d); p.append(axl((-490, c[0], c[1]), (-1, 0, 0), [(0, 0), (0, 6), (9, 6.4), (9, 5.6), (12, 5.6), (12, 6), (48, 6), (48, 0)], B, 16)); GLB_.append(axl((-503, c[0], c[1]), (-1, 0, 0), [(0, 5), (0, 6.7), (3, 6.7), (3, 5), (0, 5)], M['red'], 16)); GLB_ += [sec(-509, -528, 56, 57.2, q + d - .06, q + d - .03, M['red'], .1, 1), sec(-509, -528, 56, 57.2, q + d + .03, q + d + .06, M['red'], .1, 1), sec(-512, -524, 56, 57.0, q + d - .015, q + d + .015, M['red'], .1, 1)]
        GLB_ += [sec(-483.2, -484.4, 40, 42, q - .28, q + .28, M['red'], .1, 5), sec(-483.2, -484.4, 47, 48, q - .16, q + .16, M['red'], .1, 4), sec(-530, -533, 58, 58.8, q - .2, q + .2, M['red'], .1, 4), sec(-532, -538, 56, 57.4, q - .06, q + .06, M['red'], .1, 2)]
    for i in range(6):                                                                        # lit cell ladders behind each cover, spokes on the front face
        q = math.radians(60 * i)
        for k in range(7): w = (.05, .10, .15, .19, .15, .10, .05)[k]; GLB_.append(sec(-506 - k * 3.6, -507.8 - k * 3.6, 58.2, 59, q - w, q + w, M['red'], .1, 4))
        p.append(sec(-500, -536, 55.6, 58.6, q - .035, q + .035, B, .3, 2))                 # carrier strip the ladder rungs sit on
        p.append(sec(-531, -536, 42, 58.6, q - .05, q + .05, B, .3, 2))
        for k in range(-3, 4): GLB_.append(sec(-483.6, -484.8, 49.6, 55.4 - abs(k) * .9, q + k * .085 - .02, q + k * .085 + .02, M['red'], .1, 1))
    return J('Drum', [k for k in p if k])
def build_optic():                                                                            # wide holo: thin open hood you look straight through, clamp base, battery block
    global GLW, GLB_
    A, D, B, K, S_ = M['amr'], M['amd'], M['amb'], M['amk'], M['ams']; p = []; H = lambda w, z0, z1, c=4.0: [(w, z0), (w, z1 - c - 6), (w - 3.6, z1 - .6), (w - 5.4, z1)]
    o = oct_([(-577.74, H(18, 37, 63.4)), (-579.22, H(18.4, 36, 64.4)), (-604.38, H(18.4, 36, 64.4)), (-614, H(18.4, 36, 58))], D, .8); o = cut(o, prof_([(-605.12, 80), (-605.12, 65), (-620.08, 42), (-620.08, 80)], -40, 40, K)); o = cut(o, ploft([(-565.9, H(15.6, 40.4, 61.8)), (-638.32, H(15.6, 40.4, 61.8))], K, 0)); p.append(o); T = tree(o)
    GPN.append(xprism([(-15.4, 40.6), (15.4, 40.6), (15.4, 52), (12.4, 61), (-12.4, 61), (-15.4, 52)], -582.624, -582.18, M['lens'])); zc = 54.0; xr = -583.216; ar = lambda r, a0, a1, w: GLW.append(one([(xr, r * math.cos(math.radians(a)), zc + r * math.sin(math.radians(a))) for a in [a0 + (a1 - a0) * i / 10 for i in range(11)]], w, M['cya'], 6)); [ar(6.4, a, a + 74, .24) for a in (8, 98, 188, 278)]; [GLW.append(one([(xr, 5.2 * math.cos(a), zc + 5.2 * math.sin(a)), (xr, 8.2 * math.cos(a), zc + 8.2 * math.sin(a))], .22, M['cya'], 6)) for a in (0, math.pi / 2, math.pi, -math.pi / 2)]; GLW.append(axl((xr, 0, zc), (-1, 0, 0), [(0, 0), (0, .45), (.3, .45), (.3, 0)], M['cya'], 10))
    p.append(bevel(tidy(prof_([(-577.296, 33), (-615.52, 32), (-615.52, 37), (-577.296, 38.4)], -18.6, 18.6, B)), .9, 1, 24)); GLW.append(xprism([(-9, 35), (9, 35), (9, 36.8), (-9, 36.8)], -577, -576.852, M['cya'])); p.append(bevel(tidy(prof_([(-579.22, 26), (-632.24, 26), (-632.24, 33.6), (-579.22, 33.6)], -14.6, 14.6, D)), 1.0, 1, 24)); p.append(bevel(tidy(prof_([(-614, 32), (-643.64, 30), (-643.64, 38), (-636.04, 42), (-615.52, 42)], -13, 13, D)), 1.4, 1, 24)); p.append(bx(-617.04, -633.76, 9.6, 41, 43.2, K, .6)); [p.append(bx(-618.56 - 4 * i, -620.08 - 4 * i, 8, 42.8, 43.8, B, .2)) for i in range(4)]
    for s in (1, -1):
        p.append(bevel(prof_([(-602.16, 22.6), (-615.52, 22.6), (-615.52, 34), (-602.16, 34)], s * 13, s * 19.4, B), 1.2, 1, 24)); p.append(axl((-610.3, s * 19, 28.4), (0, s, 0), [(0, 0), (0, 4), (1.6, 4), (1.6, 2.8), (.6, 2.6), (.6, 0)], S_, 20)); p.append(axl((-628.44, s * 12.6, 38.4), (0, s, 0), [(0, 0), (0, 5.4), (2, 5.4), (2.6, 4.6), (1.4, 3.6), (1.4, 0)], S_, 22)); p.append(axl((-585.14, s * 14.4, 29.6), (0, s, 0), [(0, 0), (0, 2.6), (1.2, 2.6), (1.2, 1.4), (.4, 1.2), (.4, 0)], S_, 16))
        GLW += [one([(-603.64 + 5.4 * math.cos(a), s * 18.7, 48 + 5.4 * math.sin(a)) for a in [math.radians(a0 + 74 * i / 8) for i in range(9)]], .2, M['cya'], 5) for a0 in (8, 98, 188, 278)] + [bevel(prof_([(-597.72, 40.4), (-608.82, 40.4), (-608.82, 41.4), (-597.72, 41.4)], s * 18.5, s * 18.8, M['cya']), .05, 1, 24)]
    return J('Optic', [k for k in p if k])
def build_grip():                                                                             # swept grip: bronze spine frame, purple core, three checkered finger pads, gold ribs
    A, D, B, K, G, U_, S_ = M['amr'], M['amd'], M['amb'], M['amk'], M['amg'], M['amp'], M['ams']; p = []
    B0 = [V3(u, v, 8)[::2] for u, v in ((1262, 566), (1300, 566))]; PM = [(-622, -58), (-630, -80), (-632, -94), (-634, -104), (-638, -118), (-645, -133), (-646, -140), (-653, -154), (-651, -166), (-654, -174), (-660, -178), (-672, -178.6), (-684, -174.6), (-697.6, -165), (-701, -157), (-697, -143), (-687, -118), (-671.6, -94), (-664, -78), (-661, -58)]
    o = bevel(tidy(prof_(PM, -15.4, 15.4, A)), 3.6, 2, 24); p.append(o); T = tree(o)
    XF = lambda z: np.interp(-z, [58, 80, 94, 104, 118, 133, 140, 154, 166, 174], [622, 630, 632, 634, 638, 645, 646, 653, 651, 654]); nr = lambda L: [(-max(-V3(u, v, 16)[0], XF(V3(u, v, 16)[2]) + 3.4), V3(u, v, 16)[2]) for u, v in L]
    pm = lambda L, y0, y1, m, b=.6: [bevel(yprism(tri(L), min(s * y0, s * y1), max(s * y0, s * y1), m), b, 1, 24) for s in (1, -1)]; wrap = lambda z0, z1, w, m, e=.9: bevel(tidy(prof_([(-XF(z0) + e, z0), (-XF(z1) + e, z1), (-XF(z1) - 9, z1), (-XF(z0) - 9, z0)], -w, w, m)), 1.4, 2, 24)
    p += pm(nr([(1222, 404), (1268, 402), (1290, 414), (1301, 450), (1309, 492), (1300, 520), (1278, 545), (1246, 548), (1244, 505), (1234, 480), (1232, 462), (1222, 440)]), 13, 16.2, U_, .4)
    PD = [rcq([(1220, 410), (1262, 410), (1278, 421), (1270, 432), (1224, 434)], 3, 3), rcq([(1232, 456), (1262, 452), (1274, 444), (1284, 446), (1288, 460), (1280, 476), (1234, 477)], 3, 3), rcq([(1243, 500), (1276, 494), (1286, 484), (1296, 486), (1298, 506), (1284, 524), (1246, 528)], 3, 3)]
    p.append(wrap(-90, -160, 15.0, U_, .5))
    for z0, z1 in ((-96, -107), (-117, -129), (-138, -152)): p.append(wrap(z0, z1, 14.4, D, 1.3))
    for z0, z1, m_ in ((-110, -113.4, G), (-131.4, -134.6, G), (-154, -164, U_)): p.append(wrap(z0, z1, 15.4, m_, 1.7))
    for L in PD: p += pm(nr(L), 14, 17.0, D, .5); c = np.mean(L, 0); knurlT(p, T, [(c[0] + 9 + (u - c[0]) * .5, c[1] + (v - c[1]) * .74) for u, v in L], D, 2.7, 1.7)
    p = [q for x in p for q in (x if isinstance(x, (list, tuple)) else [x])]; p += pm(nr([(1230, 443), (1240, 445), (1264, 440), (1266, 444), (1242, 450), (1230, 448)]), 13, 17.6, G, .5); p += pm(nr([(1240, 486), (1256, 488), (1277, 481), (1279, 485), (1256, 494), (1240, 492)]), 13, 17.6, G, .5)
    RB = rcq([(1300, 346), (1281, 347), (1264, 374), (1270, 392), (1296, 408), (1306, 430), (1322, 486), (1337, 500), (1332, 466), (1318, 432), (1302, 402), (1292, 372), (1294, 352)], 3, 3); p += ps(RB, 12, 16.4, D, .8); T2 = tree(p[-2]); [ln(p, T2, [(1298 - 0 * i, 351 + 5 * i), (1284 + 2.4 * i, 354 + 5 * i), (1272 + 4 * i, 375 + 1.6 * i), (1277 + 3 * i, 388 - i), (1300 + 2 * i, 405 - i), (1310 + 2.6 * i, 430), (1326 + 2 * i, 484)], K, .7, .14, 6) for i in range(3)]
    ln(p, T, [(1250, 341), (1240 + 6, 360), (1250, 399), (1270, 401), (1294, 413), (1304, 450), (1313, 490), (1304, 522), (1280, 548), (1246, 552)], S_, .7, .2, 6); [ln(p, T, [(1254, 350 + 4 * i), (1268 - .8 * i, 348 + 4 * i)], S_, .45, .14, 5) for i in range(9)]; p += ps(rcq([(1306, 551), (1309, 535), (1326, 523), (1336, 531), (1332, 538)], 2, 2), 14, 16.0, U_, .4); ln(p, tree(p[-2]), [(1308, 549), (1334, 534)], S_, .6, .2, 5); p.append(bevel(tidy(prof_([(-652.4, -170.6), (-664, -172.4), (-682, -168.4), (-700.6, -157), (-699.4, -164.6), (-685, -175.2), (-672, -179.4), (-660, -178.8), (-653, -174.6)], -16.2, 16.2, U_)), 1.2, 1, 24)); return J('Grip', [k for k in p if k])
def build_trigger(): return J('Trigger', [bevel(prof_([(-590, -58), (-599, -58), (-598, -70), (-592, -82), (-586, -87), (-583, -85), (-588, -74)], -3.4, 3.4, M['amg']), 1.2, 2, 30)])
def both_(p, L, y0, y1, m):
    for s in (1, -1): p.append(bevel(tidy(prof_(L, min(s * y0, s * y1), max(s * y0, s * y1), m)), .5, 1, 24))
def build_stock():                                                                            # folding skeleton stock: gold hinge, rubber cheek rest, purple rods and struts, butt pad
    A, D, B, K, G, U_, S_ = M['amr'], M['amd'], M['amb'], M['amk'], M['amg'], M['amp'], M['ams']; p = []
    p.append(bevel(tidy(pb([(1288, 180), (1312, 182), (1322, 214), (1328, 262), (1318, 262), (1318, 214)], 17, A, 0)), 1.6, 1, 24)); p.append(bevel(tidy(pb([(1318, 186), (1345, 180), (1366, 188), (1370, 200), (1363, 247), (1329, 250), (1322, 214)], 17.4, G, 0)), 2.4, 1, 24)); c = V3(1347, 226, 17.4)
    ring_ = lambda c, y, R_, r, s: [axl((c[0], s * (y - 4), c[2]), (0, s, 0), [(0, 0), (0, R_), (5.4, R_), (7, R_ - 1.6), (6.6, r + .4), (4, r), (4, 0)], G, 36), axl((c[0], s * (y - 4), c[2]), (0, s, 0), [(3, 0), (3, r - .4), (6.4, r - .4), (7.2, r - 1.6), (6.6, r * .5), (4.6, r * .42), (4.6, 0)], S_, 28)]
    for s in (1, -1): p += ring_(c, 17.4, 11, 7, s) + ring_(V3(1465, 297, 12), 12, 9.4, 5.6, s) + ring_(V3(1527, 245, 12), 12, 9.8, 5.6, s)
    X = None; p.append(bevel(tidy(pb(rcq([(1345, 262), (1378, 256), (1412, 249), (1470, 244), (1474, 252), (1473, 300), (1468, 312), (1452, 312), (1440, 296), (1420, 281), (1382, 277), (1376, 284), (1347, 284)], 3, 3), 11, B, 0)), 1.4, 1, 24)); T = tree(p[-1]); [p.append(axl((V3(u, v, 11)[0], s * 10.6, V3(u, v, 11)[2]), (0, s, 0), [(0, 0), (0, 2.6), (1.0, 2.6), (.4, 1.4), (.4, 0)], S_, 16)) for u, v in ((1429, 258), (1459, 257)) for s in (1, -1)]; ln(p, T, [(1350, 268), (1410, 259), (1470, 250)], K, .6, .14, 6)
    for q in ([(1362, 213), (1470, 206), (1540, 202)], [(1334, 257), (1400, 243), (1470, 235), (1500, 250)]): p += both(lambda s: one([(V3(u, v, 7)[0], s * 7, V3(u, v, 7)[2]) for u, v in q], 3.4, U_, 12))
    p.append(one([(V3(1500, 186, 0)[0], 0, V3(1500, 186, 0)[2]), (V3(1545, 184, 0)[0], 0, V3(1545, 184, 0)[2])], 6.0, D, 18)); p.append(one([(V3(1465, 262, 0)[0], 0, V3(1465, 262, 0)[2]), (V3(1520, 258, 0)[0], 0, V3(1520, 258, 0)[2])], 5, D, 16))
    SD_ = lambda f=0.0: [(15.4 - f, 7), (15.4 - f, 15 - f * .4), (12.6 - f, 23.6 - f), (7 - f * .5, 28.8 - f)]; o = oct_([(-712, SD_(.6)), (-714, SD_()), (-734, SD_()), (-816, SD_()), (-822, SD_(1.4))], A, .8); o = cut(o, ploft([(-700, SD_(4.4)), (-900, SD_(4.4))], K, 0), prof_([(-700, 0), (-722, 0), (-722, 12), (-736, 7), (-700, 7)], -40, 40, K)); p.append(o)
    CK = rcq([(1386, 180), (1397, 186), (1500, 183), (1510, 176), (1517, 181), (1538, 236), (1520, 262), (1506, 256), (1478, 212), (1464, 194), (1416, 196), (1398, 232), (1385, 230), (1388, 200)], 2, 2); q = ps(CK, 10.6, 15, A, 1.2); WN = rcq([(1489, 197), (1504, 195), (1517, 222), (1508, 233), (1502, 228)], 2, 2); p += [cut(k, prof_([q2(u, v, 15) for u, v in WN], s * 5, s * 40, K)) for k, s in zip(q, (1, -1))]
    PD_ = [(15.9, 17), (13.6, 24.6), (7.6, 30.0)]; p.append(oct_([(-815, SD_(.8)), (-822.4, SD_(.8)), (-824, SD_(2.2))], D, .6)); p.append(bevel(tidy(ploft([(-724, PD_), (-816, PD_)], M['amu'], 0)), 2.4, 2, 24)); TR = tree(p[-1]); knurlT(p, TR, [(1386, 162), (1496, 154), (1503, 160), (1499, 178), (1404, 183), (1392, 176)], M['amu'], 2.7, .5)
    p.append(bevel(tidy(pb([(1383, 229), (1397, 232), (1372, 290), (1362, 294), (1346, 293), (1344, 288), (1361, 285)], 13, G, 0)), 1.4, 1, 24)); [p.append(axl((V3(1396, 219, 15)[0], s * 14.6, V3(1396, 219, 15)[2]), (0, s, 0), [(0, 0), (0, 3), (1.2, 3), (1.4, 1.6), (.6, 1.4), (.6, 0)], S_, 16)) for s in (1, -1)]
    fz = lambda u, v, y: V3(u, v, y)[::2]; ST = [(-781, -39), (-782.6, -52.8), (-793.8, -57.6), (-838, -105), (-845, -105), (-845, -92), (-824, -73), (-800, -51), (-800, -39)]; o = prof_(ST, -12, 12, D); o = cut(o, prof_([(-800, -57.5), (-803, -57.5), (-830, -83.5), (-830, -89), (-827, -89), (-800, -61)], -40, 40, K)); p.append(bevel(tidy(o), 1.6, 1, 24)); TS = tree(p[-1]); both_(p, [(-786, -46), (-790, -46), (-838, -94), (-838, -101), (-834, -99), (-787, -51.5)], 10, 13.0, U_); both_(p, [(-803, -53.4), (-806, -53.4), (-834, -81), (-834, -85), (-803, -55.8)], 10, 13.2, U_)
    SP = [fz(1496, 262, -11), fz(1540, 262, 11), fz(1544, 200, 11), fz(1552, 200, 11), fz(1548, 402, 11), fz(1524, 406, 11), fz(1504, 402, 0), fz(1498, 384, -11), fz(1503, 346, -11), fz(1497, 300, -11)]; o = prof_(SP, -11, 11, U_); o = cut(o, *[prof_([q2(u, v, 11) for u, v in rcq([(1509, 286), (1521, 284), (1521, 340), (1510, 342)], 3, 3)], -40, 40, K)]); p.append(bevel(tidy(o), 1.6, 1, 24)); [p.append(axl((V3(1515, 377, 11)[0], s * 9, V3(1515, 377, 11)[2]), (0, s, 0), [(0, 0), (0, 9), (3.4, 9), (4, 8), (3, 5.6), (1.4, 5), (1.4, 0)], B, 26)) for s in (1, -1)]
    p.append(bevel(tidy(pb(rcq([(1520, 170), (1542, 169), (1553, 178), (1558, 200), (1550, 262), (1550, 384), (1540, 402), (1538, 398), (1546, 380), (1549, 280), (1550, 210), (1540, 186), (1520, 182)], 3, 3), 13.4, A, 0)), 1.8, 1, 24)); p.append(bevel(tidy(pb(rcq([(1552, 169), (1562, 174), (1574, 196), (1573, 214), (1566, 262), (1563, 380), (1548, 402), (1528, 406), (1546, 384), (1548, 262), (1557, 206), (1552, 184), (1540, 169)], 3, 3), 15.6, D, 0)), 3.0, 2, 24)); TP = tree(p[-1]); ln(p, TP, [(1552, 264), (1552, 380), (1536, 402)], S_, .6, .2, 6); return J('Stock', [k for k in p if k])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bkx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('amu', '#1b1b1c', '#131314', {'metal': 0, 'rough': 0.78, 'wear': '#3a3a3a', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.3}), ('amr', '#7a7771', '#66635e', {'metal': 0.85, 'rough': 0.3, 'wear': '#b4b0a8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.35}), ('amd', '#35322f', '#2b2927', {'metal': 0.7, 'rough': 0.34, 'wear': '#8a867e', 'edge': 0.8, 'scratch': 0.35, 'dirt': 0.3}), ('amb', '#514c43', '#433f37', {'metal': 0.75, 'rough': 0.34, 'wear': '#98917f', 'edge': 0.9, 'scratch': 0.45, 'dirt': 0.4}), ('amk', '#0b0b0c', '#080809', {'metal': 0.3, 'rough': 0.5, 'wear': '#2a2a2a', 'edge': 0.2, 'scratch': 0.05}), ('amg', '#a8854a', '#94733c', {'metal': 0.9, 'rough': 0.26, 'wear': '#e0c48c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.35}), ('amt', '#6e552c', '#5e4824', {'metal': 0.85, 'rough': 0.32, 'wear': '#b08e54', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.3}), ('amp', '#4c2c62', '#3c224e', {'metal': 0.75, 'rough': 0.26, 'wear': '#8a70b0', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.2}), ('amc', '#1b1b1c', '#121213', {'metal': 0.35, 'rough': 0.42, 'wear': '#4a4a4a', 'edge': 0.4, 'scratch': 0.1, 'dirt': 0.15}), ('ams', '#a09c94', '#8c8880', {'metal': 0.9, 'rough': 0.28, 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.1}), ('aml', '#c8b080', '#b8a070', {'metal': 0.6, 'rough': 0.34, 'edge': 0, 'scratch': 0, 'dirt': 0}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102500 + i, **k)
    paints(); energy('red', '#2ae8dc', 1.0); GLB_.clear()
    energy('cya', '#2ff0e0', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('bkx_frs_gls', '#2c4a58', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Shroud', build_shroud), ('Barrel', build_barrel), ('FSight', build_fsight), ('Tube', build_tube), ('Pump', build_pump), ('Cowl', build_cowl), ('Receiver', build_receiver), ('Drum', build_drum), ('Optic', build_optic), ('Grip', build_grip), ('Trigger', build_trigger), ('Stock', build_stock)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN), ('GlassTubes', GTB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('GRIP', *V3(1268, 470, 0)[::2]); print('TRIG', -588, -72); print('FORE', *V3(750, 440, 0)[::2]); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'BLACK CLANKER', {}, {k_: v_ for k_, v_ in {'Trigger': at3(-593, 0, -60), 'Drum': at3(-515, 0, DC), 'Pump': at3(-300, 0, -50)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
