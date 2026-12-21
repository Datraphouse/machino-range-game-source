# "RAMPAGER" 1974 sniper rifle -- reuses the helpers / shaders / render / bake code of build_gun.py
# Run: blender -b --python build_sniper.py -- [render] [bake] [quick] [shots a,b]
import os, re
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
def _seg(a, b): return _src[_src.index(a):_src.index(b)]
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
exec(compile(_seg('def text_mesh(', 'def build_decals'), 'gun_decals', 'exec'))
_tail = _seg('# ------------------------------------------------------------------ cycles', 'O = build_all()')
for a, b in [("'renders'", "'renders', 'sniper'"), ("'game', 'assets'", "'game', 'assets_sn'"), ("'sidearm09.glb'", "'sniper.glb'"),
             ("target=(0.13, 0, -0.03)", "target=(0.23, 0, 0.0)"),
             ("light('key', (0.45, 0.55, 0.55), 0.6, 14)", "light('key', (1.4, 1.6, 1.6), 1.8, 130)"),
             ("light('fill', (-1.0, 0.6, 0.05), 0.8, 4)" if False else "light('fill', (-0.4, 0.6, 0.05), 0.8, 4)", "light('fill', (-1.1, 1.7, 0.1), 2.2, 36)"),
             ("light('rim', (0.1, -0.5, 0.4), 0.5, 8)", "light('rim', (0.3, -1.5, 1.1), 1.5, 72)")]:
    assert a in _tail, a
    _tail = _tail.replace(a, b)
_tail = re.sub(r"shots = \{.*?\}\n", "shots = SHOTS\n", _tail, flags=re.S)
exec(compile(_tail, 'gun_tail', 'exec'))

C0 = (0.23, 0, 0.0)
SHOTS = {'hero': ((1.75, 1.75, 0.38), C0), 'side': ((0.23, 2.7, 0.0), C0), 'rear': ((-1.3, 1.8, 0.6), C0),
         'right': ((1.6, -2.2, 0.5), C0), 'detail': ((0.75, 0.85, 0.25), (0.2, 0, 0.02))}
GROUPS = {'upper': ['Shroud'], 'lower': ['Receiver', 'Stock', 'Magazine', 'Trigger', 'Safety'],
          'attach': ['Barrel', 'Bolt', 'Scope', 'Turret', 'Case']}

def hex_custom(nt, c):
    k = 2 * pi / 20.0
    x, z = c['x'], c['z']
    h = nt.add(nt.add(nt.math('COSINE', nt.mul(x, k)), nt.math('COSINE', nt.mul(nt.add(nt.mul(x, 0.5), nt.mul(z, 0.866)), k))),
               nt.math('COSINE', nt.mul(nt.sub(nt.mul(x, 0.5), nt.mul(z, 0.866)), k)))
    groove = nt.sub(1.0, nt.mr(h, -1.15, -0.55))
    return dict(bump=nt.mul(groove, -2.2), wearmul=nt.sub(1.0, groove))

def rubber_custom(nt, c):
    k = 2 * pi / 2.4
    h = nt.mul(nt.math('SINE', nt.mul(nt.add(c['x'], c['z']), k)), nt.math('SINE', nt.mul(nt.sub(c['x'], c['z']), k)))
    return dict(bump=nt.mul(h, 0.16))

M = {}
def build_materials():
    M['olive'] = worn('olive', '#4b4e3a', '#3e4130', rough=0.55, edge=2.0, patch=0.97, scratch=1.0, dirt=0.9, seed=1)
    M['pad'] = worn('pad', '#474a36', '#3b3e2d', rough=0.7, edge=1.0, patch=0.4, scratch=0.4, dirt=0.9, custom=hex_custom, seed=2)
    M['gun'] = worn('gunmetal', '#3f4143', '#2c2e30', metal=1.0, rough=0.45, wear='#b0b2b4', wear_rough=0.27, edge=1.8, patch=0.85, scratch=1.0, dirt=0.7,
                    rust=0.3, pits=0.7, gouge=0.7, seed=5)
    M['barrel'] = worn('barrel', '#595b5d', '#3e4042', metal=1.0, rough=0.4, wear='#bcbdbf', wear_rough=0.25, edge=1.5, patch=0.85, scratch=1.0, dirt=0.6,
                       rust=0.3, pits=0.7, gouge=0.6, seed=6)
    M['scope'] = worn('scope', '#646668', '#48494b', metal=1.0, rough=0.42, wear='#b8b9bb', wear_rough=0.27, edge=1.5, patch=0.8, scratch=0.9, dirt=0.7,
                      rust=0.8, rust_lo=0.58, rust_scale=0.07, pits=0.7, gouge=0.4, seed=7)
    M['dark'] = worn('darksteel', '#27282a', '#1e1f20', metal=0.85, rough=0.5, wear='#96968f', edge=1.2, patch=0.35, scratch=0.5, dirt=0.4, seed=8)
    M['poly'] = worn('polymer', '#343735', '#292b2a', rough=0.6, wear='#7c7f7c', wear_metal=0.3, wear_rough=0.5, edge=1.5, patch=0.3, scratch=0.6, dirt=0.75, grain=0.04, seed=9)
    M['rubber'] = worn('rubber', '#3d402f', '#313425', rough=0.85, wear='#5a5c4c', wear_metal=0.0, wear_rough=0.7, edge=0.5, patch=0.2, scratch=0.2, dirt=0.7,
                       custom=rubber_custom, seed=10)
    M['brass'] = worn('brass', '#b8964a', '#96783a', metal=1.0, rough=0.3, wear='#d8bf7a', wear_rough=0.22, edge=0.4, patch=0.2, scratch=0.3, dirt=0.4, seed=11)
    M['decal'] = simple('DECAL', '#d8d6ca', rough=0.62)
    M['glass'] = simple('GLASS', '#1a2a3a', metal=0.6, rough=0.05)

def yy(sgn, a, b): return (min(sgn * a, sgn * b), max(sgn * a, sgn * b))
def sstep(a, b, x): t = min(max((x - a) / (b - a), 0), 1); return t * t * (3 - 2 * t)

def loft(name, stations, n=32, e=0.38):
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

HW = 37.0
def sh(x):
    nose = 1 - 0.3 * sstep(712, 762, x)
    return ((44 + 4 * (1 - sstep(335, 385, x))) * nose, -50 * nose, HW * (1 - 0.16 * sstep(712, 762, x)))

def build_shroud():
    xs = [262 + 500 * i / 44 for i in range(45)]
    s = loft('Shroud', [(x,) + sh(x) for x in xs], 28)
    cutters = [cyl('c', (0, 0), 19, 250, 770, 'X', 28), cyl('c', (0, 42), 20.5, 250, 352, 'X', 28),
               prism('c', stadium(640, 0, 172, 34), 'Y', -50, 50)]
    for sgn in (1, -1):
        cutters.append(box('c', 300, 752, *yy(sgn, HW - 1.2, HW + 10), 25.2, 26.6))
        cutters.append(box('c', 300, 752, *yy(sgn, HW - 1.2, HW + 10), -38.6, -37.2))
        cutters.append(prism('c', [(540, -37.9), (541.4, -37.9), (526.4, 25.9), (525, 25.9)], 'Y', *yy(sgn, HW - 1.2, HW + 10)))
    cutters.append(box('c', 430, 740, -0.8, 0.8, 40, 56))
    cut(s, *cutters)
    parts = [mat(bevel(s, 0.9, 1, 40), M['olive'])]
    for sgn in (1, -1):
        bz = prism('bezel', [(372, 10), (470, 10), (484, 22), (470, 34), (372, 34), (358, 22)], 'Y', *yy(sgn, HW - 7, HW + 1.0))
        cut(bz, prism('c', [(378, 14.5), (466, 14.5), (475, 22), (466, 29.5), (378, 29.5), (369, 22)], 'Y', *yy(sgn, HW - 0.4, HW + 4)))
        parts.append(mat(bevel(bz, 0.7, 2), M['olive']))
        for i in range(9):
            x0 = 380 + 10 * i
            parts.append(mat(box('vr', x0, x0 + 5, *yy(sgn, HW - 1.0, HW + 0.3), 15.5, 28.5), M['dark']))
        for x in range(430, 532, 20):
            for z in (-10, -24):
                parts.append(mat(cyl('rv', (x, z), 1.7, *yy(sgn, HW - 1.0, HW + 0.5), 'Y', 8), M['dark']))
        fr = prism('frame', [(540, -24), (738, -24), (748, -12), (748, 14), (736, 26), (550, 26)], 'Y', *yy(sgn, HW - 5, HW + 1.6))
        cut(fr, prism('c', stadium(640, 0, 176, 36), 'Y', *yy(sgn, HW - 8, HW + 4)))
        parts.append(mat(bevel(fr, 0.8, 2), M['olive']))
        parts.append(mat(bevel(prism('skid', [(300, -30), (520, -30), (534, -43), (300, -43)], 'Y', *yy(sgn, HW - 5, HW + 0.8)), 0.7, 2), M['olive']))
        parts.append(mat(bevel(prism('step', [(300, 30), (352, 30), (364, 40), (300, 40)], 'Y', *yy(sgn, HW - 8, HW + 0.4)), 0.7, 2), M['olive']))
        parts.append(mat(bevel(prism('jaw', [(600, -44), (752, -44), (760, -36), (760, -30), (612, -30)], 'Y', *yy(sgn, HW - 9, HW - 1.5)), 0.7, 2), M['gun']))
    hump = prism('hump', [(-25, 40), (25, 40), (28, 48), (19, 60), (-19, 60), (-28, 48)], 'X', 352, 430)
    cut(hump, prism('c', [(384, 64), (434, 64), (434, 42)], 'Y', -35, 35))
    parts.append(mat(bevel(hump, 1.6, 3), M['olive']))
    R = [(300, -51, 1), (622, -51, 1), (642, -64), (642, -82), (629, -93, 1), (316, -93, 1), (300, -78)]
    r = prism('rail', smooth(R, 1), 'Y', -10, 10)
    cut(r, prism('c', stadium(405, -72, 124, 17), 'Y', -13, 13), prism('c', stadium(548, -72, 124, 17), 'Y', -13, 13))
    parts.append(mat(bevel(r, 1.8, 3), M['gun']))
    for x0 in (322, 470, 610):
        parts.append(mat(bevel(box('strut', x0, x0 + 14, -13, 13, -55, -45), 1.0, 2), M['gun']))
    parts.append(mat(lathe('crown', [(752, 19), (752, 24), (764, 24), (766, 22), (766, 19)], 28), M['gun']))
    return join('Shroud', parts)

def build_receiver():
    U = [(-26, -44), (26, -44), (29, -36), (29, 26), (20, 40), (-20, 40), (-29, 26), (-29, -36)]
    u = prism('Receiver', U, 'X', 0, 262)
    cut(u, cyl('c', (0, 0), 14, 12, 264, 'X', 32), box('c', 92, 182, -36, -18, -9, 13),
        box('c', 28, 130, 18, 36, -4.2, 4.2), box('c', 107, 129, 18, 36, -4.2, 30),
        box('c', 66, 154, -16.5, 16.5, -50, -24), prism('c', [(-3, 44), (-3, 22), (20, 44)], 'Y', -35, 35))
    parts = [mat(bevel(u, 1.8, 3), M['gun'])]
    for sgn in (1, -1):
        pl = prism('armour', [(40, 37), (250, 37), (259, 20), (259, -20), (202, -20), (182, 8), (60, 8), (40, 17)], 'Y', *yy(sgn, 28.6, 31.6))
        if sgn > 0: cut(pl, box('c', 107, 129, 25, 36, 0, 12))
        cut(pl, prism('c', stadium(150, 30.5, 34, 6), 'Y', *yy(sgn, 30.6, 34)))
        parts.append(mat(bevel(pl, 0.9, 3), M['olive']))
        parts.append(mat(bevel(prism('lp', [(160, -24), (256, -24), (256, -40), (170, -40)], 'Y', *yy(sgn, 28.6, 30.4)), 0.6, 2), M['olive']))
        for c in ((48, 30), (248, 30), (250, -14), (16, 8), (16, -30), (244, -32)):
            parts.append(screw('pin', c, 2.4, *yy(sgn, 31.0 if c[0] > 30 and c[1] > -22 else 28.6, 32.4 if c[0] > 30 and c[1] > -22 else 30.4), M['dark']))
        for i in range(3):
            x0 = 196 + 14 * i
            parts.append(mat(prism('chv', [(x0, 2), (x0 + 5, -6), (x0 + 10, 2), (x0 + 7.5, 2), (x0 + 5, -2), (x0 + 2.5, 2)], 'Y', *yy(sgn, 31.4, 32.2)), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('arm2', [(64, 34.5), (176, 34.5), (184, 26), (176, 13), (64, 13)], 'Y', *yy(sgn, 31.2, 33.0)), 0.6, 2), M['olive']))
        parts.append(mat(bevel(prism('disc', circ(228, 4, 19, 12), 'Y', *yy(sgn, 31.2, 32.6)), 0.5, 2), M['olive']))
        parts.append(mat(bevel(box('lowbar', 6, 150, *yy(sgn, 28.6, 30.6), -40, -30), 0.6, 2), M['gun']))
    parts.append(mat(lathe('toptube', [(188, 0), (188, 17), (192, 19), (212, 19), (212, 22.5), (236, 22.5), (236, 19), (298, 19), (298, 22.5), (322, 22.5), (322, 19), (346, 19), (350, 16), (350, 0)], 32, (0, 42)), M['barrel']))
    parts.append(mat(bevel(prism('saddle', [(-24, 26), (24, 26), (27, 34), (20, 50), (-20, 50), (-27, 34)], 'X', 176, 200), 1.5, 3), M['olive']))
    prof = [(150, 0), (150, 12)]
    for i in range(9):
        x0 = 158 + 15 * i; prof += [(x0, 12), (x0, 14.5), (x0 + 8, 14.5), (x0 + 8, 12)]
    prof += [(302, 12), (302, 0)]
    parts.append(mat(lathe('buffer', prof, 24, (0, -57)), M['gun']))
    parts.append(mat(bevel(box('bstrut', 262, 304, -14, 14, -82, -40), 1.4, 3), M['gun']))
    rail = box('rail', 30, 210, -11, 11, 39.5, 46)
    cut(rail, *[box('c', 36 + 10 * i, 40 + 10 * i, -13, 13, 43.4, 48) for i in range(17)])
    parts.append(mat(bevel(rail, 0.3, 1), M['dark']))
    go = smooth([(64, -43, 1), (-4, -43, 1), (-8, -52), (-4, -72), (8, -80), (44, -80), (58, -70), (66, -56)], 2)
    g = prism('guard', go, 'Y', -6, 6)
    cut(g, prism('c', smooth([(57, -46), (3, -46), (-1, -54), (2, -68), (11, -74), (42, -74), (52, -67), (59, -56)], 2), 'Y', -9, 9))
    parts.append(mat(bevel(g, 1.5, 3), M['gun']))
    parts.append(mat(bevel(box('well', 62, 158, -18.5, 18.5, -56, -43), 1.2, 3), M['gun']))
    return join('Receiver', parts)

def build_barrel():
    prof = [(255, 0), (255, 13), (585, 13), (585, 18), (600, 18), (600, 13), (626, 13), (626, 17.2), (654, 17.2), (654, 13), (680, 13), (680, 18),
            (695, 18), (695, 13), (740, 13), (743, 15.6), (792, 15.6), (795, 14), (795, 8.2), (772, 8.2), (772, 0)]
    b = mat(lathe('Barrel', prof, 32), M['barrel'])
    parts = [b]
    for i in range(16):
        a = 2 * pi * i / 16
        parts.append(mat(box('kn', 628, 652, -1.1, 1.1, 16.8, 18.2), M['dark']))
        ca, sa = cos(a), sin(a)
        for v in parts[-1].data.vertices:
            y, z = v.co.y, v.co.z; v.co.y = y * ca - z * sa; v.co.z = y * sa + z * ca
    return join('Barrel', parts)

def build_bolt():
    b = cyl('Bolt', (0, 0), 13.2, 40, 205, 'X', 32)
    cut(b, box('c', 100, 190, -15, -10.5, -6, 8))
    parts = [mat(bevel(b, 0.6, 2), M['barrel']),
             mat(bevel(box('arm', 112, 124, 10, 41, -3.6, 3.6), 1.0, 2), M['barrel']),
             mat(bevel(cyl('knob', (118, 0), 8.5, 38, 54, 'Y', 24), 3.2, 4, 60), M['dark'])]
    return join('Bolt', parts)

def build_magazine():
    m = prism('Magazine', [(70, -26), (150, -26), (152, -112), (72, -112)], 'Y', -16, 16)
    cs = []
    for sgn in (1, -1):
        for i in range(4):
            for j in range(3):
                cs.append(cyl('c', (88 + 11 * i + (5.5 if j % 2 else 0), -70 - 9 * j), 2.6, *yy(sgn, 13.5, 20), 'Y', 8))
    cut(m, *cs)
    parts = [mat(bevel(m, 1.6, 3), M['poly'])]
    parts.append(mat(bevel(prism('base', [(64, -108), (156, -108), (159, -114), (159, -124), (152, -129), (70, -129), (64, -122)], 'Y', -18.5, 18.5), 1.8, 3), M['gun']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('rail', [(74, -58), (80, -58), (82, -106), (76, -106)], 'Y', *yy(sgn, 15.6, 17.4)), 0.5, 2), M['poly']))
        parts.append(mat(bevel(prism('rail', [(140, -58), (146, -58), (148, -106), (142, -106)], 'Y', *yy(sgn, 15.6, 17.4)), 0.5, 2), M['poly']))
        parts.append(mat(bevel(box('tag', 96, 126, *yy(sgn, 15.8, 16.8), -62, -56), 0.3, 1), M['dark']))
    parts.append(mat(bevel(box('latch', 150, 160, -7, 7, -64, -46), 1.0, 2), M['dark']))
    return join('Magazine', parts)

def build_stock():
    S = [(4, 30, 1), (-270, 26, 1), (-292, 8), (-298, -100, 1), (-282, -120, 1), (-140, -116), (-96, -112), (-90, -118, 1),
         (-52, -122, 1), (-44, -80), (-24, -56), (4, -46, 1)]
    s = prism('Stock', smooth(S, 2), 'Y', -17, 17)
    cut(s, prism('c', smooth([(-125, -56, 1), (-215, -56, 1), (-215, -82, 1), (-125, -82, 1)], 2), 'Y', -20, 20),
        prism('c', [(18, -60), (18, -130), (10, -130)], 'X', -100, -40), prism('c', [(-18, -60), (-10, -130), (-18, -130)], 'X', -100, -40))
    parts = [mat(bevel(s, 3.4, 4, 40), M['poly'])]
    pad = prism('pad', [(-19.5, 22), (19.5, 22), (19.5, 36), (13, 44), (-13, 44), (-19.5, 36)], 'X', -262, -52)
    cut(pad, prism('c', [(-48, 48), (-48, 30), (-72, 48)], 'Y', -25, 25), prism('c', [(-266, 48), (-266, 34), (-240, 48)], 'Y', -25, 25))
    parts.append(mat(bevel(pad, 1.6, 3), M['pad']))
    for sgn in (1, -1):
        gp = bevel(prism('gp', smooth([(-56, -64, 1), (-84, -64, 1), (-86, -112, 1), (-58, -116, 1)], 1), 'Y', *yy(sgn, 16.2, 18.6)), 0.8, 2)
        parts.append(mat(gp, M['rubber']))
        parts.append(mat(bevel(prism('sp', [(-212, -38), (-280, -44), (-290, -44), (-290, -36), (-216, -30)], 'Y', *yy(sgn, 16.4, 18.0)), 0.6, 2), M['poly']))
        parts.append(mat(bevel(box('adj', -292, -270, *yy(sgn, 16.4, 18.4), -22, -6), 0.6, 2), M['dark']))
        parts.append(screw('ss', (-30, 6), 2.4, *yy(sgn, 16.6, 18.2), M['dark']))
        parts.append(screw('ss', (-290, 8), 2.4, *yy(sgn, 16.6, 18.2), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('op', [(-150, 21), (-264, 19), (-288, 1), (-286, -8), (-262, 1), (-150, 5)], 'Y', *yy(sgn, 16.4, 18.6)), 0.7, 2), M['olive']))
        parts.append(mat(bevel(prism('op2', [(-6, 26), (-44, 24), (-44, 6), (-6, 6)], 'Y', *yy(sgn, 16.4, 18.4)), 0.7, 2), M['olive']))
    parts.append(mat(bevel(box('butt', -306, -297, -17.5, 17.5, -116, 6), 2.0, 3), M['rubber']))
    return join('Stock', parts)

SZ = 86.0
def build_scope():
    prof = [(4, 0), (4, 17.5), (-6, 17.5), (-6, 21), (-2, 22.5), (24, 22.5), (28, 21), (36, 16), (200, 16), (218, 28), (264, 28), (268, 26), (268, 23.5),
            (258, 23.5), (258, 0)]
    parts = [mat(lathe('Scope', prof, 32, (0, SZ)), M['scope'])]
    for (x0, r) in ((8, 23.4), (222, 28.8), (246, 28.8)):
        parts.append(mat(lathe('ring', [(x0, r - 1), (x0, r), (x0 + 8, r), (x0 + 8, r - 1)], 32, (0, SZ)), M['dark']))
    parts.append(mat(bevel(prism('saddle', [(-20, SZ - 20), (20, SZ - 20), (21, SZ + 8), (13, SZ + 19), (-13, SZ + 19), (-21, SZ + 8)], 'X', 100, 142), 2.4, 3), M['scope']))
    parts.append(mat(bevel(cyl('side', (121, SZ), 10.5, 19, 33, 'Y', 28), 1.0, 2), M['scope']))
    parts.append(screw('sidecap', (121, SZ), 7.5, 32.5, 35, M['dark'], n=24))
    parts.append(mat(bevel(cyl('side2', (121, SZ), 8, -29, -19, 'Y', 24), 1.0, 2), M['scope']))
    for x0 in (62, 168):
        rg = prism('mring', [(-22, 46), (22, 46), (22, SZ + 6), (15, SZ + 21), (-15, SZ + 21), (-22, SZ + 6)], 'X', x0, x0 + 18)
        cut(rg, cyl('c', (0, SZ), 16.2, x0 - 2, x0 + 20, 'X', 32))
        parts.append(mat(bevel(rg, 1.4, 3), M['gun']))
        for sgn in (1, -1):
            parts.append(screw('rs', (x0 + 9, SZ + 12), 2.2, *yy(sgn, 15.5, 17.6), M['dark']))
            parts.append(mat(bevel(cyl('nut', (x0 + 9, 51), 4.5, *yy(sgn, 21, 26), 'Y', 6), 0.5, 1), M['dark']))
    parts.append(mat(bevel(box('mbase', 50, 196, -14, 14, 45.5, 54), 1.0, 2), M['gun']))
    return join('Scope', parts)

def quad(x0, x1, z0, z1):
    c = ((x0 + x1) / 2, (z0 + z1) / 2)
    return ([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [c, c, c, c])

def build_all():
    build_materials()
    O = {}
    O['Shroud'] = build_shroud(); log('shroud')
    O['Receiver'] = build_receiver(); log('receiver')
    O['Barrel'] = build_barrel()
    O['Bolt'] = build_bolt()
    O['Magazine'] = build_magazine(); log('mag')
    O['Stock'] = build_stock(); log('stock')
    T = [(34, -44), (32, -56), (26, -68), (24, -73), (27, -74), (33, -66), (38, -56), (40, -44)]
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(T, 2), 'Y', -3.4, 3.4), 0.9, 3), M['dark'])
    sf = [mat(bevel(cyl('sd', (14, -18), 6, 28.6, 31, 'Y', 24), 0.4, 2), M['dark']),
          mat(bevel(prism('sl', [(14, -14.8), (14, -21.2), (34, -19.8), (34, -16.2)], 'Y', 30.2, 32.2), 0.5, 2), M['dark'])]
    O['Safety'] = join('Safety', sf)
    O['Scope'] = build_scope(); log('scope')
    tt = cyl('Turret', (121, 0), 11.5, SZ + 18, SZ + 36, 'Z', 28)
    cut(tt, *[box('c', 121 + 11.2 * cos(i * pi / 8) - 0.9, 121 + 11.2 * cos(i * pi / 8) + 0.9, 11.2 * sin(i * pi / 8) - 0.9, 11.2 * sin(i * pi / 8) + 0.9, SZ + 24, SZ + 40) for i in range(16)],
        box('c', 112, 130, -0.6, 0.6, SZ + 34.8, SZ + 40))
    O['Turret'] = mat(bevel(tt, 0.5, 2), M['dark'])
    O['Case'] = mat(lathe('Case', [(0, 0), (0, 8), (1.8, 8), (2.5, 6.8), (3.6, 8), (62, 7.7), (70, 6), (82, 6), (82, 5.3), (5, 5.3), (5, 0)], 20), M['brass'])
    for o in O.values(): normals(o)
    O['OpticLens'] = mat(cyl('OpticLens', (0, SZ), 23.4, 257, 258.2, 'X', 32), M['glass'])
    O['OpticLens2'] = mat(cyl('OpticLens2', (0, SZ), 17.4, 3, 4.2, 'X', 32), M['glass'])
    lg = strip_mesh([gear((0, 0), 15, 12, 10.4, 12), quad(-6.5, 6.5, -7, -1), quad(-6.5, -3.2, -1, 4), quad(-1.6, 1.6, -1, 4), quad(3.2, 6.5, -1, 4)])
    d = [place(lg, lambda u, v: (228 - u, 32.75, 4 + v)),
         place(text_mesh('SN. ODO-UA-11384', 56), lambda u, v: (96 - u, 33.15, 24 + v)),
         place(text_mesh('PDIA/CRT/UTILITARIAN', 44), lambda u, v: (212 - u, 30.55, -29 + v)),
         place(text_mesh('MK. MCGT / CBIA PRSS', 44), lambda u, v: (212 - u, 30.55, -35 + v))]
    O['Decal_Receiver'] = join('Decal_Receiver', d)
    O['Decal_Shroud'] = place(text_mesh('MASS-PRODUCTION UNIT', 90), lambda u, v: (360 - u, HW + 0.35, -3 + v))
    O['Decal_Stock'] = place(text_mesh('MASS-PRODUCTION UNIT', 60), lambda u, v: (-140 - u, 19.65, 30 + v))
    for n, o in O.items(): o.name = n; o.data.name = n
    def origin(n, p):
        p = Vector(p)
        for v in O[n].data.vertices: v.co -= p
        O[n].location = p
    origin('Trigger', (37, 0, -44)); origin('Safety', (14, 0, -18)); origin('Magazine', (110, 0, -40)); origin('Turret', (121, 0, SZ + 18))
    O['Case'].location = Vector((60, -110, -160))
    for o in O.values():
        for v in o.data.vertices: v.co *= 0.001
        o.location *= 0.001
    root = bpy.data.objects.new('Rampager', None); COL.objects.link(root)
    par = dict(OpticLens='Scope', OpticLens2='Scope', Turret='Scope', Decal_Receiver='Receiver', Decal_Shroud='Shroud', Decal_Stock='Stock')
    for n, o in O.items(): o.parent = O[par[n]] if n in par else root
    bpy.context.view_layer.update()
    log('TRIANGLES', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values()))
    return O

O = build_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'rampager.blend'))
if 'render' in ARGS:
    O['Case'].hide_render = True
    render_shots('quick' in ARGS)
    O['Case'].hide_render = False
if 'bake' in ARGS:
    bake_all(O, 1024 if 'quick' in ARGS else 2048)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'rampager_baked.blend'))
log('DONE')
