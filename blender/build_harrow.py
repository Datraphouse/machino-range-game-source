# HARROW AR-9 -- first original weapon built from the Weapon DNA Blueprint (numbers only, no reference geometry).
# Run: blender -b --python build_harrow.py -- [render] [quick] [shots a,b] [pose]
#
# SPEC (mm, x = forward along bore, z = up, y = across; origin = primary grip socket, as in the audited weapon space)
#   archetype: rifle (auto)  L 0.95-0.97 m | H/L ~0.33 | W/L ~0.086 | share ahead of grip ~0.69 | barrel ~0.6 L
#   trigger finger point (72, 75) | bore z 145 | sight peak z ~214 at x 40-135 (< 0.25 L ahead of grip)
#   magazine: conventional cluster, centre ~170 ahead of the grip, bottom z ~ -90
#   family mix: SHAPE = stamped/faceted slab language, SURFACE = clean ceremonial logic (light bone ceramic, low wear,
#               one metal accent) in our own palette: bone ceramic 70 / charcoal polymer 20 / oxidised copper + amber 10
#   own anchors (vs every audited gun): hexagonal faceted shroud with a through-window that shows the barrel,
#               single-strut triangular skeleton stock, forward-canted windowed magazine, hooded holo sight fused to the slab
import os, re
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
def _seg(a, b): return _src[_src.index(a):_src.index(b)]
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
exec(compile(_seg('def text_mesh(', 'def build_decals'), 'gun_decals', 'exec'))
exec(compile(_seg('# ------------------------------------------------------------------ cycles', 'def render_shots'), 'gun_cycles', 'exec'))

BZ = 145.0
M = {}
def build_materials():
    M['bone'] = worn('bone_ceramic', '#cdc4b0', '#b9b09c', rough=0.4, wear='#8e9093', wear_metal=1.0, wear_rough=0.3,
                     edge=0.9, patch=0.25, scratch=0.45, dirt=0.35, seed=21)
    M['char'] = worn('charcoal_poly', '#1d1e20', '#161718', rough=0.62, wear='#696b6d', wear_metal=0.3, wear_rough=0.5,
                     edge=0.8, patch=0.3, scratch=0.5, dirt=0.5, grain=0.04, seed=22)
    M['steel'] = worn('dark_steel', '#3c3e41', '#2b2d2f', metal=1.0, rough=0.38, wear='#b4b6b9', wear_rough=0.24,
                      edge=1.3, patch=0.5, scratch=0.9, dirt=0.5, pits=0.3, seed=23)
    M['copper'] = worn('ox_copper', '#a8643a', '#7f4c2e', metal=1.0, rough=0.33, wear='#dca072', wear_rough=0.2,
                       edge=0.7, patch=0.6, scratch=0.4, dirt=0.7, seed=24)
    M['brass'] = worn('brass', '#b8964a', '#96783a', metal=1.0, rough=0.3, wear='#d8bf7a', wear_rough=0.22, edge=0.4, seed=25)
    M['decal'] = simple('DECAL', '#2b2c2e', rough=0.6)
    M['decal_lt'] = simple('DECAL_LT', '#e8e4da', rough=0.55)
    M['glass'] = simple('GLASS', '#9fd0c8', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#ffb020', rough=0.4, emit='#ffa010')
    M['led'] = simple('LED', '#ffc040', rough=0.4, emit='#ffa818')
    for k in ('dot', 'led'): M[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4.0

def yy(sgn, a, b): return (min(sgn * a, sgn * b), max(sgn * a, sgn * b))

def loft(name, stations, n=28, e=0.55):
    """stations: (x, ztop, zbot, halfwidth) -> superellipse tube"""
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

HEX = [(-25, 104), (25, 104), (28, 114), (28, 166), (19, 178), (-19, 178), (-28, 166), (-28, 114)]

# ------------------------------------------------------------------ Body_Main
def build_receiver():
    u = prism('Receiver', HEX, 'X', -25, 262)
    cut(u, box('c', 150, 214, 20, 34, 136, 166),                       # ejection port (right)
        box('c', 118, 216, -34, -20, 149, 159),                        # charging-handle slot (left)
        prism('c', [(-26, 190), (-26, 166), (6, 190)], 'Y', -32, 32),  # rear top chamfer
        prism('c', [(196, 192), (268, 192), (268, 166), (214, 178.5)], 'Y', -32, 32),  # front ramp down into the shroud
        prism('c', [(-30, 98), (22, 98), (-30, 128)], 'Y', -32, 32),     # rear belly taper into the stock
        )
    parts = [mat(bevel(u, 2.4, 3), M['bone'])]
    L = [(18, 106, 1), (256, 106, 1), (254, 96), (240, 80), (230, 62), (226, 52, 1), (138, 50, 1), (132, 62), (124, 82), (112, 96), (30, 102)]
    l = prism('lower', smooth(L, 2), 'Y', -22, 22)
    cut(l, prism('c', [(146, 40), (206, 40), (205, 108), (147, 108)], 'Y', -13.8, 13.8))
    for v in l.data.vertices:                                # narrower toward the belly
        v.co.y *= 1.0 - 0.14 * max(0.0, min(1.0, (96 - v.co.z) / 46))
    parts.append(mat(bevel(l, 2.2, 3), M['bone']))
    lip = prism('lip', smooth([(134, 42, 1), (232, 42, 1), (236, 54), (130, 54)], 1), 'Y', -21, 21)
    cut(lip, prism('c', [(144, 30), (210, 30), (209, 60), (145, 60)], 'Y', -14.5, 14.5))
    parts.append(mat(bevel(lip, 1.4, 3), M['char']))
    # trigger guard (open loop = negative space under the slab)
    go = smooth([(124, 98, 1), (40, 98, 1), (34, 86), (38, 62), (52, 50), (110, 50), (122, 60), (128, 80)], 2)
    g = prism('guard', go, 'Y', -5.5, 5.5)
    cut(g, prism('c', smooth([(116, 99), (46, 99), (42, 86), (45, 66), (56, 57), (106, 57), (115, 64), (119, 82)], 2), 'Y', -8, 8))
    parts.append(mat(bevel(g, 1.4, 3), M['char']))
    for sgn in (1, -1):
        # layered faceted armour plates (proud, chamfered)
        parts.append(mat(bevel(prism('plateA', [(0, 112), (112, 112), (134, 124), (134, 160), (112, 168), (8, 168), (0, 158)], 'Y', *yy(sgn, 28.4, 31)), 0.6, 2), M['bone']))
        if sgn < 0:
            parts.append(mat(bevel(prism('plateB', [(150, 110), (252, 110), (252, 144), (226, 146), (150, 144)], 'Y', *yy(sgn, 28.4, 31)), 0.6, 2), M['bone']))
        else:
            parts.append(mat(bevel(prism('plateB', [(150, 110), (252, 110), (252, 132), (150, 132)], 'Y', *yy(sgn, 28.4, 31)), 0.6, 2), M['bone']))
        parts.append(mat(bevel(prism('magplate', [(150, 60), (214, 60), (226, 78), (230, 96), (150, 96)], 'Y', *yy(sgn, 21.6, 23.6)), 0.5, 2), M['char']))
        for c in ((10, 118), (124, 118), (10, 160), (160, 116), (244, 116), (244, 126)):
            parts.append(screw('pin', c, 2.3, *yy(sgn, 30.8, 32.6), M['steel']))
        parts.append(ribbed('grip_tex', 160, 204, 66, 90, *yy(sgn, 23.4, 24.6), 6, M['char']))
    # top rail with real slots
    rail = box('rail', 22, 206, -11, 11, 177, 184)
    cut(rail, *[box('c', 28 + 10 * i, 32.5 + 10 * i, -13, 13, 181, 186) for i in range(18)])
    parts.append(mat(bevel(rail, 0.3, 1), M['steel']))
    parts.append(mat(bevel(box('trun', 254, 266, -27, 27, 106, 165), 1.4, 3), M['steel']))
    parts.append(mat(bevel(box('magcatch', 128, 138, -7, 7, 72, 90), 0.8, 2), M['steel']))
    # selector + mag release (left), ammo-counter bezel
    parts.append(mat(bevel(cyl('sd', (36, 138), 7, -33.4, -31, 'Y', 24), 0.4, 2), M['char']))
    parts.append(mat(bevel(prism('sl', [(36, 142), (36, 134), (60, 136), (60, 140)], 'Y', -34.6, -33), 0.5, 2), M['char']))
    parts.append(mat(bevel(box('bezel', 4, 58, -32.8, -30.6, 146, 160), 0.5, 2), M['char']))
    return join('Receiver', parts)

# ------------------------------------------------------------------ Handguard (hex shroud with through-window)
def build_handguard():
    HG = [(-25, 108), (25, 108), (28, 118), (28, 158), (18, 168), (-18, 168), (-28, 158), (-28, 118)]
    h = prism('Handguard', HG, 'X', 262, 560)
    for v in h.data.vertices:                                       # taper toward the muzzle
        k = 1.0 - 0.14 * max(0.0, (v.co.x - 300) / 260)
        v.co.y *= k; v.co.z = BZ + (v.co.z - BZ) * k
        t = max(0.0, (v.co.x - 262) / 298)
        if v.co.z < BZ: v.co.z += 9 * t * t
    cutters = [cyl('c', (0, BZ), 17, 255, 570, 'X', 32),
               prism('c', smooth([(330, 130, 1), (512, 130, 1), (512, 156, 1), (330, 156, 1)], 2), 'Y', -45, 45),
               prism('c', [(500, 180), (570, 180), (570, 150)], 'Y', -45, 45), prism('c', [(530, 100), (570, 100), (570, 126)], 'Y', -45, 45)]
    for i in range(9):
        x0 = 296 + 26 * i
        cutters.append(box('c', x0, x0 + 11, -7, 7, 158, 190))
    cut(h, *cutters)
    parts = [mat(bevel(h, 2.0, 3, 40), M['bone'])]
    # hand stop flare under the front
    parts.append(mat(bevel(prism('stop', smooth([(520, 112, 1), (556, 112, 1), (556, 92), (546, 84), (534, 92)], 2), 'Y', -14, 14), 1.4, 3), M['char']))
    parts.append(mat(lathe('cap', [(552, 0), (552, 19), (558, 21), (566, 21), (570, 17), (570, 0)], 32, (0, BZ)), M['copper']))
    parts.append(mat(bevel(box('step', 262, 272, -29, 29, 106, 167), 1.0, 2), M['steel']))
    for sgn in (1, -1):
        # lower armour skirt plate, chamfered, proud of the shroud
        parts.append(mat(bevel(prism('skirt', [(276, 110), (520, 112), (540, 124), (530, 128), (290, 127), (276, 122)], 'Y', *yy(sgn, 27.4, 30)), 0.6, 2), M['bone']))
        # upper facet groove lines + window frame trim
        parts.append(mat(bevel(prism('frame', [(322, 125), (520, 125), (520, 129), (322, 129)], 'Y', *yy(sgn, 27.6, 29.2)), 0.3, 1), M['char']))
        parts.append(mat(bevel(prism('frame2', [(322, 157), (520, 157), (520, 160.5), (322, 160.5)], 'Y', *yy(sgn, 27.6, 29.2)), 0.3, 1), M['char']))
        for i in range(5):
            x0 = 290 + 6 * i
            parts.append(mat(bevel(box('flute', x0, x0 + 3, *yy(sgn, 27.8, 29.0), 134, 156), 0.3, 1), M['char']))
        parts.append(mat(prism('cu', [(276, 129.5), (316, 129.5), (316, 132), (276, 132)], 'Y', *yy(sgn, 28.2, 29.4)), M['copper']))
        for c in ((296, 140), (536, 140)):
            parts.append(screw('hs', c, 2.6, *yy(sgn, 27.6, 30.4), M['steel']))
    return join('Handguard', parts)

def build_barrel():
    prof = [(250, 0), (250, 9.0), (586, 9.0), (588, 10.5), (600, 10.5), (600, 13), (664, 13), (666, 11.5), (666, 6), (650, 6), (650, 0)]
    b = lathe('Barrel', prof, 32, (0, BZ))
    cut(b, *[box('c', 608 + 14 * i, 616 + 14 * i, -16, 16, BZ + 2, BZ + 16) for i in range(4)])   # top brake ports
    parts = [mat(b, M['steel'])]
    for i in range(10):
        parts.append(mat(lathe('fin', [(330 + 18 * i, 0), (330 + 18 * i, 11.5), (336 + 18 * i, 11.5), (336 + 18 * i, 0)], 24, (0, BZ)), M['steel']))
    parts.append(mat(lathe('rod', [(262, 0), (262, 3.0), (548, 3.0), (548, 0)], 12, (0, BZ - 19)), M['copper']))
    return join('Barrel', parts)

def build_bolt():
    b = cyl('Bolt', (0, BZ), 11.5, 116, 232, 'X', 32)
    cut(b, box('c', 150, 212, 8, 14, BZ - 6, BZ + 8))
    parts = [mat(bevel(b, 0.6, 2), M['steel'])]
    parts.append(mat(bevel(box('arm', 196, 212, -27, -10, 150, 158), 0.5, 2), M['steel']))
    parts.append(mat(bevel(cyl('knob', (204, 154), 6.5, -40, -26, 'Y', 20), 0.8, 2), M['char']))
    return join('Bolt', parts)

def build_magazine():
    m = prism('Magazine', [(148, 104), (202, 104), (208, -56), (154, -62)], 'Y', -12.5, 12.5)
    cut(m, *[prism('c', stadium(178, 40 - 30 * i, 34, 10), 'Y', -16, 16) for i in range(2)])   # side ammo windows
    parts = [mat(bevel(m, 1.6, 3), M['char'])]
    base = prism('base', smooth([(146, -56), (212, -52, 1), (216, -64), (210, -76), (150, -80), (142, -70)], 1), 'Y', -15, 15)
    parts.append(mat(bevel(base, 1.8, 3), M['char']))
    for i in range(5):                                       # rounds seen through the windows
        z = 52 - 12.5 * i
        parts.append(mat(lathe('rnd', [(156, 0), (156, 5.4), (192, 5.4), (200, 3.2), (203, 0)], 14, (0, z)), M['brass']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('rib', [(150, 98), (200, 98), (201, 82), (150, 82)], 'Y', *yy(sgn, 12.0, 14.0)), 0.4, 1), M['char']))
    mg = join('Magazine', parts)
    for v in mg.data.vertices:                               # forward cant + curve
        d = max(0.0, 100 - v.co.z)
        v.co.x += 0.0006 * d * d + 0.04 * d
    return mg

def build_grip():
    st = []
    for i in range(15):
        t = 128 * i / 14; k = t / 128
        st.append((t, 26 + 4 * sin(pi * k) + 2 * k, -26 - 4 * k - 3 * sin(pi * k), 15.5 + 2.2 * sin(pi * k)))
    g = loft('Grip', st, 24, 0.7)
    G0 = (60.0, 100.0); d = (-0.40, -0.9165); f = (0.9165, -0.40)
    for v in g.data.vertices:
        t, s = v.co.x, v.co.z
        v.co.x = G0[0] + t * d[0] + s * f[0]; v.co.z = G0[1] + t * d[1] + s * f[1]
    parts = [mat(g, M['char'])]
    cap = prism('gcap', smooth([(-14, -6), (30, -6), (30, -16, 1), (-16, -16, 1)], 1), 'Y', -16, 16)
    for v in cap.data.vertices: v.co.x -= 2
    parts.append(mat(bevel(cap, 1.5, 3), M['bone']))
    return join('Grip', parts)

def build_stock():
    S = [(-18, 176, 1), (-300, 160, 1), (-308, 150), (-308, 44), (-298, 34, 1), (-262, 36), (-150, 58), (-18, 106, 1)]
    s = prism('Stock', smooth(S, 2), 'Y', -19, 19)
    cut(s, prism('c', smooth([(-64, 156, 1), (-276, 143, 1), (-276, 64, 1), (-180, 86), (-90, 116, 1)], 2), 'Y', -24, 24))
    parts = [mat(bevel(s, 3.5, 4, 40), M['bone'])]
    for v in parts[0].data.vertices:                        # slimmer toward the butt top bar
        v.co.y *= 1.0 - 0.16 * max(0.0, min(1.0, (-v.co.x - 20) / 280))
    parts.append(ribbed('pad', -322, -308, 38, 158, -21, 21, 10, M['char'], vertical=False))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('cheek', [(-80, 150), (-236, 140), (-236, 160), (-80, 170)], 'Y', *yy(sgn, 17.4, 19.6)), 0.5, 2), M['char']))
        parts.append(screw('bs', (-40, 140), 2.6, *yy(sgn, 18.0, 20.2), M['steel']))
    parts.append(mat(bevel(box('hinge', -32, -14, -22, 22, 108, 176), 1.2, 3), M['steel']))
    parts.append(mat(bevel(box('sling', -286, -274, -4, 4, 26, 36), 1.0, 2), M['steel']))
    return join('Stock', parts)

def build_sight():
    parts = [mat(bevel(box('base', 38, 136, -15, 15, 184, 189), 0.6, 2), M['char']),
             mat(bevel(prism('body', [(40, 189), (136, 189), (136, 193.5), (64, 194.5), (40, 192)], 'Y', -15, 15), 1.2, 3), M['bone'])]
    outer = [(-21, 190), (21, 190), (21, 210), (13, 222), (-13, 222), (-21, 210)]
    inner = [(-17, 195), (17, 195), (17, 208), (10.5, 217.5), (-10.5, 217.5), (-17, 208)]
    hood = prism('hood', outer, 'X', 96, 134)
    cut(hood, prism('c', inner, 'X', 88, 142), prism('c', [(92, 226), (92, 204), (110, 226)], 'Y', -25, 25))
    parts.append(mat(bevel(hood, 0.9, 3), M['bone']))
    for sgn in (1, -1):
        parts.append(screw('ss', (116, 201), 2.0, *yy(sgn, 20.6, 22.0), M['steel']))
        parts.append(mat(bevel(box('clamp', 50, 66, *yy(sgn, 14.5, 17.5), 182, 188), 0.5, 2), M['steel']))
    dial = cyl('dial', (78, 9), 4.4, 192.5, 195, 'Z', 24)
    parts.append(mat(bevel(dial, 0.3, 1), M['copper']))
    return join('Sight', parts)

def build_all():
    build_materials()
    O = {}
    O['Receiver'] = build_receiver(); log('receiver')
    O['Handguard'] = build_handguard(); log('handguard')
    O['Barrel'] = build_barrel(); O['Bolt'] = build_bolt()
    O['Magazine'] = build_magazine(); log('mag')
    O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('stock')
    T = [(70, 96), (68, 84), (66, 72), (68, 62), (73, 62), (76, 72), (78, 84), (80, 96)]
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(T, 2), 'Y', -3.2, 3.2), 0.9, 3), M['steel'])
    O['Sight'] = build_sight(); log('sight')
    for o in O.values(): normals(o)
    inner = [(-17.1, 195), (17.1, 195), (17.1, 208), (10.6, 217.5), (-10.6, 217.5), (-17.1, 208)]
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', 126, 126.8), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, 205), 1.0, 125.6, 125.7, 'X', 12), M['dot']),
                                       mat(box('r', 125.6, 125.7, -0.4, 0.4, 208, 212), M['dot'])])
    O['AmmoLeds'] = join('AmmoLeds', [mat(bevel(box('led', 9 + 12.5 * i, 18 + 12.5 * i, -33.4, -32.6, 149, 157), 0.2, 1), M['led']) for i in range(4)])
    # decals (own foundry, own marks)
    yR = 31.75
    d = [place(text_mesh('HARROW AR-9', 58), lambda u, v: (68 - u, yR, 150 + v)),
         place(text_mesh('VESTRAL ARMS / KILN-3', 70), lambda u, v: (68 - u, yR, 133 + v)),
         place(text_mesh('SN 0447-H', 30), lambda u, v: (205 - u, yR, 121 + v))]
    for o in d: mat(o, M['decal'])
    O['Decal_Receiver'] = join('Decal_Receiver', d)
    sg = strip_mesh([gear((0, 0), 8, 6.6, 5.0, 6), gear((0, 0), 3.2, 2.6, 1.2, 6)])
    O['Decal_Stock'] = mat(place(sg, lambda u, v: (-200 - u, 19.85, 100 + v)), M['decal'])
    for n, o in O.items(): o.name = n; o.data.name = n
    for o in O.values():
        for v in o.data.vertices: v.co *= 0.001
    log('TRIANGLES', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values()))
    return O

# ------------------------------------------------------------------ rig (audited layout A: magazine rifle)
def build_rig(O):
    arm = bpy.data.armatures.new('Harrow_Rig'); rig = bpy.data.objects.new('Harrow_Rig', arm); COL.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    with bpy.context.temp_override(active_object=rig, object=rig, selected_objects=[rig]):
        bpy.ops.object.mode_set(mode='EDIT')
    E = arm.edit_bones; mm = lambda *p: Vector(p) * 0.001
    def bone(n, h, t, par=None):
        b = E.new(n); b.head = mm(*h); b.tail = mm(*t); b.roll = 0
        if par: b.parent = E[par]
        return b
    bone('Weapon_Root', (0, 0, 0), (0, 0, 60))
    bone('Body_Main', (120, 0, 145), (120, 0, 205), 'Weapon_Root')
    bone('Bolt_Carrier', (204, 0, 145), (154, 0, 145), 'Body_Main')        # points rearward = travel axis
    bone('Mag_Main', (176, 0, 100), (186, 0, 40), 'Body_Main')            # points down the mag = drop axis
    bone('Trigger', (78, 0, 96), (78, 0, 106), 'Body_Main')               # short stub, rotates about local Z (= across axis)
    bone('Muzzle_Point', (666, 0, 145), (686, 0, 145), 'Body_Main')
    with bpy.context.temp_override(active_object=rig, object=rig, selected_objects=[rig]):
        bpy.ops.object.mode_set(mode='OBJECT')
    owner = {'Bolt': 'Bolt_Carrier', 'Magazine': 'Mag_Main', 'Trigger': 'Trigger'}
    for n, o in O.items():
        b = owner.get(n, 'Body_Main')
        vg = o.vertex_groups.new(name=b); vg.add(list(range(len(o.data.vertices))), 1.0, 'REPLACE')
        md = o.modifiers.new('rig', 'ARMATURE'); md.object = rig; o.parent = rig
    for pb in rig.pose.bones:
        pb.rotation_mode = 'QUATERNION'
    def lim_loc(pb, ymax):
        c = pb.constraints.new('LIMIT_LOCATION'); c.owner_space = 'LOCAL'
        for ax in 'xz': setattr(c, 'use_min_' + ax, True); setattr(c, 'use_max_' + ax, True)
        c.use_min_y = True; c.use_max_y = True; c.max_y = ymax
        r = pb.constraints.new('LIMIT_ROTATION'); r.owner_space = 'LOCAL'; r.use_limit_x = r.use_limit_y = r.use_limit_z = True
    P = rig.pose.bones
    lim_loc(P['Bolt_Carrier'], 0.052)      # 52 mm bolt stroke
    lim_loc(P['Mag_Main'], 0.16)           # mag drops 160 mm along its own axis
    r = P['Trigger'].constraints.new('LIMIT_ROTATION'); r.owner_space = 'LOCAL'
    r.use_limit_x = r.use_limit_y = r.use_limit_z = True; r.min_z = radians(-18); r.max_z = 0   # local Z = -world Y
    c = P['Trigger'].constraints.new('LIMIT_LOCATION'); c.owner_space = 'LOCAL'
    for ax in 'xyz': setattr(c, 'use_min_' + ax, True); setattr(c, 'use_max_' + ax, True)
    return rig

def render(quick, names):
    setup_cycles(64 if quick else 200)
    w = bpy.data.worlds.new('w'); scene.world = w
    try: w.use_nodes = True
    except Exception: pass
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.13, 0.135, 0.14, 1); bg.inputs[1].default_value = 0.55
    C0 = Vector((0.18, 0, 0.06))
    def light(name, loc, size, power):
        l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power
        o = bpy.data.objects.new(name, l); COL.objects.link(o); o.location = loc
        o.rotation_euler = (C0 - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    light('key', (0.6, 1.4, 1.3), 1.4, 110); light('fill', (0.4, -1.5, 0.4), 1.8, 35); light('rim', (-1.2, 0.2, 1.0), 1.0, 90)
    cam = bpy.data.cameras.new('cam'); cam.clip_start = 0.01
    co = bpy.data.objects.new('cam', cam); COL.objects.link(co); scene.camera = co
    scene.render.resolution_x, scene.render.resolution_y = (1280, 720) if quick else (1920, 1080)
    scene.view_settings.view_transform = 'AgX'
    out = os.path.join(ROOT, 'renders', 'harrow'); os.makedirs(out, exist_ok=True)
    shots = {'hero': ('P', (0.95, 1.25, 0.42), (0.17, 0, 0.06), 50),
             'side': ('O', (0.18, 2.0, 0.06), (0.18, 0, 0.06), 1.08),          # right side, muzzle left
             'left': ('O', (0.18, -2.0, 0.06), (0.18, 0, 0.06), 1.08),         # left side, muzzle right (library framing)
             'rear': ('P', (-0.75, -0.7, 0.45), (0.12, 0, 0.11), 50),
             'detail': ('P', (0.35, 0.42, 0.26), (0.12, 0, 0.13), 50),
             'fp': ('P', (-0.20, 0.0, 0.2065), (0.6, 0, 0.2065), 32)}                # first-person-ish eye line
    for n in names:
        typ, loc, tgt, k = shots[n]
        cam.type = 'ORTHO' if typ == 'O' else 'PERSP'
        if typ == 'O': cam.ortho_scale = k
        else: cam.lens = k
        co.location = loc; co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        scene.render.filepath = os.path.join(out, n + ('_pose' if 'pose' in ARGS else '') + '.png')
        bpy.ops.render.render(write_still=True); log('rendered', n)

O = build_all()
if 'bake' in ARGS:                                   # game export: no Blender armature (anim.js builds the runtime rig from part pivots)
    from mathutils import Vector as _V
    O['OpticLed1'] = O.pop('AmmoLeds'); O['OpticLed1'].name = 'OpticLed1'
    for n, p in {'Magazine': (176, 0, 100), 'Trigger': (78, 0, 96), 'Bolt': (204, 0, 145)}.items():
        p = _V(p) * 0.001
        for v in O[n].data.vertices: v.co -= p
        O[n].location = p
    root = bpy.data.objects.new('HarrowAR9', None); COL.objects.link(root)
    for o in O.values(): o.parent = root
    bpy.context.view_layer.update()
    GROUPS = {'upper': ['Receiver', 'Handguard', 'Sight'], 'lower': ['Stock', 'Grip', 'Magazine', 'Trigger'], 'attach': ['Barrel', 'Bolt']}
    _b = _src[_src.index('def bake_all('):_src.index("    log('exported glb')")] + "    log('exported glb')" + chr(10)
    for a, b in [("'game', 'assets'", "'game', 'assets_hw'"), ("'sidearm09.glb'", "'harrow.glb'")]:
        assert a in _b, a; _b = _b.replace(a, b)
    exec(compile(_b, 'gun_bake', 'exec'))
    bake_all(O, 1024 if 'quick' in ARGS else 2048)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'harrow_baked.blend'))
    log('DONE'); raise SystemExit
rig = build_rig(O)
if 'pose' in ARGS:                                   # mechanics check: bolt back, mag half out, trigger pulled
    P = rig.pose.bones
    P['Bolt_Carrier'].location = (0, 0.052, 0); P['Mag_Main'].location = (0, 0.06, 0)
    from mathutils import Quaternion
    P['Trigger'].rotation_quaternion = Quaternion((0, 0, 1), radians(-16))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'harrow.blend'))
if 'render' in ARGS:
    names = ARGS[ARGS.index('shots') + 1].split(',') if 'shots' in ARGS else ['hero', 'side', 'left', 'rear', 'detail', 'fp']
    render('quick' in ARGS, names)
log('DONE')
