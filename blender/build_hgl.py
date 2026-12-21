# HE GON' LET IT CLANK heavy revolver (Rare Grade). Ref: Rare Grade/He Gon' Let It Clank.jpg, crop 120,50,1310,690,
# de-sheared k=0.025, x0.9 (refs/rare/hgl_grid.png). Muzzle px 8, bore y 195, 1055 px -> ~443 mm.
# Identity: long slab-sided upper barrel housing with chevron muzzle cut and a top fin, open bays showing braided copper
# cables with brass ferrules, deep lower shroud with two slanted slots, bridge arm, ribbed revolver cylinder with a vent
# window, round trigger-guard loop, frame with a red-dot, external brass gas line, rubber-panelled grip.
import os
GID, ASSETS, GLB = 'hgl', 'assets_rare_hgl', 'hgl.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 195, 0.42
C0 = (-0.22, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.25, 0.0), C0), 'hero': (rel(0.55, 0.75, 0.2), C0),
         'q_front_hi': (rel(0.62, 0.55, 0.45), C0), 'q_rear_hi': (rel(-0.65, 0.5, 0.48), C0),
         'q_front_low': (rel(0.6, -0.65, -0.25), C0), 'q_rear_right': (rel(-0.6, -0.7, 0.2), C0),
         'front': (rel(1.3, 0.0, 0.0), C0), 'rear': (rel(-1.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 1.3), C0), 'under': (rel(0.0, 0.002, -1.3), C0)}
GROUPS = {'upper': ['Upper', 'Frame', 'Optic', 'Cables', 'Decals'], 'lower': ['Shroud', 'Grip', 'Guard'],
          'attach': ['Cylinder', 'Trigger', 'Hammer']}

def materials():
    base_materials()
    metals('hgl', body='#4f5d6d', dark='#2d3034', seed=6500)
    M['steel'] = worn('hgl_steel', '#7d8186', '#6c7075', metal=1.0, rough=0.3, wear='#c4c8cc', wear_rough=0.15, edge=0.9, patch=0.25, scratch=0.55, dirt=0.4, seed=6508)

def build_upper():
    st = [(X(8), Z(116), Z(246), 17.0, 6, 5), (X(100), Z(114), Z(246), 18.0, 7, 5), (X(100), Z(120), Z(246), 17.0, 7, 5),
          (X(720), Z(110), Z(246), 17.0, 7, 5)]
    u = oloft('Upper', st, crown=0.7, sh=0.5)
    through(u, [(474, 184), (600, 184), (600, 246), (474, 246)], ch=3)                        # cable bay
    cut(u, cyl('bore', (0, Z(195)), 6.5, X(0), X(40), 'X', 20))
    through(u, [(40, 128), (70, 150), (40, 176), (54, 176), (82, 150), (54, 128)], ch=1)        # chevron cut
    pocket(u, [(100, 150), (380, 150), (420, 200), (420, 240), (100, 240)], 17.0, depth=2.5, ch=3)
    parts = [mat(bevel(u, 0.4, 1), M['body'])]
    fin = tprism('fin', cp([(20, 116), (28, 102), (130, 104), (136, 116)], 2), 7.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(fin, 0.3, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(420, 140), (700, 140), (700, 170), (420, 176)], sgn, 17.0, 1.8, M['steel'], ch=3))
        for x, y in ((210, 130), (370, 130), (690, 120), (100, 236)):
            parts.append(kpin((x, y), sgn, 17.0, 1.6, M['bare']))
        for k in range(5):
            parts.append(kplate([(110 + 16 * k, 160), (116 + 16 * k, 160), (116 + 16 * k, 232), (110 + 16 * k, 232)], sgn, 17.0, 2.0, M['an'], ch=1))
    return belt(join('Upper', parts), Z(228), Z(232), 2.0)

def build_shroud():
    sh = tprism('Shroud', cp([(48, 256), (300, 256), (430, 300), (430, 410), (380, 422), (290, 470), (90, 470), (80, 420), (48, 400)], 6), 19.0, top=7, bot=7, ends=7)
    for k in range(2):
        through(sh, [(170 + 90 * k, 386), (198 + 90 * k, 366), (214 + 90 * k, 376), (186 + 90 * k, 400)], ch=2)
    pocket(sh, [(110, 290), (300, 290), (400, 320), (400, 420), (290, 456), (110, 456)], 19.0, depth=2.0, ch=4)
    parts = [mat(bevel(sh, 0.4, 1), M['body'])]
    br = tprism('bridge', cp([(300, 256), (620, 256), (640, 300), (600, 346), (560, 346), (430, 300)], 4), 15.0, top=4, bot=4, ends=4)
    through(br, [(364, 272), (560, 272), (560, 338), (430, 300)], ch=2)
    parts.append(mat(bevel(br, 0.4, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(kplate([(48, 262), (90, 262), (90, 380), (48, 380)], sgn, 19.0, 2.2, M['an'], ch=3))
        parts.append(kplate([(608, 320), (634, 320), (634, 334), (608, 334)], sgn, 15.0, 1.4, M['gm'], ch=1))
    return belt(join('Shroud', parts), Z(330), Z(334), 2.0)

def build_cables():
    out = []
    for (x0, y0, x1, y1, n) in ((486, 240, 600, 190, 4), (372, 334, 560, 300, 4)):
        for k in range(n):
            a = Vector((X(x0), -8 + 5.3 * k, Z(y0 - 8 * k)))
            b = Vector((X(x1), -8 + 5.3 * k, Z(y1 + 6 * k)))
            m = (a + b) / 2 + Vector((0, 0, 10 + 2 * k))
            for c0, c1 in ((a, m), (m, b)):
                out.append(rod(c0, c1, 2.2, M['copper'], 8))
            out.append(rod(b, b + Vector((-6, 0, 0)), 2.8, M['brass'], 10))
    pts = [(X(500), 18.5, Z(150)), (X(700), 18.5, Z(146)), (X(740), 18.5, Z(130)), (X(860), 18.5, Z(126))]
    for c0, c1 in zip(pts, pts[1:]):
        out.append(rod(c0, c1, 1.6, M['brass'], 8))
    return join('Cables', out)

FRAME = [(640, 110), (900, 104), (910, 130), (1000, 200), (1010, 236), (880, 300), (860, 340), (720, 360), (650, 330), (640, 250)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 6), 15.0, top=6, bot=5, ends=5)
    through(f, [(712, 160), (868, 160), (868, 298), (712, 298)], ch=2)                        # cylinder window
    parts = [mat(bevel(f, 0.4, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(880, 170), (990, 210), (996, 236), (884, 240)], sgn, 15.0, 2.0, M['body'], ch=3))
        parts.append(mat(bevel(cyl('pv', P(714, 340), 9.0, *sorted((sgn * 13, sgn * 18)), 'Y', 18), 0.3, 1), M['an']))
        for x, y in ((660, 130), (890, 120), (900, 290)):
            parts.append(kpin((x, y), sgn, 15.0, 1.6, M['bare']))
    return belt(join('Frame', parts), Z(270), Z(274), 2.0)

def build_cylinder():
    c = lathe('Cylinder', [(X(706), 0), (X(706), 25), (X(714), 30), (X(866), 30), (X(872), 26), (X(872), 0)], 24, (0, Z(228)))
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6
        g = box('fl', X(844), X(740), -3.0, 3.0, 26, 34); g.rotation_euler = (a, 0, 0)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); g.select_set(True)
        bpy.context.view_layer.objects.active = g; bpy.ops.object.transform_apply(rotation=True)
        g.location.z = Z(228); cut(c, g)
    for k in range(6):
        a = 2 * pi * k / 6
        cut(c, cyl('ch', (16 * cos(a), Z(228) + 16 * sin(a)), 4.0, X(696), X(716), 'X', 12))
    parts = [mat(bevel(c, 0.3, 1), M['steel'])]
    for sgn in (1, -1):
        for k in range(4):
            parts.append(mat(box('vw', X(780 + 18 * k + 12), X(780 + 18 * k), *sorted((sgn * 28, sgn * 31.5)), Z(250), Z(206)), M['an']))
    return join('Cylinder', parts)

def build_guard():
    g = tprism('Guard', cp([(700, 330), (880, 330), (880, 420), (840, 462), (740, 462), (700, 420)], 10), 8.0, top=2, bot=2, ends=2)
    through(g, [(732, 346), (860, 346), (860, 416), (830, 448), (750, 448), (732, 420)], ch=6)
    return mat(bevel(g, 0.4, 1), M['steel'])

GRIP = [(880, 232), (1010, 236), (1030, 330), (1060, 480), (1050, 580), (920, 586), (906, 520), (900, 420), (870, 330)]
def build_grip():
    g = tprism('Grip', smooth(PP(GRIP), 1), 17.0, top=0, bot=8, ends=8)
    parts = [mat(bevel(g, 0.6, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(912, 330), (990, 320), (1020, 470), (1000, 560), (932, 566), (920, 450)], sgn, 17.0, 2.4, M['rub'], ch=4))
        for k in range(5):
            y = 360 + 36 * k
            parts.append(kplate([(944, y), (952, y), (958, y + 28), (950, y + 28)], sgn, 19.4, 1.6, M['an'], ch=0, bev=0.3))
    return belt(join('Grip', parts), Z(450), Z(456), 2.5)

def build_optic():
    b = oloft('Optic', [(X(716), Z(28), Z(104), 13.0, 5, 3), (X(800), Z(50), Z(104), 13.0, 5, 3), (X(900), Z(76), Z(104), 11.0, 4, 3)], crown=0.7, sh=0.4)
    through(b, [(726, 38), (766, 36), (766, 80), (726, 80)], ch=2)
    parts = [mat(bevel(b, 0.3, 1), M['an'])]
    for x in (760, 840):
        parts.append(kpin((x, 94), 1, 13.0, 1.6, M['bare'])); parts.append(kpin((x, 94), -1, 13.0, 1.6, M['bare']))
    return join('Optic', parts), mat(box('OpticGlass', X(752), X(751), -9, 9, Z(80), Z(38)), M['glass'])

def build_all():
    materials()
    O = {}
    O['Upper'] = build_upper(); O['Shroud'] = build_shroud(); O['Cables'] = build_cables(); O['Frame'] = build_frame(); log('front')
    O['Cylinder'] = build_cylinder(); O['Guard'] = build_guard(); O['Grip'] = build_grip()
    O['Optic'], O['OpticGlass'] = build_optic()
    O['GlowLens'] = mat(box('GlowLens', X(749), X(748), -8.5, 8.5, Z(78), Z(40)), M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(58)), 1.0, X(752) - 0.8, X(752) + 0.8, 'X', 12), M['dot'])
    O['Hammer'] = mat(bevel(tprism('Hammer', cp([(906, 112), (930, 92), (944, 98), (930, 118), (926, 146), (906, 146)], 2), 6.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(808, 352), (820, 352), (830, 380), (826, 414), (816, 412), (818, 380)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('CLANK-11', 40), lambda u, v, s=sgn: ((X(900) if s > 0 else X(990)) - s * u, s * 17.2, Z(220) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'HeGonLetItClank', dict(Decals='Frame', Cables='Upper', OpticGlass='Optic', GlowLens='Optic', OpticDot='Optic', Guard='Frame'),
                  {'Trigger': P3(812, 352), 'Hammer': P3(914, 146), 'Cylinder': P3(790, 228)})

run(build_all, 'hgl')
