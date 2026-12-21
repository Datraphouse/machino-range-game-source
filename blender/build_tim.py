# TIME IMPERFECT compact SMG (Uncommon Grade). Ref: Uncommon Grade/Time Imperfect.jpg (front-left 3/4 photo; columns squashed 0.9 -> 1.0
# about the bore to undo near-muzzle perspective -> refs/uncommon/tim_grid.png). Muzzle face px 18, bore y 237, 1250 px -> 650 mm.
# Identity: lattice-cut suppressor, olive front shroud with skeleton side window and a triangular carry loop, raked lattice foregrip
# with hand stop, slate receiver with four cyan cell pills, holo optic on a top rail, twin olive stock arms straddling the receiver,
# olive butt block + slate pad, grip-through mag with a clear glowing extension. Original marks: "JF FOUNDRY", "JF-TIM-07".
# 3D form (D2 all-angle study): every part its own width, crowned tops (tprism/chamf), side pockets + layered lattice, twin stock arms.
import os
GID, ASSETS, GLB = 'tim', 'assets_uc_tim', 'tim.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_d, 'form3d.py'), encoding='utf8').read())

PX0, PY0, MMPX = 18, 237, 0.52
C0 = (-0.33, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(0.95, 1.25, 0.32), C0),
         'q_front_hi': (rel(1.05, 0.95, 0.75), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.85), C0),
         'q_front_low': (rel(1.0, -1.1, -0.45), C0), 'q_rear_right': (rel(-1.0, -1.25, 0.35), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.2), C0), 'under': (rel(0.0, 0.002, -2.2), C0)}
GROUPS = {'upper': ['Supp', 'Shroud', 'Handle', 'Receiver', 'Rail', 'Optic', 'Decals'], 'lower': ['Stock', 'Grip', 'Fore', 'Stop'],
          'attach': ['Mag', 'Trigger', 'Guard', 'Glow']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
OZ = Z(46)
HS, HR, HG = 27.0, 22.0, 15.0     # shroud, receiver, grip/foregrip half widths

def materials():
    base_materials()
    M['ol'] = worn('tim_ol', '#5f5e3e', '#57563a', metal=0.3, rough=0.5, wear='#b4b2a0', wear_rough=0.3, edge=1.5, patch=0.5, scratch=0.8, dirt=0.5, seed=3101)
    M['sl'] = worn('tim_sl', '#3e4852', '#37414a', metal=0.45, rough=0.44, wear='#a2acb4', wear_rough=0.28, edge=1.4, patch=0.4, scratch=0.7, dirt=0.5, seed=3103)
    M['gm'] = worn('tim_gm', '#35383b', '#2e3134', metal=1.0, rough=0.38, wear='#8d9196', wear_rough=0.22, edge=1.2, patch=0.3, scratch=0.5, dirt=0.5, seed=3105)
    M['pol'] = worn('tim_pol', '#2b3036', '#252a2f', metal=0.0, rough=0.6, wear='#5d646a', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=3107)
    M['stip'] = worn('tim_stip', '#38424a', metal=0.0, rough=0.82, wear='#7c868e', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, seed=3109)
    M['clear'] = simple('tim_clear', '#b8d8dc', 0.08)
    M['led'] = simple('tim_led', '#70fff0', 0.35, emit='#40ffe8')

def lattice(pts_px, hw, seed, rmin=3.0, rmax=6.5, pitch=16):
    """layered skeleton window: dark backing + gunmetal lattice plate with irregular holes, both inside a side pocket."""
    import random
    rnd = random.Random(seed)
    xs = [p[0] for p in pts_px]; ys = [p[1] for p in pts_px]
    out = []
    back = _flat_prism('lb', cp(pts_px, 2), 'Y', -hw + 7.5, hw - 7.5); out.append(mat(back, M['dark']))
    for s in (1, -1):
        pl = _flat_prism('lp', cp(pts_px, 2), 'Y', *yy(s, hw - 6.5, hw - 3.2))
        holes = []
        y = min(ys) + 8
        r = 0
        while y < max(ys) - 4:
            x = min(xs) + 8 + (pitch / 2 if r % 2 else 0)
            while x < max(xs) - 4:
                cx, cy = x + rnd.uniform(-3, 3), y + rnd.uniform(-2, 2)
                rad = rnd.uniform(rmin, rmax)
                n = rnd.choice((5, 6, 7))
                poly = [(X(cx) + rad * cos(2 * pi * k / n + rnd.uniform(-.2, .2)), Z(cy) + rad * 0.8 * sin(2 * pi * k / n + rnd.uniform(-.2, .2))) for k in range(n)]
                holes.append(_flat_prism('c', poly, 'Y', *yy(s, hw - 8, hw)))
                x += pitch
            y += pitch * 0.8; r += 1
        cut(pl, *holes)
        out.append(mat(bevel(pl, 0.5, 1), M['gm']))
    return out

# ------------------------------------------------------------------ suppressor
def build_supp():
    c = (0, 0)
    tube = lathe('Supp', [(X(268), 0), (X(268), 17.5), (X(58), 17.5), (X(58), 0)], 40, c)
    cut(tube, cyl('c', c, 13.5, X(275), X(50), 'X', 40))
    cuts = []
    for k, x in enumerate(range(80, 255, 34)):
        for ax in ('Y', 'Z'):
            if ax == 'Y':
                dia = [(X(x) + 14, 0), (X(x), 12), (X(x) - 14, 0), (X(x), -12)]
                cuts.append(_flat_prism('c', dia, 'Y', -25, 25))
                chev = [(X(x + 17) + 9, 6), (X(x + 17) + 4, 14), (X(x + 17) - 9, 3), (X(x + 17) - 9, -3), (X(x + 17) + 4, -14), (X(x + 17) + 9, -6), (X(x + 17), 0)]
                if x + 17 < 255: cuts.append(_flat_prism('c', chev, 'Y', -25, 25))
            else:
                dia = [(X(x + 17) + 12, 0), (X(x + 17), 9), (X(x + 17) - 12, 0), (X(x + 17), -9)]
                if x + 17 < 255: cuts.append(_zprism(dia))
    cut(tube, *cuts)
    parts = [mat(bevel(tube, 0.5, 1), M['gm'])]
    parts.append(mat(lathe('cap', [(X(18), 9), (X(18), 17), (X(22), 19.5), (X(52), 19.5), (X(58), 18), (X(58), 9)], 40, c), M['gm']))
    for x in (30, 42):
        parts.append(mat(lathe('rg', [(X(x + 2), 0), (X(x + 2), 20.2), (X(x - 2), 20.2), (X(x - 2), 0)], 40, c), M['steel']))
    parts.append(mat(lathe('col', [(X(300), 0), (X(300), 21), (X(272), 21), (X(268), 19.5), (X(262), 19.5), (X(262), 0)], 40, c), M['gm']))
    parts.append(mat(lathe('bore', [(X(56), 0), (X(56), 8.5), (X(20), 8.5), (X(20), 0)], 24, c), M['dark']))
    parts.append(mat(lathe('brl', [(X(300), 0), (X(300), 6.5), (X(262), 6.5), (X(262), 0)], 24, c), M['dark']))
    return join('Supp', parts)

def _zprism(pts_xy):
    bm = bmesh.new()
    lo = [bm.verts.new((x, y, -25)) for x, y in pts_xy]; hi = [bm.verts.new((x, y, 25)) for x, y in pts_xy]
    n = len(pts_xy)
    bm.faces.new(lo[::-1]); bm.faces.new(hi)
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mk('c', bm)

# ------------------------------------------------------------------ front shroud + carry loop
SHROUD = [(288, 150), (300, 140), (642, 140), (748, 292), (748, 334), (690, 346), (300, 346), (288, 334)]
WIN = [(335, 209), (560, 213), (628, 251), (626, 262), (340, 281)]
def build_shroud():
    s = tprism('Shroud', cp(SHROUD, 5), HS, top=13, bot=13, ends=9)
    cut(s, cyl('c', (0, 0), 21.5, X(310), X(250), 'X', 40))
    pocket(s, WIN, HS, depth=8.5, ch=4)
    for sgn in (1, -1):
        kgroove(s, [(468, 206), (572, 148)], sgn, HS, 1.4, 1.0)
        kgroove(s, [(300, 300), (690, 300)], sgn, HS, 1.2, 0.8)
        kgroove(s, [(640, 146), (650, 300)], sgn, HS, 1.2, 0.8)
    parts = [mat(bevel(s, 1.2, 2), M['ol'])]
    parts += lattice(WIN, HS, 31)
    for sgn in (1, -1):
        parts.append(kplate([(312, 290), (620, 286), (640, 300), (640, 332), (312, 334)], sgn, HS, 2.6, M['ol'], ch=4))
        parts.append(kplate([(306, 152), (568, 152), (470, 204), (306, 204)], sgn, HS, 2.8, M['ol'], ch=4))
        parts.append(kplate([(380, 292), (460, 285), (462, 290), (382, 297)], sgn, HS + 2.6, 0.6, M['steel'], ch=0.5))
        for x, y in ((330, 160), (330, 320), (520, 330), (625, 165), (705, 300)):
            parts.append(kpin((x, y), sgn, HS if y < 286 or x > 640 else HS + 2.6, 2.2, M['steel']))
    # front face plate: stepped ring around the collar
    parts.append(mat(bevel(prism('ff', cp([(284, 160), (292, 160), (292, 330), (284, 330)], 2), 'Y', -HS + 4, HS - 4), 0.8, 2), M['sl']))
    return join('Shroud', parts)

def build_handle():
    h = tprism('Handle', cp([(288, 100), (300, 92), (560, 57), (728, 57), (736, 65), (736, 88), (652, 88), (672, 146), (288, 146)], 4), 12.0, top=4.5, bot=1.5, ends=2)
    through(h, [(326, 114), (514, 89), (566, 146), (326, 146)], ch=5)
    parts = [mat(bevel(h, 0.9, 2), M['ol'])]
    rs = tprism('rs', cp([(628, 88), (732, 88), (732, 124), (628, 124)], 3), 10.0, top=3, bot=1, ends=1)
    cut(rs, prism('c', cp([(650, 92), (720, 92), (720, 100), (650, 100)], 1), 'Y', -6, 6))
    parts.append(mat(bevel(rs, 0.6, 1), M['sl']))
    for sgn in (1, -1):
        parts.append(kpin((585, 72), sgn, 12, 2.0, M['steel']))
        parts.append(kpin((705, 72), sgn, 12, 2.0, M['steel']))
    return join('Handle', parts)

# ------------------------------------------------------------------ receiver, rail, optic
REC_F = [(640, 142), (705, 128), (995, 128), (1000, 140), (870, 140), (870, 300), (760, 306), (748, 292)]
REC_R = [(868, 140), (1092, 140), (1092, 205), (930, 262), (868, 268)]
def build_receiver():
    r = tprism('Receiver', cp(REC_F, 4), HR, top=11, bot=9, ends=6)
    slot = [(752, 168), (930, 168), (930, 202), (752, 202)]
    pocket(r, slot, HR, depth=4.0, ch=12)
    pocket(r, [(752, 232), (850, 232), (850, 262), (752, 262)], HR, depth=3.0, sides=(-1,), ch=3)      # ejection port (right)
    pocket(r, [(700, 152), (770, 152), (770, 162), (700, 162)], HR, depth=4.0, sides=(1,), ch=2)       # charging slot (left)
    for sgn in (1, -1):
        kgroove(r, [(705, 225), (870, 225)], sgn, HR, 1.0, 0.7)
    parts = [mat(bevel(r, 1.0, 2), M['sl'])]
    rr = tprism('rr', cp(REC_R, 4), 15.0, top=7, bot=4, ends=4)
    parts.append(mat(bevel(rr, 0.8, 2), M['sl']))
    for sgn in (1, -1):
        bar = _flat_prism('bar', cp([(758, 177), (925, 177), (925, 194), (758, 194)], 6), 'Y', *yy(sgn, HR - 4.2, HR - 1.5))
        parts.append(mat(bevel(bar, 0.4, 1), M['steel']))
        parts.append(kplate([(955, 130), (1000, 130), (1045, 185), (995, 188)], sgn, 15.0, 3.0, M['sl'], ch=3))
        parts.append(kplate([(760, 236), (845, 236), (845, 258), (760, 258)], sgn, HR - 3, 0.5, M['steel'], ch=1) if sgn < 0 else None)
        parts.append(kplate([(760, 270), (860, 270), (860, 298), (760, 298)], sgn, HR, 2.6, M['sl'], ch=3))
        for x, y in ((720, 140), (985, 145), (765, 284), (850, 284)):
            parts.append(kpin((x, y), sgn, HR + (2.6 if y > 270 else 0), 2.0, M['steel']))
    # charging knob (left) + selector levers
    parts.append(mat(bevel(cyl('ch', P(708, 157), 4.5, HR - 3, HR + 9, 'Y', 16), 0.6, 1), M['gm']))
    parts.append(mat(bevel(box('chk', X(716), X(700), HR + 6, HR + 11, Z(165), Z(149)), 0.8, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(bevel(_flat_prism('sel', cp([(842, 282), (872, 274), (876, 282), (846, 291)], 2), 'Y', *yy(sgn, HR + 2.6, HR + 5)), 0.4, 1), M['gm']))
    return join('Receiver', [p for p in parts if p])

def build_rail():
    r = tprism('Rail', cp([(730, 113), (994, 113), (994, 129), (730, 129)], 2), 10.0, top=2, bot=0.5, ends=1)
    for k in range(13):
        x = 742 + 19 * k
        cut(r, box('c', X(x + 6), X(x), -12, 12, Z(119), Z(110)))
    return mat(bevel(r, 0.4, 1), M['gm'])

def build_optic():
    base = tprism('ob', cp([(753, 78), (940, 78), (940, 113), (753, 113)], 4), 15.0, top=4, bot=1.5, ends=2)
    parts = [mat(bevel(base, 0.6, 2), M['sl'])]
    hood = tprism('Optic', cp([(805, 22), (822, 16), (930, 16), (940, 26), (940, 82), (805, 82)], 5), 18.0, top=5, bot=0, ends=2)
    cut(hood, box('c', X(960), X(790), -13.5, 13.5, OZ - 12.5, OZ + 12.5))
    parts.append(mat(bevel(hood, 0.7, 2), M['ol']))
    for sgn in (1, -1):
        parts.append(kplate([(890, 70), (930, 70), (930, 92), (890, 92)], sgn, 15.0, 3.5, M['sl'], ch=2))
        parts.append(mat(bevel(box('btn', X(912), X(898), *yy(sgn, 18, 21), Z(80), Z(68)), 0.5, 1), M['gm']))
    parts.append(mat(bevel(cyl('knob', P(875, 104), 6.5, -21, 21, 'Y', 20), 0.6, 1), M['gm']))
    parts.append(mat(bevel(box('clamp', X(860), X(780), -16.5, 16.5, Z(118), Z(110)), 0.6, 1), M['gm']))
    return join('Optic', parts)

# ------------------------------------------------------------------ stock
ARM = [(852, 236), (1078, 122), (1162, 117), (1162, 205), (1092, 272), (950, 274), (905, 293), (862, 293)]
def build_stock():
    parts = []
    for sgn in (1, -1):
        a = tprism('arm', cp(ARM, 6), 5.0, top=3.5, bot=1.5, ends=1.5, yc=sgn * 20.5)
        through(a, [(990, 210), (1075, 168), (1080, 180), (995, 222)], ch=2)
        parts.append(mat(bevel(a, 0.7, 2), M['ol']))
        parts.append(kplate([(1000, 160), (1070, 128), (1120, 125), (1120, 140), (1010, 175)], sgn, 25.5, 1.5, M['ol'], ch=2))
        parts.append(kpin((1092, 255), sgn, 25.5, 2.2, M['steel']))
        parts.append(kpin((875, 278), sgn, 25.5, 2.2, M['steel']))
    blk = tprism('blk', cp([(1085, 117), (1165, 117), (1165, 408), (1112, 410), (1088, 392)], 8), 24.0, top=10, bot=8, ends=8)
    pocket(blk, [(1100, 290), (1150, 290), (1150, 380), (1100, 380)], 24.0, depth=3, ch=6)
    parts.append(mat(bevel(blk, 1.0, 2), M['ol']))
    pad = tprism('pad', smooth(PP([(1150, 113), (1266, 115), (1272, 160), (1254, 240), (1270, 330), (1282, 400), (1262, 422), (1150, 420)]), 1), 26.5, top=12, bot=10, ends=10)
    pocket(pad, [(1196, 300), (1210, 296), (1245, 355), (1232, 362)], 26.5, depth=4, ch=1)
    parts.append(mat(bevel(pad, 1.0, 2), M['sl']))
    parts.append(mat(bevel(box('butt', X(1286), X(1262), -24, 24, Z(410), Z(122)), 1.5, 2), M['pol']))
    for k in range(9):
        parts.append(mat(box('rb', X(1288), X(1284), -22, 22, Z(140 + 30 * k + 8), Z(140 + 30 * k)), M['pol']))
    return join('Stock', [p for p in parts if p])

# ------------------------------------------------------------------ grip, mag, foregrip, stop, guard
def build_grip():
    g = tprism('Grip', cp([(812, 296), (905, 291), (938, 300), (928, 372), (812, 374)], 6), 17.0, top=8, bot=0, ends=8)
    pocket(g, [(868, 287), (932, 294), (925, 338), (878, 332)], 17.0, depth=4.5, ch=6)
    parts = [mat(bevel(g, 1.0, 2), M['ol'])]
    h = tprism('mh', cp([(810, 366), (926, 366), (919, 604), (812, 606)], 5), HG, top=0, bot=6, ends=10)
    parts.append(mat(bevel(h, 1.0, 2), M['sl']))
    for sgn in (1, -1):
        parts.append(kplate([(822, 420), (858, 420), (858, 590), (822, 590)], sgn, HG, 2.6, M['stip'], ch=4))
        parts.append(kplate([(820, 376), (918, 376), (918, 392), (820, 392)], sgn, HG, 1.5, M['ol'], ch=2))
        parts.append(kpin((900, 585), sgn, HG, 2.0, M['steel']))
    return join('Grip', parts)

def build_mag():
    m = tprism('Mag', cp([(822, 540), (910, 540), (903, 718), (894, 728), (820, 702)], 3), 12.5, top=0, bot=4, ends=4)
    parts = [mat(bevel(m, 0.8, 2), M['clear'])]
    parts.append(mat(bevel(box('mbase', X(905), X(818), -13.5, 13.5, Z(560), Z(540)), 0.8, 2), M['gm']))
    parts.append(mat(bevel(_flat_prism('mfoot', cp([(818, 690), (900, 716), (896, 732), (816, 706)], 2), 'Y', -13.8, 13.8), 0.6, 1), M['gm']))
    for sgn in (1, -1):
        for y in (600, 630, 660):
            parts.append(kpin((842, y), sgn, 12.5, 1.6, M['steel']))
    return join('Mag', parts)

def build_fore():
    f = tprism('Fore', cp([(455, 343), (622, 343), (714, 586), (702, 606), (602, 606), (489, 362)], 6), HG, top=0, bot=6, ends=10)
    FW = [(497, 360), (604, 356), (612, 452), (560, 470), (520, 420)]
    pocket(f, FW, HG, depth=8.0, ch=4)
    parts = [mat(bevel(f, 1.0, 2), M['ol'])]
    parts += lattice(FW, HG, 37, rmin=2.6, rmax=5.5, pitch=13)
    for sgn in (1, -1):
        parts.append(kplate([(530, 470), (600, 455), (660, 585), (612, 598)], sgn, HG, 2.8, M['sl'], ch=5))
        parts.append(kplate([(628, 390), (650, 388), (700, 560), (680, 568)], sgn, HG, 2.0, M['sl'], ch=3))
        parts.append(kpin((470, 352), sgn, HG, 2.0, M['steel']))
        parts.append(kpin((690, 590), sgn, HG, 2.0, M['steel']))
    return join('Fore', parts)

def build_stop():
    s = tprism('Stop', smooth(PP([(300, 344), (352, 344), (360, 358), (348, 384), (330, 404), (310, 406), (300, 396)]), 1), 12.5, top=0, bot=4, ends=4)
    parts = [mat(bevel(s, 0.8, 2), M['sl'])]
    for sgn in (1, -1):
        parts.append(kplate([(306, 352), (322, 352), (322, 395), (306, 395)], sgn, 12.5, 1.2, M['ol'], ch=2))
    return join('Stop', parts)

def build_guard():
    g = _flat_prism('Guard', smooth(PP([(712, 308), (728, 308), (728, 364), (798, 368), (812, 358), (814, 378), (800, 384), (722, 382), (712, 370)]), 1), 'Y', -4.5, 4.5)
    return mat(bevel(g, 0.8, 2), M['gm'])

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['Shroud'] = build_shroud(); O['Handle'] = build_handle(); log('front')
    O['Receiver'] = build_receiver(); O['Rail'] = build_rail(); O['Optic'] = build_optic(); log('rec')
    O['OpticLens'] = mat(box('OpticLens', X(872), X(870), -13, 13, OZ - 12, OZ + 12), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.7, X(871.2), X(870.8), 'X', 12), M['dot'])])
    O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Fore'] = build_fore(); O['Stop'] = build_stop()
    O['Guard'] = build_guard(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(772, 300), (785, 300), (793, 320), (787, 346), (777, 346), (783, 322)]), 1), 'Y', -2.8, 2.8), 0.4, 2), M['gm'])
    g = []
    for sgn in (1, -1):
        for cx in (790, 825, 860, 894):
            g.append(mat(bevel(_flat_prism('Glow', cp([(cx - 9, 160), (cx + 9, 160), (cx + 9, 214), (cx - 9, 214)], 4), 'Y', *yy(sgn, HR - 4, HR + 1.6)), 0.8, 2), M['led']))
    g.append(mat(bevel(box('Glow', X(888), X(838), -8, 8, Z(650), Z(578)), 1.0, 2), M['led']))
    O['Glow'] = join('Glow', g)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF FOUNDRY', 48), lambda u, v, s=sgn: (X(815) - s * u, s * (HR + 0.15), Z(158) + v)))
        d.append(place(text_mesh('TIME IMPERFECT  //  CAL 9 JF', 92), lambda u, v, s=sgn: (X(470) - s * u, s * (HS + 2.75), Z(322) + v)))
        d.append(place(text_mesh('JF-TIM-07', 30), lambda u, v, s=sgn: (X(1105) - s * u, s * (24.15), Z(200) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(871), 1), round(OZ, 1))
    return finish(O, 'TimeImperfect', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic', Glow='Receiver'),
                  {'Trigger': P3(778, 300), 'Mag': P3(866, 540)})

run(build_all, 'tim')
