# "P.E.B" energy laser rifle: twin prongs, exposed emitter core, copper coil, capacitors, braided hoses. Ref: refs/weapons2/peb.jpg
# Run: blender -b --python build_peb.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'peb', 'assets_pb', 'peb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 1050, 390, 0.75          # bore = emitter axis py 390
C0 = (0.2, 0, -0.03)
SHOTS = {'hero': ((1.45, 1.65, 0.3), C0), 'side': ((0.2, 2.35, -0.03), C0), 'rear': ((-1.2, 1.6, 0.6), C0),
         'right': ((1.5, -2.1, 0.45), C0), 'detail': ((0.75, 0.8, 0.2), (0.3, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Prongs'], 'lower': ['Housing', 'Grip', 'Magazine', 'Trigger'], 'attach': ['Emitter', 'Coil', 'Hoses', 'Sight', 'VentU', 'VentL']}
HW = 22.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def hose(name, pts, r, m, ribs=True, n=12):
    pts = [Vector(p) for p in pts]
    ext = [pts[0]] + pts + [pts[-1]]; dense = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(10):
            t = k / 10
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    dense.append(pts[-1])
    bm = bmesh.new(); prev = None; L = 0
    for i, p in enumerate(dense):
        if i: L += (p - dense[i - 1]).length
        T = (dense[min(i + 1, len(dense) - 1)] - dense[max(i - 1, 0)]).normalized()
        N1 = Vector((0, 1, 0)) if abs(T.y) < 0.9 else Vector((1, 0, 0)); N1 = (N1 - T * N1.dot(T)).normalized(); N2 = T.cross(N1)
        rr = r * (1 + (0.035 * cos(L * 2 * pi / 3.0) if ribs else 0))
        ring = [bm.verts.new(p + rr * (cos(2 * pi * j / n) * N1 + sin(2 * pi * j / n) * N2)) for j in range(n)]
        if prev:
            for j in range(n): bm.faces.new((prev[j], prev[(j + 1) % n], ring[(j + 1) % n], ring[j]))
        else: bm.faces.new(ring)
        prev = ring
    bm.faces.new(prev)
    return mat(mk(name, bm), m)

def perf(name, px0, px1, py0, py1, sgn, y0, y1, m, rows=3):
    p = box(name, X(px1), X(px0), *yy(sgn, y0, y1), Z(py1), Z(py0))
    nx = int((X(px0) - X(px1)) / 7) - 1
    cut(p, *[cyl('c', (X(px1) + 6 + 7 * i, Z(py1) + (Z(py0) - Z(py1)) * (j + 1) / (rows + 1)), 1.9, *yy(sgn, y0 - 2, y1 + 2), 'Y', 8)
             for i in range(nx) for j in range(rows)])
    return mat(bevel(p, 0.5, 1), m)

def build_prongs():
    U = PP([(40, 180), (120, 172), (560, 182), (560, 252), (120, 256), (40, 250)])
    u = prism('Prongs', smooth(U, 1), 'Y', -HW, HW)
    cut(u, *[prism('c', stadium(X(300 + 70 * i), Z(208), 46, 9), 'Y', HW - 3, HW + 3) for i in range(3)],
        *[prism('c', stadium(X(300 + 70 * i), Z(208), 46, 9), 'Y', -HW - 3, -HW + 3) for i in range(3)])
    L = PP([(40, 456), (120, 452), (560, 452), (1000, 470), (1000, 545), (560, 548), (120, 548), (40, 540)])
    l = prism('lw', smooth(L, 1), 'Y', -HW, HW)
    cut(l, *[prism('c', stadium(X(300 + 70 * i), Z(520), 46, 9), 'Y', HW - 3, HW + 3) for i in range(3)],
        *[prism('c', stadium(X(300 + 70 * i), Z(520), 46, 9), 'Y', -HW - 3, -HW + 3) for i in range(3)])
    parts = [mat(bevel(u, 2.2, 3), M['olive']), mat(bevel(l, 2.2, 3), M['olive'])]
    for sgn in (1, -1):
        for (a, b) in ((180, 256), (452, 548)):
            tip = prism('tip', smooth(PP([(34, a - 4), (122, a - 10), (122, b + 6), (34, b + 4)]), 1), 'Y', *yy(sgn, HW - 6, HW + 2))
            cut(tip, prism('c', PP([(46, a + 10), (90, a + 10), (90, b - 10), (46, b - 10)]), 'Y', *yy(sgn, HW, HW + 4)))
            parts.append(mat(bevel(tip, 1.0, 2), M['dark']))
        parts.append(mat(bevel(box('chev', X(560), X(520), *yy(sgn, HW - 0.2, HW + 1.0), Z(252), Z(186)), 0.5, 2), M['olive2']))
        for c in ((540, 200), (540, 530), (140, 230), (140, 470)):
            parts.append(screw('pin', P(*c), 2.2, *yy(sgn, HW + 0.6, HW + 2.0), M['dark']))
    return join('Prongs', parts)

def build_body():
    B = PP([(560, 186), (1095, 194), (1095, 330), (1030, 332), (560, 326)])
    b = prism('Body', smooth(B, 1), 'Y', -HW, HW)
    cut(b, box('c', X(1030), X(620), -HW - 2, HW + 2, Z(336), Z(300)))
    parts = [mat(bevel(b, 2.2, 3), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('pl', PP([(600, 214), (840, 212), (840, 286), (600, 290)]), 'Y', *yy(sgn, HW - 0.2, HW + 0.9)), 0.5, 2), M['olive2']))
        parts.append(mat(bevel(prism('pl2', PP([(950, 214), (1085, 214), (1085, 300), (950, 300)]), 'Y', *yy(sgn, HW - 0.2, HW + 0.9)), 0.5, 2), M['olive2']))
        parts.append(mat(bevel(box('sel', X(1060), X(1010), *yy(sgn, HW + 0.8, HW + 2.4), Z(270), Z(258)), 0.4, 1), M['dark']))
        for c in ((585, 200), (585, 312), (1080, 205), (1080, 318), (940, 312)):
            parts.append(screw('pin', P(*c), 2.2, *yy(sgn, HW + 0.6, HW + 2.0), M['dark']))
    rx0, rx1 = X(1090), X(600); rz = Z(188)
    rail = box('rail', rx0, rx1, -11, 11, rz - 2, rz + 7)
    cut(rail, *[box('c', rx0 + 4 + 9 * i, rx0 + 8 + 9 * i, -13, 13, rz + 3, rz + 9) for i in range(int((rx1 - rx0 - 8) / 9))])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    return join('Body', parts)

def build_emitter():
    xm = X(474)
    prof = [(X(1100), 0), (X(1100), 20), (X(1000), 20), (X(996), 28), (X(840), 28), (X(836), 56), (X(826), 56), (X(822), 54), (X(650), 54), (X(646), 56),
            (X(636), 56), (X(632), 36), (X(616), 36), (X(612), 40), (xm - 6, 40), (xm, 37), (xm, 24), (xm - 6, 20), (xm - 40, 12), (xm - 40, 0)]
    parts = [mat(lathe('Emitter', prof, 48), M['steel'])]
    # vented muzzle: lengthwise slots in the front sleeve + rib rings
    for i in range(8):
        a = i * pi / 4
        s = box('sl', X(604), X(492), -2.6, 2.6, -3, 3)
        for v in s.data.vertices:
            y, z = v.co.y, v.co.z + 40.5
            v.co.y = z * cos(a) - y * sin(a); v.co.z = z * sin(a) + y * cos(a)
        parts.append(mat(bevel(s, 0.6, 1), M['dark']))
    for px in (500, 530, 560, 590):
        parts.append(mat(lathe('rr', [(X(px) - 2.5, 0), (X(px) - 2.5, 42), (X(px) + 2.5, 42), (X(px) + 2.5, 0)], 48), M['gun']))
    # big chamber cylinder: flange bolts + window band
    for px in (648, 826):
        for i in range(10):
            a = 2 * pi * i / 10
            parts.append(mat(cyl('fb', (57 * cos(a), 57 * sin(a)), 2.6, X(px) - 3, X(px) + 3, 'X', 10), M['dark']))
    for i in range(6):
        a = 2 * pi * i / 6 + 0.3
        bb = box('band', X(800), X(680), -6, 6, 53, 56.5)
        for v in bb.data.vertices:
            y, z = v.co.y, v.co.z
            v.co.y = z * cos(a) - y * sin(a); v.co.z = z * sin(a) + y * cos(a)
        parts.append(mat(bevel(bb, 0.6, 1), M['rust']))
    # capacitor bank behind the chamber (4 small cans) and focusing ring
    for (cy, cz) in ((12, 14), (-12, 14), (12, -14), (-12, -14)):
        parts.append(mat(lathe('cap', [(X(1000), 0), (X(1000), 9), (X(842), 9), (X(842), 0)], 20, (cy, cz)), M['steel']))
        parts.append(mat(lathe('capb', [(X(930), 0), (X(930), 9.6), (X(910), 9.6), (X(910), 0)], 20, (cy, cz)), M['copper']))
    parts.append(mat(lathe('glow', [(xm + 1, 0), (xm + 1, 20), (xm + 0.5, 20), (xm + 0.5, 0)], 32), M['cyan']))
    return join('Emitter', parts)

def build_coil():
    parts = []
    for j in range(8):
        x = X(640) + j * 3.2
        parts.append(mat(lathe('cw', [(x, 0), (x, 58), (x + 2.6, 58), (x + 2.6, 0)], 48), M['copper']))
    for i in range(4):
        a = pi / 4 + i * pi / 2
        parts.append(mat(cyl('ct', (59 * cos(a), 59 * sin(a)), 3, X(642), X(612), 'X', 10), M['gun']))
    return join('Coil', parts)

def build_hoses():
    y = HW - 2
    parts = [hose('h1', [(X(830), y - 6, Z(372)), (X(870), y + 6, Z(350)), (X(930), y + 16, Z(336)), (X(990), y + 8, Z(352)), (X(1020), y, Z(370))], 9.5, M['hose']),
             hose('h2', [(X(830), y - 6, Z(412)), (X(880), y + 6, Z(430)), (X(940), y + 18, Z(440)), (X(1000), y + 8, Z(420)), (X(1030), y, Z(400))], 9.5, M['hoseb']),
             hose('h3', [(X(830), -y + 6, Z(372)), (X(880), -y - 6, Z(350)), (X(950), -y - 8, Z(350)), (X(1020), -y, Z(372))], 9.5, M['hoseb']),
             hose('h4', [(X(830), -y + 6, Z(412)), (X(900), -y - 8, Z(432)), (X(1020), -y, Z(404))], 9.5, M['hose'])]
    for sgn in (1, -1):
        for (px, py) in ((830, 372), (830, 412), (1022, 372), (1030, 402)):
            parts.append(mat(cyl('fit', (X(px), Z(py)), 9.5, *yy(sgn, y - 9, y - 1), 'Y', 16), M['steel']))
    return join('Hoses', parts)

def build_housing():
    H = PP([(1090, 244), (1300, 238), (1322, 262), (1322, 420), (1300, 426), (1090, 426)])
    h = prism('Housing', smooth(H, 2), 'Y', -HW - 2, HW + 2)
    cut(h, *[box('c', X(1318), X(1290), -HW - 4, HW + 4, Z(270 + 14 * i), Z(264 + 14 * i)) for i in range(10)])
    parts = [mat(bevel(h, 2.4, 3), M['olive'])]
    parts.append(mat(lathe('tc', [(X(1190), 0), (X(1190), 10), (X(1110), 10), (X(1110), 0)], 24, (0, Z(236))), M['steel']))
    parts.append(mat(bevel(box('tcb', X(1180), X(1120), -8, 8, Z(246), Z(236)), 0.8, 2), M['gun']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('hp', smooth(PP([(1110, 262), (1270, 260), (1270, 404), (1110, 406)]), 1), 'Y', *yy(sgn, HW + 1.6, HW + 2.8)), 0.6, 2), M['olive2']))
        for c in ((1110, 260), (1270, 260), (1110, 404), (1270, 404)):
            parts.append(screw('hs', P(*c), 2.4, *yy(sgn, HW + 2.4, HW + 3.8), M['dark']))
        for i in range(3):
            parts.append(mat(bevel(box('vs', X(1250), X(1180), *yy(sgn, HW + 2.6, HW + 3.4), Z(300 + 12 * i), Z(294 + 12 * i)), 0.3, 1), M['dark']))
    return join('Housing', parts)

def build_grip():
    G0 = P3(1095, 426); G1 = P3(1135, 600)
    d = (G1 - G0).normalized(); f = Vector((-d.z, 0, d.x))
    if f.x < 0: f = -f
    st = [((G1 - G0).length * (i / 16), 22 + 5 * sin(pi * i / 16), -30 - 2 * i / 16, 15.5 + 1.6 * sin(pi * i / 16)) for i in range(17)]
    g = loft('Grip', st, 28, 0.62)
    for v in g.data.vertices:
        t, s = v.co.x, v.co.z; p = G0 + d * t + f * s; v.co.x, v.co.z = p.x, p.z
    parts = [mat(g, M['olive'])]
    for sgn in (1, -1):
        for i in range(5):
            k = 0.2 + 0.14 * i; p = G0 + d * ((G1 - G0).length * k)
            parts.append(mat(bevel(box('gt', p.x - 12, p.x + 10, *yy(sgn, 15.4, 17.6), p.z - 3.5, p.z + 3.5), 0.8, 2), M['rubber']))
    # skeleton strut from grip heel up to the rear housing + trigger guard
    parts += strut_parts()
    tg = prism('guard', smooth(PP([(1000, 545), (1010, 470), (1090, 470), (1096, 500), (1060, 520), (1020, 545)]), 2), 'Y', -6, 6)
    cut(tg, prism('c', smooth(PP([(1018, 482), (1080, 482), (1060, 508), (1022, 528)]), 2), 'Y', -9, 9))
    parts.append(mat(bevel(tg, 1.2, 3), M['olive']))
    return join('Grip', parts)

def build_magazine():
    m = prism('Magazine', smooth(PP([(862, 522), (968, 522), (972, 690), (870, 696)]), 1), 'Y', -16, 16)
    parts = [mat(bevel(m, 1.8, 3), M['gun'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(box('lbl', X(950), X(880), *yy(sgn, 15.4, 16.6), Z(680), Z(630)), 0.4, 1), M['decal']))
        parts.append(mat(bevel(box('cell', X(955), X(875), *yy(sgn, 15.4, 17), Z(620), Z(560)), 0.6, 2), M['dark']))
        for i in range(4):
            parts.append(mat(bevel(box('led', X(890 + 16 * i) + 4, X(890 + 16 * i) - 4, *yy(sgn, 16.6, 17.4), Z(604), Z(596)), 0.2, 1), M['cyan']))
    parts.append(mat(bevel(box('base', X(976), X(864), -18, 18, Z(704), Z(690)), 1.4, 2), M['dark']))
    return join('Magazine', parts)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'peb_parts.py'), encoding='utf8').read(), globals())
from math import atan2

def build_all():
    base_materials()
    O = {}
    O['Prongs'] = build_prongs(); O['Body'] = build_body(); log('frame')
    O['Emitter'] = build_emitter(); O['Coil'] = build_coil(); O['Hoses'] = build_hoses(); log('core')
    O['Housing'] = build_housing(); O['Grip'] = build_grip(); O['Magazine'] = build_magazine(); log('rear')
    O['VentU'] = join('VentU', [perf('vu', 232, 545, 256, 320, s, HW - 4, HW - 1, M['rust']) for s in (1, -1)])
    O['VentL'] = join('VentL', [perf('vl', 232, 545, 456, 500, s, HW - 4, HW - 1, M['rust'], 2) for s in (1, -1)])
    for o, (a, b) in ((O['VentU'], (256, 320)), (O['VentL'], (456, 500))):
        pass
    frame_u = join('fu', [mat(bevel(box('fr', X(545), X(232), -HW + 4, HW - 4, Z(320), Z(256)), 1.0, 2), M['dark'])])
    cut(frame_u, box('c', X(540), X(238), -HW + 7, HW - 7, Z(326), Z(250)))
    O['Prongs'] = join('Prongs', [O['Prongs'], frame_u])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(1046, 476), (1050, 492), (1046, 506), (1054, 512), (1062, 500), (1058, 486), (1056, 476)]), 2), 'Y', -3.4, 3.4), 0.9, 3), M['dark'])
    sp, lens, dot = holo(X(965), Z(184), 1.85)
    O['Sight'] = join('Sight', sp); O['OpticLens'] = lens; O['OpticDot'] = dot
    O['OpticLed1'] = mat(bevel(box('l1', X(1200), X(1186), HW + 3.4, HW + 4.0, Z(352), Z(344)), 0.2, 1), M['cyan'])
    yS = HW + 1.05
    lg = strip_mesh([gear((0, 0), 12, 9.8, 8, 10), gear((0, 0), 4, 3, 1.5, 6)])
    xl = strip_mesh([([(0, 0), (4, 0), (10, 8), (16, 0), (20, 0), (12, 10), (20, 20), (16, 20), (10, 12), (4, 20), (0, 20), (8, 10)], [(10, 10)] * 12)])
    d = [place(lg, lambda u, v: (X(598) - u, yS, Z(240) + v)),
         place(text_mesh('SRL-HG-7754-F', 58), lambda u, v: (X(890) - u, yS, Z(234) + v)),
         place(text_mesh('CAL. 12 Para E-T9C', 70), lambda u, v: (X(895) - u, yS, Z(262) + v)),
         place(text_mesh('P.E.B', 32), lambda u, v: (X(1020) - u, yS, Z(240) + v))]
    O['Decal_Body'] = join('Decal_Body', d)
    O['Decal_Prong'] = join('Decal_Prong', [place(xl.copy() if False else strip_mesh([([(0, 0), (4, 0), (10, 8), (16, 0), (20, 0), (12, 10), (20, 20), (16, 20), (10, 12), (4, 20), (0, 20), (8, 10)], [(10, 10)] * 12)]),
                                                 lambda u, v: (X(890) - u, HW + 1.05, Z(530) + v)),
                                           place(text_mesh('DANGER - EMITTER CONDUCTS', 90), lambda u, v: (X(1010) - u, HW + 1.05, Z(492) + v))])
    bpy.data.objects.remove(xl)
    return finish(O, 'PEB', dict(OpticLens='Sight', OpticDot='Sight', OpticLed1='Housing', Decal_Body='Body', Decal_Prong='Prongs'),
                  {'Trigger': P3(1052, 476), 'Coil': Vector((X(626), 0, 0)), 'Magazine': P3(915, 548), 'VentU': P3(390, 288), 'VentL': P3(390, 478)})

def POST(O):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conform.py'), encoding='utf8').read(), globals())
    (lambda *a, **k: None)(O, GID, [('grip', (-215, -5, -172, -22), ['Grip']), ('housing', (-215, -25, -35, 150), ['Housing', 'OpticLed1']),
                     ('body', (-40, 375, 20, 165), ['Body', 'Decal_Body']),
                     ('prongU', (370, 745, 75, 182), ['Prongs', 'VentU']),
                     ('mag', (40, 180, -218, -100), ['Magazine'])], log=log)
run(build_all, 'peb')
