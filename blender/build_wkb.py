# WICKED BUSTER over-under hand cannon (Uncommon Grade). Ref: Uncommon Grade/Wicked Buster.jpg (front-left 3/4; columns squashed about
# y 420 by 1.28 -> 1.0 over x/900, then sheared y' = y + 0.026 x -> refs/uncommon/wkb_grid.png). Main bore px (40, 310), 1083 px -> 380 mm.
# Identity: olive slide with a dark steel nose block, a recessed side window of diagonal slats and top vent slots; dark frame rail;
# octagonal drum cylinder with glowing LED cell windows; olive mid block with hex panel and a dark stepped clamp; twin cables;
# underslung energy tube with a slotted steel sleeve over blue coils and a second bore in a ribbed dark shroud; red polymer fore block
# and pistol grip with black stipple panels; round trigger guard; spur hammer; red-dot optic on a rail. Original marks (eagle replaced):
# gear badges, "SER 4471906", "WICKED BUSTER // JF-WKB-9".
import os
GID, ASSETS, GLB = 'wkb', 'assets_uc_wkb', 'wkb.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 40, 310, 0.35
C0 = (-0.19, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.15, 0.0), C0), 'hero': (rel(0.72, 0.9, 0.26), C0),
         'q_front_hi': (rel(0.8, 0.7, 0.56), C0), 'q_rear_hi': (rel(-0.82, 0.66, 0.62), C0),
         'q_front_low': (rel(0.76, -0.82, -0.33), C0), 'q_rear_right': (rel(-0.76, -0.92, 0.26), C0),
         'front': (rel(1.3, 0.0, 0.0), C0), 'rear': (rel(-1.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 1.3), C0), 'under': (rel(0.0, 0.002, -1.3), C0)}
GROUPS = {'upper': ['Nose', 'Slide', 'Frame', 'Optic', 'Hammer', 'Decals'], 'lower': ['Mid', 'Mech', 'Tube', 'Shroud', 'Fore', 'Grip', 'Guard', 'Cables'],
          'attach': ['Cylinder', 'Trigger', 'Glow']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(128)
TZ = Z(530)      # energy tube axis
SZ = Z(624)      # second bore axis
CZ = Z(316)      # drum axis

def materials():
    base_materials()
    M['ol'] = worn('wkb_ol', '#5f6247', '#565a40', metal=0.3, rough=0.5, wear='#bdbcaa', wear_rough=0.3, edge=1.6, patch=0.6, scratch=0.9, dirt=0.5, seed=3501)
    M['gm'] = worn('wkb_gm', '#5c5e60', '#505254', metal=1.0, rough=0.38, wear='#b4b6b8', wear_rough=0.2, edge=1.5, patch=0.5, scratch=0.8, dirt=0.6, seed=3503)
    M['dk'] = worn('wkb_dk', '#2c2e30', '#26282a', metal=0.6, rough=0.5, wear='#7c8084', wear_rough=0.35, edge=1.2, patch=0.3, scratch=0.5, dirt=0.6, seed=3505)
    M['red'] = worn('wkb_red', '#a3564a', '#934b40', metal=0.0, rough=0.6, wear='#d8c6bc', wear_metal=0.0, wear_rough=0.5, edge=1.6, patch=0.6, scratch=0.7, dirt=0.5, seed=3507)
    M['stip'] = worn('wkb_stip', '#232527', metal=0.0, rough=0.88, wear='#55595d', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=3509)
    M['blue'] = simple('wkb_blue', '#2050ff', 0.3, emit='#1a48ff')
    M['cell'] = simple('wkb_cell', '#ffe0ea', 0.3, emit='#ffc8dc')
    M['cellb'] = simple('wkb_cellb', '#c8e0ff', 0.3, emit='#a8c8ff')
    for k in ('blue', 'cell', 'cellb'): M[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0
    M['wh'] = simple('wkb_white', '#e0e2e2', 0.5)

def xform(o, rot_x=0.0, loc=(0, 0, 0)):
    o.rotation_euler = (rot_x, 0, 0); o.location = loc
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return o

# ------------------------------------------------------------------ slide, nose, frame, optic, hammer
def build_nose():
    n = tprism('Nose', cp([(40, 207), (125, 205), (125, 345), (40, 345)], 4), 18.0, top=6, bot=3, ends=4)
    cut(n, cyl('c', (0, 0), 6.5, X(132), X(30), 'X', 28))
    parts = [mat(bevel(n, 0.8, 2), M['gm'])]
    parts.append(mat(lathe('ring', [(X(36), 6.5), (X(36), 9.5), (X(44), 9.5), (X(44), 6.5)], 28, (0, 0)), M['dk']))
    for sgn in (1, -1):
        kgroove(n, [(110, 215), (110, 335)], sgn, 18.0, 1.4, 1.0)
        parts.append(kpin((60, 325), sgn, 18.0, 2.0, M['steel']))
    return join('Nose', parts)

def build_slide():
    s = tprism('Slide', cp([(120, 205), (812, 203), (812, 322), (480, 322), (460, 304), (120, 304)], 4), 17.0, top=8, bot=2, ends=3)
    pocket(s, [(160, 248), (470, 248), (490, 300), (180, 300)], 17.0, depth=4.0, ch=6)
    for k in range(7):
        cut(s, box('c', X(290 + 24 * k + 12), X(290 + 24 * k), -9, 9, Z(214), Z(195)))
    parts = [mat(bevel(s, 0.8, 2), M['ol'])]
    for sgn in (1, -1):
        for k in range(6):
            x0 = 180 + 48 * k
            parts.append(kplate([(x0, 296), (x0 + 14, 296), (x0 + 50, 252), (x0 + 36, 252)], sgn, 13.0, 3.2, M['gm'], ch=1.0))
        parts.append(kplate([(500, 262), (812, 258), (812, 318), (520, 318)], sgn, 17.0, 1.2, M['ol'], ch=5))
        for x, y in ((740, 268), (764, 268), (740, 290), (764, 290)):
            parts.append(mat(bevel(cyl('dh', P(x, y), 3.0, *yy(sgn, 15.5, 18.4), 'Y', 14), 0.3, 1), M['dk']))
        for x, y in ((250, 232), (430, 232), (790, 222)):
            parts.append(kpin((x, y), sgn, 17.0, 1.8, M['steel']))
    return join('Slide', parts)

def build_frame():
    f = tprism('Frame', cp([(120, 302), (812, 302), (812, 222), (800, 203), (985, 203), (1000, 218), (1000, 300), (972, 345), (960, 440), (790, 446), (790, 345), (120, 345)], 4), 14.5, top=5, bot=3, ends=3)
    pocket(f, [(830, 410), (950, 410), (950, 438), (830, 438)], 14.5, depth=2.5, ch=4)
    parts = [mat(bevel(f, 0.8, 2), M['gm'])]
    for sgn in (1, -1):
        kgroove(f, [(140, 324), (780, 324)], sgn, 14.5, 1.4, 0.8)
        for x in (300, 600):
            parts.append(kpin((x, 334), sgn, 14.5, 1.8, M['steel']))
        parts.append(kpin((980, 230), sgn, 14.5, 2.2, M['steel']))
    # rail on top strap
    r = tprism('rail', cp([(712, 180), (962, 180), (962, 204), (712, 204)], 2), 11.0, top=2, bot=0, ends=1.5)
    for k in range(10):
        cut(r, box('c', X(722 + 24 * k + 10), X(722 + 24 * k), -13, 13, Z(192), Z(176)))
    parts.append(mat(bevel(r, 0.4, 1), M['dk']))
    return join('Frame', parts)

def build_optic():
    o = tprism('Optic', cp([(782, 180), (790, 100), (808, 84), (880, 84), (892, 100), (892, 150), (958, 150), (958, 180)], 3), 13.0, top=4, bot=0, ends=3)
    cut(o, box('c', X(900), X(770), -10, 10, OZ - 11, OZ + 11))
    parts = [mat(bevel(o, 0.6, 1), M['dk'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('ad', P(920, 165), 3.4, *yy(sgn, 13, 16), 'Y', 14), 0.3, 1), M['gm']))
        parts.append(kplate([(880, 158), (930, 158), (930, 172), (880, 172)], sgn, 13.0, 1.4, M['gm'], ch=1))
    return join('Optic', parts)

def build_hammer():
    h = tprism('Hammer', smooth(PP([(978, 262), (1000, 248), (1030, 262), (1024, 276), (1004, 300), (982, 304)]), 1), 4.5, top=1.5, bot=1, ends=1)
    return mat(bevel(h, 0.5, 2), M['dk'])

# ------------------------------------------------------------------ drum cylinder with LED cell windows
def build_cyl():
    R = 29.0
    c = lathe('Cylinder', [(X(816), 0), (X(816), R - 3), (X(822), R), (X(958), R), (X(964), R - 3), (X(964), 0)], 8, (0, CZ))
    xform(c, pi / 8)          # flat face toward the viewer side
    wins = []
    for k in range(8):
        w = box('w', X(938), X(842), -6.5, 6.5, R - 3.0, R + 4)
        wins.append(xform(w, 2 * pi * k / 8, (0, 0, 0)))
        bpy.context.view_layer.update()
    for w in wins:
        w.location = (0, 0, CZ); bpy.ops.object.select_all(action='DESELECT'); w.select_set(True); bpy.context.view_layer.objects.active = w
        bpy.ops.object.transform_apply(location=True)
    cut(c, *wins)
    parts = [mat(bevel(c, 0.6, 1), M['gm'])]
    parts.append(mat(lathe('axle', [(X(808), 0), (X(808), 8), (X(972), 8), (X(972), 0)], 20, (0, CZ)), M['steel']))
    return join('Cylinder', parts)

def build_cells():
    R = 29.0; out = []
    for k in range(8):
        for j in range(5):
            m = M['cell'] if j % 2 == 0 else M['cellb']
            b = box('cl', X(848 + 18 * j + 13), X(848 + 18 * j), -5.5, 5.5, R - 2.6, R - 1.8)
            xform(b, 2 * pi * k / 8, (0, 0, 0))
            b.location = (0, 0, CZ); bpy.context.view_layer.update()
            bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.context.view_layer.objects.active = b
            bpy.ops.object.transform_apply(location=True)
            out.append(mat(b, m))
    return out

# ------------------------------------------------------------------ mid block, mech, cables
def build_mid():
    m = tprism('Mid', cp([(60, 353), (500, 353), (500, 467), (60, 467)], 5), 15.0, top=5, bot=4, ends=4)
    pocket(m, [(200, 410), (340, 410), (330, 462), (200, 462)], 15.0, depth=2.5, ch=4)
    parts = [mat(bevel(m, 0.8, 2), M['ol'])]
    parts.append(mat(bevel(tprism('face', cp([(56, 351), (78, 351), (78, 469), (56, 469)], 3), 16.0, top=3, bot=3, ends=2), 0.6, 2), M['gm']))
    for sgn in (1, -1):
        for x, y in ((66, 366), (66, 455)):
            parts.append(kpin((x, y), sgn, 16.0, 2.0, M['steel']))
        for i in range(5):
            for j in range(3):
                cx, cy = 212 + 24 * i + (12 if j % 2 else 0), 420 + 14 * j
                hexp = _flat_prism('hx', [(X(cx) + 4.0 * cos(pi / 3 * q), Z(cy) + 4.0 * sin(pi / 3 * q)) for q in range(6)], 'Y', *yy(sgn, 12.2, 13.0))
                parts.append(mat(hexp, M['dk']))
        parts.append(kplate([(290, 425), (350, 425), (370, 400), (560, 400), (580, 380), (640, 380), (640, 470), (290, 470)], sgn, 15.0, 3.0, M['gm'], ch=3))
        parts.append(kplate([(300, 438), (340, 438), (340, 466), (300, 466)], sgn, 18.0, 1.2, M['dk'], ch=2))
        for x in (400, 610):
            parts.append(kpin((x, 455), sgn, 18.0, 2.0, M['steel']))
    return join('Mid', parts)

def build_mech():
    m = tprism('Mech', cp([(490, 340), (800, 340), (800, 470), (490, 470)], 4), 12.5, top=3, bot=3, ends=3)
    parts = [mat(bevel(m, 0.6, 2), M['dk'])]
    for sgn in (1, -1):
        parts.append(kplate([(700, 352), (760, 352), (760, 450), (700, 450)], sgn, 12.5, 2.4, M['gm'], ch=3))
        for k in range(4):
            kgroove(m, [(715 + 9 * k, 440), (715 + 9 * k, 462)], sgn, 12.5, 1.0, 0.8)
    return join('Mech', parts)

def build_cables():
    out = []
    for sgn, dy in ((1, 0), (1, 5)):
        pts = [P3(560 + dy, 352), P3(575 + dy, 372), P3(600 + dy, 392), P3(618 + dy, 420), P3(624 + dy, 450), P3(650 + dy, 466)]
        pts = [(p.x, sgn * (16.5 + dy * 0.3), p.z) for p in pts]
        out.append(tube_path('cab', pts, 2.2, M['dk'], 10))
    return join('Cables', out)

# ------------------------------------------------------------------ energy tube, shroud, fore, guard, grip
def build_tube():
    R = 19.5
    t = lathe('Tube', [(X(112), 0), (X(112), R - 2), (X(118), R), (X(420), R), (X(424), 11.5), (X(560), 11.5), (X(564), R), (X(650), R), (X(650), 0)], 40, (0, TZ))
    cut(t, cyl('c', (0, TZ), 13.0, X(660), X(100), 'X', 32))
    cut(t, *[box('c', X(215 + 22 * k + 7), X(215 + 22 * k), -30, 30, TZ + 4, TZ + 30) for k in range(9)])
    cut(t, *[box('c', X(575 + 16 * k + 6), X(575 + 16 * k), -30, 30, TZ - 8, TZ + 30) for k in range(4)])
    parts = [mat(bevel(t, 0.5, 1), M['gm'])]
    parts.append(mat(lathe('cap', [(X(108), 10), (X(108), 20.5), (X(124), 20.5), (X(124), 10)], 40, (0, TZ)), M['dk']))
    for sgn in (1, -1):
        parts.append(kplate([(240, 548), (420, 548), (440, 566), (440, 580), (240, 580)], sgn, 18.6, 1.6, M['gm'], ch=2))
        parts.append(kplate([(440, 560), (470, 560), (470, 600), (440, 600)], sgn, 19.0, 3.0, M['gm'], ch=1.5))
    return join('Tube', parts)

def build_glow():
    g = [mat(lathe('core', [(X(130), 0), (X(130), 12.6), (X(640), 12.6), (X(640), 0)], 28, (0, TZ)), M['blue'])]
    for k in range(10):
        x = 440 + 12 * k
        g.append(mat(lathe('coil', [(X(x + 7), 0), (X(x + 7), 16.8), (X(x), 16.8), (X(x), 0)], 28, (0, TZ)), M['blue']))
    g.append(mat(lathe('core2', [(X(130), 0), (X(130), 6.0), (X(560), 6.0), (X(560), 0)], 20, (0, SZ)), M['blue']))
    return join('glowcore', g)

def build_shroud():
    s = tprism('Shroud', cp([(112, 585), (580, 590), (580, 690), (520, 700), (230, 700), (112, 668)], 6), 18.0, top=3, bot=9, ends=5)
    cut(s, cyl('c', (0, SZ), 8.0, X(300), X(100), 'X', 28))
    for sgn in (1, -1):
        pocket(s, [(250, 640), (500, 640), (500, 685), (250, 685)], 18.0, depth=3.0, sides=(sgn,), ch=4)
    parts = [mat(bevel(s, 0.8, 2), M['dk'])]
    parts.append(mat(lathe('ring2', [(X(108), 8), (X(108), 14), (X(120), 14), (X(120), 8)], 28, (0, SZ)), M['gm']))
    for sgn in (1, -1):
        for k in range(12):
            parts.append(kplate([(262 + 20 * k, 648), (272 + 20 * k, 648), (272 + 20 * k, 680), (262 + 20 * k, 680)], sgn, 15.0, 2.4, M['stip'], ch=1))
        for x, y in ((240, 610), (560, 610)):
            parts.append(kpin((x, y), sgn, 18.0, 2.4, M['steel']))
    return join('Shroud', parts)

def build_fore():
    f = tprism('Fore', cp([(578, 500), (640, 455), (760, 455), (800, 500), (800, 545), (740, 625), (578, 628)], 6), 19.0, top=7, bot=6, ends=5)
    parts = [mat(bevel(f, 0.8, 2), M['red'])]
    for sgn in (1, -1):
        parts.append(kplate([(612, 505), (700, 485), (748, 500), (748, 548), (700, 600), (612, 600)], sgn, 19.0, 1.6, M['stip'], ch=6))
        parts.append(kpin((770, 500), sgn, 19.0, 2.2, M['steel']))
    return join('Fore', parts)

def build_guard():
    ring = _flat_prism('Guard', [(X(885) + 70 * MMPX * cos(2 * pi * i / 40), Z(500) + 66 * MMPX * sin(2 * pi * i / 40)) for i in range(40)], 'Y', -5.0, 5.0)
    cut(ring, _flat_prism('c', [(X(885) + 54 * MMPX * cos(2 * pi * i / 40), Z(500) + 52 * MMPX * sin(2 * pi * i / 40)) for i in range(40)], 'Y', -8, 8))
    cut(ring, box('c', X(940), X(830), -8, 8, Z(445), Z(420)))
    return mat(bevel(ring, 0.8, 2), M['gm'])

def build_grip():
    g = tprism('Grip', smooth(PP([(950, 335), (1000, 320), (1086, 303), (1064, 338), (1068, 384), (1092, 440), (1110, 520), (1124, 616), (1116, 690), (989, 698), (976, 600), (960, 500), (944, 432), (940, 384)]), 2), 16.0, top=4, bot=6, ends=10)
    parts = [mat(bevel(g, 1.0, 2), M['red'])]
    for sgn in (1, -1):
        for pts in ([(1040, 420), (1074, 412), (1086, 470), (1050, 480)], [(1000, 500), (1060, 492), (1076, 580), (1016, 596)], [(1060, 610), (1102, 604), (1108, 680), (1070, 686)]):
            parts.append(kplate(pts, sgn, 16.0, 1.2, M['stip'], ch=3))
        parts.extend(gear_badge(1000, 385, sgn, 16.05, 7.0, M['wh']))
    parts.append(mat(bevel(box('base', X(1112), X(1000), -14, 14, Z(706), Z(692)), 0.8, 1), M['dk']))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Nose'] = build_nose(); O['Slide'] = build_slide(); O['Frame'] = build_frame(); O['Optic'] = build_optic(); O['Hammer'] = build_hammer(); log('upper')
    O['OpticLens'] = mat(box('OpticLens', X(842), X(840), -10, 10, OZ - 11, OZ + 11), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.5, X(843.2), X(842.8), 'X', 12), M['dot'])])
    O['Cylinder'] = build_cyl(); log('cyl')
    O['Mid'] = build_mid(); O['Mech'] = build_mech(); O['Cables'] = build_cables()
    O['Tube'] = build_tube(); O['Shroud'] = build_shroud(); O['Fore'] = build_fore(); O['Guard'] = build_guard(); O['Grip'] = build_grip(); log('lower')
    O['Glow'] = join('Glow', [build_glow()] + build_cells())
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(884, 440), (902, 440), (916, 470), (918, 510), (910, 528), (902, 524), (904, 490), (890, 462)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('SER 4471906', 34), lambda u, v, s=sgn: (X(560) - s * u, s * 18.35, Z(296) + v)))
        d.append(place(text_mesh('WICKED BUSTER // JF-WKB-9', 50), lambda u, v, s=sgn: (X(180) - s * u, s * 18.35, Z(338) + v)))
        d.extend(gear_badge(690, 285, sgn, 18.2, 9.0, M['wh']))
    for o in d:
        if not o.data.materials: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(842), 1), round(OZ, 1))
    return finish(O, 'WickedBuster', dict(Decals='Slide', OpticLens='Optic', OpticDot='Optic'), {'Trigger': P3(890, 440), 'Cylinder': P3(890, 316), 'Hammer': P3(990, 300)})

run(build_all, 'wkb')
