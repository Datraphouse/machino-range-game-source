# THE HAMBURGER low-bore armoured revolver (game id hmb, build id hbg). Traced through the solved photo camera (refcam/hbg_vp.py) on Uncommon Grade/The Hamburger.jpg.
# Moving: Cylinder, Trigger, Hammer. See-through: OpticGlass. Self-lit: Glow.
_b0 = open(os.path.join(_d, 'bnc_parts.py'), encoding='utf8').read().split('\ndef build_tube()')[0]
exec(_b0.replace("'bnc_vp.py'", "'hbg_vp.py'").replace('bnc_vp.py', 'hbg_vp.py'))
_b1 = open(os.path.join(_d, 'bnc_parts.py'), encoding='utf8').read(); exec(_b1[_b1.index('def pip_('):_b1.index('def build_all()')]); exec(_b1[_b1.index('def flipy('):_b1.index('def build_stock()')])
def Zn(px, py, y): return CAM.at_y(px, py, y)[1]
def skp(T, P_, d0, d1, s, m, k=1.0):                                                      # flat plate / cutter standing on the skin where the photo outline lands
    H = [hit(T, *q[:2]) for q in P_]; H = [h for h in H if h[0] is not None]; n = sum((h[1] for h in H), Vector()).normalized(); c = sum((h[0] for h in H), Vector()) / len(H); Q = [h[0] - n * (h[0] - c).dot(n) for h in H]; N = len(Q)
    V = [mir(q + n * d0, s) for q in Q] + [mir(c + (q - c) * k + n * d1, s) for q in Q]
    return fix_(_mesh('sk', [tuple(v) for v in V], [tuple(range(N)), tuple(range(N, 2 * N))] + [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)], m))
def pad(T, P_, h, s, m, e=.965):                                                         # soft inlay that follows a curved grip: rings of the outline dropped on the skin
    cx, cy = sum(q[0] for q in P_) / len(P_), sum(q[1] for q in P_) / len(P_); V = []; n = len(P_); K = [(1.0, -.6), (.998, h * .55), (e, h), (.8, h), (.6, h), (.4, h), (.2, h)]
    for k, d in K:
        for q in P_:
            a, nn = hit(T, cx + (q[0] - cx) * k, cy + (q[1] - cy) * k); V.append(tuple(mir(a + nn * d, s)) if a is not None else V[-1])
    F = [(n * j + i, n * j + (i + 1) % n, n * j + n + (i + 1) % n, n * j + n + i) for j in range(len(K) - 1) for i in range(n)] + [tuple(n * (len(K) - 1) + i for i in range(n))]; return fix_(_mesh('pd', V, F, m))
def twin(o):                                                                              # add the mirrored far side to the same mesh
    b = bmesh.new(); b.from_mesh(o.data); g = bmesh.ops.duplicate(b, geom=b.verts[:] + b.edges[:] + b.faces[:])['geom']; N = [e for e in g if isinstance(e, bmesh.types.BMFace)]
    for e in g:
        if isinstance(e, bmesh.types.BMVert): e.co.y = -e.co.y
    bmesh.ops.reverse_faces(b, faces=N); b.to_mesh(o.data); b.free(); return o
def rsq(u0, v0, u1, v1, r=3, sl=0.0):                                                    # rounded photo rectangle, sl = slope of its long sides
    o = []
    for cx, cy, a in ((u1 - r, v1 - r, 0), (u0 + r, v1 - r, 90), (u0 + r, v0 + r, 180), (u1 - r, v0 + r, 270)):
        for k in range(4): t = math.radians(a + 30 * k); x = cx + r * math.cos(t); o.append((x, cy + r * math.sin(t) + (x - (u0 + u1) / 2) * sl))
    return o
def ov(cx, cy, rx, ry, n=24): return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
def comp(cx, cy, r, Y, s, m, mh, asp=.92, nt=12):                                        # own mark: gear with an eight-point compass
    P_ = []; q = lambda a, k: (cx + r * asp * k * math.cos(a), cy + r * k * math.sin(a))
    for k in range(nt): P_ += [q((k + a) * 2 * math.pi / nt, b) for a, b in ((-.3, .78), (-.2, 1), (.2, 1), (.3, .78))]
    o = [plt(RP(P_, Y), s, Y, m, .25), plt(RP([q(2 * math.pi * i / 28, .62) for i in range(28)], Y), s, Y + .12, mh, .25)]
    st = [q(math.pi * i / 8, (.58 if i % 4 == 0 else .36 if i % 4 == 2 else .11)) for i in range(16)]; o.append(plt(RP(st, Y), s, Y + .24, m, .25))
    for a in (200, 20): o.append(Lz([q(math.radians(a + 10 * k), .5) for k in range(7)], Y + .1, s, m, .22))
    return o
def chips(L, Y, s, m, seed):                                                              # paint knocked off: ragged little islands
    rn = random.Random(seed); o = []
    for cx, cy, rx, ry in L:
        n = 13; o.append(plt(RP([(cx + rx * (.55 + .5 * rn.random()) * math.cos(2 * math.pi * i / n), cy + ry * (.55 + .5 * rn.random()) * math.sin(2 * math.pi * i / n)) for i in range(n)], Y), s, Y, m, .12))
        for _ in range(4): a = rn.random() * 6.28; u, v = cx + rx * 1.35 * math.cos(a), cy + ry * 1.35 * math.sin(a); o.append(plt(RP(ov(u, v, 1.1, .8, 5), Y), s, Y, m, .12))
    return o
Y0 = 17.0; ZC, A6 = 16.3, 22.6
def fpz(Q, a, d0, d1, m, k=1.0):
    c, s = math.cos(a), math.sin(a); f = lambda x, w, d: tuple(at3(x, (A6 + d) * c - w * s, ZC + (A6 + d) * s + w * c)); n = len(Q); cx, cw = sum(q[0] for q in Q) / n, sum(q[1] for q in Q) / n
    return fix_(_mesh('fz', [f(x, w, d0) for x, w in Q] + [f(cx + (x - cx) * k, cw + (w - cw) * k, d1) for x, w in Q], [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m))

def build_shroud():
    B1, B2, D, K, S, E, O_, W = M['blu'], M['bl2'], M['dk'], M['blk'], M['stl'], M['ble'], M['olv'], M['wht']; p = []
    # front box with the big side window
    x0 = -4.6; x1 = Xn(250, 200, Y0); zt, zb = Zn(150, 100, 12), Zn(150, 341, 12); print('SHROUD z', round(zt, 1), round(zb, 1))
    c = 7.5; pr = lambda i: [(x0 - i, zt - c), (x0 - c * .9 - i * .4, zt - i), (x1, zt - i), (x1, zb + i), (x0 - c * 1.5 - i * .4, zb + i), (x0 - i, zb + c * 1.5)]
    V = []; ys = [(-Y0, 4.4), (-Y0 + 4.6, 0), (Y0 - 4.6, 0), (Y0, 4.4)]; n = 6
    for y, i in ys: V += [tuple(at3(a, y, b)) for a, b in pr(i)]
    bx = fix_(_mesh('sb', V, [tuple(range(n))[::-1], tuple(range(3 * n, 4 * n))] + [(k * n + i, k * n + (i + 1) % n, k * n + n + (i + 1) % n, k * n + n + i) for k in range(3) for i in range(n)], B1))
    win = rsq(122, 143, 236, 317, 10, -.03); cut(bx, yprism(mx(win, Y0), Y0 - 3.4, 60, K)); cut(bx, yprism(mx(win, Y0), -60, -Y0 + 3.4, K))
    thru = [(157, 207), (167, 203), (200, 296), (190, 302), (149, 303), (146, 278), (161, 269), (159, 232)]; cut(bx, yprism(mx(thru, 13), -60, 60, K)); p.append(bevel(bx, .7, 2)); cut(bx, xprism([(8, zb + 5), (8, zt - 8), (-8, zt - 8), (-8, zb + 5)], -8.5, x1 - 1, K))
    for s in (1, -1):
        p.append(plt(RP([q for q in win], Y0 - 3.4), s, Y0 - 3.4, D, .2)); cut(p[-1], yprism(mx(thru, 13), -60, 60, K))
        w2 = rsq(120, 141, 238, 319, 11, -.03); p.append(Lz(w2 + [w2[0]], Y0 - .2, s, E, .55))
        # shaped steel inside the window: roof wedge, pillar, shelf
        p.append(cq([(128, 194), (155, 158), (164, 166), (168, 203), (150, 206), (133, 209)], Y0 - 1.6, 1.8, .7, S, r=1, y=s * (Y0 - 3.2))); p.append(cq([(133, 209), (157, 208), (159, 268), (147, 276), (134, 271)], Y0 - 1.2, 2.2, 1.0, S, r=1, y=s * (Y0 - 3.2))); p.append(cq([(134, 271), (146, 277), (149, 303), (196, 299), (204, 305), (150, 311), (136, 303)], Y0 - 2.0, 1.4, .5, S, r=1, y=s * (Y0 - 3.2)))
        p += [Lz([(156, 159), (128, 195), (131, 300), (140, 311), (204, 305)], Y0 - 2.6, s, S, .4)]
    # long top rail: vertical sides, sloped shoulders, flat crown; drops for the sight at the rear
    hwT = 8.0; zc, zr, zl = Zn(560, 74, hwT), Zn(590, 109, Y0), Zn(660, 133, Y0); zd = Zn(1062, 80, 7); X_ = lambda u, v=100: Xn(u, v, Y0); print('RAIL z', [round(q, 1) for q in (zc, zr, zl, zd)])
    sc = lambda t: [(hwT, t), (Y0, zr), (Y0, zl), (-Y0, zl), (-Y0, zr), (-hwT, t)]; xF = Xn(150, 98, 8)
    rl = rloft([(xF, sc(zc)), (Xn(1003, 60, 8), sc(zc)), (Xn(1045, 72, 8), sc(zd)), (Xn(1129, 90, Y0), sc(zd))], B1)
    cut(rl, yprism(mx([(120, 60), (170, 60), (152, 98), (166, 104), (182, 134), (182, 150), (120, 150)], Y0), -60, 60, B1)); cut(rl, yprism(mx([(660, 160), (660, 133), (1046, 112.6), (1062, 129.4), (1122, 126), (1132, 116), (1160, 116), (1160, 160)], Y0), -60, 60, B1), op='DIFFERENCE')
    rl = bevel(rl, .8, 2); T = tree(rl)
    for s in (1, -1):
        cut(rl, skp(T, [(219, 90), (559, 77), (567.6, 99), (226, 115.6)], -1.6, 3, s, B2)); cut(rl, skp(T, [(596, 81), (970, 66.6), (976, 82), (601, 99.6)], -1.1, 3, s, B2))
        cut(rl, skp(T, rsq(638, 80, 770, 95, 6.5, -.035), -5, 3, s, K)); cut(rl, skp(T, rsq(816, 71.4, 936, 87, 6.5, -.035), -5, 3, s, K))
        p += [skp(T, rsq(640, 81, 768, 94, 5.5, -.035), -4.2, -3.6, s, K), skp(T, rsq(818, 72.4, 934, 86, 5.5, -.035), -4.2, -3.6, s, K)]
        p += [lnC(T, [(200, 124), (420, 115), (660, 105.6), (1046, 88)], s, E, .4), lnC(T, [(180, 89), (560, 74.6), (1000, 58)], s, E, .25)]
        for u, v in ((257, 113), (535, 101)): p.append(skp(T, ov(u, v, 6, 2.6, 12), -1, .7, s, S, .8))
        # fastener pair, nose cheek, long steel insert under the rail
        for u, v in ((1085, 111), (1102.6, 110)): q = R_(u, v, Y0); p += [yc(q[0], q[1], 1.7, s, Y0 - 1, Y0 + .2, K, 20), yc(q[0], q[1], 1.3, s, Y0 - 1, Y0 + .5, S, 20), yc(q[0], q[1], .5, s, Y0, Y0 + .6, K, 8)]
        p.append(cq([(178, 134), (200, 124), (232, 122.6), (240, 166), (250, 270), (238, 270), (204, 192)], Y0, 2.6, .8, B1, r=1, y=s * (Y0 - 2.6))); p.append(cq([(660, 130), (1040, 110), (1060, 128), (985, 135), (860, 142), (662, 158)], Y0 - 2.4, 2, .5, S, r=.6, y=s * (Y0 - 4.4))); p.append(Lz([(850, 126), (861, 142)], Y0 - 2.4, s, K, .6)); p.append(Lz([(662, 152.6), (838, 144)], Y0 - 1.6, s, K, .7))
    p.append(rl); p.append(xprism([(12, zl - 9), (12, zl + 2), (-12, zl + 2), (-12, zl - 9)], xF - 10, Xn(850, 140, 12), D)); return J('Shroud', p)

def build_armor():                                                                       # bolted three-plane side slab
    B1, B2, D, K, S, E = M['blu'], M['bl2'], M['dk'], M['blk'], M['stl'], M['ble']; p = []; Y = 24.0; Yt, Yb = 19.6, 20.6; x0, x1 = Xn(243, 173, Y), Xn(659, 150, Y); z1, z2, z3, z4 = Zn(231, 126, Yt), Zn(244, 173, Y), Zn(252, 266, Y), Zn(250, 314, Yb); print('ARMOR', [round(q, 1) for q in (x0, x1, z1, z2, z3, z4)])
    a = xprism([(Yt, z1), (Y, z2 - .3), (Y + .9, z2 - 1.4), (Y + .9, z3 + 1.0), (Y, z3 + .2), (Yb, z4), (Yb - 3.4, z4), (15, z2), (Yt - 3.4, z1)], x0, x1, B1); T0 = tree(a)
    C = [rsq(259, 147, 279, 166, 4, -.05), rsq(271, 272, 290, 290, 4, -.05), rsq(622, 128, 640, 145, 4, -.05), rsq(631, 243, 648, 260, 4, -.05), [(252, 125), (267, 124), (265, 130), (262, 134), (257, 134), (254, 130)], [(622, 106), (636, 105), (635, 115), (629, 115)]]
    C2 = [rsq(296, 187, 315, 193, 2, -.05), rsq(300, 239.6, 319, 245.4, 2, -.05), rsq(605, 168, 622, 174, 2, -.05), rsq(608, 216, 625, 222, 2, -.05)] + [[(cx, cy - 9), (cx + 2.4, cy - 3), (cx + 8, cy), (cx + 2.4, cy + 3), (cx, cy + 9), (cx - 2.4, cy + 3), (cx - 8, cy), (cx - 2.4, cy - 3)] for cx, cy in ((444, 207.6), (492, 204))]
    G = [[(328, 122.6), (331, 122.4), (339, 165), (335, 166)], [(566.6, 111.6), (569.6, 111.4), (579, 152), (575, 152)], [(345, 262), (349, 262), (347.6, 300), (343.6, 306)], [(582, 243), (586, 243), (585, 270), (581, 283)]]
    SI = [[(244, 187), (256, 188), (261, 252), (252, 256), (246, 256)], [(656, 163), (668, 162), (671, 222), (660, 223)]]
    for P_ in C: cut(a, skp(T0, P_, -3.0, 3, 1, D)); p.append(skp(T0, P_, -2.6, -2.2, 1, M['gun']))
    for P_ in C2: cut(a, skp(T0, P_, -2.0, 3, 1, K)); p.append(skp(T0, P_, -1.6, -1.2, 1, K))
    for P_ in G: cut(a, skp(T0, P_, -1.6, 3, 1, K)); p.append(skp(T0, P_, -1.3, -1.0, 1, K))
    for P_ in SI: cut(a, yprism(mx(P_, Y), Y - 1.6, 60, B2))
    bevel(a, .5, 2); p.append(a); T = tree(a); p += [lnC(T, [(262, 172.4), (650, 149.6)], 1, E, .28), lnC(T, [(264, 266), (650, 235)], 1, K, .25)]
    p.append(xprism([(17.4, z1 - 2), (17.4, z4 + 2), (13, z4 + 2), (13, z1 - 2)], x0 - 3, x1 + 3, D))
    q = R_(231, 168, 18.2); p += [yc(q[0], q[1], 3.2, 1, 15, 18.4, K, 28), yc(q[0], q[1], 2.0, 1, 15, 18.9, D, 24), yc(q[0], q[1], 1.0, 1, 16, 19.1, K, 6)]
    return twin(J('Armor', p))

def build_body():
    O_, O2, E, K, D, S, S2, W, Cu, B1, BE = M['olv'], M['ol2'], M['ole'], M['blk'], M['dk'], M['stl'], M['sil'], M['wht'], M['cop'], M['blu'], M['ble']; p = []; Y = 19.0
    bd = cq([(205, 150), (235, 140), (662, 157), (826, 147), (836, 150), (841, 160), (838, 168), (812, 226), (811, 285), (806, 294), (774, 300), (764, 310), (740, 419), (690, 425), (640, 434), (375, 463), (291, 476), (284, 472), (238, 290)], Y, Y, 2.6, O_, r=2.5)
    rc = [(397, 285), (396, 318), (402, 338), (417, 354), (440, 362), (508, 353), (645, 341), (724, 329), (742, 318), (768, 288), (802, 287), (806, 282), (805, 246), (799, 238.6), (750, 246), (728, 258), (698, 286), (645, 290.6), (508, 304.6), (470, 311), (458, 309), (451, 298), (450, 285)]; rc = sm(rc, 1, 4, 3)
    st = rsq(697, 183.6, 806, 213.4, 14.4, -.052)
    for s in (1, -1): sidecut(bd, RP(rc, Y), Y - 6.4, s); sidecut(bd, RP(st, Y), Y - 1.8, s); sidecut(bd, RP(rsq(705, 193, 771, 205.6, 3, -.052), Y), Y - 9, s)
    # stack of front mass removed for barrel + window depth
    cut(bd, yprism(mx([(150, 60), (238, 60), (262, 300), (150, 300)], 0), -13.5, 13.5, K)); cut(bd, xprism([(12.4, -12.4), (12.4, 12.4), (-12.4, 12.4), (-12.4, -12.4)], 5, Xn(300, 400, 12), K)); p.append(bd)
    for s in (1, -1):
        p += [plt(RP(rc, Y - 6.4), s, Y - 6.4, K, .2), plt(RP(st, Y - 1.8), s, Y - 1.8, M['gun'], .2), plt(RP(rsq(705, 193, 771, 205.6, 3, -.052), Y - 1.6), s, Y - 1.6, K, .25), Lz(st + [st[0]], Y - .1, s, M['edg'], .45), Lz([(662, 233), (808, 226)], Y, s, E, .22)]
        i0 = [q[:2] for q in rc]; p.append(Lz(i0 + [i0[0]], Y - .2, s, M['edg'], .75)); p.append(Lz(i0 + [i0[0]], Y - 1.6, s, D, .7))
        P1 = [(431, 285), (432, 297), (437, 311), (450, 321.6), (470, 322), (510, 317), (575, 311.6), (645, 305), (690, 301), (712, 290), (735, 267), (752, 256), (772, 254.6), (788, 253.6)]; P2 = [(407.6, 285), (408, 300), (410, 318), (420, 336), (438, 343.6), (470, 340.6), (510, 335.4), (575, 330), (645, 325.4), (700, 320), (722, 310), (745, 287), (758, 277), (775, 274.4), (788, 273.4)]
        for P_, u in ((P1, 254), (P2, 274)):
            o = sweep([(a, b, Y - 2.2) for a, b in P_], 1.52, Cu, 16, 5)[0]; (s == -1) and flipy(o); p.append(o); m_ = lambda v: mir(v, s); p.append(lathe3(m_(at_px(775, u + .5, Y - 2.2)), m_(at_px(788, u - .4, Y - 2.2)), [(0, 1.5), (.02, 2.0), (1, 2.0)], Cu, 20))
        p.append(cq([(788, 240), (799, 239), (803, 244), (803, 284), (799, 288), (788, 289)], Y - .4, 3, 1.0, S2, r=1, y=s * (Y - 3.4)))
        # clear sleeve over the pipes: frame, end bands, bright edges
        for u in (510, 638): p.append(cq([(u - 2.4, 303 - (u - 510) * .1), (u + 3, 302.6 - (u - 510) * .1), (u + 3, 350.6 - (u - 510) * .11), (u - 2.4, 351 - (u - 510) * .11)], Y + .4, 2.6, .6, M['clr'], r=.6, y=s * (Y - 2.2)))
        for dv in (0, 47.6): p.append(cq([(508, 302 + dv), (641, 289 + dv * .97), (641, 293 + dv * .97), (508, 306 + dv)], Y + .4, 2.6, .6, M['clr'], r=.6, y=s * (Y - 2.2)))
        p.append(cq([(724, 279), (731, 276), (733, 285), (726, 288)], Y - 3.2, 1.2, .3, D, r=.6, y=s * (Y - 4.6))); p.append(cq([(700, 300), (735, 268), (752, 266), (720, 300), (700, 310), (650, 313)], Y - 4.2, 1.2, .4, M['gun'], r=1, y=s * (Y - 5.4)))
        # steel seam strap
        for P_ in ([(662, 262), (670, 290)], [(681, 337), (690, 372), (697, 400), (697, 424)]): p.append(Lz(P_, Y - .3, s, K, 1.5)); p.append(Lz([(a + 2.4, b) for a, b in P_], Y - .1, s, M['edg'], .3))
        p += [tx('SR-V114389', (284, 338), (387, 330), Y, s, W, 22), tx('SR-V114389', (702, 178), (788, 172), Y, s, W, 15)] + comp(333, 375, 31, Y, s, W, O2) + chips([(293, 440, 5, 12), (300, 462, 8, 9), (311, 456, 9, 4), (681, 241, 8, 6), (688, 246, 5, 4), (760, 213, 22, 4.4), (742, 184, 24, 1.8), (684, 405, 8, 6), (704, 402, 3, 6), (826, 156, 5, 4), (755, 180, 14, 2)], Y, s, M['chp'], 5 + s)
        p += [Lz([(344, 414), (360, 396), (382, 390)], Y, s, D, .35), Lz([(334, 402), (346, 416)], Y, s, D, .25), Lz([(692, 262), (697, 269)], Y, s, D, .4), Lz([(290, 456), (375, 444)], Y - .4, s, E, .2)]; q = R_(388, 411, Y); p.append(yc(q[0], q[1], 4.2, s, Y - 4, Y + .15, K, 28))
        # blue yoke running down the rear of the body, light steel cap
        p.append(cq([(812, 232), (836, 234), (837, 292), (834, 303), (826, 311), (790, 317), (782, 323), (766, 398), (764, 416), (758, 425), (736, 427), (742, 416), (764, 312), (771, 301), (806, 295), (811, 288)], Y + 1.8, 4, 1.6, B1, r=2.5, y=s * (Y - 2.2))); p.append(cq([(842, 145), (870, 143), (876, 170), (877, 198), (845, 201), (838, 233), (814, 233), (814, 228), (838, 172), (844, 160)], Y + 2.4, 4.6, 1.8, S2, r=2, y=s * (Y - 2.2)))
        p += [Lz([(841, 160), (838, 168), (812, 226), (811, 286), (806, 295), (773, 300), (763, 310), (738, 424)], Y - .2, s, K, .8), Lz([(765, 312), (740, 420)], Y + .9, s, BE, .3)]
        p.append(cq([(846, 201), (876, 199), (874, 214), (862, 218), (843, 217)], Y, 4, 1.6, S, r=2, y=s * (Y - 4)))
    p.append(cq([(740, 200), (842, 190), (842, 300), (780, 316), (762, 420), (740, 424)], 15, 15, .6, D, r=1)); return J('Body', [q for q in p if q])

def build_barrel():
    S, S2, D, K, E = M['stl'], M['sil'], M['dk'], M['blk'], M['edg']; p = []; X_ = lambda u, r=11.5: Xn(u, 405, r)
    x1, x2, x3, x4 = X_(120), X_(138), X_(212), X_(226); p.append(lx(0, 0, [(-3, 6.6), (-.6, 7.4), (0, 8), (0, 9.2), (-1.2, 9.9), (-2.6, 9.9), (-4.6, 12.3), (x1 + .6, 12.3), (x1, 11.8), (x1, 9), (-3, 6.8)], S2, 72)); p.append(lx(0, 0, [(-2.4, 6.9), (-60, 6.9), (-60, 0)], K, 48)); p.append(lx(0, 0, [(x1, 8), (x1, 11.4), (x1 - .8, 11.4), (x1 - .9, 11.9), (x2, 11.9), (x2 - .6, 11.4), (x2 - .6, 8)], S, 64)); p.append(lx(0, 0, [(x2, 7), (x2, 9.8), (x3, 9.8), (x3, 7)], D, 56))
    p.append(lx(0, 0, [(x3 + .8, 7), (x3 + .8, 11.4), (x3, 11.9), (x4, 11.9), (x4, 10.6), (x4 - 26, 10.6), (x4 - 26, 7)], S, 64)); n = 10
    for k in range(n):
        a = math.radians(-10 + 36 * k); w = math.radians(4.4); pr = [(r * math.cos(a + t), r * math.sin(a + t)) for r, t in ((9, -w), (11.5, -w), (11.8, -w * .6), (11.8, w * .6), (11.5, w), (9, w))]; p.append(fix_(xprism(pr, x2 + .5, x3 - .5, S)))
        b = a + math.radians(18); p.append(fix_(xprism([(r * math.cos(b + t), r * math.sin(b + t)) for r, t in ((9.4, -.2), (10.3, -.2), (10.5, 0), (10.3, .2), (9.4, .2))], x2 - 1.2, x3 + 1.2, M['gun'])))
    return J('Barrel', p)

def build_fold():                                                                        # tan folding bracket + struts, blue foregrip with moulded checkering
    T_, T2, TE, K, D, S, B1, BE, G = M['tan'], M['tn2'], M['tne'], M['blk'], M['dk'], M['stl'], M['blu'], M['ble'], M['chk']; p = []; Y = 13.0
    br = cq(sm([(231, 378), (236, 384), (270, 474), (296, 479), (350, 472), (361, 473), (362, 488), (320, 495), (268, 502), (225, 553), (152, 564), (140, 560), (128, 547), (120, 528), (120, 512), (126, 497), (146, 474), (180, 436)], 10, 15, 4), Y, Y, 2.2, T_, r=2); cut(br, yprism(mx([(60, 466), (118, 466), (150, 497), (176, 490), (262, 478), (262, 300), (60, 300)], 0), -8.6, 8.6, D)); bevel(br, .5, 1); p.append(br); T = tree(br)
    for s in (1, -1):
        p.append(cq([(156, 142), (184, 139.6), (206, 191), (239, 285), (268, 365), (291, 440), (295, 474), (291, 477), (266, 475), (252, 440), (226, 372), (205, 303), (170, 200), (159, 162)], Y0 + 1.4, 2.6, 1.3, T_, r=2, y=s * (Y0 - 1.2))); p.append(Lz([(166, 146), (178, 200), (216, 302), (238, 372), (262, 440), (274, 472)], Y0 + 1.3, s, T2, .35)); p += [Lz([(212 + 5.2 * k, 300 + 15 * k), (214.6 + 5.2 * k, 307 + 15 * k)], Y0 + 1.42, s, D, .3) for k in range(10)]
        q = R_(157, 528, Y); p += [yc(q[0], q[1], 3.2, s, Y - 1, Y + .2, K, 32), yc(q[0], q[1], 2.75, s, Y - 1, Y + 1.0, S, 32), yc(q[0], q[1], 1.9, s, Y, Y + 1.5, S, 28), yc(q[0], q[1], .8, s, Y, Y + 1.6, K, 6)]; q = R_(194, 517, Y); p += [yc(q[0], q[1], 1.5, s, Y - 1, Y + .12, T2, 24)]
        p += [Lz([(230, 380), (180, 437), (146, 475), (127, 497), (121, 513)], Y - .6, s, TE, .55), Lz([(268, 501), (225, 552), (153, 563)], Y - .4, s, TE, .25)] + chips([(196, 436, 7, 5), (212, 443, 4, 3), (152, 486, 4, 3), (222, 398, 3, 3)], Y, s, D, 11 + s)
    Yg = 6.9; fg = cq([(228, 552), (256, 506), (270, 498), (366, 486), (354, 512), (334, 548), (307, 585), (310, 640), (313, 704), (309, 728), (294, 741), (274, 743.6), (261, 736), (255, 716), (246, 596), (241, 566)], Yg, Yg, 1.5, B1, r=2.5); sl = [(258, 562), (261, 553), (270, 548), (281, 550), (287, 560), (290, 640), (293, 712), (289, 724), (278, 728.6), (268, 723), (264.6, 712), (261, 640)]; cut(fg, yprism(mx(sl, Yg), -30, 30, D)); bevel(fg, .5, 2); p.append(fg)
    xf = Xn(249, 640, Yg); 
    for s in (1, -1):
        p.append(Lz(sl + [sl[0]], Yg - .2, s, BE, .4))
        for P_ in ([(291, 588), (307, 585.6), (312.6, 702), (299, 705)], [(246.4, 597), (254, 596), (260, 711), (255, 713)]): p.append(plt(RP(P_, Yg), s, Yg, G, .25)); p.append(dots(P_, Yg + .15, s, G, 7.4, 1.75, .85))
        q = R_(304.6, 527, Yg); p += [yc(q[0], q[1], 3.3, s, Yg - 2, Yg + .15, K, 32), yc(q[0], q[1], 2.3, s, Yg - 2, Yg + .35, D, 28), yc(q[0], q[1], 1.1, s, Yg - 1, Yg + .5, K, 6)]
    zt, zb = Zn(246, 598, Yg), Zn(255, 712, Yg)
    for j in range(int((zt - zb) / 1.35)):
        z = zt - .7 - 1.35 * j; u, v = CAM.proj(xf, Yg, z)
        for i in range(8): y = -4.9 + 1.4 * i + (.35 if j % 2 else -.35); f = (z - zb) / (zt - zb); xx = Xn(246.4 + 8.6 * (1 - f), v, Yg); p.append(pip_(at3(xx, y, z), .72, G))
    return J('Fold', [q for q in p if q])

def build_cage():
    K, S, S2, G, E = M['blk'], M['stl'], M['sil'], M['olk'], M['oke']; Y = 25.6; z1 = -20.0; p = []; yb = lambda z: Y - (0 if z > z1 else min(13, (z1 - z) ** 1.6 * .19))
    def bx_(u, v):
        y = Y
        for _ in range(40): q = CAM.at_y(u, v, y); y = .6 * y + .4 * yb(q[1])
        return q[0], q[1]
    out = [(332, 564), (326, 563), (334, 545), (343, 522), (362, 500), (376, 480), (381, 462), (380, 440), (386, 420), (398, 405), (412, 396), (470, 377), (520, 356), (560, 341), (580, 334), (600, 331.6), (622, 336), (640, 350), (648, 370), (651, 410), (650, 460), (646, 485), (636, 505), (622, 519), (560, 529)]; Q = [bx_(*q) for q in sm(out, 1, 22, 3)]
    slots = []
    for a, b, w in (((401, 512), (388, 552), 9), ((433, 508), (420, 547), 9), ((464, 503), (452, 542), 9), ((499, 448), (482, 537), 8.6), ((529, 444), (512, 532), 8.6), ((559, 439), (541, 527), 8.6), ((585, 485), (571, 523), 8.6), ((614, 481), (600, 518), 8.4)):
        long_ = b[1] - a[1] > 60; c = [a, ((a[0] * 1.0 + 2 if long_ else (a[0] + b[0]) / 2 + 1.5), (a[1] + b[1]) / 2), b] if not long_ else [a, (a[0] + 1.0, a[1] + 30), (a[0] - 3, a[1] + 55), b]; c = cmc(c, 4); L_ = [(u - w, v + (5 if i == 0 else 0)) for i, (u, v) in enumerate(c)]; R_s = [(u + w, v + (5 if i == 0 else 0)) for i, (u, v) in enumerate(c)]; slots.append([bx_(*q) for q in L_ + R_s[::-1] + [(a[0] + w * .6, a[1] - 3), (a[0], a[1] - 5), (a[0] - w * .6, a[1] - 3)]])
    key = lambda cx, top, mid, low, r: [[bx_(*q) for q in ov(cx, top, r, r, 16)], [bx_(*q) for q in [(cx - r * .72, top), (cx + r * .72, top), (cx + r * .72, low), (cx - r * .72, low)]], [bx_(*q) for q in ov(cx, low, r + .6, r + .6, 18)]]
    H = key(458.6, 440, 0, 475, 11.6) + key(591.6, 369, 0, 453, 11)
    V = yprism(Q, 0, 2.4, G)
    for h in slots + H: cut(V, yprism(h, -5, 8, K))
    b_ = bmesh.new(); b_.from_mesh(V.data); o0, ez = at3(0, 0, 0), at3(0, 0, 1) - at3(0, 0, 0); zz = min(q[1] for q in Q)
    for k in range(9): z = z1 - (z1 - zz) * k / 9; bmesh.ops.bisect_plane(b_, geom=b_.verts[:] + b_.edges[:] + b_.faces[:], plane_co=at3(0, 0, z), plane_no=(0, 0, 1))
    for v in b_.verts: z = (v.co - o0).dot(ez) / ez.dot(ez); v.co.y = yb(z) - 2.4 + v.co.y
    b_.to_mesh(V.data); b_.free(); fix_(V)
    for s in (1, -1):
        if s == 1: p.append(twin(V))
        for u, v in ((461, 417), (594.6, 401)): q = R_(u, v, Y); p += [yc(q[0], q[1], 3.0, s, 12, Y + .2, S, 28), yc(q[0], q[1], 5.3, s, Y - .3, Y + .5, K, 40), yc(q[0], q[1], 5.0, s, Y - .3, Y + 1.7, S2, 40), yc(q[0], q[1], 4.3, s, Y, Y + 2.2, S2, 40), yc(q[0], q[1], 2.55, s, Y, Y + 2.32, K, 32), yc(q[0], q[1], 2.2, s, Y, Y + 2.0 + .45, M['gun'], 28)]
        q = [bx_(*a) for a in sm(out, 1, 22, 3)]
    # carrier block under the body that the plates hang on
    p.append(cq([(372, 455), (640, 425), (640, 470), (600, 478), (470, 500), (372, 512)], 11, 11, 2, M['dk'], r=2)); p.append(cq([(470, 440), (640, 424), (640, 440), (470, 460)], 15, 15, 1, M['gun'], r=1)); return J('Cage', p)

def build_cylinder():
    O_, O2, E, K, D, S, S2, W = M['olv'], M['ol2'], M['ole'], M['blk'], M['dk'], M['stl'], M['sil'], M['wht']; p = []; FQ = lambda P_: [(q[0], q[1] - ZC) for q in mx(P_, A6)]
    xf, xg, xh, xr = Xn(903, 250, A6), Xn(1042, 200, A6 + 1), Xn(1063, 250, A6), Xn(1127, 240, A6); Rc = 24.9; th = math.acos(A6 / Rc)
    # barred front: six raised two-facet bars over flat flutes
    def sec(k=1.0, fl=20.6):
        o = []
        for i in range(6):
            a = math.radians(30 + 60 * i)
            for r, t in ((fl, -17.5), (23.4, -16), (24.5, -7), (24.5, 7), (23.4, 16), (fl, 17.5)): o.append((r * k * math.cos(a + math.radians(t)), ZC + r * k * math.sin(a + math.radians(t))))
        return o
    x17 = Xn(1017, 250, A6); fr = rloft([(xf + .1, sec(.95)), (xf - 1.6, sec()), (xg + 6, sec()), (xg, sec(.93, 20.0))], O_); 
    for i in range(6):                                                                    # chamfered bar tails, steel pockets behind them
        a = math.radians(60 * i); q = FQ([(1016, 226), (1040, 241), (1062, 230), (1062, 275), (1038, 260), (1016, 282)]); cut(fr, fpz([(x17, -9), (x17, 9), (xg - 4, 14), (xg - 4, -14)], a, -8, 6, K))
    p.append(fr); p.append(xprism([(17.8 * math.cos(math.radians(30 * k)), ZC + 17.8 * math.sin(math.radians(30 * k))) for k in range(12)], xf - 4, xr + 4, S))
    hx = lambda A_, R_c: [(R_c * math.cos(math.radians(60 * i) + t), ZC + R_c * math.sin(math.radians(60 * i) + t)) for i in range(6) for t in (-math.acos(A_ / R_c), math.acos(A_ / R_c))]
    p.append(bevel(rloft([(xh + .1, hx(A6 - .8, Rc - .8)), (xh - .8, hx(A6, Rc)), (xr + 1, hx(A6, Rc)), (xr, hx(A6 - .8, Rc - .8))], O_), .3, 1)); p.append(rloft([(xh + 2, hx(A6 - .9, Rc - .9)), (xh, hx(A6 - .9, Rc - .9))], K))
    fk = [(987, 244.6), (1038, 240.6), (1058, 217), (1060, 197), (1046, 176), (1063, 176), (1063, 312), (1046, 322), (1056, 296), (1055.6, 283), (1037, 260.6), (987, 265)]; Qf = FQ(fk); w0 = max(abs(q[1]) for q in Qf)
    hw_ = 1.0; sy = [(Xn(987, 254, A6), 2.5), (Xn(1037, 250, A6), 2.5), (Xn(1057, 215, A6), 8.4), (Xn(1059, 200, A6), 11.6)]; xz = Xn(1062, 250, A6)
    Pk = [(x, w) for x, w in sy] + [(sy[-1][0] + 2.2, 13.2), (xz, 13.2)]; Pk = Pk + [(x, -w) for x, w in Pk[::-1]]
    rn = random.Random(4)
    for i in range(6):
        a = math.radians(60 * i); f_ = fpz(Pk, a, -4.2, .15, O_, .985); p.append(bevel(f_, .35, 1)); b = a + math.radians(30)
        # rectangular relief windows on the ridge corners, front and rear
        for u0, u1 in ((Xn(933, 200, 24), Xn(946, 200, 24)), (Xn(1088, 185, 24), Xn(1100, 185, 24))):
            for o_ in (p[0], p[2]): pass
            V = [tuple(at3(x, r * math.cos(b + t), ZC + r * math.sin(b + t))) for x in (u0, u1) for r, t in ((23.4, -.15), (24.95, -.15), (25.0, 0), (24.95, .15), (23.4, .15))]; p.append(fix_(_mesh('rw', V, [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9)] + [(k, (k + 1) % 5, 5 + (k + 1) % 5, 5 + k) for k in range(5)], M['gun'])))
            p.append(strk([at3(u0, 25.0 * math.cos(b - .15), ZC + 25.0 * math.sin(b - .15)), at3(u0, 25.05 * math.cos(b), ZC + 25.05 * math.sin(b)), at3(u0, 25.0 * math.cos(b + .15), ZC + 25.0 * math.sin(b + .15))], .32, M['edg']))
        # chambers in the face
        c = Vector((0, 0, 0)); cy, cz = 16.3 * math.cos(math.radians(30 + 60 * i)) * .98, ZC + 16.3 * math.sin(math.radians(30 + 60 * i)) * .98; p.append(lx(cy, cz, [(xf + 1.0, 5.4), (xf + 1.0, 6.6), (xf - 1, 6.6), (xf - 1, 5.4)], S, 30)); p.append(lx(cy, cz, [(xf + .7, 5.5), (xf + .7, 0)], K, 26))
        for da in (-.22, .22): p.append(strk([at3(xf + 5, 13 * math.cos(b), ZC + 13 * math.sin(b)), at3(xf + .6, 23 * math.cos(b + da * 1.7), ZC + 23 * math.sin(b + da * 1.7))], 1.0, O2))
        p.append(strk([at3(xf - .6, 23.6 * math.cos(b), ZC + 23.6 * math.sin(b)), at3(xg + 2, 24.6 * math.cos(b - .11), ZC + 24.6 * math.sin(b - .11))], .22, E))
    for s in (1, -1): p += comp(1093, 246, 24, A6, s, W, O2, .82) + chips([(915, 213, 6, 7), (927, 208, 4, 5)], A6 - .9, s, M['chp'], 21) + chips([(1070, 295, 5, 2), (1118, 292, 5, 3), (1110, 278, 3, 5)], A6, s, M['chp'], 22)
    p.append(lx(0, ZC, [(xf + 9, 0), (xf + 9, 3.6), (xf, 4.4), (xf, 9)], S2, 30)); p.append(lx(0, ZC, [(xr - .1, 17), (xr - .1, 21), (xr - 1.6, 20.4), (xr - 1.6, 0)], D, 48)); print('CYL', round(xf, 1), round(xr, 1)); return J('Cylinder', [q for q in p if q])

def build_frame():
    O_, O2, E, K, D, S, S2, W, B1, B2 = M['olv'], M['ol2'], M['ole'], M['blk'], M['dk'], M['stl'], M['sil'], M['wht'], M['blu'], M['bl2']; p = []; Y = 11.0
    fr = cq(sm([(783, 384), (800, 384), (802, 409), (868, 402), (872, 378), (878, 372), (1076, 346), (1088, 340), (1092, 332), (1093, 318), (1140, 270), (1150, 200), (1158, 205), (1176, 196), (1196, 182), (1232, 214), (1240, 228), (1226, 236), (1221, 272), (1200, 320), (1168, 364), (1131, 392), (1126, 412), (1116, 452), (1103, 474), (1090, 498), (1062, 523), (1018, 537), (985, 535), (950, 525), (924, 509), (910, 510), (904, 497), (899, 440), (896, 424), (884, 414), (868, 411), (800, 421), (791, 414)], 25, 30, 3), Y, Y, 2.0, O_, r=2)
    ho = sm([(913, 428), (930, 409), (960, 396), (1062, 381.6), (1080, 388), (1093, 405), (1099.6, 430), (1097, 462), (1084, 494), (1060, 513), (1030, 524), (998, 526), (960, 516), (932, 497), (916, 466), (912, 445)], 0, 15, 4); cut(fr, yprism(mx(ho, Y), -60, 60, O2)); bevel(fr, .7, 2); p.append(fr)
    p.append(cq([(874, 409), (886, 414), (897, 424), (901, 498), (908, 510), (884, 502), (878, 485)], Y - 2, Y - 2, 1.6, O_, r=2))
    for s in (1, -1):
        gl = [q[:2] for q in ho]; p.append(Lz(gl[4:-4], Y - .8, s, M['edg'], .4)); p += [Lz([(884, 414), (896, 424), (899, 440), (902, 497), (910, 510)], Y - .4, s, M['edg'], .4), Lz([(924, 509), (950, 526), (986, 536), (1016, 538), (1062, 524)], Y - .6, s, E, .35), Lz([(882, 376), (1078, 349), (1091, 340), (1094, 326)], Y - .5, s, M['edg'], .45), Lz([(802, 410), (868, 403)], Y - .2, s, M['edg'], .3)]
        p += [tx('SR-V114389', (918, 391), (974, 385.6), Y, s, W, 12), plt(RP([(895, 386), (914, 383.4), (914, 410), (895, 391)], Y), s, Y, W, .2), Lz([(1198, 228), (1196, 260), (1184, 292), (1160, 326), (1136, 345), (1094, 356)], Y, s, D, .35), Lz([(1200, 230), (1226, 227), (1238, 224)], Y, s, D, .3)]
        # quartered roundel, pin, release button
        p += [plt(RP(ov(1178.6, 232.6, 14.6, 18.6, 28), Y), s, Y, W, .22), Lz([(1163, 235), (1194, 231)], Y + .24, s, O2, .45), Lz([(1179.6, 213), (1177.6, 252)], Y + .24, s, O2, .45)]; q = R_(1201.6, 274.6, Y); p += [yc(q[0], q[1], 1.5, s, Y - 1, Y + .15, K, 20), yc(q[0], q[1], 1.2, s, Y - 1, Y + .35, O2, 20)]
        p.append(plt(RP(rsq(1117, 300, 1150, 325, 7), Y), s, Y, K, .3)); p.append(cq(rsq(1130, 302, 1154, 320, 6), Y + 2.6, 1.6, .6, S, r=1, y=s * (Y + 1))); p += [Lz([(1135, 307 + 4 * k), (1149, 306 + 4 * k)], Y + 2.6, s, K, .35) for k in range(3)]
        p += chips([(1060, 375, 9, 2.4), (1032, 382, 6, 1.6), (1122, 383, 2.4, 6), (1178, 333, 7, 6), (1190, 318, 4, 7), (1192, 190, 6, 3), (905, 416, 5, 2.4), (1101, 440, 1.6, 10), (900, 465, 1.6, 9), (1165, 348, 5, 3)], Y - .05, s, M['chp'], 31 + s)
        # blue recoil shield hugging the cylinder
        p.append(cq([(1112, 151), (1122, 153), (1134, 172), (1138, 200), (1138, 226), (1149, 252), (1158, 257), (1173, 256), (1174, 270), (1168, 288), (1160, 294), (1127, 299), (1131, 240), (1130, 200), (1123, 172)], 20.0, 6, 2.2, B1, r=3, y=s * 14)); p.append(cq([(1140, 214), (1168, 250), (1148, 252), (1140, 236)], 17.4, 3, .8, B2, r=1, y=s * 13))
        # crane: stacked blocks, ring ribs, rod
        p.append(cq([(836, 250), (872, 246), (878, 262), (874, 288), (858, 296), (836, 297)], 15, 5, 2.4, S, r=3, y=s * 9)); p.append(cq([(837, 261), (857, 259), (857, 294), (837, 296)], 17.4, 3, .8, S, r=1, y=s * 13)); p += [Lz([(838, 262), (856, 260)], 17.2, s, M['edg'], .3), yc(*R_(846, 288, 17.4), .6, s, 16, 17.5, K, 10)]
        p.append(cq([(818, 312), (858, 307), (861, 330), (858, 362), (850, 372), (815, 378), (819, 350)], 17.6, 6, 2.2, S2, r=2, y=s * 11)); p.append(cq([(784, 318), (796, 317), (797, 350), (790, 371), (773, 374), (780, 350)], 15.4, 5, 1.6, S, r=2, y=s * 10)); p.append(cq([(801, 316), (813, 315), (814, 350), (806, 368), (792, 372), (799, 350)], 16.4, 5, 1.6, S, r=2, y=s * 11))
    p.append(cq([(776, 306), (860, 296), (862, 366), (850, 374), (770, 384)], 10.6, 10.6, 1, K, r=1)); a, b = at_px(766, 391, 6), at_px(806, 383, 6); p.append(lathe3(a, b, [(0, 4.2), (.95, 4.2), (1, 3.6)], M['blg'], 30)); p.append(cq([(802, 376), (836, 372), (836, 402), (802, 408)], 8, 8, 1, M['gun'], r=1)); p.append(cq([(846, 366), (862, 361), (880, 371), (880, 378), (873, 382), (871, 403), (846, 402)], 9.6, 9.6, 1.4, D, r=1)); [p.append(yc(*R_(858, 386, 9.6), 1.9, s, 8, 9.8, K, 20)) for s in (1, -1)]
    # steel rear post the rail and hammer sit on
    p.append(cq([(1098, 128), (1130, 124), (1134, 192), (1160, 214), (1150, 290), (1132, 290), (1130, 200), (1110, 150), (1099, 148)], 8.6, 8.6, 1.2, S, r=1)); p.append(cq([(1160, 168), (1196, 172), (1218, 196), (1218, 206), (1180, 200), (1160, 206)], 8, 8, 2, M['gun'], r=3)); return J('Frame', [q for q in p if q])

def build_grip():
    G, P2, K, S, S2, D = M['grp'], M['gpn'], M['blk'], M['stl'], M['sil'], M['dk']; p = []
    ST = [((1222, 240), (1247, 234), 6.5), ((1207, 292), (1249, 283), 8.5), ((1172, 345), (1270, 330), 11), ((1134, 393), (1291, 367), 12.6), ((1120, 440), (1307, 412), 13.6), ((1112, 474), (1311, 460), 14), ((1126, 508), (1314, 502), 14), ((1137, 542), (1315.6, 545), 14), ((1144, 575), (1316, 580), 14.2), ((1142, 615), (1315, 610), 14.6), ((1141, 648), (1311, 638), 15), ((1152, 668), (1302, 652), 14.4), ((1196, 686), (1262, 672), 12)]
    g = gloft(ST, G, n=2.7, N=48, sub=5); p.append(g); T = tree(g)
    pn = sm([(1250, 356), (1262, 360), (1285, 396), (1302, 445), (1310, 500), (1311, 565), (1307, 598), (1296, 616), (1262, 635), (1242, 639), (1231, 630), (1225, 608), (1218, 552), (1207, 512), (1198, 490), (1186, 470), (1185.6, 452), (1200, 420), (1236, 365)], 0, 18, 4)
    for s in (1, -1):
        big = [(1254 + (u - 1254) * 1.012, 500 + (v - 500) * 1.008) for u, v in [q[:2] for q in pn]]; p.append(pad(T, big, .12, s, K, .99)); p.append(pad(T, [q[:2] for q in pn], .8, s, P2))
        r = lambda k: ov(1264, 498, 18 * k, 25 * k, 28); p += [pad(T, r(1.0), 1.3, s, S, .9), pad(T, r(.84), 1.42, s, D, .95), pad(T, r(.76), 1.7, s, S, .95), pad(T, r(.52), 1.82, s, D, .95), pad(T, r(.46), 2.0, s, S, .9)]; a0 = hit(T, 1247, 502); b0 = hit(T, 1281, 494); a1, b1 = [mir(q[0] + q[1] * 2.1, s) for q in (a0, b0)]; p.append(strk([a1, b1], .5, S2)); p.append(lnC(T, [(1150, 588), (1165, 597), (1182, 600), (1218, 591)], s, K, .35)); p.append(lnC(T, [(1118, 484), (1134, 505), (1138, 545), (1148, 575), (1152, 640), (1168, 672)], s, K, .25))
    bt = cq([(1139, 692), (1150, 676), (1160, 668), (1204, 690), (1250, 676), (1308, 645), (1315, 620), (1315, 567), (1320, 567), (1323, 575), (1323, 640), (1306, 670), (1234, 704), (1180, 721), (1172, 719), (1140, 700)], 14.0, 14.0, 3.0, S2, r=2); p.append(bt); [p.append(Lz([(1178, 710), (1212, 695), (1250, 678), (1306, 648)], 12.6, s, M['edg'], .4)) for s in (1, -1)]; [p.extend(chips([(1243, 696, 6, 7), (1304, 660, 4, 8)], 14.0, s, M['chp'], 41)) for s in (1, -1)]
    return J('Grip', [q for q in p if q])

def build_sight():
    S, S2, D, K, E, G = M['stl'], M['sil'], M['dk'], M['blk'], M['edg'], M['gun']; p = []; Y = 6.4; zf, zt = Zn(1058, 50, Y), Zn(1064, 25, Y)
    hd = cq([(1049, 59), (1057, 48), (1063, 36), (1064.6, 24), (1068, 25), (1097, 26.6), (1112, 44.6), (1126, 45.4), (1126.6, 68), (1120, 77), (1058, 80), (1054, 71), (1047, 66)], Y, Y, .9, G, r=1.2); cut(hd, xprism([(5.1, zf), (5.1, zt - 1.2), (4.4, zt - .7), (-4.4, zt - .7), (-5.1, zt - 1.2), (-5.1, zf)], Xn(1030, 50, 0) + 6, Xn(1150, 50, 0) - 8, K)); bevel(hd, .3, 2); p.append(hd)
    p.append(cq([(1024, 60), (1049, 58.6), (1055, 71), (1040, 70)], Y, Y, .8, D, r=1)); xg = Xn(1061, 40, Y) - .4; gl = xprism([(5.1, zf), (5.1, zt - 1.2), (4.4, zt - .7), (-4.4, zt - .7), (-5.1, zt - 1.2), (-5.1, zf)], xg, xg - .5, M['lens'])
    for s in (1, -1):
        p += [Lz([(1048, 58), (1058, 47), (1063.6, 35), (1065, 25.4)], Y - .3, s, E, .3), Lz([(1069, 29.6), (1096, 29.4), (1110, 45)], Y, s, E, .22), Lz([(1066, 30), (1074, 57), (1096, 58), (1102, 44)], Y, s, K, .35)] + [plt(RP(rsq(1074 + 4.4 * k, 51.6, 1077 + 4.4 * k, 57, .8), Y), s, Y, K, .2) for k in range(5)]; q = R_(1066, 59.4, Y); p.append(yc(q[0], q[1], .7, s, Y - .5, Y + .2, K, 14))
        # ribbed elevation wheel in its slot
        p.append(cq([(1055, 64), (1090, 63), (1090, 78), (1057, 79)], Y + .1, .8, .1, K, r=.6, y=s * (Y - .7))); wl = R_(1072, 71, Y); p.append(cq([(1058, 66.6), (1085, 65.4), (1085, 74), (1058, 75)], Y + 1.0, 1.0, .4, S, r=.6, y=s * Y)); p += [Lz([(1060 + 3 * k, 67), (1060.4 + 3 * k, 74.4)], Y + 1.0, s, K, .3) for k in range(9)]
    q = R_(1109, 60, Y + 3); p += [yc(q[0], q[1], 3.5, 1, Y - 2, Y + 1, D, 32), yc(q[0], q[1], 3.2, 1, Y, Y + 3, S, 36), yc(q[0], q[1], 2.7, 1, Y, Y + 3.4, S2, 36), Lz([(1108, 61.6), (1114, 57)], Y + 3.4, 1, K, .6)] + [yc(q[0] + 3.2 * math.cos(k * math.pi / 12), q[1] + 3.2 * math.sin(k * math.pi / 12), .3, 1, Y + 1.4, Y + 3.1, D, 6) for k in range(24)]
    bar_g = xprism([(4.9, zf + .1), (4.9, zf + 1.1), (-4.9, zf + 1.1), (-4.9, zf + .1)], xg + .5, xg + .1, M['glo']); print('SIGHT', round(xg, 1), round((zf + zt) / 2, 1)); return J('Sight', p), join('OpticGlass', [gl]), join('Glow', [bar_g])

def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('hbg_' + n, a, b, **{**dict(metal=.55, rough=.5, wear='#cfccc4', edge=1.4, scratch=.6, dirt=1.0, patch=.4, pits=.3, rust=.1), **k}, seed=sd)
    M['blu'] = W_('blu', '#737f89', '#65717b', 89801, metal=.12, rough=.55, wear='#b9bfc2', edge=1.2, scratch=.4, patch=.4); M['bl2'] = W_('bl2', '#77787a', '#696a6c', 89802, metal=.15, rough=.62, edge=.6); M['ble'] = W_('ble', '#a7b1b8', '#96a0a8', 89803, metal=.12, rough=.5, edge=.2, dirt=.3); M['blg'] = W_('blg', '#7d868c', '#6b747a', 89804, metal=.5, rough=.38)
    M['olv'] = W_('olv', '#7b7759', '#6c694d', 89805, metal=.1, rough=.6, wear='#e2dfd3', edge=1.5, scratch=.5, dirt=1.1, patch=.6); M['ol2'] = W_('ol2', '#625f48', '#54513d', 89806, metal=.1, rough=.66, edge=.5); M['ole'] = W_('ole', '#a6a283', '#949072', 89807, metal=.1, rough=.5, edge=.2, dirt=.3); M['olk'] = W_('olk', '#5d5f50', '#515345', 89808, metal=.2, rough=.6, wear='#d5d3c8', edge=1.6, scratch=.4, patch=.5); M['oke'] = M['ole']
    M['tan'] = W_('tan', '#bd9a66', '#aa8856', 89809, metal=.05, rough=.6, wear='#8c8779', edge=1.0, scratch=.3, dirt=1.4, patch=.7, pits=.5); M['tn2'] = W_('tn2', '#8d6f47', '#7b603c', 89810, metal=.05, rough=.7, edge=.3); M['tne'] = W_('tne', '#e4d2ae', '#d3bf98', 89811, metal=.05, rough=.5, edge=.2, dirt=.3)
    M['stl'] = W_('stl', '#827a73', '#6f6862', 89812, metal=.7, rough=.44, wear='#d6d0c8', edge=1.6, scratch=.7); M['st2'] = M['stl']; M['sil'] = W_('sil', '#a59e96', '#908a83', 89813, metal=.7, rough=.38, wear='#e8e4dd', edge=1.6, scratch=.7); M['gun'] = W_('gun', '#6d655e', '#5e5751', 89814, metal=.5, rough=.56, edge=1.0); M['dk'] = W_('dk', '#3c3835', '#312d2b', 89815, metal=.4, rough=.6, wear='#827c74', edge=.8); M['blk'] = W_('blk', '#121110', '#0d0c0c', 89816, metal=.1, rough=.75, edge=.2, dirt=.3); M['blk2'] = simple('hbg_blk2', '#050506', rough=.8)
    M['grp'] = W_('grp', '#3b3c3f', '#323336', 89817, metal=.0, rough=.72, wear='#6d6a66', edge=.6, scratch=.2, dirt=.9); M['gpn'] = W_('gpn', '#4f6370', '#445763', 89818, metal=.0, rough=.7, wear='#7f8c93', edge=.6, scratch=.4, pits=.5); M['chk'] = W_('chk', '#77735f', '#666250', 89819, metal=.2, rough=.6, wear='#c9c4ae', edge=2.0); M['cop'] = W_('cop', '#c0893e', '#a5702f', 89820, metal=.85, rough=.27, wear='#eac68a', edge=.6, scratch=.4, dirt=.8, rust=.3); M['clr'] = W_('clr', '#b9b1a6', '#a59d93', 89821, metal=.3, rough=.25, edge=.5, dirt=.4)
    M['edg'] = W_('edg', '#ddd9cf', '#cbc7bd', 89822, metal=.4, rough=.4, edge=.2, scratch=.2, dirt=.3); M['gye'] = M['edg']; M['wht'] = W_('wht', '#ddd3bd', '#cbc1ab', 89823, metal=.0, rough=.6, edge=0, scratch=.6, dirt=.4, patch=0); M['chp'] = W_('chp', '#e6e4dd', '#d4d1ca', 89824, metal=.3, rough=.45, edge=0, scratch=.5, dirt=.4); M['gd2'] = M['stl']; M['pin'] = M['dk']; M['gy2'] = M['stl']; M['pol'] = M['dk']; M['lens'] = simple('hbg_lens', '#0a1512', rough=.05); M['glo'] = simple('hbg_glo', '#57e05a', rough=.4)
    O = {}
    for n, f in (('Shroud', build_shroud), ('Armor', build_armor), ('Body', build_body), ('Barrel', build_barrel), ('Fold', build_fold), ('Cage', build_cage), ('Cylinder', build_cylinder), ('Frame', build_frame), ('Grip', build_grip)): O[n] = f(); O[n].name = n; print('PART', n, len(O[n].data.polygons), flush=True)
    O['Sight'], O['OpticGlass'], O['Glow'] = build_sight(); [setattr(O[k], 'name', k) for k in ('Sight', 'OpticGlass', 'Glow')]; S, E = M['stl'], M['edg']
    tr = cq(sm([(1022, 392), (1052, 388), (1055, 400), (1053, 440), (1048, 470), (1034, 500), (1026, 510), (1022, 511), (1012, 504), (1024, 484), (1037, 462), (1038, 430)], 2, 6, 4), 3.4, 3.4, .8, S, r=1); O['Trigger'] = J('Trigger', [tr] + [Lz([(1024, 398), (1038, 430), (1038, 462), (1023, 508)], 3.2, s, E, .3) for s in (1, -1)]); O['Trigger'].name = 'Trigger'
    hm = [cq(sm([(1135, 126), (1148, 122), (1152, 108), (1158, 92), (1167, 85), (1177, 86), (1184, 95), (1185, 108), (1178, 122), (1166, 136), (1163, 150), (1172, 160), (1182, 184), (1156, 204), (1140, 190), (1136, 160)], 3, 10, 4), 3.6, 3.6, .9, M['sil'], r=1), cq([(1133, 100), (1142, 86), (1156, 81), (1168, 84), (1154, 100), (1148, 118), (1140, 124), (1134, 116)], 3.6, 3.6, 1.2, S, r=1.5)]; cut(hm[0], yprism(mx(ov(1169.6, 104, 9.4, 12.6, 24), 3.6), -20, 20, S)); bevel(hm[0], .3, 1)
    for k in range(6): a = at_px(1135 + 4.4 * k, 97 - 3.0 * k + .14 * k * k, 0); hm.append(strk([a + Vector((0, 3.4, .1)), a + Vector((0, -3.4, .1))], .42, E if k % 2 else M['dk']))
    O['Hammer'] = J('Hammer', hm); O['Hammer'].name = 'Hammer'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1))
    pr('GRIP', 1200, 440); pr('TRIG', 1030, 450); pr('FORE', 278, 640)
    tri_report(O); xc = (Xn(903, 250, A6) + Xn(1127, 240, A6)) / 2
    return finish(O, 'HAMBURGER', {}, {'Cylinder': P3(*R_(*CAM.proj(xc, 0, ZC), 0)), 'Trigger': P3(*R_(1040, 392, 0)), 'Hammer': P3(*R_(1158, 208, 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Barrel', 'Grip', 'Frame', 'Fold') else _nrm0(o, *a, **k)

_cut0 = cut
def cut(o, *a, **k):
    f = lambda: (lambda b: (b.from_mesh(o.data), round(b.calc_volume()), len(b.faces), sum(1 for e in b.edges if not e.is_manifold), b.free())[1:4])(bmesh.new())
    a0 = f(); r = _cut0(o, *a, **k); b0 = f(); print('CUT', o.name, a0, b0, '<<<<' if b0[0] < a0[0] * .7 else ''); return r
_sc0 = sidecut
def sidecut(o, pts, y, s):
    H = [P(*q) for q in pts]; b = bmesh.new(); a1, b1 = yb(s, y, 90); A = [b.verts.new((x, a1, z)) for x, z in H]; B = [b.verts.new((x, b1, z)) for x, z in H]; n = len(H)
    for k in range(n): b.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    b.faces.new(A[::-1]); b.faces.new(B); bmesh.ops.recalc_face_normals(b, faces=b.faces); cut(o, mk('sc', b)); return o
def build_all():
    materials()
    for k in ('blu','bl2','ble','blg','olv','ol2','ole','olk','oke','tan','tn2','tne','stl','st2','sil','gun','dk','blk','blk2','grp','gpn','chk','cop','clr','edg','gye','wht','chp','lens','glo'): M[k] = simple('d_' + k, '#808080')
    for n, f in (('Shroud', build_shroud), ('Armor', build_armor), ('Body', build_body), ('Fold', build_fold), ('Frame', build_frame), ('Cylinder', build_cylinder), ('Cage', build_cage), ('Grip', build_grip)): print('==', n); f()
    raise SystemExit
