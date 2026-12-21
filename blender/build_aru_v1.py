# A.R.U assault rifle (Uncommon Grade). Ref: Uncommon Grade/A.R.U.jpg (single front-left 3/4 view, traced as a side view).
# Traced on refs/uncommon/aru_grid.png (crop 25,90-1350,660, x1). The photo's axis tilts ~1.7 deg (stock higher), removed by Q():
# y' = y + 0.03 (x - 5). Muzzle px 5, bore y 272. Scale: 1310 px muzzle -> butt = 900 mm (AR band) -> 0.69 mm/px.
# Identity: olive top cover rising into a tall rear hump with slanted slots + hex windows, dark lower rail section with a side
# picatinny, ported box brake, under-barrel ribbed olive tube with a flashlight, olive angled mag-well plate, dark straight mag,
# holo sight, gear/bolt emblem, skeleton stock with a diagonal lower strut.
# Run: blender -b --python build_aru.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'aru', 'assets_uc_aru', 'aru.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 272, 0.69
C0 = (-0.45, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.5, 1.95, 0.45), C0), 'side': (rel(0.0, 3.0, 0.0), C0), 'rear': (rel(-1.5, 1.8, 0.55), C0),
         'right': (rel(1.5, -2.3, 0.42), C0), 'detail': (rel(0.45, 0.6, 0.12), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Cover', 'Receiver', 'Optic', 'Decals'], 'lower': ['Rail', 'Under', 'Lower', 'Grip', 'Stock'], 'attach': ['Mag', 'Trigger', 'Bolt']}
HW = 26.0
K = 0.03
def Q(pts): return [(x, y + K * (x - 5)) for x, y in pts]
def X(px): return P(px, 0)[0]
def Zq(px, py): return P(0, py + K * (px - 5))[1]
def cq(pts, ch): return chamfer_poly(PP(Q(pts)), ch)
def Pq(px, py): return P(px, py + K * (px - 5))
OZ = Zq(945, 36)

def materials():
    base_materials()
    M['od'] = worn('aru_od', '#535a3e', '#474d35', metal=0.3, rough=0.48, wear='#c4c6b6', edge=2.2, patch=0.8, scratch=1.0, dirt=0.9, rust=0.15, seed=1401)
    M['dk'] = worn('aru_dk', '#3c3e3e', '#323434', metal=0.8, rough=0.45, wear='#a6a8a6', wear_rough=0.25, edge=2.0, patch=0.6, scratch=1.0, dirt=0.9, rust=0.15, pits=0.4, seed=1403)

def build_barrel():
    parts = [mat(lathe('Barrel', [(X(360), 0), (X(360), 9.5), (X(230), 9.5), (X(230), 0)], 28, (0, 0)), M['dk'])]
    b = lathe('brake', [(X(232), 0), (X(232), 14), (X(222), 21), (X(16), 21), (X(5), 18), (X(5), 0)], 6, (0, 0))   # hex/box brake
    cut(b, cyl('c', (0, 0), 7.5, X(240), X(0), 'X', 24), *[box('c', X(x1), X(x0), sg * 9, sg * 40, Zq(x0, 292), Zq(x0, 252)) if sg > 0 else box('c', X(x1), X(x0), -40, -9, Zq(x0, 292), Zq(x0, 252)) for x0, x1 in ((40, 72), (108, 140), (146, 178)) for sg in (1, -1)])
    parts.append(mat(bevel(b, 0.8, 2), M['dk']))
    parts.append(mat(lathe('coll', [(X(232), 0), (X(232), 16), (X(184), 16), (X(184), 0)], 24, (0, 0)), M['dk']))
    for x in (192, 204, 216):
        parts.append(mat(lathe('rg', [(X(x + 5), 0), (X(x + 5), 17.5), (X(x), 17.5), (X(x), 0)], 24, (0, 0)), M['dk']))
    parts.append(mat(bevel(cyl('dial', Pq(285, 212), 11, -16, 16, 'Y', 24), 0.8, 2), M['dk']))       # gas regulator dial
    parts.append(mat(bevel(box('gblk', X(320), X(270), -12, 12, Zq(290, 258), Zq(290, 220)), 0.8, 2), M['dk']))
    return join('Barrel', parts)

def build_cover():
    c = prism('Cover', cq([(350, 168), (372, 156), (540, 146), (650, 104), (862, 98), (866, 240), (350, 242)], 6), 'Y', -HW, HW)
    cs = []
    for sgn in (1, -1):
        for x in (420, 462, 504):
            cs.append(_flat_prism('c', PP(Q([(x, 182), (x + 18, 174), (x + 46, 196), (x + 28, 204)])), 'Y', *yy(sgn, HW - 5, HW + 5)))
        cs.append(_flat_prism('c', PP(Q([(560, 160), (612, 132), (690, 132), (650, 162)])), 'Y', *yy(sgn, HW - 5, HW + 5)))
        cs.append(_flat_prism('c', PP(Q([(714, 130), (760, 128), (760, 150), (700, 152)])), 'Y', *yy(sgn, HW - 5, HW + 5)))
    cut(c, *cs)
    for sgn in (1, -1):
        kgroove(c, Q([(360, 214), (860, 214)]), sgn, HW, 1.2, 0.8)
    parts = [mat(bevel(c, 1.4, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kpin(Q([(432, 252 + 13)])[0], sgn, HW, 3.0, M['dk']))
        parts.append(kplate(Q([(840, 150), (858, 150), (858, 236), (840, 236)]), sgn, HW, 1.4, M['od'], ch=2))
    return join('Cover', parts)

def build_rail():
    r = prism('Rail', cq([(352, 240), (868, 240), (868, 300), (360, 302)], 3), 'Y', -HW + 1, HW - 1)
    parts = [mat(bevel(r, 1.0, 2), M['dk'])]
    for sgn in (1, -1):
        rb = _flat_prism('rb', cq([(495, 226), (720, 226), (720, 268), (495, 268)], 2), 'Y', *yy(sgn, HW - 1, HW + 3))
        cut(rb, *[_flat_prism('c', PP(Q([(510 + 16 * k, 224), (518 + 16 * k, 224), (518 + 16 * k, 270), (510 + 16 * k, 270)])), 'Y', *yy(sgn, HW + 1.2, HW + 6)) for k in range(13)])
        parts.append(mat(bevel(rb, 0.4, 1), M['dk']))
        parts.append(kslot(Q([(800, 262)])[0], 40, 12, sgn, HW - 1, 1.2, M['dk']))
        parts.append(kpin(Q([(380, 284)])[0], sgn, HW - 1, 2.6, M['steel']))
    return join('Rail', parts)

def build_under():
    t = prism('Under', smooth(PP(Q([(400, 306), (664, 306), (668, 392), (650, 404), (410, 404), (398, 390)])), 1), 'Y', -24, 24)
    for sgn in (1, -1):
        for k in range(6):
            kgroove(t, Q([(470 + 30 * k, 330), (470 + 30 * k, 386)]), sgn, 24, 7, 2.0)
    parts = [mat(bevel(t, 2.0, 3), M['od'])]
    lz = Zq(360, 366)
    parts.append(mat(bevel(lathe('light', [(X(404), 0), (X(404), 20), (X(330), 20), (X(322), 17), (X(322), 0)], 28, (0, lz)), 0.6, 2), M['dk']))
    parts.append(mat(cyl('lens', (0, lz), 13, X(323), X(321), 'X', 28), M['glass']))
    parts.append(mat(bevel(box('hang', X(660), X(400), -14, 14, Zq(530, 308), Zq(530, 298)), 0.6, 1), M['dk']))
    return join('Under', parts)

def build_receiver():
    r = prism('Receiver', cq([(860, 98), (1000, 96), (1030, 104), (1122, 140), (1124, 326), (868, 330)], 6), 'Y', -HW, HW)
    cut(r, prism('c', cq([(890, 130), (990, 128), (990, 190), (890, 192)], 4), 'Y', *yy(1, HW - 6, HW + 4)))
    parts = [mat(bevel(r, 1.4, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate(Q([(870, 240), (1120, 236), (1120, 326), (870, 330)]), sgn, HW - 0.2, 1.4, M['dk'], ch=3))
        parts.append(kplate(Q([(1010, 176), (1118, 176), (1118, 210), (1010, 210)]), sgn, HW, 1.0, M['dk'], ch=3))
        parts.append(kpin(Q([(900, 298)])[0], sgn, HW + 1.2, 3.4, M['steel'])); parts.append(kpin(Q([(1090, 300)])[0], sgn, HW + 1.2, 2.6, M['steel']))
    for k in range(6):
        parts.append(mat(box('fin', X(904 + 16 * k + 8), X(904 + 16 * k), *yy(1, HW - 6, HW - 2), Zq(904, 192), Zq(904, 132)), M['dk']))
    return join('Receiver', parts)

def build_lower():
    lw = prism('Lower', cq([(690, 300), (920, 300), (932, 340), (900, 382), (720, 382), (692, 330)], 4), 'Y', -HW + 2, HW - 2)
    parts = [mat(bevel(lw, 1.2, 2), M['od'])]
    g = prism('guard', cq([(940, 330), (952, 330), (954, 356), (1000, 358), (1000, 344), (1012, 344), (1012, 370), (944, 370)], 2), 'Y', -5, 5)
    parts.append(mat(bevel(g, 0.6, 2), M['dk']))
    return join('Lower', parts)

def build_grip():
    g = prism('Grip', smooth(PP(Q([(990, 326), (1060, 326), (1084, 420), (1078, 448), (1020, 452), (1004, 420), (996, 370)])), 1), 'Y', -15, 15)
    for sgn in (1, -1):
        for k in range(5):
            kgroove(g, Q([(1008 + 4 * k, 372 + 14 * k), (1062 + 4 * k, 372 + 14 * k)]), sgn, 15, 1.6, 0.9)
    return join('Grip', [mat(bevel(g, 2.0, 3), M['dk'])])

def build_mag():
    m = prism('Mag', cq([(742, 380), (900, 380), (898, 548), (740, 556)], 4), 'Y', -14, 14)
    for sgn in (1, -1):
        kgroove(m, Q([(812, 386), (812, 550)]), sgn, 14, 1.4, 0.8)
    parts = [mat(bevel(m, 1.2, 2), M['dk'])]
    for sgn in (1, -1):
        parts.append(kplate(Q([(820, 420), (888, 420), (888, 500), (820, 500)]), sgn, 14, 1.0, M['dk'], ch=4, rim=1.2, depth=0.5))
    parts.append(mat(bevel(prism('base', cq([(734, 546), (906, 540), (906, 560), (734, 566)], 3), 'Y', -16, 16), 0.8, 2), M['dk']))
    return join('Mag', parts)

def build_stock():
    s = prism('Stock', cq([(1118, 140), (1290, 130), (1312, 150), (1312, 320), (1280, 330), (1222, 332), (1210, 300), (1210, 240), (1118, 236)], 6), 'Y', -24, 24)
    parts = [mat(bevel(s, 1.6, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate(Q([(1150, 150), (1270, 146), (1270, 196), (1150, 200)]), sgn, 23.8, 1.4, M['dk'], ch=6, rim=1.4, depth=0.6))
        parts.append(kplate(Q([(1232, 230), (1286, 230), (1286, 312), (1232, 312)]), sgn, 23.8, 1.0, M['dk'], ch=4))
    parts.append(mat(bevel(prism('pad', cq([(1308, 136), (1322, 138), (1322, 322), (1308, 326)], 3), 'Y', -24, 24), 0.8, 2), M['rubber']))
    st = prism('strut', cq([(1250, 320), (1296, 320), (920, 520), (896, 500)], 3), 'Y', -10, 10)
    parts.append(mat(bevel(st, 1.0, 2), M['od']))
    return join('Stock', parts)

def build_optic():
    parts = [mat(bevel(prism('mount', cq([(870, 98), (1004, 98), (1004, 84), (870, 84)], 1), 'Y', -14, 14), 0.6, 2), M['dk'])]
    body = prism('obody', cq([(860, 86), (900, 86), (900, 58), (870, 56), (860, 66)], 4), 'Y', -16, 16)
    parts.append(mat(bevel(body, 1.0, 2), M['od']))
    outer = chamfer_poly([(-21, Zq(945, 86)), (21, Zq(945, 86)), (21, Zq(945, 10)), (-21, Zq(945, 10))], 4)
    hood = prism('hood', outer, 'X', X(1000), X(900))
    inner = [(-16, OZ - 14), (16, OZ - 14), (16, OZ + 14), (-16, OZ + 14)]
    cut(hood, prism('c', chamfer_poly(inner, 3), 'X', X(1020), X(880)))
    parts.append(mat(bevel(hood, 1.0, 2), M['od']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', Pq(970, 70), 6, *yy(sgn, 21, 24), 'Y', 18), 0.5, 2), M['dk']))
    return join('Optic', parts), inner

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Cover'] = build_cover(); O['Rail'] = build_rail(); O['Under'] = build_under(); log('front')
    O['Receiver'] = build_receiver(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Stock'] = build_stock(); log('rear')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(915), X(914)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 1.0, X(980), X(979.8), 'X', 12), M['dot'])])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP(Q([(966, 330), (978, 330), (984, 348), (978, 360), (970, 358), (972, 346)])), 1), 'Y', -2.6, 2.6), 0.4, 2), M['steel'])
    O['Bolt'] = mat(bevel(box('Bolt', X(1000), X(960), -HW - 6, -HW + 2, Zq(980, 212), Zq(980, 198)), 0.8, 2), M['steel'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('A.R.U  ASSAULT RIFLE UNIT', 92), lambda u, v, s=sgn: (X(760) - s * u, s * (HW + 0.15), Zq(760, 124) + v)))
        d.append(place(text_mesh('5.56 // FOUNDRY ORDNANCE', 80), lambda u, v, s=sgn: (X(760) - s * u, s * (HW + 0.15), Zq(760, 136) + v)))
        d.append(place(text_mesh('SAFE  SEMI  AUTO', 52), lambda u, v, s=sgn: (X(1064) - s * u, s * (HW + 1.15), Zq(1064, 196) + v)))
        g = _flat_prism('gear', [(P(960, 0)[0] + r * cos(2 * pi * i / 24), Zq(960, 150) + r * sin(2 * pi * i / 24)) for i in range(24) for r in [(8.5 if i % 2 else 6.5)]], 'Y', *yy(sgn, HW + 0.05, HW + 0.3))
        d.append(g)
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(980), 1), round(OZ, 1))
    return finish(O, 'ARU', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic'), {'Trigger': P3(970, 359), 'Mag': P3(820, 404), 'Bolt': P3(980, 234)})

run(build_all, 'aru')
