# DAMNED BUSYA energy SMG (Uncommon Grade). Ref: Uncommon Grade/Damned Busya.jpg (single front-left 3/4 view, traced as a side view).
# Traced on refs/uncommon/dby_grid.png (crop 25,10-1345,760, x1). The photo's strong perspective stretches the grip downward, so
# heights below y 380 are compressed x0.75 by Q(). Muzzle px 5, bore (top tube) y 190. Scale: 1310 px -> 700 mm (SMG band) -> 0.53 mm/px.
# Identity: bare steel tube cluster (knurled top barrel, braided lower tube, two thin rods, coil drum with cyan glowing rings and
# read-outs, rear coil housing with knurled rings), steel muzzle end-plate holding the tubes, X-brace truss rods and a cable,
# a dark lower rail, top rail + holo sight, one-piece olive thumbhole frame: front mag-well grip, raked rear grip with stipple
# panel, stock arm with stipple and a long butt hook; wedge magazine base. Foundry stencil + hex-rosette emblem.
# Run: blender -b --python build_dby.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'dby', 'assets_uc_dby', 'dby.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 190, 0.53
C0 = (-0.34, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.15, 1.5, 0.35), C0), 'side': (rel(0.0, 2.3, 0.0), C0), 'rear': (rel(-1.15, 1.4, 0.45), C0),
         'right': (rel(1.15, -1.75, 0.33), C0), 'detail': (rel(0.35, 0.45, 0.1), (-0.3, 0, 0.0))}
GROUPS = {'upper': ['Tubes', 'Coil', 'Optic', 'Decals'], 'lower': ['Frame'], 'attach': ['Mag', 'Trigger']}
HW = 22.0
def cy_(y): return y if y <= 380 else 380 + (y - 380) * 0.75
def Q(pts): return [(x, cy_(y)) for x, y in pts]
def X(px): return P(px, 0)[0]
def Z(py): return P(0, cy_(py))[1]
def cq(pts, ch): return chamfer_poly(PP(Q(pts)), ch)
OZ = Z(40)
ZB = Z(320)                                                           # lower tube axis
ZC = Z(265)                                                           # coil drum axis

def materials():
    base_materials()
    M['od'] = worn('dby_od', '#5e6246', '#52563c', metal=0.2, rough=0.52, wear='#c8c8b8', edge=1.8, patch=0.6, scratch=0.9, dirt=0.7, seed=1601)
    M['st'] = worn('dby_st', '#8a8c8e', '#76787a', metal=1.0, rough=0.32, wear='#d0d2d4', wear_rough=0.18, edge=1.4, patch=0.6, scratch=1.0, dirt=0.8, rust=0.1, seed=1603)
    M['ds'] = worn('dby_ds', '#4a4c4e', '#3e4042', metal=1.0, rough=0.4, wear='#a8aaac', wear_rough=0.22, edge=1.6, patch=0.5, scratch=0.9, dirt=0.8, seed=1605)
    M['glw'] = simple('GlowCyan', '#30e8d8', rough=0.2, emit='#30e8d8')

def rod(p0, p1, r, m, segs=12):
    p0 = Vector(p0); p1 = Vector(p1); L = (p1 - p0).length
    o = lathe('rod', [(0, 0), (0, r), (L, r), (L, 0)], segs)
    q = Vector((1, 0, 0)).rotation_difference((p1 - p0).normalized())
    for v in o.data.vertices: v.co = p0 + q @ v.co
    return mat(o, m)

def V(px, py, y=0.0): return (X(px), y, Z(py))

def ring(x0, x1, r, zc, m, segs=32, y=0.0):
    return mat(lathe('rg', [(X(x1), 0), (X(x1), r), (X(x0), r), (X(x0), 0)], segs, (y, zc)), m)

def build_tubes():
    parts = [mat(lathe('Tubes', [(X(560), 0), (X(560), 15), (X(470), 15), (X(462), 16.5), (X(300), 16.5), (X(290), 15), (X(8), 15), (X(8), 0)], 32, (0, 0)), M['st'])]
    cut(parts[0], cyl('c', (0, 0), 7, X(60), X(0), 'X', 24))
    parts.append(ring(200, 290, 16.2, 0, M['ds']))                    # knurl band
    for k in range(12):
        parts.append(ring(203 + 7.5 * k, 206 + 7.5 * k, 16.8, 0, M['st']))
    parts.append(mat(lathe('lower', [(X(720), 0), (X(720), 14), (X(120), 14), (X(120), 0)], 28, (0, ZB)), M['st']))
    parts.append(ring(260, 560, 15.2, ZB, M['ds']))                   # braided cover
    for k in range(20):
        parts.append(ring(262 + 15 * k, 268 + 15 * k, 15.8, ZB, M['st'], 24))
    parts.append(mat(cyl('lbore', (0, ZB), 7, X(12), X(4), 'X', 20), M['dark']))
    parts.append(ring(4, 12, 15, ZB, M['st']))
    for zz, yy_ in ((Z(240), 8), (Z(266), -6)):
        parts.append(mat(lathe('thin', [(X(600), 0), (X(600), 4.5), (X(160), 4.5), (X(160), 0)], 16, (yy_, zz)), M['st']))
    for zc in (0, ZB):                                                # muzzle collars + link plate
        parts.append(mat(bevel(lathe('col', [(X(150), 0), (X(150), 20), (X(140), 23), (X(50), 23), (X(44), 20), (X(44), 0)], 36, (0, zc)), 0.6, 1), M['st']))
        parts.append(mat(lathe('mz', [(X(44), 7), (X(44), 18), (X(6), 18), (X(4), 15), (X(4), 7)], 32, (0, zc)), M['ds']))
    lk = prism('link', cq([(60, 200), (160, 200), (172, 230), (172, 320), (160, 345), (60, 345), (40, 320), (40, 230)], 8), 'Y', -16, 16)
    parts.append(mat(bevel(lk, 1.2, 2), M['st']))
    for sgn in (1, -1):
        for c in ((120, 205), (120, 345), (60, 270), (150, 380)):
            parts.append(kpin(Q([c])[0], sgn, 24, 3.4, M['ds']))
        parts.append(rod(V(110, 205, sgn * 25), V(240, 340, sgn * 22), 2.2, M['st']))     # X-brace on the end plate
        parts.append(rod(V(110, 340, sgn * 25), V(240, 230, sgn * 22), 2.2, M['st']))
    parts.append(mat(bevel(prism('lrail', cq([(120, 342), (560, 342), (560, 392), (126, 396)], 3), 'Y', -18, 18), 0.6, 2), M['ds']))
    for k in range(6):
        parts.append(mat(box('lg', X(240 + 52 * k + 40), X(240 + 52 * k), -18.6, 18.6, Z(380), Z(352)), M['st']))
    return join('Tubes', parts)

def build_coil():
    parts = [mat(lathe('Coil', [(X(1000), 0), (X(1000), 16), (X(930), 18), (X(560), 18), (X(552), 15), (X(552), 0)], 32, (0, Z(160) - 0 + 0)), M['st'])]
    for x in (900, 920, 940, 960, 980):
        parts.append(ring(x, x + 12, 19.5, Z(160), M['ds']))
    parts.append(mat(lathe('drum', [(X(910), 0), (X(910), 20), (X(900), 24), (X(600), 24), (X(590), 20), (X(590), 0)], 40, (0, ZC)), M['st']))
    for k in range(10):
        parts.append(ring(820 + 9 * k, 825 + 9 * k, 25, ZC, M['ds']))
    for x in (720, 750):
        parts.append(ring(x, x + 18, 22, ZC, M['ds']))
    for sgn in (1, -1):                                               # truss over the coil + cable
        parts.append(rod(V(600, 145, sgn * 20), V(900, 205, sgn * 22), 2.2, M['st']))
        parts.append(rod(V(600, 205, sgn * 22), V(900, 145, sgn * 20), 2.2, M['st']))
        parts.append(kpin(Q([(750, 175)])[0], sgn, 23, 3.0, M['st']))
    parts.append(rod(V(560, 300, 26), V(760, 300, 30), 2.0, M['rubber']))
    parts.append(rod(V(760, 300, 30), V(900, 290, 28), 2.0, M['rubber']))
    rl = box('trail', X(900), X(600), -14, 14, Z(126), Z(110))
    parts.append(mat(bevel(rl, 0.6, 2), M['ds']))
    for k in range(13):
        parts.append(mat(box('tt', X(610 + 22 * k + 12), X(610 + 22 * k), -14.6, 14.6, Z(110), Z(102)), M['ds']))
    parts.append(mat(bevel(box('post', X(640), X(610), -10, 10, Z(160), Z(124)), 0.6, 1), M['ds']))
    parts.append(mat(bevel(box('post', X(890), X(860), -10, 10, Z(160), Z(124)), 0.6, 1), M['ds']))
    return join('Coil', parts)

def build_glow():
    g = [mat(lathe('g1', [(X(718), 0), (X(718), 23.2), (X(650), 23.2), (X(650), 0)], 40, (0, ZC)), M['glw'])]
    for sgn in (1, -1):
        for x in (650, 676, 700):
            g.append(mat(box('gw', X(x + 18), X(x), *yy(sgn, 18.5, 19.5), Z(236), Z(222)), M['glw']))
        g.append(mat(box('gw', X(800), X(770), *yy(sgn, 18.5, 19.5), Z(184), Z(170)), M['glw']))
        g.append(mat(box('gw', X(740), X(720), *yy(sgn, 15.5, 16.5), Z(340), Z(326)), M['glw']))
    return join('GlowCyan', g)

FRAME = [(735, 300), (900, 192), (1200, 172), (1296, 156), (1312, 170), (1312, 340), (1290, 360), (1250, 360), (1228, 330), (1222, 306),
         (1060, 306), (1138, 456), (1124, 486), (948, 618), (940, 706), (700, 742), (684, 700), (732, 420)]
HOLE = [(990, 322), (1040, 322), (1092, 450), (1080, 472), (902, 568), (870, 552), (884, 400)]
def build_frame():
    f = prism('Frame', smooth(PP(Q(FRAME)), 1), 'Y', -HW, HW)
    cut(f, prism('c', smooth(PP(Q(HOLE)), 1), 'Y', -40, 40))
    for sgn in (1, -1):
        for a, b in (((790, 420), (735, 690)), ((812, 420), (760, 688)), ((836, 410), (788, 600))):
            kgroove(f, Q([a, b]), sgn, HW, 1.4, 0.9)
        kgroove(f, Q([(920, 230), (1290, 200)]), sgn, HW, 1.0, 0.7)
    parts = [mat(bevel(f, 2.4, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate(Q([(1040, 330), (1078, 330), (1118, 440), (1100, 460), (1076, 450)]), sgn, HW, 1.0, M['ds'], ch=4))
        parts.append(kplate(Q([(1210, 190), (1300, 182), (1300, 236), (1210, 240)]), sgn, HW, 1.0, M['rubber'], ch=4))
        parts.append(kpin(Q([(820, 345)])[0], sgn, HW, 4.0, M['od']))
        parts.append(kplate(Q([(940, 236), (1010, 234), (1010, 248), (940, 250)]), sgn, HW, 0.8, M['ds'], ch=2))
    parts.append(mat(bevel(box('cap', X(1310), X(1230), -HW - 0.5, HW + 0.5, Z(168), Z(156)), 1.0, 2), M['st']))
    return join('Frame', parts)

def build_mag():
    m = prism('Mag', cq([(690, 690), (926, 612), (934, 700), (700, 748)], 4), 'Y', -HW - 1, HW + 1)
    return join('Mag', [mat(bevel(m, 1.2, 2), M['ds'])])

def build_optic():
    parts = [mat(bevel(prism('obody', cq([(730, 100), (790, 100), (790, 62), (740, 60), (730, 72)], 4), 'Y', -14, 14), 0.8, 2), M['od'])]
    outer = chamfer_poly([(-17, Z(100)), (17, Z(100)), (17, Z(8)), (-17, Z(8))], 4)
    hood = prism('hood', outer, 'X', X(880), X(790))
    inner = [(-13, OZ - 14), (13, OZ - 14), (13, OZ + 14), (-13, OZ + 14)]
    cut(hood, prism('c', chamfer_poly(inner, 3), 'X', X(900), X(770)))
    parts.append(mat(bevel(hood, 0.8, 2), M['od']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(860, 60), 6, *yy(sgn, 17, 20), 'Y', 18), 0.5, 2), M['ds']))
    return join('Optic', parts), inner

def build_all():
    materials()
    O = {}
    O['Tubes'] = build_tubes(); O['Coil'] = build_coil(); O['GlowCyan'] = build_glow(); log('upper')
    O['Frame'] = build_frame(); O['Mag'] = build_mag(); log('lower')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(800), X(799)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.8, X(860), X(859.8), 'X', 12), M['dot'])])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP(Q([(944, 330), (958, 330), (974, 360), (970, 398), (958, 398), (956, 362)])), 1), 'Y', -2.6, 2.6), 0.4, 2), M['ds'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('FOUNDRY', 48), lambda u, v, s=sgn: (X(1000) - s * u, s * (HW + 0.15), Z(258) + v)))
        d.append(place(text_mesh('DAMNED BUSYA  F-04', 58), lambda u, v, s=sgn: (X(1004) - s * u, s * (HW + 0.15), Z(276) + v)))
        hexo = _flat_prism('hx', [(X(1080) + 14 * cos(pi / 6 + pi * i / 3), Z(256) + 14 * sin(pi / 6 + pi * i / 3)) for i in range(6)], 'Y', *yy(sgn, HW + 0.05, HW + 0.3))
        cut(hexo, _flat_prism('c', [(X(1080) + 11.5 * cos(pi / 6 + pi * i / 3), Z(256) + 11.5 * sin(pi / 6 + pi * i / 3)) for i in range(6)], 'Y', -40, 40))
        d.append(hexo)
        rs = _flat_prism('ro', circ(X(1080), Z(256), 8, 24), 'Y', *yy(sgn, HW + 0.05, HW + 0.3))
        cut(rs, _flat_prism('c', circ(X(1080), Z(256), 6.2, 24), 'Y', -40, 40))
        d.append(rs)
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(860), 1), round(OZ, 1))
    return finish(O, 'DamnedBusya', dict(Decals='Frame', OpticLens='Optic', OpticDot='Optic', GlowCyan='Coil'), {'Trigger': P3(950, 330), 'Mag': P3(810, 600)})

run(build_all, 'dby')
