# CANNON-45 six-shot revolver grenade launcher (Uncommon Grade). Ref: Uncommon Grade/Cannon-45.jpg (single front-left 3/4 view,
# traced as a side view). Traced on refs/uncommon/c45_grid.png (crop 20,95-1350,655, x1); photo tilt removed by Q(): y' = y + 0.03(x-5).
# Muzzle px 5, bore y 195. Scale: 1305 px -> 850 mm (MGL band) -> 0.65 mm/px.
# Identity: worn olive paint with rust spots; ported box muzzle, olive barrel shroud with slanted slots and a side latch bar, dark
# under-rail; raked front grip down to a heavy bottom frame bar; big dark steel six-chamber drum between a front frame plate (gear
# emblem) and the receiver; drum latch lever; olive receiver with a small screen, switches, stencil; raked pistol grip; skeleton
# stock with diagonal strut and a rounded rubber butt; small reflex sight. The ref's brand text is a third-party name -> own stencil.
# Run: blender -b --python build_c45.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'c45', 'assets_uc_c45', 'c45.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 195, 0.65
C0 = (-0.42, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.4, 1.85, 0.45), C0), 'side': (rel(0.0, 2.9, 0.0), C0), 'rear': (rel(-1.4, 1.7, 0.55), C0),
         'right': (rel(1.4, -2.2, 0.42), C0), 'detail': (rel(0.45, 0.6, 0.12), (-0.45, 0, -0.06))}
GROUPS = {'upper': ['Barrel', 'Receiver', 'Optic', 'Decals'], 'lower': ['Frame', 'Fore', 'Grip', 'Stock'], 'attach': ['Drum', 'Trigger']}
HW = 30.0
K = 0.03
def Q(pts): return [(x, y + K * (x - 5)) for x, y in pts]
def X(px): return P(px, 0)[0]
def Zq(px, py): return P(0, py + K * (px - 5))[1]
def cq(pts, ch): return chamfer_poly(PP(Q(pts)), ch)
def Pq(px, py): return P(px, py + K * (px - 5))
DZ = Zq(680, 300)                                                     # drum axis
DR = 60.0
OZ = Zq(885, 38)

def materials():
    base_materials()
    M['od'] = worn('c45_od', '#5a5c44', '#4c4e3a', metal=0.3, rough=0.55, wear='#c2c0b0', edge=2.6, patch=1.0, scratch=1.0, dirt=1.0, rust=0.45, pits=0.5, seed=1501)
    M['dk'] = worn('c45_dk', '#4a4c4e', '#3c3e40', metal=1.0, rough=0.4, wear='#b4b6b8', wear_rough=0.22, edge=2.0, patch=0.7, scratch=1.0, dirt=0.9, rust=0.3, pits=0.5, seed=1503)

def build_barrel():
    s = lathe('Barrel', [(X(600), 0), (X(600), 37), (X(130), 37), (X(130), 0)], 40, (0, 0))
    cs = [cyl('c', (0, 0), 22, X(620), X(100), 'X', 32)]
    for sgn in (1, -1):
        for x in (152, 210, 268):
            cs.append(_flat_prism('c', PP(Q([(x, 152), (x + 40, 148), (x + 30, 168), (x - 6, 170)])), 'Y', *yy(sgn, 15, 45)))
        cs.append(_flat_prism('c', PP(Q([(196, 196), (290, 194), (290, 210), (196, 212)])), 'Y', *yy(sgn, 25, 45)))
    cut(s, *cs)
    parts = [mat(bevel(s, 1.0, 2), M['od'])]
    parts.append(mat(cyl('liner', (0, 0), 22.5, X(600), X(128), 'X', 32), M['dk']))
    b = prism('muzzle', chamfer_poly([(-36, 34), (36, 34), (36, -40), (-36, -40)], 8), 'X', X(132), X(5))
    cut(b, cyl('c', (0, 0), 21, X(140), X(0), 'X', 32), *[prism('c', PP(Q([(x, 162), (x + 18, 162), (x + 18, 232), (x, 232)])), 'Y', -50, 50) for x in (30, 70)])
    parts.append(mat(bevel(b, 1.6, 2), M['dk']))
    parts.append(mat(bevel(prism('rail', cq([(50, 250), (600, 250), (600, 288), (60, 290)], 3), 'Y', -24, 24), 0.8, 2), M['dk']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('latch', cq([(360, 172), (470, 168), (470, 192), (360, 196)], 8), 'Y', *yy(sgn, 33, 40)), 0.8, 2), M['od']))
        parts.append(kpin(Q([(186, 270)])[0], sgn, 24, 3.0, M['steel'])); parts.append(kpin(Q([(370, 256)])[0], sgn, 24, 3.0, M['steel']))
    return join('Barrel', parts)

def build_fore():
    f = prism('Fore', smooth(PP(Q([(310, 288), (440, 288), (470, 440), (400, 446), (360, 400)])), 1), 'Y', -16, 16)
    parts = [mat(bevel(f, 2.4, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate(Q([(350, 300), (420, 300), (448, 424), (396, 428)]), sgn, 16, 1.2, M['od'], ch=6, rim=1.4, depth=0.6))
    return join('Fore', parts)

def build_frame():
    f = prism('Frame', cq([(342, 450), (520, 446), (540, 470), (1062, 454), (1062, 484), (540, 506), (520, 528), (350, 530), (338, 510)], 10), 'Y', -24, 24)
    parts = [mat(bevel(f, 1.6, 2), M['od'])]
    for sgn in (1, -1):
        for c in ((390, 480), (500, 466), (860, 476), (970, 473)):
            parts.append(kpin(Q([c])[0], sgn, 24, 3.4, M['steel']))
    for z in (424, 438):                                              # guide rods to the drum
        parts.append(rod(Pq(440, z), Pq(600, z), 4.5, M['steel']))
    plate = prism('plate', cq([(592, 128), (700, 118), (724, 140), (722, 470), (600, 478)], 10), 'Y', -66, 66)
    cut(plate, cyl('c', (0, DZ), 18, X(730), X(580), 'X', 24))
    parts.append(mat(bevel(plate, 1.8, 3), M['od']))
    return join('Frame', parts)

def rod(p0, p1, r, m, segs=16):
    p0 = Vector((p0[0], 0, p0[1])); p1 = Vector((p1[0], 0, p1[1])); L = (p1 - p0).length
    o = lathe('rod', [(0, 0), (0, r), (L, r), (L, 0)], segs)
    q = Vector((1, 0, 0)).rotation_difference((p1 - p0).normalized())
    for v in o.data.vertices: v.co = p0 + q @ v.co
    return mat(o, m)

def build_drum():
    d = lathe('Drum', [(X(790), 0), (X(790), DR - 4), (X(782), DR), (X(528), DR), (X(520), DR - 4), (X(520), 0)], 60, (0, DZ))
    cs = []
    for k in range(6):                                                # chamber flutes + chamber mouths
        a = pi / 2 + 2 * pi * k / 6
        cy, cz = 40 * cos(a), DZ + 40 * sin(a)
        cs.append(cyl('c', (cy, cz), 14, X(540), X(500), 'X', 28))
        a2 = a + pi / 6
        cs.append(cyl('c', (64 * cos(a2), DZ + 64 * sin(a2)), 11, X(770), X(545), 'X', 24))
    cut(d, *cs)
    parts = [mat(bevel(d, 1.0, 2), M['dk'])]
    for k in range(6):
        a = pi / 2 + 2 * pi * k / 6
        parts.append(mat(cyl('shell', (40 * cos(a), DZ + 40 * sin(a)), 10, X(530), X(522), 'X', 20), M['brass']))
    parts.append(mat(lathe('axle', [(X(880), 0), (X(880), 16), (X(500), 16), (X(500), 0)], 24, (0, DZ)), M['steel']))
    return join('Drum', parts)

def build_receiver():
    r = prism('Receiver', cq([(720, 118), (790, 96), (1262, 92), (1262, 240), (1040, 246), (980, 236), (860, 244), (722, 260)], 8), 'Y', -HW, HW)
    parts = [mat(bevel(r, 1.6, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate(Q([(1150, 142), (1214, 142), (1214, 190), (1150, 190)]), sgn, HW, 1.4, M['dk'], ch=3))
        parts.append(kslot(Q([(900, 172)])[0], 34, 12, sgn, HW, 1.2, M['dk']))
        parts.append(kslot(Q([(990, 172)])[0], 34, 12, sgn, HW, 1.2, M['dk']))
        parts.append(mat(bevel(prism('lever', cq([(704, 262), (960, 262), (972, 290), (950, 332), (712, 330)], 10), 'Y', *yy(sgn, 60, 68)), 0.8, 2), M['od']))
        parts.append(kplate(Q([(848, 290), (906, 290), (906, 304), (848, 304)]), sgn, 68, 0.6, M['dk'], ch=1))
        for c in ((1080, 156), (1100, 156), (940, 188), (1240, 160)):
            parts.append(kpin(Q([c])[0], sgn, HW, 3.0, M['dk']))
    for k in range(5):
        parts.append(mat(bevel(box('rt', X(800 + 18 * k + 10), X(800 + 18 * k), -14, 14, Zq(800, 100), Zq(800, 92)), 0.3, 1), M['dk']))
    return join('Receiver', parts)

def build_grip():
    g = prism('Grip', smooth(PP(Q([(930, 236), (1010, 236), (1020, 300), (1044, 380), (1040, 402), (980, 404), (966, 360), (944, 300)])), 1), 'Y', -16, 16)
    parts = [mat(bevel(g, 2.2, 3), M['od'])]
    tg = prism('guard', cq([(860, 244), (930, 244), (930, 256), (872, 300), (860, 300)], 3), 'Y', -5, 5)
    parts.append(mat(bevel(tg, 0.6, 2), M['od']))
    return join('Grip', parts)

def build_stock():
    parts = [mat(bevel(prism('Stock', cq([(1236, 84), (1300, 80), (1312, 110), (1310, 360), (1290, 386), (1250, 386), (1230, 350)], 12), 'Y', -26, 26), 1.6, 3), M['rubber'])]
    sk = prism('skel', cq([(1090, 240), (1236, 240), (1236, 320), (1200, 330)], 4), 'Y', -14, 14)
    cut(sk, prism('c', cq([(1140, 254), (1220, 254), (1220, 300), (1190, 306)], 3), 'Y', -20, 20))
    parts.append(mat(bevel(sk, 1.0, 2), M['od']))
    parts.append(mat(bevel(prism('strut', cq([(1200, 320), (1236, 330), (1076, 420), (1050, 400)], 3), 'Y', -12, 12), 1.0, 2), M['od']))
    return join('Stock', parts)

def build_optic():
    parts = [mat(bevel(prism('omount', cq([(860, 92), (1020, 90), (1018, 70), (980, 52), (900, 64), (862, 72)], 4), 'Y', -14, 14), 0.8, 2), M['dk'])]
    outer = chamfer_poly([(-14, Zq(885, 66)), (14, Zq(885, 66)), (14, Zq(885, 10)), (-14, Zq(885, 10))], 5)
    hood = prism('hood', outer, 'X', X(900), X(868))
    inner = [(-10, OZ - 10), (10, OZ - 10), (10, OZ + 10), (-10, OZ + 10)]
    cut(hood, prism('c', chamfer_poly(inner, 3), 'X', X(920), X(850)))
    parts.append(mat(bevel(hood, 0.8, 2), M['dk']))
    return join('Optic', parts), inner

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Fore'] = build_fore(); O['Frame'] = build_frame(); O['Drum'] = build_drum(); log('front')
    O['Receiver'] = build_receiver(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('rear')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(885), X(884)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.9, X(960), X(959.8), 'X', 12), M['dot'])])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP(Q([(898, 244), (910, 244), (916, 262), (910, 276), (902, 274), (904, 262)])), 1), 'Y', -2.8, 2.8), 0.4, 2), M['steel'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('CANNON-45', 110), lambda u, v, s=sgn: (X(1080) - s * u, s * (HW + 0.15), Zq(1080, 122) + v)))
        d.append(place(text_mesh('6-SHOT 40MM // FOUNDRY SERIES', 120), lambda u, v, s=sgn: (X(1080) - s * u, s * (HW + 0.15), Zq(1080, 136) + v)))
        g = _flat_prism('gear', [(P(650, 0)[0] + r * cos(2 * pi * i / 24), Zq(650, 180) + r * sin(2 * pi * i / 24)) for i in range(24) for r in [(15 if i % 2 else 12)]], 'Y', *yy(sgn, 66.05, 66.3))
        cut(g, cyl('c', Pq(650, 180), 6, -60, 60, 'Y', 16))
        d.append(g)
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(960), 1), round(OZ, 1))
    return finish(O, 'Cannon45', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic'), {'Trigger': P3(904, 271), 'Drum': Vector((X(690), 0, DZ))})

run(build_all, 'c45')
