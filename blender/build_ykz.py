# YOKUZUNA anti-materiel rifle (Uncommon Grade). Ref: Uncommon Grade/Yokuzuna.jpg (front-left 3/4, muzzle far; sheared y' = y + 0.1 x,
# columns squashed about y 405 by 1.0 -> 1.25 over x/1300, crop 0,180 -> refs/uncommon/ykz_grid.png). Muzzle px 27, bore y 248,
# 1331 px -> 1198 mm.
# Identity: long octagonal slate barrel with three steel strap loops tying an under-barrel rail plate; long steel rod with a front
# hook and a J hook; olive shroud with etched grip lines and a small green status screen; slotted under-tube; deployed bipod;
# olive receiver with a diagonal panel break, a row of vent holes and a big round bolt knob; rail with a long boxy scope (green
# chevron display at the front); slate box mag; trigger loop; olive grip; skeleton stock with a raked strut and a slate butt pad.
# Original marks replace every third-party mark: gear badges, "JF FOUNDRY", "YOKUZUNA // JF-YKZ-12", "SER 552071".
import os
GID, ASSETS, GLB = 'ykz', 'assets_uc_ykz', 'ykz.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 27, 248, 0.9
C0 = (-0.6, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 3.3, 0.0), C0), 'hero': (rel(1.6, 2.0, 0.55), C0),
         'q_front_hi': (rel(1.75, 1.55, 1.2), C0), 'q_rear_hi': (rel(-1.8, 1.45, 1.35), C0),
         'q_front_low': (rel(1.7, -1.8, -0.7), C0), 'q_rear_right': (rel(-1.7, -2.0, 0.55), C0),
         'front': (rel(3.5, 0.0, 0.0), C0), 'rear': (rel(-3.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 3.5), C0), 'under': (rel(0.0, 0.002, -3.5), C0)}
GROUPS = {'upper': ['Barrel', 'Loops', 'Shroud', 'Receiver', 'Rail', 'Scope', 'Decals'], 'lower': ['Plate', 'Rod', 'Tube', 'Bipod', 'Lower', 'Guard', 'Grip', 'Stock', 'Butt'],
          'attach': ['Mag', 'Trigger', 'Bolt', 'Glow']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(172)
RB = 29.0
HR = 30.0

def materials():
    base_materials()
    M['ol'] = worn('ykz_ol', '#5c5f48', '#535640', metal=0.3, rough=0.5, wear='#b8baa8', wear_rough=0.3, edge=1.5, patch=0.5, scratch=0.8, dirt=0.5, seed=3801)
    M['sl'] = worn('ykz_sl', '#5e6874', '#56606c', metal=0.5, rough=0.42, wear='#b8c0ca', wear_rough=0.26, edge=1.5, patch=0.4, scratch=0.8, dirt=0.5, seed=3803)
    M['gm'] = worn('ykz_gm', '#4a4a46', '#40403c', metal=1.0, rough=0.42, wear='#aeaca2', wear_rough=0.22, edge=1.4, patch=0.6, scratch=0.7, dirt=0.7, rust=0.2, seed=3805)
    M['pol'] = worn('ykz_pol', '#2c2e30', metal=0.0, rough=0.62, wear='#5c6064', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=3807)
    M['stip'] = worn('ykz_stip', '#4a4b3c', metal=0.0, rough=0.86, wear='#8a8c78', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=3809)
    M['scr'] = simple('ykz_screen', '#30ff60', 0.3, emit='#20ff50')
    M['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.0
    M['wh'] = simple('ykz_white', '#e0e2e2', 0.5)

def rod(p0, p1, r, m, seg=10):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

def octa(name, prof, c=(0, 0)):
    o = lathe(name, prof, 8, c)
    o.rotation_euler = (pi / 8, 0, 0); bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(rotation=True)
    return o

# ------------------------------------------------------------------ barrel, loops, plate, rod
def build_barrel():
    b = octa('Barrel', [(X(27), 0), (X(27), RB - 5), (X(36), RB), (X(495), RB), (X(495), 0)])
    cut(b, cyl('c', (0, 0), 9.0, X(510), X(15), 'X', 24))
    parts = [mat(bevel(b, 1.0, 2), M['sl'])]
    parts.append(mat(lathe('crown', [(X(24), 9), (X(24), 22), (X(31), 22), (X(31), 9)], 24, (0, 0)), M['gm']))
    for x0 in (70, 175, 285, 395):
        parts.append(mat(lathe('ring', [(X(x0), 0), (X(x0), RB + 1.5), (X(x0 + 6), RB + 1.5), (X(x0 + 6), 0)], 8, (0, 0)), M['gm']))
    return join('Barrel', parts)

def build_loops():
    out = []
    for x0 in (108, 220, 328):
        r = lathe('lp', [(X(x0), 0), (X(x0), RB + 7), (X(x0 + 16), RB + 7), (X(x0 + 16), 0)], 32, (0, 0))
        cut(r, cyl('c', (0, 0), RB + 1.0, X(x0 + 30), X(x0 - 14), 'X', 32))
        cut(r, box('c', X(x0 + 30), X(x0 - 14), -16, 16, Z(330), Z(270)))
        out.append(mat(bevel(r, 0.6, 1), M['gm']))
        for sgn in (1, -1):
            out.append(mat(bevel(box('tail', X(x0 + 16), X(x0), *yy(sgn, 13, 20), Z(326), Z(272)), 0.5, 1), M['gm']))
    return join('Loops', out)

def build_plate():
    p = tprism('Plate', cp([(73, 330), (393, 330), (393, 342), (380, 352), (90, 352), (73, 345)], 3), 20.0, top=3, bot=4, ends=4)
    for k in range(5):
        cut(p, box('c', X(110 + 58 * k + 34), X(110 + 58 * k), -30, 30, Z(347), Z(336)))
    parts = [mat(bevel(p, 0.6, 2), M['gm'])]
    parts.append(mat(bevel(tprism('pl2', cp([(120, 314), (395, 314), (395, 324), (120, 324)], 2), 15.0, top=1, bot=0, ends=2), 0.4, 1), M['gm']))
    return join('Plate', parts)

def build_rod():
    out = [rod((X(42), 0, Z(331)), (X(700), 0, Z(313)), 3.8, M['steel'], 12)]
    out.append(tube_path('hook', [(X(48), 0, Z(331)), (X(34), 0, Z(330)), (X(26), 0, Z(322)), (X(28), 0, Z(312))], 3.8, M['steel'], 10))
    out.append(tube_path('jhook', [(X(300), 0, Z(320)), (X(318), 0, Z(300)), (X(334), 0, Z(296)), (X(338), 0, Z(312)), (X(326), 0, Z(326))], 4.2, M['gm'], 10))
    for x in (160, 470, 620):
        out.append(mat(bevel(box('clip', X(x + 10), X(x), -7, 7, Z(320 + (x - 160) * -0.03), Z(306 + (x - 160) * -0.03)), 0.4, 1), M['gm']))
    return join('Rod', out)

# ------------------------------------------------------------------ shroud, under tube, bipod
def build_shroud():
    s = lathe('Shroud', [(X(478), 0), (X(478), 27), (X(488), 33), (X(498), 34.5), (X(732), 34.5), (X(732), 0)], 40, (0, Z(250)))
    for x in (560, 640):
        cut(s, lathe('c', [(X(x), 0), (X(x), 40), (X(x + 5), 40), (X(x + 5), 0)], 40, (0, Z(250))))
    parts = [mat(bevel(s, 0.8, 2), M['ol'])]
    for x in (560, 640):
        parts.append(mat(lathe('g', [(X(x), 0), (X(x), 33.2), (X(x + 5), 33.2), (X(x + 5), 0)], 40, (0, Z(250))), M['pol']))
    for sgn in (1, -1):
        parts.append(mat(bevel(_flat_prism('scrb', cp([(624, 240), (686, 240), (686, 276), (624, 276)], 3), 'Y', *yy(sgn, 26, 34.0)), 0.5, 1), M['pol']))
        parts.append(mat(bevel(cyl('scw', P(700, 240), 3.0, *yy(sgn, 30, 35.2), 'Y', 12), 0.3, 1), M['steel']))
    return join('Shroud', parts)

def build_tube():
    TZ = Z(313)
    t = lathe('Tube', [(X(555), 0), (X(555), 9), (X(560), 11.5), (X(868), 11.5), (X(868), 0)], 24, (0, TZ))
    for k in range(5):
        cut(t, box('c', X(575 + 14 * k + 7), X(575 + 14 * k), -16, 16, TZ - 5, TZ + 16))
    parts = [mat(bevel(t, 0.5, 1), M['sl'])]
    for x in (566, 650, 700):
        parts.append(mat(lathe('cl', [(X(x), 0), (X(x), 13.5), (X(x + 8), 13.5), (X(x + 8), 0)], 24, (0, TZ)), M['gm']))
    return join('Tube', parts)

def build_bipod():
    parts = [mat(bevel(tprism('mount', cp([(690, 326), (748, 326), (748, 352), (690, 352)], 4), 16.0, top=2, bot=3, ends=3), 0.6, 2), M['gm'])]
    for sgn, (bx, by) in ((1, (640, 462)), (-1, (740, 470))):
        a = Vector((X(718), sgn * 10, Z(350))); b = Vector((X(bx), sgn * 95, Z(by)))
        m = a.lerp(b, 0.5)
        parts.append(rod(a, m, 7.5, M['sl'], 12))
        parts.append(rod(m, b, 5.5, M['steel'], 12))
        parts.append(rod(a.lerp(b, 0.42), a.lerp(b, 0.52), 9.5, M['gm'], 12))
        parts.append(mat(bevel(cyl('foot', (b.y, b.z - 5), 13, b.x - 12, b.x + 12, 'X', 20), 1.0, 1), M['pol']))
    return join('Bipod', parts)

# ------------------------------------------------------------------ receiver, rail, scope
def build_receiver():
    r = tprism('Receiver', cp([(729, 228), (762, 216), (1200, 218), (1200, 300), (729, 300)], 6), HR, top=16, bot=8, ends=8)
    for sgn in (1, -1):
        for k in range(6):
            cut(r, cyl('c', P(832 + 14 * k, 284), 3.0, *yy(sgn, HR - 5, HR + 4), 'Y', 12))
        pocket(r, [(1100, 262), (1190, 262), (1190, 290), (1100, 290)], HR, depth=3.0, sides=(sgn,), ch=4)
    parts = [mat(bevel(r, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(762, 226), (900, 226), (840, 262), (762, 262)], sgn, HR, 2.2, M['ol'], ch=3))
        parts.append(kplate([(990, 248), (1060, 248), (1060, 300), (990, 300)], sgn, HR, 1.2, M['ol'], ch=6))
        for x, y in ((750, 240), (750, 290), (1190, 230)):
            parts.append(kpin((x, y), sgn, HR, 2.4, M['steel']))
    return join('Receiver', parts)

def build_rail():
    r = tprism('Rail', cp([(832, 206), (1070, 206), (1070, 220), (832, 220)], 2), 12.0, top=3, bot=0, ends=1.5)
    for k in range(11):
        cut(r, box('c', X(842 + 21 * k + 10), X(842 + 21 * k), -14, 14, Z(212), Z(198)))
    return mat(bevel(r, 0.4, 1), M['gm'])

def build_scope():
    s = tprism('Scope', cp([(904, 150), (918, 138), (1140, 138), (1156, 152), (1156, 190), (1136, 204), (926, 204), (904, 194)], 6), 26.0, top=12, bot=6, ends=8)
    cut(s, box('c', X(912), X(894), -19, 19, Z(196), Z(146)))
    parts = [mat(bevel(s, 0.8, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(940, 150), (1120, 150), (1120, 168), (940, 168)], sgn, 26.0, 1.4, M['ol'], ch=3))
        parts.append(mat(bevel(cyl('kn', P(960, 190), 7.0, *yy(sgn, 24, 31), 'Y', 18), 0.5, 1), M['gm']))
    parts.append(mat(bevel(tprism('mnt', cp([(936, 202), (1050, 202), (1050, 210), (936, 210)], 2), 18.0, top=1, bot=0, ends=2), 0.4, 1), M['gm']))
    for x in (950, 1030):
        parts.append(mat(bevel(box('ring', X(x + 14), X(x), -22, 22, Z(208), Z(196)), 0.6, 1), M['gm']))
    parts.append(mat(lathe('eye', [(X(1150), 0), (X(1150), 14), (X(1172), 14), (X(1172), 0)], 24, (0, Z(172))), M['pol']))
    return join('Scope', parts)

# ------------------------------------------------------------------ lower, guard, grip, mag, stock, butt
def build_lower():
    l = tprism('Lower', cp([(905, 298), (1118, 298), (1118, 312), (1050, 352), (920, 352)], 5), 24.0, top=1, bot=6, ends=6)
    parts = [mat(bevel(l, 0.8, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kpin((1030, 340), sgn, 24.0, 2.6, M['steel']))
    return join('Lower', parts)

def build_guard():
    g = tprism('Guard', cp([(1052, 300), (1064, 300), (1070, 330), (1112, 332), (1116, 300), (1126, 300), (1122, 342), (1060, 342)], 3), 6.0, top=1, bot=2, ends=1)
    return mat(bevel(g, 0.6, 2), M['sl'])

def build_grip():
    g = tprism('Grip', cp([(1100, 312), (1148, 310), (1162, 336), (1178, 392), (1170, 400), (1134, 402), (1112, 346)], 6), 14.0, top=1, bot=5, ends=6)
    parts = [mat(bevel(g, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(1118, 326), (1148, 324), (1166, 386), (1138, 392)], sgn, 14.0, 1.4, M['stip'], ch=4))
    return join('Grip', parts)

def build_mag():
    m = tprism('Mag', cp([(936, 330), (1043, 330), (1043, 433), (936, 433)], 5), 17.0, top=0, bot=5, ends=6)
    for sgn in (1, -1):
        for k in range(2):
            kgroove(m, [(962 + 50 * k, 350), (962 + 50 * k, 420)], sgn, 17.0, 3.0, 1.2)
    parts = [mat(bevel(m, 0.8, 2), M['sl'])]
    parts.append(mat(bevel(box('mb', X(1047), X(932), -19, 19, Z(440), Z(428)), 0.8, 1), M['gm']))
    return join('Mag', parts)

def build_stock():
    s = tprism('Stock', cp([(1196, 222), (1290, 222), (1290, 282), (1196, 282)], 5), 17.0, top=8, bot=5, ends=4)
    for sgn in (1, -1):
        pocket(s, [(1210, 236), (1260, 236), (1260, 254), (1210, 254)], 17.0, depth=2.5, sides=(sgn,), ch=3)
    parts = [mat(bevel(s, 0.8, 2), M['ol'])]
    parts.append(mat(bevel(tprism('strut', cp([(1210, 276), (1236, 276), (1296, 334), (1296, 352), (1270, 352)], 3), 11.0, top=2, bot=3, ends=3), 0.6, 2), M['ol']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('btn', P(1243, 268), 8.0, *yy(sgn, 16, 21), 'Y', 18), 0.5, 1), M['gm']))
    parts.append(mat(bevel(tprism('rod2', cp([(1200, 218), (1284, 218), (1284, 228), (1200, 228)], 2), 9.0, top=2, bot=0, ends=1), 0.4, 1), M['sl']))
    return join('Stock', parts)

def build_butt():
    b = tprism('Butt', cp([(1279, 214), (1336, 206), (1358, 214), (1358, 354), (1336, 360), (1279, 352)], 6), 20.0, top=6, bot=6, ends=6)
    parts = [mat(bevel(b, 1.0, 2), M['sl'])]
    parts.append(mat(bevel(tprism('pad', cp([(1336, 206), (1360, 210), (1360, 358), (1336, 362)], 4), 21.0, top=5, bot=5, ends=4), 0.8, 2), M['pol']))
    for sgn in (1, -1):
        parts.extend(gear_badge(1306, 284, sgn, 20.1, 10.0, M['wh']))
    return join('Butt', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Loops'] = build_loops(); O['Plate'] = build_plate(); O['Rod'] = build_rod(); log('front')
    O['Shroud'] = build_shroud(); O['Tube'] = build_tube(); O['Bipod'] = build_bipod(); log('mid')
    O['Receiver'] = build_receiver(); O['Rail'] = build_rail(); O['Scope'] = build_scope(); log('upper')
    O['ScopeLens'] = mat(box('ScopeLens', X(910), X(908), -19, 19, Z(196), Z(146)), M['glass'])
    O['Glow'] = join('Glow', [mat(box('chev', X(907.6), X(907.2), -6, 6, Z(166), Z(160)), M['scr'])]
                       + [mat(_flat_prism('scr', cp([(630, 246), (680, 246), (680, 270), (630, 270)], 2), 'Y', *yy(s, 34.0, 34.3)), M['scr']) for s in (1, -1)])
    O['Lower'] = build_lower(); O['Guard'] = build_guard(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['Butt'] = build_butt(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(1078, 302), (1090, 302), (1094, 318), (1086, 330), (1080, 328), (1082, 316)]), 1), 'Y', -2.8, 2.8), 0.4, 2), M['gm'])
    bk = [mat(bevel(cyl('Bolt', P(1018, 282), 19, s * HR - (0 if s > 0 else 9), s * HR + (9 if s > 0 else 0), 'Y', 32), 1.0, 2), M['gm']) for s in (1, -1)]
    bk.append(mat(bevel(cyl('bk', P(1018, 282), 9, HR + 8, HR + 13, 'Y', 24), 0.6, 1), M['steel']))
    O['Bolt'] = join('Bolt', bk)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('YOKUZUNA // JF-YKZ-12', 70), lambda u, v, s=sgn: (X(790) - s * u, s * (HR + 0.15), Z(250) + v)))
        d.append(place(text_mesh('JF FOUNDRY', 54), lambda u, v, s=sgn: (X(1112) - s * u, s * (HR + 0.15), Z(244) + v)))
        d.append(place(text_mesh('SER 552071', 40), lambda u, v, s=sgn: (X(940) - s * u, s * (HR + 0.15), Z(318) + v)))
    for o in d:
        if not o.data.materials: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(1150), 1), round(Z(172), 1))
    return finish(O, 'Yokuzuna', dict(Decals='Receiver', ScopeLens='Scope'), {'Trigger': P3(1084, 302), 'Mag': P3(990, 330), 'Bolt': P3(1018, 282)})

run(build_all, 'ykz')
