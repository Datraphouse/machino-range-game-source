# TRAINING WHEELS bullpup marksman rifle (Uncommon Grade). Ref: Uncommon Grade/Training Wheels.jpg (front-left 3/4, tilted; sheared
# y' = y + 0.075 x, columns squashed about the bore 0.88 -> 1.0 -> refs/uncommon/trw_grid.png). Muzzle px 12, bore y 222, 1343 px -> 913 mm.
# Identity: ported brake + ringed collar on a long bare barrel, dark front cap with a barrel window, brown top cover with gear badge,
# slots and an LED readout, copper twisted cables in a side channel, wide dark lower hull, dark rear top block with slot, boxy optic with
# side turrets and eyepiece, thumbhole grip with brown overlay, long trigger-guard strut, box mag, brown diagonal brace, tall butt plate.
# Original marks: "JF FOUNDRY", "TRAINING WHEELS // SR-1", gear-star badge. 3D form: cover (HW 25) sits on a wider hull (HW 30).
import os
GID, ASSETS, GLB = 'trw', 'assets_uc_trw', 'trw.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 12, 222, 0.68
C0 = (-0.45, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.25, 1.6, 0.4), C0),
         'q_front_hi': (rel(1.35, 1.2, 0.95), C0), 'q_rear_hi': (rel(-1.4, 1.15, 1.05), C0),
         'q_front_low': (rel(1.3, -1.4, -0.55), C0), 'q_rear_right': (rel(-1.3, -1.6, 0.45), C0),
         'front': (rel(2.8, 0.0, 0.0), C0), 'rear': (rel(-2.8, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.8), C0), 'under': (rel(0.0, 0.002, -2.8), C0)}
GROUPS = {'upper': ['Barrel', 'Cover', 'Frame', 'Rear', 'Rail', 'Optic', 'Cables', 'Decals'], 'lower': ['Lower', 'Grip', 'Guard', 'Brace', 'Butt'],
          'attach': ['Mag', 'Trigger', 'Glow']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(62)
HC, HL = 25.0, 30.0       # top cover / lower hull half widths

def materials():
    base_materials()
    M['br'] = worn('trw_br', '#6a5444', '#5f4b3d', metal=0.35, rough=0.48, wear='#b8aa9c', wear_rough=0.3, edge=1.5, patch=0.5, scratch=0.8, dirt=0.5, seed=3201)
    M['dk'] = worn('trw_dk', '#303336', '#2a2d30', metal=0.5, rough=0.46, wear='#8e9398', wear_rough=0.28, edge=1.4, patch=0.4, scratch=0.7, dirt=0.5, seed=3203)
    M['gm'] = worn('trw_gm', '#36383a', '#2f3133', metal=1.0, rough=0.38, wear='#8f9397', wear_rough=0.22, edge=1.2, patch=0.3, scratch=0.5, dirt=0.5, seed=3205)
    M['pol'] = worn('trw_pol', '#26292c', '#212427', metal=0.0, rough=0.62, wear='#575c60', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=3207)
    M['stip'] = worn('trw_stip', '#2c2f32', metal=0.0, rough=0.84, wear='#64696e', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=3209)
    M['cu'] = worn('trw_cu', '#a0603a', '#8a5030', metal=1.0, rough=0.34, wear='#d8946a', wear_rough=0.2, edge=0.8, patch=0.3, scratch=0.4, dirt=0.4, seed=3211)
    M['led'] = simple('trw_led', '#70ffe0', 0.35, emit='#40ffd0')

# ------------------------------------------------------------------ barrel group
def build_barrel():
    c = (0, 0)
    b = lathe('Barrel', [(X(12), 0), (X(12), 15.5), (X(16), 17.5), (X(106), 17.5), (X(110), 15.5), (X(110), 0)], 40, c)
    cut(b, cyl('c', c, 7.5, X(120), X(0), 'X', 24))
    holes = []
    for k in range(4):
        x = X(30 + 22 * k)
        for zc in (-8, 0, 8):
            holes.append(cyl('c', (x, zc), 3.1, -25, 25, 'Y', 12))
    cut(b, *holes)
    parts = [mat(bevel(b, 0.5, 1), M['gm'])]
    ring = [(X(160), 0), (X(160), 11)]
    for k in range(5):
        x0 = 156 - 9 * k
        ring += [(X(x0), 13.5), (X(x0 - 5), 13.5), (X(x0 - 6), 11.5)]
    ring += [(X(112), 11.5), (X(112), 0)]
    parts.append(mat(lathe('rings', ring, 36, c), M['gm']))
    parts.append(mat(cyl('brl', c, 9.5, X(700), X(158), 'X', 32), M['gm']))
    parts.append(mat(bevel(cyl('clamp', c, 15, X(570), X(525), 'X', 8), 1.0, 1), M['dk']))
    parts.append(mat(lathe('gas', [(X(680), 0), (X(680), 14.5), (X(600), 14.5), (X(592), 12.5), (X(578), 12.5), (X(578), 0)], 32, c), M['gm']))
    return join('Barrel', parts)

# ------------------------------------------------------------------ upper
COVER = [(468, 130), (700, 124), (712, 112), (1058, 112), (1064, 143), (1302, 143), (1302, 178), (1005, 178), (1000, 196), (690, 196), (680, 188), (468, 188)]
def build_cover():
    c = tprism('Cover', cp(COVER, 4), HC, top=9, bot=3, ends=4)
    for sgn in (1, -1):
        kgroove(c, [(482, 163), (668, 163)], sgn, HC, 2.2, 1.4)
        kgroove(c, [(1070, 160), (1295, 160)], sgn, HC, 1.0, 0.7)
    pocket(c, [(770, 139), (826, 139), (826, 148), (770, 148)], HC, depth=3, ch=4)
    pocket(c, [(770, 157), (826, 157), (826, 166), (770, 166)], HC, depth=3, ch=4)
    parts = [mat(bevel(c, 1.0, 2), M['br'])]
    for sgn in (1, -1):
        parts.append(kplate([(835, 139), (1005, 139), (1005, 173), (835, 173)], sgn, HC, 1.8, M['dk'], ch=3))
        for cx in (930, 945):
            parts.append(mat(bevel(box('btn', X(cx + 5), X(cx - 5), *yy(sgn, HC + 1.8, HC + 3.6), Z(160), Z(150)), 0.4, 1), M['gm']))
        parts.extend(gear_badge(712, 155, sgn, HC + 0.05, 12.0, M['wh']))
        for x, y in ((805, 128), (1050, 150), (480, 140)):
            parts.append(kpin((x, y), sgn, HC, 2.2, M['steel']))
    return join('Cover', parts)

def build_frame():
    f = tprism('Frame', cp([(449, 122), (480, 122), (480, 304), (449, 304)], 3), 27.0, top=11, bot=9, ends=4)
    cut(f, cyl('c', (0, 0), 11, X(500), X(430), 'X', 24))
    parts = [mat(bevel(f, 0.8, 2), M['dk'])]
    parts.append(mat(bevel(tprism('strip', cp([(456, 116), (698, 112), (700, 126), (456, 130)], 2), 19.0, top=4, bot=0, ends=2), 0.6, 1), M['dk']))
    for zc in (165, 285):
        r = _flat_prism('loop', [(X(446) + 7 * cos(2 * pi * i / 16), Z(zc) + 7 * sin(2 * pi * i / 16)) for i in range(16)], 'Y', -3, 3)
        cut(r, _flat_prism('c', [(X(446) + 3.5 * cos(2 * pi * i / 16), Z(zc) + 3.5 * sin(2 * pi * i / 16)) for i in range(16)], 'Y', -5, 5))
        parts.append(mat(bevel(r, 0.5, 1), M['gm']))
    return join('Frame', parts)

def build_rear():
    r = tprism('Rear', cp([(1050, 100), (1250, 98), (1300, 128), (1302, 145), (1050, 145)], 4), 19.0, top=7, bot=0, ends=4)
    cut(r, box('c', X(1165), X(1095), -8, 8, Z(118), Z(80)))
    parts = [mat(bevel(r, 0.8, 2), M['dk'])]
    lev = tprism('lev', cp([(1110, 104), (1150, 104), (1172, 128), (1132, 128)], 2), 6.0, top=2, bot=0, ends=1)
    parts.append(mat(bevel(lev, 0.5, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(1065, 112), (1100, 112), (1100, 125), (1065, 125)], sgn, 19.0, 2.0, M['gm'], ch=2))
    return join('Rear', parts)

def build_rail():
    r = tprism('Rail', cp([(700, 104), (1062, 104), (1062, 114), (700, 114)], 1.5), 11.0, top=2, bot=0, ends=1)
    for k in range(17):
        cut(r, box('c', X(712 + 20 * k + 7), X(712 + 20 * k), -13, 13, Z(109), Z(98)))
    return mat(bevel(r, 0.4, 1), M['gm'])

def build_optic():
    o = tprism('Optic', cp([(828, 70), (858, 34), (900, 22), (1040, 22), (1050, 30), (1050, 96), (1040, 102), (840, 102), (828, 92)], 5), 22.0, top=11, bot=4, ends=6)
    cut(o, box('c', X(1100), X(800), -14, 14, OZ - 13, OZ + 13))
    parts = [mat(bevel(o, 0.8, 2), M['dk'])]
    ep = [(X(1046), 0), (X(1046), 19)]
    for k in range(6):
        x0 = 1050 + 6 * k
        ep += [(X(x0), 21.5), (X(x0 + 3), 21.5), (X(x0 + 3.5), 19.5)]
    ep += [(X(1086), 19.5), (X(1088), 16), (X(1088), 0)]
    eyep = lathe('ep', ep, 40, (0, OZ))
    cut(eyep, cyl('c', (0, OZ), 13, X(1100), X(1040), 'X', 32))
    parts.append(mat(eyep, M['gm']))
    for cx, r in ((978, 12.0), (1030, 10.5)):
        k = cyl('knob', P(cx, 64), r, 21, 31, 'Y', 28)
        for i in range(14):
            a = 2 * pi * i / 14
            cut(k, cyl('c', (X(cx) + r * cos(a), Z(64) + r * sin(a)), 1.4, 24, 33, 'Y', 8))
        parts.append(mat(bevel(k, 0.5, 1), M['gm']))
        parts.append(mat(cyl('kc', P(cx, 64), r * 0.55, 30, 32.5, 'Y', 20), M['dk']))
    parts.append(mat(bevel(tprism('mount', cp([(880, 96), (1032, 96), (1032, 106), (880, 106)], 2), 16.0, top=2, bot=0, ends=2), 0.5, 1), M['dk']))
    for sgn in (1, -1):
        for x in (905, 1005):
            parts.append(kpin((x, 101), sgn, 16, 2.4, M['steel']))
        parts.append(kplate([(840, 72), (862, 44), (900, 34), (900, 80), (850, 92)], sgn, 22.0, 1.2, M['dk'], ch=2))
    return join('Optic', parts)

def build_cables():
    parts = []
    for sgn in (1, -1):
        y = sgn * (HL - 4.0)
        for k, (ph, amp) in enumerate(((0.0, 6.0), (2.1, 5.0), (4.2, 4.0))):
            pts = []
            for i in range(14):
                t = i / 13; px = 700 + 290 * t; py = 205 - 6 * t + amp * 1.6 * sin(ph + t * 2 * pi * 1.5)
                pts.append((X(px), y + sgn * (1.5 + 2.2 * sin(pi * t) + 1.0 * cos(ph + t * 9)), Z(py)))
            parts.append(tube_path('cab', pts, 2.8, M['cu'], 10))
        for cx in (700, 990):
            parts.append(mat(bevel(cyl('fer', P(cx, 204), 5.5, *yy(sgn, HL - 9, HL - 1), 'Y', 16), 0.4, 1), M['gm']))
        parts.append(mat(bevel(box('band', X(866), X(856), *yy(sgn, HL - 8, HL + 0.5), Z(214), Z(193)), 0.5, 1), M['pol']))
    return join('Cables', parts)

# ------------------------------------------------------------------ lower hull, grip, guard, brace, mag, butt
LOWER = [(452, 200), (470, 196), (1302, 180), (1302, 286), (1110, 294), (960, 258), (880, 262), (860, 300), (470, 304), (452, 294)]
TH = (1058, 274, 24)
def build_lower():
    l = tprism('Lower', cp(LOWER, 5), HL, top=0, bot=9, ends=6)
    through(l, [(482, 196), (682, 196), (682, 246), (482, 246)], ch=6)
    pocket(l, [(688, 192), (1004, 186), (1004, 222), (688, 224)], HL, depth=6.0, ch=4)
    pocket(l, [(1010, 200), (1085, 199), (1085, 208), (1010, 209)], HL, depth=3.0, sides=(1,), ch=2)
    cut(l, cyl('c', P(TH[0], TH[1]), TH[2] * MMPX, -60, 60, 'Y', 32))
    for sgn in (1, -1):
        kgroove(l, [(490, 285), (850, 285)], sgn, HL, 1.0, 0.6)
        kgroove(l, [(1010, 230), (1295, 226)], sgn, HL, 1.2, 0.8)
        kgroove(l, [(1130, 180), (1130, 280)], sgn, HL, 1.0, 0.6)
    parts = [mat(bevel(l, 1.2, 2), M['dk'])]
    for sgn in (1, -1):
        parts.append(kplate([(500, 250), (840, 250), (850, 296), (500, 298)], sgn, HL, 2.6, M['dk'], ch=4))
        parts.append(kplate([(1150, 190), (1290, 188), (1290, 222), (1150, 222)], sgn, HL, 1.8, M['dk'], ch=3))
        for x, y in ((610, 262), (705, 262), (820, 262), (1105, 240), (1205, 240), (1285, 240), (970, 240)):
            parts.append(kpin((x, y), sgn, HL + (2.6 if 500 < x < 850 else 0), 2.4, M['steel']))
    parts.append(mat(bevel(cyl('ch', P(1035, 204), 6.5, HL - 3, HL + 10, 'Y', 18), 0.8, 1), M['gm']))
    parts.append(mat(bevel(cyl('ch2', P(1035, 204), 4.0, HL + 9, HL + 13, 'Y', 14), 0.5, 1), M['gm']))
    return join('Lower', parts)

def build_grip():
    g = tprism('Grip', cp([(955, 256), (1105, 256), (1100, 330), (1085, 395), (1060, 420), (1000, 425), (988, 400), (978, 360), (965, 330), (955, 300)], 6), 16.0, top=0, bot=4, ends=7)
    cut(g, cyl('c', P(TH[0], TH[1]), TH[2] * MMPX, -40, 40, 'Y', 32))
    parts = [mat(bevel(g, 1.0, 2), M['pol'])]
    for sgn in (1, -1):
        pl = _flat_prism('gp', cp([(992, 262), (1106, 262), (1100, 322), (1076, 402), (1044, 406), (1032, 335), (1002, 302)], 4), 'Y', *yy(sgn, 15.5, 18.6))
        cut(pl, cyl('c', P(TH[0], TH[1]), TH[2] * MMPX + 3, -40, 40, 'Y', 32))
        parts.append(mat(bevel(pl, 0.8, 2), M['br']))
        parts.append(kplate([(964, 332), (1000, 332), (1012, 400), (992, 408), (976, 370)], sgn, 16.0, 2.0, M['stip'], ch=4))
        for x, y in ((1040, 380), (1052, 390), (1064, 380)):
            parts.append(kpin((x, y), sgn, 18.6, 1.4, M['dk']))
    return join('Grip', parts)

def build_guard():
    g = tprism('Guard', cp([(854, 298), (886, 298), (952, 402), (1000, 402), (1000, 434), (938, 438), (920, 424)], 6), 9.0, top=3, bot=3, ends=3)
    return mat(bevel(g, 0.8, 2), M['dk'])

def build_brace():
    b = tprism('Brace', cp([(1088, 384), (1250, 258), (1264, 268), (1264, 290), (1108, 406)], 4), 18.5, top=4, bot=3, ends=3)
    parts = [mat(bevel(b, 0.8, 2), M['br'])]
    for sgn in (1, -1):
        parts.append(kpin((1238, 280), sgn, 18.5, 2.2, M['steel']))
    return join('Brace', parts)

def build_mag():
    m = tprism('Mag', cp([(1090, 294), (1205, 294), (1200, 446), (1095, 446)], 4), 15.0, top=0, bot=4, ends=6)
    for sgn in (1, -1):
        cut(m, _flat_prism('c', cp([(1118, 330), (1170, 330), (1150, 415), (1138, 415)], 2), 'Y', *yy(sgn, 12.5, 18)))
        kgroove(m, [(1104, 310), (1104, 440)], sgn, 15.0, 1.0, 0.6)
    parts = [mat(bevel(m, 0.8, 2), M['dk'])]
    parts.append(mat(bevel(box('mb', X(1208), X(1088), -16.5, 16.5, Z(452), Z(440)), 0.8, 2), M['gm']))
    return join('Mag', parts)

def build_butt():
    b = tprism('Butt', smooth(PP([(1296, 116), (1338, 118), (1354, 134), (1354, 310), (1336, 324), (1296, 320)]), 1), 26.0, top=11, bot=9, ends=7)
    parts = [mat(bevel(b, 0.8, 2), M['pol'])]
    for k in range(11):
        parts.append(mat(box('rb', X(1358), X(1352), -22, 22, Z(140 + 16 * k + 6), Z(140 + 16 * k)), M['pol']))
    r = _flat_prism('sling', [(X(1272) + 8 * cos(2 * pi * i / 16), Z(292) + 8 * sin(2 * pi * i / 16)) for i in range(16)], 'Y', -3, 3)
    cut(r, _flat_prism('c', [(X(1272) + 4.5 * cos(2 * pi * i / 16), Z(292) + 4.5 * sin(2 * pi * i / 16)) for i in range(16)], 'Y', -5, 5))
    parts.append(mat(bevel(r, 0.5, 1), M['gm']))
    return join('Butt', parts)

def build_all():
    materials()
    M['wh'] = simple('trw_white', '#e2e2dc', 0.5)
    O = {}
    O['Barrel'] = build_barrel(); O['Cover'] = build_cover(); O['Frame'] = build_frame(); O['Rear'] = build_rear(); O['Rail'] = build_rail(); log('upper')
    O['Optic'] = build_optic()
    O['OpticLens'] = mat(box('OpticLens', X(952), X(950), -13.5, 13.5, OZ - 12.5, OZ + 12.5), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.7, X(951.2), X(950.8), 'X', 12), M['dot'])])
    O['Cables'] = build_cables(); log('optic')
    O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Guard'] = build_guard(); O['Brace'] = build_brace(); O['Mag'] = build_mag(); O['Butt'] = build_butt(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(928, 262), (940, 262), (945, 280), (939, 300), (931, 298), (935, 280)]), 1), 'Y', -2.8, 2.8), 0.4, 2), M['gm'])
    g = []
    for sgn in (1, -1):
        g.append(mat(box('Glow', X(882), X(846), *yy(sgn, HC + 1.8, HC + 2.3), Z(166), Z(146)), M['led']))
        for cx in (963, 975):
            g.append(mat(box('Glow', X(cx + 4), X(cx - 4), *yy(sgn, HC + 1.8, HC + 2.6), Z(150), Z(146)), M['led']))
    O['Glow'] = join('Glow', g)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF FOUNDRY', 44), lambda u, v, s=sgn: (X(530) - s * u, s * (HL + 2.75), Z(270) + v)))
        d.append(place(text_mesh('TRAINING WHEELS // SR-1', 92), lambda u, v, s=sgn: (X(530) - s * u, s * (HL + 2.75), Z(284) + v)))
        d.append(place(text_mesh('JF-TRW-11  LOT 4471', 60), lambda u, v, s=sgn: (X(1160) - s * u, s * (HL + 1.95), Z(205) + v)))
        d.extend(gear_badge(512, 276, sgn, HL + 2.65, 6.0, M['decal']))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(951), 1), round(OZ, 1))
    return finish(O, 'TrainingWheels', dict(Decals='Lower', OpticLens='Optic', OpticDot='Optic', Glow='Cover'),
                  {'Trigger': P3(932, 262), 'Mag': P3(1148, 294)})

run(build_all, 'trw')
