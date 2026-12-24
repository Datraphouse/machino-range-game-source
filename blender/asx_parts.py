# A.S.R storm sniper ray (game id asr, build id asx). Traced through its solved photo camera, on Rare Grade/A.S.R.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (lightning), GlowAlt (red aim dots); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'asx_vp.py'\""))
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

SZ = 64.7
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
SZ = 64.7
SZ = 64.7
def q2(u, v, y): a = V3(u, v, y); return (a[0], a[2])
def weave(n, light, scale):                                                                 # woven carbon that also reaches the bake
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ge = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, math.radians(20), 0); ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale; nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], ck.inputs['Vector'])
    vm = nt.nodes.new('ShaderNodeMix'); vm.data_type = 'RGBA'; nt.links.new(ck.outputs['Fac'], vm.inputs[0]); bc = pb_.inputs['Base Color']
    if bc.links: nt.links.new(bc.links[0].from_socket, vm.inputs[6])
    else: vm.inputs[6].default_value = tuple(bc.default_value)
    vm.inputs[7].default_value = (*[(int(light[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1); nt.links.new(vm.outputs[2], bc); BAKE[m.name]['color'] = vm.outputs[2]
def marble(n, cols, sc=(18, 18, 18), dist=1.6, k=2.6, det=4):                               # heat-tinted colour clouds multiplied into the worn paint, so edges and dirt still show; base paint must be mid grey
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ge = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = sc; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1; nz.inputs['Detail'].default_value = det; nz.inputs['Distortion'].default_value = dist
    nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs['Vector']); cr = nt.nodes.new('ShaderNodeValToRGB'); el = cr.color_ramp.elements; L = [(int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)) for _, c in cols]
    while len(el) < len(cols): el.new(.5)
    for e, (p_, _), c in zip(el, cols, L): e.position = p_; e.color = (*[(q / 255) ** 2.2 for q in c], 1)
    for e, (p_, _), c in zip(el, cols, L): e.position = p_; e.color = (*[(q / 255) ** 2.2 for q in c], 1)
    nt.links.new(nz.outputs[0], cr.inputs[0]); bc = pb_.inputs['Base Color']; mu = nt.nodes.new('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs[0], mu.inputs[0])
    if bc.links: nt.links.new(bc.links[0].from_socket, mu.inputs[1])
    else: mu.inputs[1].default_value = tuple(bc.default_value)[:3]
    s_ = nt.nodes.new('ShaderNodeVectorMath'); s_.operation = 'SCALE'; s_.inputs['Scale'].default_value = k; nt.links.new(mu.outputs[0], s_.inputs[0]); nt.links.new(s_.outputs[0], bc); BAKE[m.name]['color'] = s_.outputs[0]
def paints():
    pu = [(.34, '#131228'), (.42, '#27265a'), (.48, '#51407e'), (.53, '#2f3f86'), (.585, '#94694e'), (.66, '#43335e')]
    marble('asm', pu, (12, 12, 15), .8, 2.6, 2); marble('asn', [(.3, '#17162f'), (.5, '#28274f'), (.66, '#3a3462')], (9, 9, 14), .6, 2.6, 2); marble('asq', [(.36, '#1f1d42'), (.45, '#3b3676'), (.51, '#8672b2'), (.565, '#99705f'), (.62, '#3f4a92'), (.7, '#2c2858')], (7, 7, 16), .6, 2.6, 2)
    marble('asx', [(.40, '#05071a'), (.47, '#16215c'), (.515, '#3a86dc'), (.54, '#c4f0ff'), (.565, '#3a62c8'), (.62, '#0c0d2a')], (26, 110, 130), .9, 3.4, 5); marble('asi', [(.32, '#6488c8'), (.45, '#93b9e6'), (.55, '#cbe6fa'), (.66, '#86ace0')], (40, 40, 40), 1.6)
    marble('asv', [(.40, '#06090f'), (.52, '#0f2028'), (.6, '#2a2050'), (.7, '#8a48a0')], (30, 30, 30), .6); [weave(n, c, 430) for n, c in (('asc', '#34363a'), ('asd', '#2c2e31'))]
SW = lambda z: 26 - max(0, z - 5.4) * .597 if z > 0 else 26 - max(0, -9 - z) * .612         # suppressor wall: half width at a height
def scr(p, L, T, m, w=.5, h=.3, s_=(1, -1)):                                                # engraved scroll line through photo points
    C = spl_(L, 5)
    for a, b in zip(C, C[1:]):
        for s in s_: addp(p, lnC(T, [a, b], s, m, w, h, 3))
def spiral(u, v, r, a0, turns, d=1, n=10): return [(u + r * (1 - i / n * .82) * math.cos(a0 + d * i / n * turns * 6.283), v + r * (1 - i / n * .82) * math.sin(a0 + d * i / n * turns * 6.283)) for i in range(n + 1)]
def totem(p, T, u0, v0, w, h, m, lw=.45, lean=-.09):                                        # own ornament: mirrored spirals round a centre stem
    q = lambda a, b: (u0 + a * w, v0 + b * h + a * w * lean); k = min(w, h * .4)
    for sg in (-1, 1):
        for b, r, tt, d in ((-.33, .5, .9, 1), (0, .42, 1.0, -1), (.33, .5, .9, 1)):
            for bb, rr in ((-.17, .3), (.17, .3)): c = q(sg * .2, bb); scr(p, spiral(c[0], c[1], k * rr * .5, 0 if sg < 0 else math.pi, .8, -sg, 6), T, m, lw * .8) if b == 0 else None
            c = q(sg * .27, b); scr(p, spiral(c[0], c[1], k * r * .5, 0 if sg > 0 else math.pi, tt, d * sg, 8), T, m, lw)
        scr(p, [q(0, -.48), q(sg * .42, -.4), q(sg * .47, -.15), q(sg * .1, 0), q(sg * .47, .15), q(sg * .42, .4), q(0, .48)], T, m, lw)
def cab(L, y0, y1, r, m):                                                                   # cable through photo points, sinking from depth y0 to y1
    C = spl_(L, 6); n = len(C) - 1; f = lambda i: y0 + (y1 - y0) * (i / n) ** 1.4; return [one([(q[0], s * q[1], q[2]) for q in [V3(u, v, f(i)) for i, (u, v) in enumerate(C)]], r, m, 12) for s in (1, -1)]
def build_brake():                                                                          # brass suppressor: six facets, slanted windows and chevron slots over a plasma core, black mouth ring
    B, H, K, D = M['asb'], M['ase'], M['ask'], M['asz']; p = []
    sec = lambda e=0: [(0, -31.4 + e), (12.3 - e * .5, -31.4 + e), (26 - e, -9), (26 - e, 5.4), (10 - e * .5, 32.3 - e), (0, 32.3 - e)]
    o = ploft([(-3, sec(1.2)), (-4.4, sec()), (-235, sec()), (-243.4, [(0, -28.4), (10.6, -28.4), (26, -9.6), (26, 5), (9.4, 29.4), (0, 29.4)])], B, 0); o = cut(o, ploft([(30, sec(4.6)), (-290, sec(4.6))], D, 0)); p.append(ploft([(-3.6, sec(4)), (-10, sec(4))], B, 0)); p.append(ploft([(-229, sec(4)), (-242, [(0, -25), (10, -25), (23, -9.6), (23, 5), (9, 26), (0, 26)])], B, 0))
    W = lambda P: [(lambda q: (q[0], q[2]))(on_(u, v, SW)) for u, v in P]
    UP = [[(123, 423.6), (142.4, 391), (188, 388.4), (171, 420)], [(213, 416), (230, 383), (273, 380), (259, 412.4)], [(299, 405.6), (313, 376.4), (353.6, 372.4), (340, 402.4)], [(375, 398), (390, 370), (400, 396)], [(127, 462), (176, 459), (186, 471), (148, 477.6)], [(216, 453), (260, 450), (270, 461), (236, 467.6)], [(300, 443), (341, 439), (352, 451), (317, 457.6)], [(380, 434), (401, 431), (394, 449)]]
    CH = [[(116, 394), (122, 393), (125, 398), (100, 439), (92, 450), (98, 460), (126, 477), (125, 480), (119, 480), (79, 451), (88, 438)], [(203, 388), (210, 386), (214, 391), (190, 430), (185.6, 440), (217, 468), (215, 471), (208, 470), (172, 438), (176, 430)], [(289, 379), (295, 377), (298, 381), (280, 416), (273, 430), (300, 457), (298, 461), (291, 461), (257, 428), (262, 417)], [(369, 372), (375, 370), (378, 374), (361, 408), (358, 418), (379, 448), (377, 451), (371, 450), (341, 421), (346, 411)]]
    UP = [rcq(P, 2.2, 3) for P in UP]; T0 = tree(o)
    for P in UP + CH: o = cut(o, yprism(tri(W(P)), 1, 70, D), yprism(tri(W(P)), -70, -1, D))
    o = bevel(tidy(o), .6, 1, 24); p.append(o)
    for P in UP + CH:
        c = (sum(a for a, _ in P) / len(P), sum(b for _, b in P) / len(P)); ln(p, T0, P + P[:1], H if P in UP else M['asa'], .6 if P in UP else .5, .2)
        if P in UP: ln(p, T0, [(c[0] + (a - c[0]) * 1.17 + (1.2 if a > c[0] else -1.2), c[1] + (b - c[1]) * 1.2 + (1 if b > c[1] else -1)) for a, b in P + P[:1]], M['asa'], .5, .14)
    for a, b in ((55, 392), (420, 359), (437, 410.4)): ln(p, T0, [(a, b), (a + 13, b - 1.4)], K, 2.2, .1)
    ln(p, T0, [(62, 494), (75, 492)], H, 1.6, .2); ln(p, T0, [(423, 451.4), (435, 450)], H, 1.6, .2); ln(p, T0, [(60, 438.8), (440, 399.4)], H, .8, .15); ln(p, T0, [(48, 386.6), (425, 354.2)], H, .8, .15); ln(p, T0, [(62, 431), (72, 429.8)], M['asa'], .5, .1)
    hp_ = [(420 + 15.6 * math.cos(a), 383 + 15 * math.sin(a)) for a in [k * 2 * math.pi / 7 - 1.4 for k in range(8)]]; ln(p, T0, hp_, M['asa'], .7, .18); ln(p, T0, [(420 + (a - 420) * .8, 383 + (b - 383) * .8) for a, b in hp_], M['asa'], .4, .18)
    scr(p, [(410, 385), (415, 379), (421, 377.6), (427, 379), (431, 383), (426, 387.6), (420, 389), (414, 388), (410, 385)], T0, M['asa'], .6, .2); scr(p, [(417, 383), (420, 380), (423.6, 383), (420, 386), (417, 383)], T0, M['asa'], .8, .2); ln(p, T0, [(420, 377), (420, 370)], M['asa'], .5, .18); ln(p, T0, [(413, 390), (420, 396), (427, 388.6)], M['asa'], .5, .18)
    p.append(lx(0, 0, [(-11, 0), (-11, 19), (-60, 18.4), (-120, 19), (-180, 18.4), (-227, 19), (-227, 0)], M['asx'], 40))
    p.append(xprism([(-3, -28), (3, -28), (3, 27.4), (-3, 27.4)], -13, -227, D))
    for i, (x0, a0) in enumerate(((-24, .3), (-70, 1.2), (-110, -.2), (-150, .9), (-190, .1))):
        for s in (1, -1): GLW.extend([one([(x0 - 34 * t, s * 19.3 * math.cos(a0 + dj + .5 * math.sin(t * 5 + i)), 19.3 * math.sin(a0 + dj + .5 * math.sin(t * 5 + i))) for t in [k / 12 for k in range(13)]], w_, M['cya'], 5) for dj, w_ in ((0, .7), (-.7, .45))])
    for z, y in ((-23, 11), (15, -14)): p += [lx(s * y, z, [(-20, 0), (-20, 1.9), (-222, 1.9), (-222, 0)], M['asi'], 10) for s in (1, -1)]
    p.append(lx(0, 0, [(-3.4, 12.8), (3.0, 12.8), (3.8, 14), (3.8, 19.5), (1.4, 23.4), (-6, 24.4), (-6, 12.8)], K, 64)); p.append(lx(0, 0, [(-5, 0), (-5, 13), (-5.6, 13), (-5.6, 0)], D, 40))
    p += [txs('VANTA', (56, 381.8), (80, 380), 4, 1, M['asa'], 3, 1)] if 0 else []
    return J('Brake', [q for q in p if q])
def build_barrel():                                                                         # tapered collar, barrel, clamp block with top tab, gas tube and knurled brass knob
    G, L, K, B = M['asg'], M['asl'], M['ask'], M['asb']; p = []
    p.append(lx(0, 0, [(-236, 0), (-236, 21), (-262, 21.4), (-266, 20), (-275, 14.4), (-278, 13), (-278, 0)], G, 56)); p.append(lx(0, 0, [(-268, 0), (-268, 19), (-271, 17.6), (-271, 0)], K, 48))
    p.append(lx(0, 0, [(-274, 0), (-274, 10.4), (-284, 10.4), (-285, 11.6), (-289, 11.6), (-290, 10.6), (-290, 0)], L, 48)); p.append(lx(0, 0, [(-290, 0), (-290, 12.4), (-307, 12.4), (-308, 11.2), (-320, 11.2), (-321, 0)], L, 48)); p.append(lx(0, 0, [(-318, 0), (-318, 8.7), (-338, 8.7), (-341, 10.6), (-348, 11.8), (-360, 11.8), (-360, 0)], L, 48))
    p.append(pb([(490, 366), (495, 363.4), (515, 363), (518, 365), (518, 380), (490, 382)], 4.6, G, 1.4)); p.append(pb([(511, 398), (540, 395), (540, 440), (511, 444)], 7.6, G, 2.0)); p.append(pb([(499, 400), (512, 399), (512, 416), (499, 417)], 5, K, 1))
    z = -27.6; p.append(lx(0, z, [(-296, 0), (-296, 9.2), (-319, 9.6), (-320, 8.6), (-338, 8.6), (-344, 10), (-360, 10.4), (-360, 0)], L, 40)); p.append(lx(0, z, [(-270, 0), (-271, 5), (-274, 8), (-279, 9), (-282, 9), (-283, 0)], B, 40)); p.append(lx(0, z, [(-282, 0), (-282, 9.6), (-296, 9.6), (-296, 0)], K, 40))
    V, F = [], []
    for i in range(40):
        for j in range(5):
            a = (i + .5 * (j % 2)) * math.pi / 20; c, s = math.cos(a), math.sin(a); x = -284 - j * 2.6; k = len(V); d = math.pi / 20 * .48; r = 9.5
            V += [tuple(at3(*q)) for q in ((x + 1.3, r * c, z + r * s), (x, r * math.cos(a + d), z + r * math.sin(a + d)), (x - 1.3, r * c, z + r * s), (x, r * math.cos(a - d), z + r * math.sin(a - d)), (x, 10.4 * c, z + 10.4 * s))]; F += [(k, k + 1, k + 4), (k + 1, k + 2, k + 4), (k + 2, k + 3, k + 4), (k + 3, k, k + 4)]
    o = mat(_mesh('kn', V, F, L), L); p.append(o); return J('Barrel', [q for q in p if q])
def build_cap():                                                                            # cast front cap: eight sided, stepped towards the barrel
    G, D, K = M['asg'], M['ask'], M['asz']; p = []
    f = lambda w, t, b, c: [(0, b), (w - c, b), (w, b + c * 1.1), (w, t - c * 1.1), (w - c, t), (0, t)]
    p.append(ploft([(-343, f(12, 12, -41, 6)), (-347, f(16.6, 16.4, -46.6, 8)), (-353, f(20.6, 21, -53, 10)), (-356, f(24.6, 24, -57, 10)), (-362, f(25, 24.4, -57.6, 10))], G, 1.0)); T = tree(p[0])
    p.append(ploft([(-357, f(25.6, 24.8, -57.8, 9)), (-364, f(26.4, 25, -58, 9)), (-368, f(26.4, 25, -58, 9))], M['ash'], .8)); p += [dsc(602, 408.6, 25.2, r, h, s, m, n) for s in (1, -1) for r, h, m, n in ((5.4, .4, K, 32), (4.8, 1, G, 32), (2.4, 1.2, K, 6))]
    p += [lx(0, z, [(-337, 0), (-337, r * .9), (-340, r), (-342, r), (-342, 0)], G, 40) for z, r in ((0, 13), (-27.6, 12))]; p.append(pb([(601, 349), (608, 345), (638, 344), (640, 353), (601, 356)], 9, G, 1.2)); return J('Cap', [q for q in p if q])
def build_hand():                                                                           # purple handguard: slotted grey band with pipes behind, copper rail, top teeth, under rail
    A, N, G, L, C, K, D, E = M['asn'], M['asq'], M['ash'], M['asl'], M['asp'], M['ask'], M['asz'], M['ase']; p = []
    s_ = [(0, -55), (15, -55), (22, -52.6), (26, -47), (26, 13), (22, 20), (11, 23), (0, 23)]; o = ploft([(-362, s_), (-530, s_)], A, 0); S1, S2 = pill(624.5, 380, 714, 371.6, 17), pill(725, 369.6, 806, 361.6, 16.6)
    for P in (S1, S2): o = bcut(o, P, 26, 12, D)
    o = bevel(tidy(o), .8, 1, 24); p.append(o); T = tree(o)
    g = ps([(615, 367), (622, 360.6), (808, 343.6), (815, 348), (816, 373), (620, 397)], 25, 27.4, G, 0)
    for q in g:
        for P in (S1, S2): q = cut(q, yprism(tri(mx(P, 27.4)), -60, 60, D))
        p.append(bevel(tidy(q), .9, 1, 24))
    p += [lx(s * 16, 4, [(-364, 0), (-364, 4.4), (-526, 4.4), (-526, 0)], M['asg'], 20) for s in (1, -1)]; p += [lx(s * 15.4, 14, [(-364, 0), (-364, 3), (-526, 3), (-526, 0)], K, 14) for s in (1, -1)]
    # copper rail
    R_ = [(630, 401), (634, 398.6), (798, 380.6), (801, 383), (801, 411), (797, 414), (650, 436), (636, 438.6), (631, 434)]; p += ps(R_, 25, 28.4, M['asr'], .8); gr = [(631, 0), (670, 677), (689, 695.4), (705, 711.4), (723, 729.4), (739.6, 746), (755, 761.4), (772.6, 779)]
    tp = lambda u: 398.8 - (u - 632) * .1085; bt = lambda u: 437.6 - (u - 634) * .1465
    ed = [(632, 671)] + [(gr[i][1], gr[i + 1][0]) for i in range(1, 7)] + [(778, 800)]
    for i, (a, b) in enumerate(ed): e_ = 2 if i % 2 == 0 else 0; p += ps([(a, tp(a) - .4), (b, tp(b) - .4), (b, bt(b) + e_), (a, bt(a) + e_)], 27.6, 33, C, 1.3)
    for u, v in ((652.4, 417.6), (788.6, 401.4)): p += [dsc(u, v, 33, r, h, s, m, n) for s in (1, -1) for r, h, m, n in ((8.6, .3, M['asr'], 40), (7.6, .9, L, 40), (5.4, 1.2, M['asg'], 32), (2.5, 1.4, K, 6))]
    p += [txs('VANTA WORKS // ARC-SYNTH', (645.4, 450.6), (764, 436), 26.1, s, E, 7, 1) for s in (1, -1)]
    # top rail
    p.append(pb([(612, 350), (818, 332), (818, 342), (612, 358)], 10.4, A, 1.4)); [p.append(o_) for o_ in [pb([(u, 347.6 - i * 1.86), (u + 2.6, 344.6 - i * 1.86), (u + 13.6, 343.6 - i * 1.86), (u + 17.4, 346.6 - i * 1.86), (u + 17, 350 - i * 1.86), (u + 2, 351 - i * 1.86)], 10.8, M['asg'], 1.2) for i, u in enumerate([645 + 20.9 * i for i in range(8)])]]
    p += [o_ for i, u in enumerate([645 + 20.9 * i for i in range(8)]) for o_ in ps([(u + 4.4, 346 - i * 1.86), (u + 13, 345.2 - i * 1.86), (u + 15.6, 348 - i * 1.86), (u + 5.6, 348.6 - i * 1.86)], 9.4, 11.5, L, .4)]; ln(p, T, [(640, 353.4), (812, 341.4)], N, 1.6, .2)
    # under rail
    p.append(pb([(612, 464), (790, 446), (800, 440), (800, 452), (770, 458), (652, 476), (643, 477), (638, 470), (636, 478.6), (622, 479), (612, 476)], 15, A, 1.4)); p += ps([(644, 467), (770, 452), (770, 456), (644, 473.4)], 14, 16, N, .6); p += ps([(622, 467), (637, 465.6), (637, 471), (622, 473)], 14, 16, N, .5); return J('Handguard', [q for q in p if q])
def build_strap():                                                                          # brass straps, long foot bar, gun box with ports, side battery blocks and copper cables
    B, A, E, K, D, C, L = M['asb'], M['asa'], M['ase'], M['ask'], M['asz'], M['asc2'], M['asl']; p = []
    p += ps([(819, 348), (846, 346), (846, 424), (819, 428)], 25.6, 28.6, B, .9); p.append(pb([(820, 330), (848, 328), (849, 341), (846, 349), (822, 352), (819, 345)], 29.6, B, 2)); T = tree(p[-1]); p += ps([(829, 351), (842, 350), (842, 356), (829, 357)], 28, 31, B, .8); p.append(pb([(783, 325), (822, 323), (824, 332), (786, 333)], 13, B, 1.4)); ln(p, T, [(822, 341), (848, 338)], E, .8)
    fb = [(800, 432), (806, 429), (820, 427.4), (966, 402.4), (974, 401), (978.6, 404), (978.6, 411), (975, 413), (806, 439.6), (801, 439)]; p += ps(rcq(fb, 3, 3), 25.6, 29.2, B, 1.0); Tb = tree(p[-2]); ln(p, Tb, [(804, 431), (968, 403)], E, .7); p += ps([(945, 364), (957, 363), (957, 408), (946, 409)], 25, 28.8, B, .8); p += ps([(944, 402), (958, 400), (958, 411), (944, 413)], 27, 30, B, .8)
    for u, v in ((814, 428.6), (847, 424.4), (958.4, 407.6)): p += [dsc(u, v, 29.6, r, h, s, m, n) for s in (1, -1) for r, h, m, n in ((2.8, .3, K, 20), (2.3, .7, L, 20), (.9, .9, K, 6))]
    # side blocks
    BL = [(908, 934, 317, 366, 0), (936, 960, 314.6, 362.4, 1), (1010, 1032.6, 307.6, 355, 0), (1034, 1056.6, 305, 352, 0), (1058, 1080, 302.6, 349, 0), (1081.6, 1101, 300.6, 346.4, 1)]
    for a, b, t, w, k in BL:
        d = (b - a) * .1; P = rcq([(a, t), (b, t - d), (b, w - d), (a, w)], 3.4, 3); p += ps(P, 26, 34.4, B, 1.4); Tk = tree(p[-2])
        if k: totem(p, Tk, (a + b) / 2, (t + w) / 2 - d / 2, (b - a) * .8, (w - t) * .8, E, .5)
        else:
            u, v = a + (b - a) * .3, t + (w - t) * .56; p += [dsc(u, v, 34.4, r, h, s, m, n) for s in (1, -1) for r, h, m, n in ((2.9, .2, A, 24), (2.4, .7, E, 24), (1.5, .8, A, 16))]
    p += ps(rcq([(961.6, 316), (1007.6, 311), (1007.6, 353), (961.6, 359)], 3, 3), 26, 32, K, 1.2)
    for a, b, t, w in ((964, 980, 317, 334), (987, 1004, 314, 324), (964, 978, 342, 356), (988, 1004, 339, 351)): p += ps(rcq([(a, t), (b, t - 1.6), (b, w - 1.6), (a, w)], 2, 2), 30, 34, M['asg2'], .9)
    for P in ([(969, 328), (980, 330), (990, 329.4), (999, 326.6)], [(975, 347), (985, 348.6), (997, 347), (1006, 343)]): p += cab(P, 35.4, 35.4, 1.7, C)
    FR = [(916, 366, 385), (941, 362, 380), (967, 359, 377), (993, 354, 374), (1016, 353, 371), (1063, 348, 366), (1087, 345, 364)]
    for u, a, b in FR:
        for s in (1, -1): q0, q1 = V3(u, a, 30.6), V3(u, b, 30.6); h_ = q0[2] - q1[2]; p.append(axl((q0[0], s * 30.6, q0[2] + 1), (0, 0, -1), [(0, 0), (0, 3.6), (h_ * .5, 3.6), (h_ * .55, 3.0), (h_ * .62, 3.0), (h_ * .66, 3.8), (h_ * .94, 3.8), (h_, 3.2), (h_, 0)], B, 18))
    r = 2.9; p += cab([(916, 384), (913, 405), (903, 427), (884, 448), (855, 465), (835, 473), (819, 474.6)], 30.6, 21, r, C); p += cab([(941, 379), (938, 402), (926, 426), (903, 448), (872, 465), (845, 475), (821, 478)], 30.6, 21.4, r, C); p += cab([(967, 375), (969, 388), (978, 395.4), (988, 391), (993, 373)], 30.6, 30.6, r, C)
    p += cab([(1016, 370), (1012, 394), (998, 420), (974, 443), (946, 457), (918, 460.6)], 30.6, 18, r, C); p += cab([(1063, 365), (1058, 390), (1040, 416), (1012, 437), (980, 450), (957, 456)], 30.6, 21, r, C); p += cab([(1087, 363), (1087, 380), (1093, 389.6), (1103, 389), (1114, 376), (1124, 363), (1134, 357)], 30.6, 24, r, C)
    # gun box
    Y = 20.6; o = pb([(803, 471), (806, 468), (862, 461), (864, 463), (865.6, 515), (806, 524.4)], Y, B, 1.4); p.append(o); Tg = tree(o); x0 = V3(805, 495, Y)[0]
    p.append(bevel(xprism([(-18.6, -102), (18.6, -102), (18.6, -73.6), (-18.6, -73.6)], x0 - 1, x0 + 1.6, K), .8, 1, 24)); C2 = [(4.6 * math.cos(a) * 1.7, -87 + 11 * math.sin(a)) for a in [k * math.pi / 10 for k in range(21)]]; X = x0 + 1.9
    for k_ in (1, .72, .42): p.append(one([(X, y * k_, -87 + (z + 87) * k_) for y, z in C2], .32, E, 5))
    p += [one([(X, 0, -76), (X, 3.4 * s, -87), (X, 0, -98)], .3, E, 5) for s in (1, -1)]; p.append(one([(x0 + .8, -19, -104.4), (x0 + .8, 19, -104.4)], .5, E, 5)); p += [one([(x0 + .1, -14 + i * 5, -110), (x0 + .1, -11.4 + i * 5, -110)], .8, E, 4) for i in range(6)]
    p += [dsc(819, 474.6, Y, r_, h, s, m, 32) for s in (1, -1) for r_, h, m in ((7.4, .5, A, ), (6.4, 1.6, B), (4.4, 1.8, K))]; p += [dsc(843, 497, Y, r_, h, s, m, 40) for s in (1, -1) for r_, h, m in ((8.2, .2, A), (7.4, .9, B))]; ln(p, Tg, [(818, 488), (846, 484.4), (852, 487), (853, 494)], E, .8); ln(p, Tg, [(823, 514.6), (846, 511)], E, .7); p += [txs('ASR-5', (814, 517), (814, 494), Y + .05, s, E, 5, 1) for s in (1, -1)]; return J('Strap', [q for q in p if q])
def build_receiver():                                                                       # upper rail body, text panel, lower receiver, clamp blocks, back tray, charging loop
    A, N, Q, B, E, K, D, L, C = M['asm'], M['asn'], M['asq'], M['asb'], M['ase'], M['ask'], M['asz'], M['asl'], M['asc2']; p = []
    s1 = [(0, -14), (14, -14), (24, -8), (27, 0), (27, 34), (21, 41.6), (0, 41.6)]; p.append(ploft([(-574, s1), (-812, s1)], K, 1.2)); p += ps([(873, 303.6), (1098, 286), (1098, 299), (900, 316), (900, 360), (873, 362.4)], 25, 29.4, A, 1.2); T = tree(p[-2]); totem(p, T, 886.4, 334.6, 13, 44, E, .5); ln(p, T, [(873.6, 304.6), (1097, 287)], Q, 1.2)
    p += [txs('=', (879, 312), (893, 310.6), 29.45, s, E, 3, 1) for s in (1, -1)]
    # text panel and mid body
    o = ploft([(-548, [(0, -46), (18, -46), (24.6, -41), (24.6, -9), (18, -5), (0, -5)]), (-690, [(0, -46), (18, -46), (24.6, -41), (24.6, -9), (18, -5), (0, -5)])], N, 1); p.append(o); T2 = tree(o); p += [txs(t, (851.4, 382.6 + i * 5), (851.4 + w, 382.6 + i * 5 - w * .13), 24.7, s, E, 3.6, 1) for i, (t, w) in enumerate((('STORM SNIPER RAY', 38), ('AUTO AIM ON', 21), ('KEEP COIL CLEAR OF EYES', 48), ('ARC BUILDS IN 1.15 S', 46), ('VENT BEFORE RELOAD', 44))) for s in (1, -1)]
    o = pb([(962, 351), (1101, 338), (1126, 357), (1182, 349), (1184, 388), (968, 424), (962, 420)], 21.4, A, 2.2); p.append(o); T3 = tree(o); ln(p, T3, [(1100, 344), (1125, 356.6)], L, .5)
    lo = pb([(962, 424), (1090, 404), (1200, 385), (1202, 406), (1186, 409), (1106, 420), (1101, 434), (1097, 456), (1088, 461), (1000, 471), (966, 475)], 19, A, 2.4); p.append(lo); T4 = tree(lo); ln(p, T4, [(964, 424.6), (1200, 386.4)], Q, 1.2, .3)
    p += [txs(t, (a, b + 2.6 + i * 3.6), (a + w, b + 2.6 + i * 3.6 - w * .14), 19.1, s, E, 2.8, 1) for a, b in ((1047, 411), (1122, 399)) for i, (t, w) in enumerate((('ARC-SYNTH FRAME', 32), ('CELL FIVE ROUNDS', 32), ('SAFE BELOW LINE', 30))) for s in (1, -1)]; p += [dsc(1092.6, 410, 19, r, h, s, m, 32) for s in (1, -1) for r, h, m in ((5.6, .4, K), (5, 1.6, M['asa']), (3.8, 1.9, B))]
    # serrated keel under the foot bar
    kl = [(794, 441)] + [q for i in range(9) for q in ((800 + i * 17.6, 439.4 - i * 2.9), (806 + i * 17.6, 442.4 - i * 2.9), (809 + i * 17.6, 442 - i * 2.9), (810 + i * 17.6, 438 - i * 2.9))] + [(966, 412), (966, 430), (905, 455), (862, 463), (806, 468), (799, 460)]; p.append(pb(kl, 22, A, 0)); p[-1] = bevel(tidy(p[-1]), .5, 1, 24)
    # clamp blocks
    p.append(pb([(863, 463), (872, 461), (872, 522), (864, 513)], 15, K, 1)); o = pb([(870, 463), (897, 459), (900, 466), (901, 519.4), (877, 523.4), (870, 520)], 17, N, 3); p.append(o); p += ps([(880, 473), (896, 470), (898, 474), (898, 479), (882, 480)], 16, 17.8, Q, .8); p += [dsc(883, 510, 17, 1.4, .3, s, K, 14) for s in (1, -1)]
    o = pb([(902, 454), (966, 438), (969, 470), (966, 499), (930, 509), (904, 514.4), (902, 510)], 15.6, N, 1.6); p.append(o); p += ps([(906, 505), (908, 509), (922, 506.6), (925, 501), (927, 482), (930, 478), (967, 472.4), (968, 476), (932, 482), (930, 503), (924, 510), (906, 513)], 15, 17, Q, .6)
    for i in range(3): p += ps([(928, 469 + i * 4), (966, 463 + i * 4), (966, 465.4 + i * 4), (928, 471.4 + i * 4)], 15, 17.6, Q if i else M['asl'], .4)
    p += [txs(t, (933.6, 493.6 + i * 5), (960, 489 + i * 5), 15.7, s, E, 3.8, 1) for i, t in enumerate(('MAG WELL', 'KEEP DRY', 'CELL IN')) for s in (1, -1)]; p += [dsc(918, 460.6, 15.6, r, h, s, m, 32) for s in (1, -1) for r, h, m in ((6.4, .6, M['asa']), (5.6, 2.4, B), (3.8, 2.6, K))]
    # back tray and charging loop
    p.append(pb([(1115, 383), (1140, 380), (1146, 384), (1170, 380), (1172, 385), (1172, 391), (1116, 397)], 22, B, 1.2)); p.append(pb([(1178, 350), (1202, 345), (1210, 348), (1210, 375), (1202, 387), (1178, 390)], 14, B, 2)); p += ps([(1181, 369), (1191, 367), (1195, 357), (1200, 356), (1196, 371), (1182, 375)], 13, 15.4, E, .5); p.append(pb([(1100, 330), (1204, 318), (1204, 346), (1128, 357), (1100, 345)], 13, K, 1.4)); p.append(pb([(1178, 307), (1203, 307.4), (1204, 326), (1178, 328)], 14.6, K, 1.6)); p += ps([(1182, 309.6), (1190, 309.6), (1190, 313), (1182, 313.4)], 14, 16, M['asg2'], .4)
    p += ps([(1124, 366), (1176, 356), (1180, 360), (1180, 384), (1172, 386), (1146, 384), (1124, 386)], 20, 21.9, K, .4)
    for s in (1, -1): q0, q1 = V3(1133, 357.6, 24), V3(1206, 347.4, 24); d = Vector(q1) - Vector(q0); l = d.length; p.append(axl((q0[0], s * 24, q0[2]), (d.x, 0, d.z), [(0, 0), (0, 3.6), (1, 4.4), (4, 4.4), (4.6, 3.9), (l - 6, 3.9), (l - 5, 4.6), (l, 4.4), (l, 0)], B, 24))
    p += cab([(1205, 348), (1214, 344), (1220.6, 334), (1221, 323), (1215, 314), (1204, 310.6)], 24, 15, 2.6, C); p += cab([(1207, 344), (1213, 338), (1215.6, 329), (1212, 319), (1203, 315)], 23, 14.6, 1.2, C); p += ps([(1190, 340), (1197, 333), (1204, 332), (1206, 338), (1200, 341)], 13, 15, C, .3)
    return J('Receiver', [q for q in p if q])
def build_bolt():                                                                           # brass capsule with a copper nose lying in the tray
    B, C, K, E = M['asb'], M['asc2'], M['ask'], M['ase']; p = []; z = V3(1165, 369.6, 21)[2]; X = lambda u: V3(u, 369, 21)[0]
    for s in (1, -1): p.append(lx(s * 20.4, z, [(X(1147), 0), (X(1147.6), 3.4), (X(1150), 5), (X(1156), 5.4), (X(1156.6), 4.6), (X(1158), 4.6), (X(1158), 0)], C, 28)); p.append(lx(s * 20.4, z, [(X(1157.6), 0), (X(1157.6), 5), (X(1159), 5.6), (X(1180), 5.6), (X(1182), 4.8), (X(1186), 4.8), (X(1187), 0)], B, 28)); p.append(lx(s * 20.4, z, [(X(1128), 0), (X(1128), 3), (X(1148), 3), (X(1148), 0)], K, 16))
    return J('Bolt', [q for q in p if q])
def build_mag():                                                                            # flat black magazine with grooves, brass floor plate
    K, G, B, E, D = M['ask'], M['asg2'], M['asb'], M['ase'], M['asz']; p = []; o = pb([(966, 458), (1066, 444), (1064, 500), (1062, 554), (1057, 563), (966, 566)], 11.4, K, 2.6, (), 1); p.append(o); T = tree(o); [ln(p, T, [(u, 470 - (u - 980) * .1), (u - 1, 559)], D, w, .12) for u, w in ((986, 2.0), (1021, .7), (1050, .6))]; p += ps([(990, 472), (1019, 468), (1018, 557), (989, 558)], 11, 12, K, .5)
    f = pb([(966, 563.4), (1057.6, 561.6), (1057.6, 575), (966.6, 591.6)], 13, B, 1.2); Tf = tree(f)
    for P in ([(969, 573), (976, 573), (976, 584), (969, 585)], [(981, 573), (992, 573), (992, 580), (981, 582)], [(998, 573), (1010, 572.6), (1010, 577), (998, 579)], [(1015, 572.6), (1036, 572), (1015, 576)]): f = bcut(f, P, 13, 10.6, M['asa'])
    p.append(f); ln(p, Tf, [(968, 564.4), (1056, 562.4)], E, .8); ln(p, Tf, [(968, 588.6), (1040, 572.6)], E, 1.0); p.append(pb([(962, 586), (968, 588), (968, 593), (962, 590)], 12, B, .6)); return J('Mag', [q for q in p if q])
def build_trigger(): p = [pb([(1115, 415), (1123, 414), (1125.4, 430), (1121, 443), (1113, 452), (1110, 450.6), (1114, 440), (1116, 428)], 3.6, M['ase'], 1.3, (), 2)]; return J('Trigger', p)
def build_frame():                                                                          # trigger guard, carbon grip with brass inlay, catch
    N, Q, C, B, K, L = M['asn'], M['asq'], M['asc'], M['asb'], M['ask'], M['asl']; p = []
    o = pb([(1097, 420), (1138, 413), (1137, 436), (1131, 450), (1122, 460), (1112, 463), (1101, 461), (1095, 456), (1097, 436)], 7.6, N, 0, ([(1102.4, 422.4), (1112, 420), (1127, 417), (1129, 430), (1124.6, 444), (1117, 454), (1109, 456.6), (1104, 451), (1102, 440)],)); o = bevel(tidy(o), 1.6, 1, 24); p.append(o); ln(p, tree(o), [(1101, 458), (1112, 460.6), (1122, 457), (1131, 446)], Q, 1.0)
    g = zloft([(-66, 886, 944, 12.6), (-74, 881.6, 941, 13), (-93, 878, 944, 13.6), (-107, 881, 951, 14), (-125, 891, 960, 14), (-145, 903, 971.6, 14), (-165, 915, 985, 14), (-171, 916.6, 984, 14), (-179, 914, 967, 13.6), (-186, 921, 947, 12)], C, 5, 1.2, 2.7, 32); p.append(g); T = tree(g)
    scr(p, [(1186, 531.4), (1194, 526), (1203, 517.6)], T, B, 2.6, .5); p.append(pb([(1133, 420), (1140, 416), (1141, 440), (1134, 452), (1130, 454), (1135, 440)], 11, N, 1.4)); p.append(pb([(1066, 455), (1078, 453), (1080, 468), (1078, 471.6), (1070, 470), (1068, 464)], 4.6, K, 1.0)); return J('Frame', [q for q in p if q])
def build_stock():                                                                          # carbon cheek hood, brass spine, carbon skeleton with brass insert, brass butt and rubber pad
    C, C2, B, E, K, D = M['asc'], M['asd'], M['asb'], M['ase'], M['ask'], M['asz']; p = []
    ck_ = pb([(1206, 311), (1262, 304.4), (1290, 312.6), (1326, 350), (1324, 363.6), (1304, 364), (1297.6, 353.4), (1266, 356.4), (1257, 372), (1244, 372.4), (1206, 330)], 13, C, 0)
    E_ = [V3(u, v, 13) for u, v in ((1200, 311.7), (1262, 304.4), (1290, 312.6), (1328, 352))]
    for a, b in zip(E_, E_[1:]):
        d = Vector((b[0] - a[0], 0, b[2] - a[2])).normalized(); nz_ = Vector((-d.z, 0, d.x)); nz_ = nz_ if nz_.z > 0 else -nz_
        for s in (1, -1):
            for y0, y1, k0, k1 in ((14, 9.6, -8.6, -2.6), (10.8, 3.6, -3.6, .6)):
                ck_ = cut(ck_, hull3([(q[0] + d.x * e + nz_.x * k, s * y, q[2] + d.z * e + nz_.z * k) for q, e in ((a, -1.5), (b, 1.5)) for y, k in ((y0, k0), (y1, k1), (22, 4), (22, k0))], C))
    ck_ = bevel(tidy(ck_), .9, 1, 24); p.append(ck_)
    p.append(pb([(1200, 350), (1214, 333), (1240, 366), (1326, 350), (1326, 366), (1214, 382), (1215, 400), (1206, 405.4), (1200, 404)], 11, B, 1.6)); T = tree(p[-1]); ln(p, T, [(1214, 379.6), (1318, 364.6)], E, 1.0); ln(p, T, [(1204, 383), (1213, 372), (1213.6, 340)], E, .7)
    sk = [(1216, 380.6), (1322, 365), (1322, 440), (1312, 450), (1296, 449), (1282, 440), (1245, 419.6), (1237, 418), (1216, 402)]; hl = [(1246, 390.4), (1254, 384.6), (1306, 378), (1310, 382), (1308, 432), (1302, 439), (1294, 436), (1256, 412)]; o = pb(rcq(sk, 5, 3), 11.6, C2, 0, (rcq(hl, 4, 3),)); o = bevel(tidy(o), 2, 1, 24); p.append(o); T5 = tree(o); ln(p, T5, [(1290, 436), (1302, 440.6), (1309, 432), (1311, 384)], M['asl'], .7)
    p.append(pb([(1257, 391), (1262, 388), (1302, 379.6), (1306, 382), (1304, 426), (1300, 429), (1258, 407)], 5.6, B, 1.0, ([(1268, 387.6), (1278, 385.4), (1278, 388), (1268, 390.2)],))); ln(p, tree(p[-1]), [(1259, 406), (1300, 427), (1303, 424)], E, .8); p += [dsc(1301.4, 386, 5.6, r, h, s, m, 24) for s in (1, -1) for r, h, m in ((4.2, 1.2, B), (2.6, 1.4, M['asa']), (1.4, 1.6, E))]
    bt = [(1297, 319), (1312, 314.6), (1322, 317.4), (1331, 334), (1329, 390), (1325, 438), (1312, 451.6), (1304, 451), (1316, 436), (1321, 366), (1322, 342)]; p.append(pb(rcq(bt, 5, 3), 13, B, 1.6)); T6 = tree(p[-1]); ln(p, T6, [(1319, 320), (1326.4, 334), (1325, 390), (1320, 438)], E, 1.0)
    p.append(pb([(1319, 316), (1330, 320), (1340, 335), (1339.4, 350), (1332.4, 439), (1324, 449.6), (1314, 453), (1322, 440), (1327, 390), (1329, 335)][:0] or rcq([(1319, 316), (1330, 319), (1340, 333), (1339.4, 350), (1332.4, 439), (1324, 450.6), (1314, 453), (1322, 440), (1327, 390), (1329, 335)], 5, 3), 13.6, K, 1.8)); o = lx(0, -9, [(-930, 0), (-930, 9), (-1000, 9), (-1000, 0)], M['asg'], 32); p.append(o); return J('Stock', [q for q in p if q])
def sq_(w, b, t, r, r2, n=5):                                                               # half outline of a rounded square, bottom to top
    return [(0, b)] + [(w - r2 + r2 * math.sin(a), b + r2 - r2 * math.cos(a)) for a in [k * math.pi / 2 / n for k in range(n + 1)]] + [(w - r + r * math.cos(a), t - r + r * math.sin(a)) for a in [k * math.pi / 2 / n for k in range(n + 1)]] + [(0, t)]
def build_scope():                                                                          # square storm-glass housing: brass filigree mouth, deep lens, flip glass with aim dots, trim line, copper bellows
    N, Q, A, B, E, K, D, L, C = M['asm'], M['asq'], M['asa'], M['asb'], M['ase'], M['ask'], M['asz'], M['asl'], M['asc2']; p = []; Z = 64.7
    o = ploft([(-541, sq_(32.6, 31.6, 97.4, 13, 9)), (-553, sq_(32.6, 34, 97.6, 13, 8)), (-574, sq_(32.6, 43, 98, 13, 6)), (-650, sq_(32.6, 43, 98, 14, 6)), (-704, sq_(32.4, 43, 98, 15, 6)), (-712, sq_(31, 44, 96, 15, 6)), (-715, sq_(28, 47, 92, 14, 6))], Q, 0); o = cut(o, lx(0, Z, [(-520, 0), (-520, 28.4), (-566, 28.4), (-566, 0)], D, 48)); p.append(o); T = tree(o)
    fr = lambda x0, x1, w, m, e=0: bevel(tidy(cut(ploft([(x0, sq_(w, 31 - e, 98 + e, 13 + e, 9 + e)), (x1, sq_(w, 31 - e, 98 + e, 13 + e, 9 + e))], m, 0), ploft([(x0 + 9, sq_(w - 4.6, 35.4, 93.8, 10, 7)), (x1 - 9, sq_(w - 4.6, 35.4, 93.8, 10, 7))], D, 0))), .6, 1, 24)
    p.append(fr(-534.6, -539, 34.4, B, 0)); p.append(fr(-539, -541, 33.4, A)); p.append(fr(-541, -543.4, 34.2, E, 0)); p.append(ploft([(-540.6, sq_(31, 34, 95, 11, 7)), (-541.6, sq_(31, 34, 95, 11, 7))], M['asn'], 0)); p[-1] = cut(p[-1], lx(0, Z, [(-520, 0), (-520, 28), (-566, 28), (-566, 0)], D, 48))
    p.append(lx(0, Z, [(-534, 25.4), (-533, 26), (-533, 27.6), (-535, 28.4), (-560, 28.4), (-560, 25.4)], M['asg2'], 64)); p.append(lx(0, Z, [(-541, 20.4), (-541, 25.6), (-562, 25.6), (-562, 20.4)], K, 56)); p.append(lx(0, Z, [(-546, 18.6), (-545, 20.6), (-560, 20.6), (-560, 18.6)], M['asg2'], 56)); p.append(lx(0, Z, [(-551, 0), (-552, 8), (-555, 15), (-558, 19), (-560, 19), (-560, 0)], M['asv'], 56)); p.append(lx(0, Z, [(-551.4, 6), (-551.2, 7), (-553.6, 8), (-554, 6)], K, 32))
    # trim line and filigree
    tl = [(868, 277), (880, 275.4), (895, 273.6), (909, 270), (920, 264.6), (930, 258), (940, 253), (955, 249.4), (970, 246.4), (982, 242), (991, 235), (995.4, 227), (995, 221)]; scr(p, tl, T, E, 1.7, .5); scr(p, [(836, 317), (840, 308), (846, 299), (853, 290), (860, 282), (868, 277), (869.4, 262), (869, 245), (867, 235), (861, 227.6)], T, E, 1.7, .5)
    for u, v, r, a, t, d in ((852, 251, 9.6, 2.6, 1.3, 1), (861, 262, 8, 5.2, 1.2, 1), (846, 268, 6.6, .4, 1.1, -1), (853, 281, 5.2, 3.4, 1.1, 1), (844, 290, 5.4, 5.6, 1.1, -1), (858, 238, 5, 1, 1.0, -1), (845, 239, 5.6, 4, 1.1, 1), (842, 302, 3.4, 0, .9, 1), (864, 250, 4, 2, .9, -1), (848, 246, 3.4, 1, .9, 1), (859, 270, 3.6, 4, .9, -1), (840, 262, 3.4, 5, .9, 1), (848, 298, 3.2, 2, .8, -1)): scr(p, spiral(u, v, r, a, t, d, 11), T, E, .75, .35)
    for L_ in ([(840, 232), (850, 243), (858, 246), (866, 243)], [(841, 256), (850, 262), (853, 270), (860, 274), (867, 272)], [(840, 280), (848, 274), (856, 276)], [(841, 296), (848, 288), (850, 280)], [(840, 246), (846, 254), (843, 262)]): scr(p, L_, T, E, .8, .35)
    for i in range(7):                                                                      # filigree over the roof
        u = 802 + i * 8.4; [p.append(q) for q in [one([(x_, y_ + 1.6 * math.cos(a), 97.9) for a in [k * .8 for k in range(8)] for x_ in [-549 - 4 * math.sin(a) - (i % 2) * 6]], .38, E, 4) for y_ in (-17.4 + i * 5.8,)]]
    p += [txs('STORM GLASS 5X', (960, 285.6), (1006, 281.6), 32.7, s, E, 4, 1) for s in (1, -1)]
    # flip glass
    X = V3(745, 270, 0)[0]
    xg = -484.0; Bi = np.linalg.inv(np.stack([CAM.X, CAM.Y, CAM.Z], 1)); o_ = -Bi @ CAM.T
    def gx(u, v): d = Bi @ np.array([(u - CAM.pp[0]) / CAM.f, (v - CAM.pp[1]) / CAM.f, 1.]); t = (xg - o_[0]) / d[0]; q = o_ + t * d; return (float(q[1]), float(q[2]))
    gl = [gx(*q) for q in spl_([(719, 238), (735, 238), (752, 240.6), (766, 243), (774, 246), (777, 254), (777, 272), (774, 290), (768, 304), (760, 316), (748, 321), (738, 317), (728, 304), (719, 288), (714, 268), (714, 252), (719, 238)], 3)][:-1]
    GPN.append(bevel(xprism(tri(gl), xg - .9, xg + .9, M['lens']), .3, 1, 24)); p.append(one([(xg, y, z) for y, z in gl + gl[:1]], .55, M['asi'], 6))
    for u, v in ((736, 270), (747, 271.6), (758, 273), (747, 289)): y, z = gx(u, v); GLB_.append(lx(y, z, [(xg - 1.4, 0), (xg - 1.4, 2.0), (xg + 1.4, 2.0), (xg + 1.4, 0)], M['red'], 20))
    p.append(pb([(735, 313), (753, 312), (756, 316), (756, 322), (752, 324), (735, 321)], 9, B, 1.2)); p.append(pb([(752, 318), (800, 315), (836, 312), (836, 321), (800, 321), (754, 322)], 5, N, 1))
    # roof fitting, blue hose
    for u, v0, v1 in ((960, 218, 202.6), (1074, 214, 198.6)):
        q0, q1 = V3(u, v0, 0), V3(u, v1, 0); h = q1[2] - q0[2]; p.append(axl((q0[0], 0, q0[2] - 3), (0, 0, 1), [(0, 0), (0, 6), (3.6, 6), (4, 4.4), (6.4, 4.4), (6.8, 5.6), (h * .55 + 2, 5.6), (h * .55 + 2, 0)], B, 6)); d = -1 if u < 1000 else 1; p.append(bevel(yprism([(q0[0] - 6.6, q1[2]), (q0[0] + 6.6, q1[2]), (q0[0] + 6.6, q1[2] - h * .5), (q0[0] - 6.6, q1[2] - h * .5)], -6, 6, B), 1.0, 1, 24)); p.append(lx(0, q1[2] - h * .25, sorted([(q0[0] + d * 6, 0), (q0[0] + d * 6, 3.6), (q0[0] + d * 13, 3.6), (q0[0] + d * 13, 0)], key=lambda q: 0), B, 20))
    hs = [q2(u, v, 0) for u, v in spl_([(972, 206.4), (990, 207.4), (1010, 206.8), (1030, 205.4), (1050, 203.4), (1066, 201.6)], 7)]; p.append(one([(x, 0, z) for x, z in hs], 2.7, M['ast'], 14)); p += [axl((x, 0, z), (1, 0, 0), [(-.6, 0), (-.6, 3.0), (.6, 3.0), (.6, 0)], M['asi'], 12) for x, z in hs[1::2]]
    # bellows and knurled ring
    zb = 60.4; L_ = [(-712, 0), (-712, 21.4), (-722, 21.4)]
    for i in range(9): x = -722 - i * 6.2; L_ += [(x, 21.6 + i * .3), (x - 1.4, 24.6 + i * .3), (x - 3.4, 24.6 + i * .3), (x - 4.6, 21.8 + i * .3)]
    p.append(lx(0, zb, L_ + [(-779, 24), (-779, 0)], M['asc3'], 56)); p.append(lx(0, zb, [(-778, 0), (-778, 27), (-783, 31), (-788, 33.4), (-794, 34), (-802, 33.4), (-806, 31), (-816, 27.4), (-821, 24), (-821, 0)], B, 64)); p += [lx(33.2 * math.cos(a), zb + 33.2 * math.sin(a), [(-789, 0), (-789, 1.1), (-789 - 4 - 5 * (k * 7 % 3 > 0), 1.1), (-789 - 4 - 5 * (k * 7 % 3 > 0), 0)], E, 4) for k, a in enumerate([j * math.pi / 38 for j in range(76)])]; p.append(pb([(1012, 286), (1086, 281), (1086, 290), (1012, 295)], 16, K, 1))
    OPX['x'] = -548; OPX['c'] = (0, Z); print('OPTIC', -548, Z); return J('Scope', [q for q in p if q])
def build_cell():                                                                           # storm battery: grey roof with nozzles, clamp rods, arcing ice tube, copper fins, crystal end
    G, B, E, K, D, C, A, I = M['asg2'], M['asb'], M['ase'], M['ask'], M['asz'], M['asp'], M['asa'], M['asi']; p = []
    rf = [(0, 82), (22, 82), (27, 86), (27, 93), (24.6, 95.4), (0, 95.4)]; p.append(ploft([(-797, rf), (-908, rf)], G, .9)); T = tree(p[0]); ln(p, T, [(1092, 219.4), (1178, 212.8)], M['ash'], .8); p.append(ploft([(-797, [(0, 74), (24, 74), (24, 84), (0, 84)]), (-802, [(0, 74), (24, 74), (24, 84), (0, 84)])], G, .6)); p += [txs('ARC CELL 08', (1092, 226), (1130, 223), 27.1, s, E, 3, 1) for s in (1,)] if 0 else []
    for u, v in ((1109, 212.4), (1127, 211.4), (1143, 210.6)):
        q = V3(u, v, 0); p.append(axl((q[0], 0, 94), (0, 0, 1), [(0, 0), (0, 4.8), (1.6, 4.8), (1.9, 3.7), (3, 3.7), (3.3, 4.8), (5, 4.8), (5.3, 3.7), (6, 3.7), (6.3, 4.6), (8.6, 4.6), (9, 4), (9, 2), (7, 2), (7, 0)], B, 24))
    p.append(lx(0, 62, [(-818, 0), (-818, 15), (-826, 15), (-826, 13), (-930, 13), (-930, 0)], I, 48)); p.append(lx(0, 62, [(-820, 0), (-820, 20), (-824, 20), (-824, 0)], K, 40)); p.append(pb([(1092, 228), (1100, 227.4), (1100, 290), (1092, 291)], 15, K, 1)) if 0 else None
    for zz, r in ((86, 3.6), (50, 3.3)):
        for i in range(5):
            x0 = -803 - i * 20.4; p += [lx(s * 24.6, zz, [(x0, 0), (x0, r), (x0 - .6, r + .3), (x0 - 18.4, r + .3), (x0 - 19, r), (x0 - 19, 0)], B, 18) for s in (1, -1)]; p += [lx(s * 24.6, zz, [(x0 - 18.6, 0), (x0 - 18.6, r - .8), (x0 - 21, r - .8), (x0 - 21, 0)], K, 12) for s in (1, -1)]
    for i in range(5):                                                                      # posts and arcs
        x0 = -808 - i * 20.4
        for s in (1, -1):
            p.append(axl((x0 - 10, s * 24, 84), (0, -s * .5, -1), [(0, 0), (0, 2.6), (4, 2.6), (8, 1.2), (8, 0)], K, 10)); p.append(axl((x0 - 6, s * 23.6, 41), (0, -s * .2, 1), [(0, 0), (0, 3), (3, 3), (5, 1.8), (8, 1.8), (8, 0)], M['asc2'], 10))
            for j, (dx, w) in enumerate(((0, 1.05), (4, .6))): pt = [(x0 - 10 + dx - 14 * math.sin(t * 2.2) + 1.6 * math.sin(t * 17 + i + j), s * (22 - 6 * math.sin(t * 3.14) + 1.2 * math.sin(t * 23 + i)), 79 - 31 * t) for t in [k / 12 for k in range(13)]]; GLW.append(one([(min(-803, max(-906, a)), b, c) for a, b, c in pt], w, M['cya'], 5))
    p.append(pb([(1096, 286), (1180, 280), (1180, 336), (1098, 346)], 14, K, 1))
    for i in range(5):                                                                      # copper fins in pairs
        x0 = -811 - i * 19.9
        p.append(xprism([(-22, -4), (22, -4), (22, 38), (-22, 38)], x0 - 20, x0 - 9, M['asr']))
        for a, b, w in ((0, 4.4, 27), (5.6, 10.4, 26.4)): p.append(bevel(xprism([(-w, -4.6), (w, -4.6), (w, 38), (w - 4, 41), (-w + 4, 41), (-w, 38)], x0 - b, x0 - a, C), .7, 1, 24))
        p += [lx(s * 24, zz, [(x0 + .6, 0), (x0 + .6, 2.2), (x0 - 15, 2.2), (x0 - 15, 0)], M['asr'], 10) for s in (1, -1) for zz in (-1.4,)]; p += [axl((x0 - x_, s * 26.8, -1.2), (0, s, 0), [(0, 0), (0, 1.7), (.9, 1.5), (.9, 0)], M['asl'], 12) for x_ in (2.4, 8) for s in (1, -1)]
    f = lambda w, b, t, r=8: [(0, b), (w - r, b), (w - 2, b + 2), (w, b + r), (w, t - r), (w - 2, t - 2), (w - r, t), (0, t)]; o = ploft([(-905, f(24, 31, 86)), (-941, f(24, 29.6, 86.6)), (-949, f(23, 31.6, 84.6)), (-953, f(19, 36, 80))], I, 0); o = cut(o, lx(0, 62, [(-900, 0), (-900, 16), (-922, 16), (-922, 0)], I, 40)); p.append(bevel(tidy(o), 1.4, 2, 24)); p.append(lx(0, 62, [(-908, 0), (-908, 14), (-925, 14), (-932, 10), (-932, 0)], M['ast'], 40)); T3 = tree(p[-2])
    p += [axl((-926, s * 23.4, 62), (0, s, 0), [(0, 0), (0, 11), (1.6, 10), (1.6, 7.6), (.8, 7), (.8, 0)], M['ast'], 32) for s in (1, -1)]; ln(p, T3, [(1186, 226), (1205, 226)], M['whd'], 1.2, .3); ln(p, T3, [(1207, 234), (1206, 272)], M['whd'], 1.0, .3); return J('Cell', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('asx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('asb', '#c4a568', '#b19256', {'metal': 0.9, 'rough': 0.26, 'wear': '#d8c79a', 'edge': 0.9, 'scratch': 0.35, 'dirt': 0.5}), ('ase', '#e0c98c', '#cdb679', {'metal': 0.95, 'rough': 0.2, 'wear': '#f0e2b8', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.2}), ('asa', '#5a472a', '#4c3b22', {'metal': 0.7, 'rough': 0.36, 'wear': '#8a7348', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.5}), ('ask', '#1c1d1f', '#161719', {'metal': 0.1, 'rough': 0.52, 'wear': '#4a4c50', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.4}), ('asz', '#0c0c10', '#08080c', {'metal': 0, 'rough': 0.8, 'wear': '#1a1a1e', 'edge': 0.1}), ('asg', '#76797f', '#666a70', {'metal': 0.85, 'rough': 0.28, 'wear': '#a6a9ac', 'edge': 0.9, 'scratch': 0.35, 'dirt': 0.5}), ('asg2', '#4a525b', '#3f464e', {'metal': 0.8, 'rough': 0.3, 'wear': '#97a0a8', 'edge': 0.9, 'scratch': 0.35, 'dirt': 0.5}), ('ash', '#8c8b86', '#7d7c77', {'metal': 0.85, 'rough': 0.28, 'wear': '#b4b2ab', 'edge': 0.9, 'scratch': 0.35, 'dirt': 0.5}), ('asl', '#a4a8ae', '#94989e', {'metal': 0.95, 'rough': 0.2, 'wear': '#d9dbdd', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.3}), ('asp', '#d8937a', '#c78167', {'metal': 0.9, 'rough': 0.26, 'wear': '#eab49a', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.4}), ('asr', '#7a4634', '#683a2a', {'metal': 0.7, 'rough': 0.36, 'wear': '#b87a60', 'edge': 0.6}), ('asc2', '#d08a6a', '#bd7859', {'metal': 0.95, 'rough': 0.18, 'wear': '#e8b8a0', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.3}), ('asc3', '#d0a258', '#ba8d48', {'metal': 0.95, 'rough': 0.16, 'wear': '#e6cd90', 'edge': 1.0, 'scratch': 0.2, 'dirt': 0.6}), ('asm', '#808080', '#787878', {'metal': 0.75, 'rough': 0.24, 'wear': '#b0a8b4', 'edge': 0.5, 'scratch': 0.25, 'dirt': 0.3}), ('asn', '#808080', '#787878', {'metal': 0.7, 'rough': 0.28, 'wear': '#b0a8b8', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.3}), ('asq', '#808080', '#7a7a7a', {'metal': 0.78, 'rough': 0.2, 'wear': '#b4acbc', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.2}), ('asx', '#808080', '#808080', {'metal': 0, 'rough': 0.3, 'edge': 0, 'scratch': 0, 'dirt': 0}), ('asi', '#808080', '#808080', {'metal': 0, 'rough': 0.18, 'wear': '#d0e4f4', 'edge': 0.4, 'scratch': 0.1, 'dirt': 0.1}), ('asv', '#808080', '#808080', {'metal': 0, 'rough': 0.3, 'edge': 0, 'scratch': 0, 'dirt': 0}), ('ast', '#5f8fcb', '#527fba', {'metal': 0, 'rough': 0.3, 'wear': '#b5d5f2', 'edge': 0.4, 'scratch': 0.1, 'dirt': 0.2}), ('asc', '#141517', '#0f1011', {'metal': 0.05, 'rough': 0.28, 'wear': '#6a6d70', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.2}), ('asd', '#111214', '#0d0e0f', {'metal': 0.05, 'rough': 0.28, 'wear': '#6a6d70', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.2}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 101600 + i, **k)
    paints(); energy('red', '#e0202a', 1.0); GLB_.clear()
    energy('cya', '#58c8ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('asx_frs_gls', '#a9e2f2', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Barrel', build_barrel), ('Cap', build_cap), ('Handguard', build_hand), ('Strap', build_strap), ('Receiver', build_receiver), ('Bolt', build_bolt), ('Mag', build_mag), ('Trigger', build_trigger), ('Frame', build_frame), ('Stock', build_stock), ('Scope', build_scope), ('Cell', build_cell)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1160, 440, 0); pr('TRIG', 1118, 425, 0); pr('FORE', 700, 468, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'A.S.R', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(1119, 415, 0)), 'Mag': at3(*V3(1015, 480, 0)), 'Bolt': at3(*V3(1165, 370, 0))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
