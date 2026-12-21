# WAR MACHINE bullpup carbine (Uncommon Grade). Ref: Uncommon Grade/War Machine.jpg (front-left 3/4, tilted; sheared y' = y + 0.095 x,
# columns squashed about the bore 0.84 -> 1.0 -> refs/uncommon/wmc_grid.png). Muzzle px 8, bore y 297, 1322 px -> 793 mm.
# Identity: perforated round suppressor, slate body with a front sling loop, round olive top tube with a domed nose, olive rear shroud
# with orange chevrons and a top rail + mini red dot, slotted dark polymer handguard with a ribbed belly, angled foregrip, olive lower
# with a wide trigger-guard loop, grip with dark insert, raked olive mag with X ribs, slate stock block with olive badge plate, rotary
# side knob, paddle butt. Original marks (eagles replaced): gear badges, "JF FOUNDRY", "SER 114389".
import os
GID, ASSETS, GLB = 'wmc', 'assets_uc_wmc', 'wmc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 297, 0.6
C0 = (-0.4, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.3, 0.0), C0), 'hero': (rel(1.1, 1.4, 0.38), C0),
         'q_front_hi': (rel(1.2, 1.05, 0.85), C0), 'q_rear_hi': (rel(-1.25, 1.0, 0.95), C0),
         'q_front_low': (rel(1.15, -1.25, -0.5), C0), 'q_rear_right': (rel(-1.15, -1.4, 0.4), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.5), C0), 'under': (rel(0.0, 0.002, -2.5), C0)}
GROUPS = {'upper': ['Supp', 'Body', 'Tube', 'Shroud', 'Optic', 'Decals'], 'lower': ['Hand', 'Fore', 'Lower', 'Grip', 'Guard', 'Stock', 'Butt'],
          'attach': ['Mag', 'Trigger', 'Glow']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(100)
HB = 28.0

def materials():
    base_materials()
    M['ol'] = worn('wmc_ol', '#5b5c46', '#535440', metal=0.3, rough=0.5, wear='#b2b2a2', wear_rough=0.3, edge=1.5, patch=0.5, scratch=0.8, dirt=0.5, seed=3401)
    M['sl'] = worn('wmc_sl', '#4e5864', '#47505c', metal=0.45, rough=0.44, wear='#aeb8c2', wear_rough=0.28, edge=1.5, patch=0.4, scratch=0.8, dirt=0.5, seed=3403)
    M['gm'] = worn('wmc_gm', '#45443e', '#3c3b36', metal=1.0, rough=0.4, wear='#a8a698', wear_rough=0.22, edge=1.3, patch=0.5, scratch=0.6, dirt=0.6, seed=3405)
    M['pol'] = worn('wmc_pol', '#2a2d30', '#25282a', metal=0.0, rough=0.62, wear='#5a5f63', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=3407)
    M['stip'] = worn('wmc_stip', '#25282a', metal=0.0, rough=0.85, wear='#5a5f63', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=3409)
    M['or'] = worn('wmc_or', '#b0533a', '#9c4733', metal=0.2, rough=0.5, wear='#d8a08a', wear_rough=0.4, edge=1.2, patch=0.4, scratch=0.6, dirt=0.4, seed=3411)
    M['wh'] = simple('wmc_white', '#e0e2e2', 0.5)
    M['led'] = simple('wmc_led', '#60ff70', 0.3, emit='#40ff50')

def rod(p0, p1, r, m, seg=10):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

# ------------------------------------------------------------------ suppressor
def build_supp():
    s = lathe('Supp', [(X(8), 0), (X(8), 21.5), (X(12), 23), (X(340), 23), (X(346), 21), (X(346), 0)], 40, (0, 0))
    cut(s, cyl('c', (0, 0), 18.5, X(352), X(2), 'X', 40))
    holes = []
    for k in range(12):
        x = X(40 + 25 * k)
        for j in range(6):
            a = 2 * pi * j / 6 + (pi / 6 if k % 2 else 0)
            d = Vector((0, cos(a), sin(a)))
            holes.append(rod((x, d.y * 12, d.z * 12), (x, d.y * 30, d.z * 30), 4.6, M['gm'], 12))
    cut(s, *holes)
    parts = [mat(bevel(s, 0.5, 1), M['gm'])]
    parts.append(mat(cyl('core', (0, 0), 8.0, X(360), X(20), 'X', 20), M['dark']))
    parts.append(mat(lathe('cap', [(X(10), 8), (X(10), 18.5), (X(22), 18.5), (X(22), 8)], 32, (0, 0)), M['gm']))
    return join('Supp', parts)

# ------------------------------------------------------------------ upper body, top tube, rear shroud, optic
BODY = [(320, 200), (345, 186), (840, 182), (1060, 186), (1062, 292), (700, 296), (380, 300), (380, 362), (334, 362), (320, 346)]
def build_body():
    b = tprism('Body', cp(BODY, 5), HB, top=10, bot=4, ends=7)
    pocket(b, [(726, 220), (892, 220), (892, 244), (726, 244)], HB, depth=3.5, ch=10)
    cut(b, cyl('c', (0, 0), 23.5, X(400), X(300), 'X', 32))
    parts = [mat(bevel(b, 1.0, 2), M['sl'])]
    for sgn in (1, -1):
        grill = _flat_prism('gr', cp([(732, 225), (886, 225), (886, 239), (732, 239)], 6), 'Y', *yy(sgn, HB - 3.5, HB - 1.5))
        cut(grill, *[cyl('c', P(742 + 8 * i, 232), 2.2, *yy(sgn, HB - 5, HB), 'Y', 8) for i in range(18)])
        parts.append(mat(bevel(grill, 0.3, 1), M['pol']))
        parts.append(kplate([(345, 205), (680, 200), (700, 215), (700, 230), (345, 232)], sgn, HB, 2.6, M['sl'], ch=4))
        for pts in ([(780, 265), (800, 255), (750, 292), (730, 292)], [(560, 245), (590, 245), (560, 270), (530, 270)]):
            parts.append(kplate(pts, sgn, HB, 0.5, M['or'], ch=0.5))
        for k in range(2):
            parts.append(kplate([(1020, 282 + 12 * k), (1040, 292 + 12 * k), (1060, 282 + 12 * k), (1060, 288 + 12 * k), (1040, 298 + 12 * k), (1020, 288 + 12 * k)], sgn, HB, 0.6, M['ol'], ch=0.3))
        for x, y in ((330, 330), (560, 225), (885, 280), (395, 250)):
            parts.append(kpin((x, y), sgn, HB + (2.6 if 345 < x < 700 and y < 232 else 0), 2.4, M['steel']))
    # front sling loop
    loop = _flat_prism('loop', [(X(305) + 14 * cos(2 * pi * i / 20), Z(178) + 22 * sin(2 * pi * i / 20)) for i in range(20)], 'Y', -3.5, 3.5)
    cut(loop, _flat_prism('c', [(X(305) + 9 * cos(2 * pi * i / 20), Z(178) + 17 * sin(2 * pi * i / 20)) for i in range(20)], 'Y', -6, 6))
    cut(loop, box('c', X(340), X(270), -6, 6, Z(205), Z(188)))
    parts.append(mat(bevel(loop, 0.6, 1), M['ol']))
    return join('Body', parts)

def build_tube():
    TZ = Z(158)
    prof = [(X(425), 0), (X(425), 12), (X(428), 17), (X(436), 20.5), (X(448), 22), (X(880), 22), (X(880), 0)]
    t = lathe('Tube', prof, 48, (0, TZ))
    parts = [mat(bevel(t, 0.4, 1), M['ol'])]
    for x in (490, 640, 780):
        for sgn in (1, -1):
            parts.append(mat(bevel(cyl('scr', (X(x), TZ - 4), 3.2, *yy(sgn, 17, 23.5), 'Y', 14), 0.3, 1), M['dark']))
    for x0 in (700, 735):
        parts.append(mat(lathe('band', [(X(x0 + 14), 0), (X(x0 + 14), 22.4), (X(x0), 22.4), (X(x0), 0)], 48, (0, TZ)), M['or']))
    return join('Tube', parts)

def build_shroud():
    s = tprism('Shroud', cp([(840, 182), (860, 128), (1060, 132), (1110, 150), (1168, 172), (1170, 196), (1062, 200), (860, 198)], 5), 24.0, top=12, bot=2, ends=7)
    cut(s, box('c', X(1052), X(880), -16, 16, Z(196), Z(142)))
    parts = [mat(bevel(s, 1.0, 2), M['ol'])]
    for k in range(5):
        parts.append(mat(bevel(box('cell', X(900 + 30 * k + 22), X(900 + 30 * k), -15, 15, Z(190), Z(158)), 0.6, 1), M['pol']))
    for sgn in (1, -1):
        for x0 in (1085, 1105):
            parts.append(kplate([(x0, 160), (x0 + 12, 160), (x0 + 30, 176), (x0 + 12, 192), (x0, 192), (x0 + 18, 176)], sgn, 24.0, 0.5, M['or'], ch=0.3))
    r = tprism('rail', cp([(868, 126), (1052, 126), (1052, 136), (868, 136)], 1.5), 12.0, top=2, bot=0, ends=1)
    for k in range(9):
        cut(r, box('c', X(880 + 20 * k + 8), X(880 + 20 * k), -14, 14, Z(131), Z(120)))
    parts.append(mat(bevel(r, 0.4, 1), M['gm']))
    return join('Shroud', parts)

def build_optic():
    o = tprism('Optic', cp([(880, 125), (885, 100), (905, 80), (935, 80), (955, 100), (958, 125)], 3), 12.0, top=4, bot=0, ends=3)
    cut(o, box('c', X(960), X(875), -9, 9, OZ - 9, OZ + 9))
    parts = [mat(bevel(o, 0.6, 1), M['pol'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('ad', P(940, 112), 3.5, *yy(sgn, 12, 15), 'Y', 12), 0.3, 1), M['gm']))
    return join('Optic', parts)

# ------------------------------------------------------------------ handguard, foregrip, lower, grip, guard
def build_hand():
    h = tprism('Hand', cp([(388, 284), (705, 284), (705, 400), (395, 402)], 6), 30.5, top=4, bot=11, ends=6)
    for sgn in (1, -1):
        for k in range(6):
            kgroove(h, [(440 + 45 * k, 340), (440 + 45 * k, 395)], sgn, 30.5, 3.0, 1.6)
    parts = [mat(bevel(h, 1.0, 2), M['pol'])]
    for sgn in (1, -1):
        pl = _flat_prism('mlok', cp([(400, 290), (700, 290), (700, 330), (400, 330)], 4), 'Y', *yy(sgn, 30.0, 33.0))
        cut(pl, *[_flat_prism('c', cp([(415 + 72 * k, 303), (470 + 72 * k, 303), (470 + 72 * k, 317), (415 + 72 * k, 317)], 6), 'Y', *yy(sgn, 28, 36)) for k in range(4)])
        parts.append(mat(bevel(pl, 0.6, 2), M['pol']))
    return join('Hand', parts)

def build_fore():
    # angled fore grip: rail clamp bar + raked blade with an open window (built from solid pieces, no through-cut)
    parts = [mat(bevel(tprism('bar', cp([(430, 398), (690, 398), (690, 416), (430, 416)], 4), 12.0, top=1, bot=3, ends=4), 0.6, 2), M['pol'])]
    blade = tprism('blade', cp([(600, 414), (690, 414), (652, 492), (616, 496), (606, 470)], 5), 10.0, top=1, bot=3, ends=4)
    parts.append(mat(bevel(blade, 0.8, 2), M['pol']))
    strut = tprism('strut', cp([(470, 414), (520, 414), (612, 470), (606, 486)], 3), 8.0, top=1, bot=2, ends=2)
    parts.append(mat(bevel(strut, 0.6, 2), M['pol']))
    for k in range(4):
        parts.append(mat(bevel(box('rb', X(640 - 9 * k), X(646 - 9 * k), -10.6, 10.6, Z(430 + 16 * k), Z(424 + 16 * k)), 0.4, 1), M['stip']))
    return join('Fore', parts)

LOWER = [(700, 290), (1062, 290), (1062, 345), (1000, 352), (900, 346), (840, 400), (790, 400), (760, 380), (700, 398)]
def build_lower():
    l = tprism('Lower', cp(LOWER, 5), 25.0, top=0, bot=7, ends=6)
    parts = [mat(bevel(l, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        kgroove(l, [(720, 330), (900, 330)], sgn, 25.0, 1.0, 0.6)
        parts.append(kpin((915, 330), sgn, 25.0, 4.5, M['gm']))
    return join('Lower', parts)

def build_grip():
    g = tprism('Grip', smooth(PP([(905, 344), (995, 350), (1000, 420), (995, 530), (950, 536), (930, 470), (915, 410), (900, 370)]), 1), 16.0, top=0, bot=5, ends=8)
    parts = [mat(bevel(g, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(932, 356), (990, 358), (992, 520), (958, 524), (940, 460)], sgn, 16.0, 2.4, M['stip'], ch=6))
    return join('Grip', parts)

def build_guard():
    g = tprism('Guard', cp([(778, 372), (812, 372), (816, 500), (1000, 504), (1000, 532), (800, 532), (782, 518)], 6), 9.0, top=3, bot=3, ends=3)
    return mat(bevel(g, 0.8, 2), M['ol'])

# ------------------------------------------------------------------ stock, butt, mag
def build_stock():
    s = tprism('Stock', cp([(1060, 196), (1168, 196), (1240, 230), (1252, 300), (1250, 400), (1062, 400)], 8), 26.0, top=10, bot=6, ends=7)
    parts = [mat(bevel(s, 1.0, 2), M['sl'])]
    for sgn in (1, -1):
        pl = _flat_prism('pl', cp([(1045, 225), (1222, 225), (1222, 332), (1045, 332)], 6), 'Y', *yy(sgn, 25.0, 29.0))
        cut(pl, _flat_prism('c', cp([(1120, 290), (1180, 290), (1180, 298), (1120, 298)], 3), 'Y', *yy(sgn, 26, 31)))
        parts.append(mat(bevel(pl, 0.8, 2), M['ol']))
        parts.extend(gear_badge(1150, 270, sgn, 29.0, 15.0, M['wh']))
        for x, y in ((1055, 235), (1212, 235), (1055, 322), (1212, 322)):
            parts.append(kpin((x, y), sgn, 29.0, 2.4, M['steel']))
        parts.append(kplate([(1150, 338), (1222, 338), (1222, 380), (1150, 380)], sgn, 26.0, 3.0, M['sl'], ch=4))
    knob = cyl('knob', P(1122, 360), 15, 26, 36, 'Y', 32)
    for i in range(16):
        a = 2 * pi * i / 16
        cut(knob, cyl('c', (X(1122) + 15 * cos(a), Z(360) + 15 * sin(a)), 1.6, 29, 38, 'Y', 8))
    parts.append(mat(bevel(knob, 0.5, 1), M['gm']))
    parts.append(mat(bevel(cyl('kh', P(1122, 360), 7, 35, 40, 'Y', 20), 0.5, 1), M['gm']))
    return join('Stock', parts)

def build_butt():
    b = tprism('Butt', smooth(PP([(1240, 262), (1262, 216), (1305, 208), (1332, 236), (1334, 420), (1305, 442), (1262, 428), (1242, 392)]), 2), 22.0, top=11, bot=9, ends=9)
    parts = [mat(bevel(b, 1.0, 2), M['sl'])]
    for sgn in (1, -1):
        parts.extend(gear_badge(1292, 300, sgn, 22.05, 13.0, M['wh']))
    return join('Butt', parts)

def build_mag():
    m = tprism('Mag', cp([(1008, 398), (1152, 398), (1146, 586), (1004, 552)], 5), 17.0, top=0, bot=4, ends=6)
    pocket(m, [(1025, 420), (1132, 420), (1128, 560), (1022, 535)], 17.0, depth=3.0, ch=6)
    parts = [mat(bevel(m, 0.8, 2), M['ol'])]
    for sgn in (1, -1):
        for a, b in (((1030, 425), (1125, 555)), ((1125, 425), (1030, 530)), ((1030, 480), (1125, 480))):
            parts.append(rod((X(a[0]), sgn * 15.2, Z(a[1])), (X(b[0]), sgn * 15.2, Z(b[1])), 2.4, M['ol']))
        parts.extend(gear_badge(1078, 440, sgn, 14.05, 9.0, M['wh']))
    parts.append(mat(bevel(_flat_prism('mb', cp([(1000, 548), (1150, 582), (1148, 598), (998, 562)], 2), 'Y', -18.5, 18.5), 0.8, 2), M['pol']))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['Body'] = build_body(); O['Tube'] = build_tube(); O['Shroud'] = build_shroud(); log('upper')
    O['Optic'] = build_optic()
    O['OpticLens'] = mat(box('OpticLens', X(921), X(919), -9, 9, OZ - 9, OZ + 9), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(920.2), X(919.8), 'X', 12), M['dot'])])
    O['Hand'] = build_hand(); O['Fore'] = build_fore(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Guard'] = build_guard(); log('lower')
    O['Stock'] = build_stock(); O['Butt'] = build_butt(); O['Mag'] = build_mag(); log('rear')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(852, 346), (866, 346), (872, 368), (865, 394), (856, 392), (860, 368)]), 1), 'Y', -2.8, 2.8), 0.4, 2), M['gm'])
    O['Glow'] = join('Glow', [mat(box('Glow', X(918), X(904), -10, 10, Z(96), Z(84)), M['led'])])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF FOUNDRY', 40), lambda u, v, s=sgn: (X(1268) - s * u, s * 22.15, Z(358) + v)))
        d.append(place(text_mesh('SER 114389', 36), lambda u, v, s=sgn: (X(1268) - s * u, s * 22.15, Z(378) + v)))
        d.append(place(text_mesh('WAR MACHINE // JF-WMC-3', 64), lambda u, v, s=sgn: (X(930) - s * u, s * (HB + 0.15), Z(272) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(920), 1), round(OZ, 1))
    return finish(O, 'WarMachine', dict(Decals='Body', OpticLens='Optic', OpticDot='Optic', Glow='Optic'), {'Trigger': P3(858, 346), 'Mag': P3(1078, 398)})

run(build_all, 'wmc')
