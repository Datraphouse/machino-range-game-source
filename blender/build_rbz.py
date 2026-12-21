# RICK BLASCHEZ combat shotgun (Rare Grade). Ref: Rare Grade/Rick Blaschez.jpg, crop 15,110,1365,600, sheared k=0.06,
# x0.8 (refs/rare/rbz_grid.png). Muzzle px 5, bore y 190, ~1060 px -> ~1000 mm.
# Identity: stubby box brake, massive faceted front shroud with a row of top windows and an open finned heat bay,
# faceted armoured pump under a mag tube, long blue receiver with a stepped top, boxy holo sight, angled grip,
# heavy adjustable stock with a tall butt pad. Third-party text replaced with original decals.
import os
GID, ASSETS, GLB = 'rbz', 'assets_rare_rbz', 'rbz.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 190, 0.95
C0 = (-0.5, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.4, 0.0), C0), 'hero': (rel(1.2, 1.55, 0.42), C0),
         'q_front_hi': (rel(1.25, 1.12, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.95), C0),
         'q_front_low': (rel(1.25, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.4, 0.4), C0),
         'front': (rel(2.4, 0.0, 0.0), C0), 'rear': (rel(-2.4, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.4), C0), 'under': (rel(0.0, 0.002, -2.4), C0)}
GROUPS = {'upper': ['Shroud', 'Brake', 'Receiver', 'Sight', 'Decals'], 'lower': ['Pump', 'Grip', 'Stock', 'Trigger'],
          'attach': ['Fins', 'MagTube', 'SightGlass']}

def materials():
    base_materials()
    metals('rbz', body='#56657a', dark='#2e3135', seed=7800)
    M['steel'] = worn('rbz_steel', '#6c7178', '#5e636a', metal=1.0, rough=0.33, wear='#bfc4c9', wear_rough=0.15, edge=1.0, patch=0.35, scratch=0.6, dirt=0.5, seed=7808)
    M['bronze'] = worn('rbz_bronze', '#7a6650', '#6a5844', metal=1.0, rough=0.35, wear='#c8b090', wear_rough=0.18, edge=0.8, patch=0.3, scratch=0.5, dirt=0.5, seed=7810)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_brake():
    b = tprism('Brake', cp([(5, 162), (70, 160), (72, 222), (5, 224)], 5), 24.0, top=8, bot=8, ends=6)
    cut(b, cyl('bbore', (0, Z(193)), 10.0, X(-10), X(40), 'X', 12))
    through(b, [(22, 178), (52, 178), (52, 208), (22, 208)], ch=3)
    parts = [mat(bevel(b, 0.5, 1), M['steel'])]
    for x in (72, 86):
        parts.append(mat(bevel(plathe('bcol', [(X(x), 0), (X(x), 24), (X(x + 12), 24), (X(x + 12), 0)], 12, Z(193)), 0.5, 1), M['an']))
    return join('Brake', parts)

SHROUD = [(105, 125), (130, 102), (560, 100), (580, 118), (580, 262), (540, 272), (215, 272), (190, 295), (140, 295), (105, 265)]
def build_shroud():
    s = tprism('Shroud', cp(SHROUD, 10), 42.0, top=20, bot=14, ends=10)
    through(s, [(290, 155), (560, 152), (560, 196), (290, 198)], ch=4)                           # heat bay
    for k in range(6):
        x = 212 + 50 * k
        pocket(s, [(x, 120), (x + 30, 120), (x + 26, 136), (x + 4, 136)], 42.0, depth=5.0, ch=2)   # side window row
    pocket(s, [(130, 200), (285, 200), (285, 262), (140, 262)], 42.0, depth=3.0, ch=3)
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(300, 200), (560, 198), (560, 222), (320, 226)], sgn, 42.0, 2.6, M['gm'], ch=2))
        parts.append(kplate([(150, 210), (275, 208), (275, 255), (160, 255)], sgn, 39.0, 2.0, M['an'], ch=2))
        parts.append(kplate([(240, 142), (380, 140), (380, 150), (240, 152)], sgn, 42.0, 1.6, M['an'], ch=1))
        for x in range(120, 580, 40):
            parts.append(kplate([(x, 230), (x + 6, 230), (x + 6, 268), (x, 268)], sgn, 42.0, 2.6, M['gm'], ch=1))
        for x, y in ((120, 140), (565, 130), (120, 255), (565, 255)):
            parts.append(kpin((x, y), sgn, 42.0, 2.4, M['bare']))
    parts.append(mat(bevel(plathe('barrel', [(X(100), 0), (X(100), 15), (X(600), 15), (X(600), 0)], 12, Z(193)), 0.4, 1), M['an']))
    return belt(join('Shroud', parts), Z(230), Z(233), 1.5)

def build_fins():
    out = []
    for k in range(18):
        x = 305 + 9 * k
        out.append(mat(bevel(box('fin', X(x + 4), X(x), -30, 30, Z(158), Z(192)), 0.6, 1), M['bronze']))
    for k in range(6):
        x = 470 + 14 * k
        out.append(mat(bevel(box('cboard', X(x + 8), X(x), -26, 26, Z(165), Z(190)), 0.6, 1), M['steel']))
    return join('Fins', out)

def build_magtube():
    t = plathe('MagTube', [(X(210), 0), (X(210), 22), (X(222), 26), (X(700), 26), (X(700), 0)], 12, Z(300))
    parts = [mat(bevel(t, 0.4, 1), M['an'])]
    for x in (225, 640, 690):
        parts.append(mat(bevel(plathe('mclamp', [(X(x), 0), (X(x), 29), (X(x + 10), 29), (X(x + 10), 0)], 12, Z(300)), 0.4, 1), M['gm']))
    return join('MagTube', parts)

PUMP = [(270, 268), (620, 266), (700, 270), (700, 330), (600, 345), (540, 372), (440, 375), (350, 378), (290, 370), (270, 330)]
def build_pump():
    p = tprism('Pump', cp(PUMP, 10), 32.0, top=8, bot=14, ends=10)
    parts = [mat(bevel(p, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        for (a, b) in ((300, 360), (370, 430), (440, 500), (510, 570)):                              # armour facets
            parts.append(kplate([(a, 300), (b, 295), (b - 5, 360), (a + 5, 365)], sgn, 32.0, 4.0, M['body'], ch=4))
        parts.append(kplate([(610, 272), (650, 272), (650, 335), (612, 338)], sgn, 32.0, 3.0, M['gm'], ch=3))
        for x in range(290, 700, 32):
            parts.append(kplate([(x, 275), (x + 6, 275), (x + 6, 292), (x, 292)], sgn, 32.0, 2.6, M['an'], ch=1))
    return join('Pump', parts)

RECV = [(578, 125), (640, 118), (720, 112), (790, 128), (790, 145), (960, 148), (985, 160), (990, 260), (840, 268),
        (780, 262), (700, 265), (578, 262)]
def build_receiver():
    r = tprism('Receiver', cp(RECV, 8), 36.0, top=14, bot=10, ends=8)
    pocket(r, [(600, 190), (780, 186), (780, 240), (600, 244)], 36.0, depth=3.0, ch=3)
    pocket(r, [(820, 175), (870, 175), (870, 230), (820, 230)], 36.0, depth=4.0, ch=3)
    parts = [mat(bevel(r, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(610, 196), (770, 193), (770, 205), (610, 208)], sgn, 33.0, 2.4, M['gm'], ch=1))
        parts.append(kplate([(890, 170), (960, 172), (960, 240), (890, 240)], sgn, 36.0, 3.0, M['gm'], ch=3))
        for k in range(3):
            parts.append(kplate([(900, 200 + 10 * k), (950, 200 + 10 * k), (950, 205 + 10 * k), (900, 205 + 10 * k)], sgn, 39.0, 1.4, M['an'], ch=0))
        for x in range(600, 980, 40):
            parts.append(kplate([(x, 245), (x + 6, 245), (x + 6, 262), (x, 262)], sgn, 36.0, 2.6, M['gm'], ch=1))
        for x, y in ((590, 140), (780, 140), (975, 175), (975, 250)):
            parts.append(kpin((x, y), sgn, 36.0, 2.4, M['bare']))
    for x in range(600, 980, 32):
        parts.append(mat(bevel(box('rcap', X(x + 20), X(x), -20, 20, Z(114 if x < 790 else 140), Z(124 if x < 790 else 150)), 2.0, 1), M['an']))
    return belt(join('Receiver', parts), Z(220), Z(223), 1.5)

def build_sight():
    s = tprism('Sight', cp([(790, 100), (805, 62), (900, 60), (925, 100), (925, 140), (790, 140)], 4), 24.0, top=7, bot=2, ends=4)
    cut(s, box('swin', X(900), X(810), -32, 32, Z(72), Z(112)))
    parts = [mat(bevel(s, 0.5, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kpin((880, 125), sgn, 24.0, 5.0, M['gm']))
        parts.append(kplate([(800, 118), (850, 118), (850, 136), (800, 136)], sgn, 24.0, 2.4, M['gm'], ch=2))
    glass = mat(box('SightGlass', X(845), X(841), -24, 24, Z(72), Z(112)), M['glass'])
    glow = mat(box('GlowDot', X(842), X(841.5), -3, 3, Z(90), Z(95)), M['cyan'])
    return join('Sight', parts), glass, glow

GRIP = [(835, 268), (905, 268), (945, 410), (940, 440), (870, 445), (860, 320)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 8), 16.0, top=6, bot=6, ends=6)
    parts = [mat(bevel(g, 0.5, 1), M['rub'])]
    for sgn in (1, -1):
        parts.append(kplate([(868, 300), (900, 295), (930, 410), (885, 425)], sgn, 16.0, 2.4, M['an'], ch=3))
    parts.append(mat(bevel(tprism('guard', cp([(780, 262), (840, 268), (842, 318), (790, 318)], 3), 8.0, top=2, bot=2, ends=2), 0.4, 1), M['an']))
    return join('Grip', parts)

STOCK = [(960, 160), (1005, 152), (1060, 160), (1062, 360), (1000, 362), (995, 300), (970, 275), (960, 262)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 8), 22.0, top=8, bot=8, ends=8)
    through(s, [(1005, 230), (1035, 228), (1038, 300), (1008, 300)], ch=3)
    parts = [mat(bevel(s, 0.5, 1), M['an'])]
    parts.append(mat(bevel(tprism('pad', cp([(1045, 155), (1068, 160), (1070, 365), (1045, 365)], 4), 26.0, top=6, bot=6, ends=4), 0.4, 1), M['rub']))
    parts.append(mat(bevel(tprism('riser', cp([(860, 150), (1000, 140), (1000, 160), (860, 165)], 4), 18.0, top=5, bot=0, ends=4), 0.4, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kpin((1040, 195), sgn, 22.0, 6.0, M['gm']))
        parts.append(kplate([(975, 170), (1040, 168), (1040, 215), (978, 215)], sgn, 22.0, 2.6, M['body'], ch=2))
    return belt(join('Stock', parts), Z(250), Z(253), 1.2)

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Shroud'] = build_shroud(); O['Fins'] = build_fins(); log('front')
    O['MagTube'] = build_magtube(); O['Pump'] = build_pump(); O['Receiver'] = build_receiver()
    O['Sight'], O['SightGlass'], O['GlowDot'] = build_sight(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(805, 268), (816, 268), (820, 290), (812, 304), (806, 302), (809, 288)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('RB-14 BLASCH', 30), lambda u, v, s=sgn: ((X(140) if s > 0 else X(290)) - s * u, s * 42.2, Z(170) + v)))
        d.append(place(text_mesh('RICK', 26), lambda u, v, s=sgn: ((X(720) if s > 0 else X(780)) - s * u, s * 36.2, Z(180) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'RickBlaschez', dict(Decals='Receiver', Brake='Shroud', Shroud='Receiver', Fins='Shroud', MagTube='Receiver',
                                           Sight='Receiver', SightGlass='Sight', GlowDot='Receiver', Grip='Receiver', Stock='Receiver'),
                  {'Trigger': P3(808, 268), 'Pump': P3(480, 266)})

run(build_all, 'rbz')
