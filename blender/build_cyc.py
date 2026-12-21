# CYCLONE heavy revolver (Rare Grade). Ref: Rare Grade/Cyclone.jpg, crop 30,210,1040,720, de-sheared k=0.075
# (refs/rare/cyc_grid.png). Muzzle px 10, bore y 232, 990 px -> ~445 mm.
# Identity: long slate-blue barrel shroud with three slanted muzzle ports and a top fin; steel under-tube with collars;
# pale-blue side frame plate with a vent row and stamped text; big fluted steel cylinder; gear + lever under the frame;
# skeletal trigger guard; rear frame with spur hammer and pins; black rubber grip; mini red-dot on a top rail.
import os
GID, ASSETS, GLB = 'cyc', 'assets_rare_cyc', 'cyc.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 232, 0.45
C0 = (-0.22, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.25, 0.0), C0), 'hero': (rel(0.55, 0.75, 0.2), C0),
         'q_front_hi': (rel(0.62, 0.55, 0.45), C0), 'q_rear_hi': (rel(-0.65, 0.5, 0.48), C0),
         'q_front_low': (rel(0.6, -0.65, -0.25), C0), 'q_rear_right': (rel(-0.6, -0.7, 0.2), C0),
         'front': (rel(1.3, 0.0, 0.0), C0), 'rear': (rel(-1.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 1.3), C0), 'under': (rel(0.0, 0.002, -1.3), C0)}
GROUPS = {'upper': ['Shroud', 'Frame', 'Optic', 'Decals', 'Tube'], 'lower': ['Grip', 'Guard', 'Gear'],
          'attach': ['Cylinder', 'Trigger', 'Hammer']}

def materials():
    base_materials()
    metals('cyc', body='#56677d', dark='#2b2e31', seed=5300)
    M['pale'] = worn('cyc_pale', '#a9bcc6', '#97aab4', metal=0.8, rough=0.36, wear='#dfe6ea', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.45, dirt=0.5, rust=0.1, seed=5307)
    M['steel'] = worn('cyc_steel', '#8d9196', '#7a7e83', metal=1.0, rough=0.28, wear='#c8ccd0', wear_rough=0.15, edge=0.8, patch=0.2, scratch=0.5, dirt=0.4, seed=5308)

def build_shroud():
    st = [(X(10), Z(170), Z(300), 17.0, 7, 6), (X(170), Z(170), Z(300), 17.0, 7, 6), (X(170), Z(176), Z(300), 15.0, 6, 6),
          (X(320), Z(176), Z(300), 15.0, 6, 6), (X(320), Z(170), Z(300), 17.0, 7, 6), (X(470), Z(132), Z(300), 17.0, 7, 6),
          (X(700), Z(132), Z(300), 17.0, 7, 6)]
    s = oloft('Shroud', st, crown=0.72, sh=0.5)
    for k in range(3):                                          # slanted muzzle ports
        x0 = 48 + 30 * k
        through(s, [(x0, 186), (x0 + 16, 186), (x0 + 22, 232), (x0 + 8, 238)], ch=2)
    cut(s, cyl('bore', (0, Z(232)), 6.5, X(0), X(40), 'X', 20))
    pocket(s, [(40, 252), (270, 252), (270, 296), (40, 296)], 17.0, depth=2.0, ch=3)
    parts = [mat(bevel(s, 0.4, 1), M['body'])]
    fin = tprism('fin', cp([(40, 170), (52, 152), (160, 152), (168, 170)], 3), 6.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(fin, 0.3, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(330, 178), (470, 140), (640, 140), (640, 156), (480, 156), (340, 300), (320, 300)], sgn, 17.0, 1.8, M['steel'], ch=3))
        parts.append(kplate([(410, 206), (620, 206), (640, 230), (640, 300), (350, 300)], sgn, 17.0, 2.0, M['pale'], ch=4))
        for x, y in ((30, 270), (270, 270), (600, 290)):
            parts.append(kpin((x, y), sgn, 17.0, 1.6, M['bare']))
    return belt(join('Shroud', parts), Z(250), Z(254), 2.0)

def build_vents():
    out = []
    for sgn in (1, -1):
        out.append(kplate([(440, 232), (560, 228), (560, 280), (450, 282), (432, 262)], sgn, 19.0, 1.4, M['an'], ch=3))
        for k in range(5):
            x0 = 462 + 18 * k
            out.append(kplate([(x0, 240), (x0 + 9, 240), (x0 + 9, 272), (x0, 272)], sgn, 20.4, 0.8, M['gm'], ch=1))
    return join('Vents', out)

def build_tube():
    t = lathe('Tube', [(X(32), 0), (X(32), 10), (X(40), 12), (X(180), 12), (X(186), 10), (X(200), 10), (X(206), 13),
                       (X(400), 13), (X(406), 11), (X(530), 11), (X(530), 0)], 16, (0, Z(335)))
    cut(t, cyl('mb', (0, Z(335)), 4.0, X(20), X(50), 'X', 16))
    parts = [mat(bevel(t, 0.4, 1), M['steel'])]
    for x in (90, 230, 300, 420, 470):
        parts.append(mat(lathe('c', [(X(x), 10), (X(x), 14), (X(x + 12), 14), (X(x + 12), 10)], 16, (0, Z(335))), M['gm']))
    return join('Tube', parts)

FRAME = [(640, 150), (840, 150), (870, 190), (935, 230), (935, 300), (840, 330), (820, 380), (700, 380), (560, 360), (560, 300), (640, 300)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 6), 14.0, top=7, bot=6, ends=6)
    through(f, [(690, 205), (815, 205), (815, 322), (690, 322)], ch=2)     # cylinder window
    parts = [mat(bevel(f, 0.4, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(840, 230), (930, 236), (930, 296), (850, 300)], sgn, 14.0, 2.2, M['pale'], ch=4))
        for x, y in ((880, 256), (900, 270), (880, 280)):
            cut(parts[0], cyl('ph', P(x, y), 3.0, *sorted((sgn * 8, sgn * 20)), 'Y', 10))
        parts.append(kplate([(720, 330), (780, 330), (780, 352), (720, 352)], sgn, 14.0, 2.0, M['an'], ch=2))
        for x, y in ((660, 170), (820, 170), (580, 350)):
            parts.append(kpin((x, y), sgn, 14.0, 1.8, M['bare']))
    return belt(join('Frame', parts), Z(250), Z(254), 2.0)

def build_cylinder():
    c = lathe('Cylinder', [(X(688), 0), (X(688), 20), (X(696), 25), (X(806), 25), (X(814), 21), (X(814), 0)], 24, (0, Z(265)))
    for k in range(6):                                          # flutes
        a = 2 * pi * k / 6 + pi / 6
        g = cyl('fl', (0, 0), 3.6, X(780), X(720), 'X', 12)
        g.location = (0, 26 * cos(a), Z(265) + 26 * sin(a)); bpy.context.view_layer.update(); cut(c, g)
    for k in range(6):
        a = 2 * pi * k / 6
        cut(c, cyl('ch', (14 * cos(a), Z(265) + 14 * sin(a)), 3.4, X(676), X(700), 'X', 12))
    return mat(bevel(c, 0.4, 1), M['steel'])

def build_guard():
    g = tprism('Guard', cp([(640, 370), (820, 370), (820, 420), (790, 446), (660, 446), (640, 420)], 6), 8.0, top=2, bot=2, ends=2)
    through(g, [(660, 382), (800, 382), (800, 416), (780, 434), (670, 434), (660, 416)], ch=2)
    return mat(bevel(g, 0.4, 1), M['an'])

def build_gear():
    out = [mat(bevel(gear('Gear', 10.0, 7.0, 14, 5.0) if False else cyl('Gear', P(615, 390), 10.0, 16, 22, 'Y', 24), 0.3, 1), M['brass'])]
    for k in range(14):
        a = 2 * pi * k / 14
        out.append(mat(box('t', X(615) + 11 * cos(a) + 1.2, X(615) + 11 * cos(a) - 1.2, 16, 22, Z(390) + 11 * sin(a) - 1.2, Z(390) + 11 * sin(a) + 1.2), M['brass']))
    out.append(mat(bevel(tprism('lever', cp([(640, 360), (700, 340), (740, 352), (650, 392)], 3), 5.0, top=1, bot=1, ends=1), 0.3, 1), M['an']))
    out.append(cable('wire', [(X(560), 18, Z(320)), (X(590), 21, Z(360)), (X(610), 21, Z(380))], 1.4, M['rub']) if 'cable' in globals() else
               rod((X(560), 19, Z(320)), (X(610), 21, Z(380)), 1.4, M['rub'], 8))
    return join('Gear', out)

GRIP = [(840, 300), (935, 300), (990, 360), (1000, 520), (980, 560), (900, 570), (870, 520), (850, 420), (830, 360)]
def build_grip():
    g = tprism('Grip', smooth(PP(GRIP), 1), 18.0, top=0, bot=8, ends=8)
    pocket(g, [(880, 330), (960, 340), (980, 520), (900, 530)], 18.0, depth=2.0, ch=4)
    parts = [mat(bevel(g, 0.6, 1), M['rub'])]
    for sgn in (1, -1):
        parts.append(mat(cyl('med', P(915, 385), 7.0, *sorted((sgn * 15.6, sgn * 17.6)), 'Y', 18), M['an']))
        for k in range(8):
            y = 420 + 14 * k
            parts.append(kplate([(890, y), (960, y), (962, y + 5), (892, y + 5)], sgn, 16.6, 1.6, M['rub'], ch=1))
    return join('Grip', parts)

def build_optic():
    rail = tprism('rail', cp([(465, 132), (765, 132), (765, 150), (465, 150)], 2), 9.0, top=2, bot=0, ends=2)
    for k in range(16):
        cut(rail, box('rc', X(472 + 18 * k + 9), X(472 + 18 * k), -12, 12, Z(134), Z(126)))
    parts = [mat(bevel(rail, 0.3, 1), M['gm'])]
    body = oloft('ob', [(X(625), Z(66), Z(130), 12.0, 4, 3), (X(700), Z(96), Z(130), 12.0, 4, 3), (X(760), Z(104), Z(130), 10.0, 3, 3)], crown=0.7, sh=0.4)
    through(body, [(632, 76), (668, 74), (668, 116), (632, 116)], ch=2)
    parts.append(mat(bevel(body, 0.3, 1), M['an']))
    parts.append(mat(bevel(cyl('knob', P(720, 112), 5.0, 12, 15, 'Y', 12), 0.3, 1), M['gm']))
    return join('Optic', parts), mat(box('OpticGlass', X(660), X(659), -8, 8, Z(116), Z(76)), M['glass'])

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Vents'] = build_vents(); O['Tube'] = build_tube(); O['Frame'] = build_frame(); log('front')
    O['Cylinder'] = build_cylinder(); O['Guard'] = build_guard(); O['Gear'] = build_gear(); O['Grip'] = build_grip()
    O['Optic'], O['OpticGlass'] = build_optic()
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(96)), 1.0, X(660) - 0.8, X(660) + 0.8, 'X', 12), M['dot'])
    O['Hammer'] = mat(bevel(tprism('Hammer', cp([(846, 196), (870, 178), (892, 182), (878, 196), (868, 222), (850, 222)], 2), 6.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(752, 380), (764, 380), (774, 400), (770, 424), (762, 422), (762, 400)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('CY-07 / GALE', 60), lambda u, v, s=sgn: (X(565) - s * u, s * 19.2, Z(266) + v)))
        d.append(place(text_mesh('STORMCRAFT', 60), lambda u, v, s=sgn: (X(565) - s * u, s * 19.2, Z(282) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Cyclone', dict(Decals='Shroud', Vents='Shroud', OpticGlass='Optic', OpticDot='Optic', Gear='Frame', Guard='Frame'),
                  {'Trigger': P3(756, 380), 'Hammer': P3(860, 220), 'Cylinder': P3(750, 265)})

run(build_all, 'cyc')
