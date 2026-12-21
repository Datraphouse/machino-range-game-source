# HARD N STIFF energy pump shotgun (Rare Grade). Ref: Rare Grade/Hard N Stiff.jpg, crop 40,60,1570,520, de-sheared k=0.06,
# x0.85 (refs/rare/hns_grid.png). Muzzle px 5, bore y 228, 1280 px -> ~1000 mm.
# Identity: long suppressor with a perforated rear section, blue upper shroud with a dark front block, glowing blue slot
# section held by four bracket clips, under-barrel blue flashlight tube, big ribbed rubber pump, blue/white receiver with an
# emblem plate, holo emitter + panel, white pistol grip with blue base, skeletal adjustable stock with a blue cheek bar.
import os
GID, ASSETS, GLB = 'hns', 'assets_rare_hns', 'hns.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 228, 0.78
C0 = (-0.5, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.7, 0.0), C0), 'hero': (rel(1.15, 1.6, 0.42), C0),
         'q_front_hi': (rel(1.35, 1.15, 0.95), C0), 'q_rear_hi': (rel(-1.4, 1.05, 1.0), C0),
         'q_front_low': (rel(1.3, -1.35, -0.5), C0), 'q_rear_right': (rel(-1.3, -1.5, 0.42), C0),
         'front': (rel(2.7, 0.0, 0.0), C0), 'rear': (rel(-2.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.7), C0), 'under': (rel(0.0, 0.002, -2.7), C0)}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Barrel', 'Emitter', 'Decals'], 'lower': ['Grip', 'Stock', 'Light'],
          'attach': ['Pump', 'Trigger']}

def materials():
    base_materials()
    metals('hns', body='#233f94', dark='#25282d', seed=6300)
    M['white'] = worn('hns_white', '#dadde2', '#c9ccd2', metal=0.7, rough=0.36, wear='#f2f3f5', wear_rough=0.2, edge=0.8, patch=0.25, scratch=0.35, dirt=0.4, seed=6307)

def build_barrel():
    s = lathe('sup', [(X(5), 9), (X(5), 22), (X(12), 26), (X(176), 26), (X(180), 24), (X(246), 24), (X(246), 9)], 24, (0, 0))
    for i in range(6):
        for j in range(4):
            a = pi / 2 + (j - 1.5) * 0.42
            h = cyl('h', (0, 0), 3.2, 0, 40, 'Y', 10); h.rotation_euler = (0, 0, 0)
            h.location = (X(186 + 10 * i + 5 * (j % 2)), 0, 0); h.rotation_euler = (a - pi / 2, 0, 0)
            bpy.context.view_layer.update(); cut(s, h)
    cut(s, cyl('b', (0, 0), 9.0, X(0), X(20), 'X', 20))
    parts = [mat(bevel(s, 0.4, 1), M['gm'])]
    for x in (176, 244):
        parts.append(mat(lathe('c', [(X(x), 22), (X(x), 27), (X(x + 4), 27), (X(x + 4), 22)], 24, (0, 0)), M['an']))
    return join('Barrel', parts)

def build_shroud():
    st = [(X(232), Z(182), Z(270), 28.0, 11, 9), (X(250), Z(174), Z(276), 32.0, 13, 10), (X(790), Z(170), Z(276), 32.0, 13, 10),
          (X(800), Z(176), Z(270), 30.0, 12, 9)]
    s = oloft('Shroud', st, crown=0.7, sh=0.5)
    pocket(s, [(410, 196), (734, 196), (734, 252), (410, 252)], 32.0, depth=6.0, ch=4)         # glow slot bay
    for k in range(10):
        cut(s, box('tv', X(420 + 34 * k + 16), X(420 + 34 * k), -12, 12, Z(172) - 3, Z(172) + 5))
    parts = [mat(bevel(s, 0.6, 1), M['body'])]
    blk = oloft('blk', [(X(240), Z(186), Z(262), 33.0, 12, 9), (X(410), Z(186), Z(262), 33.0, 12, 9)], crown=0.75, sh=0.5)
    pocket(blk, [(300, 206), (390, 206), (390, 240), (300, 240)], 33.0, depth=3.0, ch=3)
    parts.append(mat(bevel(blk, 0.5, 1), M['an']))
    top = tprism('top', cp([(232, 164), (470, 164), (480, 176), (232, 176)], 3), 22.0, top=3, bot=0, ends=3)
    parts.append(mat(bevel(top, 0.3, 1), M['an']))
    for sgn in (1, -1):
        for x0 in (420, 520, 612, 700):                         # bracket clips
            parts.append(kplate([(x0 + 4, 192), (x0 + 16, 192), (x0 + 20, 200), (x0 + 20, 248), (x0 + 16, 256), (x0 + 4, 256), (x0, 248), (x0, 200)], sgn, 26.0, 9.0, M['an'], ch=3))
        parts.append(kplate([(250, 262), (800, 262), (800, 280), (250, 280)], sgn, 32.0, 2.4, M['an'], ch=3))
        for x, y in ((330, 222), (790, 186), (250, 186)):
            parts.append(kpin((x, y), sgn, 33.0, 2.2, M['bare']))
    rail = tprism('rail', cp([(420, 278), (800, 278), (800, 292), (420, 292)], 2), 14.0, top=0, bot=2, ends=2)
    for k in range(20):
        cut(rail, box('rc', X(428 + 18 * k + 9), X(428 + 18 * k), -16, 16, Z(296), Z(286)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    return belt(join('Shroud', parts), Z(256), Z(262), 3.0)

def build_glow():
    out = []
    for sgn in (1, -1):
        for k in range(12):
            x0 = 444 + 24 * k
            if any(abs(x0 + 4 - c) < 14 for c in (430, 530, 622, 710)): continue
            out.append(mat(box('g', X(x0 + 8), X(x0), *sorted((sgn * 25.6, sgn * 26.8)), Z(246), Z(202)), M['cyan']))
    return join('GlowSlots', out)

def build_light():
    l = lathe('Light', [(X(266), 0), (X(266), 26), (X(274), 30), (X(330), 30), (X(334), 28), (X(426), 28), (X(430), 24), (X(430), 0)], 24, (0, Z(337)))
    cut(l, cyl('lens', (0, Z(337)), 20.0, X(256), X(272), 'X', 24))
    parts = [mat(bevel(l, 0.4, 1), M['body'])]
    parts.append(mat(lathe('ring', [(X(330), 27), (X(330), 31), (X(338), 31), (X(338), 27)], 24, (0, Z(337))), M['an']))
    parts.append(mat(bevel(tprism('lm', cp([(350, 290), (420, 290), (420, 310), (350, 310)], 3), 12.0, top=2, bot=2, ends=2), 0.3, 1), M['an']))
    return join('Light', parts)

def build_pump():
    st = [(X(440), Z(286), Z(360), 30.0, 10, 13), (X(470), Z(282), Z(384), 36.0, 12, 15), (X(830), Z(282), Z(384), 36.0, 12, 15),
          (X(842), Z(288), Z(350), 30.0, 10, 12)]
    p = oloft('Pump', st, crown=0.8, sh=0.6)
    for k in range(18):
        x0 = 500 + 17 * k
        pocket(p, [(x0, 310), (x0 + 8, 310), (x0 + 8, 372), (x0, 372)], 36.0, depth=2.8, ch=1)
    parts = [mat(bevel(p, 0.6, 1), M['rub'])]
    for sgn in (1, -1):
        parts.append(kplate([(470, 288), (836, 288), (836, 302), (470, 302)], sgn, 34.0, 2.0, M['an'], ch=2))
    return belt(join('Pump', parts), Z(340), Z(346), 3.0)

def build_receiver():
    st = [(X(790), Z(172), Z(290), 31.0, 13, 10), (X(1090), Z(176), Z(290), 30.0, 13, 10), (X(1100), Z(186), Z(270), 26.0, 10, 8)]
    r = oloft('Receiver', st, crown=0.74, sh=0.5)
    pocket(r, [(940, 196), (1040, 196), (1040, 244), (940, 244)], 31.0, depth=3.0, ch=4)
    cut(r, box('ej', X(1000), X(900), 28, 40, Z(276), Z(256)))
    for k in range(8):
        cut(r, box('tv', X(810 + 32 * k + 14), X(810 + 32 * k), -12, 12, Z(174) - 3, Z(174) + 5))
    parts = [mat(bevel(r, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(800, 244), (860, 196), (930, 196), (930, 260), (1090, 260), (1090, 286), (800, 286)], sgn, 31.0, 2.2, M['white'], ch=4))
        parts.append(kplate([(1040, 200), (1086, 200), (1086, 240), (1040, 240)], sgn, 31.0, 2.4, M['white'], ch=3))
        parts.append(mat(bevel(cyl('disc', P(905, 222), 9.0, *sorted((sgn * 30, sgn * 35)), 'Y', 18), 0.4, 1), M['an']))
        parts.append(mat(bevel(cyl('pivot', P(910, 270), 13.0, *sorted((sgn * 30, sgn * 36)), 'Y', 18), 0.4, 1), M['an']))
        for k in range(4):
            parts.append(kplate([(820 + 16 * k, 252), (828 + 16 * k, 252), (828 + 16 * k, 284), (820 + 16 * k, 284)], sgn, 33.2, 2.6, M['an'], ch=1))
    return belt(join('Receiver', parts), Z(256), Z(262), 3.0)

def build_grip():
    g = tprism('Grip', smooth(PP([(940, 286), (1060, 286), (1080, 300), (1100, 410), (1104, 430), (1030, 440), (1020, 380), (990, 330), (950, 316)]), 1), 18.0, top=0, bot=8, ends=8)
    through(g, [(966, 300), (1010, 300), (1010, 324), (980, 326)], ch=2)
    parts = [mat(bevel(g, 0.6, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(1040, 300), (1070, 300), (1090, 404), (1050, 410)], sgn, 18.0, 2.4, M['white'], ch=3))
        parts.append(kplate([(1030, 410), (1100, 406), (1104, 430), (1034, 440)], sgn, 18.0, 2.2, M['body'], ch=3))
        for k in range(4):
            parts.append(kplate([(1046 + 8 * k, 340), (1050 + 8 * k, 340), (1056 + 8 * k, 396), (1052 + 8 * k, 396)], sgn, 20.4, 1.4, M['an'], ch=0, bev=0.3))
    return belt(join('Grip', parts), Z(380), Z(386), 2.5)

def build_stock():
    out = []
    bar = oloft('bar', [(X(1100), Z(182), Z(212), 22.0, 8, 4), (X(1250), Z(182), Z(212), 22.0, 8, 4)], crown=0.7, sh=0.5)
    out.append(mat(bevel(bar, 0.5, 1), M['body']))
    strut = tprism('Stock', cp([(1100, 212), (1140, 212), (1240, 300), (1236, 324), (1200, 324), (1100, 250)], 5), 12.0, top=4, bot=4, ends=4)
    through(strut, [(1130, 226), (1150, 226), (1210, 290), (1190, 300)], ch=2)
    out.append(mat(bevel(strut, 0.5, 1), M['an']))
    butt = tprism('butt', cp([(1236, 180), (1284, 182), (1286, 330), (1240, 330)], 6), 24.0, top=8, bot=8, ends=6)
    for k in range(9):
        pocket(butt, [(1262, 196 + 14 * k), (1288, 196 + 14 * k), (1288, 204 + 14 * k), (1262, 204 + 14 * k)], 24.0, depth=2.5, ch=1)
    out.append(mat(bevel(butt, 0.5, 1), M['body']))
    for y in (0,):
        out.append(rod((X(1090), 0, Z(250)), (X(1240), 0, Z(250)), 6.0, M['an'], 12))
    out.append(mat(bevel(cyl('kn', P(1090, 196), 12.0, -14, 14, 'Y', 20), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        for k in range(5):
            out.append(kplate([(1120 + 22 * k, 186), (1128 + 22 * k, 186), (1128 + 22 * k, 208), (1120 + 22 * k, 208)], sgn, 22.0, 2.0, M['an'], ch=1))
    return join('Stock', out)

def build_emitter():
    e = tprism('Emitter', cp([(910, 152), (978, 152), (984, 172), (906, 172)], 4), 14.0, top=4, bot=0, ends=3)
    return mat(bevel(e, 0.4, 1), M['an'])

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shroud'] = build_shroud(); O['GlowSlots'] = build_glow(); O['Light'] = build_light(); log('front')
    O['Pump'] = build_pump(); O['Receiver'] = build_receiver(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Emitter'] = build_emitter()
    O['GlowBulb'] = mat(tprism('GlowBulb', cp([(920, 140), (966, 140), (970, 154), (916, 154)], 6), 10.0, top=5, bot=0, ends=4), M['cyan'])
    pan = tprism('GlowHolo', cp([(808, 62), (982, 62), (982, 152), (812, 158)], 4), 0.8, top=0, bot=0, ends=0)
    for v in pan.data.vertices:
        v.co.x, v.co.y = X(945) + v.co.y, (v.co.x - X(895))
    O['GlowHolo'] = mat(pan, M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(110)), 1.4, X(945) - 1.0, X(945) + 1.0, 'X', 12), M['dot'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(976, 298), (988, 298), (992, 314), (984, 326), (978, 324), (982, 312)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('STIFF-12', 54), lambda u, v, s=sgn: ((X(944) if s > 0 else X(1012)) - s * u, s * 34.2, Z(232) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'HardNStiff', dict(Decals='Shroud', GlowSlots='Shroud', GlowBulb='Emitter', GlowHolo='Emitter', OpticDot='Emitter', Light='Shroud'),
                  {'Trigger': P3(978, 298), 'Pump': P3(640, 330)})

run(build_all, 'hns')
