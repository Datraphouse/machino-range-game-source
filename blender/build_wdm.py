# WIDOWMAKER marksman rifle (Rare Grade). Ref: Rare Grade/Widowmaker.jpg, crop 15,140,1360,620, de-sheared k=0.1 (refs/rare/wdm_grid.png).
# 0.83 mm/px, muzzle px 10, bore y 300 -> ~1100 mm.
# Feature list: claw-tooth brake w/ 3 slanted slots, tapered blue-grey upper barrel housing + lower barrel tube, long grey
# skeleton top plate (5 small slots, finned vent, rear window), toothed top rail, gas rod with paired bolt clamps + hinge block,
# lower handguard (angled front, panels, text), grey receiver with X-panel mag well, ribbed X-panel mag, trigger guard,
# raked grip, skeleton stock (big window, cheek riser, lower beam, butt pad), scope (angular hood w/ cyan glass, vented body,
# side dial, top turret, round eyepiece) on a two-clamp mount.
import os
GID, ASSETS, GLB = 'wdm', 'assets_rare_wdm', 'wdm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 300, 0.83
C0 = (-0.55, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.2, 1.5, 0.42), C0),
         'q_front_hi': (rel(1.25, 1.1, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.92), C0),
         'q_front_low': (rel(1.25, -1.25, -0.46), C0), 'q_rear_right': (rel(-1.25, -1.35, 0.36), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.5), C0), 'under': (rel(0.0, 0.002, -2.5), C0)}
GROUPS = {'upper': ['Upper', 'Brake', 'Top', 'Scope', 'Decals'], 'lower': ['Hand', 'Lower', 'Mag', 'Grip', 'Stock', 'Trigger'],
          'attach': ['Gas', 'ScopeGlass']}

def materials():
    base_materials()
    metals('wdm', body='#4c5a6a', dark='#3c3f43', seed=9700)
    M['grey'] = worn('wdm_grey', '#6c6f73', '#5a5d61', metal=1.0, rough=0.4, wear='#c0c3c6', wear_rough=0.2, edge=1.4, patch=0.7, scratch=0.9, dirt=0.7, seed=9704)
    M['steel'] = worn('wdm_steel', '#3e4146', '#33363a', metal=1.0, rough=0.36, wear='#a6aab0', wear_rough=0.18, edge=1.2, patch=0.5, scratch=0.8, dirt=0.6, seed=9706)

_kp = kplate
def kplate(pts_px, sgn, y0, t, m, **k):
    k.setdefault('bev', 2.0 if t >= 2.4 else 0.6)
    return _kp(pts_px, sgn, y0, t, m, **k)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_brake():
    b = tprism('Brake', cp([(10, 262), (200, 258), (205, 270), (205, 335), (200, 345), (10, 340)], 7), 26.0, top=13, bot=13, ends=6)
    through(b, [(-5, 280), (18, 280), (24, 272), (32, 282), (44, 282), (50, 274), (58, 288), (68, 296), (68, 304), (58, 312),
                (50, 326), (44, 318), (32, 318), (24, 328), (18, 320), (-5, 320)], ch=0)                 # sawtooth jaw gap
    through(b, [(-5, 250), (16, 250), (8, 270), (-5, 270)], ch=0)                                       # outer corner notches
    through(b, [(-5, 332), (8, 332), (16, 352), (-5, 352)], ch=0)
    for (a, c) in ((70, 95), (110, 135), (150, 175)):
        through(b, [(a, 262), (a + 12, 262), (c + 12, 342), (c, 342)], ch=2)               # slanted slots
    cut(b, cyl('bore', (0, Z(300)), 7.0, X(-10), X(60), 'X', 10))
    parts = [mat(bevel(b, 0.5, 1), M['steel'])]
    for sgn in (1, -1):
        for x in (100, 140, 178):
            parts.append(kplate([(x, 276), (x + 6, 276), (x + 6, 328), (x, 328)], sgn, 26.0, 1.6, M['grey'], ch=0))
        parts.append(kplate([(185, 278), (200, 278), (200, 326), (185, 326)], sgn, 26.0, 2.0, M['grey'], ch=1))
    return join('Brake', parts)

def build_upper():
    u = tprism('Upper', cp([(200, 268), (450, 255), (900, 228), (1140, 232), (1145, 265), (1140, 300), (200, 300)], 8), 14.0, top=11, bot=9, ends=6)
    parts = [mat(bevel(u, 0.5, 1), M['body'])]
    parts.append(mat(plathe('tube', [(X(200), 0), (X(200), 20), (X(460), 20), (X(460), 0)], 12, Z(325)), M['steel']))
    for x in (230, 330, 420):
        parts.append(mat(bevel(plathe('tc', [(X(x), 0), (X(x), 22), (X(x + 14), 22), (X(x + 14), 0)], 12, Z(325)), 0.4, 1), M['grey']))
    for sgn in (1, -1):
        for x in range(220, 440, 30):
            parts.append(kplate([(x, 292), (x + 10, 292), (x + 10, 300), (x, 300)], sgn, 14.0, 1.4, M['grey'], ch=0))
        parts.append(kplate([(210, 275), (440, 268), (440, 285), (210, 290)], sgn, 14.0, 2.0, M['steel'], ch=1))
        for x in range(470, 870, 38):
            parts.append(kplate([(x, 268), (x + 14, 266), (x + 14, 288), (x, 288)], sgn, 14.0, 2.6, M['steel'], ch=2))
        parts.append(kplate([(880, 270), (1135, 268), (1135, 286), (880, 286)], sgn, 14.0, 2.4, M['body']))
    return belt(join('Upper', parts), Z(285), Z(287), 0.8)

def build_top():
    t = tprism('Top', cp([(290, 215), (440, 205), (890, 205), (890, 262), (845, 268), (450, 262), (300, 232)], 6), 13.0, top=9, bot=6, ends=5)
    for x in range(310, 440, 26):
        through(t, [(x, 222), (x + 18, 220), (x + 18, 234), (x, 236)], ch=2)
    through(t, [(540, 220), (660, 220), (660, 262), (540, 262)], ch=4)                       # finned vent
    through(t, [(760, 225), (812, 225), (812, 240), (760, 240)], ch=3)
    parts = [mat(bevel(t, 0.5, 1), M['grey'])]
    for x in range(548, 655, 15):
        parts.append(mat(bevel(box('fin', X(x + 6), X(x), -11.5, 11.5, Z(258), Z(222)), 0.4, 1), M['steel']))
    r = tprism('rail', cp([(440, 196), (1140, 196), (1140, 206), (440, 206)], 2), 9.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(r, 0.3, 1), M['steel']))
    for x in range(445, 1140, 14):
        parts.append(mat(box('rt', X(x + 8), X(x), -10, 10, Z(198), Z(192)), M['steel']))
    for sgn in (1, -1):
        for x in (460, 700, 870):
            parts.append(kpin((x, 245), sgn, 13.0, 2.4, M['bare']))
    return join('Top', parts)

def build_gas():
    zg = Z(312)
    out = [mat(plathe('Gas', [(X(440), 0), (X(440), 7), (X(900), 7), (X(900), 0)], 12, zg), M['steel'])]
    for x in (470, 610):
        out.append(mat(bevel(box('clamp', X(x + 40), X(x), -16, 16, zg - 10, zg + 12), 1.0, 1), M['grey']))
        for sgn in (1, -1):
            for dz in (-5, 6):
                out.append(mat(cyl('bolt', (X(x + 10), zg + dz), 3.0, sgn * 16, sgn * 19.5, 'Y', 8), M['bare']))
                out.append(mat(cyl('bolt', (X(x + 30), zg + dz), 3.0, sgn * 16, sgn * 19.5, 'Y', 8), M['bare']))
    for x in range(530, 900, 45):
        out.append(mat(bevel(plathe('gc', [(X(x), 0), (X(x), 10), (X(x + 10), 10), (X(x + 10), 0)], 8, zg), 0.6, 1), M['grey']))
    out.append(mat(bevel(tprism('hinge', cp([(660, 255), (720, 255), (722, 325), (660, 325)], 4), 20.5, top=4, bot=3, ends=3), 0.5, 1), M['grey']))
    out.append(mat(cyl('hpin', (X(690), Z(285)), 6.0, -23, 23, 'Y', 12), M['steel']))
    return join('Gas', out)

def build_hand():
    h = tprism('Hand', cp([(440, 335), (870, 330), (870, 410), (850, 432), (470, 438), (452, 400)], 7), 19.0, top=13, bot=15, ends=6)
    parts = [mat(bevel(h, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(480, 360), (680, 358), (686, 414), (488, 416)], sgn, 19.0, 2.6, M['body']))
        parts.append(kplate([(700, 358), (856, 356), (852, 412), (708, 414)], sgn, 19.0, 2.6, M['body']))
        parts.append(kplate([(455, 336), (868, 332), (868, 344), (455, 348)], sgn, 19.0, 1.6, M['steel'], ch=0))
        parts.append(kplate([(780, 375), (820, 375), (820, 382), (780, 382)], sgn, 21.4, 1.0, M['decal'], ch=0))
        parts.append(kplate([(540, 380), (565, 380), (565, 388), (540, 388)], sgn, 21.4, 1.0, M['decal'], ch=0))
        kgroove(h, [(690, 345), (700, 432)], sgn, 19.0, w=2.0, d=1.5)
        for x in range(470, 860, 30):
            parts.append(kplate([(x, 404), (x + 12, 404), (x + 12, 414), (x, 414)], sgn, 17.4, 1.6, M['steel'], ch=0))
    return belt(join('Hand', parts), Z(395), Z(397), 0.8)

def build_lower():
    l = tprism('Lower', cp([(860, 300), (1150, 300), (1150, 340), (1085, 345), (1080, 400), (1030, 400), (1030, 455), (860, 460), (850, 400)], 7), 17.0, top=12, bot=12, ends=6)
    through(l, [(1035, 352), (1078, 352), (1075, 392), (1038, 392)], ch=4)                  # trigger guard
    parts = [mat(bevel(l, 0.5, 1), M['grey'])]
    for sgn in (1, -1):
        parts.append(kplate([(910, 362), (1020, 362), (1020, 440), (910, 440)], sgn, 17.0, 2.6, M['steel']))
        parts.append(kplate([(918, 368), (935, 368), (1012, 440), (995, 442)], sgn, 19.6, 1.2, M['grey'], ch=0))
        parts.append(kplate([(995, 368), (1012, 368), (935, 440), (918, 442)], sgn, 19.6, 1.2, M['grey'], ch=0))
        parts.append(kplate([(960, 305), (1140, 305), (1140, 330), (960, 330)], sgn, 17.0, 2.0, M['steel'], ch=2))
        for x in (1080, 1100, 1120):
            parts.append(kplate([(x, 310), (x + 12, 310), (x + 12, 326), (x, 326)], sgn, 19.0, 1.4, M['grey'], ch=0))
        parts.append(kpin((880, 330), sgn, 17.0, 3.0, M['bare']))
    return belt(join('Lower', parts), Z(380), Z(382), 0.8)

def build_mag():
    m = tprism('Mag', cp([(880, 455), (1000, 455), (1000, 560), (870, 545)], 6), 11.0, top=5, bot=5, ends=4)
    parts = [mat(bevel(m, 0.5, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(890, 470), (990, 470), (990, 545), (885, 535)], sgn, 11.0, 2.4, M['steel']))
        parts.append(kplate([(895, 478), (910, 478), (985, 535), (970, 538)], sgn, 13.4, 1.0, M['grey'], ch=0))
        parts.append(kplate([(970, 478), (985, 478), (905, 530), (890, 528)], sgn, 13.4, 1.0, M['grey'], ch=0))
        for y in (462, 548):
            parts.append(kplate([(875, y), (1000, y), (1000, y + 6), (875, y + 6)], sgn, 11.0, 1.4, M['an'], ch=0))
    return join('Mag', parts)

def build_grip():
    parts = []
    for sgn in (1, -1):
        parts.append(kplate([(1102, 412), (1136, 410), (1158, 452), (1152, 490), (1128, 494), (1112, 452)], sgn, 13.0, 2.4, M['rub']))
    parts.append(mat(bevel(tprism('Grip', cp([(1088, 345), (1120, 342), (1120, 360), (1090, 362)], 3), 14.0, top=4, bot=4, ends=3), 0.4, 1), M['steel']))
    return join('Grip', parts)

def build_stock():
    OUT = [(1140, 285), (1300, 282), (1302, 440), (1220, 433), (1192, 430), (1178, 452), (1172, 480), (1162, 500), (1136, 506),
           (1118, 500), (1110, 478), (1098, 430), (1086, 392), (1082, 342), (1140, 330)]
    s = tprism('Stock', cp(OUT, 7), 13.0, top=10, bot=10, ends=6)
    through(s, [(1125, 342), (1162, 339), (1170, 360), (1162, 386), (1145, 405), (1129, 392), (1121, 367)], ch=6)   # thumbhole
    through(s, [(1200, 330), (1258, 328), (1262, 382), (1208, 388)], ch=8)                                         # rear window
    through(s, [(1247, 404), (1276, 404), (1276, 414), (1247, 414)], ch=2)                                         # beam slot
    parts = [mat(bevel(s, 0.5, 1), M['grey'])]
    cheek = tprism('cheek', cp([(1160, 290), (1172, 266), (1190, 256), (1290, 254), (1300, 262), (1300, 290), (1238, 292), (1214, 276)], 4), 14.0, top=10, bot=3, ends=5)
    parts.append(mat(bevel(cheek, 0.5, 1), M['steel']))
    parts.append(mat(bevel(tprism('pad', cp([(1300, 275), (1335, 278), (1338, 440), (1300, 445)], 5), 15.0, top=13, bot=13, ends=4), 0.5, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(1192, 396), (1298, 394), (1298, 422), (1196, 424)], sgn, 13.0, 2.4, M['steel']))
        for x in (1215, 1290):
            parts.append(kpin((x, 409), sgn, 15.4, 2.4, M['bare']))
        for x in range(1190, 1290, 24):
            parts.append(kplate([(x, 288), (x + 12, 288), (x + 12, 300), (x, 300)], sgn, 13.0, 2.6, M['steel'], ch=2))
        for x in (1230, 1250, 1270):
            parts.append(kpin((x, 392), sgn, 13.0, 2.6, M['an']))
        parts.append(kplate([(1205, 322), (1255, 322), (1255, 328), (1205, 328)], sgn, 13.0, 1.4, M['an'], ch=0))
        parts.append(kplate([(1168, 300), (1180, 300), (1180, 318), (1168, 318)], sgn, 13.0, 2.6, M['steel'], ch=2))
        for y in range(290, 440, 16):
            parts.append(kplate([(1316, y), (1336, y), (1336, y + 4), (1316, y + 4)], sgn, 15.0, 1.0, M['rub'], ch=0))
    return join('Stock', parts)

def build_scope():
    za = Z(163)
    parts = []
    hood = tprism('Scope', cp([(885, 122), (965, 118), (965, 202), (895, 205), (885, 190)], 6), 30.0, top=13, bot=10, ends=5)
    cut(hood, box('hw', X(960), X(875), -22, 22, Z(195), Z(130)))
    parts.append(mat(bevel(hood, 0.5, 1), M['body']))
    body = tprism('sb', cp([(960, 125), (1100, 128), (1100, 198), (960, 200)], 6), 24.0, top=11, bot=9, ends=5)
    parts.append(mat(bevel(body, 0.5, 1), M['body']))
    for sgn in (1, -1):
        for x in (970, 985, 1000):
            parts.append(kplate([(x, 140), (x + 6, 140), (x + 6, 150), (x, 150)], sgn, 24.0, 1.2, M['an'], ch=0))
        parts.append(kplate([(1000, 160), (1045, 158), (1045, 190), (1000, 192)], sgn, 24.0, 2.0, M['steel'], ch=2))
    parts.append(mat(bevel(cyl('dial', (X(1075), za + 5), 20.0, 22, 34, 'Y', 16), 0.6, 1), M['steel']))
    for k in range(12):
        a = 2 * pi * k / 12
        parts.append(mat(box('dr', X(1075) + 20 * cos(a) - 1.4, X(1075) + 20 * cos(a) + 1.4, 22, 34, za + 5 + 20 * sin(a) - 1.4, za + 5 + 20 * sin(a) + 1.4), M['an']))
    parts.append(mat(bevel(cyl('tur', (X(1080), 0), 13.0, za + 26, za + 44, 'Z', 16), 0.6, 1), M['steel']))
    eye = plathe('eye', [(X(1095), 0), (X(1095), 24), (X(1150), 24), (X(1160), 28), (X(1162), 28), (X(1162), 0)], 16, za)
    cut(eye, plathe('ei', [(X(1150), 0), (X(1150), 18), (X(1175), 18), (X(1175), 0)], 16, za))
    parts.append(mat(bevel(eye, 0.4, 1), M['steel']))
    for x in range(1120, 1150, 6):
        parts.append(mat(plathe('er', [(X(x), 0), (X(x), 25), (X(x + 3), 25), (X(x + 3), 0)], 16, za), M['an']))
    m = tprism('mount', cp([(925, 198), (1080, 198), (1085, 210), (925, 212)], 2), 14.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(m, 0.3, 1), M['steel']))
    for x in (940, 1040):
        parts.append(mat(bevel(box('sc', X(x + 30), X(x), -17, 17, Z(206), Z(192)), 0.8, 1), M['grey']))
    glass = mat(box('ScopeGlass', X(912), X(908), -16, 16, Z(192), Z(132)), M['glass'])
    glow = mat(cyl('GlowLens', (0, Z(160)), 11.0, X(914), X(913), 'X', 16), M['cyan'])
    return join('Scope', parts), glass, glow

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Upper'] = build_upper(); O['Top'] = build_top(); O['Gas'] = build_gas(); log('front')
    O['Hand'] = build_hand(); O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Scope'], O['ScopeGlass'], O['GlowLens'] = build_scope()
    O['Trigger'] = mat(bevel(tprism('Trigger', cp([(1050, 355), (1060, 355), (1066, 380), (1056, 386), (1054, 370)], 1), 3.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('WM-714-03', 11), lambda u, v, s=sgn: ((X(500) if s > 0 else X(620)) - s * u, s * 17.2, Z(292) + v)))
        d.append(place(text_mesh('HIGH ENERGY', 9), lambda u, v, s=sgn: ((X(495) if s > 0 else X(610)) - s * u, s * 21.6, Z(352) + v)))
        d.append(place(text_mesh('VENT BEFORE RELOAD', 8), lambda u, v, s=sgn: ((X(740) if s > 0 else X(860)) - s * u, s * 21.6, Z(352) + v)))
        d.append(place(text_mesh('WDW-83', 9), lambda u, v, s=sgn: ((X(900) if s > 0 else X(970)) - s * u, s * 16.6, Z(282) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Widowmaker', dict(Decals='Upper', Brake='Upper', Top='Upper', Gas='Upper', Hand='Upper', Lower='Upper',
                                        Mag='Lower', Grip='Lower', Stock='Lower', Scope='Top', ScopeGlass='Scope', GlowLens='Scope'),
                  {'Trigger': P3(1055, 355), 'Mag': P3(940, 455)})

run(build_all, 'wdm')
