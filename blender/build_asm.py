# ASMODEUS - pressure-canister sniper rifle (Legendary Grade). Ref: Legendary Grade/Asmodeus ref.jpg (sheet is titled "Lucifer" but
# matches Asmodeus.jpg). Left profile crop 290,222,1560,422 (refs/leg/asm_grid.png). Muzzle px 8, bore y 92, 1247 px -> ~1250 mm.
# Identity: weathered teal paint with dark brush-stroke tiger stripes over rust-red metal; long flat teal muzzle shroud with a
# cradle hook underneath; castellated (crenellated) bare barrel; star insignias; UMFTE receiver with top rail; big pressure canister
# with a gauge and strap bands under the handguard; tall rust magwell block; teal-green boxy scope; thumbhole stock with a teal
# cheek pad, sling swivels. FX: scope lens + gauge face glow green, steam-coloured energy seam in the canister window.
import os
GID, ASSETS, GLB = 'asm', 'assets_leg_asm', 'asm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 92, 1.0
C0 = (-0.63, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 3.2, 0.0), C0), 'hero': (rel(1.4, 1.9, 0.5), C0),
         'q_front_hi': (rel(1.6, 1.4, 1.1), C0), 'q_rear_hi': (rel(-1.7, 1.3, 1.2), C0),
         'q_front_low': (rel(1.5, -1.6, -0.6), C0), 'q_rear_right': (rel(-1.5, -1.8, 0.5), C0),
         'front': (rel(3.2, 0.0, 0.0), C0), 'rear': (rel(-3.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 3.2), C0), 'under': (rel(0.0, 0.002, -3.2), C0)}
GROUPS = {'upper': ['Shroud', 'Barrel', 'Handguard', 'Receiver', 'Scope', 'Decals'], 'lower': ['Canister', 'Lower', 'Stock'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    shiny('asm', body='#8a3a2c', dark='#2c2a2a', trim='#a8aaae', seed=7200, rough=0.36)
    M['rust'] = M['body']
    M['teal'] = worn('asm_teal', '#4f7a78', '#3e6664', metal=0.75, rough=0.34, wear='#b6bcbc', wear_rough=0.16, edge=1.6, patch=0.6, scratch=0.7, dirt=0.6, rust=0.15, seed=7210)
    M['stripe'] = simple('asm_stripe', '#24302f', metal=0.4, rough=0.5)
    M['star'] = simple('asm_star', '#e8e6de', rough=0.5)
    M['rubs'] = worn('asm_stock', '#4a2e2a', '#3a2422', metal=0.6, rough=0.42, wear='#9a7a70', wear_rough=0.22, edge=1.2, patch=0.6, scratch=0.5, dirt=0.6, seed=7211)
    energy('grn', '#7cff7a', 7.0)
    M['decal'] = simple('asm_decal', '#d8d4c8', rough=0.6)

def stripes(sgn, y, x0, x1, ztop, zbot, n, seed):
    """dark brush-stroke tiger stripes as thin raised slivers on a teal side"""
    import random; R = random.Random(seed); out = []
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n + R.uniform(-8, 8); w = R.uniform(4, 7); sl = R.uniform(14, 26)
        out.append(kplate([(x, ztop + 2), (x + w, ztop + 2), (x + w + sl, zbot - 2), (x + sl, zbot - 2)], sgn, y, 0.4, M['stripe'], ch=0, bev=0.15))
    return out

def star(cx, cy, sgn, y, r, m):
    """six-point star insignia: three crossing bars + a ring of points"""
    out = []
    for a in (0, pi / 3, 2 * pi / 3):
        c, s_ = cos(a), sin(a); w = r * 0.09
        pts = [(cx + c * r - s_ * w, cy + s_ * r + c * w), (cx + c * r + s_ * w, cy + s_ * r - c * w), (cx - c * r + s_ * w, cy - s_ * r - c * w), (cx - c * r - s_ * w, cy - s_ * r + c * w)]
        out.append(kplate(pts, sgn, y, 0.4, m, ch=0, bev=0.12))
    return out

def build_shroud():
    sh = oloft('Shroud', [(X(8), Z(78), Z(90), 18.0, 4, 2), (X(30), Z(74), Z(94), 22.0, 6, 3), (X(150), Z(72), Z(96), 24.0, 7, 3), (X(190), Z(74), Z(98), 22.0, 6, 3)], crown=0.78)
    cut(sh, box('under', X(170), X(4), -18, 18, Z(110), Z(90)))          # open belly
    parts = [mat(bevel(sh, 0.5, 1), M['teal'])]
    hook = tprism('hook', cp([(40, 92), (110, 92), (112, 100), (60, 104), (52, 112), (40, 108)], 3), 18.0, top=2, bot=2, ends=2)
    through(hook, [(62, 96), (100, 96), (100, 100), (62, 101)], ch=1)
    parts.append(mat(bevel(hook, 0.4, 1), M['rust']))
    for sgn in (1, -1):
        parts += stripes(sgn, 23.4, 30, 170, 74, 96, 5, 11 + sgn)
        parts += star(150, 84, sgn, 23.6, 8, M['star'])
    col = lathe('col', [(X(186), 0), (X(186), 14), (X(190), 16), (X(232), 16), (X(236), 14), (X(236), 0)], 8, (0, 0))
    parts.append(mat(bevel(col, 0.6, 1), M['rust']))
    return join('Shroud', parts)

def build_barrel():
    b = lathe('Barrel', [(X(190), 0), (X(190), 9), (X(440), 9), (X(440), 0)], 12, (0, 0))
    b.rotation_euler.x = pi / 12; bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.context.view_layer.objects.active = b; bpy.ops.object.transform_apply(rotation=True)
    parts = [mat(bevel(b, 0.3, 1), M['teal'])]
    for x in (245, 280, 315, 347, 377, 405):                                                                 # crenellations
        parts.append(mat(bevel(box('cr', X(x + 14), X(x), -7, 7, Z(76), Z(85)), 1.6, 1), M['bare']))
    for x in (230, 300, 370):
        parts.append(mat(bevel(lathe('band', [(X(x), 0), (X(x), 10.5), (X(x + 8), 10.5), (X(x + 8), 0)], 8, (0, 0)), 0.4, 1), M['rust']))
    blk = tprism('blk', cp([(418, 70), (446, 70), (446, 112), (418, 112)], 4), 16.0, top=5, bot=4, ends=3)
    parts.append(mat(bevel(blk, 0.5, 1), M['rust']))
    parts.append(mat(bevel(tprism('lug', cp([(424, 62), (440, 62), (440, 70), (424, 70)], 2), 5.0, top=2, bot=0, ends=1), 0.3, 1), M['rust']))
    return join('Barrel', parts)

def build_handguard():
    h = oloft('Handguard', [(X(440), Z(66), Z(104), 22.0, 9, 4), (X(470), Z(62), Z(104), 25.0, 10, 4), (X(690), Z(62), Z(104), 25.0, 10, 4), (X(706), Z(64), Z(100), 23.0, 9, 4)], crown=0.76)
    for k in range(4):
        pocket(h, [(560 + 34 * k, 92), (584 + 34 * k, 92), (584 + 34 * k, 102), (560 + 34 * k, 102)], 25.0, depth=2.2, ch=2)
    parts = [mat(bevel(h, 0.5, 1), M['teal'])]
    tube = oloft('tube', [(X(440), Z(100), Z(130), 20.0, 6, 7), (X(830), Z(100), Z(130), 20.0, 6, 7)], crown=0.9)
    for k in range(10):
        cut(tube, box('g', X(470 + 34 * k + 4), X(470 + 34 * k), -24, 24, Z(132), Z(124)))
    parts.append(mat(bevel(tube, 0.5, 1), M['rust']))
    for sgn in (1, -1):
        parts += stripes(sgn, 25.4, 450, 690, 64, 102, 8, 21 + sgn)
        parts += star(500, 80, sgn, 25.6, 13, M['star'])
        parts.append(kplate([(600, 104), (700, 104), (700, 112), (600, 112)], sgn, 20.0, 2.0, M['gm'], ch=1))
        for x in (452, 690): parts.append(kpin((x, 96), sgn, 25.0, 2.0, M['bare']))
    sw = tprism('swivel', cp([(484, 124), (500, 124), (500, 142), (484, 142)], 3), 3.0, top=1, bot=1, ends=1)
    through(sw, [(488, 130), (496, 130), (496, 138), (488, 138)], ch=1)
    parts.append(mat(bevel(sw, 0.3, 1), M['bare']))
    return join('Handguard', parts)

def build_receiver():
    st = [(X(600), Z(60), Z(84), 22.0, 8, 2), (X(620), Z(56), Z(84), 24.0, 9, 2), (X(850), Z(56), Z(84), 24.0, 9, 2), (X(870), Z(62), Z(84), 22.0, 8, 2)]
    up = oloft('up', st, crown=0.75)
    parts = [mat(bevel(up, 0.5, 1), M['teal'])]
    low = oloft('Receiver', [(X(700), Z(70), Z(130), 26.0, 8, 8), (X(720), Z(66), Z(132), 28.0, 9, 9), (X(990), Z(66), Z(132), 28.0, 9, 9), (X(1010), Z(70), Z(124), 26.0, 8, 8)], crown=0.85)
    pocket(low, [(740, 90), (850, 90), (850, 122), (740, 122)], 28.0, depth=3.0, ch=4)
    for k in range(5): through(low, [(745 + 22 * k, 94), (760 + 22 * k, 94), (760 + 22 * k, 118), (745 + 22 * k, 118)], ch=2)
    parts.append(mat(bevel(low, 0.6, 1), M['rust']))
    rail = tprism('rail', cp([(560, 50), (860, 50), (860, 58), (560, 58)], 2), 11.0, top=3, bot=0, ends=2)
    for k in range(18): cut(rail, box('t', X(568 + 16 * k + 8), X(568 + 16 * k), -14, 14, Z(55), Z(48)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    for sgn in (1, -1):
        parts += stripes(sgn, 24.4, 610, 850, 58, 82, 7, 31 + sgn)
        parts += star(920, 84, sgn, 28.2, 13, M['star'])
        parts.append(kplate([(870, 96), (990, 96), (990, 112), (870, 112)], sgn, 28.0, 1.8, M['gm'], ch=2))
        parts.append(kplate([(870, 114), (960, 114), (960, 122), (870, 122)], sgn, 28.0, 1.2, M['decal'], ch=0, bev=0.2))
        for x, y in ((712, 76), (990, 76), (712, 126), (990, 126)): parts.append(kpin((x, y), sgn, 28.0, 2.0, M['bare']))
    return belt(join('Receiver', parts), Z(100), Z(104), 3.0)

def build_canister():
    c = lathe('Canister', [(X(560), 0), (X(560), 18), (X(568), 26), (X(580), 28), (X(780), 28), (X(792), 26), (X(800), 18), (X(806), 8), (X(806), 0)], 12, (0, Z(162)))
    c.rotation_euler.x = pi / 12; bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); c.select_set(True); bpy.context.view_layer.objects.active = c; bpy.ops.object.transform_apply(rotation=True)
    parts = [mat(bevel(c, 0.4, 1), M['rust'])]
    for x in (600, 700, 760):
        parts.append(mat(bevel(lathe('strap', [(X(x), 0), (X(x), 29.5), (X(x + 12), 29.5), (X(x + 12), 0)], 12, (0, Z(162))), 0.4, 1), M['bare']))
    for x in (620, 730):
        parts.append(mat(bevel(box('hang', X(x + 10), X(x), -6, 6, Z(132), Z(128)), 0.5, 1), M['gm']))
        parts.append(mat(bevel(box('hang', X(x + 10), X(x), -6, 6, Z(136), Z(128)), 0.5, 1), M['gm']))
    for k in range(6):
        parts.append(mat(lathe('rib', [(X(640 + 8 * k), 0), (X(640 + 8 * k), 28.6), (X(644 + 8 * k), 28.6), (X(644 + 8 * k), 0)], 12, (0, Z(162))), M['an']))
    g = cyl('gauge', P(560, 140), 13.0, -8, 8, 'Y', 20); parts.append(mat(bevel(g, 0.8, 2), M['bare']))
    parts.append(tube_path('pipe', [P3(560, 152), P3(552, 166), P3(560, 178)], 2.2, M['bare'], 6))
    for sgn in (1, -1):
        parts.append(kplate([(790, 148), (830, 148), (830, 166), (790, 166)], sgn, 22.0, 1.2, M['decal'], ch=1))
    return join('Canister', parts)

def build_mag():
    m = tprism('Mag', cp([(870, 128), (962, 128), (962, 196), (876, 196)], 5), 20.0, top=0, bot=6, ends=5)
    for k in range(3): pocket(m, [(884 + 24 * k, 140), (900 + 24 * k, 140), (900 + 24 * k, 186), (884 + 24 * k, 186)], 20.0, depth=2.6, ch=2)
    return belt(mat(bevel(m, 0.5, 1), M['rust']), Z(168), Z(172), 2.5)

def build_lower():
    G = [(960, 124), (1010, 124), (1012, 134), (990, 140), (982, 150), (964, 150), (958, 140)]
    g = tprism('Lower', cp(G, 3), 12.0, top=3, bot=3, ends=2)
    through(g, [(966, 128), (990, 128), (988, 140), (968, 146)], ch=2)
    return mat(bevel(g, 0.4, 1), M['gm'])

def build_stock():
    S = [(1000, 70), (1080, 70), (1200, 74), (1236, 70), (1256, 74), (1256, 190), (1236, 196), (1150, 196), (1080, 160), (1030, 140), (1000, 130)]
    s = tprism('Stock', cp(S, 10), 22.0, top=12, bot=9, ends=8)
    through(s, [(1048, 108), (1110, 104), (1150, 120), (1176, 160), (1150, 166), (1110, 150), (1060, 130)], ch=10)
    for k in range(5): pocket(s, [(1200 + 10 * k, 120), (1205 + 10 * k, 120), (1205 + 10 * k, 186), (1200 + 10 * k, 186)], 22.0, depth=2.4, ch=1)
    parts = [mat(bevel(s, 0.6, 1), M['rubs'])]
    pad = oloft('pad', [(X(1080), Z(68), Z(92), 22.0, 6, 2), (X(1100), Z(60), Z(94), 26.0, 12, 2), (X(1200), Z(58), Z(94), 26.0, 12, 2), (X(1212), Z(66), Z(92), 23.0, 8, 2)], crown=0.7)
    parts.append(mat(bevel(pad, 0.5, 1), M['teal']))
    butt = tprism('butt', cp([(1240, 70), (1262, 72), (1262, 192), (1240, 198)], 4), 26.0, top=8, bot=8, ends=4)
    parts.append(mat(bevel(butt, 0.5, 1), M['rust']))
    sw = tprism('sw', cp([(1186, 190), (1200, 190), (1202, 206), (1184, 206)], 3), 3.0, top=1, bot=1, ends=1)
    through(sw, [(1188, 196), (1198, 196), (1198, 202), (1188, 202)], ch=1)
    parts.append(mat(bevel(sw, 0.3, 1), M['bare']))
    for sgn in (1, -1):
        parts += stripes(sgn, 26.4, 1100, 1200, 62, 92, 4, 41 + sgn)
        parts.append(kplate([(1170, 120), (1230, 118), (1230, 128), (1170, 130)], sgn, 22.0, 1.0, M['decal'], ch=0, bev=0.2))
    return belt(join('Stock', parts), Z(150), Z(154), 2.5)

def build_scope():
    s = tprism('Scope', cp([(848, 10), (942, 8), (946, 14), (946, 46), (848, 48)], 6), 20.0, top=12, bot=6, ends=5)
    cut(s, cyl('lens', (0, Z(28)), 14.0, X(950), X(930), 'X', 20)); cut(s, cyl('ep', (0, Z(28)), 12.0, X(860), X(840), 'X', 20))
    parts = [mat(bevel(s, 0.6, 1), M['teal'])]
    hood = lathe('hood', [(X(940), 14), (X(940), 19), (X(952), 19), (X(952), 14)], 16, (0, Z(28)))
    parts.append(mat(bevel(hood, 0.4, 1), M['an']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('knob', P(900, 22), 6.0, *sorted((sgn * 20, sgn * 26)), 'Y', 12), 0.4, 1), M['bare']))
        parts.append(kplate([(856, 36), (930, 36), (930, 44), (856, 44)], sgn, 20.0, 1.6, M['an'], ch=1))
    mount = tprism('mount', cp([(868, 48), (924, 48), (920, 56), (872, 56)], 2), 13.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(mount, 0.3, 1), M['gm']))
    return join('Scope', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Barrel'] = build_barrel(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); log('upper')
    O['Canister'] = build_canister(); O['Mag'] = build_mag(); O['Lower'] = build_lower(); O['Stock'] = build_stock(); O['Scope'] = build_scope()
    O['GlowLens'] = mat(cyl('GlowLens', (0, Z(28)), 13.0, X(934) - 0.5, X(934) + 0.5, 'X', 20), M['grn'])
    O['GlowGauge'] = mat(cyl('GlowGauge', P(560, 140), 10.5, -8.6, 8.6, 'Y', 20), M['grn'])
    O['GlowSeam'] = join('GlowSeam', [mat(lathe('seam', [(X(x), 0), (X(x), 28.4), (X(x + 3), 28.4), (X(x + 3), 0)], 12, (0, Z(162))), M['grn']) for x in (590, 690, 750)])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(28)), 1.2, X(930) - 1.0, X(930) + 1.0, 'X', 12), M['dot'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(972, 124), (980, 124), (982, 138), (976, 146), (972, 144), (974, 134)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('UMFTE', 46), lambda u, v, s=sgn: ((X(760) if s > 0 else X(806)) - s * u, s * 24.8, Z(64) + v)))
        d.append(place(text_mesh('ASMODEUS  //  1500 PSI', 120), lambda u, v, s=sgn: ((X(600) if s > 0 else X(720)) - s * u, s * 20.4, Z(108) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Asmodeus', dict(Decals='Handguard', GlowLens='Scope', OpticDot='Scope', GlowGauge='Canister', GlowSeam='Canister'),
                  {'Trigger': P3(974, 124), 'Mag': P3(916, 128)})

run(build_all, 'asm')
