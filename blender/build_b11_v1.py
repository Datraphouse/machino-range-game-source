# B-11 BIGBOSS II auto rifle (Uncommon Grade). Ref: Uncommon Grade/B-11 Bigboss ref.jpg (left profile, rotated) + B-11 Bigboss.jpg (3/4).
# Traced on refs/uncommon/b11_grid.png (crop 75,20-320,575 of the ref, rotated 90 CCW, x2). Muzzle left.
# Scale: 1090 px muzzle->butt = 950 mm (DNA rifle median L). Widths from the top-down view (handguard ~56 mm, stock ~40 mm).
# Run: blender -b --python build_b11.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'b11', 'assets_uc_b11', 'b11.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2

PX0, PY0, MMPX = 15, 210, 0.87
C0 = (-0.47, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.5, 1.95, 0.5), C0), 'side': (rel(0.0, 3.0, 0.0), C0), 'rear': (rel(-1.5, 1.8, 0.6), C0),
         'right': (rel(1.5, -2.3, 0.45), C0), 'detail': (rel(0.25, 0.7, 0.12), (-0.45, 0, 0.02))}
GROUPS = {'upper': ['Receiver', 'Handguard', 'Barrel', 'Sights', 'Decals'], 'lower': ['Lower', 'Stock', 'Grip'], 'attach': ['Mag', 'Tube', 'Trigger', 'Bolt']}
HW = 28.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
BZ = 0.0

def materials():
    base_materials()
    M['od'] = worn('b11_od', '#4d553a', '#424a31', metal=0.3, rough=0.52, wear='#a7a89c', edge=2.4, patch=0.9, scratch=1.0, dirt=0.9, pits=0.2, seed=301)
    M['od2'] = worn('b11_od2', '#58603f', '#4a5236', metal=0.3, rough=0.5, wear='#aeb0a2', edge=2.0, patch=0.8, scratch=0.9, dirt=0.8, seed=303)
    M['gm'] = worn('b11_gm', '#3d4043', '#2f3235', metal=0.85, rough=0.45, wear='#b4b6b8', wear_rough=0.25, edge=2.0, patch=0.9, scratch=1.0, dirt=0.9, pits=0.4, seed=305)
    M['orange'] = simple('ORANGEDECAL', '#d8741c', rough=0.6)

# ------------------------------------------------------------------ handguard: long olive slab with the stepped ramp up into the receiver
def build_handguard():
    h = plof('Handguard', [(180, 152), (200, 145), (430, 145), (600, 104), (640, 100)], [(180, 248), (640, 250)],
             [(180, HW - 2), (220, HW), (640, HW)], 180, 640, 46, 36, 0.22)
    for sgn in (1, -1):
        kgroove(h, [(200, 172), (600, 172)], sgn, HW, 1.6, 1.0)
        kgroove(h, [(205, 238), (630, 238)], sgn, HW, 1.4, 1.0)
        for x in (300, 470): kgroove(h, [(x, 150), (x, 245)], sgn, HW, 1.4, 0.9)
    cs = []
    for i in range(3):                                         # three slanted vents near the muzzle end
        x = 250 + 16 * i
        cs.append(prism('c', PP([(x, 190), (x + 7, 190), (x + 1, 222), (x - 6, 222)]), 'Y', -HW - 4, HW + 4))
    for j in range(3):                                         # speaker-dot grille behind the logo
        for i in range(10):
            cs.append(cyl('c', P(520 + 8 * i + (4 if j % 2 else 0), 195 + 7 * j), 1.6, -HW - 4, HW + 4, 'Y', 8))
    cut(h, *cs)
    parts = [mat(bevel(h, 1.6, 2), M['od'])]
    parts.append(mat(bevel(prism('cap', smooth(PP([(160, 158), (192, 152), (192, 250), (162, 246)]), 1), 'Y', -HW + 3, HW - 3), 1.6, 2), M['gm']))   # dark front cap
    parts.append(mat(bevel(box('topstrip', X(600), X(200), -9, 9, Z(146), Z(140)), 0.6, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(440, 148), (595, 108), (630, 108), (630, 128), (450, 166)], sgn, HW - 0.3, 1.2, M['od2'], ch=4))   # ramp armour
        parts.append(kplate([(195, 226), (420, 226), (420, 246), (195, 246)], sgn, HW - 0.3, 1.0, M['gm'], ch=3))
        for c in ((206, 162), (206, 232), (420, 160), (596, 236)):
            parts.append(kpin(c, sgn, HW - 0.2, 2.4, M['steel']))
        parts.append(kslot((395, 186), 40, 8, sgn, HW - 0.3, 1.2, M['gm']))
    parts.append(mat(cyl('led', P(222, 158), 2.4, HW - 0.5, HW + 0.8, 'Y', 12), M['red']))
    return join('Handguard', parts)

# ------------------------------------------------------------------ receiver block (gunmetal), rail, charging housing
def build_receiver():
    r = plof('Receiver', [(630, 104), (700, 104), (720, 112), (900, 140)], [(630, 252), (760, 256), (900, 250)],
             [(630, HW - 1), (900, HW - 3)], 630, 900, 30, 32, 0.24)
    cut(r, prism('c', PP([(700, 130), (760, 130), (760, 165), (700, 165)]), 'Y', HW - 6, HW + 6))      # ejection port (right)
    for sgn in (1, -1):
        kgroove(r, [(640, 200), (890, 200)], sgn, HW - 1, 1.6, 1.0)
        kgroove(r, [(760, 112), (760, 250)], sgn, HW - 1, 1.4, 0.9)
    parts = [mat(bevel(r, 1.6, 2), M['gm'])]
    rail = box('rail', X(900), X(640), -11, 11, Z(104), Z(96))
    cut(rail, *[box('c', X(650 + 13 * k + 7), X(650 + 13 * k), -13, 13, Z(100), Z(94)) for k in range(19)])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(650, 210), (750, 210), (760, 244), (650, 244)], sgn, HW - 1.3, 1.4, M['od2'], ch=4))
        parts.append(kplate([(770, 118), (890, 144), (890, 190), (770, 190)], sgn, HW - 1.3, 1.2, M['dark'], ch=4, rim=1.6, depth=0.6))
        for c in ((660, 120), (880, 150), (660, 236)):
            parts.append(kpin(c, sgn, HW - 1.2, 2.4, M['steel']))
    parts.append(mat(bevel(cyl('knob', P(650, 172), 9, HW - 2, HW + 8, 'Y', 20), 1.0, 2), M['gm']))       # bolt-catch drum (right)
    return join('Receiver', parts)

def build_barrel():
    parts = []
    hider = lathe('hider', [(X(15), 0), (X(15), 12), (X(60), 12), (X(66), 13.5), (X(120), 13.5), (X(120), 0)], 24, (0, BZ))
    cut(hider, *[box('c', X(80), X(10), -1.6, 1.6, BZ - 20, BZ + 20), box('c', X(80), X(10), -20, 20, BZ - 1.6, BZ + 1.6)], cyl('c', (0, BZ), 7.5, X(130), X(5), 'X', 20))
    parts.append(mat(bevel(hider, 0.4, 1), M['dark']))
    for x0, x1, r in ((118, 128, 17), (128, 160, 15.5), (160, 178, 19)):
        parts.append(mat(lathe('ring', [(X(x0), 0), (X(x0), r), (X(x1), r), (X(x1), 0)], 6 if r == 19 else 28, (0, BZ)), M['gm']))
    return join('Barrel', parts)

def build_sights():
    parts = []
    fs = prism('fs', smooth(PP([(228, 148), (262, 148), (258, 96), (250, 56), (236, 58), (230, 96)]), 1), 'Y', -10, 10)
    cut(fs, prism('c', PP([(238, 86), (252, 86), (252, 63), (238, 63)]), 'Y', -3, 3))
    parts.append(mat(bevel(fs, 0.8, 2), M['dark']))
    parts.append(mat(bevel(box('post', X(246), X(243), -1.2, 1.2, Z(90), Z(72)), 0.2, 1), M['dark']))   # tip level with the rear ring centre (py 72): sight line parallel to the bore
    base = prism('rb', PP([(760, 104), (800, 104), (796, 90), (764, 90)]), 'Y', -9, 9)
    parts.append(mat(bevel(base, 0.6, 2), M['dark']))
    ring = cyl('ring', P(780, 72), 16, -3.0, 3.0, 'Y', 32)
    cut(ring, cyl('c', P(780, 72), 10, -5, 5, 'Y', 28))
    parts.append(mat(bevel(ring, 0.5, 2), M['dark']))
    parts.append(mat(bevel(box('stem', X(785), X(775), -2.6, 2.6, Z(92), Z(84)), 0.3, 1), M['dark']))
    return join('Sights', parts)

def rotate_y_ring(ob):
    """aperture ring faces along the bore: turn the Y-axis disc to face X"""
    c = Vector((X(780), 0, Z(74)))
    for v in ob.data.vertices:
        d = v.co - c; v.co = c + Vector((d.y, -d.x, d.z))
    return ob

# ------------------------------------------------------------------ under-barrel tube with brass coolant line + gauge
def build_tube():
    tz = Z(280)
    parts = [mat(lathe('Tube', [(X(85), 0), (X(85), 15), (X(185), 15), (X(190), 13), (X(520), 13), (X(520), 0)], 28, (0, tz)), M['gm'])]
    cut(parts[0], cyl('c', (0, tz), 10, X(100), X(70), 'X', 20))
    parts.append(mat(lathe('band', [(X(185), 0), (X(185), 17), (X(232), 17), (X(232), 0)], 28, (0, tz)), M['dark']))
    hb = prism('hb', smooth(PP([(330, 258), (520, 258), (520, 300), (340, 300)]), 1), 'Y', -16, 16)
    cut(hb, *[cyl('c', P(355 + 22 * i, 290), 3.2, -20, 20, 'Y', 10) for i in range(7)])
    parts.append(mat(bevel(hb, 1.2, 2), M['gm']))
    parts.append(mat(lathe('pipe', [(X(270), 0), (X(270), 4.2), (X(505), 4.2), (X(505), 0)], 16, (HW - 8, Z(268))), M['brass']))
    for x in (275, 470):
        parts.append(mat(lathe('fit', [(X(x - 6), 0), (X(x - 6), 6), (X(x + 6), 6), (X(x + 6), 0)], 6, (HW - 8, Z(268))), M['brass']))
    g = cyl('gauge', P(405, 262), 9, HW - 10, HW - 4, 'Y', 24)
    parts.append(mat(bevel(g, 0.6, 2), M['brass']))
    parts.append(mat(cyl('face', P(405, 262), 7, HW - 4.2, HW - 3.6, 'Y', 24), M['decal']))
    for i, x in enumerate(range(270, 300, 4)):                 # brass loop dropping under the front cap
        parts.append(mat(cyl('hose', P(268 - i, 282 + i * 4), 3.6, HW - 12, HW - 5, 'Y', 10), M['brass']))
    return join('Tube', parts)

# ------------------------------------------------------------------ lower: mag well flare, trigger guard, brace strut
def build_lower():
    mw = prism('Lower', smooth(PP([(548, 250), (740, 250), (735, 300), (588, 300), (548, 270)]), 1), 'Y', -HW + 4, HW - 4)
    cut(mw, prism('c', PP([(598, 270), (712, 270), (712, 310), (598, 310)]), 'Y', -18, 18))
    parts = [mat(bevel(mw, 1.6, 2), M['gm'])]
    g = prism('guard', smooth(PP([(735, 255), (745, 318), (765, 330), (800, 330), (808, 300), (800, 255)]), 1), 'Y', -5, 5)
    cut(g, prism('c', PP([(748, 262), (752, 312), (790, 318), (796, 262)]), 'Y', -8, 8))
    parts.append(mat(bevel(g, 1.2, 2), M['gm']))
    a0 = Vector((*P(720, 436),)); a1 = Vector((*P(884, 394),)); d = a1 - a0; ang = atan2(d[1], d[0])
    parts.append(mat(lathe('strut', [(0, 0), (0, 4.0), (d.length, 4.0), (d.length, 0)], 12), M['dark'])); s = parts[-1]
    for v in s.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z
        v.co.x, v.co.z = a0[0] + x * cos(ang) - z * sin(ang), a0[1] + x * sin(ang) + z * cos(ang)
    for sgn in (1, -1):
        parts.append(kplate([(560, 258), (720, 258), (716, 290), (590, 292)], sgn, HW - 4.3, 1.2, M['dark'], ch=4))
    return join('Lower', parts)

def build_grip():
    g = plof('Grip', [(800, 285), (842, 300), (872, 340), (884, 390)], [(812, 285), (822, 320), (838, 370), (850, 400)], [(800, 13), (884, 15)], 800, 884, 16, 24, 0.5)
    gg = prism('Grip', smooth(PP([(796, 260), (852, 262), (876, 330), (888, 386), (878, 402), (846, 404), (828, 360), (806, 300)]), 2), 'Y', -15, 15)
    bpy.data.objects.remove(g)
    for sgn in (1, -1):
        cut(gg, *[box('c', X(x + 3), X(x), *yy(sgn, 13.6, 20), Z(395), Z(300)) for x in range(820, 875, 7)])   # grip ridges
    parts = [mat(bevel(gg, 2.6, 3), M['rubber'])]
    return join('Grip', parts)

def build_stock():
    s = prism('Stock', smooth(PP([(895, 150, ), (1040, 150), (1060, 140), (1100, 140), (1106, 160), (1106, 300), (1094, 312), (1052, 312),
                                   (1040, 290), (1000, 258), (930, 252), (900, 248)]), 2), 'Y', -18, 18)
    cut(s, prism('c', smooth(PP([(940, 200), (1010, 196), (1010, 210), (940, 214)]), 1), 'Y', -24, 24))
    parts = [mat(bevel(s, 2.4, 3), M['od'])]
    parts.append(mat(bevel(box('pad', X(1108), X(1094), -20, 20, Z(310), Z(142)), 2.0, 3), M['rubber']))
    parts.append(mat(bevel(box('tube', X(940), X(895), -15, 15, Z(240), Z(196)), 1.2, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(915, 156), (1030, 156), (1030, 188), (915, 188)], sgn, 17.7, 1.2, M['od2'], ch=5))
        parts.append(kplate([(1045, 228), (1092, 228), (1092, 290), (1058, 290), (1045, 262)], sgn, 17.7, 1.2, M['gm'], ch=4, rim=1.6, depth=0.6))
        parts.append(kpin((1000, 236), sgn, 17.8, 2.4, M['steel']))
    return join('Stock', parts)

def build_mag():
    m = prism('Mag', smooth(PP([(598, 270), (712, 270), (716, 450), (706, 466), (590, 466), (584, 450)]), 1), 'Y', -16, 16)
    cut(m, *[box('c', X(x + 18), X(x), -20, 20, Z(310), Z(300)) for x in (640, 668)])
    parts = [mat(bevel(m, 1.6, 2), M['gm'])]
    for sgn in (1, -1):
        parts.append(kplate([(600, 330), (700, 330), (700, 430), (600, 430)], sgn, 15.7, 1.2, M['steel'], ch=5, rim=1.6, depth=0.6))
        parts.append(kplate([(596, 440), (712, 440), (712, 462), (596, 462)], sgn, 15.7, 1.6, M['dark'], ch=3))
    for j in range(4):
        for i in range(4):
            parts.append(mat(cyl('dot', P(640 + 7 * i, 372 + 7 * j), 1.4, 16.6, 17.6, 'Y', 8), M['dark']))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); O['Barrel'] = build_barrel(); O['Sights'] = build_sights(); log('upper')
    O['Tube'] = build_tube(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Mag'] = build_mag(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(762, 262), (772, 262), (778, 286), (772, 304), (764, 302), (768, 284)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    O['Bolt'] = mat(bevel(box('Bolt', X(905), X(880), -HW - 9, -HW + 2, Z(222), Z(208)), 1.0, 2), M['steel'])     # charging handle (left)
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    big = both('B-11', 92, 420, 195) + both('BIGBOSS', 82, 420, 222)
    for o in big: mat(o, M['orange'])
    small = both('BIGBOSS II | F.R.A | CITY FOUNDRY D48', 120, 650, 280, HW - 4 + 1.4) + both('SN 20-11-B', 40, 690, 232, HW - 1.3 + 1.2 + 0.2)
    chev = strip_mesh([([(-9, 4), (0, -4), (9, 4)], [(-9, 0), (0, -8), (9, 0)])])
    d = big + small + [place(chev, lambda u, v: (X(500) - u, yS, Z(196) + v))]
    for o in small + d[-1:]: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'BigBoss11', dict(Decals='Handguard'),
                  {'Trigger': P3(768, 262), 'Mag': P3(655, 270), 'Bolt': P3(892, 215)})

run(build_all, 'b11')
