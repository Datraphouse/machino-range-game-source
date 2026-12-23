# LAZZER BLAZZER coil-cell laser rifle (game id lzb, build id lzx). Traced through the photo camera (refcam/lzx_vp.py) on Rare Grade/Lazzer Blazzer.jpg. Maker words and marks are our own.
# Moving: Battery (with GlowCyanBat and OpticFrostBat), Trigger. Glow: GlowCyan (four cells, hologram, gauge); glass: OpticGlass (cell windows, hologram pane).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'lzx_vp.py'\""))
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
ZL = 41.4                                                                                   # lens and buffer tube axis height
GBT, GNP, GCB = [], [], []                                                                  # battery glow, indicator bars, battery glass
VA = lambda u: 362.4 - (u - 13) * .0492                                                     # bore axis in the photo
def rp(u, p): return CAM.at_y(u, VA(u) - p, 0)[1] - CAM.at_y(u, VA(u), 0)[1]
def xb(u): return CAM.at_y(u, VA(u), 0)[0]
def BLK(e=0): return hs([(19 + e * .6, 36 + e), (28 + e, 26 + e * .4), (28 + e, -20 - e * .4), (17 + e * .6, -42 - e)])
def RCV(e=0): return hs([(9 + e * .4, 75.4 + e), (19.6 + e * .6, 69 + e * .8), (26 + e, 61 + e * .3), (28.4 + e, 50), (28.4 + e, -22), (24 + e, -34 - e * .4), (15 + e, -44 - e)])
def cylz(x, y, z0, z1, prof, m, n=40): return lathe3(at3(x, y, z0), at3(x, y, z1), prof, m, n)
def helix(x, y, z0, z1, r, N, w, m): return one([(x + r * math.cos(2 * math.pi * i / 18), y + r * math.sin(2 * math.pi * i / 18), z0 + (z1 - z0) * i / (18 * N)) for i in range(18 * N + 1)], w, m, 6)
def helx(y, z, x0, x1, r, N, w, m): return one([(x0 + (x1 - x0) * i / (18 * N), y + r * math.cos(2 * math.pi * i / 18), z + r * math.sin(2 * math.pi * i / 18)) for i in range(18 * N + 1)], w, m, 6)
def band(P, Y0, Y1, m, s=1): return yprism(tri(mx(P, (Y0 + Y1) / 2)), min(s * Y0, s * Y1), max(s * Y0, s * Y1), m)
def build_barrel():                                                                         # stepped emitter: tip, collars, knurled ring, tapered shoulder, long sleeve
    A, H, K, D = M['stl'], M['drk'], M['blk'], M['gud']; p = []
    ST = [(12, 8.4), (13.4, 10.4), (27.6, 10.6), (28.8, 8.6), (30.6, 8.4), (31.4, 11.6), (38.4, 13.4), (39, 15.0), (41, 16.2), (63.6, 16.6), (64, 20.6), (74, 27.2), (84, 27.4), (88.6, 31.2), (91.6, 31.6)]
    S2 = [(116, 31.4), (119, 27.8), (133, 27.6), (137.6, 29.6), (146.6, 34.8), (151, 34.8), (151.6, 34.2), (152.8, 34.2), (153.4, 34.8), (262, 33.6)]
    f = lambda L: [(xb(u), rp(u, r)) for u, r in L]; a = f(ST); b = f(S2)
    p.append(lx(0, 0, [(a[0][0], 2.4)] + a + [(a[-1][0], 6), (a[0][0] - 12, 2.4), (a[0][0], 2.4)], A, 96)); p.append(lx(0, 0, [(a[-1][0], 0), (a[-1][0], a[-1][1] - .5), (b[0][0], b[0][1] - .5), (b[0][0], 0)], D, 80)); p.append(lx(0, 0, [(b[0][0], 0)] + b + [(b[-1][0] - 12, b[-1][1]), (b[-1][0] - 12, 0)], A, 96))
    p.append(lx(0, 0, [(a[0][0] - 3, 0), (a[0][0] - 3, 2.6), (a[0][0] - 14, 2.6), (a[0][0] - 14, 0)], H, 24)); GLW.append(lx(0, 0, [(a[0][0] - 2.0, 0), (a[0][0] - 2.0, 2.3), (a[0][0] - 3.4, 2.3), (a[0][0] - 3.4, 0)], M['cya'], 24))
    x0, x1, r = a[-1][0], b[0][0], a[-1][1] - .4; N = 44
    for d in (1, -1):
        for i in range(N): t0 = 2 * math.pi * i / N; p.append(one([(x0 + (x1 - x0) * j / 5, r * math.cos(t0 + d * .42 * j / 5), r * math.sin(t0 + d * .42 * j / 5)) for j in range(6)], .36, A, 4))
    p.append(lx(0, 0, [(xb(151.7), rp(151.7, 34.0)), (xb(151.7), rp(151.7, 34.5)), (xb(152.8), rp(152.8, 34.5)), (xb(152.8), rp(152.8, 34.0))], M['blu'], 72)); T = tree(p[2])
    for s in (1, -1):
        for i, t_ in enumerate(('EMITTER SLEEVE LB', 'CLASS IV BEAM', 'NO SERVICE HOT')): p.append(txs(t_, (230.6, 354 + i * 3), (230.6 + (24, 22, 23)[i], 352.8 + i * 3), 17.7, s, M['wht'], 2.0, .85))
    return J('Barrel', [q for q in p if q])
def build_rail():                                                                           # full-length top rail with a solid nose, side lip, sloping tail strap
    G, D, K, S_, A = M['gry'], M['gud'], M['blk'], M['rim'], M['stl']; p = []; xe = X_(838, 197, 14)
    o = xprism(hs([(15.6, 78.6), (17.6, 77.0), (17.6, 73.6), (13.4, 71.6), (13.0, 67.4), (11.6, 66.0)]), -50.4, xe - 14, G); p.append(fin(o, .5)); o = xprism(hs([(14.0, 72.2), (13.7, 67.2), (12.2, 65.8)]), -52, xe - 12, D); p.append(fin(o, .5)); T = tree(p[0])
    o = xprism(hs([(11.6, 92.0), (15.4, 89.2), (15.4, 77.6)]), -54.4, -125, G); o = cut(o, yprism(tri(mx([(100, 170), (205.6, 180), (229.6, 206.4), (229, 215), (100, 215)], 15)), -40, 40, G), op='INTERSECT'); p.append(fin(o, .8)); T1 = tree(p[-1])
    x0 = X_(212, 190, 11); o = xprism(hs([(9.6, 87.4), (11.0, 86.0), (11.0, 83.2), (8.6, 81.6), (8.6, 77.6)]), x0 + 2, xe, D); p.append(fin(o, .4)); xa = X_(217, 180, 10.6); pt = (X_(217, 180, 10.6) - X_(287, 179.4, 10.6)) / 3; n = int((xa - xe) / pt) + 1
    for i in range(n):
        x = xa - i * pt
        if x - pt * .56 < xe - 1: break
        o = xprism(hs([(8.8, 91.6), (11.0, 89.6), (11.0, 86.6), (9.4, 85.4)]), x, x - pt * .56, G); p.append(bevel(o, .5, 1, 30))
    # sloping tail strap down to the receiver bridge
    P = [(836, 199.6), (866, 198.8), (906, 214), (905, 219.6), (870, 219.4), (840, 206.6)]; o = cq(P, 15.6, 15.6, 2.0, G, r=.6); p.append(fin(o, .6)); T2 = tree(p[-1])
    o = cq([(900, 213.4), (956, 211.8), (959.4, 213.6), (959.4, 219.4), (902, 220.6)], 20.5, 20.5, 1.6, G, r=.5); p.append(fin(o, .6)); p.append(lathe3(at3(X_(932, 213, 10), 9, 66.2), at3(X_(932, 213, 10), 9, 70.4), [(0, 5.4), (.8, 5.4), (1, 4.6), (1, 2), (.7, 2), (.7, 0)], M['brs'], 40))
    for s in (1, -1):
        p += [dk(134, 197, 15.6, 5.6, 1.4, s, K, 40), dk(134, 197, 16.1, 4.4, 1.6, s, A, 40), dk(134, 197, 16.3, 1.9, 1.4, s, K, 6)]
        addp(p, lnC(T, [(112, 208.4), (420, 205.2), (640, 202.6), (820, 200.4)], s, S_, .34, .06, 9), lnC(T1, [(122, 182), (122, 206)], s, K, .5, .1, 4), lnC(T1, [(205, 182), (228, 206)], s, S_, .4, .08, 4), lnC(T2, [(842, 200.6), (866, 200), (904, 214.8)], s, S_, .34, .06, 5)); p.append(rim([(111, 216), (420, 213), (700, 209.6), (830, 208)], 14.0, s, K, .9))
    return J('Rail', [q for q in p if q])
def build_cradle():                                                                         # grey cradle under the rail holding the recoil tube, blue end block with emblem
    G, D, K, S_, A, B, W_ = M['gry'], M['gud'], M['blk'], M['rim'], M['stl'], M['blu'], M['wht']; p = []; W = 12.8
    P = [(109, 234), (161, 233), (167, 237.6), (178, 237.6), (182, 233), (230, 231), (233.6, 236), (235, 250), (250, 264), (451, 258), (467.6, 243), (468, 229), (521, 227), (526, 233), (527.6, 242), (541, 257), (612, 255), (612, 271.6), (262, 279), (209, 280.4), (201, 268), (153, 269)]
    o = cq(P, W, W, 3.0, G, r=.5); p.append(fin(o, .6)); T = tree(p[-1]); o = cq([(112, 235), (124, 235), (158, 267), (199, 266.6), (208, 278), (330, 275), (330, 262), (160, 262)], W - 3, W - 3, 1, D); p.append(fin(o, .4))
    E_ = [(610, 255), (629, 238), (629, 226), (641, 224.4), (645, 228), (651, 228), (654, 224), (683, 223), (683, 270.8), (610, 272.4)]; o = cq(E_, W + 1.6, W + 1.6, 3.2, B, r=.6); p.append(fin(o, .7)); T1 = tree(p[-1])
    for s in (1, -1):
        addp(p, lnC(T, [(235, 251), (250, 264.8), (451, 258.8), (467.6, 243.8)], s, S_, .34, .08, 6), lnC(T, [(527.6, 243), (541, 257.8), (608, 255.8)], s, S_, .34, .08, 6), lnC(T, [(112, 235), (159, 234)], s, S_, .3, .06, 6), lnC(T, [(262, 275), (420, 270.6), (606, 264.6)], s, K, .5, .1, 7), lnC(T1, [(612, 255.6), (630, 239), (630, 227)], s, S_, .34, .08, 4)); p += wing(652, 246, 11, W + 1.8, s, W_); p.append(txs('BLAZZER', (643, 262.4), (662, 261.6), W + 1.8, s, W_, 2.6, .9)); p += [dk(675, 241, W + 1.8, 8.6, 1.4, s, K, 40), dk(675, 241, W + 3.4, 7.2, 3, s, D, 40)]; p.append(pl([(668, 240), (682, 239.4), (682, 242), (668, 242.6)], W + 3.6, 1, .1, K, s, .2))
    # recoil tube with stepped collars and a knurled ring
    zc = 55.6; Q = [(235, 7.6), (246, 7.8), (246.6, 10), (252, 10.2), (252.6, 12.2), (258, 13.4), (259, 15.6), (262, 16.0), (312, 15.8), (314, 13.6), (320, 13.2), (321, 11.8), (326, 11.4), (335, 11.6), (336, 12.0), (640, 11.6)]; k = lambda u: 1 / 1.7; f = [(X_(u, 247 - (u - 290) * .026, 0), r / (1.72 + (u - 290) * .0004)) for u, r in Q]; p.append(lx(0, zc, [(f[0][0], 0)] + f + [(f[-1][0], 0)], M['chr'], 64)); p.append(lx(0, zc, [(X_(256, 248, 0), 0), (X_(256, 248, 0), 9.0), (X_(258, 248, 0), 9.2), (X_(258, 248, 0), 0)], K, 56)); x0, x1 = X_(327, 246, 0), X_(334, 246, 0)
    for i in range(30): a = 2 * math.pi * i / 30; p.append(one([(x0, 6.7 * math.cos(a), zc + 6.7 * math.sin(a)), (x1, 6.7 * math.cos(a), zc + 6.7 * math.sin(a))], .4, K, 5))
    return J('Cradle', [q for q in p if q])
CW = [[(283.4, 298.6), (285.6, 297.4), (333, 296.2), (344, 305), (348.6, 391), (340, 404), (292.6, 408.8), (283.4, 399), (277.2, 308)], [(355, 303.6), (360.6, 294.8), (408.6, 293), (418, 303), (422.6, 389.6), (414, 401.6), (370, 404.8), (360, 396)], [(429, 302.6), (437.6, 293), (481, 291), (491.8, 300), (496, 386), (487, 397.6), (443, 400.8), (434, 392)], [(501, 299), (507, 289.8), (551, 288.4), (561, 298), (565.6, 381), (554, 394), (514, 396), (505, 387)]]
CC = [(309, 353), (381, 348.6), (452, 344.4), (524, 340.6)]
def build_block():                                                                          # coil block: eight-sided shell, four capsule windows, chevron heat vents, front plate with lugs
    B, BD, D, K, H, A, S_, E_, W_, G = M['blu'], M['bld'], M['gud'], M['blk'], M['drk'], M['stl'], M['rim'], M['bed'], M['wht'], M['gry']; p = []; xf, xr = -128.0, X_(737, 330, 28)
    o = xprism(BLK(), xf, xr, B)
    for Q in CW: o = cut2(o, mx(cr(Q, 1, .06), 28), 9.6, D)
    CH = lambda a, e=0: [(a + 1 - e, 281 - e), (a + 16 + e, 280 - e), (a + 27 + e, 311), (a + 24.6 + e, 322), (a + 24.6 + e, 352), (a + 28 + e, 362), (a + 18 + e, 398 + e), (a + 8 - e, 399 + e), (a + 15.6 - e, 364), (a + 9.6 - e, 355), (a + 8.6 - e, 324), (a + 12.6 - e, 315)]
    SH = [(562.6, 277), (640, 273.6), (659, 308), (662, 332), (662, 369), (641, 400), (571.6, 404), (579, 365), (567, 356), (566, 323), (575, 316)]
    pn = skin_(BLK(1.8), SH, 28.6, G); AV = (567, 586, 604.6, 623.4)
    for a in AV: o = cut2(o, mx(CH(a, -1), 27), 12, K); pn = cut2(pn, mx(CH(a), 28), 5, K)
    p += [fin(o, .8), fin(pn, .6)]; T = tree(p[0]); T2 = tree(p[1])
    for s in (1, -1):
        for a in AV:
            fn = []; c = CH(a); addp(p, lnC(T2, [(a + 1, 281), (a + 16, 280), (a + 27, 311), (a + 24.6, 322), (a + 24.6, 352), (a + 28, 362), (a + 18, 398)], s, A, .36, .1, 5), lnC(T2, [(a + 1, 281), (a + 13.0, 315), (a + 9, 324), (a + 10, 355), (a + 16, 364), (a + 8.4, 399)], s, A, .5, .14, 5))
            for i in range(14):
                v = 285 + i * 8.6; g = lambda q, L: next(u0 + (u1 - u0) * (q - v0) / (v1 - v0) for (u0, v0), (u1, v1) in zip(L, L[1:]) if v0 <= q <= v1); l_ = g(v, [(a + 1, 280), (a + 12.6, 315), (a + 8.6, 324), (a + 9.6, 355), (a + 15.6, 364), (a + 8, 400)]); r_ = g(v, [(a + 16, 279), (a + 27, 311), (a + 24.6, 322), (a + 24.6, 352), (a + 28, 362), (a + 18, 400)])
                fn.append(pl([(l_ - .5, v), (r_ + .5, v - .8), (r_ + .5, v + 1.2), (l_ - .5, v + 2.0)], 29, 14, .1, G, s, .2))
            o = join('fins', fn); o = cut(o, xprism(BLK(-.6), xf + 5, xr - 5, G), op='INTERSECT'); p.append(o)
        for Q in CW: addp(p, lnC(T, [((u - sum(q[0] for q in Q) / len(Q)) * 1.03 + sum(q[0] for q in Q) / len(Q), (v - 348) * 1.02 + 348) for u, v in cr(Q, 1, .06)] + [((Q[0][0] - sum(q[0] for q in Q) / len(Q)) * 1.03 + sum(q[0] for q in Q) / len(Q), (Q[0][1] - 348) * 1.02 + 348)], s, K, .7, .1, 4))
        for (u, v), (a, b) in zip(((294, 291), (369.6, 288.4), (443, 286.4), (513.4, 284.4)), ((302, 415.6), (377.4, 410.6), (450, 406), (521, 402))): addp(p, drape(pl([(u, v - 1.6), (u + 26.6, v - 2.8), (u + 27, v + .8), (u + .6, v + 2)], 30, .7, .05, W_, s, .1), T, s, .16), drape(pl([(a, b - 1.8), (a + 27, b - 3.6), (a + 27.4, b), (a + .6, b + 2)], 30, .7, .05, W_, s, .1), T, s, .16))
        addp(p, lnC(T, [(272, 301.4), (400, 297), (562, 291)][:1] + [(278, 301.2)], s, E_, .3, .06, 3), lnC(T, [(566, 295), (572, 294.8)], s, E_, .3, .06, 3), lnC(T, [(662, 293), (680, 292.4)], s, E_, .3, .06, 3), lnC(T, [(268, 284.6), (420, 280), (560, 274.8)], s, E_, .34, .06, 7)); p += vt('BLAZZER 10', (667.4, 354), (666.2, 304), 5.4, 28.1, s, W_, .34); p.append(rim([(666.6, 374), (666.3, 357)], 28.2, s, W_, .5))
        for i, t_ in enumerate(('CELL BUS 4 x 40', 'VENT CLEAR 200 MM', 'KEEP DRY')): p.append(txs(t_, (699, 342 + i * 3.6), (699 + (22, 24, 17)[i], 341 + i * 3.6), 28.2, s, W_, 2.2, .85))
        p += [dk(704, 382, 26.6, 6.0, 1.4, s, K, 36), dk(704, 382, 26.4, 4.4, 2.4, s, H, 32)]
    # front plate, corner ribs and bolt lugs
    o = xprism(BLK(1.0), xf + 8.4, xf - .4, K); o = cut(o, lx(0, 0, [(xf + 20, 0), (xf + 20, 20.4), (xf + 1.4, 20.4), (xf + 1.4, 0)], K, 72)); p.append(fin(o, 1.2)); o = xprism(BLK(-5), xf + 10.4, xf + 6, D); o = cut(o, lx(0, 0, [(xf + 20, 0), (xf + 20, 19.8), (xf, 19.8), (xf, 0)], K, 72)); p.append(fin(o, .8))
    for u, v, L in ((237.6, 298, [(225, 289), (250, 288.6), (258, 296), (256, 309), (225, 309.4), (219.6, 303), (219.4, 295)]), (241.4, 403.6, [(230, 395.6), (252, 394), (258, 400), (257, 412), (230, 412.6), (224.4, 407), (224.2, 401)])):
        for s in (1, -1): c = CAM.at_y(u, v, 18); o = band(cr(L, 1, .12), 14.4, 20.6, K, s); o = cut(o, lathe3(at3(c[0], 0, c[1]), at3(c[0], s * 40, c[1]), [(0, 0), (0, 3.1), (1, 3.1), (1, 0)], K, 32)); p.append(fin(o, .7))
    for u in (246, 249):
        v = 316 if u == 246 else 392; x = X_(u, v, 14); z = CAM.at_y(u, v, 14)[1]
        for s in (1, -1): p.append(xprism([(s * 12, z + 5), (s * 20, z + 5), (s * 20, z - 5), (s * 12, z - 5)], x + 4, x - 8, K))
    return J('Block', [q for q in p if q])
def build_cells():                                                                          # four plasma cells: steel caps, wound coil, trailing lead, bubble glass
    A, D, K, C, S_ = M['stl'], M['gud'], M['blk'], M['cya'], M['rim']; p = []
    for (u, v), Q in zip(CC, CW):
        for s in (1, -1):
            Y = 18.4; x, z = CAM.at_y(u, v, Y)[:2]; z1, z0 = CAM.at_y(u, v - 47, Y)[1], CAM.at_y(u, v + 45, Y)[1]; H = z1 - z0; y = s * Y
            p.append(cylz(x, y, z1, z1 - H * .12, [(0, 0), (0, 6.4), (.1, 6.9), (.8, 6.9), (1, 5.4), (1, 0)], A)); p.append(cylz(x, y, z1 - H * .12, z1 - H * .16, [(0, 0), (0, 4.6), (1, 4.0), (1, 0)], D)); p.append(cylz(x, y, z0 + H * .115, z0, [(0, 0), (0, 7.4), (.1, 7.9), (.9, 7.9), (1, 7.2), (1, 0)], A)); GLW.append(cylz(x, y, z1 - H * .15, z0 + H * .115, [(0, 0), (0, 6.6), (.04, 7.6), (.27, 7.6), (.28, 6.3), (.73, 6.3), (.74, 7.6), (.96, 7.6), (1, 7.0), (1, 0)], C, 40))
            p.append(helix(x, y, z1 - H * .355, z0 + H * .33, 7.2, 13, .62, A)); q = one([(x - 3 + (0, -1, -3.6, -5.0, -5.6)[i], y + s * (7.4, 7.2, 6.2, 5.2, 4.2)[i], z0 + H * (.33, .26, .18, .1, .03)[i]) for i in range(5)], .5, A, 8); p.append(q)
            GLW.append(pl([(Q[2][0] - 18 if len(Q) > 8 else Q[2][0] - 20, 316), (Q[2][0] - 4, 315), (Q[2][0] - 1, 372), (Q[2][0] - 16, 374)], 11.0, .8, .1, C, s, .2)); p.append(pl(cr([(a, b) for a, b in Q], 1, .06), 10.4, 1.4, .1, D, s, .2))
            c = (sum(a for a, _ in Q) / len(Q), sum(b for _, b in Q) / len(Q)); sc = lambda k: [((a - c[0]) * k + c[0], (b - c[1]) * (1 + (k - 1) * .7) + c[1]) for a, b in Q]
            GPN.append(pl(cr(sc(.965), 1, .08), 28.8, 1.8, .9, M['lens'], s, .6)); p.append(rim(cr(sc(.9), 1, .08) + [cr(sc(.9), 1, .08)[0]], 28.8, s, S_, .26))
    return J('Cells', [q for q in p if q])
def build_receiver():                                                                       # blue upper body over the lens barrel, grey saddle, lever plates, gauges, strap, rear shell
    B, BD, D, K, H, A, S_, E_, W_, G, O_, X2 = M['blu'], M['bld'], M['gud'], M['blk'], M['drk'], M['stl'], M['rim'], M['bed'], M['wht'], M['gry'], M['org'], M['sil']; p = []; Y = 28.4
    PR = [(684, 209), (697, 204.6), (764, 205), (769.6, 217), (769.6, 262), (776, 272.4), (867, 269.4), (873, 292.6), (881, 295), (901, 293.4), (912, 284), (915.6, 262), (915.6, 236), (908, 221.4), (921, 221), (928, 236), (926, 345), (922, 347.6), (853, 352), (846, 358), (836, 390), (736, 395), (735, 300), (684, 272)]
    o = xprism(RCV(), -375, -575, B); o = cut(o, yprism(tri(mx(PR, 25)), -60, 60, B), op='INTERSECT'); zl = ZL
    o = cut(o, lx(0, zl, [(X_(767, 240, 20), 0), (X_(767, 240, 20), 26.2), (X_(916, 250, 20), 26.2), (X_(916, 250, 20), 0)], K, 72)); SL = pill((775.6, 299.6), (846, 296.4), 9.0); o = cut2(o, mx(SL, Y), 24.6, D); PK = [(853, 312), (909, 309.4), (917, 316), (916, 340), (909, 345), (849, 347.6), (844, 341)]; WN = [(878, 318), (905, 316.4), (906.6, 320), (905, 337), (876, 339.6)]; o = cut2(o, mx(WN, Y), 23.0, K); p.append(fin(o, .8)); T = tree(p[0])
    for s in (1, -1):
        # window rim, gauge bar, service hatch
        addp(p, lnC(T, [(770, 263), (777, 273), (867, 270), (873.6, 293), (882, 295.8), (901, 294), (912.8, 284.4)], s, E_, .4, .08, 4), lnC(T, [(686, 212), (690, 240), (690, 268)], s, E_, .3, .06, 5)); p.append(rim(SL + [SL[0]], Y, s, K, .5)); GLW.append(pl(pill((770, 300.6), (842, 297), 2.9), 26.2, 1.6, .4, M['cya'], s, .3)); p.append(rim([(772, 307.4), (846, 304)], Y - 1.4, s, S_, .4)); addp(p, lnC(T, PK + [PK[0]], s, BD, .8, .12, 4), lnC(T, [(855, 313.4), (909, 310.8)], s, E_, .3, .06, 5))
        for i in range(3): u = 881 + i * 9; p.append(pl([(u - 4, 318.6 - i * .3), (u + 4, 318 - i * .3), (u + 4, 327), (u - 4, 327.6)], 26.0, 3, .5, G, s, .3)); p.append(pl([(u - 4, 329), (u + 4, 328.6), (u + 4, 337.4), (u - 4, 338)], 25.4, 3, .5, D, s, .3))
        p += [dk(852.6, 330.6, Y + .2, 2.6, 1, s, K, 20), dk(910.6, 337.6, Y + .2, 2.6, 1, s, K, 20)]
        for u, v, r in ((864, 296.4, 3.9), (835.4, 353.4, 5.2)): p += [dk(u, v, Y + .3, r, 1, s, W_, 36), dk(u, v, Y + .5, r * .78, 1, s, K, 32), dk(u, v, Y + .9, r * .6, 1, s, A, 28), dk(u, v, Y + 1.0, r * .28, 1, s, K, 6)]
        q = pl(cr([(788, 314.4), (824, 312), (825.6, 315), (824.6, 318), (789, 320.4), (787.4, 317.6)], 1, .1), Y + .3, 1, .1, O_, s, .2); p.append(q); p.append(txs('HIGH ENERGY', (791, 319), (822, 316.8), Y + .45, s, K, 3.4, .8)); p.append(pl([(782, 280), (787.4, 279.8), (784.8, 285)], Y + .25, .6, .05, M['red'], s, .1)); p.append(pl([(841, 278.4), (846.4, 278.2), (843.8, 283.2)], Y + .25, .6, .05, M['red'], s, .1)); p.append(txs('OPTIC TRAIN', (820, 283), (840, 282), Y + .1, s, W_, 3.0, .85)); p.append(txs('MAX', (780, 314.6), (786, 314.2), Y + .1, s, W_, 2.6, .9))
        # grey saddle over the hood, safety switch
        q = skin_(RCV(1.4), [(701, 200), (747, 200), (753, 214), (755, 229), (752, 232.4), (716, 233.6), (710, 229), (707, 216)], 24, G) if s > 0 else None
        if q: p.append(fin(q, .8))
        SW = pill((731, 249.4), (750.6, 248.4), 6.0); p.append(pl(SW, Y + .3, 1.2, .3, K, s, .3)); p.append(pl(pill((732, 249.6), (742, 249.2), 4.6), Y + 1.4, 2, .6, G, s, .4)); p.append(txs('OFF', (734, 262.6), (746.6, 262), Y + .1, s, W_, 4.6, .8)); p += [dk(706, 253.4, Y + .4, 3.4, 1, s, A, 28), dk(706, 253.4, Y + .5, 2.4, 1, s, K, 24), dk(706, 253.4, Y + .6, 1.2, 1, s, A, 16)]
        # upper lever plate
        LV = cr([(684, 274), (745, 271.6), (753, 277), (755, 292), (750, 306), (742, 310.6), (686, 313), (678, 306), (677, 285)], 1, .1); o = band(LV, 20, 38, X2, s); p.append(fin(o, 1.8)); q = pl(cr([(690, 279), (742, 276.8), (747, 282), (748, 296), (743, 304), (692, 307), (687, 301), (686, 285)], 1, .1), 38.5, 1.6, .5, G, s, .5); p.append(q)
        for k in range(2): p.append(pl([(700.6 + k * 9, 284), (708 + k * 9, 283.6), (700 + k * 9, 304), (692.6 + k * 9, 304.4)], 38.9, .5, .05, W_, s, .1))
        p.append(pl([(708, 283.6), (720, 283), (718.4, 287), (706, 287.6)], 38.9, .5, .05, W_, s, .1)); p += [dk(738.4, 292.4, 38.9, 8.0, 1, s, K, 44), dk(738.4, 292.4, 39.9, 7.0, 1.6, s, X2, 44)]; p.append(pl([(734, 297), (741.4, 286.6), (743, 288), (735.6, 298.4)], 40.05, .6, .05, K, s, .1))
        # lower cam plate with dial
        C2 = cr([(735, 327.6), (800, 324), (814, 329), (821, 343), (821, 362), (814, 378), (804, 384), (736, 388.4), (732, 374), (732, 340)], 1, .1); o = band(C2, 22, 37, G, s); p.append(fin(o, 2.6)); T3 = tree(p[-1]); q = pl(cr([(734, 349.6), (741, 349), (744, 354), (744, 368), (740, 373), (734, 373.4)], 1, .1), 37.4, 2, .6, K, s, .4); p.append(q)
        p += [dk(801.4, 357.4, 37.3, 14.4, 1.4, s, K, 60), dk(801.4, 357.4, 38.4, 13.2, 2, s, D, 60), dk(801.4, 357.4, 38.7, 5.6, 1.4, s, K, 40), dk(801.4, 357.4, 39.2, 4.4, 1.6, s, D, 36)]; p.append(rim([(785, 344.6), (781.6, 350), (780.4, 356)], 37.2, s, W_, .8)); p.append(rim([(780.4, 361), (781.6, 367), (785, 372.6)], 37.2, s, W_, .8)); p.append(txs('90', (770.6, 361.4), (777.4, 361), 37.1, s, W_, 4.4, .8))
        p.append(pl(cr([(733, 314), (750, 312.6), (750, 319), (733, 320.4)], 1, .1), Y + 2.4, 4, .8, K, s, .4))
        # black strap with buckle
        BS = cr([(927, 219), (946, 216.6), (956, 226), (957.6, 250), (955, 352), (952, 364), (942, 372), (930, 367), (926, 354), (929, 250)], 1, .06); o = skin_(RCV(2.6), BS, 30, D); p.append(fin(o, .9)) if s > 0 else [bpy.data.objects.remove(o)]
        p.append(pl(cr([(941, 268), (952, 267.6), (952, 291), (939.6, 292.4)], 1, .14), Y + 3.4, 2, .7, D, s, .5)); p.append(rim([(940.6, 268), (952.6, 267.4), (952.4, 291.6), (939, 292.8), (940.6, 268)], Y + 2.8, s, K, .5)); p.append(rim([(932, 303), (954, 302)], Y + 2.7, s, K, .7)); q = pl([(931, 306), (954, 305), (953.4, 326), (932, 328)], Y + 4.6, 4, 1.4, D, s, .5); p.append(q); p += [dk(943, 359, Y + 3.2, 8.4, 1.4, s, K, 44), dk(943, 359, Y + 4.4, 7.0, 2, s, D, 44)]
    # grey grip housing below the shell
    PG = [(853, 345), (926, 338), (957, 338), (968, 330), (975, 322), (1001, 321), (1001, 350), (993, 361), (978, 368), (966, 384), (962, 402), (961.6, 411), (949, 414.4), (941, 410), (932, 392), (918, 384.6), (840, 389.4), (846, 366)]; o = cq(PG, 19, 19, 3.4, D, r=.9); p.append(fin(o, .9)); T4 = tree(p[-1])
    for s in (1, -1): q = pl([(853, 363), (890, 360.4), (890, 377), (851, 379.6)], 19.7, 1, .3, K, s, .5); p.append(q); p.append(txs('PHOTON DEFENSE', (853, 370), (887, 367.6), 19.9, s, W_, 4.4, .72)); p.append(txs('SYSTEMS', (853, 377.6), (882, 375.6), 19.9, s, W_, 4.4, .72)); addp(p, lnC(T4, [(858, 355), (925, 350.6)], s, S_, .34, .06, 6), lnC(T4, [(976, 333.4), (970, 349), (960, 353)], s, S_, .34, .06, 5))
    # rear blue shell
    PB = [(956, 220), (966, 222), (970, 238), (977, 246.6), (984, 248), (984, 263), (1010, 262), (1010, 290), (1008.6, 322), (985, 323.6), (975, 327), (966, 343), (954, 344.6)]; o = xprism(RCV(-1.4), -540, -660, B); o = cut(o, yprism(tri(mx(PB, 27)), -60, 60, B), op='INTERSECT'); o = cut2(o, mx([(985, 312), (998, 311.4), (997.6, 322), (984, 323)], 27), 22, D); p.append(fin(o, .8)); T5 = tree(p[-1])
    for s in (1, -1):
        for u, v, r in ((970, 267, 4.4), (966.4, 317, 3.2)): p += [dk(u, v, 27.2, r, 1, s, A, 32), dk(u, v, 27.3, r * .72, 1, s, K, 28), dk(u, v, 27.6, r * .5, 1, s, D, 24)]
        q = pl(cr([(985, 263), (1010, 262), (1020, 272), (1020, 282), (1010, 291), (984, 293), (981, 288), (981, 269)], 1, .1), 27.6, 3, .6, K, s, .4); p.append(q); o = band(cr([(986, 266), (1009, 265), (1019, 274), (1019, 281), (1009, 288), (986, 289.6), (983.6, 285), (983.6, 270)], 1, .1), 20, 33.4, D, s); p.append(fin(o, 1.8)); p.append(txs('CLASS 4', (998, 299.6), (1008, 299.2), 27.1, s, W_, 2.4, .9)); p.append(txs('LASER UNIT', (998, 303), (1008, 302.6), 27.1, s, W_, 2.2, .9)); addp(p, lnC(T5, [(967, 223), (971, 238.6), (978, 247.4)], s, E_, .34, .06, 4))
    return J('Receiver', [q for q in p if q])
def build_lens():                                                                           # the zoom lens in the top window: focus rings, knurls, index marks
    A, D, K, G, W_, X2 = M['stl'], M['gud'], M['blk'], M['gry'], M['wht'], M['sil']; p = []; x_ = lambda u: X_(u, 246, 14)
    p.append(lx(0, ZL, [(-436, 0), (-436, 23.0), (x_(777), 23.0), (x_(777), 24.0), (x_(794), 24.0), (x_(797), 23.0), (x_(808), 22.6), (x_(809), 23.8), (x_(811), 24.2), (x_(836), 24.0), (x_(838), 23.0), (x_(845), 20.6), (x_(848), 20.4), (x_(864), 20.0), (x_(866), 19.4), (x_(868), 19.4), (x_(870), 20.6), (x_(880), 20.8), (x_(882), 20.0), (x_(896), 19.6), (x_(899), 18.4), (x_(912), 18.4), (x_(916), 14), (x_(916), 0)], X2, 96))
    for u, w, r in ((806.6, .9, 23.0), (839.6, .7, 23.2), (866.6, 1.0, 19.8), (881.4, .6, 20.4), (899.4, 1.4, 18.9)): p.append(lx(0, ZL, [(x_(u) + w, r - .8), (x_(u) + w, r + .25), (x_(u) - w, r + .25), (x_(u) - w, r - .8)], K, 80))
    def kn(ua, ub, r, nx, na):
        xa, xc = x_(ua), x_(ub); d = (xa - xc) / nx
        for i in range(nx):
            for k in range(na): a = 2 * math.pi * k / na; b = 2 * math.pi / na * .34; q = [(xa - d * i, r, a - b), (xa - d * i, r, a + b), (xa - d * (i + .66), r, a + b), (xa - d * (i + .66), r, a - b)]; P_ = [at3(x, rr_ * math.cos(t), ZL + rr_ * math.sin(t)) for rr_ in (r - .5, r + .75) for x, _, t in q]; V.extend([tuple(v) for v in P_]); n = len(V) - 8; F.extend([(n + 4, n + 5, n + 6, n + 7), (n, n + 1, n + 5, n + 4), (n + 1, n + 2, n + 6, n + 5), (n + 2, n + 3, n + 7, n + 6), (n + 3, n, n + 4, n + 7)])
    V, F = [], []; kn(812, 835.6, 24.0, 6, 44); kn(848.6, 863.4, 20.2, 4, 38); q = mat(_mesh('kn', V, F, G), G); bm = bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(q.data); bm.free(); p.append(q)
    for k in range(6):
        a = math.radians(30 + k * 60); f = lambda x, r, t: (x, r * math.cos(t), ZL + r * math.sin(t))
        for e in (-.3, .3): p.append(one([f(x_(778), 24.1, a + e), f(x_(793), 24.1, a + e)], .8, K, 6))
        p.append(one([f(x_(793), 24.1, a - .3 + .6 * j / 6) for j in range(7)], .8, K, 6))
    for k in range(30): a = 2 * math.pi * k / 30; f = lambda x, r: (x, r * math.cos(a), ZL + r * math.sin(a)); p.append(one([f(x_(886), 20.0), f(x_(886) - (3.0 if k % 5 else 5.0), 19.9)], .28, K, 4))
    for k in range(12): a = 2 * math.pi * k / 12; f = lambda x, r: (x, r * math.cos(a), ZL + r * math.sin(a)); p.append(one([f(x_(904), 18.4), f(x_(906), 18.4)], .5, W_, 5))
    return J('Lens', [q for q in p if q])
def build_sight():                                                                          # projector base on the rail, rear hoop, and the hologram plate that faces the shooter
    B, D, K, A, S_, W_, C, X2, G = M['blu'], M['gud'], M['blk'], M['stl'], M['rim'], M['wht'], M['cya'], M['sil'], M['gry']; p = []
    P = [(661, 154.6), (727, 154), (734, 176), (734, 190), (729, 195.6), (646, 196.4), (646, 177), (648, 172)]; o = cq(P, 14, 14, 3.4, B, r=.8); p.append(fin(o, .8)); T = tree(p[-1]); p.append(xprism(hs([(12, 88), (13, 84), (10, 81), (10, 78)]), X_(648, 190, 13), X_(728, 190, 13), D))
    for s in (1, -1):
        p += [dk(673.4, 182.4, 14.2, 9.8, 1.2, s, K, 48), dk(673.4, 182.4, 17.2, 9.0, 4, s, D, 48)]; p.append(pl([(671.6, 175), (675, 175), (675, 190), (671.6, 190)], 17.4, 1, .1, K, s, .2)); p.append(pl(cr([(696, 169.6), (719, 168.6), (719, 180.6), (695, 181.4)], 1, .1), 14.3, 1, .2, K, s, .3))
        for i in range(7): p.append(pl([(697.4 + i * 1.7, 171), (698.5 + i * 1.7, 171), (698.5 + i * 1.7, 180), (697.4 + i * 1.7, 180)], 15.6, 2, .1, S_, s, .1))
        p.append(pl([(709.6, 170.4), (716.6, 170), (716.6, 180), (709.6, 180.4)], 15.4, 2, .4, G, s, .3)); p.append(txs('OFF', (696, 189.4), (707.6, 188.8), 14.1, s, W_, 5.2, .8)); p += wing(726, 183, 5.4, 14.3, s, W_); addp(p, lnC(T, [(661, 160), (727, 159)], s, M['bed'], .34, .06, 6), lnC(T, [(650, 176), (663, 162)], s, M['bed'], .34, .06, 4))
    # hinge clamp carrying the emitter
    xh = X_(630, 184, 9.4); o = xprism(hs([(6, 99), (9.6, 96.6), (11, 92.6), (11, 84), (9, 81.4)]), xh + 9, xh - 7, D); o = cut(o, xprism([(-5.4, 110), (5.4, 110), (5.4, 92.4), (-5.4, 92.4)], xh + 12, xh + 1.4, K)); p.append(fin(o, .7)); GLW.append(xprism([(-4.8, 94.0), (4.8, 94.0), (4.8, 92.2), (-4.8, 92.2)], xh + 8.4, xh + 1.8, C)); p.append(lathe3(at3(xh - 3, -13, 90), at3(xh - 3, 13, 90), [(0, 0), (0, 4.0), (.06, 4.6), (.24, 4.6), (.26, 3.4), (.34, 3.4), (.36, 4.6), (.64, 4.6), (.66, 3.4), (.74, 3.4), (.76, 4.6), (.94, 4.6), (1, 4.0), (1, 0)], X2, 36))
    # rear hoop
    zr, xr = 107.0, X_(697, 140, 0); o = lx(0, zr, [(xr + 4.4, 11.8), (xr + 4.4, 13.4), (xr - 4.4, 13.4), (xr - 4.4, 11.8), (xr + 4.4, 11.8)], X2, 72); o = cut(o, xprism([(-30, zr - 1.0), (30, zr - 1.0), (30, zr - 40), (-30, zr - 40)], xr + 10, xr - 10, X2)); p.append(fin(o, .3)); p.append(lx(0, zr, [(xr + 3.6, 11.5), (xr + 3.6, 11.9), (xr - 3.6, 11.9), (xr - 3.6, 11.5), (xr + 3.6, 11.5)], M['cop'], 72)); o = p[-1]; p[-1] = cut(o, xprism([(-30, zr - 1.0), (30, zr - 1.0), (30, zr - 40), (-30, zr - 40)], xr + 10, xr - 10, X2))
    # hologram: drawn on the plane x = xp, y runs left to right
    xp, zc = -349.5, 138.0; f = lambda y, z: (xp + .35, y, z); L_ = lambda L, r=.24: GLW.append(one([f(y, z) for y, z in L], r, C, 6))
    H_ = [(-62, 160), (-57, 166), (57, 166), (62, 160), (62, 116.4), (57, 111), (28, 111), (12, 97.6), (-12, 97.6), (-28, 111), (-57, 111), (-62, 116.4)]; GPN.append(xprism(H_, xp + .3, xp - .3, M['lens'])); L_([(-57, 166), (-34, 166), (-32, 163.6)]); L_([(57, 166), (34, 166), (32, 163.6)])
    for g in (1, -1): L_([(g * 57, 166), (g * 62, 160)]); L_([(g * 62, 160), (g * 62, 141)], .62); L_([(g * 62, 141), (g * 62, 116.4), (g * 57, 111), (g * 28, 111), (g * 12, 97.6)])
    c = lambda r, a, b, n=40: [(r * math.cos(math.radians(a + (b - a) * i / n)), zc + r * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]
    L_(c(20.5, 0, 360, 72), .3); L_(c(23, 52, 128), .3); L_(c(23, 232, 308), .3); L_(c(22.4, -28, 28), .22); L_(c(22.4, 152, 208), .22)
    for g in (1, -1): L_([(g * 20.5, zc), (g * 35, zc)], .34); [L_([(g * (3 + 4.2 * i), zc), (g * (5.6 + 4.2 * i), zc)], .22) for i in range(4)]; [L_([(0, zc + g * (3 + 4.2 * i)), (0, zc + g * (5.6 + 4.2 * i))], .22) for i in range(5 if g > 0 else 9)]; [L_([(g * 14.8, zc + k * 14.6), (g * 25, zc + k * 14.6)], .28) for k in (1, -1)]
    GLW.append(lx(0, zc, [(xp + .7, 0), (xp + .7, .7), (xp - .1, .7), (xp - .1, 0)], C, 16)); [L_([(-52 + 3.4 * i, 114), (-52 + 3.4 * i, 114 + h)], .95) for i, h in enumerate((21, 17, 8.6, 8.2))]; [L_([(26, 116 + 5.6 * i), (55, 116 + 5.6 * i)], .2) for i in range(6)]; [L_([(26 + 4.14 * i, 116), (26 + 4.14 * i, 144)], .16) for i in range(8)]; [L_([(28 + 4.14 * i, 116), (28 + 4.14 * i, 118 + i * .9)], 1.0) for i in range(7)]; [L_([(-54, 124 + 3 * i), (-54, 125.6 + 3 * i)], .2) for i in range(9)]
    def tx(s_, y, z, h, w):                                                                  # stroke lettering that reads from behind the gun
        SEG = {'A': '0,0 .5,1 1,0;.2,.4 .8,.4', 'B': '0,0 0,1 .8,1 .8,.5 0,.5;.8,.5 1,.25 .8,0 0,0', 'C': '1,1 0,1 0,0 1,0', 'E': '1,1 0,1 0,0 1,0;0,.5 .8,.5', 'G': '1,1 0,1 0,0 1,0 1,.5 .5,.5', 'I': '.5,0 .5,1', 'L': '0,1 0,0 1,0', 'M': '0,0 0,1 .5,.4 1,1 1,0', 'N': '0,0 0,1 1,0 1,1', 'O': '0,0 0,1 1,1 1,0 0,0', 'P': '0,0 0,1 1,1 1,.5 0,.5', 'R': '0,0 0,1 1,1 1,.5 0,.5 1,0', 'S': '1,1 0,1 0,.5 1,.5 1,0 0,0', 'T': '.5,0 .5,1;0,1 1,1', 'V': '0,1 .5,0 1,1', 'W': '0,1 .25,0 .5,.6 .75,0 1,1', '0': '0,0 0,1 1,1 1,0 0,0', '4': '.8,0 .8,1 0,.3 1,.3', '2': '0,1 1,1 1,.5 0,.5 0,0 1,0'}
        for i, ch in enumerate(s_):
            for st in SEG.get(ch, '').split(';'):
                Q = [tuple(map(float, q.split(','))) for q in st.split()]
                if len(Q) > 1: L_([(y + (len(s_) * 1.45 - .45 - i * 1.45 - a) * w, z + b * h) for a, b in Q], .17)
    tx('TRACER', -54, 158.6, 3.0, 1.9); tx('RANGE 420', 30, 158.6, 3.2, 1.9); tx('TEMP', 40, 147.6, 2.6, 1.6); tx('COIL', -38, 114, 2.8, 1.8); tx('LAZZER BLAZZER', -14, 102.4, 1.9, 1.3)
    OPX['x'] = xp; OPX['c'] = (0, zc)
    return J('Sight', [q for q in p if q])
GY = [(138, 446), (220, 440), (310, 432.6), (558, 414.6), (590, 414), (590.6, 431), (637, 465), (770, 451), (776, 457), (777, 463), (765, 509), (640, 521), (630, 521), (560, 476), (520, 449), (500, 440.6), (455, 443), (220, 460), (138, 463)]
BY = [(138, 466.6), (220, 460.6), (455, 443.6), (500, 441), (520, 449.6), (560, 476.6), (630, 521.6), (640, 521.6), (764, 509.6), (745, 545), (736, 577), (716, 580), (700, 580), (697, 599), (634, 605), (638, 560), (634, 551), (560, 507), (470, 461), (455, 457.6), (240, 477.6), (138, 486)]
def build_frame():                                                                          # swept belly frame: dark spine, grey and blue plates, twin nose clamps, lower receiver, guard, bridge
    G, D, K, B, BD, A, X2, S_, E_, W_, H = M['gry'], M['gud'], M['blk'], M['blu'], M['bld'], M['stl'], M['sil'], M['rim'], M['bed'], M['wht'], M['drk']; p = []
    o = cq([(126, 438), (160, 434), (213, 424), (217, 440), (220, 482), (226, 487), (231, 492.8), (212, 508.6), (147, 516), (128, 496)], 25, 25, 4.0, D, r=.9); p.append(fin(o, 1.0)); F = tree(p[-1])
    o = cq([(205, 440), (460, 420), (560, 440), (640, 480), (740, 500), (738, 587), (880, 571), (960, 566), (1000, 576), (930, 587), (640, 625), (616, 627), (609, 616), (606, 586), (596, 562), (572, 541), (478, 484), (463, 476), (450, 475.4), (240, 492.8), (205, 495)], 17, 17, 6.6, M['spn'], r=.02); o = bevel(tidy(o), 3.1, 1, 25); p.append(fin(o, .5)); T0 = tree(p[-1])
    o = cq(GY, 21, 21, 3.2, G, r=.5); p.append(fin(o, .7)); T = tree(p[-1]); o = cq(BY, 20, 20, 3.4, B, r=.5); o = cut2(o, mx(pill((710.6, 524), (710.6, 572), 5.4), 20), 11, K); p.append(fin(o, .7)); T1 = tree(p[-1])
    # inverted-U nose clamp and its lower twin, both with a waisted band
    for a, b, q in ((152, 178, 1), (178, 187, 0), (187, 221, 1)):
        x0, x1 = X_(a, 445, 26), X_(b, 445, 26); w = 26.4 if q else 25.6; zt = CAM.at_y(170, 433, 26)[1] + (5.2 if q else 4.4); z0, z1 = CAM.at_y(170, 462, 26)[1], CAM.at_y(170, 471, 26)[1]; z2 = CAM.at_y(170, 499, 26)[1]
        o = xprism(hs([(19, zt), (24, zt - 1.8), (w, zt - 6), (w, z0), (w - 5, z0), (w - 5, zt - 8)] if 0 else [(20, zt), (24.4, zt - 1.6), (w, zt - 5.6), (w, z0 + 1), (w - 1, z0)]), x0, x1, X2); p.append(bevel(o, .7, 2, 28)); o = xprism(hs([(w - 1.6, z1), (w + .4, z1 - 2.6), (w + .8, (z1 + z2) / 2), (w, z2 + 2.4), (w - 2.4, z2)]), x0, x1, X2); p.append(bevel(o, .7, 2, 28))
    o = cq(cr([(240, 425.6), (300, 421), (301, 441), (244, 446), (241, 442)], 1, .06), 22.4, 22.4, 1.2, X2, r=.5); p.append(fin(o, .5)); o = cq([(213, 413), (252, 410.6), (300, 408), (300, 424), (213, 430)], 15, 15, 1.4, D); p.append(fin(o, .5))
    # lower receiver, louvre block, guard rails
    o = cq([(400, 420), (590, 408), (728, 398), (728, 402), (716, 453), (637, 466), (590, 450), (400, 440)], 18.6, 18.6, 3.6, D, r=.6); p.append(fin(o, .7)); T3 = tree(p[-1]); o = cq([(724, 397), (777, 394), (764, 447), (712, 456)], 14.6, 14.6, 3.2, K, r=.5); p.append(fin(o, .7))
    o = cq([(758, 446), (836, 440.6), (852, 438), (868, 428), (873, 432), (873, 443), (856, 453.8), (775, 458.4), (760, 462)], 6.4, 6.4, 1.8, D, r=.9); p.append(fin(o, .8)); T4 = tree(p[-1])
    o = cq([(736, 585), (866, 569.8), (886, 566), (899, 558), (905, 548), (908, 556), (908, 584), (749, 604), (742, 594)], 17.5, 17.5, 3.0, D, r=.9); p.append(fin(o, .9)); T6 = tree(p[-1])
    # mount plate over the battery, textured bridge pad
    o = cq([(601, 628.6), (640, 627.2), (930, 588), (950, 585.4), (1003, 577.4), (1008, 579), (1008, 583), (930, 596.6), (640, 636.4), (604, 634.4)], 24, 24, 2.4, G, r=.7); p.append(fin(o, .9)); T5 = tree(p[-1])
    for s in (1, -1):
        BP = [(748, 591), (872, 576), (890, 571.6), (901, 563), (904, 572), (900, 580), (750, 600)]; q = pl(cr(BP, 1, .1), 17.9, 1.0, .3, M['rub'], s, .4); p.append(q); q = tread(cr(BP, 1, .1), 17.9, s, M['rbl'], 2.2, .5); p += q if isinstance(q, list) else [q]
        q = pl(cr([(713, 584), (735, 581), (744, 590), (747, 602), (735, 602), (722, 597)], 1, .14), 18.3, 2.0, .9, D, s, .6); p.append(q)
        addp(p, lnC(T5, [(608, 629), (640, 628), (930, 588.8), (1002, 578.6)], s, E_, .34, .06, 9), lnC(T4, [(768, 451), (838, 446.6), (854, 443), (868, 433)], s, S_, .3, .06, 5), lnC(T0, [(250, 487), (450, 470.6), (468, 472)], s, S_, .26, .05, 6))
        addp(p, lnC(T, [(224, 440.6), (310, 433.6), (558, 415.4), (589, 415)], s, S_, .36, .06, 8), lnC(T, [(591, 432), (637, 466), (770, 452.2)], s, S_, .5, .1, 7), lnC(T1, [(636, 606), (638, 562)], s, BD, .5, .1, 5), lnC(T1, [(642, 554), (740, 541)], s, E_, .26, .05, 6), lnC(T1, [(640, 591), (697, 583.6)], s, E_, .26, .05, 6))
        for Q in ([(480, 429), (513.6, 426.4), (541, 446.6), (535, 450), (508, 432.8), (480, 436)], [(521, 425), (530, 424.6), (551, 442.6), (545, 445)], [(532, 424.6), (541, 424), (563, 442.6), (563, 444.6), (554, 445)], [(543, 423.8), (552.6, 423), (563, 431.6), (563, 439)], [(554.6, 422.8), (563, 422.4), (563, 429)], [(542, 448), (562, 462), (556, 465), (538, 452.6)]): p.append(pl(Q, 21.05, .5, .04, W_, s, .1))
        for i, t_ in enumerate(('01 CHARGE', '02 HEAT', '03 FOCUS', '04 FIRE')): p.append(txs(t_, (566, 425.8 + i * 5), (566 + (15, 12, 14, 11)[i], 424.8 + i * 5), 21.05, s, W_, 3.2, .85))
        p.append(txs('LB', (470, 434), (477, 433.6), 21.05, s, W_, 4.6, .9)); SL = pill((712.6, 485), (738, 482.4), 9.8); p.append(pl(SL, 21.2, 1, .3, K, s, .3)); p.append(rim(SL + [SL[0]], 21.2, s, S_, .5))
        for u, v in ((712.6, 485), (738, 482.4)): p += [dk(u, v, 22.4, 6.4, 1.6, s, A, 36), dk(u, v, 22.7, 4.8, 1.4, s, D, 32)]
        p += [dk(764.6, 466, 21.2, 5.6, .6, s, W_, 40), dk(764.6, 466, 21.5, 4.5, .6, s, G, 36)]; p.append(txs('S', (762.6, 468.6), (767, 468.4), 21.7, s, W_, 5.2, .9)); p += wing(662, 566, 13, 20.05, s, W_); p.append(txs('BLAZZER', (650, 589), (674, 586.6), 20.05, s, W_, 5.0, .85))
        # safety lever in its slot, silver latch paddles behind
        p.append(pl([(700.6, 531), (709, 530), (709, 567), (699.6, 568)], 17, 3, .5, A, s, .4)); p += [dk(709, 526.4, 20.6, 5.6, 5, s, A, 36), dk(709, 526.4, 21.0, 3.8, 5, s, X2, 32), dk(709, 526.4, 21.2, 1.6, 5, s, K, 6)]
        # big pivot, screws, louvres
        p += [dk(660.6, 433.4, 19.4, 17.4, 2.6, s, K, 64), dk(660.6, 433.4, 21.4, 16.6, 4, s, X2, 64), dk(660.6, 433.4, 21.7, 12.4, 3, s, K, 56), dk(660.6, 433.4, 22.0, 11.2, 3, s, D, 56)]; p.append(pl([(655, 442), (664, 424), (666.6, 425), (657.6, 443)], 22.2, 1, .1, K, s, .2))
        sr(712, 412.4, 18.6, 3.8, s, p); sr(702.6, 600.6, 17.0, 4.2, s, p); sr(622, 612, 17.0, 4.2, s, p)
        for i in range(3): p.append(pl(pill((740 + i * 9, 414), (731 + i * 9, 445), 2.2), 14.9, .8, .2, H, s, .3)); p.append(rim([(742.4 + i * 9, 414), (733.4 + i * 9, 445)], 14.9, s, S_, .28))
        addp(p, lnC(T3, [(470, 417), (590, 409.6), (716, 401.6)], s, S_, .3, .06, 7), lnC(F, [(128, 440), (134, 492), (151, 511)], s, S_, .34, .06, 5))
        q = pl([(138, 446.6), (151, 445.4), (151, 463), (138, 464)], 25.4, 2, .5, G, s, .4); p.append(q); q = pl([(138, 467.6), (151, 466.6), (151, 485), (139, 486)], 25.4, 2, .5, B, s, .4); p.append(q)
    for Q in ([(748, 505), (773, 487), (777.6, 500), (776, 519), (770, 530), (757, 530)], [(728, 540), (752, 512), (763.6, 512), (763.6, 546), (750, 562), (728, 563)]): o = cq(Q, 9, 9, 1.4, A, r=.7); p.append(fin(o, .7))
    return J('Frame', [q for q in p if q])
def build_battery():                                                                        # battery base: blue block with displays and knurled band, dark cell case, latch lever, lit windows
    B, BD, G, D, K, A, X2, S_, E_, W_, C, H, ID = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['stl'], M['sil'], M['rim'], M['bed'], M['wht'], M['cya'], M['drk'], M['ind']; p = []; Y = 28.0
    PD = [(700, 634), (1006, 587), (1019, 592), (1021, 600), (1021, 634), (1015, 645), (963, 690), (925, 702), (850, 719.6), (795, 733), (700, 752)]; o = bevel(tidy(cq(PD, Y - 1, Y - 1, 7.0, D, r=.02)), 3.2, 1, 25)
    WA = [(748, 646), (800, 638.6), (876, 627.6), (881, 630), (880, 664), (874, 671.6), (800, 683), (728, 696), (728, 690), (742, 652)]; WB = [(921, 620.6), (984, 610), (988, 612.6), (985.6, 648), (981, 650.6), (920, 660), (917.6, 656)]
    for Q in (WA, WB): o = cut2(o, mx(cr(Q, 1, .04), Y - 1), 10, H)
    p.append(fin(o, 1.2)); T = tree(p[-1])
    PB = [(592, 646), (598, 640), (640, 634.6), (716, 622.6), (724, 626), (727, 634), (706, 716), (705.6, 754), (710, 764), (768, 754), (781, 751), (781.6, 757), (770, 765.4), (690, 779.6), (606, 792.6), (597, 789), (592, 783)]; o = bevel(tidy(cq(PB, Y, Y, 6.0, B, r=.02)), 2.9, 1, 25); p.append(fin(o, .8)); T1 = tree(p[-1])
    xf = X_(592, 690, Y); zz = lambda v: CAM.at_y(592, v, Y)[1]
    # knurled band round the nose
    zk0, zk1 = zz(732), zz(767); xr = X_(639.6, 745, Y); o = xprism(hs([(Y + .25, zk0), (Y + .25, zk1)]), xf + .3, xr, K); p.append(fin(o, 4.4)); q = tread([(597, 734.6), (638, 728.6), (638, 758.6), (598, 764.6)], Y + .35, 1, G, 2.5, .6); p += q if isinstance(q, list) else [q]; q = tread([(597, 734.6), (638, 728.6), (638, 758.6), (598, 764.6)], Y + .35, -1, G, 2.5, .6); p += q if isinstance(q, list) else [q]
    for i in range(24):
        for j in range(9): y = -21.5 + 43 * i / 23 + (1.0 if j % 2 else 0); p.append(xprism([(y, zk0 - 1.6 - j * (zk0 - zk1 - 3) / 8 + .8), (y + .8, zk0 - 1.6 - j * (zk0 - zk1 - 3) / 8), (y, zk0 - 1.6 - j * (zk0 - zk1 - 3) / 8 - .8), (y - .8, zk0 - 1.6 - j * (zk0 - zk1 - 3) / 8)], xf + .8, xf - .2, G))
    # nose display
    o = xprism([(-14, -193), (13, -193), (13, -231), (-14, -231)], xf + .8, xf - 2, K); p.append(fin(o, .5)); o = xprism([(-12, -200), (11, -200), (11, -225), (-12, -225)], xf + 1.0, xf - 2, H); p.append(o)
    for r_ in range(2):
        for c, t_ in enumerate(((1, 1, 1, 0, 1, 1), (1, 0, 1, 1, 1, 1), (1, 1, 0, 1, 1, 0), (1, 1, 1, 1, 0, 1))):
            z0 = -202.4 - c * 5.4; y0 = -6.4 + r_ * 8.6
            for k, on in enumerate(t_):
                if on: a, b, w_, h_ = ((0, 0, 5.2, .6), (0, -3.4, 5.2, .6), (0, 0, .6, 4.0), (4.6, 0, .6, 4.0), (2.3, 0, .6, 4.0), (0, -1.7, 5.2, .6))[k]; GBT.append(xprism([(y0 + a - 2, z0 + b), (y0 + a + w_ - 2, z0 + b), (y0 + a + w_ - 2, z0 + b - h_), (y0 + a - 2, z0 + b - h_)], xf + 1.3, xf + .7, C))
    for s in (1, -1):
        # inset panel line, badge, side display with charge bars
        p.append(rim([(601, 653.6), (610, 653.4), (639.4, 648.6)], Y + .1, s, S_, .9)); p.append(rim([(642.4, 646), (642.4, 763)], Y, s, K, .9)); p.append(pl(cr([(620, 660), (633, 658.4), (633.6, 667), (620.4, 669)], 1, .14), Y + .2, .6, .1, W_, s, .1)); p.append(txs('LB-10', (621.4, 666.6), (632.4, 665), Y + .4, s, K, 4.4, .85))
        DP = [(661, 651), (704, 645), (708.6, 648), (708, 653), (692, 709), (688, 712.6), (661, 717.6), (658.6, 715), (658.6, 654)]; p.append(pl(DP, Y + .1, 1, .2, K, s, .4)); p.append(rim([(660, 717.8), (688, 712.8), (692.4, 709), (708.6, 652)], Y + .1, s, E_, .34))
        for i in range(5): v = 655 + i * 5.9; GBT.append(pl([(662.6, v), (675.6, v - 1.6), (675.6, v + (2.4 if i < 4 else 5)), (662.6, v + (4.2 if i < 4 else 6.8))], Y + .4, .8, .05, C, s, .1))
        for i in range(4): p.append(dk(679.6, 655.4 + i * 5.6, Y + .3, .8, .5, s, W_, 12))
        p += vt('CELL', (663.4, 710), (663.8, 690), 4.4, Y + .2, s, W_, .26); p += vt('10 KW', (672.8, 709), (673.2, 687), 4.4, Y + .2, s, W_, .26); sr(699.4, 651, Y + .1, 2.2, s, p); p.append(txs('P', (717, 647), (721, 646.4), Y + .05, s, W_, 5, .9))
        p.append(txs('AGE CHARGE BOX', (648, 744), (699, 734.6), Y + .05, s, W_, 5.4, .72)); p.append(txs('PACK T10', (648, 750.4), (671, 746.4), Y + .05, s, W_, 5.0, .78)); p.append(txs('KEEP BELOW 60 C', (648, 755.6), (678, 750.6), Y + .05, s, W_, 2.8, .85)); addp(p, lnC(T1, [(644, 761.6), (704, 752.4)], s, E_, .34, .06, 6), lnC(T1, [(598, 645), (640, 641), (718, 629)], s, E_, .3, .06, 7), lnC(T1, [(606, 771.6), (620, 771), (642, 767)], s, E_, .3, .06, 5))
        p.append(rim([(658, 725), (662, 724.4)], Y, s, K, .9)); p.append(rim([(689, 720), (693, 719.4)], Y, s, K, .9)); q = pill((663, 770), (674, 768), 5.4); p.append(pl(q, Y + .2, 1, .3, K, s, .3)); p.append(pl(pill((663, 770), (674, 768), 3.6), Y + .7, 1.4, .5, ID, s, .4)); p.append(rim([(658, 774), (663, 776), (676, 773.4), (680, 769)], Y + .1, s, S_, .34))
        # latch lever
        LV = [(705.6, 727.6), (706, 720), (766, 710.4), (776, 712), (784, 720), (786, 732), (783, 742), (775, 749), (709, 760.4), (705.6, 757)]; o = band(LV, 22, 32, X2, s); p.append(fin(o, 1.6)); p += [dk(769.4, 733.4, 32.2, 10.6, 1.2, s, K, 48), dk(769.4, 733.4, 33.2, 9.4, 2, s, A, 48)]; p.append(pl([(762.6, 727.6), (764.6, 726), (776, 738.6), (774, 740.4)], 33.4, 1, .1, K, s, .2)); p.append(pl([(707, 721), (766, 711.6), (775, 713.4), (706.6, 727.6)], 32.2, .8, .3, S_, s, .2))
        # case details
        p.append(rim(cr([(891, 625.6), (906, 623.4), (906.6, 634.6), (890, 637.4)], 1, .12) + [(891, 625.6)], Y - 1, s, K, .5)); [p.append(txs(t_, (888, 645 + i * 5), (888 + w_, 645 + i * 5 - w_ * .16), Y - .95, s, W_, h_, .8)) for i, (t_, w_, h_) in enumerate((('CELL PACK', 20, 3), ('LB T10', 12, 3), ('SEALED', 20, 5.2)))]; p.append(txs('+', (904, 666), (909, 665), Y - .95, s, W_, 6, 1))
        for (a, b), (c, d) in (((871, 680.6), (896, 676)), ((921, 673), (964, 665.6))): p.append(pl(pill((a, b), (c, d), 4.8), Y - .8, 1, .3, K, s, .3)); p.append(pl(pill((a + 1, b), (c - 2, d), 3.0), Y - .4, 1.2, .4, ID, s, .4)); p.append(rim([(a - 3, b + 6), (c, d + 5.4)], Y - .9, s, S_, .34))
        addp(p, lnC(T, [(730, 632), (850, 613.6), (1010, 590)], s, S_, .4, .06, 9), lnC(T, [(800, 706), (930, 684), (985, 672)], s, K, .34, .06, 8))
        # lit cells lying along the gun
        for ua, ub, v in ((740, 788, 663), (818, 866, 650.4), (918, 966, 636)):
            ya = 17.0; x0, x1 = X_(ua, v, ya), X_(ub, v, ya); z = CAM.at_y((ua + ub) / 2, v, ya)[1]; Lx = x1 - x0; y = s * ya
            GBT.append(lx(y, z, [(x0, 0), (x0, 8.2), (x0 + Lx * .24, 8.6), (x0 + Lx * .25, 7.0), (x0 + Lx * .7, 7.0), (x0 + Lx * .71, 8.8), (x0 + Lx * .97, 8.8), (x1, 8), (x1, 0)], C, 40)); p.append(helx(y, z, x0 + Lx * .27, x0 + Lx * .69, 7.8, 8, .62, A)); p.append(lx(y, z, [(x0 - 1, 0), (x0 - 1, 6), (x0 + 4, 6), (x0 + 4, 0)], A, 28)); p.append(lx(y, z, [(x1, 0), (x1, 7.4), (x1 - 3, 7.6), (x1 - 3, 6), (x1 - 8, 6), (x1 - 8, 0)], A, 36))
        z = CAM.at_y(803, 655, 17)[1]; p.append(lx(s * 17, z, [(X_(790, 655, 17), 0), (X_(790, 655, 17), 6.4), (X_(800, 655, 17), 6.4), (X_(801, 655, 17), 8.0), (X_(806, 655, 17), 8.0), (X_(807, 655, 17), 6.4), (X_(818, 655, 17), 6.4), (X_(818, 655, 17), 0)], A, 40))
        for Q, gq in ((WA, [(745, 683), (870, 663), (870, 668), (742, 689)]), (WB, [(923, 652), (980, 643), (980, 647), (922, 656)])): GCB.append(pl(cr(Q, 1, .04), Y - 1.2, .9, .3, M['lens'], s, .4)); p.append(rim(cr(Q, 1, .04) + [Q[0]], Y - 1, s, K, .7)); GBT.append(pl(gq, 10.4, 1.4, .1, C, s, .2)); p.append(pl([(a, b + (3 if i > 1 else -3)) for i, (a, b) in enumerate(gq)], 10.2, 1.2, .1, D, s, .2))
    return J('Battery', [q for q in p if q])
def build_grip():                                                                           # raked grip: dark front spine, meshed side panel, ribbed backstrap, heel pivot
    R_, RB, D, K, G, A, X2, S_ = M['rub'], M['rbl'], M['gud'], M['blk'], M['gry'], M['stl'], M['sil'], M['rim']; p = []
    ROWS = [((874, 384), (950, 380), 13.0), ((876, 405), (952, 402), 13.6), ((880, 430), (955, 425), 14.0), ((883, 452), (961, 446), 14.4), ((888, 474), (967, 466), 14.8), ((894, 498), (973, 489), 15.0), ((899, 522), (979, 512), 15.2), ((904, 546), (985, 536), 15.4), ((906, 566), (992, 556), 15.6), ((904, 584), (996, 572), 15.8)]
    o = slab_free(ROWS, 3.4, R_, 80, 10); p.append(o); T = tree(o); o = cq([(866, 386), (899, 386), (918, 458), (885, 462), (882, 456), (874, 452), (872, 430)], 16.4, 16.4, 4.6, D, r=.9); p.append(fin(o, .9))
    for s in (1, -1):
        for Q, h, m_ in (([(904, 389), (930, 386), (941, 407), (953, 412), (959, 446), (949, 452), (921, 457)], .9, RB), ([(906, 461), (946, 458), (951, 466), (964, 526), (962, 541), (950, 557), (946, 576), (912, 580), (902, 572), (916, 548), (918, 520)], 1.1, RB)): Q = cr(Q, 1, .07); q = conf(Q, T, s, h, m_); p.append(q); T2 = tree(q) if s > 0 else T2; p += pips(T2, Q, 2.0, .3, R_, 5) if s > 0 else []
        p.append(rim(cr([(887, 412), (899, 411), (903.6, 431), (893, 434.4), (888, 429)], 1, .14) + [(887, 412)], 16.4, s, K, .6)); p.append(pl(cr([(889, 413.6), (898, 412.8), (902, 429.6), (893.6, 432), (889.6, 428)], 1, .14), 16.6, 1, .4, K, s, .4))
        BQ = cr([(950, 459), (957, 454), (963, 458), (968, 470), (980, 522), (989, 562), (991, 571), (980, 575), (969, 560), (965, 532)], 1, .06); q = conf(BQ, T, s, 2.8, D); p.append(q); T3 = tree(q) if s > 0 else T3
        for i in range(17): t = i / 16; a = (954.6 + 13.0 * t, 464.6 + 63 * t); p.append(lnC(T3, [a, (a[0] + 5.5, a[1] - .8), (a[0] + 11, a[1] - 1.7)], s, D, .95, .7, 30)); p.append(lnC(T3, [(a[0], a[1] + 2), (a[0] + 11, a[1])], s, K, .5, .1, 30))
        addp(p, lnC(T3, [(971, 552), (976, 547), (983, 545.6)], s, K, .5, .08, 3), lnC(T, [(886, 464), (893, 494), (902, 530)], s, K, .5, .08, 6)); sr(982, 561, 17.6, 2.6, s, p); sr(949, 435, 15.4, 2.2, s, p); sr(936, 574, 16.8, 2.2, s, p)
        # silver heel lug on the mount plate
        LG = [(953, 588), (954, 572), (958, 562), (967, 558), (976, 562), (981, 570), (981.6, 577), (1004, 573.6), (1007, 577), (1006, 581)]; o = band(LG, 15, 22.6, X2, s); p.append(fin(o, 1.2)); p += [dk(967.4, 573.6, 22.8, 9.8, 1, s, K, 44), dk(967.4, 573.6, 23.8, 8.6, 2, s, A, 44)]
    return J('Grip', [q for q in p if q])
def build_stock():                                                                          # buffer tube: slotted grey sleeve, blue drum, lower strut with gas cylinder, black butt pad
    G, B, D, K, A, X2, S_, E_, W_, H, R_ = M['gry'], M['blu'], M['gud'], M['blk'], M['stl'], M['sil'], M['rim'], M['bed'], M['wht'], M['drk'], M['rub']; p = []; ZT = 42.6
    x_ = lambda u: X_(u, 245, 15); xa = x_(960); xb_ = -625.0; x1 = -675.0
    p.append(lx(0, ZT, [(xa + 14, 0), (xa + 14, 20.4), (xb_ - 1, 20.4), (xb_ - 1, 0)], G, 88)); T = tree(p[-1])
    for k in range(12):
        a = math.radians(-60 + k * 27.4); f = lambda x, r: (x, r * math.cos(a), ZT + r * math.sin(a)); p.append(one([f(xb_ + 9.0, 20.3), f(xb_ + 1.4, 20.3)], .95, K, 6))
    p.append(lx(0, ZT, [(xb_ - .5, 0), (xb_ - .5, 21.4), (xb_ - 2, 21.4), (xb_ - 2, 0)], K, 80)); p.append(lx(0, ZT, [(xb_ + 3, 21.0), (xb_ + 1.6, 23.2), (xb_ - 1.6, 24.2), (x1 + 3.2, 24.2), (x1 + .8, 23.4), (x1 - .6, 22.0), (x1 - .6, 0), (xb_ + 3, 0)], B, 96)); T1 = tree(p[-1]); p.append(lx(0, ZT, [(x1 + .2, 22.8), (x1 - .4, 23.0), (x1 - 1.6, 21.6), (x1 - 1.6, 20.0), (x1 + .2, 20.0)], X2, 88)); p.append(lx(0, ZT, [(x1 - 1, 0), (x1 - 1, 17.6), (-705, 17.6), (-705, 0)], K, 64))
    for s in (1, -1):
        for q in (txs('BLAZZER CO', (980, 250), (995, 249.4), 20.6, s, W_, 2.4, .85), txs('BUFFER 10', (980, 254.6), (995, 254), 20.6, s, W_, 2.4, .85), txs('LASER RIFLE', (1030, 250.4), (1049, 249.8), 24.3, s, W_, 2.6, .85), txs('LB MK 10', (1030, 254.4), (1043, 254), 24.3, s, W_, 2.6, .85)): p.append(q)
        p.append(pl([(1025, 243), (1028.6, 242.6), (1028, 260), (1024.6, 260.4)], 24.3, .5, .05, W_, s, .1))
    # lower strut and cylinder
    PA = [(975, 327), (1010, 322.6), (1070, 318.4), (1077, 320), (1079, 326), (1075, 333), (1040, 336.6), (1026, 339), (1031, 347), (1045, 349), (1045, 362), (1031, 361.4), (1009, 350), (975, 351)]; o = cq(PA, 9.4, 9.4, 1.8, A, r=.7); p.append(fin(o, .8)); T2 = tree(p[-1]); o = cq([(975, 350), (1009, 349), (1031, 360), (1048, 360), (1048, 370), (1040, 371.6), (1032, 367), (1016, 366), (975, 354)], 8.4, 8.4, 2.0, D, r=.6); p.append(fin(o, .7)); o = cq([(1008, 334), (1076, 328), (1076, 350), (1030, 352)], 6.0, 6.0, 1.0, K); p.append(fin(o, .4))
    a, b = CAM.at_y(1047, 342.6, 9)[:2], CAM.at_y(1074, 371, 9)[:2]; zc = (a[1] + b[1]) / 2; r = (a[1] - b[1]) / 2; oct_ = lambda e: [((r + e) * math.cos(math.radians(22.5 + 45 * i)) * 1.0, zc + (r + e) * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]; p.append(bevel(xprism(oct_(.9), a[0], b[0] - 2, X2), .8, 2, 28)); p.append(bevel(xprism(oct_(1.6), a[0] + 3, a[0] + .4, K), .4, 1, 28))
    # butt pad
    PP = [(1076, 216), (1088, 212.8), (1103, 212), (1112, 216), (1119, 225), (1121, 238), (1113.6, 352), (1108, 365), (1097, 373), (1076, 374.6), (1078, 345), (1088, 332), (1092, 310), (1092, 277), (1085.6, 268), (1087, 236)]; o = cq(cr(PP, 1, .1), 13.4, 13.4, 3.4, D, r=1.0); p.append(fin(o, 1.0)); T3 = tree(p[-1]); PK = [(1078, 222), (1096, 220), (1096, 368), (1080, 370), (1070, 345), (1080, 330), (1080, 236)]; o = cq(PK, 11.6, 12.0, 2.0, K, r=.8); p.append(fin(o, .8))
    for s in (1, -1):
        for u, v in ((1096.4, 227.6), (1095.8, 252.8), (1088.6, 349.6)): sr(u, v, 13.5, 3.2, s, p)
        addp(p, lnC(T3, [(1119, 241), (1109, 252), (1107, 262), (1102.6, 334), (1105, 341), (1113, 350)], s, K, .6, .1, 5), lnC(T3, [(1090, 218), (1093, 234), (1091, 266), (1097, 278), (1097, 310), (1093, 332)], s, S_, .3, .05, 6), lnC(T2, [(1010, 329), (1074, 323.6)], s, K, .7, .1, 6), lnC(T2, [(1003, 326), (1072, 320.4)], s, S_, .3, .06, 6))
        for i in range(6): v = 260.6 + i * 14.7; u = 1115 - i * .95; p.append(pl([(u - 3, v - 3.4), (u + 2.8, v - 3.8), (u + 2.6, v + 3.4), (u - 3.2, v + 3.8)], 13.6, .8, .2, H, s, .3)); p.append(rim([(u - 3, v + 4), (u + 2.6, v + 3.6)], 13.5, s, S_, .26))
    return J('Stock', [q for q in p if q])
def build_trigger():
    P = [(836, 390), (842, 397), (845.6, 411), (844.6, 423), (838, 436.6), (842, 441), (848.6, 437.6), (853.6, 427), (856.6, 414), (860, 409), (869, 407.6), (869, 388)]; o = cq(cr(P, 1, .08), 5.4, 5.4, 1.5, M['sil'], r=.9); p = [soft(o, .7, 24)]; T = tree(p[0])
    for s in (1, -1): p.append(lnC(T, [(846, 396), (850, 410), (849, 424), (843, 437)], s, M['rim'], .34, .06, 5))
    return J('Trigger', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('lzx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#274483', '#213b73', {'metal': 0.35, 'rough': 0.42, 'wear': '#7f9bcb', 'edge': 0.4, 'scratch': 0.22, 'dirt': 0.25, 'patch': 0.02, 'pits': 0.03}), ('bld', '#132747', '#0f1f3a', {'metal': 0.3, 'rough': 0.46, 'wear': '#4a6a9c', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3, 'patch': 0}), ('gry', '#69757a', '#5e6a6f', {'metal': 0.35, 'rough': 0.48, 'wear': '#a8b3b7', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.3}), ('gud', '#454c50', '#3a4144', {'metal': 0.35, 'rough': 0.5, 'wear': '#7b8488', 'edge': 0.45, 'scratch': 0.28, 'dirt': 0.3}), ('blk', '#1a1d1f', '#141718', {'metal': 0.3, 'rough': 0.5, 'wear': '#454a4e', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#69757a', '#5e6a6f', {'metal': 0.35, 'rough': 0.48}), ('spn', '#2b3033', '#24292c', {'metal': 0.3, 'rough': 0.5, 'wear': '#5b6367', 'edge': 0.4}), ('drk', '#0b0c0d', '#08090a', {'metal': 0, 'rough': 0.9, 'wear': '#1b1c1d', 'edge': 0.2}), ('stl', '#9a9ca4', '#8b8d95', {'metal': 0.8, 'rough': 0.3, 'wear': '#cfd1d6', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.25}), ('stl2', '#7b7e82', '#6d7074', {'metal': 0.8, 'rough': 0.32, 'wear': '#b9bcbf'}), ('sil', '#a4a5ab', '#95969d', {'metal': 0.55, 'rough': 0.36, 'wear': '#d3d5da', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.2}), ('chr', '#5b5e64', '#50535a', {'metal': 0.9, 'rough': 0.24, 'wear': '#b9bcc2', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('rub', '#25292b', '#1e2224', {'metal': 0.05, 'rough': 0.7, 'wear': '#585c5f', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbl', '#484f52', '#3e4548', {'metal': 0.05, 'rough': 0.62, 'wear': '#7c8286', 'edge': 0.2, 'patch': 0, 'pits': 0}), ('wht', '#d4d9e0', '#cad0d8', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('bed', '#7f98c8', '#728bbb', {'metal': 0.4, 'rough': 0.4, 'dirt': 0.12}), ('rim', '#aab2b8', '#9da5ab', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('org', '#c77f35', '#b8722b', {'metal': 0, 'rough': 0.55, 'edge': 0.1, 'patch': 0, 'pits': 0}), ('red', '#b1493a', '#a03f31', {'metal': 0, 'rough': 0.55, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('cop', '#a4654c', '#935740', {'metal': 0.7, 'rough': 0.38, 'patch': 0, 'pits': 0}), ('brs', '#a88a5c', '#97794c', {'metal': 0.8, 'rough': 0.34, 'patch': 0, 'pits': 0}), ('ind', '#2b35a8', '#242d96', {'metal': 0.1, 'rough': 0.28, 'edge': 0.1, 'patch': 0, 'pits': 0}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100200 + i, **k)
    energy('cya', '#5ffff4', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('lzx_frs_gls', '#7fe6e6', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO, GBT, GCB)]
    for n, f in (('Barrel', build_barrel), ('Rail', build_rail), ('Cradle', build_cradle), ('Block', build_block), ('Cells', build_cells), ('Receiver', build_receiver), ('Lens', build_lens), ('Sight', build_sight), ('Frame', build_frame), ('Battery', build_battery), ('Grip', build_grip), ('Stock', build_stock), ('Trigger', build_trigger)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN), ('GlowCyanBat', GBT), ('OpticFrostBat', GCB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 930, 470); pr('TRIG', 850, 415); pr('FORE', 400, 465); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'LAZZER BLAZZER', {}, {k_: v_ for k_, v_ in {'Trigger': at3(Xp(852, 392), 0, Zp(852, 392)), 'Battery': at3(-480, 0, -225), 'GlowCyanBat': at3(-480, 0, -225), 'OpticFrostBat': at3(-480, 0, -225)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
