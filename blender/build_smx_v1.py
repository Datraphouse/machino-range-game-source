# SUPER-MAX energy bullpup with drum cell (Uncommon Grade). Ref: Uncommon Grade/Super-MAX.jpg (single front-left 3/4 photo; sheared
# level with y' = y - 0.07 x, then columns squashed about the bore by 0.8 -> 1.0 to remove the near-muzzle perspective ->
# refs/uncommon/smx_grid.png). Muzzle face px 10, bore y 285. Scale: 1345 px -> 850 mm -> 0.63 mm/px.
# Identity: green/grey boxy upper shroud, long green lower handguard with two perforation rows, a bank of eight dark cell modules and a
# capped lower tube, exposed barrel section, grey receiver with a vent grille and side ports, green raised top deck with windows and
# white diagonal stripes, compact green-glow scope on a riser, green trigger loop, big grey bullpup lower with thumbhole and grip,
# side-mounted drum cell, open-frame grey stock with a green inner panel. Original markings ("JF-SMX-12", "FOUNDRY UTILITY // MOD 7").
# Run: blender -b --python build_smx.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'smx', 'assets_uc_smx', 'smx.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 285, 0.63
C0 = (-0.43, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.35, 1.75, 0.4), C0), 'side': (rel(0.0, 2.8, 0.0), C0), 'rear': (rel(-1.35, 1.6, 0.45), C0),
         'right': (rel(1.35, -2.1, 0.35), C0), 'detail': (rel(0.4, 0.55, 0.1), (-0.25, 0, -0.03))}
GROUPS = {'upper': ['Upper', 'Deck', 'Scope', 'Receiver', 'Decals'], 'lower': ['Hand', 'Lower', 'Stock'], 'attach': ['Drum', 'Trigger', 'Glow']}
HW = 25.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(58)

def materials():
    base_materials()
    M['gn'] = worn('smx_gn', '#2e4a36', '#284230', metal=0.3, rough=0.46, wear='#90aa98', wear_rough=0.3, edge=1.4, patch=0.4, scratch=0.7, dirt=0.5, seed=2801)
    M['gy'] = worn('smx_gy', '#5c646c', '#525a62', metal=0.35, rough=0.48, wear='#aab2b8', wear_rough=0.3, edge=1.4, patch=0.4, scratch=0.7, dirt=0.5, seed=2803)
    M['gm'] = worn('smx_gm', '#3c3f42', '#34373a', metal=1.0, rough=0.4, wear='#8e9296', wear_rough=0.22, edge=1.2, patch=0.3, scratch=0.5, dirt=0.5, seed=2805)
    M['pol'] = worn('smx_pol', '#2c2f32', '#25282b', metal=0.0, rough=0.62, wear='#5a5e62', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=2807)
    M['stip'] = worn('smx_stip', '#4a5258', metal=0.0, rough=0.8, wear='#868e94', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=2809)
    M['wh'] = simple('smx_white', '#e4e6e0', 0.5)
    M['led'] = simple('smx_led', '#50ff60', 0.4, emit='#30ff50')

def gear_badge(cx, cy, sgn, y, R, m):
    out = []
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.82) * cos(2 * pi * k / 24), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.82) * sin(2 * pi * k / 24)) for k in range(24)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.3))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.6 * cos(2 * pi * k / 24), Z(cy) + R * 0.6 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    return [mat(g, m)]

# ------------------------------------------------------------------ upper shroud + exposed barrel
def build_upper():
    u = prism('Upper', cp([(10, 255), (70, 248), (300, 242), (520, 238), (535, 255), (535, 340), (40, 340), (10, 320)], 4), 'Y', -HW, HW)
    cut(u, prism('c', cp([(8, 275), (30, 275), (30, 300), (8, 300)], 2), 'Y', -10, 10), cyl('c', (0, 0), 7, X(60), X(0), 'X', 20))
    for sgn in (1, -1):
        kgroove(u, [(300, 242), (300, 340)], sgn, HW, 1.0, 0.7)
        kgroove(u, [(140, 248), (140, 285)], sgn, HW, 0.9, 0.6)
        kgroove(u, [(40, 300), (290, 300)], sgn, HW, 0.8, 0.5)
    parts = [mat(bevel(u, 1.2, 2), M['gn'])]
    for sgn in (1, -1):
        parts.append(kplate([(300, 242), (520, 238), (532, 255), (532, 335), (300, 335)], sgn, HW, 1.2, M['gy'], ch=3))
        for x, y in ((80, 260), (80, 325), (285, 255)):
            parts.append(kpin((x, y), sgn, HW, 2.0, M['steel']))
    parts.append(mat(cyl('barrel', (0, Z(268)), 13, X(660), X(520), 'X', 28), M['gm']))
    for x in (610, 625, 640):
        parts.append(mat(lathe('rg', [(X(x + 4), 0), (X(x + 4), 14), (X(x - 4), 14), (X(x - 4), 0)], 28, (0, Z(268))), M['gm']))
    parts.append(mat(bevel(box('sight', X(110), X(90), -3, 3, Z(248), Z(236)), 0.4, 1), M['gm']))
    return join('Upper', parts)

def build_hand():
    h = prism('Hand', smooth(PP([(30, 332), (740, 330), (742, 430), (700, 470), (150, 472), (40, 440), (25, 395)]), 1), 'Y', -HW + 1, HW - 1)
    cut(h, prism('c', cp([(205, 372), (605, 372), (605, 450), (205, 450)], 3), 'Y', *yy(1, HW - 10, HW + 2)),
        prism('c', cp([(205, 372), (605, 372), (605, 450), (205, 450)], 3), 'Y', *yy(-1, HW - 10, HW + 2)))
    for sgn in (1, -1):
        for k in range(15):
            for yy_ in (346, 359):
                cut(h, cyl('c', P(215 + 26 * k + (13 if yy_ > 350 else 0), yy_), 3.2, *yy(sgn, HW - 5, HW + 2), 'Y', 12))
        kgroove(h, [(500, 458), (600, 458)], sgn, HW - 1, 3.0, 1.0)
    parts = [mat(bevel(h, 1.4, 2), M['gn'])]
    parts.append(mat(box('hcore', X(607), X(203), -HW + 10.5, HW - 10.5, Z(452), Z(370)), M['dark']))
    for k in range(8):
        x0 = 212 + 49 * k
        for sgn in (1, -1):
            cell = prism('cell', cp([(x0, 378), (x0 + 44, 378), (x0 + 44, 446), (x0, 446)], 3), 'Y', *yy(sgn, HW - 11, HW - 4))
            parts.append(mat(bevel(cell, 0.6, 2), M['pol']))
            parts.append(kplate([(x0 + 14, 398), (x0 + 30, 398), (x0 + 30, 403), (x0 + 14, 403)], sgn, HW - 4, 0.3, M['gy'], ch=0.5))
    tube = lathe('tube', [(X(205), 0), (X(205), 14.5), (X(118), 14.5), (X(108), 11), (X(108), 0)], 28, (0, Z(372)))
    parts.append(mat(bevel(tube, 0.6, 2), M['gm']))
    return join('Hand', parts)

# ------------------------------------------------------------------ receiver, deck, scope
def build_receiver():
    r = prism('Receiver', cp([(520, 255), (615, 238), (660, 236), (745, 240), (1150, 240), (1150, 340), (745, 345), (530, 345)], 5), 'Y', -HW, HW)
    for sgn in (1, -1):
        kgroove(r, [(745, 240), (745, 345)], sgn, HW, 1.0, 0.7)
        kgroove(r, [(800, 300), (1140, 300)], sgn, HW, 0.9, 0.6)
    parts = [mat(bevel(r, 1.3, 2), M['gy'])]
    for sgn in (1, -1):
        parts.append(kplate([(690, 285), (750, 285), (725, 330), (705, 330)], sgn, HW, 0.4, M['dark'], ch=2))
        gr = prism('grille', cp([(830, 268), (900, 268), (905, 308), (835, 308)], 4), 'Y', *yy(sgn, HW - 0.5, HW + 1.2))
        cut(gr, *[cyl('c', P(842 + 12 * i, 278 + 12 * j), 3.2, *yy(sgn, HW, HW + 3), 'Y', 10) for i in range(5) for j in range(3)])
        parts.append(mat(bevel(gr, 0.4, 1), M['gm']))
        parts.append(kplate([(940, 262), (1020, 262), (1020, 275), (940, 275)], sgn, HW, 0.4, M['dark'], ch=1))
        parts.append(kplate([(1070, 330), (1140, 330), (1140, 345), (1070, 345)], sgn, HW, 1.6, M['gm'], ch=1))
        parts.append(mat(bevel(cyl('knob', P(968, 300), 7, *yy(sgn, HW, HW + 5), 'Y', 16), 0.4, 1), M['gm']))
        for x, y in ((620, 250), (1135, 250), (760, 330)):
            parts.append(kpin((x, y), sgn, HW, 2.0, M['steel']))
    return join('Receiver', parts)

def build_deck():
    d = prism('Deck', cp([(655, 145), (1145, 148), (1150, 240), (745, 240), (720, 175), (655, 158)], 4), 'Y', -HW + 2, HW - 2)
    for pts in ([(742, 172), (800, 172), (800, 238), (752, 238)], [(1040, 172), (1102, 172), (1102, 228), (1040, 222)]):
        cut(d, prism('c', cp(pts, 4), 'Y', -HW - 4, HW + 4))
    parts = [mat(bevel(d, 1.2, 2), M['gn'])]
    for sgn in (1, -1):
        for x in (812, 842):
            parts.append(kplate([(x + 40, 160), (x + 60, 160), (x + 18, 238), (x, 238)], sgn, HW - 2, 0.4, M['wh'], ch=0.5))
        parts.append(kplate([(940, 200), (1020, 200), (1020, 235), (940, 235)], sgn, HW - 2, 0.6, M['gn'], ch=2))
        for x, y in ((970, 168), (995, 212), (1135, 160)):
            parts.append(kpin((x, y), sgn, HW - 2, 2.2, M['steel']))
    for k in range(24):
        parts.append(mat(box('rt', X(660 + 20 * k + 10), X(660 + 20 * k), -9, 9, Z(145), Z(139)), M['gm']))
    return join('Deck', parts)

def build_scope():
    parts = [mat(bevel(prism('Scope', cp([(800, 140), (950, 140), (950, 118), (800, 118)], 2), 'Y', -16, 16), 0.5, 2), M['gm'])]
    parts.append(mat(bevel(prism('riser', cp([(835, 118), (915, 118), (915, 96), (835, 96)], 2), 'Y', -12, 12), 0.5, 2), M['gm']))
    body = lathe('sb', [(X(990), 17), (X(990), 22), (X(975), 26), (X(800), 26), (X(785), 24), (X(785), 17)], 40, (0, OZ))
    parts.append(mat(bevel(body, 0.5, 2), M['gn']))
    obj = [(X(800), 18), (X(800), 27)]
    for k in range(9):
        x0 = 795 - 7 * k
        obj += [(X(x0), 28.5), (X(x0 - 3.5), 27)]
    obj += [(X(730), 27), (X(726), 24), (X(726), 18)]
    parts.append(mat(lathe('obj', obj, 48, (0, OZ)), M['gm']))
    parts.append(mat(lathe('ep', [(X(996), 15), (X(996), 20), (X(985), 22), (X(965), 22), (X(965), 15)], 36, (0, OZ)), M['gm']))
    for sgn in (1, -1):
        for cx in (850, 925):
            parts.append(mat(bevel(cyl('kn', P(cx, 58), 10, *yy(sgn, 24, 30), 'Y', 24), 0.5, 1), M['gm']))
    parts.append(mat(bevel(box('ktop', X(895), X(875), -7, 7, Z(32), Z(24)), 0.4, 1), M['gm']))
    inner = [(16 * cos(2 * pi * k / 24), OZ + 16 * sin(2 * pi * k / 24)) for k in range(24)]
    return join('Scope', parts), inner

# ------------------------------------------------------------------ bullpup lower, drum, stock
LOWER = [(745, 345), (1150, 340), (1200, 380), (1200, 470), (1120, 470), (1000, 480), (1000, 560), (980, 625), (940, 625), (880, 560), (850, 470), (835, 400)]
def build_lower():
    l = prism('Lower', cp(LOWER, 6), 'Y', -HW + 1, HW - 1)
    cut(l, prism('c', smooth(PP([(935, 340), (1010, 336), (1030, 372), (1010, 410), (950, 415), (928, 380)]), 1), 'Y', -HW - 4, HW + 4))
    for sgn in (1, -1):
        kgroove(l, [(880, 470), (1000, 470)], sgn, HW - 1, 1.0, 0.7)
        kgroove(l, [(1020, 440), (1180, 440)], sgn, HW - 1, 1.0, 0.7)
    parts = [mat(bevel(l, 1.6, 3), M['gy'])]
    tg = prism('tg', smooth(PP([(745, 345), (840, 345), (840, 470), (830, 500), (790, 505), (705, 470), (700, 440), (745, 430)]), 1), 'Y', -12, 12)
    cut(tg, prism('c', smooth(PP([(760, 360), (825, 360), (825, 455), (790, 470), (750, 440)]), 1), 'Y', -16, 16))
    parts.append(mat(bevel(tg, 1.2, 2), M['gn']))
    for sgn in (1, -1):
        parts.append(kplate([(905, 470), (990, 470), (985, 600), (950, 610), (915, 560)], sgn, HW - 1, 0.8, M['stip'], ch=5))
        parts.append(kplate([(955, 595), (975, 595), (975, 612), (955, 612)], sgn, HW - 1, 0.4, M['wh'], ch=0.5))
    return join('Lower', parts)

def build_drum():
    R = 75 * MMPX
    d = cyl('Drum', (X(1060), Z(585)), R, -HW + 3, HW + 9, 'Y', 56)
    parts = [mat(bevel(d, 1.5, 2), M['gn'])]
    for yv in (-HW + 4, HW + 8):
        parts.append(mat(cyl('rib', (X(1060), Z(585)), R + 0.8, yv - 1.5, yv + 1.5, 'Y', 56), M['gm']))
    parts.append(mat(cyl('hub', (X(1060), Z(585)), 14, HW + 8, HW + 11, 'Y', 32), M['gm']))
    return join('Drum', parts)

STOCK = [(1150, 240), (1200, 205), (1330, 205), (1355, 225), (1352, 390), (1300, 420), (1190, 470), (1150, 470)]
def build_stock():
    s = prism('Stock', cp(STOCK, 8), 'Y', -HW + 2, HW - 2)
    cut(s, prism('c', smooth(PP([(1212, 262), (1322, 258), (1330, 374), (1222, 440), (1198, 425), (1198, 300)]), 1), 'Y', -HW - 4, HW + 4))
    parts = [mat(bevel(s, 1.6, 3), M['gy'])]
    inner = prism('si', smooth(PP([(1212, 262), (1322, 258), (1330, 374), (1222, 440), (1198, 425), (1198, 300)]), 1), 'Y', -4, 4)
    cut(inner, prism('c', smooth(PP([(1226, 276), (1310, 272), (1316, 364), (1228, 420), (1212, 300)]), 1), 'Y', -8, 8))
    parts.append(mat(bevel(inner, 0.8, 2), M['gn']))
    parts.append(mat(bevel(box('pad', X(1360), X(1346), -HW + 1.5, HW - 1.5, Z(395), Z(220)), 1.0, 2), M['pol']))
    for sgn in (1, -1):
        parts.append(kplate([(1205, 210), (1325, 210), (1340, 228), (1205, 240)], sgn, HW - 2, 1.0, M['gy'], ch=2))
        parts.extend(gear_badge(1272, 240, sgn, HW - 1.0, 10, M['wh']))
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Upper'] = build_upper(); O['Hand'] = build_hand(); O['Receiver'] = build_receiver(); O['Deck'] = build_deck(); log('front')
    O['Scope'], inner = build_scope()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(731), X(730)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(900), X(899.8), 'X', 12), M['dot'])])
    O['Lower'] = build_lower(); O['Drum'] = build_drum(); O['Stock'] = build_stock(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(795, 372), (808, 372), (812, 390), (806, 404), (797, 402), (801, 388)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    g = [mat(lathe('Glow', [(X(729), 13), (X(729), 16.5), (X(727.5), 16.5), (X(727.5), 13)], 36, (0, OZ)), M['led'])]
    for sgn in (1, -1):
        for cx, cy in ((880, 32), (880, 86)):
            g.append(mat(cyl('Glow', P(cx, cy), 2.4, *yy(sgn, 25.5, 27), 'Y', 12), M['led']))
    O['Glow'] = join('Glow', g)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('FOUNDRY UTILITY // MOD 7', 95), lambda u, v, s=sgn: (X(450) - s * u, s * (HW - 0.85), Z(345) + v)))
        d.append(place(text_mesh('JF-SMX-12', 55), lambda u, v, s=sgn: (X(1020) - s * u, s * (HW - 0.85), Z(455) + v)))
        d.append(place(text_mesh('SUPER-MAX', 45), lambda u, v, s=sgn: (X(335) - s * u, s * (HW + 1.35), Z(275) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(900), 1), round(OZ, 1))
    return finish(O, 'SuperMax', dict(Decals='Receiver', OpticLens='Scope', OpticDot='Scope', Glow='Scope'), {'Trigger': P3(801, 372), 'Drum': P3(1060, 585)})

run(build_all, 'smx')
