# DAIO rail SMG (Uncommon Grade). Ref: Uncommon Grade/Daio.jpg (single near-side 3/4 photo). Traced on refs/uncommon/dio_grid.png
# (crop 0,40-1366,760, x1). Bore axis y 190 between the two rail prongs, prong tips at px 10. Scale: 1320 px tip -> butt = 660 mm
# (compact SMG band) -> 0.5 mm/px.
# Identity: worn olive body with a pointed nose, an oval window showing braided cables and a connector block, two worn steel rail
# prongs with stepped fin tips, a steel coupling and black rubber-wrapped coil with copper leads on top, a pipe pack with a
# connector face between the prongs, a tilted reflex sight with a big adjuster knob, three capacitor cells on the rear deck,
# a raked olive hand-guard grip with a steel face plate and gear/star stencils, a link bar to a dark pistol grip with a steel
# mag in the grip, and three copper-banded power cells hanging under the rear in an olive bracket.
# Run: blender -b --python build_dio.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'dio', 'assets_uc_dio', 'dio.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 190, 0.5
C0 = (-0.33, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.1, 1.45, 0.33), C0), 'side': (rel(0.0, 2.2, 0.0), C0), 'rear': (rel(-1.1, 1.3, 0.4), C0),
         'right': (rel(1.1, -1.7, 0.31), C0), 'detail': (rel(0.33, 0.45, 0.09), (-0.45, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Rails', 'Coil', 'Optic', 'Decals'], 'lower': ['Fore', 'Grip', 'Cells'], 'attach': ['Mag', 'Trigger']}
HW = 17.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(62)                                                            # reflex window centre

def materials():
    base_materials()
    M['ol'] = worn('dio_ol', '#5a5a44', '#4e4e3a', metal=0.3, rough=0.55, wear='#b4b4a4', edge=2.0, patch=0.7, scratch=1.2, dirt=0.9, rust=0.1, seed=1701)
    M['st'] = worn('dio_st', '#8a8c8c', '#6e7070', metal=1.0, rough=0.4, wear='#c8cacc', wear_rough=0.2, edge=1.2, patch=1.0, scratch=1.0, dirt=1.2, rust=0.15, pits=0.5, seed=1703)
    M['rub'] = worn('dio_rub', '#1e1f20', '#18191a', metal=0.0, rough=0.75, wear='#3e4042', wear_metal=0.0, wear_rough=0.7, edge=0.8, patch=0.4, scratch=0.3, dirt=0.6, seed=1705)
    M['cu'] = worn('dio_cu', '#9a5a32', '#844a28', metal=1.0, rough=0.35, wear='#d08a5a', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.3, dirt=0.6, seed=1707)
    M['cell'] = worn('dio_cell', '#4a4c4e', '#404244', metal=0.5, rough=0.5, wear='#8a8c8e', edge=1.0, patch=0.3, scratch=0.5, dirt=0.6, seed=1709)
    M['cyan'] = simple('GlowCell', '#4ad8e8', 0.3, emit='#4ad8e8')

def rod(p0, p1, r, m, seg=14):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

def V3(px, py, y=0.0): return Vector((X(px), y, Z(py)))

# ------------------------------------------------------------------ rail prongs + pipe pack
def build_rails():
    up = prism('Rails', cp([(12, 118), (72, 116), (100, 122), (515, 122), (520, 158), (100, 160), (72, 150), (40, 140), (12, 128)], 2), 'Y', -6, 6)
    lo = prism('lo', cp([(32, 255), (100, 232), (215, 216), (432, 216), (432, 262), (100, 262), (60, 262)], 2), 'Y', -6, 6)
    for o in (up, lo):
        for sgn in (1, -1):
            kgroove(o, [(110, 140 if o is up else 240), (500 if o is up else 420, 140 if o is up else 240)], sgn, 6, 1.0, 0.6)
    cut(up, *[box('c', X(16 + 22 * k + 10), X(16 + 22 * k), -8, 8, Z(128 + 3 * k), Z(118)) for k in range(3)])
    cut(lo, *[box('c', X(40 + 26 * k + 14), X(40 + 26 * k), -8, 8, Z(262), Z(250 - 4 * k)) for k in range(3)])
    parts = [mat(bevel(up, 0.6, 2), M['st']), mat(bevel(lo, 0.6, 2), M['st'])]
    pk = prism('pk', cp([(330, 168), (520, 168), (520, 268), (330, 268)], 3), 'Y', -12, 12)
    parts.append(mat(bevel(pk, 0.8, 2), M['st']))
    parts.append(mat(bevel(box('face', X(358), X(325), -13, 13, Z(258), Z(170)), 0.6, 2), M['ol']))
    for k in range(4):
        for j in range(2):
            parts.append(mat(box('pin', X(332), X(326), -6 + 6 * j - 1.2, -6 + 6 * j + 1.2, Z(180 + 8 * k) - 1.2, Z(180 + 8 * k) + 1.2), M['dark']))
    for zz in (182, 196, 210):
        parts.append(rod(V3(360, zz, 13), V3(520, zz, 13), 4.0, M['st']))
        parts.append(rod(V3(360, zz, -13), V3(520, zz, -13), 4.0, M['st']))
    for x in (420, 470):
        parts.append(mat(lathe('ring', [(X(x + 10), 0), (X(x + 10), 15), (X(x), 15), (X(x), 0)], 24, (0, Z(196))), M['st']))
    parts.append(mat(cyl('spk', P(385, 192), 6, 12.5, 14, 'Y', 20), M['dark']))
    return join('Rails', parts)

# ------------------------------------------------------------------ coil on top (coupling, rubber wrap, copper leads)
def build_coil():
    zc = Z(138)
    parts = [mat(lathe('Coil', [(X(600), 0), (X(600), 16), (X(560), 16), (X(552), 12), (X(515), 12), (X(515), 0)], 32, (0, zc)), M['st'])]
    parts.append(mat(lathe('wrap', [(X(840), 0), (X(840), 24), (X(820), 26), (X(620), 26), (X(600), 23), (X(600), 0)], 36, (0, zc)), M['rub']))
    for x in (650, 700, 750):
        parts.append(mat(lathe('band', [(X(x + 8), 0), (X(x + 8), 27), (X(x), 27), (X(x), 0)], 36, (0, zc)), M['rub']))
    for k in range(6):
        a = 0.6 + 0.35 * k
        parts.append(rod(V3(760, 120 + 6 * k, 22 * cos(a)), V3(840, 128 + 5 * k, 18 * cos(a + 0.4)), 1.4, M['cu'], 8))
    return join('Coil', parts)

# ------------------------------------------------------------------ body
BODY = [(435, 240), (585, 168), (875, 160), (1035, 160), (1240, 158), (1250, 104), (1328, 102), (1330, 310), (1300, 316), (1078, 312), (1040, 268), (640, 270), (560, 272)]
def build_body():
    b = prism('Body', cp(BODY, 6), 'Y', -HW, HW)
    win = stadium(X(830), Z(230), 380 * MMPX, 70 * MMPX, 12)
    cs = []
    for sgn in (1, -1):
        cs.append(_flat_prism('c', win, 'Y', *yy(sgn, HW - 13, HW + 3)))
        kgroove(b, [(450, 236), (590, 172), (1030, 172)], sgn, HW, 1.2, 0.8)
        kgroove(b, [(880, 162), (880, 200)], sgn, HW, 1.0, 0.7)
    cut(b, *cs)
    parts = [mat(bevel(b, 1.4, 2), M['ol'])]
    parts.append(mat(box('wback', X(1015), X(645), -HW + 13, HW - 13, Z(264), Z(196)), M['dark']))
    for sgn in (1, -1):
        for k in range(7):
            yy0 = sgn * (HW - 11 + (k % 3) * 1.6)
            parts.append(rod(V3(650, 222 + 5 * k, yy0), V3(1010, 228 + 4 * k, yy0), 2.6 if k % 2 else 1.6, M['rub'] if k % 3 else M['cu'], 8))
        parts.append(kplate([(790, 212), (885, 212), (885, 238), (790, 238)], sgn, HW - 11, 4.0, M['dark'], ch=2))
        for k in range(4):
            parts.append(mat(box('cn', X(810 + 18 * k + 10), X(810 + 18 * k), *yy(sgn, HW - 7.2, HW - 6.6), Z(232), Z(218)), M['steel']))
        for x0, x1 in ((725, 790), (885, 950)):
            parts.append(kplate([(x0, 216), (x1, 216), (x1, 224), (x0, 224)], sgn, HW - 11, 4.0, M['st'], ch=1))
        parts.append(kplate([(1135, 185), (1300, 185), (1300, 245), (1135, 245)], sgn, HW, 1.2, M['ol'], ch=4))
        for x in (1160, 1290):
            parts.append(screw('bs', P(x, 210), 3.0, *yy(sgn, HW + 1.2, HW + 2.0), M['steel']))
        parts.append(kplate([(1255, 108), (1322, 108), (1322, 300), (1255, 300)], sgn, HW, 1.0, M['ol'], ch=4))
    for k in range(3):                                                # rear-deck capacitor cells
        x0 = 1045 + 62 * k
        parts.append(mat(bevel(prism('cap', cp([(x0, 158), (x0 + 50, 158), (x0 + 55, 130), (x0 + 45, 118), (x0 + 10, 118), (x0, 128)], 4), 'Y', -10, 10), 0.6, 2), M['cell']))
        parts.append(mat(box('cg', X(x0 + 42), X(x0 + 12), -10.4, 10.4, Z(124), Z(119)), M['cyan']))
    return join('Body', parts)

# ------------------------------------------------------------------ optic
def build_optic():
    parts = [mat(bevel(prism('Optic', cp([(860, 160), (990, 160), (985, 128), (900, 115), (860, 125)], 4), 'Y', -12, 12), 0.6, 2), M['ol'])]
    fr = prism('fr', cp([(786, 34), (840, 22), (872, 102), (818, 112)], 4), 'Y', -14, 14)
    inner = [(-10, OZ - 14), (10, OZ - 14), (10, OZ + 14), (-10, OZ + 14)]
    cut(fr, prism('c', chamfer_poly(inner, 2), 'X', X(900), X(760)))
    parts.append(mat(bevel(fr, 0.6, 2), M['ol']))
    parts.append(mat(bevel(box('hinge', X(880), X(830), -12, 12, Z(122), Z(100)), 0.5, 2), M['ol']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('knob', P(950, 122), 11, *yy(sgn, 12, 19), 'Y', 28), 0.6, 2), M['ol']))
        parts.append(mat(cyl('kc', P(950, 122), 6, *yy(sgn, 19, 20), 'Y', 20), M['st']))
    parts.append(mat(bevel(cyl('knob2', P(905, 108), 7, -16, 16, 'Y', 20), 0.5, 1), M['ol']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ hand-guard grip, pistol grip, mag, power cells
def build_fore():
    f = prism('Fore', cp([(568, 272), (712, 280), (800, 556), (812, 582), (690, 586), (668, 562), (598, 340), (572, 300)], 6), 'Y', -14, 14)
    parts = [mat(bevel(f, 1.6, 3), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(590, 338), (690, 330), (770, 560), (680, 572)], sgn, 14, 1.6, M['st'], ch=6))
        for x, y in ((672, 388), (735, 555)):
            parts.append(screw('fs', P(x, y), 3.2, *yy(sgn, 15.6, 16.4), M['steel']))
    parts.append(mat(bevel(prism('link', cp([(795, 556), (910, 552), (910, 572), (800, 580)], 2), 'Y', -6, 6), 0.6, 2), M['ol']))
    return join('Fore', parts)

GRIP = [(898, 258), (992, 258), (998, 330), (1016, 420), (1012, 500), (990, 560), (905, 566), (900, 420)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -15, 15)
    parts = [mat(bevel(g, 2.6, 3), M['rub'])]
    for sgn in (1, -1):
        for k in range(5):
            kgroove(g, [(908, 300 + 50 * k), (990, 300 + 50 * k)], sgn, 15, 1.4, 0.8)
    return join('Grip', parts)

def build_mag():
    m = prism('Mag', cp([(915, 560), (985, 560), (985, 712), (915, 712)], 4), 'Y', -12, 12)
    parts = [mat(bevel(m, 1.2, 2), M['st'])]
    parts.append(mat(bevel(box('pad', X(990), X(910), -13, 13, Z(716), Z(700)), 0.8, 2), M['dark']))
    return join('Mag', parts)

def build_cells():
    parts = []
    for k in range(3):
        x0 = 1095 + 58 * k
        c = prism('Cells' if k == 0 else 'cl', cp([(x0, 280), (x0 + 48, 280), (x0 + 70, 470), (x0 + 22, 478)], 4), 'Y', -12, 12)
        parts.append(mat(bevel(c, 0.8, 2), M['cell']))
        parts.append(mat(prism('cb', cp([(x0 + 15, 400), (x0 + 62, 398), (x0 + 70, 470), (x0 + 22, 478)], 3), 'Y', -12.4, 12.4), M['cu']))
        parts.append(mat(prism('lbl', cp([(x0 + 28, 430), (x0 + 40, 430), (x0 + 42, 446), (x0 + 30, 446)], 1), 'Y', -12.8, 12.8), M['brass'] if 'brass' in M else M['cu']))
    br = prism('br', cp([(1062, 360), (1235, 340), (1248, 398), (1075, 418)], 4), 'Y', -16, 16)
    parts.append(mat(bevel(br, 1.0, 2), M['ol']))
    parts.append(mat(bevel(prism('hang', cp([(1065, 300), (1100, 300), (1100, 380), (1065, 385)], 3), 'Y', -12, 12), 0.8, 2), M['ol']))
    return join('Cells', parts)

def build_all():
    materials()
    O = {}
    O['Rails'] = build_rails(); O['Coil'] = build_coil(); O['Body'] = build_body(); log('upper')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(829), X(828)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(850), X(849.8), 'X', 12), M['dot'])])
    O['Fore'] = build_fore(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Cells'] = build_cells(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(862, 284), (882, 284), (890, 318), (882, 350), (868, 350), (872, 318)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['st'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('SR-V114389', 60), lambda u, v, s=sgn: (X(1050) - s * u, s * (HW + 0.15), Z(248) + v)))
        d.append(place(text_mesh('DAIO // JF FOUNDRY', 64), lambda u, v, s=sgn: (X(1190) - s * u, s * (HW + 1.35), Z(232) + v)))
        d.append(place(text_mesh('POWERPACK 3X', 40), lambda u, v, s=sgn: (X(1160) - s * u, s * 16.15, Z(392) + v)))
        d.append(place(text_mesh('MOD-11 // JF', 46), lambda u, v, s=sgn: (X(680) - s * u, s * 15.75, Z(470) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(850), 1), round(OZ, 1))
    return finish(O, 'Daio', dict(Decals='Body', OpticLens='Optic', OpticDot='Optic'),
                  {'Trigger': P3(870, 284), 'Mag': P3(950, 560)})

run(build_all, 'dio')
