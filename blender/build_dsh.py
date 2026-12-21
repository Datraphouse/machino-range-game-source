# DA SHOOTUR scrap-built assault rifle (Uncommon Grade). Ref: Uncommon Grade/da shootur.jpg (front-left 3/4, muzzle near; sheared
# y' = y + 0.105 x, columns stretched about y 420 by 1.3 -> 1.0 over x/1100, crop 0,180 -> refs/uncommon/dsh_grid.png).
# Muzzle px 62, bore y 244, 1258 px -> 855 mm.
# Identity: long bare-steel suppressor in a round collar; olive receiver with welded scrap patch plates and rivets; upper housing
# over a dark gap slot; wavy copper pipes on top, a U pipe at the rear and a hooked pipe underneath; old round scope on a riser;
# steel rear block with a slot; stock of a copper tube + rusty tube carrying a riveted scrap plate, a spring stack and a U loop;
# steel mag well and a mag wrapped in olive cloth with straps; tape-wrapped grip; rusty brace from mag to grip.
# Original marks (third-party text/emblems replaced): "JUNK-SCRAPER-AR", "JF SCRAP WORKS", gear badges.
import os
GID, ASSETS, GLB = 'dsh', 'assets_uc_dsh', 'dsh.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 62, 244, 0.68
C0 = (-0.43, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.2, 1.55, 0.4), C0),
         'q_front_hi': (rel(1.3, 1.15, 0.9), C0), 'q_rear_hi': (rel(-1.35, 1.05, 1.0), C0),
         'q_front_low': (rel(1.25, -1.35, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.5, 0.42), C0),
         'front': (rel(2.7, 0.0, 0.0), C0), 'rear': (rel(-2.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.7), C0), 'under': (rel(0.0, 0.002, -2.7), C0)}
GROUPS = {'upper': ['Supp', 'Collar', 'Receiver', 'Upper', 'Pipes', 'Scope', 'Decals'], 'lower': ['RearBlock', 'Stock', 'Well', 'Grip', 'Brace'],
          'attach': ['Mag', 'Trigger']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
HR = 24.0

def materials():
    base_materials()
    M['ol'] = worn('dsh_ol', '#5b5d44', '#4f523b', metal=0.3, rough=0.55, wear='#a8a490', wear_rough=0.35, edge=2.0, patch=0.9, scratch=1.0, dirt=0.9, rust=0.5, seed=3901)
    M['st'] = worn('dsh_st', '#7c7e80', '#6c6e70', metal=1.0, rough=0.45, wear='#c4c6c8', wear_rough=0.25, edge=1.6, patch=0.8, scratch=1.0, dirt=0.9, rust=0.6, seed=3903)
    M['dk'] = worn('dsh_dk', '#323436', '#2a2c2e', metal=0.8, rough=0.5, wear='#7c8084', wear_rough=0.35, edge=1.2, patch=0.5, scratch=0.6, dirt=0.8, rust=0.4, seed=3905)
    M['cu'] = worn('dsh_cu', '#9a5a38', '#84492c', metal=1.0, rough=0.4, wear='#d89a70', wear_rough=0.25, edge=1.4, patch=0.6, scratch=0.6, dirt=0.6, rust=0.3, seed=3907)
    M['rust'] = worn('dsh_rust', '#7a3e22', '#5e2e1a', metal=0.4, rough=0.8, wear='#a86a44', wear_rough=0.7, edge=1.2, patch=0.8, scratch=0.5, dirt=0.8, seed=3909)
    M['cloth'] = worn('dsh_cloth', '#4a5038', '#40462f', metal=0.0, rough=0.92, wear='#8c9070', wear_metal=0.0, wear_rough=0.85, edge=0.8, patch=0.8, scratch=0.2, dirt=0.9, seed=3911)
    M['tape'] = worn('dsh_tape', '#6a6e58', '#5a5e4a', metal=0.0, rough=0.8, wear='#b8baa8', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.7, scratch=0.2, dirt=0.9, seed=3913)
    M['wh'] = simple('dsh_white', '#d8d6c4', 0.6)

def rod(p0, p1, r, m, seg=10):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

def pp(pts, y): return [(X(a), y, Z(b)) for a, b in pts]

# ------------------------------------------------------------------ suppressor, collar
def build_supp():
    s = lathe('Supp', [(X(62), 0), (X(62), 19), (X(68), 22), (X(440), 22), (X(440), 0)], 32, (0, 0))
    cut(s, cyl('c', (0, 0), 9.5, X(450), X(50), 'X', 24))
    parts = [mat(bevel(s, 0.6, 1), M['st'])]
    parts.append(mat(lathe('lip', [(X(64), 9.5), (X(64), 22.8), (X(76), 22.8), (X(76), 9.5)], 32, (0, 0)), M['dk']))
    for x in (200, 320):
        parts.append(mat(lathe('wb', [(X(x), 0), (X(x), 22.6), (X(x + 8), 22.6), (X(x + 8), 0)], 32, (0, 0)), M['rust']))
    return join('Supp', parts)

def build_collar():
    c = lathe('Collar', [(X(428), 0), (X(428), 34), (X(436), 40), (X(470), 40), (X(476), 34), (X(476), 0)], 12, (0, Z(262)))
    parts = [mat(bevel(c, 0.8, 1), M['st'])]
    for k in range(6):
        a = 2 * pi * k / 6
        parts.append(mat(bevel(cyl('bolt', (40 * cos(a) * 0.82, Z(262) + 40 * sin(a) * 0.82), 3.2, X(428) + 1, X(428) + 4, 'X', 6), 0.3, 1), M['dk']))
    return join('Collar', parts)

# ------------------------------------------------------------------ receiver, upper, pipes, scope
def build_receiver():
    r = tprism('Receiver', cp([(470, 212), (1000, 212), (1000, 300), (860, 322), (470, 328)], 5), HR, top=9, bot=5, ends=5)
    pocket(r, [(500, 222), (900, 222), (900, 230), (500, 230)], HR, depth=3.0, ch=2)
    parts = [mat(bevel(r, 0.8, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(470, 236), (508, 236), (508, 328), (470, 328)], sgn, HR, 2.0, M['st'], ch=4))
        parts.append(kplate([(560, 284), (690, 280), (688, 318), (564, 322)], sgn, HR, 2.4, M['st'], ch=3))
        parts.append(kplate([(700, 236), (842, 230), (846, 270), (704, 276)], sgn, HR, 2.4, M['st'], ch=3))
        parts.append(kplate([(852, 228), (912, 226), (912, 290), (852, 292)], sgn, HR, 3.0, M['rust'], ch=2))
        parts.append(rod((X(640), sgn * (HR + 1.5), Z(258)), (X(700), sgn * (HR + 1.5), Z(258)), 5.0, M['st'], 12))
        for x, y in ((490, 250), (490, 315), (590, 290), (680, 290), (710, 246), (836, 246), (862, 240), (902, 240), (862, 282), (902, 282)):
            parts.append(kpin((x, y), sgn, HR + 2.4, 2.2, M['dk']))
        for k in range(6):
            parts.append(kpin((600 + 16 * k, 278), sgn, HR + 2.4, 1.2, M['rust']))
    return join('Receiver', parts)

def build_upper():
    u = tprism('Upper', cp([(565, 140), (1050, 140), (1050, 200), (565, 200)], 4), 20.0, top=8, bot=2, ends=4)
    parts = [mat(bevel(u, 0.8, 2), M['ol'])]
    parts.append(mat(bevel(box('gap', X(1000), X(500), -18, 18, Z(214), Z(198)), 0.4, 1), M['dk']))
    for sgn in (1, -1):
        parts.append(kplate([(575, 146), (1040, 146), (1040, 160), (575, 160)], sgn, 20.0, 1.6, M['dk'], ch=2))
        parts.append(kplate([(950, 150), (992, 150), (992, 180), (950, 180)], sgn, 20.0, 1.2, M['st'], ch=2))
        for x in (600, 760, 940):
            parts.append(kpin((x, 186), sgn, 20.0, 2.0, M['dk']))
    t = tprism('top', cp([(575, 132), (1045, 132), (1045, 142), (575, 142)], 2), 14.0, top=2, bot=0, ends=1)
    for k in range(22):
        cut(t, box('c', X(585 + 21 * k + 9), X(585 + 21 * k), -16, 16, Z(138), Z(126)))
    parts.append(mat(bevel(t, 0.4, 1), M['dk']))
    return join('Upper', parts)

def build_pipes():
    out = []
    for sgn, dy in ((1, 0), (-1, 0)):
        y = sgn * 22.0
        out.append(tube_path('p1', pp([(446, 208), (446, 186), (470, 172), (600, 170), (700, 168), (730, 152), (770, 152), (800, 170), (900, 172), (1000, 170), (1020, 160)], y), 4.6, M['cu'], 10))
    out.append(tube_path('p2', pp([(470, 178), (620, 182), (800, 180), (1000, 182)], 23.5), 3.4, M['cu'], 8))
    out.append(tube_path('u', pp([(930, 200), (930, 270), (940, 296), (968, 296), (976, 270), (976, 200)], 24.0), 4.2, M['st'], 10))
    out.append(tube_path('low', pp([(520, 330), (640, 336), (780, 334), (810, 340), (812, 368), (800, 376)], 14.0), 4.2, M['cu'], 10))
    out.append(tube_path('low2', pp([(520, 330), (640, 336), (780, 334)], -14.0), 4.2, M['cu'], 10))
    for x in (520, 700):
        for s in (1, -1):
            out.append(mat(bevel(box('clip', X(x + 10), X(x), *yy(s, 8, 20), Z(342), Z(324)), 0.4, 1), M['st']))
    for x in (600, 860):
        out.append(mat(bevel(box('wire', X(x + 6), X(x), -26, 26, Z(180), Z(162)), 0.3, 1), M['cu']))
    return join('Pipes', out)

def build_scope():
    SZ = Z(100)
    s = lathe('Scope', [(X(922), 0), (X(922), 26), (X(930), 29), (X(962), 29), (X(972), 20), (X(1040), 19), (X(1060), 23), (X(1088), 23), (X(1092), 20), (X(1092), 0)], 32, (0, SZ))
    cut(s, cyl('c', (0, SZ), 22, X(926), X(910), 'X', 32))
    parts = [mat(bevel(s, 0.6, 1), M['st'])]
    tur = lathe('tur', [(0, 0), (0, 9), (14, 9), (14, 0)], 20, (0, 0))
    tur.rotation_euler = (0, -pi / 2, 0); tur.location = (X(1010), 0, SZ + 16); bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); tur.select_set(True); bpy.context.view_layer.objects.active = tur
    bpy.ops.object.transform_apply(location=True, rotation=True)
    parts.append(mat(bevel(tur, 0.5, 1), M['st']))
    parts.append(mat(bevel(cyl('side', (X(1010), SZ), 8, 19, 30, 'Y', 20), 0.5, 1), M['st']))
    parts.append(mat(bevel(tprism('riser', cp([(965, 118), (1040, 118), (1048, 138), (958, 138)], 3), 14.0, top=2, bot=0, ends=2), 0.5, 1), M['dk']))
    for x in (970, 1030):
        parts.append(mat(bevel(box('ring', X(x + 12), X(x), -21, 21, Z(122), Z(112)), 0.5, 1), M['st']))
    return join('Scope', [p for p in parts if p])

# ------------------------------------------------------------------ rear block, stock, well, mag, grip, brace
def build_rear():
    r = tprism('RearBlock', cp([(1000, 170), (1112, 176), (1112, 300), (1000, 300)], 5), 22.0, top=8, bot=4, ends=5)
    pocket(r, [(1050, 228), (1104, 228), (1104, 246), (1050, 246)], 22.0, depth=4.0, ch=4)
    parts = [mat(bevel(r, 0.8, 2), M['st'])]
    for sgn in (1, -1):
        parts.extend(gear_badge(1086, 272, sgn, 22.1, 11.0, M['wh']))
        parts.append(kplate([(1070, 182), (1100, 182), (1100, 212), (1070, 212)], sgn, 22.0, 0.8, M['dk'], ch=2))
        for x, y in ((1010, 190), (1010, 290), (1104, 290)):
            parts.append(kpin((x, y), sgn, 22.0, 2.2, M['dk']))
    return join('RearBlock', parts)

def build_stock():
    parts = [rod((X(1108), 0, Z(192)), (X(1300), 0, Z(192)), 9.0, M['cu'], 16)]
    parts.append(rod((X(1108), 0, Z(258)), (X(1200), 0, Z(258)), 12.0, M['rust'], 16))
    parts.append(rod((X(1312), 0, Z(165)), (X(1312), 0, Z(214)), 5.0, M['cu'], 12))
    p = tprism('plate', cp([(1196, 200), (1308, 200), (1310, 340), (1250, 350), (1196, 340)], 6), 18.0, top=7, bot=5, ends=5)
    pocket(p, [(1214, 222), (1290, 222), (1290, 320), (1214, 320)], 18.0, depth=2.5, ch=6)
    parts.append(mat(bevel(p, 0.8, 2), M['st']))
    for sgn in (1, -1):
        parts.append(kplate([(1236, 236), (1252, 236), (1252, 300), (1236, 300)], sgn, 18.0, 2.4, M['dk'], ch=2))
        for x, y in ((1206, 210), (1298, 210), (1206, 330), (1298, 330)):
            parts.append(kpin((x, y), sgn, 18.0, 2.4, M['dk']))
    for k in range(8):
        parts.append(mat(bevel(box('cl', X(1196), X(1172), -11, 11, Z(300 + 6 * k + 3), Z(300 + 6 * k)), 0.4, 1), M['st']))
    parts.append(tube_path('loop', pp([(1244, 340), (1246, 372), (1270, 388), (1300, 380), (1312, 350), (1308, 330)], 0), 4.2, M['cu'], 10))
    return join('Stock', [x for x in parts if x])

def build_well():
    w = tprism('Well', cp([(812, 318), (1000, 318), (1000, 344), (980, 412), (812, 412)], 4), 19.0, top=1, bot=4, ends=4)
    parts = [mat(bevel(w, 0.8, 2), M['st'])]
    for sgn in (1, -1):
        parts.append(kplate([(870, 322), (930, 322), (930, 412), (870, 412)], sgn, 19.0, 1.4, M['rust'], ch=2))
        for k in range(7):
            parts.append(kplate([(940, 340 + 10 * k), (952, 340 + 10 * k), (952, 343 + 10 * k), (940, 343 + 10 * k)], sgn, 19.0, 0.5, M['wh'], ch=0.3))
        for x, y in ((826, 330), (826, 400)):
            parts.append(kpin((x, y), sgn, 19.0, 2.4, M['dk']))
    return join('Well', parts)

def build_mag():
    m = tprism('Mag', cp([(820, 408), (972, 408), (972, 520), (820, 520)], 6), 16.0, top=0, bot=6, ends=6)
    parts = [mat(bevel(m, 0.8, 2), M['st'])]
    cl = tprism('wrap', cp([(814, 418), (978, 418), (978, 512), (814, 512)], 8), 18.5, top=3, bot=6, ends=7)
    parts.append(mat(bevel(cl, 1.0, 2), M['cloth']))
    for y0 in (446, 490):
        parts.append(mat(bevel(tprism('strap', cp([(810, y0), (982, y0 - 4), (982, y0 + 6), (810, y0 + 10)], 1), 19.5, top=2, bot=2, ends=2), 0.4, 1), M['tape']))
    return join('Mag', parts)

def build_grip():
    g = tprism('Grip', smooth(PP([(1028, 300), (1082, 300), (1110, 360), (1142, 446), (1094, 456), (1062, 380)]), 2), 15.0, top=2, bot=6, ends=8)
    parts = [mat(bevel(g, 1.0, 2), M['tape'])]
    def fx(y):   # front / rear grip edge x at height y
        f = 1028 + (y - 300) * (34 / 80) if y < 380 else 1062 + (y - 380) * (32 / 76)
        r = 1082 + (y - 300) * (28 / 60) if y < 360 else 1110 + (y - 360) * (32 / 86)
        return f + 5, r - 5
    for sgn in (1, -1):
        for k in range(5):
            y0 = 318 + 26 * k; y1 = y0 + 13
            a0, b0 = fx(y0); a1, b1 = fx(y1)
            parts.append(kplate([(a0, y0), (b0, y0), (b1, y1), (a1, y1)], sgn, 15.0, 1.0, M['cloth'], ch=1))
    return join('Grip', parts)

def build_brace():
    out = [rod((X(965), 0, Z(500)), (X(1160), 0, Z(430)), 7.0, M['rust'], 8)]
    out.append(rod((X(1000), 0, Z(330)), (X(990), 0, Z(400)), 4.0, M['rust'], 8))
    out.append(mat(bevel(tprism('gb', cp([(1140, 418), (1168, 418), (1168, 440), (1140, 440)], 2), 12.0, top=2, bot=2, ends=2), 0.4, 1), M['rust']))
    return join('Brace', out)

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['Collar'] = build_collar(); O['Receiver'] = build_receiver(); O['Upper'] = build_upper(); O['Pipes'] = build_pipes(); O['Scope'] = build_scope(); log('upper')
    O['ScopeLens'] = mat(box('ScopeLens', X(930), X(928), -22, 22, Z(100) - 22, Z(100) + 22), M['glass'])
    O['RearBlock'] = build_rear(); O['Stock'] = build_stock(); O['Well'] = build_well(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Brace'] = build_brace(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(1000, 322), (1012, 322), (1018, 342), (1010, 360), (1002, 358), (1006, 342)]), 1), 'Y', -2.8, 2.8), 0.4, 2), M['st'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JUNK-SCRAPER-AR', 95), lambda u, v, s=sgn: (X(520) - s * u, s * (HR + 0.15), Z(250) + v)))
        d.append(place(text_mesh('JF SCRAP WORKS', 90), lambda u, v, s=sgn: (X(706) - s * u, s * (HR + 0.15), Z(300) + v)))
    for o in d: mat(o, M['wh'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(1088), 1), round(Z(100), 1))
    return finish(O, 'DaShootur', dict(Decals='Receiver', ScopeLens='Scope'), {'Trigger': P3(1004, 322), 'Mag': P3(896, 408)})

run(build_all, 'dsh')
