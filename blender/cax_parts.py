# COBALT ARMS pump shotgun (game id cob, build id cax). Traced through the solved photo camera (refcam/cax_vp.py) on Rare Grade/Cobalt Arms.jpg. Maker words and marks are our own.
# Moving: Trigger, Pump.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'cax_vp.py'\""))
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
    for s in ((1, -1) if both else (1,)): q = braid(L, r, m, dk); q2 = flipy(braid([(*CAM.proj(CAM.at_y(u, v, y)[0], -y, CAM.at_y(u, v, y)[1]), -y) for u, v, y in L], r, m, dk)); p += [q, q2] if s > 0 else [flipy(q), flipy(q2)]
    return p
def flipy(o):
    for v in o.data.vertices: v.co.y = -v.co.y
    o.data.flip_normals(); return o
def pipe(L, r, m, s, n=12):
    C = smoothp([mir(Q3(*q), s) for q in L], 8); return mat(tube_path('pip', C, r, m, n), m)
def fit(A, B, r, prof, m, s, n=40): return lathe3(mir(Q3(*A), s), mir(Q3(*B), s), [(t, r * k) for t, k in prof], m, n)
_grab('hmr_parts.py', 'zprism')
zpr = zprism

def arc(R, zc, n=12): return [(R * math.sin(math.pi / 2 * i / n), zc + R * math.cos(math.pi / 2 * i / n)) for i in range(1, n + 1)]
def SH(e=0): return hs(arc(20.5 + e, 13.4) + [(20.5 + e, -27), (19.0 + e, -30 - e), (16, -31.4 - e)])                                  # barrel shroud: round roof, flat walls
def SG(e=0): return hs([(3, 34.5 + e), (9 + e * .3, 33.8 + e), (14 + e * .6, 30.6 + e * .8), (18 + e * .8, 24), (20.6 + e, 13), (22 + e, -3), (22 + e, -58), (18.5 + e, -62 - e)])
def SB(e=0): return hs([(7.6 + e * .4, 34.6 + e), (10.6 + e * .8, 33.0 + e * .5), (22.6 + e, -3.4), (22.6 + e, -58), (19 + e, -62.2 - e)])
def SP(e=0): return hs([(21.6 + e, -32.4), (21.8 + e, -56), (20.8 + e, -63.4), (18 + e * .8, -69.4 - e * .4), (13.6 + e * .4, -73.4 - e * .8), (8, -74.8 - e)])
def skin_(sec, P, Y, m, x0=20, x1=-900): return cut(xprism(sec, x0, x1, m), yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT')      # layer that follows the section, cut to a traced side outline
def groove(o, sec, P, Y, dep, m): c = cut(xprism(sec(4), 30, -900, m), xprism(sec(-dep), 40, -910, m)); return cut(o, cut(c, yprism(tri(mx(P, Y)), -80, 80, m), op='INTERSECT'))
def widthx(o, L):                                                                          # half width scaled along the gun: L = [(x mm, factor)] front to back
    O0, ex, ey, ez = _ax(); k = ex.length_squared
    for v in o.data.vertices:
        d = v.co - O0; x = d.dot(ex) / k; f = L[0][1] if x >= L[0][0] else L[-1][1]
        for (a, fa), (b, fb) in zip(L, L[1:]):
            if b <= x <= a: f = fa + (fb - fa) * (a - x) / (a - b); break
        v.co += ey * (d.dot(ey) / k) * (f - 1)
    return o
def rust(o, u, v, r, sd, Y=22, k=1.0):                                                      # flaking rust: a cluster of ragged specks lying on the paint
    R = random.Random(sd); out = []
    for i in range(int(16 * k)):
        a, d = R.uniform(0, 6.28), abs(R.gauss(0, .5)) * r; q = R.uniform(.05, .3) * r * max(.25, 1 - d / r / 1.5); c = (u + d * math.cos(a) * 1.5, v + d * math.sin(a) * .7); n = R.randint(6, 9)
        P = [(c[0] + q * R.uniform(.55, 1.2) * math.cos(6.283 * j / n), c[1] + q * R.uniform(.5, 1.0) * math.sin(6.283 * j / n)) for j in range(n)]
        w = decal(o, P, Y, M['rst'] if i % 3 else M['rs2'], .08 + .01 * i); out.append(w)
    return out
def build_barrel():                                                                        # barrel, heat-blued muzzle collar, round top tube
    G, K, H, T_, C, S2 = M['gun3'], M['blk'], M['drk'], M['tub'], M['hbl'], M['stl2']; p = []
    p.append(bevel(lx(0, 0, [(3.4, 9.6), (3.4, 14.6), (1.6, 16.2), (-24, 16.2), (-24, 17.2), (-40, 17.2), (-40, 9.6)], H, 80), .4, 2, 28)); p.append(lx(0, 0, [(3.7, 13.6), (3.7, 15.4), (2.6, 15.4), (2.6, 13.6)], S2, 80)); p.append(lx(0, 0, [(-30, 0), (-30, 10), (-32, 10), (-32, 0)], K, 48))
    for a in range(12): t = math.pi / 6 * a; p.append(xprism([(9.8 * math.cos(t + d), 9.8 * math.sin(t + d)) if r else (8.4 * math.cos(t + d), 8.4 * math.sin(t + d)) for r, d in ((1, -.1), (0, -.06), (0, .06), (1, .1))], 1.0, -29, S2))
    o = xprism(SH(2.0), -1.6, -20.6, C); o = cut(o, xprism(SH(-1.4), 5, -9, H)); o = cut(o, lx(0, 0, [(5, 0), (5, 17.0), (-30, 17.0), (-30, 0)], H, 72)); o = bevel(o, .9, 3, 24); p.append(o); T = tree(o)
    q = xprism(SH(.8), -20.2, -23.4, G); p.append(bevel(q, .5, 2, 28)); addp(p, lnC(T, [(27.6, 318), (33.6, 350), (37.6, 386), (41, 424)], 1, M['bed'], .3, .0, 3), lnC(T, [(27.6, 318), (33.6, 350), (37.6, 386), (41, 424)], -1, M['bed'], .3, .0, 3))
    q = skin_(SH(-.5), [(160, 288), (172, 304), (190.4, 322.6), (380, 311.4), (581, 299.6), (586, 294), (588.6, 285), (589, 262)], 20, T_, -60, -400); p.append(bevel(q, .3, 2, 28))                 # round top tube
    return J('Barrel', p)
def build_shroud():                                                                        # blue / grey side armour with the circuit windows behind it
    B, G, K, H, CI, CD, BR, S2 = M['blu'], M['gry'], M['blk'], M['drk'], M['cir'], M['cdk'], M['brs'], M['stl2']; p = []; Y = 20.5; F = 15.6
    p.append(xprism(hs(arc(17.4, 13.4) + [(F, 2), (F, -28), (12, -30)]), -22, -352, CD))                                      # floor of the windows
    WT = [(103, 357.4), (160, 353.4), (350, 338.4), (368, 338.0), (400, 348), (430, 361.4), (444, 366.6), (458, 368.0), (470, 366.2), (480, 360.4), (500, 347.4), (524, 330.6), (531, 328.0), (538, 329.6), (608, 364.0)]
    top = [(84, 300), (84, 320), (88.6, 344), (94, 351.6), (103, 357.4)] + WT[1:] + [(640, 376), (640, 262), (589, 262), (588.6, 285), (586, 294), (581, 299.6), (380, 311.4), (190.4, 322.6), (172, 304), (160, 288)]
    o = skin_(SH(1.1), top, Y, G, -28, -400); o = tidy(o); o0 = _dup2(o); o = bevel(o, .6, 2, 26); p.append(o); T = tree(o)
    for D in ([(80, 290), (80, 360), (240, 360), (268, 340), (300, 344), (322, 330), (352, 336), (356, 300), (300, 285), (170, 280)], [(575, 285), (640, 262), (640, 376), (604, 364), (560, 342), (552, 332), (586, 322), (590, 305)], [(556, 303), (584, 301), (592, 318), (570, 326), (548, 318)]): p.append(decal(o0, D, Y, B, .06))
    bpy.data.objects.remove(o0)
    r_ = [(61, 300), (61, 424), (106, 424), (375, 398.6), (640, 376), (640, 361.8), (608, 364.4), (375, 384), (150, 402.6), (107, 406), (104, 400), (103, 368), (104, 358), (90, 352), (84, 330), (78, 300)]
    o = skin_(SH(.2), r_, Y, G, -20, -400); o = tidy(o); o0 = _dup2(o); o = groove(o, SH, cr([(78, 360.4), (95, 359.4), (99, 401.6), (80.6, 403.4)], 2, .2), Y, 2.2, H); o = bevel(o, .5, 2, 26); p.append(o); T2 = tree(o); p.append(decal(o0, [(150, 380), (150, 430), (640, 395), (640, 350)], Y, B, .06)); bpy.data.objects.remove(o0)
    for s in (1, -1):
        addp(p, lnC(T, WT, s, M['bed'], .34, .0, 5), lnC(T2, [(107, 406.6), (375, 384.6), (607, 365)], s, M['bed'], .34, .0, 6), lnC(T2, [(64, 330), (70, 372), (73, 401), (80, 409), (106, 407)], s, M['bed'], .34, .0, 4), lnC(T, [(191, 323.4), (380, 312.2), (580, 300.4)], s, M['bed'], .22, .0, 6))
        p.append(txr('D-2245 / V-ENG', (195.4, 334.6), (505, 316.0), 21.65, s, M['wht'], 14.6))
        for u in (207, 256, 281, 307, 333, 400, 446, 470, 494): c = CAM.at_y(u, 335 - (u - 195) * .06, 21.6); p.append(yprism([(c[0] - .34, c[1] - 9), (c[0] + .34, c[1] - 9), (c[0] + .34, c[1] + 9), (c[0] - .34, c[1] + 9)], s * 21.5, s * 21.95, B if u < 350 else G))    # stencil breaks
        for a, b in (((106, 344), (113, 338)), ((455, 357.6), (463, 355))):                        # slanted lens screws
            q = pl(pill(a, b, 3.4), 21.9, 1.2, .3, H, s, .6); p.append(q); q = pl(pill((a[0] + .6, a[1] - .8), (b[0] + .4, b[1] - .8), 2.3), 22.4, 1.2, .5, S2, s, .6); p.append(q)
        # circuit relief: raised lands with the channels left between them
        lands = [[(107, 362), (143, 359.6), (143, 368), (133, 369), (133, 366), (126, 366.6), (126, 376), (116, 377), (116, 372), (110, 372.4)], [(110, 379), (125, 378), (125, 391), (120, 391), (120, 387), (110, 388)], [(107, 398), (121, 396.6), (127, 396), (135, 395), (150, 398), (150, 402), (107, 405.4)], [(135, 374.6), (150, 373.4), (150, 383), (141, 383.6), (141, 389), (135, 390)], [(155, 359), (177, 357), (182, 352), (155, 354)], [(156, 366), (176, 361), (186, 359.4), (193, 363), (206, 363), (209, 369), (209, 380), (203, 388), (196, 386), (192, 382), (198, 380), (198, 370.6), (156, 374)], [(155, 381), (165, 380.4), (165, 392), (155, 393)], [(171, 380), (188, 379), (190, 385), (194, 392), (190, 399), (171, 400)], [(216, 361), (236, 360), (243, 353), (249, 358), (283, 356.6), (288, 360), (270, 366), (262, 366), (253, 364), (244, 366), (244, 368), (231, 370), (231, 374), (216, 372)], [(214, 382), (222, 380), (260, 388), (262, 391), (228, 394), (214, 394.6)], [(262, 373), (276, 371.4), (290, 366), (306, 366), (306, 372), (296, 374), (288, 382), (266, 382)], [(290, 352), (300, 349), (318, 348), (330, 350), (330, 355), (304, 356), (294, 360)], [(294, 380), (304, 377), (312, 372), (318, 362), (326, 358), (316, 376), (306, 388), (292, 389)], [(504, 352), (521, 340), (522, 358), (507, 361)], [(531, 344), (548, 340), (549, 356), (531, 358)], [(531, 332), (545, 338), (532, 341)], [(552, 344), (566, 348), (580, 357), (552, 358)], [(500, 366), (580, 360.4), (590, 362), (560, 367), (500, 371)]]
        for i, L in enumerate(lands): q = pl(L, F + 1.7 + .25 * (i % 3), 2.6, .45, CI, s, .7); p.append(bevel(q, .25, 1, 28)); p.append(rim(L + L[:1], F + 1.75 + .25 * (i % 3), s, M['crl'], .14))
        for u, v, r in ((140, 363, 1.6), (152, 391.6, 1.6), (239, 361, 1.7), (254, 368.6, 1.6), (279, 366.8, 1.7), (195, 391, 1.6), (226, 387.6, 1.7), (301, 379, 1.8), (541, 349, 1.6)): p.append(disc(u, v, F + 2.4, r, 1.2, s, K, 20)); p.append(disc(u, v, F + 1.9, r + .7, 1.4, s, M['crl'], 20))
        L = [(306, 388.6), (314, 377), (322, 365), (334, 356), (348, 348.6), (356, 346.6), (361, 347), (364, 340), (377, 341), (378, 348), (400, 350), (424, 361), (440, 368), (444, 374), (430, 372), (424, 370), (384, 372.6), (378, 368.6), (371, 375.6), (361, 368), (336, 369.4), (322, 372), (316, 382), (313, 388)]
        q = pl(cr(L, 1, .2), F + 3.0, 3.6, 1.0, BR, s, 1.0); p.append(bevel(q, .6, 3, 26)); q = pl(cr([(474, 365), (490, 352), (508, 338), (518, 334), (516, 345), (500, 351), (490, 364), (482, 366)], 1, .2), F + 3.0, 3.4, .9, BR, s, 1.0); p.append(bevel(q, .5, 3, 26))
        q = pl([(330, 371), (361, 369.6), (371, 377), (378, 370), (384, 373.6), (424, 371), (434, 379), (330, 387)], F + 2.4, 2.4, .5, CI, s, .8); p.append(bevel(q, .3, 2, 28)); q = pl([(391, 378), (418, 376), (420, 379.6), (391, 382)], F + 2.8, 1.2, .3, K, s, .6); p.append(q)
        for r, m, y in ((5.6, CI, 3.0), (4.4, K, 3.2), (3.9, CI, 3.5), (2.2, S2, 3.9), (1.2, K, 4.05)): p.append(disc(332.6, 381, F + y, r, 2.0, s, m, 40))
        for r, m, y in ((4.0, BR, 2.6), (3.0, K, 2.8), (2.4, BR, 3.1), (1.1, K, 3.3)): p.append(disc(436, 368.6, F + y, r, 2.0, s, m, 32))
        for u in (524, 527.6): q = pl([(u, 332), (u + 1.8, 331), (u + 2.2, 361), (u + .4, 361.4)], F + 2.6, 2, .3, M['crl'], s, .4); p.append(q)
    return J('Shroud', p)
def build_receiver():                                                                      # grey middle, blue rear, glowing web of drilled holes
    B, B2, G, K, H, S2 = M['blu'], M['bl2'], M['gry'], M['blk'], M['drk'], M['stl2']; p = []; Y = 22.0
    PG = [(612, 262), (767, 262), (768, 272), (772.6, 287.6), (782, 301), (792.4, 318.6), (806, 344), (815, 364.6), (816, 380), (818.6, 391), (820, 401), (817, 407), (806, 410), (791.6, 412.4), (697, 409), (690, 414), (560, 424), (560, 410.6), (697, 409), (690, 402), (661, 385.4), (640, 376.4), (612, 378)]
    PG = [(612, 262), (767, 262), (768, 272), (772.6, 287.6), (782, 301), (792.4, 318.6), (806, 344), (815, 364.6), (816, 380), (818.6, 391), (820, 401), (817, 407), (806, 410), (791.6, 412.4), (690, 419), (690, 402), (661, 385.4), (640, 376.4), (612, 378)]
    o = cut(rloft([(-338, SH(1.1)), (-385, SG()), (-600, SG())], G), yprism(tri(mx(PG, Y)), -80, 80, G), op='INTERSECT') if 0 else skin_(SG(), PG, Y, G, -330, -900); o = tidy(o)
    o = groove(o, SG, [(700, 262), (760, 262), (749, 276), (709, 280), (703, 270)], 16, 1.0, H)
    o = groove(o, SG, [(661, 385), (680, 370.4), (742, 366.8), (750, 370), (793, 404), (790, 420), (680, 424), (640, 400)], Y, 2.6, G)                                  # sunk lower bay
    o0 = _dup2(o); o = bevel(o, .7, 2, 26); p.append(o); T = tree(o); p.append(decal(o0, [(612, 262), (640, 262), (648, 300), (628, 316), (616, 345), (618, 368), (606, 372), (606, 300)], Y, B, .06)); bpy.data.objects.remove(o0)
    PB = [(767, 256), (958, 250), (964, 252), (1010, 274), (1010, 398), (820, 409), (818.6, 391), (816, 380), (815, 364.6), (806, 344), (792.4, 318.6), (782, 301), (772.6, 287.6), (768, 272)]
    o = skin_(SB(), [q for q in PB if q[0] <= 964 or 1] , Y, B, -380, -603); o = tidy(o)
    R1 = hs([(7.6, 34.6), (10.6, 33.0), (22.6, -3.4), (22.6, -58), (19, -62.2)]); R2 = hs([(8.2, 6.0), (11.4, 4.6), (22.0, -21.5), (22.0, -57.6), (18.6, -61.4)]); R3 = hs([(8.0, 2.4), (11.0, .6), (20.8, -22.5), (20.8, -57), (18, -60.6)])
    o2 = cut(rloft([(-603, R1), (-660, R2), (-668, R3)], B), yprism(tri(mx([(940, 240), (1040, 270), (1056, 291), (1063, 312), (1062.4, 326), (1055, 333), (1035, 339), (1004, 343.4), (996, 348), (993.6, 355), (1003, 370), (1006, 392), (940, 400)], Y)), -80, 80, B), op='INTERSECT'); o2 = tidy(o2)
    HO = [([pill((845.6, 334), (858, 344), 7.6)], 0), ([pill((903.6, 329.6), (905, 331.6), 8.6)], 0), ([pill((890.4, 353), (890.8, 354), 6.8)], 0), ([pill((929, 344), (933, 341), 7.6)], 0), ([pill((948.6, 322), (949.4, 324), 7.2)], 0)]
    LK = [[(893, 349), (898, 338), (901, 339), (897, 351)], [(909, 336), (916, 339.6), (914, 342), (906, 339)], [(934, 336), (946, 328), (948, 330.6), (937, 339)], [(926, 348), (927, 358), (930, 358), (934, 348)], [(860, 348), (866, 346), (867, 349), (862, 351)]]
    for L in LK: o = groove(o, SB, cr(L, 1, .2), Y, 1.6, H)
    for (P,), _ in HO: o = groove(o, SB, P, Y, 4.2, H)
    p += [bevel(o, .6, 2, 26), bevel(o2, .6, 2, 26)]; T = tree(o); T2 = tree(o2)
    for s in (1, -1):
        for (P,), _ in HO: c = (sum(q[0] for q in P) / len(P), sum(q[1] for q in P) / len(P)); I = [(c[0] + (u - c[0]) * .86 - 1.0, c[1] + (v - c[1]) * .86) for u, v in P]; q = pl(I, 20.6, 1.6, .7, M['cyn'], s, .6); GLW.append(bevel(q, .5, 3, 26)); p.append(rim(P + P[:1], 22.7, s, M['bed'], .16))
        addp(p, lnC(T, [(812, 264), (818, 267), (830, 275.6), (955, 266)], s, K, .4, .0, 4), lnC(T2, [(962, 265.6), (985, 264.6), (996, 285), (1004, 292.6), (1012, 288), (1015, 279)], s, K, .4, .0, 4), lnC(T, [(824, 395), (853, 391), (858, 390), (868, 374), (878, 370.6), (955, 363)], s, K, .42, .0, 4), lnC(T2, [(962, 362.4), (966, 364), (973, 379.6), (999, 377)], s, K, .42, .0, 4), lnC(T, [(906, 391), (930, 386), (958, 382.4)], s, K, .34, .0, 5), lnC(T2, [(962, 382), (1000, 377)], s, K, .34, .0, 5), lnC(T, [(858, 389), (868, 373), (878, 369.6), (955, 362)], s, M['bed'], .2, .0, 4))
        addp(p, lnC(T, [(768.6, 272), (773, 287.6), (782.6, 301), (793, 318.6), (806.6, 344), (815.6, 364.6), (816.6, 380)], s, M['bed'], .34, .0, 4))
        for u, v in ((808, 330), (855.6, 385)): bolt(u, v, 22.7, 2.5, s, p)
        bolt(978, 374, 22.6, 2.5, s, p)
        # grey lower bay: sill plate, tube window lip, pressure light
        q = pl([(658, 385.6), (741, 380.6), (791, 412.0), (697, 418), (700, 409)], 20.6, 3, .9, G, s, 1.0); q = pl([(661, 385.2), (742, 381), (757, 392), (791, 411.6), (690, 419.6), (697.6, 409)], 20.9, 4, .9, G, s, 1.0); p.append(bevel(q, .5, 2, 28))
        q = pl(pill((697.6, 390.4), (739, 386.4), 6.0), 21.4, 1.6, .5, K, s, .6); p.append(q); q = pl(pill((702, 389.8), (738, 386.2), 3.6), 21.7, 1.6, .5, M['tel'], s, .6); p.append(bevel(q, .3, 2, 28))
        q = pl([(792, 369.6), (801, 368.6), (801.6, 379), (796, 385), (792.6, 379)], 22.6, 1.4, .3, M['pch'], s, .6); p.append(q)
        p.append(txr('COBALT WORKSHOP', (628.6, 348.4), (772, 338.4), 22.1, s, M['whg'], 7.4)); p.append(txr('FIELD-GRADE / LOT 4', (628.6, 364.0), (772, 353.4), 22.1, s, M['whg'], 7.4))
    TG = tree(p[0])
    for s in (1, -1): addp(p, lnC(TG, [(690, 266.6), (703, 271), (709, 280.6), (749, 277.4), (745, 272)], s, M['bed'], .3, .0, 4), lnC(TG, [(613, 378.4), (640, 377), (680, 371), (742, 367.4), (752, 372), (775, 369), (814, 366.4)], s, M['bed'], .3, .0, 4))
    for u, v in ((591.6, 305), (749.6, 289.8)): q = CAM.at_y(u, v, 20); [p.append(ycm(q[0], q[1], 2.4, s, 12, 20.2 if u > 600 else 21.0, H, 32)) for s in (1, -1)]
    p += rust(o, 842, 317, 9, 3, 22.6, 1.4)
    p += [xprism(hs([(14, 30), (18, 0), (18, -56), (14, -58)]), -470, -640, H)]                                                 # dark core behind the holes
    return J('Receiver', p)
def build_tube():                                                                          # magazine tube, heat-blued cap and flared collar
    K, H, T_, C, S2 = M['blk'], M['drk'], M['tub'], M['hbl'], M['stl2']; p = []; z = -44.6
    p.append(lx(0, z, [(-20, 0), (-20, 11.4), (-20.6, 12.0), (-640, 12.0), (-640, 0)], T_, 64))
    r = 12.9; o = lx(0, z, [(13.4, 0), (13.3, 4), (12.2, 7.2), (9.8, 10), (6.6, 12), (3, r), (-16, r), (-16, 0)], C, 96)
    for i in range(8):
        a = 2 * math.pi * (i + .5) / 8; ca, sa = math.cos(a), math.sin(a); f = lambda d, h: (d * ca - h * sa, z + d * sa + h * ca); o = cut(o, xprism([f(7.6, -1.1), f(20, -1.1), f(20, 1.1), f(7.6, 1.1)], 20, 4.6, K))
    p.append(bevel(o, .4, 2, 28)); p.append(lx(0, z, [(-12, 0), (-12, 13.6), (-16, 13.6), (-16, 0)], K, 64))
    o = lx(0, z, [(4, 13.6), (4, 16.6), (-30, 16.6), (-44, 16.6), (-44, 13.6)], C, 96); o = cut(o, yprism(tri(mx([(-10, 410), (60, 410), (57.6, 426), (52, 444), (45, 461), (36, 474.6), (29, 479), (26, 495), (-10, 495)], 9)), -60, 60, K)); p.append(bevel(tidy(o), .5, 2, 26))
    for x in (-352, -372): p.append(lx(0, z, [(x, 11), (x, 13.4), (x - 5, 13.4), (x - 5, 11)], H, 64))
    return J('Tube', p)
def build_pump():                                                                          # fore-end: grey shell over a ribbed rubber grip
    G, K, R_, H = M['gry'], M['blk'], M['rub'], M['drk']; p = []; Y = 21.6
    P = [(112, 423), (100, 430), (88, 444), (79, 460), (73, 478), (70.6, 508), (572, 470), (581, 452), (594, 447.6), (594.4, 438), (592, 432), (570, 421), (514, 386), (400, 396)]
    chf = lambda: lx(0, -44.6, [(20, 0), (20, 14.4), (-400, 14.4), (-400, 0)], K, 48); ch2 = xprism(hs([(14.4, -20), (14.4, -44.6)]), 20, -400, K)
    o = skin_(SP(), P, Y, G, 0, -420); o = cut(o, chf()); o = cut(o, ch2); o = tidy(o); GP = [(108.6, 447.4), (200, 439.4), (292, 430.4), (303, 430.0), (312, 432.6), (340, 443.6), (368, 454.6), (380, 455), (394, 452.4), (402, 449), (440, 428), (462, 415.4), (470, 413.4), (524, 409.4), (531, 410.6), (580, 448.4), (582, 470), (86, 520), (88, 490), (92, 472), (99, 458)]
    o = groove(o, SP, GP, Y, 1.6, K); p.append(bevel(o, .6, 2, 26)); T = tree(o)
    c = (300, 470); GI = [(u + (1.1 if u < 300 else -1.1) * (1 if abs(u - 300) > 150 else 0), v + (1.1 if v < 460 else 0)) for u, v in GP]; g = skin_(SP(.2), GI, Y, R_, 0, -420); g = cut(g, chf()); g = tidy(g)
    for u, v in ((154, 453), (176, 451), (196.6, 449), (217, 447), (238, 445), (258, 442.6), (278.6, 441), (299, 440), (319, 446), (338.6, 453.4), (356, 461), (428, 447.4), (446, 436.4), (464.6, 425), (483, 422), (501, 420), (518, 418)): g = groove(g, SP, cr([(u - 3.6, v), (u + 3.6, v - .4), (u + 4.4, 520), (u - 3.4, 520)], 1, .25), Y, 1.0, K)
    p.append(bevel(g, .45, 2, 26)); T2 = tree(g)
    for s in (1, -1): addp(p, lnC(T, [(109, 446.4), (292, 429.4), (304, 429), (340, 442.6), (368, 453.6), (382, 454), (396, 451), (440, 427), (464, 413.4), (524, 408.4), (532, 409.6), (581, 448)], s, M['bed'], .22, .0, 5), lnC(T, [(515, 388.4), (571, 422.6), (592, 433.6)], s, M['bed'], .3, .0, 5), lnC(T, [(111, 425), (89, 445), (80, 461), (74, 480), (72, 500)], s, M['bed'], .3, .0, 4))
    x0 = Xp(590, 436, 12); q = xprism(hs([(17, -44), (18.6, -55), (16, -66), (9, -71.4)]), x0 + 40, x0 - 3.4, H); p.append(bevel(cut(q, chf()), .8, 2, 28)); return J('Pump', p)
def build_optic():                                                                         # front clamp rail, open reflex sight on its riser, front post
    G, K, H, S2, D = M['gu4'], M['blk'], M['drk'], M['stl2'], M['gyd']; p = []; Y = 17.0
    x = lambda u, v=250, y=21: Xp(u, v, y)
    # rail body with a pointed plough nose
    o = xprism(hs([(9.4, 52.2), (14.4, 50.4), (21, 43.4), (21, 36.4), (17, 33.6), (17, 26)]), x(720, 240, 0) + 2, x(843, 245), D); xn = x(736, 250); N = [(xn + 13.4, 0), (xn + 13.4, 9), (xn, 21.4), (xn - 200, 30), (xn - 200, 0)]
    o = cut(o, zpr([(a, b) for a, b in N] + [(a, -b) for a, b in N[::-1]], 0, 90, D), op='INTERSECT'); o = cut(o, yprism(tri(mx([(727, 285), (738, 262), (745, 259.6), (860, 251.6), (860, 290)], 21)), -60, 60, K)); o = bevel(tidy(o), .7, 2, 26); p.append(o); T = tree(o)
    a, b = x(752, 236, 9), x(840, 232, 9); o = xprism(hs([(6.8, 54.6), (9.2, 53.4), (9.2, 47), (6, 46)]), a, b, D)
    for u in (770, 790, 806, 822): xx = x(u, 235, 9); o = cut(o, xprism(hs([(12, 60), (12, 51.6)]), xx, xx - 4.6, K))
    p.append(bevel(o, .5, 2, 28)); q = cq([(733, 240), (746, 236.6), (751, 233.4), (822, 231), (824, 236), (760, 240), (748, 243)], 9, 5, 1.6, G, r=1.0); p.append(q)
    for s in (1, -1):
        addp(p, lnC(T, [(737, 250), (842, 243.6)], s, M['bed'], .3, .0, 6), lnC(T, [(720, 242), (736, 250), (729, 276)], s, M['bed'], .3, .0, 4))
        q = pl(cr([(744.6, 263.4), (780, 260.4), (780.6, 263.4), (777, 266.6), (749, 269.4), (744, 267)], 1, .2), 19.4, 5, 1.0, G, s, .8); p.append(bevel(q, .4, 2, 28))
        for u, v, r in ((781, 240, 2.0), (798, 238.6, 2.6), (806, 237.6, 1.6)): q = CAM.at_y(u, v, 17); p.append(disc(u, v, 17.6, r, 4, s, H, 24))
    xa, xb = x(840, 250, 14), x(944, 246, 14); p.append(bevel(xprism(hs([(9.6, 38.4), (13, 36.6), (13, 31), (9, 27)]), xa + 6, xb, D), .6, 2, 28))
    for i in range(3): q = xprism(hs([(9.4, 41), (12, 39.6), (12, 36)]), x(921 + i * 8, 246, 12), x(926 + i * 8, 246, 12), D); p.append(bevel(q, .4, 1, 28))
    # riser and clamp
    P = [(861.6, 242.6), (919, 238.8), (919.6, 255.4), (862, 259.4)]; o = cq(P, 15.4, 15.4, 1.4, D, r=1.0); p.append(bevel(o, .6, 2, 28)); o = cq([(848, 239.6), (936, 233.4), (937, 241), (849, 247)], 12.6, 12.6, 1.4, H, r=1.0); p.append(o)
    # hood
    W = 14.6; PS = [(863.6, 239.4), (866, 199), (868, 192), (873, 188.2), (884, 188.8), (888, 193.4), (890, 203), (894, 209.4), (901, 217.4), (906, 219), (916, 218.6), (939, 218), (940.6, 220), (940.6, 233.6), (900, 237)]
    z1 = Zp(870, 188.4, W); zb = Zp(870, 239, W); o = solid([(u, v - (3 if v < 194 else 0)) for u, v in PS], W, [(8.6, z1 + 1.6), (12.4, z1 - .2), (14.2, z1 - 4), (W, z1 - 9), (W, zb - 2)], D)
    zw0, zw1 = Zp(866, 226.6, W), Zp(866, 195, W); w_ = [(8.2, zw1 + 1.4), (11.6, zw1 - .6), (12.8, zw1 - 4.6), (12.0, zw0 + 2.4), (9.4, zw0)]; o = cut(o, xprism(hs(w_), -400, -700, H)); o = cut(o, xprism(hs([(10.8, zw0 + 12), (10.8, zw0 - 3.6)]), Xp(904, 220, W), Xp(921, 220, W), K)); o = soft(o, .9, 24); p.append(o); T = tree(o); xl = Xp(872, 210, W); OPX['x'] = xl; OPX['c'] = (0, (zw0 + zw1) / 2)
    GPN.append(xprism(hs([(8.2, zw1 + 1.2), (11.5, zw1 - .7), (12.7, zw1 - 4.6), (11.9, zw0 + 2.4), (9.4, zw0 + .1)]), xl + .5, xl - .5, M['lens'])); p.append(xprism(hs([(3.4, zw0 + 1.8), (3.8, zw0 + .3), (3.8, zw0 - 1)]), Xp(925, 220, 8), Xp(931, 220, 8), K))
    p.append(xprism(hs([(5, zb + 3.6), (5, zb + 1)]), Xp(863, 235, W) + .8, Xp(863, 235, W) - 2, S2)) if 0 else None
    for s in (1, -1):
        q = pl(cr([(873, 236.6), (874, 230.4), (879, 226.8), (902, 224.8), (906, 227), (906.4, 234.6)], 1, .2), W + .8, 2, .6, D, s, .9); p.append(bevel(q, .4, 2, 28)); p.append(rim([(873, 236.8), (874, 230.2), (879, 226.4), (902, 224.4), (906.4, 226.8), (906.8, 234.8)], W + .12, s, K, .4)); q = pl(pill((888, 232.4), (894, 231.8), 2.8), W + 1.4, 1.2, .4, H, s, .6); p.append(q)
        for u, v, r in ((867.4, 233.4, 1.5), (914.6, 228.6, 1.8)): sc(u, v, W, r, s, p)
        sc(869, 251.2, 15.4, 2.2, s, p); addp(p, lnC(T, [(867, 200), (864.6, 237)], s, M['bed'], .24, .0, 4), lnC(T, [(888.6, 200), (893, 208.6), (902, 217.6)], s, M['bed'], .24, .0, 3))
        gc = CAM.at_y(877, 210.4, W); GP_ = [(gc[0] + r * math.cos(t), gc[1] + r * math.sin(t)) for k in range(10) for r, d in ((3.6, -.24), (4.5, -.15), (4.5, .15), (3.6, .24)) for t in [2 * math.pi * k / 10 + d]]; q = yprism(GP_, s * (W - .3), s * (W + .22), M['whg']); q = cut(q, ycm(gc[0], gc[1], 2.9, s, W - 2, W + 2, M['whg'], 32)); p.append(q); [p.append(disc(877 + dx, 210.4 + dy, W + .22, rr, .5, s, M['whg'], 16)) for dx, dy, rr in ((0, 1.6, 1.0), (-2.4, -1.0, .5), (0, -2.2, .5), (2.4, -1.0, .5))]
    # front post on the shroud
    o = cq([(85.6, 303.6), (85.6, 296), (87.6, 292), (86.6, 262), (88.6, 256), (94, 251.4), (114, 249.8), (118.6, 252), (138, 286), (142, 288.6), (159, 287.4), (162.6, 290), (164, 302.4)], 6.6, 6.6, 1.0, D, r=1.0); o = cut(o, yprism(tri(mx(cr([(96, 282), (99, 280.4), (123, 279.4), (125, 282), (124, 289.4), (121, 291.4), (99, 293), (96.6, 290)], 1, .25), 6.6)), -60, 60, D)); p.append(bevel(o, .7, 2, 26))
    q = cq([(88, 297.4), (163.6, 296.4), (164.6, 303), (142, 304.6), (142, 311), (117, 312.4), (115.6, 306), (90, 307)], 8.4, 8.4, 1.0, D, r=.8); p.append(bevel(q, .5, 2, 28)); return J('Optic', p)
def build_trigger(): return J('Trigger', [bevel(cq([(936, 405), (955, 403), (956, 412), (951, 422), (949, 434), (945, 440.6), (938, 442), (934.6, 439), (940, 430), (942, 418), (940, 410)], 4.6, 4.6, 1.6, M['gyd'], r=1.4), .8, 3, 28)])
def build_grip():                                                                          # grey pistol frame with rubber front and back straps
    G, R_, K, H, S2 = M['gry'], M['rub'], M['blk'], M['drk'], M['stl2']; p = []; Y = 14.6
    P = [(1012, 384), (1062, 380), (1064, 392), (1057, 396), (1052, 405), (1049, 420), (1050, 431), (1058, 446), (1067, 464), (1075, 486), (1079, 506), (1081, 520), (1064, 536), (1046, 547), (1032, 551), (1020, 550), (1010, 544), (1008.6, 535), (1005, 528), (999, 505), (990, 485), (976, 464), (958, 449), (948, 440), (950, 436), (980, 432), (1006, 418), (1012, 412)]
    o = cq(P, Y, Y, 4.6, G, r=1.4); o = soft(o, 2.0, 24); p.append(o); T = tree(o)
    F = [(952, 446), (962, 449.4), (990, 449), (1010, 449.4), (1019, 455), (1034, 477), (1046, 500), (1053, 523), (1050, 530), (1036, 539), (1020, 540), (1011, 536), (1003, 526), (997, 503), (988, 484), (974, 463)]
    B_ = [(1054, 400), (1040, 406), (1029, 416), (1024, 428), (1026, 441), (1037, 460), (1052, 480), (1061, 502), (1066, 531), (1082, 519), (1080, 505), (1076, 485), (1068, 463), (1059, 445), (1051, 430), (1050, 418)]
    for Q in (F, B_): q = cq(cr(Q, 1, .2), Y + .7, Y + .7, 5.0, R_, r=1.2); q = soft(q, 1.6, 24); p.append(q)
    for s in (1, -1):
        for Q in ([(992, 452), (1010, 452), (1018, 457), (1032, 478), (1044, 501), (1050, 523), (1040, 533), (1020, 534), (1008, 516), (1002, 494), (994, 474)], [(1049, 408), (1040, 411), (1031, 419), (1029, 430), (1041, 455), (1056, 480), (1064, 505), (1068, 524), (1076, 518), (1074, 500), (1068, 478), (1056, 452), (1047, 432)]): p.append(tread(Q, Y + .7, s, M['rb2'], 2.5, .85))
        addp(p, lnC(T, [(953, 443), (990, 446.4), (1011, 446.4), (1022, 453), (1037, 476), (1050, 500), (1056, 524), (1052, 533), (1036, 542.6), (1016, 543)], s, K, .5, .0, 4), lnC(T, [(1050, 401), (1036, 406), (1026, 416), (1021, 428), (1023, 442), (1034, 461), (1049, 482), (1058, 503), (1063, 533)], s, K, .5, .0, 4)); bolt(1059.6, 527.6, Y + .1, 1.9, s, p); bolt(1040.6, 418, Y + .8, 1.9, s, p)
    q = cq([(1009, 541), (1026, 551), (1040, 551), (1054, 544), (1066, 533), (1078, 524), (1107, 512), (1110, 516), (1107, 526), (1094, 536), (1055, 558), (1040, 567), (1028, 567), (1021, 560), (1016, 549), (1010, 546)], 15.4, 15.4, 3.4, G, r=1.6); p.append(bevel(q, 1.2, 3, 26)); q = cq([(1078, 508), (1104, 505), (1111, 510), (1110, 516), (1080, 524)], 9.0, 11.6, 3, G, r=1.4); p.append(bevel(q, 1.0, 2, 26))
    # trigger housing
    o = cq([(908, 397), (1010, 389), (1011, 414), (1002, 421), (984, 430), (960, 438), (950, 437), (954, 432), (958, 424), (956, 402), (925, 424), (914, 420), (908, 408)], 9.4, 9.4, 1.6, H, r=1.0); o = cut(o, yprism(tri(mx([(961, 398), (970, 393), (982, 395), (987, 402), (984, 414), (975, 421), (959, 428), (956, 418)], 9.4)), -60, 60, K)); p.append(bevel(tidy(o), .6, 2, 26)); p.append(cq([(968, 392), (980, 394), (985, 402), (982, 413), (974, 420), (972, 412), (975, 402)], 6, 6, 1, M['gyd'], r=.8))
    p.append(cq([(908, 396), (957, 393), (958, 402), (936, 408), (926, 424), (917, 421), (909, 410)], 7.4, 7.4, 2.0, H, r=1.4))
    for s in (1, -1): bolt(998, 411.6, 9.6, 3.9, s, p); p.append(rim([(960, 429), (976, 421), (985, 414), (988, 402), (983, 394.6)], 9.5, s, M['bed'], .26))
    return J('Grip', p)
def build_stock():                                                                         # grey tail block and falling beam with a dark spine
    G, B, K, H, D, S2 = M['gry'], M['blu'], M['blk'], M['drk'], M['gyd'], M['stl2']; p = []; Y = 19.0
    P = [(1036, 276), (1052, 284), (1090, 302), (1118, 316), (1126, 323), (1134, 342), (1150, 368), (1140, 398), (1095, 381), (1088, 379.6), (1078, 383), (1062, 394), (1052, 390.6), (1007, 392), (1005, 376), (1002, 367), (995, 357), (995, 350), (999, 345), (1006, 343), (1036, 339.6), (1056, 334), (1063, 327), (1063.6, 312), (1057, 291), (1048, 284)]
    o = cq(P, Y, Y, 6.0, G, r=1.4); o = soft(o, 2.0, 22); o = widthx(o, [(Xp(1062, 330, 18), 1.0), (Xp(1134, 350, 12), .62), (-1000, .62)]); p.append(o); T = tree(o)
    Yb = 11.4; Q = [(1118, 332), (1132, 342.6), (1280, 408), (1340, 434), (1350, 452), (1351, 484), (1346, 491.6), (1300, 475), (1200, 436.6), (1096, 382), (1080, 372)]; o2 = cq(Q, Yb, Yb, 4.4, G, r=1.4); o2 = soft(o2, 1.8, 22); p.append(o2); T2 = tree(o2)
    q = cq([(1112, 322), (1126, 325), (1262, 391.6), (1290, 412), (1280, 424), (1120, 350)], 0, 5.4, 1.4, D, r=1.0); p.append(bevel(q, .6, 2, 28))
    for s in (1, -1):
        for u, v, y, r, t in ((1005, 355.4, 19.0, 3.0, 0), (1146, 373.6, Yb, 3.2, 1), (1333.6, 456, Yb, 2.8, 1)): bolt(u, v, y, r, s, p)
        q = CAM.at_y(1075.6, 314, 17); p.append(ycm(q[0], q[1], 2.0, s, 9, 17.0, H, 24))
        addp(p, lnC(T, [(1007, 389.6), (1050, 385.6), (1060, 390)], s, K, .4, .0, 4), lnC(T2, [(1280, 419), (1303, 428), (1306, 431)], s, K, .3, .0, 4), lnC(T, [(1000, 344), (1036, 338.4), (1056, 333)], s, M['bed'], .3, .0, 4))
    p += rust(o, 1069, 334, 7, 5, 17, 1.0); p += rust(o, 1102, 340, 9, 6, 14, 1.3); p += rust(o2, 1300, 460, 12, 7, Yb, 1.6); p += rust(o2, 1268, 445, 4, 8, Yb, .5); return J('Stock', p)
def build_butt():                                                                          # blue upright, rubber pad, clamped cheek rest
    B, K, H, R_, D, G = M['blu'], M['blk'], M['drk'], M['rub'], M['chk'], M['gu4']; p = []; Y = 11.0
    P = [(1280.6, 233), (1363, 231.6), (1361.4, 240), (1345, 268), (1322, 293), (1314.6, 312), (1314.6, 328), (1321, 350), (1334, 398), (1342, 432), (1348, 450), (1340, 446), (1281, 411), (1263, 392), (1274, 345), (1288, 290), (1291.6, 268), (1290.6, 254), (1286, 246.6), (1280.6, 242.6)]
    o = cq(P, Y, Y, 3.6, B, r=1.4); o = soft(o, 1.8, 22); o = crown(o, [(-60, 1.0), (-20, .92), (10, 1.0), (24, 1.24), (40, 1.24)]); p.append(o); T = tree(o)
    q = cq([(1362, 239), (1363, 244), (1360.6, 258), (1352, 284), (1348.6, 310), (1345.4, 370), (1346, 412), (1349, 446), (1352, 477), (1349, 470), (1342, 434), (1333, 398), (1320, 350), (1313.6, 328), (1313.6, 312), (1321, 293), (1344, 268)], Y + .8, Y + .8, 3.6, R_, r=1.4); q = soft(q, 1.6, 22); p.append(q)
    ZT = 18.2; R = 17.6; a = arc(R, ZT - R, 14); i_ = arc(R - 3.4, ZT - R, 14); PC = [(1108, 240), (1122, 262), (1141, 262.6), (1150, 278), (1165, 291.6), (1218, 287.4), (1226, 289), (1231, 294), (1243, 316), (1272, 318), (1280, 300), (1288, 286), (1288, 268), (1283, 258), (1270, 250), (1260, 240)]
    o = xprism(hs(a + [(R, -34)]), -725, -905, D); o = cut(o, xprism(hs(i_ + [(R - 3.4, -40)]), -700, -862, H)); o = cut(o, yprism(tri(mx(PC, R)), -60, 60, D), op='INTERSECT'); p.append(bevel(tidy(o), 1.0, 3, 24)); T3 = tree(p[-1])
    A = [(1146, 282), (1150, 298), (1160, 316), (1170, 319.4), (1180, 321.6), (1210, 319.4), (1219, 326), (1228, 340), (1240, 347.6), (1266, 361), (1280, 364.6), (1285, 361), (1292, 334), (1300, 288), (1296, 281.6), (1288, 280.6), (1262, 290), (1224, 283), (1160, 285)]
    q = cq(A, 10.4, 10.4, 2.4, D, r=1.4); q = cut(q, yprism(tri(mx(cr([(1262, 320.6), (1272, 319), (1268, 339), (1260, 334.4)], 1, .2), 10.4)), -60, 60, H)); q = pocket(q, cr([(1282, 301), (1289, 303.6), (1287, 328), (1281, 346), (1276, 349), (1270, 342), (1276, 320)], 1, .2), 10.4, 4.6, H); q = pocket(q, cr([(1176, 301), (1214, 298.6), (1215, 308.6), (1181, 313)], 1, .25), 10.4, 2.4, H); p.append(bevel(tidy(q), .9, 2, 24))
    for s in (1, -1):
        bolt(1263.6, 303.6, R, 4.0, s, p, G); bolt(1323, 332.6, Y + .9, 2.6, s, p)
        p.append(tread([(1356, 262), (1346, 274), (1326, 296), (1319, 312), (1319, 328), (1326, 350), (1338, 398), (1344, 420), (1342, 370), (1345, 310), (1349, 284)], Y + .8, s, M['rb2'], 2.6, .75)); addp(p, lnC(T, [(1284, 236.6), (1312, 238.6), (1340, 236.6)], s, M['bed'], .4, .0, 4), lnC(T3, [(1141, 263.6), (1150, 278.6), (1166, 290.6)], s, M['bed'], .3, .0, 3))
    p += rust(o, 0, 0, 1, 1) if 0 else []; b = p[0]; p += rust(b, 1347, 238, 8, 11, Y, 1.0); p += rust(b, 1292, 376, 8, 12, Y, 1.0); return J('Butt', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('cax_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate((('blu', '#4a6796', '#3d5886', dict(metal=.4, rough=.42, wear='#b9c6d6', edge=1.5, dirt=.7, patch=.1)), ('bl2', '#33496f', '#2b3f61', dict(metal=.4)), ('gry', '#7f8b91', '#717d83', dict(metal=.45, rough=.44, wear='#d4dade', edge=1.6, dirt=.7, patch=.12)), ('gun3', '#77797a', '#686a6b', dict(edge=1.4)), ('gu4', '#6a6b69', '#5d5e5c', dict(metal=.75, rough=.42, wear='#b6b6b0', edge=1.3)), ('gyd', '#4d4d4a', '#434340', dict(wear='#96958e', edge=1.2)), ('drk', '#252728', '#1e2021', dict(metal=.6, rough=.5, wear='#5a5e60')), ('stl2', '#a2a4a6', '#929496', dict(metal=.92, rough=.32, wear='#e2e2e0')), ('tub', '#5b5c62', '#4d4e55', dict(metal=.8, rough=.36, wear='#9c9da2', edge=.8, dirt=.5)), ('hbl', '#50508a', '#93755c', dict(metal=.85, rough=.36, wear='#c0b0a0', edge=1.0, dirt=.2, patch=.55)), ('cir', '#4a4a42', '#3e3e37', dict(metal=.5, rough=.5, wear='#8d8a7a', edge=1.2)), ('cdk', '#1b1b18', '#151513', dict(metal=.3, rough=.7, wear='#38362f')), ('crl', '#a59c84', '#8f8770', dict(metal=.7, rough=.42)), ('brs', '#b08d4c', '#94743a', dict(metal=.85, rough=.38, wear='#e2c88a', edge=1.2, dirt=.7)), ('rub', '#35383a', '#2d3032', dict(metal=.05, rough=.68, wear='#5e6264', edge=.7)), ('rb2', '#4a4c4a', '#404240', dict(metal=.05, rough=.7, wear='#6a6c6a', edge=.5)), ('chk', '#56564f', '#4a4a44', dict(metal=.35, rough=.55, wear='#8d8c82', edge=1.0)), ('wht', '#dfe4e6', '#cdd3d6', dict(metal=.05, rough=.5, wear='#8a9aa8', patch=.1)), ('whg', '#cdd3d4', '#bcc3c5', dict(metal=.05, rough=.5, wear='#8d979b')), ('tel', '#35625f', '#2a504d', dict(metal=.3, rough=.35, wear='#6da39e')), ('pch', '#7d7466', '#6b6355', {}), ('rst', '#a2562a', '#7a3c1c', dict(metal=.05, rough=.8, wear='#c77a3e')), ('rs2', '#6d3519', '#552813', dict(metal=.05, rough=.85, wear='#a05a2c')), ('bed', '#ccd3d8', '#bcc4ca', dict(metal=.6, rough=.4, dirt=.1)))): M[n] = W_(n, a, b, 99300 + i, **k)
    energy('cyn', '#35f2ea', 1.0); M['lens'] = simple('cax_frs_gls', '#8fb4cc', rough=.05); M['pin'] = M['dk'] = M['gyd']; M['gy2'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR)]
    for n, f in (('Barrel', build_barrel), ('Shroud', build_shroud), ('Receiver', build_receiver), ('Tube', build_tube), ('Pump', build_pump), ('Optic', build_optic), ('Trigger', build_trigger), ('Grip', build_grip), ('Stock', build_stock), ('Butt', build_butt)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1028, 490); pr('TRIG', 944, 424); pr('FORE', 330, 455); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'COBALT ARMS', {}, {'Trigger': at3(Xp(946, 400), 0, Zp(946, 400)), 'Pump': at3(Xp(330, 450), 0, Zp(330, 450))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
