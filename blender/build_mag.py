# MAGGY THE MAGSTA heavy carbine (Uncommon Grade). Ref: Uncommon Grade/Maggy The Magsta.jpg (single front-left 3/4 photo; sheared
# level with y' = y - 0.035 x, cropped, then each column squashed about the bore by 1.0 -> 0.8 from x 300 to the butt to remove the
# near-rear perspective -> refs/uncommon/mag_grid.png). Muzzle face px 12, bore y 235. Scale: 1333 px -> 800 mm -> 0.6 mm/px.
# Identity: octagonal brake with big angled ports and a ringed collar, fat gunmetal shroud with a long slot and two hole rows, grey
# upper receiver with a teal stripe and top rail, holographic box sight, green handguard with white diagonal stripes, grey mag well,
# angled box magazine with a copper spring window, dark stippled pistol grip inside a green skeleton frame (trigger loop, thumbhole,
# bottom bar), stepped rear block, green status LEDs and an amber cell light. Original markings ("JF-MGS-04", gear badges).
# Run: blender -b --python build_mag.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'mag', 'assets_uc_mag', 'mag.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 12, 235, 0.6
C0 = (-0.40, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.3, 1.7, 0.4), C0), 'side': (rel(0.0, 2.7, 0.0), C0), 'rear': (rel(-1.3, 1.6, 0.45), C0),
         'right': (rel(1.3, -2.1, 0.35), C0), 'detail': (rel(0.4, 0.55, 0.1), (-0.55, 0, 0.0))}
GROUPS = {'upper': ['Brake', 'Shroud', 'Upper', 'Optic', 'Decals'], 'lower': ['Hand', 'Lower', 'Frame', 'Grip'], 'attach': ['Mag', 'Trigger', 'Glow']}
HW = 26.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(72)

def materials():
    base_materials()
    M['gy'] = worn('mag_gy', '#5a6470', '#505965', metal=0.4, rough=0.45, wear='#a8b0ba', wear_rough=0.25, edge=1.4, patch=0.4, scratch=0.7, dirt=0.5, seed=2301)
    M['gn'] = worn('mag_gn', '#2c4a36', '#264230', metal=0.3, rough=0.48, wear='#8aa894', wear_rough=0.3, edge=1.3, patch=0.4, scratch=0.6, dirt=0.5, seed=2303)
    M['tl'] = worn('mag_tl', '#4e7468', '#466a5e', metal=0.3, rough=0.45, wear='#a0c0b4', edge=1.0, patch=0.3, scratch=0.4, dirt=0.4, seed=2305)
    M['gm'] = worn('mag_gm', '#55595d', '#4a4e52', metal=1.0, rough=0.38, wear='#90949a', wear_rough=0.2, edge=1.4, patch=0.4, scratch=0.6, dirt=0.6, seed=2307)
    M['pol'] = worn('mag_pol', '#2a2c2e', '#232527', metal=0.0, rough=0.7, wear='#55595c', wear_metal=0.0, wear_rough=0.6, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=2309)
    M['cu'] = worn('mag_cu', '#b07040', '#965c34', metal=1.0, rough=0.32, wear='#e8b088', edge=0.8, patch=0.3, scratch=0.3, dirt=0.4, seed=2311)
    M['stip'] = M['pol']
    M['wh'] = simple('mag_white', '#e0e4dc', 0.5)
    M['led'] = simple('mag_led', '#60ff90', 0.4, emit='#40ff70')
    M['amb'] = simple('mag_amber', '#ffc070', 0.4, emit='#ffb050')
    M['ogl'] = simple('mag_oglass', '#8ad0a0', 0.05)

def gear_badge(cx, cy, sgn, y, R, m):
    out = []
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.82) * cos(2 * pi * k / 24), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.82) * sin(2 * pi * k / 24)) for k in range(24)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.3))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.6 * cos(2 * pi * k / 24), Z(cy) + R * 0.6 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    out.append(g)
    for dx, h in ((-0.32, 0.55), (-0.1, 0.85), (0.12, 0.45), (0.32, 0.7)):
        x0 = X(cx) + dx * R; z0 = Z(cy) - 0.4 * R
        out.append(_flat_prism('bld', [(x0 - 0.08 * R, z0), (x0 + 0.08 * R, z0), (x0 + 0.08 * R, z0 + h * R), (x0 - 0.08 * R, z0 + h * R)], 'Y', *yy(sgn, y, y + 0.3)))
    return [mat(o, m) for o in out]

# ------------------------------------------------------------------ brake + shroud
def build_brake():
    R = 33.0
    octo = [(R * cos(pi / 8 + k * pi / 4), R * sin(pi / 8 + k * pi / 4)) for k in range(8)]
    b = prism('Brake', octo, 'X', X(190), X(12))
    cs = [cyl('c', (0, 0), 9.5, X(260), X(0), 'X', 24)]
    for pts in ([(28, 195), (75, 195), (95, 280), (48, 280)], [(108, 195), (155, 195), (175, 280), (128, 280)]):
        cs.append(prism('c', cp(pts, 3), 'Y', -40, 40))
    cut(b, *cs)
    parts = [mat(bevel(b, 1.0, 2), M['gm'])]
    parts.append(mat(cyl('core', (0, 0), 12, X(185), X(20), 'X', 20), M['dark']))
    prof = [(X(245), 0), (X(245), 30)]
    for k in range(4):
        x0 = 238 - 12 * k
        prof += [(X(x0), 30), (X(x0), 26), (X(x0 - 6), 26), (X(x0 - 6), 30)]
    prof += [(X(188), 30), (X(188), 0)]
    parts.append(mat(lathe('collar', prof, 36, (0, 0)), M['gm']))
    return join('Brake', parts)

def build_shroud():
    sh = lathe('Shroud', [(X(692), 36), (X(692), 41), (X(262), 41), (X(250), 38), (X(250), 36)], 48, (0, 0))
    cs = [_flat_prism('c', stadium(X(425), Z(236), 190 * MMPX, 26 * MMPX, 12), 'Y', -50, 50)]
    for k in range(6):
        cs.append(cyl('c', P(357 + 28 * k, 203), 5.2, -50, 50, 'Y', 16))
        cs.append(cyl('c', P(357 + 28 * k, 268), 5.2, -50, 50, 'Y', 16))
    for k in range(5):
        for y in (188, 222, 256):
            cs.append(cyl('c', P(565 + 22 * k, y), 4.4, -50, 50, 'Y', 14))
    cut(sh, *cs)
    parts = [mat(bevel(sh, 0.6, 2), M['gm'])]
    for x in (530, 545, 655, 670):
        parts.append(mat(lathe('rg', [(X(x + 5), 0), (X(x + 5), 42.2), (X(x - 5), 42.2), (X(x - 5), 0)], 48, (0, 0)), M['gm']))
    parts.append(mat(cyl('in', (0, 0), 34, X(690), X(252), 'X', 32), M['dark']))
    parts.append(mat(cyl('bar', (0, 0), 13, X(700), X(240), 'X', 24), M['steel']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ upper receiver, rail, charging block
UPPER = [(655, 168), (1100, 168), (1112, 160), (1330, 160), (1345, 175), (1345, 268), (930, 268), (900, 285), (750, 290), (660, 290)]
def build_upper():
    u = prism('Upper', cp(UPPER, 5), 'Y', -HW, HW)
    for sgn in (1, -1):
        kgroove(u, [(1100, 168), (1100, 268)], sgn, HW, 1.0, 0.7)
        kgroove(u, [(1150, 185), (1300, 185), (1300, 230), (1150, 245)], sgn, HW, 0.9, 0.6)
        kgroove(u, [(700, 200), (930, 200)], sgn, HW, 0.8, 0.5)
    parts = [mat(bevel(u, 1.4, 2), M['gy'])]
    for sgn in (1, -1):
        parts.append(kplate([(790, 282), (930, 228), (1185, 228), (1185, 246), (945, 248), (830, 292)], sgn, HW, 0.7, M['tl'], ch=2))
        parts.append(kplate([(1160, 190), (1290, 190), (1290, 225), (1160, 238)], sgn, HW, 0.6, M['gy'], ch=2))
        for x in (1268, 1290):
            parts.append(kplate([(x + 22, 185), (x + 32, 185), (x + 10, 262), (x, 262)], sgn, HW, 0.4, M['wh'], ch=0.5))
        parts.append(kplate([(700, 200), (742, 200), (742, 250), (700, 250)], sgn, HW, 4.0, M['pol'], ch=2))     # charging block
        parts.append(kplate([(745, 192), (782, 192), (782, 240), (745, 240)], sgn, HW, 2.0, M['gy'], ch=2))
        parts.append(kplate([(1080, 270), (1120, 270), (1120, 285), (1080, 285)], sgn, HW, 0.4, M['amb'], ch=0.6))   # warning label
        parts.extend(gear_badge(1318, 228, sgn, HW + 0.4, 9, M['wh']))
        for x, y in ((680, 180), (680, 275), (1335, 180), (1335, 255)):
            parts.append(kpin((x, y), sgn, HW, 1.8, M['steel']))
    rail = box('rail', X(1050), X(660), -11, 11, Z(165), Z(152))
    parts.append(mat(bevel(rail, 0.5, 1), M['gm']))
    for k in range(20):
        parts.append(mat(box('rt', X(668 + 19 * k + 9), X(668 + 19 * k), -12, 12, Z(152), Z(146)), M['gm']))
    return join('Upper', parts)

def build_optic():
    parts = [mat(bevel(prism('Optic', cp([(895, 165), (955, 165), (955, 145), (895, 145)], 2), 'Y', -14, 14), 0.5, 2), M['gm'])]
    body = prism('ob', cp([(812, 150), (1030, 150), (1030, 98), (1010, 85), (830, 85), (812, 100)], 6), 'Y', -22, 22)
    parts.append(mat(bevel(body, 1.0, 2), M['gn']))
    hood = prism('hood', cp([(845, 108), (995, 108), (995, 50), (980, 40), (858, 40), (845, 50)], 6), 'Y', -20, 20)
    inner = chamfer_poly([(-16, Z(100)), (16, Z(100)), (16, Z(48)), (-16, Z(48))], 3)
    cut(hood, prism('c', inner, 'X', X(1010), X(830)))
    parts.append(mat(bevel(hood, 0.8, 2), M['gn']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(990, 122), 7, *yy(sgn, 22, 26), 'Y', 20), 0.4, 1), M['gm']))
        parts.append(kplate([(905, 112), (965, 112), (965, 120), (905, 120)], sgn, 22, 0.3, M['wh'], ch=0.5))
        parts.append(mat(bevel(box('clamp', X(945), X(915), *yy(sgn, 14, 18), Z(162), Z(130)), 0.5, 1), M['gm']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ handguard, lower, frame, grip, mag
def build_hand():
    h = prism('Hand', cp([(318, 296), (745, 292), (750, 395), (700, 400), (350, 418), (322, 400)], 6), 'Y', -HW + 1, HW - 1)
    for sgn in (1, -1):
        kgroove(h, [(350, 320), (650, 320), (700, 340), (740, 340)], sgn, HW - 1, 1.0, 0.7)
    parts = [mat(bevel(h, 1.6, 3), M['gn'])]
    for sgn in (1, -1):
        for x in (385, 410):
            parts.append(kplate([(x, 300), (x + 18, 300), (x + 95, 390), (x + 77, 390)], sgn, HW - 1, 0.4, M['wh'], ch=0.5))
        parts.append(kplate([(455, 318), (640, 312), (640, 320), (455, 326)], sgn, HW - 1, 0.4, M['wh'], ch=0.5))
        parts.extend(gear_badge(728, 340, sgn, HW - 0.6, 12, M['wh']))
        parts.append(kpin((370, 362), sgn, HW - 1, 3.0, M['gm']))
    return join('Hand', parts)

LOWER = [(748, 288), (932, 268), (940, 330), (912, 340), (905, 400), (940, 420), (935, 440), (880, 455), (800, 432), (758, 402)]
def build_lower():
    l = prism('Lower', cp(LOWER, 5), 'Y', -HW + 2, HW - 2)
    for sgn in (1, -1):
        kgroove(l, [(770, 300), (830, 290), (845, 390), (790, 400)], sgn, HW - 2, 1.0, 0.7)
    parts = [mat(bevel(l, 1.4, 2), M['gy'])]
    for sgn in (1, -1):
        parts.append(kplate([(810, 300), (900, 290), (905, 330), (850, 370), (815, 360)], sgn, HW - 2, 0.6, M['tl'], ch=3))
    return join('Lower', parts)

FRAME = [(930, 268), (1345, 266), (1345, 392), (1310, 402), (1230, 422), (1100, 472), (1062, 503), (940, 512), (902, 505), (895, 450),
         (935, 440), (940, 420), (905, 400), (912, 340), (940, 330)]
def build_frame():
    f = prism('Frame', cp(FRAME, 6), 'Y', -HW + 3, HW - 3)
    cut(f, prism('c', smooth(PP([(915, 330), (1000, 318), (1180, 312), (1290, 328), (1292, 388), (1205, 410), (1085, 470), (1000, 476), (968, 462), (945, 405), (915, 398)]), 1), 'Y', -HW, HW))
    parts = [mat(bevel(f, 1.6, 3), M['gn'])]
    for sgn in (1, -1):
        kp = kplate([(1100, 455), (1225, 405), (1305, 390), (1305, 398), (1228, 414), (1104, 464)], sgn, HW - 3, 0.5, M['gy'], ch=1)
        parts.append(kp)
        parts.append(kplate([(915, 490), (1055, 488), (1055, 496), (915, 498)], sgn, HW - 3, 0.5, M['gy'], ch=1))
    return join('Frame', parts)

GRIP = [(972, 328), (1048, 326), (1078, 352), (1095, 448), (1082, 474), (1022, 476), (1000, 458), (968, 382)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -17, 17)
    parts = [mat(bevel(g, 2.6, 3), M['pol'])]
    for sgn in (1, -1):
        parts.append(kplate([(985, 345), (1050, 342), (1075, 440), (1030, 462), (1005, 445)], sgn, 17, 0.8, M['stip'], ch=4))
    return join('Grip', parts)

def build_mag():
    m = prism('Mag', cp([(705, 402), (812, 410), (900, 445), (890, 556), (848, 558), (752, 550), (690, 532), (676, 482), (705, 466)], 6), 'Y', -18, 18)
    cut(m, prism('c', cp([(760, 420), (800, 420), (800, 505), (760, 505)], 3), 'Y', *yy(1, 12, 22)),
        prism('c', cp([(760, 420), (800, 420), (800, 505), (760, 505)], 3), 'Y', *yy(-1, 12, 22)))
    parts = [mat(bevel(m, 1.2, 2), M['gy'])]
    parts.append(mat(box('mcore', X(802), X(758), -12.5, 12.5, Z(507), Z(418)), M['dark']))
    for k in range(9):
        parts.append(mat(cyl('sp', P(780, 425 + 9.5 * k), 2.0, -13, 13, 'Y', 10), M['cu']))
    parts.append(mat(bevel(prism('mbase', cp([(676, 482), (752, 492), (760, 550), (690, 532)], 4), 'Y', -19.5, 19.5), 1.0, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(812, 430), (885, 450), (880, 548), (812, 540)], sgn, 18, 0.5, M['pol'], ch=3))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Shroud'] = build_shroud(); O['Upper'] = build_upper(); log('front')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(921), X(920)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(960), X(959.8), 'X', 12), M['dot'])])
    O['Hand'] = build_hand(); O['Lower'] = build_lower(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(955, 340), (966, 340), (970, 358), (964, 372), (956, 370), (960, 356)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    g = []
    for sgn in (1, -1):
        for cx, cy in ((912, 342), (1303, 352), (1306, 380), (1160, 426)):
            g.append(mat(cyl('led', P(cx, cy), 2.4, *yy(sgn, HW - 3.4, HW - 1.6), 'Y', 12), M['led']))
        g.append(mat(box('amb', X(912), X(898), *yy(sgn, HW - 2.2, HW - 1.6), Z(480), Z(458)), M['amb']))
    O['Glow'] = join('Glow', g)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF-MGS-04', 70), lambda u, v, s=sgn: (X(1020) - s * u, s * (HW + 0.15), Z(195) + v)))
        d.append(place(text_mesh('CAL. 12.7', 40), lambda u, v, s=sgn: (X(1080) - s * u, s * (HW + 0.15), Z(222) + v)))
        d.append(place(text_mesh('CAUTION: CELL VENT', 50), lambda u, v, s=sgn: (X(650) - s * u, s * (HW - 0.85), Z(305) + v)))
        d.append(place(text_mesh('MAGGY', 40), lambda u, v, s=sgn: (X(872) - s * u, s * (18.65), Z(520) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(960), 1), round(OZ, 1))
    return finish(O, 'MaggyTheMagsta', dict(Decals='Upper', OpticLens='Optic', OpticDot='Optic', Glow='Frame'), {'Trigger': P3(960, 340), 'Mag': P3(800, 410)})

run(build_all, 'mag')
