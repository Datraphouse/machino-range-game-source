# DA BLASTOO scrap heavy rifle (game id bls, build id bsx). Traced through its solved photo camera, on Legendary Grade/Black Clanker.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (lit slots, sights), GlowAlt (drum cells); GlassTubes (drum cover); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'bsx_vp.py'\""))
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
def paints():
    for n in ('zrs', 'zgr'): blotch(n, '#5c3726', 16, .47 if n == 'zrs' else .52, .60); blotch(n, '#74422a', 60, .56, .66); blotch(n, '#2e1b14', 95, .60, .72); blotch(n, '#c2c1b8', 130, .63, .72)
    blotch('zrb', '#7a4226', 48, .54, .68); blotch('zrb', '#33211b', 26, .50, .64); blotch('zrb', '#94908a', 90, .61, .70); blotch('zdk', '#5a3424', 40, .53, .68); blotch('zdk', '#7a746c', 120, .64, .72)
    blotch('zch', '#6e4a36', 24, .52, .64); blotch('zch', '#a8a298', 80, .59, .69); blotch('zsl', '#4a4644', 170, .55, .68); blotch('zsl', '#c0bcb6', 260, .68, .74); blotch('zbn', '#5a4438', 50, .50, .66); blotch('zbn', '#a09890', 140, .62, .70)
    for n, c in (('zwo', '#2e1a0f'), ('zw2', '#1c100a')): blotch(n, c, 150, .46, .66, .07, 5); blotch(n, '#a06c42', 210, .60, .76, .05, 4)
    blotch('zwg', '#2a180e', 150, .47, .66, 1, 5, .07); blotch('zwg', '#74492c', 210, .60, .76, 1, 4, .05)
    for n in ('zrp', 'zr2'): blotch(n, '#6e4e28', 420, .52, .70, 1, 3); blotch(n, '#cdae7e', 560, .60, .72, 1, 3)
    for n in ('zp1', 'zp2', 'zp3', 'zlb'): blotch(n, '#6a4630', 60, .56, .70); blotch(n, '#8c8478', 150, .60, .70)
    blotch('zco', '#5a2a1c', 60, .56, .76); blotch('zbr', '#4c3c20', 70, .52, .72); blotch('zbl', '#6a3a24', 60, .50, .70); blotch('zc4', '#8a7a68', 90, .60, .75); blotch('zle', '#3a2016', 160, .5, .68); blotch('zmg', '#6a4a38', 90, .62, .72)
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
def rope(P, R, ms=None, pitch=None, st=2.4, ns=3, nn=5, fz=0):                                    # laid rope: strands wound round one curve, loose fibres
    pitch = pitch or R * 5.4; P = dens3(P, st); ms = ms or [M['zrp'], M['zr2'], M['zrp']]; T = [P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)] for i in range(len(P))]; T = [t / (np.linalg.norm(t) + 1e-9) for t in T]
    N = np.cross(T[0], [.31, .2, .93]); N /= np.linalg.norm(N); L = 0; F = []
    for i, t in enumerate(T):
        N = N - t * (N @ t); N /= np.linalg.norm(N) + 1e-9; L += np.linalg.norm(P[i] - P[i - 1]) if i else 0; F.append((N.copy(), np.cross(t, N), L))
    SP = [[P[i] + R * .52 * (n_ * math.cos(2 * math.pi * k / ns + 2 * math.pi * l / pitch) + b_ * math.sin(2 * math.pi * k / ns + 2 * math.pi * l / pitch)) for i, (n_, b_, l) in enumerate(F)] for k in range(ns)]
    o = [tubes(SP[::2], R * .56, ms[0], nn), tubes(SP[1::2], R * .56, ms[1], nn)]; H_ = []
    for _ in range(fz): i = rnd_.randrange(2, len(P) - 2); a = rnd_.random() * 6.28; d = F[i][0] * math.cos(a) + F[i][1] * math.sin(a); q = P[i] + d * R * .8; H_.append([q, q + d * 2.4 + T[i] * 3, q + d * 3.6 + T[i] * (5 + 3 * rnd_.random())])
    if H_: o.append(tubes(H_, .16, ms[0], 3))
    return o
def loop_(xt, xb, g, W=30.4, zt=29.6, zb=-111, r=7, a0=None, a1=None):                          # path round the body, leaning from xt on top to xb below
    H = []
    for cy, cz, q0 in ((W + g - r, zt + g - r, 0), (-(W + g - r), zt + g - r, 90), (-(W + g - r), zb - g + r, 180), (W + g - r, zb - g + r, 270)): H += [(cy + r * math.cos(math.radians(q0 + q)), cz + r * math.sin(math.radians(q0 + q))) for q in (0, 30, 60, 90)]
    return [(xt + (xb - xt) * (zt - z) / (zt - zb), y, z) for y, z in H] + [(xt + (xb - xt) * (zt - H[0][1]) / (zt - zb), *H[0])]
def knot(u, v, Y, a, R=3.0, s=1, tw=0):                                                       # gathered knot: three interlocked turns
    c = V3(u, v, Y); o = []
    for k, (f, e) in enumerate(((.5, .55), (1.7, .5), (2.7, .62))):
        f += tw; Q = [(c[0] + a * (math.cos(t) * math.cos(f) - e * math.sin(t) * math.sin(f)), s * (Y + 1.4 * k + 2.6 * math.sin(2 * t + f)), c[2] + a * (math.cos(t) * math.sin(f) + e * math.sin(t) * math.cos(f))) for t in [2 * math.pi * i / 14 for i in range(15)]]; o += rope(Q, R, pitch=17, st=2.5, fz=2)
    return o
def px3(L, Y, s=1): return [(lambda c: (c[0], s * c[1], c[2]))(V3(q[0], q[1], q[2] if len(q) > 2 else Y)) for q in L]
def band(L, Y, n, sp, r, m, s=1, k=5, nn=6, wob=.12):                                          # flat bundle of n cords lying side by side on the surface, spacing read in photo px
    C = [np.array(q) for q in cr3([np.array(V3(q[0], q[1], q[2] if len(q) > 2 else Y)) for q in L], k)]; yx = max(abs(c[1]) for c in C) + 1e-6; O_ = [[] for _ in range(n)]
    pr = lambda q: (lambda c: np.array([c[0] / c[2], c[1] / c[2]]) * CAM.f)(np.array(CAM.T) + np.array(CAM.X) * q[0] + np.array(CAM.Y) * q[1] + np.array(CAM.Z) * q[2])
    for j, c in enumerate(C):
        T_ = C[min(j + 1, len(C) - 1)] - C[max(j - 1, 0)]; f = min(1, max(0, c[1] / yx)); N = np.array([0, f, 1 - f]) if c[2] > (5 if c[0] > -590 else -17) else np.array([0, f, f - 1]) if c[0] < -735 and c[2] < -78 else np.array([0, 1., 0]); o_ = np.cross(T_, N); o_ /= np.linalg.norm(o_) + 1e-9; w = min(5.2, max(1.9 * r, sp / (np.linalg.norm(pr(c + o_) - pr(c)) + 1e-6)))
        for i in range(n): d = (i - (n - 1) / 2) * w + wob * math.sin(j * .7 + i * 2.1); O_[i].append((*(c + o_ * d), w))
    w = sum(q[3] for o in O_ for q in o) / sum(len(o) for o in O_); ml = list(m) if isinstance(m, (list, tuple)) else [m]; g = {}
    for i, o in enumerate(O_): g.setdefault(ml[i % len(ml)].name, (ml[i % len(ml)], []))[1].append([(a, s * (b - .3), c) for a, b, c, _ in o])
    return [tubes(L_, max(r, min(2.1, .41 * w)), m_, nn) for m_, L_ in g.values()]
def rivs(p, L, Y, r=1.9, m=None, mi=None, S=(1, -1)):                                          # domed rivets with a dished head
    for u, v in L:
        c = V3(u, v, Y)
        for s in S: p.append(axl((c[0], s * Y, c[2]), (0, s, 0), [(-1.4, 0), (-1.4, r * 1.12), (.3, r * 1.12), (.9, r * .86), (1.1, r * .55), (.7, r * .34), (.7, 0)], m or M['ams'], 10))
def row(a, b, n): return [(a[0] + (b[0] - a[0]) * i / (n - 1), a[1] + (b[1] - a[1]) * i / (n - 1)) for i in range(n)]
def rx(y0, z0, y1, z1, r, n=4):                                                               # rounded rectangle in the cross plane
    return [(cy + r * math.cos(math.radians(q0 + 90 * i / n)), cz + r * math.sin(math.radians(q0 + 90 * i / n))) for cy, cz, q0 in ((y1 - r, z1 - r, 0), (y0 + r, z1 - r, 90), (y0 + r, z0 + r, 180), (y1 - r, z0 + r, 270)) for i in range(n + 1)]
def xring(O_, I_, x0, x1, m, b=.8): return bevel(tidy(cut(xprism(O_, min(x0, x1), max(x0, x1), m), xprism(I_, min(x0, x1) - 3, max(x0, x1) + 3, m))), b, 1, 24)
def build_muzzle():                                                                           # burnt square muzzle: thick frame, floating oval liner, slag, curved ribs
    A, B, D, K, C_ = M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zch']; p = []
    o = oct_([(0, [(27, -31.4), (30, -28.6), (30, 23.6), (26, 28)]), (-1.6, [(27.6, -32), (30.8, -29), (30.8, 24.2), (26.6, 28.8)]), (-42, [(27.6, -32), (30.8, -29), (30.8, 25.4), (26.6, 30)])], C_, .9)
    o = cut(o, xprism(rx(-21.4, -27.4, 21.0, 23, 2.6), -34, 6, K)); o = bevel(o, .8, 1, 30); p.append(o); T = tree(o); p.append(bx(-33, -37, 24, -29, 25, K, .4))
    st = lambda w, h, k=18: [(w * (1 if abs(math.cos(t)) > .02 else 0) * math.copysign(abs(math.cos(t)) ** .8, math.cos(t)), -2.0 + h * math.copysign(abs(math.sin(t)) ** .72, math.sin(t))) for t in [2 * math.pi * (i + .5) / k for i in range(k)]]
    p.append(xring(st(16.6, 23.6), st(12.6, 19.6), 1.4, -34, M['zbn'], 1.1)); p.append(xring(st(17.4, 24.4), st(12.8, 19.8), -5, -9, D, .5))
    for y, z in ((17.5, 5), (17.5, -16), (-17.5, 8), (-17.5, -13)): p.append(bevel(xprism(rx(min(y, y * 1.26), z - 2.6, max(y, y * 1.26), z + 2.6, .4, 1), -14, -1, M['zbn']), .4, 1, 24))
    for z in (8, -18): p.append(bevel(xprism([(12, z - .5), (17, z - .5), (17, z + .5), (12, z + .5)], .8, 1.9, K), .1, 1, 24))
    for k in range(3):                                                                        # curved ribs sweeping round the rear corner of the block
        for s in (1, -1): p.append(tb(cr3([V3(342 + 9 * k * .7 - 3, 309 + 9 * k, 31) for _ in (0,)] and [(lambda c: (c[0], s * c[1], c[2]))(V3(u, v, 31.2)) for u, v in ((339 + 6 * k, 312 + 9 * k), (327 + 8 * k, 330 + 9 * k), (320 + 9 * k, 352 + 8 * k), (318 + 9.4 * k, 380 + 3 * k), (318.6 + 9.4 * k, 406 - 2.6 * k))], 4), 1.6, A, 10))
    def crust(fx, x0, x1, nx, ts, amp, seed, m):                                              # fused slag skin: noisy height field that feathers into the metal
        g = random.Random(seed); ph = [(g.random() * 6, g.random() * 6, .12 + .5 * g.random(), .12 + .5 * g.random()) for _ in range(9)]; nt_ = len(ts); V = []; F_ = []
        for i in range(nx + 1):
            for j, q in enumerate(ts):
                e0 = 3.2 * math.sin(j * .9 + seed) + 2.2 * math.sin(j * 2.3 + seed * 2); a = i / nx; x = x0 + (x1 - x0 + e0) * a + (1.2 * math.sin(j * 1.7 + seed)) * (1 - a); (y, z), (ny, nz) = fx(q); n_ = sum(math.sin(j * u * 2.2 + p0) * math.sin(i * v * 2.6 + p1) for p0, p1, u, v in ph) / 3
                e = min(1, 4 * min(a, 1 - a), 4 * min(j, nt_ - 1 - j) / (nt_ - 1) + .0); h = -.8 + e * (1.0 + amp * (.55 + .7 * n_ + .5 * g.random())); V.append(tuple(at3(x, y + ny * h, z + nz * h)))
        for i in range(nx):
            for j in range(nt_ - 1): k = i * nt_ + j; F_.append((k, k + 1, k + nt_ + 1, k + nt_))
        return fix_(mat(_mesh('cr', V, F_, m), m))
    RP = [(30.8, -4 + 29.4 * k / 9, 1, 0) for k in range(9)] + [(30.8 - 4.2 * k / 4, 25.4 + 4.6 * k / 4, 1 - k / 4, .2 + k / 4) for k in range(4)] + [(26.6 - 53.2 * k / 18, 30, 0, 1) for k in range(19)] + [(-26.6 - 4.2 * k / 4, 30 - 4.6 * k / 4, -k / 4, 1.2 - k / 4) for k in range(1, 5)] + [(-30.8, 25.4 - 29.4 * k / 9, -1, 0) for k in range(1, 10)]
    fx = lambda q: ((q[0], q[1]), (lambda h: (q[2] / h, q[3] / h))(math.hypot(q[2], q[3]))); p.append(crust(fx, -22, -37, 9, RP, 2.6, 3, M['zsl'])); p.append(crust(fx, -9, -22, 7, RP[12:34], 1.5, 8, M['zsl'])); p.append(crust(fx, -11, -25, 7, RP[1:9], 1.2, 12, M['zsl'])); p.append(crust(fx, -11, -25, 7, RP[33:42], 1.4, 14, M['zsl']))
    for i in range(22): q = rnd_.choice(((.2, -27 + 5 * rnd_.random(), -20 + 44 * rnd_.random()), (.2, -24 + 48 * rnd_.random(), 26.6), (.2, 25.8, -4 + 28 * rnd_.random()))); r = .7 + 1.2 * rnd_.random(); p.append(hull3([(q[0] + r * .5 * math.sin(f), q[1] + r * math.sin(t) * math.cos(f), q[2] + r * 1.3 * math.cos(t) * math.cos(f)) for t, f in [(rnd_.random() * 6.28, rnd_.random() * 3 - 1.5) for _ in range(14)]], M['zsl']))
    p.append(axl((.4, 25.6, -26), (1, 0, 0), [(0, 0), (0, 2), (.8, 1.8), (.4, 1), (.4, 0)], M['ams'], 10)); return J('Muzzle', [k for k in p if k])
def build_nose():                                                                             # lower box nose: rounded bezel, louvre grille, round lens, side openings
    A, B, D, K = M['zrs'], M['zrb'], M['zdk'], M['amk']; p = []
    o = oct_([(1.0, [(25.4, -110), (28.6, -107), (28.6, -37), (25.4, -33.8)]), (-1.4, [(26, -111.4), (30.2, -107.4), (30.2, -36.8), (26, -32.8)]), (-34, [(26, -111.4), (30.2, -107.4), (30.2, -36.8), (26, -32.8)])], A, 1.0); o = cut(o, xprism(rx(-25.4, -107, 24.8, -36.6, 3.2), -3.2, 6, D))
    HO = [(349 + 16 * math.cos(a), 512 + 16.5 * math.sin(a) - 4 * math.cos(a)) for a in [2 * math.pi * k / 20 for k in range(20)]]; o = cut(o, *[yprism(tri(mx(HO, 30)), min(s * 22, s * 40), max(s * 22, s * 40), K) for s in (1, -1)]); o = bevel(o, .7, 1, 30); p.append(o); T = tree(o)
    f = xprism(rx(-24.8, -106.4, 24.2, -37.2, 2.8), -5.4, -1.6, D); f = cut(f, *[xprism([(-20.6, z - 1), (20.4, z - 1), (20.4, z + 1), (-20.6, z + 1)], -3.8, 3, K) for z in [-41.4 - 2.95 * i for i in range(9)]], *[xprism([(y - .7, -84), (y + .7, -84), (y + .7, -69), (y - .7, -69)], -3.8, 3, K) for y in (-20, 20)]); p.append(bevel(f, .35, 1, 30))
    L = (-1.8, 0, -88.4); ax = (1, 0, 0); p += [axl(L, ax, [(0, 14.6), (0, 12.2), (.7, 12.2), (.9, 14.2), (0, 14.6)], D, 40), axl(L, ax, [(0, 12), (1.5, 11.6), (1.9, 9.6), (1, 8.8), (0, 8.8)], D, 40), axl(L, ax, [(0, 8.8), (1.4, 8.6), (.4, 7.4), (-.8, 7)], M['zbn'], 40), axl(L, ax, [(-.4, 7.2), (.9, 6.4), (2.2, 4.4), (2.9, 2.2), (3.1, 0)], M['zgl'], 32)]
    for i in range(4): a = .8 + i * 1.571; p.append(axl((-1, 10.6 * math.cos(a), -88.4 + 10.6 * math.sin(a)), ax, [(0, 0), (0, 1), (1.2, .9), (1.2, 0)], M['ams'], 8))
    for y, z in ((-18.6, -101), (18.2, -101)): p.append(axl((-1.4, y, z), ax, [(0, 0), (0, 2.6), (.9, 2.3), (.5, 1.4), (.5, 0)], B, 12)); p.append(bx(-.8, -.3, 0, 0, .1, K, 0) if 0 else bevel(xprism([(y - 2, z - .3), (y + 2, z - .3), (y + 2, z + .3), (y - 2, z + .3)], -.9, -.2, K), .05, 1, 24))
    p += ps([(314, 468), (350, 456), (352, 552), (320, 566), (316, 520)], 30.0, 31.0, B, .4); p += ps([(321, 574), (366, 557), (367, 600), (322, 612)], 30.0, 31.2, A, .4); ln(p, T, [(320, 412), (346, 405), (347, 455), (316, 466)], K, .8, .2, 6)
    rivs(p, [(326, 478), (333, 542), (333, 579), (352, 571)], 31.0, 2.0); return J('Nose', [k for k in p if k])
def build_body():                                                                             # sheet-metal barrel box: folded roof plates, louvred waist, riveted lower box
    A, B, D, K, G = M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zgr']; p = []
    U = lambda g=0.: [(28 + g, -6), (30 + g, -5), (30 + g, 20), (28.4 + g, 22.4 + g * .5), (22.6 + g * .5, 26.8 + g)]; o = oct_([(-40, U(-.8)), (-60, U(-.8)), (-404, U(-.8))], A, .8); p.append(o)
    for a, b, m in ((-131.6, -246, A), (-300, -402, A), (-246.4, -299.6, G)): p.append(oct_([(a, U(.2)), (a - .8, U(.9)), (b + .8, U(.9)), (b, U(.2))], m, .5))
    for a, b in ((-40, -86), (-88, -130)): p.append(oct_([(a, [(28.6, 8), (30.4, 9), (30.4, 20.4), (28.8, 23.6), (22.8, 27.5)]), (b, [(28.6, 8), (30.4, 9), (30.4, 20.4), (28.8, 23.6), (22.8, 27.5)])], A if b < -90 else G, .5))
    for i in range(4): p += [bevel(prof_([(-40, 5.4 - 3.2 * i), (-131, 5.4 - 3.2 * i), (-131, 7.2 - 3.2 * i), (-40, 7.2 - 3.2 * i)], s * 28.6, s * 31.0, B if i % 2 else A), .4, 1, 24) for s in (1, -1)]
    w = oct_([(-36, [(26, -36), (26.4, -34), (26.4, -5), (24, -2)]), (-404, [(26, -36), (26.4, -34), (26.4, -5), (24, -2)])], D, .5); T0 = tree(w)
    SL = [[(455, 325 + 4.6 * i - 0), (500, 311 + 4.4 * i), (500.4, 313 + 4.4 * i), (455.4, 327.4 + 4.6 * i)] for i in range(5)] + [[(512, 316), (525, 313), (525.4, 321.6), (512.6, 325)], [(530, 312), (542.6, 309), (543, 317), (531, 321)], [(559, 306), (597, 295.6), (598, 303), (560, 314)]] + [[(664 + 9.8 * i, 268 - 2.4 * i), (667.6 + 9.8 * i, 267 - 2.4 * i), (668 + 9.8 * i, 273.6 - 2.4 * i), (664.6 + 9.8 * i, 274.8 - 2.4 * i)] for i in range(4)]
    w = cut(w, *[yprism(tri(mx(L, 26.4)), min(s * 23.6, s * 40), max(s * 23.6, s * 40), K) for L in SL for s in (1, -1)]); p.append(bevel(w, .3, 1, 30)); T1 = tree(w)
    p += ps([(603, 282), (652, 270), (653.6, 283), (607, 296.6)], 26, 28, B, .5); p += ps([(654, 269), (790, 236), (791, 249), (656, 282)], 26, 27.2, B, .4); p += ps([(607, 304), (632, 297.6), (633, 302.6), (608, 309)], 26, 27, M['zlb'], .2)
    for i in range(7): p += ps([(664 + 9.8 * i, 268.4 - 2.4 * i), (667.4 + 9.8 * i, 267.6 - 2.4 * i), (667.8 + 9.8 * i, 274 - 2.4 * i), (664.4 + 9.8 * i, 275 - 2.4 * i)], 27, 27.8, K, .15)
    for i in range(9): u = 736 + 6.2 * i; v = 252.6 - 1.7 * i; p += ps([(u, v), (u + 2.4, v - .6), (u + 2.6, v + 3 + (i % 3)), (u + .2, v + 3.6 + (i % 3))], 27, 27.7, A, .1)
    p += [tb([(-40, s * 27.4, -33.4), (-404, s * 27.4, -33.4)], 1.6, B, 8) for s in (1, -1)]
    Lb = [(25, -112.6), (29.8, -108), (30.2, -38.4), (28.4, -34.2), (23.6, -32.6)]; o = oct_([(-32, Lb), (-404, Lb)], A, .9); p.append(o); T = tree(o)
    for P, y, m in (([(452, 372), (508, 356), (508, 416), (454, 428)], 31, G), ([(455, 430), (606, 393), (606, 462), (508, 496), (456, 512)], 31, B), ([(505, 440), (596, 416), (597, 452), (508, 478)], 31.8, G), ([(607, 392), (661, 377), (661, 470), (607, 488)], 32, G), ([(663, 372), (806, 330), (808, 392), (664, 438)], 31, B), ([(458, 516), (606, 466), (606, 490), (506, 527), (458, 544)], 31, A), ([(664, 442), (808, 396), (808, 420), (664, 468)], 31, A)): p += ps(P, 29.4, y, m, .5)
    for P, m in (([(663, 319), (806, 281), (806, 297), (663, 337)], M['zp1']), ([(663, 339), (806, 299), (806, 306), (663, 350)], M['zp2']), ([(663, 380), (806, 338), (806, 349), (663, 394)], M['zp1']), ([(663, 394.4), (806, 349.4), (806, 367), (663, 413.6)], M['zp2']), ([(663, 414), (806, 367.4), (806, 384), (663, 433)], M['zp3'])): p += ps(P, 30, 31.7, m, .25)
    LB = rcq([(508, 365), (660, 322.6), (661, 365), (512, 405)], 3, 2); p += ps(LB, 30, 31.5, M['zlb'], .3); ink = M['zin']
    TL_ = tree(p[-2]); TL2 = tree(p[-1]); [p.append(drape(txs('DA BLASTOO', (516 + a, 390 + b), (656 + a, 352 + b), 32, 1, ink, 28, 1), TL_, 1)) for a, b in ((-.5, -.4), (.5, .4))]; [p.append(drape(txs('DA BLASTOO', (656 + a, 352 + b), (516 + a, 390 + b), 32, -1, ink, 28, 1), TL2, -1)) for a, b in ((-.5, -.4), (.5, .4))]
    for u in (525.5, 562, 629.5, 648.5): v = 390 - .271 * (u - 516) - 11; p += ps([(u - .7, v - 21), (u + .7, v - 21.4), (u + .7, v + 14), (u - .7, v + 14.4)], 31, 32.1, M['zlb'], 0)
    p += ps([(476, 392), (498, 386), (499, 408), (495, 409), (494, 396), (482, 399), (483, 413), (478, 414)], 30.6, 32.4, D, .4); p += ps([(747, 312), (766, 306), (766, 309), (747, 315.4)], 30.6, 32.2, K, .2); p += ps([(744, 433), (764, 427), (764, 431), (748, 436), (748, 441), (744, 442)], 30.6, 32, D, .3)
    rivs(p, row((516, 507), (594, 476), 5) + [(518, 486), (452, 531), (476, 524)] + row((671, 449), (764, 414), 5) + [(780, 408), (794, 402)], 31.0, 2.0); rivs(p, [(613, 418), (613, 446), (614, 474), (655, 399), (655, 430), (656, 454)], 32.0, 2.1); rivs(p, [(545, 243), (551, 270), (582, 263), (615, 256), (648, 249.6), (683, 241.6), (730, 207.6), (759, 201), (782, 194.6), (811, 189)], 30.9, 2.1); rivs(p, [(497, 262), (450, 268)], 30.4, 1.8)
    T2 = tree(p[1]); ln(p, T2, [(546, 256), (600, 243), (702, 222)], K, .4, .1, 8); [p.append(axl((x, y, 27.2), (0, 0, 1), [(0, 0), (0, 2.2), (.9, 1.8), (.5, .9), (.5, 0)], M['ams'], 10)) for x in (-138, -238, -308, -392) for y in (-20, 20)]
    p.append(bevel(xprism(rx(-25, -107, 25, 24, 4, 1), -406, -402, D), .6, 1, 24)); return J('Body', [k for k in p if k])
def build_rope():                                                                             # sisal lashings: loops round the box, long diagonal line, three knots
    p = []; R = 4.0
    for xt, xb, r in ((-37, -30, 3.3), (-53, -39, 3.5), (-60.5, -47, 3.5), (-68, -56, 3.5)): p += rope(loop_(xt, xb, 2.5), r, fz=7)
    p += rope(loop_(-254, -249, 2.9), 3.5, fz=8); p += rope(loop_(-247.4, -256, 2.4), 3.0, fz=5)
    for xt, xb in ((-358, -346), (-365, -353), (-379, -371), (-386, -378)): p += rope(loop_(xt, xb, 2.4), 3.3, fz=6)
    for s in (1, -1):
        for d, w in ((-3.2, .3), (3.2, 0)): p += rope(cr3(px3([(446, 482 + d, 36), (470, 465 + d, 38), (500, 447 + d, 41), (560, 420 + d, 36), (640, 385 + d, 35.6), (712, 346 + d, 41), (770, 322 + d, 36), (830, 303 + d, 41)], 36, s), 4), 3.1, fz=6)
        for q in ((-98, -86), (-105, -93)): p += rope(cr3([(q[0] + 4, s * 37, -76), (q[0], s * 36, -92), (q[1], s * 34.6, -108), (q[1] + 2, s * 26, -115), (q[1] + 2, 0, -115)], 4), 3.2, fz=4)
        p += knot(494, 446, 38, 10.6, 3.2, s, .4) + knot(716, 340, 38, 11.6, 3.4, s, 1.2) + knot(826, 304, 38, 12.4, 3.4, s, 0)
        p += rope(cr3(px3([(500, 440, 40), (492, 428, 43), (482, 422, 42), (474, 432, 40), (484, 446, 42)], 40, s), 4), 3.0, fz=4); p += rope(cr3(px3([(836, 306, 41), (848, 312, 41), (858, 318, 38), (852, 324, 37)], 40, s), 4), 3.0, fz=8)
    return J('Rope', p)
def tagp(p, C, tilt, L_, W_, Y, s, txt):                                                       # rolled-edge dog tag with raised lettering, hanging at a tilt
    c = V3(*C, Y); ca, sa = math.cos(tilt), math.sin(tilt); Q = [(c[0] + a * ca - b * sa, c[2] + a * sa + b * ca) for a, b in rx(-W_ / 2, -L_ / 2, W_ / 2, L_ / 2, W_ * .46, 6)]
    pt = lambda a, b: (c[0] + a * ca - b * sa, c[2] + a * sa + b * ca); h = pt(0, L_ / 2 - 3.2); t = yprism(tri(Q), min(s * Y, s * (Y + 1.1)), max(s * Y, s * (Y + 1.1)), M['ztg']); t = cut(t, yprism([(h[0] + 1.3 * math.cos(q), h[1] + 1.3 * math.sin(q)) for q in [i * .785 for i in range(8)]], min(s * (Y - 4), s * (Y + 5)), max(s * (Y - 4), s * (Y + 5)), M['amk'])); p.append(bevel(t, .3, 1, 30))
    p.append(tb([(x, s * (Y + .8), z) for x, z in Q + Q[:1]], .8, M['ztg'], 6))
    for i, w in enumerate(txt):
        b = L_ / 2 - 9.4 - 4.6 * i
        for k, ch in enumerate(w):
            if ch == ' ': continue
            a = (-(len(w) - 1) / 2 + k) * 2.25 * -s * (1 if s > 0 else 1); q = pt(a, b); r = [(.8, 1.35), (.9, 1.1), (.7, 1.4)][(ord(ch) + i) % 3]; O_ = [pt(a + e, b + f) for e, f in ((-r[0], -r[1]), (r[0], -r[1]), (r[0], r[1]), (-r[0], r[1]))]; o = yprism(tri(O_), min(s * (Y + .9), s * (Y + 1.55)), max(s * (Y + .9), s * (Y + 1.55)), M['zt2']); p.append(o if ord(ch) % 2 else cut(o, yprism([pt(a + e * .4, b + f * .4) for e, f in ((-r[0], -r[1]), (r[0], -r[1]), (r[0], r[1]), (-r[0], r[1]))], min(s * Y, s * (Y + 3)), max(s * Y, s * (Y + 3)), M['ztg'])))
def beads(p, L, Y, s, r=.95, st=2.6):
    C = dens3(cr3(px3(L, Y, s), 5), st); p.append(tubes([C], .42, M['ztg'], 5))
    for q in C: p.append(axl((q[0], q[1] - s * r, q[2]), (0, s, 0), [(0, 0), (r * .3, r * .72), (r, r), (r * 1.7, r * .72), (r * 2, 0)], M['ztg'], 7))
def build_tags():                                                                             # four dog tags on ball chain
    p = []
    for s in (1, -1):
        tagp(p, (398, 501), .30, 40, 21, 41.4, s, ['BLASTOO', 'M1 0774', 'RANGE']); tagp(p, (424, 503), -.06, 40, 21, 43.6, s, ['MACHINO', 'NO 0915', 'TYPE O', 'SCRAP'])
        tagp(p, (431, 415), -.05, 40, 21, 45.8, s, ['ARMOR', 'WARS 74', 'UNIT 5', 'RIVET', 'KEEP']); tagp(p, (448, 364), -.10, 40, 21, 48.2, s, ['DA BLAST', 'CREW 12', 'LOUD', 'PROUD'])
        beads(p, ([(352, 204, 0)] if s > 0 else []) + [(372, 207, 22), (396, 212, 31), (410, 226, 38), (416, 246, 39), (421, 270, 40), (429, 300, 41), (438, 318, 46)], 38, s); beads(p, [(404, 290, 38), (407, 312, 39), (411, 338, 40), (416, 362, 42), (420, 374, 45)], 40, s); beads(p, [(392, 388, 38), (394, 412, 38), (397, 440, 40), (402, 458, 42)], 38, s)
        p.append(tb(cr3(px3([(424, 284, 40.4), (431, 296, 41.4), (438, 306, 44), (442, 316, 47.6)], 42, s), 4), .9, M['ztg'], 6))
    return J('Tags', p)
def build_wires():                                                                            # leather cord and copper wire lashings along the whole gun
    p = []; W_, L_, C_ = M['zcw'], M['zle'], M['zco']
    for s in (1, -1):
        p += band([(318, 222, 0), (352, 214, 18), (376, 232, 31), (388, 262, 34), (396, 300, 34), (401, 350, 35), (404, 400, 35), (406, 440, 34)], 34, 5, 3.0, 1.25, [L_, W_, L_], s, 5)
        p += band([(842, 130, 0), (905, 122, 20), (918, 140, 30), (925, 160, 31), (912, 180, 32)], 30, 5, 3.4, 1.2, L_, s, 5); p += band([(926, 122, 22), (946, 170, 31), (960, 225, 33), (972, 290, 40)], 32, 5, 3.3, 1.2, L_, s, 5)
        p += band([(920, 115, 18), (966, 122, 24), (974, 170, 30), (978, 230, 33), (984, 290, 38)], 32, 5, 3.1, 1.2, L_, s, 5); p += band([(985, 168, 28), (1004, 178, 28), (1004, 200, 28), (990, 232, 30), (976, 268, 34)], 30, 4, 3.2, 1.1, L_, s, 5)
        p.append(tb(cr3(px3([(822, 137, 0), (850, 128, 12), (890, 128, 26), (905, 146, 32), (907, 178, 33), (897, 240, 34), (884, 300, 34), (874, 330, 40)], 33, s), 6), 1.7, C_, 8)); p.append(tb(cr3(px3([(985, 158, 24), (1004, 168, 25), (1014, 190, 26), (1017, 230, 27), (1008, 280, 28), (1000, 330, 33)], 27, s), 6), 1.6, C_, 8))
        p += band([(985, 262, 27), (1040, 240, 24), (1085, 222, 24)], 24, 4, 4.0, 1.05, L_, s, 6); p += band([(1006, 335, 24), (1035, 318, 24), (1054, 290, 24), (1056, 240, 24), (1058, 200, 23), (1064, 178, 22), (1050, 160, 14), (1010, 158, 0)], 23, 5, 3.0, 1.05, L_, s, 6)
        p += band([(1074, 276, 0), (1080, 274, 14), (1083, 262, 18.4), (1086, 240, 18.6), (1092, 215, 19.8), (1094, 185, 20), (1092, 160, 17), (1086, 146, 8), (1080, 142, 0)], 21, 5, 2.8, 1.0, L_, s, 4); p += band([(1092, 270, 0), (1097, 268, 14), (1101, 254, 18.2), (1104, 240, 18.4), (1107, 212, 19.8), (1109, 180, 20), (1106, 156, 17), (1100, 142, 8), (1094, 139, 0)], 21, 4, 2.8, 1.0, L_, s, 4); p += band([(1100, 268, 0), (1106, 265, 13), (1110, 252, 18), (1122, 225, 19.6), (1131, 180, 20.4), (1126, 154, 17), (1106, 145, 8), (1086, 142, 0)], 21, 3, 3.0, 1.05, L_, s, 6)
        p.append(tb(cr3(px3([(1000, 160, 2), (1040, 151, 9), (1068, 160, 17.4), (1088, 184, 19.8)], 20, s), 5), 1.5, C_, 7))
        for i in range(9): u = 868 + rnd_.random() * 4; v = 214 + 6.2 * i; p.append(tb(px3([(u, v + 3), (905, v - 6 + rnd_.random() * 3), (950, v - 18 + rnd_.random() * 3), (988, v - 29)], 29.6 + .8 * (i % 3), s), 1.25, L_ if i % 3 else W_, 6))
        for i in range(9): v = 352 + 8.0 * i; p.append(tb(px3([(884, v + 4 + rnd_.random() * 3), (920, v - 3 + rnd_.random() * 4), (964, v - 16)], 30.2 + .9 * (i % 2), s), 1.9, L_ if i % 2 else W_, 6))
    return J('Wires', p)
def build_receiver():                                                                         # scrap receiver: steel core, dovetail roof, rear hood, lower frame and guard
    A, B, D, K, G = M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zgr']; p = []
    H = lambda f=1.: [(27 * f, -113), (28.4 * f, -110), (28.4 * f, 18), (25 * f, 23.6)]; o = oct_([(-403, H(.97)), (-405, H()), (-556, H()), (-562, H(.95))], D, 1.0); p.append(o); T = tree(o)
    p += ps([(858, 153), (900, 143), (902, 158), (868, 166)], 27.6, 30.4, A, .7); p += ps([(862, 156), (869, 200), (868, 214), (864, 214), (858, 165)], 27.6, 31, G, .5); p += ps([(872, 170), (895, 164), (897, 200), (873, 207)], 27.6, 29.6, B, .5); p += ps([(938, 150), (980, 140), (984, 188), (946, 196)], 27.6, 30, G, .6); p += ps([(961, 152), (967, 150.6), (968, 172), (962, 174)], 29, 31, A, .3)
    p.append(bevel(tidy(prof_([(-436, 20), (-556, 20), (-556, 31), (-548, 35.4), (-446, 35.4), (-438, 30)], -12, 12, D)), 1.2, 1, 24)); T3 = [(-452 - 13 * i) for i in range(8)]; p += [bevel(prof_([(x, 33), (x - 7.4, 33), (x - 7, 37.8), (x - .8, 37.8)], -13.4, 13.4, G), .7, 1, 24) for x in T3]
    p.append(bevel(tidy(prof_([(-546, 14), (-572, 10), (-574, 26), (-566, 34), (-548, 36)], -21, 21, G)), 1.6, 1, 24)); p.append(bevel(tidy(prof_([(-572, 8), (-588, 4), (-588, 18), (-582, 24), (-573, 24)], -15, 15, D)), 1.2, 1, 24)); [p.append(axl((-560, s * 20.6, 25), (0, s, 0), [(0, 0), (0, 4), (1.4, 3.6), (.8, 2), (.8, 0)], M['ams'], 14)) for s in (1, -1)]
    o = oct_([(-560, [(18, -112), (22, -108), (22, -58), (18, -54)]), (-640, [(18, -112), (22, -108), (22, -58), (18, -54)]), (-738, [(16, -100), (20, -97), (20, -60), (16, -56)])], G, .9); p.append(o); T4 = tree(o)
    p += ps([(1002, 268), (1040, 256), (1042, 304), (1008, 316), (1000, 300)], 21, 24, D, .7); p += ps([(1013, 283), (1032, 279), (1032, 282), (1013, 286)], 23.4, 24.6, A, .2); p += ps([(1040, 256), (1078, 244), (1079, 252), (1041, 264)], 21, 24.4, G, .6); p += ps([(1064, 262), (1078, 257), (1076, 276), (1067, 279)], 19, 23.4, B, .6); p.append(None)
    c = V3(1043, 275, 24); [p.append(axl((c[0], s * 22, c[2]), (0, s, 0), [(0, 0), (0, 5), (2, 4.6), (1.2, 3), (1.2, 0)], K, 18)) for s in (1, -1)]
    GD = [(-588, -108), (-588, -118), (-594, -132), (-606, -140), (-640, -140), (-654, -134), (-662, -124), (-662, -108)]; p.append(bevel(tidy(cut(prof_(GD, -6, 6, D), prof_([(-592.4, -106), (-592.4, -117), (-597, -129), (-607, -136), (-639, -136), (-650, -131), (-657, -122), (-657, -106)], -20, 20, K))), .9, 1, 24))
    p.append(bevel(tidy(prof_([(-414, -100), (-568, -100), (-568, -120), (-560, -124), (-424, -124), (-414, -118)], -30.4, 30.4, B)), 1.4, 1, 24)); p[-1] = cut(p[-1], prof_([(-421, -90), (-562, -90), (-562, -140), (-421, -140)], -28.8, 28.8, K)); return J('Receiver', [k for k in p if k])
def build_mag():                                                                              # tall magazine: slate body, slat packing, bellows, notched steel boot, hose clamp, cables
    A, B, D, K, G, N_ = M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zgr'], M['zmg']; p = []; F = lambda z, g=0.: [(z, -419.6 + g, -563 - g, 27.6 + g)]
    q = lambda g, r: [(a, b) for a, b in rx(-563 + g, -28 + g, -420 - g, 28 - g, r, 3)]; slab = lambda z0, z1, g, r, m, b=.7: bevel(zp_(q(g, r), z0, z1, m), b, 1, 24)
    o = slab(-242, -104, 1.6, 4, N_); p.append(o); p += [bevel(prof_([(-436 - 34 * i, -110), (-441 - 34 * i, -110), (-441 - 34 * i, -240), (-436 - 34 * i, -240)], s * 25.6, s * 28.0, D), .5, 1, 24) for i in range(4) for s in (1, -1)]; p += [bevel(xprism([(y - 2, -240), (y + 2, -240), (y + 2, -110), (y - 2, -110)], -422, -420.2, D), .4, 1, 24) for y in (-12, 12)]
    for i in range(5): z = -200 - 6.6 * i; g = -2.0 - .5 * math.sin(i * 1.9); p.append(slab(z - 5.8, z, g, 7, M['zwo'] if i == 4 else M['zdk'] if i % 2 else M['zw2'], .9))
    for i in range(4): z = -246 - 10.2 * i; p.append(slab(z - 9.4, z + .2, -.4, 7, M['zbl'], 4.2)); p.append(slab(z - 10.4, z + 1, 4.6, 5, K, .2))
    b = slab(-319, -284, -1.6, 3.2, A, 1.4); b = cut(b, slab(-300, -270, 2.4, 3, K, 0)); b = cut(b, *[yprism([(-428, -314), (-437, -314), (-437, -312), (-430, -312), (-430, -309), (-428, -309)], min(s * 28.6, s * 40), max(s * 28.6, s * 40), K) for s in (1, -1)], *[yprism([(-538, -314), (-549, -314), (-549, -306), (-547, -306), (-547, -312), (-538, -312)], min(s * 28.6, s * 40), max(s * 28.6, s * 40), K) for s in (1, -1)]); p.append(bevel(b, .4, 1, 30))
    for P, y, m in (([(880, 614), (892, 608), (894, 668), (881, 678)], 29.8, B), ([(895, 620), (906, 614), (908, 660), (922, 652), (922, 600), (937, 594), (938, 640), (964, 626), (964, 640), (895, 676)], 31.4, G), ([(893, 607), (920, 598), (920, 648), (908, 658), (906, 612), (894, 619)], 30.2, B), ([(922, 590), (946, 578), (946, 634), (937, 640), (936, 594), (923, 599)], 30.6, G), ([(900, 598), (916, 590), (916, 598), (901, 606)], 29.4, B)): p += ps(P, 27, y, m, .5)
    rivs(p, [(887, 648), (942, 616)], 30.6, 1.6); rivs(p, [(909, 661), (919, 654)], 30.4, 1.2, K)
    def clamp(z, g, w, tilt, m, n):                                                           # slotted worm-drive band
        P = q(-g, 7); T = [(a, b, z + tilt * (a + 420)) for a, b in P]; o = []; k = len(T)
        V = [tuple(at3(a, b, c + e)) for e in (-w / 2, w / 2) for a, b, c in T] + [tuple(at3(-491.5 + (a + 491.5) * .985, b * .96, c + e)) for e in (-w / 2, w / 2) for a, b, c in T]
        Fc = [f for i in range(k) for j in [(i + 1) % k] for f in ((i, j, k + j, k + i), (2 * k + i, 3 * k + i, 3 * k + j, 2 * k + j), (k + i, k + j, 3 * k + j, 3 * k + i), (i, 2 * k + i, 2 * k + j, j))]; o.append(fix_(mat(_mesh('cl', V, Fc, m), m)))
        for s in (1, -1): o += [bevel(prof_([(x, z + tilt * (x + 420) - w * .3), (x - 1.5, z + tilt * (x + 420) - w * .3), (x - 1.9, z + tilt * (x + 420) + w * .3), (x - .4, z + tilt * (x + 420) + w * .3)], s * (28 + g - .4), s * (28 + g + .5), K), .1, 1, 24) for x in [-428 - 3.6 * i for i in range(n)]]
        o += [bevel(xprism([(y, z - w * .3), (y + 1.4, z - w * .3), (y + 1.8, z + w * .3), (y + .4, z + w * .3)], -420.4 + g, -419.4 + g, K), .1, 1, 24) for y in [-23 + 3.4 * i for i in range(14)]]; return o
    p += clamp(-181, 1.4, 9.0, 0, M['zbr'], 8); c = V3(764, 499, -30); p.append(axl((-416, -33, -179), (0, -1, 0), [(-8, 0), (-8, 4.6), (0, 4.6), (1, 5.6), (5, 5.6), (6, 4), (6, 0)], M['zrb'], 16))
    for z, D_, xo in ((-189, 30, -412.5), (-199, 32, -413.5)): p.append(tb([(xo - 26, 33.2, z + 8), (xo - 12, 33.2, z + 5)] + [(xo - 9 * abs(math.cos(a)) ** 3, 33 * math.cos(a), z - D_ * math.sin(a) ** .8) for a in [math.pi * (i + .5) / 22 for i in range(22)]] + [(xo - 12, -33.2, z + 5), (xo - 26, -33.2, z + 8)], 2.0, M['zru'], 8))
    for u, v, Y, R_, f, a, n in ((898, 558, 50, 13.6, 'zc3', 'moon', (.12, 1, -.02)), (940, 557, 46, 13.2, 'zc1', 'r', (.05, 1, .02))):      # two caps ride on the magazine
        c = V3(u, v, Y); capb(p, (c[0], Y - 2.6, c[2]), n, R_, f, a, 1); p.append(axl((c[0], 24, c[2]), (0, 1, 0), [(0, 0), (0, 3), (Y - 25, 3), (Y - 25, 0)], M['zdk'], 8))
    return J('Mag', [k for k in p if k])
def zp_(P, z0, z1, m): V = [tuple(at3(a, b, z)) for z in (z0, z1) for a, b in P]; n = len(P); return fix_(mat(_mesh('zp', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m), m))
RC, RZ, RR = -457.0, -118.0, 68.0
def rgp(a, r, y): t = math.radians(a); return (RC + r * math.cos(t), y, RZ + r * math.sin(t))
def build_coil():                                                                             # twin copper pipe ring: wound coils, knurled brass caps, rubber sleeve, clamps, plugs
    C_, W_, G, K, S_ = M['zco'], M['zcw'], M['zbr'], M['amk'], M['ams']; p = []
    for s in (1,):
        Y = 46.0
        for d in (-5.0, 5.0): p.append(tb([rgp(a, RR + d, s * Y) for a in np.linspace(88, -224, 64)], 4.7, C_, 16))      # +x is toward the muzzle; ring open at the top
        def coil(a0, a1, n, r=1.35):
            for i in range(n):
                a = a0 + (a1 - a0) * i / max(n - 1, 1); t = math.radians(a); er = np.array([math.cos(t), 0, math.sin(t)]); c = np.array(rgp(a, RR, s * Y)); p.append(tb([tuple(c + er * (11.0 * math.copysign(abs(math.cos(q)) ** .7, math.cos(q))) + np.array([0, 6.3 * math.copysign(abs(math.sin(q)) ** .8, math.sin(q)), 0])) for q in [2 * math.pi * j / 18 for j in range(19)]], r, W_ if i % 2 else C_, 6))
        for a0, a1, n in ((80, 58, 9), (-44, -58, 6), (-72, -84, 6), (-98, -112, 7), (-124, -138, 7), (-150, -164, 7), (-211, -219, 5)): coil(a0, a1, n)
        def cap(a, dr, L=26, R_=13.4):                                                        # knurled brass cap with a toothed crown
            t = math.radians(a); c = np.array(rgp(a, RR, s * Y)); d = np.array([-math.sin(t), 0, math.cos(t)]) * dr; e = np.array([d[2], 0, -d[0]]); f = np.array([0, 1., 0]); p.append(axl(tuple(c), tuple(d), [(0, 0), (0, R_ * .86), (2.4, R_ * .98), (4, R_ * .98), (4.6, R_ * .9), (L - 6, R_ * .9), (L - 5, R_ * 1.02), (L - 1, R_ * 1.02), (L, R_ * .92), (L, R_ * .6), (L - 5, R_ * .56), (L - 5, 0)], G, 28))
            for i in range(18):
                for j in range(5): q = 2 * math.pi * (i + .5 * (j % 2)) / 18; o_ = e * math.cos(q) + f * math.sin(q); x = c + d * (6.4 + 3.0 * j); k = [x + o_ * R_ * .88 + d * 1.3, x + o_ * R_ * .88 - d * 1.3, x + (e * math.cos(q + .15) + f * math.sin(q + .15)) * R_ * .88, x + (e * math.cos(q - .15) + f * math.sin(q - .15)) * R_ * .88, x + o_ * R_ * .97 + d * .6, x + o_ * R_ * .97 - d * .6]; p.append(hull3([tuple(v) for v in k], G))
            for i in range(9): q = 2 * math.pi * i / 9; o_ = e * math.cos(q) + f * math.sin(q); x = c + d * (L - 2.6) + o_ * R_ * 1.0; p.append(hull3([tuple(x + np.array(v) * 2.3) for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (.6, .6, .6), (-.6, -.6, .6), (.6, -.6, -.6), (-.6, .6, -.6))], G))
            return c, d
        cap(87, 1, 25, 13.2); cap(-221, -1, 25, 12.8)
        for a in (-207, -198.5, -190):                                                          # rubber sleeve rolls on the rear leg
            t = math.radians(a); c = np.array(rgp(a, RR, s * Y)); d = np.array([-math.sin(t), 0, math.cos(t)]); p.append(axl(tuple(c - d * 4.6), tuple(d), [(0, 11.6), (.8, 14.6), (3, 15.6), (6.4, 15.6), (8.6, 14.6), (9.4, 11.6)], M['zru'], 24))
        def hc(a, R_=13.8):                                                                    # small worm clamp round both pipes
            t = math.radians(a); er = np.array([math.cos(t), 0, math.sin(t)]); d = np.array([-math.sin(t), 0, math.cos(t)]); c = np.array(rgp(a, RR, s * Y)); el_ = lambda q, k: c + er * (12.2 * k * math.copysign(abs(math.cos(q)) ** .75, math.cos(q))) + np.array([0, 8.0 * k * math.copysign(abs(math.sin(q)) ** .8, math.sin(q)), 0]); n = 26
            V = [tuple(at3(*(el_(2 * math.pi * i / n, k) + d * e))) for k in (1, .93) for e in (-4.2, 4.2) for i in range(n)]; Fc = [f for i in range(n) for j in [(i + 1) % n] for f in ((i, j, n + j, n + i), (2 * n + i, 3 * n + i, 3 * n + j, 2 * n + j), (n + i, n + j, 3 * n + j, 3 * n + i), (i, 2 * n + i, 2 * n + j, j))]; p.append(fix_(mat(_mesh('hc', V, Fc, G), G)))
            for i in range(9): q = s * (.5 + .27 * i); x = el_(q, 1.0); x2 = el_(q + .10 * s, 1.0); nn = np.array([0, s * .5, 0]); p.append(hull3([tuple(x - d * 2.8 + nn), tuple(x + d * 2.8 + nn), tuple(x2 - d * 2.8 + nn), tuple(x2 + d * 2.8 + nn), tuple(x - nn), tuple(x2 - nn)], K))
            h = c - er * 15.5 + np.array([0, s * 3.4, 0]); p.append(axl(tuple(h - d * 7), tuple(d), [(0, 0), (0, 4.4), (9, 4.4), (10, 5.4), (14, 5.4), (14.8, 4.4), (14, 3), (14, 0)], S_, 14))
        hc(43); hc(-34)
        for a, r, m, L in ((-137, 1.06, M['zpl'], 17), (-122, 1.02, G, 16)):                   # threaded plugs standing off the outside of the ring
            t = math.radians(a); er = np.array([math.cos(t), 0, math.sin(t)]); c = np.array(rgp(a, RR + 8, s * (Y - 4))); p.append(axl(tuple(c), tuple(er), [(0, 0), (0, 8), (3, 8.6), (3.6, 10.2), (9, 10.6), (10, 9.6), (11, 10.6), (L + 1, 10), (L + 4, 7), (L + 4.6, 0)], m, 24))
        c = V3(874, 519, 53); e = V3(858, 550, 57); d = np.array(e, float) - np.array(c, float); p.append(axl(c, tuple(d / np.linalg.norm(d)), [(0, 0), (0, 7.4), (3, 8.2), (4, 10.2), (13, 10.6), (15, 9), (14.2, 5.4), (14.2, 0)], S_, 22)); g = rgp(-40, RR, s * Y); p.append(tb([tuple(np.array(c) + d / np.linalg.norm(d) * 3), c, tuple((np.array(c) + np.array(g)) / 2), g], 4.6, G, 12))
        p.append(tb(cr3(px3([(903, 318, 44), (918, 326, 45), (932, 342, 46), (939, 368, 46), (936, 400, 45), (925, 424, 44)], 45, s), 5), 4.6, M['zru'], 12)); p.append(axl(V3(928, 419, 44), tuple((np.array(V3(922, 432, 43.4)) - np.array(V3(928, 419, 44))) / np.linalg.norm(np.array(V3(922, 432, 43.4)) - np.array(V3(928, 419, 44)))), [(0, 0), (0, 5.2), (9, 5), (12, 3.4), (12, 0)], M['zru'], 16)); p.append(tb(px3([(924, 426, 43.6), (914, 460, 42), (900, 500, 40)], 42, s), 2.9, S_, 12))
        for a in (60, 25, -200, -215): t = math.radians(a); c = rgp(a, RR, s * 28); p.append(axl(c, (0, s, 0), [(0, 0), (0, 4), (14, 4), (14, 0)], M['zdk'], 10))      # hidden stand-offs hold the ring on the frame
    return J('Coil', [k for k in p if k])
def capb(p, c, n, R_, face, art, s=1):                                                         # crimped bottle cap: 21 flutes, printed disc
    n = np.array(n, float); n /= np.linalg.norm(n); u = np.cross([0, 0, 1.], n) if abs(n[2]) < .9 else np.array([1., 0, 0]); u /= np.linalg.norm(u); v = np.cross(n, u); c = np.array(c, float); N_ = 42; A_ = [2 * math.pi * i / N_ for i in range(N_)]
    rg_ = lambda r, h, w=0.: [tuple(at3(*(c + n * h + (u * math.cos(a) + v * math.sin(a)) * (r + (w if i % 2 else -w))))) for i, a in enumerate(A_)]
    V = rg_(R_ * 1.09, 0, .55) + rg_(R_ * 1.05, 2.2, .5) + rg_(R_ * .98, 5.0, .25) + rg_(R_ * .9, 5.9) + rg_(R_ * .82, 5.6); k = N_; Fc = [(a * k + i, a * k + (i + 1) % k, (a + 1) * k + (i + 1) % k, (a + 1) * k + i) for a in range(4) for i in range(k)] + [tuple(range(4 * k, 5 * k)), tuple(range(k))[::-1]]; p.append(fix_(mat(_mesh('cap', V, Fc, M['ztg'] if face != 'zc1' else M['zc5']), M['ztg'] if face != 'zc1' else M['zc5'])))
    d = lambda P, h, m: p.append(fix_(mat(_mesh('dk', [tuple(at3(*(c + n * h + u * a * R_ + v * b * R_))) for a, b in P], [tuple(range(len(P)))], m), m))) if 0 else p.append(hull3([tuple(c + n * e + u * a * R_ + v * b * R_) for a, b in P for e in (h - .5, h)], m))
    ci = lambda r, a0=0, a1=6.283, k=26: [(r * math.cos(a0 + (a1 - a0) * i / k), r * math.sin(a0 + (a1 - a0) * i / k)) for i in range(k + 1)]; d(ci(.8), 6.0, M[face]); f = -1 if s < 0 else 1
    st_ = lambda P, w, h, m: [d([(a[0] + w * q[0], a[1] + w * q[1]) for a in (P[i], P[i + 1]) for q in ((1, 0), (.3, .95), (-.8, .6), (-.8, -.6), (.3, -.95))], h, m) for i in range(len(P) - 1)]
    if art == 'moon': d(ci(.74, 3.5, 6.1), 6.3, M['zc2']); d([(a * .9 - .1, b * .9 + .16) for a, b in ci(.72)], 6.5, M[face]); [st_(P, .055, 6.8, M['zc4']) for P in ([(-.42, .1), (-.42, .42), (-.27, .22), (-.12, .42), (-.12, .1)], [(.0, .3), (.12, .42), (.26, .3), (.12, .16), (.0, .3)], [(-.2, -.3), (-.2, .0), (.0, -.04), (-.02, -.18), (-.2, -.18)], [(.14, -.2), (.26, -.06), (.38, -.2), (.26, -.32), (.14, -.2)])]
    else:
        L4 = M['zc5' if face == 'zc4' else 'zc4']; st_([(-.5, .3), (-.1, .42), (.4, .36)], .05, 6.4, L4); [st_(P, .06, 6.6, L4) for P in ([(-.5, -.12), (-.5, .2), (-.34, .16), (-.36, .02), (-.5, .0), (-.32, -.14)], [(-.2, .18), (-.2, -.08), (-.04, -.12), (.06, -.02), (.06, .18)], [(.2, -.12), (.2, .18), (.34, .0), (.48, .18), (.48, -.12)])]; st_([(-.36, -.34), (.0, -.28), (.4, -.36)], .045, 6.4, L4)
def build_caps():                                                                             # bottle caps wired on: own "Mo-Po" moon and "RUM" labels
    p = []
    for s in (1, -1):
        for u, v, Y, R_, f, a, n in [q for q in ((918, 207, 36, 13.4, 'zc3', 'moon', (.05, 1, .02)), (1017, 240, 29, 12.6, 'zc1', 'r', (.0, 1, .02)), (898, 558, 50, 13.6, 'zc3', 'moon', (.12, 1, -.02)), (940, 557, 46, 13.2, 'zc1', 'r', (.05, 1, .02)), (1093, 204, 24, 12.0, 'zc1', 'r', (-.10, 1, .05)), (1113, 180, 23, 13.0, 'zc4', 'r', (.05, .9, .42))) if q[1] < 400]:
            c = V3(u, v, Y); capb(p, (c[0], s * (Y - 2.6), c[2]), (n[0], s * n[1], n[2]), R_, f, a, s)
    capb(p, (-742, 0, -5.4), (0, 0, 1), 14.4, 'zc4', 'r'); return J('Caps', p)
def build_stock():                                                                            # reclaimed hickory stock: two rails, cheek roll, forend shoes, steel eyelets
    W_, X_, D, K, G = M['zwo'], M['zw2'], M['zdk'], M['amk'], M['zgr']; p = []
    U = lambda f=1., t=0.: [(15 * f, -52), (18.6 * f, -48), (19.4 * f, -30), (18.6 * f, -15 + t), (13 * f, -7.6 + t), (6 * f, -4.6 + t)]; o = oct_([(-560, U(1.04)), (-600, U(1.06)), (-690, U(1)), (-820, U(.98, -1)), (-951, U(.95, -2))], W_, 1.4); p.append(o); T = tree(o)
    L = lambda f=1., d=0.: [(13 * f, -90 + d), (17 * f, -86 + d), (18 * f, -72 + d * .5), (17 * f, -57)]; p.append(oct_([(-560, L(1.05)), (-740, L()), (-770, L(1, 0)), (-820, L(.98, 2)), (-951, L(.94, 5))], X_, 1.3)); TL = tree(p[-1]); p.append(oct_([(-560, [(13, -60), (13, -48)]), (-950, [(12, -60), (12, -48)])], K, .2))
    for q in ([(1010, 205), (1090, 184), (1186, 158)], [(1008, 196), (1060, 184), (1180, 151)], [(1012, 214), (1120, 186), (1187, 166)], [(1134, 168), (1160, 160), (1186, 150)], [(1130, 190), (1160, 180), (1188, 172)]): ln(p, T, [tuple(a) for a in spl_(q, 4)], X_, .5, .12, 5)
    for q in ([(1112, 245), (1150, 234), (1181, 226)], [(1110, 255), (1150, 243), (1180, 236)], [(1108, 236), (1180, 215)]): ln(p, TL, q, K, .4, .1, 6)
    for s in (1, -1): c = V3(1034, 192, 19.4); p.append(axl((c[0], s * 18.4, c[2]), (0, s, 0), [(0, 0), (0, 5), (1.6, 4.6), (2.6, 3.0), (3.0, 0)], M['ztg'], 18)); p.append(axl((c[0] - 9, s * 18.4, c[2]), (0, s, 0), [(0, 0), (0, 5), (1.6, 4.6), (2.6, 3.0), (3.0, 0)], M['ztg'], 18)); p.append(bevel(prof_([(c[0] + 1, c[2] - 4.4), (c[0] - 10, c[2] - 4.4), (c[0] - 10, c[2] + 4.4), (c[0] + 1, c[2] + 4.4)], s * 18, s * 20.8, M['ztg']), 1, 1, 24))
    return J('Stock', [k for k in p if k])
def build_butt():                                                                             # steel butt: capsule plate with rivets, twin sight-block ears, wooden toe with shoe
    A, B, D, K, G, X_ = M['zrs'], M['zrb'], M['zdk'], M['amk'], M['zgr'], M['zw2']; p = []; cp = lambda w, t, b, k=7: [(w * math.cos(math.pi * i / k), t - w + w * math.sin(math.pi * i / k)) for i in range(k + 1)] + [(-w, b + 6), (-w + 5, b), (w - 5, b), (w, b + 6)]
    p.append(bevel(xprism(cp(16.4, 31, -142), -984, -966, A), 1.6, 1, 24)); p.append(bevel(xprism(cp(13.6, 28.4, -139), -987, -982, M['zru']), 1, 1, 24)); [p.append(axl((-987, y, z), (-1, 0, 0), [(-1, 0), (-1, 1.7), (.6, 1.6), (1, .8), (1, 0)], M['ams'], 8)) for z in range(-126, 22, 11) for y in (-9.6, 9.6)]
    p.append(bevel(xprism([(-15.6, -136), (15.6, -136), (16.4, -128), (16.4, -84), (14, -62), (14, -6), (-14, -6), (-14, -62), (-16.4, -84), (-16.4, -128)], -974, -944, X_), 2.4, 2, 24)); sh = cut(bevel(xprism([(-10.6, -127), (13.4, -127), (13.4, -98), (-10.6, -98)], -945, -941.6, G), .8, 1, 24), *[xprism([(y + 1.6 * math.cos(t), -110.5 + 4 * math.sin(t)) for t in [i * .628 for i in range(10)]], -960, -930, K) for y in (-2.8, 6.6)]); p.append(sh); p += [bevel(prof_([(-944, -127), (-966, -127), (-966, -99), (-944, -99)], s * 15, s * 17.4, G), .8, 1, 24) for s in (1, -1)]
    b1 = bevel(tidy(prof_([(-924, -12), (-958, -12), (-972, -12), (-972, 20), (-950, 25), (-930, 25), (-924, 21)], -15.4, -1.8, B)), 1.8, 2, 24); b1 = cut(b1, xprism([(-11.6, 2), (-5.6, 2), (-4.6, 10), (-6.4, 14), (-6.4, 40), (-10.8, 40), (-10.8, 14), (-12.6, 10)], -930, -900, K)); p.append(bevel(b1, .4, 1, 30))
    b2 = bevel(tidy(prof_([(-928, -12), (-972, -12), (-972, 21), (-952, 25), (-934, 25), (-928, 21)], 1.4, 14.8, B)), 1.8, 2, 24); b2 = cut(b2, *[prof_([(-948, z), (-966, z), (-966, z + 7), (-948, z + 7)], 12, 30, K) for z in (0, 11.6)]); p.append(bevel(b2, .4, 1, 30)); p.append(bevel(tidy(prof_([(-930, -14), (-972, -14), (-972, 6), (-934, 6)], -3, 3, D)), .6, 1, 24))
    for s in (1, -1): p += [axl((x, s * 16, z), (0, s, 0), [(0, 0), (0, 1.8), (.9, 1.6), (.6, .8), (.6, 0)], M['ams'], 10) for x, z in ((-981, -52), (-981, -88), (-981, -124), (-981, -6))]
    p += rope(cr3([(-994, -6, -24), (-1000, 0, -30), (-998, 7, -36), (-1002, -2, -42), (-996, 3, -28), (-1002, 5, -34)], 4), 2.6, [M['zle'], M['zcw'], M['zle']], fz=3); p += band([(1120, 186, 20), (1160, 172, 19), (1200, 152, 17.4)], 19, 3, 2.6, 1.0, M['zle'], 1, 5) + band([(1120, 186, 20), (1160, 172, 19), (1200, 152, 17.4)], 19, 3, 2.6, 1.0, M['zle'], -1, 5); p += [tb([(-986, s * 17, -20), (-993, s * 12, -26), (-997, 0, -30)], 1.2, M['zle'], 6) for s in (1, -1)]
    return J('Butt', [k for k in p if k])
def build_grip():                                                                             # hickory grip: steel hinge cheeks, window-pane checkering, angled steel toe
    W_, X_, D, K, G = M['zwg'], M['zw2'], M['zdk'], M['amk'], M['zgr']; p = []
    PR = [(-655, -126), (-665, -152), (-681, -196), (-698, -248), (-704, -262), (-724, -270), (-754, -258), (-777, -243), (-779, -226), (-752, -186), (-734, -150), (-724, -140), (-722, -108), (-684, -100)]; o = bevel(tidy(prof_(PR, -14.6, 14.6, W_)), 4.2, 2, 24); p.append(o); T = tree(o)
    PN = [(1048, 374), (1062, 380), (1075, 455), (1075, 487), (1056, 514), (1046, 508), (1037, 404), (1040, 392)]; pn = [q2(u, v, 14.6) for u, v in PN]
    for s in (1, -1):
        f = bevel(yprism(tri(pn), min(s * 13.4, s * 17.2), max(s * 13.4, s * 17.2), M['zwo']), .8, 1, 24); C = []
        for i in range(5):
            for j in range(9):
                u_, v_ = 1031 + 8.4 * i + 2.7 * j, 378 + 15.2 * j + 3.4 * i; a = V3(u_, v_, 14.6); q = [(lambda c: (c[0], c[2]))(V3(u_ + 8.4 * e * .36 + 2.7 * f * .36, v_ + 3.4 * e * .36 + 15.2 * f * .36, 14.6)) for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                if all(inpoly(pn, *e) for e in [(a[0], a[2])] + q): C.append(yprism(tri(q), min(s * 14.4, s * 30), max(s * 14.4, s * 30), X_))
        p.append(cut(f, *C) if C else f); p.append(yprism(tri(pn), min(s * 13, s * 14.9), max(s * 13, s * 14.9), M['zdk']))
    for d in (0, 5, 10): ln(p, T, [tuple(e) for e in spl_([(1020 + d, 366), (1024 + d, 420), (1034 + d * .8, 480), (1044 + d * .5, 514)], 4)], X_, .45, .1, 5)
    CK = [(-676, -98), (-742, -84), (-737, -98), (-726, -116), (-718, -143), (-710, -150), (-690, -142), (-672, -146), (-666, -140), (-676, -116)]; p += [bevel(tidy(prof_(CK, s * 12, s * 17.0, G)), 1.2, 1, 24) for s in (1, -1)]; c = V3(1050, 339, 17)
    for s in (1, -1): p.append(axl((c[0], s * 16, c[2]), (0, s, 0), [(0, 0), (0, 9), (2, 8.4), (2.2, 6.6), (1.2, 6.2), (1.2, 0)], D, 28)); p.append(axl((c[0], s * 16.6, c[2]), (0, s, 0), [(0, 0), (0, 5.8), (1.6, 5.4), (2, 0)], G, 24))
    p.append(bevel(tidy(prof_([(-694, -246), (-700, -262), (-700, -275), (-706, -280), (-717, -282), (-722, -270), (-717, -258), (-716, -246)], -13, 13, G)), 1.6, 1, 24)); p.append(bevel(tidy(prof_([(-717, -262), (-730, -262), (-721, -276)], -11, 11, D)), .8, 1, 24)); p = [k for k in p if k]
    for o in p:                                                                               # handle narrows towards the toe, as the two front edges show
        W = o.matrix_world; I = W.inverted()
        for v in o.data.vertices: q = W @ v.co; z = q.z / (at3(0, 0, 1).z - at3(0, 0, 0).z); q.y *= 1 - .30 * min(1, max(0, (-138 - z) / 122)); v.co = I @ q
    return J('Grip', p)
def build_trigger(): return J('Trigger', [bevel(prof_([(-618, -106), (-630, -106), (-630, -116), (-625, -126), (-619, -132), (-615, -130), (-619, -120)], -3.6, 3.6, M['zbr']), 1.2, 2, 30)])
def build_emitter():                                                                             # floating teal hologram sight: rounded frame, brow bar, side ticks, dot
    global GLW, GLB_
    c = M['cya']; x = -514.0; O_ = rx(-15.2, 45, 15.2, 85.4, 5.4, 5); I_ = rx(-12.8, 47.6, 12.8, 82.8, 3.6, 5); GLW.append(cut(xprism(O_, x - .5, x + .5, c), xprism(I_, x - 3, x + 3, c)))
    I2 = rx(-12.2, 48.2, 12.2, 82.2, 3.2, 5); GLW.append(tb([(x, y, z) for y, z in I2 + I2[:1]], .16, c, 4)); GLW.append(tb([(x, 7.4 * math.sin(a), 79.2 + 2.6 * math.cos(a) - 2.0) for a in [-1 + .25 * i for i in range(9)]], .3, c, 4))
    for s in (1, -1): GLW.append(bevel(xprism([(s * 12.8, 60), (s * 11, 60), (s * 11, 61.4), (s * 12.8, 61.4)] if s > 0 else [(-12.8, 60), (-12.8, 61.4), (-11, 61.4), (-11, 60)], x - .4, x + .4, c), .05, 1, 24))
    GLB_.append(axl((x + .3, 0, 65), (-1, 0, 0), [(0, 0), (0, .62), (.5, .62), (.5, 0)], M['red'], 14)); GLB_.append(tb([(x, 5.2 * math.cos(a), 65 + 5.2 * math.sin(a)) for a in [2 * math.pi * i / 28 for i in range(29)]], .2, M['red'], 4)); GLB_ += [tb([(x, 5.2 * a, 65 + 5.2 * b), (x, 7.4 * a, 65 + 7.4 * b)], .2, M['red'], 4) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    p = [axl((-514, 0, 37), (0, 0, 1), [(0, 0), (0, 7.4), (2.2, 7), (3, 5.6), (2.4, 4.6), (2.4, 0)], M['zdk'], 24), bevel(prof_([(-503, 36), (-525, 36), (-525, 38.6), (-503, 38.6)], -9, 9, M['zgr']), .7, 1, 24)]; GLW.append(axl((-514, 0, 39.6), (0, 0, 1), [(0, 0), (0, 3.6), (.6, 3.4), (.6, 0)], c, 20)); return J('Emitter', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bsx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('zrs', '#9a9d99', '#878a86', {'metal': 0.88, 'rough': 0.3, 'wear': '#d2d0c8', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.5}), ('zgr', '#85867f', '#74756f', {'metal': 0.88, 'rough': 0.3, 'wear': '#c4c4bc', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.5}), ('zrb', '#523629', '#432b21', {'metal': 0.7, 'rough': 0.36, 'wear': '#a89a8c', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.5}), ('zdk', '#37302d', '#2b2523', {'metal': 0.75, 'rough': 0.34, 'wear': '#8a7c70', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.4}), ('zbn', '#3c3836', '#2f2b2a', {'metal': 0.8, 'rough': 0.32, 'wear': '#a89e94', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.5}), ('zsl', '#141316', '#0c0b0d', {'metal': 0.45, 'rough': 0.42, 'wear': '#5c5854', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.3}), ('zwg', '#5f3b26', '#4b2e1e', {'metal': 0, 'rough': 0.34, 'wear': '#b0784c', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.4}), ('zch', '#2c2a2b', '#211f20', {'metal': 0.7, 'rough': 0.36, 'wear': '#6a665f', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('zrp', '#ab8a5e', '#94744a', {'metal': 0, 'rough': 0.82, 'wear': '#dcbf8c', 'edge': 0, 'scratch': 0.1, 'dirt': 0.5}), ('zr2', '#876a42', '#705634', {'metal': 0, 'rough': 0.85, 'wear': '#c09a62', 'edge': 0, 'scratch': 0.1, 'dirt': 0.6}), ('zco', '#b06a4c', '#985a40', {'metal': 0.95, 'rough': 0.2, 'wear': '#f0b48c', 'edge': 0, 'scratch': 0.3, 'dirt': 0.25}), ('zcw', '#74432c', '#5f3624', {'metal': 0.85, 'rough': 0.28, 'wear': '#c88a62', 'edge': 0, 'scratch': 0.2, 'dirt': 0.3}), ('zle', '#75492f', '#5c3825', {'metal': 0.35, 'rough': 0.4, 'wear': '#a87250', 'edge': 0, 'scratch': 0.2, 'dirt': 0.4}), ('zbr', '#957a4c', '#7e6640', {'metal': 0.92, 'rough': 0.26, 'wear': '#e6cf8e', 'edge': 0.9, 'scratch': 0.3, 'dirt': 0.5}), ('zpl', '#b9a67a', '#a18e64', {'metal': 0.7, 'rough': 0.36, 'wear': '#e4d8b4', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('zwo', '#7a4c2e', '#643c24', {'metal': 0, 'rough': 0.34, 'wear': '#b0784c', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.4}), ('zw2', '#523220', '#412718', {'metal': 0, 'rough': 0.38, 'wear': '#8c5c3a', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('ztg', '#b4b4b0', '#a2a29e', {'metal': 0.96, 'rough': 0.2, 'wear': '#ecebe6', 'edge': 0.7, 'scratch': 0.7, 'dirt': 0.25}), ('zt2', '#8c8b86', '#7c7b76', {'metal': 0.9, 'rough': 0.28, 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3}), ('zmg', '#454b53', '#393e45', {'metal': 0.8, 'rough': 0.3, 'wear': '#8c949c', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.4}), ('zbl', '#3a2e2a', '#2e2421', {'metal': 0.65, 'rough': 0.36, 'wear': '#8a7264', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('zru', '#34363a', '#292b2e', {'metal': 0.05, 'rough': 0.62, 'wear': '#62656a', 'edge': 0, 'scratch': 0.3, 'dirt': 0.4}), ('zgl', '#6d6a66', '#5b5855', {'metal': 0.8, 'rough': 0.16, 'wear': '#b8b4ae', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.3}), ('zp1', '#b0483c', '#983c32', {'metal': 0.45, 'rough': 0.36, 'wear': '#c8b8a8', 'edge': 0.8, 'scratch': 0.8, 'dirt': 0.5}), ('zp2', '#d8b04c', '#c09a3e', {'metal': 0.45, 'rough': 0.36, 'wear': '#d8d0b8', 'edge': 0.8, 'scratch': 0.8, 'dirt': 0.5}), ('zp3', '#5d8492', '#4e7280', {'metal': 0.45, 'rough': 0.36, 'wear': '#b8c4c4', 'edge': 0.8, 'scratch': 0.8, 'dirt': 0.5}), ('zlb', '#d6bd90', '#c4a97c', {'metal': 0.2, 'rough': 0.5, 'wear': '#e8dcc0', 'edge': 0.6, 'scratch': 0.6, 'dirt': 0.6}), ('zin', '#1d1a17', '#161412', {'metal': 0.2, 'rough': 0.5, 'edge': 0, 'scratch': 0.4, 'dirt': 0}), ('zc1', '#ac2630', '#94202a', {'metal': 0.5, 'rough': 0.24, 'wear': '#d8a8a4', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.2}), ('zc5', '#7c1c26', '#68161f', {'metal': 0.75, 'rough': 0.26, 'wear': '#a4525a', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.3}), ('zc2', '#eab62c', '#d6a422', {'metal': 0.4, 'rough': 0.26, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.1}), ('zc3', '#1f50b0', '#1a449a', {'metal': 0.5, 'rough': 0.24, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.1}), ('zc4', '#dcd8d0', '#cac6be', {'metal': 0.45, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.2}), ('amk', '#0b0b0c', '#080809', {'metal': 0.3, 'rough': 0.5, 'wear': '#2a2a2a', 'edge': 0.2, 'scratch': 0.05}), ('ams', '#a8a49c', '#949088', {'metal': 0.92, 'rough': 0.24, 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.25}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102600 + i, **k)
    paints(); energy('red', '#ff8a3a', 1.0); GLB_.clear()
    energy('cya', '#22d8cc', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('bsx_frs_gls', '#2c4a58', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Muzzle', build_muzzle), ('Nose', build_nose), ('Body', build_body), ('Rope', build_rope), ('Tags', build_tags), ('Wires', build_wires), ('Receiver', build_receiver), ('Mag', build_mag), ('Coil', build_coil), ('Caps', build_caps), ('Emitter', build_emitter), ('Grip', build_grip), ('Trigger', build_trigger), ('Stock', build_stock), ('Butt', build_butt)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN), ('GlassTubes', GTB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('GRIP', -712, -196); print('TRIG', -620, -122); print('FORE', -300, -113); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'DA BLASTOO', {}, {k_: v_ for k_, v_ in {'Trigger': at3(-624, 0, -108), 'Mag': at3(-492, 0, -210)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
