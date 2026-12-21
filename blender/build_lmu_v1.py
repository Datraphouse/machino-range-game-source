# LEAD MULCHER ("RAIN LEAD!") drum-fed machine gun (Uncommon Grade). Ref: Uncommon Grade/Lead Mulcher ref.jpg (left profile, rotated)
# + Lead Mulcher.jpg (3/4). Traced on refs/uncommon/lmu_grid.png (crop 55,10-305,600, rotated 90 CCW, x2). Muzzle left, upper bore y 168.
# Scale: 1141 px muzzle -> butt = 1084 mm (DNA 'long' band). Drum: the side view shows a rounded box and the 3/4 a round face,
# so it is a cylinder on the bore axis (172 mm) hanging under the feed window; belt of rounds climbs from it into the receiver.
# Run: blender -b --python build_lmu.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'lmu', 'assets_uc_lmu', 'lmu.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2

PX0, PY0, MMPX = 25, 168, 0.95
C0 = (-0.55, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.7, 2.2, 0.55), C0), 'side': (rel(0.0, 3.4, 0.0), C0), 'rear': (rel(-1.7, 2.0, 0.65), C0),
         'right': (rel(1.7, -2.6, 0.5), C0), 'detail': (rel(0.25, 0.75, 0.12), (-0.66, 0, -0.05))}
GROUPS = {'upper': ['Shroud', 'Front', 'Receiver', 'Optic', 'Decals'], 'lower': ['Lower', 'Stock', 'Grip', 'Rail'], 'attach': ['Mag', 'Trigger', 'Bolt', 'Cover']}
HW = 30.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
BZ = 0.0
def cp(pts, ch): return chamfer_poly(PP(pts), ch)

def materials():
    base_materials()
    M['od'] = worn('lmu_od', '#4f5036', '#43442e', metal=0.3, rough=0.52, wear='#9a988a', edge=2.2, patch=0.45, scratch=1.0, dirt=0.95, pits=0.2, seed=701)
    M['od2'] = worn('lmu_od2', '#5a5b3f', '#4c4d35', metal=0.3, rough=0.5, wear='#a29f90', edge=2.0, patch=0.4, scratch=0.9, dirt=0.85, seed=703)
    M['glass'] = simple('GLASS', '#8a1010', rough=0.05)
    M['gm'] = worn('lmu_gm', '#343637', '#2a2c2d', metal=0.85, rough=0.45, wear='#86888a', wear_rough=0.25, edge=1.5, patch=0.4, scratch=1.0, dirt=0.9, pits=0.4, seed=705)

# ------------------------------------------------------------------ twin muzzles (upper main + lower), dark front cap
def build_front():
    parts = []
    for bz, r, x0 in ((BZ, 11.5, 25), (Z(213), 10.5, 32)):
        mz = lathe('mz', [(X(x0), 0), (X(x0), r), (X(62), r), (X(62), 0)], 24, (0, bz))
        cut(mz, cyl('c', (0, bz), r - 4.5, X(70), X(10), 'X', 18))
        for i in range(3):                                         # ported brake holes (side)
            cut(mz, box('c', X(x0 + 10 + 9 * i + 5), X(x0 + 10 + 9 * i), -r - 3, r + 3, bz - 3, bz + 3))
        parts.append(mat(bevel(mz, 0.5, 1), M['dark']))
        parts.append(mat(lathe('cl', [(X(60), 0), (X(60), r + 3.5), (X(86), r + 3.5), (X(86), 0)], 12, (0, bz)), M['gm']))
    f = prism('Front', cp([(82, 132), (122, 128), (122, 276), (96, 276), (82, 252)], 4), 'Y', -HW - 1, HW + 1)
    cut(f, cyl('c', (0, BZ), 8, X(90), X(70), 'X', 16), cyl('c', (0, Z(213)), 7, X(90), X(70), 'X', 16))
    parts.append(mat(bevel(f, 1.6, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(kpin((100, 200), sgn, HW + 1.0, 3.2, M['steel']))
        parts.append(kplate([(86, 140), (118, 140), (118, 190), (86, 190)], sgn, HW + 0.8, 1.2, M['gm'], ch=3, rim=1.4, depth=0.6))
    return join('Front', parts)

# ------------------------------------------------------------------ olive barrel shroud: hole row, twin grooves, front window
def build_shroud():
    s = plof('Shroud', [(118, 128), (180, 124), (545, 124)], [(118, 240), (545, 240)], HW, 118, 545, 36, 28, 0.2)
    cs = []
    for sgn in (1, -1):
        for i in range(12):
            cs.append(cyl('c', P(306 + 18.5 * i, 150), 4.6, *yy(sgn, HW - 6, HW + 6), 'Y', 14))
        for i in range(5):                                         # lower cooling slots
            cs.append(box('c', X(345 + 28 * i + 12), X(345 + 28 * i), *yy(sgn, HW - 6, HW + 6), Z(226), Z(206)))
    cut(s, *cs)
    for sgn in (1, -1):
        kgroove(s, [(285, 170), (530, 170)], sgn, HW, 3.0, 1.4)
        kgroove(s, [(285, 185), (530, 185)], sgn, HW, 3.0, 1.4)
        kgroove(s, [(245, 128), (245, 240)], sgn, HW, 1.4, 1.0)
        kgroove(s, [(150, 200), (540, 200)], sgn, HW, 1.4, 1.0)
    parts = [mat(bevel(s, 1.6, 2), M['od'])]
    parts.append(mat(bevel(box('core', X(540), X(340), -HW + 8, HW - 8, Z(232), Z(200)), 0.8, 2), M['dark']))
    for sgn in (1, -1):
        pk = kplate([(166, 150), (236, 150), (226, 196), (166, 196)], sgn, HW - 0.2, 1.4, M['od2'], ch=4, rim=2.0, depth=0.9)
        parts.append(pk)
        parts.append(kplate([(140, 136), (150, 136), (150, 236), (140, 236)], sgn, HW - 0.2, 1.0, M['gm'], ch=0))
        parts.append(kplate([(190, 222), (240, 222), (240, 228), (190, 228)], sgn, HW - 0.2, 1.0, M['dark'], ch=0))
        parts.append(kplate([(258, 222), (320, 222), (320, 228), (258, 228)], sgn, HW - 0.2, 1.0, M['dark'], ch=0))
    parts.append(mat(bevel(box('tab', X(306), X(272), -10, 10, Z(124), Z(118)), 0.6, 2), M['gm']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ dark lower rail with chamfered nose, gas block, cable, grip pad
def build_rail():
    r = prism('Rail', cp([(100, 240), (420, 240), (420, 268), (130, 276), (106, 262)], 4), 'Y', -HW + 2, HW - 2)
    parts = [mat(bevel(r, 1.4, 2), M['gm'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('pv', P(135, 256), 6, *yy(sgn, HW - 2, HW + 0.5), 'Y', 18), 0.5, 2), M['steel']))
    gb = prism('gb', cp([(420, 238), (486, 238), (486, 292), (420, 292)], 4), 'Y', -18, 18)
    parts.append(mat(bevel(gb, 1.2, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('fit', P(445, 263), 9, *yy(sgn, 18, 22), 'Y', 20), 0.6, 2), M['steel']))
    # braided pipe: fitting -> up into the receiver
    pts = [P(445, 263), P(470, 262), P(500, 250), P(525, 246), P(548, 238)]
    for a, b in zip(pts, pts[1:]):
        d = Vector((b[0] - a[0], 0, b[1] - a[1])); ang = atan2(d.z, d.x)
        c = lathe('pipe', [(0, 0), (0, 4.2), (d.length, 4.2), (d.length, 0)], 12)
        for v in c.data.vertices:
            x, y, z = v.co.x, v.co.y, v.co.z
            v.co.x, v.co.y, v.co.z = a[0] + x * cos(ang) - z * sin(ang), HW - 6 + y, a[1] + x * sin(ang) + z * cos(ang)
        parts.append(mat(c, M['hose']))
    pad = prism('pad', cp([(486, 250), (622, 250), (622, 304), (486, 304)], 6), 'Y', -24, 24)        # ribbed fore-grip pad
    cut(pad, *[box('c', X(500 + 8 * k + 4), X(500 + 8 * k), *yy(s, 21, 30), Z(298), Z(270)) for k in range(14) for s in (1, -1)])
    parts.append(mat(bevel(pad, 1.4, 2), M['rubber']))
    parts.append(mat(bevel(box('padtop', X(622), X(486), -20, 20, Z(254), Z(238)), 0.8, 2), M['gm']))
    return join('Rail', parts)

# ------------------------------------------------------------------ receiver: dark core, olive side armour, feed window, rear sight
def build_receiver():
    r = plof('Receiver', [(540, 124), (627, 92), (660, 62), (800, 62), (930, 84), (960, 100)], [(540, 240), (627, 245), (808, 245), (960, 240)],
             [(540, HW), (630, HW + 4), (960, HW + 2)], 540, 960, 40, 28, 0.2)
    cut(r, prism('c', cp([(676, 82), (800, 82), (800, 262), (676, 262)], 4), 'Y', *yy(1, HW - 14, HW + 10)))     # feed window (left)
    for sgn in (1, -1):
        kgroove(r, [(810, 155), (955, 155)], sgn, HW + 2, 1.4, 1.0)
    parts = [mat(bevel(r, 1.6, 2), M['gm'])]
    parts.append(mat(bevel(box('wcore', X(800), X(676), -HW + 14, HW - 16, Z(262), Z(82)), 0.8, 2), M['dark']))
    parts.append(mat(bevel(box('rail', X(800), X(670), -11, 11, Z(62), Z(54)), 0.4, 1), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(548, 128), (650, 128), (650, 196), (548, 196)], sgn, HW + 1.6, 2.0, M['od'], ch=6))          # RAIN LEAD! plate
        parts.append(kplate([(805, 66), (920, 88), (930, 160), (805, 160)], sgn, HW + 1.6, 1.6, M['od'], ch=6))            # rear armour
        parts.append(kplate([(630, 200), (676, 200), (676, 240), (630, 240)], sgn, HW + 2.6, 1.2, M['gm'], ch=3))
        for c in ((556, 134), (556, 190), (912, 150), (816, 150)):
            parts.append(kpin(c, sgn, HW + 3.6, 2.4, M['steel']))
    # window frame (left side only, the right shows the cover plate)
    fr = _flat_prism('wf', cp([(668, 76), (808, 76), (808, 262), (668, 262)], 4), 'Y', HW + 2, HW + 4.6)
    cut(fr, _flat_prism('c', cp([(678, 84), (798, 84), (798, 254), (678, 254)], 3), 'Y', HW, HW + 8))
    parts.append(mat(bevel(fr, 0.6, 2), M['gm']))
    parts.append(kplate([(676, 84), (800, 84), (800, 254), (676, 254)], -1, HW + 2, 1.6, M['gm'], ch=4, rim=2.0, depth=0.8))
    # rear aperture sight
    parts.append(mat(bevel(box('rsb', X(762), X(720), -9, 9, Z(64), Z(56)), 0.5, 2), M['dark']))
    ring = cyl('ring', P(741, 45), 12, -2.6, 2.6, 'Y', 28); cut(ring, cyl('c', P(741, 45), 7, -5, 5, 'Y', 24))
    parts.append(mat(bevel(ring, 0.4, 2), M['dark']))
    return join('Receiver', parts)

# ------------------------------------------------------------------ laser/sight module ahead of the receiver (front post on top)
def build_optic():
    m = prism('Optic', cp([(488, 70), (627, 64), (627, 122), (496, 122), (488, 112)], 4), 'Y', -22, 22)
    parts = [mat(bevel(m, 1.2, 2), M['gm'])]
    parts.append(mat(lathe('lens', [(X(486), 0), (X(486), 12), (X(498), 12), (X(498), 0)], 24, (0, Z(92))), M['dark']))
    parts.append(mat(cyl('lg', (0, Z(92)), 8, X(488), X(484), 'X', 24), M['glass']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(552, 92), 11, *yy(sgn, 22, 26), 'Y', 24), 0.8, 2), M['dark']))
        parts.append(mat(bevel(cyl('kn2', P(600, 100), 6, *yy(sgn, 22, 25), 'Y', 16), 0.6, 2), M['dark']))
    fs = prism('fs', cp([(510, 66), (532, 66), (530, 50), (512, 50)], 1), 'Y', -6, 6)
    parts.append(mat(bevel(fs, 0.5, 1), M['dark']))
    parts.append(mat(bevel(box('post', X(522.5), X(519.5), -1.2, 1.2, Z(52), Z(45)), 0.2, 1), M['dark']))   # tip at the aperture centre (y 45)
    return join('Optic', parts)

def build_lower():
    lw = prism('Lower', cp([(800, 232), (960, 232), (960, 252), (900, 262), (830, 262), (808, 280), (800, 280)], 4), 'Y', -HW + 4, HW - 4)
    parts = [mat(bevel(lw, 1.4, 2), M['gm'])]
    g = prism('guard', cp([(806, 258), (806, 282), (846, 282), (846, 274), (814, 274), (814, 258)], 1), 'Y', -5, 5)
    parts.append(mat(bevel(g, 0.8, 2), M['gm']))
    return join('Lower', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(834, 250), (900, 240), (912, 300), (926, 368), (920, 386), (856, 390), (858, 372), (842, 300)]), 1), 'Y', -16, 16)
    for sgn in (1, -1):
        cut(g, prism('c', PP([(856, 270), (896, 266), (910, 360), (870, 364)]), 'Y', *yy(sgn, 14, 20)))
    parts = [mat(bevel(g, 2.4, 3), M['rubber'])]
    for sgn in (1, -1):
        p = prism('gp', PP([(860, 274), (893, 270), (905, 356), (873, 360)]), 'Y', *yy(sgn, 13.4, 14.8))
        cut(p, *[box('c', X(x + 3), X(x), *yy(sgn, 14, 16), Z(362), Z(268)) for x in range(864, 904, 7)])
        parts.append(mat(bevel(p, 0.3, 1), M['dark']))
    return join('Grip', parts)

def build_stock():
    s = prism('Stock', cp([(935, 100), (1095, 112), (1100, 270), (1044, 268), (1010, 200), (935, 200)], 6), 'Y', -HW + 6, HW - 6)
    cut(s, prism('c', cp([(1030, 160), (1090, 160), (1090, 250), (1056, 250)], 4), 'Y', -40, 40))       # skeleton hole
    parts = [mat(bevel(s, 1.8, 2), M['gm'])]
    for sgn in (1, -1):
        parts.append(kplate([(935, 103), (1092, 114), (1092, 152), (935, 152)], sgn, HW - 6.2, 2.4, M['od'], ch=6))    # olive comb
        parts.append(kpin((1070, 140), sgn, HW - 3.6, 2.4, M['steel']))
    bp = prism('butt', cp([(1094, 114), (1160, 116), (1168, 126), (1168, 262), (1160, 272), (1094, 272)], 4), 'Y', -HW + 2, HW - 2)
    cut(bp, *[box('c', X(1172), X(1162), -HW, HW, Z(130 + 12 * k + 5), Z(130 + 12 * k)) for k in range(11)])   # serrated rear edge
    parts.append(mat(bevel(bp, 1.4, 2), M['gm']))
    return join('Stock', parts)

# ------------------------------------------------------------------ drum (cylinder on the bore axis) + belt of rounds into the window
DZ = Z(342)
def build_mag():
    R = (439 - 244) * MMPX / 2
    d = lathe('Mag', [(X(802), 0), (X(802), R - 6), (X(798), R), (X(634), R), (X(630), R - 6), (X(630), 0)], 48, (0, DZ))
    cut(d, prism('c', [(-R * 0.55, DZ - 8), (R * 0.55, DZ + R * 0.45), (R * 0.55, DZ + R * 0.45 + 14), (-R * 0.55, DZ + 6)], 'X', X(640), X(625)))  # diagonal slot on the face
    parts = [mat(bevel(d, 1.4, 2), M['gm'])]
    for x0 in (640, 700, 760):
        parts.append(mat(lathe('band', [(X(x0 + 6), 0), (X(x0 + 6), R + 1.2), (X(x0), R + 1.2), (X(x0), 0)], 48, (0, DZ)), M['dark']))
    for sgn in (1, -1):                                            # flat side plates (the ref's rounded-box side face)
        parts.append(mat(bevel(box('sp', X(790), X(642), *yy(sgn, R * 0.62, R * 0.62 + 2), DZ - R * 0.62, DZ + R * 0.45), 1.0, 2), M['gm']))
    neck = prism('neck', cp([(690, 236), (790, 236), (790, 260), (690, 260)], 3), 'Y', -24, 24)
    parts.append(mat(bevel(neck, 1.0, 2), M['dark']))
    for k in range(7):                                             # belt: rounds stacked up the feed window
        z = Z(246 - 25 * k); x0, x1 = X(784), X(700)
        parts.append(mat(lathe('case', [(x0, 0), (x0, 7.2), (x1 + 24, 7.2), (x1 + 17, 5.0), (x1 + 17, 0)], 14, (HW - 18, z)), M['steel']))
        parts.append(mat(lathe('tip', [(x1 + 19, 0), (x1 + 19, 5.0), (x1 + 6, 3.8), (x1, 0.8), (x1, 0)], 14, (HW - 18, z)), M['brass']))
        parts.append(mat(bevel(box('link', x0 + 6, x0 + 26, HW - 26, HW - 10, z - 7, z + 7), 0.6, 1), M['dark']))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Front'] = build_front(); O['Shroud'] = build_shroud(); O['Rail'] = build_rail(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); log('upper')
    O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Mag'] = build_mag(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(820, 248), (830, 248), (838, 262), (834, 276), (826, 274), (828, 262)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    O['Bolt'] = mat(bevel(box('Bolt', X(830), X(806), -HW - 10, -HW + 2, Z(176), Z(160)), 1.0, 2), M['steel'])
    O['Cover'] = mat(bevel(prism('Cover', cp([(664, 62), (806, 62), (806, 72), (664, 72)], 2), 'Y', -HW + 4, HW - 4), 0.8, 2), M['gm'])   # feed cover
    yS = HW + 3.75
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('RAIN', 40, 592, 152) + both('LEAD!', 46, 604, 176)
    for o in d: mat(o, M['decal'])
    sm = both('LEAD MULCHER M-24 // FOUNDRY', 96, 420, 232, HW + 0.15) + both('SN LM-2471', 40, 870, 140, HW + 3.35)
    for o in sm: mat(o, M['decal'])
    ham = strip_mesh([([(-6, 8), (0, 8), (6, 8)], [(-6, 3), (0, 3), (6, 3)]), ([(-1.5, 2), (-1.5, -4), (-1.5, -9)], [(1.5, 2), (1.5, -4), (1.5, -9)])])   # hammer emblem
    hm = [place(ham, lambda u, v: (X(830) - u, HW + 3.35, Z(130) + v))]
    mat(hm[0], M['decal'])
    O['Decals'] = join('Decals', d + sm + hm)
    log('sight', round(X(741), 1), round(Z(45), 1))
    return finish(O, 'LeadMulcher', dict(Decals='Receiver'),
                  {'Trigger': P3(826, 248), 'Mag': P3(716, 244), 'Bolt': P3(818, 168), 'Cover': P3(800, 62)})

run(build_all, 'lmu')
