# HYLEX-676 energy bullpup (Rare Grade). Ref: Rare Grade/Hylex-676.jpg, crop 50,120,1320,660, no shear
# (refs/rare/hyl_grid.png). Muzzle px 8, bore y 178, 1255 px -> ~853 mm.
# Identity: stacked-baffle muzzle brake, tall faceted slate upper with triangular cut-outs, open window with a cyan glass
# tube in a heavy bracket frame and a glowing hex badge, braided copper cables running back into brass terminals, faceted
# lower forend with slanted vents and bottom ribs, D-shaped skeletal grip frame, pistol grip, big panelled magazine behind
# the grip, stock with a quilted cheek panel and a tall butt, flip rear sight.
import os
GID, ASSETS, GLB = 'hyl', 'assets_rare_hyl', 'hyl.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 178, 0.68
C0 = (-0.43, 0, -0.09)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.3, 0.0), C0), 'hero': (rel(1.0, 1.4, 0.38), C0),
         'q_front_hi': (rel(1.15, 1.0, 0.85), C0), 'q_rear_hi': (rel(-1.2, 0.95, 0.9), C0),
         'q_front_low': (rel(1.1, -1.2, -0.45), C0), 'q_rear_right': (rel(-1.1, -1.3, 0.38), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.3), C0), 'under': (rel(0.0, 0.002, -2.3), C0)}
GROUPS = {'upper': ['Upper', 'Muzzle', 'Core', 'Cables', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    metals('hyl', body='#55657a', dark='#2c2f33', seed=6700)
    M['olive'] = worn('hyl_olive', '#4d5149', '#43473f', metal=0.8, rough=0.42, wear='#9a9e94', wear_rough=0.22, edge=1.0, patch=0.3, scratch=0.45, dirt=0.5, seed=6707)

def build_muzzle():
    m = lathe('Muzzle', [(X(8), 8), (X(8), 26)] + sum([[(X(14 + 26 * k), 26), (X(14 + 26 * k), 30), (X(30 + 26 * k), 30), (X(30 + 26 * k), 22)] for k in range(4)], []) + [(X(120), 22), (X(150), 18), (X(150), 8)], 8, (0, 0))
    for k in range(3):
        cut(m, _flat_prism('p', cp([(22 + 26 * k, 160), (32 + 26 * k, 160), (32 + 26 * k, 196), (22 + 26 * k, 196)], 3), 'Y', -40, 40))
    cut(m, cyl('b', (0, 0), 8.0, X(0), X(160), 'X', 16))
    parts = [mat(bevel(m, 0.4, 1), M['an'])]
    for x in (130, 142):
        parts.append(mat(lathe('c', [(X(x), 17), (X(x), 21), (X(x + 6), 21), (X(x + 6), 17)], 16, (0, 0)), M['gm']))
    return join('Muzzle', parts)

def build_upper():
    st = [(X(150), Z(70), Z(222), 22.0, 10, 8), (X(170), Z(62), Z(222), 25.0, 11, 9), (X(300), Z(52), Z(222), 25.0, 11, 9), (X(300), Z(50), Z(222), 34.0, 15, 11),
          (X(600), Z(28), Z(222), 38.0, 16, 11), (X(700), Z(30), Z(222), 38.0, 16, 11), (X(700), Z(32), Z(222), 32.0, 14, 11), (X(900), Z(38), Z(222), 32.0, 14, 11), (X(990), Z(86), Z(222), 28.0, 12, 10)]
    u = oloft('Upper', st, crown=0.7, sh=0.5)
    through(u, [(300, 96), (656, 96), (668, 112), (668, 210), (300, 210)], ch=4)               # core window
    pocket(u, [(706, 140), (960, 140), (960, 216), (706, 216)], 32.0, depth=22.0, ch=4)
    pocket(u, [(620, 150), (700, 150), (700, 216), (620, 216)], 38.0, depth=28.0, ch=3)       # cable bay
    for tri in ([(330, 70), (420, 60), (390, 82)], [(430, 76), (500, 46), (520, 76)], [(760, 92), (840, 70), (830, 100)], [(770, 106), (860, 100), (850, 120)]):
        pocket(u, tri, 36.0, depth=3.0, ch=2)
    for k in range(5):
        pocket(u, [(180 + 22 * k, 120), (190 + 22 * k, 116), (190 + 22 * k, 200), (180 + 22 * k, 204)], 25.0, depth=2.5, ch=1.5)
    for k in range(6):
        pocket(u, [(560 + 26 * k, 36), (576 + 26 * k, 36), (572 + 26 * k, 48), (564 + 26 * k, 48)], 38.0, depth=2.0, ch=1)
    parts = [mat(bevel(u, 0.6, 1), M['body'])]
    br = tprism('bracket', cp([(240, 94), (300, 94), (330, 100), (660, 96), (690, 120), (690, 216), (240, 216)], 6), 37.0, top=4, bot=4, ends=4)
    through(br, [(320, 112), (650, 112), (668, 128), (668, 200), (320, 200)], ch=4)
    parts.append(mat(bevel(br, 0.5, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(966, 150), (1000, 150), (1000, 212), (966, 212)], sgn, 30.0, 2.4, M['body'], ch=3))
        for x, y in ((340, 208), (590, 208), (180, 210)):
            parts.append(kpin((x, y), sgn, 37.0, 2.2, M['bare']))
    sight = tprism('rs', cp([(842, 30), (850, 10), (892, 10), (900, 30)], 2), 10.0, top=2, bot=0, ends=2)
    through(sight, [(862, 16), (880, 16), (880, 26), (862, 26)], ch=1)
    parts.append(mat(bevel(sight, 0.3, 1), M['an']))
    for (x0, x1, h, w) in ((200, 300, 4, 22), (600, 700, 6, 16), (720, 820, 2.5, 26), (920, 980, 8, 12), (380, 480, 3, 18), (500, 560, 10, 6)):
        zt = Z(28 + (x0 - 600) * (-34 / 430)) if x0 < 600 else Z(28 + (x0 - 600) * (10 / 300))
        parts.append(mat(bevel(box('tp', X(x0), X(x1), -w, w, zt - 1.0, zt + h), 0.6, 1), M['an']))
    for k in range(12):
        cut(parts[0], box('tv', X(640 + 24 * k + 10), X(640 + 24 * k), -14, 14, Z(30) - 3, Z(30) + 6))
    return belt(join('Upper', parts), Z(196), Z(202), 3.5)

def build_core():
    out = [rod((X(310), 0, Z(150)), (X(660), 0, Z(150)), 22.0, M['glass'], 24)]
    out.append(rod((X(320), 0, Z(150)), (X(650), 0, Z(150)), 9.0, M['gm'], 16))
    out.append(rod((X(300), 0, Z(186)), (X(660), 0, Z(186)), 9.0, M['gm'], 16))
    glow = rod((X(320), 0, Z(124)), (X(640), 0, Z(124)), 3.0, M['cyan'], 10)
    badge = tprism('hex', cp([(560, 70), (606, 70), (622, 100), (606, 128), (560, 128), (546, 100)], 3), 38.0, top=0, bot=0, ends=0)
    through(badge, [(570, 82), (598, 82), (608, 100), (598, 116), (570, 116), (558, 100)], ch=0)
    return join('Core', out), join('GlowCore', [glow, mat(badge, M['cyan'])])

def build_cables():
    out = []
    for k in range(8):
        y = (1 if k % 2 else -1) * (12 + 2.5 * (k // 2))
        pts = [(X(400), y, Z(190 - 3 * k)), (X(560), y, Z(196)), (X(700), y, Z(208 - 2 * k)), (X(820), y, Z(170 + 3 * k)), (X(920), y, Z(150 + 8 * (k // 2) * 2))]
        for a, b in zip(pts, pts[1:]): out.append(rod(a, b, 2.4, M['copper'], 8))
        out.append(rod((X(920), y, Z(150 + 8 * (k // 2) * 2)), (X(946), y, Z(150 + 8 * (k // 2) * 2)), 3.2, M['brass'], 10))
    return join('Cables', out)

LOWER = [(130, 222), (720, 222), (1000, 222), (1000, 282), (940, 290), (920, 470), (900, 500), (800, 512), (716, 508), (620, 430),
         (520, 362), (330, 336), (130, 330), (120, 260)]
def build_lower():
    f = tprism('Lower', cp(LOWER, 12), 22.0, top=10, bot=10, ends=10)
    through(f, [(722, 290), (790, 290), (800, 324), (744, 332)], ch=4)            # trigger window
    through(f, [(708, 344), (782, 344), (796, 404), (798, 478), (734, 488), (702, 424)], ch=10)
    through(f, [(872, 276), (940, 272), (958, 300), (940, 330), (892, 334), (874, 310)], ch=6)           # D-loop opening
    through(f, [(580, 258), (632, 258), (660, 300), (610, 304)], ch=4)
    for k in range(10):
        x0 = 352 + 9 * k
        through(f, [(x0, 270), (x0 + 4, 270), (x0 + 12, 254), (x0 + 8, 254)], ch=0) if False else pocket(f, [(x0, 272), (x0 + 5, 272), (x0 + 13, 252), (x0 + 8, 252)], 22.0, depth=3.0, ch=1)
    for k in range(16):
        pocket(f, [(330 + 17 * k, 300), (338 + 17 * k, 300), (338 + 17 * k, 326), (330 + 17 * k, 326)], 22.0, depth=2.8, ch=1)
    for k in range(6):
        pocket(f, [(160 + 26 * k, 284), (176 + 26 * k, 284), (176 + 26 * k, 296), (160 + 26 * k, 296)], 22.0, depth=2.5, ch=1.5)
    for tri in ([(260, 270), (300, 248), (310, 276)], [(140, 250), (180, 240), (170, 300)]):
        pocket(f, tri, 22.0, depth=3.0, ch=2)
    parts = [mat(bevel(f, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(400, 340), (520, 364), (622, 434), (604, 452), (506, 384), (400, 360)], sgn, 22.0, 2.6, M['olive'], ch=4))
        for k in range(6):
            parts.append(kplate([(420 + 30 * k, 352 + 8 * k), (430 + 30 * k, 356 + 8 * k), (430 + 30 * k, 384 + 8 * k), (420 + 30 * k, 380 + 8 * k)], sgn, 24.6, 1.6, M['an'], ch=0, bev=0.3))
        parts.append(kplate([(130, 222), (720, 222), (720, 236), (130, 236)], sgn, 22.0, 2.0, M['an'], ch=2))
    return belt(belt(belt(join('Lower', parts), Z(300), Z(306), 3.5), Z(250), Z(256), 3.0), Z(360), Z(365), 2.5)

def build_grip():
    g = tprism('Grip', smooth(PP([(796, 300), (866, 298), (884, 340), (908, 470), (828, 480), (802, 400)]), 1), 14.0, top=0, bot=7, ends=7)
    parts = [mat(bevel(g, 0.6, 1), M['olive'])]
    for sgn in (1, -1):
        parts.append(kplate([(814, 344), (872, 344), (892, 456), (834, 462)], sgn, 14.0, 2.0, M['rub'], ch=3))
    return belt(join('Grip', parts), Z(400), Z(406), 2.5)

def build_mag():
    m = tprism('Mag', cp([(920, 284), (1050, 284), (1086, 510), (1060, 530), (930, 520)], 8), 17.0, top=0, bot=8, ends=8)
    pocket(m, [(950, 310), (1036, 310), (1060, 480), (960, 486)], 17.0, depth=2.6, ch=6)
    out = [belt(mat(bevel(m, 0.6, 1), M['body']), Z(400), Z(406), 3.0)]
    for sgn in (1, -1):
        out.append(kplate([(960, 320), (1030, 320), (1006, 400), (966, 400)], sgn, 15.0, 2.4, M['body'], ch=4))
        out.append(kplate([(970, 412), (1040, 412), (1050, 476), (976, 476)], sgn, 15.0, 2.4, M['body'], ch=4))
        out.append(kplate([(930, 500), (1070, 506), (1072, 524), (934, 518)], sgn, 17.0, 2.2, M['an'], ch=2))
    return join('Mag', out)

STOCK = [(990, 86), (1220, 86), (1256, 120), (1262, 350), (1220, 360), (1120, 350), (1086, 290), (1000, 282)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 8), 17.0, top=11, bot=10, ends=10)
    pocket(s, [(1130, 260), (1200, 260), (1206, 330), (1150, 336)], 17.0, depth=9.0, ch=6)
    pocket(s, [(1010, 170), (1120, 170), (1120, 214), (1010, 214)], 17.0, depth=3.0, ch=4)
    parts = [mat(bevel(s, 0.6, 1), M['body'])]
    cheek = oloft('cheek', [(X(1030), Z(82), Z(124), 26.0, 10, 4), (X(1200), Z(82), Z(124), 26.0, 10, 4)], crown=0.7, sh=0.5)
    for i in range(6):
        cut(cheek, box('q', X(1046 + 26 * i + 18), X(1046 + 26 * i), -30, 30, Z(80) + 0, Z(80) + 4))
    parts.append(mat(bevel(cheek, 0.5, 1), M['olive']))
    parts.append(mat(bevel(box('cp', X(1060), X(1170), -12, 12, Z(82) - 1, Z(82) + 5), 0.6, 1), M['an']))
    for sgn in (1, -1):
        for k in range(5):
            parts.append(kplate([(1140 + 16 * k, 140), (1148 + 16 * k, 140), (1148 + 16 * k, 240), (1140 + 16 * k, 240)], sgn, 17.0, 2.6, M['an'], ch=1))
        parts.append(mat(bevel(cyl('kn', P(1240, 180), 9.0, *sorted((sgn * 17, sgn * 23)), 'Y', 18), 0.4, 1), M['gm']))
    return belt(belt(join('Stock', parts), Z(250), Z(256), 3.5), Z(160), Z(166), 3.0)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Upper'] = build_upper(); O['Core'], O['GlowCore'] = build_core(); O['Cables'] = build_cables(); log('upper')
    O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(782, 304), (794, 304), (800, 322), (790, 336), (784, 334), (788, 320)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('HX-676 // RATED KINETIC', 120), lambda u, v, s=sgn: ((X(760) if s > 0 else X(936)) - s * u, s * (38.6 if False else 32.6), Z(126) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Hylex676', dict(Decals='Upper', Core='Upper', GlowCore='Upper', Cables='Upper'),
                  {'Trigger': P3(786, 304), 'Mag': P3(990, 284)})

run(build_all, 'hyl')
