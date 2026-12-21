# NASTY BUNCH suppressed marksman rifle (Uncommon Grade). Ref: Uncommon Grade/Nasty Bunch.jpg (single front-left 3/4 photo; sheared
# level with y' = y - 0.065 x, cropped, then each column squashed about the bore by 0.85 -> 1.0 over the first 900 px to remove the
# near-muzzle perspective -> refs/uncommon/nby_grid.png). Muzzle face px 12, bore y 210. Scale: 1300 px -> 1105 mm -> 0.85 mm/px.
# Identity: big octagonal suppressor (grey front, olive rear panels with chevrons, slanted top vents, knurled collar), exposed barrel
# and gas tube with a clamp block, olive handguard with top rail, long slots and a side rail, sling plate, olive receiver with a dark
# lower block, bundle of cables from a slotted scope mount down into the receiver, box magazine, slim grip, fixed stock on a buffer
# tube; heavy multi-sensor scope (rust-orange front and rear housings, grey centre, four lenses, green indicator, dark eyepiece).
# Original markings replace the reference's third-party text and emblems ("JF-NBY-11", "FOUNDRY ISSUE", gear badges).
# Run: blender -b --python build_nby.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'nby', 'assets_uc_nby', 'nby.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 12, 210, 0.85
C0 = (-0.56, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.7, 2.2, 0.5), C0), 'side': (rel(0.0, 3.5, 0.0), C0), 'rear': (rel(-1.7, 2.0, 0.55), C0),
         'right': (rel(1.7, -2.7, 0.45), C0), 'detail': (rel(0.5, 0.7, 0.15), (-0.8, 0, 0.08))}
GROUPS = {'upper': ['Supp', 'Barrel', 'Hand', 'Scope', 'Decals'], 'lower': ['Receiver', 'Stock', 'Grip', 'Cables'], 'attach': ['Mag', 'Trigger', 'Glow']}
HW = 24.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
def V3(px, py, y=0.0): return Vector((X(px), y, Z(py)))
OZ = Z(95)

def materials():
    base_materials()
    M['od'] = worn('nby_od', '#5a5e45', '#50543e', metal=0.35, rough=0.5, wear='#b4b6a0', wear_rough=0.3, edge=1.6, patch=0.6, scratch=0.9, dirt=0.9, seed=2401)
    M['gy'] = worn('nby_gy', '#646a70', '#585e64', metal=0.6, rough=0.42, wear='#b4b8bc', wear_rough=0.22, edge=1.5, patch=0.5, scratch=0.9, dirt=0.7, seed=2403)
    M['rs'] = worn('nby_rs', '#a05a36', '#8a4c2e', metal=0.3, rough=0.5, wear='#d4b8a4', wear_rough=0.3, edge=1.7, patch=0.7, scratch=1.0, dirt=0.8, seed=2405)
    M['gm'] = worn('nby_gm', '#45484a', '#3c3f41', metal=1.0, rough=0.38, wear='#9a9ea2', wear_rough=0.2, edge=1.4, patch=0.4, scratch=0.7, dirt=0.7, seed=2407)
    M['pol'] = worn('nby_pol', '#2c2e2e', '#252727', metal=0.0, rough=0.65, wear='#5a5e5e', wear_metal=0.0, wear_rough=0.5, edge=1.0, patch=0.3, scratch=0.4, dirt=0.6, seed=2409)
    M['cu'] = worn('nby_cu', '#a06a44', '#8a5a3a', metal=1.0, rough=0.35, wear='#e0b090', edge=0.8, patch=0.3, scratch=0.3, dirt=0.5, seed=2411)
    M['cab'] = worn('nby_cab', '#4c5040', '#43473a', metal=0.1, rough=0.6, wear='#8a8e7a', wear_metal=0.0, edge=0.6, patch=0.3, scratch=0.2, dirt=0.6, seed=2413)
    M['wh'] = simple('nby_white', '#dcdcd4', 0.5)
    M['lg'] = simple('nby_lgreen', '#3a8a50', 0.05)
    M['la'] = simple('nby_lamber', '#c08020', 0.05)
    M['led'] = simple('nby_led', '#a0ff40', 0.4, emit='#90ff30')

def rod(p0, p1, r, m, seg=14):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

def tube_path(name, pts, r, m, sides=8):
    P_ = [Vector(p) for p in pts]; ext = [P_[0]] + P_ + [P_[-1]]; dense = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(8):
            t = k / 8
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    dense.append(P_[-1])
    bm = bmesh.new(); prev = None
    for i, p in enumerate(dense):
        T = (dense[min(i + 1, len(dense) - 1)] - dense[max(i - 1, 0)]).normalized()
        N1 = Vector((0, 1, 0)); N1 = (N1 - T * N1.dot(T)); N1 = N1.normalized() if N1.length > 1e-4 else Vector((0, 0, 1)); N2 = T.cross(N1)
        ring = [bm.verts.new(p + r * (cos(2 * pi * j / sides) * N1 + sin(2 * pi * j / sides) * N2)) for j in range(sides)]
        if prev:
            for j in range(sides): bm.faces.new((prev[j], prev[(j + 1) % sides], ring[(j + 1) % sides], ring[j]))
        prev = ring
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    for f in o.data.polygons: f.use_smooth = True
    return mat(o, m)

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

# ------------------------------------------------------------------ suppressor
def build_supp():
    R = 46.0
    octo = [(R * cos(pi / 8 + k * pi / 4) * 0.82, R * sin(pi / 8 + k * pi / 4)) for k in range(8)]
    s = prism('Supp', chamfer_poly(octo, 2), 'X', X(430), X(40))
    cs = [cyl('c', (0, 0), 9, X(470), X(0), 'X', 24)]
    for k in range(5):
        x = 70 + 22 * k
        cs.append(prism('c', cp([(x, 148), (x + 9, 148), (x + 22, 175), (x + 13, 175)], 1.5), 'Y', -12, 12))
    cut(s, *cs)
    parts = [mat(bevel(s, 1.2, 2), M['gy'])]
    parts.append(mat(cyl('sc', (0, 0), 30, X(165), X(70), 'X', 20), M['dark']))
    cap = prism('cap', chamfer_poly([(R * cos(pi / 8 + k * pi / 4) * 0.78, R * sin(pi / 8 + k * pi / 4) * 0.96) for k in range(8)], 5), 'X', X(48), X(12))
    cut(cap, cyl('c', (0, 0), 9, X(60), X(0), 'X', 24))
    for sgn in (1, -1):
        kgroove(cap, [(30, 230), (30, 255)], sgn, R * 0.78 * cos(pi / 8), 1.0, 0.6)
    parts.append(mat(bevel(cap, 1.5, 3), M['gm']))
    yS = R * 0.82 * cos(pi / 8)
    for sgn in (1, -1):
        parts.append(kplate([(200, 160), (345, 158), (430, 162), (430, 250), (345, 255), (200, 255), (215, 205)], sgn, yS, 1.4, M['od'], ch=3))
        parts.append(kplate([(345, 175), (415, 175), (415, 235), (345, 235), (385, 205)], sgn, yS + 1.4, 0.8, M['od'], ch=2))
        parts.append(kplate([(60, 240), (200, 240), (215, 255), (60, 255)], sgn, yS, 0.8, M['od'], ch=1))
        parts.append(kplate([(200, 178), (300, 178), (300, 196), (215, 196)], sgn, yS + 1.4, 0.4, M['dark'], ch=1))
    knurl = [(X(462), 0), (X(462), 30)]
    for k in range(10):
        x0 = 458 - 3 * k
        knurl += [(X(x0), 33), (X(x0 - 1.5), 31)]
    knurl += [(X(430), 31), (X(430), 0)]
    parts.append(mat(lathe('knurl', knurl, 40, (0, 0)), M['gm']))
    return join('Supp', parts)

def build_barrel():
    parts = [mat(cyl('Barrel', (0, Z(200)), 12.5, X(600), X(455), 'X', 28), M['gm'])]
    parts.append(mat(cyl('gas', (0, Z(236)), 7.5, X(600), X(465), 'X', 20), M['gm']))
    blk = prism('blk', cp([(468, 172), (500, 172), (500, 248), (468, 248)], 3), 'Y', -14, 14)
    parts.append(mat(bevel(blk, 0.8, 2), M['od']))
    parts.append(mat(lathe('nut', [(X(478), 0), (X(478), 8), (X(462), 8), (X(462), 0)], 16, (0, Z(236))), M['gm']))
    for x in (520, 540):
        parts.append(mat(lathe('rg', [(X(x + 4), 0), (X(x + 4), 14.5), (X(x - 4), 14.5), (X(x - 4), 0)], 28, (0, Z(200))), M['gm']))
    return join('Barrel', parts)

# ------------------------------------------------------------------ handguard
def build_hand():
    h = prism('Hand', smooth(PP([(560, 160), (835, 156), (835, 276), (600, 276), (560, 262), (548, 230), (550, 180)]), 1), 'Y', -HW, HW)
    cs = []
    for x0, x1 in ((600, 690), (705, 792)):
        for sgn in (1, -1):
            cs.append(_flat_prism('c', stadium(X((x0 + x1) / 2), Z(183), (x1 - x0) * MMPX, 13 * MMPX, 10), 'Y', *yy(sgn, HW - 6, HW + 2)))
    cut(h, *cs)
    for sgn in (1, -1):
        kgroove(h, [(560, 250), (835, 250)], sgn, HW, 1.0, 0.7)
    parts = [mat(bevel(h, 1.4, 2), M['od'])]
    parts.append(mat(box('hcore', X(800), X(598), -HW + 6.5, HW - 6.5, Z(192), Z(174)), M['dark']))
    rail = box('rail', X(835), X(560), -10, 10, Z(156), Z(148))
    parts.append(mat(bevel(rail, 0.5, 1), M['gm']))
    for k in range(16):
        parts.append(mat(box('rt', X(566 + 17 * k + 8), X(566 + 17 * k), -11, 11, Z(148), Z(143)), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(605, 205), (800, 205), (800, 240), (605, 240)], sgn, HW, 2.0, M['od'], ch=2))
        for k in range(10):
            parts.append(kplate([(650 + 14 * k, 208), (658 + 14 * k, 208), (658 + 14 * k, 237), (650 + 14 * k, 237)], sgn, HW + 2.0, 1.2, M['od'], ch=0.8))
        for x in (630, 790):
            parts.append(mat(bevel(cyl('sw', P(x, 222), 6.5, *yy(sgn, HW + 2, HW + 4.5), 'Y', 18), 0.4, 1), M['gm']))
        sl = prism('sling', cp([(805, 162), (830, 162), (830, 266), (805, 266)], 3), 'Y', *yy(sgn, HW, HW + 3.5))
        cut(sl, prism('c', cp([(812, 180), (823, 180), (823, 250), (812, 250)], 2), 'Y', *yy(sgn, HW - 1, HW + 5)))
        parts.append(mat(bevel(sl, 0.5, 2), M['gm']))
    return join('Hand', parts)

# ------------------------------------------------------------------ receiver + lower block
RECV = [(835, 152), (1105, 150), (1110, 170), (1110, 285), (1060, 292), (1050, 300), (930, 300), (835, 282)]
def build_receiver():
    r = prism('Receiver', cp(RECV, 5), 'Y', -HW, HW)
    for sgn in (1, -1):
        kgroove(r, [(840, 200), (1105, 200)], sgn, HW, 1.0, 0.7)
        kgroove(r, [(970, 200), (970, 292)], sgn, HW, 0.9, 0.6)
    parts = [mat(bevel(r, 1.3, 2), M['od'])]
    lb = prism('lb', cp([(752, 278), (940, 278), (940, 345), (850, 345), (752, 320)], 4), 'Y', -HW + 2, HW - 2)
    parts.append(mat(bevel(lb, 1.2, 2), M['gy']))
    for sgn in (1, -1):
        parts.append(kplate([(770, 290), (840, 290), (840, 332), (770, 318)], sgn, HW - 2, 1.0, M['gm'], ch=2))
        parts.append(kplate([(860, 210), (965, 210), (965, 245), (860, 245)], sgn, HW, 0.6, M['gm'], ch=2))     # data plate
        parts.append(kplate([(1040, 215), (1100, 215), (1100, 285), (1040, 285)], sgn, HW, 0.8, M['gy'], ch=3))
        parts.extend(gear_badge(1020, 262, sgn, HW + 0.2, 15, M['wh']))
        parts.append(kplate([(1110, 245), (1120, 245), (1120, 260), (1110, 260)], sgn, 6, 4.0, M['gm'], ch=1))
        for x, y in ((850, 165), (1095, 165), (850, 275), (945, 290)):
            parts.append(kpin((x, y), sgn, HW, 2.0, M['steel']))
    gd = prism('gd', cp([(1050, 290), (1112, 290), (1112, 320), (1072, 322), (1055, 305)], 3), 'Y', -4, 4)
    cut(gd, prism('c', cp([(1062, 296), (1104, 296), (1104, 314), (1072, 314)], 2), 'Y', -6, 6))
    parts.append(mat(bevel(gd, 0.5, 2), M['od']))
    return join('Receiver', parts)

def build_mag():
    m = prism('Mag', cp([(928, 300), (1045, 300), (1040, 418), (925, 418)], 4), 'Y', -17, 17)
    for sgn in (1, -1):
        for k in range(3):
            kgroove(m, [(940 + 22 * k, 310), (940 + 22 * k, 395)], sgn, 17, 1.2, 0.8)
    parts = [mat(bevel(m, 1.0, 2), M['pol'])]
    parts.append(mat(bevel(box('mb', X(1045), X(922), -18.5, 18.5, Z(422), Z(400)), 0.8, 2), M['gm']))
    for sgn in (1, -1):
        parts.extend(gear_badge(985, 370, sgn, 17.2, 12, M['wh']))
    return join('Mag', parts)

GRIP = [(1112, 272), (1158, 272), (1192, 360), (1186, 380), (1160, 384), (1146, 366), (1120, 300)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -15, 15)
    for sgn in (1, -1):
        for k in range(4):
            kgroove(g, [(1130 + 8 * k, 300 + 18 * k), (1165 + 6 * k, 300 + 18 * k)], sgn, 15, 1.0, 0.6)
    mount = prism('gm', cp([(1100, 228), (1190, 222), (1190, 250), (1165, 280), (1100, 288)], 4), 'Y', -18, 18)
    return join('Grip', [mat(bevel(g, 2.4, 3), M['od']), mat(bevel(mount, 1.2, 2), M['od'])])

def build_stock():
    parts = [mat(cyl('Stock', (0, Z(195)), 17, X(1205), X(1105), 'X', 28), M['gm'])]
    s = prism('stk', smooth(PP([(1190, 165), (1220, 156), (1300, 154), (1314, 168), (1314, 300), (1294, 306), (1250, 290), (1200, 255), (1188, 215)]), 1), 'Y', -17, 17)
    cut(s, prism('c', cp([(1212, 245), (1262, 262), (1262, 278), (1212, 262)], 3), 'Y', -20, 20))
    parts.append(mat(bevel(s, 1.8, 3), M['od']))
    parts.append(mat(bevel(box('pad', X(1318), X(1302), -17.5, 17.5, Z(305), Z(158)), 1.2, 2), M['pol']))
    for sgn in (1, -1):
        parts.extend(gear_badge(1235, 205, sgn, 17.2, 13, M['wh']))
        for k in range(3):
            parts.append(kplate([(1272, 192 + 7 * k), (1298, 192 + 7 * k), (1298, 195 + 7 * k), (1272, 195 + 7 * k)], sgn, 17, 0.2, M['wh'], ch=0.3))
    return join('Stock', parts)

# ------------------------------------------------------------------ scope + slotted mount
def build_scope():
    parts = []
    base = prism('Scope', cp([(790, 130), (1100, 130), (1100, 150), (790, 150)], 3), 'Y', -20, 20)
    parts.append(mat(bevel(base, 0.8, 2), M['gy']))
    for k, x in enumerate((900, 935, 970, 1005, 1040, 1072)):
        for sgn in (1, -1):
            tab = prism('tab', cp([(x, 140), (x + 26, 140), (x + 26, 188), (x, 188)], 3), 'Y', *yy(sgn, 14, 26))
            parts.append(mat(bevel(tab, 0.6, 2), M['gy']))
    front = prism('front', cp([(752, 40), (790, 25), (930, 28), (935, 135), (790, 138), (752, 128)], 7), 'Y', -34, 34)
    parts.append(mat(bevel(front, 1.6, 3), M['rs']))
    parts.append(mat(bevel(prism('cen', cp([(920, 40), (1045, 42), (1045, 128), (920, 132)], 5), 'Y', -30, 30), 1.2, 2), M['gy']))
    parts.append(mat(bevel(prism('rear', cp([(1040, 36), (1132, 40), (1132, 112), (1040, 116)], 6), 'Y', -31, 31), 1.4, 3), M['rs']))
    parts.append(mat(bevel(prism('ep', cp([(1128, 68), (1192, 68), (1192, 122), (1128, 122)], 4), 'Y', -22, 22), 1.0, 2), M['pol']))
    for sgn in (1, -1):
        parts.append(kplate([(940, 50), (1030, 55), (1030, 80), (960, 110), (940, 110)], sgn, 30, 1.2, M['od'], ch=3))
        parts.append(kplate([(840, 32), (900, 32), (900, 60), (840, 60)], sgn, 34, 0.6, M['gy'], ch=2))
        parts.extend(gear_badge(1110, 72, sgn, 31.2, 12, M['wh']))
        parts.append(mat(bevel(cyl('drum', P(1045, 82), 30, *yy(sgn, 26, 36), 'Y', 28), 0.8, 2), M['gm']))
    return join('Scope', parts)

def build_lenses():
    out = []
    for (cx, cy, r, m) in ((778, 72, 13.5, M['lg']), (812, 70, 13.5, M['lg']), (778, 112, 11.5, M['lg']), (812, 114, 8.5, M['la'])):
        yo = (cx - 795) * MMPX * 0.9
        out.append(mat(lathe('lr', [(X(754), r - 3), (X(754), r + 3), (X(748), r + 3), (X(748), r - 3)], 28, (yo, Z(cy))), M['gm']))
        out.append(mat(cyl('lens', (yo, Z(cy)), r - 2.5, X(752), X(751), 'X', 28), m))
    return out

def build_cables():
    y = HW + 5
    runs = [((913, 188), (900, 225), (860, 262), (835, 285)), ((948, 188), (940, 230), (905, 262)), ((983, 188), (990, 230), (960, 262)),
            ((1018, 188), (1015, 225), (1005, 255)), ((1053, 188), (1060, 225), (1050, 240)), ((1085, 188), (1095, 210), (1075, 232))]
    parts = []
    for sgn in (1, -1):
        for k, run in enumerate(runs):
            pts = [V3(px, py, sgn * (y - 3 + (k % 3) * 1.5)) for px, py in run]
            pts[0].y = sgn * 20
            parts.append(tube_path('Cables', pts, 3.0, M['cab'] if k % 2 else M['cu'], 8))
    parts.append(tube_path('rc', [V3(1100, 175, 22), V3(1180, 168, 22), V3(1205, 180, 20), V3(1210, 230, 18), V3(1195, 250, 18)], 3.0, M['cu'], 8))
    return join('Cables', parts)

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['Barrel'] = build_barrel(); O['Hand'] = build_hand(); log('front')
    O['Receiver'] = build_receiver(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('lower')
    sc = build_scope()
    O['Scope'] = join('Scope', [sc] + build_lenses())
    inner = [(-12, OZ - 12), (12, OZ - 12), (12, OZ + 12), (-12, OZ + 12)]
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(1193), X(1192)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(1140), X(1139.8), 'X', 12), M['dot'])])
    O['Cables'] = build_cables(); log('scope')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1078, 296), (1090, 296), (1094, 312), (1088, 322), (1080, 320), (1084, 308)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    g = []
    for sgn in (1, -1):
        g.append(mat(box('Glow', X(1012), X(992), *yy(sgn, 29.6, 30.4), Z(110), Z(100)), M['led']))
    O['Glow'] = join('Glow', g)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF-NBY-11', 50), lambda u, v, s=sgn: (X(870) - s * u, s * (HW + 0.75), Z(232) + v)))
        d.append(place(text_mesh('FOUNDRY ISSUE', 40), lambda u, v, s=sgn: (X(870) - s * u, s * (HW + 0.75), Z(242) + v)))
        d.append(place(text_mesh('NASTY BUNCH // CAL 7.62', 40), lambda u, v, s=sgn: (X(220) - s * u, s * (46 * 0.82 * cos(pi / 8) + 1.55), Z(190) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(1140), 1), round(OZ, 1))
    return finish(O, 'NastyBunch', dict(Decals='Receiver', OpticLens='Scope', OpticDot='Scope', Glow='Scope'), {'Trigger': P3(1084, 296), 'Mag': P3(985, 300)})

run(build_all, 'nby')
