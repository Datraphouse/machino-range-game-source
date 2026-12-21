# "SERVICE MODEL D-S" sniper on the CGA platform (series 3, #5). Ref: refs/series3/06.jpg (same layout as 03.jpg).
# Rounder build: superellipse sections e~0.45, crowned rshell stock/grip (rounded edges + side bulge) instead of flat prisms., traced on 03_grid.png (= image px, y - 100).
# Run: blender -b --python build_cga.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'cgs', 'assets_cs', 'cgs.glb'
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
    r = plof('Receiver', [(565, 160), (580, 150), (735, 148), (750, 138), (1270, 138), (1278, 150)], [(565, 240), (580, 250), (990, 250), (1278, 246)], [(565, HW - 4), (600, HW), (1278, HW)], 565, 1278, 40, 40, 0.42)
    for sgn in (1, -1):
        kgroove(r, [(575, 230), (880, 230)], sgn, HW, 2.0, 1.2)
        kgroove(r, [(880, 150), (880, 245)], sgn, HW, 1.6, 1.0)
        kgroove(r, [(985, 150), (985, 245)], sgn, HW, 1.6, 1.0)
        kgroove(r, [(990, 228), (1180, 228), (1210, 200)], sgn, HW, 1.4, 0.9)
    for sgn in (1, -1):        # long slots above and below the side rail (06.jpg) instead of the honeycomb
        cut(r, prism('c', stadium(X(720), Z(158), 260, 7), 'Y', *yy(sgn, HW - 3, HW + 4)), prism('c', stadium(X(720), Z(238), 260, 7), 'Y', *yy(sgn, HW - 3, HW + 4)))
    parts = [mat(bevel(r, 1.6, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(880, 142), (1265, 142), (1265, 166), (1000, 168), (960, 182), (880, 182)], sgn, HW - 0.3, 3.2, M['od2'], ch=6))   # upper shoulder, stepped out
        parts.append(kplate([(990, 202), (1240, 202), (1240, 226), (990, 226)], sgn, HW - 0.3, 2.4, M['od2'], ch=4, rim=1.8, depth=1.0))
        parts.append(kplate([(575, 146), (870, 146), (870, 152), (575, 152)], sgn, HW - 0.3, 1.2, M['dark'], ch=0))
        parts.append(kplate([(1000, 170), (1140, 166), (1140, 200), (1000, 200)], sgn, HW - 0.3, 1.0, M['od2'], ch=3, rim=1.6, depth=0.6))
        parts.append(kplate([(1010, 258), (1125, 258), (1125, 300), (1010, 300)], sgn, HW - 2.5, 1.6, M['od2'], ch=4, rim=1.6, depth=0.6))
        parts.append(kslot((790, 240), 70, 9, sgn, HW - 0.4, 1.4, M['dark']))
        for cc in ((870, 210), (580, 175), (1240, 240), (1255, 150), (980, 240)):
            parts.append(kpin(cc, sgn, HW - 0.2, 2.6, M['steel']))
    for sgn in (1, -1):        # side picatinny rail with 4 screws
        parts.append(mat(bevel(box('srl', X(860), X(580), *yy(sgn, HW, HW + 5), Z(214), Z(176)), 0.8, 2), M['dark']))
        for k in range(int((860 - 588) / 16)):
            x = 588 + k * 16; parts.append(mat(box('srt', X(x + 9), X(x), *yy(sgn, HW + 5, HW + 9), Z(212), Z(178)), M['dark']))
        for x in (620, 690, 760, 830): parts.append(kpin((x, 222), sgn, HW + 0.1, 2.6, M['steel']))
    for (a, b) in ():     # amber status LEDs on the top edge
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
    lw = plof('Lower', [(880, 245), (1250, 245)], [(880, 275), (985, 280), (1000, 300), (1130, 300), (1250, 268)], HW - 3, 880, 1250, 20, 32, 0.42)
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
    s = rshell('Stock', out, 'Y', -HW + 6, HW - 6, R=6.0, crown=2.5, K=6)
    cut(s, prism('c', smooth([(*P(x, y), f) for x, y, f in [(1320, 262, 0), (1500, 236, 0), (1500, 330, 0), (1336, 384, 0), (1320, 350, 0)]], 1), 'Y', -40, 40))
    parts = [mat(s, M['poly2'])]
    parts.append(mat(rshell('cheek', smooth(PP([(1345, 160), (1500, 146), (1505, 190), (1350, 196)]), 2), 'Y', -HW + 2, HW - 2, R=6.0, crown=2.0, K=6), M['poly']))
    parts.append(mat(bevel(box('butt', X(1560), X(1535), -HW + 2, HW - 2, Z(172), Z(352)), 2.0, 3), M['rubber']))
    for sgn in (1, -1):
        parts.append(kslot((1440, 362), 50, 7, sgn, HW - 6.2, 1.2, M['dark']))
        parts.append(kplate([(1300, 198), (1490, 194), (1492, 222), (1310, 236)], sgn, HW - 6.3, 1.4, M['poly'], ch=6, rim=2.0, depth=0.8))
        parts.append(mat(bevel(box('adj', X(1440), X(1405), *yy(sgn, HW - 5, HW - 2), Z(268), Z(258)), 0.6, 2), M['dark']))
    pad = [mat(box('hp', X(1480 - k * 6 + 3), X(1480 - k * 6), -12, 12, Z(150), Z(147)), M['rubber']) for k in range(8)]
    parts += pad
    return join('Stock', parts)

def build_grip():
    g = rshell('Grip', smooth(PP([(1215, 266), (1292, 268), (1306, 300), (1312, 400), (1296, 420), (1258, 418), (1236, 335)]), 2), 'Y', -16, 16, R=7.0, crown=3.0, K=6)
    parts = [mat(g, M['rubber'])]
    return join('Grip', parts)

def build_optic():
    """variable scope on two rings + square sunshade, flashlight on the handguard"""
    sz = Z(65)
    prof = [(X(1278), 0), (X(1278), 17), (X(1250), 19), (X(1225), 19), (X(1215), 15), (X(1110), 15), (X(1100), 17), (X(1060), 17), (X(1050), 15),
            (X(1030), 15), (X(1020), 21), (X(1015), 21), (X(1015), 0)]
    parts = [mat(lathe('Optic', prof, 40, (0, sz)), M['od'])]
    parts.append(mat(lathe('ep', [(X(1280), 0), (X(1280), 14), (X(1276), 14), (X(1276), 0)], 32, (0, sz)), M['glass']))
    parts.append(mat(bevel(cyl('turret', P(1145, 40), 9, Z(40), Z(26), 'Z', 24) if False else lathe('tur', [(0, 0), (0, 9), (12, 9), (14, 7), (14, 0)], 24), 0.4, 1), M['dark']))
    t = parts[-1]
    for v in t.data.vertices: v.co.x, v.co.y, v.co.z = X(1145) + v.co.y, v.co.z, sz + 15 + v.co.x
    for v2 in (X(1145),):
        st = lathe('tur2', [(0, 0), (0, 8), (11, 8), (12, 6), (12, 0)], 24); mat(st, M['dark'])
        for v in st.data.vertices: v.co.x, v.co.y, v.co.z = v2 + v.co.y, 15 + v.co.x, sz + v.co.z
        parts.append(st)
    sh = plof('shade', [(925, 18), (1020, 22)], [(925, 118), (1020, 108)], [(925, 30), (1020, 24)], 925, 1020, 6, 32, 0.55)
    cut(sh, box('c', X(1030), X(915), -24, 24, Z(106), Z(32)))
    parts.append(mat(bevel(sh, 1.6, 2), M['od']))
    parts.append(mat(box('lens', X(1012), X(1008), -22, 22, Z(104), Z(34)), M['hologlass']))
    for x in (1080, 1180):
        r = lathe('ring', [(X(x + 12), 0), (X(x + 12), 22), (X(x - 12), 22), (X(x - 12), 0)], 32, (0, sz)); mat(r, M['dark']); parts.append(r)
        parts.append(mat(bevel(box('rb', X(x + 12), X(x - 12), -12, 12, Z(122), sz - 15), 1.0, 2), M['dark']))
    # flashlight / laser box on the handguard top
    fl = plof('fl', [(685, 95), (880, 95)], [(685, 125), (880, 125)], 18, 685, 880, 10, 28, 0.5)
    parts.append(mat(bevel(fl, 1.4, 2), M['poly2']))
    parts.append(mat(lathe('flh', [(X(680), 0), (X(680), 14), (X(700), 14), (X(700), 0)], 24, (0, Z(110))), M['dark']))
    parts.append(mat(cyl('fll', (0, Z(110)), 11, X(683), X(679), 'X', 24), M['glass']))
    return join('Optic', parts)

def build_bipod():
    h = rshell('handle', smooth(PP([(545, 252), (700, 252), (700, 300), (680, 330), (560, 330), (545, 300)]), 2), 'Y', -9, 9, R=3.5, crown=0.8, K=4)
    cut(h, prism('c', smooth(PP([(565, 268), (680, 268), (672, 316), (572, 316)]), 2), 'Y', -20, 20))
    parts = [mat(h, M['od'])]
    parts.append(mat(bevel(prism('hinge', smooth(PP([(700, 252), (760, 252), (764, 290), (748, 300), (706, 296)]), 2), 'Y', -16, 16), 1.6, 2), M['od']))
    for sgn in (1, -1):
        parts.append(mat(lathe('leg', [(0, 0), (0, 13), (60, 13), (60, 0)], 20), M['gun']))
        parts.append(mat(lathe('leg2', [(60, 0), (60, 10), (92, 10), (98, 14), (112, 14), (112, 0)], 20), M['dark']))
        for o in parts[-2:]:
            for v in o.data.vertices:
                L, yy_, zz = v.co.x, v.co.y, v.co.z
                v.co.x, v.co.y, v.co.z = X(732) + zz * 0.3 + L * 0.12, sgn * (12 + L * 0.02) + yy_, Z(296) - L
    parts.append(mat(cyl('pivot', P(732, 286), 7, -20, 20, 'Y', 20), M['steel']))
    return join('Bipod', parts)

def build_all():
    materials()
    O = {}
    O['Receiver'] = build_receiver(); O['Barrel'] = build_barrel(); O['Optic'] = build_optic(); log('upper')
    O['Lower'] = build_lower(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); log('lower')
    O['Mag'] = mat(bevel(prism('Mag', PP([(990, 295), (1100, 295), (1102, 385), (988, 382)]), 'Y', -HW + 6, HW - 6), 2.0, 2), M['od2'])
    O['Bipod'] = build_bipod()
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1180, 298), (1190, 298), (1196, 318), (1188, 334), (1180, 332), (1186, 316)]), 1), 'Y', -2.5, 2.5), 0.5, 2), M['steel'])
    O['Bolt'] = mat(bevel(box('Bolt', X(1205), X(1160), HW + 5, HW + 9, Z(176), Z(158)), 0.8, 2), M['steel'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    lg = lambda: strip_mesh([gear((0, 0), 16, 13, 10, 12)])
    d = (both('SN: OX-6784-C', 54, 1080, 172) + both('SER: N1-22485', 52, 1075, 210) + both('SERVICE MODEL D-S', 78, 1068, 268, HW - 2.5 + 1.0 + 0.2)
         + []
         + [place(lg(), lambda u, v: (X(940) - u, yS, Z(196) + v)), place(lg(), lambda u, v: (X(940) + u, -yS, Z(196) + v))])
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'ServiceModelDS', dict(Decals='Receiver'),
                  {'Trigger': P3(1182, 298), 'Mag': P3(1045, 295), 'Bipod': P3(732, 286), 'Bolt': P3(1180, 166)})

run(build_all, 'cgs')
