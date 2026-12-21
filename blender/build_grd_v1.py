# GRADUATION bullpup pulse rifle (Uncommon Grade). Ref: Uncommon Grade/Graduation ref.jpg (left profile, rotated) + Graduation.jpg (3/4).
# Traced on refs/uncommon/grd_grid.png (crop 80,8-310,595, rotated 90 CCW, x2). Muzzle left, bore at grid y 182.
# Scale: 1150 px suppressor tip -> butt = 862 mm (bullpup: shorter than the DNA rifle median at the same barrel length).
# Bullpup layout: grip ~0.4 L from the butt, mag BEHIND the grip; blue-grey painted upper, olive lower shell (ref colour split).
# Run: blender -b --python build_grd.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'grd', 'assets_uc_grd', 'grd.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2

PX0, PY0, MMPX = 20, 182, 0.75
C0 = (-0.44, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.4, 1.8, 0.45), C0), 'side': (rel(0.0, 2.8, 0.0), C0), 'rear': (rel(-1.4, 1.7, 0.55), C0),
         'right': (rel(1.4, -2.1, 0.4), C0), 'detail': (rel(0.25, 0.65, 0.12), (-0.5, 0, 0.0))}
GROUPS = {'upper': ['Receiver', 'Handguard', 'Barrel', 'Optic', 'Decals'], 'lower': ['Lower', 'Butt', 'Grip', 'Rail'], 'attach': ['Mag', 'Trigger', 'Bolt']}
HW = 26.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
BZ = 0.0

def materials():
    base_materials()
    M['bg'] = worn('grd_bg', '#4b5661', '#3e4852', metal=0.4, rough=0.5, wear='#8e969c', edge=2.0, patch=0.45, scratch=1.0, dirt=0.9, pits=0.2, seed=501)
    M['bg2'] = worn('grd_bg2', '#56616b', '#48535d', metal=0.4, rough=0.48, wear='#969ea4', edge=1.8, patch=0.4, scratch=0.9, dirt=0.8, seed=503)
    M['od'] = worn('grd_od', '#5a5c44', '#4b4e38', metal=0.25, rough=0.55, wear='#aeac98', edge=2.2, patch=0.9, scratch=0.9, dirt=0.95, seed=505)
    M['gm'] = worn('grd_gm', '#383b3e', '#2b2e31', metal=0.85, rough=0.45, wear='#b4b6b8', wear_rough=0.25, edge=2.0, patch=0.9, scratch=1.0, dirt=0.9, pits=0.4, seed=507)
    M['glass'] = simple('GLASS', '#7fd0a0', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#ff3020', rough=0.4, emit='#ff2010')
    M['dot'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0

def rod(a, b, r, m, y=0.0, n=10):
    """straight round bar between two mm points in the XZ plane at lateral offset y"""
    d = Vector((b[0] - a[0], 0, b[1] - a[1])); ang = atan2(d.z, d.x)
    c = lathe('rod', [(0, 0), (0, r), (d.length, r), (d.length, 0)], n)
    for v in c.data.vertices:
        x, yy_, z = v.co.x, v.co.y, v.co.z
        v.co.x, v.co.y, v.co.z = a[0] + x * cos(ang) - z * sin(ang), y + yy_, a[1] + x * sin(ang) + z * cos(ang)
    return mat(c, m)

# ------------------------------------------------------------------ slotted box suppressor, barrel, collar
def build_barrel():
    parts = []
    sup = prism('sup', smooth([(-18, -18.5), (18, -18.5), (18, 18.5), (-18, 18.5)], 7), 'X', X(160), X(20))
    cut(sup, cyl('c', (0, BZ), 6, X(170), X(10), 'X', 20),
        *[box('c', X(x1), X(x0), *yy(s, 14, 24), Z(192), Z(178)) for s in (1, -1) for x0, x1 in ((30, 86), (108, 126))])
    parts.append(mat(bevel(sup, 1.2, 2), M['bg']))
    parts.append(mat(lathe('cap', [(X(18), 0), (X(18), 15), (X(24), 15), (X(24), 0)], 28, (0, BZ)), M['dark']))
    parts.append(mat(lathe('bar', [(X(158), 0), (X(158), 13), (X(196), 13), (X(196), 0)], 24, (0, BZ)), M['dark']))
    parts.append(mat(lathe('col', [(X(194), 0), (X(194), 16), (X(236), 16), (X(236), 0)], 24, (0, BZ)), M['gm']))
    for x in (200, 214, 228):
        parts.append(mat(lathe('cr', [(X(x), 0), (X(x), 17), (X(x + 3), 17), (X(x + 3), 0)], 24, (0, BZ)), M['dark']))
    return join('Barrel', parts)

# ------------------------------------------------------------------ handguard: blue-grey box, lattice truss, end frame, carry bar
def build_handguard():
    h = plof('Handguard', [(245, 120), (560, 120)], [(245, 184), (560, 184)], [(245, HW - 2), (560, HW)], 245, 560, 28, 24, 0.22)
    for sgn in (1, -1):
        kgroove(h, [(290, 150), (540, 150)], sgn, HW, 1.2, 0.8)
        kgroove(h, [(420, 122), (420, 182)], sgn, HW, 1.2, 0.8)
    parts = [mat(bevel(h, 1.4, 2), M['bg'])]
    tr = prism('truss', PP([(262, 182), (560, 182), (560, 236), (262, 236)]), 'Y', -20, 20)
    cs = []
    for i in range(7):                                             # alternating triangle cut-outs (ref lattice)
        x = 282 + 40 * i
        cs.append(prism('c', PP([(x, 188), (x + 32, 188), (x + 16, 208)]), 'Y', -30, 30))
        cs.append(prism('c', PP([(x + 20, 230), (x + 52, 230), (x + 36, 210)]), 'Y', -30, 30))
    cut(tr, *cs)
    parts.append(mat(bevel(tr, 0.8, 2), M['gm']))
    parts.append(mat(bevel(box('core', X(560), X(262), -15, 15, Z(234), Z(184)), 0.6, 1), M['dark']))   # dark core behind the lattice
    fr = prism('frame', smooth(PP([(244, 114), (276, 114), (276, 286), (250, 286), (244, 270)]), 1), 'Y', -HW - 1.5, HW + 1.5)
    cut(fr, box('c', X(276), X(250), -HW + 3, HW - 3, Z(232), Z(190)))
    parts.append(mat(bevel(fr, 1.2, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(282, 128), (400, 128), (400, 144), (282, 144)], sgn, HW - 0.3, 1.0, M['bg2'], ch=3))
        parts.append(kpin((262, 128), sgn, HW + 1.3, 2.6, M['steel'])); parts.append(kpin((262, 272), sgn, HW + 1.3, 2.6, M['steel']))
        parts.append(kplate([(254, 252), (270, 236), (270, 262), (254, 262)], sgn, HW + 1.4, 1.0, M['steel'], ch=0))   # little triangle tab
    for sgn in (1, -1):                                            # carry/guard bar: two rails above the handguard
        y = sgn * (HW - 6)
        parts.append(rod(P(276, 120), P(276, 97), 3.2, M['gm'], y))
        parts.append(rod(P(276, 97), P(495, 97), 3.2, M['gm'], y))
        parts.append(rod(P(495, 97), P(518, 116), 3.2, M['gm'], y))
    parts.append(mat(cyl('xbar', P(276, 97), 3.2, -(HW - 6), HW - 6, 'Y', 10), M['gm']))
    return join('Handguard', parts)

# ------------------------------------------------------------------ lower rail under the truss with front clamp and sling loop
def build_rail():
    r = plof('Rail', [(250, 236), (560, 236)], [(250, 278), (460, 280), (560, 272)], 19, 250, 560, 24, 24, 0.3)
    parts = [mat(bevel(r, 1.2, 2), M['od'])]
    lug = prism('lug', PP([(204, 238), (250, 238), (250, 270), (214, 270), (206, 260)]), 'Y', -12, 12)
    cut(lug, *[box('c', X(212 + 8 * k + 4), X(212 + 8 * k), -16, 16, Z(244), Z(236)) for k in range(4)])
    parts.append(mat(bevel(lug, 0.6, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(300, 244), (420, 244), (430, 262), (300, 262)], sgn, 18.7, 1.2, M['bg2'], ch=4))
        parts.append(kplate([(445, 244), (540, 244), (540, 266), (445, 266)], sgn, 18.7, 1.2, M['gm'], ch=3, rim=1.4, depth=0.5))
    ring = cyl('sling', P(495, 290), 11, -3, 3, 'Y', 24)            # sling loop, seen as a ring in the side view
    cut(ring, cyl('c', P(495, 290), 7.5, -5, 5, 'Y', 20))
    parts.append(mat(bevel(ring, 0.4, 1), M['steel']))
    parts.append(mat(bevel(box('swb', X(505), X(485), -6, 6, Z(282), Z(274)), 0.5, 1), M['gm']))
    return join('Rail', parts)

# ------------------------------------------------------------------ receiver: tall blue-grey upper, vent mesh, top ribs
def build_receiver():
    r = plof('Receiver', [(520, 120), (548, 112), (610, 72), (670, 55), (920, 58), (926, 74), (1072, 78)],
             [(520, 186), (560, 240), (600, 266), (900, 190), (1072, 186)], [(520, HW), (640, HW + 3), (1072, HW + 2)], 520, 1072, 44, 32, 0.22)
    mesh = []
    for j in range(3):
        for i in range(12):
            mesh.append(cyl('c', P(556 + 6 * i + (3 if j % 2 else 0), 124 + 6 * j), 1.8, *yy(1, HW - 6, HW + 8), 'Y', 8))
            mesh.append(cyl('c', P(556 + 6 * i + (3 if j % 2 else 0), 124 + 6 * j), 1.8, *yy(-1, HW - 6, HW + 8), 'Y', 8))
    for k in range(14):                                            # top-rear ventilation ribs
        mesh.append(box('c', X(930 + 7 * k + 4), X(930 + 7 * k), -HW - 6, HW + 6, Z(98), Z(86)))
    cut(r, *mesh)
    for sgn in (1, -1):
        kgroove(r, [(640, 150), (1060, 150)], sgn, HW + 3, 1.4, 0.9)
        kgroove(r, [(860, 60), (860, 184)], sgn, HW + 3, 1.2, 0.8)
    parts = [mat(bevel(r, 1.6, 2), M['bg'])]
    for sgn in (1, -1):
        parts.append(kplate([(548, 118), (632, 118), (632, 144), (548, 144)], sgn, HW + 0.2, 1.0, M['gm'], ch=3, rim=1.4, depth=0.6))   # mesh frame
        parts.append(kplate([(660, 70), (760, 64), (790, 170), (700, 178), (660, 140)], sgn, HW + 2.6, 1.4, M['bg2'], ch=6))
        parts.append(kplate([(880, 112), (1050, 112), (1050, 134), (880, 134)], sgn, HW + 2.6, 1.2, M['gm'], ch=4))
        for c in ((672, 80), (690, 168), (1046, 96), (1046, 170), (880, 168)):
            parts.append(kpin(c, sgn, HW + 3.6 if c[0] < 800 else HW + 2.4, 2.4, M['steel']))
    parts.append(mat(bevel(box('rail', X(910), X(690), -10, 10, Z(58), Z(50)), 0.4, 1), M['dark']))
    return join('Receiver', parts)

# ------------------------------------------------------------------ olive lower shell: forward strut + guard loop, mag-well, butt frame
def build_lower():
    body = prism('Lower', smooth(PP([(596, 262), (900, 184), (1072, 176), (1072, 262), (1058, 300), (922, 300), (906, 260), (870, 250), (800, 250),
                                      (720, 254), (640, 272), (596, 276)]), 2), 'Y', -HW + 1, HW + 4)
    parts = [mat(bevel(body, 1.8, 3), M['od'])]
    loop = prism('loop', smooth(PP([(600, 250), (722, 250), (790, 252), (828, 360), (848, 392), (836, 404), (796, 408), (748, 392),
                                     (640, 318), (604, 292)]), 2), 'Y', -HW + 6, HW - 6)
    cut(loop, prism('c', smooth(PP([(722, 262), (788, 262), (822, 372), (806, 390), (770, 384), (708, 306)]), 2), 'Y', -40, 40))
    parts.append(mat(bevel(loop, 1.8, 3), M['od']))
    for sgn in (1, -1):
        parts.append(kplate([(640, 256), (900, 192), (900, 206), (660, 262)], sgn, HW + 3.6, 1.2, M['od'], ch=4))          # long diagonal step
        parts.append(kplate([(930, 196), (1050, 196), (1050, 260), (1040, 290), (930, 290)], sgn, HW + 3.6, 1.4, M['od'], ch=6, rim=1.8, depth=0.7))
        parts.append(kslot((960, 232), 26, 9, sgn, HW + 4.6, 1.0, M['gm']))
        parts.append(kpin((1040, 276), sgn, HW + 5.0, 3.0, M['steel']))
        parts.append(kpin((930, 252), sgn, HW + 5.0, 2.4, M['steel']))
    return join('Lower', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(800, 252), (872, 252), (902, 300), (910, 380), (896, 400), (852, 402), (836, 380), (802, 296)]), 2), 'Y', -16, 16)
    parts = [mat(bevel(g, 2.6, 3), M['od'])]
    for sgn in (1, -1):
        pan = prism('pan', smooth(PP([(822, 290), (870, 284), (892, 330), (896, 378), (858, 384), (842, 360)]), 2), 'Y', *yy(sgn, 15.2, 17.2))
        cut(pan, *[box('c', X(x + 3), X(x), *yy(sgn, 16.4, 20), Z(384), Z(286)) for x in range(828, 896, 7)])
        parts.append(mat(bevel(pan, 0.6, 2), M['rubber']))
    return join('Grip', parts)

def build_butt():
    b = prism('Butt', chamfer_poly(PP([(1060, 78), (1150, 76), (1170, 92), (1172, 248), (1158, 262), (1060, 262)]), 6), 'Y', -HW - 1, HW + 1)
    cut(b, *[prism('c', PP([(1086, 100), (1128, 100), (1128, 212), (1086, 212)]), 'Y', *yy(s, HW - 8, HW + 6)) for s in (1, -1)])
    parts = [mat(bevel(b, 2.0, 3), M['gm'])]
    for i in range(12):                                            # recoil spring stack visible in the window
        parts.append(mat(bevel(box('coil', X(1126), X(1088), -HW + 7, HW - 7, Z(108 + 9 * i), Z(104 + 9 * i)), 1.4, 2), M['steel']))
    parts.append(mat(bevel(box('pad', X(1175), X(1168), -HW + 4, HW - 4, Z(250), Z(96)), 1.4, 2), M['rubber']))
    return join('Butt', parts)

def build_mag():
    m = prism('Mag', smooth(PP([(928, 284), (1052, 290), (1030, 432), (992, 430), (918, 400)]), 2), 'Y', -16, 16)
    parts = [mat(bevel(m, 1.6, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(940, 310), (1036, 314), (1022, 400), (936, 380)], sgn, 15.7, 1.0, M['od'], ch=6, rim=1.6, depth=0.6))
        parts.append(kplate([(925, 396), (1030, 420), (1028, 430), (921, 404)], sgn, 15.7, 1.4, M['gm'], ch=2))
    return join('Mag', parts)

# ------------------------------------------------------------------ red-dot optic on the receiver rail
OZ = Z(24)
def build_optic():
    parts = [mat(bevel(box('mount', X(858), X(742), -12, 12, Z(56), Z(48)), 0.6, 2), M['dark'])]
    hood = prism('hood', smooth([(-17, Z(50)), (17, Z(50)), (17, Z(10)), (11, Z(0)), (-11, Z(0)), (-17, Z(10))], 2), 'X', X(800), X(742))
    cut(hood, prism('c', [(-13, OZ - 14), (13, OZ - 14), (13, OZ + 15), (-13, OZ + 15)], 'X', X(820), X(730)))
    parts.append(mat(bevel(hood, 1.0, 3), M['gm']))
    body = prism('body', smooth([(-15, Z(50)), (15, Z(50)), (15, Z(30)), (-15, Z(30))], 2), 'X', X(858), X(798))
    parts.append(mat(bevel(body, 1.0, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(832, 40), 6, *yy(sgn, 14, 19), 'Y', 18), 0.6, 2), M['dark']))
    return join('Optic', parts), [(-13, OZ - 14), (13, OZ - 14), (13, OZ + 15), (-13, OZ + 15)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Handguard'] = build_handguard(); O['Rail'] = build_rail(); O['Receiver'] = build_receiver(); log('upper')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(772), X(771)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 1.0, X(790), X(789.8), 'X', 12), M['dot'])])
    O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Butt'] = build_butt(); O['Mag'] = build_mag(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(772, 244), (784, 244), (796, 268), (790, 290), (780, 288), (784, 268)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    O['Bolt'] = mat(bevel(cyl('Bolt', P(780, 192), 6, -HW - 12, -HW, 'Y', 16), 0.8, 2), M['steel'])     # charging knob (left)
    yS = HW + 1.95
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('ONE WORD', 52, 975, 210, HW + 5.15) + both('GRADUATION PR-1 // FOUNDRY', 80, 760, 158, HW + 3.15) + both('SN GR4D-0611', 40, 990, 124, HW + 2.25 + 1.2)
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Graduation', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic'),
                  {'Trigger': P3(778, 244), 'Mag': P3(990, 290), 'Bolt': P3(780, 192)})

run(build_all, 'grd')
