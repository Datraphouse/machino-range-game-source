# THE ONE THAT KNOCKS fusion rifle (game id tok, build id toq). Traced through its solved photo camera + turnaround sheet.
# Moving: Trigger, Mag (battery). Glow: GlowCyan (pink dots), Glow3 (violet coil), OpticGlass (screen text).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'toq_vp.py'\""))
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


def spring(x0, x1, z, r, n, w, m, k=16): N = int(n * k); return tubes([[(x0 + (x1 - x0) * i / N, r * math.cos(2 * math.pi * i / k), z + r * math.sin(2 * math.pi * i / k)) for i in range(N + 1)]], w, M[m], 6)
def ring(c, d, L, m, n=40):
    c = Vector(c); d = Vector(d).normalized(); e = Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0)); e = (e - d * e.dot(d)).normalized(); f = d.cross(e); L = L[:-1] if L[0] == L[-1] else L; k = len(L); V = [tuple(c + d * t + (e * math.cos(2 * math.pi * i / n) + f * math.sin(2 * math.pi * i / n)) * q) for t, q in L for i in range(n)]
    return mesh_('ring', V, [(j * n + i, j * n + (i + 1) % n, ((j + 1) % k) * n + (i + 1) % n, ((j + 1) % k) * n + i) for j in range(k) for i in range(n)], M[m] if isinstance(m, str) else m)
def tmp_(o): t = tree(o); bpy.data.objects.remove(o); return t
BOTH = (1, -1)
def on(p, T, P, w, m, h=.25, k=4, S=BOTH): [poly_(p, T, [tuple(q) for q in P], s, M[m], w, h, k) for s in S]
def onc(p, T, P, w, m, h=.25, n=4, S=BOTH): on(p, T, cr_(P, n), w, m, h, 4, S)
def flat_(p, P, Y, y0, y1, m, b=1.0, r=0, S=BOTH, c=0):
    Q = mx(cr_(P, c, 1) if c else P, Y); Q = rcm(Q, r) if r else Q
    for s in S: p.append(rnd(yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), M[m]), b))
def solid(P, Y, w, m, b=1.2, r=0, c=0, segs=1): Q = mx(cr_(P, c, 1) if c else P, Y); Q = rcm(Q, r) if r else Q; return bevel(tidy(yp(Q, -w, w, M[m])), b, segs, 24)
def disk(p, u, v, Y, L, m, n=36, S=BOTH): x, z = q2(u, v, Y); p += [rl((ring if L[0] == L[-1] else axl)((x, s * Y, z), (0, s, 0), L, M[m], n)) for s in S]
def hole(u, v, Y, r, d, m='gkk', S=BOTH, n=28): x, z = q2(u, v, Y); return [axl((x, s * (Y - d), z), (0, s, 0), [(0, 0), (0, r), (d + 30, r), (d + 30, 0)], M[m], n) for s in S]
def stad(u0, v0, u1, v1, r, n=8):                                                                          # rounded slot outline between two photo points, r in px
    a = math.atan2(v1 - v0, u1 - u0); return [(u0 + r * math.cos(a + math.pi / 2 + math.pi * i / n), v0 + r * math.sin(a + math.pi / 2 + math.pi * i / n)) for i in range(n + 1)] + [(u1 + r * math.cos(a - math.pi / 2 + math.pi * i / n), v1 + r * math.sin(a - math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
def secx(H, x0, x1, m, b=0): o = xprism(sec2(H), min(x0, x1), max(x0, x1), M[m]); return bevel(tidy(o), b, 1, 24) if b else o
def lft(ST, m):                                                                                            # facetted loft: stations (x, [(y, z) right half from crown to keel])
    n = len(ST[0][1]) * 2; V, F = [], []
    for x, H in ST: V += [(x, y, z) for y, z in H] + [(x, -y, z) for y, z in H[::-1]]
    L = len(ST); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(L - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((L - 1) * n + j for j in range(n))]; return mesh_('lft', V, F, M[m])
GO = 'ggo'
def text2(p, t, u0, v0, u1, v1, Y, h, m=GO): a, b = q2(u0, v0, Y), q2(u1, v1, Y); wside(p, t, a[0], b[0], (a[1] + b[1]) / 2, Y - .1, h, m)
def rings(cx, cz, r, x, n=40): return [(x, r * math.cos(2 * math.pi * i / n), cz + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]

_rf = random.Random(41)
def fil(p, T, P, w=.42, rmax=15, rmin=3.2, m='ggo', h=.22, n=60, S=BOTH, keep=1.2):                          # scrollwork that fills a traced area: packed spirals, each with a curled leaf
    U = [a for a, _ in P]; V_ = [b for _, b in P]; E = list(zip(P, P[1:] + P[:1])); C = []
    def dE(u, v): return min(math.hypot(u - a - max(0, min(1, ((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9))) * (c - a), v - b - max(0, min(1, ((u - a) * (c - a) + (v - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2 + 1e-9))) * (d - b)) for (a, b), (c, d) in E)
    K = [(u, v, dE(u, v)) for u, v in ((_rf.uniform(min(U), max(U)), _rf.uniform(min(V_), max(V_))) for _ in range(900)) if inpoly(P, u, v)]
    while len(C) < n and K:
        b = max(K, key=lambda q: min([q[2] - keep] + [math.hypot(q[0] - c[0], q[1] - c[1]) - c[2] for c in C])); r = min([b[2] - keep, rmax] + [math.hypot(b[0] - c[0], b[1] - c[1]) - c[2] for c in C])
        if r < rmin: break
        C.append((b[0], b[1], r)); K.remove(b)
    for i, (u, v, r) in enumerate(C):
        o = min((q for q in C if q[:2] != (u, v)), key=lambda q: math.hypot(q[0] - u, q[1] - v) - q[2], default=(u + 1, v, 0)); a = math.atan2(o[1] - v, o[0] - u); d = 1 if i % 2 else -1; L = spir((u, v), r * .95, a, 1.35, d, 13 if r > 6 else 9, .16); on(p, T, L, w, m, h, 3, S)
        if r > 6: b = a + d * 2.2; q = r * .7; on(p, T, [(u + q * math.cos(b), v + q * math.sin(b)), (u + q * .55 * math.cos(b + .5 * d), v + q * .55 * math.sin(b + .5 * d)), (u + q * .2 * math.cos(b + 1.5 * d), v + q * .2 * math.sin(b + 1.5 * d))], w * .9, m, h, 3, S)
    return C
def qm(P): return [q2(u, v, y) for u, v, y in P]
YB = 26.0; YR = 26.0; YG = 16.0
def fB(z): return math.sqrt(max(1.0, YB ** 2 - (z - 12.5) ** 2)) if z > 12.5 else (YB if z > -40 else YB - (-40 - z) * .55)
def gradx(n, st):                                                                                           # colour runs along the bore: [(x mm, hex)]
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; O_ = Vector(at3(0, 0, 0)); e = Vector(at3(1, 0, 0)) - O_; ge = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Position'], d.inputs[0]); w = e / e.length_squared / ks; d.inputs[1].default_value = tuple(w); o0 = O_.dot(e) / e.length_squared
    st = sorted(st); a, b = st[0][0], st[-1][0]; mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = o0 + a; mr.inputs['From Max'].default_value = o0 + b; nt.links.new(d.outputs['Value'], mr.inputs['Value']); cr = N('ShaderNodeValToRGB'); el_ = cr.color_ramp.elements
    while len(el_) < len(st): el_.new(.5)
    for _ in (0, 1):
        for e_, (x, c) in zip(el_, st): e_.position = (x - a) / (b - a); e_.color = (*[(int(c[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    nt.links.new(mr.outputs[0], cr.inputs[0]); bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(cr.outputs[0], mu.inputs[0]); nt.links.new(bc.links[0].from_socket, mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
def q3(u, v, y): x, z = q2(u, v, y); return (x, y, z)
def hm(P, m, b=0): Q = [q3(*q) for q in P]; o = hull3(Q + [(x, -y, z) for x, y, z in Q], M[m]); return bevel(tidy(o), b, 1, 20) if b else o
def rsf(P, f, off=0):
    o = []
    for u, v in P:
        y = 18.
        for _ in range(50): x, z = q2(u, v, y); y = .5 * y + .5 * (f(z) + off)
        o.append((x, z))
    return o
ZZ = [-52, -46, -40, -20, 0, 12.5] + [12.5 + 23.6 * math.sin(a) for a in np.linspace(.12, 1.42, 12)]
def skin(p, P, m, h=.8, d=1.6, f=None, b=.25, c=0, S=BOTH, holes=()):                                         # plate that hugs the round-topped body wall
    f = f or fB; Q = rsf(cr_(P, c, 1) if c else P, f, h); X = [x for x, _ in Q]
    for s in S:
        q = xprism([(s * (f(z) + h), z) for z in ZZ] + [(s * (f(z) - d), z) for z in ZZ[::-1]], min(X) - 4, max(X) + 4, M[m]); q = cut(q, yp(Q, -90, 90, M[m]), op='INTERSECT')
        if holes: q = cut(q, *[yp(rsf(k, f, h), -90, 90, M[m]) for k in holes])
        p.append(bev(q, b) if b else q)
def fw(z): return YB
def textS(p, t, a, b, Y, h, m):                                                                             # lettering along a sloping line, readable on each flank
    A_, B_ = np.array(q2(*a, Y)), np.array(q2(*b, Y)); d = (B_ - A_); L_ = np.linalg.norm(d); d = d / L_; c = (A_ + B_) / 2; n = np.array([-d[1], d[0]]); n = n if n[1] > 0 else -n
    for s in BOTH:
        r_ = (s * d[0], 0, s * d[1]); o = wt(t, (c[0], s * Y, c[1]), r_, (n[0], 0, n[1]), h, M[m], .22); xs = [_RV(o.matrix_world @ v.co) for v in o.data.vertices]; pr_ = [v[0] * d[0] + v[2] * d[1] for v in xs]; w = max(pr_) - min(pr_); bpy.data.objects.remove(o); p.append(wt(t, (c[0], s * Y, c[1]), r_, (n[0], 0, n[1]), h, M[m], .22, L_ / w))
def pill(Q, w, R, m, n=4, rc=None, sm=3):                                                                         # outline (mm) with rolled edges: every point slides inward until it would meet the far side (medial axis), so corners never fold
    Q = [tuple(q) for q in Q]; Q = [q for i, q in enumerate(Q) if math.dist(q, Q[i - 1]) > .35]; Q = rcm(Q, rc or R + .6) if rc != 0 else Q; A2 = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(Q, Q[1:] + Q[:1])); Q = Q if A2 > 0 else Q[::-1]
    C = np.array(Q + Q[:1], float); L = np.r_[0, np.cumsum(np.hypot(*(C[1:] - C[:-1]).T))]; k = max(12, int(L[-1] / 1.3)); t = np.arange(k) * L[-1] / k; P = np.c_[np.interp(t, L, C[:, 0]), np.interp(t, L, C[:, 1])]
    d = np.roll(P, -1, 0) - np.roll(P, 1, 0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; N_ = np.c_[-d[:, 1], d[:, 0]]; D = np.full(k, 1e9)
    for i in range(k):
        v = P - P[i]; h = v @ N_[i]; ok = h > 1e-3; D[i] = (min(1e9, ((v[ok] ** 2).sum(1) / (2 * h[ok])).min()) if ok.any() else 1e9) * .97
    D = np.minimum(D, R + 2); D = np.min([np.roll(D, q) for q in range(-sm, sm + 1)], 0); D = np.mean([np.roll(D, q) for q in range(-sm, sm + 1)], 0)
    X = np.c_[P, D * .4, N_ * R * .5]; keep = {0, k // 2}; st = [(0, k // 2), (k // 2, k)]                                       # thin out collinear points: dense straight runs make sliver caps that shade as specks
    while st:
        a, b = st.pop()
        if b - a < 2: continue
        A_, B_ = X[a], X[b % k]; u = B_ - A_; q = X[a + 1:b] - A_; h = q - np.outer(np.clip(q @ u / (u @ u + 1e-12), 0, 1), u); h = np.linalg.norm(h, axis=1); i = int(h.argmax())
        if h[i] > .07: i += a + 1; keep.add(i); st += [(a, i), (i, b)]
    ix = sorted(keep); P, N_, D, k = P[ix], N_[ix], D[ix], len(ix)
    T_ = [(w - R + R * math.sin(a), R * (1 - math.cos(a))) for a in np.linspace(0, math.pi / 2, n + 1)]; T_ = [(-y, e) for y, e in T_[::-1]] + T_
    V_ = [(*(P[i] + N_[i] * min(e, D[i])), y) for y, e in T_ for i in range(k)]; V_ = [(a, y, b) for a, b, y in V_]
    F = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(len(T_) - 1) for i in range(k)] + [tuple(range(k))[::-1], tuple((len(T_) - 1) * k + i for i in range(k))]
    o = mesh_('pill', V_, F, M[m]); b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.remove_doubles(b_, verts=b_.verts, dist=.03); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(o.data); b_.free(); return o
def line3(L, r, m, y=-7.0): return tubes([[q3(u, v, y) for u, v in L]], r, M[m], 4)

def scoop(c, s):                                                                                            # long palm hollow, tilted up toward the rear
    ca, sa = math.cos(2.62), math.sin(2.62); P = []
    for i in range(9):
        t = i / 8 * math.pi / 2
        for j in range(36): f = j / 36 * 2 * math.pi; e = (20 * math.sin(t) * math.cos(f), 13.5 * math.sin(t) * math.sin(f)); P.append((c[0] + e[0] * ca - e[1] * sa, s * (YG + 6.1 - 5.9 * math.cos(t)), c[1] + e[0] * sa + e[1] * ca))
    return rl(hull3(P, M['bbl']))
def sector(x0, x1, zc, r0, r1, a0, a1, m, n=9):                                                            # ring sector, angle measured from +y up
    V, F = [], []; k = n + 1
    for x in (x0, x1):
        for r in (r0, r1): V += [(x, r * math.cos(a0 + (a1 - a0) * i / n), zc + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(k)]
    f = lambda a, b, i: a * 2 * k + b * k + i
    for i in range(n): F += [(f(0, 0, i), f(0, 0, i + 1), f(0, 1, i + 1), f(0, 1, i)), (f(1, 0, i), f(1, 1, i), f(1, 1, i + 1), f(1, 0, i + 1)), (f(0, 0, i), f(1, 0, i), f(1, 0, i + 1), f(0, 0, i + 1)), (f(0, 1, i), f(0, 1, i + 1), f(1, 1, i + 1), f(1, 1, i))]
    F += [(f(0, 0, 0), f(0, 1, 0), f(1, 1, 0), f(1, 0, 0)), (f(0, 0, n), f(1, 0, n), f(1, 1, n), f(0, 1, n))]; return mesh_('sector', V, F, M[m])
def grow(q, d):                                                                                              # push a closed photo outline outwards by d px
    cx, cy = sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q); return [(a + (a - cx) / (math.hypot(a - cx, b - cy) or 1) * d, b + (b - cy) / (math.hypot(a - cx, b - cy) or 1) * d) for a, b in q]
YB = 18.5; YR = 20.; YG = 13.
def storm(n, sc=.05):                                                                                       # violet lightning trapped behind glass, painted into the colour map
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; ks = 1. if ks == .001 else ks
    L = (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length; ge = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeVectorMath'); mp.operation = 'SCALE'; nt.links.new(ge.outputs['Position'], mp.inputs[0]); mp.inputs['Scale'].default_value = 1000. if L < .1 else (1000. if ks == 1. else 1.)
    def nz(s, d, ds, off): q = N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = s; q.inputs['Detail'].default_value = d; q.inputs['Distortion'].default_value = ds; a = N('ShaderNodeVectorMath'); a.inputs[1].default_value = off; nt.links.new(mp.outputs[0], a.inputs[0]); nt.links.new(a.outputs[0], q.inputs['Vector']); return q.outputs[0]
    def mt(op, a, b, c=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    A = nz(sc * .9, 4, 1.0, (3, 7, 1)); B = nz(sc * 1.5, 4, 1.3, (9, 2, 5)); ri = lambda x, w: mt('MAXIMUM', mt('SUBTRACT', 1., mt('MULTIPLY', mt('ABSOLUTE', mt('SUBTRACT', x, .5), None), w)), 0.)
    v = mt('ADD', mt('ADD', mt('MULTIPLY', ri(A, 16.), .55), mt('MULTIPLY', ri(B, 20.), .16)), mt('MULTIPLY', mt('SUBTRACT', nz(sc * .8, 2, .3, (1, 1, 8)), .3), 1.05)); cr = N('ShaderNodeValToRGB'); el_ = cr.color_ramp.elements; nt.links.new(v, cr.inputs[0]); st = [(0, '#1a0650'), (.22, '#4a18a8'), (.42, '#7a34e0'), (.62, '#b46cff'), (.82, '#ecb4ff'), (1, '#fff0ff')]
    while len(el_) < len(st): el_.new(.5)
    for _ in (0, 1):
        for e_, (x, c) in zip(el_, st): e_.position = x; e_.color = (*[(int(c[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    nt.links.new(cr.outputs[0], pb_.inputs['Base Color']); BAKE[m.name]['color'] = cr.outputs[0]
def X_(u, v, y): return q2(u, v, y)[0]
def ip(z, T):
    for (z0, y0), (z1, y1) in zip(T, T[1:]):
        if z0 >= z >= z1: return y0 + (y1 - y0) * (z0 - z) / (z0 - z1)
    return T[0][1] if z > T[0][0] else T[-1][1]
WF = [(62, 14.5), (45, 15), (32, 16.6), (27, 19.2), (12, 19.2), (-14, 19.2), (-21, 17), (-27, 13)]; fF = lambda z: ip(z, WF)     # front housing / receiver wall
WL = [(63.6, 9.2), (61.6, 12.2), (47, 19), (43, 19.3), (40.6, 17)]; fL = lambda z: ip(z, WL)                                         # sloping top slab
WC = [(20, 19), (17, 22), (12, 23), (-9, 23), (-17, 21.8), (-25, 18.6), (-32, 13.6), (-37, 8), (-40, 3), (-41, .1)]; fC = lambda z: ip(z, WC)
CI = lambda k, ou, ov, L: [(ou + x / k, ov + y / k) for x, y in L]
c1_ = lambda L: CI(3.75, 0, 180, L); c2_ = lambda L: CI(4.75, 420, 180, L); c3_ = lambda L: CI(4.167, 800, 130, L); c4_ = lambda L: CI(5., 990, 40, L); c5_ = lambda L: CI(3.65, 1180, 250, L); c6_ = lambda L: CI(7.89, 330, 260, L)
def bodyw(P, W, z0, z1, m): H = [(ip(z, W), z) for z in np.arange(z0, z1 + .01, 1.5)]; X = [x for x, _ in P]; return cut(xprism(sec2(H), min(X) - 2, max(X) + 2, M[m]), yp(P, -70, 70, M[m]), op='INTERSECT')
def strip_(T, L, w, h, m):                                                                                  # one continuous raised inlay laid on the real wall, triangular section
    H = [];
    for u, v in L:
        A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
        if q[0]: H.append((q[0], q[1] if q[1].dot(A_ - B_) > 0 else -q[1]))
    out = []; run = H[:1]
    for a, b in zip(H, H[1:]):
        if abs(a[0].y - b[0].y) > max(1.2, .9 * (a[0] - b[0]).length): out.append(run); run = [b]
        elif (a[0] - b[0]).length > .05: run.append(b)
    V = []; F = []
    for run in out + [run]:
        n = len(run)
        if n < 2: continue
        o_ = len(V)
        for i, (c, nn) in enumerate(run):
            d = (run[min(i + 1, n - 1)][0] - run[max(i - 1, 0)][0]).normalized(); s = nn.cross(d); s.normalize(); V += [c + s * w - nn * .14, c + nn * h, c - s * w - nn * .14]
        for i in range(n - 1): a = o_ + i * 3; F += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
        F += [(o_, o_ + 2, o_ + 1), (o_ + n * 3 - 3, o_ + n * 3 - 2, o_ + n * 3 - 1)]
    if not V: return []
    R_ = []
    for s in BOTH: R_.append(mat(_mesh('inl', [(x.x, s * x.y, x.z) for x in V], [f if s > 0 else f[::-1] for f in F], M[m]), M[m]))
    return R_
def on(p, T, P, w, m, h=.22, k=1, S=BOTH):
    Q = [];
    for a, b in zip(P, P[1:]): n = max(1, int(math.dist(a, b) / 9)); Q += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    p += strip_(T, Q + [P[-1]], w * 1.15, h, m)
def inl(p, T, L, r=.3, m='bgl', h=.2, n=3): p += strip_(T, cr_(L, n), r * 1.15, h, m)
def hatch(p, P, T, st, w, m, sl=.8, h=.22):
    U = [u for u, _ in P]; W = [v for _, v in P]
    for d in (1, -1):
        for c in np.arange(min(W) - 80, max(W) + 80, st):
            run = []
            for u in list(np.arange(min(U), max(U) + 1, 1.5)) + [1e6]:
                q = (u, c + d * (u - min(U)) * sl)
                if u < 1e5 and inpoly(P, *q): run.append(q)
                else:
                    if len(run) > 1: on(p, T, [run[0], run[-1]], w, m, h)
                    run = []
def octg(w, h, c, zc): return [(w, zc + h - c), (w - c, zc + h), (-w + c, zc + h), (-w, zc + h - c), (-w, zc - h + c), (-w + c, zc - h), (w - c, zc - h), (w, zc - h + c)]
def plasma(P, fy, seed, G, n=5, r=.55, S=BOTH):                                                              # storm behind glass: branching bolts that follow a wall, plus soft white-pink knots
    R = random.Random(seed); X = [x for x, _ in P]; Z = [z for _, z in P]; x0, x1, z0, z1 = min(X), max(X), min(Z), max(Z); T = []
    for k in range(n):
        x, z = R.uniform(x0, x1), R.uniform(z0, z1); d = R.choice((-1, 1)); L = []; st = max(1.6, (x1 - x0) / 26)
        for i in range(22):
            if inpoly(P, x, z): L.append((x, z))
            elif len(L) > 2: break
            else: L = []
            x += d * st * R.uniform(.5, 1.2); z += R.uniform(-1, 1) * st * .9 + (.5 * (z0 + z1) - z) * .12
        if len(L) > 2: T += [([(a, s * fy(b), b) for a, b in L], r * R.uniform(.5, 1.3)) for s in S]
    for L, w in T[::2] + T[1::2]: G.append(tubes([L], w * .55, M['vio'], 4))
def knots(*a, **k): pass
import mathutils
def rotx(o, a, zc):                                                                                         # turn about the cylinder axis
    c = Vector(at3(0, 0, zc)); d = (Vector(at3(1, 0, zc)) - c).normalized(); R = mathutils.Matrix.Translation(c) @ mathutils.Matrix.Rotation(a, 4, d) @ mathutils.Matrix.Translation(-c); o.data.transform(R); return o
def cyl_line(p, L, r, zc, w, m, n=4):                                                                       # line laid on a round tube, both flanks
    Q = []
    for u, v in cr_(L, n):
        y = r * .8
        for _ in range(40): x, z = q2(u, v, y); y = .5 * y + .5 * math.sqrt(max(.2, r * r - (z - zc) ** 2))
        Q.append((x, y, z))
    p.append(tubes([[(x, s * y, z) for x, y, z in Q] for s in BOTH], w, M[m], 4))
def screw_(p, u, v, Y, r): disk(p, u, v, Y, [(-1.2, 0), (-1.2, r), (.3, r), (.3, r * .82), (0, r * .78), (0, 0)], 'bsl', 32); disk(p, u, v, Y, [(0, 0), (0, r * .74), (.35, r * .66), (.35, 0)], 'bkk', 32); disk(p, u, v, Y + .3, [(0, 0), (0, r * .34), (.12, r * .34), (.12, 0)], 'bsl', 6)

_ax1 = axl
def axl(c, d, L, m, n=40): d = Vector(d).normalized(); return _ax1(c, tuple(d), L, m, n) if abs(d[0]) < .985 or abs(d[0]) > .99999 else _axl0(c, tuple(d), L, m, n)
SS = lambda L: [((246 - u) * 1.129, (136.5 - v) * 1.129) for u, v in L]                                      # dimensioned side sheet -> mm
Q_ = lambda L, Y: [q2(q[0], q[1], q[2] if len(q) > 2 else Y) for q in L]
def rmp(x, T):                                                                                              # smooth table look-up, x falling from muzzle to rear
    if x >= T[0][0]: return T[0][1]
    for (a, p), (b, q) in zip(T, T[1:]):
        if a >= x >= b: t = (a - x) / (a - b); return p + (q - p) * t
    return T[-1][1]
def burnt(n, st, amp=26, sc=.022, blot=.5):                                                                 # heat-stained metal: colour runs along the bore, pushed about by noise
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); o0 = Vector(at3(0, 0, 0)); d = Vector(at3(1, 0, 0)) - o0; L = d.length; d = d.normalized(); k = 1000. if L > .1 else 1.
    ge = N('ShaderNodeNewGeometry'); sc_ = N('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; nt.links.new(ge.outputs['Position'], sc_.inputs[0]); sc_.inputs['Scale'].default_value = k / L; sb = N('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; nt.links.new(sc_.outputs[0], sb.inputs[0]); sb.inputs[1].default_value = tuple(o0 / L)
    dt = N('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; nt.links.new(sb.outputs[0], dt.inputs[0]); dt.inputs[1].default_value = tuple(d)
    def nz(s, dd, ds): q = N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = s; q.inputs['Detail'].default_value = dd; q.inputs['Distortion'].default_value = ds; nt.links.new(sb.outputs[0], q.inputs['Vector']); return q.outputs[0]
    def mt(op, a, b, c=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: nt.links.new(v, q.inputs[i])
        return q.outputs[0]
    x0, x1 = st[0][0], st[-1][0]; v = mt('ADD', dt.outputs['Value'], mt('MULTIPLY', mt('SUBTRACT', nz(sc, 5, .6), .5), amp * 4.)); v = mt('DIVIDE', mt('SUBTRACT', v, float(x0)), float(x1 - x0)); v = mt('ADD', v, mt('MULTIPLY', mt('SUBTRACT', nz(sc * 5, 4, .4), .5), .02))
    cr = N('ShaderNodeValToRGB'); el_ = cr.color_ramp.elements; nt.links.new(v, cr.inputs[0]); S_ = [((x - x0) / (x1 - x0), c) for x, c in st]
    while len(el_) < len(S_): el_.new(.5)
    for _ in (0, 1):
        for e_, (x, c) in zip(el_, S_): e_.position = x; e_.color = (*[(int(c[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1)
    mx_ = N('ShaderNodeMixRGB'); mx_.blend_type = 'MULTIPLY'; mx_.inputs[0].default_value = blot; r2 = N('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position = .36; r2.color_ramp.elements[0].color = (.12, .11, .11, 1); r2.color_ramp.elements[1].position = .58; r2.color_ramp.elements[1].color = (1, 1, 1, 1); nt.links.new(nz(sc * 1.4, 5, .9), r2.inputs[0]); nt.links.new(cr.outputs[0], mx_.inputs[1]); nt.links.new(r2.outputs[0], mx_.inputs[2]); nt.links.new(mx_.outputs[0], pb_.inputs['Base Color']); BAKE[m.name]['color'] = mx_.outputs[0]
def skn(name, G_, m, th, closed=0):                                                                         # skin from a grid of rows (y,z sections at x) with real thickness th inward
    n = len(G_); k = len(G_[0]); A = np.array([[tuple(p) for p in r] for r in G_], float); dx = np.gradient(A, axis=0); ds = np.gradient(A, axis=1); N_ = np.cross(dx, ds); N_ /= np.linalg.norm(N_, axis=2)[..., None] + 1e-9
    c = A.mean(1)[:, None, :]; sg = np.sign((N_ * (A - c)).sum(2).mean()) or 1; B = A - N_ * sg * th; V = [tuple(at3(*p)) for p in A.reshape(-1, 3)] + [tuple(at3(*p)) for p in B.reshape(-1, 3)]; o_ = n * k; F = []
    for i in range(n - 1):
        for j in range(k - 1): a, b, c_, d = i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j; F += [(a, b, c_, d), (a + o_, d + o_, c_ + o_, b + o_)]
    for j in range(k - 1): F += [(j, j + o_, j + 1 + o_, j + 1), ((n - 1) * k + j, (n - 1) * k + j + 1, (n - 1) * k + j + 1 + o_, (n - 1) * k + j + o_)]
    for i in range(n - 1): F += [(i * k, (i + 1) * k, (i + 1) * k + o_, i * k + o_), (i * k + k - 1, i * k + k - 1 + o_, (i + 1) * k + k - 1 + o_, (i + 1) * k + k - 1)]
    o = mat(_mesh(name, V, F, M[m]), M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
def vst(T, L, W, h, m, S=BOTH):                                                                             # conforming strip, width W(t) along its length, both flanks
    n = max(3, int(sum(math.dist(a, b) for a, b in zip(L, L[1:])) / 3.2)); A = np.array(L, float); d = np.r_[0, np.cumsum(np.hypot(*(A[1:] - A[:-1]).T))]; H = []
    for t in np.linspace(0, 1, n):
        u, v = np.interp(t * d[-1], d, A[:, 0]), np.interp(t * d[-1], d, A[:, 1]); A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
        if q[0]: H.append((q[0], q[1] if q[1].dot(A_ - B_) > 0 else -q[1], W(t)))
    if len(H) < 3: return []
    V = []; F = []; k = 5
    for i, (c, nn, w) in enumerate(H):
        d_ = H[min(i + 1, len(H) - 1)][0] - H[max(i - 1, 0)][0]; nn = (H[max(i - 1, 0)][1] + nn + H[min(i + 1, len(H) - 1)][1]).normalized(); s = nn.cross(d_.normalized()); s.normalize(); up = Vector(at3(0, 0, 1)) - Vector(at3(0, 0, 0)); 
        for e in (1, .6, 0, -.6, -1):
            p0 = c + s * w * e; q = T.ray_cast(p0 + nn * 6, -nn, 14); g = q[0] if q[0] else p0; V.append(g + nn * (h * (1 - e * e * .9) - (.12 if abs(e) == 1 else 0)))
    for i in range(len(H) - 1): F += [(i * k + j, i * k + j + 1, i * k + k + j + 1, i * k + k + j) for j in range(k - 1)]
    return [mat(_mesh('vs', [(x.x, s * x.y, x.z) for x in V], [f if s > 0 else f[::-1] for f in F], M[m]), M[m]) for s in S]
def rim_(p, T, L, w, m):
    Q = []
    for u, v in L:
        A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
        if q[0]: Q.append(q[0])
    for s in BOTH: o = tubes([[(0, 0, 0), (1, 0, 0)]], w, M[m], 6); bpy.data.objects.remove(o)
    k_ = (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))); O = Vector(at3(0, 0, 0)); inv = lambda P: (P - O).dot(k_) / k_.length_squared
    J_ = Vector(at3(0, 1, 0)) - O; K_ = Vector(at3(0, 0, 1)) - O; P = [(inv(q), (q - O).dot(J_) / J_.length_squared, (q - O).dot(K_) / K_.length_squared) for q in Q]
    for s in BOTH: p.append(tubes([[(x, s * y, z) for x, y, z in P]], w, M[m], 8))
RT = 34.5
def cyp(u, v, r=RT):                                                                                        # point of the tube under a photo pixel (near side)
    y = r * .8
    for _ in range(60): x, z = q2(u, v, y); y = .5 * y + .5 * math.sqrt(max(.2, r * r - z * z))
    return x, y, z
def slot_(x0, x1, a, w, r0, r1, m, S=BOTH):                                                                 # radial stadium cutter / filler at angle a (0 = side, +90 = top)
    O = []
    for s in S:
        e = (0, s * math.cos(a), math.sin(a)); t = (0, -s * math.sin(a), math.cos(a)); P = [(x0 - w + w * math.cos(b), w * math.sin(b)) for b in np.linspace(-math.pi / 2, math.pi / 2, 7)] + [(x1 + w + w * math.cos(b), w * math.sin(b)) for b in np.linspace(math.pi / 2, 1.5 * math.pi, 7)]
        O.append(hull3([(x, e[1] * r + t[1] * h, e[2] * r + t[2] * h) for x, h in P for r in (r0, r1)], M[m]))
    return O
SL_ = [((960, 262), (1040, 257), 3.4, .55), ((992, 289), (1048, 284), 4.4, .8), ((984, 315), (1040, 309), 3.4, .5), ((1121, 279), (1168, 276), 4.2, .78), ((1225, 243), (1271, 240), 3.6, .6), ((1252, 268), (1280, 266), 4.0, .4), ((1225, 294), (1268, 289), 3.4, .85)]
def sld(p, P, Y, w, m, b=1.2, r=0, segs=1): Q = rcm(Q_(P, Y), r) if r else Q_(P, Y); p.append(bevel(tidy(yp(Q, -w, w, M[m])), b, segs, 24)); return p[-1]
def slb(p, P, Y, y0, y1, m, b=1., r=0, S=BOTH, segs=1, cuts=()):
    Q = rcm(Q_(P, Y), r) if r else Q_(P, Y)
    for s in S: o = yp(Q, min(s * y0, s * y1), max(s * y0, s * y1), M[m]); o = cut(o, *[yp(Q_(c, Y), -90, 90, M[m]) for c in cuts]) if cuts else o; p.append(bevel(tidy(o), b, segs, 24))
def rod(p, a, b, r, m, S=BOTH, n=16): A, B = q3(*a), q3(*b); L = math.dist(A, B); p += [rl(axl((A[0], s * A[1], A[2]), (B[0] - A[0], s * (B[1] - A[1]), B[2] - A[2]), [(0, 0), (0, r), (L, r), (L, 0)] if not isinstance(r, list) else [(t * L, q) for t, q in r], M[m], n)) for s in S]
def bolt_(p, u, v, Y, r, m='lst', S=BOTH):
    x, z = q2(u, v, Y); p += [rl(axl((x, s * Y, z), (0, s, 0), L, M[mm], n)) for s in S for L, mm, n in (([(-1, 0), (-1, r * 1.3), (.35, r * 1.3), (.35, r), (.1, r), (.1, 0)], 'kkk', 24), ([(0, 0), (0, r * .95), (.9, r * .9), (1.2, r * .7), (1.2, r * .42), (.6, r * .4), (.6, 0)], m, 24))]
def crv(P, C, Y, n=5):                                                                                     # traced outline, smooth between the points listed as corners
    P = [(q[0], q[1], q[2] if len(q) > 2 else Y) for q in P]; C = sorted(C); out = []
    for a, b in zip(C, C[1:] + [C[0] + len(P)]):
        run = [P[i % len(P)] for i in range(a, b + 1)]; out += [tuple(q) for q in (cr3(run, n, False) if len(run) > 2 else run)][:-1]
    return Q_(out, Y)
def boltn(p, T, u, v, r, m='lst'):
    c, n = hit2(T, u, v); p += [rl(axl((c[0], s * c[1], c[2]), (n[0], s * n[1], n[2]), L, M[k], 24)) for s in BOTH for L, k in (([(-1, 0), (-1, r * 1.3), (.35, r * 1.3), (.35, r), (.1, r), (.1, 0)], 'kkk'), ([(0, 0), (0, r * .95), (.8, r * .9), (1.1, r * .7), (1.1, r * .42), (.6, r * .4), (.6, 0)], m))]
def soft(o, vox=1.5, it=10, keep=.16):                                                                           # melt a hard loft into one smooth cast shape
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m.use_smooth_shade = True
    m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = it
    m = o.modifiers.new('d', 'DECIMATE'); m.ratio = keep
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); mt = list(o.data.materials); o.modifiers.clear(); o.data = me
    if not me.materials: [me.materials.append(k) for k in mt]
    for f in me.polygons: f.use_smooth = True; f.material_index = 0
    return o
def _bas(): O = Vector(at3(0, 0, 0)); return O, [Vector(at3(*e)) - O for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
def mm_(P): O, B = _bas(); d = P - O; return tuple(d.dot(b) / b.length_squared for b in B)
def ymap(o, f):
    O, B = _bas()
    for v in o.data.vertices: d = v.co - O; x, y, z = (d.dot(b) / b.length_squared for b in B); v.co = O + B[0] * x + B[1] * f(x, y, z) + B[2] * z
    return o
def hit2(T, u, v):
    A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized()); O, B = _bas(); n = q[1] if q[1].dot(A_ - B_) > 0 else -q[1]; n = np.array([n.dot(b) / b.length for b in B]); return np.array(mm_(q[0])), n
def pad_(p, T, P, m, h=1.2, S=BOTH, b=.3):                                                                # flat plate laid on whatever wall is under the photo outline
    H = [hit2(T, u, v) for u, v in P]; n = np.mean([k for _, k in H], 0); n /= np.linalg.norm(n)
    for s in S: o = hull3([(q[0], s * q[1], q[2]) for c, _ in H for q in (c - n * .8, c + n * h)], M[m]); p.append(bevel(tidy(o), b, 1, 24) if b else o)
def tab(x, T): return rmp(x, T)
CR = [(-350, 37.4), (-357, 44.6), (-364.5, 52.6), (-370, 54), (-391, 54.3), (-435, 54.5), (-450, 55.4), (-473, 59.4), (-496, 64.7), (-535, 70.6), (-567, 74.6), (-600, 73), (-640, 69), (-676, 65), (-721, 62), (-767, 54.8), (-814, 45), (-863, 37.3), (-913, 32.3), (-965, 28.6), (-980, 26.5), (-988, 22.5)]
def arch(x, w, zr, zc, e=1.75, k=44, dn=None):
    L = [(x, w * math.copysign(abs(math.cos(a)) ** (2 / e), math.cos(a)), zr + (zc - zr) * abs(math.sin(a)) ** (2 / e)) for a in np.linspace(0, math.pi, k)]; return ([(x, w, dn)] if dn is not None else []) + L + ([(x, -w, dn)] if dn is not None else [])
HWT = [(-350, 31), (-357, 32.4), (-364, 33), (-465, 33), (-493, 30.6), (-531, 26), (-571, 19), (-600, 15), (-640, 13)]; HRT = [(-350, 27), (-364, 27), (-408, 27.6), (-443, 31), (-465, 36), (-493, 47), (-531, 61.6), (-571, 70), (-600, 68.4), (-640, 64)]
def facet(x, w, zr, zc, cr=.62, sh=.34, n=7, it=2):                                                         # side wall, 45-degree shoulder, nearly flat crown; corners just softened
    h = zc - zr; Q = [(w, zr), (w, zr + sh * h), (w * cr, zc - .13 * h), (0, zc)]; H = []
    for a, b in zip(Q, Q[1:]): H += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    F = H + [(0, zc)] + [(-y, z) for y, z in H[::-1]]
    for _ in range(it): F = [F[0]] + [((a[0] + 2 * b[0] + c[0]) / 4, (a[1] + 2 * b[1] + c[1]) / 4) for a, b, c in zip(F, F[1:], F[2:])] + [F[-1]]
    return [(x, y, z) for y, z in F]
def hoodf(x, g=0): return facet(x, rmp(x, HWT) + g, rmp(x, HRT), rmp(x, CR) + g)
CZR = [(-460, 40.6), (-468, 42.2), (-516, 50.3), (-555, 56), (-612, 55.6), (-648, 53)]
def canf(x, g=0): return arch(x, 29.4 + g, rmp(x, CZR), rmp(x, CR) - 2 + g, 2.1)
SWT = [(-636, 28.4), (-700, 27.6), (-760, 25), (-830, 22), (-900, 19.6), (-960, 18.4), (-980, 17), (-988, 14.6)]
def shf(x, g=0): zc = rmp(x, CR) + g; w = rmp(x, SWT) + g; L = facet(x, w, min(26, zc - 14), zc, .58, .3); t = min(26, zc - 14); Z = [-12 + (t + 12) * i / 6 for i in range(6)]; return [(x, w, z) for z in Z] + L + [(x, -w, z) for z in Z[::-1]]
def conf(p, fn, xs, g, P, Y, m, th=1.2): p.append(rl(cut(skn('cf', [fn(x, g) for x in xs], m, th), yp(Q_(P, Y), -90, 90, M[m]), op='INTERSECT')))
AX = -1.2; RS = 22.8
def cy2(u, v, r=RS):
    y = r * .8
    for _ in range(60): x, z = q2(u, v, y); y = .5 * y + .5 * math.sqrt(max(.2, r * r - (z - AX) ** 2))
    return x, y, z
def ang_(u, v, r=RS): x, y, z = cy2(u, v, r); return x, math.atan2(z - AX, y)
def rslot(x0, x1, a, w, r0, r1, m, S=BOTH):
    O = slot_(x0, x1, a, w, r0, r1, m, S); dz = Vector(at3(0, 0, AX)) - Vector(at3(0, 0, 0)); [o.data.transform(mathutils.Matrix.Translation(dz)) for o in O]; return O
def screwz(p, c, d, r, m='lss'):
    p.append(rl(axl(c, d, [(0, 0), (0, r), (r * .4, r * .94), (r * .5, r * .7), (r * .5, 0)], M[m], 14))); p.append(rl(axl(c, d, [(r * .4, 0), (r * .4, r * .42), (r * .56, r * .4), (r * .56, 0)], M['kkk'], 6)))
def loftc(rows, m):
    k = len(rows[0]); V = [tuple(q) for r in rows for q in r]; n = len(rows); F = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k)] + [tuple(range(k))[::-1], tuple(range((n - 1) * k, n * k))]
    o = mesh_('lc', V, F, M[m]); import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def sup(w, zt, zb, e, k=40): zc, h = (zt + zb) / 2, (zt - zb) / 2; return [(w * math.copysign(abs(math.cos(a)) ** (2 / e), math.cos(a)), zc + h * math.copysign(abs(math.sin(a)) ** (2 / e), math.sin(a))) for a in np.linspace(0, 2 * math.pi, k, endpoint=False)]
px = lambda u, v, Y: q2(u, v, Y)[0]; pz = lambda u, v, Y: q2(u, v, Y)[1]
octs = lambda w, zt, zb, ct, cb: [(w - ct, zt), (w, zt - ct), (w, zb + cb), (w - cb, zb), (cb - w, zb), (-w, zb + cb), (-w, zt - ct), (ct - w, zt)]
def xp_(p, sec, x0, x1, m, b=1., segs=1): p.append(bevel(tidy(xprism(sec, min(x0, x1), max(x0, x1), M[m])), b, segs, 24)); return p[-1]
def dark(p, P, Y, d=.5, m='kkk', S=BOTH):
    for s in S: p.append(yp(Q_(P, Y), min(s * (Y - 1.2), s * (Y + d)), max(s * (Y - 1.2), s * (Y + d)), M[m]))
def txt(p, T, L, w=.55, m='gen'):
    R = random.Random(len(L) * 7 + int(L[0][0][0]))
    for (a, b), (c, d) in L:
        t = 0
        while t < .97: e = min(1, t + R.uniform(.05, .16)); on(p, T, [(a + (c - a) * t, b + (d - b) * t), (a + (c - a) * e, b + (d - b) * e)], w, m, .14); t = e + .035
tbl_ = lambda T: (lambda x: float(np.interp(-x, [-a for a, _ in T], [b for _, b in T])))                       # table along the bore, x listed from the nose back
def along(L, w):                                                                                            # photo line lying on a wall whose half width depends on x
    o = []
    for u, v in L:
        y = 10.
        for _ in range(60): x, z = q2(u, v, y); y = .5 * y + .5 * w(x)
        o.append((x, z))
    return sorted(o, reverse=True)
def runes(p, T, P0, P1, h0, h1, m='gen', w=.42, seed=3, st=1.0, H=.16):                                             # band of invented glyphs between two photo points, height h0 -> h1 px
    R = random.Random(seed); L = math.dist(P0, P1); d = ((P1[0] - P0[0]) / L, (P1[1] - P0[1]) / L); t = 0
    while t < L - 3:
        f = t / L; h = h0 + (h1 - h0) * f; g = h * R.uniform(.55, .95) * st; c = lambda a, b: (P0[0] + d[0] * (t + a * g), P0[1] + d[1] * (t + a * g) - h * b)
        K = R.choice([[[(0, 0), (0, 1), (1, 1)], [(.5, 0), (1, 0), (1, .6)]], [[(0, 1), (1, 1), (1, 0), (0, 0)], [(.3, .5), (1, .5)]], [[(0, 0), (.5, 1), (1, 0)], [(.5, 0), (.5, .5)]], [[(0, 0), (0, 1)], [(.4, 1), (.4, .3), (1, .3), (1, 1)]], [[(1, 1), (0, 1), (0, .5), (1, .5), (1, 0), (0, 0)]], [[(0, 1), (.5, .5), (0, 0)], [(.5, 1), (1, .5), (.5, 0)]], [[(0, 0), (0, 1), (.9, 1), (.9, .4), (.4, .4), (.4, .7)]]])
        for q in K: on(p, T, [c(a, b) for a, b in q], w, m, H)
        t += g + h * .32
def maze(p, T, P, st, w=.4, m='gen', seed=1, h=.18):                                                      # dense engraved labyrinth: quarter arcs and short bars on a small grid
    R = random.Random(seed); U = [a for a, _ in P]; V_ = [b for _, b in P]
    for u in np.arange(min(U), max(U), st):
        for v in np.arange(min(V_), max(V_), st):
            if not all(inpoly(P, u + a * st, v + b * st) for a, b in ((.1, .1), (.9, .1), (.9, .9), (.1, .9))): continue
            k = R.random(); A = [(math.cos(t) * .5, math.sin(t) * .5) for t in np.linspace(0, math.pi / 2, 4)]
            if k < .42: Q = [[(a, b) for a, b in A], [(1 - a, 1 - b) for a, b in A]]
            elif k < .84: Q = [[(1 - a, b) for a, b in A], [(a, 1 - b) for a, b in A]]
            elif k < .92: Q = [[(.5, 0), (.5, 1)], [(0, .5), (.3, .5)]]
            else: Q = [[(0, .5), (1, .5)], [(.5, 0), (.5, .3)]]
            for q in Q: on(p, T, [(u + a * st, v + b * st) for a, b in q], w, m, h)
def tY(T, u, v):                                                                                            # half width of a wall under a photo pixel
    A_, B_ = Vector(V3(u, v, 80)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized()); o = Vector(at3(0, 0, 0)); e = Vector(at3(0, 1, 0)) - o; return abs((q[0] - o).dot(e) / e.length_squared) if q[0] else 20.
def word_(p, T, t, a, b, h, m):                                                                             # lettering set one sign at a time so it follows the hull
    W_ = {'I': .45, '/': .55, ' ': .5, 'M': 1.2, 'W': 1.3, '1': .7}; w = [W_.get(c, 1.) for c in t]; t0 = 0
    for c, q in zip(t, w):
        f0, f1 = (t0 + .1 * q) / sum(w), (t0 + .9 * q) / sum(w); t0 += q
        if c == ' ': continue
        A_ = tuple(a[i] + (b[i] - a[i]) * f0 for i in (0, 1)); B_ = tuple(a[i] + (b[i] - a[i]) * f1 for i in (0, 1)); u, v = (A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2; y0, y1, yl, yr = tY(T, u, v - 2.4), tY(T, u, v + 2.4), tY(T, *A_), tY(T, *B_); a3, b3, t3, l3 = q3(*A_, yl), q3(*B_, yr), q3(u, v - 2.4, y0), q3(u, v + 2.4, y1); k3 = q3(u, v, (y0 + y1) / 2)
        for s in BOTH:
            f = lambda P, Q: np.array([s * (Q[0] - P[0]), s * s * (Q[1] - P[1]), s * (Q[2] - P[2])]) if 0 else np.array([Q[0] - P[0], s * (Q[1] - P[1]), Q[2] - P[2]])
            ex = f(a3, b3) * s; ez = f(l3, t3); jw = math.dist(a3, b3); ex = ex / np.linalg.norm(ex); ez = ez / np.linalg.norm(ez); g = wt(c, (k3[0], s * (k3[1] + .06), k3[2]), tuple(ex), tuple(ez), h, M[m], .22)
            xs = [float(np.dot(_RV(g.matrix_world @ w_.co), ex)) for w_ in g.data.vertices]; wd = max(xs) - min(xs); bpy.data.objects.remove(g); p.append(wt(c, (k3[0], s * (k3[1] + .06), k3[2]), tuple(ex), tuple(ez), h, M[m], .22, min(1.25, jw / wd) if c not in 'I/1' else 1.))
def cring(p, T, c, r, w, m, n=26, a0=0, a1=2 * math.pi, k=.93):  on(p, T, [(c[0] + r * k * math.cos(a0 + (a1 - a0) * i / n), c[1] + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], w, m, .2)
def sheet(p, T, P, h=.55, m='gld', S=BOTH):                                                                            # gold sheet hugging the hull
    o = []; U = [u for u, _ in P]; n = max(8, int((max(U) - min(U)) / 3.2) + 1); rows = []
    for u in [min(U) + (max(U) - min(U)) * q for q in sorted(set([.004, .012, .03, .97, .988, .996] + list(np.linspace(.05, .95, n))))]:
        vs = []
        for (a, b), (c, d) in zip(P, P[1:] + P[:1]):
            if (a - u) * (c - u) < 0: vs.append(b + (d - b) * (u - a) / (c - a))
        if len(vs) < 2: continue
        r = []
        for t in np.linspace(0, 1, 15):
            A_, B_ = Vector(V3(u, min(vs) + (max(vs) - min(vs)) * t, 80)), Vector(V3(u, min(vs) + (max(vs) - min(vs)) * t, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
            if q[0]: nn = q[1] if q[1].dot(A_ - B_) > 0 else -q[1]; r.append((q[0] + nn * h, q[0] - nn * .4))
        if len(r) == 15: rows.append(r)
    V = [q[0] for r in rows for q in r] + [q[1] for r in rows for q in r]; N_ = len(rows) * 15; F = []
    for i in range(len(rows) - 1):
        for j in range(14): a = i * 15 + j; F += [(a, a + 1, a + 16, a + 15), (N_ + a, N_ + a + 15, N_ + a + 16, N_ + a + 1)]
        for j in (0, 14): a = i * 15 + j; F.append((a, a + 15, N_ + a + 15, N_ + a))
    for i in (0, len(rows) - 1):
        for j in range(14): a = i * 15 + j; F.append((a, a + 1, N_ + a + 1, N_ + a))
    for s in S:
        q = mat(_mesh('blt', [(v.x, s * v.y, v.z) for v in V], F, M[m]), M[m]); b_ = bmesh.new(); b_.from_mesh(q.data); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(q.data); b_.free(); p.append(q)
    return tree(p[-2] if len(S) > 1 else p[-1])

import mathutils as _mu
def inkP(P, r, zc):                                                                                         # photo outline laid on a tube: (x, angle)
    o = []
    for u, v in P:
        y = r * .7
        for _ in range(80): x, z = q2(u, v, y); y = .5 * y + .5 * math.sqrt(max(.05, r * r - (z - zc) ** 2))
        o.append((x, math.asin(max(-1, min(1, (z - zc) / r)))))
    return o
def cyc(P, r, zc, r0, r1, m, S=BOTH, ph=0, raw=0):                                                          # radial prism through (or on) a tube wall from a photo outline
    A = P if raw else inkP(P, r, zc); return [loftc([[(x, s * q * math.cos(a + ph), zc + q * math.sin(a + ph)) for x, a in A] for q in (r0, r1)], m) for s in S]
def onx(P, x, m, d0, d1, b=.4):                                                                             # plate traced on a cross-plane of the gun (seen from the front), full outline
    Q = [CAM.at_x(u, v, x) for u, v in P]; o = xprism(tri(Q), x - d0, x + d1, M[m]); return bevel(tidy(o), b, 1, 24) if b else o
def yzs(L, x0, x1, m, b=.6): o = xprism(L, min(x0, x1), max(x0, x1), M[m]); return bevel(tidy(o), b, 1, 24) if b else o
def rr_(w, h, r, n=5): return [(sx * (w - r) + r * math.cos(a), sz * (h - r) + r * math.sin(a)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in np.radians(np.linspace(a0, a0 + 90, n))]
def jn_(O):
    a = O[0]
    for b in O[1:]: a = hullj(a, b)
    return a
def hullj(a, b):
    n = len(a.data.vertices); V = [v.co[:] for v in a.data.vertices] + [v.co[:] for v in b.data.vertices]; F = [tuple(f.vertices) for f in a.data.polygons] + [tuple(i + n for i in f.vertices) for f in b.data.polygons]; m = a.data.materials[0]; bpy.data.objects.remove(a); bpy.data.objects.remove(b); return mat(_mesh('jn', V, F, m), m)


_on0 = on
def on(p, T, P, w, m, h=.3, k=1, S=BOTH): return _on0(p, T, P, max(.42, w * .74), m, h, k, S)      # w in photo px across (about 1.25 px = 1 mm)
def lxt(x0, L, zc, m, n=64, y=0): return rl(axl((x0, y, zc), (-1, 0, 0), L, M[m], n))

def bv(p, o, b=.8, segs=1, a=28): p.append(bevel(rl(tidy(o)), b, segs, a)); return p[-1]

def pr(p, P, Y, y0, y1, m, b=.8, segs=1): p += [bevel(tidy(yp(Q_(P, Y), min(s * y0, s * y1), max(s * y0, s * y1), M[m])), b, segs, 28) for s in BOTH]

def dq(p, u, v, Y, L, m, n=32, S=BOTH): x, z = q2(u, v, Y); p += [rl(axl((x, s * Y, z), (0, s, 0), L, M[m], n)) for s in S]

def cap_(w, z0, z1, r, n=9):                                                                                   # rounded upright box section
    r = min(r, w, (z1 - z0) / 2); C = [((w - r, z1 - r), 0), ((-w + r, z1 - r), 1), ((-w + r, z0 + r), 2), ((w - r, z0 + r), 3)]; return [(c[0] + r * math.cos(k * math.pi / 2 + a), c[1] + r * math.sin(k * math.pi / 2 + a)) for c, k in C for a in np.linspace(0, math.pi / 2, n)]

def tube_(S0, S1, x0, x1, m): return cut(rl(loftc([[(x, y, z) for y, z in S0] for x in (x1, x0)], m)), rl(loftc([[(x, y, z) for y, z in S1] for x in (x1 - 5, x0 + 5)], m)))

def inset(P, d):                                                                                              # outline moved inward by d px
    A2 = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])); o = []
    for i, c in enumerate(P):
        a, b = P[i - 1], P[(i + 1) % len(P)]; t = np.array([b[0] - a[0], b[1] - a[1]], float); t /= np.hypot(*t) or 1; n = np.array([-t[1], t[0]]) * (1 if A2 > 0 else -1); o.append((c[0] + n[0] * d, c[1] + n[1] * d))
    return o

# ---- PRECISION DEFINED: every outline is in photo pixels, laid through the solved camera
def rs_(w, zt, zb, rt, rb, d=0):                                                                               # body cross-section: rounded shoulders on top, softer belly
    w += d; zt += d; zb -= d; rt = min(rt + d, w - .5); rb = min(rb + d, w - .5); H = [(w - rb + rb * math.sin(a), zb + rb - rb * math.cos(a)) for a in np.linspace(0, math.pi / 2, 8)] + [(w - rt + rt * math.cos(a), zt - rt + rt * math.sin(a)) for a in np.linspace(0, math.pi / 2, 10)]
    return H + [(-y, z) for y, z in H[::-1]]
def tabf(T): return lambda x, d=0: [(x, y, z) for y, z in rs_(*[float(np.interp(-x, [-r[0] for r in T], [r[k] for r in T])) for k in range(1, 6)], d)]
def hx(fn, x0, x1, d, m, n=12, X=()): return rl(loftc([fn(x, d) for x in sorted(set([x0, x1] + [x for x in X if x1 < x < x0] + list(np.linspace(x0, x1, n))), reverse=True)], m))
def lay(P, d, fn, x0, x1, m, Y=32, b=.35, S=None, n=12):                                                        # skin d proud of the body, trimmed to a photo outline
    if S is None: return bevel(rl(tidy(cut(hx(fn, x0, x1, d, m, n), yp(Q_(P, Y), -70, 70, M[m]), op='INTERSECT'))), b, 1, 30)
    return [bevel(rl(tidy(cut(hx(fn, x0, x1, d, m, n), yp(Q_(P, Y), min(s * 6, s * 70), max(s * 6, s * 70), M[m]), op='INTERSECT'))), b, 1, 30) for s in S]
def scr(p, T, u, v, r, m='stl', md='gol'):                                                                     # countersunk socket screw set in whatever wall is there
    try: c, n_ = hit2(T, u, v)
    except Exception: print('SCR MISS', u, v); return
    for s in BOTH:
        C_ = (c[0], s * c[1], c[2]); d = (0, s, 0); p.append(rl(axl(C_, d, [(-1.5, 0), (-1.5, r), (.35, r), (.35, r * .8), (-.1, r * .74), (-.1, 0)], M['kkk'], 28))); p.append(rl(axl(C_, d, [(-1, r * .3), (-1, r * .66), (.2, r * .66), (.35, r * .56), (.35, r * .3), (-1, r * .3)], M[md], 24)))
def full(p, P, Y, w, m, b=1., segs=1, cuts=()):                                                                 # solid block right through the gun
    o = yp(Q_(P, Y), -w, w, M[m]); o = cut(o, *cuts) if cuts else o; p.append(bevel(rl(tidy(o)), b, segs, 28)); return p[-1]
def hyp(P, Y, w=90, m='kkk'): return yp(Q_(P, Y), -w, w, M[m])
def path3(L, n=6):                                                                                             # smooth 3D path through photo points (u, v, y)
    Q = [np.array(q3(*q)) for q in L]; Q = [2 * Q[0] - Q[1]] + Q + [2 * Q[-1] - Q[-2]]; o = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = Q[i - 1:i + 3]; o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [Q[-2]]
def rope(p, L, r, S=BOTH, k=3, pitch=12., n=6, w=.5, off=(0, 0)):                                              # braided cable: dark core, light strands wound both ways
    P = np.array(path3(L, n)); P[:, 1] += off[0]; P[:, 2] += off[1]; D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; N_ = max(8, int(D[-1] / pitch * 5)); t = np.linspace(0, D[-1], N_ + 1); C = np.stack([np.interp(t, D, P[:, i]) for i in range(3)], 1); T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]
    U = np.cross(T_, [0, 1., 0.]); U = np.where(np.linalg.norm(U, axis=1)[:, None] < .2, np.cross(T_, [0, 0, 1.]), U); U /= np.linalg.norm(U, axis=1)[:, None]; V_ = np.cross(T_, U)
    for s in S:
        f = lambda Q: [(q[0], s * q[1], q[2]) for q in Q]; p.append(rl(tubes([f(C[::2] if N_ % 2 == 0 else C)], r * .93, M['cbd'], 10)))
        for h, m in ((1, 'cbl'), (-1, 'cbv')):
            A = 2 * math.pi * t / pitch * h; W = [[C[i] + r * .97 * (U[i] * math.cos(A[i] + 2 * math.pi * j / k) + V_[i] * math.sin(A[i] + 2 * math.pi * j / k)) for i in range(N_ + 1)] for j in range(k)]; p.append(rl(tubes([f(q) for q in W], w, M[m], 3)))
def gl(p, T, L, w=3.4, h=.45, m='gol', n=3): on(p, T, cr_(L, n) if n else L, w, m, h)
def dbl(p, T, L, d=1.5, w=1.1, h=.4, n=3):                                                                     # twin hairline border
    P = np.array(cr_(L, n) if n else L, float); t = np.gradient(P, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None] + 1e-9; N_ = np.c_[-t[:, 1], t[:, 0]]
    for k in (-1, 1): on(p, T, [tuple(q) for q in P + N_ * d * k], w, 'gol', h)
def vine(p, T, L, r0, r1, st, w=1.1, m='gol', h=.4, sd=1, both=1, stem=1):                                     # running acanthus: curls thrown off a stem, each with a leaf
    P = np.array(cr_(L, 6), float); D = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; at = lambda d: np.array([np.interp(d, D, P[:, 0]), np.interp(d, D, P[:, 1])]); n = max(1, int(D[-1] / st))
    if stem: on(p, T, [tuple(q) for q in P], w, m, h)
    for i in range(n):
        d = (i + .5) * D[-1] / n; c = at(d); t = at(min(D[-1], d + 1)) - at(max(0, d - 1)); t /= np.hypot(*t) + 1e-9; k = sd * (1 if i % 2 else -1) if both else sd; N_ = np.array([-t[1], t[0]]) * k; r = r0 + (r1 - r0) * i / max(1, n - 1); C = c + N_ * r * 1.02; a0 = math.atan2(-N_[1], -N_[0])
        on(p, T, spir(tuple(C), r, a0, 1.35, k, 22, .16), w, m, h)
        q = C + N_ * r * .5 + t * r * 1.25; on(p, T, cr_([tuple(c + t * r * .4), tuple(C + t * r * 1.15 - N_ * r * .3), tuple(q)], 3), w * 1.5, m, h)

def glo(T, L, w, n=3, h=.5, m='vio', S=BOTH): on(GLW if m == 'vio' else GLB_, T, cr_(L, n) if n else L, w, m, h, 1, S)
def cps(L, w, n=3):                                                                                           # capsule outline w px wide round a path
    P = np.array(L, float); t = np.gradient(P, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None] + 1e-9; N_ = np.c_[-t[:, 1], t[:, 0]] * w / 2; f = lambda c, d, h: [tuple(c + h * (d * math.cos(a) + np.array([-d[1], d[0]]) * math.sin(a))) for a in np.linspace(math.pi / 2, -math.pi / 2, n + 2)[1:-1]]
    return [tuple(q) for q in P + N_] + f(P[-1], t[-1], w / 2) + [tuple(q) for q in (P - N_)[::-1]] + f(P[0], -t[0], w / 2)
def shs(p, T, P, h=.55, m='gld', S=BOTH):                                                                            # same, lighter mesh for small slots
    o = []; U = [u for u, _ in P]; n = max(5, int((max(U) - min(U)) / 6.5) + 1); rows = []
    for u in [min(U) + (max(U) - min(U)) * q for q in sorted(set([.006, .03, .97, .994] + list(np.linspace(.05, .95, n))))]:
        vs = []
        for (a, b), (c, d) in zip(P, P[1:] + P[:1]):
            if (a - u) * (c - u) < 0: vs.append(b + (d - b) * (u - a) / (c - a))
        if len(vs) < 2: continue
        r = []
        for t in np.linspace(0, 1, 5):
            A_, B_ = Vector(V3(u, min(vs) + (max(vs) - min(vs)) * t, 80)), Vector(V3(u, min(vs) + (max(vs) - min(vs)) * t, -10)); q = T.ray_cast(A_, (B_ - A_).normalized())
            if q[0]: nn = q[1] if q[1].dot(A_ - B_) > 0 else -q[1]; r.append((q[0] + nn * h, q[0] - nn * .4))
        if len(r) == 5: rows.append(r)
    V = [q[0] for r in rows for q in r] + [q[1] for r in rows for q in r]; N_ = len(rows) * 5; F = []
    for i in range(len(rows) - 1):
        for j in range(4): a = i * 5 + j; F += [(a, a + 1, a + 6, a + 5), (N_ + a, N_ + a + 5, N_ + a + 6, N_ + a + 1)]
        for j in (0, 4): a = i * 5 + j; F.append((a, a + 5, N_ + a + 5, N_ + a))
    for i in (0, len(rows) - 1):
        for j in range(4): a = i * 5 + j; F.append((a, a + 1, N_ + a + 1, N_ + a))
    for s in S:
        q = mat(_mesh('blt', [(v.x, s * v.y, v.z) for v in V], F, M[m]), M[m]); b_ = bmesh.new(); b_.from_mesh(q.data); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(q.data); b_.free(); p.append(q)
    return tree(p[-2] if len(S) > 1 else p[-1])

import mathutils as _mu
def slot3(p, T, L, w, m='vio', n=3, rim='gol', a=0., b=1., gw=.42):                                              # glowing slot: gold rim, black well, tube of light
    P = np.array(cr_(L, n) if n else L, float); k = len(P); shs(p, T, cps(P, w), .3, rim); shs(p, T, cps(P, w * .72), .45, 'kkk'); Q = P[int(a * k):max(int(math.ceil(b * k)), int(a * k) + 2)]; shs(GLW if m == 'vio' else GLB_, T, cps(Q, w * gw), .7, 'vio' if m == 'vio' else m)

def pad(p, T, u, v, ru, rv, h, m, n=6, a0=0., S=BOTH):                                                          # raised pebble with sloped sides, set in whatever wall is there
    def hit_(T, a, b):
        try: return hit2(T, a, b)
        except Exception: return None
    c = hit_(T, u, v); L = [hit_(T, u + ru * k * math.cos(a0 + 2 * math.pi * i / n), v + rv * k * math.sin(a0 + 2 * math.pi * i / n)) for k in (1, .84) for i in range(n)]
    if c is None or any(q is None for q in L): return
    N_ = Vector(c[1]); N_ = N_ if N_.y > 0 else -N_; V = [Vector(q[0]) - N_ * .25 for q in L[:n]] + [Vector(q[0]) + N_ * h for q in L[n:]]; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))]
    for s in S: p.append(mat(_mesh('pad', [(v.x, s * v.y, v.z) for v in V], F if s > 0 else [f[::-1] for f in F], M[m]), M[m]))
def inpoly(P, u, v): return sum((a[1] > v) != (b[1] > v) and u < (b[0] - a[0]) * (v - a[1]) / (b[1] - a[1]) + a[0] for a, b in zip(P, P[1:] + P[:1])) % 2 == 1

def ck(P, n=2, keep=(), r=.25):                                                                                # corner-cutting: rounds a traced outline, corners listed in keep stay sharp
    K = {tuple(P[i]) for i in keep}
    for _ in range(n):
        o = []
        for i, c in enumerate(P):
            if tuple(c) in K: o.append(c); continue
            a, b = P[i - 1], P[(i + 1) % len(P)]; o += [(c[0] + (a[0] - c[0]) * r, c[1] + (a[1] - c[1]) * r), (c[0] + (b[0] - c[0]) * r, c[1] + (b[1] - c[1]) * r)]
        P = o
    return P

def fil3(p, T, P, w, rmax, m, h=.3):                                                                           # engraved scrollwork: big double-line volutes first, then ever smaller curls until the panel is full
    R = random.Random(int(P[0][0] * 7)); U = [a for a, _ in P]; V_ = [b for _, b in P]; E = np.array(list(zip(P, P[1:] + P[:1])), float); A, B = E[:, 0], E[:, 1]; D = B - A; Q = np.array([(R.uniform(min(U), max(U)), R.uniform(min(V_), max(V_))) for _ in range(2600)]); Q = Q[[inpoly(P, *q) for q in Q]]
    t = np.clip(((Q[:, None] - A) * D).sum(2) / ((D ** 2).sum(1) + 1e-9), 0, 1); d = np.linalg.norm(Q[:, None] - A - t[..., None] * D, axis=2).min(1) - .7; C = []
    while len(C) < 90:
        i = int(np.argmax(d)); r = min(float(d[i]), rmax)
        if r < 1.15: break
        c = Q[i]; C.append((c[0], c[1], r)); d = np.minimum(d, np.linalg.norm(Q - c, axis=1) - r - .15)
    for i, (u, v, r) in enumerate(C):
        o = min((q for q in C if q[:2] != (u, v)), key=lambda q: math.hypot(q[0] - u, q[1] - v) - q[2], default=(u + 1, v, 0)); a = math.atan2(o[1] - v, o[0] - u); k = 1 if i % 2 else -1; big = r > 3.6
        on(p, T, spir((u, v), r * .98, a, 2.1 if big else 1.2, k, 26 if big else 10, .14), w, m, h)
        if big: on(p, T, [(u + r * 1.0 * math.cos(b), v + r * 1.0 * math.sin(b)) for b in np.linspace(a + .5, a + 5.6, 18)], w * .8, m, h)
        if r > 2: s_ = a + k * 2.4; on(p, T, [(u + r * .62 * math.cos(s_), v + r * .62 * math.sin(s_)), (u + r * .34 * math.cos(s_ + .7 * k), v + r * .34 * math.sin(s_ + .7 * k))], w * 1.5, m, h)
    return C

def cw_(P): return P if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) > 0 else P[::-1]
def msh_(V, F, m): o = fix_(mat(_mesh('rf', [tuple(map(float, q)) for q in V], F, m), m)); return o
def roll(p, P, Y, w, R, m, n=7):                                                                                # solid whose edges are truly rounded over: outline stepped in along a quarter circle, both flanks
    P = cw_([tuple(map(float, q)) for q in Q_(P, Y)]); N = len(P); A = np.linspace(0, math.pi / 2, n); S_ = [(R * (1 - math.cos(a)), -w + R - R * math.sin(a)) for a in A][::-1] + [(R * (1 - math.cos(a)), w - R + R * math.sin(a)) for a in A]
    V = [(x, y, z) for d, y in S_ for x, z in inset(P, d)]; F = [(i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j) for i in range(len(S_) - 1) for j in range(N)]
    p.append(rl(msh_(V, F, M[m])))
    for k in (0, len(S_) - 1): q = [(V[k * N + j][0], V[k * N + j][2]) for j in range(N)]; y = V[k * N][1]; p.append(rl(yp(q, min(y, y - .3 * (1 if y > 0 else -1)), max(y, y - .3 * (1 if y > 0 else -1)), M[m])))
def lip(p, H, Y, Rf, D, m, n=9, e=.5):                                                                          # rolled lip round a hole: Rf(angle) = how far the roll reaches out, D = how deep it goes
    P = cw_([tuple(map(float, q)) for q in Q_(H, Y)]); P = np.array(P); c = P.mean(0); t = np.roll(P, -1, 0) - np.roll(P, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None]; nr = np.c_[t[:, 1], -t[:, 0]]; r = np.array([Rf(math.atan2(*(q - c)[::-1])) for q in P]); N = len(P)
    K = [(1 - math.sin(a), 1 - math.cos(a)) for a in np.linspace(0, math.pi / 2, n)]
    for s in BOTH:
        R_ = [(P + nr * (r * f)[:, None], s * (Y - D * g)) for f, g in K] + [(P, s * (Y - D - 3)), (P + nr * (r + e)[:, None], s * (Y - D - 3)), (P + nr * (r + e)[:, None], s * (Y + .02))]
        V = [(x, y, z) for q, y in R_ for x, z in q]; L = len(R_); p.append(rl(msh_(V, [(i * N + j, i * N + (j + 1) % N, ((i + 1) % L) * N + (j + 1) % N, ((i + 1) % L) * N + j) for i in range(L) for j in range(N)], M[m])))
    return [tuple(q) for q in P + nr * r[:, None]]

def pf(T):                                                                                                     # body section law: rows (x, [(half width, z) from keel to crown]), blended along the bore
    X_s = [-r[0] for r in T]; A = np.array([r[1] for r in T], float)
    def f(x, d=0):
        H = [(float(np.interp(-x, X_s, A[:, k, 0])), float(np.interp(-x, X_s, A[:, k, 1]))) for k in range(A.shape[1])]; n = len(H); H = [(w + d, z + (d if i == n - 1 else -d if i == 0 else 0)) for i, (w, z) in enumerate(H)]; return [(x, y, z) for y, z in H + [(-y, z) for y, z in H[::-1]]]
    return f
HGF = tabf([(0, 22.8, 52, -16, 20.4, 3), (-900, 22.8, 52, -16, 20.4, 3)])
HPF = tabf([(-540, 23.6, 53, -12, 20.6, 4), (-640, 23.8, 55, -12, 20.6, 4)])
def _hs(zs, zt):                                                                                               # receiver section: upright flank, crisp shoulder line, dished flute, rounded crown
    return [(21.4, -12), (24, -7), (24, zs - 6), (23.8, zs - 2.4), (22.8, zs - .5), (21, zs + .5), (18.6, zs + 1.), (16.6, zs + 1.9), (15.2, zs + 3.6), (14.4, zt - 5.4), (13, zt - 2.4), (10.4, zt - .6), (6, zt)]
RCF = pf([(-556, _hs(35, 51)), (-581, _hs(38, 52)), (-610, _hs(45, 56.6)), (-638, _hs(51, 63)), (-665, _hs(56.4, 69)), (-690, _hs(56.6, 70)), (-722, _hs(55.6, 70)), (-900, _hs(55.6, 70))])
LOF = pf([(0, [(9, -55), (15.6, -52.6), (19, -45), (19.4, -30), (19.4, 0)]), (-900, [(9, -55), (15.6, -52.6), (19, -45), (19.4, -30), (19.4, 0)])])
def lx_(x, L, y, z, m, n=40, S=(0,)): return [rl(axl((x, s * y if s else y, z), (-1, 0, 0), L, M[m], n)) for s in S]
def rod_(p, x0, x1, y, z, r, m, n=28, S=BOTH, c=.6): p += lx_(x0, [(0, 0), (0, r - c), (c, r), (x0 - x1 - c, r), (x0 - x1, r - c), (x0 - x1, 0)], y, z, m, n, S)
def helix(x0, x1, y, z, r, turns, w, m, a0=0, n=60, S=(1,), k=6): return [rl(tubes([[(x0 + (x1 - x0) * i / n, s * (y + r * math.cos(a0 + 2 * math.pi * turns * i / n)), z + r * math.sin(a0 + 2 * math.pi * turns * i / n)) for i in range(n + 1)]], w, M[m], k)) for s in S]
def braid(p, x0, x1, y, z, r, S=BOTH, pitch=26., k=5, z1=None):                                                     # lit plasma rope: strands lying side by side, glowing, pale and dark ones in turn
    z1 = z if z1 is None else z1; pitch = r * 8.5; N_ = max(12, int(abs(x1 - x0) / pitch * 16)); n = 36; seq = ('vio', 'pnk', 'vio', 'cbd', 'vio', 'cbl', 'cbd', 'vio', 'cbd'); at = lambda i, a: (x0 + (x1 - x0) * i / N_, y + r * .88 * math.cos(a), z + (z1 - z) * i / N_ + r * .88 * math.sin(a))
    for s in S:
        p.append(rl(tubes([[(x0 + (x1 - x0) * i / 6, s * y, z + (z1 - z) * i / 6) for i in range(7)]], r * .88, M['cbd'], 14)))
        for m in ('vio', 'pnk', 'cbl', 'cbd'):
            J_ = [j for j in range(n) if seq[j % 9] == m]; q = rl(tubes([[(c[0], s * c[1], c[2]) for c in (at(i, 2 * math.pi * (j / n + i * abs(x1 - x0) / N_ / pitch)) for i in range(N_ + 1))] for j in J_], r * {'vio': .092, 'pnk': .07, 'cbl': .072, 'cbd': .082}[m], M[m], 4)); (GLW if m == 'vio' else p).append(q)
def obx(A, B, w, h, m, b=1.2, w1=None, h1=None, segs=1):                                                       # square bar between two points in space
    A, B = np.array(A, float), np.array(B, float); d = (B - A) / np.linalg.norm(B - A); u = np.cross(d, [0, 0, 1.]); u /= np.linalg.norm(u); v = np.cross(u, d); w1 = w1 or w; h1 = h1 or h
    return bevel(tidy(hull3([tuple(C + u * a * W + v * c * H) for C, W, H in ((A, w, h), (B, w1, h1)) for a in (-1, 1) for c in (-1, 1)], M[m])), b, segs, 24)
mir = lambda q: (q[0], -q[1], q[2])
def knot(p, T, P, st=9., w=1.1, m='gol', h=.35, bg='kkk'):                                                      # traced panel: black ground, gold border, packed knotwork
    if bg: sheet(p, T, P, .16, bg)
    gl(p, T, P + P[:1], 1.7, .45, m, 0); fil3(p, T, inset(P, 1.5), w * .86, st * 1.05, m)
def chain(p, T, A, B, n, a, w=1.1, m='gol'):                                                                   # woven border band between two photo points
    A, B = np.array(A, float), np.array(B, float); d = B - A; N_ = np.array([-d[1], d[0]]) / np.hypot(*d)
    for k in (0, math.pi): on(p, T, [tuple(A + d * i / (n * 6) + N_ * a * math.sin(math.pi * i / 6 + k)) for i in range(n * 6 + 1)], w, m, .3)
from mathutils.geometry import delaunay_2d_cdt as _cdt
def patch(p, T, P, h, m, holes=(), g=5., S=BOTH, sk=.5):                                                          # photo outline draped on the wall as one closed skin: any shape, holes allowed, follows the curve
    L = [P] + list(holes); V_, E_ = [], []
    for q in L:
        d = []
        for a, b in zip(q, q[1:] + q[:1]): n = max(1, int(math.dist(a, b) / g)); d += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
        k = len(V_); V_ += d; E_ += [(k + i, k + (i + 1) % len(d)) for i in range(len(d))]
    nb = len(V_); U = [a for a, _ in P]; W_ = [b for _, b in P]; inn = lambda u, v: inpoly(P, u, v) and not any(inpoly(q, u, v) for q in holes)
    if g < 90: V_ += [(u, v) for u in np.arange(min(U) + g / 2, max(U), g) for v in np.arange(min(W_) + g / 2, max(W_), g) if inn(u, v) and min(math.hypot(u - a, v - b) for a, b in V_[:nb]) > g * .4]
    vv, _, ff, *_r = _cdt([Vector(q) for q in V_], E_, [], 0, 1e-4); C = [tuple(q) for q in vv]; F = [f for f in ff if inn(sum(C[i][0] for i in f) / 3, sum(C[i][1] for i in f) / 3)]; H = []
    for c in C:
        try: q, n = hit2(T, *c)
        except Exception: q = None
        H.append(None if q is None else (np.array(q), np.array(n)))
    F = [f for f in F if all(H[i] is not None for i in f)]; ed = _cn(tuple(sorted((f[i], f[(i + 1) % 3]))) for f in F for i in range(3)); N_ = len(C); Z = np.zeros(3); top = [(h_[0] + h_[1] * h) if h_ else Z for h_ in H]; bot = [(h_[0] - h_[1] * sk) if h_ else Z for h_ in H]
    G = [tuple(f) for f in F] + [tuple(N_ + i for i in f[::-1]) for f in F] + [(f[(i + 1) % 3], f[i], N_ + f[i], N_ + f[(i + 1) % 3]) for f in F for i in range(3) if ed[tuple(sorted((f[i], f[(i + 1) % 3])))] == 1]
    for s in S:
        o = msh_([(q[0], s * q[1], q[2]) for q in top + bot], [f if s > 0 else f[::-1] for f in G], M[m]); b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.delete(b_, geom=[v for v in b_.verts if not v.link_faces], context='VERTS'); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(o.data); b_.free(); p.append(rl(o))
def taper(p, T, L, w0, w1, m='gol', h=.55, n=5, ball=0., S=BOTH):                                                 # engraved stroke that swells and thins like a graver cut, rounded back, optional curled ball end
    if m in ('gol', 'gdk') and h > .25: w0, w1, h, ball = w0 * 1.02 + .2, w1 * 1.0 + .2, h * 1.6, ball * 1.1
    P = np.array(cr_(L, n) if n else L, float); k = np.r_[True, np.hypot(*np.diff(P, axis=0).T) > .05]; P = P[k]; N_ = len(P); t = np.gradient(P, axis=0); t /= np.hypot(t[:, 0], t[:, 1])[:, None] + 1e-9; nn = np.c_[-t[:, 1], t[:, 0]]; D = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; D /= D[-1]; R = []
    for i in range(N_):
        w = (w0 + (w1 - w0) * D[i]) / 2; r = []
        for a, hh in ((-1, -.25), (-.62, .72), (0, 1.), (.62, .72), (1, -.25)):
            try: q, nv = hit2(T, *(P[i] + nn[i] * w * a)); r.append(np.array(q) + np.array(nv) * h * hh)
            except Exception: r = None; break
        if r: R.append(r)
    if len(R) < 2: return
    if m in ('gol', 'cop') and h > .5:                                                                          # dark burr line left along both sides of the cut
        U_ = []
        for i in range(N_):
            w = (w0 + (w1 - w0) * D[i]) / 2 + .6
            try: U_.append([np.array(q) + np.array(nv) * .07 for q, nv in (hit2(T, *(P[i] + nn[i] * w * a)) for a in (-1, 0, 1))])
            except Exception: pass
        if len(U_) > 1:
            for s in S: p.append(rl(msh_([(q[0], s * q[1], q[2]) for r in U_ for q in r], [f if s > 0 else f[::-1] for i in range(len(U_) - 1) for j in (0, 1) for f in [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3)]], M['bur'])))
            for o in p[-len(S):]:
                b_ = bmesh.new(); b_.from_mesh(o.data)
                if sum(f.normal.y * f.calc_area() for f in b_.faces) * (1 if sum(v.co.y for v in b_.verts) > 0 else -1) < 0: bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data)
                b_.free()
    V = [tuple(q) for r in R for q in r]; F = [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(len(R) - 1) for j in range(4)] + [(0, 1, 2, 3, 4), tuple(range(len(V) - 5, len(V)))[::-1]]
    for s in S:
        o = msh_([(a, s * b, c) for a, b, c in V], F, M[m]); b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(o.data)
        if b_.faces and sum(f.normal.y * f.calc_area() for f in b_.faces) * s < 0: bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data)
        b_.free(); p.append(rl(o))
    if ball: c = P[-1]; pad(p, T, c[0], c[1], ball, ball, h * 1.1, m, 10, 0, S)
def scro(p, T, L, **k):                                                                                        # list of (points, start width, end width[, ball])
    for q in L: taper(p, T, q[0], q[1], q[2], ball=q[3] if len(q) > 3 else 0, **k)
def curl_(p, T, c, r, a0, k, tn=1.15, w0=2.4, w1=1.2, ball=1.7, m='gol'): taper(p, T, spir(c, r, a0, tn, k, 20, .2), w0, w1, m, n=0, ball=ball)

_wt0 = wt
def wt(t, c, ex, ez, h, m, th=.35, jm=1.0):                                                                    # same lettering in a slim DIN face, a touch of tracking
    fl_ = bpy.data.fonts.load; F_ = 'C:/Windows/Fonts/bahnschrift.ttf'
    cu = bpy.data.curves.new('wt', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = th; cu.resolution_u = 2; cu.space_character = 1.08; cu.font = fl_(F_, check_existing=True)
    ob = bpy.data.objects.new('wt', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ex, ez = _nv(ex), _nv(ez); n = np.cross(ex, ez)
    V = [tuple(at3(*(np.array(c, float) + ex * v.co.x * jm + ez * v.co.y + n * v.co.z))) for v in me.vertices]; F = [tuple(q.vertices) for q in me.polygons]; ob.to_mesh_clear(); bpy.data.objects.remove(ob); o = mat(_mesh('wt', V, F, m), m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
def blade_(p, P, Y, w, R, m): q = pill(Q_(cr_(P, 3, 1), Y), w, R, m, 6); p += q if isinstance(q, (list, tuple)) else [q]

# ---- PROPER USE: shoulder launcher. px outlines through the solved camera, round parts in real mm
def smooth_ang(o):                                                                                            # same as shade-smooth-by-angle (0.6 rad), straight on the mesh: no scene-wide operator
    b = bmesh.new(); b.from_mesh(o.data)
    for f in b.faces: f.smooth = True
    for e in b.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(9) <= .6
    b.to_mesh(o.data); b.free(); return o
HL = lambda *a: rl(loftc(*a))
def RZ(P, r):                                                                                                 # photo px -> (x, z) where the ray meets a tube of radius r round the bore
    o = []
    for u, v in P:
        R = CAM.ray(u, v); k = np.array([CAM.Y @ R, CAM.Z @ R]); T = -np.array([CAM.Y @ CAM.T, CAM.Z @ CAM.T]); A = k @ k; B = 2 * k @ T; D = max(0, B * B - 4 * A * (T @ T - r * r)); q = R * (-B - math.sqrt(D)) / (2 * A) - CAM.T; o.append((float(CAM.X @ q), float(CAM.Z @ q)))
    return o
def cpt(x, a, r): a = math.radians(a); return (x, r * math.cos(a), r * math.sin(a))
def cst(p, L, w, r, h, m, sk=.4, cl=False):                                                                   # raised bar on the tube: path in (x, degrees), square shoulders with a small chamfer
    P = np.array([(x, math.radians(a) * r) for x, a in L], float); t = np.gradient(P, axis=0) if len(P) > 2 else np.repeat([P[1] - P[0]], 2, 0); t /= np.hypot(*t.T)[:, None]; n = np.c_[-t[:, 1], t[:, 0]]
    if len(P) > 2:
        for i in range(1, len(P) - 1): a = P[i] - P[i - 1]; b = P[i + 1] - P[i]; a = a / np.hypot(*a); b = b / np.hypot(*b); q = np.array([-(a + b)[1], (a + b)[0]]); q = q / (np.hypot(*q) + 1e-9); n[i] = q / max(.45, q @ np.array([-a[1], a[0]]))
    S_ = [[cpt(q[0], math.degrees(q[1] / r), rr) for q, rr in ((c + e * w / 2, r - sk), (c + e * w / 2, r + h * .6), (c + e * w * .36, r + h), (c - e * w * .36, r + h), (c - e * w / 2, r + h * .6), (c - e * w / 2, r - sk))] for c, e in zip(P, n)]
    p.append(HL(S_, m))
def cblk(p, x0, x1, a0, a1, r0, r1, m, b=.5, n=0):                                                            # curved block on the tube
    n = n or max(2, int(abs(a1 - a0) / 5)); S_ = [[cpt(x0, a, r0), cpt(x0, a, r1 - b), cpt(x0 - b, a, r1), cpt(x1 + b, a, r1), cpt(x1, a, r1 - b), cpt(x1, a, r0)] for a in np.linspace(a0, a1, n + 1)]; p.append(HL(S_, m))
def ctx(p, t, x0, x1, a, r, h, m, S=BOTH, th=.3):                                                             # lettering wrapped round the tube, reads right on both sides
    for s in S:
        cu = bpy.data.curves.new('ct', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = th; cu.resolution_u = 2; cu.font = bpy.data.fonts.load('C:/Windows/Fonts/bahnschrift.ttf', check_existing=True); ob = bpy.data.objects.new('ct', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        X = [v.co.x for v in me.vertices]; k = abs(x1 - x0) / (max(X) - min(X)); V = []
        for v in me.vertices: q = cpt((x0 + x1) / 2 - s * v.co.x * k, a + math.degrees(v.co.y / r), r + v.co.z); V.append((q[0], s * q[1], q[2]))
        F = [tuple(q.vertices) for q in me.polygons]; ob.to_mesh_clear(); bpy.data.objects.remove(ob); o = msh_(V, F, M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); p.append(rl(o))
def ring_(p, x, L, m, n=72): p.append(lxt(x, L, 0, m, n))
def drape(p, T, P, h, m, holes=(), e=1.2, g=6., S=BOTH, m2=None):                                              # thick plate following the tube with a stepped, lit edge
    patch(p, T, P, h * .72, m, holes, g, S)
    for q in [P] + list(holes): taper(p, T, q + q[:1], e, e, m2 or 'edg', h * .84, 0, S=S)
def flat_(p, P, Y, h, m, b=.3, S=BOTH, sk=.6):                                                                 # flat raised plate on a side wall
    for s in S: Q = Q_(P, Y); p.append(bevel(yp(Q, min(s * (Y - sk), s * (Y + h)), max(s * (Y - sk), s * (Y + h)), M[m]), b, 1, 28))
def hexs(p, u, v, Y, r, m='stl', S=BOTH):                                                                     # pan screw on a flat wall
    x, z = q2(u, v, Y)
    for s in S: p.append(rl(axl((x, s * (Y - .4), z), (0, s, 0), [(0, 0), (0, r), (.9, r), (1.3, r * .8), (1.3, r * .55), (.5, r * .5), (.5, 0)], M[m], 20))); p.append(rl(axl((x, s * (Y - .5), z), (0, s, 0), [(0, r * 1.02), (0, r * 1.3), (.7, r * 1.3), (.7, r * 1.02), (0, r * 1.02)], M['blk'], 20)))
def tube_o(r, x0, x1, m='prl', n=72): return lxt(x0, [(0, 0), (0, r), (x0 - x1, r), (x0 - x1, 0)], 0, m, n)
def pth(P, Y): return [q3(u, v, Y) for u, v in P]
def rod(p, P, Y, r, m, n=10, sm=4, S=BOTH):                                                                   # pipe through photo points at depth Y
    L = cr3(pth(P, Y), sm) if sm and len(P) > 2 else pth(P, Y)
    for s in S: p.append(rl(tubes([[(a, s * b, c) for a, b, c in L]], r, M[m], n)))

def ftx(p, t, a, b, Y, h, m, bold=.16, S=BOTH):                                                               # bold flat lettering between two photo points, stretched to fit
    A = np.array(q2(*a, Y)); B = np.array(q2(*b, Y)); d = B - A; L_ = np.hypot(*d); d /= L_; c = (A + B) / 2
    for s in S:
        cu = bpy.data.curves.new('ft', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .15; cu.offset = bold; cu.resolution_u = 2; cu.font = bpy.data.fonts.load('C:/Windows/Fonts/bahnschrift.ttf', check_existing=True); ob = bpy.data.objects.new('ft', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        X = [v.co.x for v in me.vertices]; k = L_ / (max(X) - min(X)); n = np.array([d[1], -d[0]]); n = n if n[1] > 0 else -n; V = []
        for v in me.vertices: q = c + d * v.co.x * k * s + n * v.co.y; V.append((q[0], s * (Y + v.co.z), q[1]))
        F = [tuple(q.vertices) for q in me.polygons]; ob.to_mesh_clear(); bpy.data.objects.remove(ob); o = msh_(V, F, M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); p.append(rl(o))
def secs(p, L, m, b=0): o = HL(L, m); p.append(bevel(o, b, 2, 30) if b else o)
def limb(p, rows, m, e=2.5, n=44, sm=5):                                                                      # grip lofted from cross-sections: front/back silhouette points (photo px) + half width; thickness seen by the camera is taken off
    K = cr3([(a, b, c) for a, b, c, d, w in rows], sm); K2 = cr3([(d, w, 0) if 0 else (d, w, 0) for a, b, c, d, w in rows], sm); L = []
    for (fu, fv, bu), (bv_, w, _) in zip(K, K2):
        a, b = np.array(q2(fu, fv, 0)), np.array(q2(bu, bv_, 0)); c = (a + b) / 2; h = (b - a) / 2; A = np.hypot(*h); k = max(A * .45, math.sqrt(max(A * A - (.70 * w) ** 2, 1))) / A; h = h * k; r = []
        for t in np.linspace(0, 2 * math.pi, n, endpoint=False): cs, sn = math.cos(t), math.sin(t); q = c + h * math.copysign(abs(cs) ** (2 / e), cs); r.append((q[0], w * math.copysign(abs(sn) ** (2 / e), sn), q[1]))
        L.append(r)
    o = HL(L, m); p.append(o); return o
def knurl(p, T, P, st, w, m, h, S=BOTH, a1=52, a2=-52):                                                       # raised diamond mesh clipped to an outline
    for a in (a1, a2):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); n = np.array([-d[1], d[0]]); C = np.mean(P, 0); R_ = max(math.dist(q, C) for q in P)
        for o in np.arange(-R_, R_, st):
            run = []
            for t in np.arange(-R_, R_ + 3, 3.):
                q = C + n * o + d * t; ok = inpoly(P, *q)
                if ok: run.append(tuple(q))
                if (not ok or t >= R_) and run:
                    if len(run) > 1: taper(p, T, run, w, w, m, h, 0, S=S)
                    run = []
def hs2(H): return H + [(-y, z) for y, z in H[::-1] if abs(y) > 1e-6]                                          # half section -> full
def lofx(p, ST, m, b=0, segs=2, a=30):                                                                       # loft through half sections along the gun
    o = HL([[(x, y, z) for y, z in hs2(H)] for x, H in ST], m); o = bevel(o, b, segs, a) if b else o; p.append(o); return o
def ed(p, P, Y, r, m, S=BOTH, cl=True):                                                                      # fine lit edge along an outline on a flat wall
    L = [q3(u, v, Y) for u, v in P]; L = L + L[:1] if cl else L
    for s in S: p.append(rl(tubes([[(a, s * b, c) for a, b, c in L]], r, M[m], 6)))
def bolt_(p, u, v, Y, r, m='chd', S=BOTH):                                                                   # dished pan bolt with a hex, seated in a dark ring
    x, z = q2(u, v, Y)
    for s in S:
        p.append(rl(axl((x, s * (Y - .5), z), (0, s, 0), [(0, r * 1.02), (0, r * 1.28), (.75, r * 1.28), (.75, r * 1.02), (0, r * 1.02)], M['blk'], 28)))
        p.append(rl(axl((x, s * (Y - .4), z), (0, s, 0), [(0, 0), (0, r), (.9, r), (1.7, r * .84), (2.1, r * .6), (2.1, r * .44), (1.1, r * .4), (1.1, 0)], M[m], 28)))
        p.append(rl(axl((x, s * (Y + .2), z), (0, s, 0), [(0, 0), (0, r * .3), (1.1, r * .3), (1.1, 0)], M['blk'], 6)))
def lamp(p, G, T, a, b, w, blue=True, h=.5, S=BOTH):                                                          # light bar: coloured bed, bright core
    if blue: patch(p, T, stad(a, b, w * .66), h * .86, 'hal', g=6., S=S)
    patch(G, T, stad(a, b, w * .4), h * 1.12, 'cya' if blue else 'whi', g=6., S=S)
def stad(a, b, r, n=8):                                                                                       # pill outline in photo px round the line a-b
    t = math.atan2(b[1] - a[1], b[0] - a[0]); return [(a[0] + r * math.cos(t + math.pi / 2 + math.pi * i / n), a[1] + r * math.sin(t + math.pi / 2 + math.pi * i / n)) for i in range(n + 1)] + [(b[0] + r * math.cos(t - math.pi / 2 + math.pi * i / n), b[1] + r * math.sin(t - math.pi / 2 + math.pi * i / n)) for i in range(n + 1)]
def limb(p, rows, m, e=2.5, n=44, sm=5, kf=1.02):                                                             # grip lofted from cross-sections, camera thickness taken off in full
    K = np.array(cr5(rows, sm)); L = []
    for fu, fv, bu, bv_, w in K:
        a, b = np.array(q2(fu, fv, 0)), np.array(q2(bu - 3, bv_, 0)); c = (a + b) / 2; h = (b - a) / 2; A = np.hypot(*h); k = max(A * .45, math.sqrt(max(A * A - (kf * w * .62) ** 2, 1)) - .35) / A; h = h * k; q_ = []
        for t in np.linspace(0, 2 * math.pi, n, endpoint=False): cs, sn = math.cos(t), math.sin(t); q = c + h * math.copysign(abs(cs) ** (2 / e), cs); q_.append((q[0], w * math.copysign(abs(sn) ** (2 / e), sn), q[1]))
        L.append(q_)
    o = HL(L, m); p.append(o); return o
def dots(p, T, P, st, r, h, m, S=BOTH, sk=.62):                                                                # stippled grip: hex grid of small domes on the real skin
    U = [a for a, _ in P]; W = [b for _, b in P]; R0 = []; v, k = min(W), 0
    while v < max(W):
        u = min(U) + (k % 2) * st / 2
        while u < max(U):
            if inpoly(P, u, v):
                try: R0.append(hit2(T, u, v))
                except Exception: pass
            u += st
        v += st * .87; k += 1
    for s in S:
        V, F = [], []
        for q, n in R0:
            if q is None: continue
            q, n = np.array(q), np.array(n); a = np.cross(n, (0, 0, 1.)); a /= np.linalg.norm(a) + 1e-9; b = np.cross(n, a); i0 = len(V)
            for f, e in ((1, -.15), (sk, h)):
                for j in range(6): t = j * math.pi / 3; g = q + (a * math.cos(t) + b * math.sin(t)) * r * f + n * e; V.append((g[0], s * g[1], g[2]))
            F += [(i0 + j, i0 + (j + 1) % 6, i0 + 6 + (j + 1) % 6, i0 + 6 + j) for j in range(6)] + [tuple(range(i0 + 6, i0 + 12))]
        o = msh_(V, F, M[m]); b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(o.data); b_.free(); p.append(o)
def clipv(P, f):                                                                                             # keep the part of an outline where f(u, v) > 0
    o = []
    for a, b in zip(P, P[1:] + P[:1]):
        fa, fb = f(*a), f(*b)
        if fa > 0: o.append(a)
        if (fa > 0) != (fb > 0): t = fa / (fa - fb); o.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return o
se = lambda c, e=.74: math.copysign(abs(c) ** e, c)
def cr5(K, n=5):                                                                                             # smooth rows of any width
    A = np.array([2 * np.array(K[0], float) - K[1]] + [np.array(k, float) for k in K] + [2 * np.array(K[-1], float) - K[-2]]); o = []
    for i in range(1, len(A) - 2):
        a, b, c, d = A[i - 1:i + 3]; o += [tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)) for t in [j / n for j in range(n)]]
    return o + [tuple(A[-2])]
# every gold stroke of the photo, px, traced from 8-9x zooms. BL_ = borders, FL_ = scrolls; keys = the surface they sit on
def rt_(w, zt, zb, r, n=9, yb=None): return [(0, zt)] + [(w - r + r * math.sin(a), zt - r + r * math.cos(a)) for a in np.linspace(0, math.pi / 2, n)] + [(w if yb is None else yb, zb), (0, zb)]   # half section with a rounded shoulder
def soft(P, n, lim=57):                                                                                       # smooth curve that keeps the real corners
    o = []; i0 = 0; P = [tuple(q) for q in P]; D_ = [math.dist(a, b) for a, b in zip(P, P[1:])]; P = [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for j, (a, b) in enumerate(zip(P, P[1:])) for k in [int(D_[j] / 5) if D_[j] > 14 and D_[j] > 2.3 * min(D_[max(0, j - 1):j + 2]) else 1] for i in range(k)] + [P[-1]]
    for i in range(1, len(P)):
        c = i == len(P) - 1
        if not c: a, b = np.subtract(P[i], P[i - 1]), np.subtract(P[i + 1], P[i]); c = math.degrees(abs(math.atan2(a[0] * b[1] - a[1] * b[0], a @ b))) > lim and min(np.hypot(*a), np.hypot(*b)) > 4.9
        if c: q = P[i0:i + 1]; q = cr_(q, n) if len(q) > 2 else q; o += q[:-1]; i0 = i
    return o + [P[-1]]
def vg(p, T, P, w=1.7, h=.17, m='gol', sm=4, bur=1.5, end=.45, S=BOTH):                                        # gold inlay hairline: dark cut under a low lit ridge, tapering at both ends
    L = np.array(soft(P, sm) if sm and len(P) > 2 else P, float); L = np.array([a + (b - a) * i / k for a, b in zip(L, L[1:]) for k in [max(1, int(np.hypot(*(b - a)) / 9))] for i in range(k)] + [L[-1]]); k = np.r_[True, np.hypot(*np.diff(L, axis=0).T) > .15]; L = L[k]; K_ = [L[0]]
    for i in range(1, len(L) - 1):                                                                            # drop points a straight run does not need
        a, b = L[i] - K_[-1], L[i + 1] - L[i]
        if abs(math.atan2(a[0] * b[1] - a[1] * b[0], a @ b)) > .07 or np.hypot(*a) + np.hypot(*b) > 11: K_.append(L[i])
    L = np.array(K_ + [L[-1]])
    if len(L) < 2: return
    cl = math.dist(L[0], L[-1]) < .6; t = np.gradient(L, axis=0)
    for i in range(1, len(L) - 1): a, b = L[i] - L[i - 1], L[i + 1] - L[i]; t[i] = a / np.hypot(*a) + b / np.hypot(*b)
    if cl: a, b = L[-1] - L[-2], L[1] - L[0]; t[0] = t[-1] = a / np.hypot(*a) + b / np.hypot(*b)
    t /= np.hypot(*t.T)[:, None] + 1e-9; n = np.c_[-t[:, 1], t[:, 0]]; mt = np.ones(len(L))
    for i in range(1, len(L) - 1): a = L[i] - L[i - 1]; a = a / np.hypot(*a); mt[i] = min(1.6, 1 / max(.5, abs(n[i] @ np.array([-a[1], a[0]]))))
    D = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; e = np.ones(len(L)) if end >= 1 else np.clip(np.minimum(D, D[-1] - D) / 5., 0, 1) * (1 - end) + end; runs = [[]]
    for i in range(len(L)):
        try: hs = [hit2(T, *(L[i] + n[i] * mt[i] * o)) for o in (-w * e[i] / 2 - bur / 2, -w * e[i] / 2, 0, w * e[i] / 2, w * e[i] / 2 + bur / 2)]; assert all(q[0] is not None and q[0][1] > .05 for q in hs); hs = [(np.array(q), np.array(v)) for q, v in hs]
        except Exception: runs.append([]); continue
        if runs[-1] and np.linalg.norm(runs[-1][-1][2][0] - hs[2][0]) > 14: runs.append([])
        runs[-1].append(hs)
    for R in runs:
        if len(R) < 2: continue
        for mm, V, c in (('bur', [q + v * .05 for r in R for q, v in (r[0], r[4])], 2), (m, [q + v * d for r in R for (q, v), d in ((r[1], .03), (r[2], h), (r[3], .03))], 3)):
            F = [(i * c + j, i * c + j + 1, i * c + j + c + 1, i * c + j + c) for i in range(len(R) - 1) for j in range(c - 1)]
            for s in S:
                o = msh_([(q[0], s * q[1], q[2]) for q in V], F, M[mm]); b_ = bmesh.new(); b_.from_mesh(o.data); nn = sum((Vector(R[0][2][1]) * Vector((1, s, 1))).dot(f.normal) if 0 else (f.normal.y * s) for f in b_.faces)
                nn = sum(f.normal.dot(Vector((R[min(i // (c - 1), len(R) - 1)][2][1][0], s * R[min(i // (c - 1), len(R) - 1)][2][1][1], R[min(i // (c - 1), len(R) - 1)][2][1][2]))) for i, f in enumerate(b_.faces))
                if nn < 0: bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data)
                b_.free(); p.append(o)
def orn(p, T, k):
    for L in BL_[k]: vg(p, T, L, 1.5, .18, sm=3, end=1)
    for L in FL_[k]: vg(p, T, L, 1.32, .17, sm=4)
def lit(p, T, a, b, r, G=None, m='cya', bed='hal', k=1.75, h=.45):                                              # light pill: dark cut, coloured rim, bright core
    if bed: patch(p, T, stad(a, b, r * k * 1.14), .12, 'blk', g=5.); patch(p, T, stad(a, b, r * k), h * .6, bed, g=5.)
    patch(GLW if G is None else G, T, stad(a, b, r), h, m, g=5.)
def seam(p, T, L, w=1.3, m='blk', lit_='slh', off=(.9, 1.)):                                                   # panel gap with its bright far edge
    vg(p, T, L, w, .03, m, 0, .01, 1); vg(p, T, [(u + off[0], v + off[1]) for u, v in L], w * .7, .06, lit_, 0, .01, 1)
def brush_(m, lo=.8, hi=1.1):                                                                                # fine brushed grain along the gun, in colour and in shine
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (16, 3400, 3400); ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 1.; ns.inputs['Detail'].default_value = 3.; nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], ns.inputs['Vector'])
    for sk, l, h in (('Base Color', lo, hi), ('Roughness', 1.2, .82)):
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .3; mr.inputs[2].default_value = .7; mr.inputs[3].default_value = l; mr.inputs[4].default_value = h; nt.links.new(ns.outputs[0], mr.inputs[0]); k = b.inputs[sk]; src = k.links[0].from_socket if k.links else None
        if sk == 'Base Color':
            vm = nt.nodes.new('ShaderNodeVectorMath'); vm.operation = 'SCALE'; nt.links.new(mr.outputs[0], vm.inputs['Scale'])
            if src: nt.links.new(src, vm.inputs[0])
            else: vm.inputs[0].default_value = k.default_value[:3]
            nt.links.new(vm.outputs[0], k); m.name in BAKE and BAKE[m.name].update(color=vm.outputs[0])
        else:
            mm = nt.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; nt.links.new(mr.outputs[0], mm.inputs[1])
            if src: nt.links.new(src, mm.inputs[0])
            else: mm.inputs[0].default_value = k.default_value
            nt.links.new(mm.outputs[0], k); m.name in BAKE and BAKE[m.name].update(rough=mm.outputs[0])

def vg(p, T, P, w=1.7, h=.17, m='gld', sm=4, bur=1.3, end=.45, S=BOTH):                                        # gold inlay hairline: dark cut under a low lit ridge, tapering at both ends
    L = np.array(soft(P, sm) if sm and len(P) > 2 else P, float); L = np.array([a + (b - a) * i / k for a, b in zip(L, L[1:]) for k in [max(1, int(np.hypot(*(b - a)) / 4.5))] for i in range(k)] + [L[-1]]); k = np.r_[True, np.hypot(*np.diff(L, axis=0).T) > .15]; L = L[k]; K_ = [L[0]]
    for i in range(1, len(L) - 1):                                                                            # drop points a straight run does not need
        a, b = L[i] - K_[-1], L[i + 1] - L[i]
        if abs(math.atan2(a[0] * b[1] - a[1] * b[0], a @ b)) > .07 or np.hypot(*a) + np.hypot(*b) > 5: K_.append(L[i])
    L = np.array(K_ + [L[-1]])
    if len(L) < 2: return
    cl = math.dist(L[0], L[-1]) < .6; t = np.gradient(L, axis=0)
    for i in range(1, len(L) - 1): a, b = L[i] - L[i - 1], L[i + 1] - L[i]; t[i] = a / np.hypot(*a) + b / np.hypot(*b)
    if cl: a, b = L[-1] - L[-2], L[1] - L[0]; t[0] = t[-1] = a / np.hypot(*a) + b / np.hypot(*b)
    t /= np.hypot(*t.T)[:, None] + 1e-9; n = np.c_[-t[:, 1], t[:, 0]]; mt = np.ones(len(L))
    for i in range(1, len(L) - 1): a = L[i] - L[i - 1]; a = a / np.hypot(*a); mt[i] = min(1.6, 1 / max(.5, abs(n[i] @ np.array([-a[1], a[0]]))))
    D = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; e = np.ones(len(L)) if end >= 1 else np.clip(np.minimum(D, D[-1] - D) / 5., 0, 1) * (1 - end) + end; runs = [[]]
    for i in range(len(L)):
        try: hs = [hit2(T, *(L[i] + n[i] * mt[i] * o)) for o in (-w * e[i] / 2 - bur / 2, -w * e[i] / 2, 0, w * e[i] / 2, w * e[i] / 2 + bur / 2)]; assert all(q[0] is not None and q[0][1] > .05 for q in hs); hs = [(np.array(q), np.array(v)) for q, v in hs]
        except Exception: runs.append([]); continue
        if runs[-1] and np.linalg.norm(runs[-1][-1][2][0] - hs[2][0]) > 14: runs.append([])
        runs[-1].append(hs)
    for R in runs:
        if len(R) < 2: continue
        for mm, V, c in (('bur', [q + v * .07 for r in R for q, v in (r[0], r[4])], 2), (m, [q + v * d for r in R for (q, v), d in ((r[1], .1), (r[2], h + .1), (r[3], .1))], 3)):
            F = [(i * c + j, i * c + j + 1, i * c + j + c + 1, i * c + j + c) for i in range(len(R) - 1) for j in range(c - 1)]
            for s in S:
                o = msh_([(q[0], s * q[1], q[2]) for q in V], F, M[mm]); b_ = bmesh.new(); b_.from_mesh(o.data); nn = sum((Vector(R[0][2][1]) * Vector((1, s, 1))).dot(f.normal) if 0 else (f.normal.y * s) for f in b_.faces)
                nn = sum(f.normal.dot(Vector((R[min(i // (c - 1), len(R) - 1)][2][1][0], s * R[min(i // (c - 1), len(R) - 1)][2][1][1], R[min(i // (c - 1), len(R) - 1)][2][1][2]))) for i, f in enumerate(b_.faces))
                if nn < 0: bmesh.ops.reverse_faces(b_, faces=b_.faces); b_.to_mesh(o.data)
                b_.free(); p.append(o)
# ---- READ EM N WEEP: Aegis-6 light revolver. x mm back from the muzzle, z up from the bore; traced through the solved photo camera
def rndo(P, d=7., t=2):
    for _ in range(t):
        o = []
        for a, b, c in zip(P[-1:] + P[:-1], P, P[1:] + P[:1]):
            for q in (a, c): l = math.dist(b[:2], q[:2]); e = min(d, l * .3) / max(l, 1e-6); o.append((b[0] + (q[0] - b[0]) * e, b[1] + (q[1] - b[1]) * e))
        P = o; d *= .45
    return P
def ip(x, L): L = sorted(L); return float(np.interp(x, [a for a, _ in L], [b for _, b in L]))
def spn(x, L):                                                                                                # smooth version of ip
    L = sorted(L); K = cr_(L, 6); return float(np.interp(x, [a for a, _ in K], [b for _, b in K]))
def bb(p, o, b=.5, s=2, a=30): p.append(bevel(rl(tidy(o)), b, s, a)); return p[-1]
def zn(p, o, P, Y, m, b=.35, r=0, y0=None):                                                                    # skin copy trimmed to a photo outline, both flanks and over the top
    P = rndo(P, r) if r else P; Q = Q_(P, Y); o.data.materials.clear(); o.data.materials.append(M[m])
    if y0 is None: return bb(p, cut(o, yp(Q, -70, 70, M[m]), op='INTERSECT'), b)
    for s in BOTH: bb(p, cut(_dup2(o), yp(Q, *sorted((s * y0, s * 70)), M[m]), op='INTERSECT'), b)
    bpy.data.objects.remove(o)
def rc(o, m): o.data.materials.clear(); o.data.materials.append(M[m]); [setattr(f, 'material_index', 0) for f in o.data.polygons]; return o
def pl(p, P, Y, y0, y1, m, b=.6, r=0, S=BOTH, segs=2):                                                          # traced plate on both flanks
    P = rndo(P, r) if r else P; Q = Q_(P, Y)
    for s in S: bb(p, yp(Q, *sorted((s * y0, s * y1)), M[m]), b, segs, 28)
def thru(p, P, Y, m, b=.8, r=0, holes=(), segs=2, y=None):                                                     # traced block right through the gun
    P = rndo(P, r) if r else P; o = yp(Q_(P, Y), -(y or Y), y or Y, M[m])
    if holes: o = cut(o, *[yp(Q_(rndo(h, 5.), Y), -60, 60, M[m]) for h in holes])
    return bb(p, o, b, segs, 28)
def ins_(P, d):                                                                                                 # parallel inset that keeps the point count; pinched points settle at the local middle
    P = [np.array(q[:2], float) for q in P]; n = len(P); A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])); g = 1 if A > 0 else -1; o = []
    for i in range(n):
        a = P[i] - P[i - 1]; b = P[(i + 1) % n] - P[i]; a = a / max(np.hypot(*a), 1e-6); b = b / max(np.hypot(*b), 1e-6); m = np.array([-(a + b)[1], (a + b)[0]]) * g; m = m / max(np.hypot(*m), 1e-6); c = max(.5, float(np.dot(m, np.array([-a[1], a[0]]) * g))); o.append(P[i] + m * d / c)
    return [tuple(q) for q in o]
def pill(p, P, Y, m, r, y=None, n=5, face=.6):                                                                   # traced block with truly rounded flanks and a hair of crown on the face
    y = y or Y; Q = [tuple(q[:2]) for q in Q_(P, Y)]; T_ = [(y - r * (1 - math.sin(a)), r * (1 - math.cos(a))) for a in np.linspace(0, math.pi / 2, n + 1)]; R = [(y - .0, r + 1.6)] + T_[::-1]
    L = [(q_, d) for q_, d in R] + [(-q_, d) for q_, d in R[::-1]]; o = HL([[(a, q_, b) for a, b in ins_(Q, d)] for q_, d in L[1:-1]], m); p.append(o); return o

def lz(p, x0, z0, L, m, n=72): o = rl(axl((x0, 0, z0), (-1, 0, 0), L, M[m], n)); p.append(o); return o                   # lathe along the bore at height z0
def ribs(p, x0, x1, z0, r, n, h, w, m, taper=.8):                                                                # straight knurl: n raised bars round a barrel
    for i in range(n):
        a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a); t = lambda x, d, e: (x, c * (r + d) - s * e, z0 + s * (r + d) + c * e)
        p.append(hull3([t(x, d, e) for x, d, e in [(x0, -.5, -w), (x0, -.5, w), (x1, -.5, -w), (x1, -.5, w), (x0 - taper, h, -w * .62), (x0 - taper, h, w * .62), (x1 + taper, h, -w * .62), (x1 + taper, h, w * .62)]], M[m]))
def oct_(w, zt, zb, ct, cb): return [(0, zt), (w - ct, zt), (w, zt - ct), (w, zb + cb), (w - cb, zb), (0, zb)]

def ov(a, b, w, n=48, e=.72): a, b = np.array(a, float), np.array(b, float); c = (a + b) / 2; h = (b - a) / 2; return [(c[0] + h[0] * se(math.cos(t), e), w * se(math.sin(t), e), c[1] + h[1] * se(math.cos(t), e)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
def at(P, Y): return [tuple(q2(q[0], q[1], q[2] if len(q) > 2 else Y)) for q in P]                                  # px -> mm; a third number puts that point on its own depth (far-side edges)
def Xq_(u, v, y): return q2(u, v, y)[0]
def slab(p, F, I, y0, y1, m, b=.8, z=None):                                                                       # block whose flat faces are the outline I and whose sides fall away to the bigger outline F
    o = HL([[(x, y, z_) for x, z_ in Q] for y, Q in ((-y1, I), (-y0, F), (y0, F), (y1, I))], m); return bb(p, o, b, 2, 26)
def paint(o, B, ms):                                                                                              # crisp paint edges: the skin is really cut along each boundary (points front to back per z), then coloured zone by zone
    me = o.data; b_ = bmesh.new(); b_.from_mesh(me); O_ = Vector(at3(0, 0, 0)); ex, ez = Vector(at3(1, 0, 0)) - O_, Vector(at3(0, 0, 1)) - O_; kx, kz = ex.length_squared, ez.length_squared
    B = [sorted(((x, z) for x, z in P), key=lambda q: q[1]) for P in B]
    for P in B:
        for (x0, z0), (x1, z1) in zip(P, P[1:]):
            n = ex.normalized() * (z1 - z0) - ez.normalized() * (x1 - x0); F = []
            for f in b_.faces:
                Z = [(v.co - O_).dot(ez) / kz for v in f.verts]
                if max(Z) > z0 - 1e-4 and min(Z) < z1 + 1e-4: F.append(f)
            G = list({e for f in F for e in f.edges} | {v for f in F for v in f.verts}) + F; bmesh.ops.bisect_plane(b_, geom=G, plane_co=Vector(at3(x0, 0, z0)), plane_no=n.normalized(), dist=1e-7)
    me.materials.clear(); [me.materials.append(M[k]) for k in ms]
    fx_ = lambda P, z: float(np.interp(z, [q[1] for q in P], [q[0] for q in P]))
    for f in b_.faces:
        c = f.calc_center_median() - O_; x, z = c.dot(ex) / kx, c.dot(ez) / kz; f.material_index = sum(x < fx_(P, z) for P in B)
    b_.to_mesh(me); b_.free(); return o
def ln(L): return [tuple(q2(u, v, y)) for u, v, y in L]
def glowx(n, st, col):                                                                                            # light spill: the base colour is mixed toward col by an amount that runs along the bore
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ks = .001 if (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length > .1 else 1.; O_ = Vector(at3(0, 0, 0)); e = Vector(at3(1, 0, 0)) - O_; ge = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; nt.links.new(ge.outputs['Position'], d.inputs[0]); w = e / e.length_squared / ks; d.inputs[1].default_value = tuple(w); o0 = O_.dot(e) / e.length_squared
    st = sorted(st); a, b = st[0][0], st[-1][0]; mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = o0 + a; mr.inputs['From Max'].default_value = o0 + b; nt.links.new(d.outputs['Value'], mr.inputs['Value']); cr = N('ShaderNodeValToRGB'); el_ = cr.color_ramp.elements
    while len(el_) < len(st): el_.new(.5)
    for _ in (0, 1):
        for e_, (x, c) in zip(el_, st): e_.position = (x - a) / (b - a); e_.color = (c, c, c, 1)
    nt.links.new(mr.outputs[0], cr.inputs[0]); bc = pb_.inputs['Base Color']; mx_ = N('ShaderNodeMix'); mx_.data_type = 'RGBA'; nt.links.new(cr.outputs[0], mx_.inputs[0]); nt.links.new(bc.links[0].from_socket, mx_.inputs[6]); mx_.inputs[7].default_value = (*[(int(col[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1); nt.links.new(mx_.outputs[2], bc); BAKE[m.name]['color'] = mx_.outputs[2]
def crumbs(o, d=4.5):                                                                                             # drop slivers a boolean left behind
    b_ = bmesh.new(); b_.from_mesh(o.data); k = (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length; seen = set(); kill = []
    for v in b_.verts:
        if v in seen: continue
        st, g = [v], [v]; seen.add(v)
        while st:
            for e in st.pop().link_edges:
                for w in e.verts:
                    if w not in seen: seen.add(w); st.append(w); g.append(w)
        if max(max(q.co[i] for q in g) - min(q.co[i] for q in g) for i in range(3)) < d * k: kill += g
    bmesh.ops.delete(b_, geom=kill, context='VERTS'); b_.to_mesh(o.data); b_.free(); return o
def ptch_wear(n, col, thr=.6, soft=.03, big=46., small=2.6, k=.5, amt=.85, seed=0.):                                        # patchy wear: a broad cloud decides where, a fine grain gives it ragged chipped edges
    m = M[n]; nt = m.node_tree; N = nt.nodes.new; L = nt.links.new; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); mm = (Vector(at3(1, 0, 0)) - Vector(at3(0, 0, 0))).length; mm = mm * .001 if mm > .1 else mm
    ge = N('ShaderNodeNewGeometry'); of = N('ShaderNodeVectorMath'); of.operation = 'ADD'; of.inputs[1].default_value = (seed, seed * .7, seed * .3); L(ge.outputs['Position'], of.inputs[0]); O2 = []
    for w, d in ((big, 3), (small, 6)): t = N('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1 / (w * mm); t.inputs['Detail'].default_value = d; L(of.outputs[0], t.inputs['Vector']); O2.append(t.outputs[0])
    a = N('ShaderNodeMath'); a.operation = 'MULTIPLY'; a.inputs[1].default_value = 1 - k; L(O2[0], a.inputs[0]); b = N('ShaderNodeMath'); b.operation = 'MULTIPLY_ADD'; b.inputs[1].default_value = k; L(O2[1], b.inputs[0]); L(a.outputs[0], b.inputs[2])
    mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = thr - soft; mr.inputs['From Max'].default_value = thr + soft; mr.inputs['To Max'].default_value = amt; L(b.outputs[0], mr.inputs['Value'])
    bc = pb_.inputs['Base Color']; mx_ = N('ShaderNodeMix'); mx_.data_type = 'RGBA'; L(mr.outputs[0], mx_.inputs[0]); L(bc.links[0].from_socket, mx_.inputs[6]); mx_.inputs[7].default_value = (*[(int(col[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1); L(mx_.outputs[2], bc); BAKE[m.name]['color'] = mx_.outputs[2]
def bh(x0, x1, y, z0, z1, m, b=0): return bx(x0, x1, -y, y, z0, z1, m, b)
def sct(P, Y, S, m, x0=40, x1=-800):                                                                              # side outline (px at depth Y) x cross-section S (half section, mm): the real body shape
    o = yp(at(P, Y), -60, 60, M[m]); c = HL([[(x, y, z) for y, z in hs2(S)] for x in (x0, x1)], m); return cut(o, c, op='INTERSECT')
def surf(T, u, v, h=0.):                                                                                           # outermost hit of the photo ray on a list of trees
    B = None
    for t in T:
        try: q, n = hit2(t, u, v)
        except Exception: continue
        q = np.array(q, float) + np.array(n, float) * h
        if B is None or q[1] > B[1]: B = q
    return B
def gw(p, L, Y, w=.45, sm=3, m='gld', S=BOTH, h=0.):                                                              # gold wire laid in a flat wall (Y = number) or draped over real parts (Y = list of trees)
    Q = cr3([(u, v, 0) for u, v in L], sm) if sm and len(L) > 2 else [(u, v, 0) for u, v in L]
    if isinstance(Y, list):
        Q = [((a[0] + (b[0] - a[0]) * i / k), (a[1] + (b[1] - a[1]) * i / k)) for a, b in zip(Q, Q[1:]) for k in [max(1, int(math.dist(a, b) / 2.5))] for i in range(k)] + [Q[-1][:2]]; P = [surf(Y, q[0], q[1], h) for q in Q]; P = [q for q in P if q is not None]; P = [q for i, q in enumerate(P) if i == 0 or 0.02 < np.linalg.norm(q - P[i - 1]) < 9]
        if len(P) > 1: p.extend(rl(tubes([[(q[0], s * q[1], q[2]) for q in P]], w, M[m], 6)) for s in S)
        return
    for s in S: p.append(rl(tubes([[(q2(q[0], q[1], Y)[0], s * (Y + h), q2(q[0], q[1], Y)[1]) for q in Q]], w, M[m], 6)))
def orn(p, P, Y, k=1., n=9, border=1, seed=1, rmin=1.6, S=BOTH, w=.3):                                             # filigree field: packed double scrolls, linking stems and leaf ticks inside a traced border
    g = random.Random(seed); E = list(zip(P, P[1:] + P[:1])); U = [a for a, _ in P]; W_ = [b for _, b in P]
    def de(u, v):
        d = 1e9
        for (a, b), (c, e) in E: t = max(0, min(1, ((u - a) * (c - a) + (v - b) * (e - b)) / max((c - a) ** 2 + (e - b) ** 2, 1e-6))); d = min(d, math.hypot(u - a - t * (c - a), v - b - t * (e - b)))
        return d
    if border: gw(p, P + P[:1], Y, w * 1.35, 0, S=S)
    C = []
    for _ in range(n * 60):
        u, v = g.uniform(min(U), max(U)), g.uniform(min(W_), max(W_))
        if not inpoly(P, u, v): continue
        r = min([de(u, v) - .8] + [math.hypot(u - a, v - b) - c for a, b, c in C]); r = min(r, 7. * k)
        if r > rmin * (1. if len(C) > n * .5 else 1.5): C.append((u, v, r))
        if len(C) >= n: break
    for i, (u, v, r) in enumerate(C):
        a0 = g.uniform(0, 6.28); d = g.choice((-1, 1)); gw(p, [(u + r * (1 - w_ / 13) * math.cos(a0 + d * w_), v + r * (1 - w_ / 13) * math.sin(a0 + d * w_)) for w_ in np.linspace(0, 10.4, 20)], Y, w, 0, S=S)
        N_ = sorted(((math.hypot(u - a, v - b), a, b, c) for j, (a, b, c) in enumerate(C) if j != i))[:1]
        for q, a, b, c in N_: t = math.atan2(b - v, a - u); gw(p, [(u + r * math.cos(t + .8), v + r * math.sin(t + .8)), ((u + a) / 2 + (b - v) * .15, (v + b) / 2 - (a - u) * .15), (a - c * math.cos(t - .8), b - c * math.sin(t - .8))], Y, w * .9, 3, S=S)
def sbolt(p, u, v, Y, r, m='gld', boss=0, bm='pur', S=BOTH):                                                      # button screw in a seat, optional raised boss
    x, z = q2(u, v, Y)
    for s in S:
        a = lambda L, m: p.append(rl(axl((x, s * (Y - 1.5), z), (0, s, 0), L, M[m], 36)))
        if boss: a([(0, 0), (0, boss), (1.7, boss), (2.6, boss * .92), (3., boss * .8), (3., 0)], bm)
        t = 3. if boss else 1.5; a([(0, 0), (0, r * 1.18), (t + .25, r * 1.18), (t + .25, 0)], 'kkk'); a([(0, 0), (0, r), (t + .9, r), (t + 1.7, r * .72), (t + 1.8, r * .52), (t + .8, r * .46), (t + .8, 0)], m); p.append(rl(axl((x, s * (Y - 1.5), z), (0, s, 0), [(0, 0), (0, r * .44), (t + 1.1, r * .44), (t + 1.1, 0)], M['drk'], 6)))
def hol(p, u, v, Y, r, S=BOTH): x, z = q2(u, v, Y); p.extend(rl(axl((x, s * (Y - 1), z), (0, s, 0), [(0, 0), (0, r), (1.12, r), (1.12, 0)], M['kkk'], 24)) for s in S)
def pp(P, Y, y0, y1, m='kkk'): return [yp(at(P, Y), *sorted((s * y0, s * y1)), M[m]) for s in BOTH]                # cutters on both flanks
def quad(p, C, t, m, b=.4):                                                                                       # plate through four photo corners with their own depths
    A = [np.array(q3(*c)) for c in C]; n = np.cross(A[1] - A[0], A[3] - A[0]); n /= np.linalg.norm(n); n = n if n[0] > 0 else -n; bb(p, HL([[tuple(a - n * 2) for a in A], [tuple(a + n * t) for a in A]], m), b)
def pillu(c0, c1, w, n=8):                                                                                        # stadium outline between two px points
    d = np.array(c1, float) - c0; d /= np.hypot(*d); a = math.atan2(d[1], d[0]); return [(c1[0] + w * math.cos(a + t), c1[1] + w * math.sin(a + t)) for t in np.linspace(-math.pi / 2, math.pi / 2, n)] + [(c0[0] + w * math.cos(a + t), c0[1] + w * math.sin(a + t)) for t in np.linspace(math.pi / 2, 3 * math.pi / 2, n)]
def flare(P, Y, r):                                                                                                # through-hole cutter whose rims roll open like poured metal (P in mm)
    R_ = [(0, 0.)] + [(Y - r + r * math.sin(a), r * (1 - math.cos(a))) for a in np.linspace(0, math.pi / 2 * .94, 7)] + [(Y + 3, r * 1.02)]; C = np.mean(P, 0); L = [ins_(P, -d) for _, d in R_]
    if any(len(q) != len(P) for q in L): L = [[tuple(C + (np.array(q) - C) * (1 + d / 24)) for q in P] for _, d in R_]
    return HL([[(a, -y, b) for a, b in l] for (y, _), l in list(zip(R_, L))[::-1]] + [[(a, y, b) for a, b in l] for (y, _), l in list(zip(R_, L))[1:]], 'gun')
def _mirror(o):
    n = o.copy(); n.data = o.data.copy(); bpy.context.scene.collection.objects.link(n); ey = (Vector(at3(0, 1, 0)) - Vector(at3(0, 0, 0))).normalized()
    for v in n.data.vertices: v.co = v.co - ey * 2 * v.co.dot(ey)
    n.data.flip_normals(); return n
KP = .6                                                                                                            # mm per px of the traced side view; x = 0 at the front wings, z = 0 through the power cells
def XX(u): return (56 - u) * KP
def ZV(v): return (237 - v) * KP
def two(p, P, y0, y1, m, b=.4, seg=2): bb(p, yp(at(P, 0), y0, y1, M[m]), b, seg); bb(p, yp(at(P, 0), -y1, -y0, M[m]), b, seg)
def mid(p, P, y, m, b=.6, seg=2): bb(p, yp(at(P, 0), -y, y, M[m]), b, seg, 26)
def rec(u0, v0, u1, v1): return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
def hit2(T, u, v):
    A_, B_ = Vector(V3(u, v, 140)), Vector(V3(u, v, -10)); q = T.ray_cast(A_, (B_ - A_).normalized()); O, B = _bas(); n = q[1] if q[1].dot(A_ - B_) > 0 else -q[1]; n = np.array([n.dot(b) / b.length for b in B]); return np.array(mm_(q[0])), n
def smo(P, n=4): return [tuple(a[:2]) for a in cr3([(u, v, 0) for u, v in P + P[:1]], n)][:-1]
def ftc(p, T, t, a, b, h, m, bold=.05, S=BOTH, up=.05):                                                            # lettering laid on any wall, readable on both flanks
    A = np.array(q2(*a, 0)); B = np.array(q2(*b, 0)); d = B - A; L_ = np.hypot(*d); d /= L_; c = (A + B) / 2; n = np.array([d[1], -d[0]]); n = n if n[1] > 0 else -n
    for s in S:
        cu = bpy.data.curves.new('ft', 'FONT'); cu.body = t; cu.size = h * 1.38; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .12; cu.offset = bold; cu.resolution_u = 2; cu.font = bpy.data.fonts.load('C:/Windows/Fonts/bahnschrift.ttf', check_existing=True); ob = bpy.data.objects.new('ft', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update(); me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        X = [v.co.x for v in me.vertices]; k = L_ / (max(X) - min(X)); bm = bmesh.new(); bm.from_mesh(me); ob.to_mesh_clear(); bpy.data.objects.remove(ob); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.triangulate(bm, faces=bm.faces[:])
        for _ in range(2): E = [e for e in bm.edges if e.calc_length() > 1.8]; E and bmesh.ops.subdivide_edges(bm, edges=E, cuts=1); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
        V = []; Y_ = 0.; bm.verts.index_update()
        for v in bm.verts:
            q = c + d * v.co.x * k * s + n * v.co.y; hx = surf([T], 56 - q[0] / KP, 237 - q[1] / KP); Y_ = hx[1] if hx is not None else Y_; V.append((q[0], s * (Y_ + up + v.co.z), q[1]))
        F = [tuple(q.index for q in f.verts) for f in bm.faces]; bm.free(); o = msh_(V, F, M[m]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); p.append(rl(o))
def path3(L, st=.9):                                                                                               # smooth px path with depths -> evenly spaced mm points
    P = np.array([q3(*q) for q in cr3(L, 6)], float); d = np.r_[0, np.cumsum(np.linalg.norm(P[1:] - P[:-1], axis=1))]; n = max(6, int(d[-1] / st)); t = np.linspace(0, d[-1], n); return np.c_[[np.interp(t, d, P[:, i]) for i in range(3)]].T, t
def tub(p, L, r, m, seg=12, S=BOTH, st=1.6):
    P, _ = path3(L, st); p.extend(rl(tubes([[(a, s * b, c) for a, b, c in P]], r, M[m], seg)) for s in S)
def rope(p, L, r, m, S=BOTH, pitch=4.2):                                                                            # braided sleeve: three strands twisted round the path
    P, t = path3(L, .8); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; N_ = np.cross(T_, [0, 1, 0]); N_ /= np.linalg.norm(N_, axis=1)[:, None] + 1e-9; B_ = np.cross(T_, N_)
    for k in range(3):
        f = 2 * math.pi * (t / pitch + k / 3); Q = P + r * .5 * (np.cos(f)[:, None] * N_ + np.sin(f)[:, None] * B_); p.extend(rl(tubes([[(a, s * b, c) for a, b, c in Q]], r * .56, M[m], 6)) for s in S)
def knob(p, u, v, y0, y1, r, m, ring=None, S=BOTH, n=48):                                                           # turned disc on both flanks with an optional ring line
    x, z = q2(u, v, 0); R = r * KP; h = y1 - y0
    for s in S:
        p.append(rl(axl((x, s * y0, z), (0, s, 0), [(0, 0), (0, R), (h - .5, R), (h - .15, R - .15), (h, R - .5)] + ([(h, ring * KP + .35), (h - .45, ring * KP + .2), (h - .45, ring * KP - .2), (h, ring * KP - .35)] if ring else []) + [(h, 0)], M[m], n)))
def scr(p, u, v, y, r=1.3, m='brs', S=BOTH):                                                                        # small seated screw: cupped rim, dark ring, domed head with a slot
    x, z = q2(u, v, 0)
    for s in S:
        p.append(rl(axl((x, s * (y - .8), z), (0, s, 0), [(0, 0), (0, r * 1.25), (.95, r * 1.25), (1.05, r * 1.1), (.9, r), (.9, 0)], M[m], 24))); p.append(rl(axl((x, s * (y - .8), z), (0, s, 0), [(0, 0), (0, r * .82), (1.05, r * .82), (1.3, r * .5), (1.3, 0)], M['sil' if m == 'brs' else m], 24)))
def swirl(C, e1, e2, n, R, S=BOTH, arms=5):                                                                         # living spiral: glowing plate, spiral arms, white-hot heart
    C, e1, e2, n = [np.array(a, float) for a in (C, e1, e2, n)]
    for s in S:
        f = lambda q: (q[0], s * q[1], q[2])
        for k in range(24):
            big = k % 3 == 0; a0 = 2 * math.pi * k / 24; r1 = R * (1. if big else (.86, .74)[k % 3 - 1]); w0 = .14 if big else .3; L = [f(C + (e1 * math.cos(a0 + 3.9 * (1 - w) ** .9) + e2 * math.sin(a0 + 3.9 * (1 - w) ** .9)) * r1 * w + n * (.25 + .7 * (1 - w) ** 2)) for w in np.linspace(w0, 1, 18)]
            (GLW if big else GDR).append(rl(tubes([L], .3 if big else .24, M['cya' if big else 'org'], 6)))
        V = [f(C + n * 1.2)] + [f(C + (e1 * math.cos(t) + e2 * math.sin(t)) * R * q + n * h) for q, h in ((.14, 1.1), (.24, .2)) for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)]
        F = [(0, 1 + i, 1 + (i + 1) % 20) for i in range(20)] + [(1 + i, 21 + i, 21 + (i + 1) % 20, 1 + (i + 1) % 20) for i in range(20)]; GLW.append(rl(msh_(V, F, M['cya'])))
def gplate(P, m='org', G=None):                                                                                     # thin glowing plate from mm points
    P = [np.array(q, float) for q in P]; n = np.cross(P[1] - P[0], P[2] - P[0]); n /= np.linalg.norm(n); (GDR if G is None else G).append(rl(HL([[tuple(q - n * .3) for q in P], [tuple(q + n * .3) for q in P]], m)))

def rod(p, A, B, r, m, S=BOTH, n=14): tub(p, [A, ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2, (A[2] + B[2]) / 2), B], r, m, n, S)
def ccw2(P): return P if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) > 0 else P[::-1]
from mathutils.geometry import delaunay_2d_cdt as _cdt
def fx(o): bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
_J1 = J
def J(n, p):                                                                                                        # last look at every closed piece: volume must be positive, or its faces point inward and vanish in the game
    o = _J1(n, p); bm = bmesh.new(); bm.from_mesh(o.data); seen = set(); k = 0
    for f0 in bm.faces:
        if f0.index in seen: continue
        st = [f0]; seen.add(f0.index); I = []; op = False
        while st:
            f = st.pop(); I.append(f)
            for e in f.edges:
                op |= len(e.link_faces) != 2
                for g in e.link_faces:
                    if g.index not in seen: seen.add(g.index); st.append(g)
        if op: continue
        c = I[0].verts[0].co.copy(); vol = 0.
        for f in I: a = f.verts[0].co - c; vol += sum(a.dot((f.verts[i].co - c).cross(f.verts[i + 1].co - c)) for i in range(1, len(f.verts) - 1))
        if vol < 0: [f.normal_flip() for f in I]; k += 1
    if k: bm.to_mesh(o.data); o.data.update(); print('TURNED', n, k)
    bm.free(); return o
def crc(u, v, r, n=20, k=1.): return [(u + r * k * math.cos(t), v + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
def stq(A, B, w): d = np.array(B, float) - A; d /= np.hypot(*d); n = np.array((-d[1], d[0])) * w / 2; return [tuple(np.array(A) + n), tuple(np.array(B) + n), tuple(np.array(B) - n), tuple(np.array(A) - n)]
def pw(p, P, Y, y0, y1, m, b=.4, seg=2, S=BOTH):                                                                     # plate traced on the wall at depth Y
    for s in S: bb(p, yp(at(P, Y), *sorted((s * y0, s * y1)), M[m]), b, seg)
def th(p, P, Y, y, m, b=.6, seg=2, holes=()):                                                                       # block right through, traced at depth Y
    o = yp(at(P, Y), -y, y, M[m]); o = cut(o, *[yp(at(h, Y), -70, 70, M[m]) for h in holes]) if holes else o; return bb(p, o, b, seg, 26)
def kn(p, u, v, Y, L, m, n=36, S=BOTH):
    x, z = q2(u, v, Y); [p.append(rl(axl((x, s * Y, z), (0, s, 0), [(0, 0)] + L + [(0 if len(L) < 1 else L[-1][0], 0)], M[m], n))) for s in S]
def tin(P, E, inner):                                                                                               # triangles over an outline (E) with inner points; every point is (u, v, depth)
    A = list(E) + [q for q in inner if inpoly([e[:2] for e in E], q[0], q[1]) and min(math.dist(q[:2], e[:2]) for e in E) > 1.2]; B = []
    for q in A:
        if all(math.dist(q[:2], r[:2]) > .9 for r in B): B.append(q)
    n = sum(1 for q in B if q in E); vs, _, fs, *_r = _cdt([Vector(q[:2]) for q in B], [], [list(range(n))], 1, 1e-5)
    D = [min(B, key=lambda q: math.dist(q[:2], v))[2] for v in vs]; return [(v[0], v[1], d) for v, d in zip(vs, D)], [list(f) for f in fs]
def net(p, E, inner, back, mats, seed=1, drop=0., S=BOTH, deep=0, sm=None):                                                           # faceted relief solid; returns the near-side tree for draping
    V, F = tin(p, E, inner); g = random.Random(seed); c = {}
    for f in F:
        for a, b in zip(f, f[1:] + f[:1]): c[(a, b)] = 1
    rim = [(a, b) for a, b in c if (b, a) not in c]; n = len(V); mm = [q3(u, v, y - drop) for u, v, y in V]; col = [g.choice(mats) for _ in F]; T = None
    if deep: col = [(lambda y: 'puk' if y < 15. else 'pud' if y < 17. else 'pus' if y < 19. else 'pub' if y < 20. and g.random() < .5 else 'pua' if y < 21.7 else 'pul')(sum(V[i][2] for i in f) / 3) for f in F]
    for s in S:
        W = [(x, s * y, z) for x, y, z in mm] + [(x, s * back, z) for x, y, z in mm]; G = [list(f) for f in F] + [[i + n for i in f[::-1]] for f in F] + [[b, a, a + n, b + n] for a, b in rim]
        o = _mesh('net', W, G, M[mats[0]]); o = mat(o, M[mats[0]]); o.data.materials.clear(); [o.data.materials.append(M[m]) for m in dict.fromkeys(mats)]; ix = {m: i for i, m in enumerate(dict.fromkeys(mats))}
        for i, f in enumerate(o.data.polygons): f.material_index = ix[col[i]] if i < len(col) else 0
        o = rl(fx(o)); p.append(sm_(o, sm) if sm else o)
        if s == 1: T = tree(o)
    return T
def insuv(P, d):
    Q = ins_([q[:2] for q in P], d); return [(a, b, q[2]) for (a, b), q in zip(Q, P)] if len(Q) == len(P) else P
def plt(p, P, m, gap=1.1, h=.55, sl=1.2, under=1.5, S=BOTH):                                                         # armour plate: each corner at its own depth, sloped shoulders
    L = [[(u, v, y - under) for u, v, y in insuv(P, gap)], [(u, v, y - .15) for u, v, y in insuv(P, gap)], [(u, v, y + h) for u, v, y in insuv(P, gap + sl)]]
    for s in S: p.append(rl(fx(HL([[(lambda q: (q[0], s * q[1], q[2]))(q3(*c)) for c in l] for l in L], m))))
def sm_(o, a=.62):                                                                                                  # smooth shading with crisp creases
    for q in o.data.polygons: q.use_smooth = True
    o.data.set_sharp_from_angle(angle=a); return o
def dpoly(P, u, v): A = np.array([q[:2] for q in P], float); B = np.roll(A, -1, 0); D = B - A; t = np.clip(((np.array((u, v)) - A) * D).sum(1) / np.maximum((D ** 2).sum(1), 1e-9), 0, 1); return float(np.linalg.norm(np.array((u, v)) - A - t[:, None] * D, axis=1).min())
def body_(E, BL, rim=9., y0=13.):                                                                                    # flesh: soft union of tilted ellipsoids, rolled down to the bed at the outline
    def h(u, v):
        S = []
        for cu, cv, a, b, yc, H, *t in BL: t = math.radians(t[0]) if t else 0; x, y = u - cu, v - cv; q = ((x * math.cos(t) + y * math.sin(t)) / a) ** 2 + ((-x * math.sin(t) + y * math.cos(t)) / b) ** 2; S.append(yc + H * (1 - q) ** .7 if q < 1 else y0)
        m = max(S); y = m + .55 * math.log(sum(math.exp((q - m) / .55) for q in S)) - .3; k = min(1, dpoly(E, u, v) / rim) if inpoly([e[:2] for e in E], u, v) else 0; return y0 + (y - y0) * math.sqrt(1 - (1 - k) ** 2)
    return h
def dens(P, st): return [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for a, b in zip(P, P[1:] + P[:1]) for k in [max(1, round(math.dist(a[:2], b[:2]) / st))] for i in range(k)]
def shell(V3, F, back, col, mats, rimm, s, crease):                                                                    # near skin + wall + flat back, coloured face by face
    used = {(a, b) for q in F for a, b in zip(q, q[1:] + q[:1])}; nx_ = {a: b for a, b in used if (b, a) not in used}; N = len(V3); loops = []; left = dict(nx_)
    while left:
        a0 = next(iter(left)); L = [a0]; b = left.pop(a0)
        while b != a0 and b in left: L.append(b); b = left.pop(b)
        loops.append(L)
    ix = {}; W_ = [(x, s * y, z) for x, y, z in V3]
    for L in loops:
        for a in L: ix[a] = len(W_); W_.append((V3[a][0], s * back, V3[a][2]))
    G = [list(q) for q in F] + [[b, a, ix[a], ix[b]] for a, b in nx_.items()]                                       # the hidden back stays open; winding is set by hand so the skin always faces out
    o = _mesh('shell', W_, G, M[mats[0]]); o = mat(o, M[mats[0]]); o.data.materials.clear(); [o.data.materials.append(M[m]) for m in mats]
    for i, q in enumerate(o.data.polygons): q.material_index = mats.index(col[i] if i < len(col) else rimm)
    sg = sum(q.normal[1] * q.center[1] * q.area for q in o.data.polygons[:len(F)]); o.data.flip_normals() if sg < 0 else None; o.data.update(); return sm_(rl(o), crease)
def leaf(a, b, w):                                                                                                  # feather outline
    d = np.array(b[:2], float) - a[:2]; l = np.hypot(*d); d /= l; n = np.array((-d[1], d[0])); return [tuple(np.array(a[:2]) + d * l * t + n * w * k) for t, k in ((0, -.42), (.3, -.52), (.7, -.46), (.9, -.24), (1, 0), (.9, .24), (.7, .46), (.3, .52), (0, .42))]
def beast(p, E, PL, H, back=8., FE=()):                                                                                      # relief in one skin: panels stand proud behind a raised lip, grooves run between them
    pts = []; edges = []; E2 = dens(E, 4.); inn = lambda u, v: inpoly(E2, u, v); reg = []
    for P, m in PL:
        P = [q[:2] for q in P]; A = np.c_[np.array(P), np.ones(len(P))]; pl_ = np.linalg.lstsq(A, np.array([H(*q) for q in P]), rcond=None)[0]; reg.append((P, m, pl_, None))
    for a, b, w in FE: P = leaf(a, b, w); reg.append((P, 'rtm', None, (a, b, w)))
    def Z(u, v):                                                                                                    # one height for every point: flesh, flattened a little inside a panel, plus the lip-and-groove profile
        y = H(u, v); r = next((r for r in reg if inpoly(r[0], u, v)), None)
        if r is None: return y - .4
        k = min(1, dpoly(E2, u, v) / 5); d = dpoly(r[0], u, v)
        if r[3]:                                                                                                    # shingled feather: rises to its tip, roofed along the quill
            a, b, w = r[3]; D = np.array(b[:2], float) - a[:2]; l = np.hypot(*D); D /= l; e = np.array((u, v)) - a[:2]; t = float(e @ D) / l; h = abs(float(e[0] * -D[1] + e[1] * D[0])) / w; return y + k * (-.5 + 1.5 * t - 1.1 * h + (-.35 if h < .05 and t < .93 else 0) + float(np.interp(d, (0, .5), (-.45, 0))))
        return y + k * (max(-.7, min(.7, .6 * (float(r[2] @ (u, v, 1)) - y))) * min(1, d / 2.5) + float(np.interp(d, (0, .55, 1.15, 1.9, 2.8), (-.4, .34, .34, -.1, 0))))
    for u, v in E2: pts.append((u, v))
    n = len(E2)
    for d in (.9, 2., 3.6, 5.6): pts += [q[:2] for q in ins_(E2, d) if inn(*q[:2]) and abs(dpoly(E2, *q[:2]) - d) < .25]
    for k_, (P, m, _q, fe) in enumerate(reg):
        if fe: a, b, w = fe; pts += [q for q in ((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in np.linspace(.04, .96, 9)) if inn(*q) and next((r for r in reg if inpoly(r[0], *q)), None) is reg[k_]]
        c = np.mean(P, 0); top = dpoly(P, *c)
        for d in (.06, .55, 1.15, 1.9):
            if d > top * .8: continue
            Q = ins_(P, d)
            if len(Q) != len(P) or any(not inpoly(P, *q) for q in Q): continue
            Q = [q for q in dens(Q, 4.) if inn(*q) and dpoly(E2, *q) > .5 and next((r for r in reg if inpoly(r[0], *q)), None) is reg[k_]]; i0 = len(pts)
            if len(Q) < 3: continue
            pts += [tuple(q[:2]) for q in Q]; edges += [(i0 + i, i0 + (i + 1) % len(Q)) for i in range(len(Q)) if math.dist(Q[i], Q[(i + 1) % len(Q)]) < 6]
    U = [e[0] for e in E]; W = [e[1] for e in E]
    for i, u in enumerate(np.arange(min(U), max(U), 4.)):
        for v in np.arange(min(W) + (i % 2) * 2., max(W), 4.):
            if not inn(u, v) or dpoly(E2, u, v) < 7.2: continue
            r = next((q for q in reg if inpoly(q[0], u, v)), None)
            if r is None or dpoly(r[0], u, v) > 2.8: pts.append((u, v))
    vs, _, fs, ov_, *_r = _cdt([Vector(q) for q in pts], edges, [list(range(n))], 1, 1e-4); V = [(w[0], w[1], 12.6 if dpoly(E2, w[0], w[1]) < .05 else Z(w[0], w[1])) for w in vs]
    F = [list(q) for q in fs]; mm = [q3(*q) for q in V]; mats = ['rtk', 'rtm', 'rtd', 'rtg', 'rtr', 'gld', 'rte']; col = []
    for q in F:
        c = np.mean([V[i][:2] for i in q], 0); r = next((r for r in reg if inpoly(r[0], *c)), None)
        if r is None: col.append('rtk' if dpoly(E2, *c) < 2 else 'rtd'); continue
        d = dpoly(r[0], *c); col.append('rtk' if d < .4 else (('gld' if r[1] == 'rtg' else 'rte') if d < (1. if r[3] else 1.3) else r[1]))
    for s in BOTH: p.append(shell(mm, F, back, col, mats, 'rtk', s, .5))
def gwd(p, L, H, w=.3, m='gld', h=.3, sm=4):                                                                          # inlay wire riding the body
    Q = cr3([(u, v, 0) for u, v in L], sm) if len(L) > 2 else [(L[0][0] + (L[1][0] - L[0][0]) * t, L[0][1] + (L[1][1] - L[0][1]) * t, 0) for t in (0, .33, .67, 1)]
    for s in BOTH: p.append(rl(tubes([[(lambda c: (c[0], s * c[1], c[2]))(q3(q[0], q[1], H(q[0], q[1]) + h)) for q in Q]], w, M[m], 6)))
def curl(c, r, a, turns=1.6, k=1, n=16, tail=None):                                                                 # volute; a tail runs into it on the tangent
    if tail:
        d = max(math.dist(c, tail), r * 1.02); ph = math.atan2(tail[1] - c[1], tail[0] - c[0]); B = []
        for g in (1, -1): b = ph + g * math.acos(min(1, r / d)); q = (c[0] + r * math.cos(b), c[1] + r * math.sin(b)); B.append(((q[0] - tail[0]) * -k * math.sin(b) + (q[1] - tail[1]) * k * math.cos(b), b))
        a = max(B)[1]
    L = [(c[0] + r * (1 - .82 * t) * math.cos(a + k * t * turns * 6.283), c[1] + r * (1 - .82 * t) * math.sin(a + k * t * turns * 6.283)) for t in np.linspace(0, 1, n)]; return ([tail] if tail else []) + L
def eye(p, u, v, y, r=2.6):
    for s in BOTH: x, _, z = q3(u, v, y); p.append(rl(axl((x, s * (y - 1), z), (0, s, 0), [(0, 0), (0, r * .5), (1.6, r * .5), (1.6, 0)], M['blk'], 20))); GLW.append(rl(axl((x, s * (y + .2), z), (0, s, 0), [(0, 0), (0, r * .36), (.7, r * .34), (1., r * .18), (1.05, 0)], M['cya'], 16)))
def claw(p, L, r0, m='rtd'):                                                                                        # tapering claw or limb through (u, v, depth)
    Q = [Vector(q) for q in cr3([q3(*q) for q in L], 6)]; n = len(Q); R_ = []
    for i, c in enumerate(Q):
        t = (Q[min(i + 1, n - 1)] - Q[max(i - 1, 0)]).normalized(); a = t.cross(Vector((0, 1, 0))).normalized(); b = t.cross(a); r = r0 * (1 - .72 * (i / (n - 1)) ** 1.3); R_.append([tuple(c + a * r * math.cos(w) + b * r * math.sin(w)) for w in np.linspace(0, 6.2832, 12, endpoint=False)])
    for s in BOTH: p.append(rl(fx(HL([[(x, s * y, z) for x, y, z in l] for l in R_], m))))
def ear(p, P, y, m='rtm'):                                                                                          # cupped ear: rolled rim over a dark bowl
    pw(p, P, y, y - 9, y - .7, 'rtg', .3, 1); K = P + P[:1]
    for s in BOTH: p.append(rl(tubes([[(lambda c: (c[0], s * c[1], c[2]))(q3(u, v, y)) for u, v, _ in cr3([(a, b, 0) for a, b in K], 4)]], .78, M[m], 8)))
def ham(p, cu, cv, k, Y, Y0, Y1, m, S=BOTH):                                                                        # own maker's mark: hammer head over a struck spark with stepped wings
    for P in ([(-35, -21), (-25, -27), (21, -32), (35, -25), (35, -7), (21, -1), (-25, 3), (-35, -3)], [(-6, 5), (6, 4), (9, 41), (1, 50), (-5, 42)], [(-63, -43), (-5, -46), (-5, -40), (-55, -36)], [(-51, -32), (-9, -36), (-9, -31), (-43, -27)], [(3, -47), (63, -51), (55, -44), (3, -40)], [(5, -36), (45, -40), (39, -35), (6, -32)]): pw(p, [(cu + a * k, cv + b * k) for a, b in P], Y, Y0, Y1, m, .05, 1, S)

def painty(o, xs, fn):                                                                                              # enamel by station along the gun: split at each x, colour the base faces
    V = lambda q: Vector(at3(*q)); bm = bmesh.new(); bm.from_mesh(o.data); nx = (V((1, 0, 0)) - V((0, 0, 0))).normalized()
    for x in xs: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-7, plane_co=V((x, 0, 0)), plane_no=nx)
    N = {}; k = len(o.data.materials)
    for q in bm.faces:
        if q.material_index: continue
        c = mm_(q.calc_center_median()); m = fn(c[0], c[2])
        if not m: continue
        if m not in N: N[m] = k; k += 1; o.data.materials.append(M[m])
        q.material_index = N[m]
    bm.to_mesh(o.data); bm.free(); return o

def vine(p, L, Y, r0, r1, n, w=.32, side=1, poly=None, m='gld', h=.12, dots=1):
    C = [np.array(q[:2]) for q in cr3([(u, v, 0) for u, v in L], 8)]; ds_ = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(C, C[1:])])]; at_ = lambda t: np.array([np.interp(t * ds_[-1], ds_, [c[k] for c in C]) for k in (0, 1)]); gw(p, [tuple(c) for c in C[::3] + ([C[-1]] if (len(C) - 1) % 3 else [])], Y, w, 3, m, h=h)
    for i in range(n):                                                                                              # each branch leaves the stem early, sweeps out and winds up; a small leaf fills the fork
        t = (i + .75) / n; r0_ = r0 + (r1 - r0) * i / max(1, n - 1); k = side * (1 if i % 2 else -1); q = at_(min(1, t)); d = at_(min(1, t + .03)) - at_(t - .03); d = d / max(np.hypot(*d), 1e-6); nn = np.array((-d[1], d[0])) * k
        for z_ in (1., .82, .66, .5):
            r = r0_ * z_; c = q + nn * r * 1.12; tl = at_(max(0, t - 2.6 * r / ds_[-1])); Q = curl(tuple(c), r, 0, 1.75, k, 24, tuple(tl))
            if not poly or all(inpoly(poly, *z) for z in Q[1:]): break
        else: continue
        gw(p, Q, Y, w, 3, m, h=h)
        if dots and r > 2.6: a_ = q - nn * .3; b_ = a_ - nn * r * .62 + d * r * .8; gw(p, [tuple(a_), tuple((a_ + b_) / 2 - nn * r * .12), tuple(b_)], Y, w * 1.35, 3, m, h=h)

def checkr(n, c, lo, hi, rad=None, zc=0):                                                                    # true 2x2 twill: tows counted along the bore and round the tube (rad) or up the wall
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
    k = ma('LESS_THAN', ma('FLOORED_MODULO', ma('ADD', ma('FLOOR', a), ma('FLOOR', b)), 2), .5); fa = ma('ABSOLUTE', ma('SUBTRACT', ma('FRACT', b), .5)); sh = ma('SUBTRACT', 1.0, ma('MULTIPLY', fa, 1.1)); va = ma('ADD', lo, ma('MULTIPLY', ma('MULTIPLY', k, sh), hi - lo))
    cb = N('ShaderNodeCombineXYZ'); [nt.links.new(va, cb.inputs[i]) for i in range(3)]; bc = pb_.inputs['Base Color']; mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; nt.links.new(bc.links[0].from_socket, mu.inputs[0]); nt.links.new(cb.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], bc); BAKE[m.name]['color'] = mu.outputs[0]
GST = [3.2]
def tre(o): t = tree(o); bpy.data.objects.remove(o, do_unlink=True); return t                                      # tree of a helper body that must not stay in the scene
def gw(p, L, Y, w=.45, sm=3, m='gld', S=BOTH, h=0.):                                                              # same gold wire, four-sided and stepped wider: this launcher carries metres of it
    w = w * 1.22; Q = cr3([(u, v, 0) for u, v in L], sm) if sm and len(L) > 2 else [(u, v, 0) for u, v in L]
    if isinstance(Y, list):
        Q = [((a[0] + (b[0] - a[0]) * i / k), (a[1] + (b[1] - a[1]) * i / k)) for a, b in zip(Q, Q[1:]) for k in [max(1, int(math.dist(a, b) / GST[0]))] for i in range(k)] + [Q[-1][:2]]; P = [surf(Y, q[0], q[1], h) for q in Q]; P = [q for q in P if q is not None]; P = [q for i, q in enumerate(P) if i == 0 or 0.02 < np.linalg.norm(q - P[i - 1]) < 14]
        if len(P) > 1: p.extend(rl(tubes([[(q[0], s * q[1], q[2]) for q in P]], w, M[m], 3)) for s in S)
        return
    for s in S: p.append(rl(tubes([[(q2(q[0], q[1], Y)[0], s * (Y + h), q2(q[0], q[1], Y)[1]) for q in Q]], w, M[m], 3)))
def on(p, T, L, w, m, h=.05): gw(p, L, T, w, 0, m, h=h)
def rnd(P, r=5., n=5):                                                                                              # round the corners of a traced outline; r = one radius, or {index: radius}
    Q = []
    for i, b in enumerate(P):
        a, c = P[i - 1], P[(i + 1) % len(P)]; q = r.get(i, 0) if isinstance(r, dict) else r; b_ = np.array(b[:2], float); da, dc = np.array(a[:2], float) - b_, np.array(c[:2], float) - b_; la, lc = np.hypot(*da), np.hypot(*dc); k = min(q, la * .46, lc * .46)
        if k < .4: Q.append(tuple(b_)); continue
        s0, s1 = b_ + da / la * k, b_ + dc / lc * k; Q += [tuple((1 - t) ** 2 * s0 + 2 * t * (1 - t) * b_ + t * t * s1) for t in np.linspace(0, 1, n)]
    return Q
def dr(p, T, P, h, mats, fn=None, under=1.2, st=4., crease=.6, S=BOTH, edge=.5):                                      # plate laid over a curved body: outline and inside follow the surface at height h, rim rolled
    E2 = dens([q[:2] for q in P], 3.); pts = [tuple(q) for q in E2] + [q[:2] for q in ins_(E2, 1.) if inpoly(E2, *q[:2]) and dpoly(E2, *q[:2]) > .7]; U = [q[0] for q in E2]; W = [q[1] for q in E2]
    for i, u in enumerate(np.arange(min(U), max(U), st)):
        for v in np.arange(min(W) + (i % 2) * st / 2, max(W), st): pts += [(u, v)] if inpoly(E2, u, v) and dpoly(E2, u, v) > 2. else []
    vs, _, fs, ov_, *_r = _cdt([Vector(q) for q in pts], [], [list(range(len(E2)))], 1, 1e-4); H = [None if (a := surf(T, q[0], q[1], h - (edge if dpoly(E2, *q) < .3 else 0))) is None else tuple(map(float, a)) for q in vs]; F = [list(f) for f in fs if all(H[i] is not None for i in f)]; keep = sorted({i for f in F for i in f}); ix = {a: i for i, a in enumerate(keep)}; F = [[ix[i] for i in f] for f in F]; V3 = [H[i] for i in keep]; UV = [tuple(vs[i]) for i in keep]
    col = [fn(*np.mean([UV[i] for i in f], 0)) if fn else mats[0] for f in F]; [p.append(shell(V3, F, min(q[1] for q in V3) - under, col, mats, mats[0], s, crease)) for s in S]
def glw(L, Y, w, h=0., sm=3): Q = []; gw(Q, L, Y, w, sm, 'cya', h=h); GLW.extend(Q)
def crv(a, b, R, zc=-17., n=8, x0=0, x1=0): return [(x0 + (x1 - x0) * i / n, R * math.cos(math.radians(a + (b - a) * i / n)), zc + R * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]
def onto(o, R, Y, zc=-17.):                                                                                         # bend flat lettering round the drum
    for v in o.data.vertices: q = mm_(v.co); s = 1 if q[1] > 0 else -1; v.co = Vector(at3(q[0], s * (math.sqrt(max(1, R * R - (q[2] - zc) ** 2)) + abs(q[1]) - Y), q[2]))
    return o
def skt(p, u, v, y, r, m='pur'): kn(p, u, v, y, [(0, r), (.9, r), (1.2, r - .3)], m, 32); kn(p, u, v, y + .8, [(0, r * .62), (.55, r * .62)], 'kkk', 28); kn(p, u, v, y + .9, [(0, r * .5), (.5, r * .5)], 'gst', 6)

ONE = (1,)
def glo(L, Y, w, sm=3, S=BOTH): Q = []; gw(Q, L, Y, w, sm, 'org', S, .05); GDR.extend(Q)
def ray_(P, y0, y1, m='blk', S=BOTH):                                                                               # window cutter that follows the camera ray, so the hole lands exactly on the traced outline
    return [HL([[(a, s * b, c) for a, b, c in [q3(u, v, y) for u, v in P]] for y in (y0, y1)], m) for s in S]
def hexm(p, W, R, zc, m, pitch=4.8, S=BOTH):                                                                        # honeycomb skin on a cylinder, kept to a traced window
    u0, u1 = min(q[0] for q in W) - 4, max(q[0] for q in W) + 4; v0, v1 = min(q[1] for q in W) - 4, max(q[1] for q in W) + 4; xa, xb = q2(u1, v0, R * .8)[0] - 8, q2(u0, v0, R * .8)[0] + 8
    c_ = np.mean(np.array(W, float), 0); big = [tuple(np.array(q, float) + (np.array(q, float) - c_) / max(1e-6, np.hypot(*(np.array(q, float) - c_))) * 4.) for q in W]; V = []; F = []; ix = {}
    def P_(x, t, r): return (x, r * math.cos(t), zc + r * math.sin(t))
    def add(k, q):
        if k not in ix: ix[k] = len(V); V.append(q)
        return ix[k]
    dx, dt = pitch * .866, pitch; nr = int((xb - xa) / dx); nt = int(R * 2.9 / dt)
    for i in range(nr):
        for j in range(nt):
            x = xa + i * dx; a = -1.45 * R + (j + .5 * (i % 2)) * dt; t = a / R; q = P_(x, t, R); u, v = CAM.proj(*q)
            if not inpoly(big, u, v): continue
            o_, n_, b_ = [], [], []
            for k in range(6):
                an = k * math.pi / 3; ex, ea = math.cos(an) * pitch / 1.732, math.sin(an) * pitch / 1.732; X, A = x + ex, a + ea; o_.append(add(('o', round(X, 1), round(A, 1)), P_(X, A / R, R))); X, A = x + ex * .74, a + ea * .74; n_.append(add((i, j, k, 0), P_(X, A / R, R))); b_.append(add((i, j, k, 1), P_(X, A / R, R - 1.1)))
            for k in range(6): h = (k + 1) % 6; F += [[o_[k], o_[h], n_[h], n_[k]], [n_[k], n_[h], b_[h], b_[k]]]
    for s in S:
        o = mat(_mesh('hex', [tuple(at3(a, s * b, c)) for a, b, c in V], [tuple(f) for f in F], M[m]), M[m]); g = o.data.polygons[0]; c0 = at3(0, 1, 0); c1 = at3(0, 0, 0); n = Vector(c0) - Vector(c1); sg = sum(o.data.polygons[i].normal.dot(n) * s for i in range(0, len(F), 2)); o.data.flip_normals() if sg < 0 else None; o.data.update(); p.append(o)
def lace(p, T, L, w, m='gld', S=BOTH, h=.05, wd=.3):                                                                # running scroll along a strip: a wave with a curl in each hollow, between two edge lines
    C = [np.array(q[:2]) for q in cr3([(u, v, 0) for u, v in L], 8)]; ds = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(C, C[1:])])]; at_ = lambda t: np.array([np.interp(t, ds, [c[k] for c in C]) for k in (0, 1)]); n = max(2, int(ds[-1] / (w * 1.35))); W = []
    for i in range(n * 4 + 1): t = ds[-1] * i / (n * 4); d = at_(min(ds[-1], t + 1)) - at_(max(0, t - 1)); d /= max(1e-6, np.hypot(*d)); nn = np.array((-d[1], d[0])); W.append(tuple(at_(t) + nn * w * .34 * math.sin(i * math.pi / 2)))
    GST[0] = 2.; C2 = [tuple(2 * at_(ds[-1] * i / (n * 4)) - np.array(q)) for i, q in enumerate(W)]; gw(p, W, T, wd * 1.4, 4, m, S, h); gw(p, C2, T, wd * 1.4, 4, m, S, h)
    for i in range(n): t = ds[-1] * (i + .5) / n; d = at_(min(ds[-1], t + 1)) - at_(max(0, t - 1)); d /= max(1e-6, np.hypot(*d)); nn = np.array((-d[1], d[0])); [gw(p, [tuple(at_(t + e * ds[-1] / n * .25) - nn * e * w * .12 + np.array((math.cos(a), math.sin(a))) * w * .2 * (1 - a * .1)) for a in np.linspace(0, 5.6, 8)], T, wd * 1.05, 0, m, S, h) for e in (-1, 1)]; GST[0] = 3.2
def edge2(p, T, P, w=.4, m='gld', S=BOTH, h=.05): gw(p, P, T, w * 1.3, 0 if tuple(P[0]) == tuple(P[-1]) else 3, m, S, h)

def rows(H, k=7): return [q for a, b in zip(H, H[1:]) for q in ([(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for i in range(k)] if abs(a[1] - b[1]) > 20 else [a])] + [H[-1]]
def usec(hw, zt, zb, r1, r2, n=8):                                                                                  # half section: top corner r1, bottom corner r2
    A = [(hw - r1 + r1 * math.sin(t), zt - r1 + r1 * math.cos(t)) for t in np.linspace(0, math.pi / 2, n)]; B = [(hw - r2 + r2 * math.cos(t), zb + r2 - r2 * math.sin(t)) for t in np.linspace(0, math.pi / 2, n)]; return [(0, zt)] + A + B + [(0, zb)]
def gv(o, Y, L, w=1., d=.55, m='nvd'):                                                                              # engraved line: every leg cut into both walls
    for A, B in zip(L, L[1:]): e = np.array(B, float) - A; e /= np.hypot(*e); o = cut(o, *[yp(at(stq(tuple(np.array(A) - e * w * .45), tuple(np.array(B) + e * w * .45), w), Y), *sorted((s * (Y - d), s * (Y + 6))), M[m]) for s in BOTH])
    return o
_HL0 = HL
_fx0 = fx
def fx(o):                                                                                                          # outward normals, judged by the enclosed volume and not by a guess
    _fx0(o); b = bmesh.new(); b.from_mesh(o.data)
    if b.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(b, faces=b.faces[:]); b.to_mesh(o.data); o.data.update()
    b.free(); return o
def HL(S, m):                                                                                                       # loft whose end caps are ear-clipped at once, so hollow outlines never get bridged
    o = _HL0(S, m); b = bmesh.new(); b.from_mesh(o.data); ng = [f for f in b.faces if len(f.verts) > 4]; bmesh.ops.triangulate(b, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP'); b.to_mesh(o.data); b.free(); return fx(o)
_ct0 = cut
def outw(o):
    b = bmesh.new(); b.from_mesh(o.data)
    if b.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(b, faces=b.faces[:]); b.to_mesh(o.data); o.data.update()
    b.free(); return o
def cut(o, *cs, **k):                                                                                               # one cutter at a time, and the solid is put right side out after each
    for c in cs: o = outw(_ct0(o, c, **k))
    return o
def pill(P, Y, r, m, n=5):                                                                                        # plate whose rims are rounded in the shape itself (P in mm)
    A = np.array(P, float); k = len(A); ar = sum(A[i][0] * A[(i + 1) % k][1] - A[(i + 1) % k][0] * A[i][1] for i in range(k)); g = 1 if ar > 0 else -1
    t = np.roll(A, -1, 0) - A; t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9; nn = np.stack([-t[:, 1], t[:, 0]], 1) * g; b = nn + np.roll(nn, 1, 0); b /= np.linalg.norm(b, axis=1)[:, None]; b /= np.maximum(.5, (b * nn).sum(1))[:, None]
    S = [(-Y + r * (1 - math.sin(a)), r * (1 - math.cos(a))) for a in np.linspace(math.pi / 2, 0, n)]; S = S + [(-y, i) for y, i in S[::-1]]
    Rw = [[(x, y, z) for x, z in A + b * i] for y, i in S]; n = len(Rw); F = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k)]
    C2 = A + b * r; vs, _, fs, og, *_r = _cdt([Vector(q) for q in C2], [], [list(range(k))], 1, 1e-6); mp = [(o_[0] if len(o_) else min(range(k), key=lambda i: math.dist(C2[i], v))) for v, o_ in zip(vs, og)]
    for f in fs: t_ = [mp[i] for i in f]; F += [tuple(t_), tuple((n - 1) * k + i for i in t_[::-1])] if len(set(t_)) == len(t_) else []
    return fx(mat(_mesh('pl', [tuple(at3(*q)) for r_ in Rw for q in r_], F, M[m]), M[m]))
def pls(p, P, Y, r, m, n=5, holes=()): o = pill(at(P, Y), Y, r, m, n); o = cut(o, *holes) if holes else o; p.append(rl(o)); return o
def pad(p, P, y0, y1, m, r=.6, n=4, S=BOTH, G=None):                                                                # raised pad on each flank with a rolled rim
    A = at(P, y1); q = ins_(A, 0)
    for s in S:
        L = [(y0, 0)] + [(y1 - r + r * math.sin(a), r * (1 - math.cos(a))) for a in np.linspace(0, math.pi / 2, n)]; o = rl(HL([[(x, s * y, z) for x, z in ([tuple(k) for k in ins_(A, i)] if i > 1e-6 else A)] for y, i in L], m)); (p if G is None else G).append(o)
bx = lambda a, b, c, d, r=0: rnd([(a, b), (c, b), (c, d), (a, d)], r) if r else [(a, b), (c, b), (c, d), (a, d)]
def band(L, w, k=0):                                                                                                # ribbon outline of even width round a traced path
    Q = np.array([q[:2] for q in (cr3([(u, v, 0) for u, v in L], k) if k else L)], float); t = np.gradient(Q, axis=0); t /= np.hypot(*t.T)[:, None] + 1e-9; n = np.stack([-t[:, 1], t[:, 0]], 1) * w / 2; return [tuple(q) for q in Q + n] + [tuple(q) for q in (Q - n)[::-1]]
def cap(A, B, r, n=9):                                                                                              # capsule outline between two photo points
    a = math.atan2(B[1] - A[1], B[0] - A[0]); return [(B[0] + r * math.cos(a + t), B[1] + r * math.sin(a + t)) for t in np.linspace(-math.pi / 2, math.pi / 2, n)] + [(A[0] + r * math.cos(a + t), A[1] + r * math.sin(a + t)) for t in np.linspace(math.pi / 2, 1.5 * math.pi, n)]
def rib(p, L, Y, w, m, h=.7, k=0, y0=None, r=.35): pad(p, band(L, w, k), Y - 2 if y0 is None else y0, Y + h, m, r, 4)
def scr(p, u, v, Y, r=2.6): kn(p, u, v, Y - .6, [(0, r), (.9, r), (1.2, r - .3), (1.2, r * .72)], 'stl', 28); kn(p, u, v, Y - .2, [(0, r * .7), (.45, r * .7)], 'blk', 6)
def lay(T, P, h, st=3., jit=0., seed=1):                                                                            # triangulated patch lying on the skin
    g = random.Random(seed); E2 = dens([q[:2] for q in P], 3.); pts = [tuple(q) for q in E2]; U = [q[0] for q in E2]; W = [q[1] for q in E2]
    for i, u in enumerate(np.arange(min(U), max(U), st)):
        for v in np.arange(min(W) + (i % 2) * st / 2, max(W), st): q = (u + g.uniform(-1, 1) * jit * st * .4, v + g.uniform(-1, 1) * jit * st * .4); pts += [q] if inpoly(E2, *q) and dpoly(E2, *q) > st * .45 else []
    vs, _, fs, *_r = _cdt([Vector(q) for q in pts], [], [list(range(len(E2)))], 1, 1e-4); H = [None if (a := surf(T, q[0], q[1], h + (g.uniform(-1, 1) * jit * .45 if jit and dpoly(E2, *q) > .5 else 0))) is None else tuple(map(float, a)) for q in vs]
    F = [list(f) for f in fs if all(H[i] is not None for i in f)]; keep = sorted({i for f in F for i in f}); ix = {a: i for i, a in enumerate(keep)}; return [H[i] for i in keep], [[ix[i] for i in f] for f in F], [tuple(vs[i]) for i in keep]
def trough(T, P, d, m):                                                                                             # cutter whose floor follows the skin at depth d
    V, F, _ = lay(T, P, -d, 4.); n = len(V); c = {(a, b) for f in F for a, b in zip(f, f[1:] + f[:1])}; rim = [(a, b) for a, b in c if (b, a) not in c]; out = []
    for s in BOTH: out.append(fx(mat(_mesh('tr', [tuple(at3(x, s * y, z)) for x, y, z in V] + [tuple(at3(x, s * (y + 14), z)) for x, y, z in V], [tuple(f) for f in F] + [tuple(n + i for i in f[::-1]) for f in F] + [(b, a, n + a, n + b) for a, b in rim], M[m]), M[m])))
    return out
def crys(p, T, P, d, vio, seed=1):                                                                                  # crushed-crystal inlay: random facets, cyan or violet by position
    g = random.Random(seed); V, F, U = lay(T, ins_(P, .7), -d, 2.6, 1., seed); C = ['cy0', 'cy1', 'cy2', 'cy3', 'cy1', 'cy4']; W = ['cv0', 'cv1', 'cv2', 'cv3', 'cv1', 'cy3']; col = []
    for f in F: u = sum(U[i][0] for i in f) / 3; k = min([abs(u - (a + b) / 2) - (b - a) / 2 for a, b in vio] or [99]); col.append(g.choice(W if k < g.uniform(-7, 7) else C))
    [p.append(shell(V, F, min(q[1] for q in V) - 1., col, sorted(set(col)), col[0], s, 0.)) for s in BOTH]
def fq(u, v, x=0.):                                                                                                  # photo point on a plane across the bore: (y, z)
    a, b = q2(u, v, 0), q2(u, v, 10); y = (x - a[0]) / (b[0] - a[0]) * 10; c = q2(u, v, y); d = q2(u, v, y + 1); y += (x - c[0]) / (d[0] - c[0]); return y, q2(u, v, y)[1]
def ring(H, r=.8, n=4): return rnd(list(H) + [(-y, z) for y, z in H[::-1] if abs(y) > 1e-6], r, n)
def loft(xs, sec, m, r=.8): return HL([[(x, y, z) for y, z in ring(sec(x), r)] for x in xs], m)
def hawk(p, cu, cv, k, Y, m, h=.14, T=None):                                                                        # own falcon mark: fanned flight feathers, wedge tail
    e = lambda a, b: (cu + k * (a + .07 * -b), cv - k * (b + .186 * a)); Q = []
    for s in (1, -1):
        for (a, b), (c, d), w in (((.13, .1), (1.02, 1.), .15), ((.13, -.03), (.92, .66), .13), ((.12, -.15), (.78, .36), .12), ((.1, -.26), (.6, .1), .11), ((.08, -.36), (.42, -.12), .09)): Q.append([e(s * a, b - w), e(s * a, b + w * .5), e(s * (a + (c - a) * .55), b + (d - b) * .5 + w * .55), e(s * c, d), e(s * (a + (c - a) * .62), b + (d - b) * .5 - w * .5)])
        Q.append([e(s * .03, -.62), e(s * .3, -.74), e(s * .2, -.86), e(s * .03, -.78)])
    Q.append([e(0, .34), e(.1, .24), e(.17, .02), e(.13, -.5), e(.06, -.84), e(0, -1.12), e(-.06, -.84), e(-.13, -.5), e(-.17, .02), e(-.1, .24)])
    for q in Q: pad(p, q, Y - .5, Y + h, m, .05, 2)
def rock(p, cu, cv, su, sv, y0, y1, seed):                                                                          # raw amethyst: a ball split by random planes, every facet its own shade
    g = random.Random(seed); c = q2(cu, cv, (y0 + y1) / 2); a, b, d = su / 2.46, sv / 3.1, (y1 - y0) / 2; b_ = bmesh.new(); bmesh.ops.create_icosphere(b_, subdivisions=4, radius=1.)
    N_ = []
    for i in range(17): t = g.uniform(0, 6.283); w = g.uniform(-1, 1); q = math.sqrt(1 - w * w); N_.append((Vector((q * math.cos(t), w, q * math.sin(t))), g.uniform(.72, .9)))
    D = [(Vector([g.gauss(0, 1) for _ in range(3)]).normalized(), g.uniform(7, 15), g.uniform(0, 6)) for _ in range(5)]; F = []
    for v in b_.verts: k = min([h / max(1e-3, n.dot(v.co)) for n, h in N_ if n.dot(v.co) > .05] + [1.]); f = sum(math.sin(n.dot(v.co) * w + o) for n, w, o in D) * .0025; v.co = v.co * (k + f)
    b_.normal_update(); C = ['am0', 'am1', 'am2', 'am3']; V = [(c[0] + v.co.x * a, v.co.y * d, c[1] + v.co.z * b) for v in b_.verts]; fs = [[v.index for v in f.verts] for f in b_.faces]; sh = []
    for f in b_.faces:
        q = f.calc_center_median(); n = max(range(len(N_)), key=lambda i: N_[i][0].dot(q) / N_[i][1]); sh.append((1, 2, 0, 2, 1, 3, 2)[n % 7])
    b_.free()
    for s in BOTH:
        o = _mesh('gem', [tuple(at3(x, s * ((y0 + y1) / 2 + y), z)) for x, y, z in V], [tuple(f) if s > 0 else tuple(f[::-1]) for f in fs], M['am2']); o.data.materials.clear(); [o.data.materials.append(M[q]) for q in C]
        for f, k in zip(o.data.polygons, sh): f.material_index = k; f.use_smooth = False
        fx(o); p.append(o)
def padh(p, P, holes, y0, y1, m, r=.5):                                                                             # raised pad with real windows through it
    Q = []; pad(Q, P, y0, y1, m, r, 4); [p.append(rl(cut(o, *[yp(at(h, y1), *sorted((s * (y0 - 2), s * 60)), M[m]) for h in holes]))) for o, s in zip(Q, BOTH)]
def sw(p, L, Y, w=3.2, h=.8, k=0, m='gld', S=BOTH, T=None, twin=True, und=1.2):                                      # filigree wire: twin-ridged ribbon swept along a traced path, mitred, open or closed, on a wall or following a skin
    cl = math.dist(L[0][:2], L[-1][:2]) < .8; Q = np.array(L[:-1] if cl else ([q[:2] for q in cr3([(u, v, 0) for u, v in L], k)] if k and len(L) > 2 else L), float); n = len(Q)
    if T: Q = np.array(dens([tuple(q) for q in Q], 4.5) if cl else [tuple(a + (b - a) * i / c) for a, b in zip(Q, Q[1:]) for c in [max(1, int(math.dist(a, b) / 4.5))] for i in range(c)] + [tuple(Q[-1])], float); n = len(Q)
    A = []
    for q in Q: g = surf(T, q[0], q[1]) if T else None; A.append((g[0], g[2], g[1]) if g is not None else (*q2(q[0], q[1], Y), Y))
    A = np.array(A, float); P = A[:, :2]; d = (np.roll(P, -1, 0) - P); d /= np.hypot(*d.T)[:, None] + 1e-9; pr = np.roll(d, 1, 0)
    if not cl: d[-1] = d[-2]; pr[0] = d[0]; pr[-1] = d[-2]
    b = d + pr; b /= np.hypot(*b.T)[:, None] + 1e-9; N = np.stack([-b[:, 1], b[:, 0]], 1); c = np.maximum(.55, (b * d).sum(1)); W = w / (math.dist(CAM.proj(float(P[0][0]), 0, 0), CAM.proj(float(P[0][0]), 0, 10)) / 10); F = [(-.5, -und), (-.5, .55 * h), (-.36, h), (-.2, h), (-.08, .5 * h), (.08, .5 * h), (.2, h), (.36, h), (.5, .55 * h), (.5, -und)] if twin else [(-.5, -und), (-.5, .6 * h), (-.25, h), (.25, h), (.5, .6 * h), (.5, -und)]
    r = len(F); V = [(A[i, 0] + N[i, 0] * a * W / c[i], A[i, 2] + e, A[i, 1] + N[i, 1] * a * W / c[i]) for i in range(n) for a, e in F]; G = [(i * r + j, i * r + (j + 1) % r, ((i + 1) % n) * r + (j + 1) % r, ((i + 1) % n) * r + j) for i in range(n if cl else n - 1) for j in range(r)]
    if not cl: G += [q for i in (0, n - 1) for q in [tuple(i * r + t for t in ((0, j, j + 1) if i == 0 else (0, j + 1, j))) for j in range(1, r - 1)]]
    mm = [m, 'gdl' if m == 'gld' else m, 'gdd' if m == 'gld' else m]
    for s in S:
        o = _mesh('sw', [tuple(at3(x, s * y, z)) for x, y, z in V], G, M[m]); o.data.materials.clear(); [o.data.materials.append(M[q]) for q in mm]
        for f in o.data.polygons:
            ix = {v % r for v in f.vertices}; f.material_index = (1 if ix in ({2, 3}, {6, 7}) else 2 if ix == {4, 5} else 0) if twin else 0
        p.append(rl(fx(o)))
fil = lambda p, L, Y, w=3.4, k=4, m='gld', h=.8, T=None: sw(p, L, Y, w, h, k, m, T=T)
def ameth(n, cols, sc=95.):                                                                                          # raw amethyst: cloudy veins warped through the stone
    m = M[n]; nt = m.node_tree; pb_ = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); N = nt.nodes.new; ge = N('ShaderNodeNewGeometry'); a = N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = sc * .8; a.inputs['Detail'].default_value = 2; nt.links.new(ge.outputs['Position'], a.inputs[0])
    vm = N('ShaderNodeVectorMath'); vm.operation = 'MULTIPLY_ADD'; nt.links.new(a.outputs['Color'], vm.inputs[0]); vm.inputs[1].default_value = (.016, .016, .016); nt.links.new(ge.outputs['Position'], vm.inputs[2]); b = N('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = sc * 1.5; b.inputs['Detail'].default_value = 5; b.inputs['Roughness'].default_value = .62; nt.links.new(vm.outputs[0], b.inputs[0])
    cr = N('ShaderNodeValToRGB'); el = cr.color_ramp.elements; h = lambda c: tuple((int(c[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
    while len(el) < len(cols): el.new(.5)
    for e, (t, c) in zip(el, cols): e.position = t; e.color = h(c)
    nt.links.new(b.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], pb_.inputs['Base Color']); BAKE[m.name]['color'] = cr.outputs[0]

def tile(p, H, x0, x1, m, r=.8, e=.5):                                                                               # rounded tile standing on a face that looks back along the bore (H = half outline in y, z)
    zc = (H[0][1] + H[-1][1]) / 2; w = max(q[0] for q in H); k = 1 - e / w; p.append(rl(HL([[(x, y * f, zc + (z - zc) * (1 - (1 - f) * w / max(1, abs(H[0][1] - H[-1][1]) / 2))) for y, z in ring(H, r)] for x, f in ((x0, 1), (x1 + e, 1), (x1 + e * .3, 1 - (1 - k) * .4), (x1, k))], m)))
def hoop(p, H, x, w, m, r=.8): L = [(x, y, z) for y, z in ring(H, r)]; p.append(rl(tubes([L + L[:1]], w, M[m], 6)))
LI = lambda x, *P: float(np.interp(-x, *zip(*P)))
# ---- THE ONE THAT KNOCKS: shoulder launcher on one bore axis; x back from the muzzle, z up from the bore
RT = 51.5
def cyl(u, v, R):                                                                                                   # photo point on a cylinder round the bore (near side)
    y = R * .7
    for _ in range(40): x, z = q2(u, v, y); y += (math.sqrt(max(0, R * R - z * z)) - y) * .6
    return q2(u, v, y)[0], y, q2(u, v, y)[1]
def lathe(p, x, L, m, n=72, c=(0, 0)): o = rl(axl((x, c[0], c[1]), (-1, 0, 0), L, M[m], n)); p.append(o); return o
def rng(p, x, w, r0, r1, m, b=.6, n=72, c=(0, 0)): return lathe(p, x, [(0, r0), (0, r1 - b), (b, r1), (w - b, r1), (w, r1 - b), (w, r0), (0, r0)], m, n, c)      # plain bevelled ring
def tcy(R, a, b): return [tre(axl((a, 0, 0), (-1, 0, 0), [(0, R), (a - b, R)], M['kkk'], 96))]
def blk(p, P, Y, m, r=1., S=None): o = pill(at(P, Y), Y, r, m, 5); p.append(rl(o)); return o                        # solid slab body with rolled rims, both flanks
def side(p, P, y0, y1, m, r=.7, n=4): pad(p, P, y0, y1, m, r, n)
def strut(p, L, R, w, r0=-2.6, m='gmt', S=BOTH):                                                                    # flat bar bent round the bore along a traced line: square top, small chamfers, mitred corners
    Q = [tuple(np.array(a) + (np.array(b) - np.array(a)) * i / 5) for a, b in zip(L, L[1:]) for i in range(5)] + [tuple(L[-1])]; P = np.array([cyl(u, v, R) for u, v in Q]); n = len(P); d = np.diff(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; H = []
    for i in range(n):
        a, b = d[max(i - 1, 0)], d[min(i, n - 2)]; t = a + b; t /= np.linalg.norm(t); e = np.array([0, P[i][1], P[i][2]]); e /= np.linalg.norm(e); q = np.cross(e, t); q /= np.linalg.norm(q); k = w / 2 / max(.6, float(a @ t)); H.append([P[i] + q * k * f + e * h for f, h in ((-1, r0), (-1, -.5), (-.78, 0), (.78, 0), (1, -.5), (1, r0))])
    for s_ in S: p.append(rl(fx(HL([[(x, s_ * y, z) for x, y, z in h] for h in H], m))))
def stip(p, P, Y, n, seed=1, m='gdl', l=1.3):                                                                       # fine engraved scale marks filling a traced panel
    q = random.Random(seed); U = [a[0] for a in P]; V = [a[1] for a in P]; D = []
    for _ in range(4000):
        u, v = q.uniform(min(U), max(U)), q.uniform(min(V), max(V))
        if len(D) < n and inpoly(P, u, v) and dpoly(P, u, v) > 2 and all(math.hypot(u - a, v - b) > 2.5 for a, b in D): D.append((u, v)); a = q.choice((.7, -.7, .2)); sw(p, [(u - l * math.cos(a), v - l * math.sin(a)), (u + l * math.cos(a), v + l * math.sin(a))], Y, .9, .4, m=m, twin=False, und=.3)
def slot(Q, y0, y1, m='kkk'): return [yp(at(Q, y1), *sorted((s * y0, s * (y1 + 40))), M[m]) for s in BOTH]
def frx(p, P, x, h, m, r=.5):                                                                                       # raised plate on a face that looks at the muzzle, traced in the photo (both halves mirrored)
    H = [fq(u, v, x) for u, v in P]; A = np.array(H); c = A.mean(0); k = 1 - r / np.abs(A - c).max(); p.append(rl(HL([[(xx, *(c + (a - c) * f)) for a in A] for xx, f in ((x - 1, 1), (x + h - r, 1), (x + h, k))], m)))
def frl(p, L, x, w, m='gld'): p.append(rl(tubes([[(x, *fq(u, v, x)) for u, v in L]], w, M[m], 6)))

def build_tube():                                                                                                   # indigo barrel: chamfered shroud, stepped bore, gold inlay projected onto the round
    p = []; o = lathe(p, 0, [(0, 40.2), (0, 45.4), (.5, 46.2), (16.4, 60.0), (17.4, 60.9), (68, 61.4), (69.2, 60.4), (69.2, 50), (72, 50), (72, 44), (3, 44), (3, 40.2), (0, 40.2)], 'nvy', 96); p.remove(o); cs = []
    for a in [math.degrees(math.atan2(*fq(u, v, -9.)[::-1])) for u, v in ((179, 279), (188, 429))] + [180 - math.degrees(math.atan2(*fq(u, v, -9.)[::-1])) for u, v in ((179, 279), (188, 429))]:                                                                                   # locking notches in the chamfer
        t = math.radians(a); e, f = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)]); cs.append(HL([[(x, *(e * r + f * w)) for r, w in ((50.4, -1.7), (74, -1.7), (74, 1.7), (50.4, 1.7))] for x in (-3.4, -16.8)], 'nvk'))
    o = cut(o, *cs); p.append(rl(o)); lathe(p, .35, [(0, 38.4), (0, 40.6), (1.2, 40.8), (5, 40.8), (5, 38.4), (0, 38.4)], 'gld', 96)
    lathe(p, -.5, [(0, 40.2), (0, 38.2), (13, 37), (13, 34.4), (15, 33.8), (44, 33.8), (44, 31.4), (150, 31.4), (150, 0), (152, 0), (152, 40), (4, 40)], 'kkk', 96); rng(p, -13.4, 1.6, 33.6, 35.6, 'nvd', .3, 96); rng(p, -44, 1.4, 31, 33.9, 'blf', .3, 96)
    lathe(p, -69, [(0, 42), (0, 48.6), (12, 48.6), (12.6, 50.4), (15, 50.4), (15, 42)], 'blf', 96); lathe(p, -83, [(0, 40), (0, 50.9), (.6, RT), (153, RT), (153, 40), (0, 40)], 'nvy', 108)
    T = tcy(RT, -70, -240); g = lambda L, w=2.6, k=0, h=.5, tw=True: sw(p, L, 40, w, h, k, T=T, und=.5, twin=tw)
    for x, w in ((-182.4, 1.5), (-185.4, .9), (-219.6, 1.7), (-222.6, .9)): lathe(p, x, [(0, RT - .4), (0, RT + .3), (.25, RT + .5), (w - .25, RT + .5), (w, RT + .3), (w, RT - .4), (0, RT - .4)], 'gld', 96)
    g([(299, 268), (331, 293), (358, 329), (375, 354), (389, 374)], 4.4, 4, .6); g([(389, 374), (412, 348), (428, 316), (436, 280), (436.6, 243)], 4.4, 5, .6); g([(310, 301), (334, 330), (354, 362), (372, 397)], 4.2, 4, .6); g([(372, 397), (402, 374), (433, 335), (452, 300), (458, 275)], 4.2, 5, .6)
    for L, w, k in (([(333, 293), (341, 297), (350, 298), (357, 303), (366, 304), (361, 311), (363, 319), (372, 324)], 2.2, 4), ([(364, 306), (376, 306), (384, 311), (386.6, 318)], 2., 4), ([(363, 312), (374, 312), (381, 318), (383, 324)], 2., 4), ([(367, 318), (374, 318), (378, 325)], 1.8, 4), ([(372, 324), (375, 333), (382, 338), (387.6, 338)], 2., 4), ([(377, 337), (386, 344), (386.6, 356), (380, 347), (377, 337)], 1.9, 0), ([(381, 343), (385, 351)], 1.4, 0), ([(341, 297), (345, 303)], 1.6, 0), ([(350, 298), (353, 305)], 1.6, 0), ([(369, 307), (372, 318)], 1.4, 0), ([(377, 309), (378, 319)], 1.4, 0),
                    ([(434, 279), (428, 290), (420, 291), (413, 297), (409, 301)], 2.2, 4), ([(409, 301), (401, 304), (395, 315)], 2., 4), ([(413, 302), (404, 309), (400, 317)], 2., 4), ([(424, 299), (421, 306), (410, 313)], 1.9, 4), ([(408, 314), (411, 324), (406, 332), (399, 334)], 2., 4), ([(399, 336), (409, 337), (403, 346), (397, 354), (399, 336)], 1.9, 0), ([(402, 340), (400, 348)], 1.4, 0), ([(414, 321), (420, 314), (425, 304)], 1.8, 4), ([(420, 291), (421, 298)], 1.5, 0), ([(404, 306), (412, 312)], 1.3, 0)): g(L, w, k, .45, False)
    for L, k in (([(314, 311), (320, 327), (317, 344)], 4), ([(321, 352), (332, 341), (345, 349), (321, 352)], 0), ([(325, 334), (334, 338), (331, 346)], 4), ([(441, 333), (451, 317), (461, 328), (441, 333)], 0), ([(449, 314), (457, 288), (464, 305)], 0), ([(452, 308), (462, 322)], 0), ([(456, 298), (465, 312)], 0)): g(L, 1.5, k, .4, False)
    for L in ([(441, 240), (488, 264), (513, 281)], [(446, 239), (489, 259), (514, 275)], [(468, 303), (488, 264)], [(471, 307), (494, 269), (510, 283), (500, 285), (489, 293)], [(471, 307), (517, 298)], [(479, 301), (516, 292)], [(489, 293), (516, 288)], [(484, 306), (503, 319)], [(484, 319), (503, 303)], [(503, 319), (503, 303)],
              [(472, 323), (518, 314)], [(472, 323), (497, 346), (506, 362)], [(481, 326), (517, 321)], [(481, 326), (500, 343), (514, 333)], [(492, 330), (514, 326)], [(468, 329), (500, 359)], [(441, 239), (490, 231)], [(470, 243), (486, 250), (497, 247)], [(470, 243), (494, 240)], [(490, 251), (501, 263)], [(449, 384), (498, 360), (514, 340)], [(449, 384), (507, 367)], [(464, 372), (500, 349)]): g(L, 1.7, 0, .4, False)
    # small latch at the shroud lip
    L_ = cyl(296, 263, 53); p.append(rl(HL([[(x, *(np.array([math.cos(t), math.sin(t)]) * r)) for r, t in ((50, a0), (54.4, a0), (54.4, a1), (50, a1))] for x in (-68, L_[0] - 8) for a0, a1 in ((math.atan2(L_[2], L_[1]) - .05, math.atan2(L_[2], L_[1]) + .05),)], 'blf')))
    # glow ring where the barrel enters the shroud
    lathe(p, -229.5, [(0, 50), (0, 54.4), (.8, 55.2), (3.2, 55.2), (3.2, 50), (0, 50)], 'pud', 96); GLW.append(rl(axl((-232.6, 0, 0), (-1, 0, 0), [(0, 50.5), (0, 54.2), (.6, 55), (4.4, 55.6), (4.4, 50.5), (0, 50.5)], M['cya'], 96)))
    return J('Tube', p)

def bar(p, u, v, Y, h0, h1, w, l, dx=0, m='kkk'):                                                                   # screwdriver slot on a knob that stands on wall Y
    x, z = q2(u, v, Y); [p.append(rl(HL([[(x + dx + a, s * (Y + h), z + b) for a, b in ((-w / 2, -l / 2), (w / 2, -l / 2), (w / 2, l / 2), (-w / 2, l / 2))] for h in (h0, h1)], m))) for s in BOTH]
OCT = lambda k, a=60.: [(0, a * k), (28 * k, a * k), (a * k, 28 * k), (a * k, -34 * k), (33 * k, -66 * k), (0, -66 * k)]
def build_shroud():                                                                                                 # eight-sided collar with lit channels and gold panels, then the brushed breech
    p = []; R = lambda r, n=None: [(0, r)] + [(r * math.cos(t), r * math.sin(t)) for t in [math.atan2(z, y) for y, z in OCT(1)[1:-1]]] + [(0, -r)]
    o = HL([[(x, y, z) for y, z in hs2(H)] for x, H in ((-236.6, R(56.4)), (-237.4, R(57.6)), (-252, OCT(.995)), (-253, OCT(1)), (-287, OCT(1)), (-289, OCT(.965)))], 'pux'); o = cut(o, axl((-200, 0, 0), (-1, 0, 0), [(0, 0), (0, 50.8), (140, 50.8), (140, 0)], M['pud'], 96)); o = bevel(rl(tidy(o)), .8, 2, 24); p.append(o); T = [tree(o)]
    G1 = [(550, 303), (570, 260), (601, 256.6), (602.4, 281), (579, 334), (546, 372)]; G2 = [(571.6, 203), (577, 202), (600.6, 252), (570.6, 255)]
    dr(p, T, G1, .5, ['pur'], st=5., under=1., edge=.2); dr(p, T, G2, .5, ['pux'], st=5., under=1., edge=.2)
    T += [tree(q) for q in p[1:]]
    for P, w in ((G1, 2.4), (G2, 2.2)): c = np.mean(P, 0); K = [tuple(c + (np.array(q) - c) * .93) for q in P]; sw(p, K + K[:1], 50, w, .55, T=T, und=.6)
    for P, w in ((G1, 1.3), (G2, 1.2)): c = np.mean(P, 0); K = [tuple(c + (np.array(q) - c) * .76) for q in P]; sw(p, K + K[:1], 50, w, .35, T=T, und=.6, twin=False)
    g = lambda L, w=1.5, k=4: sw(p, L, 50, w, .4, k, T=T, und=.6, twin=False)
    for L in ([(577, 263), (573, 272), (580, 279), (590, 274), (596, 262)], [(582, 262), (590, 268), (598, 264)], [(584, 281), (590, 289), (597, 280), (590, 274)], [(566, 285), (585, 282)], [(562, 292), (588, 289)], [(560, 297), (564, 305), (571, 300), (566, 294), (560, 297)], [(571, 300), (582, 300), (588, 291)], [(570, 308), (580, 306), (584, 313)], [(553, 309), (560, 312), (568, 322), (575, 324)],
              [(556, 318), (563, 324), (568, 332), (561, 340), (556, 349)], [(568, 332), (574, 328)], [(557, 340), (554, 352)], [(580, 228), (584, 240), (582, 250)], [(584, 232), (590, 244)], [(578, 244), (590, 250)], [(588, 238), (595, 250)]): g(L)
    # lit channels, laid on the skin just as the photo shows them
    for P in ([(554, 203), (568, 202), (569.6, 252), (561, 275), (551, 297), (539, 298.6), (539, 281), (549, 272), (554, 251)], [(591, 312), (594.6, 322), (594.6, 339), (587, 358), (577, 384), (556, 392.6), (521, 398.6), (516, 397), (519, 393), (546, 377), (562, 362), (580, 336)]):
        Q = []; c = np.mean(P, 0); dr(p, T, [tuple(c + (np.array(q) - c) * 1.09) for q in P], .25, ['puk'], st=5., under=.8, edge=.05); dr(Q, T, P, .55, ['cya'], st=4., under=.6, edge=.12); GLW.extend(rl(q) for q in Q)
    c = cyl(601.6, 326, 60.6); kn(p, 601.6, 326, 60.4, [(0, 2.2), (.5, 2.2), (.7, 1.7), (.7, 1.2), (.2, 1.)], 'gme', 20)
    # dark neck with two rope bands behind the collar
    lathe(p, -286, [(0, 40), (0, 52), (26, 52), (26, 40), (0, 40)], 'nvd', 96)
    for x in (-292, -298): 
        for k in range(2): p.append(rl(tubes([[(x + .9 * math.sin(26 * t + k * math.pi), (52.3 + .5 * math.cos(26 * t + k * math.pi)) * math.cos(t), (52.3 + .5 * math.cos(26 * t + k * math.pi)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 125)]], .66, M['gld'], 3)))
    # brushed breech, inlaid band, crystal port
    o = lathe(p, -304, [(0, 44), (0, 53.4), (.8, 54.4), (84.4, 54.4), (85.4, 53.4), (85.4, 44), (0, 44)], 'brz', 96); p.remove(o); zc = cyl(655, 253, 54.4)[2]; o = cut(o, yp([(-300, zc), (-373, zc), (-373, 26), (-400, 26), (-400, 80), (-300, 80)], -80, 80, M['brd'])); o = bevel(rl(tidy(o)), .7, 2, 40); p.append(o); lathe(p, -304.6, [(0, 30), (0, 52.8), (.6, 53.5), (68, 53.5), (68.4, 52.8), (68.4, 30), (0, 30)], 'brd', 96); p.append(rl(HL([[(x, y, zc - .4) for x, y in ((-376, 60.), (-377.6, 60.), (-377.6, 40), (-376, 40))], [(x, y, zc - 12) for x, y in ((-376, 60.), (-377.6, 60.), (-377.6, 40), (-376, 40))]], 'kkk'))) if 0 else None
    lathe(p, -388, [(0, 40), (0, 50), (70, 50), (70, 40), (0, 40)], 'brd', 96); T2 = tcy(50, -386, -462)
    B = [(715, 260), (770, 250.6), (772.6, 256), (772, 294), (768, 298.6), (715, 306)]; dr(p, T2, B, .7, ['brd'], st=5., under=1., edge=.3); sw(p, B + B[:1], 48, 2., .7, T=T2, und=.8); gg = lambda L, w=2.9: sw(p, L, 48, w, 1., T=T2, und=.8)
    gg([(720, 279), (733, 262), (744, 270), (752, 269), (762, 259.6), (773, 272)]); gg([(720, 279), (733, 295), (744, 283), (752, 281.6), (763, 292), (773, 274)]); gg([(727, 278), (734, 270), (743, 276.6), (754, 275), (763, 267), (768, 273), (762, 284), (753, 276.4)], 1.5)
    for L in ([(717, 263), (722, 268)], [(717, 300), (726, 291)], [(766, 254), (771, 262)], [(768, 295), (771, 285)], [(738, 257), (747, 264), (756, 255)], [(738, 301), (748, 290), (757, 298)]): gg(L, 1.4)
    for a, b in ((722, 739), (742, 755), (758, 774)):
        A = [(a, 311 - (a - 722) * .155), (b, 311 - (b - 722) * .155), (b, 317.4 - (b - 722) * .155), (a + 1, 317.4 - (a - 722) * .155)]; dr(p, T2, A, 1.6, ['gme'], st=4., under=2., edge=.7)
    dr(p, T2, [(715, 307.6), (776, 297.6), (776, 312), (715, 322)], .5, ['kkk'], st=5., under=1., edge=.1)
    rng(p, -456, 11.4, 40, 52.6, 'kkk', .8, 96); 
    o = lathe(p, -467, [(0, 40), (0, 53), (1.2, 54.4), (82, 54.4), (83, 53.4), (83, 40), (0, 40)], 'brz', 108); p.remove(o); W = [(796, 250), (843, 243.4), (850, 270), (849, 292), (841, 303), (796, 313)]; o = cut(o, *ray_(W, 30, 70, 'puk')); p.append(rl(o)); T3 = tcy(54.4, -466, -552); sw(p, W + W[:1], 50, 1.8, .5, m='kkk', T=T3, und=.5, twin=False)
    CR = lathe([], -470, [(0, 0), (0, 45.6), (76, 45.6), (76, 0)], 'am1', 40); p.append(CR); TC = [tree(CR)]
    f = lambda L, w=.6, k=0: [GDR.append(rl(q)) for Q in [[]] for _ in [gw(Q, L, TC, w, k, 'org', h=.35)] for q in Q]
    for L, w, k in (([(798, 255), (816, 262), (828, 270), (827, 280), (814, 292), (805, 311)], .9, 4), ([(840, 249), (831, 270), (824, 286), (841, 301)], .7, 3), ([(816, 262), (826, 258), (841, 254)], .35, 0), ([(827, 280), (838, 275), (848, 274)], .35, 0), ([(822, 283), (812, 300), (801, 311)], .5, 3)): f(L, w, k)
    side(p, [(786, 266), (815, 262), (817, 278), (812, 284), (786, 288)], 40, 56, 'blf', .8); side(p, [(788, 270), (808, 267), (808, 280), (788, 284)], 50, 56.6, 'pux', .6)
    # protruding loading block with its hinge rod
    YB = 61.; BX = [(620, 311), (687, 300), (684, 341), (616, 354)]; o = pill(at(BX, YB), YB, 1.4, 'brz', 5); q = at(BX, YB); x0, x1 = max(a[0] for a in q) + 20, min(a[0] for a in q) - 20
    o = cut(o, *[yp([(x0, -80), (x1, -80), (x1, 80), (x0, 80)], -43, 43, M['kkk'])]); p.append(rl(o)); side(p, [(607, 290), (620, 312), (617, 356), (605, 343)], 42, 60, 'brd', .5)
    z0 = q2(650, 306, YB)[1]; xa, xb = q2(620, 311, YB)[0], q2(687, 300, YB)[0]
    c0, c1 = [np.array(cyl(u, v, 54.6)) for u, v in ((607, 283), (677, 276))]; c2, c3 = [np.array((q2(u, v, YB - 1.4)[0], YB - 1.4, q2(u, v, YB - 1.4)[1])) for u, v in ((687, 300), (619, 312))]; nn = np.cross(c1 - c0, c3 - c0); nn /= np.linalg.norm(nn); nn *= 1 if nn[2] > 0 else -1
    lid = lambda a, b, h: (c0 * (1 - a) + c1 * a) * (1 - b) + (c3 * (1 - a) + c2 * a) * b + nn * h
    def slab_(R4, h0, h1, m, c=.5):
        for s_ in BOTH: p.append(rl(fx(HL([[tuple(lid(a, b, h) * np.array([1, s_, 1])) for a, b in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]] for h, k in ((h0, 0), (h1 - c, 0), (h1, .012)) for x0, x1, y0, y1 in [(R4[0] + k, R4[1] - k, R4[2] + k, R4[3] - k)]], m))))
    slab_((0, 1, -.1, 1), -7, .3, 'blk'); slab_((.2, .68, .02, .8), 0, .7, 'kkk', .1); slab_((.2, .24, .02, .84), 0, 1.8, 'gmt'); slab_((.24, .7, .5, .56), 0, 1.8, 'gmt'); slab_((.27, .7, .6, .84), 0, 1.7, 'brz'); slab_((0, .11, -.1, .16), 0, 5., 'blk', 1.6); slab_((.76, .9, -.12, .14), 0, 5., 'blk', 1.6)
    for s_ in BOTH:
        for a, b in ((.1, .3), (.1, .74), (.9, .3), (.88, .72)): c = lid(a, b, 0); p.append(rl(axl(tuple(c * np.array([1, s_, 1])), tuple(nn * np.array([1, s_, 1])), [(0, 0), (0, 1.5), (1., 1.5), (1.3, 1.2), (1.3, .7), (.9, .6), (.9, 0)], M['gme'], 14)))
    for s in BOTH:
        zr = q2(655, 351, 58)[1]; p.append(rl(axl((q2(615, 358, 58)[0] + 4, s * 57, zr), (-1, 0, 0), [(0, 0), (0, 2.8), (.5, 3.3), (62, 3.3), (62.5, 2.8), (62.5, 0)], M['gme'], 24)))
        for x in (q2(622, 357, 58)[0], q2(690, 344, 58)[0]): p.append(rl(axl((x + 3, s * 57, zr), (-1, 0, 0), [(0, 0), (0, 4.6), (.6, 5), (5, 5), (5.6, 4.6), (5.6, 0)], M['blk'], 28))); p.append(rl(HL([[(xx, s * y, z) for y, z in ((40, zr + 5), (59, zr + 3), (59, zr - 3), (40, zr - 6))] for xx in (x + 2, x - 1.6)], 'blk')))
    return J('Shroud', p)

def build_chamber():                                                                                                # crystal chamber in a hexagon cage
    p = []; rng(p, -549, 7, 40, 53.4, 'blf', .8, 96); rng(p, -555.6, 3.4, 40, 51.4, 'kkk', .3, 96); rng(p, -558.6, 9, 40, 54.2, 'nvd', 1., 96); rng(p, -567, 4, 40, 50.6, 'kkk', .3, 96); rng(p, -570.6, 4.6, 42, 52.4, 'gme', .8, 96)
    R0 = 50.6; o = lathe([], -574, [(0, 45.4), (0, R0 - .6), (.6, R0), (160, 48.4), (160.6, 47.8), (160.6, 43), (0, 45.4)], 'stg', 108)
    W = [[(881, 198.6), (887, 195), (920.4, 220), (917.4, 241), (900, 269), (891, 278), (886.6, 279), (892, 250), (889.6, 222)], [(890, 184.6), (926, 174), (957, 166), (964, 172), (965, 194.4), (919.6, 200)], [(931, 211.6), (964, 206), (979, 217.6), (981, 223.4), (973.6, 238), (941, 244.4), (929.6, 232), (928.4, 224)],
         [(985.4, 183), (993.6, 182), (1003.4, 199), (1007.6, 219), (1005.6, 243), (1000.4, 259.4), (996.4, 258.6), (983.6, 230), (981.6, 217)], [(930, 257), (941, 252.4), (970, 248.6), (980.6, 264.4), (977, 271.6), (950, 287), (905, 297.6), (904, 288)]]
    o = cut(o, *[c for w in W for c in ray_(rnd(w, 2.5, 3), 5 if w is W[1] else 14, 70, 'gmk')]); o = bevel(rl(tidy(o)), .5, 2, 34); p.append(o); T = tcy(49.6, -574, -734)
    for w in W[2:3]: K = rnd([tuple(np.mean(w, 0) + (np.array(q) - np.mean(w, 0)) * 1.1) for q in w], 2.5, 3); sw(p, K + K[:1], 46, 3.4, .9, m='gme', T=T, und=1.6, twin=False)
    # faceted crystal heart
    g = random.Random(5); n = 14; H = []
    for i, x in enumerate(np.linspace(-572, -738, 9)): H.append([(x + (g.uniform(-7, 7) if 0 < i < 8 else 0), (39 + g.uniform(-3, 3.4)) * math.cos(2 * math.pi * (j + .5 * (i % 2)) / n), (39 + g.uniform(-3, 3.4)) * math.sin(2 * math.pi * (j + .5 * (i % 2)) / n)) for j in range(n)])
    V = [q for h in H for q in h]; F = [t for i in range(8) for j in range(n) for a, b, c, d in [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)] for t in ((a, b, c), (a, c, d))] + [tuple(range(n))[::-1], tuple(range(8 * n, 9 * n))]
    o = _mesh('cry', [tuple(at3(*q)) for q in V], F, M['am1']); fx(o); o.data.materials.clear(); C = ['am0', 'am1', 'am2', 'am3']; [o.data.materials.append(M[q]) for q in C]
    for i, f in enumerate(o.data.polygons): f.material_index = g.choice((0, 0, 1, 1, 1, 2, 2, 3)); f.use_smooth = False
    p.append(o); TC = [tree(o)]
    def f(L, w=.5, k=0): Q = []; gw(Q, L, TC, w, k, 'org', h=.3); GDR.extend(rl(q) for q in Q)
    for L, w in (([(890, 212), (893, 238), (901, 268)], .7), ([(893, 236), (912, 217)], .7), ([(890, 211), (906, 206)], .4), ([(947, 208), (960, 224), (952, 242)], .8), ([(947, 208), (931, 222)], .4), ([(960, 224), (970, 237)], .4), ([(921, 181), (909, 198)], .5), ([(927, 181), (919, 199)], .6), ([(929, 182), (926, 199)], .5), ([(930, 183), (944, 188), (951, 196)], .5),
                 ([(990, 186), (999, 200), (1001, 212)], .5), ([(982, 208), (1003, 219)], .6), ([(1004, 223), (997, 236)], .5), ([(924, 264), (942, 278)], .8), ([(948, 253), (943, 280)], 1.), ([(941, 256), (943, 280)], .5), ([(921, 271), (942, 281)], .5), ([(910, 284), (942, 282)], .5), ([(907, 296), (942, 284)], .5), ([(971, 249), (980, 264)], .5)): f(L, w)
    dr(p, T, [(900, 299.4), (943, 290.6), (943, 293.4), (900, 302)], 1.4, ['gme'], st=4., under=2., edge=.3)
    for u, v in ((895.6, 289.6), (993.6, 272.4)): c = cyl(u, v, 49.6); t = math.atan2(c[2], c[1]); [p.append(rl(axl((c[0], s * 48.6 * math.cos(t), 48.6 * math.sin(t)), (0, s * math.cos(t), math.sin(t)), [(0, 3.4), (2., 3.4), (2.4, 3.), (2.4, 1.9), (1.4, 1.7), (1.4, 0)], M['gld'], 24))) for s in BOTH]
    rng(p, -734.4, 4.4, 40, 50.4, 'gme', .8, 96); rng(p, -738.6, 2.6, 40, 47.6, 'kkk', .3, 96); rng(p, -741, 6., 40, 50.2, 'stg', 1., 96); rng(p, -746.8, 4.6, 36, 47.4, 'blf', .8, 96)
    return J('Chamber', p)

def build_rear():                                                                                                   # tapered venturi, open cage and the two-tone bell
    p = []; lathe(p, -750, [(0, 30), (0, 44.6), (.6, 45.2), (60, 37.4), (74, 35.6), (330, 35.6), (330, 30), (0, 30)], 'puv', 96); CO = tre(axl((-750, 0, 0), (-1, 0, 0), [(0, 46.4), (60, 39.4), (84, 39)], M['kkk'], 96)); CY = tre(axl((-800, 0, 0), (-1, 0, 0), [(0, 44.6), (300, 44.6)], M['kkk'], 96))
    K = [(1017, 188.6), (1062, 198), (1069.4, 207), (1069.6, 219), (1064, 227), (1016, 251)]; sw(p, K, 40, 5.4, 2.6, m='gmt', T=[CO], und=5., twin=False)
    sw(p, [(1021, 192), (1060, 201), (1065, 209), (1065, 217), (1061, 223), (1020, 246)], 40, 2.4, .2, m='kkk', T=[CO], und=2.4, twin=False)
    # half-open hoop
    o = lathe([], -866, [(0, 42.2), (0, 45), (.6, 45.6), (50, 45.6), (50.6, 45), (50.6, 42.2), (0, 42.2)], 'brd', 96); C = ray_([(1040, 184), (1084, 189), (1129, 183), (1133.6, 200), (1131, 222.6), (1088, 229), (1040, 246)], 24, 70, 'brd'); o = cut(o, *C); p.append(rl(o)); rng(p, -912, 7, 41.6, 47.2, 'gmt', .8, 96)
    s_ = lambda L, w=4.: strut(p, L, 45.4, w * 1.02)
    s_([(1048, 178), (1083, 187.6), (1138, 180.4), (1219, 167.6)], 5.4); s_([(1056, 248), (1088, 228.6), (1138, 220.4), (1220, 207)], 5.4); s_([(1083, 187.6), (1087.6, 206), (1088, 228.6)], 5.4); s_([(1138, 183), (1166.4, 215.6)], 4.6); s_([(1166.4, 215.6), (1186.6, 181), (1187, 173)], 4.6); s_([(1187, 176), (1222, 206)], 4.6); s_([(1212, 209), (1221, 201), (1227, 190)], 3.6)
    o = rng([], -1012, 5.4, 42., 46.2, 'gmt', .7, 96); zb = cyl(1187, 173, 45.4)[2] - 2; o = cut(o, yp([(-1000, zb), (-1030, zb), (-1030, -60), (-1000, -60)], -60, 60, M['gmt'])); p.append(rl(o))
    for a in (70, 110, 250, 290):
        t = math.radians(a); e, f = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
        for x in (-890, -916, -1014)[:3 if a < 180 else 2]: p.append(rl(HL([[(xx, *(e * r + f * w)) for r, w in ((34, -3), (43.4, -3), (43.4, 3), (34, 3))] for xx in (x + 1.4, x - 1.8)], 'gmt')))
    for u, v in ((1048, 178), (1056, 248), (1087.6, 206), (1165.6, 214), (1187, 178), (1212, 209)):                # stand-offs under the open struts
        c = cyl(u, v, 44); t = math.atan2(c[2], c[1]); [p.append(rl(axl((c[0], s * 34.6 * math.cos(t), 34.6 * math.sin(t)), (0, s * math.cos(t), math.sin(t)), [(0, 0), (0, 2.4), (9.6, 2.4), (9.6, 0)], M['blf'], 12))) for s in BOTH]
    T = tcy(35.6, -830, -1070); dr(p, T, [(1091, 217), (1099, 215.6), (1099, 223), (1091, 224.4)], .5, ['yel'], st=4., under=.8, edge=.1)
    # bell
    lathe(p, -1062, [(0, 34), (0, 52.4), (.6, 53.4), (2, 54), (16, 58.6), (34, 61.6), (34, 60), (34, 40), (12, 36), (4, 34), (0, 34)], 'pux', 108); lathe(p, -1061.6, [(0, 34), (0, 52), (10, 48), (16, 40), (16, 34)], 'puk', 96)
    rng(p, -1095, 2., 58, 62.9, 'gld', .5, 108); rng(p, -1097, 1.6, 58, 62., 'gdd', .1, 108); rng(p, -1098.4, 2.4, 58, 63.1, 'gld', .6, 108); lathe(p, -1100.6, [(0, 50), (0, 62.2), (.5, 62.6), (36, 63.2), (36, 50), (0, 50)], 'pux', 108)
    lathe(p, -1136, [(0, 52), (0, 63.6), (.6, 64), (4, 63.8), (6, 62), (6.4, 58), (4, 56), (0, 52)], 'gld', 108); lathe(p, -1100, [(0, 0), (0, 52), (38, 58.4), (41, 57.6), (41, 54), (14, 40), (12, 26), (24, 24), (24, 21), (10, 20), (10, 0), (0, 0)], 'nvd', 96)
    for r, x in ((47, -1127.4), (33, -1112.6)): GLW.append(rl(axl((x, 0, 0), (-1, 0, 0), [(0, r - 1.6), (0, r + 1.6), (1.4, r + 1.2), (1.4, r - 1.2), (0, r - 1.6)], M['cya'], 72)))
    for k in range(12): t = 2 * math.pi * k / 12; e, f = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)]); p.append(rl(HL([[(x, *(e * r + f * w)) for r, w in ((a, -1.3), (b, -1.3), (b, 1.3), (a, 1.3))] for x, a, b in ((-1111, 24, 38), (-1122, 24, 44))], 'pux')))
    # rear foot
    YF = 11.; FT = [(1177, 236), (1200, 232), (1237, 226), (1236, 251), (1233, 283), (1229, 286.4), (1210, 290), (1206, 287)]; blk(p, FT, YF, 'brd', 1.4)
    PN = [(1203, 253), (1232, 248.6), (1231, 278), (1212.4, 281.6)]; side(p, PN, YF - 1, YF + .35, 'gdd', .1); stip(p, PN, YF + .3, 40, 4); sw(p, PN + PN[:1], YF, 2.2, .9, und=.5)
    for L in ([(1206, 256), (1213, 265), (1209, 272)], [(1212, 253), (1220, 263), (1213, 277)], [(1219, 252), (1226, 262), (1219, 278)], [(1226, 251), (1230, 258)], [(1229, 262), (1224, 276)], [(1204, 262), (1218, 252)], [(1208, 270), (1229, 255)], [(1212, 278), (1230, 266)]): sw(p, L, YF, 1.3, .8, 3, und=.5, twin=False)
    return J('Rear', p)

def build_top():                                                                                                    # spotting barrel, carry handle, gold wedges, strapped ammo case
    p = []; Y = 14.; zc = q2(369, 171, 0)[1]; xs = q2(369, 171, 0)[0]; c = (0, zc)
    lathe(p, xs, [(0, 9.2), (0, 11.4), (3, 13.6), (3.8, 13.8), (27, 13.8), (27.6, 13.2), (27.6, 9.2), (0, 9.2)], 'gmt', 56, c); lathe(p, xs - 1.4, [(0, 9.3), (0, 8.4), (40, 8.4), (40, 0), (41, 0), (41, 9.3), (0, 9.3)], 'kkk', 40, c); lathe(p, xs - 27, [(0, 9), (0, 12.6), (4, 12.6), (4, 15), (5, 15.8), (13, 15.8), (14, 15), (14, 11), (22, 11), (22, 9), (0, 9)], 'blk', 56, c); rng(p, xs - 33, 2, 10, 16.3, 'gme', .5, 56, c); lathe(p, xs - 46, [(0, 0), (0, 11), (110, 11), (110, 0)], 'blf', 40, c)
    # handle: solid outline, both windows cut through, hollowed so it reads as two side plates
    H = [(449, 152), (452, 118), (458, 90), (462, 82), (470, 77), (690, 69), (697, 69.6), (702, 73), (756, 141), (756, 146), (560, 154), (549, 154), (538, 141), (526, 136)]; WB = rnd([(496, 95), (658, 87.4), (683, 86), (682, 92), (657, 133), (649, 139), (530, 137)], {0: 2, 1: 0, 2: 3, 3: 3, 4: 5, 5: 4, 6: 3}, 4); WS = rnd([(699, 92.6), (704, 95), (730, 128), (729, 134), (724, 136), (679, 141), (675, 136), (677, 129), (694, 97)], 2.5, 3)
    o = pill(at(rnd(H, {2: 5, 3: 4, 4: 4, 6: 5, 7: 6}, 5), Y), Y, 1.2, 'brz', 5); o = cut(o, *[yp(at(w, Y), -40, 40, M['brz']) for w in (WB, WS)]); zt = q2(560, 88, Y)[1]; o = cut(o, yp([(-190, zt - 1), (-460, zt - 1), (-460, 60), (-190, 60)], -8.6, 8.6, M['brd'])); o = bevel(rl(tidy(o)), .45, 2, 34); p.append(o)
    side(p, [(480, 131), (487, 131), (490, 138), (486, 143), (478, 143)], Y - 2, Y + .1, 'kkk', .05); xh = q2(459, 92, Y)[0]
    o = HL([[(x, y, z) for y, z in ring([(0, 133), (12.4, 133), (13.4, 131), (13.4, 104), (0, 104)], .8)] for x in (xh + 1.4, xh - 6)], 'gmb'); p.append(rl(o)); p.append(rl(HL([[(x, y, z) for y, z in ((-8, z0 + 4), (-1, z0 + 4), (-1, z0), (-8, z0))] for x, z0 in ((xh + 14, 88), (xh, 107))], 'gmb')))
    for u, v in ((478.4, 92), (695.6, 82)): kn(p, u, v, Y - .4, [(0, 5.2), (.9, 5.2), (1.4, 4.6), (1.4, 3.2), (.5, 3.)], 'gmt', 32); kn(p, u, v, Y - .2, [(0, 3.1), (.35, 3.1)], 'kkk', 24)
    g = lambda L, w=1.7, k=0, tw=False: sw(p, L, Y, w, .45, k, und=.4, twin=tw)
    g([(528, 84.4), (548, 83.4), (552, 78.6), (583, 76.8)]); g([(548, 83.4), (552, 87.6), (583, 86)]); g([(664, 78.4), (648, 79), (644, 74), (615, 75.4)]); g([(648, 79), (644, 83), (615, 84.6)])
    for i in range(6): a = 583 + i * 5.33; g([(a, 76.8 - i * .24), (a + 5.33, 86 - i * .24)], 1.4); g([(a + 5.33, 76.6 - i * .24), (a, 86 - i * .24)], 1.4)
    g([(460, 127), (470, 118), (475, 128), (474, 142.6), (460, 143.6), (460, 127)], 1.8); g([(470, 118), (471.6, 106)], 1.8); g([(463, 131), (469, 123), (468, 141)], 1.2); g([(471, 124), (472, 139)], 1.2)
    GP = [(494, 100), (518, 137), (494, 140), (484, 127), (490, 103)]; g(GP + GP[:1], 2.)
    for L in ([(494, 106), (490, 126), (498, 132)], [(497, 110), (499, 124), (493, 130)], [(502, 117), (503, 127), (512, 133)], [(498, 133), (507, 129), (513, 134), (500, 137), (498, 133)], [(495, 118), (505, 123)], [(500, 126), (508, 125)]): g(L, 1.2, 3)
    for A, B in (((688, 98), (666, 134)), ((716, 97), (743, 131))):
        A, B = np.array(A, float), np.array(B, float); d = (B - A) / 7; n = np.array([-d[1], d[0]]) / np.hypot(*d) * 2.4
        for i in range(7): a = A + d * i; g([tuple(a + n * (-1) ** i), tuple(a + d - n * (-1) ** i)], 1.2); g([tuple(a - n * (-1) ** i), tuple(a + d + n * (-1) ** i)], 1.2)
    # centre rail under the handle
    a, b = q2(520, 133, 0), q2(662, 124, 0); o = HL([[(x, y, z) for y, z in hs2([(0, 101), (5, 101), (6, 100), (6, 95), (7.4, 94), (7.4, 84), (0, 84)])] for x in (-230, -470)], 'brz'); bb(p, o, .5, 2)
    # violet V bracket with its grey inset, olive brace
    Y2 = 20.; V = rnd([(448, 151), (541, 143.6), (550, 153.6), (497, 188), (489, 186), (449, 168)], {4: 2, 3: 2}, 3); W = rnd([(472, 159.4), (522, 154.6), (524, 159), (495, 183), (488, 180), (470, 168)], 3, 4); o = pill(at(V, Y2), Y2, 1., 'pur', 5); o = cut(o, *slot(W, 8, Y2, 'puk')); p.append(rl(o)); side(p, rnd([(474, 162), (512, 157), (512, 162), (494, 177), (487, 176), (473, 167)], 3, 4), 7, 14.5, 'gry', 1.2)
    for u, v in ((463, 157), (533, 152)): pls_ = [(u - 3, v - 3), (u + 1, v - 3.4), (u - 1, v + 1), (u + 2.6, v + 5)]; sw(p, pls_, Y2, 1.5, .4, 0, m='crm', twin=False, und=.4); sw(p, [(u + 2.6, v - 2), (u - 1, v + 5.4)], Y2, 1.5, .4, 0, m='crm', twin=False, und=.4)
    blk(p, [(441, 168), (449, 169), (489, 188), (502, 205), (489, 210), (441, 182)], 17, 'brd', 1.2); blk(p, [(438, 176), (460, 190), (460, 216), (420, 222), (440, 196)], 9, 'pud', 1.2); blk(p, [(500, 186), (552, 154), (575, 156), (520, 192), (518, 204), (500, 204)], 23, 'pud', 1.2)
    YW = 30.; WG = [(518, 190), (569, 157), (621, 150), (623, 178), (606, 179), (574, 196), (519, 200)]; blk(p, WG, YW, 'pur', 1.2); WI = [(521, 191.6), (570.6, 160), (618, 156.6), (618, 174.6), (604, 175.6), (574, 192.6), (521, 198)]; side(p, WI, YW - 1, YW + .3, 'puk', .05); sw(p, WI + WI[:1], YW + .2, 2.3, .8, und=.6)
    g = lambda L, w=1.5, k=4: sw(p, L, YW + .3, w, .65, k, und=.5, twin=False)
    for L in ([(524, 194), (530, 189), (536, 193), (531, 196)], [(538, 186), (545, 182), (550, 187), (545, 191), (540, 189)], [(553, 189), (553, 178), (560, 172), (567, 176)], [(557, 190), (557, 180), (563, 176)], [(561, 190), (561, 182), (566, 178)], [(566, 168), (567, 180), (574, 187), (584, 183), (588, 172), (585, 163)], [(570, 172), (573, 180), (580, 179), (583, 168), (578, 163)],
              [(588, 163), (596, 166), (594, 178)], [(598, 172), (603, 164), (612, 160), (616, 163)], [(601, 173), (606, 167), (615, 167)], [(604, 160), (609, 172), (616, 171)], [(577, 162), (598, 160)], [(545, 178), (556, 171)]): g(L)
    blk(p, [(574, 197.6), (612, 178.6), (634, 176), (634, 214), (578, 216)], 27, 'blf', 1.2); kn(p, 598, 193.6, 27, [(0, 4.), (.5, 4.), (.6, 3.4), (.3, 3.2)], 'gdd', 28); ftx(p, 'VOIDHAWK', (607, 193.6), (629, 190), 27, 3.4, 'gld', .02); sw(p, [(576, 196.6), (610, 180)], 27, 1., .3, m='gme', twin=False, und=.3)
    return J('Top', p)

def build_case():                                                                                                   # rounded violet ammo case, three bronze straps, bungee and gold front catch
    p = []; YC = 47.; xf, xr = -391., -521.; zt, zb = 84., 7.
    def sec(k): r = 15.; H = [(0, zt - k)] + [(YC - k - r + r * math.sin(t), zt - k - r + r * math.cos(t)) for t in np.linspace(0, math.pi / 2, 9)] + [(YC - k, 24), (YC - k - 5, 14), (YC - k - 14, zb + k), (0, zb + k)]; return H
    S = [(xf + 0., 9), (xf - .7, 6), (xf - 2.4, 3.2), (xf - 5.4, 1.2), (xf - 9, .2), (xf - 11, 0), (xr + 11, 0), (xr + 9, .2), (xr + 5.4, 1.2), (xr + 2.4, 3.2), (xr + .7, 6), (xr, 9)]
    o = HL([[(x, y, z) for y, z in hs2(sec(k))] for x, k in S], 'pur'); GX = [q2(u, v, YC)[0] for u, v in ((724.6, 210), (759.4, 205), (793, 200), (825, 196))]; ZG = q2(759, 172, YC)[1]
    o = cut(o, *[yp([(x + 2.7, ZG), (x + 1.6, ZG + 3.4), (x - 1.6, ZG + 3.4), (x - 2.7, ZG), (x - 2.7, -20), (x + 2.7, -20)], *sorted((s * (YC - 5.4), s * 80)), M['puk']) for x in GX for s in BOTH]); o = bevel(rl(tidy(o)), .8, 2, 30); p.append(o); T = [tree(o)]
    zz = lambda z: [(YC + .2, z)]
    for x0, x1 in ((GX[0] - 5, GX[1] + 5), (GX[1] - 5, GX[2] + 5), (GX[2] - 5, GX[3] + 5)):
        for s in BOTH: P = [(x0, ZG - 4), (x1, ZG - 4), (x1, 27), (x0, 27)]; p.append(rl(HL([[(a, s * y, b) for a, b in ([tuple(q) for q in ins_(P, i)] if i else P)] for y, i in ((YC - 1, 0), (YC + .5, 0), (YC + 1., .5))], 'pul')))
    for t, a, b in ((((731, 184.6), (753, 181)), (735, 191), (748, 188.8)), (((767, 180.6), (789, 177)), (769, 187.4), (786, 184.6)), (((799, 177), (820, 174)), (804, 183.6), (816, 181.6))):
        sw(p, list(t), YC + 1, 1.4, .3, m='crm', twin=False, und=.4); ftx(p, 'HK-XIV', a, b, YC + 1, 2.6, 'crm', .02)
    # bronze straps over the lid
    for u, v in ((733, 152), (767, 147.6), (802, 143)):
        x = q2(u, v, YC - 6)[0]; H = [(y, z) for y, z in sec(0)[:9]]; H = [(0, zt)] + H[1:] + [(YC, zt - 21)]; q = H[::-1]; L = [(-y, z) for y, z in H[:0:-1]] + H; o = []
        A = np.array(L, float); d = np.gradient(A, axis=0); d /= np.hypot(*d.T)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1); n = n if n[len(n) // 2][1] > 0 else -n
        SS = [[(x + w, *(A[i] + n[i] * h)) for w, h in ((-5.4, -1), (-5.4, 2.), (-4.4, 3.), (4.4, 3.), (5.4, 2.), (5.4, -1))] for i in range(len(A))]; r = 6; V = [q for s in SS for q in s]; F = [(i * r + j, i * r + (j + 1) % r, (i + 1) * r + (j + 1) % r, (i + 1) * r + j) for i in range(len(A) - 1) for j in range(r)] + [tuple(range(r))[::-1], tuple((len(A) - 1) * r + j for j in range(r))]
        p.append(rl(fx(mat(_mesh('st', [tuple(at3(*q)) for q in V], F, M['brs']), M['brs']))))
        for k in (2, 5):
            for s in (-1, 1): a, m_ = A[len(A) // 2 + s * (k + 1)], n[len(A) // 2 + s * (k + 1)]; p.append(rl(tubes([[(x - 4, *(a + m_ * 3.05)), (x + 4, *(a + m_ * 3.05))]], .35, M['brd'], 6)))
    # stowage posts and the bungee
    for u, v in ((735, 199), (806, 190)): kn(p, u, v, YC, [(0, 5.6), (2, 5.6), (2.6, 5), (12, 4.6), (13, 4), (13, 3.2), (17, 3), (17.6, 2.4), (17.6, 0)], 'blk', 28); kn(p, u, v, YC + 14, [(0, 3.4), (2.4, 3.4), (2.8, 3), (2.8, 0)], 'brg', 20)
    for u, v in ((735, 216), (800, 207)): kn(p, u, v, YC, [(0, 5.2), (6, 5.2), (7, 4.6), (7, 0)], 'blk', 28); kn(p, u, v, YC + .3, [(0, 6.4), (.7, 6.4), (.7, 5.2)], 'gme', 28)
    CB = lambda L, r=2.: [p.append(rl(tubes([[(q2(u, v, y)[0], s * y, q2(u, v, y)[1]) for u, v, y in cr3(L, 5)]], r, M['cbl'], 10))) for s in BOTH]
    CB([(696, 249, 40), (712, 235, 51), (728, 216, 55), (741, 207.6, 55), (770, 203, 55), (806, 198, 55), (838, 194, 53), (850, 190, 48), (846, 186, 41), (832, 188, 38)]); CB([(698, 252, 38), (716, 240, 50), (734, 222, 54), (746, 216.6, 54), (780, 211.6, 54), (812, 207.6, 54), (840, 205, 52), (844, 216, 48), (836, 228, 43), (826, 232, 38)])
    # gold front catch: two inlaid plates on a stepped tongue
    fr = lambda P, h, m, r=.5: frx(p, P, xf, h, m, r)
    fr([(652, 191), (658, 190), (691, 194), (696, 197), (695, 220), (650, 216)], 5., 'brd', 1.); fr([(654, 194), (692, 197.4), (692, 217), (652, 213.6)], 5.3, 'puk', .1); fr([(651, 215), (695, 219), (688, 231), (644, 226)], 9., 'gms', 1.); fr([(644, 226), (687, 230), (687, 249), (650, 246)], 10., 'brd', 1.); fr([(647, 229), (684, 232.4), (684, 246), (650, 243.4)], 10.3, 'puk', .1)
    for x, L in ((xf + 5.4, [(654, 194), (692, 197.4), (692, 217), (652, 213.6), (654, 194)]), (xf + 10.4, [(647, 229), (684, 232.4), (684, 246), (650, 243.4), (647, 229)])): frl(p, L, x, .6)
    for x, LL in ((xf + 5.4, ([(657, 196), (661, 205), (656, 211)], [(663, 196), (667, 206), (661, 213)], [(669, 197), (672, 207), (666, 214)], [(675, 197), (676, 207), (671, 215)], [(681, 198), (679, 208), (688, 215)], [(687, 199), (684, 207), (691, 211)], [(657, 204), (673, 214)])), (xf + 10.4, ([(650, 232), (657, 241)], [(655, 231), (653, 242)], [(662, 232), (667, 244)], [(669, 232), (663, 243)], [(675, 233), (681, 245)], [(681, 234), (674, 244)]))):
        for L in LL: frl(p, [q[:2] for q in cr3([(*q, 0) for q in L], 3)], x, .42)
    for u, v in ((634.6, 154), (690, 161)): y, z = fq(u, v, xf - 3); [p.append(rl(axl((xf - 5, s * abs(y), z), (1, 0, 0), [(0, 3.4), (5., 3.4), (5.6, 2.8), (5.6, 1.4), (4.8, 1.2), (4.8, 0)], M['blk'], 24))) for s in BOTH]
    blk(p, [(700, 254), (828, 236), (826, 262), (702, 280)], 26, 'brd', 1.); return J('Case', p)

def build_optic():                                                                                                  # wide open hood: clear through from behind, thin violet reticle, projected panel floating ahead
    p = []; xf = -603.; Z1, Z0 = 159.5, 101.; F0 = lambda k=0: [(0, Z1 - k), (28.5 - k * .6, Z1 - k), (37 - k, 145 - k * .3), (37 - k, 118 + k * .3), (29 - k * .4, Z0 + 5 + k), (0, Z0 + 5 + k)]
    X = lambda u, v, Y=37: q2(u, v, Y)[0]; xb = X(948, 60); xe = X(1000, 60, 33)
    o = HL([[(x, y, z) for y, z in ring(F0(k), 1.2)] for x, k in ((xf, .8), (xf - .8, 0), (xb, 0), (xb - 1, .8))], 'plv'); o = cut(o, HL([[(x, y, z) for y, z in ring(F0(5), 1.2)] for x in (xf + 6, xb - 6)], 'puk')); bb(p, o, .5, 2, 26)
    r = HL([[(x, y, z) for y, z in ring([(0, 153 - k), (25 - k, 153 - k), (32 - k, 142 - k), (32 - k, 118 + k), (26 - k, Z0 + 7 + k), (0, Z0 + 7 + k)], 1.2)] for x, k in ((xb + 4, 0), (xe + 8, 0), (xe + 1, 3), (xe, 4))], 'plv'); r = cut(r, HL([[(x, y, z) for y, z in ring([(0, 150), (22.6, 150), (28.6, 140.4), (28.6, 119.6), (23.6, Z0 + 11), (0, Z0 + 11)], 1.2)] for x in (xb + 10, xe - 8)], 'puk')); bb(p, r, .5, 2, 26)
    xk = X(996, 60, 32); rr = HL([[(x, y, z) for y, z in ring([(0, 153.5), (25.3, 153.5), (32.5, 142.2), (32.5, 117.8), (26.2, Z0 + 6.6), (0, Z0 + 6.6)], 1.2)] for x in (xk + 1.4, xk - 1.4)], 'blk'); rr = cut(rr, HL([[(x, y, z) for y, z in ring([(0, 150), (22.6, 150), (28.6, 140.4), (28.6, 119.6), (23.6, Z0 + 11), (0, Z0 + 11)], 1.2)] for x in (xk + 8, xk - 8)], 'puk')); p.append(rl(rr))
    # dark front bezel and lower chin
    b = HL([[(x, y, z) for y, z in ring(F0(k), 1.2)] for x, k in ((xf + 1.6, 1.6), (xf + .6, .7), (xf - 1, .7))], 'blk'); b = cut(b, HL([[(x, y, z) for y, z in ring(F0(5), 1.2)] for x in (xf + 6, xf - 6)], 'puk')); p.append(rl(b))
    ch = HL([[(x, y * k, z) for y, z in hs2([(0, zt), (30, zt), (34, zt - 3), (32, 98), (0, 98)])] for x, k, zt in ((xf + 24, .86, 102.6), (xf + 22, .9, 104), (xf - 1, 1, 114), (xf - 20, 1, 112))], 'pud'); ch = cut(ch, HL([[(x, y, z) for y, z in ring([(0, 160), (32, 160), (32, 112), (26, 107.6), (0, 107.6)], 1.)] for x in (xf + .8, xf - 40)], 'puk')); bb(p, ch, .6, 2, 26)
    for y in (12, 20): p.append(rl(HL([[(x, a, z) for a, z in ((y - 1.2, zz_ + .4), (y + 1.2, zz_ + .4), (y + 1.2, zz_ - 2), (y - 1.2, zz_ - 2))] for x, zz_ in ((xf + 19, 105), (xf + 9, 109.6))], 'pul')))
    # side truss, vents and turret
    Y = 37.; A = [(903, 77), (930, 41.6), (965, 48.6), (966, 53), (949, 78), (903, 81)]; o = pill(at(A, Y + 1.4), Y + 1.4, .6, 'plv', 4); o = cut(o, *slot([(911, 76), (931, 50), (943, 76)], Y + .1, Y + 1.4, 'pud'), *slot([(936, 48.6), (963, 54), (948, 75)], Y + .1, Y + 1.4, 'pud')); o = cut(o, yp([(xf + 60, 60), (xb - 90, 60), (xb - 90, 200), (xf + 60, 200)], -(Y - .6), Y - .6, M['puk'])); p.append(rl(o))
    side(p, [(904, 82), (948, 79), (948, 94), (886, 101), (886, 97)], Y - 1, Y + 1.2, 'pul', .5); side(p, rnd([(923, 90.4), (938, 89), (938, 95), (923, 96.4)], 1.5, 3), Y, Y + 1.35, 'kkk', .05); side(p, [(925, 92), (936, 91), (936, 93), (925, 94)], Y, Y + 1.6, 'gme', .1)
    for a in range(3): sw(p, [(905, 87 + a * 2.6), (917 - a * 2, 86 + a * 2.6)], Y + 1.2, .9, .2, m='crm', twin=False, und=.3)
    side(p, [(924, 31), (928, 30.6), (930, 40), (904, 73), (902, 70), (924, 43)], Y - 9, Y - .2 + .5, 'blk', .3)
    side(p, [(963, 53), (993, 52), (993, 88), (963, 95)], 30, 33.4, 'pul', .6); kn(p, 968, 77, 32, [(0, 12.4), (3, 12.4), (3.6, 11.6), (3.6, 9)], 'blk', 44); kn(p, 971.6, 76, 34, [(0, 9.4), (5, 9.4), (6, 8.6), (6, 0)], 'gme', 40); bar(p, 971.6, 76, 34, 5., 6.3, 1.3, 13.); [bar(p, 971.6, 76, 34, 5., 6.2, .7, 9., d) for d in (-3.6, 3.6)]
    # clear glass and reticle; the photo's dense text grid is thinned so the target stays visible
    ZC = 131.; IN = lambda k: ring(F0(5 + k), 1.2); xg = xf - 5; GPN.append(rl(fx(HL([[(x, y, z) for y, z in IN(0)] for x in (xg, xg - .5)], 'gls')))); ln = lambda a, b, r=.17, x=xg + .3, B=GDR, m='org': B.append(rl(tubes([[(x, *a), (x, *b)]], r, M[m], 6)))
    circ = lambda r, w, x, B, m, a=0, b=2 * math.pi, n=48: B.append(rl(tubes([[(x, r * math.cos(t), ZC + r * math.sin(t)) for t in np.linspace(a, b, n)]], w, M[m], 6)))
    circ(15.6, .2, xg + .3, GDR, 'org'); circ(4.4, .16, xg + .3, GDR, 'org', n=32); GDR.append(rl(axl((xg + .5, 0, ZC), (-1, 0, 0), [(0, 0), (0, .5), (.4, .5), (.4, 0)], M['org'], 16)))
    for s in BOTH: ln((s * 6, ZC), (s * 28, ZC)); ln((0, ZC + s * 6), (0, ZC + s * 18.6)); [ln((s * y, ZC - 1.1), (s * y, ZC + 1.1), .12) for y in (11, 20, 24)]
    OPX['x'], OPX['z'] = xg, ZC
    xh = q2(787, 66, 0)[0]; HO = [(-44, ZC - 27), (44, ZC - 27), (44, ZC + 29), (-44, ZC + 29)]; GPN.append(rl(fx(HL([[(x, y, z) for y, z in HO] for x in (xh, xh - .4)], 'gls')))); hl = lambda a, b, r=.16: ln(a, b, r, xh + .3, GLW, 'cya')
    for a, b in zip(HO, HO[1:] + HO[:1]): hl(a, b, .24)
    circ(18, .18, xh + .3, GLW, 'cya', math.radians(-20), math.radians(200)); hl((-17, ZC - 6), (0, ZC - 21)); hl((17, ZC - 6), (0, ZC - 21))
    for s in BOTH: hl((s * 24, ZC), (s * 43.6, ZC)); hl((0, ZC + s * 20), (0, ZC + s * 26.4)); [hl((s * 43.6, z), (s * 40, z), .12) for z in (ZC - 18, ZC - 9, ZC + 9, ZC + 18)]
    for s in BOTH: GLW.append(rl(tubes([[(xf + 1, s * 33, 116), (xh, s * 43.8, ZC - 26.8)]], .22, M['cya'], 6)))
    # rail clamp with two capped screws, bronze riser, gold truss wedge
    YM = 19.; blk(p, [(872, 116), (958, 109), (957.6, 121), (872, 128.4)], YM, 'pul', 1.); side(p, [(866, 117), (873, 116), (873, 128.4), (868, 129)], YM - 5, YM + .4, 'nvd', .3)
    for u, v in ((903, 123), (944.6, 117)): side(p, [(u - 13, v - 5), (u + 1, v - 6), (u + 1, v + 6), (u - 13, v + 7)], YM - 2, YM + 6, 'blk', 1.); kn(p, u, v, YM + 4, [(0, 6.4), (5, 6.4), (5.8, 5.6), (5.8, 0)], 'gme', 36); bar(p, u, v, YM + 4, 4.8, 6., 1.2, 8.)
    o = HL([[(x, y, z) for y, z in ring([(0, 108), (24, 108), (26, 105), (26, 98), (0, 98)], .8)] for x in (-585, -712)], 'blf'); bb(p, o, .5, 2)
    blk(p, [(868, 128), (948, 122), (944, 136), (905, 152), (858, 170), (850, 178), (840, 178)], 13, 'brz', 1.2); YG = 19.; blk(p, [(848, 176), (858, 168), (906, 148), (946, 130), (948, 170), (944, 176), (880, 181), (852, 181)], YG, 'pur', 1.2)
    WG = [(853.6, 176.4), (946, 135.6), (946, 150), (941, 155), (940, 170.6), (880, 177.6)]; side(p, WG, YG - 1, YG + .3, 'pud', .05); sw(p, WG + WG[:1], YG + .2, 2.4, .9, und=.6); g = lambda L, w=2.: sw(p, L, YG + .3, w, .8, 0, und=.5, twin=False)
    for L in ([(871, 175), (875, 168)], [(881, 167), (888, 175.6)], [(888, 175.6), (899, 157.6)], [(901, 157), (914, 172)], [(914, 172), (927, 145)], [(922, 171), (934, 141.4)], [(936, 143), (938, 169)], [(931, 170), (937, 154)]): g(L)
    q = random.Random(3); n = 0
    for _ in range(900):
        u, v = q.uniform(858, 945), q.uniform(138, 176)
        if inpoly(WG, u, v) and dpoly(WG, u, v) > 2.2 and n < 90: n += 1; a = q.uniform(0, 3.1); sw(p, [(u - 1.3 * math.cos(a), v - 1.3 * math.sin(a)), (u + 1.3 * math.cos(a), v + 1.3 * math.sin(a))], YG + .3, .9, .4, m='gdl', twin=False, und=.3)
    # cheek rest
    YK = 11.; blk(p, [(948, 128), (985, 125), (1002, 132), (1042, 149), (1041, 152.6), (1014, 150.4), (992, 144), (980, 146), (948, 148)], YK, 'pur', 1.); blk(p, [(949, 140), (988, 138), (992, 145), (985.6, 149), (983, 157), (980, 172), (950, 172)], YK - .6, 'pur', 1.); side(p, [(953, 130), (985, 127.4), (985, 145), (953, 149)], YK - 1, YK + 1., 'pul', .4); QP = [(958, 133), (985, 130), (985, 141), (958, 143.6)]; side(p, [(958, 132.6), (985, 129.6), (985, 141.4), (958, 144)], YK, YK + 1.2, 'gdd', .05); sw(p, QP + QP[:1], YK + 1.1, 1.4, .6, und=.4)
    for i in range(7): a = 958 + i * 3.86; [sw(p, [(a, y0 - i * .42), (a + 3.86, y1 - i * .42)], YK + 1.1, 1.2, .5, und=.4, twin=False) for y0, y1 in ((133, 138), (138, 133), (138, 143.4), (143.4, 138))]
    side(p, rnd([(948, 158), (962, 158.6), (964, 162), (960, 165), (948, 165)], 2, 3), YK - 3, YK + .1, 'kkk', .05)
    # skeleton S bracket ahead of the riser
    YS = 14.; SB = rnd([(752, 99), (814, 95), (834, 103.6), (850, 119), (848, 140.6), (838, 140.6), (826, 123), (830, 130), (826, 146), (822, 156), (776, 158), (778, 142), (764, 122)], {2: 2, 3: 0}, 3); o = pill(at([(763, 106), (834, 103.6), (850, 119), (848, 140.6), (838, 140.6), (833, 131), (830, 146), (824, 158), (780, 160), (782, 140), (764, 120)], YS), YS, 1.2, 'pul', 5)
    o = cut(o, *[yp(at(rnd(w, 3.4, 4), YS), -40, 40, M['puk']) for w in ([(782, 121), (822, 116.6), (831, 128), (826, 125.4), (790, 129), (783, 129)], [(803, 136), (820, 134.4), (821, 142), (805, 143)])]); p.append(rl(o)); TP = [(795, 107), (830, 104.4), (843, 120), (836, 122.4), (826, 109.6), (795, 111)]; side(p, TP, YS - 1, YS + .3, 'gdd', .05)
    for i in range(9): a = 796 + i * 3.6; sw(p, [(a, 107.4 - i * .28), (a + 3.4, 111 - i * .28)], YS + .2, 1., .5, und=.3, twin=False); sw(p, [(a + 3.4, 107.2 - i * .28), (a, 111 - i * .28)], YS + .2, 1., .5, und=.3, twin=False)
    for i in range(3): sw(p, [(829 + i * 4, 108 + i * 4.6), (836 + i * 4, 109.4 + i * 4.6)], YS + .2, 1.2, .5, und=.3, twin=False)
    blk(p, [(742, 98), (766, 97), (782, 126), (782, 160), (746, 158)], 9, 'blf', 1.); blk(p, [(826, 124), (872, 122), (868, 140), (850, 180), (820, 182)], 8, 'nvd', 1.); return J('Optic', p)

def braid(p, A, B, R, rows, m0, m1, d=1.3, nt=60):                                                                  # herringbone leather wrap: overlapping strips that lift toward one edge, dark in the crease
    A, B = np.array(A, float), np.array(B, float); L = np.linalg.norm(B - A); w = (B - A) / L; e = np.array([0, 1., 0]); f = np.cross(w, e); pt = L / rows; ns = rows * 7; V = []; F = []; ix = []
    for i in range(ns + 1):
        for j in range(nt): a = 2 * math.pi * j / nt; tr = abs(((a / math.pi * 2 + .5) % 1) - .5) * 2; q = (i / 7 + tr * 1.15) % 1; h = d * min(1, q / .16) * (1 - .45 * q); V.append(tuple(A + w * L * i / ns + (e * math.cos(a) + f * math.sin(a)) * (R + h))); ix.append(q)
    for i in range(ns):
        for j in range(nt): F.append((i * nt + j, i * nt + (j + 1) % nt, (i + 1) * nt + (j + 1) % nt, (i + 1) * nt + j))
    F += [tuple(range(nt))[::-1], tuple(range(ns * nt, (ns + 1) * nt))]; o = _mesh('br', [tuple(at3(*q)) for q in V], F, M[m0]); o.data.materials.clear(); [o.data.materials.append(M[q]) for q in (m0, m1)]
    for g in o.data.polygons: g.material_index = 1 if len(g.vertices) == 4 and min(ix[v] for v in g.vertices) < .1 else 0
    p.append(rl(fx(o)))

def build_frame():                                                                                                  # cradle nose, violet lower plate, slotted rail, brushed receiver with guard and grip frame
    p = []; YN = 25.; blk(p, [(183, 457), (238, 446), (322, 426), (334, 424), (334, 494), (322, 492), (278, 479), (230, 460), (183, 469)], YN, 'brd', 2.2); q = p.pop(); q = cut(q, axl((20, 0, 0), (-1, 0, 0), [(0, 0), (0, 61.8), (89, 61.8), (89, 0)], M['brd'], 96), *[HL([[(x, s * y, z) for x, y in ((8, 10), (8, 40), (-30, 40), (-30, 27.4))] for z in (-120, -20)], 'brd') for s in BOTH]); p.append(bevel(rl(tidy(q)), .7, 2, 34))
    PN = [(239, 447), (321.6, 429), (322.6, 477.6)]; side(p, PN, YN - 1, YN + .3, 'puk', .05); sw(p, PN + PN[:1], YN + .1, 2.6, .9, und=.6); g = lambda L, w=1.7: sw(p, L, YN + .2, w, .8, 5, und=.5, twin=False)
    for L in ([(250, 443), (262, 447), (276, 449), (283, 445)], [(263, 441), (270, 447), (284, 447), (293, 442)], [(258, 450), (270, 451), (280, 454), (274, 458)], [(301, 434), (296, 443), (299, 453), (307, 459), (315, 454), (319, 444), (314, 435), (306, 434), (303, 440), (308, 445), (314, 443)], [(284, 465), (284, 456), (292, 447)], [(290, 467), (289, 457), (295, 449)], [(294, 450), (296, 460), (307, 465)], [(312, 460), (314, 466), (318, 463), (319, 470)], [(296, 468), (306, 472), (318, 475)], [(272, 458), (280, 462)]): g(L)
    Y = 34.; P = [(346, 420), (353, 412), (456, 391), (512, 382), (524, 392), (548, 398), (557, 416), (568, 419), (625, 407), (627, 438), (613, 446), (595, 443), (549, 428), (440, 450), (378, 468), (364, 466), (361, 453), (360, 486), (346, 492)]
    o = pill(at(rnd(P, {0: 4, 4: 5, 6: 6, 7: 5, 9: 5, 10: 5, 14: 3}, 4), Y), Y, 2.6, 'pur', 5); o = cut(o, *[yp(at(cap((u, v), (u2, v2), r), Y), *sorted((s * (Y - 7), s * (Y + 9))), M['puk']) for u, v, u2, v2, r in ((608, 416, 608, 416.6, 3.6), (620, 413.6, 620, 414, 3.8), (613.6, 416, 613, 434, 2.4), (607, 428, 619, 424, 2.8), (608, 427, 619, 434, 2.8)) for s in BOTH])
    o = gv(o, Y, [(453, 390), (457.6, 396), (457, 422), (450, 430.6), (361, 452)], 3., 1.7, 'puk'); p.append(rl(o))
    for i, (t, a, b) in enumerate((('CENTRAL FIRE UNIT', (371, 425.6), (415, 416.6)), ('VOIDHAWK HEAVY ORDNANCE', (371, 432.6), (427, 421)), ('TUBE LAUNCHED - 90 MM', (371, 439.6), (421, 429.4)))): ftx(p, t, a, b, Y, 2.7, 'crm', .02)
    hawk(p, 485, 417, 19, Y, 'wht'); sw(p, [(471, 436.4), (500, 430)], Y, 1.6, .2, m='crm', twin=False, und=.3)
    # slotted rail under the plate
    YR = 12.; RL = [(340, 470), (440, 446), (600, 432), (606, 446), (605, 462), (599, 468.4), (562, 479), (552, 475.6), (537, 456), (490, 466), (446, 470), (436, 482), (364, 500), (346, 492)]; o = pill(at(rnd(RL, {4: 4, 5: 3, 7: 5, 8: 4, 10: 2, 11: 3, 12: 3}, 4), YR), YR, 1.4, 'brz', 5); o = cut(o, *[yp(at([(384, 468), (442, 455), (431, 473.4), (391, 482)], YR), -40, 40, M['blf'])]); p.append(rl(o)); blk(p, [(456, 446), (487, 440), (488, 472.4), (459, 478.4)], 17, 'brz', 1.2)
    blk(p, [(586, 444), (608, 445), (608, 450), (597, 453)], 20, 'kkk', .6)
    # receiver: grey plate flowing into guard and grip frame
    YF = 16.; F1 = [(562, 390), (604, 367), (700, 346), (935, 304), (938, 345), (806, 373), (732, 388), (724, 412), (628, 433), (562, 419)]; o = pill(at(F1, YF), YF, 1.2, 'brz', 5); GL = [[(738, 381.6), (747, 370), (870, 345), (922, 334)], [(733, 383), (800, 368.6), (926, 343)], [(631, 380), (697, 366), (702, 361), (703, 349)]]
    for L in GL: o = gv(o, YF, L, 1.7, 1.2, 'kkk')
    o = cut(o, *slot([(914, 336), (922, 333.6), (928, 343), (914, 347)], YF - 4, YF, 'kkk')); p.append(rl(o)); blk(p, [(640, 340), (930, 286), (930, 312), (640, 370)], 9, 'brd', 1.)
    G2 = [(612, 447), (626, 426), (722, 404), (734, 380), (800, 366), (808, 374), (797, 389), (788, 384.6), (747, 391.6), (739, 401), (738, 418), (744, 431), (767, 463), (773, 487), (774.6, 512), (754, 518), (743, 499), (725, 459), (718, 453), (701, 453.6), (684, 462.6), (680.6, 470), (679, 484), (658, 489.6), (642, 487.6), (627, 477), (617, 462)]
    o = pill(at(rnd(G2, {8: 7, 9: 6, 10: 6, 20: 5, 21: 3, 22: 3, 23: 8, 24: 8, 25: 8, 26: 8}, 4), YF), YF, 2.2, 'brz', 6); o = cut(o, yp(at(rnd([(645, 428), (710.6, 412), (710, 438), (702, 449), (657, 458.6), (650, 454)], {3: 6, 4: 6, 5: 6, 0: 2}, 5), YF), -40, 40, M['brz'])); o = bevel(rl(tidy(o)), .7, 2, 40); p.append(o)
    side(p, [(637, 402.6), (731, 383.6), (723, 408.4), (637, 423.6)], YF - 1, YF + .7, 'pur', .4); side(p, rnd([(631, 393), (636, 390.4), (641, 391.6), (642, 402), (637, 404), (637, 423), (630.6, 424)], 2, 3), YF - 1, YF + .9, 'kkk', .2); kn(p, 634, 397, YF + .6, [(0, 1.7), (.9, 1.7), (1.1, 1.4), (1.1, 0)], 'gme', 16)
    ftx(p, 'VOIDHAWK ARMORY - MODEL-IV', (752, 361), (860, 337.4), YF, 6.8, 'wht', .04); ftx(p, 'USS 3016508', (668, 413), (709, 404), YF + .7, 6., 'wht', .03)
    side(p, rnd([(619, 352), (628, 350), (630, 372), (634, 379), (627, 380.4), (620, 368)], 2, 3), YF - 1, YF + 3., 'blk', .8)
    # grip: rolled violet front strap, inlaid violet panel, all edged in gold
    o = pill(at([(697, 459), (724, 455), (753.6, 513), (731, 518)], 13.6), 13.6, 7.5, 'puw', 9); p.append(rl(o)); GP = rnd([(711, 446.6), (728, 433.6), (736, 434.6), (771, 485.6), (774, 494), (773.4, 508), (754, 515), (750, 500), (727, 458), (721, 452.8), (711, 453.6)], {1: 3, 2: 3, 4: 2, 8: 3, 9: 3}, 4); side(p, GP, YF - 1, YF + .8, 'puq', .6); sw(p, GP + GP[:1], YF + .3, 2., .9, m='gld', twin=False, und=.8)
    sw(p, cr3([(*q, 0) for q in ((689, 458), (699, 450), (711, 446.6))], 4) and [(686, 461), (699, 450.6), (711, 446.6)], YF, 1.6, .5, 3, twin=False, und=.5); sw(p, [(723, 456.6), (728, 461), (749, 501), (753, 514)], YF, 1.6, .6, 3, twin=False, und=1.4); p.append(rl(tubes([[(q2(741, 517, 12)[0], 0, 0)] * 2], .01, M['gld'], 3))) if 0 else None
    for LP, u, v, r in (([(861, 327), (871, 318), (899, 313), (902.6, 319), (897, 342), (890, 351), (880, 351.6), (871, 342)], 884, 334, 6.4), ([(925, 316), (931, 309), (950, 305), (952, 311), (949, 331), (943, 338), (935, 336), (929, 327)], 942, 322, 5.4)):
        side(p, rnd(LP, 3, 3), YF - 3, YF + 5, 'gmt', 1.2); c = np.mean(LP, 0); side(p, rnd([tuple(c + (np.array(q) - c) * .74) for q in LP], 2.4, 3), YF + 4, YF + 5.3, 'kkk', .1); kn(p, u, v, YF + 4.6, [(0, r), (2.4, r), (3., r - .8), (3., r * .56), (1.6, r * .5), (1.6, 0)], 'gme', 28); kn(p, u, v, YF + 5.8, [(0, r * .46), (.5, r * .46)], 'kkk', 6)
    # gold lattice fin under the venturi
    LF = [(947, 298), (976, 288), (1033, 267), (1034, 273), (986, 313.6), (972, 316), (964, 311.4), (950, 311)]; blk(p, LF, 11, 'pud', 1.); LG = [(951, 300), (977, 290.6), (1029, 270), (985, 309.6), (973, 312.6), (965, 308), (952, 308)]; sw(p, LG + LG[:1], 11, 2.2, 1., und=.6); stip(p, LG, 11.1, 60, 6)
    for L in ([(957, 298), (962, 307)], [(964, 296), (958, 307)], [(966, 295), (972, 311)], [(975, 292), (966, 307)], [(980, 290), (986, 306)], [(988, 288), (980, 308)], [(992, 286), (998, 296)], [(1001, 282), (991, 302)], [(1007, 279), (1008, 287)], [(1012, 277), (1002, 292)]): sw(p, L, 11, 1.8, .9, und=.6, twin=False)
    kn(p, 978.6, 300, 11, [(0, 5.4), (1.1, 5.4), (1.2, 4.6), (.8, 4.4), (.8, 0)], 'gdd', 28); blk(p, [(946, 268), (1000, 252), (1010, 262), (976, 292), (948, 302)], 7, 'pud', 1.)
    return J('Frame', p)

def build_trigger():
    p = []; o = pill(at(rnd([(675, 420), (683, 416), (708, 411), (708, 432), (704, 442), (696, 449), (673, 453), (670.6, 447), (675, 437), (676.6, 428)], {0: 2, 4: 5, 5: 5, 6: 2, 8: 6}, 4), 6.6), 6.6, 1.8, 'pur', 6); p.append(rl(o)); side(p, [(684, 419), (704, 415), (702, 437), (695, 444), (684, 446)], 6, 7.1, 'pud', .4)
    for v in (423.4, 437): sw(p, [(689, v + 1.4), (701, v - 1.4)], 7.1, 1., .3, m='sil', twin=False, und=.3)
    return J('Trigger', p)

def build_stock():                                                                                                  # skeleton stock: violet core, bronze-edged A-frame, rolled steel toe
    p = []; YS = 13.; blk(p, rnd([(798, 455), (808, 374), (818, 369.6), (945, 346), (946, 354), (934, 386), (927, 402), (895, 440), (880, 445), (834, 487), (812, 506), (798, 510)], {6: 5, 7: 3}, 4), YS, 'pur', 2.2); blk(p, [(816, 372), (944, 347), (944, 351), (818, 377)], YS + 1.2, 'pul', .8)
    blk(p, [(880, 445), (930, 388), (936, 384), (931, 400), (922, 412), (899, 440)], 8, 'brd', 1.4)
    blk(p, rnd([(727.6, 520), (754, 517), (802, 508), (814, 504), (833, 488), (836, 496), (812, 519.6), (742, 541), (733, 538), (729, 530)], {0: 3, 6: 4, 7: 5, 8: 3}, 4), 14, 'gms', 5.)
    YA = 17.; o = pill(at(rnd([(829, 378), (948, 351), (949, 365), (833.4, 485), (830, 482), (830, 465), (821, 450), (821, 390)], 1.2, 3), YA), YA, .8, 'brz', 4); W = [rnd([(848.6, 383.6), (924, 367.6), (928, 371), (927, 378), (886, 423.6), (880, 422)], {0: 2, 1: 3, 4: 4, 5: 4}, 4), rnd([(843, 396), (879, 431), (846, 467.4), (839.6, 465.6), (839.6, 402)], {0: 2, 1: 2, 2: 4, 3: 4}, 4)]; o = cut(o, *[c for w in W for c in slot(w, YS - 2, YA, 'brg')]); p.append(rl(o))
    for w in W: sw(p, w + w[:1], YA, 1.1, .16, m='brg', twin=False, und=.4)
    for u, v in ((839, 387.6), (936, 366)): kn(p, u, v, YA - .6, [(0, 4.6), (.9, 4.6), (1.1, 4.2), (1.1, 3.4), (.4, 3.2)], 'blk', 28); kn(p, u, v, YA - .4, [(0, 2.8), (.8, 2.8), (1., 2.4), (1., 0)], 'gme', 20); kn(p, u, v, YA + .3, [(0, 1.3), (.5, 1.3)], 'kkk', 6)
    for i, t in enumerate(('SHOULDER FIRED', 'CLEAR BACKBLAST', 'ARM BEFORE LAUNCH', 'MODEL-IV')): a = 383.4 + i * 7; ftx(p, t, (871, a + 1.6), (903 if i < 3 else 890, a - 5.2 + (2.6 if i == 3 else 0)), YS, 3.4, 'crm', .02)
    for v, u in ((409, 848), (415, 852), (420, 856), (433, 864), (439, 863)): sw(p, [(841, v + 1), (u, v - 1.6)], YS, 1., .25, m='pul', twin=False, und=.3)
    ftx(p, 'VOIDHAWK', (841, 429), (858, 425), YS, 3., 'crm', .02)
    blk(p, [(796, 388), (810, 372), (810, 462), (796, 462)], 11, 'brd', 1.6); blk(p, rnd([(770, 470), (778, 464), (795, 463), (797, 510), (775, 517)], {0: 5, 1: 5}, 5), 10.5, 'brz', 4.); blk(p, rnd([(766, 462), (772, 457), (796, 455), (797, 470), (780, 470), (770, 470)], {0: 3, 1: 4}, 4), 9, 'pux', 2.); side(p, [(795, 463), (805, 461), (811, 473), (800, 477)], YS - 2, YS + 1.6, 'pul', .5)
    return J('Stock', p)

def build_fore():                                                                                                   # swivel barrel and braided folding grip
    p = []; zc = -121.; x0 = -200.; c = (0, zc); o = lathe([], x0, [(0, 0), (0, 15.4), (1.2, 16.8), (30, 16.8), (31, 16), (40, 15.4), (46, 13.4), (46, 0)], 'gmt', 72, c)
    A = np.array([q2(441, 517, 0)[0], 0, q2(441, 517, 0)[1]]); B = np.array([q2(324, 706, 0)[0], 0, q2(324, 706, 0)[1]]); d = (B - A) / np.linalg.norm(B - A); n = np.array([d[2], 0, -d[0]]); L = float(np.linalg.norm(B - A))
    a, b = A - d * 34, A + d * 6; o = cut(o, HL([[(*(q + n * e + np.array([0, y, 0])),) for e in (-13, 13)] + [(*(q2_ + n * e + np.array([0, y, 0])),) for q2_, e in ((b, 13), (b, -13))] for y in (-8, 8) for q in (a,)], 'kkk')) if 0 else o; p.append(rl(o)); lathe(p, x0 + .5, [(0, 4), (0, 11.4), (.8, 12.2), (3, 12.2), (3, 4), (0, 4)], 'blf', 40, c); lathe(p, x0 - 45, [(0, 9), (0, 12), (4, 12), (4.6, 10.6), (6, 10.6), (6.6, 12), (13, 12), (14, 11), (14, 0), (0, 9)], 'gmt', 56, c); lathe(p, x0 - 29.6, [(0, 14), (0, 17.1), (1, 17.1), (1, 14), (0, 14)], 'blf', 72, c)
    lathe(p, x0 - 2.4, [(0, 14), (0, 17.3), (3, 17.3), (3, 14), (0, 14)], 'blk', 72, c); kn(p, 475.6, 500, 15.6, [(0, 6.6), (1.8, 6.6), (2.4, 6), (2.4, 4.6), (1.2, 4.4), (1.2, 0)], 'gmt', 36); kn(p, 475.6, 500, 16.6, [(0, 3.4), (1.6, 3.4), (2., 3), (2., 0)], 'gme', 6)
    st = lambda t0, LL, m, k=56: p.append(rl(axl(tuple(A + d * t0), tuple(d), LL, M[m], k)))
    st(-22, [(0, 0), (0, 7.6), (24, 7.6), (24, 0)], 'blf', 36); st(0, [(0, 6), (0, 10.4), (6, 12.6), (7, 15.4), (15, 15.8), (15.6, 15.2), (15.6, 6)], 'gmt'); st(15.4, [(0, 6), (0, 14.2), (2, 14.2), (2, 6)], 'brg'); t1 = L - 21.6
    braid(p, A + d * 17, A + d * t1, 12.7, 9, 'lea', 'lek'); st(t1 - .4, [(0, 6), (0, 14.4), (.6, 15), (5, 15), (5.6, 14.4), (5.6, 6)], 'brg'); st(t1 + 5, [(0, 6), (0, 13), (1.6, 13), (1.6, 6)], 'kkk'); st(t1 + 6.4, [(0, 6), (0, 14), (.4, 14.4), (2, 14.4), (2.4, 14), (2.4, 6)], 'gme'); st(t1 + 8.6, [(0, 6), (0, 14.2), (.6, 14.8), (11, 14.8), (13, 13), (13, 0)], 'pux')
    return J('Fore', p)

def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('toq_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('zgr', '#69754f', '#596543', {'metal': 0.62, 'rough': 0.3, 'wear': '#c4bcae', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgd', '#454f33', '#38412a', {'metal': 0.6, 'rough': 0.32, 'wear': '#968a78', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zgx', '#46513a', '#3b4530', {'metal': 0.5, 'rough': 0.4, 'edge': 0, 'scratch': 0.2, 'dirt': 0.4}), ('zrs', '#5c4c40', '#4d3f35', {'metal': 0.8, 'rough': 0.32, 'wear': '#b8aca0', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zrb', '#4c3328', '#3e2a20', {'metal': 0.66, 'rough': 0.38, 'wear': '#96806e', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zdk', '#312b27', '#26211e', {'metal': 0.72, 'rough': 0.36, 'wear': '#7c7066', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.4}), ('zbs', '#85827f', '#74716e', {'metal': 0.9, 'rough': 0.28, 'wear': '#cccac6', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zbn', '#5f5d5f', '#504e50', {'metal': 0.85, 'rough': 0.3, 'wear': '#b4aca4', 'edge': 1.2, 'scratch': 0.6, 'dirt': 0.5}), ('zcl', '#35373c', '#2b2d31', {'metal': 0.7, 'rough': 0.34, 'wear': '#7c7e84', 'edge': 0.9, 'scratch': 0.5, 'dirt': 0.4}), ('zwt', '#9a9691', '#85817c', {'metal': 0.85, 'rough': 0.34, 'wear': '#e0deda', 'edge': 0.3, 'scratch': 0.2, 'dirt': 0.3}), ('zor', '#a86c2c', '#925c24', {'metal': 0.4, 'rough': 0.42, 'wear': '#d8a468', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.6}), ('zln', '#e2dac0', '#cfc7ac', {'metal': 0.1, 'rough': 0.5, 'edge': 0.3, 'scratch': 0.5, 'dirt': 0.4}), ('zrp', '#3b3627', '#302c1f', {'metal': 0, 'rough': 0.82, 'wear': '#7c745e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.5}), ('zr2', '#2b271b', '#221f15', {'metal': 0, 'rough': 0.85, 'wear': '#6a624e', 'edge': 0, 'scratch': 0.1, 'dirt': 0.6}), ('zlc', '#70503a', '#5e4330', {'metal': 0.1, 'rough': 0.42, 'wear': '#bc8a62', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('zle', '#604632', '#503a29', {'metal': 0.1, 'rough': 0.42, 'wear': '#aa7450', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.5}), ('zco', '#8a5638', '#74482e', {'metal': 0.85, 'rough': 0.3, 'wear': '#c89470', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.4}), ('zwo', '#6d543b', '#594431', {'metal': 0, 'rough': 0.44, 'wear': '#c09468', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zw2', '#4e3422', '#3f2a1b', {'metal': 0, 'rough': 0.46, 'wear': '#84603f', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('zwg', '#574230', '#473626', {'metal': 0, 'rough': 0.4, 'wear': '#b88c5c', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('zsv', '#a3a29b', '#918f88', {'metal': 0.9, 'rough': 0.28, 'wear': '#c8c7c0', 'edge': 0.2, 'scratch': 0.4, 'dirt': 0.4}), ('zbt', '#97895a', '#84774c', {'metal': 0.92, 'rough': 0.24, 'wear': '#ecdc98', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbx', '#7c6248', '#6a533c', {'metal': 0.8, 'rough': 0.34, 'wear': '#c0a88a', 'edge': 0.8, 'scratch': 0.6, 'dirt': 0.4}), ('zbr', '#9a8454', '#847046', {'metal': 0.92, 'rough': 0.26, 'wear': '#e6d298', 'edge': 0.6, 'scratch': 0.3, 'dirt': 0.5}), ('zch', '#8c7f6c', '#786d5c', {'metal': 0.95, 'rough': 0.22, 'wear': '#d8cbb4', 'edge': 0, 'scratch': 0.2, 'dirt': 0.3}), ('ztg', '#a4a4a2', '#929290', {'metal': 0.95, 'rough': 0.22, 'wear': '#e4e4e0', 'edge': 0.7, 'scratch': 0.7, 'dirt': 0.3}), ('zt2', '#4e4a42', '#423e37', {'metal': 0.8, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.2, 'dirt': 0.3}), ('zpp', '#6c6b6c', '#5c5b5c', {'metal': 0.92, 'rough': 0.26, 'wear': '#cfd0d2', 'edge': 0.6, 'scratch': 0.6, 'dirt': 0.4}), ('zp2', '#5f5450', '#504642', {'metal': 0.88, 'rough': 0.3, 'wear': '#bcb2ac', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('zc1', '#b0282e', '#982228', {'metal': 0.45, 'rough': 0.26, 'wear': '#d8a8a4', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.2}), ('zc5', '#74242a', '#621e24', {'metal': 0.7, 'rough': 0.28, 'wear': '#a4525a', 'edge': 0.4, 'scratch': 0.4, 'dirt': 0.3}), ('zc2', '#3c7a3a', '#326830', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.2}), ('zc3', '#28327c', '#222a6a', {'metal': 0.4, 'rough': 0.28, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.1}), ('zc4', '#dfd2ac', '#ccc09a', {'metal': 0.3, 'rough': 0.32, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('zc6', '#b8a476', '#a49066', {'metal': 0.35, 'rough': 0.34, 'edge': 0.2, 'scratch': 0.3, 'dirt': 0.3}), ('amk', '#0c0b0b', '#080808', {'metal': 0.3, 'rough': 0.5, 'wear': '#2a2a2a', 'edge': 0.2, 'scratch': 0.05}), ('ams', '#9c968c', '#888278', {'metal': 0.92, 'rough': 0.26, 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.3}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102700 + i, **k)
    paints(); energy('tel', '#50ff90', 1.)
    energy('vio', '#6a1cf0', 1.); energy('cel', '#b070ff', 1.2)
    energy('cyn', '#c070ff', 1.0); M['lens'] = simple('toq_frs_gls', '#200a58', rough=.05); M['gtb'] = simple('toq_frs_gtb', '#5a18c0', rough=.05); M['pane'] = simple('toq_frs_pane', '#1c0650', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLB_, GTB, GDR, GLW, GPN, GDR, PNL, FRO)]
    energy('cya', '#7430ff', 1.); energy('org', '#d49cff', 1.)
    for i, (n, a, b, k) in enumerate([('gmt', '#747066', '#68645a', {'dirt': 0.04, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.06, 'wear': '#d0ccc0', 'metal': 0.96, 'rough': 0.26}), ('gme', '#a8a498', '#989488', {'dirt': 0.03, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.12, 'wear': '#e0dcd0', 'metal': 0.96, 'rough': 0.24}), ('gms', '#77756f', '#6a6862', {'dirt': 0.05, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.05, 'wear': '#b4b0a4', 'metal': 0.94, 'rough': 0.3}), ('stg', '#807f76', '#74736a', {'dirt': 0.03, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.04, 'wear': '#d8d6cc', 'metal': 0.96, 'rough': 0.27}), ('sil', '#a4a49e', '#969690', {'dirt': 0.04, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.12, 'wear': '#e0e0d8', 'metal': 0.96, 'rough': 0.28}), ('gry', '#8e8c88', '#807e7a', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.2, 'rough': 0.6}), ('brz', '#7e7769', '#726b5d', {'dirt': 0.03, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.32, 'scratch': 0.03, 'wear': '#cfc6ae', 'metal': 0.95, 'rough': 0.26}), ('brd', '#4c463a', '#413c31', {'dirt': 0.06, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.12, 'wear': '#948a74', 'metal': 0.9, 'rough': 0.34}), ('brg', '#a08a5e', '#907a50', {'dirt': 0.06, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.35, 'scratch': 0.12, 'wear': '#e0cc98', 'metal': 0.95, 'rough': 0.3}), ('blf', '#2b2a2a', '#232222', {'dirt': 0.04, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.12, 'wear': '#77736a', 'metal': 0.88, 'rough': 0.32}), ('blk', '#1a1a1c', '#141416', {'dirt': 0.03, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.2, 'scratch': 0.12, 'wear': '#5c5a58', 'metal': 0.7, 'rough': 0.4}), ('kkk', '#0a0909', '#070606', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.0, 'rough': 0.7}), ('gmk', '#24221e', '#1c1a17', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.0, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.7, 'rough': 0.45}), ('nvy', '#221f55', '#1b1846', {'dirt': 0.02, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.14, 'scratch': 0.03, 'wear': '#9a90e0', 'metal': 0.93, 'rough': 0.2}), ('nvd', '#1c1c3a', '#161630', {'dirt': 0.02, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.15, 'scratch': 0.12, 'wear': '#6a68a8', 'metal': 0.88, 'rough': 0.28}), ('nvk', '#0c0b18', '#080812', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.2, 'rough': 0.5}), ('puv', '#40296a', '#36225a', {'dirt': 0.02, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.12, 'scratch': 0.03, 'wear': '#a89ce0', 'metal': 0.93, 'rough': 0.22}), ('pur', '#43275c', '#392050', {'dirt': 0.03, 'grain': 0.01, 'patch': 0, 'pits': 0.04, 'edge': 0.22, 'scratch': 0.04, 'wear': '#9c7cc4', 'metal': 0.72, 'rough': 0.32}), ('pux', '#4c2a86', '#412374', {'dirt': 0.02, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.2, 'scratch': 0.03, 'wear': '#a88cf0', 'metal': 0.88, 'rough': 0.24}), ('pul', '#674a7e', '#5a4070', {'dirt': 0.03, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.22, 'scratch': 0.04, 'wear': '#bca0d4', 'metal': 0.75, 'rough': 0.32}), ('plv', '#645c84', '#585076', {'dirt': 0.04, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.25, 'scratch': 0.05, 'wear': '#c4bce0', 'metal': 0.8, 'rough': 0.32}), ('pud', '#2a1848', '#22123c', {'dirt': 0.02, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.12, 'scratch': 0.12, 'wear': '#6c5098', 'metal': 0.75, 'rough': 0.34}), ('puk', '#120a20', '#0d0718', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.1, 'rough': 0.6}), ('brs', '#8a7c5c', '#7c6f50', {'dirt': 0.06, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.35, 'scratch': 0.12, 'wear': '#d4c294', 'metal': 0.95, 'rough': 0.3}), ('gmb', '#4a5260', '#3e4654', {'dirt': 0.04, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.12, 'wear': '#a4acba', 'metal': 0.93, 'rough': 0.28}), ('puw', '#26164e', '#1e1040', {'dirt': 0.02, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.1, 'scratch': 0.12, 'wear': '#6850a4', 'metal': 0.6, 'rough': 0.34}), ('puq', '#4a2a80', '#402272', {'dirt': 0.02, 'grain': 0.01, 'patch': 0, 'pits': 0.04, 'edge': 0.12, 'scratch': 0.12, 'wear': '#9a7cd0', 'metal': 0.7, 'rough': 0.32}), ('gls', '#5a34a4', '#4e2c94', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.1, 'rough': 0.06}), ('lea', '#2e1f66', '#271a58', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.1, 'rough': 0.46}), ('lek', '#0c0820', '#090618', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.0, 'rough': 0.7}), ('cbl', '#5c5a50', '#504e46', {'dirt': 0.06, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.1, 'scratch': 0.12, 'wear': '#98948a', 'metal': 0.6, 'rough': 0.5}), ('yel', '#f0c838', '#e0b828', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.1, 'rough': 0.4}), ('wht', '#e8e4da', '#dcd8ce', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.1, 'rough': 0.42}), ('gld', '#c4a25c', '#b4924e', {'dirt': 0.06, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.05, 'wear': '#f0d898', 'metal': 0.97, 'rough': 0.24}), ('gdl', '#ead29a', '#dac088', {'dirt': 0.03, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.25, 'scratch': 0.12, 'wear': '#fbe6b4', 'metal': 0.96, 'rough': 0.22}), ('gdd', '#6a4a1c', '#583c14', {'dirt': 0.06, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.2, 'scratch': 0.12, 'wear': '#a88040', 'metal': 0.92, 'rough': 0.32}), ('crm', '#e2caa8', '#d6be98', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.0, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.5, 'rough': 0.36}), ('am0', '#1a0a44', '#14083a', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.0, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.6, 'rough': 0.12}), ('am1', '#36149a', '#2e1086', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.0, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.6, 'rough': 0.12}), ('am2', '#5a28cc', '#4c20b8', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.0, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.6, 'rough': 0.12}), ('am3', '#8a66c8', '#7a58b8', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.0, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.7, 'rough': 0.14}), ('gmd', '#343634', '#2d2f2d', {'dirt': 0.08, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.4, 'scratch': 0.12, 'wear': '#7c8084', 'metal': 0.75, 'rough': 0.38}), ('drk', '#1e2022', '#191b1d', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.35, 'scratch': 0.12, 'wear': '#64686c', 'metal': 0.7, 'rough': 0.4}), ('stl', '#9a9892', '#8e8c86', {'dirt': 0.1, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.4, 'scratch': 0.12, 'wear': '#dcd8d0', 'metal': 0.96, 'rough': 0.26}), ('cop', '#a07058', '#94644c', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.5, 'scratch': 0.14, 'wear': '#eab490', 'metal': 0.95, 'rough': 0.3}), ('cpl', '#b87850', '#a86a44', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.12, 'wear': '#ffc890', 'metal': 0.9, 'rough': 0.28}), ('amb', '#b8601c', '#a45014', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.5, 'rough': 0.4}), ('cpd', '#4a2412', '#3c1c0e', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.85, 'rough': 0.4}), ('cow', '#94603f', '#845436', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.95, 'rough': 0.28}), ('crt', '#5e584d', '#524d43', {'dirt': 0.05, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.15, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.4, 'rough': 0.44}), ('sl1', '#80551f', '#6c4617', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.6, 'rough': 0.3}), ('sl2', '#33230f', '#2a1c0c', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.6, 'rough': 0.34}), ('cbr', '#6a4a3a', '#5c3e30', {'dirt': 0.15, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.3, 'scratch': 0.12, 'wear': '#e0b898', 'metal': 0.95, 'rough': 0.32}), ('rib', '#6a5c50', '#5c5046', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.5, 'scratch': 0.12, 'wear': '#a89c90', 'metal': 0.88, 'rough': 0.34}), ('cgl', '#5c4c42', '#4c3e36', {'dirt': 0.15, 'grain': 0.004, 'patch': 0.2, 'pits': 0.04, 'edge': 0.5, 'scratch': 0.12, 'wear': '#f0d8c0', 'metal': 0.8, 'rough': 0.2}), ('cga', '#c08850', '#b07a44', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.7, 'rough': 0.3}), ('crp', '#4a4c4e', '#424446', {'dirt': 0.03, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.12, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.35, 'rough': 0.42}), ('crb', '#34363a', '#242628', {'dirt': 0.03, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.15, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.45, 'rough': 0.38}), ('brk', '#1c1a18', '#161412', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.35, 'scratch': 0.12, 'wear': '#6c645c', 'metal': 0.4, 'rough': 0.5}), ('mrk', '#6c7478', '#62696c', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.6, 'rough': 0.5}), ('whm', '#a8a49c', '#9e9990', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.2, 'rough': 0.5}), ('gun', '#3c3f40', '#35383a', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.72, 'rough': 0.4}), ('lst', '#a0a4a6', '#969a9c', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.9, 'rough': 0.34}), ('chd', '#8e929c', '#848892', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.9, 'rough': 0.3}), ('gdk', '#4a4438', '#423c32', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.9, 'rough': 0.36}), ('slv', '#b4b4b0', '#a8a8a4', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.96, 'rough': 0.22}), ('bur', '#0c0a0c', '#0a080a', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.3, 'rough': 0.6}), ('edg', '#9a9a9e', '#96969a', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0.9, 'rough': 0.34}), ('hal', '#22384c', '#1e3448', {'dirt': 0.0, 'grain': 0.004, 'patch': 0, 'pits': 0, 'edge': 0, 'scratch': 0.0, 'wear': '#c8c4c4', 'metal': 0, 'rough': 0.4}), ('opt', '#26282a', '#222426', {'dirt': 0.12, 'grain': 0.004, 'patch': 0, 'pits': 0.04, 'edge': 0.8, 'scratch': 0.12, 'wear': '#c8c4c4', 'metal': 0.5, 'rough': 0.44})]): M[n] = W_(n + '2', a, b, 240000 + i, **k)
    [brush_(M[k], .9, 1.08) for k in ('stl', 'sil')]; brush_(M['cop'], .96, 1.04); twill('crb', 1.9, .62, 1.5); twill('crt', 1.25, .74, 1.26); [brush_(M[q], .86, 1.12) for q in ('brz', 'gmt', 'stg', 'nvy')]; ameth('am0', [(.2, '#0c0424'), (.45, '#1e0c58'), (.7, '#3c1c90')]); ameth('am1', [(.2, '#160838'), (.45, '#381888'), (.72, '#6a3cc8')]); ameth('am2', [(.2, '#220e58'), (.45, '#5428b4'), (.7, '#9464ec')])
    for n, f in (('Tube', build_tube), ('Shroud', build_shroud), ('Chamber', build_chamber), ('Rear', build_rear), ('Top', build_top), ('Case', build_case), ('Optic', build_optic), ('Frame', build_frame), ('Trigger', build_trigger), ('Stock', build_stock), ('Fore', build_fore)):
        if os.environ.get("ONLY") and n not in os.environ["ONLY"].split(","): continue
        O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('Glow2', GLB_), ('Glow3', GDR), ('OpticGlass', GPN), ('GlassTubes', GTB)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('z', 0)), 1)); tri_report(O)
    return finish(O, 'THE ONE THAT KNOCKS', {}, {k_: v_ for k_, v_ in {'Trigger': at3(*(lambda q: (q[0], 0, q[1]))(q2(694, 415, 4)))}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
