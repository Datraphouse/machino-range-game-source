# HOT SHOTS quad-barrel pump shotgun (Uncommon Grade, Tex Mechanica). Ref: Uncommon Grade/Hot Shots ref.jpg (left profile, rotated) +
# Hot Shots.jpg (3/4). Traced on refs/uncommon/hts_grid.png (crop 128,30-282,588, rotated 90 CCW, x2). Muzzle left, cluster centre y 122.
# Scale: 1077 px muzzle -> butt = 775 mm (sawn-off quad: the DNA shotgun band, short barrels). Four 12-bore barrels in a diamond
# (front view), iridescent titanium muzzle block (blue -> violet -> bronze), olive square shroud with oval lightening holes over the
# top barrel, picatinny top rail, ribbed wood pump on the bottom barrel, steel receiver, weathered wood thumbhole stock, ring guard.
# Run: blender -b --python build_hts.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'hts', 'assets_uc_hts', 'hts.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 122, 0.72
C0 = (-0.39, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.25, 1.6, 0.4), C0), 'side': (rel(0.0, 2.4, 0.0), C0), 'rear': (rel(-1.25, 1.5, 0.5), C0),
         'right': (rel(1.25, -1.9, 0.38), C0), 'detail': (rel(0.55, 0.45, 0.12), (-0.06, 0, 0.0))}
GROUPS = {'upper': ['Block', 'Shroud', 'Barrels', 'Receiver', 'Decals'], 'lower': ['Stock', 'Guard'], 'attach': ['Pump', 'Trigger']}
HW = 36.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
BAR = [(0, 30, 11.0), (24, 0, 10.5), (-24, 0, 10.5), (0, -30, 11.0)]       # (y, z, r) diamond cluster, front view

def wood_custom(nt, c):
    g = nt.noise(nt.comb(nt.mul(c['x'], 0.9), nt.mul(c['y'], 0.35), nt.mul(c['z'], 0.012)), 0.16, 5, 0.62)
    rings = nt.math('SINE', nt.mul(g, 46.0))
    fine = nt.noise(nt.comb(nt.mul(c['x'], 0.05), c['y'], c['z']), 1.6, 3, 0.6)
    f = nt.mr(nt.add(rings, nt.mul(nt.sub(fine, 0.5), 0.9)), -0.55, 0.55)
    light = nt.mixc(nt.mr(c['n_big'], 0.35, 0.65), lin('#7a6650'), lin('#5c4a36'))     # weathered grey-brown wood (ref)
    base = nt.mixc(f, lin('#2a2016'), light)
    return dict(base=base, bump=nt.add(nt.mul(rings, 0.05), nt.mul(nt.sub(fine, 0.5), 0.05)))

def ti_custom(nt, c):
    """heat-tinted titanium: blue at the muzzle face -> violet -> bronze -> straw where it meets the olive shroud"""
    t = nt.mr(c['x'], -112.0, -4.0)                                   # 0 at the back of the block, 1 at the muzzle
    w = nt.mul(nt.sub(c['n_med'], 0.5), 0.25)
    t = nt.add(t, w)
    c1 = nt.mixc(nt.mr(t, 0.0, 0.35), lin('#b8a060'), lin('#a86a40'))
    c2 = nt.mixc(nt.mr(t, 0.3, 0.6), c1, lin('#6a3ab0'))
    c3 = nt.mixc(nt.mr(t, 0.55, 0.85), c2, lin('#1e88c8'))
    return dict(base=c3)

def materials():
    base_materials()
    M['od'] = worn('hts_od', '#6a6a4c', '#5c5c40', metal=0.35, rough=0.5, wear='#c0beb0', edge=2.2, patch=0.6, scratch=1.0, dirt=0.9, seed=801)
    M['ti'] = worn('hts_ti', '#3a6a9a', metal=1.0, rough=0.28, wear='#d0d4d8', wear_rough=0.2, edge=1.4, patch=0.3, scratch=0.9, dirt=0.4, custom=ti_custom, seed=803)
    M['wood'] = worn('hts_wood', '#6a5a46', '#54473a', rough=0.66, wear='#a09484', wear_metal=0.0, wear_rough=0.7, edge=1.4, patch=0.6, scratch=0.9, dirt=0.9, grain=0.3, seed=805)
    M['rec'] = worn('hts_rec', '#6e7072', '#5a5c5e', metal=1.0, rough=0.4, wear='#b8babc', wear_rough=0.22, edge=1.6, patch=0.8, scratch=1.0, dirt=0.8, rust=0.15, pits=0.5, seed=807)
    M['green'] = simple('GREENDECAL', '#2a9a40', rough=0.5)

def diamond(D_y, D_z, ch):
    return chamfer_poly([(0, D_z), (D_y, 0), (0, -D_z), (-D_y, 0)], ch)

# ------------------------------------------------------------------ titanium muzzle block: diamond section, 4 bores, side ports
def build_block():
    b = prism('Block', diamond(50, 54, 9), 'X', X(155), X(15))
    cs = [cyl('c', (y, z), r, X(170), X(0), 'X', 24) for y, z, r in BAR]
    for sgn in (1, -1):
        for px, py in ((70, 87), (126, 87), (70, 157), (126, 157)):
            cs.append(_flat_prism('c', [(P(px, py)[0] + 12 * cos(a * pi / 8), P(px, py)[1] + 8.5 * sin(a * pi / 8)) for a in range(16)], 'Y', *yy(sgn, 22, 60)))
    cut(b, *cs)
    parts = [mat(bevel(b, 1.6, 3), M['ti'])]
    for y, z, r in BAR:                                           # stepped crowns
        parts.append(mat(lathe('crown', [(X(10), 0), (X(10), r + 4.5), (X(22), r + 4.5), (X(22), 0)], 28, (y, z)), M['ti']))
        cut(parts[-1], cyl('c', (y, z), r, X(30), X(0), 'X', 24))
    for sgn in (1, -1):
        for c in ((40, 70), (40, 175), (140, 70), (140, 175)):
            parts.append(screw('bs', P(*c), 2.4, *yy(sgn, 25.2, 27.2), M['dark']))
    fs = prism('fs', cp([(92, 52), (132, 52), (126, 36), (98, 36)], 2), 'Y', -12, 12)         # front sight tower with ears
    cut(fs, box('c', X(118), X(106), -4, 4, Z(46), Z(30)))
    parts.append(mat(bevel(fs, 0.6, 2), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('ear', X(122), X(102), *yy(sgn, 6, 9), Z(38), Z(24)), 0.4, 1), M['dark']))
    parts.append(mat(bevel(box('post', X(113.5), X(110.5), -1.3, 1.3, Z(44), Z(25)), 0.2, 1), M['dark']))   # tip at the rear notch line (y 25)
    return join('Block', parts)

# ------------------------------------------------------------------ barrels (visible through the holes and under the shroud)
def build_barrels():
    parts = []
    for y, z, r in BAR:
        parts.append(mat(lathe('b', [(X(620), 0), (X(620), r), (X(150), r), (X(150), 0)], 24, (y, z)), M['dark'] if z >= 0 else M['rec']))
    for x in (300, 600):
        parts.append(mat(lathe('band', [(X(x + 14), 0), (X(x + 14), 12.4), (X(x), 12.4), (X(x), 0)], 24, (0, -30)), M['dark']))
    return join('Barrels', parts)

def build_shroud():
    s = prism('Shroud', chamfer_poly([(-HW, Z(141)), (HW, Z(141)), (HW, Z(52)), (-HW, Z(52))], 6), 'X', X(620), X(150))
    cs = [prism('c', chamfer_poly([(-HW + 6, Z(136)), (HW - 6, Z(136)), (HW - 6, Z(58)), (-HW + 6, Z(58))], 4), 'X', X(640), X(130))]   # hollow
    cut(s, cs[0])
    holes = []
    for i in range(10):                                            # oval lightening holes
        px = 190 + 43 * i
        holes.append(_flat_prism('c', [(P(px, 87)[0] + 13.5 * cos(a * pi / 10), P(px, 87)[1] + 9.5 * sin(a * pi / 10)) for a in range(20)], 'Y', -HW - 6, HW + 6))
    cut(s, *holes)
    for sgn in (1, -1):
        kgroove(s, [(160, 113), (615, 113)], sgn, HW, 1.2, 0.8)
    parts = [mat(bevel(s, 1.2, 2), M['od'])]
    rail = box('rail', X(620), X(45), -11, 11, Z(52), Z(43))
    cut(rail, *[box('c', X(52 + 11 * k + 6), X(52 + 11 * k), -13, 13, Z(48), Z(41)) for k in range(51)])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    rn = prism('rnotch', cp([(588, 44), (616, 44), (616, 26), (588, 26)], 1), 'Y', -12, 12)   # rear notch block
    cut(rn, box('c', X(620), X(584), -2.4, 2.4, Z(36), Z(20)))
    parts.append(mat(bevel(rn, 0.5, 2), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(586, 118), (610, 118), (610, 140), (586, 140)], sgn, HW, 1.0, M['green'], ch=2))   # green chevron tag
    return join('Shroud', parts)

def build_pump():
    p = prism('Pump', cp([(340, 150), (560, 150), (560, 196), (548, 214), (352, 214), (340, 196)], 5), 'Y', -27, 27)
    cs = []
    for i in range(5):                                             # finger scallops along the bottom
        cx = 380 + 40 * i
        cs.append(cyl('c', P(cx, 222), 11, -40, 40, 'Y', 20))
    for sgn in (1, -1):
        for i in range(4):
            cx = 400 + 40 * i
            cs.append(_flat_prism('c', [(P(cx, 184)[0] + 6 * cos(a * pi / 8), P(cx, 184)[1] + 12 * sin(a * pi / 8)) for a in range(16)], 'Y', *yy(sgn, 23, 40)))
    cut(p, *cs)
    parts = [mat(bevel(p, 2.0, 3), M['wood'])]
    parts.append(mat(lathe('ring', [(X(560), 0), (X(560), 14.5), (X(552), 14.5), (X(552), 0)], 24, (0, -30)), M['dark']))
    return join('Pump', parts)

def build_receiver():
    r = prism('Receiver', cp([(616, 56), (760, 56), (836, 92), (836, 168), (616, 168)], 5), 'Y', -30, 30)
    cut(r, prism('c', cp([(645, 94), (716, 94), (716, 110), (645, 110)], 3), 'Y', *yy(1, 24, 40)))     # ejection port (left)
    for sgn in (1, -1):
        kgroove(r, [(630, 130), (826, 130)], sgn, 30, 1.2, 0.8)
    parts = [mat(bevel(r, 1.4, 2), M['rec'])]
    for sgn in (1, -1):
        parts.append(kplate([(730, 70), (800, 84), (800, 122), (730, 122)], sgn, 29.8, 0.8, M['rec'], ch=4, rim=1.2, depth=0.5))
        parts.append(kpin((630, 150), sgn, 30, 2.4, M['steel'])); parts.append(kpin((820, 150), sgn, 30, 2.4, M['steel']))
    parts.append(mat(bevel(box('bolt', X(712), X(650), 22, 25, Z(108), Z(96)), 0.4, 1), M['steel']))
    return join('Receiver', parts)

def build_guard():
    g = cyl('Guard', P(725, 188), 15, -4.5, 4.5, 'Y', 32)
    cut(g, cyl('c', P(725, 188), 10, -8, 8, 'Y', 28))
    parts = [mat(bevel(g, 0.8, 2), M['rec'])]
    parts.append(mat(bevel(box('gtab', X(740), X(712), -5, 5, Z(176), Z(166)), 0.5, 1), M['rec']))
    return join('Guard', parts)

def build_stock():
    pts = [(776, 168), (808, 108), (836, 94), (950, 100), (962, 92), (1064, 95), (1088, 108), (1092, 250), (1072, 262), (960, 256),
           (902, 248), (862, 262), (840, 290), (808, 292), (792, 262), (780, 216)]
    s = prism('Stock', smooth(PP(pts), 1), 'Y', -21, 21)
    cut(s, _flat_prism('c', [(P(842, 180)[0] + 30 * cos(a * pi / 14), P(842, 180)[1] + 10.5 * sin(a * pi / 14)) for a in range(28)], 'Y', -30, 30))   # thumbhole
    parts = [mat(bevel(s, 3.0, 3), M['wood'])]
    parts.append(mat(bevel(box('pad', X(1096), X(1088), -18, 18, Z(250), Z(110)), 1.4, 2), M['rubber']))
    for sgn in (1, -1):
        parts.append(screw('ss', P(1060, 130), 2.6, *yy(sgn, 20.6, 22.0), M['dark']))
        parts.append(screw('ss', P(1060, 232), 2.6, *yy(sgn, 20.6, 22.0), M['dark']))
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Block'] = build_block(); O['Barrels'] = build_barrels(); O['Shroud'] = build_shroud(); O['Pump'] = build_pump(); log('front')
    O['Receiver'] = build_receiver(); O['Guard'] = build_guard(); O['Stock'] = build_stock(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(722, 170), (730, 170), (734, 188), (728, 198), (722, 196), (726, 186)]), 1), 'Y', -2.4, 2.4), 0.4, 2), M['steel'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('HOT SHOTS', 86, 238, 127) + both('TEX MECHANICA', 74, 506, 127)
    chev = strip_mesh([([(-6, 2), (0, -3), (6, 2)], [(-6, -1), (0, -6), (6, -1)]), ([(-6, 6), (0, 1), (6, 6)], [(-6, 3), (0, -2), (6, 3)])])
    d += [place(chev, lambda u, v: (X(598) - u, HW + 1.15, Z(129) + v))]
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(602), 1), round(Z(25), 1))
    return finish(O, 'HotShots', dict(Decals='Shroud'), {'Trigger': P3(726, 170), 'Pump': P3(450, 150)})

run(build_all, 'hts')
