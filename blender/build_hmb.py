# THE HAMBURGER low-bore armoured revolver (Uncommon Grade). Ref: Uncommon Grade/The Hamburger.jpg (single front-left 3/4 photo;
# columns squashed about y 330 by 0.8 -> 1.0 to remove the near-muzzle perspective, crop 40,20 -> refs/uncommon/hmb_grid.png).
# Muzzle face px 20, bore y 350 (low bore under the shroud). Scale: 1260 px -> 340 mm -> 0.27 mm/px.
# Identity: grey top rib with two slots, grey front block with a dark window, grey side cover plate with seams; olive body; tan diagonal
# brace and tan lower front foot; ribbed steel muzzle; dark vented guard plate with nine slots, two big screws and keyhole cuts; steel
# folding front grip loop; twin copper tubes; faceted cylinder in an open window with a gear badge; rear frame with spur hammer and
# rear sight (green dot); round trigger guard; dark grey grip with a grey insert and medallion; steel base plate.
# Original markings ("SR-JF0331", gear badges) replace the reference's text and compass marks.
# Run: blender -b --python build_hmb.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'hmb', 'assets_uc_hmb', 'hmb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 350, 0.27
C0 = (-0.17, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.5, 0.68, 0.16), C0), 'side': (rel(0.0, 1.05, 0.0), C0), 'rear': (rel(-0.5, 0.65, 0.18), C0),
         'right': (rel(0.5, -0.8, 0.14), C0), 'detail': (rel(0.16, 0.22, 0.05), (-0.25, 0, 0.02))}
GROUPS = {'upper': ['Shroud', 'Body', 'Decals'], 'lower': ['Frame', 'Grip', 'Guard', 'Cylinder'], 'attach': ['Trigger', 'Hammer', 'Fold']}
HW = 18.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
def V3(px, py, y=0.0): return Vector((X(px), y, Z(py)))
CZ = Z(255)

def materials():
    base_materials()
    M['od'] = worn('hmb_od', '#5a5c44', '#50523d', metal=0.35, rough=0.48, wear='#c0c0aa', wear_rough=0.28, edge=1.8, patch=0.7, scratch=1.0, dirt=0.8, seed=3001)
    M['gy'] = worn('hmb_gy', '#646c74', '#5a626a', metal=0.3, rough=0.48, wear='#b0b8be', wear_rough=0.3, edge=1.4, patch=0.4, scratch=0.6, dirt=0.5, seed=3003)
    M['tan'] = worn('hmb_tan', '#8c7a50', '#7e6d46', metal=0.2, rough=0.55, wear='#cfc09c', wear_rough=0.35, edge=1.6, patch=0.6, scratch=0.8, dirt=0.9, seed=3005)
    M['gm'] = worn('hmb_gm', '#5e6062', '#525456', metal=1.0, rough=0.36, wear='#aaacae', wear_rough=0.2, edge=1.5, patch=0.5, scratch=0.8, dirt=0.6, seed=3007)
    M['dk'] = worn('hmb_dk', '#3c4034', '#34382d', metal=0.3, rough=0.55, wear='#7a7e6c', wear_rough=0.35, edge=1.3, patch=0.4, scratch=0.6, dirt=0.6, seed=3009)
    M['gp'] = worn('hmb_gp', '#33383c', '#2c3034', metal=0.0, rough=0.6, wear='#5c6266', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.3, dirt=0.5, seed=3011)
    M['cu'] = worn('hmb_cu', '#b08048', '#987040', metal=1.0, rough=0.3, wear='#e8c090', edge=0.8, patch=0.3, scratch=0.3, dirt=0.4, seed=3013)
    M['wh'] = simple('hmb_white', '#e0e0d6', 0.5)
    M['led'] = simple('hmb_led', '#50ff60', 0.4, emit='#40ff50')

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
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.8) * cos(2 * pi * k / 24), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.8) * sin(2 * pi * k / 24)) for k in range(24)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.2))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.58 * cos(2 * pi * k / 24), Z(cy) + R * 0.58 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    out = [g, _flat_prism('ctr', [(X(cx) + R * 0.25 * cos(2 * pi * k / 4 + pi / 4) * (1 if k % 2 else 0.35), Z(cy) + R * 0.25 * sin(2 * pi * k / 4 + pi / 4) * (1 if k % 2 else 0.35)) for k in range(4)], 'Y', *yy(sgn, y, y + 0.2))]
    return [mat(o, m) for o in out]

# ------------------------------------------------------------------ grey shroud: top rib, front block, side cover
def build_shroud():
    rib = prism('Shroud', cp([(110, 110), (520, 100), (560, 80), (1085, 75), (1092, 108), (110, 125)], 3), 'Y', -HW - 2, HW + 2)
    for x0, x1 in ((600, 712), (780, 892)):
        cut(rib, _flat_prism('c', stadium(X((x0 + x1) / 2), Z(89), (x1 - x0) * MMPX, 9 * MMPX, 8), 'Y', -30, 30))
    parts = [mat(bevel(rib, 0.6, 2), M['gy'])]
    fb = prism('front', cp([(25, 130), (110, 110), (200, 112), (200, 312), (25, 312)], 6), 'Y', -HW - 2, HW + 2)
    cut(fb, prism('c', cp([(95, 160), (160, 160), (160, 285), (95, 285)], 4), 'Y', -HW - 6, HW + 6))
    parts.append(mat(bevel(fb, 0.8, 2), M['gy']))
    parts.append(mat(box('fcore', X(162), X(93), -4, 4, Z(287), Z(158)), M['dark']))
    for sgn in (1, -1):
        cv = prism('cover', cp([(192, 128), (610, 118), (612, 280), (195, 282)], 4), 'Y', *yy(sgn, HW, HW + 3.2))
        for x in (300, 535):
            kgroove(cv, [(x, 125), (x, 280)], sgn, HW + 3.2, 0.9, 0.6)
        kgroove(cv, [(200, 245), (608, 245)], sgn, HW + 3.2, 0.8, 0.6)
        parts.append(mat(bevel(cv, 0.5, 2), M['gy']))
        for cx, cy in ((260, 135), (585, 135), (260, 265), (590, 268)):
            parts.append(kplate([(cx - 6, cy - 6), (cx + 6, cy - 6), (cx + 6, cy + 6), (cx - 6, cy + 6)], sgn, HW + 3.2, 0.3, M['dark'], ch=1))
        for cx in (405, 460):
            parts.append(kplate([(cx - 2, 200), (cx + 2, 200), (cx + 2, 214), (cx - 2, 214)], sgn, HW + 3.2, 0.3, M['dark'], ch=0.5))
            parts.append(kplate([(cx - 7, 205), (cx + 7, 205), (cx + 7, 209), (cx - 7, 209)], sgn, HW + 3.2, 0.3, M['dark'], ch=0.5))
    rs = prism('rs', cp([(985, 75), (1080, 75), (1080, 40), (1060, 22), (1000, 22), (985, 40)], 2), 'Y', -8, 8)
    cut(rs, prism('c', cp([(1025, 18), (1040, 18), (1040, 40), (1025, 40)], 1), 'Y', -2, 2))
    parts.append(mat(bevel(rs, 0.4, 1), M['gm']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ olive body, tan brace + foot, muzzle, tubes
def build_body():
    b = prism('Body', cp([(110, 125), (820, 115), (825, 360), (760, 400), (300, 470), (200, 470), (200, 312), (110, 312)], 5), 'Y', -HW, HW)
    for sgn in (1, -1):
        cut(b, prism('c', cp([(660, 180), (760, 178), (760, 200), (660, 202)], 3), 'Y', *yy(sgn, HW - 3, HW + 2)))
        cut(b, prism('c', cp([(370, 285), (745, 228), (760, 240), (760, 300), (395, 330), (370, 320)], 4), 'Y', *yy(sgn, HW - 6, HW + 2)))
    parts = [mat(bevel(b, 0.8, 2), M['od'])]
    parts.append(mat(box('tcore', X(762), X(368), -HW + 6.5, HW - 6.5, Z(332), Z(226)), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(110, 150), (150, 140), (300, 440), (255, 445)], sgn, HW + 2, 2.0, M['tan'], ch=2))
        parts.extend(gear_badge(335, 305, sgn, HW, 8, M['wh']))
        for cx, cy in ((205, 435), (270, 475)):
            parts.append(kpin((cx, cy), sgn, HW + 2, 2.4, M['steel']))
        y = sgn * (HW - 3)
        for dz, rr in ((0, 2.4), (14, 2.0)):
            pts = [V3(370, 305 - dz * 0.2, y), V3(470, 300 - dz, y), V3(690, 290 - dz, y), V3(735, 255 - dz, y), V3(760, 245 - dz, y)]
            parts.append(tube_path('tube', pts, rr, M['cu'], 10))
        parts.append(kplate([(470, 290), (520, 288), (520, 322), (470, 324)], sgn, HW - 2, 3.0, M['gm'], ch=1))
    foot = prism('foot', cp([(50, 420), (200, 415), (300, 450), (285, 490), (100, 495), (55, 470)], 6), 'Y', -HW - 1, HW + 1)
    parts.append(mat(bevel(foot, 0.8, 2), M['tan']))
    mz = [(X(200), 0), (X(200), 11.5), (X(185), 11.5)]
    for k in range(6):
        x0 = 180 - 18 * k
        mz += [(X(x0), 12.5), (X(x0 - 10), 12.5), (X(x0 - 12), 11.5), (X(x0 - 18), 11.5)]
    mz += [(X(72), 11.5), (X(66), 13.5), (X(28), 13.5), (X(20), 12), (X(20), 4.5), (X(40), 4.5), (X(40), 0)]
    parts.append(mat(lathe('muzzle', mz, 40, (0, 0)), M['gm']))
    return join('Body', parts)

# ------------------------------------------------------------------ vented guard plate + folding grip
def build_guard():
    g = prism('Guard', smooth(PP([(300, 380), (360, 330), (600, 312), (612, 360), (610, 480), (560, 505), (330, 510), (300, 470)]), 1), 'Y', *yy(1, HW + 2, HW + 6))
    g2 = prism('g2', smooth(PP([(300, 380), (360, 330), (600, 312), (612, 360), (610, 480), (560, 505), (330, 510), (300, 470)]), 1), 'Y', *yy(-1, HW + 2, HW + 6))
    for o, sgn in ((g, 1), (g2, -1)):
        cs = []
        for k in range(9):
            cs.append(prism('c', smooth(PP([(350 + 28 * k, 440), (362 + 28 * k, 440), (362 + 28 * k, 495), (350 + 28 * k, 495)]), 1), 'Y', -40, 40))
        for cx in (420, 555):
            cs.append(cyl('c', P(cx, 425), 3.2, -40, 40, 'Y', 14))
            cs.append(cyl('c', P(cx, 412), 5.0, -40, 40, 'Y', 16))
        cut(o, *cs)
    parts = [mat(bevel(g, 0.7, 2), M['dk']), mat(bevel(g2, 0.7, 2), M['dk'])]
    for sgn in (1, -1):
        for cx, cy in ((420, 380), (555, 375)):
            parts.append(mat(bevel(cyl('scr', P(cx, cy), 5.5, *yy(sgn, HW + 6, HW + 8.5), 'Y', 20), 0.4, 1), M['gm']))
            parts.append(kplate([(cx - 1, cy - 4), (cx + 1, cy - 4), (cx + 1, cy + 4), (cx - 1, cy + 4)], sgn, HW + 8.5, 0.3, M['dark'], ch=0.2))
    return join('Guard', parts)

def build_fold():
    f = prism('Fold', cp([(188, 495), (270, 495), (265, 660), (215, 665), (188, 640)], 6), 'Y', -5, 5)
    cut(f, prism('c', cp([(218, 522), (242, 522), (242, 640), (218, 640)], 3), 'Y', -10, 10))
    parts = [mat(bevel(f, 0.6, 2), M['gm'])]
    for sgn in (1, -1):
        for k in range(8):
            kgroove(f, [(250, 520 + 16 * k), (262, 520 + 16 * k)], sgn, 5, 0.6, 0.4)
    return join('Fold', parts)

# ------------------------------------------------------------------ frame, cylinder, hammer, grip
FRAME = [(810, 115), (1092, 105), (1180, 150), (1200, 200), (1110, 360), (1060, 400), (1060, 510), (1000, 510), (850, 500), (830, 440), (760, 400), (825, 360)]
def build_frame():
    f = prism('Frame', cp(FRAME, 6), 'Y', -HW, HW)
    cut(f, prism('c', cp([(840, 135), (1085, 130), (1088, 368), (845, 368)], 4), 'Y', -HW - 4, HW + 4),
        prism('c', smooth(PP([(880, 395), (1020, 390), (1040, 430), (1020, 480), (920, 490), (875, 450)]), 1), 'Y', -HW - 4, HW + 4))
    parts = [mat(bevel(f, 0.8, 2), M['od'])]
    parts.append(mat(cyl('crane', (0, CZ), 4.5, X(1090), X(830), 'X', 16), M['steel']))
    for sgn in (1, -1):
        parts.append(kplate([(790, 128), (835, 128), (838, 210), (795, 210)], sgn, HW, 3.0, M['gm'], ch=2))     # latch
        parts.append(kplate([(1095, 280), (1112, 280), (1112, 296), (1095, 296)], sgn, HW, 1.2, M['gm'], ch=1))
        parts.extend(gear_badge(1140, 212, sgn, HW, 8, M['wh']))
    return join('Frame', parts)

def build_cylinder():
    R = 29.0
    oct8 = [(R * cos(pi / 8 + k * pi / 4), CZ + R * sin(pi / 8 + k * pi / 4)) for k in range(8)]
    c = prism('Cylinder', chamfer_poly(oct8, 2), 'X', X(1080), X(848))
    cs = []
    for k in range(8):
        a = pi / 8 + k * pi / 4 + pi / 8
        cs.append(_flat_prism('c', [(r * cos(a) + w * -sin(a), CZ + r * sin(a) + w * cos(a)) for r, w in ((R - 5, -3.5), (R + 3, -3.5), (R + 3, 3.5), (R - 5, 3.5))], 'X', X(1050), X(960)))
    cut(c, *cs)
    parts = [mat(bevel(c, 0.6, 2), M['gm'])]
    for sgn in (1, -1):
        parts.extend(gear_badge(1050, 225, sgn, R * cos(pi / 8) - 0.1, 9, M['wh']))
    return join('Cylinder', parts)

GRIP = [(1110, 360), (1190, 205), (1240, 250), (1278, 550), (1272, 640), (1110, 645), (1092, 560), (1080, 440)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -HW + 1, HW + 1)
    parts = [mat(bevel(g, 1.6, 3), M['gp'])]
    for sgn in (1, -1):
        parts.append(kplate([(1170, 345), (1235, 335), (1262, 560), (1190, 590), (1160, 470)], sgn, HW + 1, 0.8, M['gy'], ch=8))
        parts.append(mat(bevel(cyl('med', P(1228, 475), 6, *yy(sgn, HW + 1.8, HW + 3), 'Y', 24), 0.3, 1), M['gm']))
    parts.append(mat(bevel(prism('base', cp([(1100, 640), (1280, 640), (1282, 690), (1110, 690)], 4), 'Y', -HW, HW + 2), 0.6, 2), M['gm']))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Body'] = build_body(); O['Guard'] = build_guard(); O['Fold'] = build_fold(); log('front')
    O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder(); O['Grip'] = build_grip(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(975, 400), (992, 400), (1000, 430), (994, 470), (982, 470), (984, 430)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    O['Hammer'] = mat(bevel(prism('Hammer', smooth(PP([(1092, 110), (1110, 70), (1130, 58), (1145, 72), (1130, 90), (1120, 130), (1095, 130)]), 1), 'Y', -4, 4), 0.4, 2), M['gm'])
    O['Glow'] = mat(cyl('Glow', P(1032, 30), 2.4, -2.5, 2.5, 'Y', 12), M['led'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('SR-JF0331', 38), lambda u, v, s=sgn: (X(780) - s * u, s * (HW + 0.15), Z(165) + v)))
        d.append(place(text_mesh('HAMBURGER', 36), lambda u, v, s=sgn: (X(590) - s * u, s * (HW + 3.35), Z(232) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(1032), 1), round(Z(36), 1))
    return finish(O, 'TheHamburger', dict(Decals='Body', Glow='Shroud'), {'Trigger': P3(984, 400), 'Hammer': P3(1100, 125), 'Cylinder': P3(965, 255), 'Fold': P3(230, 495)})

run(build_all, 'hmb')
