# DANDY MAN suppressed marksman rifle (Uncommon Grade). Ref: Uncommon Grade/Dandy Man.jpg (single front-left 3/4 view, traced as a
# side view). Traced on refs/uncommon/dnd_grid.png (crop 30,210-1360,570, x1); photo tilt (rear higher) removed by Q():
# y' = y + 0.045 (x - 12). Muzzle px 12, bore y 172. Scale: 1300 px -> 1100 mm (DMR band) -> 0.85 mm/px.
# Identity: long grey suppressor with hex-mesh windows, X-ribs and cyan/violet glow strips; olive tapered coupler; two-tone chassis
# (olive upper with long dark slots + exposed tubing, grey lower), angular cut-out front skirt, long top rail, low-power scope with
# bronze rings, straight grey mag with a bronze gear stamp, bronze trigger guard + accents, raked grip, skeleton olive stock.
# Run: blender -b --python build_dnd.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'dnd', 'assets_uc_dnd', 'dnd.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 12, 172, 0.85
C0 = (-0.56, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.7, 2.2, 0.5), C0), 'side': (rel(0.0, 3.4, 0.0), C0), 'rear': (rel(-1.7, 2.0, 0.6), C0),
         'right': (rel(1.7, -2.6, 0.48), C0), 'detail': (rel(0.5, 0.65, 0.14), (-0.85, 0, 0.1))}
GROUPS = {'upper': ['Supp', 'Upper', 'Scope', 'Decals'], 'lower': ['Chassis', 'Grip', 'Stock'], 'attach': ['Mag', 'Trigger', 'Bolt']}
HW = 24.0
K = 0.045
def Q(pts): return [(x, y + K * (x - 12)) for x, y in pts]
def X(px): return P(px, 0)[0]
def Zq(px, py): return P(0, py + K * (px - 12))[1]
def cq(pts, ch): return chamfer_poly(PP(Q(pts)), ch)
SZ = Zq(1040, 33)                                                     # scope axis

def materials():
    base_materials()
    M['od'] = worn('dnd_od', '#5c6046', '#4e523c', metal=0.3, rough=0.5, wear='#c6c6b6', edge=2.0, patch=0.8, scratch=1.0, dirt=0.8, seed=1701)
    M['gy'] = worn('dnd_gy', '#6a7078', '#5a6068', metal=0.5, rough=0.45, wear='#c0c4ca', wear_rough=0.25, edge=2.0, patch=0.7, scratch=1.0, dirt=0.8, seed=1703)
    M['bz'] = worn('dnd_bz', '#a06a30', '#8a5a28', metal=1.0, rough=0.35, wear='#e0b070', wear_rough=0.2, edge=1.2, patch=0.4, scratch=0.6, dirt=0.5, seed=1705)
    M['glw'] = simple('GlowDnd', '#40f0e0', rough=0.2, emit='#40f0e0')

def build_supp():
    s = lathe('Supp', [(X(400), 0), (X(400), 33), (X(390), 36), (X(30), 36), (X(14), 32), (X(12), 30), (X(12), 0)], 48, (0, 0.0))
    zc = 0.0
    cs = [cyl('c', (0, zc), 9, X(60), X(0), 'X', 24)]
    for x0, x1 in ((70, 225), (245, 388)):
        for sgn in (1, -1):
            for zo in (14, -14):
                cs.append(box('c', X(x1), X(x0), *yy(sgn, 8, 40), zc + zo - 9, zc + zo + 9))
    cut(s, *cs)
    parts = [mat(bevel(s, 0.8, 2), M['gy'])]
    parts.append(mat(cyl('core', (0, zc), 30, X(392), X(40), 'X', 32), M['dark']))
    for x in (148, 316):                                              # X-ribs over the windows
        for sgn in (1, -1):
            parts.append(mat(bevel(prism('xr', PP(Q([(x - 30, 140), (x - 18, 140), (x + 30, 204), (x + 18, 204)])), 'Y', *yy(sgn, 31, 37)), 0.4, 1), M['gy']))
            parts.append(mat(bevel(prism('xr', PP(Q([(x + 18, 140), (x + 30, 140), (x - 18, 204), (x - 30, 204)])), 'Y', *yy(sgn, 31, 37)), 0.4, 1), M['gy']))
    for x in (60, 236, 396):
        parts.append(mat(lathe('band', [(X(x + 8), 0), (X(x + 8), 36.6), (X(x), 36.6), (X(x), 0)], 48, (0, zc)), M['gy']))
    return join('Supp', parts)

def build_glow():
    zc = 0.0; g = []
    for sgn in (1, -1):
        for x0, x1 in ((280, 330), (330, 380), (200, 220)):
            g.append(mat(box('gl', X(x1), X(x0), *yy(sgn, 30, 31.4), zc - 3, zc + 3), M['glw']))
    return join('GlowDnd', g)

def build_upper():
    c = prism('Upper', cq([(400, 150), (430, 116), (520, 100), (1170, 72), (1172, 150), (1000, 160), (720, 172), (520, 196), (440, 198), (400, 196)], 6), 'Y', -HW, HW)
    cs = []
    for sgn in (1, -1):
        for x0, x1 in ((690, 760), (770, 860), (870, 960)):
            cs.append(prism('c', cq([(x0, 110), (x1, 106), (x1, 122), (x0, 126)], 5), 'Y', *yy(sgn, HW - 6, HW + 4)))
        cs.append(prism('c', cq([(720, 136), (880, 130), (870, 156), (740, 160)], 8), 'Y', *yy(sgn, HW - 6, HW + 4)))
        cs.append(prism('c', cq([(450, 150), (500, 150), (500, 168), (450, 168)], 3), 'Y', *yy(sgn, HW - 6, HW + 4)))
    cut(c, *cs)
    parts = [mat(bevel(c, 1.2, 2), M['od'])]
    for sgn in (1, -1):
        for zz in (140, 148):
            parts.append(mat(lathe('pipe', [(X(870), 0), (X(870), 2.2), (X(730), 2.2), (X(730), 0)], 10, (sgn * (HW - 4), Zq(800, zz))), M['bz']))
        parts.append(kplate(Q([(1060, 120), (1150, 116), (1150, 132), (1060, 136)]), sgn, HW, 1.0, M['bz'], ch=2))
    for k in range(30):
        parts.append(mat(bevel(box('rt', X(530 + 21 * k + 12), X(530 + 21 * k), -12, 12, Zq(530 + 21 * k, 100), Zq(530 + 21 * k, 92)), 0.3, 1), M['gy']))
    parts.append(mat(lathe('brl', [(X(530), 0), (X(530), 9), (X(390), 9), (X(390), 0)], 20, (0, 0.0)), M['dark']))
    return join('Upper', parts)

def build_chassis():
    c = prism('Chassis', cq([(520, 196), (720, 172), (1000, 160), (1172, 150), (1172, 210), (1040, 220), (930, 228), (760, 240), (560, 250), (520, 232)], 6), 'Y', -HW + 1, HW - 1)
    parts = [mat(bevel(c, 1.2, 2), M['gy'])]
    sk = prism('skirt', cq([(540, 120), (640, 112), (760, 196), (720, 236), (560, 252), (520, 236), (530, 180)], 6), 'Y', -HW - 3, HW + 3)
    cut(sk, prism('c', cq([(600, 170), (640, 170), (650, 210), (610, 214)], 4), 'Y', -40, 40), prism('c', cq([(660, 180), (700, 190), (700, 220), (670, 222)], 4), 'Y', -40, 40))
    parts.append(mat(bevel(sk, 1.0, 2), M['gy']))
    for sgn in (1, -1):
        parts.append(kpin(Q([(1100, 170)])[0], sgn, HW - 1, 3.4, M['bz']))
        parts.append(kplate(Q([(880, 180), (1000, 176), (1000, 204), (880, 208)]), sgn, HW - 1, 0.8, M['gy'], ch=3, rim=1.2, depth=0.5))
    g = prism('guard', cq([(1050, 205), (1062, 205), (1066, 224), (1096, 224), (1104, 210), (1112, 210), (1100, 234), (1056, 234)], 2), 'Y', -5, 5)
    parts.append(mat(bevel(g, 0.6, 2), M['bz']))
    return join('Chassis', parts)

def build_mag():
    m = prism('Mag', cq([(934, 222), (1036, 216), (1036, 344), (940, 352)], 4), 'Y', -16, 16)
    for sgn in (1, -1):
        kgroove(m, Q([(944, 334), (1030, 328)]), sgn, 16, 1.4, 0.8)
    return join('Mag', [mat(bevel(m, 1.2, 2), M['gy'])])

def build_grip():
    g = prism('Grip', smooth(PP(Q([(1104, 206), (1160, 200), (1172, 260), (1190, 296), (1176, 306), (1130, 300), (1118, 250)])), 1), 'Y', -15, 15)
    return join('Grip', [mat(bevel(g, 2.0, 3), M['rubber'])])

def build_stock():
    s = prism('Stock', cq([(1168, 80), (1300, 70), (1312, 82), (1312, 210), (1292, 216), (1180, 160), (1168, 150)], 6), 'Y', -18, 18)
    cut(s, prism('c', cq([(1210, 100), (1280, 94), (1280, 180), (1250, 186), (1210, 140)], 6), 'Y', -30, 30))
    parts = [mat(bevel(s, 1.4, 2), M['od'])]
    parts.append(mat(bevel(prism('pad', cq([(1306, 72), (1318, 74), (1318, 214), (1306, 216)], 3), 'Y', -20, 20), 0.6, 2), M['rubber']))
    parts.append(mat(bevel(prism('cheek', cq([(1170, 76), (1290, 68), (1290, 88), (1170, 96)], 4), 'Y', -14, 14), 0.8, 2), M['gy']))
    return join('Stock', parts)

def build_scope():
    zc = SZ
    parts = [mat(lathe('Scope', [(X(1135), 0), (X(1135), 18), (X(1100), 18), (X(1090), 14), (X(1000), 14), (X(985), 22), (X(945), 22), (X(940), 19), (X(940), 0)], 36, (0, zc)), M['od'])]
    cut(parts[0], cyl('c', (0, zc), 16, X(950), X(930), 'X', 28), cyl('c', (0, zc), 12, X(1145), X(930), 'X', 28))   # hollow: see through the scope
    for x in (1000, 1090):
        parts.append(mat(lathe('rb', [(X(x + 8), 0), (X(x + 8), 15.6), (X(x), 15.6), (X(x), 0)], 32, (0, zc)), M['bz']))
        parts.append(mat(bevel(box('ring', X(x + 20), X(x - 8), -9, 9, Zq(x, 82), zc), 0.6, 2), M['dark']))
    parts.append(mat(bevel(box('turret', X(1056), X(1036), -8, 8, zc + 13, zc + 24), 0.6, 2), M['dark']))
    return join('Scope', parts)

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['GlowDnd'] = build_glow(); O['Upper'] = build_upper(); O['Chassis'] = build_chassis(); log('front')
    O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Scope'] = build_scope(); log('rear')
    O['OpticLens'] = mat(cyl('OpticLens', (0, SZ), 12.5, X(1131), X(1130), 'X', 28), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, SZ), 0.5, X(1120), X(1119.8), 'X', 12), M['dot'])])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP(Q([(1072, 205), (1082, 205), (1088, 218), (1082, 228), (1076, 226), (1078, 216)])), 1), 'Y', -2.4, 2.4), 0.4, 2), M['bz'])
    O['Bolt'] = mat(bevel(box('Bolt', X(1150), X(1120), -HW - 8, -HW + 2, Zq(1135, 132), Zq(1135, 118)), 0.8, 2), M['bz'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('DANDY MAN  DMR-7 // CAL .308', 110), lambda u, v, s=sgn: (X(900) - s * u, s * (HW - 1 + 0.15), Zq(900, 192) + v)))
        g = _flat_prism('gear', [(X(985) + r * cos(2 * pi * i / 24), Zq(985, 262) + r * sin(2 * pi * i / 24)) for i in range(24) for r in [(13 if i % 2 else 10.5)]], 'Y', *yy(sgn, 16.05, 16.3))
        cut(g, cyl('c', P(985, 262 + K * 973), 5, -60, 60, 'Y', 16))
        d.append(g)
        d.append(place(text_mesh('FOUNDRY', 40), lambda u, v, s=sgn: (X(985) - s * u, s * 16.15, Zq(985, 300) + v)))
    for o in d: mat(o, M['decal'] if o.name != 'gear' else M['bz'])
    O['Decals'] = join('Decals', d)
    log('scope', round(X(1120), 1), round(SZ, 1))
    return finish(O, 'DandyMan', dict(Decals='Upper', OpticLens='Scope', OpticDot='Scope', GlowDnd='Supp'),
                  {'Trigger': P3(1076, 205 + 0.045 * 1064), 'Mag': P3(985, 222 + 0.045 * 973), 'Bolt': P3(1135, 125 + 0.045 * 1123)})

run(build_all, 'dnd')
