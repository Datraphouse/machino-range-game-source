# OLD TIMEY SHOOTA suppressed bullpup rifle (Uncommon Grade). Ref: Uncommon Grade/Old Timey Shoota.jpg (single front-left 3/4 photo;
# sheared level with y' = y - 0.05 x, crop 20,200-1350,700 -> refs/uncommon/ots_grid.png). Muzzle face px 8, bore y 176.
# Scale: 1310 px muzzle -> butt = 1050 mm -> 0.8 mm/px.
# Identity: long round suppressor (smooth front, knurled middle, ringed rear collar), exposed barrel under a slotted gas tube with a
# front-sight / gas block and bayonet lug, olive one-piece handguard and receiver with sculpted side recesses and cutouts, dark steel
# top cover with rail, compact prism optic with a glowing chevron reticle, trigger guard ahead of the pistol grip, bullpup olive
# thumbhole stock with a rear slot window, forward-raked curved magazine behind the grip. Original markings ("JF-OTS-77", gear
# badge) replace the reference's logo and text.
# Run: blender -b --python build_ots.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'ots', 'assets_uc_ots', 'ots.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 176, 0.8
C0 = (-0.52, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.6, 2.1, 0.45), C0), 'side': (rel(0.0, 3.3, 0.0), C0), 'rear': (rel(-1.6, 1.9, 0.5), C0),
         'right': (rel(1.6, -2.5, 0.4), C0), 'detail': (rel(0.5, 0.65, 0.12), (-0.7, 0, 0.05))}
GROUPS = {'upper': ['Supp', 'Barrel', 'Cover', 'Optic', 'Decals'], 'lower': ['Body', 'Stock', 'Grip'], 'attach': ['Mag', 'Trigger', 'Glow']}
HW = 22.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(55)

def materials():
    base_materials()
    M['od'] = worn('ots_od', '#5e5f48', '#545540', metal=0.35, rough=0.48, wear='#b4b4a0', wear_rough=0.3, edge=1.5, patch=0.6, scratch=0.8, dirt=0.8, seed=2501)
    M['gm'] = worn('ots_gm', '#4a4c4c', '#404242', metal=1.0, rough=0.36, wear='#a0a2a2', wear_rough=0.2, edge=1.5, patch=0.6, scratch=0.8, dirt=0.8, seed=2503)
    M['pol'] = worn('ots_pol', '#2a2c2c', '#232525', metal=0.0, rough=0.62, wear='#565a5a', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=2505)
    M['wh'] = simple('ots_white', '#dcdcd4', 0.5)
    M['led'] = simple('ots_led', '#50ff80', 0.4, emit='#40ff70')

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

# ------------------------------------------------------------------ suppressor, barrel, gas system
def build_supp():
    prof = [(X(340), 0), (X(340), 22), (X(336), 29)]
    for k in range(4):
        x0 = 334 - 8 * k
        prof += [(X(x0), 30), (X(x0 - 5), 30), (X(x0 - 5), 28), (X(x0 - 8), 28)]
    prof += [(X(302), 29), (X(300), 27.5), (X(160), 27.5), (X(156), 29), (X(14), 29), (X(8), 26), (X(8), 5.5), (X(30), 5.5), (X(30), 0)]
    s = lathe('Supp', prof, 48, (0, 0))
    parts = [mat(bevel(s, 0.4, 1), M['gm'])]
    knurl = [(X(298), 0)]
    for k in range(24):
        x0 = 296 - 5.6 * k
        knurl += [(X(x0), 28.4), (X(x0 - 2.8), 27.6)]
    knurl += [(X(162), 27.6), (X(162), 0)]
    parts.append(mat(lathe('kn', knurl, 64, (0, 0)), M['pol']))
    return join('Supp', parts)

def build_barrel():
    parts = [mat(cyl('Barrel', (0, 0), 9.5, X(600), X(330), 'X', 28), M['gm'])]
    gt = cyl('gas', (0, Z(125)), 9.0, X(560), X(380), 'X', 24)
    cut(gt, *[_flat_prism('c', stadium(X(x), Z(125), 30 * MMPX, 6 * MMPX, 8), 'Y', -12, 12) for x in (440, 505)])
    parts.append(mat(bevel(gt, 0.4, 1), M['gm']))
    parts.append(mat(cyl('gcore', (0, Z(125)), 6.5, X(555), X(385), 'X', 16), M['dark']))
    blk = prism('blk', cp([(348, 130), (372, 112), (400, 112), (400, 200), (365, 200), (365, 160)], 3), 'Y', -12, 12)
    parts.append(mat(bevel(blk, 0.8, 2), M['gm']))
    parts.append(mat(bevel(prism('lug', cp([(345, 196), (370, 196), (370, 210), (350, 212)], 2), 'Y', -4, 4), 0.4, 1), M['gm']))
    for x in (548, 560):
        parts.append(mat(lathe('rg', [(X(x + 4), 0), (X(x + 4), 12), (X(x - 4), 12), (X(x - 4), 0)], 24, (0, Z(125))), M['gm']))
        parts.append(mat(lathe('rb', [(X(x + 4), 0), (X(x + 4), 12.5), (X(x - 4), 12.5), (X(x - 4), 0)], 24, (0, 0)), M['gm']))
    return join('Barrel', parts)

# ------------------------------------------------------------------ olive body (handguard + receiver), steel cover, rail
BODY = [(575, 106), (600, 100), (720, 100), (768, 118), (790, 150), (1065, 150), (1068, 235), (1000, 236), (930, 234), (780, 232), (640, 236), (590, 232),
        (562, 205), (556, 150)]
def build_body():
    b = prism('Body', smooth(PP(BODY), 1), 'Y', -HW, HW)
    cs = []
    for sgn in (1, -1):
        for pts in ([(625, 150), (650, 145), (720, 145), (700, 160), (630, 165)], [(940, 160), (1000, 160), (1000, 175), (940, 175)]):
            cs.append(prism('c', cp(pts, 2), 'Y', *yy(sgn, HW - 7, HW + 2)))
    cut(b, *cs)
    for sgn in (1, -1):
        kgroove(b, [(605, 125), (700, 118), (760, 140)], sgn, HW, 1.0, 0.7)
        kgroove(b, [(600, 210), (720, 212), (760, 190), (1000, 190)], sgn, HW, 1.2, 0.9)
        kgroove(b, [(705, 180), (760, 172), (800, 178)], sgn, HW, 1.0, 0.7)
    parts = [mat(bevel(b, 1.6, 3), M['od'])]
    parts.append(mat(box('bcore', X(722), X(622), -HW + 7.5, HW - 7.5, Z(167), Z(143)), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(610, 175), (700, 168), (740, 182), (750, 220), (640, 225), (605, 205)], sgn, HW, 1.2, M['od'], ch=6))
        parts.append(kplate([(780, 178), (980, 175), (995, 222), (800, 225)], sgn, HW, 0.8, M['od'], ch=4))
        for x, y in ((610, 195), (1050, 140), (1050, 220)):
            parts.append(kpin((x, y), sgn, HW, 2.2, M['steel']))
        parts.append(kplate([(1030, 152), (1062, 152), (1062, 164), (1030, 164)], sgn, HW, 1.6, M['gm'], ch=1))     # selector
    gd = prism('gd', cp([(925, 234), (1000, 234), (1000, 265), (940, 268), (925, 255)], 3), 'Y', -4, 4)
    cut(gd, prism('c', cp([(938, 238), (990, 238), (990, 258), (945, 260)], 2), 'Y', -6, 6))
    parts.append(mat(bevel(gd, 0.5, 2), M['gm']))
    return join('Body', parts)

def build_cover():
    c = prism('Cover', cp([(722, 100), (1060, 100), (1072, 118), (1072, 156), (790, 156), (765, 128), (722, 112)], 3), 'Y', -HW + 2.5, HW - 2.5)
    for sgn in (1, -1):
        kgroove(c, [(770, 115), (1050, 115)], sgn, HW - 2.5, 0.9, 0.6)
    parts = [mat(bevel(c, 0.8, 2), M['gm'])]
    for sgn in (1, -1):
        parts.append(kplate([(815, 128), (910, 128), (910, 146), (815, 146)], sgn, HW - 2.5, 0.4, M['dark'], ch=1.5))     # ejection port
        parts.append(kplate([(860, 132), (895, 132), (895, 142), (860, 142)], sgn, HW - 2.5, 4.0, M['gm'], ch=1.5))     # charging handle
        parts.append(kplate([(800, 135), (830, 135), (830, 158), (800, 158)], sgn, HW - 4, 3.0, M['gm'], ch=1.2))
    for k in range(18):
        parts.append(mat(box('rt', X(735 + 18 * k + 9), X(735 + 18 * k), -9, 9, Z(100), Z(95)), M['gm']))
    return join('Cover', parts)

def build_optic():
    parts = [mat(bevel(prism('Optic', cp([(845, 85), (945, 85), (945, 98), (845, 98)], 2), 'Y', -14, 14), 0.5, 2), M['gm'])]
    body = lathe('ob', [(X(990), 18), (X(990), 24), (X(975), 26), (X(870), 26), (X(855), 24), (X(855), 18)], 36, (0, OZ))
    parts.append(mat(bevel(body, 0.5, 2), M['od']))
    hood = prism('hood', cp([(800, 20), (860, 18), (860, 88), (808, 82)], 5), 'Y', -24, 24)
    inner = [(17 * cos(2 * pi * k / 24), OZ + 17 * sin(2 * pi * k / 24)) for k in range(24)]
    cut(hood, prism('c', inner, 'X', X(870), X(790)))
    parts.append(mat(bevel(hood, 0.8, 2), M['od']))
    parts.append(mat(lathe('ep', [(X(1022), 15), (X(1022), 20), (X(995), 22), (X(985), 22), (X(985), 15)], 32, (0, OZ)), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(960, 52), 9, *yy(sgn, 24, 30), 'Y', 24), 0.5, 1), M['gm']))
        for k in range(3):
            parts.append(kplate([(870 + 10 * k, 30), (875 + 10 * k, 30), (875 + 10 * k, 48), (870 + 10 * k, 48)], sgn, 26, 0.6, M['gm'], ch=0.5))
        parts.append(mat(bevel(cyl('las', P(900, 82), 6, *yy(sgn, 14, 26), 'Y', 16), 0.4, 1), M['gm']))
    parts.append(mat(bevel(box('tt', X(935), X(915), -6, 6, Z(30), Z(18)), 0.5, 1), M['gm']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ bullpup stock, grip, mag
STOCK = [(1060, 140), (1140, 128), (1290, 140), (1316, 152), (1318, 330), (1300, 338), (1250, 336), (1180, 312), (1100, 300), (1060, 300)]
def build_stock():
    s = prism('Stock', smooth(PP(STOCK), 1), 'Y', -HW - 1, HW + 1)
    cut(s, prism('c', smooth(PP([(1070, 185), (1105, 168), (1150, 175), (1145, 210), (1105, 250), (1070, 252)]), 1), 'Y', -30, 30),
        prism('c', smooth(PP([(1228, 162), (1254, 162), (1254, 248), (1228, 248)]), 1), 'Y', -30, 30))
    for sgn in (1, -1):
        kgroove(s, [(1100, 280), (1180, 262), (1300, 280)], sgn, HW + 1, 1.2, 0.8)
    parts = [mat(bevel(s, 2.0, 3), M['od'])]
    parts.append(mat(bevel(box('pad', X(1322), X(1306), -HW - 1.5, HW + 1.5, Z(336), Z(150)), 1.2, 2), M['pol']))
    for sgn in (1, -1):
        parts.extend(gear_badge(1188, 215, sgn, HW + 1.2, 17, M['wh']))
        parts.append(kpin((1300, 205), sgn, HW + 1, 2.4, M['steel']))
    return join('Stock', parts)

GRIP = [(1010, 236), (1062, 236), (1070, 290), (1062, 345), (1050, 356), (1018, 356), (1012, 330), (1020, 290)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -15, 15)
    for sgn in (1, -1):
        for k in range(5):
            kgroove(g, [(1015, 270 + 15 * k), (1065, 270 + 15 * k)], sgn, 15, 0.8, 0.5)
    return mat(bevel(g, 2.6, 3), M['pol'])

def build_mag():
    m = prism('Mag', smooth(PP([(1098, 296), (1178, 306), (1172, 340), (1150, 420), (1132, 470), (1050, 455), (1046, 410), (1068, 350)]), 1), 'Y', -15, 15)
    for sgn in (1, -1):
        kgroove(m, [(1110, 320), (1090, 390), (1070, 440)], sgn, 15, 1.2, 0.8)
        kgroove(m, [(1150, 330), (1130, 400), (1115, 455)], sgn, 15, 1.2, 0.8)
    parts = [mat(bevel(m, 1.4, 3), M['pol'])]
    parts.append(mat(bevel(prism('mb', smooth(PP([(1046, 440), (1135, 456), (1130, 474), (1046, 460)]), 1), 'Y', -16, 16), 0.8, 2), M['gm']))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['Barrel'] = build_barrel(); O['Body'] = build_body(); O['Cover'] = build_cover(); log('front')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(866), X(865)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(930), X(929.8), 'X', 12), M['dot'])])
    O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(960, 238), (972, 238), (976, 252), (970, 262), (962, 260), (966, 250)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    chev = []
    for sgn in (-1, 1):
        chev.append(rod((X(868), sgn * 1.0, OZ - 3), (X(868), sgn * 7, OZ - 9), 0.9, M['led'], 8))
    O['Glow'] = join('Glow', chev)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF-OTS-77', 50), lambda u, v, s=sgn: (X(1238) - s * u, s * (HW + 1.15), Z(268) + v)))
        d.append(place(text_mesh('SN 0517-FOUNDRY', 40), lambda u, v, s=sgn: (X(1238) - s * u, s * (HW + 1.15), Z(282) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(930), 1), round(OZ, 1))
    return finish(O, 'OldTimeyShoota', dict(Decals='Stock', OpticLens='Optic', OpticDot='Optic', Glow='Optic'), {'Trigger': P3(966, 238), 'Mag': P3(1138, 300)})

def rod(p0, p1, r, m, seg=14):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

run(build_all, 'ots')
