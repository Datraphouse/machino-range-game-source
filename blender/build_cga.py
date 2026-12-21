# "MODEL-CGA UTIL" mass-production marksman rifle (series 3, #2). Ref: refs/series3/03.jpg, traced on 03_grid.png (= image px, y - 100).
# Run: blender -b --python build_cga.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'cga', 'assets_cg', 'cga.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 35, 190, 0.76          # muzzle face grid x 35, bore grid y 190; 1520 px = 1155 mm
C0 = (-0.58, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.75, 2.25, 0.6), C0), 'side': (rel(0.0, 3.4, 0.0), C0), 'rear': (rel(-1.7, 2.1, 0.75), C0),
         'right': (rel(1.8, -2.7, 0.55), C0), 'detail': (rel(0.25, 0.75, 0.15), (-0.55, 0, 0.03))}
GROUPS = {'upper': ['Receiver', 'Barrel', 'Optic', 'Decals'], 'lower': ['Lower', 'Stock', 'Grip'], 'attach': ['Mag', 'Bipod', 'Trigger', 'Bolt']}
HW = 27.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['od'] = worn('cga_od', '#54574a', '#46493e', metal=0.35, rough=0.5, wear='#a5a59c', edge=2.2, patch=0.8, scratch=1.0, dirt=0.9, pits=0.2, seed=41)
    M['od2'] = worn('cga_od2', '#5d6052', '#4f5246', metal=0.3, rough=0.52, wear='#aaa9a0', edge=2.0, patch=0.8, scratch=0.9, dirt=0.8, seed=43)
    M['poly2'] = worn('cga_poly', '#3c3e3c', '#323432', rough=0.65, wear='#86887f', wear_metal=0.3, edge=1.4, patch=0.5, scratch=0.6, dirt=0.8, seed=45)
    M['amber'] = simple('AMBER', '#ffb020', rough=0.3, emit='#ffa010')
    M['hologlass'] = simple('HOLOGLASS', '#c08030', rough=0.05, transmission=0.6)

def hexes(cx0, cy0, cols, rows, r, pitch):
    out = []
    for j in range(rows):
        for i in range(cols):
            px = cx0 + i * pitch + (pitch / 2 if j % 2 else 0); py = cy0 + j * pitch * 0.87
            out.append((px, py))
    return out

def build_receiver():
    r = plof('Receiver', [(565, 160), (580, 150), (735, 148), (750, 138), (1270, 138), (1278, 150)], [(565, 240), (580, 250), (990, 250), (1278, 246)], [(565, HW - 4), (600, HW), (1278, HW)], 565, 1278, 40, 36, 0.24)
    for sgn in (1, -1):
        kgroove(r, [(575, 230), (880, 230)], sgn, HW, 2.0, 1.2)
        kgroove(r, [(880, 150), (880, 245)], sgn, HW, 1.6, 1.0)
        kgroove(r, [(985, 150), (985, 245)], sgn, HW, 1.6, 1.0)
        kgroove(r, [(990, 228), (1180, 228), (1210, 200)], sgn, HW, 1.4, 0.9)
    cs = [cyl('c', P(px, py), 5.6, -HW - 4, HW + 4, 'Y', 6) for px, py in hexes(742, 160, 6, 3, 8, 21)]
    cut(r, *cs)
    parts = [mat(bevel(r, 1.6, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(590, 198), (720, 196), (730, 214), (600, 222)], sgn, HW - 0.3, 2.2, M['od2'], ch=5))           # front slab
        parts.append(kplate([(600, 168), (870, 162), (880, 182), (720, 194), (610, 196)], sgn, HW - 0.3, 1.4, M['od2'], ch=6))
        parts.append(kplate([(1000, 170), (1140, 166), (1140, 200), (1000, 200)], sgn, HW - 0.3, 1.0, M['od2'], ch=3, rim=1.6, depth=0.6))
        parts.append(kplate([(1010, 258), (1125, 258), (1125, 300), (1010, 300)], sgn, HW - 2.5, 1.6, M['od2'], ch=4, rim=1.6, depth=0.6))
        parts.append(kslot((790, 240), 70, 9, sgn, HW - 0.4, 1.4, M['dark']))
        for cc in ((870, 210), (580, 175), (1240, 240), (1255, 150), (980, 240)):
            parts.append(kpin(cc, sgn, HW - 0.2, 2.6, M['steel']))
    for (a, b) in ((770, 802), (826, 860), (905, 950)):     # amber status LEDs on the top edge
        parts.append(mat(bevel(box('led', X(b), X(a), -6, 6, Z(146), Z(136)), 0.5, 1), M['amber']))
    # top picatinny rail
    rl = [mat(bevel(box('rl', X(1270), X(870), -11, 11, Z(138), Z(128)), 0.6, 1), M['dark'])]
    for k in range(int((1270 - 880) / 13)):
        x = 880 + k * 13
        rl.append(mat(box('rt', X(x + 7), X(x), -11, 11, Z(128), Z(122)), M['dark']))
    parts += rl
    # charging handle block (right of the logo)
    parts.append(mat(bevel(box('ch', X(1205), X(1160), HW - 1, HW + 6, Z(168), Z(150)), 1.0, 2), M['dark']))
    return join('Receiver', parts)

def build_barrel():
    bz = Z(190)
    prof = [(X(35), 0), (X(35), 13), (X(40), 15.5), (X(225), 15.5), (X(225), 0)]
    parts = [mat(lathe('brake', prof, 32, (0, bz)), M['steel'])]
    parts.append(mat(lathe('ring', [(X(222), 0), (X(222), 18), (X(250), 18), (X(250), 0)], 32, (0, bz)), M['steel']))
    t = lathe('Barrel', [(X(248), 0), (X(248), 12.0), (X(565), 12.0), (X(565), 0)], 32, (0, bz))
    cs = [box('c', X(530), X(275), -1.4, 1.4, bz + 8, bz + 14), box('c', X(530), X(275), -1.4, 1.4, bz - 14, bz - 8)]
    for sgn in (1, -1): cs.append(box('c', X(530), X(275), *yy(sgn, 8, 14), bz - 1.4, bz + 1.4))
    cut(t, *cs)
    parts.append(mat(t, M['steel']))
    cut(parts[0], cyl('c', (0, bz), 6, X(120), X(20), 'X', 24))
    return join('Barrel', parts)

def build_lower():
    lw = plof('Lower', [(880, 245), (1250, 245)], [(880, 275), (985, 280), (1000, 300), (1130, 300), (1250, 268)], HW - 3, 880, 1250, 20, 28, 0.25)
    parts = [mat(bevel(lw, 1.4, 2), M['od'])]
    rl = plof('rail', [(750, 248), (880, 248)], [(750, 272), (880, 272)], 12, 750, 880, 6, 20, 0.2)
    parts.append(mat(bevel(rl, 1.0, 2), M['dark']))
    g = prism('guard', smooth(PP([(1135, 292), (1140, 325), (1160, 330), (1235, 322), (1240, 290)]), 1), 'Y', -5, 5)
    cut(g, prism('c', PP([(1150, 296), (1152, 318), (1226, 314), (1228, 296)]), 'Y', -8, 8))
    parts.append(mat(bevel(g, 1.2, 2), M['dark']))
    return join('Lower', parts)

def build_stock():
    out = smooth([(*P(x, y), f) for x, y, f in [(1270, 160, 1), (1345, 160, 0), (1500, 156, 0), (1556, 166, 1), (1560, 352, 1), (1512, 360, 0),
                                                 (1322, 414, 0), (1296, 404, 1), (1300, 300, 0), (1262, 258, 1)]], 1)
    s = prism('Stock', out, 'Y', -HW + 6, HW - 6)
    cut(s, prism('c', smooth([(*P(x, y), f) for x, y, f in [(1320, 262, 0), (1500, 236, 0), (1500, 330, 0), (1336, 384, 0), (1320, 350, 0)]], 1), 'Y', -40, 40))
    parts = [mat(bevel(s, 2.0, 3), M['poly2'])]
    parts.append(mat(bevel(prism('cheek', smooth(PP([(1345, 160), (1500, 150), (1505, 190), (1350, 196)]), 2), 'Y', -HW + 2, HW - 2), 2.0, 3), M['poly2']))
    parts.append(mat(bevel(box('butt', X(1560), X(1535), -HW + 2, HW - 2, Z(172), Z(352)), 2.0, 3), M['rubber']))
    for sgn in (1, -1):
        parts.append(kslot((1440, 362), 50, 7, sgn, HW - 6.2, 1.2, M['dark']))
        parts.append(kplate([(1300, 198), (1490, 194), (1492, 222), (1310, 236)], sgn, HW - 6.3, 1.4, M['poly'], ch=6, rim=2.0, depth=0.8))
        parts.append(mat(bevel(box('adj', X(1440), X(1405), *yy(sgn, HW - 5, HW - 2), Z(268), Z(258)), 0.6, 2), M['dark']))
    pad = [mat(box('hp', X(1480 - k * 6 + 3), X(1480 - k * 6), -12, 12, Z(150), Z(147)), M['rubber']) for k in range(8)]
    parts += pad
    return join('Stock', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(1215, 266), (1292, 268), (1306, 300), (1312, 400), (1296, 420), (1258, 418), (1236, 335)]), 2), 'Y', -15, 15)
    parts = [mat(bevel(g, 3.0, 3), M['rubber'])]
    return join('Grip', parts)

def build_optic():
    b = plof('Optic', [(976, 62), (1005, 26), (1100, 22), (1150, 38)], [(976, 108), (1150, 112)], [(976, 25), (1150, 25)], 976, 1150, 18, 32, 0.22)
    cut(b, box('c', X(1160), X(960), -18, 18, Z(100), Z(46)))                       # see-through window tunnel
    parts = [mat(bevel(b, 2.2, 3), M['od'])]
    globals()['_VLENS'] = mat(box('glass', X(992), X(988), -18, 18, Z(100), Z(46)), M['hologlass'])
    parts.append(mat(bevel(box('base', X(1130), X(1000), -15, 15, Z(128), Z(108)), 1.0, 2), M['dark']))
    for k, x in enumerate((1105, 1125)):
        parts.append(mat(bevel(box('btn', X(x + 16), X(x), 25, 28, Z(106), Z(94)), 0.6, 1), M['dark']))
    parts.append(mat(bevel(cyl('knob', P(1003, 96), 7, 24, 29, 'Y', 20), 0.8, 2), M['dark']))
    parts.append(mat(bevel(cyl('scrw', P(1125, 32), 4, 24, 27, 'Y', 16), 0.5, 1), M['steel']))
    parts.append(mat(cyl('dot', (0, Z(72)), 1.1, X(1002), X(1000), 'X', 12), M['dot']))
    return join('Optic', parts)

def build_bipod():
    parts = []
    for sgn in (1, -1):
        parts.append(mat(lathe('leg', [(X(370), 0), (X(370), 9), (X(560), 9), (X(560), 0)], 20, (sgn * 8, Z(300))), M['gun']))
        parts.append(mat(lathe('legb', [(X(370), 0), (X(372), 11), (X(400), 11), (X(400), 0)], 20, (sgn * 8, Z(300))), M['dark']))
    rl = [mat(bevel(box('brail', X(742), X(556), -13, 13, Z(276), Z(262)), 0.8, 2), M['dark'])]
    for k in range(int((742 - 560) / 13)):
        x = 560 + k * 13; rl.append(mat(box('bt', X(x + 7), X(x), -13, 13, Z(282), Z(276)), M['dark']))
    parts += rl
    parts.append(mat(bevel(prism('hinge', smooth(PP([(680, 280), (735, 280), (738, 318), (722, 334), (686, 330), (676, 304)]), 2), 'Y', -18, 18), 1.6, 2), M['od']))
    parts.append(mat(bevel(box('yoke', X(690), X(560), -14, 14, Z(312), Z(288)), 2.0, 2), M['gun']))
    parts.append(mat(cyl('pivot', P(705, 300), 8, -20, 20, 'Y', 20), M['steel']))
    return join('Bipod', parts)

def build_all():
    materials()
    O = {}
    O['Receiver'] = build_receiver(); O['Barrel'] = build_barrel(); O['Optic'] = build_optic(); O['OpticLens'] = _VLENS; log('upper')
    O['Lower'] = build_lower(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); log('lower')
    O['Mag'] = mat(bevel(prism('Mag', PP([(990, 295), (1100, 295), (1102, 385), (988, 382)]), 'Y', -HW + 6, HW - 6), 2.0, 2), M['od2'])
    O['Bipod'] = build_bipod()
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1180, 298), (1190, 298), (1196, 318), (1188, 334), (1180, 332), (1186, 316)]), 1), 'Y', -2.5, 2.5), 0.5, 2), M['steel'])
    O['Bolt'] = mat(bevel(box('Bolt', X(1205), X(1160), HW + 5, HW + 9, Z(176), Z(158)), 0.8, 2), M['steel'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    lg = lambda: strip_mesh([gear((0, 0), 16, 13, 10, 12)])
    d = (both('S/N: DX-6784-C', 54, 1080, 172) + both('MODEL-CGA UTIL', 52, 1075, 210) + both('MASS-PRODUCTION UNIT', 78, 1068, 268, HW - 2.5 + 1.0 + 0.2)
         + both('CAL: 12.7mm E-AUTO', 70, 1062, 284, HW - 2.5 + 1.0 + 0.2)
         + [place(lg(), lambda u, v: (X(940) - u, yS, Z(196) + v)), place(lg(), lambda u, v: (X(940) + u, -yS, Z(196) + v))])
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'CGA_Util', dict(Decals='Receiver'),
                  {'Trigger': P3(1182, 298), 'Mag': P3(1045, 295), 'Bipod': P3(705, 300), 'Bolt': P3(1180, 166)})

run(build_all, 'cga')
