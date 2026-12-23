# LITTLE MAN compact coil SMG (game id ltm, build id ltx). Traced through the solved photo camera (refcam/ltx_vp.py) on Rare Grade/Little Man.jpg. Lettering and marks are our own.
# Moving: Trigger. GlowCyan = energy cell + LEDs, OpticGlass = holo pane.
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'ltx_vp.py'\""))
def _grab(fn, *names):
    t = open(os.path.join(_d, fn), encoding='utf8').read().split('\n')
    for n in names:
        i = next(k for k, l in enumerate(t) if l.startswith('def ' + n + '(')); j = i + 1
        while j < len(t) and t[j].startswith((' ', '\t')): j += 1
        exec('\n'.join(t[i:j]), globals())
_grab('ptx_parts.py', 'st', 'solid', 'soft', 'ibox'); _grab('vgx_parts.py', 'tryf'); _grab('dbx_parts.py', 'brush')
YF, YS, YH, YB, YM, YG = 15.7, 15.0, 21.5, 20.5, 26.0, 15.7                                 # half widths: frame, stock, hood, receiver block, side module, foregrip
AM, AB = 19.6, 20.4; GLW = []; GPN = []; CZ = 0.0                                          # octagon apothems: muzzle, barrel jacket
def mv(L, y0, y1): return [tuple(CAM.proj(a, y1, b))[:2] for u, v in L for a, b in [CAM.at_y(u, v, y0)]]      # px traced on plane y0 -> the same (x, z) seen on plane y1
def octs(a): t = a * math.tan(math.pi / 8); return [(t, a), (a, t), (a, -t), (t, -a), (-t, -a), (-a, -t), (-a, t), (-t, a)]
def fpt(u, v, ph, a):                                                                      # photo ray on the octagon facet with normal angle ph -> (x, t along the facet)
    p0 = _np.array(CAM.at_y(u, v, -40.)); p1 = _np.array(CAM.at_y(u, v, 40.)); c, s = math.cos(ph), math.sin(ph); f = lambda y, q: y * c + q[1] * s - a; k = f(-40, p0) / (f(-40, p0) - f(40, p1)); y = -40 + 80 * k; q = p0 + (p1 - p0) * k; return q[0], -y * s + q[1] * c
def fcut(o, P, ph, a, dep, m, flips=((1, 1),), rr=1):                                      # window cut square to a facet, repeated on the mirrored facets
    Q = [fpt(u, v, ph, a) for u, v in (cr(P, rr, .22) if rr else P)]; n = len(Q); c, s = math.cos(ph), math.sin(ph)
    for fy, fz in flips:
        V = [tuple(at3(x, fy * (r * c - t * s), fz * (r * s + t * c))) for r in (a - dep, a + 6) for x, t in Q]
        cut(o, fix_(mat(_mesh('fc', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m), m)))
def plan(L, m):                                                                            # stacked plan outlines: (z, x front, half width front, x shoulder, half width, x back)
    V = []; n = 6
    for z, xf, wf, xs, ws, xb in L: V += [tuple(at3(x, y, z)) for x, y in ((xf, -wf), (xf, wf), (xs, ws), (xb, ws), (xb, -ws), (xs, -ws))]
    return fix_(mat(_mesh('pln', V, [tuple(range(n))[::-1], tuple(range(n * (len(L) - 1), n * len(L)))] + [(n * k + i, n * k + (i + 1) % n, n * (k + 1) + (i + 1) % n, n * (k + 1) + i) for k in range(len(L) - 1) for i in range(n)], m), m))
def cap(u, v, Y, r, s, p, hexa=True):                                                      # flanged socket screw
    p += [disc(u, v, Y + .1, r * 1.28, 1.2, s, M['blk'], 36), disc(u, v, Y + .7, r, 1.8, s, M['gy2'], 36), disc(u, v, Y + .95, r * .62, 1.4, s, M['stl2'], 28), disc(u, v, Y + 1.05, r * .34, 1.2, s, M['blk'], 6 if hexa else 20)]
def seam(p, T, L, s, w=.42, hi=True):                                                      # engraved panel line with a worn bright lip
    addp(p, lnC(T, L, s, M['blk'], w, .0, 4))
    if hi: addp(p, lnC(T, [(u - .2, v + 1.9) for u, v in L], s, M['bed'], .17, .0, 5))
def weave(P, Y, s, m, n, sd):                                                              # broken-glass relief on a pocket floor
    R_ = random.Random(sd); out = []; Q = mx(P, Y); xs_ = [q[0] for q in Q]; zs_ = [q[1] for q in Q]
    def ins(x, z):
        c = False
        for (a, b), (c_, d) in zip(Q, Q[1:] + Q[:1]):
            if (b > z) != (d > z) and x < (c_ - a) * (z - b) / (d - b) + a: c = not c
        return c
    for _ in range(n * 12):
        if len(out) >= n: break
        x, z = R_.uniform(min(xs_), max(xs_)), R_.uniform(min(zs_), max(zs_)); a = R_.choice((.2, 1.1, 1.9, 2.7)) + R_.uniform(-.2, .2); k = R_.uniform(2.2, 5); e = (x + k * math.cos(a), z + k * math.sin(a))
        if ins(x, z) and ins(*e): out.append(mat(tube_path('wv', [at3(x, s * Y, z), at3(e[0], s * Y, e[1])], .42, m, 4), m))
    return out
UNF = ((1, 1), (-1, 1)); ALL4 = ((1, 1), (-1, 1), (1, -1), (-1, -1))
def build_barrel():
    G, K, D = M['gun'], M['blk'], M['gyd']; p = []; q8 = math.pi / 4
    xj = fpt(196, 292, q8, AB)[0]; xe = onc(463, 300, 22.6)[0]
    # muzzle: raked prongs, open bore, V notches on the side flats
    o = xprism(octs(AM), 0, xj - 1, G); cut(o, xprism(octs(AM - 2.4), 20, Xp(178, 340, AM), K)); t8 = AM * math.tan(math.pi / 8)
    xa, xb, xc = Xp(127, 340, AM), Xp(155, 340, AM), Xp(142.5, 358, AM); cut(o, yprism([(30, AM + 5), (.0, AM + .01), (xa, t8 + .3), (xb, t8), (xc, 0), (xb, -t8), (xa, -t8 - .3), (.0, -AM - .01), (30, -AM - 5)], -60, 60, D))
    fcut(o, [(185.5, 342), (188.6, 340.6), (191.6, 342), (192.6, 350), (191.6, 361), (188.6, 363), (185.6, 361), (184.6, 350)], 0, AM, 9, K, UNF, 0); p.append(bevel(o, .45, 2, 25)); T = tree(o)
    # jacket: octagon with rows of lightening windows
    b = xprism(octs(AB), xj, xe - 6, G)
    U1 = [(255, 286), (318, 278), (333, 289), (331, 299), (264.5, 307), (255, 298)]; U2 = [(354.5, 274.6), (413, 265.5), (425.6, 275.5), (425, 283.7), (413, 286.6), (363.6, 295), (354.5, 284.5)]
    N1 = [(290, 331), (298, 319), (374, 310.6), (382.6, 319), (374, 331), (298, 345)]; N2 = [(402, 312), (406, 305), (432, 300), (437, 307.7), (430.6, 321.7), (407, 326), (402, 319)]
    L1 = [(258, 379.6), (261, 370.5), (270.6, 365.5), (337, 355), (330.6, 367)]; L2 = [(356.6, 361.4), (370, 349), (430, 338), (423.5, 350)]
    T1 = [(223, 278), (235.5, 274.4), (306.6, 267), (303, 270.4)]; T2 = [(326, 264.4), (338, 260), (401, 253.4), (395, 257)]
    for P in (U1, U2): fcut(b, P, q8, AB, 7, K, UNF)
    for P in (N1, N2): fcut(b, P, 0, AB, 7, K, UNF)
    for P in (L1, L2): fcut(b, P, -q8, AB, 7, K, UNF)
    for P in (T1, T2): fcut(b, P, 2 * q8, AB, 6, K, ((1, 1), (1, -1)), 0)
    # chevron vents round the corners (upper pair mirrored below)
    for o_, a_, C in ((o, AM, [(155, 285), (168, 285), (214, 326), (238, 336.6), (224, 338.6), (207, 331), (172, 301)]), (b, AB, [(201, 284.6), (212, 287), (252, 317.6), (268, 330), (253, 333), (240, 321), (197, 289)])):
        t = a_ * math.tan(math.pi / 8); Q = []
        for u, v in C:
            x, h = fpt(u, v, q8, a_)
            if h < -t: x, z = fpt(u, v, 0, a_)
            else: z = a_ * math.sin(q8) + h * math.cos(q8)
            Q.append((x, z))
        for f in (1, -1): cut(o_, yprism([(x, f * z) for x, z in Q], -60, 60, K))
    p.append(bevel(b, .4, 2, 25)); p.append(lx(0, 0, [(-6, 0), (-6, 13.6), (xe - 10, 13.6), (xe - 10, 0)], D, 40)); cut(p[-1], lx(0, 0, [(0, 0), (0, 9), (-60, 9), (-60, 0)], K, 40))
    # round collar, grooves and the bright clamp ring
    e = lambda u, v, r: onc(u, v, r)[0]; x1, x2, x3, x4 = e(494, 297, 23.4), e(499.6, 297, 21.8), e(505, 297, 23.6), e(509.6, 297, 21.8); x5 = e(523.4, 297, 25)
    p.append(lx(0, 0, [(xe + 7, 12), (xe + 7, 20.2), (xe + 1, 22.8), (xe - 1, 23.4), (x1 + .5, 23.4), (x1, 22.9), (x1, 21), (x2, 21), (x2, 23), (x2 - .5, 23.6), (x3 + .5, 23.6), (x3, 23), (x3, 21), (x4, 21), (x4, 24.4), (x4 - .6, 25), (x5 + .6, 25), (x5, 24.4), (x5, 12)], G, 112))
    facemat(p[-1], lambda n, c: xinv(c.x) < x4 + .1 and xinv(c.x) > x5 - .1, M['sil2']); facemat(p[-1], lambda n, c: (c.y ** 2 + (c.z - at3(0, 0, 0).z) ** 2) ** .5 / abs(at3(0, 0, 1).z - at3(0, 0, 0).z) < 21.9 and xinv(c.x) < xe - 2, K)
    for s in (1, -1):
        L = [(482, 284), (488, 291), (486, 305), (478, 311), (471, 300), (482, 284)]; Tc = tree(p[-1]); addp(p, lnC(Tc, L, s, M['bed'], .22, .02, 3), lnC(Tc, [(474, 300), (480, 293), (484, 302), (477, 306)], s, M['bed'], .2, .02, 3), lnC(Tc, [(482, 287), (479, 300), (486, 297)], s, M['bed'], .2, .02, 3))
    return J('Barrel', p)
def xinv(q): a, b = at3(0, 0, 0).x, at3(1, 0, 0).x; return (q - a) / (b - a)
def build_cell():
    C, B, K = M['cop'], M['brs'], M['blk']; p = []; e = lambda u, v, r: onc(u, v, r)[0]; x5 = e(523.4, 297, 25); g0, g1 = e(546.6, 296, 19.4), e(611, 285, 18.2); c1 = e(636.6, 275, 19.6); xr = e(676, 270, 26)
    p.append(lx(0, 0, [(x5 + 2, 8), (x5 + 2, 20.6), (x5 - .4, 20.6), (x5 - 1, 21), (g0 + .6, 19.6), (g0, 19), (g0, 8)], C, 96)); p.append(lx(0, 0, [(g1 + .4, 8), (g1 + .4, 19), (g1 - .2, 19.6), (c1 + .5, 19.6), (c1, 19), (c1, 8)], C, 96))
    p.append(lx(0, 0, [(c1, 8), (c1, 20.2), (c1 - 1.6, 20.2), (c1 - 1.6, 18), (c1 - 3, 18), (c1 - 3, 19.4), (c1 - 12, 19.4), (c1 - 13, 18.4), (c1 - 18, 18.4), (c1 - 18, 8)], M['gyd'], 96)); p.append(lx(0, 0, [(xr + 1, 0), (xr + 1, 24), (xr - 4, 24), (xr - 4, 0)], K, 72))
    GLW.append(lx(0, 0, [(g0 + .4, 2), (g0 + .4, 17.4), (g0 - 1.4, 17.9), (g1 + 7, 17.9), (g1 + 2.4, 17.2), (g1 + .2, 15.6), (g1 + .2, 2)], M['cyn'], 72)); p.append(lx(0, 0, [(g1 + 3.4, 17.3), (g1 + 3.4, 18.6), (g1 - .2, 18.6), (g1 - .2, 17.3)], M['tea'], 72))
    # copper feed pipes round the cell: elbow, brass unions, rod, brass ferrule
    RP_ = 23.4
    for (u0, v0), (u1, v1) in (((541, 289), (661, 269.6)), ((536, 329), (649, 311)), ((520, 237.6), (614, 222))):
        x0, a = onc(u0, v0, RP_); x9 = onc(u1, v1, RP_)[0]
        for A in (a, math.pi - a):
            y, z = RP_ * math.cos(A), RP_ * math.sin(A); f = lambda q, r: at3(q, y * r, z * r); xm = x0 - 13
            n_ = 9; p.append(lathe3(f(x0 + 3.6, 1), f(x0 - 3.6, 1), [((1 - math.cos(math.pi * i / n_)) / 2 * .999 + .0005, max(.1, 3.55 * math.sin(math.pi * i / n_))) for i in range(n_ + 1)], C, 24)); p.append(lathe3(f(x0, .74), f(x0, 1.0), [(0, 3.3), (1, 3.3)], C, 24)); p.append(lathe3(f(x0, .80), f(x0, .86), [(0, 4.2), (.5, 4.4), (1, 4.2)], C, 24))
            p.append(lathe3(f(x0 - .5, 1), f(xm + 4.4, 1), [(0, 3.3), (1, 3.2)], C, 24)); p.append(lathe3(f(xm + 5, 1), f(xm - .6, 1), [(0, 2.9), (.05, 3.4), (.25, 3.4), (.3, 3.0), (.36, 3.0), (.41, 3.5), (.62, 3.5), (.67, 3.0), (.73, 3.0), (.78, 3.3), (.97, 3.3), (1, 2.9)], B, 28))
            xe = x9 + 14; p.append(lathe3(f(xm, 1), f(xe + 1, 1), [(0, 1.95), (1, 1.95)], C, 20)); p.append(lathe3(f(xe + 1, 1), f(x9 - 1, 1), [(0, 2.4), (.04, 3.2), (.16, 3.2), (.19, 2.8), (.23, 2.8), (.26, 3.5), (.36, 3.5), (.39, 3.0), (.43, 3.0), (.46, 3.5), (.55, 3.5), (.58, 3.2), (.9, 3.0), (.98, 2.2), (1, .6)], B, 28))
            p.append(lathe3(f(x9, 1), f(x9 - 14, 1), [(0, 1.6), (1, 1.6)], M['gyd'], 12))
    return J('Cell', p)
def build_receiver():
    B, K, D = M['blu'], M['blk'], M['gyd']; p = []
    xf, xb = onc(676.5, 262, 27)[0], Xp(812, 260, YB); z0 = Zp(690, 336, YB)
    o = xprism(sqr(YB, 27.5, z0 - 3, .5, 64), xf, xb, B); cut(o, lx(0, 0, [(xf + 9, 0), (xf + 9, 25.4), (xf - 9, 25.4), (xf - 9, 0)], K, 96)); p.append(bevel(o, .6, 2, 30)); T = tree(o)
    p.append(lx(0, 0, [(xf - 7, 10), (xf - 7, 25.3), (xf - 9.6, 25.3), (xf - 9.6, 10)], K, 72))
    # bridge housing over the cell with its arched mouth
    xh, xs_ = Xp(600, 206, 18), Xp(618, 206, YB + .5); za, zb = Zp(618, 206, YB), Zp(640, 229, YB); h = plan([(zb, xh, 17.6, xs_, YB + .6, xf - 4), (za + 1.4, xh, 18, xs_, YB + .6, xf - 4)], B); cut(h, lx(0, zb - 6.5, [(xh + 20, 0), (xh + 20, 17.6), (xf + 2, 17.6), (xf + 2, 0)], M['tea'], 72)); p.append(bevel(h, .6, 2, 25)); Th = tree(h)
    p.append(plan([(za, xh - 1.5, 16.6, xs_ - 1, YB - .8, Xp(745, 196, YB)), (za + 5.4, xh - 1.5, 16.6, xs_ - 1, YB - .8, Xp(745, 196, YB))], K))
    for s in (1, -1):
        for u, v in ((745, 211.6), (786, 206)): cap(u, v, YB + .1, 3.3, s, p)
        # pivot latch
        l = pl([(680, 241), (703, 238), (712, 241.6), (719, 249), (720, 260), (715, 271), (705, 277), (694, 276), (691, 262), (688, 256.4), (681, 257)], YB + 2.4, 2.6, .7, M['gy3'], s, 1); p.append(bevel(l, .3, 2, 25)); p.append(pl([(679, 238), (704, 235), (716, 239), (723, 250), (723, 264), (714, 278), (700, 281), (686, 276), (680, 262)], YB + .5, 1.4, .3, B, s, 1)); p += [disc(711.6, 257.4, YB + 2.9, 2.7, 1.6, s, D, 32), disc(711.6, 257.4, YB + 3.2, 1.9, 1.6, s, M['stl2'], 28), disc(711.6, 257.4, YB + 3.35, 1.0, 1.6, s, K, 6)]
        p.append(txr('SHOCK ORDER', (684, 209.4), (716, 205), YB + .15, s, M['wht'], 2.5)); p.append(txr('MCH SERIES 7-B', (684, 215.6), (709, 212.2), YB + .15, s, M['wht'], 1.7)); addp(p, lnC(T, [(677.4, 200), (677.6, 262)], s, K, .3, .0, 5), lnC(Th, [(624, 208), (674, 201)], s, M['bed'], .25, .0, 4), lnC(Th, [(604, 229), (640, 228), (674, 222)], s, M['bed'], .22, .0, 4))
        # side power module
        N = [(728, 237), (806, 227), (806, 311), (738, 325.6), (729, 322)]; m = cq(N, YM, 4.6, 1.9, B, r=1.2, y=s * (YM - 4.6)); Tm0 = tree(m); m = bevel(m, .4, 2, 25); p.append(m); Tm = tree(m)
        p.append(pl([(730, 239), (796, 230), (795, 240), (788, 247), (770, 248.6), (760, 257), (738, 262)], YM + .5, 1.2, .5, M['blw'], s, .8)); p.append(pl([(738, 270), (738, 264), (762, 259), (771, 251), (788, 249.6), (788, 262), (783, 269), (757, 274), (753, 269)], YM + .35, 1.0, .35, B, s, .8)); p.append(cq([(738, 276), (745.6, 274.6), (745.6, 289), (738, 290.6)], YM + .12, .4, .1, M['gyd'], r=.3, y=s * YM))
        addp(p, lnC(Tm, [(737, 262), (737.4, 312), (731, 321)], s, M['bed'], .2, .0, 4), lnC(Tm, [(739, 324), (744, 313.6), (803, 301.6)], s, M['bed'], .2, .0, 4), lnC(Tm, [(804, 229), (795, 246)], s, K, .25, .0, 4))
        for v in (249, 264, 279, 294): z = CAM.at_y(806, v, 22.6); p.append(lathe3(at3(z[0] + 1, s * 22.6, z[1]), at3(z[0] - 3.4, s * 22.6, z[1]), [(0, 1), (0, 2.8), (.8, 2.8), (1, 2.4), (1, 1)], M['gyd'], 20))
    return J('Receiver', p)
def build_hood():
    B, K = M['blu'], M['blk']; p = []; q = lambda u, v, w: CAM.at_y(u, v, -w); XE = Xp(742, 186, YH)
    a, b, c, d, e = q(540, 191, 18), q(558.4, 171.4, 16.4), q(567, 162, 15.6), q(604, 132.6, 11.6), q(641, 109, 7.4); sh = lambda u, v, w: CAM.at_y(u, v, w)[0]
    l = plan([(a[1], a[0], 18, sh(616, 200, YH), YH, XE), (a[1] + 1.6, a[0], 18, sh(616, 200, YH), YH + .1, XE), (b[1], b[0], 16.4, sh(628, 178, YH - 1.4), YH - 1.4, XE)], B); p.append(bevel(l, .6, 2, 20)); Tl = tree(l); p.append(plan([(b[1] - 1, b[0] - 1.6, 15.2, sh(630, 178, 19), YH - 3, XE), (c[1] + 1, c[0] - 1.6, 14.4, sh(632, 172, 19), YH - 3, XE)], K))
    XB = Xp(806, 170, YH); zt = e[1]
    u = plan([(c[1] - 1.6, c[0], 15.6, sh(630, 176, YH - .8), YH - .8, XB), (c[1] + 1.6, c[0] - .6, 15.4, sh(631, 169, YH - .9), YH - .9, XB), (d[1], d[0], 11.6, sh(642, 138, 17.8), 17.8, XB), (zt - 3, e[0] + 2, 8, e[0] - 6, 13.6, XB), (zt, e[0] - 5, 5.6, e[0] - 11, 9.4, XB)], B); W = [(623, 164), (634, 137), (639, 135.4), (742, 128.6), (748, 155)]; u = bevel(u, 1.6, 3, 16); T0 = tree(u)
    cut(u, yprism(tri(mx(cr(W, 1, .15), YH - 3)), 15.4, 40, M['tea'])); cut(u, yprism(tri(mx(cr(W, 1, .15), YH - 3)), -40, -15.4, M['tea'])); p.append(u)
    # apron dropping over the receiver, and the canopy tail
    ap_ = [(640, 170), (709, 160), (716, 164), (729, 196), (806, 184.6), (806, 146), (796, 126), (700, 134)]
    for s in (1, -1):
        g = cq([(640, 176), (640, 171.6), (709, 162), (717, 166), (729, 195.6), (806, 184.4), (806, 158), (800, 148), (752, 150), (748, 158), (690, 163)], YH + .9, 2.4, .7, B, r=1, y=s * (YH - 1.5)); g = bevel(g, .3, 2, 25); p.append(g); Tg = tree(g); addp(p, lnC(Tg, [(640, 175), (712, 165), (727, 194), (804, 183.4)], s, M['bed'], .3, .0, 4))
        yl = 16.2
        for L in ([(642, 143), (690, 138.6), (692, 148.6), (641, 153.6)], [(694.4, 138.2), (704, 137.4), (706, 147), (696, 148.2)], [(708, 137), (733, 134.4), (735, 145), (710, 146.8)]): GLW.append(cq(L, yl + .5, .6, .15, M['cyn'], r=.4, y=s * yl))
        for i in range(6): p.append(cq([(657 + i * 14.4, 158.6 - i * 1.6), (658.6 + i * 14.4, 158.4 - i * 1.6), (658.6 + i * 14.4, 154 - i * 1.6), (657 + i * 14.4, 154.2 - i * 1.6)], yl + 1.2, 1, .1, M['blh'], r=.1, y=s * yl))
        p.append(cq([(640, 156.4), (742, 146.6), (743, 149.6), (640, 159.6)], yl + 1.0, 1, .2, M['blu'], r=.2, y=s * yl)); GLW.append(cq([(652, 176.6), (681, 172.6), (681, 178), (652, 182)], YH - .2, .8, .2, M['cyn'], r=.5, y=s * (YH - .6)))
        rm = lnC(T0, W + W[:1], s, M['bed'], .3, .0, 4); addp(p, rm, lnC(Tl, [(544, 192), (612, 201), (640, 199), (738, 186.4)], s, M['bed'], .26, .0, 4), lnC(T0, [(770, 100), (790, 120), (803, 152), (806, 164)], s, K, .35, .0, 4))
    S_ = hs([(2, 69), (8, 68), (13.5, 63.5), (17.6, 56), (19.6, 46), (20.4, 36), (20.4, 10)]); t = solid([(790, 185), (806, 183), (807, 166), (812, 156), (822, 149), (838, 144.4), (915, 133.6), (908, 128), (897, 121), (880, 116), (840, 110), (790, 107), (760, 106), (760, 180)], 20.4, S_, B); cut(t, lx(0, 27, [(-330, 0), (-330, 17.2), (-460, 17.2), (-460, 0)], K, 64)); p.append(bevel(t, .6, 2, 25)); Tt = tree(t)
    # rear block with the ribbed release, both sides
    p.append(solid([(832, 104), (892, 101), (893, 110), (893, 122), (836, 128)], 14, hs([(9, 66), (13.6, 62), (14, 40)]), B)); 
    for s in (1, -1):
        p.append(pl([(834, 106), (866, 102.6), (873, 110), (871, 126), (842, 129.6), (837, 124)], 17.0, 3.4, 1, B, s, 1)); p.append(pl([(843, 110), (862, 107), (864, 122), (846, 124.4)], 17.5, 1.6, .4, M['gy2'], s, 1)); p += [pl([(844.6, 111 + i * 3.1), (861, 108.4 + i * 3.1), (861.2, 109.9 + i * 3.1), (844.8, 112.5 + i * 3.1)], 18.5, 1.4, .3, M['gy3'], s, .3) for i in range(4)]
        addp(p, lnC(Tt, [(836, 131), (872, 126.6), (873, 113)], s, K, .3, .0, 4), lnC(Tt, [(810, 163), (814, 156), (823, 150), (840, 145.6), (912, 134.8)], s, M['bed'], .28, .0, 3))
    return J('Hood', p)
def symx(a, b):                                                                            # far + near photo points of one symmetric feature -> (x, half width, z)
    f = lambda x: CAM.at_x(*a, x)[0] + CAM.at_x(*b, x)[0]; l, h = -430., -250.
    for _ in range(40):
        m = (l + h) / 2
        if f(m) < 0: l = m
        else: h = m
    n = CAM.at_x(*b, m); return m, n[0], n[1]
OPX = {}
def build_optic():
    F, K, D = M['blu'], M['blk'], M['gyd']; p = []; A, B_, C = symx((757, 23), (801, 24)), symx((754.6, 58), (813, 57.6)), symx((733, 91), (805, 96)); print('OPTIC', [tuple(round(float(k), 1) for k in q) for q in (A, B_, C)])
    x0 = A[0]; wt, zt, wm, zm, wb, zb = A[1], A[2], B_[1], B_[2], C[1], C[2]; wm = max(wm, wt + 3); xr = CAM.at_y(838, 56, wm)[0]; OPX.update(x=x0, z=(zt + zb) / 2 + 2)
    So = hs([(wt, zt), (wm + 1.6, zm), (wb, zb), (wb - 3, zb - 5)]); Si = hs([(wt - 2.6, zt + 6), (wt - 2.6, zt - .2), (wm - 1.4, zm), (wb - 3.4, zb + .6), (wb - 6, zb - 1.6)])
    h = xprism(So, x0 + 4, xr - 2, F); cut(h, xprism(Si, x0 + 20, xr - 20, K)); zz = lambda u, v: Zp(u, v, wm)
    cut(h, yprism([(x0 + 20, zt + 5), (x0, zt + 5), (x0, zt), (x0 - 2.4, zm), (x0 + 1.6, zb), (x0 + 1.6, zb - 8), (x0 + 20, zb - 8)], -60, 60, F)); xt = CAM.at_y(809, 24, wt)[0]; xl = CAM.at_y(829, 97, wb)[0]; cut(h, yprism([(xr - 30, zt + 5), (xt, zt + 5), (xt, zt), (xr, zm), (xl, zb + 1), (xl, zb - 8), (xr - 30, zb - 8)], -60, 60, F)); p.append(bevel(h, .5, 2, 25)); T = tree(h)
    w = xprism(hs([(wt - 3, zt - 1), (wm - 1.8, zm), (wb - 3.8, zb + 1), (wb - 6.4, zb - 1)]), x0 - 5, x0 - 5.8, M['lens']); GPN.append(w)
    fr = xprism(hs([(wt - 2.4, zt - .4), (wm - 1.2, zm), (wb - 3.2, zb + .8), (wb - 6, zb - 1.7)]), x0 - 3.6, x0 - 7.4, D); cut(fr, xprism(hs([(wt - 3.8, zt - 1.8), (wm - 2.8, zm), (wb - 5, zb + 1.4), (wb - 7, zb - .2)]), x0 + 10, x0 - 20, K)); p.append(fr)
    b = cq([(801, 102), (829, 99), (829, 128), (808, 130.6), (800, 116)], 21.4, 21.4, 1.2, F, r=1); p.append(bevel(b, .5, 2, 25)); p.append(cq([(772, 100), (800, 98), (806, 118), (800, 128), (780, 110)], 16, 16, 2, F, r=1))
    for s in (1, -1):
        for u, v in ((814, 119), (828, 117.6)): p.append(cq([(u - 1.4, v - 3), (u + 1.4, v - 3.2), (u + 1.4, v + 3), (u - 1.4, v + 3.2)], 21.5, .5, .1, K, r=.6, y=s * 21.2))
        GLW.append(mat(tube_path('ol', [at3(x0 - 2.6, s * (wt - 2.7), zt - .6), at3(x0 - 4, s * (wm - 1.7), zm), at3(x0 - 1.4, s * (wb - 3.7), zb + .8)], .34, M['cyn'], 6), M['cyn'])) if s < 0 else None
        addp(p, lnC(T, [(801, 26), (814, 57), (807, 90)], s, M['bed'], .3, .0, 3), lnC(T, [(835, 74), (834, 80)], s, K, .5, .0, 2), lnC(T, [(833, 85), (832, 92)], s, K, .5, .0, 2)); p.append(txr('MCH-R', (812, 95), (822, 93.6), wb - .6, s, M['wht'], 1.6))
    return J('Optic', p)
def build_tube():
    B, K, D, G = M['blu'], M['blk'], M['rail'], M['gyd']; p = []; Y = 18.6; ztp = Zp(964, 134, 0); z1 = Zp(840, 203, Y); xa, xb = Xp(760, 200, Y), Xp(1073, 160, Y)
    o = xprism(dome_(Y, ztp, z1, 15), xa, xb, B); PT = [(852, 171), (886, 165.6), (896, 167), (903, 177), (903, 190), (852, 200)]; pocket(o, cr(PT, 1, .2), Y, 7, K); p.append(bevel(o, .5, 2, 25)); T = tree(o)
    # clamp band and end cap
    for u0, u1, v in ((912, 932, 170), (1065, 1077, 150)): c = xprism(dome_(Y + 1.0, ztp + 1, z1 - 3, 15.4), Xp(u0, v, Y + 1), Xp(u1, v, Y + 1), D); p.append(bevel(c, .5, 2, 25))
    # brown slide rail and the dark channel under it
    r0, r1 = Zp(900, 199, Y), Zp(900, 211, Y); p.append(bevel(xprism([(Y - .4, r0 + 1.4), (Y - .4, r1), (-Y + .4, r1), (-Y + .4, r0 + 1.4)], xa, Xp(1076, 180, Y), D), .4, 1, 30)); p.append(xprism([(Y - 3, r1 + 1), (Y - 3, r1 - 9), (-Y + 3, r1 - 9), (-Y + 3, r1 + 1)], xa, Xp(1075, 185, Y), K))
    p.append(ibox(Xp(812, 150, 16), Xp(905, 140, 16), 16.4, Zp(850, 152, 16) - 1, Zp(850, 140, 16) + 2, G, .6))
    for s in (1, -1):
        addp(p, lnC(T, PT + PT[:1], s, M['bed'], .22, .0, 4), lnC(T, [(934, 184), (1064, 166)], s, K, .3, .0, 5), lnC(T, [(806, 201.6), (850, 196)], s, M['bed'], .25, .0, 5))
        for u in (1052, 1059): addp(p, lnC(T, [(u, 141), (u + 1.6, 146), (u + 1.8, 153)], s, K, .8, .0, 2))
        for L, a, r in (([(806, 249, 23), (832, 248, 24), (852, 238, 25), (867, 222, 25), (873, 204, 24), (868, 186, 21), (858, 177, 15)], 0, 2.75), ([(806, 264, 23), (838, 261, 25), (862, 249, 27), (880, 230, 27), (886, 208, 26), (881, 188, 22), (871, 176, 15)], 0, 2.75), ([(806, 279, 23), (846, 274, 25), (873, 262, 26), (893, 242, 26.4), (903, 216, 25.4), (898, 190, 22), (886, 174, 15)], 0, 2.75), ([(806, 294, 23), (838, 294, 23.6), (872, 291, 22), (900, 285, 19.6), (918, 281, 17)], 0, 2.75)):
            c = [(u, v, s * y) for u, v, y in L]; p.append(braid(c, r, M['cab'], M['cad']))
    return J('Tube', p)
def dome_(W, zt, zb, h, n=9, p=.72): return hs([(W * math.sin(math.pi / 2 * i / n) ** p, zt - h + h * math.cos(math.pi / 2 * i / n) ** p) for i in range(1, n + 1)] + [(W, zb)])
def braid(L, r, m, dk):                                                                    # cable of eight twisted copper strands over a dark core
    A = [at3(*(lambda q: (q[0], y, q[1]))(CAM.at_y(u, v, y))) for u, v, y in L]; A = [A[0] * 2 - A[1]] + A + [A[-1] * 2 - A[-2]]; C = []
    for i in range(1, len(A) - 2):
        a, b, c, d = A[i - 1:i + 3]
        for j in range(12 + (i == len(A) - 3)): t = j / 12; C.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    k = (at3(1, 0, 0) - at3(0, 0, 0)).length; out = [mat(tube_path('bc', C, r * .8, dk, 8), dk)]; N = None; D = 0; fr = []
    for i, c in enumerate(C):
        t = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); N = (t.orthogonal() if N is None else N - t * N.dot(t)).normalized(); D += (c - C[i - 1]).length / k if i else 0; fr.append((c, N.copy(), t.cross(N), D))
    for h in range(7): ph = 2 * math.pi * h / 7; out.append(mat(tube_path('bs', [c + (n * math.cos(ph + d * .34) + b * math.sin(ph + d * .34)) * r * .74 * k for c, n, b, d in fr], r * .36, m, 5), m))
    return join('brd', out)
def build_frame():
    B, K, D = M['blu'], M['blk'], M['gyd']; p = []
    # upper frame + stock in one slab, thumbhole at the back
    R = [(806, 225), (1077, 188.6), (1079, 157), (1120, 150), (1140, 134), (1151, 130), (1160, 135), (1177, 148.6), (1196, 145.6), (1193, 201), (1180, 233), (1177, 260), (1172, 330), (1169, 400), (1163, 444), (1158, 458), (1147, 464), (1144, 440), (1138, 420), (1062, 440), (1050, 420), (1036, 378), (1046, 348), (1056, 326), (1058, 306), (1053, 289), (1044, 282), (952, 302), (938, 320), (926, 330), (912, 348), (880, 362), (840, 356), (800, 360), (770, 367), (720, 378.6), (700, 388), (690, 400), (684, 416), (672, 408), (486, 365), (498, 357), (584, 343.4), (640, 355.4), (655, 354.6), (700, 344.6), (806, 321)]
    o = cq(R, YF, YF, 1.7, B, r=1.4)
    # thumb recess and the two stock windows
    pocket(o, [(976, 276), (980, 273), (1086, 252), (1094, 258), (1097, 276), (1088, 300), (1056, 330), (1030, 340), (1060, 305), (1050, 280), (978, 290)], YF - .8, 3.0, M['bl2']); H1 = [(1138, 150), (1150, 138.6), (1166, 151), (1166, 164), (1144, 168)]; H2 = [(1153, 251), (1171, 246.6), (1166, 312), (1156, 324), (1141, 301), (1142, 269)]
    for H in (H1, H2): pocket(o, cr(H, 1, .12), YF, 7, M['gy2'])
    pocket(o, [(911, 270), (932, 268), (938, 278), (934, 290), (912, 296), (806, 312), (806, 240), (930, 232), (934, 250)], YF, 2.2, M['bl2']); o = soft(o, .6, 28); p.append(o); T = tree(o)
    # lower bar and rounded diagonal strut
    Sx = [(738, 678), (750, 674), (800, 655), (826, 641.6), (840, 621), (925, 513), (936, 497), (1046, 370), (1066, 400), (1064, 446), (1040, 460), (1000, 498), (842, 653), (800, 670), (740, 689), (724, 690)]; k = cq(Sx, YF, YF, 4.6, B, r=1.4); p.append(soft(k, .8, 24)); Tk = tree(p[-1])
    # beak under the barrel: narrow point swelling into the frame
    n0 = lambda L: mv(L, 0, YF); f = plan_y([(368, 412.6, 1.4), (384, 405, 3.2), (420, 392, 7.4), (460, 376, 12), (500, 361, 15.2), (560, 352, 15.4)], [(368, 414.6), (384, 414), (420, 404), (460, 403), (500, 412), (560, 440)], B); p.append(soft(f, .8, 24)); Tf = tree(p[-1])
    for s in (1, -1):
        seam(p, T, [(486, 365), (580, 387), (672, 408), (683, 416)], s, .5); seam(p, T, [(905, 227), (980, 213), (1022, 233), (1030, 233), (1192, 203)], s, .55); seam(p, T, [(1058, 372), (1050, 384), (1054, 398), (1058, 404), (1116, 386), (1171, 324)], s, .55); addp(p, lnC(Tk, [(1000, 363), (1020, 365), (1040, 374), (1052, 390), (1058, 404)], s, K, .5, .0, 3))
        addp(p, lnC(T, [(674, 406), (690, 380), (704, 367), (760, 350), (900, 322), (938, 312), (960, 283), (976, 266), (990, 260), (1190, 221)], s, M['bed'], .2, .0, 5), lnC(T, [(586, 344), (640, 356), (655, 355.4), (700, 345.6), (804, 322)], s, M['bed'], .3, .0, 4), lnC(T, [(498, 358), (584, 344.4)], s, M['bed'], .34, .0, 4), lnC(T, [(808, 226), (1074, 190)], s, M['bed'], .28, .0, 5))
        addp(p, lnC(Tk, [(752, 675), (800, 656.4), (827, 643), (842, 622), (926, 514)], s, M['bed'], .3, .0, 4), lnC(Tk, [(840, 651), (1000, 494), (1040, 450), (1062, 425)], s, M['bed'], .2, .0, 5), lnC(T, [(1062, 420), (1120, 400), (1136, 404), (1144, 420), (1147, 444), (1144, 463)], s, K, .34, .0, 3))
        for u, v, r in ((963, 233.6, 2.7), (1001, 243, 2.5)): cap(u, v, YF, r, s, p)
        cap(1032, 214, YF, 4.0, s, p, False)
        for u, v in ((623, 367), (676, 381.6), (696.6, 355)): p += [disc(u, v, YF + .1, 1.6, 1, s, M['gy2'], 20), disc(u, v, YF + .2, 1.0, 1, s, K, 16)]
        p.append(disc(1062, 390, YF + .1, 1.4, 1, s, M['gy2'], 18)); p.append(cq([(978, 279), (1024, 270), (1024, 274.6), (978, 284)], YF - 2.2, .6, .1, K, r=.5, y=s * (YF - 3))); GLW.append(cq([(1022, 269.4), (1038, 266), (1038, 270.6), (1022, 274)], YF - 1.2, .9, .2, M['cyn'], r=.6, y=s * (YF - 2.4)))
        a = CAM.at_y(912, 282, 17); b = CAM.at_y(934, 277, 17); p.append(lathe3(at3(a[0], s * 14.6, a[1]), at3(b[0], s * 13, b[1]), [(0, 3.3), (0, 4.6), (.8, 4.6), (1, 2.4), (1, .3)], B, 28))
        p.append(txr('MACHINO SMG-7', (522, 362), (565, 354), YF + .15, s, M['wht'], 3.4)); p.append(txr('LITTLE MAN 04', (889, 571), (921, 533), YF + .12, s, M['wht'], 2.4))
        for i in range(3): p.append(txr('0110 1101 0011', (853, 357 + i * 3.2), (890, 349.6 + i * 3.2), YF + .12, s, M['wht'], 1.5))
        for q in [_np.array(H1), _np.array(H2)]: addp(p, lnC(T, [tuple(z) for z in q] + [tuple(q[0])], s, M['bed'], .26, .0, 4))
    return J('Frame', p)
def plan_y(TP, BT, m):                                                                     # keel: top centre line + half widths, bottom centre line -> lofted wedge
    A = []
    for (u, v, w), (u2, v2) in zip(TP, BT):
        x, z = CAM.at_y(u, v, -w * .5); z2 = CAM.at_y(u2, v2, 0)[1]; h = max(1.2, z - z2); A.append((x, [(w * .55, z), (w, z - min(3, h * .3)), (w, z - h * .6), (w * .45, z - h)]))
    return rloft([(x, hs(P)) for x, P in A], m)
def build_foregrip():
    B, K, C, R = M['blu'], M['blk'], M['cop2'], M['rubr']; p = []; h = YG - 1.14 * 6.6
    FR = mv([(448, 402), (470, 403.6), (490, 409), (520, 428), (541, 448), (549, 463), (557, 480), (575, 535), (584, 556), (603, 612), (612, 630), (621, 664)], -h, h); BK = [(627, 668), (650, 671.6), (690, 667), (703, 663), (716, 667), (727, 677), (745, 668), (735, 632), (700, 522), (680, 456), (676, 436), (677, 425), (684, 416), (672, 408), (560, 383), (486, 366)]
    o = cq(FR + BK, YG, YG, 6.6, B, r=1.4)
    for S in ([(470, 449), (560, 469.4), (648, 490), (654, 497), (649, 504), (560, 482), (470, 461)], [(500, 527), (588, 547.4), (676, 566), (684, 573), (678, 580), (590, 560), (500, 539)], [(520, 598), (617, 621), (704, 638), (711, 645), (706, 652), (620, 632.6), (520, 610)]): both2(o, cr(S, 1, .2), YG, K)
    DS = [[(607, 536), (636, 512), (642, 516), (638, 525), (618, 540), (610, 540)], [(642, 612), (667, 588), (673, 592), (668, 602), (650, 617), (644, 616)]]
    for S in DS: pocket(o, cr(S, 1, .2), YG, 4, K)
    TR = [[(607, 468), (640, 432.6), (645, 431.4), (668, 439), (672.6, 450), (664, 483), (659, 485)], [(585.6, 496.6), (625, 506), (627.4, 510), (603, 529.6), (597, 530)], [(628, 543), (661, 499.6), (667, 499), (684, 555), (680, 559)], [(618, 575), (658, 584), (660, 588), (637, 609), (631, 609)], [(662, 620), (690, 579), (694, 579), (708.6, 625), (705, 630)]]
    for S in TR: pocket(o, S, YG, 1.5, R)
    o = soft(o, .5, 28); p.append(o); T = tree(o)
    # copper heat core showing through the ribs
    c = cq(mv([(556, 462), (565, 480), (590, 556), (614, 628), (624, 645)], -6, 6) + [(716, 652), (690, 560), (655, 470), (600, 452)], 12.6, 12.6, 4.6, C, r=1.2); p.append(soft(c, .6, 28))
    for s in (1, -1):
        for S in DS: p.append(pl([(sum(q[0] for q in S) / len(S) + (u - sum(q[0] for q in S) / len(S)) * .84, sum(q[1] for q in S) / len(S) + (v - sum(q[1] for q in S) / len(S)) * .8) for u, v in S], YG - 1.4, 1.6, .5, C, s, .8))
        for i, S in enumerate(TR): p += weave(S, YG - 1.35, s, M['rubl'], 34, 50 + i); addp(p, lnC(T, [((u - sum(q[0] for q in S) / len(S)) * 1.03 + sum(q[0] for q in S) / len(S), (v - sum(q[1] for q in S) / len(S)) * 1.03 + sum(q[1] for q in S) / len(S)) for u, v in S + S[:1]], s, K, .22, .0, 4))
        addp(p, lnC(T, [(560, 468), (648, 488.6)], s, M['bed'], .22, .0, 4), lnC(T, [(590, 546), (676, 564.6)], s, M['bed'], .22, .0, 4), lnC(T, [(618, 619.6), (704, 636.6)], s, M['bed'], .22, .0, 4), lnC(T, [(560, 483.4), (648, 505.4)], s, M['bed'], .22, .0, 4), lnC(T, [(676, 480), (678, 500), (716, 620), (722, 633), (728, 635)], s, K, .35, .0, 4))
    # rubber backstrap
    b = cq([(679, 462), (676, 480), (679, 500), (717, 618), (724, 633), (731, 634), (734, 628), (703, 532), (682, 460)], YG - .9, YG - .9, 2.4, R, r=1.2, y=0); p.append(b) if 0 else p.append(cq([(690, 484), (694, 500), (728, 612), (733, 630), (737, 627), (704, 522), (690, 478)], 11, 11, 3, R, r=1)); bpy.data.objects.remove(b, do_unlink=True)
    for s in (1, -1): p.append(pl([(680, 466), (677, 482), (680, 500), (718, 618), (725, 632), (732, 632.6), (733, 626), (702, 530), (683, 468)], YG + .05, 1.0, .5, R, s, 1))
    # hinged foot
    ft = cq(mv([(621, 666), (620, 684), (613, 701), (602, 720), (600.6, 731), (604, 739)], -h, h) + mv([(612, 740)], 0, h) + [(640, 738), (680, 724), (726, 702), (733, 690), (729, 677), (716, 667), (703, 662.6), (690, 666.6), (650, 671), (630, 668.6)], YG + .4, YG + .4, 5.0, B, r=1.4); ft = soft(ft, .8, 24); p.append(ft); Tt = tree(ft)
    for s in (1, -1):
        cap(677, 682, YG + .4, 2.5, s, p); cap(706, 688, YG + .4, 4.6, s, p); addp(p, lnC(Tt, [(630, 670), (650, 673), (690, 668.6), (704, 664.6), (716, 669), (727, 679)], s, M['bed'], .28, .0, 3), lnC(Tt, [(640, 735), (680, 721), (724, 700)], s, M['bed'], .3, .0, 3))
    return J('Foregrip', p)
def build_grip():
    B, K, R = M['blu'], M['blk'], M['rubr']; p = []; h = 14.6 - 1.14 * 5
    G = [(800, 412), (812, 414), (826, 405), (834, 390), (834, 374), (829, 360), (820, 350), (880, 330), (926, 328), (912, 348), (903, 367), (901, 380), (904, 392), (910, 406), (909, 420), (905, 446), (906, 474), (922, 480), (929, 492), (926, 512), (880, 570), (862, 600), (846, 612), (824, 612)] + mv([(804, 602), (809, 588), (815, 578), (788, 440), (779, 432), (784, 418)], -h, h)
    o = cq(G, 14.6, 14.6, 5.0, B, r=1.4); PK = [(880, 402), (893, 392), (905, 419), (901, 478), (911, 498), (904, 509), (899, 506), (880, 420)]; pocket(o, PK, 14.6, 1.2, R); o = soft(o, .6, 26); p.append(o); T = tree(o)
    g = cq(mv([(789, 440), (789, 462), (790, 480), (799, 491), (808, 504), (813, 528), (815, 560), (815, 573), (820, 580)], -h, h) + [(838, 580.6), (856, 577), (866, 566), (886, 520), (870, 444), (864, 434), (854, 431), (830, 437), (806, 440)], 15.4, 15.4, 5.4, R, r=1.4); g = soft(g, .9, 24); p.append(g); Tg = tree(g)
    for s in (1, -1):
        p += weave(PK, 13.5, s, M['rubl'], 60, 91); addp(p, lnC(T, PK + PK[:1], s, K, .24, .0, 4), lnC(T, [(790, 425), (806, 427), (826, 422), (872, 400), (890, 382), (902, 368)], s, K, .36, .0, 4), lnC(T, [(872, 398), (890, 380), (901, 367)], s, M['bed'], .22, .0, 4), lnC(Tg, [(804, 440), (830, 436), (852, 431.6), (864, 434), (871, 444), (886, 519), (867, 566), (856, 577), (838, 580)], s, K, .3, .0, 4), lnC(T, [(808, 604), (830, 611), (848, 606), (862, 598)], s, K, .4, .0, 4))
        for L in ([(826, 444), (832, 453)], [(858, 526), (856, 536), (860, 545)], [(834, 462), (826, 473), (808, 481)]): addp(p, lnC(Tg, L, s, M['rubw'], .4, .0, 3))
    return J('Grip', p)
def build_stock():
    R, K = M['rubr'], M['blk']; p = []
    TP = mv([(1012, 124), (1040, 114), (1070, 105), (1100, 97), (1140, 91), (1165, 88.6), (1186, 95)], 0, 15.6); zt = Zp(1160, 88.4, 0)
    c = solid(TP + [(1196, 112), (1198, 144.6), (1177, 148), (1160, 135), (1150, 129.6), (1139, 134), (1120, 149.4), (1079, 156.4), (1075, 140), (1064, 132)], 15.6, dome_(15.6, zt, -10, 26, 11, .8), R); p.append(soft(c, .8, 24)); T = tree(c)
    P = [(1196, 145), (1194, 200), (1181, 232), (1178, 260), (1173, 330), (1170, 400), (1164, 444), (1159, 459)] + [(1167, 459), (1174, 448), (1180, 400), (1185, 300), (1190, 240), (1199, 214), (1204, 180), (1206, 140), (1203, 112), (1196, 98), (1186, 92), (1192, 112)]; b = cq(P, 15.9, 15.9, 3.4, R, r=1.4); p.append(soft(b, .8, 24)); Tb = tree(p[-1])
    # soft rubber toe hook
    q = cq([(1140, 421), (1126, 402), (1100, 408), (1062, 422), (1060, 446), (1088, 441), (1102, 456), (1118, 466), (1134, 468), (1146, 464), (1145, 440)], 14.4, 14.4, 5, M['blu'], r=1.4); p.append(soft(q, .8, 24))
    for s in (1, -1): addp(p, lnC(T, [(1082, 155), (1120, 148.6), (1139, 133), (1151, 128.6), (1160, 133), (1177, 147), (1194, 144)], s, K, .4, .0, 3), lnC(Tb, [(1197, 130), (1198, 160), (1195, 200), (1183, 232), (1179, 280), (1172, 400), (1165, 446)], s, K, .25, .0, 4))
    return J('Stock', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('ltx_' + n, a, b, **{**dict(metal=.35, rough=.46, wear='#a9b4be', edge=1.0, scratch=.5, dirt=.55, patch=.22, pits=.3, rust=.0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate((('blu', '#4d6075', '#435468', {}), ('bl2', '#41536a', '#394a5e', dict(patch=.1)), ('blw', '#6f8294', '#5e7184', dict(edge=1.4, patch=.5)), ('blh', '#8294a6', '#70829a', {}), ('bed', '#c3c9cf', '#a4acb6', dict(rough=.42, dirt=.25)), ('gun', '#66666a', '#55555a', dict(metal=.85, rough=.38, wear='#b4b2ae', edge=1.2, dirt=.8, patch=.35)), ('gyd', '#35373b', '#2b2d30', dict(metal=.8, rough=.4)), ('gy2', '#47474a', '#3b3b3e', dict(metal=.6, rough=.48)), ('gy3', '#6c6d70', '#5b5c60', dict(metal=.8, rough=.4)), ('sil2', '#8d94a0', '#7a818e', dict(metal=.9, rough=.32)), ('stl2', '#8b8d90', '#77797c', dict(metal=.9, rough=.34)), ('rail', '#5a5248', '#4a443b', dict(metal=.75, rough=.42, wear='#9c9284')), ('cop', '#a5674a', '#8a5238', dict(metal=.95, rough=.32, wear='#d79a7a', patch=.1)), ('cop2', '#b4775c', '#9d644a', dict(metal=.8, rough=.42, wear='#d6a088', patch=.1, dirt=.35)), ('cab', '#b06f4e', '#96583c', dict(metal=.9, rough=.36, wear='#e0a688', patch=0)), ('cad', '#3a211a', '#2c1913', dict(metal=.5, rough=.6)), ('brs', '#a18a52', '#86713f', dict(metal=.95, rough=.32, wear='#dccb94', patch=.05)), ('rubr', '#45464a', '#3a3b3e', dict(metal=0, rough=.68, wear='#77787a', patch=.05, scratch=.3)), ('rubl', '#5f6064', '#505156', dict(metal=0, rough=.62)), ('rubw', '#9a8a72', '#8a7a62', dict(metal=0, rough=.6)), ('blk', '#0d0e10', '#0a0b0c', dict(metal=.2, rough=.6, edge=.1, scratch=0, patch=0)), ('wht', '#c9ced2', '#b4babf', dict(metal=0, rough=.5, dirt=.3)), ('tea', '#0f5a58', '#0b4644', dict(metal=.2, rough=.4, edge=.1, patch=0)))): M[n] = W_(n, a, b, 99030 + i, **k)
    energy('cyn', '#4fe9e0', 1.0); M['lens'] = simple('ltx_gls', '#4fb4bc', rough=.06); M['pin'] = M['dk'] = M['gy2']; O = {}; GLW.clear(); GPN.clear(); GL.clear()
    for n, f in (('Barrel', build_barrel), ('Cell', build_cell), ('Receiver', build_receiver), ('Hood', build_hood), ('Tube', build_tube), ('Frame', build_frame), ('Foregrip', build_foregrip), ('Grip', build_grip), ('Stock', build_stock), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    O['Trigger'] = J('Trigger', [soft(cq(mv([(787, 362), (789, 380), (789, 398), (787, 412), (790, 418)], -4, 4) + [(804, 416), (812, 400), (816, 384), (813, 366), (808, 354)], 5.2, 5.2, 1.4, M['gyd'], r=1), .5, 26)]); O['Trigger'].name = 'Trigger'
    for n, k in (('GlowCyan', GLW), ('OpticGlass', GPN)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 845, 500); pr('TRIG', 800, 390); pr('FORE', 640, 540); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('z', 0)), 1)); tri_report(O)
    return finish(O, 'LITTLE MAN', {}, {'Trigger': at3(Xp(808, 356), 0, Zp(808, 356))})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
