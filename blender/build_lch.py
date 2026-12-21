# Tan shoulder launcher with caged muzzle, sight box and thumbhole stock (series 3, #14). Ref: refs/series3/15.jpg (3/4 view -> profile designed in mm).
# Units: px = mm, py = -z, tube axis z = 0. Rounded build: superellipse lofts, lathe tubes, crowned stock, swelled grips.
# Run: blender -b --python build_lch.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'lch', 'assets_lc', 'lch.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])
_f = open(os.path.join(_here, 'build_fam.py'), encoding='utf8').read()
exec(_f[_f.index('def sweep_pts('):_f.index('def fin(')])

from math import atan2
PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.63, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.9, 1.75, 0.6), C0), 'side': (rel(0.0, 3.3, 0.0), C0), 'rear': (rel(-1.8, 2.0, 0.7), C0),
         'right': (rel(1.9, -2.5, 0.55), C0), 'detail': (rel(0.35, 0.95, 0.18), (-0.55, 0, -0.04))}
GROUPS = {'upper': ['Tube', 'Cage', 'Decals'], 'lower': ['Body', 'Stock', 'Grip'], 'attach': ['Sight', 'Fore', 'Module', 'Trigger']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['tan'] = worn('lch_tan', '#8c7c5c', '#77694c', metal=0.3, rough=0.55, wear='#b8ad96', edge=2.4, patch=1.0, scratch=1.0, dirt=1.3, pits=0.3, seed=151)
    M['tube'] = worn('lch_tube', '#8a8c8e', '#727476', metal=0.9, rough=0.42, wear='#b8babc', wear_rough=0.25, edge=2.2, patch=1.0, scratch=1.2, dirt=1.2, rust=0.3, pits=0.4, seed=153)
    M['or'] = worn('lch_or', '#c06a28', '#a0561e', metal=0.2, rough=0.5, wear='#e0a070', edge=1.0, patch=0.5, scratch=0.6, dirt=0.8, seed=155)
    M['lensg'] = simple('GREENLENS', '#1f5a30', metal=0.2, rough=0.05, emit='#0a3a18')

def build_tube():
    prof = [(X(60), 0), (X(60), 50), (X(70), 52), (X(250), 52), (X(256), 55), (X(300), 55), (X(306), 52), (X(380), 52), (X(386), 56), (X(430), 56),
            (X(436), 52), (X(560), 52), (X(566), 56), (X(820), 56), (X(840), 46), (X(850), 42), (X(850), 0)]
    parts = [mat(lathe('Tube', prof, 64), M['tube'])]
    cut(parts[0], cyl('c', (0, 0), 42, X(80), X(40), 'X', 48))
    for sgn in (1, -1):
        cut(parts[0], prism('c', stadium(X(230), 0, 48, 16), 'Y', *yy(sgn, 30, 70)))
    rear = lathe('rear', [(X(840), 0), (X(840), 40), (X(1240), 40), (X(1240), 0)], 8)
    for v in rear.data.vertices:                          # octagon flats face the sides
        y, z = v.co.y, v.co.z; a = pi / 8
        v.co.y, v.co.z = y * cos(a) - z * sin(a), y * sin(a) + z * cos(a)
    for sgn in (1, -1):
        for k in range(4):
            for j in (-1, 1):
                ch = prism('c', PP([(880 + k * 18, j * 14), (892 + k * 18, j * 14), (902 + k * 18, j * 4), (890 + k * 18, j * 4)]), 'Y', *yy(sgn, 20, 60))
                cut(rear, ch)
    parts.append(mat(bevel(rear, 1.2, 2), M['tube']))
    parts.append(mat(lathe('cap', [(X(1236), 30), (X(1236), 46), (X(1272), 46), (X(1276), 42), (X(1276), 30)], 40), M['tube']))
    for x in (850, 1100): parts.append(mat(lathe('band', [(X(x), 0), (X(x), 44), (X(x + 14), 44), (X(x + 14), 0)], 8), M['dark']))
    return join('Tube', parts)

def build_cage():
    parts = [mat(lathe('Cage', [(X(0), 50), (X(0), 64), (X(6), 66), (X(32), 66), (X(36), 62), (X(36), 50)], 64), M['tube'])]
    for a in range(8):                     # spokes from the ring into the inner tube
        t = 2 * pi * a / 8 + pi / 8
        parts.append(mat(sweep_pts([(X(20), 54 * cos(t), 54 * sin(t)), (X(60), 30 * cos(t), 30 * sin(t)), (X(110), 22 * cos(t), 22 * sin(t))], 4.0), M['tube']))
    parts.append(mat(lathe('core', [(X(100), 0), (X(100), 24), (X(240), 24), (X(240), 0)], 32), M['dark']))
    for sgn in (1, -1):                    # long rails top and bottom of the tube
        for z in (54, -54):
            parts.append(mat(bevel(box('rl', X(520), X(0), *yy(sgn, 54, 66), z - 5, z + 5), 1.2, 2), M['tube']))
    return join('Cage', parts)

def build_sight():
    s = plof('Sight', [(330, -132), (372, -136), (392, -170), (700, -174), (724, -150), (744, -124)], [(330, -54), (744, -54)], [(330, 32), (380, 38), (744, 36)], 330, 744, 30, 40, 0.5)
    for sgn in (1, -1): kgroove(s, [(400, -168), (400, -54)], sgn, 37, 1.6, 1.1); kgroove(s, [(392, -110), (744, -110)], sgn, 37, 1.6, 1.1)
    parts = [mat(bevel(s, 2.4, 3), M['tan'])]
    parts.append(mat(bevel(box('lid', X(690), X(420), -32, 32, Z(-174), Z(-184)), 2.0, 3), M['tan']))
    parts.append(mat(lathe('eye', [(X(310), 0), (X(310), 24), (X(360), 24), (X(360), 0)], 32, (0, Z(-110))), M['tube']))
    cut(parts[-1], cyl('c', (0, Z(-110)), 16, X(330), X(300), 'X', 24))
    parts.append(mat(bevel(prism('lug', PP([(300, -152), (334, -152), (334, -136), (300, -136)]), 'Y', -24, 24), 1.0, 2), M['tube']))
    cut(parts[-1], box('c', X(326), X(306), -18, 18, Z(-140), Z(-148)))
    for (zc, y0) in ((-100, 34), (-56, 46)):     # side binocular unit with green lenses
        parts.append(mat(lathe('bin', [(X(560), 0), (X(560), 16), (X(570), 18), (X(660), 18), (X(670), 15), (X(670), 0)], 32, (y0 + 18, Z(zc))), M['tube']))
        parts.append(mat(cyl('lns', (y0 + 18, Z(zc)), 12, X(562), X(558), 'X', 32), M['lensg']))
        for x in (590, 640): parts.append(mat(lathe('br', [(X(x), 0), (X(x), 20), (X(x + 10), 20), (X(x + 10), 0)], 32, (y0 + 18, Z(zc))), M['dark']))
    for k in range(3): parts.append(mat(bevel(box('vt', X(730), X(710), 34, 39, Z(-120 + k * 14), Z(-130 + k * 14)), 0.4, 1), M['dark']))
    return join('Sight', parts)

def build_module():
    m = plof('Module', [(490, 12), (620, 12)], [(490, 78), (620, 78)], 16, 490, 620, 10, 28, 0.5)
    for v in m.data.vertices: v.co.y += 66
    parts = [mat(bevel(m, 1.6, 3), M['tube'])]
    parts.append(mat(box('lbl', X(604), X(510), 81.6, 82.2, Z(62), Z(50)), M['or']))
    for k in range(4): parts.append(mat(bevel(box('ms', X(516 + k * 16 + 8), X(516 + k * 16), 78, 81.5, Z(36), Z(22)), 0.5, 1), M['dark']))
    parts.append(mat(sweep_pts([(X(610), 74, Z(40)), (X(680), 76, Z(70)), (X(740), 60, Z(56)), (X(780), 40, Z(64))], 2.6), M['rubber']))
    return join('Module', parts)

def build_body():
    b = plof('Body', [(210, 58), (900, 58)], [(210, 120), (240, 130), (540, 128), (700, 118), (900, 122)], [(210, 26), (260, 30), (900, 30)], 210, 900, 40, 36, 0.55)
    for sgn in (1, -1):
        kgroove(b, [(260, 94), (700, 94)], sgn, 30, 1.4, 0.9)
        for k in range(3): cut(b, prism('c', stadium(X(560 + k * 40), Z(110), 26, 8), 'Y', *yy(sgn, 26, 36)))
    parts = [mat(bevel(b, 2.6, 3), M['tan'])]
    parts.append(mat(bevel(box('rail', X(900), X(40), -32, 32, Z(60), Z(52)), 1.0, 2), M['tube']))
    for sgn in (1, -1):
        parts.append(mat(box('lbl', X(330), X(240), *yy(sgn, 30.3, 30.9), Z(82), Z(72)), M['or']))
        parts.append(mat(rshell('frm', smooth(PP([(700, 60), (900, 60), (900, 120), (860, 170), (760, 172), (720, 130)]), 2), 'Y', *yy(sgn, 26, 33), R=2.0, crown=1.0, K=4), M['tan']))
        for k in range(2):
            parts.append(mat(bevel(box('ob', X(880), X(836), *yy(sgn, 32.6, 34.6), Z(92 + k * 22), Z(80 + k * 22)), 0.6, 2), M['dark']))
            parts.append(mat(box('obo', X(876), X(840), *yy(sgn, 34.5, 35.0), Z(90 + k * 22), Z(82 + k * 22)), M['or']))
        for cc in ((230, 70), (520, 70), (880, 70)): parts.append(kpin(cc, sgn, 30.1, 2.8, M['dark']))
    return join('Body', parts)

def build_stock():
    s = rshell('Stock', smooth(PP([(890, 60), (1150, 46), (1212, 56), (1214, 190), (1196, 236), (1150, 254), (1118, 246), (1050, 150), (1000, 128), (900, 124)]), 3),
               'Y', -30, 30, R=6.0, crown=3.0, K=5)
    cut(s, prism('c', smooth(PP([(1010, 96), (1150, 84), (1160, 160), (1140, 208), (1068, 136)]), 4), 'Y', -50, 50))
    for sgn in (1, -1): cut(s, prism('c', smooth(PP([(1080, 66), (1150, 60), (1156, 76), (1086, 80)]), 1), 'Y', *yy(sgn, 26, 40)))
    parts = [mat(s, M['tan'])]
    parts.append(mat(bevel(box('butt', X(1230), X(1212), -28, 28, Z(240), Z(50)), 3.0, 3), M['rubber']))
    for sgn in (1, -1): parts.append(mat(bevel(cyl('qd', P(980, 80), 9, *yy(sgn, 29, 34), 'Y', 24), 0.8, 2), M['dark']))
    return join('Stock', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(930, 120), (996, 120), (1052, 236), (1036, 262), (994, 262), (970, 190)]), 3), 'Y', -20, 20)
    swell(g, 1000, 190, 40, 70)
    parts = [mat(bevel(g, 5.0, 4), M['tan'])]
    for sgn in (1, -1):
        parts.append(mat(rshell('gp', smooth(PP([(960, 160), (1000, 160), (1030, 230), (1002, 240)]), 3), 'Y', *yy(sgn, 18, 22.5), R=2.4, crown=1.0, K=4), M['rubber']))
    for sgn in (1, -1):
        parts.append(mat(rshell('tfr', smooth(PP([(790, 124), (936, 124), (936, 166), (800, 166)]), 1), 'Y', *yy(sgn, 20, 34), R=1.6, K=3), M['dark']))
    gd = prism('guard', smooth(PP([(800, 166), (806, 210), (840, 222), (930, 214), (936, 160)]), 2), 'Y', -6, 6)
    cut(gd, prism('c', smooth(PP([(818, 166), (822, 200), (846, 210), (914, 204), (920, 166)]), 2), 'Y', -9, 9))
    parts.append(mat(bevel(gd, 2.0, 3), M['dark']))
    return join('Grip', parts)

def build_fore():
    """swivel foregrip angled down and forward"""
    parts = [mat(bevel(cyl('Fore', P(320, 138), 16, -24, 24, 'Y', 32), 1.0, 2), M['tube'])]
    parts.append(mat(bevel(box('yk', X(336), X(304), -12, 12, Z(138), Z(124)), 1.0, 2), M['tube']))
    a0, a1 = Vector((X(316), 0, Z(150))), Vector((X(238), 0, Z(330)))
    d = (a1 - a0); L = d.length; ang = atan2(d.z, d.x)
    g = lathe('fg', [(0, 0), (0, 12), (8, 15)] + [(14 + k * 9 + j, 15 + (1.6 if j == 4 else 0)) for k in range(14) for j in (0, 4)] + [(L - 14, 15), (L - 6, 13), (L, 13), (L, 0)], 24)
    for v in g.data.vertices:
        x, z = v.co.x, v.co.z
        v.co.x, v.co.z = a0.x + x * cos(ang) - z * sin(ang), a0.z + x * sin(ang) + z * cos(ang)
    parts.append(mat(g, M['rubber']))
    return join('Fore', parts)

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Cage'] = build_cage(); O['Sight'] = build_sight(); O['Module'] = build_module(); log('upper')
    O['Body'] = build_body(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Fore'] = build_fore(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(876, 168), (888, 168), (894, 184), (888, 204), (880, 202), (884, 184)]), 1), 'Y', -2.8, 2.8), 0.6, 2), M['dark'])
    def both(txt, w, cpx, py, y):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('DANGER HIGH PRESSURE', 110, 420, 80, 30.2) + both('NL-7 MKSR', 54, 760, 76, 30.2) + both('FOB04', 34, 938, 86, 30.2)
    d += both('WARNING: BACKBLAST AREA', 120, 560, -128, 34.15)
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'TanLauncherNL7', dict(Decals='Body'), {'Trigger': P3(882, 168), 'Fore': P3(320, 138)})

run(build_all, 'lch')
