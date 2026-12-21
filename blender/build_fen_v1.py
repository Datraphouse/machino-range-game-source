# FULL ENERGIZER cell-fed energy carbine (Uncommon Grade). Ref: Uncommon Grade/Full Energizer.jpg (single front-left 3/4 photo with
# strong perspective). Traced on refs/uncommon/fen_grid.png (crop 0,160-1140,760, x1). Heights are scaled about the bore by
# s(x) = 0.8 -> 1.0 from muzzle to receiver to undo the near-end magnification. Muzzle face px 15, bore y 195.
# Scale: 1110 px muzzle -> butt = 720 mm (carbine band) -> 0.65 mm/px.
# Identity: olive painted shroud with a grey armoured end cap and chin, perforated side with a short side rail, dark ribbed lower
# handguard, full-length top rail with a mini red-dot, receiver with an exposed knurled emitter barrel and QR/label plates, grey
# bent tube frame, a large L-shaped "high-density cell" (olive + grey panels, white stripes) under the gun, a forward knob, dark
# polymer pistol grip, and a skeleton stock on a steel rod. Original gear/city badges and text.
# Run: blender -b --python build_fen.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'fen', 'assets_uc_fen', 'fen.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 195, 0.65
C0 = (-0.36, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.15, 1.5, 0.35), C0), 'side': (rel(0.0, 2.3, 0.0), C0), 'rear': (rel(-1.15, 1.35, 0.42), C0),
         'right': (rel(1.15, -1.8, 0.33), C0), 'detail': (rel(0.35, 0.45, 0.1), (-0.45, 0, 0.0))}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Optic', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock', 'Frame'], 'attach': ['Mag', 'Trigger']}
HW = 24.0
RW = 20.0
def X(px): return P(px, 0)[0]
def sc(px): return 0.8 + 0.2 * min(max((px - 50) / 850, 0), 1)
def Zq(px, py): return (PY0 - py) * sc(px) * MMPX
def Pq(px, py): return (X(px), Zq(px, py))
def PPq(pts): return [Pq(x, y) for x, y in pts]
def cq(pts, ch): return chamfer_poly(PPq(pts), ch)
OZ = Zq(600, 42)

def materials():
    base_materials()
    M['ol'] = worn('fen_ol', '#605e44', '#55533c', metal=0.25, rough=0.5, wear='#b4b4a2', edge=1.4, patch=0.4, scratch=0.6, dirt=0.5, seed=1801)
    M['gy'] = worn('fen_gy', '#6a7078', '#5c6268', metal=0.7, rough=0.4, wear='#b4bac0', wear_rough=0.25, edge=1.3, patch=0.3, scratch=0.5, dirt=0.4, seed=1803)
    M['pol'] = worn('fen_pol', '#2a2c2e', '#232527', metal=0.0, rough=0.62, wear='#55585c', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.5, seed=1805)
    M['st'] = worn('fen_st', '#8a8e92', '#74787c', metal=1.0, rough=0.32, wear='#c8ccd0', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.5, dirt=0.4, seed=1807)
    M['wh'] = simple('fen_white', '#e8e8e4', 0.5)

def rod(p0, p1, r, m, seg=16):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)
def V3(px, py, y=0.0): return Vector((X(px), y, Zq(px, py)))

# ------------------------------------------------------------------ shroud + end cap + muzzle + top rail
def build_shroud():
    s = prism('Shroud', cq([(150, 100), (630, 95), (660, 125), (660, 250), (600, 272), (160, 280)], 8), 'Y', -HW, HW)
    cs = []
    for sgn in (1, -1):
        for row, y in enumerate((160, 232)):
            for k in range(13):
                x = 178 + 20 * k + (10 if row else 0)
                cs.append(cyl('c', Pq(x, y), 4.0, *yy(sgn, HW - 3, HW + 2), 'Y', 12))
        for x, y in ((392, 175), (412, 175), (402, 195), (422, 195), (392, 215), (412, 215)):
            cs.append(cyl('c', Pq(x, y), 4.0, *yy(sgn, HW - 3, HW + 2), 'Y', 12))
        kgroove(s, [(160, 268), (600, 262)], sgn, HW, 1.0, 0.7)
        kgroove(s, [(440, 105), (440, 250)], sgn, HW, 0.8, 0.6)
    cut(s, *cs)
    parts = [mat(bevel(s, 1.2, 2), M['ol'])]
    parts.append(mat(box('core', X(440), X(170), -HW + 3.5, HW - 3.5, Zq(300, 245), Zq(300, 150)), M['dark']))
    for sgn in (1, -1):                                               # side rail
        parts.append(kplate([(172, 180), (380, 180), (380, 212), (172, 212)], sgn, HW, 2.0, M['pol'], ch=2))
        for k in range(12):
            x = 178 + 17 * k
            parts.append(mat(box('rt', X(x + 9), X(x), *yy(sgn, HW + 1.8, HW + 4.6), Zq(x, 214), Zq(x, 178)), M['pol']))
        parts.append(kplate([(110, 205), (160, 205), (160, 215), (110, 215)], sgn, HW + 2, 0.6, M['gy'], ch=1))
    cap = prism('cap', cq([(45, 100), (132, 95), (162, 125), (165, 345), (132, 395), (100, 392), (96, 330), (60, 300), (45, 250)], 8), 'Y', -HW - 2, HW + 2)
    cut(cap, cyl('c', (0, 0), 13, X(200), X(0), 'X', 28))
    parts.append(mat(bevel(cap, 1.4, 3), M['gy']))
    for sgn in (1, -1):
        for x, y in ((60, 130), (60, 165), (130, 340), (150, 150)):
            parts.append(screw('cs', Pq(x, y), 2.6, *yy(sgn, HW + 2, HW + 2.8), M['steel']))
    parts.append(mat(lathe('mz', [(X(55), 0), (X(55), 12.5), (X(22), 12.5), (X(15), 10), (X(15), 0)], 32, (0, 0)), M['st']))
    cut(parts[-1], cyl('c', (0, 0), 6, X(60), X(0), 'X', 20))
    rail = prism('rail', cq([(140, 78), (800, 70), (800, 96), (140, 100)], 1), 'Y', -12, 12)
    parts.append(mat(bevel(rail, 0.5, 1), M['pol']))
    for k in range(34):
        x = 148 + 19 * k
        parts.append(mat(box('tt', X(x + 10), X(x), -13, 13, Zq(x, 78) - 0.3, Zq(x, 78) + 2.6), M['pol']))
    return join('Shroud', parts)

def build_lower():
    lw = prism('Lower', cq([(135, 272), (565, 268), (610, 300), (560, 350), (140, 352)], 6), 'Y', -HW + 2, HW - 2)
    for sgn in (1, -1):
        for k in range(7):
            kgroove(lw, [(180 + 52 * k, 292), (180 + 52 * k, 340)], sgn, HW - 2, 2.6, 1.2)
    parts = [mat(bevel(lw, 1.4, 3), M['pol'])]
    parts.append(mat(bevel(cyl('knob', Pq(480, 330), 17, -10, HW + 4, 'Y', 28), 1.0, 2), M['pol']))
    return join('Lower', parts)

# ------------------------------------------------------------------ receiver
def build_receiver():
    r = prism('Receiver', cq([(650, 95), (920, 72), (902, 102), (884, 140), (864, 150), (864, 262), (700, 262), (660, 290), (650, 200)], 6), 'Y', -RW, RW)
    cut(r, prism('c', cq([(722, 102), (820, 100), (820, 154), (722, 154)], 3), 'Y', *yy(1, RW - 10, RW + 3)))
    for sgn in (1, -1):
        kgroove(r, [(660, 160), (860, 160)], sgn, RW, 1.0, 0.7)
        kgroove(r, [(700, 210), (860, 210)], sgn, RW, 0.8, 0.6)
    parts = [mat(bevel(r, 1.2, 2), M['ol'])]
    zb = Zq(770, 128)
    em = lathe('emit', [(X(812), 0), (X(812), 13.5), (X(800), 14.5), (X(730), 14.5), (X(726), 12), (X(726), 0)], 32, (RW - 10, zb))
    cut(em, *[box('c', X(800), X(735), RW - 10 + 14.5 * cos(2 * pi * k / 20) - 0.7, RW - 10 + 14.5 * cos(2 * pi * k / 20) + 0.7, zb + 14.5 * sin(2 * pi * k / 20) - 0.7, zb + 14.5 * sin(2 * pi * k / 20) + 0.7) for k in range(20)])
    parts.append(mat(bevel(em, 0.4, 1), M['st']))
    parts.append(mat(lathe('nub', [(X(915), 0), (X(915), 9), (X(880), 9), (X(880), 0)], 24, (0, Zq(900, 105))), M['st']))
    for sgn in (1, -1):
        parts.append(kplate([(835, 145), (870, 145), (870, 178), (835, 178)], sgn, RW, 0.6, M['wh'], ch=1))
        parts.append(kplate([(690, 110), (720, 110), (690, 160), (668, 160)], sgn, RW, 1.0, M['gy'], ch=1))
        parts.append(kplate([(680, 225), (760, 225), (760, 245), (680, 245)], sgn, RW, 1.0, M['gy'], ch=2))
    return join('Receiver', parts)

def build_optic():
    parts = [mat(bevel(box('Optic', X(665), X(565), -11, 11, Zq(600, 74), Zq(600, 62)), 0.6, 2), M['pol'])]
    hood = prism('hood', chamfer_poly([(-11, Zq(600, 64)), (11, Zq(600, 64)), (11, Zq(600, 14)), (-11, Zq(600, 14))], 3), 'X', X(612), X(572))
    inner = [(-8, OZ - 8), (8, OZ - 8), (8, OZ + 8), (-8, OZ + 8)]
    cut(hood, prism('c', chamfer_poly(inner, 2), 'X', X(640), X(560)))
    parts.append(mat(bevel(hood, 0.6, 2), M['pol']))
    parts.append(mat(bevel(box('ob', X(660), X(612), -10, 10, Zq(630, 64), Zq(630, 40)), 0.5, 2), M['pol']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ grip, frame, cell, stock
def build_grip():
    g = prism('Grip', smooth(PPq([(770, 262), (845, 262), (862, 300), (878, 380), (872, 398), (790, 402), (778, 340)]), 1), 'Y', -15, 15)
    parts = [mat(bevel(g, 2.4, 3), M['pol'])]
    gd = prism('gd', cq([(660, 255), (780, 255), (780, 300), (765, 300), (765, 270), (660, 270)], 2), 'Y', -4, 4)
    parts.append(mat(bevel(gd, 0.5, 2), M['pol']))
    return join('Grip', parts)

def build_frame():
    parts = []
    pts = [(652, 200, HW + 4), (600, 300, HW + 4), (545, 420, HW + 4), (870, 412, HW + 4)]
    for sgn in (1, -1):
        for a, b in zip(pts, pts[1:]):
            parts.append(rod(V3(a[0], a[1], sgn * a[2]), V3(b[0], b[1], sgn * b[2]), 5.0, M['gy']))
    parts.append(rod(V3(870, 412, HW + 4), V3(870, 412, -HW - 4), 3.6, M['gy']))
    return join('Frame', parts)

def build_mag():
    arm = prism('Mag', cq([(565, 300), (700, 302), (702, 400), (612, 558), (470, 582), (440, 522)], 8), 'Y', -18, 18)
    base = prism('mb', cq([(590, 402), (895, 404), (900, 495), (600, 500)], 6), 'Y', -17, 17)
    parts = [mat(bevel(arm, 1.4, 3), M['ol']), mat(bevel(base, 1.4, 3), M['ol'])]
    hand = prism('mh', cq([(880, 400), (900, 404), (902, 495), (880, 495)], 3), 'Y', -12, 12)
    cut(hand, prism('c', cq([(884, 420), (898, 420), (898, 480), (884, 480)], 2), 'Y', -14, 14))
    parts.append(mat(bevel(hand, 0.6, 2), M['pol']))
    for sgn in (1, -1):
        parts.append(kplate([(590, 320), (680, 322), (680, 400), (600, 540), (500, 560), (480, 520)], sgn, 18, 1.4, M['gy'], ch=6))
        parts.append(kplate([(615, 330), (650, 330), (560, 530), (530, 535)], sgn, 19.4, 0.8, M['ol'], ch=3))
        for x in (640, 660):
            parts.append(kplate([(x, 300), (x + 8, 300), (x - 70, 580), (x - 78, 580)], sgn, 18, 0.3, M['wh'], ch=0.5))
        parts.append(kplate([(610, 412), (880, 414), (880, 488), (615, 490)], sgn, 17, 0.8, M['gy'], ch=4))
        parts.append(kplate([(615, 495), (900, 492), (900, 500), (615, 503)], sgn, 17.2, 0.4, M['dark'], ch=0.5))
    return join('Mag', parts)

def build_stock():
    parts = [rod(V3(900, 138, 0), V3(1060, 150, 0), 6.5, M['st']), rod(V3(905, 152, 0), V3(1030, 165, 0), 4.0, M['st'])]
    s = prism('Stock', cq([(945, 128), (1080, 124), (1125, 140), (1122, 300), (1062, 302), (1000, 240), (955, 175)], 6), 'Y', -14, 14)
    cut(s, prism('c', cq([(1000, 175), (1065, 170), (1070, 245), (1050, 250)], 4), 'Y', -18, 18))
    parts.append(mat(bevel(s, 1.2, 2), M['ol']))
    parts.append(mat(bevel(prism('pad', cq([(1100, 138), (1128, 140), (1128, 300), (1100, 300)], 3), 'Y', -16, 16), 1.0, 2), M['pol']))
    for sgn in (1, -1):
        parts.append(kplate([(960, 130), (1070, 128), (1070, 140), (960, 142)], sgn, 14, 0.6, M['gy'], ch=1))
    return join('Stock', parts)

def gear_badge(cx, cy, sgn, y, R):
    out = []
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.82) * cos(2 * pi * k / 24), Zq(cx, cy) + (R if (k // 2) % 2 == 0 else R * 0.82) * sin(2 * pi * k / 24)) for k in range(24)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.3))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.6 * cos(2 * pi * k / 24), Zq(cx, cy) + R * 0.6 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    out.append(g)
    for dx, h in ((-0.32, 0.55), (-0.1, 0.85), (0.12, 0.45), (0.32, 0.7)):
        x0 = X(cx) + dx * R; z0 = Zq(cx, cy) - 0.4 * R
        out.append(_flat_prism('bld', [(x0 - 0.08 * R, z0), (x0 + 0.08 * R, z0), (x0 + 0.08 * R, z0 + h * R), (x0 - 0.08 * R, z0 + h * R)], 'Y', *yy(sgn, y, y + 0.3)))
    return out

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Lower'] = build_lower(); O['Receiver'] = build_receiver(); log('upper')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(593), X(592)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.6, X(640), X(639.8), 'X', 12), M['dot'])])
    O['Grip'] = build_grip(); O['Frame'] = build_frame(); O['Mag'] = build_mag(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PPq([(742, 262), (756, 262), (760, 282), (752, 296), (744, 294), (748, 280)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['st'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('MODEL JF-ENERGIZER', 70), lambda u, v, s=sgn: (X(470) - s * u, s * (HW + 0.15), Zq(470, 210) + v)))
        d.append(place(text_mesh('SN JF 5758-C', 56), lambda u, v, s=sgn: (X(462) - s * u, s * (HW + 0.15), Zq(470, 222) + v)))
        d.append(place(text_mesh('CAUTION: HIGH-DENSITY CELL', 90), lambda u, v, s=sgn: (X(640) - s * u, s * 17.95, Zq(700, 470) + v)))
        for o in gear_badge(555, 175, sgn, HW + 0.15, 16): d.append(o)
        for o in gear_badge(760, 445, sgn, 17.95, 12): d.append(o)
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(640), 1), round(OZ, 1))
    return finish(O, 'FullEnergizer', dict(Decals='Shroud', OpticLens='Optic', OpticDot='Optic'),
                  {'Trigger': (X(748), 0, Zq(748, 262)), 'Mag': (X(700), 0, Zq(700, 400))})

run(build_all, 'fen')
