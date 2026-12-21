# 6IX PELLETZ tactical pump shotgun (Uncommon Grade). Ref: Uncommon Grade/6ix Pelletz.jpg (single front-left 3/4 view; traced as a
# side view - yaw ~20 deg, so lengths carry ~6 % foreshortening). Traced on refs/uncommon/six_grid.png (crop 20,95-1590,535, x1).
# Muzzle face px 15, bore y 212. Scale: 1542 px muzzle -> butt = 956 mm (pump-gun band) -> 0.62 mm/px.
# Identity: light sage-olive paint, chevron-ported muzzle brake, slotted heat-shield handguard with a raised top rib, dark steel
# under-strip, big under-barrel light module (one large + two small lenses), dark rubberised pump forend with ribs on the magazine
# tube, round receiver collar with a star stamp, H&S plate, pump linkage plate, holographic sight, skeleton stock with rubber butt.
# Run: blender -b --python build_six.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'six', 'assets_uc_six', 'six.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 212, 0.62
C0 = (-0.47, 0, -0.02)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.5, 1.95, 0.45), C0), 'side': (rel(0.0, 3.0, 0.0), C0), 'rear': (rel(-1.5, 1.8, 0.55), C0),
         'right': (rel(1.5, -2.3, 0.42), C0), 'detail': (rel(0.45, 0.6, 0.12), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Shroud', 'Receiver', 'Optic', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock', 'Light', 'MagTube'], 'attach': ['Pump', 'Trigger']}
HW = 30.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
MZ = Z(317)                                                           # magazine tube axis
OZ = Z(46)                                                            # holo window centre

def materials():
    base_materials()
    M['od'] = worn('six_od', '#666a4c', '#585b41', metal=0.3, rough=0.5, wear='#c4c4b4', edge=2.0, patch=0.7, scratch=1.0, dirt=0.9, rust=0.15, seed=1301)
    M['odd'] = worn('six_odd', '#52553e', '#464934', metal=0.3, rough=0.55, wear='#b0b0a0', edge=1.8, patch=0.6, scratch=0.9, dirt=0.9, seed=1303)
    M['rub'] = worn('six_rub', '#3e4032', '#33352a', metal=0.0, rough=0.75, wear='#6a6c5a', wear_metal=0.0, wear_rough=0.7, edge=1.2, patch=0.8, scratch=0.6, dirt=1.0, seed=1305)
    M['gs'] = worn('six_gs', '#5a5a58', '#484846', metal=1.0, rough=0.38, wear='#b8b8b4', wear_rough=0.2, edge=1.8, patch=0.6, scratch=1.0, dirt=0.8, rust=0.2, pits=0.4, seed=1307)

def chev(cx, cy):
    return PP([(cx + 30, cy - 30), (cx + 44, cy - 22), (cx + 10, cy), (cx + 44, cy + 22), (cx + 30, cy + 30), (cx - 12, cy)])

# ------------------------------------------------------------------ barrel + chevron brake
def build_barrel():
    parts = [mat(lathe('Barrel', [(X(945), 0), (X(945), 18.0), (X(206), 18.0), (X(200), 0)], 36, (0, 0)), M['od'])]
    b = lathe('brake', [(X(200), 0), (X(200), 21), (X(190), 23.5), (X(30), 23.5), (X(15), 20), (X(15), 0)], 40, (0, 0))
    cut(b, cyl('c', (0, 0), 11.5, X(220), X(5), 'X', 28), *[_flat_prism('c', chev(cx, 212), 'Y', -40, 40) for cx in (40, 95, 150)])
    parts.append(mat(bevel(b, 0.8, 2), M['steel']))
    parts.append(mat(lathe('nut', [(X(212), 0), (X(212), 25.5), (X(196), 25.5), (X(196), 0)], 12, (0, 0)), M['dark']))
    return join('Barrel', parts)

# ------------------------------------------------------------------ slotted heat shield
def build_shroud():
    s = prism('Shroud', cp([(282, 146), (298, 131), (944, 126), (948, 142), (948, 234), (290, 236)], 4), 'Y', -HW, HW)
    cs = [cyl('c', (0, 0), 21.5, X(960), X(270), 'X', 32)]
    for i in range(13):                                               # slanted slots, through
        cx = 536 + 31.5 * i
        for sgn in (1, -1):
            cs.append(_flat_prism('c', PP([(cx + 9, 163), (cx + 26, 163), (cx + 3, 207), (cx - 14, 207)]), 'Y', *yy(sgn, HW - 5, HW + 5)))
    for sgn in (1, -1):
        cs.append(prism('c', cp([(410, 178), (462, 178), (462, 205), (410, 205)], 2), 'Y', *yy(sgn, HW - 4, HW + 4)))
    cut(s, *cs)
    for sgn in (1, -1):
        kgroove(s, [(300, 150), (940, 146)], sgn, HW, 1.2, 0.8)
    parts = [mat(bevel(s, 1.2, 2), M['od'])]
    rib = prism('rib', cp([(398, 131), (515, 120), (944, 118), (944, 131)], 2), 'Y', -16, 16)
    parts.append(mat(bevel(rib, 0.8, 2), M['od']))
    for k in range(6):                                                # rail teeth ahead of the receiver
        parts.append(mat(bevel(box('rt', X(880 + 11 * k + 6), X(880 + 11 * k), -15, 15, Z(118), Z(112)), 0.3, 1), M['gs']))
    parts.append(mat(bevel(box('strip', X(1000), X(286), -24, 24, Z(258), Z(234)), 0.8, 2), M['gs']))   # dark steel under-strip
    for sgn in (1, -1):
        parts.append(kpin((383, 197), sgn, HW, 3.0, M['gs']))
        parts.append(kpin((928, 220), sgn, HW, 2.4, M['gs']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ magazine tube + under-barrel light
def build_magtube():
    parts = [mat(lathe('MagTube', [(X(1005), 0), (X(1005), 12.4), (X(530), 12.4), (X(530), 0)], 32, (0, MZ)), M['gs'])]
    parts.append(mat(bevel(lathe('cap', [(X(532), 0), (X(532), 14.0), (X(510), 14.0), (X(508), 11.0), (X(508), 0)], 32, (0, MZ)), 0.5, 1), M['gs']))
    return join('MagTube', parts)

def build_light():
    parts = [mat(bevel(prism('brk', cp([(302, 234), (430, 234), (430, 258), (404, 280), (330, 280), (302, 258)], 3), 'Y', -12, 12), 0.6, 2), M['odd'])]
    LZ = Z(336)
    body = lathe('Light', [(X(500), 0), (X(500), 34), (X(492), 37), (X(338), 37), (X(326), 33), (X(322), 30), (X(322), 0)], 40, (0, LZ))
    lz, ls = Z(316), Z(360)
    cut(body, cyl('c', (0, lz), 12.5, X(340), X(300), 'X', 32), cyl('c', (10.5, ls), 7.0, X(334), X(300), 'X', 24), cyl('c', (-10.5, ls), 7.0, X(334), X(300), 'X', 24))
    parts.append(mat(bevel(body, 0.8, 2), M['od']))
    parts.append(mat(lathe('lband', [(X(412), 0), (X(412), 38.2), (X(398), 38.2), (X(398), 0)], 40, (0, LZ)), M['gs']))
    for c, r in (((0, lz), 12.5), ((10.5, ls), 7.0), ((-10.5, ls), 7.0)):
        parts.append(mat(cyl('lens', c, r - 1.2, X(336), X(334), 'X', 32), M['glass']))
        parts.append(mat(lathe('bez', [(X(322), r - 1.0), (X(322), r + 2.0), (X(336), r + 2.0), (X(336), r - 1.0)], 32, c), M['gs']))
    parts.append(mat(bevel(cyl('endcap', (0, LZ), 31, X(508), X(496), 'X', 32), 1.0, 2), M['gs']))
    for sgn in (1, -1):
        parts.append(kplate([(424, 310), (488, 310), (488, 362), (424, 362)], sgn, 35.0, 3.0, M['odd'], ch=6))
        parts.append(mat(bevel(cyl('kn', P(456, 336), 8, *yy(sgn, 37, 41), 'Y', 20), 0.6, 2), M['gs']))
    return join('Light', parts)

# ------------------------------------------------------------------ pump forend (rubberised, ribbed)
def build_pump():
    p = prism('Pump', smooth(PP([(548, 258), (975, 248), (980, 338), (966, 354), (800, 364), (640, 392), (584, 390), (552, 366), (545, 300)]), 1), 'Y', -33, 33)
    cut(p, cyl('c', (0, MZ), 13.0, X(1000), X(520), 'X', 32))
    for sgn in (1, -1):
        for k in range(10):
            kgroove(p, [(690 + 17 * k, 282), (690 + 17 * k, 346 - 2 * k)], sgn, 33, 3.0, 1.4)
        kgroove(p, [(560, 268), (970, 258)], sgn, 33, 1.0, 0.7)
    parts = [mat(bevel(p, 2.4, 3), M['rub'])]
    return join('Pump', parts)

# ------------------------------------------------------------------ receiver, lower, grip
def build_receiver():
    r = prism('Receiver', cp([(946, 126), (1180, 120), (1310, 120), (1312, 238), (1110, 248), (946, 246)], 5), 'Y', -28, 28)
    for sgn in (1, -1):
        kgroove(r, [(1110, 222), (1305, 222)], sgn, 28, 1.2, 0.8)
    cut(r, prism('c', cp([(1130, 145), (1230, 145), (1230, 180), (1130, 180)], 3), 'Y', *yy(-1, 22, 40)))   # ejection port (right)
    parts = [mat(bevel(r, 1.4, 2), M['od'])]
    parts.append(mat(bevel(lathe('collar', [(X(1062), 0), (X(1062), 33), (X(1056), 35), (X(950), 35), (X(944), 33), (X(944), 0)], 48, (0, Z(170))), 0.6, 1), M['od']))
    for sgn in (1, -1):
        parts.append(kplate([(1118, 140), (1240, 140), (1240, 186), (1118, 186)], sgn, 27.8, 1.2, M['odd'], ch=3, rim=1.4, depth=0.6))
        for k in range(3):
            parts.append(mat(box('sl', X(1140 + 30 * k + 20), X(1140 + 30 * k), *yy(sgn, 29.0, 29.4), Z(170), Z(156)), M['dark']))
        parts.append(kplate([(1236, 140), (1300, 140), (1300, 200), (1236, 200)], sgn, 27.8, 0.8, M['od'], ch=3))
        lk = prism('link', cp([(1062, 214), (1102, 214), (1110, 280), (1090, 290), (1066, 268)], 3), 'Y', *yy(sgn, 28, 33))   # pump linkage plate
        parts.append(mat(bevel(lk, 0.5, 2), M['gs']))
        parts.append(kpin((1082, 236), sgn, 33, 4.0, M['dark']))
        parts.append(kpin((1068, 172), sgn, 35, 3.0, M['gs']))
    for k in range(9):                                                # top rail
        parts.append(mat(bevel(box('rt', X(940 + 22 * k + 12), X(940 + 22 * k), -13, 13, Z(120), Z(112)), 0.3, 1), M['gs']))
    return join('Receiver', parts)

def build_lower():
    lw = prism('Lower', cp([(1100, 240), (1312, 236), (1312, 282), (1252, 292), (1104, 292)], 4), 'Y', -24, 24)
    parts = [mat(bevel(lw, 1.2, 2), M['odd'])]
    g = prism('guard', cp([(1140, 288), (1152, 288), (1154, 300), (1214, 300), (1222, 288), (1236, 288), (1226, 314), (1146, 314)], 2), 'Y', -6, 6)
    parts.append(mat(bevel(g, 0.6, 2), M['odd']))
    for sgn in (1, -1):
        parts.append(kpin((1160, 262), sgn, 24, 2.4, M['gs'])); parts.append(kpin((1290, 262), sgn, 24, 2.4, M['gs']))
        parts.append(mat(bevel(box('sel', X(1272), X(1250), *yy(sgn, 24, 26), Z(258), Z(246)), 0.4, 1), M['gs']))
    return join('Lower', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(1225, 276), (1292, 272), (1312, 330), (1338, 414), (1332, 430), (1262, 432), (1252, 402), (1240, 334), (1222, 302)]), 1), 'Y', -16, 16)
    for sgn in (1, -1):
        for k in range(6):
            kgroove(g, [(1250 + 4 * k, 330 + 14 * k), (1300 + 5 * k, 316 + 14 * k)], sgn, 16, 2.2, 1.0)
    parts = [mat(bevel(g, 2.2, 3), M['rub'])]
    parts.append(mat(bevel(box('cap', X(1336), X(1260), -15, 15, Z(434), Z(424)), 0.8, 2), M['odd']))
    return join('Grip', parts)

# ------------------------------------------------------------------ skeleton stock
def build_stock():
    parts = [mat(lathe('Stock', [(X(1390), 0), (X(1390), 22), (X(1305), 22), (X(1305), 0)], 32, (0, Z(165))), M['odd'])]
    kn = lathe('ring', [(X(1322), 0), (X(1322), 27), (X(1294), 27), (X(1294), 0)], 32, (0, Z(165)))
    cut(kn, *[box('c', X(1320), X(1296), 26 * cos(2 * pi * k / 18) - 1.2, 26 * cos(2 * pi * k / 18) + 1.2, Z(165) + 26 * sin(2 * pi * k / 18) - 1.2, Z(165) + 26 * sin(2 * pi * k / 18) + 1.2) for k in range(18)])
    parts.append(mat(bevel(kn, 0.4, 1), M['gs']))
    top = prism('top', cp([(1340, 108), (1496, 106), (1496, 150), (1350, 152)], 5), 'Y', -14, 14)
    cut(top, *[prism('c', cp([(1370 + 30 * k, 120), (1390 + 30 * k, 120), (1390 + 30 * k, 138), (1370 + 30 * k, 138)], 3), 'Y', -20, 20) for k in range(4)])
    parts.append(mat(bevel(top, 1.0, 2), M['od']))
    parts.append(mat(bevel(prism('mid', cp([(1378, 168), (1496, 168), (1496, 188), (1378, 188)], 3), 'Y', -10, 10), 0.8, 2), M['od']))
    parts.append(mat(bevel(prism('strut', cp([(1350, 196), (1382, 196), (1450, 262), (1496, 262), (1496, 292), (1440, 292), (1352, 222)], 4), 'Y', -12, 12), 0.8, 2), M['od']))
    parts.append(mat(bevel(prism('frame', cp([(1490, 104), (1512, 104), (1512, 294), (1490, 294)], 3), 'Y', -22, 22), 0.8, 2), M['odd']))
    pad = prism('pad', cp([(1510, 110), (1550, 114), (1558, 288), (1510, 292)], 8), 'Y', -24, 24)
    cut(pad, *[box('c', X(1570), X(1552), -30, 30, Z(124 + 14 * k + 5), Z(124 + 14 * k)) for k in range(12)])
    parts.append(mat(bevel(pad, 1.0, 2), M['rubber']))
    for sgn in (1, -1):
        parts.append(kpin((1478, 182), sgn, 10, 4.0, M['gs']))
    return join('Stock', parts)

# ------------------------------------------------------------------ holographic sight
def build_optic():
    parts = [mat(bevel(box('mount', X(1134), X(958), -14, 14, Z(112), Z(98)), 0.6, 2), M['odd'])]
    body = prism('obody', cp([(958, 100), (1044, 100), (1044, 60), (1000, 58), (962, 70)], 4), 'Y', -18, 18)
    parts.append(mat(bevel(body, 1.2, 2), M['od']))
    outer = chamfer_poly([(-23, Z(100)), (23, Z(100)), (23, Z(14)), (16, Z(8)), (-16, Z(8)), (-23, Z(14))], 3)
    hood = prism('hood', outer, 'X', X(1134), X(1028))
    inner = [(-17.5, OZ - 16), (17.5, OZ - 16), (17.5, OZ + 16), (-17.5, OZ + 16)]
    cut(hood, prism('c', chamfer_poly(inner, 3), 'X', X(1150), X(1010)))
    parts.append(mat(bevel(hood, 1.0, 2), M['od']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(1110, 72), 7.5, *yy(sgn, 23, 27), 'Y', 18), 0.5, 2), M['gs']))
        for x in (968, 994):
            parts.append(mat(bevel(box('btn', X(x + 18), X(x), *yy(sgn, 18, 20), Z(92), Z(80)), 0.4, 1), M['dark']))
        parts.append(screw('os', P(1080, 104), 2.4, *yy(sgn, 14, 15.4), M['gs']))
    parts.append(mat(bevel(box('led', X(1072), X(1064), -3, 3, Z(98), Z(94)), 0.2, 1), M['yellow']))
    return join('Optic', parts), inner

def star(r1, r2, n=4):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2; a = pi * i / n
        pts.append((r * cos(a), r * sin(a)))
    return pts

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shroud'] = build_shroud(); O['MagTube'] = build_magtube(); O['Light'] = build_light(); O['Pump'] = build_pump(); log('front')
    O['Receiver'] = build_receiver(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('rear')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(1050), X(1049)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 1.0, X(1100), X(1099.8), 'X', 12), M['dot'])])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1178, 284), (1190, 284), (1196, 300), (1192, 310), (1184, 308), (1186, 298)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gs'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('SIX PELLETZ  //  H&S M6 TACTICAL', 120), lambda u, v, s=sgn: (X(850) - s * u, s * (HW + 0.15), Z(216) + v)))
        d.append(place(text_mesh('H&S', 24), lambda u, v, s=sgn: (X(1268) - s * u, s * 28.95, Z(165) + v)))
        d.append(place(text_mesh('12 GA', 18), lambda u, v, s=sgn: (X(1268) - s * u, s * 28.95, Z(184) + v)))
        sp = _flat_prism('st', [(P(1000, 170)[0] + a, Z(170) + b) for a, b in star(9, 1.6)], 'Y', *yy(sgn, 35.05, 35.3))
        d.append(sp)
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(1100), 1), round(OZ, 1))
    return finish(O, 'SixPelletz', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic'), {'Trigger': P3(1182, 284), 'Pump': P3(760, 258)})

run(build_all, 'six')
