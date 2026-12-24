# MISSLE EAGLE rocket launcher (game id mse, build id msx). Traced through the photo camera (refcam/msx_vp.py) on Rare Grade/Missle Eagle.jpg. Maker words and marks are our own.
# Moving: Trigger. Glow: GlowCyan (twin lines, hoses, targeting plate); glass: OpticGlass (plate).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'msx_vp.py'\""))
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
AP, CC = 66.5, 27.5                                                                         # body octagon: flat distance and corner height
SL = lambda z: AP + CC - z                                                                  # upper shoulder plane
SD = lambda z: AP - max(0, z - 30) * .2                                                     # upper shell wall leans in above the shoulder
SLb = lambda z: AP + CC + z                                                                 # lower shoulder
def bird(P0, k, T, s, m, fl=1):                                                             # our own eagle: five stepped feathers a side, wedge body, hooked head
    u0, v0 = P0; out = []; Q = []
    for i in range(6): t = 1 - i / 6; r = (-15 * t, -17 * t + 1); a = math.radians(236 - i * 13); L_ = 13.5 - i * .9; c, d = math.cos(a) * L_, math.sin(a) * L_; Q.append([(r[0] + 2.6, r[1] + 2.4), (r[0] + 1.4 + c * .5 - d * .1, r[1] - .4 + d * .5 + c * .1), (r[0] + c, r[1] + d), (r[0] + 1 + c * .5 + d * .05, r[1] + 1.9 + d * .5 - c * .05), (r[0] + 3.4, r[1] + 5.4)])
    for i in range(4): t = 1 - i / 4; r = (4 + 5 * t, -15 * t + 1); Q.append([(r[0] - 3, r[1] + 5), (r[0] - 2.6, r[1]), (r[0] + 1 - i * .4, r[1] - 9 + i * 1.6), (r[0] + 2.0, r[1] - 1), (r[0] + 1, r[1] + 5)])
    Q += [[(-3, 0), (2, -3), (7, -3), (11, -5), (15, -3.4), (17.6, .6), (13.6, -.4), (10, 3), (5, 9), (-1, 12.6), (-5, 11), (-5, 5)], [(-5, 10), (0, 13), (-6, 20), (-7, 16.4), (-11, 21), (-10.6, 16.6), (-15, 18)], [(3, 11), (7, 9), (8, 14), (12, 15), (8.6, 16.4), (9, 19), (5.4, 16.4)]]
    for q in Q:
        o = conf([(u0 + a * k * fl, v0 + b * k) for a, b in q], T, s, .22, m, 2.6, .1)
        if o: out.append(o)
    return out
def rim_o(Q, x, r, m): Q = Q + [Q[0]]; return join('ro', [one([(x, *a), (x, *b)], r, m, 6) for a, b in zip(Q, Q[1:])])
def build_barrel():                                                                         # eight-sided muzzle ring, deep bore and the folded blue front shell
    B, BD, BP, G, D, H, K = M['blu'], M['bld'], M['blp'], M['gry'], M['gud'], M['drk'], M['blk']; p = []; xr = V3(217, 352, 59.5)[0]; xf = V3(240, 353, AP)[0]; k0 = 53.4 / AP
    o = xl(oct_(AP, CC), [(0, k0, k0, 0), (xr, .905, .905, 0), (xr - 6, .905, .905, 0)], G); o = cut(o, xprism(oct_(47.2, 19.6), 8, -60, G)); p.append(bevel(tidy(o), .9, 1, 14))
    o = xl(oct_(47.0, 19.5), [(-1.4, 1, 1, 0), (-40, .97, .97, 0), (-150, .97, .97, 0)], H); o = cut(o, xprism(oct_(45.4, 18.8), 8, -44, H)); o = cut(o, xprism([(38 * math.cos(i * math.pi / 32), 38 * math.sin(i * math.pi / 32)) for i in range(64)], -30, -138, H)); p.append(o)
    p += [lx(0, 0, [(-46, 38.2), (-46, 36.2), (-50, 36.2), (-50, 38.2)], M['stl2'], 64), lx(0, 0, [(-84, 38.2), (-84, 36.6), (-87, 36.6), (-87, 38.2)], M['gud'], 64), lx(0, 0, [(-137, 0), (-137, 37), (-139, 37), (-139, 0)], H, 48), lx(0, 0, [(-126, 0), (-126, 9), (-137, 15), (-137, 0)], M['stl2'], 40)]
    for i in range(8): a = i * math.pi / 4; p.append(one([(-44, 37.4 * math.cos(a), 37.4 * math.sin(a)), (-134, 37.4 * math.cos(a), 37.4 * math.sin(a))], .8, D, 6))
    kb = .925; T0, U0, L0, B0 = (xr - 1.6, CC * kb, AP * kb), (xr - 1.6, AP * kb, CC * kb), (xr - 1.6, AP * kb, -CC * kb), (xr - 1.6, CC * kb, -AP * kb)
    T1, U1, L1, B1 = (V3(202, 227, CC)[0], CC, AP), (xf, AP, CC), (xf, AP, -CC), (V3(208, 470, CC)[0], CC, -AP)
    s_ = lambda u, v: on_(u, v, SL); d_ = lambda u, v: on_(u, v, SLb)
    T2 = s_(318, 227); T2 = (T2[0], CC, AP); B2 = (V3(306, 460, CC)[0], CC, -AP); U2 = (V3(380, 296, AP)[0], AP, CC); L2 = (V3(379, 393.5, AP)[0], AP, -CC); E1, E2, E3 = s_(338, 243), s_(394, 266), on_(424, 284, lambda z: min(SL(z), AP - 1)); S1 = V3(414, 319, AP - .5); S2 = V3(414, 376, AP - .5); E4 = V3(433, 302, AP - 6); F1 = d_(424, 387); F2 = d_(372, 421); F3 = d_(320, 452); F4 = V3(434, 374, AP - 6)
    C = lambda q: (q[0], 0, q[2])
    VS = [C(T0), T0, U0, L0, B0, C(B0), C(T1), T1, U1, L1, B1, C(B1), C(T2), T2, E1, E2, E3, U2, S1, S2, L2, F1, F2, F3, B2, C(B2), E4, F4]
    p += shell(VS, [[0, 1, 7, 6], [1, 2, 8, 7], [2, 3, 9, 8], [3, 4, 10, 9], [4, 5, 11, 10], [6, 7, 13, 12], [7, 8, 17, 16, 15, 14, 13], [8, 9, 20, 19, 18, 17], [17, 18, 26, 16], [9, 10, 24, 23, 22, 21, 20], [10, 11, 25, 24], [20, 21, 27, 19]], B, 3.4, .8)
    x9 = V3(330, 300, AP)[0]; p.append(xprism(oct_(61.5, 25.4), xr - 8, -112, K))
    for s in (1, -1):
        T = tree(p[-1]); p.append(disc(259, 440, 50, 0.01, .1, s, K, 6)) if 0 else None
        for u, v in ((250, 312), (250, 396)): p.append(disc(u, v, AP + .2, 1.9, .8, s, BD, 24)); p.append(disc(u, v, AP + .3, .9, .8, s, K, 6))
        p.append(txs('ME-01', (262, 392.6), (292, 390.8), AP, s, M['whd'], 4.0, .86))
    return J('Barrel', [q for q in p if q])
def build_collar():                                                                         # grey and white slashed collar with the raised spine
    G, D, W_, K, A = M['gry'], M['gud'], M['whp'], M['blk'], M['stl']; p = []; CA = 62.5; C2 = 26.5; s_ = lambda u, v: on_(u, v, lambda z: CA + C2 - z); d_ = lambda u, v: on_(u, v, lambda z: CA + C2 + z); w_ = lambda u, v: V3(u, v, CA)
    x0, x1 = -96, V3(540, 300, CA)[0]; o = xprism(oct_(CA - 3, C2 - 1.2), x0 + 20, x1 - 10, D); xq = V3(400, 340, 56)[0]; o = cut(o, yprism([(xq, 20.6), (x1 - 60, 20.6), (x1 - 60, -21.6), (xq, -21.6)], 43, 90, D)); o = cut(o, yprism([(xq, 20.6), (x1 - 60, 20.6), (x1 - 60, -21.6), (xq, -21.6)], -90, -43, D)); p.append(o)
    def bnd(m, U4, S4, L4, D4):                                                             # one slash: shoulder line, wall line, lower wall, lower shoulder
        a, b, c, d = [s_(*q) for q in U4]; b = (b[0], b[1], b[2]); e, f = [w_(*q) for q in S4]; top = [(a[0], C2, CA), (b[0], C2, CA)]; c = (c[0], CA, C2); d = (d[0], CA, C2)
        q = shell([(top[0][0], 0, CA), (top[1][0], 0, CA), top[1], top[0], c, d, f, e], [[0, 1, 2, 3], [3, 2, 4, 5], [5, 4, 6, 7]], m, 3.2, .55); g, h_ = [w_(*k) for k in L4]; i, j, k_, l = [d_(*k) for k in D4]; i = (i[0], CA, -C2); j = (j[0], CA, -C2)
        return q + shell([g, h_, j, i, (l[0], C2, -CA), (k_[0], C2, -CA), (l[0], 0, -CA), (k_[0], 0, -CA)], [[0, 1, 2, 3], [3, 2, 5, 4], [4, 5, 7, 6]], m, 3.2, .55)
    p += bnd(G, [(322, 226), (351, 225.4), (452, 291), (430, 286)], [(438, 304), (461, 304)], [(436, 373), (459, 371)], [(425, 386), (447, 384), (352, 455), (322, 451)])
    p += bnd(W_, [(352, 225.4), (415, 225), (505, 290), (453, 291)], [(462, 304), (511, 303)], [(460, 371), (507, 366)], [(448, 384), (497, 380), (408, 450), (353, 455)])
    p += bnd(G, [(416, 225), (453, 226), (532, 290), (506, 290)], [(512, 303), (542, 303)], [(508, 366), (538, 365)], [(498, 380), (524, 384), (446, 447), (409, 450)])
    xa, xb, xc, xd = V3(283, 224, -20)[0], *[V3(u, 216, 20)[0] for u in (350, 411, 470)]; SP = hs([(14, 80.5), (18.5, 78.6), (22, 73), (22, CA - 1)])
    for a, b, m in ((xa, xb + .5, G), (xb - .3, xc + .5, W_), (xc - .3, xd, G)): o = xprism(SP, a, b, m); o = cut(o, yprism(tri([(xa + 2, 66), (xa + 2, 90), (xa - 14, 90), (xa - 9.5, 80.6), (xa - 1, 71)]), -40, 40, m)) if a == xa else o; p.append(fin(o, .8))
    for s in (1, -1): p.append(band(MM([(xa - 22, 74.4), (xd, 74.4), (xd, 73.4), (xa - 22, 73.4)], 22), 21, 22.4, A, s)); p.append(band(MM([(xa - 16, 66.4), (xd, 66.4), (xd, 64.8), (xa - 16, 64.8)], 22), 21, 22.8, K, s))
    return J('Collar', [q for q in p if q])
def build_body():                                                                           # upper shell, eagle plate, sight notch, rear housing and the long rail bar
    B, BD, BP, G, D, H, K, W_, A = M['blu'], M['bld'], M['blp'], M['gry'], M['gud'], M['drk'], M['blk'], M['whd'], M['stl']; p = []; q_ = lambda u, v: on_(u, v, SD)
    A1, A2, Bq, C, Dq = V3(461, 207, 27), V3(465, 222, 36), q_(535, 271), q_(691, 192), q_(728, 192); T1, T2, T3 = V3(457, 200.4, 22), V3(650, 176, 32), V3(707, 174, 32); T1 = (T1[0], T1[1], T1[2]); zt = max(T2[2], T3[2]); T2 = (T2[0], T2[1], zt); T3 = (T3[0], T3[1], zt); f = lambda q: (q[0], 0, q[2])
    p += shell([A1, A2, Bq, C], [[0, 1, 2, 3]], BP, 3.2, .5); p += shell([A1, C, Dq, T1, T2, T3, f(T1), f(T2), f(T3)], [[0, 1, 4, 3], [1, 2, 5, 4], [3, 4, 7, 6], [4, 5, 8, 7]], B, 3.2, .6)
    SIDE = [(535, 271), (547, 301), (676, 297.6), (706, 232.4), (869, 231), (921, 229), (921, 219), (876, 193), (833, 192), (822, 217), (740, 217), (728, 192), (691, 192)]; p += shell([q_(*q) for q in SIDE], [list(range(len(SIDE)))], B, 3.2, .6)
    r0, r1, r2, r3 = V3(410, 200.6, 20), V3(452, 208, 27), V3(457, 224, 37), q_(526, 273); r4 = q_(538, 302); r5 = q_(560, 302)                                       # dark leading lip under the front edge
    p += shell([r0, r1, r2, r3, r4, r5, (r5[0], AP - 9, 40), (T1[0] - 30, 30, 82), (r0[0] - 40, 14, r0[2]), (r0[0], 0, r0[2]), (r0[0] - 40, 0, r0[2])], [[0, 1, 7, 8], [1, 2, 7], [2, 3, 6, 7], [3, 4, 5, 6], [9, 0, 8, 10]], BD, 4.0, .6, h=-2.8)
    E1, E2, E3, E4 = q_(833, 192), q_(876, 193), q_(921, 219), q_(921, 229); F1, F2 = V3(820, 180, 42), V3(870, 181, 42); F2 = (F2[0], 42, F1[2]); F3 = (E3[0], 44, E3[2] + 1); p += shell([E1, E2, F2, F1, f(F1), f(F2), E3, F3, f(F3)], [[0, 1, 2, 3], [3, 2, 5, 4], [1, 6, 7, 2], [2, 7, 8, 5]], B, 3.2, .6); p += shell([E3, E4, f(E4), (E3[0], 44, E3[2] + 1), (E3[0], 0, E3[2] + 1)], [[0, 1, 2, 4, 3]], B, 2.4, .4, ax=(0, 0))
    n0 = V3(740, 217, 60)[0]; n1 = V3(822, 217, 60)[0]; zf = q_(780, 217)[2]
    p.append(xprism(hs([(50, 30), (52, 34), (52, 50), (40, 62)]), T1[0] - 70, Dq[0] - 4, D)); p.append(xprism(hs([(34, 54), (46, 60), (46, zf - 4), (40, zf - 3)]), Dq[0], E3[0] + 6, D)); p.append(xl(hs([(48, 56), (42, 78), (18, 92)]), [(T1[0] - 110, .7, .78, 56), (T1[0] - 190, .9, .92, 56), (Dq[0] + 6, .95, .96, 56)], D)); p.append(xprism(hs([(48, 60), (46, 80), (36, F1[2] - 4)]), E1[0] - 4, E2[0], D))
    for (xx, a_, b_, y_) in ((Dq[0], Dq, T3, 1), (E1[0], E1, F1, -1)):                          # end walls of the two humps
        q = _mesh('ew', [tuple(at3(a_[0] + y_ * 0, a_[1] * g, a_[2])) for g in (1, -1)] + [tuple(at3(b_[0], b_[1] * g, b_[2])) for g in (-1, 1)] + [tuple(at3((n0 if y_ > 0 else n1), 58 * g, zf)) for g in (-1, 1)], [(0, 1, 2, 3), (0, 1, 4, 5)], BD); p.append(mat(q, BD))
        bm = bmesh.new(); bm.from_mesh(q.data); r = bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=(at3(2.4, 0, 0) - at3(0, 0, 0)).length); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(q.data); bm.free()
    p.append(fin(xprism([(-57, zf + .6), (57, zf + .6), (57, zf - 5), (-57, zf - 5)], n0 + 2, n1 - 2, D), .6))
    EP = [(591.5, 299.6), (640, 231), (642, 230), (714, 230), (716.4, 232), (700, 262), (688, 295.6), (684, 296.4)]; e = shell([on_(u, v, lambda z: SD(z) + 2.2) for u, v in EP], [list(range(len(EP)))], G, 3.6, .8); p += e; TE = tree(e[0]); p += plate([(714, 233.6), (871, 232.6), (872, 240), (870, 247.6), (712, 250.6)], 60, 61, 44, G, 1.0); p += plate([(712, 249), (858, 246.6), (856, 254), (712, 257)], 56, 56, 40, K, .6)
    p += plate([(875, 231.4), (921, 229.6), (905, 236), (884, 239.4), (877, 238.6)], 58, 58, 34, M['gud'], .8)
    p.append(xprism([(AP - 9 - i % 2 * 0, z) for i, z in ((0, 34), (1, 20))] + [(-(AP - 9), 20), (-(AP - 9), 34)], Bq[0] - 6, V3(700, 297, 60)[0] + 4, K))
    ts = tree(p[2 + 2 + 0]) if 0 else None
    so = shell([q_(*q) for q in SIDE], [list(range(len(SIDE)))], B, 3.2, 0, s=(1,))[0]; TS = tree(so); bpy.data.objects.remove(so)
    for s in (1, -1):
        p += bird((666, 262), 1.18, TE, s, M['whd'])
        o = conf([(838.6, 200.6), (868, 200.6), (855.6, 226), (850.6, 226)], TS, s, .22, M['whd'], 6, .1); p.append(o); o = conf([(851.4, 222.6), (854.6, 222.6), (853.8, 226), (852, 226)], TS, s, .3, D, 6, .1); p.append(o)
        addp(p, lnC(TS, [(877.6, 200), (877.8, 228)], s, K, .5, .1, 3), lnC(TS, [(540, 284), (590, 262), (640, 226), (690, 206), (724, 205)], s, BD, .5, .08, 4))
        for u, v in ((560, 292), (736, 224), (826, 224), (906, 224)): sr2(p, u, v, TS, s, 1.9)
        for u, v in ((606, 291), (644, 236), (708, 236), (683, 289)): sr2(p, u, v, TE, s, 1.7)
        p.append(txs('ME 580', (764, 224.8), (786, 224.8), 61.6, s, M['whd'], 3.0, .86))
    return J('Body', [q for q in p if q])
def build_conduit():                                                                        # recessed channel with twin lit lines, ferrules, centre rod and the wave clamp
    N, D, H, K, A, A2 = M['nav'], M['gud'], M['drk'], M['blk'], M['stl'], M['stl2']; p = []; x0, x1 = V3(408, 340, 56)[0], V3(712, 320, 56)[0]; Y = 54; X = lambda u: V3(u, 335, Y)[0]
    o = xprism(oct_(60, 25), x0 + 4, x1 - 4, H); p.append(cut(cut(o, yprism([(x0 + 9, 21), (x1 - 9, 21), (x1 - 9, -24), (x0 + 9, -24)], 44, 90, H)), yprism([(x0 + 9, 21), (x1 - 9, 21), (x1 - 9, -24), (x0 + 9, -24)], -90, -44, H)))
    for s in (1, -1): p.append(band(MM([(x0 + 4, 20), (x1 - 4, 20), (x1 - 4, -23), (x0 + 4, -23)], 45), 42, 45.4, N, s))
    C1 = [(438, 321.4), (462, 319.6), (480, 320.2), (500, 322), (520, 321.4), (545, 319.6), (568, 318.4)]; C2 = [(584, 317), (620, 315.2), (650, 313.4), (664, 310), (676, 307.8), (698, 307.6)]; C3 = [(438, 352.6), (470, 352), (500, 353), (530, 350.6), (568, 346.6)]; C4 = [(584, 345.2), (620, 343), (650, 340), (662, 336.6), (674, 332.4), (698, 330.8)]
    for L in (C1, C2, C3, C4): GLW.extend(hose(L, Y, 4.1, M['cya'])); p += hose([(L[0][0] - 3, L[0][1]), L[0], (L[0][0] + 1.6, L[0][1])], Y, 4.8, N); p += hose([(L[-1][0] - 1.6, L[-1][1]), L[-1], (L[-1][0] + 3, L[-1][1])], Y, 4.8, N)
    for s in (1, -1):
        for v in (324.6, 354): xx, zz = CAM.at_y(426, v, Y)[:2]; p.append(lx(s * Y, zz, [(X(411), 0), (X(411), 7.4), (X(428), 7.4), (X(428), 6.6), (X(430.4), 6.6), (X(430.4), 7.4), (X(438), 7.4), (X(439), 6.4), (X(439), 0)], A2, 32))
        for v in (307.6, 330.8): xx, zz = CAM.at_y(703, v, Y)[:2]; p.append(lx(s * Y, zz, [(X(698), 0), (X(698), 6.2), (X(702), 6.2), (X(702), 5.2), (X(704), 5.2), (X(704), 7.4), (X(708), 7.4), (X(708), 9.2), (X(728), 9.2), (X(728), 0)], D, 32))
        z0 = V3(470, 338, 50)[2]; z1 = V3(680, 325, 50)[2]
        for ua, ub, r, m in ((447, 474, 6.6, D), (474, 480, 7.4, K), (480, 497, 5.0, N), (497, 506, 5.6, A2), (506, 556, 3.4, A), (556, 576, 4.2, N), (586, 640, 3.4, A), (640, 647, 5.6, A2), (647, 661, 4.2, A), (661, 664, 5.6, K), (664, 700, 4.0, D)): p.append(lathe3(at3(X(ua), s * 50, z0 + (z1 - z0) * (ua - 470) / 210), at3(X(ub), s * 50, z0 + (z1 - z0) * (ub - 470) / 210), [(0, 0), (0, r - .5), (.05, r), (.95, r), (1, r - .5), (1, 0)], m, 24) if 0 else one([(X(ua - 2), s * 48.6, z0 + (z1 - z0) * (ua - 470) / 210), (X(ub + 2), s * 48.6, z0 + (z1 - z0) * (ub - 470) / 210)], r, m, 20))
        p.append(disc(441.5, 338.6, Y + 1, 3.0, 5, s, D, 24)); p.append(disc(441.5, 338.6, Y + 1.5, 1.7, 1, s, A, 6)); p.append(one([(X(430), s * 46.2, -17), (X(470), s * 46.2, -16)], 1.4, A2, 8)); p.append(one([(X(610), s * 46.4, 17), (X(690), s * 46.4, 14)], 1.6, N, 8))
        q = [(572.6, 310), (579, 308.4), (583, 311), (584.4, 319), (581.6, 326), (582, 336), (585, 341), (584.6, 353), (581, 357), (576, 356.6), (573.4, 352), (572.4, 343), (574.6, 334), (572, 324)]; o = band(q, 50, Y + 5.4, A2, s); p.append(bevel(o, 1.4, 2, 28)); p.append(band([(a + (4 if a > 577 else -1), b) for a, b in q], 46, Y + 1.5, N, s)); p.append(disc(578.4, 331, Y + 5.6, 1.9, .8, s, K, 6))
    return J('Conduit', [q for q in p if q])
def build_lower():                                                                          # lower shell: blue wall, dark undercut and the white rear cheek
    B, BD, W_, D, K, H = M['blu'], M['bld'], M['whp'], M['gud'], M['blk'], M['drk']; p = []; w = lambda u, v: V3(u, v, AP)
    a, b, c, d = w(532, 392), w(543, 366.4), w(641, 358.6), w(692, 422); e, f = V3(461, 449.6, 26), V3(600, 445, 26); g = V3(696, 438.4, 58)
    p += shell([a, b, c, d, e, f, g, (e[0], 0, e[2]), (f[0], 0, f[2]), V3(690, 440, 26), (V3(690, 440, 26)[0], 0, V3(690, 440, 26)[2])], [[0, 1, 2, 3], [0, 3, 6, 9, 5, 4], [4, 5, 8, 7], [5, 9, 10, 8]], B, 3.4, .7)
    l0, l1, l2, l3 = w(528, 368), w(518, 390), V3(438, 449, 24), V3(470, 449, 24); p += shell([l0, w(556, 367), w(546, 394), l1, l2, l3], [[0, 1, 2, 3], [3, 2, 5, 4]], BD, 4, .6, h=-1.4)
    h_ = [w(642.6, 358.4), w(690, 353.4), w(719, 398), V3(735, 407, AP - 3), V3(745, 430, 56), V3(698, 438, 58), w(693, 422)]; p += shell(h_, [[0, 1, 2, 3, 6], [6, 3, 4, 5]], W_, 3.4, .8)
    x0, x1 = a[0] + 30, V3(745, 430, 56)[0] + 4; p.append(xprism(hs([(58, -22), (60, -30), (26, -66)]), x0 - 20, x1 + 8, D)); p.append(xprism(hs([(24, -40), (24, -78)]), x0 - 60, x1, K))
    so = shell([a, b, c, d], [[0, 1, 2, 3]], B, 3.4, 0, s=(1,))[0]; TS = tree(so); bpy.data.objects.remove(so)
    for s in (1, -1):
        for u, v in ((548, 374), (640, 366), (672, 408)): sr2(p, u, v, TS, s, 1.9)
        p.append(txs('FLIGHT LINE 09', (560, 373), (600, 370.4), AP, s, M['whd'], 3.0, .86))
    return J('Lower', [q for q in p if q])
def build_coupler():                                                                        # eight-sided coupling: open front ring, blue sleeve, notched rear block
    B, BD, BP, G, D, H, K, W_, A = M['blu'], M['bld'], M['blp'], M['gry'], M['gud'], M['drk'], M['blk'], M['whd'], M['stl2']; p = []; Y = 64.0; k = 27.5; X = lambda u, v=320: V3(u, v, Y)[0]; O_ = lambda e=0: oct_(Y + e, k + e * .41)
    a0, a1, b1, c0, c1 = X(770), X(787.6), X(832), X(834.6), X(873)
    o = xl(O_(), [(a0, 1, 1, 0), (a1, 1, 1, 0)], G); o = cut(o, xprism(oct_(53, 22), a0 + 30, a1 - 4, G)); p.append(bevel(tidy(o), .9, 1, 14)); o = xl(oct_(63.4, 26.8), [(a0 + 9, .89, .89, 0), (a0 - .4, .995, .995, 0), (a0 - 6, .995, .995, 0)], M['slt']); o = cut(o, xprism(oct_(54, 22.4), a0 + 30, a0 - 30, H)); p.append(bevel(tidy(o), .8, 1, 14)); p.append(xprism(oct_(57, 23.6), a0 - 5, a0 - 9, H)); p.append(rim_o(oct_(54, 22.4), a0 + 6, .8, M['nav']))
    o = xprism(O_(-.6), a1 - .8, b1, B); NT = [(833, 303.4), (821, 316.4), (820, 330.6), (833, 345.4), (840, 345), (840, 303)]
    for s in (1, -1): o = cut(o, yprism(tri(mx(NT, Y)), *((52, 80) if s > 0 else (-80, -52)), B))
    p.append(bevel(tidy(o), .8, 1, 14)); p.append(xprism(O_(-4), a1 + 2, c0 - 2, K)); o = xprism(O_(.6), c0, c1, G); p.append(bevel(tidy(o), 1.0, 1, 14)); p.append(xprism(O_(-2.6), c0 + 1.6, c0 - 1, K))
    p.append(lx(0, 0, [(a0 + 48, 50), (a0 + 48, 57), (a0 + 45, 59.6), (a0 + 41, 59.6), (a0 + 39, 58), (a0 + 34, 58), (a0 + 33, 56), (a0 + 24, 56), (a0 + 22, 52), (a0 - 4, 47), (a0 - 4, 40), (a0 + 44, 40), (a0 + 48, 50)], K, 96)); p.append(lx(0, 0, [(a0 + 42.6, 60), (a0 + 42.6, 60.4), (a0 + 41.6, 60.4), (a0 + 41.6, 60)], D, 96)); [p.append(lx(s * 47, V3(700, 272, 47)[2], [(X(686), 0), (X(686), 9.4), (X(708), 9.4), (X(712), 8), (X(712), 0)], M['stl'], 40)) for s in (1, -1)]; p.append(lx(0, 0, [(a0 + 20, 50.6), (a0 + 20, 53), (a0 + 17, 53), (a0 + 17, 50.6)], D, 72)); p.append(lx(0, 0, [(a0 + 60, 0), (a0 + 60, 44), (a0 - 6, 44), (a0 - 6, 0)], K, 64))
    for i in range(16): a = i * math.pi / 8; p.append(one([(a0 + 38, 58 * math.cos(a), 58 * math.sin(a)), (a0 + 26, 56 * math.cos(a), 56 * math.sin(a))], 1.0, D, 6))
    st_ = tree(o)
    for s in (1, -1):
        q = band([(833.6, 304.6), (822.4, 317), (821.4, 330.4), (833.4, 344)], 50, Y + .4, G, s); p.append(bevel(q, .8, 1, 28)); p.append(txs('N', (793, 288.6), (798.6, 288.4), Y - .6, s, W_, 6.4, 1)); p.append(txs('8', (792.6, 358), (798, 357.6), Y - .6, s, W_, 5.6, 1))
        for i in range(6): p.append(disc(813 + 2.4 * math.cos(i * math.pi / 3), 324.6 + 2.6 * math.sin(i * math.pi / 3), Y - .5, .8, .3, s, M['blp'], 10))
        p.append(disc(813, 324.6, Y - .5, .9, .3, s, M['blp'], 10)); p.append(pl([(790.6, 268.6), (828, 267.6), (828, 270.2), (790.6, 271.2)], Y - .5, .3, .05, K, s, .1)) if 0 else None
        for u, v in ((843, 356.6), (867, 354.8)): p.append(pl(pill((u, v - 3), (u, v + 3), 1.9), Y + .7, 1.2, .2, H, s, .4))
        p.append(pl([(845, 360.8), (865, 359.4), (865, 360.6), (845, 362)], Y + .7, .5, .1, A, s, .1)); q = xprism([(s * 41, 53), (s * 45.4, 48.6), (s * 43.6, 46.8), (s * 39.2, 51.2)], X(794, 262), X(824, 262), A); p.append(bevel(q, .7, 1, 28))
        p.append(disc(862, 285, Y + .7, 2.2, .8, s, K, 24)); p.append(disc(862, 285, Y + .8, 1.4, .8, s, A, 6)); addp(p, lnC(st_, [(838, 282), (871, 280.6)], s, K, .5, .1, 4))
    return J('Coupler', [q for q in p if q])
WIN = [(866, 280.6), (1080, 265.6), (1089, 280), (1089.6, 320), (1078, 332.6), (866, 347)]; WIN2 = [(866, 288), (1071, 272.6), (1082.6, 285), (1083, 317), (1074, 326.4), (866, 340)]
def build_tube():                                                                           # rear tube with the hose window, maker name, two white hoops and the blue belt line
    G, B, BD, N, D, H, K, W_, A, A2 = M['gry'], M['blu'], M['bld'], M['nav'], M['gud'], M['drk'], M['blk'], M['whp'], M['stl'], M['stl2']; p = []; R = 65.0; x0 = V3(873, 320, 64)[0]; x1 = V3(1230, 300, 66)[0]; X = lambda u, v=300: V3(u, v, R - 1)[0]
    o = lx(0, 0, [(x0 + 4, 40), (x0 + 4, R), (x1, R), (x1, 40), (x0 + 4, 40)], G, 128); W0 = tri(mx(WIN, 62)); o = cut(cut(o, yprism(W0, 30, 90, G)), yprism(W0, -90, -30, G)); T = tree(o); p.append(o)
    for s in (1, -1):
        q = band(WIN, 46, 62.6, B, s); q = cut(q, band(WIN2, 40, 80, B, s)); p.append(bevel(tidy(q), .9, 1, 28)); q = band([(870, 290.4), (1070, 275), (1080, 286), (1080.6, 316), (1073, 324), (870, 337.6)], 39.6, 42, N, s); p.append(q)
        xs = [X(1108, 280), X(1134, 279), X(1148, 278), X(1173, 277)]; xw = X(1089.5); p.append(arcb(R - 3, R + .7, -19.5, 15.5, xw, x1, B, s))
        for zz in (15.8, -19.8): p.append(one([(xw, s * math.sqrt(R * R - zz * zz), zz), (x1, s * math.sqrt(R * R - zz * zz), zz)], .5, K, 6))
    for a, b in ((xs[0], xs[1]), (xs[2], xs[3])): p.append(lx(0, 0, [(a, R - 2), (a, R + 1.0), (b, R + 1.0), (b, R - 2), (a, R - 2)], W_, 128))
    for L in ([(881, 294), (905, 294), (922, 292.6), (930, 287), (932, 279)], [(881, 313.6), (896, 321), (908, 325.6), (919, 324), (929, 311), (943, 287)], [(990, 287), (997, 299.6), (1006, 311), (1018, 316), (1030, 312.6), (1041, 299), (1052, 286), (1066, 282)], [(953, 308), (965, 304), (976, 308), (988, 320), (1000, 327.4), (1016, 327.4), (1036, 324), (1048, 313.6), (1058, 306.6), (1068, 305)]): GLW.extend(hose(L, 53, 3.1, M['cya'], .8))
    for L, m, y_, r in (([(886, 331), (898, 336.4), (914, 336.6), (928, 331), (938, 318), (946, 304), (958, 295), (972, 293), (986, 298)], A2, 49.6, 2.7), ([(947, 286), (956, 281.6), (972, 280.4), (986, 281.4), (990.6, 286)], A2, 53, 3.3), ([(1000, 300), (1014, 298), (1030, 300), (1046, 295), (1062, 293.4)], A, 47, 2.4), ([(884, 303), (905, 303.6), (926, 301)], N, 44.4, 3.0), ([(953, 312), (946, 320), (940, 326)], A2, 53, 3.0), ([(1010, 276), (1012, 290), (1018, 299)], A2, 46, 2.0), ([(1022, 275), (1026, 288), (1030, 299)], A2, 46, 2.0), ([(1060, 326), (1070, 312), (1074, 292), (1068, 278)], K, 47, 2.6), ([(890, 284), (912, 282)], N, 46, 3.4)): p += hose(L, y_, r, m)
    for s in (1, -1):
        XF_ = lambda u: V3(u, 310, 53)[0]
        for v in (293.4, 313.4, 332.4): zz = V3(879, v, 53)[2]; p.append(lx(s * 53, zz, [(XF_(870), 0), (XF_(870), 5.2), (XF_(877.6), 5.2), (XF_(877.6), 4.4), (XF_(879), 4.4), (XF_(879), 5.4), (XF_(885), 5.4), (XF_(886), 4.4), (XF_(886), 0)], A2, 28))
        for v in (282, 305): zz = V3(1070, v, 53)[2]; p.append(lx(s * 53, zz, [(XF_(1066), 0), (XF_(1066), 4.0), (XF_(1072), 4.4), (XF_(1076), 4.4), (XF_(1076), 0)], K, 24))
        for P_, y_, m in (([(955, 326), (972, 316), (962, 331)], 46, D), ([(968, 318), (984, 319), (980, 332), (965, 333)], 45, N), ([(890, 309), (912, 307), (908, 317), (898, 316)], 45, K), ([(990, 306), (999, 318), (988, 316)], 45, N), ([(1044, 312), (1062, 316), (1058, 327), (1040, 328)], 45, K)): q = band(P_, 41, y_, m, s); p.append(bevel(q, .5, 1, 28))
        for t_, a_, b_, h_, m in (('AQUILA', (906, 253.6), (958, 251.6), 12.0, M['whd']), ('RAPTOR LINE', (1040, 259.6), (1083, 257), 6.0, M['whd']), ('SEALED DRIVE TUBE - DO NOT OPEN', (1100, 340), (1100.1, 340), 1, None)):
            if m: q = txs(t_, a_, b_, 46, s, m, h_, 1.15); (p.append(drape(q, T, s, .5)) if q else None)
        q = conf([(892, 248.6), (906, 248.2), (900, 262)], T, s, .22, M['whd'], 6, .1); p.append(q)
        for u, v in ((1000, 246), (1060, 244)): sr2(p, u, v, T, s, 1.7)
    p.append(lx(0, 0, [(x0, 0), (x0, 41), (x1, 41), (x1, 0)], H, 48))
    return J('Tube', [q for q in p if q])
def build_tail():                                                                           # flared eight-sided blast cap
    B, G, D, K, H, A = M['blu'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2']; p = []; a, c = 73.5, 30.4; X = lambda u: V3(u, 290, a)[0]; xa, xb, xc, xd, xe, xf_ = V3(1217, 300, 65)[0] + 4, X(1236), X(1275), X(1277), X(1284), X(1296); O_ = oct_(a, c)
    p.append(bevel(xl(O_, [(xa, .885, .885, 0), (xb, 1, 1, 0), (xc, 1, 1, 0)], B), .8, 1, 10)); p.append(xprism(oct_(a - 2.6, c - 1), xc + 2, xd - 2, K)); o = xl(O_, [(xd, .985, .985, 0), (xe, .985, .985, 0), (xf_, .93, .93, 0)], G); o = cut(o, xprism(oct_(58, 24), xf_ - 20, xe + 2, G)); p.append(bevel(tidy(o), 1.0, 1, 12)); o = xprism(oct_(a - .4, c - .2), xd - .2, xe, D); p.append(o)
    o = xprism(oct_(58.4, 24.2), xe + 1, xf_ + 3, D); o = cut(o, xprism(oct_(54, 22.4), xe - 4, xf_ - 20, D)); p.append(o); p.append(lx(0, 0, [(xe - 1, 0), (xe - 1, 54), (xe - 3, 54), (xe - 3, 0)], H, 64))
    for r in (46, 34, 22): p.append(lx(0, 0, [(xe - 2, r), (xe - 9, r - 2), (xe - 9, r - 5), (xe - 2, r - 3), (xe - 2, r)], A if r == 34 else D, 64))
    for i in range(4): q = xprism([(-1.4, 6), (1.4, 6), (1.4, 53), (-1.4, 53)], xe - 2, xe - 7, D); p.append(rotx(q, 45 + 90 * i, 0))
    for s in (1, -1):
        for v in (270, 310): p.append(disc(1262, v, a + .1, 1.9, .8, s, K, 24)); p.append(disc(1262, v, a + .3, 1.1, .8, s, A, 6))
        p.append(txs('BACKBLAST', (1243, 290.4), (1268, 290), a, s, M['whd'], 4.0, .9))
    return J('Tail', [q for q in p if q])
def build_receiver():                                                                       # grey lower housing, blue eagle slab, safety, lettering
    B, BD, G, D, K, W_, A, H = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['whd'], M['stl2'], M['drk']; p = []
    q = plate([(735, 404), (800, 393), (878, 381), (938, 370), (936, 378), (930, 388), (912, 402), (900, 411), (880, 414.6), (824, 424), (746, 431), (738, 414)], 30, 30, -1, G, 2.4); p += q; T = tree(q[0]); p += plate([(740, 392), (880, 366), (1060, 350), (1060, 362), (940, 376), (880, 384), (742, 408)], 22, 22, -1, D, 1.2)
    SB = [(697, 438.6), (822, 422), (824.6, 426), (823.4, 470), (818, 473), (745, 484.6), (742, 483)]; q = plate(SB, 25, 25, -1, B, 3.0); p += q; TB = tree(q[0]); p += plate([(684, 442), (700, 440), (746, 486), (820, 474), (818, 481), (806, 484), (738, 493), (730, 489)], 20, 21, -1, BD, 2.0)
    for s in (1, -1):
        p += bird((752, 459), 1.0, TB, s, W_); p.append(txs('EYRIE//DEFENSE', (771, 438), (817, 431.6), 25, s, W_, 5.0, .9))
        for u, v in ((811.4, 459.6), (819, 458.2), (811.4, 468.6), (819, 467.4)): p.append(disc(u, v, 25.1, 1.5, .5, s, H, 16))
        p.append(txs('KEEP CLEAR OF', (850, 391.4), (889, 385.4), 30, s, W_, 6.0, .9)); p.append(txs('REAR BLAST', (850, 400.6), (882, 396), 30, s, W_, 6.0, .9))
        p.append(pl([(834, 392), (850, 389.6), (850, 394), (834, 396.6)], 30, .3, .05, M['rim'], s, .1))
        p.append(pl(pill((904, 394), (904, 398), 4.0), 30, 1.4, .3, H, s, .6)); p.append(pl([(913, 392), (918, 386), (932, 384.4), (932, 390), (924, 396), (916, 401), (912, 399)], 30.6, 3.4, .7, G, s, .6)); p.append(disc(921, 392, 31.2, 2.4, 1, s, A, 20)); p.append(txs('S F', (923, 389.6), (931, 388.4), 30.7, s, W_, 3.2, 1)); sr2(p, 770, 412, T, s, 1.9); sr2(p, 886, 407, T, s, 1.7); sr2(p, 708, 443, TB, s, 1.7); sr2(p, 810, 440 + 8, TB, s, 1.7) if 0 else None
        addp(p, lnC(T, [(744, 420), (824, 408), (866, 402), (900, 404)], s, K, .5, .1, 4))
    return J('Receiver', [q for q in p if q])
FHO = [(404, 481.6), (408, 476), (434, 462.4), (440, 460), (474, 456), (476, 440), (600, 428), (640, 427), (640, 441), (620, 447), (600, 458.6), (556, 492), (553, 500), (562, 526.6), (597, 537), (643.6, 626), (640, 630), (634, 625), (609.4, 648.6), (611, 657), (605, 668.6), (590, 681), (586, 682), (584, 672), (592, 655), (592, 640), (578, 600), (556, 553), (545, 530), (536, 505), (505, 483), (470, 481), (436, 501.6), (400, 538.6), (397, 540)]
def pad(P, hw, m, r, Y=13): o = yprism(tri(mx(P, Y)), -hw, hw, m); return bevel(tidy(o), r, 4, 30)
def hpad(P, hw, d, m, k=0, n=18):                                                           # pad with a half-round nose: points = (u, v) on the side wall or (u, v, dx, dz) on the nose centre line
    Q = []
    for q in P: x, z = CAM.at_y(q[0], q[1], hw if len(q) == 2 else 0)[:2]; Q.append((x, z, *(q[2:] if len(q) > 2 else (0, 0))))
    cx, cz = sum(q[0] for q in Q) / len(Q), sum(q[1] for q in Q) / len(Q); ST = [(math.sin(a), 1 - math.cos(a)) for a in [-math.pi / 2 + math.pi * i / n for i in range(n + 1)]]; V = []
    for sy, e in ST:
        for x, z, dx, dz in Q: x1, z1 = x + dx * d * e, z + dz * d * e; r = math.hypot(x1 - cx, z1 - cz); f = 1 + k / r - (.9 / r if abs(sy) > .999 else 0); V.append(tuple(at3(cx + (x1 - cx) * f, sy * (hw - (0 if k <= 0 else 1.2)), cz + (z1 - cz) * f)))
    N = len(Q); F = [(a * N + i, a * N + (i + 1) % N, (a + 1) * N + (i + 1) % N, (a + 1) * N + i) for a in range(n) for i in range(N)] + [tuple(range(N))[::-1], tuple(range(n * N, (n + 1) * N))]
    o = mat(_mesh('hp', V, F, m), m); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(o.data); b.free(); return o
N1 = (-.87, .48)
TPR = [(438, 502), (457, 482.4), (480, 478.8), (503, 475.4), (536, 489), (540.4, 503), (529.4, 529.6), (516, 539, -.2, 0), (504, 536.4, -1, 0), (503, 522, -.96, .2), (497, 510, -.8, .6), (486, 501, -.4, .9), (472, 498.6, 0, 1), (455, 500.4, 0, .6)]
GPR = [(549, 547), (576.6, 550), (599.6, 590), (591, 654.6), (579.6, 665), (577, 667), (559, 667, -.4, 0), (554, 660, -.8, 0), (554, 632, -.95, .05), (547, 616, -1, .1), (526, 580, -1, .1), (508, 550, -.9, .05)]
RPR = [(905, 474), (928.6, 474.8), (951, 525), (944, 552.6), (930, 562), (918, 562, -.3, 0), (912, 548, -.95, 0), (906, 537, -1, .1), (876, 475.6, -1, .1)]
L1P = [(541, 504), (557, 520), (549, 547), (538, 556.6), (508, 551, -.9, 0), (504, 537, -.9, 0), (513, 535, -.4, 0), (535, 530)]
L2P = [(584, 663), (592, 655), (611, 652), (604, 669), (592, 682), (583, 686.6), (563, 686, -.3, 0), (555, 679, -.7, 0), (552.6, 668, -.8, 0), (552.6, 660, -.8, 0)]
L3P = [(945, 553), (962, 566), (950, 586), (932, 594), (918, 588, -.4, 0), (913, 577, -.9, 0), (914, 560, -.9, 0)]
def build_frame():                                                                          # front handle frame: blue skeleton, grey ring guard, open trough in the nose
    B, BD, G, D, K, H, A, W_ = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd']; p = []
    o = yprism(tri(mx(FHO, 14)), -14.6, 14.6, B); TR = [(396, 492), (410, 486), (438, 471), (474, 466), (474, 440), (380, 440), (386, 480)]; o = cut(o, yprism(tri(mx(TR, 14)), -10.6, 10.6, H)); p.append(bevel(tidy(o), 1.5, 1, 28))
    p.append(hpad(L1P, 14.9, 13, B)); p.append(hpad(L2P, 14.9, 13, B)); GH = [(600, 461), (690, 450.6), (708, 470), (706, 502), (700, 516), (652, 574), (642, 573), (615, 537), (590, 512), (583.4, 500), (584, 483)]
    GO = [(612, 428), (690, 421), (706, 452), (742, 488), (800, 481), (800, 497), (748, 505), (736, 510.6), (720, 528), (690, 565), (680, 572), (655, 598), (650.6, 606), (650, 618), (645, 625), (641, 624), (597, 538), (562, 527.4), (553.4, 500), (556.6, 492)]; q = plate(GO, 10, 10.4, -1, G, 3.2, holes_=(GH,)); p += q; T = tree(q[0])
    q = plate([(594, 455), (694, 443), (718, 468), (716, 505), (708, 522), (652, 586), (636, 582), (609, 540), (585, 515), (577, 500), (578, 480)], 10.4, 12, -1, G, 2.2, holes_=(GH,)); p += q
    a, c = V3(404.4, 482, 14.6), V3(398.6, 539, 14.6); fx = lambda t, y, e=0: (a[0] + (c[0] - a[0]) * t + e, y, a[2] + (c[2] - a[2]) * t)
    OQ = [fx(t_, y, .8) for t_, y in ((.0, 15.6), (.72, 15.6), (1.0, 11), (1.0, -11), (.72, -15.6), (.0, -15.6))]; IQ = [fx(t_, y, .8) for t_, y in ((.08, 11), (.66, 11), (.86, 8), (.86, -8), (.66, -11), (.08, -11))]
    p += shell(OQ + IQ, [[i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i] for i in range(6)], BD, 4.0, .8, s=(1,), ax=(0, 0, 1)); p += shell([(q[0] - 1.8, q[1] * .97, q[2]) for q in IQ], [list(range(6))], M['nav'], 1.6, .4, s=(1,), ax=(0, 0, 1))
    p.append(xprism([(-10.4, a[2] - 14), (10.4, a[2] - 14), (10.4, a[2] - 17), (-10.4, a[2] - 17)], a[0] - 4, a[0] - 50, D))
    T0_ = tree(p[0])
    for s in (1, -1):
        q = band([(518, 456.4), (573, 449.6), (573, 462.6), (520, 470)], 12, 16.2, K, s); p.append(fin(q, .6)); q = band([(520, 458.4), (571, 451.6), (571, 461), (521, 468.4)], 14, 17.4, G, s); p.append(bevel(q, .7, 1, 28)); p.append(disc(563, 459.4, 17.6, 2.0, 1, s, A, 20)); p.append(disc(563, 459.4, 18.2, 1.0, .6, s, K, 6)); p.append(pl([(521, 459.4), (531, 458.2), (531, 466.6), (522, 467.8)], 17.4, .4, .1, D, s, .2)); p.append(pl([(534, 457.4), (558, 454), (558, 455.2), (534, 458.6)], 17.4, .3, .05, M['rim'], s, .1)); p.append(txs('LOCK', (536, 463.6), (548, 462), 17.5, s, W_, 2.8, .9))
        q = band([(634, 626), (640, 631), (612, 659), (609.6, 650)], 11, 16.4, K, s); p.append(bevel(q, .5, 1, 28)); q = band([(635, 628.4), (638.4, 631), (612.6, 656.4), (611, 651)], 13, 17.4, G, s); p.append(bevel(q, .6, 1, 28))
        q = band([(716, 521.4), (720, 526), (698, 555), (693, 554)], 7, 12.8, G, s); p.append(bevel(q, .8, 1, 28)); p.append(pl([(714.6, 526), (717, 528.6), (696, 553.6), (694.6, 552.6)], 12.8, .3, .05, H, s, .1))
        for u, v in ((424, 484), (546, 480 - 8), (548, 520), (584, 540), (604, 566), (600, 640)): sr2(p, u, v, T0_, s, 1.6)
        for u, v in ((574, 494), (640, 588), (770, 491)): sr2(p, u, v, T, s, 1.6)
        p.append(txs('HOLD HERE', (460, 467), (488, 464), 15, s, W_, 3.4, .9))
    return J('Frame', [q for q in p if q])
def build_grip():                                                                           # rounded rubber pads: front handle, finger hook, pistol grip
    R_, K = M['rub'], M['blk']; p = []
    for P, hw, d in ((TPR, 15.6, 12), (GPR, 15.6, 14), (RPR, 11.4, 11)): p.append(hpad(P, hw, d, R_))
    return J('Grip', [q for q in p if q])
def build_stock():                                                                          # rear skeleton: blue frame, trigger bow, knuckle guard, grey window liner
    B, BD, G, D, K, H, A, W_, R_ = M['blu'], M['bld'], M['gry'], M['gud'], M['blk'], M['drk'], M['stl2'], M['whd'], M['rub']; p = []
    WO = [(932, 396), (940, 386), (1048, 374), (1052.6, 380), (1051.4, 437), (1040, 452), (992, 511), (982, 518), (968, 516), (962, 507), (945, 476), (930, 466), (923, 440), (923, 415)]; WH = [(935, 408), (946, 396), (1036, 384.6), (1038, 430), (984, 504), (970, 504), (958, 484), (943, 457.6), (932, 440), (930, 425)]; PG = None
    OUT = [(898, 409), (914, 401), (930, 388), (936, 378), (960, 371), (1062, 360), (1063, 366), (1058, 450), (1040, 474), (952, 590.6), (930, 606.6), (889, 617.4), (886, 614), (853, 553), (857, 539), (890.6, 599.6), (921, 592), (930, 584), (927, 575), (929, 560), (936, 520), (916, 474), (868, 473), (850, 478), (840, 480.6), (836.6, 487), (823, 473), (826, 461), (886, 461), (886, 410)]
    p += plate(OUT, 10, 10, -1, B, 1.5, holes_=(WO,)); T = tree(p[0]); p.append(hpad(L3P, 10.6, 9.6, B)); q = plate(WO, 10, 9.4, -1, G, .8, holes_=(WH,)); p += q; WM = 0 and [((a + c * 1.4) / 2.4, (b + d * 1.4) / 2.4) for (a, b), (c, d) in zip([(932, 402), (941, 393), (1046, 380), (1047, 434), (985, 511), (970, 510), (948, 474), (933, 462), (926.6, 440), (927, 418)], [(936, 408), (946, 399.6), (1010, 392), (1010, 426), (961, 488), (961, 488), (943, 457.6), (943, 457.6), (932, 440), (931, 425)])]
    q = plate([(929, 403), (940, 390.6), (1041, 378.4), (1044, 433), (987, 511), (967, 511), (950, 482), (934, 458), (925.6, 440), (925.6, 418)], 10, 10.2, -1, G, 2.4, holes_=(WH,)); p += q
    q = plate([(796, 428), (829, 423), (828.6, 460), (836, 480), (836.6, 490), (859, 539.6), (852, 553), (846, 552), (817, 500), (815, 486), (796, 486)], 10, 10.4, -1, G, 1.8); p += q; p.append(pad([(810, 496.6), (822, 499), (851, 549), (850, 555.6), (844, 555.6), (838, 549)], 10.2, R_, 3, 10))
    q = plate([(898, 411), (907, 413.6), (913, 432), (900, 460), (884, 462), (884, 414)], 10, 11.6, -1, B, 2.4); p += q
    for s in (1, -1):
        for P1, P2 in (([(1037, 467), (1040, 471), (1037, 478), (1021, 499), (1019, 486), (1030, 471)], [(1034, 470.6), (1036.6, 474), (1024, 495), (1021.6, 488)]), ([(978, 532), (983, 548), (960, 577), (956, 569)], [(977.6, 536), (980.4, 547), (961, 572.6), (958.4, 568)])):
            q = band(P1, 6, 11.0, K, s); p.append(bevel(q, .5, 1, 28)); q = band(P2, 8, 12.0, G, s); p.append(bevel(q, .7, 1, 28))
        p.append(pl([(962, 562), (979, 540), (980, 542), (963.4, 564)], 12, .3, .05, D, s, .1)); p.append(disc(975, 544.6, 12.1, 1.6, .6, s, A, 16)); p.append(pl(pill((977, 375), (1013, 370.6), 2.0), 10, .4, .1, W_, s, .2))
        for u, v in ((942, 380 - 1), (1056, 372), (1054, 446), (936, 480), (958, 530), (866, 602), (905, 605), (832, 471)): sr2(p, u, v, T, s, 1.6)
        p.append(txs('LOT 580', (985, 556 - 14), (1000, 523.6), 15, s, W_, 3.4, .9)) if 0 else None; p.append(pl([(1060, 372), (1062, 372), (1058, 446), (1056.6, 448)], 9, 1.6, .3, BD, s, .3)); addp(p, lnC(T, [(926, 384), (944, 379), (1054, 366.6)], s, BD, .5, .1, 4))
    return J('Stock', [q for q in p if q])
def build_trigger():
    K, D, A = M['blk'], M['gud'], M['stl2']; p = []; p += plate([(852.4, 418), (863, 416.6), (863.6, 432), (859, 446), (859, 461), (849, 461.4), (853.6, 446), (854, 432)], 5, 5.4, -1, K, 1.6); p += plate([(862, 417), (886, 413), (886, 462), (859, 461), (859.4, 446), (864, 432)], 9, 9, -1, D, 1.0)
    for i in range(3): x, z = CAM.at_y(854.6, 428 + i * 8, 0)[:2]; p.append(one([(x + .4, -4, z), (x + .4, 4, z)], .5, D, 6))
    for s in (1, -1): p += [pl([(867, 428), (878, 426.4), (878, 428), (867, 429.6)], 9, .4, .05, A, s, .1), pl([(867, 449), (878, 447.4), (878, 454), (867, 455)], 9, .4, .1, M['blk'], s, .2)]
    return J('Trigger', [q for q in p if q])
def build_sight():                                                                          # forked projector mount and the hexagonal targeting plate
    G, D, K, A, B, H, C = M['gry'], M['gud'], M['blk'], M['stl2'], M['blu'], M['drk'], M['cya']; p = []; YS = 46
    NP = [(741, 160), (745, 155), (787, 155), (799, 168), (864, 170), (867.6, 173), (867, 182), (801, 183), (797, 205), (764.4, 205), (764.4, 190), (741, 190)]; q = plate(NP, YS, YS, 33, G, 1.6); p += q; T = tree(q[0]); xs, zb = V3(741, 190, YS)[0], V3(780, 205, YS)[2]; xe = V3(797, 200, YS)[0]
    o = xprism([(-34, zb + 1), (34, zb + 1), (34, zb + 9), (-34, zb + 9)], xs - 18, xe + 1, D); p.append(bevel(o, .8, 1, 28)); xr = V3(866, 176, YS)[0]; z1 = V3(830, 184, YS)[2]; p.append(bevel(xprism([(-34, z1 - 1), (34, z1 - 1), (34, z1 + 4), (-34, z1 + 4)], xe + 6, xr + 2, D), .8, 1, 28)); xp = -432.4; zc = 139.4
    for i in range(5): x = xe - 4 - i * 14; p.append(bevel(xprism([(-30, z1 + 3), (30, z1 + 3), (26, z1 + 6.6), (-26, z1 + 6.6)], x, x - 7, G), .6, 1, 28))
    p.append(bevel(xprism([(-34, zb + 6), (34, zb + 6), (34, zb + 19), (28, zb + 23), (-28, zb + 23), (-34, zb + 19)], xs - 10, xs - 30, D), 1, 1, 28)); p.append(xprism([(-29, zb + 23.4), (29, zb + 23.4), (29, zb + 22), (-29, zb + 22)], xs - 12, xs - 16, C)) if 0 else None; GLW.append(xprism([(-28, zb + 23.6), (28, zb + 23.6), (28, zb + 22.4), (-28, zb + 22.4)], xs - 12, xs - 15, C)); p.append(bevel(xprism([(-34, 80), (34, 80), (34, zb + 2), (-34, zb + 2)], xs - 8, xe + 4, D), .8, 1, 28))
    for s in (1, -1):
        q = band([(744, 158), (749, 156.6), (749, 189), (744, 189)], 34, YS + .8, D, s); p.append(bevel(q, .5, 1, 28)); q = band([(772.6, 174), (795.6, 174), (795.6, 184.4), (772.6, 184.4)], 40, YS + .5, H, s); p.append(q); q = band([(775, 176), (793, 176), (793, 181.4), (775, 181.4)], 41, YS + 1.2, D, s); p.append(bevel(q, .5, 1, 28)); p.append(pl([(773, 182.6), (795.4, 182.6), (795.4, 184.6), (773, 184.6)], YS + .3, .5, .1, M['rim'], s, .1))
        p.append(rim([(752.4, 163), (756.6, 161.4), (760.6, 163), (760.6, 171), (756.6, 176), (752.4, 171), (752.4, 163)], YS + .2, s, M['rim'], .45)); p.append(pl([(754.4, 164.6), (758.6, 164.6), (758.6, 170), (756.6, 172.6), (754.4, 170)], YS, .4, .1, D, s, .1))
        q = band([(742, 191), (764, 191), (764, 204.6), (744, 204.6)], 30, YS - 5, K, s); p.append(bevel(q, .5, 1, 28)); q = band([(745, 193.6), (763, 193.6), (763, 199), (745, 199)], 32, YS - 4, A, s); p.append(bevel(q, .5, 1, 28)); p.append(disc(756, 197, YS - 3.8, 2.2, 1, s, K, 20)); p.append(disc(756, 197, YS - 3.4, 1.2, .8, s, A, 6))
        for u, v in ((782, 162), (806, 175), (858, 176), (788, 199)): sr2(p, u, v, T, s, 1.7)
        p.append(txs('RANGE HOLO', (814, 178.4), (846, 178.4), YS, s, M['whd'], 3.2, .9)); q = xprism([(s * 36, 112), (s * 44, 112), (s * 44, 100), (s * 36, 100)], xs + 1.6, xs - 2, K); p.append(q); GLW.append(xprism([(s * 38, 110), (s * 42, 110), (s * 42, 102), (s * 38, 102)], xs + 2.2, xs + 1, C)); GLW.append(one([(xp, s * 48.4, 118), (xs + 1, s * 41, 104)], .25, C, 5))
    PT = [(-48.4, 118), (-48.4, 160.6), (-40, 169.6), (40, 169.6), (48.4, 160.6), (48.4, 118), (40, 108.6), (-40, 108.6)]; GPN.append(xprism(PT, xp + .35, xp - .35, M['lens'])); L_ = lambda Q, r: [GLW.append(one([(xp, *a), (xp, *b)], r, C, 5)) for a, b in zip(Q, Q[1:])]; L_(PT + PT[:1], .42)
    lim = lambda y: 40 + 0 if abs(y) > 40 else 0
    for i in range(-11, 12):
        y = i * 4.2; e = max(0, abs(y) - 40) * 1.07; L_([(y, 108.8 + e), (y, 169.4 - e)], .07)
    for i in range(1, 11): z = zc - 30.4 + i * 5.53; e = max(0, z - 160.6, 118 - z) * .93; L_([(-48.2 + e, z), (48.2 - e, z)], .07)
    CR = [(21.4 * math.cos(i * math.pi / 32), zc + 21.4 * math.sin(i * math.pi / 32)) for i in range(65)]; L_(CR, .34)
    for g in (1, -1): L_([(g * 10, zc), (g * 46.6, zc)], .42); L_([(0, zc + g * 9), (0, zc + g * 29)], .42); L_([(g * 15, zc - 1.4), (g * 15, zc + 1.4)], .22); L_([(-1.4, zc + g * 15), (1.4, zc + g * 15)], .22)
    for i in range(3): L_([(-5 + i * .8, zc - 5 - i * 4), (-3 + i * .8, zc - 5 - i * 4)], .16); L_([(3 - i * .8, zc - 5 - i * 4), (5 - i * .8, zc - 5 - i * 4)], .16)
    GLW.append(lx(0, zc, [(xp + .7, 0), (xp + .7, .8), (xp - .2, .8), (xp - .2, 0)], C, 16)); OPX['x'] = xp; OPX['c'] = (0, zc)
    return J('Sight', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('msx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#234a99', '#1e428b', {'metal': 0.2, 'rough': 0.4, 'wear': '#8fb0dc', 'edge': 0.45, 'scratch': 0.25, 'dirt': 0.25, 'patch': 0.02, 'pits': 0.02}), ('bld', '#17295c', '#132350', {'metal': 0.25, 'rough': 0.45, 'wear': '#4f6fae', 'edge': 0.35, 'scratch': 0.2, 'dirt': 0.3, 'patch': 0}), ('blp', '#8d9cc4', '#8392bb', {'metal': 0.2, 'rough': 0.42, 'wear': '#d6def0', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.3, 'patch': 0.03}), ('nav', '#121d4c', '#0f1840', {'metal': 0.3, 'rough': 0.42, 'wear': '#33509a', 'edge': 0.3, 'scratch': 0.15, 'patch': 0, 'pits': 0}), ('gry', '#666c71', '#5c6267', {'metal': 0.35, 'rough': 0.45, 'wear': '#b9bec2', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.25}), ('gud', '#3b4046', '#32373c', {'metal': 0.35, 'rough': 0.5, 'wear': '#767b80', 'edge': 0.45, 'scratch': 0.28, 'dirt': 0.3}), ('blk', '#17191c', '#121416', {'metal': 0.3, 'rough': 0.5, 'wear': '#42464a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('slt', '#262d3a', '#202732', {'metal': 0.35, 'rough': 0.45, 'wear': '#5a6474', 'edge': 0.45}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.2}), ('stl2', '#7b7e82', '#6d7074', {'metal': 0.8, 'rough': 0.32, 'wear': '#b9bcbf'}), ('rub', '#3b4043', '#33383b', {'metal': 0.05, 'rough': 0.6, 'wear': '#4d5256', 'edge': 0.2, 'scratch': 0.1, 'patch': 0, 'pits': 0}), ('rbl', '#565c60', '#4d5357', {'metal': 0.05, 'rough': 0.66, 'wear': '#858b8f', 'edge': 0.3, 'patch': 0, 'pits': 0}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'wear': '#ffffff', 'edge': 0.3, 'scratch': 0.15, 'dirt': 0.12, 'patch': 0, 'pits': 0}), ('whd', '#f0f3f6', '#e8ecef', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b2b8bc', '#a5abaf', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4, 'dirt': 0.12}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100400 + i, **k)
    energy('cya', '#46dcff', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('msx_frs_gls', '#7fe6e6', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Collar', build_collar), ('Body', build_body), ('Conduit', build_conduit), ('Lower', build_lower), ('Coupler', build_coupler), ('Tube', build_tube), ('Tail', build_tail), ('Receiver', build_receiver), ('Frame', build_frame), ('Grip', build_grip), ('Stock', build_stock), ('Trigger', build_trigger), ('Sight', build_sight)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 915, 512, 0); pr('TRIG', 856, 436, 0); pr('FORE', 560, 596, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'MISSLE EAGLE', {}, {k_: v_ for k_, v_ in {'Trigger': at3(-600, 0, -88)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
