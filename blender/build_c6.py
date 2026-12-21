# "SERVICE MODEL C-6" suppressed carbine (series 3, #6). Ref: refs/series3/07.jpg (3/4 view -> side profile designed in mm).
# Units: px = mm, py = -z, bore z = 0. Rounded build: superellipse lofts (e~0.45) + crowned rshell parts.
# Run: blender -b --python build_c6.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'c6', 'assets_c6', 'c6.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.6, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.7, 2.1, 0.55), C0), 'side': (rel(0.0, 3.2, 0.0), C0), 'rear': (rel(-1.6, 2.0, 0.7), C0),
         'right': (rel(1.7, -2.5, 0.5), C0), 'detail': (rel(0.35, 0.8, 0.15), (-0.55, 0, 0.02))}
GROUPS = {'upper': ['Handguard', 'Receiver', 'Decals'], 'lower': ['Lower', 'Stock', 'Grip'], 'attach': ['Suppressor', 'Optic', 'Trigger', 'Mag']}
HW = 26.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
from math import atan2

def materials():
    base_materials()
    M['od'] = worn('c6_od', '#454a3e', '#3a3e34', metal=0.45, rough=0.48, wear='#a3a49b', edge=2.4, patch=0.9, scratch=1.0, dirt=1.0, pits=0.3, seed=71)
    M['od2'] = worn('c6_od2', '#50554a', '#43473d', metal=0.4, rough=0.5, wear='#aaaaa1', edge=2.2, patch=0.8, scratch=0.9, dirt=0.9, seed=73)
    M['orange'] = simple('ORANGELED', '#ff6a20', rough=0.4, emit='#ff5a10')

def build_suppressor():
    parts = []
    for k in range(9):                     # finned front section
        x0 = 30 + k * 10
        parts.append(mat(lathe('fin', [(X(x0), 0), (X(x0), 22), (X(x0 + 6), 22), (X(x0 + 6), 16), (X(x0 + 10), 16), (X(x0 + 10), 0)], 32), M['steel']))
    parts.append(mat(lathe('brake', [(X(0), 0), (X(0), 18), (X(4), 20), (X(30), 20), (X(30), 0)], 32), M['dark']))
    b = parts[-1]; cut(b, cyl('c', (0, 0), 7, X(40), X(-5), 'X', 24), box('c', X(22), X(8), -30, 30, -5, 5))
    for (x0, x1, r) in ((122, 250, 23), (256, 372, 27)):
        t = lathe('perf', [(X(x0), 0), (X(x0), r - 2), (X(x0 + 4), r), (X(x1 - 4), r), (X(x1), r - 2), (X(x1), 0)], 40)
        cs = []
        for i in range(int((x1 - x0 - 16) / 16)):
            for j in range(8):
                a = j * pi / 4 + (i % 2) * pi / 8
                c = cyl('h', (0, 0), 4.2 if r > 25 else 3.4, -r - 4, r + 4, 'Y', 12)
                for v in c.data.vertices:
                    y, z = v.co.y, v.co.z
                    v.co.x += X(x0 + 14 + i * 16); v.co.y, v.co.z = y * cos(a) - z * sin(a), y * sin(a) + z * cos(a)
                cs.append(c)
        cut(t, *cs); parts.append(mat(t, M['steel']))
    for x in (250, 372, 382):
        parts.append(mat(lathe('rg', [(X(x - 4), 0), (X(x - 4), 29), (X(x + 4), 29), (X(x + 4), 0)], 40), M['dark']))
    parts.append(mat(lathe('rng', [(X(330), 0), (X(330), 28), (X(370), 28), (X(370), 0)], 40), M['gun']))      # knurl collar
    return join('Suppressor', parts)

def build_handguard():
    h = plof('Handguard', [(385, -38), (400, -44), (720, -46)], [(385, 40), (400, 46), (720, 46)], [(385, HW - 4), (420, HW), (720, HW)], 385, 720, 30, 40, 0.45)
    tri = []
    for k in range(7):
        x = 470 + k * 34; up = k % 2 == 0
        pts = [(x, -36), (x + 28, -36), (x + 14, -14)] if up else [(x - 3, -14), (x + 31, -14), (x + 14, -36)]
        for sgn in (1, -1): tri.append(prism('c', smooth(PP(pts), 1), 'Y', *yy(sgn, HW - 5, HW + 4)))
    cut(h, *tri)
    for sgn in (1, -1):
        kgroove(h, [(400, -4), (720, -4)], sgn, HW, 1.6, 1.0)
        kgroove(h, [(400, 30), (720, 30)], sgn, HW, 1.6, 1.0)
    parts = [mat(bevel(h, 1.8, 3), M['od'])]
    parts.append(mat(box('core', X(720), X(460), -HW + 5, HW - 5, Z(-12), Z(-38)), M['dark']))   # dark inner layer behind the triangle cutouts
    for sgn in (1, -1):    # side rail + clamp blocks
        parts.append(mat(bevel(box('srl', X(700), X(480), *yy(sgn, HW, HW + 5), Z(26), Z(4)), 0.8, 2), M['dark']))
        for k in range(int((700 - 488) / 16)):
            x = 488 + k * 16; parts.append(mat(box('srt', X(x + 9), X(x), *yy(sgn, HW + 5, HW + 9), Z(24), Z(6)), M['dark']))
        parts.append(mat(rshell('clamp', smooth(PP([(448, -52), (480, -52), (484, 46), (444, 46)]), 1), 'Y', *yy(sgn, HW - 6, HW + 5), R=2.5, crown=0.6, K=3), M['steel']))
    parts.append(mat(rshell('clampT', smooth(PP([(448, -52), (480, -52), (480, -44), (448, -44)]), 1), 'Y', -HW - 5, HW + 5, R=2.5, K=3), M['steel']))
    rl = [mat(bevel(box('rl', X(720), X(420), -11, 11, Z(-46), Z(-54)), 0.6, 1), M['dark'])]
    for k in range(int((720 - 428) / 13)):
        x = 428 + k * 13; rl.append(mat(box('rt', X(x + 7), X(x), -11, 11, Z(-54), Z(-60)), M['dark']))
    parts += rl
    parts.append(mat(lathe('fl', [(X(400), 0), (X(400), 12), (X(470), 12), (X(470), 0)], 24, (0, Z(58))), M['dark']))   # under-light
    return join('Handguard', parts)

def build_receiver():
    r = plof('Receiver', [(720, -46), (760, -60), (900, -66), (1000, -62)], [(720, 46), (1000, 50)], [(720, HW), (1000, HW + 1)], 720, 1000, 24, 40, 0.42)
    for sgn in (1, -1):
        kgroove(r, [(730, 10), (840, 10), (880, -10), (1000, -10)], sgn, HW, 1.6, 1.0)
    parts = [mat(bevel(r, 1.8, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(760, -56), (880, -60), (900, -20), (770, -18)], sgn, HW - 0.3, 2.8, M['od2'], ch=8))
        parts.append(kplate([(905, -58), (995, -56), (995, -18), (905, -20)], sgn, HW - 0.3, 1.8, M['od2'], ch=5, rim=1.6, depth=0.8))
        parts.append(kplate([(740, 18), (840, 18), (850, 40), (740, 40)], sgn, HW - 0.3, 2.2, M['od2'], ch=4))
        for cc in ((770, -40), (890, -40), (920, 30), (980, 30), (840, 30)):
            parts.append(kpin(cc, sgn, HW + 0.2, 2.6, M['steel']))
        parts.append(mat(bevel(box('sel', X(965), X(930), *yy(sgn, HW, HW + 3), Z(14), Z(4)), 0.6, 1), M['dark']))
    rl = [mat(bevel(box('rl', X(990), X(760), -11, 11, Z(-62), Z(-70)), 0.6, 1), M['dark'])]
    for k in range(int((990 - 768) / 13)):
        x = 768 + k * 13; rl.append(mat(box('rt', X(x + 7), X(x), -11, 11, Z(-70), Z(-76)), M['dark']))
    parts += rl
    return join('Receiver', parts)

def build_lower():
    """bullpup lower: thumbhole grip + big mag-well block with checkered pads"""
    out = smooth([(*P(x, y), f) for x, y, f in [(800, 44, 1), (1010, 48, 1), (1050, 120, 0), (1060, 200, 0), (1000, 214, 0), (930, 206, 0),
                                                 (900, 170, 0), (870, 120, 0), (835, 116, 0), (812, 80, 0)]], 2)
    l = rshell('Lower', out, 'Y', -HW + 4, HW - 4, R=7.0, crown=2.5, K=6)
    cut(l, prism('c', smooth(PP([(842, 60), (905, 62), (912, 106), (870, 112), (846, 96)]), 2), 'Y', -40, 40))     # thumbhole
    parts = [mat(l, M['od'])]
    for sgn in (1, -1):
        pd = [(925, 120), (1035, 118), (1045, 196), (995, 204), (940, 196)]
        parts.append(kplate(pd, sgn, HW - 4 + 2.0, 1.4, M['rubber'], ch=6))
        for i in range(14):
            for j in range(11):
                if (i + j) % 2: continue
                px, py = 928 + i * 8, 122 + j * 8
                if px > 1040 or py > 200: continue
                parts.append(mat(box('ck', X(px + 7), X(px), *yy(sgn, HW - 4 + 3.4, HW - 4 + 4.4), Z(py + 7), Z(py)), M['rubber']))
        parts.append(kplate([(816, 60), (840, 58), (850, 110), (826, 112)], sgn, HW - 4 + 1.6, 1.2, M['rubber'], ch=3))
    return join('Lower', parts)

def build_stock():
    out = smooth([(*P(x, y), f) for x, y, f in [(1000, -62, 1), (1150, -62, 1), (1168, -88, 1), (1196, -92, 1), (1212, 74, 1), (1176, 78, 0),
                                                 (1152, 34, 0), (1060, 30, 0), (1010, 48, 1)]], 2)
    s = rshell('Stock', out, 'Y', -HW + 4, HW - 4, R=6.0, crown=2.0, K=6)
    cut(s, prism('c', smooth(PP([(1060, -40), (1146, -40), (1160, 18), (1066, 20)]), 1), 'Y', -40, 40))
    parts = [mat(s, M['od'])]
    parts.append(mat(bevel(box('butt', X(1222), X(1208), -HW + 5, HW - 5, Z(-90), Z(76)), 1.6, 2), M['rubber']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('scr', X(1120), X(1060), *yy(sgn, HW - 4, HW - 1), Z(-40), Z(-30)), 0.8, 2), M['dark']))
        parts.append(mat(box('led', X(1150), X(1090), *yy(sgn, HW - 4.5, HW - 3.2), Z(-14), Z(-34)), M['dark']))
    return join('Stock', parts)

def build_optic():
    sz = Z(-112)
    prof = [(X(990), 0), (X(990), 18), (X(975), 21), (X(955), 21), (X(945), 15), (X(870), 15), (X(860), 17), (X(840), 23), (X(818), 23), (X(818), 0)]
    parts = [mat(lathe('Optic', prof, 40, (0, sz)), M['steel'])]
    parts.append(mat(cyl('lens', (0, sz), 20, X(821), X(817), 'X', 32), M['glass']))
    t = lathe('tur', [(0, 0), (0, 9), (12, 9), (14, 7), (14, 0)], 24)
    for v in t.data.vertices: v.co.x, v.co.y, v.co.z = X(905) + v.co.y, v.co.z, sz + 14 + v.co.x
    parts.append(mat(t, M['dark']))
    for x in (870, 950):
        parts.append(mat(bevel(box('rb', X(x + 10), X(x - 10), -12, 12, Z(-76), sz - 12), 1.0, 2), M['dark']))
    return join('Optic', parts)

def build_all():
    materials()
    O = {}
    O['Suppressor'] = build_suppressor(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); log('upper')
    O['Lower'] = build_lower(); O['Stock'] = build_stock(); O['Optic'] = build_optic(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(860, 50), (872, 50), (878, 66), (870, 84), (864, 82), (868, 66)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    O['Mag'] = mat(bevel(box('Mag', X(1040), X(940), -HW + 8, HW - 8, Z(200), Z(232)), 2.0, 2), M['dark'])
    O['Screen'] = join('Screen', [place(text_mesh('A 30/120', 26), lambda u, v: (X(1120) - u, HW - 0.8, Z(-35) + v)), place(text_mesh('A 30/120', 26), lambda u, v: (X(1120) + u, -HW + 0.8, Z(-35) + v))])
    mat(O['Screen'], M['orange'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('SERVICE MODEL C-6', 70, 800, 4, yS) + both('SN: CD-7734-F', 54, 660, 38, yS) + both('FOUNDRY UTILITARIAN', 50, 830, -38, HW + 2.8 + 0.15)
    for sgn in (1, -1):
        for k in range(2):
            ch = [(0, 0), (8, 0), (16, 12), (8, 24), (0, 24), (8, 12)]
            d.append(place(strip_mesh([(ch, [(0.5 * x + 4, 0.5 * y + 6) for x, y in ch])]), lambda u, v, k=k, s=sgn: (X(745 + k * 14) - u if s > 0 else X(745 + k * 14) + u, s * yS, Z(28) + v)))
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'ServiceModelC6', dict(Decals='Receiver', Screen='Stock'), {'Trigger': P3(864, 50), 'Mag': P3(990, 200)})

run(build_all, 'c6')
