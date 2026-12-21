# GOD RAY v2 parts (exec'd by build_gry.py). Traced on refs/myth/gry_rect.png: the photo with its perspective taken out (grids gry_r1..r4).
# Moving: Trigger, SpinCore (engraved drum), RecoilBolt (gold charging block), Mag (glass energy canister). Glass* clear, Glow* lit in game.
_pf = open(os.path.join(_d, 'plt_parts.py'), encoding='utf8').read()
exec(_pf.split('\nHS = [')[0])                                              # ornament + engraving helpers
BV, CV, DRM = 362, 700, 62                                                  # bore axis, canister axis, drum radius (px)
def mmr(px): return px * MMPX
def lathe_(n, P_, v, m, seg=48, y=0): return xtube(n, [(u, r * MMPX) for u, r in P_], y, v, m, seg)
def arcpt(u, v0, r, a): return Vector((X(u), r * MMPX * math.cos(a), Z(v0) + r * MMPX * math.sin(a)))     # point on a lathe skin, a = 0 at the +Y side
def skinline(P_, v0, r, m, w=.35, n=5): return mat(tube_path('sl', [arcpt(u, v0, r, a) for u, a in P_], w, m, n), m)      # engraved line wrapped round a tube
def patch(u0, u1, a0, a1, v0, r, h, m, n=8):                                # curved plate on a tube
    bm = bmesh.new(); G_ = [[[bm.verts.new(arcpt(u, v0, q, a0 + (a1 - a0) * k / n)) for k in range(n + 1)] for u in (u0, u1)] for q in (r - 2, r + h / MMPX)]
    for k in range(n):
        bm.faces.new((G_[1][0][k], G_[1][0][k + 1], G_[1][1][k + 1], G_[1][1][k])); bm.faces.new((G_[0][0][k], G_[0][1][k], G_[0][1][k + 1], G_[0][0][k + 1]))
        for j in (0, 1): bm.faces.new((G_[0][j][k], G_[0][j][k + 1], G_[1][j][k + 1], G_[1][j][k]))
    for k in (0, n): bm.faces.new((G_[0][0][k], G_[0][1][k], G_[1][1][k], G_[1][0][k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('pt', bm), m)
def bolt_arc(a, b, r, v0, seed, m, w=.9, steps=14, fork=2):                 # jagged lightning between two stations inside a tube
    rn = random.Random(seed); o = []; ph = rn.uniform(0, 6.28); P_ = []
    for i in range(steps + 1):
        t = i / steps; ph += rn.uniform(-.7, .7); q = r * MMPX * (.78 + .22 * rn.random()) * min(1, .8 + 4 * t, .8 + 4 * (1 - t)); P_.append(Vector((X(a + (b - a) * t), q * math.cos(ph), Z(v0) + q * math.sin(ph))))
    o.append(mat(tube_path('lt', P_, w, m, 5), m))
    for _ in range(fork):
        i = rn.randrange(2, steps - 3); c = [P_[i]]
        for j in range(4): c.append(c[-1] + Vector((-rn.uniform(3, 8) * MMPX, rn.uniform(-9, 9) * MMPX, rn.uniform(-9, 9) * MMPX)))
        for q in c:                                                        # forks stay inside the tube
            d = math.hypot(q.y, q.z - Z(v0)); g = min(1, r * MMPX / max(d, .01)); q.y *= g; q.z = Z(v0) + (q.z - Z(v0)) * g
        o.append(mat(tube_path('lf', c, w * .5, m, 4), m))
    return o
def stars(Q, s, y, m, seed, n=26, r=.9):                                    # own star chart: graticule arcs, constellations, small four-point stars
    rn = random.Random(seed); us = [p[0] for p in Q]; vs = [p[1] for p in Q]; a, b, c, d = min(us), max(us), min(vs), max(vs); o = []; I = lambda p: inpoly(Q, *p)
    def seg(P_, w):
        run = []
        for p in P_ + [None]:
            if p and I(p): run.append(p)
            else:
                if len(run) > 2: o.append(ribbon(run, w, s, y, m, .3))
                run = []
    for cu, cv, R_ in ((a + (b - a) * .25, d + 60, 95), (a + (b - a) * .25, d + 60, 99), (a + (b - a) * .62, c - 70, 118), (a + (b - a) * .8, d + 40, 84), (a + (b - a) * .45, d + 190, 222)): seg([(cu + R_ * math.cos(k * math.pi / 36), cv + R_ * math.sin(k * math.pi / 36)) for k in range(72)], .5)
    P_ = []
    for _ in range(400):
        p = (rn.uniform(a, b), rn.uniform(c, d))
        if len(P_) < n and I(p) and all(math.hypot(p[0] - q[0], p[1] - q[1]) > 11 for q in P_): P_.append(p)
    for i, p in enumerate(P_):
        z = r * rn.choice((1, 1, 1.5)); o.append(plt(circ2(*p, z / MMPX, 6), s, y, m, .35))
        if i % 4 == 0: o += [ribbon([(p[0] - 5, p[1]), (p[0] + 5, p[1])], .55, s, y, m, .35), ribbon([(p[0], p[1] - 5), (p[0], p[1] + 5)], .55, s, y, m, .35)]
        q = min((z_ for z_ in P_[:i] if math.hypot(z_[0] - p[0], z_[1] - p[1]) < 46), key=lambda z_: math.hypot(z_[0] - p[0], z_[1] - p[1]), default=None)
        if q and I(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)): o.append(ribbon([p, q], .4, s, y, m, .28))
    return [x for x in o if x]
def solid6(u, v, r, s, y, m):                                               # own emblem: icosahedron outline
    H_ = [(u + r * math.sin(k * math.pi / 3), v - r * math.cos(k * math.pi / 3)) for k in range(6)]; T_ = [(u + r * .52 * math.sin(k * 2 * math.pi / 3 + math.pi), v - r * .52 * math.cos(k * 2 * math.pi / 3 + math.pi)) for k in range(3)]; o = [ribbon(cl(H_), .6, s, y, m, .4), ribbon(cl(T_), .5, s, y, m, .4)]
    for t in T_:
        for h in sorted(H_, key=lambda h: math.hypot(h[0] - t[0], h[1] - t[1]))[:3]: o.append(ribbon([t, h], .45, s, y, m, .4))
    return o

CS = [(14, 236), (25, 240), (34, 250), (37, 262), (37, 326), (33, 344)]      # top cover half section
def build_cover():
    N, N2, N3, B, G, GD, SI, EB = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['ebk']; p = []
    OUT = [(74, 238), (460, 238), (634, 238), (634, 276), (455, 284), (430, 318), (426, 342), (404, 342), (398, 331), (180, 331), (172, 343), (114, 343), (80, 298)]
    p.append(clip_(xpr(CS, 70, 638, N, 0), OUT, 1.6, N))
    PL = [(78, 250), (466, 250), (432, 310), (428, 326), (176, 326), (170, 342), (116, 342), (82, 297)]
    for s in (1, -1):
        p.append(bp([(74, 248), (84, 248), (88, 296), (124, 342), (114, 344), (80, 298)], 3, .8, G, s * 36.4))
        p += [plt([(84, 251), (462, 251), (440, 290), (424, 326), (176, 322), (166, 324), (116, 324), (88, 295)], s, 37, EB, .7), ribbon([(84, 250), (466, 250), (436, 300)], .9, s, 37.7, G, .6)]
        W_ = [(126, 262), (382, 262), (396, 272), (394, 284), (370, 312), (362, 317), (164, 318), (152, 314), (126, 286), (120, 272)]; w_ = bp(W_, 2.0, 1.6, G, s * 38.8); I_ = [(132, 271), (378, 271), (384, 278), (360, 310), (166, 311), (158, 308), (134, 284)]; pcut(w_, I_); p += [w_, plt(I_, s, 37.9, B, .25)] + stars(I_, s, 38.2, G, 5, 30)
        p += area([(88, 254), (118, 256), (116, 288), (146, 318), (118, 320), (92, 294)], s, 37.7, G, 9.5, .7, 11) + area([(398, 254), (452, 254), (430, 290), (400, 284)], s, 37.7, G, 9, .7, 12, [(431, 268, 15)]) + [ribbon(circ2(431, 266, 13, 22) + [(444, 266)], .8, s, 37.7, G, .7), ribbon(volute(431, 266, 9, 0, 1, 1.5, 14), .7, s, 37.7, G, .6)]
        SL = [(426, 280), (434, 280), (410, 312), (401, 312), (400, 306)]; p += [bp(SL, 2.2, 1.0, G, s * 38.6)]
        Q2 = [(116, 328), (176, 328), (166, 340), (126, 340)]; p += [plt(Q2, s, 37, EB, .7), ribbon(cl(Q2), .8, s, 37.6, G, .6)] + area(Q2, s, 37.7, G, 6, .6, 13)
        # rear name rail over the drum
        p += [bp([(470, 254), (632, 252), (632, 268), (462, 270)], 1.6, .8, N2, s * 37.2), btxt('CELESTIAL INCENDIARY FORCE', 550, 265.5, 8.2, s, 38.8, G, 0, 1.0, .03), bp([(458, 274), (618, 272), (616, 280), (452, 282)], 1.4, .8, N3, s * 35.4)]
        p += hexs(90, 244, s, 30, 1.8)
    # gold rail: long base + chamfered teeth
    for a, b in ((86, 504), (674, 768)):
        p.append(bp([(a, 220), (b, 220), (b, 237), (a, 237)], 12, 1.6, G, 0)); p.append(bp([(a + 4, 226), (b - 4, 226), (b - 4, 232), (a + 4, 232)], 13.2, .8, GD, 0))
        u = a + 1
        while u < b - 10: p.append(bp([(u, 213), (u + 11, 213), (u + 13, 222), (u - 1, 222)], 12, 1.2, G, 0)); u += 23.2
    p.append(bp([(500, 222), (680, 222), (680, 238), (500, 238)], 13, 1.6, N2, 0)); p.append(bp([(60, 236), (84, 236), (84, 250), (64, 250)], 22, 2, G, 0))
    p.append(bp([(680, 234), (790, 234), (828, 250), (880, 252), (880, 260), (822, 260), (784, 241), (680, 241)], 13, 1.2, N, 0))
    return J('Cover', [q for q in p if q])

def build_chamber():                                                        # lightning chamber: ribbed cage around a clear tube
    N, N2, N3, B, G, SI = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['sil']; p = []; R_ = 56
    p += [lathe_('c1', [(112, 0), (112, 48), (118, 54), (128, R_), (136, R_), (142, 52), (142, 0)], BV, N3), lathe_('c2', [(430, 0), (430, 52), (436, R_), (446, 60), (456, 60), (458, 50), (462, 50), (462, 0)], BV, N3), lathe_('c3', [(444, 58), (444, 64), (450, 64), (450, 58), (444, 58)], BV, B), lathe_('c4', [(452, 56), (452, 62), (456, 62), (456, 56), (452, 56)], BV, SI)]
    for k in range(6):                                                      # six round-ended cage bars
        a = k * math.pi / 3 + .02; p.append(patch(134, 438, a - .22, a + .22, BV, R_ - 2, 1.3, N, 6)); p.append(skinline([(140, a - .2), (434, a - .2)], BV, R_ + .3, SI, .3)); p.append(skinline([(140, a + .2), (434, a + .2)], BV, R_ + .3, SI, .3))
        for e in (138, 432): p.append(patch(e, e + 6, a - .52, a + .52, BV, R_ - 2.5, 1.1, N, 8))
    p += [lathe_('cr', [(140, 0), (140, 34), (432, 34), (432, 0)], BV, M['pld'], 40)]
    p += [lathe_('cb', [(26, 0), (26, 12), (30, 15), (112, 15), (112, 0)], BV, B, 28)]
    return J('Chamber', [q for q in p if q])

FS = [(22, 246), (32, 252), (35, 262), (35, 426), (31, 440)]
def build_front():
    N, N2, N3, B, G, GD, SI, CF = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['cfb']; p = []
    p.append(bp([(24, 247), (76, 248), (78, 276), (48, 278), (26, 268)], 34, 2.6, N, 0)); p.append(bp([(34, 252), (70, 252), (70, 262), (32, 262)], 35, 1.0, N3, 0))
    f = clip_(xpr(FS, 40, 124, N2, 0), [(42, 272), (76, 276), (84, 296), (118, 342), (120, 430), (64, 432), (52, 398), (44, 300)], 2, N2); cut(f, mat(bevel(plathe('fb', [(X(20), 0), (X(20), 22), (X(60), 24), (X(60), 0)], 32, Z(BV)), .3, 1), B)); p.append(f)
    p += [lathe_('mz', [(40, 17), (34, 20), (30, 26), (34, 32), (46, 33), (60, 33), (60, 17), (40, 17)], BV, N3, 48), lathe_('mg', [(33, 27), (31, 29), (33, 31), (37, 31), (37, 27), (33, 27)], BV, G, 40), lathe_('me', [(48, 0), (48, 17), (52, 17), (52, 0)], BV, M['hot'], 32)]
    for k in range(6): a = k * math.pi / 3 + .5; p.append(wire([(32, BV + 29 * math.sin(a), 29 * MMPX * math.cos(a)), (58, BV + 20 * math.sin(a), 20 * MMPX * math.cos(a))], 1, 1.3, SI, 6))
    for s in (1, -1):
        p.append(bp([(56, 290), (100, 296), (104, 400), (102, 408), (60, 410)], 1.6, 1.0, N2, s * 34.6)); p.append(bp([(84, 306), (112, 340), (114, 424), (84, 424)], 1.0, .8, N, s * 35))
        for k in range(8): v = 312 + 11.6 * k; p.append(plt([(60, v + 6), (76, v + 2), (82, v - 3), (82, v + 3), (77, v + 9), (62, v + 12)], s, 36.2, B, .3)); p.append(ribbon([(61, v + 12.5), (77, v + 9.5), (82, v + 3.5)], .5, s, 36.2, N3, .5))
        p += hexs(50, 300, s, 33.5, 2.2) + hexs(54, 420, s, 33.5, 2.2) + hexs(108, 418, s, 36, 2.2)
    # bayonet-like chin plate with its long slot
    c = bp([(12, 424), (20, 416), (54, 400), (64, 430), (98, 434), (102, 464), (30, 464), (18, 456), (14, 440)], 12, 2.2, N, 0); pcut(c, [(58, 434), (92, 435), (92, 452), (60, 452), (54, 446), (54, 438)]); p.append(c); p.append(bp([(60, 424), (120, 424), (120, 438), (60, 438)], 26, 2, N2, 0))
    return J('Front', [q for q in p if q])

def build_under():
    N, N2, N3, B, G, GD, SI, CF = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['cfb']; p = []; D = M['drk']
    # carbon keel sweeping down into the canister strut, along it and up the grip
    K_ = [(94, 462), (112, 452), (438, 462), (470, 470), (574, 560), (590, 600), (640, 606), (800, 606), (822, 596), (826, 584), (812, 500), (806, 448), (850, 430), (880, 450), (904, 540), (912, 590), (892, 640), (560, 642), (542, 628), (540, 590), (528, 558), (420, 482), (196, 480), (182, 488), (120, 486), (96, 470)]
    p.append(bp(cr2(K_, 2), 20, 5.0, CF, 0)); p.append(bp([(842, 432), (880, 446), (908, 548), (912, 592), (886, 636), (870, 630), (874, 560)], 21.4, 2.0, CF, 0)); p.append(bp([(112, 426), (470, 426), (470, 462), (112, 458)], 24, 2, M['drk'], 0))
    for s in (1, -1):
        p.append(bp([(110, 440), (440, 448), (470, 462), (574, 552), (574, 534), (470, 448), (112, 434)], 2, 1, N3, s * 31)); ST = [(108, 446), (430, 452), (462, 462), (576, 546), (640, 543), (700, 543), (700, 572), (690, 592), (680, 594), (676, 606), (654, 608), (648, 560), (642, 560), (636, 622), (578, 624), (576, 572), (452, 476), (436, 468), (200, 466), (186, 466), (110, 462)]
        p.append(bp(ST, 3.4, 1.8, N, s * 28))
        GP = [(110, 432), (534, 437), (534, 450), (578, 486), (698, 483), (710, 490), (712, 500), (698, 541), (576, 542), (462, 456), (440, 451), (112, 448)]; p += [bp(GP, 3.0, 1.2, G, s * 31.5), btxt('MYTHICAL EXOTIC // UNIT 001', 200, 445.0, 8.5, s, 34.5, D, s * -.9, .98, .03), ribbon([(113, 435), (113, 446)], .6, s, 34.5, D, .2)]
        p += stars([(470, 444), (526, 444), (526, 454), (574, 492), (690, 490), (700, 498), (688, 535), (580, 536), (480, 462)], s, 34.5, D, 9, 34, .8)
        LZ = [(650, 506), (674, 506), (682, 514), (674, 524), (650, 524), (642, 515)]; p += [bp(LZ, 1.6, .8, N2, s * 34)] + bolt(652, 515, 3.6, s, 35, N2, B) + bolt(673, 515, 3.6, s, 35, N2, B)
        p += [bp([(578, 566), (640, 566), (636, 622), (578, 624)], 1.6, .8, G, s * 31.4), bp([(654, 572), (684, 570), (676, 606), (656, 607)], 1.6, .8, G, s * 31.4)] + solid6(609, 595, 23, s, 33.0, D) + [yc(649, 554, 3.4, s, 28, 33.6, G, 20), yc(684, 578, 2.2, s, 28, 32.8, G, 14), bp([(645, 558), (653, 558), (651, 592), (645, 592)], 1, .4, B, s * 31)]
        # side lug canister
        p += [xtube('lg', [(120, 0), (122, 6.4), (126, 7.4), (184, 7.4), (190, 6.2), (191, 0)], s * 29, 466, N3, 30), xtube('lb', [(148, 7.2), (148, 8.2), (156, 8.2), (156, 7.2), (148, 7.2)], s * 29, 466, G, 30)]
        # round take-down button, rear frame plate and louvres
        FP = [(464, 428), (664, 426), (672, 432), (654, 484), (580, 484), (538, 448), (536, 436), (464, 436)]; p += [bp(FP, 3.0, 1.2, N, s * 28), gl([(466, 431), (662, 429)], s, 31.2, .5, SI)]
        for r_, m_, h_ in ((11, N3, 34), (9.4, B, 34.4), (8.2, G, 35.6), (1.7, GD, 36)): p.append(yc(603, 461, r_, s, 28, h_, m_, 32))
        p += [yc(649, 444, 2.4, s, 28, 31.6, B, 14), bp([(668, 432), (714, 434), (700, 484), (656, 484)], 2.4, 1.0, N2, s * 24)]
        for k in range(4): p.append(plt([(673 + 9 * k, 440), (678 + 9 * k, 440), (667 + 9 * k, 478), (662 + 9 * k, 478)], s, 26.4, B, .25))
        # woven-carbon rib pads
        for a in (236, 290, 344): p.append(bp([(a, 471), (a + 40, 472), (a + 36, 479), (a + 4, 478)], .8, .4, N2, s * 20))
    p.append(bp([(462, 426), (712, 426), (698, 486), (576, 486), (536, 448), (462, 440)], 26, 2, N2, 0)); p.append(yc(702, 538, 11, 1, -27, 27, N2, 24))
    for s in (1, -1):                                                       # grip: front strap module, thumb button, palm seam
        p += [bp([(806, 434), (828, 432), (844, 500), (838, 506), (820, 502), (804, 490)], 2.2, 1.2, N2, s * 19.6)] + bolt(824, 463, 5, s, 21.4, N2, B) + hexs(838, 500, s, 21.6, 1.4) + [grv([(878, 462), (884, 500), (874, 512), (878, 560), (888, 600), (880, 632)], s, 21.4, .7)]
        for k in range(3): p.append(grv([(700 + 34 * k, 612), (720 + 34 * k, 634)], s, 20, .4))
    return J('Under', [q for q in p if q])

RS = [(15, 240), (24, 246), (31, 256), (34, 268), (34, 392), (29, 428)]
def build_receiver():
    N, N2, N3, B, G, GD, SI, EB = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['ebk']; p = []
    OUT = [(632, 240), (690, 240), (702, 250), (850, 254), (930, 256), (930, 372), (910, 374), (886, 396), (850, 396), (772, 400), (764, 434), (672, 430), (658, 400), (664, 310), (656, 300), (632, 298)]
    r = clip_(xpr(RS, 626, 936, N, 0), OUT, 2, N); EP = [(702, 254), (842, 258), (842, 326), (834, 334), (806, 334), (798, 326), (796, 314), (710, 312), (702, 304)]
    for s in (1, -1): sidecut(r, EP, 12, s); sidecut(r, [(664, 280), (688, 280), (692, 286), (688, 292), (664, 292), (660, 286)], 24, s)
    p.append(r); p.append(bp([(664, 300), (690, 300), (690, 420), (664, 420)], 27, 2, N2, 0))
    # coil barrel inside the port: knurled, stepped, gold end bands
    CO = [(700, 0), (700, 20), (732, 20), (734, 23), (754, 24)]; p += [lathe_('k0', CO + [(754, 0)], 290, N3, 40), lathe_('k4', [(812, 0), (812, 25), (818, 26), (828, 25), (832, 22), (846, 22), (846, 0)], 290, G, 40)]
    for k in range(11): a = 754 + 5.2 * k; p.append(lathe_('kn', [(a, 0), (a, 24), (a + 1.2, 26), (a + 3.6, 26), (a + 4.6, 24), (a + 4.6, 0)], 290, N2 if k % 4 else SI, 40))
    for s in (1, -1):
        p += [ribbon(cl(EP), 1.8, s, 34, G, 1.0), bp([(712, 272), (734, 272), (734, 308), (712, 308)], 1.2, .6, G, s * 13.6)] + area([(714, 275), (732, 275), (732, 305), (714, 305)], s, 14.9, GD, 8, .8, 31)
        p += [bp([(646, 240), (690, 240), (692, 262), (686, 268), (654, 268)], 2.0, 1.4, G, s * 32.6)] + area([(652, 245), (686, 245), (686, 264), (658, 264)], s, 34.8, GD, 6.4, .7, 32)
        SW = caps((708, 336), (776, 335), 22); p += [ribbon(cl(SW), 1.4, s, 34, G, 1.0), plt(SW, s, 34, B, .2), plt(caps((710, 336), (774, 335), 14), s, 34.1, M['pls'], .5)]
        for k in range(8): p.append(plt([(668, 318 + 5.2 * k), (686, 317 + 5.2 * k), (686, 319.4 + 5.2 * k), (668, 320.4 + 5.2 * k)], s, 34, B, .2))
        p += [btxt('STELLAR CELL', 738, 356, 4.0, s, 34.1, G, 0, 1, .02), btxt('RAY UNIT', 822, 349, 5, s, 34.1, G, 0, 1, .02), btxt('CALIBRE: DAWN', 822, 356, 3.8, s, 34.1, G, 0, 1, .02), btxt('HANDLE WITH AWE', 822, 362, 3.8, s, 34.1, G, 0, 1, .02)]
        DP = [(780, 370), (840, 368), (840, 383), (780, 386)]; p += [bp(DP, 1.0, .6, N2, s * 33.8), ribbon(cl(DP), .6, s, 34.8, SI, .3), btxt('SERIAL 0001 - SUNRISE', 806, 379, 3.6, s, 34.9, G, 0, 1, .02), yc(832, 376, 2, s, 34, 35.4, G, 10)]
        # black clamp strap with its pivot, rear block and lug
        CS_ = [(848, 258), (856, 254), (872, 254), (880, 262), (880, 402), (872, 416), (858, 416), (850, 404)]; p += [bp(CS_, 2.6, 1.4, N2, s * 34.6), bp([(862, 310), (874, 310), (876, 316), (876, 336), (862, 336), (860, 316)], .9, .5, B, s * 37), bp([(858, 346), (878, 346), (878, 370), (858, 370)], 1.0, .5, M['drk'], s * 37)] + bolt(866, 404, 4.4, s, 37, N2, B)
        p += [bp([(882, 262), (920, 262), (922, 374), (906, 374), (884, 394)], 1.4, 1, N, s * 34), gl([(884, 268), (920, 268)], s, 35.4, .5, SI), bp([(904, 306), (936, 308), (938, 330), (932, 334), (904, 332)], 3, 1.4, N2, s * 36), grv([(884, 356), (906, 354), (906, 346), (920, 344)], s, 35.4, .4)]
        p += [plt([(664, 280), (688, 280), (690, 286), (688, 292), (664, 292), (662, 286)], s, 24, B, .4)]
        # polymer lower: magazine-well shelf down to the grip tang
        LW = [(770, 432), (778, 404), (790, 396), (842, 396), (850, 416), (880, 418), (884, 396), (920, 376), (922, 396), (914, 408), (902, 412), (890, 430), (886, 458), (862, 458), (844, 434), (800, 428)]; p.append(bp(LW, 3, 1.6, N2, s * 26))
    p.append(bp([(766, 430), (790, 396), (850, 396), (920, 376), (920, 400), (888, 430), (884, 458), (862, 458), (846, 436), (800, 434)], 24, 2.6, N2, 0))
    # trigger guard
    p.append(bp([(700, 478), (790, 480), (806, 468), (808, 440), (816, 440), (816, 480), (800, 494), (780, 496), (694, 494)], 7.5, 1.6, N2, 0))
    return J('Receiver', [q for q in p if q])

def build_drum():                                                           # engraved drum that turns on every shot
    N, N2, N3, B, G, EB, SI = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['ebk'], M['sil']; p = []; R_ = DRM
    d = lathe_('d1', [(462, 0), (462, 54), (466, R_ - 1), (470, R_), (600, R_), (604, R_ - 3), (608, R_ - 3), (612, R_ - 1), (628, R_ - 1), (632, R_ - 5), (642, 50), (650, 50), (652, 44), (658, 44), (658, 0)], BV, N3, 60); p.append(d)
    for k in range(6):
        a = k * math.pi / 3 + .36; wd = .23
        p += [patch(522, 598, a - wd, a + wd, BV, R_ + .2, .5, B, 6), patch(526, 594, a - wd * .72, a + wd * .76, BV, R_ + 1.0, .5, M['pls'], 6)]; p.append(skinline([(520, a - wd), (520, a + wd), (600, a + wd), (600, a - wd), (520, a - wd)], BV, R_ + 1.1, G, .55))
        c = a + math.pi / 6; J_ = lambda P_, w=.45: p.append(skinline([(u, c + t / R_) for u, t in P_], BV, R_ + .4, G, w * 1.5))
        J_([(474, -22), (474, 22)]); J_([(478, -20), (500, -20), (516, 0), (500, 20), (478, 20)]); J_([(484, -13), (498, -13), (508, 0), (498, 13), (484, 13), (484, -13)]); J_([(520, 0), (532, -14), (546, 0), (532, 14), (520, 0)]); J_([(530, -16), (560, -16), (560, 16), (530, 16)]); J_([(546, -8), (554, 0), (546, 8)], .35)
        J_([(580 + 12 * math.cos(t * math.pi / 8), 12 * math.sin(t * math.pi / 8)) for t in range(17)]); J_([(568, 0), (592, 0)], .35); J_([(580, -12), (580, 12)], .35)
        for t in range(5): p.append(skinline([(613, c + (-20 + 9 * t) / R_), (620, c + (-16 + 9 * t) / R_), (627, c + (-20 + 9 * t) / R_)], BV, R_ - .6, G, .5)); p.append(skinline([(613, c + (-16 + 9 * t) / R_), (620, c + (-20 + 9 * t) / R_), (627, c + (-16 + 9 * t) / R_)], BV, R_ - .6, G, .5))
        e = k * math.pi / 3; p.append(patch(606, 650, e - .16, e + .16, BV, R_ - 3, 1.8, N3, 5))                    # claws over the rear ring
    for u in (468, 604, 630): p.append(lathe_('dr', [(u, R_ - 4), (u, R_ + .8), (u + 2, R_ + .8), (u + 2, R_ - 4), (u, R_ - 4)], BV, G, 60))
    return join('SpinCore', [q for q in p if q])

def build_sight():
    N, N2, N3, B, G, EB, SI = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['ebk'], M['sil']; p = []
    p += [bp([(478, 214), (500, 201), (560, 201), (566, 206), (622, 206), (622, 232), (504, 232), (494, 224)], 17, 2.0, N, 0), bp([(545, 206), (563, 206), (566, 226), (548, 226)], 18.4, 1.2, B, 0)]
    for s in (1, -1): p += panel([(572, 210), (620, 210), (620, 222), (572, 222)], s, 17, EB, G, 5.5, .6, 41, rim=.8) + [plt([(629, 208), (635, 195), (648, 189), (664, 193), (676, 208), (676, 226), (629, 226)], s, 18.5, EB, .4), bp([(626, 206), (632, 194), (644, 186), (662, 188), (676, 206), (680, 222), (678, 236), (624, 236)], 3, 1.2, N, s * 15.6)] + area([(630, 208), (636, 196), (648, 190), (664, 196), (676, 222), (628, 222)], s, 18.9, G, 9, .7, 42, [(664, 200, 10)]) + bolt(664, 199, 6.0, s, 19.4, N2, B) + hexs(510, 224, s, 17, 2)
    r = bp([(628, 141), (638, 133), (652, 134), (666, 147), (666, 206), (628, 206)], 12, 2.0, N2, 0); cut(r, gbox('rs', X(680), X(620), -7.5, 7.5, Z(186), Z(139)))
    for v in (165, 179): cut(r, gbox('rw', X(657), X(650), -30, 30, Z(v + 3), Z(v - 3)))
    p += [r, bp([(604, 192), (628, 190), (628, 208), (604, 208)], 12, 2, N2, 0)]
    return J('Sight', [q for q in p if q])
def scr(pts, lo, hi, m, u=541):                                             # plate facing down the bore: (across mm, v px)
    bm = bmesh.new(); a = [bm.verts.new((X(u) + lo, y, Z(v))) for y, v in pts]; b = [bm.verts.new((X(u) + hi, y, Z(v))) for y, v in pts]; bm.faces.new(a); bm.faces.new(b)
    for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('sc', bm), m)
SCQ = [(-19, 112), (-13, 92), (13, 92), (19, 112), (19, 180), (12, 206), (-12, 206), (-19, 180)]
def build_holo():
    L = lambda P_, r=.28: mat(tube_path('hl', [Vector((X(541), y, Z(v))) for y, v in P_], r, M['hot'], 4), M['hot']); o = []
    for a, b in ((14, 47), (11.5, 39), (4, 13)): o.append(L([(a * math.cos(k * math.pi / 14), 150 + b * math.sin(k * math.pi / 14)) for k in range(29)]))
    o += [L([(-14, 150), (-4.5, 150)], .5), L([(4.5, 150), (14, 150)], .5), L([(0, 103), (0, 136)], .4), L([(0, 164), (0, 197)], .4), L(SCQ + SCQ[:1], .45)]
    for k in range(16): a = k * math.pi / 8 + .2; o.append(L([(12.1 * math.cos(a), 150 + 41 * math.sin(a)), (14.0 * math.cos(a), 150 + 47 * math.sin(a))], .22))
    return o

def build_rear():
    N, N2, N3, B, G, GD, SI, CF = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['cfb']; p = []
    p += [lathe_('t1', [(926, 0), (926, 20), (934, 21), (960, 21), (962, 22), (976, 22), (984, 20), (998, 14), (1000, 0)], 290, N3, 40), lathe_('t2', [(936, 20), (936, 22.4), (960, 22.4), (960, 20), (936, 20)], 290, G, 40), lathe_('t3', [(978, 18), (978, 21.6), (988, 20), (988, 16), (978, 18)], 290, G, 36)]
    p.append(bp([(930, 312), (984, 310), (1006, 290), (1018, 262), (1030, 262), (1030, 318), (1018, 324), (992, 344), (932, 344)], 13, 2.4, G, 0))
    S_ = [(1014, 300), (1054, 278), (1120, 280), (1120, 348), (1082, 402), (1078, 520), (1066, 560), (1040, 582), (962, 620), (900, 632), (896, 560), (908, 532), (986, 490), (1000, 470), (1004, 440), (1008, 360)]
    p.append(bp(cr2(S_, 2), 19, 5, CF, 0)); p.append(bp([(1052, 278), (1122, 280), (1122, 350), (1086, 402), (1080, 520), (1066, 562), (1052, 570)], 21, 3, CF, 0)); p.append(bp([(1112, 282), (1126, 284), (1126, 346), (1090, 402), (1084, 520), (1076, 540), (1072, 520), (1078, 400), (1112, 344)], 22, 2.2, N2, 0))
    p += [bp([(1038, 260), (1104, 260), (1108, 276), (1104, 282), (1044, 282)], 15, 2.4, N, 0), bp([(984, 272), (998, 262), (1046, 260), (1056, 268), (1056, 320), (1050, 326), (1018, 326), (1018, 290), (1010, 276)], 22, 2.4, G, 0)]
    for s in (1, -1):
        p += panel([(1022, 290), (1052, 290), (1052, 320), (1022, 320)], s, 22, GD, G, 7, .8, 51, rim=.9) + [bp([(944, 326), (962, 322), (968, 330), (952, 336)], .8, .4, B, s * 13)] + area([(936, 314), (984, 312), (1000, 300), (1000, 308), (984, 320), (936, 322)], s, 13, GD, 4.6, .5, 52)
        for v in (310, 324): p.append(plt(caps((1066, v), (1092, v), 5), s, 21, B, .3))
        # gold blade along the lower strut
        GB = [(912, 590), (1050, 518), (1052, 566), (1034, 582), (960, 620), (900, 636), (890, 634), (900, 606), (912, 604)]; p += [bp(GB, 3, 1.4, G, s * 19.4), bp([(1000, 606), (1052, 570), (1052, 580), (1040, 590), (962, 630), (920, 636)], 4, 1, N3, s * 18.2), gl([(914, 594), (1050, 523)], s, 22.5, .5, GD)]
        Q = [(980, 570), (1048, 536), (1048, 566), (978, 604)]; p += [ribbon(cl([(975, 569), (1051, 531), (1051, 568), (972, 609)]), 1.6, s, 22.4, SI, .6)] + panel(Q, s, 22.4, GD, G, 7.4, .9, 53, rim=.6)
        p += [grv([(1058, 300), (1056, 560)], s, 21, .7)]
        for a, b in (((1018, 350), (1048, 350)), ((1017, 410), (1048, 408)), ((1014, 462), (1046, 456)), ((1004, 494), (1018, 516)), ((936, 530), (950, 552))): p.append(grv([a, b], s, 19, .6))
    return J('Rear', [q for q in p if q])

def build_cell():                                                           # glass energy canister: steel caps, gold band, shoe underneath
    N, N2, N3, B, G, GD, SI = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil']; p = []; R_ = 62
    p += [lathe_('e1', [(502, 0), (502, 30), (508, 36), (542, 58), (564, R_ + 1), (580, R_ + 1), (584, R_ - 2), (584, 0)], CV, N3, 60), lathe_('e2', [(498, 0), (498, 22), (503, 26), (506, 0)], CV, M['drk'], 40), lathe_('e3', [(918, 0), (918, 44), (922, 46), (940, 44), (948, 36), (950, 0)], CV, N3, 56)]
    p += [lathe_('e4', [(712, R_ - 4), (712, R_ + 1.6), (715, R_ + 2.4), (730, R_ + 2.4), (733, R_ + 1.6), (733, R_ - 4), (712, R_ - 4)], CV, G, 60), lathe_('e6', [(582, 0), (582, 55), (716, 55), (716, 0)], CV, M['pls'], 48), lathe_('e7', [(728, 0), (728, 55), (866, 55), (918, 38), (918, 0)], CV, M['pls'], 48)]
    for k in range(48): a = 2 * math.pi * k / 48; p.append(patch(717 + 5 * (k % 2), 722 + 5 * (k % 2), a - .05, a + .05, CV, R_ + 2.2, .5, GD, 1))
    for k in range(10): a = 2 * math.pi * k / 10; p.append(wire([(566, CV + (R_ + .6) * math.sin(a), (R_ + .6) * MMPX * math.cos(a)), (578, CV + (R_ + .6) * math.sin(a), (R_ + .6) * MMPX * math.cos(a))], 1, .7, B, 5))
    for k in range(3): a = k * 2.094 + .5; p.append(wire([(499, CV + 15 * math.sin(a), 15 * MMPX * math.cos(a)), (495, CV + 15 * math.sin(a), 15 * MMPX * math.cos(a))], 1, 2.0, SI, 10))
    for s in (1, -1):                                                       # moulded window frames on the glass
        F = lambda P_, w=.5, m=SI: p.append(skinline([(u, (0 if s > 0 else math.pi) + s * t) for u, t in P_], CV, (R_ + .3), m, w))
        F([(604, .42), (636, .42), (636, -.75), (604, -.75), (604, .42)], .45); F([(654, .75), (654, -.9)], .4); F([(746, .56), (756, .56), (756, .28), (746, .28), (746, .56)], .7); F([(760, .2), (770, .14), (880, .14)], .45)
        p.append(patch(690, 700, (0 if s > 0 else math.pi) + .2, (0 if s > 0 else math.pi) + .56, CV, R_, 1.6, G, 4))
    sh = bp([(508, 722), (520, 724), (560, 760), (650, 762), (870, 760), (872, 786), (800, 790), (790, 778), (560, 776), (526, 752)], 17, 2.4, N, 0); p.append(sh); p.append(bp([(540, 636), (640, 626), (880, 630), (880, 646), (540, 646)], 12, 1.6, N2, 0))
    for s in (1, -1): p += [bp([(792, 770), (866, 768), (866, 782), (802, 784)], 1.2, .6, G, s * 17)] + area([(806, 772), (862, 771), (862, 780), (808, 781)], s, 18.3, GD, 5, .6, 61) + [yc(690, 764, 6.4, s, 12, 19.6, G, 26), yc(690, 764, 4.6, s, 12, 20.6, M['hot'], 22)]
    return J('Mag', [q for q in p if q])

def build_all():
    materials(); O = {}
    def tiled(k, img, lo, hi, depth, mm=64, ro=(.62, .28)):
        m = M[k]; nt = m.node_tree; b = nt.nodes['Principled BSDF']; N_ = nt.nodes.new; L_ = nt.links.new; tc = N_('ShaderNodeTexCoord'); mp = N_('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1000 / mm,) * 3; im = N_('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.abspath(os.path.join(_d, '..', 'refs', 'myth', img))); im.image.colorspace_settings.name = 'Non-Color'; im.projection = 'BOX'; im.projection_blend = .1
        rp = N_('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .18; rp.color_ramp.elements[0].color = (*lo, 1); rp.color_ramp.elements[1].position = .82; rp.color_ramp.elements[1].color = (*hi, 1); rr = N_('ShaderNodeMapRange'); rr.inputs[3].default_value, rr.inputs[4].default_value = ro
        bu = N_('ShaderNodeBump'); bu.inputs['Distance'].default_value = depth * .001; L_(tc.outputs['Object'], mp.inputs['Vector']); L_(mp.outputs[0], im.inputs['Vector']); L_(im.outputs[0], rp.inputs[0]); L_(im.outputs[0], rr.inputs[0]); L_(im.outputs[0], bu.inputs['Height'])
        L_(rp.outputs[0], b.inputs['Base Color']); L_(bu.outputs[0], b.inputs['Normal']); BAKE[m.name]['color'] = rp.outputs[0]; L_(rr.outputs[0], b.inputs['Roughness']); BAKE[m.name]['rough'] = rr.outputs[0]
    tiled('ebk', 'tile_scroll.png', (.016, .016, .017), (.46, .30, .09), .35, 40); tiled('gdk', 'tile_fine.png', (.040, .024, .007), (.56, .35, .10), .4, 40); tiled('cfb', 'tile_carbon.png', (.004, .004, .005), (.060, .063, .068), .12, 64, (.5, .3))
    def plasma(k, stops, sc):                                              # drifting energy clouds: near-black teal to white-cyan filaments
        m = M[k]; nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = sc; ns.inputs['Detail'].default_value = 7; ns.inputs['Distortion'].default_value = 2.2; rp = nt.nodes.new('ShaderNodeValToRGB'); el = rp.color_ramp.elements
        el[0].position, el[0].color = stops[0][0], (*stops[0][1], 1); el[1].position, el[1].color = stops[-1][0], (*stops[-1][1], 1)
        for t, c in stops[1:-1]: e = el.new(t); e.color = (*c, 1)
        nt.links.new(tc.outputs['Object'], ns.inputs['Vector']); nt.links.new(ns.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs['Base Color']); nt.links.new(rp.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .8; BAKE[m.name]['color'] = rp.outputs[0]
    plasma('pls', ((.36, (.002, .022, .030)), (.46, (.005, .13, .16)), (.54, (.02, .48, .55)), (.60, (.10, .85, .92)), (.68, (.75, 1, 1))), 22); plasma('pld', ((.46, (.004, .006, .008)), (.56, (.004, .07, .09)), (.64, (.02, .50, .58)), (.72, (.5, 1, 1))), 18)
    for n, f in (('Cover', build_cover), ('Chamber', build_chamber), ('Front', build_front), ('Under', build_under), ('Receiver', build_receiver), ('SpinCore', build_drum), ('Sight', build_sight), ('Rear', build_rear), ('Mag', build_cell)): O[n] = f(); O[n].name = n; print('BUILT', n, len(O[n].data.polygons), flush=True)
    G, GD, B = M['gld'], M['gdk'], M['blk']; R_ = []
    for s in (1, -1):                                                       # gold charging block on both flanks
        R_ += [bp([(674, 366), (734, 364), (748, 374), (752, 394), (746, 414), (732, 424), (674, 426)], 3.4, 2.0, G, s * 35.0), ] + panel([(682, 380), (718, 380), (718, 410), (682, 412)], s, 38.4, GD, G, 8, .8, 71, rim=.7) + bolt(734, 396, 7.4, s, 38.8, M['gy2'], B)
    O['RecoilBolt'] = join('RecoilBolt', [q for q in R_ if q])
    O['Trigger'] = join('Trigger', [bp(cr2([(764, 434), (784, 432), (786, 446), (778, 462), (774, 482), (766, 480), (770, 462), (772, 448)], 2), 4.2, 1.1, M['gy3'], 0)])
    H = M['hot']; hot = []                                                  # lightning: chamber, canister; the holo reticle
    for k in range(5): hot += bolt_arc(146, 428, 48, BV, 20 + k, H, .6 if k else .9, 22, 4)
    O['GlowArcs'] = join('GlowArcs', hot); O['GlowHolo2'] = join('GlowHolo2', build_holo()); c = []
    for k in range(4): c += bolt_arc(588, 710, 58.5, CV, 40 + k, H, .45, 12, 3) + bolt_arc(736, 866, 58.5, CV, 60 + k, H, .45, 12, 3)
    O['GlowCell'] = join('GlowCell', c)
    L = M['lens']; O['GlassTubes'] = join('GlassTubes', [lathe_('g1', [(142, 50), (142, 52), (430, 52), (430, 50), (142, 50)], BV, L, 48)]); O['GlassCell'] = join('GlassCell', [lathe_('g2', [(584, 59), (584, 61), (712, 61), (712, 59), (584, 59)], CV, L, 48), lathe_('g3', [(733, 59), (733, 61), (868, 61), (920, 43), (920, 41), (868, 59), (733, 59)], CV, L, 48)]); O['SightGlass'] = scr(SCQ, -1.2, 1.2, L); O['SightGlass'].name = 'SightGlass'
    fib = []
    for s in (1, -1): fib.append(mat(tube_path('fb', [Vector((X(u), s * 12.4, Z(v))) for u, v in ((640, 138), (638, 150), (638, 186))], .5, M['grn'], 5), M['grn']))
    O['Glow2Fiber'] = join('Glow2Fiber', fib)
    def split_hot(src, ms=None):
        ms = ms or (H,); o = O[src]; idx = {i for i, q in enumerate(o.material_slots) if q.material in ms}
        if not any(q.material_index in idx for q in o.data.polygons): return None
        c = o.copy(); c.data = o.data.copy(); bpy.context.collection.objects.link(c); c.name = 'hs' + src
        for ob, keep in ((o, False), (c, True)):
            bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.delete(bm, geom=[q for q in bm.faces if (q.material_index in idx) != keep], context='FACES'); bm.to_mesh(ob.data); bm.free()
        return c
    O['GlowHot'] = join('GlowHot', [split_hot('Front')]); PM = (M['pls'], M['pld']); O['PlasmaDrum'] = split_hot('SpinCore', PM); O['PlasmaDrum'].name = 'PlasmaDrum'; O['PlasmaCell'] = split_hot('Mag', PM); O['PlasmaCell'].name = 'PlasmaCell'; O['PlasmaCore'] = join('PlasmaCore', [split_hot('Chamber', PM), split_hot('Receiver', PM)]); O['GlowCell'] = join('GlowCell', [O['GlowCell'], split_hot('Mag')])
    for n in ('GlassTubes', 'GlassCell', 'SightGlass'): g = O[n]; g.visible_camera = g.visible_shadow = g.visible_diffuse = g.visible_glossy = False            # drawn clear in the game; keep stills readable
    for n, o in O.items():
        if n in ('Cover', 'Front', 'Under', 'Receiver', 'Rear', 'RecoilBolt', 'GlowHot', 'PlasmaCore'):
            for v in o.data.vertices: v.co.y *= 1.06
    tri_report(O); par = {n: 'Receiver' for n in O if n != 'Receiver'}; dc, mc = P3(560, BV), P3(720, CV); par['PlasmaDrum'] = 'SpinCore'; par['GlowCell'] = par['GlassCell'] = par['PlasmaCell'] = 'Mag'
    for n, c_ in (('PlasmaDrum', dc), ('PlasmaCell', mc), ('GlowCell', mc), ('GlassCell', mc)): O[n].data.transform(Matrix.Translation(-Vector(c_)))
    return finish(O, 'Rifle', par, {'Trigger': P3(776, 434), 'Mag': mc, 'SpinCore': dc, 'RecoilBolt': P3(712, 396)})
