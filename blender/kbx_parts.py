import os
# KABLEW drum grenade launcher (game id kbl, build id kbx). Traced through the photo camera (refcam/kbx_vp.py) on Rare Grade/Kablew.jpg. Maker words and marks are our own.
# Moving: Drum (with GlowCyanDrum and OpticFrostDrum), Trigger. Glow: GlowCyan (vents, range plate, status lights); glass: OpticGlass (range plate).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'kbx_vp.py'\""))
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
def lnC(T, path, s, *a, **k):                                                               # far side = exact mirror of the near stroke (three-sided strokes are not symmetric, ribs went flat there)
    q = _ln0(T, path, 1, *a, **k)
    if q is None or s > 0: return q
    for v in q.data.vertices: v.co.y = -v.co.y
    q.data.flip_normals(); return q
ZD, GDG, FRD = -28.0, [], []                                                                # drum axis height, glow and glass that leave with the drum
def cp(u, v, R, zc=0.0):                                                                    # photo point on the near skin of a cylinder along the bore -> (x, y, z)
    f = lambda y: CAM.at_y(u, v, y); best = None
    for i in range(400):
        y = R - i * R / 400; x, z = f(y)[:2]; e = abs(math.hypot(y, z - zc) - R)
        if best is None or e < best[0]: best = (e, x, y, z)
        if best[0] < .06 and e > best[0]: break
    return best[1:]
def arc(x, R, a0, a1, m, r=.6, zc=ZD, n=14): return mat(tube_path('arc', [at3(x, R * math.cos(math.radians(a0 + (a1 - a0) * i / n)), zc + R * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)], r, m, 8), m)
def seg(x0, x1, r0, r1, a0, a1, m, n=10):                                                   # curved plate: slice of a tube, angles from the near side up
    P = [(r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), ZD + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)] + [(r0 * math.cos(math.radians(a1 + (a0 - a1) * i / n)), ZD + r0 * math.sin(math.radians(a1 + (a0 - a1) * i / n))) for i in range(n + 1)]
    return xprism(P, x0, x1, m)
def build_barrel():                                                                         # wide launch tube: chamfered lip, ring groove, circuit engraving, four lit vents, side rails
    B, BD, K, H, G, D, S_, E_, GY = M['blu'], M['bld'], M['blk'], M['drk'], M['gun'], M['gud'], M['stl'], M['bed'], M['eng']; p = []; R = 27.2
    o = lx(0, 0, [(.5, 18.7), (.5, 21.6), (-.2, 22.2), (-5.0, 27.0), (-5.6, R), (-18.6, R), (-19.0, R - .6), (-19.7, R - .6), (-20.1, R), (-236, R), (-238, 25), (-238, 23), (-66, 23), (-66, 18.2), (-1, 18.2), (.5, 18.7)], B, 112)
    V4 = [((391, 291), (410, 288.6)), ((434.5, 287.4), (453.5, 285)), ((477.5, 284.4), (495.5, 281.8)), ((525, 280.6), (541, 278.4))]; VQ = []
    for a, b in V4: VQ.append([cp(u, v, R) for u, v in pill(a, b, 6.2)])
    for Q in VQ: o = cut2(o, [(x, z) for x, y, z in Q], 11, BD)
    p.append(fin(o, .5)); T = tree(p[0]); p.append(lx(0, 0, [(-3.0, 18.4), (-3.0, 17.7), (-62, 17.7), (-62, 18.4), (-3.0, 18.4)], H, 72)); p.append(lx(0, 0, [(-60, 0), (-60, 18.4), (-64, 18.4), (-64, 0)], H, 48)); p.append(lx(0, 0, [(-66, 0), (-66, 20.6), (-236, 20.6), (-236, 0)], H, 48)); p.append(lx(0, 0, [(-90, 19), (-90, 21.4), (-228, 21.4), (-228, 19)], M['smk'], 64))
    for Q in VQ:
        n = len(Q); top = sorted(Q, key=lambda q: -q[2])[:n // 2]; top = sorted(top, key=lambda q: -q[0]); L = [(x, z - 1.3) for x, y, z in top]
        for s in (1, -1): GLW.append(one([(x, s * math.sqrt(max(1, 23.6 ** 2 - z * z)), z) for x, z in L], .75, M['cya'], 8))
    CI = [[(240, 332), (330, 324.2), (391, 319.6)], [(148, 287), (182, 298), (210, 316), (234, 332), (240, 332)], [(195, 284), (170, 308), (199, 325), (224, 347), (235, 333)], [(196, 284.6), (206, 294), (214, 310), (238, 326), (246, 315)], [(171, 314), (190, 326), (216, 347), (238, 364)], [(171, 333), (194, 349), (216, 347)], [(173, 373), (196, 349)], [(180, 386), (218, 351)], [(246, 327), (254, 315), (275, 327)], [(227, 354), (243, 335), (274, 362)], [(265, 356), (281, 336), (305, 358)], [(236, 352), (250, 365)], [(210, 391), (216, 376), (230, 370), (300, 365), (392, 354.6)]]
    for s in (1, -1):
        for L in CI: p.append(lnC(T, L, s, GY, .34, .05, 6))
        for i, t_ in enumerate(('TUBE ASSY 40-V', 'ROTARY FEED ONLY', 'DO NOT BLOCK VENTS')): p.append(txs(t_, (355, 343.4 + i * 3.4), (355 + (26, 31, 29)[i], 341.4 + i * 3.4), 26.9 - i * .1, s, M['wht'], 1.7, .9))
        q = pl([(395, 322.6), (400, 320), (530, 309.4), (532, 312), (532, 339), (529, 341), (398, 353), (395, 350)], 29.6, 5, .8, D, s, .5); p.append(q)
        for a, b in ((397, 423.4), (431.6, 440.4), (449.4, 458.6), (466.4, 474.8), (483, 491.4), (500, 530.6)): f = lambda u: (320.6 - (u - 398) * .0818, 351.6 - (u - 398) * .0855); q = pl([(a, f(a)[0] - .4), (b, f(b)[0] - .4), (b, f(b)[1] + .2), (a, f(a)[1] + .2)], 32.4, 4, 1.3, D, s, .5); p.append(q); p.append(rim([(a + 1, f(a)[0] + 1.6), (b - 1, f(b)[0] + 1.4)], 32.0, s, G, .3))
        for u, v in ((411.4, 336.4), (517, 327)): scr(u, v, 32.4, 3.1, s, p)
    return J('Barrel', [q for q in p if q])
def teeth(us, v, hw, z0, z1, m, w=.52):                                                     # rail teeth between photo columns
    out = []; X = [X_(u, v, hw) for u in us]
    for i in range(len(X) - 1): d = X[i] - X[i + 1]; out.append(bevel(xprism(hs([(hw - 1.7, z1), (hw, z1 - 1.8), (hw, z0 + .4), (hw - .8, z0)]), X[i], X[i] - d * w, m), .3, 1, 30))
    return out
def build_rail():                                                                           # long top rail, front frame block, strap, bar over the drum
    G, D, K, S_, H = M['gun'], M['gud'], M['blk'], M['stl'], M['drk']; p = []
    o = xprism(hs([(5.2, 35.0), (7.6, 33.4), (7.6, 30.4), (6.0, 28.6), (6.0, 24)]), X_(271, 262, 7), -192, D); p.append(fin(o, .4)); xf = X_(271, 262, 7); o = ml([(xf + .2, [(4.6, 33.0), (6.4, 31.6), (6.4, 28.4), (5, 27.4)]), (xf - 4, [(5.0, 37.0), (7.6, 34.6), (7.6, 29.0), (6, 27.4)]), (xf - 9, [(5.6, 38.0), (7.6, 36.2), (7.6, 29.0), (6, 27.4)])], D); p.append(fin(o, .4))
    p += teeth([288 + 17.35 * i for i in range(12)], 254, 7.6, 33.6, 38.0, D); p.append(xprism(hs([(5.6, 38), (7.6, 36.2), (7.6, 33), (6, 32)]), X_(474, 250, 7.6), X_(494, 248, 7.6), D))
    p.append(xprism(hs([(5.2, 33.8), (5.2, 24.6)]), xf - 3, -190, K))
    # frame block climbing to the bridge
    P = mq([(496, 266, 10), (496, 249, 10), (510, 244, 10), (533, 228, 9), (556, 226.6, 9), (574, 227, 9)]); P += [(-245.5, P[-1][1]), (-245.5, 18), (P[0][0], 18)]; o = xprism(hs([(6.6, 50), (9.4, 44.6), (10.6, 40), (10.6, 20), (8, 14)]), -180, -250, G); o = cut(o, yprism(tri(P), -40, 40, G), op='INTERSECT'); p.append(fin(o, .8)); T = tree(p[-1])
    for s in (1, -1): p.append(lnC(T, [(498, 249.6), (511, 245), (533, 229.4), (551, 228)], s, S_, .4, .08, 5)); p.append(lnC(T, [(554.6, 230), (554.6, 262)], s, K, .7, .1, 5))
    o = xprism(hs([(8.6, 45.6), (12.0, 43.6), (26.0, 27.0), (31.6, 21.0), (31.6, 9.6), (27, 7)]), -240.6, -247.4, G); o = cut(o, lx(0, 0, [(-200, 0), (-200, 26.6), (-260, 26.6), (-260, 0)], H, 64)); p.append(fin(o, .9))
    # bar over the drum and its rear shoe
    o = xprism(hs([(5.6, 46.2), (7.6, 44.6), (7.6, 41.4), (6.4, 40.0)]), -244, -392, G); p.append(fin(o, .7)); p.append(xprism(hs([(5.0, 41.6), (5.0, 39.4)]), X_(660, 236, 5), X_(718, 238, 5), K)); T = tree(o if o.name in bpy.data.objects else p[-2])
    for s in (1, -1): p.append(rim([(600, 227), (742, 221.4)], 7.0, s, S_, .3))
    P = mq([(753, 219, 13), (776, 210.6, 13), (806, 207.6, 13), (816, 200.6, 9), (858, 199.8, 9), (853, 212, 13), (836, 233.6, 15), (757, 237, 15)]); o = xprism(hs([(8, 49.5), (11.4, 46.4), (15.6, 41.0), (16.6, 36), (16.6, 24)]), -340, -470, G); o = cut(o, yprism(tri(P), -40, 40, G), op='INTERSECT'); p.append(fin(o, .9)); T = tree(p[-1])
    for s in (1, -1): p.append(lnC(T, [(814, 234), (834, 219), (843, 203)], s, S_, .45, .08, 5)); p.append(lnC(T, [(758, 235), (757, 222)], s, K, .6, .1, 3)); p.append(lnC(T, [(778, 217), (830, 215)], s, S_, .26, .05, 4))
    # rear rail on the receiver
    p.append(xprism(hs([(5.0, 48.6), (6.6, 47.6), (6.6, 45.8), (5.6, 44.6)]), X_(856, 204, 6.6), X_(996, 203, 6.6), K)); p += teeth([858 + 11.35 * i for i in range(12)] + [994], 199, 6.6, 47.4, 51.8, D, .56)
    return J('Rail', [q for q in p if q])
def build_housing():                                                                        # blue front frame round the tube: swept leg, selector, hatch patch
    B, BD, K, H, G, D, S_, E_, W_ = M['blu'], M['bld'], M['blk'], M['drk'], M['gun'], M['gud'], M['stl'], M['bed'], M['wht']; p = []; XR = -247.0
    SEC = hs([(6, 33), (17, 27.6), (27.6, 20.4), (31.0, 12.0), (31.4, 2), (31.4, -13), (29.6, -19), (22.5, -34), (15.6, -52), (11.6, -78), (10.4, -99), (9.4, -112)])
    U = mq([(531, 349, 31), (531.6, 313, 31), (536, 298, 29), (545, 293, 27.4)]) + [(-226, 30), (XR, 30), (XR, -22), (-205, -14)]
    Lw = mq([(447, 357.4, 29), (531, 348.6, 31.4)]) + [(-226, 6), (XR, 6), (XR, -84)] + mq([(566, 486, 11), (556, 499, 10), (545, 512, 10), (533, 517.6, 10), (524, 490, 11), (515, 462, 12), (506, 440, 13.4), (497, 416, 16), (489, 402, 19), (472, 388, 23), (457, 376, 27)])
    a = cut(xprism(SEC, -190, -260, B), yprism(tri(U), -60, 60, B), op='INTERSECT'); b = cut(xprism(SEC, -140, -260, B), yprism(tri(Lw), -60, 60, B), op='INTERSECT'); C = lx(0, 0, [(-100, 0), (-100, 26.4), (-262, 26.4), (-262, 0)], H, 96); a = cut(a, C); b = cut(b, lx(0, 0, [(-100, 0), (-100, 26.4), (-262, 26.4), (-262, 0)], H, 96))
    SL = [(491, 358), (525, 355), (528, 358), (528, 372), (525, 375.4), (493, 377.6), (490, 374)]; b = cut2(b, mx(cr(SL, 1, .12), 30), 27.4, K)
    p += [fin(a, .9), fin(b, .9)]; T = tree(join('t', [_dup2(p[0]), _dup2(p[1])])); bpy.data.objects.remove(bpy.data.objects['t']) if 't' in bpy.data.objects else None
    for s in (1, -1):
        addp(p, lnC(T, [(470, 384.6), (522, 381), (533, 385), (541, 397), (553, 432), (564, 468), (571, 476)], s, K, .7, .12, 7), lnC(T, [(449, 358.6), (490, 354.6), (530, 350.4)], s, E_, .32, .06, 5), lnC(T, [(472, 387), (490, 401), (498, 416), (508, 442), (533, 515)], s, E_, .3, .06, 7), lnC(T, [(533, 350), (532.6, 313), (537, 299), (546, 293.6), (580, 291.6)], s, E_, .34, .07, 6), lnC(T, [(531, 349.6), (582, 344.6)], s, K, .5, .1, 5))
        q = pl(cr([(510, 358), (523, 356.6), (526, 359), (526, 371), (523, 373.6), (510, 374.6)], 1, .1), 31.6, 5, 1.1, B, s, .6); p.append(q); p.append(rim([(511, 358.8), (524, 357.4)], 31.4, s, E_, .34)); q = pl([(493, 360), (509, 358.6), (509, 374.6), (493, 375.6)], 29.0, 2, .5, BD, s, .4); p.append(q)
        p.append(txs('SAFE', (491, 354.6), (499, 353.9), 30.9, s, W_, 2.6, .85)); p.append(txs('ARM', (516, 352.6), (523, 352), 31.2, s, W_, 2.6, .85))
        for i in range(9):
            u0 = 545 + i * 3.4; a, b = (u0, 314.6), (u0 + 13, 333.4); cl_ = lambda q, w: (q[0], q[1]); ta = max(0, (549.4 - a[0]) / 13); tb = min(1, (573 - a[0]) / 13)
            if tb > ta + .1: p.append(lnC(T, [(a[0] + 13 * ta, a[1] + 18.8 * ta - .08 * (a[0] - 549)), (a[0] + 13 * tb, a[1] + 18.8 * tb - .08 * (a[0] - 549))], s, W_, .22, .05, 3))
        p.append(lnC(T, [(548.6, 315), (573.6, 312.8), (573.6, 331), (549.6, 333.4), (548.6, 315)], s, W_, .34, .05, 5))
    # dark inner frame web and the two feet
    q = yprism(tri(mq([(449, 401, -10), (503, 507, -10), (540, 517, -10), (530, 470, -10), (510, 408, -10)])), -10, 10, K); p.append(fin(q, .8)); o = cq([(486, 404), (500, 420), (520, 474), (536, 514), (556, 498), (572, 470), (574, 380)], 7.4, 7.4, 1.2, K, r=.6); p.append(fin(o, .5)); o = cq([(536, 510), (538, 519), (528, 529.6), (518, 526), (512, 519), (515, 508)], 8.4, 8.4, 1.6, D, r=.7); p.append(fin(o, .5))
    return J('Housing', [q for q in p if q])
def build_drum():                                                                           # twelve-round clear drum: finned hub, blue front flange, ported cage, lit rear ring
    B, BD, K, H, G, D, S_, E_ = M['blu'], M['bld'], M['blk'], M['drk'], M['gun'], M['gud'], M['stl'], M['bed']; p = []
    p.append(lx(0, ZD, [(-247.6, 0), (-247.6, 45.0), (-248.6, 46), (-250, 46), (-250, 0)], K, 96)); p.append(lx(0, ZD, [(-248.4, 46.0), (-248.4, 54.6), (-250.4, 57.0), (-251.4, 57.6), (-253.4, 63.6), (-254.4, 65.4), (-256, 66.2), (-261, 66.2), (-262.6, 64.8), (-262.6, 46), (-248.4, 46.0)], B, 112)); T0 = tree(p[-1])
    for i in range(72): a = math.radians(i * 5); f = lambda r, x: (x, r * math.cos(a), ZD + r * math.sin(a)); p.append(one([f(33, -247.5), f(44, -247.5)], .34, M['chr'], 5))
    for s in (1, -1): p.append(one([(-248.2, s * 47.0 * math.cos(math.radians(b)), ZD + 47.0 * math.sin(math.radians(b))) for b in range(60, -11, -7)] + [(-248.4, s * 53 * math.cos(math.radians(-16)), ZD + 53 * math.sin(math.radians(-16)))], .5, E_, 8))
    p.append(lx(0, ZD, [(-261, 60), (-261, 64.6), (-263.4, 64.6), (-263.4, 60)], G, 96))
    # core and the twelve rounds
    p.append(lx(0, ZD, [(-262, 0), (-262, 33.4), (-352, 33.4), (-352, 0)], H, 64)); p.append(lx(0, ZD, [(-262, 0), (-262, 57), (-264, 57), (-264, 0)], K, 72))
    for i in range(12):
        a = math.radians(i * 30); y, z = 44.4 * math.cos(a), ZD + 44.4 * math.sin(a); r = 10.7
        p.append(lx(y, z, [(-263, 0), (-263, 8.0), (-265.6, 9.6), (-268, r - .1), (-277.4, r - .1), (-277.4, 0)], M['dom'], 32)); p.append(lx(y, z, [(-277, 0), (-277, r), (-279.4, r), (-279.7, r - .5), (-280.7, r - .5), (-281, r), (-324, r), (-324.4, r - .5), (-325.4, r - .5), (-325.8, r), (-338, r), (-339, r + .5), (-346, r + .5), (-346, 0)], M['smk'], 32))
        q = lx(y, z, [(-290, r - .4), (-290, r + .22), (-306, r + .22), (-306, r - .4)], M['smb'], 32); p.append(q)
    if not os.environ.get('KB_CLEAR'): FRD.append(lx(0, ZD, [(-262, 56.4), (-262, 57.4), (-344, 57.4), (-344, 56.4), (-262, 56.4)], M['lens'], 96))
    # cage: six ported claws reaching forward from the rear ring
    for k in range(6):
        c = 30 + k * 60; o = seg(-300, -350, 55, 60.8, c - 18, c + 18, G); o = cut(o, seg(-307, -343, 58.6, 70, c - 12.6, c + 12.6, D)); p.append(fin(o, .9)); q = seg(-336, -350, 55, 60.6, c - 25, c + 25, G); p.append(fin(q, .9))
        for d in (-6.4, 6.4): q = seg(-309, -342, 57.6, 60.0, c + d - 4.4, c + d + 4.4, D, 5); p.append(fin(q, .6))
        GDG.append(arc(-298.4, 58.8, c - 13, c + 13, M['cya'], .62)); p.append(arc(-299.4, 58.4, c - 16, c + 16, K, 1.0)); p.append(arc(-339, 57.4, c + 23, c + 37, K, 1.3)); GDG.append(arc(-338.2, 58.6, c + 24.5, c + 35.5, M['cya'], .62))
    p.append(lx(0, ZD, [(-344, 30), (-344, 59), (-346, 61.0), (-348, 61.0), (-349, 63.6), (-350, 64.6), (-357, 64.6), (-357.6, 63.8), (-358.4, 63.8), (-358.4, 30), (-344, 30)], B, 112)); p.append(lx(0, ZD, [(-358, 0), (-358, 65.6), (-359, 66.6), (-366, 66.6), (-368.4, 64.4), (-368.4, 40), (-374, 38), (-374, 0)], G, 112))
    for k in range(3): c = 90 * k * 4 / 3; p.append(arc(-353, 64.4, c - 34, c + 34, K, 1.0, n=30)); GDG.append(arc(-353, 65.0, c - 32, c + 32, M['cya'], .66, n=30)); q = seg(-349.6, -357.6, 62, 66.4, c + 50, c + 70, B); p.append(fin(q, .9))
    return J('Drum', [q for q in p if q])
def build_bracket():                                                                        # lower cradle: slotted pivot, tray, cable clip and blue leads, ball latch
    G, D, K, H, S_, B = M['gun'], M['gud'], M['blk'], M['drk'], M['stl'], M['blu']; p = []; W = 12.0
    P = [(541, 531), (556, 540), (566, 531), (578, 523.4), (592, 521.6), (607, 526), (750, 525), (757, 533), (770, 532.6), (780, 510), (803, 449), (800, 444), (786, 462), (768, 472), (757, 481), (612, 505.6), (574, 511), (571, 497), (566, 491), (556, 496), (546, 506)]
    o = cq(P, W, W, 2.4, D, r=.8); p.append(fin(o, .8)); T = tree(p[-1])
    a = mq([(612, 506, 12), (757, 482, 12)]); o = xl(hs([(12, 0), (30, 1.6), (32, -.8), (29, -4.0), (12, -9)]), [(a[0][0] + 6, .7, 1, 0), (a[0][0] - 16, 1, 1, 0), (a[1][0] + 8, 1, 1, 0), (a[1][0] - 4, .7, 1, 0)], G)
    k0 = (at3(1, 0, 0) - at3(0, 0, 0)).length; O0, ex, ey, ez = _ax()
    for v in o.data.vertices: x = (v.co - O0).dot(ex) / ex.length_squared; t = (x - a[0][0]) / (a[1][0] - a[0][0]); v.co += ez * (a[0][1] + (a[1][1] - a[0][1]) * t - .6)
    p.append(fin(o, .8))
    for s in (1, -1):
        p += [disc(560, 512, W + .5, 5.6, 2, s, K, 44), disc(560, 512, W + 1.6, 5.0, 2.4, s, G, 44)]; p.append(pl([(558.6, 503), (561.4, 503), (561.4, 521), (558.6, 521)], W + 1.75, 1, .1, H, s, .1))
        addp(p, lnC(T, [(573, 511.6), (614, 506.4), (740, 486)], s, S_, .34, .07, 6), lnC(T, [(616, 509.6), (690, 497.4)], s, K, .7, .1, 5), lnC(T, [(608, 525), (749, 524)], s, G, .3, .07, 6), lnC(T, [(769, 530), (801, 452)], s, G, .3, .07, 5))
        q = pl(cr([(696, 497), (720, 492.6), (724, 495), (724, 514), (720, 518.6), (696, 519.6)], 1, .1), W + 3.4, 5, 1.0, K, s, .6); p.append(q); q = pl(cr([(699, 499), (711, 497), (711, 516), (699, 516.6)], 1, .1), W + 4.0, 2, .6, D, s, .4); p.append(q)
        p.append(pipe([(722, 501, W + 1.2), (745, 501.4, W + 1.6), (762, 494, W + 1.6), (776, 477, W + 1.4), (784, 462, W + .4)], 1.5, M['wir'], s, 12)); p.append(pipe([(722, 508, W + 1.2), (748, 508.4, W + 1.6), (767, 500, W + 1.6), (781, 482, W + 1.4), (790, 463, W + .4)], 1.5, M['wir'], s, 12)); p.append(pipe([(738, 485.6, W + .4), (756, 481, W + .8), (768, 470, W + .6), (774, 462, W)], 1.3, K, s, 10))
        q = pl([(784, 455), (799, 440), (806, 446), (792, 463)], W + 1.4, 4, 1, D, s, .6); p.append(q)
    a = Q3(806, 440, 9); b = Q3(818, 424, 9); c0 = CAM.at_y(817, 425, 0); p.append(yl(817, 425, 0, [(-9.5, 0), (-9.2, 3.0), (-7, 5.0), (-3.5, 6.0), (3.5, 6.0), (7, 5.0), (9.2, 3.0), (9.5, 0)], M['chr'], 1, 36)); p.append(cq([(794, 440), (812, 420), (822, 428), (806, 446), (800, 452)], 5, 5, 1.2, D, r=.7))
    return J('Bracket', [q for q in p if q])
def build_receiver():                                                                       # blue receiver: stepped crown, bolt window, grey side plate with controls, wires, status lights, trigger guard
    B, BD, K, H, G, D, S_, E_, W_ = M['blu'], M['bld'], M['blk'], M['drk'], M['gun'], M['gud'], M['stl'], M['bed'], M['wht']; p = []; W = 19.0
    SEC = hs([(5.4, 47.6), (9.6, 46.4), (12.6, 42.6), (14.2, 42.0), (14.8, 39.0), (16.4, 38.2), (17.0, 34.6), (19.0, 33.4), (19.0, 19.6), (19.8, 18.6), (19.8, 16.0), (19.0, 15.0), (19.0, -18), (17.6, -23), (16.0, -36), (13.6, -44)])
    top = mq([(857, 205, 9), (1018, 203, 9), (1034, 206, 11), (1046, 218, 15), (1052, 232, 17), (1054.6, 246, 19), (1053.4, 277, 19), (1033, 283, 19), (1012, 297, 19), (1002, 312, 19), (998, 331, 18), (983, 336, 18), (972, 346, 17), (965.4, 362, 16), (946, 372, 16), (900, 372, 16), (880, 362, 16), (822, 361, 16)]); top = [(-371.6, top[0][1] - 1)] + top + [(-371.6, top[-1][1])]
    o = xprism(SEC, -360, -640, B); o = cut(o, yprism(tri(top), -60, 60, B), op='INTERSECT'); o = cut(o, xprism(hs([(30, 60), (30, 38), (9.4, 38), (9.4, 60)]) if False else [(-40, 39.4), (40, 39.4), (40, 60), (-40, 60)], -360, X_(832, 232, 14), D))
    PT = [(799, 243.4), (921, 236), (923, 238), (923, 254), (921, 256.4), (818, 265.6), (818, 272.4), (802, 273.6), (799, 268)]; o = cut2(o, mx(PT, W), 7.0, K); WP = [(806, 298), (862, 292.4), (862, 319), (812, 327), (806, 327)]; o = cut2(o, mx(WP, W), 16.4, D); p.append(fin(o, .8)); T = tree(p[0])
    zb = CAM.at_y(840, 253, 13)[1]; xa, xb = X_(800, 253, 13), X_(858, 250, 13); xc = X_(883, 249, 13)
    for s in (1, -1):
        p.append(lx(s * 11.6, zb, [(xa, 0), (xa, 6.2), (xb, 6.2), (xb, 5.8), (xc, 5.8), (xc, 0)], D, 48)); p.append(lx(s * 11.6, zb, [(xc + .4, 0), (xc + .4, 6.3), (xc - .9, 6.3), (xc - .9, 0)], S_, 48))
        for k in range(9): p.append(one([(xa - 1.5 + (xb - xa + 2) * t / 14, s * 11.6 + 6.15 * math.cos(math.radians(k * 40 + t * 9)), zb + 6.15 * math.sin(math.radians(k * 40 + t * 9))) for t in range(15)], .62, K, 5))
        p.append(rim([(882.6, 238.6), (883.4, 246), (881, 256.6)], 18.4, s, S_, .5)); GLW.append(rim([(798.4, 244.6), (798.4, 258)], W + .1, s, M['cya'], .5)); p.append(rim(mx and [(800, 243), (921, 235.6), (922.6, 238), (922.6, 254)], W, s, E_, .28))
        addp(p, lnC(T, [(862, 214.6), (1020, 207.4), (1038, 213)], s, E_, .34, .07, 7), lnC(T, [(850, 228), (1024, 218.4), (1040, 224), (1050, 238)], s, E_, .34, .07, 7), lnC(T, [(856, 220.6), (1022, 212.6)], s, BD, .5, .08, 7), lnC(T, [(820, 266.6), (922, 257.4), (1025, 249)], s, E_, .34, .07, 7), lnC(T, [(820, 270.6), (1025, 252.8)], s, BD, .5, .08, 7), lnC(T, [(1022, 206), (1025.6, 220), (1026.6, 262)], s, K, .5, .1, 6), lnC(T, [(784, 260), (798, 258)], s, E_, .3, .06, 3), lnC(T, [(822, 338), (888, 330), (996, 317)], s, BD, .5, .1, 7))
        # grey control plate
        CP = [(902, 293), (908, 274), (912, 272.6), (1022, 264.6), (1034, 280.6), (1014, 295), (1004, 310), (984, 313), (885, 326), (877, 303), (880, 298)]; q = pl(cr(CP, 1, .05), W + 1.6, 3, .8, G, s, .7); p.append(q); T2 = tree(q)
        C_ = lambda cu, cv, ru, rv, n=36: [(cu + ru * math.cos(2 * math.pi * i / n), cv + rv * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
        p.append(lnC(T2, C_(925, 294.6, 14.6, 20.6), s, K, .5, .08, 1)); p.append(lnC(T2, C_(925, 294.6, 13.4, 19.0), s, S_, .24, .06, 1)); p += [q for q in (lambda w: w if isinstance(w, list) else [w])(wing(925, 293, 15, W + 1.8, s, M["eng"]))]; p.append(lnC(T2, C_(905, 309, 4.4, 5.6, 16), s, K, .4, .06, 1)); p += [lnC(T2, [(905 - 3.4 * math.cos(a), 309 - 4.4 * math.sin(a)), (905 + 3.4 * math.cos(a), 309 + 4.4 * math.sin(a))], s, K, .3, .05, 2) for a in (0, 1.05, 2.1)]
        addp(p, lnC(T2, [(962, 270.6), (988, 268.6), (988.6, 296), (981, 312.4)], s, K, .8, .12, 4)); q = pl(cr([(964, 274), (985, 272), (985, 292), (978, 304), (966, 300)], 1, .14), W + 2.0, 1.6, .5, D, s, .4); p.append(q)
        p += [disc(971.6, 284.6, W + 2.4, 5.6, 2, s, K, 40), disc(971.6, 284.6, W + 5.4, 4.9, 5, s, B, 40), disc(971.6, 284.6, W + 6.4, 3.6, 2, s, M['dom'], 32), disc(982.6, 294.6, W + 3.4, 2.4, 3, s, S_, 28), disc(1007, 281, W + 2.0, 4.8, 2, s, K, 40), disc(1007, 281, W + 3.6, 4.2, 3, s, D, 40), disc(1007, 281, W + 4.4, 3.0, 2, s, D, 32)]
        # latch arm with roller, wires, notices, lights
        q = pl(cr([(857, 274.6), (871, 274), (876, 284), (879, 298), (885, 318), (889, 326), (880, 327), (873, 318), (871, 296), (866, 284), (858, 280)], 1, .08), W + 3.2, 4, 1.0, K, s, .6); p.append(q); q = pl(cr([(878, 299), (896, 296.6), (896, 301), (880, 303.4)], 1, .16), W + 3.6, 3, .7, D, s, .4); p.append(q); p.append(rim([(880, 298.6), (895, 296.8)], W + 3.6, s, S_, .4)); p += [disc(886, 323, W + 4.0, 3.4, 3, s, S_, 32), disc(886, 323, W + 4.2, 2.2, 2, s, K, 24)]; q = pl([(861, 302), (869, 301), (870, 319), (862, 321)], W + 2.0, 4, .8, D, s, .5); p.append(q)
        p.append(pipe([(808, 312, 17.6), (820, 309, 18.8), (832, 315, 19.6), (846, 313, 19.6), (858, 303, 19.4), (866, 295, 19)], 1.25, M['wir'], s, 12)); p.append(pipe([(808, 319, 17.6), (818, 318, 18.8), (828, 309, 20.2), (838, 304.4, 19.6), (846, 306, 18), (862, 298, 18.4)], 1.25, M['wir'], s, 12)); p.append(one([(X_(806, 310, 17), s * 14.6, CAM.at_y(806, 310, 17)[1]), (X_(812, 312, 17), s * 17.6, CAM.at_y(812, 312, 17)[1])], 1.6, K, 10))
        for i, t_ in enumerate(('FIRE & RECOIL FEED', 'CHAMBER LOCK 04', 'INSPECT BEFORE USE')): p.append(txs(t_, (810, 284 + i * 4), (810 + (36, 40, 32)[i], 280.6 + i * 4.2), W + .1, s, W_, 2.6, .85))
        p.append(txs('PROJECT COBALT', (961, 236.4), (1019, 231.4), W + .1, s, W_, 6.6, .72)); p.append(txs('MK. IV', (998, 246), (1019, 244.6), W + .1, s, W_, 6.6, .72))
        for i in range(4): u, v = 921.6 + i * 10.6, 340 - i * 1.7; q = pl(cr([(u - 4.6, v - 7), (u + 4.4, v - 7.8), (u + 4.4, v + 5.4), (u - 4.6, v + 6.4)], 1, .2), 18.6, 3, .7, K, s, .4); p.append(q); GLW.append(disc(u + .4, v + (1 if i % 2 else 2), 18.9, .8 + .2 * (i == 0), .6, s, M['cya'], 16))
        GLW.append(rim([(942, 341), (946, 340.6)], 18.8, s, M['cya'], .36))
    # guard: grey arch with pin ear, blue bow
    A1 = [(818, 359), (846, 354.4), (866, 353), (880, 357.6), (890, 366.6), (884, 379), (876, 370.4), (862, 364), (846, 364), (818, 371)]; A2 = [(879, 357), (889, 366), (895, 375), (907, 374), (914.6, 382), (915, 393), (906, 402.6), (890, 408), (888, 396), (883, 380), (875, 369)]
    a = fin(cq(A1, 12.4, 12.4, 1.3, G, r=.6), .5); b = fin(cq(A2, 12.4, 12.4, 1.5, G, r=.8), .5); p += [a, b]; t_ = join('t_', [_dup2(a), _dup2(b)]); T3 = tree(t_); bpy.data.objects.remove(t_)
    G1 = [(796, 452.4), (850, 445.8), (872, 442.6), (888, 441), (880, 420), (872, 431), (858, 438.4), (828, 443.6), (812, 441), (800, 437)]; G2 = [(886, 384), (897, 404), (897, 453), (886, 444.6), (872, 442.6), (870, 431.6), (878.6, 418), (883.6, 402)]
    a = fin(cq(G1, 9.4, 9.4, 1.2, B, r=.6), .5); b = fin(cq(G2, 9.4, 9.4, 1.6, B, r=.8), .5); p += [a, b]; t_ = join('t_', [_dup2(a), _dup2(b)]); T4 = tree(t_); bpy.data.objects.remove(t_)
    for s in (1, -1): p += [disc(904, 390.6, 12.6, 3.8, 1.4, s, K, 36), disc(904, 390.6, 13.3, 3.2, 2, s, D, 36), disc(904, 390.6, 13.4, 1.8, 2, s, K, 24)]; addp(p, lnC(T3, [(820, 360), (866, 354.4), (881, 359), (895, 376), (907, 375.4), (914, 383)], s, S_, .3, .07, 6), lnC(T4, [(884, 392), (881, 412), (872, 429), (856, 439), (828, 444)], s, E_, .34, .07, 6))
    return J('Receiver', [q for q in p if q])
def mould(o, BK, dep=1.7, w=1.8, up=.6):                                                    # finger ribs pressed into the rubber itself: grooves along the traced lines, soft swell between them
    import numpy as np
    O0, ex, ey, ez = _ax(); k2 = ex.length_squared; me = o.data; me.update(); N = [v.normal.copy() for v in me.vertices]; kk = math.sqrt(k2); BB = []; hot = []
    for L in BK:
        S_ = []
        for a in L: a = spl_([(a[0][0] - 9, a[0][1] - 1.5)] + a, 40); S_.append(np.array(a))
        BB.append(S_)
    for v, n in zip(me.vertices, N):
        d = v.co - O0; x, y, z = d.dot(ex) / k2, abs(d.dot(ey) / k2), d.dot(ez) / k2; q = CAM.proj(x, y, z); q = np.array([q[0], q[1]]); g = 0
        for S_ in BB:
            ds = [float(np.sqrt(((s_ - q) ** 2).sum(1)).min()) for s_ in S_]; m_ = min(ds); g -= dep * math.exp(-(m_ / w) ** 2)
            two = sorted(ds)[:2]; g += up * math.exp(-((two[0] - two[1]) / 3.2) ** 2) * (1 if two[1] < 7 else 0) * min(1, max(0, (7 - two[1]) / 2.5))
        v.co += n * g * kk
        if abs(g) > .04: hot.append(v.index)
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); hv = [bm.verts[i_] for i_ in hot]
    for _ in range(3): bmesh.ops.smooth_vert(bm, verts=hv, factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bm.to_mesh(me); bm.free(); me.update(); return o
def ribs(p, T, L, s, m1, m2, w=1.1):
    for a in L: p.append(lnC(T, spl_(a, 5)[2:], s, m1, .34, -.12, 2))
def build_grip():                                                                           # moulded rear grip: three banks of finger ribs, ribbed backstrap, blue heel tab
    R, K, D, B, H = M['rub'], M['blk'], M['gud'], M['blu'], M['rbl']; p = []
    ROWS = [((902, 356), (957, 356), 15.2), ((897, 385), (958, 380), 15.8), ((894, 412), (965, 398), 16.2), ((894, 436), (975, 424), 16.4), ((904, 458), (982, 448), 16.4), ((906, 474), (987, 470), 16.6), ((916, 488), (992, 487), 16.6), ((918, 508), (997, 503), 16.8), ((929, 521), (995, 515), 16.8), ((933, 536), (983, 530), 16.4), ((936, 551), (967, 547), 14.4), ((942, 560), (958, 558.6), 8.0)]
    o = mould(slab_free(ROWS, 2.9, R, 104, 14), [L for c, L in ((0, [[(899, 460), (918, 457), (934, 449), (948, 433)], [(901, 466), (920, 463), (938, 454), (951, 439)], [(902, 472), (922, 469), (941, 459), (955, 445)], [(906, 455), (926, 447), (944, 431)]]), (1, [[(910, 486), (928, 484), (946, 477), (960, 468)], [(911, 493), (932, 491), (951, 482), (964, 472)], [(912, 500), (934, 498), (954, 488), (966, 478)], [(913, 507), (936, 505), (956, 495), (967, 485)]]), (2, [[(922, 521), (940, 519), (958, 512), (971, 503)], [(926, 528), (944, 526), (960, 518), (973, 509)], [(927, 535), (946, 533), (962, 524), (972, 516)], [(929, 542), (948, 540), (962, 531), (970, 523)]]))]); p.append(o); T = tree(o)
    for s in (1, -1):
        q = pl(cr([(903, 361), (912, 353.6), (944, 351.4), (947, 362), (964, 362), (964, 374), (944, 384), (918, 382), (917, 376), (908, 372), (900, 372)], 1, .06), 17.4, 4, 1.4, R, s, .8); p.append(q)
        for c, L in ((0, [[(899, 460), (918, 457), (934, 449), (948, 433)], [(901, 466), (920, 463), (938, 454), (951, 439)], [(902, 472), (922, 469), (941, 459), (955, 445)], [(906, 455), (926, 447), (944, 431)]]), (1, [[(910, 486), (928, 484), (946, 477), (960, 468)], [(911, 493), (932, 491), (951, 482), (964, 472)], [(912, 500), (934, 498), (954, 488), (966, 478)], [(913, 507), (936, 505), (956, 495), (967, 485)]]), (2, [[(922, 521), (940, 519), (958, 512), (971, 503)], [(926, 528), (944, 526), (960, 518), (973, 509)], [(927, 535), (946, 533), (962, 524), (972, 516)], [(929, 542), (948, 540), (962, 531), (970, 523)]])): ribs(p, T, L, s, K, H)
        BS = [(965, 388), (972, 398), (984, 424), (993, 452), (999, 482), (1000.6, 496), (996, 497), (990, 490), (984, 462), (974, 430), (964, 408), (963, 394)]; addp(p, lnC(T, [(963, 392), (964, 408), (974, 432), (985, 466), (990, 490), (997, 497)], s, K, .9, .12, 5))
        for i in range(19): t = i / 18; a = (966 + 26 * t ** .9, 400 + 88 * t); p.append(lnC(T, [a, (a[0] + 6.4 - 1.6 * t, a[1] - 4.6)], s, K, 1.0, .12, 2))
        q = drape(pl([(972, 533), (985, 519), (989, 520), (975, 540)], 16.0, 1.8, .5, B, s, .5), T, s, .7); p.append(q)
        p += pips(T, [(934, 420), (958, 398), (984, 470), (990, 500), (976, 520), (974, 500), (962, 450), (950, 425)], 2.4, .24, R, 11 + (s > 0))
    return J('Grip', [q for q in p if q])
def build_foregrip():                                                                       # hanging foregrip: accessory rail, saddle with beak, four rib banks, backstrap
    R, K, D, G, H, S_ = M['rub'], M['blk'], M['gud'], M['gun'], M['rbl'], M['stl']; p = []
    P = mq([(275, 395, 7.6), (440, 380, 7.6), (478, 386, 7.6), (492, 396, 7.6), (456, 402, 7.6), (404, 410, 7.6), (360, 404, 7.6), (300, 414, 7.6), (286, 419, 7.6), (275, 418, 7.6)]); P[0] = (P[0][0], -24); P[1] = (P[1][0], -24); P[2] = (P[2][0], -25); o = xprism(hs([(7.6, -20), (7.6, -33), (6.0, -35), (6.0, -37), (7.6, -38.6), (7.6, -48)]), -60, -215, D); o = cut(o, yprism(tri(P), -30, 30, D), op='INTERSECT'); o = cut(o, xprism([(-4.4, -27.6), (4.4, -27.6), (4.4, -34.6), (-4.4, -34.6)], -40, -90, K)); p.append(fin(o, .6))
    for i in range(4): x = X_(410 + i * 15, 405, 7); p.append(xprism(hs([(6.4, -36), (6.4, -42.2), (5.2, -43.4)]), x, x - 5.4, D))
    SD = [(258, 443), (262, 428), (270, 416.6), (277, 420), (290, 419), (312, 409), (345, 402.4), (372, 401.6), (402, 407.6), (418, 415), (426, 425), (426.6, 434), (420, 436), (402, 432.6), (391, 434.6), (383, 443), (380.6, 452), (386, 466), (392, 480), (290, 486), (287, 479), (280, 470), (261, 454)]
    o = cq(cr(SD, 1, .2), 13.4, 13.4, 4.6, R, r=1.8); p.append(fin(o, 1.2)); T1 = tree(p[-1])
    ROWS = [((275, 452), (378, 452), 13.4), ((293, 480), (388, 474), 14.8), ((298, 499), (405, 489), 15.6), ((299, 514), (420, 505), 15.8), ((310, 526), (430, 522), 15.8), ((324, 538), (438, 540), 16.0), ((328, 556), (445, 556), 16.2), ((334, 571), (452, 572), 16.2), ((349, 583), (457, 587), 16.4), ((354, 600), (455, 600), 16.4), ((360, 613), (446, 612), 16.2), ((378, 626), (436, 624), 16.0), ((384, 641), (423, 640), 14.6), ((393, 654), (404, 654), 8.0)]
    o = mould(slab_free(ROWS, 2.9, R, 104, 14), list(([[(290, 492), (315, 494), (338, 492), (354, 489)], [(291, 500), (314, 502), (336, 498), (354, 491)], [(293, 509), (312, 512), (334, 507), (350, 497)]], [[(312, 532), (336, 528), (352, 516), (364, 503)], [(317, 540), (340, 537), (357, 525), (370, 512)], [(319, 548), (342, 546), (362, 533), (376, 519)], [(321, 557), (344, 556), (366, 543), (381, 527)], [(324, 563), (346, 563), (368, 551), (382, 535)]], [[(338, 580), (360, 577), (378, 566), (392, 554)], [(343, 588), (364, 585), (384, 573), (398, 560)], [(346, 595), (366, 593), (388, 580), (403, 567)], [(348, 602), (368, 600), (390, 587), (404, 574)]], [[(366, 620), (384, 618), (400, 608), (414, 596)], [(373, 628), (390, 626), (406, 614), (417, 603)], [(376, 636), (394, 634), (410, 622), (418, 610)], [(379, 643), (396, 641), (411, 629), (418, 618)]]))); p.append(o); T = tree(o)
    for s in (1, -1):
        for L in ([[(290, 492), (315, 494), (338, 492), (354, 489)], [(291, 500), (314, 502), (336, 498), (354, 491)], [(293, 509), (312, 512), (334, 507), (350, 497)]], [[(312, 532), (336, 528), (352, 516), (364, 503)], [(317, 540), (340, 537), (357, 525), (370, 512)], [(319, 548), (342, 546), (362, 533), (376, 519)], [(321, 557), (344, 556), (366, 543), (381, 527)], [(324, 563), (346, 563), (368, 551), (382, 535)]], [[(338, 580), (360, 577), (378, 566), (392, 554)], [(343, 588), (364, 585), (384, 573), (398, 560)], [(346, 595), (366, 593), (388, 580), (403, 567)], [(348, 602), (368, 600), (390, 587), (404, 574)]], [[(366, 620), (384, 618), (400, 608), (414, 596)], [(373, 628), (390, 626), (406, 614), (417, 603)], [(376, 636), (394, 634), (410, 622), (418, 610)], [(379, 643), (396, 641), (411, 629), (418, 618)]]): ribs(p, T, L, s, K, H)
        addp(p, lnC(T, [(389, 470), (389, 484), (400, 508), (418, 544), (434, 574), (444, 583), (456, 580)], s, K, .9, .12, 5))
        for i in range(24): t = i / 23; a = (392 + 46 * t, 486 + 92 * t); w_ = 10 + 6 * math.sin(math.pi * min(1, t * 1.1)); p.append(lnC(T, [a, (a[0] + w_, a[1] - w_ * .5)], s, K, 1.0, .12, 3))
        q = pl(cr([(326, 421), (333, 416), (360, 414), (366, 418), (366, 430), (360, 434.6), (333, 439), (326, 434)], 1, .16), 13.8, 1.6, .5, K, s, .4); p.append(q)
        for u, v in ((335, 428), (358, 424.6)): p += [disc(u, v, 14.6, 3.3, 1.6, s, D, 32), disc(u, v, 14.9, 1.3, 1.4, s, K, 6)]
        q = drape(pl(cr([(430, 623), (446, 603), (450, 604), (434, 632)], 1, .1), 13.6, 1.8, .5, R, s, .5), T, s, .6); p.append(q); p.append(lnC(T1, [(256, 428), (300, 418), (345, 408), (380, 408), (420, 422)], s, H, .5, .1, 6))
        p += pips(T1, [(300, 445), (320, 442), (372, 440), (378, 455), (384, 474), (350, 478), (320, 470)], 2.4, .24, R, 21 + (s > 0)); p += pips(T, [(362, 492), (384, 490), (420, 560), (446, 592), (440, 612), (424, 600), (400, 552)], 2.4, .24, R, 31 + (s > 0))
    return J('Foregrip', [q for q in p if q])
def build_trigger():
    P = [(838, 366), (862, 364), (860, 388), (855, 408), (847, 421.6), (841, 422), (838.4, 419), (843.4, 408), (845, 392), (843, 378)]; o = cq(cr(P, 1, .12), 4.2, 4.2, 1.3, M['chr'], r=.9); p = [soft(o, .7, 24)]; T = tree(p[0])
    for s in (1, -1): p.append(lnC(T, [(846, 378), (848, 392), (846, 408), (841, 419)], s, M['stl'], .34, .06, 5))
    return J('Trigger', [q for q in p if q])
def build_stock():                                                                          # moulded stock: dipped wrist, comb, three-key pad with lit marks, rubber butt, sling loop
    R, K, D, G, H, B, S_, W_ = M['rub'], M['blk'], M['gud'], M['gun'], M['rbl'], M['blu'], M['stl'], M['wht']; p = []
    ST = [(966, 307, 335, 12.6), (985, 305, 338, 13.2), (1003, 303.6, 340.4, 13.8), (1010, 298, 346, 15), (1022, 289, 349, 16.4), (1038, 281.4, 353, 17), (1056, 279.4, 359, 17), (1072, 285, 366, 16.6), (1088, 295, 375, 16), (1099, 285, 384, 15.8), (1108, 275, 391, 16), (1120, 271, 402, 16.6), (1140, 268.4, 421, 17), (1165, 266, 446, 17.4), (1190, 263.4, 471, 17.8), (1212, 261, 489, 18), (1231, 259, 505, 18.2), (1246, 258.4, 511, 18.2), (1259, 259, 513, 18), (1268, 262, 510, 17.4), (1274, 270, 502, 16), (1277, 284, 488, 13.4)]
    M_ = [(CAM.at_y(u, a, 0), CAM.at_y(u, b, 0), w) for u, a, b, w in ST]; o = oval([((a[0] + b[0]) / 2, w, a[1], b[1]) for a, b, w in M_], R, 56, 3.4); p.append(o); T = tree(o)
    for s in (1, -1):
        addp(p, lnC(T, [(1259, 257.6), (1268, 270), (1271, 300), (1268, 400), (1268, 480), (1262, 508), (1256, 514)], s, K, .9, .14, 8))
        p.append(drape(pl(cr([(1161, 318), (1168, 313), (1258, 304.6), (1265, 308), (1266, 358), (1258, 362), (1170, 377), (1162, 372)], 1, .08), 20, 1.6, .5, K, s, .5), T, s, .5))
        for P_, m, h in (([(1165, 324), (1171, 320), (1193, 317.6), (1197, 321), (1197, 362), (1193, 367), (1171, 371), (1166, 367)], B, 3.4), ([(1200, 317), (1211, 316), (1211, 364), (1200, 366)], D, 2.4), ([(1213, 318), (1227, 316.6), (1229, 320), (1229, 358), (1226, 362), (1213, 364)], G, 3.2), ([(1231, 314.6), (1243, 313.6), (1243, 360), (1231, 361)], D, 2.4), ([(1245, 316), (1249, 312.6), (1262, 311.6), (1265, 315), (1265, 354), (1261, 357.6), (1245, 360)], B, 3.4)): p.append(drape(pl(cr(P_, 1, .06), 22, 2.8, .9, m, s, .5), T, s, h))
        GLW.append(rim([(1183.6, 335), (1180, 340), (1179.6, 347), (1182.4, 354.6)], 21.4, s, M['cya'], .6)); GLW.append(rim([(1256.6, 327), (1259.6, 331), (1259.6, 339), (1256.4, 344.6)], 21.6, s, M['cya'], .6))
        for st_, a, b, h in (('KABLEW', (1200, 299.6), (1254, 294.6), 9.0), ('PROJECT COBALT', (1222, 382.6), (1254, 379), 3.4), ('ROTARY LAUNCHER', (1222, 389.6), (1254, 386), 3.4), ('SERIAL KB-0412', (1222, 396.6), (1254, 393), 3.4), ('MK. IV', (1234, 411), (1253, 408.6), 7.0)): q = txs(st_, a, b, 19, s, W_, h, .74); p.append(drape(q, T, s, .12))
        q = drape(pl([(1185, 289), (1198, 287.6), (1194, 291), (1190, 303.6), (1186.6, 304)], 19, .5, .02, W_, s, .1), T, s, .12); p.append(q)
        E1 = [(1044 + 9.6 * math.cos(2 * math.pi * i / 32), 313 + 15 * math.sin(2 * math.pi * i / 32)) for i in range(32)]; p.append(drape(pl(E1, 20, 1.2, .3, K, s, .3), T, s, .4)); p.append(lnC(T, [(1038, 305), (1043, 309.4), (1050, 304)], s, S_, .4, .5, 2)); p.append(lnC(T, [(1041, 326), (1045, 327)], s, S_, .4, .5, 2)); p += pips(T, [(1062, 300), (1086, 302), (1106, 300), (1150, 280), (1246, 268), (1256, 290), (1180, 306), (1156, 318), (1156, 372), (1210, 382), (1214, 420), (1250, 430), (1250, 500), (1236, 500), (1190, 462), (1120, 392), (1070, 350)], 3.4, .28, R, 41 + (s > 0))
        p.append(lnC(T, [(1062, 281), (1088, 296.6), (1102, 284)], s, H, .4, .08, 5))
    Lp = [(1190, 479), (1184, 486), (1173, 491), (1168.4, 500), (1173.6, 509), (1186, 514), (1224, 522), (1234, 518), (1236.6, 509), (1229, 497), (1215, 487), (1204, 482)]; p.append(one([(CAM.at_y(u, v, 0)[0], 0, CAM.at_y(u, v, 0)[1]) for u, v in spl_(Lp, 5)], 1.7, B, 12)); o = cq([(1182, 467), (1208, 474), (1208, 485), (1200, 486), (1187, 480)], 5, 5, 1.4, B, r=.8); p.append(fin(o, .5))
    return J('Stock', [q for q in p if q])
def build_holo():                                                                           # range plate projector and its lit pane
    G, D, K, S_ = M['gun'], M['gud'], M['blk'], M['stl']; p = []; C = M['cya']
    P = mq([(541, 219, 7), (550, 208.6, 7), (702, 203, 7), (762, 200.8, 7), (771, 211, 7), (771, 216, 7), (558, 226, 7), (541, 226, 7)]); o = xprism(hs([(3.4, 56), (6.0, 52.6), (7.6, 50), (7.6, 47), (6.2, 45.4), (6.2, 44)]), -210, -395, K); o = cut(o, yprism(tri(P), -30, 30, K), op='INTERSECT'); o = cut2(o, mx([(568, 212.6), (592, 211.6), (597, 218), (568, 219)], 7.6), 5.2, D); p.append(fin(o, .6)); T = tree(p[-1])
    for s in (1, -1):
        p.append(lnC(T, [(558, 218), (563, 209.4), (568, 218)], s, S_, .6, .1, 4)); GLW.append(rim([(570, 214.4), (590, 213.4), (593, 217)], 6.0, s, C, .7)); p.append(lnC(T, [(604, 215.6), (610, 221.6), (648, 219.4), (652, 213)], s, S_, .3, .06, 4)); p.append(txs('KB-RANGE', (636, 216.6), (648, 216), 7.6, s, M['wht'], 1.5, .85)); p.append(lnC(T, [(604, 208.6), (700, 205), (758, 203)], s, D, .5, .1, 6))
    PN = [(554.4, 98), (558, 95), (700, 96.6), (705, 104), (751, 194), (751.4, 204), (554.4, 210)]; GPN.append(yprism(tri(mx(PN, 0)), -.6, .6, M['lens'])); L_ = lambda L, r=.22, s=1: GLW.append(rim(L, .5, s, C, r))
    for s in (1, -1):
        [L_([a_, b_], .3, s) for a_, b_ in zip(PN, PN[1:] + PN[:1])]; L_([(565, 102.6), (560.4, 102.6), (560.4, 199.6), (565, 199.4)], .3, s)
        for i in range(12): v = 111 + i * 7.4; L_([(560.4, v), (565 if i % 2 == 0 else 563, v)], .26, s)
        for i in range(24): u = 578 + i * 6.6; v0 = 104 if u < 696 else 104 + (u - 696) * 1.98; L_([(u, max(v0, 104 if u > 600 else 122)), (u, 199 - (u - 578) * .03)], .09, s)
        for i in range(10): v = 111 + i * 9.6; L_([(576, v), (min(730, 700 + (v - 100) * .49), v - (.2 + i * .45))], .09, s)
        c = [(644.4 + 28 * math.cos(2 * math.pi * i / 48), 150 + 36.6 * math.sin(2 * math.pi * i / 48)) for i in range(49)]; L_(c, .3, s)
        for a, b in (((644.4, 109), (644.4, 133)), ((644.4, 163), (644.4, 191)), ((613, 150.4), (631, 150.2)), ((655, 149.8), (674, 149.6)), ((641, 150), (648, 150)), ((644.4, 145), (644.4, 155))): L_([a, b], .36, s)
        for st_, a, b, h in (('RANGE', (567, 106.6), (589, 106.4), 3.4), ('1000', (567, 114.6), (581, 114.5), 3.4), ('800', (568, 128.4), (580, 128.3), 3.4), ('600', (568, 143), (580, 142.9), 3.4), ('500', (568, 157.8), (580, 157.6), 3.4), ('400', (568, 172.6), (580, 172.4), 3.4), ('250', (569, 188), (581, 187.8), 3.4), ('100', (570, 198), (581, 197.8), 3.4), ('POWER', (676, 107), (696, 107), 3.4), ('LEVEL', (677, 115.4), (696, 115.4), 3.4)): GLW.append(txs(st_, a, b, .75, s, C, h, .8))
        L_([(698, 102), (700.6, 105), (700.6, 116.6)], .3, s)
        for i in range(10): u = 689 + i * 4.5; h = 6 + 16 * (i / 9) ** 1.5; q = pl([(u, 195 - h - i * .1), (u + 3.9, 194.6 - h - i * .1), (u + 3.9, 194.6 - i * .1), (u, 195 - i * .1)], .8, .2, .02, C, s, .05); GLW.append(q)
    xs, zt = CAM.at_y(690, 96, 0)[0], CAM.at_y(690, 96.4, 0)[1]; OPX['x'] = xs; OPX['c'] = (0, zt + 2.0)
    return J('Holo', [q for q in p if q])
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('kbx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate([('blu', '#24447a', '#1d3866', {'metal': 0.7, 'rough': 0.34, 'wear': '#7fa3d4', 'edge': 0.45, 'scratch': 0.25, 'dirt': 0.25, 'patch': 0.02, 'pits': 0.03}), ('bld', '#132747', '#0f1f3a', {'metal': 0.5, 'rough': 0.42, 'wear': '#4a6a9c', 'edge': 0.4, 'scratch': 0.2, 'dirt': 0.3, 'patch': 0}), ('gun', '#5a5c5f', '#4d4f52', {'metal': 0.6, 'rough': 0.42, 'wear': '#9b9da0', 'edge': 0.6, 'scratch': 0.35, 'dirt': 0.35}), ('gud', '#37393c', '#2e3033', {'metal': 0.45, 'rough': 0.48, 'wear': '#74777b', 'edge': 0.55, 'scratch': 0.3, 'dirt': 0.3}), ('gyd', '#3a3c3f', '#313336', {'metal': 0.45, 'rough': 0.48, 'wear': '#74777b', 'edge': 0.5}), ('chr', '#26282b', '#1f2124', {'metal': 0.5, 'rough': 0.4, 'wear': '#6a6d72', 'edge': 0.6, 'scratch': 0.2, 'dirt': 0.2, 'patch': 0, 'pits': 0}), ('rub', '#212426', '#1b1e20', {'metal': 0.05, 'rough': 0.7, 'wear': '#585c5f', 'edge': 0.25, 'scratch': 0.12, 'patch': 0, 'pits': 0}), ('rbl', '#3f4447', '#373c3f', {'metal': 0.05, 'rough': 0.62, 'wear': '#7c8286', 'edge': 0.2, 'patch': 0, 'pits': 0}), ('blk', '#141618', '#0f1113', {'metal': 0.3, 'rough': 0.5, 'wear': '#3b3e42', 'edge': 0.45}), ('smk', '#3e474a', '#353d40', {'metal': 0.25, 'rough': 0.24, 'wear': '#a9b6b9', 'edge': 0.3, 'scratch': 0.15, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('smb', '#34586b', '#2c4c5e', {'metal': 0.25, 'rough': 0.24, 'patch': 0, 'pits': 0, 'dirt': 0.1}), ('dom', '#2f6cc0', '#285eaa', {'metal': 0.15, 'rough': 0.38, 'wear': '#8db8ea', 'edge': 0.3, 'scratch': 0.15, 'dirt': 0.15, 'patch': 0, 'pits': 0}), ('wir', '#2545a6', '#1e3a90', {'metal': 0.1, 'rough': 0.35, 'wear': '#7f9be8', 'edge': 0.3, 'patch': 0, 'pits': 0}), ('eng', '#8a8f96', '#7c8188', {'metal': 0.7, 'rough': 0.35, 'patch': 0, 'pits': 0}), ('drk', '#0b0c0d', '#08090a', {'metal': 0, 'rough': 0.9, 'wear': '#1b1c1d', 'edge': 0.2}), ('stl', '#a3a5a8', '#939598', {'metal': 0.8, 'rough': 0.3, 'wear': '#cfd1d3', 'edge': 0.5, 'scratch': 0.3, 'dirt': 0.25}), ('stl2', '#7b7e82', '#6d7074', {'metal': 0.8, 'rough': 0.32, 'wear': '#b9bcbf'}), ('wht', '#c9d0d6', '#bfc6cc', {'metal': 0, 'rough': 0.5, 'edge': 0.05, 'scratch': 0.1, 'dirt': 0.1, 'patch': 0, 'pits': 0}), ('bed', '#6c93cb', '#5f86be', {'metal': 0.7, 'rough': 0.34, 'dirt': 0.12}), ('sup', '#4b4c4d', '#3e3f40', {})]): M[n] = W_(n, a, b, 100100 + i, **k)
    energy('cya', '#5ffff4', 1.4)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('kbx_frs_gls', '#7fe6e6', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR, PNL, FRO, GDG, FRD)]
    for n, f in (('Barrel', build_barrel), ('Rail', build_rail), ('Housing', build_housing), ('Drum', build_drum), ('Bracket', build_bracket), ('Receiver', build_receiver), ('Grip', build_grip), ('Foregrip', build_foregrip), ('Trigger', build_trigger), ('Stock', build_stock), ('Holo', build_holo)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN), ('GlowCyanDrum', GDG), ('OpticFrostDrum', FRD)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 940, 440); pr('TRIG', 846, 395); pr('FORE', 375, 530); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'KABLEW', {}, {k_: v_ for k_, v_ in {'Trigger': at3(Xp(852, 366), 0, Zp(852, 366)), 'Drum': at3(-305, 0, ZD), 'GlowCyanDrum': at3(-305, 0, ZD), 'OpticFrostDrum': at3(-305, 0, ZD)}.items() if k_ in O})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
