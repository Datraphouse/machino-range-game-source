# Blue-steel pump shotgun with cyan light strips and hex pump (series 3, #16). Ref: refs/series3/17.jpg, traced in image px (near side view).
# Rounded build: superellipse lofts, crowned pump, swelled grip.
# Run: blender -b --python build_bps.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'bps', 'assets_bp', 'bps.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])

from math import atan2
PX0, PY0, MMPX = 20, 330, 0.65          # muzzle face image x 20, bore image y 330; 1320 px = 860 mm
C0 = (-0.43, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.3, 1.5, 0.45), C0), 'side': (rel(0.0, 2.35, 0.0), C0), 'rear': (rel(-1.3, 1.5, 0.5), C0),
         'right': (rel(1.3, -1.9, 0.4), C0), 'detail': (rel(0.3, 0.7, 0.1), (-0.5, 0, 0.0))}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Decals'], 'lower': ['Pump', 'Tube', 'Grip'], 'attach': ['Optic', 'Trigger', 'Lights']}
HW = 28.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['blue'] = worn('bps_blue', '#3c4858', '#323d4a', metal=0.55, rough=0.45, wear='#b8bcc0', wear_metal=1.0, edge=3.2, patch=1.3, scratch=1.4, dirt=1.1, pits=0.3, seed=171)
    M['blk'] = worn('bps_blk', '#2a2d31', '#212428', metal=0.3, rough=0.6, wear='#7c8086', edge=1.4, patch=0.5, scratch=0.6, dirt=0.8, seed=173)
    M['cyan'] = simple('CYANSTRIP', '#60f4ff', rough=0.4, emit='#30eaff')
    M['cyan'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 16.0

def build_shroud():
    s = plof('Shroud', [(40, 245), (60, 236), (735, 236), (760, 222), (980, 222), (992, 240)], [(40, 410), (60, 420), (500, 418), (992, 400)],
             [(40, HW - 3), (80, HW), (992, HW)], 40, 992, 40, 40, 0.5)
    cut(s, cyl('c', (0, 0), 13, X(80), X(10), 'X', 28))
    for sgn in (1, -1):
        for k in range(14): cut(s, prism('c', PP([(262 + k * 32, 262), (282 + k * 32, 262), (290 + k * 32, 280), (270 + k * 32, 280)]), 'Y', *yy(sgn, HW - 6, HW + 6)))
        for k in range(13): cut(s, cyl('h', P(84 + k * 30, 294), 4.2, *yy(sgn, HW - 5, HW + 6), 'Y', 14))
        kgroove(s, [(40, 300), (480, 300), (520, 360)], sgn, HW, 1.4, 0.9)
        kgroove(s, [(740, 236), (740, 330)], sgn, HW, 1.6, 1.0)
        kgroove(s, [(60, 380), (200, 380)], sgn, HW, 1.4, 0.9)
    parts = [mat(bevel(s, 2.0, 3), M['blue'])]
    parts.append(mat(box('core', X(720), X(250), -12, 12, Z(262), Z(282)), M['dark']))
    rail = box('rl', X(735), X(60), -18, 18, Z(236), Z(218))
    for k in range(13): cut(rail, box('c', X(108 + k * 48 + 30), X(108 + k * 48), -12, 12, Z(240), Z(214)))
    parts.append(mat(bevel(rail, 1.0, 2), M['blk']))
    parts.append(mat(bevel(prism('fsg', PP([(56, 230), (64, 210), (90, 210), (96, 230)]), 'Y', -6, 6), 0.6, 2), M['blk']))
    parts.append(mat(bevel(box('cap', X(50), X(18), -HW + 4, HW - 4, Z(410), Z(312)), 2.0, 3), M['blk']))
    cut(parts[-1], cyl('c', (0, 0), 13, X(60), X(0), 'X', 28))
    for sgn in (1, -1):
        for cc in ((90, 270), (450, 320), (780, 345), (960, 300)): parts.append(kpin(cc, sgn, HW + 0.1, 2.6, M['blk']))
    return join('Shroud', parts)

def build_lights():
    parts = []
    path1 = [(470, 352), (600, 346), (760, 336), (890, 324), (930, 312), (946, 285)]
    path2 = [(790, 356), (880, 352), (990, 343)]
    for sgn in (1, -1):
        for path in (path1, path2):
            pts = [P(*p) for p in path]
            segs = []
            for a, b in zip(pts, pts[1:]):
                L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5; n = max(1, int(L / 13))
                for i in range(n):
                    t0, t1 = i / n, (i + 0.62) / n
                    segs.append(((a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0), (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)))
            for (x0, z0), (x1, z1) in segs:
                cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; L = ((x1 - x0) ** 2 + (z1 - z0) ** 2) ** 0.5; ang = atan2(z1 - z0, x1 - x0)
                o = box('d', cx - L / 2, cx + L / 2, *yy(sgn, HW - 1.0, HW + 1.0), cz - 1.6, cz + 1.6)
                for v in o.data.vertices:
                    x, z = v.co.x - cx, v.co.z - cz
                    v.co.x, v.co.z = cx + x * cos(ang) - z * sin(ang), cz + x * sin(ang) + z * cos(ang)
                parts.append(mat(o, M['cyan']))
            # dark channel the light sits in
            for a, b in zip(pts, pts[1:]):
                cx, cz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 + 3; ang = atan2(b[1] - a[1], b[0] - a[0])
                o = box('ch', cx - L / 2, cx + L / 2, *yy(sgn, HW - 1.2, HW + 0.6), cz - 3.0, cz + 3.0)
                for v in o.data.vertices:
                    x, z = v.co.x - cx, v.co.z - cz
                    v.co.x, v.co.z = cx + x * cos(ang) - z * sin(ang), cz + x * sin(ang) + z * cos(ang)
                parts.append(mat(o, M['dark']))
    return join('Lights', parts)

def build_tube():
    tz = Z(475)
    parts = [mat(lathe('Tube', [(X(40), 0), (X(40), 15), (X(52), 19), (X(900), 19), (X(900), 0)], 36, (0, tz)), M['blk'])]
    parts.append(mat(lathe('band', [(X(180), 0), (X(180), 21), (X(270), 21), (X(270), 0)], 36, (0, tz)), M['blue']))
    parts.append(mat(bevel(box('clamp', X(220), X(190), -16, 16, Z(450), Z(410)), 1.2, 2), M['blue']))
    parts.append(mat(bevel(cyl('sw', P(230, 445), 9, -HW - 2, HW + 2, 'Y', 24), 0.8, 2), M['blue']))
    return join('Tube', parts)

def build_pump():
    p = plof('Pump', [(300, 420), (900, 404)], [(300, 470), (340, 520), (500, 540), (760, 526), (880, 500), (900, 480)], [(300, HW - 2), (360, HW + 2), (880, HW + 2)], 300, 900, 40, 40, 0.55)
    parts = [mat(bevel(p, 3.0, 3), M['blk'])]
    hexes = []
    for sgn in (1, -1):
        for j in range(3):
            for i in range(9 - j):
                cx = 420 + i * 40 + j * 20; cy = 452 + j * 32
                h = cyl('hx', P(cx, cy), 9.0, *yy(sgn, HW, HW + 7.0), 'Y', 6)
                hexes.append(mat(bevel(h, 1.6, 2), M['blk']))
        for x in (812, 852):      # rib clamps at the back of the pump
            parts.append(mat(rshell('rib', smooth(PP([(x, 392), (x + 30, 392), (x + 30, 478), (x, 478)]), 1), 'Y', *yy(sgn, HW + 1, HW + 6), R=2.0, crown=1.0, K=3), M['blk']))
    parts += hexes
    return join('Pump', parts)

def build_receiver():
    r = plof('Receiver', [(990, 236), (1010, 222), (1270, 226), (1310, 250), (1340, 300)], [(990, 400), (1200, 400), (1320, 380), (1340, 330)],
             [(990, HW), (1300, HW - 2), (1340, HW - 8)], 990, 1340, 30, 40, 0.55)
    for sgn in (1, -1):
        kgroove(r, [(1020, 340), (1280, 340)], sgn, HW, 1.4, 0.9)
        kgroove(r, [(1110, 236), (1110, 340)], sgn, HW, 1.4, 0.9)
    parts = [mat(bevel(r, 2.4, 3), M['blue'])]
    for sgn in (1, -1):
        sl = rshell('ej', smooth(PP([(1040, 270), (1160, 270), (1160, 300), (1040, 300)]), 1), 'Y', *yy(sgn, HW - 1, HW + 2.5), R=1.6, K=3)
        parts.append(mat(sl, M['blk']))
        parts.append(mat(box('ejd', X(1150), X(1050), *yy(sgn, HW + 2.4, HW + 2.8), Z(290), Z(282)), M['dark']))
        parts.append(mat(rshell('lp', smooth(PP([(1170, 268), (1210, 268), (1210, 300), (1170, 300)]), 1), 'Y', *yy(sgn, HW - 1, HW + 3), R=1.6, K=3), M['blk']))
        parts.append(mat(bevel(cyl('bt', P(1190, 284), 5, *yy(sgn, HW + 2.8, HW + 5), 'Y', 16), 0.4, 1), M['dark']))
        for k in range(4): parts.append(mat(box('gr', X(1290), X(1150), *yy(sgn, HW - 0.4, HW + 0.8), Z(352 + k * 7 + 3), Z(352 + k * 7)), M['blk']))
        for cc in ((1010, 300), (1060, 356), (1240, 290)): parts.append(kpin(cc, sgn, HW + 0.1, 3.0, M['blk']))
        for i in range(3):
            for j in range(3): parts.append(mat(cyl('sp', P(1232 + i * 6, 278 + j * 6), 1.2, *yy(sgn, HW - 0.5, HW + 0.4), 'Y', 8), M['dark']))
    parts.append(mat(bevel(box('rl', X(1290), X(1120), -14, 14, Z(226), Z(214)), 0.8, 2), M['blk']))
    for k in range(10): parts.append(mat(bevel(box('rt', X(1124 + k * 16 + 9), X(1124 + k * 16), -14, 14, Z(214), Z(208)), 0.4, 1), M['blk']))
    return join('Receiver', parts)

def build_optic():
    o = plof('Optic', [(1040, 180), (1060, 165), (1100, 170), (1112, 195)], [(1036, 222), (1120, 222)], [(1036, 13), (1120, 15)], 1036, 1120, 10, 28, 0.5)
    cut(o, box('c', X(1126), X(1030), -10, 10, Z(185), Z(212)))
    parts = [mat(bevel(o, 1.2, 3), M['blk'])]
    parts.append(mat(cyl('lens', (0, Z(198)), 9, X(1048), X(1046), 'X', 4), M['glass']))
    parts.append(mat(bevel(box('mnt', X(1170), X(1036), -14, 14, Z(214), Z(226)), 0.8, 2), M['blk']))
    return join('Optic', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(1170, 396), (1252, 396), (1300, 470), (1336, 556), (1312, 592), (1232, 590), (1222, 548), (1196, 470)]), 3), 'Y', -19, 19)
    swell(g, 1260, 500, 70, 90)
    parts = [mat(bevel(g, 5.0, 4), M['blk'])]
    for sgn in (1, -1):
        for k in range(8):
            y0 = 470 + k * 13; x0 = 1210 + k * 7
            parts.append(mat(lathe('gr', [(X(x0 + 78), 0), (X(x0 + 78), 3.2), (X(x0 + 6), 3.2), (X(x0 + 6), 0)], 12, (sgn * 18.5, Z(y0 + 3))), M['rubber']))
    gd = prism('guard', smooth(PP([(1096, 396), (1102, 440), (1130, 452), (1196, 446), (1200, 396)]), 2), 'Y', -6, 6)
    cut(gd, prism('c', smooth(PP([(1112, 396), (1116, 430), (1134, 440), (1184, 436), (1186, 396)]), 2), 'Y', -9, 9))
    parts.append(mat(bevel(gd, 2.0, 3), M['blk']))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Lights'] = build_lights(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); log('upper')
    O['Tube'] = build_tube(); O['Pump'] = build_pump(); O['Grip'] = build_grip(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1150, 398), (1164, 398), (1170, 416), (1162, 436), (1154, 434), (1158, 416)]), 1), 'Y', -2.8, 2.8), 0.6, 2), M['steel'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('12 GA  BREACH-UTIL', 60, 1180, 320) + both('DU', 8, 1092, 205, 15.15)
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'BlueSteelPump', dict(Decals='Receiver'), {'Pump': P3(600, 470), 'Trigger': P3(1157, 398)})

run(build_all, 'bps')
