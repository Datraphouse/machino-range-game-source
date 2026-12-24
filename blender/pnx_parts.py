# PORTABLE NUKABOOM cage launcher (game id pnk, build id pnx). Shares camera and chassis with Opp Stoppa, on Rare Grade/Portable Nukaboom.jpg. Maker words and marks are our own.
# Moving: Trigger. Glow: GlowCyan (reticles); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'pnx_vp.py'\""))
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
HS = [(14, 48.6), (26, 44.6), (43.6, 22), (45.6, 12), (45.6, -34), (39, -45), (20, -50), (-20, -50), (-39, -45), (-45.6, -34), (-45.6, 12), (-43.6, 22), (-26, 44.6), (-14, 48.6)]
WB = 18.0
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
ZS = 92.6                                                                                   # scope axis height
def seg_(ST, t0, t1, m, n=10, b=.6):                                                        # curved bar: part of a tube wall between two angles, ST = [(x, inner r, outer r)]
    A = [math.radians(t0 + (t1 - t0) * i / n) for i in range(n + 1)]; w = 2 * (n + 1); V, F = [], []
    for x, ri, ro in ST: V += [tuple(at3(x, ro * math.cos(a), ro * math.sin(a))) for a in A] + [tuple(at3(x, ri * math.cos(a), ri * math.sin(a))) for a in A[::-1]]
    for k in range(len(ST) - 1): F += [(k * w + i, k * w + (i + 1) % w, (k + 1) * w + (i + 1) % w, (k + 1) * w + i) for i in range(w)]
    e = (len(ST) - 1) * w
    for o_ in (0, e): F += [(o_ + i, o_ + i + 1, o_ + w - 2 - i, o_ + w - 1 - i) for i in range(n)]
    o = mat(_mesh('sg', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return bevel(o, b, 1, 35) if b else o
def both_(ST, t0, t1, m, n=10, b=.6): return [seg_(ST, t0, t1, m, n, b), seg_(ST, 180 - t1, 180 - t0, m, n, b)]
def rtube(x): return float(_np.interp(-x, [500, 532, 716, 1010], [38.8, 38.5, 36.6, 33.2]))
def build_housing():                                                                        # clamp housing, equipment box with bail, cable junction
    B, BL, BD, G, D, K, H, A, W_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd']; p = []
    P = [(498, 206), (505, 230), (510, 270), (510, 330), (512, 350), (655, 350), (657, 330), (654, 300), (645, 272), (624, 258.5), (566, 261.5), (556, 256), (548, 206)]
    o = skm(HS, mx(P, 45), B, -200, -420); p.append(bevel(tidy(o), 1.6, 2, 30)); T = tree(p[0])
    # own mark: a kite split by two rails
    for L in ([(526, 225), (541, 249), (529, 265), (512, 251), (526, 225)], [(527, 233), (536, 250), (518, 249), (527, 233)], [(516, 253), (530, 259), (538, 253)]):
        for a, b in zip(L, L[1:]): addp(p, lnC(T, [a, b], 1, W_, .8, .16, 4)); addp(p, lnC(T, [a, b], -1, W_, .8, .16, 4))
    for L in ([(502, 220), (548, 214)], [(512, 268), (556, 263)], [(640, 275), (650, 300), (652, 345)]): addp(p, [lnC(T, L, s, BD, .7, .12, 5) for s in (1, -1)]) if 0 else [addp(p, lnC(T, L, s, BD, .7, .12, 5)) for s in (1, -1)]
    # junction block feeding the cables
    q = side([(560, 213), (566, 210), (604, 208), (606, 212), (606, 254), (602, 258), (567, 261), (560, 256)], 48, 20, 48, B, 1.4); p += q
    for s in (1, -1):
        for v in (227, 251): bolt(569.4, v, 48, 1.7, s, p)
        for v, r in ((225, 4.6), (240, 5.4)): p.append(fit((604, v, 41), (612, v - .6, 41), r, [(0, 0), (0, 1.15), (.6, 1.15), (.6, 1.35), (1, 1.35), (1, 0)], A, s))
    # equipment box
    Yb = 60.0; xa, xb = V3(518, 330, Yb)[0], V3(613, 318, Yb)[0]; zt, zb = V3(518, 304, Yb)[2], V3(518, 352, Yb)[2]; z2 = V3(509, 284, 49)[2]; zm = zb + (zt - zb) * .54
    for s in (1, -1):
        o = xprism([(s * y, z) for y, z in [(43, zb), (Yb - 1, zb), (Yb, zb + 1), (Yb, zm - .5), (43, zm - .5)]], xa, xb, G); p.append(bevel(o, .9, 1, 28))
        o = xprism([(s * y, z) for y, z in [(43, zm + .5), (Yb + .5, zm + .5), (Yb + .5, zt), (50, z2), (43, z2)]], xa + .5, xb - .5, G); p.append(bevel(o, 1.1, 1, 28)); p.append(xprism([(s * 43, zb + 1), (s * (Yb - 1), zb + 1), (s * (Yb - 1), zt - 1), (s * 43, z2 - 2)], xa - 1, xb + 1, K))
        nx = lambda f, k: (50 + (Yb + .5 - 50) * f + .6 * k, z2 + (zt - z2) * f + .8 * k)      # points on the sloping lid
        for x in (xa - 13, xb + 11): a, b = nx(.02, .8), nx(.95, .8); p.append(beam((x, s * a[0], a[1]), (x, s * b[0], b[1]), 6.4, 2.6, D, up=(0, s * .6, .8))); a, b = nx(.2, 2), nx(.7, 2); p.append(beam((x, s * a[0], a[1]), (x, s * b[0], b[1]), 3.4, 1.8, A, up=(0, s * .6, .8)))
        a = nx(.72, 1.0); p.append(beam((xa - 27, s * a[0], a[1]), (xb + 24, s * a[0], a[1]), 4.2, 3.2, A, up=(0, s * .6, .8))); a = nx(.95, .6); p.append(beam((xa - 25, s * a[0], a[1]), (xb + 26, s * a[0], a[1]), 2.2, 1.4, D, up=(0, s * .6, .8)))
        # wire bail and hinge plate under the box
        p.append(one([(x, s * y, z) for x, y, z in smooth_([V3(498, 333, 52), V3(501, 343, 55), V3(510, 354, 60), V3(522, 359.4, 62), V3(533, 360, 62)])], 1.75, A, 10)); p.append(one([(x, s * y, z) for x, y, z in smooth_([V3(606, 351, 62), V3(615, 349, 62), V3(618, 342, 60), V3(615, 334, 57), V3(609, 327, 52)])], 1.75, A, 10))
        c = V3(531, 360, 60); e = V3(609, 349.5, 60); p.append(beam((c[0], s * 60, c[2]), (e[0], s * 60, e[2]), 5.0, 6.4, BL)); p.append(beam((c[0] - 6, s * 50, c[2] + 1), (e[0] + 6, s * 50, e[2] + 1), 20, 3.4, B))
        for u, v in ((499, 332), (610, 326)): q = V3(u, v, 48); p.append(cylx(s * 48, q[2], q[0] + 3, q[0] - 3, 3.0, D, .5, 20))
    for u, v in ((516, 215), (546, 268), (640, 320)):
        for s in (1, -1): sr2(p, u, v, T, s, 1.6)
    return J('Housing', [q for q in p if q])
def build_bay():                                                                            # open cable bay: ribbed core, copper hoses, wire loom, guards
    B, BL, BD, G, D, K, H, A, CO = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['cop']; p = []
    p.append(lx(0, 0, [(-330, 0), (-330, 30), (-520, 30), (-520, 0)], K, 72))
    for i in range(9): x = -420 - i * 9; p.append(lx(0, 0, [(x, 28), (x, 32.6), (x - .8, 33.6), (x - 5, 33.6), (x - 5.8, 32.6), (x - 5.8, 28)], G if i % 2 else D, 72))
    p.append(xprism([(-24, 24), (24, 24), (21, 44), (-21, 44)], -330, -512, D)); p.append(xprism([(-30, -40), (30, -40), (34, -26), (-34, -26)], -335, -512, D))
    # upper ledges
    p += side([(612, 206), (735, 197), (735, 211), (657, 217), (646, 226), (612, 218)], 36, 10, 34, BD, .8); p += side([(655, 222), (735, 215), (733, 226), (724, 232), (668, 238), (660, 234)], 40, 26, 38, B, 1.0)
    q = side([(731, 218), (745, 211), (762, 204), (832, 200), (836, 204), (828, 213), (762, 218), (742, 229), (735, 226)], 46, 30, 45, BL, 1.1); 
    for i in (0, 1): q[i] = cut(q[i], yprism(tri(mx([(807, 205.4), (823, 204), (823, 210), (806, 211.6)], 46)), -70, 70, K))
    p += q
    # lower guard with its open catch
    q = side([(656, 312), (662, 309), (730, 303.5), (736, 300), (745, 304), (757, 311), (806, 304.5), (818, 296), (836, 288.5), (838, 295), (829, 304), (804, 315), (748, 326), (737, 325), (727, 317), (724, 321), (660, 327)], 46, 26, 45, B, 1.2); 
    for i in (0, 1): q[i] = cut(q[i], yprism(tri(mx([(741, 308), (750, 311), (751, 319), (742, 317)], 46)), -70, 70, K)); q[i] = cut(q[i], yprism(tri(mx([(814, 307), (826, 298), (829, 300), (818, 310)], 46)), -70, 70, K))
    p += q
    # slanted vent block under the bay
    for i in range(3): p += side([(672 + i * 17, 336 - i * 1.6), (688 + i * 17, 321 - i * 1.6), (697 + i * 17, 320 - i * 1.6), (681 + i * 17, 335 - i * 1.6)], 40, 20, 40, G if i < 2 else D, .5)
    p += side([(658, 326), (730, 319), (724, 345), (658, 352)], 38, 16, 37, K, .5)
    # hoses
    U1 = [(608, 225, 42), (622, 224, 44), (638, 230, 45), (656, 243, 45), (676, 248, 45), (712, 246, 45), (750, 243, 45), (770, 239, 44), (782, 230, 41), (790, 220, 36)]; U2 = [(608, 240, 42), (624, 242, 45), (644, 256, 47), (668, 264, 47), (700, 264, 47), (745, 260, 47), (768, 256, 46), (786, 245, 43), (800, 232, 39), (815, 226, 33)]
    for s in (1, -1): p.append(one([(x, s * y, z) for x, y, z in smooth_([V3(*q) for q in U1], 7)], 3.9, CO, 20))
    p += cab(U2, 4.9, CO, M['brs'])
    for s in (1, -1):
        for A_, B_, r in (((752, 246, 45), (760, 244, 45), 5.0), ((760, 260, 47), (768, 258, 46.6), 6.0)): p.append(fit(A_, B_, r, [(0, 0), (0, .95), (.1, 1.05), (.9, 1.05), (1, .95), (1, 0)], D, s))
        for i in range(9):                                                                  # pale wire loom
            f = i / 8; dv = f * 21; y = 41.5 + 2.2 * math.sin(i * 2.1); L = [(676 + f * 26, 304 - f * 1, y - 7), (690 + f * 20, 290 + f * 9, y - 1), (710 + f * 12, 277 + dv * .8, y + 1), (736, 271 + dv, y + 2), (768, 271.6 + dv, y + 2), (790, 274 + dv * .8, y), (806, 271 + dv * .66, y - 4), (822, 267 + dv * .5, y - 11)]
            p.append(one([(x, s * y_, z) for x, y_, z in smooth_([V3(*q) for q in L], 4)], 1.32, A, 6))
        for u in (738, 768): a, b = V3(u, 268, 46), V3(u - 1, 298, 46); p.append(beam((a[0], s * 43.6, a[2]), (b[0], s * 43.6, b[2]), 3.4, 5.6, D, up=(0, 1, 0)))
    return J('Bay', [q for q in p if q])
def build_tube():                                                                           # rear tube: collars, four long bars over a steel liner, greeble collar, end cap
    B, BL, BD, G, D, K, H, A = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2']; p = []; R = rtube
    p.append(lx(0, 0, [(-505, 0), (-505, 30.5), (-716, 29.2), (-1036, 26.6), (-1036, 0)], M['gun'], 96))
    for P, m in (([(-496, 28), (-496, 39.0), (-497, 40.2), (-529, 39.4), (-529.8, 38.4), (-529.8, 28)], B), ([(-529.6, 28), (-529.6, 36.6), (-532.6, 36.6), (-532.6, 28)], K), ([(-532.4, 28), (-532.4, 37.9), (-533, 38.6), (-542, 38.4), (-542.6, 37.7), (-542.6, 28)], G), ([(-542.4, 28), (-542.4, 36.2), (-545.4, 36.2), (-545.4, 28)], K), ([(-545.2, 28), (-545.2, 37.8), (-546, 38.6), (-576, 38.2), (-576.8, 37.4), (-576.8, 28)], B)): p.append(lx(0, 0, P, m, 120))
    for t in (0, 90, 180, 270): p.append(seg_([(-533, 38, 39.4), (-541, 38, 39.2)], t - 5, t + 5, A, 4, .3))
    LB = lambda xa, xb, d=0: [(x, 27.5, R(x) + d) for x in [xa + (xb - xa) * i / 6 for i in range(7)]]
    for a, b in ((57, 123), (-124, -56)): p += [seg_(LB(-575, -714), a, b, B, 18, 1.0), seg_(LB(-716, -1008), a, b, B, 18, 1.0)]     # crown and keel bars
    p += both_(LB(-588, -712, -.6), -15, 24, D, 12, .8); q = both_(LB(-716, -1008), -10, 20, B, 10, 1.0); p += q; T = tree(q[0])
    p += both_(LB(-575, -604, 1.0), 7, 27, B, 8, .8); p += both_([(-575, 28, 38.8), (-592, 28, 38.4)], 26, 58, B, 10, .8); p += both_([(-575, 28, 38.8), (-590, 28, 38.4)], -57, 8, B, 16, .8)
    # machine-cut relief on the first bar
    for x0, x1, a, b, h, m in ((-606, -612, 0, 20, 1.6, B), (-606, -632, 17, 21, 2.0, B), (-606, -632, -3, 1, 2.0, B), (-616, -619, 3, 15, 1.4, A), (-624, -627, 3, 15, 1.4, A), (-634, -652, -8, 0, 2.4, B), (-634, -652, 18, 26, 2.4, B), (-638, -648, 4, 14, 3.2, A), (-655, -660, -10, 22, 2.2, B), (-662, -684, 13, 19, 2.0, B), (-662, -684, -9, -3, 2.0, B), (-664, -668, 0, 9, 1.8, A), (-672, -678, 0, 9, 1.4, B), (-686, -711, -10, 20, 1.6, B)): p += both_([(x0, 33, R(x0) + h), (x1, 33, R(x1) + h)], a, b, m, 4, .4)
    p += both_([(-642, 34, R(-642) + 4.6), (-645.5, 34, R(-645) + 4.6)], 6, 12, D, 3, .3)
    for i in range(9): x = -606 - i * 6.6; L_ = 7 if i % 3 else 11; p += both_([(x, 28, 32.6), (x - 3.2, 28, 32.6)], 33, 33 + L_, B if i % 2 else A, 3, .3); p += both_([(x, 28, 32.4), (x - 3.0, 28, 32.4)], -20 - L_, -20, D if i % 2 else B, 3, .3)
    for x0, x1 in ((-604, -640), (-650, -668)): p += both_([(x0, 28, 32.2), (x1, 28, 32.0)], 28, 31, B, 3, .3); p += both_([(x0, 28, 32.2), (x1, 28, 32.0)], 45, 48, B, 3, .3)
    p.append(lx(0, 0, [(-668, 27), (-668, 31.4), (-669, 32), (-672, 32), (-673, 31.3), (-673, 27)], G, 96)); p.append(lx(0, 0, [(-967, 25), (-967, 28.2), (-969, 28.8), (-972, 28.2), (-972, 25)], G, 96))
    p += both_([(-719, 34, R(-719) + .5), (-740, 34, R(-740) + .5)], -6, 15, B, 6, .4); p += both_([(-986, 30, R(-986) + .5), (-1002, 30, R(-1002) + .5)], -6, 16, B, 6, .4); p += both_([(-723, 34, R(-723) + .9), (-726, 34, R(-726) + .9)], 1, 6, K, 3, 0)
    for s in (1, -1):
        for L in ([(1062, 224), (1240, 209)], [(1062, 243), (1240, 226)]): addp(p, lnC(T, L, s, BD, .6, .12, 6))
    # flared end cap
    for P, m in (([(-1004, 26), (-1004, 33.2), (-1005, 34.0), (-1016, 34.4), (-1026, 36.4), (-1026, 26)], B), ([(-1025.8, 26), (-1025.8, 35.4), (-1028.4, 35.4), (-1028.4, 26)], K), ([(-1028.2, 24), (-1028.2, 36.8), (-1031, 40.4), (-1040, 42.2), (-1044, 42.2), (-1045, 41.7), (-1066, 41.7), (-1071, 40), (-1072, 37.4), (-1072, 24)], B), ([(-1065, 0), (-1065, 34.6), (-1072.6, 35.6), (-1072.6, 30), (-1066, 28), (-1066, 0)], D), ([(-1065.4, 0), (-1065.4, 24), (-1068, 24), (-1069, 20), (-1069, 0)], H)): p.append(lx(0, 0, P, m, 120))
    for i in range(12): a = i * math.pi / 6; p.append(lx(32.4 * math.cos(a), 32.4 * math.sin(a), [(-1071, 0), (-1071, 1.5), (-1073.8, 1.5), (-1074, 1.1), (-1074, 0)], A, 12))
    return J('Tube', [q for q in p if q])
def build_frame():                                                                          # long lower frame with raised pods, foregrip block and cheek beam
    B, BL, BD, G, D, K, H, A, W_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd']; p = []
    P = [(236, 404), (240, 461), (264, 457), (456, 428.6), (466, 431), (512, 450), (548, 441), (551, 404), (557, 397), (565, 402), (566, 429), (669, 413.5), (704, 376), (850, 352), (838, 330), (816, 326), (650, 349), (540, 364), (351, 391), (330, 379), (300, 382), (254, 392)]
    q = plate(P, WB, WB, -1, B, 2.6); o = q[0]; T = tree(o); p += q
    p.append(xprism([(-13, -62), (13, -62), (16, -38), (-16, -38)], -96, -522, BD)); p.append(xprism([(-22, -52), (22, -52), (30, -36), (-30, -36)], -262, -500, D))
    p += plate([(238, 408), (262, 400), (318, 393), (328, 393.5), (337, 397.5), (343.5, 404), (347, 412), (346.5, 421), (342, 429), (335, 434.5), (326, 437.4), (242, 449)], WB, WB + 1.8, 10, B, 1.3)
    p += plate([(492, 372), (505, 368), (540, 366), (552, 380), (552, 402), (502, 416), (493, 416), (484, 411), (478, 402), (476, 392), (478, 383), (484, 376)], WB, WB + 3.2, 10, B, 2.0); p += plate([(541, 365), (649, 349.6), (649, 371), (556, 385), (550, 382)], WB, WB + 1.2, 10, B, .7)
    TP = tree(p[-1])
    for s in (1, -1):
        for L in ([(238, 451), (330, 438), (344, 430), (351, 416), (347, 400), (330, 385)],): addp(p, lnC(T, L, s, K, 1.0, .16, 3))
        for L in ([(351, 392.6), (464, 378)], [(268, 456), (456, 427), (512, 448)], [(567, 427), (667, 412), (703, 377)]): addp(p, lnC(T, L, s, BL, .4, .12, 5))
        for L in ([(382, 394), (406, 421), (390, 431), (374, 420), (382, 394)], [(390, 400), (398, 416), (381, 418), (390, 400)], [(378, 422), (391, 427), (402, 421)]):
            for a, b in zip(L, L[1:]): addp(p, lnC(T, [a, b], s, W_, .8, .2, 4))
        p.append(txs('UNIT 9 // SHOULDER LOT 4', (657, 362), (752, 350), WB, s, W_, 6, 1)); p.append(txs('KEEP BACK CLEAR', (657, 371.6), (722, 363.6), WB, s, W_, 5, 1)); pass
        for u, v in ((534, 433), (541, 431), (537, 437), (546, 436), (545, 420)): p.append(disc(u, v, WB + .05, 1.3, .4, s, K, 16)) if u != 545 else bolt(u, v, WB, 1.8, s, p)
        p.append(pl([(594, 369), (605, 367.4), (605, 370), (594, 371.6)], WB + 1.2, .3, .05, W_, s, .1)); p.append(pl([(622, 365.6), (634, 364), (634, 365.6), (622, 367.2)], WB + 1.2, .3, .05, W_, s, .1)); q = band([(544, 369), (551, 368), (552, 379), (546, 380)], 10, WB + 1.6, K, s); p.append(q)
        p += [disc(560, 402, WB - 1, 4.0, 2.2, s, K, 32), disc(560, 402, WB - .2, 3.0, 2.2, s, A, 32)]
        for u, v in ((430, 402), (440, 418), (360, 402), (600, 405), (640, 392), (790, 350), (820, 340)): sr2(p, u, v, T, s, 1.7)
    # cheek beam behind the frame
    q = plate([(828, 330), (926, 317.6), (953, 322), (965, 330), (966, 341), (960, 346), (852, 354)], 12, 12, -1, B, 4.0); p += q; TC = tree(q[0]); [addp(p, lnC(TC, [(856, 344), (960, 334)], s, BL, .4, .1, 5)) for s in (1, -1)]
    # forward foregrip block: skeleton with a slot, arch foot, underside rail
    q = plate([(222, 401), (229, 398), (240, 460), (264, 457), (352, 444), (352, 476), (330, 486), (264, 502), (258, 500), (228, 481), (226, 440), (223, 430)], 13, 13, -1, B, 1.6, holes_=([(270, 469), (282, 463), (320, 456), (326, 458), (322, 466), (308, 471), (276, 476)],)); p += q; TL = tree(q[0])
    p += plate([(353, 449), (391, 444), (388, 474), (354, 477)], 15, 15, -1, B, 1.0); p += plate([(389, 452), (398, 446), (462, 432), (512, 449), (536, 445), (533, 470), (526, 476), (512, 477), (508, 482), (484, 484), (478, 478), (476, 468), (464, 459), (389, 471)], 13, 13, -1, B, 1.4); p += plate([(513, 455), (534, 452), (531, 473), (513, 474)], 13, 14, 6, G, .8)
    for s in (1, -1): addp(p, lnC(TL, [(226, 482), (262, 497), (330, 484)], s, BL, .3, .1, 4)); addp(p, lnC(TL, [(244, 463), (268, 460), (350, 449)], s, BD, .7, .1, 4))
    return J('Frame', [q for q in p if q])
def yc_(P, Y, m, a=-60, b=60): return yprism(tri(mx(P, Y)), a, b, m)
def build_grip():                                                                           # dark skeleton: trigger bow, thumbhole, raked grip with honeycomb pads
    B, BL, BD, G, D, K, H, A = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2']; p = []
    P = [(548, 420), (548, 444), (552, 462), (566, 484), (583, 498), (603, 501), (622, 497), (626, 482), (632, 475), (655, 471), (697, 537), (766, 529), (790, 520), (806, 460), (806, 396), (952, 374), (955, 345), (850, 340), (704, 366), (640, 400), (566, 415)]
    TG = [(582, 435), (619, 429.6), (650, 425), (652, 456), (640, 461), (600, 468), (588, 464), (582, 452)]; TH = [(699, 424), (702, 410), (710, 402), (748, 396), (754, 398), (757, 406), (756, 474), (738, 478), (732, 478), (702, 440)]
    q = plate(P, 6.2, 6.2, -1, D, 1.5, holes_=(TG, TH)); p += q; T = tree(q[0]); p += plate([(652, 424), (664, 420), (664, 468), (640, 473), (640, 462), (652, 457)], 6.2, 7.6, -1, D, 1.0)
    p += plate([(655, 474), (673, 471), (707, 529), (692, 538)], 6.2, 7.4, -1, BD, 2.2); q = plate([(684, 470), (692, 464), (702, 466), (736, 499), (757, 497), (759, 528), (724, 533), (718, 530)], 7, 8.6, -1, M['rub'], 1.6); p += q; TR = tree(q[0])
    p += plate([(738, 479), (757, 475), (768, 482), (764, 497), (740, 498), (730, 486)], 6.6, 7.6, -1, G, 1.4)
    p += plate([(689, 537), (766, 529), (770, 498), (780, 484), (796, 470), (812, 466), (812, 512), (794, 528), (787, 543), (700, 560), (694, 556)], 8.6, 8.6, -1, B, 2.0)
    for s in (1, -1):
        hexes(p, [(689, 471), (701, 468), (735, 501), (755, 499), (757, 526), (722, 531)], TR, s, BD, 2.4, 4.3, .12); p += [disc(726, 516, 8.4, 5.2, .8, s, BD, 40), disc(726, 516, 8.9, 4.4, .8, s, M['rub'], 40)]
        hexes(p, [(660, 477), (671, 475), (703, 528), (693, 534)], tree(p[2]) if 0 else TR, s, BD, 2.4, 4.3, .12) if 0 else None
        addp(p, lnC(T, [(560, 440), (565, 462), (580, 484), (600, 490)], s, G, .5, .12, 4)); q = band([(790, 378), (928, 356), (934, 358), (934, 366), (928, 370), (792, 390)], 4, 6.5, H, s); p.append(q)
        for u, v in ((600, 494), (690, 398), (770, 400), (760, 440), (676, 440)): sr2(p, u, v, T, s, 1.7)
    return J('Grip', [q for q in p if q])
def build_stock():                                                                          # flat shoulder shell with pressed ribs over the magazine
    B, BL, BD, G, D, K, H, A, W_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd']; p = []; Y = 14
    P = [(786, 400), (790, 393), (800, 389), (959, 366), (958, 384), (954, 402), (926, 436), (912, 446), (884, 462), (878, 474), (812, 530), (812, 466), (796, 464), (796, 402)]
    P = [(786, 400), (790, 393), (800, 389), (959, 366), (958, 384), (954, 402), (926, 436), (884, 462), (878, 474), (812, 530), (794, 540), (776, 536), (778, 494), (790, 484), (788, 440)]
    q = plate(P, Y, Y, -1, B, 2.4); o = q[0]; p.append(o); T = tree(o)
    p += plate([(800, 391), (957, 368), (956, 379), (806, 401)], Y, Y + 1.6, 6, B, 1.4); p += plate([(950, 396), (944, 416), (922, 438), (878, 464), (886, 450), (936, 408)], Y, Y + 1.4, 6, D, .8)
    for (a, b), (c, d) in (((797, 406), (854, 420)), ((797, 437), (854, 450))):
        L = [(a, b), (a + 6, b - 4), (c, b - 9), (c, d), (a, d + 9)]; p += plate(L, Y, Y + 1.8, 6, B, 1.2); I_ = [(a + 9, b + 3), (c - 7, b - 5), (c - 7, d - 5), (a + 9, d + 3)]
        for s in (1, -1): q = band(I_, 8, Y + 1.85, B, s); p.append(q); [p.append(beam(tuple((lambda v: (v[0], s * (Y + 1.9), v[2]))(V3(*x, Y + 1.9))), tuple((lambda v: (v[0], s * (Y + 1.9), v[2]))(V3(*y, Y + 1.9))), 1.3, 1.5, BL, up=(0, s, 0))) for x, y in zip(I_, I_[1:] + I_[:1])]
    for s in (1, -1):
        for L in ([(812, 500), (880, 456), (954, 402)], [(794, 414), (793, 466), (810, 463), (810, 502), (796, 530)]): addp(p, lnC(T, L, s, BL if L[0][0] > 800 else K, .5 if L[0][0] > 800 else .9, .14, 5))
        p.append(txs('PN-88', (861, 410), (884, 407), Y, s, W_, 11, 1)); p.append(pl([(886, 399), (895, 397.6), (895, 399.4), (886, 400.8)], Y, .25, .05, W_, s, .1)); p.append(pl([(886, 403), (895, 401.6), (895, 403.4), (886, 404.8)], Y, .25, .05, W_, s, .1))
        for u, v in ((800, 480), (784, 510), (930, 384), (870, 440), (800, 520)): sr2(p, u, v, T, s, 1.7)
    return J('Stock', [q for q in p if q])
def build_trigger():
    D, A = M['gud'], M['stl2']; p = plate([(622, 426), (640, 423), (641, 436), (636, 446), (637, 458), (640, 463), (626, 464), (623, 452), (625, 440)], 3.6, 3.6, -1, D, 1.2); T = tree(p[0])
    for s in (1, -1): addp(p, lnC(T, [(627, 434), (629, 446), (630, 459)], s, A, .4, .1, 4))
    return J('Trigger', [q for q in p if q])

def ploft(ST, m, b=1.0):                                                                    # faceted body lofted along the bore; ST = [(x, half outline [(y, z)] bottom to top)], mirrored
    V, F = [], []; n = 2 * len(ST[0][1])
    for x, H_ in ST: V += [tuple(at3(x, y, z)) for y, z in H_] + [tuple(at3(x, -y, z)) for y, z in H_[::-1]]
    for k in range(len(ST) - 1): F += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    F += [tuple(range(n)), tuple((len(ST) - 1) * n + i for i in range(n))[::-1]]; o = mat(_mesh('pl', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return bevel(o, b, 1, 14) if b else o
def build_cage():                                                                           # open octagonal cage on four corner rails, front ring, blue liner showing through
    B, BL, BD, G, D, K, H, A, C_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['cag']; p = []
    OU = [(31, 38), (37, 35.6), (47, 13.4), (47, -17), (37, -35.6), (31, -38)]; IN = [(30, 33), (33.6, 31.6), (42, 12.4), (42, -16), (33.6, -31.6), (30, -33)]
    ARC = [(30, 62), (-49, 40), (-55, 34), (-71, 23), (-81.5, 6.6), (-82, -12), (-72, -22.5), (-51, -34), (-46, -40), (30, -62)]
    W = {46: [[(305, 314), (318, 297), (350, 293), (377, 321), (374, 325), (327, 330)], [(369, 293), (410, 288), (430, 310), (427, 320), (397, 323)], [(428, 308), (437, 307), (449, 315), (447, 318), (424, 320.4)], [(425, 287), (453, 283), (441, 301)], [(455, 308), (470, 282), (493, 279), (493, 314), (470, 315)], [(246, 283), (250, 279), (258, 278), (264, 286), (266, 310), (262, 342), (258, 350), (250, 350), (247, 335)]],
         41: [[(305, 254), (340, 251), (327, 269), (305, 257)], [(358, 249), (379, 248), (379, 253), (365, 270), (344, 272), (342, 269)], [(399, 246), (421, 244), (421, 248), (408, 265), (389, 267), (385, 264)], [(440, 243), (478, 240), (480, 245), (461, 265), (421, 270)], [(220, 258), (278, 253), (263, 276), (242, 275)], [(277, 253), (313, 274), (309, 285), (261, 276)]],
         41.5: [[(305, 366), (327, 352), (343, 361)], [(344, 349), (367, 346), (383, 356), (381, 358), (363, 361)], [(387, 344), (410, 342), (424, 351), (422, 354), (402, 356)], [(415, 332), (461, 331), (481, 343), (478, 347), (443, 351)], [(222, 375), (240, 360), (263, 361), (286, 369)], [(261, 361), (290, 347), (317, 342), (319, 347), (285, 369)]]}
    for s in (1, -1):
        o = xprism([(s * y, z) for y, z in OU + IN[::-1]], -36, -251, C_); o = cut(o, yprism(ARC, s * 20 - 30, s * 20 + 60 if s > 0 else 10, C_) if s > 0 else yprism(ARC, -80, -5, C_))
        for Y, L in W.items():
            for Q in L: o = cut(o, yprism(tri(mx(Q, Y)), 20 if s > 0 else -70, 70 if s > 0 else -20, C_))
        p.append(bevel(tidy(o), 1.1, 1, 28))
        TG = tree(p[-1])
        for L in ([(237, 304), (246, 303)], [(268, 302), (298, 299), (300, 292), (314, 278)], [(268, 333), (299, 330), (318, 344)], [(299, 299), (299, 330)], [(315, 286), (497, 272)], [(322, 341), (497, 323)]): addp(p, lnC(TG, L, s, M['cgl'], .7, .16, 6))
        for L in ([(301, 301), (301, 329)], [(410, 278), (440, 243)], [(410, 331), (440, 352)]): addp(p, lnC(TG, L, s, K, .8, .12, 6))
        for zt in (1, -1):                                                                  # corner rails: chamfered in the middle, full height at both ends
            f = lambda P: [(s * y, zt * z) for y, z in P]
            p.append(bevel(xprism(f([(25, 35), (36, 35), (36, 40.6), (30, 45.4), (25, 45.4)]), 6, -252, G), .7, 1, 28)); p.append(bevel(xprism(f([(26, 36), (36.4, 36), (36.4, 43.6), (34.6, 45.6), (26, 45.6)]), 8.2, -27, G), 1.0, 1, 28)); p.append(bevel(xprism(f([(26, 36), (36.4, 36), (36.4, 44.6), (35.2, 45.8), (26, 45.8)]), -185, -252.6, G), 1.0, 1, 28))
            p.append(bevel(xprism(f([(22, 43), (33, 43), (31, 47.6), (24, 47.6)]), 2, -18, G), .8, 1, 28)); p.append(xprism(f([(27, 33), (35, 33), (35, 36), (27, 36)]), 4, -250, D))
        for u, v in ((416, 229.5), (482, 226), (421, 367), (485, 359.6)): bolt(u, v, 36.4, 2.6, s, p)
    # front ring with a milled groove each side
    p.append(lx(0, 0, [(5, 43.2), (5, 46), (4.2, 46.8), (-21, 46.8), (-22, 46), (-22, 43.2)], G, 128)); p.append(lx(0, 0, [(6.4, 42.6), (6.4, 45.2), (5, 46), (-1, 46), (-1, 42.6)], C_, 128)); o = p.pop(-2)
    for s in (1, -1):
        o = cut(o, seg_([(-3.6, 45.2, 50), (-12, 45.2, 50)], *((-36, 24) if s > 0 else (156, 216)), D, 18, 0)); L = [(x, a) for x, a in ((-3.6, 24), (-12, 24), (-12, -36), (-3.6, -36), (-3.6, 24))]
        for (xa, a), (xb, b) in zip(L, L[1:]): P = [(xa + (xb - xa) * t / 14, s * 46.9 * math.cos(math.radians(a + (b - a) * t / 14)), 46.9 * math.sin(math.radians(a + (b - a) * t / 14))) for t in range(15)]; p.append(one(P, .45, BL, 5))
    p.append(o)
    # blue liner: waved mouth sleeve, dark core, flared rear sleeve
    n = 144; k_ = 14; V = []; wav = lambda th: -61 - 19 * math.exp(-(min(abs(((th + 90) % 180) - 90), 90) / 26) ** 2)
    for R_, rev in ((38.6, 0), (36.2, 1)):
        for k in range(k_ + 1):
            for i in range(n): th = i * 360 / n; xr = wav(th); t = (k_ - k if rev else k) / k_; x = -112 + (xr + 112) * t; a = math.radians(th); V.append(tuple(at3(x, R_ * math.cos(a), R_ * math.sin(a))))
    r_ = 2 * (k_ + 1); F = [(k * n + i, k * n + (i + 1) % n, ((k + 1) % r_) * n + (i + 1) % n, ((k + 1) % r_) * n + i) for k in range(r_) for i in range(n)]; o = mat(_mesh('ln', V, F, B), B); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free()
    o.data.materials.append(M['drk']); 
    for f_ in o.data.polygons: f_.material_index = 1 if f_.index >= (k_ + 1) * n else 0
    for s in (1, -1): o = cut(o, yprism([(x, z) for x, z in mx([(189, 283), (194, 280), (203, 286), (207, 320), (199, 321), (191, 314)], -37)], 20 if s > 0 else -60, 60 if s > 0 else -20, K))
    p.append(o); p.append(lx(0, 0, [(-104, 0), (-104, 30), (-160, 30), (-262, 33), (-262, 0)], H, 72))
    p += both_([(-82, 38.4, 39.2), (-113, 38.4, 39.2)], -34, 40, K, 16, 0)
    for x in (-120, -132): p.append(lx(0, 0, [(x, 30), (x, 35.6), (x - 1, 36.4), (x - 5, 36.4), (x - 6, 35.6), (x - 6, 30)], D, 72))
    p.append(lx(0, 0, [(-144, 30), (-144, 34.6), (-164, 39.6), (-186, 40.6), (-186, 30)], B, 96)); p.append(lx(0, 0, [(-185.6, 30), (-185.6, 39.4), (-189, 39.4), (-189, 30)], K, 96)); p.append(lx(0, 0, [(-188.6, 30), (-188.6, 40.8), (-262, 41.2), (-262, 30)], B, 96))
    p.append(xprism([(-28, 38), (28, 38), (24, 44.6), (-24, 44.6)], -184, -254, D)); p.append(xprism([(-26, -44), (26, -44), (30, -36), (-30, -36)], -90, -254, D))
    return J('Cage', [q for q in p if q])
def build_optic():                                                                          # big armoured optic: elongated octagon hood, stepped cover plate, sloped tail
    B, BL, BD, G, D, K, H, A, W_, C = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd'], M['cya']; p = []
    HF = [(34.6, 51.4), (45, 62.6), (45, 98.6), (28, 124.6)]; sc = lambda P, k, cz=88: [(y * k, cz + (z - cz) * k) for y, z in P]; in_ = lambda P, d: [(y - d, z + (d if z < 88 else -d) * (.9 if abs(z - 88) > 25 else .35)) for y, z in P]
    hd = ploft([(-195, HF), (-196.6, [(35.4, 50.4), (46, 62), (46, 99), (28.6, 125.8)]), (-206, [(37, 48.8), (47.8, 61), (47.8, 98.6), (27, 129.6)]), (-222, [(37, 48.8), (47.8, 58), (47.8, 95), (24.6, 131.4)]), (-243, [(37, 48.8), (47.6, 57), (47.6, 92.6), (24, 131.6)])], B, 1.0)
    hd = cut(hd, ploft([(-180, in_(HF, 5.2)), (-226, in_(HF, 8.4))], K, 0)); p.append(hd); p.append(ploft([(-224.5, in_(HF, 5)), (-228, in_(HF, 5))], H, 0)); p.append(ploft([(-194.2, in_(HF, .2)), (-196.4, HF)], G, 0) if 0 else None)
    # bezel lips
    for d, x, m, w in ((1.6, -195.0, G, 1.5), (6.2, -202, D, 1.2)):
        Q = in_(HF, d); L = [(x, y, z) for y, z in Q] + [(x, -y, z) for y, z in Q[::-1]]
        for a, b in zip(L, L[1:] + L[:1]): p.append(one([a, b], w, m, 8))
    # faceted crystal lens
    c = (-203, 0, 88); fr = [(17, 66), (25, 78), (25, 100), (15, 114)]; bk = in_(HF, 7.4)
    GPN.append(ploft([(-203, fr), (-213, bk), (-214, bk)], M['lens'], 0)); xg = -202.6
    circ = lambda x, zc_, r, w, n=40: [GLW.append(one([(x, r * math.cos(i * 2 * math.pi / n), zc_ + r * math.sin(i * 2 * math.pi / n)), (x, r * math.cos((i + 1) * 2 * math.pi / n), zc_ + r * math.sin((i + 1) * 2 * math.pi / n))], w, C, 5)) for i in range(n)]
    circ(xg, 88, 9.4, .26)
    for a, b in (((-20, 88), (20, 88)), ((0, 70), (0, 108)), ((-6, 72), (6, 72)), ((-6, 107), (6, 107))): GLW.append(one([(xg, *a), (xg, *b)], .24, C, 5))
    OPX['x'] = xg; OPX['c'] = (0, 88); print('OPTIC', xg, 88)
    # main shell and sloped tail
    sh = ploft([(-242, [(37, 49.6), (46, 56.4), (46, 92), (25, 122), (15, 125)]), (-386, [(37, 49.6), (46, 56), (46, 90.6), (26, 118.6), (16, 121.6)]), (-400, [(37, 49.6), (46, 56), (46, 90.2), (27, 117), (17, 120)]), (-422, [(37, 49.6), (46, 56), (46, 87.4), (29, 106.6), (18, 109.6)]), (-474, [(37, 49.6), (45.4, 56), (45.4, 66.4), (32, 87), (20, 91)]), (-498, [(36, 50), (43, 55), (43, 61), (33, 75), (21, 79)]), (-511, [(34, 51), (39, 55), (39, 57.6), (32, 66), (21, 70)])], B, 1.3); p.append(sh); T = tree(sh)
    cv = ploft([(-243.4, [(40, 90), (48.6, 92.4), (48.6, 93), (25, 131.8), (15, 134)]), (-353, [(40, 89.4), (48.6, 91), (48.6, 91.8), (25, 130.8), (15, 133.6)]), (-364, [(40, 89.4), (46.4, 91), (46.4, 91.4), (25, 124), (16, 126)])], B, 1.1)
    TH = tree(hd); KP0 = [(481, 125), (533, 123), (546, 109.5), (607, 106.6), (633, 76)]; KP = tri(mx([(474, 124), (533, 122), (545, 108.5), (606, 105.6), (632, 74), (660, 74), (660, 200), (474, 200)], 38)); cv = cut(cv, yprism(KP, -80, 80, B)); p.append(cv); TC = tree(cv)
    for s in (1, -1):
        for a, b in zip(KP0, KP0[1:]): addp(p, lnC(T, [a, b], s, K, 1.6, .2, 6)); addp(p, lnC(TC, [(a[0] + 1.6, a[1] - 3.4), (b[0] + 1.6, b[1] - 3.4)], s, BL, .5, .14, 6))
        for L in ([(430, 129), (441, 142), (441, 190), (453, 204), (469, 206)],): addp(p, lnC(TH, L, s, K, 1.3, .18, 4))
        for L in ([(424, 84), (436, 124), (459, 134), (460, 190), (469, 196)], [(440, 70), (424, 84)]): addp(p, lnC(TH, L, s, BL, .6, .14, 5))
    for s in (1, -1):
        # side pod with two chevron grooves and a label
        q = band([(556, 146), (560, 143), (698, 137.6), (714, 148), (714, 183), (706, 188), (560, 196), (556, 191)], 40, 53, B, s); p.append(bevel(q, 2.6, 1, 28)); TP = tree(p[-1])
        for L in ([(594, 153), (625, 183)], [(683, 148), (657, 181)]): addp(p, lnC(TP, L, s, BD, 2.6, .3, 6)); addp(p, lnC(TP, [(a + 2.4, b - 1.4) for a, b in L], s, BL, .6, .34, 6))
        p.append(pl([(684, 173), (703, 171.6), (703, 176.6), (684, 178)], 53, .3, .05, W_, s, .2)); p.append(txs('PN-88', (686, 176.6), (701, 175.4), 53.35, s, K, 3.2, 1))
        p.append(txs('NUKABOOM', (720, 166), (742, 164.6), 46, s, W_, 3.2, 1)); p.append(txs('HANDLE WARM', (720, 170.8), (745, 169.2), 46, s, W_, 2.6, 1)); p.append(txs('SIDE UP LOT 4', (720, 175.4), (744, 173.8), 46, s, W_, 2.6, 1))
        # clamp strap and big screw
        q = band([(475, 160), (479, 154), (488, 153), (492, 159), (492, 198), (488, 212), (486, 217), (473, 218), (470, 214), (475, 200)], 44, 49.6, D, s); p.append(bevel(q, .9, 1, 28)); p += [disc(483.4, 163, 49.7, 3.6, .8, s, K, 32), disc(483.4, 163, 51.0, 3.0, 1.6, s, A, 32), disc(483.4, 163, 51.2, 1.4, .6, s, K, 6)]
        for L in ([(482, 133), (482, 145), (489, 146), (498, 156), (498, 196)], [(509, 143), (534, 141.6)]): addp(p, lnC(T, L, s, K, 1.0, .16, 3))
        for L in ([(522, 153), (509, 169), (521, 186), (533, 167), (522, 153)], [(509, 169), (533, 167)], [(518, 168), (521, 185), (525, 168)]):
            for a, b in zip(L, L[1:]): addp(p, lnC(T, [a, b], s, W_, .7, .16, 4))
        sr2(p, 485, 116, TC, s, 1.8); addp(p, lnC(T, [(742, 131), (822, 166)], s, BL, .5, .14, 6)); addp(p, lnC(T, [(500, 193), (552, 190)], s, BL, .5, .14, 6)); addp(p, lnC(T, [(720, 179), (822, 173)], s, BL, .5, .14, 6))
        p.append(xprism([(s * 41, 51), (s * 46, 51), (s * 46, 53.4), (s * 41, 53.4)], -412, -508, K)); P2 = [(706, 201), (711, 199), (720, 190), (793, 186.6)]; P3 = [(708, 204), (713, 202), (722, 194.6), (793, 190.6)]
        for L in (P2, P3): p.append(one([(x, s * y, z) for x, y, z in smooth_([V3(u, v, 43.6) for u, v in L], 4)], 1.1, A, 8))
        q = V3(813, 184, 44); p.append(beam((q[0], s * 43.6, q[2] + 4), (q[0], s * 43.6, q[2] - 4), 5, 3.6, D, up=(0, s, 0)))
    # mounting base
    p.append(bevel(xprism([(-40, 38), (40, 38), (43.6, 42), (43.6, 47), (40, 50.4), (-40, 50.4), (-43.6, 47), (-43.6, 42)], -262, -522, B), 1.0, 1, 28)); p.append(bevel(xprism([(-30, 40), (30, 40), (33, 44), (33, 50), (-33, 50), (-33, 44)], -196, -264, BD), 1.0, 1, 28)); p.append(xprism([(-36, 47), (36, 47), (36, 52), (-36, 52)], -205, -515, K))
    # ridge fins on the tail
    for xa, za, xb, zb, w in ((-404, 114, -424, 105, 9), (-432, 102, -466, 90, 12)): p.append(bevel(xprism([(-w, 0), (w, 0), (w - 2, 3.6), (-w + 2, 3.6)], 0, -math.hypot(xb - xa, zb - za), D), .6, 1, 28)); o = p[-1]; a_ = math.atan2(za - zb, xa - xb); vv = [o.matrix_world @ v.co for v in o.data.vertices]; O0 = at3(0, 0, 0); ex = (at3(1, 0, 0) - O0); ez = (at3(0, 0, 1) - O0); ey = at3(0, 1, 0) - O0; iv = o.matrix_world.inverted(); L2 = ex.length_squared; \
        [setattr(v, 'co', iv @ at3(xa + ((w_ - O0).dot(ex) / L2) * math.cos(a_) - ((w_ - O0).dot(ez) / L2) * math.sin(a_), (w_ - O0).dot(ey) / L2, za + ((w_ - O0).dot(ex) / L2) * math.sin(a_) + ((w_ - O0).dot(ez) / L2) * math.cos(a_))) for v, w_ in zip(o.data.vertices, vv)]
    return J('Optic', [q for q in p if q])
def build_foregrip():                                                                       # raked foregrip: painted skeleton with six rubber cushions and a hinged foot
    B, BL, BD, G, D, K, A, RB = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['stl2'], M['rb2']; p = []
    P = [(303, 482), (400, 466), (410, 470), (412, 512), (400, 522), (372, 529), (341, 548), (342, 560), (361, 584), (356, 594), (316, 587), (304, 610), (320, 634), (320, 642), (309, 648), (283, 643), (271, 666), (286, 698), (288, 710), (280, 722), (262, 716), (258, 684), (250, 678), (231.0, 695), (203.0, 677), (213.0, 660), (216, 669), (246, 665), (260, 645), (270, 646), (281, 625), (301, 590), (330, 536), (313, 505), (287, 500)]
    core = [(290.0, 493), (396, 480), (400, 521), (374, 540), (364, 560), (360, 584), (346, 594), (331, 610), (320, 632), (308, 650), (289, 678), (284, 696), (276, 716), (229.0, 692), (217.0, 660), (241.0, 618), (241.0, 611), (252.0, 600), (267.0, 572), (275.0, 556), (277.0, 546), (288.0, 540), (296.0, 525), (299.0, 508)]
    q = plate(core, 11.4, 11.4, -1, RB, 0); bevel(q[0], 6.5, 4, 40); p += q; q = plate(P, 13.6, 13.6, -1, B, 3.4); p += q; T = tree(q[0]); p += plate([(288.0, 497), (303, 481), (400, 465), (411, 469), (412, 500), (404, 506), (330, 510)], 15.4, 15.4, -1, B, 2.2); TT = tree(p[-1])
    for L, y in (([(292.0, 497), (288, 501), (311, 505), (328, 535), (318, 552), (296.0, 543), (289.0, 538), (298.0, 524), (299.0, 510)], 14.2), ([(280.0, 558), (288, 566), (293, 582), (277, 612), (244, 609), (251.0, 600), (266.0, 574)], 14.2), ([(241.0, 617), (246, 625), (258, 645), (246, 662), (216, 667), (216.0, 659)], 14.2), ([(398, 523), (374, 527), (341, 548), (342, 560), (361, 581), (364, 562), (373, 544)], 14.2), ([(316, 588), (346, 594), (333, 608), (321, 631), (306, 611)], 14.2), ([(283, 645), (309, 650), (290, 678), (285, 697), (273, 667)], 14.2)): q = plate(L, y, y, -1, RB, 0); bevel(q[0], 3.2, 3, 40); p += q
    for i, (a, b) in enumerate((((264, 581), (283, 589)), ((259, 590), (279, 599)))): q = tree(p[-5]); [addp(p, lnC(q, [a, b], s, K, 2.4, .3, 4)) for s in (1, -1)]
    for L in ([(334, 494), (393, 484), (394, 510), (372, 513), (340, 529)],):
        for s in (1, -1):
            for a, b in zip(L, L[1:] + L[:1]): addp(p, lnC(TT if max(a[1], b[1]) < 512 else T, [a, b], s, BD, 1.8, .24, 5)); addp(p, lnC(TT if max(a[1], b[1]) < 512 else T, [(a[0] + 1.4, a[1] + 1.6), (b[0] + 1.4, b[1] + 1.6)], s, BL, .5, .28, 5))
    p += plate([(204.0, 681), (229.0, 696), (274, 721), (268, 730), (228.0, 709), (199.0, 688)], 14.4, 14.4, -1, D, 1.4); p += plate([(226, 696), (250, 680), (257, 684), (259, 712)], 14.0, 14.4, 8, D, .8)
    for s in (1, -1): p.append(pl([(228, 699), (256, 709), (254, 714), (228, 703)], 14.5, .5, .1, G, s, .2)); [addp(p, lnC(tree(p[0]), L_, s, K, 1.6, .2, 5)) for L_ in ([(286, 551), (300, 555), (317, 555)], [(248, 615), (262, 617), (280, 614)])]; [sr2(p, u, v, T, s, 1.7) for u, v in ((330, 575), (292, 628), (268, 690))]
    p.append(bevel(xprism([(-10, -106), (10, -106), (11, -92), (-11, -92)], -134, -193, D), 1, 1, 28))
    return J('Foregrip', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('pnx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#5b6772', '#505b66', {'metal': 0.3, 'rough': 0.46, 'wear': '#b4c0cc', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bll', '#87919b', '#79838d', {'metal': 0.35, 'rough': 0.45, 'wear': '#c2cede', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#94705f', '#806052', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100700 + i, **k)
    energy('cya', '#8ff0ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('pnx_frs_gls', '#7fe6e6', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Cage', build_cage), ('Housing', build_housing), ('Bay', build_bay), ('Tube', build_tube), ('Optic', build_optic), ('Frame', build_frame), ('Foregrip', build_foregrip), ('Grip', build_grip), ('Stock', build_stock), ('Trigger', build_trigger)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 700, 505, 0); pr('TRIG', 632, 446, 0); pr('FORE', 270, 610, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'NUKABOOM', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(634, 420, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
