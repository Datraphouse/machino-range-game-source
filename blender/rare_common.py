# Rare Grade prelude (= gun2_common + Glow* parts skip the bake + form3d + oloft). Derived from the second weapon series prelude (First Reissue, Home Defender, All-Trusted, P.E.B, First Response).
# Usage inside build_<id>.py:   GID, ASSETS, GLB = 'reissue', 'assets_fr', 'reissue.glb'; exec(open(.../gun2_common.py).read())
# Gives: every helper of build_gun.py, loft(), P(px, py) image->mm mapping, shared materials, finish(O, root, par, origins).
import os, re
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
def _seg(a, b): return _src[_src.index(a):_src.index(b)]
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
exec(compile(_seg('def text_mesh(', 'def build_decals'), 'gun_decals', 'exec'))
_tail = _seg('# ------------------------------------------------------------------ cycles', 'O = build_all()')
for a, b in [("'renders'", "'renders', GID"), ("'game', 'assets'", "'game', ASSETS"), ("'sidearm09.glb'", "GLB"),
             ("target=(0.13, 0, -0.03)", "target=C0"),
             ("light('key', (0.45, 0.55, 0.55), 0.6, 14)", "light('key', (1.2, 1.4, 1.4), 1.6, 100)"),
             ("light('fill', (-0.4, 0.6, 0.05), 0.8, 4)", "light('fill', (-1.0, 1.5, 0.1), 2.0, 28)"),
             ("light('rim', (0.1, -0.5, 0.4), 0.5, 8)", "light('rim', (0.3, -1.3, 1.0), 1.3, 56)"),
             ("n.startswith('Decal') or (n.startswith('Optic') and n != 'Optic')", "n.startswith(('Decal', 'Glow')) or (n.startswith('Optic') and n != 'Optic')")]:
    assert a in _tail, a
    _tail = _tail.replace(a, b)
_tail = re.sub(r"shots = \{.*?\}\n", "shots = SHOTS\n", _tail, flags=re.S)
_tail = _tail.replace("GROUPS = {", "_UNUSED = {", 1)
_tail = _tail.replace("mats = {s.material for o in objs for s in o.material_slots}", "mats = {s.material for o in objs for s in o.material_slots if s.material}")   # empty slots (joins) crashed the P.E.B bake
assert "        try: bpy.ops.uv.pack_islands" in _tail
_tail = _tail.replace("        try: bpy.ops.uv.pack_islands", "        if 'UV_HOOK' in globals(): UV_HOOK(objs)\n        try: bpy.ops.uv.pack_islands", 1)
UV_W = {}                                                              # per gun: {material tail: texture scale}, e.g. {'red': 1.8, 'gln': .5}
import numpy as np
def UV_HOOK(objs):                                                      # default: weight islands by material and shrink sliver faces, which otherwise unwrap across the whole atlas
    for o in objs:
        w = [UV_W.get(q.material.name.split('_', 1)[-1].split('.')[0].rstrip('0123456789'), 1.) if q.material else 1. for q in o.material_slots] or [1.]; bm = bmesh.from_edit_mesh(o.data); L = bm.loops.layers.uv.active; n = 0
        A = [f.calc_area() for f in bm.faces]; U = []
        for f in bm.faces:
            q = [l[L].uv for l in f.loops]; U.append(abs(sum(q[i - 1].x * q[i].y - q[i].x * q[i - 1].y for i in range(len(q)))) / 2)
        k = float(np.median([u / a for f, a, u in zip(bm.faces, A, U) if f.select and a > 1e-7 and u > 0] or [1.]))
        for f, a, u in zip(bm.faces, A, U):
            if u > 1e-5 and u > 40 * k * a:
                c = f.loops[0][L].uv.copy(); n += 1
                for l in f.loops: l[L].uv = c + (l[L].uv - c) * 1e-3
            if not f.select: continue                                      # shared-swatch lettering and wires are placed later
            s_ = w[min(f.material_index, len(w) - 1)]
            if s_ != 1.:
                for l in f.loops: l[L].uv *= s_
        bmesh.update_edit_mesh(o.data)
        print('UV hook', o.name, 'slivers', n, 'weights', sorted(set(w)), flush=True)
exec(compile(_tail, 'gun_tail', 'exec'))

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

def yy(sgn, a, b): return (min(sgn * a, sgn * b), max(sgn * a, sgn * b))

# image px -> mm (x forward = muzzle, z up). Set PX0, PY0, MMPX per gun before use; muzzle on the LEFT of the ref image.
def P(px, py): return ((PX0 - px) * MMPX, (PY0 - py) * MMPX)
def P3(px, py): return Vector(((PX0 - px) * MMPX, 0.0, (PY0 - py) * MMPX))
def PP(pts): return [P(*p) for p in pts]

M = {}
def base_materials():
    M['olive'] = worn('olive', '#4f5539', '#434830', rough=0.55, edge=2.2, patch=0.95, scratch=1.0, dirt=0.9, seed=1)
    M['olive2'] = worn('olive2', '#5a5f44', '#4b503a', rough=0.5, edge=2.4, patch=1.0, scratch=1.0, dirt=0.8, seed=12)
    M['grey'] = worn('greypaint', '#6b6c66', '#5a5b55', rough=0.5, edge=2.0, patch=0.9, scratch=0.9, dirt=0.7, seed=13)
    M['gun'] = worn('gunmetal', '#454749', '#303234', metal=1.0, rough=0.44, wear='#b0b2b4', wear_rough=0.26, edge=1.8, patch=0.85, scratch=1.0,
                    dirt=0.7, rust=0.3, pits=0.7, gouge=0.7, seed=5)
    M['steel'] = worn('steel', '#7a7c7e', '#5f6163', metal=1.0, rough=0.35, wear='#c8c9cb', wear_rough=0.2, edge=1.5, patch=0.8, scratch=1.0,
                      dirt=0.5, rust=0.25, pits=0.6, gouge=0.5, seed=6)
    M['dark'] = worn('darksteel', '#2a2b2c', '#202122', metal=0.85, rough=0.5, wear='#96968f', edge=1.2, patch=0.35, scratch=0.5, dirt=0.4, seed=7)
    M['poly'] = worn('poly', '#2f3131', '#252727', rough=0.62, wear='#7d807c', wear_metal=0.4, wear_rough=0.45, edge=1.5, patch=0.5, scratch=0.7,
                     dirt=0.7, grain=0.04, seed=8)
    M['rubber'] = worn('rubber', '#1f2020', '#191a1a', rough=0.85, wear='#4a4b48', wear_metal=0.0, wear_rough=0.8, edge=0.6, patch=0.3, scratch=0.2,
                       dirt=0.8, grain=0.08, seed=14)
    M['rust'] = worn('rusty', '#5c5a55', '#4a4640', metal=0.8, rough=0.55, wear='#a8a7a2', edge=1.6, patch=0.9, scratch=0.8, dirt=0.9, rust=1.0,
                     pits=1.0, gouge=0.6, seed=15)
    M['copper'] = worn('copper', '#b86a3c', '#8e4f2c', metal=1.0, rough=0.3, wear='#e0a070', wear_rough=0.2, edge=0.6, patch=0.4, scratch=0.4,
                       dirt=0.5, seed=16)
    M['brass'] = worn('brass', '#b8964a', '#96783a', metal=1.0, rough=0.3, wear='#d8bf7a', wear_rough=0.22, edge=0.4, patch=0.2, scratch=0.3, dirt=0.4, seed=11)
    M['hose'] = worn('hose', '#2c2d30', '#222326', rough=0.7, wear='#555555', wear_metal=0.0, wear_rough=0.7, edge=0.4, patch=0.3, scratch=0.2, dirt=0.6, grain=0.1, seed=17)
    M['hoseb'] = worn('hoseblue', '#2a3d5c', '#22324a', rough=0.65, wear='#555566', wear_metal=0.0, wear_rough=0.7, edge=0.4, patch=0.3, scratch=0.2, dirt=0.6, grain=0.1, seed=18)
    M['decal'] = simple('DECAL', '#d8d6ca', rough=0.62)
    M['yellow'] = simple('YELLOWDECAL', '#d8b020', rough=0.6)
    M['red'] = simple('REDDECAL', '#a02818', rough=0.6)
    M['glass'] = simple('GLASS', '#5a8a90', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#ff3020', rough=0.4, emit='#ff2010')
    M['led'] = simple('LED', '#ffb020', rough=0.4, emit='#ffa010')
    M['cyan'] = simple('CYAN', '#60f0e0', rough=0.4, emit='#40e8d8')
    for k in ('dot', 'led', 'cyan'): M[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4.0

def quad(x0, x1, z0, z1):
    c = ((x0 + x1) / 2, (z0 + z1) / 2)
    return ([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [c, c, c, c])

def holo(x0, zb, s=1.0, mbody=None):
    """EOTech-style holographic sight: base x0..x0+60*s at height zb. Returns parts + lens + dot objects."""
    mb = mbody or M['olive']
    def X(v): return x0 + v * s
    def Z(v): return zb + v * s
    parts = [mat(bevel(box('hb', X(0), X(62), -12 * s, 12 * s, Z(0), Z(6)), 0.6, 2), M['dark']),
             mat(bevel(prism('hbody', smooth([(X(0), Z(5)), (X(62), Z(5)), (X(62), Z(16)), (X(30), Z(18)), (X(4), Z(14))], 1), 'Y', -15 * s, 15 * s), 1.6, 3), mb)]
    hood = prism('hood', smooth([(-17 * s, Z(14)), (17 * s, Z(14)), (17 * s, Z(38)), (11 * s, Z(46)), (-11 * s, Z(46)), (-17 * s, Z(38))], 1), 'X', X(36), X(62))
    cut(hood, prism('c', [(-13 * s, Z(18)), (13 * s, Z(18)), (13 * s, Z(36)), (8.5 * s, Z(42)), (-8.5 * s, Z(42)), (-13 * s, Z(36))], 'X', X(30), X(70)))
    parts.append(mat(bevel(hood, 1.2, 3), mb))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('btn', X(10), X(20), *yy(sgn, 15 * s, 17 * s), Z(8), Z(13)), 0.5, 2), M['dark']))
        parts.append(mat(bevel(box('btn', X(22), X(32), *yy(sgn, 15 * s, 17 * s), Z(8), Z(13)), 0.5, 2), M['dark']))
        parts.append(screw('hs', (X(52), Z(10)), 1.6 * s, *yy(sgn, 15 * s, 16.6 * s), M['dark']))
    lens = mat(prism('OpticLens', [(-13 * s, Z(18)), (13 * s, Z(18)), (13 * s, Z(36)), (8.5 * s, Z(42)), (-8.5 * s, Z(42)), (-13 * s, Z(36))], 'X', X(48), X(48.6)), M['glass'])
    dz = Z(29)
    dot = join('OpticDot', [mat(cyl('r', (0, dz), 0.9 * s, X(47.6), X(47.7), 'X', 12), M['dot']),
                            mat(box('r', X(47.6), X(47.7), -6 * s, -2.5 * s, dz - 0.3, dz + 0.3), M['dot']), mat(box('r', X(47.6), X(47.7), 2.5 * s, 6 * s, dz - 0.3, dz + 0.3), M['dot']),
                            mat(box('r', X(47.6), X(47.7), -0.3, 0.3, dz - 6 * s, dz - 2.5 * s), M['dot'])])
    return parts, lens, dot

def finish(O, rootname, par, origins, scale=0.001):
    for o in O.values(): normals(o)
    for n, o in O.items(): o.name = n; o.data.name = n
    for n, p in origins.items():
        p = Vector(p)
        for v in O[n].data.vertices: v.co -= p
        O[n].location = p
    for o in O.values():
        for v in o.data.vertices: v.co *= scale
        o.location *= scale
    root = bpy.data.objects.new(rootname, None); COL.objects.link(root)
    for n, o in O.items(): o.parent = O[par[n]] if n in par else root
    bpy.context.view_layer.update()
    log('TRIANGLES', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values()),
        {n: sum(len(p.vertices) - 2 for p in o.data.polygons) for n, o in O.items()})
    return O

POST = None
def run(build_all, blendname):
    O = build_all()
    if POST: POST(O)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, blendname + '.blend'))
    if 'render' in ARGS:
        hid = [o for n, o in O.items() if n in ('Case', 'Shell', 'Round', 'Grenade', 'Cell')]
        for o in hid: o.hide_render = True
        render_shots('quick' in ARGS)
        for o in hid: o.hide_render = False
    if 'bake' in ARGS:
        bake_all(O, 1024 if 'quick' in ARGS else 2048)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, blendname + '_baked.blend'))
    log('DONE')

def _interp(pts, x):
    pts = sorted(pts)
    if x <= pts[0][0]: return pts[0][1]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        if a <= x <= b: return za + (zb - za) * (x - a) / max(b - a, 1e-9)
    return pts[-1][1]

def plof(name, top, bot, hw, px0, px1, ns=28, n=32, e=0.32):
    """loft in image-px space: top/bot = [(px, py)] outlines, hw = mm half width (number or [(px, hw)])"""
    st = []
    for i in range(ns + 1):
        px = px0 + (px1 - px0) * i / ns
        h = hw if isinstance(hw, (int, float)) else _interp(hw, px)
        st.append((P(px, 0)[0], P(0, _interp(top, px))[1], P(0, _interp(bot, px))[1], h))
    st.sort(key=lambda s: s[0])
    ob = loft(name, st, n, e)
    if SEAMS:
        hmax = max(s[3] for s in st); cutters = []
        x0, x1 = st[0][0], st[-1][0]; L = x1 - x0; k = max(1, int(L / 70))
        for i in range(1, k):
            x = x0 + L * i / k
            zt = _interp([(s[0], s[1]) for s in st], x); zb = _interp([(s[0], s[2]) for s in st], x)
            for sg in (1, -1):
                cutters.append(box('c', x - 1.0, x + 1.0, *yy(sg, hmax - 1.6, hmax + 8), zb - 2, zt + 2))
        # horizontal layer seam ~32% down from the top
        for sg in (1, -1):
            pts = [(s[0], s[1] - 0.32 * (s[1] - s[2])) for s in st]
            band = [(x, z + 1.0) for x, z in pts] + [(x, z - 1.0) for x, z in reversed(pts)]
            cutters.append(_flat_prism('c', band, 'Y', *yy(sg, hmax - 1.6, hmax + 8)))
        cut(ob, *cutters)
    return ob
SEAMS = True

def slab_cut(ob, poly_px, hw=80):
    """remove everything inside an image-px polygon (through the full width)"""
    return cut(ob, prism('c', PP(poly_px), 'Y', -hw, hw))

# ---------------- reference-style detail kit (layered plates, rimmed pockets, grooves, pins, gaps) ----------------
def kplate(pts_px, sgn, y0, t, m, ch=3.0, rim=0.0, depth=1.2, bev=0.6):
    """chamfered plate in px space on side sgn, from |y0| outward by t. rim>0 -> recessed pocket inside a rim"""
    pts = chamfer_poly(PP(pts_px), ch) if ch else PP(pts_px)
    pl = _flat_prism('kp', pts, 'Y', *yy(sgn, y0, y0 + t))
    if rim:
        inner = _offset(pts, rim)
        cut(pl, _flat_prism('c', inner, 'Y', *yy(sgn, y0 + t - depth, y0 + t + 3)))
    return mat(bevel(pl, bev, 2), m)

def kgroove(ob, line_px, sgn, ysurf, w=1.6, d=1.3):
    """engrave a groove along a px polyline into a surface at |y| = ysurf"""
    pts = PP(line_px); cs = []
    for a, b in zip(pts, pts[1:]):
        dx, dz = b[0] - a[0], b[1] - a[1]; L = max((dx * dx + dz * dz) ** 0.5, 1e-6); nx, nz = -dz / L * w / 2, dx / L * w / 2
        q = [(a[0] + nx, a[1] + nz), (b[0] + nx, b[1] + nz), (b[0] - nx, b[1] - nz), (a[0] - nx, a[1] - nz)]
        cs.append(_flat_prism('c', q, 'Y', *yy(sgn, ysurf - d, ysurf + 6)))
    return cut(ob, *cs)

def kpin(c_px, sgn, y0, r, m, h=1.8):
    p = lathe('pin', [(0, 0), (0, r), (h * 0.6, r), (h, r * 0.6), (h, 0)], 16)
    for v in p.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z
        v.co.x, v.co.y, v.co.z = P(*c_px)[0] + y, sgn * (y0 + x), P(*c_px)[1] + z
    bmesh_fix = p
    return mat(bmesh_fix, m)

def kslot(c_px, ln, h, sgn, y0, t, m):
    """raised 'paperclip' slot frame: stadium ring"""
    o = _flat_prism('ks', stadium(P(*c_px)[0], P(*c_px)[1], ln, h), 'Y', *yy(sgn, y0, y0 + t))
    cut(o, _flat_prism('c', stadium(P(*c_px)[0], P(*c_px)[1], ln - 3, h - 3), 'Y', *yy(sgn, y0 + 0.6, y0 + t + 2)))
    return mat(bevel(o, 0.3, 1), m)

exec(open(os.path.join(_dir, 'form3d.py'), encoding='utf8').read())

# ---------------- anti-slab section loft (skill anti-slab-weapon-sculpting, laws 1/3/4/5) ----------------
def _osec(hw, zt, zb, ct, cb, crown=0.9, sh=0.55):
    """14-sided section: flat bottom, bottom chamfers cb, walls with a shoulder kink at sh of the height, upper walls lean in
    to crown*hw, top chamfers ct (flat 45 deg facets, never round)"""
    h = zt - zb; ct = min(ct, 0.45 * h); cb = min(cb, 0.45 * h)
    hwt = hw * crown; zm = zb + h * sh
    ct = min(ct, hwt * 0.8); cb = min(cb, hw * 0.8)
    # double facets at every corner (27 deg + 60 deg): two chamfers per corner, never a round
    R = [(hw - cb, zb), (hw - 0.4 * cb, zb + 0.3 * cb), (hw, zb + cb), (hw, zm), (hwt, zt - ct), (hwt - 0.4 * ct, zt - 0.3 * ct), (hwt - ct, zt)]
    return R + [(-y, z) for y, z in reversed(R)]

def oloft(name, st, crown=0.9, sh=0.55):
    """st: list of (x_mm, ztop_mm, zbot_mm, hw, ct, cb). Repeating an x with new values makes a hard width/height step."""
    bm = bmesh.new(); rings = []
    for (x, zt, zb, hw, ct, cb) in st:
        rings.append([bm.verts.new((x, y, z)) for y, z in _osec(hw, zt, zb, ct, cb, crown, sh)])
    for a, b in zip(rings, rings[1:]):
        n = len(a)
        for i in range(n):
            j = (i + 1) % n
            try: bm.faces.new((a[i], a[j], b[j], b[i]))
            except ValueError: pass
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    return o

def ostep(px0, px1, zt, zb, hw, ct, cb, hw2=None, zt2=None, zb2=None):
    """two-station oloft segment in px (helper): tapers from (zt,zb,hw) at px0 to (zt2,zb2,hw2) at px1"""
    hw2 = hw if hw2 is None else hw2; zt2 = zt if zt2 is None else zt2; zb2 = zb if zb2 is None else zb2
    return [(X(px0), Z(zt), Z(zb), hw, ct, cb), (X(px1), Z(zt2), Z(zb2), hw2, ct, cb)]

def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)

def rod(p0, p1, r, m, seg=10):
    a, b = Vector(p0), Vector(p1); d = b - a; L = d.length
    o = cyl('rod', (0, 0), r, 0, L, 'X', seg)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(d.normalized()); o.location = a
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return mat(o, m)

def metals(tag, body='#4b5662', dark='#2a2e33', seed=0):
    """'reasonably metallic' Rare palette: painted/blued steel body, gunmetal, dark anodised lower, bare steel."""
    M['body'] = worn(tag + '_body', body, None, metal=0.9, rough=0.38, wear='#9aa2aa', wear_rough=0.22, edge=1.0, patch=0.3, scratch=0.45, dirt=0.5, rust=0.05, pits=0.25, gouge=0.2, seed=seed + 1)
    M['gm'] = worn(tag + '_gm', '#34383e', '#2c3036', metal=1.0, rough=0.4, wear='#9da2a8', wear_rough=0.22, edge=1.1, patch=0.35, scratch=0.5, dirt=0.5, pits=0.3, gouge=0.25, seed=seed + 2)
    M['an'] = worn(tag + '_an', dark, None, metal=0.8, rough=0.45, wear='#767a80', wear_rough=0.3, edge=0.9, patch=0.3, scratch=0.4, dirt=0.6, seed=seed + 3)
    M['bare'] = worn(tag + '_bare', '#80848a', '#6c7076', metal=1.0, rough=0.3, wear='#c8cacc', wear_rough=0.15, edge=0.9, patch=0.3, scratch=0.5, dirt=0.4, seed=seed + 4)
    M['rub'] = worn(tag + '_rub', '#1d1f21', None, metal=0.0, rough=0.82, wear='#45484a', wear_metal=0.0, wear_rough=0.75, edge=0.6, patch=0.3, scratch=0.2, dirt=0.8, grain=0.1, seed=seed + 5)

def draft(ob, k_bot=0.25, k_top=0.0, zr=None):
    """lean the side walls: |y| scaled by (1 - k_bot) at the lowest z and (1 - k_top) at the highest (anti-slab law 3/4).
    Apply to the JOINED part (plates included) so plates follow; zr=(z0, z1) mm shares one ramp between parts."""
    zs = [v.co.z for v in ob.data.vertices]; z0, z1 = zr if zr else (min(zs), max(zs)); h = max(z1 - z0, 1e-6)
    for v in ob.data.vertices:
        t = min(max((v.co.z - z0) / h, 0.0), 1.0)
        v.co.y *= 1.0 - k_bot * (1 - t) - k_top * t
    return ob

def belt(ob, z_hi, z_lo, inset, min_y=1.0):
    """45-deg facet band: cut edge loops at z_hi and z_lo (mm), then pull every vertex below z_lo inward by inset
    (|y| > min_y only). Turns a tall vertical wall into wall + chamfer band + narrower wall (anti-slab laws 1/2)."""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    for z in (z_hi, z_lo):
        g = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=g, plane_co=(0, 0, z), plane_no=(0, 0, 1))
    for v in bm.verts:
        if v.co.z <= z_lo + 1e-4 and abs(v.co.y) > min_y:
            s = 1 if v.co.y > 0 else -1
            v.co.y = s * max(abs(v.co.y) - inset, min_y * 0.5)
    bm.to_mesh(ob.data); bm.free()
    return ob
