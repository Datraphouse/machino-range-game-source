# JOHN'S IRON heavy revolver (Rare Grade). Ref: Rare Grade/John's Iron.jpg, crop 0,100,1135,790, x0.95
# (refs/rare/jir_grid.png). Muzzle px 5, bore y 215, ~1060 px -> ~380 mm.
# Identity: long upper housing with skeletal slanted muzzle (diagonal windows + top hole row), copper wire bay, hole grid
# and hex emblem; deep lower shroud with hex rubber panel; toothed under-rail block; revolver cylinder with cyan chamber
# ends; round trigger-guard loop; red-dot with cyan lens; grip with rubber panel.
import os
GID, ASSETS, GLB = 'jir', 'assets_rare_jir', 'jir.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 215, 0.36
C0 = (-0.19, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.1, 0.0), C0), 'hero': (rel(0.5, 0.7, 0.18), C0),
         'q_front_hi': (rel(0.55, 0.5, 0.4), C0), 'q_rear_hi': (rel(-0.58, 0.45, 0.42), C0),
         'q_front_low': (rel(0.55, -0.6, -0.22), C0), 'q_rear_right': (rel(-0.55, -0.62, 0.18), C0),
         'front': (rel(1.15, 0.0, 0.0), C0), 'rear': (rel(-1.15, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 1.15), C0), 'under': (rel(0.0, 0.002, -1.15), C0)}
GROUPS = {'upper': ['Upper', 'Frame', 'Optic', 'Cables', 'Decals'], 'lower': ['Shroud', 'Block', 'Grip', 'Guard'],
          'attach': ['Cylinder', 'Trigger', 'Hammer']}

def materials():
    base_materials()
    metals('jir', body='#4c5866', dark='#25282c', seed=6600)
    M['steel'] = worn('jir_steel', '#7a7f85', '#6a6e74', metal=1.0, rough=0.3, wear='#c2c6cb', wear_rough=0.15, edge=0.9, patch=0.25, scratch=0.55, dirt=0.4, seed=6608)

def build_upper():
    st = [(X(5), Z(130), Z(200), 10.0, 6, 5), (X(60), Z(130), Z(295), 11.0, 8, 7), (X(300), Z(130), Z(295), 12.5, 8, 7),
          (X(310), Z(128), Z(295), 16.0, 9, 7), (X(680), Z(126), Z(295), 16.0, 9, 7), (X(690), Z(118), Z(295), 13.5, 8, 7),
          (X(770), Z(118), Z(295), 13.5, 8, 7)]
    u = oloft('Upper', st, crown=0.7, sh=0.5)
    cut(u, cyl('bore', (0, Z(215)), 7.0, X(0), X(60), 'X', 20))
    for k in range(4):                                                                       # diagonal windows
        x = 75 + 45 * k
        through(u, [(x, 168), (x + 24, 168), (x + 48, 236), (x + 24, 236)], ch=1.5)
    for k in range(7):                                                                       # top hole row
        cut(u, cyl('th', (0, Z(140)), 2.6, X(70 + 22 * k) - 0.1, X(70 + 22 * k) + 0.1, 'X', 4)) if False else None
        pocket(u, [(68 + 22 * k, 136), (80 + 22 * k, 136), (80 + 22 * k, 146), (68 + 22 * k, 146)], 11.0, depth=2.0, ch=0.8)
    through(u, [(320, 238), (690, 238), (690, 294), (320, 294)], ch=2)                        # cable bay
    pocket(u, [(240, 160), (300, 140), (470, 140), (470, 230), (300, 230)], 16.0, depth=2.0, ch=2)
    parts = [mat(bevel(u, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        for r in range(2):
            for k in range(7):
                parts.append(mat(cyl('hg', (sgn * 16.2, Z(203 + 22 * r)), 1.8, X(528 + 20 * k) - 0.1, X(528 + 20 * k) + 0.1, 'X', 4), M['an'])) if False else None
                parts.append(kplate([(524 + 20 * k, 197 + 22 * r), (534 + 20 * k, 197 + 22 * r), (534 + 20 * k, 208 + 22 * r), (524 + 20 * k, 208 + 22 * r)], sgn, 16.0, -0.0001, M['an'], ch=0)) if False else None
        parts.append(kplate([(310, 128), (680, 128), (680, 150), (310, 150)], sgn, 16.0, 1.6, M['steel'], ch=2))
        parts.append(kplate([(480, 160), (680, 160), (680, 186), (480, 186)], sgn, 16.0, 2.2, M['gm'], ch=2))
        for x in (60, 130, 200, 260):
            parts.append(kplate([(x, 248), (x + 6, 248), (x + 6, 288), (x, 288)], sgn, 14.0, 2.4, M['an'], ch=1))
        for x, y in ((265, 165), (270, 230), (430, 226), (700, 140)):
            parts.append(kpin((x, y), sgn, 16.0, 1.6, M['bare']))
    for r in range(2):
        for k in range(7):
            pocket(parts[0], [(526 + 20 * k, 197 + 22 * r), (534 + 20 * k, 197 + 22 * r), (534 + 20 * k, 207 + 22 * r), (526 + 20 * k, 207 + 22 * r)], 16.0, depth=2.0, ch=0.8)
    for (a, b, h, w) in ((320, 470, 2.0, 9), (490, 670, 3.5, 6), (90, 230, 1.5, 6)):
        parts.append(mat(bevel(box('ttop', X(b), X(a), -w, w, Z(130) + h, Z(130) - 1), 0.6, 1), M['gm']))
    return belt(belt(belt(join('Upper', parts), Z(150), Z(154), 2.0), Z(280), Z(284), 1.5), Z(200), Z(203), 1.5)

def build_cables():
    out = []
    for k in range(4):
        a = Vector((X(340), -6 + 4 * k, Z(245 + 6 * k)))
        b = Vector((X(680), -6 + 4 * k, Z(262 + 4 * k)))
        m = (a + b) / 2 + Vector((0, 0, -4 + 2 * k))
        for c0, c1 in ((a, m), (m, b)):
            out.append(rod(c0, c1, 1.6, M['copper'], 8))
    for y in (250, 275):
        out.append(mat(box('plug', X(360), X(335), -9, 9, Z(y + 10), Z(y - 6)), M['an']))
    return join('Cables', out)

def build_shroud():
    sh = tprism('Shroud', cp([(55, 292), (670, 292), (690, 330), (680, 420), (60, 420)], 5), 18.5, top=9, bot=9, ends=7)
    pocket(sh, [(70, 300), (170, 300), (170, 412), (70, 412)], 18.5, depth=2.5, ch=2)
    pocket(sh, [(190, 305), (610, 300), (620, 385), (180, 400)], 18.0, depth=2.0, ch=4)
    parts = [mat(bevel(sh, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(196, 310), (604, 306), (612, 380), (190, 394)], sgn, 16.2, 2.2, M['rub'], ch=4))
        parts.append(kplate([(55, 296), (80, 296), (80, 416), (55, 416)], sgn, 18.0, 1.8, M['an'], ch=2))
        for k in range(6):
            x = 220 + 64 * k
            parts.append(kplate([(x, 316), (x + 7, 316), (x + 7, 384), (x, 384)], sgn, 18.4, 1.0, M['rub'], ch=0))
    return belt(belt(belt(join('Shroud', parts), Z(340), Z(344), 2.0), Z(404), Z(408), 2.0), Z(372), Z(376), 1.5)

def build_block():
    b = tprism('Block', cp([(165, 420), (590, 420), (600, 470), (600, 610), (170, 620), (160, 470)], 6), 23.0, top=11, bot=11, ends=9)
    through(b, [(172, 470), (210, 470), (210, 590), (172, 590)], ch=3)                        # front hand window
    pocket(b, [(220, 540), (590, 540), (590, 600), (220, 600)], 23.0, depth=4.0, ch=2)
    pocket(b, [(220, 430), (590, 430), (590, 462), (220, 462)], 23.0, depth=3.0, ch=2)
    parts = [mat(bevel(b, 0.4, 1), M['an'])]
    parts.append(mat(bevel(tprism('mount', cp([(200, 385), (560, 385), (560, 425), (200, 425)], 3), 14.0, top=3, bot=0, ends=3), 0.3, 1), M['gm']))
    for k in range(9):                                                                       # rail teeth
        x = 230 + 40 * k
        parts.append(mat(bevel(box('tooth', X(x + 22), X(x), -24, 24, Z(470), Z(530)), 0.6, 1), M['gm']))
        parts.append(mat(bevel(box('btooth', X(x + 22), X(x), -12, 12, Z(625), Z(612)), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        for x, y in ((270, 432), (530, 405), (250, 525), (580, 505)):
            parts.append(kpin((x, y), sgn, 23.0, 2.2, M['bare']))
    return belt(belt(belt(join('Block', parts), Z(450), Z(455), 2.0), Z(560), Z(565), 2.5), Z(590), Z(594), 2.0)

FRAME = [(680, 110), (930, 110), (945, 135), (945, 300), (900, 330), (890, 370), (820, 390), (760, 380), (690, 360), (680, 300)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 6), 12.0, top=8, bot=7, ends=6)
    through(f, [(752, 180), (910, 180), (910, 320), (752, 320)], ch=2)                        # cylinder window
    parts = [mat(bevel(f, 0.4, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(915, 190), (940, 190), (940, 300), (915, 300)], sgn, 14.0, 2.0, M['body'], ch=2))
        parts.append(kplate([(700, 300), (750, 300), (750, 360), (700, 360)], sgn, 14.0, 1.8, M['body'], ch=2))
        for x, y in ((700, 130), (920, 130), (765, 375), (725, 270)):
            parts.append(kpin((x, y), sgn, 14.0, 1.6, M['bare']))
    return belt(belt(belt(join('Frame', parts), Z(330), Z(334), 2.0), Z(160), Z(164), 1.5), Z(250), Z(254), 1.5)

def build_cylinder():
    c = lathe('Cylinder', [(X(758), 0), (X(758), 17), (X(764), 20), (X(900), 20), (X(906), 17), (X(906), 0)], 24, (0, Z(250)))
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6
        g = box('fl', X(890), X(780), -2.4, 2.4, 17.5, 23); g.rotation_euler = (a, 0, 0)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); g.select_set(True)
        bpy.context.view_layer.objects.active = g; bpy.ops.object.transform_apply(rotation=True)
        g.location.z = Z(250); cut(c, g)
    return mat(bevel(c, 0.3, 1), M['steel'])

def build_glow():
    g = []
    for k in range(6):
        a = 2 * pi * k / 6
        g.append(cyl('ce', (11 * cos(a), Z(250) + 11 * sin(a)), 3.6, X(758), X(753), 'X', 12))
    for sgn in (1, -1):
        g.append(box('cs', X(895), X(880), *sorted((sgn * 19, sgn * 21)), Z(258), Z(242)))
    for o in g: mat(o, M['cyan'])
    return join('GlowChambers', g)

def build_guard():
    g = lathe('Guard', [(-6.0, 0)], 4, (0, 0)) if False else None
    g = tprism('Guard', cp([(894, 420), (889, 444), (875, 465), (853, 479), (828, 484), (803, 479), (781, 465), (767, 444), (762, 420), (767, 396), (781, 375), (803, 361), (828, 356), (853, 361), (875, 375), (889, 396)], 3), 7.0, top=2, bot=2, ends=2)
    through(g, [(878, 420), (874, 438), (863, 454), (847, 464), (828, 468), (809, 464), (793, 454), (782, 438), (778, 420), (782, 402), (793, 386), (809, 376), (828, 372), (847, 376), (863, 386), (874, 402)], ch=3)
    return mat(bevel(g, 0.4, 1), M['steel'])

GRIP = [(900, 300), (945, 262), (1000, 236), (1036, 244), (1042, 300), (1052, 380), (1062, 470), (1064, 550), (1060, 596), (1048, 616), (990, 620), (936, 616), (928, 580), (920, 520), (908, 440), (892, 372)]
def build_grip():
    g = tprism('Grip', smooth(PP(GRIP), 1), 15.0, top=0, bot=9, ends=8)
    parts = [mat(bevel(g, 0.6, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(965, 320), (1030, 300), (1048, 470), (1045, 590), (975, 595), (960, 450)], sgn, 16.0, 2.4, M['rub'], ch=4))
        for k in range(5):
            y = 340 + 48 * k
            parts.append(kplate([(985, y), (993, y), (998, y + 34), (990, y + 34)], sgn, 18.4, 1.4, M['an'], ch=0, bev=0.3))
    return belt(belt(join('Grip', parts), Z(430), Z(436), 2.5), Z(540), Z(546), 2.5)

def build_optic():
    b = oloft('Optic', [(X(765), Z(15), Z(118), 12.0, 6, 4), (X(840), Z(15), Z(118), 12.0, 6, 4), (X(860), Z(60), Z(118), 11.0, 4, 3),
                        (X(938), Z(68), Z(118), 10.0, 4, 3)], crown=0.7, sh=0.4)
    through(b, [(775, 25), (830, 25), (830, 75), (775, 75)], ch=2)
    parts = [mat(bevel(b, 0.3, 1), M['an'])]
    parts.append(mat(bevel(box('omount', X(930), X(760), -9, 9, Z(128), Z(112)), 0.5, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(840, 72), (880, 72), (880, 88), (840, 88)], sgn, 11.0, 2.0, M['gm'], ch=1))
        parts.append(kpin((900, 95), sgn, 10.0, 1.4, M['bare']))
    parts[0] = belt(belt(parts[0], Z(40), Z(44), 1.2), Z(90), Z(94), 1.2)
    return join('Optic', parts), mat(box('OpticGlass', X(803), X(802), -9, 9, Z(72), Z(28)), M['glass'])

def build_all():
    materials()
    O = {}
    O['Upper'] = build_upper(); O['Cables'] = build_cables(); O['Shroud'] = build_shroud(); O['Block'] = build_block(); log('front')
    O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder(); O['GlowChambers'] = build_glow()
    O['Guard'] = build_guard(); O['Grip'] = build_grip()
    O['Optic'], O['OpticGlass'] = build_optic()
    O['GlowLens'] = mat(box('GlowLens', X(800), X(799), -8.5, 8.5, Z(70), Z(30)), M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(50)), 1.0, X(803) - 0.8, X(803) + 0.8, 'X', 12), M['dot'])
    O['Hammer'] = mat(bevel(tprism('Hammer', cp([(935, 112), (958, 94), (970, 100), (956, 122), (950, 150), (935, 150)], 2), 6.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(842, 390), (854, 390), (862, 420), (856, 448), (846, 446), (850, 420)]), 1), 'Y', -2.4, 2.4), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JI-70', 30), lambda u, v, s=sgn: ((X(90) if s > 0 else X(165)) - s * u, s * 16.2, Z(318) + v)))
        d.append(place(text_mesh('JI-70', 30), lambda u, v, s=sgn: ((X(560) if s > 0 else X(650)) - s * u, s * 16.2, Z(168) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'JohnsIron', dict(Decals='Upper', Cables='Upper', OpticGlass='Optic', GlowLens='Optic', OpticDot='Optic',
                                       Guard='Frame', GlowChambers='Frame', Block='Shroud'),
                  {'Trigger': P3(848, 390), 'Hammer': P3(942, 150), 'Cylinder': P3(830, 250)})

run(build_all, 'jir')
