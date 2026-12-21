# I-RIFLE BLACK ("I-FIREARMS Series 1: I-Rifle Pro Black") - smart carbine (Legendary Grade). Ref: Legendary Grade/I-Rifle Black ref.jpg,
# left profile crop 0,95,640,330 x2 (refs/leg/irb_grid.png; game id irbk - 'irb' is the Uncommon IRON BLOWER); widths from the top view (irbtop_grid, 0.58 mm/px) and front/back views
# (irbfr_grid / irbbk_grid, 0.43 mm/px). Muzzle px 21, bore y 168, 1235 px -> ~800 mm (0.65 mm/px).
# Half-widths: shell 25 (front) -> 41 (receiver), silver muzzle block 24, handguard 31, lower 30, side pods out to 60, stock 33, mag 17, grip 16.
# Identity: gloss-black swept shell with a see-through arch handle over the front, silver muzzle block with a hex muzzle + lower port +
# spike, ribbed dark handguard, chrome trim rod sweeping back under the pods, cyan-LED side pods with a logo ring + bar readout,
# silver top cover with a white blade sight and a notched rear block, selector box, long stock slot, skeleton butt + rubber pad,
# straight mag, angled grip with an inset panel, curved trigger, big pivot bolt.
# FX: cyan LEDs (Glow, pulse + surge), pod bar readout = live ammo bar (GlowBar0..9, anim.js), white label glow (Glow2).
import os
from mathutils import Vector
GID, ASSETS, GLB = 'irbk', 'assets_leg_irbk', 'irbk.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 21, 168, 0.65
C0 = (-0.40, 0, -0.045)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.4, 0.0), C0), 'hero': (rel(1.1, 1.5, 0.45), C0),
         'q_front_hi': (rel(1.1, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.1, 1.0, 0.85), C0),
         'q_front_low': (rel(1.1, -1.1, -0.45), C0), 'q_rear_right': (rel(-1.1, -1.2, 0.4), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Body', 'Housing', 'Barrel', 'Cover', 'Rail', 'Pods', 'Rod', 'Irons', 'HoloGlass', 'Decals'],
          'lower': ['Lower', 'Handguard', 'Grip', 'Trigger', 'Stock', 'Pad'], 'attach': ['Mag']}

def pad_custom(nt, c):
    """fine rubber checkering on the butt pad (bump only, baked to the normal map)"""
    u = nt.mul(nt.add(c['x'], c['z']), 1 / 2.0); v = nt.mul(nt.sub(c['x'], c['z']), 1 / 2.0)
    h = nt.math('MINIMUM', nt.math('PINGPONG', u, 0.5), nt.math('PINGPONG', v, 0.5))
    return {'bump': nt.mul(h, 1.2), 'base': nt.mixc(nt.mr(h, 0.02, 0.22), lin('#0d0e0f'), lin('#232527'))}

def materials():
    base_materials()
    shiny('irb', body='#15171a', dark='#0f1012', trim='#c4c8cc', seed=9700, rough=0.18)
    M['body'] = worn('irb_body', '#101215', '#0c0e10', metal=0.3, rough=0.24, wear='#4a4f56', wear_metal=0.6, wear_rough=0.2, edge=0.55, patch=0.15, scratch=0.25, dirt=0.25, seed=9701)
    M['alu'] = worn('irb_alu', '#a9adb2', '#9ea2a7', metal=1.0, rough=0.24, wear='#e2e4e6', wear_rough=0.1, edge=0.6, patch=0.2, scratch=0.5, dirt=0.25, seed=9710)
    M['hg'] = worn('irb_hg', '#191b1e', '#141619', metal=0.6, rough=0.34, wear='#55595e', wear_rough=0.3, edge=0.7, patch=0.25, scratch=0.3, dirt=0.4, seed=9711)
    M['fin'] = worn('irb_fin', '#e4e8ea', None, metal=0.0, rough=0.45, wear='#ffffff', wear_metal=0.0, wear_rough=0.4, edge=0.3, scratch=0.1, dirt=0.15, seed=9712)
    M['glass'] = worn('irb_glass', '#07090b', None, metal=0.3, rough=0.08, wear='#2a2e33', wear_metal=0.0, edge=0.1, scratch=0.1, dirt=0.0, seed=9713)
    M['padr'] = worn('irb_pad', '#17191b', None, metal=0.0, rough=0.75, wear='#3a3d40', wear_metal=0.0, wear_rough=0.7, edge=0.4, scratch=0.1, dirt=0.5, seed=9714, custom=pad_custom)
    M['wht'] = simple('irb_wht', '#e8eaec', metal=0.1, rough=0.4)
    energy('cyan', '#3cf2ff', 1.4)
    energy('white', '#dff8ff', 0.9)
    M['decal'] = M['wht']

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=4):
    c = [(x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)]
    return [(cx + r * cos(a0 + pi / 2 * i / n), cy + r * sin(a0 + pi / 2 * i / n)) for cx, cy, a0 in c for i in range(n + 1)]
def circ_px(cx, cy, r, n=16): return [(cx + r * cos(2 * pi * i / n), cy + r * sin(2 * pi * i / n)) for i in range(n)]
def flat(pts_px, sgn, y0, t, m): return mat(_flat_prism('fp', PP(pts_px), 'Y', *yy(sgn, y0, y0 + t)), m)
def cprism(name, pts, hw, ch, yc=0.0):
    """side-traced prism with a true 45 deg chamfer band all round (tprism's bevel gets clamped by short outline edges)"""
    inner = _offset(pts, ch); bm = bmesh.new(); n = len(pts)
    A1 = [bm.verts.new((x, yc + hw - ch, z)) for x, z in pts]; A2 = [bm.verts.new((x, yc - (hw - ch), z)) for x, z in pts]
    B1 = [bm.verts.new((x, yc + hw, z)) for x, z in inner]; B2 = [bm.verts.new((x, yc - hw, z)) for x, z in inner]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((A1[i], A1[j], A2[j], A2[i])); bm.faces.new((A1[i], B1[i], B1[j], A1[j])); bm.faces.new((A2[i], A2[j], B2[j], B2[i]))
    bm.faces.new(B1); bm.faces.new(B2)
    return mk(name, bm)

GLOW, GLOW2, BAR, HOLO = [], [], {k: [] for k in range(10)}, []
DEC = []

# ---------------- gloss-black swept shell (arch handle with a see-through window over the front)
SH_ST = [(150, 140, 266, 25, 10, 8), (200, 117, 266, 27, 13, 9), (232, 110, 266, 28, 14, 9), (232, 110, 205, 28, 14, 8),
         (300, 95, 205, 31, 15, 9), (400, 87, 205, 34, 16, 10), (500, 82, 205, 37, 16, 10), (518, 80, 205, 38, 16, 10),
         (522, 70, 205, 40, 16, 10), (610, 67, 205, 41, 16, 10), (975, 67, 205, 40, 15, 10)]
SH_ST = [(X(a), Z(b), Z(c), d, e, f) for a, b, c, d, e, f in SH_ST]
SHW = mkwall(SH_ST, 0.9, 0.55)
WIN = [(235, 131), (280, 110), (350, 97), (452, 90), (445, 95), (380, 115), (300, 130)]
def build_shell():
    s = oloft('Body', SH_ST, crown=0.9, sh=0.55)
    through(s, WIN, ch=1.0)
    pocket(s, rrect(158, 150, 226, 160, 4), 28, depth=1.6, ch=0.6)                              # small slot on the front body
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        # diagonal swoosh facet plate (proud) + a second thin facet behind it
        parts.append(kpw([(300, 200), (335, 182), (470, 124), (540, 99), (600, 88), (606, 97), (560, 114), (425, 180), (385, 200)], sgn, SHW, 1.8, M['an'], ch=1.2, bev=0.3))
        parts.append(kpw([(470, 200), (560, 150), (604, 132), (604, 142), (575, 160), (510, 200)], sgn, SHW, 1.2, M['an'], ch=0.8, bev=0.2))
        for c in ((180, 210), (260, 175), (505, 120)): parts.append(kpinw(c, sgn, SHW, 1.3, M['gm'], h=0.8))
    return join('Body', parts)

# ---------------- silver muzzle block: hex muzzle, lower port, top slot, spike underneath
HO_ST = [(X(61), Z(140), Z(258), 21, 9, 9), (X(68), Z(138), Z(260), 24, 10, 10), (X(150), Z(138), Z(262), 24, 10, 10)]
def build_housing():
    h = oloft('Housing', HO_ST, crown=0.9, sh=0.55)
    cut(h, cyl('bore', (0, 0), 5.6, X(160), X(55), 'X', 16))
    cut(h, cyl('port', (0, Z(232)), 8.0, X(110), X(55), 'X', 18))
    pocket(h, rrect(78, 140, 145, 149, 3), 24, depth=1.5, ch=0.5)
    pocket(h, rrect(80, 214, 140, 250, 6), 24, depth=1.4, ch=0.6)
    parts = [mat(bevel(h, 0.4, 1), M['alu'])]
    parts.append(mat(plathe('portring', [(X(61) + 0.6, 8.0), (X(61) + 0.6, 11.0), (X(61) - 1.0, 11.0), (X(61) - 1.0, 8.0)], 20, Z(232)), M['gm']))
    for sgn in (1, -1):
        parts.append(flat(rrect(84, 218, 136, 246, 5), sgn, 22.6, 0.4, M['gm']))
        for c in ((92, 158), (140, 158)): parts.append(kpin(c, sgn, 23.6, 1.3, M['gm'], h=0.7))
    # spike block + cone under the muzzle
    sb = cprism('sb', PP([(75, 271), (143, 271), (143, 297), (82, 297)]), 9.0, 2.0)
    parts.append(mat(bevel(sb, 0.3, 1), M['an']))
    parts.append(mat(plathe('spike', [(X(82), 0), (X(82), 7.5), (X(76), 7.5), (X(52), 0.6), (X(52), 0)], 16, Z(284)), M['bare']))
    return join('Housing', parts)
def build_barrel():
    zc = Z(168)
    parts = [mat(plathe('Barrel', [(X(30), 5.6), (X(30), 9.6), (X(62), 9.6), (X(62), 5.6)], 24, zc), M['bare'])]
    parts.append(mat(bevel(plathe('hexnut', [(X(21), 5.6), (X(21), 10.2), (X(23), 11.2), (X(32), 11.2), (X(32), 5.6)], 6, zc), 0.3, 1), M['bare']))
    parts.append(mat(plathe('collar', [(X(52), 5.6), (X(52), 12.2), (X(61.5), 12.2), (X(61.5), 5.6)], 24, zc), M['gm']))
    parts.append(mat(cyl('rifl', (0, zc), 5.7, X(70), X(22), 'X', 16), M['an']))
    return join('Barrel', parts)

# ---------------- ribbed dark handguard under the shell
HG = rrect(212, 188, 572, 288, 8)
def build_handguard():
    g = cprism('Handguard', cp([(212, 188), (572, 188), (572, 288), (212, 288)], 6), 31.0, 8.0)
    for x in range(226, 548, 37): pocket(g, rrect(x + 5, 207, x + 30, 276, 4), 31, depth=2.4, ch=0.8)
    parts = [mat(bevel(g, 0.4, 1), M['hg'])]
    for sgn in (1, -1): kgroove(parts[0], [(222, 282), (562, 282)], sgn, 31.0, w=1.2, d=1.0)
    return join('Handguard', parts)

# ---------------- lower receiver (mag well, trigger housing) + mag + grip + trigger
LOWER = [(565, 192), (950, 192), (950, 228), (925, 240), (862, 242), (830, 240), (806, 244), (798, 288), (758, 290), (628, 290),
         (612, 281), (590, 283), (570, 287)]
def build_lower():
    l = cprism('Lower', PP(LOWER), 30.0, 7.0)
    parts = [mat(bevel(l, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        kgroove(parts[0], [(640, 230), (800, 230), (830, 215), (940, 215)], sgn, 30.0, w=1.2, d=1.0)
        parts.append(kpin((772, 262), sgn, 30.0, 7.0, M['bare'], h=2.2))                          # big pivot bolt
        parts.append(kpin((772, 262), sgn, 32.0, 2.8, M['an'], h=0.8))
        parts.append(kpin((895, 203), sgn, 30.0, 2.6, M['bare'], h=1.2))
        parts.append(kplate([(845, 205), (880, 205), (880, 222), (845, 222)], sgn, 30.0, 1.4, M['gm'], ch=1, bev=0.2))   # safety
    return join('Lower', parts)
MAGP = [(628, 286), (755, 286), (755, 446), (652, 448), (644, 442), (636, 442), (628, 436)]
def build_mag():
    m = cprism('Mag', cp(MAGP, 2), 17.0, 5.0)
    for sgn in (1, -1):
        kgroove(m, [(642, 300), (642, 436)], sgn, 17.0, w=1.4, d=1.2)
        for y in (330, 370, 410): kgroove(m, [(660, y), (745, y)], sgn, 17.0, w=1.2, d=0.9)
    parts = [mat(bevel(m, 0.4, 1), M['body'])]
    parts.append(mat(bevel(gbox('base', X(757), X(626), -18.0, 18.0, Z(452), Z(440)), 0.6, 1), M['an']))
    parts.append(mat(bevel(gbox('foot', X(641), X(634), -3.0, 3.0, Z(460), Z(448)), 0.4, 1), M['bare']))
    for sgn in (1, -1): parts.append(kplate(rrect(662, 296, 744, 318, 3), sgn, 17.0, 0.6, M['gm'], ch=0.5, bev=0.15))
    return join('Mag', parts)
GRIPP = [(852, 282), (936, 248), (968, 300), (1002, 362), (998, 374), (946, 404), (936, 400)]
def build_grip():
    g = cprism('Grip', cp(GRIPP, 3), 16.0, 6.0)
    parts = [mat(bevel(g, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        pn = kplate([(888, 298), (940, 276), (984, 354), (950, 380)], sgn, 16.0, 1.6, M['rub'], ch=1, bev=0.3)
        for k in range(6): kgroove(pn, [(898 + 8 * k, 300 + 13 * k), (942 + 8 * k, 282 + 13 * k)], sgn, 17.6, w=1.4, d=0.9)
        parts.append(pn)
    return join('Grip', parts)
TRG = [(836, 238), (846, 238), (856, 255), (857, 272), (849, 288), (834, 297), (830, 292), (842, 280), (846, 264), (840, 248)]

# ---------------- stock: skeleton butt, long slot, chrome trim, rubber pad
STOCK = [(965, 76), (1000, 80), (1150, 100), (1222, 104), (1243, 118), (1250, 135), (1250, 229), (952, 229), (940, 233), (940, 196), (965, 196)]
BUTT = [(1150, 205), (1250, 205), (1250, 328), (1192, 330), (1180, 300), (1168, 272), (1150, 237)]
def build_stock():
    s = cprism('Stock', cp(STOCK, 3), 33.0, 9.0)
    through(s, rrect(1022, 146, 1128, 157, 5), ch=0.8)
    through(s, rrect(1196, 152, 1214, 228, 7), ch=0.8)
    pocket(s, rrect(1040, 175, 1140, 205, 8), 33, depth=1.6, ch=0.8)
    bt = cprism('butt', cp(BUTT, 3), 33.0, 9.0)
    through(bt, rrect(1196, 232, 1214, 300, 7), ch=0.8)
    s = join('Stock', [s, bt])
    parts = [mat(bevel(s, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kpin((1010, 155), sgn, 33.0, 4.6, M['bare'], h=1.4))
        parts.append(kpw(rrect(915, 135, 970, 172, 4), sgn, SHW, 3.4, M['an'], ch=1, bev=0.3))          # selector box
        for y in (145, 154): GLOW.append(kpin((962, y), sgn, SHW(*P(962, y)) + 2.9, 1.6, M['cyan'], h=0.8))
        parts.append(kplate([(924, 150), (952, 146), (954, 152), (926, 157)], sgn, SHW(*P(940, 152)) + 2.9, 1.2, M['bare'], ch=0.5, bev=0.2))
    return join('Stock', parts)
def build_pad():
    p = cprism('Pad', cp([(1222, 178), (1258, 178), (1258, 332), (1222, 332)], 3), 31.0, 5.0)
    return mat(bevel(p, 0.5, 1), M['padr'])

# ---------------- silver top cover, rail strip, sights
def build_cover():
    c = oloft('Cover', [(X(826), Z(64), Z(98), 36, 10, 2), (X(974), Z(64), Z(98), 36, 10, 2)], crown=0.9, sh=0.55)
    parts = [mat(bevel(c, 0.4, 1), M['bare'])]
    for sgn in (1, -1):
        parts.append(kpw([(845, 96), (974, 96), (974, 180), (890, 180), (866, 140)], sgn, SHW, 1.6, M['bare'], ch=1, bev=0.3))
        parts.append(kpinw((902, 110), sgn, SHW, 2.6, M['gm'], h=0.8))
    GLOW.append(mat(gbox('tl', X(966), X(956), -6.0, 6.0, Z(64) - 0.4, Z(64) + 0.6), M['cyan']))
    parts.append(mat(bevel(gbox('tab', X(997), X(987), -6.0, 6.0, Z(100), Z(72)), 0.5, 1), M['fin']))
    return join('Cover', parts)
def build_rail():
    r = tprism('Rail', cp([(528, 60), (822, 60), (822, 70), (528, 70)], 1.5), 9.0, top=1.2, bot=0, ends=0.8)
    cut(r, join('c', [gbox('c', X(540 + 18 * k + 8), X(540 + 18 * k), -12, 12, Z(66), Z(55)) for k in range(16)]))
    return mat(bevel(r, 0.25, 1), M['alu'])
def build_irons():
    bl = tprism('rear', cp([(892, 58), (927, 58), (927, 66), (892, 66)], 1.5), 9.0, top=1.0, bot=0, ends=0.8)
    cut(bl, gbox('n', X(912), X(906), -1.8, 1.8, Z(57), Z(62)))
    parts = [mat(bevel(bl, 0.2, 1), M['an'])]
    fin = _flat_prism('fin', [(X(888), Z(62)), (X(883), Z(62)), (X(883), Z(27)), (X(885.5), Z(21)), (X(888), Z(27))], 'Y', -7.0, 7.0)
    HOLO.append(mat(bevel(fin, 0.6, 1), M['fin']))                                              # translucent holo blade (see-through in game)
    return join('Irons', parts)

# ---------------- side pods: cyan LEDs, logo ring, live ammo bar readout
POD = rrect(612, 130, 796, 194, 14)
def build_pods():
    parts = []
    for sgn in (1, -1):
        p = cprism('pod', PP(POD), 11.0, 3.0, yc=sgn * 49.0)
        parts.append(mat(bevel(p, 0.4, 1), M['an']))
        parts.append(kplate(rrect(690, 140, 786, 185, 6), sgn, 60.0, 0.6, M['glass'], ch=0.6, bev=0.15))
        ring = kplate(circ_px(712, 162, 9.5, 24), sgn, 60.6, 0.5, M['bare'], ch=0, bev=0.1)
        cut(ring, _flat_prism('c', PP(circ_px(712, 162, 7.0, 24)), 'Y', -80, 80)); parts.append(ring)
        parts.append(flat(circ_px(712, 162, 2.4, 12), sgn, 60.6, 0.5, M['bare']))
        parts.append(flat([(708, 156), (716, 156), (716, 158), (708, 158)], sgn, 60.6, 0.4, M['bare']))
        parts.append(kplate(rrect(726, 155, 776, 169, 2), sgn, 60.6, 0.3, M['bare'], ch=0, bev=0.05))   # bar frame
        for k in range(10):                                                                          # 10 readout cells
            x0 = 729 + 4.5 * k
            BAR[k].append(flat([(x0, 158), (x0 + 3.6, 158), (x0 + 3.6, 166), (x0, 166)], sgn, 60.9, 0.3, M['cyan']))
        for c in ((632, 147), (632, 176), (726, 139), (726, 186)): GLOW.append(kpin(c, sgn, 60.0, 1.9, M['cyan'], h=0.9))
        for z in (150, 174): GLOW.append(mat(cyl('fl', (sgn * 54.0, Z(z)), 2.0, X(612) - 0.6, X(612) + 0.9, 'X', 10), M['cyan']))
        parts.append(mat(bevel(gbox('mnt', X(770), X(640), *yy(sgn, 36.0, 39.0), Z(186), Z(140)), 0.3, 1), M['gm']))
        DEC.append(mat(textw('I-RIFLE PRO', 30.0, 751, Z(177.5), sgn, lambda x, z: 60.7), M['wht']))
    return join('Pods', parts)

# ---------------- chrome trim rods (shell -> under the pods -> receiver; stock line)
ROD = [(297, 201), (450, 201), (620, 201), (650, 210), (680, 220), (720, 232), (765, 232), (790, 205), (810, 185), (832, 176)]
SROD = [(970, 176), (1005, 190), (1020, 210), (1150, 212)]
def build_rod():
    parts = []
    for sgn in (1, -1):
        pts = []
        for px, py in ROD:
            x, z = P(px, py); y = max(SHW(x, z), 31.0 if px < 575 else 30.0) + 1.4
            pts.append(Vector((x, sgn * y, z)))
        parts.append(tube_path('rod', pts, 1.6, M['bare'], 8))
        parts.append(tube_path('srod', [V(px, py, sgn * 34.2) for px, py in SROD], 1.4, M['bare'], 8))
        for px, py in (ROD[0], ROD[-1]): parts.append(kpin((px, py), sgn, 31.5 if px < 575 else SHW(*P(px, py)), 2.4, M['gm'], h=1.2))
    return join('Rod', parts)

def build_all():
    materials()
    O = {}
    O['Body'] = build_shell(); O['Housing'] = build_housing(); O['Barrel'] = build_barrel(); log('front')
    O['Handguard'] = build_handguard(); O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.2, 1.0), 0.3, 1), M['bare'])
    O['Stock'] = build_stock(); O['Pad'] = build_pad(); log('lower')
    O['Cover'] = build_cover(); O['Rail'] = build_rail(); O['Irons'] = build_irons(); O['Pods'] = build_pods(); O['Rod'] = build_rod()
    lines = [('I-FIREARMS', 26.0, Z(165)), ('Series 1: I-Rifle Pro Black', 46.0, Z(172.5)), ('Design by I-Fire', 30.0, Z(180)), ('Designed in California', 40.0, Z(187.5))]
    for s, w, z in lines: DEC.append(mat(textw(s, w, 566, z, 1, SHW), M['wht']))
    O['HoloGlass'] = HOLO[0]; O['HoloGlass'].name = 'HoloGlass'
    O['Decals'] = join('Decals', DEC)
    O['GlowLed'] = join('GlowLed', GLOW)
    for k in range(10): O['GlowBar%d' % k] = join('GlowBar%d' % k, BAR[k])
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Body' for n in O if n != 'Body'}
    return finish(O, 'IRifleBlack', par, {'Trigger': P3(842, 240), 'Mag': P3(690, 286)})

run(build_all, 'irbk')
