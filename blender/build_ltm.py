# LITTLE MAN compact energy SMG (Rare Grade). Ref: Rare Grade/Little Man.jpg, crop 50,10,1210,720, de-sheared k=0.23,
# x0.9 (refs/rare/ltm_grid.png). Muzzle px 0, bore y 330, ~1040 px -> ~600 mm (perspective: front is enlarged in the ref).
# Identity: octagonal skeletal muzzle shroud with crown brake and slot windows, exposed cyan cell with copper rods,
# humped upper with cyan display and a red-dot, copper cable bundle, swept front fin, slotted front grip with copper
# inlays, pistol grip with rubber panel, thumbhole frame stock.
import os
GID, ASSETS, GLB = 'ltm', 'assets_rare_ltm', 'ltm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 330, 0.58
C0 = (-0.3, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.6, 0.0), C0), 'hero': (rel(0.75, 1.0, 0.27), C0),
         'q_front_hi': (rel(0.8, 0.72, 0.6), C0), 'q_rear_hi': (rel(-0.85, 0.65, 0.62), C0),
         'q_front_low': (rel(0.8, -0.85, -0.33), C0), 'q_rear_right': (rel(-0.8, -0.9, 0.25), C0),
         'front': (rel(1.6, 0.0, 0.0), C0), 'rear': (rel(-1.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 1.6), C0), 'under': (rel(0.0, 0.002, -1.6), C0)}
GROUPS = {'upper': ['Shroud', 'Upper', 'Optic', 'Cables', 'Decals'], 'lower': ['Frame', 'Stock', 'Grip', 'Foregrip'],
          'attach': ['CellRods', 'Trigger']}

def materials():
    base_materials()
    metals('ltm', body='#58687a', dark='#3a3f45', seed=6900)
    M['steel'] = worn('ltm_steel', '#85898e', '#74787d', metal=1.0, rough=0.3, wear='#c8ccd0', wear_rough=0.14, edge=0.9, patch=0.3, scratch=0.55, dirt=0.4, seed=6908)

def octo(name, prof, z):
    return lathe(name, prof, 8, (0, z))

def build_shroud():
    s = lathe('Shroud', [(X(0), 0), (X(0), 20), (X(100), 20), (X(104), 18.5), (X(370), 18.5), (X(378), 16), (X(400), 16), (X(400), 0)], 12, (0, Z(330)))
    s.rotation_euler = (pi / 12, 0, 0); bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); s.select_set(True); bpy.context.view_layer.objects.active = s
    bpy.ops.object.transform_apply(rotation=True)
    cut(s, cyl('bore', (0, Z(330)), 14.0, X(-5), X(395), 'X', 24))
    for k in range(3):                                                                       # crown notches
        a = 2 * pi * k / 3
        cut(s, box('crown', X(-2), X(-40), -6, 6, 14, 30) if False else rotbox(X(36), X(0) + 2, 6.0, a))
    for x0, x1 in ((120, 180), (200, 290), (310, 360)):                                      # slot windows
        for sgn in (1, -1):
            cut(s, box('slot', X(x1), X(x0), *sorted((sgn * 10, sgn * 24)), Z(318), Z(342)))
        cut(s, box('slotT', X(x1), X(x0), -6, 6, Z(330) + 10, Z(330) + 24))
    parts = [mat(bevel(s, 0.4, 1), M['steel'])]
    for x in (100, 372):
        parts.append(mat(bevel(octo('col', [(X(x), 0), (X(x), 21.5), (X(x + 10), 21.5), (X(x + 10), 0)], Z(330)), 0.4, 1), M['an']))
    parts.append(mat(bevel(octo('ring', [(X(392), 0), (X(392), 19), (X(400), 21), (X(410), 21), (X(410), 0)], Z(330)), 0.3, 1), M['copper']))
    return join('Shroud', parts)

def rotbox(xa, xb, hw, a):
    g = box('crown', xa, xb, -hw, hw, 13, 30); g.rotation_euler = (a, 0, 0)
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); g.select_set(True)
    bpy.context.view_layer.objects.active = g; bpy.ops.object.transform_apply(rotation=True)
    g.location.z = Z(330); return g

def build_cell():
    out = [mat(lathe('GlowCellCore', [(X(420), 0), (X(420), 11), (X(500), 11), (X(500), 0)], 20, (0, Z(345))), M['cyan'])]
    return join('GlowCell', out)

def build_cellrods():
    r = []
    r.append(lathe('capf', [(X(410), 0), (X(410), 16), (X(422), 16), (X(422), 0)], 8, (0, Z(345))))
    r.append(lathe('capr', [(X(498), 0), (X(498), 16), (X(510), 16), (X(510), 0)], 8, (0, Z(345))))
    for o in r: mat(bevel(o, 0.4, 1), M['copper'])
    for a in (0.6, 2.0, 3.6, 5.0):
        c = (14 * cos(a), Z(345) + 14 * sin(a))
        o = cyl('rod', c, 1.8, X(545), X(400), 'X', 10); mat(o, M['brass']); r.append(o)
        for x in (430, 490):
            o = cyl('ferr', c, 2.6, X(x + 6), X(x), 'X', 10); mat(o, M['brass']); r.append(o)
    return join('CellRods', r)

UPPER = [(440, 300), (445, 270), (520, 215), (760, 228), (780, 292), (1040, 295), (1040, 420), (545, 420), (545, 300)]
def build_upper():
    u = tprism('Upper', cp(UPPER, 6), 24.0, top=8, bot=6, ends=7)
    through(u, [(700, 310), (780, 310), (780, 430), (700, 430)], ch=2)                        # cable bay
    pocket(u, [(520, 236), (625, 236), (625, 275), (520, 275)], 24.0, depth=3.0, ch=1.5)
    pocket(u, [(800, 340), (1030, 330), (1030, 360), (800, 372)], 24.0, depth=2.0, ch=2)
    parts = [mat(bevel(u, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(525, 241), (620, 241), (620, 270), (525, 270)], sgn, 21.0, 0.6, M['cyan'], ch=0))
        parts.append(kplate([(605, 330), (690, 330), (690, 410), (605, 410)], sgn, 24.0, 3.0, M['gm'], ch=3))
        parts.append(kplate([(790, 300), (1000, 300), (1000, 318), (790, 318)], sgn, 24.0, 2.2, M['an'], ch=2))
        parts.append(kplate([(560, 300), (690, 300), (690, 318), (560, 318)], sgn, 24.0, 1.6, M['gm'], ch=2))
        for x, y in ((630, 325), (665, 325), (820, 390), (900, 380), (560, 400)):
            parts.append(kpin((x, y), sgn, 24.0, 1.8, M['bare']))
        for k in range(3):
            parts.append(kplate([(840 + 70 * k, 395), (880 + 70 * k, 395), (880 + 70 * k, 400), (840 + 70 * k, 400)], sgn, 24.0, 0.8, M['steel'], ch=0))
    for sgn in (1, -1):
        parts.append(kplate([(800, 380), (1030, 372), (1030, 410), (800, 412)], sgn, 24.0, 4.5, M['gm'], ch=3))
        parts.append(kplate([(612, 340), (680, 340), (680, 400), (612, 400)], sgn, 27.0, 1.2, M['steel'], ch=1))
    for (a, b, z, w) in ((530, 760, 215, 14), (560, 720, 210, 8), (790, 1030, 295, 15), (840, 980, 290, 9)):
        parts.append(mat(bevel(box('ust', X(b), X(a), -w, w, Z(z - 6), Z(z + 2)), 2.0, 1), M['gm']))
    return belt(belt(join('Upper', parts), Z(380), Z(383), 1.8), Z(300), Z(303), 1.5)

def build_cables():
    out = []
    for k in range(5):
        y = -12 + 6 * k
        pts = [(X(700), y, Z(330 + 4 * k)), (X(740), y, Z(300 + 3 * k)), (X(775), y, Z(340 + 8 * k)), (X(740), y, Z(425 - 3 * k)), (X(705), y, Z(420))]
        for a, b in zip(pts, pts[1:]):
            out.append(rod(Vector(a), Vector(b), 2.6, M['copper'], 8))
    return join('Cables', out)

FRAME = [(290, 430), (440, 395), (1040, 410), (1040, 470), (620, 470), (560, 440), (440, 430), (330, 440)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 5), 11.0, top=6, bot=6, ends=6)
    parts = [mat(bevel(f, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(460, 410), (600, 415), (600, 425), (460, 422)], sgn, 11.0, 0.6, M['decal'], ch=0))
        parts.append(kplate([(330, 432), (440, 410), (540, 420), (540, 430), (440, 422), (340, 440)], sgn, 11.0, 1.8, M['gm'], ch=1))
        for x in (620, 720):
            parts.append(kpin((x, 440), sgn, 11.0, 1.6, M['bare']))
    return belt(join('Frame', parts), Z(445), Z(448), 1.5)

STOCK = [(840, 470), (950, 300), (1030, 300), (1040, 330), (1040, 610), (1000, 640), (960, 640), (790, 700), (700, 770), (590, 770), (560, 720), (690, 690), (760, 640)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 10), 15.0, top=8, bot=8, ends=8)
    through(s, [(860, 480), (960, 460), (975, 590), (930, 610), (800, 670)], ch=4)            # thumbhole
    pocket(s, [(985, 440), (1012, 440), (1012, 520), (985, 520)], 15.0, depth=4.0, ch=1.5)
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(840, 480), (865, 480), (790, 640), (760, 640)], sgn, 15.0, 2.0, M['gm'], ch=2))
        parts.append(kplate([(980, 330), (1030, 330), (1030, 360), (1000, 380), (980, 360)], sgn, 15.0, 2.4, M['an'], ch=2))
        for k in range(4):
            parts.append(kplate([(1040 - 8, 400 + 50 * k), (1040, 400 + 50 * k), (1040, 430 + 50 * k), (1040 - 8, 430 + 50 * k)], sgn, 15.0, 2.6, M['an'], ch=1))
        parts.append(kplate([(800, 690), (960, 640), (965, 650), (805, 700)], sgn, 15.0, 0.8, M['an'], ch=0))
        for x, y in ((600, 745), (700, 745), (990, 600)):
            parts.append(kpin((x, y), sgn, 15.0, 1.8, M['bare']))
    for sgn in (1, -1):
        parts.append(kplate([(600, 720), (700, 712), (700, 760), (600, 760)], sgn, 15.0, 5.5, M['rub'], ch=4))
    return belt(belt(join('Stock', parts), Z(400), Z(403), 1.8), Z(600), Z(603), 1.8)

GRIP = [(660, 470), (760, 470), (770, 520), (750, 640), (760, 690), (690, 690), (665, 600), (680, 520)]
FGRIP = [(455, 428), (560, 432), (590, 560), (620, 700), (600, 760), (500, 760), (510, 690), (480, 560)]
def build_grips():
    g = tprism('Grip', smooth(PP(GRIP), 1), 12.5, top=0, bot=7, ends=7)
    parts = [mat(bevel(g, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(680, 520), (740, 515), (735, 640), (690, 650), (676, 580)], sgn, 12.5, 2.4, M['rub'], ch=3))
    grip = belt(join('Grip', parts), Z(600), Z(603), 1.5)
    f = tprism('Foregrip', smooth(PP(FGRIP), 1), 14.0, top=0, bot=8, ends=8)
    for k in range(5):                                                                       # copper inlay slots
        y = 540 + 40 * k
        pocket(f, [(500 + 4 * k, y), (565 + 5 * k, y - 16), (568 + 5 * k, y - 6), (503 + 4 * k, y + 10)], 14.0, depth=4.0, ch=1)
    fp = [mat(bevel(f, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        for k in range(5):
            y = 540 + 40 * k
            fp.append(kplate([(504 + 4 * k, y - 1), (564 + 5 * k, y - 14), (566 + 5 * k, y - 8), (506 + 4 * k, y + 7)], sgn, 10.5, 0.6, M['copper'], ch=0))
        for k in range(4):
            y = 555 + 40 * k
            fp.append(kplate([(520 + 4 * k, y), (580 + 5 * k, y - 12), (585 + 5 * k, y + 14), (522 + 4 * k, y + 20)], sgn, 14.0, 1.6, M['rub'], ch=2))
    fore = belt(join('Foregrip', fp), Z(500), Z(503), 1.5)
    return grip, fore

def build_optic():
    b = tprism('Optic', cp([(612, 260), (630, 165), (690, 175), (712, 215), (720, 260)], 4), 12.0, top=4, bot=0, ends=4)
    through(b, [(640, 180), (686, 188), (700, 220), (640, 220)], ch=1.5)
    parts = [mat(bevel(b, 0.4, 1), M['an'])]
    parts.append(mat(bevel(box('omount', X(760), X(600), -13, 13, Z(268), Z(255)), 1.5, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kpin((705, 250), sgn, 12.0, 1.4, M['bare']))
    glass = mat(box('OpticGlass', X(662), X(661), -9, 9, Z(222), Z(186)), M['glass'])
    return join('Optic', parts), glass

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['GlowCell'] = build_cell(); O['CellRods'] = build_cellrods(); log('front')
    O['Upper'] = build_upper(); O['Cables'] = build_cables(); O['Frame'] = build_frame(); O['Stock'] = build_stock()
    O['Grip'], O['Foregrip'] = build_grips()
    O['Optic'], O['OpticGlass'] = build_optic()
    O['GlowLens'] = mat(box('GlowLens', X(664), X(663), -8.5, 8.5, Z(220), Z(188)), M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(205)), 1.0, X(662) - 0.8, X(662) + 0.8, 'X', 12), M['dot'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(640, 470), (654, 470), (660, 500), (652, 525), (644, 522), (648, 500)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('LITTLE MAN', 30), lambda u, v, s=sgn: ((X(820) if s > 0 else X(960)) - s * u, s * 24.2, Z(345) + v)))
        d.append(place(text_mesh('LM-3', 28), lambda u, v, s=sgn: ((X(845) if s > 0 else X(895)) - s * u, s * 11.2, Z(455) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'LittleMan', dict(Decals='Upper', Cables='Upper', GlowCell='Upper', OpticGlass='Optic', GlowLens='Optic', OpticDot='Optic',
                                       Shroud='Upper', CellRods='Upper'),
                  {'Trigger': P3(646, 470)})

run(build_all, 'ltm')
