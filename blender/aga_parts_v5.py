# ATOMIC AGE orb-core pulse rifle (game id atm, build id aga). Traced through the solved photo camera (refcam/aga_vp.py) on Rare Grade/Atomic Age.jpg. Maker word and marks are our own.
# Moving: Trigger, Magazine. OpticGlass = holo pane + clear domes, Plasma... = swirling liquid.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'aga_vp.py'\""))
def _grab(fn, *names):
    t = open(os.path.join(_d, fn), encoding='utf8').read().split('\n')
    for n in names:
        i = next(k for k, l in enumerate(t) if l.startswith('def ' + n + '(')); j = i + 1
        while j < len(t) and t[j].startswith((' ', '\t')): j += 1
        exec('\n'.join(t[i:j]), globals())
_grab('ptx_parts.py', 'st', 'solid', 'soft', 'ibox'); _grab('vgx_parts.py', 'tryf'); _grab('dbx_parts.py', 'brush'); _grab('ltx_parts.py', 'mv', 'plan', 'seam', 'rings', 'dome_', 'xinv', 'braid'); _grab('lox_parts.py', 'solid', 'txs', 'wedge', 'sc', 'gear', 'spl', 'drum_', 'ins2', 'smoothp', 'ball_'); _grab('ptx_parts.py', '_dup2')
YB, YS, YK, YM, YG = 26.0, 25.0, 16.0, 26.6, 15.0                                         # half widths: receiver, blue cover, stock, magazine, grip
CZ = 0.0; GLW = []; GPN = []; PLH = []; PLC = []; OPX = {}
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
def build_barrel():
    S, S2, K, D, G = M['sup'], M['stl2'], M['blk'], M['gyd'], M['slv']; p = []
    for z, x0, r in ((0, 0, 12.0), (-37.3, -1.2, 11.7)):
        p.append(bevel(lx(0, z, [(x0 - 9, 0), (x0 - 9, r - 4.6), (x0 - 1.2, r - 3.6), (x0, r - 3.0), (x0, r - 1.1), (x0 - 1.4, r), (x0 - 24, r), (x0 - 24, 0)], S, 96), .25, 2, 30)); GLW.append(mat(tube_path('mg', [at3(x0 - 1.6, (r - 3.9) * math.cos(2 * math.pi * i / 48), z + (r - 3.9) * math.sin(2 * math.pi * i / 48)) for i in range(49)], .75, M['cyn'], 8), M['cyn'])); p.append(lx(0, z, [(x0 - 7.6, 0), (x0 - 7.6, r - 4.5), (x0 - 8.6, r - 4.5), (x0 - 8.6, 0)], K, 64))
        p.append(lx(0, z, [(x0 - 11, r), (x0 - 11, r + 2.2), (x0 - 12.6, r + 2.6), (x0 - 15, r + 2.6), (x0 - 15, r)], K, 72))
    zb = (Zp(400, 312.2) + Zp(400, 353.1)) / 2; rb = (Zp(400, 312.2) - Zp(400, 353.1)) / 2; print('BARREL z r', round(zb, 2), round(rb, 2)); x1 = Xp(592, 320)
    p.append(lx(0, zb, [(-70, 0), (-70, rb), (x1, rb), (x1, 0)], S, 96)); p.append(lx(0, zb, [(-80, rb), (-80, rb + 1.6), (-83, rb + 1.6), (-84, rb)], K, 72))
    zn = (Zp(636, 274) + Zp(636, 351.6)) / 2; rn = (Zp(636, 274) - Zp(636, 351.6)) / 2; print('NUT', round(zn, 2), round(rn, 2)); f = lambda u: Xp(u, 315)
    n = lx(0, zn, [(f(583), 0), (f(583), rn * .60), (f(587), rn * .68), (f(596), rn * .72), (f(599), rn * .82), (f(606), rn * .92), (f(613), rn * .985), (f(616), rn), (f(622), rn), (f(622.6), rn - .8), (f(624), rn - .8), (f(624.6), rn), (f(655), rn), (f(661), rn * .95), (f(661), 0)], G, 112)
    a0, a1 = f(633), f(655)
    for i in range(8):
        a = 2 * math.pi * (i + .5) / 8; V = [at3(x, r * math.cos(a + t), zn + r * math.sin(a + t)) for r in (rn - 2.0, rn + 4) for x, t in ((a0, -.2), (a0 - 1.5, -.25), (a1, -.25), (a1, .25), (a0 - 1.5, .25), (a0, .2))]
        cut(n, fix_(mat(_mesh('fl', [tuple(v) for v in V], [tuple(range(6))[::-1], tuple(range(6, 12))] + [(j, (j + 1) % 6, 6 + (j + 1) % 6, 6 + j) for j in range(6)], D), D)))
    p.append(bevel(n, .5, 2, 28)); p.append(lx(0, zn, [(f(580), 0), (f(580), rn * .56), (f(590), rn * .56), (f(590), 0)], K, 72))
    return J('Barrel', p)
def build_hub():                                                                           # front assembly: oval face plate, hub body, strap with ladder, bracket and bolts
    S, S2, K, D, G, H, L_ = M['sup'], M['stl2'], M['blk'], M['gyd'], M['slv'], M['drk'], M['lgt']; p = []
    PLT = hs([(9, 26.6), (17, 23.8), (26, 17.4), (31, 8), (33.4, -6), (34, -24), (33.6, -42), (32, -56), (26, -69), (18, -78.4), (9, -86.6)]); f = xprism(PLT, -12.6, -20, H)
    p.append(bevel(f, 2.0, 2, 25)); p.append(xprism([(y * .93, z * .95 - 1.4) for y, z in PLT], -19, -25, D)); Tf = tree(f)
    q = CAM.at_x(66, 487, -12); y, z = max(-14, q[0]), q[1]; p += [lathe3(at3(-15, y, z), at3(-12.2, y, z), [(0, 0), (0, 6.2), (1, 6.2), (1, 0)], K, 36), lathe3(at3(-15, y, z), at3(-9.4, y, z), [(0, 0), (0, 5.2), (.85, 5.2), (1, 4.5), (1, 0)], S2, 36), lathe3(at3(-15, y, z), at3(-9.2, y, z), [(0, 0), (0, 2.6), (1, 2.6), (1, 0)], K, 6)]
    for (a, b, c_, d_) in ((-6, 2, -60, -70),): p.append(ibox(-14, -12.3, 1, c_, d_, K, .2)) if 0 else p.append(bevel(xprism([(a, c_), (b, c_ - 1), (b, d_ - 1), (a, d_)], -12.35, -14, K), .2, 1, 30))
    B_ = hs([(13, 26), (22, 22.4), (28, 13), (29.4, 2), (28.6, -7), (24.6, -11.4), (24.6, -14.4), (28.4, -18), (29.4, -28), (28.4, -37), (24.6, -41), (24, -72), (14, -82)]); b = xprism(B_, -23, -79, H); p.append(bevel(b, .9, 2, 25)); Tb = tree(b)
    p.append(bevel(xprism([(y * 1.045, (z + 24) * 1.03 - 24) for y, z in B_ if z > -45], -70.6, -80.6, D), .8, 2, 25)); p.append(bevel(cq([(110, 455), (195, 452), (195.4, 488), (188, 491), (112, 500)], 18, 18, 2, H, r=1), .4, 2, 28))
    zk = (Zp(215, 387.6) + Zp(215, 456)) / 2; rk = (Zp(215, 387.6) - Zp(215, 456)) / 2; x = lambda u: Xp(u - 5, 421); print('KNOB', round(zk, 1), round(rk, 1))
    p.append(bevel(lx(0, zk, [(-76, 0), (-76, rk * .93), (x(203), rk), (x(219), rk), (x(222), rk * .97), (x(222.6), rk * .9), (x(226), rk * .9), (x(226.6), rk * .97), (x(231), rk * .95), (x(231.6), rk * .88), (x(236), rk * .88), (x(242), rk * .78), (x(244), rk * .6), (x(244), 0)], H, 96), .4, 2, 30)); p.append(lx(0, zk, [(x(231), 2), (x(231), rk * .93), (x(238), rk * .9), (x(238.6), rk * .8), (x(238.6), 2)], S2, 96))
    # pivot barrel across the top with its bracket cheeks
    c = CAM.at_y(148, 268, 31); p.append(bevel(lathe3(at3(c[0], 29, c[1]), at3(c[0], -29, c[1]), [(0, 0), (0, 9.2), (1, 9.2), (1, 0)], G, 56), .5, 2, 30)); p.append(bevel(cq([(126, 266), (134, 258), (175, 288), (184, 330), (112, 332), (112, 312), (126, 310)], 21, 21, 2, H, r=1.2), .5, 2, 28)); p.append(bevel(cq([(103.6, 270), (121.6, 267.6), (123.6, 286.6), (106, 290)], 19, 19, 1.6, L_, r=1), .5, 2, 28)); p.append(cq([(105, 288), (124, 286), (124, 316), (108, 318)], 18, 18, 1, D, r=1))
    LG = [(124.6, 308), (124.4, 290), (127, 270), (133.6, 257), (143, 251.4), (153, 251.4), (160.6, 257), (164.6, 269), (176.6, 298), (180, 318), (182, 338), (185, 352), (131, 358), (128.6, 340)]
    for s in (1, -1):
        g = pl(LG, 32, 6, 1.5, G, s, 1.0); p.append(bevel(g, .4, 2, 28)); Tg = tree(g); arch = [(142.6, 349.6), (139.6, 330), (138.4, 314), (141.4, 305), (147, 300), (152.6, 299.4), (159.6, 303), (165, 311), (168.4, 326), (171, 347.6), (142.6, 349.6)]
        addp(p, lnC(Tg, arch, s, K, .5, .0, 2)); p.append(bevel(pl(arch[:-1], 32.5, 1.2, .4, G, s, .9), .2, 2, 30)); p.append(pl([(143, 350), (171, 347.8), (171.4, 349.4), (143.4, 351.8)], 32.6, .8, .1, M['bed'], s, .2))
        p += [disc(148, 268, 32.6, 9.4, 2, s, K, 56), disc(148, 268, 34.2, 8.8, 3, s, S2, 56), disc(148, 268, 34.4, 6.4, 3, s, K, 48), disc(148, 268, 35.0, 5.4, 3, s, H, 44), disc(148, 268, 35.2, 3.6, 3, s, D, 36)]
        # hex nut on its saddle, two-screw foot
        sd = [(151, 428), (157.6, 426), (164, 446), (190, 443), (191.6, 424.6), (198, 423.4), (205, 449), (204, 456), (160, 465), (150, 461)]; p.append(bevel(pl(sd, 32, 9, 1.4, H, s, .8), .3, 2, 30)); p.append(pl([(158, 430), (196, 426), (200, 450), (160, 456)], 28.8, 5, .6, D, s, .8))
        p += [disc(175, 434.6, 32.6, 9.2, 4, s, K, 48), disc(175, 434.6, 35.4, 8.6, 5, s, S2, 6), disc(175, 434.6, 36.0, 7.0, 5, s, S2, 40), disc(175, 434.6, 36.2, 5.2, 5, s, K, 36), disc(175, 434.6, 36.9, 4.4, 5, s, S, 36)]
        ft = pl([(143, 473), (179.6, 469.4), (183.6, 477), (184, 499), (180, 502.4), (141, 507.6), (135, 504), (129, 497)], 24, 8, 1.8, H, s, .9); p.append(bevel(ft, .4, 2, 30)); p.append(pl([(144, 474.6), (178, 471), (179, 489), (145, 494)], 24.4, 1.2, .3, D, s, .8))
        for u, v in ((154.6, 483.6), (169.6, 481.6)): p += [disc(u, v, 24.7, 3.5, 1, s, K, 32), disc(u, v, 25.0, 2.9, 1.2, s, H, 32), disc(u, v, 25.1, 1.4, 1.2, s, K, 6)]
        addp(p, lnC(Tb, [(130, 379.6), (196, 374.6)], s, K, .5, .0, 4)); p.append(pl([(183, 335), (189.6, 333), (190, 356), (184.6, 357)], 29.8, 3, .3, K, s, .5))
        p.append(bevel(pl([(80, 344), (90, 343), (93, 352), (93.6, 384), (88, 388), (83.6, 386)], 31.2, 6, 1.2, D, s, .8), .3, 2, 30)); p += [disc(87.6, 365.6, 31.6, 3.4, 1, s, K, 28), disc(87.6, 365.6, 31.9, 1.6, 1, s, S2, 6)]
    # strap loop: closed band with five-slot ladder plates
    o_ = [(0, 58.6), (19, 58.6), (23.4, 57), (26.4, 52), (38.6, 13), (39.4, 8), (39.4, -50), (37.6, -57), (27.4, -83), (23, -88), (0, -89.6)]; i_ = [(0, 51), (17, 51), (20.6, 48.6), (33, 11), (34, 6), (34, -49), (32, -55.6), (22.6, -79), (19, -82.4), (0, -84)]
    b = xprism(full(o_) if 0 else o_ + [(-y, z) for y, z in o_[-2:0:-1]], -20.6, -29.6, S); cut(b, xprism(i_ + [(-y, z) for y, z in i_[-2:0:-1]], 0, -60, S)); p.append(bevel(b, .9, 2, 25))
    for s in (1, -1):
        l = pl([(91, 343.4), (93, 341.4), (123.6, 338.6), (126.4, 342), (130.4, 366), (131.6, 390), (131, 450), (128.6, 454.6), (98.6, 457.6), (96.4, 454), (97.4, 410), (96, 376)], 43.4, 5.0, 1.0, G, s, .9)
        for Q in ([(98, 354.6), (123, 351.6), (124.4, 361.6), (99.4, 365)], [(100.4, 374.6), (127, 371.6), (127.6, 382.6), (101, 385.6)], [(101.6, 395), (127.6, 392.4), (127.8, 402.6), (102, 405.6)], [(102, 415), (128, 412.6), (128, 422.6), (102, 425.6)], [(102, 435), (127.6, 432.6), (127.6, 442), (101.6, 445)]): cut(l, yprism(tri(mx(Q, 43.4)), *((34, 60) if s > 0 else (-60, -34)), K))
        p.append(bevel(l, .35, 2, 30)); p.append(pl([(95.6, 349), (126, 345.6), (130, 449), (99.6, 452)], 40.0, 1.0, .1, K, s, .5))
    return J('Hub', p)
def build_rods():                                                                          # long upper gas rod and lower tension rail with its strut
    S, S2, K, D, G, H = M['sup'], M['stl2'], M['blk'], M['gyd'], M['slv'], M['drk']; p = []; zt, zb = Zp(400, 229.6, -6), Zp(400, 267.2, 7); xa, xb = Xp(196, 258), Xp(640, 238)
    r = xprism(hs([(4.4, zt), (5.4, zt - 1.4), (5.6, zt - 2.6), (8.0, zt - 2.8), (10.4, zt - 5.0), (10.8, zt - 9.4), (8.2, zt - 11.6), (7, zt - 12), (7, zt - 13.4), (9.6, zt - 14.4), (9.8, zb + 3), (7.4, zb)]), xa, xb, S); p.append(bevel(r, .5, 2, 26)); T = tree(r)
    p.append(bevel(cq([(140, 256), (160, 251.6), (168, 249), (177, 243), (184, 241.8), (199, 240.8), (199, 277.4), (176, 279.4), (150, 281), (140, 276)], 10.7, 10.7, 3.4, S, r=1.2), .6, 2, 28))
    for s in (1, -1): addp(p, lnC(T, [(214, 246), (420, 235.4), (630, 226)], s, S2, .3, .0, 5)); p.append(bevel(pl([(174, 270), (190, 259), (300, 254), (300, 259), (192, 264.6), (178, 274)], 9.6, 2, .5, D, s, .6), .2, 1, 30))
    # upper tube socket in front of the blue cover
    zc, rc = (Zp(690, 210.6) + Zp(690, 250)) / 2, (Zp(690, 210.6) - Zp(690, 250)) / 2; x = lambda u: Xp(u, 232); print('RAIL z', round(Zp(400, 421.4), 1), round(Zp(400, 457), 1)); print('TUBE', round(zc, 1), round(rc, 1))
    p.append(bevel(lx(0, zc, [(x(624), 0), (x(624), rc * .8), (x(628), rc * .96), (x(633), rc * 1.02), (x(651), rc * 1.02), (x(653), rc * .94), (x(655), rc * .94), (x(657), rc), (x(724), rc), (x(724), 0)], G, 88), .4, 2, 30)); p.append(bevel(cq([(624, 240), (656, 236), (656, 276), (628, 276)], 13, 13, 2, D, r=1), .4, 2, 28)); p.append(bevel(cq([(655, 240), (672, 238), (672, 300), (657, 300)], 17, 17, 2, H, r=1), .4, 2, 28))
    # lower rail
    yt, yb = Zp(400, 421.4), Zp(400, 457); xa, xb = Xp(188, 470), Xp(640, 420); r = xprism(hs([(4.6, yt), (8.2, yt - 2.6), (8.4, yt - 7.0), (6.2, yt - 8.4), (6.2, yt - 9.8), (9.2, yt - 11.2), (9.4, yb + 3), (7, yb)]), Xp(236, 455), xb, H); p.append(bevel(r, .4, 2, 26)); T = tree(r)
    p.append(bevel(xprism(hs([(6.2, yt - 8.4), (9.2, yt - 11.2), (9.4, yb + 3), (7, yb)]), xa, xb, H), .4, 2, 26))
    for s in (1, -1): addp(p, lnC(T, [(250, 447.6), (400, 431), (560, 412)], s, M['bed'], .22, .0, 5))
    st_ = cq([(557, 406.6), (600, 353), (609, 345.6), (640, 343), (640, 356), (622, 362), (582, 408), (576, 411)], 8.4, 8.4, 2.4, H, r=1); p.append(bevel(st_, .5, 2, 28)); Ts = tree(st_)
    for s in (1, -1): addp(p, lnC(Ts, [(566, 404), (606, 356)], s, M['bed'], .24, .0, 3), lnC(Ts, [(573, 406), (613, 360)], s, K, .4, .0, 3))
    p.append(bevel(cq([(618, 346), (672, 340), (672, 424), (634, 424), (621, 404), (628, 392), (636, 378), (616, 374)], 12, 12, 2, D, r=1), .4, 2, 28)); p.append(bevel(cq([(612, 374), (622, 366), (624, 380), (616, 388)], 9, 9, 1.4, G, r=1), .3, 1, 30))
    q = CAM.at_y(653, 415, 22); p.append(bevel(lathe3(at3(q[0], 24, q[1]), at3(q[0], -24, q[1]), [(0, 0), (0, 11), (.06, 14.8), (.94, 14.8), (1, 11), (1, 0)], G, 64), .8, 3, 30))
    return J('Rods', p)
def window(u, v, Y, rg, lev, p, seed):                                                      # clear dome over swirling liquid, both sides
    c = CAM.at_y(u, v, Y); x0, z0 = c; zl = Zp(u, lev, Y - 3); import random as _r; g = _r.Random(seed)
    for s in (1, -1):
        d = zl - z0; a = math.asin(max(-1, min(1, d / rg))); N = 40; arc = [(x0 + rg * math.cos(a - (math.pi + 2 * a) * i / N), z0 + rg * math.sin(a - (math.pi + 2 * a) * i / N)) for i in range(N + 1)]
        xa, xb = arc[-1][0], arc[0][0]; wav = [(xa + (xb - xa) * i / 22, zl + rg * (.075 * math.sin(i * .9 + seed) + .05 * math.sin(i * 2.1 + 1.3 * seed)) * math.sin(math.pi * i / 22)) for i in range(1, 22)]
        Pq = arc + wav; o = yprism(Pq, Y - 5, Y - 2.4, M['liq']) if s > 0 else yprism(Pq, 2.4 - Y, 5 - Y, M['liq']); PLC.append(o)
        p.append(lathe3(at3(x0, s * (Y - 9), z0), at3(x0, s * (Y - 5.4), z0), [(0, .3), (0, rg + .6), (1, rg + .6), (1, .3)], M['tdk'], 64))
        for k in range(20):                                                                  # foam streaks and swirls
            r0 = rg * (.14 + .043 * k); a0 = g.uniform(-3.3, .1); a1 = a0 + g.uniform(.7, 1.7); C = []
            for i in range(15):
                t = a0 + (a1 - a0) * i / 14; r_ = r0 * (1 + .2 * (i / 14 - .5) + .07 * math.sin(3 * t + k)); X_, Z_ = x0 + r_ * math.cos(t), z0 - rg * .08 + r_ * .92 * math.sin(t)
                if Z_ < zl - 1.4 and math.hypot(X_ - x0, Z_ - z0) < rg - 1.4: C.append(at3(X_, s * (Y - 2.35), Z_))
            if len(C) > 4: PLC.append(mat(tube_path('sw', C, g.uniform(.3, 1.3), (m_ := (M['lq3'], M['lq2'], M['lqd'], M['lq2'], M['lqd'])[k % 5]), 8), m_))
        PLC.append(mat(tube_path('wl', [at3(q[0], s * (Y - 2.4), q[1]) for q in wav[::-1]], .75, M['lq2'], 8), M['lq2']))
        n = 9; GPN.append(lathe3(at3(x0, s * (Y - 1.4), z0), at3(x0, s * (Y + rg * .16), z0), [(1 - math.cos(math.pi / 2 * i / n) if 0 else math.sin(math.pi / 2 * i / n), max(.3, rg * math.cos(math.pi / 2 * i / n) ** .9)) for i in range(n + 1)], M['lens'], 64))
def ringy(u, v, Y, prof, m, n=88): return [yl(u, v, Y, prof, m, s, n) for s in (1, -1)]
def build_receiver():
    S, S2, K, D, G, H, B = M['sup'], M['stl2'], M['blk'], M['gyd'], M['slv'], M['drk'], M['blu']; p = []; Y = YB
    P = [(667, 296.6), (929, 277), (929.4, 314), (920, 329), (913, 345), (912, 404), (904, 426), (882, 449), (856, 463), (833, 472), (826, 481), (819, 512), (813, 535), (800, 557), (782, 569), (765, 572), (747, 565), (728, 548), (707, 521), (705, 498), (704, 480), (690, 466), (680, 446), (677, 428), (677, 338), (668, 318)]
    o = cq(P, Y, Y, 4.6, G, r=1.2); RC = [(713.6, 352), (783, 346), (786, 400), (776, 436), (756, 470), (728, 492), (716, 478), (713.6, 430)]; pocket(o, RC, Y, 13, M['tdk']); o = bevel(o, .6, 2, 28); p.append(o); T = tree(o)
    br = [(668.6, 312), (676, 312.6), (850, 299.4), (868, 301), (884, 311), (896, 328), (903.6, 350), (906, 372), (900, 374), (893, 352), (882, 334), (868, 323), (848, 319.4), (683, 337), (678.6, 330)]
    for s in (1, -1):
        p.append(bevel(pl(br, Y + 6.4, 8, 4.4, G, s, 1.0), .5, 2, 26)); p.append(bevel(pl([(684, 347), (804, 334), (798, 341), (788, 344), (712, 350.6), (712, 433), (685, 436.6)], Y + 1.6, 2.4, .8, G, s, .8), .3, 2, 30)); addp(p, lnC(T, [(681, 338), (681, 440)], s, K, .5, .0, 3))
        p.append(bevel(pl([(676, 440), (709, 436), (711, 455), (704, 468), (692, 471), (681, 462)], Y + 1.4, 2.2, .7, G, s, 1), .3, 2, 30)); p += [disc(693.4, 450.6, Y + 1.8, 8.3, 1.6, s, K, 48), disc(693.4, 450.6, Y + 2.3, 7.4, 2, s, G, 48), disc(693.4, 450.6, Y + 2.5, 3.0, 2, s, M['tea'], 28)]
        for u, v in ((899, 289), (892, 306), (906.4, 304)): p += [disc(u, v, Y + .25, 3.4, .8, s, S2, 32), disc(u, v, Y + .35, 2.7, .8, s, K, 32)]
        p += [disc(780, 445, Y + .6, 7.4, 2, s, K, 44), disc(780, 445, Y + 1.8, 6.6, 3, s, D, 44), disc(780, 445, Y + 2.1, 4.4, 3, s, H, 36), disc(780, 445, Y + 2.2, 2.0, 3, s, K, 6)]
        p.append(bevel(pl([(712, 520), (728, 540), (746, 560), (748, 566), (728, 549), (707, 522)], Y + .8, 1.4, .4, S2, s, .6), .2, 1, 30)); p.append(bevel(pl([(806, 474), (838, 458), (880, 443), (886, 446), (858, 461), (834, 471), (826, 480), (812, 482)], Y + 1.6, 3, 1.0, H, s, .9), .3, 2, 30)); addp(p, lnC(T, [(815, 500), (813, 520)], s, K, .4, .0, 3))
        p += [disc(817.4, 505, Y + .5, 1.8, 1, s, K, 24)]; addp(p, lnC(T, [(672, 306), (860, 292), (900, 290)], s, M['bed'], .22, .0, 5), lnC(T, [(926, 320), (917, 333), (909.6, 350)], s, K, .4, .0, 3))
    # big orb: housing, slotted bezel, chrome lip
    p += ringy(855, 388, 36, [(18, 47.6), (29, 47.6), (31.4, 45.2), (31.4, 40), (24, 40)], G); p += ringy(855, 388, 36, [(24, 45.0), (32.6, 45.0), (33.4, 44.2), (33.4, 40), (24.5, 40)], K); p += ringy(855, 388, 36, [(24, 43.6), (34.4, 43.6), (36.4, 41.6), (36.4, 38.8), (35, 38.2), (25, 38.2)], H); p += ringy(855, 388, 36, [(24, 39.4), (36.6, 39.4), (37.8, 38.4), (37.8, 37.4), (36, 36.9), (25.5, 36.9)], S2)
    c = CAM.at_y(855, 388, 36)
    for s in (1, -1):
        for a in (105, 172, 228, 318, 20): t = math.radians(a); q = lambda r, y: at3(c[0] + r * math.cos(t), s * y, c[1] + r * math.sin(t)); p.append(lathe3(q(42.6, 33), q(42.6, 35.8), [(0, 0), (0, 2.6), (.85, 2.6), (1, 2.1), (1, 0)], K, 24)); p.append(lathe3(q(42.6, 33), q(42.6, 36.1), [(0, 0), (0, 1.5), (1, 1.5), (1, 0)], S2, 6))
    window(855, 388, 36.6, 36.8, 362, p, 3)
    # small orb with the cone bezel and paired notches
    p += ringy(780, 518, 38, [(18, 40.4), (27, 40.4), (28.4, 39), (28.4, 24)], G); p += ringy(780, 518, 38, [(20, 38.4), (29.4, 38.4), (29.4, 24)], K); e = ringy(780, 518, 38, [(22, 36.6), (30.4, 36.6), (31.6, 35.8), (38.0, 27.6), (38.4, 26.4), (38.0, 25.4), (36, 24.4), (25, 24.4)], S2); c = CAM.at_y(780, 518, 38)
    for s, w in zip((1, -1), e):
        for a in (97, 84, 160, 173, 232, 245, 330, 343): t = math.radians(a); n = lambda r, d, y: tuple(at3(c[0] + r * math.cos(t) - d * math.sin(t), s * y, c[1] + r * math.sin(t) + d * math.cos(t))); V = [n(r, d, y) for y in (30.6, 60) for r, d in ((29.6, -.7), (40, -.7), (40, .7), (29.6, .7))]; cut(w, fix_(mat(_mesh('nt', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], K), K)))
        p.append(bevel(w, .25, 1, 35))
    window(780, 518, 38.4, 24.2, 499, p, 5)
    # magazine well collar and rear pin
    p.append(bevel(cq([(690, 494), (742, 490), (820, 500), (816, 528), (742, 540), (709, 538), (707, 533)], YM + 2, YM + 2, 2.6, D, r=1.2), .5, 2, 28)); p.append(bevel(cq([(926, 274), (944, 272.4), (947.4, 276), (947.4, 288), (944, 291.6), (926, 293)], 19, 19, 3, G, r=1.2), .6, 2, 28)); p.append(cq([(916, 280), (936, 280), (938, 312), (924, 316)], 15, 15, 1, K, r=1))
    for s in (1, -1): p.append(pl([(934, 279.4), (946.6, 278.4), (946.6, 285), (934, 286)], 19.2, 1, .2, D, s, .5))
    return J('Receiver', p)
def build_plumbing():                                                                      # pressure drum, elbow, ribbed feed hose, collars; the liquid pipes glow
    S, S2, K, D, H, T_ = M['sup'], M['stl2'], M['blk'], M['gyd'], M['drk'], M['tdk']; p = []; c = CAM.at_y(656, 470.6, 38); print('DRUM', [round(float(q), 1) for q in c]); q = lambda y: at3(c[0], y, c[1])
    p.append(bevel(lathe3(q(-22), q(30), [(0, 0), (0, 19), (.05, 21.6), (.1, 22.4), (.9, 22.4), (.95, 21.6), (1, 19), (1, 0)], H, 88), .5, 2, 30))
    for s in (1, -1):
        p += ([lathe3(q(s * 29), q(s * 35), [(0, 0), (0, 20.4), (.8, 20.4), (1, 19.4), (1, 0)], D, 80), lathe3(q(s * 33), q(s * 35.8), [(0, 0), (0, 17.6), (1, 17.6), (1, 0)], T_, 72), lathe3(q(s * 33), q(s * 37.6), [(0, 0), (0, 16.6), (.8, 16.6), (1, 15.8), (1, 0)], S, 72)] if s > 0 else []) + [lathe3(q(s * 24), q(s * (38 if s > 0 else 26)), [(0, 0), (0, 13.6), (1, 13.6), (1, 0)], K, 64), lathe3(q(s * 24), q(s * (39 if s > 0 else 27)), [(0, 0), (0, 12.8), (.8, 12.8), (1, 12), (1, 0)], H, 64)]
        L = [(652, 466, 38), (662, 466.6, 45), (674, 477, 46), (686, 487, 45), (697, 494, 44), (706, 495.6, 43), (716, 489, 42), (728, 470, 40), (742, 448, 38), (755, 428, 36), (763, 414, 33), (766, 403, 28), (764, 396, 20), (763, 394, 12)]; W = smoothp([mir(Q3(*k), s) for k in L], 10); k_ = (at3(1, 0, 0) - at3(0, 0, 0)).length; w = lambda a, b, r, m, n=28: mat(tube_path('pp', W[a:b + 1], r, m, n), m); rr = 7.9
        p.append(w(0, 34, rr + .5, S2)); PLH.append(w(33, 130, rr, M['plh'])); p.append(w(47, 52, rr + 1.8, S2)); p.append(w(46, 53, rr + 1.0, S)); a_ = W[50]; p.append(lathe3(a_ + Vector((0, s * k_ * (rr + 2.6), 0)), Vector((a_.x, s * k_ * 22, a_.z)), [(0, 0), (0, 2.6), (1, 2.6), (1, 0)], D, 20)); p.append(w(88, 93, rr + 1.8, S2)); p.append(w(87, 94, rr + 1.0, S)); a_ = W[91]; p.append(lathe3(a_ + Vector((0, s * k_ * (rr + 2.6), 0)), Vector((a_.x, s * k_ * 11, a_.z)), [(0, 0), (0, 2.6), (1, 2.6), (1, 0)], D, 20)); PLH.append(mat(tube_path('hl', [v + Vector((0, s * k_ * 5.0, k_ * 6.3)) for v in W[56:85]], 1.0, M['lq3'], 8), M['lq3']))
        b = CAM.at_y(762, 397, 16); p.append(lathe3(at3(b[0], s * 11, b[1]), at3(b[0], s * 19, b[1]), [(0, 0), (0, 15), (.8, 15), (1, 13.6), (1, 9), (.6, 9), (.6, 0)], M['tea'], 56))
        R_ = smoothp([mir(Q3(*k), s) for k in ((703, 479, 32), (712, 466, 34), (721, 446, 33), (727, 420, 30), (729, 396, 29), (734, 376, 28), (747, 363, 26), (762, 359.6, 23), (776, 359, 20))], 12); PLH.append(mat(tube_path('rh', R_, 4.5, M['plh'], 20), M['plh'])); d = 0; last = -9
        for i in range(1, len(R_) - 1):
            d += (R_[i] - R_[i - 1]).length / k_
            if d - last > 3.1: last = d; t = (R_[i + 1] - R_[i - 1]).normalized(); PLH.append(lathe3(R_[i] - t * k_ * .95, R_[i] + t * k_ * .95, [(0, 4.2), (.15, 5.5), (.85, 5.5), (1, 4.2)], M['lq2'], 24))
        t = (R_[1] - R_[0]).normalized(); p.append(lathe3(R_[0] - t * k_ * 5, R_[0] + t * k_ * 5, [(0, 0), (0, 4.6), (.1, 5.6), (.9, 5.6), (1, 4.6), (1, 0)], S2, 28)); t = (R_[-1] - R_[-2]).normalized(); p.append(lathe3(R_[-1] - t * k_ * 2, R_[-1] + t * k_ * 9, [(0, 0), (0, 6.2), (1, 6.2), (1, 0)], D, 28))
    return J('Plumbing', p)
def build_mag():
    O_, K, D, H = M['mgp'], M['blk'], M['gyd'], M['drk']; p = []; Y = YM
    o = cq([(709, 505), (820, 505), (811, 548), (791, 685), (788, 688), (774, 688), (772, 685.6), (698, 686.4), (696, 689), (688, 688), (690, 676), (704, 560)], Y, Y, 7.4, O_, r=1); pocket(o, [(733.6 + 5.6 * math.cos(math.pi * i / 12), 641 + 6.0 * math.sin(math.pi * i / 12)) for i in range(24)], Y, 5, K); p.append(bevel(o, .7, 2, 28)); T = tree(o)
    for s in (1, -1):
        p.append(bevel(pl([(716, 536), (727, 536), (710, 685), (698, 685.4)], Y + 1.5, 2.4, .9, O_, s, .8), .35, 2, 30)); p.append(bevel(pl([(797, 536), (806, 536), (785, 684), (776, 685)], Y + 1.5, 2.4, .9, O_, s, .8), .35, 2, 30))
        p.append(bevel(pl([(700, 676), (788, 674), (786.4, 683), (699, 684)], Y + 1.0, 1.6, .5, H, s, .5), .2, 1, 30))
    x0, x1 = Xp(700, 600, Y), Xp(690, 680, Y)
    return J('Magazine', p)
def build_shell():                                                                         # royal blue cover: leaning walls, rounded crown
    B, B2, K, W, S2, D, G = M['blu'], M['bl2'], M['blk'], M['wht'], M['stl2'], M['gyd'], M['slv']; p = []; Y = YS; zt = Zp(800, 201, 14); zb = Zp(790, 288, Y); x0, x1 = Xp(660, 280, Y), Xp(931, 270, Y); print('SHELL', round(zt, 1), round(zb, 1))
    SEC = hs([(9, zt + .6), (13.4, zt - .4), (16.6, zt - 3), (18.6, zt - 7.4), (24.4, zt - 37), (Y, zt - 44), (Y, zb - .6)]); o = xprism(SEC, x0 + 6, x1 - 6, B); o0 = None
    P = [(663.6, 300), (663.6, 266), (668, 262.4), (690, 258)] + mv([(701, 247.6), (709, 236), (715.6, 221), (719, 210)], 20, Y) + mv([(722, 203), (728, 195), (896, 190), (905, 200), (913, 211)], 15, Y) + [(918, 230), (917, 246), (922, 258), (931, 266), (931, 300)]
    cut(o, yprism(tri(mx(P, Y)), -90, 90, B), op='INTERSECT'); o0 = _dup2(o); o = soft(o, .9, 24); p.append(o); T = tree(o)
    p.append(decal(o0, mv([(905, 201), (912, 208), (917.6, 222)], 18, Y) + [(917.4, 238), (900, 277), (868, 281), (893, 240)], Y, W, .25)); p.append(decal(o0, [(911, 267), (931, 266.4), (931, 281), (905, 281)], Y, W, .25)); bpy.data.objects.remove(o0)
    for s in (1, -1):
        for u, v in ((727, 278.6), (755.4, 276.2), (783.6, 274.2), (811, 272)): p += [disc(u, v, Y + .2, 3.7, 2, s, S2, 32), disc(u, v, Y + .35, 2.8, 2, s, K, 32), disc(u, v, Y + .45, 1.4, 2, s, D, 6)]
        t = txr('ATOMIC', (791, 253.4), (872, 247), Y, s, W, 15.5); p.append(drape(t, T, s)); t = txr('MODEL 60 / ORB CORE', (812, 262), (871, 257.4), Y, s, W, 3.7); p.append(drape(t, T, s))
        cu, cv = 765, 245.6                                                                 # our own atom mark: three crossed orbits and a core
        for a in (0, 60, 120):
            t = math.radians(a); C = []
            for i in range(33): b = 2 * math.pi * i / 32; e_, f_ = 16.4 * math.cos(b), 5.6 * math.sin(b); C.append((cu + (e_ * math.cos(t) - f_ * math.sin(t)) * .86, cv + e_ * math.sin(t) + f_ * math.cos(t)))
            addp(p, lnC(T, C, s, W, .8, .0, 2))
        q = pl([(cu + 3.4 * math.cos(i * math.pi / 8), cv + 4 * math.sin(i * math.pi / 8)) for i in range(16)], Y, .5, .05, W, s, 0); p.append(drape(q, T, s, .3)); addp(p, lnC(T, [(668, 266), (668, 294)], s, B2, .5, .0, 3), lnC(T, [(666, 293), (780, 285), (926, 274.6)], s, B2, .5, .0, 5))
    # rail with raked teeth and its nose block
    zr = Zp(760, 185.6, 9); xa, xb = Xp(706, 196, 9), Xp(896, 190, 9); r = xprism(hs([(8.6, zr), (10.6, zr - 2.2), (10.6, zr - 4.6), (8, zr - 7), (8, zt - 1)]), xa, xb, G); x = Xp(722, 192, 9); i = 0
    while x > Xp(850, 188, 9): cut(r, ibox(x - 5.2, x, 30, zr - 3.8, zr + 5, K, .2)); x -= 11.2
    p.append(bevel(r, .45, 2, 30)); p.append(bevel(cq([(700, 193), (703, 187.4), (712, 186.6), (717, 190), (717, 201), (704, 204)], 11.4, 11.4, 2, G, r=1.2), .5, 2, 28))
    return J('Shell', p)
def build_optic():                                                                         # blue projector yoke on the rail throws a cyan screen across the bore line
    B, K, D, S2, H = M['blu'], M['blk'], M['gyd'], M['stl2'], M['drk']; p = []; g = []; Y = 20.0
    N = [(857, 190), (857.6, 172), (861, 156), (868, 133), (873, 127.6), (889, 127), (893, 130), (893.6, 187), (890, 192)]; o = cq(N, Y, Y, 2.0, B, r=1.2); zs = Zp(870, 172, 11); x0 = Xp(875, 160, Y); cut(o, ibox(x0 + 60, x0 - 60, 11.4, zs, zs + 90, B, .1)); p.append(bevel(o, .8, 3, 28)); p.append(bevel(cq([(846, 186), (895, 183), (896, 198), (848, 202)], 14, 14, 1.4, D, r=1), .4, 2, 28)); p.append(ibox(Xp(866, 175, 11), Xp(890, 172, 11), 11.2, zs - 1, zs + 1.4, K, .3))
    c_ = CAM.at_y(885, 160, 27); p.append(lathe3(at3(c_[0], -19, c_[1]), at3(c_[0], -21, c_[1]), [(0, 0), (0, 7), (.7, 7), (1, 6.4), (1, 0)], S2, 48))
    for s in (1,):
        c = CAM.at_y(885, 160, 27); f = lambda y: at3(c[0], s * y, c[1]); p.append(lathe3(f(19), f(26.6), [(0, 0), (0, 12.2), (.85, 12.2), (1, 11), (1, 0)], H, 72)); p.append(lathe3(f(25), f(27.2), [(0, 0), (0, 9.2), (.8, 9.2), (1, 8.6), (1, 0)], D, 56)); p.append(lathe3(f(25), f(27.6), [(0, 0), (0, 6.4), (.8, 6.4), (1, 6), (1, 0)], S2, 48))
        for i in range(30):
            a = 2 * math.pi * i / 30; q = lambda r, t, y: tuple(at3(c[0] + r * math.cos(a + t), s * y, c[1] + r * math.sin(a + t))); V = [q(r, t, y) for y in (20.4, 26.0) for r, t in ((11.6, -.06), (13.1, -.045), (13.1, .045), (11.6, .06))]; p.append(fix_(mat(_mesh('kn', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], H), H)))
        p.append(pl([(882, 153), (884.6, 152), (889, 166), (886.6, 167)], 27.75, .5, .05, K, s, .3)); bolt(867, 185, Y, 2.6, s, p)
    xg = Xp(872, 140, 0); GPN.append(ibox(xg + .6, xg - .6, 11.3, zs, Zp(870, 116, 0), M['lens'], .3))
    xs = -473.0; a = lambda u, v: CAM.at_x(u, v, xs); c0 = a(726, 132); W = (a(763.5, 132)[0] - a(690.5, 132)[0]) / 2; zt = (a(700, 92)[1] + a(752, 93)[1]) / 2; zb = (a(700, 171)[1] + a(752, 176)[1]) / 2; c = (zt + zb) / 2 + 1.2; OPX['c'] = (0.0, c); OPX['x'] = xs; k1, k2 = 9.6, 12.0; hh = (zt - zb) / 2; print('SCREEN', round(float(c0[0]), 1), round(float(W), 1), round(float(zt), 1), round(float(zb), 1), round(float(c), 1), 'photo cross z', round(float(c0[1]), 1))
    out = [(W, zt - k2), (W - k1, zt), (-W + k1, zt), (-W, zt - k2), (-W, zb + k2), (-W + k1, zb), (W - k1, zb), (W, zb + k2)]; g.append(xprism(out, xs + .4, xs - .4, M['lens'])); gl = []
    def bar(P, Q, w): dy, dz = Q[0] - P[0], Q[1] - P[1]; L_ = math.hypot(dy, dz); ny, nz = -dz / L_ * w / 2, dy / L_ * w / 2; gl.append(xprism([(P[0] + ny, P[1] + nz), (Q[0] + ny, Q[1] + nz), (Q[0] - ny, Q[1] - nz), (P[0] - ny, P[1] - nz)], xs + (1.0 if w > .5 else .5), xs - (1.0 if w > .5 else .5), M['cyn']))
    for i in (0, 2, 3, 4, 6, 7): bar(out[i], out[(i + 1) % 8], 1.5)
    for s in (1, -1):
        for z in (zt, zb): bar((s * (W - k1), z), (s * (W - k1 - 11), z), 1.7)
        bar((s * W, c), (s * 13.6, c), 1.5); bar((s * 9.6, c), (s * 4.2, c), 1.3); bar((0, c + s * 5), (0, c + s * 10), .9); bar((0, c + s * 12.6), (0, c + s * 23), .9); bar((0, c + s * 25), (0, c + s * (hh - 3)), .8) if hh > 29 else None
        for i in range(1, 4): zz = c + s * i * hh * .25; w_ = W - 1.2; bar((-w_, zz), (-W * .36, zz), .4); bar((w_, zz), (W * .36, zz), .4)
        for i in range(2, 7): bar((s * i * W * .125, c - 6), (s * i * W * .125, zb + 2.5), .4); bar((s * i * W * .125, c + 6), (s * i * W * .125, zt - 2.5), .4)
    bar((-1.0, c), (1.0, c), 2.0); GLW.extend(gl); GPN.extend(g)
    return J('Optic', p)
def build_truss():                                                                         # sculpted rear frame, buffer tube, hinge block with its latch
    G, S, S2, K, D, H = M['slv'], M['sup'], M['stl2'], M['blk'], M['gyd'], M['drk']; p = []
    p += limb([(906, 220, 11, 5.4), (940, 218.6, 11, 5.4), (975, 216, 11, 5.8), (990, 212, 11, 7), (1004, 208, 11, 7.4)], 6, G); p += limb([(912, 238, 11, 5.0), (940, 259, 11, 4.8), (966, 280, 11, 5.0), (982, 291, 11, 6.4), (996, 300, 11, 7.4)], 5, G); p += limb([(992, 222, 11, 8.6), (996, 238, 11, 4.8), (999, 258, 11, 4.4), (1002, 276, 11, 4.8), (1000, 296, 11, 7.4)], 5, G)
    for s in (1, -1):
        p.append(bevel(pl([(974, 211), (986, 206), (1008, 191.6), (1016, 190.4), (1022, 196), (1023.6, 204), (1020, 214), (1001, 240), (992, 240), (989, 226), (982, 221), (972, 220)], 16.4, 10.8, 3.4, G, s, 1.2), .8, 3, 26)); p.append(bevel(pl([(972, 281), (986, 288), (998, 284), (1006, 276), (1010, 290), (998, 314), (988, 316), (980, 300)], 16.0, 10, 3.2, G, s, 1.2), .8, 3, 26))
        p += [disc(1015.4, 203, 16.6, 7.0, 1.2, s, K, 44), disc(1015.4, 203, 18.0, 6.0, 3, s, D, 44), disc(1015.4, 203, 18.3, 3.8, 3, s, H, 36)]
    zt = Zp(990, 258, 0); r = 15.6; zc = zt - r; print('BUFFER', round(zc, 1)); p.append(lx(0, zc, [(Xp(908, 270), 0), (Xp(908, 270), r - 2), (Xp(912, 270), r), (Xp(1060, 262), r), (Xp(1060, 262), 0)], S, 80)); p.append(bevel(lx(0, zc, [(Xp(908, 270), 0), (Xp(908, 270), r + 3), (Xp(926, 270), r + 3), (Xp(929, 270), r + 1), (Xp(929, 270), 0)], G, 80), .5, 2, 30))
    p.append(bevel(cq([(938, 290), (985, 294), (994, 310), (994, 344), (950, 344), (945, 322), (948, 306)], 9, 9, 2.4, K, r=1.2), .5, 2, 28)); p += limb([(962, 296, 6, 5), (955, 316, 7, 6), (956, 342, 7, 6)], 6, D); p += limb([(980, 298, 7, 4), (976, 314, 9, 4.6), (977, 340, 9, 4.6)], 4, D)
    for s in (1, -1): p.append(bevel(pl([(972, 320), (982, 319), (983, 328), (973, 329)], 14.6, 2, .5, S2, s, .8), .3, 2, 30))
    Y = 20.0; o = cq([(909, 347), (931, 343.6), (990, 338), (992, 424), (941, 430), (939, 421), (903, 424), (911, 400)], Y, Y, 3.4, G, r=1.1); pocket(o, [(934, 344), (942, 343), (942, 420), (934, 421)], Y, 5, K); p.append(bevel(o, .5, 2, 28)); T = tree(o)
    p += [yl(948, 344, 22, [(-22, .3), (-22, 11.6), (22, 11.6), (22, .3)], G, 1, 64)] + ringy(948, 344, 22, [(20, 9.4), (22.6, 9.4), (22.6, .3)], K, 56)
    for s in (1, -1):
        p.append(bevel(pl([(941, 362), (945.6, 350), (954, 343), (962, 346), (967, 354), (967.4, 364), (961.6, 372), (964, 378), (957.6, 389), (949, 397), (952, 404), (956, 408), (948, 407), (941, 399)], Y + 6.0, 6, 1.8, G, s, 1.2), .6, 3, 26)); p.append(pl([(951, 366), (957, 362.6), (960.6, 370), (956, 380), (949.6, 392), (948, 388), (954, 374)], Y + 6.15, .6, .1, K, s, .8))
        p += [mat(tube_path('lt', smoothp([mir(Q3(*q), s) for q in ((949, 398, Y + .6), (958, 391, Y + .6), (964, 379, Y + .8), (974, 377, Y + .6), (984, 374, Y + .6), (988, 370, Y + .4))]), 1.3, S2, 10), S2)]; addp(p, lnC(T, [(966, 373), (978, 372), (986, 368)], s, K, .7, .0, 3), lnC(T, [(911, 349), (930, 346)], s, M['bed'], .36, .0, 3), lnC(T, [(962, 343), (988, 340.6)], s, M['bed'], .36, .0, 3)); p.append(bevel(pl([(948, 407), (955, 407), (955, 418), (948, 420)], Y + 1.4, 3, .6, G, s, .5), .3, 2, 30))
    return J('Truss', p)
def build_grip():
    R_, K = M['rub'], M['blk']; p = []; Y = YG + .8; FR = mv([(910, 421), (913, 437), (911, 450), (904.4, 463), (907, 472), (915, 477), (932, 474), (948, 498), (964, 532), (971, 549)], -8.4, Y)
    o = cq(FR + [(1003, 550), (1024, 543), (1035, 531), (1034, 518), (1012, 461), (986, 423)], Y, Y, 6.0, R_, r=1.6); p.append(bevel(o, 1.4, 3, 26)); T = tree(o)
    for s in (1, -1):
        p.append(bevel(pl([(975, 430), (990, 424.6), (1014, 461), (1037, 519), (1037, 532), (1020, 546), (998, 549), (984, 500)], Y + .3, 3, 1.2, R_, s, 1), .4, 2, 28))
        for L in ([(925, 436), (960, 437), (986, 433)], [(925, 465), (960, 463), (1010, 453)], [(942, 487), (975, 487), (1022, 476)], [(955, 509), (985, 507), (1031, 496)], [(966, 528), (990, 525), (1034, 514)]): addp(p, lnC(T, L, s, K, 1.1, .0, 3))
    return J('Grip', p)
def build_trigger(): return J('Trigger', [bevel(cq([(878, 416), (893, 413), (898, 436), (897, 458), (893, 475), (877.6, 471), (883.6, 454), (884, 434)], 5.4, 5.4, 1.6, M['slv'], r=1.4), .8, 3, 28)])
def build_stock():
    B, B2, G, S, S2, K, D, H, W, LG = M['blu'], M['bl2'], M['slv'], M['sup'], M['stl2'], M['blk'], M['gyd'], M['drk'], M['wht'], M['lgy']; p = []; Y = YK
    HL = [(1000.6, 408), (1001, 388), (1008, 373), (1022, 364), (1050, 359.4), (1086, 355), (1092, 368), (1087, 404), (1073, 442), (1054, 468), (1042, 472), (1024, 462), (1008, 440)]; TOE = mv([(972, 552), (974, 562), (973, 572), (969, 583), (963, 593), (960, 600), (960.4, 606), (964, 610.6)], -9, Y)
    P = [(990, 424), (990, 336), (996, 314), (1009, 292), (1031, 274), (1060, 266), (1174, 257.6), (1256, 249.4), (1267, 256), (1270, 270), (1262, 372), (1255, 383), (1220, 391), (1207, 403), (1190, 431), (1095, 563), (1066, 603), (1040, 610), (1006, 617.4), (990, 618)] + TOE[::-1] + [(994, 546), (1006, 500), (988, 440)]
    o = cq(P, Y, Y, 5.0, B, r=1.2); o0 = _dup2(o); o = cut(o, yprism(tri(mx(cr(HL, 2, .22), Y)), -90, 90, B)); o = soft(o, 2.6, 24); flare(o, HL, Y, 9, 9.5, B); PQ = pill((1141, 441), (1104, 507), 6.8); pocket(o, PQ, Y, 5, D); o = tidy(o); p.append(o); T = tree(o)
    for Q in ([(1186.4, 258), (1211.4, 256), (1178.6, 321.4), (1152.4, 324.6)], *strip([(1144.6, 338.4), (1118, 390), (1098, 405), (1084, 424), (1075, 446), (1070, 470), (1064, 492), (1051, 517), (1030, 554), (1012, 584), (1000, 612.6)], [(1172, 334.6), (1149, 377), (1135, 401), (1122, 424), (1110, 445), (1095, 473), (1082, 498), (1072, 517), (1053, 556), (1039, 584), (1026.6, 609)])): p.append(decal(o0, Q, Y, W, .2))
    for Q in ([(1177, 323.4), (1253, 313.8), (1251, 321), (1172.6, 331)], [(1160.6, 352), (1167.6, 350.6), (1165.6, 419), (1158.6, 420)]): p.append(decal(o0, Q, Y, LG, .2))
    bpy.data.objects.remove(o0); k = .9
    TP = [(1000, 322), (1000.6, 312), (1012, 292.6), (1032, 276), (1060, 268), (1175, 259.6), (1149.6, 308.6), (1076, 318)]; BW = [(990.4, 424), (990.4, 330), (996, 314), (1002, 310), (1002, 346), (1016, 353), (1004.4, 366), (999, 384), (998.4, 416), (1006, 448), (1026, 478), (1052, 494), (1043, 514), (1030, 538), (1010, 551), (996, 554), (994, 550), (1002, 549), (1018, 542), (1029, 531), (1027, 518), (1004, 462), (978, 425)]
    for s in (1, -1):
        t = pl(TP, Y + k, 2.2, .8, G, s, 1.0); p.append(bevel(t, .3, 2, 30)); Tt = tree(t); w = pl(BW, Y + k + .3, 6, 1.0, G, s, .9); p.append(bevel(w, .4, 2, 30)); p += [disc(1074, 293.6, Y + k + .3, 9.4, 1.4, s, K, 56), disc(1074, 293.6, Y + k + .9, 8.4, 2, s, G, 56), disc(1074, 293.6, Y + k + 1.1, 4.4, 2, s, D, 40), disc(1074, 293.6, Y + k + 1.3, 3.4, 2, s, S2, 36)]
        # cocking handle in its slot
        e = pl(pill((1012, 334), (1064, 328), 10.4), Y + k + .5, 2, .6, G, s, .3); p.append(bevel(e, .3, 2, 30)); p.append(pl(pill((1012, 334), (1063, 328), 7.0), Y + k + .62, .5, .05, K, s, .2)); p.append(bevel(pl([(1000, 333), (1035, 331), (1037, 334), (1037, 350), (1034, 353), (1000, 349)], Y + 13, 13, 1.4, G, s, .8), .5, 2, 30))
        for i in range(4): p.append(pl([(1077 + i * 8, 323.4 - i * .9), (1081.6 + i * 8, 322.8 - i * .9), (1087 + i * 8 - 6, 332.6 - i * .9), (1082.6 + i * 8 - 6, 333.2 - i * .9)], Y + .2, .5, .04, W, s, .1))
        p.append(pl([(1111, 326.6), (1141, 323), (1138, 326.8), (1109, 330.4)], Y + .2, .5, .04, W, s, .1)); p.append(txr('ORB CORE', (1112, 323.6), (1143, 319.8), Y + .14, s, W, 4.4))
        for u, v in ((1230.6, 281.6), (1220.4, 304), (1238.4, 302)): p += [disc(u, v, Y + .15, 5.0, .8, s, B2, 40), disc(u, v, Y + .25, 4.2, .8, s, K, 40)]
        bolt(1187.4, 400, Y, 4.4, s, p)
        # rear lower grip panel with its finger slot
        lp = pl([(1190, 431), (1186, 426), (1172, 421.6), (1158, 421), (1139, 427), (1121, 440), (1086, 498), (1078.6, 519), (1081, 541), (1094, 561)], Y + 1.4, 5, 1.4, G, s, 1.0); cut(lp, yprism(tri(mx(PQ, Y)), *((Y - 12, 60) if s > 0 else (-60, 12 - Y)), D)); p.append(bevel(lp, .5, 3, 28))
        addp(p, lnC(T, [(1174, 262), (1150, 312), (1075, 321)], s, K, .4, .0, 4), lnC(T, [(1000, 614), (1064, 602)], s, H, .8, .0, 3), lnC(T, [(1093, 372), (1088, 408), (1074, 446), (1056, 472), (1040, 476), (1020, 466)], s, B2, .6, .0, 3), lnC(T, [(1258, 258), (1262, 270), (1255, 372)], s, B2, .5, .0, 4))
    p.append(bevel(cq([(986, 547), (1006, 543), (1010, 551), (997, 555.6), (986, 555)], Y + 1.2, Y + 1.2, 4.4, G, r=1), .6, 2, 28))
    # rounded upper housing with the tube mouth, rear band
    z = lambda u, v: Zp(u, v, 0); zc = Zp(990, 258, 0) - 15.6; r1 = z(1040, 241) - zc; x = lambda u: Xp(u, 256); print('HOUSING r', round(r1, 1)); h = lx(0, zc, [(x(1000), 16.4), (x(1000), r1 - 1.6), (x(1003), r1), (x(1022), r1), (x(1110), r1 - 5), (x(1200), r1 - 7), (x(1200), 0), (x(1016), 0), (x(1016), 16.4)], G, 88); h = cut(h, ibox(200, -1500, 15.8, -200, 200, G, .1), op='INTERSECT'); p.append(bevel(h, .6, 2, 30))
    b = cq([(1194, 252), (1202, 234), (1212, 229.6), (1254, 228), (1266, 236), (1274, 253), (1275, 268), (1266, 372), (1258, 382), (1250, 380), (1258, 300), (1262, 266), (1256, 254), (1194, 258)], Y + 1.4, Y + 1.4, 4.4, G, r=1.4); p.append(bevel(b, .9, 3, 26)); p.append(bevel(cq([(1204, 236), (1210, 228), (1218, 230), (1225, 246), (1216, 249), (1208, 246)], 13, 13, 2, K, r=1.2), .5, 2, 28))
    return J('Stock', p)
def build_can():                                                                           # teal gas bottle lying across the top, valve to the rear
    T_, T2, K, D, S, S2 = M['bot'], M['tdk'], M['blk'], M['gyd'], M['sup'], M['stl2']; p = []; A = CAM.at_y(1055, 207.6, 13); E = CAM.at_y(1192, 248, -14); P0, P1 = at3(A[0], 13, A[1]), at3(E[0], -14, E[1]); L = (P1 - P0).length / (at3(1, 0, 0) - at3(0, 0, 0)).length; r = 23.2; print('CAN', round(L, 1)); f = lambda Q, m, n=88: lathe3(P0, P1, [(a / L, b) for a, b in Q], m, n); q = L / 157
    p.append(bevel(f([(0, 0), (0, 12), (.4, 12.4), (.4, 13.2), (0, 13.6), (0, 20.4), (.6, 21.6), (2.4, r), (15 * q, r), (16 * q, r - .8), (17 * q, r - .8), (17 * q, 0)], M['bcp']), .3, 2, 30)); p.append(f([(-.7, 0), (-.7, 9.4), (.4, 10), (.4, 0)], T2, 64)); p.append(f([(-.2, 14.6), (-.2, 17.6), (.6, 17.6), (.6, 14.6)], T2, 72))
    p.append(f([(16 * q, 0), (16 * q, r - .4), (20 * q, r), (74 * q, r), (76 * q, r - .3), (76 * q, 0)], T_)); p.append(f([(75 * q, 0), (75 * q, r - .2), (86 * q, r - .4), (86 * q, 0)], M['bl2'])); p.append(f([(85 * q, 0), (85 * q, r - .4), (94 * q, r - 1.2), (94 * q, 0)], T_)); p.append(bevel(f([(93 * q, 0), (93 * q, r - .4), (99 * q, r - .8), (103 * q, r - 3), (104 * q, r - 6), (104 * q, 0)], D), .4, 2, 30))
    for a, b in ((20, .3), (74.6, .3)): p.append(f([(a * q, r - 1), (a * q, r + b), ((a + 1.4) * q, r + b), ((a + 1.4) * q, r - 1)], T2))
    p.append(bevel(f([(103 * q, 0), (103 * q, 14.6), (106 * q, 15.4), (113 * q, 15.4), (114 * q, 14), (116 * q, 14), (117 * q, 15.8), (124 * q, 15.8), (126 * q, 14), (132 * q, 13), (157 * q, 12.4), (157 * q, 0)], S, 72), .4, 2, 30)); d = (P1 - P0).normalized(); k = L * (at3(1, 0, 0) - at3(0, 0, 0)).length; e1 = d.orthogonal().normalized(); e2 = d.cross(e1); m_ = k / L
    for i in range(16):
        a = 2 * math.pi * i / 16; w = lambda t, r_, g: tuple(P0 + d * (t * q * m_) + (e1 * math.cos(a + g) + e2 * math.sin(a + g)) * r_ * m_); V = [w(t, r_, g) for t in (105, 112.6) for r_, g in ((14.8, -.12), (17.0, -.1), (17.0, .1), (14.8, .12))]; p.append(fix_(mat(_mesh('kn', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], S2), S2)))
    p.append(f([(126 * q, 12), (126 * q, 15), (130 * q, 15), (130 * q, 12)], S2, 72)); p.append(bevel(cq([(1140, 240), (1206, 236), (1206, 256), (1140, 260)], 11, 11, 2, D, r=1), .4, 2, 28))
    return J('Can', p)
def build_butt():
    R_, G, K, D, S2, H = M['pad'], M['slv'], M['blk'], M['gyd'], M['stl2'], M['drk']; p = []; Y = 16.4
    p.append(bevel(cq([(1262, 226), (1274, 220.6), (1292, 217.8), (1311, 217.8), (1321, 219.6), (1328, 225), (1331.4, 233), (1331.6, 243), (1329, 262), (1300.6, 476), (1299, 479), (1280, 478), (1309, 262), (1302, 250), (1262, 256)], Y + 1.2, Y + 1.2, 4.6, R_, r=1.4), 1.2, 3, 26))
    o = cq([(1258, 256), (1300, 249.6), (1308, 254), (1310, 266), (1286, 478), (1275, 480), (1269, 474), (1266, 440), (1266, 392), (1266, 378)], Y, Y, 3.4, G, r=1.3); SL = pill((1277, 276), (1268, 356), 6.2); pocket(o, SL, Y, 10, K); p.append(bevel(o, .8, 3, 28)); T = tree(o)
    lo = cq([(1264, 384), (1274, 379), (1282, 392), (1274, 480), (1270, 478), (1266, 470), (1264, 440)], Y + .8, Y + .8, 4, D, r=1.4); p.append(bevel(lo, .8, 3, 28))
    for s in (1, -1): addp(p, lnC(T, [(1296, 258), (1302, 264), (1276, 474)], s, K, .8, .0, 4), lnC(T, [(1288, 262), (1264, 470)], s, D, .6, .0, 4))
    p.append(bevel(cq([(1240, 262), (1284, 258), (1276, 340), (1240, 340)], 8, 8, 1, K, r=1), .3, 1, 30))
    # folding arm above the housing
    for s in (1, -1): p.append(bevel(pl([(1190, 196), (1196, 190.6), (1205, 191), (1213, 201), (1223, 212), (1224, 229), (1212, 238), (1206, 236), (1203, 224), (1191, 206)], 12.4, 7.4, 2.4, G, s, 1.2), .7, 3, 26)); p += [disc(1202.4, 202.4, 12.8, 8.2, 1.6, s, K, 48), disc(1202.4, 202.4, 14.2, 7.0, 3, s, S2, 48), disc(1202.4, 202.4, 14.5, 5.2, 3, s, K, 40), disc(1202.4, 202.4, 15.4, 4.2, 3, s, G, 36)]
    c = CAM.at_y(1202.4, 202.4, 12); p.append(lathe3(at3(c[0], -11, c[1]), at3(c[0], 11, c[1]), [(0, 0), (0, 5.4), (1, 5.4), (1, 0)], D, 40)); p += limb([(1216, 216, 8, 5.4), (1234, 217, 8, 4.2), (1254, 219, 8, 4.4), (1272, 221, 8, 5.4)], 4.4, G); p.append(bevel(cq([(1246, 215), (1251, 209.6), (1258, 209.6), (1263, 214), (1270, 210.4), (1274, 216), (1274, 226), (1246, 224)], 11, 11, 2.4, G, r=1.4), .7, 3, 28))
    for s in (1, -1): p += [disc(1254, 214.6, 11.3, 3.0, 1, s, K, 32)]
    return J('Butt', p)

def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('aga_' + n, a, b, **{**dict(metal=.8, rough=.4, wear='#b8b4aa', edge=1.1, scratch=.4, dirt=.4, patch=.06, pits=.15, rust=0), **k}, seed=sd)
    L_ = dict(metal=0, rough=.5, edge=.2, scratch=0, dirt=0, pits=0)
    for i, (n, a, b, k) in enumerate((('blu', '#1b3786', '#183178', dict(metal=.35, rough=.4, wear='#6f8ccc', scratch=.12, edge=.8)), ('bl2', '#152c70', '#122662', dict(metal=.35, rough=.46, wear='#4a66a8', scratch=.1)), ('slv', '#85837c', '#787670', dict(metal=.85, rough=.4, wear='#c4beb0')), ('sup', '#6f6e69', '#62615c', dict(metal=.9, rough=.34, scratch=.2)), ('gyd', '#484846', '#3e3e3c', dict(wear='#86837a')), ('drk', '#34363a', '#2c2e32', dict(metal=.7, rough=.44, wear='#75787c')), ('stl2', '#9a978f', '#8a8780', dict(metal=.92, rough=.32, wear='#dedace')), ('lgt', '#c9c6bd', '#b6b3aa', dict(metal=.5, rough=.44)), ('bed', '#c4c0b4', '#aeaa9e', dict(rough=.4, dirt=.2, patch=0)), ('wht', '#d9dbdc', '#c9cbcd', dict(metal=.05, rough=.5, wear='#97a0ac', scratch=.4, patch=.05)), ('lgy', '#8e939c', '#80858e', dict(metal=.2, rough=.5)), ('tea', '#1f8a8e', '#19777b', dict(metal=.4, rough=.3, wear='#6fd8d4', patch=0)), ('tdk', '#0f3a3e', '#0b2c30', dict(metal=.2, rough=.4, wear='#2a7a7c', scratch=0)), ('bot', '#1f96a2', '#157080', dict(metal=.6, rough=.28, wear='#6fd0d4', patch=.5)), ('bcp', '#3f7f90', '#346c7c', dict(metal=.5, rough=.36, wear='#86c4cc')), ('rub', '#2b2f33', '#24282b', dict(metal=.05, rough=.68, wear='#51565a')), ('rb2', '#4a5056', '#40464b', dict(metal=.05, rough=.6)), ('mgp', '#2e2f30', '#262728', dict(metal=.4, rough=.5, wear='#66676a')), ('pad', '#363d43', '#2e353a', dict(metal=.05, rough=.62, wear='#5c646a')), ('liq', '#10d2cc', '#07a8a6', dict(L_, wear='#7ffff6', patch=1.6)), ('lq2', '#5cf6ee', '#36e2da', dict(L_, wear='#c8fffb')), ('lq3', '#c4fffa', '#9af8f0', dict(L_, wear='#ffffff')), ('lqd', '#068a8c', '#05787c', dict(L_, wear='#10b8b8')), ('plh', '#18cfc8', '#0fb4b0', dict(L_, wear='#8ffff6', patch=1.0)), ('blk', '#121314', '#0e0f10', dict(metal=0, rough=.9, wear='#2a2b2c', edge=.2, scratch=0)))): M[n] = W_(n, a, b, 99110 + i, **k)
    energy('cyn', '#2fd8d4', 1.0); M['lens'] = simple('aga_frs_gls', '#8fe4e4', rough=.05); M['pin'] = M['dk'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, PLH, PLC, GL)]
    for n, f in (('Barrel', build_barrel), ('Hub', build_hub), ('Rods', build_rods), ('Receiver', build_receiver), ('Plumbing', build_plumbing), ('Magazine', build_mag), ('Shell', build_shell), ('Optic', build_optic), ('Truss', build_truss), ('Grip', build_grip), ('Trigger', build_trigger), ('Stock', build_stock), ('Can', build_can), ('Butt', build_butt)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    crown(O['Stock'], [(-22, 1), (0, .97), (12, .90), (24, .74), (42, .56)]); crown(O['Butt'], [(-20, 1), (10, .95), (26, .84), (42, .62)]); crown(O['Optic'], [(84, 1), (104, .93), (124, .80)]); crown(O['Truss'], [(20, 1), (44, .94), (70, .78)])
    for n, k in (('GlowCyan', GLW), ('PlasmaPipes', PLH), ('PlasmaOrbs', PLC), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 975, 480); pr('TRIG', 888, 445); pr('FORE', 690, 600); pr('MAG', 750, 640); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX['c'][1]), 1)); tri_report(O)
    return finish(O, 'ATOMIC AGE', {}, {'Trigger': at3(Xp(886, 416), 0, Zp(886, 416)), 'Magazine': at3(Xp(760, 580), 0, Zp(760, 580))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
