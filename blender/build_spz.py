# SPLATTERHOUZE heavy revolver (Rare Grade). Ref: Rare Grade/Splatterhouze.jpg, crop 50,15,1350,735, x0.8
# (refs/rare/spz_grid.png). Muzzle px 5, lower bore y 310, ~1035 px -> ~435 mm.
# Identity: bronze ported brake, tall vented upper shroud with a second front port, lower slab, skeletal under-frame with
# a rail block and an exposed braided cable, open frame showing a gear train and a fluted cylinder, round trigger guard,
# hammer, mini red-dot, big grip with a hex panel and a steel base plate. Third-party text replaced with original decals.
import os
GID, ASSETS, GLB = 'spz', 'assets_rare_spz', 'spz.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 310, 0.42
C0 = (-0.21, 0, -0.02)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.1, 0.0), C0), 'hero': (rel(0.55, 0.7, 0.2), C0),
         'q_front_hi': (rel(0.58, 0.5, 0.42), C0), 'q_rear_hi': (rel(-0.6, 0.48, 0.44), C0),
         'q_front_low': (rel(0.58, -0.6, -0.24), C0), 'q_rear_right': (rel(-0.58, -0.64, 0.2), C0),
         'front': (rel(1.1, 0.0, 0.0), C0), 'rear': (rel(-1.1, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.1), C0), 'under': (rel(0.0, 0.001, -1.1), C0)}
GROUPS = {'upper': ['Shroud', 'Brake', 'Frame', 'Sight', 'Decals'], 'lower': ['Under', 'Grip', 'Trigger', 'Hammer'],
          'attach': ['Cylinder', 'Gears', 'Cable', 'SightGlass']}

def materials():
    base_materials()
    metals('spz', body='#5f7699', dark='#33373d', seed=8000)
    M['steel'] = worn('spz_steel', '#6d7279', '#5e636a', metal=1.0, rough=0.3, wear='#c2c6cb', wear_rough=0.15, edge=1.0, patch=0.35, scratch=0.6, dirt=0.5, seed=8008)
    M['bronze'] = worn('spz_bronze', '#8a6a4a', '#765a3e', metal=1.0, rough=0.32, wear='#d6b48e', wear_rough=0.15, edge=0.9, patch=0.3, scratch=0.5, dirt=0.5, seed=8010)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_brake():
    zb = Z(310)
    b = plathe('Brake', [(X(5), 0), (X(5), 18), (X(15), 21), (X(80), 21), (X(88), 17), (X(95), 19), (X(140), 19), (X(140), 0)], 12, zb)
    cut(b, plathe('bb', [(X(-5), 0), (X(-5), 9), (X(150), 9), (X(150), 0)], 12, zb))
    for (xa, xb) in ((22, 38), (50, 72)):
        cut(b, box('port', X(xb), X(xa), -25, 25, zb + 7, zb - 7))
    parts = [mat(bevel(b, 0.3, 1), M['bronze'])]
    for x in (40, 100, 120):
        parts.append(mat(bevel(plathe('bk', [(X(x), 0), (X(x), 21.5), (X(x + 6), 21.5), (X(x + 6), 0)], 12, zb), 0.2, 1), M['an']))
    return join('Brake', parts)

SHROUD = [(100, 100), (125, 78), (580, 72), (625, 95), (625, 235), (100, 235)]
def build_shroud():
    s = tprism('Shroud', cp(SHROUD, 6), 24.0, top=9, bot=2, ends=5)
    for k in range(10):
        x = 280 + 24 * k
        cut(s, box('vent', X(x + 12), X(x), -12, 12, Z(60), Z(105)))
    cut(s, cyl('fport', (0, Z(165)), 9.0, X(80), X(160), 'X', 12))
    pocket(s, [(150, 120), (480, 118), (480, 215), (150, 215)], 24.0, depth=1.6, ch=2)
    through(s, [(530, 150), (640, 140), (640, 240), (500, 240)], ch=3)
    parts = [mat(bevel(s, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(160, 125), (240, 125), (240, 215), (170, 215)], sgn, 22.4, 2.0, M['gm'], ch=2))
        parts.append(kplate([(400, 180), (480, 178), (480, 212), (410, 214)], sgn, 22.4, 2.0, M['an'], ch=2))
        for x in range(250, 600, 50):
            parts.append(kplate([(x, 120), (x + 4, 120), (x + 4, 140), (x, 140)], sgn, 24.0, 1.6, M['gm'], ch=0))
        for x, y in ((115, 110), (600, 110), (115, 225), (600, 225)):
            parts.append(kpin((x, y), sgn, 24.0, 1.4, M['bare']))
    parts.append(mat(bevel(tprism('shrail', cp([(600, 68), (870, 70), (870, 80), (600, 80)], 2), 10.0, top=2, bot=0, ends=2), 0.2, 1), M['an']))
    return belt(join('Shroud', parts), Z(160), Z(162), 0.8)

LOWER = [(120, 235), (625, 235), (625, 330), (590, 340), (140, 340), (120, 320)]
UNDER = [(165, 340), (700, 338), (700, 365), (620, 420), (560, 460), (520, 462), (300, 470), (240, 460), (230, 380), (165, 370)]
def build_under():
    l = tprism('Under', cp(LOWER, 6), 21.0, top=2, bot=6, ends=5)
    through(l, [(500, 230), (640, 230), (640, 292), (520, 292)], ch=3)
    parts = [mat(bevel(l, 0.4, 1), M['body'])]
    u = tprism('uframe', cp(UNDER, 8), 17.0, top=4, bot=6, ends=6)
    through(u, [(450, 360), (600, 360), (560, 420), (470, 425)], ch=4)
    through(u, [(260, 400), (430, 395), (430, 420), (270, 430)], ch=3)
    parts.append(mat(bevel(u, 0.4, 1), M['body']))
    for sgn in (1, -1):
        parts.append(kplate([(295, 300), (455, 298), (455, 360), (300, 360)], sgn, 21.0, 2.6, M['body'], ch=3))
        for i in range(6):
            for j in range(2):
                parts.append(kplate([(305 + 25 * i, 308 + 28 * j), (322 + 25 * i, 308 + 28 * j), (322 + 25 * i, 322 + 28 * j), (305 + 25 * i, 322 + 28 * j)], sgn, 23.6, 2.0, M['gm'], ch=1))
        for x in range(180, 700, 52):
            parts.append(kplate([(x, 345), (x + 4, 345), (x + 4, 365), (x, 365)], sgn, 17.0, 2.0, M['an'], ch=0))
        for x, y in ((180, 355), (680, 350), (250, 450), (560, 440)):
            parts.append(kpin((x, y), sgn, 17.0, 1.4, M['bare']))
    return belt(join('Under', parts), Z(290), Z(292), 0.8)

def build_cable():
    out = []
    pts = [(X(470), 0, Z(380)), (X(500), 0, Z(405)), (X(540), 0, Z(395)), (X(580), 0, Z(365)), (X(610), 0, Z(370))]
    for a, b in zip(pts, pts[1:]):
        out.append(rod(Vector(a), Vector(b), 4.0, M['copper'], 8))
    return join('Cable', out)

FRAME = [(615, 95), (870, 92), (880, 140), (870, 290), (830, 300), (850, 360), (790, 420), (720, 415), (690, 360),
         (615, 340)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 8), 22.0, top=6, bot=6, ends=6)
    through(f, [(630, 118), (850, 115), (850, 275), (630, 278)], ch=4)                         # cylinder window
    through(f, [(720, 315), (810, 315), (800, 395), (730, 395)], ch=8)                          # trigger guard
    parts = [mat(bevel(f, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(630, 280), (860, 278), (860, 296), (630, 300)], sgn, 22.0, 2.0, M['gm'], ch=1))
        parts.append(kplate([(615, 95), (870, 92), (870, 112), (615, 115)], sgn, 22.0, 2.0, M['an'], ch=1))
        parts.append(kpin((880, 210), sgn, 22.0, 4.0, M['steel']))
        parts.append(kpin((870, 260), sgn, 22.0, 2.0, M['bare']))
    return belt(join('Frame', parts), Z(330), Z(332), 0.8)

def build_cylinder():
    zc = Z(200)
    c = plathe('Cylinder', [(X(680), 0), (X(680), 27), (X(688), 31), (X(838), 31), (X(846), 26), (X(846), 0)], 12, zc)
    for k in range(6):                                                                         # flutes
        a = 2 * pi * k / 6
        cut(c, cyl('flute', (31 * cos(a), zc + 31 * sin(a)), 6.0, X(825), X(700), 'X', 8))
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6
        cut(c, cyl('ch', (17 * cos(a), zc + 17 * sin(a)), 5.0, X(670), X(700), 'X', 10))
    parts = [mat(bevel(c, 0.3, 1), M['steel'])]
    parts.append(mat(cyl('axle', (0, zc), 5.0, X(640), X(860), 'X', 10), M['an']))
    return join('Cylinder', parts)

def build_gears():
    out = []
    for (x, y, r, t) in ((560, 200, 18.0, 16), (620, 260, 8.0, 10)):
        g = cyl('gear', (24.0, Z(y)), r, 0, 0, 'Y', t * 2) if False else None
        disc = plathe('gd', [(-4, 0), (-4, r), (4, r), (4, 0)], 24, 0)
        disc.rotation_euler = (0, 0, pi / 2); disc.location = (X(x), 0, Z(y))
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); disc.select_set(True)
        bpy.context.view_layer.objects.active = disc; bpy.ops.object.transform_apply(location=True, rotation=True)
        out.append(mat(bevel(disc, 0.3, 1), M['bronze']))
        for k in range(t):
            a = 2 * pi * k / t
            out.append(rod(Vector((X(x) + r * cos(a), 0, Z(y) + r * sin(a))), Vector((X(x) + (r + 3) * cos(a), 0, Z(y) + (r + 3) * sin(a))), 1.4, M['bronze'], 4))
        out.append(rod(Vector((X(x), -6, Z(y))), Vector((X(x), 6, Z(y))), r * 0.35, M['steel'], 8))
    for (a, b) in (((600, 150), (600, 280)), ((640, 230), (640, 300))):
        out.append(rod(Vector(P3(*a)), Vector(P3(*b)), 3.0, M['steel'], 8))
    return join('Gears', out)

GRIP = [(830, 300), (870, 230), (935, 175), (960, 260), (1000, 380), (1030, 480), (1035, 520), (900, 560), (880, 480),
        (860, 380)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 10), 17.0, top=6, bot=6, ends=8)
    parts = [mat(bevel(g, 0.4, 1), M['body'])]
    parts.append(mat(bevel(tprism('gbase', cp([(880, 500), (1035, 470), (1040, 520), (900, 570)], 4), 19.0, top=4, bot=6, ends=4), 0.3, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(kplate([(900, 330), (945, 310), (990, 450), (945, 480)], sgn, 17.0, 2.0, M['rub'], ch=3))
        parts.append(kpin((945, 320), sgn, 17.0, 1.6, M['bare']))
        parts.append(kpin((965, 500), sgn, 17.0, 1.6, M['bare']))
    return join('Grip', parts)

def build_hammer():
    h = _flat_prism('Hammer', smooth(PP([(870, 140), (895, 110), (925, 100), (930, 115), (900, 130), (885, 150)]), 1), 'Y', -4.0, 4.0)
    return mat(bevel(h, 0.3, 1), M['steel'])

def build_sight():
    s = tprism('Sight', cp([(700, 40), (710, 10), (770, 8), (780, 40), (780, 70), (700, 70)], 3), 11.0, top=3, bot=0, ends=3)
    cut(s, box('swin', X(775), X(705), -14, 14, Z(18), Z(48)))
    parts = [mat(bevel(s, 0.3, 1), M['body'])]
    parts.append(mat(bevel(box('smount', X(835), X(695), -10, 10, Z(68), Z(93)), 1.0, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(745, 50), (790, 50), (790, 62), (745, 62)], sgn, 11.0, 1.6, M['gm'], ch=1))
    glass = mat(box('SightGlass', X(742), X(740), -10, 10, Z(18), Z(48)), M['glass'])
    glow = mat(box('GlowDot', X(741), X(740.6), -1.2, 1.2, Z(30), Z(33)), M['cyan'])
    return join('Sight', parts), glass, glow

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Shroud'] = build_shroud(); O['Under'] = build_under(); O['Cable'] = build_cable(); log('front')
    O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder(); O['Gears'] = build_gears(); O['Grip'] = build_grip()
    O['Hammer'] = build_hammer(); O['Sight'], O['SightGlass'], O['GlowDot'] = build_sight()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(770, 310), (782, 312), (790, 345), (780, 380), (770, 385), (775, 345)]), 1), 'Y', -2.0, 2.0), 0.2, 1), M['steel'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('SPLT-7 HOUZE', 13), lambda u, v, s=sgn: ((X(180) if s > 0 else X(400)) - s * u, s * 24.2, Z(190) + v)))
        d.append(place(text_mesh('LOT 77', 10), lambda u, v, s=sgn: ((X(430) if s > 0 else X(500)) - s * u, s * 22.6, Z(240) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Splatterhouze', dict(Decals='Shroud', Brake='Shroud', Shroud='Frame', Under='Frame', Cable='Frame', Gears='Frame',
                                            Grip='Frame', Sight='Frame', SightGlass='Sight', GlowDot='Frame'),
                  {'Trigger': P3(775, 312), 'Hammer': P3(885, 145), 'Cylinder': P3(763, 200)})

run(build_all, 'spz')
