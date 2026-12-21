# COMPACT KILLER v2 parts (exec'd by build_cpk.py). Levelled trace of the angled art (refs/myth/cpk_side.png, grids cpk_h0..h3, raw grids cpk_g1..g5 mapped with T_). Widths are inferred: the art shows one flank.
# Moving: RecoilSlide (engraved shroud), SpinCore (clear collar) carrying PlasmaGalaxy, Trigger, Mag (foot block and body up the grip).
_jf = open(os.path.join(_d, 'jjr_parts.py'), encoding='utf8').read()
exec(_jf.split("\ndef build_muzzle")[0])
exec(_jf[_jf.index("def acan("):_jf.index("\nPAN = ")])
K, BV = 0.0, 199
CV, CR = 190, 18.6                                                          # galaxy chamber axis and radius (mm)
def T_(u, v): s = (4386 - u) / 4346; return (40 - 4346 * math.log(s), (v - 27.6) / s + 27.6)         # raw photo px -> levelled px
RN = dict(RN)
for k_, v_ in {'f': (((0, 0), (0, 1)), ((0, .45), (.8, .1)), ((0, .75), (.8, .4))), 'k': (((.8, 0), (.1, .5), (.8, 1)), ((.1, .2), (.1, .8))), 'w': (((.1, 0), (.1, 1)), ((.1, 0), (.8, .25), (.1, .5))), 'n': (((.4, 0), (.4, 1)), ((.05, .35), (.8, .65))), 'j': (((.5, 0), (.05, .3), (.45, .55)), ((.45, .42), (.9, .7), (.4, 1))), 'p': (((.1, 0), (.1, 1)), ((.1, 0), (.5, .2), (.85, 0)), ((.1, 1), (.5, .8), (.85, 1))), 'z': (((.45, 0), (.45, 1)), ((0, 0), (.45, .45), (.9, 0))),
               's': (((.8, 0), (.15, .35), (.75, .6), (.1, 1)),), 'b': (((.1, 0), (.1, 1)), ((.1, 0), (.75, .25), (.1, .5), (.75, .75), (.1, 1))), 'e': (((.05, 1), (.05, 0), (.45, .35), (.85, 0), (.85, 1)),), 'm': (((0, 1), (0, 0), (.9, .5)), ((.9, 1), (.9, 0), (0, .5))), 'l': (((.15, 1), (.15, 0), (.75, .35)),)}.items(): RN[k_] = v_
def TL(P_): return [T_(*p) for p in P_]
SL = [(3, 121), (9, 123), (15, 129.5), (20.2, 143), (23.6, 168), (23.8, 250), (20.6, 272)]                    # slide shroud half section
fS = lambda u, v: max(4, sk(SL, v)) + .28
FY = 22.4                                                                   # frame flank
GY = 17.0                                                                   # grip panel plane
def ln(P_, w, s, y, m, h=.4, Q=None, f=None, t=1.0):                        # engraved line, optionally kept inside polygon Q and laid on skin f
    P_ = dens(P_, 6) if len(P_) == 2 and Q else P_; R = []; cur = []
    for p in P_:
        if Q is None or inpoly(Q, *p): cur.append(p)
        else: R.append(cur); cur = []
    R.append(cur); o = [ribbon(c, w, s, y, m, h, t) for c in R if len(c) > 1]; return [drape(q, f, y) if f else q for q in o if q]
def ring(u, v, r, w, s, y, m, Q=None, f=None, ry=None, n=64): return ln([(u + r * math.cos(6.28319 * k / n), v + (ry or r) * math.sin(6.28319 * k / n)) for k in range(n + 1)], w, s, y, m, .4, Q, f)
def glyph(c, u, v, h, a, w, s, y, m, f=None):                               # one rune turned by angle a about its centre
    ca, sa = math.cos(a), math.sin(a); o = []
    for q in RN.get(c.lower(), RN['r']): o += ln([(u + ((x - .5) * .7 * ca - (z - .5) * sa) * h, v + ((x - .5) * .7 * sa + (z - .5) * ca) * h) for x, z in q], w, s, y, m, .4, None, f)
    return o
def stars(N_, L_, s, y, m, f=None, r=4.2, w=.55, Q=None):                   # constellation: (u, v, size, kind) nodes joined by links
    o = []
    for a, b in L_: o += ln([N_[a][:2], N_[b][:2]], w, s, y, m, .35, Q, f)
    for n in N_:
        u, v = n[0], n[1]; k = n[2] if len(n) > 2 else 1
        if Q and not inpoly(Q, u, v): continue
        q = [ribbon([(u - r * k * math.cos(t), v - r * k * math.sin(t)), (u + r * k * math.cos(t), v + r * k * math.sin(t))], .5 * k ** .5, s, y, m, .5) for t in (.2, .985, 1.77, 2.556)] if k > .8 else [plt(circ2(u, v, r * .62 * max(k, .35), 7), s, y, m, .5)]
        o += [drape(x, f, y) if f else x for x in q if x]
    return o
def dust(Q, n, seed, s, y, m, f=None, r=(.5, 1.25)):
    g = random.Random(seed); us = [p[0] for p in Q]; vs = [p[1] for p in Q]; o = []
    while len(o) < n:
        p = (g.uniform(min(us), max(us)), g.uniform(min(vs), max(vs)))
        if inpoly(Q, *p): q = plt(circ2(*p, g.uniform(*r), 5), s, y, m, .4); o.append(drape(q, f, y) if f else q)
    return o
def lf(R, m):                                                               # skin a list of equal rings, capped
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in R]; n = len(R[0])
    for A, B in zip(V, V[1:]):
        for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    bm.faces.new(V[0]); bm.faces.new(V[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('lf', bm), m)
def tub(P_, y, r, m, seg=10, n=6): return mat(tube_path('tb', [Vector((X(p[0]), y if len(p) < 3 else p[2], Z(p[1]))) for p in cr2(P_, n)], r, m, seg), m)
def hexa(u, v, r, s, y, m):                                                 # own foundry seal: hexagon with nested triangles
    H_ = [(u + r * .86 * math.sin(t), v - r * math.cos(t)) for t in [1.0472 * k for k in range(6)]]; o = [ribbon(cl(H_), .75, s, y, m, .5)]
    for f in (.80, .56, .30): o.append(ribbon(cl([(u, v - r * f), (u + r * .86 * f, v + r * .5 * f), (u - r * .86 * f, v + r * .5 * f)]), .6, s, y, m, .5))
    return o + [ribbon([H_[a], (u + r * .69 * x, v + r * z)], .5, s, y, m, .5) for a, x, z in ((0, 0, -.8), (2, 1, .4), (4, -1, .4), (1, 1, .4), (5, -1, .4), (3, -1, .4), (3, 1, .4))]

def build_barrel():
    L, D, E = M['lil'], M['gy2'], M['drk']; p = []
    p += [lathe_('b1', [(62, 35), (62, 44), (65, 46.5), (150, 46.5), (152, 44), (760, 44), (760, 0), (200, 0), (200, 35), (62, 35)], BV, L, 44), lathe_('b2', [(70, 35.2), (70, 33.6), (196, 33.6), (196, 35.2), (70, 35.2)], BV, M['vio'], 36), lathe_('b3', [(120, 46), (120, 49), (128, 49), (128, 46), (120, 46)], BV, D, 40)]
    for k in range(6): p.append(skinline([(72 + 70 * t / 10, k * 1.047 + t / 10 * .8) for t in range(11)], BV, 33.4, L, .35))
    return J('Barrel', [q for q in p if q])

def build_slide():
    C, G, E = M['cfb'], M['gld'], M['drk']; p = []
    NOSE = [(36, 119), (782, 119), (782, 271.5), (134, 271.5), (72, 175)]
    b = xpr(SL, 30, 784, C, 0); cut(b, xpr([(5, 127), (12, 133), (17, 146), (20.2, 169), (20.4, 250), (17.6, 280)], 20, 230, E, 0)); p.append(clip_(b, NOSE, .7, C))
    # gold end band, bevelled both sides
    p += [xpr([(w + d, v if v > 200 else v - d * 2.4) for w, v in SL[:-1]] + [(20.8 + d, 271.5)], a, c, G, .5) for a, c, d in ((779, 784, .5), (784, 795, 1.3), (795, 799, .5))]
    for s in (1, -1):
        A = lambda P_, w=.6, Q=None, h=.4: p.extend(ln(P_, w, s, 5, G, h, Q, fS))
        NP = [(38, 122.5), (74, 176), (135, 271)]; A(dens(NP, 12), 2.0, None, .7); A([(134, 270), (780, 270)], 1.3, None, .6); A([(141, 264), (520, 264)], .3)
        # great chart: half disc hanging from the top edge
        Q = [(60, 123), (560, 123), (560, 268), (140, 268)]; cu, cv = 320, 84
        for r, w in ((178, .85), (173, .55), (161, .5), (156, .6), (121, .5), (93, .5), (88.5, .5), (57, .5), (44, .5), (40, .6)): p.extend(ring(cu, cv, r, w, s, 5, G, Q, fS, None, 96))
        g = random.Random(5)
        for k in range(110): t = .22 + 2.70 * k / 109; a = (cu + (167 + g.uniform(-3.4, 3.4)) * math.cos(t), cv + (167 + g.uniform(-3.4, 3.4)) * math.sin(t)); p.append(drape(plt(circ2(*a, g.uniform(.4, .9), 5), s, 5, G, .35), fS, 5)) if inpoly(Q, *a) else None
        for t in (.78, 1.571, 2.36): A([(cu + r * math.cos(t), cv + r * math.sin(t)) for r in (57, 80, 105, 130, 156)], .5, Q)
        for t in (.30, .52, 1.05, 1.31, 1.83, 2.09, 2.62, 2.84): A([(cu + 156 * math.cos(t), cv + 156 * math.sin(t)), (cu + 161 * math.cos(t), cv + 161 * math.sin(t))], .5, Q)
        p.extend(ring(cu, 252, 10, .6, s, 5, G, None, fS, None, 24)); p.extend(ring(cu, 252, 7, .4, s, 5, G, None, fS, None, 20)); A([(cu, 246), (cu, 264)], .6); A([(cu - 4, 258), (cu + 4, 258)], .5)
        C_ = [([(188, 132), (189, 152), (212, 165, .6), (221, 189)], [(0, 1), (1, 2), (2, 3)]), ([(214, 128, .7), (217, 144), (232, 146), (235, 158, .7)], [(0, 1), (1, 2), (2, 3)]), ([(242, 205), (256, 203, .7), (252, 219), (276, 219), (299, 220, .7), (303, 238)], [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (4, 5)]),
              ([(283, 184), (277, 199), (299, 205), (310, 200, .7), (304, 190)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]), ([(353, 193), (367, 192, .7), (359, 206), (379, 182, .7), (380, 190)], [(0, 1), (0, 2), (1, 2), (1, 4), (3, 4)]), ([(352, 232, .7), (368, 226, .7), (377, 216), (402, 217), (409, 194)], [(0, 1), (1, 2), (2, 3), (3, 4)]),
              ([(409, 134, .7), (414, 147), (427, 140, .7), (412, 163, .7)], [(0, 1), (1, 2), (1, 3)]), ([(441, 141, .7), (448, 154), (436, 169, .7), (455, 156, .6)], [(0, 1), (1, 2), (1, 3)])]
        for N_, L_ in C_: p.extend(stars(N_, L_, s, 5, G, fS, 3.4, .5))
        for c, u, v, a in (('R', 296, 158, .12), ('M', 344, 158, -.12), ('A', 250, 132, .5), ('T', 388, 130, -.5)): p.extend(glyph(c, u, v, 16, a, .65, s, 5, G, fS))
        # second chart: sunrise dial
        Q = [(520, 123), (777, 123), (777, 267), (520, 267)]; cu, cv = 672, 264
        for r, w in ((136, .8), (125, .5), (121, .5), (100, .5), (95.5, .5)): p.extend(ring(cu, cv, r, w, s, 5, G, Q, fS, None, 96))
        for k, c in enumerate('FUTHARKGWNIJPZSTBEM'): t = math.pi * (k + .6) / 19.2; a = (cu - 110.5 * math.cos(t), cv - 110.5 * math.sin(t)); p.extend(glyph(c, *a, 12, t - 1.571, .55, s, 5, G, fS)) if inpoly(Q, *a) and a[0] < 770 and k != 9 else None
        p.extend(ring(cu, cv - 110.5, 8, .6, s, 5, G, None, fS, None, 20)); A([(cu + 2 + 5.5 * math.cos(t), cv - 111 + 5.5 * math.sin(t)) for t in [.9 + 4.4 * k / 10 for k in range(11)]], .9)
        for t in (.45, 1.10, 2.04, 2.69): A([(cu - r * math.cos(t), cv - r * math.sin(t)) for r in (100, 121)], .45, Q)
        ic = (682, 232); R2 = 64; p.extend(ring(*ic, R2, .7, s, 5, G, Q, fS)); p.extend(ring(*ic, R2 - 6, .5, s, 5, G, Q, fS)); D_ = [(ic[0] + (R2 - 6) * math.cos(t), ic[1] + (R2 - 6) * math.sin(t)) for t in [6.2832 * k / 40 for k in range(40)]]; D_ = [q for q in D_ if q[1] < 266] or D_
        for k in range(60): t = 6.2832 * k / 60; A([(ic[0] + (R2 - 5.5) * math.cos(t), ic[1] + (R2 - 5.5) * math.sin(t)), (ic[0] + (R2 - 1) * math.cos(t), ic[1] + (R2 - 1) * math.sin(t))], .4) if ic[1] + R2 * math.sin(t) < 266 else None
        sc = (676, 266); p.extend(ring(*sc, 27, .6, s, 5, G, Q, fS, None, 40)); p.extend(ring(*sc, 11.5, .6, s, 5, G, Q, fS, None, 26))
        for k in range(1, 18): t = math.pi * k / 18; e = 52 if k % 2 else 40; A([(sc[0] - r * math.cos(t), sc[1] - r * math.sin(t)) for r in (28, e)], .5, D_ + [(ic[0] - 60, 266)][:0])
        p.extend(ring(680, 203, 12.5, .6, s, 5, G, None, fS, None, 28)); A(cr2([(655, 213), (672, 208), (692, 201), (706, 190)], 4), .5); A(cr2([(655, 213), (668, 203), (690, 196), (706, 190)], 4), .4)
        for N_, L_ in (([(668, 186, .7), (704, 188), (728, 206), (734, 192, .6)], [(1, 2), (2, 3)]), ([(640, 210, .7), (632, 226), (648, 236, .6)], [(0, 1), (1, 2)]), ([(714, 218, .7), (727, 232), (708, 232, .6)], [(0, 1), (1, 2)])): p.extend(stars(N_, L_, s, 5, G, fS, 3, .45))
        p.extend(dust([(630, 180), (735, 180), (740, 230), (625, 230)], 34, 7, s, 5, G, fS, (.4, 1.0)))
    return J('RecoilSlide', [q for q in p if q])

def build_frame():
    C, G, E, L, PP_ = M['cfb'], M['gld'], M['drk'], M['lil'], M['plq']; p = []
    FR = [(14, 268), (FY, 274), (FY, 338), (17.6, 356), (13, 380), (8, 396)]
    OUT = [(74, 266), (1440, 266), (1420, 300), (1398, 344), (1240, 344), (1206, 356), (1192, 378), (1188, 424), (1150, 428), (1150, 396), (742, 392), (700, 368), (664, 338), (640, 327), (78, 327), (70, 320), (70, 272)]
    b = xpr(FR, 60, 1450, C, 0); p.append(clip_(b, OUT, .9, C))
    cut(p[0], bp([(40, 262), (112, 262), (112, 340), (40, 340)], 7.5, 1, E, 0))                      # forked nose
    for s in (1, -1): p.append(bp([(69, 268), (76, 266), (110, 266), (110, 272), (78, 272), (74, 276), (74, 322), (69, 318)], 2.2, .5, L, s * 19.6))
    p += [xpr([(13, 327), (17.5, 327), (15, 350), (7, 378), (5, 378)], 650, 700, L, .6), bp([(640, 326), (700, 367), (742, 391), (742, 382), (706, 356), (664, 326)], 18.8, .6, L, 0)]
    p.append(limb([(1180, 400, 30, 46), (1186, 350, 32, 48), (1210, 322, 26, 52), (1250, 318, 25, 54), (1330, 318, 25, 54), (1400, 318, 24, 50), (1412, 318, 18, 40)], C, 18, 0, 3))      # rounded arm under the chamber
    p += [bp([(1396, 346), (1404, 330), (1420, 282), (1434, 268), (1440, 268), (1438, 330), (1424, 350), (1404, 356)], 20.5, 1.2, L, 0), bp([(1385, 342), (1412, 342), (1412, 356), (1395, 362), (1380, 360)], 12, 1, L, 0), bp([(1330, 340), (1390, 340), (1380, 360), (1336, 360), (1322, 350)], 10, 1.5, L, 0)]
    # rear slide block between the shroud band and the hood
    RB = [(4, 133), (10, 134.5), (15.4, 141), (18.8, 153), (20, 168), (20, 262), (18, 269)]; p.append(xpr(RB, 770, 1032, C, 1.2))
    # hood stepping up to the sight, front bracket of the chamber
    HD = [(8, 106), (16.5, 110), (23, 123), (26, 144), (26, 260), (24, 268)]; h = xpr(HD, 1000, 1100, C, 0); p.append(clip_(h, [(1012, 139), (1042, 106), (1100, 104), (1100, 268), (1012, 268)], 1.4, C))
    h = xpr([(9, 104.5), (17.5, 108.5), (24, 122), (27, 144), (27, 268)], 1098, 1140, M['cfs'], 1.0); p.append(h)
    BA = [(9.6, 104), (18.1, 108), (24.7, 121.6), (27.7, 144), (27.7, 268)]
    for a, c in ((1096, 1101), (1136, 1142)): p.append(xpr(BA, a, c, G, .5))
    rb = xpr([(8, 117), (17, 121), (24, 134), (27, 154), (27, 268)], 1388, 1440, M['cfs'], 1.2); p.append(rb); p += [xpr([(8.8, 116), (17.8, 120), (24.9, 133.5), (27.9, 154), (27.9, 268)], a, c, G, .7) for a, c in ((1383, 1400), (1436, 1442))]
    sill = xpr([(22, 252), (26.6, 252), (26.6, 268), (22, 268)], 1136, 1390, G, .8); p += [sill, xpr([(21, 262), (27.6, 264), (27.6, 269), (21, 269)], 1096, 1442, G, .5), xpr([(19, 252), (20, 254), (20, 268), (12, 268)], 1136, 1392, E, 0)]
    p += [xpr([(7, 124), (15, 128), (21.5, 139), (24.6, 158), (24.6, 262), (22, 266)], 1440, 1446, M['cfs'], 1.2), lathe_('cb', [(1138, 0), (1138, 63), (1148, 63), (1148, 0)], CV, G, 48), lathe_('cc', [(1374, 0), (1374, 56), (1386, 61), (1390, 61), (1390, 0)], CV, M['vio'], 44)]
    for k in range(3): p += [ribbon([(1446, 0)], .5, 1, 1, G)] if 0 else []
    for s in (1, -1):
        Y = FY; a = lambda q: p.extend([x for x in q if x]); OU = [(92, 278), (197, 278), (203, 306), (318, 306), (323, 278), (1420, 278), (1404, 296), (1245, 296), (1218, 300), (1196, 316), (1176, 338), (1158, 358), (722, 358), (700, 332), (686, 320), (668, 316), (92, 316)]
        a([ribbon(cl(dens(OU, 3)), 1.25, s, Y, G, .55), ribbon([(206, 279), (206, 302), (316, 302), (316, 279)], .3, s, Y, G, .3)])
        fK = lambda u, v: sk([(24, 134), (27, 154), (27, 268)] if u > 1300 else [(24, 122), (27, 144), (27, 268)], v)
        # rear engraved panels on the chamber brackets
        for P_, n, sd in (([(1104, 150), (1132, 150), (1132, 250), (1104, 250)], 46, 3), ([(1405, 130), (1432, 140), (1432, 250), (1405, 250)], 26, 4)): a(dust(P_, n, sd, s, 27, G, fK, (.45, 1.2)))
        a(stars([(1418, 138, .7), (1409, 164), (1419, 178, .7), (1432, 192), (1410, 194, .7), (1412, 216, .7)], [(0, 1), (1, 2), (2, 3)], s, 27, G, fK, 3.6)); a(stars([(1110, 222, .6), (1120, 236), (1114, 250, .7), (1128, 256, .6)], [(0, 1), (1, 2)], s, 27, G, fK, 3))
        for v in (155, 193): a([bp(rr(1112, 1146, v - 11, v + 11, 3), 3, .9, G, s * 28.5), ribbon([(1116, v - 4), (1142, v - 4)], .7, s, 31.5, M['gdm'], .3), ribbon([(1116, v + 4), (1142, v + 4)], .7, s, 31.5, M['gdm'], .3)])
        # screen recess
        SQ = rr(806, 996, 179, 251, 9); cut(p[[k for k in range(len(p)) if p[k].name.startswith('xp')][0]], box_tool(rr(811, 991, 184, 246, 6), s, 20, 3)) if 0 else None
        a([plt(rr(809, 993, 182, 248, 7), s, 20, M['scn'], .3), ribbon(cl(SQ), 1.5, s, 20, G, .9)])
        # gem tray
        TR = rr(738, 896, 310, 341, 14); TR = [(738, 312), (742, 310)] + arc(881, 325.5, 15.5, -90, 90, 10) + [(742, 341), (738, 339)]; a([plt(offs(cl(TR), 0)[:-1], s, Y, E, .5), ribbon(cl(TR), 1.3, s, Y, G, 1.0)])
        a([blob('gb', 872, 325.5, s * (Y + .8), 2.4, 2.4, 2.4, G, 14)]); a(ln([(750, 336), (866, 336)], .3, s, Y + .5, M['gy3']))
        # foundry plaque
        PQ = rr(912, 1084, 287, 350, 7); a([plt(PQ, s, Y, PP_, 1.5), ribbon(cl(PQ), 1.2, s, Y + 1.2, G, .8)]); a(hexa(945, 318, 25, s, Y + 1.5, G))
        a([btxt('ASTRO-TEMPORAL', 1024, 308, 13.5, s, Y + 1.5, G, 0, .86, .02), btxt('FOUNDRY', 1000, 329, 13.5, s, Y + 1.5, G, 0, .9, .02), ribbon([(976, 318.5), (1073, 318.5)], .5, s, Y + 1.5, G, .3)])
        for u, v in ((1116, 315), (1097, 341), (1130, 341)): a([yc(u, v, 8.6 * MMPX, s, Y - 1, Y + 1.8, G, 24), yc(u, v, 5.8 * MMPX, s, Y - 1, Y + 1.9, M['amd'], 20)])
        # filigree and star map along the rail
        a(stars([(338, 290, .6), (348, 284, .7), (352, 300, .6), (392, 308, .7), (405, 300, .6), (412, 284), (422, 290, .6)], [(0, 1), (3, 4), (5, 6)], s, Y, G, None, 3.2)); a(stars([(462, 282, .7), (474, 296), (486, 284, .7), (478, 306, .6)], [(0, 1), (1, 2), (1, 3)], s, Y, G, None, 3.4))
        a(stars([(500, 300, .6), (512, 310, .7), (530, 304, .6), (548, 312, .7)], [(0, 1), (1, 2), (2, 3)], s, Y, G, None, 3)); a(stars([(564, 284, .7), (560, 298, .6), (590, 284), (586, 296, .6)], [(0, 1), (2, 3)], s, Y, G, None, 3))
        a(ring(636, 306, 6, .5, s, Y, G, None, None, None, 18)); a([ribbon([(636 + 7.5 * math.cos(t), 306 + 7.5 * math.sin(t)), (636 + 10.5 * math.cos(t), 306 + 10.5 * math.sin(t))], .45, s, Y, G, .3) for t in [.7854 * k for k in range(8)]])
        a(dust([(330, 282), (650, 282), (650, 312), (330, 312)], 60, 11, s, Y, G, None, (.4, .9)))
        for c in ((716, 297, 8, 60, 1, [(728, 284), (744, 290)]), (772, 296, 8, 200, -1, [(790, 286), (806, 290)]), (832, 295, 9, 20, 1, [(850, 286), (868, 288)]), (888, 296, 7, 100, -1, [(896, 284), (904, 300)]), (724, 340, 6, 10, 1, [(716, 350), (734, 353)]), (768, 350, 5.5, 250, 1, [(786, 351), (800, 349)]), (880, 350, 4.5, 60, -1, [(894, 350), (904, 346)]),
                  (1140, 298, 11, 40, 1, [(1160, 286), (1176, 288)]), (1104, 293, 7, 180, -1, [(1092, 284), (1088, 300)]), (1146, 346, 6, 300, -1, [(1156, 336), (1168, 330)])): a(acan(*c, s, Y, G, 2.5))
        a(dust([(1090, 284), (1186, 284), (1186, 306), (1090, 306)], 16, 13, s, Y, G, None, (.4, 1)))
        # gem bolt at the tail
        a([yc(1425, 336, 15 * MMPX, s, 18, 24.4, L, 28), yc(1425, 336, 13.4 * MMPX, s, 18, 25.2, G, 28)])
    return J('Frame', [q for q in p if q])

PNL = [(843, 373), (1147, 373), (1143, 470), (1160, 500), (1200, 600), (1222, 660), (1240, 720), (1250, 750), (1262, 764), (1285, 772), (1302, 769), (1312, 776), (1290, 795), (1200, 838), (1140, 858), (1075, 862), (1062, 862), (1085, 848), (1100, 824), (1103, 792), (1095, 760), (1070, 700), (1030, 580), (995, 485), (975, 450), (940, 417), (905, 402), (868, 401)]
GF = [(838, 372), (862, 398), (905, 404), (934, 420), (965, 460), (985, 500), (1004, 560), (1039, 650), (1058, 720), (1064, 770), (1060, 804), (1046, 832), (1026, 854), (1014, 874)]
GB = [(1152, 372), (1152, 428), (1158, 470), (1174, 504), (1212, 590), (1240, 650), (1260, 700), (1276, 728), (1296, 744), (1330, 754), (1372, 756), (1372, 874)]
def build_grip():
    C, G, E = M['cfb'], M['gld'], M['drk']; p = []; R = []
    for v in [374, 386, 398, 403, 410, 420, 436, 460, 480, 500, 530, 560, 600, 650, 700, 730, 750, 765, 780, 800, 815, 832, 846, 858, 870]:
        a, b = sk(GF, v), sk(GB, v); w = GY * (1 + .16 * max(0, (v - 800) / 70) ** 2); t = min(60, (b - a) * .3); q = []
        for u, y in ((a, 0), (a + 3, .26), (a + t * .20, .55), (a + t * .50, .82), (a + t, 1), (b - t * .8, 1), (b - t * .38, .86), (b - t * .14, .62), (b - 1.5, .34), (b, 0)): q.append((u, y * w))
        R.append([Vector((X(u), y, Z(v))) for u, y in q] + [Vector((X(u), -y, Z(v))) for u, y in q[-2:0:-1]])
    p += [lf(R, C), bp([(1140, 424), (1182, 424), (1176, 470), (1162, 478), (1140, 470)], 10, 1.2, E, 0)]
    for s in (1, -1):
        Y = GY; a = lambda q: p.extend([x for x in q if x]); W_ = lambda u, v: GY * (1 + .16 * max(0, (v - 800) / 70) ** 2)
        a([drape(plt(PNL, s, 5, M['cfs'], .7), W_, 5), drape(ribbon(cl(cr2(PNL[:1], 1)[:0] + dens(PNL, 2) + [PNL[0]])[:-1], 1.5, s, 5.7, G, .7), W_, 5)]); Y = GY + .7; Q = PNL
        N = lambda P_, w=.5, h=.4: a(ln(P_, w, s, Y, G, h, Q))
        # scrollwork, ringed planet
        for c in ((888, 386, 9, 30, 1, [(872, 380), (862, 384)]), (917, 386, 9, 200, 1, [(930, 378), (940, 392)]), (952, 390, 13, 250, -1, [(966, 404), (972, 420)]), (984, 414, 18, 120, 1, [(1000, 440), (1002, 462)]), (1022, 406, 18, 0, -1, [(1034, 432), (1010, 440)]), (1014, 452, 12, 300, 1, [(1000, 440), (996, 424)]), (1038, 450, 6.5, 20, 1, [(1048, 440), (1050, 430)]), (1054, 426, 12, 90, -1, [(1056, 450), (1084, 452)]), (1134, 462, 11, 270, 1, [(1140, 440), (1136, 424)])): a(acan(*c, s, Y, G, 2.7))
        a(ring(1058, 386, 16, .6, s, Y, G)); a(stars([(1054, 384, .7), (1062, 390, .6), (1060, 380, .6)], [(0, 1)], s, Y, G, None, 3)); a(ring(1100, 410, 22, .8, s, Y, G, None, None, 26, 40))
        for e in (0, 4): a([ribbon(cl([(1101 + (40 - e) * math.cos(t) * .86 + (8 - e) * math.sin(t) * .5, 413 - (40 - e) * math.cos(t) * .5 + (8 - e) * math.sin(t) * .86) for t in [6.2832 * k / 30 for k in range(30)]]), .6, s, Y + .4, G, .4)])
        a(dust([(900, 376), (1140, 376), (1138, 440), (1010, 460), (960, 420)], 40, 21, s, Y, G, None, (.5, 1.2)))
        # rune wheel and orrery
        cu, cv = 1070, 606
        for r, w in ((144, .7), (140, .45), (118, .5), (114, .45), (102, .5), (98, .45)): a(ring(cu, cv, r, w, s, Y, G, Q, None, None, 110))
        for k, c in enumerate('FUTHARKGWNIJPZSTBEMLDO'): t = -2.15 + 3.75 * k / 21; q = (cu + 129 * math.cos(t), cv + 129 * math.sin(t)); a(glyph(c, *q, 13, t + 1.571, .6, s, Y, G)) if inpoly(Q, *q) else None
        a(ring(1097, 576, 64, .7, s, Y, G, Q, None, 74)); a(ring(1097, 576, 58, .5, s, Y, G, Q, None, 67))
        for k in range(64): t = 6.2832 * k / 64; N([(1097 + 59 * math.cos(t), 576 + 68 * math.sin(t)), (1097 + 63 * math.cos(t), 576 + 73 * math.sin(t))], .4)
        a(ring(1068, 611, 20, .6, s, Y, G, Q)); a([plt([(1068 + (5.5 if k % 2 else 3.2) * math.cos(.5236 * k), 611 + (5.5 if k % 2 else 3.2) * math.sin(.5236 * k)) for k in range(12)], s, Y, G, .5)])
        for k in range(26): t = 6.2832 * k / 26; e = 46 if k % 2 else 34; q = [(1068 + r * math.cos(t), 611 + r * math.sin(t)) for r in (21.5, e)]; N(q, .45) if math.hypot((q[1][0] - 1097) / 57, (q[1][1] - 576) / 66) < 1 else None
        a(ring(1078, 543, 11, .55, s, Y, G, None, None, None, 24)); N(cr2([(1048, 552), (1070, 546), (1092, 549), (1108, 556)], 4), .45); N(cr2([(1060, 545), (1078, 549), (1098, 541)], 4), .4)
        a(ring(1109, 566, 11, .55, s, Y, G, None, None, 13, 24)); a(ring(1111, 570, 7, .45, s, Y, G, None, None, 8, 20)); a(ring(1068, 611, 57, .45, s, Y, G, [(1070, 540), (1150, 540), (1150, 640), (1070, 640)]))
        for P_ in ([(1092, 515), (1106, 556)], [(1114, 515), (1104, 545)], [(1124, 572), (1142, 592)], [(1120, 558), (1142, 548)], [(1090, 612), (1150, 616)], [(1084, 628), (1100, 640)]): N(P_, .4)
        a(dust([(1050, 520), (1130, 515), (1150, 570), (1140, 620), (1100, 635), (1050, 560)], 46, 23, s, Y, G, None, (.4, 1.0)))
        N(cr2([(1066, 674), (1090, 672), (1108, 662), (1116, 650)], 4), .45); N([(1080, 646), (1096, 706)], .4); N([(1108, 650), (1120, 688)], .4); N([(1106, 648), (1136, 676)], .4)
        # constellation on the heel
        S_ = [(1208, 672, .9), (1212, 699, 1.3), (1205, 734, 1.1), (1234, 729, 1), (1238, 756, .9), (1194, 768, 1.4), (1158, 769, 1.1), (1130, 776, 1.1), (1191, 811, .9), (1171, 820, 1.4), (1161, 782, .6)]
        a(stars(S_, [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (6, 7), (5, 8), (8, 9), (9, 10)], s, Y, G, None, 5.2, .6, Q)); a(stars([(1204, 660, .7), (1163, 740, .6), (1173, 747, .7), (1225, 779, .9), (1210, 797, .7), (1243, 798, .7), (1135, 798, .7), (1131, 802, .6), (1146, 800, .5), (1115, 840, .9), (1127, 818, .9), (1188, 714, .6)], [], s, Y, G, None, 4, .5, Q))
    # foot: long canted bar with crowned top, gold edge lines
    FT = [(1008, 880), (1040, 888), (1110, 880), (1160, 862), (1250, 820), (1350, 775), (1450, 735), (1562, 690), (1584, 712)]; FB = [(1008, 900), (1016, 918), (1052, 926), (1110, 918), (1180, 900), (1300, 850), (1400, 805), (1500, 762), (1566, 736), (1584, 721)]; FW = [(14, 1008), (22, 1022), (29.5, 1056), (31.5, 1300), (31, 1480), (26, 1545), (20, 1568), (13, 1584)]
    ip = lambda P_, u: sk([(b, a) for a, b in P_], u); R = []
    for u in [1008, 1016, 1028, 1046, 1080, 1110, 1140, 1170, 1210, 1250, 1300, 1350, 1400, 1450, 1500, 1545, 1562, 1572, 1584]:
        t, b, w = ip(FT, u), ip(FB, u), sk(FW, u); q = [(0, t - 20), (w * .42, t - 17), (w * .78, t - 9), (w, t), (w + .3, t + (b - t) * .5), (w, b - 3), (w * .72, b + 7), (0, b + 9)]; R.append([Vector((X(u), y, Z(v))) for y, v in q] + [Vector((X(u), -y, Z(v))) for y, v in q[-2:0:-1]])
    p.append(lf(R, C)); fw = lambda u, v: sk(FW, u)
    for s in (1, -1):
        for P_, w in ((FT[:-1] + [(1566, 692)], 2.2), (FB[1:], 1.2)): q = ribbon(dens(P_, 5), w, s, 5, G, .8); p.append(drape(q, fw, 5))
        fy = lambda u, v: sk(FW, u) + .35
        for N_, L_ in (([(1191, 877, 1.2), (1218, 880, .9), (1228, 859, 1.1), (1177, 882, .9)], [(0, 1), (1, 2), (2, 0)]), ([(1364, 800, .9), (1372, 817, .7), (1404, 797, 1.4), (1404, 787, .6)], [(0, 1), (0, 2), (2, 3)]), ([(1458, 776, .9), (1468, 756, .9), (1499, 748, 1.2), (1506, 758, .5)], [(0, 1), (1, 2), (2, 3)]), ([(1278, 848, .7), (1290, 850, .7), (1322, 825, .7), (1339, 815, .7), (1423, 790, .7), (1526, 748, .7), (1538, 728, .7), (1440, 787, .5), (1312, 840, .5)], [])): p.extend(stars(N_, L_, s, 5, G, fy, 4.4, .55))
        # saddle where the grip runs into the foot
    sd = []
    for u in (1250, 1280, 1300, 1320, 1345, 1370, 1392, 1404):
        t = ip([(1250, 735), (1280, 742), (1300, 748), (1320, 752), (1345, 750), (1370, 742), (1392, 738), (1404, 742)], u); b = ip(FT, u) - 2; w = sk([(16, 1250), (16.4, 1330), (15, 1370), (9, 1404)], u); t = min(t, b - 6); sd.append([Vector((X(u), y, Z(v))) for y, v in ((0, t), (w * .6, t + 2), (w * .92, t + (b - t) * .3), (w * 1.08, b), (0, b))] + [Vector((X(u), -y, Z(v))) for y, v in ((w * 1.08, b), (w * .92, t + (b - t) * .3), (w * .6, t + 2))])
    p.append(lf(sd, C))
    for s in (1, -1):
        q = ribbon(cr2([(1296, 779), (1340, 766), (1372, 754), (1390, 747)], 5), 1.1, s, 5, G, .7, .6); p.append(drape(q, lambda u, v: sk([(16.2, 1250), (16.6, 1330), (15.3, 1370), (9.3, 1404)], u) * 1.0, 5))
    return J('Grip', [q for q in p if q])

def build_guard():
    C, L = M['cfb'], M['lil']; g = bp([(703, 380), (768, 380), (762, 450), (762, 534), (792, 566), (902, 566), (968, 494), (1000, 520), (986, 534), (914, 589), (765, 589), (714, 541), (714, 450)], 8.5, 2.2, C, 0); p = [g]
    p += [bp([(704, 388), (710, 388), (720, 452), (720, 540), (766, 582), (764, 588), (713, 542), (713, 450)], 5.5, .8, L, 0), bp([(790, 561), (905, 561), (905, 567), (794, 567)], 5.5, .6, L, 0), bp([(700, 372), (776, 372), (770, 392), (702, 392)], 11, 1.5, C, 0)]
    for s in (1, -1): p += screw(735, 383, 7, s, 11, M['gy3'])
    return J('Guard', [q for q in p if q])

def build_mag():
    C, E, G = M['cfb'], M['drk'], M['gld']; p = [bp([(1176, 899), (1196, 921), (1290, 886), (1298, 872), (1294, 850), (1240, 862)], 15, 2.2, C, 0)]
    p.append(bp([(1110, 520), (1162, 520), (1270, 850), (1200, 880)], 11, 1.5, E, 0)); p += [bp([(1112 + 15.4 * k, 528 + 56 * k), (1160 + 15.4 * k, 528 + 56 * k), (1162 + 15.4 * k, 534 + 56 * k), (1114 + 15.4 * k, 534 + 56 * k)], 11.6, .4, G, 0) for k in range(5)]
    for s in (1, -1): p += [q for q in [ribbon([(1204, 910), (1288, 878)], .8, s, 15, G, .4)] if q]
    return J('Mag', p)

def build_all():
    materials(); O = {}
    tiled('cfb', 'tile_carbon.png', (.0012, .0012, .0015), (.0080, .0080, .0092), .12, 24, (.40, .28)); tiled('cfs', 'tile_carbon.png', (.0009, .0009, .0012), (.0036, .0036, .0044), .08, 24, (.46, .34)); tiled('plq', 'tile_stip.png', (.060, .020, .165), (.130, .050, .300), .10, 40, (.42, .30))
    for k_ in ('cfb', 'cfs'):
        for n_ in M[k_].node_tree.nodes:
            if n_.type == 'BSDF_PRINCIPLED': n_.inputs['Specular IOR Level'].default_value = .16
    plasma('pls', ((.32, (.004, .001, .022)), (.46, (.022, .004, .11)), (.58, (.075, .015, .32)), (.74, (.26, .08, .74))), 13); plasma('plt', ((.30, (.016, .003, .10)), (.46, (.055, .011, .28)), (.60, (.13, .030, .52)), (.74, (.30, .11, .85))), 40)
    plasma('amb', ((.30, (.28, .050, .004)), (.50, (.62, .16, .012)), (.70, (.95, .42, .07))), 70); plasma('blu', ((.30, (.014, .018, .12)), (.50, (.05, .07, .34)), (.70, (.16, .22, .70))), 70); plasma('swl', ((.30, (.20, .06, .66)), (.55, (.36, .15, .88)), (.75, (.56, .32, 1.0))), 20)
    for n, f in (('Barrel', build_barrel), ('RecoilSlide', build_slide), ('Frame', build_frame), ('Grip', build_grip), ('Guard', build_guard), ('Mag', build_mag)): O[n] = f(); O[n].name = n; print('BUILT', n, len(O[n].data.polygons), flush=True)
    # galaxy chamber: painted nebula, spiral arms, stars
    P_, SW_, ST_ = M['pls'], M['swl'], M['sta']; R_ = CR / MMPX; fc = lambda u, v: math.sqrt(max(.2, CR ** 2 - ((v - CV) * MMPX) ** 2)); c = [lathe_('gx', [(1147, 0), (1147, R_), (1318, R_), (1318, 0)], CV, P_, 56)]; g = random.Random(4)
    def arm(P_, w, m, a0, h=.12):                                           # band laid on the cylinder: (u, angle)
        bm = bmesh.new(); L_ = []; q = cr2(P_, 8); n = len(q)
        for k, (u, t) in enumerate(q): e = w * math.sin(math.pi * (k + .4) / (n - .2)) ** .6; L_.append([bm.verts.new((X(u + d * e), (CR + hh) * math.sin(t + a0), Z(CV) + (CR + hh) * math.cos(t + a0))) for d, hh in ((-1, .02), (-.4, h), (.4, h), (1, .02))])
        for A, B in zip(L_, L_[1:]):
            for j in range(3): bm.faces.new((A[j], A[j + 1], B[j + 1], B[j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('am', bm), m)
    for a0 in (0, 2.094, 4.189): c += [arm([(1204, .75), (1216, 1.15), (1226, 1.55), (1244, 1.95), (1268, 1.98), (1286, 1.65), (1294, 1.35)], 7.5, SW_, a0), arm([(1190, .5), (1206, .95), (1218, 1.45), (1238, 1.9), (1270, 2.1), (1296, 1.75)], 3, M['plt'], a0, .2), arm([(1260, 2.75), (1278, 2.5), (1284, 2.2)], 8, M['plt'], a0)]
    for k in range(230):
        u, t = g.uniform(1150, 1314), g.uniform(0, 6.2832); r = g.choice((.16, .2, .26, .3, .48)); e = Vector((0, math.sin(t), math.cos(t))); n_ = Vector((0, math.cos(t), -math.sin(t))); b = Vector((X(u), 0, Z(CV))) + e * (CR + .22); bm = bmesh.new(); bm.faces.new([bm.verts.new(b + Vector((1, 0, 0)) * r * math.cos(q) + n_ * r * math.sin(q)) for q in [1.0472 * j for j in range(6)]]); bm.normal_update()
        for fa in bm.faces:
            if fa.normal.dot(e) < 0: fa.normal_flip()
        c.append(mat(mk('st', bm), ST_))
    O['PlasmaGalaxy'] = join('PlasmaGalaxy', c)
    O['SpinCore'] = join('SpinCore', [lathe_('k1', [(1314, 0), (1314, 64), (1318, 69.5), (1326, 71), (1332, 69.5), (1335, 66), (1346, 66), (1350, 69.5), (1356, 69.5), (1362, 65), (1370, 58), (1370, 0)], CV, M['cry'], 56)] + [lathe_('k2', [(u, 65), (u, 72.0), (u + 2.5, 72.0), (u + 2.5, 65), (u, 65)], CV, M['vio'], 56) for u in (1311, 1345)] + [mat(tube_path('k3', [Vector((X(u), 20.1 * math.sin(t), Z(CV) + 20.1 * math.cos(t))) for u in (1335, 1346)], .7, M['lil'], 6), M['lil']) for t in [6.2832 * k / 16 for k in range(16)]])
    # purple conduits with a bright core line
    t_ = []; H = M['swl']
    VN = [(322, 292), (345, 286), (372, 283), (402, 289), (430, 303), (452, 307), (478, 303), (506, 288), (530, 284), (562, 296), (584, 303), (612, 299), (648, 286), (684, 281), (704, 284), (722, 302), (738, 317)]
    for s in (1, -1):
        Y = s * (FY + .8)
        W = [(VN, 1.45), ([(1040, 279), (1052, 255), (1058, 232), (1070, 211), (1088, 200), (1116, 194)], 1.95), ([(1166, 226), (1180, 240), (1187, 262), (1182, 286), (1168, 302), (1148, 313), (1118, 315)], 2.1), ([(1098, 341), (1128, 341), (1152, 337), (1172, 322), (1194, 302), (1222, 290), (1262, 287), (1346, 287), (1374, 285), (1398, 272), (1414, 250), (1420, 228)], 1.9), ([(1343, 234), (1360, 242), (1369, 262), (1362, 285)], 1.8), ([(1280, 345), (1300, 353), (1340, 356), (1366, 350), (1380, 338)], 1.5),
             ([(738, 298), (776, 288), (812, 282), (848, 287), (876, 302)], .95), ([(786, 344), (806, 352), (830, 354), (862, 349), (892, 350), (908, 334)], 1.0), ([(872, 281), (888, 288), (902, 304), (911, 308)], .95), ([(1086, 312), (1104, 298), (1122, 282)], .9), ([(1086, 322), (1108, 304), (1134, 281)], .8)]
        for P_, r in W:
            o_ = {1.95: 27.4, 2.1: 27.6, 1.8: 27.8}.get(r); q = [(u, v, s * max(FY + .6, (o_ or FY + .6) if v < 272 else FY + .7)) for u, v in P_]
            if r == 1.9: q = [(u, v, s * (FY + .9 if v > 280 else 28.1)) for u, v in P_]
            if r == 1.5: q = [(u, v, s * 11.5) for u, v in P_]
            t_ += [mat(tube_path('cd', [Vector((X(u), y, Z(v))) for u, v, y in cr3(q, 4)], r, M['plt'], 8), M['plt']), mat(tube_path('ce', [Vector((X(u), y + s * r * .86, Z(v) + r * .34)) for u, v, y in cr3(q, 4)], r * .24, H, 5), H)]
        for u, m in ((772, M['amb']), (825, M['blu'])): b = limb([(u - 20, 325.5, 2, 2), (u - 10, 325.5, 9, 7), (u + 10, 325.5, 9, 7), (u + 20, 325.5, 2, 2)], m, 8, s * (FY + 1.3), 0); t_.append(b)
        t_.append(blob('gm', 1425, 336, s * 25, 10.2 * MMPX, 1.6, 10.2 * MMPX, M['amb'], 18))
    O['PlasmaTubes'] = join('PlasmaTubes', t_)
    # crystal tail, sight glass, glowing screen and reticle
    O['Crystal'] = join('Crystal', [lf([[Vector((X(u), r * MMPX * f * math.cos(t), Z(CV - 14 + dz) + r * MMPX * math.sin(t))) for t in [1.0472 * k + .3 for k in range(6)]] for u, r, f, dz in ((1440, 26, .7, 4), (1446, 24, .7, 2), (1462, 17, .8, -6), (1468, 9, .8, -4))], M['cry']), lf([[Vector((X(u), r * MMPX * math.cos(t), Z(CV - 10 + dz) + r * MMPX * math.sin(t))) for t in [1.0472 * k for k in range(6)]] for u, r, dz in ((1440, 14, 2), (1466, 10, -4), (1478, 5, -8))], M['cry']), lathe_('cs', [(1440, 0), (1440, 34), (1445, 32), (1445, 0)], CV, M['lil'], 30)])
    SG = [(y, 64 - z) for y, z in ((-9, 38), (9, 38), (13, 32), (13, -32), (9, -40), (-9, -40), (-13, -32), (-13, 32))]; pl_ = lambda u0, u1, f, m: lf([[Vector((X(u), y * f, Z(64 + (v - 64) * f))) for y, v in SG] for u in (u0, u1)], m)
    O['GlassSight'] = pl_(1088, 1091, 1, M['lens']); O['Sight'] = join('Sight', [mat(tube_path('sr', [Vector((X(1089.5), y, Z(v))) for y, v in SG + SG[:1]], .55, M['lil'], 6), M['lil']), bp([(1076, 102), (1104, 102), (1108, 110), (1072, 110)], 11, 1, M['lil'], 0), bp([(1082, 98), (1097, 98), (1097, 104), (1082, 104)], 13, .8, M['vio'], 0)])
    H = M['hot']; gl = []
    for r, a0, a1 in ((9.6, 50, 130), (9.6, 230, 310), (8.2, 0, 360), (5.2, 10, 80), (5.2, 100, 170), (5.2, 190, 260), (5.2, 280, 350)): n = max(6, int((a1 - a0) / 11)); gl.append(mat(tube_path('rt', [Vector((X(1089.5), r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), Z(62) + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)))) for k in range(n + 1)], .5 if r > 9 else .22, H, 5), H))
    for e in (1, -1): gl.append(mat(tube_path('rh', [Vector((X(1089.5), e * y, Z(62))) for y in (8.2, 11.4)], .22, H, 5), H))
    O['GlowReticle'] = join('GlowReticle', gl); sc = []
    for s in (1, -1):
        y = 20.35
        for a0 in (0, 1.0472): sc.append(ribbon(cl([(836 + 21 * math.sin(a0 + 2.0944 * k), 214 - 24 * math.cos(a0 + 2.0944 * k)) for k in range(3)]), .7, s, y, H, .3))
        for r in (11, 7, 3): sc.append(ribbon(cl([(836, 214 - r * 1.2), (836 + r, 214), (836, 214 + r * 1.2), (836 - r, 214)]), .6, s, y, H, .3))
        sc.append(ribbon([(866, 188), (866, 242)], .35, s, y, H, .3))
        for k, t in enumerate(('STAR CELL . CHARGED', 'ORBIT LOCK 07 . 12', 'VOID DRIFT 0.0031', 'CORE PHASE STABLE', 'ASTRAL DRIVE ON')): sc.append(btxt(t, 926, 193 + 10.6 * k, 8.2, s, y, H, 0, .84, .012))
    O['GlowScreen'] = join('GlowScreen', [q for q in sc if q])
    O['Trigger'] = limb([(860, 388, 26, 16), (868, 416, 23, 16), (880, 452, 21, 15), (884, 490, 20, 14), (876, 522, 19, 13), (862, 546, 15, 11), (856, 556, 9, 8)], M['lil'], 14, 0, 3)
    for n in ('GlassSight',): q = O[n]; q.visible_camera = q.visible_shadow = q.visible_diffuse = q.visible_glossy = False    # drawn clear in the game
    tri_report(O); par = {n: 'Frame' for n in O if n != 'Frame'}; par['PlasmaGalaxy'] = 'SpinCore'; O['PlasmaGalaxy'].data.transform(Matrix.Translation(-Vector(P3(1230, CV))))
    return finish(O, 'Rifle', par, {'Trigger': P3(862, 400), 'SpinCore': P3(1230, CV), 'Mag': P3(1200, 870), 'RecoilSlide': P3(420, BV)})

def cr3(P_, n):                                                             # smooth 3-component path
    a = cr2([(p[0], p[1]) for p in P_], n); b = cr2([(p[0], p[2]) for p in P_], n); return [(x, v, y) for (x, v), (_, y) in zip(a, b)]
