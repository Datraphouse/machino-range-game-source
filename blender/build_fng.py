# FINE N GORY scout bullpup with deployed bipod (Rare Grade). Ref: Rare Grade/Fine N Gory.jpg, crop 0,100,1366,650,
# de-sheared k=0.12, x0.95 (refs/rare/fng_grid.png). Muzzle px 5, bore y 296, 1285 px -> ~965 mm.
# Identity: perforated heat-tinted suppressor, gas block + ribbed barrel segment, side rail arm, slate upper handguard with
# slanted vents and a slot row, lower handguard with vents, top rail with a flip sight, receiver with an open bay showing
# copper/brass pipes and canisters, grip loop, big hex-textured grip/mag module, hooked stock, boxy scope with cyan lens,
# deployed two-leg bipod.
import os
GID, ASSETS, GLB = 'fng', 'assets_rare_fng', 'fng.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 296, 0.75
C0 = (-0.48, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.1, 1.55, 0.4), C0),
         'q_front_hi': (rel(1.3, 1.1, 0.9), C0), 'q_rear_hi': (rel(-1.35, 1.0, 1.0), C0),
         'q_front_low': (rel(1.25, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.45, 0.4), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.6), C0), 'under': (rel(0.0, 0.002, -2.6), C0)}
GROUPS = {'upper': ['Upper', 'Barrel', 'Scope', 'Pipes', 'Decals'], 'lower': ['Lower', 'Stock', 'Bipod'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    metals('fng', body='#56667c', dark='#2a2c2f', seed=6100)
    M['tint'] = worn('fng_tint', '#4d4f63', '#5b4d63', metal=1.0, rough=0.3, wear='#9aa0b4', wear_rough=0.18, edge=0.8, patch=0.4, scratch=0.4, dirt=0.4, seed=6107)

def build_barrel():
    sup = lathe('sup', [(X(5), 6), (X(5), 22), (X(12), 26), (X(232), 26), (X(240), 20), (X(240), 6)], 20, (0, 0))
    for i in range(9):
        for j, (yy_, sh) in enumerate(((282, 0), (296, 11), (310, 0))):
            cut(sup, cyl('h', P(28 + 22 * i + sh, yy_), 3.6, -30, 30, 'Y', 10))
    parts = [mat(bevel(sup, 0.4, 1), M['tint'])]
    b = lathe('b', [(X(240), 0), (X(240), 14), (X(300), 14), (X(306), 20), (X(400), 20), (X(400), 0)], 16, (0, 0))
    parts.append(mat(bevel(b, 0.4, 1), M['gm']))
    rib = lathe('rib', [(X(400), 0), (X(400), 18)] + sum([[(X(404 + 8 * k), 18), (X(404 + 8 * k), 23), (X(408 + 8 * k), 23), (X(408 + 8 * k), 18)] for k in range(7)], []) + [(X(462), 18), (X(462), 0)], 16, (0, 0))
    parts.append(mat(rib, M['an']))
    gb = tprism('gb', cp([(310, 268), (390, 268), (390, 330), (310, 330)], 6), 22.0, top=5, bot=5, ends=5)
    parts.append(mat(bevel(gb, 0.5, 1), M['gm']))
    arm = tprism('arm', cp([(290, 250), (500, 250), (500, 268), (290, 268)], 3), 26.0, top=2, bot=2, ends=2)
    for k in range(10):
        pocket(arm, [(300 + 20 * k, 254), (310 + 20 * k, 254), (310 + 20 * k, 264), (300 + 20 * k, 264)], 26.0, depth=2.0, ch=1)
    parts.append(mat(bevel(arm, 0.4, 1), M['an']))
    return join('Barrel', parts)

def build_upper():
    st = [(X(460), Z(218), Z(306), 26.0, 11, 8), (X(470), Z(212), Z(310), 30.0, 13, 9), (X(800), Z(212), Z(310), 30.0, 13, 9),
          (X(810), Z(220), Z(300), 27.0, 11, 8)]
    u = oloft('Upper', st, crown=0.72, sh=0.5)
    for k in range(6):
        x0 = 500 + 14 * k
        through(u, [(x0, 268), (x0 + 6, 268), (x0 + 18, 244), (x0 + 12, 244)], ch=1)
    for k in range(6):
        through(u, [(612 + 30 * k, 236), (632 + 30 * k, 236), (632 + 30 * k, 244), (612 + 30 * k, 244)], ch=1)
    for k in range(10):
        cut(u, box('tv', X(470 + 32 * k + 14), X(470 + 32 * k), -12, 12, Z(212) - 2.5, Z(212) + 5))
    parts = [mat(bevel(u, 0.5, 1), M['body'])]
    lo = oloft('lo', [(X(500), Z(300), Z(352), 26.0, 8, 9), (X(800), Z(300), Z(352), 26.0, 8, 9)], crown=0.8, sh=0.55)
    for k in range(8):
        x0 = 626 + 16 * k
        through(lo, [(x0, 324), (x0 + 6, 324), (x0 + 18, 304), (x0 + 12, 304)], ch=1)
    parts.append(mat(bevel(lo, 0.5, 1), M['an']))
    bar = tprism('bar', cp([(500, 346), (960, 340), (960, 380), (520, 380)], 4), 14.0, top=4, bot=4, ends=4)
    parts.append(mat(bevel(bar, 0.4, 1), M['body']))
    rail = tprism('rail', cp([(420, 198), (660, 204), (660, 216), (420, 216)], 2), 12.0, top=3, bot=0, ends=2)
    for k in range(14):
        cut(rail, box('rc', X(430 + 16 * k + 8), X(430 + 16 * k), -16, 16, Z(204), Z(192)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    parts.append(mat(bevel(tprism('ear', cp([(424, 176), (440, 176), (446, 198), (420, 198)], 2), 12.0, top=2, bot=0, ends=2), 0.3, 1), M['an']))
    for (x0, x1, h, w) in ((700, 790, 3, 14), (480, 600, 5, 8)):
        parts.append(mat(bevel(box('sp', X(x0), X(x1), -w, w, Z(212) - 0.5, Z(212) + h), 0.6, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(536, 262), (590, 262), (590, 274), (536, 274)], sgn, 30.0, 2.2, M['gm'], ch=2))
        for k in range(6):
            parts.append(kplate([(690 + 20 * k, 254), (698 + 20 * k, 254), (698 + 20 * k, 300), (690 + 20 * k, 300)], sgn, 30.0, 2.6, M['an'], ch=1))
        for x, y in ((480, 230), (790, 230), (520, 370), (940, 370)):
            parts.append(kpin((x, y), sgn, 30.0, 2.2, M['bare']))
    return belt(join('Upper', parts), Z(290), Z(296), 3.0)

def build_receiver():
    st = [(X(800), Z(222), Z(346), 36.0, 15, 11), (X(1130), Z(222), Z(346), 36.0, 15, 11)]
    r = oloft('Receiver', st, crown=0.74, sh=0.5)
    for k in range(12):
        cut(r, box('tv', X(810 + 26 * k + 12), X(810 + 26 * k), -14, 14, Z(222) - 3, Z(222) + 5))
    pocket(r, [(920, 244), (1118, 244), (1118, 334), (920, 334)], 31.0, depth=14.0, ch=4)   # open pipe bay
    parts = [mat(bevel(r, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(810, 232), (910, 232), (910, 300), (810, 300)], sgn, 31.0, 2.4, M['body'], ch=5))
        parts.append(kplate([(1130, 330), (1180, 330), (1180, 346), (1130, 346)], sgn, 31.0, 2.0, M['an'], ch=2))
    for k, (x0, x1, h, w) in enumerate(((812, 900, 4, 22), (1000, 1060, 7, 16), (1070, 1126, 2, 26))):
        parts.append(mat(bevel(box('tp', X(x0), X(x1), -w, w, Z(222) - 0.5, Z(222) + h), 0.8, 1), M['an']))
    return belt(join('Receiver', parts), Z(320), Z(326), 3.0)

def build_pipes():
    out = []
    for sgn in (1, -1):
        y = sgn * 22
        for (xa, xb, z) in ((980, 1040, 268), (1060, 1110, 268), (1020, 1080, 300)):
            out.append(rod((X(xa), y, Z(z)), (X(xb), y, Z(z)), 7.0, M['copper'], 14))
            out.append(rod((X(xa) + 2, y, Z(z)), (X(xa) - 2, y, Z(z)), 8.0, M['bare'], 14))
        pts = [(X(930), y, Z(330)), (X(950), y, Z(290)), (X(980), y, Z(280)), (X(1120), y, Z(282))]
        for a, b in zip(pts, pts[1:]): out.append(rod(a, b, 3.2, M['brass'], 10))
        pts = [(X(940), y, Z(330)), (X(970), y, Z(306)), (X(1120), y, Z(312))]
        for a, b in zip(pts, pts[1:]): out.append(rod(a, b, 3.2, M['steel'] if 'steel' in M else M['bare'], 10))
    return join('Pipes', out)

STOCK = [(1120, 230), (1270, 252), (1290, 262), (1290, 340), (1262, 360), (1262, 444), (1240, 444), (1222, 380), (1170, 400), (1130, 346)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 8), 18.0, top=10, bot=10, ends=10)
    for k in range(5):
        pocket(s, [(1150 + 20 * k, 270), (1160 + 20 * k, 270), (1160 + 20 * k, 330), (1150 + 20 * k, 330)], 18.0, depth=2.6, ch=1)
    parts = [mat(bevel(s, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(1130, 340), (1170, 340), (1200, 380), (1170, 390)], sgn, 18.0, 2.2, M['an'], ch=3))
    return belt(join('Stock', parts), Z(300), Z(306), 3.0)

def build_lower():
    g = tprism('Lower', cp([(830, 346), (1000, 346), (1000, 420), (960, 440), (880, 440), (840, 410)], 8), 24.0, top=6, bot=8, ends=8)
    through(g, [(896, 368), (946, 368), (950, 408), (900, 412)], ch=8)
    parts = [belt(mat(bevel(g, 0.6, 1), M['body']), Z(420), Z(426), 3.0)]
    t = tprism('ThumbBody', cp([(996, 340), (1136, 340), (1172, 392), (1150, 426), (1000, 426)], 8), 21.0, top=8, bot=8, ends=8)
    through(t, [(1004, 356), (1040, 350), (1058, 372), (1050, 398), (1016, 404), (998, 384)], ch=7)
    parts.append(belt(mat(bevel(t, 0.6, 1), M['body']), Z(414), Z(419), 2.5))
    for sgn in (1, -1):
        parts.append(kplate([(1072, 352), (1130, 352), (1152, 390), (1080, 400)], sgn, 21.0, 2.2, M['an'], ch=3))
        parts.append(kpin((1100, 412), sgn, 21.0, 2.0, M['bare']))
    return join('Lower', parts)

def build_mag():
    m = tprism('Mag', cp([(990, 418), (1150, 418), (1172, 440), (1172, 560), (1130, 580), (1000, 572), (970, 500)], 8), 34.0, top=6, bot=10, ends=10)
    for i in range(4):
        for j in range(3):
            pocket(m, [(1040 + 30 * i, 446 + 36 * j), (1060 + 30 * i, 446 + 36 * j), (1060 + 30 * i, 472 + 36 * j), (1040 + 30 * i, 472 + 36 * j)], 34.0, depth=2.6, ch=3)
    out = [belt(mat(bevel(m, 0.6, 1), M['an']), Z(500), Z(506), 3.0)]
    for sgn in (1, -1):
        out.append(kplate([(976, 430), (1024, 432), (1030, 560), (1000, 566)], sgn, 34.0, 2.2, M['rub'], ch=3))
    return join('Mag', out)

def build_scope():
    st = [(X(826), Z(132), Z(214), 26.0, 10, 8), (X(850), Z(128), Z(216), 30.0, 12, 9), (X(1030), Z(150), Z(212), 30.0, 12, 9),
          (X(1045), Z(156), Z(206), 26.0, 10, 8)]
    s = oloft('Scope', st, crown=0.72, sh=0.5)
    cut(s, cyl('lens', (0, Z(172)), 22.0, X(810), X(860), 'X', 24))
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(900, 150), (1020, 158), (1020, 176), (900, 172)], sgn, 30.0, 2.0, M['an'], ch=2))
        parts.append(kplate([(956, 180), (980, 172), (984, 178), (960, 186)], sgn, 31.2, 0.5, M['cyan'], ch=0, bev=0.2))
    mount = tprism('mount', cp([(880, 214), (1010, 214), (1010, 226), (880, 226)], 2), 18.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(mount, 0.3, 1), M['an']))
    return join('Scope', parts)

def build_bipod():
    out = [mat(bevel(cyl('hinge', P(505, 360), 11.0, -16, 16, 'Y', 18), 0.4, 1), M['an'])]
    for sgn, foot in ((1, (300, 520)), (-1, (244, 456))):
        a = Vector((X(505), sgn * 12, Z(360))); b = Vector((X(foot[0]), sgn * 40, Z(foot[1])))
        out.append(rod(a, b, 6.0, M['gm'], 8))
        out.append(rod(a + (b - a) * 0.15, a + (b - a) * 0.6, 8.0, M['an'], 8))
        f = box('foot', b.x + 6, b.x - 6, b.y - 12, b.y + 12, b.z - 6, b.z + 14)
        out.append(mat(bevel(f, 1.0, 1), M['rub']))
    return join('Bipod', out)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Upper'] = build_upper(); O['Receiver'] = build_receiver(); O['Pipes'] = build_pipes(); log('upper')
    O['Stock'] = build_stock(); O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Scope'] = build_scope(); O['Bipod'] = build_bipod()
    O['GlowLens'] = mat(cyl('GlowLens', (0, Z(172)), 21.0, X(840) - 0.5, X(840) + 0.5, 'X', 24), M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(172)), 1.4, X(846) - 1.0, X(846) + 1.0, 'X', 12), M['dot'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(900, 350), (912, 350), (916, 370), (906, 386), (900, 384), (904, 370)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('GORE WORKS', 80), lambda u, v, s=sgn: ((X(578) if s > 0 else X(688)) - s * u, s * 31.2, Z(286) + v)))
        d.append(place(text_mesh('FG-14 / LOT 9', 70), lambda u, v, s=sgn: ((X(905) if s > 0 else X(815)) - s * u, s * 33.6, Z(262) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'FineNGory', dict(Decals='Upper', Pipes='Receiver', GlowLens='Scope', OpticDot='Scope', Bipod='Upper'),
                  {'Trigger': P3(902, 350), 'Mag': P3(1060, 410)})

run(build_all, 'fng')
