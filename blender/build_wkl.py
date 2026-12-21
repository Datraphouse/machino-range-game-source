# WICKED LAUNCHER recoilless shoulder launcher (Uncommon Grade). Ref: Uncommon Grade/Wicked Launcher.jpg (rear-left 3/4, venturi
# toward the camera; sheared y' = y - 0.11 x, columns stretched about y 290 by 1.0 -> 1.35 over x/1000 -> refs/uncommon/wkl_grid.png).
# Muzzle px 75, bore y 292, 1255 px -> 940 mm.
# Identity: octagonal olive front cage with windows over a grey inner tube and stipple pads; collar ring with a gear badge; grey
# angular armour hood over an open cable bay (black braided + red lines); olive rear tube; big flared venturi with radial vanes;
# top rail with a boxy range-finder optic (twin hex lenses, green screen at the rear); slanted front grip; olive lower frame with a
# trigger loop and a triangular hand hole; deployed bipod under the cage. Original marks: gear badges, "RL-JF-60034 // SN 114389".
import os
GID, ASSETS, GLB = 'wkl', 'assets_uc_wkl', 'wkl.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 75, 292, 0.75
C0 = (-0.47, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.7, 0.0), C0), 'hero': (rel(-1.5, 1.6, 0.45), C0),
         'q_front_hi': (rel(1.45, 1.3, 1.0), C0), 'q_rear_hi': (rel(-1.5, 1.2, 1.1), C0),
         'q_front_low': (rel(1.4, -1.5, -0.6), C0), 'q_rear_right': (rel(-1.4, -1.7, 0.45), C0),
         'front': (rel(2.9, 0.0, 0.0), C0), 'rear': (rel(-2.9, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.9), C0), 'under': (rel(0.0, 0.002, -2.9), C0)}
GROUPS = {'upper': ['Cage', 'Collar', 'Hood', 'Rail', 'Optic', 'Decals'], 'lower': ['Core', 'Cables', 'Belly', 'Rear', 'Venturi', 'Lower', 'Grip', 'Bipod'],
          'attach': ['Trigger', 'Glow']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(100)
RT = 75.0                       # tube radius
FL = RT * cos(pi / 8)           # flat-side half width of the octagonal parts

def materials():
    base_materials()
    M['ol'] = worn('wkl_ol', '#5a5d44', '#51543d', metal=0.3, rough=0.52, wear='#b8b8a6', wear_rough=0.3, edge=1.6, patch=0.6, scratch=0.9, dirt=0.6, seed=3601)
    M['sl'] = worn('wkl_sl', '#6a7276', '#61686c', metal=0.45, rough=0.44, wear='#c2c8cc', wear_rough=0.28, edge=1.6, patch=0.5, scratch=0.9, dirt=0.5, seed=3603)
    M['gm'] = worn('wkl_gm', '#4c4e50', '#424446', metal=1.0, rough=0.4, wear='#b0b2b4', wear_rough=0.22, edge=1.4, patch=0.5, scratch=0.7, dirt=0.6, seed=3605)
    M['dk'] = worn('wkl_dk', '#2b2d2f', '#25272a', metal=0.5, rough=0.55, wear='#74787c', wear_rough=0.4, edge=1.0, patch=0.3, scratch=0.4, dirt=0.6, seed=3607)
    M['pol'] = worn('wkl_pol', '#2e3032', metal=0.0, rough=0.65, wear='#5e6266', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=3609)
    M['stip'] = worn('wkl_stip', '#232527', metal=0.0, rough=0.88, wear='#55595d', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=3611)
    M['inner'] = worn('wkl_in', '#8a8e90', '#7e8284', metal=0.9, rough=0.35, wear='#c8cacc', wear_rough=0.2, edge=0.8, patch=0.3, scratch=0.5, dirt=0.4, seed=3613)
    M['redc'] = worn('wkl_redc', '#9a2e26', metal=0.0, rough=0.5, wear='#c86a5e', wear_metal=0.0, wear_rough=0.45, edge=0.6, patch=0.2, scratch=0.3, dirt=0.3, seed=3615)
    M['scr'] = simple('wkl_screen', '#30ff60', 0.3, emit='#20ff50')
    M['scr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.5
    M['wh'] = simple('wkl_white', '#e0e2e2', 0.5)

def rod(p0, p1, r, m, seg=10):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

def octa(name, prof, m=None):
    o = lathe(name, prof, 8, (0, 0))
    o.rotation_euler = (pi / 8, 0, 0); bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(rotation=True)
    return o

# ------------------------------------------------------------------ front cage, collar
def build_cage():
    c = octa('Cage', [(X(84), 0), (X(84), RT - 6), (X(96), RT), (X(334), RT), (X(334), 0)])
    cut(c, cyl('c', (0, 0), RT - 12, X(345), X(70), 'X', 40))
    cut(c, box('c', X(318), X(176), -90, 90, Z(262), Z(206)))                      # long upper windows
    cut(c, box('c', X(160), X(112), -90, 90, Z(338), Z(246)))                      # front side windows
    cut(c, box('c', X(318), X(176), -90, 90, Z(378), Z(338)))                      # lower windows
    parts = [mat(bevel(c, 1.0, 2), M['ol'])]
    parts.append(mat(lathe('rim', [(X(75), 46), (X(75), RT + 3), (X(98), RT + 3), (X(98), 46)], 40, (0, 0)), M['gm']))
    parts.append(mat(lathe('inner', [(X(90), 0), (X(90), RT - 14), (X(340), RT - 14), (X(340), 0)], 40, (0, 0)), M['inner']))
    cut(parts[-1], cyl('c', (0, 0), 42, X(345), X(80), 'X', 32))
    parts.append(mat(lathe('band', [(X(165), RT), (X(165), RT + 2.5), (X(172), RT + 2.5), (X(172), RT)], 8, (0, 0)), M['gm']))
    for sgn in (1, -1):
        for x0 in (178, 238):
            parts.append(mat(bevel(_flat_prism('pad', cp([(x0, 276), (x0 + 50, 276), (x0 + 50, 326), (x0, 326)], 4), 'Y', *yy(sgn, FL - 1, FL + 3.5)), 0.6, 2), M['stip']))
        parts.append(mat(bevel(_flat_prism('tab', cp([(292, 280), (304, 280), (304, 324), (292, 324)], 2), 'Y', *yy(sgn, FL - 1, FL + 5)), 0.5, 1), M['gm']))
        for x, y in ((120, 360), (300, 360)):
            parts.append(kpin((x, y), sgn, FL - 12, 3.0, M['steel']))
    return join('Cage', parts)

def build_collar():
    c = octa('Collar', [(X(334), 0), (X(334), 80), (X(340), 86), (X(440), 86), (X(446), 80), (X(446), 0)])
    parts = [mat(bevel(c, 1.0, 2), M['sl'])]
    parts.append(mat(octa('cb', [(X(372), 0), (X(372), 88), (X(420), 88), (X(420), 0)]), M['ol']))
    for sgn in (1, -1):
        parts.extend(gear_badge(396, 305, sgn, 88 * cos(pi / 8) + 0.1, 17.0, M['wh']))
    return join('Collar', parts)

# ------------------------------------------------------------------ hood, core, cables, belly, rear tube, venturi
HOOD = [(430, 222), (468, 172), (820, 166), (840, 155), (1045, 155), (1045, 252), (990, 262), (842, 246), (800, 278), (610, 284), (470, 284), (446, 266)]
def build_hood():
    h = tprism('Hood', cp(HOOD, 8), 82.0, top=38, bot=6, ends=8)
    cut(h, cyl('c', (0, 0), 68, X(1060), X(420), 'X', 40))
    parts = [mat(bevel(h, 1.2, 2), M['sl'])]
    for sgn in (1, -1):
        parts.append(kplate([(480, 215), (560, 198), (700, 198), (740, 226), (800, 232), (800, 246), (720, 246), (690, 216), (560, 216), (490, 236)], sgn, 82.0, 2.6, M['sl'], ch=3))
        parts.append(kplate([(850, 200), (1030, 196), (1030, 228), (990, 240), (860, 226)], sgn, 82.0, 2.6, M['dk'], ch=4))
        kgroove(h, [(470, 260), (790, 260)], sgn, 82.0, 1.8, 1.2)
        for x, y in ((470, 250), (790, 250), (1030, 240)):
            parts.append(kpin((x, y), sgn, 82.0, 3.0, M['steel']))
    return join('Hood', parts)

def build_core():
    c = lathe('Core', [(X(440), 0), (X(440), 42), (X(842), 42), (X(842), 0)], 32, (0, 0))
    parts = [mat(c, M['dk'])]
    for x in (470, 560, 700, 820):
        parts.append(mat(lathe('cl', [(X(x), 0), (X(x), 52), (X(x + 14), 52), (X(x + 14), 0)], 32, (0, 0)), M['gm']))
    return join('Core', parts)

def build_cables():
    out = []
    for sgn in (1, -1):
        for k, (zy, r, m) in enumerate(((300, 6.5, M['dk']), (318, 7.5, M['dk']), (336, 6.5, M['dk']), (292, 3.2, M['redc']), (346, 5.0, M['dk']))):
            ys = sgn * (54 + 6 * (k % 3))
            pts = [(X(470), ys, Z(zy)), (X(560), ys + sgn * 6, Z(zy + 4 * (-1) ** k)), (X(660), ys + sgn * 4, Z(zy - 6 * (-1) ** k)), (X(760), ys + sgn * 6, Z(zy + 3)), (X(835), ys, Z(zy))]
            out.append(tube_path('cab', pts, r, m, 10))
        for x in (520, 610, 720):
            out.append(mat(bevel(box('clip', X(x + 10), X(x), *yy(sgn, 44, 66), Z(352), Z(288)), 0.6, 1), M['gm']))
    return join('Cables', out)

def build_belly():
    b = tprism('Belly', cp([(440, 338), (842, 338), (842, 402), (440, 402)], 6), 72.0, top=4, bot=26, ends=6)
    cut(b, cyl('c', (0, 0), 44, X(850), X(430), 'X', 32))
    return mat(bevel(b, 1.0, 2), M['ol'])

def build_rear():
    r = lathe('Rear', [(X(836), 0), (X(836), RT + 2), (X(1004), RT + 2), (X(1010), RT - 2), (X(1010), 0)], 48, (0, 0))
    parts = [mat(bevel(r, 0.8, 2), M['ol'])]
    for x in (850, 990):
        parts.append(mat(lathe('rg', [(X(x), 0), (X(x), RT + 4.5), (X(x + 10), RT + 4.5), (X(x + 10), 0)], 48, (0, 0)), M['gm']))
    for sgn in (1, -1):
        parts.extend(gear_badge(910, 300, sgn, RT + 2.2, 15.0, M['wh']))
    return join('Rear', parts)

def build_venturi():
    # collar + thin inner cone + an open cage of outer ribs to a rim ring; radial vanes tie the cone to the ribs
    parts = [mat(bevel(lathe('Venturi', [(X(998), 0), (X(998), 76), (X(1004), 79), (X(1060), 81), (X(1066), 77), (X(1066), 0)], 48, (0, 0)), 0.8, 2), M['gm'])]
    cut(parts[0], cyl('c', (0, 0), 46, X(1080), X(990), 'X', 40))
    cone = lathe('cone', [(X(1060), 0), (X(1060), 50), (X(1110), 54), (X(1260), 66), (X(1260), 0)], 40, (0, 0))
    cut(cone, lathe('c', [(X(1050), 0), (X(1050), 44), (X(1110), 49), (X(1270), 62), (X(1270), 0)], 40, (0, 0)))
    parts.append(mat(cone, M['dk']))
    parts.append(mat(lathe('mesh', [(X(1150), 0), (X(1150), 50), (X(1156), 50), (X(1156), 0)], 32, (0, 0)), M['stip']))
    for k in range(18):
        a = 2 * pi * k / 18; d = Vector((0, cos(a), sin(a)))
        pts = [(X(1060), d.y * 80, d.z * 80), (X(1140), d.y * 82, d.z * 82), (X(1240), d.y * 90, d.z * 90), (X(1318), d.y * 99, d.z * 99)]
        parts.append(tube_path('rib', pts, 5.5, M['gm'], 6))
        a2 = a + pi / 18; d2 = Vector((0, cos(a2), sin(a2)))
        parts.append(rod((X(1130), d2.y * 54, d2.z * 54), (X(1300), d2.y * 93, d2.z * 93), 3.4, M['gm'], 6))
    rim = lathe('rim', [(X(1312), 0), (X(1312), 104), (X(1336), 104), (X(1336), 0)], 48, (0, 0))
    cut(rim, cyl('c', (0, 0), 94, X(1345), X(1300), 'X', 48))
    parts.append(mat(bevel(rim, 1.0, 2), M['gm']))
    return join('Venturi', parts)

# ------------------------------------------------------------------ rail, optic
def build_rail():
    r = tprism('Rail', cp([(160, 156), (832, 156), (832, 176), (160, 176)], 2), 13.0, top=3, bot=0, ends=2)
    for k in range(33):
        cut(r, box('c', X(172 + 20 * k + 9), X(172 + 20 * k), -15, 15, Z(166), Z(150)))
    parts = [mat(bevel(r, 0.5, 1), M['dk'])]
    for x in (170, 330, 470):
        parts.append(mat(bevel(box('post', X(x + 24), X(x), -10, 10, Z(200), Z(174)), 0.6, 1), M['gm']))
    return join('Rail', parts)

def build_optic():
    o = tprism('Optic', cp([(505, 64), (800, 62), (816, 80), (816, 140), (800, 150), (510, 150), (505, 136)], 6), 36.0, top=9, bot=4, ends=8)
    pocket(o, [(548, 72), (622, 72), (622, 108), (548, 108)], 36.0, depth=4.0, ch=6)
    cut(o, box('c', X(830), X(808), -26, 26, Z(140), Z(72)))
    parts = [mat(bevel(o, 0.8, 2), M['ol'])]
    for sgn in (1, -1):
        for cx in (566, 600):
            hexp = _flat_prism('hx', [(X(cx) + 11 * cos(pi / 3 * q), Z(90) + 11 * sin(pi / 3 * q)) for q in range(6)], 'Y', *yy(sgn, 31.5, 33.5))
            parts.append(mat(hexp, M['glass']))
        lens = cyl('lens', P(668, 126), 10, *yy(sgn, 34, 38.5), 'Y', 24)
        parts.append(mat(bevel(lens, 0.5, 1), M['dk']))
        parts.append(mat(cyl('lg', P(668, 126), 7, *yy(sgn, 38, 38.8), 'Y', 24), M['glass']))
        parts.append(kplate([(640, 70), (720, 70), (720, 110), (640, 110)], sgn, 36.0, 1.4, M['sl'], ch=4))
    parts.append(mat(bevel(tprism('mount', cp([(575, 148), (700, 148), (700, 158), (575, 158)], 2), 24.0, top=2, bot=0, ends=1), 0.5, 1), M['dk']))
    return join('Optic', [p for p in parts if p])

# ------------------------------------------------------------------ lower frame, grip, bipod
LOWER = [(470, 396), (1000, 396), (1000, 420), (700, 576), (605, 576), (598, 548), (482, 470)]
def build_lower():
    l = tprism('Lower', cp(LOWER, 8), 22.0, top=3, bot=8, ends=8)
    through(l, [(612, 450), (710, 450), (618, 538)], ch=6)
    cut(l, cyl('c', P(525, 424), 16, -40, 40, 'Y', 28))
    parts = [mat(bevel(l, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(760, 420), (990, 420), (990, 432), (790, 540), (760, 540)], sgn, 22.0, 2.4, M['sl'], ch=5))
        for k in range(4):
            parts.append(kplate([(604 - 2 * k, 470 + 18 * k), (612 - 2 * k, 470 + 18 * k), (612 - 2 * k, 482 + 18 * k), (604 - 2 * k, 482 + 18 * k)], sgn, 22.0, 1.2, M['stip'], ch=1))
        for x, y in ((780, 410), (940, 410)):
            parts.append(kpin((x, y), sgn, 22.0, 2.6, M['steel']))
    return join('Lower', parts)

def build_grip():
    g = tprism('Grip', smooth(PP([(370, 400), (462, 400), (466, 470), (468, 538), (412, 544), (398, 470)]), 2), 15.0, top=3, bot=5, ends=7)
    parts = [mat(bevel(g, 1.0, 2), M['pol'])]
    for sgn in (1, -1):
        for k in range(5):
            kgroove(g, [(405 + 3 * k, 420 + 22 * k), (455, 420 + 22 * k)], sgn, 15.0, 2.0, 1.0)
    parts.append(mat(bevel(tprism('clamp', cp([(360, 386), (470, 386), (470, 404), (360, 404)], 3), 20.0, top=2, bot=2, ends=3), 0.6, 1), M['gm']))
    return join('Grip', parts)

def build_bipod():
    parts = [mat(bevel(tprism('mount', cp([(172, 372), (272, 372), (272, 420), (172, 420)], 5), 26.0, top=2, bot=4, ends=4), 0.8, 2), M['gm'])]
    for sgn, (top, bot) in ((1, ((210, 415), (100, 630))), (-1, ((250, 415), (280, 600)))):
        a = Vector((X(top[0]), sgn * 18, Z(top[1]))); b = Vector((X(bot[0]), sgn * 120, Z(bot[1])))
        m = a.lerp(b, 0.55)
        parts.append(rod(a, m, 7.0, M['gm'], 12))
        parts.append(rod(m, b, 5.0, M['steel'], 12))
        parts.append(rod(a.lerp(b, 0.25), a.lerp(b, 0.45), 9.0, M['dk'], 12))
        foot = cyl('foot', (b.y, b.z - 4), 12, b.x - 10, b.x + 10, 'X', 20)
        parts.append(mat(bevel(foot, 1.0, 1), M['pol']))
    return join('Bipod', parts)

def build_all():
    materials()
    O = {}
    O['Cage'] = build_cage(); O['Collar'] = build_collar(); O['Hood'] = build_hood(); O['Rail'] = build_rail(); O['Optic'] = build_optic(); log('upper')
    O['Core'] = build_core(); O['Cables'] = build_cables(); O['Belly'] = build_belly(); O['Rear'] = build_rear(); O['Venturi'] = build_venturi(); log('tube')
    O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Bipod'] = build_bipod(); log('lower')
    O['Glow'] = join('Glow', [mat(box('scr', X(816), X(812), -20, 20, Z(132), Z(80)), M['scr'])])
    O['OpticLens'] = mat(box('OpticLens', X(812), X(810), -24, 24, Z(138), Z(74)), M['glass'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(522, 412), (532, 412), (536, 428), (530, 440), (524, 438), (526, 426)]), 1), 'Y', -3.0, 3.0), 0.4, 2), M['gm'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('RL-JF-60034 // SN 114389', 70), lambda u, v, s=sgn: (X(525) - s * u, s * 84.75, Z(270) + v)))
        d.append(place(text_mesh('WICKED LAUNCHER', 40), lambda u, v, s=sgn: (X(530) - s * u, s * 38.6, Z(140) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(812), 1), round(OZ, 1))
    return finish(O, 'WickedLauncher', dict(Decals='Hood', OpticLens='Optic', Glow='Optic'), {'Trigger': P3(526, 412)})

run(build_all, 'wkl')
