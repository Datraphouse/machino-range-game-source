# PLUNDERER'S TREASURE - Mythic engraved gold/steel pirate SMG (showcase kit). Ref: Mythic Grade/Plunderer's Treasure.jpg (3/4 side,
# grid refs/myth/plt_grid.png, crop 0,80, 0.5 mm/px, bore V 265, muzzle left). Parts: gold-cone flash hider; faceted handguard with
# glowing window + dot row + engraved top plates; angled ribbed fore-grip with gold fins; engraved receiver w/ gold ship's wheel (spins),
# own 'PLUNDERER' plaque; gold wavy pipes; carbon/steel stock w/ strap+buckle, starfield panel, gold filigree butt; faceted holo optic
# on gold mount; carbon pistol grip w/ engraved side; mag in grip w/ gold chevron. Moving: Trigger, Magazine, RecoilBolt.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'plt', 'assets_leg_plt', 'plt.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 265, 0.5
C0 = (-0.29, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 0.85, C0[1] + dy * 0.85, C0[2] + dz * 0.85)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.28, 0.24, 0.0), (-0.28, 0, -0.01)), 'zfront': ((-0.1, 0.24, 0.0), (-0.1, 0, -0.02)), 'zrear': ((-0.48, 0.24, 0.0), (-0.48, 0, -0.04))}
GROUPS = {'upper': ['Handguard', 'Receiver', 'Optic', 'GlowVents', 'GlowLens'], 'lower': ['Frame', 'Grip', 'Trigger', 'Magazine', 'Fore', 'Wheel', 'RecoilBolt'], 'attach': ['Stock', 'Muzzle', 'Pipes']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9291)

def materials():
    base_materials()
    M['stl'] = wornH('plt_stl', '#8a8c90', '#6e7074', metal=0.95, rough=0.3, wear='#c8cace', edge=1.6, scratch=1.0, dirt=0.7, pits=0.3, seed=96111)
    M['scl'] = wornH('plt_eng', '#5a5c60', '#7a7c80', metal=0.95, rough=0.38, wear='#b0b2b6', edge=1.8, scratch=0.8, dirt=1.1, pits=0.6, seed=96112)
    M['gld'] = wornH('plt_gld', '#c8962e', '#a87820', metal=1.0, rough=0.25, wear='#f0d080', edge=1.5, scratch=0.5, dirt=0.8, seed=96113)
    M['blk'] = wornH('plt_cf', '#1a1a1c', '#2a2a2e', metal=0.4, rough=0.45, wear='#4a4a50', edge=1.0, scratch=0.4, dirt=0.5, seed=96114)
    M['grp'] = wornH('plt_grp', '#202022', '#2c2c30', metal=0.2, rough=0.6, wear='#55565c', edge=1.0, dirt=0.6, seed=96115)
    M['sky'] = wornH('plt_sky', '#101a3a', '#1c2a5a', metal=0.3, rough=0.3, wear='#4a5a9a', edge=0.6, patch=1.0, seed=96116)
    M['tar'] = M['blk']; M['slv'] = M['stl']; M['gun'] = M['stl']; M['eng'] = M['gld']; M['brz'] = M['gld']; M['rb'] = M['grp']
    energy('lens', '#ffd890', 1.2); energy('vg', '#ff9a30', 5.0); energy('cy', '#ffb050', 2.5); energy('tp', '#fff0c0', 4.0); energy('gem', '#c0d8ff', 3.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['vg'], M['cy'], M['tp']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.12, 1), m)
def V3(u, v, y): return Vector((X(u), y, Z(v)))
def line(pts, y, m, rr=0.45): return mat(tube_path('ln', [V3(u, v, y) for u, v in pts], rr, m, 5), m)
def rotX(o, a, zc, yc=0.0):
    o.data.transform(Matrix.Translation((0, yc, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, -yc, -zc))); return o
def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.15):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)
def blob(name, u, v, y, rx, ry, rz, m, seg=12, rot=0.0):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(6, seg * 2 // 3), radius=1.0)
    c, s_ = math.cos(rot), math.sin(rot)
    for vt in bm.verts:
        x, yy_, z = vt.co.x * rx, vt.co.y * ry, vt.co.z * rz
        vt.co = Vector((X(u) + x * c - z * s_, y + yy_, Z(v) + x * s_ + z * c))
    return mat(mk(name, bm), m)
def zap(u0, u1, v, amp, y, seed, r=0.7, n=14):
    random.seed(seed); pts = [V3(u0 + (u1 - u0) * i / n, v + (random.uniform(-amp, amp) if 0 < i < n else 0), y) for i in range(n + 1)]
    GP.append(mat(tube_path('zp', pts, r, M['vg'], 6), M['vg']))
def lightning(box, y, seed, n=5, r=0.6):
    """branching void lightning across a panel box (u0, v0, u1, v1)"""
    random.seed(seed); u0, v0, u1, v1 = box
    for k in range(n):
        a = (random.uniform(u0, u1), random.uniform(v0, v1)); pts = [a]
        for i in range(7):
            pu, pv = pts[-1]; pts.append((min(max(pu + random.uniform(8, 18) * (1 if k % 2 else -1), u0 + 2), u1 - 2), min(max(pv + random.uniform(-7, 7), v0 + 2), v1 - 2)))
        GP.append(mat(tube_path('lt', [V3(u, v, y) for u, v in pts], r, M['vg'], 5), M['vg']))
        bu, bv = pts[3]; br = [(bu, bv), (bu + random.uniform(-10, 10), min(max(bv + random.uniform(-10, 10), v0 + 2), v1 - 2))]
        GP.append(mat(tube_path('lb', [V3(u, v, y) for u, v in br], r * 0.7, M['vg'], 5), M['vg']))

def bez(p0, p1, p2, n=6): return [p0 * (1 - t) ** 2 + p1 * 2 * (1 - t) * t + p2 * t * t for t in [i / n for i in range(n + 1)]]
def horn(pts, r0, m, flat=0.5, sides=6, r1=0.15):
    """curved tapered blade spike along a 3D path (mm); flattened across the bend plane"""
    bm = bmesh.new(); rings = []; n = len(pts)
    for i, p in enumerate(pts):
        t = i / (n - 1); r = r0 * (1 - t) ** 0.85 + r1 * t
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        a = Vector((0, 1, 0)) if abs(d.y) < 0.8 else Vector((1, 0, 0))
        s1 = (a - d * a.dot(d)).normalized(); s2 = d.cross(s1).normalized()
        rings.append([bm.verts.new(p + s1 * (r * flat * math.cos(2 * math.pi * k / sides)) + s2 * (r * math.sin(2 * math.pi * k / sides))) for k in range(sides)])
    for i in range(n - 1):
        for k in range(sides):
            k2 = (k + 1) % sides; bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
    bm.faces.new(rings[0]); bm.faces.new(list(reversed(rings[-1])))
    return mat(mk('hn', bm), m)
def spk(b, md, tp, r0, m, y=0.0, ym=None, yt=None, flat=0.5, sides=6):
    ym = y if ym is None else ym; yt = ym if yt is None else yt
    return horn(bez(V3(b[0], b[1], y), V3(md[0], md[1], ym), V3(tp[0], tp[1], yt)), r0, m, flat, sides)
def diamond_side(u, v, sgn, ysurf, a, b, m, t=1.2):
    """proud diamond scale plate on a side wall (a, b half-diagonals in px)"""
    pts = [(u - a, v), (u, v - b), (u + a, v), (u, v + b)]
    return mat(bevel(cprism('dm', cp(pts, 0.4), t, 0.5, sgn * ysurf), 0.1, 1), m)
def scale_patch(u0, u1, v0, v1, sgn, ysurf, m, a=7, b=5, t=1.2):
    out = []; row = 0; v = v0 + b
    while v <= v1 - b + 0.1:
        u = u0 + a + (a if row % 2 else 0)
        while u <= u1 - a + 0.1:
            yv = ysurf(u) if callable(ysurf) else ysurf
            out.append(diamond_side(u, v, sgn, yv, a, b, m, t)); u += 2 * a
        v += b; row += 1
    return out
def diamond_top(u, y, ztop, a_mm, b_mm, m, h=1.6):
    pts = [(X(u) - a_mm, y), (X(u), y - b_mm), (X(u) + a_mm, y), (X(u), y + b_mm)]
    return mat(bevel(prism('dt', pts, 'Z', ztop - 0.8, ztop + h), 0.3, 1), m)

def spiral(cu, cv, r0, turns, sgn, y, m, rr=0.9, flip=1):
    pts = []
    for i in range(int(turns * 16) + 1):
        a = flip * i / 16 * 2 * math.pi; r = r0 * (1 - i / (turns * 16) * 0.85)
        pts.append(V3(cu + r * math.cos(a), cv + r * math.sin(a), y))
    return mat(tube_path('sp', pts, rr, m, 6), m)

def scrolls(box, sgn, y, seed, n=10, r=10):
    """flowing gold acanthus: sine vines across the panel with scroll curls budding off them"""
    random.seed(seed); u0, v0, u1, v1 = box; out = []; H = v1 - v0
    rows = max(1, int(H // (r * 2.6)))
    for j in range(rows):
        vc = v0 + H * (j + 0.5) / rows; ph = random.uniform(0, 6.28); per = r * 5.0
        pts = [(u, vc + r * 0.8 * math.sin(ph + (u - u0) / per * 6.28)) for u in [u0 + 2 + (u1 - u0 - 4) * i / 60 for i in range(61)]]
        out.append(line(pts, y, M['gld'], 0.6))
        for i in range(4, 60, 12):
            cu, cv = pts[i]; up = 1 if (i // 7) % 2 else -1
            cr = r * random.uniform(0.55, 0.8); cv2 = min(max(cv + up * cr, v0 + cr), v1 - cr)
            out.append(spiral(cu + cr * 0.3, cv2, cr, 1.5, sgn, y, M['gld'], 0.5, up))
            out.append(mat(tube_path('lf', [V3(cu, cv, y), V3(cu + cr * 0.6, (cv + cv2) / 2 - up * 2, y), V3(cu + cr * 1.2, cv2 + up * cr * 0.6, y)], 0.45, M['gld'], 5), M['gld']))
    return out

def ring(cu, cv, r, y, m, rr=0.5, n=32): return mat(tube_path('rg', [V3(cu + r * math.cos(i * 2 * math.pi / n), cv + r * math.sin(i * 2 * math.pi / n), y) for i in range(n + 1)], rr, m, 6), m)
def band(u0, u1, vt, vb, hw, m, grow=1.2, ch=3.0):
    return mat(oloft('bd', ostep(u0, u1, vt - grow / MMPX, vb + grow / MMPX, hw + grow, ch, ch), crown=0.6, sh=0.45), m)
def filigree(box, sgn, y, seed, r=7):
    u0, v0, u1, v1 = box
    return [line([(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)], y, M['gld'], 0.5)] + scrolls((u0 + 3, v0 + 3, u1 - 3, v1 - 3), sgn, y, seed, 6, r)
def tpts(tb, n=40):                                          # smooth Catmull-Rom through the control points
    P = [V3(u, v, y) for u, v, y in tb]; out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(n // (len(P) - 1)):
            t = k / (n // (len(P) - 1))
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1]); return out


def rune(u, v, y, seed, s=6):
    random.seed(seed); pts = [(u, v + s), (u, v - s)]
    out = [line(pts, y, M['vg'], 0.5)]
    for _ in range(2):
        a = random.choice((-1, 1)); vv = v + random.uniform(-s, s * 0.4)
        out.append(line([(u, vv), (u + a * s * 0.7, vv - s * 0.6)], y, M['vg'], 0.5))
    return join('rn', out)


def tpts(tb, n=40):                                          # smooth Catmull-Rom through the control points
    P = [V3(u, v, y) for u, v, y in tb]; out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(n // (len(P) - 1)):
            t = k / (n // (len(P) - 1))
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1]); return out


def rune(u, v, y, seed, s=6):
    random.seed(seed); pts = [(u, v + s), (u, v - s)]
    out = [line(pts, y, M['vg'], 0.5)]
    for _ in range(2):
        a = random.choice((-1, 1)); vv = v + random.uniform(-s, s * 0.4)
        out.append(line([(u, vv), (u + a * s * 0.7, vv - s * 0.6)], y, M['vg'], 0.5))
    return join('rn', out)


def tpts(tb, n=40):                                          # smooth Catmull-Rom through the control points
    P = [V3(u, v, y) for u, v, y in tb]; out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(n // (len(P) - 1)):
            t = k / (n // (len(P) - 1))
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1]); return out

def stars(box, sgn, y, seed, n=14):                      # constellation engraving: star dots joined by fine lines + 4-point stars
    random.seed(seed); u0, v0, u1, v1 = box; out = []; pts = [(random.uniform(u0, u1), random.uniform(v0, v1)) for _ in range(n)]
    pts.sort()
    for i in range(len(pts) - 1):
        if random.random() < 0.7: out.append(line([pts[i], pts[i + 1]], y, M['gld'], 0.3))
    for (u, v) in pts:
        out.append(blob('st', u, v, y, 1.6, 0.5, 1.6, M['gld'], 6))
        if random.random() < 0.35: out += [line([(u - 5, v), (u + 5, v)], y, M['gld'], 0.3), line([(u, v - 5), (u, v + 5)], y, M['gld'], 0.3)]
    return out

def gem(u, v, y, m, s=8):
    return mat(bevel(cprism('gm', [(X(u), Z(v - s)), (X(u + s * 0.7), Z(v)), (X(u), Z(v + s)), (X(u - s * 0.7), Z(v))], abs(y) + 1.5, 0.0, 0.0), 0.3, 1), m) if False else \
        mat(bevel(cprism('gm', cp([(u, v - s), (u + s * 0.7, v), (u, v + s), (u - s * 0.7, v)], 0.3), 2.0, 0.8, y), 0.2, 1), m)







def snapdec(p, maxt=4.0):                 # raycast each thin side decal onto the nearest real surface (any non-decal part) so nothing floats
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); bm = bmesh.new(); dec = []
    for o in p:
        if not o or o.type != 'MESH': continue
        ys = [(o.matrix_world @ v.co).y for v in o.data.vertices]
        if ys and max(ys) - min(ys) <= maxt and abs(sum(ys) / len(ys)) > 8: dec.append(o); continue
        me = o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    tree = BVHTree.FromBMesh(bm); drop = []
    for o in dec:
        ws = [o.matrix_world @ v.co for v in o.data.vertices]; ys = [w.y for w in ws]
        sgn = 1 if sum(ys) > 0 else -1; cx = sum(w.x for w in ws) / len(ws); cz = sum(w.z for w in ws) / len(ws)
        hit = tree.ray_cast(Vector((cx, sgn * 400.0, cz)), Vector((0, -sgn, 0)), 800.0)
        if hit[0] is None: drop.append(o); continue
        inner = min(ys) if sgn > 0 else max(ys); d = hit[0].y - inner - sgn * 0.5
        if abs(d) > 14.0: drop.append(o); continue
        o.location.y += d
    bm.free()
    for o in drop: bpy.data.objects.remove(o, do_unlink=True)
    return [o for o in p if o not in drop]


def circ(cu, cv, r, n=24): return [(cu + r * math.cos(2 * math.pi * k / n), cv + r * math.sin(2 * math.pi * k / n)) for k in range(n)]

def build_muzzle():
    p = [mat(bevel(plathe('Muzzle', [(X(14), 0), (X(14), 20.0), (X(24), 22.0), (X(40), 22.0), (X(44), 17.0), (X(70), 15.0), (X(74), 0)], 24, Z(265)), 0.4, 1), M['stl'])]
    p.append(mat(plathe('bo', [(X(12), 6.0), (X(12), 9.0), (X(30), 9.0), (X(30), 6.0)], 20, Z(265)), M['blk']))
    for k in range(3): p.append(mat(bevel(plathe('mr', [(X(22 + k * 7), 21.0), (X(22 + k * 7), 23.0), (X(25 + k * 7), 23.0), (X(25 + k * 7), 21.0)], 24, Z(265)), 0.2, 1), M['gld']))
    p.append(mat(bevel(plathe('cone', [(X(70), 12.0), (X(70), 13.0), (X(150), 24.0), (X(165), 24.0), (X(165), 12.0)], 20, Z(265)), 0.3, 1), M['gld']))
    for k in range(10):                                     # cone flutes
        a = 2 * math.pi * k / 10; o = mat(bevel(gbox('fl', X(150), X(80), -1.2, 1.2, 0, 4.0), 0.3, 1), M['stl'])
        o.data.transform(Matrix.Translation((0, 0, Z(265))) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, 12.0 + (k % 2) * 3))); p.append(o)
    return J('Muzzle', p)

def build_handguard():
    HG = [(64, 140), (150, 132), (330, 132), (440, 150), (440, 396), (176, 396), (166, 300), (166, 242), (64, 242)]
    p = [mat(bevel(cprism('Handguard', cp(HG, 10), 30.0, 13.0), 0.5, 1), M['stl'])]
    through(p[0], rrect(200, 312, 330, 368, 10), ch=1.2, hw=60)
    through(p[0], rrect(200, 196, 290, 226, 12), ch=1.0, hw=60)
    for (cu, cv) in ((250, 270), (330, 270)):
        through(p[0], circ(cu, cv, 15, 16), ch=0.8, hw=60)
        GP.append(mat(bevel(cyl('pt', P(cu, cv), 13.5, -22.0, 22.0, 'Y', 16), 0.2, 1), M['vg']))
    GP.append(mat(bevel(gbox('win', X(330), X(200), -20, 20, Z(368), Z(312)), 0.3, 1), M['cy']))
    for u in (190, 215, 282, 300, 362, 388): GP.append(mat(bevel(cprism('dot', cp(rrect(u, 265, u + 14, 274, 3), 0.3), 30.6, 1.0), 0.1, 1), M['vg']))
    p.append(mat(bevel(cprism('tp', cp([(70, 146), (300, 132), (338, 134), (338, 152), (80, 168)], 3), 24.0, 5.0), 0.4, 1), M['gld']))
    p.append(mat(bevel(cprism('tp2', cp([(160, 122), (340, 122), (350, 136), (150, 136)], 2), 16.0, 4.0), 0.4, 1), M['stl']))
    p.append(mat(bevel(cprism('lip', cp([(64, 236), (166, 236), (166, 250), (64, 250)], 2), 31.5, 3.0), 0.3, 1), M['gld']))
    p.append(mat(bevel(cprism('st1', cp([(176, 380), (440, 380), (440, 402), (176, 402)], 2), 31.5, 3.0), 0.3, 1), M['scl']))
    for sgn in (1, -1):
        p.append(PL(rrect(80, 172, 160, 228, 5), sgn, 30.0, M['scl'], 1.2, 0.5))
        p.append(PL(rrect(345, 180, 430, 360, 6), sgn, 30.0, M['scl'], 1.2, 0.5))
        for pts in ([(170, 172), (230, 168), (290, 180), (330, 176)], [(84, 176), (156, 176), (156, 224), (84, 224), (84, 176)], [(349, 184), (426, 184), (426, 356), (349, 356), (349, 184)], [(180, 300), (196, 380)]):
            p.append(line(pts, sgn * 31.4, M['gld'], 0.55))
        for (cu, cv, f) in ((370, 215, 1), (405, 255, -1), (370, 300, 1), (405, 335, -1), (105, 200, 1), (140, 200, -1)): p.append(spiral(cu, cv, 15, 1.6, sgn, sgn * 31.3, M['gld'] if f > 0 else M['stl'], 0.55, f))
        p += dscrews([(420, 372), (215, 300), (90, 232)], sgn, 31.0, 1.5, M['gld'], 0.8)
    p.append(mat(bevel(cyl('kn', P(425, 272), 12.0, -36.0, 36.0, 'Y', 20), 0.4, 1), M['stl']))
    return J('Handguard', snapdec([q for q in p if q]))

def build_fore():                         # angled fore-grip with gold fins + engraved band
    p = [mat(bevel(cprism('Fore', cp([(150, 392), (430, 392), (430, 575), (402, 572), (330, 520), (230, 460), (160, 430)], 8), 20.0, 6.0), 0.5, 1), M['stl'])]
    for k in range(5): p.append(mat(bevel(cprism('fin', cp(rrect(236 + k * 30, 412 + k * 22, 252 + k * 30, 440 + k * 22, 6), 1.0), 22.5, 3.0), 0.3, 1), M['gld']))
    for sgn in (1, -1):
        p.append(line([(160, 420), (300, 420), (420, 420)], sgn * 20.0, M['gld'], 0.5)); p.append(line([(330, 440), (410, 440), (420, 560)], sgn * 20.0, M['gld'], 0.4))
        for k in range(6): p.append(line([(340 + k * 12, 448), (346 + k * 12, 460)], sgn * 20.0, M['scl'], 0.35))
    p.append(spiral(160, 375, 30, 1.8, -1, -26.0, M['gld'], 0.8, 1)); p.append(spiral(160, 375, 30, 1.8, 1, 26.0, M['gld'], 0.8, 1))
    p.append(mat(bevel(cyl('fc', P(160, 375), 34.0, -24.0, 24.0, 'Y', 28), 0.6, 1), M['scl']))
    return J('Fore', snapdec([q for q in p if q]))

def build_receiver():
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 12.0, 10.0) for u, vt, vb, hw in [(420, 160, 395, 32.0), (600, 150, 400, 33.0), (860, 160, 400, 31.0)]], crown=0.55, sh=0.4), M['scl'])]
    for sgn in (1, -1):
        p.append(PL(rrect(605, 200, 850, 345, 6), sgn, 33.0, M['stl'], 1.2, 0.5))
        for i, cu in enumerate(range(640, 840, 46)):
            for j, cv in enumerate((232, 296)): p.append(spiral(cu, cv + (i % 2) * 14, 18, 1.6, sgn, sgn * 34.3, M['gld'] if (i + j) % 2 else M['scl'], 0.7, 1 if (i + j) % 2 else -1))
        p.append(line([(615, 264), (680, 250), (740, 272), (800, 252), (840, 266)], sgn * 34.3, M['gld'], 0.5))
        p.append(line([(608, 203), (847, 203), (847, 342), (608, 342), (608, 203)], sgn * 34.3, M['gld'], 0.7))
        p.append(PL(rrect(720, 345, 850, 385, 4), sgn, 33.2, M['gld'], 1.0, 0.4))
        p.append(mat(textw('PLUNDERER', 58.0, 785, Z(365), sgn, lambda x, z: 34.0, 0.6), M['blk']))
        p.append(line([(470, 395), (600, 395), (860, 395)], sgn * 32.0, M['gld'], 0.6)); p.append(line([(600, 345), (720, 345)], sgn * 33.4, M['gld'], 0.5))
        p += dscrews([(615, 210), (840, 210), (615, 335)], sgn, 34.0, 1.6, M['gld'], 0.9)
    for u in (448, 470, 590, 860, 880): p.append(mat(bevel(cprism('rs', cp(rrect(u - 6, 152, u + 6, 400, 3), 1), 34.6, 2.4), 0.3, 1), M['gld']))
    return J('Receiver', snapdec([q for q in p if q]))

def build_wheel():                        # gold ship's wheel on the left (camera) side, spins as SpinCore
    sgn = -1; y = sgn * 38.0; cu, cv = 552, 272; p = []
    ring = mat(bevel(cprism('rg', cp(circ(cu, cv, 52, 32), 0.0), 3.0, 1.0, y), 0.3, 1), M['gld']); through(ring, circ(cu, cv, 40, 32), ch=0.5, hw=60); p.append(ring)
    p.append(mat(bevel(cprism('hb', cp(circ(cu, cv, 13, 16), 0.0), 4.0, 1.2, y), 0.3, 1), M['gld']))
    for k in range(8):
        a = 2 * math.pi * k / 8; c, s_ = math.cos(a), math.sin(a)
        p.append(line([(cu + 12 * c, cv + 12 * s_), (cu + 66 * c, cv + 66 * s_)], y, M['gld'], 1.6))
        p.append(blob('kn', cu + 70 * c, cv + 70 * s_, y, 3.2, 3.2, 3.2, M['gld'], 10))
    p.append(mat(bevel(cyl('ax', P(cu, cv), 6.0, sgn * 33.0, sgn * 36.0, 'Y', 16), 0.3, 1), M['stl']))
    return join('Wheel', p)

def build_pipes():
    p = [line([(590, 180), (650, 172), (700, 196), (760, 196), (800, 164), (880, 158), (960, 150), (1000, 160)], 24.0, M['gld'], 3.4),
         line([(480, 160), (520, 150), (590, 150), (600, 175)], 24.0, M['gld'], 2.6)]
    for u in (650, 790, 820, 960): p.append(mat(bevel(cyl('pc', P(u, 170 if u < 900 else 152), 5.0, 18.0, 30.0, 'Z', 12), 0.3, 1), M['gld']) if False else blob('pc', u, 176 if u < 900 else 154, 24.0, 6.0, 5.0, 6.0, M['gld'], 12))
    p.append(mat(bevel(gbox('pb', X(1000), X(560), 18.0, 22.0, Z(165), Z(150)), 0.4, 1), M['stl']))
    return J('Pipes', p)

def build_stock():
    p = [mat(oloft('Stock', [(X(u), Z(vt), Z(vb), hw, 11.0, 9.0) for u, vt, vb, hw in [(856, 160, 330, 30.0), (900, 150, 340, 28.0), (1060, 150, 340, 24.0), (1080, 150, 340, 23.0)]], crown=0.55, sh=0.4), M['blk'])]
    p.append(mat(bevel(cprism('lw', cp([(790, 325), (1060, 325), (1060, 445), (860, 445), (790, 420)], 10), 26.0, 10.0), 0.5, 1), M['stl']))
    through(p[-1], rrect(940, 395, 980, 445, 14), ch=0.8, hw=60)
    p.append(mat(bevel(cprism('bp', cp([(1050, 140), (1118, 148), (1118, 440), (1050, 440)], 10), 27.0, 10.0), 0.5, 1), M['gld']))
    p.append(mat(bevel(cprism('bk', cp(rrect(895, 150, 950, 315, 6), 1.5), 31.0, 2.0), 0.3, 1), M['blk']))
    for u in (980, 1020): p.append(mat(bevel(cprism('sb', cp(rrect(u - 5, 152, u + 5, 338, 3), 1), 27.0, 2.2), 0.3, 1), M['gld']))
    for sgn in (1, -1):
        p.append(PL(rrect(860, 345, 1050, 440, 8), sgn, 26.0, M['sky'], 1.0, 0.4))
        for k in range(14):
            r = random.Random(k * 7 + (sgn > 0)); GP.append(blob('st', r.uniform(870, 1040), r.uniform(355, 430), sgn * 27.3, 1.2, 0.4, 1.2, M['gem'], 6))
        p.append(line([(860, 345), (1050, 345), (1050, 440), (860, 440), (860, 345)], sgn * 27.0, M['gld'], 0.8))
        p += [spiral(1085, 220, 16, 1.5, sgn, sgn * 30.0, M['scl'], 0.6, 1), spiral(1085, 330, 16, 1.5, sgn, sgn * 30.0, M['scl'], 0.6, -1)]
        p.append(PL(rrect(900, 210, 945, 260, 6), sgn, 31.5, M['gld'], 1.2, 0.4)); p.append(PL(rrect(908, 218, 937, 252, 4), sgn, 32.8, M['blk'], 0.6, 0.2))
        p.append(line([(1010, 200), (1040, 240), (1030, 290)], sgn * 30.0, M['gld'], 1.4))
    return J('Stock', snapdec([q for q in p if q]))

def build_optic():                        # faceted holo housing on a gold mount
    p = [mat(bevel(cprism('Optic', cp([(360, 42), (410, 8), (480, 10), (540, 30), (560, 80), (560, 120), (360, 130)], 6), 22.0, 8.0), 0.5, 1), M['blk'])]
    through(p[0], rrect(380, 40, 540, 110, 12), ch=1.0, hw=60)
    GL.append(mat(gbox('gl', X(540), X(380), -1.0, 1.0, Z(110), Z(40)), M['lens']))
    p.append(mat(bevel(cprism('hood', cp([(530, 26), (560, 30), (575, 80), (575, 125), (556, 125), (552, 82)], 3), 23.0, 3.0), 0.4, 1), M['gld']))
    p.append(mat(bevel(cprism('mnt', cp([(380, 130), (560, 130), (560, 158), (380, 158)], 3), 16.0, 3.0), 0.4, 1), M['stl']))
    for u in (420, 520): p.append(mat(bevel(cprism('cl', cp(rrect(u - 14, 115, u + 14, 160, 3), 1), 19.0, 2.0), 0.3, 1), M['gld']))
    for sgn in (1, -1): p.append(line([(395, 50), (450, 60), (420, 100), (395, 50)], sgn * 22.0, M['gld'], 0.5))
    return J('Optic', snapdec([q for q in p if q]))

TRG = [(588, 352), (600, 352), (602, 392), (590, 408), (584, 400), (592, 384)]
def build_frame():
    p = [mat(bevel(cprism('Frame', cp([(540, 340), (700, 340), (700, 420), (540, 420)], 6), 24.0, 6.0), 0.5, 1), M['stl'])]
    g = mat(bevel(cprism('gd', cp([(548, 400), (640, 400), (640, 432), (575, 440), (548, 420)], 6), 12.0, 3.0), 0.4, 1), M['gld'])
    through(g, rrect(565, 405, 632, 430, 8), ch=0.6, hw=20); p.append(g)
    return J('Frame', p)

GRIP = [(560, 415), (690, 415), (690, 450), (682, 620), (570, 620), (556, 470)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 12), 24.0, 10.0), 0.6, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(PL([(625, 440), (684, 440), (676, 600), (626, 600)], sgn, 26.0, M['scl'], 1.2, 0.5))
        for (cu, cv, f) in ((650, 480, 1), (655, 550, -1)): p.append(spiral(cu, cv, 16, 1.4, sgn, sgn * 27.2, M['gld'], 0.5, f))
        p += dscrews([(640, 450), (640, 590)], sgn, 27.2, 1.4, M['gld'], 0.8)
    p.append(mat(bevel(cprism('gc', cp([(560, 600), (690, 600), (690, 630), (560, 630)], 3), 27.0, 3.0), 0.4, 1), M['stl']))
    return J('Grip', snapdec([q for q in p if q]))

def build_mag():
    p = [mat(bevel(cprism('Magazine', cp([(574, 625), (676, 625), (670, 745), (580, 745)], 4), 20.0, 5.0), 0.4, 1), M['stl'])]
    p.append(mat(bevel(cprism('mb', cp([(568, 740), (680, 740), (680, 760), (568, 760)], 3), 23.0, 3.0), 0.4, 1), M['stl']))
    for sgn in (1, -1):
        p.append(line([(590, 640), (625, 690), (660, 640)], sgn * 20.0, M['gld'], 0.9)); p.append(line([(625, 690), (625, 735)], sgn * 20.0, M['gld'], 0.9))
        p += dscrews([(610, 720), (640, 720)], sgn, 20.0, 1.3, M['gld'], 0.8)
    return J('Magazine', snapdec([q for q in p if q]))

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Handguard'] = build_handguard(); O['Fore'] = build_fore(); O['Receiver'] = build_receiver()
    O['Wheel'] = build_wheel(); O['Pipes'] = build_pipes(); O['Stock'] = build_stock(); O['Optic'] = build_optic()
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Magazine'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(470, 120, 560, 146, 4), 1), 10.0, 2.0), 0.3, 1), M['gld'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values(): o.data.transform(Matrix.Scale(1.1, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(592, 356), 'RecoilBolt': P3(515, 133), 'Magazine': P3(625, 625)})

run(build_all, 'plt')
