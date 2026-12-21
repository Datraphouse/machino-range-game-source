# "SR-C-19842" Omni Corp carbine with exposed works and thumbhole stock (series 3, #11). Ref: refs/series3/12.jpg (3/4 view -> profile designed in mm).
# Units: px = mm, py = -z, bore z = 0. Rounded build: superellipse lofts, swelled grip, crowned stock.
# Run: blender -b --python build_src.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'src', 'assets_sr', 'src.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])          # helix / swell / spin helpers

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.46, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.7, 1.4, 0.5), C0), 'side': (rel(0.0, 2.5, 0.0), C0), 'rear': (rel(-1.4, 1.6, 0.55), C0),
         'right': (rel(1.5, -2.0, 0.42), C0), 'detail': (rel(0.25, 0.65, 0.12), (-0.52, 0, -0.0))}
GROUPS = {'upper': ['Receiver', 'Guard', 'Rail', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock'], 'attach': ['Mag', 'Trigger', 'Optic', 'Muzzle', 'Works']}
HW = 25.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['od'] = worn('src_od', '#56603f', '#4a5336', metal=0.3, rough=0.55, wear='#a5a79a', edge=2.2, patch=0.9, scratch=1.0, dirt=1.0, pits=0.2, seed=121)
    M['tan'] = worn('src_tan', '#8f7a5a', '#7a6749', rough=0.7, wear='#b4a27f', wear_metal=0.2, edge=1.6, patch=0.6, scratch=0.7, dirt=0.9, grain=0.2, seed=123)
    M['rec'] = worn('src_rec', '#55585a', '#45484a', metal=0.7, rough=0.42, wear='#a8aaac', edge=2.0, patch=0.7, scratch=1.0, dirt=0.7, seed=125)
    M['wrap'] = worn('src_wrap', '#6e5a40', '#594830', rough=0.9, wear='#8a7658', wear_metal=0.0, edge=0.5, patch=0.4, scratch=0.2, dirt=1.0, grain=0.6, seed=127)
    M['spring'] = M['dark']
    M['od2'] = worn('src_od2', '#606a48', '#535c3e', metal=0.3, rough=0.52, wear='#aeb0a2', edge=2.0, patch=0.8, scratch=0.9, dirt=0.9, seed=129)
    M['orange'] = simple('ORANGELED', '#ff7a20', rough=0.4, emit='#ff6010')

def build_muzzle():
    m = lathe('Muzzle', [(X(-2), 0), (X(-2), 14), (X(2), 16), (X(56), 16), (X(60), 12), (X(150), 9.5), (X(150), 0)], 36)
    cut(m, cyl('c', (0, 0), 6, X(160), X(-10), 'X', 20))
    for sgn in (1, -1):
        for j in range(3): cut(m, box('pt', X(12 + j * 14 + 8), X(12 + j * 14), *yy(sgn, 6, 20), -5, 5))
    parts = [mat(bevel(m, 0.8, 2), M['dark'])]
    for k in range(5): parts.append(mat(lathe('fr', [(X(70 + k * 8), 0), (X(70 + k * 8), 12), (X(75 + k * 8), 12), (X(75 + k * 8), 0)], 24), M['dark']))
    return join('Muzzle', parts)

def build_guard():
    g = plof('Guard', [(150, -26), (165, -32), (400, -32)], [(150, 26), (400, 26)], [(150, HW - 2), (180, HW), (400, HW)], 150, 400, 24, 36, 0.5)
    cut(g, cyl('c', (0, 0), 11, X(170), X(140), 'X', 24))
    for sgn in (1, -1):
        for k in range(4): cut(g, prism('c', stadium(X(195 + k * 44), Z(-14), 30, 9), 'Y', *yy(sgn, HW - 6, HW + 4)))
        kgroove(g, [(160, 0), (390, 0)], sgn, HW, 1.4, 0.9)
    parts = [mat(bevel(g, 2.0, 3), M['tan'])]
    parts.append(mat(box('core', X(390), X(160), -12, 12, Z(-6), Z(-22)), M['dark']))
    for sgn in (1, -1):
        r = box('srl', X(330), X(210), *yy(sgn, HW - 1, HW + 7), Z(26), Z(4))
        for k in range(6): cut(r, box('c', X(222 + k * 20 + 6), X(222 + k * 20), *yy(sgn, HW + 4, HW + 9), Z(28), Z(2)))
        parts.append(mat(bevel(r, 1.0, 2), M['tan']))
        for x in (175, 375): parts.append(kpin((x, 12), sgn, HW + 0.1, 2.6, M['dark']))
    return join('Guard', parts)

def build_lower():
    l = plof('Lower', [(140, 26), (470, 26)], [(140, 56), (160, 86), (190, 88), (280, 78), (470, 82)], [(140, HW + 1), (470, HW + 2)], 140, 470, 28, 36, 0.5)
    cut(l, box('c', X(165), X(130), -20, 20, Z(80), Z(50)))              # stepped front lip
    parts = [mat(bevel(l, 2.4, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(mat(rshell('pad', smooth(PP([(230, 52), (420, 52), (440, 70), (240, 72)]), 2), 'Y', *yy(sgn, HW + 1.5, HW + 4.5), R=2.0, crown=0.8, K=3), M['rubber']))
        for x in (190, 455): parts.append(kpin((x, 44), sgn, HW + 2.1, 2.6, M['dark']))
    return join('Lower', parts)

def build_receiver():
    r = plof('Receiver', [(390, -34), (640, -34), (660, -26)], [(390, 40), (660, 42)], [(390, HW), (660, HW)], 390, 660, 30, 36, 0.45)
    cut(r, box('c', X(590), X(440), -40, 40, Z(8), Z(-28)))                # exposed works window
    for sgn in (1, -1):
        kgroove(r, [(390, 20), (440, 20)], sgn, HW, 1.4, 0.9)
        kgroove(r, [(590, -10), (660, -10)], sgn, HW, 1.4, 0.9)
        cut(r, box('c', X(650), X(610), *yy(sgn, HW - 2, HW + 4), Z(4), Z(-4)))
    parts = [mat(bevel(r, 1.8, 3), M['rec'])]
    parts.append(mat(box('core', X(590), X(440), -1.5, 1.5, Z(8), Z(-28)), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(395, -24), (436, -24), (436, 34), (395, 34)], sgn, HW - 0.3, 1.0, M['rec'], ch=4))
        parts.append(kplate([(596, -26), (656, -26), (656, 14), (596, 14)], sgn, HW - 0.3, 1.2, M['rec'], ch=5))
        parts.append(mat(bevel(box('ch', X(640), X(612), *yy(sgn, HW + 1, HW + 4), Z(4), Z(-4)), 0.6, 2), M['dark']))
        parts.append(mat(bevel(cyl('sel', P(640, 30), 6, *yy(sgn, HW, HW + 4), 'Y', 20), 0.6, 2), M['dark']))
        parts.append(mat(bevel(box('sell', X(652), X(640), *yy(sgn, HW + 3, HW + 5), Z(32), Z(28)), 0.4, 1), M['dark']))
        for cc in ((450, 30), (470, 30), (580, 30), (420, -28), (610, 30)): parts.append(kpin(cc, sgn, HW + 0.1, 2.4, M['dark']))
    return join('Receiver', parts)

def build_works():
    parts = [mat(helix(X(520), X(445), 9, 10, 1.6, 12, 0, 360), M['spring'])]
    parts.append(mat(lathe('guide', [(X(585), 0), (X(585), 4), (X(440), 4), (X(440), 0)], 16, (0, 12)), M['steel']))
    parts.append(mat(lathe('bolt', [(X(586), 0), (X(586), 9), (X(560), 9), (X(560), 0)], 24, (0, 0)), M['steel']))
    for gx, gr in ((528, 13), (546, 11)):
        g = [lathe('gd', [(X(gx + 7), 0), (X(gx + 7), gr), (X(gx - 7), gr), (X(gx - 7), 0)], 32, (0, 10))]
        for t in range(14):
            tt = box('tt', X(gx + 6), X(gx - 6), -2.0, 2.0, 10 + gr - 1, 10 + gr + 4); spin(tt, 2 * pi * t / 14, 10); g.append(tt)
        parts.append(mat(bevel(join('gear', g), 0.4, 1), M['brass']))
    return join('Works', parts)

def build_rail():
    parts = [mat(bevel(box('rl', X(660), X(150), -12, 12, Z(-34), Z(-42)), 0.6, 1), M['dark'])]
    for k in range(int((650 - 158) / 14)):
        x = 158 + k * 14; parts.append(mat(bevel(box('rt', X(x + 8), X(x), -12, 12, Z(-42), Z(-48)), 0.4, 1), M['dark']))
    return join('Rail', parts)

def build_optic():
    base = plof('Optic', [(470, -64), (600, -64)], [(470, -48), (600, -48)], [(470, 20), (600, 22)], 470, 600, 10, 28, 0.5)
    hood = plof('hood', [(500, -118), (516, -126), (584, -126), (596, -116)], [(500, -62), (596, -62)], [(500, 18), (596, 20)], 500, 596, 12, 32, 0.5)
    cut(hood, box('c', X(604), X(492), -13, 13, Z(-70), Z(-116)))
    parts = [mat(bevel(base, 1.6, 3), M['rec']), mat(bevel(hood, 1.6, 3), M['rec'])]
    globals()['_VLENS'] = mat(cyl('lens', (0, Z(-93)), 15, X(508), X(506), 'X', 4), M['glass'])
    parts.append(mat(cyl('dot', (0, Z(-94)), 1.4, X(541), X(539), 'X', 8), M['cyan']))
    parts.append(mat(bevel(box('mnt', X(590), X(480), -14, 14, Z(-42), Z(-49)), 0.8, 2), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(560, -54), 7, *yy(sgn, 20, 25), 'Y', 24), 0.6, 2), M['dark']))
        parts.append(mat(box('scr', X(590), X(568), *yy(sgn, 20.2, 20.8), Z(-74), Z(-82)), M['yellow']))
    return join('Optic', parts)

def build_mag():
    """short wide box mag, raked forward"""
    m = prism('Mag', smooth(PP([(500, 40), (586, 40), (590, 110), (566, 228), (482, 236), (496, 110)]), 2), 'Y', -18, 18)
    parts = [mat(bevel(m, 2.6, 3), M['rec'])]
    for sgn in (1, -1):
        parts.append(kplate([(512, 66), (574, 66), (574, 126), (510, 126)], sgn, 17.7, 1.2, M['dark'], ch=4))
        for k in range(2):
            parts.append(mat(rshell('rib', smooth(PP([(522 + k * 26 - 4, 150), (534 + k * 26 - 4, 150), (526 + k * 26 - 10, 216), (514 + k * 26 - 10, 216)]), 1), 'Y', *yy(sgn, 17.6, 20), R=1.2, K=3), M['rec']))
        for cc in ((508, 54), (580, 54), (496, 224), (560, 220)): parts.append(kpin(cc, sgn, 18.1, 2.4, M['dark']))
    parts.append(mat(bevel(prism('bp', PP([(480, 230), (570, 222), (568, 236), (478, 244)]), 'Y', -20, 20), 2.0, 3), M['dark']))
    return join('Mag', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(668, 40), (720, 40), (744, 90), (790, 200), (770, 226), (730, 226), (700, 120)]), 2), 'Y', -19, 19)
    swell(g, 735, 140, 45, 85)
    parts = [mat(bevel(g, 4.5, 4), M['od'])]
    for k in range(6):          # cord wrap bands round the grip
        y0 = 92 + k * 18; x0 = 708 + k * 8.5
        w = prism('wr', smooth(PP([(x0 - 4, y0), (x0 + 40, y0 - 2), (x0 + 44, y0 + 11), (x0, y0 + 13)]), 1), 'Y', -23.5, 23.5)
        parts.append(mat(bevel(w, 2.0, 2), M['wrap']))
    gd = prism('guard', smooth(PP([(596, 40), (600, 88), (626, 100), (672, 96), (690, 40)]), 1), 'Y', -6, 6)
    cut(gd, prism('c', smooth(PP([(610, 40), (614, 80), (630, 88), (664, 84), (674, 40)]), 1), 'Y', -9, 9))
    parts.append(mat(bevel(gd, 1.8, 3), M['rec']))
    return join('Grip', parts)

def build_stock():
    s = rshell('Stock', smooth(PP([(650, -30), (690, -38), (900, -42), (912, -34), (914, 142), (900, 160), (820, 172), (792, 226), (772, 226), (782, 190), (750, 96), (732, 42), (650, 42)]), 2),
               'Y', -24, 24, R=5.0, crown=3.0, K=5)
    cut(s, prism('c', smooth(PP([(782, 48), (870, 40), (872, 124), (822, 140), (802, 150), (782, 100)]), 3), 'Y', -40, 40))     # thumbhole
    for sgn in (1, -1):
        for k in range(5): cut(s, prism('c', stadium(X(760 + k * 30), Z(-24), 22, 8), 'Y', *yy(sgn, 20, 30)))
        cut(s, prism('c', smooth(PP([(880, 60), (900, 50), (900, 136), (880, 140)]), 1), 'Y', *yy(sgn, 21, 30)))
    parts = [mat(s, M['od'])]
    for sgn in (1, -1):      # raised cheek panel and a seam where the grip meets the stock
        parts.append(mat(rshell('chk', smooth(PP([(690, -14), (800, -16), (808, 30), (770, 38), (720, 36)]), 2), 'Y', *yy(sgn, 25, 28.5), R=2.0, crown=1.0, K=4), M['od2']))
        kgroove(parts[0], [(740, 160), (790, 160)], sgn, 26.5, 1.6, 1.2)
    parts.append(mat(bevel(box('butt', X(934), X(912), -23, 23, Z(162), Z(-44)), 3.0, 3), M['rubber']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('dsp', X(890), X(820), *yy(sgn, 26, 29), Z(4), Z(-12)), 0.8, 2), M['dark']))
        parts.append(mat(box('dsg', X(886), X(824), *yy(sgn, 28.6, 29.2), Z(1), Z(-9)), M['dark']))
        parts.append(kpin((830, 70), sgn, 23.1, 2.4, M['dark']))
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Guard'] = build_guard(); O['Lower'] = build_lower(); O['Receiver'] = build_receiver()
    O['Works'] = build_works(); O['Rail'] = build_rail(); O['Optic'] = build_optic(); O['OpticLens'] = _VLENS; log('upper')
    O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(640, 42), (652, 42), (660, 58), (652, 78), (644, 76), (648, 58)]), 1), 'Y', -2.8, 2.8), 0.6, 2), M['dark'])
    def both(txt, w, cpx, py, y, m=None):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    yR = HW + 0.15
    d = both('SR-C-19842', 34, 520, 22, yR) + both('PROPERTY', 26, 543, 92, 19.05) + both('OF OMNI CORP.', 30, 543, 104, 19.05)
    d += both('S', 4, 626, 32, yR) + both('1', 3, 640, 18, yR) + both('F', 4, 654, 22, yR)
    d += both('OPTAINIT E1', 34, 548, -110, 22.15) + both('HOLD-MARK', 26, 538, -68, 22.15)
    d += [place(strip_mesh([gear((0, 0), 8, 6.6, 4.2, 10)]), lambda u, v: (X(470) - u, HW + 2.15, Z(46) + v)),
          place(strip_mesh([gear((0, 0), 8, 6.6, 4.2, 10)]), lambda u, v: (X(470) + u, -HW - 2.15, Z(46) + v))]
    O['Decals'] = mat(join('Decals', d), M['decal'])
    ds = []
    for sgn in (1, -1):
        ds.append(place(text_mesh('A 30/120', 50), lambda u, v, s=sgn: (X(855) - s * u, s * 29.35, Z(-4) + v)))
    O['Stock'] = join('Stock', [O['Stock'], mat(join('dtxt', ds), M['orange'])])
    return finish(O, 'OmniCarbineSRC', dict(Decals='Receiver'), {'Trigger': P3(646, 42), 'Mag': P3(543, 40)})

run(build_all, 'src')
