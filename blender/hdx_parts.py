# HOME DEFENDER v2 parts (exec'd by build_hdx.py). px = refs/myth/hdx_side.png (rectified 3/4 ref, muzzle left),
# X = (1131 - u) * 0.5, Z = (172 - v) * 0.5 (mm). Old game frame kept (muzzle X = 548). True ref widths (memory true-ref-widths).
# Ref parts: barrel with flared muzzle ring + ghost-ring front sight hood; perforated round heat shield (2 hole rows);
# magazine tube with knurled cap + barrel clamp; ribbed pump forend with front collar; olive-grey receiver with top rail,
# ejection port + shell latch, stamped "UTIL-CG Model 7 / 136A" + serial/calibre + "ARMORY SERVICE"; tall rear ghost sight;
# squared trigger guard, trigger, safety; stippled pistol grip; worn blue-grey stock with butt pad and our gear emblem.
# Moving: Forend (pump), Trigger, Safety, Ejector, Shell (hidden).
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef cp3')[0])
BV, MV, HSV = 172, 290, 158                     # barrel / magazine tube / heat shield axes (v)
HR, HP, HK, HG = 18.0, 25.0, 20.0, 15.0           # receiver / pump / stock / grip half-widths (ref proportions)
def sl(pts, hw, ch, m, r=4, yc=0.0): return slab('s', pts, hw, ch, m, r, yc)
def tube(u0, u1, r, v, m, seg=28): return mat(plathe('t', [(X(u0), 0), (X(u0), r), (X(u1), r), (X(u1), 0)], seg, Z(v)), m)
def ring(u0, u1, r0, r1, v, m, seg=28): return mat(plathe('r', [(X(u0), r0), (X(u0), r1), (X(u1), r1), (X(u1), r0)], seg, Z(v)), m)
def gear2(u, v, R, s, y, m, teeth=8):
    o = []
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; t = 0.26
        P = [(u + R * .62 * math.cos(a - t), v + R * .62 * math.sin(a - t)), (u + R * math.cos(a - t * .6), v + R * math.sin(a - t * .6)),
             (u + R * math.cos(a + t * .6), v + R * math.sin(a + t * .6)), (u + R * .62 * math.cos(a + t), v + R * .62 * math.sin(a + t))]
        o.append(PL(P, s, y, m, 0.5, 0.1))
    o.append(loopl(circ(u, v, R * .5, 18), s * (y + .3), m, 0.9)); o.append(PL([(u - R * .25, v + R * .3), (u, v - R * .35), (u + R * .25, v + R * .3)], s, y, m, 0.5, 0.1))
    return o

def build_barrel():
    p = [tube(60, 1110, 15.0, BV, M['stl'])]
    p.append(mat(plathe('mz', [(X(34), 13.0), (X(34), 20.5), (X(40), 21.5), (X(96), 21.5), (X(102), 19.0), (X(102), 13.0)], 32, Z(BV)), M['stl']))
    p.append(tube(32, 42, 13.4, BV, M['blk'], 20))
    for u in (60, 82): p.append(ring(u, u + 4, 21.4, 22.0, BV, M['dk']))
    # heat shield: perforated round sleeve with end lips
    hs = mat(plathe('hs', [(X(392), 17.0), (X(392), 27.5), (X(400), 28.6), (X(1080), 28.6), (X(1086), 27.0), (X(1086), 17.0)], 36, Z(HSV)), M['stl'])
    for k in range(11):
        for sg in (1, -1):
            cut(hs, cyl('ho', (X(470 + 62 * k), Z(128)), 3.6, sg * 14, sg * 40, 'Y', 12))
            if k < 10: cut(hs, cyl('ho', (X(500 + 62 * k), Z(166)), 3.6, sg * 14, sg * 40, 'Y', 12))
    p.append(hs)
    for a, b, r in ((380, 404, 30.5), (1072, 1100, 30.5), (330, 346, 17.6), (1100, 1112, 19.0)): p.append(ring(a, b, 14.6 if r < 20 else 26.0, r, BV if r < 20 else HSV, M['dk'], 32))
    for s in (1, -1): p.append(sl(rrect(700, 184, 800, 198, 4), 1.0, 0.3, M['dk'], 2, s * 23.6))       # shield slot plate
    # front ghost-ring sight hood
    fh = sl([(92, 126), (100, 70), (130, 44), (190, 44), (225, 70), (240, 126)], 6.0, 1.6, M['dk'], 8)
    through(fh, [(120, 120), (128, 80), (148, 62), (182, 62), (204, 80), (212, 120)], ch=0.4, hw=20); p.append(fh)
    p.append(sl([(160, 70), (172, 70), (174, 126), (158, 126)], 1.6, 0.4, M['red'], 1))
    return J('Barrel', snap2(p))

def build_mag():
    p = [tube(280, 560, 19.0, MV, M['stl'])]
    p.append(mat(plathe('cp', [(X(172), 0), (X(172), 14), (X(180), 20.5), (X(290), 20.5), (X(292), 19), (X(292), 0)], 32, Z(MV)), M['dk']))
    for a, b in ((420, 440), (500, 516)): p.append(ring(a, b, 18.6, 22.4, MV, M['dk'], 28))
    for k in range(9): p.append(ring(190 + 10 * k, 194 + 10 * k, 20.4, 21.2, MV, M['stl']))
    cl = sl([(246, 196), (334, 196), (334, 262), (246, 262)], 9.0, 1.6, M['dk'], 4); p.append(cl)               # barrel clamp
    for s in (1, -1): p += dscrews([(290, 230)], s, 9.0, 2.2, M['stl'], 1.0)
    return J('Mag', snap2(p))

def build_forend():
    F = OL('Forend', [(520, 230, 340, HP - 6, 8, 10), (540, 220, 350, HP - 2, 9, 12), (1080, 220, 350, HP - 2, 9, 12), (1100, 226, 340, HP - 6, 8, 10)], M['dk'], 0.6)
    p = [F]
    p.append(ring(520, 640, 19.0, 26.5, MV, M['dk'], 32))                                             # front collar
    p.append(ring(560, 572, 26.4, 27.4, MV, M['stl'], 32))
    for s in (1, -1):
        dside_slots(F, s, HP - 2, [(660 + 34 * k, 268, 680 + 34 * k, 336) for k in range(12)], depth=2.4, r=4)
        p.append(line([(650, 236), (1080, 236)], s * (HP - 1.6), M['grp'], 0.5))
    return J('Forend', snap2(p))

def build_receiver():
    R_ = OL('Receiver', [(1092, 100, 270, HR - 3, 6, 4), (1104, 92, 274, HR, 7, 5), (1250, 88, 274, HR, 7, 5), (1260, 88, 256, HR, 7, 5),
                         (1440, 88, 256, HR, 7, 5), (1560, 96, 230, HR - 1, 6, 5), (1600, 104, 210, HR - 3, 5, 4)], M['ol'], 0.5)
    pocket(R_, rrect(1280, 124, 1404, 182, 6), HR, depth=4.0, sides=(1,), ch=0.6)                    # ejection port
    for s in (1, -1):
        dside_slots(R_, s, HR, [(1520, 150, 1600, 172)], depth=1.6, r=4)
        pocket(R_, rrect(1430, 202, 1500, 222, 4), HR, depth=1.2, sides=(s,), ch=0.4)
    p = [R_]
    rail = sl([(1160, 74), (1400, 74), (1404, 90), (1156, 90)], 9.0, 1.4, M['dk'], 2); p.append(rail)
    for k in range(12): p.append(sl(rrect(1166 + 20 * k, 70, 1176 + 20 * k, 76, 1), 9.0, 0.5, M['dk'], 1))
    for s in (1, -1):
        y = s * HR
        p.append(line([(1104, 196), (1440, 196)], y, M['dk'], 0.4))
        p.append(text_plate('UTIL-CG Model 7 / 136A', 1335, 116, 16, s, HR + 0.3, M['wh']))
        p.append(text_plate('S/N 11-CA-0442', 1310, 196, 13, s, HR + 0.3, M['wh']))
        p.append(text_plate('CAL. 12GA UTIL', 1310, 214, 13, s, HR + 0.3, M['wh']))
        p.append(text_plate('ARMORY SERVICE', 1570, 190, 12, s, HR + 0.3, M['wh']))
        p.append(text_plate('UT-MOD-1', 1570, 208, 12, s, HR + 0.3, M['wh']))
        p += dscrews([(1130, 236), (1230, 240), (1420, 240), (1540, 120)], s, HR, 2.0, M['stl'], 1.0)
    # trigger guard
    tg = sl([(1392, 254), (1500, 254), (1500, 306), (1396, 306)], 6.0, 1.4, M['dk'], 4)
    through(tg, [(1406, 258), (1486, 258), (1486, 292), (1408, 292)], ch=0.3, hw=20); p.append(tg)
    return J('Receiver', snap2(p))

def build_sights():
    rs = sl([(1386, 100), (1402, 60), (1434, 44), (1478, 44), (1502, 62), (1516, 100)], 7.0, 1.6, M['dk'], 8)
    through(rs, [(1420, 96), (1428, 70), (1444, 60), (1470, 60), (1484, 70), (1490, 96)], ch=0.4, hw=20)
    return J('Sights', [rs, sl([(1380, 92), (1522, 92), (1524, 104), (1378, 104)], 10.0, 1.2, M['dk'], 2)])

def build_ejector():
    return J('Ejector', [sl([(1300, 140), (1392, 132), (1396, 152), (1304, 158)], 1.4, 0.4, M['stl'], 3, HR - 3.0)])
def build_shell():
    return J('Shell', [ring(1310, 1360, 0, 9.0, 165, M['red'], 16), ring(1360, 1376, 0, 9.4, 165, M['brs'], 16)])
def build_trigger():
    return J('Trigger', [sl([(1440, 254), (1454, 254), (1460, 276), (1454, 298), (1444, 296), (1448, 276)], 3.0, 0.8, M['dk'], 3)])
def build_safety():
    return J('Safety', [mat(bevel(cyl('sf', (X(1480), Z(250)), 3.2, -HR - 2.0, HR + 2.0, 'Y', 16), 0.4, 1), M['red'])])

def build_grip():
    GS = [((1498, 258), (1604, 244), HG), ((1518, 330), (1628, 318), HG), ((1538, 390), (1654, 380), HG), ((1554, 448), (1674, 426), HG - .5)]
    p = [gloft('Grip', GS, M['grp'], 24, .82, 4)]
    for s in (1, -1):
        GP_ = [(1530, 300), (1612, 290), (1648, 410), (1570, 432)]
        p.append(PL(GP_, s, HG + 0.2, M['grp'], 1.0, 0.4))
        for v in range(310, 420, 14):
            for u in range(1536, 1650, 14):
                if inpoly(u, v, GP_): p.append(mat(cprism('kn', [(X(u - 5), Z(v)), (X(u), Z(v - 5)), (X(u + 5), Z(v)), (X(u), Z(v + 5))], 0.7, 0.35, s * (HG + 1.0)), M['grp']))
    return J('Grip', snap2(p))
def inpoly(u, v, P):
    c = False; n = len(P)
    for i in range(n):
        (a, b), (c2, d) = P[i], P[(i + 1) % n]
        if (b > v) != (d > v) and u < (c2 - a) * (v - b) / (d - b + 1e-9) + a: c = not c
    return c

def build_stock():
    S_ = OL('Stock', [(1596, 104, 214, HR - 2, 6, 5), (1640, 104, 230, HK - 4, 8, 6), (1700, 98, 262, HK - 2, 9, 8), (1790, 96, 290, HK, 10, 9),
                      (1880, 96, 298, HK, 10, 9), (1892, 96, 300, HK, 9, 8)], M['stk'], 0.5)
    p = [S_]
    p.append(sl([(1890, 94), (1914, 94), (1916, 302), (1888, 302)], HK + 0.6, 2.0, M['grp'], 4))           # butt pad
    for s in (1, -1):
        p += gear2(1868, 200, 40, s, HK, M['wh'])
        p.append(loopl(rrect(1720, 140, 1850, 260, 20), s * (HK + 0.2), M['grp'], 0.5))
    p.append(sl([(1800, 286), (1860, 292), (1858, 302), (1800, 298)], 4.0, 0.8, M['dk'], 2))                # sling loop base
    return J('Stock', snap2(p))

def build_all():
    materials(); brushed(M['stl']); O = {}
    for n, f in (('Barrel', build_barrel), ('Mag', build_mag), ('Forend', build_forend), ('Receiver', build_receiver), ('Sights', build_sights),
                 ('Ejector', build_ejector), ('Shell', build_shell), ('Trigger', build_trigger), ('Safety', build_safety), ('Grip', build_grip), ('Stock', build_stock)):
        O[n] = f(); O[n].name = n
    O['Barrel'] = join('Barrel', [O['Barrel'], O.pop('Mag')])
    tri_report(O)
    return finish(O, 'HomeDefender', {}, {'Forend': P3(810, MV), 'Trigger': P3(1447, 254), 'Safety': P3(1480, 250), 'Ejector': P3(1300, 145), 'Shell': P3(1340, 165)})
