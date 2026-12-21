# HAKAI bullpup rifle (Uncommon Grade). Ref: Uncommon Grade/Hakai.jpg (single front-left 3/4 photo; sheared level with
# y' = y - 0.075 x and cropped to content -> refs/uncommon/hak_grid.png). Muzzle face px 10, bore y 210.
# Scale: 1310 px muzzle -> butt = 800 mm (bullpup band) -> 0.61 mm/px.
# Identity: slotted steel brake and ribbed compensator, exposed barrel + gas tube behind a dark collar, slate-blue upper with a
# wide orange diagonal stripe, open wiring bay with copper leads and a glowing amber ring, white gear/star stencils, top rail with
# a boxy holographic sight, dark polymer handguard that sweeps back into a long trigger-guard loop, slate/dark pistol grip,
# dark magazine behind the grip, orange side plate and orange butt pad. Original markings.
# Run: blender -b --python build_hak.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'hak', 'assets_uc_hak', 'hak.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 210, 0.61
C0 = (-0.4, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.3, 1.7, 0.4), C0), 'side': (rel(0.0, 2.6, 0.0), C0), 'rear': (rel(-1.3, 1.55, 0.48), C0),
         'right': (rel(1.3, -2.05, 0.37), C0), 'detail': (rel(0.4, 0.55, 0.11), (-0.55, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Upper', 'Optic', 'Decals'], 'lower': ['Hand', 'Grip', 'Stock'], 'attach': ['Mag', 'Trigger']}
HW = 21.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(48)

def materials():
    base_materials()
    M['sl'] = worn('hak_sl', '#4a5866', '#414e5a', metal=0.4, rough=0.45, wear='#a4b0ba', wear_rough=0.25, edge=1.3, patch=0.3, scratch=0.6, dirt=0.5, seed=2001)
    M['or'] = worn('hak_or', '#c26a2c', '#a85a24', metal=0.2, rough=0.5, wear='#d8b49a', edge=1.4, patch=0.4, scratch=0.7, dirt=0.5, seed=2003)
    M['pol'] = worn('hak_pol', '#2e3033', '#27292c', metal=0.0, rough=0.62, wear='#5a5e62', wear_metal=0.0, wear_rough=0.5, edge=1.0, patch=0.3, scratch=0.5, dirt=0.6, seed=2005)
    M['gm'] = worn('hak_gm', '#3e4144', '#35383b', metal=1.0, rough=0.4, wear='#8c9094', wear_rough=0.22, edge=1.2, patch=0.3, scratch=0.5, dirt=0.5, seed=2007)
    M['cu'] = worn('hak_cu', '#a06038', metal=1.0, rough=0.35, wear='#d8946a', edge=0.6, patch=0.2, scratch=0.2, dirt=0.3, seed=2009)
    M['amb'] = simple('GlowHak', '#ffc040', 0.3, emit='#ffc040')

def rod(p0, p1, r, m, seg=10):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)
def V3(px, py, y=0.0): return Vector((X(px), y, Z(py)))

# ------------------------------------------------------------------ brake, comp, barrel, gas tube, collar
def build_barrel():
    b = lathe('Barrel', [(X(180), 0), (X(180), 19.5), (X(16), 19.5), (X(10), 17), (X(10), 0)], 36, (0, 0))
    cs = [cyl('c', (0, 0), 9, X(200), X(0), 'X', 24)]
    for sgn in (1, -1):
        cs.append(_flat_prism('c', stadium(X(85), 0, 90 * MMPX, 14), 'Y', *yy(sgn, 4, 24)))
        for x in (115, 150):
            cs.append(_flat_prism('c', [P(x, 190), P(x + 22, 190), P(x + 14, 178), P(x - 6, 178)], 'Y', *yy(sgn, 0, 24)))
    cut(b, *cs)
    parts = [mat(bevel(b, 0.6, 2), M['gm'])]
    for k in range(6):
        x0 = 182 + 17 * k
        parts.append(mat(lathe('cr', [(X(x0 + 13), 0), (X(x0 + 13), 18.5), (X(x0), 18.5), (X(x0), 0)], 32, (0, 0)), M['gm']))
    parts.append(mat(lathe('cc', [(X(290), 0), (X(290), 15.5), (X(180), 15.5), (X(180), 0)], 32, (0, 0)), M['gm']))
    parts.append(mat(lathe('bar', [(X(600), 0), (X(600), 13), (X(290), 13), (X(290), 0)], 32, (0, 0)), M['gm']))
    parts.append(mat(lathe('gas', [(X(600), 0), (X(600), 6.5), (X(380), 6.5), (X(380), 0)], 20, (0, Z(186))), M['gm']))
    col = prism('col', cp([(292, 165), (392, 165), (392, 262), (292, 262)], 5), 'Y', -HW + 1, HW - 1)
    cut(col, cyl('c', (0, 0), 13.5, X(400), X(280), 'X', 28))
    parts.append(mat(bevel(col, 1.0, 2), M['pol']))
    for sgn in (1, -1):
        parts.append(screw('cs', P(340, 245), 2.6, *yy(sgn, HW - 1, HW - 0.2), M['steel']))
    return join('Barrel', parts)

# ------------------------------------------------------------------ upper body with orange stripe + wiring bay
UP = [(300, 132), (560, 128), (720, 118), (760, 102), (1010, 102), (1040, 124), (1256, 122), (1256, 280), (1045, 280), (1045, 268), (565, 270), (565, 172), (300, 172)]
def build_upper():
    u = prism('Upper', cp(UP, 6), 'Y', -HW, HW)
    bay = cp([(842, 148), (1040, 145), (1040, 240), (842, 242)], 4)
    cut(u, prism('c', bay, 'Y', *yy(1, HW - 9, HW + 3)), prism('c', bay, 'Y', *yy(-1, HW - 9, HW + 3)))
    for sgn in (1, -1):
        kgroove(u, [(300, 158), (560, 156)], sgn, HW, 1.0, 0.7)
        kgroove(u, [(560, 175), (720, 172)], sgn, HW, 0.8, 0.6)
        kgroove(u, [(1045, 124), (1045, 268)], sgn, HW, 1.0, 0.7)
    parts = [mat(bevel(u, 1.2, 2), M['sl'])]
    parts.append(mat(box('bayb', X(1040), X(842), -HW + 9.5, HW - 9.5, Z(242), Z(145)), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(530, 126), (602, 124), (705, 268), (630, 270)], sgn, HW, 0.4, M['or'], ch=1))
        parts.append(kplate([(495, 126), (528, 126), (626, 270), (592, 270)], sgn, HW, 0.35, M['gm'], ch=1))
        parts.append(kplate([(565, 175), (840, 172), (840, 262), (565, 266)], sgn, HW, 1.2, M['sl'], ch=4))
        parts.append(kplate([(564, 176), (638, 176), (703, 262), (627, 264)], sgn, HW + 1.2, 0.4, M['or'], ch=1))
        parts.append(kplate([(565, 181), (621, 264), (588, 264), (565, 230)], sgn, HW + 1.2, 0.35, M['gm'], ch=1))
        parts.append(kplate([(1065, 160), (1160, 160), (1160, 215), (1065, 215)], sgn, HW, 1.4, M['pol'], ch=3))
        for x in (1090, 1112, 1134):
            parts.append(mat(cyl('h', P(x, 188), 3.5, *yy(sgn, HW + 1.2, HW + 1.6), 'Y', 14), M['dark']))
        parts.append(kplate([(820, 172), (850, 172), (850, 180), (820, 180)], sgn, HW, 0.3, M['dark'], ch=0.5))
        for k in range(4):
            parts.append(mat(box('vt', X(862 + 7 * k + 4), X(862 + 7 * k), *yy(sgn, HW - 0.2, HW + 0.4), Z(184), Z(172)), M['dark']))
        for k in range(5):
            y0 = sgn * (HW - 9)
            parts.append(rod(V3(850, 200 + 6 * k, y0), V3(1030, 165 + 10 * k, y0), 1.3, M['cu']))
        parts.append(mat(cyl('amb', P(995, 175), 9.5, *yy(sgn, HW - 9.5, HW - 7), 'Y', 24), M['amb']))
        parts.append(mat(cyl('ambr', P(995, 175), 12, *yy(sgn, HW - 9.5, HW - 7.6), 'Y', 24), M['gm']))
    rail = box('rail', X(1012), X(742), -11, 11, Z(102), Z(92))
    parts.append(mat(bevel(rail, 0.5, 1), M['pol']))
    for k in range(16):
        x = 748 + 16.5 * k
        parts.append(mat(box('rt', X(x + 8), X(x), -12, 12, Z(93), Z(89)), M['pol']))
    return join('Upper', parts)

# ------------------------------------------------------------------ optic
def build_optic():
    parts = [mat(bevel(prism('Optic', cp([(820, 92), (995, 92), (990, 70), (830, 70)], 3), 'Y', -16, 16), 0.6, 2), M['gm'])]
    hood = prism('hood', cp([(836, 72), (985, 72), (1000, 50), (1000, 30), (985, 12), (850, 12), (836, 28)], 6), 'Y', -20, 20)
    inner = [(-14, OZ - 14), (14, OZ - 14), (14, OZ + 14), (-14, OZ + 14)]
    cut(hood, prism('c', chamfer_poly(inner, 3), 'X', X(1010), X(825)))
    parts.append(mat(bevel(hood, 0.8, 2), M['gm']))
    parts.append(mat(lathe('cap', [(X(1005), 0), (X(1005), 19), (X(980), 19), (X(980), 0)], 28, (0, OZ)), M['gm']))
    cut(parts[-1], cyl('c', (0, OZ), 15, X(1015), X(975), 'X', 24))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(940, 82), 7, *yy(sgn, 16, 20), 'Y', 20), 0.4, 1), M['gm']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ handguard + guard loop, grip, mag, stock
def build_hand():
    h = prism('Hand', cp([(285, 262), (805, 262), (805, 300), (765, 336), (312, 336), (285, 305)], 8), 'Y', -HW + 1, HW - 1)
    for sgn in (1, -1):
        kgroove(h, [(300, 280), (790, 280)], sgn, HW - 1, 1.0, 0.7)
    cut(h, prism('c', cp([(395, 262), (560, 262), (560, 276), (395, 276)], 2), 'Y', *yy(1, HW - 8, HW + 2)))
    parts = [mat(bevel(h, 1.6, 3), M['pol'])]
    for k in range(3):
        parts.append(mat(cyl('cell', P(440 + 40 * k, 270), 4.5, -HW + 9, HW - 9, 'Y', 14), M['cu']))
    loop = prism('loop', cp([(765, 300), (805, 300), (870, 470), (1040, 445), (1048, 470), (860, 500), (845, 495)], 6), 'Y', -10, 10)
    parts.append(mat(bevel(loop, 1.2, 3), M['pol']))
    return join('Hand', parts)

GRIP = [(888, 288), (962, 285), (1010, 330), (1030, 440), (1002, 462), (950, 458), (932, 392), (892, 352)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -15, 15)
    parts = [mat(bevel(g, 2.4, 3), M['pol'])]
    for sgn in (1, -1):
        parts.append(kplate([(950, 300), (1000, 330), (1022, 440), (1000, 450), (968, 400)], sgn, 15, 1.0, M['sl'], ch=4))
    return join('Grip', parts)

def build_mag():
    m = prism('Mag', cp([(1045, 275), (1200, 275), (1202, 445), (1045, 440)], 4), 'Y', -15, 15)
    for sgn in (1, -1):
        for x in (1080, 1110, 1140):
            kgroove(m, [(x, 290), (x, 430)], sgn, 15, 1.6, 0.8)
    return mat(bevel(m, 1.2, 2), M['pol'])

def build_stock():
    parts = [mat(bevel(prism('Stock', cp([(1258, 112), (1300, 108), (1325, 120), (1322, 360), (1290, 362), (1258, 350)], 6), 'Y', -HW - 2, HW + 2), 1.4, 3), M['or'])]
    parts.append(mat(bevel(prism('rb', cp([(1200, 270), (1258, 270), (1258, 352), (1200, 345)], 3), 'Y', -HW + 1, HW - 1), 0.8, 2), M['sl']))
    for sgn in (1, -1):
        parts.append(kplate([(1050, 232), (1222, 226), (1232, 352), (1160, 348)], sgn, HW, 2.0, M['or'], ch=6))
        parts.append(kplate([(1095, 240), (1120, 240), (1120, 250), (1095, 250)], sgn, HW + 2, 0.5, M['dark'], ch=1))
        for k in range(10):
            parts.append(mat(box('vr', X(1300), X(1270), *yy(sgn, HW + 2, HW + 2.6), Z(150 + 18 * k + 8), Z(150 + 18 * k)), M['dark']))
    return join('Stock', parts)

def gear(cx, cy, R, sgn, y):
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.82) * cos(2 * pi * k / 32), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.82) * sin(2 * pi * k / 32)) for k in range(32)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.3))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.62 * cos(2 * pi * k / 32), Z(cy) + R * 0.62 * sin(2 * pi * k / 32)) for k in range(32)], 'Y', *yy(sgn, y - 1, y + 1)))
    out = [g]
    ring = _flat_prism('rg', [(X(cx) + R * 0.45 * cos(2 * pi * k / 32), Z(cy) + R * 0.45 * sin(2 * pi * k / 32)) for k in range(32)], 'Y', *yy(sgn, y, y + 0.3))
    cut(ring, _flat_prism('c', [(X(cx) + R * 0.3 * cos(2 * pi * k / 32), Z(cy) + R * 0.3 * sin(2 * pi * k / 32)) for k in range(32)], 'Y', *yy(sgn, y - 1, y + 1)))
    out.append(ring)
    return out

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Upper'] = build_upper(); log('upper')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(911), X(910)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(960), X(959.8), 'X', 12), M['dot'])])
    O['Hand'] = build_hand(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(878, 296), (890, 296), (894, 314), (888, 326), (880, 324), (884, 312)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF COLLECTIVE FOUNDRY', 110), lambda u, v, s=sgn: (X(712) - s * u, s * (HW + 1.65), Z(254) + v)))
        d.append(place(text_mesh('MOD. HAKAI-7 // 5.8 CAL', 100), lambda u, v, s=sgn: (X(712) - s * u, s * (HW + 1.65), Z(264) + v)))
        d += gear(800, 180, 22, sgn, HW + 0.15) + gear(774, 222, 15, sgn, HW + 1.65)
        st = [(X(840) + (9 if k % 2 == 0 else 3) * cos(pi * k / 4), Z(152) + (9 if k % 2 == 0 else 3) * sin(pi * k / 4)) for k in range(8)]
        d.append(_flat_prism('star', st, 'Y', *yy(sgn, HW + 0.15, HW + 0.45)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(960), 1), round(OZ, 1))
    return finish(O, 'Hakai', dict(Decals='Upper', OpticLens='Optic', OpticDot='Optic'), {'Trigger': P3(884, 296), 'Mag': P3(1120, 275)})

run(build_all, 'hak')
