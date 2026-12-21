# REFINED WARBEAST pump shotgun-rifle (Rare Grade). Ref: Rare Grade/Refined Warbeast.jpg, crop 30,60,1585,600, sheared
# k=0.07, x0.72 (refs/rare/rwb_grid.png). Muzzle px 5, bore y 190, ~1110 px -> ~1000 mm (front enlarged by perspective).
# Identity: slotted box muzzle brake, long faceted upper shroud over an open bay with copper braided lines, heavy chin
# shroud, black ribbed pump forend under a mag tube, blue receiver with an emblem panel, boxy holo sight, angled grip,
# skeletal adjustable stock with a cheek riser and butt pad. Third-party marks replaced with original decals.
import os
GID, ASSETS, GLB = 'rwb', 'assets_rare_rwb', 'rwb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 190, 0.9
C0 = (-0.5, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.4, 0.0), C0), 'hero': (rel(1.2, 1.55, 0.42), C0),
         'q_front_hi': (rel(1.25, 1.12, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.95), C0),
         'q_front_low': (rel(1.25, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.4, 0.4), C0),
         'front': (rel(2.4, 0.0, 0.0), C0), 'rear': (rel(-2.4, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.4), C0), 'under': (rel(0.0, 0.002, -2.4), C0)}
GROUPS = {'upper': ['Shroud', 'Brake', 'Receiver', 'Sight', 'Decals'], 'lower': ['Chin', 'Pump', 'Grip', 'Stock', 'Trigger'],
          'attach': ['Cables', 'MagTube', 'SightGlass']}

def materials():
    base_materials()
    metals('rwb', body='#5a6b7e', dark='#2f3236', seed=7700)
    M['steel'] = worn('rwb_steel', '#6f747a', '#60656b', metal=1.0, rough=0.33, wear='#c0c5ca', wear_rough=0.15, edge=1.0, patch=0.35, scratch=0.6, dirt=0.5, seed=7708)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_brake():
    b = tprism('Brake', cp([(5, 155), (125, 150), (130, 230), (5, 228)], 6), 21.0, top=10, bot=10, ends=6)
    cut(b, cyl('bbore', (0, Z(190)), 11.0, X(-10), X(60), 'X', 12))
    for x in (25, 55, 85):
        for (ya, yb) in ((160, 178), (202, 220)):
            through(b, [(x, ya), (x + 22, ya), (x + 22, yb), (x, yb)], ch=3)
    parts = [mat(bevel(b, 0.5, 1), M['steel'])]
    parts.append(mat(bevel(plathe('bcol', [(X(118), 0), (X(118), 30), (X(140), 30), (X(140), 0)], 12, Z(190)), 0.5, 1), M['an']))
    return join('Brake', parts)

SHROUD = [(130, 140), (180, 125), (400, 128), (500, 135), (530, 128), (690, 140), (700, 185), (130, 192)]
def build_shroud():
    s = tprism('Shroud', cp(SHROUD, 10), 40.0, top=20, bot=10, ends=8)
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(400, 135), (500, 140), (520, 160), (400, 162)], sgn, 40.0, 2.6, M['gm'], ch=3))
        parts.append(kplate([(185, 140), (390, 138), (390, 150), (185, 152)], sgn, 40.0, 1.6, M['an'], ch=1))
        for x in range(200, 690, 45):
            parts.append(kplate([(x, 165), (x + 6, 165), (x + 6, 188), (x, 188)], sgn, 40.0, 2.6, M['gm'], ch=1))
        for x, y in ((180, 180), (395, 175), (690, 175)):
            parts.append(kpin((x, y), sgn, 40.0, 2.2, M['bare']))
    for x in range(160, 690, 55):
        parts.append(mat(bevel(box('scap', X(x + 30), X(x), -16, 16, Z(122), Z(132)), 2.0, 1), M['an']))
    # bay floor rail + barrel
    parts.append(mat(bevel(plathe('barrel', [(X(130), 0), (X(130), 14), (X(700), 14), (X(700), 0)], 12, Z(205)), 0.4, 1), M['an']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('brail', X(700), X(140), *sorted((sgn * 28, sgn * 34)), Z(222), Z(232)), 1.0, 1), M['gm']))
        parts.append(mat(bevel(box('bslide', X(560), X(470), *sorted((sgn * 30, sgn * 36)), Z(196), Z(206)), 1.5, 1), M['steel']))
        for k in range(3):
            parts.append(mat(bevel(box('bblock', X(220 + 26 * k + 18), X(220 + 26 * k), *sorted((sgn * 26, sgn * 40)), Z(192), Z(222)), 1.5, 1), M['steel']))
    return belt(join('Shroud', parts), Z(160), Z(163), 1.5)

def build_cables():
    out = []
    for k, (y, zo) in enumerate(((32, -4), (30, 9), (-32, -4), (-30, 9))):
        pts = [(X(290), y, Z(212 + zo)), (X(340), y, Z(205 + zo)), (X(460), y, Z(205 + zo)), (X(560), y, Z(208 + zo)), (X(640), y, Z(190 + zo)), (X(690), y, Z(172 + zo))]
        for a, b in zip(pts, pts[1:]):
            out.append(rod(Vector(a), Vector(b), 5.2, M['copper'], 8))
    return join('Cables', out)

CHIN = [(130, 192), (330, 200), (340, 240), (320, 300), (230, 300), (140, 255)]
def build_chin():
    c = tprism('Chin', cp(CHIN, 10), 27.0, top=6, bot=14, ends=8)
    pocket(c, [(170, 225), (300, 222), (300, 270), (210, 280)], 32.0, depth=3.0, ch=3)
    parts = [mat(bevel(c, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(240, 240), (290, 238), (290, 262), (250, 268)], sgn, 24.0, 2.6, M['gm'], ch=2))
        for x in (190, 215):
            parts.append(kplate([(x, 232), (x + 6, 232), (x + 6, 272), (x, 272)], sgn, 24.0, 2.6, M['an'], ch=1))
    return join('Chin', parts)

def build_magtube():
    t = plathe('MagTube', [(X(320), 0), (X(320), 15), (X(330), 17), (X(700), 17), (X(700), 0)], 12, Z(245))
    parts = [mat(bevel(t, 0.4, 1), M['an'])]
    for x in (330, 640, 690):
        parts.append(mat(bevel(plathe('mclamp', [(X(x), 0), (X(x), 20), (X(x + 10), 20), (X(x + 10), 0)], 12, Z(245)), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        for x in (610, 640, 665):
            parts.append(kplate([(x, 232), (x + 14, 232), (x + 14, 256), (x, 256)], sgn, 18.0, 2.0, M['steel'], ch=1))
    return join('MagTube', parts)

PUMP = [(345, 262), (640, 262), (635, 300), (600, 345), (560, 350), (520, 338), (470, 350), (420, 345), (380, 358), (348, 340)]
def build_pump():
    p = tprism('Pump', cp(PUMP, 8), 24.0, top=6, bot=9, ends=7)
    parts = [mat(bevel(p, 0.5, 1), M['rub'])]
    for sgn in (1, -1):
        for x in range(420, 600, 22):
            parts.append(kplate([(x, 290), (x + 8, 290), (x + 8, 330), (x, 330)], sgn, 24.0, 2.0, M['an'], ch=1))
        parts.append(kplate([(360, 275), (410, 272), (410, 300), (365, 300)], sgn, 24.0, 3.0, M['gm'], ch=2))
        parts.append(kplate([(445, 268), (500, 268), (500, 280), (445, 280)], sgn, 24.0, 2.6, M['gm'], ch=1))
    return join('Pump', parts)

RECV = [(700, 150), (790, 145), (900, 160), (905, 245), (880, 300), (800, 312), (790, 290), (700, 280)]
def build_receiver():
    r = tprism('Receiver', cp(RECV, 8), 33.0, top=14, bot=12, ends=7)
    through(r, [(760, 185), (830, 185), (830, 210), (760, 210)], ch=3)                            # ejection window
    pocket(r, [(760, 230), (850, 228), (850, 290), (765, 292)], 36.0, depth=3.0, ch=3)
    parts = [mat(bevel(r, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(770, 238), (840, 236), (840, 284), (774, 286)], sgn, 30.0, 2.0, M['gm'], ch=2))
        for k in range(3):
            parts.append(kplate([(860, 245 + 9 * k), (900, 245 + 9 * k), (900, 250 + 9 * k), (860, 250 + 9 * k)], sgn, 36.0, 1.6, M['an'], ch=0))
        parts.append(kplate([(860, 175), (900, 178), (900, 205), (860, 205)], sgn, 33.0, 2.4, M['gm'], ch=2))
        for x, y in ((710, 160), (890, 170), (710, 270), (870, 290)):
            parts.append(kpin((x, y), sgn, 33.0, 2.4, M['bare']))
    for x in range(705, 900, 30):
        parts.append(mat(bevel(box('rcap', X(x + 20), X(x), -20, 20, Z(140), Z(150)), 2.0, 1), M['an']))
    return belt(join('Receiver', parts), Z(220), Z(223), 1.5)

def build_sight():
    s = tprism('Sight', cp([(690, 120), (710, 70), (820, 68), (830, 115), (830, 150), (690, 150)], 4), 22.0, top=6, bot=2, ends=4)
    cut(s, box('swin', X(805), X(715), -30, 30, Z(80), Z(115)))
    parts = [mat(bevel(s, 0.5, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kpin((810, 130), sgn, 22.0, 5.0, M['gm']))
        parts.append(kplate([(705, 125), (760, 125), (760, 145), (705, 145)], sgn, 22.0, 2.4, M['gm'], ch=2))
    parts.append(mat(bevel(box('smount', X(840), X(680), -18, 18, Z(145), Z(152)), 1.5, 1), M['gm']))
    glass = mat(box('SightGlass', X(760), X(756), -22, 22, Z(80), Z(115)), M['glass'])
    glow = mat(box('GlowDot', X(757), X(756.5), -2.5, 2.5, Z(95), Z(100)), M['cyan'])
    return join('Sight', parts), glass, glow

GRIP = [(800, 300), (870, 300), (945, 405), (948, 430), (885, 440), (845, 330)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 8), 16.0, top=6, bot=6, ends=6)
    parts = [mat(bevel(g, 0.5, 1), M['rub'])]
    for sgn in (1, -1):
        parts.append(kplate([(850, 330), (880, 320), (930, 405), (895, 420)], sgn, 16.0, 2.4, M['an'], ch=3))
    parts.append(mat(bevel(tprism('guard', cp([(780, 290), (845, 300), (850, 320), (790, 318)], 3), 8.0, top=2, bot=2, ends=2), 0.4, 1), M['an']))
    return join('Grip', parts)

STOCK = [(900, 170), (1050, 165), (1075, 160), (1110, 175), (1112, 330), (1060, 335), (1040, 280), (920, 255), (900, 245)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 8), 16.0, top=7, bot=7, ends=8)
    through(s, [(935, 205), (1020, 200), (1040, 260), (1030, 270), (930, 240)], ch=4)
    through(s, [(1050, 215), (1075, 210), (1080, 300), (1065, 300)], ch=3)
    parts = [mat(bevel(s, 0.5, 1), M['an'])]
    parts.append(mat(bevel(tprism('riser', cp([(920, 160), (1000, 160), (1000, 180), (920, 182)], 4), 16.0, top=5, bot=0, ends=4), 0.4, 1), M['rub']))
    parts.append(mat(bevel(tprism('pad', cp([(1085, 165), (1115, 170), (1118, 335), (1085, 335)], 4), 22.0, top=6, bot=6, ends=4), 0.4, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(940, 180), (1040, 175), (1040, 192), (940, 196)], sgn, 16.0, 2.6, M['body'], ch=2))
        parts.append(kpin((1070, 240), sgn, 16.0, 5.0, M['gm']))
    return belt(join('Stock', parts), Z(185), Z(188), 1.2)

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Shroud'] = build_shroud(); O['Cables'] = build_cables(); O['Chin'] = build_chin(); log('front')
    O['MagTube'] = build_magtube(); O['Pump'] = build_pump(); O['Receiver'] = build_receiver()
    O['Sight'], O['SightGlass'], O['GlowDot'] = build_sight(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(805, 300), (816, 300), (820, 320), (812, 334), (806, 332), (809, 318)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('WB-7 REFINED', 32), lambda u, v, s=sgn: ((X(520) if s > 0 else X(690)) - s * u, s * 40.2, Z(178) + v)))
        d.append(place(text_mesh('WARBEAST', 24), lambda u, v, s=sgn: ((X(770) if s > 0 else X(850)) - s * u, s * 33.2, Z(305) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'RefinedWarbeast', dict(Decals='Receiver', Brake='Shroud', Shroud='Receiver', Cables='Shroud', Chin='Shroud', MagTube='Receiver',
                                              Sight='Receiver', SightGlass='Sight', GlowDot='Receiver', Grip='Receiver', Stock='Receiver'),
                  {'Trigger': P3(808, 300), 'Pump': P3(490, 262)})

run(build_all, 'rwb')
