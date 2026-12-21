# "KNOCK 'EM DEAD" 1974 pump shotgun -- reuses the helpers / shaders / render / bake code of build_gun.py
# Run: blender -b --python build_shotgun.py -- [render] [bake] [quick] [shots a,b]
import os, re
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
def _seg(a, b): return _src[_src.index(a):_src.index(b)]
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
exec(compile(_seg('def cable(', 'def build_barrel'), 'gun_cable', 'exec'))
exec(compile(_seg('def text_mesh(', 'def build_decals'), 'gun_decals', 'exec'))
_tail = _seg('# ------------------------------------------------------------------ cycles', 'O = build_all()')
for a, b in [("'renders'", "'renders', 'shotgun'"), ("'game', 'assets'", "'game', 'assets_sg'"), ("'sidearm09.glb'", "'shotgun.glb'"),
             ("target=(0.13, 0, -0.03)", "target=(0.08, 0, -0.02)"),
             ("light('key', (0.45, 0.55, 0.55), 0.6, 14)", "light('key', (0.9, 1.1, 1.1), 1.2, 56)"),
             ("light('fill', (-0.4, 0.6, 0.05), 0.8, 4)", "light('fill', (-0.8, 1.2, 0.1), 1.6, 16)"),
             ("light('rim', (0.1, -0.5, 0.4), 0.5, 8)", "light('rim', (0.2, -1.0, 0.8), 1.0, 32)")]:
    assert a in _tail, a
    _tail = _tail.replace(a, b)
_tail = re.sub(r"shots = \{.*?\}\n", "shots = SHOTS\n", _tail, flags=re.S)
exec(compile(_tail, 'gun_tail', 'exec'))

C0 = (0.08, 0, -0.02)
SHOTS = {'hero': ((1.05, 1.3, 0.26), C0), 'side': ((0.08, 1.75, 0.0), C0), 'rear': ((-1.0, 1.25, 0.5), C0),
         'right': ((1.0, -1.6, 0.4), C0), 'detail': ((0.55, 0.7, 0.22), (0.2, 0, -0.01))}
GROUPS = {'upper': ['Receiver', 'Safety'], 'lower': ['Stock', 'Riser', 'Forend', 'Trigger'],
          'attach': ['Barrel', 'MagTube', 'Bolt', 'Sight', 'Shell']}

M = {}
def build_materials():
    M['olive'] = worn('olive', '#585a45', '#494b39', rough=0.52, edge=1.7, patch=0.9, scratch=0.9, dirt=0.75, seed=1)
    M['blue'] = worn('bluegrey', '#56606a', '#454e57', rough=0.5, edge=1.7, patch=0.9, scratch=0.9, dirt=0.75, seed=2)
    M['tan'] = worn('tan', '#857c5e', '#6f674e', rough=0.66, wear='#a3a094', wear_metal=0.5, wear_rough=0.45, edge=1.5, patch=0.45, scratch=0.5, dirt=0.85, grain=0.05, seed=3)
    M['dark'] = worn('darksteel', '#2a2b2b', '#202121', metal=0.85, rough=0.5, wear='#96968f', edge=1.0, patch=0.35, scratch=0.5, dirt=0.4, seed=5)
    M['tube'] = worn('tube', '#3b3d40', '#2c2e30', metal=1.0, rough=0.36, wear='#a5a5a2', wear_rough=0.25, edge=0.8, patch=0.5, scratch=0.9, dirt=0.4, rust=0.3, seed=6)
    M['sight'] = worn('sight', '#474a3e', '#3a3d33', rough=0.5, edge=1.0, patch=0.4, scratch=0.4, dirt=0.55, seed=4)
    M['rubber'] = worn('rubber', '#272826', '#1e1f1d', rough=0.82, wear='#5a5b54', wear_metal=0.0, wear_rough=0.7, edge=0.5, patch=0.2, scratch=0.2, dirt=0.7, grain=0.08, seed=7)
    M['copper'] = worn('copper', '#b9683a', '#7d4a2c', metal=1.0, rough=0.38, wear='#e09a6a', wear_rough=0.25, edge=0.5, patch=0.4, scratch=0.2, dirt=0.7, seed=9)
    M['wire'] = worn('wire', '#84868a', '#5c5e61', metal=1.0, rough=0.4, wear='#b8b9bb', wear_rough=0.25, edge=0.5, patch=0.4, scratch=0.3, dirt=0.7, rust=0.3, seed=13)
    M['clip'] = worn('clip', '#6a5847', '#463c33', metal=0.9, rough=0.5, wear='#a9a59c', edge=1.0, patch=0.5, scratch=0.4, dirt=0.7, rust=0.5, seed=12)
    M['brass'] = worn('brass', '#b8964a', '#96783a', metal=1.0, rough=0.3, wear='#d8bf7a', wear_rough=0.22, edge=0.3, patch=0.2, scratch=0.3, dirt=0.3, seed=10)
    M['hull'] = worn('hull', '#8a1e18', '#6e1712', rough=0.5, wear='#b08a7a', wear_metal=0.0, wear_rough=0.5, edge=0.4, patch=0.2, scratch=0.5, dirt=0.4, seed=11)
    M['decal'] = simple('DECAL', '#d8d6ca', rough=0.62)
    M['glass'] = simple('GLASS', '#9fd0a0', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#ff2010', rough=0.4, emit='#ff1808')
    M['gauge'] = simple('GAUGE', '#0a3a22', rough=0.4, emit='#12a058')
    M['gauge'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.35

HW = 19.0       # receiver half width
WIN = [(215, 3), (272, 3), (282, 12.5), (225, 12.5)]

def build_receiver():
    parts = []
    r = prism('Receiver', [(-HW, -40), (HW, -40), (HW, 14), (13, 22), (-13, 22), (-HW, 14)], 'X', -12, 150)
    cut(r, box('c', 62, 122, -25, -10, -4, 12),                      # ejection port (right side)
        box('c', 62, 120, -11.5, 11.5, -46, -28),                    # loading port
        cyl('c', (0, 0), 12, 20, 151, 'X', 32),                      # bolt channel
        prism('c', [(-14, 24), (-14, 6), (6, 24)], 'Y', -25, 25))
    parts.append(mat(bevel(r, 1.2, 2), M['olive']))
    s = prism('shroud', [(-20, -16), (20, -16), (20, 12), (13, 21), (-13, 21), (-20, 12)], 'X', 149, 408)
    seams = []
    for x0 in (176, 334):
        for (ya, yb) in ((19.3, 26), (-26, -19.3)):
            seams.append(prism('c', [(x0, -20), (x0 + 1.3, -20), (x0 + 15.3, 25), (x0 + 14, 25)], 'Y', ya, yb))
    seams.append(box('c', 240, 380, -0.7, 0.7, 20.2, 24))
    cut(s, cyl('c', (0, 0), 12.5, 140, 410, 'X', 32), prism('c', WIN, 'Y', 16.5, 26), *seams)
    parts.append(mat(prism('wback', [(212, 1), (276, 1), (288, 14), (224, 14)], 'Y', 15.6, 16.6), M['dark']))
    parts.append(mat(bevel(box('bead', 394, 401, -1.6, 1.6, 22.4, 27.5), 0.4, 1), M['dark']))
    parts.append(mat(lathe('mring', [(425, 9.4), (425, 15.5), (430, 15.5), (431, 14.5), (431, 9.4)], 32), M['dark']))
    parts.append(mat(bevel(s, 1.0, 2), M['olive']))
    parts.append(mat(bevel(box('spine', 185, 400, -9, 9, 20.4, 22.6), 0.6, 2), M['olive']))
    stripe = bevel(prism('stripe', [(151, -17.5), (402, -17.5), (402, -4), (332, -4), (318, 2), (292, 2), (282, -4), (151, -4)], 'Y', 19.6, 21.5), 0.5, 2)
    mat(stripe, M['blue']); parts += [stripe, mirror_y(stripe)]
    upper = bevel(prism('upper', [(156, 15.5), (156, 0), (200, 0), (212, -2.5), (290, -2.5), (300, 4), (400, 4), (400, 9), (310, 9), (300, 15.5)], 'Y', 19.7, 21.2), 0.5, 2)
    cut(upper, prism('c', [(211, 1.5), (275, 1.5), (287, 14), (223, 14)], 'Y', 15, 26))
    mat(upper, M['olive']); parts.append(upper)
    up2 = bevel(prism('upper', [(156, 15.5), (156, 0), (290, 0), (300, 4), (400, 4), (400, 9), (310, 9), (300, 15.5)], 'Y', -21.2, -19.7), 0.5, 2)
    parts.append(mat(up2, M['olive']))
    parts.append(mat(bevel(prism('notch', [(338, -14), (378, -14), (366, -7), (338, -7)], 'Y', 21.0, 22.0), 0.3, 1), M['dark']))
    rp = bevel(prism('rpanel', [(-6, 16), (-6, -34), (40, -34), (56, -22), (140, -22), (140, 4), (128, 16)], 'Y', 18.6, 20.0), 0.5, 2)
    mat(rp, M['blue']); parts.append(rp)
    # muzzle cap
    from math import cos as _c, sin as _s
    cap = prism('cap', [(21.5 * (abs(_c(a)) ** 0.35) * (1 if _c(a) >= 0 else -1), -11.5 + 34.5 * (abs(_s(a)) ** 0.35) * (1 if _s(a) >= 0 else -1)) for a in [6.2832 * i / 40 for i in range(40)]], 'X', 404, 426)
    cut(cap, cyl('c', (0, 0), 9.4, 398, 430, 'X', 32), prism('c', circ(0, 0, 13.5, 6), 'X', 421, 430),
        prism('c', stadium(0, -31, 22, 9), 'X', 422.5, 430))
    parts.append(mat(bevel(cap, 3.6, 3), M['blue']))
    # rail
    rail = box('rail', -5, 115, -10.5, 10.5, 21.5, 27.5)
    cut(rail, *[box('c', 1 + 10 * i, 5 + 10 * i, -12, 12, 25.2, 29) for i in range(12)])
    parts.append(mat(bevel(rail, 0.3, 1), M['dark']))
    # trigger guard
    go = smooth([(58, -39, 1), (-6, -39, 1), (-10, -48), (-6, -68), (6, -74), (40, -74), (52, -66), (58, -52)], 2)
    g = prism('guard', go, 'Y', -5, 5)
    cut(g, prism('c', smooth([(48, -43), (2, -43), (-2, -50), (1, -64), (9, -69), (38, -69), (47, -62)], 2), 'Y', -8, 8))
    parts.append(mat(bevel(g, 0.8, 2), M['blue']))
    for (c, rr) in (((20, -30), 2.2), ((104, -24), 2.0), ((134, 8), 2.0)):
        parts.append(mat(bevel(cyl('pin', c, rr, -HW - 0.2, HW + 1.2, 'Y', 16), 0.15, 1), M['dark']))
    # cables + clips (left side)
    y = 23.0
    parts.append(mat(cable('cu', [(128, 6), (140, 2), (152, -9), (168, -18.5), (200, -20.5), (260, -20.5), (330, -20.5), (346, -19)], y), M['copper']))
    parts.append(mat(cable('st', [(124, 1), (138, -2), (150, -8), (168, -15), (200, -17.1), (260, -17.1), (322, -17.1), (336, -15)], y), M['wire']))
    for cx in (182, 256, 326):
        parts.append(mat(bevel(box('cl', cx - 3, cx + 3, 20.6, 25.3, -23.6, -14.2), 0.5, 2), M['clip']))
        parts.append(mat(cyl('cl', (cx, -12.4), 1.1, 21.0, 22.4, 'Y', 10), M['clip']))
    return join('Receiver', parts)

def build_forend():
    bottom = [(x, -50.5 + 2.4 * cos(2 * pi * (x - 205) / 27.5)) for x in range(312, 206, -4)]
    prof = [(203, -24.5), (315, -24.5), (318.5, -28), (318.5, -51)] + bottom + [(200, -47), (200, -28)]
    f = prism('Forend', prof, 'Y', -21, 21)
    cut(f, cyl('c', (0, -30), 12.6, 190, 325, 'X', 32), box('c', 190, 325, -10, 10, -31, -20),
        prism('c', [(22, -40), (22, -60), (11, -60)], 'X', 190, 325), prism('c', [(-22, -40), (-11, -60), (-22, -60)], 'X', 190, 325),
        prism('c', stadium(259, -35, 86, 9.5), 'Y', 19.8, 24), prism('c', stadium(259, -35, 86, 9.5), 'Y', -24, -19.8))
    parts = [mat(bevel(f, 1.2, 2), M['olive'])]
    for i in range(9):
        x0 = 224 + 8 * i
        for sgn in (1, -1):
            parts.append(mat(box('rib', x0, x0 + 3, min(sgn * 19.6, sgn * 20.7), max(sgn * 19.6, sgn * 20.7), -38.5, -31.5), M['olive']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('bar', 120, 210, min(sgn * 13.4, sgn * 15.2), max(sgn * 13.4, sgn * 15.2), -22.5, -18.5), 0.3, 1), M['dark']))
    return join('Forend', parts)

def build_stock():
    S = [(-10, 22, 1), (-40, 18), (-118, 6, 1), (-160, 10), (-300, 12, 1), (-318, 4), (-322, -88, 1), (-302, -100, 1), (-130, -96), (-112, -102),
         (-104, -114, 1), (-50, -114, 1), (-42, -72), (-30, -50, 1), (-10, -42, 1)]
    s = prism('Stock', smooth(S, 2), 'Y', -15, 15)
    cut(s, prism('c', smooth([(-302, -4, 1), (-232, -4, 1), (-232, -64, 1), (-302, -64, 1)], 3), 'Y', -18, 18),
        prism('c', smooth([(-216, -8), (-124, -10), (-110, -40), (-112, -84), (-216, -84)], 3), 'Y', -18, 18),
        prism('c', smooth([(-58, -8, 1), (-100, -10, 1), (-96, -30), (-84, -44), (-68, -44), (-56, -28)], 2), 'Y', -18, 18))
    parts = [mat(bevel(s, 1.6, 3, 32), M['tan'])]
    parts.append(mat(bevel(box('post', -226, -214, -12, 12, -90, 10), 1.0, 2), M['blue']))
    for i in range(4):
        z0 = -104 + 9 * i
        parts.append(mat(bevel(prism('fg', [(-61 + i * 1.2, z0), (-57 + i * 1.2, z0 + 3.5), (-61 + i * 1.2 + 1, z0 + 7)], 'Y', -13, 13), 0.4, 1), M['rubber']))
    gpanel = bevel(prism('gp', smooth([(-50, -70), (-54, -108), (-98, -108), (-100, -66), (-82, -56)], 1), 'Y', 14.4, 16.4), 0.6, 2)
    spanel = bevel(prism('sp', [(-210, -86), (-296, -84), (-296, -96), (-210, -94)], 'Y', 14.4, 16.2), 0.5, 2)
    for p in (gpanel, spanel):
        mat(p, M['rubber']); parts += [p, mirror_y(p)]
    parts.append(ribbed('pad', -74, 22, -271, -256, 0, 0, 1, M['rubber']) if False else mat(bevel(box('pad', -332, -318, -16.5, 16.5, -98, 26), 2.0, 2), M['rubber']))
    for i in range(7):
        z = -66 + 13 * i
        parts.append(mat(box('pr', -333.2, -331.8, -14, 14, z - 22, z - 17), M['rubber']))
    plate = bevel(box('plate', -236, -188, 14.6, 16.0, 6, 15), 0.4, 1)
    parts.append(mat(plate, M['dark']))
    return join('Stock', parts)

def build_riser():
    r = prism('Riser', [(-18.5, 10), (18.5, 10), (18.5, 30), (12, 37), (-12, 37), (-18.5, 30)], 'X', -314, -128)
    cut(r, prism('c', [(-15.7, 4), (15.7, 4), (15.7, 27), (10, 33.5), (-10, 33.5), (-15.7, 27)], 'X', -320, -120),
        prism('c', [(-120, 46), (-120, 24), (-150, 46)], 'Y', -25, 25), prism('c', [(-120, 4), (-120, 24), (-160, 4)], 'Y', -25, 25))
    return mat(bevel(r, 0.9, 2), M['olive'])

def build_sight():
    parts = [mat(bevel(box('base', 92, 142, -11.5, 11.5, 27.3, 33), 0.5, 2), M['dark']),
             mat(bevel(box('riser', 100, 134, -8, 8, 32.5, 41), 0.6, 2), M['sight']),
             mat(bevel(box('house', 98, 138, -12.5, 12.5, 39, 50), 1.0, 2), M['sight'])]
    tube = lathe('tube', [(94, 11.6), (94, 14.2), (98, 15.2), (138, 15.2), (142, 14.2), (142, 11.6), (94, 11.6)], 40, (0, 54))
    parts.append(mat(tube, M['sight']))
    top = cyl('top', (118, 0), 5.2, 67.5, 73, 'Z', 24)
    cut(top, box('c', 112, 124, -0.4, 0.4, 72.2, 74)); parts.append(mat(bevel(top, 0.3, 1), M['dark']))
    parts.append(screw('side', (118, 54), 5.2, 14.5, 20, M['dark'], n=24))
    parts.append(screw('knob', (117, 30.2), 4.2, 11.2, 15.5, M['dark'], n=24))
    parts.append(screw('knob', (117, 30.2), 3.0, -13.5, -11.2, M['dark']))
    sg = join('Sight', parts)
    for v in sg.data.vertices: v.co.x -= 88; v.co.z -= 6 if v.co.z > 34 else 0
    return sg

def build_shell():
    head = lathe('head', [(0, 0), (0, 11.3), (1.6, 11.3), (1.6, 10.3), (16, 10.3)], 24)
    hull = lathe('hull', [(16, 10.3), (64, 10.3), (67, 9.2), (68, 7.5), (68, 0)], 24)
    return join('Shell', [mat(head, M['brass']), mat(hull, M['hull'])])

def star(c, r0, r1, n=8):
    outer = [(c[0] + (r0 if i % 2 == 0 else r1) * cos(pi * i / n), c[1] + (r0 if i % 2 == 0 else r1) * sin(pi * i / n)) for i in range(2 * n)]
    inner = [(c[0] + 0.15 * cos(pi * i / n), c[1] + 0.15 * sin(pi * i / n)) for i in range(2 * n)]
    return outer, inner

exec(open(os.path.join(_dir, 'shotgun_detail.py'), encoding='utf8').read())

def build_all():
    build_materials()
    O = {}
    O['Receiver'] = build_receiver(); log('receiver')
    O['Barrel'] = mat(lathe('Barrel', [(124, 9.3), (124, 11.2), (423, 11.2), (423, 9.3), (124, 9.3)], 40), M['tube'])
    O['MagTube'] = mat(lathe('MagTube', [(118, 0), (118, 12), (405, 12), (405, 0)], 40, (0, -30)), M['tube'])
    bolt = cyl('Bolt', (0, 0), 11.6, 58, 125, 'X', 32)
    cut(bolt, box('c', 70, 112, -13, -9.5, -2.5, 2.5))
    O['Bolt'] = mat(bevel(bolt, 0.5, 2), M['tube'])
    O['Forend'] = build_forend(); log('forend')
    T = [(28, -42), (25, -52), (22, -62), (25, -63.5), (29, -54), (33, -42)]
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(T, 2), 'Y', -3, 3), 0.6, 2), M['dark'])
    O['Safety'] = mat(bevel(cyl('Safety', (46, -33), 3.2, -HW - 2.2, HW + 2.2, 'Y', 20), 0.3, 1), M['dark'])
    O['Stock'] = build_stock(); log('stock')
    O['Riser'] = build_riser()
    O['Sight'] = build_sight(); log('sight')
    O['Shell'] = build_shell()
    for o in O.values(): normals(o)
    O['OpticLens'] = mat(cyl('OpticLens', (0, 48), 11.7, 16, 16.8, 'X', 32), M['glass'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, 48), 0.7, 15.9, 15.95, 'X', 16), M['dot'])
    for i in range(5):
        x0 = 219 + 11.6 * i
        O['OpticGauge%d' % (i + 1)] = mat(prism('g', [(x0, 4), (x0 + 8.6, 4), (x0 + 16, 11.6), (x0 + 7.4, 11.6)], 'Y', 17.4, 17.9), M['gauge'])
    yB = 21.6
    d1 = place(text_mesh('RL-UN-0DOS4 // SN: 114389', 74), lambda u, v: (236 - u, yB, -11 + v))
    d2 = place(strip_mesh([star((0, 0), 8.5, 2.0)]), lambda u, v: (96 - u, 20.1, 0 + v))
    d3 = place(strip_mesh([([(u, v) for u, v in ((0, 0), (4, 2.6), (0, 5.2))], [(u, v) for u, v in ((1.3, 0), (5.3, 2.6), (1.3, 5.2))]),
                           ([(u, v) for u, v in ((4, 0), (8, 2.6), (4, 5.2))], [(u, v) for u, v in ((5.3, 0), (9.3, 2.6), (5.3, 5.2))])]),
               lambda u, v: (358 + u, 22.05, -13 + v))
    O['Decal_Body'] = join('Decal_Body', [d1, d2, d3])
    O['Decal_Stock'] = place(text_mesh('RL-UN-0DOS4 // 114389', 38), lambda u, v: (-32 - u, 15.1, -6 + v))
    for n, o in O.items(): o.name = n; o.data.name = n
    p = Vector((28, 0, -42))
    for v in O['Trigger'].data.vertices: v.co -= p
    O['Trigger'].location = p
    O['Shell'].location = Vector((60, -90, -105))
    for o in O.values():
        for v in o.data.vertices: v.co *= 0.001
        o.location *= 0.001
    root = bpy.data.objects.new('KnockEmDead', None); COL.objects.link(root)
    par = dict(OpticLens='Sight', OpticDot='Sight', Decal_Body='Receiver', Decal_Stock='Stock')
    for i in range(5): par['OpticGauge%d' % (i + 1)] = 'Receiver'
    for n, o in O.items(): o.parent = O[par[n]] if n in par else root
    bpy.context.view_layer.update()
    log('TRIANGLES', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values()))
    return O

O = build_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'knockemdead.blend'))
if 'render' in ARGS:
    O['Shell'].hide_render = True
    render_shots('quick' in ARGS)
    O['Shell'].hide_render = False
if 'bake' in ARGS:
    bake_all(O, 1024 if 'quick' in ARGS else 2048)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'knockemdead_baked.blend'))
log('DONE')
