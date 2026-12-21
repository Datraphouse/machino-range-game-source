# "FIRST REISSUE" battle semi-rifle (bullpup, holo sight, under-tube with bipod). Ref: refs/weapons2/first_reissue.jpg
# Run: blender -b --python build_reissue.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'reissue', 'assets_fr', 'reissue.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 1000, 300, 0.75          # grip top ~ x 0; ref is 1366 px wide, gun ~930 mm long
BZ = P(0, 323)[1]                          # main bore (lower barrel) height
C0 = (0.19, 0, -0.05)
SHOTS = {'hero': ((1.4, 1.6, 0.3), C0), 'side': ((0.19, 2.3, -0.05), C0), 'rear': ((-1.2, 1.6, 0.6), C0),
         'right': ((1.45, -2.05, 0.45), C0), 'detail': ((0.75, 0.8, 0.25), (0.15, 0, 0.0))}
GROUPS = {'upper': ['Receiver', 'Handguard', 'Underbody'], 'lower': ['Lower', 'Grip', 'Stock', 'Magazine', 'Trigger', 'Selector'],
          'attach': ['Barrel', 'Bolt', 'Sight', 'Bipod', 'Case']}
HW = 21.0                                  # receiver half width

def build_receiver():
    U = PP([(292, 176), (540, 168), (628, 154), (1000, 142), (1080, 124), (1246, 126), (1246, 252), (1088, 256), (1088, 320), (735, 320), (720, 262), (300, 262)])
    u = plof('Receiver', [(292, 176), (540, 168), (628, 154), (1000, 142), (1080, 124), (1246, 126)],
             [(292, 264), (718, 262), (736, 318), (1084, 320), (1092, 256), (1246, 252)], [(292, HW - 1), (700, HW), (1246, HW)], 292, 1246, 60, 36, 0.28)
    x0, x1 = P(1020, 0)[0], P(660, 0)[0]
    cut(u, box('c', x0, x1, HW - 2.5, HW + 3, P(0, 211)[1], P(0, 203)[1]),                        # long side groove (bolt track)
        box('c', x0, x1, -HW - 3, -HW + 2.5, P(0, 211)[1], P(0, 203)[1]),
        box('c', P(1240, 0)[0], P(1088, 0)[0], -HW + 4, HW - 4, P(0, 200)[1], P(0, 168)[1]))   # recoil-tube bay
    parts = [mat(bevel(u, 2.0, 3), M['olive'])]
    # front end block (darker cap) and top cover plate
    parts.append(mat(bevel(prism('cap', smooth(PP([(286, 172), (330, 170), (330, 264), (292, 264)]), 1), 'Y', -HW - 1.2, HW + 1.2), 1.6, 3), M['olive2']))
    parts.append(mat(bevel(prism('topc', PP([(546, 150), (632, 150), (632, 168), (546, 172)]), 'Y', -HW + 3, HW - 3), 0.8, 2), M['steel']))
    for sgn in (1, -1):
        y = yy(sgn, HW - 0.3, HW + 1.3)
        # long steel side plate under the groove, layered panels, bracket the charging handle rides in
        parts.append(mat(bevel(prism('sp', PP([(380, 250), (640, 244), (700, 244), (700, 258), (380, 262)]), 'Y', *y), 0.5, 2), M['steel']))
        parts.append(mat(bevel(prism('pn', PP([(340, 182), (540, 176), (540, 232), (340, 236)]), 'Y', *yy(sgn, HW - 0.2, HW + 0.8)), 0.4, 2), M['olive2']))
        parts.append(mat(bevel(prism('pn2', PP([(980, 166), (1078, 150), (1078, 196), (980, 200)]), 'Y', *yy(sgn, HW - 0.2, HW + 1.0)), 0.5, 2), M['steel']))
        parts.append(mat(bevel(prism('brk', smooth(PP([(782, 222), (890, 214), (900, 232), (870, 262), (790, 262)]), 1), 'Y', *yy(sgn, HW, HW + 2.2)), 0.6, 2), M['steel']))
        parts.append(mat(bevel(prism('pn3', PP([(1160, 220), (1240, 220), (1240, 250), (1160, 252)]), 'Y', *yy(sgn, HW - 0.2, HW + 0.8)), 0.4, 2), M['olive2']))
        for c in ((338, 190), (338, 250), (534, 186), (1000, 190), (1236, 140), (1236, 240), (760, 250), (1090, 240)):
            parts.append(screw('pin', P(*c), 2.2, *yy(sgn, HW + 0.6, HW + 2.0), M['dark']))
        for i in range(5):
            parts.append(mat(bevel(box('vent', P(1150 + i * 9, 0)[0] - 3.2, P(1150 + i * 9, 0)[0], *yy(sgn, HW + 0.4, HW + 1.2), P(0, 182)[1], P(0, 156)[1]), 0.3, 1), M['dark']))
    # top rail with real teeth
    rx0, rx1 = P(1000, 0)[0], P(612, 0)[0]; rz = P(0, 152)[1]
    rail = box('rail', rx0, rx1, -11, 11, rz - 2, rz + 7)
    cut(rail, *[box('c', rx0 + 4 + 9 * i, rx0 + 8 + 9 * i, -13, 13, rz + 3.5, rz + 9) for i in range(int((rx1 - rx0 - 8) / 9))])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    # rear recoil tube (exposed steel cylinders in the bay)
    parts.append(mat(lathe('tube', [(P(1240, 0)[0], 0), (P(1240, 0)[0], 13), (P(1090, 0)[0], 13), (P(1090, 0)[0], 0)], 24, (0, P(0, 184)[1])), M['steel']))
    for px in (1110, 1170, 1220):
        parts.append(mat(lathe('band', [(P(px + 6, 0)[0], 0), (P(px + 6, 0)[0], 14.6), (P(px - 6, 0)[0], 14.6), (P(px - 6, 0)[0], 0)], 24, (0, P(0, 184)[1])), M['dark']))
    return join('Receiver', parts)

def build_handguard():
    x0, x1 = P(722, 0)[0], P(300, 0)[0]; zt, zb = P(0, 262)[1], P(0, 356)[1]
    st = [(x0 + (x1 - x0) * i / 24, zt, zb + 4 * (1 - abs(2 * i / 24 - 1)), 19.5) for i in range(25)]
    h = loft('Handguard', st, 32, 0.32)
    cut(h, *[prism('c', stadium(P(360 + 52 * i, 0)[0], P(0, 302)[1], 22, 8.5), 'Y', -30, 30) for i in range(7)],
        *[prism('c', stadium(P(386 + 52 * i, 0)[0], P(0, 334)[1], 16, 6.5), 'Y', -30, 30) for i in range(6)],
        cyl('c', (0, BZ), 15.5, x0 - 2, x1 + 2, 'X', 32))
    parts = [mat(bevel(h, 0.7, 2, 40), M['gun'])]
    parts.append(mat(bevel(box('hring', P(724, 0)[0], P(706, 0)[0], -21, 21, zb - 3, zt + 2), 1.2, 3), M['olive2']))
    for sgn in (1, -1):
        parts.append(screw('hs', P(716, 280), 3.2, *yy(sgn, 20.0, 22.4), M['dark']))
        parts.append(mat(bevel(box('qd', P(690, 0)[0], P(656, 0)[0], *yy(sgn, 18, 21.2), P(0, 296)[1], P(0, 278)[1]), 0.5, 2), M['steel']))
    return join('Handguard', parts)

def build_barrel():
    xm = P(124, 0)[0]
    prof = [(P(740, 0)[0], 0), (P(740, 0)[0], 12.5), (P(300, 0)[0], 12.5), (P(292, 0)[0], 14), (P(232, 0)[0], 14), (P(228, 0)[0], 17.5), (P(204, 0)[0], 17.5),
            (P(200, 0)[0], 15), (P(186, 0)[0], 15), (P(182, 0)[0], 18.5), (P(160, 0)[0], 18.5), (P(156, 0)[0], 13), (P(140, 0)[0], 13), (P(136, 0)[0], 14.5),
            (xm, 14.5), (xm, 7), (xm - 30, 7), (xm - 30, 0)]
    parts = [mat(lathe('Barrel', prof, 36, (0, BZ)), M['steel'])]
    for i in range(6):          # brake ports
        a = i * pi / 3 + pi / 6
        parts.append(mat(cyl('port', (16 * cos(a), BZ + 16 * sin(a)), 2.2, P(198, 0)[0], P(188, 0)[0], 'X', 10), M['dark']))
    # upper stub barrel / gas block (big bore above)
    uz = P(0, 236)[1]
    up = [(P(330, 0)[0], 0), (P(330, 0)[0], 19), (P(296, 0)[0], 19), (P(292, 0)[0], 17), (P(226, 0)[0], 17), (P(222, 0)[0], 19.5), (P(212, 0)[0], 19.5),
          (P(210, 0)[0], 10), (P(250, 0)[0], 10), (P(250, 0)[0], 0)]
    parts.append(mat(lathe('ustub', up, 36, (0, uz)), M['steel']))
    for px in (270, 248):
        parts.append(mat(lathe('ur', [(P(px + 4, 0)[0], 0), (P(px + 4, 0)[0], 18.2), (P(px - 4, 0)[0], 18.2), (P(px - 4, 0)[0], 0)], 36, (0, uz)), M['dark']))
    return join('Barrel', parts)

def build_underbody():
    zt = P(0, 342)[1]
    def zb(px): return P(0, 462 - 10 * max(0, (px - 640) / 120))[1]
    xs = [P(358 + (760 - 358) * i / 20, 0)[0] for i in range(21)]
    st = [(x, zt, zb(PX0 - x / MMPX), 22) for x in reversed(xs)]
    u = loft('Underbody', st, 32, 0.4)
    cut(u, box('c', P(650, 0)[0], P(470, 0)[0], -12, 12, zt - 26, zt + 4),                          # top channel the piston rod rides in
        prism('c', stadium(P(660, 0)[0], P(0, 438)[1], 30, 7), 'Y', -30, 30))                      # side window
    parts = [mat(bevel(u, 1.6, 3, 40), M['olive'])]
    # knurled front cap (bipod hub)
    cz = P(0, 405)[1]
    parts.append(mat(lathe('capb', [(P(372, 0)[0], 0), (P(372, 0)[0], 40), (P(340, 0)[0], 40), (P(336, 0)[0], 36), (P(336, 0)[0], 0)], 40, (0, cz)), M['gun']))
    for i in range(24):
        a = 2 * pi * i / 24
        parts.append(mat(box('kn', P(368, 0)[0], P(344, 0)[0], -1.2, 1.2, cz - 1, cz + 1), M['dark']) if False else
                     mat(cyl('kn', (41 * cos(a), cz + 41 * sin(a)), 1.4, P(368, 0)[0], P(344, 0)[0], 'X', 6), M['dark']))
    parts.append(mat(lathe('nub', [(P(330, 0)[0], 0), (P(330, 0)[0], 12), (P(312, 0)[0], 12), (P(310, 0)[0], 9), (P(310, 0)[0], 0)], 24, (0, P(0, 418)[1])), M['dark']))
    # exposed piston rod + collar on top
    rz = P(0, 362)[1]
    parts.append(mat(lathe('rod', [(P(655, 0)[0], 0), (P(655, 0)[0], 13), (P(470, 0)[0], 13), (P(470, 0)[0], 0)], 28, (0, rz)), M['steel']))
    parts.append(mat(bevel(box('col', P(670, 0)[0], P(650, 0)[0], -20, 20, rz - 18, rz + 18), 1.6, 3), M['olive2']))
    parts.append(mat(lathe('ring', [(P(762, 0)[0], 0), (P(762, 0)[0], 26), (P(744, 0)[0], 26), (P(744, 0)[0], 0)], 32, (0, P(0, 392)[1])), M['steel']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('pnl', PP([(420, 420), (600, 420), (620, 438), (600, 452), (420, 452)]), 'Y', *yy(sgn, 21, 23.2)), 0.5, 2), M['olive2']))
        parts.append(screw('us', P(400, 412), 2.4, *yy(sgn, 21.5, 23.6), M['dark']))
        parts.append(screw('us', P(740, 360), 2.4, *yy(sgn, 21.5, 23.6), M['dark']))
        parts.append(mat(bevel(box('sl', P(690, 0)[0], P(650, 0)[0], *yy(sgn, 21.5, 23.6), P(0, 445)[1], P(0, 432)[1]), 0.4, 1), M['dark']))
    return join('Underbody', parts)

def build_lower():
    L = PP([(735, 318), (1086, 318), (1086, 366), (1002, 366), (992, 420), (962, 506), (934, 512), (830, 468), (768, 450), (744, 424), (738, 360)])
    l = prism('Lower', smooth(L, 2), 'Y', -13, 13)
    cut(l, prism('c', smooth(PP([(792, 382), (982, 378), (972, 420), (946, 478), (842, 444), (794, 426)]), 2), 'Y', -20, 20))
    parts = [mat(bevel(l, 1.8, 3), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('lp', PP([(760, 330), (1080, 326), (1080, 350), (760, 354)]), 'Y', *yy(sgn, 15.6, 17.2)), 0.5, 2), M['olive2']))
        parts.append(screw('ls', P(790, 340), 2.2, *yy(sgn, 16.4, 17.8), M['dark']))
        parts.append(screw('ls', P(1062, 340), 2.2, *yy(sgn, 16.4, 17.8), M['dark']))
        parts.append(screw('ls', P(1030, 492), 2.2, *yy(sgn, 15.6, 17.0), M['dark']))
    parts.append(mat(bevel(box('mw', P(1088, 0)[0], P(1076, 0)[0], -17, 17, P(0, 372)[1], P(0, 340)[1]), 0.8, 2), M['steel']))  # mag well lip
    return join('Lower', parts)

def build_grip():
    G0 = P3(1030, 356); G1 = P3(1044, 508)
    d = (G1 - G0).normalized(); f = Vector((-d.z, 0, d.x))     # f points forward
    if f.x < 0: f = -f
    st = []
    for i in range(17):
        k = i / 16; t = (G1 - G0).length * k
        fr = 24 + 6 * sin(pi * k) - 4 * k; bk = -30 - 3 * k
        st.append((t, fr, bk, 16.5 + 2.2 * sin(pi * k)))
    g = loft('Grip', st, 28, 0.62)
    for v in g.data.vertices:
        t, s = v.co.x, v.co.z
        p = G0 + d * t + f * s; v.co.x, v.co.z = p.x, p.z
    parts = [mat(g, M['olive'])]
    for i in range(5):            # finger grooves / texture panels
        k = 0.2 + 0.14 * i; p = G0 + d * ((G1 - G0).length * k)
        for sgn in (1, -1):
            parts.append(mat(bevel(box('gt', p.x - 14, p.x + 14, *yy(sgn, 15.4, 17.6), p.z - 4, p.z + 4), 0.8, 2), M['rubber']))
    parts.append(mat(bevel(prism('gcap', PP([(986, 500), (1050, 500), (1052, 516), (988, 516)]), 'Y', -16.5, 16.5), 1.4, 3), M['olive2']))
    return join('Grip', parts)

def build_stock():
    S = PP([(1084, 254), (1250, 250), (1288, 232), (1290, 340), (1250, 352), (1222, 360), (1086, 366)])
    s = plof('Stock', [(1084, 254), (1250, 250), (1290, 232)], [(1084, 366), (1222, 360), (1250, 352), (1290, 340)], [(1084, 18), (1290, 21)], 1084, 1290, 24, 36, 0.3)
    cut(s, prism('c', stadium(P(1170, 0)[0], P(0, 300)[1], 40, 18), 'Y', 15, 30))
    parts = [mat(bevel(s, 2.4, 3), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('cp', PP([(1110, 272), (1236, 268), (1236, 300), (1110, 302)]), 'Y', *yy(sgn, 18.6, 20.2)), 0.6, 2), M['olive2']))
        for c in ((1214, 330), (1250, 290)):
            parts.append(mat(cyl('ring', P(*c), 6.5, *yy(sgn, 18.6, 20.4), 'Y', 20), M['steel']))
            parts.append(mat(cyl('ringi', P(*c), 3.5, *yy(sgn, 19.8, 21.0), 'Y', 16), M['dark']))
        parts.append(mat(bevel(box('qd', P(1205, 0)[0], P(1180, 0)[0], *yy(sgn, 18.6, 21), P(0, 244)[1], P(0, 232)[1]), 0.5, 2), M['steel']))
    # butt plate assembly: steel plate + thick rubber pad with ribs
    parts.append(mat(bevel(prism('bplate', smooth(PP([(1282, 132), (1298, 124), (1300, 338), (1284, 346)]), 1), 'Y', -24, 24), 1.4, 3), M['gun']))
    pad = prism('pad', smooth(PP([(1298, 118), (1352, 122), (1360, 140), (1358, 318), (1346, 336), (1298, 342)]), 2), 'Y', -26, 26)
    cut(pad, *[box('c', P(1362, 0)[0], P(1340, 0)[0], -30, 30, P(0, 150 + 18 * i)[1] - 2.0, P(0, 150 + 18 * i)[1]) for i in range(10)])
    parts.append(mat(bevel(pad, 3.0, 3), M['rubber']))
    for sgn in (1, -1):
        parts.append(screw('ps', P(1291, 150), 2.6, *yy(sgn, 24, 25.6), M['steel']))
        parts.append(screw('ps', P(1291, 318), 2.6, *yy(sgn, 24, 25.6), M['steel']))
    return join('Stock', parts)

def build_magazine():
    m = prism('Magazine', smooth(PP([(1088, 360), (1214, 360), (1206, 506), (1110, 506), (1092, 470)]), 1), 'Y', -14, 14)
    parts = [mat(bevel(m, 1.8, 3), M['olive2'])]
    for sgn in (1, -1):
        for i in range(3):
            parts.append(mat(bevel(prism('rib', PP([(1112 + 30 * i, 380), (1130 + 30 * i, 380), (1128 + 30 * i, 490), (1110 + 30 * i, 490)]), 'Y', *yy(sgn, 13.5, 15.4)), 0.6, 2), M['olive2']))
        parts.append(mat(bevel(box('win', P(1196, 0)[0], P(1190, 0)[0], *yy(sgn, 13.6, 14.6), P(0, 470)[1], P(0, 390)[1]), 0.3, 1), M['dark']))
    parts.append(mat(bevel(prism('base', PP([(1080, 500), (1222, 500), (1228, 514), (1222, 524), (1084, 524), (1078, 514)]), 'Y', -17, 17), 1.6, 3), M['steel']))
    return join('Magazine', parts)

def build_bolt():
    """charging handle that rides the side groove (animated back on each shot / rack)"""
    gz = P(0, 207)[1]
    parts = [mat(bevel(box('Bolt', P(905, 0)[0], P(845, 0)[0], HW - 1, HW + 4, gz - 3, gz + 3), 0.6, 2), M['steel'])]
    parts.append(mat(bevel(prism('knob', smooth([(P(890, 0)[0], gz - 4), (P(860, 0)[0], gz - 4), (P(856, 0)[0], gz + 5), (P(894, 0)[0], gz + 5)], 1), 'Y', HW + 3.5, HW + 12), 1.0, 3), M['dark']))
    parts.append(ribbed('kr', P(888, 0)[0], P(860, 0)[0], gz - 3.5, gz + 4.5, HW + 11.5, HW + 13, 6, M['dark']))
    return join('Bolt', parts)

def build_bipod():
    hub = P3(352, 438)
    parts = [mat(bevel(box('Bipod', hub.x - 10, hub.x + 10, -24, 24, hub.z - 12, hub.z + 8), 1.4, 3), M['gun'])]
    for sgn, (fx, fz) in ((1, (60, 628)), (-1, (28, 690))):
        foot = P3(fx, fz); y = 15 * sgn
        d = (foot - hub); n = d.length; dn = d.normalized()
        # leg: square upper tube + slimmer extension, with lock collar, rotated into place
        legs = [box('lu', 0, n * 0.55, -8, 8, -10, 10), box('ll', n * 0.5, n, -6, 6, -7, 7), box('lc', n * 0.5, n * 0.58, -9.5, 9.5, -11.5, 11.5)]
        cols = [M['olive2'], M['gun'], M['dark']]
        for lg, c in zip(legs, cols):
            bevel(lg, 1.0, 2)
            a = atan2(dn.z, dn.x)
            for v in lg.data.vertices:
                x, z = v.co.x, v.co.z
                v.co.x = hub.x + x * cos(a) - z * sin(a); v.co.z = hub.z + x * sin(a) + z * cos(a); v.co.y += y
            parts.append(mat(lg, c))
        ft = bevel(box('ft', foot.x - 16, foot.x + 16, y - 10, y + 10, foot.z - 6, foot.z + 4), 1.2, 2)
        parts.append(mat(ft, M['rubber']))
        parts.append(mat(cyl('pivot', (y, hub.z - 2), 5, hub.x - 6, hub.x + 6, 'X', 16), M['steel']) if False else mat(cyl('pivot', (hub.x, hub.z - 2), 5, y - 8, y + 8, 'Y', 16), M['steel']))
    return join('Bipod', parts)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reissue_detail.py'), encoding='utf8').read(), globals())

def build_all():
    base_materials()
    O = {}
    O['Receiver'] = build_receiver(); log('receiver')
    O['Handguard'] = build_handguard(); O['Barrel'] = build_barrel(); log('front')
    O['Underbody'] = build_underbody(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); log('lower')
    O['Stock'] = build_stock(); O['Magazine'] = build_magazine(); O['Bolt'] = build_bolt(); O['Bipod'] = build_bipod(); log('rest')
    T = PP([(912, 368), (918, 384), (916, 398), (922, 404), (930, 396), (928, 382), (924, 368)])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(T, 2), 'Y', -3.4, 3.4), 0.9, 3), M['dark'])
    sz = P(0, 291)[1]
    O['Selector'] = join('Selector', [mat(bevel(cyl('sd', (P(1000, 0)[0], sz), 7, HW + 0.4, HW + 2.6, 'Y', 24), 0.4, 2), M['steel']),
                                      mat(bevel(prism('sl', [(P(1000, 0)[0], sz + 3.4), (P(1000, 0)[0], sz - 3.4), (P(930, 0)[0], sz - 1.6), (P(930, 0)[0], sz + 1.6)], 'Y', HW + 1.8, HW + 3.6), 0.5, 2), M['steel'])])
    sp, lens, dot = holo(P(905, 0)[0], P(0, 146)[1], 1.85)
    O['Sight'] = join('Sight', sp); O['OpticLens'] = lens; O['OpticDot'] = dot; log('sight')
    O['Case'] = mat(lathe('Case', [(0, 0), (0, 6.2), (1.6, 6.2), (2.2, 5.4), (3.2, 6.2), (44, 6.0), (50, 4.8), (58, 4.8), (58, 4.2), (4, 4.2), (4, 0)], 20), M['brass'])
    O['Case'].location = Vector((60, -90, -190))
    # LED status strip on the receiver (ammo/ready) and decals
    O['OpticLed1'] = mat(bevel(box('led', P(1004, 0)[0], P(996, 0)[0], HW + 0.8, HW + 1.4, P(0, 162)[1], P(0, 154)[1]), 0.2, 1), M['led'])
    yS = HW + 1.45
    lg = strip_mesh([gear((0, 0), 14, 11.5, 9.5, 12), quad(-5, -2.6, -8, 0), quad(-1.2, 1.2, -8, 6), quad(2.6, 5, -8, 2), quad(-7, 7, -9.4, -8.2)])
    d = [place(lg, lambda u, v: (P(946, 0)[0] - u, HW + 0.9, P(0, 182)[1] + v)),
         place(text_mesh('MASS-PROD-UTIL', 46), lambda u, v: (P(404, 0)[0] - u, HW + 1.0, P(0, 228)[1] + v)),
         place(text_mesh('OTIL', 16), lambda u, v: (P(942, 0)[0] - u, HW + 0.9, P(0, 205)[1] + v)),
         place(text_mesh('SN: DD-GA-SAW-441.8', 62), lambda u, v: (P(1166, 0)[0] - u, HW + 1.0, P(0, 244)[1] + v))]
    O['Decal_Receiver'] = join('Decal_Receiver', d)
    O['Decal_Warn'] = join('Decal_Warn', [mat(bevel(box('y', P(1006, 0)[0], P(968, 0)[0], HW + 0.6, HW + 1.0, P(0, 297)[1], P(0, 284)[1]), 0.2, 1), M['yellow']),
                                          place(text_mesh('SAFE / SEMI', 24), lambda u, v: (P(1004, 0)[0] - u, HW + 1.05, P(0, 294)[1] + v))])
    O['Decal_Under'] = place(text_mesh('SGR-ROD-UTIL / P-5', 50), lambda u, v: (P(628, 0)[0] - u, 23.5, P(0, 398)[1] + v))
    hub = P(352, 438)
    return finish(O, 'FirstReissue', dict(OpticLens='Sight', OpticDot='Sight', OpticLed1='Receiver', Decal_Receiver='Receiver', Decal_Warn='Lower', Decal_Under='Underbody'),
                  {'Trigger': P3(920, 368), 'Selector': P3(1000, 291), 'Magazine': P3(1150, 362), 'Bolt': P3(875, 207), 'Bipod': P3(352, 438)})

from math import atan2
def POST(O):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conform.py'), encoding='utf8').read(), globals())
    (lambda *a, **k: None)(O, GID, [('upper', (-265, 680, -20, 150), ['Stock', 'Receiver', 'Handguard', 'Barrel', 'Decal_Receiver', 'Bolt']),
                     ('under', (250, 600, -120, -22), ['Underbody', 'Decal_Under']),
                     ('grip', (-60, 255, -160, -22), ['Lower', 'Grip', 'Decal_Warn']),
                     ('rear', (-205, -60, -52, 5), ['Lower', 'Stock']),
                     ('mag', (-172, -62, -162, -40), ['Magazine'])], log=log)
run(build_all, 'reissue')
