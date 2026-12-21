# "SN-CD-7734-G" bullpup over/under cable gun (series 3, #10). Ref: refs/series3/11.jpg (3/4 view -> profile designed in mm).
# Units: px = mm, py = -z, upper bore z = 0. Rounded build: superellipse lofts, crowned swoop frame, swept cables.
# Run: blender -b --python build_cdb.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'cdb', 'assets_cd', 'cdb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.45, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.75, 1.45, 0.5), C0), 'side': (rel(0.0, 2.55, 0.0), C0), 'rear': (rel(-1.4, 1.6, 0.55), C0),
         'right': (rel(1.5, -2.0, 0.42), C0), 'detail': (rel(0.3, 0.7, 0.12), (-0.6, 0, -0.0))}
GROUPS = {'upper': ['Front', 'Body', 'Rail', 'Decals'], 'lower': ['Stock', 'Grip', 'Pack'], 'attach': ['Barrel', 'Cables', 'Trigger', 'Sights']}
HW = 30.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['od'] = worn('cdb_od', '#5d5f47', '#4f513c', metal=0.35, rough=0.5, wear='#a9a89e', edge=2.4, patch=0.9, scratch=1.1, dirt=1.0, pits=0.3, seed=111)
    M['grey'] = worn('cdb_grey', '#83878a', '#6c7073', metal=0.6, rough=0.42, wear='#c4c6c8', edge=2.2, patch=0.8, scratch=1.1, dirt=0.8, pits=0.2, seed=113)
    M['cplate'] = worn('cdb_cu', '#a8653e', '#8a5232', metal=0.8, rough=0.42, wear='#d6a07a', edge=1.6, patch=0.7, scratch=0.8, dirt=0.8, seed=115)
    M['braid'] = worn('cdb_braid', '#45463f', '#34352f', rough=0.75, wear='#77786e', wear_metal=0.0, edge=0.4, patch=0.3, scratch=0.2, dirt=0.6, grain=0.4, seed=117)

def sweep(name, pts, r, n=10, seg=12):
    """tube along a 3D polyline (mm), Catmull-Rom smoothed"""
    P_ = [Vector(p) for p in pts]; S = []
    for i in range(len(P_) - 1):
        p0, p1, p2, p3 = P_[max(i - 1, 0)], P_[i], P_[i + 1], P_[min(i + 2, len(P_) - 1)]
        for k in range(seg):
            t = k / seg
            S.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    S.append(P_[-1])
    bm = bmesh.new(); rings = []
    up = Vector((0, 1, 0))
    for i, c in enumerate(S):
        tg = (S[min(i + 1, len(S) - 1)] - S[max(i - 1, 0)]).normalized()
        a = tg.cross(up)
        if a.length < 1e-4: a = tg.cross(Vector((0, 0, 1)))
        a.normalize(); b = tg.cross(a)
        rings.append([bm.verts.new(c + r * (a * cos(2 * pi * k / n) + b * sin(2 * pi * k / n))) for k in range(n)])
    for p, q in zip(rings, rings[1:]):
        for k in range(n): bm.faces.new((p[k], p[(k + 1) % n], q[(k + 1) % n], q[k]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    return mk(name, bm)

def swell(ob, cpx, cpy, rx, rz, lo=0.8, amp=0.32):
    cx, cz = P(cpx, cpy)
    for v in ob.data.vertices:
        d = ((v.co.x - cx) ** 2 / rx ** 2 + (v.co.z - cz) ** 2 / rz ** 2) ** 0.5
        v.co.y *= lo + amp * max(0.0, 1 - d)
    return ob

def W(px, y, py): return (X(px), y, Z(py))

def build_front():
    f = plof('Front', [(0, -26), (14, -34), (60, -36), (150, -36)], [(0, 104), (14, 110), (150, 112)], [(0, HW - 2), (30, HW + 2), (150, HW + 2)], 0, 150, 14, 36, 0.55)
    for bz in (0, 92):
        cut(f, cyl('c', (0, Z(bz)), 11, X(60), X(-10), 'X', 28))
    for sgn in (1, -1):
        kgroove(f, [(30, -36), (30, 112)], sgn, HW + 2, 1.6, 1.0)
        for j in range(3): cut(f, cyl('c', P(22 + (j % 2) * 7, 26 + j * 7), 1.6, *yy(sgn, HW - 2, HW + 6), 'Y', 10))
        cut(f, box('c', X(36), X(32), *yy(sgn, HW - 2, HW + 6), Z(86), Z(66)))
    parts = [mat(bevel(f, 2.2, 3), M['grey'])]
    for sgn in (1, -1):
        parts.append(mat(rshell('lt', smooth(PP([(62, 34), (122, 34), (122, 50), (62, 50)]), 1), 'Y', *yy(sgn, HW + 2, HW + 6), R=1.4, K=3), M['dark']))
        parts.append(mat(bevel(cyl('lb', P(80, 42), 3.4, *yy(sgn, HW + 5, HW + 7), 'Y', 16), 0.4, 1), M['grey']))
    for bz in (0, 92):
        parts.append(mat(lathe('bo', [(X(4), 7), (X(4), 11), (X(40), 11), (X(40), 7)], 28, (0, Z(bz))), M['dark']))
    return join('Front', parts)

def build_barrel():
    parts = [mat(lathe('Barrel', [(X(150), 0), (X(150), 22), (X(330), 22), (X(334), 25), (X(370), 25), (X(374), 22), (X(380), 22), (X(380), 0)], 40, (0, Z(-4))), M['grey'])]
    for sgn in (1, -1): parts.append(mat(box('sl', X(352), X(348), *yy(sgn, 23, 25.6), Z(4), Z(-12)), M['dark']))
    parts.append(mat(lathe('lo', [(X(150), 0), (X(150), 14), (X(470), 14), (X(470), 0)], 28, (0, Z(102))), M['steel']))
    # knurled dials on the lower rod
    for x0, x1 in ((205, 262), (270, 298)):
        prof = [(X(x0), 0), (X(x0), 15)]
        for k in range(int((x1 - x0) / 4)):
            prof += [(X(x0 + k * 4 + 1), 17), (X(x0 + k * 4 + 3), 17), (X(x0 + k * 4 + 4), 15.5)]
        prof += [(X(x1), 15), (X(x1), 0)]
        parts.append(mat(lathe('kn', prof, 32, (0, Z(48))), M['dark']))
    parts.append(mat(lathe('rod', [(X(150), 0), (X(150), 8), (X(330), 8), (X(330), 0)], 16, (0, Z(48))), M['steel']))
    return join('Barrel', parts)

def build_body():
    # olive lower body
    b = plof('Body', [(150, 58), (330, 60), (500, 40), (620, 20)], [(150, 128), (420, 128), (560, 118), (630, 112)], [(150, HW - 2), (630, HW)], 150, 630, 30, 36, 0.55)
    parts = [mat(bevel(b, 2.0, 3), M['od'])]
    # olive upper receiver behind the barrel
    u = plof('Upper', [(330, -44), (640, -66), (660, -60)], [(330, 30), (500, 30), (660, 40)], [(330, HW - 6), (480, HW), (660, HW)], 330, 660, 26, 36, 0.55)
    cut(u, box('c', X(470), X(380), -40, 40, Z(34), Z(10)))               # vent slot showing the perforated core
    parts.append(mat(bevel(u, 2.0, 3), M['od']))
    pc = box('perf', X(472), X(378), -4, 4, Z(34), Z(8))
    for i in range(10):
        for j in range(2): cut(pc, cyl('h', P(388 + i * 9, 16 + j * 9), 2.2, -6, 6, 'Y', 10))
    parts.append(mat(pc, M['dark']))
    for sgn in (1, -1):
        # crowned grey swoop frame
        sw = rshell('sw', smooth(PP([(150, 58), (300, 58), (430, 38), (520, -2), (580, -46), (650, -62), (668, -40), (668, 54), (640, 62), (560, 52),
                                     (480, 62), (300, 74), (150, 74)]), 2), 'Y', *yy(sgn, HW - 1, HW + 4), R=2.0, crown=1.6, K=4)
        parts.append(mat(sw, M['grey']))
        parts.append(mat(rshell('cu', smooth(PP([(536, -40), (600, -60), (656, -62), (662, 50), (590, 56), (540, 30), (524, 0)]), 3), 'Y', *yy(sgn, HW + 3, HW + 5.5), R=1.4, crown=0.8, K=3), M['cplate']))
        parts.append(mat(rshell('in', smooth(PP([(574, -24), (610, -40), (648, -42), (650, 34), (600, 38), (566, 14)]), 3), 'Y', *yy(sgn, HW + 5, HW + 7.5), R=1.4, crown=0.8, K=3), M['grey']))
        parts.append(mat(rshell('lk', smooth(PP([(600, -6), (660, -6), (660, 40), (604, 40)]), 1), 'Y', *yy(sgn, HW + 7, HW + 10), R=1.4, K=3), M['grey']))
        for cc in ((612, 2), (650, 2), (612, 34)): parts.append(kpin(cc, sgn, HW + 10.1, 2.0, M['dark']))
        kgroove(parts[0], [(330, 100), (560, 96)], sgn, HW, 1.4, 0.9)
        for cc in ((300, 70), (420, 66), (520, 54), (380, -2), (470, -8)): parts.append(kpin(cc, sgn, HW + 0.2 if cc[1] > 40 else HW + 4.2, 2.0, M['dark']))
        for k in range(5): parts.append(mat(box('vm', X(284 + k * 4 + 2), X(284 + k * 4), *yy(sgn, HW - 0.2, HW + 0.4), Z(110), Z(104 - k * 1.5)), M['decal']))
    return join('Body', parts)

def build_rail():
    parts = [mat(bevel(box('rl', X(640), X(140), -13, 13, Z(-44), Z(-54)), 0.8, 1), M['dark'])]
    for k in range(int((632 - 148) / 14)):
        x = 148 + k * 14; parts.append(mat(bevel(box('rt', X(x + 8), X(x), -13, 13, Z(-54), Z(-60)), 0.4, 1), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('rs', X(330), X(150), *yy(sgn, 13, 18), Z(-26), Z(-46)), 1.0, 2), M['od']))
        for x in (190, 250, 310): parts.append(kpin((x, -36), sgn, 18.1, 1.8, M['dark']))
    return join('Rail', parts)

def build_sights():
    parts = []
    for x0, tall in ((150, 52), (590, 46)):
        s = prism('s', smooth(PP([(x0, -60), (x0 + 6, -60 - tall), (x0 + 30, -60 - tall), (x0 + 36, -60)]), 1), 'Y', -9, 9)
        cut(s, box('c', X(x0 + 26), X(x0 + 10), -5, 5, Z(-66), Z(-56 - tall)))
        parts.append(mat(bevel(s, 0.8, 2), M['dark']))
        parts.append(mat(bevel(box('p', X(x0 + 20), X(x0 + 16), -1.5, 1.5, Z(-60), Z(-50 - tall)), 0.3, 1), M['dark']))
    return join('Sights', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(560, 112), (628, 112), (650, 150), (684, 262), (676, 276), (628, 282), (612, 268), (600, 180), (582, 140)]), 2), 'Y', -22, 22)
    swell(g, 625, 200, 50, 90)
    parts = [mat(bevel(g, 5.0, 4), M['od'])]
    parts.append(mat(bevel(box('base', X(684), X(612), -20, 20, Z(292), Z(276)), 3.0, 3), M['grey']))
    gd = prism('guard', smooth(PP([(470, 118), (474, 150), (500, 170), (568, 166), (580, 120)]), 1), 'Y', -6, 6)
    cut(gd, prism('c', smooth(PP([(488, 118), (492, 146), (508, 158), (562, 154), (566, 120)]), 1), 'Y', -9, 9))
    parts.append(mat(bevel(gd, 2.0, 3), M['od']))
    return join('Grip', parts)

def build_pack():
    """skeletal battery pack behind the grip, copper lead inside"""
    p = rshell('Pack', smooth(PP([(670, 50), (760, 50), (770, 320), (760, 336), (682, 336), (670, 320)]), 2), 'Y', -18, 18, R=3.0, crown=1.0, K=4)
    cut(p, prism('c', smooth(PP([(690, 90), (750, 90), (752, 296), (692, 296)]), 2), 'Y', -30, 30))
    parts = [mat(p, M['rubber'])]
    for k in range(18):
        for sgn in (1, -1): parts.append(mat(box('rb', X(676), X(668), *yy(sgn, 2, 16), Z(80 + k * 13 + 6), Z(80 + k * 13)), M['rubber']))
    parts.append(mat(bevel(box('blk', X(740), X(702), -10, 10, Z(310), Z(250)), 1.4, 2), M['grey']))
    for i in range(2):
        for j in range(3): cut(parts[-1], box('c', X(708 + i * 16 + 10), X(708 + i * 16), -14, 14, Z(260 + j * 16 + 10), Z(260 + j * 16)))
    parts.append(mat(sweep('lead', [W(722, 0, 40), W(726, 0, 120), W(714, 0, 200), W(720, 0, 252)], 3.2), M['copper']))
    parts.append(mat(bevel(box('top', X(770), X(666), -20, 20, Z(60), Z(36)), 2.0, 3), M['grey']))
    return join('Pack', parts)

def build_stock():
    s = plof('Stock', [(660, -66), (830, -66), (870, -62)], [(660, 10), (830, 12), (870, 14)], [(660, HW), (870, HW - 2)], 660, 870, 20, 36, 0.55)
    parts = [mat(bevel(s, 2.4, 3), M['od'])]
    lw = plof('lw', [(660, 18), (850, 18)], [(660, 44), (850, 44)], [(660, HW - 6), (850, HW - 6)], 660, 850, 10, 28, 0.5)
    parts.append(mat(bevel(lw, 1.6, 2), M['grey']))
    for sgn in (1, -1):
        parts.append(mat(sweep('tb', [W(670, sgn * (HW - 2), 2), W(740, sgn * (HW - 2), 4), W(820, sgn * (HW - 2), 6)], 3.2), M['copper']))
        kgroove(parts[0], [(680, -10), (850, -8)], sgn, HW - 1, 1.4, 0.9)
    toe = rshell('toe', smooth(PP([(830, 44), (870, 44), (874, 140), (850, 150), (836, 120)]), 2), 'Y', -HW + 4, HW - 4, R=3.0, crown=1.0, K=4)
    parts.append(mat(toe, M['grey']))
    parts.append(mat(bevel(box('butt', X(896), X(870), -HW + 1, HW - 1, Z(152), Z(-70)), 3.0, 3), M['rubber']))
    parts.append(mat(lathe('ball', [(X(668), 0), (X(668), 12), (X(676), 16), (X(660), 16), (X(668), 12), (X(668), 0)], 24, (0, Z(28))), M['grey']))
    return join('Stock', parts)

def build_cables():
    parts = []
    for sgn in (1, -1):
        y = sgn * (HW - 6)
        parts.append(mat(sweep('cu', [W(160, y, 8), W(250, y, 2), W(330, sgn * 25, 18), W(420, sgn * 26, 32), W(520, y, 26), W(600, sgn * (HW + 9), 14),
                                      W(650, sgn * (HW + 11), -10), W(700, sgn * (HW + 2), -40), W(720, sgn * (HW - 4), -44)], 2.4), M['copper']))
        parts.append(mat(sweep('br', [W(160, y, 0), W(240, y, -2), W(320, sgn * 24, 14), W(420, sgn * 27, 22), W(540, y, 24), W(610, sgn * (HW + 12), 4),
                                      W(650, sgn * (HW + 13), -30), W(690, sgn * (HW + 5), -56), W(710, sgn * (HW - 4), -60)], 3.4, 12), M['braid']))
        for x, z in ((330, 14), (620, 0)):
            parts.append(mat(bevel(box('clip', X(x + 6), X(x - 6), *yy(sgn, HW - 10 if x < 500 else HW + 3, HW - 2 if x < 500 else HW + 13), Z(z + 8), Z(z - 8)), 0.8, 2), M['dark']))
    return join('Cables', parts)

def build_all():
    materials()
    O = {}
    O['Front'] = build_front(); O['Barrel'] = build_barrel(); O['Body'] = build_body(); O['Rail'] = build_rail(); O['Sights'] = build_sights(); log('upper')
    O['Grip'] = build_grip(); O['Pack'] = build_pack(); O['Stock'] = build_stock(); O['Cables'] = build_cables(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(520, 120), (532, 120), (540, 136), (532, 156), (524, 154), (528, 136)]), 1), 'Y', -2.8, 2.8), 0.6, 2), M['dark'])
    def both(txt, w, cpx, py, y):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    def logo():
        sw = [(5.5 * cos(a / 10 * 2 * pi) * (1 - a / 30), 5.5 * sin(a / 10 * 2 * pi) * (1 - a / 30)) for a in range(14)]
        return strip_mesh([gear((0, 0), 11, 9.2, 7.0, 10)])
    yF = HW + 4.15; yS = HW + 0.15
    d = both('SN-CD-7734-G', 46, 790, -16, yS)
    for cx, cz, y in ((500, 40, yF), (760, -40, yS)):
        d += [place(logo(), lambda u, v, cx=cx, cz=cz, y=y: (X(cx) - u, y, Z(cz) + v)), place(logo(), lambda u, v, cx=cx, cz=cz, y=y: (X(cx) + u, -y, Z(cz) + v))]
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'CableBullpup7734', dict(Decals='Body'), {'Trigger': P3(526, 120), 'Pack': P3(720, 50)})

run(build_all, 'cdb')
