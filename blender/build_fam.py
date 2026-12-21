# "FUSION-ACCEL CORP-PATENT MARK V" twin-coil accelerator (series 3, #13). Ref: refs/series3/14.jpg (3/4 view -> profile designed in mm).
# Units: px = mm, py = -z, upper bore z = 0, lower bore py 112. Rounded build: superellipse lofts, swelled grip, finned sinks.
# Run: blender -b --python build_fam.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'fam', 'assets_fa', 'fam.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.44, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.35, 1.25, 0.45), C0), 'side': (rel(0.0, 2.35, 0.0), C0), 'rear': (rel(-1.3, 1.5, 0.55), C0),
         'right': (rel(1.4, -1.85, 0.4), C0), 'detail': (rel(0.3, 0.7, 0.12), (-0.25, 0, -0.05))}
GROUPS = {'upper': ['Receiver', 'Sinks', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock'], 'attach': ['Barrels', 'Coils', 'Mag', 'Trigger', 'Optic']}
HW = 30.0
LZ = 112
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['gm'] = worn('fam_gm', '#4a4c4e', '#3c3e40', metal=0.6, rough=0.45, wear='#a6a8aa', edge=2.4, patch=0.9, scratch=1.1, dirt=1.0, pits=0.3, seed=141)
    M['fin'] = worn('fam_fin', '#3a3b3c', '#2c2d2e', metal=0.9, rough=0.4, wear='#b4b5b6', wear_rough=0.25, edge=3.0, patch=0.9, scratch=1.2, dirt=1.2, rust=0.3, pits=0.4, seed=143)
    M['or'] = worn('fam_or', '#b25a24', '#94491c', metal=0.2, rough=0.5, wear='#d8a080', edge=1.6, patch=0.6, scratch=0.8, dirt=0.8, seed=145)
    M['glowcu'] = simple('GLOWCOPPER', '#e07a40', metal=0.8, rough=0.3, emit='#ff6a20')
    M['glowcu'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.6
    M['amber'] = simple('AMBERDOT', '#ffa030', rough=0.4, emit='#ff9020')

def build_barrels():
    parts = []
    for bz in (0, LZ):
        parts.append(mat(lathe('br', [(X(-4), 9), (X(-4), 20), (X(4), 22), (X(26), 22), (X(30), 18), (X(44), 18), (X(48), 21), (X(60), 21), (X(64), 15),
                                      (X(340), 15), (X(340), 9)], 40, (0, Z(bz))), M['fin']))
        for x in (80, 330): parts.append(mat(lathe('cl', [(X(x - 6), 0), (X(x - 6), 22), (X(x + 6), 22), (X(x + 6), 0)], 32, (0, Z(bz))), M['gm']))
    return join('Barrels', parts)

def build_coils():
    parts = []
    for bz, n in ((0, 16), (LZ, 18)):
        parts.append(mat(helix(X(322), X(90), 21, n, 2.6, Z(bz), 0, 600), M['glowcu']))
        parts.append(mat(helix(X(318), X(94), 17, n + 4, 1.4, Z(bz), 0, 600), M['copper']))
    for sgn in (1, -1):                    # loose leads into the receiver
        for k in range(4):           # tight bundles from each coil tail into the receiver throat
            y = sgn * (10 + k * 3.4)
            parts.append(mat(sweep_pts([(X(316 - k * 6), y, Z(14)), (X(338), y, Z(18 + k * 3)), (X(352), y, Z(26 + k * 4)), (X(372), y, Z(30 + k * 4))], 1.7), M['copper']))
            parts.append(mat(sweep_pts([(X(316 - k * 6), y, Z(LZ - 14)), (X(338), y, Z(LZ - 18 - k * 3)), (X(352), y, Z(LZ - 30 - k * 4)), (X(372), y, Z(LZ - 36 - k * 4))], 1.7), M['copper']))
        for bz, zz in ((0, 22), (LZ, LZ - 30)):
            parts.append(mat(bevel(box('clp', X(350), X(340), *yy(sgn, 8, 22), Z(zz + 10), Z(zz - 6)), 0.8, 2), M['dark']))
    return join('Coils', parts)

def sweep_pts(pts, r, n=8, seg=10):
    P_ = [Vector(p) for p in pts]; S = []
    for i in range(len(P_) - 1):
        p0, p1, p2, p3 = P_[max(i - 1, 0)], P_[i], P_[i + 1], P_[min(i + 2, len(P_) - 1)]
        for k in range(seg):
            t = k / seg
            S.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    S.append(P_[-1]); bm = bmesh.new(); rings = []
    for i, c in enumerate(S):
        tg = (S[min(i + 1, len(S) - 1)] - S[max(i - 1, 0)]).normalized()
        a = tg.cross(Vector((0, 1, 0)))
        if a.length < 1e-4: a = tg.cross(Vector((0, 0, 1)))
        a.normalize(); b = tg.cross(a)
        rings.append([bm.verts.new(c + r * (a * cos(2 * pi * k / n) + b * sin(2 * pi * k / n))) for k in range(n)])
    for p, q in zip(rings, rings[1:]):
        for k in range(n): bm.faces.new((p[k], p[(k + 1) % n], q[(k + 1) % n], q[k]))
    return mk('sw', bm)

def fin(x, t, ztop, zbot, hw, ch):
    pts = [(-hw + ch, ztop), (hw - ch, ztop), (hw, ztop - ch), (hw, zbot + ch), (hw - ch, zbot), (-hw + ch, zbot), (-hw, zbot + ch), (-hw, ztop - ch)]
    bm = bmesh.new()
    a = [bm.verts.new((X(x), y, z)) for y, z in pts]; b = [bm.verts.new((X(x + t), y, z)) for y, z in pts]
    bm.faces.new(a[::-1]); bm.faces.new(b)
    for i in range(8): j = (i + 1) % 8; bm.faces.new((a[i], a[j], b[j], b[i]))
    return mk('fin', bm)

def build_sinks():
    parts = []
    for k in range(22):            # upper fin stack, sits over the upper coil
        x = 40 + k * 13
        parts.append(mat(bevel(fin(x, 7, Z(-74), Z(-14), 26, 9), 0.8, 1), M['fin']))
    for k in range(17):            # lower fin stack, under the lower coil
        x = 70 + k * 13
        parts.append(mat(bevel(fin(x, 7, Z(LZ + 16), Z(LZ + 72), 26, 9), 0.8, 1), M['fin']))
    parts.append(mat(bevel(box('sp', X(330), X(40), -6, 6, Z(-20), Z(-60)), 1.0, 1), M['fin']))
    parts.append(mat(bevel(box('sp2', X(296), X(70), -6, 6, Z(LZ + 66), Z(LZ + 22)), 1.0, 1), M['fin']))
    parts.append(mat(bevel(box('cap', X(52), X(16), -28, 28, Z(-72), Z(-16)), 3.0, 3), M['fin']))
    return join('Sinks', parts)

def build_receiver():
    r = plof('Receiver', [(330, -66), (480, -70), (640, -62), (660, -50)], [(330, 52), (500, 56), (660, 50)], [(330, HW - 2), (380, HW), (660, HW)], 330, 660, 30, 36, 0.6)
    cut(r, box('c', X(372), X(320), -40, 40, Z(64), Z(-50)))          # coil throat
    for sgn in (1, -1):
        kgroove(r, [(400, -66), (400, 52)], sgn, HW, 1.6, 1.1)
    parts = [mat(bevel(r, 3.0, 3), M['gm'])]
    parts.append(mat(box('back', X(372), X(360), -26, 26, Z(64), Z(-50)), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(rshell('str', smooth(PP([(404, -2), (600, -14), (632, -50), (646, -48), (612, -4), (404, 6)]), 1), 'Y', *yy(sgn, HW - 0.4, HW + 1.6), R=0.8, K=3), M['or']))
        parts.append(mat(rshell('slp', smooth(PP([(470, -44), (560, -44), (560, -16), (470, -16)]), 1), 'Y', *yy(sgn, HW - 1, HW + 3), R=2.0, crown=0.5, K=3), M['dark']))
        parts.append(mat(bevel(box('chh', X(500), X(472), *yy(sgn, HW + 2, HW + 7), Z(-22), Z(-38)), 1.0, 2), M['gm']))
        parts.append(kplate([(340, -62), (396, -62), (396, -10), (340, -10)], sgn, HW - 2.3, 1.2, M['gm'], ch=6))
        for cc in ((410, 40), (640, 40), (420, -56), (640, -40)): parts.append(kpin(cc, sgn, HW + 0.1, 2.6, M['dark']))
    parts += [mat(bevel(box('rl', X(640), X(400), -12, 12, Z(-70), Z(-78)), 0.6, 1), M['dark'])]
    for k in range(int((632 - 406) / 14)):
        x = 406 + k * 14; parts.append(mat(bevel(box('rt', X(x + 8), X(x), -12, 12, Z(-78), Z(-84)), 0.4, 1), M['dark']))
    return join('Receiver', parts)

def build_lower():
    l = plof('Lower', [(300, 52), (660, 52)], [(300, 150), (320, 170), (500, 172), (600, 160), (660, 150)], [(300, HW - 2), (360, HW), (660, HW)], 300, 660, 30, 36, 0.6)
    cut(l, box('c', X(372), X(290), -40, 40, Z(132), Z(40)))               # lower coil throat
    parts = [mat(bevel(l, 2.4, 3), M['gm'])]
    for sgn in (1, -1):
        for k in range(5): cut(parts[0], prism('c', stadium(X(392 + k * 26), Z(150), 18, 10), 'Y', *yy(sgn, HW - 3, HW + 6)))
        parts.append(mat(rshell('str', smooth(PP([(380, 166), (600, 156), (604, 162), (384, 172)]), 1), 'Y', *yy(sgn, HW - 0.6, HW + 1.2), R=0.6, K=3), M['or']))
        for cc in ((392, 70), (520, 70)): parts.append(kpin(cc, sgn, HW + 0.1, 2.6, M['dark']))
    return join('Lower', parts)

def build_mag():
    m = prism('Mag', smooth(PP([(512, 160), (590, 160), (594, 300), (582, 330), (514, 330), (508, 300)]), 2), 'Y', -18, 18)
    parts = [mat(bevel(m, 2.4, 3), M['gm'])]
    for sgn in (1, -1):
        parts.append(mat(rshell('ms', smooth(PP([(510, 266), (594, 254), (594, 270), (510, 282)]), 1), 'Y', *yy(sgn, 17.5, 19.5), R=0.8, K=3), M['or']))
        for k in range(4): kgroove(parts[0], [(520, 180 + k * 14), (584, 180 + k * 14)], sgn, 18, 1.4, 1.0)
    parts.append(mat(bevel(box('bp', X(598), X(504), -20, 20, Z(342), Z(328)), 2.0, 3), M['dark']))
    return join('Mag', parts)

def build_grip():
    g = rshell('Grip', smooth(PP([(600, 150), (660, 150), (700, 170), (712, 300), (690, 318), (650, 318), (640, 300), (612, 200)]), 3), 'Y', -24, 24, R=6.0, crown=3.0, K=5)
    cut(g, prism('c', smooth(PP([(660, 176), (692, 186), (698, 282), (668, 286), (648, 210)]), 3), 'Y', -40, 40))
    parts = [mat(g, M['gm'])]
    pg = prism('pg', smooth(PP([(612, 150), (650, 150), (668, 300), (642, 306), (628, 200)]), 2), 'Y', -16, 16)
    swell(pg, 640, 230, 30, 80, 0.85, 0.3)
    parts.append(mat(bevel(pg, 4.0, 4), M['rubber']))
    gd = prism('guard', smooth(PP([(560, 150), (566, 196), (598, 206), (612, 150)]), 1), 'Y', -6, 6)
    cut(gd, prism('c', smooth(PP([(572, 150), (576, 188), (600, 194), (604, 150)]), 1), 'Y', -9, 9))
    parts.append(mat(bevel(gd, 1.8, 3), M['gm']))
    return join('Grip', parts)

def build_stock():
    parts = [mat(lathe('tube', [(X(650), 0), (X(650), 15), (X(820), 15), (X(820), 0)], 32, (0, Z(-20))), M['dark'])]
    parts.append(mat(lathe('cast', [(X(650), 0), (X(650), 24), (X(668), 24), (X(684), 18), (X(684), 0)], 32, (0, Z(-20))), M['gm']))
    s = rshell('Stock', smooth(PP([(740, -58), (880, -60), (896, -50), (896, 120), (870, 132), (850, 120), (830, 40), (790, 30), (760, 50), (740, 10)]), 2), 'Y', -22, 22, R=4.0, crown=2.0, K=4)
    cut(s, prism('c', smooth(PP([(796, 10), (850, 0), (860, 90), (850, 100), (830, 30)]), 2), 'Y', -40, 40))
    for sgn in (1, -1): cut(s, prism('c', smooth(PP([(764, -40), (860, -42), (860, -22), (770, -20)]), 1), 'Y', *yy(sgn, 18, 30)))
    parts.append(mat(s, M['gm']))
    parts.append(mat(bevel(box('butt', X(910), X(896), -21, 21, Z(132), Z(-60)), 2.4, 3), M['rubber']))
    return join('Stock', parts)

def build_optic():
    o = plof('Optic', [(470, -126), (488, -136), (560, -136), (576, -116)], [(462, -86), (590, -86)], [(462, 22), (590, 24)], 462, 590, 12, 32, 0.45)
    cut(o, box('c', X(596), X(456), -15, 15, Z(-94), Z(-126)))
    parts = [mat(bevel(o, 1.6, 3), M['gm'])]
    globals()['_VLENS'] = mat(cyl('lens', (0, Z(-110)), 14, X(474), X(472), 'X', 4), M['glass'])
    tri = [(0, 6), (5.5, -4), (-5.5, -4)]
    parts.append(mat(place(strip_mesh([(tri, [(0.65 * x, 0.65 * y - 0.5) for x, y in tri])]), lambda u, v: (X(476), u, Z(-110) + v)), M['amber']))
    parts.append(mat(bevel(box('mnt', X(580), X(470), -16, 16, Z(-80), Z(-88)), 0.8, 2), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('kn', P(540, -96), 6, *yy(sgn, 22, 27), 'Y', 20), 0.6, 2), M['dark']))
        for cc in ((500, -90), (580, -90)): parts.append(kpin(cc, sgn, 23.1, 2.0, M['dark']))
    return join('Optic', parts)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Coils'] = build_coils(); O['Sinks'] = build_sinks(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['OpticLens'] = _VLENS; log('upper')
    O['Lower'] = build_lower(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(584, 152), (594, 152), (600, 168), (594, 188), (586, 186), (590, 168)]), 1), 'Y', -2.8, 2.8), 0.6, 2), M['dark'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('FUSION-ACCEL', 122, 486, 22) + both('CORP-PATENT', 112, 480, 42) + both('MARK V', 62, 452, 62)
    d += both('CORP', 22, 612, -36, HW + 0.15) + both('TECH', 22, 612, -24, HW + 0.15)
    d += [place(strip_mesh([gear((0, 0), 9, 7.4, 4.5, 10)]), lambda u, v: (X(588) - u, yS, Z(-30) + v)),
          place(strip_mesh([gear((0, 0), 9, 7.4, 4.5, 10)]), lambda u, v: (X(588) + u, -yS, Z(-30) + v))]
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'FusionAccelMk5', dict(Decals='Receiver'), {'Trigger': P3(588, 152), 'Mag': P3(550, 160)})

run(build_all, 'fam')
