# "MODEL C-UTIL" long hex-cylinder revolver, "04" (series 3, #8). Ref: refs/series3/09.jpg, traced in image px (near side view).
# Rounded build: superellipse lofts + crowned rshell grip.
# Run: blender -b --python build_hxr.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'hxr', 'assets_hx', 'hxr.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2

PX0, PY0, MMPX = 45, 180, 0.31          # muzzle face image x 45, bore image y 180; 1285 px = 400 mm
C0 = (-0.2, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.62, 0.8, 0.2), C0), 'side': (rel(0.0, 1.18, 0.0), C0), 'rear': (rel(-0.6, 0.75, 0.3), C0),
         'right': (rel(0.65, -0.95, 0.2), C0), 'detail': (rel(0.2, 0.4, 0.06), (-0.27, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Frame', 'Decals'], 'lower': ['Grip', 'Lower'], 'attach': ['Cylinder', 'Hammer', 'Trigger', 'Latch']}
HW = 17.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
CYZ = Z(240)

def materials():
    base_materials()
    M['od'] = worn('hxr_od', '#5c5c48', '#4d4d3c', metal=0.45, rough=0.48, wear='#a8a79e', edge=2.6, patch=0.9, scratch=1.0, dirt=0.9, pits=0.3, seed=91)
    M['od2'] = worn('hxr_od2', '#666652', '#575745', metal=0.4, rough=0.5, wear='#b0afa6', edge=2.2, patch=0.8, scratch=0.9, dirt=0.8, seed=93)

def build_barrel():
    b = plof('Barrel', [(45, 150), (60, 145), (840, 145), (860, 150)], [(45, 300), (210, 300), (220, 330), (860, 330)], [(45, HW - 2), (80, HW), (860, HW)], 45, 860, 40, 40, 0.4)
    cut(b, cyl('c', (0, Z(180)), 6.5, X(200), X(30), 'X', 24))
    for sgn in (1, -1):
        cut(b, prism('c', stadium(X(535), Z(185), 0.31 * 140, 0.31 * 40), 'Y', *yy(sgn, HW - 5, HW + 4)))        # oval slot
        kgroove(b, [(210, 150), (210, 330)], sgn, HW, 1.6, 1.1)
        kgroove(b, [(230, 228), (860, 228)], sgn, HW, 1.4, 0.9)
        kgroove(b, [(600, 150), (600, 228)], sgn, HW, 1.4, 0.9)
        kgroove(b, [(500, 228), (500, 330)], sgn, HW, 1.4, 0.9)
    parts = [mat(bevel(b, 1.4, 3), M['od'])]
    parts.append(mat(lathe('bt', [(X(470), 0), (X(470), 5.5), (X(600), 5.5), (X(600), 0)], 20, (0, Z(185))), M['steel']))     # barrel seen in the slot
    for sgn in (1, -1):
        parts.append(kplate([(60, 160), (200, 160), (200, 290), (60, 290)], sgn, HW - 0.3, 1.6, M['od2'], ch=6))
        parts.append(kplate([(230, 240), (490, 240), (490, 300), (250, 318)], sgn, HW - 0.3, 1.4, M['od2'], ch=6))
        parts.append(kplate([(610, 160), (860, 160), (860, 222), (610, 222)], sgn, HW - 0.3, 1.0, M['steel'], ch=4))
        parts.append(mat(bevel(box('st', X(345), X(335), *yy(sgn, HW, HW + 1.6), Z(232), Z(206)), 0.4, 1), M['dark']))
    rl = []
    for k in range(int((860 - 230) / 26)):
        x = 232 + k * 26; rl.append(mat(bevel(box('rt', X(x + 14), X(x), -9, 9, Z(330), Z(350)), 0.6, 1), M['od']))
    parts += rl
    parts.append(mat(bevel(prism('fs', PP([(55, 146), (60, 128), (90, 128), (94, 146)]), 'Y', -3, 3), 0.5, 2), M['dark']))
    return join('Barrel', parts)

def build_frame():
    f = plof('Frame', [(860, 150), (1060, 140), (1180, 150), (1200, 180)], [(860, 330), (1060, 335), (1200, 320)], [(860, HW), (1200, HW + 1)], 860, 1200, 20, 36, 0.4)
    cut(f, box('c', X(1040), X(866), -40, 40, Z(158), Z(326)))       # cylinder window
    parts = [mat(bevel(f, 1.6, 3), M['od'])]
    for sgn in (1, -1):
        for cc in ((880, 160), (950, 150), (1090, 170), (1150, 200), (1180, 310)):
            parts.append(kpin(cc, sgn, HW + 0.2, 2.4, M['steel']))
    parts.append(mat(bevel(prism('rs', PP([(1160, 150), (1166, 120), (1196, 120), (1200, 150)]), 'Y', -7, 7), 0.5, 2), M['dark']))
    return join('Frame', parts)

def build_latch():
    """crane latch plate with screws in front of the cylinder"""
    parts = []
    for sgn in (1, -1):
        pl = rshell('lp', smooth(PP([(720, 250), (830, 236), (870, 290), (890, 380), (840, 390), (780, 320), (720, 300)]), 1), 'Y', *yy(sgn, HW, HW + 4), R=1.6, K=3)
        parts.append(mat(pl, M['steel']))
        rb = rshell('lr', smooth(PP([(760, 268), (828, 256), (856, 300), (866, 352), (838, 360), (790, 306)]), 1), 'Y', *yy(sgn, HW + 4, HW + 5.6), R=1.2, K=3)
        parts.append(mat(rb, M['od2']))
        for cc in ((745, 275), (820, 260)): parts.append(kpin(cc, sgn, HW + 5.8, 2.6, M['dark']))
        sc = cyl('scr', P(855, 360), 10, *yy(sgn, HW + 4, HW + 8), 'Y', 24); parts.append(mat(bevel(sc, 1.0, 2), M['steel']))
        parts.append(mat(box('slot', X(866), X(844), *yy(sgn, HW + 8, HW + 8.6), Z(361), Z(359)), M['dark']))
    return join('Latch', parts)

def build_cylinder():
    """round drum, chamfered ends, deep hex-panel pockets carved around it"""
    c = lathe('Cylinder', [(X(1035), 0), (X(1035), 18), (X(1030), 27), (X(1020), 32), (X(1005), 34), (X(890), 34), (X(876), 31), (X(868), 25), (X(865), 16), (X(865), 0)], 64, (0, CYZ))
    cs = []
    for k in range(12):
        a = k * pi / 6
        for px in ((900, 950, 1000) if k % 2 == 0 else (925, 975)):
            h = cyl('hx', (X(px), 0), 6.0, 32.2, 42, 'Z', 6)         # hex prism pointing outward (+Z), then rotated about the drum axis
            for v in h.data.vertices:
                x, y, z = v.co.x, v.co.y, v.co.z
                v.co.x, v.co.y, v.co.z = x, y * cos(a) - z * sin(a), CYZ + y * sin(a) + z * cos(a)
            cs.append(h)
    cut(c, *cs)
    parts = [mat(bevel(c, 0.8, 2), M['steel'])]
    parts.append(mat(lathe('ej', [(X(1040), 0), (X(1040), 10), (X(1030), 10), (X(1030), 0)], 20, (0, CYZ)), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(lathe('fr', [(X(1035), 0), (X(1035), 6), (X(1037), 6), (X(1037), 0)], 16, (sgn * 0, CYZ)), M['dark']))
    return join('Cylinder', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(1060, 300), (1200, 290), (1236, 332), (1296, 470), (1324, 560), (1338, 624), (1306, 664), (1136, 666), (1118, 604), (1094, 566), (1110, 528), (1086, 488), (1100, 448), (1072, 404)]), 1), 'Y', -19, 19)
    cx, cz = P(1210, 500)
    for v in g.data.vertices:          # palm swell: fatten the middle, thin the top and toe
        d = ((v.co.x - cx) ** 2 / 60 ** 2 + (v.co.z - cz) ** 2 / 70 ** 2) ** 0.5
        v.co.y *= 0.82 + 0.3 * max(0.0, 1 - d)
    parts = [mat(bevel(g, 5.0, 5), M['rubber'])]
    for k in range(3):                 # finger grooves on the front strap
        cut(parts[0], cyl('fg', P(1090 + k * 6, 470 + k * 50), 9, -30, 30, 'Y', 20))
    for sgn in (1, -1):
        pd = bevel(prism('pad', smooth(PP([(1130, 420), (1250, 410), (1290, 580), (1230, 620), (1170, 600)]), 2), 'Y', *yy(sgn, 18.0, 20.0)), 0.8, 2)
        parts.append(mat(pd, M['poly']))
    lw = plof('Lower', [(930, 330), (1060, 330)], [(930, 345), (1060, 345)], HW - 2, 930, 1060, 6, 24, 0.3)
    parts.append(mat(bevel(lw, 1.0, 2), M['od']))
    gd = prism('guard', smooth(PP([(930, 335), (940, 410), (965, 420), (1060, 418), (1060, 340)]), 1), 'Y', -5, 5)
    cut(gd, prism('c', smooth(PP([(955, 345), (962, 402), (1040, 402), (1045, 345)]), 1), 'Y', -8, 8))
    parts.append(mat(bevel(gd, 1.2, 2), M['steel']))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Frame'] = build_frame(); O['Latch'] = build_latch(); log('upper')
    O['Cylinder'] = build_cylinder(); O['Grip'] = build_grip(); log('lower')
    O['Hammer'] = mat(bevel(prism('Hammer', smooth(PP([(1180, 160), (1200, 120), (1225, 110), (1222, 130), (1205, 170)]), 1), 'Y', -4, 4), 0.6, 2), M['steel'])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1000, 338), (1018, 340), (1028, 370), (1018, 400), (1008, 398), (1012, 370)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    yP = HW + 1.45
    d = (both('MODEL C-UTIL', 30, 660, 246, yP) + both('WARNING: EXPOSED CYLINDER', 46, 680, 262, yP)
         + both('SP-411-001042', 26, 668, 290, yP) + both('04', 9, 1150, 248, HW + 0.15) + [])
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'HexRevolver04', dict(Decals='Frame'),
                  {'Cylinder': Vector((0, 0, CYZ)), 'Hammer': P3(1195, 165), 'Trigger': P3(1008, 338), 'Latch': P3(855, 360)})

run(build_all, 'hxr')
