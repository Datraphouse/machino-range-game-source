# ANACONDREAD void-coil pump shotgun (game id ana, build id anx). Traced through its solved photo camera, on Rare Grade/Anacondread.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (violet coils), GlowAlt (pale beam, reticle); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'anx_vp.py'\""))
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

SZ = 72.4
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
SZ = 72.4
SZ = 72.4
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
    marble('anp', [(.34, '#12062a'), (.46, '#2e0e6a'), (.54, '#5a28b8'), (.6, '#9a68f0'), (.7, '#240a58')], (40, 70, 70), 1.0, 3.2, 5); marble('anj', [(.32, '#340c70'), (.45, '#6e24c4'), (.55, '#9a4cf0'), (.63, '#d8a4ff'), (.72, '#4a1490')], (60, 60, 60), .8, 3.4, 3)
def gl_(p, T, L, w=.75, m=None, n=4): ln(p, T, [tuple(q) for q in spl_(L, n)] if n else L, m or M['ane'], w, .12)
def fang(p, u, v, h, Y, m):                                                                   # own mark: coiled fang crest
    a = h * .5; k = -.075; q = lambda x, y: (u + x * a, v + y * a + k * x * a)
    for sx in (1, -1): p += ps([q(sx * .12, -.9), q(sx * .55, -.75), q(sx * 1.0, -1.0), q(sx * .92, -.3), q(sx * .62, .15), q(sx * .30, 1.0), q(sx * .34, .1), q(sx * .10, -.35)], Y - .4, Y + .12, m, 0)
    p += ps([q(0, -.2), q(.14, .1), q(0, .5), q(-.14, .1)], Y - .4, Y + .12, m, 0)
def scs(p, u, v, Y, r, m=None, rim=None):                                                    # slotted button screw in a washer, both flanks
    p += [dsc(u, v, Y, r * q, h, s, mm, n) for s in (1, -1) for q, h, mm, n in ((1.0, .35, rim or M['ane'], 28), (.78, .1 + .3, M['anz'], 24), (.7, 1.0, m or M['ang'], 24), (.3, 1.15, M['anz'], 6))]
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
def slope(o, C, T_, Y, yt, m):
    for s in (1, -1):
        for i in range(len(C) - 1):
            c = [V3(*C[i], Y), V3(*C[i + 1], Y)]; t_ = [V3(*T_[i], yt), V3(*T_[i + 1], yt)]
            o = cut(o, hull3([(a, s * b, z) for a, b, z in c + t_] + [(a, s * 60, z) for a, b, z in c + t_] + [(a, s * yt, z + 30) for a, b, z in t_] + [(a, s * 60, z + 30) for a, b, z in t_], m))
    return o
def build_brake():                                                                          # eight-sided ported muzzle brake with gold-lined window
    G, K, D, E, V = M['anb'], M['ank'], M['anz'], M['ane'], M['anv']; p = []
    oc = lambda r, a=22.5: [(r * math.cos(math.radians(a + 45 * i)), r * math.sin(math.radians(a + 45 * i))) for i in range(8)]
    st = [(3, 22.6), (-3, 27.4), (-14, 27.4), (-20, 25.4), (-26, 27.6), (-37, 27.6), (-42, 25.6), (-48, 28.0), (-60, 28.0), (-66, 26)]
    o = hull3([(x, y, z) for x, r in st[:2] for y, z in oc(r)], G)
    secs = [o] + [hull3([(x, y, z) for x, r in (a, b) for y, z in oc(r)], G) for a, b in zip(st[1:], st[2:])]
    o = secs[0]; o = cut(o, *secs[1:], op='UNION'); o = cut(o, lx(0, 0, [(10, 0), (10, 20.5), (-61, 20.5), (-61, 0)], K, 48))
    holes = []
    for a in (45, 135, 225, 315): holes += [axl((x, 0, 0), (0, math.cos(math.radians(a)), math.sin(math.radians(a))), [(12, 0), (12, r), (40, r), (40, 0)], K, 6) for x, r in ((-25.5, 10.4), (-48, 8.0))]
    for a in (0, 180): holes += [axl((x, 0, 0), (0, math.cos(math.radians(a)), 0), [(12, 0), (12, r), (40, r), (40, 0)], K, 6) for x, r in ((-37.5, 7.2), (-56, 6.4))]
    for a in (1, -1): holes += [axl((x, 0, 0), (0, 0, a), [(12, 0), (12, r), (40, r), (40, 0)], K, 6) for x, r in ((-19, 5.4), (-43, 5.4))]
    o = cut(o, *holes); o = bevel(tidy(o), .7, 1, 24); p.append(o); T = tree(o)
    p += ps([(46, 346), (60, 351), (68, 363), (56, 378), (46, 377)], 22, 26.4, V, .8); T2 = tree(p[-2]); [ln(p, T2, [(u, 351 + (u - 50) * .4), (u + 1.6, 376 - (u - 50) * .3)], E, w) for u, w in ((51, .8), (54, 1.5), (57, .7))]
    p.append(lx(0, 0, [(-50, 9.5), (-50, 13), (-72, 13), (-72, 9.5)], K, 40)); p.append(lx(0, 0, [(-61, 0), (-61, 21), (-72, 21), (-72, 0)], K, 48)); p += [lx(0, 0, [(x, 19.6), (x, 21), (x - 2, 21), (x - 2, 19.6)], V, 48) for x in (-12, -33, -54)]
    return J('Brake', [q for q in p if q])
def build_nose():                                                                           # lower tube: tapered nose, ported waist, gold bands
    V, G, K, D, E = M['anv'], M['ang'], M['ank'], M['anz'], M['ane']; p = []; Z = -49
    o = lx(0, Z, [(8, 8.2), (8.6, 9.6), (7.4, 10.8), (-1, 14.6), (-6, 15), (-9, 14.4), (-26, 12.6), (-34, 13.2), (-43, 15.4), (-50, 16.2), (-70, 16.4), (-70, 9.6), (-46, 9.6), (-40, 8.2)], V, 56)
    h = []
    for a in (40, 140, 220, 320): h += [axl((x, 0, Z), (0, math.cos(math.radians(a)), math.sin(math.radians(a))), [(4, 0), (4, r), (30, r), (30, 0)], K, 6) for x, r in ((-15.6, 4.8), (-25.4, 4.5), (-35.4, 5.2))]
    o = cut(o, *h); o = bevel(tidy(o), .35, 1, 24); p.append(o); T = tree(o); p.append(lx(0, Z, [(-2, 0), (-2, 9), (-4, 9), (-4, 0)], D, 32))
    for s in (1, -1): p.append(bevel(hull3([(x, s * y, Z + z) for x, h_ in ((-9, 7.4), (-28, 3.0), (-31, 3.0)) for y, z in ((11, h_), (14.0 if x == -9 else 13.0, h_ * .8), (14.0 if x == -9 else 13.0, -h_ * .8), (11, -h_))], G), .5, 1, 24))
    p += ps([(95, 446), (104, 437), (113, 441), (115, 450), (111, 457), (99, 455)], 10, 15.4, G, .7); T2 = tree(p[-2]); gl_(p, tree(p[-2]), [(97, 446.5), (105, 439), (112, 442.4), (113.4, 450), (110, 455), (100, 453.4), (97, 446.5)], .7, None, 0)
    p += [lx(0, Z, [(x, r - .8), (x, r + .3), (x - w, r + .3), (x - w, r - .8)], E, 56) for x, w, r in ((-7.6, 1.0, 14.7), (-51, 1.4, 16.2), (-54, .7, 16.3))]; p.append(lx(0, Z, [(-60, 0), (-60, 16), (-84, 16), (-84, 0)], K, 40)); return J('Nose', [q for q in p if q])
SH = [(0, -35), (22, -35), (26, -31), (26, 2), (24.4, 11), (20, 19.6), (12, 25.8), (0, 27.6)]
def build_collar():                                                                         # front yoke: stepped band, corner scrolls, lug round the lower tube
    G, K, D, E, L = M['ang'], M['ank'], M['anz'], M['ane'], M['anl']; p = []
    c = lambda d: [(0, -36.4 - d), (23 + d * .6, -36.4 - d), (28 + d, -32), (28 + d, 3), (26 + d, 12.4), (21 + d, 21.4), (12.6 + d * .6, 28 + d), (0, 30 + d)]
    o = ploft([(-66, c(-2.4)), (-69, c(0)), (-83, c(0)), (-85, c(-1.4))], G, 0); o = cut(o, lx(0, 0, [(-60, 0), (-60, 22), (-72, 22), (-72, 0)], K, 56)); o = bevel(tidy(o), .5, 1, 24); p.append(o); T = tree(o)
    p.append(ploft([(-84, [(q[0] * .93, q[1] * .93) for q in SH]), (-92, [(q[0] * .93, q[1] * .93) for q in SH])], K, .5))
    lg = [(0, -86), (7, -86), (14, -79), (20, -65), (22.6, -46), (22.6, -34), (0, -34)]; o = ploft([(-67, [(q[0] * .94, q[1] + (2 if q[1] < -60 else 0)) for q in lg]), (-70, lg), (-80, lg)], G, .6); p.append(o)
    ln(p, tree(o), [(152, 474), (164, 497)], L, .6) if 0 else None
    gl_(p, T, [(157, 306), (161, 325), (165, 350), (168, 380), (168, 411)], .8, None, 3); ln(p, T, [(168, 411), (181, 410)], E, .8)
    for L_ in ([(168, 366), (174, 378), (177, 392), (181, 405)], [(168, 378), (173, 384), (175, 394), (170, 402), (174, 410)], [(168, 392), (173, 396), (177, 404)], [(171, 372), (171, 384), (176, 388)]): gl_(p, T, L_, .55)
    return J('Collar', [q for q in p if q])
WIN = [(192, 344), (197, 337), (207, 341), (219, 346), (250, 344.6), (358, 337.4), (374, 339.6), (440, 367), (472, 368), (497, 352), (527, 331.6), (538, 331), (604, 364.8), (560, 369), (330, 388.8), (206, 399), (197, 397.4), (192, 389)]
def build_shroud():                                                                         # upper housing: rounded crown, serpent-wave window, plum top panel, gold inlay
    G, A, K, D, E, L, V = M['ang'], M['ana'], M['ank'], M['anz'], M['ane'], M['anl'], M['anv']; p = []
    o = ploft([(-85, SH), (-420, SH), (-492, SH)], G, 0); r_ = [q2(770, 281, 24), q2(786, 299, 26), q2(796, 320, 26), q2(806, 357, 26), q2(812, 372, 26)]
    o = cut(o, prof_([(-500, 60), (r_[0][0] + 3, 60)] + r_ + [(-500, r_[-1][1] - 40)], -60, 60, K))
    o = cut(o, yprism(tri(mx(rcq(WIN, 2.4, 3), 26)), -40, 40, K)); o = cut(o, xprism([(-22.4, -30), (22.4, -30), (22.4, 7), (16, 16), (-16, 16), (-22.4, 7)], -88, -346, K)); o = bevel(tidy(o), .7, 1, 24); p.append(o); T = tree(o)
    # plum crown panel, set 1 mm proud on the crown
    pn = [(0, 24), (11.6, 28.8), (19.4, 22.6), (21.6, 18.4), (22.8, 18.4), (21.2, 22.6), (13, 29.8), (0, 31.4)]; b0, b1 = q2(262, 317, 22)[0], q2(588, 294, 22)[0]
    o = ploft([(b0 + 16, [(0, 22), (6, 22), (8, 23.4), (8.6, 25), (8, 27.4), (0, 29.2)]), (b0 - 6, [(0, 22), (20, 15), (24.8, 13.2), (21.6, 20.4), (13.0, 27.4), (0, 29.2)]), (b1, [(0, 22), (20, 15), (24.8, 13.2), (21.6, 20.4), (13.0, 27.4), (0, 29.2)])], V, .7); p.append(o); Tv = tree(o)
    ln(p, Tv, [(268, 312), (280, 315.8), (578, 294), (583, 284)], E, .6); ln(p, Tv, [(266, 309), (278, 307), (288, 311.8), (274, 314), (266, 309)], E, .5); ln(p, Tv, [(562, 293), (566, 287.6), (580, 286), (578, 292)], E, .5)
    # gold wave above the window, straight lines, corner scrolls
    gl_(p, T, [(262, 338), (300, 335.6), (362, 332), (376, 334), (410, 348), (444, 362), (456, 363.8), (470, 362), (497, 345), (522, 327), (530, 323.6), (540, 326), (575, 344), (613, 360)], .85, None, 4); ln(p, T, [(236, 297), (270, 324), (560, 303.2), (577, 302), (586, 308)], E, .75); ln(p, T, [(182, 410), (330, 397.6), (700, 366), (803, 357)], E, .85)
    ln(p, T, [(705, 286), (764, 282)], E, .8); gl_(p, T, [(764, 282), (780, 303), (789, 320), (797, 338), (805, 357)], .8, None, 3)
    for L_ in ([(203, 305), (207, 320), (213, 336)], [(207, 311), (220, 324), (232, 325), (240, 332), (262, 338)], [(209, 322), (215, 320), (218, 326), (213, 334)], [(230, 341), (244, 332), (256, 332), (266, 338)], [(238, 340), (246, 334), (252, 339)], [(740, 363), (752, 355), (770, 353), (784, 344), (790, 322)], [(750, 361), (764, 355), (776, 359)], [(770, 359), (782, 349), (794, 357)], [(786, 346), (796, 344), (801, 356)], [(790, 330), (794, 338), (788, 346), (796, 352)], [(778, 352), (790, 350), (800, 348)]): gl_(p, T, L_, .5)
    ln(p, T, [(230, 341.4), (270, 338)], E, .6); fc = [(620, 353), (612, 358), (614, 366), (620, 369), (627, 365), (628, 357), (620, 353)]; ln(p, T, fc, E, .5); ln(p, T, [(620, 353), (616, 362), (620, 369), (624, 361), (620, 353)], E, .5); ln(p, T, [(613, 360), (620, 366), (627, 359)], E, .5)
    scs(p, 222, 334, 25.2, 3.4, G, K); scs(p, 592, 304, 24.6, 1.8, K, K); scs(p, 750, 290, 24.6, 1.9, K, K); scs(p, 768, 342, 26, 1.9, K, K); scs(p, 459, 358, 26, 3.6, G, K)
    ln(p, T, [(200, 401), (330, 391), (606, 366.8)], L, .5); return J('Shroud', [q for q in p if q])
def cyl_(o, Z, r=15.1):                                                                     # wrap a flat strand onto the round cell
    for v in o.data.vertices:
        s = 1 if v.co.y > 0 else -1; d = abs(v.co.y) - 15.6; dz = max(-r * .96, min(r * .96, v.co.z - Z)); v.co.y = s * (math.sqrt(r * r - dz * dz) + d); v.co.z = Z + dz
    return o
def build_core():                                                                           # glowing coil chamber behind the window: cell, rings, carrier arms
    P_, K, D, G, L, V, C, C2 = M['anp'], M['ank'], M['anz'], M['ang'], M['anl'], M['anv'], M['cya'], M['red']; p = []; Z = -10
    p.append(lx(0, Z, [(-86, 0), (-86, 15), (-345, 15), (-345, 0)], P_, 56)); p.append(xprism([(-10, -30.4), (10, -30.4), (10, 18.4), (-10, 18.4)], -86, -346, D)); p.append(xprism([(-22.2, -30.6), (22.2, -30.6), (22.2, -27), (-22.2, -27)], -86, -346, K))
    x_ = lambda u, v=365: q2(u, v, 15)[0]
    for a, b, r in ((190, 226, 17.6), (249, 263, 18.2), (438, 498, 17.6), (568, 606, 17.6)): p.append(lx(0, Z, [(x_(a), 0), (x_(a), r), (x_(b), r), (x_(b), 0)], K, 48))
    for u in (228, 247, 265, 436, 500, 566): x = x_(u); p.append(lx(0, Z, [(x + .8, 14), (x + .8, 16.8), (x - .8, 16.8), (x - .8, 14)], V, 48))
    p += ps(rcq([(195, 352), (213, 350), (215, 392), (197, 394)], 2, 2), 12, 22, K, .9); p += ps([(199, 356), (210, 355), (211, 388), (200, 389)], 20, 22.8, D, .4)
    # carrier arms crossing the cell, with pivots
    A1 = rcq([(306, 391), (328, 366), (347, 347), (363, 343), (364, 352), (374, 366), (390, 385), (386, 388)], 3, 3); p += ps(A1, 15.4, 21, K, 1.2); T = tree(p[-2]); ln(p, T, [(309, 389), (330, 367), (348, 349.6), (362, 346)], L, .5); ln(p, T, [(366, 354), (376, 368), (389, 384)], L, .45); scs(p, 337, 379, 21, 4.6, G, V); scs(p, 377, 375, 21, 2.6, G, V)
    A2 = rcq([(438, 362), (470, 366), (500, 352), (496, 366), (502, 374), (438, 379)], 3, 3); p += ps(A2, 15.4, 21, K, 1.2); ln(p, tree(p[-2]), [(442, 376), (500, 371)], L, .45); A3 = [(566, 344), (600, 364), (566, 368), (560, 362)]; p += ps(A3, 15.4, 20, K, 1)
    # light: central beam as a bright strip on both flanks, wound rings, rim lines
    for a, b in ((229, 247), (266, 330), (364, 436), (501, 566)):
        for s in (1, -1): GLB_.append(bevel(hull3([(x, s * y, Z + 1 + z) for x in (x_(a), x_(b)) for y, z in ((13, 2.0), (13, -2.0), (15.5, 1.2), (15.5, -1.2))], C2), .3, 1, 24)); GLW.append(one([(x_(a), s * 9.6, Z - 11.8), (x_(b), s * 9.6, Z - 11.8)], .7, C, 6)); GLW.append(one([(x_(a), s * 9.6, Z + 11.8), (x_(b), s * 9.6, Z + 11.8)], .55, C, 6))
    rg = lambda x, t, r, w: GLW.append(one([(x + t * math.cos(k * math.pi / 16), r * math.cos(k * math.pi / 16), Z + r * math.sin(k * math.pi / 16)) for k in range(33)], w, C, 6))
    for u in (274, 280, 286, 303, 309, 315): rg(x_(u), (6, -5, 7, -6, 5, -7)[(274, 280, 286, 303, 309, 315).index(u)], 15.3, .6)
    for u in (510, 516, 523, 530, 540, 546): rg(x_(u), 4.6, 15.3, .8)
    for u in (238, 242, 398, 407): rg(x_(u), 3, 15.2, .4)
    for q in (((268, 352), (300, 378), 21), ((290, 378), (326, 348), 22), ((372, 350), (404, 372), 23), ((396, 374), (432, 358), 24), ((506, 368), (546, 350), 25), ((300, 382), (330, 362), 26)): n0 = len(GLW); bolt_(q[0], q[1], 15.6, 15.6, q[2], .45, 8); GLW[n0:] = [cyl_(o_, Z) for o_ in GLW[n0:]]
    return J('Core', [q for q in p if q])
def build_pump():                                                                           # sculpted slide: serpentine ridge, finger swells, honeycomb pads
    V, U, K, D, L = M['anv'], M['anu'], M['ank'], M['anz'], M['anh']; p = []
    bt = [(580, 451), (525, 457), (518, 466), (511, 472), (500, 474), (491, 470), (483, 464), (470, 463), (460, 468), (440, 470), (422, 468), (411, 476), (401, 485), (393, 487), (385, 484), (377, 475), (368, 470.6), (347, 474), (338, 483), (329, 493), (318, 495), (309, 490), (300, 482), (290, 480), (278, 488), (250, 490), (232, 489), (215, 496), (204, 505), (185, 509), (177, 500), (173, 488)]
    P = [(173, 466), (182, 450), (205, 420), (213, 416), (320, 408.6), (455, 397), (517, 391), (525, 395), (592, 428), (593, 445)] + bt
    o = pb(P, 23.6, V, 0); o = cut(o, lx(0, -49, [(-60, 0), (-60, 15), (-360, 15), (-360, 0)], K, 48)); o = cut(o, xprism([(-9, -60), (9, -60), (9, -20), (-9, -20)], -60, -360, K)); o = bevel(tidy(o), 6, 1, 26); p.append(o)
    lo = [(181, 472), (206, 441), (301, 433), (366, 456.6), (396, 454.6), (462, 416.4), (526, 411.4), (578, 449)] + bt[1:]; q_ = ps(lo, 14, 28, V, 0); vx = [q2(u, 470, 28)[0] for u in (232, 301, 361, 425, 485.6)]; q_ = [cut(o_, *[axl((x, s * 46.6, -72), (0, s * .16, 1), [(-40, 0), (-40, 22), (36, 22), (36, 0)], V, 48) for x in vx]) for o_, s in zip(q_, (1, -1))]; q_ = [bevel(tidy(o_), 9, 2, 30) for o_ in q_]; p += q_; T = tree(q_[0])
    up = [(178, 460), (207, 422), (316, 412), (380, 441.6), (398, 439.6), (457, 399.4), (517, 394), (588, 432), (583, 446), (527, 407.6), (461, 412.4), (395, 450.6), (366.6, 452.4), (302, 429), (206, 437), (183, 463)]; q_ = [bevel(tidy(o_), 1.6, 1, 24) for o_ in ps(up, 14, 26.4, V, 0)]; p += q_; T2 = tree(q_[0])
    ln(p, T2, [(208, 424), (316, 414), (380, 443.4), (398, 441.4), (457, 401.6), (516, 396)], L, .5); ln(p, T, [(207, 443.6), (301, 435.6), (366, 459), (396, 457), (462, 419), (526, 414), (572, 446)], L, .5); vf = [(330, 412), (446, 402.6), (396, 434), (381, 436)]; p += ps(vf, 14, 24.6, V, 1)
    for Q_ in ([(258, 449), (265, 444), (285, 441), (288, 446), (285, 480), (277, 484), (254, 485), (258, 470)], [(314, 453), (343, 461), (346, 465), (336, 482), (327, 489), (319, 488), (323, 476)], [(453, 438), (459, 433), (471, 430), (473, 434), (471, 456), (465, 461), (444, 465), (449, 456)], [(498, 426), (502, 423), (516, 423), (524, 429), (531, 438), (531, 444), (523, 455), (513, 467), (505, 469), (508, 452)]):
        pd = ps(rcq(Q_, 3, 3), 20, 28.5, U, .8); p += pd; Tp = tree(pd[0]); [hexes(p, rcq(Q_, 3, 3), Tp, s, M['anx'], 1.8, 3.5, .14) for s in (1, -1)]
    return J('Pump', [q for q in p if q])
def build_tube():                                                                           # magazine tube, dust cover and lower shell with the status screen
    V, G, K, D, E, L = M['anv'], M['ang'], M['ank'], M['anz'], M['ane'], M['anl']; p = []
    p.append(lx(0, -49, [(-66, 0), (-66, 13.6), (-460, 13.6), (-460, 0)], V, 56)); p += [lx(0, -49, [(x, 13), (x, 14.6), (x - 3, 14.6), (x - 3, 13)], K, 48) for x in (-300, -352)]; p.append(xprism([(-20, -44), (20, -44), (22, -34), (-22, -34)], -86, -462, K))
    A = [(655, 384), (745, 369), (806, 369), (818, 372), (820, 407), (808, 413.4), (794, 415), (782, 412), (574, 429), (574, 421), (697, 409.4)]; o = pb(A, 24, G, 0); o = fac(o, [(574, 429), (782, 412), (794, 415), (808, 413.4), (820, 407)], 24, 9, 15, -1, 4); o = fac(o, [(574, 429), (782, 412), (794, 415), (808, 413.4), (820, 407)], 24, 15, 6, -1, 4); o = bevel(tidy(o), 1.8, 1, 24); p.append(o); T = tree(o); ln(p, T, [(660, 384.6), (746, 371.4), (762, 379), (794, 408)], K, 1.2); ln(p, T, [(752, 374), (792, 370.6)], L, .8); ln(p, T, [(576, 422), (696, 411)], L, .5)
    p += ps([(793, 372), (799, 371.6), (799, 385), (793, 385.6)], 20, 24.4, K, .3); p += ps(pill(702, 391.4, 735, 388.2, 13), 20, 24.7, K, .6); p += ps(pill(703, 391.3, 734, 388.3, 9), 22, 25.0, M['ant'], .3); T2 = tree(p[-2]); [GLW.append(q) for q in ps([(716, 388.6), (728, 387.4), (728, 388.4), (716, 389.6)], 24, 25.2, M['cya'], 0) + ps([(716, 391.4), (724, 390.6), (724, 391.6), (716, 392.4)], 24, 25.2, M['cya'], 0)]; p += [dsc(706.4, 391, 25, 1.8, .2, s, L, 20) for s in (1, -1)]
    return J('Tube', [q for q in p if q])
GEM = ([(828, 338), (838, 322), (858, 320), (868, 330), (869, 350), (858, 369), (841, 371), (829, 354)], [(875, 335), (886, 318), (905, 315), (915, 326), (915, 348), (903, 365), (888, 367), (876, 350)], [(921, 331), (932, 314), (951, 312), (960, 322), (960, 344), (949, 361), (934, 363), (922, 347)])
def build_receiver():                                                                       # sloped receiver with three gem wells, inset lid, black undercut
    G, A, K, D, E, L, W = M['anc'], M['ana'], M['ank'], M['anz'], M['ane'], M['anl'], M['anw']; p = []; Y = 26
    P = [(766, 281), (774, 266), (820, 265), (945, 252.4), (966, 252), (974, 254), (1040, 284), (1050, 287), (1059, 306), (1060, 322), (1047, 335), (1010, 343), (997, 345), (994, 352), (1002, 372), (1003, 388), (985, 391.6), (880, 402), (820, 408), (818, 372), (806, 357), (796, 322), (782, 297)]
    o = pb(P, Y, G, 0); o = slope(o, [(760, 325), (980, 307.4), (1072, 334)], [(752, 267.6), (971, 252.4), (1070, 297)], Y, 13, G); o = fac(o, [(820, 408), (985, 391.6), (1004, 389)], Y, 8, 9, -1, 4)
    g_ = lambda Q_, k: [(sum(q[0] for q in Q_) / 8 + (q[0] - sum(r[0] for r in Q_) / 8) * k, sum(q[1] for q in Q_) / 8 + (q[1] - sum(r[1] for r in Q_) / 8) * k) for q in Q_]
    for s in (1, -1): o = cut(o, *[yprism(tri(mx(Q_, Y)), min(s * 14, s * 40), max(s * 14, s * 40), K) for Q_ in GEM])
    o = bcut(o, [(858, 397), (881, 370), (961, 364), (970, 378), (984, 386), (880, 397)], Y, 4, K); o = bevel(tidy(o), .8, 1, 24); p.append(o); T = tree(o)
    ln(p, T, [(822, 266), (832, 274), (964, 264.4), (974, 267), (992, 288), (1002, 292), (1012, 286), (1016, 278)], K, .8); ln(p, T, [(882, 392.4), (982, 383.6)], L, .4)
    for Q_ in GEM:
        b_ = ps(g_(Q_, 1.0), 14, Y - 1.2, K, 0); k_ = [yprism(tri(mx(g_(Q_, .86), Y)), min(s * 10, s * 40), max(s * 10, s * 40), K) for s in (1, -1)]; p += [bevel(tidy(cut(o_, c_)), .5, 1, 24) for o_, c_ in zip(b_, k_)]; ln(p, T, [(q[0], q[1]) for q in g_(Q_, 1.05)[4:8]], L, .8)
    ln(p, T, [(826, 280.4), (930, 272.4)], E, .85); p += [txs('THREE HEARTS, ONE COIL', (858, 282.4), (906, 278.6), 20, s, E, 3, 1) for s in ()]
    BV = bvh(o); p += [drape(q, BV, s, .1) for s in (1, -1) for q in [txs('VOIDCOIL FOUNDRY - MK II', (836, 308.6), (939, 300.6), 30, s, E, 7.4, 1), txs('THREE HEARTS ONE COIL', (858, 283), (907, 279.2), 30, s, E, 3.0, 1), txs('STRIKE TWICE', (969, 345.6), (989, 344), 30, s, E, 2.4, 1)]]
    for u, v, h, m in ((803, 296, 27, W), (953, 283, 26, W), (979, 327, 21, E)):
        n0 = len(p); fang(p, u, v, h, 30, m); nw = p[n0:]; del p[n0:]
        for i, q in enumerate(nw): p.append(drape(q, BV, 1 if i % 2 == 0 else -1, .1))
    for u, v in ((808, 330), (855, 385), (977, 374)): scs(p, u, v, Y, 2.0, K, K)
    scs(p, 1031, 289, 22, 1.6, K, K); return J('Receiver', [q for q in p if q])
def build_gems():                                                                           # three cut stones, step-faceted, sitting in the wells
    A, C = M['anj'], M['cya']; p = []; random.seed(77)
    for Q_ in GEM:
        cx, cy = sum(q[0] for q in Q_) / 8, sum(q[1] for q in Q_) / 8; k = lambda f, a=0: [(cx + (q[0] - cx) * f * math.cos(a) - (q[1] - cy) * f * math.sin(a), cy + (q[1] - cy) * f * math.cos(a) + (q[0] - cx) * f * math.sin(a)) for q in Q_]
        for s in (1, -1):
            pts = [V3(*q, 14) for q in k(.9)] + [V3(*q, 18) for q in k(.92)] + [V3(*q, 22.6) for q in k(.68, .35)] + [V3(*q, 24.4) for q in k(.40)[::2]]; p.append(hull3([(a, s * b, c) for a, b, c in pts], A))
        T = tree(p[-2]); r1, r2 = k(.68, .35), k(.40)[::2]; [ln(p, T, [r1[i], r1[(i + 1) % 8]], M['anq'], .3, .05) for i in (0, 1, 2, 5, 6)]; ln(p, T, [r2[0], r2[1], r2[2]], M['anq'], .3, .05); [ln(p, T, [r2[i], r1[(2 * i) % 8]], M['anq'], .24, .05) for i in range(4)]
    return J('Gems', [q for q in p if q])
def build_rail():                                                                           # sight rail with teeth and the front clamp block
    G, K, D, A = M['anr'], M['ank'], M['anz'], M['ana']; p = []
    o = pb([(738, 260), (940, 245.4), (942, 256), (900, 262), (738, 274)], 11, G, 0); z0 = q2(840, 252, 11)[1]
    o = bevel(tidy(o), .9, 1, 24); a, b = q2(745, 259, 11)[0], q2(940, 246, 11)[0]; p.append(o); n = int((a - b) / 10); zt = [q2(738, 260, 11), q2(940, 245.4, 11)]
    for i in range(n): x = a - 6 - i * 10; z = zt[0][1] + (zt[1][1] - zt[0][1]) * (x - zt[0][0]) / (zt[1][0] - zt[0][0]); p.append(bevel(xprism([(-10.6, z - 1), (10.6, z - 1), (10.6, z + 1.2), (8.6, z + 2.4), (-8.6, z + 2.4), (-10.6, z + 1.2)], x, x - 5, G), .4, 1, 24))
    o = pb([(708, 254), (712, 241), (718, 240), (721, 243), (745, 243), (757, 245), (757, 259), (746, 260), (745, 277), (713, 278.4), (709, 272)], 13, G, 0); o = bevel(tidy(o), 2.4, 1, 24); p.append(o); T = tree(o); p += ps([(722, 246), (735, 248), (738, 262), (730, 275), (716, 276), (711, 258)], 10, 14.4, G, 1.6); p += ps([(747, 263), (780, 260.6), (780, 267), (749, 269)], 9, 13.4, A, .6); p.append(xprism([(-6, 0), (6, 0), (6, 6), (-6, 6)], q2(703, 246, 12)[0] + .3, q2(703, 246, 12)[0] - 3, D)) if 0 else None
    return J('Rail', [q for q in p if q])
def build_optic():                                                                          # open holo sight: thin eight-corner frame, violet film, swept side panes
    G, K, D, L, GL, C, C2 = M['anr'], M['ank'], M['anz'], M['anl'], M['lens'], M['cya'], M['red']; p = []; X0 = q2(767, 190, 25.5)[0]; zt, zb = 93.4, 50.4; W_ = 25.6
    hx = lambda w, b, t, c: [(-w + c, b), (w - c, b), (w, b + c), (w, t - c), (w - c, t), (-w + c, t), (-w, t - c), (-w, b + c)]
    o = xprism(hx(W_, zb, zt, 6), X0 + 1.4, X0 - 3.4, K); o = cut(o, xprism(hx(W_ - 2.0, zb + 2, zt - 1.8, 5.2), X0 + 10, X0 - 10, K)); p.append(bevel(tidy(o), .6, 1, 24)); GPN.append(xprism(hx(W_ - 1.8, zb + 2.2, zt - 2, 5.2), X0 - .6, X0 - 1.0, GL))
    sp = [(770, 164), (806.6, 163.4), (852, 216), (853, 226), (846, 229), (815, 231), (808, 226), (770, 226)]
    for s in (1, -1): GPN.append(yprism(tri(mx(sp, W_ - .8)), min(s * (W_ - 1.0), s * (W_ - .7)), max(s * (W_ - 1.0), s * (W_ - .7)), GL))
    gl2 = lambda L_, w=.22: [GLB_.append(one([(q[0], s * q[1], q[2]) for q in [V3(u, v, W_ - .5) for u, v in L_]], w, C2, 5)) for s in (1, -1)]
    for i in range(7): gl2([(772 + i * 4.6, 175 - i * .3), (772 + i * 4.6, 217 - i * .4)], .16)
    for i in range(7): gl2([(771, 177 + i * 6.4), (799, 175 + i * 6.4)], .16)
    gl2([(771, 177), (812, 174)], .3); gl2([(771, 196), (829, 193)], .32); [gl2([(803 + i * 5, 197 - i * .2), (803 + i * 5, 199 - i * .2)], .3) for i in range(6)]
    # reticle on the film
    xr = X0 + .1; g = lambda y0, z0, y1, z1, w=.26: GLB_.append(one([(xr, y0, z0), (xr, y1, z1)], w, C2, 5)); GLB_.append(one([(xr, 6.2 * math.cos(k * math.pi / 20), SZ + 6.2 * math.sin(k * math.pi / 20)) for k in range(41)], .3, C2, 5)); GLB_.append(one([(xr, .7 * math.cos(k * math.pi / 6), SZ + .7 * math.sin(k * math.pi / 6)) for k in range(13)], .3, C2, 5))
    for s in (1, -1):
        g(s * 6.2, SZ, s * 18, SZ); g(s * 1.8, SZ, s * 3.6, SZ)
        for t in (1, -1): g(s * 20.4, SZ + t * 15.4, s * 20.4, SZ + t * 11.6, .3); g(s * 20.4, SZ + t * 15.4, s * 17.4, SZ + t * 17.2, .3)
    g(0, SZ - 6.2, 0, SZ - 8.4); [g(-8 + i * 4, SZ - 15.6, -6 + i * 4, SZ - 15.6, .22) for i in range(5)]
    # base
    B_ = [(727, 236), (762, 239), (771, 228), (808, 226), (815, 233.4), (858, 231), (862, 222), (862, 252), (760, 258.4), (760, 244), (727, 241)]; o = pb(B_, 21, G, 0); o = bcut(o, [(790, 240), (797, 239.6), (803, 248), (791, 249)], 21, 9, K); o = bevel(tidy(o), 1.6, 1, 24); p.append(o); T = tree(o); ln(p, T, [(764, 242), (796, 239), (804, 246), (858, 242)], K, .7)
    o = pb([(857, 231), (861, 218), (872, 215), (889, 216), (894, 220), (895, 242), (876, 243.4), (875, 251), (860, 253)], 19, G, 0); o = cut(o, prof_([(V3(850, 214, 19)[0], 80), (V3(850, 214, 19)[0], 52.8), (V3(900, 214, 19)[0], 52.8), (V3(900, 214, 19)[0], 80)], -9, 9, K)); o = bevel(tidy(o), 2, 1, 24); p.append(o); ln(p, tree(o), [(863, 226), (874, 237)], L, .6)
    p.append(bevel(xprism([(-W_ + 1, 46), (W_ - 1, 46), (W_ - 1, 51), (W_ - 5, 52.6), (-W_ + 5, 52.6), (-W_ + 1, 51)], X0 + 4, X0 - 12, G), 1.2, 1, 24)); p += ps([(728, 208), (733, 206), (733, 218), (729, 217)], 25, 27, K, .5) if 0 else []
    scs(p, 771, 246, 21, 2.0, K, K); scs(p, 854, 247, 21, 3.4, G, K); p += [axl((q2(876, 238, 20)[0], s * 16, q2(876, 238, 20)[1]), (0, s, 0), [(0, 0), (0, 3.4), (5, 3.4), (5.6, 2.8), (5.6, 0)], G, 20) for s in (1, -1)]; p.append(xprism([(-10, 30), (10, 30), (10, 47), (-10, 47)], X0 - 4, X0 - 80, D)); OPX['x'] = X0; OPX['c'] = (0, SZ); return J('Optic', [q for q in p if q])
def build_stock():                                                                          # swept knuckle and raked arm with a plum cheek strip
    G, A, K, D, E, L, U, V = M['ang'], M['ana'], M['ank'], M['anz'], M['ane'], M['anl'], M['anu'], M['anv']; p = []
    KN = [(1000, 346), (1012, 343), (1046, 336), (1061, 321), (1062, 307), (1054, 287), (1062, 289), (1110, 311), (1108, 352), (1092, 376), (1076, 384), (1062, 394), (1055, 386.4), (1004, 389), (1004, 374), (996, 356)]; o = pb(rcq(KN, 3, 2), 22, G, 0); o = fac(o, [(1054, 287), (1062, 289), (1112, 312)], 22, 10, 19, 1, 5); o = bevel(tidy(o), 2.6, 1, 24); p.append(o); T = tree(o)
    AR = [(1062, 296), (1117, 314), (1125, 325), (1270, 398), (1338, 432), (1346, 446), (1350, 470), (1350, 488), (1345, 490), (1330, 484), (1240, 447), (1120, 389), (1105, 378), (1085, 377), (1072, 382), (1064, 340)]; o = pb(AR, 16, G, 0); o = fac(o, [(1062, 296), (1117, 314), (1125, 325), (1338, 432)], 16, 9.5, 17, 1, 3); o = fac(o, [(1062, 296), (1117, 314), (1125, 325), (1338, 432)], 16, 14, 8, 1, 3); o = fac(o, [(1090, 377), (1105, 378), (1120, 389), (1240, 447), (1332, 485)], 16, 8, 15, -1, 3); o = fac(o, [(1090, 377), (1105, 378), (1120, 389), (1240, 447), (1332, 485)], 16, 13, 7, -1, 3); o = bevel(tidy(o), 1.6, 1, 24); p.append(o); T2 = tree(o)
    cs = [(1126, 326), (1270, 398.6), (1286, 409), (1268, 409.6), (1133, 343)]; p.append(pb([(1127, 325), (1272, 398), (1278, 407), (1264, 409), (1135, 345)], 14.6, U, 3)); p.append(pb([(1126, 326), (1134, 330), (1136, 344), (1130, 340)], 13, K, .6)); ln(p, T2, [(1090, 384), (1106, 386), (1240, 446), (1330, 482)], K, 1.0) if 0 else None
    gl_(p, T, [(1012, 386), (1012, 372), (1010, 366), (1016, 358), (1030, 352), (1050, 346), (1062, 336), (1069, 322), (1066, 306), (1058, 292)], .7, None, 4); gl_(p, T, [(1012, 349), (1034, 345), (1052, 340), (1063, 328), (1066, 316)], .6, None, 4); ln(p, T, [(1012, 349), (1012, 384)], E, .6)
    for L_ in ([(1013, 352), (1020, 358), (1014, 364)], [(1022, 349), (1026, 356), (1034, 347)], [(1036, 347), (1042, 351), (1050, 343)], [(1012, 366), (1018, 370), (1013, 380)], [(1020, 350), (1017, 356), (1024, 356)], [(1013, 372), (1019, 366), (1020, 358)]): gl_(p, T, L_, .45)
    ln(p, T, [(999, 350), (1012, 346), (1046, 339), (1064, 323), (1064, 306), (1056, 289)], L, .8); scs(p, 1005, 355, 22, 3.6, K, L); scs(p, 1075, 314, 19, 2.0, K, K); scs(p, 1146, 373, 16, 3.4, G, L); scs(p, 1333, 457, 16, 2.6, G, L); return J('Stock', [q for q in p if q])
def build_butt():                                                                           # raked strut, flat comb and honeycomb pad
    G, K, D, L, U = M['ang'], M['ank'], M['anz'], M['anl'], M['anu']; p = []
    P = [(1292, 235), (1300, 234), (1345, 230.6), (1363, 232), (1362, 250), (1352, 280), (1347, 310), (1346, 380), (1345, 430), (1348, 452), (1338, 436), (1292, 413), (1279, 404), (1304, 266), (1299, 258), (1292, 246)]; o = pb(P, 11.6, G, 0); o = fac(o, [(1262, 395), (1291, 262)], 11.6, 6, 6, 1, 2) if 0 else o; o = bevel(tidy(o), 2.8, 1, 24); p.append(o); T = tree(o)
    ln(p, T, [(1310, 268), (1286, 400)], K, .6)
    p.append(pb([(1293, 235), (1300, 233.6), (1345, 231.6), (1363.6, 232), (1363, 237), (1302, 240), (1294, 241)], 13.4, G, 1.2)); pd = [(1363, 236), (1363, 250), (1353, 280), (1348.4, 310), (1347, 380), (1347, 440), (1351, 476), (1347, 474), (1338, 424), (1328, 390), (1318, 354), (1313, 330), (1315, 312), (1322, 298), (1340, 276)]; q_ = pb(rcq(pd, 3, 3), 12.8, U, 1.4); p.append(q_); Tp = tree(q_); [hexes(p, rcq(pd, 3, 3), Tp, s, M['anx'], 1.8, 3.6, .14) for s in (1, -1)]
    scs(p, 1322, 332, 12.8, 1.8, K, K); return J('Butt', [q for q in p if q])
def build_grip():                                                                           # raked grip: gunmetal spine, two honeycomb panels, flared foot
    G, K, D, L, U, V = M['ang'], M['ank'], M['anz'], M['anl'], M['anu'], M['anv']; p = []
    P = [(954, 440), (960, 426), (975, 412), (1004, 402), (1009, 386), (1062, 384), (1062, 394), (1054, 401), (1052, 415), (1052, 432), (1063, 452), (1075, 478), (1083, 510), (1083, 522), (1070, 534), (1034, 551), (1020, 546), (1018, 532), (1014, 515), (1004, 486), (988, 462), (970, 448)]; o = pb(P, 13.8, G, 0); o = cut(o, prof_(mx([(960, 425), (985, 406), (985, 418), (964, 436), (956, 438)], 13.8), -30, 30, K)) if 0 else o; o = bevel(tidy(o), 4.6, 2, 24); p.append(o); T = tree(o)
    fr = [(968, 450), (1004, 448), (1016, 453), (1031, 470), (1050, 501), (1052, 527), (1034, 538), (1019, 535), (1012, 514), (1002, 485), (986, 462)]; bk = [(1050, 404), (1031, 412), (1024, 428), (1035, 450), (1055, 482), (1066, 530), (1078, 520), (1076, 500), (1065, 467), (1048, 435), (1048, 415)]
    for Q_ in (fr, bk): pd = pb(rcq(Q_, 4, 3), 14.6, U, 3); p.append(pd); Tp = tree(pd); [hexes(p, rcq(Q_, 4, 3), Tp, s, M['anx'], 1.8, 3.5, .14) for s in (1, -1)]
    C_ = spl_([(976, 454), (993, 466), (1006, 486), (1015, 512), (1019, 530)], 5)
    for u, v in C_[1:-1]: x, z = q2(u, v, 13); p.append(one([(x + 1.75, -9.4, z), (x + 1.75, 9.4, z)], .9, M['anx'], 6))
    F_ = [(1020, 541), (1034, 552), (1062, 539), (1107, 512), (1110, 518), (1100, 534), (1050, 562), (1040, 566.4), (1032, 564), (1026, 552)]; p.append(pb(F_, 14, G, 1.8)); p.append(pb([(1019, 537), (1036, 548), (1080, 526), (1082, 532), (1036, 554), (1020, 546)], 14.6, K, 1))
    B_ = [(961, 437), (985, 421), (984, 402), (998, 399), (1011, 412), (1010, 418), (975, 436)]; p += ps(B_, 8, 15, K, 1.2); T3 = tree(p[-2]); ln(p, T3, [(964, 435.6), (987, 421), (1008, 414)], L, .5); p += ps([(985, 404), (990, 402), (988, 420), (984, 424)], 10, 15.8, V, .5); scs(p, 998, 411, 15, 3.8, V, V); scs(p, 1059, 528, 14, 2.4, K, L); scs(p, 1041, 417, 14.6, 1.8, K, K); return J('Grip', [q for q in p if q])
def build_trigger():
    K, L = M['ank'], M['anl']; o = pb([(936, 392), (957, 390), (955, 408), (954, 429), (947, 439), (941, 440.6), (938, 437), (945.6, 424), (947, 412), (941, 403)], 4, K, 1.1); return J('Trigger', [o] + ps([(945, 408), (951, 408), (950, 428), (944, 435), (941, 435), (946, 424)], 2.6, 4.5, M['ang'], .3))
def build_lower():                                                                          # trigger shelf and forward lug
    K, D, G = M['ank'], M['anz'], M['ang']; p = [pb([(868, 392), (1008, 380), (1009, 398), (985, 402), (868, 400.6)], 13, K, 1.4), bevel(pb([(907, 396), (945, 394), (944, 402), (932, 405.6), (925, 414), (917, 414.4), (909, 408)], 6, K, 0), 1.8, 1, 24)]; return J('Lower', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('anx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('anc', '#54565a', '#484a4e', {'metal': 0.92, 'rough': 0.24, 'wear': '#a8a8a8', 'edge': 0.6, 'scratch': 0.12, 'dirt': 0.12}), ('ang', '#6c6e69', '#5e605b', {'metal': 0.92, 'rough': 0.24, 'wear': '#c0c0b8', 'edge': 0.6, 'scratch': 0.12, 'dirt': 0.12}), ('anb', '#5c5862', '#4e4a54', {'metal': 0.92, 'rough': 0.24, 'wear': '#b0acb4', 'edge': 0.8, 'scratch': 0.15, 'dirt': 0.15}), ('ana', '#9a9c9e', '#8a8c8e', {'metal': 0.94, 'rough': 0.22, 'wear': '#d0d0cc', 'edge': 0.6, 'scratch': 0.12, 'dirt': 0.12}), ('anr', '#56565e', '#4a4a52', {'metal': 0.85, 'rough': 0.27, 'wear': '#9c9ca4', 'edge': 0.8, 'scratch': 0.15, 'dirt': 0.15}), ('anv', '#523c5a', '#44324c', {'metal': 0.88, 'rough': 0.22, 'wear': '#b09abe', 'edge': 0.7, 'scratch': 0.1, 'dirt': 0.12}), ('anh', '#8c7a98', '#7a6888', {'metal': 0.9, 'rough': 0.22, 'wear': '#c0b0cc', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('anu', '#4a3060', '#3e2852', {'metal': 0.3, 'rough': 0.4, 'wear': '#7a5c92', 'edge': 0.4, 'scratch': 0.08, 'dirt': 0.15}), ('anx', '#241a36', '#1e152e', {'metal': 0.2, 'rough': 0.5, 'edge': 0.2, 'scratch': 0.1}), ('ank', '#26262a', '#1e1e22', {'metal': 0.6, 'rough': 0.34, 'wear': '#5e5e64', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.3}), ('anz', '#0a090c', '#070608', {'metal': 0, 'rough': 0.8, 'wear': '#1a1a1e', 'edge': 0.1}), ('ane', '#c8a45c', '#b08c48', {'metal': 0.95, 'rough': 0.22, 'wear': '#f0d898', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.2}), ('anl', '#b0b0b2', '#a0a0a4', {'metal': 0.95, 'rough': 0.2, 'wear': '#e0e0e2', 'edge': 0.7, 'scratch': 0.4, 'dirt': 0.3}), ('anw', '#e4e4e2', '#d4d4d2', {'metal': 0.1, 'rough': 0.4, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.2}), ('ant', '#1c2c34', '#16242a', {'metal': 0.3, 'rough': 0.2, 'edge': 0.2}), ('anq', '#d8b8ff', '#c8a4f8', {'metal': 0.2, 'rough': 0.2, 'edge': 0, 'scratch': 0, 'dirt': 0}), ('anp', '#808080', '#767676', {'metal': 0.4, 'rough': 0.18, 'wear': '#c0a0f0', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('anj', '#808080', '#767676', {'metal': 0.55, 'rough': 0.1, 'wear': '#d0b8ff', 'edge': 0.4, 'scratch': 0.05, 'dirt': 0.05}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101800 + i, **k)
    paints(); energy('red', '#e2a4ff', 1.0); GLB_.clear()
    energy('cya', '#a236ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('anx_frs_gls', '#8a50f0', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Nose', build_nose), ('Collar', build_collar), ('Shroud', build_shroud), ('Core', build_core), ('Pump', build_pump), ('Tube', build_tube), ('Receiver', build_receiver), ('Gems', build_gems), ('Rail', build_rail), ('Optic', build_optic), ('Stock', build_stock), ('Butt', build_butt), ('Grip', build_grip), ('Trigger', build_trigger), ('Lower', build_lower)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1036, 470, 0); pr('TRIG', 950, 422, 0); pr('FORE', 380, 478, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'ANACONDREAD', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(948, 392, 0)), 'Pump': at3(*V3(380, 440, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
