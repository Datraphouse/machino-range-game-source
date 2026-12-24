# DUCK HUNTA rope-lashed rifle (game id dkh, build id dkx). Traced through its solved photo camera on Legendary Grade/Duck Hunta, sides and back from its turnaround sheet. Maker words and caps are our own.
# Moving: Trigger, Bolt, Mag.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'dkx_vp.py'\""))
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
_nrm00 = normals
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
def blotch(n, col, sc=28, lo=.50, hi=.64, sx=1.0, det=8, sz=1.0):                                     # rust or grime bloom mixed over the worn base colour
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, 1, sz); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = sc; no.inputs['Detail'].default_value = det; no.inputs['Roughness'].default_value = .62
    nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = lo; mr.inputs['From Max'].default_value = hi; nt.links.new(no.outputs[0], mr.inputs['Value']); bc = pb_.inputs['Base Color']; c = [((int(col[i:i + 2], 16)) / 255) ** 2.2 for i in (1, 3, 5)]
    a = N('ShaderNodeVectorMath'); a.operation = 'SUBTRACT'; a.inputs[0].default_value = c; s_ = N('ShaderNodeVectorMath'); s_.operation = 'SCALE'; ad = N('ShaderNodeVectorMath'); ad.operation = 'ADD'
    if bc.links: src = bc.links[0].from_socket; nt.links.new(src, a.inputs[1]); nt.links.new(src, ad.inputs[0])
    else: a.inputs[1].default_value = ad.inputs[0].default_value = tuple(bc.default_value)[:3]
    nt.links.new(a.outputs[0], s_.inputs[0]); nt.links.new(mr.outputs[0], s_.inputs['Scale']); nt.links.new(s_.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], bc); BAKE[m.name]['color'] = ad.outputs[0]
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
GTB = []; DC = 0                                                                          # drum glass; drum axis height
def hit_(T, u, v): A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); r = T.ray_cast(A_, (B_ - A_).normalized()); return r[0] if r[0] else Vector(V3(u, v, 27))
def slotf(T, L, n, d0=7, d1=9, m=None):                                                       # opening traced on a sloped facet, cut square to that facet on both flanks
    P = [hit_(T, u, v) for u, v in L]; n = Vector(n).normalized(); m = m or M['amk']
    return [hull3([(q.x + n.x * a, s * (q.y + n.y * a), q.z + n.z * a) for q in P for a in (d0, -d1)], m) for s in (1, -1)]
UP, DN, SD = (0, .707, .707), (0, .707, -.707), (0, 1, 0)
el = lambda u, v, a, b, t=0, n=12: [(u + a * math.cos(q) * math.cos(t) - b * math.sin(q) * math.sin(t), v + a * math.cos(q) * math.sin(t) + b * math.sin(q) * math.cos(t)) for q in [2 * math.pi * i / n for i in range(n)]]
def glo(T, L, n, d, m=None, dst=None): (GLW if dst is None else dst).extend(slotf(T, L, n, -d, d + 1.4, m or M['cya']))     # lit strip sunk d below a facet
def seam(p, T, L, w=.6): ln(p, T, L, M['amk'], w, .10, 6); ln(p, T, [(u + .5, v + 1.3) for u, v in L], M['ams'], .26, .10, 6)
rnd_ = random.Random(77)
A3_ = [np.array(at3(*q)) for q in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
def tubes(PS, r, m, n=6):                                                                     # many round tubes in one mesh: twist-free frames, one ring per path point
    V, F, b0 = [], [], 0; ca = np.array([[math.cos(2 * math.pi * j / n), math.sin(2 * math.pi * j / n)] for j in range(n)])
    for P in PS:
        P = np.array([[float(c) for c in q[:3]] for q in P]); k = np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1e-6]; P = P[k]; L = len(P)
        if L < 2: continue
        T = np.empty_like(P); T[1:-1] = P[2:] - P[:-2]; T[0] = P[1] - P[0]; T[-1] = P[-1] - P[-2]; T /= np.linalg.norm(T, axis=1)[:, None] + 1e-12; a = np.array([0, 1., 0]) if abs(T[0][1]) < .9 else np.array([1., 0, 0])
        for i in range(L): a = a - T[i] * (a @ T[i]); a /= np.linalg.norm(a) + 1e-12; b = np.cross(T[i], a); V.append(P[i] + float(r) * (ca[:, :1] * a + ca[:, 1:] * b))
        F += [(b0 + i * n + j, b0 + i * n + (j + 1) % n, b0 + (i + 1) * n + (j + 1) % n, b0 + (i + 1) * n + j) for i in range(L - 1) for j in range(n)] + [tuple(b0 + j for j in range(n))[::-1], tuple(b0 + (L - 1) * n + j for j in range(n))]; b0 += L * n
    V = np.vstack(V); W = A3_[0] + V[:, :1] * (A3_[1] - A3_[0]) + V[:, 1:2] * (A3_[2] - A3_[0]) + V[:, 2:] * (A3_[3] - A3_[0]); return fix_(mat(_mesh('tb', [tuple(map(float, q)) for q in W], F, m), m))
def tb(P, r, m, n=6): return tubes([P if len(P) > 6 else cr3(P, 3)], r, m, n)
_n1 = normals
def normals(o, *a, **k): return _nq(o, 85 if o.name[:4] in ('Rope', 'Wire') else 50 if o.name[:4] in ('Coil', 'Tags', 'Caps') else 32)
def _nq(o, a_): return (_nrm00(o, a_))
def dens3(P, st, closed=False):
    P = [np.array(q, float) for q in P]; P = P + [P[0]] if closed else P; o = []
    for a, b in zip(P, P[1:]): k = max(1, int(round(np.linalg.norm(b - a) / st))); o += [a + (b - a) * i / k for i in range(k)]
    return o + [P[-1]]
def cr3(P, n=5, closed=False):                                                                # smooth 3d curve through points
    P = [np.array(q, float) for q in P]; Q = [P[-1]] + P + [P[0], P[1]] if closed else [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for k in range(n): t = k / n; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [Q[-2]]
def rope(P, R, ms=None, pitch=None, st=4.0, ns=3, nn=5, fz=0):                                    # laid rope: strands wound round one curve, loose fibres
    pitch = pitch or R * 7.0; P = dens3(P, st); ms = ms or [M['zrp'], M['zr2'], M['zrp']]; T = [P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)] for i in range(len(P))]; T = [t / (np.linalg.norm(t) + 1e-9) for t in T]
    N = np.cross(T[0], [.31, .2, .93]); N /= np.linalg.norm(N); L = 0; F = []
    for i, t in enumerate(T):
        N = N - t * (N @ t); N /= np.linalg.norm(N) + 1e-9; L += np.linalg.norm(P[i] - P[i - 1]) if i else 0; F.append((N.copy(), np.cross(t, N), L))
    SP = [[P[i] + R * .52 * (n_ * math.cos(2 * math.pi * k / ns + 2 * math.pi * l / pitch) + b_ * math.sin(2 * math.pi * k / ns + 2 * math.pi * l / pitch)) for i, (n_, b_, l) in enumerate(F)] for k in range(ns)]
    o = [tubes(SP[::2], R * .56, ms[0], nn), tubes(SP[1::2], R * .56, ms[1], nn)]; H_ = []
    for _ in range(fz): i = rnd_.randrange(2, len(P) - 2); a = rnd_.random() * 6.28; d = F[i][0] * math.cos(a) + F[i][1] * math.sin(a); q = P[i] + d * R * .8; H_.append([q, q + d * 2.4 + T[i] * 3, q + d * 3.6 + T[i] * (5 + 3 * rnd_.random())])
    if H_: o.append(tubes(H_, .16, ms[0], 3))
    return o
def knot(u, v, Y, a, R=3.0, s=1, tw=0):                                                       # gathered knot: three interlocked turns
    c = V3(u, v, Y); o = []
    for k, (f, e) in enumerate(((.5, .55), (1.7, .5), (2.7, .62))):
        f += tw; Q = [(c[0] + a * (math.cos(t) * math.cos(f) - e * math.sin(t) * math.sin(f)), s * (Y + 2.2 * k + 3.2 * math.sin(2 * t + f)), c[2] + a * (math.cos(t) * math.sin(f) + e * math.sin(t) * math.cos(f))) for t in [2 * math.pi * i / 14 for i in range(15)]]; o += rope(Q, R, pitch=17, st=2.5, fz=2)
    return o
def px3(L, Y, s=1): return [(lambda c: (c[0], s * c[1], c[2]))(V3(q[0], q[1], q[2] if len(q) > 2 else Y)) for q in L]
def rivs(p, L, Y, r=1.9, m=None, mi=None, S=(1, -1)):                                          # domed rivets with a dished head
    for u, v in L:
        c = V3(u, v, Y)
        for s in S: p.append(axl((c[0], s * Y, c[2]), (0, s, 0), [(-1.4, 0), (-1.4, r * 1.12), (.3, r * 1.12), (.9, r * .86), (1.1, r * .55), (.7, r * .34), (.7, 0)], m or M['ams'], 10))
def row(a, b, n): return [(a[0] + (b[0] - a[0]) * i / (n - 1), a[1] + (b[1] - a[1]) * i / (n - 1)) for i in range(n)]
def rx(y0, z0, y1, z1, r, n=4):                                                               # rounded rectangle in the cross plane
    return [(cy + r * math.cos(math.radians(q0 + 90 * i / n)), cz + r * math.sin(math.radians(q0 + 90 * i / n))) for cy, cz, q0 in ((y1 - r, z1 - r, 0), (y0 + r, z1 - r, 90), (y0 + r, z0 + r, 180), (y1 - r, z0 + r, 270)) for i in range(n + 1)]
def xring(O_, I_, x0, x1, m, b=.8): return bevel(tidy(cut(xprism(O_, min(x0, x1), max(x0, x1), m), xprism(I_, min(x0, x1) - 3, max(x0, x1) + 3, m))), b, 1, 24)
def zp_(P, z0, z1, m): V = [tuple(at3(a, b, z)) for z in (z0, z1) for a, b in P]; n = len(P); return fix_(mat(_mesh('zp', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m), m))
_nv = lambda v: np.array(v, float) / (np.linalg.norm(v) + 1e-12)
def rp(u, v, c, n): a, b_ = np.array(V3(u, v, 0), float), np.array(V3(u, v, 50), float); n = np.array(n, float); return a + (b_ - a) * (((np.array(c, float) - a) @ n) / ((b_ - a) @ n))      # photo point on any plane
def mesh3(V, F, m, b=0, k=24): o = fix_(mat(_mesh('pl', [tuple(at3(*map(float, q))) for q in V], F, m), m)); return bevel(o, b, 1, k) if b else o
def pl(P, c, n, h0, h1, m, b=.7, S=(1, -1)):                                                    # plate traced in photo px on a plane, h0..h1 along its normal
    n = _nv(n); A = [rp(u, v, np.array(c, float) + n * h1, n) for u, v in P]; o = []; k = len(A)
    for s in S: f = np.array([1, s, 1]); o.append(mesh3([(a - n * (h1 - h0)) * f for a in A] + [a * f for a in A], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m, b))
    return o
def lumps(L, r, m, sd=5, sq=(1, 1, 1), nu=7, nv=4):                                                         # welded bead: many uneven droplets in one mesh
    g = random.Random(sd); V, F, b0 = [], [], 0
    for q in L:
        R_ = r * (.55 + .8 * g.random()); a0 = g.random() * 6
        for j in range(nv + 1):
            for i in range(nu): t = math.pi * j / nv; f = a0 + 2 * math.pi * i / nu; V.append(tuple(at3(q[0] + sq[0] * R_ * math.sin(t) * math.cos(f) + .01 * i, q[1] + sq[1] * R_ * math.sin(t) * math.sin(f), q[2] + sq[2] * R_ * math.cos(t))))
        F += [(b0 + j * nu + i, b0 + j * nu + (i + 1) % nu, b0 + (j + 1) * nu + (i + 1) % nu, b0 + (j + 1) * nu + i) for j in range(nv) for i in range(nu)]; b0 += (nv + 1) * nu
    return fix_(mat(_mesh('wd', V, F, m), m))
def weld(p, L, r=1.5, sd=3, S=(1, -1)): [p.append(lumps(dens3([(a, s * b_, c) for a, b_, c in L], r * 1.5), r, M['zwt'], sd + s)) for s in S]
def rib3(P, N, w, t, m, b=.5):                                                                 # strap: flat ribbon that follows points with their own surface normals
    P = [np.array(q, float) for q in P]; V = []; n = len(P)
    for i, q in enumerate(P): T = _nv(P[min(i + 1, n - 1)] - P[max(i - 1, 0)]); n_ = _nv(np.array(N[i], float) - T * (np.array(N[i], float) @ T)); d = np.cross(T, n_) * (w[i] if isinstance(w, list) else w) / 2; V += [q - d - n_ * .6, q + d - n_ * .6, q + d + n_ * t, q - d + n_ * t]
    return mesh3(V, [(0, 1, 2, 3), tuple((n - 1) * 4 + i for i in (3, 2, 1, 0))] + [(i * 4 + j, i * 4 + (j + 1) % 4, (i + 1) * 4 + (j + 1) % 4, (i + 1) * 4 + j) for i in range(n - 1) for j in range(4)], m, b)
def spn(P, N, k=4): Q = cr3(P, k); m = len(P) - 1; return Q, [_nv(np.array(N[min(int(i / k), m)], float) * (1 - (i % k) / k) + np.array(N[min(int(i / k) + 1, m)], float) * ((i % k) / k)) for i in range(len(Q))]
UPV, WLL, SLP = (0, 0, 1), (0, 1, 0), (0, .887, .462)
def onb(L, zt, Y, so=(0, 49.6, 49)):                                                           # px path round the body: 'r' roof, 's' shoulder slope, 'w' wall -> points and normals
    P, N = [], []
    for u, v, k in L: n = {'r': UPV, 's': SLP, 'w': WLL}[k]; c = {'r': (0, 0, zt), 's': so, 'w': (0, Y, 0)}[k]; P.append(rp(u, v, c, n)); N.append(n)
    return P, N
def wrp(p, L, zt, Y, r, xf=None, zb=-32, back=True, fz=8, so=(0, 49.6, 49), **k):                 # rope laid over roof and wall, brought down the hidden flank and under
    P, _ = onb(L, zt, Y, so); P = [tuple(q) for q in P]; a = P[0]
    if back: P = [(P[-1][0], 0, zb - r), (a[0] + 2, -Y + 8, zb - r), (a[0], -Y, zb + 6), (a[0], -Y, 40), (a[0], -Y + 3, zt - 22), (a[0], -Y * .74, zt - 1)] + P + ([(P[-1][0], Y - 8, zb - r), (P[-1][0], 0, zb - r)] if back == 2 else [])
    p += rope(cr3(P, 5), r, fz=fz, **k)
def wt(t, c, ex, ez, h, m, th=.35, jm=1.0):                                                       # lettering on any plane: ex reading direction, ez up, h letter height in mm
    cu = bpy.data.curves.new('wt', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = th; cu.resolution_u = 2
    try: cu.font = bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf', check_existing=True)
    except Exception: pass
    ob = bpy.data.objects.new('wt', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ex, ez = _nv(ex), _nv(ez); n = np.cross(ex, ez) if 0 else np.cross(ex, ez)
    V = [tuple(at3(*(np.array(c, float) + ex * v.co.x * jm + ez * v.co.y + n * v.co.z))) for v in me.vertices]; F = [tuple(q.vertices) for q in me.polygons]; ob.to_mesh_clear(); bpy.data.objects.remove(ob); o = mat(_mesh('wt', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
def ln3(L, r, m, n=4): return tb(L, r, m, n)
WX = lambda x: (x, 46, 0)
_RV = lambda q: (lambda d: np.array([d @ (A3_[1] - A3_[0]), d @ (A3_[2] - A3_[0]), d @ (A3_[3] - A3_[0])]) / ((A3_[1] - A3_[0]) @ (A3_[1] - A3_[0])))(np.array(q, float) - A3_[0])
def inl(p, T, L, w, h, m, S=(1, -1), st=3.0, b=0, ym=None):                                              # inlay strip: every point ray-cast from the photo camera, so it folds over the facets
    D_ = [np.array(q, float) for q in L]; U = []
    for a, b_ in zip(D_, D_[1:]): k = max(1, int(np.linalg.norm(b_ - a) / st)); U += [a + (b_ - a) * i / k for i in range(k)]
    U.append(D_[-1]); P, N = [], []
    for u, v in U:
        a, b_ = Vector(at3(*V3(u, v, 160))), Vector(at3(*V3(u, v, -40))); r = T.ray_cast(a, (b_ - a).normalized())
        if r[0] and (not P or np.linalg.norm(_RV(r[0]) - P[-1]) < 9 + 1.5 * st) and _RV(r[0])[1] > -24: q = _RV(r[0]); n = _nv(_RV(np.array(r[1]) + A3_[0])); P.append(q); vw = _nv(np.array(V3(u, v, 160)) - np.array(V3(u, v, -40))); N.append(n if n @ vw > 0 else -n)
    for s in S:
        K_ = [i for i in range(len(P)) if s > 0 or ym is None or P[i][1] >= ym]
        if len(K_) > 1: p.append(rib3([P[i] * np.array([1, s, 1]) for i in K_], [N[i] * np.array([1, s, 1]) for i in K_], w, h, m, b))
def kn2(p, u, v, Y, a, r, tl, s=1, n1=4, n2=3):                                                  # tight lashing knot: a flat bundle wrapped over a crossing one, both diving into the wall
    c = np.array(V3(u, v, Y), float); X_, Z_ = np.array([-1., 0, 0]), np.array([0, 0, 1.])
    for k_, (th, n, lift, L_) in enumerate(((tl + 1.35, n2, .5, a * 1.12), (tl, n1, 2.4 * r * .8, a))):
        d = X_ * math.cos(th) + Z_ * math.sin(th); e = -X_ * math.sin(th) + Z_ * math.cos(th)
        for i in range(n):
            o_ = (i - (n - 1) / 2) * r * 1.72; j = 1 - .12 * abs(i - (n - 1) / 2); Q_ = [c + d * L_ * j * f + e * (o_ * g + .6 * math.sin(3 * f + i)) + np.array([0, h, 0]) for f, h, g in ((-1.02, -3.2, .8), (-.86, .4 + lift * .5, .9), (-.45, 1.6 + lift, 1), (0, 2.4 + lift, 1.02), (.45, 1.6 + lift, 1), (.86, .4 + lift * .5, .9), (1.02, -3.2, .8))]; p += rope(cr3([(x, s * y, z) for x, y, z in Q_], 4), r, st=3.2, fz=1)
def twill(n, c, lo, hi, rad=None, zc=0):                                                                    # true 2x2 twill: tows counted along the bore and round the tube (rad) or up the wall
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; o0 = Vector(at3(0, 0, zc)); ge = N('ShaderNodeNewGeometry'); sb = N('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; nt.links.new(ge.outputs['Position'], sb.inputs[0]); sb.inputs[1].default_value = tuple(o0 * ks)
    def ma(op, a, b=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    def ax(e): w = Vector(at3(e[0], e[1], zc + e[2])) - o0; w = w / w.length_squared / ks; q = N('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; nt.links.new(sb.outputs[0], q.inputs[0]); q.inputs[1].default_value = tuple(w); return q.outputs['Value']
    X, Y, Z = ax((1, 0, 0)), ax((0, 1, 0)), ax((0, 0, 1)); v = ma('MULTIPLY', ma('ARCTAN2', Z, Y), rad) if rad else Z; a, b = ma('DIVIDE', X, c), ma('DIVIDE', v, c)
    k = ma('LESS_THAN', ma('FLOORED_MODULO', ma('ADD', ma('FLOOR', a), ma('FLOOR', b)), 4), 1.5); fa = ma('ABSOLUTE', ma('SUBTRACT', ma('FRACT', b), .5)); sh = ma('SUBTRACT', 1.0, ma('MULTIPLY', fa, 1.1)); va = ma('ADD', lo, ma('MULTIPLY', ma('MULTIPLY', k, sh), hi - lo))
    cb = N('ShaderNodeCombineXYZ'); [nt.links.new(va, cb.inputs[i]) for i in range(3)]; bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(bc.links[0].from_socket, mu.inputs[0]); nt.links.new(cb.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def rl(o): return smooth_ang(o)
def rcm(P, r): return rcq(P, r, 6)                                                                       # mm outline with rounded corners
def yp(P, y0, y1, m): return yprism(tri(P), y0, y1, m)
def flat2(P, y0, y1, m, b=.8): return [bevel(tidy(yprism(tri(P), min(s * y0, s * y1), max(s * y0, s * y1), m)), b, 1, 24) for s in (1, -1)]
def scm(p, x, z, Y, r, m=None):                                                                           # slotted screw in a dark ring, both flanks
    for s in (1, -1):
        p.append(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r * 1.28), (1.25, r * 1.28), (1.25, 0)], M['amk'], 24)); q = axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r), (1.7, r), (2.1, r * .8), (2.1, 0)], m or M['zst'], 24)
        a = .6; c = [(x + r * 1.2 * math.cos(a) * i - .32 * j * math.sin(a), z + r * 1.2 * math.sin(a) * i + .32 * j * math.cos(a)) for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; p.append(cut(q, yp(c, min(s * (Y + .55), s * (Y + 5)), max(s * (Y + .55), s * (Y + 5)), M['amk'])))
def pt1(p, T, L, w, m, s): poly_(p, T, [tuple(q) for q in L], s, M[m], w * 1.45, .12, 4)
def pt(p, T, L, w=.42, m='zgo'): ln(p, T, [tuple(q) for q in L], M[m], w * 1.45, .12, 4)
def ptc(p, T, L, w=.42, m='zgo'): pt(p, T, spl_(L, 5), w, m)
def word(t, a, b, Y, h, m): return [txm(t, a, b, Y, M[m], h)]
def wside(p, t, x0, x1, z, Y, h, m='zwt'):                                                              # lettering on both walls, readable from each side
    c = ((x0 + x1) / 2, Y, z)
    for s in (1, -1):
        o = wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22); xs = [_RV(o.matrix_world @ v.co)[0] for v in o.data.vertices]; w = max(xs) - min(xs); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22, abs(x1 - x0) / w))
def crest(p, T, c, w, h, m, r=.5, k=1):                                                                  # own mark: faceted shield round a breaching ram "B"
    P = lambda a, b: (c[0] + a * w + b * h * -.02, c[1] - b * h - a * w * .16)
    O_ = [(0, 1), (.42, .78), (1, .74), (.86, .1), (.98, -.42), (.42, -.62), (0, -1), (-.42, -.62), (-.98, -.42), (-.86, .1), (-1, .74), (-.42, .78), (0, 1)]; pt(p, T, [P(*q) for q in O_], r, m); pt(p, T, [P(a * .82, b * .84) for a, b in O_], r * .55, m)
    for L in ([(-.34, .5), (-.34, -.42)], [(-.34, .5), (.16, .5), (.38, .34), (.38, .16), (.18, .03), (-.34, .03)], [(.18, .03), (.44, -.12), (.44, -.28), (.2, -.42), (-.34, -.42)], [(-.12, .28), (.12, .28)], [(-.12, -.2), (.16, -.2)]): [pt1(p, T, [P(a * s + .04 * (1 - s), b) for a, b in L], r * (1.7 if L[0][0] < -.2 or L[0][1] == .03 else .6), m, s) for s in (1, -1)]
    pt(p, T, [P(-.5, -.5), P(0, -.8), P(.5, -.5)], r * .7, m)


def fade(n, x0, x1, a, b):                                                                                # tone runs from a at x0 to b at x1 along the bore
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; O_ = Vector(at3(0, 0, 0)); e = Vector(at3(1, 0, 0)) - O_; ge = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Position'], d.inputs[0]); w = e / e.length_squared / ks; d.inputs[1].default_value = tuple(w); o0 = O_.dot(e) / e.length_squared
    mr = N('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs['From Min'].default_value = o0 + x1; mr.inputs['From Max'].default_value = o0 + x0; mr.inputs['To Min'].default_value = b; mr.inputs['To Max'].default_value = a; nt.links.new(d.outputs['Value'], mr.inputs['Value'])
    s = N('ShaderNodeVectorMath'); s.operation = 'SCALE'; bc = pb_.inputs['Base Color']; nt.links.new(bc.links[0].from_socket, s.inputs[0]); nt.links.new(mr.outputs[0], s.inputs['Scale']); nt.links.new(s.outputs[0], bc); BAKE[m.name]['color'] = s.outputs[0]
def V(u, v, y): return V3(u, v, y)
def bev(o, b=.8): return bevel(tidy(o), b, 1, 24)
def pr(P, Y, y0, y1, m, b=.8): return side(P, Y, y0, y1, m, b)                                             # photo outline read at depth Y, plate from y0 to y1, both flanks
def gd(p, T, L, w=.85, h=.4): ln(p, T, [tuple(q) for q in L], M['zau'], w * 1.45, h, 5)                    # raised gold edge trim
def gdc(p, T, L, w=.85, h=.4): gd(p, T, L + L[:1], w, h)
def scrw(p, u, v, Y, r=3.2, m='zsi'):                                                                      # dished screw with a slot, both flanks
    x, z = q2(u, v, Y); scm(p, x, z, Y, r, M[m])
def spir(c, r, a0, turns, d, n=30, e=.12): return [(c[0] + r * (1 - (1 - e) * i / n) * math.cos(a0 + d * 2 * math.pi * turns * i / n), c[1] + r * (1 - (1 - e) * i / n) * math.sin(a0 + d * 2 * math.pi * turns * i / n)) for i in range(n + 1)]
def leafs(p, T, c, r, a0, turns, d, w, k=5):                                                               # little curled leaves budding off a scroll
    for i in range(k):
        t = (i + .4) / k * .6; a = a0 + d * 2 * math.pi * turns * t; q = r * (1 - .9 * t); s_ = r * (.26 - .1 * t); b = (c[0] + (q + s_ * .9) * math.cos(a), c[1] + (q + s_ * .9) * math.sin(a)); pt(p, T, spir(b, s_, a + math.pi - d * .5, .95, -d, 7, .3), w)
def hoop3(p, P, Y, rr, m): p.extend(tubes([dens3([(x, s * Y, z) for x, z in mx(P + P[:1], Y)], 12)], rr, m, 6) for s in (1, -1))      # mitred gold frame at depth Y
def filler(p, T, P, st, w, avoid, seed=1):                                                                 # small vine curls packed between the big scrolls
    import random as _r; g = _r.Random(seed); us = [q[0] for q in P]; vs = [q[1] for q in P]; v = min(vs) + st * .5; k = 0
    while v < max(vs):
        u = min(us) + st * (.5 + .5 * (k % 2))
        while u < max(us):
            c = (u + g.uniform(-.2, .2) * st, v + g.uniform(-.2, .2) * st)
            if all(inpoly(P, c[0] + a * st * .55, c[1] + b * st * .55) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) and all(math.dist(c, q[:2]) > q[2] for q in avoid): d = g.choice((1, -1)); a0 = g.uniform(0, 6.28); pt(p, T, spir(c, st * .5, a0, 1.1, d, 8, .2), w); e = (c[0] + st * .5 * math.cos(a0), c[1] + st * .5 * math.sin(a0)); pt(p, T, [e, (e[0] + st * .3 * math.cos(a0 - d * 1.2), e[1] + st * .3 * math.sin(a0 - d * 1.2))], w)
            u += st
        v += st * .87; k += 1

def mirp(P): return P + [(-y, z) for y, z in P[::-1]]
def spr(P): return rcm(P, 3.2)
def caps_(a, b, r, m):                                                                                     # light rod with rounded ends
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a); pf = [(r * (1 - math.cos(math.pi / 2 * i / 5)), r * math.sin(math.pi / 2 * i / 5)) for i in range(6)]; return axl(tuple(a), tuple(d), pf + [(L - x, y) for x, y in pf[::-1]], m, 20)

YTW = 1.0
def twill(n, c, lo, hi, rad=None, zc=0):                                                                    # true 2x2 twill: tows counted along the bore and round the tube (rad) or up the wall
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; o0 = Vector(at3(0, 0, zc)); ge = N('ShaderNodeNewGeometry'); sb = N('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; nt.links.new(ge.outputs['Position'], sb.inputs[0]); sb.inputs[1].default_value = tuple(o0 * ks)
    def ma(op, a, b=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    def ax(e): w = Vector(at3(e[0], e[1], zc + e[2])) - o0; w = w / w.length_squared / ks; q = N('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; nt.links.new(sb.outputs[0], q.inputs[0]); q.inputs[1].default_value = tuple(w); return q.outputs['Value']
    X, Y, Z = ax((1, 0, 0)), ax((0, 1, 0)), ax((0, 0, 1)); v = ma('MULTIPLY', ma('ARCTAN2', Z, Y), rad) if rad else (ma('SUBTRACT', Z, ma('ABSOLUTE', Y)) if YTW else Z); a, b = ma('DIVIDE', X, c), ma('DIVIDE', v, c)
    k = ma('LESS_THAN', ma('FLOORED_MODULO', ma('ADD', ma('FLOOR', a), ma('FLOOR', b)), 4), 1.5); fa = ma('ABSOLUTE', ma('SUBTRACT', ma('FRACT', b), .5)); sh = ma('SUBTRACT', 1.0, ma('MULTIPLY', fa, 1.1)); va = ma('ADD', lo, ma('MULTIPLY', ma('MULTIPLY', k, sh), hi - lo))
    cb = N('ShaderNodeCombineXYZ'); [nt.links.new(va, cb.inputs[i]) for i in range(3)]; bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(bc.links[0].from_socket, mu.inputs[0]); nt.links.new(cb.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def rl(o): return smooth_ang(o)
def rcm(P, r): return rcq(P, r, 6)                                                                       # mm outline with rounded corners
def yp(P, y0, y1, m): return yprism(tri(P), y0, y1, m)
def flat2(P, y0, y1, m, b=.8): return [bevel(tidy(yprism(tri(P), min(s * y0, s * y1), max(s * y0, s * y1), m)), b, 1, 24) for s in (1, -1)]
def scm(p, x, z, Y, r, m=None):                                                                           # slotted screw in a dark ring, both flanks
    for s in (1, -1):
        p.append(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r * 1.28), (1.25, r * 1.28), (1.25, 0)], M['amk'], 24)); q = axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r), (1.7, r), (2.1, r * .8), (2.1, 0)], m or M['zst'], 24)
        a = .6; c = [(x + r * 1.2 * math.cos(a) * i - .32 * j * math.sin(a), z + r * 1.2 * math.sin(a) * i + .32 * j * math.cos(a)) for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; p.append(cut(q, yp(c, min(s * (Y + .55), s * (Y + 5)), max(s * (Y + .55), s * (Y + 5)), M['amk'])))
def pt1(p, T, L, w, m, s): poly_(p, T, [tuple(q) for q in L], s, M[m], w * 1.45, .12, 4)
def pt(p, T, L, w=.42, m='zgo'): ln(p, T, [tuple(q) for q in L], M[m], w * 1.45, .12, 4)
def ptc(p, T, L, w=.42, m='zgo'): pt(p, T, spl_(L, 5), w, m)
def word(t, a, b, Y, h, m): return [txm(t, a, b, Y, M[m], h)]
def wside(p, t, x0, x1, z, Y, h, m='zwt'):                                                              # lettering on both walls, readable from each side
    c = ((x0 + x1) / 2, Y, z)
    for s in (1, -1):
        o = wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22); xs = [_RV(o.matrix_world @ v.co)[0] for v in o.data.vertices]; w = max(xs) - min(xs); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22, abs(x1 - x0) / w))
def crest(p, T, c, w, h, m, r=.5, k=1):                                                                  # own mark: faceted shield round a breaching ram "B"
    P = lambda a, b: (c[0] + a * w + b * h * -.02, c[1] - b * h - a * w * .16)
    O_ = [(0, 1), (.42, .78), (1, .74), (.86, .1), (.98, -.42), (.42, -.62), (0, -1), (-.42, -.62), (-.98, -.42), (-.86, .1), (-1, .74), (-.42, .78), (0, 1)]; pt(p, T, [P(*q) for q in O_], r, m); pt(p, T, [P(a * .82, b * .84) for a, b in O_], r * .55, m)
    for L in ([(-.34, .5), (-.34, -.42)], [(-.34, .5), (.16, .5), (.38, .34), (.38, .16), (.18, .03), (-.34, .03)], [(.18, .03), (.44, -.12), (.44, -.28), (.2, -.42), (-.34, -.42)], [(-.12, .28), (.12, .28)], [(-.12, -.2), (.16, -.2)]): [pt1(p, T, [P(a * s + .04 * (1 - s), b) for a, b in L], r * (1.7 if L[0][0] < -.2 or L[0][1] == .03 else .6), m, s) for s in (1, -1)]
    pt(p, T, [P(-.5, -.5), P(0, -.8), P(.5, -.5)], r * .7, m)


def fade(n, x0, x1, a, b):                                                                                # tone runs from a at x0 to b at x1 along the bore
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; O_ = Vector(at3(0, 0, 0)); e = Vector(at3(1, 0, 0)) - O_; ge = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Position'], d.inputs[0]); w = e / e.length_squared / ks; d.inputs[1].default_value = tuple(w); o0 = O_.dot(e) / e.length_squared
    mr = N('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs['From Min'].default_value = o0 + x1; mr.inputs['From Max'].default_value = o0 + x0; mr.inputs['To Min'].default_value = b; mr.inputs['To Max'].default_value = a; nt.links.new(d.outputs['Value'], mr.inputs['Value'])
    s = N('ShaderNodeVectorMath'); s.operation = 'SCALE'; bc = pb_.inputs['Base Color']; nt.links.new(bc.links[0].from_socket, s.inputs[0]); nt.links.new(mr.outputs[0], s.inputs['Scale']); nt.links.new(s.outputs[0], bc); BAKE[m.name]['color'] = s.outputs[0]
def V(u, v, y): return V3(u, v, y)
def bev(o, b=.8): return bevel(tidy(o), b, 1, 24)
def pr(P, Y, y0, y1, m, b=.8): return side(P, Y, y0, y1, m, b)                                             # photo outline read at depth Y, plate from y0 to y1, both flanks
def gd(p, T, L, w=.85, h=.4): ln(p, T, [tuple(q) for q in L], M['zau'], w * 1.45, h, 5)                    # raised gold edge trim
def gdc(p, T, L, w=.85, h=.4): gd(p, T, L + L[:1], w, h)
def scrw(p, u, v, Y, r=3.2, m='zsi'):                                                                      # dished screw with a slot, both flanks
    x, z = q2(u, v, Y); scm(p, x, z, Y, r, M[m])
def spir(c, r, a0, turns, d, n=30, e=.12): return [(c[0] + r * (1 - (1 - e) * i / n) * math.cos(a0 + d * 2 * math.pi * turns * i / n), c[1] + r * (1 - (1 - e) * i / n) * math.sin(a0 + d * 2 * math.pi * turns * i / n)) for i in range(n + 1)]
def leafs(p, T, c, r, a0, turns, d, w, k=5):                                                               # little curled leaves budding off a scroll
    for i in range(k):
        t = (i + .4) / k * .6; a = a0 + d * 2 * math.pi * turns * t; q = r * (1 - .9 * t); s_ = r * (.26 - .1 * t); b = (c[0] + (q + s_ * .9) * math.cos(a), c[1] + (q + s_ * .9) * math.sin(a)); pt(p, T, spir(b, s_, a + math.pi - d * .5, .95, -d, 7, .3), w)
def hoop3(p, P, Y, rr, m): p.extend(tubes([dens3([(x, s * Y, z) for x, z in mx(P + P[:1], Y)], 12)], rr, m, 6) for s in (1, -1))      # mitred gold frame at depth Y
def filler(p, T, P, st, w, avoid, seed=1):                                                                 # small vine curls packed between the big scrolls
    import random as _r; g = _r.Random(seed); us = [q[0] for q in P]; vs = [q[1] for q in P]; v = min(vs) + st * .5; k = 0
    while v < max(vs):
        u = min(us) + st * (.5 + .5 * (k % 2))
        while u < max(us):
            c = (u + g.uniform(-.2, .2) * st, v + g.uniform(-.2, .2) * st)
            if all(inpoly(P, c[0] + a * st * .55, c[1] + b * st * .55) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) and all(math.dist(c, q[:2]) > q[2] for q in avoid): d = g.choice((1, -1)); a0 = g.uniform(0, 6.28); pt(p, T, spir(c, st * .5, a0, 1.1, d, 8, .2), w); e = (c[0] + st * .5 * math.cos(a0), c[1] + st * .5 * math.sin(a0)); pt(p, T, [e, (e[0] + st * .3 * math.cos(a0 - d * 1.2), e[1] + st * .3 * math.sin(a0 - d * 1.2))], w)
            u += st
        v += st * .87; k += 1

def mirp(P): return P + [(-y, z) for y, z in P[::-1]]
def spr(P): return rcm(P, 3.2)
def caps_(a, b, r, m):                                                                                     # light rod with rounded ends
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a); pf = [(r * (1 - math.cos(math.pi / 2 * i / 5)), r * math.sin(math.pi / 2 * i / 5)) for i in range(6)]; return axl(tuple(a), tuple(d), pf + [(L - x, y) for x, y in pf[::-1]], m, 20)

YTW = 1.0
def twill(n, c, lo, hi, rad=None, zc=0):                                                                    # true 2x2 twill: tows counted along the bore and round the tube (rad) or up the wall
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; o0 = Vector(at3(0, 0, zc)); ge = N('ShaderNodeNewGeometry'); sb = N('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; nt.links.new(ge.outputs['Position'], sb.inputs[0]); sb.inputs[1].default_value = tuple(o0 * ks)
    def ma(op, a, b=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    def ax(e): w = Vector(at3(e[0], e[1], zc + e[2])) - o0; w = w / w.length_squared / ks; q = N('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; nt.links.new(sb.outputs[0], q.inputs[0]); q.inputs[1].default_value = tuple(w); return q.outputs['Value']
    X, Y, Z = ax((1, 0, 0)), ax((0, 1, 0)), ax((0, 0, 1)); v = ma('MULTIPLY', ma('ARCTAN2', Z, Y), rad) if rad else (ma('SUBTRACT', Z, ma('ABSOLUTE', Y)) if YTW else Z); a, b = ma('DIVIDE', X, c), ma('DIVIDE', v, c)
    k = ma('LESS_THAN', ma('FLOORED_MODULO', ma('ADD', ma('FLOOR', a), ma('FLOOR', b)), 4), 1.5); fa = ma('ABSOLUTE', ma('SUBTRACT', ma('FRACT', b), .5)); sh = ma('SUBTRACT', 1.0, ma('MULTIPLY', fa, 1.1)); va = ma('ADD', lo, ma('MULTIPLY', ma('MULTIPLY', k, sh), hi - lo))
    cb = N('ShaderNodeCombineXYZ'); [nt.links.new(va, cb.inputs[i]) for i in range(3)]; bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(bc.links[0].from_socket, mu.inputs[0]); nt.links.new(cb.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def rl(o): return smooth_ang(o)
def rcm(P, r): return rcq(P, r, 6)                                                                       # mm outline with rounded corners
def yp(P, y0, y1, m): return yprism(tri(P), y0, y1, m)
def flat2(P, y0, y1, m, b=.8): return [bevel(tidy(yprism(tri(P), min(s * y0, s * y1), max(s * y0, s * y1), m)), b, 1, 24) for s in (1, -1)]
def scm(p, x, z, Y, r, m=None):                                                                           # slotted screw in a dark ring, both flanks
    for s in (1, -1):
        p.append(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r * 1.28), (1.25, r * 1.28), (1.25, 0)], M['amk'], 24)); q = axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r), (1.7, r), (2.1, r * .8), (2.1, 0)], m or M['zst'], 24)
        a = .6; c = [(x + r * 1.2 * math.cos(a) * i - .32 * j * math.sin(a), z + r * 1.2 * math.sin(a) * i + .32 * j * math.cos(a)) for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; p.append(cut(q, yp(c, min(s * (Y + .55), s * (Y + 5)), max(s * (Y + .55), s * (Y + 5)), M['amk'])))
def pt1(p, T, L, w, m, s): poly_(p, T, [tuple(q) for q in L], s, M[m], w * 1.45, .12, 4)
def pt(p, T, L, w=.42, m='zgo'): ln(p, T, [tuple(q) for q in L], M[m], w * 1.45, .12, 4)
def ptc(p, T, L, w=.42, m='zgo'): pt(p, T, spl_(L, 5), w, m)
def word(t, a, b, Y, h, m): return [txm(t, a, b, Y, M[m], h)]
def wside(p, t, x0, x1, z, Y, h, m='zwt'):                                                              # lettering on both walls, readable from each side
    c = ((x0 + x1) / 2, Y, z)
    for s in (1, -1):
        o = wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22); xs = [_RV(o.matrix_world @ v.co)[0] for v in o.data.vertices]; w = max(xs) - min(xs); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * Y, z), (-s, 0, 0), (0, 0, 1), h, M[m], .22, abs(x1 - x0) / w))
def crest(p, T, c, w, h, m, r=.5, k=1):                                                                  # own mark: faceted shield round a breaching ram "B"
    P = lambda a, b: (c[0] + a * w + b * h * -.02, c[1] - b * h - a * w * .16)
    O_ = [(0, 1), (.42, .78), (1, .74), (.86, .1), (.98, -.42), (.42, -.62), (0, -1), (-.42, -.62), (-.98, -.42), (-.86, .1), (-1, .74), (-.42, .78), (0, 1)]; pt(p, T, [P(*q) for q in O_], r, m); pt(p, T, [P(a * .82, b * .84) for a, b in O_], r * .55, m)
    for L in ([(-.34, .5), (-.34, -.42)], [(-.34, .5), (.16, .5), (.38, .34), (.38, .16), (.18, .03), (-.34, .03)], [(.18, .03), (.44, -.12), (.44, -.28), (.2, -.42), (-.34, -.42)], [(-.12, .28), (.12, .28)], [(-.12, -.2), (.16, -.2)]): [pt1(p, T, [P(a * s + .04 * (1 - s), b) for a, b in L], r * (1.7 if L[0][0] < -.2 or L[0][1] == .03 else .6), m, s) for s in (1, -1)]
    pt(p, T, [P(-.5, -.5), P(0, -.8), P(.5, -.5)], r * .7, m)


def fade(n, x0, x1, a, b):                                                                                # tone runs from a at x0 to b at x1 along the bore
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; O_ = Vector(at3(0, 0, 0)); e = Vector(at3(1, 0, 0)) - O_; ge = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Position'], d.inputs[0]); w = e / e.length_squared / ks; d.inputs[1].default_value = tuple(w); o0 = O_.dot(e) / e.length_squared
    mr = N('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs['From Min'].default_value = o0 + x1; mr.inputs['From Max'].default_value = o0 + x0; mr.inputs['To Min'].default_value = b; mr.inputs['To Max'].default_value = a; nt.links.new(d.outputs['Value'], mr.inputs['Value'])
    s = N('ShaderNodeVectorMath'); s.operation = 'SCALE'; bc = pb_.inputs['Base Color']; nt.links.new(bc.links[0].from_socket, s.inputs[0]); nt.links.new(mr.outputs[0], s.inputs['Scale']); nt.links.new(s.outputs[0], bc); BAKE[m.name]['color'] = s.outputs[0]
def V(u, v, y): return V3(u, v, y)
def bev(o, b=.8): return bevel(tidy(o), b, 1, 24)
def pr(P, Y, y0, y1, m, b=.8): return side(P, Y, y0, y1, m, b)                                             # photo outline read at depth Y, plate from y0 to y1, both flanks
def gd(p, T, L, w=.85, h=.4): ln(p, T, [tuple(q) for q in L], M['zau'], w * 1.45, h, 5)                    # raised gold edge trim
def gdc(p, T, L, w=.85, h=.4): gd(p, T, L + L[:1], w, h)
def scrw(p, u, v, Y, r=3.2, m='zsi'):                                                                      # dished screw with a slot, both flanks
    x, z = q2(u, v, Y); scm(p, x, z, Y, r, M[m])
def spir(c, r, a0, turns, d, n=30, e=.12): return [(c[0] + r * (1 - (1 - e) * i / n) * math.cos(a0 + d * 2 * math.pi * turns * i / n), c[1] + r * (1 - (1 - e) * i / n) * math.sin(a0 + d * 2 * math.pi * turns * i / n)) for i in range(n + 1)]
def leafs(p, T, c, r, a0, turns, d, w, k=5):                                                               # little curled leaves budding off a scroll
    for i in range(k):
        t = (i + .4) / k * .6; a = a0 + d * 2 * math.pi * turns * t; q = r * (1 - .9 * t); s_ = r * (.26 - .1 * t); b = (c[0] + (q + s_ * .9) * math.cos(a), c[1] + (q + s_ * .9) * math.sin(a)); pt(p, T, spir(b, s_, a + math.pi - d * .5, .95, -d, 7, .3), w)
def hoop3(p, P, Y, rr, m): p.extend(tubes([dens3([(x, s * Y, z) for x, z in mx(P + P[:1], Y)], 12)], rr, m, 6) for s in (1, -1))      # mitred gold frame at depth Y
def filler(p, T, P, st, w, avoid, seed=1):                                                                 # small vine curls packed between the big scrolls
    import random as _r; g = _r.Random(seed); us = [q[0] for q in P]; vs = [q[1] for q in P]; v = min(vs) + st * .5; k = 0
    while v < max(vs):
        u = min(us) + st * (.5 + .5 * (k % 2))
        while u < max(us):
            c = (u + g.uniform(-.2, .2) * st, v + g.uniform(-.2, .2) * st)
            if all(inpoly(P, c[0] + a * st * .55, c[1] + b * st * .55) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) and all(math.dist(c, q[:2]) > q[2] for q in avoid): d = g.choice((1, -1)); a0 = g.uniform(0, 6.28); pt(p, T, spir(c, st * .5, a0, 1.1, d, 8, .2), w); e = (c[0] + st * .5 * math.cos(a0), c[1] + st * .5 * math.sin(a0)); pt(p, T, [e, (e[0] + st * .3 * math.cos(a0 - d * 1.2), e[1] + st * .3 * math.sin(a0 - d * 1.2))], w)
            u += st
        v += st * .87; k += 1

def mirp(P): return P + [(-y, z) for y, z in P[::-1]]
def spr(P): return rcm(P, 3.2)
def caps_(a, b, r, m):                                                                                     # light rod with rounded ends
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a); pf = [(r * (1 - math.cos(math.pi / 2 * i / 5)), r * math.sin(math.pi / 2 * i / 5)) for i in range(6)]; return axl(tuple(a), tuple(d), pf + [(L - x, y) for x, y in pf[::-1]], m, 20)

def paints(): pass
GA = lambda o: GDR.append(o)
def dsk(p, u, v, Y, L, m, n=30): x, z = q2(u, v, Y); p += [rl(axl((x, s * (Y - 1), z), (0, s, 0), L, m, n)) for s in (1, -1)]
def allen(p, u, v, Y, r, m='zdk'):                                                                         # socket screw in a dark seat
    x, z = q2(u, v, Y)
    for s in (1, -1): p.append(rl(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r * 1.25), (1.15, r * 1.25), (1.2, r * 1.02), (.9, r), (.9, 0)], M['zkk'], 28))); p.append(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r), (1.5, r), (1.9, r * .8), (1.9, r * .5), (1.1, r * .46), (1.1, 0)], M[m], 24)); p.append(yp([(x + r * .42 * math.cos(a), z + r * .42 * math.sin(a)) for a in [math.pi / 3 * i for i in range(6)]], min(s * Y, s * (Y + .2)), max(s * Y, s * (Y + .2)), M['zkk']))
def cr_(P, n=4, closed=0): return [tuple(q[:2]) for q in cr3([(a, b, 0) for a, b in P], n, bool(closed))]
def arc_(P, n=6): return cr_(P, n)
def pocket(o, P, Y, d, m, r=1.0): Q = mx(P, Y); Q = rcm(Q, r) if r else Q; return cut(o, *[yp(Q, min(s * (Y - d), s * 70), max(s * (Y - d), s * 70), M[m]) for s in (1, -1)])
def bx(x0, x1, y0, y1, z0, z1, m, b=.6): return rnd(yp([(x0, z0), (x0, z1), (x1, z1), (x1, z0)], min(y0, y1), max(y0, y1), m), b)
def both(f): return [f(s) for s in (1, -1)]
def plt(p, P, y0, y1, m, b=.8, r=0, Y=None):                                                                 # traced plate on both flanks
    Q = mx(P, y1 if Y is None else Y); Q = rcm(Q, r) if r else Q; p += [rnd(yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), M[m]), b) for s in (1, -1)]
def hw(z, w0=39.4, zb=8.2, w1=20.6, zt=34.2): return w0 if z <= zb else w0 + (w1 - w0) * (z - zb) / (zt - zb)
def rs(P, off=0, f=hw):                                                                                    # photo points read on the leaning wall of the housing
    o = []
    for u, v in P:
        y = 30.
        for _ in range(40): x, z = q2(u, v, y); y = .5 * y + .5 * (f(z) + off)
        o.append((x, z))
    return o
def layer(p, P, m, h=.7, f=hw, r=0, b=.25, mm=0, d=1.4):                                                     # painted panel standing h proud of the leaning wall
    Q = P if mm else rs(P, h, f); Q = rcm(Q, r) if r else Q; zz = [-60, 8.2, 34.2, 38]; X = [x for x, _ in Q]
    for s in (1, -1): q = xprism([(s * (f(z) + h), z) for z in zz] + [(s * (f(z) - d), z) for z in zz[::-1]], min(X) - 4, max(X) + 4, M[m]); p.append(bev(cut(q, yp(Q, -90, 90, M[m]), op='INTERSECT'), b))
def wsl(p, t, u0, u1, v0, v1, h, m, f=hw, off=.75):                                                          # lettering lying on the leaning wall
    a, b = rs([(u0, v0), (u1, v1)], off, f); c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); y = f(c[1]) + off; d = np.array([f(c[1] + 1) - f(c[1]), 1.]); d /= np.linalg.norm(d)
    for s in (1, -1):
        o = wt(t, (c[0], s * y, c[1]), (-s, 0, 0), (0, s * d[0], d[1]), h, M[m], .25); xs = [_RV(o.matrix_world @ v.co)[0] for v in o.data.vertices]; w = max(xs) - min(xs); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * y, c[1]), (-s, 0, 0), (0, s * d[0], d[1]), h, M[m], .25, abs(a[0] - b[0]) / w))
def gear(cx, cz, r, n, y0, y1, m, hub=.3, holes=(), k=.86):                                                  # spur gear lying on its side, dished web, real gaps between teeth
    P = []
    for i in range(n):
        a = 2 * math.pi * i / n; w = math.pi / n
        for q, rr in ((-.62, k), (-.36, 1), (.36, 1), (.62, k)): P.append((cx + r * rr * math.cos(a + q * w), cz + r * rr * math.sin(a + q * w)))
    o = yp(P, min(y0, y1), max(y0, y1), M[m]); s = 1 if y1 > y0 else -1; c = lambda x, z, q, d: axl((x, y1 - s * d, z), (0, s, 0), [(0, 0), (0, q), (d + 4, q), (d + 4, 0)], M[m], 30); w = cut(c(cx, cz, r * .7, 1.6), c(cx, cz, r * hub, 8)); o = cut(o, w)
    if holes: o = cut(o, *[c(cx + r * d * math.cos(a), cz + r * d * math.sin(a), q * r, 30) for a, d, q in holes])
    return [rnd(o, .3), rl(axl((cx, y1 - s * 1, cz), (0, s, 0), [(0, 0), (0, r * .2), (2.2, r * .2), (2.8, r * .15), (2.8, 0)], M['zst'], 20))]
def coil(x0, x1, y, z, r, n, w, m, k=16): return tubes([[(x0 + (x1 - x0) * i / (n * k), y + r * math.cos(2 * math.pi * i / k), z + r * math.sin(2 * math.pi * i / k)) for i in range(n * k + 1)]], w, M[m], 5)
def sec2(P): return P + [(-y, z) for y, z in P[::-1]]


def tmp_(o): t = tree(o); bpy.data.objects.remove(o); return t
KS = 1.0914
_DX = [(88, 0), (270, 8), (331, 5), (459, 10), (513, 11), (651, 14), (769, 6), (880, -3), (910, -2), (1038, 3), (1100, 6), (1157, -1), (1215, 0), (1270, -5), (1330, -2)]
_DZ = [(88, 0), (270, 0), (331, -1.5), (459, -2), (513, -3.5), (651, -4), (709, -7), (769, -8.5), (910, -8.6), (1038, -9.5), (1101, -10), (1157, -12.3), (1215, -13.4), (1270, -15.3), (1330, -14)]
def Xk(u): return -(u - 88.5) * KS + float(np.interp(u, *zip(*_DX)))                                          # turnaround sheet px -> gun mm, corrected against the photo
def Zk(u, v): return (275.2 - v) * KS + float(np.interp(u, *zip(*_DZ)))
def spk(P): return [(Xk(u), Zk(u, v)) for u, v in P]
def frk(P): return [(1413.5 - u, v - 226.5) for u, v in P]                                                     # back view of the sheet, read as if seen from the front side
def pj(P, y): return [tuple(CAM.proj(Xk(u), y, Zk(u, v))[:2]) for u, v in P]
def sol(P, w, m, b=1.0, r=0, sg=1): Q = spk(P); Q = rcm(Q, r) if r else Q; return bevel(tidy(yp(Q, -w, w, M[m])), b, sg, 24)
def plk(p, P, y0, y1, m, b=.7, r=0, S=(1, -1)):
    Q = spk(P); Q = rcm(Q, r) if r else Q
    for s in S: p.append(rnd(yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), M[m]), b))
def cpk(o, P, y0, m, r=0, S=(1, -1), y1=70):                                                                  # pocket pressed into a flank down to half width y0
    Q = spk(P); Q = rcm(Q, r) if r else Q; return cut(o, *[yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), M[m]) for s in S])
def ds(p, u, v, Y, L, m, S=(1,), n=28): p += [rl(axl((Xk(u), s * Y, Zk(u, v)), (0, s, 0), L, M[m], n)) for s in S]
def lt(p, u0, u1, z, L, m, n=48, y=0, cap=1): a, b = Xk(u0), Xk(u1); p.append(rl(axl((a, y, z), (-1, 0, 0), ([(0, 0)] if cap else []) + [((Xk(u0) - Xk(u)), r) for u, r in L] + ([(a - b, 0)] if cap else []), M[m], n)))
def loftk(ST, m, sh=1):                                                                                        # rings of (y, z) carried along x
    V, n = [], len(ST[0][1]); V = [(x, y, z) for x, R_ in ST for y, z in R_]; N = len(ST)
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(N - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((N - 1) * n + j for j in range(n))]
    o = mat(_mesh('lf', [tuple(at3(*v)) for v in V], F, M[m]), M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return rl(o) if sh else o
_vt = lambda u: float(np.interp(u, [270, 290, 590, 890], [229, 227.5, 223.8, 219])); _vb = lambda u: float(np.interp(u, [270, 480, 700, 900], [315, 308, 305.5, 304]))
def pz(x): return float(np.interp(-x, [180, 300, 900], [49.0, 47.6, 51.6])), float(np.interp(-x, [180, 285, 490, 600, 900], [-39.6, -41.8, -42.7, -44, -44.5]))
W0 = 25.
def w0(x): return float(np.interp(-x, [180, 620], [22.2, 25.]))
def _box(zt, zb, w, c):                                                                                       # rounded outline: near flank (z down), belly, far flank, roof; each side is one unit long
    a = np.linspace(0, math.pi / 2, 5)[1:-1]; near = [(w, zt - c), (w, zb + c)]; o = [(0., (w - c, zt))]; k = 0
    o += [(.0 + .1 * (i + 1) / 4, (w - c + c * math.sin(t), zt - c + c * math.cos(t))) for i, t in enumerate(a)] + [(.1, near[0]), (.9, near[1])] + [(.9 + .1 * (i + 1) / 4, (w - c + c * math.cos(t), zb + c - c * math.sin(t))) for i, t in enumerate(a)] + [(1., (w - c, zb))]
    return o + [(3 - q, (-y, z)) for q, (y, z) in o[::-1]] + [(4., (w - c, zt))]
def perk(q, x, off, K=None):                                                                                   # point on the wrapped bundle: q 0-1 near side, 1-2 belly, 2-3 far side, 3-4 roof
    if K is None: zt, zb = pz(x); w, c = w0(x), 7.
    else: zt, zb, w, c = K(x)
    q = q % 4; B = _box(zt + off, zb - off, w + off, c + off); qs = [a for a, _ in B]; return float(np.interp(q, qs, [b[0] for _, b in B])), float(np.interp(q, qs, [b[1] for _, b in B]))
def qv(u, v): return max(-.02, min(1.02, (v - _vt(u)) / (_vb(u) - _vt(u))))
def nq(P): return [(qv(u, v), Xk(u)) for u, v in P]
def fq(P): return [(3 - qv(u, v), Xk(u)) for u, v in frk(P)]
STR = []
def ropek(p, KEY, off=2.4, K=None, R=1.2, r=1.42, m='krp', sm=5, ends=1):                                      # laid rope drawn on the bundle: KEY = [(q, x)]
    C = [np.array(q, float) for q in cr3([(q, x / 100, 0) for q, x in KEY], sm)] if len(KEY) > 2 else [np.array([q, x / 100, 0]) for q, x in KEY]; P = []
    for a, b in zip(C, C[1:]):
        n = max(1, int(abs(b[0] - a[0]) * 22) + 1)
        for i in range(n): q, x = a[0] + (b[0] - a[0]) * i / n, 100 * (a[1] + (b[1] - a[1]) * i / n); y, z = perk(q, x, off, K); P.append((x, y, z))
    q, x = C[-1][0], 100 * C[-1][1]; P.append((x, *perk(q, x, off, K))); lay3(p, P, R, r, m)
def lay3(p, P, R=1.2, r=1.42, m='krp', st=6.4, pit=20.):                                                      # three strands laid round a path given in mm
    P = [np.array(q, float) for q in P]; D = [P[0]]
    for a, b in zip(P, P[1:]): n = max(1, int(np.linalg.norm(b - a) / st + .5)); D += [a + (b - a) * (i + 1) / n for i in range(n)]
    D = np.array(D); T = np.gradient(D, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; N_ = np.cross(T[0], [0, 0, 1.] if abs(T[0][2]) < .8 else [1., 0, 0]); L = 0; S3 = [[], [], []]
    for i in range(len(D)):
        N_ = N_ - T[i] * (N_ @ T[i]); N_ /= np.linalg.norm(N_) + 1e-9; B_ = np.cross(T[i], N_); L += np.linalg.norm(D[i] - D[i - 1]) if i else 0
        for k in range(3): t = 2 * math.pi * (k / 3 + L / pit); S3[k].append(tuple(D[i] + R * (N_ * math.cos(t) + B_ * math.sin(t))))
    p.append(tubes(S3, r, M[m], 4))
def cloth(p, KEY, off, m, th=1.3, nx=7, wr=.55, fr_=(), sd=1, K=None, sg=0):                                        # strap lying on the bundle: KEY = [(q, xa, xb)], soft folds along its run, frayed ends
    R_ = random.Random(sd); f1, f2 = R_.uniform(0, 6), R_.uniform(0, 6); Q = []
    for a, b in zip(KEY, KEY[1:]): n = max(2, int(abs(b[0] - a[0]) * 11)); Q += [tuple(a[k] + (b[k] - a[k]) * i / n for k in range(3)) for i in range(n)]
    Q.append(KEY[-1]); V = []; L = len(Q)
    for lay_ in (th, 0):
        for i, (q, a, b) in enumerate(Q):
            for j in range(nx + 1):
                t = j / nx; e = .25 * math.sin(i * .9 + f1) * (t in (0, 1)); x = a + (b - a) * t + e; w = wr * (math.sin(t * 9 + i * .35 + f1) + .6 * math.sin(t * 17 - i * .5 + f2)); y, z = perk(q, x, off + max(0, wr * 1.6 + w) * math.sin(math.pi * min(1, max(0, t))) ** .5 + lay_ + (sg * math.sin(math.pi * (q - .85) / 1.3) * (.75 + .5 * math.sin(3.1 * t + f1)) if .85 < q < 2.15 else 0), K); V.append((x, y, z))
    n = nx + 1; o_ = L * n; F = []
    for i in range(L - 1):
        for j in range(nx): a = i * n + j; F += [(a, a + 1, a + n + 1, a + n), (o_ + a, o_ + a + n, o_ + a + n + 1, o_ + a + 1)]
        for j in (0, nx): a = i * n + j; F.append((a, a + n, o_ + a + n, o_ + a))
    for i in (0, L - 1): F += [(i * n + j, i * n + j + 1, o_ + i * n + j + 1, o_ + i * n + j) for j in range(nx)]
    o = mat(_mesh('cl', [tuple(at3(*v)) for v in V], F, M[m]), M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); p.append(rl(o))
    H = []
    CD = []
    for i0, i1, side, ln_ in fr_:                                                                             # loose threads standing off an edge: q range, edge (-1/1), length
        CD.append([])
        for i, (q, a, b) in enumerate(Q[:-1]):
            if not i0 <= q <= i1: continue
            for k in range(3): qq = q + (Q[i + 1][0] - q) * k / 3; x = a if side < 0 else b; sgn = 1 if (x > (a + b) / 2) else -1; l_ = ln_ * R_.uniform(.5, 1.2); H.append([(x + sgn * l_ * t, *perk(qq + R_.uniform(-.012, .012) * t * 2, x, off + (.8 if t > 0 else .7) + .7 * t, K)) for t in (-1.3 / l_, .5, 1)]); CD[-1].append(H[-1][0])
    if H: p.append(tubes([c for c in CD if len(c) > 1], .75, M[m], 5))
    if H: p.append(tubes(H, .42, M[m], 3))
def strip3(p, C, w, m, th=1.3, tw=None, face=0):                                                                      # hanging strap in free air: centre path (x, y, z), width along y
    C = [tuple(q) for q in cr3(C, 6)]; V = []
    for i, c in enumerate(C):
        a, b = np.array(C[max(0, i - 1)]), np.array(C[min(len(C) - 1, i + 1)]); t = (b - a) / (np.linalg.norm(b - a) + 1e-9); n = np.array([-t[2], 0, t[0]]); W_ = w if not callable(w) else w(i / (len(C) - 1)); e = np.array(tw or (0, 1, 0), float)
        for s, h in ((-1, 0), (0, .9), (1, 0), (1, th), (0, th + .9), (-1, th)): e_ = n * -face + e * math.sqrt(1 - face * face) if face else e; h_ = np.cross(t, e_) if face else n; V.append(np.array(c) + e_ * s * W_ + h_ * h)
    F = [(i * 6 + j, i * 6 + (j + 1) % 6, (i + 1) * 6 + (j + 1) % 6, (i + 1) * 6 + j) for i in range(len(C) - 1) for j in range(6)] + [tuple(range(6)), tuple((len(C) - 1) * 6 + j for j in range(6))[::-1]]
    o = mat(_mesh('st', [tuple(at3(*v)) for v in V], F, M[m]), M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); p.append(rl(o))
def hsk(P): return P + [(-y, z) for y, z in P[::-1]]

def build_barrel():
    p = []; zc = 0; u = 183
    t = rl(axl((0, 0, -.6), (-1, 0, 0), [(0, 10), (0, 17.4), (1.5, 19.6), (4, 20.2), (100, 20.2), (103, 19), (103, 12), (60, 12), (60, 10), (0, 10)], M['kst'], 56))
    SL = lambda a, b, v: [(a, v - 1.6), (a, v + 1.6), (b, v + 1.6), (b, v - 1.6)]
    t = cpk(t, SL(107, 122, 275.5), 16.4, 'kkk', 1.2); t = cpk(t, SL(144, 160, 275.8), 16.4, 'kkk', 1.2); p.append(t)
    UB = [(93.6, 236), (95.6, 232.4), (172, 232), (178, 235), (181, 238), (181, 243), (172, 242), (152, 247.4), (148.4, 251), (148, 264), (94, 264)]
    LB = [(94, 287), (147, 287), (148, 296), (152, 299.6), (174, 307), (181, 311), (178, 315.4), (172, 319), (96, 321.4), (94, 318.4)]
    for q, sg in ((UB, 1), (LB, -1)):
        o = rnd(cut(sol(q, 15, 'kst', .01), axl((5, 0, 0), (-1, 0, 0), [(0, 0), (0, 15), (120, 15), (120, 0)], M['kkk'], 40)), 1.5); vv = (240.6, 245, 249.4, 253.8, 258.2) if sg > 0 else (289, 293.6, 300.2, 304.6, 309, 313)
        C = [yp(spk([(95, v - .75), (95, v + .75), (124, v + .75), (124, v - .75)]), *((13.4, 40) if s > 0 else (-40, -13.4)), M['kkk']) for v in vv for s in (1, -1)]; o = cut(o, *C)
        v = 257 if sg > 0 else 292.4; o = cpk(o, SL(126, 141, v), 12.6, 'kkk', .8); p.append(o)
    p += [sol([(125, 230.4), (160, 230.4), (160, 234), (125, 234)], 8, 'kst', .5), sol([(126, 317), (161, 317), (161, 320.4), (126, 320.4)], 8, 'kst', .5)]
    for zr, va, e in ((38.8, 0, 251), (-38.4, 1, 255)):                                                         # two thin guide rods with sleeves
        a = Xk(176); p.append(rl(axl((a, 0, zr), (-1, 0, 0), [(0, 0), (0, 5.4), (2, 6), (7, 6), (8.6, 4.4), (8.6, 0)], M['kbr'], 28))); p.append(rl(axl((a, 0, zr), (-1, 0, 0), [(0, 0), (0, 3.7), (a - Xk(272), 3.7), (a - Xk(272), 0)], M['kst'], 24)))
        p.append(rl(axl((Xk(e), 0, zr), (-1, 0, 0), [(0, 0), (0, 4.4), (1.2, 5.4), (9 if not va else 20, 5.4), (9 if not va else 20, 0)], M['kst'], 28)))
    p.append(rl(axl((Xk(178), 0, 0), (-1, 0, 0), [(0, 0), (0, 13), (3, 13.2), (76, 13.2), (76, 16.4), (78, 18.6), (90, 18.6), (96, 15), (100, 12.4), (-Xk(909) + Xk(178), 12.4), (-Xk(909) + Xk(178), 0)], M['kbr'], 44)))
    p += [sol([(260, 235), (274, 234), (274, 262), (260, 262)], 14.5, 'kst', 1.6), sol([(258, 298), (274, 298), (274, 314), (258, 312.6)], 11, 'kdk', 1.2)]
    return join('Barrel', p)

def plank(zt, zb, sd, u0=268, u1=909):                                                                        # hewn timber: chamfered section that wanders a little every hand's breadth
    R_ = random.Random(sd); ST = []; a, b = Xk(u0), Xk(u1); n = 30
    for i in range(n + 1):
        x = a + (b - a) * i / n; T_, B_ = zt(x), zb(x); j = lambda k=.55: R_.uniform(-k, k); e = 2.6 if i in (0, n) else 0; w = w0(x) - .2
        H = [(9, T_ - e + j(.3)), (w - 6.4 + j(), T_ - .8 - e + j(.4)), (w - 1.4 + j(.5) - e, T_ - 6 + j()), (w + j(.5) - e, T_ - 11 + j()), (w + .2 + j(.5) - e, B_ + 10 + j()), (w - 1.2 + j(.5) - e, B_ + 4 + j()), (w - 5 + j(), B_ + e + j(.3)), (9, B_ + e + j(.3))]
        F_ = [(9, T_ - e)] + [(y + j(.3), z + j(.3)) for y, z in H[1:-1]] + [(9, B_ + e)]; ST.append((x, H + [(-y, z) for y, z in F_[::-1]]))
    return loftk(ST, 'kwd', 1)
GAP = lambda x: 14.
def build_wood():
    p = []; up = plank(lambda x: pz(x)[0], lambda x: 13.6, 5); lo = plank(lambda x: -3.2, lambda x: pz(x)[1], 9)
    SLT = [(738, 262), (741, 254), (748, 250), (850, 250), (855, 255), (856, 264), (855, 275), (850, 279), (748, 279), (741, 274)]
    up = cpk(up, SLT, 11, 'kwk', 2); lo = cpk(lo, SLT, 11, 'kwk', 2); R_ = random.Random(3)
    T1, T2 = tree(up), tree(lo)
    for T, lo_v, hi_v, k in ((T1, 232, 256, 46), (T2, 278, 303, 42)):                                          # splits, grain and knife nicks
        for _ in range(k):
            u, v, l_ = R_.uniform(276, 890), R_.uniform(lo_v, hi_v), R_.uniform(9, 52); w_ = R_.uniform(.4, 1.3); L = [(u + l_ * t, v - l_ * .014 * t + R_.uniform(-.7, .7)) for t in (0, .3, .65, 1)]; L = [(a, b) for a, b in L if a < 900 and not (734 < a < 860 and 246 < b < 283)]
            if len(L) > 1: poly_(p, T, pj(L, 25), R_.choice((1, 1, -1)), M['kwk'], w_ * .8, .12, 3)
    p += [up, lo]; a, b = Xk(270), Xk(906); zt = pz(-400)[0]
    for u0, u1 in ((272, 330), (333, 560), (563, 905)): p.append(bev(yp([(Xk(u0), pz(Xk(u0))[0] - 2), (Xk(u0), pz(Xk(u0))[0] + 1.9), (Xk(u1), pz(Xk(u1))[0] + 1.9), (Xk(u1), pz(Xk(u1))[0] - 2)], -6.2, 6.2, M['kst']), .6))
    for u in (300, 352, 420, 540, 600, 720, 880): p.append(rl(axl((Xk(u), 0, pz(Xk(u))[0] + 1.6), (0, 0, 1), [(0, 0), (0, 3), (.9, 2.6), (.9, 0)], M['kdk'], 20)))
    for s in (1, -1):                                                                                           # steel tube lying in the milled slot
        L = Xk(741) - Xk(853); p.append(rl(axl((Xk(741), s * 14.2, 8.6), (-1, 0, 0), [(0, 0), (0, 5), (3, 8.4), (8, 9.8), (L - 12, 9.8), (L - 10, 10.6), (L - 4, 9.6), (L, 5), (L, 0)], M['kbr'], 36)))
    # scope arm: long tube over the planks that sweeps up into the front ring
    zt = 64.2; C = [(Xk(690), 0, zt), (Xk(800), 0, zt - .2), (Xk(872), 0, zt), (Xk(886), 0, zt + 3), (Xk(896), 0, zt + 10), (Xk(901), 0, zt + 19)]
    p.append(rl(tubes([cr3(C, 6)], 9.8, M['kst'], 28))); p.append(bevel(tidy(cut(xprism(hs([(10.6, zt + 10.6), (10.6, zt - 10.6)]), Xk(690) + 1.5, Xk(709), M['kst']), xprism(hs([(7.4, zt + 7.4), (7.4, zt - 7.4)]), Xk(696), Xk(690) + 8, M['kkk']))), 3.0, 3, 30)); p.append(axl((Xk(690) + .8, 0, zt), (-1, 0, 0), [(0, 0), (0, 7.6), (4, 7.6), (4, 0)], M['kkk'], 28))
    p.append(rl(axl((Xk(878), 0, zt), (-1, 0, 0), [(0, 9.6), (.3, 10.3), (2, 10.3), (2.3, 9.6), (0, 9.6)], M['kdk'], 32))); p += [rl(axl((Xk(704), s * 10, zt - 2), (0, s, 0), [(0, 0), (0, 1.8), (.9, 1.5), (.9, 0)], M['kkk'], 14)) for s in (1, -1)]
    for u in (700, 890): p.append(sol([(u - 5, 214), (u + 5, 214), (u + 5, 225), (u - 5, 225)], 6, 'kdk', .8))
    # under tube with a square cap, leather sleeve, pipe elbow
    zu = Zk(780, 324); p.append(bev(xprism(hsk([(9.4, zu + 10), (9.4, zu - 10)]), Xk(711), Xk(880), M['kdk']), 2.0)); p.append(bev(xprism(hsk([(11, zu + 11.4), (11, zu - 10.6)]), Xk(692.5), Xk(711), M['kst']), 2.2))
    p += [sol([(u - 5, 303), (u + 5, 303), (u + 5, 317), (u - 5, 317)], 7, 'kdk', .8) for u in (716, 745, 868)]
    ze = Zk(880, 318); E_ = [(Xk(866), 0, ze), (Xk(876), 0, ze), (Xk(886), 0, ze - 2), (Xk(895), 0, ze - 9), (Xk(899), 0, ze - 21), (Xk(899.5), 0, ze - 36), (Xk(899.5), 0, Zk(900, 383))]
    p.append(rl(tubes([cr3(E_, 6)], 12.6, M['kst'], 28)))
    for a, d in (((Xk(867), 0, ze), (-1, 0, 0)), ((Xk(899.5), 0, Zk(900, 341)), (0, 0, -1))): p.append(rl(axl(a, d, [(0, 12), (.3, 13.7), (3, 13.7), (3.3, 12), (0, 12)], M['kdk'], 36)))
    p.append(rl(axl((Xk(899.5), 0, Zk(900, 383) + 1), (0, 0, -1), [(0, 0), (0, 12.6), (1.6, 11.6), (1.6, 8), (0, 8), (0, 0)], M['kdk'], 32)))
    FL = [(749.6, 335), (749.6, 285), (752.6, 277), (759, 272), (768, 270.6), (785, 271.4), (800, 274), (818, 280), (836, 287.6), (852, 295.6), (864, 304), (870, 314), (870, 331)]
    for s in (1, -1): q = yp(spk(FL), min(s * 27.4, s * 30.4), max(s * 27.4, s * 30.4), M['klg']); p.append(rnd(q, 1.1))
    p.append(sol([(749.6, 331), (870, 327), (870, 331), (749.6, 335)], 29.6, 'klg', 1.0))
    TF = tmp_(yp(spk(FL), -30.4, 30.4, M['klg'])); IN = [(753, 331), (753.4, 286), (756, 279.6), (761, 275.6), (769, 274.4), (785, 275), (799, 277.6), (817, 283.4), (835, 291), (850, 299), (861, 306.6), (866.4, 315), (866.6, 327)]
    for a, b in zip(IN, IN[1:]): ln(p, TF, pj([a, b], 30.4), M['kwk'], .9, .1, 5)
    for u, v in ((763.6, 277.4), (788, 276), (850.6, 320), (843, 283)): ds(p, u, v, 30, [(0, 2.2), (0, 4.4), (.9, 4.1), (1.1, 3), (.4, 2.2), (0, 2.2)], 'kst', (1, -1), 20); ds(p, u, v, 29.9, [(0, 0), (0, 2.3), (.6, 2.3), (.6, 0)], 'kkk', (1, -1), 14)
    return join('Wood', p)

def build_wraps():
    p = []
    G, O_ = 'kbg', 'kbo'; k = lambda *L: [(q, Xk(a), Xk(b)) for q, a, b in L]
    B = [(k((-.9, 352, 402), (0, 350, 398), (.25, 348.6, 388), (.5, 347.4, 374), (.8, 346.6, 361), (1, 346, 354), (1.9, 303, 342)), 1.0, G, ()),
         (k((.55, 432, 452), (.7, 410, 451), (.85, 385, 446), (1, 362, 430), (1.95, 356, 420)), 1.7, O_, ((.55, 1.0, -1, 5),)),
         (k((-.9, 466, 517), (-.02, 462, 516), (.12, 467, 508), (.3, 469, 492), (.46, 471, 477)), 1.2, O_, ((-.9, .1, -1, 5),)),
         (k((-.9, 517, 566), (0, 515, 562), (.2, 508, 553), (.45, 496, 544), (.7, 484, 543), (.9, 470, 535), (1, 462, 528), (1.9, 440, 520)), 1.9, G, ((.05, .9, 1, 6),)),
         (k((-.9, 624, 652), (0, 620, 645), (.2, 611, 640), (.45, 598, 633), (.7, 590, 627), (.9, 585, 620), (1.0, 582, 616), (1.5, 566, 606)), 3.2, O_, ()),
         (k((-.9, 642, 678), (0, 641, 677), (.25, 650, 678), (.5, 652, 676), (.75, 642, 668), (1, 616, 660), (1.9, 612, 655)), 1.4, G, ((1.0, 1.6, 1, 4),)),
         (k((.02, 720, 758), (.2, 712, 747), (.45, 703, 738), (.7, 694, 731), (.9, 680, 722), (1, 660, 714), (1.9, 656, 712)), 2.6, O_, ((.05, 1.0, 1, 7),))]
    q3 = lambda *L: [(3 - q, Xk(1413.5 - a), Xk(1413.5 - b)) for q, a, b in L]
    B += [(q3((0, 1014, 1062), (.3, 1028, 1063), (.6, 1046, 1066), (.9, 1059, 1067), (1, 1062, 1068)), 1.0, G, ()),
          (q3((0, 853, 898), (.25, 868, 907), (.5, 880, 920), (.75, 900, 934), (1, 925, 962), (1.1, 930, 975)), 1.8, G, ((2.3, 2.9, -1, 5),)),
          (q3((0, 896, 948), (.15, 908, 947), (.35, 926, 944), (.45, 936, 942)), 1.2, O_, ((2.8, 3, 1, 5),)),
          (q3((.42, 962, 976), (.65, 972, 1014), (.85, 992, 1036), (1, 1000, 1056)), 1.6, O_, ()),
          (q3((.6, 1078, 1086), (.8, 1080, 1100), (1, 1080, 1114)), 1.5, G, ()),
          (q3((0, 734, 768), (.25, 742, 766), (.5, 750, 764), (.7, 756, 763)), 1.2, G, ()),
          (q3((0, 764, 790), (.25, 766, 792), (.5, 770, 798), (.75, 780, 808), (1, 796, 822)), 3.0, O_, ())]
    for i, (K, off, m, f) in enumerate(B): cloth(p, K, off, m, fr_=f, sd=i + 1, sg={0: 9, 1: 14, 3: 12, 5: 6, 6: 4}.get(i, 0))
    # the big hanging loop of the olive strap, crossing under the stock wood
    zb = pz(Xk(580))[1]; p0 = [(Xk(603), 25, zb + 9), (Xk(597), 23, zb - 2), (Xk(585), 19, zb - 12), (Xk(570), 15, zb - 17.5), (Xk(554), 11, zb - 15), (Xk(541), 7, zb - 6), (Xk(532), 2, zb + 2)]; strip3(p, p0, lambda t: 15.5 - 4 * t, O_, face=.93)
    # strap end tied over the scope arm
    KT = lambda x: (75.6, 45., 11.6, 9.); cloth(p, [(-1.2, Xk(724), Xk(761)), (0, Xk(721), Xk(759)), (.5, Xk(720), Xk(756))], .4, O_, fr_=((-1.2, .5, -1, 6), (-1.2, .5, 1, 7)), sd=31, K=KT)
    KT2 = lambda x: (72., 30., 23., 15.); cloth(p, [(.05, Xk(721), Xk(757)), (.5, Xk(716), Xk(751)), (.95, Xk(711), Xk(746))], .3, O_, sd=32, K=KT2); cloth(p, [(2.05, Xk(730), Xk(760)), (2.5, Xk(725), Xk(758)), (2.95, Xk(722), Xk(757))], .3, O_, sd=33, K=KT2)
    # rope lashing, near side then far side
    N_ = [[(274, 227), (290, 250), (301, 268)], [(278, 279), (277, 300), (278, 315)], [(285, 314), (310, 303), (326, 296)], [(346, 224), (343.6, 250), (344, 290), (347, 314)], [(351, 224), (349, 250), (349, 290), (352, 314)], [(349, 234), (372, 262), (400, 290), (432, 311)], [(454, 224), (463, 246), (473, 262)], [(495, 222), (485, 242), (473, 262), (468, 280), (466, 304)], [(464, 240), (478, 262), (510, 283), (552, 297)], [(566, 223), (565, 245), (558, 272), (549, 306)], [(567, 238), (600, 251), (631, 264)], [(637, 223), (633, 240), (631, 264), (638, 290), (641, 306)], [(631, 264), (660, 257), (690, 253), (725, 234), (758, 221)], [(684, 223), (688, 250), (686, 285), (685, 305)], [(729, 288), (744, 276), (752, 272)], [(785, 238), (815, 225), (850, 220)], [(884, 260), (875, 292), (868, 305)]]
    F_ = [[(1135, 510), (1134, 541)], [(1082, 452), (1084, 483), (1100, 497), (1130, 496), (1148, 491)], [(1085, 520), (1110, 538), (1130, 541)], [(1064, 452), (1068, 540)], [(1059, 452), (1063, 540)], [(1060, 467), (1040, 487), (1010, 520), (985, 541)], [(955, 452), (948, 474), (940, 490)], [(912, 452), (925, 470), (940, 490), (900, 508), (865, 526)], [(842, 452), (852, 495), (869, 538)], [(760, 465), (768, 505), (778, 538)], [(786, 448), (752, 474), (736, 505), (728, 538)], [(726, 452), (728, 490), (727, 538)], [(722, 452), (724, 500), (740, 538)], [(690, 452), (668, 461), (648, 470)]]
    ex = lambda K, i: ([(K[0][0] - .5, K[0][1] - 2)] if K[0][0] < .06 else []) + K + ([(K[-1][0] + .5, K[-1][1] + 4)] if K[-1][0] > .9 else [])
    for i, L in enumerate(N_): ropek(p, ex(nq(L), i), 4.4 + (i % 3) * .6)
    for i, L in enumerate(F_): K = [(3 - q, x) for q, x in ex([(3 - q, x) for q, x in fq(L)], i)]; ropek(p, K, 4.4 + (i % 3) * .6)
    TW = [(Xk(250), 27, Zk(250, 255)), (Xk(262), 27, Zk(262, 260)), (Xk(280), 28.4, Zk(280, 264)), (Xk(303), 30, Zk(303, 269))]; lay3(p, cr3(TW, 5), .9, 1.1); TW2 = [(a, -b, c) for a, b, c in TW]; lay3(p, cr3(TW2, 5), .9, 1.1)
    # long cord from the scope arm across the leather sleeve, both sides
    for s in (1, -1):
        lay3(p, cr3([(Xk(858), 0, 76.6), (Xk(856.6), s * 9, 74), (Xk(853), s * 21, 54), (Xk(846), s * 29.6, Zk(846, 240)), (Xk(836), s * 32.8, Zk(836, 285)), (Xk(822), s * 33.4, Zk(822, 310)), (Xk(804), s * 32.8, Zk(804, 331)), (Xk(801), s * 24, Zk(801, 336)), (Xk(800), 0, Zk(800, 336.6))], 6))
        lay3(p, cr3([(Xk(772), s * 14, 57), (Xk(780), s * 27, Zk(780, 226)), (Xk(785), s * 30, Zk(785, 255)), (Xk(788), s * 32.4, Zk(788, 277)), (Xk(788), s * 28, Zk(788, 281))], 5)); lay3(p, cr3([(Xk(766), s * 29, Zk(766, 246)), (Xk(764.6), s * 32, Zk(764, 264)), (Xk(763.6), s * 32.2, Zk(763.6, 278))], 5))
        lay3(p, cr3([(Xk(847), s * 30, Zk(847, 281)), (Xk(851), s * 32.4, Zk(851, 300)), (Xk(851), s * 32.4, Zk(851, 321))], 5)); lay3(p, cr3([(Xk(820), s * 32.8, Zk(820, 314)), (Xk(842), s * 32.8, Zk(842, 303)), (Xk(866), s * 30, Zk(866, 300))], 5))
    # hose clamps: copper band, slots, worm screw housing
    for u, w_, v0 in ((331.6, 8.6, 289), (459, 8.8, 292), (652, 6.6, 262)):
        x0, x1 = Xk(u - w_), Xk(u + w_); off = 3.9; cloth(p, [(0, x0, x1), (1, x0, x1), (2, x0, x1), (3, x0, x1), (4, x0, x1)], off, 'kcu', th=1.7, nx=2, wr=0.)
        for s in (1, -1):
            v = v0
            while v < 311: zz = Zk(u, v); y = w0(Xk(u)) + off + 1.7; p.append(rnd(yp([(x0 - 3.4, zz - .8), (x0 - 3.4, zz + .8), (x1 + 3.4, zz + .8), (x1 + 3.4, zz - .8)], min(s * (y - 1), s * (y + .28)), max(s * (y - 1), s * (y + .28)), M['kkk']), .2)); v += 3.3
            if u > 600: continue
            y = w0(Xk(u)) + off + 1; za, zb_ = Zk(u, 264), Zk(u, 285); p.append(rl(axl((Xk(u), s * (y + 4), za), (0, 0, -1), [(0, 0), (0, 6), (1.6, 7.8), (za - zb_ - 1.6, 7.8), (za - zb_, 6), (za - zb_, 0)], M['kcs'], 32))); p.append(rnd(yp([(x0, za - 2), (x1, za - 2), (x1, zb_ + 2), (x0, zb_ + 2)], min(s * (y - 2), s * (y + 3.4)), max(s * (y - 2), s * (y + 3.4)), M['kcu']), .8))
            q = rl(axl((Xk(u), s * (y + 4), za + 11), (0, 0, -1), [(0, 0), (0, 3.4), (1, 4.4), (5, 4.4), (5, 3), (12, 3), (12, 0)], M['kcu'], 6)); p.append(q)
    return join('Wraps', p)

def cap_(p, u, v, r, m, rim, s=1, y=27.4):                                                                    # crimped bottle cap
    x, z = Xk(u), Zk(u, v); n = 21; P = []
    for i in range(n * 2): a = 2 * math.pi * i / (n * 2); q = r * (1 + .038 * (1 if i % 2 else -1)); P.append((x + q * math.cos(a), z + q * math.sin(a)))
    p.append(bev(yp(P, min(s * (y - 3), s * (y + 1.6)), max(s * (y - 3), s * (y + 1.6)), M[rim]), .5)); p.append(rl(axl((x, s * (y + 1), z), (0, s, 0), [(0, 0), (0, r * .93), (1.6, r * .86), (2.0, r * .8), (1.8, r * .74), (1.8, 0)], M[m], 40))); return x, s * (y + 2.8), z
def build_trinkets():
    p = []; R_ = random.Random(4)
    def tx(t, c, h, m, tilt=.0, dz=0, w=None): p.append(wt(t, (c[0], c[1] + .05, c[2] + dz), (-math.cos(tilt), 0, math.sin(tilt)), (math.sin(tilt), 0, math.cos(tilt)), h, M[m], .22, 1.0))
    c = cap_(p, 769, 234, 13.2, 'kr2', 'kr1'); p.append(rl(axl((c[0], c[1] - .3, c[2]), (0, 1, 0), [(0, 6.6), (0, 8), (.6, 8), (.6, 6.6), (0, 6.6)], M['kr1'], 32))); tx('Q', c, 7.5, 'kr1', .2)
    c = cap_(p, 833, 230, 14.6, 'kr1', 'kr1'); p.append(rl(mat(yp([(c[0] + 12.2 * math.cos(a), c[2] + 12.2 * math.sin(a)) for a in np.linspace(.35, math.pi + .1, 18)], c[1] - .6, c[1] + .15, M['kcr']), M['kcr']))); tx('MALLARD', c, 3.6, 'kr1', .2, 3.4)
    c = cap_(p, 874.6, 239, 16.4, 'kbl', 'kbl'); MO = [(c[0] + 14 * math.cos(a), c[2] + 14 * math.sin(a)) for a in np.linspace(math.radians(195), math.radians(340), 22)] + [(c[0] + 13.2 * math.cos(a) + 0, c[2] + 5.6 + 14.4 * math.sin(a)) for a in np.linspace(math.radians(332), math.radians(200), 20)]; p.append(yp(MO, c[1] - .6, c[1] + .15, M['kyl'])); tx('NIGHT', c, 5, 'kcr', .25, 5.4); tx('POND', c, 5, 'kcr', .25, -.8)
    c = cap_(p, 888.6, 283, 16.6, 'krd', 'krd'); tx('REEDS', c, 4.6, 'kcr', -.12, 5.6); tx('BITTER', c, 4.6, 'kcr', -.12, -.4); tx('BREW', c, 4.6, 'kcr', -.12, -6.4)
    c = cap_(p, 769, 308, 17, 'kbn', 'kbn', y=31.4); tx('DECOY', c, 6.4, 'kcr', .12, 2.4); tx('No.9', c, 4.4, 'kcr', .12, -5.6)
    p.append(rl(axl((c[0], c[1] - .3, c[2]), (0, 1, 0), [(0, 12.4), (0, 13.2), (.5, 13.2), (.5, 12.4), (0, 12.4)], M['kcr'], 40)))
    def tag(u, v, h, w, tilt, y, L, s=1, m='ktg'):                                                             # stamped dog tag with a rolled rim
        x, z = Xk(u), Zk(u, v); r = w * .5; P = [(r * math.cos(a), h - r + r * math.sin(a)) for a in np.linspace(0, math.pi, 13)] + [(-r + r * .62 * (1 - math.cos(a)), -h + r * .62 * (1 - math.sin(a))) for a in np.linspace(0, math.pi / 2, 6)] + [(r - r * .62 * (1 - math.cos(a)), -h + r * .62 * (1 - math.sin(a))) for a in np.linspace(math.pi / 2, 0, 6)]
        ct, st = math.cos(tilt), math.sin(tilt); tr = lambda P, k=1: [(x + k * (a * ct + b * st), z + k * (b * ct - a * st)) for a, b in P]; hx, hz = tr([(0, h - 4.4)])[0]
        o = yp(tr(P), min(s * y, s * (y + 1.7)), max(s * y, s * (y + 1.7)), M[m]); o = cut(o, axl((hx, s * (y - 5), hz), (0, s, 0), [(0, 0), (0, 1.9), (12, 1.9), (12, 0)], M['kkk'], 16)); p.append(bev(o, .35))
        p.append(tubes([[(a, s * (y + 1.7), b) for a, b in tr(P + P[:2], .94)]], .55, M[m], 6))
        for i, t in enumerate(L):
            c_ = tr([((i - (len(L) - 1) / 2) * -7.2, -2.4)])[0]; ex, ez = (s * st, 0, ct), (s * ct, 0, -st * 1.); p.append(wt(t, (c_[0], s * (y + 1.75), c_[1]), (-st, 0, -ct), (-ct * s, 0, st * s), 5.0, M['kkk'], .16, 1.0))
        return hx, s * (y + 1), hz
    a = tag(514.4, 259.6, 23, 29, -.05, 31.4, ['QUACKERS', 'O NEG']); b = tag(651.6, 251, 21, 28.4, 0, 34, ['DUCK', '1 2 3 4']); d = tag(641, 329, 26, 23, 0, 3, ['HUNTA', 'SWAMP 9'], m='kbr')
    def chain(L): Q = [np.array(q) for q in cr3(L, 8)]; p.append(tubes([[tuple(q) for q in Q]], .45, M['kst'], 4)); D = [Q[0]]; [D.append(q) for q in Q if np.linalg.norm(q - D[-1]) > 3.2]; p.extend(rl(axl((q[0], q[1] - 1.1, q[2]), (0, 1, 0), [(0, 0), (.35, .8), (1.1, 1.15), (1.85, .8), (2.2, 0)], M['kst'], 5)) for q in D)
    chain([a, (a[0] + 1, a[1] + .6, a[2] + 6), (Xk(515), 31, Zk(516, 228)), (Xk(516), 20, 55.4), (Xk(520), 0, 57), (Xk(517), -20, 55), (Xk(515), -26.5, 40)]); chain([b, (b[0], b[1] + .4, b[2] + 5), (Xk(650), 30, 49), (Xk(650), 16, 57), (Xk(652), 0, 57.6)])
    p.append(rl(axl((Xk(641), 0, pz(Xk(641))[1] - 6.6), (0, 0, 1), [(0, 0), (0, 3), (9, 3), (9, 0)], M['kst'], 16))); p.append(tubes([[(Xk(641) + 5 * math.sin(t), 3.8, d[2] + 3.4 + 4.6 * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 20)]], .8, M['kst'], 6)); p.append(rl(axl((Xk(641), 1.6, d[2]), (0, 1, 0), [(0, 0), (0, 1.8), (5, 1.8), (5, 0)], M['kst'], 14))); p.append(sol([(632, 306), (650, 306), (648, 316), (634, 316)], 9, 'kdk', 1))
    return join('Trinkets', p)

RY = 20.5
def build_receiver():
    p = []; S1 = hsk([(9, 0), (RY - 5, -1), (RY - .8, -6.5), (RY, -14), (RY, -78)])
    UP = [(913, 219), (1003, 219), (1040, 219), (1052, 221), (1096, 225), (1100, 229), (1110, 252), (1122, 262), (1126, 268), (1126, 284), (1121, 288.4), (1078, 290), (1077, 311), (1072, 311), (1069, 301), (1062, 294.6), (1053, 292.8), (1044, 294), (1037, 299), (1032, 312), (1005.6, 312.4), (1003, 292), (913, 292)]
    o = yp(spk(UP), -RY, RY, M['kst']); zt = Zk(1000, 219); o = cut(o, xprism(hsk([(7, zt + .5), (14.6, zt - 1), (19.6, zt - 8), (20.5, zt - 15), (20.5, -140), (-1, -140)])[:5] + [(-y, z) for y, z in [(20.5, -140), (20.5, zt - 15), (19.6, zt - 8), (14.6, zt - 1), (7, zt + .5)]], Xk(900), Xk(1140), M['kst']), op='INTERSECT')
    p.append(sol([(912, 289), (1004, 289), (1004, 306), (912, 306)], 17, 'kdk', .6))
    EP = frk([(410, 459), (490, 459), (490, 475), (410, 475)]); o = cpk(o, EP, 15, 'kkk', 2.4, (-1,)); o = cpk(o, [(1010, 252), (1100, 252), (1100, 268), (1010, 268)], 17.6, 'kdk', 2, (1,)); p.append(rnd(o, .9)); T = tree(p[-1])
    # the big front plate that carries the scope arm
    P = spk([(908.4, 152), (914, 152), (914, 384.6), (908.4, 384.6)]); q = yp(P, -40, 40, M['kst']); z0, z1, z2 = Zk(911, 384.6), Zk(911, 219), Zk(911, 152); q = cut(q, xprism(hsk([(9, z2), (13, z2 - 6), (14, z1 + 2), (22, z1 - 8), (25, z1 - 20), (25, z0 + 20), (21, z0)]), Xk(900), Xk(920), M['kst']), op='INTERSECT'); p.append(bev(q, .8))
    p.append(sol([(903, 214), (909, 214), (909, 300), (903, 306)], 22, 'kdk', 1))
    # painted side plates, standing proud with their own seams
    plk(p, [(915.6, 231.6), (969.6, 231.6), (970.2, 263), (970.2, 283), (949, 284), (949, 298.6), (915.6, 298.6)], RY - 1, RY + 2.2, 'kbt', .7, .8); plk(p, [(971.8, 263), (1009, 263), (1009, 291), (971.8, 291)], RY - 1, RY + 1.2, 'kst', .6); plk(p, [(951, 285.6), (970.4, 285.6), (970.4, 291), (951, 291)], RY - 1, RY + 1.2, 'kst', .5)
    plk(p, [(972, 247.6), (1016, 247.6), (1016, 261), (972, 261)], RY - 1, RY + .9, 'kdk', .5, S=(1,)); plk(p, [(914, 219.6), (992, 219.6), (992, 224), (914, 224)], 14, RY + 1.0, 'kst', .6); plk(p, [(914, 225.4), (974, 225.4), (974, 230), (914, 230)], RY - 3, RY + 1.6, 'kst', .6)
    plk(p, [(1004.6, 276), (1022, 276), (1024, 280), (1022, 309), (1006, 309)], RY - 1, RY + 3, 'kst', 1.0, 1); plk(p, [(1007.4, 293.4), (1019, 293.4), (1018, 307), (1008.4, 307)], RY, RY + 4.4, 'kdk', .8, 1); plk(p, frk([(395, 503), (500, 503), (500, 519), (395, 519)]), RY - 1, RY + 1.8, 'kdk', .7, S=(-1,)); plk(p, frk([(408, 456), (493, 456), (493, 459), (408, 459)]), RY - 1, RY + 1.6, 'kst', .4, S=(-1,)); plk(p, frk([(412, 461), (486, 461), (486, 472.4), (412, 472.4)]), 14, 17, 'kst', .6, S=(-1,))
    # round receiver tube along the rear shoulder
    zz = Zk(1050, 243.6); L = Xk(1008) - Xk(1104); p += [rl(axl((Xk(1008), s * 13.4, zz), (-1, 0, 0), [(0, 0), (0, 6), (2, 8.4), (L - 2, 8.4), (L, 7), (L, 0)], M['kst'], 36)) for s in (1, -1)]; plk(p, [(1062, 231), (1096, 232), (1096, 235.4), (1062, 235)], 15, RY + .6, 'kdk', .5); plk(p, [(1077, 230.6), (1086, 230.6), (1086, 235), (1077, 235)], 17, RY + 2, 'kst', .8, 1.6)
    # top rail, scope rear block, side box and its wires
    zt = Zk(980, 216.4); p.append(bev(xprism(hsk([(8.6, zt + 1.6), (10.4, zt), (10.4, zt - 2.2), (7.4, zt - 4.6), (7.4, zt - 9)]), Xk(915), Xk(1075), M['kdk']), .4)); p += [bx(Xk(a) + 1.6, Xk(a) - 1.6, -11, 11, zt - 1.2, zt + 2.4, M['kkk'], .2) if 0 else rnd(yp([(Xk(a) + 1.5, zt + .4), (Xk(a) - 1.5, zt + .4), (Xk(a) - 1.5, zt + 1.75), (Xk(a) + 1.5, zt + 1.75)], -8.7, 8.7, M['kkk']), .1) for a in np.arange(922, 1002, 8.8)]
    b = sol([(1005.6, 190), (1033, 190), (1034.6, 198), (1030, 200), (1034, 203), (1049, 214), (1050, 219), (1005.6, 219)], 11, 'kdk', 1.2); p.append(b); plk(p, [(1010, 201), (1032, 201), (1032, 212), (1010, 212)], 10, 14.6, 'kst', .9, 1); plk(p, [(1014, 203.6), (1026, 203.6), (1026, 209.6), (1014, 209.6)], 14, 14.9, 'kcu', .3); ds(p, 1036, 209, 10.4, [(0, 0), (0, 4), (2.6, 3.4), (2.6, 0)], 'kst', (1, -1))
    plk(p, [(993, 212.4), (1033, 213.4), (1033, 236), (1030, 238), (994, 237.6)], 15, 31, 'kdk', 1.5, 1.6, (1,)); ds(p, 1015, 225.4, 30, [(0, 0), (0, 6.2), (1.2, 6.2), (1.2, 5.2), (.9, 5), (1.6, 4.4), (1.6, 0)], 'kbr'); ds(p, 1026, 233.4, 30, [(0, 0), (0, 3), (1.4, 2.6), (1.4, 1.2), (.8, 0)], 'kcu')
    for i, W in enumerate(([(1031, 225), (1040, 225.4), (1048, 224), (1055, 219.6), (1064, 217), (1074, 218), (1083, 222.6), (1095, 230)], [(1031, 233.4), (1042, 233.6), (1051, 230), (1059, 223.6), (1066, 222), (1077, 224), (1086, 229), (1097, 234)])): L = [(Xk(u), 25.4 + 1.5 * math.sin(k) if k < 6 else 22.5 - (k - 6) * 1.5, Zk(u, v)) for k, (u, v) in enumerate(W)]; lay3(p, cr3(L, 6), 1.1, 1.3); lay3(p, [(a, -b + 2, c) for a, b, c in cr3(L, 6)][16:], 1.1, 1.3)
    p.append(rl(axl((Xk(1097), 22.5, Zk(1097, 233)), (0, 1, 0), [(0, 0), (0, 3.6), (1.6, 3), (1.6, 0)], M['kst'], 18)))
    # controls
    ds(p, 1050.6, 286.6, RY - .4, [(0, 0), (0, 3), (1.4, 2.6), (1.4, 0)], 'kst', (1, -1)); ds(p, 1086, 285, RY - .4, [(0, 0), (0, 5), (3, 4.4), (3, 0)], 'kst'); plk(p, [(1078, 282.6), (1096, 283), (1097, 287.6), (1079, 288)], RY - 1, RY + 3.4, 'kst', 1.0, 1.4)
    x, z = Xk(1413.5 - 368.6), Zk(1045, 490 - 226.5); p.append(rl(axl((x, -(RY - 1), z), (0, -1, 0), [(0, 0), (0, 8), (3, 8), (4, 6.4), (8, 6.4), (10, 8), (13, 7), (14, 4), (14, 0)], M['kst'], 32))); plk(p, frk([(361, 497), (375, 497), (373, 516), (364, 516)]), RY - 1, RY + 3, 'kst', 1, 1, (-1,))
    for u, v in ((980, 254), (1003.6, 254), (984, 283), (1000, 283), (920, 294.6), (944, 294.6), (965, 288.4)): ds(p, u, v, RY + .4, [(0, 0), (0, 2.5), (1.9, 2.2), (1.9, .9), (1.3, 0)], 'kst', (1, -1), 18)
    plk(p, [(976, 226.6), (990.6, 226.6), (990.6, 244.6), (976, 244.6)], RY - 2, RY + .8, 'kst', .5, .6); plk(p, [(1018, 262), (1068, 262), (1068, 270), (1018, 270)], RY - 2, RY + 1, 'kst', .6)
    p.append(rnd(yp(spk([(1060, 307.4), (1099, 308.8), (1099, 310.4), (1060, 309.6)]), -17, 17, M['kst']), .5))
    # hand-painted name: thick strokes laid on the plates, with drips and brush gaps
    TP = tree(join('tp_', [mat(o_.copy(), o_.data.materials[0]) if 0 else o_ for o_ in [yp(spk([(915.6, 231.6), (970, 231.6), (970, 284), (949, 284), (949, 298), (915.6, 298)]), 0, RY + 2.2, M['kdk']), yp(spk([(970, 262), (1009, 262), (1009, 291), (970, 291)]), 0, RY + 1.2, M['kdk']), yp(spk([(970, 231), (1016, 231), (1016, 262), (970, 262)]), 0, RY + .9, M['kdk'])]])); bpy.data.objects.remove(bpy.data.objects['tp_']); R_ = random.Random(8)
    LT = [[(918, 236.6), (921, 257)], [(917.6, 237.4), (925, 238.4), (930, 243), (931, 249.6), (927, 255), (920, 257.4)], [(935.6, 237), (937, 248), (941, 254.4), (946, 254), (949, 247), (950, 236)], [(964.6, 236), (958, 235.6), (953.6, 240), (953, 248), (956, 254.4), (962, 255.4), (966, 253)], [(973.6, 239), (974, 256)], [(984, 236), (975, 247), (984.6, 254)], [(920.4, 266), (920.6, 287)], [(934, 264.6), (934.6, 285)], [(921, 275.4), (934, 274.6)], [(939, 264.4), (939.6, 278), (943, 284.4), (948.6, 283), (951, 274), (951, 264)], [(956.6, 285), (956, 265), (967, 283), (968, 263)], [(973.6, 265.4), (989, 263.4)], [(981, 264.6), (981.6, 284.6)], [(991.4, 284), (998.6, 262), (1006.6, 283.4)], [(994, 277), (1003.6, 276)], [(914.6, 233), (930, 232.8), (969.6, 233)], [(969, 233), (969.4, 262)]]
    for i, L in enumerate(LT):
        L = [(Xk(u), Zk(u, v)) for u, v in (cr_(L, 4) if len(L) > 3 and i != 10 else L)]; wd = 2.75 if i < 15 else 1.0
        for a, b in zip(L, L[1:]): poly_(p, TP, [tuple(CAM.proj(a[0], RY + 2, a[1])[:2]), tuple(CAM.proj(b[0], RY + 2, b[1])[:2])], 1, M['kcr'], wd * 1.0 * R_.uniform(.88, 1.1), .3, 5)
        for a in L: Y_ = TPy(a); p.append(axl((a[0], Y_ - .2, a[1]), (0, 1, 0), [(0, 0), (0, wd * .53), (.44, wd * .5), (.44, 0)], M['kcr'], 10))
    return join('Receiver', p)
def TPy(a): u = -1; return RY + (2.2 if a[0] > Xk(970) else (1.2 if a[1] < Zk(985, 262) else .9))
def build_bolt():                                                                                             # turned wood charging handle on its steel rod
    p = []; z = Zk(1070, 263.4); y = 33.
    p.append(rnd(yp(spk([(1008.6, 255.6), (1034, 255.6), (1034, 262), (1008.6, 262)]), 17, 26, M['kst']), .8)); p.append(rl(axl((Xk(1030), 27, Zk(1040, 261)), (-1, 0, 0), [(0, 0), (0, 3.4), (16, 3.4), (16, 0)], M['kst'], 20))); p.append(rnd(yp(spk([(1034, 257), (1040, 257), (1040, 266), (1034, 266)]), 20, 36, M['kst']), 1.0))
    L = 18.; p.append(rl(axl((Xk(1040), y, z), (-1, 0, 0), [(0, 0), (0, 10), (1.6, 13), (7, 13.4), (8, 12), (8, 0)], M['kst'], 40))); p.append(rl(axl((Xk(1040) - 7.6, y, z), (-1, 0, 0), [(0, 0), (0, 12.2), (5, 13.6), (22, 14.6), (42, 14.4), (58, 13.0), (58, 0)], M['kwg'], 40))); p.append(rl(axl((Xk(1040) - 65, y, z), (-1, 0, 0), [(0, 0), (0, 13.2), (7, 13.0), (8, 12), (13, 11.6), (L, 9), (L, 0)], M['kst'], 40)))
    return join('Bolt', p)
def build_trigger():
    o = sol([(1047.6, 292), (1060.6, 292), (1061, 306), (1060.6, 318), (1055, 326), (1051, 326.6), (1049.6, 323), (1052, 315), (1052, 304)], 3.8, 'kdk', 1.2, 1); return join('Trigger', [o])
def build_grip():
    p = []; G = [(1074.0, 287), (1125.0, 286), (1127.1, 291), (1121.5, 296), (1114.8, 298.6), (1111.9, 304), (1113.0, 312), (1118.9, 322.6), (1127.8, 332), (1135.3, 338), (1150.4, 339), (1155.1, 343), (1155.5, 364), (1152.5, 371.4), (1112.1, 378), (1107.5, 364), (1101.5, 346), (1094.1, 336), (1087.8, 332.4), (1079.8, 332)]
    g = bevel(tidy(yp(rcm(spk(G), 3), -12.6, 12.6, M['kwg'])), 5.0, 4, 40); p.append(g); p.append(sol([(1110.5, 376.4), (1154.1, 369.6), (1152.1, 377), (1147.5, 379.6), (1114.5, 384.6), (1112.1, 383)], 12.2, 'kdk', 1.6)); p.append(sol([(1075.0, 288), (1081.0, 288), (1084.1, 324), (1079.7, 324)], 6, 'kdk', 1))
    T = tree(g); R_ = random.Random(6)
    for _ in range(7): u, v = R_.uniform(1096.5, 1140), R_.uniform(296, 368); ln(p, T, pj([(u, v), (u + 3, v + 2 + R_.uniform(-1, 1)), (u + 6, v + 3)], 15), M['kwk'], R_.uniform(.4, .9), .1, 3)
    for u, v in ((1107.9, 322), (1135.5, 366)): ds(p, u, v, 11.6, [(0, 0), (0, 3.4), (1.4, 3), (1.6, 1), (1, 0)], 'kdk', (1, -1), 20)
    return join('Grip', p)
def build_mag():
    p = []; o = sol([(916, 303), (1001.6, 301), (1001.6, 382), (916, 384)], 18.6, 'kmg', .01); o = cpk(o, [(963.6, 290), (973.6, 290), (973.6, 395), (963.6, 395)], 15.2, 'kbr'); p.append(rnd(o, 1.8)); T = tree(p[-1])
    plk(p, [(919, 306.6), (961, 305.4), (961, 380), (919, 381)], 17.6, 19.8, 'kmg', .9, 1.4); plk(p, [(975.6, 304.6), (998.6, 304), (998.6, 379), (975.6, 379.6)], 17.6, 19.8, 'kmg', .9, 1.4); plk(p, [(965.4, 303), (967.4, 303), (967.4, 382), (965.4, 382)], 14.6, 17.8, 'kdk', .5); plk(p, [(970, 303), (972, 303), (972, 382), (970, 382)], 14.6, 17.8, 'kdk', .5)
    r = sol([(1002.6, 312), (1014, 312), (1015, 318), (1019, 324), (1027, 327.4), (1033, 330), (1037.4, 338), (1038, 380), (1002.6, 381)], 15.6, 'kmg', 1.6, 1); p.append(r); p.append(sol([(1005, 370.6), (1039, 370), (1039, 380.6), (1005, 381.6)], 17.4, 'kst', 1.4))
    for s in (1, -1): C = [(Xk(1013), s * 18, Zk(1013, 343)), (Xk(1019), s * 18.4, Zk(1019, 338)), (Xk(1027), s * 18, Zk(1027, 331.4)), (Xk(1034), s * 16, Zk(1034, 330)), (Xk(1043), s * 12, Zk(1043, 332.4))]; p.append(rl(tubes([cr3(C, 5)], 2.1, M['kst'], 10)))
    ds(p, 1013, 343, 14.6, [(0, 0), (0, 4.6), (5.6, 4.6), (6.6, 3.6), (6.6, 0)], 'kdk', (1, -1)); ds(p, 1029, 342, 14.8, [(0, 0), (0, 2), (1.4, 1.6), (1.4, 0)], 'kst', (1, -1), 14)
    R_ = random.Random(2)
    for _ in range(12): u, v = R_.uniform(922, 994), R_.uniform(310, 374); a = R_.uniform(-1, 1); ln(p, tmp2(p), pj([(u, v), (u + R_.uniform(3, 12), v + 6 * a)], 19.8), M['kst'], .5, .08, 2)
    return join('Mag', p)
def tmp2(p): return tree(p[1])
def stk(x):                                                                                                   # leather sleeve section: roof, belly, half width, corner radius
    u = np.interp(-x, [-Xk(1100), -Xk(1150), -Xk(1215), -Xk(1268)], [1100, 1150, 1215, 1268]); vt = np.interp(u, [1100, 1268], [222.4, 219.6]); vb = np.interp(u, [1100, 1150, 1200, 1268], [289, 289, 287, 281.6]); return Zk(u, vt) - 1.6, Zk(u, vb) + .6, 26.6, 20.
def ring_(x, off=0, n=6):
    a = [(q, perk(q, x, off, stk)) for q in (0, .025, .05, .075, .1, .5, .9, .925, .95, .975, 1)]; H = [b for _, b in a]; return H + [(-y, z) for y, z in H[::-1]]
def build_stock():
    p = []; xs = [Xk(u) for u in (1103, 1104.4, 1125, 1150, 1175, 1200, 1225, 1250, 1266, 1270.4, 1272.6)]; of = [-1.6, 0, .2, .3, 0, .3, .2, 0, 0, -1.6, -4.4]; o = loftk([(x, ring_(x, d)) for x, d in zip(xs, of)], 'klt'); p.append(o); T = tree(o)
    c = loftk([(Xk(1096), ring_(Xk(1100), .4)), (Xk(1096.6), ring_(Xk(1100), 1.8)), (Xk(1104), ring_(Xk(1104), 1.8)), (Xk(1105), ring_(Xk(1105), .4))], 'kbr'); sh_x = lambda o_: o_; p.append(c)
    BL = [(1117, 241.6), (1150, 241.4), (1186, 242), (1214, 245.6), (1238, 249.4), (1256, 253.4), (1269, 258.4), (1261, 263.6), (1247, 268.4), (1218, 275), (1190, 279.4), (1150, 280.4), (1117, 280.4)]; plk(p, BL, 24, 29.4, 'kst', 1.0); TB = tmp_(yp(spk(BL), -29.4, 29.4, M['kst']))
    ln(p, TB, pj([(1121, 245), (1186, 245.6), (1236, 252.4), (1258, 257.6)], 29.4), M['kdk'], .8, .1, 4); ln(p, TB, pj([(1121, 277), (1186, 276), (1240, 266), (1258, 260)], 29.4), M['kdk'], .8, .1, 4)
    plk(p, [(1112, 253), (1126, 253), (1126, 259.6), (1112, 259.6)], 27, 31, 'kdk', .8)
    for u, v in ((1156.4, 233.6), (1215, 232.6)): x, z = Xk(u), Zk(u, v); ds(p, u, v, 25.2, [(0, 0), (0, 4.4), (1.4, 4), (1.7, 3), (1.1, 2.4), (1.6, 1.8), (1.6, 0)], 'kst', (1, -1), 24)
    q = lambda u, v: max(-.02, min(1.02, (v - np.interp(u, [1100, 1268], [222.4, 219.6])) / (np.interp(u, [1100, 1150, 1200, 1268], [289, 289, 287, 281.6]) - np.interp(u, [1100, 1268], [222.4, 219.6]))))
    N_ = [[(1118, 220), (1132, 250), (1147, 289)], [(1168, 220), (1173, 250), (1168, 289)], [(1175, 220), (1177, 250), (1173, 289)], [(1182, 220), (1178, 250), (1180, 289)], [(1181, 220), (1187, 250), (1184, 289)], [(1182, 235), (1192, 258), (1206, 288)], [(1187, 233), (1204, 245), (1223, 261)], [(1241, 229), (1224, 259), (1211, 288)], [(1241, 229), (1247, 255), (1244, 284)], [(1267, 224), (1265, 236), (1257, 249)]]
    for i, L in enumerate(N_): K = [(q(u, v), Xk(u)) for u, v in L]; K = ([(K[0][0] - .5, K[0][1] - 1)] if K[0][0] < .05 else []) + K + ([(K[-1][0] + .5, K[-1][1] + 1)] if K[-1][0] > .93 else []); ropek(p, K, 4.4 + .6 * (i % 2), stk)
    F_ = [[(297, 448), (288, 480), (274, 515)], [(233, 447), (232, 480), (229, 515)], [(239, 447), (236, 480), (236, 515)], [(245, 447), (243, 480), (244, 515)], [(250, 447), (247, 480), (250, 515)], [(182, 455), (195, 485), (213, 515)], [(178, 456), (173, 485), (174, 511)], [(151, 455), (157, 476), (170, 494)]]
    for i, L in enumerate(F_): K = [(q(u, v), Xk(u)) for u, v in frk(L)]; K = ([(K[0][0] - .5, K[0][1])] if K[0][0] < .05 else []) + K + ([(K[-1][0] + .5, K[-1][1])] if K[-1][0] > .93 else []); ropek(p, [(3 - a, b) for a, b in K], 4.4 + .6 * (i % 2), stk)
    # buffer tube, neck block, strut and the bent steel butt plate
    zz = Zk(1278, 246); p.append(rl(axl((Xk(1268), 0, zz), (-1, 0, 0), [(0, 0), (0, 17), (3, 21), (Xk(1268) - Xk(1298), 21), (Xk(1268) - Xk(1298), 0)], M['kdk'], 44)))
    for u in (1275, 1279): p.append(rl(axl((Xk(u), 0, zz), (-1, 0, 0), [(0, 20), (.3, 22), (1.7, 22), (2, 20), (0, 20)], M['kst'], 44)))
    nk = sol([(1283.6, 212), (1296, 215), (1302, 218.6), (1303.4, 247), (1284.6, 248)], 17, 'kbt', 3.2); p.append(nk); p.append(sol([(1284.6, 249), (1301, 249), (1301, 284), (1284.6, 284)], 15.6, 'kdk', 1.4)); ds(p, 1293, 231, 16.6, [(0, 0), (0, 3.4), (1.2, 3), (1.2, 0)], 'kdk', (1, -1), 20)
    ST_ = [(1282, 268), (1300, 268), (1303, 300), (1306.4, 340), (1307, 366), (1304, 370.6), (1265, 371.4), (1258.6, 368), (1257.4, 365), (1258.6, 342), (1262, 335), (1279, 312), (1282, 304), (1282, 296), (1284, 282)]
    s_ = sol(ST_, 12.8, 'kbt', 2.0, 1.4); s_ = cpk(s_, [(1286, 292), (1296, 292), (1298, 330), (1284, 330)], 10.8, 'kdk', 1.6); p.append(s_); plk(p, [(1268, 360), (1305.6, 359.6), (1305.6, 366), (1268, 366.4)], 11.8, 14.4, 'kst', 1.0, 1); p.append(sol([(1260, 369), (1306, 367), (1305, 371), (1264, 372.4)], 11, 'kdk', .8))
    for t, v in (('SWAMP FED ARMS', 338), ('FEATHER DUTY  No 9', 344.6)):
        for s in (1, -1): p.append(wt(t, (Xk(1284), s * 12.82, Zk(1281, v)), (-s, 0, 0), (0, 0, 1), 3.7, M['kwn'], .16, .92))
    BP = [(1318, 212), (1322, 212.6), (1323, 216.6), (1314, 236), (1305.6, 256), (1304.6, 266), (1308, 285), (1314, 312), (1321, 350), (1325, 370), (1322.6, 374), (1318, 373.4), (1314, 368), (1311, 352), (1306, 325), (1299, 296), (1292.4, 274), (1291, 262), (1294, 251), (1302, 232), (1310.6, 216)]
    b = yp(cr_(spk(BP), 3, 1), -40, 40, M['kbt']); zt, zb = Zk(1320, 211), Zk(1320, 375); n_ = [(28.6 - 13 + 13 * math.sin(a), zt - 13 + 13 * math.cos(a)) for a in np.linspace(0, math.pi / 2, 7)] + [(29.2 - 9 + 9 * math.cos(a), zb + 9 - 9 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 6)]; b = cut(b, xprism(hsk(n_), Xk(1280), Xk(1340), M['kbt']), op='INTERSECT'); p.append(bevel(tidy(b), 1.5, 2, 30))
    for v, u in ((266, 1305), (339, 1319)): p.append(rl(axl((Xk(u) + 3.4, 0, Zk(u, v)), (-1, 0, 0), [(0, 0), (0, 5.4), (4.2, 5.4), (4.2, 3.4), (2.8, 3), (2.8, 0)], M['kdk'], 24)))
    p.append(sol([(1300, 258), (1312, 258), (1313, 274), (1300, 274)], 10, 'kdk', 1.2)); p.append(sol([(1303, 330), (1312, 330), (1314, 344), (1304, 344)], 8, 'kdk', 1))
    return join('Stock', p)
SZ_ = 106.6
_X0 = Xk
def build_scope():
    Xk = lambda u: _X0(u) - 4.5
    p = []; f = lambda u0, L, m, n=56: p.append(rl(axl((Xk(u0), 0, SZ_), (-1, 0, 0), [(Xk(u0) - Xk(u), r) for u, r in L], M[m], n)))
    f(893, [(893, 20), (893, 23.4), (895, 25.4), (908, 25.4), (908.6, 24), (912, 24), (912.6, 26.6), (950, 27.2), (952, 26), (988, 26), (1006, 26), (1007, 26.4), (1037, 26.8), (1040.6, 24.4), (1041, 21), (1032, 19), (1032, 17), (904, 17), (902, 18.8), (893, 20)], 'kst')
    f(953, [(953, 26), (953.6, 33.4), (955, 34.7), (973, 34.7), (975, 33), (976, 28), (986, 27.4), (986, 25), (953, 26)], 'kcs')
    f(899, [(899, 0), (899, 19.6), (900, 19.6), (900, 0)], 'kgl'); f(1033, [(1033, 0), (1033, 19.8), (1034, 19.8), (1034, 0)], 'kgl'); f(894.4, [(894.4, 18), (894, 20.4), (896, 20.4), (896, 18), (894.4, 18)], 'kst')
    n = 30; p += [rl(axl((Xk(988), 26.6 * math.cos(a), SZ_ + 26.6 * math.sin(a)), (-1, 0, 0), [(0, 0), (0, 1.3), (1.2, 1.9), (18.4, 1.9), (19.6, 1.3), (19.6, 0)], M['kdk'], 6)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    f(1034, [(1034, 26), (1034, 27.4), (1040, 26), (1040, 24), (1034, 26)], 'kcs'); f(1026, [(1026, 26), (1026, 27.3), (1027.4, 27.3), (1027.4, 26), (1026, 26)], 'kcu')
    # windowed copper ring, turret dome, clamp block
    for s in (1, -1): p.append(rnd(yp([(Xk(956), SZ_ + 6), (Xk(967), SZ_ + 6), (Xk(967), SZ_ - 6), (Xk(956), SZ_ - 6)], min(s * 30, s * 35.4), max(s * 30, s * 35.4), M['kkk']), .8)); p.append(rnd(yp([(Xk(957.4), SZ_ + 4.4), (Xk(965.6), SZ_ + 4.4), (Xk(965.6), SZ_ - 4.4), (Xk(957.4), SZ_ - 4.4)], min(s * 31, s * 35.9), max(s * 31, s * 35.9), M['kcu']), 1.0)); p.append(rl(axl((Xk(961), s * 28.6, SZ_ + 18.4), (0, s, .55), [(0, 0), (0, 2.6), (1.7, 2.6), (1.7, 0)], M['kkk'], 16)))
    for a in (0, 90, 180, 270): t = math.radians(a + 45); p.append(rl(axl((Xk(964), 33.8 * math.cos(t), SZ_ + 33.8 * math.sin(t)), (0, math.cos(t), math.sin(t)), [(0, 0), (0, 2.6), (1.6, 2.2), (1.6, 0)], M['kdk'], 16)))
    zt = SZ_ + 22; p.append(rl(axl((Xk(933), 0, zt), (0, 0, 1), [(0, 0), (0, 16.4), (4, 16), (8, 14), (10.6, 11.6), (11, 13), (15.6, 13), (16.6, 11.6), (16.6, 0)], M['kst'], 40))); p.append(rl(axl((Xk(933), 0, zt + 16.4), (0, 0, 1), [(0, 0), (0, 10.6), (.7, 10), (.7, 0)], M['kcu'], 32))); p += [rnd(hull3([(Xk(933) + r_ * math.cos(a + d), r_ * math.sin(a + d), zt + h) for r_ in (12.6, 13.6) for d in (-.05, .05) for h in (11.6, 15)], M['kdk']), .1) for a in np.linspace(0, 2 * math.pi, 26, endpoint=False)]
    p.append(sol([(900, 138), (914, 138), (914, 152), (900, 152)], 8.6, 'kst', 1.0)); p.append(rnd(hull3([(Xk(a), y, z) for a in (895, 908) for y, z in ((25, SZ_ - 1.6), (28.4, SZ_ - 1), (28.4, SZ_ - 5), (25, SZ_ - 5))], M['kst']), .5)); f(909.4, [(909.4, 23), (909.4, 26), (911, 26), (911, 23), (909.4, 23)], 'kkk')
    for s in (1, -1): p.append(rl(axl((Xk(1024.6), s * 24.8, SZ_ - 5), (0, s, -.2), [(0, 0), (0, 2.2), (2.2, 2.2), (2.2, 0)], M['kkk'], 14)))
    GLW.append(rl(axl((Xk(1031.6), 0, SZ_), (-1, 0, 0), [(0, 0), (0, .5), (3, .5), (3, 0)], M['cya'], 10)))
    return join('Scope', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('dkx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('zgr', '#69754f', '#596543', {'metal': 0.62, 'rough': 0.3, 'wear': '#c4bcae', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgd', '#454f33', '#38412a', {'metal': 0.6, 'rough': 0.32, 'wear': '#968a78', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgx', '#46513a', '#3b4530', {'metal': 0.5, 'rough': 0.4, 'edge': 0, 'scratch': 0.2, 'dirt': 0.4}), ('zrs', '#5c4c40', '#4d3f35', {'metal': 0.8, 'rough': 0.32, 'wear': '#b8aca0', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zrb', '#4c3328', '#3e2a20', {'metal': 0.66, 'rough': 0.38, 'wear': '#96806e', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zdk', '#312b27', '#26211e', {'metal': 0.72, 'rough': 0.36, 'wear': '#7c7066', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.4}), ('zbs', '#85827f', '#74716e', {'metal': 0.9, 'rough': 0.28, 'wear': '#cccac6', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zbn', '#5f5d5f', '#504e50', {'metal': 0.85, 'rough': 0.3, 'wear': '#b4aca4', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zcl', '#35373c', '#2b2d31', {'metal': 0.7, 'rough': 0.34, 'wear': '#7c7e84', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.4}), ('zwt', '#9a9691', '#85817c', {'metal': 0.85, 'rough': 0.34, 'wear': '#e0deda', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3}), ('zor', '#a86c2c', '#925c24', {'metal': 0.4, 'rough': 0.42, 'wear': '#d8a468', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.6}), ('zln', '#e2dac0', '#cfc7ac', {'metal': 0.1, 'rough': 0.5, 'edge': 0.3, 'scratch': 0.5, 'dirt': 0.4}), ('zrp', '#3b3627', '#302c1f', {'metal': 0, 'rough': 0.82, 'wear': '#7c745e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.5}), ('zr2', '#2b271b', '#221f15', {'metal': 0, 'rough': 0.85, 'wear': '#6a624e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.6}), ('zlc', '#70503a', '#5e4330', {'metal': 0.1, 'rough': 0.42, 'wear': '#bc8a62', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('zle', '#604632', '#503a29', {'metal': 0.1, 'rough': 0.42, 'wear': '#aa7450', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.5}), ('zco', '#8a5638', '#74482e', {'metal': 0.85, 'rough': 0.3, 'wear': '#c89470', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.4}), ('zwo', '#6d543b', '#594431', {'metal': 0, 'rough': 0.44, 'wear': '#c09468', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zw2', '#4e3422', '#3f2a1b', {'metal': 0, 'rough': 0.46, 'wear': '#84603f', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('zwg', '#574230', '#473626', {'metal': 0, 'rough': 0.4, 'wear': '#b88c5c', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zsv', '#a3a29b', '#918f88', {'metal': 0.9, 'rough': 0.28, 'wear': '#c8c7c0', 'edge': 0.2, 'scratch': 0.4, 'dirt': 0.4}), ('zbt', '#97895a', '#84774c', {'metal': 0.92, 'rough': 0.24, 'wear': '#ecdc98', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbx', '#7c6248', '#6a533c', {'metal': 0.8, 'rough': 0.34, 'wear': '#c0a88a', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbr', '#9a8454', '#847046', {'metal': 0.92, 'rough': 0.26, 'wear': '#e6d298', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.5}), ('zch', '#8c7f6c', '#786d5c', {'metal': 0.95, 'rough': 0.22, 'wear': '#d8cbb4', 'edge': 0, 'scratch': 0.2, 'dirt': 0.3}), ('ztg', '#a4a4a2', '#929290', {'metal': 0.95, 'rough': 0.22, 'wear': '#e4e4e0', 'edge': 0.7, 'scratch': 0.7, 'dirt': 0.3}), ('zt2', '#4e4a42', '#423e37', {'metal': 0.8, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.2, 'dirt': 0.3}), ('zpp', '#6c6b6c', '#5c5b5c', {'metal': 0.92, 'rough': 0.26, 'wear': '#cfd0d2', 'edge': 0.6, 'scratch': 0.6, 'dirt': 0.4}), ('zp2', '#5f5450', '#504642', {'metal': 0.88, 'rough': 0.3, 'wear': '#bcb2ac', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('zc1', '#b0282e', '#982228', {'metal': 0.45, 'rough': 0.26, 'wear': '#d8a8a4', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.2}), ('zc5', '#74242a', '#621e24', {'metal': 0.7, 'rough': 0.28, 'wear': '#a4525a', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.3}), ('zc2', '#3c7a3a', '#326830', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.2}), ('zc3', '#28327c', '#222a6a', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.1}), ('zc4', '#dfd2ac', '#ccc09a', {'metal': 0.3, 'rough': 0.32, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('zc6', '#b8a476', '#a49066', {'metal': 0.35, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('amk', '#0c0b0b', '#080808', {'metal': 0.3, 'rough': 0.5, 'wear': '#2a2a2a', 'edge': 0.2, 'scratch': 0.05}), ('ams', '#9c968c', '#888278', {'metal': 0.92, 'rough': 0.26, 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.3}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102700 + i, **k)
    for i, (n, a, b, k) in enumerate([('kst', '#94979a', '#84878a', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.95, 'rough': 0.27, 'wear': '#d4d6d8', 'edge': 0.8, 'scratch': 0.35}), ('kdk', '#54565a', '#4a4c50', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.92, 'rough': 0.32, 'wear': '#a0a2a4', 'edge': 0.8, 'scratch': 0.3}), ('kmg', '#8c908e', '#7c807e', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.92, 'rough': 0.3, 'wear': '#b4b6b4', 'edge': 0.9, 'scratch': 0.4}), ('kbt', '#7c7876', '#6a6664', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.95, 'rough': 0.3, 'wear': '#c4beb8', 'edge': 0.8, 'scratch': 0.4}), ('kbr', '#7a726c', '#645c56', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.95, 'rough': 0.3, 'wear': '#a89c90', 'edge': 0.7, 'scratch': 0.35}), ('kcu', '#74503f', '#644334', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.8, 'rough': 0.36, 'wear': '#d09a78', 'edge': 0.8, 'scratch': 0.2}), ('kcs', '#a49488', '#94867c', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.95, 'rough': 0.28, 'wear': '#e0b898', 'edge': 0.8, 'scratch': 0.3}), ('kwd', '#6e4e38', '#5a3e2c', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0, 'rough': 0.62, 'wear': '#b88c62', 'edge': 0.5, 'scratch': 0.1}), ('kwk', '#2a1a10', '#22150c', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0, 'rough': 0.8, 'edge': 0, 'scratch': 0}), ('kwg', '#6a4228', '#54321e', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0, 'rough': 0.36, 'wear': '#cc9458', 'edge': 0.4, 'scratch': 0.1}), ('kbg', '#706a4a', '#605a3c', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0, 'rough': 0.9, 'edge': 0, 'scratch': 0}), ('kbo', '#574b2c', '#483e22', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0, 'rough': 0.9, 'edge': 0, 'scratch': 0}), ('krp', '#7c6a46', '#665636', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0, 'rough': 0.88, 'edge': 0, 'scratch': 0}), ('klt', '#574238', '#46352c', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.05, 'rough': 0.42, 'wear': '#8a6a56', 'edge': 0.4, 'scratch': 0.15}), ('klg', '#3e3626', '#302a1e', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.05, 'rough': 0.45, 'wear': '#7a7050', 'edge': 0.5, 'scratch': 0.15}), ('kcr', '#d8d0b8', '#c8bea2', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0, 'rough': 0.6, 'edge': 0, 'scratch': 0.15}), ('kwn', '#a8aaa8', '#989a98', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.6, 'rough': 0.4, 'edge': 0, 'scratch': 0}), ('ktg', '#bcbcb8', '#acaca8', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 1.0, 'rough': 0.26, 'wear': '#ececea', 'edge': 0.5, 'scratch': 0.4}), ('kr1', '#b8483a', '#a43c30', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.5, 'rough': 0.3, 'wear': '#d8b0a0', 'edge': 0.7, 'scratch': 0.2}), ('kr2', '#d49a88', '#c48876', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.4, 'rough': 0.34, 'wear': '#ecd8cc', 'edge': 0.6, 'scratch': 0.2}), ('krd', '#a02430', '#8c1c28', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.5, 'rough': 0.28, 'wear': '#d8a0a0', 'edge': 0.7, 'scratch': 0.2}), ('kbl', '#4a5296', '#404884', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.5, 'rough': 0.28, 'wear': '#a8acd0', 'edge': 0.7, 'scratch': 0.2}), ('kyl', '#e4c450', '#d4b440', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.3, 'rough': 0.35, 'edge': 0, 'scratch': 0.1}), ('kbn', '#84392c', '#722e24', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.5, 'rough': 0.32, 'wear': '#c49a88', 'edge': 0.7, 'scratch': 0.3}), ('kkk', '#0b0b0c', '#08080a', {'dirt': 0.18, 'patch': 0.04, 'pits': 0.05, 'metal': 0.2, 'rough': 0.55, 'edge': 0, 'scratch': 0})]): M[n] = W_(n, a, b, 103400 + i, **k)
    [weave(n, 600,   .55, 1.35) for n in ('kbg', 'kbo')]; marble('kwd', [(.25, '#7a5a44'), (.45, '#ffffff'), (.6, '#a88468'), (.8, '#ffffff')], (9, 130, 130), .8, 1.5); marble('kwg', [(.25, '#a88870'), (.45, '#ffffff'), (.62, '#c8a488'), (.8, '#ffffff')], (26, 110, 50), .7, 1.4); [blotch(n, '#5a3a28', 26, .50, .72) for n in ('kst', 'kbr', 'kmg', 'kbt', 'kcs')]; [blotch(n, '#26221e', 60, .56, .74) for n in ('kst', 'kbr', 'kmg', 'kbt', 'kdk', 'klt', 'klg')]; M['kgl'] = simple('dkx_gl', '#0a1a12', rough=.04)
    paints(); energy('red', '#7a28ff', 1.0); GLB_.clear()
    energy('cya', '#ff4020', 1.4)
    energy('cyn', '#c070ff', 1.0); M['lens'] = simple('dkx_frs_gls', '#1c84e0', rough=.05); M['pane'] = simple('dkx_frs_pane', '#ecd0c0', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Wood', build_wood), ('Wraps', build_wraps), ('Trinkets', build_trinkets), ('Receiver', build_receiver), ('Bolt', build_bolt), ('Trigger', build_trigger), ('Grip', build_grip), ('Mag', build_mag), ('Stock', build_stock), ('Scope', build_scope)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('Glow2', GLB_), ('Glow3', GDR), ('OpticGlass', GPN), ('GlassTubes', GTB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'DUCK HUNTA', {}, {k_: v_ for k_, v_ in {'Trigger': at3(Xk(1054), 0, Zk(1054, 294)), 'Bolt': at3(Xk(1040), 33, Zk(1070, 263)), 'Mag': at3(Xk(960), 0, Zk(960, 303))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
