# "PORTABLE ANTI-MATTER" 1974 charge rifle -- reuses the helpers / shaders / render / bake code of build_gun.py
# Run: blender -b --python build_charge.py -- [render] [bake] [quick] [shots a,b]
import os, re
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
def _seg(a, b): return _src[_src.index(a):_src.index(b)]
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
exec(compile(_seg('def text_mesh(', 'def build_decals'), 'gun_decals', 'exec'))
_tail = _seg('# ------------------------------------------------------------------ cycles', 'O = build_all()')
for a, b in [("'renders'", "'renders', 'charge'"), ("'game', 'assets'", "'game', 'assets_cr'"), ("'sidearm09.glb'", "'charge.glb'"),
             ("target=(0.13, 0, -0.03)", "target=(0.03, 0, -0.04)"),
             ("light('key', (0.45, 0.55, 0.55), 0.6, 14)", "light('key', (0.9, 1.1, 1.1), 1.2, 56)"),
             ("light('fill', (-0.4, 0.6, 0.05), 0.8, 4)", "light('fill', (-0.8, 1.2, 0.1), 1.6, 16)"),
             ("light('rim', (0.1, -0.5, 0.4), 0.5, 8)", "light('rim', (0.2, -1.0, 0.8), 1.0, 32)"),
             ("n.startswith('Decal') or n.startswith('Optic')", "n.startswith(('Decal', 'Optic', 'Glow', 'Rune'))")]:
    assert a in _tail, a
    _tail = _tail.replace(a, b)
_tail = re.sub(r"shots = \{.*?\}\n", "shots = SHOTS\n", _tail, flags=re.S)
exec(compile(_tail, 'gun_tail', 'exec'))

C0 = (0.03, 0, -0.05)
SHOTS = {'hero': ((1.0, 1.25, 0.22), C0), 'side': ((0.03, 1.75, -0.05), C0), 'rear': ((-0.85, 1.1, 0.4), C0),
         'right': ((0.85, -1.4, 0.3), C0), 'detail': ((0.5, 0.55, 0.14), (0.14, 0, -0.01))}
GROUPS = {'upper': ['Shroud'], 'lower': ['Receiver', 'Stock', 'Trigger', 'Safety'], 'attach': ['Magazine', 'Barrel', 'Sight']}

def hammer_custom(nt, c):
    dents = nt.mr(nt.noise(c['Ps'], 0.34, 1, 0.3), 0.36, 0.64)
    return dict(bump=nt.mul(nt.sub(dents, 0.5), 0.5))

def carbon_custom(nt, c):
    k = 2 * pi / 3.2
    a = nt.math('SINE', nt.mul(nt.add(nt.add(c['x'], c['z']), c['y']), k)); b = nt.math('SINE', nt.mul(nt.sub(c['x'], c['z']), k))
    h = nt.mul(a, b)
    base = nt.mixc(nt.mr(h, -0.25, 0.25), lin('#131416'), lin('#2b2d31'))
    return dict(base=base, bump=nt.mul(h, 0.07))

M = {}
def build_materials():
    M['gun'] = worn('gunmetal', '#3c3e42', '#2a2c2f', metal=1.0, rough=0.42, wear='#a9abae', wear_rough=0.27, edge=1.6, patch=0.6, scratch=0.8, dirt=0.6,
                    pits=0.3, gouge=0.3, seed=5)
    M['bronze'] = worn('bronze', '#6f5130', '#553c22', metal=1.0, rough=0.42, wear='#b89058', wear_rough=0.28, edge=1.6, patch=0.35, scratch=0.5, dirt=0.9,
                       custom=hammer_custom, seed=3)
    M['carbon'] = worn('carbon', '#1c1d1f', rough=0.42, wear='#6a6c70', wear_metal=0.2, wear_rough=0.4, edge=0.9, patch=0.15, scratch=0.3, dirt=0.5,
                       grain=0.01, custom=carbon_custom, seed=4)
    M['dark'] = worn('darksteel', '#232427', '#1a1b1d', metal=0.85, rough=0.5, wear='#8f9094', edge=1.2, patch=0.3, scratch=0.5, dirt=0.4, seed=7)
    M['violet'] = worn('violetsteel', '#3d3360', '#2b2447', metal=1.0, rough=0.34, wear='#a59ad0', wear_rough=0.24, edge=1.2, patch=0.5, scratch=0.7, dirt=0.4, seed=6)
    M['rubber'] = worn('rubber', '#1b1c1e', '#151617', rough=0.85, wear='#4a4b4e', wear_metal=0.0, wear_rough=0.7, edge=0.5, patch=0.2, scratch=0.2, dirt=0.6, seed=9)
    M['sight'] = worn('sight', '#35373b', '#2a2c2f', rough=0.5, metal=0.5, edge=1.5, patch=0.5, scratch=0.5, dirt=0.5, seed=8)
    M['gold'] = worn('gold', '#a07a40', '#84622f', metal=1.0, rough=0.3, wear='#e0c080', wear_rough=0.2, edge=1.5, patch=0.5, scratch=0.5, dirt=0.8, seed=13)
    M['decal'] = simple('DECAL', '#d8d6ca', rough=0.62)
    M['rune'] = simple('RUNE', '#1a1108', rough=0.8)
    M['glass'] = simple('GLASS', '#8050e0', rough=0.02, transmission=1.0)
    M['glow'] = simple('GLOW', '#5a18d0', rough=0.4, emit='#5a14e0')
    M['glow'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.2
    M['dot'] = M['glow']

def yy(sgn, a, b): return (min(sgn * a, sgn * b), max(sgn * a, sgn * b))
def sstep(a, b, x): t = min(max((x - a) / (b - a), 0), 1); return t * t * (3 - 2 * t)

def loft(name, stations, n=28, e=0.45):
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

RUNES = '\u16a0\u16a2\u16a6\u16a8\u16b1\u16b2\u16b7\u16b9\u16ba\u16be\u16c1\u16c3\u16c7\u16c8\u16c9\u16ca\u16cf\u16d2\u16d6\u16d7\u16da\u16dc\u16de\u16df'
RFONT = 'C:/Windows/Fonts/seguihis.ttf'
def runes(i, n):
    if os.path.exists(RFONT): return ''.join(RUNES[(i * 5 + k * 7) % len(RUNES)] if (k + i) % 5 != 4 else ' ' for k in range(n))
    return ''.join('YXFRVM<>TKNI'[(i * 5 + k * 7) % 12] if (k + i) % 5 != 4 else ' ' for k in range(n))
def rune_mesh(i, n, width):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = runes(i, n); cu.size = 10; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    try: cu.font = bpy.data.fonts.load(RFONT if os.path.exists(RFONT) else 'C:/Windows/Fonts/arialbd.ttf', check_existing=True)
    except Exception as e: log('font fallback', e)
    ob = bpy.data.objects.new('txt', cu); COL.objects.link(ob); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(ob)
    xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]
    cx, cy, k = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, width / (max(xs) - min(xs))
    for v in me.vertices: v.co = Vector(((v.co.x - cx) * k, (v.co.y - cy) * k, 0))
    o2 = bpy.data.objects.new('rune', me); COL.objects.link(o2); return o2
def put(ob, fn, m):
    for v in ob.data.vertices: v.co = Vector(fn(v.co.x, v.co.y))
    return mat(ob, M[m])

CAGE = [(104, -18), (246, -18), (258, -6), (258, 16), (246, 26), (104, 26)]
def build_shroud():
    xs = [60 + 238 * i / 30 for i in range(31)]
    s = loft('Shroud', [(x, 36, -52 + 12 * (1 - sstep(60, 104, x)), 26) for x in xs])
    cut(s, cyl('c', (0, 0), 20, 76, 305, 'X', 28), prism('c', [(108, -14), (244, -14), (254, -4), (254, 14), (244, 22), (108, 22)], 'Y', -40, 40),
        *[box('c', 112 + 30 * i, 132 + 30 * i, -7, 7, 28, 44) for i in range(5)])
    parts = [mat(bevel(s, 0.9, 1, 40), M['gun'])]
    for sgn in (1, -1):
        cg = prism('cage', CAGE, 'Y', *yy(sgn, 24.4, 26.4))
        cs = [prism('c', [(110 + 13.3 * i, -13), (118 + 13.3 * i, -13), (122.5 + 13.3 * i, 20), (114.5 + 13.3 * i, 20)], 'Y', *yy(sgn, 22, 29)) for i in range(10)]
        cut(cg, *cs); parts.append(mat(bevel(cg, 0.4, 1), M['dark']))
        parts.append(mat(box('cbar', 106, 256, *yy(sgn, 24.8, 26.8), 2.6, 4.6), M['dark']))
        for x in range(112, 250, 13):
            parts.append(mat(bevel(cyl('stud', (x, -21), 1.7, *yy(sgn, 27.8, 29.2), 'Y', 10), 0.5, 2), M['gold']))
        for i in range(3):
            x0 = 297 + 8 * i
            parts.append(mat(prism('nslot', [(x0, 8), (x0 + 4, 8), (x0 + 9, 24), (x0 + 5, 24)], 'Y', *yy(sgn, 27.2, 28.0)), M['dark']))
        for c in ((296, 31), (322, -30), (300, -66), (294, -44)):
            parts.append(mat(bevel(cyl('hex', c, 2.6, *yy(sgn, 27.2, 28.8), 'Y', 6), 0.4, 1), M['dark']))
        parts.append(mat(bevel(prism('siderail', [(118, -27.5), (256, -27.5), (256, -31), (118, -31)], 'Y', *yy(sgn, 24.6, 26.4)), 0.4, 1), M['dark']))
        fr = prism('frame', [(98, -25), (250, -25), (267, -8), (267, 20), (250, 33), (98, 33)], 'Y', *yy(sgn, 25.6, 28.2))
        cut(fr, prism('c', [(106, -16), (245, -16), (256, -5), (256, 15), (245, 24), (106, 24)], 'Y', *yy(sgn, 22, 31)))
        parts.append(mat(bevel(fr, 0.8, 2), M['bronze']))
        parts.append(mat(bevel(prism('rp', [(62, 31), (94, 31), (94, -21), (80, -33), (62, -33)], 'Y', *yy(sgn, 25.4, 27.4)), 0.7, 2), M['bronze']))
        parts.append(mat(bevel(prism('lowtrim', [(100, -29), (268, -29), (280, -22), (290, -22), (290, -19), (278, -19), (266, -26), (100, -26)], 'Y', *yy(sgn, 25.2, 26.8)), 0.4, 1), M['bronze']))
        for c in ((68, 24), (68, -26), (262, 28), (262, -20), (180, -21.5)):
            parts.append(screw('s', c, 1.8, *yy(sgn, 27.6, 28.8), M['dark']))
        parts.append(mat(bevel(prism('emb', circ(311, -6, 8.5, 4), 'Y', *yy(sgn, 27.2, 28.8)), 0.5, 2), M['bronze']))
    parts.append(mat(box('liner', 100, 262, -1.2, 1.2, -19, 27), M['dark']))
    belly = prism('belly', [(-22, -30), (22, -30), (24.5, -37), (20, -57), (-20, -57), (-24.5, -37)], 'X', 110, 264)
    cut(belly, *[box('c', 126 + 23 * i, 128.4 + 23 * i, -30, 30, -60, -40) for i in range(6)])
    parts.append(mat(bevel(belly, 1.4, 3), M['carbon']))
    nose = prism('nose', smooth([(290, 38, 1), (318, 33), (329, 12), (329, -34), (313, -76, 1), (299, -78, 1), (290, -52, 1)], 1), 'Y', -27.5, 27.5)
    cut(nose, cyl('c', (0, 0), 10.5, 280, 340, 'X', 24), prism('c', [(28, 20), (28, 44), (16, 44)], 'X', 280, 340), prism('c', [(-28, 20), (-16, 44), (-28, 44)], 'X', 280, 340),
        prism('c', [(28, -50), (28, -90), (14, -90)], 'X', 280, 340), prism('c', [(-28, -50), (-14, -90), (-28, -90)], 'X', 280, 340))
    parts.append(mat(bevel(nose, 2.0, 3), M['gun']))
    rail = box('rail', 62, 300, -10.5, 10.5, 35.4, 42)
    cut(rail, *[box('c', 68 + 10 * i, 72 + 10 * i, -12, 12, 39.4, 44) for i in range(23)])
    parts.append(mat(bevel(rail, 0.3, 1), M['dark']))
    return join('Shroud', parts)

def build_receiver():
    U = [(-22, -40), (22, -40), (25, -34), (25, 28), (18, 38), (-18, 38), (-25, 28), (-25, -34)]
    u = prism('Receiver', U, 'X', -42, 62)
    cut(u, prism('c', stadium(14, 14, 46, 20), 'Y', -30, 30), prism('c', [(-46, -44), (-46, -14), (-22, -44)], 'Y', -30, 30), prism('c', [(-46, 42), (-46, 20), (-24, 42)], 'Y', -30, 30))
    parts = [mat(bevel(u, 1.6, 3), M['gun'])]
    for sgn in (1, -1):
        pl = prism('plate', [(-24, 34), (56, 34), (56, -6), (30, -30), (-22, -30), (-38, -14), (-38, 20)], 'Y', *yy(sgn, 24.6, 27.2))
        cut(pl, prism('c', stadium(14, 14, 50, 24), 'Y', *yy(sgn, 22, 30)))
        parts.append(mat(bevel(pl, 0.9, 3), M['bronze']))
        parts.append(mat(bevel(box('label', -8, 36, *yy(sgn, 26.8, 28.0), -15, -4), 0.4, 1), M['dark']))
        bead = prism('bead', stadium(14, 14, 58, 32), 'Y', *yy(sgn, 26.8, 28.6))
        cut(bead, prism('c', stadium(14, 14, 52, 26), 'Y', *yy(sgn, 25, 31)))
        parts.append(mat(bevel(bead, 0.6, 2), M['gold']))
        parts.append(mat(bevel(prism('tri', [(34, -32), (58, -8), (58, -32)], 'Y', *yy(sgn, 24.6, 26.4)), 0.5, 2), M['gun']))
        for c in ((-20, 29), (50, 28), (-20, -25), (24, -24), (-33, 3)):
            parts.append(screw('s', c, 1.8, *yy(sgn, 26.8, 28.2), M['dark']))
    parts.append(mat(lathe('chcap', [(-8, 0), (-8, 13.5), (-3, 13.5), (-3, 0)], 24, (0, 14)), M['violet']))
    parts.append(mat(lathe('chcap', [(31, 0), (31, 13.5), (36, 13.5), (36, 0)], 24, (0, 14)), M['violet']))
    fin = prism('fin', [(-38, 37), (44, 37), (47, 41), (30, 46.5), (-30, 45.5), (-40, 41)], 'Y', -9.5, 9.5)
    cut(fin, prism('c', [(-125, 12), (-10, 12), (-125, 1.5)], 'Z', 30, 50), prism('c', [(-125, -12), (-125, -1.5), (-10, -12)], 'Z', 30, 50),
        prism('c', [(10, 44), (10, 52), (-6, 52)], 'X', -120, 60), prism('c', [(-10, 44), (6, 52), (-10, 52)], 'X', -120, 60))
    parts.append(mat(bevel(fin, 0.9, 2), M['bronze']))
    parts.append(mat(bevel(cyl('knob', (44, -4), 5.5, -33, -25, 'Y', 20), 1.6, 3), M['violet']))
    parts.append(mat(bevel(box('knobarm', 40, 48, -27, -24, -6, -2), 0.4, 1), M['dark']))
    parts.append(mat(lathe('tube', [(-152, 0), (-152, 8), (-150, 9.5), (-42, 9.5), (-42, 0)], 20, (0, 8)), M['gun']))
    parts.append(mat(bevel(box('well', 2, 60, -19, 19, -54, -38), 1.2, 3), M['gun']))
    st = []
    for i in range(13):
        t = 94 * i / 12; k = t / 94
        st.append((t, 17 + 2 * k + 2.5 * sin(pi * k), -17 - 3 * k, 13 + 1.5 * sin(pi * k)))
    g = loft('grip', st, 22, 0.7)
    G0 = (-34.0, -36.0); d = (-0.26, -0.966); f = (0.966, -0.26)
    for v in g.data.vertices:
        t, s = v.co.x, v.co.z
        v.co.x = G0[0] + t * d[0] + s * f[0]; v.co.z = G0[1] + t * d[1] + s * f[1]
    parts.append(mat(g, M['carbon']))
    go = smooth([(8, -39, 1), (-20, -39, 1), (-4, -52), (-2, -70), (6, -76), (10, -66)], 1)
    parts.append(mat(bevel(box('guard', -22, 8, -4.5, 4.5, -78, -73.5), 1.0, 2), M['gun']))
    parts.append(mat(bevel(box('guardf', 4, 9, -4.5, 4.5, -76, -50), 1.0, 2), M['gun']))
    return join('Receiver', parts)

M0 = (80.0, -42.0); MD = (0.42, -0.907); MF = (0.907, 0.42)
def mtx(ob):
    for v in ob.data.vertices:
        u, w = v.co.x * 0.8, v.co.z * 1.4 + 8
        v.co.x = M0[0] + u * MD[0] + w * MF[0]; v.co.z = M0[1] + u * MD[1] + w * MF[1]
    return ob

def build_magazine():
    core = prism('Magazine', [(-6, -21), (132, -21), (132, 21), (-6, 21)], 'Y', -13, 13)
    cut(core, box('c', 26, 62, 2, 20, -13, 13), box('c', 70, 106, 2, 20, -13, 13), box('c', 26, 62, -20, -2, -13, 13), box('c', 70, 106, -20, -2, -13, 13))
    parts = [mat(mtx(bevel(core, 3.2, 4)), M['gun'])]
    for (ua, ub) in ((0, 9), (113, 121)):
        parts.append(mat(mtx(bevel(prism('band', [(ua, -23.5), (ub, -23.5), (ub, 23.5), (ua, 23.5)], 'Y', -15.6, 15.6), 1.2, 3)), M['gold']))
    for sgn in (1, -1):
        cg = prism('cage', [(10, -23), (124, -23), (124, 23), (10, 23)], 'Y', *yy(sgn, 12.6, 15.4))
        cut(cg, prism('c', [(24, -15), (64, -15), (64, 15), (24, 15)], 'Y', *yy(sgn, 10, 18)), prism('c', [(72, -15), (108, -15), (108, 15), (72, 15)], 'Y', *yy(sgn, 10, 18)))
        parts.append(mat(mtx(bevel(cg, 0.9, 3)), M['bronze']))
        for (ua, ub) in ((24, 64), (72, 108)):
            parts.append(mat(mtx(bevel(prism('x', [(ua, -15), (ua + 4, -15), (ub, 15), (ub - 4, 15)], 'Y', *yy(sgn, 12.8, 14.6)), 0.4, 1)), M['bronze']))
    foot = prism('foot', [(152, -116), (160, -138), (146, -152), (-70, -152), (-100, -146), (-100, -112), (-74, -104), (-40, -100), (-30, -98), (110, -98)], 'Y', -11, 11)
    cut(foot, prism('c', [(-88, -116), (-52, -116), (-52, -136), (-88, -136)], 'Y', -14, 14))
    parts.append(mat(bevel(foot, 1.8, 3), M['gun']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('fp', [(-24, -112), (134, -112), (144, -128), (138, -144), (-24, -144)], 'Y', *yy(sgn, 10.6, 12.4)), 0.6, 2), M['bronze']))
    return join('Magazine', parts)

def build_stock():
    S = [(-118, 24, 1), (-246, 24), (-284, 16, 1), (-288, -66, 1), (-268, -72), (-200, -52), (-140, -20), (-118, -4, 1)]
    s = prism('Stock', smooth(S, 1), 'Y', -12, 12)
    cut(s, prism('c', smooth([(-170, 6, 1), (-250, 6, 1), (-252, -30), (-232, -32), (-200, -14)], 1), 'Y', -15, 15), cyl('c', (0, 8), 9.8, -160, -100, 'X', 20))
    parts = [mat(bevel(s, 2.4, 3), M['gun'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('bp', [(-124, 21), (-250, 21), (-278, 12), (-124, 12)], 'Y', *yy(sgn, 11.6, 13.6)), 0.7, 2), M['bronze']))
        parts.append(mat(bevel(prism('bp2', [(-266, -44), (-284, -44), (-284, -64), (-266, -66), (-252, -48)], 'Y', *yy(sgn, 11.6, 13.4)), 0.6, 2), M['bronze']))
    parts.append(mat(bevel(box('cheek', -238, -128, -13.5, 13.5, 22, 29), 1.6, 3), M['carbon']))
    parts.append(mat(bevel(box('butt', -300, -286, -14.5, 14.5, -72, 19), 2.0, 3), M['rubber']))
    for i in range(8):
        z = -60 + 10 * i
        parts.append(mat(box('br', -301.4, -299.6, -12, 12, z - 4, z), M['rubber']))
    return join('Stock', parts)

SX, SZ0 = 66.0, 42.0
def build_sight():
    X = SX; Z = SZ0
    parts = [mat(bevel(box('base', X - 4, X + 58, -11.5, 11.5, Z - 0.4, Z + 4), 0.6, 2), M['dark']),
             mat(bevel(prism('body', [(X + 20, Z + 3.5), (X + 56, Z + 3.5), (X + 56, Z + 10), (X + 46, Z + 16), (X + 20, Z + 16)], 'Y', -13, 13), 1.4, 3), M['sight'])]
    hood = prism('hood', [(-14, Z + 12), (14, Z + 12), (14, Z + 32), (9, Z + 39.5), (-9, Z + 39.5), (-14, Z + 32)], 'X', X + 2, X + 22)
    cut(hood, prism('c', [(-11, Z + 17), (11, Z + 17), (11, Z + 30.5), (7.2, Z + 36.2), (-7.2, Z + 36.2), (-11, Z + 30.5)], 'X', X - 4, X + 26),
        prism('c', [(X + 24, Z + 42), (X + 24, Z + 26), (X + 14, Z + 42)], 'Y', -16, 16))
    parts.append(mat(bevel(hood, 0.9, 3), M['sight']))
    for sgn in (1, -1):
        for c in ((X + 28, Z + 9), (X + 50, Z + 8), (X + 10, Z + 15.5)):
            parts.append(screw('ss', c, 1.9, *yy(sgn, 12.6, 14.2), M['dark']))
    return join('Sight', parts)

exec(open(os.path.join(_dir, 'charge_detail.py'), encoding='utf8').read())

def build_all():
    build_materials()
    O = {}
    O['Shroud'] = build_shroud(); log('shroud')
    O['Receiver'] = build_receiver(); log('receiver')
    core = lathe('Barrel', [(92, 0), (92, 8), (262, 8), (262, 0)], 20)
    mz = lathe('mz', [(288, 0), (288, 10), (326, 10), (328, 9), (350, 9), (352, 7.5), (352, 5), (334, 5), (334, 0)], 24)
    O['Barrel'] = join('Barrel', [mat(core, M['dark']), mat(mz, M['violet'])])
    O['Magazine'] = build_magazine(); log('mag')
    O['Stock'] = build_stock()
    T = [(-10, -40), (-12, -52), (-18, -62), (-20, -67), (-17, -68), (-11, -60), (-6, -50), (-4, -40)]
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(T, 2), 'Y', -3, 3), 0.8, 3), M['dark'])
    sf = [mat(bevel(cyl('sd', (-28, -18), 5, 25.0, 28.6, 'Y', 20), 0.4, 2), M['dark']),
          mat(bevel(prism('sl', [(-28, -15.5), (-28, -20.5), (-12, -19.4), (-12, -16.6)], 'Y', 27.8, 29.6), 0.4, 2), M['dark'])]
    O['Safety'] = join('Safety', sf)
    O['Sight'] = build_sight(); log('sight')
    for o in O.values(): normals(o)
    # ---- emissive / unbaked extras
    for i in range(8):
        x0 = 113 + 17.4 * i
        O['GlowCoil%d' % (i + 1)] = mat(lathe('g', [(x0 + 1.5, 8), (x0 + 1.5, 13), (x0 + 6.5, 13), (x0 + 6.5, 8)], 20), M['glow'])
    strips = []
    for sgn in (1, -1):
        strips.append(mat(prism('g', [(100, -24.2), (268, -24.2), (279, -17.8), (290, -17.8), (290, -16.2), (278, -16.2), (267, -22.6), (100, -22.6)], 'Y', *yy(sgn, 26.6, 27.2)), M['glow']))
        strips.append(mat(box('g', 64, 92, *yy(sgn, 27.3, 27.9), -8, -5.4), M['glow']))
    O['GlowStrip'] = join('GlowStrip', strips)
    O['GlowChamber'] = mat(lathe('g', [(-3, 0), (-3, 11.5), (31, 11.5), (31, 0)], 24, (0, 14)), M['glow'])
    cell = prism('g', [(22, 0), (40, -12), (92, -12), (110, 0), (92, 12), (40, 12)], 'Y', -9, 9)
    fstrips = [mat(box('g', -30, 92, *yy(sgn, 12.3, 12.9), -148.6, -147.2), M['glow']) for sgn in (1, -1)]
    O['GlowCell'] = join('GlowCell', [mat(mtx(bevel(cell, 3.0, 2)), M['glow'])] + fstrips)
    O['GlowStock'] = join('GlowStock', [mat(box('g', -240, -128, *yy(sgn, 12.0, 12.6), 9.6, 11.0), M['glow']) for sgn in (1, -1)])
    inner = [(-11.1, SZ0 + 17), (11.1, SZ0 + 17), (11.1, SZ0 + 30.5), (7.3, SZ0 + 36.2), (-7.3, SZ0 + 36.2), (-11.1, SZ0 + 30.5)]
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', SX + 11, SX + 11.8), M['glass'])
    zr = SZ0 + 26
    ret = [box('r', SX + 12, SX + 12.1, -5, -1.5, zr - 0.4, zr + 0.4), box('r', SX + 12, SX + 12.1, 1.5, 5, zr - 0.4, zr + 0.4),
           box('r', SX + 12, SX + 12.1, -0.4, 0.4, zr + 1.5, zr + 5), box('r', SX + 12, SX + 12.1, -0.4, 0.4, zr - 5, zr - 1.5), cyl('r', (0, zr), 0.7, SX + 12, SX + 12.1, 'X', 12)]
    O['OpticDot'] = join('OpticDot', [mat(r, M['dot']) for r in ret])
    L = lambda cx, y, cz: (lambda u, v: (cx - u, y, cz + v))
    O['GlowText'] = put(rune_mesh(9, 7, 34), L(14, 28.1, -9.5), 'glow')
    O['Rune_Shroud'] = join('Rune_Shroud', [put(rune_mesh(1, 16, 118), L(176, 28.3, 28.6), 'rune'), put(rune_mesh(2, 6, 26), L(78, 27.5, 22), 'rune'),
                                             put(rune_mesh(4, 6, 26), L(78, 27.5, 4), 'rune'), put(rune_mesh(6, 5, 22), L(76, 27.5, -14), 'rune')])
    O['Rune_Receiver'] = join('Rune_Receiver', [put(rune_mesh(5, 8, 48), L(-6, 27.3, -22), 'rune')])
    pass  # magazine runes removed (floated after mag re-angle)
    O['Rune_Stock'] = put(rune_mesh(10, 12, 86), L(-184, 13.7, 16.5), 'rune')
    for n, o in O.items(): o.name = n; o.data.name = n
    def origin(n, p, kids=()):
        p = Vector(p)
        for k in (n,) + tuple(kids):
            for v in O[k].data.vertices: v.co -= p
        O[n].location = p
    origin('Trigger', (-7, 0, -40)); origin('Safety', (-28, 0, -18)); origin('Magazine', (M0[0], 0, M0[1]), ('GlowCell',))
    for o in O.values():
        for v in o.data.vertices: v.co *= 0.001
        o.location *= 0.001
    root = bpy.data.objects.new('AntiMatter', None); COL.objects.link(root)
    par = dict(GlowStock='Stock', OpticLens='Sight', OpticDot='Sight', GlowStrip='Shroud', GlowChamber='Receiver', GlowText='Receiver', GlowCell='Magazine',
               Rune_Shroud='Shroud', Rune_Receiver='Receiver', Rune_Stock='Stock')
    for i in range(8): par['GlowCoil%d' % (i + 1)] = 'Barrel'
    for n, o in O.items(): o.parent = O[par[n]] if n in par else root
    bpy.context.view_layer.update()
    log('TRIANGLES', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values()))
    return O

O = build_all()
exec(open(os.path.join(_dir, 'conform.py'), encoding='utf8').read())
(lambda *a, **k: None)(O, 'charge', 'stock', (-312, -112, -72, 45), 'Stock', bev=2.5, log=log)
(lambda *a, **k: None)(O, 'charge', [('body', (-112, 352, -58, 76), ['Receiver', 'Shroud', 'Barrel', 'Rune_Receiver', 'Rune_Shroud', 'GlowChamber', 'GlowStrip', 'GlowText', 'Safety']),
                      ('grip', (-98, -20, -100, -22), ['Receiver']),
                      ('rail', (-102, 92, -140, -88), ['Receiver'])], log=log)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'antimatter.blend'))
if 'render' in ARGS: render_shots('quick' in ARGS)
if 'bake' in ARGS:
    bake_all(O, 1024 if 'quick' in ARGS else 2048)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'antimatter_baked.blend'))
log('DONE')
