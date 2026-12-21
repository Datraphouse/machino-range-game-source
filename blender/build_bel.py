# BELIAL - energy-lattice pump shotgun (Legendary Grade). Ref: Legendary Grade/Belial ref.jpg, right profile crop 245,245,1350,565
# (refs/leg/bel_grid.png). Muzzle px 5, bore y 88, ~1095 px -> ~950 mm.
# Identity: crimson + weathered gunmetal; thin top rail standing off the body; octagonal red muzzle block; big grey front shroud
# with a curved trailing edge, arrow/chevron markings; EXPOSED ENERGY LATTICE (wavy cyan + magenta filaments) between shroud and
# receiver; ram-skull receiver; knurled red pump tube; front under bracket with a drop fin; skeleton pistol grip; grey slab stock
# with a recessed panel, 0A5-9 marking and red butt. FX: lattice filaments crackle (GlowArcs), cyan/magenta glow.
import os
GID, ASSETS, GLB = 'bel', 'assets_leg_bel', 'bel.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 88, 0.87
C0 = (-0.47, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.2, 1.6, 0.45), C0),
         'q_front_hi': (rel(1.3, 1.2, 0.9), C0), 'q_rear_hi': (rel(-1.4, 1.1, 1.0), C0),
         'q_front_low': (rel(1.2, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.2, -1.5, 0.4), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.6), C0), 'under': (rel(0.0, 0.002, -2.6), C0)}
GROUPS = {'upper': ['Muzzle', 'Rail', 'Shroud', 'Core', 'Receiver', 'Decals'], 'lower': ['Bracket', 'Grip', 'Stock'],
          'attach': ['Pump', 'Trigger']}

def materials():
    base_materials()
    shiny('bel', body='#8a2420', dark='#2a2c30', trim='#9a9ea4', seed=7400, rough=0.32)
    M['crim'] = M['body']
    M['gun2'] = worn('bel_gun2', '#4c5156', '#3e4348', metal=1.0, rough=0.3, wear='#c8ccd0', wear_rough=0.14, edge=1.2, patch=0.5, scratch=0.6, dirt=0.55, rust=0.08, seed=7410)
    energy('cy', '#50f0ff', 9.0); energy('mg', '#ff40c0', 9.0)
    M['decal'] = simple('bel_decal', '#e0dcd4', rough=0.6)

def build_muzzle():
    m = lathe('Muzzle', [(X(5), 0), (X(5), 34), (X(10), 38), (X(118), 38), (X(122), 34), (X(122), 0)], 8, (0, 0))
    m.rotation_euler.x = pi / 8; bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); m.select_set(True); bpy.context.view_layer.objects.active = m; bpy.ops.object.transform_apply(rotation=True)
    cut(m, cyl('bore', (0, 0), 22.0, X(-10), X(40), 'X', 24))
    parts = [mat(bevel(m, 0.6, 1), M['crim'])]
    for sgn in (1, -1):
        parts.append(kplate([(20, 70), (100, 70), (100, 80), (20, 80)], sgn, 34.0, 1.6, M['gun2'], ch=1))
        for x in (20, 100): parts.append(kpin((x, 110), sgn, 34.0, 1.8, M['bare']))
    return join('Muzzle', parts)

def build_rail():
    r = tprism('Rail', cp([(5, 10), (830, 10), (830, 22), (5, 22)], 2), 9.0, top=3, bot=1, ends=2)
    for k in range(20): pocket(r, [(30 + 40 * k, 13), (52 + 40 * k, 13), (52 + 40 * k, 19), (30 + 40 * k, 19)], 9.0, depth=2.5, ch=1)
    parts = [mat(bevel(r, 0.3, 1), M['crim'])]
    for x in (40, 300, 560):
        parts.append(mat(bevel(box('post', X(x + 10), X(x), -7, 7, Z(32), Z(20)), 0.5, 1), M['gun2']))
    return join('Rail', parts)

def build_shroud():
    S = [(100, 32), (420, 32), (450, 36), (470, 52), (440, 80), (380, 130), (346, 186), (100, 186)]
    s = tprism('Shroud', cp(S, 8), 36.0, top=12, bot=8, ends=6)
    pocket(s, [(130, 120), (230, 120), (230, 136), (130, 136)], 36.0, depth=2.4, ch=2)
    parts = [mat(bevel(s, 0.6, 1), M['gun2'])]
    for sgn in (1, -1):
        parts.append(kplate([(120, 36), (300, 36), (330, 46), (300, 56), (120, 56)], sgn, 36.0, 2.2, M['gun2'], ch=3, rim=2, depth=1.0))
        parts.append(kplate([(116, 122), (160, 118), (180, 128), (160, 140), (116, 136)], sgn, 36.0, 2.0, M['an'], ch=2))     # arrow
        for k in range(3):
            parts.append(kplate([(200 + 18 * k, 120), (212 + 18 * k, 128), (200 + 18 * k, 136)], sgn, 36.0, 1.8, M['crim'], ch=0, bev=0.3))   # chevrons
        parts.append(kplate([(110, 150), (330, 150), (320, 180), (110, 180)], sgn, 36.0, 1.6, M['an'], ch=3))
        kgroove(s, [(110, 92), (300, 92), (340, 70)], sgn, 36.0)
        for x, y in ((240, 40), (420, 40), (120, 176)): parts.append(kpin((x, y), sgn, 38.2, 2.2, M['bare']))
    return belt(join('Shroud', parts), Z(146), Z(150), 3.5)

def build_core():
    """lattice tube: dark inner cylinder + bare frame rings; filaments are the glow parts"""
    c = lathe('core', [(X(330), 0), (X(330), 26), (X(620), 26), (X(620), 0)], 16, (0, Z(100)))
    parts = [mat(c, M['an'])]
    for x in (360, 470, 580):
        parts.append(mat(bevel(lathe('ring', [(X(x), 26), (X(x), 33), (X(x + 10), 33), (X(x + 10), 26)], 16, (0, Z(100))), 0.4, 1), M['bare']))
    parts.append(mat(bevel(box('spine', X(620), X(330), -6, 6, Z(166), Z(150)), 0.6, 1), M['crim']))
    return join('Core', parts)

def build_receiver():
    st = [(X(560), Z(24), Z(166), 32.0, 12, 8), (X(600), Z(18), Z(166), 34.0, 13, 9), (X(860), Z(18), Z(166), 34.0, 13, 9), (X(880), Z(28), Z(160), 32.0, 12, 8)]
    r = oloft('Receiver', st, crown=0.8)
    pocket(r, [(700, 66), (830, 66), (830, 80), (700, 80)], 34.0, depth=3.0, ch=2)        # ejection slot
    pocket(r, [(640, 100), (760, 100), (760, 150), (640, 150)], 34.0, depth=2.0, ch=4)
    parts = [mat(bevel(r, 0.6, 1), M['crim'])]
    for sgn in (1, -1):
        parts.append(kplate([(640, 100), (760, 100), (760, 150), (640, 150)], sgn, 32.0, 2.0, M['gun2'], ch=4))
        # ram skull (raised): skull + curled horns
        parts.append(kplate([(656, 112), (676, 112), (680, 124), (670, 140), (662, 140), (652, 124)], sgn, 34.0, 1.0, M['decal'], ch=2, bev=0.2))
        for hx in (650, 682): parts.append(mat(bevel(cyl('horn', P(hx, 116), 6.0, *sorted((sgn * 34.0, sgn * 35.0)), 'Y', 12), 0.3, 1), M['decal']))
        parts.append(kplate([(690, 136), (750, 136), (750, 142), (690, 142)], sgn, 34.0, 1.4, M['bare'], ch=0, bev=0.3))
        parts.append(kplate([(780, 40), (850, 40), (850, 60), (780, 60)], sgn, 34.0, 1.8, M['gun2'], ch=2))
        parts.append(mat(bevel(cyl('pin', P(760, 104), 4.0, *sorted((sgn * 34, sgn * 39)), 'Y', 12), 0.4, 1), M['crim']))
        for x, y in ((600, 30), (850, 30), (600, 158), (850, 158), (770, 120)): parts.append(kpin((x, y), sgn, 34.0, 2.0, M['bare']))
    low = tprism('low', cp([(560, 160), (790, 160), (790, 178), (560, 178)], 3), 26.0, top=2, bot=4, ends=3)
    parts.append(mat(bevel(low, 0.4, 1), M['crim']))
    return belt(join('Receiver', parts), Z(126), Z(130), 3.0)

def build_bracket():
    b = tprism('Bracket', cp([(20, 140), (110, 140), (110, 186), (70, 186), (68, 240), (54, 242), (48, 186), (20, 186)], 3), 20.0, top=4, bot=4, ends=3)
    parts = [mat(bevel(b, 0.5, 1), M['gun2'])]
    tube = lathe('t', [(X(10), 0), (X(10), 15), (X(110), 15), (X(110), 0)], 8, (0, Z(162)))
    parts.append(mat(bevel(tube, 0.5, 1), M['an']))
    for sgn in (1, -1): parts.append(kplate([(24, 146), (104, 146), (104, 156), (24, 156)], sgn, 20.0, 1.4, M['crim'], ch=1))
    return join('Bracket', parts)

def build_pump():
    p = lathe('Pump', [(X(220), 0), (X(220), 24), (X(226), 30), (X(250), 33), (X(256), 31), (X(480), 31), (X(492), 28), (X(500), 20), (X(500), 0)], 16, (0, Z(212)))
    for k in range(18):
        cut(p, box('kn', X(270 + 12 * k + 4), X(270 + 12 * k), -40, 40, Z(184), Z(176)))
    parts = [mat(bevel(p, 0.4, 1), M['crim'])]
    for sgn in (1, -1): parts.append(mat(bevel(cyl('cap', P(250, 214), 14.0, *sorted((sgn * 30, sgn * 34)), 'Y', 16), 0.6, 1), M['crim']))
    parts.append(mat(lathe('rod', [(X(160), 0), (X(160), 12), (X(220), 12), (X(220), 0)], 12, (0, Z(212))), M['gun2']))
    return join('Pump', parts)

def build_grip():
    G = [(700, 166), (790, 166), (800, 176), (860, 166), (884, 176), (870, 220), (868, 296), (826, 302), (806, 254), (784, 220), (770, 204), (740, 200), (720, 178)]
    g = tprism('Grip', cp(G, 6), 13.0, top=4, bot=6, ends=6)
    through(g, [(716, 172), (766, 172), (770, 194), (724, 194)], ch=3)      # trigger guard
    through(g, [(828, 204), (852, 196), (852, 270), (834, 278)], ch=4)      # skeleton hole
    parts = [mat(bevel(g, 0.5, 1), M['gun2'])]
    for sgn in (1, -1): parts.append(kplate([(810, 270), (868, 266), (866, 296), (826, 300)], sgn, 13.0, 2.0, M['crim'], ch=3))
    return join('Grip', parts)

def build_stock():
    S = [(880, 26), (1062, 26), (1062, 196), (1040, 196), (900, 176), (880, 166)]
    s = tprism('Stock', cp(S, 10), 25.0, top=12, bot=8, ends=6)
    parts = [mat(bevel(s, 0.6, 1), M['gun2'])]
    butt = tprism('butt', cp([(1058, 18), (1090, 14), (1096, 24), (1096, 192), (1060, 200)], 5), 29.0, top=9, bot=9, ends=4)
    parts.append(mat(bevel(butt, 0.5, 1), M['crim']))
    for sgn in (1, -1):
        parts.append(kplate([(900, 50), (1050, 50), (1050, 168), (920, 168), (900, 150)], sgn, 25.0, 2.2, M['gun2'], ch=6, rim=3, depth=1.2))
        parts.append(kplate([(1012, 62), (1030, 62), (1030, 104), (1022, 104), (1022, 70), (1012, 70)], sgn, 26.8, 1.2, M['an'], ch=0, bev=0.3))   # hook mark
        parts.append(kplate([(934, 80), (956, 80), (956, 102), (934, 102)], sgn, 26.8, 2.2, M['an'], ch=2))
        for x, y in ((896, 36), (1046, 36), (1046, 184)): parts.append(kpin((x, y), sgn, 27.2, 2.0, M['bare']))
    return belt(join('Stock', parts), Z(140), Z(144), 3.0)

def lattice():
    """wavy energy filaments wrapping the core: cyan + magenta, each a sine path around the tube"""
    import random; R = random.Random(5); out = []
    for k in range(30):
        ph = 2 * pi * k / 30; m = M['cy'] if k % 3 == 0 else M['mg']; pts = []
        for i in range(11):
            t = i / 10; x = X(330 + 290 * t); a = ph + 0.35 * sin(t * 8 + k * 0.9) + R.uniform(-0.04, 0.04)
            r = 28.5 + 1.5 * sin(t * 11 + k * 1.3)
            pts.append(Vector((x, r * cos(a), Z(100) + r * sin(a))))
        out.append(tube_path('fil', pts, 0.45, m, 3))
    return out

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Rail'] = build_rail(); O['Shroud'] = build_shroud(); O['Core'] = build_core(); O['Receiver'] = build_receiver(); log('upper')
    O['Bracket'] = build_bracket(); O['Pump'] = build_pump(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['GlowArcs'] = join('GlowArcs', lattice())
    O['GlowCore'] = mat(lathe('GlowCore', [(X(332), 0), (X(332), 24), (X(618), 24), (X(618), 0)], 16, (0, Z(100))), M['mg'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(742, 168), (752, 168), (754, 184), (746, 194), (742, 192), (746, 180)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('0A5-9', 46), lambda u, v, s=sgn: ((X(990) if s > 0 else X(1040)) - s * u, s * 27.4, Z(146) + v)))
        d.append(place(text_mesh('UAARCUNNIT 7', 60), lambda u, v, s=sgn: ((X(930) if s > 0 else X(1000)) - s * u, s * 27.4, Z(46) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Belial', dict(Decals='Stock', GlowArcs='Core', GlowCore='Core'), {'Trigger': P3(744, 168), 'Pump': P3(360, 212)})

run(build_all, 'bel')
