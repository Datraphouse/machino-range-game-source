# DOGGYSHOT energy SMG (Rare Grade). Ref: Rare Grade/Doggyshot.jpg (muzzle on the right) -> crop 40,100,1380,630, mirrored,
# no shear (refs/rare/dog_grid.png). Muzzle px 15, bore y 212, 1305 px -> ~757 mm.
# Identity: long slate housing with a big cut-away window (finned heat sink, blue glass spiral coil around rods, copper
# winding, glowing orange ring core), long top rail with a slotted spine, X-cut muzzle brake, skeletal lower frame with a
# vertical fore-grip, big trigger-frame opening, pistol grip, angled mag, skeletal stock with a thumb window and butt pad.
import os
GID, ASSETS, GLB = 'dog', 'assets_rare_dog', 'dog.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 212, 0.58
C0 = (-0.38, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.1, 0.0), C0), 'hero': (rel(0.95, 1.25, 0.35), C0),
         'q_front_hi': (rel(1.05, 0.95, 0.75), C0), 'q_rear_hi': (rel(-1.1, 0.85, 0.8), C0),
         'q_front_low': (rel(1.0, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.0, -1.2, 0.34), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.2), C0), 'under': (rel(0.0, 0.002, -2.2), C0)}
GROUPS = {'upper': ['Housing', 'Core', 'Optic', 'Muzzle', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock', 'ForeGrip', 'RearLoop'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    metals('dog', body='#4a5a6c', dark='#26292d', seed=5500)
    M['coilglass'] = simple('dog_coil', '#3d8fe0', metal=0.0, rough=0.08)
    M['glowor'] = simple('dog_or', '#ff8a1c', metal=0.0, rough=0.4, emit='#ff7a10')

def build_housing():
    st = [(X(135), Z(92), Z(292), 26.0, 10, 9), (X(150), Z(90), Z(296), 29.0, 15, 13), (X(700), Z(90), Z(296), 29.0, 15, 13),
          (X(820), Z(96), Z(296), 30.0, 15, 13), (X(960), Z(130), Z(296), 28.0, 14, 12)]
    h = oloft('Housing', st, crown=0.7, sh=0.5)
    win = [(168, 128), (560, 128)] + [(615 + 84 * cos(a), 210 - 84 * sin(a)) for a in [pi / 2 - k * pi / 8 for k in range(9)]] + [(560, 292), (168, 292)]
    through(h, win, ch=4)                                        # cut-away window
    for k in range(3):
        through(h, [(205 + 85 * k, 114), (270 + 85 * k, 114), (270 + 85 * k, 122), (205 + 85 * k, 122)], ch=1)
    for k in range(10):
        cut(h, box('tv', X(720 + 22 * k + 10), X(720 + 22 * k), -16, 16, Z(92) - 3, Z(92) + 4))
    parts = [mat(bevel(h, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(700, 140), (950, 150), (950, 260), (700, 270)], sgn, 29.5, 2.4, M['an'], ch=5))
        parts.append(kplate([(140, 296), (960, 296), (960, 312), (140, 312)], sgn, 26.0, 2.0, M['gm'], ch=3))
        for k in range(7):
            parts.append(kplate([(720 + 32 * k, 160), (736 + 32 * k, 160), (736 + 32 * k, 250), (720 + 32 * k, 250)], sgn, 31.9, 1.8, M['body'], ch=2))
        for x, y in ((155, 130), (155, 280), (700, 125), (930, 230), (700, 280)):
            parts.append(kpin((x, y), sgn, 29.5, 2.2, M['bare']))
    rail = tprism('rail', cp([(150, 74), (810, 74), (810, 92), (150, 92)], 2), 13.0, top=3, bot=0, ends=2)
    for k in range(38):
        cut(rail, box('rc', X(158 + 17 * k + 8), X(158 + 17 * k), -16, 16, Z(80), Z(70)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    return belt(join('Housing', parts), Z(250), Z(256), 3.0)

def build_core():
    out = []
    sink = lathe('sink', [(X(176), 0), (X(176), 30)] + sum([[(X(180 + 10 * k), 30), (X(180 + 10 * k), 22), (X(185 + 10 * k), 22), (X(185 + 10 * k), 30)] for k in range(8)], []) + [(X(262), 30), (X(262), 0)], 20, (0, Z(212)))
    out.append(mat(bevel(sink, 0.3, 1), M['an']))
    for a in range(6):                                          # rods
        aa = 2 * pi * a / 6
        out.append(rod((X(262), 9 * cos(aa), Z(212) + 9 * sin(aa)), (X(450), 9 * cos(aa), Z(212) + 9 * sin(aa)), 2.2, M['bare'], 10))
    out.append(rod((X(262), 0, Z(212)), (X(450), 0, Z(212)), 6.0, M['coilglass'], 16))
    for k in range(48):                                         # glass spiral
        t0, t1 = k / 48, (k + 1) / 48
        def pt(t): a = t * 6 * pi; return (X(270 + 170 * t), 26 * cos(a), Z(212) + 26 * sin(a))
        out.append(rod(pt(t0), pt(t1), 4.0, M['coilglass'], 10))
    cu = lathe('cu', [(X(450), 0), (X(450), 20)] + sum([[(X(456 + 9 * k), 20), (X(456 + 9 * k), 24), (X(462 + 9 * k), 24), (X(462 + 9 * k), 20)] for k in range(11)], []) + [(X(560), 20), (X(560), 0)], 20, (0, Z(212)))
    out.append(mat(cu, M['copper']))
    out.append(mat(bevel(cyl('hub', P(615, 210), 18.0, -14, 14, 'Y', 24), 0.5, 1), M['an']))
    out.append(rod((X(560), 0, Z(212)), (X(600), 0, Z(212)), 10.0, M['gm'], 16))
    return join('Core', out)

def build_ring():
    r = cyl('GlowRing', P(615, 210), 34.0, -6, 6, 'Y', 40)
    cut(r, cyl('in', P(615, 210), 24.0, -10, 10, 'Y', 40))
    for a in (0, pi / 2, pi, 3 * pi / 2):
        g = box('gap', X(615) + 4, X(615) - 4, -10, 10, Z(210) + 20, Z(210) + 40); g.rotation_euler = (0, a, 0)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); g.select_set(True)
        bpy.context.view_layer.objects.active = g; cur = bpy.context.scene.cursor.location.copy()
        bpy.context.scene.cursor.location = (X(615), 0, Z(210)); bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
        bpy.context.scene.cursor.location = cur; cut(r, g)
    return mat(r, M['glowor'])

def build_muzzle():
    m = lathe('Muzzle', [(X(15), 0), (X(15), 16), (X(24), 20), (X(110), 20), (X(116), 16), (X(136), 16), (X(136), 0)], 8, (0, Z(212)))
    through_y = [(30, 196), (60, 186), (90, 196), (90, 228), (60, 238), (30, 228)]
    cut(m, _flat_prism('x1', cp(through_y, 2), 'Y', -30, 30))
    cut(m, cyl('b', (0, Z(212)), 6.0, X(0), X(150), 'X', 16))
    for k in range(4):
        cut(m, box('r', X(116 + 5 * k + 2), X(116 + 5 * k), -30, 30, Z(194), Z(190)))
    return mat(bevel(m, 0.4, 1), M['an'])

LOWER = [(140, 296), (1000, 296), (1000, 330), (900, 330), (880, 420), (860, 520), (560, 520), (520, 380), (470, 330), (140, 330)]
def build_lower():
    f = tprism('Lower', cp(LOWER, 6), 22.0, top=10, bot=11, ends=11)
    through(f, [(600, 330), (690, 330), (690, 372), (620, 372)], ch=5)
    through(f, [(624, 390), (742, 390), (744, 506), (664, 508), (612, 440)], ch=6)
    for k in range(10):
        pocket(f, [(160 + 30 * k, 304), (176 + 30 * k, 304), (176 + 30 * k, 322), (160 + 30 * k, 322)], 22.0, depth=2.5, ch=1)
    parts = [mat(bevel(f, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(240, 322), (460, 322), (476, 340), (476, 376), (240, 376)], sgn, 22.0, 2.4, M['rub'], ch=4))
        for x, y in ((580, 510), (850, 510), (980, 316)):
            parts.append(kpin((x, y), sgn, 22.0, 2.2, M['bare']))
    return join('Lower', parts)

def build_rearloop():
    segs = [[(855, 330), (995, 330), (1112, 418), (1112, 442), (1090, 440), (982, 346), (855, 346)],
            [(855, 462), (1008, 462), (1060, 420), (1090, 440), (1010, 480), (855, 480)]]
    parts = [mat(bevel(tprism('RL%d' % i, cp(sg, 4), 19.0 - 2 * i, top=5, bot=7, ends=7), 0.5, 1), M['body']) for i, sg in enumerate(segs)]
    for sgn in (1, -1):
        parts.append(kplate([(1000, 342), (1020, 342), (1100, 414), (1086, 428)], sgn, 19.0, 2.4, M['an'], ch=2))
        for x, y in ((870, 470), (1000, 470), (1096, 430)):
            parts.append(kpin((x, y), sgn, 19.0, 2.0, M['bare']))
    return join('RearLoop', parts)

def build_foregrip():
    g = tprism('ForeGrip', smooth(PP([(470, 330), (560, 340), (600, 520), (520, 530), (490, 420)]), 1), 17.0, top=0, bot=6, ends=6)
    parts = [mat(bevel(g, 0.6, 1), M['rub'])]
    for sgn in (1, -1):
        for k in range(4):
            x0 = 500 + 18 * k
            parts.append(kplate([(x0, 360), (x0 + 8, 360), (x0 + 30, 510), (x0 + 22, 510)], sgn, 17.0, 2.6, M['rub'], ch=1))
    return join('ForeGrip', parts)

def build_grip():
    g = tprism('Grip', smooth(PP([(740, 380), (860, 380), (880, 440), (870, 520), (760, 520), (740, 460)]), 1), 25.0, top=0, bot=9, ends=9)
    parts = [mat(bevel(g, 0.6, 1), M['rub'])]
    for sgn in (1, -1):
        parts.append(kplate([(756, 400), (850, 400), (860, 500), (770, 504)], sgn, 25.0, 2.0, M['rub'], ch=3))
        for k in range(4):
            parts.append(kplate([(770 + 20 * k, 410), (778 + 20 * k, 410), (780 + 20 * k, 494), (772 + 20 * k, 494)], sgn, 27.0, 1.8, M['rub'], ch=1))
    return belt(join('Grip', parts), Z(450), Z(456), 2.5)

STOCK = [(960, 130), (1300, 130), (1318, 150), (1318, 430), (1280, 436), (1180, 430), (1130, 380), (1060, 330), (1000, 330), (960, 296)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 8), 20.0, top=12, bot=12, ends=12)
    through(s, [(1176, 280), (1256, 280), (1256, 380), (1236, 392), (1196, 392), (1176, 370)], ch=6)
    pocket(s, [(1000, 170), (1260, 170), (1260, 260), (1000, 260)], 20.0, depth=3.0, ch=6)
    for k in range(8):
        pocket(s, [(1010 + 30 * k, 276), (1024 + 30 * k, 276), (1024 + 30 * k, 320), (1010 + 30 * k, 320)], 20.0, depth=2.5, ch=1)
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    cheek = oloft('cheek', [(X(960), Z(126), Z(160), 22.0, 8, 4), (X(1300), Z(126), Z(160), 22.0, 8, 4)], crown=0.7, sh=0.5)
    parts.append(mat(bevel(cheek, 0.5, 1), M['an']))
    pad = tprism('pad', cp([(1296, 140), (1334, 140), (1334, 430), (1296, 434)], 6), 22.0, top=8, bot=8, ends=6)
    for k in range(10):
        pocket(pad, [(1318, 160 + 26 * k), (1336, 160 + 26 * k), (1336, 170 + 26 * k), (1318, 170 + 26 * k)], 22.0, depth=2.5, ch=1)
    parts.append(mat(bevel(pad, 0.5, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(970, 196), (1120, 196), (1120, 230), (970, 230)], sgn, 17.0, 2.6, M['an'], ch=3))
        parts.append(kplate([(1060, 202), (1090, 202), (1090, 224), (1060, 224)], sgn, 19.6, 2.0, M['gm'], ch=1))
        for k in range(6):
            x0 = 1140 + 24 * k
            parts.append(kplate([(x0, 168), (x0 + 10, 168), (x0 + 10, 262), (x0, 262)], sgn, 20.0, 2.6, M['an'], ch=2))
        for k in range(5):
            x0 = 880 + 22 * k
            parts.append(kplate([(x0, 336 + 0 * k), (x0 + 9, 336), (x0 + 9, 380 - 8 * k), (x0, 380 - 8 * k)], sgn, 22.0, 2.6, M['an'], ch=2))
    return belt(belt(join('Stock', parts), Z(270), Z(276), 3.0), Z(150), Z(146), 0.0) if False else belt(belt(join('Stock', parts), Z(270), Z(276), 3.0), Z(370), Z(376), 3.0)

def build_mag():
    m = tprism('Mag', cp([(1006, 330), (1100, 330), (1130, 510), (1020, 512)], 5), 13.0, top=0, bot=5, ends=5)
    for k in range(5):
        pocket(m, [(1030 + 18 * k, 360), (1040 + 18 * k, 360), (1046 + 18 * k, 496), (1036 + 18 * k, 496)], 13.0, depth=2.6, ch=1)
    return belt(mat(bevel(m, 0.5, 1), M['an']), Z(440), Z(446), 2.0)

def build_optic():
    b = oloft('Optic', [(X(586), Z(22), Z(72), 16.0, 6, 3), (X(700), Z(30), Z(72), 16.0, 6, 3), (X(770), Z(54), Z(72), 14.0, 4, 3)], crown=0.7, sh=0.4)
    through(b, [(600, 34), (660, 28), (660, 62), (600, 62)], ch=2)
    parts = [mat(bevel(b, 0.4, 1), M['an'])]
    for x in (620, 700, 740):  # optic screws
        parts.append(kpin((x, 64), 1, 16.0, 2.0, M['bare'])); parts.append(kpin((x, 64), -1, 16.0, 2.0, M['bare']))
    return join('Optic', parts), mat(box('OpticGlass', X(640), X(639), -12, 12, Z(62), Z(34)), M['glass'])

def build_all():
    materials()
    O = {}
    O['Housing'] = build_housing(); O['Core'] = build_core(); O['GlowRing'] = build_ring(); O['Muzzle'] = build_muzzle(); log('upper')
    O['Lower'] = build_lower(); O['ForeGrip'] = build_foregrip(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Mag'] = build_mag(); O['RearLoop'] = build_rearloop()
    O['Optic'], O['OpticGlass'] = build_optic()
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(48)), 1.2, X(640) - 1.0, X(640) + 1.0, 'X', 12), M['dot'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(712, 332), (724, 332), (726, 352), (716, 372), (710, 370), (716, 352)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('DS-9 / KENNEL', 120), lambda u, v, s=sgn: ((X(940) if s > 0 else X(735)) - s * u, s * 32.2, Z(200) + v)))
        d.append(place(text_mesh('GOOD BOY ARMORY', 120), lambda u, v, s=sgn: ((X(940) if s > 0 else X(735)) - s * u, s * 32.2, Z(232) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Doggyshot', dict(Decals='Housing', Core='Housing', GlowRing='Housing', OpticGlass='Optic', OpticDot='Optic'),
                  {'Trigger': P3(714, 332), 'Mag': P3(1060, 400)})

run(build_all, 'dog')
