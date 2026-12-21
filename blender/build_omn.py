# "OMNIS FOUNDRY" compact SMG with exposed gear/spring works, "07" (series 3, #9). Ref: refs/series3/10.jpg (3/4 view -> profile designed in mm).
# Units: px = mm, py = -z, bore z = 0. Rounded build: superellipse lofts, swelled grips, crowned stock.
# Run: blender -b --python build_omn.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'omn', 'assets_om', 'omn.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.4, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.55, 1.25, 0.45), C0), 'side': (rel(0.0, 2.25, 0.0), C0), 'rear': (rel(-1.1, 1.4, 0.5), C0),
         'right': (rel(1.2, -1.8, 0.38), C0), 'detail': (rel(0.25, 0.6, 0.1), (-0.37, 0, -0.01))}
GROUPS = {'upper': ['Receiver', 'Front', 'Rail', 'Decals'], 'lower': ['Grip', 'Fore', 'Stock'], 'attach': ['Mag', 'Trigger', 'Optic', 'Muzzle', 'Works']}
HW = 24.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['od'] = worn('omn_od', '#585a44', '#4a4c38', metal=0.4, rough=0.48, wear='#a8a79e', edge=2.4, patch=0.9, scratch=1.0, dirt=1.0, pits=0.3, seed=101)
    M['od2'] = worn('omn_od2', '#62644d', '#535540', metal=0.35, rough=0.5, wear='#b0afa6', edge=2.2, patch=0.8, scratch=0.9, dirt=0.9, seed=103)
    M['tan'] = worn('omn_tan', '#8a7354', '#735f44', rough=0.8, wear='#a89474', wear_metal=0.0, edge=0.9, patch=0.5, scratch=0.4, dirt=1.0, grain=0.3, seed=105)
    M['spring'] = worn('omn_spring', '#7a2620', '#5a1a16', metal=0.7, rough=0.35, wear='#c07060', edge=1.0, patch=0.4, scratch=0.4, dirt=0.6, seed=107)
    M['orange'] = simple('ORANGELED', '#ff9a20', rough=0.4, emit='#ff8010')

def helix(x0, x1, r, turns, rw, z0=0.0, y0=0.0, n=200):
    """copper coil swept along X"""
    bm = bmesh.new(); rings = []
    for i in range(n + 1):
        t = i / n; a = 2 * pi * turns * t
        c = Vector((x0 + (x1 - x0) * t, y0 + r * cos(a), z0 + r * sin(a)))
        tan = Vector(((x1 - x0) / n, -r * sin(a) * 2 * pi * turns / n, r * cos(a) * 2 * pi * turns / n)).normalized()
        nrm = Vector((0, cos(a), sin(a))); bi = tan.cross(nrm)
        rings.append([bm.verts.new(c + rw * (nrm * cos(2 * pi * k / 8) + bi * sin(2 * pi * k / 8))) for k in range(8)])
    for a, b in zip(rings, rings[1:]):
        for k in range(8): bm.faces.new((a[k], a[(k + 1) % 8], b[(k + 1) % 8], b[k]))
    return mk('coil', bm)

def swell(ob, cpx, cpy, rx, rz, lo=0.8, amp=0.32):
    """palm swell: fatten the middle of a side-extruded grip, thin its ends"""
    cx, cz = P(cpx, cpy)
    for v in ob.data.vertices:
        d = ((v.co.x - cx) ** 2 / rx ** 2 + (v.co.z - cz) ** 2 / rz ** 2) ** 0.5
        v.co.y *= lo + amp * max(0.0, 1 - d)
    return ob

def spin(ob, a, cz=0.0):
    for v in ob.data.vertices:
        y, z = v.co.y, v.co.z - cz
        v.co.y, v.co.z = y * cos(a) - z * sin(a), cz + y * sin(a) + z * cos(a)
    return ob

def build_muzzle():
    m = lathe('Muzzle', [(X(-2), 0), (X(-2), 13), (X(2), 15.5), (X(52), 15.5), (X(56), 12), (X(70), 9), (X(70), 0)], 40)
    cut(m, cyl('c', (0, 0), 6.5, X(80), X(-10), 'X', 24))
    for k in range(4):           # angled ports all round
        a = k * pi / 2 + pi / 4
        for j in range(3):
            c = box('pt', X(14 + j * 13 + 7), X(14 + j * 13), -3, 3, 8, 22); spin(c, a); cut(m, c)
    return mat(bevel(m, 0.8, 2), M['dark'])

def build_front():
    f = plof('Front', [(60, -36), (75, -42), (150, -42)], [(60, 30), (90, 58), (150, 60)], [(60, HW - 4), (150, HW - 1)], 60, 150, 12, 32, 0.45)
    cut(f, cyl('c', (0, 0), 9, X(160), X(50), 'X', 24))
    parts = [mat(bevel(f, 1.6, 3), M['rust'])]
    parts.append(mat(lathe('bt', [(X(56), 0), (X(56), 11), (X(64), 11), (X(64), 0)], 32), M['gun']))
    parts.append(mat(bevel(prism('fs', PP([(70, -42), (76, -68), (100, -68), (104, -42)]), 'Y', -9, 9), 0.8, 2), M['rust']))
    parts.append(mat(cyl('fsh', P(88, -58), 4, -10, 10, 'Y', 16), M['dark']))
    for sgn in (1, -1):
        kgroove(parts[0], [(100, -30), (100, 58)], sgn, HW - 1, 1.4, 0.9)
        for cc in ((80, 40), (125, 40), (125, -28)): parts.append(kpin(cc, sgn, HW - 1.2, 2.6, M['dark']))
    loop = lathe('sl', [(X(98), 6), (X(98), 9), (X(104), 9), (X(104), 6)], 24, (0, Z(76)))     # sling ring
    parts.append(mat(spin(loop, pi / 2, Z(76)), M['dark']))
    parts.append(mat(bevel(box('slm', X(112), X(92), -4, 4, Z(68), Z(58)), 0.6, 2), M['dark']))
    return join('Front', parts)

def build_receiver():
    r = plof('Receiver', [(150, -38), (500, -38), (520, -30), (528, -20)], [(150, 46), (290, 48), (528, 46)], [(150, HW - 1), (190, HW), (528, HW)], 150, 528, 40, 36, 0.5)
    cut(r, box('c', X(445), X(300), -40, 40, Z(6), Z(-30)))                                # exposed works window
    for sgn in (1, -1):
        for pts in ([(176, -30), (244, -30), (272, -4), (184, -4)], [(250, -26), (292, -26), (292, -10), (270, -10)],
                    [(200, 4), (260, 4), (282, 22), (206, 22)]):
            cut(r, prism('c', smooth(PP(pts), 1), 'Y', *yy(sgn, HW - 7, HW + 5)))          # stepped pockets
        kgroove(r, [(150, 10), (300, 10)], sgn, HW, 1.4, 0.9)
        kgroove(r, [(445, 10), (528, 10)], sgn, HW, 1.4, 0.9)
        kgroove(r, [(300, 30), (380, 30)], sgn, HW, 1.4, 0.9)
    parts = [mat(bevel(r, 2.0, 3), M['od'])]
    parts.append(mat(box('core', X(445), X(300), -1.5, 1.5, Z(6), Z(-30)), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(160, -30), (296, -30), (296, 30), (160, 30)], sgn, HW - 2.8, 0.8, M['od2'], ch=6))
        parts.append(kplate([(450, -30), (520, -28), (520, 2), (450, 2)], sgn, HW - 0.3, 1.2, M['od2'], ch=5))
        for k in range(2): parts.append(mat(bevel(box('ch', X(468 + k * 9), X(463 + k * 9), *yy(sgn, HW + 0.8, HW + 2), Z(-12), Z(-26)), 0.3, 1), M['dark']))
        parts.append(mat(rshell('sel', smooth(PP([(400, 18), (420, 6), (428, 12), (410, 26)]), 1), 'Y', *yy(sgn, HW, HW + 3), R=1.0, K=3), M['dark']))
        parts.append(mat(bevel(box('bolt', X(500), X(470), *yy(sgn, HW, HW + 4), Z(16), Z(8)), 0.8, 2), M['dark']))
        for cc in ((170, 38), (290, 38), (455, 38), (515, 38), (300, -34), (445, -34)): parts.append(kpin(cc, sgn, HW + 0.1, 2.2, M['dark']))
    return join('Receiver', parts)

def build_works():
    """gears + red recoil spring in the exposed window"""
    parts = [mat(helix(X(440), X(355), 13, 9, 2.4, 12, 0, 360), M['spring'])]
    parts.append(mat(lathe('guide', [(X(442), 0), (X(442), 5), (X(352), 5), (X(352), 0)], 16, (0, 12)), M['steel']))
    for gx in (316, 340):
        g = [lathe('gd', [(X(gx + 9), 0), (X(gx + 9), 13), (X(gx - 9), 13), (X(gx - 9), 0)], 32, (0, 12))]
        for t in range(16):
            tt = box('tt', X(gx + 8), X(gx - 8), -2.2, 2.2, 12 + 12, 12 + 17.5); spin(tt, 2 * pi * t / 16, 12); g.append(tt)
        parts.append(mat(bevel(join('gear', g), 0.4, 1), M['steel']))
    return join('Works', parts)

def build_rail():
    parts = [mat(bevel(box('rl', X(505), X(165), -11, 11, Z(-38), Z(-46)), 0.6, 1), M['dark'])]
    for k in range(int((500 - 172) / 14)):
        x = 172 + k * 14; parts.append(mat(bevel(box('rt', X(x + 8), X(x), -11, 11, Z(-46), Z(-52)), 0.4, 1), M['dark']))
    return join('Rail', parts)

def build_optic():
    o = plof('Optic', [(300, -84), (318, -92), (372, -92), (380, -84)], [(300, -52), (380, -52)], [(300, 16), (380, 18)], 300, 380, 12, 32, 0.5)
    cut(o, box('c', X(386), X(294), -12, 12, Z(-58), Z(-84)))           # hood window
    parts = [mat(bevel(o, 1.4, 3), M['od'])]
    globals()['_VLENS'] = mat(cyl('lens', (0, Z(-71)), 12, X(306), X(304), 'X', 4), M['glass'])
    parts.append(mat(bevel(box('base', X(384), X(296), -14, 14, Z(-46), Z(-53)), 0.8, 2), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(rshell('bt', smooth(PP([(345, -66), (372, -66), (372, -56), (345, -56)]), 1), 'Y', *yy(sgn, 17, 20), R=1.0, K=3), M['dark']))
        parts.append(mat(bevel(cyl('kn', P(330, -62), 4, *yy(sgn, 17, 21), 'Y', 16), 0.5, 1), M['dark']))
    parts.append(mat(cyl('dot', (0, Z(-72)), 1.2, X(341), X(339), 'X', 8), M['cyan']))
    return join('Optic', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(372, 44), (462, 44), (474, 110), (466, 220), (386, 222), (378, 130), (366, 80)]), 2), 'Y', -21, 21)
    swell(g, 420, 140, 55, 90)
    parts = [mat(bevel(g, 5.0, 4), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(392, 150), (452, 150), (452, 205), (394, 205)], sgn, 18.2, 1.0, M['od2'], ch=5))
        parts.append(mat(box('scr', X(426), X(410), *yy(sgn, 19.3, 19.8), Z(184), Z(172)), M['dark']))
        parts.append(kpin((440, 178), sgn, 19.2, 2.2, M['dark']))
    gd = prism('guard', smooth(PP([(296, 44), (300, 92), (326, 106), (372, 100), (378, 44)]), 1), 'Y', -6, 6)
    cut(gd, prism('c', smooth(PP([(312, 44), (316, 84), (334, 94), (366, 88), (368, 44)]), 1), 'Y', -9, 9))
    parts.append(mat(bevel(gd, 1.8, 3), M['od']))
    return join('Grip', parts)

def build_mag():
    m = box('Mag', X(448), X(398), -12, 12, Z(390), Z(218))
    for sgn in (1, -1):
        for x in (408, 428):
            cut(m, box('c', X(x + 12), X(x), *yy(sgn, 10.5, 14), Z(380), Z(250)))
    parts = [mat(bevel(m, 1.6, 3), M['poly'])]
    parts.append(mat(bevel(box('bp', X(452), X(392), -14, 14, Z(400), Z(388)), 1.6, 3), M['dark']))
    return join('Mag', parts)

def build_fore():
    f = prism('Fore', smooth(PP([(180, 46), (250, 46), (252, 80), (210, 206), (180, 214), (166, 196), (190, 90)]), 2), 'Y', -18, 18)
    swell(f, 205, 130, 40, 80, 0.85, 0.25)
    parts = [mat(bevel(f, 4.5, 4), M['tan'])]
    for k in range(4):
        for sgn in (1, -1):
            cut(parts[0], prism('c', smooth(PP([(196 - k * 6, 112 + k * 18), (226 - k * 8, 104 + k * 18), (224 - k * 8, 110 + k * 18), (196 - k * 6, 118 + k * 18)]), 1), 'Y', *yy(sgn, 14, 22)))
    for sgn in (1, -1): parts.append(kpin((196, 196), sgn, 15.0, 3.2, M['dark']))
    return join('Fore', parts)

def build_stock():
    parts = [mat(lathe('rod', [(X(520), 0), (X(520), 7), (X(660), 7), (X(660), 0)], 20, (0, Z(-6))), M['dark'])]
    s = rshell('Stock', smooth(PP([(640, -52, ), (720, -60), (764, -66), (782, -58), (784, 120), (770, 132), (742, 130), (726, 60), (690, 20), (646, 16)]), 2),
               'Y', -18, 18, R=4.0, crown=3.0, K=4)
    cut(s, prism('c', smooth(PP([(706, 2), (740, -30), (762, -30), (764, 70), (748, 72)]), 1), 'Y', -30, 30))
    parts.append(mat(s, M['od']))
    parts.append(mat(bevel(box('butt', X(796), X(782), -16, 16, Z(126), Z(-62)), 2.0, 3), M['rubber']))
    for sgn in (1, -1): parts.append(mat(rshell('lev', smooth(PP([(668, -40), (700, -48), (706, -34), (676, -28)]), 1), 'Y', *yy(sgn, 17, 21), R=1.2, K=3), M['dark']))
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Front'] = build_front(); O['Receiver'] = build_receiver(); O['Works'] = build_works()
    O['Rail'] = build_rail(); O['Optic'] = build_optic(); O['OpticLens'] = _VLENS; log('upper')
    O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Fore'] = build_fore(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(340, 46), (352, 46), (360, 64), (352, 84), (344, 82), (348, 64)]), 1), 'Y', -2.8, 2.8), 0.6, 2), M['dark'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    def badge():
        sh = [(-7, 6), (7, 6), (7, -3), (0, -9), (-7, -3)]
        return strip_mesh([(sh, [(0.8 * x, 0.8 * y) for x, y in sh])])
    yG = 18.2 + 1.0 + 0.15
    d = both('SN: OX-987654', 40, 230, 36) + both('OMNIS', 26, 420, 116, 21.2) + both('FOUNDRY', 26, 420, 126, 21.2)
    d += both('SN: OX-987654', 28, 422, 214, 20.4)
    d += [place(badge(), lambda u, v: (X(490) - u, HW + 1.35, Z(-8) + v)), place(badge(), lambda u, v: (X(490) + u, -HW - 1.35, Z(-8) + v))]
    d += both('07', 8, 490, -7, HW + 1.4)
    d += [place(strip_mesh([gear((0, 0), 9, 7.5, 5, 10)]), lambda u, v: (X(420) - u, 21.2, Z(96) + v)),
          place(strip_mesh([gear((0, 0), 9, 7.5, 5, 10)]), lambda u, v: (X(420) + u, -21.2, Z(96) + v))]
    for sgn in (1, -1):
        d.append(place(badge(), lambda u, v, s=sgn: (X(206) - s * u, s * 16.0, Z(170) + v)))
    O['Decals'] = mat(join('Decals', d), M['decal'])
    scr = []
    for sgn in (1, -1):
        scr.append(mat(box('scrn', X(412), X(398), *yy(sgn, yG - 0.1, yG + 0.3), Z(204), Z(194)), M['dark']))
        scr.append(mat(place(text_mesh('29', 9), lambda u, v, s=sgn: (X(405) - s * u, s * (yG + 0.45), Z(199) + v)), M['orange']))
    O['Grip'] = join('Grip', [O['Grip']] + scr)
    return finish(O, 'OmnisFoundry07', dict(Decals='Receiver'),
                  {'Trigger': P3(346, 46), 'Mag': P3(423, 218), 'Stock': P3(520, -6)})

run(build_all, 'omn')
