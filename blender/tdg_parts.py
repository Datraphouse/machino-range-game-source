# 1000 DEGREES heat sidearm (game id tkd, build id tdg). Traced through the solved photo camera (refcam/tdg_vp.py) on Uncommon Grade/1000 Degress.jpg; widths and hidden sides from the turnaround 1000 Degrees.jpg. Maker name and emblem replaced by our own.
# Moving: Trigger, Mag. Self-lit: PlasmaCore, PlasmaGauge.
_p0 = open(os.path.join(_d, 'pfe_parts.py'), encoding='utf8').read().split('\ndef build_supp()')[0]
exec(_p0.replace("replace('hbg_vp.py', 'pfe_vp.py')", "replace('hbg_vp.py', 'tdg_vp.py')"))
_p1 = open(os.path.join(_d, 'dyd_parts.py'), encoding='utf8').read(); exec(_p1[_p1.index('def rib('):_p1.index('def build_front()')])
R, ZT, YS, YR, YF = 27.4, .9, 26.0, 28.5, 22.0
def cya(u, v, r=R):                                                                       # photo px -> (x, angle) on the barrel sleeve
    lo, hi = -1.57, 1.57; f = lambda a: CAM.at_y(u, v, r * math.cos(a))[1] - ZT - r * math.sin(a)
    for _ in range(40):
        m = (lo + hi) / 2
        if f(m) > 0: lo = m
        else: hi = m
    return CAM.at_y(u, v, r * math.cos(lo))[0], lo
def cp(x, a, r): return at3(x, r * math.cos(a), ZT + r * math.sin(a))
def cyr(A, B, r0, r1, m, w=6, n=4, rt=R, ed=0):                                           # curved solid plate between two traced edges
    A, B = [cya(*q, rt) for q in A], [cya(*q, rt) for q in B]; sub = lambda L: [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for a, b in zip(L, L[1:]) for k in range(n)] + [L[-1]]; A, B = sub(A), sub(B); V = []; F = []; N = len(A); M_ = w + 1
    for r in (r1, r0):
        for i, (a, b) in enumerate(zip(A, B)):
            for j in range(M_):
                t = j / w; rim = (i in (0, N - 1) or j in (0, w)) and r == r1; V.append(tuple(cp(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, r - (ed if rim else 0))))
    o = N * M_
    for i in range(N - 1):
        for j in range(w): q = i * M_ + j; F += [(q, q + 1, q + M_ + 1, q + M_), (o + q, o + q + M_, o + q + M_ + 1, o + q + 1)]
    b_ = [j for j in range(M_)] + [M_ * i + w for i in range(1, N)] + [M_ * (N - 1) + j for j in range(w - 1, -1, -1)] + [M_ * i for i in range(N - 2, 0, -1)]; F += [(b_[i], b_[(i + 1) % len(b_)], o + b_[(i + 1) % len(b_)], o + b_[i]) for i in range(len(b_))]; return fix_(_mesh('cyr', V, F, m))
def cln(L, r, m, w=.28, n=4): Q = [cya(*q) for q in L]; return strk([cp(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n, r) for a, b in zip(Q, Q[1:]) for k in range(n)] + [cp(*Q[-1], r)], w, m)
def zsh(o): o.data.transform(Matrix.Translation(at3(0, 0, ZT) - at3(0, 0, 0))); return o
def dash(T, L, s, m, n, ln=4.0, r=.42):                                                   # rows of little moulded slots
    out = []
    for (u0, v0), (u1, v1), k in L:
        for i in range(k):
            t = i / max(1, k - 1); u, v = u0 + (u1 - u0) * t, v0 + (v1 - v0) * t; a, b = hit(T, u, v - ln / 2), hit(T, u + .6, v + ln / 2)
            if a[0] is not None and b[0] is not None and (a[0] - b[0]).length < 6: out.append(strk([mir(a[0], s), mir(b[0], s)], r, m))
    return out
def buckle(M2, k):
    S, S2, D, W2 = M['bkl'], M['sil'], M['dk'], M['web']; mp = lambda L: [M2(*q) for q in L]; p = []; r0, r1 = R + 1.2, R + 3.4
    p.append(cyr(mp([(307, 236), (312, 256), (321, 284), (336, 292)]), mp([(319, 232), (325, 262), (334, 274), (350, 280)]), r0, r1, S, 3, ed=.5)); p.append(cyr(mp([(373, 230), (379, 246), (383, 268), (376, 288)]), mp([(386, 228), (391, 248), (396, 265), (387, 284)]), r0, r1, S, 3, ed=.5)); p.append(cyr(mp([(333, 274), (337, 288), (347, 295)]), mp([(384, 267), (386, 283), (374, 292)]), r0, r1, S, 6, ed=.5))
    p.append(cyr(mp([(340, 298), (341, 306), (339, 319)]), mp([(391, 290), (393, 300), (397, 309)]), r0, r1 + .3, S, 6, ed=.5)); p.append(cyr(mp([(338, 314), (333, 323), (334, 343), (341, 353)]), mp([(344, 316), (339, 325), (340, 341), (345, 346)]), r0, r1, S, 2, ed=.4)); p.append(cyr(mp([(392, 304), (398, 316), (398, 337), (393, 345)]), mp([(387, 309), (392, 320), (392, 334), (388, 339)]), r0, r1, S, 2, ed=.4)); p.append(cyr(mp([(341, 345), (341, 353)]), mp([(391, 338), (393, 345)]), r0, r1, S, 5, ed=.4))
    for (a, b, rr) in (((323, 256), (385, 246), 3.5 * k), ((341, 331), (396, 322), 2.7 * k)):
        P, Q = cya(*M2(*a)), cya(*M2(*b)); A_, B_ = cp(*P, R + 3.0), cp(*Q, R + 3.0); p.append(lathe3(A_, B_, [(0, rr * .8), (.03, rr), (.97, rr), (1, rr * .8)], W2, 24))
        ax = (B_ - A_); u_ = ax.normalized().orthogonal().normalized(); w_ = ax.normalized().cross(u_)
        for i in range(12): p.append(strk([A_ + ax * (.04 + .92 * j / 10) + (u_ * math.cos(j * .32 + i * .5236) + w_ * math.sin(j * .32 + i * .5236)) * rr for j in range(11)], .22, M['wb2']))
    p += [cln(mp(L), R + 3.75, D, .22, 2) for L in ([(345, 280), (378, 275), (378, 280), (368, 281), (363, 290), (358, 283), (347, 284), (345, 280)], [(362, 312), (365, 303), (370, 311)])]; p += [cln(mp(L), R + 3.3, S2, .25, 3) for L in ([(320, 233), (326, 262), (335, 273)], [(342, 345), (390, 338)])]
    p.append(cyr(mp([(286, 214), (295, 224), (304, 238)]), mp([(292, 212), (302, 218), (313, 228)]), R + .4, R + 2.8, D, 3, ed=.5)); return p
def build_supp():
    S, S2, D, K, E = M['tub'], M['bez'], M['dk'], M['blk'], M['edg']; p = []; xm = lambda u: Xn(u, 305 - (u - 250) * .045, R * .99); xe = xm(676); print('SUPP', round(xm(258), 1), round(xe, 1))
    g = lambda x: [(x + .55, R), (x + .3, R - .6), (x - .3, R - .6), (x - .55, R)]; gr = [xm(u) for u in (282, 287.4, 404, 410, 415, 647, 654)]
    bz = lx(0, ZT, [(-17, 12.4), (-1.2, 17.4), (-.4, 17.9), (0, 18.4), (-.2, 19.1), (-4.2, 23.4), (-5.0, 24.2), (-11.0, 26.6), (-11.6, 26.6), (-11.6, 12.4)], S2, 96)
    for k in range(6):
        a = math.radians(4 + 60 * k); V = []; w = .30
        for x0_, x1_, ww in ((-4.4, -10.4, w),):
            sg = [(a - ww + 2 * ww * j / 8) for j in range(9)]; q = [(22.4 * math.cos(t), ZT + 22.4 * math.sin(t)) for t in sg] + [(33 * math.cos(t), ZT + 33 * math.sin(t)) for t in sg[::-1]]; cut(bz, fix_(xprism(q, x0_, x1_, M['bzl'])))
        P_ = [(a - w, -10.4), (a - w, -4.6), (a + w, -4.6), (a + w, -10.4)]; p.append(strk([cp(x, t, 24.1 + (2.4 * (-5.0 - x) / 6.0)) for t, x in P_], .16, E))
    p.append(bevel(bz, .3, 1)); p.append(lx(0, ZT, [(-11.4, 20), (-11.4, 26.0), (-12.6, 26.0), (-12.6, 20)], D, 72))
    pr = [(-12.4, 23.6), (-12.4, R - .8), (-13.2, R)] + [q for x in gr for q in g(x)] + [(xe + 5, R), (xe + 2.4, R - 1.2), (xe, R - 3.2), (xe, 23.6)]; tb = lx(0, ZT, pr, S, 128)
    WN = [([(458, 250), (463, 275), (466, 300), (463, 335)], [(486, 247), (493, 272), (495, 298), (488, 331)]), ([(512, 244), (518, 268), (521, 292), (518, 328)], [(540, 241), (546, 264), (547, 288), (541, 325)]), ([(594, 238), (599, 260), (602, 282), (598, 318)], [(621, 235), (626, 256), (628, 280), (622, 315)])]
    for A, B in WN:
        c = cyr(A, B, 19, 34, D, 3, 3); c2 = c.copy(); c2.data = c.data.copy(); bpy.context.collection.objects.link(c2)
        for v_ in c2.data.vertices: v_.co.y *= -1
        c2.data.flip_normals(); cut(tb, c); cut(tb, c2)
        for s in (1, -1): p += [strk([mir(q, s) for q in [cp(*cya(*q), R + .02) for q in (A[3], A[2], A[1], A[0], B[0], B[1], B[2], B[3])]], .16, M['hte'])]
    p.append(tb)
    # engraved diamond-and-triangle pattern, all the way round
    bands = [(xm(290), xm(402)), (xm(417), xm(505)), (xm(507), xm(588)), (xm(590), xm(645))]; wr = [(xm(452), xm(500)), (xm(506), xm(552)), (xm(588), xm(634))]; aw = (cya(470, 248)[1] + .12, cya(470, 333)[1] - .12)
    for bi, (xa, xb) in enumerate(bands):
        for k in range(8):
            a0 = math.radians(45 * k + (12 if bi % 2 else 0)); a1 = a0 + math.radians(43); c = ((xa + xb) / 2, (a0 + a1) / 2); Q = [(xa, a0), (xb, a0), (xb, a1), (xa, a1)]
            for i in range(4):
                t = [Q[i], Q[(i + 1) % 4], c]; g_ = (sum(q[0] for q in t) / 3, sum(q[1] for q in t) / 3)
                for sc in (.80, .46):
                    L = [(g_[0] + (q[0] - g_[0]) * sc, g_[1] + (q[1] - g_[1]) * sc) for q in t]; L.append(L[0]); run = []
                    for a, b in zip(L, L[1:]):
                        for j in range(6):
                            x, an = a[0] + (b[0] - a[0]) * j / 6, a[1] + (b[1] - a[1]) * j / 6; an_ = math.atan2(math.sin(an), abs(math.cos(an))); bad = any(w1 - 1 < x < w0 + 1 for w0, w1 in wr) and aw[1] < an_ < aw[0]
                            if bad:
                                if len(run) > 1: p.append(strk(run, .26, D))
                                run = []
                            else: run.append(cp(x, an, R + .02))
                    if len(run) > 1: p.append(strk(run, .26, D))
    # webbing: long side band and two cinch straps
    A, B = [(274, 326), (330, 317), (400, 306), (480, 297), (560, 289), (677, 278)], [(277, 364), (330, 353), (400, 341), (480, 331), (560, 321), (677, 309)]; bd = cyr(A, B, R - .3, R + 1.3, M['web'], 6, 6, ed=.3); T = tree(bd); q = [bd]
    q.append(studs(T, A + B[::-1], 1, M['wb2'], 5.4, .62, .32, .62)); fl = [cln([a, b], R + 1.36, M['wb2'], .2, 6) for a, b in list(zip(A, A[1:])) + list(zip(B, B[1:]))]; q += fl
    q += buckle(lambda u, v: (u, v), 1.0); q += buckle(lambda u, v: (587 + (u - 354) * .84, 232.5 + (v - 251) * .86 - (u - 354) * .02), .86); p.append(twin(J('sd', [x for x in q if x])))
    for ua, ub in ((331, 384), (565, 614)):
        xa, xb = xm(ua), xm(ub); p.append(lx(0, ZT, [(xa - .2, R - .4), (xa, R + 1.0), (xa - .5, R + 1.5), (xb + .5, R + 1.5), (xb, R + 1.0), (xb + .2, R - .4)], M['web'], 96)); p.append(zsh(knurl(xa - .6, xb + .6, R + 1.55, 7, 84, .30, M['wb2'])))
    p.append(lx(0, ZT, [(xe + .3, 14), (xe + .3, 23.8), (xe - .8, 23.8), (xe - .8, 14)], K, 64)); p.append(lx(0, ZT, [(xe + 1, 13), (xe + 1, 16.4), (xe - 12, 16.4), (xe - 12, 13)], M['brs'], 48)); return J('Supp', [x for x in p if x])
def build_core():
    H, H2, L, K = M['hot'], M['ht2'], M['lav'], M['dk']; xm = lambda u: Xn(u, 305 - (u - 250) * .045, R * .99); p = [lx(0, ZT, [(-30, 0), (-30, 19.5), (-188, 19.5), (-188, 0)], H2, 48)]
    for u in (458, 512, 594): xa = xm(u); p += [lx(0, ZT, [(xa + 1, 19.2), (xa + .6, 21.4), (xa - 5.4, 21.4), (xa - 6, 19.2)], L, 56), lx(0, ZT, [(xa - 6.2, 19.2), (xa - 6.6, 20.6), (xa - 12, 20.6), (xa - 12.4, 19.2)], H, 56)]
    p += [lx(0, ZT, [(-15, 0), (-15, 9.8), (-20, 9.8), (-20, 0)], H2, 48), lx(0, ZT, [(-13.6, 0), (-14.0, 2.6), (-15.6, 4.4), (-16, 4.4), (-16, 0)], M['ht3'], 36), lx(0, ZT, [(-15.4, 10.4), (-14.0, 12.2), (-15.0, 13.2), (-17, 13.2), (-17, 10.4)], H2, 48)]; return J('PlasmaCore', p)
def build_slide():
    S, S2, D, K, E, B, C = M['stl'], M['sil'], M['dk'], M['blk'], M['edg'], M['sld'], M['cap']; p = []; x0 = Xn(696, 290, YS); xr = Xn(1074, 200, YS - 1.5); xs = Xn(812, 215, YS); z1, z2, z3, z4, z5 = Zn(702, 249, YS), Zn(702, 252.6, YS), Zn(698, 289.6, YS), Zn(698, 293, YS), Zn(698, 332, YS); print('SLIDE', [round(q, 1) for q in (x0, xs, xr, z1, z2, z3, z4, z5)])
    zr = Zn(1068, 237, YS); ar_ = [math.radians(7.5 * k) for k in range(13)]; hf = lambda i: [(12 + (YS - 12 - i) * math.cos(t), 13 + (11.5 - i) * math.sin(t)) for t in ar_]; up = lambda i=0, zb=None: [(YS - i, (z1 if zb is None else zb) + i)] + hf(i) + [(-y, z) for y, z in hf(i)[::-1]] + [(-YS + i, (z1 if zb is None else zb) + i)]
    md = lambda y, a, b, i=0: [(y - i, b + i), (y - i, a - i), (-y + i, a - i), (-y + i, b + i)]; NT = len(TINT); xs = xs - 4
    for k in range(NT):
        a, b = x0 + (xs - x0) * k / NT, x0 + (xs - x0) * (k + 1) / NT; m = M['tn%d' % k]; f = [(a + .02, up(.9)), (a - .8, up())] if k == 0 else [(a, up())]; p.append(rloft(f + [(b, up())], m)); p.append(rloft([(a, md(YS - .5, z2, z3)), (b, md(YS - .5, z2, z3))], m)); lw = [(YS - .2, z5), (YS - .2, z4), (-YS + .2, z4), (-YS + .2, z5), (-15, z5 - 14), (15, z5 - 14)]; p.append(rloft([(a, lw), (b, lw)], m))
    p.append(xprism([(YS - 1.4, z1 + 2), (YS - 1.4, z5 + 1), (14, z5 - 13), (-14, z5 - 13), (-YS + 1.4, z5 + 1), (-YS + 1.4, z1 + 2), (-20, 20), (20, 20)], x0 - .8, Xn(1060, 280, YS), D))
    # dark frame of the slide mouth
    ot = [(YS - 1.6, -20), (YS - 1.6, 12), (YS - 5, 18.6), (YS - 11, 22), (-YS + 11, 22), (-YS + 5, 18.6), (-YS + 1.6, 12), (-YS + 1.6, -20), (-14, -33), (14, -33)]; inn = [(y * .88, z * .88 - .4) for y, z in ot]; p.append(xprism(ot, x0 - .4, x0 + 1.2, M['mth'])); p.append(strk([at3(x0 + 1.25, y, z) for y, z in inn + inn[:1]], .5, S)); p.append(xprism([(y * .86, z * .86 - .4) for y, z in ot], x0 + 1.2, x0 + 1.3, K))
    # rear half: dark slide, steel end cap, wrap-round band, lower slab
    xc, xb0, xb1 = Xn(1021, 205, YS), Xn(1003, 200, YS), Xn(1010.6, 200, YS); p.append(rloft([(xs, up(0, zr)), (xc + .3, up(0, zr))], B)); p.append(rloft([(xc + .3, up(.6, zr)), (xc, up(.6, zr))], K)); cz = Zn(1022, 216, YS); cs = [(y, max(z, cz)) for y, z in up(-.15)]; p.append(rloft([(xc, cs), (xr + 1.6, cs), (xr + .4, [(y * .985, z - .5) for y, z in cs]), (xr, [(y * .95, z - 1.6) for y, z in cs])], C)); p.append(rloft([(xc - .1, md(YS, cz - .1, zr)), (xr + 1.4, md(YS, cz - .1, zr)), (xr + .4, md(YS - 1, cz - .1, zr, .4))], B))
    ba = [(YS + .12, 11.4 + z * 0) if False else (y, z) for y, z in up(-.12)[1:-1]]; p.append(rloft([(xb0, ba + [(-YS + 1, 9.6), (YS - 1, 9.6)]), (xb1, ba + [(-YS + 1, 9.6), (YS - 1, 9.6)])], C)); p.append(rloft([(xb1 + .05, up(-.06)), (xb1 - .5, up(-.06))], K))
    T = tree(p[-5])
    for s in (1, -1):
        lo = cq([(866, 262), (882, 256), (940, 249), (946, 253.4), (1069, 237), (1070, 265), (1030, 270), (1029, 267), (960, 277), (955, 283), (939, 262.6), (868, 274)], YS - .5, 1.6, .4, B, r=.8, y=s * (YS - 2)); p.append(lo); p.append(cq([(958, 278), (1029, 268), (1029, 271), (955, 284)], YS - .9, 1.2, .2, D, r=.5, y=s * (YS - 2)))
        p.append(cq([(868, 278), (936, 263), (951, 282), (903, 291), (903, 300), (868, 306)], YS - 1.0, 1.2, .3, S, r=.6, y=s * (YS - 2.0))); p.append(cq([(903, 292), (1062, 268), (1062, 275), (903, 301)], YS - 1.6, 1.0, .2, D, r=.5, y=s * (YS - 2.4)))
        p += [Lz([(882, 256.4), (940, 249.4), (946, 253.6), (1068, 237.4)], YS - .5, s, K, .3), Lz([(702, 249), (800, 239.4)], YS, s, E, .18), Lz([(698, 293), (757, 284.4)], YS - .2, s, E, .16), Lz([(697.6, 332), (757, 323.4)], YS - .2, s, E, .2), Lz([(1022, 216.4), (1073, 210)], YS, s, E, .14)]
        W = M['wht']; p += [tx('1000 DEGREES', (895, 244), (999, 232), YS, s, W, 20.5), tx('F7', (957, 272), (968.6, 270.6), YS - .5, s, W, 12), tx('HEAT CELL', (970, 261.6), (983, 260), YS - .5, s, W, 3.4), tx('SIDEARM', (970, 267.4), (983, 265.8), YS - .5, s, W, 3.4), tx('SER.07', (1046, 262), (1066, 259.4), YS - .5, s, W, 6.6)]
        a = CAM.at_z(1043, 185, 23) if hasattr(CAM, 'at_z') else None
        p.append(plt(RP([(1034, 189), (1050, 187), (1053, 190), (1037, 192)], YS - 2.4), s, YS - 3.4, M['red'], 1.1))
    # sights
    fs = cq([(662, 199), (664, 180), (692, 180), (707, 193), (717, 196), (717, 200)], 4.6, 4.6, .8, D, r=1); p.append(fs); xf = Xn(662, 185, 4.6); p.append(xprism([(1.0, 26.8), (1.6, 29.4), (-1.6, 29.4), (-1.0, 26.8)], xf + .4, xf - 1, M['red']))
    for s in (1, -1): p.append(cq([(988, 178), (992, 172), (1005, 158.4), (1012, 158.4), (1016, 172), (1027, 175), (1027, 180), (985, 181)], 14.6, 4.6, .8, D, r=1, y=s * 10)); p.append(Lz([(996, 172.6), (1010, 159), (1015, 172)], 14.4, s, E, .16))
    p.append(cq([(985, 176), (1026, 175.4), (1027, 182), (985, 183)], 14.6, 14.6, .5, D, r=.8)); return J('Slide', [x for x in p if x])
def build_shroud():
    S, S2, D, K, E = M['shr'], M['sil'], M['dk'], M['blk'], M['edg']; p = []; Y = YR; zb, zc = Zn(708, 380, Y - 2), Zn(660, 413, 3); print('SHROUD', round(zb, 1), round(zc, 1), round(Xn(708, 380, Y - 2), 1)); h = [(Y, zb), (Y, 14), (Y - 1.4, 19), (Y - 5, 23.6), (Y - 9, 26.4), (17, 27.6), (13, 29.8), (10.6, 33.4)]; h2 = [(8.2, 33.4), (10.6, 28.4), (15.6, 25.4), (Y - 10, 24.4), (Y - 7, 22), (Y - 3.8, 18), (Y - 2.3, 13.4), (Y - 2.3, zb + 1)]
    lo = [(6, zc), (-6, zc)]; out = h + [(-y, z) for y, z in h[::-1]] + [(-6, zc), (6, zc)]; ins = [(y, z) for y, z in h2] + [(5.4, zc + 2.6), (-5.4, zc + 2.6)] + [(-y, z) for y, z in h2[::-1]]
    a = fix_(xprism(out, -195, -372, S)); cut(a, fix_(xprism(ins, -190, -380, M['shi']))); FR = [(808, 60), (806, 182), (814, 198), (811, 222), (802, 247), (790, 275), (774, 306), (758, 331), (740, 352), (722, 365), (709, 377), (707, 384), (706, 440), (500, 440), (500, 60)]; cut(a, yprism(mx([q[:2] for q in FR], Y), -80, 80, S))
    BK = [(892, 60), (893, 188), (892, 206), (884, 226), (872, 251), (862, 278), (848, 308), (833, 344), (823, 369), (812, 379), (792, 392), (786, 460), (1300, 460), (1300, 60)]; cut(a, yprism(mx([q[:2] for q in BK], Y), -80, 80, S))
    for P_ in (rsq(812, 245, 862, 253, 4, -.09), rsq(761, 358, 815, 366, 4, -.17)): cut(a, yprism(mx([q[:2] for q in P_], Y), -80, 80, K))
    p.append(bevel(a, .35, 1)); T = tree(a); sp = [(20.5, 26.6), (17, 27.7), (13, 29.9), (10.6, 33.5), (-10.6, 33.5), (-13, 29.9), (-17, 27.7), (-20.5, 26.6), (-19, 25.6), (19, 25.6)]; x1 = Xn(968, 177, 20.5); p.append(bevel(xprism(sp, Xn(880, 180, 20.5), x1, S), .25, 1))
    p.append(xprism([(Y - 2.6, zb + 2), (Y - 2.6, 10), (-Y + 2.6, 10), (-Y + 2.6, zb + 2), (-5, zc + 4), (5, zc + 4)], Xn(800, 300, Y), Xn(845, 300, Y), D))
    ln = [(Y - 2.35, zb + 5), (Y - 2.35, zb + 1.2), (5.3, zc + 2.75), (-5.3, zc + 2.75), (-Y + 2.35, zb + 1.2), (-Y + 2.35, zb + 5)]; p.append(xprism(ln + [(y * .97, z + (.8 if z < 0 else 0)) for y, z in ln[::-1]], Xn(711, 384, Y - 2) - .6, Xn(782, 388, Y), K)); tl_ = [(y - .1, z - .05) for y, z in h2[:-1]]; tl_ = tl_ + [(-y, z) for y, z in tl_[::-1]]; p.append(xprism([(y * .985, z - .5) for y, z in tl_], Xn(806, 182, 20) - 1.4, -300, K))
    # T rail with pairs of studs
    xa, xb = Xn(796, 163, 13), Xn(950, 160, 13); rl = xprism([(13, 34.6), (12.2, 36.8), (-12.2, 36.8), (-13, 34.6), (-9.6, 33.2), (9.6, 33.2)], xa, xb, S); p.append(bevel(rl, .3, 1))
    for k in range(3):
        for y in (-5.4, 5.4): x = xa - 6 - 11 * k; p.append(bevel(xprism([(y - 2.6, 36.6), (y + 2.6, 36.6), (y + 2.6, 37.7), (y - 2.6, 37.7)], x, x - 5.4, S), .3, 1))
    for s in (1, -1):
        p += [lnC(T, L, s, E, r) for L, r in (([(816, 200), (812, 224), (803, 248), (796, 262)], .22), ([(757, 333), (741, 353), (723, 366), (711, 378), (710, 392)], .28), ([(891, 190), (890, 206), (882, 227), (871, 250)], .16), ([(815, 184), (890, 178)], .14), ([(712, 393), (790, 378), (820, 371)], .12), ([(813, 254), (860, 248)], .16))]
        # bolted accessory rail on the flank
        Yp = 32.6; bs = cq([(766, 275), (878, 264), (878, 337), (766, 350)], Yp - 2.4, 2.0, .3, K, r=1.2, y=s * (Yp - 4.4)); p.append(bs); rb_ = []
        for a0, a1 in ((763, 794.6), (801.4, 813.6), (821.4, 835.8), (844.2, 856.6), (865.2, 879)): tv = lambda u: 272.4 - (u - 766) * .092; bv = lambda u: 352.4 - (u - 780) * .155; rb_.append(cq([(a0, tv(a0) + 2.4), (a0 + 2, tv(a0)), (a1 - 1.4, tv(a1)), (a1, tv(a1) + 2), (a1, bv(a1) - 2), (a1 - 1.4, bv(a1)), (a0 + 2, bv(a0)), (a0, bv(a0) - 2.4)], Yp, 2.4, .5, S, r=1, y=s * (Yp - 2.4)))
        for u, v in ((817.5, 307), (854, 301.5)):
            q = at_px(u, v, Yp); q = mir(q, s); n_ = Vector((0, s, 0)); [cut(o, lathe3(q + n_ * 3, q - n_ * 6, [(0, 4.2), (1, 4.2)], S, 32)) for o in rb_]; g = R_(u, v, Yp - 2.4); p += [yc(g[0], g[1], 3.2, s, Yp - 6, Yp - 2.2, D, 24), yc(g[0], g[1], 1.6, s, Yp - 6, Yp - 2.1, S2, 6)]
        p += rb_; p.append(cq([(782, 285), (876, 275), (876, 330), (782, 342)], Yp - 4, 2.6, .3, D, r=1, y=s * (Yp - 6))); p += [Lz(L, Yp, s, E, .16) for L in ([(777, 271), (793, 269)], [(822, 268), (835, 266)], [(845, 265), (856, 264)], [(786, 352), (794, 351)])]
    return J('Shroud', [x for x in p if x])
def build_optic():                                                                        # open reflex sight: thin octagon hood, clear window, emitter block behind
    S, S2, D, K, E = M['opt'], M['sil'], M['dk'], M['blk'], M['edg']; p = []; Y = 18.0; xf = Xn(872, 120, Y); zb, zt = Zn(872, 144, Y), Zn(861, 62, 13); zw0, zw1 = Zn(866, 118, 14), Zn(862, 67.4, 11); print('OPTIC', round(xf, 1), round(zb, 1), round(zt, 1), 'win', round(zw0, 1), round(zw1, 1)); xr_ = Xn(911, 130, Y)
    oc = [(Y, zb), (Y, zt - 6.4), (Y - 5.4, zt), (-Y + 5.4, zt), (-Y, zt - 6.4), (-Y, zb)]; h = xprism(oc, xf, xr_, S); sd = [(872, 40), (886, 61), (901, 75), (906, 96), (911, 119), (911, 145), (1100, 145), (1100, 40)]; cut(h, yprism(mx([(888, 40), (887, 62), (901, 75), (906, 96), (911.4, 119), (1100, 119), (1100, 40)], Y), -60, 60, S))
    wi = lambda i: [(14.4 + i, zw0 + 5 - i * .4), (14.4 + i, zw1 - 5 + i * .4), (9.6 + i * .4, zw1 + i), (-9.6 - i * .4, zw1 + i), (-14.4 - i, zw1 - 5 + i * .4), (-14.4 - i, zw0 + 5 - i * .4), (-9.6 - i * .4, zw0 - i), (9.6 + i * .4, zw0 - i)]; cut(h, xprism(wi(0), xf + 5, xr_ - 8, M['opi'])); bevel(h, .2, 1); p.append(h); p.append(strk([at3(xf + .1, y, z) for y, z in wi(.5) + wi(.5)[:1]], .3, D)); p.append(strk([at3(xf - 2.0, y, z) for y, z in wi(-.3) + wi(-.3)[:1]], .32, M['red']))
    gl = xprism(wi(.2), xf - 2.4, xf - 2.9, M['lens']); G = join('OpticGlass', [gl])
    # front plate details, lug, red emitter
    for s in (1, -1): p.append(xprism([(s * 16.0, zb + 1.5), (s * 16.0, zb + 9.4), (s * 14.2, zb + 9.4), (s * 14.2, zb + 1.5)][::s], xf + .12, xf - 1, K))
    p.append(xprism([(8, zb + 4), (8, zb + 9), (-8, zb + 9), (-8, zb + 4)], xf + .25, xf - 1, D)); p.append(bevel(xprism([(9.4, 37), (9.4, zb + 1.8), (8, zb + 2.8), (-8, zb + 2.8), (-9.4, zb + 1.8), (-9.4, 37)], xf + 9, xf - .5, D), .3, 1)); p.append(xprism([(7, zw0 - .2), (6, zw0 + 1.3), (-6, zw0 + 1.3), (-7, zw0 - .2)], xf - 5, xf - 11, M['red']))
    rb = cq([(910, 118.6), (948, 118.6), (951, 121), (951, 143), (911, 145)], 16.6, 16.6, 1.0, S, r=1); p.append(rb); p.append(cq([(911, 116.4), (930, 117), (934, 119.6), (911, 120)], 13, 13, .4, D, r=.8))
    mt = [(17.8, zb), (18.4, 38.5), (18.4, 33.8), (15.4, 29.6), (11.0, 29.6), (11.0, 33.0), (13.6, 34.4), (13.0, 37.2), (-13.0, 37.2), (-13.6, 34.4), (-11.0, 33.0), (-11.0, 29.6), (-15.4, 29.6), (-18.4, 33.8), (-18.4, 38.5), (-17.8, zb)]; xm1 = Xn(953, 158, 18.4); p.append(bevel(xprism(mt, xf + 1.5, xm1, S), .4, 1)); p.append(xprism([(12, 36.6), (12, zb + 1), (-12, zb + 1), (-12, 36.6)], xf + 2.5, xm1 + 2, D))
    for s in (1, -1):
        q = R_(893.6, 142, Y); p += [yc(q[0], q[1], 4.6, s, Y - 2, Y + .7, D, 40), yc(q[0], q[1], 4.2, s, Y - 2, Y + 1.7, S2, 40), yc(q[0], q[1], 3.0, s, Y, Y + 1.8, S, 32), yc(q[0], q[1], 1.3, s, Y, Y + 1.9, K, 6)]; p += [plt(RP([(891, 123.6), (897.4, 123.6), (897.4, 126.6), (891, 127)], Y), s, Y, M['red'], .2), plt(RP([(879, 123), (880.6, 122.8), (880.6, 126.6), (879, 126.8)], Y), s, Y, K, .1), plt(RP([(904, 134), (905.6, 133.8), (905.6, 137), (904, 137.2)], Y), s, Y, K, .1)]
        Yb = 16.6; p += [plt(RP([(913, 122.4), (934, 121.6), (934, 140), (913, 141)], Yb), s, Yb, K, .25), plt(RP([(915.6, 124.6), (931, 124), (931, 137.6), (915.6, 138.6)], Yb), s, Yb + .2, S2, .2), Lz([(925.6, 124.4), (925.6, 138)], Yb + .4, s, K, .2)]; q = R_(942, 131.6, Yb); p += [yc(q[0], q[1], 2.7, s, Yb - 1, Yb + .3, S2, 28), yc(q[0], q[1], 1.9, s, Yb, Yb + .4, D, 24), yc(q[0], q[1], .9, s, Yb, Yb + .6, S2, 6)]
        p += [Lz([(872, 77), (872, 143)], Y - .1, s, E, .16), Lz([(902.4, 81), (910.6, 118)], Y - .1, s, E, .14), Lz([(870, 146.6), (950, 143.6)], 18.4, s, E, .18), Lz([(873, 161), (918, 160), (944, 157)], 18.4, s, D, .2), Lz([(913, 145), (917, 160)], 18.4, s, D, .24), Lz([(938.6, 144), (943.6, 158)], 18.4, s, D, .24)]
    return J('Optic', [x for x in p if x]), G
def build_module():                                                                       # side computer: octagon plug, turret wheel, teal screen
    G, S, S2, D, K, E = M['mod'], M['stl'], M['sil'], M['dk'], M['blk'], M['edg']; p = []; Y = 13.0; b = cq([(698, 414), (734, 404), (770, 396), (770, 437), (777, 447), (790, 455), (802, 470), (802, 523), (718, 549), (717, 482), (707, 468), (700, 461), (697, 440)], Y, Y, .9, G, r=1.5); p.append(b); p.append(cq([(700, 440), (720, 470), (724, 548), (711, 548), (706, 470)], 10.5, 10.5, 1, D, r=1)); p.append(cq([(690, 398), (762, 384), (766, 402), (694, 418)], 7.5, 7.5, .5, D, r=1))
    xf = Xn(697, 440, Y); q = CAM.at_y(675, 512, 0); zn = q[1]; oc = lambda r: [((r - (.9 if r > 13 else 0) * (1 - abs(math.cos(5 * t)) ** .6) * 1.6) * math.cos(t), zn + (r - (.9 if r > 13 else 0) * (1 - abs(math.cos(5 * t)) ** .6) * 1.6) * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(60)]]; x0 = q[0]; print('PLUG', round(x0, 1), round(xf, 1), round(zn, 1)); p.append(bevel(rloft([(x0 + 1.2, oc(13.6)), (x0 - .4, oc(15.2)), (x0 - 8, oc(15.2)), (x0 - 9.4, oc(13.6)), (x0 - 10, oc(12)), (x0 - 18, oc(12)), (x0 - 19, oc(10.6)), (x0 - 24, oc(10.6))], M['plg']), .5, 1))
    p += [lx(0, zn, [(x0 + 2.4, 0), (x0 + 2.4, 7.6), (x0 + .8, 8.6), (x0 - 1, 8.8), (x0 - 1, 0)], G, 40), lx(0, zn, [(x0 + 4.4, 0), (x0 + 4.4, 4.4), (x0 + 3.6, 5.4), (x0 + 1, 5.6), (x0 + 1, 0)], S, 32)]
    for s in (1, -1):
        q = R_(746, 449, Y); p += [yc(q[0], q[1], 13.8, s, Y - 1, Y + .8, D, 64), yc(q[0], q[1], 13.2, s, Y - 1, Y + 3.6, S, 64), yc(q[0], q[1], 9.6, s, Y, Y + 3.7, K, 48), yc(q[0], q[1], 9.0, s, Y, Y + 4.4, S, 48), yc(q[0], q[1], 4.2, s, Y, Y + 4.5, S2, 32), yc(q[0], q[1], 3.5, s, Y, Y + 4.55, K, 28), yc(q[0], q[1], 2.4, s, Y, Y + 4.6, M['tl2'], 20)]; q = R_(717, 426, Y); p.append(yc(q[0], q[1], 2.6, s, Y - 1, Y + .08, K, 28)); p.append(cq([(740, 406), (753, 404), (755, 412), (741, 415)], Y + 2, 1.4, .3, S2, r=.8, y=s * (Y + .8)))
        p += [plt(RP([(725.6, 495), (784.6, 478.6), (784.6, 523.6), (725.6, 541)], Y), s, Y, K, .3), Lz([(725.6, 541), (784.6, 523.6)], Y + .3, s, E, .2)]
        for k in range(6): p.append(cq([(788, 483.6 + 7 * k), (798, 480 + 7 * k), (798, 482.4 + 7 * k), (788, 486 + 7 * k)], Y + .7, .6, .15, S2, r=.4, y=s * (Y + .2)))
        p += [Lz([(717, 483), (718, 548), (802, 523)], Y - .1, s, E, .16), Lz([(770, 398), (770, 437), (777, 447), (790, 455), (802, 470)], Y - .1, s, E, .18)]
    for u, v in ((723, 549), (738, 545), (752, 540.6), (764, 537), (775.6, 533), (786, 530), (795, 527)): p.append(cq([(u - 4.6, v - 5), (u + 4, v - 7), (u + 4, v + 4), (u + 2, v + 6), (u - 3, v + 7), (u - 4.6, v + 5)], 10.4, 10.4, .6, D, r=1))
    # ribbed hose from the sleeve band to the plug
    pt = [at_px(u, v, y) for u, v, y in ((673, 296, 25.6), (672, 312, 25.6), (667, 345, 22), (658, 380, 17), (649, 415, 12), (641, 447, 7), (638, 474, 3.4), (643, 496, 1), (654, 508, 0), (668, 512, 0))]; P_ = []
    for i in range(len(pt) - 1):
        a, b, c, d = pt[max(0, i - 1)], pt[i], pt[i + 1], pt[min(len(pt) - 1, i + 2)]
        for k in range(8): t = k / 8; P_.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    P_.append(pt[-1]); p.append(strk(P_, 2.5, D)); ln = 0; nx = 0
    for a, b in zip(P_, P_[1:]):
        L = (b - a).length; d = (b - a) / L
        while nx < ln + L: c = a + d * (nx - ln); p.append(lathe3(c - d * .72, c + d * .72, [(0, 2.5), (.25, 2.95), (.75, 2.95), (1, 2.5)], M['hos'], 16)); nx += 1.55
        ln += L
    return J('Module', [x for x in p if x])
def build_glow():
    A, B, W = M['amb'], M['tel'], M['tl2']; p = []; Yg = YF + .25; Ym = 13.3
    for s in (1, -1):
        p += [plt(RP([(884, 323), (889, 322), (891, 342), (884, 343)], Yg), s, Yg, M['yel'], .2), plt(RP([(890.6, 324), (916, 335), (891.6, 339.6)], Yg), s, Yg, A, .2), plt(RP([(890, 321.6), (915, 318.6), (915, 320), (890, 323)], Yg), s, Yg, M['hot'], .2)]
        p.append(plt(RP([(727, 497), (783, 481), (783, 522), (727, 538.6)], Ym), s, Ym, B, .15)); f = lambda u, v: (727 + u, 497 + v - u * .286); Y2 = Ym + .15
        for u0, u1, v0, h in ((2, 15, 3, 5), (18, 21, 5.4, 1.4), (2, 5, 34, 2), (22, 24, 35, 1.4), (32, 33.4, 32, 4)): p.append(plt(RP([f(u0, v0), f(u1, v0), f(u1, v0 + h), f(u0, v0 + h)], Y2), s, Y2, W, .12))
        for t_, u0, u1, v0, z_ in (('CORE', 22, 34, 8, 4.4), ('1000', 38, 53, 7.6, 5.2), ('88', 44, 53, 14.6, 4.6), ('07', 44, 53, 21.6, 4.6), ('ENERGY', 2, 21, 16.4, 4.6), ('THERMAL', 2, 30, 23.6, 4.6), ('VENT', 2, 13, 30.6, 4.6), ('0.7', 7, 14, 37, 3.6), ('ARMED', 38, 53, 37, 3.8)): p.append(tx(t_, f(u0, v0), f(u1, v0), Y2, s, W, z_))
    return J('PlasmaGauge', p)
def build_frame():
    F_, D, K, S, S2, E = M['frm'], M['dk'], M['blk'], M['stl'], M['sil'], M['fre']; p = []; Y = YF; f = cq([(822, 372), (834, 345), (850, 318), (868, 306), (1018, 284), (1024, 298), (1052, 296), (1052, 324), (1040, 342), (1033, 358), (1030, 372), (1030, 396), (985, 410), (950, 400), (934, 384), (915, 378), (830, 393)], Y, Y, 2.4, F_, r=2); p.append(f); T = tree(f)
    p.append(cq([(868, 306), (1016, 284.4), (1020, 292), (868, 316)], Y + 1.6, Y + 1.6, .8, F_, r=1)); p.append(cq([(1050, 277), (1060, 279), (1065, 286), (1064, 322), (1050, 326)], Y + 1, Y + 1, 1.0, F_, r=2))
    for s in (1, -1):
        gp = [(880, 313.6), (939, 305), (939.6, 336), (920.6, 347.6), (877, 355.4), (878, 330)]; p.append(plt(RP(gp, Y), s, Y - .1, K, .3)); g2 = [(882.6, 316), (937, 308), (937.4, 334.6), (919.6, 345), (880, 352.4), (881, 331)]; p.append(plt(RP(g2, Y), s, Y + .05, M['gau'], .16)); p += [Lz(gp + gp[:1], Y + .1, s, D, .3), Lz([(877, 355.6), (920.6, 348), (939.6, 336.4)], Y + .1, s, E, .22)]
        for k in range(18): u = 884 + 2.9 * k; p.append(Lz([(u, 319.4 - .147 * (u - 884)), (u + .1, 317.0 - .147 * (u - 884))], Y + .26, s, M['wht'], .16))
        for k in range(8): p += [Lz([(934.6, 312 + 2.9 * k), (936.4, 311.7 + 2.9 * k)], Y + .26, s, M['wht'], .16), Lz([(880.6 - .1 * k, 322 + 3.4 * k), (882.2 - .1 * k, 321.8 + 3.4 * k)], Y + .26, s, M['wht'], .16)]
        for k in range(12): u = 885 + 2.8 * k; p.append(Lz([(u, 347.4 - .17 * (u - 885)), (u, 345.2 - .17 * (u - 885))], Y + .26, s, M['wht'], .16))
        for u, v, r in ((865, 337, 5.0),): q = R_(u, v, Y); p += [yc(q[0], q[1], r, s, Y - 1, Y + .3, D, 40), yc(q[0], q[1], r - .7, s, Y - 1, Y + 1.0, S, 40), yc(q[0], q[1], r - 1.5, s, Y - 1, Y + 1.1, F_, 36)]
        q = R_(931.6, 355, Y); p += [yc(q[0], q[1], 1.8, s, Y - 1, Y + .3, S2, 28), yc(q[0], q[1], 1.35, s, Y, Y + .35, K, 24), yc(q[0], q[1], .8, s, Y, Y + .4, S2, 6)]
        # slide stop lever, ribbed latch, rear button
        p.append(plt(RP([(945, 309), (953, 302), (1018, 292), (1026, 300), (1026, 311), (1000, 317), (962, 339), (950, 339), (945, 330)], Y), s, Y - .05, K, .3)); lv = cq([(953, 306), (960, 303), (1016, 294.6), (1021, 301), (1028, 308), (1027, 312), (1001, 315), (986, 323), (963, 335), (955, 334)], Y + 4.2, 2.6, 1.0, S2, r=1.2, y=s * (Y + 1.6)); p.append(lv); p.append(cq([(982, 308), (1018, 300), (1028, 308), (1027, 312.6), (1001, 315)], Y + 6.6, 1.6, .7, S2, r=1, y=s * (Y + 4.6)))
        for k in range(4): p.append(Lz([(986 + 2.4 * k, 307.6 + 1.7 * k), (1019 + 2.2 * k, 301.6 + 2.0 * k)], Y + 6.6, s, D, .22))
        p.append(Lz([(956, 306), (961, 303.4), (1016, 295)], Y + 4.1, s, M['edg'], .2)); p.append(cq([(1022, 284), (1049, 278), (1051, 281), (1051, 297), (1025, 302), (1022, 296)], Y + 1.4, 1.4, .4, K, r=1, y=s * Y))
        for k in range(3): a, b = at_px(1026, 287.6 + 5 * k, Y + 1.4), at_px(1050, 282.6 + 5 * k, Y + 1.4); p.append(lathe3(mir(a, s), mir(b, s), [(0, 1.0), (.06, 1.5), (.94, 1.5), (1, 1.0)], S2, 16))
        q = R_(1058.6, 300, Y + 1); p += [yc(q[0], q[1], 5.6, s, Y, Y + 1.3, D, 44), yc(q[0], q[1], 5.1, s, Y, Y + 3.0, F_, 44), yc(q[0], q[1], 4.5, s, Y, Y + 3.3, S, 40), yc(q[0], q[1], 4.0, s, Y, Y + 3.36, F_, 40)]
        p += [Lz([(824, 371), (836, 345), (852, 318), (868, 307)], Y - .4, s, E, .18), Lz([(832, 392), (914, 377.6)], Y - 1.4, s, E, .14)]; p += [x for x in dash(T, [((973, 357.6), (1032, 345), 13), ((976, 367), (1029.6, 355), 12), ((978.6, 376.6), (1026.6, 365), 11), ((981, 386), (1024, 375.4), 10), ((984, 395.4), (1021, 386), 8)], s, K, 1, 4.6, .55) if x]
    return J('Frame', [x for x in p if x])
GF0 = [(926, 352), (908, 386), (900, 416), (894, 444), (886, 468), (875, 488), (882, 504), (900, 511), (909, 521), (911, 545), (913, 562), (921, 577), (924, 600), (931, 616), (936, 636)]
GR0 = [(1036, 352), (1030, 376), (1029, 398), (1034, 421), (1040, 444), (1045, 462), (1049, 480), (1053, 500), (1057, 520), (1061, 545), (1063, 565), (1064.6, 582), (1065, 600), (1050, 616), (1032, 634)]
def build_grip():
    G, P2, K, E, C = M['grp'], M['gpn'], M['blk'], M['fre'], M['crb']; p = []; GF, GR = crom(GF0, 2), crom(GR0, 2); n = len(GF); hw = lambda t: 21.7 - 4.4 * min(1, t * 2.4) - 1.0 * t; g = sell([((*GF[i], -1.0), (*GR[i], 1.0), hw(i / (n - 1)), 2.7) for i in range(n)], G, 56); p.append(g); T = tree(g); print('GRIP ok')
    A = [(984, 428), (985, 414), (990, 406), (1002, 402), (1024, 398), (1029, 401), (1035, 425), (1043, 456), (1050, 487), (1056, 518), (1061, 548), (1064, 580), (1064, 600), (1053, 614), (1042, 628), (1038, 622), (1034, 590), (1029, 564), (1023, 557), (1006, 560), (1001, 540), (996, 505), (990, 465)]
    for s in (1, -1):
        a = pad(T, A, .9, s, P2, .975); p.append(a); T2 = tree(a) if s > 0 else T2
        rows = []
        for k in range(26):
            v0 = 431 + 7.2 * k; ul = 988 + (v0 - 428) * .126 if v0 < 552 else 1032 + (v0 - 560) * .12; ur = 1033 + (v0 - 425) * .262 if v0 < 520 else 1055 + (v0 - 520) * .10; ur = min(ur, 1061); c = max(2, int((ur - ul - 5) / 4.3)); ur2 = min(ur, 1062 - max(0, v0 - 600) * 1.0)
            if v0 < 618: rows.append(((ul + 3, v0), (ur2 - 3, v0 - (ur2 - ul) * .10), c))
        p += dash(T2, rows, s, K, 1, 3.8, .55); p += [lnC(T, A + A[:1], s, K, .4, .05, 6), lnC(T2, [(986, 428), (1034, 419)], s, K, .3, .05, 5)]
        h, nn = hit(T2, 1010, 412); yq = h.y / at3(0, 1, 0).y; p.append(tx('EMBER', (993, 420.6), (1024, 414), yq + .5, s, M['wht'], 9.6)); h, nn = hit(T2, 1049, 588); yq = h.y / at3(0, 1, 0).y; p += comp(1049, 587, 9, yq + .35, s, M['wht'], P2)
        p += [lnC(T, L, s, E, .2, .05, 5) for L in ([(982, 428), (966, 431), (955, 438), (946, 455), (936, 476), (926, 490)],)]; p.append(ddots(T, [(u, v, .55) for u, v in ((936, 529), (916, 537), (925, 548), (945, 532), (938, 541), (955, 541), (965, 529), (958, 524), (971, 585), (975, 592), (983, 589), (988, 583), (993, 595), (999, 583), (978, 597), (966, 591))], s, E))
    p.append(cq([(1028, 642), (1052, 624), (1053, 649), (1036, 667), (1030, 666)], 11, 11, 1.2, M['stl'], r=1.5)); tl = cq([(1050, 622), (1064, 601), (1074, 606), (1080, 618), (1079, 623), (1057, 649), (1051, 649)], 12.6, 12.6, 1.8, C, r=2); p.append(tl); TT = tree(tl)
    for s in (1, -1): p.append(studs(TT, [(1055, 624), (1066, 608), (1078, 619), (1057, 645)], s, M['cr2'], 5.0, .8, .3, .6))
    return J('Grip', [x for x in p if x])
def build_mag():
    C, D = M['crb'], M['dk']; p = []; B_ = [((937, 627), (1019, 621), 15.6), ((935, 640), (1025, 630), 16.4), ((934, 656), (1029, 652), 16.8), ((933, 674), (1030, 672), 16.4), ((935, 688), (1023, 687), 14.6), ((945, 700), (1006, 699), 10.6), ((956, 706), (988, 706), 6)]; b = sell([((*a, 0), (*c, 0), h, 2.8) for a, c, h in B_], C, 56); p.append(b); T = tree(b)
    for s in (1, -1): p.append(studs(T, [(940, 648), (985, 648), (1020, 628), (1027, 660), (1026, 676), (1014, 690), (985, 700), (955, 698), (940, 686)], s, M['cr2'], 5.6, .95, .34, .62)); p.append(lnC(T, [(940, 636), (946, 641), (960, 644), (982, 644), (985, 640), (984, 634.6), (1000, 632), (1019, 624)], s, M['fre'], .22, .05, 4))
    p.append(cq([(976, 500), (1030, 490), (1028, 632), (972, 638)], 8, 8, 1.5, D, r=2)); return J('Mag', [x for x in p if x])
def tint_():
    K_ = [(0, '#76736c'), (.36, '#78736a'), (.47, '#87755c'), (.55, '#7d6656'), (.61, '#625860'), (.68, '#565a69'), (.78, '#62656a'), (1, '#6d6b66')]; h = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]; o = []
    for k in range(20):
        t = k / 19; a, b = next((a, b) for a, b in zip(K_, K_[1:]) if a[0] <= t <= b[0]); f = (t - a[0]) / (b[0] - a[0]); o.append('#' + ''.join('%02x' % int(x + (y - x) * f) for x, y in zip(h(a[1]), h(b[1]))))
    return o
TINT = tint_()
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('tdg_' + n, a, b, **{**dict(metal=.55, rough=.46, wear='#cfccc4', edge=1.2, scratch=.6, dirt=.9, patch=.3, pits=.2, rust=.0), **k}, seed=sd)
    dk = lambda h, f: '#' + ''.join('%02x' % int(int(h[i:i + 2], 16) * f) for i in (1, 3, 5))
    for i, c in enumerate(TINT): M['tn%d' % i] = W_('tn%d' % i, c, dk(c, .86), 90100, metal=.65, rough=.38, edge=.8)
    M['tub'] = W_('tub', '#8d8b89', '#7a7775', 90120, metal=.75, rough=.34, edge=1.0, scratch=.3); M['bez'] = W_('bez', '#5b5f67', '#4a4d54', 90121, metal=.7, rough=.36, edge=1.2, scratch=.15, patch=.05, pits=0); M['bzl'] = W_('bzl', '#6f6a62', '#5d5952', 90122, metal=.7, rough=.36); M['stl'] = W_('stl', '#77756f', '#67655f', 90123); M['sil'] = W_('sil', '#918f89', '#7e7c76', 90124, metal=.65, rough=.34); M['bkl'] = W_('bkl', '#b4b2ab', '#a09e97', 90125, metal=.65, rough=.34, edge=1.6); M['shr'] = W_('shr', '#7c7a74', '#6b6963', 90126, metal=.6, rough=.42, edge=1.5); M['shi'] = W_('shi', '#2c2b2a', '#222120', 90127, rough=.6, edge=.3); M['opt'] = W_('opt', '#76746d', '#67655e', 90128, metal=.5, rough=.48, edge=1.3); M['opi'] = W_('opi', '#2a4035', '#22362c', 90129, metal=.3, rough=.5, edge=.2)
    M['cap'] = W_('cap', '#98968f', '#86847d', 90130, metal=.6, rough=.38); M['sld'] = W_('sld', '#42413d', '#373632', 90131, metal=.35, rough=.5, wear='#a5a29a', edge=1.0); M['mth'] = W_('mth', '#33353a', '#292b2f', 90132, metal=.5, rough=.45); M['frm'] = W_('frm', '#43423e', '#383733', 90133, metal=.05, rough=.66, wear='#77746c', edge=.7, scratch=.3); M['fre'] = W_('fre', '#74726c', '#66645e', 90134, metal=.1, rough=.5, edge=.2); M['grp'] = W_('grp', '#2f2f2f', '#262626', 90135, metal=.0, rough=.72, wear='#55534f', edge=.4, scratch=.2, dirt=.6); M['gpn'] = W_('gpn', '#3b3a37', '#31302d', 90136, metal=.0, rough=.7, wear='#5e5c56', edge=.4, scratch=.2)
    M['crb'] = W_('crb', '#1f1f20', '#181819', 90137, metal=.1, rough=.5, edge=0, scratch=0, patch=0, dirt=.2); M['cr2'] = W_('cr2', '#3c3c3b', '#323231', 90138, metal=.1, rough=.5, edge=0, scratch=0, patch=0, dirt=.2); M['web'] = W_('web', '#383733', '#2d2c29', 90139, metal=.0, rough=.8, edge=.3, scratch=.1); M['wb2'] = W_('wb2', '#65635c', '#55534d', 90140, metal=.0, rough=.75, edge=.2, scratch=.1); M['mod'] = W_('mod', '#3c4247', '#31363a', 90141, metal=.3, rough=.5, edge=1.2); M['plg'] = W_('plg', '#3f3f40', '#323233', 90150, metal=.6, rough=.4, edge=1.6); M['hos'] = W_('hos', '#3a3937', '#2e2d2b', 90142, metal=.4, rough=.42, edge=1.0)
    M['dk'] = W_('dk', '#262625', '#1d1d1c', 90143, metal=.3, rough=.55, wear='#75736c', edge=.6); M['blk'] = W_('blk', '#0d0d0d', '#080808', 90144, metal=.1, rough=.8, edge=.1, scratch=.1, dirt=.1); M['edg'] = W_('edg', '#bab8b1', '#a8a69f', 90145, metal=.5, rough=.36, edge=.2, scratch=.2, dirt=.2); M['wht'] = W_('wht', '#b9b7b0', '#a9a7a0', 90146, metal=.0, rough=.6, edge=0, scratch=.4, dirt=.3, patch=0); M['brs'] = W_('brs', '#8a7350', '#74603f', 90147, metal=.7, rough=.36); M['gau'] = W_('gau', '#2b2a28', '#232220', 90148, metal=.1, rough=.45, edge=.1)
    M['red'] = simple('tdg_red', '#b83018', rough=.4); M['hte'] = simple('tdg_hte', '#c06038', rough=.4); M['hot'] = simple('tdg_hot', '#ff5a16', rough=.6); M['ht3'] = simple('tdg_ht3', '#e0481a', rough=.6); M['ht2'] = simple('tdg_ht2', '#a81c06', rough=.6); M['lav'] = simple('tdg_lav', '#a0605a', rough=.6); M['amb'] = simple('tdg_amb', '#ff9a20', rough=.6); M['yel'] = simple('tdg_yel', '#ffc832', rough=.6); M['tel'] = simple('tdg_tel', '#0f6f76', rough=.6); M['tl2'] = simple('tdg_tl2', '#4fe6e8', rough=.6); M['lens'] = simple('tdg_lens', '#0a1512', rough=.05); M['chp'] = M['gye'] = M['edg']; M['gd2'] = M['gy2'] = M['st2'] = M['stl']; M['pin'] = M['dk']; M['blk2'] = M['blk']; M['tan'] = M['frm']; M['knu'] = M['stl']
    O = {}
    for n, f in (('Supp', build_supp), ('PlasmaCore', build_core), ('Slide', build_slide), ('Shroud', build_shroud), ('Module', build_module), ('PlasmaGauge', build_glow), ('Frame', build_frame), ('Grip', build_grip), ('Mag', build_mag)): O[n] = f(); O[n].name = n; print('PART', n, len(O[n].data.polygons), flush=True)
    O['Optic'], O['OpticGlass'] = build_optic(); O['Optic'].name = 'Optic'; O['OpticGlass'].name = 'OpticGlass'; D, S, E = M['dk'], M['stl'], M['edg']; Yt = 7.2
    tr = [cq([(889, 376), (916, 372), (911, 396), (905, 425), (900, 455), (895, 478), (889, 485), (888, 470), (891, 440), (892, 415)], Yt, Yt, 1.0, D, r=1)]
    for s in (1, -1): tr.append(cq([(893, 379), (913, 376), (908, 398), (903, 426), (898, 456), (894, 476), (893, 440), (894, 415)], Yt + .7, .7, .3, S, r=1, y=s * Yt)); tr += [yc(*R_(u, v, Yt + .7), 1.4, s, Yt, Yt + .9, M['blk'], 20) for u, v in ((898, 384), (902, 405))]
    for k in range(9): v = 423 + 6.2 * k; u = 890.8 - max(0, v - 440) * .05; a = at_px(u, v, Yt - .9); tr.append(strk([a, mir(a, -1)], .95, M['frm']))
    O['Trigger'] = J('Trigger', tr); O['Trigger'].name = 'Trigger'
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(xat(px, py, y), 1), round(zp(px, py, y), 1)); pr('GRIP', 990, 480); pr('TRIG', 890, 440); pr('FORE', 560, 330); tri_report(O)
    return finish(O, '1000DEG', {}, {'Trigger': P3(*R_(900, 380, 0)), 'Mag': P3(*R_(980, 640, 0))})
_nrm0 = normals
def normals(o, *a, **k): n = o.name.split('.')[0]; return _nrm0(o, 40) if n in ('Supp', 'Grip', 'Mag', 'Module', 'PlasmaCore') else _nrm0(o, 34) if n == 'Slide' else _nrm0(o, 28) if n in ('Frame', 'Shroud') else _nrm0(o, *a, **k)
