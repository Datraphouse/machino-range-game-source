# HERE COMES THE PAIN - legendary vented bullpup auto rifle. Ref: Legendary Grade/Here Comes The Pain ref.jpg (front/back/left/right),
# left profile crop 2,418,702,688 x1.75 (refs/leg/pain_grid.png), front/back crops x3 (painfr_grid / painbk_grid).
# Muzzle px 14, bore y 181, 0.6 mm/px -> ~715 mm. Half-widths from the front view (x0.408 to side px): body 26-28 at the shoulder,
# narrowing to ~13 at the top (coffin section), tubes/cylinders reach ~41, grip/foregrip 15-16, well 20.
# Identity: brushed-steel coffin upper with a gold filigree border, burgundy lower panels, perforated barrel jacket with gold rings,
# burgundy bullet tubes on the front flanks, red-glowing window + slanted vent capsules, rail teeth, blue holographic optic,
# gold-rimmed emblem plate (generic hex badge + gun name), gold lion medallion, carry loop, big flanking rear cylinders,
# stippled dark handguard, foregrip and pistol grip with gold inlays, mag well with copper edge, slanted mag, leaning burgundy butt pad.
# FX: red vents/window (main gcol, ramp on fire), steady blue optic rim + status LED (Glow2*, gcol2), red reticle.
import os, random, bmesh
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
GID, ASSETS, GLB = 'pain', 'assets_leg_pain', 'pain.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 14, 181, 0.6
C0 = (-0.36, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.0, 1.4, 0.4), C0),
         'q_front_hi': (rel(1.1, 1.0, 0.75), C0), 'q_rear_hi': (rel(-1.2, 0.95, 0.85), C0),
         'q_front_low': (rel(1.0, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.0, -1.3, 0.32), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.2), C0), 'under': (rel(0.0, 0.002, -2.2), C0)}
GROUPS = {'upper': ['Body', 'Jacket', 'Barrel', 'Tubes', 'Cyls', 'Loop', 'Blocks', 'Trim', 'Decals'],
          'lower': ['Handguard', 'Housing', 'Grip', 'Foregrip', 'Well', 'Butt'], 'attach': ['Mag', 'Trigger', 'Sight']}

def materials():
    base_materials()
    shiny('pain', body='#74777c', dark='#2a2b2e', trim='#c8ccd0', seed=9600, rough=0.34)
    M['burg'] = worn('pain_burg', '#3a0e16', '#320b13', metal=0.8, rough=0.3, wear='#8a4a56', wear_rough=0.16, edge=0.7, patch=0.25, scratch=0.4, dirt=0.35, seed=9610)
    M['burg2'] = worn('pain_burg2', '#5c1a26', '#501722', metal=0.75, rough=0.3, wear='#9a5a66', wear_rough=0.18, edge=0.6, patch=0.2, scratch=0.35, dirt=0.3, seed=9611)
    M['gold'] = worn('pain_gold', '#c9a14a', '#b88f3c', metal=1.0, rough=0.22, wear='#f0d890', wear_rough=0.1, edge=0.5, patch=0.15, scratch=0.25, dirt=0.25, seed=9612)
    M['grip'] = worn('pain_grip', '#3a2e2a', '#322824', metal=0.1, rough=0.62, wear='#6a5a52', wear_metal=0.0, wear_rough=0.55, edge=0.5, patch=0.3, scratch=0.2, dirt=0.5, seed=9613)
    M['cu'] = worn('pain_cu', '#b4693c', '#a25d34', metal=1.0, rough=0.26, wear='#e8b48c', wear_rough=0.12, edge=0.6, patch=0.2, scratch=0.35, dirt=0.35, seed=9614)
    M['blu'] = worn('pain_blu', '#2a5cc8', '#2450b0', metal=1.0, rough=0.24, wear='#a8c0f0', wear_rough=0.14, edge=0.6, patch=0.2, scratch=0.3, dirt=0.3, seed=9615)
    M['blk'] = worn('pain_blk', '#1e1f22', '#191a1c', metal=0.8, rough=0.34, wear='#6a6e74', wear_rough=0.25, edge=0.7, patch=0.25, scratch=0.35, dirt=0.4, seed=9616)
    M['mesh'] = simple('pain_mesh', '#3a1014', metal=0.4, rough=0.5)
    M['ink'] = simple('pain_ink', '#1b1d20', metal=0.2, rough=0.5)
    M['wht'] = simple('pain_wht', '#e8e4dc', metal=0.2, rough=0.4)
    M['glass'] = simple('pain_gl', '#5aa0ff', metal=0.0, rough=0.05)
    energy('red', '#ff2a3c', 1.2)
    energy('blue', '#3c8cff', 1.3)
    M['decal'] = M['wht']

# ---------------- helpers: ray-cast skins, wrapped plates, strips, small shapes
def surf(ob):
    bpy.context.view_layer.update(); bvh = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())
    def side(x, z, sgn, d=40.0):
        h = bvh.ray_cast(Vector((x, sgn * 300.0, z)), Vector((0, -sgn, 0)))
        return abs(h[0].y) if h[0] is not None else d
    def top(x, y, d=60.0):
        h = bvh.ray_cast(Vector((x, y, 400.0)), Vector((0, 0, -1)))
        return h[0].z if h[0] is not None else d
    return side, top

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

def kpsN(pts, sgn, hit, t, m, sink=0.3, zs=3.0, xs=12.0, ch=3.0, bev=0.6, segs=1):
    """plate sliced into strips and wrapped onto a ray-cast skin along its normals (follows chamfers and leaning walls)"""
    pl = _flat_prism('kp', chamfer_poly(PP(pts), ch) if ch else PP(pts), 'Y', *yy(sgn, 100.0, 100.0 + t))
    if bev > 0: pl = bevel(pl, bev, segs)
    mat(pl, m)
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

def dotsN(name, pts, sgn, hit, t=1.0, n=8):
    bm = bmesh.new()
    for (px, py, r) in pts:
        x, z = P(px, py); h = hit(x, z, sgn)
        if h is not None: _hexdot(bm, h[0], h[1], r, t, n)
    return mk(name, bm)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def dcyl(x, th, r, L, n=10):
    """cylinder through the bore axis at mm x, direction (0, cos th, sin th) - jacket hole cutter"""
    d = Vector((0, cos(th), sin(th))); u = Vector((1, 0, 0)); w = d.cross(u); c = Vector((x, 0, 0))
    bm = bmesh.new()
    A = [bm.verts.new(c - d * L + (u * cos(2 * pi * i / n) + w * sin(2 * pi * i / n)) * r) for i in range(n)]
    B = [bm.verts.new(c + d * L + (u * cos(2 * pi * i / n) + w * sin(2 * pi * i / n)) * r) for i in range(n)]
    bm.faces.new(A); bm.faces.new(list(reversed(B)))
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((A[j], A[i], B[i], B[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mk('c', bm)

def strip_px(line, w):
    """open px polyline -> closed band polygon of width w px (mitred)"""
    L, R = [], []
    n = len(line)
    for i, p in enumerate(line):
        a = line[max(i - 1, 0)]; b = line[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; ln = max((dx * dx + dy * dy) ** 0.5, 1e-6); nx, ny = -dy / ln, dx / ln
        L.append((p[0] + nx * w / 2, p[1] + ny * w / 2)); R.append((p[0] - nx * w / 2, p[1] - ny * w / 2))
    return L + list(reversed(R))

def star(cx, cy, R, r, n, a0=-pi / 2):
    return [(cx + (R if i % 2 == 0 else r) * cos(a0 + pi * i / n), cy + (R if i % 2 == 0 else r) * sin(a0 + pi * i / n)) for i in range(2 * n)]
def circ_px(cx, cy, r, n=16, ry=None): return [(cx + r * cos(2 * pi * i / n), cy + (ry or r) * sin(2 * pi * i / n)) for i in range(n)]
def hex_px(cx, cy, r, a0=0.0): return [(cx + r * cos(a0 + pi * i / 3), cy + r * sin(a0 + pi * i / 3)) for i in range(6)]
def bar_px(p, q, w):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = (dx * dx + dy * dy) ** 0.5; nx, ny = -dy / L * w / 2, dx / L * w / 2
    return [(p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), (q[0] - nx, q[1] - ny), (p[0] - nx, p[1] - ny)]
def chk(pts, it=2):
    for _ in range(it):
        out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        pts = out
    return pts
def hatch(ob, sgn, ysurf, x0, x1, y0, y1, step, w=1.0, d=0.6):
    """checkering: two passes of diagonal grooves, each pass one joined cutter"""
    for dirn in (1, -1):
        cs = []
        for xa in range(int(x0 - (y1 - y0)), int(x1 + (y1 - y0)), step):
            (ax, az), (bx, bz) = P(xa, y0), P(xa + dirn * (y1 - y0), y1)
            dx, dz = bx - ax, bz - az; L = (dx * dx + dz * dz) ** 0.5; nx, nz = -dz / L * w / 2, dx / L * w / 2
            q = [(ax + nx, az + nz), (bx + nx, bz + nz), (bx - nx, bz - nz), (ax - nx, az - nz)]
            cs.append(_flat_prism('c', q, 'Y', *yy(sgn, ysurf - d, ysurf + 6)))
        cut(ob, join('c', cs))
    return ob
def wpockets(ob, specs, side):
    """flat-floored pockets into a leaning skin: floor = innermost wall point of the outline - depth. specs (pts_px, depth, ch)"""
    floors = {}
    for sgn in (1, -1):
        cs = []
        for k, (pts, depth, ch) in enumerate(specs):
            w = min(side(*P(px, py), sgn) for px, py in pts); floors[(k, sgn)] = w - depth
            cs.append(_flat_prism('c', chamfer_poly(PP(pts), ch), 'Y', *yy(sgn, w - depth, w + 12)))
        cut(ob, join('c', cs))
    return floors
def textS(s, width, cx_px, z_mm, sgn, wallf, lift=0.15):
    return place(text_mesh(s, width), lambda u, v, sg=sgn: (X(cx_px) - sg * u, sg * (wallf(X(cx_px) - sg * u, z_mm + v, sg) + lift), z_mm + v))

GLOW, GLOW2, DEC = [], [], []

# ---------------- barrel + perforated jacket
def build_barrel():
    b = lathe('Barrel', [(X(292), 5.0), (X(14), 5.0), (X(14), 9.4), (X(14) - 1.8, 11.4), (X(292), 11.4)], 20)
    parts = [mat(b, M['gm'])]
    parts.append(mat(lathe('cr', [(X(40), 11.2), (X(40), 11.9), (X(41) - 0.3, 12.3), (X(46) + 0.3, 12.3), (X(46), 11.9), (X(46), 11.2)], 20), M['bare']))
    parts.append(mat(lathe('cl', [(X(96), 11.2), (X(96), 12.4), (X(98), 13.4), (X(112), 13.4), (X(112), 11.2)], 20), M['an']))
    for k in range(4):                                          # muzzle flats: 4 shallow lands at the crown
        a = pi / 4 + k * pi / 2
        parts.append(mat(_flat_prism('fl', [(cos(a) * 11.0 - sin(a) * 2.2, sin(a) * 11.0 + cos(a) * 2.2), (cos(a) * 11.6 - sin(a) * 2.2, sin(a) * 11.6 + cos(a) * 2.2),
                                             (cos(a) * 11.6 + sin(a) * 2.2, sin(a) * 11.6 - cos(a) * 2.2), (cos(a) * 11.0 + sin(a) * 2.2, sin(a) * 11.0 - cos(a) * 2.2)],
                                     'X', X(36), X(18)), M['an']))
    return join('Barrel', parts)

def build_jacket():
    j = lathe('Jacket', [(X(282), 16.5), (X(115), 16.5), (X(115), 18.2), (X(115) - 1.6, 19.8), (X(282), 19.8)], 36)
    for k in range(6):                                           # 12 rows of holes at 30 deg, alternate rows staggered
        cols = (145, 172.5, 200, 227.5, 255) if k % 2 == 0 else (158.75, 186.25, 213.75, 241.25)
        cut(j, join('c', [dcyl(X(px), k * pi / 6, 3.0, 26.0, 8) for px in cols]))
    parts = [mat(bevel(j, 0.4, 1), M['gm'])]
    for a, b in ((117, 122), (130, 134)):
        parts.append(mat(lathe('gr', [(X(a), 19.6), (X(a), 20.4), (X(a) - 0.6, 21.0), (X(b) + 0.6, 21.0), (X(b), 20.4), (X(b), 19.6)], 36), M['gold']))
    parts.append(mat(lathe('rc', [(X(262), 19.4), (X(262), 20.6), (X(264) - 0.5, 21.6), (X(282), 21.6), (X(282), 19.4)], 36), M['an']))
    return join('Jacket', parts)

# ---------------- body: steel coffin upper, burgundy lower zone
BODY_ST = [(X(266), Z(97), Z(116), 18.0, 5, 3), (X(283), Z(97), Z(213), 26.0, 10, 5), (X(549), Z(90), Z(213), 26.5, 10, 5),
           (X(549), Z(93), Z(210), 24.5, 10, 4), (X(559), Z(93), Z(210), 24.5, 10, 4), (X(559), Z(86), Z(212), 27.0, 10, 5),
           (X(740), Z(86), Z(212), 27.0, 10, 5), (X(800), Z(87), Z(225), 27.5, 10, 6), (X(918), Z(87), Z(225), 27.5, 10, 6),
           (X(918), Z(126), Z(245), 28.0, 9, 7), (X(1124), Z(128), Z(245), 27.0, 9, 7)]
CROWN, SH = 0.62, 0.42
def body_core():
    return oloft('Body', BODY_ST, crown=CROWN, sh=SH)

def paint_low(ob):
    """burgundy below the gold line: py 158 front, 150 mid, 145 rear (face-centre test after horizontal bisects)"""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    for zc in (Z(158), Z(150), Z(145)):
        g = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=g, plane_co=Vector((0, 0, zc)), plane_no=Vector((0, 0, 1)))
    names = [m.name for m in ob.data.materials]
    if M['burg'].name not in names: ob.data.materials.append(M['burg']); names.append(M['burg'].name)
    ib = names.index(M['burg'].name)
    for f in bm.faces:
        c = f.calc_center_median()
        lim = Z(158) if c.x > X(559) else (Z(150) if c.x > X(918) else Z(145))
        if c.z < lim: f.material_index = ib
    bm.to_mesh(ob.data); bm.free(); return ob

FRONT_SLOTS = [[(345, 140), (430, 140), (434, 146), (430, 152), (345, 152), (341, 146)],
               [(440, 140), (520, 140), (524, 146), (520, 152), (440, 152), (436, 146)]]
WINDOW = [(565, 104), (615, 104), (615, 136), (565, 136)]
CAPS = [((628, 133), (638, 101)), ((664, 133), (674, 101)), ((700, 133), (710, 101))]
RWIN = [[(645, 104), (660, 104), (657, 132), (642, 132)], [(681, 104), (696, 104), (693, 132), (678, 132)]]
def build_body():
    ref = body_core(); side, top = surf(ref); hitS, hitT = surfN(ref, 'side'), surfN(ref, 'top')
    bpy.data.objects.remove(ref, do_unlink=True)
    b = body_core()
    belt(b, Z(204), Z(208), 1.6)
    specs = [(FRONT_SLOTS[0], 3.0, 1.5), (FRONT_SLOTS[1], 3.0, 1.5), (WINDOW, 2.5, 2.0)]
    specs += [(bar_px(p, q, 10), 2.5, 2.5) for p, q in CAPS] + [(w, 2.0, 1.0) for w in RWIN]
    specs += [([(806, 160), (856, 160), (860, 167), (856, 174), (806, 174)], 2.5, 1.0)]                       # rear dark slot
    specs += [([(802, 100), (816, 100), (816, 124), (802, 124)], 2.0, 1.0)]                                    # status LED window
    floors = wpockets(b, specs, side)
    b = mat(bevel(b, 0.5, 1), M['body'])
    paint_low(b)
    parts = [b]
    for sgn in (1, -1):
        # dark red mesh in the front slots and rect windows, glowing window back + vent capsules
        for k, pl in enumerate(FRONT_SLOTS):
            f = floors[(k, sgn)]
            parts.append(mat(_flat_prism('ms', cp(pl, 1.5), 'Y', *yy(sgn, f - 0.5, f + 0.6)), M['mesh']))
            for x in range(350, 520, 9):
                if x < pl[0][0] + 3 or x > pl[1][0] - 3: continue
                parts.append(mat(gbox('mb', X(x + 2), X(x), sgn * (f + 0.4), sgn * (f + 1.4), Z(151), Z(141)), M['an']))
        f = floors[(2, sgn)]
        GLOW.append(mat(_flat_prism('wg', cp(WINDOW, 2.0), 'Y', *yy(sgn, f - 0.5, f + 0.3)), M['red']))
        for y in range(108, 134, 6):                                                                           # grille bars over the glow
            parts.append(mat(gbox('gb', X(613), X(567), sgn * (f + 0.3), sgn * (f + 1.6), Z(y + 2), Z(y)), M['mesh']))
        for k, (p, q) in enumerate(CAPS):
            f = floors[(3 + k, sgn)]
            GLOW.append(mat(bevel(_flat_prism('vc', chamfer_poly(PP(bar_px(p, q, 7)), 2.5), 'Y', *yy(sgn, f - 0.5, f + 1.6)), 0.4, 1), M['red']))
        for k, w in enumerate(RWIN):
            f = floors[(6 + k, sgn)]
            parts.append(mat(_flat_prism('rw', cp(w, 1.0), 'Y', *yy(sgn, f - 0.5, f + 0.4)), M['mesh']))
        f = floors[(8, sgn)]; parts.append(mat(_flat_prism('ds', cp(specs[8][0], 1.0), 'Y', *yy(sgn, f - 0.5, f + 0.3)), M['blk']))
        f = floors[(9, sgn)]; GLOW2.append(mat(_flat_prism('led', cp([(804, 103), (814, 103), (814, 121), (804, 121)], 1.0), 'Y', *yy(sgn, f - 0.5, f + 0.8)), M['blue']))
        # gold filigree borders (wrapped strips)
        for line in ([(296, 204), (297, 168), (304, 142), (318, 128), (342, 122), (548, 122)], [(286, 159), (548, 159)],
                     [(560, 149), (918, 149)], [(918, 145), (1124, 145)], [(288, 208), (548, 208)],
                     [(934 + 5 * i, 232 + 4.0 * sin((5 * i) / 9.0)) for i in range(37)]):
            parts.append(kpsN(strip_px(line, 2.4), sgn, hitS, 0.6, M['gold'], sink=0.2, zs=8.0, xs=30.0, ch=0, bev=0))
        for cx in (952, 1000, 1048, 1096):                                                                     # scroll curls on the rear wave
            parts.append(kpsN(circ_px(cx, 232, 5, 10), sgn, hitS, 0.6, M['gold'], sink=0.2, zs=3.0, xs=4.0, ch=0, bev=0.15))
        parts.append(kpsN([(560, 122), (612, 122), (612, 126), (560, 126)], sgn, hitS, 0.5, M['gold'], sink=0.2, ch=0, bev=0.1))
        # emblem plate: gold under-plate + burgundy inset, generic hex badge, gun name
        EP = [(602, 172), (614, 160), (800, 160), (806, 166), (806, 204), (800, 210), (614, 210), (602, 198)]
        parts.append(kpsN(EP, sgn, hitS, 1.0, M['gold'], sink=0.3, zs=5.0, xs=16.0, ch=0, bev=0.25))
        parts.append(kpsN([(608 + (x - 608) * 0.985, 185 + (y - 185) * 0.88) for x, y in EP], sgn, hitS, 0.8, M['burg2'], sink=-0.7, zs=5.0, xs=16.0, ch=0, bev=0.2))
        ys = side(*P(648, 182), sgn) + 1.5
        hb = kplate(hex_px(648, 182, 15, pi / 6), sgn, ys, 1.4, M['gold'], ch=0, rim=2.4, depth=0.8, bev=0.25); parts.append(hb)
        parts.append(kplate(bar_px((641, 176), (648, 186), 4) , sgn, ys, 1.6, M['gold'], ch=0, bev=0.15))      # abstract chevron mark
        parts.append(kplate(bar_px((648, 186), (656, 176), 4), sgn, ys, 1.6, M['gold'], ch=0, bev=0.15))
        DEC.append(mat(textS('HERE COMES THE PAIN', 56, 722, Z(185), sgn, lambda x, z, sg: side(x, z, sg) + 1.5), M['wht']))
        # lion medallion (generic heraldic): star mane, face, eyes, nose
        parts.append(kpsN(star(886, 184, 21, 16, 14), sgn, hitS, 1.6, M['gold'], sink=0.3, zs=4.0, xs=6.0, ch=0, bev=0.3))
        parts.append(kpsN(circ_px(886, 186, 11, 16, 13), sgn, hitS, 1.0, M['gold'], sink=-1.4, zs=4.0, xs=6.0, ch=0, bev=0.3))
        ym = side(*P(886, 186), sgn) + 2.5
        for c in ((881, 182), (891, 182)): parts.append(kpin(c, sgn, ym, 1.4, M['an'], h=0.8))
        parts.append(kplate([(883, 190), (889, 190), (886, 195)], sgn, ym, 0.9, M['an'], ch=0, bev=0.1))
        # four-diamond emblem, pins, bolts
        for dx, dy in ((0, -5), (-5, 0), (5, 0), (0, 5)):
            parts.append(kpsN([(746 + dx, 123 + dy), (750 + dx, 127 + dy), (746 + dx, 131 + dy), (742 + dx, 127 + dy)], sgn, hitS, 0.9, M['an'], sink=0.2, zs=3.0, xs=4.0, ch=0, bev=0.15))
        for c in ((787, 166), (300, 186), (538, 188), (930, 140)):
            parts.append(kpin(c, sgn, side(*P(*c), sgn) - 0.3, 2.4, M['bare']))
        parts.append(kpsN([(1000, 130), (1118, 130), (1118, 140), (1000, 140)], sgn, hitS, 0.8, M['an'], sink=0.2, zs=4.0, xs=16.0, ch=1, bev=0.2))
    # top: rail teeth (mid), raised strip (front), seam grooves
    for px in range(570, 736, 14):
        parts.append(mat(bevel(gbox('rt', X(px + 7), X(px), -7.5, 7.5, Z(86) - 1.0, Z(82)), 0.3, 1), M['bare']))
    parts.append(mat(bevel(_flat_prism('ts', [(X(300), Z(97) - 1.0), (X(540), Z(90) - 1.0), (X(540), Z(90) + 1.6), (X(300), Z(97) + 1.6)], 'Y', -5.0, 5.0), 0.4, 1), M['an']))
    parts.append(mat(bevel(_flat_prism('ts2', [(X(806), Z(87) - 1.0), (X(912), Z(87) - 1.0), (X(912), Z(87) + 1.4), (X(806), Z(87) + 1.4)], 'Y', -6.0, 6.0), 0.4, 1), M['an']))
    log('TRIANGLES_BODY', sorted([sum(len(p.vertices) - 2 for p in o.data.polygons) for o in parts], reverse=True)[:12])
    return join('Body', parts), side, top, hitS

# ---------------- side tubes (front, burgundy bullets) and rear cylinders
def build_tubes():
    parts = []
    for sgn in (1, -1):
        yc, zc = sgn * 30.5, Z(183)
        t = lathe('tb', [(X(336), 0.0), (X(336), 7.6), (X(338), 9.6), (X(500), 9.6), (X(508), 8.8), (X(514), 7.0), (X(518), 4.4), (X(520), 0.0)], 16, (yc, zc))
        parts.append(mat(t, M['burg']))
        parts.append(mat(lathe('tc', [(X(334), 0.0), (X(334), 8.6), (X(336), 10.2), (X(346), 10.2), (X(348), 9.0), (X(348), 0.0)], 16, (yc, zc)), M['bare']))
        parts.append(mat(lathe('tr', [(X(452), 9.3), (X(452), 10.1), (X(458), 10.1), (X(458), 9.3)], 16, (yc, zc)), M['gold']))
        for c in ((358, 179), (368, 179), (378, 179), (358, 188), (368, 188), (378, 188)):
            x, z = P(*c); dz = z - zc
            parts.append(kpin(c, sgn, abs(yc) + (9.6 ** 2 - dz * dz) ** 0.5 - 0.3, 1.5, M['ink'], h=0.6))
    return join('Tubes', parts)

def build_cyls():
    parts = []
    for sgn in (1, -1):
        yc, zc = sgn * 27.0, Z(176)
        c = lathe('cy', [(X(914), 0.0), (X(915), 5.0), (X(918), 9.5), (X(923), 12.6), (X(929), 14.0), (X(1140), 14.0), (X(1143), 12.4), (X(1145), 8.0), (X(1145), 0.0)], 20, (yc, zc))
        cut(c, gbox('c', X(1068), X(948), sgn * 38.5, sgn * 50.0, zc - 7.5, zc + 7.5))           # milled flat window
        parts.append(mat(bevel(c, 0.4, 1), M['gm']))
        parts.append(mat(gbox('cw', X(1064), X(952), sgn * 37.6, sgn * 38.8, zc - 5.0, zc + 5.0), M['an']))      # inner bright core
        for a, b in ((940, 948), (1068, 1076)):
            parts.append(mat(lathe('cr', [(X(a), 13.8), (X(a), 14.3), (X(a) - 0.5, 14.8), (X(b) + 0.5, 14.8), (X(b), 14.3), (X(b), 13.8)], 20, (yc, zc)), M['bare']))
    return join('Cyls', parts)

# ---------------- carry loop, top blocks, trim bracket
def build_loop():
    l = tprism('Loop', cp([(912, 86), (990, 88), (1004, 92), (1022, 104), (1040, 120), (1046, 130), (912, 130)], 3), 12.0, top=4, bot=1, ends=3)
    through(l, [(927, 102), (980, 102), (984, 112), (980, 123), (927, 123)], ch=2)
    for sgn in (1, -1): kgroove(l, [(990, 96), (1030, 118)], sgn, 12.0, w=1.4, d=0.8)
    parts = [mat(bevel(l, 0.4, 1), M['an'])]
    for sgn in (1, -1):
        for c in ((987, 120), (997, 120)): parts.append(kpin(c, sgn, 12.0, 1.6, M['bare']))
    return join('Loop', parts)

def build_blocks():
    a = tprism('Blocks', cp([(740, 80), (768, 80), (768, 98), (740, 98)], 2), 17.0, top=5, bot=0, ends=2.5)
    b = tprism('bb', cp([(770, 84), (800, 84), (800, 98), (770, 98)], 2), 15.0, top=4, bot=0, ends=2)
    for sgn in (1, -1): kgroove(a, [(746, 84), (746, 96)], sgn, 17.0, w=1.2, d=0.8); kgroove(a, [(762, 84), (762, 96)], sgn, 17.0, w=1.2, d=0.8)
    parts = [mat(bevel(a, 0.4, 1), M['bare']), mat(bevel(b, 0.4, 1), M['body'])]
    parts.append(mat(gbox('bc', X(798), X(772), -9.0, 9.0, Z(84) - 0.6, Z(84) + 0.8), M['an']))
    return join('Blocks', parts)

def build_trim():
    parts = []
    br = tprism('br', cp([(1104, 128), (1138, 126), (1140, 150), (1104, 152)], 2), 10.0, top=2, bot=2, ends=2)        # butt bracket
    parts.append(mat(bevel(br, 0.4, 1), M['an']))
    parts.append(mat(bevel(cyl('bp', P(1124, 139), 4.5, -12.0, 12.0, 'Y', 14), 0.3, 1), M['bare']))
    return join('Trim', parts)

# ---------------- lower: handguard, housing, foregrip, trigger, grip, well, mag, butt pad
def build_handguard():
    h = tprism('Handguard', cp([(283, 208), (600, 208), (600, 250), (590, 258), (300, 258), (288, 250)], 4), 24.0, top=2, bot=6, ends=4)
    parts = [mat(bevel(h, 0.4, 1), M['an'])]
    for sgn in (1, -1):
        pads = [mat(bevel(_flat_prism('pd', chamfer_poly(PP([(x0, 216), (x0 + 46, 216), (x0 + 46, 253), (x0, 253)]), 4.0), 'Y', *yy(sgn, 23.5, 26.0)), 0.4, 1), M['rub']) for x0 in (297, 350, 403, 456, 509)]
        pj = join('pads', pads); hatch(pj, sgn, 26.0, 297, 555, 216, 253, 10, w=1.3, d=0.6); parts.append(pj)
        for c in ((292, 236), (603, 236)): parts.append(kpin(c, sgn, 24.0, 1.8, M['bare']))
    return join('Handguard', parts)

def build_housing():
    h = tprism('Housing', cp([(548, 208), (640, 208), (640, 236), (628, 252), (548, 252)], 3), 25.0, top=2, bot=5, ends=4)
    pocket(h, [(560, 220), (622, 220), (622, 232), (560, 232)], 25.0, depth=2.0, ch=1.5)
    parts = [mat(bevel(h, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kpin((568, 242), sgn, 25.0, 2.2, M['an'])); parts.append(kpin((616, 242), sgn, 25.0, 2.2, M['an']))
    return join('Housing', parts)

FOREGRIP = [(398, 258), (468, 258), (468, 272), (462, 280), (460, 380), (456, 398), (446, 404), (414, 404), (404, 398), (400, 380), (402, 280), (398, 272)]
def build_foregrip():
    g = tprism('Foregrip', cp(FOREGRIP, 2), 16.0, top=3, bot=5, ends=5)
    belt(g, Z(272), Z(278), 2.0)
    parts = [mat(bevel(g, 0.5, 1), M['grip'])]
    PN = chk([(412, 292), (452, 290), (450, 378), (442, 392), (418, 392), (410, 380)], 1)
    for sgn in (1, -1):
        parts.append(kplate(PN, sgn, 16.0, 0.9, M['gold'], ch=0, bev=0.2))
        pn = kplate([(431 + (x - 431) * 0.84, 341 + (y - 341) * 0.93) for x, y in PN], sgn, 16.0, 2.4, M['rub'], ch=0, bev=0.3)
        for k in range(10): kgroove(pn, [(410, 298 + 9 * k), (456, 298 + 9 * k)], sgn, 18.4, w=1.0, d=0.5)
        parts.append(pn)
        parts.append(kpin((432, 266), sgn, 16.0, 2.0, M['bare']))
    return join('Foregrip', parts)

GRIP = [(700, 222), (796, 222), (806, 250), (820, 290), (830, 335), (832, 370), (826, 395), (812, 406), (770, 406), (758, 398), (752, 375), (740, 330), (724, 290), (712, 262), (704, 240)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 3), 15.0, top=3, bot=5, ends=5)
    parts = [mat(bevel(g, 0.5, 1), M['grip'])]
    GP = [(730, 254), (782, 248), (796, 292), (804, 340), (802, 380), (778, 386), (764, 350), (748, 300)]
    for sgn in (1, -1):
        pn = kplate(chk(GP, 1), sgn, 15.0, 1.6, M['rub'], ch=0, bev=0.3)
        for k in range(-6, 12): kgroove(pn, [(700 + 9 * k, 240), (790 + 9 * k, 400)], sgn, 16.6, w=0.8, d=0.45)
        parts.append(pn)
        for line in ([(720, 240), (734, 274), (748, 314), (760, 354), (770, 394)], [(788, 238), (802, 272), (812, 310), (818, 350), (816, 382), (806, 394)]):
            parts.append(kplate(strip_px(line, 3.0), sgn, 15.0, 2.0, M['gold'], ch=0, bev=0.2))
        parts.append(kpin((760, 232), sgn, 15.0, 2.0, M['bare']))
    return join('Grip', parts)

WELL = [(916, 243), (1102, 243), (1102, 350), (1090, 358), (948, 358), (940, 330), (928, 290)]
def build_well():
    w = tprism('Well', cp(WELL, 3), 20.0, top=2, bot=4, ends=3)
    pocket(w, chk([(955, 250), (1095, 250), (1095, 277), (972, 277), (958, 268)], 1), 20.0, depth=2.5, ch=0.5)
    for sgn in (1, -1):
        for y in (286, 296, 306): kgroove(w, [(1072, y), (1077, y)], sgn, 20.0, w=3.0, d=2.0)
        kgroove(w, [(1060, 340), (1060, 356)], sgn, 20.0, w=1.6, d=0.8)
    parts = [mat(bevel(w, 0.4, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate(strip_px([(928, 254), (938, 290), (949, 330), (955, 350)], 4.0), sgn, 19.6, 2.2, M['cu'], ch=0, bev=0.25))
        parts.append(kplate([(962, 288), (1040, 288), (1040, 346), (962, 346)], sgn, 20.0, 2.0, M['blk'], ch=3, rim=2.0, depth=1.0))
        for x in (1084, 1093): parts.append(kplate([(x, 284), (x + 5, 284), (x + 5, 346), (x, 346)], sgn, 20.0, 2.0, M['gm'], ch=1, bev=0.25))
        DEC.append(mat(textw('777', 12, 1072, Z(327), sgn, lambda x, z: 20.15), M['wht']))
        parts.append(kpin((1092, 262), sgn, 20.0, 2.0, M['bare']))
    return join('Well', parts)

MAG = [(930, 352), (1102, 352), (1104, 385), (1096, 396), (944, 440), (934, 436), (930, 420)]
def build_mag():
    m = tprism('Mag', cp(MAG, 3), 15.0, top=1, bot=2, ends=3)
    for sgn in (1, -1):
        for x in (956, 980, 1004, 1028, 1052, 1076): kgroove(m, [(x, 360), (x, 430 - (x - 944) * 44.0 / 152.0)], sgn, 15.0, w=2.4, d=1.8)
    parts = [mat(bevel(m, 0.4, 1), M['blk'])]
    base = tprism('mb', cp([(1102, 386), (1110, 390), (1110, 402), (946, 452), (934, 448), (930, 438), (944, 430), (1096, 388)], 2), 17.0, top=2, bot=2, ends=2)
    for sgn in (1, -1):
        for x in range(958, 1096, 16): kgroove(base, [(x, 446 - (x - 944) * 0.30), (x, 432 - (x - 944) * 0.29)], sgn, 17.0, w=3.0, d=1.8)
    parts.append(mat(bevel(base, 0.4, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(1088, 352), (1104, 352), (1104, 380), (1088, 380)], sgn, 15.0, 2.0, M['gm'], ch=1.5, bev=0.3))      # latch
        parts.append(kplate([(948, 360), (972, 360), (972, 372), (948, 372)], sgn, 15.0, 0.6, M['wht'], ch=1, bev=0.15))           # round-count label
    return join('Mag', parts)

BUTT = [(1125, 124), (1150, 119), (1205, 265), (1203, 280), (1190, 290), (1155, 292)]
def build_butt():
    b = tprism('Butt', cp(BUTT, 3), 17.0, top=4, bot=4, ends=4)
    parts = [mat(bevel(b, 0.5, 1), M['burg'])]
    for sgn in (1, -1):
        ip = _flat_prism('ip', _offset(chamfer_poly(PP(BUTT), 3), 5.5), 'Y', *yy(sgn, 16.6, 18.8))
        parts.append(mat(bevel(ip, 0.4, 1), M['burg2']))
        parts.append(kpin((1146, 140), sgn, 17.0, 2.0, M['bare']))
    pad = _flat_prism('pad', [(X(1151), Z(118)), (X(1206), Z(262)), (X(1211), Z(259)), (X(1156), Z(115))], 'Y', -14.0, 14.0)
    parts.append(mat(bevel(pad, 0.5, 1), M['rub']))
    return join('Butt', parts)

# ---------------- holo sight: blue frame on a dark mount, glass, red reticle, blue rim glow
SZ = Z(50); SXF, SXR = X(659), X(700)
def sq(hy, hz, ch): return chamfer_poly([(-hy, SZ - hz), (hy, SZ - hz), (hy, SZ + hz), (-hy, SZ + hz)], ch)
GLOWRET = []
def build_sight():
    parts = []
    mnt = tprism('mnt', cp([(652, 86), (724, 86), (724, 82), (712, 76), (656, 76), (652, 80)], 1.5), 10.0, top=2, bot=0, ends=2)
    for sgn in (1, -1): kgroove(mnt, [(664, 80), (708, 80)], sgn, 10.0, w=1.2, d=0.6)
    parts.append(mat(bevel(mnt, 0.3, 1), M['an']))
    fr = _flat_prism('fr', sq(16.0, 16.8, 4.0), 'X', SXR, SXF)
    cut(fr, _flat_prism('c', sq(13.5, 14.3, 3.0), 'X', SXR - 5, SXF + 5))
    parts.append(mat(bevel(fr, 0.5, 1), M['blu']))
    hood = _flat_prism('hd', [(-16.6, SZ + 13.0), (16.6, SZ + 13.0), (16.6, SZ + 17.4), (-16.6, SZ + 17.4)], 'X', SXF - 6.0, SXF + 3.0)
    parts.append(mat(bevel(hood, 0.5, 1), M['blu']))
    for sgn in (1, -1):
        ck = tprism('ck', cp([(700, 78), (704, 64), (724, 80), (724, 86), (700, 86)], 1.5), 1.8, top=0.6, bot=0, ends=0.6, yc=sgn * 14.8)
        parts.append(mat(bevel(ck, 0.3, 1), M['blu']))
        parts.append(mat(bevel(cyl('kn', (X(690), Z(40)), 3.0, *yy(sgn, 16.0, 19.0), 'Y', 12), 0.3, 1), M['an']))    # brightness knob
        parts.append(kpin((668, 82), sgn, 10.0, 1.6, M['bare']))
    o = join('Sight', parts)
    rim = _flat_prism('Glow2Sight', sq(13.5, 14.3, 3.0), 'X', SXF - 1.6, SXF)
    cut(rim, _flat_prism('c', sq(12.6, 13.4, 2.6), 'X', SXF - 3, SXF + 1))
    GLOW2S.append(mat(rim, M['blue']))
    xr = X(684)
    ring = [Vector((xr, 5.0 * cos(2 * pi * i / 24), SZ + 5.0 * sin(2 * pi * i / 24))) for i in range(25)]
    ret = [tube_path('ret', ring, 0.45, M['red'], 4)]
    for a in range(4):
        u, v = cos(a * pi / 2), sin(a * pi / 2)
        ret.append(tube_path('tk', [Vector((xr, 7.0 * u, SZ + 7.0 * v)), Vector((xr, 10.0 * u, SZ + 10.0 * v))], 0.45, M['red'], 4))
    ret.append(mat(cyl('dot', (0, SZ), 0.9, xr - 0.4, xr + 0.4, 'X', 10), M['red']))
    GLOWRET.append(join('GlowReticle', ret))
    lens = mat(gbox('pane', X(681), X(679), -13.6, 13.6, SZ - 14.4, SZ + 14.4), M['glass'])
    return o, join('OpticLens', [lens])
GLOW2S = []

def build_all():
    materials()
    O = {}
    O['Body'], side, top, hitS = build_body(); log('body')
    O['Barrel'] = build_barrel(); O['Jacket'] = build_jacket(); log('jacket')
    O['Tubes'] = build_tubes(); O['Cyls'] = build_cyls(); O['Loop'] = build_loop(); O['Blocks'] = build_blocks(); O['Trim'] = build_trim()
    O['Handguard'] = build_handguard(); O['Housing'] = build_housing(); O['Foregrip'] = build_foregrip(); O['Grip'] = build_grip()
    O['Well'] = build_well(); O['Mag'] = build_mag(); O['Butt'] = build_butt(); log('lower')
    O['Trigger'] = mat(bevel(tprism('Trigger', cp([(682, 222), (696, 222), (701, 240), (697, 259), (686, 257), (689, 240)], 1.5), 4.2, top=1.2, bot=1.2, ends=1.2), 0.3, 1), M['an'])
    O['Sight'], O['OpticLens'] = build_sight()
    O['GlowReticle'] = GLOWRET[0]
    O['Decals'] = join('Decals', DEC)
    O['GlowVents'] = join('GlowVents', GLOW)
    O['Glow2Led'] = join('Glow2Led', GLOW2)
    O['Glow2Sight'] = GLOW2S[0]
    par = {n: 'Body' for n in O if n != 'Body'}
    par.update(OpticLens='Sight', GlowReticle='Sight', Glow2Sight='Sight')
    return finish(O, 'HereComesThePain', par, {'Trigger': P3(689, 225), 'Mag': P3(1015, 352)})

run(build_all, 'pain')
