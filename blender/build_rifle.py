# "MILITARY" 1974 assault rifle -- reuses the helpers / shaders / render / bake code of build_gun.py
# Run: blender -b --python build_rifle.py -- [render] [bake] [quick] [shots a,b]
import os, re
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
def _seg(a, b): return _src[_src.index(a):_src.index(b)]
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
exec(compile(_seg('def text_mesh(', 'def build_decals'), 'gun_decals', 'exec'))
_tail = _seg('# ------------------------------------------------------------------ cycles', 'O = build_all()')
for a, b in [("'renders'", "'renders', 'rifle'"), ("'game', 'assets'", "'game', 'assets_ar'"), ("'sidearm09.glb'", "'rifle.glb'"),
             ("target=(0.13, 0, -0.03)", "target=(0.175, 0, -0.03)"),
             ("light('key', (0.45, 0.55, 0.55), 0.6, 14)", "light('key', (1.2, 1.4, 1.4), 1.6, 100)"),
             ("light('fill', (-0.4, 0.6, 0.05), 0.8, 4)", "light('fill', (-1.0, 1.5, 0.1), 2.0, 28)"),
             ("light('rim', (0.1, -0.5, 0.4), 0.5, 8)", "light('rim', (0.3, -1.3, 1.0), 1.3, 56)")]:
    assert a in _tail, a
    _tail = _tail.replace(a, b)
_tail = re.sub(r"shots = \{.*?\}\n", "shots = SHOTS\n", _tail, flags=re.S)
exec(compile(_tail, 'gun_tail', 'exec'))

C0 = (0.175, 0, -0.03)
SHOTS = {'hero': ((1.35, 1.55, 0.28), C0), 'side': ((0.195, 2.2, -0.03), C0), 'rear': ((-1.15, 1.6, 0.55), C0),
         'right': ((1.4, -2.0, 0.45), C0), 'detail': ((0.6, 0.75, 0.2), (0.2, 0, -0.01))}
GROUPS = {'upper': ['Receiver', 'Handguard'], 'lower': ['Stock', 'Grip', 'Magazine', 'Trigger', 'Selector'],
          'attach': ['Barrel', 'Bolt', 'Sight', 'Case']}

def wood_custom(nt, c):
    g = nt.noise(nt.comb(nt.mul(c['x'], 0.012), nt.mul(c['y'], 0.35), nt.mul(c['z'], 0.9)), 0.16, 5, 0.62)
    rings = nt.math('SINE', nt.mul(g, 46.0))
    fine = nt.noise(nt.comb(nt.mul(c['x'], 0.05), c['y'], c['z']), 1.6, 3, 0.6)
    f = nt.mr(nt.add(rings, nt.mul(nt.sub(fine, 0.5), 0.9)), -0.55, 0.55)
    light = nt.mixc(nt.mr(c['n_big'], 0.35, 0.65), lin('#7b5230'), lin('#5e3a1c'))
    base = nt.mixc(f, lin('#1e1108'), light)
    return dict(base=base, bump=nt.add(nt.mul(rings, 0.05), nt.mul(nt.sub(fine, 0.5), 0.05)))

def cloth_custom(nt, c):
    k = 2 * pi / 1.5
    t = nt.sub(nt.mul(c['z'], 0.93), nt.mul(c['x'], 0.37))
    weave = nt.mul(nt.math('SINE', nt.mul(nt.add(c['x'], c['y']), k)), nt.math('SINE', nt.mul(t, k)))
    ph = nt.add(nt.add(nt.mul(t, 1 / 12.0), nt.mul(c['y'], 0.012)), nt.mul(nt.sub(c['n_med'], 0.5), 0.35))
    saw = nt.math('FRACT', ph)                              # each wrap ramps up, then drops at the overlap
    edge = nt.mr(saw, 0.0, 0.1)
    tone = nt.mixc(nt.mr(c['n_med'], 0.3, 0.7), lin('#66513a'), lin('#4b3a29'))
    base = nt.mixc(nt.sub(1.0, edge), nt.mixc(saw, tone, lin('#7a644a')), lin('#2a1f15'))
    return dict(base=base, bump=nt.add(nt.mul(weave, 0.13), nt.sub(nt.mul(saw, 0.9), nt.mul(nt.sub(1.0, edge), 0.6))))

M = {}
def build_materials():
    M['olive'] = worn('olive', '#4a4d38', '#3d402e', rough=0.55, edge=2.0, patch=0.97, scratch=1.0, dirt=0.9, seed=1)
    M['gun'] = worn('gunmetal', '#454749', '#303234', metal=1.0, rough=0.44, wear='#b0b2b4', wear_rough=0.26, edge=1.8, patch=0.85, scratch=1.0, dirt=0.7,
                    rust=0.3, pits=0.7, gouge=0.7, seed=5)
    M['barrel'] = worn('barrel', '#5a5c5e', '#404244', metal=1.0, rough=0.4, wear='#b8b9bb', wear_rough=0.25, edge=1.5, patch=0.8, scratch=1.0, dirt=0.6,
                       rust=0.35, pits=0.7, gouge=0.6, seed=6)
    M['dark'] = worn('darksteel', '#2a2b2c', '#202122', metal=0.85, rough=0.5, wear='#96968f', edge=1.2, patch=0.35, scratch=0.5, dirt=0.4, seed=7)
    M['mag'] = worn('magpoly', '#2f3131', '#252727', rough=0.6, wear='#7d807c', wear_metal=0.4, wear_rough=0.45, edge=1.5, patch=0.5, scratch=0.7, dirt=0.7, grain=0.04, seed=8)
    M['wood'] = worn('wood', '#5d3c20', rough=0.5, wear='#8a6a48', wear_metal=0.0, wear_rough=0.6, edge=1.0, patch=0.3, scratch=0.6, dirt=0.8, grain=0.03, custom=wood_custom, seed=9)
    M['cloth'] = worn('cloth', '#5b4733', '#463627', rough=0.9, wear='#7a6650', wear_metal=0.0, wear_rough=0.9, edge=0.3, patch=0.2, scratch=0.0, dirt=0.9, grain=0.1, custom=cloth_custom, seed=10)
    M['sight'] = worn('sight', '#4b4d46', '#3c3e38', rough=0.5, metal=0.4, edge=1.6, patch=0.6, scratch=0.6, dirt=0.6, seed=4)
    M['brass'] = worn('brass', '#b8964a', '#96783a', metal=1.0, rough=0.3, wear='#d8bf7a', wear_rough=0.22, edge=0.4, patch=0.2, scratch=0.3, dirt=0.4, seed=11)
    M['decal'] = simple('DECAL', '#d8d6ca', rough=0.62)
    M['glass'] = simple('GLASS', '#d8b040', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#ffb020', rough=0.4, emit='#ffa010')
    M['led'] = simple('LED', '#ffc820', rough=0.4, emit='#ffc010')
    for k in ('dot', 'led'): M[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0

BZ = 8.0                      # bore axis height
def yy(sgn, a, b): return (min(sgn * a, sgn * b), max(sgn * a, sgn * b))
def sstep(a, b, x): t = min(max((x - a) / (b - a), 0), 1); return t * t * (3 - 2 * t)

def loft(name, stations, n=28, e=0.55):
    """stations: (x, ztop, zbot, halfwidth) -> rounded-rectangle (superellipse) tube"""
    bm = bmesh.new(); rings = []
    for (x, zt, zb, hw) in stations:
        zc, hz = (zt + zb) / 2, (zt - zb) / 2; r = []
        for i in range(n):
            a = 2 * pi * (i + 0.5) / n; c, s = cos(a), sin(a)
            r.append(bm.verts.new((x, hw * abs(c) ** e * (1 if c >= 0 else -1), zc + hz * abs(s) ** e * (1 if s >= 0 else -1))))
        rings.append(r)
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1])
    return mk(name, bm)

def build_receiver():
    U = [(-17, -10), (17, -10), (19, -4), (19, 22), (14, 31), (-14, 31), (-19, 22), (-19, -4)]
    u = prism('Receiver', U, 'X', 0, 230)
    cut(u, cyl('c', (0, BZ), 13, 12, 232, 'X', 32), box('c', 120, 186, -25, -12, 2, 22), prism('c', [(-2, 34), (-2, 12), (24, 34)], 'Y', -25, 25))
    parts = [mat(bevel(u, 1.6, 3), M['olive'])]
    L = [(8, -8, 1), (224, -8, 1), (224, -30), (206, -50, 1), (198, -66, 1), (112, -66, 1), (108, -46), (96, -39, 1), (20, -39, 1), (8, -30)]
    l = prism('lower', smooth(L, 1), 'Y', -16, 16)
    cut(l, prism('c', [(120, -72), (192, -72), (190, -18), (122, -18)], 'Y', -10.2, 10.2),
        prism('c', [(17, -52), (17, -70), (10, -70)], 'X', 100, 230), prism('c', [(-17, -52), (-10, -70), (-17, -70)], 'X', 100, 230))
    parts.append(mat(bevel(l, 1.6, 3), M['olive']))
    for sgn in (1, -1):
        pl = prism('plate', [(50, 0), (226, 0), (226, 21.5), (60, 21.5)], 'Y', *yy(sgn, 18.7, 20.6))
        if sgn > 0: cut(pl, prism('c', stadium(116, 11.2, 124, 7), 'Y', 17, 22))
        parts.append(mat(bevel(pl, 0.6, 2), M['gun']))
        for x0 in (66, 182):
            parts.append(mat(bevel(box('brk', x0, x0 + 10, *yy(sgn, 20.2, 22.2), -7, 24), 0.6, 2), M['gun']))
        parts.append(mat(bevel(prism('lp', [(130, -14), (216, -14), (216, -30), (202, -46), (130, -46)], 'Y', *yy(sgn, 15.7, 17.0)), 0.6, 2), M['olive']))
        parts.append(mat(bevel(box('tag', 60, 104, *yy(sgn, 15.8, 16.8), -30, -22), 0.4, 1), M['gun']))
        for (c, r) in (((30, -18), 2.6), ((108, -14), 2.4), ((214, -2), 2.6), ((16, 10), 2.2), ((200, 25), 1.8)):
            parts.append(screw('pin', c, r, *yy(sgn, 15.5 if c[1] < -8 else 18.6, 17.0 if c[1] < -8 else 20.0 if c[0] < 50 else 21.4), M['dark']))
    rail = box('rail', 18, 216, -10.5, 10.5, 30.3, 36)
    cut(rail, *[box('c', 24 + 10 * i, 28 + 10 * i, -12, 12, 33.6, 38) for i in range(19)])
    parts.append(mat(bevel(rail, 0.3, 1), M['dark']))
    go = smooth([(106, -38, 1), (24, -38, 1), (20, -47), (24, -65), (37, -73), (86, -73), (100, -63), (108, -49)], 2)
    g = prism('guard', go, 'Y', -5.5, 5.5)
    cut(g, prism('c', smooth([(99, -41), (30, -41), (26, -49), (29, -62), (40, -67.5), (83, -67.5), (94, -60), (101, -49)], 2), 'Y', -8, 8))
    parts.append(mat(bevel(g, 1.4, 3), M['olive']))
    parts.append(mat(bevel(box('magcatch', 103, 111, -6, 6, -64, -45), 0.8, 2), M['dark']))
    parts.append(mat(bevel(prism('rs', [(22, 35.5), (36, 35.5), (34, 44), (24, 44)], 'Y', -7, 7), 0.5, 2), M['dark']))
    parts.append(mat(bevel(box('trun', 224, 233, -20, 20, -10.5, 30), 1.2, 3), M['gun']))
    for sgn in (1, -1):
        for x in range(64, 224, 16):
            for z in (3.0, 18.6):
                parts.append(mat(cyl('rv', (x, z), 1.2, *yy(sgn, 20.3, 21.4), 'Y', 10), M['dark']))
        parts.append(mat(bevel(prism('td', [(12, -12), (27, -12), (23, -25), (12, -25)], 'Y', *yy(sgn, 15.7, 17.4)), 0.5, 2), M['gun']))
        parts.append(mat(bevel(box('rib', 132, 214, *yy(sgn, 16.8, 17.7), -19, -16.5), 0.3, 1), M['olive']))
    parts.append(ribbed('dc', 188, 221, 3.5, 18, 20.4, 21.7, 8, M['dark']))
    parts.append(ribbed('br', 111, 127, -21, -11.5, 15.7, 17.9, 4, M['dark'], vertical=False))
    parts.append(mat(bevel(box('lever', 30, 52, -22.4, -20.4, 4, 9), 0.5, 2), M['dark']))
    parts.append(mat(bevel(prism('ej', [(118, 0), (188, 0), (188, 23), (126, 23)], 'Y', -21.6, -20.4), 0.5, 2), M['gun']))
    return join('Receiver', parts)

def hg(x):
    s1, s3 = sstep(232, 290, x), sstep(500, 560, x)
    return (34.0 - 7.0 * (x - 232) / 328, -26 - 16 * s1 + 8 * s3, 25.5 + 15.5 * sstep(232, 262, x) - 6.0 * s3)

def build_handguard():
    xs = [232 + 328 * i / 56 for i in range(57)]
    h = loft('Handguard', [(x,) + hg(x) for x in xs])
    cutters = [cyl('c', (0, BZ), 13.5, 225, 570, 'X', 32), box('c', 225, 570, -6.5, 6.5, 18, 30),
               prism('c', stadium(356, 15, 52, 10), 'Y', -32, 32), prism('c', stadium(424, 15, 52, 10), 'Y', -32, 32),
               prism('c', [(540, 48), (570, 48), (570, 14)], 'Y', -30, 30)]
    for i in range(14):
        x0 = 306 + 10 * i; zb = hg(x0 + 2)[1]
        cutters.append(box('c', x0, x0 + 4.5, -32, 32, zb - 5, zb + 3.0))
    cut(h, *cutters)
    parts = [mat(bevel(h, 0.8, 2, 40), M['olive'])]
    for sgn in (1, -1):
        for c in ((300, -6), (500, 2)):
            parts.append(screw('hs', c, 2.8, *yy(sgn, 23.0, 25.8), M['dark']))
    parts.append(mat(bevel(box('cap', 556, 563, -15, 15, -15, 22), 1.5, 3), M['gun']))
    return join('Handguard', parts)

def build_barrel():
    prof = [(225, 0), (225, 9.5), (530, 9.5), (532, 8.2), (598, 8.2), (598, 9.8), (603, 11), (609, 11), (611, 9.2), (617, 9.2), (619, 12), (627, 12),
            (629, 9.8), (635, 9.8), (637, 12.6), (650, 12.6), (652, 11), (652, 6), (640, 6), (640, 0)]
    parts = [mat(lathe('Barrel', prof, 32, (0, BZ)), M['barrel'])]
    parts.append(mat(lathe('gas', [(200, 0), (200, 5.2), (548, 5.2), (548, 0)], 16, (0, BZ + 18)), M['barrel']))
    gb = bevel(prism('gb', [(-8.5, -3), (8.5, -3), (8.5, 24), (5, 33), (-5, 33), (-8.5, 24)], 'X', 540, 562), 1.6, 3)
    fs = prism('fs', [(545, 32), (558, 32), (555, 46), (548, 46)], 'Y', -6, 6)
    parts.append(mat(lathe('rod', [(500, 0), (500, 2.2), (606, 2.2), (608, 3.2), (612, 3.2), (612, 0)], 12, (0, BZ - 14)), M['barrel']))
    parts.append(mat(bevel(box('lug', 566, 576, -4, 4, BZ - 18, BZ - 8), 0.8, 2), M['gun']))
    for i in range(6):
        a = i * pi / 3
        parts.append(mat(cyl('port', (13 * cos(a), BZ + 13 * sin(a)), 1.6, 640, 648, 'X', 8), M['dark']))
    return join('Barrel', parts)

def build_bolt():
    b = cyl('Bolt', (0, BZ), 12.2, 62, 200, 'X', 32)
    cut(b, box('c', 110, 190, -14, -9.8, BZ - 4, BZ + 5))
    parts = [mat(bevel(b, 0.6, 2), M['barrel'])]
    parts.append(mat(bevel(box('arm', 150, 172, 10, 22, 8.6, 13.8), 0.5, 2), M['gun']))
    parts.append(ribbed('handle', 148, 176, 6.5, 16, 21.6, 26.5, 7, M['dark']))
    return join('Bolt', parts)

def build_magazine():
    m = prism('Magazine', [(124, -20), (188, -20), (194, -150), (128, -150)], 'Y', -9.6, 9.6)
    parts = [mat(bevel(m, 1.6, 3), M['mag'])]
    for sgn in (1, -1):
        for (xa, xb) in ((132, 150), (156, 186)):
            pn = prism('rib', [(xa, -72), (xb, -72), (xb + 3.5, -144), (xa + 3.5, -144)], 'Y', *yy(sgn, 9.2, 10.8))
            parts.append(mat(bevel(pn, 0.6, 2), M['mag']))
        parts.append(mat(bevel(prism('v', [(160, -80), (184, -80), (172, -100)], 'Y', *yy(sgn, 10.4, 11.3)), 0.3, 1), M['mag']))
    base = prism('base', [(118, -146), (200, -146), (203, -152), (203, -166), (196, -171), (124, -171), (118, -164)], 'Y', -12.5, 12.5)
    parts.append(mat(bevel(base, 1.8, 3), M['mag']))
    for sgn in (1, -1):
        for i in range(6):
            z = -40 - 5.2 * i
            parts.append(mat(prism('hr', [(128, z), (186, z), (186.2, z - 2.6), (128.2, z - 2.6)], 'Y', *yy(sgn, 9.3, 10.6)), M['mag']))
        parts.append(mat(bevel(box('plate', 136, 150, *yy(sgn, 10.6, 11.4), -136, -112), 0.3, 1), M['dark']))
    parts.append(mat(bevel(prism('spine', [(186.5, -30), (191, -30), (197, -148), (192.5, -148)], 'Y', -5, 5), 0.8, 2), M['mag']))
    parts.append(mat(bevel(box('lip', 108, 124, -8, 8, -160, -150), 1.2, 2), M['mag']))
    parts.append(mat(bevel(box('clip', 146, 186, -13.3, 13.3, -158, -151), 0.8, 2), M['dark']))
    mg = join('Magazine', parts)
    for v in mg.data.vertices:
        if v.co.z < -20: v.co.x = 124 + (v.co.x - 124) * 1.12 + 0.2 * (-20 - v.co.z)
    return mg

def build_grip():
    st = []
    for i in range(15):
        t = 112 * i / 14; k = t / 112
        st.append((t, 21 + 3 * k + 3 * sin(pi * k), -20 - 6 * k, 15.5 + 1.5 * sin(pi * k)))
    g = loft('Grip', st, 24, 0.7)
    G0 = (10.0, -32.0); d = (-0.27, -0.963); f = (0.963, -0.27)
    for v in g.data.vertices:
        t, s = v.co.x, v.co.z
        v.co.x = G0[0] + t * d[0] + s * f[0]; v.co.z = G0[1] + t * d[1] + s * f[1]
    return mat(g, M['cloth'])

def build_stock():
    S = [(2, 29, 1), (-50, 27), (-275, 21, 1), (-286, 10), (-286, -106, 1), (-274, -114), (-60, -104), (-30, -96), (-22, -78), (-16, -32), (2, -32, 1)]
    s = prism('Stock', smooth(S, 2), 'Y', -16, 16)
    cut(s, prism('c', smooth([(-118, -4, 1), (-212, -4, 1), (-212, -46, 1), (-118, -46, 1)], 2), 'Y', -19, 19),
        prism('c', smooth([(-48, -40, 1), (-96, -40, 1), (-205, -90, 1), (-52, -90, 1)], 2), 'Y', -19, 19))
    parts = [mat(bevel(s, 4.2, 4, 40), M['wood'])]
    for (x0, za, zb) in ((-60, -42, 29.5), (-234, -2.5, 24)):
        parts.append(mat(bevel(box('band', x0, x0 + 9, -17.2, 17.2, za, zb), 0.7, 2), M['barrel']))
    parts.append(mat(bevel(box('butt', -291, -284.5, -16.5, 16.5, -110, 16), 1.2, 3), M['barrel']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('brk', [(-222, -28), (-254, -28), (-254, -44), (-222, -44), (-215, -36)], 'Y', *yy(sgn, 15.6, 17.2)), 0.5, 2), M['barrel']))
        parts.append(screw('bs', (-243, -36), 2.6, *yy(sgn, 17.0, 18.2), M['dark']))
        parts.append(screw('bs', (-55.5, -6), 2.2, *yy(sgn, 17.0, 18.2), M['dark']))
    parts.append(mat(bevel(box('sl', -150, -128, -3, 3, -86, -78), 1.0, 2), M['barrel']))
    return join('Stock', parts)

def build_sight():
    parts = [mat(bevel(box('base', 118, 186, -11.5, 11.5, 35.6, 40.5), 0.6, 2), M['dark']),
             mat(bevel(prism('body', [(120, 40), (160, 40), (160, 53), (132, 53), (120, 46)], 'Y', -13, 13), 1.4, 3), M['sight'])]
    hood = prism('hood', [(-14.5, 48), (14.5, 48), (14.5, 68), (9.5, 76), (-9.5, 76), (-14.5, 68)], 'X', 156, 177)
    cut(hood, prism('c', [(-11.5, 53), (11.5, 53), (11.5, 66.5), (7.6, 72.6), (-7.6, 72.6), (-11.5, 66.5)], 'X', 150, 180),
        prism('c', [(154, 78), (154, 62), (164, 78)], 'Y', -16, 16))
    parts.append(mat(bevel(hood, 0.9, 3), M['sight']))
    for sgn in (1, -1):
        for c in ((126, 45), (152, 45), (169, 51)):
            parts.append(screw('ss', c, 1.9, *yy(sgn, 12.6, 14.2), M['dark']))
        parts.append(mat(bevel(box('clamp', 134, 150, *yy(sgn, 11, 13.8), 35, 39.5), 0.5, 2), M['dark']))
    top = cyl('dial', (140, 0), 4.6, 52.5, 55, 'Z', 24)
    cut(top, box('c', 134, 146, -0.4, 0.4, 54.2, 56)); parts.append(mat(bevel(top, 0.3, 1), M['dark']))
    return join('Sight', parts)

def quad(x0, x1, z0, z1):
    c = ((x0 + x1) / 2, (z0 + z1) / 2)
    return ([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [c, c, c, c])

exec(open(os.path.join(_dir, 'rifle_detail.py'), encoding='utf8').read())

def build_all():
    build_materials()
    O = {}
    O['Receiver'] = build_receiver(); log('receiver')
    O['Handguard'] = build_handguard(); log('handguard')
    O['Barrel'] = build_barrel()
    O['Bolt'] = build_bolt()
    O['Magazine'] = build_magazine(); log('mag')
    O['Grip'] = build_grip()
    O['Stock'] = build_stock(); log('stock')
    T = [(66, -38), (64, -50), (58, -62), (56, -68), (59, -69), (65, -61), (70, -50), (72, -38)]
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(T, 2), 'Y', -3.2, 3.2), 0.9, 3), M['dark'])
    sel = [mat(bevel(cyl('sd', (40, 6), 6, 18.8, 21, 'Y', 24), 0.4, 2), M['dark']),
           mat(bevel(prism('sl', [(40, 9.2), (40, 2.8), (62, 4.4), (62, 7.6)], 'Y', 20.2, 22), 0.5, 2), M['dark'])]
    O['Selector'] = join('Selector', sel)
    O['Sight'] = build_sight(); log('sight')
    O['Case'] = mat(lathe('Case', [(0, 0), (0, 6.6), (1.6, 6.6), (2.2, 5.6), (3.2, 6.6), (42, 6.4), (48, 5.2), (56, 5.2), (56, 4.6), (4, 4.6), (4, 0)], 20), M['brass'])
    for o in O.values(): normals(o)
    lens_in = [(-11.6, 53), (11.6, 53), (11.6, 66.5), (7.7, 72.6), (-7.7, 72.6), (-11.6, 66.5)]
    O['OpticLens'] = mat(prism('OpticLens', lens_in, 'X', 166, 166.8), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, 62), 0.8, 165.6, 165.7, 'X', 12), M['dot']),
                                       mat(box('r', 165.6, 165.7, -5, -2, 61.7, 62.3), M['dot']), mat(box('r', 165.6, 165.7, 2, 5, 61.7, 62.3), M['dot'])])
    for i, x0 in enumerate((150, 163, 176)):
        O['OpticLed%d' % (i + 1)] = mat(bevel(box('led', x0, x0 + 7, 20.5, 21.2, 24.5, 27.5), 0.2, 1), M['led'])
    O['OpticLed4'] = mat(bevel(box('led', 24, 31, 18.9, 19.6, 3, 9), 0.2, 1), M['led'])
    yU, yL, yH = 19.15, 17.1, 22.7
    lg = strip_mesh([gear((0, 0), 12, 9.6, 8.2, 12), quad(-5, -2.6, -6, 0), quad(-1.2, 1.2, -6, 4.5), quad(2.6, 5, -6, 1.8), quad(-6, 6, -7.4, -6.4)])
    d = [place(lg, lambda u, v: (172 - u, yL, -30 + v)),
         place(text_mesh('CITY ARMORY', 40), lambda u, v: (30 - u, yU, 16 + v)), place(text_mesh('MASS-PROD', 33), lambda u, v: (30 - u, yU, -3 + v)),
         place(text_mesh('TORQUE 25 N-M / DO NOT OIL', 38), lambda u, v: (82 - u, 16.95, -26 + v))]
    O['Decal_Receiver'] = join('Decal_Receiver', d)
    yH = 25.6
    h = [place(text_mesh('MODEL C-G / PROD-UTIL', 66), lambda u, v: (282 - u, yH, 13 + v)),
         place(text_mesh('SN: DK-6784-B', 42), lambda u, v: (294 - u, yH, 5 + v)),
         place(text_mesh('CAL: 12.7mm E-AUTO', 58), lambda u, v: (286 - u, yH, -3 + v))]
    O['Decal_Handguard'] = join('Decal_Handguard', h)
    sg = strip_mesh([gear((0, 0), 9, 7.2, 6.0, 10), gear((0, 0), 3.4, 2.6, 1.4, 6)])
    O['Decal_Stock'] = place(sg, lambda u, v: (-240 - u, 16.15, -72 + v))
    for n in ('Sight', 'OpticLens', 'OpticDot'):
        for v in O[n].data.vertices:
            v.co.x = 150 + (v.co.x - 150) * 1.3; v.co.y *= 1.3; v.co.z = 36 + (v.co.z - 36) * 1.3
    for n, o in O.items(): o.name = n; o.data.name = n
    def origin(n, p):
        p = Vector(p)
        for v in O[n].data.vertices: v.co -= p
        O[n].location = p
    origin('Trigger', (69, 0, -38)); origin('Selector', (40, 0, 6)); origin('Magazine', (156, 0, -40))
    O['Case'].location = Vector((60, -90, -190))
    for o in O.values():
        for v in o.data.vertices: v.co *= 0.001
        o.location *= 0.001
    root = bpy.data.objects.new('Military', None); COL.objects.link(root)
    par = dict(OpticLens='Sight', OpticDot='Sight', Decal_Receiver='Receiver', Decal_Handguard='Handguard', Decal_Stock='Stock')
    for i in range(4): par['OpticLed%d' % (i + 1)] = 'Receiver'
    for n, o in O.items(): o.parent = O[par[n]] if n in par else root
    bpy.context.view_layer.update()
    log('TRIANGLES', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values()))
    return O

O = build_all()
exec(open(os.path.join(_dir, 'conform.py'), encoding='utf8').read())
exec(open(os.path.join(_dir, 'rifle_reshape.py'), encoding='utf8').read())
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'military.blend'))
if 'render' in ARGS:
    O['Case'].hide_render = True
    render_shots('quick' in ARGS)
    O['Case'].hide_render = False
if 'bake' in ARGS:
    bake_all(O, 1024 if 'quick' in ARGS else 2048)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'military_baked.blend'))
log('DONE')
