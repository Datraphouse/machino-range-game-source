# COBALT ARMS D2245 pump shotgun (Rare Grade). Ref: Rare Grade/Cobalt Arms.jpg, crop 0,180,1365,580, de-sheared k=0.05
# (refs/rare/cob_grid.png). Muzzle px 20, bore y 185, 1340 px -> ~965 mm.
# Identity: long blue upper housing with a cut-away window showing a brass mechanism, magazine tube underneath, grey
# ribbed pump forend, blue receiver with four cyan glow ports, mini red-dot on a riser rail, front post sight, grey pistol
# grip with rubber panel, skeletal folding stock (diagonal strut, cheek riser, tall blue butt). Marks replaced with own text.
import os
GID, ASSETS, GLB = 'cob', 'assets_rare_cob', 'cob.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 185, 0.72
C0 = (-0.48, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.1, 1.5, 0.4), C0),
         'q_front_hi': (rel(1.25, 1.1, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.95), C0),
         'q_front_low': (rel(1.2, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.2, -1.4, 0.4), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.6), C0), 'under': (rel(0.0, 0.002, -2.6), C0)}
GROUPS = {'upper': ['Housing', 'Receiver', 'Optic', 'Sight', 'Decals', 'Mech'], 'lower': ['Grip', 'Stock', 'Tube'],
          'attach': ['Pump', 'Trigger']}

def materials():
    base_materials()
    metals('cob', body='#4d6383', dark='#2a2d31', seed=5100)
    M['grey'] = worn('cob_grey', '#7d848c', '#6c737a', metal=0.85, rough=0.38, wear='#c2c7cc', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.5, dirt=0.5, rust=0.15, seed=5107)

# ------------------------------------------------------------------ upper housing with cut-away window + brass mech
def build_housing():
    st = [(X(20), Z(128), Z(242), 24.0, 9, 6), (X(60), Z(126), Z(242), 26.0, 10, 6), (X(60), Z(130), Z(240), 24.0, 13, 9),
          (X(590), Z(124), Z(240), 25.0, 13, 9), (X(590), Z(120), Z(246), 28.0, 11, 7), (X(610), Z(120), Z(246), 28.0, 11, 7)]
    h = oloft('Housing', st, crown=0.74, sh=0.5)
    through(h, [(110, 182), (300, 182), (330, 172), (420, 176), (520, 166), (590, 180), (590, 234), (110, 234)], ch=3)  # cut-away window
    cut(h, cyl('bore', (0, Z(185)), 11.0, X(10), X(70), 'X', 20))
    for k in range(12):                                         # top rib vents
        cut(h, box('tv', X(160 + 30 * k + 12), X(160 + 30 * k), -8, 8, Z(126) - 2.5, Z(126) + 4))
    parts = [mat(bevel(h, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(90, 140), (580, 132), (580, 150), (90, 158)], sgn, 25.0, 2.2, M['an'], ch=3))       # top spine plate
        parts.append(kplate([(30, 136), (62, 136), (62, 236), (30, 236)], sgn, 24.0, 2.6, M['an'], ch=4))         # muzzle band
        for x in (100, 590):
            parts.append(kpin((x, 238), sgn, 25.0, 2.2, M['bare']))
    mz = lathe('mz', [(X(8), 9), (X(8), 18), (X(14), 22), (X(34), 22), (X(34), 9)], 16, (0, Z(185)))
    for k in range(6):
        a = 2 * pi * k / 6
        g = box('g', X(10), X(26), -2.2, 2.2, 18, 26); g.rotation_euler = (a, 0, 0); bpy.context.view_layer.update()
        bpy.ops.object.select_all(action='DESELECT'); g.select_set(True); bpy.context.view_layer.objects.active = g
        bpy.ops.object.transform_apply(rotation=True); g.location.z = Z(185); cut(mz, g)
    parts.append(mat(bevel(mz, 0.4, 1), M['gm']))
    return belt(join('Housing', parts), Z(214), Z(220), 3.0)

def build_mech():
    out = [mat(box('core', X(590), X(110), -12, 12, Z(232), Z(190)), M['gm'])]
    for k in range(9):                                          # circuit-like ribs
        out.append(mat(bevel(box('r', X(120 + 52 * k + 30), X(120 + 52 * k), -15, 15, Z(226), Z(200 + (k % 3) * 6)), 0.4, 1), M['an']))
    cam = tprism('cam', cp([(310, 222), (360, 186), (420, 190), (440, 214), (400, 230)], 4), 14.0, top=3, bot=3, ends=3)
    out.append(mat(bevel(cam, 0.4, 1), M['brass']))
    out.append(mat(bevel(tprism('cam2', cp([(470, 214), (500, 192), (540, 196), (520, 228)], 3), 13.0, top=2, bot=2, ends=2), 0.4, 1), M['brass']))
    return join('Mech', out)

def build_tube():
    t = lathe('Tube', [(X(4), 0), (X(4), 12), (X(10), 15), (X(700), 15), (X(700), 0)], 16, (0, Z(262)))
    for k in range(3):
        t2 = lathe('c', [(X(30 + 8 * k), 14), (X(30 + 8 * k), 17), (X(34 + 8 * k), 17), (X(34 + 8 * k), 14)], 16, (0, Z(262)))
        t = join('Tube', [t, t2])
    return mat(bevel(t, 0.4, 1), M['an'])

def build_pump():
    st = [(X(60), Z(250), Z(320), 26.0, 9, 11), (X(100), Z(246), Z(326), 30.0, 11, 12), (X(560), Z(250), Z(316), 30.0, 11, 12),
          (X(590), Z(262), Z(300), 26.0, 9, 10)]
    p = oloft('Pump', st, crown=0.78, sh=0.55)
    for k in range(24):                                         # grip ribs (pocket rhythm)
        x0 = 112 + 18 * k
        pocket(p, [(x0, 276), (x0 + 9, 276), (x0 + 9, 312), (x0, 312)], 30.0, depth=2.6, ch=1)
    for k in range(10):
        cut(p, box('pb', X(120 + 44 * k + 20), X(120 + 44 * k), -14, 14, Z(320) - 4, Z(320) + 3))
    parts = [mat(bevel(p, 0.5, 1), M['rub'])]
    for sgn in (1, -1):
        parts.append(kplate([(80, 250), (340, 254), (380, 268), (520, 262), (580, 250), (588, 272), (80, 274)], sgn, 30.0, 2.4, M['grey'], ch=4))
    return belt(join('Pump', parts), Z(300), Z(305), 3.0)

# ------------------------------------------------------------------ receiver, optic, sight, grip, stock
def build_receiver():
    st = [(X(590), Z(118), Z(262), 30.0, 15, 12), (X(800), Z(112), Z(262), 31.0, 15, 12), (X(1000), Z(140), Z(250), 30.0, 12, 9),
          (X(1040), Z(150), Z(222), 24.0, 10, 8)]
    r = oloft('Receiver', st, crown=0.76, sh=0.55)
    pocket(r, [(820, 174), (980, 174), (980, 236), (820, 236)], 30.0, depth=3.0, ch=6)      # glow-port bay
    cut(r, box('ej', X(780), X(660), 28, 40, Z(160), Z(130)))
    for k in range(8):
        pocket(r, [(600 + 22 * k, 226), (610 + 22 * k, 226), (610 + 22 * k, 254), (600 + 22 * k, 254)], 31.0, depth=2.5, ch=1)
    parts = [mat(bevel(r, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(600, 126), (770, 120), (770, 206), (600, 214)], sgn, 31.0, 2.4, M['grey'], ch=5))
        parts.append(kplate([(990, 150), (1010, 150), (1010, 246), (990, 246)], sgn, 30.0, 2.0, M['an'], ch=3))
        for x, y in ((610, 250), (980, 246), (830, 166), (960, 166)):
            parts.append(kpin((x, y), sgn, 31.0, 2.4, M['bare']))
    return belt(join('Receiver', parts), Z(240), Z(246), 3.0)

def build_glow():
    out = []
    for sgn in (1, -1):
        for x, y in ((850, 200), (905, 192), (930, 205), (945, 188), (888, 216)):
            out.append(mat(cyl('gp', (sgn * 27.5, Z(y)), 6.0, X(x) - 0.01, X(x) + 0.01, 'X', 10) if False else
                           cyl('gp', P(x, y), 6.0, *sorted((sgn * 27.0, sgn * 28.6)), 'Y', 12), M['cyan']))
    return join('GlowPorts', out)

def build_optic():
    rail = tprism('rail', cp([(700, 96), (940, 92), (940, 120), (700, 124)], 3), 12.0, top=3, bot=0, ends=3)
    for k in range(14):
        cut(rail, box('rc', X(710 + 16 * k + 8), X(710 + 16 * k), -15, 15, Z(98), Z(90)))
    parts = [mat(bevel(rail, 0.3, 1), M['gm'])]
    riser = tprism('riser', cp([(820, 120), (880, 120), (870, 100), (830, 100)], 2), 10.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(riser, 0.3, 1), M['an']))
    body = oloft('ob', [(X(840), Z(52), Z(96), 14.0, 5, 3), (X(930), Z(66), Z(96), 14.0, 5, 3), (X(940), Z(76), Z(96), 12.0, 4, 3)], crown=0.7, sh=0.4)
    through(body, [(848, 62), (872, 60), (872, 84), (848, 84)], ch=2)
    parts.append(mat(bevel(body, 0.4, 1), M['an']))
    parts.append(mat(bevel(cyl('knob', P(880, 72), 7.0, 14, 18, 'Y', 14), 0.3, 1), M['gm']))
    O = join('Optic', parts)
    gl = mat(box('OpticGlass', X(870), X(869), -10, 10, Z(84), Z(62)), M['glass'])
    return O, gl

def build_sight():
    s = tprism('Sight', cp([(84, 124), (84, 92), (96, 74), (124, 74), (136, 92), (162, 104), (162, 126)], 3), 12.0, top=3, bot=0, ends=3)
    through(s, [(100, 92), (120, 92), (120, 112), (100, 112)], ch=1)
    return mat(bevel(s, 0.4, 1), M['an'])

GRIP = [(940, 240), (1000, 236), (1060, 280), (1080, 340), (1110, 400), (1104, 420), (1030, 446), (1000, 440), (1010, 410), (980, 330), (952, 290)]
def build_grip():
    g = tprism('Grip', smooth(PP(GRIP), 1), 18.0, top=0, bot=8, ends=8)
    parts = [mat(bevel(g, 0.6, 1), M['grey'])]
    for sgn in (1, -1):
        parts.append(kplate([(990, 300), (1040, 300), (1070, 400), (1030, 412), (1010, 380)], sgn, 18.0, 2.4, M['rub'], ch=3))
        for k in range(7):
            y = 312 + 13 * k
            parts.append(kplate([(1000 + 0.35 * (y - 300), y), (1036 + 0.35 * (y - 300), y), (1036 + 0.35 * (y - 300), y + 5), (1000 + 0.35 * (y - 300), y + 5)], sgn, 20.4, 1.2, M['rub'], ch=1))
    guard = tprism('guard', cp([(910, 250), (990, 250), (990, 300), (950, 304), (920, 290)], 3), 9.0, top=2, bot=2, ends=2)
    through(guard, [(928, 268), (980, 268), (978, 292), (940, 294)], ch=1)
    parts.append(mat(bevel(guard, 0.4, 1), M['an']))
    return join('Grip', parts)

def build_stock():
    strut = tprism('Stock', cp([(1000, 150), (1060, 140), (1100, 186), (1350, 320), (1346, 344), (1300, 344), (1060, 222), (1040, 230)], 6),
                   14.0, top=6, bot=6, ends=6)
    through(strut, [(1110, 210), (1270, 296), (1250, 306), (1100, 224)], ch=3)
    parts = [mat(bevel(strut, 0.5, 1), M['grey'])]
    butt = tprism('butt', cp([(1282, 124), (1360, 120), (1360, 300), (1340, 344), (1300, 344), (1290, 250), (1270, 200)], 6), 20.0, top=8, bot=8, ends=6)
    for k in range(7):
        pocket(butt, [(1316, 170 + 18 * k), (1350, 166 + 18 * k), (1350, 176 + 18 * k), (1316, 180 + 18 * k)], 20.0, depth=2.5, ch=1)
    parts.append(mat(bevel(butt, 0.5, 1), M['body']))
    cheek = oloft('cheek', [(X(1120), Z(140), Z(168), 16.0, 6, 4), (X(1280), Z(142), Z(196), 18.0, 7, 5)], crown=0.7, sh=0.5)
    parts.append(mat(bevel(cheek, 0.5, 1), M['rub']))
    parts.append(mat(bevel(tprism('post', cp([(1240, 190), (1280, 190), (1280, 246), (1252, 246)], 4), 12.0, top=2, bot=2, ends=2), 0.4, 1), M['an']))
    for sgn in (1, -1):
        for k in range(6):
            x0 = 1120 + 32 * k; y0 = 198 + 0.53 * (x0 - 1100)
            parts.append(kplate([(x0, y0 - 4), (x0 + 14, y0 + 3), (x0 + 14, y0 + 28), (x0, y0 + 21)], sgn, 14.0, 2.4, M['an'], ch=2))
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Housing'] = build_housing(); O['Mech'] = build_mech(); O['Tube'] = build_tube(); O['Pump'] = build_pump(); log('front')
    O['Receiver'] = build_receiver(); O['GlowPorts'] = build_glow()
    O['Optic'], O['OpticGlass'] = build_optic(); O['Sight'] = build_sight()
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(73)), 1.2, X(869) - 1.0, X(869) + 1.0, 'X', 12), M['dot'])
    O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('rear')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(944, 266), (958, 266), (962, 284), (952, 298), (946, 296), (950, 282)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('D-2245 / V-ENG', 150), lambda u, v, s=sgn: (X(200) - s * u, s * 27.6, Z(176) + v)))
        d.append(place(text_mesh('FIELD LOT 4', 80), lambda u, v, s=sgn: (X(630) - s * u, s * 33.6, Z(214) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'CobaltArms', dict(Decals='Housing', GlowPorts='Receiver', OpticGlass='Optic', OpticDot='Optic', Mech='Housing'),
                  {'Trigger': P3(946, 266), 'Pump': P3(320, 280)})

run(build_all, 'cob')
