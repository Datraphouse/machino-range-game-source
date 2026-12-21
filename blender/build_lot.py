# LOT-73 kinetic SMG (Rare Grade). Ref: Rare Grade/Lot-73.jpg, crop 40,60,1310,770, x0.85 (refs/rare/lot_grid.png).
# Muzzle px 5, bore y 165, ~1075 px -> ~560 mm.
# Identity: chevron-ported muzzle brake, tall front body with a carry-handle loop and a mesh grille panel, open
# mechanism window with gears, angled foregrip with rubber inserts, pistol grip with the long ribbed mag below,
# swept stock with a rubber butt pad, red-dot with cyan lens. Third-party marks replaced with original decals.
import os
GID, ASSETS, GLB = 'lot', 'assets_rare_lot', 'lot.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 165, 0.52
C0 = (-0.28, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.5, 0.0), C0), 'hero': (rel(0.7, 0.95, 0.25), C0),
         'q_front_hi': (rel(0.75, 0.68, 0.55), C0), 'q_rear_hi': (rel(-0.8, 0.6, 0.58), C0),
         'q_front_low': (rel(0.75, -0.8, -0.3), C0), 'q_rear_right': (rel(-0.75, -0.85, 0.23), C0),
         'front': (rel(1.5, 0.0, 0.0), C0), 'rear': (rel(-1.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 1.5), C0), 'under': (rel(0.0, 0.002, -1.5), C0)}
GROUPS = {'upper': ['Brake', 'Body', 'Mid', 'Optic', 'Decals'], 'lower': ['Stock', 'Foregrip', 'Grip'],
          'attach': ['Mag', 'Gears', 'Trigger']}

def materials():
    base_materials()
    metals('lot', body='#5d7088', dark='#3c3f43', seed=7000)
    M['steel'] = worn('lot_steel', '#7e8287', '#6d7176', metal=1.0, rough=0.32, wear='#c2c6ca', wear_rough=0.15, edge=1.0, patch=0.35, scratch=0.6, dirt=0.5, rust=0.25, seed=7008)

def tube(name, prof, z, seg=12):
    t = lathe(name, prof, seg, (0, z)); t.rotation_euler = (pi / seg, 0, 0); bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); t.select_set(True); bpy.context.view_layer.objects.active = t
    bpy.ops.object.transform_apply(rotation=True); return t

def build_brake():
    b = tube('Brake', [(X(5), 0), (X(5), 17), (X(12), 18.5), (X(110), 18.5), (X(118), 15), (X(205), 15), (X(205), 0)], Z(165))
    cut(b, cyl('bore', (0, Z(165)), 11.0, X(0), X(200), 'X', 20))
    for k in range(3):                                                                       # chevron ports
        x = 30 + 28 * k
        for sgn in (1, -1):
            g = tprism('chev', cp([(x, 145), (x + 14, 165), (x, 185), (x + 10, 185), (x + 24, 165), (x + 10, 145)], 1), 30.0, top=0, bot=0, ends=0)
            cut(b, g)
            break
    parts = [mat(bevel(b, 0.4, 1), M['steel'])]
    parts.append(mat(bevel(tube('collar', [(X(200), 0), (X(200), 21), (X(206), 23), (X(240), 23), (X(246), 21), (X(246), 0)], Z(165)), 0.4, 1), M['gm']))
    return join('Brake', parts)

BODY = [(232, 40), (450, 30), (470, 40), (600, 95), (600, 250), (360, 265), (290, 260), (280, 320), (255, 320), (210, 250), (210, 80), (232, 70)]
def build_body():
    b = tprism('Body', cp(BODY, 8), 25.0, top=12, bot=11, ends=9)
    through(b, [(300, 52), (440, 46), (455, 56), (480, 92), (320, 92)], ch=3)                  # carry-handle loop
    pocket(b, [(280, 140), (360, 125), (520, 135), (520, 190), (290, 195)], 25.0, depth=5.0, ch=2)
    parts = [mat(bevel(b, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        for k in range(10):                                                                  # grille bars
            x = 292 + 22 * k
            parts.append(kplate([(x, 132), (x + 6, 132), (x + 16, 192), (x + 10, 192)], sgn, 20.0, 1.6, M['gm'], ch=0, bev=0.3))
        parts.append(kplate([(210, 85), (232, 85), (232, 245), (210, 245)], sgn, 25.0, 2.4, M['gm'], ch=2))
        parts.append(kplate([(232, 100), (470, 100), (580, 130), (580, 138), (470, 108), (232, 108)], sgn, 25.0, 1.4, M['an'], ch=1))
        parts.append(kplate([(300, 230), (520, 222), (520, 250), (300, 256)], sgn, 25.0, 2.8, M['an'], ch=2))
        for x, y in ((250, 100), (250, 225), (560, 230), (395, 80)):
            parts.append(kpin((x, y), sgn, 25.0, 1.8, M['bare']))
    for (a, b_, z, w) in ((240, 450, 34, 14), (300, 420, 28, 8)):
        parts.append(mat(bevel(box('htop', X(b_), X(a), -w, w, Z(z), Z(z + 10)), 2.0, 1), M['gm']))
    return belt(belt(join('Body', parts), Z(215), Z(218), 1.8), Z(120), Z(123), 1.5)

MID = [(560, 80), (860, 70), (870, 100), (840, 200), (700, 230), (580, 240), (560, 200)]
def build_mid():
    m = tprism('Mid', cp(MID, 6), 15.0, top=6, bot=6, ends=6)
    pocket(m, [(600, 95), (790, 88), (790, 185), (600, 195)], 15.0, depth=9.0, ch=3)           # mechanism window
    parts = [mat(bevel(m, 0.4, 1), M['steel'])]
    rail = tprism('rail', cp([(630, 62), (840, 60), (840, 74), (630, 76)], 2), 10.0, top=3, bot=0, ends=3)
    parts.append(mat(bevel(rail, 0.3, 1), M['an']))
    for k in range(12):
        x = 638 + 17 * k
        parts.append(mat(bevel(box('rt', X(x + 9), X(x), -10, 10, Z(54), Z(63)), 1.8, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(800, 90), (860, 80), (850, 190), (800, 190)], sgn, 15.0, 2.2, M['gm'], ch=3))
        for x, y in ((575, 100), (575, 220), (830, 200)):
            parts.append(kpin((x, y), sgn, 15.0, 1.6, M['bare']))
    return belt(join('Mid', parts), Z(150), Z(153), 1.5)

def build_gears():
    g = []
    for (x, y, r, t) in ((665, 130, 14, 12), (715, 115, 18, 14), (745, 150, 10, 10), (630, 160, 9, 8)):
        for sgn in (1, -1):
            yy = sgn * 8.0
            gr = lathe('gear', [(-2.5, 0), (-2.5, r * MMPX * 1.0), (2.5, r * MMPX * 1.0), (2.5, 0)], t * 2, (0, 0))
            gr.rotation_euler = (0, 0, pi / 2); gr.location = (X(x), yy, Z(y)); g.append(gr)
    for o in g: mat(o, M['brass'])
    pipes = []
    for sgn in (1, -1):
        pipes.append(rod(Vector((X(690), sgn * 8, Z(100))), Vector((X(785), sgn * 8, Z(105))), 2.2, M['an'], 8))
        pipes.append(rod(Vector((X(610), sgn * 8, Z(180))), Vector((X(700), sgn * 8, Z(178))), 3.0, M['steel'], 10))
    return join('Gears', g + pipes)

STOCK = [(620, 230), (700, 160), (860, 90), (950, 62), (1060, 55), (1078, 75), (1078, 315), (1060, 325), (930, 325), (912, 300), (905, 210), (760, 235), (680, 255)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 10), 20.0, top=11, bot=11, ends=8)
    pocket(s, [(790, 150), (900, 115), (960, 115), (950, 200), (800, 215)], 20.0, depth=2.5, ch=3)
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    pad = tprism('pad', cp([(985, 60), (1070, 58), (1085, 80), (1085, 318), (1060, 330), (990, 326), (980, 200)], 8), 23.0, top=9, bot=9, ends=8)
    parts.append(mat(bevel(pad, 0.6, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(700, 175), (860, 105), (870, 112), (710, 184)], sgn, 20.0, 2.0, M['an'], ch=1))
        parts.append(kplate([(925, 230), (975, 230), (975, 310), (930, 310)], sgn, 20.0, 2.6, M['gm'], ch=2))
        for k in range(4):
            parts.append(kplate([(1000, 100 + 52 * k), (1070, 100 + 52 * k), (1070, 108 + 52 * k), (1000, 108 + 52 * k)], sgn, 23.0, 1.4, M['an'], ch=0))
    return belt(belt(join('Stock', parts), Z(120), Z(123), 1.8), Z(285), Z(288), 1.8)

FGRIP = [(380, 255), (500, 250), (560, 330), (600, 430), (590, 480), (530, 500), (470, 420), (410, 330)]
GRIP = [(680, 225), (770, 225), (775, 470), (690, 470), (675, 330)]
def build_grips():
    f = tprism('Foregrip', smooth(PP(FGRIP), 1), 12.0, top=0, bot=8, ends=8)
    fp = [mat(bevel(f, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        fp.append(kplate([(455, 370), (490, 345), (545, 430), (555, 480), (530, 490), (480, 430)], sgn, 12.0, 2.8, M['rub'], ch=3))
        fp.append(kplate([(515, 340), (535, 335), (575, 420), (560, 425)], sgn, 12.0, 2.0, M['rub'], ch=2))
    fore = belt(join('Foregrip', fp), Z(300), Z(303), 1.5)
    g = tprism('Grip', smooth(PP(GRIP), 1), 14.0, top=0, bot=6, ends=6)
    gp = [mat(bevel(g, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        gp.append(kplate([(690, 260), (760, 255), (760, 300), (700, 310)], sgn, 14.0, 2.2, M['gm'], ch=2))
        for k in range(4):
            gp.append(kplate([(700, 330 + 32 * k), (760, 330 + 32 * k), (760, 338 + 32 * k), (700, 338 + 32 * k)], sgn, 14.0, 2.6, M['an'], ch=1))
    grip = belt(join('Grip', gp), Z(320), Z(323), 1.5)
    return fore, grip

def build_mag():
    m = tprism('Mag', cp([(690, 440), (770, 440), (765, 590), (690, 590)], 4), 11.0, top=4, bot=4, ends=4)
    pocket(m, [(710, 460), (750, 460), (750, 575), (710, 575)], 11.0, depth=2.5, ch=1)
    parts = [mat(bevel(m, 0.4, 1), M['gm'])]
    for sgn in (1, -1):
        for k in range(8):
            parts.append(kplate([(714, 468 + 13 * k), (746, 468 + 13 * k), (746, 474 + 13 * k), (714, 474 + 13 * k)], sgn, 8.5, 2.6, M['steel'], ch=1))
    parts.append(mat(bevel(box('magbase', X(775), X(685), -13, 13, Z(585), Z(598)), 1.5, 1), M['an']))
    return join('Mag', parts)

def build_optic():
    b = oloft('Optic', [(X(650), Z(-10), Z(60), 12.0, 5, 3), (X(720), Z(-10), Z(60), 12.0, 5, 3), (X(735), Z(30), Z(60), 11.0, 4, 3), (X(800), Z(32), Z(60), 10.0, 4, 3)], crown=0.7, sh=0.4)
    through(b, [(660, 0), (700, 0), (700, 40), (660, 40)], ch=2)
    parts = [mat(bevel(b, 0.3, 1), M['an'])]
    parts.append(mat(bevel(box('omount', X(830), X(640), -11, 11, Z(55), Z(64)), 1.5, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(740, 38), (780, 38), (780, 50), (740, 50)], sgn, 10.0, 2.0, M['gm'], ch=1))
    glass = mat(box('OpticGlass', X(682), X(681), -9, 9, Z(38), Z(2)), M['glass'])
    return join('Optic', parts), glass

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Body'] = build_body(); O['Mid'] = build_mid(); O['Gears'] = build_gears(); log('front')
    O['Stock'] = build_stock(); O['Foregrip'], O['Grip'] = build_grips(); O['Mag'] = build_mag()
    O['Optic'], O['OpticGlass'] = build_optic()
    O['GlowLens'] = mat(box('GlowLens', X(684), X(683), -8.5, 8.5, Z(36), Z(4)), M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(20)), 1.0, X(682) - 0.8, X(682) + 0.8, 'X', 12), M['dot'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(645, 225), (658, 225), (664, 250), (656, 268), (648, 266), (652, 250)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    O['Guard'] = mat(bevel(tprism('Guard', cp([(610, 240), (680, 240), (680, 250), (640, 285), (615, 285)], 3), 6.0, top=1, bot=1, ends=1), 0.3, 1), M['gm'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('L-73 // KINETIC', 40), lambda u, v, s=sgn: ((X(330) if s > 0 else X(560)) - s * u, s * 25.2, Z(212) + v)))
        d.append(place(text_mesh('LOT-73', 24), lambda u, v, s=sgn: ((X(900) if s > 0 else X(970)) - s * u, s * 20.2, Z(92) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Lot73', dict(Decals='Body', Brake='Body', Gears='Mid', OpticGlass='Optic', GlowLens='Optic', OpticDot='Optic',
                                   Guard='Mid'),
                  {'Trigger': P3(651, 225), 'Mag': P3(730, 440)})

run(build_all, 'lot')
