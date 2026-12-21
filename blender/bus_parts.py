# BUSTER parts (exec'd by build_bus.py). Traced on Common Grade/Buster.jpg through its solved camera (refcam/bus_vp.py): long edges come out level to ~1 mm.
# Bore z = 0, muzzle ring x = 434 mm. Ref parts: tombstone olive shroud with a dark bezel and thick barrel ring, panel seams, top rib + blade sight; tube cap,
# clamp plate, framed window; slotted housing, ribbed pump shell; dark domed receiver with rail, gear-compass badge, brass bolt track, button, stamps;
# eared rear sight; round guard, brass trigger; two-tone grip; olive stock with seams, strap slot, pocket, chevrons, butt pad. Moving: Pump, Trigger, Bolt.
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'refcam', 'bus_vp.py'), encoding='utf8').read().split('if __name__')[0]); BV_ = PY0
exec(open(os.path.join(_d, 'photo_kit.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'cast_kit.py'), encoding='utf8').read())
def U(x): return PX0 - x / MMPX
def Vz(z): return PY0 - z / MMPX
def mm(P_): return [uv(a, b) for a, b in P_]
def tomb(r, top, bot, rb, n=9, k=5):                                      # arch + flat flanks + rounded keel, half section top -> bottom (mm)
    zc = top - r; o = [(max(.4, r * math.sin(a)), zc + r * math.cos(a)) for a in [math.pi / 2 * i / n for i in range(n + 1)]]
    o += [(r - rb + rb * math.cos(a), bot + rb - rb * math.sin(a)) for a in [math.pi / 2 * i / k for i in range(k + 1)]]; return [(w, Vz(z)) for w, z in o]
def osec_(vt, vb, w, e=2.6, n=14):
    c, h = (vt + vb) / 2, (vb - vt) / 2; return [(max(.4, w * max(0, math.sin(a)) ** (2 / e)), c - h * math.copysign(abs(math.cos(a)) ** (2 / e), math.cos(a))) for a in [math.pi * k / n for k in range(n + 1)]]
def skin(P_, s, sec_, m, r=.42, d=.06): return strk([V3(u, v, s * (sk(sec_, v) + d)) for u, v in dens(P_, 5)], r, m)
def seam(P_, s, sec_, r=.85):                                             # panel gap: black line + worn lower lip
    return [skin(P_, s, sec_, M['blk'], r), skin([(u, v + 2.3) for u, v in P_], s, sec_, M['edg'], .34, .02)]
SH = tomb(17.0, 20.0, -31.5, 4.0)                                        # shroud
HS = [(15.5, Vz(-30)), (16.8, Vz(-34)), (17.0, Vz(-38)), (17.0, Vz(-62)), (15.6, Vz(-70)), (11.5, Vz(-77)), (5, Vz(-80.5)), (.4, Vz(-81))]   # lower housing

def two(bm, name, m0, m1):                                                # mesh with a second material zone (mat() resets the face slots, so put them back)
    bm.faces.index_update(); ix = [q.material_index for q in bm.faces]; o = mat(mk(name, bm), m0); assert len(o.data.polygons) == len(ix); o.data.materials.append(m1); o.data.polygons.foreach_set('material_index', ix); o.data.update(); return o
def build_barrel():
    O_, OD, D, B, N2, N3, E, S = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['bst']; p = []
    b = sta([(U(418.5), SH), (U(60), SH)], O_, 0); xcut(b, BV_, 10.4, U(435.0), U(300)); p.append(b)
    def isc(d): return [(max(.4, w - d), v + (d / MMPX if v < Vz(3) else -d / MMPX if v > Vz(-27) else 0)) for w, v in SH]
    f = sta([(U(425.5), isc(1.9)), (U(423.4), isc(.2)), (U(419.6), isc(.2)), (U(419.6), isc(1.2)), (U(418.0), isc(1.2))], M['bez'], 0); xcut(f, BV_, 10.4, U(435.0), U(300)); p.append(f)
    p.append(xtube('mr', [(U(419.0), 10.2), (U(419.0), 14.0), (U(427.4), 14.0), (U(429.0), 12.9), (U(429.0), 11.4), (U(427.8), 10.2), (U(419.0), 10.2)], 0, BV_, S, 56))
    p.append(xtube('bi', [(U(428.0), 10.5), (U(428.0), 9.8), (U(330), 9.4), (U(330), 0), (U(326), 0), (U(326), 10.5), (U(428.0), 10.5)], 0, BV_, B, 44))
    LO = [(429, 391), (425, 391), (419, 390), (414, 386), (412, 380), (411, 372), (409, 361), (405, 351), (398, 342)]
    for s in (1, -1):
        p += seam(mm([(417, -20.6), (182, -20.6), (170, -31)]), s, SH)
        A = RP(LO, 15.5); p += seam([(U(122), Vz(-13)), (A[0][0] + 6, Vz(-13))] + [(a, Vz(-13) if i < 2 else min(b_, Vz(-12.4))) for i, (a, b_) in enumerate(A)], s, SH)
        p.append(skin(mm([(419.9, -4), (419.9, -21), (422.5, -21.2), (422.5, -30)]), s, SH, B, .4, .25))
        p += [skin(mm([(417.9, 12), (417.9, -27)]), s, SH, E, .4, .02), skin(mm([(420, -30.6), (90, -30.6)]), s, SH, E, .3, -.6), skin(mm([(417, -29), (417, -22.6), (411, -22.6)]), s, SH, E, .26, .05)]
    # sighting rib, blade front sight, shallow raised strip behind the rib
    p.append(bp(mm([(414, 18), (414, 21.8), (311, 21.8), (308, 20.8), (308, 18)]), 5.2, .9, D, 0))
    for s in (1, -1): p += [gl(mm([(412, 21.0), (312, 21.0)]), s, 5.25, .3, E)]
    p.append(bp(mm([(308, 19), (308, 20.7), (250, 20.7), (246, 19)]), 5.0, .5, OD, 0))
    bl = RP([(306, 357), (307, 328), (312, 320), (328, 314.5), (332, 317), (334, 327), (346, 339), (348, 352)], 2.6); p.append(cast(bl, 2.6, .8, D, r=2)); p.append(bp(RP([(306, 356), (307, 347), (338, 341), (342, 350)], 4.2), 4.2, .7, N2, 0))
    for s in (1, -1): p.append(gl(bl[1:6], s, 2.62, .28, E))
    # magazine cap: thick ring, bored face, stepped neck
    zc = -53.4; vc = Vz(zc)
    p.append(xtube('cp', [(U(419.0), 6.8), (U(419.0), 14.6), (U(416.6), 17.4), (U(406.6), 17.4), (U(405.6), 15.6), (U(405.0), 13.8), (U(402.0), 13.8), (U(401.6), 15.0), (U(398.6), 15.0), (U(396.6), 13.0), (U(405.0), 13.0), (U(405.0), 0), (U(402.0), 0), (U(402.0), 6.8), (U(419.0), 6.8)], 0, vc, S, 56))
    p.append(xtube('cf', [(U(419.3), 6.6), (U(419.3), 8.0), (U(417.0), 8.0), (U(417.0), 6.6), (U(419.3), 6.6)], 0, vc, N3, 40)); p.append(xtube('cd', [(U(406.0), 0), (U(406.0), 6.9), (U(404.0), 6.9), (U(404.0), 0)], 0, vc, B, 32))
    # chin under the cap, clamp plate with worn lips
    p.append(sta([(U(411.0), [(4, Vz(-68)), (9, Vz(-70)), (8, Vz(-75)), (.4, Vz(-77))]), (U(400.0), [(8, Vz(-62)), (14, Vz(-66)), (12, Vz(-77)), (.4, Vz(-81))]), (U(405.0), [(8, Vz(-60)), (15.4, Vz(-65)), (13, Vz(-78)), (.4, Vz(-82))])], D, 0))
    CPL = [(9, Vz(-37)), (14.6, Vz(-40)), (17.2, Vz(-46)), (17.4, Vz(-68)), (14, Vz(-77)), (7, Vz(-82)), (.4, Vz(-83))]
    def cg(k, d=0): return [(max(.4, w * k), v + (d if i < 3 else -d)) for i, (w, v) in enumerate(CPL)]
    p += [sta([(U(406.6), cg(.9, 1.5)), (U(406.6), cg(1)), (U(403.8), cg(1)), (U(403.0), cg(.93, 1))], D, 0), sta([(U(403.4), cg(.93, 1)), (U(402.6), cg(1.03, -.6)), (U(399.4), cg(1.03, -.6)), (U(398.6), cg(.95, .6))], N3, 0)]
    for s in (1, -1): p.append(bp(mm([(408.8, -44), (407.6, -44), (407.6, -72), (408.8, -72)]), 1.6, .3, B, s * 12))
    # hanger block to the shroud, tube barrel with the framed window
    p += [bp(mm([(406.0, -28), (367.0, -28), (367.0, -44), (406.0, -44)]), 9.5, 1.2, OD, 0), xtube('tb', [(U(401.0), 0), (U(401.0), 16.4), (U(371.0), 16.4), (U(371.0), 0)], 0, Vz(-56), O_, 56)]
    p.append(sta([(U(401.0), [(6, Vz(-66)), (14, Vz(-68)), (12.5, Vz(-75)), (6, Vz(-78.0)), (.4, Vz(-80))]), (U(369.0), [(6, Vz(-66)), (14.6, Vz(-68)), (13, Vz(-76)), (6, Vz(-80)), (.4, Vz(-80.4))])], D, 0))
    for s in (1, -1):
        q = bp(mm([(396.0, -51), (371.0, -51), (371.0, -62), (396.0, -62)]), 1.3, .4, N3, s * 16.2); pcut(q, mm([(397.0, -53), (373.4, -53), (373.4, -60), (397.0, -60)]), *yb(s, 12, 22))
        p += [q, bp(mm([(396.0, -52.4), (372.0, -52.4), (372.0, -60.6), (396.0, -60.6)]), .6, .1, B, s * 16.2), bp(mm([(394.0, -57), (377.0, -57), (377.0, -59), (394.0, -59)]), .5, .1, M['brs2'], s * 16.7)]
    # slotted housing the pump rides on
    def hs(d): return [(max(.4, w - d), v) for w, v in HS]
    h = sta([(U(369.6), hs(1.6)), (U(368), hs(0)), (U(58), hs(0))], M['ol2'], 0); sl = ro([(U(357), Vz(-47.6)), (U(97), Vz(-47.6)), (U(97), Vz(-53.4)), (U(357), Vz(-53.4))], 5.6, 4)
    for s in (1, -1): sidecut(h, sl, 13.4, s)
    p += [h, bx(U(352), U(100), -13.8, 13.8, Vz(-46), Vz(-55), B, 0)]
    for s in (1, -1):
        p += [skin(cl(sl), s, [(17, Vz(-30)), (17, Vz(-80))], E, .3, .02), strk([V3(U(368.4), v, s * (sk(HS, v) - .1)) for _, v in dens(mm([(0, -35), (0, -76)]), 8)], .4, E)]
    return J('Barrel', [o for o in p if o])

def build_pump():                                                          # one closed shell; the 8 grooves are part of the mesh (no booleans)
    N3, E = M['gy3'], M['edg']
    Q = [(17.3, -44.8), (18.6, -45), (21.2, -47.2), (22.4, -49.6), (22.55, -53.2), (22.6, -54.6), (22.6, -60), (22.4, -66), (21.2, -73), (18.4, -80), (13.6, -86.4), (10.6, -88.8), (7.5, -90.8), (.4, -92.2)]
    I_ = [(17.35, -44.8), (17.35, -62), (16, -70.4), (11.9, -77.6), (5.2, -81.2), (.4, -81.7)]
    DP = [0, 0, 0, 0, 0, 2.1, 2.1, 2.1, 2.1, 2.0, 1.5, 0, 0, 0]              # groove depth down the flank, fades out at the keel
    def ring(k=0.0, d=0.0):
        o = []
        for i, (w, z) in enumerate(Q):
            a, b = Q[max(0, i - 1)], Q[min(len(Q) - 1, i + 1)]; tx, tz = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, tz); q = d * DP[i] + (k if i > 1 else k * .4); o.append((max(.4, w + q * tz / L), z - q * tx / L))
        r = o + [(-w, z) for w, z in o[::-1]]; return r + [(-w, z) for w, z in I_[::-1]] + [(w, z) for w, z in I_]
    n = len(ring()); no = 2 * len(Q)
    def fx_(z): return 331 + 3 * max(0, (-z - 47) / 45) ** 2
    def bx_(z): return 146 - 40 * max(0, min(1, (-z - 47) / 33))
    GX = [X(UX(a, b, 22.4)) for a, b in ((466, 470), (496, 463), (518, 458), (538, 453), (557, 449), (576, 445), (595, 441), (626, 434))]; print('GROOVES', [round(x) for x in GX])
    ST = [(lambda z, e=e: fx_(z) - e, k, 0) for e, k in ((0, 2.4), (.8, 1.1), (2.0, .3), (3.6, 0))]
    for c in GX: ST += [(lambda z, x=c + e: x, 0, d) for e, d in ((2.5, 0), (1.9, 1), (-1.9, 1), (-2.5, 0))]
    ST += [(lambda z, e=e: bx_(z) + e, k, 0) for e, k in ((3.6, 0), (2.0, .3), (.8, 1.1), (0, 2.4))]
    bm = bmesh.new(); L_ = [[bm.verts.new((fx(z), y, z)) for y, z in ring(k, d)] for fx, k, d in ST]; dark = []
    for q, (A, C) in enumerate(zip(L_, L_[1:])):
        for i in range(n):
            fc = bm.faces.new((A[i], A[(i + 1) % n], C[(i + 1) % n], C[i])); a = i if i < len(Q) else no - 2 - i
            if ST[q][2] and ST[q + 1][2] and 0 <= a < len(Q) - 1 and i < no and (DP[a] or DP[min(a + 1, len(Q) - 1)]): fc.material_index = 1
    for R_l in (L_[0], L_[-1]):
        o_, i_ = R_l[:no], (R_l[no:])[::-1]; a = b = 0
        while a < len(o_) - 1 or b < len(i_) - 1:
            if b >= len(i_) - 1 or (a < len(o_) - 1 and a / (len(o_) - 1) <= b / (len(i_) - 1)): bm.faces.new((o_[a], o_[a + 1], i_[b])); a += 1
            else: bm.faces.new((o_[a], i_[b + 1], i_[b])); b += 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); print('PUMP open edges', sum(1 for e in bm.edges if len(e.link_faces) != 2))
    p = [two(bm, 'pm', M['pmp'], M['gvd'])]
    for s in (1, -1):
        p.append(strk([V3(U(x), Vz(-47.4), s * 21.25) for x in (324, 250, 200, 152)], .3, E)); p.append(bx(U(320), U(150), *sorted((s * 14.4, s * 17.8)), Vz(-49), Vz(-52.4), N3, .3))
    return J('Pump', [o for o in p if o])

def rtop(x):                                                               # receiver roof line behind the rail, from the photo silhouette
    P_ = [(-150, 20), (-164, 18.6), (-178, 13.5), (-190, 5), (-202, -6.5), (-212, -19), (-219, -32), (-223, -46)]
    if x >= -150: return 20.0
    for (a, b), (c, d) in zip(P_, P_[1:]):
        if c <= x <= a: return b + (d - b) * (x - a) / (c - a)
    return P_[-1][1]
def rsec(x):                                                               # receiver half section at x: arch, flank, ledge, tapered keel
    t = rtop(x); w = 17.4 - 5.4 * max(0, (-x - 172) / 50) ** 1.7; f = w / 17.4; zb = -79 + 8 * max(0, min(1, (-x - 118) / 40)); r = min(17.4, max(7, t + 14.8)) if t > -8 else 7; r = max(4, min(r, 17.4)); zc = t - r
    a = [(max(.4, w * math.sin(q)), Vz(zc + r * math.cos(q))) for q in [math.pi / 2 * i / 9 for i in range(10)]]
    return a + [(w, Vz(-61.5)), (16.4 * f, Vz(-63)), (12.5 * f, Vz(-68.5)), (7 * f, Vz(zb + .8)), (.4, Vz(zb))]
def build_receiver():
    K, D, B, N2, N3, E, W, BR = M['rcv'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['wh'], M['brs']; p = []; F = 17.4
    XS = [178, 60, -60, -118, -130, -145, -158, -164, -170, -178, -184, -190, -196, -202, -207, -212, -216, -219, -222]
    b = sta([(U(x), rsec(x)) for x in XS], K, 0)
    DG = RP([(607, 300), (622, 309), (640, 325), (660, 350), (676, 378), (700, 409)], F); Lo = RP([(699, 416), (695, 425), (688, 432)], 12)
    pcut(b, [(U(200), Vz(40)), (DG[0][0], Vz(40))] + DG + Lo + [(Lo[-1][0], Vz(-95)), (U(200), Vz(-95))]); p.append(b)
    PN = RP([(946, 282), (783, 312), (777, 318), (776, 326), (778, 351), (783, 357), (895, 334), (904, 343), (956, 331), (962, 319), (968, 318)], F)
    def fl(P_, s, m, r=.42, d=.05): return strk([V3(u, v, s * (sk(rsec((PX0 - u) * MMPX), v) + d)) for u, v in dens(P_, 6)], r, m)
    for s in (1, -1):
        p += [fl(PN, s, E, .32), fl([(u - 1, v - 1.4) for u, v in PN[1:7]], s, B, .3)]
        sidecut(b, RP([(777, 326), (783, 316), (850, 303), (846, 341), (783, 354), (778, 350)], F), F - .7, s)
        op = RP([(900, 334), (958, 321), (954, 330), (905, 341)], F); sidecut(b, op, F - 3.4, s); p += [fl(cl(op), s, E, .28), plt(op, s, F - 3.6, B, .3)]
        lw = RP([(701, 408), (771, 393), (776, 389), (782, 386), (966, 347)], F); p += [fl(lw, s, E, .34), fl([(u, v + 1.6) for u, v in lw], s, B, .3)]
        p += [strk([V3(u, v, s * (F + .1)) for u, v in DG[2:]], .4, B), strk([V3(u + 1.6, v, s * (F + .06)) for u, v in DG[2:]], .28, E)]
        # brass button in its slot
        bt = RP([(715, 381), (725.5, 379), (725.5, 394), (715, 396.5)], F); sidecut(b, [(bt[0][0] - 4, bt[0][1] - 2), (bt[1][0] + 1, bt[1][1] - 2), (bt[2][0] + 1, bt[2][1] + 2), (bt[3][0] - 4, bt[3][1] + 2)], F - 2, s); p.append(cast(bt, 1.8, .7, BR, r=1.5, y=s * (F - .2)))
        sidecut(b, RP([(728, 384), (752, 378.5), (754, 380), (728, 387)], F), F - .8, s)
        # gear-compass badge
        c = R_(741.5, 335, F); PL_ = lambda P_: plt([(c[0] - a / MMPX, c[1] - z / MMPX) for a, z in P_], s, F, W, .14); n = 48
        for i in range(n):
            a, e = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; q = ((a + e) / 2 * 8 / (2 * math.pi) + .001) % 1; r_ = 23.2 if min(q, 1 - q) < .2 else 19.2
            p.append(PL_([(14.4 * math.cos(a), 14.4 * math.sin(a)), (r_ * math.cos(a), r_ * math.sin(a)), (r_ * math.cos(e), r_ * math.sin(e)), (14.4 * math.cos(e), 14.4 * math.sin(e))]))
        for k in range(4):
            a = k * math.pi / 2; L = 22 if k % 2 else 19.5
            for q in (1, -1): p.append(PL_([(0, 0), (4.6 * math.cos(a + q * math.pi / 4), 4.6 * math.sin(a + q * math.pi / 4)), (L * math.cos(a), L * math.sin(a))]))
            a += math.pi / 4; p.append(PL_([(3 * math.cos(a - .3), 3 * math.sin(a - .3)), (11 * math.cos(a), 11 * math.sin(a)), (3 * math.cos(a + .3), 3 * math.sin(a + .3))]))
        p.append(yc(c[0], c[1], 2.3, s, F - 1, F + .35, B, 20))
        p += [tfit('S/N GA.22A8T', (784, 368.5), (826, 359), F, s, W, 9), tfit('CAL 138A UTIL', (785, 380), (827, 370.5), F, s, W, 9)]
        q = R_(709, 422, 14); p += [yc(q[0], q[1], 3.0, s, 9, 14.6, N2, 18), yc(q[0], q[1], 1.3, s, 11, 14.8, B, 8)]; q = R_(870, 376, 14); p.append(yc(q[0], q[1], 2.4, s, 9, 14.4, N2, 16))
        # bolt track: dark pocket behind the moving brass handle
        tr = RP([(846, 322), (849, 311), (858, 306), (910, 296), (918, 301), (918, 310), (912, 318), (860, 330), (850, 328)], F); sidecut(b, ro(tr, 3, 2), F - 1.8, s); p += [fl(cl(tr), s, E, .28), plt(tr, s, F - 2.0, B, .3)]
    # rail
    zt = 27.4; xa, xb = 91, -156; r = bp(mm([(xa + 1.5, 24), (xa - 2, zt), (xb + 2, zt), (xb - 1.5, 24), (xb, 22), (xa, 22)]), 11.6, 2.0, D, 0); x = xa - 10.4
    while x > -106: pcut(r, mm([(x + 2.7, zt + 4), (x - 2.7, zt + 4), (x - 2.7, 24.2), (x + 2.7, 24.2)])); x -= 12.7
    p += [r, bp(mm([(xa - .5, 23), (xb + .5, 23), (xb + .5, 14), (xa - .5, 14)]), 9.2, .7, D, 0)]
    for s in (1, -1): p += [gl(mm([(xa, 23.2), (xb, 23.2)]), s, 10.9, .28, E), gl(mm([(xa - 1, 17.2), (xb + 1, 17.2)]), s, 9.25, .3, B)] 
    # round trigger guard, hollow
    go = [(778, 408), (786, 413), (792, 424), (800, 435), (808, 439), (820, 440.5), (834, 437), (846, 432), (855, 421), (858, 408), (856, 392)]; gi = [(808, 402), (806.5, 414), (807.5, 427), (812, 434), (820, 435), (832, 431), (841, 423), (846, 412), (845, 400), (840, 394)]
    g = cast(ro(RP(go, 3), 14, 4), 5.4, 1.4, D, r=1); pcut(g, ro(RP(gi, 5), 12, 4)); p.append(g)
    p.append(bp(RP([(850, 392), (892, 383), (899, 379), (907, 372), (913, 363), (850, 380)], 0), 12.4, 1.6, M['grp2'], 0))
    return J('Receiver', [o for o in p if o])

def build_bolt():
    BR, N3, B = M['brs'], M['gy3'], M['blk']; p = []; F = 17.4
    for s in (1, -1):
        o = ro(RP([(850, 319), (853, 311), (860, 308), (908, 298.5), (915, 301), (917, 307), (911, 315), (862, 326), (853, 326)], F), 4, 3); q = cast(o, 2.3, .6, BR, r=2, y=s * (F + .1)); sl = ro(RP([(857, 316), (889, 309.5), (893, 312), (890, 315.5), (860, 321)], F), 2, 2); sidecut(q, sl, F + .5, s)
        p += [q, plt(sl, s, F + .3, B, .25), cast(RP([(858, 317), (869, 314.5), (869, 319), (860, 321)], F), 1.7, .4, N3, r=1, y=s * (F + .3)), bx(min(a for a, _ in o) + 6, min(a for a, _ in o) + 40, *sorted((s * 4, s * 16.2)), Vz(-14), Vz(-22), N3, .4)]
    p.append(bx(min(a for a, _ in o) + 6, min(a for a, _ in o) + 40, -5, 5, Vz(-14), Vz(-22), N3, .4))
    return J('Bolt', [o for o in p if o])

def build_sights():
    D, B, N2, N3, E, BR = M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg'], M['brs2']; Y_ = 12.4; p = []
    e_ = [(873, 268), (873, 250), (885, 236), (886.5, 220), (889, 217), (894, 217), (900, 226), (905, 237), (905, 258)]; q = RP(e_, Y_); hc = R_(893, 230.5, Y_)
    p.append(bp(mm([(-108, 30), (-152, 30), (-152, 24), (-108, 24)]), 12.0, 1.0, D, 0))
    for s in (1, -1):
        o = cast([(q[0][0], Vz(20))] + q[1:-1] + [(q[-1][0], Vz(20))], 1.7, .6, D, r=1.6, y=s * (Y_ - 1.7)); a = R_(890, 249, Y_)
        p += [o, gl(q[1:-1], s, Y_ + .02, .3, E)] + hexs(*hc, s, Y_, 2.8) + [yc(a[0], a[1], 2.2, s, Y_ - 1, Y_ + .5, BR, 16), yc(a[0], a[1], .9, s, Y_, Y_ + .7, B, 8)]
    # sloped front ramp + aperture leaf between the ears
    p.append(bp(mm([(-106, 24), (-108, 31), (-121, 35.5), (-130, 35.5), (-130, 24)]), 11.2, 1.0, D, 0)); lf = bp(mm([(-126, 34), (-126, 48), (-129.4, 49), (-131, 48), (-131, 34)]), 8.6, .6, D, 0); cut(lf, gbox('ah', -140, -116, -2.6, 2.6, 40, 45.2)); p.append(lf)
    p.append(xtube('ap', [(U(-124.6), 2.5), (U(-124.6), 4.4), (U(-132.4), 4.4), (U(-132.4), 2.5), (U(-124.6), 2.5)], 0, Vz(42.6), N3, 28))
    return J('Sights', [o for o in p if o])

def ip(L_, v):
    for (a, b), (c, d) in zip(L_, L_[1:]):
        if b <= v <= d: return a + (c - a) * (v - b) / ((d - b) or 1)
    (a, b), (c, d) = (L_[0], L_[1]) if v < L_[0][1] else (L_[-2], L_[-1]); return a + (c - a) * (v - b) / ((d - b) or 1)
def build_grip():
    O_, R, B, E, BR = M['grp2'], M['rub'], M['blk'], M['edg'], M['brs']; p = []
    FR = RP([(850, 385), (853, 410), (853, 437), (857, 453), (861, 470), (866, 490), (870, 506)], -9); BK = RP([(915, 374), (904, 386), (901, 402), (906, 418), (916, 436), (923, 460), (928, 490), (929, 503)], 9)
    v0, v1 = Vz(-74), Vz(-176)
    def WD(v): f = (v - v0) / (v1 - v0); return 12.5 + 2.4 * math.sin(max(0, min(1, f)) * math.pi * .9) + 1.2 * f
    def shp(v, q, g=0):
        a, b, w = ip(FR, v) - g, ip(BK, v) + g, WD(v) + g * MMPX; return (a + b) / 2 - (b - a) / 2 * math.copysign(abs(math.cos(q)) ** .78, math.cos(q)), w * math.copysign(abs(math.sin(q)) ** .78, math.sin(q))
    def loft_(va, vb, g, m, tilt=0, n=18):
        bm = bmesh.new(); Rg = []
        for k in range(n):
            v = va + (vb - va) * k / (n - 1); r = []
            for j in range(32): q = 2 * math.pi * j / 32; u, y = shp(v, q, g); r.append(bm.verts.new((X(u), y, Z(v + tilt * math.cos(q) * k / (n - 1)))))
            Rg.append(r)
        for A, C in zip(Rg, Rg[1:]):
            for j in range(32): bm.faces.new((A[j], A[(j + 1) % 32], C[(j + 1) % 32], C[j]))
        bm.faces.new(Rg[0]); bm.faces.new(Rg[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('gp', bm), m)
    ED = RP([(888, 434), (888, 455), (903, 503)], 12); VB = [R_(858, a, 0)[1] for a in (437, 454.5, 470)]; NR, NC = 62, 64
    def zone(u, v): return v > VB[0] and u < ip(ED, v)
    def off(u, v):
        if not zone(u, v): return 0
        k = 2 if v > VB[2] else 1 if v > VB[1] else 0; e = min(abs(v - b) for b in VB); return (1.5, 1.0, .5)[k] - (1.6 if e < 1.6 else 0)
    bm = bmesh.new(); Rg = []
    for k in range(NR):
        v = v0 + (v1 - v0) * k / (NR - 1); q_ = []
        for j in range(NC): q = 2 * math.pi * j / NC; dv = 9 * math.cos(q) * k / (NR - 1); u, y = shp(v, q); u, y = shp(v, q, off(u, v + dv)); q_.append(bm.verts.new((X(u), y, Z(v + dv))))
        Rg.append(q_)
    for A, C in zip(Rg, Rg[1:]):
        for j in range(NC):
            fc = bm.faces.new((A[j], A[(j + 1) % NC], C[(j + 1) % NC], C[j])); c = fc.calc_center_median(); fc.material_index = int(zone(PX0 - c.x / MMPX, PY0 - c.z / MMPX))
    bm.faces.new(Rg[0]); bm.faces.new(Rg[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); p.append(two(bm, 'gp', O_, R))
    def hy(u, v):
        a, b, w = ip(FR, v), ip(BK, v), WD(v); c = max(-.98, min(.98, ((a + b) / 2 - u) / ((b - a) / 2))); q = abs(c) ** (1 / .78); return w * max(.05, 1 - q * q) ** .39
    def lay(P_, s, m, r=.4, d=.05): return strk([V3(u, v, s * (hy(u, v) + d)) for u, v in dens(P_, 5)], r, m)
    PN = ro(RP([(891, 440), (891, 436), (895, 433), (907, 431), (911, 433), (926, 488), (925, 497), (921, 500), (909, 503), (905, 500), (895, 465)], 13), 2, 2)
    us, vs = [a for a, _ in PN], [b for _, b in PN]; cu, cv = sum(us) / len(us), sum(vs) / len(vs); IN = [((a - cu) * .78 + cu, (b - cv) * .88 + cv) for a, b in PN]
    for s in (1, -1):
        p.append(lay([(ip(ED, v) + .4, v) for v in (VB[0], VB[1], VB[2], v1 - 4)], s, B, .6))
        p += [lay(cl(PN), s, B, .75), lay([(u + 1.2, v + 1.2) for u, v in PN[:14]], s, E, .28)]
        p.append(cast(RP([(858, 377), (878, 373), (879, 377), (873, 382.5), (857, 384)], 13), 1.5, .5, BR, r=1.4, y=s * 12.6))
    p += [loft_(v1 - 2, v1 + 9, 3.0, M['od'], 8, 5), loft_(v1 - 3, v1 - 1, 2.0, B, 8, 3)]
    return J('Grip', [o for o in p if o])

def build_stock():
    O_, OD, D, B, E, W = M['ol'], M['od'], M['dk'], M['blk'], M['edg'], M['wh']; p = []
    TP = RP([(944, 284), (950, 274), (957, 268), (965, 262.5), (975, 258), (985, 254.5), (1000, 251), (1030, 245.5), (1062, 239.5), (1078, 239)], 0); BT = RP([(940, 362), (970, 352), (1010, 359), (1040, 364), (1062, 367.5), (1078, 369)], 0)
    f = lambda L_, u: ip([(b, a) for a, b in L_], u); u0, uE = TP[0][0], R_(1092, 300, 0)[0]
    def hw(u): t = (u - u0) / (uE - u0); return 11.4 + 5.4 * max(0, min(1, (t - .1) / .34)) + 2.6 * max(0, t - .5)
    def pr(u, g=0, e=None): e = e or 2.3 + min(1.6, max(0, u - u0) * .012); return osec_(f(TP, u) - g, f(BT, u) + g, hw(u) + g * MMPX, e)
    US = sorted([u0 + (uE + 4 - u0) * k / 24 for k in range(25)] + [q[0] for q in TP[1:7]])
    b = sta([(u, pr(u)) for u in US], O_, 0)
    RE = RP([(1077, 239), (1086, 243), (1091, 253), (1091.5, 266), (1089, 290), (1088, 312), (1089.5, 338), (1089, 358), (1085, 366), (1077, 369.5)], 16); pcut(b, [(RE[0][0], RE[0][1] - 30)] + RE + [(RE[-1][0], RE[-1][1] + 30), (uE + 60, RE[-1][1] + 30), (uE + 60, RE[0][1] - 30)]); p.append(b)
    def y_(u, v): return sk(pr(u), v)
    def ln(P_, s, m, r=.42, d=.05): return strk([V3(u, v, s * (y_(u, v) + d)) for u, v in dens(P_, 6)], r, m)
    def dr(P_, s, m, t=.35):
        o = plt(P_, s, 30, m, .1); ym = [abs(q.co.y) for q in o.data.vertices]; c = (min(ym) + max(ym)) / 2
        for q in o.data.vertices: q.co.y = s * (y_(PX0 - q.co.x / MMPX, PY0 - q.co.z / MMPX) + (t if abs(q.co.y) > c else -.8))
        o.data.update(); return o
    # butt pad: separate darker shell behind a curved gap
    ps = RP([(1067, 240), (1076, 248), (1080, 262), (1080.5, 300), (1080, 345), (1075, 360), (1066, 368)], 16); ua = ps[0][0] - 8
    pad = sta([(ua + (uE + 6 - ua) * k / 8, pr(ua + (uE + 6 - ua) * k / 8, .9)) for k in range(9)], M['pad'], 0); RQ = [(a + 1.2, v) for a, v in RE]
    pcut(pad, [(RQ[0][0], RQ[0][1] - 30)] + RQ + [(RQ[-1][0], RQ[-1][1] + 30), (uE + 90, RQ[-1][1] + 30), (uE + 90, RQ[0][1] - 30)]); pcut(pad, [(ua - 50, ps[0][1] - 30), (ps[0][0], ps[0][1] - 30)] + ps + [(ps[-1][0], ps[-1][1] + 30), (ua - 50, ps[-1][1] + 30)]); p.append(pad)
    for s in (1, -1):
        A = RP([(986, 261.5), (989, 264), (992, 268), (995, 280), (995.5, 296), (998, 302), (1003, 305.5), (1040, 307), (1068, 308.5), (1074, 304), (1077, 299)], 15); p += [ln(A, s, B, .8), ln([(u + 1.4, v + 1.4) for u, v in A[3:9]], s, E, .26)]
        A = RP([(974, 318.5), (1010, 320), (1064, 322), (1071, 325), (1073, 332), (1071.5, 352), (1067, 363), (1061, 366)], 15); p += [ln(A, s, B, .8), ln([(u, v + 1.8) for u, v in A[:3]], s, E, .26)]
        A = ro(RP([(1073, 271), (1076, 270), (1075.5, 297), (1072.5, 298)], 17), 1, 2); sidecut(b, A, 14, s); p += [ln(cl(A), s, B, .5), dr(A, s, B, .12)]
        A = ro(RP([(969.5, 300), (975, 299), (974, 334), (969.5, 337)], 14), 2, 2); pcut(b, A) if s > 0 else None; p += [dr(A, s, B, .12), ln(cl(A), s, B, .5), cast(RP([(976, 301), (980.5, 303), (980.5, 330), (976, 333)], 14), 1.6, .6, OD, r=2, y=s * 12.6)]
        A = ro(RP([(1052, 327), (1065, 330), (1064, 347), (1049, 347)], 17), 1.5, 2); sidecut(b, A, 13.6, s); p += [ln(cl(A), s, B, .45), ln(RP([(1055, 328), (1052, 346)], 17), s, E, .4), cast(RP([(1055.5, 330), (1062, 331.5), (1061, 345), (1053.5, 345)], 17), 1.6, .5, OD, r=1.5, y=s * 14.6)]
        for dx, w_, m in ((0, 1.0, W), (10.5, .62, M['wh2'])):
            p += [dr(RP([(1044 + dx, 289), (1053 + dx, 273), (1053 + dx + 7 * w_, 271), (1044 + dx + 7 * w_, 288.6)], 17), s, m), dr(RP([(1044 + dx, 289), (1044 + dx + 7 * w_, 288.6), (1050 + dx + 9 * w_, 301), (1051.5 + dx, 302.5)], 17), s, m)]
    p.append(sta([(u, pr(max(u, u0), .9)) for u in (u0 - 8, u0 + 4)], D, 0))
    return J('Stock', [o for o in p if o])

def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('bus_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#a9a69c', edge=1.1, scratch=.3, dirt=.45, patch=.3, pits=.0, rust=.0), **k}, seed=sd)
    M['ol'] = W_('ol', '#6b6a4e', '#5c5b42', 76201, metal=.35, rough=.38, wear='#b9b59a', edge=1.2, dirt=.55, patch=.2); M['ol2'] = W_('ol2', '#5f5d48', '#4a4837', 76202, metal=.4, rough=.45, wear='#a8a48c', dirt=.8)
    M['od'] = W_('od', '#4a4836', '#3d3b2c', 76203, metal=.4, rough=.48, wear='#8d8876'); M['pmp'] = W_('pmp', '#504e3d', '#383629', 76204, metal=.15, rough=.62, wear='#8f8b74', edge=1.3, dirt=1.0, patch=.5)
    M['rcv'] = W_('rcv', '#5a5955', '#4a4946', 76205, metal=.6, rough=.34, wear='#a29f97', edge=1.3, scratch=.7); M['dk'] = W_('dk', '#40403f', '#333332', 76206, rough=.42, wear='#8d8a82', edge=1.2)
    M['blk'] = W_('blk', '#121211', '#0d0d0c', 76207, metal=.3, rough=.6, wear='#3a3936', edge=.4); M['bst'] = W_('bst', '#4a4a4c', '#3c3c3e', 76208, rough=.32, wear='#b4b2aa', edge=1.4); M['rub'] = W_('rub', '#2e2e29', '#252521', 76209, metal=0, rough=.7, wear='#55534a', edge=.6, scratch=.2)
    M['grp2'] = W_('grp2', '#55523f', '#434132', 76210, metal=.1, rough=.6, wear='#878470', edge=1.0, dirt=.9, patch=.5); M['pad'] = W_('pad', '#4b4938', '#3e3c2e', 76211, metal=0, rough=.66, wear='#7a7764', edge=.8, dirt=.8)
    M['gy2'] = W_('gy2', '#3f3e3b', '#343330', 76212, rough=.4); M['gy3'] = W_('gy3', '#8a8880', '#74726b', 76213, rough=.32, wear='#d6d3ca'); M['edg'] = W_('edg', '#9a978a', '#858277', 76214, metal=.4, rough=.45, edge=.3, scratch=.1)
    M['brs'] = W_('brs', '#8f7b57', '#75643f', 76215, metal=.75, rough=.4, wear='#cfb585', edge=1.0, dirt=.7); M['brs2'] = W_('brs2', '#7c6a4c', '#665638', 76216, metal=.8, rough=.42, wear='#b8a27a')
    M['wh'] = W_('wh', '#d6d5cd', '#c6c5bc', 76217, metal=0, rough=.55, wear='#8a897f', edge=.3, scratch=.5, dirt=.3, patch=.12); M['wh2'] = W_('wh2', '#a8a797', '#8f8d78', 76218, metal=0, rough=.55, wear='#6a6748', edge=.4, patch=.5)
    M['bez'] = W_('bez', '#4e4d42', '#403f36', 76219, metal=.6, rough=.4, wear='#b6b3a4', edge=1.6, dirt=.7)
    M['gvd'] = W_('gvd', '#26251e', '#1c1b16', 76220, metal=.05, rough=.75, wear='#45433a', edge=.4)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Receiver', build_receiver), ('Pump', build_pump), ('Stock', build_stock), ('Grip', build_grip), ('Sights', build_sights), ('Bolt', build_bolt)): O[n] = f(); O[n].name = n
    tg = ro(RP([(832, 396), (834, 408), (831, 421), (836.5, 422.5), (842, 413), (844.5, 404), (843, 394)], 2.6), 5, 3)
    O['Trigger'] = join('Trigger', [cast(tg, 2.7, .8, M['brs'], r=1.6), bx(R_(835, 398, 0)[0], R_(844, 398, 0)[0], -2.2, 2.2, R_(838, 384, 0)[1], R_(838, 399, 0)[1], M['brs2'], .4)]); O['Trigger'].name = 'Trigger'
    tri_report(O)
    return finish(O, 'Buster', {}, {'Pump': P3(U(217), Vz(-64)), 'Trigger': P3(*R_(838, 393, 0)), 'Bolt': P3(U(-120), Vz(-18))})
