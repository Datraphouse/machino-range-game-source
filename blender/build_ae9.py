# "AETHER-9" sci-fi pistol, slate + brushed steel + cyan (series 3, #12). Ref: refs/series3/13.jpg (3/4 view -> profile designed in mm).
# Units: px = mm, py = -z, bore z = 0. Rounded build: superellipse lofts, swelled grip, crowned panels.
# Run: blender -b --python build_ae9.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'ae9', 'assets_ae', 'ae9.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.16, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.95, 0.78, 0.3), C0), 'side': (rel(0.0, 1.25, 0.0), C0), 'rear': (rel(-0.55, 0.65, 0.25), C0),
         'right': (rel(0.55, -0.8, 0.2), C0), 'detail': (rel(0.12, 0.38, 0.06), (-0.12, 0, 0.0))}
GROUPS = {'upper': ['Slide', 'Front', 'Decals'], 'lower': ['Frame', 'Grip'], 'attach': ['Muzzle', 'Optic', 'Trigger', 'Mag']}
HW = 22.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['slate'] = worn('ae_slate', '#4a5560', '#3e4852', metal=0.25, rough=0.5, wear='#9aa3ab', wear_metal=0.6, edge=1.4, patch=0.4, scratch=0.5, dirt=0.4, seed=131)
    M['brush'] = worn('ae_brush', '#a3a7aa', '#8d9194', metal=1.0, rough=0.3, wear='#d0d2d4', wear_rough=0.2, edge=0.8, patch=0.4, scratch=0.9, dirt=0.3, seed=133)
    M['grip'] = worn('ae_grip', '#2a2e33', '#22262a', rough=0.8, wear='#555a60', wear_metal=0.0, edge=0.5, patch=0.3, scratch=0.2, dirt=0.5, grain=0.4, seed=135)
    M['cyan'] = simple('CYANSTRIP', '#60f0ff', rough=0.4, emit='#30e8ff')
    M['cyan'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 5.0

def ring(name, x0, x1, ztop, zbot, hw, t, e=0.62):
    """hollow stadium muzzle loop facing forward"""
    o = plof(name, [(x0, ztop), (x1, ztop)], [(x0, zbot), (x1, zbot)], hw, x0, x1, 4, 40, e)
    cut(o, plof('c', [(x0 - 5, ztop + t), (x1 + 5, ztop + t)], [(x0 - 5, zbot - t), (x1 + 5, zbot - t)], hw - t, x0 - 5, x1 + 5, 4, 40, e))
    return o

def build_muzzle():
    parts = [mat(bevel(ring('Muzzle', -14, 6, -46, 62, 26, 6), 1.2, 2), M['brush'])]
    parts.append(mat(bevel(ring('m2', 6, 18, -50, 66, 29, 5), 1.0, 2), M['slate']))
    parts.append(mat(lathe('crown', [(X(4), 0), (X(4), 9), (X(30), 9), (X(30), 0)], 32, (0, Z(36))), M['brush']))
    cut(parts[-1], cyl('c', (0, Z(36)), 4.5, X(40), X(-4), 'X', 16))
    return join('Muzzle', parts)

def build_front():
    f = plof('Front', [(16, 2), (30, -4), (130, -2), (160, 4)], [(16, 66), (40, 70), (160, 70)], [(16, HW - 2), (40, HW + 2), (160, HW + 1)], 16, 160, 18, 40, 0.6)
    for i, j in ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 1)):
        for sgn in (1, -1): cut(f, cyl('h', P(64 + i * 18 + j * -6 + (0 if j else 6), 26 + j * 16), 5.2, *yy(sgn, 10, 40), 'Y', 20))
    parts = [mat(bevel(f, 2.0, 3), M['slate'])]
    pod = plof('pod', [(36, 4), (60, 0), (130, 2), (146, 10)], [(36, 52), (130, 50), (146, 44)], [(36, HW + 2), (70, HW + 6), (120, HW + 6), (146, HW + 1)], 36, 146, 16, 40, 0.62)
    for i, j in ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 1)):
        for sgn in (1, -1): cut(pod, cyl('h', P(64 + i * 18 + j * -6 + (0 if j else 6), 26 + j * 16), 5.2, *yy(sgn, 10, 40), 'Y', 20))
    parts.append(mat(bevel(pod, 2.0, 3), M['slate']))
    for sgn in (1, -1):
        fr = rshell('fr', smooth(PP([(20, 54), (132, 52), (162, 14), (200, 0), (236, 4), (236, 62), (200, 82), (30, 84)]), 2), 'Y', *yy(sgn, HW - 3, HW + 3.5), R=2.0, crown=1.0, K=4)
        for k in range(4): cut(fr, prism('c', smooth(PP([(58 + k * 30, 66), (80 + k * 30, 65), (80 + k * 30, 78), (58 + k * 30, 79)]), 1), 'Y', *yy(sgn, HW - 8, HW + 8)))
        parts.append(mat(fr, M['brush']))
        parts.append(mat(bevel(cyl('pv', P(196, 64), 6, *yy(sgn, HW + 3, HW + 5.5), 'Y', 24), 0.6, 2), M['brush']))
        parts.append(mat(rshell('cap', smooth(PP([(14, 10), (26, 0), (34, 4), (34, 60), (26, 64), (14, 56)]), 1), 'Y', *yy(sgn, HW - 2, HW + 3), R=1.6, K=3), M['brush']))
        for z0 in (8, 40): parts.append(mat(bevel(box('cy', X(44), X(41), *yy(sgn, HW + 3.4, HW + 5.0), Z(z0 + 10), Z(z0)), 0.4, 1), M['cyan']))
    parts.append(mat(cyl('pin', P(18, 34), 5, -HW - 4, HW + 4, 'Y', 20), M['brush']))
    return join('Front', parts)

def build_slide():
    s = plof('Slide', [(0, -34), (10, -40), (150, -40), (300, -36), (312, -28)], [(0, 4), (150, 2), (312, 6)], [(0, HW - 1), (20, HW), (312, HW - 2)], 0, 312, 40, 40, 0.58)
    for sgn in (1, -1):
        kgroove(s, [(150, -40), (156, 0)], sgn, HW, 1.6, 1.0)
    parts = [mat(bevel(s, 2.2, 3), M['slate'])]
    for sgn in (1, -1):
        parts.append(mat(rshell('st', smooth(PP([(214, -36), (300, -36), (314, -28), (314, -18), (232, -24)]), 2), 'Y', *yy(sgn, HW - 3, HW + 1.2), R=1.6, crown=0.6, K=3), M['brush']))
        parts.append(mat(bevel(box('cy', X(160), X(156), *yy(sgn, HW + 0.4, HW + 1.6), Z(-10), Z(-26)), 0.4, 1), M['cyan']))
        parts.append(mat(bevel(box('cyr', X(306), X(302), *yy(sgn, HW - 0.6, HW + 0.8), Z(2), Z(-20)), 0.4, 1), M['cyan']))
        for k in range(5): parts.append(mat(box('sr', X(298 - k * 5), X(296 - k * 5), *yy(sgn, HW + 0.8, HW + 1.6), Z(4), Z(-18)), M['slate']))
    parts.append(mat(bevel(box('top', X(300), X(150), -9, 9, Z(-40), Z(-43)), 0.8, 2), M['brush']))
    return join('Slide', parts)

def build_optic():
    o = plof('Optic', [(240, -70), (252, -76), (282, -76), (292, -52)], [(236, -42), (300, -42)], [(236, 13), (300, 15)], 236, 300, 10, 32, 0.5)
    cut(o, box('c', X(296), X(232), -9, 9, Z(-48), Z(-70)))
    parts = [mat(bevel(o, 1.2, 3), M['slate'])]
    globals()['_VLENS'] = mat(cyl('lens', (0, Z(-58)), 9, X(246), X(244), 'X', 4), M['glass'])
    tri = [(0, 6), (5, -4), (-5, -4)]
    parts.append(mat(place(strip_mesh([(tri, [(0.6 * x, 0.6 * y - 0.6) for x, y in tri])]), lambda u, v: (X(250), u, Z(-58) + v)), M['cyan']))
    for sgn in (1, -1):
        parts.append(mat(rshell('bt', smooth(PP([(262, -52), (288, -52), (288, -46), (262, -46)]), 1), 'Y', *yy(sgn, 14, 16.5), R=1.0, K=3), M['dark']))
    return join('Optic', parts)

def build_frame():
    f = plof('Frame', [(150, 2), (300, 6)], [(150, 36), (230, 40), (300, 40)], [(150, HW - 4), (300, HW - 2)], 150, 300, 20, 32, 0.55)
    parts = [mat(bevel(f, 1.8, 3), M['slate'])]
    gd = prism('guard', smooth(PP([(160, 30), (168, 80), (190, 100), (246, 100), (250, 40)]), 2), 'Y', -7, 7)
    cut(gd, prism('c', smooth(PP([(178, 34), (184, 78), (198, 90), (236, 90), (238, 40)]), 2), 'Y', -10, 10))
    parts.append(mat(bevel(gd, 2.0, 3), M['slate']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('pn', P(186, 24), 2.6, *yy(sgn, HW - 4, HW - 2.6), 'Y', 16), 0.3, 1), M['dark']))
        parts.append(mat(bevel(box('cyf', X(186), X(168), *yy(sgn, HW - 4.4, HW - 2.8), Z(12), Z(8)), 0.4, 1), M['cyan']))
        sl = rshell('sl', smooth(PP([(236, 12), (262, 12), (262, 24), (236, 24)]), 1), 'Y', *yy(sgn, HW - 3, HW + 1), R=1.0, K=3)
        parts.append(mat(sl, M['brush']))
        for k in range(4): parts.append(mat(box('slr', X(240 + k * 6 + 2), X(240 + k * 6), *yy(sgn, HW + 0.8, HW + 1.5), Z(22), Z(14)), M['dark']))
    return join('Frame', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(236, 36), (300, 34), (320, 60), (362, 190), (360, 226), (296, 234), (284, 200), (260, 110), (240, 72)]), 2), 'Y', -18, 18)
    swell(g, 302, 140, 45, 85, 0.82, 0.3)
    parts = [mat(bevel(g, 4.5, 4), M['slate'])]
    for sgn in (1, -1):
        pd = rshell('pad', smooth(PP([(280, 80), (314, 76), (348, 190), (342, 210), (314, 210), (292, 150)]), 3), 'Y', *yy(sgn, 15.5, 20.5), R=2.0, crown=0.8, K=4)
        for k in range(7): cut(pd, box('c', X(348), X(286), *yy(sgn, 19.4, 24), Z(104 + k * 13 + 3), Z(104 + k * 13)))
        parts.append(mat(pd, M['grip']))
        parts.append(mat(bevel(box('mr', X(272), X(254), *yy(sgn, 17, 20), Z(118), Z(102)), 1.0, 2), M['brush']))
        for k in range(4): parts.append(mat(box('mrr', X(258 + k * 4 + 1.5), X(258 + k * 4), *yy(sgn, 19.8, 20.6), Z(116), Z(104)), M['dark']))
    return join('Grip', parts)

def build_mag():
    b = prism('Mag', smooth(PP([(288, 228), (362, 222), (368, 238), (364, 246), (292, 252), (284, 242)]), 1), 'Y', -18, 18)
    parts = [mat(bevel(b, 2.0, 3), M['brush'])]
    parts.append(mat(bevel(box('mp', X(356), X(296), -17, 17, Z(252), Z(246)), 1.2, 2), M['dark']))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Front'] = build_front(); O['Slide'] = build_slide(); O['Optic'] = build_optic(); O['OpticLens'] = _VLENS; log('upper')
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(206, 40), (218, 40), (222, 58), (210, 80), (202, 78), (210, 58)]), 1), 'Y', -2.8, 2.8), 0.6, 2), M['brush'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    def wing():
        l = [(0, -6), (-3, 2), (-12, 7), (-6, 0), (-12, 2), (-3, -3)]
        r = [(-x, y) for x, y in l][::-1]
        return strip_mesh([(l, [(0.5 * x, 0.5 * y) for x, y in l]), (r, [(0.5 * x, 0.5 * y) for x, y in r])])
    d = both('AETHER-9', 52, 236, -6, yS + 0.2)
    d += [place(wing(), lambda u, v: (X(196) - u, yS + 0.2, Z(-8) + v)), place(wing(), lambda u, v: (X(196) + u, -yS - 0.2, Z(-8) + v))]
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'Aether9', dict(Decals='Slide'), {'Trigger': P3(210, 40), 'Mag': P3(326, 228)})

run(build_all, 'ae9')
