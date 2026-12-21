# "BIG DADY" 1974 hand cannon -- reuses the helpers / shaders / render / bake code of build_gun.py
# Run: blender -b --python build_revolver.py -- [render] [bake] [quick] [shots a,b]
import os, re
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
def _seg(a, b): return _src[_src.index(a):_src.index(b)]
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
exec(compile(_seg('def cable(', 'def build_barrel'), 'gun_cable', 'exec'))
exec(compile(_seg('def text_mesh(', 'def build_decals'), 'gun_decals', 'exec'))
_tail = _seg('# ------------------------------------------------------------------ cycles', 'O = build_all()')
for a, b in [("'renders'", "'renders', 'revolver'"), ("'game', 'assets'", "'game', 'assets_rv'"), ("'sidearm09.glb'", "'revolver.glb'"),
             ("target=(0.13, 0, -0.03)", "target=(0.09, 0, -0.07)"),
             ("light('key', (0.45, 0.55, 0.55), 0.6, 14)", "light('key', (0.5, 0.6, 0.55), 0.7, 20)"),
             ("light('fill', (-0.4, 0.6, 0.05), 0.8, 4)", "light('fill', (-0.4, 0.7, 0.0), 0.9, 6)"),
             ("light('rim', (0.1, -0.5, 0.4), 0.5, 8)", "light('rim', (0.1, -0.6, 0.4), 0.6, 12)")]:
    assert a in _tail, a
    _tail = _tail.replace(a, b)
_tail = re.sub(r"shots = \{.*?\}\n", "shots = SHOTS\n", _tail, flags=re.S)
exec(compile(_tail, 'gun_tail', 'exec'))

C0 = (0.09, 0, -0.07)
SHOTS = {'hero': ((0.72, 0.92, 0.02), C0), 'side': ((0.09, 1.22, -0.07), C0), 'rear': ((-0.5, 0.72, 0.2), C0),
         'right': ((0.62, -0.95, 0.12), C0), 'detail': ((0.34, 0.42, 0.04), (0.1, 0, -0.03))}
GROUPS = {'upper': ['Barrel', 'Module'], 'lower': ['Frame', 'Grip', 'Trigger', 'Hammer'],
          'attach': ['Cylinder', 'Cables', 'Sight', 'Round', 'Case']}

def rubber_custom(nt, c):
    k = 2 * pi / 2.2
    h = nt.mul(nt.math('SINE', nt.mul(nt.add(c['x'], c['z']), k)), nt.math('SINE', nt.mul(nt.sub(c['x'], c['z']), k)))
    return dict(bump=nt.mul(h, 0.16))

M = {}
def build_materials():
    M['blue'] = worn('bluegrey', '#455362', '#374451', rough=0.5, edge=2.0, patch=0.95, scratch=1.0, dirt=0.85, seed=2)
    M['gun'] = worn('gunmetal', '#3e4043', '#2b2d2f', metal=1.0, rough=0.44, wear='#b4b6b8', wear_rough=0.26, edge=1.9, patch=0.9, scratch=1.0, dirt=0.7,
                    rust=0.3, pits=0.8, gouge=0.9, seed=5)
    M['cyl'] = worn('cylsteel', '#484b4e', '#333538', metal=1.0, rough=0.4, wear='#b6b7b9', wear_rough=0.25, edge=1.8, patch=0.85, scratch=1.0, dirt=0.7,
                    rust=0.25, pits=0.7, gouge=0.7, seed=6)
    M['dark'] = worn('darksteel', '#2a2b2c', '#202122', metal=0.85, rough=0.5, wear='#96968f', edge=1.2, patch=0.35, scratch=0.5, dirt=0.4, seed=7)
    M['poly'] = worn('polymer', '#33363b', '#282b2f', rough=0.62, wear='#7a7d7c', wear_metal=0.3, wear_rough=0.5, edge=1.3, patch=0.4, scratch=0.5, dirt=0.7, grain=0.05, seed=8)
    M['rubber'] = worn('rubber', '#1f2023', '#18191b', rough=0.85, wear='#4c4e50', wear_metal=0.0, wear_rough=0.7, edge=0.5, patch=0.2, scratch=0.2, dirt=0.6,
                       custom=rubber_custom, seed=9)
    M['sight'] = worn('sight', '#414c58', '#353e48', rough=0.5, edge=1.4, patch=0.5, scratch=0.5, dirt=0.55, seed=4)
    M['copper'] = worn('copper', '#b9683a', '#7d4a2c', metal=1.0, rough=0.38, wear='#e09a6a', wear_rough=0.25, edge=0.5, patch=0.4, scratch=0.2, dirt=0.7, seed=10)
    M['brass'] = worn('brass', '#b8964a', '#96783a', metal=1.0, rough=0.3, wear='#d8bf7a', wear_rough=0.22, edge=0.4, patch=0.2, scratch=0.3, dirt=0.4, seed=11)
    M['lead'] = worn('lead', '#8a6a4e', '#6b513c', metal=1.0, rough=0.45, wear='#b99a7c', edge=0.3, patch=0.2, scratch=0.3, dirt=0.3, seed=12)
    M['decal'] = simple('DECAL', '#d8d6ca', rough=0.62)
    M['glass'] = simple('GLASS', '#40d8d0', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#20fff0', rough=0.4, emit='#20f0e0')
    M['dot'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0

AXZ = -16.0                       # cylinder axis height (bore is z = 0)
def yy(sgn, a, b): return (min(sgn * a, sgn * b), max(sgn * a, sgn * b))

def build_frame():
    F = [(62, 22, 1), (-14, 22), (-30, 15), (-38, 4), (-57, -9, 1), (-50, -22), (-42, -34), (-42, -58, 1), (-12, -58, 1), (62, -58, 1),
         (84, -50), (84, -32, 1), (62, -32, 1)]
    f = prism('Frame', smooth(F, 2), 'Y', -12, 12)
    cut(f, box('c', -0.5, 57, -15, 15, -45, 12),                           # cylinder window
        box('c', -62, -13, -3.3, 3.3, -12, 32),                            # hammer slot
        cyl('c', (0, 0), 7.2, 50, 90, 'X', 28),                            # forcing cone
        prism('c', [(12.5, 13), (12.5, 24), (5.5, 24)], 'X', -45, 64), prism('c', [(-12.5, 13), (-5.5, 24), (-12.5, 24)], 'X', -45, 64),
        prism('c', [(12.5, -50), (12.5, -60), (6, -60)], 'X', -45, 90), prism('c', [(-12.5, -50), (-6, -60), (-12.5, -60)], 'X', -45, 90))
    parts = [mat(bevel(f, 1.5, 3), M['gun'])]
    go = smooth([(54, -55, 1), (-8, -55, 1), (-13, -66), (-10, -90), (6, -103), (36, -103), (51, -92), (56, -72)], 2)
    g = prism('guard', go, 'Y', -5.5, 5.5)
    cut(g, prism('c', smooth([(46, -59), (0, -59), (-5, -68), (-3, -87), (9, -96), (33, -96), (44, -88), (48, -72)], 2), 'Y', -8, 8))
    parts.append(mat(bevel(g, 1.8, 3), M['gun']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('hex', circ(-23, -3, 11.5, 6, pi / 6), 'Y', *yy(sgn, 11.6, 13.0)), 0.5, 2), M['gun']))
        parts.append(mat(bevel(prism('side', [(4, -47), (56, -47), (78, -40), (80, -34), (60, -34), (56, -44), (4, -44)], 'Y', *yy(sgn, 11.6, 12.9)), 0.4, 1), M['gun']))
        for (c, r) in (((-30, -46), 2.6), ((22, -51.5), 2.2), ((72, -43), 2.4), ((-6, -30), 1.8)):
            parts.append(screw('fs', c, r, *yy(sgn, 11.8, 13.2), M['dark']))
        parts.append(ribbed('latch', -12, -3, -40, -33, 11.8, 13.4, 4, M['dark']) if sgn > 0 else None)
    return join('Frame', parts)

def build_grip():
    Gp = [(-36, -36, 1), (-52, -36), (-71, -45, 1), (-64, -60), (-68, -90), (-76, -128), (-91, -166, 1), (-87, -182, 1), (-46, -180, 1),
          (-38, -160), (-36, -134, 1), (-30, -122), (-28, -100, 1), (-22, -90), (-20, -76, 1), (-8, -64, 1), (-12, -56, 1)]
    g = prism('Grip', smooth(Gp, 1), 'Y', -14.5, 14.5)
    cut(g, prism('c', [(15, -150), (15, -190), (9, -190)], 'X', -95, -30), prism('c', [(-15, -150), (-9, -190), (-15, -190)], 'X', -95, -30))
    parts = [mat(bevel(g, 3.0, 4, 40), M['poly'])]
    P1 = [(-50, -58), (-60, -66), (-64, -96), (-52, -104), (-44, -84)]
    P2 = [(-54, -110), (-66, -102), (-74, -132), (-84, -160), (-66, -170), (-58, -140)]
    P3 = [(-30, -84), (-40, -92), (-46, -110), (-50, -140), (-46, -166), (-42, -150), (-41, -128), (-35, -108)]
    for pp in (P1, P2, P3):
        pn = bevel(prism('gp', pp, 'Y', 13.6, 15.9), 0.8, 2)
        mat(pn, M['rubber']); parts += [pn, mirror_y(pn)]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('trim', [(-40, -62), (-56, -44), (-66, -48), (-60, -58), (-46, -70)], 'Y', *yy(sgn, 13.8, 15.2)), 0.5, 2), M['poly']))
        parts.append(screw('gs', (-58, -174), 2.0, *yy(sgn, 13.4, 15.2), M['dark']))
        parts.append(screw('gs', (-50, -52), 1.8, *yy(sgn, 14.8, 15.9), M['dark']))
    parts.append(mat(bevel(box('cap', -84, -46, -11.5, 11.5, -185, -179), 1.2, 2), M['dark']))
    parts.append(mat(bevel(box('tab', -82, -68, -6, 6, -188.5, -183), 0.8, 2), M['gun']))
    gj = join('Grip', parts)
    for v in gj.data.vertices:                  # shorter, raked, tucked under the frame tail (ref proportions)
        x, z = v.co.x, v.co.z
        if z < -40:
            t = (-40 - z)
            z = -40 - t * 0.80
            x = x + 10 + t * 0.10 * 0.0
            v.co.x, v.co.z = x, z
    return gj

OCT = [(-10, -19), (10, -19), (16.5, -12), (16.5, 14), (11, 22.5), (-11, 22.5), (-16.5, 14), (-16.5, -12)]
def chev(x0, ya, yb):
    return prism('c', [(x0 + 8, 9), (x0 + 13, 9), (x0 + 5, 1), (x0 + 13, -7), (x0 + 8, -7), (x0, 1)], 'Y', ya, yb)

def build_barrel():
    b = prism('Barrel', OCT, 'X', 62, 250)
    cut(b, cyl('c', (0, 0), 7.2, 55, 270, 'X', 28))
    parts = [mat(bevel(b, 1.2, 3), M['gun'])]
    brake = prism('brake', [(p[0] * 1.09, p[1] * 1.07 + 0.3) for p in OCT], 'X', 244, 264)
    cut(brake, cyl('c', (0, 0), 7.2, 240, 270, 'X', 28), cyl('c', (0, 0), 9.6, 261, 270, 'X', 28),
        chev(246, 13, 22), chev(246, -22, -13), box('c', 250, 258, -4, 4, 18, 28))
    parts.append(mat(bevel(brake, 1.3, 3), M['gun']))
    for sgn in (1, -1):
        pl = prism('plate', [(66, 13.5), (240, 13.5), (240, 5), (156, -1), (126, -11.5), (66, -11.5)], 'Y', *yy(sgn, 16.3, 18.0))
        cut(pl, box('c', 150, 200, *yy(sgn, 17.4, 19), 9, 10.2))
        parts.append(mat(bevel(pl, 0.6, 2), M['blue']))
        for c in ((74, 8), (74, -6), (232, 9), (150, 3)):
            parts.append(screw('ps', c, 1.7, *yy(sgn, 17.6, 18.6), M['dark']))
    top = prism('top', [(-11.5, 22), (11.5, 22), (9.5, 25.6), (-9.5, 25.6)], 'X', 62, 236)
    parts.append(mat(bevel(top, 0.6, 2), M['blue']))
    rib = box('rib', 96, 262, -4.2, 4.2, 25, 28)
    cut(rib, *[box('c', 104 + 9 * i, 107 + 9 * i, -6, 6, 27, 30) for i in range(16)])
    parts.append(mat(bevel(rib, 0.35, 1), M['dark']))
    fs = prism('fs', [(246, 27.5), (260, 27.5), (257, 33), (250, 33)], 'Y', -1.8, 1.8)
    parts.append(mat(bevel(fs, 0.4, 1), M['dark']))
    parts.append(mat(lathe('rodh', [(62, 0), (62, 6), (148, 6), (150, 4.5), (150, 0)], 24, (0, -26)), M['gun']))
    parts.append(mat(bevel(box('ublock', 124, 152, -16, 16, -32, -17), 1.2, 2), M['blue']))
    parts.append(mat(bevel(box('mount', 160, 252, -11, 11, -32, -18), 0.8, 2), M['gun']))
    for y in (-13, -7.5, 7.5, 13):
        for z in (-21.5, -27.5):
            parts.append(mat(lathe('fer', [(116, 0), (116, 2.6), (118, 3.1), (124.5, 3.1), (124.5, 0)], 12, (y, z)), M['brass']))
    return join('Barrel', parts)

def build_module():
    Mo = [(84, -48, 1), (146, -48), (158, -31, 1), (254, -31, 1), (259, -36), (259, -70), (245, -85, 1), (160, -85, 1), (141, -64), (84, -64, 1)]
    m = prism('Module', smooth(Mo, 1), 'Y', -19, 19)
    cutters = [prism('c', [(22, -76), (22, -90), (11, -90)], 'X', 150, 262), prism('c', [(-22, -76), (-11, -90), (-22, -90)], 'X', 150, 262),
               prism('c', [(20, -40), (20, -30), (13, -30)], 'X', 150, 262), prism('c', [(-20, -40), (-13, -30), (-20, -30)], 'X', 150, 262)]
    cut(m, *cutters)
    parts = [mat(bevel(m, 1.6, 3), M['blue'])]
    for sgn in (1, -1):
        pn = prism('panel', [(166, -37), (250, -37), (254, -41), (254, -67), (242, -79), (166, -79)], 'Y', *yy(sgn, 18.6, 20.6))
        cs = []
        for x0 in (186, 216):
            cs.append(prism('c', [(x0, -68), (x0 + 12, -68), (x0 + 28, -53), (x0 + 16, -53)], 'Y', *yy(sgn, 17.0, 22)))
        cut(pn, *cs)
        parts.append(mat(bevel(pn, 0.7, 2), M['blue']))
        for x0 in (186, 216):
            parts.append(mat(prism('slot', [(x0 - 1, -69), (x0 + 13, -69), (x0 + 29, -52), (x0 + 15, -52)], 'Y', *yy(sgn, 17.2, 18.0)), M['dark']))
        for c in ((172, -42), (248, -44), (172, -74)):
            parts.append(screw('ms', c, 1.8, *yy(sgn, 20.2, 21.2), M['dark']))
        parts.append(ribbed('vent', 92, 106, -60.5, -52.5, 18.6, 19.8, 5, M['dark']) if sgn > 0 else None)
        parts.append(mat(bevel(prism('bar', [(88, -50), (141, -50), (146, -54), (146, -61.5), (88, -61.5)], 'Y', *yy(sgn, 18.6, 19.8)), 0.5, 2), M['blue']))
    end = bevel(box('end', 257.5, 264, -16, 16, -70, -35), 1.2, 2)
    parts.append(mat(end, M['gun']))
    for (y, z) in ((-11, -40), (11, -40), (-11, -65), (11, -65)):
        parts.append(mat(cyl('eb', (y, z), 1.8, 263.5, 265, 'X', 12), M['dark']))
    parts.append(mat(bevel(box('emit', 262, 266, -7, 7, -60, -45), 0.8, 2), M['dark']))
    parts.append(mat(bevel(box('lblock', 110, 134, -16, 16, -49, -35), 1.0, 2), M['blue']))
    for y in (-13, -7.5, 7.5, 13):
        for z in (-44.5, -39):
            parts.append(mat(lathe('fer', [(102, 0), (102, 2.6), (104, 3.1), (110.5, 3.1), (110.5, 0)], 12, (y, z)), M['brass']))
    return join('Module', parts)

def thick_cable(path, y, k=1.55):
    ob = cable('cb', [(px / k, pz / k) for px, pz in path], 0.0)
    for v in ob.data.vertices: v.co = Vector((v.co.x * k, v.co.y * k + y, v.co.z * k))
    return ob

def build_cables():
    parts = []
    for y in (-13, -7.5, 7.5, 13):
        d = 3.0 if abs(y) < 10 else 0.0
        outer = [(117, -21.5), (102, -21.5), (89 - d, -26), (85 - d, -34), (90 - d, -42.5), (103, -44.5)]
        inner = [(117, -27.5), (106, -27.5), (98 - d, -29.5), (95.5 - d, -33.5), (98 - d, -37.5), (103, -39)]
        parts.append(mat(thick_cable(outer, y), M['copper'])); parts.append(mat(thick_cable(inner, y), M['copper']))
    parts.append(mat(cable('tube', [(46, 27.5), (62, 27.5), (72, 25.5), (100, 25.2), (150, 25.2), (158, 24)], 13.5), M['copper']))
    parts.append(mat(bevel(box('clip', 96, 101, 9.5, 14.8, 24.2, 28), 0.5, 2), M['dark']))
    parts.append(mat(lathe('tfer', [(156, 0), (156, 2.2), (163, 2.2), (163, 0)], 12, (11.0, 24)), M['brass']))
    return join('Cables', parts)

def build_cylinder():
    c = lathe('Cylinder', [(1, 0), (1, 24.5), (3.5, 27), (52.5, 27), (55, 24.5), (55, 0)], 48, (0, AXZ))
    cutters = []
    for i in range(6):
        a = pi / 2 + i * pi / 3
        cutters.append(cyl('c', (16 * cos(a), AXZ + 16 * sin(a)), 6.7, -2, 60, 'X', 20))
        a2 = a + pi / 6
        cutters.append(cyl('c', (32.5 * cos(a2), AXZ + 32.5 * sin(a2)), 8.5, 26, 60, 'X', 20))
        cutters.append(cyl('c', (29.2 * cos(a2), AXZ + 29.2 * sin(a2)), 3.2, 4, 9, 'X', 12))       # bolt notches
    cut(c, *cutters)
    parts = [mat(bevel(c, 0.7, 2), M['cyl'])]
    for i in range(6):                      # raised ribbed panels between the flutes (over each chamber)
        a = pi / 2 + i * pi / 3
        for k in range(4):
            x0 = 30 + 5.4 * k
            p = box('pn', x0, x0 + 3.6, -4.2, 4.2, 26.6, 27.7)
            ca, sa = cos(a - pi / 2), sin(a - pi / 2)
            for v in p.data.vertices:
                y, z = v.co.y, v.co.z
                v.co.y = y * ca - z * sa; v.co.z = AXZ + y * sa + z * ca
            parts.append(mat(p, M['dark']))
    parts.append(mat(lathe('star', [(-1.2, 0), (-1.2, 7.5), (1, 8.5), (1, 0)], 12, (0, AXZ)), M['dark']))
    parts.append(mat(lathe('rod', [(55, 3.2), (82, 3.2), (83, 2.4), (83, 0)], 12, (0, AXZ)), M['dark']))
    return join('Cylinder', parts)

def build_sight():
    parts = [mat(bevel(box('base', -10, 50, -11.5, 11.5, 21.6, 26), 0.6, 2), M['dark']),
             mat(bevel(prism('body', [(-8, 25.5), (32, 25.5), (32, 38), (2, 38), (-8, 31)], 'Y', -13, 13), 1.4, 3), M['sight'])]
    hood = prism('hood', [(-14, 34), (14, 34), (14, 54), (9, 61.5), (-9, 61.5), (-14, 54)], 'X', 28, 47)
    cut(hood, prism('c', [(-11, 39), (11, 39), (11, 52.5), (7.2, 58.2), (-7.2, 58.2), (-11, 52.5)], 'X', 20, 50),
        prism('c', [(26, 64), (26, 48), (36, 64)], 'Y', -16, 16))
    parts.append(mat(bevel(hood, 0.9, 3), M['sight']))
    for sgn in (1, -1):
        for c in ((-2, 30), (24, 30), (40, 37.5)):
            parts.append(screw('ss', c, 1.9, *yy(sgn, 12.6, 14.2), M['dark']))
        parts.append(mat(bevel(box('clamp', 6, 22, *yy(sgn, 11, 13.6), 21, 25), 0.5, 2), M['dark']))
    top = cyl('dial', (12, 0), 4.6, 37.5, 40, 'Z', 24)
    cut(top, box('c', 6, 18, -0.4, 0.4, 39.2, 41)); parts.append(mat(bevel(top, 0.3, 1), M['dark']))
    return join('Sight', parts)

exec(open(os.path.join(_dir, 'revolver_detail.py'), encoding='utf8').read())

def build_all():
    build_materials()
    O = {}
    O['Frame'] = build_frame(); log('frame')
    O['Grip'] = build_grip()
    O['Barrel'] = build_barrel(); log('barrel')
    O['Module'] = build_module(); log('module')
    O['Cables'] = build_cables()
    O['Cylinder'] = build_cylinder(); log('cylinder')
    H = [(-16, -8), (-16, 13), (-20, 22), (-33, 30), (-41, 30), (-42, 26), (-31, 21), (-27, 14), (-27, -8)]
    O['Hammer'] = mat(bevel(prism('Hammer', H, 'Y', -2.8, 2.8), 0.8, 2), M['dark'])
    T = [(27, -57), (25, -70), (19, -83), (17, -90), (20, -91), (26, -82), (31, -70), (33, -57)]
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(T, 2), 'Y', -3.2, 3.2), 0.9, 3), M['gun'])
    O['Sight'] = build_sight(); log('sight')
    case = lathe('case', [(0, 0), (0, 7.3), (1.5, 7.3), (1.5, 6.45), (35, 6.45), (35, 5.6), (3, 5.6), (3, 0)], 20)
    O['Case'] = mat(case, M['brass'])
    rc = lathe('rc', [(0, 0), (0, 7.3), (1.5, 7.3), (1.5, 6.45), (35, 6.45), (35, 5.9)], 20)
    rb = lathe('rb', [(35, 5.9), (44, 5.8), (49, 4.4), (52, 2.2), (53, 0)], 20)
    O['Round'] = join('Round', [mat(rc, M['brass']), mat(rb, M['lead'])])
    for o in O.values(): normals(o)
    lens_in = [(-11.1, 39), (11.1, 39), (11.1, 52.5), (7.3, 58.2), (-7.3, 58.2), (-11.1, 52.5)]
    O['OpticLens'] = mat(prism('OpticLens', lens_in, 'X', 38, 38.8), M['glass'])
    ret = [box('r', 37.6, 37.7, -5, -1.5, 47.4, 48.2), box('r', 37.6, 37.7, 1.5, 5, 47.4, 48.2), box('r', 37.6, 37.7, -0.4, 0.4, 49.2, 52.5),
           box('r', 37.6, 37.7, -0.4, 0.4, 43.2, 46.4), cyl('r', (0, 47.8), 0.7, 37.6, 37.7, 'X', 12)]
    O['OpticDot'] = join('OpticDot', [mat(r, M['dot']) for r in ret])
    yF = 13.1
    hexr = strip_mesh([([(9.6 * cos(pi / 6 + i * pi / 3), 9.6 * sin(pi / 6 + i * pi / 3)) for i in range(6)],
                        [(8.3 * cos(pi / 6 + i * pi / 3), 8.3 * sin(pi / 6 + i * pi / 3)) for i in range(6)])])
    d = [place(hexr, lambda u, v: (-23 - u, yF, -3 + v)), place(text_mesh('CF', 10), lambda u, v: (-23 - u, yF, -3 + v)),
         place(text_mesh('CF-A4 //', 15), lambda u, v: (-25 - u, 12.1, -20 + v)), place(text_mesh('UNIT 71 // LOT 6', 16), lambda u, v: (-25 - u, 12.1, -24.5 + v))]
    O['Decal_Frame'] = join('Decal_Frame', d)
    R = 27.15; dc = []
    for j, txt in enumerate(('0 4 7 1', '2 9 3 6', '5 1 8 0')):
        t0 = j * 2 * pi / 3
        dc.append(place(text_mesh(txt, 15), lambda u, v, t0=t0: (15 - u - 28, R * cos(t0 + v / R), R * sin(t0 + v / R))))
    O['Decal_Cyl'] = join('Decal_Cyl', dc)
    for n, o in O.items(): o.name = n; o.data.name = n
    def origin(n, p):
        p = Vector(p)
        for v in O[n].data.vertices: v.co -= p
        O[n].location = p
    origin('Cylinder', (28, 0, AXZ)); origin('Hammer', (-22, 0, -10)); origin('Trigger', (30, 0, -57))
    O['Round'].location = Vector((40, -70, -150)); O['Case'].location = Vector((100, -70, -150))
    for o in O.values():
        for v in o.data.vertices: v.co *= 0.001
        o.location *= 0.001
    root = bpy.data.objects.new('BigDady', None); COL.objects.link(root)
    par = dict(OpticLens='Sight', OpticDot='Sight', Decal_Frame='Frame', Decal_Cyl='Cylinder')
    for n, o in O.items(): o.parent = O[par[n]] if n in par else root
    bpy.context.view_layer.update()
    log('TRIANGLES', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values()))
    return O

O = build_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'bigdady.blend'))
if 'render' in ARGS:
    tmp = []
    for i in range(6):                      # show loaded chambers in the beauty renders only
        a = pi / 2 + i * pi / 3
        r = bpy.data.objects.new('rr%d' % i, O['Round'].data); COL.objects.link(r); tmp.append(r)
        r.location = Vector((0.0004, 0.016 * cos(a), (AXZ + 16 * sin(a)) * 0.001))
    O['Round'].hide_render = True; O['Case'].hide_render = True
    render_shots('quick' in ARGS)
    for r in tmp: bpy.data.objects.remove(r)
    O['Round'].hide_render = False; O['Case'].hide_render = False
if 'bake' in ARGS:
    bake_all(O, 1024 if 'quick' in ARGS else 2048)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'bigdady_baked.blend'))
log('DONE')
