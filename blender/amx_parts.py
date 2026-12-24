# ASMODEUS pressure-canister sniper (game id asm, build id amx). Traced through its solved photo camera, on Rare Grade/Asmodeus.jpg. Maker words and marks are our own.
# Moving: Bolt, Mag, Trigger. Glow: GlowCyan (green reticle ring and LED), GlowAlt (aim dot); glass: OpticGlass.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'amx_vp.py'\""))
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

SZ = 65.0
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
SZ = 65.0
SZ = 65.0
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
def paints():
    marble('amt', [(.30, '#3c605c'), (.45, '#527c76'), (.60, '#5f8b84'), (.72, '#456a66'), (.82, '#76a099')], (26, 26, 26), 1.2, 2.5, 7); marble('amr', [(.30, '#5a2219'), (.46, '#8c3c2b'), (.58, '#9c4632'), (.70, '#6c2c20'), (.80, '#b0634c')], (40, 40, 40), 1.0, 2.5, 7); marble('amg', [(.30, '#4c444a'), (.48, '#70666d'), (.62, '#7f757c'), (.78, '#a0989e')], (45, 45, 45), 1.1, 2.5, 7)
    marble('amn', [(.30, '#544c4a'), (.48, '#756c68'), (.62, '#887e7e'), (.78, '#a89ea2')], (22, 22, 22), 1.3, 2.5, 7)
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
def build_hood():                                                                           # flash hood: arched shell, open underneath, long bright lip, flared skirt
    A, B, K, G = M['amt'], M['ams'], M['amk'], M['amg']; p = []
    ST = [(2, 21, -27, 23.4), (-14, 23.6, -27, 24.6), (-60, 24.6, -27, 25), (-110, 26.4, -28, 25.8), (-160, 27.6, -28, 26.4), (-170, 27.4, -28, 26.4), (-181, 22.5, -26, 23)]
    P = [(299.4, 305.6), (300.6, 300), (305, 297.4), (315, 296.4), (474, 293.6), (478, 297), (479, 303), (476, 307), (470, 309), (465, 315), (462.4, 325), (463, 338), (460, 345), (441, 346), (432, 340), (404, 323), (384, 316.6), (358, 314.6), (330, 315.6), (314, 314.6), (305, 312)]
    o = eloft(ST, A, 0, 56, .62); o = cut(o, prof_(sm(P), -60, 60, A), op='INTERSECT'); o = cut(o, eloft([(9, 17.4, -60, 19.6), (-20, 20, -60, 21.0), (-110, 22.6, -60, 22.0), (-158, 23.4, -60, 22.4), (-164, 15, -60, 15)], K, 0, 24, .62)); o = bevel(tidy(o), .7, 1, 30); p.append(o); T = tree(o)
    # polished front lip: a tight second skin over the first 45 mm, torn edge painted with strokes
    q = eloft([(2.4, 21.3, -27, 23.7), (-14, 23.9, -27, 24.9), (-46, 24.7, -27, 25.3), (-80, 25.7, -27.6, 25.7)], B, 0, 56, .62); q = cut(q, prof_(sm([(299, 303), (300.6, 299.2), (305, 297), (315, 296), (366, 295.4), (352, 297.6), (358, 300), (343, 302), (350, 305), (336, 307.6), (346, 311), (338, 315), (330, 315.3), (314, 313.8), (305.6, 310.4)]), -60, 60, B), op='INTERSECT'); q = cut(q, eloft([(9, 18.6, -60, 20.8), (-20, 21.2, -60, 22.2), (-60, 22.4, -60, 22.8), (-90, 23, -60, 23)], K, 0, 56, .62)); p.append(tidy(q))
    for L, w in (([(92, 392), (104, 396), (118, 406), (136, 412)], 2.2), ([(100, 388), (122, 392), (140, 399), (158, 410)], 2.6), ([(110, 384), (134, 386), (152, 392), (168, 400)], 1.8), ([(150, 382), (180, 380), (206, 384), (226, 393)], 1.7), ([(140, 382), (150, 390), (166, 399), (186, 406), (206, 414)], 1.5), ([(228, 380), (233, 384), (234, 396)], 2.2), ([(276, 383), (262, 387), (252, 398), (246, 410), (243, 424)], 1.8), ([(226, 404), (232, 414), (243, 426)], 2.2), ([(236, 376), (241, 379), (245, 376)], 2.4), ([(186, 374), (210, 376), (230, 381)], 1.8), ([(180, 410), (192, 418), (206, 424)], 1.0)): swoosh(p, T, L, w)
    gl_(p, T, [(268, 402), (272, 394), (283, 390)], .5); return JS('Hood', 0, -2.4, [q for q in p if q])
def build_underrail():                                                                       # guide tray hung on a bronze post under the hood
    R_, K, D = M['amr'], M['amk'], M['amd']; p = []
    o = sb_([(345, 339), (430, 338), (442, 338), (430, 345), (375, 347.4), (370, 346), (347, 346)], 7.4, D, .7); p.append(o); T = tree(o); p.append(sb_([(349, 335.6), (430, 334.8), (432, 339.4), (349, 340)], 6.6, D, .4)); p.append(sb_([(352, 334.6), (428, 334), (428, 336), (352, 336.4)], 4.6, K, .1))
    p.append(pb([(121, 415), (140, 415), (139, 449), (92, 456), (87, 449), (106, 446), (117, 440), (122, 430)], 7.6, K, .8, None, 1, 24, 0) if 0 else cut(pb([(120, 415), (140, 415), (139, 449), (92, 456), (87, 449), (106, 446), (117, 440), (122, 430)], 8.4, K, .8), pb([(80, 400), (134, 400), (134, 440), (118, 447.4), (80, 452)], 6.2, K, 0))); p.append(sb_([(367, 312), (393, 312), (389, 328), (386, 337), (383, 347), (373, 347), (371, 330)], 5.6, R_, 1.1)); T = tree(p[-1]); gl_(p, T, [(142, 420), (147, 432), (141, 448)], .5, M['aml'], 3); p.append(lx(0, zs_(380, 306), [(-60, 0), (-60, 4), (-150, 4), (-150, 0)], D, 16)); p.append(sb_([(366, 303), (394, 303), (394, 314), (366, 314)], 5, D, .5)); p.append(sb_([(430, 330), (455, 325), (456, 342), (434, 344)], 23.5, K, 1)); return JS('Underrail', 0, -2.6, [q for q in p if q])
def build_collar():                                                                          # knurled muzzle nut: eight sided, diagonal and level ribs
    D, K, R_ = M['amb'], M['amk'], M['amr']; p = []; O8 = lambda w, a, b, c: [(w * c, a), (w, a + (b - a) * .24), (w, b - (b - a) * .24), (w * c, b)]
    o = ploft([(-176, O8(15, -14, 15, .5)), (-184, O8(17.5, -16, 18, .5)), (-190, O8(21.6, -17.6, 20.4, .55)), (-214, O8(21.6, -17.6, 20.4, .55)), (-220, O8(18, -14, 16, .5))], D, 0); o = bevel(tidy(o), 1.0, 1, 24); p.append(o); T = tree(o); p.append(lx(0, 0, [(-150, 11.4), (-150, 15), (-163, 16.2), (-178, 16.2), (-178, 0), (-150, 0)], R_, 40))
    for i in range(12): u = 281 + i * 4.2; ln(p, T, [(u + 5, 377 - i * .3), (u - 3 + min(i, 5) * 1.0, 389), (min(u + 2 + i, 332), 404 - i * .9 if i < 6 else 396)][:2 if i > 8 else 3], M['aml'], .45, .3)
    for i in range(5): ln(p, T, [(276, 398 + i * 3.4), (302 + i * 1.4, 396.6 + i * 3.4)], M['aml'], .45, .3)
    for i in range(6): ln(p, T, [(327, 384 + i * 4), (337, 383.4 + i * 4)], M['aml'], .45, .3)
    for j in range(3): [ln(p, T, [(277 + i * 4.4, 415 + j * 3 - i * .35), (279 + i * 4.4, 415 + j * 3 - i * .35)], M['aml'], .7, .3) for i in range(12)]
    gl_(p, T, [(296, 390), (311, 411), (326, 388)], .6); [p.append(dsc(312, 401.6, 20.6, r, h, s, m, 24)) for r, h, m in ((4.0, 1.4, K), (3.2, 1.7, M['amg']), (1.6, 2.0, K)) for s in (1, -1)]; return JS('Collar', 0, -2.0, [q for q in p if q])
def build_barrel():                                                                          # barrel with a machined top channel, six clip tabs and red floor windows
    A, K, R_, G = M['amt'], M['amk'], M['amr'], M['amg']; p = []
    o = lx(0, 0, [(-160, 0), (-160, 11.2), (-420, 11.2), (-420, 0)], A, 48); o = cut(o, prof_([(-214, 7.6), (-421, 7.6), (-421, 20), (-214, 20)], -5.2, 5.2, K)); o = cut(o, lx(0, 0, [(-140, 0), (-140, 6.4), (-200, 6.4), (-200, 0)], K, 32)); p.append(tidy(o)); T = tree(p[0]); p.append(prof_([(-216, 7.0), (-416, 7.0), (-416, 9.8), (-216, 9.8)], -5.1, 5.1, K))
    for i in range(6):
        c = -233.6 - 32.4 * i; q = bevel(ploft([(c + 7.6, [(8.8, 7), (8.8, 12), (7.4, 16.6), (0, 16.8)]), (c - 7.6, [(8.8, 7), (8.8, 12), (7.4, 16.6), (0, 16.8)])], A, 0), .7, 1, 24); p.append(q); p.append(bevel(ploft([(c + 9.4, [(6.6, 6), (6.6, 14.6), (0, 14.8)]), (c + 6, [(6.6, 6), (6.6, 14.6), (0, 14.8)])], K, 0), .3, 1, 24)); p.append(bevel(prof_([(c + 5, 16.4), (c - 5, 16.4), (c - 5, 17.2), (c + 5, 17.2)], -4, 4, G), .3, 1, 24))
        if i < 5: p.append(bevel(prof_([(c - 10, 9), (c - 24, 9), (c - 24, 11), (c - 10, 11)], -4.6, 4.6, R_), .3, 1, 24))
    for a in ([(343, 402), (352, 396), (366, 386)], [(394, 402), (408, 392), (414, 382)], [(424, 400), (436, 390), (448, 380)], [(462, 394), (474, 386)]): swoosh(p, T, a, 1.3)
    for k in range(4):                                                                        # tide of burnt metal towards the receiver
        ln(p, T, [(500 + k * 14, 388 - k * 1.2), (560, 379 + k * 1.4 - 2)], G, 1.6, .06)
    return JS('Barrel', 0, -1.2, [q for q in p if q])
def build_frontguard():                                                                      # teal cheek shells over a red gas tube, ridge with post sight, nose rings, bellows
    A, R_, K, D, L, G = M['amt'], M['amr'], M['amk'], M['amd'], M['aml'], M['amg']; p = []
    p.append(lx(0, -13.6, [(-412, 0), (-412, 14.6), (-415, 17.6), (-478, 17.6), (-479, 18.8), (-482, 18.8), (-483, 17.6), (-486, 17.6), (-487, 18.8), (-490, 18.8), (-491, 17.4), (-496, 17.4), (-497, 18.6), (-500, 18.6), (-501, 17.2), (-600, 17.0), (-600, 0)], R_, 48)); TT = tree(p[0])
    p.append(lx(0, 0, [(-409, 0), (-409, 14.4), (-411, 17.4), (-414, 17.4), (-415, 16), (-416.4, 16), (-417.4, 18.2), (-421, 18.2), (-422, 16), (-430, 16), (-430, 0)], R_, 48))
    S_ = lambda k=1.0, z=0: [(12, -9.6), (22 * k, -8.6), (23.6 * k, -5), (23.6 * k, 10), (19 * k, 18.6 + z), (9, 21 + z), (0, 21 + z)]
    o = bevel(ploft([(-421, S_(.97)), (-424, S_()), (-513, S_()), (-520, S_(.98))], A, 0), .9, 1, 24); p.append(o); T = tree(o); p.append(bevel(ploft([(-418, [(20, -9), (22, 10), (17, 19), (0, 20.4)]), (-423, [(20, -9), (22, 10), (17, 19), (0, 20.4)])], M['amc'], 0), .5, 1, 24))
    p.append(bevel(ploft([(-414, [(7, 17), (7, 20.8), (4.4, 22.6), (0, 22.6)]), (-545, [(7, 17), (7, 21.2), (4.4, 23), (0, 23)])], R_, 0), .6, 1, 24)); p.append(sb_([(716, 285.4), (722, 285), (725, 291), (729, 295), (736, 297.6), (736, 301), (716, 301)], 2.8, R_, .6)); p += both(lambda s: bevel(prof_([(-424, 20), (-545, 20.6), (-545, 21.8), (-424, 21.6)], s * 7.4, s * 12.6, D), .3, 1, 24))
    for i in range(5): x = -521 - i * 5; p.append(bevel(ploft([(x, [(15, -8), (21, -6), (21, 10), (15.6, 18.6), (0, 20)]), (x - 3.6, [(15, -8), (21, -6), (21, 10), (15.6, 18.6), (0, 20)])], K if i % 2 else D, 0), .6, 1, 24))
    p.append(bevel(ploft([(-519, [(13, -10), (17.4, 8), (12, 17), (0, 18)]), (-640, [(13, -10), (17.4, 8), (12, 17), (0, 18)])], D, 0), .5, 1, 24))
    for a, w in (([(588, 356), (606, 361), (622, 369), (634, 380)], 2.0), ([(628, 352), (646, 361), (668, 372)], 1.9), ([(658, 347), (672, 354), (690, 372)], 1.6), ([(690, 342), (698, 346), (704, 350)], 1.6)): swoosh(p, T, a, w)
    for a in ([(677, 347), (680, 354)], [(670, 359), (678, 356.6)], [(682, 357), (690, 356)], [(680, 360), (681, 368)]): ln(p, T, a, K, 1.5, .1)
    p.append(rib_ and sb_([(783, 344), (790, 344), (790, 359), (783, 359)], 3.2, R_, .6)); p.append(sb_([(797, 344), (804, 344), (804, 359), (797, 359)], 3.2, R_, .6)); x0, z0 = -492.5, zs_(795, 363)
    C = [(x0 + a * 16.0 * 1.0 + 0, z0 + b * 5.4) for a, b in ((-.62, 1), (.62, 1), (.93, .5), (.93, -.5), (.62, -1), (-.62, -1), (-.93, -.5), (-.93, .5))]; p.append(one([(x, 0, z) for x, z in spl_(C + C[:2], 4)], 2.5, R_, 12))
    for u, v in ((620, 391), (724, 386)): gl_(p, TT, [(u, v), (u + 5, v + 3), (u + 9, v - 1)], .5, L, 3)
    for u in (735, 790, 846): gl_(p, TT, [(u * .9 - 20, 402 - u * .012), (u * .9 - 6, 404 - u * .012)], .4, L, 0)
    return J('Frontguard', [q for q in p if q])
WG = [(815, 305.6), (882, 306), (888, 303), (895, 294), (903, 285), (916, 283), (958, 281.4), (962, 279.6), (981, 279.6), (990, 286), (1003, 288), (1003, 326), (970, 326.6), (816, 327)]
WR = [(1000, 287.6), (1163, 285), (1163, 318), (1160, 320), (1149, 320), (1145.6, 316), (1145, 302), (1136.6, 302), (1136, 316), (1133, 319.6), (1123, 320), (1119.6, 316), (1119, 303), (1110, 303), (1110, 314), (1106, 320), (1097, 320), (1091.6, 314), (1091, 304), (1083, 304), (1082.6, 316), (1079, 320.4), (1069, 320.4), (1065.6, 316), (1065, 305), (1056.6, 305), (1056, 316), (1052, 320.6), (1042, 320.6), (1038, 316), (1037, 305.4), (1026, 306), (1014, 314), (1000, 326)]
def build_wings():                                                                           # big side plates: teal prow, bridge clip, grey comb plate with a teal swoosh
    A, G, K, W_, C = M['amt'], M['amg'], M['amk'], M['amw'], M['amc']; p = []; F = [(u, v + (3.0 if v < 300 else 0)) for u, v in sh_(WG, 3, .4)]; R1 = sh_(WR, 3, .5)
    for s in (1, -1):
        o = prof_(sm(F), s * 28.6, s * 38.6, A); o = cut(o, hull3([(x, s * y, z) for x in (-500, -720) for y, z in ((29, 43), (48, 43), (48, 17))], A)); o = cut(o, hull3([(x, s * y, z) for x in (-500, -720) for y, z in ((33.6, -14), (48, -14), (48, 2))], A)); p.append(bevel(tidy(o), 1.0, 1, 24))
        o = prof_(sm(R1), s * 27.6, s * 35.4, G); o = cut(o, hull3([(x, s * y, z) for x in (-690, -900) for y, z in ((29, 34), (44, 34), (44, 16))], G)); p.append(bevel(tidy(o), .9, 1, 24))
    T, TR = tree(p[0]), tree(p[1])
    TL = [(1003, 300), (1010, 299), (1020, 294.4), (1034, 292.6), (1080, 292), (1092, 296), (1101, 306), (1109, 316), (1106, 319.4), (1097, 319.4), (1092.2, 314), (1091.6, 303.4), (1082.4, 303.4), (1082, 316), (1079, 319.8), (1069, 319.8), (1066, 316), (1065.6, 304.4), (1056, 304.4), (1055.4, 316), (1052, 320), (1042, 320), (1038.6, 316), (1037.6, 304.8), (1026, 305.4), (1014, 313), (1003, 324)]; p += sp_(sh_(TL, 3, .5), 34.4, 36.1, A, .3)
    p += sp_(sh_([(815.6, 307), (827, 307), (829, 310), (829, 324), (827, 326), (815.6, 326)], 3, 1), 38, 39.4, A, .5)
    # bridge clip over the top
    p.append(bevel(ploft([(x, [(28, 20), (38.2, 20), (37.4, 27), (31, 35.4), (13, 37.8), (12.6, 35), (0, 35)]) for x in (-655.6, -677)], G, 0), .8, 1, 24)); p += both(lambda s: bevel(prof_([(-652, 36), (-672, 36), (-672, 38.2), (-652, 38.2)], s * 14, s * 26, K), .5, 1, 24))
    for a, w in (([(730, 380), (740, 364), (760, 357), (782, 353), (796, 338), (806, 326), (812, 314)], 1.7), ([(752, 376), (780, 371), (802, 362), (818, 346), (828, 331), (838, 314)], 2.0), ([(806, 371), (830, 355), (848, 336), (862, 322)], 2.0), ([(828, 368), (846, 354), (858, 342)], 1.7), ([(850, 366), (866, 356), (874, 348)], 1.5), ([(706, 360), (716, 360), (722, 368), (721, 379)], 1.0)): swoosh(p, T, a, w)
    emb(p, T, (878.6, 333), 23.5, W_, .42, .05); ln(p, T, [(705, 354.6), (780, 346.6), (786, 339), (796, 318)], C, .45)
    ln(p, TR, [(918, 336), (930, 325), (948, 320), (985, 318), (995, 324), (1002, 338)], C, .35)
    p += [txs('ASMDS', (1013, 318), (1047, 313.6), 35.4, s, W_, 7.6, 1) for s in (1, -1)] + [txs('PRESSURE WORKS', (949, 317), (982, 313.6), 35.4, s, W_, 2.9, 1) for s in (1, -1)]
    for u, v in ((984, 326), (1046, 334)): scs(p, u, v, 35.6, 1.3)
    return J('Wings', [q for q in p if q])
def build_deck():                                                                            # everything between the wings: valve body, pistons, red slabs, toothed rail, dark bed
    R_, K, D, L, G, S1 = M['amr'], M['amk'], M['amd'], M['aml'], M['amg'], M['ams']; p = []
    p.append(bevel(ploft([(x, [(16, -8), (28.6, -4), (28.6, 14), (24, 22), (0, 24)]) for x in (-600, -868)], D, 0), .8, 1, 24)); p.append(bevel(ploft([(-545, [(16, 6), (24, 14), (19, 25), (9, 29), (0, 29)]), (-552, [(16, 4), (27.6, 14), (22, 27), (9, 30.6), (0, 30.6)]), (-588, [(16, 4), (27.6, 14), (22, 27), (9, 30.6), (0, 30.6)]), (-612, [(16, 4), (27, 14), (19, 25), (8, 28), (0, 28)])], R_, 0), .9, 1, 24)); T = tree(p[-1])
    for i in range(6): x = -548 - i * 9; p.append(bevel(prof_([(x, 29), (x - 5.4, 29), (x - 5.4, 32), (x, 32)], -10.6, 10.6, D), .7, 1, 24))
    for s in (1, -1):
        p.append(lx(s * 27, 20, [(-546, 0), (-546, 3), (-541, 3), (-541, 5.6), (-549, 6.8), (-576, 6.8), (-577, 7.6), (-600, 7.6), (-612, 6.6), (-612, 0)], R_, 28)); p.append(lx(s * 27, 20, [(-540.4, 0), (-540.4, 3.6), (-542, 3.6), (-542, 0)], K, 16)); p.append(bevel(prof_([(-552, 14), (-577, 14), (-577, 24), (-552, 24)], s * 20, s * 27, R_), .8, 1, 24)); p.append(bevel(prof_([(-618, 24), (-690, 26), (-690, 31), (-618, 30)], s * 13, s * 17, R_), .8, 1, 24)); p.append(lx(s * 33, 14, [(-526, 0), (-526, 1.8), (-549, 1.8), (-549, 0)], S1, 12))
        p.append(bevel(prof_([(-686, 22), (-866, 22), (-866, 28.4), (-700, 29.4), (-686, 27)], s * 19, s * 28.4, D), .8, 1, 24)); p += [bevel(prof_([(x, 28), (x - 11, 28), (x - 11, 32), (x, 32)], s * 16, s * 21, K), .7, 1, 24) for x in (-811,)]
    p.append(bevel(ploft([(-612, [(8, 22), (8, 31), (6, 33), (0, 33)]), (-655, [(8, 22), (8, 34), (6, 36), (0, 36)])], R_, 0), .7, 1, 24)); p.append(bevel(ploft([(-677, [(10.4, 22), (10.4, 35), (8, 38), (0, 38)]), (-728, [(10.4, 22), (10.4, 36), (8, 39), (0, 39)]), (-737, [(10.4, 22), (10.4, 29), (8, 31), (0, 31)])], R_, 0), .8, 1, 24))
    p.append(bevel(ploft([(-739, [(12, 22), (12, 30), (9, 32), (0, 32)]), (-748, [(12, 22), (12, 34), (9, 36), (0, 36)]), (-878, [(12, 22), (12, 34), (9, 36), (0, 36)])], D, 0), .7, 1, 24))
    for i in range(15): x = -748 - i * 8.6; p.append(bevel(ploft([(x, [(11, 33), (12.4, 35.4), (10.4, 38.6), (0, 38.6)]), (x - 4.8, [(11, 33), (12.4, 35.4), (10.4, 38.6), (0, 38.6)])], D, 0), .5, 1, 24))
    return J('Deck', [q for q in p if q])
def build_handguard_():
    pass
def surf(p, hw, z0, z1, L, r, m, k=.72):                                                     # raised rib laid on a squared tube: L = [(x, angle deg)]
    zc, h = (z0 + z1) / 2, (z1 - z0) / 2; f = lambda t: math.copysign(abs(t) ** k, t); p.append(one([(x, hw * f(math.cos(math.radians(a))), zc + h * f(math.sin(math.radians(a)))) for x, a in L], r, m, 5))
def build_hand():                                                                            # herringbone fore grip tube with cream straps
    D, C, K, R_ = M['amb'], M['amc'], M['amk'], M['amr']; p = []; a, b = -45, -5
    p.append(eloft([(-590, 18, a + 8, b - 6), (-598, 25.4, a + 1, b), (-612, 26.4, a, b), (-790, 26.4, a, b), (-801, 24, a + 2, b - 2), (-806, 19, a + 6, b - 6)], D, .9, 20)); p.append(eloft([(-589, 17, a + 9, b - 7), (-593, 23, a + 3, b - 2), (-603, 26.8, a - .4, b)], R_, .5, 20))
    for x0, x1, q in ((-602, -610, 2.2), (-786, -795, 2.2)): p.append(eloft([(x0, 26.6 + q - .8, a - q + .8, b + 1), (x0 - 1.4, 26.6 + q, a - q, b + 1.6), (x1 + 1.4, 26.6 + q, a - q, b + 1.6), (x1, 26.6 + q - .8, a - q + .8, b + 1)], C, .4, 20))
    for s in (0, 1):
        g = (lambda t: t) if not s else (lambda t: 180 - t)
        for c in range(7):
            x0 = -613 - c * 24.6
            for i in range(7):
                t = (i / 7); up = c % 2; L = [(x0 - 24.6 * t0, g(-66 + (t + (t0 if up else 1 - t0) * .55) * 78)) for t0 in (0, .25, .5, .75, 1)]; L = [(x, max(-96, min(276, A_))) for x, A_ in L]; surf(p, 26.5, a, b, L, .62, M['amd'] if (i + c) % 2 else D)
    return J('Handguard', [q for q in p if q])
def build_canister():                                                                        # pressure bottle: red dome, wire knurl, straps, steel tail, valve, pipe and gauge
    R_, S1, C, K, D, W_, G, L = M['amr'], M['ams'], M['amc'], M['amk'], M['amb'], M['amw'], M['amg'], M['aml']; p = []; Z = -71.0
    X = lambda u: -(u - 300) - (3 if u > 1000 else 1.4)
    dome = [(X(851), 0), (X(851), 5), (X(853), 6.4), (X(853.6), 11), (X(856), 16), (X(860.6), 19.8), (X(867), 22), (X(879), 22.6), (X(880), 23.4), (X(883), 23.4), (X(884), 22.6), (X(916), 22.6), (X(917), 23.2), (X(919), 23.2), (X(920), 21.8), (X(984), 21.8), (X(985), 23), (X(988), 23), (X(989), 22.4), (X(1016), 22.4), (X(1016), 0)]; p.append(lx(0, Z, dome, R_, 56)); T = tree(p[0])
    p.append(lx(0, Z, [(X(1015), 0), (X(1015), 22.8), (X(1018), 23), (X(1027), 23), (X(1028), 22), (X(1030), 22), (X(1031), 22.4), (X(1068), 22.2), (X(1076), 20), (X(1082), 15), (X(1084), 10), (X(1084), 0)], S1, 56)); TS = tree(p[-1]); p.append(lx(0, Z, [(X(1083), 0), (X(1083), 7), (X(1086), 8.6), (X(1091), 8.6), (X(1094), 7), (X(1094), 0)], G, 24))
    for u in (901, 1007): p.append(lx(0, Z, [(X(u), 22), (X(u), 24.2), (X(u + 1.4), 25), (X(u + 7), 25), (X(u + 8.4), 24.2), (X(u + 8.4), 22)], C, 56)); p.append(bevel(prof_([(X(u) - 1, Z + 22), (X(u) - 8, Z + 22), (X(u) - 8, -40), (X(u) - 1, -40)], -9, 9, C), .6, 1, 24))
    n = 16; xa, xb = X(921), X(983); q = lambda t, a: (xa + (xb - xa) * t, 21.8 * math.cos(a), Z + 21.8 * math.sin(a))
    for d in (1, -1):
        for i in range(n * 2): a0 = 2 * math.pi * i / (n * 2); p.append(one([q(t / 7, a0 + d * t / 7 * 1.9) for t in range(8)], .55, D, 4))
    p.append(lx(0, Z, [(xa, 21), (xa, 22.0), (xb, 22.0), (xb, 21)], D, 56))
    # gauge both sides, pipe elbow, drop block
    p.append(sb_([(828, 342), (866, 342), (866, 360), (860, 368), (840, 376), (830, 376), (828, 370)], 9, R_, 1.6)); p.append(sb_([(827, 342), (842, 342), (842, 375), (828, 375)], 12.6, M['amd'], 1.4)); x, z = -549, -42.4
    for s in (1, -1):
        p.append(axl((x, 0, z), (0, s, 0), [(0, 0), (0, 13.6), (14, 13.6), (15.4, 14.2), (18, 14.2), (18.6, 13.2), (18.6, 11.8), (17, 11.4), (17, 0)], M['amg'], 40)); p.append(axl((x, s * 17.0, z), (0, s, 0), [(0, 0), (0, 11.5), (.35, 11.5), (.35, 0)], W_, 36)); f = lambda a, r: (x + r * math.cos(a) * -s * s, s * 17.6, z + r * math.sin(a))
        for i in range(17):
            a = math.radians(225 - i * 16.8); m = M['amv'] if 4 < i < 11 else M['amx'] if i > 11 else K; p.append(one([f(math.pi - a if 0 else a, 8.2), f(a, 10.4 if i % 2 else 9.6)], .42, m, 4))
        for i in range(8): a = math.radians(150 - i * 14); p.append(one([f(a, 9.0), f(a - .2, 9.0)], .8, M['amv'] if i < 5 else M['amx'], 4))
        p.append(one([f(math.radians(140), 7.6), f(math.radians(-40), 3.4)], .5, K, 5)); p.append(axl((x, s * 17.2, z), (0, s, 0), [(0, 0), (0, 1.6), (1, 1.6), (1, 0)], K, 12))
    p.append(lx(0, -57, [(-529.6, 0), (-529.6, 6), (-540, 6), (-540, 0)], G, 6)); p.append(one([(-535, 0, -54), (-535, 0, -64), (-538, 0, -69.6), (-545, 0, -71), (-556, 0, -71)], 3.9, S1, 14)); p.append(lx(0, Z, [(-547, 0), (-547, 6.6), (-552, 6.6), (-552, 5), (-555, 5), (-555, 0)], G, 6))
    # label and wear
    p += [drape(o_, TS, s, .15) for s in (1, -1) for o_ in [txs('CAUTION', (926, 416), (948, 412), 20, s, M['amd'], 5, 1)]]
    for i in range(7): ln(p, TS, [(925, 420.6 + i * 1.7), (950, 416.4 + i * 1.7)], C, 1.0, .1)
    for i in range(4): ln(p, TS, [(927, 422.6 + i * 2.6), (946 - 5 * (i % 2), 419.4 + i * 2.6 + .8 * (i % 2))], M['amd'], .32, .22)
    ln(p, TS, [(925, 412.6), (949, 408.4)], M['amd'], 1.2, .1); ln(p, TS, [(925, 418.2), (949, 414)], M['amd'], 1.0, .1)
    for a in ([(740, 420), (747, 428), (744, 436)], [(752, 446), (758, 452)], [(886, 436), (892, 440), (898, 434)], [(884, 430), (890, 432)]): gl_(p, T, a, .55, L, 3)
    [ln(p, T, [(778 + 4 * math.cos(a), 430 + 4 * math.sin(a)) for a in [i * math.pi / 5 for i in range(11)]], W_, .4, .1)]; ln(p, T, [(775.6, 430), (780.6, 430)], W_, .4, .1); return JS('Canister', 1.6, 0.2, [q for q in p if q])
def build_struts():                                                                          # forged cage tying the wings, grip tube and receiver together
    G, R_, D, K = M['ame'], M['amr'], M['amd'], M['amk']; p = []; Y0, Y1 = 22, 29.6
    p += rib_([(1044, 361), (1052, 355), (1068, 343), (1080, 331), (1090, 322), (1104, 317), (1120, 317)], [2.4, 2.8, 3.4, 4, 5.4, 8, 8], Y0, Y1, G); p += rib_([(1106, 316), (1109, 330), (1108, 344), (1107, 355)], [10, 6, 6, 8], Y0, Y1, G); p += rib_([(1112, 318), (1130, 324), (1146, 331), (1156, 335), (1172, 334)], [6, 4.4, 4.4, 7, 7], Y0, Y1, G); p += rib_([(1153, 334), (1155, 344), (1151, 358), (1149, 364)], [6, 4, 4.6, 5], Y0, Y1, G); p += rib_([(1167, 334), (1168, 346), (1167, 360), (1165, 364)], [6, 4, 4.6, 5], Y0, Y1, G); p += rib_([(1172, 337), (1186, 331), (1200, 325), (1214, 324)], [6, 4, 3.4, 3], 25, 31, G)
    p.append(bevel(ploft([(x, [(12, -38), (19, -34), (21, -8), (0, -4)]) for x in (-800, -874)], R_, 0), 1.2, 1, 24)); T = tree(p[-1]); p.append(sb_([(1145, 345), (1172, 345), (1172, 360), (1148, 360)], 17, D, 1.2)); p.append(sb_([(1104, 348), (1112, 348), (1112, 353), (1104, 353)], 20, G, .7)); p.append(lx(0, -26, [(-803, 0), (-803, 17), (-808, 18.6), (-812, 18.6), (-814, 16), (-814, 0)], K, 28)); gl_(p, T, [(1004, 354), (1022, 360), (1036, 366)], .5, M['aml'], 0)
    return J('Struts', [q for q in p if q])
def build_receiver():                                                                        # red block with star plate, collar ribs, top saddle, port, lower shell with lettering
    R_, D, K, G, L, W_, C, A = M['amr'], M['amd'], M['amk'], M['amg'], M['aml'], M['amw'], M['amc'], M['amt']; p = []
    p.append(bevel(ploft([(x, [(14, -34), (24.6, -32), (27.4, -24), (27.4, 12), (22, 24), (0, 27)]) for x in (-866, -952)], D, 0), 1, 1, 24))
    for i in range(3): x = -861.4 - i * 4.4; p.append(bevel(ploft([(q, [(26, -17), (34.4, -13), (34.8, 17), (28.6, 25), (0, 27)]) for q in (x, x - 2.8)], [G, K, G][i], 0), .6, 1, 24))
    U = [(1173, 284.6), (1240, 287), (1246, 291), (1250, 301), (1253, 316), (1251, 320), (1247, 322), (1173, 323)]; U = sh_(U, 3, -.6)
    for s in (1, -1): o = prof_(sm(U), s * 24, s * 34.4, R_); o = cut(o, hull3([(x, s * y, z) for x in (-860, -960) for y, z in ((27.6, 32), (44, 32), (44, 14))], R_)); p.append(bevel(tidy(o), 1.1, 1, 24))
    T = tree(p[-2]); emb(p, T, (1096.6, 322), 16.4, M['ama'], .42, .03, .95); [scs(p, u, v, 34.4, 1.3) for u, v in ((1068, 337), (1123, 331))]; ln(p, T, [(1064, 341), (1126, 333.4)], L, .45); ln(p, T, [(1070, 311), (1122, 305)], L, .35)
    p.append(bevel(ploft([(-871, [(24, 18), (24, 26), (20, 36), (12, 41), (0, 41)]), (-926, [(24, 18), (24, 26), (20, 36), (12, 41), (0, 41)]), (-938, [(24, 16), (24, 23), (19, 29), (11, 32), (0, 32)])], D, 0), .9, 1, 24)); TS = tree(p[-1]); p.append(bevel(prof_([(-924, 38), (-934, 36), (-934, 41.4), (-924, 42)], -12, 12, D), .7, 1, 24)); p += [txs('PRESS. SEALED', (1079, 300.6), (1104, 297), 24.2, s, W_, 2.6, 1) for s in (1, -1)]
    LO = sh_([(1172, 322), (1262, 321), (1268, 325), (1268, 334), (1262, 338), (1261, 348), (1256, 353), (1172, 355)], 5, 2)
    for s in (1, -1): o = prof_(sm(LO), s * 13, s * 28.6, D); o = cut(o, prof_(sm(sh_([(1234, 328.6), (1261, 328.6), (1261, 335), (1234, 335.4)], 6, 2.8)), s * 21, s * 40, K)); o = cut(o, hull3([(x, s * y, z) for x in (-860, -980) for y, z in ((23, -36), (40, -36), (40, -23))], D)); p.append(bevel(tidy(o), .9, 1, 24)); p.append(prof_(sm(sh_([(1232, 327), (1263, 327), (1263, 337), (1232, 337)], 6, 2.8)), s * 19, s * 21.4, K))
    TL = tree(p[-2]); TL = tree(p[-4]); p += [txs('PRESSURE LINE - 9', (1079, 366), (1128, 358.6), 28.6, s, W_, 4.0, 1) for s in (1, -1)]; p += sp_(sh_([(1172, 349.4), (1258, 348.4), (1262, 350), (1258, 353.6), (1172, 355)], 5, 2), 24, 29.8, G, .6); p += rib_(sh_([(1172, 337), (1184, 332), (1200, 324), (1232, 323.4)], 4, 1), 2.4, 27, 30.4, R_, .5); p.append(sb_([(1172, 330), (1268, 330), (1262, 354), (1172, 356)], 14, D, 1)); ln(p, TL, [(1066, 372), (1126, 364)], L, .4)
    # rear teal housing, steel tail with triangular lightening hole, bolt head
    AR = sh_([(1233, 279.6), (1290, 277.6), (1296, 284), (1302, 292), (1303, 310), (1250, 311), (1246, 296), (1240, 288)], 1.6, -1)
    o = prof_(sm(AR), -25.4, 25.4, A); o = cut(o, *[hull3([(x, s * y, z) for x in (-920, -1010) for y, z in ((13.6, 42), (44, 42), (44, 8))], A) for s in (1, -1)]); p.append(bevel(tidy(o), 1.0, 1, 24)); TA = tree(p[-1]); ln(p, TA, [(1129, 300), (1140, 299.4), (1141, 313), (1130, 315), (1126.6, 312), (1127, 302), (1129, 300)], K, .5); [scs(p, u, v, 19.6 if 0 else 20.6, 1.5) for u, v in ((1119, 300), (1145, 298))]; p += [drape(o_, TA, s, .12) for s in (1, -1) for o_ in [txs('MT 09', (1125, 296), (1139, 294), 20, s, K, 3.4, 1)]]; p += [txs('SEVEN', (1145, 311), (1159, 308), 25.5, s, W_, 3.4, 1) for s in (1, -1)]
    TA2 = sh_([(1286, 277.4), (1306, 277.6), (1322, 285), (1334, 294), (1381, 304.6), (1381, 309), (1301, 310), (1300, 293), (1294, 284)], 6, -.6); o = prof_(sm(TA2), -23, 23, G); o = cut(o, *[hull3([(x, s * y, z) for x in (-960, -1100) for y, z in ((9, 44), (44, 44), (44, 6))], G) for s in (1, -1)]); o = cut(o, prof_(sm(sh_([(1303, 283), (1310, 283.6), (1313, 288.6), (1309, 289)], 6, -.6)), -60, 60, K)); p.append(bevel(tidy(o), .9, 1, 24)); TG = tree(p[-1])
    ln(p, TG, [(1143, 285), (1164, 302), (1166, 315), (1226, 307)], C, .7); ln(p, TG, [(1166, 301.6), (1192, 299), (1224, 306)], K, .7); p.append(lx(0, zs_(1333, 288), [(-1000, 0), (-1000, 8.6), (-1017, 8.6), (-1018.4, 7.8), (-1018.4, 0)], M['amd'], 28))
    # red side bar, short under bar
    BR = sh_([(1267, 316), (1270, 312.4), (1380, 311), (1386, 318), (1386, 328), (1377, 328), (1368, 325), (1270, 323), (1267, 320)], 3, 0); p += sp_(BR, 12, 25.4, R_, 1.4); TB = tree(p[-2]); ln(p, TB, [(1142, 324), (1226, 313.4)], L, .45); p += [txs('S-09', (1213, 320.6), (1224, 319), 25.5, s, W_, 2.2, 1) for s in (1, -1)]; p.append(sb_(sh_([(1262, 322), (1310, 322), (1310, 334), (1264, 336)], 3, 0), 21, R_, 1.3)); p.append(sb_([(1306, 322), (1336, 322), (1334, 334), (1306, 334)], 17, M['amn'], 1.0)); return J('Receiver', [q for q in p if q])
def build_magazine():                                                                        # stepped magazine block with bumpers, plates and side knob
    R_, D, K, G, L, W_ = M['amr'], M['amd'], M['amk'], M['amg'], M['aml'], M['amw']; p = []
    o = sb_([(1183, 344), (1254, 344), (1254, 372), (1251, 376), (1251, 389), (1238, 390), (1234, 395), (1234, 408), (1224, 412), (1224, 418), (1183, 420), (1183, 398), (1185, 394), (1185, 384), (1183, 380)], 13.6, R_, 1.6); p.append(o); T = tree(o); p.append(sb_([(1175, 396), (1192, 396), (1198, 402), (1196, 409), (1175, 409)], 16, R_, 1.4, 1)); p += sp_([(1209, 356), (1242, 356), (1242, 369), (1238, 373), (1212, 373), (1209, 370)], 13, 17, R_, 1.0); p += sp_([(1206, 377), (1230, 377), (1232, 380), (1232, 386), (1229, 388), (1206, 388), (1204, 383)], 13, 16.8, R_, 1.0); p += sp_([(1242, 366), (1253, 364), (1253, 375), (1243, 375)], 13, 17.4, R_, .9); p.append(sb_([(1179, 411), (1225, 410), (1225, 414), (1179, 415.4)], 16.2, D, .6)); p += sp_([(1178, 380), (1186, 380), (1190, 385), (1188, 392), (1178, 392)], 12, 15.8, K, .7)
    for s in (1, -1): p.append(lx(s * 11, zs_(1234, 398.6), [(-921, 0), (-921, 5), (-940, 5.4), (-945, 5), (-947.6, 3), (-947.6, 0)], G, 24))
    p.append(lx(0, zs_(1234, 398.6), [(-918, 0), (-918, 6.4), (-941, 6.8), (-946, 6), (-948.6, 3), (-948.6, 0)], G, 28)); [p.append(dsc(1060, 388, 15, r, h, s, m, 24)) for r, h, m in ((4.6, .6, K), (3.9, 1.6, R_), (1.6, 1.9, D)) for s in (1, -1)]
    q_ = [(1089, 378.6), (1106, 376), (1106, 383), (1089, 386)]; p += ps(q_, 16, 17.3, W_, .1); p += [txs('09 MT', (1090, 384.6), (1105, 382), 17.4, s, K, 4.6, 1) for s in (1, -1)] + [txs('PRESSED', (1089, 377), (1106, 374.4), 17.05, s, W_, 2.3, 1) for s in (1, -1)]
    ln(p, T, [(1052, 398), (1053, 412), (1050, 420)], L, .5); ln(p, T, [(1040, 440), (1088, 435)], L, .4); return JS('Magazine', -2, 0, [q for q in p if q])
def build_scope():                                                                           # squared teal sight you look straight through: cream lip, round eyepiece, LED panel, red turret, clamp
    A, C, K, D, G, GL, GR = M['amt'], M['amc'], M['amk'], M['amd'], M['amg'], M['lens'], M['cya']; p = []; Z = 65.0; f = lambda u: -(u - 300) - 6.0; x0, x1 = f(1141), f(1213); RQ = lambda w, h, c: [(w, -h + c), (w, h - c), (w - c * .3, h - c * .3), (w - c, h), (-w + c, h), (-w + c * .3, h - c * .3), (-w, h - c), (-w, -h + c), (-w + c * .3, -h + c * .3), (-w + c, -h), (w - c, -h), (w - c * .3, -h + c * .3)]; tr = lambda Q: [(y, z + Z - .6) for y, z in Q]
    bo = lambda: lx(0, Z, [(x0 + 9, 0), (x0 + 9, 14.2), (f(1240), 14.2), (f(1240), 0)], K, 48)
    o = xprism(tr(RQ(19.6, 19.6, 8)), x0, x1, A); o = cut(o, xprism(tr(RQ(17.6, 17, 6.6)), x0 + 5, x0 - 17, K)); o = cut(o, bo()); o = cut(o, prof_([(f(1172), 30), (f(1182), 54.4), (f(1197), 57), (f(1220), 57), (f(1220), 30)], -40, 40, D)); p.append(bevel(tidy(o), .9, 1, 24)); T = tree(p[0])
    o = xprism(tr(RQ(20.1, 20.1, 8.4)), x0 + 1.4, x0 - 2, C); o = cut(o, xprism(tr(RQ(18.2, 17.6, 6.8)), x0 + 5, x0 - 7, K)); p.append(bevel(tidy(o), .5, 1, 24)); o = xprism(tr(RQ(16.8, 16.2, 6)), x0 - 13, x0 - 16.8, K); o = cut(o, bo()); p.append(o); p.append(lx(0, Z, [(x0 - 9, 13.8), (x0 - 9, 15.8), (x0 - 13.4, 15.8), (x0 - 13.4, 13.8)], G, 40))
    p.append(lx(0, Z, [(f(1211), 14), (f(1211), 16.6), (f(1213), 17.2), (f(1222), 17.2), (f(1223), 16.4), (f(1224), 16.4), (f(1225), 17.6), (f(1233), 17.6), (f(1235), 16.6), (f(1235), 14)], D, 48)); p.append(lx(0, Z, [(f(1225.4), 17.4), (f(1225.4), 18.1), (f(1233), 18.1), (f(1233.6), 17.4)], C, 48)); p.append(lx(0, Z, [(f(1235.6), 14.2), (f(1235.6), 16.6), (f(1232), 16.6), (f(1232), 14.2)], K, 48))
    GPN.append(lx(0, Z, [(x0 - 10.0, 0), (x0 - 10.0, 14.1), (x0 - 10.6, 14.1), (x0 - 10.6, 0)], GL, 48))
    xr = x0 - 10.75; ar = lambda r, a0, a1, w: GLW.append(one([(xr, r * math.cos(math.radians(a)), Z + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 14)], w, GR, 5)); [ar(6.0, a, a + 62, .2) for a in (14, 104, 194, 284)]; GLB_.append(one([(xr, .4, Z), (xr, -.4, Z)], .42, M['red'], 8)); [GLW.append(one([(xr, 0, Z - a), (xr, 0, Z - a - 1.6)], .16, GR, 4)) for a in (2.4,)]; OPX['x'] = x0; OPX['c'] = (0, Z)
    p += ps([(1040, 265.6), (1055, 263.6), (1055, 269.6), (1040, 271.8)], 20, 21.6, K, .4); GLW.extend(ps([(1042.6, 266.4), (1048, 265.8), (1048, 269.6), (1042.6, 270.4)], 21, 22.0, GR, .2)); [scs(p, 1086, 255, 21, 3.4, G, C)]; ln(p, T, [(1037, 243), (1090, 237)], G, .4); ln(p, T, [(1034, 281), (1063, 277), (1072, 268), (1090, 264)], K, .5)
    p += both(lambda s: axl((f(1200), 0, 53.6), (0, s, 0), [(0, 0), (0, 8), (20, 8), (21, 7), (21, 0)], D, 24)); p.append(prof_([(f(1172), 42), (f(1176), 53.6), (f(1212), 53.6), (f(1210), 42)], -15, 15, D)); p[-1] = bevel(p[-1], .8, 1, 24); p.append(bevel(prof_([(f(1143), 40.6), (f(1167), 40.6), (f(1167), 46), (f(1143), 46)], -19, 19, G), .7, 1, 24)); p += both(lambda s: bevel(prof_([(f(1157), 40), (f(1167), 40), (f(1167), 45.4), (f(1157), 45.4)], s * 17, s * 20.4, C), .5, 1, 24))
    p.append(bevel(prof_([(-873.6, 31), (-908, 31), (-908, 42.6), (-873.6, 42.6)], -22.4, 22.4, C), .9, 1, 24)); [scs(p, u, v, 22.4, 1.7, G) for u, v in ((1064, 290), (1078, 288.6))]
    top = [(f(1175), 84.6), (f(1200), 84.6), (f(1200), 85.4), (f(1175), 85.4)]; p.append(bevel(prof_(top, -7, 7, K), .3, 1, 24)); p.append(axl((f(1190), 0, 84), (0, 0, 1), [(0, 0), (0, 5.4), (2.4, 5.4), (3, 4.6), (3, 0)], G, 24)); return J('Scope', [q for q in p if q])
def build_trigger(): o = sb_(sh_([(1291, 332), (1305, 332), (1304, 346), (1301, 353), (1295, 359), (1291.6, 358.4), (1293.6, 351), (1292, 342)], -1, 0), 3.4, M['amn'], 1.0); return J('Trigger', [o])
def build_guard():                                                                           # angular trigger bow and frame web
    G, D, K = M['ame'], M['amn'], M['amk']; p = [sb_(sh_([(1244, 346), (1261, 346), (1264, 352), (1272, 358), (1282, 364.6), (1288, 364.6), (1299, 353), (1305, 344), (1304, 330), (1318, 330), (1318, 356), (1306, 358), (1294, 370.4), (1287, 373), (1280, 371.6), (1266, 363), (1250, 354)], -3, 0), 5, G, 1.1)]; p.append(sb_(sh_([(1258, 331), (1312, 331), (1312, 337), (1262, 337)], 0, 0), 12, D, .8)); return J('Guard', [q for q in p if q])
def build_stock():                                                                           # thumbhole stock: smooth body, teal cheek saddle, ribbed butt pad, cream seams, sling loop
    N_, A, B, C, K, G, W_, L = M['amn'], M['amt'], M['amb'], M['amc'], M['amk'], M['amg'], M['amw'], M['aml']; p = []
    OUT = [(1376, 308), (1430, 304.6), (1440, 302), (1500, 300), (1506, 330), (1505, 401), (1430, 400), (1396, 402.6), (1372, 409.6), (1359, 414), (1353, 412.6), (1348.6, 402), (1343, 392), (1334.6, 380), (1328, 366), (1320, 358), (1309, 352), (1309, 331), (1340, 325), (1376, 326)]
    HO = [(1346, 332), (1358, 325.6), (1380, 326), (1404, 330), (1424, 337), (1435, 346), (1434, 357.6), (1422, 366), (1396, 375), (1367, 385), (1358, 377), (1349, 362), (1341, 348), (1341, 338)]; c_ = (1386, 352); HB = [(c_[0] + (u - c_[0]) * 1.13, c_[1] + (v - c_[1]) * 1.2) for u, v in HO]
    o = prof_(sm(sh_(OUT, 1, 0)), -17.4, 17.4, N_); H = lambda P: sm(sh_(rcq(P, 3, 3), 0, .6)); x_ = lambda a: hull3(a, N_)
    o = cut(o, prof_(H(HO), -50, 50, N_)); o = cut(o, *[hull3([(x, s * 8.4, z) for x, z in H(HO)] + [(x, s * 19, z) for x, z in H(HB)], N_) for s in (1, -1)])
    o = cut(o, *[x_([(x, s * y, z) for x in (-1000, -1098) for y, z in ((13.4, -130), (40, -130), (40, -30), (17.8, -34), (13.4, -60))][:5] + [(x, s * y, z) for x, y, z in ((-1062, 13.4, -130), (-1062, 40, -130), (-1052, 40, -30), (-1052, 17.8, -34), (-1056, 13.4, -60))]) for s in (1, -1)]); p.append(bevel(tidy(o), 3.0, 2, 30)); T = tree(p[0])
    CP = sh_([(1434, 308), (1441, 302), (1453, 297), (1467, 293.6), (1500, 292.4), (1508, 295), (1509, 302), (1504, 322), (1498, 337), (1491, 342), (1467, 342.6), (1458, 337), (1448, 322), (1440, 311)], 1, -3); p.append(sb_(CP, 23, A, 8, 3, 3)); TC = tree(p[-1]); gl_(p, TC, [(1282, 291), (1293, 298), (1297, 312), (1297, 342)], .8); p.append(sb_(sh_([(1467, 292.6), (1500, 291.6), (1509, 294), (1510, 302), (1505, 321), (1498, 336), (1490, 341), (1468, 341)], 1, -3), 24.6, A, 8, 3, 3)); gl_(p, TC, [(1254, 303), (1266, 302), (1275, 312), (1281, 330), (1288, 342)], .7)
    BP = sh_([(1511, 296), (1518, 298), (1527, 313), (1536, 338), (1541, 366), (1543, 391), (1536, 397.4), (1508, 401), (1504, 370), (1500, 342), (1507, 320)], 3, -1); p.append(sb_(BP, 17.6, B, 5, 2, 3)); TB = tree(p[-1])
    p.append(sb_(sh_([(1519, 299), (1523, 303), (1534, 325), (1541, 350), (1545.6, 392), (1542, 395), (1540, 380), (1536, 350), (1528, 322)], 3, -1), 15.4, C, 1.2)); p.append(sb_(sh_([(1493, 341), (1498, 341), (1503, 370), (1508, 401), (1503, 402), (1498, 370)], 0, 0), 18.0, C, .8))
    for i in range(10): ln(p, TB, [(1326 - i * .4, 312 + i * 4.6), (1340 + i * .5, 310.6 + i * 4.8)], L, .5, .2)
    for i in range(7): ln(p, TB, [(1322 + i * 1.4, 352 + i * 4.4), (1331, 360 + i * 3), (1342, 366 + i * 3.4)], L, .5, .2)
    for i in range(5): ln(p, TB, [(1324, 384 - i * 3.6), (1338, 389 - i * 1.0)], L, .45, .2)
    p += [drape(o_, T, s, .14) for s in (1, -1) for o_ in [txs('MT-09-A32', (1285, 354.6), (1309, 351.6), 19, s, W_, 4.6, 1)]]; ln(p, T, [(1308, 354.4), (1313, 354)], W_, .5, .1)
    # stippled grip: rows of small raised dots
    knurlT(p, T, [(1168, 345), (1189, 340), (1192, 352), (1197, 372), (1205, 396), (1203, 412), (1188, 418), (1183, 410), (1177, 388), (1169, 366)], N_, 2.5, .75)
    gl_(p, T, [(1202, 404), (1230, 392), (1256, 376), (1262, 360)], .5, G); gl_(p, T, [(1168, 344), (1182, 342)], .5, K, 0)
    x0, z0 = xs_(1491) + 1, zs_(1491, 408); p.append(one([(x0 + a, 0, z0 + b) for a, b in ((7, 20), (4, 6), (12, -6), (9, -13), (-7, -13), (-10, -6), (-5, 5), (-4, 20))], 2.5, C, 10)); p.append(sb_(sh_([(1484, 395), (1500, 395), (1498, 411), (1486, 411)], -3, 0), 5, G, 1)); return J('Stock', [q for q in p if q])

def build_bolt():                                                                            # straight pull bolt: stacked knob on a long polished rod
    C, S1, K = M['amc'], M['ams'], M['amk']; p = []; Z = zs_(1333, 288)
    p.append(lx(0, Z, [(-930, 0), (-930, 4.2), (-931, 4.8), (-1019, 4.8), (-1019, 7.4), (-1024, 7.4), (-1025, 6), (-1029, 6), (-1030, 7), (-1036, 7), (-1037, 5.6), (-1039, 5.6), (-1040, 7), (-1050, 7), (-1053, 5.4), (-1053, 0)], C, 28)); p.append(lx(0, Z, [(-932, 0), (-932, 5.2), (-1018, 5.2), (-1018, 0)], S1, 24))
    for i in range(12): a = 2 * math.pi * i / 12; p.append(one([(x, 7 * math.cos(a), Z + 7 * math.sin(a)) for x in (-1041, -1049)], .55, K, 5))
    return J('Bolt', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('amx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('tau', '#7d7a72', '#716e66', {'metal': 0.1, 'rough': 0.6, 'wear': '#b5b2aa', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('tea', '#3a7c85', '#306d76', {'metal': 0.35, 'rough': 0.4, 'wear': '#8fc4c8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.3}), ('mgw', '#83817b', '#76746e', {'metal': 0.5, 'rough': 0.42, 'wear': '#d0cdc6', 'edge': 1.2, 'scratch': 0.5, 'dirt': 0.8}), ('sho', '#5e5f5c', '#51524f', {'metal': 0.4, 'rough': 0.46, 'wear': '#aaa69c', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.9}), ('slv', '#a9abac', '#9b9d9e', {'metal': 0.6, 'rough': 0.36, 'wear': '#dfe0e0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.4}), ('brl', '#686a6c', '#5c5e60', {'metal': 0.7, 'rough': 0.34, 'wear': '#9a9b9d', 'scratch': 0.4, 'dirt': 0.4}), ('cpb', '#a4725c', '#91624e', {'metal': 0.35, 'rough': 0.38, 'wear': '#e0ab88', 'scratch': 0.3, 'dirt': 0.6}), ('rbg', '#4d4b46', '#43413d', {'metal': 0, 'rough': 0.62, 'wear': '#85827a', 'edge': 0.8, 'scratch': 0.2, 'dirt': 0.6}), ('led', '#3f9c98', '#378b88', {'metal': 0, 'rough': 0.25, 'wear': '#8fe0dc', 'edge': 0.2, 'scratch': 0.1, 'dirt': 0.1}), ('tbl', '#355b9f', '#2f5290', {'metal': 0.05, 'rough': 0.45, 'wear': '#7f9fd6', 'edge': 0.9, 'scratch': 0.25, 'dirt': 0.35}), ('tbh', '#5b85cd', '#527bc1', {'metal': 0.05, 'rough': 0.42, 'wear': '#a6c0ea', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2}), ('gyk', '#48494a', '#3e3f40', {'metal': 0.3, 'rough': 0.5, 'wear': '#8f908f', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('nos', '#2f363c', '#272d33', {'metal': 0.2, 'rough': 0.45, 'wear': '#6c7a86', 'edge': 0.6}), ('gyr', '#3c3f43', '#34373a', {'metal': 0.05, 'rough': 0.6, 'wear': '#8b9096'}), ('tb2', '#27467c', '#213d6e', {'metal': 0.05, 'rough': 0.5}), ('gyb', '#656564', '#595958', {'metal': 0.25, 'rough': 0.46, 'wear': '#a8a49c', 'edge': 1.0, 'scratch': 0.4, 'dirt': 0.6}), ('hs1', '#71818f', '#667582', {'metal': 0.35, 'rough': 0.4, 'wear': '#c3ced8', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.4}), ('hs2', '#57646f', '#4d5964', {'metal': 0.35, 'rough': 0.44, 'wear': '#a9b6c1', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.5}), ('hs3', '#a9b2b9', '#9ba4ab', {'metal': 0.4, 'rough': 0.38, 'wear': '#e2e8ec', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.4}), ('tub', '#93918e', '#84827f', {'metal': 0.8, 'rough': 0.27, 'wear': '#dcdad6', 'edge': 0.8, 'scratch': 0.5, 'dirt': 0.5}), ('fng', '#737c85', '#69727a', {'metal': 0.4, 'rough': 0.38, 'wear': '#c4ccd3', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('bdg', '#1c2324', '#171d1e', {'metal': 0.3, 'rough': 0.5, 'wear': '#3f4d4e', 'edge': 0.5}), ('wh2', '#b6bfca', '#a9b2be', {'metal': 0, 'rough': 0.5, 'edge': 0.1, 'scratch': 0.3, 'dirt': 0.3}), ('rbt', '#2f3032', '#28292b', {'metal': 0.02, 'rough': 0.75, 'wear': '#56585b', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('vbl', '#42608f', '#385480', {'wear': '#a9a39a', 'metal': 0.08, 'rough': 0.5, 'edge': 1.6, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vbh', '#7d97c4', '#6c86b4', {'wear': '#c9c5bd', 'metal': 0.08, 'rough': 0.5, 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.95, 'rust': 0.6, 'patch': 0.55}), ('vb2', '#434f78', '#3a4568', {'metal': 0.35, 'rough': 0.42, 'wear': '#9a96a6', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.6}), ('vb3', '#273756', '#202e48', {'metal': 0.08, 'rough': 0.55, 'wear': '#66749a', 'edge': 0.8, 'dirt': 0.6}), ('vb4', '#31486f', '#2a3f62', {'metal': 0.05, 'rough': 0.55}), ('tn1', '#6f6873', '#625b66', {'metal': 0.35, 'rough': 0.42, 'wear': '#a8a0a0', 'scratch': 0.5}), ('tn2', '#575a80', '#4c4f72', {'metal': 0.35, 'rough': 0.42}), ('tn3', '#86704a', '#77633f', {'metal': 0.35, 'rough': 0.42}), ('slg', '#7f888c', '#71797d', {'metal': 0.3, 'rough': 0.46, 'wear': '#c4c6c4', 'edge': 1.6, 'scratch': 0.7, 'dirt': 0.9, 'rust': 0.55}), ('slb', '#8b9498', '#7c8589', {'metal': 0.55, 'rough': 0.34, 'wear': '#d2d3d0', 'edge': 1.1, 'scratch': 0.6, 'dirt': 0.6, 'rust': 0.2}), ('sl2', '#a4abad', '#959c9e', {'metal': 0.4, 'rough': 0.4, 'wear': '#d8d9d6', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.6}), ('slh', '#c6c9c8', '#b5b8b7', {'metal': 0.5, 'rough': 0.35, 'edge': 0.4}), ('scp', '#6b7274', '#5d6466', {'metal': 0.35, 'rough': 0.42, 'wear': '#aeb0ac', 'edge': 1.4, 'scratch': 0.7, 'dirt': 0.8, 'rust': 0.4}), ('rcs', '#585a58', '#4a4c4a', {'metal': 0.5, 'rough': 0.4, 'wear': '#a5a29a', 'edge': 1.1, 'scratch': 0.7, 'dirt': 0.8}), ('mgf', '#5b5f60', '#4c5051', {'metal': 0.2, 'rough': 0.55}), ('rsv', '#5a6472', '#4c5562', {'metal': 0.15, 'rough': 0.5}), ('cns', '#5c5e5a', '#4a4c49', {'metal': 0.6, 'rough': 0.32, 'wear': '#b5b1a8', 'edge': 1.0, 'scratch': 0.8, 'dirt': 0.9}), ('olk', '#33342e', '#2a2b26', {'metal': 0.2, 'rough': 0.6, 'wear': '#6f6e64', 'edge': 1.0, 'scratch': 0.6, 'dirt': 0.8}), ('olh', '#74736a', '#66655c', {'metal': 0.2, 'rough': 0.55, 'edge': 0.3}), ('pol', '#62645e', '#575953', {'metal': 0.02, 'rough': 0.68, 'wear': '#83857d', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.7}), ('pok', '#4b4d47', '#40423c', {'metal': 0.02, 'rough': 0.75, 'edge': 0.4}), ('blp', '#3a3d39', '#313430', {'metal': 0.05, 'rough': 0.6, 'wear': '#6b6e68', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.5}), ('pad', '#565a57', '#4a4e4b', {'metal': 0.02, 'rough': 0.75, 'wear': '#7d807b', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.8}), ('mtg', '#4a5054', '#3f4548', {'metal': 0.25, 'rough': 0.5, 'wear': '#8c9194', 'edge': 0.9, 'dirt': 0.5}), ('bzl', '#6f6a60', '#5f5a51', {'metal': 0.6, 'rough': 0.35, 'wear': '#aaa498', 'edge': 0.8}), ('rst', '#5a3d30', '#4a3228', {'metal': 0.1, 'rough': 0.8, 'edge': 0.3}), ('rsg', '#8d8073', '#7b6f63', {'metal': 0.25, 'rough': 0.6, 'edge': 0.4}), ('yel', '#c08f35', '#a87c2c', {'metal': 0.05, 'rough': 0.55, 'edge': 0.4}), ('sil', '#8693a4', '#788596', {'metal': 0.15, 'rough': 0.5, 'edge': 0.3}), ('wpl', '#3b3b37', '#32322f', {'metal': 0.02, 'rough': 0.62, 'wear': '#6a6a63', 'edge': 0.5}), ('ce2', '#b9cdc3', '#a9beb3', {'metal': 0.1, 'rough': 0.2, 'edge': 0.1}), ('ce3', '#5f7d70', '#547063', {'metal': 0.1, 'rough': 0.25, 'edge': 0.1}), ('wbl', '#2c4d88', '#26437a', {'wear': '#7d9cd0', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wbh', '#6d92cd', '#6087c2', {'wear': '#a9c2e8', 'metal': 0.06, 'rough': 0.42, 'edge': 0.55, 'scratch': 0.18, 'dirt': 0.25}), ('wb2', '#1f3c70', '#1a3462', {'metal': 0.05, 'rough': 0.5}), ('wb3', '#16294d', '#122240', {'metal': 0.05, 'rough': 0.55}), ('wgm', '#6e6e6b', '#62625f', {'metal': 0.5, 'rough': 0.38, 'wear': '#a9a7a0', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('wgh', '#a4a29b', '#96948d', {'metal': 0.4, 'rough': 0.4, 'edge': 0.4, 'scratch': 0.2}), ('wgd', '#3a3a39', '#313130', {'metal': 0.3, 'rough': 0.5, 'edge': 0.4}), ('wgb', '#46474a', '#3b3c3f', {'metal': 0.6, 'rough': 0.34, 'wear': '#85868a', 'edge': 0.5}), ('wgs', '#b4b4b0', '#a5a5a1', {'metal': 0.5, 'rough': 0.32, 'edge': 0.3}), ('wgl', '#0f5f5c', '#0c524f', {'metal': 0.1, 'rough': 0.25, 'edge': 0.2}), ('wmg', '#2d302f', '#262928', {'metal': 0.15, 'rough': 0.55, 'wear': '#5d605e', 'edge': 0.6, 'scratch': 0.25, 'dirt': 0.4}), ('wmh', '#444846', '#3b3f3d', {'metal': 0.15, 'rough': 0.5, 'edge': 0.4}), ('cel', '#86a194', '#769184', {'metal': 0.15, 'rough': 0.2, 'wear': '#c5d8cf', 'edge': 0.3, 'scratch': 0.1, 'dirt': 0.2}), ('lth', '#523b32', '#443027', {'metal': 0, 'rough': 0.72, 'wear': '#7b5c4c', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.6}), ('ltd', '#33231d', '#2a1d18', {'metal': 0, 'rough': 0.75, 'edge': 0.4}), ('tan', '#5f5747', '#524b3d', {'metal': 0.2, 'rough': 0.5, 'edge': 0.3}), ('wdc', '#4a5964', '#404e58', {'metal': 0.08, 'rough': 0.5, 'wear': '#a9b0b2', 'edge': 1.8, 'scratch': 0.8, 'dirt': 0.9}), ('wd2', '#39454e', '#303b43', {'metal': 0.08, 'rough': 0.55, 'wear': '#8d9698', 'edge': 1.1, 'scratch': 0.5, 'dirt': 0.7}), ('wdg', '#74736f', '#5f5e5b', {'metal': 0.45, 'rough': 0.4, 'wear': '#c9c7bf', 'edge': 2.0, 'scratch': 1.0, 'dirt': 1.1}), ('wdh', '#b4b2ac', '#a3a19b', {'metal': 0.5, 'rough': 0.38, 'wear': '#cbc9c0', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wdd', '#343532', '#2b2c2a', {'metal': 0.3, 'rough': 0.5, 'wear': '#6d6d67', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.6}), ('wdo', '#55554d', '#494942', {'metal': 0.25, 'rough': 0.5, 'wear': '#8d8c82', 'edge': 1.3, 'scratch': 0.6, 'dirt': 0.8}), ('wdb', '#66655f', '#575650', {'metal': 0.5, 'rough': 0.36, 'wear': '#99978d', 'edge': 0.8, 'scratch': 0.4, 'dirt': 0.5}), ('wpo', '#4b4b43', '#41413a', {'metal': 0.02, 'rough': 0.62, 'wear': '#7d7c72', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('amt', '#808080', '#767676', {'metal': 0.45, 'rough': 0.36, 'wear': '#8fb0a8', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.4}), ('amr', '#808080', '#767676', {'metal': 0.5, 'rough': 0.36, 'wear': '#b87a66', 'edge': 0.9, 'scratch': 0.35, 'dirt': 0.5}), ('amg', '#808080', '#767676', {'metal': 0.62, 'rough': 0.27, 'wear': '#c4c0c4', 'edge': 0.8, 'scratch': 0.35, 'dirt': 0.35}), ('amn', '#808080', '#767676', {'metal': 0.35, 'rough': 0.45, 'wear': '#8e868a', 'edge': 0.5, 'scratch': 0.25, 'dirt': 0.4}), ('amd', '#54302a', '#462722', {'metal': 0.6, 'rough': 0.36, 'wear': '#9c6a58', 'edge': 0.9, 'scratch': 0.3, 'dirt': 0.45}), ('amb', '#553430', '#462a28', {'metal': 0.25, 'rough': 0.5, 'wear': '#8a5a50', 'edge': 0.6, 'scratch': 0.15, 'dirt': 0.4}), ('aml', '#8c5a4c', '#7a4c40', {'metal': 0.6, 'rough': 0.35, 'wear': '#c89a88', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.2}), ('ams', '#8a8a90', '#7a7a80', {'metal': 0.95, 'rough': 0.2, 'wear': '#d8d8dc', 'edge': 0.8, 'scratch': 0.45, 'dirt': 0.3}), ('amc', '#a6a496', '#969484', {'metal': 0.45, 'rough': 0.38, 'wear': '#cfcdc0', 'edge': 0.5, 'scratch': 0.2, 'dirt': 0.4}), ('ame', '#6a6066', '#5a5056', {'metal': 0.75, 'rough': 0.3, 'wear': '#aea6ac', 'edge': 0.8, 'scratch': 0.3, 'dirt': 0.35}), ('amp', '#3a343a', '#322c32', {'metal': 0.4, 'rough': 0.38, 'edge': 0, 'scratch': 0, 'dirt': 0.2}), ('amk', '#0e0c0c', '#0a0909', {'metal': 0.2, 'rough': 0.5, 'wear': '#3a3434', 'edge': 0.3, 'scratch': 0.05}), ('amw', '#dcdcd4', '#cfcfc6', {'metal': 0, 'rough': 0.5, 'edge': 0, 'scratch': 0, 'dirt': 0.15}), ('ama', '#e0c49a', '#d2b48a', {'metal': 0.2, 'rough': 0.45, 'edge': 0, 'scratch': 0, 'dirt': 0.1}), ('amv', '#3f8a48', '#357a3e', {'metal': 0, 'rough': 0.5, 'edge': 0, 'scratch': 0}), ('amx', '#b03a32', '#9c302a', {'metal': 0, 'rough': 0.5, 'edge': 0, 'scratch': 0}), ('gld', '#7f7253', '#706449', {'metal': 0.55, 'rough': 0.4, 'wear': '#cbbb90', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.5}), ('glb', '#a08a54', '#8f7b49', {'metal': 0.6, 'rough': 0.34, 'wear': '#e2d3a0', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.4}), ('whs', '#c4c6c7', '#b6b8b9', {'metal': 0.6, 'rough': 0.3, 'wear': '#efefef', 'edge': 0.5, 'scratch': 0.5, 'dirt': 0.2}), ('brz', '#4e4d49', '#444340', {'metal': 0.5, 'rough': 0.44, 'wear': '#a8a294', 'edge': 0.9, 'scratch': 0.4, 'dirt': 0.6}), ('blu2', '#4a5560', '#424c56', {'metal': 0.1, 'rough': 0.5, 'wear': '#8b98a2', 'scratch': 0.3, 'dirt': 0.4}), ('rcv', '#54575a', '#4a4d50', {'metal': 0.35, 'rough': 0.48, 'wear': '#9a9ca0', 'patch': 0.04, 'scratch': 0.4, 'dirt': 0.5, 'edge': 0.8}), ('fnb', '#6b5d4e', '#5f5246', {'metal': 0.6, 'rough': 0.4, 'wear': '#c9bba6', 'edge': 1.2, 'scratch': 0.4, 'dirt': 0.7}), ('cpd', '#76523f', '#674634', {'metal': 0.4, 'rough': 0.36, 'wear': '#dba27c', 'edge': 1.0, 'scratch': 0.3, 'dirt': 0.6}), ('blu', '#545f69', '#4c5660', {'metal': 0.1, 'rough': 0.52, 'wear': '#b9c3c8', 'patch': 0.05, 'pits': 0.05, 'scratch': 0.3, 'dirt': 0.5, 'edge': 1.2}), ('bll', '#98a4ab', '#8a969d', {'metal': 0.35, 'rough': 0.45, 'wear': '#e6eaeb', 'patch': 0.04, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bld', '#32383f', '#2a3036', {'metal': 0.3, 'rough': 0.5, 'wear': '#6482a8', 'patch': 0.02, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blg', '#5f7c98', '#55718c', {'metal': 0.1, 'rough': 0.55, 'wear': '#8ba2b8', 'edge': 0.3}), ('gry', '#6f6f6e', '#646463', {'metal': 0.5, 'rough': 0.44, 'wear': '#bdbbb7', 'patch': 0.03, 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gyl', '#a5a39e', '#98968f', {'metal': 0.55, 'rough': 0.42, 'wear': '#d9d6cf', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('gud', '#46474a', '#3c3d40', {'metal': 0.45, 'rough': 0.5, 'wear': '#85868a', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('blk', '#17181a', '#121315', {'metal': 0.3, 'rough': 0.55, 'wear': '#45474a', 'edge': 0.4}), ('gyd', '#40474a', '#363c3f', {'metal': 0.35, 'rough': 0.5}), ('gun', '#75787a', '#6a6d6f', {'metal': 0.35, 'rough': 0.48}), ('fin', '#77787a', '#6a6b6d', {'metal': 0.45, 'rough': 0.42}), ('drk', '#090a0d', '#07080a', {'metal': 0, 'rough': 0.9, 'wear': '#191a1d', 'edge': 0.2}), ('stl', '#a2a5a8', '#93969a', {'metal': 0.75, 'rough': 0.32, 'wear': '#d3d5d8', 'edge': 0.5}), ('stl2', '#85868a', '#77787b', {'metal': 0.8, 'rough': 0.33, 'wear': '#c2c4c7'}), ('rub', '#3b444d', '#343c44', {'metal': 0.05, 'rough': 0.6, 'wear': '#607992', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbd', '#4a5a68', '#43525f', {'metal': 0.05, 'rough': 0.66, 'wear': '#6d8398', 'edge': 0.25, 'patch': 0, 'pits': 0}), ('hon', '#646f77', '#5a656d', {'metal': 0.2, 'rough': 0.6, 'edge': 0.3, 'patch': 0}), ('brs', '#7a4c3a', '#64402f', {'metal': 0.85, 'rough': 0.34, 'wear': '#e3c68e', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.5}), ('brs2', '#8c8064', '#7d7257', {'metal': 0.75, 'rough': 0.4, 'wear': '#cdc3a6', 'edge': 0.5, 'dirt': 0.4}), ('cop', '#b9805f', '#a26c4d', {'metal': 0.85, 'rough': 0.34, 'wear': '#e5a47c', 'edge': 0.5, 'dirt': 0.35}), ('flo', '#535f66', '#4a555c', {'metal': 0.2, 'rough': 0.65, 'edge': 0.3}), ('stl', '#a3a29f', '#92918e', {'metal': 0.8, 'rough': 0.36, 'wear': '#d6d5d2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdn', '#59595c', '#4e4e51', {'metal': 0.02, 'rough': 0.6, 'wear': '#85858a', 'edge': 1.2, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbn', '#39393b', '#313133', {'metal': 0.02, 'rough': 0.68, 'wear': '#6a6a6c', 'edge': 0.5, 'scratch': 0.2, 'patch': 0, 'pits': 0}), ('rbk', '#3f3f41', '#363638', {'metal': 0.02, 'rough': 0.74, 'wear': '#6d6d72', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('rb2', '#3d4146', '#34383d', {'metal': 0.05, 'rough': 0.62, 'wear': '#6c7278', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cag', '#8a8a8c', '#7c7c7f', {'metal': 0.55, 'rough': 0.42, 'wear': '#c9cbcd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('cgl', '#b4b6b8', '#a6a8aa', {'metal': 0.5, 'rough': 0.4, 'wear': '#d9dbdd', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('bdk', '#454f59', '#3b444d', {'metal': 0.35, 'rough': 0.45, 'wear': '#9aa6b2', 'scratch': 0.45, 'dirt': 0.4, 'edge': 0.7}), ('grn', '#b8f06a', '#a9e25c', {'metal': 0, 'rough': 0.4, 'edge': 0.05}), ('whp', '#f1f3f5', '#e8ebee', {'metal': 0, 'rough': 0.4, 'edge': 0.2, 'patch': 0, 'pits': 0}), ('whd', '#eef2f6', '#e6eaee', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('wht', '#e2e6ea', '#d8dce0', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'patch': 0, 'pits': 0}), ('rim', '#b5bcc4', '#a8afb7', {'metal': 0.5, 'rough': 0.4, 'dirt': 0.12}), ('bed', '#7fa8dc', '#739bce', {'metal': 0.4, 'rough': 0.4}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 102000 + i, **k)
    paints(); energy('red', '#ffb040', 1.0); GLB_.clear()
    energy('cya', '#7cff7a', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('amx_frs_gls', '#2c4a58', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Hood', build_hood), ('Underrail', build_underrail), ('Collar', build_collar), ('Barrel', build_barrel), ('Frontguard', build_frontguard), ('Wings', build_wings), ('Deck', build_deck), ('Handguard', build_hand), ('Canister', build_canister), ('Struts', build_struts), ('Receiver', build_receiver), ('Magazine', build_magazine), ('Scope', build_scope), ('Trigger', build_trigger), ('Guard', build_guard), ('Stock', build_stock), ('Bolt', build_bolt)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowAlt', GLB_), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1182, 385, 0); pr('TRIG', 1150, 354, 0); pr('FORE', 850, 434, 0); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'ASMODEUS', {}, {k_: v_ for k_, v_ in {'Trigger': at3(-1000, 0, -20), 'Magazine': at3(-915, 0, -60), 'Bolt': at3(-1035, 0, 23.1)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
