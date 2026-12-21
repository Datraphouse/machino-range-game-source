# MISTA NASTY heavy revolver (Rare Grade). Ref: Rare Grade/Mista Nasty.jpg, crop 15,50,1350,650, de-sheared k=0.08,
# x0.8 (refs/rare/mna_grid.png). Muzzle px 5, bore y 285, ~1060 px -> ~420 mm (perspective: front enlarged).
# Identity: octagonal two-port muzzle brake, long upper housing with stepped top plates and a side slot channel, deep
# lower shroud with angled finger slots, frame with exposed brass mechanism, fluted revolver cylinder, square trigger
# guard, hammer, red-dot on a rail, grip with rubber panel and flared base. Third-party marks replaced.
import os
GID, ASSETS, GLB = 'mna', 'assets_rare_mna', 'mna.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 285, 0.40
C0 = (-0.21, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.15, 0.0), C0), 'hero': (rel(0.55, 0.72, 0.19), C0),
         'q_front_hi': (rel(0.58, 0.52, 0.42), C0), 'q_rear_hi': (rel(-0.6, 0.47, 0.44), C0),
         'q_front_low': (rel(0.58, -0.6, -0.23), C0), 'q_rear_right': (rel(-0.58, -0.65, 0.18), C0),
         'front': (rel(1.15, 0.0, 0.0), C0), 'rear': (rel(-1.15, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 1.15), C0), 'under': (rel(0.0, 0.002, -1.15), C0)}
GROUPS = {'upper': ['Brake', 'Upper', 'Frame', 'Optic', 'Decals'], 'lower': ['Shroud', 'Grip', 'Guard'],
          'attach': ['Cylinder', 'Mech', 'Trigger', 'Hammer']}

def materials():
    base_materials()
    metals('mna', body='#3f5a82', dark='#3a3e44', seed=7300)
    M['steel'] = worn('mna_steel', '#777c82', '#686d73', metal=1.0, rough=0.32, wear='#c0c4c8', wear_rough=0.15, edge=0.9, patch=0.3, scratch=0.5, dirt=0.4, seed=7308)

def poly_lathe(name, prof, seg, z):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); t.select_set(True); bpy.context.view_layer.objects.active = t
    bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_brake():
    b = poly_lathe('Brake', [(X(5), 0), (X(5), 19), (X(12), 21), (X(160), 21), (X(165), 18), (X(240), 18), (X(240), 0)], 8, Z(285))
    cut(b, cyl('bore', (0, Z(285)), 8.0, X(0), X(240), 'X', 16))
    for x0, x1 in ((55, 100), (110, 150)):
        cut(b, box('port', X(x1), X(x0), -30, 30, Z(262), Z(308)))
    parts = [mat(bevel(b, 0.4, 1), M['body'])]
    parts.append(mat(bevel(poly_lathe('nut', [(X(225), 0), (X(225), 20), (X(250), 20), (X(250), 0)], 12, Z(285)), 0.4, 1), M['gm']))
    return join('Brake', parts)

def build_upper():
    u = oloft('Upper', [(X(245), Z(150), Z(330), 17.0, 7, 5), (X(600), Z(150), Z(330), 19.0, 8, 5), (X(700), Z(155), Z(330), 19.0, 8, 5),
                        (X(830), Z(160), Z(330), 17.0, 7, 5)], crown=0.7, sh=0.5)
    cut(u, cyl('bore2', (0, Z(180)), 6.0, X(240), X(270), 'X', 16))
    pocket(u, [(340, 205), (780, 195), (780, 215), (340, 225)], 19.0, depth=4.0, ch=1.5)          # slot channel
    parts = [mat(bevel(u, 0.4, 1), M['body'])]
    for (a, b, h, w) in ((260, 430, 4.0, 16), (440, 580, 6.0, 15), (590, 830, 3.0, 13)):
        parts.append(mat(bevel(box('tplate', X(b), X(a), -w, w, Z(150) + h, Z(162)), 2.0, 1), M['body']))
    for k in range(18):
        x = 345 + 24 * k
        for sgn in (1, -1):
            parts.append(kplate([(x, 207), (x + 12, 206), (x + 14, 214), (x + 2, 215)], sgn, 15.0, 1.5, M['an'], ch=0))
    for sgn in (1, -1):
        parts.append(kplate([(260, 160), (290, 160), (290, 330), (260, 330)], sgn, 17.0, 2.4, M['gm'], ch=2))
        parts.append(kplate([(330, 240), (370, 240), (370, 248), (330, 248)], sgn, 17.0, 1.0, M['an'], ch=0))
        parts.append(kplate([(660, 270), (690, 270), (690, 295), (660, 295)], sgn, 19.0, 1.6, M['gm'], ch=1))
        for x, y in ((740, 210), (800, 175), (600, 315)):
            parts.append(kpin((x, y), sgn, 19.0, 1.8, M['bare']))
    for k in range(6):
        x = 580 + 30 * k
        parts.append(mat(bevel(box('rt', X(x + 16), X(x), -9, 9, Z(130), Z(144)), 1.8, 1), M['an']))
    return belt(belt(join('Upper', parts), Z(232), Z(235), 1.5), Z(300), Z(303), 1.5)

def build_shroud():
    s = tprism('Shroud', cp([(330, 240), (620, 240), (630, 270), (620, 330), (590, 420), (300, 440), (280, 340)], 7), 22.0, top=8, bot=10, ends=8)
    for k in range(4):
        x = 400 + 50 * k
        pocket(s, [(x, 352), (x + 26, 350), (x + 38, 410), (x + 12, 412)], 22.0, depth=4.5, ch=1.5)
    pocket(s, [(345, 248), (610, 248), (610, 330), (345, 330)], 22.0, depth=2.0, ch=2)
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        for k in range(4):
            x = 400 + 50 * k
            parts.append(kplate([(x + 6, 358), (x + 22, 357), (x + 31, 404), (x + 15, 405)], sgn, 17.5, 1.6, M['rub'], ch=0))
        parts.append(kplate([(300, 345), (340, 340), (340, 430), (305, 435)], sgn, 22.0, 2.6, M['gm'], ch=2))
        parts.append(kpin((605, 315), sgn, 22.0, 2.2, M['bare']))
    return belt(belt(join('Shroud', parts), Z(340), Z(343), 2.0), Z(425), Z(428), 1.5)

FRAME = [(700, 160), (960, 160), (1000, 200), (1000, 290), (930, 340), (900, 420), (780, 420), (700, 350)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 6), 16.0, top=7, bot=6, ends=6)
    through(f, [(790, 190), (960, 190), (960, 330), (790, 330)], ch=2)
    through(f, [(800, 340), (900, 340), (890, 400), (810, 400)], ch=3)                         # trigger guard
    parts = [mat(bevel(f, 0.4, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(720, 230), (790, 230), (790, 330), (720, 340)], sgn, 16.0, 3.2, M['body'], ch=3))
        parts.append(kplate([(740, 270), (770, 270), (770, 300), (740, 300)], sgn, 19.2, 0.8, M['gm'], ch=0))
        parts.append(kplate([(960, 200), (995, 205), (995, 280), (960, 285)], sgn, 16.0, 2.0, M['body'], ch=2))
        for x, y in ((715, 175), (970, 215), (740, 370)):
            parts.append(kpin((x, y), sgn, 16.0, 1.6, M['bare']))
    return belt(belt(join('Frame', parts), Z(180), Z(183), 1.5), Z(350), Z(353), 1.5)

def build_cylinder():
    c = lathe('Cylinder', [(X(805), 0), (X(805), 22), (X(812), 25), (X(945), 25), (X(952), 22), (X(952), 0)], 24, (0, Z(260)))
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6
        g = box('fl', X(930), X(830), -3.0, 3.0, 22, 28); g.rotation_euler = (a, 0, 0)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); g.select_set(True)
        bpy.context.view_layer.objects.active = g; bpy.ops.object.transform_apply(rotation=True)
        g.location.z = Z(260); cut(c, g)
    return mat(bevel(c, 0.3, 1), M['body'])

def build_mech():
    m = []
    for (x, y, r) in ((800, 240, 9), (805, 280, 7), (965, 290, 8)):
        for sgn in (1, -1):
            g = lathe('gear', [(-2.0, 0), (-2.0, r), (2.0, r), (2.0, 0)], 14, (0, 0))
            g.rotation_euler = (0, 0, pi / 2); g.location = (X(x), sgn * 12.0, Z(y)); m.append(g)
    for o in m: mat(o, M['brass'])
    return join('Mech', m)

GRIP = [(930, 290), (1000, 250), (1030, 300), (1058, 440), (1058, 520), (1060, 550), (968, 552), (962, 460), (935, 380)]
def build_grip():
    g = tprism('Grip', smooth(PP(GRIP), 1), 17.0, top=0, bot=8, ends=8)
    parts = [mat(bevel(g, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(985, 350), (1035, 345), (1050, 460), (1040, 510), (995, 515), (975, 430)], sgn, 17.0, 2.6, M['rub'], ch=4))
    parts.append(mat(bevel(box('base', X(1068), X(958), -19, 19, Z(540), Z(560)), 2.0, 1), M['gm']))
    return belt(join('Grip', parts), Z(450), Z(453), 1.5)

def build_optic():
    b = oloft('Optic', [(X(658), Z(62), Z(140), 14.0, 5, 3), (X(720), Z(62), Z(140), 14.0, 5, 3), (X(740), Z(105), Z(140), 13.0, 4, 3),
                        (X(800), Z(110), Z(140), 12.0, 4, 3)], crown=0.7, sh=0.4)
    through(b, [(668, 72), (712, 72), (712, 112), (668, 112)], ch=2)
    parts = [mat(bevel(b, 0.3, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(705, 118), (760, 118), (760, 132), (705, 132)], sgn, 13.0, 2.0, M['gm'], ch=1))
    glass = mat(box('OpticGlass', X(692), X(691), -10, 10, Z(110), Z(74)), M['glass'])
    return join('Optic', parts), glass

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Upper'] = build_upper(); O['Shroud'] = build_shroud(); log('front')
    O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder(); O['Mech'] = build_mech(); O['Grip'] = build_grip()
    O['Optic'], O['OpticGlass'] = build_optic()
    O['GlowLens'] = mat(box('GlowLens', X(694), X(693), -9.5, 9.5, Z(108), Z(76)), M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(92)), 1.0, X(692) - 0.8, X(692) + 0.8, 'X', 12), M['dot'])
    O['Hammer'] = mat(bevel(tprism('Hammer', cp([(960, 200), (975, 172), (995, 172), (990, 185), (978, 200)], 2), 5.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(840, 340), (854, 340), (860, 365), (852, 385), (844, 383), (848, 365)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('MN-04 // NASTY', 30), lambda u, v, s=sgn: ((X(560) if s > 0 else X(700)) - s * u, s * 19.2, Z(183) + v)))
        d.append(place(text_mesh('MISTA', 26), lambda u, v, s=sgn: ((X(520) if s > 0 else X(590)) - s * u, s * 20.2, Z(275) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'MistaNasty', dict(Decals='Upper', Brake='Upper', OpticGlass='Optic', GlowLens='Optic', OpticDot='Optic', Mech='Frame'),
                  {'Trigger': P3(846, 340), 'Hammer': P3(968, 200), 'Cylinder': P3(878, 260)})

run(build_all, 'mna')
