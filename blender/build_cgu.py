# "MODEL: C-GUTIL" coil SMG with underslung battery pack (series 3, #7). Ref: refs/series3/08.jpg (3/4 view -> profile designed in mm).
# Units: px = mm, py = -z, bore z = 0. Rounded build: superellipse lofts + crowned rshell parts.
# Run: blender -b --python build_cgu.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'cgu', 'assets_cu', 'cgu.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.46, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.3, 1.6, 0.45), C0), 'side': (rel(0.0, 2.4, 0.0), C0), 'rear': (rel(-1.2, 1.5, 0.55), C0),
         'right': (rel(1.3, -1.9, 0.4), C0), 'detail': (rel(0.3, 0.7, 0.12), (-0.5, 0, -0.1))}
GROUPS = {'upper': ['Body', 'Coil', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock'], 'attach': ['Battery', 'Trigger', 'Muzzle', 'Rail']}
HW = 30.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
from math import atan2

def materials():
    base_materials()
    M['od'] = worn('cgu_od', '#4f5440', '#434835', metal=0.4, rough=0.48, wear='#a5a59b', edge=2.4, patch=0.9, scratch=1.0, dirt=1.0, pits=0.3, seed=81)
    M['od2'] = worn('cgu_od2', '#5b604b', '#4d523f', metal=0.35, rough=0.5, wear='#acaba2', edge=2.2, patch=0.8, scratch=0.9, dirt=0.9, seed=83)
    M['tan'] = worn('cgu_tan', '#8c7650', '#76623f', rough=0.85, wear='#a89470', wear_metal=0.0, edge=0.8, patch=0.5, scratch=0.3, dirt=1.0, grain=0.3, seed=85)
    M['green'] = simple('GREENLED', '#40ff60', rough=0.4, emit='#30ff50')
    M['orange'] = simple('ORANGELED', '#ff8a20', rough=0.4, emit='#ff7010')
    M['blue'] = simple('BLUELED', '#40a0ff', rough=0.4, emit='#3090ff')
    M['cyan'] = simple('CYANSTRIP', '#60e8f0', rough=0.4, emit='#40e0f0')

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

def build_muzzle():
    parts = []
    for (x0, x1) in ((0, 20), (98, 112)):          # end rings of the open cage
        r = lathe('mr', [(X(x0), 0), (X(x0), 29), (X(x1), 29), (X(x1), 0)], 40); cut(r, cyl('c', (0, 0), 20, X(x1 + 5), X(x0 - 5), 'X', 32))
        parts.append(mat(bevel(r, 1.2, 2), M['copper']))
    for k in range(4):                              # four cage bars, coil visible between them
        a = k * pi / 2
        bar = box('bar', X(98), X(20), -5, 5, 21, 29)
        for v in bar.data.vertices:
            y, z = v.co.y, v.co.z; v.co.y, v.co.z = y * cos(a) - z * sin(a), y * sin(a) + z * cos(a)
        parts.append(mat(bevel(bar, 1.0, 2), M['copper']))
    parts.append(mat(helix(X(104), X(18), 17, 5, 3.2), M['copper']))
    parts.append(mat(lathe('core', [(X(10), 0), (X(10), 9), (X(112), 9), (X(112), 0)], 24), M['dark']))
    parts.append(mat(lathe('ring', [(X(112), 0), (X(112), 31), (X(126), 31), (X(126), 0)], 40), M['gun']))
    return join('Muzzle', parts)

def build_body():
    b = plof('Body', [(126, -48), (140, -56), (540, -56), (556, -48)], [(126, 40), (140, 46), (540, 46), (556, 40)], [(126, HW - 3), (150, HW), (556, HW)], 126, 556, 30, 40, 0.42)
    for sgn in (1, -1):
        kgroove(b, [(140, 34), (545, 34)], sgn, HW, 1.6, 1.0)
        kgroove(b, [(450, -50), (450, 40)], sgn, HW, 1.4, 0.9)
    parts = [mat(bevel(b, 2.0, 3), M['od'])]
    for sgn in (1, -1):
        for k in range(4):     # ribbed vent blocks
            x0 = 160 + k * 66
            vb = rshell('vent', smooth(PP([(x0, -40), (x0 + 54, -40), (x0 + 54, 26), (x0, 26)]), 1), 'Y', *yy(sgn, HW - 1, HW + 6), R=2.4, K=3)
            parts.append(mat(vb, M['dark']))
            for j in range(7): parts.append(mat(box('vr', X(x0 + 50), X(x0 + 4), *yy(sgn, HW + 6, HW + 8), Z(-34 + j * 9 + 4), Z(-34 + j * 9)), M['dark']))
        parts.append(kplate([(460, -50), (545, -50), (545, 28), (470, 28)], sgn, HW - 0.3, 1.6, M['od2'], ch=8))
        parts.append(mat(bevel(cyl('knob', P(500, 12), 10, *yy(sgn, HW + 1, HW + 5), 'Y', 24), 0.8, 2), M['dark']))
        parts.append(mat(rshell('btn', smooth(PP([(470, -40), (520, -40), (520, -22), (470, -22)]), 1), 'Y', *yy(sgn, HW + 1, HW + 4), R=1.6, K=3), M['dark']))
        parts.append(mat(box('strip', X(540), X(490), *yy(sgn, HW + 1.4, HW + 2.4), Z(-14), Z(-20)), M['cyan']))
        for cc in ((150, -44), (150, 28), (445, -44), (445, 28), (535, -44)):
            parts.append(kpin(cc, sgn, HW + 0.2, 2.6, M['steel']))
    return join('Body', parts)

def build_rail():
    parts = [mat(bevel(box('rl', X(780), X(120), -12, 12, Z(-80), Z(-90)), 0.6, 1), M['dark'])]
    for k in range(int((780 - 128) / 13)):
        x = 128 + k * 13; parts.append(mat(box('rt', X(x + 7), X(x), -12, 12, Z(-90), Z(-96)), M['dark']))
    for sgn in (1, -1):     # raised top frame side bars
        parts.append(mat(bevel(box('tf', X(560), X(130), *yy(sgn, 14, 22), Z(-64), Z(-76)), 1.2, 2), M['od']))
    for x in (150, 300, 450, 600, 740):     # posts
        parts.append(mat(bevel(box('po', X(x + 10), X(x - 10), -8, 8, Z(-56), Z(-80)), 0.8, 1), M['dark']))
    parts.append(mat(lathe('rod', [(X(150), 0), (X(150), 6), (X(560), 6), (X(560), 0)], 16, (0, Z(-68))), M['steel']))
    return join('Rail', parts)

def build_coil():
    """exposed rear coil section with mesh guards"""
    parts = [mat(helix(X(690), X(565), 24, 12, 3.4, Z(-20), 0, 360), M['copper'])]
    parts.append(mat(lathe('cc', [(X(560), 0), (X(560), 15), (X(700), 15), (X(700), 0)], 24, (0, Z(-20))), M['dark']))
    for x0 in (560, 620):
        g = lathe('guard', [(X(x0), 0), (X(x0), 30), (X(x0 + 50), 30), (X(x0 + 50), 0)], 32, (0, Z(-20)))
        cut(g, cyl('c', (0, Z(-20)), 28, X(x0 + 60), X(x0 - 10), 'X', 32))
        parts.append(mat(g, M['steel']))
    for x in (556, 700):
        parts.append(mat(bevel(box('fr', X(x + 8), X(x - 8), -HW, HW, Z(-56), Z(40)), 1.2, 2), M['od']))
    return join('Coil', parts)

def build_lower():
    out = smooth([(*P(x, y), f) for x, y, f in [(120, 46, 1), (700, 46, 1), (700, 90, 0), (560, 90, 0), (520, 196, 1), (430, 200, 1), (450, 92, 0), (140, 84, 0), (100, 70, 1)]], 1)
    l = rshell('Lower', out, 'Y', -HW + 3, HW - 3, R=6.0, crown=2.0, K=6)
    parts = [mat(l, M['od'])]
    for sgn in (1, -1):
        kgroove(parts[0], [(150, 66), (450, 70)], sgn, HW - 3 + 2.0, 1.4, 1.0)
        parts.append(mat(rshell('fstub', smooth(PP([(40, 62), (150, 62), (150, 94), (40, 94)]), 1), 'Y', *yy(sgn, 4, 22), R=4, K=3), M['dark']))
    g = prism('guard', smooth(PP([(560, 90), (566, 128), (640, 132), (690, 92)]), 1), 'Y', -6, 6)
    cut(g, prism('c', PP([(574, 92), (580, 120), (640, 122), (674, 92)]), 'Y', -8, 8)); parts.append(mat(bevel(g, 1.2, 2), M['dark']))
    return join('Lower', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(670, 60), (752, 60), (776, 200), (748, 218), (706, 210), (690, 120)]), 2), 'Y', -17, 17)
    parts = [mat(bevel(g, 5.0, 4), M['dark'])]
    w = prism('wrap', smooth(PP([(686, 106), (754, 108), (768, 188), (716, 196)]), 2), 'Y', -18.4, 18.4)
    parts.append(mat(bevel(w, 4.0, 4), M['tan']))
    for j in range(6):
        for sgn in (1, -1):
            parts.append(mat(box('dia', X(758 - j * 1), X(700 + j * 3), *yy(sgn, 18.6, 19.4), Z(112 + j * 14), Z(110 + j * 14)), M['tan']))
    return join('Grip', parts)

def build_stock():
    parts = [mat(lathe('tube', [(X(700), 0), (X(700), 16), (X(880), 16), (X(880), 0)], 32, (0, Z(-30))), M['gun'])]
    parts.append(mat(lathe('tube2', [(X(700), 0), (X(700), 8), (X(880), 8), (X(880), 0)], 20, (0, Z(20))), M['steel']))
    b = rshell('Stock', smooth(PP([(860, -70), (910, -70), (925, -60), (930, 60), (905, 70), (870, 66), (860, 20)]), 1), 'Y', -HW + 4, HW - 4, R=5, crown=1.5, K=5)
    parts.append(mat(b, M['od']))
    parts.append(mat(bevel(box('pad', X(940), X(928), -HW + 6, HW - 6, Z(-64), Z(64)), 1.4, 2), M['rubber']))
    return join('Stock', parts)

def build_battery():
    out = smooth([(*P(x, y), f) for x, y, f in [(340, 200, 1), (660, 200, 1), (670, 230, 0), (670, 320, 1), (350, 324, 1), (340, 300, 0)]], 1)
    b = rshell('Battery', out, 'Y', -HW - 4, HW + 4, R=6, crown=1.5, K=5)
    parts = [mat(b, M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(500, 212), (660, 212), (660, 310), (500, 310)], sgn, HW + 4 - 0.3, 6.0, M['od2'], ch=8))
        parts.append(kplate([(540, 256), (650, 256), (650, 284), (540, 284)], sgn, HW + 9.7, 0.8, M['steel'], ch=2))
        for k, (col, z) in enumerate(((M['green'], 228), (M['green'], 240), (M['orange'], 228))):
            parts.append(mat(box('led', X(516), X(508), *yy(sgn, HW + 9.7, HW + 11), Z(z + 6), Z(z)), col))
        for k in range(3):
            parts.append(mat(lathe('cap', [(0, 0), (0, 15), (6, 15), (6, 13), (12, 13), (12, 15), (18, 15), (18, 13), (24, 13), (24, 15), (32, 15), (40, 12), (40, 0)], 24), M['od2']))
            for v in parts[-1].data.vertices:
                v.co.x, v.co.y, v.co.z = X(670) - v.co.x - 0, v.co.y + sgn * (HW - 10), Z(262 + k * 30) + v.co.z
        parts.append(mat(box('bled', X(370), X(360), *yy(sgn, HW + 4, HW + 5.4), Z(290), Z(282)), M['blue']))
        for cc in ((355, 210), (355, 314), (490, 210)): parts.append(kpin(cc, sgn, HW + 4.2, 2.6, M['steel']))
    for k in range(2):     # braided cables from the pack up into the body
        pts = [P(460, 214), P(486, 240 + k * 12), P(510, 260 + k * 10)]
        for a, c in zip(pts, pts[1:]):
            L = ((c[0] - a[0]) ** 2 + (c[1] - a[1]) ** 2) ** 0.5; cx, cz = (a[0] + c[0]) / 2, (a[1] + c[1]) / 2
            o = cyl('cb', (HW + 8 + k * 6, cz), 3.6, cx - L / 2, cx + L / 2, 'X', 10); ang = atan2(c[1] - a[1], c[0] - a[0])
            for v in o.data.vertices:
                x, z = v.co.x - cx, v.co.z - cz; v.co.x, v.co.z = cx + x * cos(ang) - z * sin(ang), cz + x * sin(ang) + z * cos(ang)
            parts.append(mat(o, M['hose']))
    return join('Battery', parts)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = build_body(); O['Rail'] = build_rail(); O['Coil'] = build_coil(); log('upper')
    O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Battery'] = build_battery(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(596, 92), (608, 92), (614, 106), (606, 120), (600, 118), (604, 106)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    lg = lambda: strip_mesh([gear((0, 0), 16, 13, 10, 12), gear((0, 0), 6, 4.6, 3.2, 8)])
    d = (both('MODEL: C-GUTIL', 60, 210, 78, HW - 3 + 2.15) + both('MASS-PRODUCED UNIT', 54, 420, 112, HW - 3 + 2.15)
         + both('SN: GX-6784-8', 60, 595, 240, HW + 10.0) + both('CAUTION: EXCESSIVE VOLTAGE', 76, 590, 296, HW + 10.0)
         + [place(lg(), lambda u, v: (X(530) - u, HW + 1.75, Z(-30) + v)), place(lg(), lambda u, v: (X(530) + u, -HW - 1.75, Z(-30) + v))])
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'CGutil', dict(Decals='Body'), {'Trigger': P3(600, 92), 'Battery': P3(500, 200)})

run(build_all, 'cgu')
