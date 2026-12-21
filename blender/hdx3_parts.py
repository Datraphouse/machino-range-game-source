# HOME DEFENDER v3 parts (exec'd by build_hdx.py). Traced on refs/myth/hdx_side.png, perspective removed: barrel, shield and receiver tube share
# one level axis (V 158), magazine tube V 272. X = (1131 - u) * 0.5, Z = (172 - v) * 0.5 mm. Section toolkit + sec_kit (never-quick-template-guns).
# Ref parts: flared muzzle, winged front sight on a truss, barrel band to the mag tube, knurled domed cap; perforated round heat shield with
# notched skirts, bolts and a top window; ribbed pump with steel collar and twin action bars; receiver tube with rail, open port + bolt,
# stamped flank, selector, safety, screws; ear-type rear sight; side sling bracket; squared guard; stippled grip; dark wood stock + gear badge.
# Moving: Forend (pump), Trigger, Safety, Ejector (bolt), Shell (hidden).
_b1 = open(os.path.join(_d, 'b11_parts.py'), encoding='utf8').read()
exec(_b1.split('\nGS = [')[0])
exec(open(os.path.join(_d, 'sec_kit.py'), encoding='utf8').read())
BV_ = 158; MV = 272
def osec(vt, vb, w, n=12, e=2.5):                                       # superellipse half section, top -> bottom
    c, h = (vt + vb) / 2, (vb - vt) / 2; o = []
    for k in range(n + 1):
        a = math.pi * k / n; s_, c_ = math.sin(a), math.cos(a); o.append((max(.4, w * abs(s_) ** (2 / e)), c - h * math.copysign(abs(c_) ** (2 / e), c_)))
    return o
def radial(o, u, r, a, s, y0=10, y1=40, v=None, n=14):                   # round hole through a bore tube at angle a above the horizon
    c = cyl('rh', P(u, BV_ if v is None else v), r, *yb(s, y0, y1), 'Y', n); cut(o, rotX(c, s * a, Z(BV_ if v is None else v)))
def rbolt(u, r0, a, s, r, m, v=None):                                    # screw head sitting on a tube
    zc = Z(BV_ if v is None else v); return [rotX(q, s * a, zc) for q in (yc(u, BV_ if v is None else v, r, s, r0 - 1, r0 + .8, m, 16), yc(u, BV_ if v is None else v, r * .45, s, r0 - 1, r0 + 1.0, M['blk'], 6))]

def build_barrel():
    S, S2, D, B, N2, N3, E = M['bst'], M['shd'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    p.append(xtube('br', [(35, 9.4), (35, 15.2), (39, 17.0), (78, 17.0), (84, 15.2), (90, 14.0), (1160, 14.0), (1160, 0), (150, 0), (150, 9.4), (35, 9.4)], 0, BV_, S, 48))
    p += [xtube('mr', [(44, 16.8), (44, 17.7), (52, 17.7), (52, 16.8)], 0, BV_, N3, 48), xtube('mr', [(70, 16.8), (70, 17.7), (76, 17.7), (76, 16.8)], 0, BV_, N3, 48), xtube('bi', [(148, 0), (148, 9.5), (152, 9.5), (152, 0)], 0, BV_, B, 24)]
    # front sight: collar, open truss, winged post
    p.append(xtube('fc', [(96, 13.8), (96, 16.0), (100, 16.8), (206, 16.8), (210, 16.0), (210, 13.8)], 0, BV_, D, 48))
    t = bp([(92, 132), (118, 88), (218, 88), (250, 128), (250, 136), (92, 136)], 8.0, 1.4, D, 0); pcut(t, [(120, 124), (134, 97), (204, 97), (224, 124)]); p.append(t)
    p += [bp([(124, 78), (214, 78), (220, 90), (118, 90)], 12.0, 1.2, N2, 0), xtube('sp', [(166, 0), (166, 3.2), (182, 3.2), (182, 0)], 0, 104, N3, 16), bp([(168, 96), (180, 96), (180, 126), (168, 126)], 2.6, .5, N3, 0), bp([(158, 48), (166, 44), (170, 80), (158, 80)], 1.3, .4, N3, 0)]
    for s in (1, -1):
        w = bp(cr2([(112, 82), (112, 60), (130, 44), (160, 40), (190, 46), (212, 66), (216, 82)], 4), 1.8, .7, D, s * 10.6); p.append(w)
        p += [gl(cr2([(114, 78), (114, 61), (131, 46), (160, 42), (189, 48), (210, 67)], 4), s, 12.4, .35, E)] + hexs(132, 74, s, 12.2, 1.8) + hexs(198, 74, s, 12.2, 1.8) + hexs(232, 126, s, 8.0, 1.6) + hexs(106, 126, s, 8.0, 1.6)
    # band tying barrel and magazine tube
    for u0, u1 in ((248, 344),):
        p += [xtube('bb', [(u0, 13.8), (u0, 16.2), (u0 + 5, 17.2), (u1 - 5, 17.2), (u1, 16.2), (u1, 13.8)], 0, BV_, D, 44), xtube('bm', [(u0 + 6, 13.6), (u0 + 6, 16.6), (u0 + 10, 17.4), (u1 + 6, 17.4), (u1 + 10, 16.6), (u1 + 10, 13.6)], 0, MV, D, 44), bp([(u0 + 6, 182), (u1 - 4, 182), (u1 + 2, 250), (u0 + 10, 250)], 7.5, 1.8, D, 0)]
        for s in (1, -1): p += hexs(280, 216, s, 7.5, 2.6) + hexs(318, 216, s, 7.5, 2.6) + [gl([(262, 194), (334, 194)], s, 7.6, .35, E)]
    # magazine tube + knurled domed cap
    p.append(xtube('mt', [(226, 0), (226, 13.4), (1240, 13.4), (1240, 0)], 0, MV, S, 40))
    p.append(xtube('mc', [(172, 0), (173, 5), (178, 10), (188, 14.4), (202, 17), (226, 17.6), (228, 16.4), (232, 16.4), (234, 17.6), (268, 17.6), (270, 15), (270, 0)], 0, MV, D, 44))
    for k in range(26): o = gbox('kn', X(266), X(236), -1.1, 1.1, 17.0, 18.5); o.data.transform(Matrix.Translation((0, 0, Z(MV))) @ Matrix.Rotation(k * 2 * math.pi / 26, 4, 'X')); p.append(mat(bevel(o, .3, 1), N2))
    # perforated heat shield: rolled shell, window, skirts with notches, rolled front lip
    h = xtube('hs', [(392, 19.2), (392, 21.0), (1128, 21.0), (1128, 19.2), (392, 19.2)], 0, BV_, S2, 56)
    cut(h, gbox('hb', X(1140), X(380), -30, 30, Z(260), Z(196)))
    cut(h, gbox('hw', X(984), X(862), -13, 40, Z(146), Z(90)))
    for s in (1, -1):
        for a, us in ((.98, [490 + 71 * k for k in range(5)] + [1010, 1058, 1104]), (.42, [538 + 68 * k for k in range(5)] + [1042, 1090]), (-.12, [490 + 71 * k for k in range(5)] + [1010, 1058])):
            for u in us:
                if s > 0 and 850 < u < 995 and a > .3: continue
                radial(h, u, 4.6 if a > .9 else 4.2, a, s)
    p.append(h)
    p += [xtube('hl', [(388, 18.8), (388, 21.8), (396, 21.8), (396, 18.8)], 0, BV_, N3, 56), xtube('hr', [(1118, 18.8), (1118, 21.9), (1132, 21.9), (1132, 18.8)], 0, BV_, D, 56), xtube('hw', [(986, 20.6), (986, 21.8), (994, 21.8), (994, 20.6)], 0, BV_, N3, 56), xtube('hw', [(852, 20.6), (852, 21.8), (860, 21.8), (860, 20.6)], 0, BV_, N3, 56)]
    for u in (396, 640, 1112): p.append(xtube('sp', [(u, 13.6), (u, 19.4), (u + 8, 19.4), (u + 8, 13.6)], 0, BV_, D, 40))       # standoffs: shield really sits on the barrel
    for s in (1, -1):
        k = bp([(456, 188), (1126, 188), (1126, 214), (1106, 214), (1098, 204), (1024, 204), (1016, 214), (836, 214), (828, 204), (706, 204), (698, 214), (476, 216), (462, 206)], 1.1, .4, S2, s * 18.4); p.append(k)
        p += hexs(910, 200, s, 19.5, 2.0) + hexs(948, 200, s, 19.5, 2.0) + hexs(500, 202, s, 19.5, 2.0) + hexs(1070, 196, s, 19.5, 2.0) + [gl([(470, 190), (1120, 190)], s, 19.6, .35, E)]
        for u in (430, 760, 1000): p += rbolt(u, 21.0, .42 if u != 430 else .7, s, 2.2, N3)
    return J('Barrel', [o for o in p if o])

def build_forend():
    O_, OD, D, B, N2, N3, E = M['ol'], M['od'], M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = []
    ST = [(604, 220, 326, 20), (622, 212, 336, 24.5), (1070, 214, 330, 24.5), (1104, 224, 318, 20)]
    b = hull_loft(ST, 24.5, O_, 26, None, 1.0); xcut(b, MV, 14.2, 590, 1120, 0, 32); xcut(b, BV_, 22.6, 590, 1120, 0, 40); p.append(b)
    F = yat(ST, 24.5, 26)
    for k in range(17):                                                # raised hoops round the grip zone
        u = 700 + 21 * k; VS = [250, 262, 274, 286, 298, 308, 316, 324, 331, 336]
        def hp(d): return [(F(u + 5, v) + d - .6, v + (d * 1.6 if v > 330 else 0)) for v in VS]
        p.append(sta([(u, hp(0)), (u + 3, hp(2.4)), (u + 9, hp(2.4)), (u + 12, hp(0))], O_, 0))
    for s in (1, -1):
        p += edges(ST, 24.5, s, 26, E, 626, 1066) + [gls([(640, 246), (1060, 246)], s, ST, 24.5, 26, .5, B), gls([(690, 254), (690, 312)], s, ST, 24.5, 26, .5, B)]
        p += hexs(652, 270, s, F(652, 270), 2.6) + hexs(1084, 268, s, F(1084, 268), 2.2) + hexs(652, 230, s, F(652, 230) - .3, 2.0)
        p.append(bp([(1088, 222), (1236, 222), (1236, 236), (1088, 236)], 1.6, .5, N3, s * 11.5))                            # action bars into the receiver
        p += [bp([(606, 236), (616, 232), (622, 306), (612, 312)], 2.0, .8, N2, s * 21.5)]
    # steel front collar stack
    p += [xtube('fc', [(540, 13.7), (540, 17.0), (544, 19), (560, 19), (562, 17.4), (570, 17.4), (572, 21), (584, 22.4), (600, 22.4), (604, 20), (612, 20), (612, 13.7)], 0, MV, D, 44)]
    p += [xtube('fr', [(u, 13.7), (u, r), (u + 5, r), (u + 5, 13.7)], 0, MV, N3, 44) for u, r in ((532, 16), (564, 18.4), (588, 23.2))]
    # recoil spring visible behind the pump
    for k in range(9): p.append(xtube('sg', [(1112 + 9 * k, 13.2), (1114 + 9 * k, 15.4), (1118 + 9 * k, 15.4), (1120 + 9 * k, 13.2)], 0, MV, N3, 28))
    return J('Forend', [o for o in p if o])

def build_receiver():
    O_, OD, D, B, N, N2, N3, E, W, S = M['ol'], M['od'], M['dk'], M['blk'], M['gy'], M['gy2'], M['gy3'], M['edg'], M['wh'], M['bst']; p = []
    t = xtube('rt', [(1126, 0), (1126, 18.6), (1132, 20.6), (1396, 20.6), (1398, 21.4), (1408, 21.4), (1410, 20.6), (1548, 20.6), (1560, 18.0), (1566, 0)], 0, BV_, O_, 48)
    port = rr(1212, 130, 1386, 180, 8, 3); sidecut(t, port, 7.0, 1); p.append(t)
    RB = [(1196, 176, 292, 13), (1214, 172, 298), (1392, 172, 262), (1560, 172, 246), (1572, 178, 236, 13)]
    b = hull_loft(RB, 17.5, O_, 15); sidecut(b, port, 7.0, 1)
    for s in (1, -1): sidecut(b, rr(1276, 226, 1336, 250, 5, 2), 14.5, s); sidecut(b, rr(1424, 224, 1506, 236, 5, 2), 15.4, s)
    p.append(b); F = yat(RB, 17.5, 15)
    # carrier and lifter seen through the port
    p += [bx(1214, 1384, 5.5, 8.0, 134, 178, B, .4)] + [bx(1216, 1300, 6, 11.5, 142 + 9 * k, 146 + 9 * k, N3, .5) for k in range(4)] + [strk([V3(u, v, 19.0) for u, v in [(1212, 184), (1390, 184)]], .5, E)]
    # front block carrying the magazine tube
    k = bp([(1196, 128), (1218, 128), (1218, 200), (1196, 206)], 19.0, 1.4, D, 0); p.append(k)
    p += [bp([(1164, 252), (1236, 246), (1240, 292), (1180, 298), (1164, 286)], 16.0, 2.2, OD, 0), xtube('rm', [(1160, 13.2), (1160, 17), (1166, 18), (1196, 18), (1198, 13.2)], 0, MV, D, 40)]
    # top rail
    r = bp([(1160, 104), (1166, 98), (1384, 98), (1392, 106), (1392, 122), (1160, 122)], 10.5, 1.2, D, 0)
    for q in range(13): pcut(r, [(1170 + 17 * q, 92), (1179 + 17 * q, 92), (1179 + 17 * q, 105), (1170 + 17 * q, 105)])
    p.append(r)
    for s in (1, -1):
        p += [gl([(1164, 112), (1388, 112)], s, 10.6, .35, E)] + [q_ for u in (1186, 1276, 1366) for q_ in hexs(u, 115, s, 10.5, 1.8)]
        p += edges(RB, 17.5, s, 15, E, 1218, 1558)
        FY = lambda u, v: F(u, v) + .05
        p += [btxt('S/N H-CA 01436', 1296, 204, 10, s, 17.6, W, 0, .95, .01), btxt('CAL. 12GA UTIL', 1292, 218, 10, s, 17.6, W, 0, .95, .01), btxt('ARMORY SERVICE', 1500, 200, 9, s, 17.7, W, 0, .95, .01), btxt('UT-MOB-1', 1510, 213, 8, s, 17.7, W, 0, .95, .01)]
        for u, v, q in ((1230, 246, 3.2), (1410, 226, 2.4), (1484, 216, 2.4), (1536, 224, 2.4), (1258, 276, 2.2), (1380, 246, 2.0), (1550, 190, 2.0)): p += hexs(u, v, s, F(u, v) + .02, q)
        p += [bp(rr(1280, 229, 1312, 247, 4, 2), 1.8, .6, N3, s * 15.5), bp(rr(1288, 233, 1302, 243, 2, 1), 1.0, .4, N2, s * 17.9), plt(rr(1428, 227, 1502, 233, 3, 2), s, 15.5, W, .1), grv([(1404, 176), (1412, 214), (1392, 254)], s, 17.55, .5), grv([(1222, 262), (1340, 262)], s, 17.6, .4)]
        # tube flank stamp + collar screws
        z = [rotX(q_, s * .9, Z(BV_)) for q_ in (btxt('UTIL-CG MODEL 7 / 136A', 1286, 158, 9, s, 20.75, W, 0, .95, .015),)]; p += z
        p += rbolt(1146, 20.6, .3, s, 2.2, N3) + rbolt(1146, 20.6, -.3, s, 2.2, N3) + rbolt(1534, 20.6, .7, s, 2.4, N3)
        # sling / cocking bracket down the rear flank
        br = bp([(1466, 160), (1486, 150), (1590, 152), (1602, 142), (1602, 118), (1614, 112), (1622, 122), (1620, 160), (1606, 176), (1490, 180), (1468, 174)], 1.6, .7, N2, s * 21.8); pcut(br, [(1496, 160), (1592, 162), (1600, 168), (1496, 171)], *yb(s, 18, 26)); p.append(br); p += hexs(1480, 166, s, 23.4, 2.6)
    p += [xtube('rc', [(1540, 20.0), (1540, 22.0), (1562, 22.0), (1568, 19.0), (1568, 10)], 0, BV_, D, 48), xtube('rg', [(1392, 20.2), (1392, 21.9), (1398, 21.9), (1398, 20.2)], 0, BV_, N3, 48)]
    # squared trigger guard
    g = bp([(1388, 240), (1510, 236), (1512, 306), (1498, 316), (1404, 316), (1388, 300)], 7.0, 1.6, OD, 0); pcut(g, [(1404, 248), (1496, 246), (1498, 298), (1490, 306), (1412, 306), (1404, 296)]); p.append(g)
    for s in (1, -1): p += [gl([(1392, 300), (1405, 312), (1496, 312)], s, 7.1, .35, E)] + hexs(1396, 256, s, 7, 1.6)
    return J('Receiver', [o for o in p if o])

def build_sights():
    D, B, N2, N3, E = M['dk'], M['blk'], M['gy2'], M['gy3'], M['edg']; p = [bp([(1396, 104), (1548, 102), (1552, 124), (1392, 124)], 12.0, 1.4, D, 0)]
    for s in (1, -1):
        e = bp(cr2([(1398, 106), (1412, 88), (1440, 76), (1452, 58), (1470, 50), (1486, 58), (1496, 76), (1530, 84), (1544, 106)], 4), 1.9, .7, D, s * 10.4); pcut(e, circ(1470, 66, 5.5, 14), *yb(s, 6, 16)); p.append(e)
        p += hexs(1424, 98, s, 12.3, 2.4) + hexs(1520, 96, s, 12.3, 2.4) + [yc(1494, 88, 6.0, s, 10, 15.0, N3, 18), yc(1494, 88, 3.2, s, 10, 15.6, B, 6), gl(cr2([(1414, 90), (1441, 78), (1453, 60), (1470, 52), (1485, 60)], 4), s, 12.35, .35, E)]
    p += [xtube('ap', [(1466, 2.4), (1466, 5.6), (1474, 5.6), (1474, 2.4), (1466, 2.4)], 0, 76, N3, 24), bp([(1462, 86), (1478, 86), (1480, 108), (1460, 108)], 6.0, .8, N2, 0)]
    return J('Sights', p)

def build_grip():
    R, B, N3, E, O_ = M['rub'], M['blk'], M['gy3'], M['edg'], M['ol']; p = []
    ax = [(246, 1500, 1562, 13.0), (270, 1488, 1566, 14.6), (300, 1486, 1576, 15.4), (330, 1494, 1586, 15.0), (360, 1500, 1598, 15.8), (400, 1512, 1610, 15.6), (440, 1524, 1622, 16.4), (452, 1532, 1616, 15.0)]
    bm = bmesh.new(); Rg = []
    for v, a, b, w in ax: Rg.append([bm.verts.new((X((a + b) / 2 + (b - a) / 2 * math.copysign(abs(math.cos(q)) ** .75, math.cos(q))), w * math.copysign(abs(math.sin(q)) ** .75, math.sin(q)), Z(v + (3 if v > 445 else 0)))) for q in [2 * math.pi * k / 24 for k in range(24)]])
    for A, C in zip(Rg, Rg[1:]):
        for k in range(24): bm.faces.new((A[k], A[(k + 1) % 24], C[(k + 1) % 24], C[k]))
    bm.faces.new(Rg[0]); bm.faces.new(Rg[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); g = mat(mk('gp', bm), R); p.append(g)
    for s in (1, -1):
        sidecut(g, [(1510, 306), (1562, 306), (1596, 424), (1542, 424), (1524, 372)], 13.6, s)
        for j in range(17):
            for i in range(8):
                u, v = 1518 + 6.2 * i + 1.9 * j + (j % 2) * 3, 312 + 6.6 * j
                if inpoly([(1514, 310), (1558, 310), (1591, 421), (1545, 421), (1528, 371)], u, v): p.append(yc(u, v, .95, s, 12.8, 14.7, R, 4))
        p += [gl(cl([(1510, 306), (1562, 306), (1596, 424), (1542, 424), (1524, 372)]), s, 14.6, .4, N3)] + hexs(1538, 286, s, 14.6, 2.4)
    p += [bp([(1520, 440), (1624, 434), (1628, 450), (1528, 456)], 17.0, 1.8, B, 0), bp([(1496, 232), (1572, 228), (1572, 262), (1494, 264)], 14.5, 2.0, O_, 0)]
    return J('Grip', p)

def build_stock():
    W, W2, B, N3, E, D, R = M['wd'], M['wd2'], M['blk'], M['gy3'], M['edg'], M['dk'], M['rub']; p = []
    ST = [(1550, 118, 208, 14), (1590, 112, 216, 15.5), (1640, 122, 226, 15), (1690, 108, 240, 16), (1740, 102, 262, 18), (1800, 100, 284, 19.5), (1852, 100, 298, 20)]
    p.append(sta([(u, osec(a, b, w)) for u, a, b, w in ST], W, 0))
    p.append(sta([(1852, osec(99, 299, 20.6)), (1872, osec(102, 300, 20.0)), (1880, osec(110, 292, 16.0))], R, 0)); p.append(sta([(1847, osec(98.5, 299.5, 20.8)), (1852, osec(98.5, 299.5, 20.8))], N3, 0))
    p += [sta([(1556, osec(110, 214, 16.6)), (1576, osec(108, 218, 17.2))], D, 0)]
    def hw(u, v):
        for (a, *A), (b, *C) in zip(ST, ST[1:]):
            if a <= u <= b: t = (u - a) / (b - a); q = [i + (j - i) * t for i, j in zip(A, C)]; return sk(osec(*q), v)
        return 18
    for s in (1, -1):
        random.seed(31)
        for k in range(26):                                            # carved grain lines following the comb
            v0 = random.uniform(.12, .9); u0 = random.uniform(1600, 1740); u1 = u0 + random.uniform(50, 110); q = []
            for i in range(7):
                u = min(u0 + (u1 - u0) * i / 6, 1844)
                for (a, *A), (b, *C) in zip(ST, ST[1:]):
                    if a <= u <= b: t = (u - a) / (b - a); vt, vb = A[0] + (C[0] - A[0]) * t, A[1] + (C[1] - A[1]) * t
                v = vt + (vb - vt) * v0; q.append(V3(u, v, s * (hw(u, v) + .02)))
            p.append(strk(q, .28, W2))
        # own badge: toothed arch over a tower
        def dc(pts, m=M['wh']):                                          # decal draped on the curved stock: sliced fine, then pushed onto the skin
            o = plt(pts, s, 30, m, .1); bm = bmesh.new(); bm.from_mesh(o.data)
            for k in range(160, 262, 4): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, Z(k)), plane_no=(0, 0, 1))
            ym = (min(abs(q.co.y) for q in bm.verts) + max(abs(q.co.y) for q in bm.verts)) / 2
            for q in bm.verts: q.co.y = s * (hw(PX0 - q.co.x / MMPX, PY0 - q.co.z / MMPX) + (.4 if abs(q.co.y) > ym else -.5))
            bm.to_mesh(o.data); bm.free(); return o
        c_ = (1796, 196)
        for k in range(9): a = math.pi * k / 8; e_ = (math.cos(a), math.sin(a)); p.append(dc([(c_[0] + r_ * e_[0] - d_ * e_[1], c_[1] - r_ * e_[1] - d_ * e_[0]) for r_, d_ in ((26, -4.6), (35, -3.6), (35, 3.6), (26, 4.6))]))
        for k in range(12): a, b = math.pi * k / 12, math.pi * (k + 1) / 12; p.append(dc([(c_[0] + r_ * math.cos(q), c_[1] - r_ * math.sin(q)) for r_, q in ((20, a), (27.5, a), (27.5, b), (20, b))]))
        p += [dc([(1787, 210), (1787, 180), (1792, 180), (1792, 185), (1800, 185), (1800, 180), (1805, 180), (1805, 210)]), dc([(1766, 206), (1772, 206), (1772, 211), (1820, 211), (1820, 206), (1826, 206), (1826, 236), (1796, 254), (1766, 236)]), dc([(1791, 222), (1801, 222), (1801, 236), (1791, 236)], W2)]
        p += hexs(1566, 150, s, 17.0, 2.2) + hexs(1566, 184, s, 17.0, 2.2) + hexs(1862, 130, s, 18.6, 2.2) + hexs(1862, 270, s, 18.6, 2.2)
    p += [bx(1754, 1826, -4, 4, 276, 298, D, 1.0)] + [wire([(1764, 292, 0), (1770, 310, 0), (1812, 318, 0), (1822, 298, 0)], 1, 2.0, N3, 10)]
    return J('Stock', [o for o in p if o])

def build_all():
    materials()
    M['bst'] = wornH('hd3_bst', '#4a4a47', '#393a37', metal=.92, rough=.36, wear='#a4a5a0', edge=1.4, scratch=1.0, dirt=.9, patch=.7, pits=.8, seed=75101); M['shd'] = wornH('hd3_shd', '#5b5952', '#46443e', metal=.9, rough=.4, wear='#aeaca4', edge=1.6, scratch=1.1, dirt=1.0, patch=.8, rust=.2, seed=75102)
    M['ol'] = wornH('hd3_ol', '#45453a', '#38382e', metal=.55, rough=.44, wear='#a3a293', edge=1.4, scratch=.9, dirt=.9, patch=.4, seed=75103); M['od'] = wornH('hd3_od', '#36362c', '#2c2c24', metal=.5, rough=.5, wear='#8a897a', edge=1.0, scratch=.6, dirt=.8, seed=75104)
    M['wd'] = wornH('hd3_wd', '#2b251d', '#1c1813', metal=0, rough=.62, wear='#6a5d49', edge=.8, scratch=1.3, dirt=1.3, patch=1.0, seed=75105); M['wd2'] = wornH('hd3_wd2', '#1c1610', '#15100b', metal=0, rough=.7, wear='#3a2e20', edge=.3, dirt=.5, seed=75106)
    O = {}
    for n, f in (('Barrel', build_barrel), ('Receiver', build_receiver), ('Forend', build_forend), ('Stock', build_stock), ('Grip', build_grip), ('Sights', build_sights)): O[n] = f(); O[n].name = n
    N2, N3, B, D = M['gy2'], M['gy3'], M['blk'], M['dk']
    O['Trigger'] = join('Trigger', [bp(cr2([(1440, 244), (1444, 262), (1438, 282), (1430, 292)], 3) + [(1438, 296), (1450, 282), (1456, 262), (1456, 244)], 3.2, 1.0, N3, 0), xtube('tp', [(1440, 0), (1440, 3), (1456, 3), (1456, 0)], 0, 246, N2, 12)])
    O['Safety'] = join('Safety', [q for s in (1, -1) for q in [yc(1424, 194, 4.6, s, 14, 19.4, N3, 18), yc(1424, 194, 2.0, s, 14, 20.0, M['red'], 12), bp([(1408, 189), (1436, 189), (1440, 196), (1410, 199)], 1.2, .5, N2, s * 18.6)]])
    e = [xtube('bo', [(1296, 0), (1296, 11.0), (1300, 12.4), (1384, 12.4), (1384, 0)], 5, 154, M['bst'], 32), bp([(1306, 132), (1390, 134), (1390, 146), (1330, 150), (1306, 146)], 2.2, .7, N2, 19.0), bp([(1312, 150), (1376, 152), (1372, 172), (1318, 172)], 2.6, .8, N3, 17.0), bp([(1340, 140), (1386, 138), (1380, 128), (1344, 130)], 3.6, .8, N3, 21.0)]
    e += [strk([V3(u, 158, 19.8), V3(u + 4, 168, 19.8)], .5, B) for u in (1326, 1338, 1350)]
    O['Ejector'] = join('Ejector', e)
    O['Shell'] = join('Shell', [xtube('sh', [(1296, 0), (1296, 9.8), (1300, 10.2), (1356, 10.2), (1356, 0)], 0, 165, M['red'], 24), xtube('sb', [(1356, 0), (1356, 10.6), (1376, 10.6), (1378, 11.6), (1382, 11.6), (1382, 0)], 0, 165, M['brs'], 24)])
    # reference is chunkier than the traced side profile: thicken the whole gun evenly round the bore so tubes stay round
    TK = 1.17
    for o in O.values(): o.data.transform(Matrix.Diagonal((1, TK, TK, 1))); o.data.update()
    def PV(u, v): q = Vector(P3(u, v)); return (q.x, q.y, q.z * TK)
    tri_report(O)
    return finish(O, 'HomeDefender', {}, {'Forend': PV(810, MV), 'Trigger': PV(1447, 246), 'Safety': PV(1424, 194), 'Ejector': PV(1340, 154), 'Shell': PV(1340, 165)})
