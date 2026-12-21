# FALCON-56 energy sniper rifle (Rare Grade). Ref: Rare Grade/Falcon-56.jpg, crop 20,90,1580,560, de-sheared k=0.055,
# x0.85 (refs/rare/fal_grid.png). Muzzle px 8, bore y 228, 1312 px -> ~1207 mm (long).
# Identity: big hex muzzle brake with three ports and a blue sleeve, long bare barrel, tall octagonal blue handguard with a
# cyan energy channel and top slots, white diagonal stripes, receiver with cyan circuit window, magazine, thumbhole stock
# with a cyan circuit comb and a tall butt, side battery pack, big boxy scope with cyan lenses + holo panel, folded bipod.
import os
GID, ASSETS, GLB = 'fal', 'assets_rare_fal', 'fal.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 228, 0.92
C0 = (-0.62, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 3.2, 0.0), C0), 'hero': (rel(1.4, 1.9, 0.5), C0),
         'q_front_hi': (rel(1.6, 1.4, 1.1), C0), 'q_rear_hi': (rel(-1.7, 1.3, 1.2), C0),
         'q_front_low': (rel(1.5, -1.6, -0.6), C0), 'q_rear_right': (rel(-1.5, -1.8, 0.5), C0),
         'front': (rel(3.2, 0.0, 0.0), C0), 'rear': (rel(-3.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 3.2), C0), 'under': (rel(0.0, 0.002, -3.2), C0)}
GROUPS = {'upper': ['Handguard', 'Receiver', 'Barrel', 'Scope', 'Decals'], 'lower': ['Stock', 'Grip', 'Bipod'],
          'attach': ['Mag', 'Trigger', 'Battery']}

def materials():
    base_materials()
    metals('fal', body='#27428c', dark='#2b2e34', seed=5900)
    M['grey'] = worn('fal_grey', '#767d87', '#686f79', metal=0.85, rough=0.38, wear='#bcc2c9', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.45, dirt=0.4, seed=5907)
    M['stripe'] = simple('fal_stripe', '#e4e6e8', metal=0.3, rough=0.45)

def build_barrel():
    b = lathe('Barrel', [(X(250), 0), (X(250), 12), (X(560), 12), (X(560), 0)], 20, (0, 0))
    parts = [mat(bevel(b, 0.3, 1), M['grey'])]
    mz = lathe('mz', [(X(8), 7), (X(8), 30), (X(16), 36), (X(160), 36), (X(166), 30), (X(166), 7)], 6, (0, 0))
    for k in range(3):
        cut(mz, _flat_prism('p', cp([(28 + 44 * k, 202), (60 + 44 * k, 202), (60 + 44 * k, 254), (28 + 44 * k, 254)], 8), 'Y', -40, 40))
    cut(mz, cyl('b', (0, 0), 7.0, X(0), X(180), 'X', 16))
    parts.append(mat(bevel(mz, 0.5, 1), M['grey']))
    sl = lathe('sl', [(X(160), 12), (X(160), 33), (X(168), 36), (X(250), 36), (X(260), 28), (X(260), 12)], 8, (0, 0))
    parts.append(mat(bevel(sl, 0.5, 1), M['body']))
    for x in (175, 215):
        parts.append(mat(lathe('c', [(X(x), 34), (X(x), 38), (X(x + 6), 38), (X(x + 6), 34)], 8, (0, 0)), M['an']))
    return join('Barrel', parts)

def build_handguard():
    st = [(X(530), Z(160), Z(280), 30.0, 13, 11), (X(545), Z(146), Z(290), 36.0, 16, 13), (X(880), Z(146), Z(296), 36.0, 16, 13),
          (X(900), Z(156), Z(300), 34.0, 14, 12)]
    h = oloft('Handguard', st, crown=0.72, sh=0.5)
    cut(h, cyl('bore', (0, 0), 14.0, X(500), X(570), 'X', 20))
    pocket(h, [(590, 198), (830, 198), (830, 236), (590, 236)], 36.0, depth=5.0, ch=4)        # energy channel bay
    for k in range(4):
        through(h, [(628 + 42 * k, 166), (660 + 42 * k, 166), (660 + 42 * k, 180), (628 + 42 * k, 180)], ch=2)
    for k in range(9):
        cut(h, box('tv', X(560 + 34 * k + 14), X(560 + 34 * k), -18, 18, Z(146) - 4, Z(146) + 4))
    parts = [mat(bevel(h, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(560, 240), (880, 240), (890, 262), (560, 262)], sgn, 36.0, 2.6, M['grey'], ch=4))
        parts.append(kplate([(760, 268), (840, 268), (840, 286), (760, 286)], sgn, 36.0, 2.4, M['an'], ch=2))
        for k in range(5):
            parts.append(kplate([(566 + 14 * k, 196), (574 + 14 * k, 196), (574 + 14 * k, 236), (566 + 14 * k, 236)], sgn, 36.0, 2.6, M['an'], ch=1))
        for x0 in (800, 830):
            parts.append(kplate([(x0, 150), (x0 + 16, 150), (x0 + 50, 286), (x0 + 34, 286)], sgn, 36.0, 0.5, M['stripe'], ch=0, bev=0.2))
    return belt(join('Handguard', parts), Z(268), Z(274), 3.5)

def build_channel():
    out = []
    for sgn in (1, -1):
        out.append(mat(box('ch', X(826), X(594), *sorted((sgn * 31.4, sgn * 32.4)), Z(232), Z(204)), M['cyan']))
        out.append(mat(box('ch2', X(1018), X(932), *sorted((sgn * 30.4, sgn * 31.4)), Z(232), Z(184)), M['cyan']))
        out.append(mat(box('ch3', X(1250), X(1150), *sorted((sgn * 30.4, sgn * 31.4)), Z(206), Z(190)), M['cyan']))
    return join('GlowChannel', out)

def build_receiver():
    st = [(X(900), Z(160), Z(300), 32.0, 13, 11), (X(1140), Z(166), Z(300), 32.0, 13, 11), (X(1140), Z(170), Z(260), 30.0, 12, 10)]
    r = oloft('Receiver', st, crown=0.74, sh=0.5)
    pocket(r, [(928, 180), (1022, 180), (1022, 236), (928, 236)], 32.0, depth=4.0, ch=4)
    parts = [mat(bevel(r, 0.6, 1), M['grey'])]
    for sgn in (1, -1):
        parts.append(kplate([(900, 244), (1060, 244), (1080, 300), (900, 300)], sgn, 32.0, 2.4, M['body'], ch=5))
        parts.append(kplate([(1030, 184), (1060, 184), (1060, 236), (1030, 236)], sgn, 32.0, 2.2, M['an'], ch=2))
        for k in range(4):
            parts.append(kplate([(1070 + 16 * k, 180), (1078 + 16 * k, 180), (1078 + 16 * k, 238), (1070 + 16 * k, 238)], sgn, 32.0, 2.6, M['an'], ch=1))
        for x, y in ((910, 170), (1130, 176), (1130, 290)):
            parts.append(kpin((x, y), sgn, 32.0, 2.4, M['bare']))
    rail = tprism('rail', cp([(900, 144), (1080, 144), (1080, 160), (900, 160)], 2), 14.0, top=3, bot=0, ends=2)
    for k in range(11):
        cut(rail, box('rc', X(906 + 16 * k + 8), X(906 + 16 * k), -16, 16, Z(150), Z(140)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    return belt(join('Receiver', parts), Z(270), Z(276), 3.0)

STOCK = [(1140, 170), (1280, 172), (1300, 186), (1322, 186), (1322, 360), (1290, 370), (1214, 372), (1186, 380), (1160, 398), (1136, 412), (1110, 416), (1092, 406),
         (1076, 372), (1058, 332), (1046, 300), (1100, 300)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 8), 26.0, top=11, bot=10, ends=10)
    through(s, [(1124, 256), (1192, 250), (1206, 280), (1196, 312), (1166, 340), (1140, 334), (1122, 300)], ch=8)       # thumbhole
    for k in range(6):
        pocket(s, [(1220 + 14 * k, 230), (1228 + 14 * k, 230), (1228 + 14 * k, 320), (1220 + 14 * k, 320)], 26.0, depth=2.6, ch=1)
    parts = [mat(bevel(s, 0.6, 1), M['body'])]
    comb = oloft('comb', [(X(1140), Z(168), Z(212), 28.0, 11, 4), (X(1280), Z(170), Z(212), 26.0, 10, 4)], crown=0.7, sh=0.5)
    parts.append(mat(bevel(comb, 0.5, 1), M['grey']))
    pad = tprism('pad', cp([(1300, 184), (1328, 184), (1328, 364), (1300, 368)], 6), 30.0, top=8, bot=8, ends=6)
    parts.append(mat(bevel(pad, 0.5, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(1060, 312), (1084, 312), (1106, 372), (1118, 400), (1100, 404), (1084, 374)], sgn, 26.0, 2.4, M['grey'], ch=4))
        for x0 in (1240, 1262):
            parts.append(kplate([(x0, 176), (x0 + 14, 176), (x0 - 10, 216), (x0 - 24, 216)], sgn, 28.0, 0.5, M['stripe'], ch=0, bev=0.2))
    return belt(join('Stock', parts), Z(240), Z(246), 3.0)

def build_battery():
    b = tprism('Battery', cp([(1216, 312), (1290, 312), (1290, 362), (1216, 362)], 5), 34.0, top=4, bot=4, ends=4)
    for k in range(4):
        pocket(b, [(1224 + 16 * k, 320), (1234 + 16 * k, 320), (1234 + 16 * k, 354), (1224 + 16 * k, 354)], 34.0, depth=2.5, ch=1)
    return mat(bevel(b, 0.5, 1), M['an'])

def build_mag():
    m = tprism('Mag', cp([(900, 300), (1030, 300), (1024, 378), (904, 378)], 5), 22.0, top=0, bot=6, ends=6)
    for k in range(5):
        pocket(m, [(916 + 20 * k, 312), (926 + 20 * k, 312), (926 + 20 * k, 366), (916 + 20 * k, 366)], 22.0, depth=2.6, ch=1)
    return belt(mat(bevel(m, 0.5, 1), M['grey']), Z(350), Z(356), 2.5)

def build_scope():
    st = [(X(846), Z(66), Z(132), 26.0, 10, 8), (X(880), Z(58), Z(140), 32.0, 13, 10), (X(1060), Z(62), Z(140), 32.0, 13, 10),
          (X(1095), Z(76), Z(134), 26.0, 10, 8)]
    s = tprism('Scope', cp([(846, 66), (870, 56), (1000, 58), (1000, 72), (1060, 64), (1095, 76), (1095, 134), (1060, 140), (880, 142), (846, 132)], 4), 32.0, top=12, bot=8, ends=6)
    cut(s, cyl('lens', (0, Z(100)), 16.0, X(830), X(870), 'X', 24))
    cut(s, cyl('ep', (0, Z(100)), 12.0, X(1080), X(1110), 'X', 20))
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(890, 70), (1060, 74), (1060, 96), (890, 96)], sgn, 32.0, 2.2, M['grey'], ch=3))
        parts.append(mat(bevel(cyl('turret', P(1050, 104), 11.0, *sorted((sgn * 32, sgn * 40)), 'Y', 18), 0.4, 1), M['an']))
        parts.append(mat(bevel(cyl('lensrim', P(900, 100), 34.0, *sorted((sgn * 31, sgn * 34)), 'Y', 10), 0.4, 1), M['an']))
        parts.append(mat(cyl('lensglow', P(900, 100), 28.0, *sorted((sgn * 33, sgn * 35)), 'Y', 10), M['cyan']))
        parts.append(kplate([(936, 98), (1000, 96), (1000, 130), (936, 132)], sgn, 32.0, 3.0, M['grey'], ch=3))
        parts.append(kplate([(944, 112), (994, 111), (994, 115), (944, 116)], sgn, 35.0, 0.5, M['cyan'], ch=0, bev=0.2))
    mount = tprism('mount', cp([(940, 138), (1070, 138), (1070, 148), (940, 148)], 2), 18.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(mount, 0.3, 1), M['an']))
    for x in (960, 1050):
        parts.append(mat(bevel(tprism('ring', cp([(x, 128), (x + 20, 128), (x + 20, 146), (x, 146)], 2), 22.0, top=2, bot=0, ends=2), 0.3, 1), M['gm']))
    return join('Scope', parts)

def build_bipod():
    out = []
    for sgn in (1, -1):
        legA = tprism('legA', cp([(352, 312), (420, 314), (600, 306), (600, 326), (420, 336), (380, 340), (352, 362)], 4), 6.0, top=2, bot=2, ends=2, yc=sgn * 10)
        legB = tprism('legB', cp([(420, 334), (600, 324), (700, 314), (716, 330), (690, 348), (450, 360), (420, 384)], 4), 6.0, top=2, bot=2, ends=2, yc=sgn * 10)
        out.append(mat(bevel(legA, 0.4, 1), M['grey']))
        out.append(mat(bevel(legB, 0.4, 1), M['body']))
        out.append(mat(bevel(tprism('foot', cp([(344, 314), (366, 312), (370, 366), (348, 368)], 3), 8.0, top=2, bot=2, ends=2, yc=sgn * 10), 0.4, 1), M['an']))
        out.append(kplate([(590, 330), (680, 322), (680, 334), (590, 342)], sgn, 16.0, 1.4, M['cyan'], ch=1))
    cab = [Vector(P3(x, y)) for x, y in ((640, 342), (626, 370), (650, 380), (676, 372), (684, 348))]
    for p0, p1 in zip(cab, cab[1:]):
        out.append(rod(p0, p1, 2.6, M['an'], 8))
    out.append(mat(bevel(cyl('hinge', P(690, 322), 12.0, -14, 14, 'Y', 18), 0.4, 1), M['an']))
    out.append(mat(bevel(tprism('clamp', cp([(640, 286), (720, 286), (720, 306), (640, 306)], 3), 16.0, top=2, bot=2, ends=2), 0.4, 1), M['an']))
    return join('Bipod', out)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Handguard'] = build_handguard(); O['GlowChannel'] = build_channel(); O['Receiver'] = build_receiver(); log('upper')
    O['Stock'] = build_stock(); O['Battery'] = build_battery(); O['Mag'] = build_mag(); O['Scope'] = build_scope(); O['Bipod'] = build_bipod()
    for nm, x in (('GlowLensF', 850), ('GlowLensR', 1092)):
        O[nm] = mat(cyl(nm, (0, Z(100)), 15.5 if x < 900 else 11.5, X(x) - 0.5, X(x) + 0.5, 'X', 24), M['cyan'])
    pan = tprism('GlowHolo', cp([(796, 110), (870, 108), (880, 148), (800, 150)], 4), 0.8, top=0, bot=0, ends=0)
    for v in pan.data.vertices:
        v.co.x, v.co.y = X(900) + v.co.y, (v.co.x - X(838))
    O['GlowHolo'] = mat(pan, M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(100)), 1.4, X(860) - 1.0, X(860) + 1.0, 'X', 12), M['dot'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(1040, 290), (1052, 290), (1056, 310), (1046, 326), (1040, 324), (1044, 310)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('FALCON-56 // LONGWATCH', 150), lambda u, v, s=sgn: ((X(880) if s > 0 else X(580)) - s * u, s * 39.2, Z(252) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Falcon56', dict(Decals='Handguard', GlowChannel='Handguard', GlowLensF='Scope', GlowLensR='Scope', GlowHolo='Scope', OpticDot='Scope', Battery='Stock', Bipod='Handguard'),
                  {'Trigger': P3(1042, 290), 'Mag': P3(960, 300)})

run(build_all, 'fal')
