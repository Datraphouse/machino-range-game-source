# BEARCAT BLOWER panther-head grenade launcher (game id bcb, build id bcx). Traced through its solved photo camera, on Legendary Grade/Bearcat Blower.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (amber grille, eyes, core, reticle), GlowAlt (sight studs, aim dot); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'bcx_vp.py'\""))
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
def paints():
    irid('amr', [(0, '#4c4284'), (.18, '#5a5c9c'), (.33, '#36a096'), (.50, '#189484'), (.66, '#12786c'), (.78, '#2c6c80'), (.90, '#7a66a6'), (1, '#8e74b0')]); irid('ams', [(0, '#1c3a4c'), (.4, '#0d4640'), (.7, '#125a52'), (.9, '#2f8078'), (1, '#3a807c')], nz=.05); irid('amd', [(0, '#4c4488'), (.3, '#6a7cb0'), (.5, '#7884ac'), (.68, '#8a74b4'), (.85, '#9a86bc'), (1, '#8078b0')], nz=.12)
    irid('amc', [(0, '#3a7a80'), (.35, '#4a9c94'), (.6, '#62b8aa'), (.8, '#88c8bc'), (1, '#8a90b8')], nz=.10); marble('apu', [(.30, '#3a1502'), (.48, '#7a3604'), (.62, '#a85408'), (.80, '#d07c14')], (50, 50, 50), 1.2, 2.5, 4); marble('amn', [(.34, '#161618'), (.50, '#26262a'), (.66, '#333338'), (.82, '#48484e')], (60, 60, 60), .8, 2.5, 5); weave('amn', 440, .62, 1.75)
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
def build_muzzle():                                                                          # gold blast ring, amber chevron grille, carbon collar
    G, B, K, C = M['amg'], M['amt'], M['amk'], M['amn']; p = []
    p.append(lx(0, 0, [(-13, 24.5), (-4, 24.5), (-3.4, 26.0), (-2.4, 26.0), (-1.8, 27.4), (-.8, 27.4), (0, 28.6), (0, 32.0), (-1.4, 33.8), (-3.6, 35.6), (-9.0, 37.1), (-10.6, 36.4), (-10.6, 30), (-13, 30), (-13, 24.5)], G, 72)); p.append(lx(0, 0, [(-3.8, 24.6), (-3.8, 25.3), (-4.6, 25.3), (-4.6, 24.6), (-3.8, 24.6)], B, 64)); p.append(lx(0, 0, [(-9, 0), (-9, 36), (-12, 37.6), (-16, 38.4), (-30, 38.4), (-36, 35), (-40, 30), (-40, 0)], C, 64)); p.append(lx(0, 0, [(-7.4, 0), (-7.4, 25.6), (-10, 25.6), (-10, 0)], M['apu'], 48))
    [p.append(lx(0, 0, [(a, 38.2), (a, 39.0), (a - 1.4, 39.0), (a - 1.4, 38.2), (a, 38.2)], K, 64)) for a in (-13.4, -29)]
    Z0 = [CAM.at_x(u, v, -5) for u, v in ((87, 414), (110, 418), (123, 435), (147, 441), (158, 425), (181, 430))]; zc = sum(z for _, z in Z0) / 6; cy = sum(y for y, _ in Z0) / 6; Z0 = [(y - cy, z - zc) for y, z in Z0]; Z0 = [(Z0[0][0] - 8, Z0[0][1] - .4)] + Z0 + [(Z0[-1][0] + 8, Z0[-1][1] - .6)]
    def clip(L, r):
        D = [(a[0] + (b[0] - a[0]) * t / 12, a[1] + (b[1] - a[1]) * t / 12) for a, b in zip(L, L[1:]) for t in range(12)]; D = [q for q in D if math.hypot(*q) < r]; return D
    for i in range(-6, 7):
        L = clip([(y, z + i * 5.1) for y, z in Z0], 24.6)
        if len(L) < 6: continue
        L = [L[0]] + [b for a, b, c in zip(L, L[1:], L[2:]) if abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) > 1e-3] + [L[-1]]; p.append(one([(-6.0, y, z - .4) for y, z in L], 1.25, B, 6)); GLW.append(one([(-4.9, y, z) for y, z in L], .62, M['cya'], 6))
    for y0 in (Z0[2][0], Z0[3][0], Z0[4][0], Z0[5][0]): h = math.sqrt(24.4 ** 2 - y0 ** 2); p.append(one([(-7, y0, -h), (-7, y0, h)], .9, B, 6))
    return J('Muzzle', p)
HF = '''C1 C2 N1|C0 C1 N1 N0|C2 C3 N2 N1|C3 C4 N3 N2|C4 C5 N27 N3|C5 C6 N30 N27|N2 N3 N1|N3 N4 N1|N0 N1 N5|N1 N4 N6 N5|N4 N7 N6|N4 N10 N8 N7|N3 N15 N9 N4|N3 N27 N15|N4 N9 N10|N10 N26 N8|N10 N11 N26|N10 N12 N11|N9 N13 N12 N10|N27 N30 N15|N15 N30 N16|N30 N24 N17 N16|C6 C7 N24 N30|C7 N25 N24|N24 N25 N17|C7 C8 N19 N25|N25 N19 N18 N17|N17 N18 N14|N14 N18 N20|N14 N20 N12 N13|N11 N12 N20|N11 N20 N22 N21|N20 N28 N23 N22|N18 N19 N28|N18 N28 N20'''
def build_head():                                                                            # panther mask: faceted iridescent shell, slit eyes, gold lip, pierced ears, fangs
    T_, P_, K, G, B = M['amr'], M['amd'], M['amk'], M['aml'], M['amg']; p = []; p.append(skin(HV, [f.split() for f in HF.split('|')], T_, (-25, 25), 3.2, .8)); q = lambda *k: Vector(V3(*k))
    pt = lambda L, m, r=.5, n=0, dy=.3: [p.append(one([(c.x, s * (c.y + dy), c.z) for c in [q(*k) for k in L]], r, m, 6)) for s in (1, -1)]
    H = lambda *n: [HV[k] for k in n]; pt(H('N0', 'N5', 'N6', 'N7', 'N8', 'N26', 'N11'), G, .8); pt(H('N9', 'N10', 'N11'), K, .75, 0, .5); pt(H('N11', 'N12', 'N20'), K, .75, 0, .5); pt(H('N10', 'N12'), G, .4, 0, .4); pt(H('N11', 'N21', 'N22'), G, .55, 0, .4); pt([(280, 334, 43.4), (318, 352, 46), (340, 380, 46.4)], G, .45, 0, .3); pt(H('N15', 'N9'), K, .7, 0, .4)
    # eye: dark socket, glowing slit, bright lower tray
    for s in (1, -1):
        p.append(mesh_('sock', [(c.x, s * (c.y - 2.6), c.z) for c in [q(*HV[k]) for k in ('N9', 'N13', 'N14', 'N17', 'N16', 'N15')]] + [(c.x, s * (c.y - 6), c.z) for c in [q(*HV[k]) for k in ('N9', 'N13', 'N14', 'N17', 'N16', 'N15')]], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6)], K))
        E_ = [(205, 289, 26), (222, 281, 28), (245, 275, 31), (264, 273, 33.4), (263, 284, 34), (255, 295, 34), (246, 301, 34), (205, 299.6, 29)]; E2 = [(206, 306, 31), (252, 308, 36), (247, 313, 36.6), (232, 316, 35.6), (211, 313, 33)]
        for L_ in (E_, E2): C = [q(*k) for k in L_]; n = len(C); GLW.append(mesh_('eye', [(c.x, s * (c.y + .9), c.z) for c in C] + [(c.x, s * (c.y - 2.5), c.z) for c in C], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], M['cya'], 0, 1))
    pt([(184, 304, 24), (206, 303.4, 31), (250, 304.6, 37)], K, .8, 0, .2); pt([(203, 287, 26), (222, 278.6, 28.6), (264, 271, 33.8)], K, .7, 0, .4); pt([(252, 313, 37), (263, 296, 36.6), (272, 277, 36.4)], P_, 1.5, 0, .3)
    # brow plate proud of the skull, side facets
    for s in (1, -1):
        for L_, m, d in (([(162, 283, 11.5), (180, 264, 14.5), (212, 249, 19), (250, 240, 24), (318, 241, 29), (326, 262, 38.6), (268, 256.6, 34), (232, 261, 30), (205, 270, 26), (182, 277, 20)], P_, 1.6), ([(272, 276, 37), (318, 269, 41), (316, 300, 44), (284, 300, 41), (268, 300, 38.6)], P_, 1.4), ([(284, 337, 44), (316, 308, 45.4), (342, 380, 47), (330, 396, 47.4), (305, 395, 47.6), (274, 360, 45)], T_, 1.4)):
            C = [q(*k) for k in L_]; n = len(C); p.append(mesh_('pl', [(c.x, s * (c.y + d), c.z + (d * .8 if m is P_ and L_[0][0] == 162 else 0)) for c in C] + [(c.x, s * (c.y - 2.5), c.z - (2 if L_[0][0] == 162 else 0)) for c in C], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], m, .6, 1))
    # ears
    for s in (1, -1):
        O_ = [(322, 284, 40), (352, 268, 43), (415, 250, 45), (411, 274, 46), (397, 302, 46.4), (381, 319, 46.4), (352, 323, 46), (330, 304, 44)]; I_ = [(350, 298, 45.6), (378, 282, 46), (408, 260, 46), (400, 282, 46.6), (382, 311, 46.8), (356, 313, 46.6)]
        C = [q(*k) for k in O_]; n = len(C); p.append(mesh_('ear', [(c.x, s * c.y, c.z) for c in C] + [(c.x - 5, s * (c.y - 9), c.z) for c in C], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], T_, .8, 1))
        C = [q(*k) for k in I_]; n = len(C); cc = sum(C, Vector((0, 0, 0))) / n; p.append(mesh_('earin', [(c.x, s * (c.y + 1.0), c.z) for c in C] + [(cc.x + (c.x - cc.x) * .7, s * (c.y - 1), cc.z + (c.z - cc.z) * .7) for c in C], [tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], M['amb'], 0, 1)); p.append(one([(c.x, s * (c.y + 1.2), c.z) for c in C + C[:1]], 1.5, B, 8)); p.append(mesh_('earh', [(c.x, s * (c.y + 1.4), c.z) for c in [q(*k) for k in ((347, 303, 46), (374, 312, 46.6), (376, 316, 46.6), (353, 312, 46))]] + [(c.x, s * (c.y - 1), c.z) for c in [q(*k) for k in ((347, 303, 46), (374, 312, 46.6), (376, 316, 46.6), (353, 312, 46))]], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], K))
        c = q(82, 336, 9.6); p.append(axl((c.x - 1.6, s * (c.y - .6), c.z), (.8, s * .55, .1), [(-3, 0), (-3, 4.4), (.6, 4.6), (1.0, 3.6), (-.6, 3.0), (-.7, 0)], K, 18))
    pt([(74, 338, 7), (78, 328, 9), (90, 322, 11), (104, 328, 13.4)], G, .5, 0, .8); pt([(120, 298, 12), (128, 296, 13), (142, 298, 14.5)], K, 1.0, 0, .2); pt([(66, 312, 5), (92, 312, 9.6), (103, 330, 12)], P_, .6, 0, .4)
    # teeth
    tooth(p, q(172, 366, 22), q(178, 440, 22.6), 5.2); tooth(p, q(94, 368, 9), q(103, 409, 9), 2.7)
    for i in range(5): y = 1.5 + i * 2.6; tooth(p, (28 - i * .8, y, 30.6), (28.4 - i * .8, y, 22.6 - .5 * (i % 2)), 1.6)
    return J('Head', p)
JV = dict(a0=(73, 562, 0), a1=(70, 598, 0), a2=(93, 643, 0), b0=(90, 563, 6), b1=(112, 644, 5), b2=(96, 588, 8), c0=(122, 568, 13), c1=(152, 565, 18), c2=(186, 548, 25), c3=(212, 540, 29), d1=(150, 636, 11), d2=(172, 629, 16), d3=(207, 642, 21), d4=(238, 612, 27), e1=(130, 602, 14), e2=(182, 592, 24), g1=('m', 10, 0, -59), g2=('m', 4, 0, -60), g3=('m', -4, 0, -62), g4=('m', -16, 0, -62), h0=(228, 575, 30))
JF = 'a0 a1 b2 b0|a1 a2 b1 b2|b0 b2 c0|b2 b1 e1 c0|e1 b1 d1|c0 e1 c1|c1 e1 e2 c2|e1 d1 d2 e2|c2 e2 h0 c3|e2 d2 d3|e2 d3 d4 h0|a2 b1 d1 g1|g1 d1 d2 g2|g2 d2 d3 g3|g3 d3 d4 g4'
def band_(p, C, yf, lanes):                                                                   # grooved strip swept along a photo line, own lane heights and metals
    C = [tuple(q) for q in spl_(C, 5)]; n = len(C); N2 = []
    for i in range(n): a, b = C[max(0, i - 1)], C[min(n - 1, i + 1)]; l = math.dist(a, b) or 1; N2.append((-(b[1] - a[1]) / l, (b[0] - a[0]) / l))
    for d0, d1, h, m in lanes:
        for s in (1, -1):
            V, F = [], []
            for (u, v), (nx, ny) in zip(C, N2):
                y = yf(v)
                for d, o in ((d0, h), (d1, h), (d1, -3.4), (d0, -3.4)): c = V3(u + d * nx, v + d * ny, y + o); V.append((c[0], s * c[1], c[2]))
            for i in range(n - 1): F += [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for j in range(4)]
            F += [(0, 1, 2, 3), tuple((n - 1) * 4 + j for j in range(4))]; p.append(mesh_('bd', V, F, m, .35 if d1 - d0 > 2 else 0))
YB = lambda v: 43.5 if v < 470 else max(31.5, 43.5 - (v - 470) * .115)
def build_jaw():                                                                             # lower jaw, hinge bands, carbon throat cowl with flowing ridges
    T_, P_, K, G, B, C = M['amr'], M['amd'], M['amk'], M['aml'], M['amg'], M['amn']; p = []; p.append(skin(JV, [f.split() for f in JF.split('|')], T_, (0, -44), 3.0, .8)); q = lambda *k: Vector(V3(*k)); TJ = tree(p[0])
    pt = lambda L, m, r=.5, dy=.3: [p.append(one([(c.x, s * (c.y + dy), c.z) for c in [q(*k) for k in L]], r, m, 6)) for s in (1, -1)]; pt([JV[k] for k in ('a0', 'b0', 'c0', 'c1', 'c2', 'c3')], G, .7)
    p.append(mesh_('gum', [(20, 4, -30), (20, -4, -30), (8, -15, -31), (-20, -29, -28), (-20, 29, -28), (8, 15, -31)] + [(20, 4, -40), (20, -4, -40), (8, -13, -44), (-20, -26, -44), (-20, 26, -44), (8, 13, -44)], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6)], K))
    tooth(p, q(156, 566, 15), q(154, 513, 14.4), 4.8); tooth(p, q(108, 566, 7.4), q(110, 535, 6.6), 2.8)
    for i in range(3): y = 1.0 + i * 1.9; tooth(p, (21 - i * .5, y, -33), (21.6 - i * .5, y, -26), 1.2)
    ST = [(2, [(11, -58), (22, -51), (29, -41), (31, -30)]), (-14, [(11, -62), (26, -54), (34, -41), (36, -27)]), (-40, [(10, -66), (28, -59), (38.4, -42), (37, -23)]), (-80, [(10, -72), (26, -65), (37, -46), (36, -23)]), (-110, [(10, -72), (24, -65), (35, -44), (35, -24)]), (-130, [(9, -66), (20, -60), (31, -42), (33, -26)]), (-141, [(8, -54), (16, -50), (26, -39), (28, -28)])]
    p.append(ploft(ST, C, .9)); TC = tree(p[-1])
    for L_ in ([(236, 590), (270, 572), (310, 566), (345, 572), (380, 572), (412, 550)], [(240, 597), (290, 582), (340, 582), (385, 578)], [(232, 575), (262, 545), (305, 530), (340, 525)], [(236, 580), (280, 556), (320, 548), (352, 556)], [(360, 482), (362, 510), (372, 548), (366, 566)], [(316, 566), (330, 556), (346, 558), (340, 572), (358, 582)]): ln(p, TC, [tuple(k) for k in spl_(L_, 5)], M['amb'], 1.5, 1.0, 7)
    MD = [(260, 383), (288, 410), (318, 420), (348, 415), (366, 421), (370, 440), (358, 463), (316, 481), (268, 507), (237, 536), (221, 570)]
    band_(p, MD, YB, [(-11, -6, 1.8, B), (-6, -5, .2, K), (-5, -1.7, 1.0, P_), (-1.7, 1.7, .5, B), (1.7, 5, 1.0, P_), (5, 6, .2, K), (6, 11, 1.8, B)])
    p += pq([(278, 420), (305, 431), (350, 426), (362, 438), (352, 453), (318, 466), (280, 486), (276, 455)], 34, 41.6, P_, b=.7); TI = tree(p[-2]); [ln(p, TI, [(u, 434), (u - 2, v)], K, .7) for u, v in ((290, 474), (297, 470), (304, 466), (312, 462))]; ln(p, TI, [(320, 440), (352, 436), (350, 448), (322, 456)], M['amr'], 1.6, .4)
    [p.append(dsc(219, 576, 31, 5.6, 3.6, s, B, 24)) or p.append(dsc(219, 576, 34.4, 1.7, .8, s, K, 12)) for s in (1, -1)]
    curl(p, (169, 613), 11, 19.6, T_, 1.5, 1.4, -1.2, 1); curl(p, (202, 611), 19, 26, T_, 2.0, 1.5, 2.2, 1); curl(p, (231, 616), 13, 29, T_, 1.9, 1.3, 1.0, -1); curl(p, (189, 556), 8, 27, T_, 1.2, 1.3, -.4, 1)
    for s in (1, -1): p.append(one([(c.x, s * c.y, c.z) for c in [q(u, v, y) for u, v, y in ((180, 622, 20), (187, 604, 24), (200, 592, 27), (222, 588, 31), (240, 592, 33), (270, 586, 36))]], 1.6, T_, 7))
    ln(p, TJ, [(84, 584), (82, 604), (88, 622)], M['amw'], .22); [ln(p, TJ, L_, M['amw'], .22) for L_ in ([(100, 582), (106, 596), (104, 612), (98, 622)], [(100, 600), (112, 594)], [(102, 612), (111, 606)])]; return J('Jaw', [k for k in p if k])
SL = [([(642, 279.5), (680, 288), (720, 304), (760, 326), (798, 346)], 4.6), ([(686, 272.5), (720, 282), (760, 300), (800, 326), (826, 338)], 4.8), ([(720, 263.6), (750, 270), (790, 289), (825, 312), (853, 329.5)], 5.0), ([(748, 256.6), (790, 270), (830, 292), (877, 318)], 5.0), ([(784, 250), (820, 262), (860, 283), (890, 304)], 5.0), ([(820, 245), (850, 256.6), (880, 273), (897, 286)], 5.0), ([(845, 239), (870, 248), (896, 263)], 4.6), ([(870, 232.6), (889, 243)], 3.8), ([(693, 314), (725, 331), (755, 349), (766, 354)], 4.6), ([(693, 342), (720, 354), (738, 363)], 4.6), ([(682, 366), (693, 370), (703, 374)], 3.4)]
def build_body():                                                                            # main tube: iridescent shell with slanted slots, gold bands, seams, printed crest
    T_, K, B, G, W_ = M['amr'], M['amk'], M['amg'], M['aml'], M['amw']; p = []; o = lx(0, 0, [(-30, 28.6), (-30, 31.5), (-552, 31.5), (-552, 28.6), (-30, 28.6)], T_, 72); C_ = []
    for L_, w in SL: C_ += swp(L_, w, -7, 9, K)
    C_ += swp([(657, 386.5), (670, 383)], 2.6, -7, 9, K)
    for c in C_: o = cut(o, c)
    p.append(o); smooth_ang(o); T = tree(o); xa, xb = wp(509, 390).x, wp(531, 385).x; p.append(lx(0, 0, [(xa, 31), (xa, 32.4), (xa - 1, 33), (xb + 1, 33), (xb, 32.4), (xb, 31), (xa, 31)], B, 72))
    p.append(lx(0, 0, [(-548, 30), (-548, 32.2), (-549.6, 33.0), (-556, 33.0), (-556.8, 32.4), (-558, 32.4), (-558.8, 33.4), (-572, 33.4), (-572.8, 32.6), (-574, 32.6), (-574.8, 33.2), (-581, 33.2), (-583, 31.6), (-583, 0), (-560, 0), (-560, 30), (-548, 30)], B, 72)); [p.append(lx(0, 0, [(a, 33), (a, 33.8), (a - .8, 33.8), (a - .8, 33), (a, 33)], G, 72)) for a in (-557, -573)]
    for L_ in ([(625, 278), (650, 289), (676, 300), (687, 314), (688, 334), (681, 356), (664, 376), (632, 398)], [(784, 255), (791, 270), (795, 290), (789, 310), (775, 330), (756, 346)]): ln(p, T, [tuple(k) for k in spl_(L_, 6)], K, .55, .1, 6)
    # own crest: winged cat mask
    E_ = [[(580, 333), (596, 340), (608, 350), (606, 362), (590, 353), (580, 333)], [(584, 347), (596, 356), (606, 365), (603, 371), (590, 362), (584, 347)], [(588, 361), (603, 373), (600, 377), (588, 361)]]
    fl2 = lambda L_: [(1229 - u - (v - 350) * .1, v - (614.5 - u) * .30) for u, v in L_]
    for L_ in E_ + [fl2(k) for k in E_] + [[(607, 334), (606, 321), (613, 329), (619, 328), (626, 318), (627, 332), (622, 346), (616, 353), (610, 347), (607, 334)], [(610, 356), (616, 360), (622, 354), (618, 374), (613, 386), (610, 356)]]:
        for s in (1, -1):
            Q = [wp(u, v, 31.62) for u, v in L_[:-1]]; Q = [Vector((c.x, math.sqrt(31.62 ** 2 - c.z ** 2), c.z)) for c in Q]; n = len(Q); p.append(mesh_('cr', [(c.x, s * c.y * 1.004, c.z * 1.004) for c in Q] + [(c.x, s * c.y * .985, c.z * .985) for c in Q], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], W_))
    return J('Body', [k for k in p if k])
def build_core():                                                                            # solar core: amber drum wrapped in a bright honeycomb, seen through the slots
    H, A = M['amj'], M['apu']; p = [lx(0, 0, [(-262, 0), (-262, 26.4), (-556, 26.4), (-556, 0)], A, 60)]; Q = []
    for L_, w in SL: Q += [Vector((c.x, math.sqrt(max(4, 31.5 ** 2 - c.z ** 2)), c.z)) for c in [wp(u, v) for u, v in spl_(L_, 8)]]
    Q = [(c.x, math.atan2(c.z, c.y) * 28) for c in Q]; r, st = 2.2, 4.05; j = 0; y = -30; V, F, V2, F2 = [], [], [], []
    def strip(V, F, a, b, w, R0, R1):
        dx, dt = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dt); nx, nt = -dt / l * w, dx / l * w; k = len(V)
        for (x, t), R in ((a, R0), (b, R0), (a, R1), (b, R1)):
            for e in (1, -1): V.append((x + e * nx, R * math.cos((t + e * nt) / 28), R * math.sin((t + e * nt) / 28)))
        F += [(k + 4, k + 6, k + 7, k + 5), (k, k + 2, k + 6, k + 4), (k + 1, k + 5, k + 7, k + 3)]
    while y < 32:
        x = -262 - (j % 2) * st / 2
        while x > -556:
            if any((x - a) ** 2 + (y - b) ** 2 < 17 for a, b in Q):
                P = [(x + r * math.cos(i * math.pi / 3 + math.pi / 6), y + r * math.sin(i * math.pi / 3 + math.pi / 6)) for i in range(7)]
                for a, b in zip(P[:3], P[1:4]): strip(V, F, a, b, .34, 26.2, 27.9)
                if (int(-x) + j) % 3: strip(V2, F2, P[4], P[5], .3, 26.4, 28.1)
                else: strip(V, F, P[4], P[5], .3, 26.2, 27.9)
            x -= st
        y += st * .87; j += 1
    for s in (1, -1): p.append(mesh_('hx', [(a, s * b, c) for a, b, c in V], F, H)); GLW.append(mesh_('hx2', [(a, s * b, c) for a, b, c in V2], F2, M['cya']))
    return J('Core', p)
def build_wings():                                                                           # layered metal feathers folded back from the cheeks, two rows, bright edges
    T_, P_, G = M['amr'], M['amd'], M['aml']; p = []
    BK = [([(480, 303), (520, 300), (555, 284), (586, 259)], 8), ([(470, 325), (510, 322), (542, 313), (567, 300)], 7.6), ([(465, 338), (500, 343), (530, 343), (545, 339)], 8), ([(455, 352), (485, 363), (505, 366), (522, 365)], 8), ([(440, 362), (465, 377), (485, 385), (497, 384)], 7.4), ([(420, 378), (440, 393), (460, 403), (476, 402)], 7.4), ([(403, 390), (420, 407), (437, 418), (454, 418)], 7.6), ([(382, 402), (396, 422), (410, 433), (422, 436)], 7.4)]
    FR = [([(396, 285), (450, 292), (500, 285), (530, 267), (547, 250)], 10.4), ([(392, 304), (440, 315), (480, 314), (513, 306)], 8.8), ([(380, 316), (430, 331), (465, 336), (487, 334)], 8.2), ([(368, 328), (410, 342), (445, 351), (472, 354)], 8.0), ([(360, 343), (395, 356), (425, 368), (449, 372)], 8.0), ([(357, 359), (385, 374), (410, 386), (429, 387)], 7.6), ([(357, 376), (380, 392), (395, 404), (407, 408)], 7.0)]
    for i, (C, w) in enumerate(BK): feather(p, C, w, 33.0 + .25 * (i % 2), P_ if i in (1, 3, 6) else T_, G)
    for i, (C, w) in enumerate(FR): feather(p, C, w, 35.4 + .5 * (i % 2), T_ if i % 2 else M['amc'], G)
    p.append(lx(0, 0, [(-40, 20), (-40, 36), (-70, 36.4), (-96, 33), (-96, 20), (-40, 20)], M['amb'], 48)); return J('Wings', [k for k in p if k])
def seg_(x0, x1, H, m, b=.9): return bevel(tidy(ploft([(x0, H), (x1, H)], m, 0)), b, 1, 24)
BH = [(8, -50.8), (17, -49.2), (25, -42.4), (29.6, -33.4), (30.4, -25), (27, -21)]
def ribs(p, x0, x1, m, H=BH, n=9, r=.95):                                                     # long carbon ribs following the trough section
    D = [0]; [D.append(D[-1] + math.dist(a, b)) for a, b in zip(H, H[1:])]
    for i in range(n):
        d = D[-2] * (i + .5) / n + .6; j = next(k for k in range(len(H) - 1) if D[k + 1] >= d); t = (d - D[j]) / (D[j + 1] - D[j]); y, z = H[j][0] + (H[j + 1][0] - H[j][0]) * t, H[j][1] + (H[j + 1][1] - H[j][1]) * t
        for s in (1, -1): p.append(one([(x0, s * y, z), (x1, s * y, z)], r, m, 6))
def build_bar():                                                                             # ribbed carbon keel: front run under the wings, rear run over the guard
    C, K, W_, T_ = M['amn'], M['amk'], M['amw'], M['amr']; p = []
    p.append(seg_(-86, -251, BH, C)); ribs(p, -87, -250, M['amb']); p.append(seg_(-335, -560, BH, C)); ribs(p, -336, -559, M['amb']); T = tree(p[-20] if False else p[0])
    p += [txs('CLAW MATRIX G/L', V3(738, 377, 29.6)[0:0] or (742, 376), (829, 352), 31.0, s, W_, 6.2, 1) for s in (1, -1)]; p.append(seg_(-556, -566, [(8, -50), (17, -48), (24, -41), (28, -33), (28, -26), (24, -21)], T_)); return J('Bar', [k for k in p if k])
def build_drum():                                                                            # quick-swap power keel: the keel section ahead of the seam, two gold rounds nested on top
    C, K, G, B = M['amn'], M['amk'], M['amt'], M['amg']; p = []; H = [(8, -50.8), (17, -49.2), (25, -42.4), (29.6, -33.4), (30.4, -25), (28.6, -24.4), (26, -32), (20, -39), (12, -43), (4, -44.4)]
    p.append(seg_(-252.4, -333.6, H, C, .5)); ribs(p, -253, -333, M['amb']); [p.append(seg_(a, a - 2.4, [(h[0] * 1.02, h[1] - .5) for h in BH[:5]] + [(24, -33), (6, -45)], K, .4)) for a in (-252.2, -331.6)]
    for x in (-257, -295): p.append(lx(0, -37.6, [(x, 0), (x - 1, 3), (x - 6, 5.4), (x - 12, 6.2), (x - 14, 6.2), (x - 14, 5.6), (x - 15, 5.6), (x - 15, 6.2), (x - 33, 6.2), (x - 33, 6.8), (x - 35, 6.8), (x - 35, 0)], G, 28)); p.append(lx(0, -37.6, [(x - 14, 6.4), (x - 17, 6.4), (x - 17, 5), (x - 14, 5), (x - 14, 6.4)], K, 24))
    return J('Drum', p)
def build_rail():                                                                            # flat top spine with chamfered walls, front mount block, printed lattice and title
    T_, P_, K, G, W_, C = M['ams'], M['amd'], M['amk'], M['aml'], M['amw'], M['amr']; p = []
    p.append(xprism([(18, 27.0), (19.6, 28.6), (19.6, 39.4), (17.6, 41.8), (13, 42.6), (-13, 42.6), (-17.6, 41.8), (-19.6, 39.4), (-19.6, 28.6), (-18, 27.0)], -246, -566, T_)); p[-1] = bevel(tidy(p[-1]), .6, 1, 24); T = tree(p[0]); p.append(xprism([(12, 42), (12, 43.6), (-12, 43.6), (-12, 42)], -262, -560, C)); p[-1] = bevel(tidy(p[-1]), .6, 1, 24)
    p += both(lambda s: bevel(prof_([(-247, 40.4), (-566, 40.4), (-566, 39.6), (-247, 39.6)], s * 18, s * 20.2, C), .2, 1, 24))
    p += [txs('BEARCAT-[PUMA 7]', (657, 257.5), (778, 235.5), 19.6, s, W_, 7.4, 1) for s in (1, -1)]
    for i in range(4):
        u = 586 + i * 15.6; v = 266 - i * 2.9; ln(p, T, [(u, v), (u + 5, v - 8), (u + 12, v - 9), (u + 17, v - 2), (u + 12, v + 6), (u + 5, v + 7), (u, v)], W_, .55); ln(p, T, [(u + 3, v - 10), (u + 14, v + 7)], W_, .45); ln(p, T, [(u + 14, v - 11), (u + 3, v + 9)], W_, .45)
    ln(p, T, [(640, 252), (649, 250)], W_, .6); ln(p, T, [(640, 264), (650, 262)], W_, .6)
    # mount block under the ladder sight and the wedge behind it
    p += ps([(536, 236), (546, 231), (560, 231), (570, 237), (584, 258), (572, 268), (548, 272), (532, 262)], 14, 27.4, C, 1.4); p.append(pb([(560, 212), (570, 206), (584, 213), (611, 232), (612, 242), (560, 250)], 16, T_, 1.6)); p.append(bevel(prof_([(-196, 34), (-196, 52), (-216, 54), (-240, 44), (-250, 34)], -18, 18, C), 1.4, 1, 24)); return J('Rail', [k for k in p if k])
def roll_(p, P, hw, m, m2, k=9):                                                             # ribbed carbon scroll pad: profile sliced across the gun so the top shows its grooves
    w = 2 * hw / k
    for i in range(k): y0 = -hw + i * w; p.append(bevel(tidy(prof_([q2(u, v, hw) for u, v in P], y0 + .25, y0 + w - .25, m)), .5, 1, 24))
    q = [q2(u, v, hw) for u, v in P]; cx, cz = sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q); p.append(prof_([(cx + (a - cx) * .95, cz + (b - cz) * .93) for a, b in q], -hw + .5, hw - .5, m2))
def build_rolls():                                                                           # three scroll pads, knurled cross pin, gold flame finial
    C, K, G, B, S1, P_ = M['amn'], M['amk'], M['amt'], M['amg'], M['ams'], M['amd']; p = []
    R0 = [(366, 254), (372, 239), (386, 228), (400, 228), (410, 238), (413, 254)]; R1 = [(692, 238), (697, 226), (708, 214), (722, 208), (738, 208), (750, 214), (757, 221), (774, 219), (776, 224), (740, 232)]; R2 = [(838, 226), (841, 208), (852, 194), (868, 183), (886, 181), (901, 189), (909, 203), (910, 222), (902, 231), (892, 229), (886, 222), (870, 226), (852, 231)]
    for P, hw in ((R0, 17), (R1, 14), (R2, 14)): roll_(p, P, hw, C, K)
    for L_, r in (([(845, 224), (858, 222), (872, 213), (882, 198), (893, 193), (902, 200), (904, 215), (898, 222), (892, 215), (893, 207)], .7), ([(842, 214), (852, 200), (870, 189), (888, 187)], .6), ([(848, 212), (856, 208), (860, 213), (854, 218)], .8), ([(703, 230), (712, 218), (727, 213), (742, 217), (748, 226)], .7), ([(716, 229), (724, 221), (735, 222), (738, 230)], .6), ([(374, 246), (385, 235), (400, 234)], .6)):
        Y = 17.2 if L_[0][0] < 420 else 14.2; [p.append(one([(c[0], s * Y, c[2]) for c in [V3(u, v, Y) for u, v in spl_(L_, 4)]], r, M['amb'], 6)) for s in (1, -1)]
    x, z = -486, 43.4; p.append(axl((x, -17, z), (0, 1, 0), [(0, 0), (0, 3.6), (34, 3.6), (34, 0)], G, 24)); [p.append(axl((x, -16 + i * 2.0, z), (0, 1, 0), [(0, 3.4), (.3, 4.2), (1.2, 4.2), (1.5, 3.4), (0, 3.4)], G, 20)) for i in range(16)]
    for s in (1, -1): p.append(axl((x, s * 16.6, z), (0, s, 0), [(0, 0), (0, 4.6), (1, 5.2), (4, 5.2), (5, 4.4), (5, 0)], M['amc'], 10)); p.append(bevel(prof_([(x + 5, 36), (x + 5, 43), (x - 5, 43), (x - 7, 33), (x - 2, 31)], s * 17, s * 21.6, M['amc']), .8, 1, 24)); p.append(bevel(prof_([(-566, 28), (-566, 38), (-574, 38), (-577, 28)], s * 13, s * 21, M['amc']), .8, 1, 24))
    p += ps([(908, 192), (912, 186), (918, 182), (916, 190), (926, 195), (937, 190), (946, 180), (949, 189), (946, 203), (936, 219), (922, 229), (908, 228)], 4, 11, B, 1.4); p.append(pb([(908, 210), (926, 206), (940, 206), (930, 222), (918, 232), (905, 230)], 5, B, 1.4)); TF = tree(p[-3]); [ln(p, TF, [tuple(k) for k in spl_(L_, 4)], M['aml'], 1.0, .7) for L_ in ([(912, 206), (926, 204), (938, 197), (946, 186)], [(912, 214), (926, 212), (938, 205)], [(912, 221), (924, 219)])]; return J('Rolls', [k for k in p if k])
def build_hood():                                                                            # gold saddle fairing between the mask and the ladder sight, carbon cheeks
    B, G, C, K = M['amg'], M['amt'], M['amn'], M['amk']; p = []
    XT = [(V3(u, v, 0)[0], V3(u, v, 0)[2]) for u, v in ((400, 236), (420, 222), (445, 210), (475, 201), (505, 200), (532, 208))]; XT[0] = (-116, 46)
    arch = lambda w, zb, zt: [(w, zb), (w, zb + (zt - zb) * .62), (w * .95, zb + (zt - zb) * .84), (w * .74, zb + (zt - zb) * .97), (w * .4, zt), (0, zt)]
    p.append(ploft([(x, arch(19.4 + 1.4 * min(1, i / 2), 34, z)) for i, (x, z) in enumerate(XT)], B, 1.0)); O_ = [(414, 266), (440, 249), (470, 232), (500, 221), (522, 219), (536, 228), (538, 246), (505, 262), (460, 272), (418, 276)]; p += ps(O_, 17, 21.4, C, .6); T = tree(p[-2])
    for s in (1, -1):
        for L_, r, m, Y in (([(413, 268), (440, 250), (470, 233), (500, 221.6), (522, 219), (537, 228)], 1.7, B, 21), ([(411, 256), (440, 239), (470, 222), (500, 211), (524, 210), (538, 220)], 1.2, B, 18.4), ([(418, 246), (445, 230), (475, 214), (505, 206), (530, 208)], .5, M['aml'], 15.6)): p.append(one([(c[0], s * Y, c[2]) for c in [V3(u, v, Y) for u, v in spl_(L_, 4)]], r, m, 8))
    return J('Hood', [k for k in p if k])
def build_sight():                                                                           # folding ladder sight: tapered see-through frame, side tabs, jewelled hinge, projected grid
    B, P_, K, G, GR = M['amp'], M['amd'], M['amk'], M['amt'], M['cya']; p = []; xf = V3(538, 150, 21.6)[0]; x0 = xf; xb = V3(560, 190, 22.4)[0]; xt = V3(545, 45, 20)[0]; zt = V3(550, 13, 22)[2]; zb = 60.0; za = zt - 13
    for s in (1, -1):
        sec = [(zb, x0, xb, 15.4, 22.4), (za, x0 - .4, xt, 15.0, 19.6), (za + 7, x0 - .4, xt, 14.8, 20.4), (zt, x0 - .4, xt - 1.4, 13.6, 22.6)]; V = [q for z, a, b, y0, y1 in sec for q in ((a, s * y0, z), (a, s * y1, z), (b, s * y1, z), (b, s * y0, z))]
        F = [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(3) for j in range(4)] + [(0, 1, 2, 3), (12, 13, 14, 15)]; p.append(mesh_('leg', V, F, B, 1.0)); p.append(bevel(prof_([(x0 + .5, zb + 6), (x0 + .5, za), (x0 - 1.6, za), (x0 - 1.6, zb + 6)], s * 16.2, s * 17.6, K), .2, 1, 24)); p.append(bevel(prof_([(x0 + .6, zb + 3), (x0 + .6, zt - 4), (x0 - .2, zt - 4), (x0 - .2, zb + 3)], s * 18.6, s * 19.3, P_), .2, 1, 24))
        for z in (V3(525, 81, 16)[2], V3(525, 146, 16)[2]): p.append(bevel(prof_([(x0 - 2, z - 1.9), (x0 - 2, z + 1.9), (x0 - 4.6, z + 1.9), (x0 - 4.6, z - 1.9)], s * 9.6, s * 16.4, B), .6, 1, 24)); GLB_.append(axl((x0 - 1.9, s * 11.2, z), (1, 0, 0), [(0, 0), (0, .8), (.3, .8), (.3, 0)], M['red'], 8))
        c = V3(551, 209, 25); p.append(axl((c[0], s * 21.6, c[2]), (0, s, 0), [(0, 0), (0, 8.6), (3.4, 8.6), (4.4, 7.6), (4.4, 6.4), (3.4, 6.2), (3.4, 0)], M['amc'], 28)); [p.append(axl((c[0] + r * math.cos(a), s * 24.4, c[2] + r * math.sin(a)), (0, s, 0), [(0, 0), (0, 1.3), (.7, 1.2), (1.4, .5), (1.5, 0)], G, 7)) for r, k in ((0, 1), (2.6, 6), (5.0, 12)) for a in [2 * math.pi * i / k for i in range(k)]]
    p.append(bevel(xprism([(-15.2, zt - 7.4), (-12.6, zt - 5.6), (12.6, zt - 5.6), (15.2, zt - 7.4), (15.2, zt), (-15.2, zt)], x0 - .4, xt, B), .9, 1, 24)); [p.append(bevel(prof_([(x0, zt + .3), (x0, zt - 6), (x0 - 1, zt - 6), (x0 - 1, zt + .3)], y, y + 1.4, M['aml']), .2, 1, 24)) for y in (-6.4, 5)]
    p.append(axl((x0 - 6, -16, 64), (0, 1, 0), [(0, 0), (0, 4.6), (1.4, 5.4), (30.6, 5.4), (32, 4.6), (32, 0)], P_, 24)); [p.append(axl((x0 - 6, s * 13, 64), (0, s, 0), [(0, 0), (0, 6), (2.6, 6), (2.6, 0)], K, 24)) for s in (1, -1)]
    xg = x0 - 3.0; GPN.append(xprism([(-15.6, 68.6), (15.6, 68.6), (15.2, za + 4), (13.6, zt - 5), (-13.6, zt - 5), (-15.2, za + 4)], xg, xg - .6, M['lens'])); zc = V3(500, 115, 0)[2]; xr = xg - 1.0; bar = lambda y0, z0, y1, z1, w, L_=GLW, m=None: L_.append(one([(xr, y0, z0), (xr, y1, z1)], w, m or GR, 4))
    for y0, y1 in ((-12, -3), (3, 12)): bar(y0, zc, y1, zc, .2)
    bar(0, zc - 3, 0, zc - 14, .2); bar(0, zc + 3, 0, zc + 9, .2); [bar(-w, zc - d, w, zc - d, .16) for d, w in ((6, 3), (10, 4.4), (14, 6))]; [bar(s * 9, zc - 17 - i * 2.2, s * (12.5 - i), zc - 17 - i * 2.2, .18) for i in range(3) for s in (1, -1)]; bar(.4, zc, -.4, zc, .45, GLB_, M['red']); OPX['x'] = xg; OPX['c'] = (0, zc); return J('Sight', p)
def build_latch():                                                                           # lilac break lever with a gold pivot, teal sling loop
    P_, T_, B, K, S1, G = M['amd'], M['amr'], M['amg'], M['amk'], M['ams'], M['amt']; p = []
    p += ps([(853, 370), (861, 365), (871, 351), (884, 342), (892, 322), (914, 312), (928, 299), (938, 299), (941, 310), (931, 327), (918, 336), (911, 350), (892, 358), (873, 367), (869, 379), (859, 383), (851, 378)], 26, 35.4, P_, 1.4); T = tree(p[-2]); [p.append(dsc(903, 339, 35.4, 6.2, 3.0, s, B, 32)) or p.append(dsc(903, 339, 38, 4.6, 1.2, s, G, 28)) or p.append(dsc(905, 339, 39, 1.0, .5, s, K, 6)) for s in (1, -1)]
    [scs(p, u, v, 35.4, 1.9) for u, v in ((874, 354), (863, 374))]; ln(p, T, [(880, 352), (893, 341), (898, 326), (915, 318)], K, .5)
    p += ps([(912, 346), (935, 349), (946, 341), (949, 322), (946, 292), (936, 289), (930, 300), (912, 312), (905, 330)], 12, 24, T_, 1.8); p += [dsc(928, 326, 24, 5.4, 1.6, s, K, 28) for s in (1, -1)] + [dsc(928, 326, 25, 3.6, 1.6, s, M['amc'], 24) for s in (1, -1)] + [dsc(928, 326, 26, 1.5, 1.2, s, K, 6) for s in (1, -1)]; p.append(pb([(880, 340), (936, 300), (940, 318), (900, 352)], 20, K, 2)); return J('Latch', [k for k in p if k])
def build_receiver():                                                                        # sculpted trigger bow with a rounded nose and the frame above the grip
    T_, P_, K, G = M['amr'], M['amd'], M['amk'], M['aml']; p = []; H = [(798, 398), (812, 392), (838, 383), (850, 386), (858, 408), (850, 434), (836, 454), (820, 467), (806, 470), (795, 456), (788, 432), (790, 412)]
    o = pb([(766, 402), (800, 388), (842, 373), (880, 360), (892, 362), (890, 392), (868, 408), (864, 430), (846, 460), (830, 478), (818, 490), (806, 493.6), (794, 487), (785, 468), (780, 444), (777, 420)], 13, T_, 0, [rcq(H, 6, 3)]); p.append(bevel(tidy(o), 3.4, 3, 40)); T = tree(p[0]); p += ps([(748, 398), (800, 384), (842, 370), (880, 356), (884, 370), (842, 383), (800, 396), (770, 410), (756, 410)], 10, 16, P_, 1.4)
    p += ps(rcq([(842, 386), (858, 382), (867, 398), (867, 416), (856, 436), (842, 452), (838, 452), (848, 430), (852, 408)], 4, 3), 10, 14.6, T_, 1.4); [scs(p, 852, 398, 13, 1.6)]; ln(p, T, [tuple(k) for k in spl_([(780, 424), (784, 416), (790, 408)], 4)], K, .5); return J('Receiver', [k for k in p if k])
def build_grip():                                                                            # swept pistol grip, bevelled palm, gold butt cap, printed cat mark
    T_, P_, K, G, W_ = M['amr'], M['amd'], M['amk'], M['amg'], M['amw']; p = []
    P = [(850, 385), (866, 362), (900, 352), (897, 385), (894, 425), (902, 452), (912, 490), (925, 543), (912, 553), (899, 567), (888, 583), (881, 560), (875, 524), (865, 492), (851, 470), (847, 458), (858, 440), (862, 410)]; p.append(bevel(tidy(pb(P, 15.4, T_, 0)), 5.4, 4, 40)); T = tree(p[0]); p += ps(rcq([(870, 380), (888, 366), (887, 420), (896, 458), (914, 536), (902, 548), (890, 566), (886, 556), (881, 520), (871, 482), (858, 462), (866, 440), (873, 412)], 5, 3), 10, 16.2, M['amr'], 1.6)
    p.append(bevel(pb([(880, 569), (888, 577), (896, 566), (895, 559), (909, 545), (913, 551), (921, 541), (927, 546), (914, 559), (891, 588), (882, 586)], 15.7, G, 0), 1.6, 2, 30)); TS = tree(p[1])
    for L_ in ([(872, 388), (872, 378), (877, 384), (882, 383), (885, 374), (886, 388), (884, 400), (879, 411), (874, 400), (872, 388)], [(874, 390), (878, 394), (879, 406)], [(884, 389), (880, 394)], [(876, 386), (879, 390), (882, 386)]): ln(p, TS, L_, W_, .6)
    ln(p, TS, [tuple(k) for k in spl_([(872, 444), (880, 446), (891, 440)], 4)], K, 1.2); ln(p, T, [tuple(k) for k in spl_([(850, 462), (862, 476), (872, 500), (879, 536), (884, 566)], 5)], K, .4); return J('Grip', [k for k in p if k])
def build_trigger(): return J('Trigger', [bevel(pb([(802, 394), (822, 386), (827, 391), (824, 418), (814, 440), (806, 450), (797, 446), (804, 424), (806, 406)], 4.4, M['amg'], 0), 1.5, 2, 30), pb([(812, 396), (818, 393), (816, 420), (806, 440), (803, 438), (810, 420)], 5.0, M['amt'], .6)])
def build_fore():                                                                            # round foregrip: gold collars, inset patterned panels, filigree bracket
    T_, P_, K, B, G, W_ = M['amr'], M['amd'], M['amk'], M['amg'], M['aml'], M['amw']; p = []; xg, z0 = V3(489.6, 600, 0)[0], V3(489.6, 585, 0)[2]; zz = lambda v: V3(491, v, 0)[2]; dp = lambda v: float((CAM.T + CAM.X * xg + CAM.Z * zz(v))[2]); rr = lambda px, v: px / 2 * dp(v) / CAM.f
    A = [(552, 104), (570, 105), (572, 106)]; pr_ = lambda L_, m, n=56: axl((xg, 0, 0), (0, 0, -1), [(-zz(v), rr(w, v) if w else 0) for v, w in L_], m, n)
    p.append(pr_([(505, 0), (505, 84), (530, 100), (560, 106), (575, 104), (575, 0)], T_)); p.append(pr_([(566, 0), (566, 106), (569, 108), (582, 108), (585, 106), (585, 0)], B)); p.append(pr_([(584, 0), (584, 104), (586, 106), (700, 106), (815, 108), (822, 108), (822, 0)], T_)); T = tree(p[-1])
    p.append(pr_([(812, 0), (812, 108), (816, 113), (820, 114), (826, 114), (828, 111), (831, 111), (833, 115), (838, 113), (846, 104), (846, 0)], B)); p.append(pr_([(840, 0), (840, 100), (860, 92), (876, 84), (879, 80), (879, 0)], T_)); p.append(pr_([(876, 0), (876, 82), (880, 81), (883, 76), (883, 0)], B))
    PN = [(438, 604), (480, 611), (520, 646), (520, 778), (484, 821), (448, 813), (441, 790)]; r0 = rr(106, 700)
    def wrap(u, v, r):                                                                        # photo point on the grip cylinder
        a, b = Vector(V3(u, v, 0)), Vector(V3(u, v, 60)); d = b - a; f = lambda t: a + d * t; A_, B_, C_ = d.x ** 2 + d.y ** 2, 2 * ((a.x - xg) * d.x + a.y * d.y), (a.x - xg) ** 2 + a.y ** 2 - r * r; D_ = B_ * B_ - 4 * A_ * C_; t = (-B_ + math.sqrt(max(0, D_))) / (2 * A_); return f(t)
    C = [wrap(u, v, r0) for u, v in PN]; ang = lambda c: math.atan2(c.y, c.x - xg); O2 = [(ang(c) * r0, c.z) for c in C]; O2 = [(-(a if a > 0 else a + 2 * math.pi * r0) if False else (a if a > -r0 * 1.2 else a + 2 * math.pi * r0), z) for a, z in O2]
    amin, amax = min(a for a, _ in O2), max(a for a, _ in O2); W3 = lambda a, z, r: (xg + r * math.cos(a / r0), r * math.sin(a / r0), z)
    def tile(ax, m):
        out = []
        for s in (1, -1):
            V, F = [], []; st = 5.2; j = 0; z = min(q for _, q in O2)
            while z < max(q for _, q in O2) + st:
                a = amin + (j % 2) * st / 2
                while a < amax + st:
                    for i in range(3):
                        t0 = math.pi / 2 + i * 2 * math.pi / 3; t1 = t0 + 2 * math.pi / 3
                        for off in (.55, 1.25):
                            c = (a + off * math.cos(t0 + math.pi / 3), z + off * math.sin(t0 + math.pi / 3)); e = c[0] + 2.0 * math.cos(t0), c[1] + 2.0 * math.sin(t0); f_ = c[0] + 2.0 * math.cos(t1), c[1] + 2.0 * math.sin(t1)
                            for g, h in ((c, e), (c, f_)):
                                if inpoly(O2, *g) and inpoly(O2, *h):
                                    dx, dz = h[0] - g[0], h[1] - g[1]; l = math.hypot(dx, dz); nx, nz = -dz / l * .2, dx / l * .2; k = len(V)
                                    for q_ in (g, h):
                                        V += [W3(q_[0] + nx, q_[1] + nz, r0 + .75), W3(q_[0] - nx, q_[1] - nz, r0 + .75), W3(q_[0] - nx, q_[1] - nz, r0 - .3), W3(q_[0] + nx, q_[1] + nz, r0 - .3)]
                                    F += [(k, k + 1, k + 5, k + 4), (k + 1, k + 2, k + 6, k + 5), (k + 3, k, k + 4, k + 7)]
                    a += st
                z += st * .87; j += 1
            if V: out.append(mesh_('tl', [(x, s * y, q) for x, y, q in V], F, m))
        return out
    p += tile(0, P_); L3 = []
    for (a, z), (b, y) in zip(O2, O2[1:] + O2[:1]): L3 += [(a + (b - a) * i / 8, z + (y - z) * i / 8) for i in range(8)]
    L3.append(L3[0]); [p.append(one([(q[0], s * q[1], q[2]) for q in [W3(a, z, r0 + .15) for a, z in L3]], .75, K, 6)) for s in (1, -1)]; ca, cz_ = sum(a for a, _ in O2) / 7, sum(z for _, z in O2) / 7; [p.append(one([(q[0], s * q[1], q[2]) for q in [W3(ca + (a - ca) * .93, cz_ + (z - cz_) * .965, r0 + .4) for a, z in L3]], .35, P_, 5)) for s in (1, -1)]
    # bracket: lever plate with scrolls, domed boss, twin pods
    LV = [(431, 512), (452, 505), (470, 503), (500, 503), (520, 492), (538, 470), (548, 458), (556, 460), (560, 474), (559, 500), (550, 512), (520, 524), (480, 530), (450, 532), (436, 545), (430, 560), (424, 550), (424, 530)]; p += ps(rcq(LV, 4, 3), 20, 30.6, T_, 1.4); TL = tree(p[-2]); [ln(p, TL, [tuple(k) for k in spl_(L_, 4)], m, w, .5) for L_, m, w in (([(438, 518), (470, 514), (510, 514), (540, 506), (554, 498)], K, .8), ([(470, 509), (500, 509), (524, 497), (541, 474), (549, 463)], G, .5), ([(434, 550), (438, 536), (452, 527), (490, 526), (530, 518)], M['amc'], .6))]
    p += [txs('BEARCAT', (507, 500), (540, 489), 30.6, s, W_, 4.6, 1) for s in (1, -1)] + [txs('[PUMA-7]', (508, 508), (540, 497), 30.6, s, W_, 4.2, 1) for s in (1, -1)]; curl(p, (436, 499), 12, 27, T_, 1.9, 1.3, .8, -1); curl(p, (451, 509), 5, 30, T_, 1.1, 1.2, 0, 1); curl(p, (463, 497), 5, 30, T_, 1.1, 1.2, 1, -1); curl(p, (434, 546), 8, 28, T_, 1.4, 1.2, 2, 1); curl(p, (550, 480), 8, 30, T_, 1.0, .9, 1, 1)
    for s in (1, -1):
        c = V3(474, 556, 26); p.append(axl((c[0], s * 12, c[2]), (0, s, 0), [(0, 0), (0, 12), (13, 12), (14.6, 10.4), (14.6, 8.4), (13.6, 8), (13.6, 6.6), (15.6, 5.8), (17, 3.6), (17.6, 0)], T_, 32))
        for u, v, r in ((510, 545, 4.4), (510, 558, 4.2)): c = V3(u, v, 14); p.append(axl((c[0] + 11, s * 14, c[2]), (-1, 0, 0), [(0, 0), (1, r * .6), (3, r), (17, r), (20, r * .7), (22, 0)], M['amc'], 16))
        c = V3(530, 560, 8); p.append(axl((c[0], s * 6, -58), (0, 0, -1), [(0, 0), (0, 6), (26, 6), (28, 4), (28, 0)], T_, 16))
    p.append(bevel(prof_([(xg + 24, -46), (xg - 34, -46), (xg - 30, -62), (xg + 20, -66)], -20, 20, T_), 2.4, 2, 30)); p.append(bevel(prof_([(xg + 52, -48), (xg + 10, -48), (xg + 10, -86), (xg + 28, -84), (xg + 50, -70)], -15, 15, P_), 3, 2, 30)); return J('Fore', [k for k in p if k])
def build_stock():                                                                           # carbon neck, gold collars, clam-shell cheek tube, strut and padded butt
    T_, P_, K, G, B, C, W_, D_ = M['amr'], M['amd'], M['amk'], M['amt'], M['amg'], M['amn'], M['amw'], M['ams']; p = []; zc = 12.0
    p.append(lx(0, 6, [(-575, 0), (-575, 20), (-596, 20), (-600, 17), (-650, 17), (-650, 0)], C, 40)); [p.append(lx(0, 6, [(a, 17), (a, 18.4), (a - 4, 18.4), (a - 4, 17), (a, 17)], M['amb'], 40)) for a in (-604, -612, -620)]
    p.append(lx(0, zc - 2, [(-632, 15), (-632, 21.4), (-633.4, 22.6), (-638, 22.6), (-639, 21.4), (-641, 21.4), (-642, 23), (-646, 23), (-647, 22), (-647, 15), (-632, 15)], B, 48)); p.append(lx(0, zc - 1, [(-645, 0), (-645, 22.6), (-648, 24), (-658, 24.4), (-664, 23), (-664, 0)], K, 48))
    zb, zt = -10.5, 34.2; p.append(eloft([(-662, 21, zb + 1.6, zt - 1.6), (-665, 22.4, zb, zt), (-872, 22.4, zb, zt), (-876, 21, zb + 1.4, zt - 1.4)], C, .6, 40, .92)); T = tree(p[-1]); [p.append(eloft([(-668 - i * 7, 22.7, zb - .3, zt + .3), (-669.2 - i * 7, 22.7, zb - .3, zt + .3)], M['amb'], 0, 40, .92)) for i in range(29)]
    o = eloft([(-650, 22.6, zb + 1, zt + 1.4), (-653, 24, zb - .6, zt + 2.6), (-852, 24, zb - .6, zt + 2.6), (-854, 23, zb, zt + 1.8)], T_, 0, 48, .92); EG = [(944, 193), (958, 199), (972, 208), (984, 220), (992, 233), (999, 241), (1052, 230), (1057, 214), (1060, 196)]; Q = [q2(u, v, 22) for u, v in EG]; Q[0] = (-640, Q[0][1] + 1); Q = Q + [(Q[-1][0] - 60, Q[-1][1]), (Q[-1][0] - 60, -60), (-630, -60), (-630, Q[0][1])]; o = cut(o, prof_(Q, -70, 70, K)); p.append(bevel(tidy(o), .7, 1, 24)); TS = tree(p[-1])
    for s in (1, -1): L_ = [V3(u, v, 23.4) for u, v in spl_(EG[:8], 4)]; p.append(one([(c[0], s * 23.6, c[2]) for c in L_], .55, M['amc'], 6))
    p += [txs('PUMA MATRIX G-7', (1001, 229), (1052, 219), 24.2, s, W_, 5.6, 1) for s in (1, -1)]
    # butt frame, strut, clip, pad
    p.append(pb([(1034, 262), (1066, 236), (1066, 370), (1056, 384), (1046, 390), (1036, 389), (1028, 378), (1027, 364), (1040, 370), (1040, 330), (1034, 290)], 12, T_, 2.2)); TB = tree(p[-1]); p += ps([(1040, 262), (1056, 256), (1056, 366), (1042, 374), (1040, 330)], 10, 13.0, D_, .8); ln(p, TB, [(1037, 266), (1038, 330), (1036, 366)], M['amc'], .5); p += ps([(1019, 268), (1036, 262), (1036, 268), (1020, 274)], 6, 12.4, K, .6); p += ps([(1021, 323), (1026, 324), (1036, 340), (1036, 352), (1030, 344)], 6, 12.4, K, .6)
    p.append(pb([(988, 285), (1003, 276), (1012, 292), (1037, 343), (1037, 371), (1031, 365), (998, 298), (990, 297)], 11, C, 1.6)); TG = tree(p[-1]); p.append(pb([(1000, 274), (1012, 267), (1024, 292), (1038, 326), (1037, 346), (1022, 316)], 7.4, T_, 1.2)); p.append(bevel(prof_([q2(u, v, 11) for u, v in [(996, 298), (999, 296.6), (1033, 364), (1030, 365)]], -9.4, 9.4, D_), .4, 1, 24)); p.append(pb([(938, 282), (962, 275), (976, 278), (974, 296), (964, 300), (946, 290)], 9, T_, 1.6)); p.append(pb([(956, 301), (973, 300), (972, 313), (957, 311)], 5, K, 1)); p.append(pb([(944, 296), (976, 290), (976, 302), (944, 302)], 6, P_, 1))
    PD = [(1056, 180), (1068, 184), (1078, 194), (1083, 208), (1082, 222), (1074, 300), (1068, 366), (1064, 378), (1052, 387), (1050, 380), (1059, 366), (1064, 300), (1070, 232), (1068, 206)]; p.append(bevel(pb(PD, 13.4, B, 0), 3.4, 2, 30)); p.append(pb([(1050, 184), (1064, 190), (1072, 206), (1072, 224), (1062, 240), (1040, 250), (1040, 200)], 14, C, 1.6)); p.append(pb([(1060, 240), (1070, 228), (1064, 300), (1058, 372), (1050, 380), (1052, 300)], 12.6, K, 1.0)); return J('Stock', [k for k in p if k])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bcx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('amr', '#808080', '#787878', {'metal': 0.5, 'rough': 0.27, 'wear': '#7fb8ac', 'edge': 0.5, 'scratch': 0.15, 'dirt': 0.15}), ('ams', '#808080', '#787878', {'metal': 0.5, 'rough': 0.3, 'wear': '#5f9c92', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.15}), ('amd', '#808080', '#787878', {'metal': 0.5, 'rough': 0.28, 'wear': '#b0a4cc', 'edge': 0.5, 'scratch': 0.15, 'dirt': 0.15}), ('amc', '#808080', '#787878', {'metal': 0.45, 'rough': 0.28, 'wear': '#a8dccf', 'edge': 0.4, 'scratch': 0.15, 'dirt': 0.1}), ('apu', '#808080', '#787878', {'metal': 0.3, 'rough': 0.35, 'edge': 0, 'scratch': 0, 'dirt': 0.3}), ('amn', '#808080', '#787878', {'metal': 0.35, 'rough': 0.38, 'wear': '#6a6a70', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.2}), ('amg', '#c0aa80', '#ae976c', {'metal': 0.8, 'rough': 0.24, 'wear': '#e6d4ac', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.2}), ('amt', '#ba8c3e', '#a67a32', {'metal': 0.85, 'rough': 0.24, 'wear': '#eec465', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.3}), ('aml', '#cdb88c', '#bda678', {'metal': 0.75, 'rough': 0.26, 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('amj', '#c8882a', '#b0741c', {'metal': 0.7, 'rough': 0.28, 'wear': '#ffd87a', 'edge': 0.4, 'scratch': 0.1, 'dirt': 0.3}), ('amb', '#47443f', '#3a3835', {'metal': 0.7, 'rough': 0.32, 'wear': '#8c877c', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('ama', '#bda8cc', '#ab96bc', {'metal': 0.6, 'rough': 0.24, 'wear': '#e4dcea', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.15}), ('amk', '#0d0d0f', '#0a0a0b', {'metal': 0.3, 'rough': 0.42, 'wear': '#34343a', 'edge': 0.2, 'scratch': 0.05}), ('amw', '#d8dcd8', '#ccd0cc', {'metal': 0.1, 'rough': 0.4, 'edge': 0, 'scratch': 0, 'dirt': 0.05}), ('amp', '#8d8474', '#7a7264', {'metal': 0.75, 'rough': 0.27, 'wear': '#c4baa6', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102200 + i, **k)
    paints(); energy('red', '#ffe070', 1.0); GLB_.clear()
    energy('cya', '#ffc248', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('bcx_frs_gls', '#2c4a58', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Head', build_head), ('Jaw', build_jaw), ('Muzzle', build_muzzle), ('Body', build_body), ('Core', build_core), ('Wings', build_wings), ('Hood', build_hood), ('Bar', build_bar), ('Rail', build_rail), ('Rolls', build_rolls), ('Sight', build_sight), ('Latch', build_latch), ('Receiver', build_receiver), ('Fore', build_fore), ('Drum', build_drum), ('Stock', build_stock), ('Grip', build_grip), ('Trigger', build_trigger)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('GRIP', *V3(872, 455, 0)[::2]); print('TRIG', *V3(812, 420, 0)[::2]); print('FORE', *V3(490, 690, 0)[::2]); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'BEARCAT BLOWER', {}, {k_: v_ for k_, v_ in {'Trigger': at3(V3(815, 390, 0)[0], 0, V3(815, 390, 0)[2]), 'Drum': at3(-293, 0, -38)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
