# HAPPY TIMES ("THE WINNER", LOT-49-TW) - legendary fusion rifle. Ref: Legendary Grade/Happy Times ref.jpg, left profile crop
# 190,55,845,410 x1.8 (refs/leg/hpt_grid.png); top view crop 170,450,840,540 x1.8 (hpttop_grid.png); rear 3/4 hptrr_side.png.
# Muzzle px 10, bore y 205, ~1157 px. The sheet says 21.2" but that makes the pistol grip 70 mm, so it is sized by the grip
# (0.62 mm/px -> ~715 mm). Half-widths from the top view: shroud 44-47, receiver 41, handle 20, stock 31, battery 25.
# Identity: boxy weathered-grey shroud with a magenta LED dot-matrix wrapping the nose and top, red/blue/yellow racing stripes
# slanting back across the shroud and over the top, gold eagle-and-sword crest on the stripes, carry-handle bridge over an open
# gap with a rear sight, dark receiver with a yellow side plate and a window onto glowing blue coils, cyan status screen, side rod
# + knob, light-grey lower frame (THE WINNER), loop frame under the trigger, angled stippled grip, skeleton stock with a diagonal
# strut and a segmented blue coolant tube, ridged butt, copper/navy battery with copper+blue cooling ribs and a label screen.
# FX: magenta dot-matrix (main gcol, ramps up while charging), steady blue coil glow (Glow2*, gcol2).
import os, random, bmesh
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
GID, ASSETS, GLB = 'hpt', 'assets_leg_hpt', 'hpt.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 205, 0.62
C0 = (-0.36, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.0, 1.4, 0.4), C0),
         'q_front_hi': (rel(1.1, 1.0, 0.75), C0), 'q_rear_hi': (rel(-1.2, 0.95, 0.85), C0),
         'q_front_low': (rel(1.0, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.0, -1.3, 0.32), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.2), C0), 'under': (rel(0.0, 0.002, -2.2), C0)}
GROUPS = {'upper': ['Shroud', 'Muzzle', 'Handle', 'Receiver', 'Crest', 'Decals', 'RearBlock'],
          'lower': ['Lower', 'Stock', 'LowerBar', 'Grip', 'Guard', 'Tubes'], 'attach': ['Battery', 'Trigger']}

def materials():
    base_materials()
    shiny('hpt', body='#8a8e93', dark='#25282c', trim='#c4c8cc', seed=9500, rough=0.34)
    M['grey'] = M['body']
    M['lg'] = worn('hpt_lg', '#b2b5b8', '#a3a6a9', metal=0.85, rough=0.38, wear='#dadcde', wear_rough=0.2, edge=0.7, patch=0.3, scratch=0.4, dirt=0.5, seed=9510)
    M['red'] = worn('hpt_red', '#b3262a', '#a02024', metal=0.6, rough=0.3, wear='#c9ccd0', wear_rough=0.18, edge=0.7, patch=0.25, scratch=0.45, dirt=0.35, seed=9511)
    M['blu'] = worn('hpt_blu', '#1f6aa8', '#1a5e96', metal=0.6, rough=0.3, wear='#c9ccd0', wear_rough=0.18, edge=0.7, patch=0.25, scratch=0.45, dirt=0.35, seed=9512)
    M['yel'] = worn('hpt_yel', '#e2b41e', '#d0a218', metal=0.6, rough=0.3, wear='#d0d2d4', wear_rough=0.18, edge=0.7, patch=0.25, scratch=0.45, dirt=0.35, seed=9513)
    M['navy'] = worn('hpt_navy', '#26344e', '#1f2b42', metal=0.7, rough=0.32, wear='#9aa4b4', wear_rough=0.2, edge=0.7, patch=0.25, scratch=0.4, dirt=0.4, seed=9514)
    M['cu'] = worn('hpt_cu', '#b4693c', '#a25d34', metal=1.0, rough=0.26, wear='#e8b48c', wear_rough=0.12, edge=0.6, patch=0.2, scratch=0.35, dirt=0.35, seed=9515)
    M['gold'] = worn('hpt_gold', '#c9a14a', '#b88f3c', metal=1.0, rough=0.22, wear='#f0d890', wear_rough=0.1, edge=0.5, patch=0.15, scratch=0.25, dirt=0.25, seed=9516)
    M['crest'] = worn('hpt_crd', '#2b3540', '#232b34', metal=0.7, rough=0.35, wear='#6a7480', wear_rough=0.3, edge=0.4, patch=0.2, scratch=0.2, dirt=0.3, seed=9517)
    M['magp'] = worn('hpt_magp', '#6a3a66', '#5c3158', metal=0.5, rough=0.3, wear='#b08ab0', wear_rough=0.25, edge=0.4, patch=0.2, scratch=0.2, dirt=0.25, seed=9518)
    M['tube'] = worn('hpt_tube', '#2c4f84', '#253f6a', metal=0.6, rough=0.3, wear='#9cb0d0', wear_rough=0.2, edge=0.5, patch=0.2, scratch=0.35, dirt=0.45, seed=9519)
    M['ink'] = simple('hpt_ink', '#1b1d20', metal=0.2, rough=0.5)
    M['wht'] = simple('hpt_wht', '#e8eaec', metal=0.2, rough=0.4)
    energy('mag', '#ff3cdc', 1.3)
    energy('blue', '#4f8cff', 1.3)
    M['decal'] = M['wht']

# ---------------- helpers: ray-cast surfaces, conform, dot matrix, stripe painting
def surf(ob):
    bpy.context.view_layer.update(); bvh = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())
    def side(x, z, sgn, d=40.0):
        h = bvh.ray_cast(Vector((x, sgn * 300.0, z)), Vector((0, -sgn, 0)))
        return abs(h[0].y) if h[0] is not None else d
    def top(x, y, d=60.0):
        h = bvh.ray_cast(Vector((x, y, 400.0)), Vector((0, 0, -1)))
        return h[0].z if h[0] is not None else d
    return side, top

def conform(ob, sgn, side, sink=0.3, y0=100.0):
    for v in ob.data.vertices:
        d = abs(v.co.y) - y0; v.co.y = sgn * (side(v.co.x, v.co.z, sgn) - sink + d)
    ob.data.update(); return ob

def kps(pts, sgn, side, t, m, sink=0.3, **kw):        # kplate conformed to a ray-cast surface
    return conform(kplate(pts, sgn, 100.0, t, m, **kw), sgn, side, sink)

def dots(name, pts, sgn, side, t=0.7, n=6):
    bm = bmesh.new()
    for (px, py, r) in pts:
        x, z = P(px, py); y0 = side(x, z, sgn, None)
        if y0 is None: continue
        a_in = [bm.verts.new((x + r * cos(2 * pi * i / n), sgn * (y0 - 0.3), z + r * sin(2 * pi * i / n))) for i in range(n)]
        a_out = [bm.verts.new((x + r * cos(2 * pi * i / n), sgn * (y0 + t), z + r * sin(2 * pi * i / n))) for i in range(n)]
        bm.faces.new(a_out)
        for i in range(n):
            j = (i + 1) % n; bm.faces.new((a_in[i], a_in[j], a_out[j], a_out[i]))
    return mk(name, bm)

def topdots(name, pts, top, t=0.7, n=6):
    bm = bmesh.new()
    for (px, y, r) in pts:
        x = X(px); z0 = top(x, y, None)
        if z0 is None: continue
        a_in = [bm.verts.new((x + r * cos(2 * pi * i / n), y + r * sin(2 * pi * i / n), z0 - 0.3)) for i in range(n)]
        a_out = [bm.verts.new((x + r * cos(2 * pi * i / n), y + r * sin(2 * pi * i / n), z0 + t)) for i in range(n)]
        bm.faces.new(a_out)
        for i in range(n):
            j = (i + 1) % n; bm.faces.new((a_in[i], a_in[j], a_out[j], a_out[i]))
    return mk(name, bm)

def surfN(ob, axis='side'):
    """ray-cast with normals: hit(x, z, sgn) for side rays, hit(x, y) for top rays -> (point, outward normal) or None"""
    bpy.context.view_layer.update(); bvh = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())
    def hit(a, b, sgn=1):
        if axis == 'side': h = bvh.ray_cast(Vector((a, sgn * 300.0, b)), Vector((0, -sgn, 0))); ref = Vector((0, sgn, 0))
        else: h = bvh.ray_cast(Vector((a, b, 400.0)), Vector((0, 0, -1))); ref = Vector((0, 0, 1))
        if h[0] is None: return None
        n = h[1].normalized()
        return (h[0], n if n.dot(ref) >= 0 else -n)
    return hit

def kpsN(pts, sgn, hit, t, m, sink=0.3, zs=3.0, xs=12.0, **kw):
    """kplate sliced into strips and wrapped onto a ray-cast skin along its normals (follows chamfers and leaning walls)"""
    pl = kplate(pts, sgn, 100.0, t, m, **kw)
    bm = bmesh.new(); bm.from_mesh(pl.data)
    X_ = [v.co.x for v in bm.verts]; Z_ = [v.co.z for v in bm.verts]
    for axis, lo, hi, st in ((Vector((0, 0, 1)), min(Z_), max(Z_), zs), (Vector((1, 0, 0)), min(X_), max(X_), xs)):
        c = lo + st / 2
        while c < hi:
            g = bm.verts[:] + bm.edges[:] + bm.faces[:]
            bmesh.ops.bisect_plane(bm, geom=g, plane_co=axis * c, plane_no=axis); c += st
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    for v in bm.verts:
        d = abs(v.co.y) - 100.0; h = hit(v.co.x, v.co.z, sgn)
        if h is None: v.co.y = sgn * (40.0 + d); continue
        v.co = h[0] + h[1] * (d - sink)
    bm.to_mesh(pl.data); bm.free(); pl.data.update(); return pl

def _hexdot(bm, p, nn, r, t, n=6):
    u = nn.cross(Vector((1, 0, 0)))
    if u.length < 1e-3: u = nn.cross(Vector((0, 0, 1)))
    u.normalize(); w = nn.cross(u)
    ring = lambda off: [bm.verts.new(p + nn * off + (u * cos(2 * pi * i / n) + w * sin(2 * pi * i / n)) * r) for i in range(n)]
    a_in, a_out = ring(-0.3), ring(t)
    bm.faces.new(a_out)
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((a_in[i], a_in[j], a_out[j], a_out[i]))

def dotsN(name, pts, sgn, hit, t=1.8):
    bm = bmesh.new()
    for (px, py, r) in pts:
        x, z = P(px, py); h = hit(x, z, sgn)
        if h is not None: _hexdot(bm, h[0], h[1], r, t)
    return mk(name, bm)

def topdotsN(name, pts, hit, t=0.6):
    bm = bmesh.new()
    for (px, y, r) in pts:
        h = hit(X(px), y)
        if h is not None: _hexdot(bm, h[0], h[1], r, t)
    return mk(name, bm)

def textS(s, width, cx_px, z_mm, sgn, side, lift=0.15):
    return place(text_mesh(s, width), lambda u, v, sg=sgn: (X(cx_px) - sg * u, sg * (side(X(cx_px) - sg * u, z_mm + v, sg) + lift), z_mm + v))

# racing stripes: planes slanting back 0.62 px/px on the left wall and 0.45 mm/mm rearward across the width (top view)
SN = Vector((-1.0, 0.45, -0.62)).normalized()
def sP(px): return Vector((X(px), 46.0, Z(260)))         # stripe edge at py 260 on the left (+Y) wall
STRIPES = [(393, 445, 'red'), (445, 459, 'an'), (459, 517, 'blu'), (517, 529, 'an'), (529, 700, 'yel')]
PIN_N = Vector((-36.0, 0.0, 133.0)).normalized()          # pinstripes parallel to the rear top slope (870,84)->(1003,120)
def pP(off): return Vector((X(936), 0.0, Z(102 + off)))
def paint(ob, base=None, zone=None, pins=False):
    bands = [(sP(a), sP(b), SN, M[k], None) for a, b, k in STRIPES]
    if pins: bands += [(pP(a), pP(b), PIN_N, M[k], lambda c: c.x < X(850)) for a, b, k in ((13, 17, 'red'), (19, 23, 'blu'))]
    bm = bmesh.new(); bm.from_mesh(ob.data)
    cuts = [(p, n) for p0, p1, n, m, cnd in bands for p in (p0, p1)]
    if zone: cuts.append(zone[0])
    for co, no in cuts:
        g = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=g, plane_co=co, plane_no=no)
    names = [m.name for m in ob.data.materials]
    def idx(m):
        if m.name not in names: ob.data.materials.append(m); names.append(m.name)
        return names.index(m.name)
    for f in bm.faces:
        c = f.calc_center_median()
        if zone and not zone[1](c): continue
        if base: f.material_index = idx(base)
        for p0, p1, n, m, cnd in bands:
            if (c - p0).dot(n) * (c - p1).dot(n) < 0 and (cnd is None or cnd(c)): f.material_index = idx(m); break
    bm.to_mesh(ob.data); bm.free(); return ob

def star(cx, cy, R, r, n, a0=-pi / 2):
    return [(cx + (R if i % 2 == 0 else r) * cos(a0 + pi * i / n), cy + (R if i % 2 == 0 else r) * sin(a0 + pi * i / n)) for i in range(2 * n)]
def circ_px(cx, cy, r, n=16): return [(cx + r * cos(2 * pi * i / n), cy + r * sin(2 * pi * i / n)) for i in range(n)]
def bar_px(p, q, w):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = (dx * dx + dy * dy) ** 0.5; nx, ny = -dy / L * w / 2, dx / L * w / 2
    return [(p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), (q[0] - nx, q[1] - ny), (p[0] - nx, p[1] - ny)]

GLOW, GLOW2, DEC = [], [], []

# ---------------- shroud
SH_ST = [(X(40), Z(134), Z(272), 38.0, 10, 6), (X(46), Z(112), Z(274), 40.0, 16, 8), (X(58), Z(98), Z(275), 41.5, 20, 9),
         (X(80), Z(90), Z(275), 42.0, 22, 12), (X(460), Z(57), Z(290), 43.0, 22, 12), (X(598), Z(46), Z(300), 43.5, 22, 12)]
SEAMS = (124, 356, 580)
def seamed(st, seams, inset=2.2, wpx=4):
    def at(x):                                   # linear interpolation of a station at mm x (stations run toward -X)
        for a, b in zip(st, st[1:]):
            if b[0] <= x <= a[0]:
                t = (a[0] - x) / max(a[0] - b[0], 1e-9); return tuple(a[i] + (b[i] - a[i]) * t for i in range(6))
        return None
    out = list(st)
    for spx in seams:
        xa, xb = X(spx - wpx / 2), X(spx + wpx / 2); A, B = at(xa), at(xb)
        if A is None or B is None: continue
        out += [(xa,) + A[1:], (xa, A[1] - inset, A[2] + inset, A[3] - inset, A[4], A[5]),
                (xb, B[1] - inset, B[2] + inset, B[3] - inset, B[4], B[5]), (xb,) + B[1:]]
    out.sort(key=lambda q: -q[0]); return out
MAGP = [(46, 130), (66, 104), (124, 100), (128, 134), (352, 134), (356, 165), (352, 196), (172, 196), (172, 248), (126, 250), (126, 284), (48, 284), (44, 272)]
def shroud_core(st):
    s = oloft('Shroud', st, crown=0.8, sh=0.5); belt(s, Z(256), Z(266), 4.0)
    pocket(s, [(226, 83), (356, 83), (362, 94), (356, 106), (226, 106), (220, 94)], 32.0, depth=6.0, ch=1.5)      # top-side slot
    pocket(s, [(168, 198), (380, 198), (384, 233), (380, 254), (168, 254)], 43.0, depth=8.0, ch=2)                  # long side channel
    return s
def build_shroud():
    ref = shroud_core(SH_ST); side, top = surf(ref); hitS, hitT = surfN(ref, 'side'), surfN(ref, 'top')
    bpy.data.objects.remove(ref, do_unlink=True)                                  # plates conform to the seamless skin
    s = shroud_core(seamed(SH_ST, SEAMS))
    s = mat(bevel(s, 0.5, 1), M['grey'])
    paint(s)
    parts = [s]
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('rod', (sgn * 37.0, Z(225)), 4.0, X(378), X(170), 'X', 12), 0.3, 1), M['bare']))      # rod in the channel
        for c in ((150, 225), (395, 225), (110, 286), (420, 286)): x, z = P(*c); parts.append(kpin(c, sgn, side(x, z, sgn) - 0.3, 2.2, M['an']))
        parts.append(kpsN(MAGP, sgn, hitS, 0.7, M['magp'], zs=5.0, xs=26.0, ch=3, bev=0.3))
        # LED dot matrix: front block + long band (fading back) + lower band
        P_ = [(px, py, 2.3 * MMPX / 0.62) for px in range(52, 122, 11) for py in range(104, 280, 11)]
        P_ += [(px, py, 2.25 - 1.15 * (px - 128) / 220.0) for px in range(130, 348, 11) for py in (142, 153, 164, 175, 186)]
        P_ += [(px, py, 2.0) for px in range(130, 168, 11) for py in (204, 215, 226, 237)]
        hp = surfN(parts[-1], 'side')
        GLOW.append(mat(dotsN('dots', P_, sgn, lambda x, z, sg, a=hp: a(x, z, sg) or hitS(x, z, sg), t=1.8), M['mag']))                                  # raised LED lenses
    GLOW.append(mat(topdotsN('tdots', [(px, y, 2.2 - 0.9 * (px - 52) / 150.0) for px in range(52, 204, 11) for y in range(-28, 29, 7)], hitT, t=0.6), M['mag']))
    return join('Shroud', parts), side, top, hitS

def build_muzzle():
    m = tprism('Muzzle', cp([(12, 124), (42, 124), (45, 290), (16, 292), (8, 278), (8, 140)], 3), 15.0, top=5, bot=5, ends=4)
    for sgn in (1, -1):
        for y in range(188, 276, 9): kgroove(m, [(17, y), (40, y)], sgn, 15.0, w=1.8, d=2.2)                    # vent fins
    for zc in (Z(172), Z(238)):
        cut(m, cyl('bore', (0, zc), 6.5, X(34), X(0), 'X', 16))
    parts = [mat(bevel(m, 0.4, 1), M['gm'])]
    for zc in (Z(172), Z(238)):
        parts.append(mat(cyl('core', (0, zc), 6.6, X(40), X(30), 'X', 16), M['an']))
        parts.append(mat(bevel(plathe('ring', [(X(4), 6.5), (X(4), 9.0), (X(9), 9.0), (X(9), 6.5)], 16, zc), 0.2, 1), M['bare']))
    return join('Muzzle', parts)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

# ---------------- crest: gold rimmed shield, dark field, sword + spread eagle (generic heraldry)
SHIELD = [(447, 136), (474, 128), (502, 124), (530, 128), (557, 136), (558, 198), (547, 228), (527, 249), (502, 263), (477, 249), (457, 228), (446, 198)]
def build_crest(side, hit):
    parts = []
    def kps_(pts, sgn, _s, t, m, **kw): return kpsN(pts, sgn, hit, t, m, zs=7.0, xs=40.0, **kw)
    inner = [(502 + (x - 502) * 0.86, 192 + (y - 192) * 0.86) for x, y in SHIELD]
    wingL = [(495, 180), (480, 168), (463, 160), (454, 168), (461, 178), (455, 186), (464, 194), (458, 202), (470, 210), (466, 218), (481, 222), (494, 213)]
    wingR = [(1004 - x, y) for x, y in reversed(wingL)]
    body = [(498, 165), (506, 165), (510, 180), (509, 206), (515, 232), (502, 246), (489, 232), (495, 206), (494, 180)]
    for sgn in (1, -1):
        parts.append(kps_(SHIELD, sgn, side, 1.8, M['gold'], ch=0, bev=0.4))
        parts.append(kps_(inner, sgn, side, 0.5, M['crest'], sink=-1.5, ch=0, bev=0.15))
        parts.append(kps_([(500, 134), (504, 134), (505, 148), (504, 244), (502, 252), (500, 244), (499, 148)], sgn, side, 0.5, M['gold'], sink=-2.0, ch=0, bev=0.1))
        parts.append(kps_([(489, 147), (515, 147), (515, 152), (489, 152)], sgn, side, 0.6, M['gold'], sink=-2.0, ch=0, bev=0.1))
        for pl in (wingL, wingR, body): parts.append(kps_(pl, sgn, side, 0.8, M['gold'], sink=-2.4, ch=0, bev=0.15))
        parts.append(kps_(circ_px(502, 160, 7, 12), sgn, side, 0.9, M['gold'], sink=-2.4, ch=0, bev=0.15))
    return join('Crest', parts)

# ---------------- carry handle bridge + rear sight, receiver, yellow plate, coil window
HANDLE = [(590, 48), (650, 40), (782, 37), (800, 46), (812, 60), (790, 92), (786, 98), (770, 77), (612, 78), (600, 98), (590, 98)]
def build_handle():
    h = tprism('Handle', cp(HANDLE, 3), 20.0, top=8, bot=3, ends=4)
    for sgn in (1, -1): kgroove(h, [(640, 60), (760, 58)], sgn, 20.0, w=2.0, d=1.0)
    h = mat(bevel(h, 0.4, 1), M['grey']); paint(h)
    parts = [h]
    sg = tprism('rsight', cp([(714, 38), (716, 22), (726, 20), (730, 30), (738, 30), (742, 20), (752, 22), (754, 38)], 1), 9.0, top=1.5, bot=0, ends=1.5)
    parts.append(mat(bevel(sg, 0.3, 1), M['an']))
    parts.append(mat(bevel(gbox('rail', X(782), X(650), -12, 12, Z(38) - 0.2, Z(38) + 1.4), 0.3, 1), M['an']))
    return join('Handle', parts)

REC = [(585, 98), (782, 98), (800, 52), (870, 84), (1004, 121), (1006, 200), (915, 206), (880, 292), (585, 303)]
WIN = [(608, 139), (757, 139), (760, 158), (757, 177), (608, 177)]
def build_receiver():
    r = tprism('Receiver', cp(REC, 4), 36.0, top=18, bot=10, ends=7)
    pocket(r, WIN, 36.0, depth=13.0, ch=2)
    pocket(r, [(722, 216), (800, 216), (800, 244), (722, 244)], 36.0, depth=2.0, ch=1)
    r = mat(bevel(r, 0.5, 1), M['gm'])
    paint(r, base=M['grey'], zone=((Vector((0, 0, Z(140))), Vector((0, 0, 1))), lambda c: c.z > Z(140)), pins=True)
    parts = [r]
    for sgn in (1, -1):
        yp = kplate([(590, 138), (895, 138), (905, 150), (905, 196), (600, 200), (590, 190)], sgn, 36.0, 2.0, M['yel'], ch=2)
        cut(yp, _flat_prism('c', cp(WIN, 2), 'Y', *yy(sgn, 25, 45)))
        kgroove(yp, [(850, 163), (872, 163)], sgn, 38.0, w=4.0, d=1.0)
        parts.append(yp)
        parts.append(kpin((625, 190), sgn, 38.0, 2.4, M['an']))
        parts.append(kpin((885, 188), sgn, 38.0, 2.0, M['an']))
        # coil assembly in the window
        parts.append(mat(cyl('coil', (sgn * 23.0, Z(158)), 11.0, X(756), X(609), 'X', 20), M['an']))
        for x0 in (632, 690): GLOW2.append(mat(cyl('cring', (sgn * 23.0, Z(158)), 11.6, X(x0 + 11), X(x0), 'X', 20), M['blue']))
        for x0 in (612, 660, 715, 745): parts.append(mat(cyl('cb', (sgn * 23.0, Z(158)), 11.4, X(x0 + 4), X(x0), 'X', 20), M['bare']))
        # side rod + knob, status screen, plates and pins
        parts.append(mat(bevel(cyl('srod', (sgn * 37.5, Z(240)), 6.5, X(702), X(588), 'X', 14), 0.4, 1), M['an']))
        kn = mat(bevel(cyl('knob', (X(648), Z(243)), 8.5, *yy(sgn, 36, 46.5), 'Y', 18), 0.5, 1), M['gm'])
        kgroove(kn, [(638, 243), (658, 243)], sgn, 46.5, w=1.4, d=0.8); parts.append(kn)
        parts.append(kplate([(815, 196), (884, 196), (884, 224), (815, 224)], sgn, 36.0, 2.0, M['an'], ch=2))
        GLOW2.append(mat(gbox('scr', X(880), X(820), sgn * 37.9, sgn * 38.3, Z(220), Z(200)), M['blue']))
        parts.append(kplate([(905, 140), (1000, 150), (1002, 196), (905, 196)], sgn, 36.0, 2.0, M['an'], ch=3))
        for c in ((600, 285), (870, 270), (950, 186), (760, 285)): parts.append(kpin(c, sgn, 36.0 if c[0] != 950 else 38.0, 2.0, M['an']))
        DEC.append(mat(textw('LOT-49-TW', 24, 772, Z(168), sgn, lambda x, z: 38.0), M['ink']))
        DEC.append(mat(textw('STEP DRIVE / X1', 22, 772, Z(186), sgn, lambda x, z: 38.0), M['ink']))
    return join('Receiver', parts)

def build_rearblock():
    b = tprism('RearBlock', cp([(1000, 132), (1058, 132), (1061, 140), (1061, 190), (1003, 190)], 2), 20.0, top=6, bot=5, ends=4)
    parts = [mat(bevel(b, 0.4, 1), M['lg'])]
    for sgn in (1, -1):
        parts.append(kplate([(1010, 156), (1053, 156), (1053, 186), (1010, 186)], sgn, 20.0, 0.8, M['an'], ch=1))
        for i in range(5):
            for j in range(3):
                parts.append(mat(gbox('px', X(1016 + 7 * i + 4), X(1016 + 7 * i), sgn * 20.8, sgn * 21.2, Z(162 + 8 * j + 5), Z(162 + 8 * j)), M['bare']))
    return join('RearBlock', parts)

# ---------------- lower frame (light grey), guard, grip, trigger
LOWER = [(14, 272), (430, 290), (598, 300), (645, 300), (645, 455), (560, 455), (446, 478), (440, 382), (420, 352), (70, 352), (40, 334), (14, 304)]
def build_lower():
    l = tprism('Lower', cp(LOWER, 4), 37.0, top=5, bot=16, ends=9); belt(l, Z(318), Z(326), 3.0)
    pocket(l, [(578, 338), (628, 338), (628, 430), (578, 430)], 34.0, depth=2.5, ch=3)
    for sgn in (1, -1): kgroove(l, [(500, 412), (500, 444)], sgn, 34.0, w=4.0, d=2.0)
    l = mat(bevel(l, 0.5, 1), M['lg'])
    paint(l, base=M['gm'], zone=((Vector((0, 0, Z(326))), Vector((0, 0, 1))), lambda c: c.z < Z(326) and c.x > X(432)))
    side, _ = surf(l)
    parts = [l]
    for sgn in (1, -1):
        for c in ((555, 400), (480, 334), (612, 448)): parts.append(kpin(c, sgn, 34.0, 2.4, M['an']))
        parts.append(kpin((90, 306), sgn, 37.0, 2.4, M['an']))
        bs = kplate(circ_px(510, 306, 12, 20), sgn, 37.0, 2.2, M['gm'], ch=0, bev=0.4)                    # round boss
        cut(bs, _flat_prism('c', PP(circ_px(510, 306, 7, 20)), 'Y', *yy(sgn, 38.4, 43))); parts.append(bs)
        parts.append(kpin((510, 306), sgn, 38.4, 4.0, M['bare'], h=1.6))
        parts.append(kplate([(588, 392), (642, 392), (642, 424), (588, 424)], sgn, 34.0, 3.0, M['lg'], ch=3))      # selector lever block
        DEC.append(mat(textS('THE WINNER', 62, 306, Z(307), sgn, side), M['ink']))
    loop = tprism('loop', cp([(22, 298), (58, 298), (62, 322), (24, 326)], 3), 8.0, top=1.5, bot=1.5, ends=1.5)
    through(loop, [(32, 306), (50, 306), (52, 317), (33, 318)], ch=1)
    parts.append(mat(bevel(loop, 0.3, 1), M['gm']))
    return join('Lower', parts)

def build_guard():
    g = tprism('Guard', cp([(636, 338), (782, 338), (792, 352), (636, 353)], 2), 7.0, top=1.5, bot=2, ends=1.5)
    return mat(bevel(g, 0.3, 1), M['gm'])

GRIP = [(770, 300), (848, 298), (864, 335), (882, 432), (880, 450), (806, 450), (797, 420), (784, 352)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 6), 15.0, top=5, bot=5, ends=6)
    parts = [mat(bevel(g, 0.5, 1), M['gm'])]
    for sgn in (1, -1):
        pn = kplate([(790, 316), (850, 314), (866, 368), (876, 432), (812, 436), (800, 400)], sgn, 15.0, 1.2, M['rub'], ch=3, bev=0.4)
        for k in range(-8, 14):
            kgroove(pn, [(760 + 9 * k, 300), (860 + 9 * k, 450)], sgn, 16.2, w=0.9, d=0.5)
        parts.append(pn)
    return join('Grip', parts)

# ---------------- stock: post with ridged butt slope, lower bar, strut, segmented coolant tube
STOCK = [(1055, 134), (1150, 136), (1167, 155), (1167, 198), (1140, 232), (1106, 262), (1106, 400), (1095, 423), (1060, 423), (1060, 200), (1055, 192)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 5), 21.0, top=9, bot=7, ends=8)
    for k in range(6):                                                    # ridges along the butt slope
        t = (k + 0.5) / 6.0; x, y = 1167 + (1106 - 1167) * t, 198 + (262 - 198) * t
        through(s, [(x - 2, y - 6), (x + 5, y + 2), (x - 6, y + 4)], ch=0.3)
    pocket(s, [(1072, 280), (1096, 280), (1096, 392), (1072, 392)], 21.0, depth=2.0, ch=3)
    parts = [mat(bevel(s, 0.5, 1), M['gm'])]
    for sgn in (1, -1):
        parts.append(kplate([(1066, 144), (1146, 146), (1156, 160), (1156, 192), (1066, 192)], sgn, 21.0, 2.0, M['an'], ch=3))
        parts.append(kpin((1085, 410), sgn, 21.0, 2.4, M['an']))
    return join('Stock', parts)

LBAR = [(556, 450), (870, 446), (1060, 372), (1106, 364), (1106, 410), (1095, 424), (905, 482), (556, 484)]
def build_lowerbar():
    b = tprism('LowerBar', cp(LBAR, 5), 16.0, top=6, bot=6, ends=6)
    for k in range(7):
        x0 = 604 + 36 * k; pocket(b, [(x0, 459), (x0 + 24, 459), (x0 + 24, 474), (x0, 474)], 16.0, depth=2.5, ch=0.5)
    parts = [mat(bevel(b, 0.4, 1), M['gm'])]
    for sgn in (1, -1):
        for c in (878, 1040): parts.append(kpin((c, 412 if c > 900 else 462), sgn, 16.0, 2.6, M['bare']))
    st = tprism('strut', cp(bar_px((928, 210), (1020, 342), 14), 2), 6.0, top=1.5, bot=1.5, ends=1.5)
    pocket(st, bar_px((945, 236), (1004, 320), 5), 6.0, depth=1.5, ch=0.5)
    parts.append(mat(bevel(st, 0.3, 1), M['an']))
    for c in ((928, 210), (1020, 342)):
        x, z = P(*c); parts.append(mat(bevel(cyl('pv', (x, z), 4.2, -9.0, 9.0, 'Y', 14), 0.3, 1), M['bare']))
    return join('LowerBar', parts)

def build_tubes():
    pts = [P(893, 392), P(1000, 360), P(1028, 352), P(1042, 334), P(1042, 290), P(1042, 206)]
    path = [Vector((x, 0.0, z)) for x, z in pts]
    parts = [tube_path('Tubes', path, 8.0, M['tube'], sides=12)]
    for (a, b) in (((900, 390), (912, 386)), ((950, 375), (962, 371)), ((995, 362), (1007, 359))):
        (ax, az), (bx, bz) = P(*a), P(*b)
        parts.append(tube_path('ring', [Vector((ax, 0, az)), Vector((bx, 0, bz))], 9.4, M['an'], sides=12))
    for y in (226, 266, 308):
        parts.append(tube_path('ring', [Vector((X(1042), 0, Z(y))), Vector((X(1042), 0, Z(y + 9)))], 9.4, M['an'], sides=12))
    return join('Tubes', parts)

# ---------------- battery (mag): copper front cap, navy body, copper + blue cooling ribs, label screen, latch
def build_battery():
    b = tprism('Battery', cp([(500, 484), (915, 484), (916, 542), (876, 584), (850, 602), (500, 602)], 4), 25.0, top=5, bot=10, ends=6)
    belt(b, Z(556), Z(566), 3.0)
    for sgn in (1, -1):
        for x in (580, 756, 886):
            kgroove(b, [(x, 478), (x, 556)], sgn, 25.0, w=2.6, d=2.0); kgroove(b, [(x, 566), (x, 610)], sgn, 22.0, w=2.6, d=2.0)
    pocket(b, [(516, 502), (562, 502), (566, 508), (566, 548), (562, 552), (516, 552), (512, 548), (512, 506)], 25.0, depth=2.0, ch=0.5)
    pocket(b, [(770, 570), (870, 570), (870, 590), (770, 590)], 22.0, depth=1.8, ch=0.5)
    parts = [mat(bevel(b, 0.5, 1), M['navy'])]
    cap = tprism('cap', cp([(440, 482), (506, 482), (506, 604), (440, 604)], 4), 27.0, top=5, bot=5, ends=5)
    parts.append(mat(bevel(cap, 0.5, 1), M['cu']))
    for sgn in (1, -1):
        parts.append(kplate([(454, 496), (494, 496), (494, 590), (454, 590)], sgn, 27.0, 1.2, M['cu'], ch=4, rim=1.4, depth=0.6))
        kgroove(parts[-1], [(474, 520), (474, 566)], sgn, 28.2, w=3.0, d=0.8)
        for k, x in enumerate([593, 604, 626, 637, 648, 659, 670, 681, 703, 714, 725, 736]):
            m = M['cu'] if (x < 615 or x > 700) else M['blu']
            parts.append(kplate([(x, 506), (x + 8, 506), (x + 8, 546), (x, 546)], sgn, 25.0, 2.0, m, ch=1, bev=0.3))
        parts.append(kplate([(790, 500), (878, 500), (878, 546), (790, 546)], sgn, 25.0, 1.0, M['an'], ch=2, rim=1.2, depth=0.5))
        parts.append(kplate([(560, 572), (640, 572), (650, 590), (640, 612), (560, 612)], sgn, 22.0, 2.4, M['gm'], ch=6))
        parts.append(kpin((612, 592), sgn, 24.4, 2.6, M['bare']))
        DEC.append(mat(textw('LOT-49-TW  CELL', 26, 834, Z(516), sgn, lambda x, z: 26.1), M['wht']))
        DEC.append(mat(textw('7.2 GJ', 12, 834, Z(530), sgn, lambda x, z: 26.1), M['wht']))
    parts.append(mat(gbox('seam', X(915), X(506), -25.4, 25.4, Z(491), Z(489)), M['an']))
    return join('Battery', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'], side, top, hitS = build_shroud(); log('shroud')
    O['Muzzle'] = build_muzzle(); O['Crest'] = build_crest(side, hitS); O['Handle'] = build_handle(); O['Receiver'] = build_receiver()
    O['RearBlock'] = build_rearblock(); O['Lower'] = build_lower(); O['Guard'] = build_guard(); O['Grip'] = build_grip()
    O['Stock'] = build_stock(); O['LowerBar'] = build_lowerbar(); O['Tubes'] = build_tubes(); O['Battery'] = build_battery(); log('parts')
    O['Trigger'] = mat(bevel(tprism('Trigger', cp([(706, 302), (722, 302), (731, 320), (729, 338), (716, 336), (719, 320)], 2), 3.0, top=1, bot=1, ends=1), 0.3, 1), M['bare'])
    for sgn in (1, -1):
        DEC.append(mat(textS('FUSION RIFLE - LOT 49', 30, 398, Z(188), sgn, side), M['ink']))
    for k, cx in enumerate((262, 440)):                                     # THE WINNER along the top
        DEC.append(mat(place(text_mesh('THE WINNER', 66), lambda u, v, cx=cx: (X(cx) - u, -v, top(X(cx) - u, -v) + 0.15)), M['wht']))
    O['Decals'] = join('Decals', DEC)
    O['GlowDots'] = join('GlowDots', GLOW)
    O['Glow2Coil'] = join('Glow2Coil', GLOW2)
    return finish(O, 'HappyTimes', dict(Muzzle='Shroud', Crest='Shroud', Decals='Shroud', GlowDots='Shroud', Shroud='Receiver', Handle='Receiver',
                                        RearBlock='Receiver', Glow2Coil='Receiver', Lower='Receiver', Guard='Receiver', Grip='Receiver',
                                        Stock='Receiver', LowerBar='Receiver', Tubes='Receiver', Trigger='Receiver', Battery='Receiver'),
                  {'Trigger': P3(712, 303), 'Battery': P3(680, 484)})

run(build_all, 'hpt')
