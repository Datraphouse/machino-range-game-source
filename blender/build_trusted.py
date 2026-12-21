# "ALL-TRUSTED" revolving grenade launcher (6-shot coil drum). Ref: refs/weapons2/all_trusted.jpg
# Run: blender -b --python build_trusted.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'trusted', 'assets_at', 'trusted.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2

PX0, PY0, MMPX = 950, 320, 0.64          # bore centre py 320 (muzzle brake centre)
DZ = P(0, 425)[1]                        # drum axis height (bore = drum axis + chamber ring radius)
RCH = 0 - DZ                             # chamber ring radius -> top chamber is on the bore
C0 = (0.2, 0, -0.06)
SHOTS = {'hero': ((1.4, 1.6, 0.3), C0), 'side': ((0.2, 2.3, -0.06), C0), 'rear': ((-1.2, 1.6, 0.6), C0),
         'right': ((1.45, -2.05, 0.45), C0), 'detail': ((0.75, 0.8, 0.2), (0.2, 0, -0.06))}
GROUPS = {'upper': ['Receiver', 'Shroud', 'Brake'], 'lower': ['Frame', 'Stock', 'Trigger', 'Handle'], 'attach': ['Drum', 'Sight', 'Grenade']}
HW = 30.0

def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def build_shroud():
    s = plof('Shroud', [(150, 232), (548, 222)], [(150, 404), (228, 398), (548, 398)], [(150, HW - 2), (548, HW)], 150, 548, 24, 36, 0.28)
    cut(s, *[box('c', X(255 - 22 * i), X(242 - 22 * i), -HW - 3, HW + 3, Z(312), Z(282)) for i in range(4)],
        cyl('c', (0, 0), 17, X(560), X(20), 'X', 32))
    parts = [mat(bevel(s, 2.4, 3), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('ln', PP([(160, 238), (548, 230), (548, 246), (160, 254)]), 'Y', *yy(sgn, HW - 0.3, HW + 1.0)), 0.5, 2), M['dark']))
        parts.append(mat(bevel(prism('pl', PP([(300, 320), (530, 318), (530, 386), (300, 388)]), 'Y', *yy(sgn, HW - 0.2, HW + 0.9)), 0.5, 2), M['olive2']))
        for c in ((520, 268), (520, 370), (190, 376), (312, 376)):
            parts.append(screw('pin', P(*c), 2.4, *yy(sgn, HW + 0.6, HW + 2.0), M['dark']))
        for i in range(4):
            parts.append(mat(bevel(box('rb', X(255 - 22 * i) - 1, X(242 - 22 * i) + 1, *yy(sgn, HW - 1, HW + 0.4), Z(314), Z(280)), 0.3, 1), M['dark']))
    # top rail spans shroud onto receiver
    rx0, rx1 = X(1000), X(545); rz = Z(214)
    rail = box('rail', rx0, rx1, -12, 12, rz - 3, rz + 6)
    cut(rail, *[box('c', rx0 + 4 + 8 * i, rx0 + 8 + 8 * i, -14, 14, rz + 2.5, rz + 8) for i in range(int((rx1 - rx0 - 8) / 8))])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    parts.append(mat(lathe('bore', [(X(560), 0), (X(560), 17), (X(150), 17), (X(150), 0)], 32), M['dark']))
    return join('Shroud', parts)

def build_brake():
    b = prism('Brake', smooth(PP([(150, 246), (24, 250), (20, 262), (20, 392), (150, 396)]), 1), 'Y', -HW + 2, HW - 2)
    cut(b, prism('c', stadium(X(100), Z(316), 32, 13), 'Y', -40, 40), prism('c', stadium(X(100), Z(362), 32, 9), 'Y', -40, 40),
        cyl('c', (0, 0), 12, X(170), X(0), 'X', 32), box('c', X(60), X(40), -40, 40, Z(300), Z(270)))
    parts = [mat(bevel(b, 1.6, 3), M['gun'])]
    for sgn in (1, -1):
        for i in range(4):
            parts.append(mat(bevel(box('fin', X(130 - 10 * i) - 1.5, X(130 - 10 * i) + 1.5, *yy(sgn, HW - 2.5, HW - 1), Z(392), Z(340)), 0.3, 1), M['steel']))
        parts.append(screw('bs', P(140, 260), 2.0, *yy(sgn, HW - 2.6, HW - 1.2), M['steel']))
    return join('Brake', parts)

def build_receiver():
    R = PP([(548, 222), (1000, 208), (1290, 196), (1290, 330), (890, 330), (890, 258), (548, 258)])
    r = plof('Receiver', [(548, 222), (1000, 208), (1290, 196)], [(548, 258), (886, 258), (894, 330), (1290, 330)], HW, 548, 1290, 50, 36, 0.28)
    parts = [mat(bevel(r, 2.4, 3), M['olive'])]
    for sgn in (1, -1):
        # control panel with recessed LED bay and round dial
        pnl = prism('pnl', smooth(PP([(886, 256), (1042, 254), (1042, 322), (886, 324)]), 1), 'Y', *yy(sgn, HW - 0.2, HW + 1.6))
        cut(pnl, prism('c', stadium(X(1010), Z(292), 32, 12), 'Y', *yy(sgn, HW + 0.6, HW + 3)))
        parts.append(mat(bevel(pnl, 0.6, 2), M['gun']))
        for c in ((912, 268), (930, 268), (912, 306), (930, 306)):
            parts.append(mat(cyl('btn', P(*c), 3.0, *yy(sgn, HW + 1.4, HW + 2.6), 'Y', 12), M['dark']))
        parts.append(mat(cyl('dial', P(966, 290), 13, *yy(sgn, HW + 1.4, HW + 3.4), 'Y', 32), M['steel']))
        parts.append(mat(cyl('dial2', P(966, 290), 8, *yy(sgn, HW + 3.2, HW + 4.2), 'Y', 24), M['dark']))
        parts.append(mat(bevel(prism('rp', PP([(1150, 252), (1286, 246), (1286, 274), (1150, 280)]), 'Y', *yy(sgn, HW - 0.2, HW + 0.8)), 0.4, 2), M['olive2']))
        for c in ((1056, 216), (1270, 214), (1270, 316), (1060, 320)):
            parts.append(screw('pin', P(*c), 2.4, *yy(sgn, HW + 0.6, HW + 2.0), M['dark']))
        for i in range(5):
            parts.append(mat(bevel(box('v', X(1238 + i * 9) - 3, X(1238 + i * 9), *yy(sgn, HW + 0.3, HW + 1.1), Z(242), Z(222)), 0.3, 1), M['dark']))
    return join('Receiver', parts)

def build_frame():
    F = PP([(226, 398), (552, 398), (552, 600), (900, 600), (900, 448), (980, 448), (990, 560), (978, 640), (520, 642), (420, 642), (398, 622)])
    f = prism('Frame', smooth(F, 2), 'Y', -18, 18)
    cut(f, prism('c', smooth(PP([(292, 420), (392, 420), (476, 590), (440, 600)]), 2), 'Y', -24, 24),
        box('c', X(890), X(560), -24, 24, Z(596), Z(440)))
    parts = [mat(bevel(f, 2.4, 3), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('gp', smooth(PP([(400, 420), (540, 420), (540, 590), (468, 590)]), 1), 'Y', *yy(sgn, 17.5, 19.2)), 1.0, 2), M['olive2']))
        parts.append(mat(bevel(box('br', X(890), X(560), *yy(sgn, 17, 19), Z(632), Z(606)), 0.8, 2), M['gun']))
        for c in ((540, 620), (900, 620), (250, 408), (970, 462)):
            parts.append(screw('fs', P(*c), 2.4, *yy(sgn, 17.6, 19.0), M['dark']))
        for i in range(4):
            parts.append(mat(bevel(box('gt', X(538), X(500), *yy(sgn, 17.4, 19.4), Z(440 + 34 * i) - 4, Z(440 + 34 * i) + 4), 0.8, 2), M['rubber']))
    return join('Frame', parts)

def build_stock():
    S = PP([(890, 330), (1290, 330), (1290, 600), (1270, 612), (1160, 566), (1140, 520), (1000, 506), (980, 448), (890, 448)])
    s = plof('Stock', [(890, 328), (1290, 328)], [(890, 448), (980, 448), (1000, 506), (1140, 520), (1160, 566), (1270, 612), (1290, 600)], HW - 2, 890, 1290, 44, 36, 0.3)
    cut(s, cyl('c', P(1040, 388), 27, -40, 40, 'Y', 40), prism('c', [P(1168, 500), P(1212, 470), P(1240, 500), P(1196, 530)], 'Y', -40, 40))
    parts = [mat(bevel(s, 2.4, 3), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('sp', smooth(PP([(1090, 350), (1268, 346), (1268, 560), (1180, 540), (1120, 470)]), 1), 'Y', *yy(sgn, HW - 2.2, HW - 1.0)), 0.6, 2), M['olive2']))
        parts.append(mat(bevel(box('vs', X(1290) + 6, X(1290) + 14, *yy(sgn, HW - 2, HW - 0.6), Z(560), Z(360)), 0.6, 2), M['gun']))
        parts.append(mat(bevel(box('warn', X(1262), X(1236), *yy(sgn, HW - 1.1, HW - 0.6), Z(372), Z(356)), 0.2, 1), M['decal']))
    parts.append(mat(bevel(prism('butt', smooth(PP([(1288, 188), (1340, 196), (1350, 214), (1350, 596), (1340, 612), (1288, 616)]), 2), 'Y', -HW - 2, HW + 2), 3.0, 3), M['gun']))
    parts.append(mat(bevel(prism('bpad', smooth(PP([(1340, 200), (1356, 206), (1358, 600), (1340, 606)]), 1), 'Y', -HW - 1, HW + 1), 2.0, 3), M['rubber']))
    return join('Stock', parts)

def build_drum():
    """revolving 6-chamber drum on the X axis, copper coils wound round it, front/rear plates and bars.
    Origin on the drum axis - the game rotates it 60 deg per shot."""
    xa, xb = X(870), X(650)
    parts = [mat(lathe('Drum', [(xb, 0), (xb, RCH + 24), (xa, RCH + 24), (xa, 0)], 48, (0, DZ)), M['gun'])]
    for i in range(6):                               # chamber mouths and flutes
        a = pi / 2 + i * pi / 3
        cy, cz = RCH * cos(a), DZ + RCH * sin(a)
        parts.append(mat(cyl('ch', (cy, cz), 21, xb - 0.5, xb + 3, 'X', 24), M['dark']))
        fa = a + pi / 6
        parts.append(mat(bevel(box('fl', xa + 6, xb - 6, -3, 3, -2, 2), 0.5, 1), M['dark']))
        fl = parts[-1]
        for v in fl.data.vertices:
            y, z = v.co.y, v.co.z
            r = RCH + 24.5
            v.co.y = (r + z) * cos(fa) - y * sin(fa); v.co.z = DZ + (r + z) * sin(fa) + y * cos(fa)
    for k in range(3):                               # copper coil packs
        x0 = xa + 14 + k * (xb - xa - 28) / 3
        for j in range(9):
            x = x0 + 4 + j * 5.2
            parts.append(mat(lathe('cw', [(x, 0), (x, RCH + 27.5), (x + 4.2, RCH + 27.5), (x + 4.2, 0)], 40, (0, DZ)), M['copper']))
        parts.append(mat(lathe('cb', [(x0, 0), (x0, RCH + 30), (x0 + 3, RCH + 30), (x0 + 3, 0)], 40, (0, DZ)), M['dark']))
    parts.append(mat(lathe('axle', [(xa - 20, 0), (xa - 20, 9), (xb + 20, 9), (xb + 20, 0)], 24, (0, DZ)), M['steel']))
    return join('Drum', parts)

def build_cage():
    xa, xb = X(890), X(548)
    R = RCH + 36
    parts = []
    # round front collar and rear plate wrapping the drum (housing reads as one rounded cylinder, not a box)
    parts.append(mat(lathe('fp', [(X(664), 0), (X(664), R - 10), (X(660), R - 4), (X(640), R - 2), (X(560), R - 2), (X(552), R - 6), (X(548), R - 14), (X(548), 0)], 64, (0, DZ)), M['olive']))
    parts.append(mat(lathe('rp', [(X(892), 0), (X(892), R - 8), (X(888), R - 4), (X(864), R - 4), (X(860), R - 8), (X(860), 0)], 64, (0, DZ)), M['gun']))
    for i in range(10):
        a = 2 * pi * i / 10
        parts.append(mat(cyl('fb', ((R - 2) * cos(a), DZ + (R - 2) * sin(a)), 3.0, X(600) - 3, X(600) + 3, 'X', 10), M['dark']))
    for z in (Z(262), Z(590)):
        parts.append(mat(bevel(box('bar', X(890), X(660), -R + 4, R - 4, z - 8, z + 8), 1.2, 2), M['gun']))
    for sgn in (1, -1):
        # side cage bars and perforated mesh plates (top and bottom windows), like the ref
        for zz in (Z(345), Z(505)):
            m = box('mesh', X(860), X(668), *yy(sgn, R - 6, R - 3), zz - 22, zz + 22)
            cut(m, *[cyl('c', (X(676 + 10 * i), zz + dz), 2.6, *yy(sgn, R - 8, R - 1), 'Y', 8) for i in range(19) for dz in (-12, 0, 12)])
            parts.append(mat(bevel(m, 0.6, 1), M['gun']))
        parts.append(mat(bevel(box('vb', X(780), X(762), *yy(sgn, R - 6, R - 2), Z(600), Z(256)), 0.6, 2), M['dark']))
    return parts

def build_handle():
    hz = Z(415)
    parts = [mat(bevel(prism('Handle', smooth(PP([(668, 388), (930, 388), (936, 416), (930, 444), (668, 444), (662, 416)]), 2), 'Y', RCH + 40, RCH + 70), 3.0, 3), M['olive'])]
    for px in (700, 900):
        parts.append(mat(bevel(box('post', X(px) - 8, X(px) + 8, RCH + 30, RCH + 42, hz - 9, hz + 9), 1.0, 2), M['gun']))
    for i in range(6):
        parts.append(mat(bevel(box('rib', X(860 - 25 * i) - 4, X(860 - 25 * i) + 4, RCH + 69, RCH + 72, hz - 14, hz + 14), 1.0, 2), M['rubber']))
    return join('Handle', parts)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trusted_detail.py'), encoding='utf8').read(), globals())

def build_all():
    base_materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Brake'] = build_brake(); O['Receiver'] = build_receiver(); log('upper')
    O['Frame'] = build_frame(); O['Stock'] = build_stock(); log('lower')
    O['Drum'] = build_drum(); log('drum')
    O['Receiver'] = join('Receiver', [O['Receiver']] + build_cage())
    O['Handle'] = build_handle()
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(920, 452), (926, 470), (922, 488), (930, 494), (940, 484), (936, 466), (932, 452)]), 2), 'Y', -3.4, 3.4), 0.9, 3), M['dark'])
    sp, lens, dot = holo(X(1000), Z(210), 1.85)
    O['Sight'] = join('Sight', sp); O['OpticLens'] = lens; O['OpticDot'] = dot
    O['Grenade'] = join('Grenade', [mat(lathe('gb', [(0, 0), (0, 20), (8, 20), (8, 19), (40, 19), (40, 0)], 28), M['brass']),
                                    mat(lathe('gh', [(39, 0), (39, 19.5), (60, 18), (80, 12), (92, 4), (94, 0)], 28), M['olive2']),
                                    mat(lathe('gr', [(52, 0), (52, 18.8), (56, 18.8), (56, 0)], 28), M['yellow'])])
    O['Grenade'].location = Vector((60, -90, -190))
    O['OpticLed1'] = mat(bevel(box('l1', X(1002) + 1, X(990), HW + 1.0, HW + 1.8, Z(298), Z(286)), 0.3, 1), M['led'])
    O['OpticLed2'] = mat(bevel(box('l2', X(1030) + 1, X(1016), HW + 1.0, HW + 1.8, Z(298), Z(286)), 0.3, 1), M['led'])
    yS = HW + 1.05
    lg = strip_mesh([gear((0, 0), 11, 9, 7.5, 10), gear((0, 0), 4, 3, 1.5, 6)])
    d = [place(lg, lambda u, v: (X(1068) - u, yS, Z(272) + v)),
         place(text_mesh('CITY ARMORY', 40), lambda u, v: (X(1048) - u, yS, Z(300) + v)),
         place(text_mesh('MODEL 2-88 MI', 44), lambda u, v: (X(1150) - u, yS, Z(266) + v)),
         place(text_mesh('ALL-TRUSTED', 46), lambda u, v: (X(1100) - u, yS, Z(244) + v))]
    O['Decal_Receiver'] = join('Decal_Receiver', d)
    tri = strip_mesh([([(0, 0), (12, 0), (6, 10.4)], [(6, 3.5)] * 3)])
    O['Decal_Shroud'] = join('Decal_Shroud', [place(text_mesh('SN. CF-AS 47834', 58), lambda u, v: (X(330) - u, HW + 1.05, Z(258) + v)),
                                              mat(place(tri, lambda u, v: (X(470) - u, HW + 1.05, Z(282) + v)), M['yellow'])])
    return finish(O, 'AllTrusted', dict(OpticLens='Sight', OpticDot='Sight', OpticLed1='Receiver', OpticLed2='Receiver', Decal_Receiver='Receiver', Decal_Shroud='Shroud'),
                  {'Trigger': P3(928, 452), 'Drum': Vector((0, 0, DZ)), 'Handle': P3(800, 416)})

def POST(O):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conform.py'), encoding='utf8').read(), globals())
    (lambda *a, **k: None)(O, GID, 'frame', (-60, 405, -210, -45), 'Frame', bev=3.0, log=log)
    (lambda *a, **k: None)(O, GID, [('stock', (-268, -60, -200, 72), ['Stock']),
                     ('upper', (-60, 600, -48, 112), ['Receiver', 'Shroud', 'Brake', 'Decal_Receiver', 'Decal_Shroud', 'Handle'])], log=log)
run(build_all, 'trusted')
