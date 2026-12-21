# "FIRST RESPONSE" energy pulse hand cannon (revolving cell cylinder, perforated pulse barrel). Ref: refs/weapons2/first_response.jpg
# Run: blender -b --python build_response.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'response', 'assets_rs', 'response.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 1100, 190, 0.267       # Lamia-style layout traced in px (ref: refs/lamia clay side, 0.267 mm/px); bore py 190
CZ = P(0, 284)[1]                         # cylinder axis
RCH = 15.0
C0 = (0.06, 0, -0.06)
SHOTS = {'hero': ((0.62, 0.72, 0.14), C0), 'side': ((0.06, 1.02, -0.06), C0), 'rear': ((-0.5, 0.7, 0.26), C0),
         'right': ((0.6, -0.9, 0.2), C0), 'detail': ((0.3, 0.36, 0.08), (0.06, 0, -0.03))}
GROUPS = {'upper': ['Slide', 'Barrel', 'Module'], 'lower': ['Frame', 'Grip', 'Trigger', 'Latch'], 'attach': ['Cylinder', 'Core', 'Cell']}
HW = 15.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def build_slide():
    s = plof('Slide', [(95, 110), (112, 100), (1110, 100), (1300, 108), (1322, 140), (1334, 262)],
             [(95, 276), (1030, 276), (1040, 432), (1250, 432), (1334, 266)], [(95, HW - 1), (1000, HW), (1334, HW)], 95, 1334, 120, 36, 0.24)
    win = PP([(440, 290), (500, 236), (560, 204), (620, 192), (1030, 192), (1030, 440), (440, 440)])
    cut(s, prism('c', win, 'Y', -40, 40), cyl('c', (0, Z(190)), 6.5, X(700), X(60), 'X', 24),
        prism('c', stadium(X(1220), Z(290), 46, 11), 'Y', HW - 1.6, HW + 4), prism('c', stadium(X(1220), Z(290), 46, 11), 'Y', -HW - 4, -HW + 1.6))
    for sgn in (1, -1):
        kgroove(s, [(720, 112), (720, 186)], sgn, HW, 1.6, 1.2)
    parts = [mat(bevel(s, 1.0, 2), M['olive'])]
    for sgn in (1, -1):
        parts.append(kplate([(140, 130), (420, 128), (420, 158), (150, 160)], sgn, HW - 0.2, 1.6, M['olive2'], ch=3))
        parts.append(kplate([(1060, 130), (1290, 130), (1306, 230), (1060, 236)], sgn, HW - 0.2, 2.0, M['olive2'], ch=5, rim=2.2))
        parts.append(mat(bevel(box('sr', X(1290), X(112), *yy(sgn, HW - 0.4, HW + 0.4), Z(118), Z(114)), 0.2, 1), M['dark']))
        for cc in ((130, 250), (420, 250), (1070, 410), (1240, 410), (1300, 140)):
            parts.append(kpin(cc, sgn, HW - 0.2, 1.4, M['steel']))
        parts.append(mat(bevel(box('scr', X(1232), X(1148), *yy(sgn, HW + 1.0, HW + 1.8), Z(206), Z(168)), 0.5, 2), M['dark']))
    parts.append(mat(lathe('mz', [(X(95), 0), (X(95), 14), (X(70), 14), (X(66), 11), (X(66), 0)], 32, (0, Z(190))), M['gun']))
    for (a, b, h) in ((110, 170, 84), (1120, 1215, 86)):
        sg = prism('sg', PP([(a, 102), (b, 102), (b - 6, h), (a + 6, h)]), 'Y', -7, 7)
        if a > 500: cut(sg, box('c', X(b), X(a), -2, 2, Z(98), Z(80)))
        parts.append(mat(bevel(sg, 0.4, 2), M['dark']))
    for s2 in (1, -1): parts.append(mat(cyl('sd', P(1200, 92), 1.1, *yy(s2, 2.4, 4.2), 'Y', 10), M['led']))
    parts.append(mat(bevel(box('sd', X(146), X(134), -1.2, 1.2, Z(98), Z(88)), 0.2, 1), M['led']))
    return join('Slide', parts)

def build_barrel():
    """exposed barrel in the slide window (Lamia-style)"""
    bz = Z(246)
    prof = [(X(700), 0), (X(700), 10), (X(640), 10), (X(636), 9), (X(120), 9), (X(120), 0)]
    parts = [mat(lathe('Barrel', prof, 32, (0, bz)), M['steel'])]
    for px in (470, 560, 650):
        parts.append(mat(lathe('br', [(X(px + 6), 0), (X(px + 6), 10.6), (X(px - 6), 10.6), (X(px - 6), 0)], 32, (0, bz)), M['dark']))
    return join('Barrel', parts)

def build_core():
    """emissive pulse core line under the barrel (glows on each shot)"""
    return mat(lathe('Core', [(X(690), 0), (X(690), 3.0), (X(460), 3.0), (X(460), 0)], 16, (0, Z(276))), M['cyan'])

def build_module():
    m = plof('Module', [(122, 364), (128, 362), (690, 362)], [(122, 368), (130, 502), (510, 576), (690, 576)], HW - 1, 122, 690, 40, 36, 0.24)
    cut(m, box('c', X(690), X(610), -HW - 2, HW + 2, Z(580), Z(542)))
    for sgn in (1, -1):
        kgroove(m, [(340, 412), (480, 412), (480, 464), (340, 464), (340, 412)], sgn, HW - 1, 1.4, 1.2)
    parts = [mat(bevel(m, 1.0, 2), M['olive'])]
    for sgn in (1, -1):
        parts.append(kplate([(352, 420), (468, 420), (462, 456), (358, 456)], sgn, HW - 1.6, 0.4, M['dark'], ch=5))
        parts.append(kplate([(520, 480), (680, 480), (680, 530), (540, 530)], sgn, HW - 1.2, 1.6, M['olive2'], ch=4))
        for cc in ((160, 400), (160, 480), (600, 500)):
            parts.append(kpin(cc, sgn, HW - 1.2, 1.4, M['steel']))
    for k, y in enumerate((-6, -2, 2, 6, 10)):
        parts.append(tube([(520, 366 - k), (600, 360 - 2 * k), (720, 394 + k), (820, 404 - k), (940, 398), (1000, 380 + k)], y, 1.4))
    for cc in ((790, 402), (900, 396), (960, 388)):
        o = mat(cyl('nub', P(*cc), 5, -8, 8, 'Y', 16), M['dark']); parts.append(bevel(o, 1.0, 2))
    return join('Module', parts)

def tube(pts, y, r=1.6):
    pts = [Vector((X(px), y, Z(py))) for px, py in pts]
    bm = bmesh.new(); prev = None; n = 8
    dense = []
    for a, b in zip(pts, pts[1:]):
        for k in range(8): dense.append(a.lerp(b, k / 8))
    dense.append(pts[-1])
    for i, p in enumerate(dense):
        T = (dense[min(i + 1, len(dense) - 1)] - dense[max(i - 1, 0)]).normalized()
        N1 = Vector((0, 1, 0)); N1 = (N1 - T * N1.dot(T)).normalized(); N2 = T.cross(N1)
        ring = [bm.verts.new(p + r * (cos(2 * pi * j / n) * N1 + sin(2 * pi * j / n) * N2)) for j in range(n)]
        if prev:
            for j in range(n): bm.faces.new((prev[j], prev[(j + 1) % n], ring[(j + 1) % n], ring[j]))
        prev = ring
    return mat(mk('wire', bm), M['copper'])

def build_frame():
    F = [(690, 362), (1040, 362), (1046, 432), (1236, 432), (1250, 520), (690, 520)]
    f = prism('Frame', chamfer_poly(PP(F), 4), 'Y', -HW + 0.5, HW - 0.5)
    parts = [mat(bevel(f, 1.0, 2), M['olive'])]
    gd = prism('guard', chamfer_poly(PP([(950, 518), (1244, 518), (1244, 604), (1226, 622), (950, 622)]), 6), 'Y', -7, 7)
    cut(gd, prism('c', chamfer_poly(PP([(984, 510), (1214, 510), (1214, 586), (1200, 592), (984, 592)]), 5), 'Y', -12, 12))
    parts.append(mat(bevel(gd, 0.8, 2), M['olive2']))
    for sgn in (1, -1):
        parts.append(kplate([(720, 450), (940, 450), (940, 506), (730, 506)], sgn, HW - 0.5, 1.8, M['olive2'], ch=4, rim=2.0))
        for cc in ((730, 380), (1020, 380), (1220, 500), (960, 500)):
            parts.append(kpin(cc, sgn, HW - 0.5, 1.4, M['steel']))
        parts.append(kpin((1160, 470), sgn, HW - 0.5, 2.6, M['dark'], 2.0))
    return join('Frame', parts)

def build_cylinder():
    xa, xb = X(1030), X(694)
    R = 24.5
    parts = [mat(lathe('Cylinder', [(xa, 0), (xa, R - 7), (xa + 3, R - 2.5), (xa + 8, R), (xb - 10, R), (xb - 5, R - 2.5), (xb - 2, R - 7), (xb, R - 8), (xb, 0)], 48, (0, CZ)), M['steel'])]
    for i in range(6):
        a = pi / 2 + i * pi / 3
        cy, cz = RCH * cos(a), CZ + RCH * sin(a)
        parts.append(mat(cyl('ch', (cy, cz), 4.6, xb - 0.6, xb + 0.4, 'X', 20), M['dark']))
        parts.append(mat(cyl('cg', (cy, cz), 2.6, xb - 0.2, xb + 0.6, 'X', 16), M['cyan']))
        fa = a + pi / 6
        fl = bevel(box('fl', xa + 14, xb - 14, -2.2, 2.2, -1.6, 1.6), 0.5, 1)
        for v in fl.data.vertices:
            y, z = v.co.y, v.co.z; r = R + z - 0.6
            v.co.y = r * cos(fa) - y * sin(fa); v.co.z = CZ + r * sin(fa) + y * cos(fa)
        parts.append(mat(fl, M['dark']))
    for xx in (xa + 9, xb - 11):
        parts.append(mat(lathe('cr', [(xx - 1.2, 0), (xx - 1.2, R + 0.5), (xx + 1.2, R + 0.5), (xx + 1.2, 0)], 48, (0, CZ)), M['dark']))
    parts.append(mat(lathe('ax', [(xa - 4, 0), (xa - 4, 4), (xb + 6, 4), (xb + 6, 0)], 16, (0, CZ)), M['dark']))
    return join('Cylinder', parts)

def build_grip():
    G = [(1236, 432), (1334, 266), (1380, 262), (1406, 290), (1366, 340), (1380, 420), (1450, 560), (1520, 760), (1506, 800),
         (1340, 792), (1320, 858), (1272, 858), (1282, 800), (1306, 740), (1330, 700), (1256, 560), (1238, 500)]
    g = prism('Grip', chamfer_poly(PP(G), 6), 'Y', -HW + 0.5, HW - 0.5)
    parts = [mat(bevel(g, 2.0, 3), M['olive'])]
    for sgn in (1, -1):
        pn = [(1270, 470), (1360, 440), (1420, 560), (1478, 740), (1460, 770), (1350, 764), (1320, 700), (1290, 560)]
        parts.append(kplate(pn, sgn, HW - 0.8, 2.2, M['rubber'], ch=8, rim=2.6, depth=1.4))
        for i in range(5):
            kx = 1330 + 22 * i
            parts.append(mat(bevel(prism('gr', PP([(kx - 30, 520 + 48 * i), (kx + 50, 500 + 48 * i), (kx + 54, 508 + 48 * i), (kx - 26, 528 + 48 * i)]), 'Y', *yy(sgn, HW - 0.4, HW + 1.0)), 0.4, 1), M['rubber']))
        for cc in ((1310, 470), (1450, 740)):
            parts.append(kpin(cc, sgn, HW + 0.4, 1.6, M['steel']))
    parts.append(mat(bevel(prism('heel', chamfer_poly(PP([(1268, 800), (1512, 790), (1516, 816), (1324, 832), (1320, 866), (1266, 866)]), 4), 'Y', -HW - 0.5, HW + 0.5), 1.0, 2), M['olive2']))
    return join('Grip', parts)

def build_all():
    base_materials()
    O = {}
    O['Slide'] = build_slide(); O['Barrel'] = build_barrel(); O['Core'] = build_core(); log('upper')
    O['Module'] = build_module(); O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder(); O['Grip'] = build_grip(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1150, 462), (1172, 470), (1158, 520), (1126, 578), (1112, 574), (1134, 520), (1140, 470)]), 2), 'Y', -2.6, 2.6), 0.6, 3), M['gun'])
    O['Latch'] = mat(bevel(prism('Latch', stadium(X(1220), Z(290), 44, 9), 'Y', HW - 1.8, HW + 1.0), 0.5, 2), M['gun'])
    O['Cell'] = join('Cell', [mat(lathe('cb', [(0, 0), (0, 6), (36, 6), (38, 4), (38, 0)], 20), M['steel']), mat(lathe('cg', [(38, 0), (38, 3.6), (41, 3.6), (41, 0)], 16), M['cyan'])])
    O['Cell'].location = Vector((60, -90, -190))
    # ammo counter screen text (cyan emissive)
    t = text_mesh('A-30/120', 18); place(t, lambda u, v: (X(1190) - u, HW + 1.9, Z(187) + v)); mat(t, M['cyan'])
    O['Screen'] = t
    yS = HW + 0.65
    lg = lambda: strip_mesh([gear((0, 0), 6, 4.8, 3.8, 8), gear((0, 0), 2, 1.5, 0.8, 4)])
    d = [place(lg(), lambda u, v: (X(170) - u, yS, Z(214) + v)), place(lg(), lambda u, v: (X(1080) - u, yS, Z(260) + v)),
         place(lg(), lambda u, v: (X(1090) - u, yS, Z(130) + v)), place(lg(), lambda u, v: (X(200) - u, HW - 0.35, Z(470) + v)),
         place(text_mesh('D2-H1-UTIL-19842', 46), lambda u, v: (X(250) - u, yS, Z(240) + v)),
         place(text_mesh('SERVICE MODEL', 26), lambda u, v: (X(400) - u, yS, Z(190) + v)),
         place(text_mesh('SERVICE MODEL', 26), lambda u, v: (X(1090) - u, yS, Z(380) + v)),
         place(text_mesh('FIRST RESPONSE', 34), lambda u, v: (X(900) - u, yS, Z(150) + v))]
    O['Decal_Slide'] = join('Decal_Slide', d)
    O['Decal_Module'] = place(text_mesh('FOUNDRY UTILITARIAN', 40), lambda u, v: (X(900) - u, HW - 0.35, Z(400) + v))
    return finish(O, 'FirstResponse', dict(Screen='Slide', Decal_Slide='Slide', Decal_Module='Frame'),
                  {'Trigger': P3(1150, 468), 'Cylinder': Vector((0, 0, CZ)), 'Latch': P3(1220, 290)})

def POST(O):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conform.py'), encoding='utf8').read(), globals())
    (lambda *a, **k: None)(O, GID, [('grip', (-98, -8, -164, -32), ['Grip']), ('slide', (-88, 258, -46, 48), ['Slide', 'Barrel', 'Core', 'Decal_Slide', 'Screen']),
                     ('module', (55, 258, -118, -46), ['Module']),
                     ('frame', (-45, 58, -102, -46), ['Frame'])], log=log)
run(build_all, 'response')
