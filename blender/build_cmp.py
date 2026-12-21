# Compact pump shotgun with compass-gear logo (series 3, #4). Ref: refs/series3/05.jpg (strong 3/4 perspective, so the
# side profile is designed in mm from its proportions rather than traced). Units here: px = mm, py = -z (bore z = 0).
# Run: blender -b --python build_cmp.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'cmp', 'assets_cm', 'cmp.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.4, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.15, 1.45, 0.4), C0), 'side': (rel(0.0, 2.2, 0.0), C0), 'rear': (rel(-1.1, 1.4, 0.5), C0),
         'right': (rel(1.2, -1.75, 0.38), C0), 'detail': (rel(0.3, 0.6, 0.12), (-0.45, 0, 0.0))}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Decals'], 'lower': ['Stock', 'Grip', 'Tube'], 'attach': ['Pump', 'Trigger', 'Sights']}
HW = 22.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['od'] = worn('cmp_od', '#545a40', '#474c36', metal=0.4, rough=0.45, wear='#a8a89e', edge=2.0, patch=0.9, scratch=1.0, dirt=1.0, pits=0.2, seed=61)
    M['rec'] = worn('cmp_rec', '#38393a', '#2c2d2e', metal=0.8, rough=0.42, wear='#9a9b98', edge=2.0, patch=0.6, scratch=1.2, dirt=0.7, seed=63)
    M['fore'] = worn('cmp_fore', '#3d4231', '#333828', rough=0.7, wear='#7a7d6e', wear_metal=0.2, edge=1.4, patch=0.6, scratch=0.8, dirt=1.2, grain=0.2, seed=65)

def build_shroud():
    s = plof('Shroud', [(0, -26), (20, -30), (390, -30)], [(0, 22), (390, 22)], [(0, HW - 3), (40, HW - 1), (390, HW - 1)], 0, 390, 30, 36, 0.45)
    cut(s, cyl('c', (0, 0), 13, X(60), X(-5), 'X', 32))
    for sgn in (1, -1):
        kgroove(s, [(160, -12), (380, -12)], sgn, HW - 1, 1.6, 1.1)
        kgroove(s, [(130, 8), (300, 8), (330, 18)], sgn, HW - 1, 1.6, 1.0)
    parts = [mat(bevel(s, 1.4, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(150, -24), (380, -26), (380, -14), (165, -14)], sgn, HW - 1.4, 1.2, M['od'], ch=6))
    parts.append(mat(lathe('crown', [(X(-2), 0), (X(-2), 15), (X(6), 16), (X(6), 0)], 32), M['dark']))
    return join('Shroud', parts)

def build_receiver():
    r = plof('Receiver', [(390, -32), (410, -42), (640, -44), (660, -36)], [(390, 38), (640, 42), (660, 36)], HW, 390, 660, 24, 36, 0.3)
    for sgn in (1, -1):
        kgroove(r, [(400, 4), (640, 4)], sgn, HW, 1.4, 0.9)
        kgroove(r, [(410, 28), (500, 28), (520, 38)], sgn, HW, 1.4, 0.9)
    parts = [mat(bevel(r, 1.4, 2), M['rec'])]
    for sgn in (1, -1):
        parts.append(kplate([(505, -12), (625, -16), (625, -4), (510, 0)], sgn, HW - 0.2, 0.8, M['rec'], ch=3, rim=1.4, depth=0.5))
        parts.append(kslot((565, -22), 66, 12, sgn, HW - 0.2, 1.6, M['brass']))
        parts.append(mat(bevel(box('ej', X(520), X(512), *yy(sgn, HW - 0.4, HW + 1.2), Z(20), Z(12)), 0.3, 1), M['brass']))
    rl = [mat(bevel(box('rl', X(620), X(420), -11, 11, Z(-44), Z(-54)), 0.6, 1), M['dark'])]
    for k in range(int((620 - 428) / 13)):
        x = 428 + k * 13; rl.append(mat(box('rt', X(x + 7), X(x), -11, 11, Z(-54), Z(-60)), M['dark']))
    parts += rl
    return join('Receiver', parts)

def build_tube():
    tz = Z(44)
    parts = [mat(lathe('Tube', [(X(8), 0), (X(8), 12), (X(14), 14), (X(390), 14), (X(390), 0)], 28, (0, tz)), M['dark'])]
    parts.append(mat(lathe('cap', [(X(-4), 0), (X(-4), 10), (X(10), 15.5), (X(30), 15.5), (X(30), 0)], 28, (0, tz)), M['rec']))
    parts.append(mat(bevel(box('band', X(40), X(30), -17, 17, Z(28), Z(60)), 1.2, 2), M['rec']))
    return join('Tube', parts)

def build_pump():
    p = plof('Pump', [(60, 26), (330, 24), (370, 30)], [(60, 66), (100, 72), (300, 72), (370, 50)], [(60, HW - 2), (370, HW - 2)], 60, 370, 20, 32, 0.3)
    for x in range(140, 330, 22):
        for sgn in (1, -1): kgroove(p, [(x, 40), (x, 64)], sgn, HW - 2, 4.0, 1.6)
    for sgn in (1, -1): kgroove(p, [(70, 34), (360, 32)], sgn, HW - 2, 1.4, 0.8)
    return mat(bevel(p, 2.0, 3), M['fore'])

def build_stock():
    out = smooth([(*P(x, y), f) for x, y, f in [(650, -36, 1), (700, -40, 0), (795, -50, 0), (808, -44, 1), (808, 46, 1), (780, 50, 0), (700, 22, 0), (660, 20, 1)]], 2)
    s = prism('Stock', out, 'Y', -HW + 3, HW - 3)
    parts = [mat(bevel(s, 3.0, 3), M['od'])]
    for sgn in (1, -1):
        kgroove(parts[0], [(720, -26), (800, -32)], sgn, HW - 3, 1.4, 0.9)
        parts.append(kplate([(745, 6), (795, 4), (795, 30), (760, 30)], sgn, HW - 3.4, 1.4, M['od'], ch=4, rim=1.4, depth=0.8))
    parts.append(mat(bevel(box('butt', X(816), X(806), -HW + 4, HW - 4, Z(-48), Z(48)), 1.6, 2), M['rubber']))
    return join('Stock', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(560, 38), (612, 40), (630, 80), (642, 150), (630, 160), (596, 160), (582, 90)]), 2), 'Y', -15, 15)
    parts = [mat(bevel(g, 3.6, 3), M['fore'])]
    for k in range(5):
        for sgn in (1, -1): parts.append(mat(bevel(box('gr', X(626 - k * 3 + 3), X(600 - k * 3 + 3), *yy(sgn, 14.6, 16), Z(92 + k * 12), Z(86 + k * 12)), 0.6, 1), M['rubber']))
    gd = prism('guard', smooth(PP([(500, 40), (510, 72), (575, 76), (586, 40)]), 1), 'Y', -5, 5)
    cut(gd, prism('c', PP([(516, 40), (522, 64), (566, 66), (572, 40)]), 'Y', -8, 8))
    parts.append(mat(bevel(gd, 1.2, 2), M['rec']))
    return join('Grip', parts)

def build_sights():
    parts = [mat(bevel(prism('fs', PP([(14, -28), (20, -46), (44, -46), (50, -28)]), 'Y', -4, 4), 0.6, 2), M['dark'])]
    rs = prism('rs', PP([(596, -58), (602, -76), (630, -76), (634, -58)]), 'Y', -9, 9); cut(rs, box('c', X(632), X(598), -2, 2, Z(-70), Z(-80)))
    parts.append(mat(bevel(rs, 0.6, 2), M['dark']))
    return join('Sights', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Receiver'] = build_receiver(); O['Tube'] = build_tube(); log('upper')
    O['Pump'] = build_pump(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Sights'] = build_sights(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(540, 40), (552, 40), (558, 54), (550, 70), (544, 68), (548, 54)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['brass'])
    yS = HW + 0.15
    def both(txt, w, cpx, py):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, yS, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -yS, Z(py) + v))]
    def logo():   # gear ring + 4-point compass star
        star = []
        for k in range(8):
            a = k * pi / 4; r = 11 if k % 2 == 0 else 3.2
            star.append((r * cos(a), r * sin(a)))
        inner = [(0.3 * x, 0.3 * y) for x, y in star]
        return strip_mesh([gear((0, 0), 17, 14.5, 12, 12), (star, inner)])
    d = both('SN: CMP-22A5T', 50, 600, 14) + both('CAL: 12GA UTIL', 50, 600, 24)
    d += [place(logo(), lambda u, v: (X(470) - u, yS, Z(-6) + v)), place(logo(), lambda u, v: (X(470) + u, -yS, Z(-6) + v))]
    for sgn in (1, -1):    # stock chevrons
        for k in range(2):
            ch = [(0, 0), (6, 0), (12, 9), (6, 18), (0, 18), (6, 9)]
            o = place(strip_mesh([(ch, [(0.5 * x + 3, 0.5 * y + 4.5) for x, y in ch])]), lambda u, v, k=k: (X(770 + k * 10) - sgn * u if sgn > 0 else X(770 + k * 10) - u, sgn * (HW - 3 + 0.15), Z(-30) + v))
            d.append(o)
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'CompassPump', dict(Decals='Receiver'), {'Pump': P3(200, 46), 'Trigger': P3(546, 40)})

run(build_all, 'cmp')
