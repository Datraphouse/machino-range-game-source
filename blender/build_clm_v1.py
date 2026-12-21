# CLAYMORE-4 linear fusion rifle (Uncommon Grade). Ref: Uncommon Grade/Claymore ref.jpg (lower profile, muzzle left; the sheet's
# vertical overlay hides grid x 185-400, filled from Claymore.jpg 3/4) traced on refs/uncommon/clm_b_grid.png (crop 40,340-735,600, x2).
# Scale: 1295 px muzzle -> butt = 1140 mm ('long' DNA archetype: linear fusion). Bore (upper barrel) at grid y 175.
# Identity: olive box body, twin bores in the front block, glowing green fusion cell in a side window, dark polymer lower
# handguard with a dot row, collar ring, EOTech-style holo, twin-tube stock with olive butt plate, forward under-rail plate.
# Run: blender -b --python build_clm.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'clm', 'assets_uc_clm', 'clm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2

PX0, PY0, MMPX = 55, 175, 0.88
C0 = (-0.58, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.7, 2.2, 0.55), C0), 'side': (rel(0.0, 3.4, 0.0), C0), 'rear': (rel(-1.7, 2.0, 0.65), C0),
         'right': (rel(1.7, -2.6, 0.5), C0), 'detail': (rel(0.25, 0.75, 0.12), (-0.55, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Front', 'Receiver', 'Optic', 'Decals'], 'lower': ['Lower', 'Stock', 'Grip', 'Guard'], 'attach': ['Mag', 'Trigger', 'Bolt', 'Under']}
HW = 34.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
BZ = 0.0

def materials():
    base_materials()
    M['od'] = worn('clm_od', '#42472e', '#383d27', metal=0.3, rough=0.52, wear='#8f8f7c', edge=2.0, patch=0.4, scratch=1.0, dirt=0.9, pits=0.2, seed=601)
    M['od2'] = worn('clm_od2', '#4b5035', '#40452d', metal=0.3, rough=0.5, wear='#979683', edge=1.8, patch=0.35, scratch=0.9, dirt=0.8, seed=603)
    M['gm'] = worn('clm_gm', '#3a3c3d', '#2c2e2f', metal=0.85, rough=0.45, wear='#b4b6b8', wear_rough=0.25, edge=2.0, patch=0.9, scratch=1.0, dirt=0.9, pits=0.4, seed=605)
    M['poly'] = worn('clm_poly', '#2f3131', '#262828', metal=0.05, rough=0.7, wear='#6a6c6c', edge=1.4, patch=0.5, scratch=0.6, dirt=0.7, seed=607)
    M['cell'] = simple('CELL', '#7ee020', rough=0.15, emit='#6cff10')
    M['cell'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.0
    M['glass'] = simple('GLASS', '#ff9a90', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#ff3020', rough=0.4, emit='#ff2010')
    M['dot'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0
    M['olive'] = M['gm']

def rod(a, b, r, m, y=0.0, n=10):
    d = Vector((b[0] - a[0], 0, b[1] - a[1])); ang = atan2(d.z, d.x)
    c = lathe('rod', [(0, 0), (0, r), (d.length, r), (d.length, 0)], n)
    for v in c.data.vertices:
        x, y_, z = v.co.x, v.co.y, v.co.z
        v.co.x, v.co.y, v.co.z = a[0] + x * cos(ang) - z * sin(ang), y + y_, a[1] + x * sin(ang) + z * cos(ang)
    return mat(c, m)

# ------------------------------------------------------------------ front block: twin bores, sight box, side slot plates
def build_front():
    f = prism('Front', chamfer_poly(PP([(55, 100), (200, 100), (200, 252), (55, 252)]), 6), 'Y', -HW - 2, HW + 2)
    cut(f, cyl('c', (0, BZ), 20, X(70), X(40), 'X', 32))
    for sgn in (1, -1):
        kgroove(f, [(70, 140), (130, 140), (140, 130), (190, 130)], sgn, HW + 2, 1.4, 1.0)
        kgroove(f, [(70, 212), (130, 212), (140, 222), (190, 222)], sgn, HW + 2, 1.4, 1.0)
    parts = [mat(bevel(f, 2.0, 3), M['od'])]
    parts.append(mat(lathe('bore', [(X(56), 0), (X(56), 22), (X(64), 22), (X(64), 0)], 32, (0, BZ)), M['dark']))   # bore lip
    cut(parts[-1], cyl('c', (0, BZ), 17, X(80), X(40), 'X', 32))
    parts.append(mat(cyl('bin', (0, BZ), 17.2, X(70), X(66), 'X', 32), M['dark']))
    sb = prism('sbox', chamfer_poly(PP([(108, 66), (196, 66), (200, 102), (104, 102)]), 4), 'Y', -18, 18)
    cut(sb, box('c', X(150), X(112), -12, 12, Z(84), Z(72)))
    parts.append(mat(bevel(sb, 1.0, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(62, 150), (190, 150), (190, 200), (62, 200)], sgn, HW + 1.6, 1.4, M['od2'], ch=4, rim=1.6, depth=0.6))
        parts.append(mat(bevel(cyl('tgt', P(85, 118), 7, *yy(sgn, HW + 1.6, HW + 3.4), 'Y', 24), 0.5, 2), M['gm']))
        for c in ((66, 106), (190, 106), (66, 246), (190, 246)):
            parts.append(kpin(c, sgn, HW + 1.8, 2.6, M['steel']))
    return join('Front', parts)

# ------------------------------------------------------------------ under module: lower bore box + forward rail plate (rides the front)
def build_under():
    u = prism('Under', chamfer_poly(PP([(55, 252), (200, 252), (200, 306), (64, 306), (55, 296)]), 3), 'Y', -HW + 4, HW - 4)
    cut(u, cyl('c', (0, Z(280)), 10, X(70), X(40), 'X', 24))
    for sgn in (1, -1):
        cut(u, box('c', X(180), X(90), *yy(sgn, HW - 7, HW), Z(286), Z(280)))         # long slot
    parts = [mat(bevel(u, 1.6, 2), M['gm'])]
    parts.append(mat(lathe('lb', [(X(56), 0), (X(56), 13.5), (X(62), 13.5), (X(62), 0)], 24, (0, Z(280))), M['dark']))
    cut(parts[-1], cyl('c', (0, Z(280)), 10, X(80), X(40), 'X', 24))
    for x in (60, 100):
        parts.append(mat(bevel(box('post', X(x + 10), X(x), -10, 10, Z(342), Z(304)), 0.8, 2), M['dark']))
    parts.append(mat(bevel(box('plate', X(130), X(10), -26, 26, Z(358), Z(344)), 1.0, 2), M['steel']))
    for x in (40, 90):
        parts.append(mat(bevel(box('tab', X(x + 8), X(x), -20, 20, Z(344), Z(338)), 0.5, 1), M['steel']))
    return join('Under', parts)

# ------------------------------------------------------------------ main body: olive box with vents, cell window
def build_body():
    b = plof('Body', [(196, 122), (800, 122)], [(196, 300), (470, 300), (800, 300)], HW, 196, 800, 36, 28, 0.2)
    cs = [prism('c', chamfer_poly(PP([(540, 154), (752, 154), (752, 236), (540, 236)]), 4), 'Y', *yy(s, HW - 10, HW + 6)) for s in (1, -1)]
    for k in range(12):                                            # slanted vent row
        x = 392 + 8 * k
        cs += [prism('c', PP([(x, 158), (x + 4, 158), (x + 8, 142), (x + 4, 142)]), 'Y', *yy(s, HW - 4, HW + 6)) for s in (1, -1)]
    cut(b, *cs)
    for sgn in (1, -1):
        kgroove(b, [(210, 236), (530, 236)], sgn, HW, 1.4, 1.0)
        kgroove(b, [(300, 122), (300, 236)], sgn, HW, 1.2, 0.8)
        kgroove(b, [(510, 140), (520, 130), (790, 130)], sgn, HW, 1.2, 0.8)
    parts = [mat(bevel(b, 1.8, 2), M['od'])]
    parts.append(mat(bevel(box('core', X(756), X(536), -HW + 12, HW - 12, Z(240), Z(150)), 1.0, 2), M['dark']))
    for sgn in (1, -1):                                            # window frame
        fr = _flat_prism('wf', chamfer_poly(PP([(534, 148), (758, 148), (758, 242), (534, 242)]), 4), 'Y', *yy(sgn, HW - 0.4, HW + 1.6))
        cut(fr, _flat_prism('c', chamfer_poly(PP([(542, 156), (750, 156), (750, 234), (542, 234)]), 3), 'Y', *yy(sgn, HW - 2, HW + 4)))
        parts.append(mat(bevel(fr, 0.5, 2), M['gm']))
        parts.append(kplate([(210, 250), (465, 250), (465, 292), (210, 292)], sgn, HW - 0.3, 1.2, M['od2'], ch=4))
        parts.append(kpin((520, 168), sgn, HW, 2.4, M['steel']))
        for c in ((214, 132), (214, 286), (470, 286), (780, 286)):
            parts.append(kpin(c, sgn, HW, 2.4, M['steel']))
    parts.append(mat(bevel(box('tblk', X(600), X(560), -14, 14, Z(122), Z(106)), 0.8, 2), M['gm']))
    rail = box('rail', X(744), X(636), -11, 11, Z(124), Z(116))
    cut(rail, *[box('c', X(640 + 12 * k + 6), X(640 + 12 * k), -13, 13, Z(120), Z(114)) for k in range(9)])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    # fusion cell (glowing) + end caps, visible through both windows
    cz = Z(195)
    parts_cell = [mat(lathe('cell', [(X(748), 0), (X(748), 36), (X(546), 36), (X(546), 0)], 32, (0, cz)), M['cell'])]
    for x0, x1 in ((744, 758), (532, 548)):
        parts.append(mat(lathe('cap', [(X(x1), 0), (X(x1), 38), (X(x0), 38), (X(x0), 0)], 32, (0, cz)), M['steel']))
    for k in range(5):
        parts.append(mat(lathe('rib', [(X(580 + 36 * k + 3), 0), (X(580 + 36 * k + 3), 37.2), (X(580 + 36 * k), 37.2), (X(580 + 36 * k), 0)], 32, (0, cz)), M['steel']))
    # braided cable from the front block, along the body, into the window frame (left side, 3/4 view)
    pts = [P(205, 196), P(260, 190), P(330, 210), P(420, 226), P(520, 214), P(540, 170)]
    for a, b2 in zip(pts, pts[1:]):
        parts.append(rod(a, b2, 3.0, M['hose'], HW + 3.4))
    for p in pts[1:5]:
        parts.append(mat(bevel(box('clip', p[0] - 4, p[0] + 4, HW + 0.5, HW + 6.5, p[1] - 4, p[1] + 4), 0.6, 2), M['steel']))
    return join('Body', parts), join('GlowCell', parts_cell)

# ------------------------------------------------------------------ dark polymer lower handguard (dot row, segments)
def build_guard():
    g = plof('Guard', [(470, 292), (770, 292)], [(470, 330), (520, 346), (760, 346), (770, 334)], HW - 3, 470, 770, 30, 24, 0.3)
    cs = []
    for sgn in (1, -1):
        for x in (560, 640, 700):
            cs.append(box('c', X(x + 2), X(x), *yy(sgn, HW - 5, HW + 4), Z(344), Z(296)))
        for i in range(8):
            cs.append(cyl('c', P(586 + 12 * i, 330), 3.2, *yy(sgn, HW - 5.5, HW + 4), 'Y', 14))
    cut(g, *cs)
    parts = [mat(bevel(g, 1.6, 2), M['poly'])]
    for sgn in (1, -1):
        parts.append(kplate([(490, 300), (550, 300), (550, 318), (490, 318)], sgn, HW - 3.2, 1.0, M['gm'], ch=3))
    return join('Guard', parts)

# ------------------------------------------------------------------ rear receiver: olive, collar ring, slot plate, gauge
def build_receiver():
    r = plof('Receiver', [(780, 122), (1112, 126)], [(780, 300), (1000, 300), (1112, 282)], [(780, HW), (1112, HW - 4)], 780, 1112, 26, 28, 0.2)
    for sgn in (1, -1):
        kgroove(r, [(800, 236), (1100, 236)], sgn, HW - 1, 1.4, 1.0)
        kgroove(r, [(980, 126), (980, 236)], sgn, HW - 1, 1.2, 0.8)
    parts = [mat(bevel(r, 1.8, 2), M['od'])]
    ring = prism('collar', chamfer_poly(PP([(744, 112), (792, 112), (792, 250), (744, 250)]), 5), 'Y', -HW - 3, HW + 3)
    parts.append(mat(bevel(ring, 1.4, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('cbolt', P(768, 178), 8, *yy(sgn, HW + 3, HW + 6), 'Y', 6), 0.6, 2), M['steel']))
        pl = kplate([(810, 166), (900, 166), (900, 196), (810, 196)], sgn, HW - 0.4, 1.6, M['gm'], ch=4, rim=1.6, depth=0.8)
        parts.append(pl)
        parts.append(mat(cyl('gauge', P(950, 184), 9, *yy(sgn, HW - 0.4, HW + 2.2), 'Y', 24), M['brass']))
        parts.append(mat(cyl('gface', P(950, 184), 7, *yy(sgn, HW + 2.1, HW + 2.5), 'Y', 24), M['decal']))
        parts.append(kplate([(1000, 250), (1100, 250), (1100, 276), (1000, 276)], sgn, HW - 1.6, 1.2, M['od2'], ch=3))
        for c in ((800, 136), (1096, 140), (800, 286), (1090, 268)):
            parts.append(kpin(c, sgn, HW - 0.8, 2.4, M['steel']))
    parts.append(mat(bevel(box('rrail', X(1060), X(840), -11, 11, Z(126), Z(118)), 0.4, 1), M['dark']))
    return join('Receiver', parts)

def build_lower():
    lw = prism('Lower', chamfer_poly(PP([(760, 296), (1000, 296), (1000, 352), (960, 368), (760, 368)]), 4), 'Y', -HW + 6, HW - 6)
    cut(lw, prism('c', chamfer_poly(PP([(912, 312), (978, 312), (978, 352), (912, 352)]), 8), 'Y', -40, 40),    # trigger guard opening
        prism('c', PP([(800, 300), (906, 300), (906, 372), (800, 372)]), 'Y', -HW + 9, HW - 9))           # cell bay
    parts = [mat(bevel(lw, 1.6, 2), M['gm'])]
    parts.append(mat(bevel(prism('lug', smooth(PP([(726, 336), (764, 336), (764, 362), (734, 362)]), 1), 'Y', -6, 6), 0.8, 2), M['gm']))
    cut(parts[-1], cyl('c', P(744, 349), 5, -10, 10, 'Y', 12))
    return join('Lower', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(988, 340), (1078, 330), (1112, 372), (1148, 468), (1140, 500), (1064, 502), (1044, 458), (1004, 382)]), 1), 'Y', -17, 17)
    for sgn in (1, -1):                                            # stippled panel: grid of shallow dimples
        cut(g, *[box('c', X(1010 + 9 * i + 5), X(1010 + 9 * i), *yy(sgn, 15.8, 22), Z(380 + 10 * j + 5), Z(380 + 10 * j))
                 for j in range(10) for i in range(12) if 1004 + 0.42 * (380 + 10 * j - 340) + 8 < 1010 + 9 * i < 1100 + 0.42 * (380 + 10 * j - 340)])
    parts = [mat(bevel(g, 2.6, 3), M['rubber'])]
    return join('Grip', parts)

def build_stock():
    parts = []
    parts.append(mat(lathe('t1', [(X(1100), 0), (X(1100), 25), (X(1290), 25), (X(1290), 0)], 28, (0, Z(166))), M['gm']))
    parts.append(mat(lathe('t2', [(X(1130), 0), (X(1130), 22), (X(1340), 22), (X(1340), 0)], 28, (0, Z(226))), M['steel']))
    for x in (1150, 1200, 1250):
        parts.append(mat(lathe('band', [(X(x), 0), (X(x), 26.4), (X(x + 8), 26.4), (X(x + 8), 0)], 28, (0, Z(166))), M['dark']))
    parts.append(mat(lathe('cl', [(X(1180), 0), (X(1180), 23.5), (X(1200), 23.5), (X(1200), 0)], 28, (0, Z(226))), M['gm']))
    bp = prism('Stock', chamfer_poly(PP([(1268, 136), (1336, 136), (1352, 150), (1352, 300), (1342, 340), (1312, 344), (1290, 300), (1268, 270)]), 5), 'Y', -HW + 4, HW - 4)
    cut(bp, cyl('c', P(1318, 192), 7, -40, 40, 'Y', 16))
    parts.append(mat(bevel(bp, 2.2, 3), M['od']))
    parts.append(mat(bevel(box('rpad', X(1356), X(1348), -HW + 7, HW - 7, Z(336), Z(142)), 1.4, 2), M['rubber']))
    parts.append(mat(lathe('ring', [(X(1336), 0), (X(1336), 5), (X(1342), 5), (X(1342), 0)], 12, (0, Z(352))), M['steel']))
    return join('Stock', parts)

def build_mag():                                                   # power cell pack in the bay ahead of the guard
    m = prism('Mag', chamfer_poly(PP([(804, 300), (904, 300), (904, 372), (812, 372), (804, 362)]), 3), 'Y', -HW + 9.5, HW - 9.5)
    parts = [mat(bevel(m, 1.4, 2), M['poly'])]
    for sgn in (1, -1):
        parts.append(kplate([(816, 318), (894, 318), (894, 360), (816, 360)], sgn, HW - 9.8, 1.0, M['gm'], ch=3, rim=1.4, depth=0.5))
        parts.append(mat(bevel(box('led', X(890), X(830), *yy(sgn, HW - 9.8, HW - 8.2), Z(312), Z(306)), 0.3, 1), M['cell']))
    return join('Mag', parts)

# ------------------------------------------------------------------ boxy holographic sight (ref: tall hood window ahead of a button block)
OZ = Z(76)
def build_optic():
    parts = [mat(bevel(box('mount', X(972), X(846), -13, 13, Z(124), Z(114)), 0.6, 2), M['dark'])]
    blk = prism('blk', chamfer_poly(PP([(904, 116), (972, 116), (972, 90), (958, 84), (904, 84)]), 3), 'Y', -19, 19)
    parts.append(mat(bevel(blk, 1.2, 2), M['gm']))
    outer = chamfer_poly([(-21, Z(116)), (21, Z(116)), (21, Z(46)), (-21, Z(46))], 6)
    hood = prism('hood', outer, 'X', X(906), X(846))
    inner = [(-16, OZ - 20), (16, OZ - 20), (16, OZ + 20), (-16, OZ + 20)]
    cut(hood, prism('c', inner, 'X', X(920), X(830)))
    parts.append(mat(bevel(hood, 1.4, 3), M['gm']))
    for sgn in (1, -1):
        for i, x in enumerate((920, 944)):
            parts.append(mat(bevel(box('btn', X(x + 14), X(x), *yy(sgn, 19, 21.5), Z(108), Z(96)), 0.5, 2), M['dark']))
        parts.append(mat(bevel(cyl('kn', P(930, 74), 7, *yy(sgn, 18, 23), 'Y', 18), 0.6, 2), M['dark']))
        parts.append(screw('hs', P(860, 108), 2.0, *yy(sgn, 21, 22.6), M['dark']))
    return join('Optic', parts), inner

def build_all():
    materials()
    O = {}
    O['Front'] = build_front(); O['Under'] = build_under(); O['Body'], O['GlowCell'] = build_body(); O['Guard'] = build_guard(); log('front')
    O['Receiver'] = build_receiver(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Mag'] = build_mag(); log('rear')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(880), X(879)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 1.1, X(890), X(889.8), 'X', 12), M['dot'])])
    log('optic dot', round(X(890), 1), round(OZ, 1))
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(930, 306), (942, 306), (956, 330), (950, 348), (942, 346), (946, 330)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    O['Bolt'] = mat(bevel(box('Bolt', X(1030), X(1000), -HW - 10, -HW + 2, Z(204), Z(186)), 1.0, 2), M['steel'])     # charging lever (left)
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('CLAYMORE-4', 96, 455, 186) + both('LINEAR FUSION // FOUNDRY MK4', 110, 340, 270, HW - 0.3 + 1.2 + 0.15) + both('SN CLM-40417', 44, 1050, 262, HW - 1.6 + 1.2 + 0.15)
    tower = strip_mesh([([(-6, -9), (-6, 6), (-3, 6)], [(-4, -9), (-4, 4), (-3, 4)]), ([(4, -9), (4, 4), (3, 4)], [(6, -9), (6, 6), (3, 6)])])
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Claymore4', dict(Decals='Body', OpticLens='Optic', OpticDot='Optic', GlowCell='Body'),
                  {'Trigger': P3(936, 306), 'Mag': P3(854, 300), 'Bolt': P3(1015, 195), 'Under': P3(128, 252)})

run(build_all, 'clm')
