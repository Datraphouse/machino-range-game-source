# THE BALBOA shrouded heavy revolver (Uncommon Grade). Ref: Uncommon Grade/The Balboa.jpg (single front-left 3/4 photo; columns
# squashed about the bore by 0.72 -> 1.0 to remove the near-muzzle perspective, crop 10,30 -> refs/uncommon/bal_grid.png).
# Muzzle face px 5, bore y 205. Scale: 1325 px -> 330 mm -> 0.25 mm/px.
# Identity: long olive box shroud with a stepped full-length top rail and lightening windows, thick front cap with protruding muzzle,
# side rail segment and screws, under-barrel light (hex head, bezel ring, ribbed body, finned tail) on a clamp block, grey lower rail
# with teeth and a sling loop, grey mid frame with chevron mark, open frame window showing a fluted cylinder, top strap with rear sight
# and spur hammer, rear block with a warning label, squared trigger guard, grey textured grip. Original markings ("JF-BAL-03",
# "MODEL HC-JF", gear badge) replace the reference's logo and text.
# Run: blender -b --python build_bal.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'bal', 'assets_uc_bal', 'bal.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 205, 0.25
C0 = (-0.17, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.5, 0.68, 0.16), C0), 'side': (rel(0.0, 1.05, 0.0), C0), 'rear': (rel(-0.5, 0.65, 0.18), C0),
         'right': (rel(0.5, -0.8, 0.14), C0), 'detail': (rel(0.16, 0.22, 0.05), (-0.24, 0, 0.0))}
GROUPS = {'upper': ['Shroud', 'Light', 'Decals'], 'lower': ['Frame', 'Grip', 'Cylinder'], 'attach': ['Trigger', 'Hammer']}
HW = 17.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
LZ = Z(310)                                                           # light axis
CZ = Z(205)                                                           # cylinder axis

def materials():
    base_materials()
    M['od'] = worn('bal_od', '#5c5e4a', '#525442', metal=0.45, rough=0.45, wear='#bcbcac', wear_rough=0.25, edge=1.6, patch=0.6, scratch=1.0, dirt=0.7, seed=2901)
    M['gm'] = worn('bal_gm', '#5a5c5e', '#4e5052', metal=1.0, rough=0.38, wear='#a8aaac', wear_rough=0.2, edge=1.5, patch=0.5, scratch=0.8, dirt=0.6, seed=2903)
    M['gy'] = worn('bal_gy', '#4a5258', '#40484e', metal=0.0, rough=0.6, wear='#7e868c', wear_metal=0.0, wear_rough=0.5, edge=1.0, patch=0.3, scratch=0.4, dirt=0.5, seed=2905)
    M['blk'] = worn('bal_blk', '#25282a', '#1f2224', metal=0.0, rough=0.75, wear='#4a4e50', wear_metal=0.0, wear_rough=0.6, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=2907)
    M['wh'] = simple('bal_white', '#e0e0d8', 0.5)
    M['lens'] = simple('bal_lens', '#c8dce8', 0.05, emit='#a0c0ff')

def gear_badge(cx, cy, sgn, y, R, m):
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.8) * cos(2 * pi * k / 24), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.8) * sin(2 * pi * k / 24)) for k in range(24)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.2))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.58 * cos(2 * pi * k / 24), Z(cy) + R * 0.58 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    return [mat(g, m)]

# ------------------------------------------------------------------ shroud, top rail, front cap, side rail
def build_shroud():
    s = prism('Shroud', cp([(95, 112), (850, 100), (850, 255), (95, 258)], 3), 'Y', -HW, HW)
    for sgn in (1, -1):
        for x0, x1 in ((105, 190), (210, 292), (302, 390), (405, 470)):
            cut(s, prism('c', cp([(x0, 128), (x1, 126), (x1, 140), (x0, 142)], 2), 'Y', *yy(sgn, HW - 4, HW + 2)))
        kgroove(s, [(110, 168), (840, 160)], sgn, HW, 0.7, 0.5)
    parts = [mat(bevel(s, 0.6, 2), M['od'])]
    parts.append(mat(box('score', X(472), X(103), -HW + 4.3, HW - 4.3, Z(142), Z(126)), M['dark']))
    rail = box('rail', X(965), X(90), -8, 8, Z(105), Z(95))
    parts.append(mat(bevel(rail, 0.4, 1), M['gm']))
    for k in range(29):
        x0 = 100 + 30 * k
        parts.append(mat(box('rt', X(x0 + 16), X(x0), -9, 9, Z(95), Z(86)), M['gm']))
    cap = prism('cap', cp([(40, 118), (100, 112), (100, 372), (40, 372)], 3), 'Y', -HW - 1, HW + 1)
    cut(cap, cyl('c', (0, 0), 5.5, X(110), X(0), 'X', 20))
    parts.append(mat(bevel(cap, 0.7, 2), M['gm']))
    parts.append(mat(lathe('mz', [(X(42), 5.5), (X(42), 8), (X(8), 8), (X(5), 7), (X(5), 5.5)], 32, (0, 0)), M['gm']))
    parts.append(mat(bevel(prism('fs', cp([(98, 95), (122, 95), (122, 75), (102, 75)], 1), 'Y', -2.5, 2.5), 0.3, 1), M['gm']))   # front post
    for sgn in (1, -1):
        sr = prism('srail', cp([(130, 200), (340, 198), (340, 252), (130, 254)], 2), 'Y', *yy(sgn, HW, HW + 4))
        parts.append(mat(bevel(sr, 0.4, 1), M['gm']))
        for k in range(6):
            parts.append(mat(box('st', X(150 + 32 * k + 16), X(150 + 32 * k), *yy(sgn, HW + 4, HW + 6), Z(250), Z(202)), M['gm']))
        for cx, cy in ((160, 232), (515, 212)):
            parts.append(mat(bevel(cyl('scr', P(cx, cy), 4.0, *yy(sgn, HW, HW + 5.6), 'Y', 16), 0.3, 1), M['blk']))
        parts.extend(gear_badge(770, 212, sgn, HW, 8.5, M['wh']))
    # lower rail under the shroud
    lr = prism('lrail', cp([(40, 362), (590, 362), (590, 372), (40, 372)], 1.5), 'Y', -9, 9)
    parts.append(mat(bevel(prism('spine', cp([(40, 255), (590, 255), (590, 268), (40, 268)], 1.5), 'Y', -HW + 2, HW - 2), 0.4, 1), M['gm']))
    for x0 in (40, 575):
        parts.append(mat(bevel(prism('post', cp([(x0, 255), (x0 + 15, 255), (x0 + 15, 372), (x0, 372)], 1.5), 'Y', -10, 10), 0.4, 1), M['gm']))
    parts.append(mat(bevel(lr, 0.5, 2), M['gm']))
    for k in range(17):
        parts.append(mat(box('lt', X(70 + 30 * k + 16), X(70 + 30 * k), -9, 9, Z(386), Z(370)), M['gm']))
    loop = lathe('loop', [(X(1), 2.5), (X(1), 5), (X(-1), 5), (X(-1), 2.5)], 20, (0, 0))
    loop.rotation_euler = (0, pi / 2, 0); loop.location = (X(135), 0, Z(440))
    parts.append(mat(loop, M['gm']))
    parts.append(mat(bevel(box('lb', X(150), X(118), -4, 4, Z(430), Z(385)), 0.4, 1), M['blk']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ under-barrel light
def build_light():
    head = prism('Light', [(13.5 * cos(k * pi / 3 + pi / 6), LZ + 13.5 * sin(k * pi / 3 + pi / 6)) for k in range(6)], 'X', X(245), X(100))
    cut(head, cyl('c', (0, LZ), 9.5, X(110), X(90), 'X', 28))
    parts = [mat(bevel(head, 0.8, 2), M['gm'])]
    parts.append(mat(cyl('lens', (0, LZ), 9.6, X(108), X(106), 'X', 28), M['lens']))
    parts.append(mat(lathe('bez', [(X(275), 0), (X(275), 14), (X(255), 14), (X(255), 0)], 8, (0, LZ)), M['gm']))
    prof = [(X(545), 0), (X(545), 11)]
    for k in range(6):
        x0 = 540 - 45 * k
        prof += [(X(x0), 11.5), (X(x0 - 30), 11.5), (X(x0 - 32), 10.5), (X(x0 - 43), 10.5)]
    prof += [(X(270), 11), (X(270), 0)]
    parts.append(mat(lathe('body', prof, 36, (0, LZ)), M['od']))
    tail = lathe('tail', [(X(660), 0), (X(660), 8), (X(650), 9.5), (X(548), 9.5), (X(545), 0)], 36, (0, LZ))
    for k in range(6):
        a = 2 * pi * k / 6
        cut(tail, box('c', X(640), X(570), 8.5 * cos(a) - 1.4, 8.5 * cos(a) + 1.4, LZ + 8.5 * sin(a) - 1.4, LZ + 8.5 * sin(a) + 1.4))
    parts.append(mat(bevel(tail, 0.4, 1), M['gm']))
    clamp = prism('clamp', cp([(340, 175), (545, 175), (545, 245), (520, 262), (365, 262), (340, 245)], 3), 'Y', -HW - 2, HW + 2)
    parts.append(mat(bevel(clamp, 0.6, 2), M['gm']))
    for sgn in (1, -1):
        for cx in (382, 490):
            parts.append(mat(bevel(cyl('cs', P(cx, 258), 3.0, *yy(sgn, HW + 1, HW + 3.4), 'Y', 12), 0.2, 1), M['blk']))
        for k in range(3):
            parts.append(kplate([(395 + 40 * k, 330), (420 + 40 * k, 330), (420 + 40 * k, 350), (395 + 40 * k, 350)], sgn, 11.3, 0.6, M['gm'], ch=2))
    return join('Light', parts)

# ------------------------------------------------------------------ frame with cylinder window, top strap, rear block, guard
FRAME = [(585, 255), (850, 255), (850, 95), (1100, 92), (1150, 100), (1270, 140), (1272, 250), (1245, 290), (1085, 330), (850, 360), (585, 360)]
def build_frame():
    f = prism('Frame', cp(FRAME, 3), 'Y', -HW - 1, HW + 1)
    cut(f, prism('c', cp([(862, 108), (1098, 106), (1098, 312), (862, 312)], 4), 'Y', -HW - 4, HW + 4))
    for sgn in (1, -1):
        kgroove(f, [(600, 300), (840, 300)], sgn, HW + 1, 0.8, 0.5)
        kgroove(f, [(1110, 140), (1110, 320)], sgn, HW + 1, 0.8, 0.5)
    parts = [mat(bevel(f, 0.7, 2), M['od'])]
    parts.append(mat(cyl('crane', (0, CZ), 4.0, X(1100), X(860), 'X', 16), M['steel']))
    for sgn in (1, -1):
        parts.append(kplate([(590, 300), (850, 300), (850, 356), (590, 356)], sgn, HW + 1, 0.6, M['gy'], ch=2))
        for k, dy in enumerate((0, 8)):
            parts.append(kplate([(765, 332 - dy), (775, 322 - dy), (785, 332 - dy), (781, 335 - dy), (775, 328 - dy), (769, 335 - dy)], sgn, HW + 1.6, 0.3, M['wh'], ch=0.2))
        parts.append(kplate([(1160, 175), (1222, 175), (1222, 245), (1160, 245)], sgn, HW + 1, 0.5, M['gy'], ch=2))
        tri = _flat_prism('tri', [(X(1191) - 5, Z(232)), (X(1191) + 5, Z(232)), (X(1191), Z(196))], 'Y', *yy(sgn, HW + 1.5, HW + 1.7))
        parts.append(mat(tri, M['wh']))
        parts.append(kplate([(1125, 215), (1150, 215), (1150, 230), (1125, 230)], sgn, HW + 1, 1.2, M['gm'], ch=1))
        for cx, cy in ((905, 355), (745, 278)):
            parts.append(kpin((cx, cy), sgn, HW + 1, 1.8, M['steel']))
    rs = prism('rs', cp([(935, 92), (1000, 92), (1000, 62), (985, 50), (950, 50), (935, 62)], 2), 'Y', -9, 9)
    cut(rs, prism('c', cp([(962, 48), (974, 48), (974, 66), (962, 66)], 1), 'Y', -2, 2))
    parts.append(mat(bevel(rs, 0.4, 1), M['gm']))
    gd = prism('gd', cp([(840, 330), (1080, 325), (1085, 455), (1055, 468), (930, 468), (900, 440), (840, 420)], 6), 'Y', -6, 6)
    cut(gd, prism('c', smooth(PP([(925, 365), (1060, 360), (1062, 440), (1040, 450), (945, 450), (925, 425)]), 1), 'Y', -9, 9))
    parts.append(mat(bevel(gd, 0.6, 2), M['od']))
    return join('Frame', parts)

def build_cylinder():
    R = 23.0
    c = cyl('Cylinder', (0, CZ), R, X(1092), X(870), 'X', 48)
    cs = []
    for k in range(6):
        a = 2 * pi * k / 6
        cs.append(_flat_prism('c', [(r * cos(a) + w * -sin(a), CZ + r * sin(a) + w * cos(a)) for r, w in ((R - 3.5, -4), (R + 2, -4), (R + 2, 4), (R - 3.5, 4))], 'X', X(1040), X(905)))
        cs.append(cyl('c', (14 * cos(a + pi / 6), CZ + 14 * sin(a + pi / 6)), 5.2, X(880), X(860), 'X', 16))
    cut(c, *cs)
    parts = [mat(bevel(c, 0.6, 2), M['gm'])]
    parts.append(mat(lathe('cr', [(X(1094), 0), (X(1094), R - 2), (X(1080), R - 1), (X(1080), 0)], 48, (0, CZ)), M['gm']))
    return join('Cylinder', parts)

GRIP = [(1080, 330), (1250, 270), (1302, 350), (1332, 640), (1310, 680), (1225, 692), (1150, 690), (1112, 480)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -HW + 1, HW - 1)
    for sgn in (1, -1):
        for k in range(10):
            kgroove(g, [(1160 + 3 * k, 480 + 18 * k), (1185 + 3 * k, 480 + 18 * k)], sgn, HW - 1, 0.8, 0.5)
    parts = [mat(bevel(g, 1.4, 3), M['gy'])]
    for sgn in (1, -1):
        parts.append(kplate([(1180, 440), (1275, 425), (1315, 650), (1220, 665)], sgn, HW - 1, 0.8, M['blk'], ch=4))
        for pts in ([(1190, 470), (1240, 450), (1250, 520), (1200, 540)], [(1215, 560), (1290, 520), (1300, 600), (1230, 620)]):
            parts.append(kplate(pts, sgn, HW - 0.2, 0.3, M['gy'], ch=2))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Light'] = build_light(); log('front')
    O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder(); O['Grip'] = build_grip(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1005, 368), (1022, 368), (1032, 400), (1028, 440), (1016, 442), (1018, 400)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    O['Hammer'] = mat(bevel(prism('Hammer', smooth(PP([(1120, 108), (1150, 102), (1175, 72), (1200, 66), (1198, 80), (1170, 100), (1160, 125), (1125, 128)]), 1), 'Y', -4, 4), 0.4, 2), M['gm'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF-BAL-03', 40), lambda u, v, s=sgn: (X(715) - s * u, s * (HW + 0.15), Z(205) + v)))
        d.append(place(text_mesh('MODEL HC-JF', 28), lambda u, v, s=sgn: (X(715) - s * u, s * (HW + 0.15), Z(220) + v)))
        d.append(place(text_mesh('THE BALBOA', 26), lambda u, v, s=sgn: (X(1165) - s * u, s * (HW + 1.65), Z(255) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(968), 1), round(Z(70), 1))
    return finish(O, 'TheBalboa', dict(Decals='Shroud'), {'Trigger': P3(1014, 368), 'Hammer': P3(1140, 120), 'Cylinder': P3(980, 205)})

run(build_all, 'bal')
