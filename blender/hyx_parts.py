# HYLEX-676 bullpup kinetic rifle (game id hyl, build id hyx). Traced through the photo camera (refcam/hyx_vp.py) on Rare Grade/Hylex-676.jpg. Maker words and marks are our own.
# Moving: Mag, Trigger. Glow: GlowCyan (etched mark, front bead); glass: OpticGlass (tinted window).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'hyx_vp.py'\""))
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
HST = [(-71.5, 53.0, 48.3, 12.5, 19.2, 22.3), (-177, 65.9, 60.4, 12.5, 19.6, 22.6), (-298, 79.2, 74.3, 12.6, 20, 23), (-357, 86.6, 79.6, 12.8, 20.4, 23.4), (-419, 87.4, 80.2, 12.8, 20.6, 23.6), (-427, 82.4, 76.4, 12.8, 20.6, 23.6), (-444, 68.4, 64.6, 13.6, 20.6, 23.6), (-500, 67.6, 63.4, 13.6, 20.6, 23.4), (-512, 65.6, 61, 13.6, 20.6, 23.4), (-534, 54.6, 49.4, 13.6, 20.4, 23.2), (-556, 30.6, 28, 13.6, 20, 23)]
def HD(e=0, a=0, b=99): return [(x, [(p - e * .6, R - e), (q - e, S_ - e * .7), (r - e, 30 if S_ > 34 else 27.6), (r - e, 14)]) for x, R, S_, p, q, r in HST[a:b]]
LS = lambda e=0: hs([(24.0 + e, -13.4 + e), (28.0 + e, -18.0 + e * .5), (28.0 + e, -27.0), (19.2 + e, -56.6), (14.6 + e * .6, -62.6 - e)])       # lower shroud: ledge, wall, crease, tucked wall
def build_barrel():                                                                        # ported muzzle brake, collars, hex nut, tube with step ring
    G, D, H, K, S = M['muz'], M['gud'], M['drk'], M['blk'], M['stl']; p = []; R = 16.8
    xa = lambda u, v=305: CAM.at_y(u, v, R)[0]
    A = [xa(u) for u in (207, 209, 221, 223, 229, 231, 246, 250)]; PR = [(3, 12.4), (2.8, 14.4), (0, R), (A[0], R), (A[0] - .3, R - 1.0), (A[1] - .6, R - 1.0), (A[1] - .9, R - .3), (A[2], R - .3), (A[2] - .3, R - 1.8), (A[4] + .3, R - 1.8), (A[4], R - .7), (A[6], R - .7), (A[7], R - 2.6), (A[7], 6.0), (-44, 6.0), (-44, 11.6), (1, 11.6), (3, 12.4)]
    o = lathe3(at3(3, 0, 0), at3(-97, 0, 0), [((3 - x) / 100, r) for x, r in PR], G, 96)
    bx = lambda x0, x1, z0, z1: yprism([(x0, z0), (x0, z1), (x1, z1), (x1, z0)], 3, 40, H)
    for d in (0, 180): 
        w = -7.6; c = yprism(tri(cr([(6, 7.4), (w + 3, 7.4), (w, 4.4), (w, -4.4), (w + 3, -7.4), (6, -7.4)], 1, .1)), 4, 40, H); o = cut(o, rotx(c, d, 0))
        e = [((xa(118) + xa(138)) / 2 + (xa(118) - xa(138)) / 2 * math.cos(2 * math.pi * i / 24), 6.9 * math.sin(2 * math.pi * i / 24)) for i in range(24)]; o = cut(o, rotx(yprism(tri(e), 4, 40, H), d, 0))
        a, b = xa(143), xa(160); o = cut(o, rotx(yprism(tri([(a + 5.6, 17.5), (b + 3, 17.5), (b, 8.4), (b, -8.4), (b + 3, -17.5), (a + 5.6, -17.5), (a + 1, -9), (a, 0), (a + 1, 9)]), 5.5, 40, H), d, 0))
        o = cut(o, rotx(yprism(tri(cr([(b + 2, 6.4), (xa(174), 6.4), (xa(178), 3.6), (xa(178), -3.6), (xa(174), -6.4), (b + 2, -6.4)], 1, .1)), 11.4, 40, H), d, 0))
    for a in (52, -52, 128, -128):
        s = 1 if a in (52, -128) else -1; q = [(xa(168), -4.4 * s), (xa(171), 3.6 * s), (xa(180), 4.0 * s), (xa(195), -3.4 * s), (xa(193), -5.0 * s)]; o = cut(o, rotx(yprism(tri(q), 11.6, 40, H), a, 0))
    p.append(bevel(tidy(o), .55, 2, 30)); p.append(lx(0, 0, [(-43, 0), (-43, 6.4), (-60, 6.4), (-60, 0)], H, 40)); p.append(lx(0, 0, [(-36, 6.4), (-36, 8.2), (-46, 8.2), (-46, 6.0)], M['chr'], 56))
    p.append(lx(0, 0, [(-13, 10.2), (-13, 11.9), (-46, 11.9), (-46, 10.2), (-13, 10.2)], K, 56))
    for u in (225, 227.4): x = xa(u); p.append(lx(0, 0, [(x, R - 4), (x, R - 1.1), (x - .7, R - 1.1), (x - .7, R - 4)], D, 72))
    xh = lambda u: CAM.at_y(u, 303, 6)[0]; p.append(xprism(hs([(4.4, 17), (4.4, -15)]), A[7] - 2, xh(360), K)); p.append(lx(0, 0, [(A[7] + 1, 0), (A[7] + 1, 7.2), (xh(276), 7.2), (xh(279), 6.0), (xh(279), 0)], D, 6)); p.append(lx(0, 0, [(xh(277), 0), (xh(277), 3.6), (xh(345), 3.6), (xh(345), 0)], D, 32)); p.append(lx(0, -9.0, [(A[7] + 2, 0), (A[7] + 2, 3.4), (xh(345), 3.4), (xh(345), 0)], K, 32)); p.append(lx(0, 9.0, [(A[7] + 2, 0), (A[7] + 2, 3.0), (xh(345), 3.0), (xh(345), 0)], H, 32))
    X = lambda u: CAM.at_y(u, 298, 13)[0]
    p.append(lx(0, 0, [(X(330), 0), (X(330), 12.9), (X(556), 12.9), (X(558), 13.9), (X(560), 14.4), (X(572), 14.4), (X(574), 13.6), (X(700), 13.6), (X(700), 0)], M['tub'], 72)); p.append(lx(0, 0, [(X(570), 12), (X(570), 14.6), (X(577), 14.6), (X(577), 12)], K, 72))
    p.append(lx(0, 0, [(X(700), 0), (X(700), 14.6), (X(724), 14.6), (X(726), 13.4), (X(980), 13.4), (X(980), 0)], M['gud'], 56)); p.append(lx(0, 0, [(X(722), 12), (X(722), 15.2), (X(730), 15.2), (X(730), 12)], K, 56))
    return J('Barrel', [q for q in p if q])
def build_hood():                                                                          # long blue upper housing: hollow mouth, recessed panels, faceted cheek, skeleton cut-outs, name plate
    B, BD, K, H, E_ = M['blu'], M['bld'], M['blk'], M['drk'], M['bed']; p = []; Y = 22.8
    o = ml(HD(), B); o = cut(o, ml([(-60, h) for _, h in HD(2.2, 0, 1)] + HD(2.2, 0, 4) + [(-420, HD(2.2, 3, 4)[0][1])], H))
    BOT = mq([(u, v, Y) for u, v in [(240, 241), (287, 241), (291, 236), (297, 223), (553, 229), (601, 173), (689, 173), (709, 199), (709, 268), (825, 268), (846, 246), (852, 244), (886, 250), (1040, 255)]])
    o = cut(o, yprism(tri([(-60, BOT[0][1])] + BOT + [(-600, BOT[-1][1]), (-600, -20), (-60, -20)]), -60, 60, B))
    o = cut(o, ml([(-340, [(5.2, 99), (5.2, 83.4), (4.4, 82.6), (3, 82.6)]), (-440, [(5.2, 99), (5.2, 83.4), (4.4, 82.6), (3, 82.6)])], K))       # sighting channel along the crest
    P1 = [(361, 211), (360, 206), (364, 199), (390, 190), (470, 177), (471, 181), (456, 209), (452, 212)]; P2 = [(475, 203), (488, 177), (492, 176), (529, 208), (529, 213), (478, 214)]; P3 = [(516, 184), (519, 179), (578, 166), (583, 167), (585, 178), (555, 209), (549, 210)]
    for Q in (P1, P2, P3): o = cut2(o, mx(cr(Q, 1, .1), 21.6), 19.4, BD)
    W1 = [(792, 229), (796, 220), (817, 193), (823, 192), (857, 226), (856, 232), (796, 232)]; W2 = [(843, 189), (848, 188), (897, 188), (902, 192), (884, 229), (878, 231), (872, 229), (845, 199)]; W3 = pill((922, 196.4), (961, 196.4), 5.6)
    for Q in (W1, W2, W3): o = cut2(o, mx(cr(Q, 1, .12), Y), 11.5, H)
    o = cut(o, yprism(tri(mx([(852, 191), (876, 191), (876, 197), (852, 197)], Y)), -60, 60, H))
    o = fin(o, .8); p.append(o); T = tree(o)
    # faceted cheek behind the window, three planes
    F0 = [(700, 146), (765, 143), (771, 143), (812, 176), (806, 190), (777, 229), (714, 256), (712, 196), (690, 168), (660, 166)]
    q = ml([(x, [(a - .1 + .9, R + .7), (b + 1.0, S_ + .9), (c + 1.3, 30), (c + 1.3, 10)]) for x, R, S_, a, b, c in HST[2:6]], B); q = cut(q, yprism(tri(mx([(653, 141), (660, 171), (688, 171), (712, 196), (714, 260), (778, 230), (812, 178), (771, 144), (764, 120), (653, 120)], Y)), -60, 60, B), op='INTERSECT'); q = cut(q, xprism([(-13.6, 70), (13.6, 70), (13.6, 120), (-13.6, 120)], -200, -500, B)); p.append(fin(q, .7)); T2 = tree(p[-1])
    for s in (1, -1):
        for Q, h in (([(712, 196), (746, 194), (768, 206), (776, 229), (714, 257)], 1.6), ([(716, 190), (768, 146), (809, 177), (776, 224), (768, 204), (746, 192)], .9)):
            q = pl(Q, 24.9 + h * .4, 2.2, 1.6, B, s, .4); p.append(drape(q, T2, s, h))
        addp(p, lnC(T2, [(702, 192), (747, 193.4), (769, 205)], s, K, .8, .5, 4), lnC(T2, [(701, 163), (706, 184)], s, K, .8, .5, 3), lnC(T, [(812, 178), (870, 178.6), (960, 181), (984, 190)], s, K, .7, .4, 5), lnC(T, [(648, 142), (656, 160), (659, 170)], s, K, .8, .4, 3), lnC(T, [(764, 132), (772, 146), (812, 178), (780, 226), (770, 231), (714, 259)], s, K, .8, .5, 4))
        addp(p, lnC(T, [(250, 195), (440, 172), (640, 151)], s, E_, .34, .06, 7), lnC(T, [(247, 197), (249, 238)], s, E_, .3, .06, 4), lnC(T, [(253, 239), (286, 239)], s, E_, .24, .06, 4), lnC(T, [(790, 144), (850, 146), (868, 156)], s, E_, .26, .06, 4), lnC(T, [(884, 183), (972, 184.6), (988, 193), (1008, 215)], s, E_, .26, .06, 5))
        for Q in (P1, P2, P3): c = cr([(u + .6, v + 1.4) for u, v in Q], 1, .1); p.append(lnC(T, c[len(c) // 2:], s, E_, .28, .06, 3))
        # name plate over the plugs
        q = pl(cr([(910, 211), (1002, 212), (1027, 242), (1028, 253), (889, 251), (893, 240)], 1, .05), 24.5, 3, 1.0, B, s, .6); p.append(q); p.append(txs('RATED VOID // KINETIC // 680 RPM', (907, 240.6), (1008, 242), 24.5, s, M['wht'], 5.4, .62)); scr(1018.6, 243, 24.6, 1.9, s, p); p += [disc(812, 162.6, 21.3, 1.5, 2, s, K, 6), disc(866, 166.6, 21.6, .9, 1.6, s, K, 6)]
        addp(p, lnC(tree(q), [(912, 213), (1000, 214), (1024, 243)], s, E_, .22, .05, 4))
        for Q in (W1, W2): c = cr(Q, 1, .12); p.append(rim(c + c[:1], 23.5, s, E_, .26))
    # inner ribs behind the skeleton openings
    p.append(xprism(hs([(11.4, 74), (11.4, 30)]), X_(790, 210, 11), X_(806, 210, 11), BD)); p.append(xprism(hs([(10.6, 50), (11.2, 48), (11.2, 28)]), -400, -556, BD))
    q = xprism(hs([(9, 62), (9, 57.6)]), -430, -520, K); p.append(q)
    return J('Hood', [q for q in p if q])
def build_window():                                                                        # cast window frame with bracket arm, clips, inner arch block, teal housing, dark floor
    G, D, K, H, S, E_ = M['gun'], M['gud'], M['blk'], M['drk'], M['stl'], M['bed']; p = []; W = 25.0
    OUT = [(299, 224), (364, 225.6), (370, 231), (553, 232), (601, 175), (686, 175), (709, 201), (709, 292), (680, 339), (670, 343), (366, 343), (352, 334), (311, 277), (308, 264)]
    IN = [(371, 243), (548, 243), (556, 238), (601, 184), (608, 180), (662, 180), (673, 188), (684, 216), (684, 262), (660, 295), (652, 299), (612, 300), (600, 306), (590, 317), (412, 321), (403, 315), (374, 278), (370, 262)]
    for s in (1, -1):
        q = yprism(tri(mx(cr(OUT, 1, .06), W)), min(s * 17.6, s * W), max(s * 17.6, s * W), G); q = cut(q, yprism(tri(mx(cr(IN, 1, .06), W)), -60, 60, G))
        A = [(319, 229), (342, 229), (346, 270), (351, 282), (378, 311), (377, 320), (358, 321), (351, 316), (319, 280)]; B_ = [(355, 240), (366, 240), (368, 262), (366, 265.6), (356, 265)]; C_ = [(660, 314), (687, 277), (704, 274), (706, 288), (679, 317), (663, 318)]
        for Q, d, m in ((A, 2.4, D), (B_, 3.4, K), (C_, 2.2, D), ([(309, 236), (317, 236), (317, 264), (311, 266)], 1.0, S)): q = cut(q, yprism(tri(mx(cr(Q, 1, .1), W)), min(s * (W - d), s * 60), max(s * (W - d), s * 60), m))
        q = bevel(tidy(q), .9, 2, 28); p.append(q)
        for Q in (IN, C_, A): c = cr(Q, 1, .08); p.append(rim(c + c[:1], W, s, S, .26))
        p.append(rim([(300, 226), (309, 264), (353, 333), (367, 341), (668, 341)], W, s, E_, .24)); p.append(rim([(414, 330), (590, 327), (676, 326)], W, s, D, .3))
        for (a, b, c, d) in ((396, 325, 412, 345), (634, 324, 650, 345), (697, 245, 710, 260)):
            q = pl(cr([(a, b), (c, b), (c, d), (a, d)], 1, .14), W + .3, 2.4, .5, K, s, .4); p.append(q); q = pl(cr([(a + 4, b + 4), (c - 3, b + 4), (c - 3, d - 2), (a + 4, d - 2)], 1, .14), W + 1.1, 2.4, .6, M['brs'], s, .4); p.append(q); p.append(pl([(a + 6, b + 7), (c - 5, b + 7), (c - 5, d - 5), (a + 6, d - 5)], W + 1.3, 1, .2, M['gyd'], s, .2))
        # rail between frame and hood
        q = pl([(366, 226), (552, 227), (549, 233), (368, 233)], 23.4, 4, .6, K, s, .3); p.append(q)
        q = yprism(tri(mx([(372, 240), (538, 240), (532, 249), (524, 253), (372, 252)], 18)), min(s * 13, s * 18.4), max(s * 13, s * 18.4), M['ted']); p.append(bevel(q, .5, 1, 28))
    # inner arch block at the mouth
    o = xprism(hs([(7.6, 46.4), (9.6, 44.6), (13.4, 29.4), (19.7, 28.4), (19.7, 14), (16.0, 12), (15.4, -18), (13.0, -44), (9, -47)]), -74, -90, G); o = cut(o, xprism(hs([(4.8, 43.4), (6.0, 41.6), (9.6, 22), (9.6, -30), (7, -46.4)]), -50, -108, H)); o = cut(o, lx(0, 0, [(-40, 0), (-40, 17.4), (-108, 17.4), (-108, 0)], H, 48)); o = cut(o, yprism([(-60, 14.6), (-100, 14.6), (-100, -13.0), (-60, -13.0)], -40, 40, H)); p.append(fin(o, .7)); q = xprism(hs([(9, 30), (19.7, 28.4), (19.7, 14.5), (17, 13.4), (9, 13.4)]), -76, -128, G); q = cut(q, xprism(hs([(9.2, 40), (9.2, 0)]), -60, -140, H)); q = cut2(q, mx([(256, 246), (292, 246), (292, 262), (258, 263)], 19.7), 17.0, D); p.append(fin(q, .7)); q = xprism(hs([(16, -13.6), (19.4, -15), (19.4, -21), (15, -23)]), -76, -128, G); p.append(fin(q, .7))
    for s in (1, -1): p.append(rim([(256, 246), (290, 246), (291, 262), (258, 263), (256, 246)], 19.7, s, E_, .24))
    p.append(xprism(hs([(18.2, 28), (18.2, 14)]), -110, -128, H)); p.append(xprism(hs([(6.4, 50), (6.4, 46)]), -76, -300, K))
    # deep teal housing behind the etched mark
    xa = X_(588, 230, -3); o = ml([(xa + 3, [(9, 54), (12.6, 50), (14, 20), (14, 15)]), (xa - 5, [(12.6, 60), (16.6, 54), (17.4, 14), (17.4, 8)]), (-330, [(12.6, 64), (16.8, 56), (17.4, 12), (17.4, -8)])], M['ted']); p.append(fin(o, .8)); T2 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T2, [(664, 190), (672, 240), (650, 275)], s, M['tel'], .4, .06, 5), lnC(T2, [(676, 240), (640, 266), (606, 268)], s, M['tel'], .3, .06, 5), lnC(T2, [(604, 200), (598, 230), (602, 262)], s, M['tel'], .4, .06, 5))
    # floor, black core behind the frame
    p.append(xprism(hs([(22, -13), (23.6, -14.6), (23.6, -23)]), -92, -330, K)); p.append(xprism(hs([(14.4, 27), (15, 25), (15, -24)]), -329, -572, H)); p.append(xprism(hs([(19, 29.4), (19, 26)]), -328, -562, H)); p.append(xprism(hs([(20, -13.6), (21.4, -15), (21.4, -24)]), -328, -572, K))
    # tinted panes and etched mark
    for s in (1, -1): q = yprism(tri(mx(cr([(368, 240), (550, 240), (603, 181), (664, 179), (686, 214), (686, 264), (660, 298), (612, 303), (590, 320), (412, 324), (372, 280)], 1, .04), 20)), min(s * 19.4, s * 20), max(s * 19.4, s * 20), M['lens']); GPN.append(q)
    HU = [[(612, 197), (635, 197), (646, 224), (643, 228), (632, 228), (627, 219), (619, 219), (615, 228), (604, 228), (601, 223), (612, 197)], [(601, 239), (605, 234), (615, 234), (619, 243.6), (627, 243.6), (631, 234), (643, 234), (646, 238), (636, 264.6), (612, 264.6), (601, 239)]]
    for s in (1, -1):
        for L in HU: GLW.append(rim(L, 18.4, s, M['cya'], .5))
        for a, b in (((605, 205), (611, 205)), ((603, 212), (608, 212)), ((640, 212), (645, 212)), ((604, 250), (609, 250)), ((606, 257), (611, 257)), ((638, 250), (644, 250))): GLW.append(rim([a, b], 18.4, s, M['cya'], .24))
    return J('Window', [q for q in p if q])
def build_shroud():                                                                        # blue lower shroud: hollow slanted mouth, triangular ports, slat panel, chevron plate, diagonal truss, front leg of the guard
    B, BD, K, H, G, S, E_ = M['blu'], M['bld'], M['blk'], M['drk'], M['gun'], M['stl'], M['bed']; p = []
    xs = X_(610, 380, 24); TOP = [(-88, -12.2), (-80, -18), (-55.4, -57.6), (-53.4, -62), (-52.6, -70), (-122, -70)] + mq([(352, 447, 15), (377, 416, 21.5), (590, 411, 22.5)]) + [(xs, CAM.at_y(610, 411.4, 22.5)[1]), (xs, -10)] + mq([(372, 352, 28), (353, 337, 26), (284, 337, 26)])
    TOP[-4] = (xs, CAM.at_y(610, 351, 28)[1])
    o = cut(xprism(LS(), 0, -420, B), yprism(tri(TOP), -60, 60, B), op='INTERSECT'); o = cut(o, xprism(hs([(26.0, -8), (26.0, -27), (17.4, -55.6), (13.0, -60.2)]), 10, -134, H))
    LT = hs([(24.0, -13.4), (28.0, -18.0), (28.0, -27.0), (20.6, -52), (18.0, -70), (16.6, -100), (16.4, -108), (13.0, -112), (13.0, -118)])
    RR = [(xs, CAM.at_y(610, 351, 28)[1]), (xs, CAM.at_y(610, 412, 22.5)[1])] + mq([(616, 413, 22.5), (706, 461, 19.5), (714, 505, 17), (724, 533, 16), (748, 534, 16), (764, 500, 17), (766, 462, 18), (772, 432, 21), (722, 350, 28)])
    o2 = cut(xprism(LT, xs, -470, B), yprism(tri(RR), -60, 60, B), op='INTERSECT')
    T1 = [(285, 408), (302, 379), (305, 379), (331, 407), (330, 409)]; T2_ = [(329, 380), (331, 376), (387, 375), (388, 380), (368, 404), (354, 406)]; T4 = [(614, 385), (616, 379), (623, 377), (708, 376), (711, 381), (697, 422), (691, 424), (615, 395)]; T5 = [(702, 432), (721, 394), (728, 393), (750, 425), (746, 478), (741, 482), (718, 473)]
    for Q in (T1, T2_): o = cut2(o, mx(cr(Q, 1, .1), 23), 9, H)
    for Q, y_ in ((T4, 23.5), (T5, 19.6)): o2 = cut2(o2, mx(cr(Q, 1, .1), y_), 9, H)
    SP = [(397, 401), (409, 375), (494, 373), (496, 377), (482, 401), (478, 403), (399, 405)]; o = cut2(o, mx(cr(SP, 1, .08), 24), 21.0, M['gud'])
    o = join('sh', [fin(o, .8), fin(o2, .8)]); p.append(o); T = tree(o)
    for s in (1, -1):
        for i in range(5): a = pill((406.4 + i * 15.8, 395.6 - i * .5), (412.6 + i * 15.8, 381.4 - i * .5), 4.0); p.append(pl(a, 21.5, 1, .1, H, s, .2)); p.append(rim(a + a[:1], 21.4, s, S, .3)); p.append(disc(406.6 + i * 15.8, 395.8 - i * .5, 21.8, 1.3, 1, s, S, 20))
        c = cr(SP, 1, .08); p.append(lnC(T, c + c[:1], s, K, .5, .1, 4))
        for Q in (T1, T2_, T4, T5): c = cr([(u + .5, v + 1) for u, v in Q], 1, .1); p.append(lnC(T, [(u, v) for u, v in c + c[:1]], s, E_, .34, .07, 4))
        # chevron plate, seam ticks, bolt, marks
        q = pl(cr([(553, 352), (605, 352), (607, 360), (596, 393), (580, 395), (553, 363)], 1, .06), 26.6, 2.4, 1.2, B, s, .5); p.append(drape(q, T, s, 1.2)); p.append(lnC(T, [(551, 352), (551, 364), (579, 397.6), (598, 395.6), (609.6, 361)], s, K, .5, .1, 5))
        for u in (555, 607): p.append(lnC(T, [(u, 353), (u, 360)], s, K, 1.2, .3, 3))
        scr(303, 352.4, 28.1, 4.2, s, p); p.append(txs('HX-676 OVERVOLT', (317, 345.4), (349, 344.8), 28.0, s, M['wht'], 2.6, .8)); p.append(txs('KINETIC SYS.', (317, 351.6), (344, 351), 28.0, s, M['wht'], 2.6, .8))
        addp(p, lnC(T, [(268, 367.6), (400, 364.4), (560, 362)], s, BD, .4, .06, 7), lnC(T, [(610, 364), (716, 361), (766, 432)], s, E_, .36, .07, 5), lnC(T, [(612, 352), (612, 361), (707, 359.6)], s, BD, .4, .06, 4), lnC(T, [(283, 340), (266, 350), (246, 386), (212, 444)], s, E_, .4, .08, 5), lnC(T, [(375, 354), (548, 353)], s, E_, .34, .07, 6), lnC(T, [(610, 353), (718, 352.4)], s, E_, .34, .07, 5), lnC(T, [(724, 353), (772, 430)], s, E_, .34, .07, 4), lnC(T, [(614, 398), (700, 434), (704, 456)], s, E_, .3, .06, 5))
        for i in range(3): p.append(lnC(T, [(224 + i * 20, 448.6 - i * .5), (234 + i * 20, 441 - i * .5)], s, E_, .9, .1, 3))
        q = pl([(286, 336), (352, 336), (355, 339), (283, 340)], 26.4, 5, .5, M['gud'], s, .4); p.append(q)
    # finned insert in the mouth
    for i, y in enumerate((-10.5, -6.3, -2.1, 2.1, 6.3, 10.5)): q = yprism([(-78, -29), (-72, -31), (-61, -53), (-62.4, -58), (-104, -58), (-104, -29)], y - 1.35, y + 1.35, M['gud']); p.append(bevel(q, .5, 1, 28))
    p.append(yprism([(-84, -29), (-67, -55), (-68, -59.4), (-114, -59.4), (-114, -29)], -12.6, 12.6, M['gud'])); p.append(xprism(hs([(23, -16), (23, -22)]), -110, -134, K)); q = xprism(hs([(8.6, -24), (15.6, -54), (13, -59)]), -118, xs, H); p.append(q); q = xprism(hs([(8.4, -24), (8.4, -50)]), xs + 1, X_(748, 430, 10), H); p.append(q); q = xprism(hs([(8.4, -24), (8.4, -88)]), X_(706, 430, 10), X_(748, 430, 10), H); p.append(q)
    # front leg of the guard and the sweep under it
    LA = [(716, 500), (712, 527), (723, 531), (757, 599), (763, 617), (771, 629), (781, 634), (813, 637), (821, 622), (808, 606), (794, 580), (779, 543), (766, 508), (764, 482), (766, 470), (752, 474)]
    LB = [(806, 603), (821, 622), (881, 613), (931, 597), (956, 571), (967, 561), (969, 574), (966, 586), (923, 608), (881, 632), (813, 637), (790, 635)]
    u_ = lambda u, v: .5 if (u < 762 and v > 520) or (v > 612 and u < 775) else .25 if (v > 628 and u < 800) else 0
    o = cq(sil(LA, 16.4, u_), 16.4, 16.4, 3.4, B, r=.8); q = cq(LB, 16.4, 16.4, 3.0, B, r=.8); p += [fin(o, .7), fin(q, .6)]; t_ = join('t', [_dup2(p[-1]), _dup2(p[-2])]); T3 = tree(t_); bpy.data.objects.remove(t_)
    for s in (1, -1):
        addp(p, lnC(T3, [(760, 600), (790, 604), (797, 588)], s, K, .8, .2, 4), lnC(T3, [(757, 520), (775, 566), (794, 600), (800, 622), (814, 634)], s, E_, .36, .07, 6), lnC(T3, [(816, 633), (880, 627.6), (930, 602)], s, E_, .28, .06, 5), lnC(T3, [(933, 594), (934, 606)], s, K, .9, .2, 3), lnC(T3, [(954, 570), (960, 588)], s, K, .9, .2, 3)); q = pl(cr([(768, 474), (774, 466), (780, 470), (781, 480), (773, 504), (765, 499)], 1, .2), 17.2, 2.4, .8, M['gud'], s, .5); p.append(q); q = pl([(783, 556), (799, 588), (795, 591), (782, 566)], 16.8, 1.6, .4, K, s, .3); p.append(q)
        q = pl(cr([(935, 592), (956, 579), (958, 588), (936, 602)], 1, .1), 17.4, 2.4, .7, M['gud'], s, .4); p.append(q)
    return J('Shroud', [q for q in p if q])
def build_under():                                                                         # grey belly rail with slanted ribs and the ribbed hand stop
    G, D, K, R = M['gyg'], M['gud'], M['blk'], M['rub']; p = []
    P = mq([(351, 446.4, 14), (377, 418, 21), (612, 413.4, 22), (704, 461, 19), (709, 506, 6), (664, 508, -8), (606, 465, -8), (561, 441, -6)]); o = cut(xprism(hs([(22.0, -38), (22.0, -44), (17.8, -57.4), (14.0, -61.4), (14.0, -140)]), -110, -400, G), yprism(tri(P), -60, 60, G), op='INTERSECT'); p.append(fin(o, .8)); T = tree(p[-1])
    for s in (1, -1):
        addp(p, lnC(T, [(380, 421), (612, 416), (702, 463), (706, 504)], s, M['stl'], .3, .07, 6), lnC(T, [(370, 440), (384, 424), (560, 420)], s, K, .5, .1, 5))
        for i in range(17): u = 397 + i * 10.4; p.append(lnC(T, [(u, 443.6 - i * .12), (u + 6, 430), (u + 11.4, 422.6 - i * .1)], s, K, 1.7, .25, 3)); p.append(lnC(T, [(u + 4.4, 443.4 - i * .12), (u + 10.4, 430), (u + 15.4, 422.6 - i * .1)], s, D, 1.8, .9, 3))
        q = pl(cr([(562, 440), (580, 420), (608, 420), (642, 438), (636, 460), (606, 462)], 1, .1), 19.0, 3, 1.0, G, s, .6); p.append(q)
        a = pill((588, 446.6), (597, 450.6), 2.2); p.append(pl(a, 19.3, 1, .1, M['drk'], s, .2))
    for i in range(9):                                                                     # stacked ribs that wrap the belly
        a = (610 + i * 9.8, 465 + i * 5.2); b = (640 + i * 7.4, 445 + i * 4.8); a = sil([a], 18.4 - i * .2, lambda u, v: .4)[0]; q = cq([a, (a[0] + 2, a[1] - 5), (b[0], b[1] - 3), (b[0] + 5.4, b[1] - 1), (b[0] + 5.6, b[1] + 3), (a[0] + 8, a[1] + 2), (a[0] + 5, a[1] + 3.4)], 18.6 - i * .2, 18.6 - i * .2, 2.0, R if i % 2 else D, r=.6); p.append(fin(q, .4))
    return J('Under', [q for q in p if q])
def build_cables():                                                                        # braided copper bundles, brass plugs, splice block and bright feed wires
    C, K, R, S2 = M['cab'], M['cad'], M['brs'], M['stl2']; p = []
    for i in range(8):
        d = i * 2.5; w = (15.0, 17.0, 16.0, 18.0, 15.4, 17.6, 16.4, 17.2)[i]; k = (0, 3, 1, 4, 2, 5, 3, 6)[i]; e = 274 + (i * 5 % 8) * 1.9
        p += cab([(675, 324 + d, w), (715, 325.4 + d * 1.02, w), (752, 319 + d * 1.05 + k * .3, w + .4), (786, 300 + d * 1.15, w + .8), (814, 279 + d * 1.25 - k * .4, w + 1), (842, 265 + d * 1.1, w + .8), (868, 264.4 + d * 1.2, w + .4), (898, 274 + d * 1.15, w), (928, 280.6 + d * .85, 16.8), (962, 283.4 + d * .62, 16.8)], 1.3, C, K)
    for i in range(4): p += cab([(832 + i * 3, 283 - i * 2, 15.2 + i % 2), (858, 273.4 + i * 1.5, 16 + i % 2 * .8), (900, 268.6 + i * 1.8, 16.4), (960, 268.8 + i * 1.5, 16.8)], 1.15, C, K)
    for i in range(5): p += cab([(709, 274 + i * 2.8, 16 + i % 2), (724, 277 + i * 2.8, 16.8), (736, 294 + i * 1.8, 17 - i % 2 * .8), (750, 314 + i * .8, 16.4)], 1.2, C, K)
    for i in range(2): p += cab([(744, 332 + i * 3, 16.6), (768, 338 + i * 1.6, 16.8), (796, 341 + i, 17)], 1.0, C, K)
    for i in range(6): p += cab([(364, 250 + i * 4, 15.8 + i % 2), (384, 274 + i * 4.4, 17), (412, 296 + i * 3.8, 17 - i % 2 * .8), (444, 310 + i * 2.4, 16.8), (482, 319 + i * .8, 16.6)], 1.2, C, K)
    FE = [(0, 0), (0, .8), (.04, .9), (.34, .9), (.36, 1.08), (.44, 1.08), (.46, .96), (.8, .96), (.84, .84), (1, .84), (1, 0)]
    for s in (1, -1):
        for A, B, r in (((950, 271, 16.8), (978, 271, 16.8), 3.5), ((952, 289, 16.8), (980, 289, 16.8), 5.0), ((946, 311.6, 16.8), (978, 312, 16.8), 2.9), ((946, 330.4, 16.8), (978, 330.6, 16.8), 2.9)): p.append(fit(A, B, r, FE, R, s))
        for A, B in (((936, 311.4, 16.8), (950, 311.6, 16.8)), ((936, 330.2, 16.8), (950, 330.4, 16.8))): p.append(fit(A, B, 1.7, [(0, 0), (0, .7), (.2, 1), (1, 1), (1, 0)], R, s))
        p.append(fit((790, 339, 17), (828, 331.4, 17), 3.4, [(0, 0), (0, .7), (.3, .8), (.32, 1), (.62, 1), (.64, 1.2), (.94, 1.2), (1, .9), (1, 0)], R, s)); p.append(fit((788, 343, 17), (806, 342, 17), 1.8, [(0, 0), (0, 1), (1, 1), (1, 0)], R, s))
        for L in ([(826, 330, 17), (846, 318, 17.4), (862, 296, 18.6), (880, 286, 19)], [(826, 331, 17.4), (850, 320, 17.6), (890, 313, 17.4), (938, 311, 16.8)], [(826, 333, 17), (852, 324, 17), (892, 315, 17), (938, 312.4, 16.8)], [(826, 334, 17.4), (858, 328, 17.6), (900, 327, 17.4), (938, 329.4, 16.8)], [(826, 335.6, 17), (860, 331.6, 17), (900, 330, 17), (938, 331, 16.8)]): p.append(pipe(L, .62, S2, s, 10))
    return J('Cables', p)
def build_rear():                                                                          # receiver block with steel lip, ejection port and bolt, blue rear housing, lower beam, pivot arm, buffer tube
    B, BD, K, H, G, D, S, E_ = M['blu'], M['bld'], M['blk'], M['drk'], M['gun'], M['gud'], M['stl'], M['bed']; p = []
    X = lambda u: X_(u, 300, 22)
    o = xprism(hs([(14, 29.4), (20.6, 27.6), (23.0, 23.6), (23.0, -15.6), (20.6, -20.6), (14, -21)]), X(990), X(1052), B); p.append(fin(o, 1.0)); T = tree(p[-1]); o = xprism(hs([(14, 30), (20.6, 28), (23.2, 24), (23.2, -16), (20.8, -21), (14, -21.4)]), X(975), X(990) + .3, M['stl']); p.append(fin(o, 1.1)); o = xprism(hs([(20, 27), (21.8, 23), (21.8, -15), (20, -19)]), X(971), X(976), K); p.append(fin(o, .8))
    for s in (1, -1):
        addp(p, lnC(T, [(992, 262), (1044, 263), (1051, 272)], s, E_, .3, .07, 4), lnC(T, [(992, 326), (1040, 327)], s, BD, .3, .06, 4)); p.append(lnC(T, [(987.6, 262), (988, 338)], s, K, .5, .1, 4))
        # own mark: sail split by a bolt, spec lines
        p.append(pl([(1005, 275), (1008, 290), (999, 290)], 23.3, .5, .02, M['wht'], s, .1)); p.append(pl([(1007, 276), (1012, 290), (1009.6, 290)], 23.3, .5, .02, M['wht'], s, .1))
        for i, (a, b) in enumerate(((1010, 1030), (1011, 1030), (1012, 1029), (1013, 1026), (1014, 1024))): p.append(txs('HYLEX-676 OV', (a, 278.4 + i * 3), (b, 278.6 + i * 3), 23.1, s, M['wht'], 1.7, .9))
        p.append(pl(cr([(1041, 296), (1052, 296), (1052, 327), (1042, 325), (1038, 318), (1038, 302)], 1, .12), 23.6, 3, .8, K, s, .4)); p.append(pl(cr([(1044, 299), (1052, 299), (1052, 323), (1044, 322)], 1, .1), 24.3, 3, .7, D, s, .5))
    # rear housing with port
    P = [(1028, 243), (1073, 243), (1104, 273), (1234, 275), (1264, 226), (1278, 233), (1286, 262), (1293, 282), (1302, 302), (1296, 324), (1274, 350), (1028, 350)]; o = cq(P, 19.4, 19.4, 6.0, B, r=1.0); o = widthx(o, [(X_(1230, 300, 19.4), 1), (X_(1300, 300, 19.4), .93)]); PT = [(1052, 284), (1172, 284), (1172, 343), (1052, 343)]; o = cut2(o, mx(PT, 19.4), 13.0, H); RC = [(1245, 268), (1267, 267), (1271, 275), (1257, 315), (1244, 316)]; o = cut2(o, mx(cr(RC, 1, .1), 19.4), 17.4, BD); p.append(fin(o, .8)); T2 = tree(p[-1])
    for s in (1, -1):
        q = pl([(1172, 278), (1190, 293), (1236, 293), (1243, 278), (1243, 326), (1232, 326), (1190, 326), (1172, 341)], 20.6, 2.4, 1.2, B, s, .8); p.append(q); T3 = tree(q); addp(p, lnC(T3, [(1174, 281), (1190, 294.6), (1234, 294.6)], s, E_, .3, .06, 4), lnC(T3, [(1175, 338), (1191, 324.6), (1236, 324.6)], s, E_, .24, .06, 4))
        for i in range(4): p.append(pl([(1196.6, 303 + i * 3.6), (1200, 300 + i * 3.6), (1200, 302.4 + i * 3.6), (1196.6, 305.4 + i * 3.6)], 20.9, .5, .02, M['wht'], s, .1))
        for i, t_ in enumerate(('CHAMBER //', 'DO NOT OBSTRUCT', 'GAS VENT 04', 'HX-676 R')): p.append(txs(t_, (1203, 302 + i * 3.8), (1203 + (14, 24, 21, 16)[i], 302.2 + i * 3.8), 20.8, s, M['wht'], 2.0, .8))
        # bolt carrier in the port
        q = pl([(1058, 290), (1172, 290), (1172, 298), (1058, 298)], 16.4, 4, .8, D, s, .5); p.append(q); q = pl([(1058, 329), (1172, 329), (1172, 340), (1058, 340)], 16.8, 4, .8, D, s, .5); p.append(q); q = pl([(1070, 298), (1146, 297), (1146, 326), (1070, 326)], 14.6, 2, .4, G, s, .5); p.append(q)
        for a, b in (((1072, 291), (1148, 291)), ((1072, 296), (1144, 296)), ((1094, 332), (1146, 331.6))): p.append(rim([a, b], 16.9 if a[1] > 329 else 16.5, s, S, .34))
        q = pl(cr([(1150, 291), (1171, 291), (1171, 338), (1150, 334)], 1, .06), 18.4, 5, 1.0, D, s, .5); p.append(q)
        for i in range(6): p.append(pl([(1156, 299.6 + i * 5), (1168, 299.6 + i * 5), (1168, 302.4 + i * 5), (1156, 302.4 + i * 5)], 19.3, 1.6, .4, S if i % 1 == 0 else K, s, .2))
        q = pl(cr([(1057, 296), (1073, 296), (1075, 316), (1088, 318), (1092, 330), (1090, 342), (1064, 342), (1058, 326)], 1, .08), 19.6, 5, 1.2, D, s, .7); p.append(q); T4 = tree(q); q = pl(cr([(1060, 304), (1072, 304), (1072, 322), (1060, 322)], 1, .1), 20.9, 2, .7, G, s, .4); p.append(q); q = pl(cr([(1069, 330), (1086, 330), (1086, 340), (1070, 340)], 1, .14), 20.9, 2, .7, G, s, .4); p.append(q); addp(p, lnC(T4, [(1058, 298), (1073, 298), (1076, 317), (1089, 320), (1091, 340)], s, S, .34, .08, 4))
        addp(p, lnC(T2, [(1032, 246), (1072, 246), (1102, 276), (1170, 277)], s, E_, .3, .06, 5), lnC(T2, [(1262, 232), (1238, 277)], s, E_, .24, .06, 4), lnC(T2, [(1056, 281), (1170, 281)], s, E_, .24, .06, 4)); c = cr(RC, 1, .1); p.append(lnC(T2, c + c[:1], s, E_, .3, .06, 4)); p.append(lnC(T2, [(1246, 291), (1266, 289)], s, E_, .24, .06, 3))
        # pivot arm and bolt
        q = pl(cr([(1272, 262), (1282, 268), (1290, 282), (1303, 300), (1298, 324), (1288, 328), (1272, 316), (1262, 318), (1270, 290)], 1, .1), 21.4, 4, 1.6, B, s, .9); p.append(q)
        for r, m, h in ((9.6, K, 0), (9.0, D, 1.2), (6.6, K, 1.3), (6.0, S, 2.6), (3.6, D, 2.9), (2.4, K, 3.0)): p.append(disc(1290.6, 304, 21.6 + h, r, 3, s, m, 44))
    # lower beam: long strip over the guard with truss windows
    Q = [(724, 349), (744, 350), (752, 358), (808, 358), (818, 348), (985, 345), (1175, 345), (1284, 343), (1272, 353), (1236, 376), (1225, 387), (1178, 387), (1166, 356), (1106, 357), (1088, 393), (1060, 393), (1037, 353), (891, 356), (872, 371), (850, 394), (795, 398), (773, 432)]
    wf = lambda u: 24 * (1 - .08 * cl((u - 770) / 110) - .06 * cl((u - 880) / 180) - .06 * cl((u - 1060) / 180)); Q = rep(Q, 24, wf)
    o = cq(Q, 24.0, 24.0, 2.4, B, r=1.0); V1 = [(1058, 358), (1096, 357), (1087, 381), (1070, 381)]; V2 = [(1177, 352), (1231, 351), (1230, 359), (1212, 373), (1185, 374), (1178, 366)]
    o = cut2(o, mx(rep(cr(V1, 1, .1), 24, wf), 24), 21.4, BD); o = cut2(o, mx(rep(cr(V2, 1, .1), 24, wf), 24), 8, H); o = widthx(o, [(X_(770, 360, 22), 1.0), (X_(880, 360, 22), .92), (X_(1060, 360, 22), .86), (X_(1240, 360, 22), .8)]); p.append(fin(o, .8)); T5 = tree(p[-1])
    for s in (1, -1):
        for q_ in (V1, V2): c = cr(q_, 1, .1); p.append(lnC(T5, c + c[:1], s, E_, .3, .06, 4))
        addp(p, lnC(T5, [(822, 351), (985, 348.6), (1170, 348.6)], s, E_, .3, .06, 7), lnC(T5, [(856, 378), (850, 390), (800, 394)], s, E_, .24, .06, 4), lnC(T5, [(820, 376), (828, 372), (872, 372)], s, E_, .24, .06, 4))
        h = hit(T5, 823, 383); yy = abs(h[0].y) / (at3(0, 1, 0) - at3(0, 0, 0)).length if h[0] is not None else 23; scr(823, 383, yy, 2.4, s, p)
    p.append(xprism(hs([(18, -22), (19, -24), (19, -31)]), X_(745, 350, 19), X_(818, 350, 19), K)); p.append(cq([(735, 352), (1165, 350), (1165, 354), (1040, 354), (770, 400), (760, 380)], 13, 13, .5, H, r=.4)); p.append(cq([(1172, 348), (1250, 346), (1232, 374), (1180, 376)], 9, 9, .5, D, r=.4))
    # buffer tube and collar
    zc = Zp(1035, 229, 8); p.append(lx(0, zc, [(X_(1000, 229, 8), 0), (X_(1000, 229, 8), 10.6), (X_(1062, 229, 8), 10.6), (X_(1062, 229, 8), 0)], M['gyg'], 56)); p.append(xprism(hs([(7, zc + 11.6), (12, zc + 7), (12, zc - 9)]), X_(1048, 229, 12), X_(1062, 229, 12), B)); p.append(xprism(hs([(7.4, zc + 12.2), (12.4, zc + 7.4), (12.4, zc - 9)]), X_(1058, 229, 12), X_(1064, 229, 12), K)); p.append(xprism(hs([(4, zc + 11.6), (5, zc + 10.6), (5, zc + 8)]), X_(1008, 215, 6), X_(1050, 212, 6), K))
    return J('Rear', [q for q in p if q])
def build_stock():                                                                         # padded cheek rest, butt pad, skeleton leg
    G, D, K, R, S, E_ = M['gyg'], M['gud'], M['blk'], M['rub'], M['stl'], M['bed']; p = []
    o = cq([(1056, 219), (1066, 206.4), (1140, 206.8), (1230, 209.6), (1248, 214), (1264, 227), (1240, 273), (1232, 275), (1103, 274), (1094, 266), (1062, 232)], 16.9, 16.9, 6.0, G, r=1.2); o = widthx(o, [(X_(1290, 330, 16.9), 1), (X_(1318, 330, 16.9), .62)]); p.append(fin(o, 1.0)); T = tree(p[-1])
    TX = [(1080, 232), (1088, 222), (1083, 212), (1228, 215), (1236, 224), (1247, 236), (1236, 263), (1110, 263), (1100, 257)]
    for s in (1, -1):
        c = cr(TX, 1, .1); q = pl(TX, 17.4, 1.4, .5, R, s, .8); p.append(q); p.append(tread([(u * .97 + 1163 * .03, v * .94 + 240 * .06) for u, v in TX], 17.5, s, R, 2.5, .72)); p.append(rim(c + c[:1], 17.0, s, K, .5)); addp(p, lnC(T, [(1066, 230), (1096, 262), (1106, 270), (1230, 271), (1240, 262), (1258, 230)], s, E_, .3, .06, 6))
        q = pl(cr([(1158, 256), (1183, 256), (1184, 268), (1160, 269)], 1, .1), 18.8, 3, .9, K, s, .5); p.append(q); q = pl(cr([(1163, 257), (1181, 257), (1181, 267), (1164, 268)], 1, .1), 19.4, 3, .8, S, s, .5); p.append(q)
    p.append(cq([(1238, 274), (1262, 230), (1276, 236), (1282, 262), (1270, 300), (1240, 300)], 15, 15, 1.4, D, r=.8))
    # butt pad
    o = cq([(1279, 233), (1294, 235), (1306, 247), (1313, 267), (1310, 360), (1305, 440), (1290, 470), (1276, 474), (1262, 474), (1284, 440), (1292, 330), (1296, 285), (1290, 262)], 13.6, 13.6, 5.4, D, r=1.6); p.append(fin(o, 1.0)); T2 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T2, [(1284, 236), (1297, 268), (1300, 300), (1297, 340), (1292, 438), (1272, 472)], s, K, .7, .2, 7), lnC(T2, [(1300, 250), (1308, 270), (1304, 360), (1300, 440)], s, S, .24, .06, 6))
    # skeleton leg
    o = cq([(1276, 346), (1288, 350), (1291, 380), (1287, 452), (1272, 474), (1232, 474), (1220, 465), (1187, 434), (1179, 386), (1226, 386), (1238, 375)], 12.0, 12.0, 4.6, G, r=1.0); PK = [(1222, 391), (1258, 373), (1263, 377), (1261, 442), (1249, 445), (1243, 442)]; o = cut2(o, mx(cr(PK, 1, .1), 12), 7.6, D); p.append(fin(o, .8)); T3 = tree(p[-1])
    for s in (1, -1):
        c = cr(PK, 1, .1); p.append(rim(c + c[:1], 12.1, s, E_, .34)); q = pl([(1240, 378), (1270, 360), (1276, 366), (1274, 440), (1262, 458), (1246, 452), (1238, 446), (1240, 450), (1258, 452), (1267, 440), (1268, 374), (1264, 369)], 13.0, 2, .7, D, s, .4); p.append(q)
        addp(p, lnC(T3, [(1182, 390), (1212, 389), (1212, 417), (1184, 420)], s, K, .5, .1, 4), lnC(T3, [(1212, 388), (1218, 390), (1240, 450), (1238, 470)], s, K, .5, .1, 5), lnC(T3, [(1184, 421), (1212, 418), (1222, 424), (1246, 466)], s, E_, .3, .06, 5), lnC(T3, [(1280, 360), (1279, 440), (1268, 470)], s, K, .5, .1, 5)); p.append(disc(1253, 426, 8.0, 1.4, 1, s, K, 20))
    return J('Stock', [q for q in p if q])
def build_frame():                                                                         # grey grip chassis: trigger bow, pistol grip, thumbhole, magazine well, texture pads, selector
    G, D, K, R, H, S, E_ = M['gyg'], M['gud'], M['blk'], M['rub'], M['drk'], M['stl'], M['bed']; p = []; W = 14.6
    OUT = [(898, 357), (1036, 355), (1056, 390), (1056, 398), (1044, 400), (1043, 420), (1024, 424), (1022, 470), (1024, 490), (1017, 541), (969, 571), (955, 566), (932, 593), (882, 611), (821, 620), (809, 604), (796, 580), (781, 542), (767, 506), (768, 484), (775, 462), (764, 456), (761, 436), (768, 420), (786, 400), (797, 396), (854, 395), (880, 374)]
    TG = [(790, 403), (803, 402), (836, 401), (846, 410), (848, 436), (840, 451), (828, 455), (776, 456), (770, 448), (766, 436), (768, 424), (777, 412)]; GH = [(778, 502), (781, 495), (792, 484), (811, 470), (822, 467), (833, 467), (842, 466), (898, 472), (931, 545), (921, 576), (909, 588), (870, 590), (853, 603), (828, 605), (818, 602), (812, 592), (796, 556), (780, 520)]; TH = [(918, 420), (920, 405), (929, 395), (942, 392), (979, 391), (985, 399), (991, 420), (988, 460), (981, 463), (978, 488), (970, 499), (953, 511), (948, 504), (930, 466), (919, 440)]
    GH = sil(GH, W, lambda u, v: .7 if v > 586 and u > 815 else 0); TH = sil(TH, W, lambda u, v: .8 if u > 960 and v > 395 else 0)
    o = cq(OUT, W, W, 2.8, G, r=1.0)
    for Q in (TG, GH, TH): o = cut(o, yprism(tri(mx(cr(Q, 1, .1), W)), -40, 40, D if Q is TG else G))
    PK = [(975, 540), (978, 533), (1003, 518), (1009, 519), (1009, 537), (984, 556), (976, 556)]; o = cut2(o, mx(cr(PK, 1, .14), W), W - 1.8, D); p.append(fin(o, .9)); T = tree(p[-1])
    for s in (1, -1):
        for Q in (TG, GH, TH): c = cr(Q, 1, .1); p.append(rim(c + c[:1], W - .5, s, E_, .28))
        c = cr(PK, 1, .14); p.append(rim(c + c[:1], W, s, E_, .3)); p.append(disc(848 - 2, 428, W - 1.2, 1, 1, s, K, 12))
        # texture pads
        A = [(874, 446), (891, 420), (900, 415), (914, 412), (917, 422), (918, 440), (922, 456), (916, 462), (879, 459)]; B = [(921, 398), (928, 386), (943, 370), (1026, 369), (1040, 385), (1040, 418), (1032, 420), (1026, 398), (1016, 387), (942, 388), (926, 396)]; C = [(921, 464), (927, 455), (934, 462), (964, 523), (965, 536), (950, 537), (943, 529)]
        for Q, i in ((A, 0), (B, 1), (C, 2)): c = cr(Q, 1, .1); q = pl(c, W + 1.0, 2.0, .7, R, s, .6); p.append(q); p.append(rim(c + c[:1], W + .1, s, K, .5)); gx, gy = sum(u for u, _ in Q) / len(Q), sum(v for _, v in Q) / len(Q); p.append(tread([(u + (gx - u) * (.08 if i != 1 else .012), v + (gy - v) * .08) for u, v in c] if i != 1 else [(944, 373), (1016, 372), (1010, 384), (934, 385)], W + 1.05, s, R, 2.4, .7))
        # selector drum with lever
        for r, m, h in ((5.4, K, .2), (4.4, S, 1.6), (3.4, D, 1.9)): p.append(disc(887, 377.6, W + 1.0 + h, r, 4, s, m, 40))
        q = pl(cr([(888, 372), (912, 371.6), (914, 380), (890, 382)], 1, .2), W + 4.4, 3.4, 1.0, S, s, .5); p.append(q); p += [rim([(898, 374.6 + i * 2.2), (912, 374.4 + i * 2.2)], W + 4.4, s, K, .3) for i in range(3)]
        addp(p, lnC(T, [(904, 361), (1034, 359)], s, E_, .26, .06, 5), lnC(T, [(776, 459), (846, 457), (858, 448), (863, 428), (858, 404)], s, E_, .34, .07, 6), lnC(T, [(845, 457), (905, 464), (916, 470), (948, 540), (966, 541)], s, K, .5, .1, 6), lnC(T, [(964, 522), (1010, 500), (1022, 480)], s, E_, .3, .06, 5), lnC(T, [(970, 528), (970, 566)], s, K, .4, .1, 4))
        # magazine catch
        q = pl(cr([(1024, 424), (1049, 421), (1050, 466), (1046, 474), (1026, 484), (1022, 478)], 1, .06), W + .6, 4, .8, K, s, .5); p.append(q); q = pl(cr([(1026, 426), (1040, 424), (1047, 432), (1047, 462), (1040, 468), (1027, 466)], 1, .1), W + 1.8, 3, 1.0, D, s, .6); p.append(q); q = pl(cr([(1025, 470), (1036, 468), (1042, 474), (1030, 482)], 1, .16), W + 1.8, 3, 1.0, D, s, .6); p.append(q)
        for i in range(6): p.append(pl([(1038.6, 432.6 + i * 5), (1047, 431.8 + i * 5), (1047, 434.2 + i * 5), (1038.6, 435 + i * 5)], W + 2.6, 1.4, .4, S, s, .2))
        q = pl(cr([(1042, 398), (1092, 392), (1092, 398), (1058, 402), (1056, 420), (1044, 420)], 1, .05), W + .4, 3, .8, D, s, .5); p.append(q)
    p.append(cq([(838, 402), (850, 402), (866, 412), (866, 440), (852, 454), (834, 455)], 12, 12, .6, H, r=.6))
    # palm swell inside the thumbhole
    PS = [(1004, 386), (1037, 386), (1045, 400), (1043, 470), (1032, 506), (985, 533), (966, 533), (976, 520), (1002, 506), (1012, 490), (1016, 467), (1025, 461), (1027, 420), (1019, 399)]; o = cq(PS, 12.2, 12.2, 3.6, M['chr'], r=.8); p.append(fin(o, 1.0)); T4 = tree(p[-1])
    for s in (1, -1): addp(p, lnC(T4, [(1032, 420), (1030, 458)], s, E_, .34, .07, 4), lnC(T4, [(1026, 470), (1020, 494), (1006, 512)], s, K, .5, .1, 5))
    # pistol grip: slim rounded handle with stippled skin
    ROWS = [((a[0] + 4, a[1]), b, w) for a, b, w in [((834, 464), (902, 468), 10.6), ((840, 474), (903, 474), 11.2), ((843, 484), (903, 484), 11.6), ((846, 496), (902, 494), 11.8), ((852, 506), (908, 504), 11.6), ((857, 520), (918, 516), 12.0), ((865, 536), (929, 534), 12.4), ((871, 550), (931, 548), 12.6), ((874, 564), (927, 564), 12.6), ((873, 578), (921, 578), 12.6), ((872, 592), (912, 592), 12.2)]]; o = slab_free(ROWS, 2.7, M['rub'], n=48, sub=3); p.append(o); T5 = tree(o)
    U1 = [(847, 484), (858, 480), (894, 480), (898, 484), (892, 496), (876, 502), (854, 502)]; U2 = [(858, 516), (890, 508), (914, 516), (925, 545), (916, 566), (906, 572), (876, 574), (876, 556)]
    p += pips(T5, U1, 3.1, .5, M['rub'], 5); p += pips(T5, U2, 3.1, .5, M['rub'], 6)
    for s in (1, -1): addp(p, lnC(T5, [(844, 474), (896, 474), (901, 482), (893, 497), (878, 505), (852, 508)], s, K, .5, .12, 5), lnC(T5, [(890, 505), (916, 513), (928, 545), (918, 572), (906, 579), (874, 577)], s, K, .5, .12, 5), lnC(T5, [(878, 503), (856, 505)], s, E_, .4, .3, 4))
    # textured cheek plate behind the magazine, hinge pin, lower latch
    PL = [(1108, 359), (1161, 359), (1167, 376), (1181, 430), (1179, 450), (1172, 454), (1163, 438), (1096, 399), (1095, 391)]; o = cq(PL, 15.2, 15.2, 2.0, D, r=1.0); p.append(fin(o, .7)); T6 = tree(p[-1])
    for s in (1, -1):
        TP = [(1109, 372), (1126, 362), (1127, 373), (1152, 373), (1160, 428), (1100, 394)]; q = pl(TP, 16.0, 1.6, .5, R, s, .6); p.append(q); p.append(tread([(u + (1130 - u) * .06, v + (388 - v) * .06) for u, v in TP], 16.05, s, R, 2.4, .7)); p.append(pl([(1126, 360), (1154, 360), (1154, 371), (1128, 371)], 15.9, 1.4, .4, K, s, .4)); addp(p, lnC(T6, [(1156, 361), (1163, 430)], s, K, .5, .1, 4), lnC(T6, [(1098, 398), (1162, 435)], s, E_, .3, .06, 4)); scr(1172, 422, 15.4, 3.4, s, p)
    o = cq([(1156, 440), (1176, 452), (1178, 474), (1170, 477), (1157, 474)], 10, 10, 1.6, K, r=.8); p.append(fin(o, .6)); p.append(cq([(1050, 392), (1164, 356), (1184, 388), (1184, 430), (1168, 436), (1096, 397), (1060, 402)], 11.6, 11.6, .6, H, r=.6))
    return J('Frame', [q for q in p if q])
def build_trigger():
    P = [(822, 396), (842, 396), (846, 420), (842, 450), (806, 451), (803, 449), (806, 440), (809, 428), (809, 416), (804, 402)]; P = sil(P, 4.4, lambda u, v: .8 if u < 812 else 0); o = cq(cr(P, 1, .14), 4.4, 4.4, 1.3, M['chr'], r=.9); p = [soft(o, .7, 24)]; T = tree(p[0])
    for s in (1, -1): addp(p, lnC(T, [(815, 404), (820, 422), (818, 438), (813, 449)], s, M['stl'], .34, .06, 5)); p += [disc(824, 412, 4.5, 1.6, 1, s, M['drk'], 24), disc(826, 439, 4.5, 1.7, 1, s, M['drk'], 24), disc(833, 423, 4.5, .9, 1, s, M['drk'], 16)]
    return J('Trigger', [q for q in p if q])
def build_mag():                                                                           # blue box magazine: ribbed truss face, lower collar, polymer foot, feed lips
    B, BD, K, G, S, E_ = M['blu'], M['bld'], M['blk'], M['gyg'], M['stl'], M['bed']; p = []; W = 11.2
    P = [(1062, 392), (1092, 391), (1158, 432), (1156, 462), (1150, 500), (1132, 622), (1012, 598), (1021, 548), (1032, 500), (1052, 440)]; o = cq(P, W, W, 4.4, B, r=.9)
    P1 = [(1064, 413), (1099, 415), (1136, 432), (1140, 440), (1100, 468), (1064, 462)]; P2 = [(1095, 500), (1128, 461), (1139, 462), (1130, 549), (1121, 552), (1096, 509)]; P3 = [(1056, 505), (1082, 508), (1112, 562), (1105, 584), (1062, 578), (1048, 549)]
    for Q in (P1, P2, P3): o = cut2(o, mx(cr(Q, 1, .08), W), W - 1.5, BD)
    p.append(fin(o, .7)); T = tree(p[-1])
    for s in (1, -1):
        for Q in (P1, P2, P3): c = cr(Q, 1, .08); p.append(rim(c + c[:1], W, s, E_, .34)); gx, gy = sum(u for u, _ in Q) / len(Q), sum(v for _, v in Q) / len(Q); q = pl([(u + (gx - u) * .16, v + (gy - v) * .16) for u, v in c], W - .7, 1, .4, B, s, .5); p.append(q)
        addp(p, lnC(T, [(1066, 470), (1094, 472), (1140, 446), (1150, 444)], s, E_, .3, .06, 5), lnC(T, [(1086, 503), (1096, 478)], s, E_, .24, .06, 3), lnC(T, [(1054, 440), (1036, 500), (1024, 548)], s, E_, .3, .06, 5), lnC(T, [(1150, 440), (1146, 500), (1130, 600)], s, E_, .24, .06, 5))
    # collar and foot
    Q = [(1012, 549), (1042, 553), (1050, 578), (1060, 588), (1106, 592), (1118, 582), (1138, 586), (1127, 648), (1112, 640), (1108, 626), (1056, 614), (1048, 621), (1002, 611)]
    for s in (1, -1): q = pl(cr(Q, 1, .05), W + 1.2, 3, 1.1, B, s, .7); p.append(q); Tq = tree(q); addp(p, lnC(Tq, [(1014, 552), (1041, 556), (1049, 580), (1060, 591), (1106, 595)], s, E_, .32, .07, 5)); p.append(txs('HX-676 // 30', (1057, 599.6), (1106, 610.4), W + 1.2, s, M['wht'], 6, .72)); p.append(pl(pill((1040, 584), (1046, 581), 1.7), W + 1.5, 1, .2, K, s, .2)); p.append(lnC(Tq, [(1121, 598), (1125, 610)], s, K, .8, .1, 3))
    o = cq([(1002, 609), (1048, 619), (1056, 612), (1108, 624), (1112, 639), (1130, 647), (1128, 656), (1112, 652), (1003, 619.6)], W + 1.4, W + 1.4, 1.8, G, r=.9); p.append(fin(o, .6)); p.append(cq([(1006, 598), (1130, 622), (1127, 646), (1112, 638), (1108, 623), (1056, 611), (1048, 618), (1004, 609)], W - .6, W - .6, .6, K, r=.6)); o = cq([(1064, 386), (1092, 386), (1094, 396), (1062, 396)], 8, 8, 1, S, r=.6); p.append(o)
    return J('Mag', [q for q in p if q])
def build_sight():                                                                         # low flip-up rear sight on a short rail, notch lined up with the crest channel
    D, G, K, S = M['gud'], M['gun'], M['blk'], M['stl']; p = []; zs = 87.6
    o = xprism(hs([(7.6, 76.6), (8.6, 75.4), (8.6, 72), (7, 70), (7, 62)]), X_(852, 160, 8), X_(946, 160, 8), D); p.append(fin(o, .5)); T = tree(p[-1])
    for i in range(7): x = X_(872 + i * 8, 160, 8); p.append(xprism(hs([(7.0, 78.2), (7.8, 77.4), (7.8, 75)]), x, x - 5.0, G))
    o = cq([(917, 150), (921, 138), (929, 128.4), (946, 129), (951, 143), (957, 160), (956, 170), (950, 173), (926, 173), (919, 165)], 10.5, 10.5, 1.4, G, r=.9); x0, x1 = -420, -540; o = cut(o, xprism([(-4.2, 84.4), (4.2, 84.4), (4.2, 110), (-4.2, 110)], x0, x1, K)); p.append(fin(o, .5)); T2 = tree(p[-1])
    q = cq([(849, 141), (893, 142), (893, 162), (849, 162)], 8.4, 8.4, 1.2, D, r=.6); q = cut(q, xprism([(-5.2, 82.6), (5.2, 82.6), (5.2, 110), (-5.2, 110)], -400, -560, K)); p.append(fin(q, .5))
    q = cq([(892, 145), (898, 132), (903, 130), (919, 131), (921, 138), (919, 149), (896, 149)], 10.2, 10.2, 1.2, D, r=.8); q = cut(q, xprism([(-6.4, 60), (6.4, 60), (6.4, 110), (-6.4, 110)], x0, x1, K)); p.append(fin(q, .5))
    for s in (1, -1):
        p += [disc(913, 137.4, 10.7, 2.2, 2, s, K, 28), disc(913, 137.4, 11.2, 1.5, 2, s, S, 6), disc(946.6, 159, 10.9, 3.4, 2, s, K, 32), disc(946.6, 159, 11.4, 2.8, 2, s, D, 32)]; q = pl(cr([(921, 161), (934, 161), (935, 174), (922, 174)], 1, .12), 11.6, 3, .8, S, s, .4); p.append(q); p.append(disc(928, 166.6, 11.8, 1.3, 1, s, K, 20)); addp(p, lnC(T2, [(922, 140), (930, 130.4), (945, 131), (955, 162)], s, S, .28, .06, 5))
    # aperture leaf and glowing front bead riding in the crest channel
    x = X_(934, 140, 0); q = xprism([(-4.4, 82), (4.4, 82), (4.4, 90), (-4.4, 90)], x + .8, x - .8, K); q = cut(q, lx(0, zs, [(x + 5, 0), (x + 5, 1.7), (x - 5, 1.7), (x - 5, 0)], K, 28)); p.append(q); xf = -368; p.append(xprism(hs([(.7, zs - .7), (1.4, 82.0)]), xf, xf - 5, K)); GLW.append(lx(0, zs, [(xf - 1, 0), (xf - 1, .75), (xf - 5.2, .75), (xf - 5.2, 0)], M['cya'], 20)); OPX['x'] = x; OPX['c'] = (0, zs)
    return J('Sight', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('hyx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#66788a', '#5c6d7e', {'metal': 0.4, 'rough': 0.42, 'wear': '#aebac6', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.35, 'patch': 0.04, 'pits': 0.05}), ('bld', '#56677a', '#4d5d6e', {'metal': 0.35, 'rough': 0.48, 'wear': '#93a1af', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.4}), ('gun', '#7a7872', '#6d6b65', {'metal': 0.65, 'rough': 0.42, 'wear': '#b3b1aa', 'edge': 0.7, 'scratch': 0.45, 'dirt': 0.45}), ('gud', '#4b4a48', '#41403e', {'metal': 0.5, 'rough': 0.48, 'wear': '#8b8985', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.4}), ('gyg', '#625f56', '#55524a', {'metal': 0.45, 'rough': 0.5, 'wear': '#97948a', 'edge': 0.6, 'scratch': 0.4, 'dirt': 0.45}), ('gyd', '#504f4a', '#474641', {'metal': 0.5, 'rough': 0.45, 'wear': '#8a8d92', 'edge': 0.6}), ('muz', '#8d8c8a', '#7a7978', {'metal': 0.85, 'rough': 0.34, 'wear': '#bcbab6', 'edge': 0.7, 'scratch': 0.45, 'dirt': 0.4}), ('tub', '#9fb0b0', '#889b9c', {'metal': 0.8, 'rough': 0.3, 'wear': '#c8d6d6', 'edge': 0.4, 'scratch': 0.3, 'dirt': 0.3}), ('chr', '#333438', '#2b2c30', {'metal': 0.45, 'rough': 0.42, 'wear': '#74777e', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('rub', '#4c4e50', '#424446', {'metal': 0.05, 'rough': 0.66, 'wear': '#808383', 'edge': 0.3, 'patch': 0, 'pits': 0}), ('blk', '#1f2022', '#191a1c', {'metal': 0.3, 'rough': 0.5, 'wear': '#46484d', 'edge': 0.5}), ('cab', '#9c6b50', '#835740', {'metal': 0.75, 'rough': 0.36, 'wear': '#e0a47e', 'edge': 0.8, 'scratch': 0.1, 'dirt': 0.3, 'patch': 0, 'pits': 0}), ('cad', '#3a1f14', '#2e180f', {'metal': 0.4, 'rough': 0.6, 'patch': 0, 'pits': 0}), ('brs', '#c09a58', '#a68446', {'metal': 0.85, 'rough': 0.3, 'wear': '#ead29a', 'edge': 0.7, 'scratch': 0.3, 'dirt': 0.3, 'patch': 0}), ('ted', '#0b3034', '#08262a', {'metal': 0.2, 'rough': 0.4, 'wear': '#2d6d72', 'edge': 0.4, 'patch': 0, 'pits': 0}), ('tel', '#2f8a90', '#287a80', {'metal': 0.1, 'rough': 0.35, 'patch': 0, 'pits': 0}), ('tea', '#1f7f8c', '#1a6d79', {'metal': 0.1, 'rough': 0.25, 'patch': 0, 'pits': 0}), ('drk', '#0c0c0d', '#090a0a', {'metal': 0, 'rough': 0.9, 'wear': '#1c1c1d', 'edge': 0.2}), ('stl', '#9b9a96', '#8d8c87', {'metal': 0.8, 'rough': 0.32, 'wear': '#c9c8c2', 'edge': 0.5, 'scratch': 0.35, 'dirt': 0.3}), ('stl2', '#c4c4c2', '#b4b4b2', {'metal': 0.85, 'rough': 0.28, 'wear': '#eceae6'}), ('wht', '#d5dbe0', '#cbd1d7', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('bed', '#93a1af', '#8794a2', {'metal': 0.5, 'rough': 0.42, 'dirt': 0.15}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100000 + i, **k)
    energy('cya', '#5ffff4', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('hyx_frs_gls', '#7fe6e6', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO)]
    for n, f in (('Barrel', build_barrel), ('Hood', build_hood), ('Window', build_window), ('Shroud', build_shroud), ('Under', build_under), ('Cables', build_cables), ('Rear', build_rear), ('Stock', build_stock), ('Frame', build_frame), ('Trigger', build_trigger), ('Mag', build_mag), ('Sight', build_sight)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 886, 510); pr('TRIG', 816, 428); pr('FORE', 520, 440); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'HYLEX-676', {}, {'Trigger': at3(Xp(836, 400), 0, Zp(836, 400)), 'Mag': at3(Xp(1080, 392), 0, Zp(1080, 392))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
