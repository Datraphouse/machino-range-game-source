# RYUJIN single-shot break-action launcher (Uncommon Grade). Ref: Uncommon Grade/Ryujin.jpg (single steep front-left 3/4 photo, muzzle
# toward camera: too foreshortened to trace, so proportions are judged and checked with a matching 'ref' camera). Units: this build
# uses MMPX = 1 with PX0 = PY0 = 0, so P(px, py) takes mm behind the muzzle (px) and mm below the bore (py).
# Identity: faceted olive armoured muzzle housing with a 40 mm bore and steel liner, side hinge disc with a gear badge, red main tube
# with a slanted rib grille over its rear half, dark ribbed under-rail, steel top spine with latch blocks, tall flip-up frame sight with
# four green glow dots, black vertical foregrip on a scrolled bracket, red pistol grip and trigger guard, steel rear cap.
# Original markings ("JF-RYU-02 // SER.0417", "RYUJIN // FOUNDRY SPEC", gear badge) replace the reference's text and logo.
# Run: blender -b --python build_ryu.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'ryu', 'assets_uc_ryu', 'ryu.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.3, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.1, 1.3, 0.35), C0), 'side': (rel(0.0, 1.8, 0.0), C0), 'rear': (rel(-1.1, 1.2, 0.4), C0),
         'right': (rel(1.1, -1.5, 0.3), C0), 'ref': ((0.62, 0.78, 0.32), (-0.26, 0, -0.03)), 'detail': (rel(0.3, 0.4, 0.1), (-0.1, 0, 0.0))}
GROUPS = {'upper': ['Housing', 'Tube', 'Spine', 'Sight', 'Decals'], 'lower': ['Fore', 'Grip', 'Cap'], 'attach': ['Trigger', 'Glow']}
RT = 46.0                                                             # main tube radius
HY = 62.0                                                             # housing half width
def X(px): return -px
def Z(py): return -py
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
def V3(px, py, y=0.0): return Vector((X(px), y, Z(py)))
OZ = 122.0

def materials():
    base_materials()
    M['od'] = worn('ryu_od', '#5c5e44', '#52543d', metal=0.4, rough=0.48, wear='#bcbca4', wear_rough=0.28, edge=1.7, patch=0.7, scratch=1.0, dirt=0.8, seed=2701)
    M['rd'] = worn('ryu_rd', '#8a3a30', '#7a322a', metal=0.2, rough=0.5, wear='#c89a90', wear_rough=0.3, edge=1.5, patch=0.6, scratch=0.8, dirt=0.8, seed=2703)
    M['gm'] = worn('ryu_gm', '#4a4c4e', '#404244', metal=1.0, rough=0.38, wear='#a0a4a8', wear_rough=0.2, edge=1.5, patch=0.5, scratch=0.8, dirt=0.7, seed=2705)
    M['pol'] = worn('ryu_pol', '#232526', '#1c1e1f', metal=0.0, rough=0.65, wear='#4e5254', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=2707)
    M['wh'] = simple('ryu_white', '#e4e4dc', 0.5)
    M['led'] = simple('ryu_led', '#60ff80', 0.4, emit='#40ff60')

def rod(p0, p1, r, m, seg=12):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

def gear_badge(cx, cy, sgn, y, R, m):
    out = []
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.8) * cos(2 * pi * k / 24), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.8) * sin(2 * pi * k / 24)) for k in range(24)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.3))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.58 * cos(2 * pi * k / 24), Z(cy) + R * 0.58 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    out.append(g)
    for dx, h in ((-0.3, 0.55), (-0.1, 0.85), (0.1, 0.45), (0.3, 0.7)):
        x0 = X(cx) + dx * R; z0 = Z(cy) - 0.4 * R
        out.append(_flat_prism('bld', [(x0 - 0.07 * R, z0), (x0 + 0.07 * R, z0), (x0 + 0.07 * R, z0 + h * R), (x0 - 0.07 * R, z0 + h * R)], 'Y', *yy(sgn, y, y + 0.3)))
    return [mat(o, m) for o in out]

# ------------------------------------------------------------------ armoured muzzle housing
SECT = [(-30, 72), (30, 72), (HY, 38), (HY, -34), (36, -68), (-36, -68), (-HY, -34), (-HY, 38)]   # (y, z) octagon
def loft_sections(name, stations):
    """closed loft through (x, [(y, z) ...]) stations with equal point counts"""
    bm = bmesh.new(); rings = []
    for x, pts in stations:
        rings.append([bm.verts.new((x, y, z)) for y, z in pts])
    n = len(rings[0])
    for a, b in zip(rings, rings[1:]):
        for j in range(n): bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    return o

def build_housing():
    front = chamfer_poly([(y, z) for y, z in SECT], 4)
    mid = chamfer_poly([(y * 0.95, z * 0.95) for y, z in SECT], 4)
    rear = chamfer_poly([(y * 0.8, z * 0.78) for y, z in SECT], 4)
    nose = chamfer_poly([(y * 0.8, z * 0.8) for y, z in SECT], 4)
    h = loft_sections('Housing', [(X(0), nose), (X(22), front), (X(95), mid), (X(170), rear)])
    cs = [cyl('c', (0, 0), 25, X(200), X(-10), 'X', 40)]
    for sgn in (1, -1):
        cs.append(_flat_prism('c', [(X(70), 0), (X(175), -46), (X(175), 46)], 'Y', *yy(sgn, HY - 24, HY + 10)))
    cut(h, *cs)
    parts = [mat(bevel(h, 1.6, 2), M['od'])]
    liner = lathe('liner', [(X(160), 25), (X(160), 33), (X(-6), 33), (X(-12), 30), (X(-12), 25)], 48, (0, 0))
    parts.append(mat(bevel(liner, 0.6, 2), M['gm']))
    parts.append(mat(lathe('bore', [(X(165), 0), (X(165), 25.2), (X(20), 25.2), (X(20), 0)], 40, (0, 0)), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('hinge', P(100, 0), 11, *yy(sgn, HY - 26, HY - 12), 'Y', 32), 0.8, 2), M['gm']))
        parts.append(mat(bevel(cyl('hpin', P(100, 0), 5, *yy(sgn, HY - 12, HY - 9), 'Y', 20), 0.4, 1), M['steel']))
        for dz in (-28, 28):
            parts.append(mat(bevel(cyl('bolt', P(80, dz), 4.2, *yy(sgn, HY - 4, HY + 0.6), 'Y', 6), 0.3, 1), M['gm']))
        parts.extend(gear_badge(45, -38, sgn, HY - 1.0, 13, M['wh']))
    return join('Housing', parts)

# ------------------------------------------------------------------ red tube with slanted rib grille, under-rail, spine
def build_tube():
    parts = [mat(cyl('Tube', (0, 0), RT, X(560), X(150), 'X', 56), M['rd'])]
    parts.append(mat(lathe('sleeve', [(X(545), 0), (X(545), RT + 0.6), (X(320), RT + 0.6), (X(320), 0)], 56, (0, 0)), M['dark']))
    for k in range(14):
        x0 = 300 + 16 * k
        pts = []
        for j in range(9):
            a = radians(-20 + 220 * j / 8)
            pts.append(Vector((X(x0 + 100 * j / 8), (RT + 2.6) * cos(a), (RT + 2.6) * sin(a))))
        if X(pts[-1].x) > 560: continue
        tp = tube_path_flat('rib', pts, 4.5, 3.0)
        parts.append(mat(tp, M['rd']))
    for x in (150, 318, 548):
        parts.append(mat(lathe('band', [(X(x + 6), 0), (X(x + 6), RT + 3), (X(x - 6), RT + 3), (X(x - 6), 0)], 56, (0, 0)), M['gm']))
    rail = box('rail', X(560), X(160), -22, 22, -RT - 14, -RT + 6)
    for sgn in (1, -1):
        for k in range(5):
            kgroove(rail, [(165, RT + 0 + 3 * k + 1), (555, RT + 3 * k + 1)], sgn, 22, 1.0, 0.8)
    parts.append(mat(bevel(rail, 0.8, 2), M['gm']))
    return join('Tube', parts)

def tube_path_flat(name, pts, w, h):
    """flat strip swept along pts, lying on the tube surface (radial thickness h, width w along the tangent normal)"""
    bm = bmesh.new(); prev = None
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        Rn = Vector((0, p.y, p.z)).normalized(); B = T.cross(Rn).normalized()
        ring = [bm.verts.new(p + B * (-w / 2) - Rn * h / 2), bm.verts.new(p + B * (w / 2) - Rn * h / 2),
                bm.verts.new(p + B * (w / 2) + Rn * h / 2), bm.verts.new(p + B * (-w / 2) + Rn * h / 2)]
        if prev:
            for j in range(4): bm.faces.new((prev[j], prev[(j + 1) % 4], ring[(j + 1) % 4], ring[j]))
        else:
            bm.faces.new(ring[::-1])
        prev = ring
    bm.faces.new(prev)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    return o

def build_spine():
    s = box('Spine', X(565), X(150), -13, 13, RT - 4, RT + 10)
    parts = [mat(bevel(s, 1.0, 2), M['gm'])]
    for x0, x1 in ((300, 350), (440, 520)):
        blk = prism('latch', cp([(x0, -RT - 10), (x1, -RT - 10), (x1 + 6, -RT - 20), (x0 + 8, -RT - 22)], 2), 'Y', -18, 18)
        parts.append(mat(bevel(blk, 0.8, 2), M['gm']))
    return join('Spine', parts)

# ------------------------------------------------------------------ flip-up frame sight
def build_sight():
    fr = prism('Sight', cp([(200, -RT - 8), (258, -RT - 8), (262, -178), (196, -178)], 3), 'Y', -4, 4)
    cut(fr, prism('c', cp([(208, -RT - 18), (250, -RT - 18), (252, -168), (206, -168)], 2), 'Y', -6, 6))
    parts = [mat(bevel(fr, 0.6, 2), M['gm'])]
    base = prism('sb', cp([(185, -RT + 4), (275, -RT + 4), (268, -RT - 12), (192, -RT - 12)], 3), 'Y', -16, 16)
    parts.append(mat(bevel(base, 0.8, 2), M['gm']))
    parts.append(mat(bevel(cyl('piv', P(229, -RT - 8), 6, -18, 18, 'Y', 20), 0.4, 1), M['steel']))
    return join('Sight', parts)

# ------------------------------------------------------------------ foregrip, pistol grip, cap
def build_fore():
    br = prism('brk', smooth(PP([(180, RT + 10), (270, RT + 10), (262, RT + 34), (240, RT + 40), (210, RT + 40), (186, RT + 30)]), 1), 'Y', -18, 18)
    parts = [mat(bevel(br, 1.2, 2), M['gm'])]
    for sgn in (1, -1):
        for cx in (192, 258):
            parts.append(mat(bevel(cyl('scroll', P(cx, RT + 24), 7, *yy(sgn, 18, 21), 'Y', 20), 0.5, 1), M['gm']))
    g = prism('Fore', smooth(PP([(200, RT + 38), (252, RT + 38), (255, RT + 140), (246, RT + 152), (206, RT + 152), (198, RT + 140)]), 1), 'Y', -17, 17)
    for sgn in (1, -1):
        for k in range(4):
            kgroove(g, [(200, RT + 70 + 22 * k), (215, RT + 70 + 22 * k)], sgn, 17, 1.2, 0.8)
    parts.append(mat(bevel(g, 3.0, 3), M['pol']))
    for sgn in (1, -1):
        for k in range(2):
            parts.append(kplate([(240, RT + 60 + 30 * k), (252, RT + 60 + 30 * k), (252, RT + 84 + 30 * k), (240, RT + 84 + 30 * k)], sgn, 17, 1.4, M['pol'], ch=2))
    return join('Fore', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(470, RT - 4), (545, RT - 4), (548, RT + 20), (600, RT + 150), (600, RT + 160), (560, RT + 166), (535, RT + 160), (505, RT + 40), (470, RT + 30)]), 1), 'Y', -16, 16)
    cut(g, prism('c', smooth(PP([(478, RT + 8), (512, RT + 8), (522, RT + 40), (500, RT + 48), (478, RT + 30)]), 1), 'Y', -20, 20))
    parts = [mat(bevel(g, 2.2, 3), M['rd'])]
    for sgn in (1, -1):
        parts.append(kplate([(540, RT + 70), (575, RT + 70), (595, RT + 145), (562, RT + 152)], sgn, 16, 0.8, M['pol'], ch=4))
    parts.append(mat(bevel(prism('gb', smooth(PP([(535, RT + 158), (600, RT + 152), (605, RT + 166), (540, RT + 172)]), 1), 'Y', -17, 17), 1.0, 2), M['pol']))
    return join('Grip', parts)

def build_cap():
    c = lathe('Cap', [(X(548), 0), (X(548), RT + 3), (X(575), RT + 1), (X(592), RT - 12), (X(598), 22), (X(598), 0)], 48, (0, 0))
    parts = [mat(bevel(c, 0.8, 2), M['gm'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('ch', P(570, 0), 9, *yy(sgn, RT - 2, RT + 4), 'Y', 20), 0.5, 1), M['gm']))
    return join('Cap', parts)

def build_all():
    materials()
    O = {}
    O['Housing'] = build_housing(); O['Tube'] = build_tube(); O['Spine'] = build_spine(); O['Sight'] = build_sight(); log('upper')
    O['Fore'] = build_fore(); O['Grip'] = build_grip(); O['Cap'] = build_cap(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(492, RT + 10), (502, RT + 10), (506, RT + 26), (500, RT + 38), (493, RT + 36), (497, RT + 24)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['gm'])
    g = []
    for sgn in (1, -1):
        for cx, cz in ((203, 140), (203, 105)):
            g.append(mat(cyl('Glow', P(cx, -cz), 2.4, *yy(sgn, 3.8, 5.0), 'Y', 12), M['led']))
        for cx, cz in ((255, 140), (255, 105)):
            g.append(mat(cyl('Glow', P(cx, -cz), 2.4, *yy(sgn, 3.8, 5.0), 'Y', 12), M['led']))
    O['Glow'] = join('Glow', g)
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.8, X(230), X(229.6), 'X', 12), M['dot'])])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF-RYU-02 // SER.0417', 90), lambda u, v, s=sgn: (X(150) - s * u, s * (HY - 6.6), Z(-56) + v)))
        d.append(place(text_mesh('RYUJIN', 70), lambda u, v, s=sgn: (X(205) - s * u, s * (RT + 0.4), Z(-8) + v)))
        d.append(place(text_mesh('FOUNDRY SPEC // GREEN', 90), lambda u, v, s=sgn: (X(205) - s * u, s * (RT + 0.4), Z(8) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(229), 1), round(OZ, 1))
    return finish(O, 'Ryujin', dict(Decals='Tube', OpticDot='Sight', Glow='Sight'), {'Trigger': P3(497, RT + 10), 'Sight': P3(229, -RT - 8)})

run(build_all, 'ryu')
