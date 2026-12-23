# BULLDAWG bullpup battle rifle (game id bdg, build id bwg). Traced through the solved photo camera (refcam/bwg_vp.py) on Rare Grade/Bulldawg.jpg. Maker words and marks are our own.
# Moving: Trigger, Magazine (= the glowing power cell, slides out to the loader's side with GlowDrum).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'bwg_vp.py'\""))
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
def build_barrel():
    G, L, D, K, S2, H = M['gun3'], M['gu4'], M['gyd'], M['blk'], M['stl2'], M['drk']; p = []
    o = xprism(hs(OC), 12, -575, G); o = cut(o, xprism(hs([(4.6, 20.6), (16.8, 2.8), (16.8, -2.9), (4.6, -20.6)]), 16, -152, H))
    F = [(-20, 352), (3, 366), (7, 373.6), (13, 385), (40, 391), (49, 397), (53, 404), (50, 411), (43, 418), (43, 434), (47, 440), (40, 444), (18, 455), (15, 459), (15, 465), (18, 469.6), (18, 480), (-20, 480)]; o = cut(o, yprism(tri([osf(*q) for q in F]), -60, 60, H))
    for Q in ([(79, 384), (86, 383), (89.6, 386), (91, 392), (91, 440), (96, 447), (94, 451), (85, 451), (78, 440), (72, 418), (76, 393)], [(114, 382), (122, 380), (126, 387), (138, 409), (137, 430), (129, 446), (120, 447), (110, 430), (108, 415), (113, 405)], [(140, 379), (149, 377), (153, 384), (165, 406), (164, 425), (156, 443), (147, 444), (141, 425), (146, 402)], [(166, 377), (175, 375), (179, 379), (187, 392), (202, 402), (202, 419), (190, 425), (183, 440), (172, 440), (170, 400)]): o = ocut(o, cr(Q, 1, .2), 3.0, H)
    o0 = tree(o)
    SL = [pill((314.5, 368.5), (369.5, 363.5), 7.6), pill((413.5, 358.8), (466.5, 353.2), 7.4), pill((515, 347), (648, 334), 7.8), pill((317, 418), (372, 411), 5.8), pill((415, 407), (469, 400.4), 5.8), pill((514, 395), (612, 384.4), 5.4)]
    for Q in SL: o = ocut(o, Q, 7.0, K)
    o = soft(o, .7, 24); p.append(o)
    for x, w in ((-22, 0), (-60, 0)): pass
    p.append(lx(0, 0, [(-141, 7.4), (-141, 10.4), (-143, 11.6), (-156, 11.6), (-156, 7.4)], D, 64)); p.append(lx(0, 0, [(-150, 0), (-150, 7.6), (-154, 7.6), (-154, 0)], K, 40))       # inner barrel seen through the ports
    for x in (-70, -100, -128): p.append(xprism(hs([(5, 21.6), (17.6, 3), (17.6, -3), (5, -21.6)]), x + 2.4, x - 2.4, D)) if 0 else None
    for u, w in ((93, 9), (137, 10), (161, 9), (187, 9)):                                  # baffles behind each port, bored through
        x = Xp(u, 414, 0); q = xprism(hs([(5.4, 21.4), (17.6, 3.0), (17.6, -3.1), (5.4, -21.4)]), x, x - w, H); q = cut(q, lx(0, 0, [(x + 6, 0), (x + 6, 6.4), (x - w - 6, 6.4), (x - w - 6, 0)], K, 48)); p.append(q)
    for x in (-146,): q = xprism(hs([(5.4, 21.4), (17.6, 3.0), (17.6, -3.1), (5.4, -21.4)]), x + 3, x - 3, D); q = cut(q, lx(0, 0, [(x + 6, 0), (x + 6, 11.2), (x - 6, 11.2), (x - 6, 0)], D, 48)); p.append(q)
    for s in (1, -1):
        for Q in SL: p.append(onb(Q + Q[:1], .05, L, s, .34))
        # worn swell plate where the hoses wrap round
        q = pl(cr([(610, 356.2), (672, 349.6), (682, 345), (689, 331), (700, 328.6), (736, 324.6), (800, 317.6), (873, 311), (874, 352), (800, 361), (758, 366), (738, 376), (702, 379), (690, 374.6), (678, 361.6), (610, 368.6)], 1, .2), 22.5, 8, .5, G, s, .6); p.append(bevel(q, .7, 2, 28))
    return J('Barrel', p)
def build_cables():
    C, C2, B, B2, S2, K, T_ = M['cbr'], M['cop3'], M['brs3'], M['brd3'], M['stl2'], M['blk'], M['tel']; p = []
    U = [(628, 335.4, 21.5), (640, 333.6, 22.5), (655, 328.5, 25), (680, 317.5, 29), (712, 313, 30.5), (742, 318, 30.5), (770, 328.4, 30), (786, 331.6, 29.5), (800, 331.6, 29.5), (815, 329.8, 29.5), (830, 328, 29.5), (846, 326, 29.5), (862, 324, 29.5)]
    W = [(630, 380.6, 18.6), (645, 379.4, 20), (662, 380, 23), (690, 383, 27.5), (720, 382, 29.5), (746, 372, 30.5), (775, 357.6, 30.5), (787, 353.4, 29.8), (800, 351.4, 29.5), (815, 349.4, 29.5), (830, 347.6, 29.5), (846, 345.6, 29.5), (862, 343.6, 29.5)]
    p += cab(U, 4.2, C, K) + cab(W, 4.2, C, K)
    for s in (1, -1):
        for A, E, y in (((603, 339.6), (634, 335), 21.3), ((604, 384.4), (636, 380), 18.4)):
            a, e = (*A, y), (*E, y); p.append(fit(a, e, 5.6, [(0, 0), (0, .66), (.08, .8), (.2, .8), (.22, .92), (.46, .92), (.48, .74), (.54, .74), (.56, 1), (.97, 1), (1, .9), (1, 0)], B, s))
            a2 = (A[0] - 1, A[1] + .1, y); p.append(fit((A[0] - 3, A[1] + .4, y), (A[0] + 4, A[1] - .6, y), 4.2, [(0, 0), (0, .8), (.2, 1), (.8, 1), (1, .8), (1, 0)], T_, s, 24))
        for v0, v1 in (((861, 324.2), (889, 320.6)), ((861, 343.8), (889, 340.4))):
            p.append(fit((*v0, 29.5), (*v1, 29.5), 5.8, [(0, 0), (0, .8), (.04, .86), (.1, .86), (.12, .78), (.16, .78), (.18, .88), (.26, .88), (.28, .8), (.34, .8), (.36, 1), (.9, 1), (1, .88), (1, 0)], B, s))
        p.append(pipe([(518, 354, 9), (526, 347.6, 13), (536, 344.6, 17), (560, 343, 20), (604, 339, 21.3)], 2.3, C2, s)); p.append(pipe([(516, 390, 9), (524, 393, 13), (536, 393.6, 16), (560, 390.6, 18), (606, 384.4, 18.4)], 2.3, C2, s))
        p.append(pipe([(800, 341, 28.5), (812, 339.4, 28.6), (850, 334.6, 28.6), (890, 330.4, 28.6)], 2.0, C2, s)); p.append(fit((800, 341, 28.5), (810, 339.8, 28.5), 3.2, [(0, 0), (0, .8), (.2, 1), (.7, 1), (1, .7), (1, 0)], T_, s, 24))
        for a, e in (((793, 332.6), (803, 331.4)), ((793, 352.4), (803, 351.2))): p.append(fit((*a, 29.5), (*e, 29.5), 5.9, [(0, .7), (0, .92), (.1, 1), (.9, 1), (1, .92), (1, .7)], S2, s, 40))
        q = pl(cr([(793.6, 335), (802.6, 334), (801, 341), (802.6, 349), (793.6, 350), (795.4, 342)], 1, .2), 33.0, 7, 1.0, S2, s, 1.0); p.append(bevel(q, .5, 2, 28)); q = pl([(794, 326), (802, 325), (802, 358), (794, 359)], 26, 8, 1, K, s, 1); p.append(q)
    return J('Cables', p)
def build_housing():
    B, B2, D, G, L, K, S2, H = M['blu'], M['bl2'], M['fra'], M['gun3'], M['gu4'], M['blk'], M['stl2'], M['drk']; p = []; Y = 30.0
    X0, X1 = Xp(888, 350, Y), Xp(994.6, 335, Y); print('BOX', round(X0, 1), round(X1, 1)); zt = Zp(940, 276, Y); zb = Zp(940, 374, Y); print('box z', round(zt, 1), round(zb, 1))
    o = xprism(hs([(22, zt + 2), (26, zt - 1), (28.6, zt - 9), (Y, zt - 19), (Y, zb + 3), (Y - 3, zb), (18, zb)]), X0, X1, B); o = soft(o, 1.2, 24); p.append(o); T = tree(o)
    q = xprism(hs([(20, zt), (24, zt - 4), (27, zt - 18), (27, zb + 6), (22, zb + 3)]), X0 + 4, X0 - 6, B2); p.append(bevel(q, 1, 2, 28))
    for s in (1, -1):
        q = pl([(903.6, 329.6), (974, 321), (972, 353.6), (903, 362)], Y + .8, 3, .7, L, s, 1.2); p.append(bevel(q, .3, 2, 28)); q = pl([(905.4, 331.4), (972.4, 323), (970.4, 351.8), (904.8, 360)], Y + 1.0, 2, .2, H, s, .8); p.append(q)
        for i in range(5):
            a, b = 906.6 + i * 13.5, 332.8 - i * 1.66; w = 9.6; f = lambda d: [(a + d, b + d), (a + w - d, b - 1.15 + d), (a + w - .7 - d, b + 24.6 - d), (a - .5 + d, b + 25.8 - d)]
            q = pl(f(-.9), Y + 1.5, 2, .4, B2, s, .6); p.append(q); q = pl(f(.4), Y + 1.6, 1, .1, M['tdk'], s, .3); p.append(q); GLW.append(pl(f(1.3), Y + 1.9, 1, .15, M['cyn'], s, .3))
        bolt(980, 312.4, Y - .2, 4.0, s, p); addp(p, lnC(T, [(976, 322), (988, 336), (991, 342)], s, K, .5, .0, 3), lnC(T, [(890, 322), (904, 321.6), (946, 318)], s, K, .6, .0, 3), lnC(T, [(973, 283), (973.6, 318), (977, 324)], s, K, .5, .0, 3))
        # copper feed from the sight down to the lamp panel, with its dark twin
        p.append(pipe([(983, 234, 26.4), (988, 241, 28.6), (987.4, 252, 29.6), (981, 266, 30), (975, 283, 30.6), (969, 298, 31.4), (961, 309, 31.8), (948, 315, 31.8), (925, 317.6, 31.8), (908, 319.6, 31.8)], 2.0, M['cop3'], s)); p.append(pipe([(985, 233, 25.6), (992, 243, 27.4), (991, 253, 28.8), (985, 266, 29.4), (978, 284, 30.2), (975, 292, 30.4)], 1.5, K, s)); p.append(fit((903, 320.4, 31.6), (912, 319, 31.6), 2.8, [(0, 0), (0, .8), (.2, 1), (.4, 1), (.45, .8), (.6, .8), (.65, 1), (.85, 1), (1, .7), (1, 0)], M['tel'], s, 24)); p.append(pipe([(886, 320.6, 29.6), (896, 321.4, 31), (905, 320.4, 31.6)], 1.3, S2, s))
        q = pl([(975, 293), (980, 292), (980, 298), (975, 299)], Y + .6, 2, .4, K, s, .6); p.append(q)
    # top deck: slanted plate the sight and the rail sit on
    xf = Xp(850, 270, 25.6); zd = Zp(913.5, 263.9, 26); zl = Zp(913.5, 273.4, 26); xr = -640; print('DECK', round(xf, 1), round(zd, 1), round(zl, 1))
    o = xprism(hs([(14, zd + 7.4), (25.6, zd), (26.4, zd - 1.4), (26.4, zl + 1), (24.6, zl), (14, zl)]), xf, xr, B); o = cut(o, yprism([(xf - 2, zd + 12), (xf + 8, zd + 12), (xf + 8, zd - 14), (xf + 3, zd - 14), (xf + 3, zd - 2)], -60, 60, B)); p.append(bevel(o, .9, 2, 26)); To = tree(o)
    q = xprism(hs([(13, zl + 1), (23.4, zl + 1), (23.4, zl - 4), (13, zl - 4)]), xf - 3, xr, K); p.append(q)
    for s in (1, -1): addp(p, lnC(To, [(852, 270), (975, 257.6)], s, M['bed'], .35, .0, 6))
    # five-port breather block between hoses and deck
    Yv = 23.0; o = cq([(833.6, 284.6), (880, 277), (892, 276), (892, 300), (880, 300.6), (835, 308), (831, 300)], Yv, Yv, 1.8, G, r=1.0); p.append(bevel(o, .6, 2, 28))
    for s in (1, -1):
        for i in range(5): p += [disc(845.8 + i * 6.1, 299.2 - i * .5, Yv + .15, 2.5, 1, s, L, 24), disc(845.8 + i * 6.1, 299.2 - i * .5, Yv + .3, 2.0, 1, s, M['tdk'], 24)]
    # rounded gas knob on the nose, its collar and the block behind it
    x = lambda u: Xp(u, 283, 11); zc = 33.0; f = lambda w, a, b: [(w * math.sin(k), (b + (w * .8 if 0 else w) * math.cos(k)) if 0 else 0) for k in (0,)]
    def cap_(w, zt_, zb_): return [(w * math.cos(k * math.pi / 14), zt_ - w + w * math.sin(k * math.pi / 14)) for k in range(15)] + [(-w, zb_), (w, zb_)]
    za = Zp(814, 265.4, 6); print('KNOB', round(x(804), 1), round(za, 1)); q = xprism(cap_(11.4, za, 20), x(804), x(822), B); p.append(bevel(q, 1.4, 3, 28)); q = xprism(cap_(8.4, za - 3.4, 25), x(804) + .5, x(806), H); p.append(bevel(q, .3, 1, 28)); q = xprism(cap_(12.4, za + 1.4, 18), x(822), x(829), K); p.append(bevel(q, .6, 2, 28)); q = xprism(cap_(13.4, za + 4, 16), x(828), x(856), B2); p.append(bevel(q, 1, 2, 28))
    q = xprism(hs([(8, zd + 6), (13, zd + 3), (13, zd - 8), (8, zd - 8)]), xf + 13, xf - 2, D); p.append(bevel(q, .8, 2, 28))
    # rail: long black base, slotted teeth behind the sight
    zr0, zr1 = Zp(1050, 234, 12), Zp(1050, 219.6, 11); xa, xb = Xp(858, 250, 12), Xp(1112, 226, 12); print('RAIL', round(zr0, 1), round(zr1, 1), round(xa, 1), round(xb, 1)); p.append(bevel(xprism(hs([(9, zr0 + 2.2), (11.6, zr0 + 1.4), (11.6, zr0 - 1), (9, zr0 - 3)]), xa, xb, K), .4, 1, 28)); n = 11
    for i in range(n): xx = xb + 4 + i * 9.6; q = xprism(hs([(7.6, zr1), (10.8, zr1 - 2.6), (10.8, zr0 + 2.4), (8.4, zr0 + 1)]), xx + 4.8, xx, D); p.append(bevel(q, .45, 2, 28))
    return J('Housing', p)
def build_optic():
    B, B2, D, K, S2, H, C, G = M['blu'], M['bl2'], M['fra'], M['blk'], M['stl2'], M['drk'], M['cop3'], M['gun3']; p = []; Y = 25.0
    P = [(855, 255), (856, 232), (862, 222.6), (877, 204), (881, 188), (882, 172), (878, 160), (921, 157), (943, 161), (949, 170), (951, 180), (960, 191), (967, 198), (972, 209), (981, 214), (981, 233), (975, 243), (940, 247), (892, 252.6)]
    zb = Zp(870, 253.4, Y); S_ = [(12, 117.4), (16, 116.2), (19.2, 113.4), (20.8, 109), (21.2, 92), (21.8, 86), (23.2, 80), (Y, 74), (Y, zb)]
    q = tri(mx(P, Y)); q = [(a, b + (6 if b > 99 else 0)) for a, b in q]; o = cut(yprism(q, -70, 70, B), xprism(hs(S_), 100, -900, B), op='INTERSECT')
    W_ = [(11.6, 108), (15.6, 105), (16.2, 97), (12.0, 80.4)]; o = cut(o, xprism(hs(W_), 0, -900, H)); o = cut(o, xprism(hs([(10, 111.4), (18.2, 108), (18.6, 92), (14, 78.6)]), Xp(856, 180, Y) + 60, Xp(884, 180, Y) - 6, H)); o = soft(o, 1.1, 24); p.append(o); T = tree(o); xs = Xp(905, 190, 20); OPX['x'] = xs; OPX['c'] = (0, 95.0)
    GPN.append(xprism(hs([(11.4, 107.6), (15.4, 104.8), (16, 97), (11.8, 80.8)]), xs + .5, xs - .5, M['lens']))
    xf = Xp(856, 240, Y); q = xprism(hs([(18, 76), (22, 74), (22, 66), (18, 65)]), xf + 1.6, xf - 4, H); p.append(bevel(q, .5, 2, 28))
    for y in (-13, 13): p.append(cylx(y, 70, xf + 2.4, xf, 1.7, S2, .3, 20))
    p.append(bevel(xprism(hs([(8, zb + 1), (12, zb - 1), (12, zb - 8), (8, zb - 10)]), xf + 10, xf - 6, K), .8, 2, 28)); p.append(bevel(xprism(hs([(14, zb + 2), (18, zb), (18, 46), (14, 44)]), xf - 6, xf - 88, D), .8, 2, 28))
    for s in (1, -1):
        bolt(874.6, 239.6, Y, 5.8, s, p, M['gu4']); q = CAM.at_y(874.6, 239.6, Y); p.append(ycm(q[0], q[1], 4.2, s, Y, Y + 1.1, S2, 36)); p.append(ycm(q[0], q[1], 1.7, s, Y, Y + 1.3, K, 6)); addp(p, lnC(T, [(878, 203), (966, 195)], s, M['bed'], .4, .0, 4), lnC(T, [(858, 230), (877, 206)], s, M['bed'], .35, .0, 4))
        q = pl([(893, 231), (930, 226), (930, 230), (910, 233), (909, 238), (898, 239)], Y + 1.6, 3, .7, G, s, .8); p.append(bevel(q, .3, 2, 28)); q = pl([(909, 233), (944, 229), (944, 236), (909, 240)], Y + .2, 2, .3, K, s, .8); p.append(q)
        q = pl([(893, 240), (915, 237.6), (915, 250), (893, 252.6)], Y + 3.4, 5, 1.0, G, s, 1.0); p.append(bevel(q, .4, 2, 28)); q = pl([(939, 238), (962, 235), (979, 232), (976, 242), (966, 245), (939, 247.6)], Y + 1.4, 3, .9, B2, s, 1.2); p.append(bevel(q, .5, 2, 28))
        c = CAM.at_y(953, 217.6, Y); p.append(ycm(c[0], c[1], 12.4, s, Y - 1, Y + .5, B2, 64)); p.append(ycm(c[0], c[1], 11.4, s, Y - 1, Y + .7, B, 64)); p.append(txr('BD', (946, 214), (960, 212.4), Y + .8, s, K, 5)); p.append(txr('58', (948, 224), (958, 223), Y + .8, s, K, 5))
        p.append(pipe([(894, 235, Y + 1), (889.6, 227, Y + 1.8), (888.4, 217, Y + 1.8), (892, 209, Y + 1.8), (900, 206, Y + 2), (911, 206, Y + 2), (921, 211, Y + 2), (930, 221, Y + 2.2), (938, 231, Y + 2.4), (948, 236, Y + 2.6), (958, 235, Y + 2.6), (967, 226, Y + 2.6), (968.6, 215, Y + 2.4), (964, 206, Y + 1)], 1.45, C, s, 14)); p.append(fit((891, 210, Y + 1.8), (899, 206, Y + 1.9), 2.3, [(0, 0), (0, .8), (.2, 1), (.8, 1), (1, .8), (1, 0)], S2, s, 20))
        p.append(pipe([(914, 244.6, Y + 1), (926, 243.6, Y + 1), (938, 243, Y + .6)], 1.6, C, s)); p.append(pipe([(965, 194, 20), (974, 199, 21.6), (978.6, 209, 23), (977, 220, 24.4), (972, 229, 25.4)], 1.7, M['cab'], s))
    return J('Optic', p)
def build_magazine():
    G, L, D, K, S2, H, T_ = M['gun3'], M['gu4'], M['gyd'], M['blk'], M['stl2'], M['drk'], M['tdk']; p = []; Z = Zp(1040.3, 314.3, 0); x = lambda u, r: Xp(u, 315, r); R = 34.2; print('CELL z', round(Z, 1)); OPX['cz'] = Z
    X = dict(f=x(1014, 17), a=x(1029, 25), b=x(1041, R), c=x(1053.6, R), d=x(1068.4, R), e=x(1091, 30), g=x(1178, 30), h=x(1192, R), i=x(1217, R), j=x(1223, 28)); print({k: round(v, 1) for k, v in X.items()}); OPX['X'] = X
    c = lx(0, Z, [(X['f'], 0), (X['f'], 17), (X['f'] - 1, 18.6), (X['f'] - 4, 20), (X['a'], 22), (X['a'] + 2, 24.4), (X['a'] - 1, 26.6), (X['b'] + 3, R - 3), (X['b'], R - .6), (X['b'] - 1, R), (X['c'] + 1, R), (X['c'] + .6, R - 1), (X['c'] - .6, R - 1), (X['c'] - 1, R), (X['d'] + .8, R), (X['d'] + .5, R - 1.2), (X['d'] - .6, R - 1.2), (X['d'] - 1, R - .2), (X['d'] - 9, R - .2), (X['d'] - 9, 0)], G, 112); p.append(bevel(c, .3, 1, 30))
    p.append(lx(0, Z, [(X['f'] + 1, 0), (X['f'] + 1, 15), (X['f'] - 1, 16.6), (X['f'] - 1, 0)], T_, 72)); p.append(mat(tube_path('cr', [at3(X['f'] - 2.4, 19.8 * math.cos(2 * math.pi * i / 64), Z + 19.8 * math.sin(2 * math.pi * i / 64)) for i in range(65)], .45, M['tel'], 6), M['tel']))
    p.append(lx(0, Z, [(X['d'] - 7, 0), (X['d'] - 7, 30.4), (X['e'] + 7, 30.4), (X['e'] + 6.4, 29.4), (X['e'] + 5.4, 29.4), (X['e'] + 4.8, 30.4), (X['e'], 29.6), (X['e'], 0)], D, 96))
    p.append(bevel(lx(0, Z, [(X['h'] + 2, 0), (X['h'] + 2, R - .4), (X['h'], R), (X['h'] - 1, R), (X['i'] + 3, R), (X['i'], R - 1.4), (X['j'], 26), (X['j'], 0)], G, 112), .3, 1, 30)); p.append(lx(0, Z, [(X['g'], 0), (X['g'], 29.6), (X['g'] - 5, 29.6), (X['g'] - 5.4, 28.4), (X['g'] - 6.4, 28.4), (X['g'] - 7, 29.6), (X['h'] - 1, 29.6), (X['h'] - 1, 0)], D, 96)); p.append(lx(0, Z, [(X['g'] + .8, 21), (X['g'] + .8, 28), (X['g'] - 1, 28), (X['g'] - 1, 21)], T_, 72))
    # cage: four curved bars joining the caps, window between them
    def bar(a, w, r0, r1, xa, xb, m): return bevel(xprism([(r1 * math.cos(a + w * k / 6), Z + r1 * math.sin(a + w * k / 6)) for k in range(-6, 7)] + [(r0 * math.cos(a - w * k / 6), Z + r0 * math.sin(a - w * k / 6)) for k in range(-6, 7)], xa, xb, m), .5, 2, 26)
    for a, w in ((43, 9), (90, 7), (137, 9), (-50, 12), (-130, 12), (-90, 6)): p.append(bar(math.radians(a), math.radians(w), 29.6, R, X['d'] - 2, X['h'] + 1, G)); p.append(bar(math.radians(a), math.radians(w * .62), 33, R + .5, X['e'] - 6, X['g'] + 8, D))
    for a, w in ((46, 17), (134, 17), (90, 12), (-50, 22), (-130, 22)): p.append(bar(math.radians(a), math.radians(w), 29.6, R, X['d'] - 2, X['e'] + 3, G)); p.append(bar(math.radians(a), math.radians(w), 29.6, R, X['g'] - 1, X['h'] + 1, G))
    p.append(yprism([(X['e'] + 1, Z - 22), (X['e'] + 1, Z + 22), (X['g'] - 1, Z + 22), (X['g'] - 1, Z - 22)], -1, 1, M['tdk']))
    q = lx(0, Z, [(X['e'] + 2, 0), (X['e'] + 2, 11), (X['e'] - 12, 11), (X['e'] - 12, 0)], S2, 56); p.append(q); q = lx(0, Z, [(X['g'] - 2, 0), (X['g'] - 2, 9), (X['g'] + 4, 9), (X['g'] + 4.6, 10.8), (X['g'] + 17, 10.8), (X['g'] + 17, 0)], S2, 56); p.append(q)
    xa, xb = X['e'] - 11, X['g'] + 16; GDR.append(lx(0, Z, [(xa, 0), (xa, 10), (xa - 1.4, 11.8), (xb + 1.4, 11.8), (xb, 10), (xb, 0)], M['cyn'], 64))
    for k in range(6):
        a = math.radians(20 + 60 * k); cy, cz_ = 21.4 * math.cos(a), Z + 21.4 * math.sin(a); GDR.append(lx(cy, cz_, [(xa + 4, 0), (xa + 4, 4.2), (xb - 5, 4.2), (xb - 5, 0)], M['cyn'], 28)); p.append(lx(cy, cz_, [(X['e'] + 1, 0), (X['e'] + 1, 5), (xa + 3, 5), (xa + 3, 0)], S2, 28)); p.append(lx(cy, cz_, [(xb - 4, 0), (xb - 4, 5), (X['g'] - 1, 5), (X['g'] - 1, 0)], S2, 28))
    for s in (1, -1):
        for v in (322, 328): p.append(pl([(1055, v + .8), (1067, v - .6), (1067, v + .8), (1055, v + 2.2)], R + .1, 1.4, .1, M['wht'], s, .1)) if 0 else None
        a0 = math.radians(-6)
        for d in (0, -7): a = math.radians(-8 + d); q = xprism([((R + .15) * math.cos(a + k), Z + (R + .15) * math.sin(a + k)) for k in (-.012, .012)][::1] + [((R - .5) * math.cos(a + k), Z + (R - .5) * math.sin(a + k)) for k in (.012, -.012)], X['c'] - 1.5, X['d'] + 2, M['wht']); p.append(q if s > 0 else flipy(q))
        q = bar(math.radians(4), math.radians(9), R - 1, R + .3, X['a'] - 6, X['b'] - 5, K) if 0 else None
    return J('Magazine', [q for q in p if q])
def build_body():                                                                          # blue lower receiver with its long shadow groove
    B, B2, D, K, S2, H = M['blu'], M['bl2'], M['fra'], M['blk'], M['stl2'], M['drk']; p = []; Y = 25.6
    P = [(800, 372), (808, 371), (817, 358), (889, 354), (889, 384), (996, 374), (1012, 351), (1215, 331.4), (1283, 322.4), (1285, 340), (1276, 352), (1275, 363), (1250, 366), (1088, 386), (1068, 392), (924, 404), (914, 413), (809, 427), (800, 410)]
    o = cq(P, Y, Y, 3.4, B, r=1.4); Rz = Zp(1150, 312, 0); o = cut(o, lx(0, OPX.get('cz', -6.4), [(-640, 0), (-640, 35.4), (-850, 35.4), (-850, 0)], K, 96)); o = soft(o, .9, 24); p.append(o); T = tree(o)
    for s in (1, -1):
        q = pl([(826, 372), (840, 360), (888, 355.6), (888, 380), (900, 396), (880, 401), (812, 404)], Y + 1.2, 4, 1.4, B, s, 1.2); p.append(bevel(q, .5, 2, 28)); q = pl([(812, 404), (880, 387), (888, 384), (902, 394), (884, 400)], Y + 1.5, 3, .9, B2, s, 1.0); p.append(bevel(q, .4, 2, 28))
        q = pl([(1090, 375), (1120, 360), (1276, 340.6), (1276, 350), (1240, 356), (1092, 384)], Y + .8, 3, 1.0, B, s, 1.0); p.append(bevel(q, .4, 2, 28)); q = pl([(1086, 364), (1120, 353), (1284, 333), (1284, 338), (1276, 341), (1120, 360), (1090, 372)], Y + .3, 3, .5, B2, s, .8); p.append(q)
        q = pl([(1088, 341), (1150, 336), (1140, 350), (1096, 361), (1086, 366), (1083, 358)], Y + .3, 2, .4, M['tdk'], s, .8); p.append(q); bolt(1104, 353.6, Y + .4, 2.6, s, p); q = pl([(1123, 347), (1128, 346), (1128, 354), (1123, 355)], Y + .6, 1, .2, K, s, .5); p.append(q)
        addp(p, lnC(T, [(812, 425.6), (913, 411.6), (923, 402.6), (1064, 391)], s, K, .9, .0, 5), lnC(T, [(1216, 332.6), (1282, 323.8)], s, M['bed'], .4, .0, 5))
        p.append(txr('LINE CHARGE', (845, 365), (884, 359.4), Y + 1.3, s, M['wht'], 3.6)); p.append(txr('88 KV', (845, 371), (864, 368.4), Y + 1.3, s, M['wht'], 3.6)); p.append(txr('CELL BAY', (1240, 333.4), (1270, 329.4), Y, s, M['wht'], 3.4)); p.append(txr('STAND CLEAR', (1246, 338.4), (1270, 335), Y, s, M['wht'], 2.6))
    # spine inside: dark bulkheads fore and aft of the cell bay, seen through the openings
    q = xprism(hs([(9, 40), (18, 34), (18, -40), (9, -44)]), Xp(960, 320, 18), Xp(996, 320, 18), K); p.append(q)
    return J('Body', p)
def build_foregrip():
    B, B2, D, D2, K, S2, H, C = M['blu'], M['bl2'], M['fra'], M['fr2'], M['blk'], M['stl2'], M['drk'], M['msh']; p = []
    # blue spur bracket and its dark hand-stop liner
    o = cq([(628, 393), (745, 379), (808, 371), (832, 372), (832, 402), (809, 421), (800, 408), (772, 393.6), (690, 402), (670, 408), (640, 425), (615, 444), (609, 455), (609, 474), (604, 486), (590, 486)], 21, 21, 3.4, B, r=1.2); zf = Zp(604, 465, 21); Cn = [(40, zf + 5), (21.5, zf + 5), (20, zf - 1), (16, zf - 7), (9, zf - 11), (4, zf - 12.2), (4, zf - 40), (40, zf - 40)]; o = tidy(o)
    for C_ in (Cn, [(-a, b) for a, b in Cn][::-1], [(5, zf - 12.2), (-5, zf - 12.2), (-5, zf - 41), (5, zf - 41)]): o = tidy(cut(o, xprism(C_, -200, -480, B)))
    o = soft(o, 1.4, 22); p.append(o); T = tree(o)
    q = cq([(610, 449), (640, 424), (670, 407), (690, 401), (772, 392.6), (800, 407), (810, 421), (806, 434), (790, 440), (776, 432), (768, 420), (757, 419), (690, 425), (655, 433), (627, 448), (614, 458), (606, 468), (602, 466)], 18.4, 18.4, 3.0, D, r=1.4); q = soft(q, 1.1, 24); p.append(q); T2 = tree(q)
    for i in range(26): t = i / 25; u = 640 + t * 122; v = _np.interp(u, [640, 655, 690, 757, 764], [440.6, 433, 425, 419, 419.6]); a = CAM.at_y(u, v, 14); p.append(bevel(ibox(a[0] + .9, a[0] - .9, 13, a[1] - .8, a[1] + 2.4, K, .3), .2, 1, 30))
    for s in (1, -1): addp(p, lnC(T, [(612, 446), (640, 423.4), (670, 406.4), (690, 400.6), (772, 392), (800, 406)], s, K, .7, .0, 4), lnC(T, [(630, 392), (748, 378.4)], s, M['bed'], .3, .0, 5), lnC(T2, [(660, 418), (690, 409), (775, 399), (800, 412)], s, D2, .4, .0, 4))
    # foregrip with spike, mesh pad, trigger guard
    Y = 16.0; P = mv([(772, 424)], -4, Y) + [(809, 427), (913, 413), (960, 407), (1016, 401), (1024, 410), (1020, 428), (1012, 440), (985, 463), (945, 488), (935, 495), (930, 505), (928, 520), (921, 531), (905, 535), (880, 539), (840, 533), (800, 520)] + mv([(775, 507), (770, 503), (786, 484), (786, 474)], -4, Y)
    HL = [(958, 422), (930, 426), (912, 429.6), (901, 437), (894.6, 447), (893, 459), (894, 469), (903, 477.6), (914, 477.4), (930, 473), (945, 467), (985, 448), (1004, 434), (1012, 428), (1008, 417)]
    o = cq(P, Y, Y, 4.6, D, r=1.4); o = cut(o, yprism(tri(mx(cr(HL, 2, .22), Y)), -90, 90, D)); o = cut(o, *[yprism(tri(mx([(750, 470), (788, 478), (792, 500), (800, 527), (750, 520)], Y)), *((8, 60) if s > 0 else (-60, -8)), D) for s in (1, -1)]); o = soft(o, 1.8, 24); flare(o, HL, Y, 11, 5.6, D, 9); o = tidy(o); p.append(o); T = tree(o)
    q = cq(mv([(800, 474), (787, 482), (760, 499), (780, 510), (806, 522), (816, 500)], 4, 9), 9, 9, 7, D2, r=1.0); p.append(bevel(q, .8, 2, 28))
    GP = [(816, 440), (820, 434), (880, 425), (888, 425), (892, 431), (890, 440), (885, 450), (883, 465), (886, 478), (892, 487), (900, 491.6), (914, 491.6), (916.4, 495), (915.6, 515), (910, 520), (895, 522.6), (880, 521.6), (862, 516), (846, 504), (832, 486), (820, 462), (815, 450)]
    for s in (1, -1):
        q = pl(GP, Y + 1.2, 3, 1.4, C, s, 1.2); p.append(bevel(q, .5, 2, 28)); addp(p, lnC(T, GP + GP[:1], s, K, 1.1, .0, 4)); I = [((u - 860) * .94 + 860, (v - 474) * .94 + 474) for u, v in GP]; p.append(tread(I, Y + 1.2, s, M['mdk'], 2.9, .82)); bolt(826.6, 447.6, Y + 1.5, 4.2, s, p); bolt(904, 508.4, Y + 1.5, 4.2, s, p)
        q = pl([(812, 429), (914, 415), (924, 412), (1012, 404), (1012, 410), (930, 419), (812, 435)], Y + .6, 3, .8, D2, s, .8); p.append(bevel(q, .3, 2, 28)); addp(p, lnC(T, [(806, 470), (818, 494), (840, 516), (870, 527), (905, 527)], s, D2, .5, .0, 4))
    q = cq([(913, 402), (1010, 392), (1068, 386), (1070, 398), (1016, 406), (960, 413), (925, 418), (914, 418)], 19, 19, 2.4, D, r=1.2); p.append(bevel(q, .8, 2, 28))
    return J('Foregrip', p)
def build_trigger(): return J('Trigger', [bevel(cq([(960, 412), (978, 410), (979, 424), (976, 438), (969, 448), (962, 452), (959, 448), (963, 436), (963, 424)], 5, 5, 1.6, M['gyd'], r=1.4), .8, 3, 28)])
def build_grip():                                                                          # pistol grip, thumbhole, lower stock
    B, B2, D, D2, K, S2, H, C, G = M['blu'], M['bl2'], M['fra'], M['fr2'], M['blk'], M['stl2'], M['drk'], M['msh'], M['gun3']; p = []; Y = 17.0
    HL = [(1021, 414), (1064, 408), (1072, 404), (1117, 398.4), (1138, 396.4), (1137, 430), (1122, 445), (1102, 460), (1084, 466.6), (1066, 462.6), (1042, 447), (1022, 435), (1018, 427)]
    P = [(1010, 404), (1068, 396), (1088, 386), (1250, 366), (1276, 363), (1296, 388), (1337, 382), (1329, 400), (1323, 431), (1300, 438), (1130, 508), (1115, 520), (1111, 526), (1101, 534.6), (1040, 546)] + mv([(1014, 535), (1012, 522), (1012.6, 516), (1008, 502), (1001, 493.4), (991, 495.4), (984, 489), (989, 476), (987, 466), (984, 462)], -4, Y) + [(1012, 443), (1014, 430)]
    o = cq(P, Y, Y, 4.6, D, r=1.4); o = cut(o, yprism(tri(mx(cr(HL, 2, .22), Y)), -90, 90, D)); o = soft(o, 1.8, 24); flare(o, HL, Y, 12, 7, D, 9); GR = cq([(1028, 501), (1042, 497), (1056, 501), (1063, 513), (1062, 519), (1029, 526)], Y + 1.2, Y + 1.2, 6, D2, r=1.8); p.append(bevel(GR, 1.4, 3, 26)); o = tidy(o); p.append(o); T = tree(o)
    MP = [(1156, 396), (1238, 387), (1242, 390), (1241, 400), (1236, 406), (1180, 440), (1130, 473), (1125, 474.6), (1123, 470), (1124, 443), (1130, 436), (1146, 420)]
    LP = [(1323, 402), (1320, 426), (1240, 460), (1130, 503), (1117, 516), (1113, 518), (1116, 508), (1126, 498), (1225, 458), (1234, 450), (1238, 428), (1244, 418), (1252, 414.6)]
    for s in (1, -1):
        q = pl(MP, Y + .6, 3, 1.2, C, s, 1.2); p.append(bevel(q, .4, 2, 28)); addp(p, lnC(T, MP + MP[:1], s, K, 1.2, .0, 4)); I = [((u - 1180) * .93 + 1180, (v - 424) * .93 + 424) for u, v in MP]; p.append(tread(I, Y + .6, s, M['mdk'], 2.9, .82)); bolt(1232, 397.6, Y + .9, 3.4, s, p); bolt(1130, 466, Y + .9, 3.0, s, p)
        q = pl(LP, Y + 1.6, 4, 1.6, D, s, 1.4); p.append(bevel(q, .6, 2, 28)); q = pl([(1321, 406), (1319, 424), (1268, 446), (1270, 432), (1276, 422), (1284, 418)], Y + 2.4, 2, .8, D2, s, 1.2); p.append(bevel(q, .3, 2, 28)); bolt(1250, 427, Y + 1.7, 3.6, s, p); bolt(1264.6, 378.4, Y + .2, 3.6, s, p)
        q = pl([(1240, 408), (1290, 396), (1336, 386), (1326, 400), (1280, 407), (1250, 414), (1130, 482), (1118, 494), (1112, 492), (1126, 480)], Y + .5, 2, .5, K, s, .8); p.append(q)
        q = pl([(1013, 452), (1020, 445), (1062, 472), (1082, 484), (1108, 473), (1116, 462), (1116, 480), (1106, 494), (1080, 508), (1052, 516), (1036, 519), (1056, 506), (1054, 494), (1044, 484), (1030, 481), (1018, 484), (1012, 474)], Y + 1.3, 3, 1.4, D2, s, 1.4); p.append(bevel(q, .6, 2, 28)); addp(p, lnC(T, [(1014, 521), (1028, 522), (1062, 513), (1092, 500), (1110, 484), (1117, 464), (1114, 440), (1108, 435)], s, K, .8, .0, 4), lnC(T, [(1014, 532), (1030, 534.6), (1110, 520.6)], s, M['bed'], .35, .0, 4)); bolt(1022, 462, Y + 1.4, 3.8, s, p); bolt(1070, 496.4, Y + 1.4, 3.8, s, p)
        addp(p, lnC(T, [(1072, 389), (1086, 387.4), (1240, 368), (1274, 364)], s, M['bed'], .5, .0, 5))
    q = cq([(1068, 388), (1250, 366), (1276, 363.4), (1282, 372), (1250, 378), (1068, 402)], 20.4, 20.4, 2.4, D, r=1.2); p.append(bevel(q, .8, 2, 28))
    q = cq([(1012, 519), (1114, 519), (1110, 526), (1101, 534.6), (1040, 546)] + mv([(1013.4, 534), (1012, 524)], -4, Y), Y + .8, Y + .8, 4, D2, r=1.4); q = cut(q, yprism(tri(mx([(990, 500), (1125, 500), (1125, 519), (1030, 536), (990, 534)], Y)), -60, 60, D2)); p.append(bevel(q, 1.2, 2, 26))
    return J('Grip', p)
def build_stock():                                                                         # roof spine over the cell, rear block with the badge, works behind the cell
    B, B2, D, K, S2, H, G, L, C = M['blu'], M['bl2'], M['fra'], M['blk'], M['stl2'], M['drk'], M['gun3'], M['gu4'], M['cop3']; p = []; Y = 25.0
    def sec(u, vt, ve, vl):                                                                # roof section at one station: flat top, chamfer, wall, inner lip
        x, ze = CAM.at_y(u, ve, Y); zt = CAM.at_x(u - 6, vt, x)[1] if 0 else ze + 9.2; zl = Zp(u, vl, Y); return x, ze, zl
    ST = [(985, 256.4, 268), (1060, 249.4, 260), (1130, 242.8, 252), (1200, 245.6, 257), (1286, 250.4, 269), (1300, 251.2, 279), (1337, 253.6, 278)]; A = [sec(u, 0, a, b) for u, a, b in ST]; print('ROOF', [tuple(round(v, 1) for v in q) for q in A])
    hw = [25.6, 25.6, 25.6, 25, 24, 23.6, 22]; tw = [15, 15, 15, 15, 14, 13, 12]; dz_ = [8, 8, 8.4, 8.6, 8.4, 8, 6.4]
    def rf(x, k):
        xs = [q[0] for q in A][::-1]; f = lambda L_: float(_np.interp(x, xs, L_[::-1])); ze, zl, w, t, d = f([q[1] for q in A]), f([q[2] for q in A]), f(hw), f(tw), f(dz_); return [(t, ze + d), (w, ze), (w, zl), (w - 5, zl - (2 if k else 0)), (w - 7, ze - 5), (7, ze - 4)]
    q = rloft([(q_[0], hs(rf(q_[0], 0))) for q_ in A], B); q = tidy(q); p.append(bevel(q, .9, 2, 20)); T = tree(q)
    for s in (1, -1): addp(p, lnC(T, [(1000, 255.6), (1128, 243.4), (1200, 246), (1330, 253.6)], s, M['bed'], .4, .0, 6))
    q = cq([(1000, 262), (1130, 249), (1286, 262), (1290, 300), (1286, 330), (1218, 336), (1218, 300), (1100, 262), (1078, 262), (1030, 266)], 12, 12, 1, H, r=1); p.append(q)
    # rear block
    P = [(1289, 286), (1294, 283.6), (1340, 279), (1346, 284), (1348, 296), (1347.6, 318), (1344, 328), (1339, 340), (1337, 382), (1296, 388), (1278, 361), (1277, 352), (1286, 330)]; o = cq(P, 23.6, 23.6, 3.4, B, r=1.2); o = soft(o, 1.0, 24); p.append(o); Tr = tree(o)
    c0 = cq([(1284, 262), (1342, 256), (1343, 380), (1300, 386), (1280, 360), (1284, 330)], 20, 20, 2, K, r=1); p.append(c0)
    for s in (1, -1):
        q = pl([(1279, 353), (1340, 341), (1338, 380), (1297, 386)], 24.4, 3, 1.2, B, s, 1.2); p.append(bevel(q, .5, 2, 28)); q = pl([(1290, 338), (1342, 328), (1340, 340), (1281, 351)], 24.0, 3, .6, B2, s, .8); p.append(q); addp(p, lnC(Tr, [(1292, 286), (1339, 281)], s, M['bed'], .4, .0, 4))
        c = CAM.at_y(1322.4, 306.6, 23.6); V = lambda r, a: (c[0] + r * math.cos(a), c[1] + r * math.sin(a)); yy = (23.4, 23.75) if s > 0 else (-23.75, -23.4)
        for k in range(8):                                                                 # our mark: cog collar with a paw inside
            a = k * math.pi / 4
            for j in range(4): b0, b1 = a + j * math.pi / 16, a + (j + 1) * math.pi / 16; r1 = 10.6 if j in (0, 1) else 8.6; p.append(yprism([V(r1, b0), V(r1, b1), V(6.6, b1), V(6.6, b0)], *yy, K))
        p.append(ycm(c[0], c[1] - 1.5, 2.6, s, 23.4, 23.75, K, 24)); [p.append(ycm(c[0] + 3.6 * math.cos(math.radians(g)), c[1] - 1 + 4 * math.sin(math.radians(g)), 1.05, s, 23.4, 23.75, K, 16)) for g in (35, 70, 110, 145)]
        # works behind the cell: charge plunger, side block, bent copper return
        q = pl([(1250, 280), (1278, 275), (1289, 268.6), (1290, 276), (1277, 288), (1270, 300), (1252, 302)], 22, 6, 1.4, G, s, 1.0); p.append(bevel(q, .5, 2, 28)); q = pl([(1249, 281), (1277, 277), (1276, 283), (1249, 287)], 22.8, 2, .4, L, s, .8); p.append(q); q = pl([(1218, 316), (1258, 312), (1259, 302), (1268, 300), (1284, 298), (1284, 322), (1218, 331)], 21, 6, 1, M['gyd'], s, 1); p.append(bevel(q, .4, 2, 28)); p += [mat(tube_path('sm', [at3(CAM.at_y(u, v, 21.2)[0], s * 21.1, CAM.at_y(u, v, 21.2)[1]) for u, v in S_], .5, K, 6), K) for S_ in ([(1258, 304), (1258, 322)], [(1268, 300), (1268, 321)])]
        p.append(pipe([(1218, 315, 17), (1236, 313, 18), (1245, 309, 18.6), (1247.6, 304, 18.6), (1243, 300, 18), (1230, 300, 17), (1218, 301, 16)], 2.6, C, s, 14))
    a, b = CAM.at_y(1218, 284, 8), CAM.at_y(1288, 274, 8); z = (a[1] + b[1]) / 2; p.append(bevel(lx(0, z, [(a[0] + 6, 0), (a[0] + 6, 9), (a[0] - 2, 9), (a[0] - 2.4, 13), (a[0] - 8, 13.6), (a[0] - 8.6, 11), (a[0] - 16, 11), (a[0] - 16.4, 14.4), (a[0] - 30, 14.4), (a[0] - 30.4, 12), (a[0] - 34, 12), (a[0] - 34.4, 15.6), (b[0], 15.6), (b[0], 0)], G, 64), .3, 1, 28))
    return J('Stock', p)
def build_butt():
    D, D2, K, H = M['pad'], M['fr2'], M['blk'], M['drk']; p = []; Y = 21.0
    P = [(1331, 243), (1343, 244), (1350.6, 248), (1355.6, 259), (1356.4, 280), (1353, 330), (1349, 360), (1343, 400), (1342, 412), (1349, 427), (1348, 431), (1322, 432), (1328, 400), (1337, 382), (1340, 330), (1341, 290), (1340, 270), (1334, 262)]
    o = cq(P, Y, Y, 4.6, D, r=1.6); o = soft(o, 1.8, 24); p.append(o); T = tree(o)
    for i in range(12): v = 262 + i * 11.6; a = CAM.at_y(_np.interp(v, [262, 278, 330, 360, 400], [1356.4, 1357, 1353, 1349, 1343]), v, 21); p.append(bevel(ibox(a[0] + 12, a[0] + .8, 15 - .3 * i, a[1] - 1.5, a[1] + 1.5, H, .5), .3, 1, 30))
    p.append(bevel(cq([(1336, 262), (1343, 262), (1342, 330), (1339, 378), (1332, 380)], Y - 2, Y - 2, 2, K, r=1), .5, 2, 28)); return J('Butt', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bwg_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.4, patch=.06, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate((('blu', '#677c92', '#5b6f84', dict(metal=.45, rough=.42, wear='#d3dade', edge=1.8, dirt=.8, patch=.16)), ('bl2', '#3a4a57', '#313f4b', dict(metal=.45, rough=.46, wear='#8d9aa4')), ('fra', '#39434b', '#303a41', dict(metal=.45, rough=.46, wear='#a3adb3', edge=1.6, dirt=.7, patch=.12)), ('fr2', '#465159', '#3c474e', dict(metal=.45, rough=.44, wear='#98a2a8', edge=1.1)), ('gun3', '#87878b', '#75757a', dict(metal=.85, rough=.4, wear='#e4e3df', edge=1.9, dirt=.6, patch=.12)), ('gu4', '#8d8c8a', '#7e7d7b', dict(metal=.85, rough=.38, wear='#dddcd8', edge=1.2)), ('gyd', '#4c4b48', '#42413e', dict(wear='#8c8a84')), ('drk', '#222526', '#1c1f20', dict(metal=.6, rough=.5, wear='#5a5e60')), ('stl2', '#a2a4a6', '#929496', dict(metal=.92, rough=.32, wear='#e2e2e0')), ('cbr', '#97634c', '#7c4d3a', dict(metal=.9, rough=.38, wear='#e3b096', edge=1.4)), ('cop3', '#985f49', '#834e3b', dict(metal=.92, rough=.32, wear='#eab190')), ('brs3', '#a08f56', '#8a7a48', dict(metal=.92, rough=.36, wear='#e0d09a')), ('brd3', '#6a5c34', '#594c2a', {}), ('tel', '#5d938c', '#4b7f79', dict(metal=.6, rough=.45, wear='#b8d8d2')), ('tdk', '#0e3a38', '#0b302f', dict(metal=.3, rough=.35, wear='#2c6a66', dirt=.2)), ('msh', '#2c2f30', '#262829', dict(metal=.3, rough=.6, wear='#5c6062')), ('mdk', '#6a6c6a', '#5e605e', dict(metal=.5, rough=.5, wear='#9a9c98')), ('pad', '#3b3e3f', '#333637', dict(metal=.1, rough=.62, wear='#777b7c')), ('cab', '#4c4f52', '#424548', dict(metal=.5, rough=.5)), ('wht', '#d6d9da', '#c6c9ca', dict(metal=.05, rough=.5, wear='#8a9094')), ('bed', '#c9cfd2', '#b9bfc2', dict(metal=.6, rough=.4, dirt=.1)))): M[n] = W_(n, a, b, 99170 + i, **k)
    energy('cyn', '#38e6dc', 1.0); M['lens'] = simple('bwg_frs_gls', '#9ab8b4', rough=.05); M['pin'] = M['dk'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GDR)]
    for n, f in (('Barrel', build_barrel), ('Cables', build_cables), ('Housing', build_housing), ('Optic', build_optic), ('Magazine', build_magazine), ('Body', build_body), ('Foregrip', build_foregrip), ('Trigger', build_trigger), ('Grip', build_grip), ('Stock', build_stock), ('Butt', build_butt)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowDrum', GDR), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1034, 500); pr('TRIG', 968, 434); pr('FORE', 850, 480); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O); X = OPX['X']; mc = (X['f'] + X['j']) / 2
    return finish(O, 'BULLDAWG', {}, {'Trigger': at3(Xp(970, 414), 0, Zp(970, 414)), 'Magazine': at3(mc, 0, OPX['cz']), 'GlowDrum': at3(mc, 0, OPX['cz'])})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
