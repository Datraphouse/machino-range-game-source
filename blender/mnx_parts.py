# MISTA NASTY heavy revolver (game id mna, build id mnx). Traced through the photo camera (refcam/mnx_vp.py) on Rare Grade/Mista Nasty.jpg. Maker words and marks are our own.
# Moving: Cylinder, Trigger, Hammer. Glow: GlowCyan (reticle); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'mnx_vp.py'\""))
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
WB, WS, WF, YO = 12.0, 13.0, 15.0, 10.7                                                     # half widths: frame wall, top shroud, handguard, optic
CZ, CR_ = 10.0, 22.4                                                                        # cylinder axis height and radius
def oc(a, b, cy, cz, zc=0): return [(cy, zc + b), (a, zc + cz), (a, zc - cz), (cy, zc - b), (-cy, zc - b), (-a, zc - cz), (-a, zc + cz), (-cy, zc + b)]
def yc(P, Y, m, a=-60, b=60): return yprism(tri(mx(P, Y)), a, b, m)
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
def fold(o, z0=6.4, k=.26):                                                                 # plates bend inward above the wall crease, like the frame they sit on
    s_ = (at3(1, 0, 0) - at3(0, 0, 0)).length; zc = at3(0, 0, z0).z; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=(0, 0, zc), plane_no=(0, 0, 1))
    for v in b.verts:
        if v.co.z > zc and abs(v.co.y) > 5 * s_: v.co.y -= math.copysign((v.co.z - zc) * k, v.co.y)
    b.to_mesh(o.data); b.free(); return o
def foldd(o, z0, k, y0=5, xm=None):                                                                  # same, below a crease: the wall leans in toward the bottom
    s_ = (at3(1, 0, 0) - at3(0, 0, 0)).length; zc = at3(0, 0, z0).z; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=(0, 0, zc), plane_no=(0, 0, 1))
    for v in b.verts:
        if v.co.z < zc and abs(v.co.y) > y0 * s_ and (xm is None or v.co.x * (1 if at3(1, 0, 0).x > at3(0, 0, 0).x else -1) / s_ < xm): v.co.y -= math.copysign((zc - v.co.z) * k, v.co.y)
    b.to_mesh(o.data); b.free(); return o
def build_brake():                                                                          # eight-sided ported muzzle brake with an open bore
    B, BD, G, D, K, H, A = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2']; p = []; a, b, c, d = 13, 15.2, 6.4, 6.4; Q = oc(a, b, c, d, 0)
    o = xl(Q, [(1.0, .56, .93, 0), (-3.2, 1, 1, 0), (-67.4, 1, 1, 0), (-71.4, .86, .86, 0)], B); o = cut(o, xprism(oc(6.6, 10.4, 3.6, 5.2), 9, -61, H))
    for S_ in ([(84, 370), (89, 359), (107, 357), (113, 361), (125, 380), (136, 432), (131, 446), (106, 450), (101, 444)], [(148.6, 366), (153, 355), (167, 352), (173, 355), (187, 374), (198, 427), (190, 441), (168, 442), (161, 430)]):
        o = cut(o, yc(S_, 12, H))
    for S_ in ([(64, 326), (64, 336), (70, 341), (91, 341), (97, 334), (97, 326)], [(124, 322), (124, 331), (130, 336), (152, 336), (156, 328), (156, 320)]): o = cut(o, yc(S_, -5, H, -20, 1.5))
    p.append(bevel(tidy(o), .7, 1, 24)); p.append(lathe3(at3(-52, 0, 0), at3(-62, 0, 0), [(0, 0), (0, 5.6), (1, 5.6), (1, 0)], H, 32)); p.append(lx(0, 0, [(-50, 5.2), (-50, 6.4), (-60, 6.4), (-60, 5.2)], A, 40))
    p.append(lx(0, 0, [(-66, 8), (-70.6, 13.0), (-71.4, 13.8), (-74.2, 13.8), (-74.6, 13.0), (-75.4, 13.0), (-75.4, 8)], BD, 72)); p.append(lx(0, 0, [(-75, 8), (-75, 13.4), (-76, 14.1), (-78.4, 14.1), (-78.4, 8)], D, 72))
    T = tree(p[0])
    for s in (1, -1):
        for L in ([(53, 383), (52, 408), (56, 437)], [(200, 350), (290, 343)]): addp(p, lnC(T, L, s, BD, .4, .1, 4))
        sr2(p, 214, 402, T, s, 1.7); sr2(p, 292, 391, T, s, 1.7); p.append(txs('VENT 7.5', (228, 436), (262, 432), 12.2, s, M['whd'], 2.6, .9)) if 0 else None
    for x in (-10, -20, -30, -40): p.append(lx(0, 0, [(x, 6.8), (x, 7.6), (x - 1.2, 7.6), (x - 1.2, 6.8)], K, 32)) if 0 else None
    return J('Brake', [q for q in p if q])
SEC = [(8.2, 21.0), (WB, 6.4), (WB, -11.4), (9.0, -17.6), (-9.0, -17.6), (-WB, -11.4), (-WB, 6.4), (-8.2, 21.0)]
def build_frame():                                                                          # folded blue frame, belly, grey side plate, window with the works behind it
    B, BL, BD, G, D, K, H, A, W_, GL = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd'], M['gyl']; p = []; xe = V3(812, 350, WB)[0]
    o = xl(SEC, [(-78.6, .93, .97, 0), (-80.2, 1, 1, 0), (xe - 6, 1, 1, 0)], B)
    PR = [(441, 318), (452, 311), (786, 289), (800, 296), (807, 312), (806, 425), (436, 452), (438, 420), (440, 350)]
    for s in (1, -1): o = cut(o, yprism(tri(mx(PR, WB)), min(s * 8.6, s * 40), max(s * 8.6, s * 40), K))
    o = cut(o, yc([(364.6, 320), (404, 317), (407, 331), (367, 334.6)], 10, BD, 6.6, 40)); o = cut(o, yc([(364.6, 320), (404, 317), (407, 331), (367, 334.6)], 10, BD, -40, -6.6))
    p.append(bevel(tidy(o), .8, 1, 24)); T = tree(p[0]); p.append(xprism([(6, 20), (9, 20), (9, 47), (6, 47)], -400, -401, K)) if 0 else None
    tw = xprism([(6.6, 45.6), (11.8, 39.4), (11.8, 28), (8.4, 20), (-8.4, 20), (-11.8, 28), (-11.8, 39.4), (-6.6, 45.6)], -79.0, -98, B); tw = cut(tw, lx(0, 32.2, [(-60, 0), (-60, 5.6), (-120, 5.6), (-120, 0)], H, 40)); p.append(bevel(tidy(tw), .7, 1, 24)); p += [lx(0, 32.2, [(-78.2, 4.2), (-78.2, 5.6), (-79.0, 6.6), (-84, 6.6), (-84, 4.2)], A, 56), lx(0, 32.2, [(-79, 4.25), (-79, 5.0), (-98, 5.0), (-98, 4.25)], K, 48), lx(0, 32.2, [(-93, 0), (-93, 5.7), (-97, 5.7), (-97, 0)], H, 40)]
    q = plate([(836, 414), (860, 383), (868, 387), (892, 440), (908, 459), (920, 462), (1035, 447.6), (1048, 441), (1070, 415), (1108, 362), (1060, 364), (1050, 420), (1006, 428), (1012, 392), (1020, 350), (1010, 262), (900, 264), (806, 270), (806, 415)], WB, WB, -1, B, 2.0); GN = [(1002, 283), (995, 294), (996, 337), (1003, 347), (1040, 347), (1040, 283)]; q = [fold(cut(o_, yc(GN, WB, K))) for o_ in q]; [foldd(o_, -33, .42) for o_ in q]; p += q; TB = tree(q[0])
    p += plate([(896, 262), (908, 258), (1000, 250), (1012, 262), (1020, 344), (1012, 392), (1010, 380), (950, 390), (920, 386), (906, 402), (900, 402), (904, 310)], WB, WB + .9, 6, B, .9); p[-2:] = [cut(o_, yc(GN, WB, K)) for o_ in p[-2:]]; [fold(o_) for o_ in p[-2:]]
    GP = [(916, 266), (960, 262), (1000, 256), (1008, 262), (1016, 276), (1002, 284), (996, 294), (997, 336), (1004, 346), (1020, 345), (1018, 372), (1008, 370), (966, 373), (960, 370), (928, 320), (925, 305)]
    q = plate(GP, WB + .6, WB + 1.7, 7, G, .9, holes_=([(948.6, 274), (970.6, 273.4), (975.6, 287), (953, 289.6)],)); [fold(o_) for o_ in q]; p += q; TG = tree(q[0]); p += plate([(946, 270), (974, 270), (979, 291), (950, 293)], WB, WB + 1.05, 7, GL, .2); [fold(o_) for o_ in p[-2:]]
    p += plate([(980, 236), (1009, 233), (1010, 262), (980, 266)], WB - 5, WB - 3.6, 5.2, G, .7)
    for s in (1, -1):
        # front face: grey notch, lip, side seams
        q = band([(347, 366), (356, 365), (360, 370), (361, 396), (357, 402), (348, 402)], 9, WB + .25, G, s); p.append(bevel(q, .5, 1, 28))
        p.append(pl([(367, 321.6), (403, 318.6), (405.6, 329.6), (368.6, 332.6)], 7.1, .4, .1, BD, s, .3))
        # square hatch, pill seams, belly hatch
        for L in ([(856, 321), (879, 319), (884, 324), (886, 350), (881, 357), (857, 360.6), (851, 355), (850, 328), (856, 321)],): addp(p, lnC(TB, L, s, K, .7, .15, 3)); addp(p, lnC(TB, [(a + (868 - a) * .08, b + (340 - b) * .08) for a, b in L], s, M['rim'], .3, .15, 3))
        L = [(910, 411), (917, 406), (970, 400), (976, 404), (988, 430), (987, 438), (980, 445), (926, 454.6), (919, 452), (906, 425), (910, 411)]; addp(p, lnC(TB, L, s, K, .7, .15, 3)); addp(p, lnC(TB, [(a + (946 - a) * .05, b + (428 - b) * .05) for a, b in L], s, M['rim'], .28, .15, 3))
        for u, v in ((878, 329), (857, 355), (880, 352)): sr2(p, u, v, TB, s, 1.5)
        # grey plate dressing: cube mark of three leaves, micro lines, screws
        for Q in ([(964, 324), (974.6, 317.6), (985, 323), (974.6, 330)], [(964, 327), (973, 333), (973, 346), (969.4, 343), (969.4, 338), (964.6, 340)], [(985, 326), (976.4, 332), (976.4, 346), (979.8, 341.6), (979.8, 336), (984.6, 338)]): p.append(pl(Q, WB + 1.75, .3, .05, W_, s, .1))
        for Q in ([(969.6, 323.8), (974.6, 320.8), (979.6, 323.6), (974.6, 326.8)],): p.append(pl(Q, WB + 1.95, .2, .02, D, s, .1))
        for i in range(3): p.append(pl([(988, 240 + i * 3.2), (1004, 239 + i * 3.2), (1004, 240.4 + i * 3.2), (988, 241.4 + i * 3.2)], WB - 3.55, .2, .02, W_, s, .05))
        p.append(txs('FOLLOW PROOF MARKS', (944, 383.6), (999, 377.6), WB + .95, s, W_, 2.4, .9)); p.append(txs('BEFORE FIRING // MN', (944, 389), (998, 383), WB + .95, s, W_, 2.4, .9)); p.append(txs('KINETIC // FRAME 09', (774, 270), (888, 262), 9.4, s, W_, 6, 1)) if 0 else None
        for st_, L, k in (('KINETIC // FRAME-09', [(774, 278), (888, 270)], 7), ('NASTY BY TRADE', [(838, 284), (890, 280)], 4)):
            t_ = txs(st_, L[0], L[1], 9.6, s, W_, k, 1)
            for v_ in t_.data.vertices:
                l_ = 1 / (at3(1, 0, 0) - at3(0, 0, 0)).length; y_ = abs(v_.co.y) * l_ - 9.6; z_ = CAM.at_y(830, 274, 9.6)[1]; zz = at3(0, 0, 1).z - at3(0, 0, 0).z; h_ = (v_.co.z - at3(0, 0, 0).z) / zz; v_.co.y = s * (8.2 + (21.0 - h_) * (WB - 8.2) / 14.6 + .1 + y_) / l_ * math.copysign(1, at3(0, 1, 0).y)
            p.append(t_)
        dk_ = lambda u, v, Y, r: (p.append(disc(u, v, Y, r * 1.35, 1, s, K, 36)), p.append(disc(u, v, Y + .4, r, 1, s, A, 36)), p.append(disc(u, v, Y + .7, r * .62, .6, s, D, 36)), p.append(disc(u, v, Y + .8, r * .34, .5, s, K, 6)))
        dk_(923, 391, WB + 1.2, 2.6); dk_(1076, 382, WB, 2.6)
        p.append(pl([(992.6, 411.6), (999, 410.8), (998, 423), (994, 423.6)], WB + .05, .3, .05, W_, s, .1)); p.append(pl([(994.4, 414), (997.4, 413.6), (996.8, 419), (994.8, 419.3)], WB + .3, .2, .02, B, s, .05))
        addp(p, lnC(TB, [(1022, 442), (904, 456), (888, 434), (870, 396)], s, BL, .16, .1, 4)); addp(p, lnC(TB, [(1056, 366), (1049, 419), (1006, 427), (1010, 398)], s, BL, .18, .1, 4))
        p += [q for q in [vt('0 7 5 1', (896, 344), (893, 316), 4, WB, s, W_, .14)] if q and not isinstance(q, list)] if 0 else []
        for i in range(6): p.append(pl([(893, 318 + i * 5), (896, 317.8 + i * 5), (896, 320 + i * 5), (893, 320.2 + i * 5)], WB + .02, .2, .02, W_, s, .05)); p.append(pl([(911.6, 332 + i * 6), (914, 331.8 + i * 6), (914, 334 + i * 6), (911.6, 334.2 + i * 6)], WB + .95, .2, .02, W_, s, .05))
    # lower grey rail and trigger bow
    p += plate([(944, 462), (1036, 449), (1060, 430), (1070, 414), (1071, 420), (1069.6, 476), (1062, 486), (1040, 462), (1030, 459), (966, 472), (956, 470)], 6.4, 7.4, -1, G, 1.2)
    return J('Frame', [q for q in p if q])
def build_works():                                                                          # behind the open window: barrel seat, spring, gear, linkages, wires
    BR, CO, K, D, A, H = M['brs'], M['cop'], M['blk'], M['gud'], M['stl2'], M['drk']; p = []; X = lambda u, y=6: V3(u, 300, y)[0]
    p.append(xprism(oc(9.6, 26, 7, 20, 9), X(990), X(1012), H)); p.append(xprism([(-3, -20), (3, -20), (3, 34), (-3, 34)], X(1010), X(1046), H)); p.append(lx(0, 32, [(X(1000), 0), (X(1000), 6), (X(1040), 6), (X(1040), 0)], K, 32))
    for s in (1, -1):
        c = V3(1012, 236, 9.4); e = V3(1046, 234, 9.4)
        p.append(lathe3(at3(c[0], s * 7.4, c[2] - 1), at3(e[0], s * 7.4, c[2] - 1), [(0, 0), (0, 4.4), (.3, 4.4), (.3, 3.6), (.96, 3.6), (1, 3.1), (1, 0)], BR, 36))
        for i in range(10): x = c[0] + (e[0] - c[0]) * (.34 + i * .065); p.append(lathe3(at3(x, s * 7.4, c[2] - 1), at3(x - .8, s * 7.4, c[2] - 1), [(0, 0), (0, 4.0), (1, 4.0), (1, 0)], BR, 24))
        g = V3(1003, 314, 11); gx, gz = g[0], g[2]                                          # knurled wheel in its own notch
        p.append(lathe3(at3(gx + 1.0, s * 5.0, gz), at3(gx - 7.0, s * 5.0, gz), [(0, 0), (0, 7.4), (.14, 8.2), (.86, 8.2), (1, 7.4), (1, 0)], BR, 48))
        for i in range(30):
            a = i * math.pi * 2 / 30; y_, z_ = 5.0 + 8.3 * math.cos(a), gz + 8.3 * math.sin(a)
            if y_ > 3: p.append(one([(gx - .2, s * y_, z_), (gx - 5.8, s * y_, z_)], .42, BR, 6))
        for (u, v), (u1, v1), y_, r, m in (((1016, 254), (1036, 262), 9, 1.7, BR), ((1024, 264), (1042, 272), 8, 2.6, BR), ((1020, 306), (1034, 300), 9.4, 2.4, BR), ((1026, 362), (1036, 380), 9, 1.2, CO), ((1008, 391), (1052, 384), 7, 2.3, CO), ((1012, 334), (1030, 336), 10, 1.6, BR), ((1008, 404), (1050, 398), 6, 3.0, K), ((1008, 376), (1052, 370), 5, 2.6, D)):
            a, b = V3(u, v, y_), V3(u1, v1, y_); p.append(lathe3(at3(a[0], s * y_, a[2]), at3(b[0], s * y_, b[2]), [(0, 0), (0, r), (.1, r), (.12, r * .9), (.88, r * .9), (.9, r), (1, r), (1, 0)], m, 24))
        for i in range(4): p.append(one([(x, s * y, z) for x, y, z in (V3(1014 + i * 2, 258, 8.6 + i * .3), V3(1022 + i * 2, 274, 9.8), V3(1018 + i * 2.4, 296, 9.6), V3(1008 + i * 3, 306, 8))], .42, (CO, A, K, BR)[i], 8))
        q = band([(1022, 326), (1032, 322), (1036, 340), (1030, 360), (1021, 359), (1020, 345)], 6, 10.6, D, s); p.append(bevel(q, .6, 1, 28)); p.append(disc(1027, 330, 10.7, 1.6, 1, s, BR, 20)); q = band([(1010, 338), (1028, 336), (1028, 343), (1011, 345)], 8, 11.2, BR, s); p.append(bevel(q, .4, 1, 28)); p.append(one([(x, s * y, z) for x, y, z in (V3(1020, 330, 11.4), V3(1021, 344, 11.4))], .5, M['whp'], 8))
        p.append(xprism([(s * 3, -26), (s * 8, -26), (s * 8, -16), (s * 3, -16)], X(1002), X(1054), H))
    return J('Works', [q for q in p if q])
def build_shroud():                                                                         # three stepped slide sections, bore sleeve, truss strip, crest over the cylinder
    B, BD, G, D, K, H, A, GL, W_ = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['gyl'], M['whd']; p = []
    TS = [(7.4, 46), (WS, 39.8), (WS, 27.6), (-WS, 27.6), (-WS, 39.8), (-7.4, 46)]; UP = [(6.2, 44.6), (11.4, 38.8), (11.4, 28), (8.5, 27.4), (8.5, 19), (-8.5, 19), (-8.5, 27.4), (-11.4, 28), (-11.4, 38.8), (-6.2, 44.6)]
    o = xl(UP, [(-84, 1, 1, 0), (-100, 1, 1, 0), (-262, 1, 1.0, 0)], G); o = cut(o, lx(0, 32.2, [(-60, 0), (-60, 4.2), (-120, 4.2), (-120, 0)], H, 40)); p.append(bevel(tidy(o), .6, 1, 24))
    p += [lx(0, 32.2, [(-112, 0), (-112, 4.1), (-116, 4.1), (-116, 0)], H, 40)]
    def seg(ua, ub, va, vb, k=1.0, lean=5):                                                 # one slide section: slanted ends traced on the wall
        q = xl(TS, [(-60, 1, k, 27.6), (-420, 1, k, 27.6)], B); P = [(ua + lean, 150), (ua + lean, va), (ua, 210), (ua - lean, vb), (ua - lean, 300), (ub[1], 300), (ub[1], vb), (ub[0], 222), (ub[0], 150)]
        q = cut(q, yprism(tri(mx(P, WS)), -60, 60, B), op='INTERSECT'); return bevel(tidy(q), .8, 1, 24)
    X = lambda u, v, y=WS: V3(u, v, y)[0]
    def sg(xa, xt, xb, x1a, x1b, z1=0, w=0):                                                # section between a leading edge (bottom, shoulder, crown) and a rear edge
        S = [(7.4, 46 + z1), (WS + w, 39.8 + z1), (WS + w, 27.6)]; V, F = [], []; XA = [xt, xa, xb]; XB = [x1a, x1a, x1b]
        R = S + [(-y, z) for y, z in S[::-1]]; XA += XA[::-1]; XB += XB[::-1]; V = [tuple(at3(x, y, z)) for x, (y, z) in zip(XA, R)] + [tuple(at3(x, y, z)) for x, (y, z) in zip(XB, R)]; n = 6
        F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]; o = mat(_mesh('sg', V, F, B), B); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(o.data); b.free(); return o
    s1 = sg(X(358, 226) , X(353, 205, 7.4), X(353, 272), X(478, 219), X(466, 266)); s2 = sg(X(482, 219), X(474, 200, 7.4), X(470, 266), X(601, 215), X(597, 256)); s3 = sg(X(613, 212), X(604, 191, 7.4), X(601, 256), X(739, 206), X(733, 248), 1.6, .5)
    s2 = cut(s2, yc([(549, 180), (552, 196), (559, 213), (561, 224), (566, 227.6), (612, 226), (612, 180)], WS, G)); s3 = cut(s3, yc([(686, 175), (691, 194), (699, 211), (701, 218), (706, 221), (750, 219), (750, 175)], WS, G))
    p += [bevel(tidy(q), .8, 1, 24) for q in (s1, s2, s3)]; T = tree(p[-3]); T2 = tree(p[-2]); T3 = tree(p[-1])
    # rear crest: rises to the strap, sweeps down over the cylinder
    S3 = [(8.4, 0), (WS + .7, -7.4), (WS + .7, -60), (-WS - .7, -60), (-WS - .7, -7.4), (-8.4, 0)]; R3 = [V3(746, 187, 8), V3(955, 181, 8), V3(982, 176, 8), V3(1004, 166, 8), V3(1020, 157, 8), V3(1036, 151, 8), V3(1052, 149.6, 8), V3(1068, 153, 8), V3(1080, 163, 8), V3(1092, 180, 8)]
    o = xl(S3, [(R3[0][0] + .2, 1, 1, 0), (-420, 1, 1, 0)], B) if 0 else None; Z = [(q[0], q[2]) for q in R3]; Z = [(X(746, 206), Z[0][1])] + [(x, z) for x, z in Z[1:]]; n = 6; V, F = [], []
    for x, z in Z: V += [tuple(at3(x, y, z + dz if dz > -50 else 20)) for y, dz in S3]
    F = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(Z) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(Z) - 1) * n, len(Z) * n))]
    o = mat(_mesh('cr', V, F, B), B); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(o.data); b.free()
    LOW = [(736, 247), (744, 206), (744, 140), (1100, 140), (1088, 180), (1088, 196), (1080, 203), (1046, 207), (1038, 226), (1032, 231), (984, 233), (976, 220), (968, 217), (858, 224), (850, 230), (842, 241)]
    o = cut(o, yprism(tri(mx(LOW, WS + .7)), -60, 60, B), op='INTERSECT'); o = cut(o, lx(0, CZ, [(X(1036, 260), 0), (X(1036, 260), CR_ + 1.2), (-460, CR_ + 1.2), (-460, 0)], H, 72)); p.append(bevel(tidy(o), 2.2, 3, 30)); TC = tree(p[-1])
    # truss strip under the slide
    p += plate([(422, 268), (740, 246), (842, 238), (858, 222), (922, 218), (927, 232), (926, 248), (918, 256), (900, 258), (436, 287), (426, 285), (422, 276)], 9.4, 8.6, -1, H, .4)
    for s in (1, -1):
        q = band([(424, 281), (434, 284.6), (900, 256.4), (900, 253.6), (434, 280)], 8.6, 11.6, D, s); p.append(q)
        U_ = [(430, 274), (466, 262), (492, 276), (528, 258), (546, 273.6), (572, 256), (594, 271), (630, 252), (650, 267), (668, 251), (700, 264.6), (718, 249), (738, 262), (770, 246.6), (786, 260), (818, 243), (838, 256), (862, 226), (884, 254), (912, 223)]
        zb = lambda u: 281.6 - (u - 436) * .0587; zt = lambda u: 268.6 - (u - 436) * .066 if u < 845 else 224
        for i in range(8):
            u = 455 + i * 48; L = [(u, zb(u) - 2), (u + 22, zt(u + 22) - 2)] if i % 2 == 0 else [(u + 24, zb(u + 24) - 2), (u - 2, zt(u - 2) - 2)]
            a, b = V3(*L[0], 10.4), V3(*L[1], 10.4); p.append(beam((a[0], s * 10.0, a[2]), (b[0], s * 10.0, b[2]), 2.6, 1.5, D))
        for L in ([(842, 253), (864, 226)], [(866, 226), (886, 252)], [(890, 252), (914, 224)]): a, b = V3(*L[0], 10.4), V3(*L[1], 10.4); p.append(beam((a[0], s * 10.0, a[2]), (b[0], s * 10.0, b[2]), 2.6, 1.6, D))
        for i in range(4):
            for j in range(4): p.append(disc(883 + j * 3.6, 232 + i * 4.6, 9.7, .42, .3, s, A, 8))
        q = band([(929, 222), (968, 219), (975, 224), (980, 236), (978, 260), (930, 262), (926, 258)], 6, 11.8, D, s); p.append(bevel(q, .8, 1, 28)); p += [disc(949.6, 239, 11.9, 2.9, .8, s, K, 40), disc(949.6, 239, 12.3, 2.4, 1, s, A, 40), disc(949.6, 239, 12.7, 1.5, .8, s, D, 32), disc(949.6, 239, 12.9, .8, .7, s, K, 6)]
        # visible inner sleeve in the ejection steps
        for P in ([(560, 214), (605, 212), (605, 224), (566, 226.4), (561, 222)], [(702, 207), (740, 204.6), (740, 217.6), (706, 220), (701, 216)]): q = band(P, 9, 11.7, GL, s); p.append(bevel(q, .5, 1, 28)); q = band([(a, b + 4) for a, b in P[:2]] + [(P[1][0], P[1][1] + 5.6), (P[0][0], P[0][1] + 5.6)], 11, 11.85, D, s); p.append(q) if 0 else (p.append(q))
        p += [disc(1064.6, 186.6, WS + .75, 4.7, .5, s, K, 48), disc(1064.6, 186.6, WS + 1.0, 4.1, .6, s, D, 48)]
        for t_, Pq in ((T, [(450, 226), (384, 262)]), (T2, [(520, 250), (584, 246)]), (T3, [(622, 246), (680, 240)]), (TC, [(760, 238), (1022, 212), (1006, 224)])):
            for u, v in Pq: sr2(p, u, v, t_, s, 1.6)
        p.append(txs('MN', (376, 240), (388, 239), WS, s, W_, 5, 1)); p.append(txs('MISTA NASTY', (628, 236), (676, 232.4), WS + .5, s, W_, 4, 1)); addp(p, lnC(TC, [(752, 205), (900, 199), (1010, 194), (1040, 174)], s, BD, .4, .1, 5))
    # front sight blade
    o = cq([(349, 199), (354, 184), (418, 177), (422, 179), (427, 192), (434, 197.6)], 3, 4.6, 1.2, D, r=.02); p.append(bevel(tidy(o), .7, 1, 28)); a = V3(356, 190, 3); p.append(cylx(0, a[2] + .4, a[0] + 1.2, a[0] - 4, 1.0, M['whp'], .2, 16))
    # gold stand-off rail with teeth
    xa, xb = V3(716, 180, 9)[0], V3(1008, 170, 9)[0]; z0 = 45.8; S_ = [(-6.4, z0 - 3), (6.4, z0 - 3), (6.4, z0 + .4), (9.6, z0 + 2.2), (9.6, z0 + 3.8), (8.4, z0 + 5), (-8.4, z0 + 5), (-9.6, z0 + 3.8), (-9.6, z0 + 2.2), (-6.4, z0 + .4)]; o = xl(S_, [(xa, .82, .55, z0 - 3), (xa - 4, 1, 1, 0), (xb, 1, 1, 0)], D)
    for i in range(6): x = V3(770 + i * 24, 160, 9)[0]; o = cut(o, xprism([(-20, z0 + 2.6), (20, z0 + 2.6), (20, z0 + 9), (-20, z0 + 9)], x, x - 5.2, D))
    p.append(bevel(tidy(o), .5, 1, 28))
    return J('Shroud', [q for q in p if q])
def build_guard():                                                                          # wedge handguard: border, stepped rails, honeycomb windows, open chin
    B, BL, BD, G, D, K, H, A, W_, R_ = M['blu'], M['bll'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd'], M['hon']; p = []
    P0 = [(454, 334), (464, 323), (780, 298), (796, 306), (802, 320), (801, 412), (790, 430), (470, 440), (453, 425)]; q = plate(P0, WB + .8, WB + .9, -1, B, 1.6); o = q[0]
    for u, w in ((544, 16), (710, 15)):
        k = .0; v = 323 - (u - 464) * .0791; o = cut(o, yprism(tri(mx([(u, v - 6), (u + w, v - 7), (u + w, v + 11), (u + w - 3, v + 14.6), (u + 6, v + 15.4), (u + 3, v + 11)], WB)), 9.4, 40, D)); o = cut(o, yprism(tri(mx([(u, v - 6), (u + w, v - 7), (u + w, v + 11), (u + w - 3, v + 14.6), (u + 6, v + 15.4), (u + 3, v + 11)], WB)), -40, -9.4, D))
    fold(o, 4.6, .2); p.append(o); T0 = tree(o)
    p += plate([(484, 372), (487, 368), (780, 340), (781, 372), (770, 384), (478, 396)], WB + 2.0, WB + 2.1, -1, B, 1.0)
    W = [(382, 446), (400, 446), (424, 457), (436, 446), (482, 385), (490, 391.4), (786, 361.6), (787, 372), (785, 462), (779, 470), (760, 493), (728, 498), (700, 501), (660, 507), (600, 516), (508, 529), (484, 531), (452, 564), (421, 568), (412.6, 496), (404, 490), (366, 474)]
    HB = [(412.6, 497), (440, 450), (490, 391.4), (786, 361.6), (787, 372), (785, 462), (779, 470), (760, 493), (700, 501), (600, 516), (508, 529), (484, 531), (452, 564), (421, 568)]
    o = yprism(tri(mx(HB, WF)), -WF, WF, B)
    WN = [[(506 + dx, 456 + dy), (510 + dx, 452 + dy), (536 + dx, 449.4 + dy), (541 + dx, 453 + dy), (557 + dx, 497 + dy), (541 + dx, 533 + dy), (533 + dx, 536 + dy), (506 + dx, 534 + dy), (520.6 + dx, 500 + dy)] for dx, dy in ((0, 0), (60, -7.6), (118.6, -14.6), (175.6, -21))]
    for w in WN:
        Qc = tri(mx(w, WF)); o = cut(o, yprism(Qc, 12.6, 40, D)); o = cut(o, yprism(Qc, -40, -12.6, D))
    Qb = tri(mx([(476, 540), (512, 500), (780, 466), (780, 560), (470, 580)], WF)); 
    o = bevel(tidy(o), 2.8, 1, 34); foldd(o, -20.4, .205); zk = V3(557, 497, 12)[2]; xk = V3(497, 505, 12)[0]; foldd(o, zk, .55, 5, xk); p.append(o); T = tree(o)
    # leaning lower wall: a darker chamfered plank under the windows, and the pressed end pocket
    x_ = lambda u, v: V3(u, v, WF)
    for i, w in enumerate(WN):
        q = plate([(a, b) for a, b in w[:5]] + [(w[5][0] - 1, w[5][1] - 4), (w[7][0] + 1, w[7][1] - 2), w[8]], WF, 12.9, -1, M['flo'], .4); [foldd(foldd(o_, -20.4, .205), zk, .55, 5, xk) for o_ in q]; p += q; Ti = tree(q[0])
        for s in (1, -1):
            hexes(p, [(w[8][0] + 1, w[8][1]), (w[0][0] + 2, w[0][1] + 2), (w[2][0] - 1, w[2][1] + 2), (w[4][0] - 2, w[4][1]), (w[5][0] - 2, w[5][1] - 6), (w[7][0] + 3, w[7][1] - 5)], Ti, s, D, 2.0, 3.6, .07); addp(p, lnC(T, [(a + (531 + (i * 59) - a) * -.05, b) for a, b in w[:5]], s, BL, .2, .12, 4))
    for s in (1, -1):
        for L in ([(460, 443), (560, 432.6), (748, 412.6), (752, 416), (769, 439), (751, 470)], [(490, 392), (786, 362)], [(462, 441), (490, 393)], [(782, 366), (781, 462)]): addp(p, lnC(T, L, s, BL, .2, .1, 4))
        q = band([(734, 424), (749, 418), (763, 438), (748, 466), (728, 468)], 13, WF + .25, BD, s); p.append(foldd(bevel(q, .2, 1, 28), -20.4, .205)); p += [disc(771.6, 387.4, WF + .05, 4.2, .6, s, K, 40), disc(771.6, 387.4, WF + .5, 3.3, 1, s, A, 40), disc(771.6, 387.4, WF + .9, 2.0, .8, s, D, 32), disc(771.6, 387.4, WF + 1.0, 1.0, .8, s, K, 6)]
        p.append(txs('RATED FOR RUDE', (711, 338), (781, 331.6), WB + .95, s, W_, 6, 1)); fold(p[-1], 4.6, .2); addp(p, lnC(T0, [(456, 344), (790, 314)], s, BD, .4, .1, 5)); addp(p, lnC(T0, [(455, 425), (455, 335), (465, 324), (780, 299)], s, BL, .22, .12, 4))
        q = band([(441, 330), (444, 320), (454, 313), (786, 291), (799, 298), (805, 314), (804, 390), (801, 390), (801, 314), (796, 302), (784, 295.6), (456, 317.6), (448, 323), (445.6, 331), (446, 420), (441, 426)], 8.4, 11.2, D, s); p.append(q)
        for u, v in ((474, 336), (640, 340), (500, 404), (700, 384), (440, 480), (432, 548), (478, 516)): sr2(p, u, v, T0 if v < 341 else T, s, 1.7)
    # chin: solid nose with a slanted face and a dark mouth between frame and guard
    a, b, c, d = V3(412.6, 496, WF), V3(421, 568, WF), V3(382, 446, -WF), V3(366, 474, -WF)
    x0, z0, x1, z1 = a[0], a[2], b[0], b[2]; p += shell([(x0 + .3, 12.4, z0), (x1 + .3, 8.6, z1 + .6), (x1 + .3, -8.6, z1 + .6), (x0 + .3, -12.4, z0)], [[0, 1, 2, 3]], BL, 2.2, .7, s=(1,), ax=(0, -40, 1))
    o = yprism(tri([(x0 + .4, z0 - 2), (x0 - 2, z0 + 12.4), (x0 - 7.6, z0 + 13.6), (x0 - 25, z0 + 13.6), (x0 - 25, z0 - 2)]), -12.2, 12.2, BL); o = cut(o, yprism(tri([(x0 - 7.6, z0 + 5), (x0 - 7.6, z0 + 30), (x0 - 50, z0 + 30), (x0 - 50, z0 + 5)]), -9.4, 9.4, H)); p.append(bevel(tidy(o), .8, 1, 28))
    return J('Guard', [q for q in p if q])
def build_cylinder():                                                                       # eight chambers, eight flutes, stop notches, rear ratchet ring
    B, BD, K, H, BR, A, G = M['blu'], M['bld'], M['blk'], M['drk'], M['brs'], M['stl2'], M['gud']; p = []; xa, xb = V3(1064, 270, 21)[0], V3(1206, 270, 20)[0]; n = 8; R = CR_
    fr = lx(0, CZ, [(xa + .3, 0), (xa + .3, R - 2.8), (xa - 1, R - 2.8), (xa - 1, 0)], K, 96)
    o = lx(0, CZ, [(xa, 0), (xa, R - 2.6), (xa - 2.4, R - .4), (xa - 3, R), (xb + 14, R), (xb + 6, R - 1.4), (xb + 1, R - 4.4), (xb, R - 5), (xb, 0)], B, 112); L_ = xa - xb
    for i in range(n):
        a = math.radians(5 + i * 360 / n); cy, cz = math.cos(a), math.sin(a); rr = 8.0; d = R + 4.0; x9 = xb + L_ * .27
        f = lathe3(at3(xa + 4, cy * d, CZ + cz * d), at3(x9 - 5, cy * (d + 1.8), CZ + cz * (d + 1.8)), [(0, 0), (0, rr), (.8, rr), (.92, rr * .86), (1, rr * .4), (1, 0)], B, 40); o = cut(o, f)
        fr = cut(fr, f_ := lathe3(at3(xa + 4, cy * d, CZ + cz * d), at3(xa - 5, cy * d, CZ + cz * d), [(0, 0), (0, rr + .4), (1, rr + .4), (1, 0)], K, 40)); a2 = a + math.pi / n; cy, cz = math.cos(a2), math.sin(a2); o = cut(o, lathe3(at3(xa + 3, cy * 13.9, CZ + cz * 13.9), at3(xa - 12, cy * 13.9, CZ + cz * 13.9), [(0, 0), (0, 4.5), (1, 4.5), (1, 0)], H, 32)); fr = cut(fr, lathe3(at3(xa + 3, cy * 13.9, CZ + cz * 13.9), at3(xa - 12, cy * 13.9, CZ + cz * 13.9), [(0, 0), (0, 4.5), (1, 4.5), (1, 0)], H, 32))
        q = xprism([(R - 1.5, -2.3), (R + 3, -2.3), (R + 3, 2.3), (R - 1.5, 2.3)], xb + 17, xb + 12.4, K); q2 = rotx(q, math.degrees(a2)) if 0 else None
        import bmesh as _b
        def turn(ob, ang):
            c = at3(0, 0, CZ); 
            for v in ob.data.vertices: y, z = v.co.y - c.y, v.co.z - (at3(0, 0, 0).z); v.co.y = c.y + y * math.cos(ang) - z * math.sin(ang); v.co.z = c.z + y * math.sin(ang) + z * math.cos(ang)
            return ob
        o = cut(o, turn(q, a2))
        p.append(turn(xprism([(R - 1.6, -2.2), (R - 1.2, -2.2), (R - 1.2, 2.2), (R - 1.6, 2.2)], xb + 16.8, xb + 12.6, K), a2)); q = turn(xprism([(R - .2, -3.0), (R + .3, -2.6), (R + .3, 2.6), (R - .2, 3.0)], xa - 3.6, xa - 11, B), a2); p.append(bevel(q, .25, 1, 28))
        p += [lx(cy * 13.9, CZ + cz * 13.9, [(xa + .5, 3.7), (xa + .5, 4.6), (xa - 3, 4.6), (xa - 3, 3.7)], BR, 36), lathe3(at3(xa - 5, cy * 13.9, CZ + cz * 13.9), at3(xa - 11.6, cy * 13.9, CZ + cz * 13.9), [(0, 0), (.0, 1.2), (.4, 3.4), (1, 4.7), (1, 0)], M['cop'], 32)]
    p.append(fr); p.insert(0, bevel(tidy(o), .5, 1, 30)); T = tree(p[0]); p += [lx(0, CZ, [(xa + 2.2, 0), (xa + 2.2, 6.2), (xa - 1, 7.4), (xa - 1, 0)], K, 48), lx(0, CZ, [(xa + 3.4, 0), (xa + 3.4, 2.6), (xa, 2.6), (xa, 0)], A, 32), lx(0, CZ, [(xb + 1, 0), (xb + 1, R - 5.2), (xb - 1.6, R - 5.2), (xb - 1.6, 0)], M['gud'], 72)]
    for i in range(14): a = i * math.pi * 2 / 14; p.append(one([(xb - 1.5, (R - 6) * math.cos(a), CZ + (R - 6) * math.sin(a)), (xb - 2.3, (R - 7.6) * math.cos(a), CZ + (R - 7.6) * math.sin(a))], .8, A, 6))
    OPX['cyl'] = ((xa + xb) / 2, 0, CZ); return J('Cylinder', [q for q in p if q])
def build_rear():                                                                           # grey top strap, recoil shield, trigger frame, blue shoulder, copper contacts, rear sight
    B, BD, G, D, K, H, A, BR, CO, W_ = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['brs'], M['cop'], M['whd']; p = []; YT = 8.6
    q = plate([(1040, 160), (1074, 154.6), (1200, 151), (1208, 158), (1212, 170), (1212, 236), (1196, 218), (1194, 195), (1040, 202)], YT, YT, -1, G, 3.4); p += q; T = tree(q[0])
    RF = [(1212, 200), (1214, 240), (1226, 249), (1251, 234), (1282, 258), (1284, 268), (1284, 300), (1262, 350), (1206, 412), (1196, 424), (1190, 402), (1176, 380), (1160, 374), (1096, 386), (1078, 398), (1050, 420), (1056, 364), (1110, 359), (1180, 350.4), (1190, 344), (1206, 312), (1212, 280), (1206, 240)]
    q = plate(RF, 9.6, 9.6, -1, G, 2.6); [foldd(o_, -20, .3) for o_ in q]; p += q; TR = tree(q[0])
    xs = V3(1213, 262, 19)[0]; o = lx(0, CZ, [(xs + .8, 0), (xs + .8, 18.8), (xs + .2, 19.6), (xs - .8, 19.6), (xs - .8, 0)], M['brs2'], 88); p.append(cut(o, yprism([(xs - 9, -40), (xs + 9, -40), (xs + 9, CZ - 15), (xs - 9, CZ - 15)], -60, 60, D))); o = lx(0, CZ, [(xs - .6, 0), (xs - .6, 17), (xs - 14, 13), (xs - 14, 0)], D, 48); p.append(cut(o, yprism([(xs - 29, -40), (xs + 9, -40), (xs + 9, CZ - 13), (xs - 29, CZ - 13)], -60, 60, D)))
    xw = V3(1046, 360, 8)[0]; p.append(xprism([(-8, -21), (8, -21), (8, CZ - CR_ - .7), (-8, CZ - CR_ - .7)], xw, xs - 6, H)); p.append(xprism([(-8, CZ + CR_ + .5), (8, CZ + CR_ + .5), (8, 40), (-8, 40)], xw + 2, xs - 6, H)); p.append(xprism([(-8, CZ + CR_ - 1.2), (8, CZ + CR_ - 1.2), (8, 40), (-8, 40)], xs + 9, xs - 6, H)); p.append(xprism([(-8, -20), (8, -20), (8, 38), (-8, 38)], xs - 2, xs - 9, D))
    p += plate([(1217, 244), (1226, 249), (1251, 234), (1270, 249), (1282, 260), (1282, 266), (1258, 268.6), (1246, 300), (1240, 296), (1222, 272)], 9.6, 10.8, -1, B, 1.6)
    p += plate([(1228, 354), (1230, 346), (1246, 334), (1246, 330), (1253, 270), (1283, 268), (1283, 282), (1266, 330), (1240, 358), (1226, 372)], 9.6, 10.2, -1, G, .8)
    # trigger bow: near face, open middle
    q = plate([(1060, 404), (1078, 396), (1096, 388), (1160, 374.6), (1172, 376), (1186, 390), (1193, 408), (1193, 440), (1184, 462), (1160, 482), (1144, 489), (1066, 503), (1056, 500), (1046, 484), (1038, 470), (1030, 462), (1050, 440), (1066, 420)], 4.8, 4.8, -1, G, 1.4, holes_=([(1070.6, 412), (1084, 398), (1100, 394), (1160, 384), (1172, 390), (1184, 408), (1184, 436), (1174, 458), (1152, 476), (1140, 481), (1086, 490), (1074, 486), (1070, 478)],)); p += q
    for s in (1, -1):
        dk1 = lambda u, v, Y, r: (p.append(disc(u, v, Y, r * 1.3, .8, s, K, 32)), p.append(disc(u, v, Y + .3, r, .8, s, A, 32)), p.append(disc(u, v, Y + .5, r * .45, .7, s, K, 6)))
        # copper ribbon contact and its brass clip
        q = band([(1216, 283), (1220, 280), (1238, 282), (1241, 288), (1240, 294), (1219, 294)], 7, 13.2, BR, s); p.append(bevel(q, .5, 1, 28)); q = band([(1207, 325), (1224, 324), (1226, 330), (1206, 331)], 7, 13.0, BR, s); p.append(bevel(q, .5, 1, 28)); q = band([(1216, 312), (1226, 311), (1226, 328), (1214, 329)], 7, 12.4, BR, s); p.append(bevel(q, .4, 1, 28)); p.append(pl([(1217, 321), (1224, 320.4), (1223.6, 325), (1216.6, 325.4)], 12.5, .5, .1, M['whp'], s, .2))
        for i in range(6): p.append(one([(x, s * y, z) for x, y, z in (V3(1221 + i * 3.1, 293, 12.6), V3(1220 + i * 3.0, 301, 13.4), V3(1212 + i * 2.9, 314 - i * .8, 13.0), V3(1206.6 + i * 2.6, 327 - i * 1.0, 11.8))], .62, CO, 8))
        p.append(one([(x, s * y, z) for x, y, z in (V3(1216, 276, 11), V3(1222, 272, 12), V3(1230, 275, 12), V3(1238, 284, 12))], .5, BR, 8))
        p.append(txs('MN-6 / 0709', (1155, 185), (1196, 182.4), YT, s, W_, 6, 1)); p.append(rim([(1236, 262), (1240, 257), (1245, 262), (1244, 270), (1240, 275), (1236.4, 270), (1236, 262)], 10.9, s, W_, .28)); p.append(pl([(1239, 262), (1242, 262), (1241.4, 270), (1239.4, 270)], 10.85, .3, .05, W_, s, .1)); p.append(rim([(1232, 272), (1233, 276.6), (1236.6, 276)], 10.9, s, W_, .28)); p.append(rim([(1246, 270), (1246.6, 275), (1243, 276.6)], 10.9, s, W_, .28))
        dk1(1257, 299, 10.2, 1.7); p.append(disc(1140, 372, 9.7, 1.2, .3, s, D, 24)); addp(p, lnC(TR, [(1108, 361), (1186, 353), (1204, 350), (1226, 336), (1243, 312)], s, M['gyl'], .14, .1, 4)); addp(p, lnC(T, [(1086, 172), (1206, 168)], s, M['gyl'], .14, .1, 5)); addp(p, lnC(TR, [(1232, 372), (1230, 346), (1246, 334), (1254, 272)], s, K, .8, .12, 4))
        for u, v in ((1100, 184), (1204, 224 - 44)): sr2(p, u, v, T, s, 1.5)
    # rear sight block with green dots
    xr = V3(1166, 150, 5)[0]; zt = V3(1172, 153, 5)[2]; o = xprism([(-5, zt - 1), (5, zt - 1), (5, zt + 3.6), (4.2, zt + 3.6), (1.9, zt + 3.6), (1.5, zt + 2.6), (-1.5, zt + 2.6), (-1.9, zt + 3.6), (-4.2, zt + 3.6), (-5, zt + 2.4)], xr, xr - 9, D); p.append(bevel(tidy(o), .5, 1, 28)); o = xl([(-4.6, zt - 1), (4.6, zt - 1), (4.6, zt + 3), (3.8, zt + 3.0), (-3.8, zt + 3.0), (-4.6, zt + 3)], [(xr - 9, 1, 1, 0), (xr - 20, 1, .9, zt), (xr - 23, .9, .5, zt)], K); o = cut(o, xprism([(-2, zt + 2.4), (2, zt + 2.4), (2, zt + 9), (-2, zt + 9)], xr + 2, xr - 30, K)); p.append(bevel(tidy(o), .5, 1, 28))
    for s in (1, -1): p.append(cylx(s * 3.1, zt + 2.2, xr - 22.4, xr - 23.3, .8, M['grn'], .1, 16)); p.append(cylx(s * 3.1, zt + 2.2, xr + .15, xr - 2, .8, M['grn'], .1, 16)); p.append(disc(1184, 151, 4.9, 1.4, .7, s, A, 20))
    return J('Rear', [q for q in p if q])
def build_trigger():
    D, G = M['gud'], M['gry']; p = plate([(1120, 386), (1138, 384), (1157, 380), (1157, 398), (1154, 430), (1147, 455), (1138, 471), (1123, 468), (1132, 448), (1136, 424), (1133, 404)], 3.2, 3.2, -1, D, 1.3)
    for s in (1, -1): p.append(pl([(1142, 392), (1151, 391), (1150, 424), (1146, 440), (1142, 432)], 3.2, .5, .2, G, s, .3)); 
    for i in range(5): x, z = CAM.at_y(1136.6 - abs(i - 1.6) * 1.0, 408 + i * 9, 0)[:2]; p.append(one([(x - 1.8, -2.4, z), (x - 1.8, 2.4, z)], 1.1, G, 6))
    return J('Trigger', [q for q in p if q])
def build_hammer():                                                                         # spur hammer with a serrated thumb pad, copper leads and pivot
    D, G, A, CO, K = M['gud'], M['gry'], M['stl2'], M['cop'], M['blk']; p = plate([(1213, 192), (1220, 182), (1232, 175), (1256, 176), (1258.6, 178), (1258, 183), (1244, 188), (1236, 196), (1231, 210), (1238, 218), (1241, 228), (1256, 228), (1264, 234), (1266, 246), (1250, 252), (1222, 252), (1214, 236), (1212, 206)], 3.6, 3.6, -1, D, 1.3)
    p += plate([(1214, 190), (1220, 183), (1232, 176.4), (1236, 180), (1228, 188), (1222, 197)], 3.6, 4.6, -1, G, 1.0)
    for i in range(6): x, z = CAM.at_y(1234 + i * 4, 175.4 + i * .15, 0)[:2]; p.append(one([(x, -3, z - .7), (x, 3, z - .7)], .9, G, 6))
    for s in (1, -1): p += [disc(1228, 234.6, 4.2, 2.9, 1.2, s, G, 32), disc(1228, 234.6, 4.6, 1.7, 1.2, s, K, 24), disc(1228, 234.6, 4.9, .9, 1.2, s, A, 16)]; p += [one([(x, s * y, z) for x, y, z in (V3(1213 + i * 2, 206, 4), V3(1222 + i * 2, 216, 4.8), V3(1232 + i * 2, 226, 5.0), V3(1238 + i * 2, 233, 4))], .5, (CO, K, CO)[i], 8) for i in range(3)]
    return J('Hammer', [q for q in p if q])
def build_grip():                                                                           # moulded grip lofted between traced front and back edges, inlaid panel, flared foot
    R_, RD, B, G, D, K, A, H, W_, N_ = M['rub'], M['rbd'], M['blu'], M['gry'], M['gud'], M['blk'], M['stl2'], M['drk'], M['whd'], M['hon']; p = []
    FR = [(1284, 268), (1270, 312), (1247, 350), (1214, 386), (1200, 424), (1191, 446), (1201, 478), (1204, 492), (1214, 510), (1215, 534), (1212, 556), (1213, 580), (1222, 594), (1224, 602)]; BK = [(1291, 262), (1289, 300), (1301, 346), (1320, 380), (1331, 404), (1336, 440), (1339, 480), (1341, 520), (1342, 556), (1340, 566)]
    f_ = [V3(u, v, [11, 11, 11, 11, 9, 4][i] if i < 6 else 0)[::2] for i, (u, v) in enumerate(FR)]; b_ = [V3(u, v, 4)[::2] for u, v in BK]
    def at(L, t):
        D_ = [0]; 
        for a, b in zip(L, L[1:]): D_.append(D_[-1] + math.dist(a, b))
        d = t * D_[-1]; i = max(i for i in range(len(D_)) if D_[i] <= d + 1e-9); i = min(i, len(L) - 2); k = (d - D_[i]) / max(1e-9, D_[i + 1] - D_[i]); return (L[i][0] + (L[i + 1][0] - L[i][0]) * k, L[i][1] + (L[i + 1][1] - L[i][1]) * k)
    n, m_ = 60, 48; V = []; HW = lambda t: 9.8 + 3.8 * math.sin(min(1, t * 1.25) * math.pi / 2) + .5 * math.cos(t * 14)
    for j in range(n + 1):
        t = j / n; a, b = at(f_, t), at(b_, t); w = HW(t)
        for i in range(m_):
            th = 2 * math.pi * i / m_; c, s_ = math.cos(th), math.sin(th); e = 2 / 2.7; q = math.copysign(abs(c) ** e, c); y = w * math.copysign(abs(s_) ** e, s_) * (1 - .12 * q); k = .5 - .5 * q; V.append(tuple(at3(a[0] + (b[0] - a[0]) * k, y, a[1] + (b[1] - a[1]) * k)))
    F = [(j * m_ + i, j * m_ + (i + 1) % m_, (j + 1) * m_ + (i + 1) % m_, (j + 1) * m_ + i) for j in range(n) for i in range(m_)] + [tuple(range(m_))[::-1], tuple(range(n * m_, (n + 1) * m_))]
    o = mat(_mesh('grip', V, F, R_), R_); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(o.data); b.free(); p.append(o); T = tree(o)
    PN = [(1281, 389), (1295, 388), (1304, 396), (1321, 412), (1328, 430), (1332, 470), (1337, 520), (1336, 540), (1330, 554), (1292, 574), (1284, 573), (1279, 564), (1278, 550), (1291, 532), (1289, 512), (1284, 503), (1270, 499), (1254, 438), (1257, 426)]
    p += plate([(1284, 268), (1290, 266), (1290, 282), (1279, 316), (1250, 364), (1222, 398), (1210, 420), (1203, 420), (1214, 386), (1248, 350), (1272, 312)], 12.2, 12.2, -1, M['bld'], 2.6)
    for s in (1, -1):
        q = conf(PN, T, s, .35, RD, 4, 1.2); p.append(q); addp(p, lnC(T, PN + PN[:1], s, K, .75, .45, 3))
        hexes(p, [(1283, 393), (1294, 391), (1306, 400), (1290, 424), (1266, 462), (1258, 436), (1261, 426)], T, s, N_, 1.7, 3.2, .16); hexes(p, [(1294, 546), (1331, 526), (1333, 540), (1328, 550), (1292, 570), (1285, 566), (1283, 552)], T, s, N_, 1.5, 2.9, .14)
        for r, h, m in ((13.6, .75, K), (12.6, 1.1, D)): Q = [(1304 + r * math.cos(i * math.pi / 14), 462 + r * 1.38 * math.sin(i * math.pi / 14)) for i in range(28)]; p.append(conf(Q, T, s, h, m, 4, .8))
        TD = tree(p[-1]); 
        for L in ([(1303, 476), (1304, 450)], [(1303, 470), (1295, 460), (1294, 453)], [(1304, 466), (1312, 457), (1313, 450)], [(1303, 474), (1297, 469), (1293, 464)], [(1303, 472), (1311, 467), (1314, 461)]): addp(p, lnC(T, L, s, K, .7, 1.25, 3))
        p.append(conf([(1325, 498), (1327.6, 496), (1329, 522), (1326.6, 523)], T, s, .55, K, 5, .5)); [p.append(conf([(1330.6, 495 + i * 5), (1333.6, 494.4 + i * 5), (1334, 498 + i * 5), (1331, 498.6 + i * 5)], T, s, .55, K, 5, .5)) for i in range(5)]
        p.append(conf([(1219, 389), (1247, 362), (1254, 366), (1238, 398), (1226, 395)], T, s, .9, M['bll'], 4, 1.2)); p.append(conf([(1249, 360), (1258, 352), (1270, 334), (1281, 304), (1284, 310), (1278, 340), (1266, 362), (1256, 366)], T, s, .6, M['blg'], 4, 1.0))
        addp(p, lnC(T, [(1249, 360), (1256, 366), (1266, 362), (1279, 338), (1285, 300)], s, K, .8, .7, 3))
    # foot: grey wedge collar and blue base
    o = xx = None; wF, wR = 8.6, 13.6
    def foot(P, w0, w1, m, bv):
        q = yprism(tri(mx(P, 10)), -30, 30, m); xa, xb = V3(1243, 630, 10)[0], V3(1350, 600, 0)[0]; Q = [(xa + .1, w0), (xa - 12, w1), (xb - 30, w1), (xb - 30, -w1), (xa - 12, -w1), (xa + .1, -w0)]; c = zcut(Q, m); q = cut(q, c, op='INTERSECT'); return bevel(tidy(q), bv, 1, 28)
    p.append(foot([(1243, 602), (1300, 592), (1340, 566), (1346, 558), (1351, 564), (1333, 598), (1290, 620), (1243, 630)], wF + .4, wR + .6, G, 2.0)); p.append(foot([(1243, 631), (1290, 621), (1333, 600), (1351, 566), (1355, 612), (1318, 634), (1278, 649), (1266, 650), (1243, 640)], wF, wR, B, 2.4))
    for s in (1, -1): p += [disc(1346, 597, wR + .1, 4.4, .6, s, K, 40), disc(1346, 597, wR + .5, 3.2, .8, s, M['bll'], 36), disc(1346, 597, wR + .8, 1.4, .8, s, K, 20)]
    return J('Grip', [q for q in p if q])
def zcut(Q, m):
    n = len(Q); V = [tuple(at3(x, y, z)) for z in (-200, 20) for x, y in Q]; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]; o = mat(_mesh('zc', V, F, m), m); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(o.data); b.free(); return o
def build_optic():                                                                          # open holographic sight: thin hood, clear window, clamp base
    B, BD, G, D, K, H, A, W_, C = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd'], M['cya']; p = []; Y = YO
    PH = [(881, 150), (882, 118), (891, 78), (893, 64), (900, 59.6), (930, 59.6), (938, 66), (957, 110), (962, 114), (982, 115), (983, 148)]; xf, xb = V3(881, 130, Y)[0], V3(983, 130, Y)[0]; zb, zt = V3(881, 150, Y)[2], V3(900, 60, Y)[2]; zw = V3(881, 121, Y)[2]
    o = yprism(tri(mx(PH, Y)), -Y, Y, B); WQ = [(-Y + 1.7, zw + 1), (Y - 1.7, zw + 1), (Y - 1.7, zt - 8), (Y - 4.2, zt - 1.7), (-Y + 4.2, zt - 1.7), (-Y + 1.7, zt - 8)]; o = cut(o, xprism(WQ, xf + 20, xb - 20, D))
    for s in (1, -1): o = cut(o, xprism([(s * (Y - 3.6), zt + 4), (s * (Y + 5), zt + 4), (s * (Y + 5), zt - 8)], xf + 20, xb - 20, B))
    p.append(bevel(tidy(o), .8, 2, 28)); T = tree(p[0])
    # grey window bezel (front, following the slanted face) and inner liner
    a, c = V3(881.6, 119, Y), V3(892.6, 66, Y); sl_ = lambda z: a[0] + (c[0] - a[0]) * (z - a[2]) / (c[2] - a[2]); BZ_ = [(-Y + .4, zw), (Y - .4, zw), (Y - .4, zt - 8), (Y - 3.6, zt - .6), (-Y + 3.6, zt - .6), (-Y + .4, zt - 8)]
    p.append(join('bz', [one([(sl_(z) + .4, y, z), (sl_(z2) + .4, y2, z2)], .75, G, 8) for (y, z), (y2, z2) in zip(BZ_, BZ_[1:] + BZ_[:1])])); xm = sl_(zw + 10) - 8; GPN.append(xprism([(y * .86, zw + 1.2 + (z - zw) * .955) for y, z in BZ_], xm + .3, xm - .3, M['lens']))
    p.append(bevel(xprism([(-Y + .6, zb + 1.4), (Y - .6, zb + 1.4), (Y - .6, zw - 1.4), (-Y + .6, zw - 1.4)], xf + 1.6, xf - 3, G), .5, 1, 28)); p.append(bevel(xprism([(-Y + 2.2, zb + 2.6), (Y - 2.2, zb + 2.6), (Y - 2.2, zw - 2.8), (-Y + 2.2, zw - 2.8)], xf + 2.3, xf - 1, D), .4, 1, 28))
    # tail block and foot
    q = plate([(983, 114.6), (1004, 114), (1013, 122), (1013, 143), (984, 146)], Y, Y - .6, -1, B, 1.4); p += q; p += plate([(983, 145), (1013, 143), (1013, 150), (984, 152)], Y, Y - 1, -1, D, .7)
    CB = [(881, 150), (983, 148), (983, 169), (881, 175)]; q = plate(CB, Y + .9, Y + .9, -1, G, 1.2); q[0] = cut(q[0], xprism([(-9.9, 40), (9.9, 40), (9.9, zb - 3), (-9.9, zb - 3)], xf + 20, xb - 30, D)); p += q; TB = tree(q[0]); p += plate([(966, 156), (1014, 160), (1000, 164), (966, 166)], 9, 8.4, -1, D, .6); p.append(xprism([(-8, 47), (8, 47), (8, zb - 1), (-8, zb - 1)], xf - 4, xb + 2, H))
    zc = zw + (zt - zw) * .47; xr = xm + .5
    for s in (1, -1):
        q = band([(899, 127), (951, 125), (953, 146), (900, 149)], 8, Y + .5, K, s); p.append(bevel(q, .3, 1, 28)); q = band([(901, 129), (949, 127), (951, 144.6), (902, 147)], 8, Y + 1.4, D, s); p.append(bevel(q, .8, 1, 28)); T_ = tree(q)
        for u, v in ((912, 138), (943, 136)): p += [disc(u, v, Y + 1.6, 3.0, .8, s, K, 32), disc(u, v, Y + 2.6, 2.5, 1.6, s, A, 32), disc(u, v, Y + 2.8, 1.5, .8, s, D, 6)]
        for u, v, r, Y_ in ((891, 135, 1.6, Y), (971, 129.6, 2.3, Y), (893, 162, 2.5, Y + .9), (972, 158.6, 2.5, Y + .9)): p += [disc(u, v, Y_ + .05, r * 1.25, .7, s, K, 32), disc(u, v, Y_ + .35, r, .8, s, A, 32), disc(u, v, Y_ + .5, r * .5, .7, s, K, 6)]
        p.append(pl([(901, 119.4), (938, 118), (938, 119.6), (901, 121)], Y, .3, .05, C, s, .1)); Q = [(912.4 + 7.2 * math.cos(i * math.pi / 16), 98 + 9 * math.sin(i * math.pi / 16)) for i in range(33)]; [p.append(rim(L, Y + .1, s, C, .13)) for L in (Q, [(912.6, 86), (912.6, 92)], [(912, 104), (912, 110)], [(902.6, 98.6), (908, 98.3)], [(917, 97.6), (922, 97.3)])]; p.append(pl([(953, 131), (960, 130.6), (960, 134.6), (953, 135)], Y, .3, .05, D, s, .1))

    L_ = lambda Q, r: [GLW.append(one([(xr, *a), (xr, *b)], r, C, 6)) for a, b in zip(Q, Q[1:])]; L_([(3.0 * math.cos(i * math.pi / 14), zc + 3.0 * math.sin(i * math.pi / 14)) for i in range(29)], .1)
    for g in (1, -1): L_([(g * 3.6, zc), (g * 6.8, zc)], .12); L_([(0, zc + g * 3.6), (0, zc + g * 6.4)], .12)
    GLW.append(lx(0, zc, [(xr + .3, 0), (xr + .3, .32), (xr - .1, .32), (xr - .1, 0)], C, 14)); L_([(-1.6, zc - 7), (1.6, zc - 7)], .1); OPX['x'] = xr; OPX['c'] = (0, zc); print('OPTIC', xr, zc)
    return J('Optic', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('mnx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#506b92', '#465f84', {'metal': 0.3, 'rough': 0.46, 'wear': '#a9bcd2', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bll', '#8692a8', '#79859b', {'metal': 0.35, 'rough': 0.45, 'wear': '#c2cede', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#2b3c54', '#25344a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3f5061', '#384857', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#857250', '#6f5e41', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#8c6a55', '#7c5c49', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100500 + i, **k)
    energy('cya', '#8ff0ff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('mnx_frs_gls', '#7fe6e6', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Brake', build_brake), ('Frame', build_frame), ('Works', build_works), ('Shroud', build_shroud), ('Guard', build_guard), ('Cylinder', build_cylinder), ('Rear', build_rear), ('Trigger', build_trigger), ('Hammer', build_hammer), ('Grip', build_grip), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1262, 470, 0); pr('TRIG', 1136, 425, 0); pr('FORE', 600, 490, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'MISTA NASTY', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*V3(1146, 382, 0)), 'Hammer': at3(*V3(1228, 235, 0)), 'Cylinder': at3(*OPX.get('cyl', (-360, 0, 10)))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
