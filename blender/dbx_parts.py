# DYNABEAM twin-prong arc rifle (game id dyb, build id dbx). Its photo shares camera and chassis with the Portable Atomizer (IoU-checked), so this file reuses ptx_parts.py
# and rebuilds everything that differs: coil windows, carbon arms, gold scroll inlays, solid engraved drum, plasma hoses and tube, holo sight, magazine, hood emblem.
_b = open(os.path.join(_d, 'ptx_parts.py'), encoding='utf8').read()
def _r(a, b, n=1):
    global _b
    assert _b.count(a) >= 1, 'dbx: ' + a[:80]; _b = _b.replace(a, b)
def _cutline(a, new=''):                                                                   # drop the whole source line holding a
    global _b
    i = _b.index(a); i = _b.rindex('\n', 0, i) + 1; j = _b.index('\n', i) + 1; _b = _b[:i] + new + _b[j:]
def _cutto(a, b_, new=''):                                                                 # drop from the line holding a up to the line holding b_
    global _b
    i = _b.index(a); i = _b.rindex('\n', 0, i) + 1; j = _b.index(b_, i); j = _b.rindex('\n', 0, j) + 1; _b = _b[:i] + new + _b[j:]
COI = []; PLH = []; PLC = []
# --- prongs: carbon arms, hollow carbon coil boxes with windows
_r("(10, 24.6)])), 260, 60, G)", "(10, 24.6)])), 260, 60, M['cf'])")
_r("Xp(524, 260, 27.4), G)\n    for s in (1, -1): cut(o, *[ycm(*CAM.at_y(u, v, 27.4)[:2], 1.75, s, 23.5, 40, K, 14) for r_ in HR for u, v in r_])", "Xp(524, 260, 27.4), M['cf'])\n    cut(o, xprism(hs(g([(24.8, 56.4), (24.8, 31.4)])), xb - 7, Xp(524, 260, 27.4) - 30, K)); p.append(xprism(hs(g([(24.6, 56.2), (24.6, 31.6)])), Xp(500, 260, 27.4), Xp(524, 260, 27.4) - 1, K))\n    for s in (1, -1): cut(o, *[yprism(tri(mx(cr(P, 1, .1), 27.4)), *((20, 60) if s > 0 else (-60, -20)), M['pad']) for P in HR])")
_r("p.append(xprism(hs(g([(22.6, 58), (22.6, 32)])), xb - 4, Xp(520, 260, 27.4), K)); ", "coils(p, up, xb, f, e); ")
_cutline("for i in range(6): x0 = xb - 2 - i * 33.6"); _cutline("for r_ in HR: V = ")
_r("p.append(pl(CV, 28.3, 1.4, .4, G, s, .8)); ", "")
_r("GLT.append(yprism(tri(mx([(u0, v0 - 2.2)", "GLT.append(yprism(tri(mx([(u0, v0 - 2.2)")
_i = _b.index('def build_prongup'); _j = _b.index('def build_body')
_led = lambda t: t
import re as _re
_seg = _b[_i:_j]; _seg = _re.sub(r"\), \[\[\((?:240, 283|243, 428)\).*", lambda m: "), [], HRU)))" if '240, 283' in m.group(0) else "), [], HRL)))", _seg)
_b = _b[:_i] + _seg.replace("HRU)))", "None, HRU, None))").replace("HRL)))", "None, HRL, None))") + _b[_j:]
HRU = [[(251, 285), (278, 281.6), (279, 269.6), (375, 263.6), (375, 294.6), (251, 301.6)], [(381, 262.6), (498, 256), (498.4, 287), (381, 294.4)]]
HRL = [[(243, 430), (376, 415), (377.6, 449), (285.4, 462), (283, 449.6), (247, 453)], [(383, 413.6), (499, 401.6), (502, 433), (386, 448)]]
def coils(p, up, xb, f, e):                                                                # glowing helix round a steel core, lit ledges, plasma rod in the open trough
    x1 = Xp(500, 260, 27.4); zc = ZM + up * (44.5); n = 11.5; L = []; xa = xb - 11; xe = x1 + 5; m = 300
    for i in range(m + 1): t = i / m; a = 2 * math.pi * n * t * 1.0; L.append(at3(xa + (xe - xa) * t, 19.6 * math.sin(a), zc + 11.6 * math.cos(a)))
    COI.append(mat(tube_path('coil', L, 1.25, M['teal'], 7), M['teal']))
    COI.append(mat(tube_path('coil2', [at3(xa + 4 + (xe - xa - 4) * i / m, 17.8 * math.sin(2 * math.pi * n * i / m + 2.2), zc + 10.2 * math.cos(2 * math.pi * n * i / m + 2.2)) for i in range(m + 1)], .6, M['teal'], 5), M['teal']))
    p.append(lathe3(at3(xb - 6, 0, zc), at3(x1 - 1, 0, zc), [(0, .3), (0, 4.6), (1, 4.6), (1, .3)], M['stl'], 24)); p.append(xprism(hs([(.7, zc + 13), (.7, zc - 13)]), xb - 8, x1 + 2, M['blk'])); p.append(xprism(hs([(16, zc - 11.5), (16, zc - 12.6)]), xb - 8, x1 + 2, M['blk']))
    for s in (1, -1):
        COI.append(mat(tube_path('ld', [at3(xa, s * 23.6, zc - 11.8), at3(xe, s * 23.6, zc - 11.8)], .5, M['teal'], 6), M['teal']))
        for i in range(14): x = xa + (xe - xa) * (i + .5) / 14; p.append(bevel(xprism([(s * 21, zc - 12.6), (s * 25, zc - 12.6), (s * 25, zc - 10.8), (s * 21, zc - 10.8)], x + 2, x - 2, M['gyd']), .3, 1, 30))
        p.append(xprism([(s * 24.9, ZM + up * 30.6), (s * 24.9, ZM + up * 57), (s * 24.4, ZM + up * 57), (s * 24.4, ZM + up * 30.6)], Xp(378.6, 280, 27) + 2.6, Xp(378.6, 280, 27) - 2.6, M['cf']))
    d = 23.0 + e; COI.append(mat(tube_path('rod', [at3(xb - 10, 0, ZM + up * d), at3(xb - 172, 0, ZM + up * d)], 2.3, M['hot'], 12), M['hot'])); p.append(xprism(hs([(15.4, ZM + up * (30 + e * .2)), (15.4, ZM + up * (28 + e * .2))]), xb - 3, xb - 171, M['shd']))
    for i in range(9): x = xb - 14 - i * 19; p.append(soft(xprism(hs([(4.4, ZM + up * (29 + e * .2)), (4.4, ZM + up * (d + 1.6)), (2.6, ZM + up * (d - .8))]), x, x - 3, M['gyd']), .4))
    GLT.append(lathe3(at3(xb + 22, 0, ZM + up * 40), at3(xb - 2, 0, ZM + up * 40), [(0, .3), (0, 6.4), (1, 6.4), (1, .3)], M['blg'], 20))

# --- gold scroll engraving
def zq(L, u0, v0): return [(u0 + a / 4, v0 + b / 4) for a, b in L]
def gwire(p, T, L, s, m, w, h=.1, step=2.0):                                                # light three-sided ridge draped on the skin
    A = []
    for a, b in zip(L, L[1:]): n = max(1, int(math.dist(a, b) / step)); A += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
    H = [q for q in (hit(T, *c) for c in A + [L[-1]]) if q and q[0] is not None]; H = [(q + n * h, n) for q, n in H]
    if len(H) > 1: p.append(ridge(H, w, s, m))
def pip(P, u, v):
    c = False
    for (a, b), (d, e) in zip(P, P[1:] + P[:1]):
        if (b > v) != (e > v) and u < (d - a) * (v - b) / (e - b) + a: c = not c
    return c
def fillc(p, T, P, S_, s, rmax=5.0, rmin=1.5, seed=1, w=.3, tries=2600):                    # small volutes and leaf ticks grown into every gap between the traced strokes
    R_ = random.Random(seed); pt = []
    for L in list(S_) + [P + P[:1]]:
        for a, b in zip(L, L[1:]): n = max(1, int(math.dist(a, b) / 1.2)); pt += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
    us = [a for a, _ in P]; vs = [b for _, b in P]
    for t in range(tries):
        c = (R_.uniform(min(us), max(us)), R_.uniform(min(vs), max(vs)))
        if not pip(P, *c): continue
        d = min(math.dist(c, q) for q in pt) - .9; lo = rmin if t > tries * .6 else rmin * 1.7
        if d < lo: continue
        r = min(d, rmax); a0 = R_.uniform(0, 6.28); f = R_.choice((1, -1)); L = [(c[0] + r * (1 - .82 * i / 18) * math.cos(a0 + f * 1.35 * 2 * math.pi * i / 18), c[1] + r * (1 - .82 * i / 18) * math.sin(a0 + f * 1.35 * 2 * math.pi * i / 18)) for i in range(19)]
        gwire(p, T, L, s, M['gold'], w, .1, 1.2); pt += L
def engr(p, T, S_, u0, v0, s, w=.42, w2=.24, gap=2.0):                                     # each stroke: raised gold wire with a finer shadow line beside it
    for L in S_:
        c = cmo(zq(L, u0, v0), 1.3) if len(L) > 2 else zq(L, u0, v0); gwire(p, T, c, s, M['gold'], w, .1, 1.8)
        if len(L) > 3: gwire(p, T, off(c, gap), s, M['gdk'], w2, .08, 2.4)
def frame_(p, T, P, s): addp(p, lnC(T, P + P[:1], s, M['gold'], .5, .16, 3)); q_ = [(u + (1.6 if u < sum(a for a, _ in P) / len(P) else -1.6), v + (1.4 if v < sum(b for _, b in P) / len(P) else -1.4)) for u, v in P]; addp(p, lnC(T, q_ + q_[:1], s, M['gdk'], .22, .12, 4))
UPP = [(542, 191.8), (700, 185.6), (970, 176), (979, 188), (893, 193.4), (886, 205.2), (672, 217.4), (660, 220.6), (648, 229.6), (636, 245), (621, 267), (541, 273.4)]
UPS = [[(150, 130), (125, 180), (130, 240), (175, 275), (240, 265), (262, 225), (240, 190), (205, 195), (200, 225), (222, 232)], [(105, 170), (118, 230), (165, 284), (225, 290)], [(330, 130), (300, 200), (270, 270), (230, 340), (170, 400), (110, 436)], [(325, 260), (330, 310), (380, 345), (430, 320), (440, 265), (405, 215), (355, 215), (335, 255)], [(405, 250), (385, 272), (360, 255), (345, 280), (370, 310), (410, 292)], [(320, 240), (350, 180), (400, 145), (470, 150), (530, 130)], [(400, 185), (380, 180), (390, 150), (450, 152), (480, 165)], [(480, 310), (530, 240), (580, 160), (640, 140), (700, 170), (740, 205), (800, 215), (850, 180), (900, 130), (960, 115)], [(510, 260), (540, 190), (600, 150), (650, 170), (640, 200), (605, 195)], [(720, 110), (740, 170), (790, 210)], [(850, 210), (880, 160), (930, 115), (1000, 110), (1045, 150), (1030, 195), (990, 200), (985, 165), (1010, 155)], [(930, 190), (940, 150), (970, 160), (955, 185)], [(1050, 120), (1100, 165), (1180, 195), (1290, 185)], [(1060, 195), (1100, 150), (1160, 190)], [(1180, 100), (1220, 130), (1260, 105)], [(1190, 120), (1180, 150), (1210, 155)], [(1290, 120), (1300, 160), (1340, 165), (1365, 130), (1345, 95), (1310, 104)], [(1370, 180), (1420, 130), (1480, 95), (1520, 85)], [(1400, 176), (1440, 140), (1476, 118)], [(1480, 104), (1500, 122), (1530, 88), (1560, 120), (1600, 90)], [(1610, 120), (1640, 80), (1660, 82), (1680, 110), (1720, 75)], [(1730, 108), (1760, 74), (1800, 106)], [(100, 310), (150, 345), (215, 335)], [(110, 360), (160, 380), (210, 345)], [(300, 270), (290, 330), (320, 380), (330, 418)], [(270, 408), (300, 380), (310, 408), (280, 414)], [(370, 410), (380, 375), (430, 370), (400, 412), (372, 412)], [(440, 240), (470, 270), (450, 310)], [(560, 240), (530, 235), (545, 190), (560, 170)], [(170, 132), (140, 160), (145, 190), (160, 210)], [(240, 165), (280, 155), (300, 132)], [(270, 210), (300, 180), (290, 140)], [(190, 290), (215, 300), (225, 275)], [(680, 130), (694, 170), (680, 206)], [(1060, 130), (1080, 180), (1100, 194), (1112, 176), (1090, 166)]]
LPP = [(542, 406.4), (614, 397.8), (622, 399.4), (632, 420), (645, 434), (660, 440.6), (690, 440), (868, 414), (850, 475.6), (806, 482.6), (799, 468), (786, 454), (765, 445.2), (744, 446.8), (570, 470.4), (560, 475.6), (552, 486), (546, 486)]
LPS = [[(70, 90), (130, 90), (200, 130), (260, 200), (310, 270), (350, 294)], [(100, 300), (95, 240), (130, 180), (180, 155), (225, 180), (235, 230), (200, 275), (165, 270), (160, 240), (185, 235)], [(80, 220), (110, 215)], [(70, 330), (90, 368), (76, 382)], [(110, 318), (130, 290), (140, 306), (115, 318)], [(305, 220), (310, 160), (350, 115), (400, 130), (415, 180), (385, 230), (340, 225), (330, 180), (355, 160), (375, 180), (365, 205)], [(235, 120), (225, 85), (260, 60), (280, 90), (265, 120), (250, 165), (275, 200)], [(340, 80), (350, 55), (380, 60), (370, 90), (342, 84)], [(290, 60), (310, 42)], [(350, 290), (370, 250), (440, 272), (480, 250)], [(415, 170), (450, 220), (500, 250), (560, 255), (620, 230)], [(530, 220), (560, 240), (600, 235), (610, 212)], [(660, 220), (680, 202), (690, 226)], [(700, 236), (740, 218), (780, 192), (810, 216)], [(820, 226), (850, 195), (880, 172), (895, 190)], [(860, 212), (920, 200)], [(970, 165), (990, 200), (1030, 205), (1070, 170), (1060, 145), (1020, 150), (1030, 180)], [(1110, 142), (1150, 170), (1230, 185), (1290, 215)], [(1130, 145), (1180, 155), (1290, 190)], [(1200, 142), (1220, 127), (1240, 150), (1210, 155)], [(1290, 150), (1310, 122), (1320, 148)], [(1090, 300), (1110, 255), (1150, 260), (1150, 320), (1120, 350), (1100, 330), (1120, 300)], [(1190, 330), (1175, 270), (1200, 215), (1240, 215), (1260, 245), (1235, 250)], [(1160, 300), (1180, 346), (1240, 346), (1265, 300), (1230, 290), (1225, 320)], [(1000, 218), (1060, 240), (1090, 215)], [(80, 130), (110, 120), (130, 140), (170, 128)], [(80, 160), (120, 150), (180, 150)]]
_cutto("for u, v in ((590, 489)", "for P, m in (([(546, 261.6)")
_cutline("for P, m in (([(546, 261.6)"); _cutline("[(561, 417), (569, 415.6)")
_cutline("addp(p, lnC(Tu, [(601.6, 240)", "        for T_x, F_, S_x, a_, b_ in ((Tu, UPP, UPS, 520, 160), (Tl, LPP, LPS, 530, 390)): p.append(st([(u, v) for u, v in F_], YB, s, M['stz'], .05)); frame_(p, T_x, F_, s); engr(p, T_x, S_x, a_, b_, s); fillc(p, T_x, F_, [cmo(zq(L, a_, b_), 1.3) for L in S_x], s, 7, 2.7, 3)\n")
_cutline("for u, v in ((550, 198.6), (551.4, 425.4))"); _cutline("addp(p, lnC(Tu, [(541, 187)", "        addp(p, lnC(Th, [(898, 442), (920, 435.6), (924, 434), (925, 454)], s, K, .4, .0, 4))\n")
_r("o = cq([(560, 474), (745, 446)", "D = M['pad']; o = cq([(560, 474), (745, 446)"); _r("o = cq([(880, 462)", "D = M['cf']; o = cq([(880, 462)")
# --- rear body
_r("p.append(lx(0, zc, [(xa - 1, .3), (xa - 1, rc - 4.6)", "facemat(o, lambda n, c: c.x < xa - 1.5 and math.hypot(c.y, c.z - zc) > rc - 2, M['cf']); p.append(lx(0, zc, [(xa - 1, .3), (xa - 1, rc - 4.6)")
_r("GLT.append(mat(tube_path('t', [at3(x, s * (rc - 3.4)", "p.append(mat(tube_path('t', [at3(x, s * (rc - 3.4)"); _r("for x, a in e], r1, M['teal'], 10), M['teal']))", "for x, a in e], r1, M['stl'], 10), M['stl']))")
_cutline("for a_ in ([(1166, 267)"); _cutline("p.append(txr('PROJECT ATOM 9', (1053, 296.6)", "        for t_, a, b_, h_ in (('ENERGY CELL 9', (1128, 275.4), (1158, 272.6), 3.0), ('CHARGE', (1128.6, 279.8), (1147, 278), 3.0), ('OUTPUT ARC', (1129, 284.2), (1154, 281.8), 3.0), ('9.5', (1168, 279.4), (1177, 278.4), 3.6), ('SER 09-14', (1128, 293.2), (1150, 291), 3.0), ('LOT 7', (1160, 290), (1178, 288.2), 3.2), ('DYN A 5', (1128, 297.4), (1148, 295.4), 3.0), ('M9', (1160, 294.4), (1167, 293.7), 3.2)): p.append(txr(t_, a, b_, rc + .15, s, W, h_))\n")
_r("GLT.extend([st([(u, v - .9), (u + 7, v - 1.4), (u + 7, v + .5), (u, v + 1)], YR + .7, s, M['teal'], .12) for u, v in ((998, 241.4), (1009, 240.6))])", "p.append(txr('A9 80:40', (996, 243.4), (1027, 240.8), YR + .75, s, W, 7.4))")
_cutline("p.append(st([(1034.6, 216), (1041.6", "        for u, v in ((1053, 237.6), (1063, 236.8)): p += [disc(u, v, YR + .3, 3.4, 1, s, K, 24), disc(u, v, YR + .5, 2.8, 1, s, M['stl'], 24), disc(u, v, YR + .7, 1.4, 1, s, M['gyl'], 16)]\n        p += [disc(1088, 235.6, YR + .3, 7.4, 1.2, s, K, 32), disc(1088, 235.6, YR + 1.8, 6.2, 2.4, s, M['stl'], 32), disc(1088, 235.6, YR + 2.6, 4.4, 1.2, s, M['gold'], 28), disc(1088, 235.6, YR + 2.9, 3.4, 1.2, s, M['edg'], 24)]\n")
_cutline("for i in range(13): u = 1146.4", "        p.append(st(DKP, YR, s, M['stz'], .05)); frame_(p, Tr, DKP, s); engr(p, Tr, DKS, 980, 180, s, .32, .2, 1.5); fillc(p, Tr, DKP, [cmo(zq(L, 980, 180), 1.3) for L in DKS], s, 4.6, 1.9, 5, .2, 1200)\n")
_cutline("p.append(st([(1013, 351), (1139", "        p.append(st(BTP, YR, s, M['stz'], .05)); frame_(p, Tr, BTP, s); engr(p, Tr, BTS, 980, 180, s, .26, .16, 1.4); fillc(p, Tr, BTP, [cmo(zq(L, 980, 180), 1.3) for L in BTS], s, 3.4, 1.7, 6, .2, 1600)\n")
DKP = [(1095.6, 223), (1203.6, 216.4), (1203.6, 238), (1101.8, 244.4)]; BTP = [(987.5, 350.4), (1201, 326.4), (1200, 339.6), (984, 365)]
DKS = [[(480, 186), (520, 230), (570, 240), (600, 200), (580, 176), (550, 190), (560, 210)], [(500, 176), (540, 176), (560, 170)], [(500, 246), (520, 246), (540, 242)], [(610, 240), (620, 190), (660, 164), (700, 174), (690, 200), (668, 196)], [(630, 236), (650, 210), (680, 230), (720, 236)], [(700, 226), (740, 200), (760, 164), (800, 156)], [(740, 230), (770, 190), (820, 176), (840, 200), (820, 220), (800, 208)], [(780, 226), (820, 226), (850, 224)], [(850, 160), (870, 180), (850, 200), (880, 224)], [(810, 156), (840, 166), (880, 154)], [(590, 168), (610, 172), (640, 160)]]
BTS = [[(40, 716), (70, 690), (90, 722)], [(100, 706), (130, 678), (150, 710), (170, 690)], [(190, 700), (210, 668), (250, 672), (240, 700), (218, 694)], [(270, 696), (300, 660), (330, 690)], [(350, 684), (370, 652), (400, 676), (430, 646)], [(440, 676), (470, 644), (500, 668)], [(510, 660), (530, 634), (560, 640), (550, 664), (530, 658)], [(580, 654), (610, 626), (640, 650)], [(660, 646), (680, 616), (710, 640), (740, 610)], [(750, 636), (780, 606), (810, 628)], [(820, 622), (840, 602), (866, 608), (858, 628), (840, 622)]]
_i = _b.index("b(1094), .3), (b(1094), 11.0)"); _i = _b.rindex("p.append(lx(0, za, [(", 0, _i); _j = _b.index("; p.append(lx(0, za, [(b(1152)", _i); _b = _b[:_i] + "PLC.append(lx(0, za, [(b(1094), .3), (b(1094), 11.0), (b(1150), 11.0), (b(1150), .3)], M['pls'], 48))" + _b[_j:]
_r("; p.append(lx(0, za, [(b(1136), 11.15), (b(1141), 11.15), (b(1141), 10), (b(1136), 10)], D, 48))", ""); _r("for u in (1098, 1147.6): GLT", "for u in (1096,): GLT")
_cutline("addp(p, lnC(Th, [(1217.8, 200)", "        addp(p, lnC(Th, [(1217.8, 200), (1217.4, 326), (1214.8, 338), (1208.6, 347.4)], s, K, .5, .0, 4))\n")
_cutline("p.append(pl([(1243, 303), (1247.6", "        p.append(pl([(1243, 303), (1247.6, 293), (1256, 288.4), (1312, 282.6), (1311, 302), (1296, 303.6), (1289, 310.4), (1244, 317)], YH - .6, 1.8, .4, G, s, 1)); p.append(pl([(1243, 319.6), (1290, 313.4), (1298, 306), (1312, 304.6), (1311, 310), (1266, 318), (1244, 322.8)], YH - 1.0, 1, .3, L, s, .6)); emblem9(p, Th, s)\n")
_cutline("for P, m in (([(1218, 265), (1256, 262)"); _cutline("for u, v in ((1222, 251), (1309.6, 265))", "        for u, v in ((1246, 186), (1305, 183)): addp(p, lnC(Th, ell(u, v, YH, 3.2, 20) + ell(u, v, YH, 3.2, 20)[:1], s, K, .3, .0, 3), lnC(Th, ell(u, v, YH, 1.6, 14) + ell(u, v, YH, 1.6, 14)[:1], s, M['edg'], .25, .0, 3))\n")
_r("    # accumulator bottle on the deck", "    p.append(lx(0, zc, [(xa + 16, 17), (xa + 16, rc - 1), (xa + 15, rc), (xa + 2, rc), (xa + 1, rc - 1), (xa + 1, 17)], M['gyl'], 80))\n    for i in range(14): a = 2 * math.pi * i / 14; p.append(mat(rcz([(xa + 11, a - .07), (xa + 11, a + .07), (xa + 6.4, a + .07), (xa + 6.4, a - .07)], rc - .6, rc + .12, zc, K), K))\n    # accumulator bottle on the deck")
def emblem9(p, T, s):                                                                       # own mark: a bolt through a broken ring with blade wings
    z = lambda L: zq(L, 980, 180); m = M['gyd']; e = M['gyl']
    for P in ([(1200, 80), (1183, 178), (1228, 181), (1164, 328), (1184, 233), (1138, 233)], [(1080, 102), (1106, 150), (1132, 192), (1112, 192)], [(1084, 188), (1108, 206), (1130, 234), (1112, 238)], [(1098, 238), (1126, 252), (1152, 262), (1120, 264)], [(1286, 92), (1268, 142), (1232, 186), (1262, 184)], [(1280, 176), (1262, 202), (1236, 224), (1258, 226)], [(1258, 232), (1240, 246), (1214, 254), (1240, 256)], [(1154, 336), (1172, 348), (1198, 334), (1172, 380)]): p.append(st(z(P), YH, s, m, .5)); addp(p, lnC(T, z(P + P[:1]), s, e, .22, .4, 3))
    for a0, a1 in ((-128, -38), (24, 74), (106, 172)):
        A = [(1178 + 76 * math.cos(math.radians(a0 + (a1 - a0) * i / 14)), 222 + 114 * math.sin(math.radians(a0 + (a1 - a0) * i / 14))) for i in range(15)]; addp(p, lnC(T, z(A), s, m, 1.0, .1, 2), lnC(T, off(z(A), 1.4), s, e, .24, .1, 2))
# --- core: gold on the sleeve, solid engraved drum, plasma column
SLU = [(413, 142), (440, 160), (500, 200), (560, 234), (598, 200), (625, 140), (640, 134), (664, 146), (680, 238), (600, 244), (540, 260), (450, 252), (438, 200)]; SLL = [(440, 292), (560, 284), (680, 270), (675, 348), (650, 374), (600, 320), (560, 306), (500, 346), (440, 396), (416, 404)]
SLS = [[(446, 220), (460, 246), (484, 236), (476, 208), (456, 212)], [(470, 196), (500, 222), (530, 236)], [(500, 246), (530, 240), (560, 244)], [(610, 214), (640, 226), (668, 220), (660, 190), (636, 196), (640, 214)], [(620, 176), (640, 160), (654, 176), (640, 190)], [(452, 300), (480, 296), (492, 320), (470, 336), (456, 318)], [(500, 300), (530, 306), (560, 294)], [(610, 290), (640, 284), (664, 296), (656, 326), (632, 316)], [(450, 380), (466, 356), (490, 346)], [(630, 340), (650, 356), (662, 336)]]
DRS = [[(1050, 12), (1110, 60), (1130, 130), (1080, 190), (1050, 215)], [(1060, 60), (1090, 120), (1058, 170)], [(1110, 10), (1160, 60), (1190, 120)], [(1160, 5), (1200, 60), (1240, 120), (1290, 150), (1330, 170)], [(1200, 2), (1260, 60), (1310, 110), (1370, 130)], [(1250, 10), (1320, 60), (1380, 100)], [(1060, 225), (1120, 225), (1160, 200), (1158, 176), (1136, 182)], [(1290, 230), (1340, 215), (1384, 225)], [(1168, 150), (1196, 156), (1202, 126), (1180, 112), (1168, 130), (1182, 138)], [(1240, 150), (1262, 156), (1268, 126), (1246, 116), (1238, 132), (1250, 138)], [(1300, 196), (1322, 210), (1340, 190), (1322, 172), (1306, 184)], [(1064, 190), (1084, 176), (1104, 190), (1090, 206)], [(1330, 20), (1366, 50), (1386, 70)], [(1080, 14), (1096, 34), (1110, 40)], [(1350, 160), (1370, 180), (1388, 176)]]
_i = _b.index("    # glass drum: ribbed carrier"); _j = _b.index("    p.append(lx(0, 0, [(x2 + 2, RD - 2.6)")
_b = _b[:_i] + """    o = lx(0, 0, [(x1 - 1, 30), (x1 - 1, RD - .6), (x1 - 2, RD), (x2 + 1, RD), (x2, RD - .6), (x2, 30)], M['stz'], 160); p.append(o); Tdr = tree(o)
    for x_ in (x1 - 5, x1 - 7, x2 + 5): p.append(lx(0, 0, [(x_ + .5, RD - .6), (x_ + .5, RD + .1), (x_, RD + .3), (x_ - .5, RD + .1), (x_ - .5, RD - .6)], M['gold'], 128))
    for s in (1, -1):
        engr(p, Tdr, DRS, 440, 270, s, .42, .24, 1.8); engr(p, Tdr, [[(a, 474 - b_) for a, b_ in L] for L in DRS], 440, 270, s, .42, .24, -1.8)
        DRF = [zq([(1040, 4), (1395, 60), (1398, 420), (1040, 470)], 440, 270)]; DX_ = [cmo(zq(L, 440, 270), 1.3) for L in DRS] + [cmo(zq([(a, 474 - b_) for a, b_ in L], 440, 270), 1.3) for L in DRS] + [zq([(1218 + 48 * math.cos(a), 236 + 58 * math.sin(a)) for a in [6.283 * i / 30 for i in range(31)]], 440, 270)] + [zq([(1218 + k_ * math.cos(a), 236 + k_ * math.sin(a)) for a in [6.283 * i / 16 for i in range(17)]], 440, 270) for k_ in (6, 24, 40)]
        fillc(p, Tdr, DRF[0], DX_, s, 6, 2.3, 8, .24, 3200)
        for F_ in (SLU, SLL): frame_(p, Ts, zq(F_, 440, 270), s); fillc(p, Ts, zq(F_, 440, 270), [cmo(zq(L, 440, 270), 1.3) for L in SLS], s, 3.6, 1.5, 9, .2, 1500)
        engr(p, Ts, SLS, 440, 270, s, .36, .22, 1.4)
""" + _b[_j:]
_cutline("for L_ in ([(606, 326), (608, 324)"); _r("p.append(cq(TL, 14.8, 14.8, .6, M['bot'], r=1)); GLT.append(cq([(a, b)", "p.append(soft(cq(TL, 14.8, 14.8, .6, M['stl'], r=1), .4)); GPX.append(cq([(a, b)"); GPX = []
_i = _b.index("CGL.append(lx(0, zc, [(xb - 6, rc)"); _j = _b.index("    p.append(lx(0, zc, [(xs1 - 6, .3)")
_b = _b[:_i] + """xe_ = xa + 17; PLC.append(lx(0, zc, [(xb - 2, 10), (xb - 3, rc - 2.6), (xe_ + 1, rc - 2.6), (xe_, 10)], M['pls'], 72)); CGL.append(lx(0, zc, [(xb - 6, rc), (xe_, rc), (xe_, rc - .8), (xb - 6, rc - .8)], M['lens'], 72)); PLC.append(lx(0, zc, [(xe_ + 5, rc - 2.8), (xe_ + 4, rc - 1.6), (xe_ + 1, rc - 1.6), (xe_, rc - 2.8)], M['hot'], 72))
    for L_ in ([(838, 317), (887, 314.6), (895, 305), (907, 299.6), (916, 311.6), (931, 310), (946, 283), (966, 281), (979, 303), (1004, 300)], [(838, 324.6), (890, 323.6), (936, 319.4), (951, 304.6), (964, 303), (972, 316), (1004, 313)], [(838, 331), (900, 330), (960, 327)], [(940, 275), (980, 270), (996, 274)]):
        for s in (1, -1):
            V = [onc2(u, v, rc - 2.4, zc) for u, v in L_]; W_ = []
            for (x_, a_), (y_, b_) in zip(V, V[1:]): W_ += [at3(x_ + (y_ - x_) * k / 4, s * (rc - 2.4) * math.cos(a_ + (b_ - a_) * k / 4), zc + (rc - 2.4) * math.sin(a_ + (b_ - a_) * k / 4)) for k in range(4)]
            PLC.append(mat(tube_path('cir', W_, .7, M['hot'], 6), M['hot']))
""" + _b[_j:]
_b = _b.replace("(xs1 - 16, 19), (xs1 - 19, 19), (xs1 - 19, .3)], D, 48))", "(xs1 - 16, 19), (xs1 - 19, 19), (xs1 - 19, .3)], D, 48))")
_cutline("    p.append(lx(0, zc, [(xs1 - 6, .3)"); _b = _b.replace("def build_core():", "def build_core():\n    global GPX", 1)
_b = _b.replace("return J('Core', p)", "[bpy.data.objects.remove(w_) for w_ in GPX]; GPX.clear(); return J('Core', p)")
_r("D, K, B, G = M['pol'], M['blk'], M['blu'], M['gyd']", "D, K, B, G = M['cf'], M['blk'], M['cf'], M['gyd']"); _cutto("        P = [(1060.6, 410), (1063, 402)", "        for r0, m in ((4.0, K)", "        addp(p, lnC(T, [(1046, 384), (1062, 402), (1086, 500)], s, K, .4, .0, 4), lnC(T, [(1088, 500), (1160, 447), (1222, 402)], s, K, .4, .0, 4))\n"); _cutline("for r0, m in ((4.0, K)"); _cutline("addp(p, lnC(Tb, cmo([(1250, 372)")
exec(_b)

FER = [((783, 267.5), (825.6, 266), 13.4), ((790, 303), (836.6, 301.4), 14.6), ((790, 345), (836.6, 343.4), 14.6), ((783, 374), (825.6, 373), 13.0)]
def build_hoses():                                                                          # four steel ferrules and four glowing plasma lines curling into the body
    K, L, G = M['blk'], M['gyl'], M['gry']; p = []; H_ = [(0, 12.6), (1, 13.6), (2, 13.6), (3, 12.6)]
    for (L_, r), (fa, fb, rf) in zip(HO, FER):
        A = [Vector(at_px(*a)) for a in L_]; A = [A[0] * 2 - A[1]] + A + [A[-1] * 2 - A[-2]]; C = []
        for i in range(1, len(A) - 2):
            a, b, c, d = A[i - 1:i + 3]; k = max(2, int((c - b).length / 2.4)); C += [.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for t in [j / k for j in range(k)]]
        D = [0.0]
        for a, b in zip(C, C[1:]): D.append(D[-1] + (b - a).length)
        at = lambda d: next((i for i, e in enumerate(D) if e >= d), len(C) - 1); R0 = r * 1.24; ie = at(D[-1] - 7)
        for s in (1, -1):
            f = lambda P: [mir(c, s) for c in P]; PLH.append(mat(tube_path('ph', f(C[at(38):]), R0, M['plh'], 22), M['plh'])); n0 = (C[at(44)] - C[at(38)]).normalized(); a0 = C[0]; b0 = C[at(42)]
            p.append(lathe3(mir(a0, s), mir(b0, s), [(0, .3), (0, r + .6), (.06, r + 2.2), (.12, r + 2.2), (.17, r + 3.0), (.82, r + 3.0), (.84, r + 2.6), (.87, r + 2.6), (.89, r + 3.1), (.97, r + 3.1), (1, r + 2.0), (1, .3)], G, 40)); p.append(mat(tube_path('k', f([C[0], C[at(4)]]), r + 1.6, K, 24), K))
            m_ = (C[-1] - C[ie]).normalized(); p.append(lathe3(mir(C[ie] - m_ * 3, s), mir(C[-1] + m_ * 4, s), [(0, R0 - .5), (0, R0 + 1.6), (.2, R0 + 2.2), (1, R0 + 2.2), (1, .3)], L, 32))
            q_ = random.Random(int(L_[0][1]))
            for k in range(18):                                                              # bright sparks drifting just under the skin
                i = q_.randrange(at(46), at(D[-1] - 16)); n = Vector((q_.uniform(-.3, .3), 1, q_.uniform(-.9, .9))).normalized(); t = (C[i + 1] - C[i]).normalized(); n = (n - t * n.dot(t)).normalized(); c = C[i] + n * (R0 - .1); l = q_.uniform(.6, 2.6); PLH.append(mat(tube_path('sp', f([c - t * l / 2, c + t * l / 2]), q_.uniform(.25, .7), M['hot'], 5), M['hot']))
    return J('Hoses', p)

def build_mag():
    D, K, G, L = M['pad'], M['blk'], M['gry'], M['gyl']; p = []; Y = 10.6
    o = cq([(800, 474), (929, 458), (929, 556), (800, 578)], Y, Y, 1.6, M['drb'], r=1); p.append(soft(o, .8)); p.append(cq([(799.4, 575), (929, 553), (929, 556.6), (799.4, 579)], Y + .5, Y + .5, 1.6, M['stl'], r=.6)); o = cq([(799.4, 579), (929, 557), (929, 577), (927, 582), (921, 586), (808, 604.6), (802, 603), (799.4, 598)], Y + .3, Y + .3, 2.0, D, r=2); p.append(soft(o, .9)); Tb = tree(o)
    for s in (1, -1):
        o = pl([(827, 480), (850, 477), (850, 534), (853, 537.4), (883.6, 547.6), (883.6, 563.6), (827, 573)], Y + 1.0, 2.0, .3, G, s, 1); p.append(o); o2 = pl([(858, 476), (928.6, 466), (928.6, 555.4), (886, 562.6), (886, 545.6), (860, 536), (858, 532)], Y + 1.0, 2.0, .3, G, s, 1); p.append(o2); T2 = tree(o2); p.append(pl([(851, 477), (857, 476.2), (857, 532), (886, 543), (884, 546.4), (852, 535.6)], Y + .3, 1, .1, M['gyd'], s, .5))
        addp(p, lnC(T2, [(861.6, 528.6), (888, 540)], s, M['wht'], .6, .05, 4), lnC(T2, [(861, 531), (887.6, 542.4)], s, M['edg'], .3, .05, 4), lnC(Tb, [(883, 573), (883, 588)], s, K, .5, .0, 4))
        p.append(pl([(921, 480), (924, 477.6), (928.8, 476.8), (928.8, 540), (923, 541), (921, 537)], Y + 1.7, 1.8, .4, L, s, .8)); addp(p, lnC(T2, [(928, 475.6), (923, 476.4), (919.6, 480), (919.6, 538), (923, 542.6), (928, 541.6)], s, K, .35, .0, 4)); p += [disc(863, 520.6, Y + 1.1, .7, 1, s, M['edg'], 10)]
    return J('Mag', p)

def build_optic():                                                                          # open holo sight: thin hood, clear raked window, reticle glass
    G, K, D, L = M['gry'], M['blk'], M['gyd'], M['gyl']; p = []; Y = 19.0; w = 1.7
    b_ = cq([(844, 158), (846, 150), (852, 146.6), (938, 140.6), (939.6, 155), (938, 157)], 17.6, 17.6, 1.6, G, r=1); p.append(soft(b_, .5)); Tb = tree(b_); nz = cq([(819, 152), (825, 142.6), (848, 139.4), (858, 143.6), (858, 157), (820, 158)], 13, 13, 2.4, G, r=1.4); p.append(soft(nz, .6)); Tn = tree(nz); p.append(cq([(827, 147), (844, 144.6), (845, 138.9), (828, 141.9)], 9, 9, .6, K, r=1))
    OUT = [(852, 146), (864, 140.6), (880, 135.6), (893, 131), (902, 123.6), (907, 112), (909.6, 99), (912.6, 93), (918, 91), (933, 90), (938.6, 93), (941, 100), (943.4, 133), (940, 142), (938, 147), (852, 149)]
    o = cq(OUT, Y, Y, 4.4, G, r=1.6); xa, xb = Xp(840, 120, 0), Xp(960, 120, 0); zt = CAM.at_y(922, 90.6, Y)[1]; zb = CAM.at_y(900, 141, Y)[1]; cut(o, xprism(hs([(Y - w - 3, zt - w), (Y - w, zt - w - 3), (Y - w, zb + 2), (Y - w - 2, zb)]), xa, xb, M['bli'])); o = soft(o, .6); p.append(o); T = tree(o)
    xw0, xw1 = Xp(905, 112, 0), Xp(884, 136, 0); zw1 = zt - w; RK = [(CAM.at_y(909, 97, Y)[0], zw1), (CAM.at_y(903.6, 119, Y)[0], (zw1 + zb) / 2 - 1), (CAM.at_y(890, 133, Y)[0], zb)]
    for i, (a, c) in enumerate(zip(RK, RK[1:])): GPN.append(_mesh('pane', [tuple(at3(a[0] - 2, Y - w, a[1])), tuple(at3(a[0] - 2, -(Y - w), a[1])), tuple(at3(c[0] - 2, -(Y - w), c[1])), tuple(at3(c[0] - 2, Y - w, c[1]))], [(0, 1, 2, 3)], M['lens']))
    xg = RK[0][0] - 9; zc = (zt - w + zb) / 2 + .6; hh = (zt - w - zb) / 2 - 1.2; hw = Y - w - .8; rr_ = [(hw - 4, hh), (hw - 1, hh - 1), (hw, hh - 4), (hw, -hh + 3), (hw - 1.4, -hh + .6), (hw - 4, -hh)]; ring = rr_ + [(-a, b) for a, b in rr_[::-1]]
    GLT.append(mat(tube_path('fr', [at3(xg, a, zc + b) for a, b in ring + ring[:1]], .42, M['blg'], 6), M['blg'])); p.append(mat(tube_path('fk', [at3(xg - 1.2, a * 1.03, zc + b * 1.03) for a, b in ring + ring[:1]], .9, K, 6), K))
    for P in ([(-4, 9), (0, 12.4), (4, 9)], [(-4, -9), (0, -12.4), (4, -9)], [(-hw + .6, 0), (-hw + 6, 0)], [(hw - .6, 0), (hw - 6, 0)]): GLT.append(mat(tube_path('rt', [at3(xg + .2, a, zc + min(hh - 2, max(-hh + 2, b))) for a, b in P], .34, M['blg'], 5), M['blg']))
    for s in (1, -1):
        c = [(925.5 + 8.6 * math.cos(a), 117.6 + 11.4 * math.sin(a)) for a in [2 * math.pi * i / 36 for i in range(37)]]; GLT.extend([w_ for w_ in (lnC(T, c, s, M['blg'], .5, .1, 2), lnC(T, [(914.8, 118), (920.6, 117.6)], s, M['blg'], .5, .1, 2), lnC(T, [(930.6, 117.4), (936.6, 117)], s, M['blg'], .5, .1, 2), lnC(T, [(925.6, 103.6), (925.6, 111)], s, M['blg'], .5, .1, 2), lnC(T, [(925.6, 124.6), (925.6, 131.6)], s, M['blg'], .5, .1, 2)) if w_]) if 0 else [addp(GLT, lnC(T, L_, s, M['blg'], .5, .1, 2)) for L_ in (c, [(914.8, 118), (920.6, 117.6)], [(930.6, 117.4), (936.6, 117)], [(925.6, 103.6), (925.6, 111)], [(925.6, 124.6), (925.6, 131.6)])]
        p.append(pl([(888, 147), (908, 145.4), (908, 152.6), (888, 154)], 17.9, 1, .3, K, s, .5)); p.append(pl([(917, 146), (935, 144.6), (937, 153), (917, 154)], 18.0, 1, .3, L, s, .5)); p.append(pl([(932, 137), (936, 136.6), (936, 144), (932, 144.4)], Y + .1, 1, .1, K, s, .5)); addp(p, lnC(Tb, [(878, 143), (878, 153)], s, K, .8, .0, 3), lnC(T, [(884, 141), (906, 138.6), (930, 137)], s, K, .4, .0, 4))
        addp(p, lnC(T, [(864, 141.4), (880, 136.6), (893.4, 132), (902.6, 124.4), (907.6, 112.4), (910.4, 99.4), (913.4, 94)], s, M['edg'], .4, .0, 3))
    print('SIGHT', round(xg, 1), round(zc, 1)); return J('Optic', p)

def weave(n, light, scale):                                                                 # woven carbon that also reaches the bake
    m = M[n]; nt = m.node_tree; pb = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ge = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, math.radians(45), 0); ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale; nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], ck.inputs['Vector'])
    vm = nt.nodes.new('ShaderNodeMix'); vm.data_type = 'RGBA'; nt.links.new(ck.outputs['Fac'], vm.inputs[0]); bc = pb.inputs['Base Color']
    if bc.links: nt.links.new(bc.links[0].from_socket, vm.inputs[6])
    else: vm.inputs[6].default_value = tuple(bc.default_value)
    vm.inputs[7].default_value = (*[(int(light[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1); nt.links.new(vm.outputs[2], bc); BAKE[m.name]['color'] = vm.outputs[2]
def brush(n, amt, sc=(30, 2800, 2800)):
    m = M[n]; nt = m.node_tree; pb = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); ge = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = sc; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1; nz.inputs['Detail'].default_value = 3; nt.links.new(ge.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs['Vector'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = .3, .7, 1 - amt * .42, 1 + amt * .3; nt.links.new(nz.outputs[0], mr.inputs[0]); vm = nt.nodes.new('ShaderNodeVectorMath'); vm.operation = 'SCALE'; bc = pb.inputs['Base Color']
    if bc.links: nt.links.new(bc.links[0].from_socket, vm.inputs[0])
    else: vm.inputs[0].default_value = tuple(bc.default_value)[:3]
    nt.links.new(mr.outputs[0], vm.inputs['Scale']); nt.links.new(vm.outputs[0], bc); BAKE[m.name]['color'] = vm.outputs[0]
def build_all():
    materials()
    W_ = lambda n, a, b, sd, **k: wornH('dbx_' + n, a, b, **{**dict(metal=.7, rough=.42, wear='#a8a6a2', edge=.8, scratch=.15, dirt=.2, patch=0, pits=.02, rust=.0), **k}, seed=sd)
    G_ = dict(metal=.9, rough=.27, wear='#dcdad4', edge=.8, scratch=.12, dirt=.12, pits=0); C_ = dict(metal=.25, rough=.4, wear='#4a4a4e', edge=.3, scratch=.03, dirt=.1)
    for i, (n, a, b, k) in enumerate((('gry', '#b2afa9', '#a7a49e', G_), ('gyl', '#d4d1ca', '#c8c5be', G_), ('gyd', '#5a5853', '#504e4a', dict(metal=.8, rough=.42)), ('gy4', '#403e3a', '#383633', {}), ('chr', '#8f9296', '#808388', dict(metal=1., rough=.18, wear='#b8bcc2')), ('blu', '#aeaba5', '#a3a099', G_), ('bl2', '#7e7c77', '#73716c', dict(metal=.9, rough=.34)), ('ble', '#e0ddd6', '#d4d1ca', G_), ('stz', '#a29c8e', '#969082', dict(metal=.85, rough=.34, wear='#a89c80', edge=.4)), ('bdk', '#2a2926', '#24231f', {}), ('wht', '#e4e2dc', '#d8d6d0', dict(metal=.05, rough=.45, edge=.1)), ('tea', '#5a5853', '#504e4a', {}), ('pol', '#1c1c1d', '#161617', C_), ('pad', '#1d1c1b', '#181716', dict(metal=.05, rough=.7, wear='#444', edge=.3)), ('drb', '#1b1b1c', '#151516', dict(metal=.4, rough=.4)), ('cf', '#17171a', '#121214', C_), ('stl', '#a8a59e', '#9a9790', dict(metal=.95, rough=.26)), ('edg', '#cfccc4', '#c0bdb5', dict(metal=.95, rough=.26)), ('blk', '#0d0d0e', '#0a0a0b', dict(metal=.1, rough=.65, edge=.1, scratch=.03)), ('shd', '#22211f', '#1b1a19', dict(metal=.3, rough=.6, edge=.3)), ('gold', '#cdae62', '#bf9f54', dict(metal=1., rough=.24, wear='#f4dc9a', edge=.4, scratch=.05)), ('gdk', '#a88844', '#98783a', dict(metal=1., rough=.34, wear='#c8a458', edge=.3, scratch=.05)), ('bli', '#1c3a66', '#17325a', dict(metal=.2, rough=.3, edge=0)), ('len2', '#b0aca4', '#a09c94', dict(metal=.9, rough=.3)))): M[n] = W_(n, *((a, b) if len(a) == 7 else (a, a)), 98700 + i, **{k_: (v if v != '#444' else '#444444') for k_, v in k.items()})
    for n, a in (('gry', .5), ('gyl', .5), ('blu', .5), ('stz', .35), ('bl2', .35), ('stl', .3)): brush(n, a)
    weave('cf', '#2e2e32', 520); weave('pol', '#2e2e32', 520); M['hos'] = M['gry']; M['mgp'] = M['gry']
    energy('teal', '#30e6ec', 1.0); energy('blg', '#48b8f4', 1.0); energy('hot', '#d8fbff', 1.0); energy('cel', '#2a94e8', 1.0); energy('ce2', '#8fdcff', 1.0); energy('bot', '#4a90dc', 1.0)
    M['pls'] = wornH('dbx_pls', '#4a8ae4', '#98ccfa', metal=0, rough=.5, wear='#cfeaff', edge=.3, scratch=0, dirt=0, patch=1.6, pits=0, seed=98790); M['plh'] = wornH('dbx_plh', '#a6d0f8', '#6c9cdc', metal=0, rough=.5, wear='#e0f4ff', edge=.2, scratch=0, dirt=0, patch=1.8, pits=0, seed=98791)
    M['lens'] = simple('dbx_gls', '#3f8fe0', rough=.05); M['pin'] = M['dk'] = M['gyd']; O = {}; [L.clear() for L in (GLT, CEL, GPN, CGL, GL, COI, PLH, PLC, GPX)]
    for n, f in (('ProngUp', build_prongup), ('ProngLo', build_pronglo), ('Body', build_body), ('Rear', build_rear), ('Core', build_core), ('Hoses', build_hoses), ('Frame', build_frame), ('Mag', build_mag), ('Optic', build_optic)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    O['Trigger'] = J('Trigger', [bevel(cq([(1002, 376), (1022, 374), (1027, 390), (1027, 404), (1020, 414), (1008, 414), (1003, 404), (1004, 392)], 5.4, 5.4, 1.4, M['drb'], r=1), .6, 2, 25)]); O['Trigger'].name = 'Trigger'
    for n, k in (('GlowCoils', COI), ('GlowBlue', GLT), ('PlasmaHoses', PLH), ('PlasmaCore', PLC), ('OpticGlass', GPN), ('OpticGlassCore', CGL)):
        if k: O[n] = join(n, [w for w in k if w]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-6], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 1060, 460); pr('TRIG', 1005, 400); pr('FORE', 650, 480); tri_report(O)
    return finish(O, 'DYNABEAM', {}, {'Trigger': at3(Xp(1014, 378), 0, Zp(1014, 378)), 'Mag': at3(Xp(865, 480), 0, Zp(865, 480))})
