# MAMA'S TOYS arc tube rifle (game id mam, build id mtx). Traced through the photo camera (refcam/mtx_vp.py) on Rare Grade/Mama's Toys.jpg. Maker words and marks are our own.
# Moving: Mag (with GlowCyanMag and OpticFrostMag), Trigger. Glow: GlowCyan (arcs, range plate, scale); glass: OpticGlass (arc tube, range plate and beam).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'mtx_vp.py'\""))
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
SEGS = {'A': '0,0 .5,1 1,0;.2,.4 .8,.4', 'B': '0,0 0,1 .8,1 .8,.5 0,.5;.8,.5 1,.25 .8,0 0,0', 'C': '1,1 0,1 0,0 1,0', 'E': '1,1 0,1 0,0 1,0;0,.5 .8,.5', 'K': '0,0 0,1;1,1 0,.5 1,0', 'L': '0,1 0,0 1,0', 'R': '0,0 0,1 1,1 1,.5 0,.5 1,0', 'W': '0,1 .25,0 .5,.6 .75,0 1,1', 'Z': '0,1 1,1 0,0 1,0', '1': '.5,0 .5,1', '0': '0,0 0,1 1,1 1,0 0,0'}
def vt(s_, a, b, w, Y, s, m, r=.35):                                                        # stroke lettering climbing the gun from a up to b, w px wide
    out = []; n = len(s_); dv = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
    for i, ch in enumerate(s_):
        for st in SEGS.get(ch, '').split(';'):
            Q = [tuple(map(float, q.split(','))) for q in st.split()]
            if len(Q) > 1: out.append(rim([(a[0] + dv[0] * (i + .72 * x) - (1 - y) * -w, a[1] + dv[1] * (i + .72 * x)) for x, y in Q], Y, s, m, r))
    return out
def cylz(x, y, z0, z1, prof, m, n=40): return lathe3(at3(x, y, z0), at3(x, y, z1), prof, m, n)
def helix(x, y, z0, z1, r, N, w, m): return one([(x + r * math.cos(2 * math.pi * i / 18), y + r * math.sin(2 * math.pi * i / 18), z0 + (z1 - z0) * i / (18 * N)) for i in range(18 * N + 1)], w, m, 6)
def helx(y, z, x0, x1, r, N, w, m): return one([(x0 + (x1 - x0) * i / (18 * N), y + r * math.cos(2 * math.pi * i / 18), z + r * math.sin(2 * math.pi * i / 18)) for i in range(18 * N + 1)], w, m, 6)
def band(P, Y0, Y1, m, s=1): return yprism(tri(mx(P, (Y0 + Y1) / 2)), min(s * Y0, s * Y1), max(s * Y0, s * Y1), m)
GDG, FRD = [], []                                                                           # mag glow and mag window, leave with the mag
ZA, ZB, RT = -45.6, -76.0, 12.4                                                             # arc tube axes and glass radius
def MM(P, y): return [CAM.proj(x, y, z)[:2] for x, z in P]                                  # mm points -> photo px on plane y, so cq can take either
def HX(e=0): return hs([(13.5 + e * .6, 31.8 + e), (26.2 + e, 1.0), (14.2 + e * .6, -31.6 - e)])
def RC(e=0): return hs([(14.6 + e * .5, 32 + e), (16.4 + e, 30.0 + e * .4), (28 + e, -14.5), (28.6 + e, -42), (19.6 + e, -105), (15.8 + e * .6, -117 - e)])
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
def arcs(L, seed, y0=0, amp=4.5, r=.62, k=3):                                               # lightning: a bright core with thinner strands and forks round it
    import random as _r; g = _r.Random(seed); C = [CAM.at_y(u, v, 0)[:2] for u, v in L]; C = [(a, b) for a, b in spl_(C, 3)]
    for j in range(k):
        ph = g.uniform(0, 6); sc = .5 if j == 0 else 1.3; P = [(x + g.uniform(-1, 1), y0 + amp * math.sin(i * .5 + ph) + g.uniform(-.8, .8), z + g.uniform(-1, 1) * sc + (0 if j == 0 else 1.6 * math.sin(i * .9 + ph))) for i, (x, z) in enumerate(C)]
        GLW.append(one(P, r * (1.2 if j == 0 else .5), M['cya'], 5))
        for _ in range(4):
            i = g.randrange(2, len(P) - 3); b = [P[i]]; d = g.choice((-1, 1))
            for _ in range(4): b.append((b[-1][0] - g.uniform(1, 4), b[-1][1] + g.uniform(-1.4, 1.4), b[-1][2] + d * g.uniform(-.3, 1.6)))
            GLW.append(one([(x, max(-8, min(8, y)), max(min(z, P[i][2] + 5), P[i][2] - 5)) for x, y, z in b], .22, M['cya'], 4))
def bend(xc, zc, R, x1, sg=1, n=20): return [(x1, 0, zc + R)] + [(xc + sg * R * math.sin(math.pi * i / n), 0, zc + R * math.cos(math.pi * i / n)) for i in range(n + 1)]
def build_barrel():                                                                         # six-sided finned shroud: folded diagonal grooves on every wall, hollow blue-rimmed mouth
    F_, K, D, H, B, A = M['fin'], M['blk'], M['gud'], M['drk'], M['blu'], M['stl']; p = []
    a = lambda u, v, y: CAM.at_y(u, v, y)[0]; e0, e1, e2 = a(678, 241, 14), a(649, 295, 26), a(600, 344, 14)
    side = [(4, 40), (e0, 40), (e0, 31.8), (e1, 1.0), (e2, -31.6), (e2 + 4, -40), (4, -40)]
    core = xprism(HX(-2.4), -1.5, e1 - 6, K); core = cut(core, xprism(HX(-6), 6, -34, H)); core = cut(core, yprism(tri([(4, 40), (e0 + 3, 40), (e0 + 3, 31.8), (e1 + 3, 1.0), (e2 + 3, -31.6), (e2 + 6, -40), (4, -40)]), -50, 50, K), op='INTERSECT'); p.append(core)
    o = xprism(HX(0), -2.0, e0 - 4, F_); o = cut(o, xprism(HX(-3), 6, e0 - 20, F_)); o = cut(o, yprism(tri(side), -50, 50, F_), op='INTERSECT')
    g0, gm, g2 = a(382, 252, 13.5), a(343.5, 315, 26), a(291, 366, 14); dm, dl = gm - g0, g2 - gm; pt = (a(186, 262, 13.5) - a(678, 241, 14)) / 25.0; w = 1.6
    for i in range(0, 40):
        x0 = e0 + pt * (i + 1) if i >= 0 else e0 - pt * -i; x0 = e0 + pt * (i + 1)
        if i < 0: continue
        for (ua, ub) in ((1, 1), (-1, -1)):
            P = [(x0 - w, 36), (x0 - w, 31.8), (x0 + dm - w, 1.0), (x0 + dm + dl - w, -31.6), (x0 + dm + dl - w + 3, -36), (x0 + dm + dl + w + 3, -36), (x0 + dm + dl + w, -31.6), (x0 + dm + w, 1.0), (x0 + w, 31.8), (x0 + w, 36)]
            lo, hi = (7, 40) if ua > 0 else (-40, -7); up = [P[k] for k in (0, 1, 2, 7, 8, 9)]; dn = [P[k] for k in (2, 3, 4, 5, 6, 7)]
            for Q in (up, dn):
                if min(q[0] for q in Q) < 4: o = cut(o, yprism(tri(Q), lo, hi, F_))
    p.append(bevel(o, .45, 1, 30))
    # extra grooves that start below the front edge are carried by the same pitch
    r_ = xprism(HX(.4), 1.0, -2.6, B); r_ = cut(r_, xprism(HX(-1.1), 6, -8, B)); p.append(fin(r_, .5))
    p.append(xprism([(-8, 12), (8, 12), (10, 0), (8, -12), (-8, -12), (-10, 0)], -20, -34, D)); p.append(lx(0, 0, [(-12, 5.2), (-12, 8), (-24, 8), (-24, 5.2), (-12, 5.2)], A, 48)); GLW.append(lx(0, 0, [(-14.4, 0), (-14.4, 5), (-16, 5), (-16, 0)], M['cya'], 32))
    for s in (1, -1):
        p.append(xprism([(s * 8, -26), (s * 14, -26), (s * 19, -11), (s * 12, -11)], -4, -8, A)); p.append(one([(-6, s * 9, 14), (-8, s * 15, 8), (-8, s * 16, -6), (-6, s * 11, -14)], .5, D, 6))
        for i in range(8): p.append(one([(-3.8, s * (8.8 + i * .3), -25 + i * 1.8), (-3.8, s * (13.8 + i * .6), -25 + i * 1.8)], .3, D, 4))
    p.append(xprism(HX(-4), -33.5, -36, H))
    return J('Barrel', [q for q in p if q])
def build_rail():                                                                           # silver-topped rail with a lit range scale, nose block and two clamps
    G, D, K, A, S_, C = M['gry'], M['gud'], M['blk'], M['stl'], M['rim'], M['cya']; p = []; x0, x1 = -14, -634
    p.append(bevel(xprism(hs([(8.4, 37.4), (8.8, 36.6), (8.8, 27.0)]), x0 - 6, x1, D), .3, 1, 30)); T = tree(p[0]); p.append(bevel(xprism(hs([(6.6, 42.2), (8.6, 41.8), (8.9, 41.2), (7.4, 40.6), (9.0, 39.8), (9.0, 38.6), (7.2, 37.6), (7.2, 36)]), -45, x1, A), .3, 1, 30)); p.append(xprism(hs([(5.4, 44.9), (7.0, 44.2), (7.6, 42.6), (7.2, 41.4)]), -45, x1, M['wht']))
    o = xprism(hs([(10.4, 48.6), (13, 46.8), (13, 42.6), (12.2, 41.6), (12.6, 40.6), (12.6, 36.4), (9, 35.4)]), -5, -47, G); o = cut(o, xprism([(-9, 60), (9, 60), (9, 43.6), (-9, 43.6)], 6, -13, G)); p.append(fin(o, .7)); p.append(xprism([(-8.8, 44.4), (8.8, 44.4), (8.8, 31), (-8.8, 31)], -6, -12.5, D)); p.append(fin(xprism(hs([(11.8, 40), (11.8, 33), (10, 31)]), -5.4, -13.4, G), .5))
    for a, b in ((-421, -453.6), (-512, -571.4)):
        o = xprism(hs([(10, 48.9), (13.6, 47.0), (13.6, 43.6), (12.8, 42.8), (13.6, 42), (13.6, 38.4), (9.4, 36)]), a, b, G); p.append(fin(o, .7))
        for s in (1, -1): o = band(MM([(a + 7, 48.6), (a - 3, 48.6), (a - 3, 40), (a + 7, 40)], 13), 9, 14.6, G, s); p.append(fin(o, .7)); p.append(disc(*CAM.proj(a + 2, 14.6, 44.4)[:2], 14.8, 1.5, .8, s, K, 24))
    for s in (1, -1):
        GLW.append(pl(MM([(-29, 32.6), (-606, 32.6), (-606, 33.7), (-29, 33.7)], 8.8), 8.95, .5, .05, C, s, .05)); GLW.append(txs('MT', (184, 257.0), (196, 256.2), 9.0, s, C, 4.6, .8)); GLW.append(txs('ARC 08', (278, 249.4), (289, 249), 9.0, s, C, 1.8, .9)); GLW.append(txs('1 0 7', (1006, 221), (1024, 219.8), 9.0, s, C, 4.6, .8))
        for i in range(56): x = -42 - i * 10; p.append(pl(MM([(x, 34.4), (x - .5, 34.4), (x - .5, 35.4 + (i % 5 == 0) * .9), (x, 35.4 + (i % 5 == 0) * .9)], 8.8), 8.9, .3, .02, S_, s, .02))
        p.append(pl([(666, 222.6), (668.4, 222.4), (668.4, 238), (666, 238.4)], 9.0, .4, .05, K, s, .1))
    return J('Rail', [q for q in p if q])
def build_body():                                                                           # blue upper shell: panel seams, three perforated vents, maker name, white flash
    B, BD, G, K, H, W_, E_, D, A = M['blu'], M['bld'], M['gry'], M['blk'], M['drk'], M['wht'], M['bed'], M['gud'], M['stl']; p = []; a = lambda u, v, y: CAM.at_y(u, v, y)[0]; e0, e1, e2 = a(678, 241, 14), a(649, 295, 26), a(600, 344, 14)
    o = xprism(HX(.5), e2 + 2, -652, B); o = cut(o, yprism(tri([(e0 - .5, 40), (e0 - .5, 32), (e1 - .5, 1.0), (e2 - .5, -31.6), (e2, -40), (-655, -40), (-650, -10), (-640, 40)]), -50, 50, B), op='INTERSECT'); p.append(fin(o, .7)); T = tree(p[0]); p.append(xprism(HX(-3), e0 + 30, e0 - 4, K))
    V1 = [(649, 321), (651, 314), (664, 299), (671, 296), (794, 288), (799, 289), (808, 303), (805, 316), (800, 318), (656, 329), (650, 328)]; V2 = [(919, 306), (922, 300), (944, 280), (952, 278), (1028, 271.6), (1033, 274), (1032, 280), (1025, 296), (1020, 299), (924, 308.6)]; V3 = [(984, 238), (1022, 235.4), (1025, 239), (1025, 245), (1022, 247), (988, 249), (984.6, 246)]
    I1 = ([(655, 317), (667, 301.6), (723, 297.6), (729, 313), (727, 318.6), (658, 325)], [(731, 297), (792, 292.4), (803, 305), (800, 313), (742, 317.4)]); I2 = ([(927, 303), (946, 284), (978, 281.6), (969, 301)], [(983, 281.2), (1027, 277.6), (1021, 294.6), (975, 299)]); I3 = ([(988, 240.4), (1021, 238), (1021, 244.4), (989, 246.6)],)
    for s in (1, -1):
        for V, I, h in ((V1, I1, 1.3), (V2, I2, 1.3), (V3, I3, .9)):
            q = conf(cr(V, 1, .06), T, s, h, G); p.append(q); T1 = tree(q) if s > 0 else TT[V[0]]; TT[V[0]] = T1
            for Q in I: q = conf(Q, T1, s, .12, D, 3.0, .2); p.append(q); q = conf([(u + 1.0, v + 1.6) for u, v in Q], T1, s, .2, M['mes'], 3.0, .2); p.append(q); T2 = tree(q) if s > 0 else TT[Q[0]]; TT[Q[0]] = T2; p.append(holes([(u + 1.0, v + 1.6) for u, v in Q], T2, s, 3.1, .82, H)); addp(p, lnC(T1, Q + [Q[0]], s, K, .7, .12, 3))
        addp(p, lnC(T, [(693, 239), (697, 247), (700, 258), (774, 254), (806, 281), (832, 316), (876, 312)], s, BD, .55, .08, 4), lnC(T, [(884, 311), (920, 292), (950, 268), (966, 240), (976, 231), (1028, 228)], s, BD, .55, .08, 4), lnC(T, [(690, 293), (820, 285), (1036, 270)][:2], s, E_, .28, .06, 6), lnC(T, [(604, 343.4), (720, 335), (876, 320.6)], s, BD, .4, .06, 7))
        q = conf([(885, 310.6), (902, 292.4), (926, 290.6), (901, 309)], T, s, .22, W_, 4, .1); p.append(q)
        for t_, A0, B0, h_ in (("MAMA'S", (866, 254.6), (950, 247.6), 16.0), ('TOY COMPANY', (867, 270), (952, 262.6), 9.4), ('ARC-08-MT', (702, 282.6), (770, 278), 10.6), ('SEALED ARC DRIVE', (701, 249.6), (717, 248.6), 2.2), ('LOT 08', (701, 253.4), (712, 252.8), 2.2), ('MT-8', (731, 248), (738, 247.6), 1.8), ('INTAKE', (988, 253.6), (1006, 252.4), 2.4), ('MT', (680, 286), (688, 285.4), 6.0)):
            q = txs(t_, A0, B0, 27, s, W_, h_, .86)
            if q: p.append(drape(q, T, s, .22))
        for q in wing(845, 255, 14.5, 27, s, W_): p.append(drape(q, T, s, .22))
        for u, v in ((666, 283), (821, 318), (1029, 231), (1038, 261), (624, 335), (683, 280)): sr2(p, u, v, T, s, 2.6)
    return J('Body', [q for q in p if q])
TT = {}
def fq(P, hw, m, c=6.6, w=3.1): return bevel(tidy(cq(P, hw, hw, c, m, r=.02)), w, 1, 25)                 # body with double-faceted long edges
def utube(P, r, m, n=32):                                                                    # swept tube in the x-z plane with a fixed frame, so tight bends never pinch
    V, F = [], []; N = len(P)
    for i, (x, y, z) in enumerate(P):
        a, b = P[max(i - 1, 0)], P[min(i + 1, N - 1)]; dx, dz = b[0] - a[0], b[2] - a[2]; l = math.hypot(dx, dz); nx, nz = -dz / l, dx / l
        V += [tuple(at3(x + nx * r * math.cos(2 * math.pi * j / n), y + r * math.sin(2 * math.pi * j / n), z + nz * r * math.cos(2 * math.pi * j / n))) for j in range(n)]
    for i in range(N - 1): F += [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for j in range(n)]
    F += [tuple(range(n - 1, -1, -1)), tuple(range((N - 1) * n, N * n))]; q = _mesh('ut', V, F, m); bm = bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(q.data); bm.free(); return smooth_(q, 40) if 0 else mat(q, m)
def sr2(p, u, v, T, s, r):                                                                  # small socket screw standing on a leaning wall
    k = _pm(u, v, 24)
    for rr, h, m in ((r, .15, M['blk']), (r * .78, .3, M['stl2']), (r * .36, .42, M['blk'])):
        Q = [(u + rr * math.cos(i * math.pi / 7), v + rr * math.sin(i * math.pi / 7)) for i in range(14)]; q = conf(Q, T, s, h, m, 30, .4); p.append(q)
def build_tube():                                                                           # arc tube internals: collars, winding, bend liners, end cap; glass and lightning ride in their own parts
    A, D, K, SM, G, TE = M['stl'], M['gud'], M['blk'], M['smk'], M['gry'], M['tea']; p = []; xc, zc, R = -24.4, -60.8, 15.2
    U = bend(xc, zc, R, -384, 1); U = U + [(-152, 0, zc - R)]; GPN.append(utube(U, RT, M['lens'], 36)); GPN.append(lx(0, ZA, [(-492, 0), (-492, 11.4), (-655, 11.4), (-655, 0)], M['lens'], 32))
    for r_, rr in ((R, 4.6), (R + 6.8, 1.0), (R - 6.0, 1.0), (R + 9.4, .8)): p.append(one([(-30, 0, zc + r_)] + [(xc + r_ * math.sin(math.pi * i / 20), 0, zc + r_ * math.cos(math.pi * i / 20)) for i in range(21)] + [(-30, 0, zc - r_)], rr, SM if rr > 2 else A, 10))
    for s in (1, -1): p.append(one([(-30, s * 7.6, zc + (R + 3))] + [(xc + (R + 3) * math.sin(math.pi * i / 20), s * 7.6, zc + (R + 3) * math.cos(math.pi * i / 20)) for i in range(21)] + [(-30, s * 7.6, zc - (R + 3))], .8, A, 8)); p.append(one([(-30, s * 7.6, zc + (R - 3))] + [(xc + (R - 3) * math.sin(math.pi * i / 20), s * 7.6, zc + (R - 3) * math.cos(math.pi * i / 20)) for i in range(21)] + [(-30, s * 7.6, zc - (R - 3))], .8, D, 8))
    for z, x1 in ((ZA, -640), (ZB, -156)):
        p.append(lx(0, z, [(xc, 0), (xc, 3.4), (x1, 3.4), (x1, 0)], SM, 20)); p.append(lx(0, z, [(-28, 3), (-28, 10.6), (-30, 11.6), (-43, 11.6), (-44.6, 10.4), (-44.6, 3), (-28, 3)], TE, 56))
        for dz, y in ((7.4, 4), (-7.4, 4), (7.4, -4), (-7.4, -4)): p.append(one([(-44, y * 1.4, z + dz), (x1 if z == ZB else -385, y * 1.4, z + dz)], .55, D, 6))
        for x in (-22, -25.4): p.append(lx(0, z, [(x, 9.6), (x, 11.8), (x - 1.6, 11.8), (x - 1.6, 9.6), (x, 9.6)], A, 48))
    for i in range(11): x = -189 - i * 2.3; p.append(lx(0, ZA, [(x, 7.6), (x - .3, 11.4 - .25 * (i % 2)), (x - 1.5, 11.4 - .25 * (i % 2)), (x - 1.8, 7.6), (x, 7.6)], SM if i % 3 else TE, 48))
    p.append(lx(0, ZA, [(-188, 0), (-188, 7.8), (-215, 7.8), (-215, 0)], D, 40)); p.append(lx(0, ZA, [(-376, 11), (-376, 13.2), (-378, 13.8), (-386, 13.8), (-386, 11), (-376, 11)], TE, 64))
    for i in range(24): t = 2 * math.pi * i / 24; f = lambda x: (x, 13.7 * math.cos(t), ZA + 13.7 * math.sin(t)); p.append(one([f(-379), f(-384)], .5, K, 5))
    for z in (ZB,): p.append(lx(0, z, [(-150, 11.6), (-150, 13.6), (-158, 14.4), (-162, 14.4), (-162, 11.6), (-150, 11.6)], TE, 64))
    arcs([(238, 392), (246, 405), (265, 402), (285, 408), (298, 400), (312, 385), (330, 379), (350, 382), (370, 379), (385, 388), (405, 393), (420, 393), (430, 384), (440, 377), (455, 367), (466, 369)], 3, r=1.05, k=5); arcs([(506, 364), (520, 367), (540, 366), (556, 373), (568, 381), (585, 379), (600, 371), (615, 366), (630, 355), (650, 351), (672, 354), (690, 360), (706, 354), (722, 349), (732, 353)], 5, r=1.05, k=5)
    arcs([(238, 436), (262, 438), (280, 446), (298, 453), (318, 451), (338, 448), (352, 439), (365, 428), (378, 424), (395, 430), (410, 427), (424, 437)], 7, r=1.05, k=5); arcs([(890, 330), (920, 336), (950, 326), (975, 320), (1000, 328), (1030, 318), (1045, 322)], 9, r=.6, k=2)
    # rear loop
    xr, zr, Rr = -859.5, -25.2, 25.0; U = bend(xr, zr, Rr, -790, -1) + [(-790, 0, zr - Rr)]; GPN.append(utube(U, 12.2, M['lens'], 36))
    for r_, rr in ((Rr, 3.6), (Rr + 8, .9), (Rr - 8, .9)): p.append(one([(-795, 0, zr + r_)] + [(xr - r_ * math.sin(math.pi * i / 20), 0, zr + r_ * math.cos(math.pi * i / 20)) for i in range(21)] + [(-795, 0, zr - r_)], rr, SM if rr > 2 else A, 10))
    for z in (zr + Rr, zr - Rr): p.append(lx(0, z, [(-792, 10), (-792, 13.4), (-804, 13.4), (-805, 12.4), (-805, 10), (-792, 10)], TE, 56)); p.append(lx(0, z, [(-786, 0), (-786, 10.6), (-798, 10.6), (-798, 0)], D, 40))
    arcs([(1190, 262), (1204, 252), (1214, 246), (1228, 248), (1240, 258), (1244, 270), (1240, 280), (1244, 292), (1236, 306), (1220, 314), (1205, 310), (1190, 306)], 11, r=1.05, k=5)
    return J('Tube', [q for q in p if q])
def build_coupler():                                                                        # grey tube coupler, clip box and three braided leads into the receiver plug
    G, D, K, A, S_, W_, B2, GB = M['gry'], M['gud'], M['blk'], M['stl'], M['rim'], M['wht'], M['wir'], M['wig']; p = []
    o = xprism(hs([(9.6, -31.2), (15.4, -35.6), (17, -42), (17, -54), (15, -62), (10, -66)]), -385, -496, G); p.append(fin(o, .8)); T = tree(p[0]); o = cq([(811, 337.4), (880, 331.6), (882, 336), (882, 351), (880, 355), (812, 361), (809, 357), (809, 341)], 21.6, 21.6, 3.2, G, r=.8); p.append(fin(o, .8)); T1 = tree(p[-1])
    for s in (1, -1):
        p.append(rim([(744, 348), (774, 346), (775, 357), (746, 359.6)], 17.05, s, K, .4)); p.append(pl([(750, 363), (775, 361), (775, 368), (750, 370)], 16.6, .8, .2, S_, s, .2)); p.append(rim([(797, 346.6), (808, 345.8)], 17.1, s, K, .8))
        for i in range(4): p.append(rim([(795, 351 + i * 3.4), (809, 350 + i * 3.4)], 17.1, s, K, .6))
        addp(p, lnC(T1, [(812, 348.6), (850, 345.6), (878, 343)], s, K, .4, .08, 5)); q = tread([(850, 341.6), (875, 339.6), (875, 350.4), (850, 352.8)], 21.7, s, D, 1.9, .5); p += q if isinstance(q, list) else [q]
        p += [disc(811, 341.4, 20.6, 1.8, 2.6, s, K, 24)]
        o = band([(1056, 318), (1062, 316), (1100, 313.6), (1104, 318), (1104, 346), (1099, 350), (1056, 353.6)], 22, 32, G, s); p.append(fin(o, 1.5)); p.append(rim([(1067, 327), (1078, 326), (1077, 343.6), (1067, 344.6)], 32, s, K, .4)); p += [disc(1069, 334.6, 32.2, 2.7, .8, s, S_, 32), disc(1069, 334.6, 32.3, 2.1, .8, s, G, 32)]; p.append(rim([(1103, 322), (1097, 323), (1095, 341.6), (1101, 341.4)], 32, s, K, .5)); [p.append(rim([(u, 318.6), (u, 322)], 32, s, K, .5)) for u in (1084, 1090)]
        q = pl([(1102, 319), (1110, 318.4), (1108, 337), (1102, 338)], 30.4, 5, .8, D, s, .5); p.append(q); GLW.append(pl([(1053, 312.6), (1096, 306.4), (1100, 309), (1100, 311), (1053, 315.6)], 29.6, 1.4, .3, M['cya'], s, .2)); GLW.append(pl([(1050, 356), (1095, 351), (1094, 353), (1050, 358.6)], 29.4, 1.4, .3, M['cya'], s, .2))
        for v in (322.6, 334.8, 347): p.append(fit((1047, v, 24.4), (1059, v - 1, 24.4), 1, [(0, 0), (0, 3.4), (.15, 3.9), (.85, 3.9), (1, 3.4), (1, 0)], A, s, 28))
    for L, m_ in (([(879, 334.6, 20), (920, 331.6, 21), (985, 327, 22.6), (1050, 322.6, 24.4)], B2), ([(879, 344.6, 20), (920, 341, 21), (968, 337.6, 22)], GB), ([(966, 337.7, 22), (1010, 336.4, 23.4), (1050, 334.8, 24.4)], B2), ([(879, 357, 19), (940, 354, 21), (1000, 350, 23), (1050, 347, 24.4)], GB)): p += cab(L, 3.3, m_, M['wbd'] if m_ is B2 else M['wgd'])
    p.append(cq([(885, 350), (1050, 338), (1050, 350), (885, 369)], 8, 8, 1, M['tea']))
    for s in (1, -1): p.append(fit((964, 337.8, 22), (969, 337.5, 22), 1, [(0, 0), (0, 3.7), (1, 3.7), (1, 0)], GB, s, 28))
    return J('Coupler', [q for q in p if q])
def build_frame():                                                                          # lower beam with white plate, stepped blue foregrip, grey lower with guard, rear strut
    B, BD, G, D, K, W_, E_, S_, A, R_ = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['whp'], M['bed'], M['rim'], M['stl'], M['rub']; p = []
    o = cq([(700, 391), (745, 384), (1042, 351), (1050, 356), (1036, 397.6), (968, 404), (880, 412), (700, 432)], 13.4, 13.4, 2.2, B, r=.6); p.append(fin(o, .8)); p.append(fq([(702, 404), (1034, 374), (1030, 398.6), (968, 405), (880, 413), (702, 433)], 13.0, B, 6.2, 2.9)); o = cq([(712.6, 395), (1041, 362.8), (1031, 390.8), (706.6, 423)], 14.6, 14.6, 1.0, W_, r=.4); p.append(fin(o, .5)); T = tree(p[-1])
    LV = [(-140, .5), (-128, .62), (-112, .80), (-93, 1.0), (-60, 1.0)]
    o = crown(cq([(434, 462), (446, 438), (438, 416), (442, 412.6), (704, 389), (712, 394), (704, 424), (724, 456), (690, 470), (520, 480), (470, 492), (443, 525.6), (431, 527)], 19, 19, 3.6, B, r=.9), LV); p.append(fin(o, .9)); T1 = tree(p[-1])
    UP = [(436, 470), (447, 440), (508, 433.6), (515.6, 447), (559, 442), (576, 427), (695, 412.6), (739, 477), (721, 490), (690, 445), (481, 468.6), (471, 473), (467, 492), (444, 524), (433, 524)]
    # raised lower plate in two pieces so the notch stays open
    for Q in ([(436, 470), (447, 440), (508, 433.6), (515.6, 447), (560, 442), (576, 427), (640, 420), (640, 452), (481, 469), (471, 474), (467, 492), (444, 524), (433, 524)], [(636, 420.4), (695, 412.6), (739, 477), (721, 490), (690, 445), (636, 452.6)]): o = crown(cq(Q, 20.4, 20.4, 1.8, B, r=.6), LV); p.append(fin(o, .6))
    o = crown(cq([(622, 423.4), (656, 419.2), (656, 447.6), (622, 452.6)], 20.3, 20.3, .3, B, r=.2), LV); p.append(o)
    GPX = [(471, 474), (481, 469), (690, 445), (722, 490), (702, 502), (690, 501), (520, 487.4), (469, 494)]; o = crown(fq(GPX, 19.8, G, 4.6, 2.3), LV); p.append(o); T2 = tree(p[-1])
    for s in (1, -1):
        Q = [(523, 487), (548, 467), (554, 466.4), (672, 478.6), (682, 486), (689, 499.6)]; q = conf(Q, T2, s, 1.3, R_, 4, 1.2); p.append(q); T3 = tree(q) if s > 0 else TT['r']; TT['r'] = T3; p += pips(T3, Q, 2.4, .34, M['rbl'], 6) if s > 0 else []
        addp(p, lnC(T2, Q + [Q[0]], s, K, .5, .1, 5)); sr2(p, 685, 454, T2, s, 5.4); p += [dk(453, 481.6, 16.0, 7.4, 3, s, K, 40), dk(453, 481.6, 17.4, 6.0, 3, s, A, 40), dk(453, 481.6, 17.8, 3.4, 2.6, s, K, 28)]
        addp(p, lnC(T1, [(448, 420), (560, 408.6), (704, 394.6)], s, E_, .34, .06, 8)); p.append(txs('MT-08', (712, 414), (713, 414), 14.7, s, K, 2.0, .9)) if 0 else None
        # white plate mark: our own arrow and dot, clip screw
        p.append(pl([(857, 396), (866, 389), (867, 391.4), (861, 396), (866, 401), (864, 403)], 14.7, .4, .05, K, s, .1)); p.append(pl([(868, 402), (873, 387), (875.4, 387), (874, 392.6), (879, 392), (878, 395.6), (873, 396), (870.6, 402)], 14.7, .4, .05, K, s, .1)); p.append(dk(882, 393, 14.7, 5.4, .5, s, K, 32)); p.append(rim(pc((1040, 386), 17, 100, 175), 14.7, s, D, .4)); addp(p, lnC(T, [(716, 395.4), (1038, 364)], s, S_, .3, .05, 9))
    # front face of the foregrip: framed silver insert
    x0 = CAM.at_y(434, 462, 19)[0]; p.append(xprism([(-12.6, -99), (12.6, -99), (8.0, -129), (-8.0, -129)], x0 + 1.2, x0 - 6, K)); p.append(bevel(xprism([(-11, -102), (11, -102), (7.2, -127), (-7.2, -127)], x0 + 2.0, x0 - 4, A), .6, 1, 30))
    p.append(fin(xprism(hs([(10.8, -76.8), (12, -78), (12, -96)]), -166, -398, B), .5))
    for i in range(14): x = CAM.at_y(492 + i * 6.4, 400, 0)[0]; p.append(xprism([(-9.6, -76.3), (9.6, -76.3), (9.6, -79), (-9.6, -79)], x, x - 2.0, BD))
    # grey lower, trigger guard
    LG = [(708, 428), (792, 419), (789, 424), (815, 457), (822, 459), (806, 466), (738, 477)]; o = fq(LG, 9.6, G, 5.0, 2.4); p.append(o); T4 = tree(p[-1]); o = cq([(806, 452), (815, 457), (838, 458), (876, 452), (886, 444), (892, 446), (886, 456), (868, 463), (800, 469)], 7.4, 7.4, 3.0, G, r=.2); p.append(o); o = cq([(876, 411), (882, 410), (896, 432), (894, 448), (884, 456), (880, 450), (888, 440), (889, 430)], 7.0, 7.0, 1.6, D, r=.6); p.append(fin(o, .6))
    for s in (1, -1):
        p.append(rim(cr([(745, 444), (795, 438), (806, 454), (800, 462), (755, 470), (748, 464)], 1, .1) + [(745, 444)], 9.65, s, D, .4)); [p.append(dk(758 + c * 6.2 + r_ * .8, 453 - c * .8 + r_ * 5.2, 9.7, 1.5, .5, s, K, 12)) for r_ in range(3) for c in range(4)]
        for u, v in ((716, 433), (737, 430.6), (766, 427.6)): p.append(rim([(u - 6, v + 1), (u - 6, v - 3), (u - 2, v - 3.4), (u, v), (u + 4, v - .6), (u + 5, v - 4.4), (u + 8, v - 4.6), (u + 8, v - .8)], 9.7, s, K, .5))
        addp(p, lnC(T4, [(712, 441), (786, 432), (800, 446)], s, S_, .3, .06, 6))
    o = cq([(960, 404), (1036, 396), (1036, 400), (1020, 401.4), (960, 407.6)], 7, 7, 1.0, K, r=.4); p.append(fin(o, .4)); o = cq([(1028, 398), (1036, 396), (1006, 508), (998, 533), (988, 525), (983, 512), (996, 506), (1003, 494)], 6.8, 6.8, 1.4, G, r=.8); p.append(fin(o, .8))
    for s in (1, -1): q = pl([(1031, 399), (1034.6, 398), (1005, 507), (998, 528), (996, 521), (1002, 504)], 7.0, .6, .2, D, s, .3); p.append(q)
    return J('Frame', [q for q in p if q])
def build_receiver():                                                                       # wedge receiver: leaning blue walls, white door, six cut windows, grey rear rim, mag collar
    B, BD, G, D, K, H, W_, WP, E_, S_, A = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['wht'], M['whp'], M['bed'], M['rim'], M['stl']; p = []
    P = [(-637, 34), (-648, -15), (-650, -55), (-644, -90), (-636, -119), (-655, -127), (-672, -129), (-690, -116), (-788, -114.6), (-795, -104), (-799, -17), (-792, 30), (-785, 34)]
    o = xprism(hs([(14.6, 32), (16.4, 30.0), (28, -14.5), (28.6, -42), (19.6, -105), (15.6, -117), (13, -130)]), -630, -802, B); o = cut(o, yprism(tri(P), -60, 60, B), op='INTERSECT')
    WN = ([(1052, 362), (1100, 358), (1092, 383), (1067, 389), (1058, 385), (1046, 384)], [(1109, 357), (1139, 354), (1139, 365), (1098, 378)], [(1143, 354), (1168, 351), (1166, 360), (1143, 365)], [(1064, 402), (1069, 396), (1086, 390), (1081, 400)], [(1084, 398), (1091, 387), (1137, 374), (1135, 394)], [(1142, 372), (1166, 364), (1160, 391), (1142, 393)])
    for Q in WN: o = cut2(o, mx(Q, 25), 16.4, D)
    p.append(fin(o, .8)); T = tree(p[0]); o = xprism(hs([(15.4, 33), (17.6, 30.4), (29.2, -14.5), (29.8, -42), (20.8, -105), (16.6, -118)]), -760, -803, G); o = cut(o, yprism(tri([(-772, 34), (-785, 20), (-790, -17), (-780, -118), (-789, -118), (-796.4, -104), (-800.6, -17), (-793.6, 30), (-787, 34)]), -60, 60, G), op='INTERSECT'); p.append(fin(o, .7))
    for s in (1, -1):
        WD = [(1121, 219.6), (1167, 217.6), (1180, 235), (1185, 283.6), (1137, 288.6), (1131, 262)]; q = conf(WD, T, s, 1.1, W_, 5, 1.0); p.append(q); T1 = tree(q) if s > 0 else TT['w']; TT['w'] = T1; q = conf([(1137, 258.6), (1177, 255.6), (1180, 267), (1140, 271.6)], T1, s, .3, S_, 6, .3); p.append(q); addp(p, lnC(T1, [(1137, 258.6), (1177, 255.6), (1180, 267), (1140, 271.6), (1137, 258.6)], s, G, .3, .06, 5), lnC(T1, pc((1138.4, 238), 5.4, 0, 360, 20), s, D, .4, .08, 9)); sr2(p, 1142.4, 265, T1, s, 1.8); sr2(p, 1176, 262, T1, s, 1.8)
        # latch tab, coil mark, three louvres, text
        q = conf([(1050, 241), (1072, 239), (1078, 244), (1078, 256), (1074, 258.6), (1052, 259.6)], T, s, 1.6, B, 4, 1.0); p.append(q); addp(p, lnC(T, [(1050, 240), (1073, 238), (1079, 243.6), (1079, 257), (1074, 259.8), (1052, 260.8)], s, BD, .5, .1, 4), *[lnC(T, [(1083.6 + i * 7.2 + 3.1 * math.cos(a_ * math.pi / 8) - .10 * (9 * math.sin(a_ * math.pi / 8)), 247.6 - i * .5 - 9.6 * math.sin(a_ * math.pi / 8)) for a_ in range(17)], s, W_, .55, .12, 3) for i in range(3)])
        for i in range(3):
            u = 1088.6 + i * 14; q = conf([(u, 273.4 - i * .9), (u + 11, 272.4 - i * .9), (u + 8.4, 288 - i * .9)], T, s, .2, K, 2.5, .1); p.append(q); q = conf([(u + 4, 276 - i * .9), (u + 9, 275.6 - i * .9), (u + 7.4, 284 - i * .9)], T, s, .36, S_, 2.5, .1); p.append(q)
        addp(p, lnC(T, [(1088, 283), (1086, 295), (1118, 292.4), (1121, 288)], s, BD, .4, .08, 5), lnC(T, [(1054, 285), (1084, 282.4)], s, E_, .3, .06, 6), lnC(T, [(1048, 224), (1052, 232)], s, BD, .5, .1, 4), lnC(T, [(1070, 222), (1074, 230)], s, BD, .5, .1, 4), lnC(T, [(1094, 221), (1097.6, 229)], s, BD, .5, .1, 4))
        for t_, A0, B0, h_ in (('KEEP DISCHARGED - NOT A TOY', (1114, 300.4), (1177, 295.8), 4.4), ('BODY SERVICE', (1113.6, 307), (1143, 304.4), 4.0), ('ARC DRIVE 08 KV', (1113, 313.4), (1152, 310), 4.0), ('MT', (1059, 416.4), (1067, 415.4), 4.4)):
            q = txs(t_, A0, B0, 29, s, W_, h_, .84); p.append(drape(q, T, s, .2)) if q else None
        GLW.append(drape(pl([(1160, 331), (1179, 328), (1179, 338), (1160, 340.6)], 30, .6, .05, M['cya'], s, .1), T, s, .2)); q = txs('8', (1154, 341), (1158.6, 340.6), 29.2, s, M['cya'], 9, .8); GLW.append(drape(q, T, s, .25)); GLW.append(drape(pl([(1181, 292), (1182.4, 291.8), (1180.4, 306), (1179, 306.2)], 30, .6, .05, M['cya'], s, .1), T, s, .2))
        for Q in WN: addp(p, lnC(T, [Q[-1], Q[-2]], s, S_, .28, .08, 4)) if len(Q) == 4 else None
        q = pl([(1121, 414.6), (1134, 412.6), (1135, 414.6), (1122, 417)], 14.2, .6, .1, K, s, .2); p.append(q)
    # magazine well collar
    o = cq([(1068, 418), (1160, 402), (1157, 412), (1066, 430)], 14.0, 14.0, 1.4, D, r=.5); p.append(fin(o, .5))
    return J('Receiver', [q for q in p if q])
def build_stock():                                                                          # roof beam with slot, heat-sink bars, lower box, rounded tail plate round the rear tube loop
    G, B, BD, D, K, H, S_, W_, A = M['gry'], M['blu'], M['bld'], M['gud'], M['blk'], M['drk'], M['rim'], M['whp'], M['stl']; p = []
    o = xprism(hs([(5.4, 47.3), (6.4, 45.7), (10.2, 45.2), (11.4, 43.9), (13.0, 42.9), (14.2, 40.6), (14.2, 34.6), (12.4, 31.0)]), -632, -897, G); o = cut2(o, mx(pill((1047, 210.6), (1078, 209), 3.8), 14.2), 8, H); p.append(fin(o, 1.0)); T = tree(p[0]); p.append(xprism(hs([(10, 33), (11, 28), (10, 12)]), -788, -900, D))
    for i in range(4): z = 28.6 - i * 4.0; p.append(bevel(xprism(hs([(11.6, z), (13.0, z - .8), (13.0, z - 2.2), (11.6, z - 3.0)]), -790, -897.6, S_), .3, 1, 30))
    o = xprism(hs([(9, -68.4), (14, -72.4), (14.4, -92), (10.4, -98.6)]), -786, -908, B); p.append(fin(o, .9)); T1 = tree(p[-1]); p.append(xprism(hs([(8, -63), (9, -65), (9, -70)]), -790, -842, W_))
    QA = [(-892, 46), (-898, 48.6), (-903, 44), (-909, 26), (-921, -62), (-920.6, -67), (-905.6, -97), (-898, -99.6), (-890, -99.6), (-890, -90), (-904, -64), (-897, 24)]
    o = cq(MM([(-890, 47), (-899, 47), (-907, 28), (-917, -60), (-917, -66), (-903, -95), (-890, -97)], 15), 15, 15, 3.4, B, r=.9); o = cut(o, yprism(tri([(-870, 32), (-895, 32), (-903.6, -58), (-898, -70), (-870, -70)]), -12.4, 12.4, B)); p.append(fin(o, .8))
    o = cq(MM([(-899, 48.4), (-905, 45), (-911.6, 28), (-922, -61), (-921.6, -67), (-907, -98), (-899, -100), (-897, -99), (-910.6, -67), (-915, -60), (-905.6, 28), (-897, 47)], 16), 16.4, 16.4, 1.8, M['rmg'], r=.6); p.append(fin(o, .8))
    for s in (1, -1):
        p.append(rim([(1180, 193.6), (1182, 203), (1181, 215)], 14.25, s, D, .4)); addp(p, lnC(T, [(1040, 204), (1170, 197.6), (1236, 193.4)], s, S_, .3, .05, 9), lnC(T1, [(1192, 347), (1264, 337.6)], s, M['bed'], .34, .06, 8)); q = pl([(1198, 351), (1223, 347.4), (1219, 354.6), (1197, 357)], 14.5, .8, .2, K, s, .3); p.append(q); p.append(rim([(1197, 357.6), (1218, 355.2)], 14.5, s, S_, .4)); p.append(txs('MT-08', (1199, 355.4), (1217, 353), 15.0, s, B, 3.6, .9))
    return J('Stock', [q for q in p if q])
def build_grip():                                                                           # blue frame wrapped round a moulded rubber grip
    B, R_, K, D, A, W_, E_ = M['blu'], M['rub'], M['blk'], M['gud'], M['stl'], M['wht'], M['bed']; p = []
    ROWS = [((868, 459), (936, 457), 8.0), ((884, 466), (950, 466), 11.4), ((889, 480), (956, 480), 13.0), ((891, 496), (963, 498), 13.6), ((903, 509), (969, 512), 13.6), ((915, 527), (973, 526), 13.4), ((925, 543), (971, 546), 13.2), ((928, 556), (965, 562), 13.0), ((922, 568), (956, 574), 12.6), ((918, 577), (948, 580), 11.8), ((921, 588), (945, 590), 11.2)]
    o = slab_free(ROWS, 2.8, R_, 80, 10); p.append(o); T = tree(o)
    o = cq(cr([(868, 460), (886, 440), (896, 432), (930, 419), (944, 400), (972, 400), (950, 411), (942, 425), (941, 440), (953, 452), (972, 488), (958, 484), (946, 468), (932, 460.6), (912, 461), (890, 464)], 2, .2), 11.0, 11.0, 3.0, B, r=.9); p.append(fin(o, .9)); T1 = tree(p[-1])
    o = cq([(921, 583), (932, 585.6), (946, 583), (962, 569), (973, 582), (962, 593), (938, 598), (925, 595), (921, 590)], 10.4, 10.4, 1.6, B, r=.5); p.append(fin(o, .6)); o = cq([(946, 466), (952, 463), (958, 463.6), (971, 486), (984, 508), (993, 523), (996.6, 532), (989, 562), (981, 588), (962, 593), (957, 575), (966, 556), (971.6, 536), (972, 518), (965, 500), (956, 483)], 11.6, 11.6, 1.8, B, r=.5); p.append(fin(o, .8)); T2 = tree(p[-1])
    o = cq([(878, 411), (946, 400), (931, 420), (906, 432.4), (890, 434)], 9.0, 9.0, 1.4, K, r=.4); p.append(fin(o, .4))
    G1 = [(882, 468), (900, 465), (932, 462), (944, 468), (955, 486), (968, 516), (971, 530), (966, 550), (954, 572), (942, 582), (922, 580), (922, 572), (932, 556), (926, 538), (912, 518), (900, 500), (894, 488)]; p += pips(T, G1, 2.0, .3, M['rbl'], 5)
    for s in (1, -1):
        q = pl([(916, 405.6), (933.6, 403.6), (932.6, 411.6), (915, 413.6)], 9.2, .9, .2, A, s, .3); p.append(q); p.append(txs('MT 08', (917.6, 411.8), (931, 410.2), 9.75, s, D, 3.4, .85))
        q = pl([(981, 535), (989, 538.6), (982, 558.6), (973, 556.6)], 11.5, .5, .1, W_, s, .1); p.append(q); p += vt('MT8', (985.4, 555), (989, 541), 5.6, 12.1, s, K, .45); q = pl([(953, 584), (965, 581), (966, 591.6), (952, 594)], 11.4, .8, .2, A, s, .3); p.append(q); p.append(rim([(953.6, 587.6), (965, 584.8)], 11.8, s, K, .4))
        p += vt('ARC', (912, 453), (911.4, 438), 3.0, 11.05, s, M['bld'], .3); p.append(rim([(915, 454), (922, 454), (922, 457.4), (915, 457.6), (915, 454)], 11.0, s, M['bld'], .3)); addp(p, lnC(T1, [(946, 446), (958, 468), (970, 488)], s, E_, .4, .06, 5), lnC(T2, [(975, 500), (988, 522), (994, 533)], s, E_, .4, .06, 5), lnC(T2, [(948, 470), (958, 484), (973, 522), (970, 548), (957, 572), (942, 584)], s, K, .5, .08, 5))
    return J('Grip', [q for q in p if q])
def build_trigger():
    P = [(855, 414), (874, 411.6), (877, 416), (877, 445), (862, 449.6), (853.6, 444.6), (859, 432), (858.6, 421)]; o = cq(cr(P, 1, .1), 5.6, 5.6, 1.6, M['stl'], r=.9); p = [soft(o, .7, 24)]; T = tree(p[0])
    for s in (1, -1): p.append(pl(cr([(876, 423), (884, 422), (884, 428), (876, 429.4)], 1, .2), 5.2, 1.4, .4, M['tea'], s, .4)); p.append(pl(cr([(876, 437), (884, 436), (883, 441), (876, 442)], 1, .2), 5.2, 1.4, .4, M['tea'], s, .4)); addp(p, lnC(T, [(861, 420), (862, 433), (858, 444)], s, M['rim'], .3, .05, 5))
    o = cq([(872, 416), (890, 414), (892, 440), (874, 446)], 4.4, 4.4, .8, M['blk']); p.append(fin(o, .4))
    return J('Trigger', [q for q in p if q])
def MG(a, t): return (1025.6 + a * 74 + t * .274, 580 + a * 18.6 - t)                       # mag face: a across front to back, t px up from the heel
def build_mag():                                                                            # clear cell mag: smoked core, four plates with lit bars, meter rod, base readout, pull loop
    SM, D, K, A, S_, C, G, GL = M['smk'], M['gud'], M['blk'], M['stl'], M['rim'], M['cya'], M['gry'], M['gls']; p = []; Y = 14.0; f = lambda L: [MG(*q) for q in L]
    o = cq(f([(.16, 6), (.9, 6), (.9, 188), (.16, 176)]), 9.6, 9.6, 1.4, D, r=.5); p.append(fin(o, .5))
    for a0, a1, m_ in ((.95, 1.05, GL),): o = cq(f([(a0, 6), (a1, 4), (a1, 186), (a0, 172 if a0 < 0 else 186)]), Y, Y, 1.2, m_, r=.5); p.append(fin(o, .7))
    o = cq(f([(-.02, 2), (.03, -6), (.96, -8), (1.05, 2), (1.05, 12), (-.02, 12)]), Y, Y, 3.0, GL, r=.8); p.append(fin(o, .7))
    for s in (1, -1):
        FRD.append(pl(f([(.10, 10), (.94, 10), (.94, 184), (.10, 172)]), Y - .4, 1.0, .3, M['lens'], s, .4)); p.append(pl(f([(.17, 44), (.17, 9), (.88, 9), (.88, 44)]), 10.4, 1.0, .2, K, s, .3))
        for k, t in enumerate((138, 94, 50)):
            for a0, a1, m_, y in ((.18, .66, SM, 11.0), (.68, .88, S_, 11.2)): p.append(pl(cr(f([(a0, t), (a1, t), (a1, t + 36), (a0, t + 36)]), 1, .08), y, 1.6, .4, m_, s, .4))
            for dt in (5, 27): GDG.append(pl(f([(.17, t + dt), (.60, t + dt), (.60, t + dt + 6), (.17, t + dt + 6)]), 11.5, .8, .1, C, s, .2)); GDG.append(pl(f([(.60, t + dt - 1), (.69, t + dt - 1), (.69, t + dt + 8), (.60, t + dt + 8)]), 12.1, .8, .1, C, s, .2))
            p.append(rim(f([(.34, t + 18), (.62, t + 18)]), 11.8, s, S_, .28)); p.append(rim(f([(.17, t - 2), (.90, t - 2)]), 11.2, s, K, .9))
        p.append(rim(f([(.66, 54), (.70, 170)]), 12.6, s, K, .7)); GDG.append(txs('8', MG(.36, 160), MG(.48, 160), 12.6, s, C, 11, .8)); GDG.append(txs('ARC-08', MG(.42, 38), MG(.80, 38), 11.6, s, C, 7, .8)); GDG.append(txs('08', MG(.24, 14), MG(.42, 14), 11.6, s, C, 18, .8)); p.append(rim(f([(.52, 26), (.50, 10), (.86, 10), (.88, 26), (.52, 26)]), 11.5, s, G, .4)); GDG.append(pl(f([(.56, 21), (.80, 21), (.80, 22.6), (.56, 22.6)]), 11.5, .6, .05, C, s, .1)); GDG.append(dk(*MG(.60, 31), 11.5, 2.4, .5, s, C, 20)); p.append(rim(f([(.10, 46), (.94, 46)]), Y + .1, s, S_, .34)); p.append(rim(f([(1.0, 20), (1.0, 170)]), Y + .1, s, K, .5)); p.append(rim(f([(.05, 14), (.05, 160)]), Y + .1, s, S_, .4))
        for a, t in ((.86, 27), (.72, 31)): p.append(rim(f([(a, t), (a + .12, t)]), 11.6, s, C, .3)) if 0 else None
    for t in (138, 94, 50): GDG.append(cq(f([(.06, t + 3), (.18, t + 3), (.18, t + 33), (.06, t + 33)]), 8, 8, .4, C))
    p.append(cq(f([(.05, 44), (.17, 44), (.17, 48), (.05, 48)]), 11, 11, .4, D)); FRD.append(cq(f([(-.02, 8), (.10, 8), (.10, 172), (-.02, 172)]), Y - .3, Y - .3, 1.0, M['lens'], r=.3))
    o = cq(cr([(1036, 584), (1062, 590), (1084, 594), (1084, 606), (1079, 612.6), (1070, 613), (1036, 605), (1031, 599)], 1, .14), 6.4, 6.4, 1.6, G, r=.7); o = cut(o, yprism(tri(mx(cr([(1044, 593.6), (1068, 598.6), (1071, 603), (1068, 607), (1047, 602.6), (1042.6, 598)], 1, .16), 6)), -20, 20, G)); p.append(fin(o, .6))
    return J('Mag', [q for q in p if q])
def build_sight():                                                                          # projector sight: display panel, stripes, lit throat, raked legs; range plate and range beam
    G, K, D, C, A, BL, S_, W_ = M['gry'], M['blk'], M['gud'], M['cya'], M['stl'], M['blu'], M['rim'], M['wht']; p = []
    P = [(846.6, 142), (850, 138.6), (908, 138), (912, 136.4), (955, 136), (960.6, 139), (962, 148), (962, 178), (956, 185), (905, 189.6), (862, 191), (852, 187), (847, 184)]; xf = CAM.at_y(847, 160, 12.4)[0]
    o = cq(P, 12.4, 12.4, 3.0, G, r=.9); o = cut(o, xprism([(-9.4, 88.4), (9.4, 88.4), (9.4, 63.6), (-9.4, 63.6)], xf + 6, xf - 9, D)); p.append(fin(o, .8)); T = tree(p[0]); p.append(xprism([(-9.2, 88.2), (9.2, 88.2), (9.2, 63.8), (-9.2, 63.8)], xf - 8.4, xf - 10, M['tea'])); o = xprism([(-9.9, 89), (9.9, 89), (9.9, 63), (-9.9, 63)], xf + 1.0, xf - 8.6, M['tea']); o = cut(o, xprism([(-8.4, 87.4), (8.4, 87.4), (8.4, 64.6), (-8.4, 64.6)], xf + 6, xf - 20, D)); p.append(o)
    for i in range(6): GLW.append(xprism([(-7.6 + i * 2.7, 86), (-6.6 + i * 2.7, 86), (-6.6 + i * 2.7, 66), (-7.6 + i * 2.7, 66)], xf - 7.6, xf - 8.6, C))
    for s in (1, -1):
        p.append(pl([(850, 139.6), (929.4, 138), (928, 144), (911, 166), (850, 167.4)], 12.5, .8, .3, K, s, .4)); GLW.append(txs('01.8', (878, 161.6), (908, 160.6), 13.0, s, C, 13, .72))
        for i, (t_, w_) in enumerate((('RANGE LOCK', 23), ('ARC 08', 14), ('TOY MODE', 19), ('LIVE', 13), ('MT CO 8 KV', 18))): GLW.append(txs(t_, (850.4, 150.4 + i * 3.6), (850.4 + w_, 150 + i * 3.6), 13.0, s, C, 2.0, .85))
        for i in range(3): u = i * 7.6; p.append(pl([(903 + u, 186.6), (911 + u, 181), (937 + u, 139), (938.4 + u, 136.8), (942.6 + u, 136.6), (942 + u, 139.6), (917 + u, 182), (910 + u, 186)], 12.5, .5, .05, BL, s, .1))
        for u, v, w_ in ((854, 171, 7), (952, 169, 8), (952, 173, 8), (954, 152.6, 4)): p.append(rim([(u, v), (u + w_, v - .1)], 12.5, s, K, .5))
        p.append(txs('MT', (855, 177.4), (861, 177.2), 12.5, s, K, 4, .9))
        o = band([(887, 201.6), (903, 189), (916, 188.6), (902, 202)], 5, 10.4, K, s); p.append(fin(o, .8)); o = band([(938, 187.6), (954, 187), (955, 199.6), (949, 201.6), (942, 200)], 5, 10, K, s); p.append(fin(o, .8)); p += [dk(944, 194.4, 10.4, 4.0, 1.4, s, M['tea'], 28)]
        p.append(pl([(855, 188), (862, 189), (862, 191.6), (857, 191)], 10, 2, .3, K, s, .3))
    # range plate, square to the bore, and the long range beam above the rail
    xp, zc = -394.5, 100.0; f = lambda y, z: (xp + .35, y, z); L_ = lambda L, r=.2: [GLW.append(one([f(*a_), f(*b_)], r, C, 6)) for a_, b_ in zip(L, L[1:])]; H0, Z0, Z1 = 48, 73.4, 129.4
    GPN.append(xprism([(-H0, Z1), (H0, Z1), (H0, Z0), (-H0, Z0)], xp + .3, xp - .3, M['lens'])); L_([(-H0, Z1), (H0, Z1), (H0, Z0), (-H0, Z0), (-H0, Z1)], .34)
    for i in range(1, 11): L_([(-H0 + i * 8.73, Z0), (-H0 + i * 8.73, Z1 - 5)], .11)
    for i in range(1, 7): L_([(-H0, Z0 + i * 7.6), (H0, Z0 + i * 7.6)], .11)
    for g in (1, -1): L_([(g * 27, zc), (g * 43, zc)], .5); L_([(0, zc + g * 9), (0, zc + g * 23)], .5); L_([(g * 7, zc - .8), (g * 7, zc + .8)], .4); L_([(g * 9, zc), (g * 26, zc)], .16); L_([(g * 7, zc + 7), (g * 7, zc + 8)], .3)
    GLW.append(lx(0, zc, [(xp + .7, 0), (xp + .7, .7), (xp - .1, .7), (xp - .1, 0)], C, 16)); L_([(0, zc - 3), (0, zc - 5)], .4)
    x0, x1, h, za, zb = -20.4, -441, 9.6, 56.6, 69.6; OC = [(-h + 2.4, zb), (h - 2.4, zb), (h, zb - 2.4), (h, za + 2.4), (h - 2.4, za), (-h + 2.4, za), (-h, za + 2.4), (-h, zb - 2.4)]; q = xprism([(-h + 2.4, zb), (h - 2.4, zb), (h, zb - 2.4), (h, za + 2.4), (h - 2.4, za), (-h + 2.4, za), (-h, za + 2.4), (-h, zb - 2.4)], x0, x1, M['lens']); GPN.append(q)
    for y in (h, -h):
        for z in (za, zb): yy, zz = y * .87, z + (1.2 if z == za else -1.2); GLW.append(one([(x0, yy, zz), (x1, yy, zz)], .3, C, 5))
    for x in (x0, -304, -318, x1):
        [GLW.append(one([(x, *a_), (x, *b_)], .22, C, 5)) for a_, b_ in zip(OC, OC[1:] + OC[:1])]
    for s in (1, -1):
        for t_, A0, B0 in (('ARC FIELD', (710, 181.6), (731, 181)), ('RANGE 08 M', (710, 187.6), (739, 186.8)), ('RIG 08', (778, 178.6), (794, 178)), ('CHARGED', (773, 184.6), (794, 184))): GLW.append(txs(t_, A0, B0, h, s, C, 3.0, .85))
    SEG = {'A': '0,0 .5,1 1,0;.2,.4 .8,.4', 'B': '0,0 0,1 .8,1 .8,.5 0,.5;.8,.5 1,.25 .8,0 0,0', 'C': '1,1 0,1 0,0 1,0', 'E': '1,1 0,1 0,0 1,0;0,.5 .8,.5', 'G': '1,1 0,1 0,0 1,0 1,.5 .5,.5', 'I': '.5,0 .5,1', 'L': '0,1 0,0 1,0', 'M': '0,0 0,1 .5,.4 1,1 1,0', 'N': '0,0 0,1 1,0 1,1', 'O': '0,0 0,1 1,1 1,0 0,0', 'P': '0,0 0,1 1,1 1,.5 0,.5', 'R': '0,0 0,1 1,1 1,.5 0,.5 1,0', 'S': '1,1 0,1 0,.5 1,.5 1,0 0,0', 'T': '.5,0 .5,1;0,1 1,1', 'V': '0,1 .5,0 1,1', 'W': '0,1 .25,0 .5,.6 .75,0 1,1', '0': '0,0 0,1 1,1 1,0 0,0', '4': '.8,0 .8,1 0,.3 1,.3', '2': '0,1 1,1 1,.5 0,.5 0,0 1,0'}
    def tx(s_, y, z, h, w):
        for i, ch in enumerate(s_):
            for st in SEG.get(ch, '').split(';'):
                Q = [tuple(map(float, q.split(','))) for q in st.split()]
                if len(Q) > 1: L_([(y + (len(s_) * 1.45 - .45 - i * 1.45 - a_) * w, z + b_ * h) for a_, b_ in Q], .13)
    tx('RANGE', 34, 125.6, 2.2, 1.5); tx('TRACE 08', -46, 125.6, 2.2, 1.4); tx('MAMAS TOYS', 26, 131, 2.4, 1.5); tx('SEALED ARC', -47, 131, 2.4, 1.4)
    V = [(xf + .5, 8.4, 87), (xf + .5, -8.4, 87), (xf + .5, -8.4, 65), (xf + .5, 8.4, 65), (xp, H0, Z1), (xp, -H0, Z1), (xp, -H0, Z0), (xp, H0, Z0)]                         # light fan from the lens to the foot of the plate
    q = _mesh('fan', [tuple(at3(*v)) for v in V], [(3, 7, 6, 2), (1, 2, 6, 5), (0, 4, 7, 3)], M['lens']); GPN.append(mat(q, M['lens'])); GLW.append(one([(x1, 9.6, 63), (xf + 1, 8.4, 65)], .2, C, 5)); GLW.append(one([(x1, -9.6, 63), (xf + 1, -8.4, 65)], .2, C, 5)); [GLW.append(one([(xp, g * H0, Z0), (xf + 1, g * 8.4, 66)], .16, C, 5)) for g in (1, -1)]
    OPX['x'] = xp; OPX['c'] = (0, zc)
    return J('Sight', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('mtx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('wbd', '#1a3b8c', '#163278', {'metal': 0.1, 'rough': 0.7, 'edge': 0.1, 'patch': 0, 'pits': 0}), ('wgd', '#5e5d5a', '#53524f', {'metal': 0.1, 'rough': 0.7, 'edge': 0.1, 'patch': 0, 'pits': 0}), ('rmg', '#54585c', '#494d51', {'metal': 0.35, 'rough': 0.48, 'wear': '#8d9296', 'edge': 0.45}), ('blu', '#3161a6', '#295491', {'metal': 0.2, 'rough': 0.42, 'wear': '#8fb0dc', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.25, 'patch': 0.02, 'pits': 0.02}), ('bld', '#122846', '#0e2039', {'metal': 0.3, 'rough': 0.46, 'wear': '#4a6a9c', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3, 'patch': 0}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42, 'wear': '#b4b5b8', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.3}), ('gry', '#75787a', '#6a6d6f', {'metal': 0.3, 'rough': 0.48, 'wear': '#b2b5b7', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.25}), ('gud', '#3c4043', '#33373a', {'metal': 0.35, 'rough': 0.5, 'wear': '#767b7f', 'edge': 0.45, 'scratch': 0.28, 'dirt': 0.3}), ('blk', '#1a1c1e', '#141618', {'metal': 0.3, 'rough': 0.5, 'wear': '#45494d', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('drk', '#0b0c0d', '#08090a', {'metal': 0, 'rough': 0.9, 'wear': '#1b1c1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.2}), ('stl2', '#7b7e82', '#6d7074', {'metal': 0.8, 'rough': 0.32, 'wear': '#b9bcbf'}), ('mes', '#5d5c58', '#52514d', {'metal': 0.5, 'rough': 0.5, 'wear': '#9a9893', 'edge': 0.3}), ('smk', '#5a6a6c', '#4d5b5d', {'metal': 0.4, 'rough': 0.3, 'wear': '#94a5a7', 'edge': 0.3, 'patch': 0, 'pits': 0}), ('tea', '#164f54', '#123f43', {'metal': 0.3, 'rough': 0.32, 'wear': '#63b9bb', 'edge': 0.3, 'patch': 0, 'pits': 0}), ('gls', '#9aa5a8', '#8b969a', {'metal': 0.1, 'rough': 0.18, 'wear': '#d5dcde', 'edge': 0.4, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rub', '#242627', '#1c1e1f', {'metal': 0.03, 'rough': 0.75, 'wear': '#535658', 'edge': 0.2, 'scratch': 0.1, 'patch': 0, 'pits': 0}), ('rbl', '#3d4042', '#343739', {'metal': 0.03, 'rough': 0.7, 'wear': '#686c6e', 'edge': 0.2, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.08, 'dirt': 0.08, 'patch': 0, 'pits': 0}), ('whp', '#dcdfe2', '#d2d5d8', {'metal': 0.1, 'rough': 0.45, 'wear': '#f0f2f4', 'edge': 0.3, 'scratch': 0.15, 'dirt': 0.18, 'patch': 0, 'pits': 0}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4, 'dirt': 0.12}), ('rim', '#b2b8bc', '#a5abaf', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('wir', '#2a57c4', '#234aa8', {'metal': 0.1, 'rough': 0.6, 'edge': 0.15, 'patch': 0, 'pits': 0}), ('wig', '#8b8a86', '#7d7c78', {'metal': 0.15, 'rough': 0.65, 'edge': 0.15, 'patch': 0, 'pits': 0}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100300 + i, **k)
    energy('cya', '#5ffff4', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('mtx_frs_gls', '#7fe6e6', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO, GDG, FRD)]
    for n, f in (('Barrel', build_barrel), ('Rail', build_rail), ('Body', build_body), ('Tube', build_tube), ('Coupler', build_coupler), ('Sight', build_sight), ('Receiver', build_receiver), ('Stock', build_stock), ('Frame', build_frame), ('Mag', build_mag), ('Grip', build_grip), ('Trigger', build_trigger)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN), ('GlowCyanMag', GDG), ('OpticFrostMag', FRD)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 893, 482); pr('TRIG', 856, 430); pr('FORE', 560, 497); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'MAMAS TOYS', {}, {k_: v_ for k_, v_ in {'Trigger': at3(-486, 0, -92), 'Mag': at3(-715, 0, -120), 'GlowCyanMag': at3(-715, 0, -120), 'OpticFrostMag': at3(-715, 0, -120)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
