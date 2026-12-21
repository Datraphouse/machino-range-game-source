# Olive open-frame rifle with perforated shroud, light and red-dot (series 3, #15). Ref: refs/series3/16.jpg (3/4 view -> profile designed in mm).
# Units: px = mm, py = -z, bore z = 0. Rounded build: superellipse lofts, swelled grip, crowned stock.
# Run: blender -b --python build_odr.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'odr', 'assets_od', 'odr.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.5, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.5, 1.6, 0.5), C0), 'side': (rel(0.0, 2.7, 0.0), C0), 'rear': (rel(-1.5, 1.7, 0.6), C0),
         'right': (rel(1.6, -2.1, 0.45), C0), 'detail': (rel(0.3, 0.75, 0.12), (-0.55, 0, -0.0))}
GROUPS = {'upper': ['Receiver', 'Shroud', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock'], 'attach': ['Muzzle', 'Light', 'Mag', 'Trigger', 'Optic']}
HW = 26.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['od'] = worn('odr_od', '#383c2b', '#2f3324', metal=0.3, rough=0.55, wear='#8e8f84', edge=2.0, patch=0.5, scratch=0.7, dirt=1.2, pits=0.3, seed=161)
    M['od2'] = worn('odr_od2', '#42472f', '#3d4230', metal=0.3, rough=0.55, wear='#94958a', edge=1.8, patch=0.2, scratch=0.5, dirt=0.4, seed=163)
    M['red'] = simple('REDLENS', '#a01020', metal=0.3, rough=0.05, emit='#600010')

def build_muzzle():
    m = lathe('Muzzle', [(X(-2), 0), (X(-2), 14), (X(2), 16), (X(54), 16), (X(60), 13), (X(66), 13), (X(66), 0)], 36)
    cut(m, cyl('c', (0, 0), 6.5, X(80), X(-10), 'X', 20))
    for sgn in (1, -1):
        for j in range(2): cut(m, prism('c', stadium(X(14 + j * 22), 0, 14, 12), 'Y', *yy(sgn, 5, 22)))
    return mat(bevel(m, 0.8, 2), M['dark'])

def build_shroud():
    s = lathe('Shroud', [(X(66), 0), (X(66), 18), (X(74), 20), (X(330), 20), (X(330), 0)], 40)
    cs = []
    for i in range(18):           # staggered hole field all round
        for j in range(10):
            a = 2 * pi * j / 10 + (pi / 10 if i % 2 else 0)
            h = cyl('h', (X(90 + i * 13.5), 0), 4.0, 14, 26, 'Z', 10)
            spin(h, a, 0); cs.append(h)
    cut(s, *cs)
    parts = [mat(bevel(s, 0.5, 1), M['dark'])]
    parts.append(mat(lathe('core', [(X(70), 0), (X(70), 9), (X(340), 9), (X(340), 0)], 20), M['gun']))
    for x in (66, 228): parts.append(mat(lathe('rg', [(X(x), 0), (X(x), 21), (X(x + 10), 21), (X(x + 10), 0)], 40), M['dark']))
    return join('Shroud', parts)

def build_receiver():
    r = plof('Receiver', [(330, -72), (700, -72), (760, -60), (770, -48)], [(330, 56), (760, 54)], [(330, HW - 2), (360, HW), (770, HW)], 330, 770, 40, 36, 0.5)
    cut(r, box('c', X(640), X(410), -40, 40, Z(-20), Z(-60)))       # open-frame gap under the top bar
    for sgn in (1, -1):
        kgroove(r, [(330, -20), (770, -20)], sgn, HW, 1.6, 1.0)
        kgroove(r, [(400, -72), (400, 56)], sgn, HW, 1.6, 1.0)
        kgroove(r, [(640, -72), (640, 56)], sgn, HW, 1.6, 1.0)
    parts = [mat(bevel(r, 2.2, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(mat(rshell('lsh', smooth(PP([(330, -18), (400, -18), (420, -8), (750, -8), (770, 10), (770, 56), (330, 56)]), 2), 'Y', *yy(sgn, HW - 1, HW + 3.5), R=2.4, crown=1.0, K=4), M['od2']))
        parts.append(mat(rshell('ush', smooth(PP([(410, -72), (640, -72), (640, -62), (410, -62)]), 1), 'Y', *yy(sgn, HW - 1, HW + 1.5), R=1.2, K=3), M['od2']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('stp', X(410), X(400), *yy(sgn, HW - 2, HW + 2.5), Z(56), Z(-72)), 0.6, 1), M['dark']))
        parts.append(mat(bevel(box('stp2', X(770), X(756), *yy(sgn, HW - 2, HW + 3.8), Z(56), Z(-8)), 0.8, 2), M['dark']))
    parts.append(mat(box('back', X(640), X(410), -2, 2, Z(-20), Z(-60)), M['dark']))
    parts.append(mat(lathe('bbl', [(X(330), 0), (X(330), 10), (X(640), 10), (X(640), 0)], 20, (0, Z(-38))), M['gun']))
    for sgn in (1, -1):
        parts.append(kplate([(420, -2), (630, -2), (630, 40), (420, 40)], sgn, HW + 3.2, 1.4, M['od'], ch=6))
        parts.append(mat(bevel(cyl('kn', P(560, 18), 11, *yy(sgn, HW + 4, HW + 8), 'Y', 28), 0.8, 2), M['dark']))
        for k in range(2): parts.append(mat(bevel(box('sl', X(604 + k * 10), X(598 + k * 10), *yy(sgn, HW + 4, HW + 5.4), Z(34), Z(2)), 0.6, 2), M['dark']))
        parts.append(mat(rshell('lp', smooth(PP([(650, -60), (700, -60), (712, -20), (650, -20)]), 1), 'Y', *yy(sgn, HW, HW + 4), R=1.6, K=3), M['steel']))
        parts.append(mat(bevel(cyl('lpk', P(684, -40), 9, *yy(sgn, HW + 3, HW + 6), 'Y', 24), 0.6, 2), M['dark']))
        for k in range(3): parts.append(mat(bevel(box('pd', X(360 + k * 22 + 16), X(360 + k * 22), *yy(sgn, HW + 3, HW + 6), Z(36), Z(12)), 1.0, 2), M['dark']))
        for cc in ((350, -60), (350, 44), (720, 40), (744, -10), (500, 44)): parts.append(kpin(cc, sgn, HW + 3.6 if cc[1] > -8 else HW + 0.1, 2.6, M['dark']))
    parts.append(mat(bevel(box('frl', X(400), X(332), -12, 12, Z(-72), Z(-82)), 0.6, 1), M['dark']))
    for k in range(4): parts.append(mat(bevel(box('frt', X(338 + k * 16 + 8), X(338 + k * 16), -12, 12, Z(-82), Z(-88)), 0.4, 1), M['dark']))
    parts.append(mat(bevel(box('rrl', X(760), X(640), -12, 12, Z(-72), Z(-80)), 0.6, 1), M['dark']))
    return join('Receiver', parts)

def build_light():
    parts = [mat(lathe('Light', [(X(380), 0), (X(380), 15), (X(386), 17), (X(420), 17), (X(426), 13), (X(560), 13), (X(560), 0)], 32, (0, Z(84))), M['dark'])]
    parts.append(mat(cyl('lens', (0, Z(84)), 13, X(381), X(379), 'X', 32), M['glass']))
    parts.append(mat(bevel(box('mnt', X(540), X(430), -10, 10, Z(70), Z(56)), 1.0, 2), M['od']))
    for k in range(3):
        for sgn in (1, -1): parts.append(mat(bevel(box('gp', X(450 + k * 28 + 20), X(450 + k * 28), *yy(sgn, 11, 14.5), Z(94), Z(74)), 0.8, 2), M['rubber']))
    return join('Light', parts)

def build_lower():
    l = plof('Lower', [(500, 54), (770, 54)], [(500, 70), (520, 84), (640, 86), (770, 70)], [(500, HW - 2), (770, HW - 2)], 500, 770, 20, 32, 0.5)
    parts = [mat(bevel(l, 2.0, 3), M['od'])]
    mw = rshell('mw', smooth(PP([(512, 70), (640, 70), (660, 98), (530, 104)]), 2), 'Y', -HW - 1, HW + 1, R=3.0, crown=1.4, K=4)
    parts.append(mat(mw, M['od2']))
    gd = prism('guard', smooth(PP([(640, 84), (648, 120), (720, 124), (730, 84)]), 2), 'Y', -6, 6)
    cut(gd, prism('c', smooth(PP([(654, 84), (660, 112), (712, 114), (716, 84)]), 2), 'Y', -9, 9))
    parts.append(mat(bevel(gd, 1.8, 3), M['od']))
    return join('Lower', parts)

def build_mag():
    m = prism('Mag', smooth(PP([(540, 96), (624, 96), (628, 200), (618, 252), (544, 256), (536, 200)]), 2), 'Y', -17, 17)
    parts = [mat(bevel(m, 2.4, 3), M['od2'])]
    for sgn in (1, -1):
        for x in (556, 590):
            parts.append(mat(rshell('rb', smooth(PP([(x, 120), (x + 22, 120), (x + 22, 232), (x, 236)]), 1), 'Y', *yy(sgn, 16.6, 19), R=1.4, K=3), M['dark']))
    parts.append(mat(bevel(box('bp', X(630), X(536), -19, 19, Z(266), Z(252)), 2.0, 3), M['dark']))
    return join('Mag', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(712, 70), (770, 70), (810, 120), (838, 230), (818, 248), (780, 248), (766, 200), (744, 120)]), 3), 'Y', -18, 18)
    swell(g, 790, 170, 40, 75)
    parts = [mat(bevel(g, 4.5, 4), M['od'])]
    for sgn in (1, -1):
        parts.append(mat(rshell('gp', smooth(PP([(760, 120), (796, 116), (824, 224), (790, 232)]), 3), 'Y', *yy(sgn, 15.5, 20.5), R=2.4, crown=1.0, K=4), M['rubber']))
    bar = sweep_bar([(630, 204), (680, 226), (740, 236), (782, 240)], 10)       # thumb bar from mag well to grip toe
    parts.append(mat(bar, M['od']))
    return join('Grip', parts)

def sweep_bar(pts_px, r):
    bm = bmesh.new(); rings = []; n = 12
    pts = [Vector((X(a), 0, Z(b))) for a, b in pts_px]
    for i, c in enumerate(pts):
        tg = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        nrm = Vector((-tg.z, 0, tg.x))
        rings.append([bm.verts.new(c + nrm * r * cos(2 * pi * k / n) + Vector((0, r * 1.6 * sin(2 * pi * k / n), 0))) for k in range(n)])
    for p, q in zip(rings, rings[1:]):
        for k in range(n): bm.faces.new((p[k], p[(k + 1) % n], q[(k + 1) % n], q[k]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    return mk('bar', bm)

def build_stock():
    parts = [mat(lathe('tube', [(X(760), 0), (X(760), 14), (X(960), 14), (X(960), 0)], 32, (0, Z(-32))), M['dark'])]
    s = rshell('Stock', smooth(PP([(770, -20), (900, -40), (990, -96), (1012, -96), (1014, 100), (990, 112), (940, 110), (900, 70), (820, 60), (770, 54)]), 2),
               'Y', -20, 20, R=4.0, crown=2.4, K=4)
    cut(s, prism('c', smooth(PP([(820, 0), (900, -20), (950, -50), (960, 60), (910, 50), (840, 36)]), 3), 'Y', -40, 40))
    parts.append(mat(s, M['od']))
    parts.append(mat(bevel(box('butt', X(1028), X(1012), -19, 19, Z(112), Z(-96)), 2.4, 3), M['rubber']))
    for sgn in (1, -1):
        parts.append(kplate([(966, -60), (1004, -80), (1006, 80), (968, 86)], sgn, 19.6, 1.2, M['od2'], ch=6))
        for k in range(3): parts.append(kpin((986, -30 + k * 36), sgn, 20.9, 2.2, M['dark']))
    return join('Stock', parts)

def build_optic():
    o = plof('Optic', [(650, -122), (664, -132), (730, -132), (742, -118)], [(650, -84), (742, -84)], [(650, 20), (742, 22)], 650, 742, 12, 32, 0.55)
    cut(o, cyl('c', (0, Z(-108)), 12.0, X(760), X(630), 'X', 40))          # real see-through tube (was solid: the eye line had to pass above it)
    parts = [mat(bevel(o, 1.4, 3), M['od'])]
    parts.append(mat(lathe('hood', [(X(642), 12), (X(642), 18), (X(664), 18), (X(664), 12)], 32, (0, Z(-108))), M['od']))
    parts.append(mat(lathe('ocular', [(X(738), 12), (X(738), 15.5), (X(746), 15.5), (X(746), 12)], 32, (0, Z(-108))), M['dark']))   # rear eyepiece ring
    global _ODR_LENS
    _ODR_LENS = mat(cyl('OpticLens', (0, Z(-108)), 12.2, X(653), X(652.4), 'X', 32), M['glass'])
    parts.append(mat(bevel(box('mnt', X(740), X(650), -16, 16, Z(-80), Z(-88)), 0.8, 2), M['dark']))
    for sgn in (1, -1): parts.append(mat(bevel(cyl('kn', P(720, -110), 9, *yy(sgn, 21, 27), 'Y', 24), 0.6, 2), M['dark']))
    parts.append(mat(bevel(cyl('kt', P(700, -132), 8, -8, 8, 'Z', 24), 0.6, 2), M['dark']))
    return join('Optic', parts)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Shroud'] = build_shroud(); O['Receiver'] = build_receiver(); O['Light'] = build_light(); O['Optic'] = build_optic(); O['OpticLens'] = _ODR_LENS; log('upper')
    O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(684, 86), (696, 86), (702, 100), (696, 118), (688, 116), (692, 100)]), 1), 'Y', -2.8, 2.8), 0.6, 2), M['dark'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('CAL 6.8 UTIL', 40, 700, 20, HW + 3.65) + both('NO. 0417-OD', 30, 520, 8, HW + 4.75)
    O['Decals'] = mat(join('Decals', d), M['decal'])
    yl = []
    for sgn in (1, -1):
        yl.append(mat(box('yl', X(470), X(440), *yy(sgn, HW + 4.6, HW + 5.0), Z(6), Z(-2)), M['yellow']))
        yl.append(mat(box('yl2', X(600), X(560), *yy(sgn, HW + 1.0, HW + 1.4), Z(84), Z(76)), M['yellow']))
    O['Lower'] = join('Lower', [O['Lower']] + yl)
    return finish(O, 'OliveOpenFrame', dict(Decals='Receiver'), {'Trigger': P3(690, 86), 'Mag': P3(580, 96)})

run(build_all, 'odr')
