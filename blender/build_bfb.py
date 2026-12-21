# BABY FIRST BLASTER compact pump shotgun (Uncommon Grade). Ref: Uncommon Grade/Baby First Blaster.jpg (single front-left 3/4
# photo; sheared level with y' = y - 0.067 x, crop 0,250-1366,650 -> refs/uncommon/bfb_grid.png). Muzzle face px 10, bore y 120.
# Scale: 1335 px muzzle -> butt = 895 mm (compact pump band) -> 0.67 mm/px.
# Identity: blue-grey paint with forest-green inserts; two-piece heat shield with two rows of hexagon holes, green lower band and
# white diagonal stripes; exposed barrel between the shields; dark ribbed polymer pump with a knurled mag-tube cap; receiver with
# top picatinny rail, ring rear sight, open ejection window showing the bolt, green side insert; skeletal trigger guard; slim
# angled pistol grip with stippled panels; long grey/green stock with a stippled cheek panel, white stripes and a JF shield badge.
# Original markings replace the reference's third-party logo/text (JF shield, "JF-BFB-01", "CAL. 12GA FOUNDRY").
# Run: blender -b --python build_bfb.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'bfb', 'assets_uc_bfb', 'bfb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 120, 0.67
C0 = (-0.45, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.4, 1.85, 0.42), C0), 'side': (rel(0.0, 2.9, 0.0), C0), 'rear': (rel(-1.4, 1.7, 0.5), C0),
         'right': (rel(1.4, -2.2, 0.4), C0), 'detail': (rel(0.45, 0.6, 0.12), (-0.6, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Shield', 'Receiver', 'Decals'], 'lower': ['Grip', 'Stock', 'MagTube'], 'attach': ['Pump', 'Trigger']}
HW = 19.0                                                             # receiver half width
SW = 21.0                                                             # heat shield half width
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
MZ = Z(210)                                                           # magazine tube axis

def stip_custom(nt, c):
    s = nt.noise(c['P'], 2.0, 2, 0.5)
    return dict(base=nt.mixc(nt.mr(s, 0.4, 0.6), lin('#202326'), lin('#2e3236')), bump=nt.mul(nt.mr(s, 0.35, 0.65), 0.25))

def materials():
    base_materials()
    M['bg'] = worn('bfb_bg', '#59626a', '#4e575e', metal=0.25, rough=0.5, wear='#a8b0b6', edge=1.4, patch=0.3, scratch=0.6, dirt=0.5, seed=1501)
    M['gr'] = worn('bfb_gr', '#2f4a36', '#29412f', metal=0.2, rough=0.5, wear='#8aa090', edge=1.2, patch=0.3, scratch=0.5, dirt=0.5, seed=1503)
    M['pol'] = worn('bfb_pol', '#2a2e32', '#24282b', metal=0.0, rough=0.65, wear='#5a6066', wear_metal=0.0, wear_rough=0.5, edge=1.0, patch=0.3, scratch=0.4, dirt=0.6, seed=1505)
    M['stip'] = worn('bfb_stip', '#25282c', metal=0.0, rough=0.8, wear='#4a4e52', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, custom=stip_custom, seed=1507)
    M['bl'] = worn('bfb_bl', '#2a2c2e', '#222426', metal=1.0, rough=0.35, wear='#8a8e92', wear_rough=0.2, edge=1.2, patch=0.3, scratch=0.5, dirt=0.6, seed=1509)
    M['wh'] = simple('bfb_white', '#e8e8e4', 0.5)

def hexp(cx, cy, r):
    return [(P(cx, cy)[0] + r * cos(pi / 6 + k * pi / 3), Z(cy) + r * sin(pi / 6 + k * pi / 3)) for k in range(6)]

# ------------------------------------------------------------------ barrel (visible between shields and through holes)
def build_barrel():
    parts = [mat(lathe('Barrel', [(X(640), 0), (X(640), 13.5), (X(40), 13.5), (X(40), 0)], 36, (0, 0)), M['bl'])]
    mz = lathe('mz', [(X(42), 0), (X(42), 16.5), (X(14), 16.5), (X(10), 14.5), (X(10), 0)], 40, (0, 0))
    cut(mz, cyl('c', (0, 0), 9.5, X(60), X(0), 'X', 28))
    parts.append(mat(bevel(mz, 0.6, 2), M['bl']))
    parts.append(mat(lathe('blk', [(X(445), 0), (X(445), 17), (X(362), 17), (X(362), 0)], 36, (0, Z(108))), M['bl']))   # gas block
    return join('Barrel', parts)

# ------------------------------------------------------------------ two-piece hex heat shield
def shield_piece(name, outline, holes):
    """hollow shield shell (2.2 mm walls) with hexagon holes through both sides"""
    s = prism(name, cp(outline, 4), 'Y', -SW, SW)
    x0, x1 = outline[0][0], outline[1][0]
    cut(s, prism('c', cp([(x0 + 8, 96), (x1 - 8, 96), (x1 - 8, 150), (x0 + 8, 150)], 2), 'Y', -SW + 2.2, SW - 2.2),
        *[_flat_prism('c', hexp(cx, cy, 7.0), 'Y', -SW - 2, SW + 2) for cx, cy in holes])
    return s

def build_shield():
    h1 = [(75 + 50 * k, 105) for k in range(6)] + [(100 + 50 * k, 132) for k in range(5)]
    a = shield_piece('Shield', [(30, 88), (345, 88), (345, 160), (30, 160)], h1)
    h2 = [(440, 105), (480, 105), (520, 105), (495, 132)]
    b = shield_piece('sh2', [(450, 95), (575, 95), (575, 160), (450, 160)], h2)
    parts = [mat(bevel(a, 0.7, 2), M['bg']), mat(bevel(b, 0.7, 2), M['bg'])]
    for sgn in (1, -1):
        for x0, x1 in ((30, 345), (352, 575)):
            parts.append(kplate([(x0 + 4, 146), (x1 - 4, 146), (x1 - 4, 158), (x0 + 4, 158)], sgn, SW, 0.5, M['gr'], ch=1))
        for x in (515, 535):
            parts.append(kplate([(x, 92), (x + 10, 92), (x - 20, 158), (x - 30, 158)], sgn, SW, 0.4, M['wh'], ch=0.5))
        parts.append(kplate([(230, 162), (325, 162), (325, 170), (230, 170)], sgn, SW - 3, 0.5, M['gr'], ch=1))
    parts.append(mat(bevel(box('strip', X(575), X(30), -6, 6, Z(172), Z(160)), 0.5, 1), M['bl']))   # under strip
    return join('Shield', parts)

# ------------------------------------------------------------------ magazine tube + pump
def build_magtube():
    parts = [mat(lathe('MagTube', [(X(660), 0), (X(660), 17.5), (X(150), 17.5), (X(150), 0)], 36, (0, MZ)), M['bl'])]
    cap = lathe('cap', [(X(152), 0), (X(152), 20), (X(62), 20), (X(56), 17), (X(56), 0)], 36, (0, MZ))
    cut(cap, *[box('c', X(146), X(66), 19 * cos(2 * pi * k / 18) - 1, 19 * cos(2 * pi * k / 18) + 1, MZ + 19 * sin(2 * pi * k / 18) - 1, MZ + 19 * sin(2 * pi * k / 18) + 1) for k in range(18)])
    parts.append(mat(bevel(cap, 0.5, 1), M['pol']))
    parts.append(mat(lathe('cr', [(X(160), 0), (X(160), 22), (X(150), 22), (X(150), 0)], 36, (0, MZ)), M['bl']))
    return join('MagTube', parts)

def build_pump():
    p = prism('Pump', smooth(PP([(158, 168), (550, 166), (552, 240), (540, 262), (420, 268), (175, 270), (158, 250)]), 1), 'Y', -24, 24)
    cut(p, cyl('c', (0, MZ), 18.0, X(600), X(120), 'X', 32))
    for sgn in (1, -1):
        for k in range(9):
            kgroove(p, [(205 + 40 * k, 190), (205 + 40 * k, 262)], sgn, 24, 4.0, 1.6)
        kgroove(p, [(165, 182), (545, 180)], sgn, 24, 1.2, 0.8)
    return mat(bevel(p, 2.2, 3), M['pol'])

# ------------------------------------------------------------------ receiver
RECV = [(578, 90), (640, 85), (1000, 72), (1048, 80), (1050, 130), (1000, 205), (930, 215), (840, 215), (836, 245), (650, 245), (640, 210), (590, 175), (578, 140)]
def build_receiver():
    r = prism('Receiver', cp(RECV, 5), 'Y', -HW, HW)
    cut(r, prism('c', cp([(672, 108), (832, 108), (832, 160), (672, 160)], 3), 'Y', *yy(1, HW - 8, HW + 4)),     # ejection window (left)
        prism('c', cp([(672, 108), (832, 108), (832, 160), (672, 160)], 3), 'Y', *yy(-1, HW - 8, HW + 4)))
    for sgn in (1, -1):
        kgroove(r, [(650, 175), (830, 175)], sgn, HW, 1.0, 0.7)
        kgroove(r, [(900, 230), (1000, 205)], sgn, HW, 0.8, 0.6)
    parts = [mat(bevel(r, 1.2, 2), M['bg'])]
    parts.append(mat(box('win', X(830), X(674), -HW + 7.5, HW - 7.5, Z(158), Z(110)), M['dark']))   # dark window interior
    parts.append(mat(cyl('bolt', (0, Z(132)), 9.0, X(830), X(690), 'X', 24), M['steel']))
    parts.append(mat(bevel(box('bh', X(770), X(745), -4, HW + 1, Z(140), Z(125)), 0.5, 1), M['bl']))
    for sgn in (1, -1):
        parts.append(kplate([(840, 100), (1000, 92), (1000, 200), (930, 212), (840, 212)], sgn, HW, 1.0, M['gr'], ch=4))
        parts.append(kplate([(880, 112), (1000, 105), (1000, 128), (880, 132)], sgn, HW + 1.0, 0.6, M['bg'], ch=2))
        parts.append(kplate([(860, 188), (975, 188), (975, 198), (860, 198)], sgn, HW + 1.0, 0.4, M['dark'], ch=1))
        parts.append(kplate([(715, 180), (745, 180), (745, 196), (715, 196)], sgn, HW, 0.8, M['bl'], ch=1.5))
        for x, y in ((690, 205), (850, 185), (860, 160)):
            parts.append(kpin((x, y), sgn, HW, 2.4, M['steel']))
    rail = box('rail', X(860), X(630), -9, 9, Z(80), Z(70) - 2)
    parts.append(mat(bevel(rail, 0.5, 1), M['bl']))
    for k in range(14):
        parts.append(mat(box('rt', X(636 + 16 * k + 8), X(636 + 16 * k), -10, 10, Z(70) - 2, Z(66) - 3), M['bl']))
    rs = prism('rs', cp([(895, 76), (905, 50), (930, 42), (955, 50), (965, 76)], 3), 'Y', -10, 10)               # ring rear sight
    cut(rs, cyl('c', P(930, 58), 5.0, -14, 14, 'Y', 20))
    parts.append(mat(bevel(rs, 0.6, 2), M['bl']))
    gd = prism('gd', cp([(848, 212), (935, 212), (935, 262), (860, 266), (848, 250)], 3), 'Y', -4, 4)
    cut(gd, prism('c', cp([(858, 218), (925, 218), (925, 254), (866, 256)], 2), 'Y', -6, 6))
    parts.append(mat(bevel(gd, 0.5, 2), M['bl']))
    return join('Receiver', parts)

GRIP = [(930, 212), (1000, 205), (1030, 260), (1055, 320), (1072, 375), (1060, 390), (995, 392), (975, 355), (958, 290), (940, 245)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -15, 15)
    parts = [mat(bevel(g, 2.6, 3), M['pol'])]
    for sgn in (1, -1):
        parts.append(kplate([(975, 250), (1010, 250), (1045, 360), (1000, 372)], sgn, 15, 0.8, M['stip'], ch=4))
    return join('Grip', parts)

STOCK = [(1048, 82), (1120, 98), (1320, 92), (1345, 100), (1345, 270), (1300, 275), (1250, 268), (1150, 215), (1060, 175), (1010, 200), (1050, 130)]
def build_stock():
    s = prism('Stock', cp(STOCK, 6), 'Y', -18, 18)
    parts = [mat(bevel(s, 1.6, 3), M['gr'])]
    parts.append(mat(bevel(prism('cheek', cp([(1130, 96), (1320, 90), (1322, 150), (1240, 160), (1130, 150)], 6), 'Y', -19.5, 19.5), 1.4, 3), M['bg']))
    parts.append(mat(bevel(prism('pad', cp([(1325, 94), (1348, 98), (1348, 272), (1325, 272)], 3), 'Y', -19, 19), 1.2, 2), M['pol']))
    for sgn in (1, -1):
        parts.append(kplate([(1065, 140), (1120, 130), (1145, 165), (1110, 185), (1070, 165)], sgn, 18, 0.8, M['stip'], ch=3))
        for x in (1290, 1305):
            parts.append(kplate([(x, 92), (x + 8, 92), (x - 6, 150), (x - 14, 150)], sgn, 19.5, 0.3, M['wh'], ch=0.5))
        badge = [(1290, 168), (1320, 168), (1320, 195), (1305, 210), (1290, 195)]
        parts.append(kplate(badge, sgn, 18, 0.6, M['wh'], ch=1))
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shield'] = build_shield(); O['MagTube'] = build_magtube(); O['Pump'] = build_pump(); log('front')
    O['Receiver'] = build_receiver(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(892, 222), (904, 222), (908, 240), (902, 252), (894, 250), (898, 238)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['bl'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF-BFB-01', 70), lambda u, v, s=sgn: (X(890) - s * u, s * (HW + 1.65), Z(118) + v)))
        d.append(place(text_mesh('CAL. 12GA FOUNDRY', 50), lambda u, v, s=sgn: (X(940) - s * u, s * (HW + 1.15), Z(150) + v)))
        d.append(place(text_mesh('JF', 12), lambda u, v, s=sgn: (X(1297) - s * u, s * (18.75), Z(180) + v)))
        d.append(place(text_mesh('BABY FIRST', 36), lambda u, v, s=sgn: (X(390) - s * u, s * (SW - 2.9), Z(166) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(930), 1), round(Z(58), 1))
    return finish(O, 'BabyFirstBlaster', dict(Decals='Receiver'), {'Trigger': P3(898, 222), 'Pump': P3(350, 168)})

run(build_all, 'bfb')
