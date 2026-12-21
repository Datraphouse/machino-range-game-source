# Sage anti-materiel bolt rifle (series 3, #19). Ref: refs/series3/20.jpg (traced in image px, near side view, bore at y 355).
# Working layout: octagonal brake, fluted heavy barrel, octagonal windowed handguard, receiver with bolt + handle and exposed
# recoil spring, rail + big thermal scope (amber objective), box magazine + release, trigger, pistol grip, thumbhole stock,
# adjustable cheek rest, butt pad, rear monopod.
# Run: blender -b --python build_amr.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'amr', 'assets_am', 'amr.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])
SEAMS = False

PX0, PY0, MMPX = 40, 355, 0.9
C0 = (-0.72, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.5, 1.9, 0.5), C0), 'side': (rel(0.0, 3.1, 0.0), C0), 'rear': (rel(-1.5, 1.6, 0.5), C0),
         'right': (rel(1.5, -2.0, 0.45), C0), 'detail': (rel(-0.1, 0.9, 0.12), (-1.0, 0, 0.05))}
GROUPS = {'upper': ['Handguard', 'Receiver', 'Barrel'], 'lower': ['Stock', 'Grip', 'Monopod'], 'attach': ['Scope', 'Mag', 'Bolt', 'Trigger']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
HWR, HWS = 30.0, 28.0

def materials():
    base_materials()
    M['sage'] = worn('amr_sage', '#8d9884', '#7e8976', rough=0.6, wear='#3a3d38', wear_metal=0.7, edge=2.2, patch=1.2, scratch=1.2, dirt=1.6, grain=0.12, seed=201)
    M['dk'] = worn('amr_dk', '#323436', '#2a2c2e', metal=0.75, rough=0.45, wear='#8a8c8e', edge=1.8, patch=0.8, scratch=1.0, dirt=1.2, seed=203)
    M['bbl'] = worn('amr_bbl', '#3b3c3d', '#313233', metal=0.9, rough=0.36, wear='#a5a7a8', edge=2.2, patch=1.1, scratch=1.0, dirt=1.4, seed=205)
    M['lens'] = simple('AMBERLENS', '#d98a20', rough=0.05, emit='#c06a08')
    M['lens'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.5
    M['amber'] = simple('AMRAMB', '#ffb040', rough=0.3, emit='#ff9a20')
    M['amber'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6.0

def fil(pts, r=6.0, n=3):
    """fixed-radius corner fillets (keeps boxy shapes boxy, unlike Chaikin smoothing)"""
    out = []; N = len(pts)
    for i in range(N):
        p0, p1, p2 = Vector((*pts[i - 1], 0)), Vector((*pts[i], 0)), Vector((*pts[(i + 1) % N], 0))
        a_, b_ = (p0 - p1), (p2 - p1)
        rr = min(r, a_.length * 0.45, b_.length * 0.45)
        a_.normalize(); b_.normalize()
        s0, s1 = p1 + a_ * rr, p1 + b_ * rr
        for k in range(n + 1):
            t = k / n; q = (1 - t) ** 2 * s0 + 2 * (1 - t) * t * p1 + t * t * s1
            out.append((q.x, q.y))
    return out
def oct_lathe(name, x0, x1, r, cz=0.0):
    o = lathe(name, [(X(x0), 0), (X(x0), r), (X(x1), r), (X(x1), 0)], 8, (0, cz)); spin(o, pi / 8, cz); return o

def build_barrel():
    parts = []
    br = oct_lathe('brake', 40, 275, 58 * MMPX)
    cut(br, cyl('c', (0, 0), 12, X(300), X(20), 'X', 28))
    for sgn in (1, -1):
        for j in range(2): cut(br, prism('c', smooth(PP([(95 + j * 75, 320), (150 + j * 75, 320), (152 + j * 75, 390), (93 + j * 75, 390)]), 1), 'Y', *yy(sgn, 8, 70)))
    parts.append(mat(bevel(br, 3.0, 3), M['dk']))
    b = lathe('Barrel', [(X(270), 0), (X(270), 24), (X(520), 24), (X(520), 0)], 40)
    fl = []
    for k in range(6):
        f = box('c', X(500), X(300), -3, 3, 21, 30); spin(f, k * pi / 3, 0); fl.append(f)
    cut(b, *fl)
    parts.append(mat(b, M['bbl']))
    parts.append(mat(lathe('bbl2', [(X(500), 0), (X(500), 26), (X(960), 26), (X(960), 0)], 32), M['bbl']))
    return join('Barrel', parts)

def build_handguard():
    h = oct_lathe('Handguard', 500, 955, 56 * MMPX, Z(345))
    cut(h, cyl('c', (0, Z(345)), 34, X(990), X(480), 'X', 32))
    cs = []
    for k in range(5):
        x = 645 + k * 52
        for sgn in (1, -1):
            cs.append(prism('c', smooth(PP([(x, 293), (x + 34, 293), (x + 34, 312), (x, 312)]), 1), 'Y', *yy(sgn, 20, 70)))
            cs.append(prism('c', smooth(PP([(x, 370), (x + 34, 370), (x + 34, 389), (x, 389)]), 1), 'Y', *yy(sgn, 20, 70)))
        cs.append(box('c', X(x + 34), X(x), -10, 10, Z(330), Z(250)))
    cut(h, *cs)
    parts = [mat(bevel(h, 2.2, 3), M['sage'])]
    parts.append(mat(bevel(oct_lathe('cap', 495, 510, 58 * MMPX, Z(345)), 1.5, 2), M['sage']))
    cut(parts[-1], cyl('c', (0, 0), 28, X(520), X(480), 'X', 28))
    for sgn in (1, -1):
        for x in (600, 900): parts.append(kpin((x, 345), sgn, 49.5, 3.2, M['dk']))
    return join('Handguard', parts)

def build_receiver():
    r = plof('Receiver', [(890, 268), (1340, 268)], [(890, 400), (1100, 402), (1340, 395)], [(890, HWR), (1340, HWR)], 890, 1340, 36, 40, 0.38)
    cut(r, prism('c', smooth(PP([(1110, 292), (1280, 292), (1280, 352), (1110, 352)]), 2), 'Y', -40, 40))          # spring window
    cut(r, prism('c', smooth(PP([(1270, 290), (1320, 290), (1320, 330), (1270, 330)]), 1), 'Y', 10, 40))           # bolt-handle slot (right)
    for sgn in (1, -1):
        kgroove(r, [(905, 330), (1100, 330)], sgn, HWR, 1.6, 1.2)
        kgroove(r, [(960, 268), (1050, 340), (1100, 340)], sgn, HWR, 1.6, 1.2)
    parts = [mat(r, M['sage'])]
    for sgn in (1, -1):
        sp = rshell('sideplate', PP(fil([(900, 282), (1095, 282), (1105, 300), (1105, 360), (1080, 378), (900, 378)], 6)), 'Y', *yy(sgn, HWR - 1, HWR + 3), R=2.2, crown=0.8, K=4)
        cut(sp, box('c', X(1060), X(940), *yy(sgn, HWR + 1.6, HWR + 6), Z(352), Z(342)))
        parts.append(mat(sp, M['sage']))
        for x, y in ((915, 295), (915, 365), (1085, 295), (1070, 365)): parts.append(kpin((x, y), sgn, HWR + 3, 2.6, M['dk']))
        parts.append(mat(rshell('rp', PP(fil([(1290, 285), (1335, 285), (1335, 390), (1290, 390)], 4)), 'Y', *yy(sgn, HWR - 1, HWR + 2.4), R=1.6, K=3), M['dk']))
    tc = rshell('topcov', PP(fil([(895, 268), (1100, 268), (1110, 276), (1110, 284), (895, 284)], 4)), 'Y', -HWR + 4, HWR - 4, R=2, K=3)
    parts.append(mat(tc, M['dk']))
    lw = plof('lower', [(840, 380), (1110, 380)], [(840, 445), (1110, 450)], [(840, HWR - 6), (1110, HWR - 6)], 840, 1110, 20, 28, 0.45)
    parts.append(mat(lw, M['dk']))
    for k in range(3): cut(lw, *[box('c', X(870 + k * 70 + 50), X(870 + k * 70), *yy(s, HWR - 9, HWR), Z(432), Z(398)) for s in (1, -1)])
    rail = box('rail', X(1290), X(900), -14, 14, Z(268), Z(252))
    cut(rail, *[box('c', X(912 + k * 22 + 10), X(912 + k * 22), -16, 16, Z(258), Z(248)) for k in range(17)])
    parts.append(mat(bevel(rail, 0.6, 1), M['dk']))
    sp = helix(X(1275), X(1115), 17, 11, 3.2, Z(322), 0, 260)
    parts.append(mat(sp, M['steel']))
    parts.append(mat(cyl('guide', (0, Z(322)), 6, X(1290), X(1100), 'X', 20), M['bbl']))
    for sgn in (1, -1):
        for x in (960, 1010): parts.append(kpin((x, 282), sgn, HWR, 3, M['dk']))
        parts.append(mat(bevel(box('mrel', X(1185), X(1160), *yy(sgn, HWR - 1, HWR + 4), Z(392), Z(376)), 0.6, 2), M['dk']))
        parts.append(mat(bevel(box('led', X(1085), X(1060), *yy(sgn, HWR - 0.5, HWR + 1), Z(300), Z(296)), 0.3, 1), M['amber']))
    return join('Receiver', parts)

def build_bolt():
    parts = [mat(cyl('Bolt', (0, Z(322)), 14, X(1330), X(1285), 'X', 28), M['bbl'])]
    h = cyl('arm', P(1305, 312), 5, 10, 48, 'Y', 16); parts.append(mat(h, M['bbl']))
    k = lathe('knob', [(0, 0), (0, 9), (5, 11), (14, 11), (18, 8), (18, 0)], 24)
    for v in k.data.vertices: v.co.x, v.co.y = v.co.y + X(1305), v.co.x + 46
    for v in k.data.vertices: v.co.z += Z(312)
    parts.append(mat(k, M['dk']))
    return join('Bolt', parts)

def build_scope():
    parts = []
    cz = Z(165)
    body = rshell('Scope', PP(fil([(915, 80), (1180, 95), (1180, 240), (930, 240), (905, 215), (905, 105)], 6)), 'Y', -52, 52, R=6, crown=2.5, K=5)
    cut(body, cyl('c', (X(985), 0), 62, -30, 30, 'Y', 48) if False else lathe('c', [(X(960), 0), (X(960), 66), (X(870), 66), (X(870), 0)], 48, (0, cz)))
    parts.append(mat(body, M['sage']))
    hood = rshell('hood', PP(fil([(890, 62), (935, 70), (935, 250), (890, 258)], 5)), 'X' if False else 'Y', -62, 62, R=4, crown=1.0, K=4)   # flared sun-hood
    cut(hood, box('c', X(960), X(860), -50, 50, Z(238), Z(76)))
    parts.append(mat(hood, M['sage']))
    for sgn in (1, -1): parts.append(mat(rshell('strip', PP(fil([(1000, 225), (1170, 225), (1170, 232), (1000, 232)], 2)), 'Y', *yy(sgn, 52, 55), R=1, K=3), M['dk']))
    lens = lathe('lens', [(X(934), 0), (X(934), 62), (X(930), 62), (X(926), 40), (X(924), 0)], 48, (0, cz))
    parts.append(mat(lens, M['lens']))
    parts.append(mat(bevel(lathe('bez', [(X(936), 58), (X(936), 68), (X(918), 68), (X(918), 62), (X(922), 58)], 48, (0, cz)), 0.8, 2), M['dk']))
    parts.append(mat(lathe('ret', [(X(923.5), 12), (X(923.5), 13.5), (X(923), 13.5), (X(923), 12)], 40, (0, cz)), M['amber']))
    rear = rshell('rear', PP(fil([(1170, 115), (1300, 115), (1300, 240), (1170, 240)], 6)), 'Y', -34, 34, R=4, crown=1.4, K=4)
    parts.append(mat(rear, M['sage']))
    parts.append(mat(lathe('eye', [(X(1290), 0), (X(1290), 30), (X(1340), 30), (X(1350), 36), (X(1368), 36), (X(1368), 26), (X(1355), 26), (X(1355), 0)], 40, (0, Z(170))), M['dk']))
    parts.append(mat(lathe('knob', [(0, 0), (0, 14), (12, 14), (12, 0)], 28), M['dk']))
    kb = parts[-1]
    for v in kb.data.vertices: x, y, z = v.co.x, v.co.y, v.co.z; v.co.x, v.co.y, v.co.z = X(1215) + y, z, Z(110) + x * 0 - x
    for sgn in (1, -1):
        parts.append(mat(rshell('lrf', PP(fil([(1180, 130), (1215, 130), (1215, 175), (1180, 175)], 6)), 'Y', *yy(sgn, 33, 40), R=1.5, K=3), M['dk']))
        parts.append(mat(cyl('lrfl', P(1197, 152), 12, *yy(sgn, 39.5, 41), 'Y', 28), M['lens']))
        parts.append(mat(rshell('io', PP(fil([(1225, 185), (1250, 185), (1250, 215), (1225, 215)], 6)), 'Y', *yy(sgn, 33.5, 36), R=1, K=3), M['dk']))
        parts.append(mat(rshell('vent', PP(fil([(1060, 180), (1120, 180), (1120, 200), (1060, 200)], 6)), 'Y', *yy(sgn, 53, 55.5), R=1, K=3), M['dk']))
    for x in (1010, 1150):
        parts.append(mat(bevel(box('mnt', X(x + 40), X(x), -18, 18, Z(268), Z(236)), 1.2, 2), M['dk']))
    return join('Scope', parts)

def build_mag():
    m = rshell('Mag', PP(fil([(1105, 400), (1245, 400), (1248, 540), (1110, 545)], 6)), 'Y', -24, 24, R=3, crown=0.8, K=4)
    cs = [box('c', X(1230), X(1214), *yy(s, 22, 30), Z(520), Z(420)) for s in (1, -1)]                        # round-count window
    cs += [box('c', X(1200 - k * 18), X(1194 - k * 18), *yy(s, 23, 30), Z(525), Z(430)) for k in range(4) for s in (1, -1)]  # grip ribs
    cut(m, *cs)
    parts = [mat(m, M['sage'])]
    for s in (1, -1): parts.append(mat(box('win', X(1229), X(1215), *yy(s, 21.5, 22.5), Z(519), Z(421)), M['lens']))
    bp = rshell('base', PP(fil([(1100, 540), (1255, 535), (1258, 565), (1102, 570)], 4)), 'Y', -27, 27, R=2.4, K=3)
    parts.append(mat(bp, M['dk']))
    parts.append(mat(rshell('tab', PP(fil([(1240, 548), (1268, 546), (1268, 560), (1240, 562)], 2)), 'Y', -10, 10, R=1.4, K=3), M['dk']))
    return join('Mag', parts)

def build_grip():
    g = rshell('Grip', smooth(PP([(1292, 398), (1352, 398), (1366, 440), (1372, 480), (1366, 522), (1330, 530), (1318, 512), (1308, 498), (1314, 484), (1304, 470), (1310, 456), (1300, 442)]), 2), 'Y', -18, 18, R=7, crown=3.0, K=5)
    swell(g, 1338, 470, 40, 60, 0.85, 0.24)
    parts = [mat(g, M['rubber'])]
    gd = prism('guard', smooth(PP([(1240, 395), (1250, 440), (1300, 450), (1300, 440), (1262, 432), (1255, 395)]), 2), 'Y', -6, 6)
    parts.append(mat(bevel(gd, 1.6, 2), M['dk']))
    return join('Grip', parts)

def build_trigger():
    t = prism('Trigger', smooth(PP([(1268, 398), (1280, 398), (1284, 418), (1276, 436), (1268, 432), (1272, 418)]), 1), 'Y', -3.5, 3.5)
    return mat(bevel(t, 0.7, 2), M['bbl'])

def build_stock():
    s = rshell('Stock', smooth(PP([(1340, 290), (1370, 268), (1545, 260), (1565, 275), (1560, 515), (1520, 515), (1470, 440), (1400, 410), (1372, 470), (1350, 470), (1350, 400), (1340, 395)]), 3), 'Y', -HWS, HWS, R=9, crown=4.0, K=6)
    cut(s, prism('c', smooth(PP([(1385, 300), (1450, 300), (1460, 360), (1440, 375), (1395, 360)]), 4), 'Y', -50, 50))     # thumbhole
    parts = [mat(s, M['sage'])]
    ch = rshell('cheek', PP(fil([(1380, 245), (1540, 240), (1545, 262), (1380, 268)], 6)), 'Y', -HWS + 4, HWS - 4, R=4, crown=1.2, K=4)
    parts.append(mat(ch, M['dk']))
    for x in (1400, 1520): parts.append(mat(cyl('post', (0, Z(265)), 5, X(x + 6), X(x - 6), 'X', 16) if False else box('post', X(x + 5), X(x - 5), -5, 5, Z(270), Z(255)), M['bbl']))
    parts.append(mat(rshell('pad', PP(fil([(1558, 262), (1580, 262), (1580, 520), (1556, 520)], 6)), 'Y', -HWS - 1, HWS + 1, R=4, K=4), M['rubber']))
    return join('Stock', parts)

def build_monopod():
    # folding rear monopod: hinge knuckle, two-stage leg with adjuster collar, angled foot pad
    parts = [mat(bevel(cyl('knuckle', P(1505, 492), 9, -9, 9, 'Y', 24), 0.8, 2), M['bbl'])]
    l1 = prism('Monopod', smooth(PP([(1498, 490), (1514, 490), (1508, 530), (1494, 530)]), 1), 'Y', -6, 6)
    parts.append(mat(bevel(l1, 1.4, 2), M['dk']))
    parts.append(mat(bevel(cyl('col', P(1501, 532), 9, -9, 9, 'Y', 20), 0.8, 2), M['bbl']))
    l2 = prism('l2', smooth(PP([(1496, 532), (1506, 532), (1500, 566), (1490, 566)]), 1), 'Y', -4.5, 4.5)
    parts.append(mat(bevel(l2, 1.0, 2), M['bbl']))
    f = prism('foot', smooth(PP([(1440, 560), (1500, 556), (1528, 548), (1532, 560), (1504, 572), (1444, 578)]), 2), 'Y', -15, 15)
    for k in range(5): cut(f, box('c', X(1450 + k * 14 + 4), X(1450 + k * 14), -20, 20, Z(582), Z(574)))
    parts.append(mat(bevel(f, 2.0, 2), M['dk']))
    return join('Monopod', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); O['Bolt'] = build_bolt(); log('upper')
    O['Scope'] = build_scope(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Trigger'] = build_trigger(); O['Stock'] = build_stock(); O['Monopod'] = build_monopod(); log('lower')
    return finish(O, 'SageAMR', {},
                  {'Mag': P3(1175, 400), 'Trigger': P3(1272, 400), 'Bolt': P3(1305, 322), 'Monopod': P3(1505, 490), 'Scope': P3(1100, 250)})

run(build_all, 'amr')
