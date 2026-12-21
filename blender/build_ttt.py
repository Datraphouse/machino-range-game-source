# TUNG TUNG TUNG SAHUR compact carbine (Uncommon Grade). Ref: Uncommon Grade/Tung Tung Tung Sahur.jpg (front-left 3/4, tilted; sheared
# y' = y + 0.11 x, columns squashed about the bore 0.84 -> 1.0 -> refs/uncommon/ttt_grid.png). Muzzle px 22, bore y 305, 1153 px -> 690 mm.
# Identity: crenellated octagonal brake, octagonal slotted handguard tube, plain + knurled collars, angled olive top shroud with vents,
# dimpled dark top cover, compact red-dot with turrets, dark X-panel block, slate swept lower with a pointed front, olive stock block,
# narrow diagonal brace from stock to the raked foregrip foot, pistol grip with skeleton panel + green LEDs, copper braided cables.
# Original marks: "JF-TTT-44 // SER 0611", gold gear badges + chevrons (the ref's emblem is replaced).
import os
GID, ASSETS, GLB = 'ttt', 'assets_uc_ttt', 'ttt.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 22, 305, 0.6
C0 = (-0.36, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.1, 0.0), C0), 'hero': (rel(1.0, 1.3, 0.35), C0),
         'q_front_hi': (rel(1.1, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.15, 0.95, 0.9), C0),
         'q_front_low': (rel(1.05, -1.15, -0.5), C0), 'q_rear_right': (rel(-1.05, -1.3, 0.4), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.3), C0), 'under': (rel(0.0, 0.002, -2.3), C0)}
GROUPS = {'upper': ['Brake', 'Guard', 'Shroud', 'Cover', 'Optic', 'Block', 'Decals'], 'lower': ['Lower', 'Stock', 'Brace', 'Fore', 'Grip', 'Cables'],
          'attach': ['Trigger', 'Glow']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(125)

def materials():
    base_materials()
    M['ol'] = worn('ttt_ol', '#55583e', '#4d5038', metal=0.3, rough=0.5, wear='#aeb09c', wear_rough=0.3, edge=1.6, patch=0.5, scratch=0.8, dirt=0.55, seed=3301)
    M['sl'] = worn('ttt_sl', '#56626c', '#4d5862', metal=0.45, rough=0.44, wear='#b0bac2', wear_rough=0.28, edge=1.4, patch=0.4, scratch=0.7, dirt=0.5, seed=3303)
    M['gm'] = worn('ttt_gm', '#3a3d40', '#333638', metal=1.0, rough=0.36, wear='#9a9ea2', wear_rough=0.2, edge=1.3, patch=0.3, scratch=0.6, dirt=0.5, seed=3305)
    M['dk'] = worn('ttt_dk', '#2e3134', '#282b2e', metal=0.5, rough=0.46, wear='#868b90', wear_rough=0.28, edge=1.2, patch=0.3, scratch=0.5, dirt=0.5, seed=3307)
    M['stip'] = worn('ttt_stip', '#3a3e36', metal=0.0, rough=0.84, wear='#767a70', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=3309)
    M['cu'] = worn('ttt_cu', '#a5653c', '#8c5232', metal=1.0, rough=0.34, wear='#dc9a6e', wear_rough=0.2, edge=0.8, patch=0.3, scratch=0.4, dirt=0.4, seed=3311)
    M['gold'] = simple('ttt_gold', '#c9a646', 0.35)
    M['led'] = simple('ttt_led', '#70ff70', 0.35, emit='#40ff40')

def oct_tube(name, x0px, x1px, r, rin):
    t = lathe(name, [(X(x0px), 0), (X(x0px), r), (X(x1px), r), (X(x1px), 0)], 8, (0, 0))
    t.rotation_euler = (pi / 8, 0, 0); bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); t.select_set(True); bpy.context.view_layer.objects.active = t
    bpy.ops.object.transform_apply(rotation=True)
    cut(t, cyl('c', (0, 0), rin, X(x0px) + 5, X(x1px) - 5, 'X', 24))
    return t

# ------------------------------------------------------------------ muzzle + handguard + collars
def build_brake():
    b = oct_tube('Brake', 22, 150, 22.0, 10.0)
    cuts = []
    for a in range(4):                       # crenellations: four notches in the front face
        ang = pi / 4 + a * pi / 2
        cy, cz = 22 * cos(ang), 22 * sin(ang)
        cuts.append(box('c', X(22) + 2, X(52), cy - 7, cy + 7, cz - 7, cz + 7))
    for s in (1, -1):
        for k in range(2):
            cuts.append(_flat_prism('c', cp([(70 + 36 * k, 290), (98 + 36 * k, 290), (98 + 36 * k, 300), (70 + 36 * k, 300)], 3), 'Y', *yy(s, 5, 30)))
            cuts.append(_flat_prism('c', cp([(70 + 36 * k, 310), (98 + 36 * k, 310), (98 + 36 * k, 320), (70 + 36 * k, 320)], 3), 'Y', *yy(s, 5, 30)))
    cut(b, *cuts)
    parts = [mat(bevel(b, 0.6, 1), M['gm'])]
    parts.append(mat(lathe('ring', [(X(152), 0), (X(152), 23.5), (X(166), 23.5), (X(170), 21), (X(170), 0)], 8, (0, 0)), M['gm']))
    return join('Brake', parts)

def build_guard():
    g = oct_tube('Guard', 168, 432, 20.5, 13.0)
    cuts = []
    for k in range(5):
        x = 190 + 46 * k
        for s in (1, -1):
            cuts.append(_flat_prism('c', cp([(x, 287), (x + 34, 287), (x + 40, 294), (x + 34, 301), (x, 301), (x - 6, 294)], 1), 'Y', *yy(s, 8, 30)))
            cuts.append(_flat_prism('c', cp([(x + 20, 310), (x + 54, 310), (x + 60, 317), (x + 54, 324), (x + 20, 324), (x + 14, 317)], 1), 'Y', *yy(s, 8, 30)))
        cuts.append(_zprism([(X(x + 20) + 12, 0), (X(x + 20), 6), (X(x + 20) - 12, 0), (X(x + 20), -6)]))
    cut(g, *cuts)
    parts = [mat(bevel(g, 0.6, 1), M['gm'])]
    parts.append(mat(cyl('brl', (0, 0), 8.5, X(700), X(30), 'X', 24), M['dark']))
    parts.append(mat(lathe('col', [(X(432), 0), (X(432), 22), (X(500), 22), (X(500), 0)], 40, (0, 0)), M['gm']))
    kn = [(X(500), 0), (X(500), 20.5)]
    for k in range(16):
        x0 = 502 + 6 * k
        kn += [(X(x0), 21.8), (X(x0 + 3), 21.8), (X(x0 + 3.5), 20.5)]
    kn += [(X(600), 20.5), (X(604), 19), (X(645), 19), (X(645), 0)]
    parts.append(mat(lathe('kn', kn, 48, (0, 0)), M['gm']))
    return join('Guard', parts)

def _zprism(pts_xy, h=25):
    bm = bmesh.new()
    lo = [bm.verts.new((x, y, -h)) for x, y in pts_xy]; hi = [bm.verts.new((x, y, h)) for x, y in pts_xy]
    bm.faces.new(lo[::-1]); bm.faces.new(hi)
    for i in range(len(pts_xy)):
        j = (i + 1) % len(pts_xy); bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mk('c', bm)

# ------------------------------------------------------------------ upper
def build_shroud():
    s = tprism('Shroud', cp([(510, 215), (545, 188), (605, 155), (720, 150), (792, 196), (792, 248), (650, 252), (510, 246)], 5), 26.0, top=11, bot=4, ends=6)
    cut(s, cyl('c', (0, 0), 20, X(560), X(480), 'X', 32))
    for k in range(3):
        cut(s, box('c', X(700 - 30 * k), X(712 - 30 * k - 24), -12, 12, Z(180), Z(150)))
    parts = [mat(bevel(s, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(560, 200), (650, 198), (650, 240), (560, 242)], sgn, 26.0, 2.6, M['ol'], ch=3))
        parts.append(kpin((705, 258), sgn, 26.0, 4.0, M['dk']))
        parts.append(kpin((745, 258), sgn, 26.0, 4.0, M['dk']))
        parts.append(kplate([(770, 225), (790, 222), (790, 245), (770, 247)], sgn, 26.0, 1.0, M['gold'], ch=1))
    return join('Shroud', parts)

def build_cover():
    c = tprism('Cover', cp([(775, 200), (1045, 200), (1048, 248), (775, 250)], 4), 17.0, top=9, bot=0, ends=4)
    for sgn in (1, -1):
        for k in range(13):
            for row, yy_ in enumerate((222, 238)):
                x = 800 + 18 * k + (9 if row else 0)
                if x < 1035: cut(c, cyl('c', P(x, yy_), 3.0, *yy(sgn, 13, 20), 'Y', 10))
    parts = [mat(bevel(c, 0.6, 1), M['gm'])]
    parts.append(mat(bevel(tprism('rail', cp([(780, 194), (930, 194), (930, 202), (780, 202)], 1), 10.0, top=1.5, bot=0, ends=1), 0.4, 1), M['dk']))
    return join('Cover', parts)

def build_optic():
    o = tprism('Optic', cp([(740, 104), (760, 92), (850, 92), (872, 108), (872, 158), (740, 158)], 5), 16.0, top=9, bot=2, ends=7)
    cut(o, cyl('c', (0, OZ), 13.5, X(900), X(700), 'X', 32))
    parts = [mat(bevel(o, 0.8, 2), M['dk'])]
    parts.append(mat(lathe('hood', [(X(712), 13.5), (X(712), 18.5), (X(722), 19.5), (X(742), 19.5), (X(744), 13.5)], 32, (0, OZ)), M['gm']))
    parts.append(mat(bevel(tprism('mount', cp([(745, 160), (880, 160), (880, 200), (765, 200)], 3), 14.0, top=2, bot=0, ends=3), 0.6, 1), M['dk']))
    for cx, cy, r, ax in ((850, 126, 9.0, 1), (832, 176, 8.0, 1)):
        k = cyl('t', P(cx, cy), r, 15, 24, 'Y', 24)
        for i in range(12):
            a = 2 * pi * i / 12
            cut(k, cyl('c', (X(cx) + r * cos(a), Z(cy) + r * sin(a)), 1.2, 18, 26, 'Y', 8))
        parts.append(mat(bevel(k, 0.4, 1), M['gm']))
    parts.append(mat(bevel(box('tt', X(812), X(790), -8, 8, Z(90), Z(78)), 0.6, 1), M['gm']))
    return join('Optic', parts)

def build_block():
    b = tprism('Block', cp([(640, 248), (800, 248), (800, 362), (690, 366), (640, 330)], 4), 24.0, top=4, bot=5, ends=5)
    pocket(b, [(705, 300), (778, 298), (778, 356), (705, 358)], 24.0, depth=3.0, ch=4)
    parts = [mat(bevel(b, 0.8, 2), M['dk'])]
    for sgn in (1, -1):
        for a, bb in (((712, 306), (772, 350)), ((712, 350), (772, 306))):
            parts.append(rod((X(a[0]), sgn * 22.5, Z(a[1])), (X(bb[0]), sgn * 22.5, Z(bb[1])), 2.2, M['gm']))
        parts.append(kpin((668, 295), sgn, 24.0, 3.0, M['steel']))
    return join('Block', parts)

def rod(p0, p1, r, m, seg=10):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

# ------------------------------------------------------------------ lower, stock, brace, grips
LOWER = [(340, 400), (470, 356), (640, 342), (700, 250), (1000, 250), (1000, 300), (940, 332), (880, 370), (800, 386), (700, 396), (500, 408)]
def build_lower():
    l = tprism('Lower', cp(LOWER, 4), 22.0, top=6, bot=5, ends=5)
    through(l, [(762, 395), (806, 392), (806, 440), (770, 452), (756, 430)], ch=6)
    parts = [mat(bevel(l, 1.0, 2), M['sl'])]
    for sgn in (1, -1):
        kgroove(l, [(420, 388), (640, 362)], sgn, 22.0, 1.0, 0.6)
        parts.append(kplate([(800, 268), (990, 266), (990, 290), (930, 318), (800, 318)], sgn, 22.0, 1.6, M['sl'], ch=3))
        for x, y in ((860, 330), (975, 260)):
            parts.append(kpin((x, y), sgn, 22.0, 2.4, M['steel']))
    return join('Lower', parts)

STOCK = [(940, 255), (990, 192), (1160, 178), (1177, 200), (1172, 450), (1150, 546), (1098, 548), (1060, 505), (1050, 350), (960, 332)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 10), 25.0, top=11, bot=8, ends=8)
    pocket(s, [(1070, 220), (1150, 215), (1150, 420), (1070, 420)], 25.0, depth=2.5, ch=10)
    parts = [mat(bevel(s, 1.2, 2), M['ol'])]
    for sgn in (1, -1):
        kgroove(s, [(1000, 455), (1168, 455)], sgn, 25.0 - 2.5, 1.2, 0.8)
        parts.extend(gear_badge(1110, 280, sgn, 22.55, 16.0, M['gold']))
        for k in range(3):
            pts = [(1088, 340 + 18 * k), (1110, 326 + 18 * k), (1132, 340 + 18 * k), (1132, 348 + 18 * k), (1110, 334 + 18 * k), (1088, 348 + 18 * k)]
            parts.append(mat(_flat_prism('chev', PP(pts), 'Y', *yy(sgn, 22.55, 22.85)), M['gold']))
    parts.append(mat(bevel(box('pad', X(1182), X(1170), -22, 22, Z(540), Z(185)), 1.2, 2), M['dk']))
    return join('Stock', parts)

def build_brace():
    b = tprism('Brace', cp([(1052, 448), (1092, 495), (815, 702), (705, 714), (690, 690), (712, 660), (778, 640)], 8), 13.0, top=5, bot=4, ends=4)
    parts = [mat(bevel(b, 0.8, 2), M['ol'])]
    for sgn in (1, -1):
        parts.append(kplate([(820, 625), (880, 582), (890, 595), (830, 640)], sgn, 13.0, 1.2, M['dk'], ch=1))
        parts.append(kpin((706, 692), sgn, 13.0, 4.0, M['dk']))
    return join('Brace', parts)

def build_fore():
    f = tprism('Fore', smooth(PP([(470, 398), (642, 372), (692, 560), (722, 680), (712, 722), (602, 728), (575, 692), (530, 520), (470, 422)]), 1), 18.0, top=4, bot=6, ends=9)
    parts = [mat(bevel(f, 1.0, 2), M['ol'])]
    for sgn in (1, -1):
        for k, (y0, y1) in enumerate(((490, 555), (565, 640))):
            pl = [(522 + 25 * k, y0), (602 + 18 * k, y0 - 8), (628 + 18 * k, y1 - 8), (552 + 25 * k, y1)]
            pocket(f, pl, 18.0, depth=3.0, sides=(sgn,), ch=4)
            parts.append(kplate(pl, sgn, 18.0 - 3.0, 2.0, M['stip'], ch=4))
        for k in range(4):
            y = 470 + 55 * k
            parts.append(rod((X(545 + 22 * k), sgn * 18.6, Z(y)), (X(615 + 22 * k), sgn * 18.6, Z(y - 22)), 2.6, M['dk']))
    return join('Fore', parts)

def build_grip():
    g = tprism('Grip', cp([(760, 380), (880, 370), (880, 460), (870, 560), (860, 612), (800, 640), (762, 600), (755, 480)], 8), 16.0, top=0, bot=5, ends=8)
    parts = [mat(bevel(g, 1.0, 2), M['sl'])]
    for sgn in (1, -1):
        sk = _flat_prism('sk', cp([(802, 470), (862, 462), (866, 560), (846, 600), (806, 590)], 5), 'Y', *yy(sgn, 15.0, 18.2))
        cut(sk, _flat_prism('c', cp([(812, 480), (852, 476), (838, 530), (814, 530)], 3), 'Y', *yy(sgn, 13, 20)),
            _flat_prism('c', cp([(818, 540), (856, 536), (854, 558), (838, 584), (816, 578)], 3), 'Y', *yy(sgn, 13, 20)))
        parts.append(mat(bevel(sk, 0.6, 1), M['gm']))
        parts.append(kplate([(764, 400), (790, 398), (792, 600), (768, 590)], sgn, 16.0, 1.8, M['stip'], ch=3))
    return join('Grip', parts)

def build_cables():
    parts = []
    for sgn in (1, -1):
        yo = sgn * 24.5
        paths = [[(780, 345), (830, 320), (880, 300), (930, 296), (950, 312)],
                 [(965, 335), (1010, 340), (1050, 345), (1064, 372)],
                 [(1135, 440), (1090, 490), (1000, 540), (930, 590), (880, 602), (860, 575)]]
        for pth in paths:
            pts = [(X(px), yo + sgn * 2.0 * sin(i), Z(py)) for i, (px, py) in enumerate(pth)]
            parts.append(tube_path('cab', pts, 3.0, M['cu'], 10))
        for cx, cy in ((783, 345), (948, 312), (1062, 372), (1133, 442), (862, 578)):
            parts.append(mat(bevel(cyl('fer', P(cx, cy), 4.2, *yy(sgn, 19, 27), 'Y', 14), 0.4, 1), M['gm']))
        for cx, cy in ((1000, 538), (1090, 490)):
            parts.append(mat(bevel(cyl('cl', P(cx, cy), 5.5, *yy(sgn, 11, 15), 'Y', 14), 0.4, 1), M['dk']))
    return join('Cables', parts)

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Guard'] = build_guard(); O['Shroud'] = build_shroud(); O['Cover'] = build_cover(); log('front')
    O['Optic'] = build_optic()
    O['OpticLens'] = mat(cyl('OpticLens', (0, OZ), 13.4, X(801), X(799), 'X', 32), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.7, X(800.2), X(799.8), 'X', 12), M['dot'])])
    O['Block'] = build_block(); O['Lower'] = build_lower(); O['Stock'] = build_stock(); O['Brace'] = build_brace(); log('mid')
    O['Fore'] = build_fore(); O['Grip'] = build_grip(); O['Cables'] = build_cables(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(786, 396), (800, 396), (806, 418), (798, 440), (790, 438), (794, 418)]), 1), 'Y', -2.8, 2.8), 0.4, 2), M['gm'])
    g = []
    for sgn in (1, -1):
        for cx, cy in ((940, 345), (985, 340), (1000, 340)):
            g.append(mat(cyl('Glow', P(cx, cy), 2.4, *yy(sgn, 22.0, 24.2), 'Y', 10), M['led']))
        for k in range(4):
            g.append(mat(cyl('Glow', P(778, 488 + 10 * k), 2.2, *yy(sgn, 17.0, 18.4), 'Y', 10), M['led']))
        g.append(mat(cyl('Glow', P(712, 315), 2.2, *yy(sgn, 24.0, 25.2), 'Y', 10), M['led']))
    O['Glow'] = join('Glow', g)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF-TTT-44 // SER 0611', 82), lambda u, v, s=sgn: (X(805) - s * u, s * 23.75, Z(292) + v)))
        d.append(place(text_mesh('TUNG TUNG', 34), lambda u, v, s=sgn: (X(1005) - s * u, s * 22.15, Z(470) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(800), 1), round(OZ, 1))
    return finish(O, 'TungTungTungSahur', dict(Decals='Lower', OpticLens='Optic', OpticDot='Optic', Glow='Lower'), {'Trigger': P3(792, 396)})

run(build_all, 'ttt')
