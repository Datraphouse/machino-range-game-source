# KNOCK EM DEAD shrouded pump shotgun (Uncommon Grade). Ref: Uncommon Grade/Knock Em Dead.jpg (single front-left 3/4 photo; sheared
# level with y' = y - 0.122 x, cropped to content -> refs/uncommon/ked_grid.png). Muzzle face px 15, bore y 150.
# Scale: 1155 px muzzle -> butt = 920 mm -> 0.8 mm/px (front end is nearer the camera, so its heights read ~8% large; kept).
# Identity: olive-drab boxy upper shroud with panel lines and a chamfered nose, grey lower band with a dark vent slot, raised side
# panel framing a smoked-glass inspection window, thick end cap with hexagonal muzzle and a rounded mag-tube cap, dark steel mag tube,
# ribbed olive pump, braided copper cable clamped along the side, grey receiver with a top rail and a compact red-dot, tan
# skeleton grip/stock (thumbhole frame, black stippled pads, hooked cheek riser, slotted butt block). Original markings
# ("JF-KED-07 // SN:220931", gear badge) replace the reference text and star logo.
# Run: blender -b --python build_ked.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'ked', 'assets_uc_ked', 'ked.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 150, 0.8
C0 = (-0.46, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.45, 1.9, 0.42), C0), 'side': (rel(0.0, 3.0, 0.0), C0), 'rear': (rel(-1.45, 1.75, 0.5), C0),
         'right': (rel(1.45, -2.3, 0.4), C0), 'detail': (rel(0.45, 0.6, 0.12), (-0.35, 0, 0.0))}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Optic', 'Decals'], 'lower': ['Stock', 'MagTube', 'Cable'], 'attach': ['Pump', 'Trigger']}
HW = 24.0                                                             # shroud half width
RW = 20.0                                                             # receiver half width
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
MZ = Z(232)                                                           # magazine tube axis
OZ = Z(38)                                                            # optic window axis

def materials():
    base_materials()
    M['od'] = worn('ked_od', '#5f6148', '#55573f', metal=0.35, rough=0.5, wear='#b8b8a4', wear_rough=0.3, edge=1.6, patch=0.6, scratch=0.9, dirt=0.8, seed=2201)
    M['gy'] = worn('ked_gy', '#5d6670', '#535b64', metal=0.4, rough=0.45, wear='#aab2ba', wear_rough=0.25, edge=1.4, patch=0.4, scratch=0.7, dirt=0.6, seed=2203)
    M['tan'] = worn('ked_tan', '#7d7a5c', '#706d52', metal=0.0, rough=0.6, wear='#b8b49a', wear_metal=0.0, wear_rough=0.5, edge=1.2, patch=0.5, scratch=0.6, dirt=0.8, seed=2205)
    M['pol'] = worn('ked_pol', '#26282a', '#202224', metal=0.0, rough=0.72, wear='#4c5052', wear_metal=0.0, wear_rough=0.6, edge=0.8, patch=0.3, scratch=0.3, dirt=0.5, seed=2207)
    M['bl'] = worn('ked_bl', '#2e3032', '#26282a', metal=1.0, rough=0.35, wear='#8a8e92', wear_rough=0.2, edge=1.2, patch=0.3, scratch=0.5, dirt=0.6, seed=2209)
    M['cu'] = worn('ked_cu', '#a0603a', '#8a5030', metal=1.0, rough=0.35, wear='#e0a080', wear_rough=0.2, edge=0.8, patch=0.4, scratch=0.3, dirt=0.5, seed=2211)
    M['smoke'] = simple('ked_smoke', '#1c2a26', 0.08)
    M['stip'] = M['pol']
    M['wh'] = simple('ked_white', '#e4e4dc', 0.5)

def rod(p0, p1, r, m, seg=14):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)
def V3(px, py, y=0.0): return Vector((X(px), y, Z(py)))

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

def gear_badge(cx, cy, sgn, y, R):
    out = []
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.82) * cos(2 * pi * k / 24), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.82) * sin(2 * pi * k / 24)) for k in range(24)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.3))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.6 * cos(2 * pi * k / 24), Z(cy) + R * 0.6 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    out.append(g)
    for dx, h in ((-0.32, 0.55), (-0.1, 0.85), (0.12, 0.45), (0.32, 0.7)):
        x0 = X(cx) + dx * R; z0 = Z(cy) - 0.4 * R
        out.append(_flat_prism('bld', [(x0 - 0.08 * R, z0), (x0 + 0.08 * R, z0), (x0 + 0.08 * R, z0 + h * R), (x0 - 0.08 * R, z0 + h * R)], 'Y', *yy(sgn, y, y + 0.3)))
    return out

# ------------------------------------------------------------------ shroud: olive upper, grey lower band, end cap, side panel + window
def build_shroud():
    up = prism('Shroud', cp([(60, 112), (95, 100), (500, 98), (520, 92), (640, 92), (655, 98), (655, 196), (60, 196)], 5), 'Y', -HW, HW)
    win = [(490, 122), (600, 118), (612, 128), (606, 160), (496, 162), (486, 150)]
    cut(up, prism('c', cp(win, 4), 'Y', *yy(1, HW - 10, HW + 6)), prism('c', cp(win, 4), 'Y', *yy(-1, HW - 10, HW + 6)),
        box('core', X(645), X(70), -HW + 3, HW - 3, Z(180), Z(108)))                                       # hollow behind window
    for sgn in (1, -1):
        kgroove(up, [(95, 100), (180, 130), (500, 130)], sgn, HW, 1.0, 0.8)
        kgroove(up, [(160, 100), (160, 130)], sgn, HW, 0.9, 0.6)
        kgroove(up, [(440, 98), (440, 112)], sgn, HW, 0.9, 0.6)
        kgroove(up, [(640, 135), (655, 135)], sgn, HW, 0.9, 0.6)
    parts = [mat(bevel(up, 1.3, 2), M['od'])]
    for sgn in (1, -1):
        pn = prism('panel', cp([(340, 135), (480, 118), (620, 110), (650, 120), (650, 168), (620, 172), (340, 168), (330, 152)], 4), 'Y', *yy(sgn, HW - 0.5, HW + 1.4))
        cut(pn, prism('c', cp(win, 4), 'Y', *yy(sgn, HW - 2, HW + 3)))
        parts.append(mat(bevel(pn, 0.5, 2), M['od']))
        parts.append(kplate([(60, 196), (610, 196), (610, 212), (60, 212)], sgn, HW - 2, 1.6, M['gy'], ch=2))
        parts.append(kplate([(120, 160), (185, 156), (182, 180), (128, 182)], sgn, HW, 0.4, M['dark'], ch=2))     # vent slot
        parts.append(kplate([(185, 200), (215, 200), (210, 207), (190, 207)], sgn, HW, 0.4, M['wh'], ch=0.5))     # chevrons
        for x, y in ((80, 112), (80, 185), (630, 105), (500, 186)):
            parts.append(kpin((x, y), sgn, HW, 1.8, M['steel']))
    parts.append(mat(bevel(box('band', X(610), X(60), -HW + 2, HW - 2, Z(212), Z(196)), 1.0, 2), M['gy']))
    parts.append(mat(box('wincore', X(612), X(486), -HW + 4, HW - 4, Z(166), Z(116)), M['dark']))
    parts.append(mat(cyl('wb', (0, Z(140)), 13, X(605), X(495), 'X', 24), M['bl']))                           # barrel seen in window
    gl = prism('glass', cp(win, 4), 'Y', -HW + 7, HW - 7)
    parts.append(mat(gl, M['smoke']))
    # end cap: tall plate with hex muzzle and rounded mag cap
    cap = prism('cap', smooth(PP([(15, 102), (62, 100), (62, 300), (55, 306), (22, 306), (15, 298)]), 1), 'Y', -HW - 2, HW + 2)
    cut(cap, _flat_prism('c', [(14 * cos(pi / 6 + k * pi / 3), 14 * sin(pi / 6 + k * pi / 3)) for k in range(6)], 'X', X(80), X(0)))
    for sgn in (1, -1):
        kgroove(cap, [(15, 200), (62, 200)], sgn, HW + 2, 1.2, 0.8)
        kgroove(cap, [(24, 225), (24, 295)], sgn, HW + 2, 1.0, 0.6)
    parts.append(mat(bevel(cap, 1.6, 3), M['od']))
    parts.append(mat(lathe('mzl', [(X(18), 10), (X(18), 22), (X(10), 22), (X(10), 10)], 6, (0, 0)), M['bl']))
    parts.append(mat(lathe('mcap', [(X(16), 0), (X(16), 26), (X(6), 24), (X(4), 18), (X(4), 0)], 32, (0, Z(258))), M['od']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ magazine tube + pump
def build_magtube():
    parts = [mat(lathe('MagTube', [(X(640), 0), (X(640), 18), (X(62), 18), (X(62), 0)], 32, (0, MZ)), M['bl'])]
    parts.append(mat(lathe('ring', [(X(108), 0), (X(108), 20), (X(92), 20), (X(92), 0)], 32, (0, MZ)), M['bl']))
    return join('MagTube', parts)

def build_pump():
    p = prism('Pump', smooth(PP([(228, 205), (480, 205), (488, 215), (488, 262), (470, 276), (250, 276), (228, 260)]), 1), 'Y', -HW - 3, HW - 1)
    cut(p, cyl('c', (0, MZ), 18.6, X(520), X(200), 'X', 32))
    parts = [mat(bevel(p, 2.4, 3), M['od'])]
    for sgn in (1, -1):
        ys = HW - 1 if sgn > 0 else HW + 3
        for k in range(7):
            parts.append(kplate([(298 + 24 * k, 224), (312 + 24 * k, 224), (312 + 24 * k, 262), (298 + 24 * k, 262)], sgn, ys, 1.4, M['od'], ch=2))
    nose = lathe('pn', [(X(250), 0), (X(250), 30), (X(236), 30), (X(226), 22), (X(226), 0)], 32, (0, Z(242)))
    parts.append(mat(bevel(nose, 0.8, 2), M['od']))
    return join('Pump', parts)

# ------------------------------------------------------------------ copper cable with clamps
def build_cable():
    y = HW + 4.5
    path = [V3(735, 150, y - 4), V3(700, 162, y), V3(640, 190, y), V3(590, 205, y), V3(450, 210, y), V3(300, 214, y), V3(240, 218, y - 2), V3(225, 230, y - 8)]
    parts = [tube_path('Cable', path, 3.2, M['cu'], 10)]
    path2 = [V3(735, 158, y - 4), V3(705, 170, y), V3(650, 196, y), V3(590, 211, y), V3(450, 216, y), V3(300, 220, y), V3(245, 224, y - 3)]
    parts.append(tube_path('cab2', path2, 2.0, M['cu'], 8))
    for x, w in ((285, 14), (460, 14), (590, 12), (715, 12)):
        zc = Z(214) if x < 600 else Z(200 if x < 700 else 160)
        parts.append(mat(bevel(box('clamp', X(x + w / 2), X(x - w / 2), y - 6, y + 4.5, zc - 9, zc + 9), 0.8, 2), M['steel']))
        parts.append(mat(bevel(box('clampb', X(x + w / 2 - 2), X(x - w / 2 + 2), HW - 1, y - 5, zc + 6, zc + 13), 0.5, 1), M['steel']))
    parts.append(rod(V3(355, 212, y), V3(395, 212, y), 4.6, M['steel']))
    return join('Cable', parts)

# ------------------------------------------------------------------ receiver, rail, optic
RECV = [(640, 98), (790, 92), (830, 95), (860, 128), (870, 230), (845, 252), (610, 245), (610, 198), (640, 196)]
def build_receiver():
    r = prism('Receiver', cp(RECV, 5), 'Y', -RW, RW)
    for sgn in (1, -1):
        kgroove(r, [(650, 196), (845, 196)], sgn, RW, 1.0, 0.7)
        kgroove(r, [(700, 98), (700, 196)], sgn, RW, 0.9, 0.6)
    parts = [mat(bevel(r, 1.3, 2), M['gy'])]
    for sgn in (1, -1):
        parts.append(kplate([(705, 105), (780, 100), (820, 104), (842, 132), (842, 190), (705, 190)], sgn, RW, 1.0, M['od'], ch=4))
        parts.append(kplate([(795, 200), (812, 200), (812, 222), (795, 222)], sgn, RW, 0.6, M['bl'], ch=1))     # slide release
        parts.extend(mat(o, M['wh']) for o in gear_badge(765, 158, sgn, RW + 1.0, 11))
        for x, y in ((655, 215), (830, 230), (720, 235)):
            parts.append(kpin((x, y), sgn, RW, 2.0, M['steel']))
    rail = box('rail', X(800), X(640), -9, 9, Z(92), Z(80))
    parts.append(mat(bevel(rail, 0.5, 1), M['bl']))
    for k in range(10):
        parts.append(mat(box('rt', X(646 + 15 * k + 8), X(646 + 15 * k), -10, 10, Z(80), Z(74)), M['bl']))
    gd = prism('gd', cp([(790, 245), (850, 245), (850, 262), (812, 262), (795, 255)], 3), 'Y', -4, 4)
    parts.append(mat(bevel(gd, 0.5, 2), M['bl']))
    return join('Receiver', parts)

def build_optic():
    parts = []
    base = prism('Optic', cp([(690, 74), (812, 74), (805, 62), (700, 62)], 2), 'Y', -12, 12)
    parts.append(mat(bevel(base, 0.5, 2), M['bl']))
    body = lathe('ob', [(X(812), 13), (X(812), 21), (X(800), 23), (X(712), 23), (X(700), 21), (X(700), 13)], 36, (0, OZ))
    parts.append(mat(bevel(body, 0.6, 2), M['od']))
    parts.append(mat(bevel(prism('obb', cp([(708, 66), (798, 66), (798, 40), (708, 40)], 3), 'Y', -15, 15), 0.6, 2), M['od']))
    inner = [(13 * cos(2 * pi * k / 24), OZ + 13 * sin(2 * pi * k / 24)) for k in range(24)]
    for x in (702, 806):
        hood = lathe('hd', [(X(x + 5), 15), (X(x + 5), 19), (X(x - 5), 19), (X(x - 5), 15)], 24, (0, OZ))
        parts.append(mat(hood, M['bl']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(760, 36), 8, *yy(sgn, 19, 25), 'Y', 20), 0.5, 1), M['bl']))
    parts.append(mat(bevel(box('kt', X(765), X(740), -7, 7, Z(10) - 0.5, Z(2)), 0.6, 1), M['bl']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ skeleton grip + stock
GRIP = [(842, 248), (885, 238), (918, 280), (950, 328), (960, 362), (905, 378), (862, 366), (838, 322), (830, 282)]
def build_stock():
    parts = []
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -16, 16)
    parts.append(mat(bevel(g, 2.6, 3), M['tan']))
    # receiver-to-butt frame: upper strut, lower strut, thumbhole
    fr = prism('Stock', smooth(PP([(855, 100), (900, 118), (975, 172), (1060, 200), (1060, 300), (1040, 296), (958, 345),
                                   (930, 330), (885, 240), (860, 128)]), 1), 'Y', -15, 15)
    cut(fr, prism('c', smooth(PP([(915, 190), (965, 208), (1040, 228), (1040, 262), (1000, 268), (962, 300), (940, 262)]), 1), 'Y', -20, 20))
    parts.append(mat(bevel(fr, 2.0, 3), M['tan']))
    # butt block with windows
    bb = prism('butt', cp([(1050, 150), (1150, 112), (1168, 120), (1168, 300), (1150, 306), (1050, 306)], 8), 'Y', -18, 18)
    for wpts in ([(1075, 160), (1140, 140), (1140, 195), (1075, 210)], [(1075, 225), (1140, 210), (1140, 250), (1075, 258)]):
        cut(bb, prism('c', cp(wpts, 4), 'Y', -22, 22))
    parts.append(mat(bevel(bb, 1.8, 3), M['gy']))
    parts.append(mat(box('bbcore', X(1142), X(1072), -8, 8, Z(258), Z(140)), M['dark']))
    parts.append(mat(bevel(prism('pad', cp([(1060, 262), (1160, 262), (1168, 300), (1150, 308), (1060, 308)], 4), 'Y', -18.8, 18.8), 1.2, 2), M['stip']))
    # hooked cheek riser
    ck = prism('cheek', smooth(PP([(955, 128), (975, 110), (1040, 104), (1150, 98), (1165, 112), (1150, 128), (1050, 132), (1000, 138), (972, 150)]), 1), 'Y', -17, 17)
    cut(ck, prism('c', smooth(PP([(968, 128), (985, 116), (1030, 112), (1030, 130), (990, 136)]), 1), 'Y', -13, 13))
    parts.append(mat(bevel(ck, 1.6, 3), M['od']))
    parts.append(mat(bevel(box('post', X(1065), X(1048), -6, 6, Z(150), Z(128)), 0.6, 1), M['bl']))
    for sgn in (1, -1):
        parts.append(kplate([(1085, 125), (1135, 120), (1135, 134), (1085, 138)], sgn, 18.5, 0.8, M['dark'], ch=2))   # data plate
        parts.append(kplate([(880, 300), (915, 300), (945, 352), (905, 362), (885, 340)], sgn, 16, 1.0, M['stip'], ch=4))
        parts.append(kplate([(900, 250), (930, 268), (905, 300), (885, 285)], sgn, 16, 0.6, M['tan'], ch=3))
        parts.append(kplate([(1080, 270), (1150, 266), (1150, 296), (1080, 300)], sgn, 18.8, 0.6, M['pol'], ch=3))
        for x, y in ((985, 230), (1005, 238), (1025, 246)):
            parts.append(kplate([(x - 6, y - 3), (x + 6, y - 3), (x + 6, y + 3), (x - 6, y + 3)], sgn, 15, 0.3, M['dark'], ch=1))
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['MagTube'] = build_magtube(); O['Pump'] = build_pump(); O['Cable'] = build_cable(); log('front')
    O['Receiver'] = build_receiver(); O['Stock'] = build_stock()
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(711), X(710)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(760), X(759.8), 'X', 12), M['dot'])])
    log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(812, 238), (824, 238), (828, 252), (822, 262), (814, 260), (818, 250)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['bl'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF-KED-07 // SN:220931', 50), lambda u, v, s=sgn: (X(205) - s * u, s * (HW + 0.15), Z(172) + v)))
        d.append(place(text_mesh('KNOCK EM DEAD', 30), lambda u, v, s=sgn: (X(880) - s * u, s * (RW + 1.15), Z(132) + v)))
        d.append(place(text_mesh('12GA', 14), lambda u, v, s=sgn: (X(1092) - s * u, s * (18.5 + 0.95), Z(131) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(760), 1), round(OZ, 1))
    return finish(O, 'KnockEmDead', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic'), {'Trigger': P3(818, 238), 'Pump': P3(350, 205)})

run(build_all, 'ked')
