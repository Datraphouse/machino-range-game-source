# MEGA DEATH - Mythic void-stream bullpup projector (showcase kit). Ref: Mythic Grade/Mega Death.jpg (3/4 side, grid
# refs/myth/mgd_grid.png, crop 140,120, 0.90 mm/px, bore V 190, muzzle left). Parts: faceted nose block; long black housing with
# diagonal slat side panels + gold filigree corners + top rail with void line; caged coil section (7 rib frames over a glowing void
# core = SpinCore); rear receiver block w/ display slot, vent grid, gold emblem rings, constellation engraving, own 'MEGA DEATH' text;
# glass rear U-tube; big glass capsule under the barrel w/ bright U filament (runtime lightning, TUBEDEF); dark sleeve w/ own text;
# under rail w/ gold scroll band; connector block + 3 cables; angled engraved fore block; trigger frame; gold-inlaid grip; carbon mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'mgd', 'assets_leg_mgd', 'mgd.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 190, 0.9
C0 = (-0.50, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.68, 0.36, 0.02), (-0.68, 0, -0.03)), 'zfront': ((-0.2, 0.40, 0.0), (-0.25, 0, -0.06)), 'zrear': ((-0.92, 0.36, 0.0), (-0.92, 0, -0.04))}
GROUPS = {'upper': ['Body', 'Receiver', 'Optic', 'OpticGlass', 'GlowVents', 'GlowLens', 'SpinCore', 'GlassTubes', 'GlowArcTubes'], 'lower': ['Muzzle', 'Frame', 'Sleeve', 'Trigger', 'Magazine'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9291)

def materials():
    base_materials()
    M['blk'] = wornH('mgd_blk', '#16171b', '#202228', metal=0.7, rough=0.32, wear='#6a6c74', edge=1.4, scratch=0.8, dirt=0.5, seed=93611)
    M['slv'] = wornH('mgd_stl', '#3a3c42', '#2c2e34', metal=1.0, rough=0.30, wear='#a8acb4', edge=1.6, scratch=1.0, dirt=0.5, seed=93612)
    M['gld'] = wornH('mgd_gld', '#c89a48', '#a07a30', metal=1.0, rough=0.24, wear='#f0d898', edge=1.4, scratch=0.6, dirt=0.5, seed=93613)
    M['tar'] = wornH('mgd_cf', '#121316', '#24262c', metal=0.35, rough=0.36, wear='#50545c', edge=0.8, scratch=0.3, dirt=0.3, seed=93614)
    M['rb'] = wornH('mgd_rb', '#0c0c0e', '#18181a', metal=0.0, rough=0.7, wear='#3a3a40', edge=0.6, scratch=0.3, dirt=0.5, seed=93615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']; M['eng'] = M['gld']; M['brz'] = M['gld']; M['wd'] = M['blk']; M['lth'] = M['rb']; M['red'] = M['gld']
    energy('lens', '#b060ff', 3.0); energy('vg', '#9a3cff', 3.0); energy('cy', '#c890ff', 0.6); energy('tp', '#e8c8ff', 4.0); energy('gem', '#b060ff', 1.4); energy('amy', '#9a3cff', 2.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['vg'],) else keep).append(o)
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

def slats(u0, u1, v0, v1, sgn, y, m, pitch=15, w=8, slant=40):
    out = []; u = u0
    while u + w + slant < u1:
        out.append(mat(bevel(cprism('sl', [(X(u + slant), Z(v0)), (X(u + slant + w), Z(v0)), (X(u + w), Z(v1)), (X(u), Z(v1))], 1.8, 0.7, sgn * y), 0.2, 1), m)); u += pitch
    return out

def build_muzzle():
    p = [mat(bevel(cprism('Muzzle', cp([(4, 140), (36, 118), (40, 118), (40, 262), (36, 262), (6, 252)], 4), 20.0, 8.0), 0.6, 1), M['slv'])]
    pocket(p[0], rrect(8, 160, 30, 230, 8), 26.0, 4.0, (1, -1), 1.0)
    b = mat(bevel(plathe('bo', [(X(0), 0), (X(0), 16.0), (X(12), 16.0), (X(12), 0)], 18, Z(186), 0.0), 0.3, 1), M['rb']); p.append(b)
    GP.append(mat(bevel(plathe('bl', [(X(-1), 15.0), (X(-1), 19.0), (X(3), 19.0), (X(3), 15.0)], 18, Z(186), 0.0), 0.2, 1), M['vg']))
    for sgn in (1, -1): p += dscrews([(22, 138), (22, 240)], sgn, 19.6, 2.2, M['gld'], 1.0)
    return J('Muzzle', p)

def build_body():
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 40.0, 30.0) for u, vt, vb, hw in [(34, 124, 262, 22.0), (140, 120, 262, 30.0), (260, 118, 262, 36.0), (420, 114, 262, 40.0), (642, 110, 262, 44.0)]], crown=0.55, sh=0.45), M['blk'])]
    p.append(mat(bevel(cprism('rl', cp(rrect(20, 100, 1136, 116, 3), 1), 22.0, 5.0), 0.4, 1), M['slv']))
    for sgn in (1, -1):
        GP.append(mat(bevel(cprism('vl', cp(rrect(40, 104, 1120, 110, 2), 0.2), 1.0, 0.2, sgn * 22.2), 0.1, 1), M['vg']))
        for (s0, s1, yy) in ((50, 170, 24.0), (174, 300, 31.5), (304, 450, 36.0), (454, 620, 40.5)):
            p.append(PL(rrect(s0, 136, s1, 246, 5), sgn, yy, M['tar'], 1.6, 0.6))
            p += slats(s0 + 6, s1 - 4, 142, 240, sgn, yy + 1.4, M['blk'])
            p.append(line([(s0 - 3, 132), (s1 + 3, 132), (s1 + 3, 250), (s0 - 3, 250), (s0 - 3, 132)], sgn * (yy + 2.2), M['gld'], 0.6))
        for (cu, cv, f, yy) in ((62, 146, 1, 26.2), (62, 236, -1, 26.2), (608, 146, 1, 42.7), (608, 236, -1, 42.7)): p.append(spiral(cu, cv, 9, 1.4, sgn, sgn * yy, M['gld'], 0.5, f)); p.append(line([(cu - 10, cv - f * 4), (cu + (40 if cu < 300 else -40), cv - f * 4)], sgn * yy, M['gld'], 0.45))
    for (u0, u1, t, dv) in ((60, 600, 30.0, 0), (90, 560, 22.0, 4), (130, 520, 13.0, 8)): p.append(mat(bevel(cprism('tp', cp(rrect(u0, 112 - dv, u1, 122, 3), 1), t, 3.0), 0.4, 1), M['blk']))
    return J('Body', snapdec([q for q in p if q]))

def build_cage():                         # 7 rib frames + top/bottom bars around the glowing core
    p = []
    for k in range(7):
        u = 648 + k * 33; r = mat(bevel(cprism('rb', cp(rrect(u, 98 if k % 2 else 104, u + 16, 218, 3), 1), 54.0 if k % 2 else 49.0, 10.0), 0.4, 1), M['blk'])
        rh = 54.0 if k % 2 else 49.0
        pocket(r, rrect(u + 3, 126, u + 13, 196, 2), rh, 3.0, (1, -1), 0.4); p.append(r)
        for sgn in (1, -1): p.append(mat(bevel(cprism('rt', cp(rrect(u + 3, 108 if k % 2 else 112, u + 13, 120, 1), 0.3), 1.2, 0.3, sgn * (rh + 0.6)), 0.1, 1), M['gld']))
    for (v0, v1, hw) in ((104, 118, 44.0), (204, 220, 44.0), (154, 166, 47.0)): p.append(mat(bevel(cprism('cb', cp(rrect(640, v0, 884, v1, 3), 1), hw, 4.0), 0.4, 1), M['slv']))
    return p

def build_receiver():
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 40.0, 30.0) for u, vt, vb, hw in [(880, 86, 282, 46.0), (1000, 84, 278, 50.0), (1136, 98, 252, 32.0)]], crown=0.55, sh=0.45), M['blk'])]
    through(p[0], rrect(1046, 118, 1130, 212, 26), ch=1.0, hw=80)
    p.append(mat(bevel(cprism('ds', cp(rrect(900, 88, 992, 108, 3), 1), 30.0, 3.0), 0.4, 1), M['slv']))
    GP.append(mat(bevel(cprism('dw', cp(rrect(908, 92, 940, 104, 2), 0.3), 30.6, 0.4), 0.1, 1), M['vg']))
    for sgn in (1, -1):
        p.append(PL(rrect(992, 108, 1046, 172, 4), sgn, 48.0, M['slv'], 1.6, 0.5))
        for i in range(4):
            for j in range(3): pocket(p[-1], rrect(998 + i * 12, 116 + j * 18, 1006 + i * 12, 128 + j * 18, 1), 50.0, 1.4, (sgn,), 0.2)
        p.append(PL(rrect(888, 116, 988, 272, 5), sgn, 48.0, M['tar'], 1.4, 0.5))
        p += stars((896, 124, 980, 264), sgn, sgn * 49.6, 3201 + (sgn > 0), 12)
        for r in (16, 11, 6): p.append(ring(1008, 196, r, sgn * 49.0, M['gld'], 0.7))
        p.append(mat(textw('MEGA DEATH', 56.0, 1095, Z(234), sgn, lambda x, z: 48.4, 0.2), M['gld']))
        p.append(mat(textw('NULL ARMORY', 48.0, 1095, Z(248), sgn, lambda x, z: 48.2, 0.15), M['gld']))
        p += dscrews([(892, 112), (1040, 112), (892, 276), (1040, 272)], sgn, 47.8, 2.2, M['gld'], 1.0)
        for (v0, v1) in ((114, 122), (208, 216)): p.append(mat(bevel(cprism('ul', cp(rrect(1040, v0, 1060, v1, 2), 0.4), 30.0, 1.0, 0.0), 0.2, 1), M['gld']))
    for (u0, u1, t, dv) in ((900, 1120, 36.0, 0), (920, 1090, 26.0, 5), (950, 1060, 15.0, 10)): p.append(mat(bevel(cprism('tr', cp(rrect(u0, 86 - dv, u1, 98, 3), 1), t, 4.0), 0.4, 1), M['blk']))
    for sgn in (1, -1): p.append(PL(rrect(1060, 222, 1130, 256, 4), sgn, 45.0, M['slv'], 3.0, 1.0))
    return J('Receiver', snapdec([q for q in p if q]))

TUBE_OBJS = {}
def build_tubes():                        # under-barrel glass capsule + bright U filament, rear glass U-tube
    glass, arcs, p = [], [], []
    cap = [(V3(600, 298, 0)), V3(80, 298, 0)]
    glass.append(mat(tube_path('GlassTube', cap, 34.0, M['cy'], 24), M['cy']))
    glass.append(blob('GlassTube', 80, 298, 0.0, 34.0, 34.0, 34.0, M['cy'], 20))
    U = [(560, 284), (200, 284), (70, 286), (52, 298), (70, 310), (200, 312), (420, 312)]
    arcs.append(mat(tube_path('GlowArcT', tpts([(u, v, 0.0) for u, v in U], 48), 3.2, M['tp'], 8), M['tp']))
    RU = [(1050, 132), (1100, 132), (1124, 150), (1124, 196), (1100, 204), (1050, 204)]
    glass.append(mat(tube_path('GlassTube', tpts([(u, v, 0.0) for u, v in RU], 40), 16.0, M['cy'], 16), M['cy']))
    arcs.append(mat(tube_path('GlowArcT', tpts([(u, v, 0.0) for u, v in RU], 40), 2.6, M['tp'], 6), M['tp']))
    for (u, v, r) in ((1046, 132, 18.0), (1046, 204, 18.0)): p.append(mat(bevel(plathe('sk', [(X(u - 8), r - 1), (X(u - 8), r + 3), (X(u + 6), r + 3), (X(u + 6), r - 1)], 18, Z(v), 0.0), 0.3, 1), M['gld']))
    p.append(mat(bevel(plathe('cl', [(X(596), 33.0), (X(596), 39.0), (X(612), 39.0), (X(612), 33.0)], 24, Z(298), 0.0), 0.3, 1), M['gld']))
    for o in glass[:2] + arcs[:1]: o.data.transform(Matrix.Translation((0, 0, Z(298))) @ Matrix.Scale(0.78, 4, (0, 1, 0)) @ Matrix.Translation((0, 0, -Z(298))))
    TUBE_OBJS['GlassTubes'] = join('GlassTubes', glass); TUBE_OBJS['GlowArcTubes'] = join('GlowArcTubes', arcs)
    return p

def build_sleeve():
    p = [mat(oloft('Sleeve', [(X(u), Z(vt), Z(vb), hw, 16.0, 16.0) for u, vt, vb, hw in [(288, 284, 334, 30.0), (460, 282, 336, 36.0), (640, 280, 334, 34.0)]], crown=0.7, sh=0.4), M['blk'])]
    for sgn in (1, -1):
        p.append(PL(rrect(310, 292, 610, 326, 4), sgn, 34.0, M['tar'], 1.2, 0.4))
        p.append(mat(textw('NULL-STREAM PROJECTOR', 150.0, 460, Z(306), sgn, lambda x, z: 35.4, 0.15), M['gld']))
        p.append(mat(textw('MD-6 VOID CAPSULE', 110.0, 460, Z(318), sgn, lambda x, z: 35.4, 0.15), M['gld']))
        p.append(line([(300, 288), (620, 288)], sgn * 35.4, M['gld'], 0.5)); p.append(line([(300, 330), (620, 330)], sgn * 35.4, M['gld'], 0.5))
    for (u0, u1, hw) in ((286, 300, 33.0), (446, 460, 39.0), (626, 642, 37.0)): p.append(mat(bevel(cprism('sc', cp(rrect(u0, 283, u1, 337, 4), 1), hw, 5.0), 0.4, 1), M['slv']))
    return J('Sleeve', snapdec([q for q in p if q]))

def build_frame():                        # under rail, connector block, cables, fore block, trigger frame
    p = [mat(oloft('Frame', [(X(u), Z(vt), Z(vb), hw, 8.0, 8.0) for u, vt, vb, hw in [(560, 250, 290, 37.0), (900, 250, 290, 37.0)]], crown=0.8, sh=0.4), M['slv'])]
    m = mat(bevel(cprism('cn', cp(rrect(600, 206, 742, 258, 6), 1.5), 41.0, 6.0), 0.5, 1), M['blk']); p.append(m)
    for sgn in (1, -1):
        p.append(line([(606, 262), (890, 262)], sgn * 37.3, M['gld'], 0.5)); p.append(line([(606, 282), (890, 282)], sgn * 37.3, M['gld'], 0.5))
        for k in range(9): p.append(spiral(620 + k * 32, 272, 6, 1.2, sgn, sgn * 37.3, M['gld'], 0.45, 1 if k % 2 else -1))
        p.append(PL(rrect(640, 216, 730, 248, 3), sgn, 41.0, M['slv'], 1.0, 0.3))
        for k in range(3): p.append(line([(648, 222 + k * 9), (722, 222 + k * 9)], sgn * 42.4, M['gld'], 0.4))
        for k, yy in enumerate((26.0, 32.0, 38.0)): p.append(mat(tube_path('cb', [V3(742, 206 + k * 4, sgn * yy), V3(860, 204 + k * 4, sgn * yy), V3(982, 210 + k * 4, sgn * yy)], 3.0, M['rb'], 8), M['rb']))
    fb = mat(bevel(cprism('fb', cp([(560, 334), (640, 334), (644, 290), (690, 290), (690, 352), (650, 372), (584, 372)], 4), 30.0, 9.0), 0.5, 1), M['blk']); p.append(fb)
    for sgn in (1, -1):
        p.append(PL([(574, 340), (680, 340), (680, 350), (646, 366), (592, 366)], sgn, 30.0, M['tar'], 1.0, 0.3))
        p += stars((592, 342, 670, 362), sgn, sgn * 31.6, 3311 + (sgn > 0), 6)
    tg = mat(bevel(cprism('tg', cp([(688, 286), (812, 286), (800, 344), (688, 344)], 4), 14.0, 4.0), 0.4, 1), M['slv'])
    through(tg, rrect(700, 296, 790, 334, 8), ch=0.8, hw=30); p.append(tg)
    return J('Frame', snapdec([q for q in p if q]))

GRIP = [(772, 286), (852, 286), (862, 330), (848, 468), (812, 480), (786, 462), (802, 340)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 28.0, 10.0), 0.6, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(PL([(808, 300), (846, 300), (852, 332), (840, 456), (816, 464)], sgn, 28.0, M['tar'], 1.4, 0.5))
        p.append(line([(800, 296), (856, 296), (860, 332), (846, 466), (812, 476)], sgn * 29.8, M['gld'], 0.6))
        p.append(spiral(830, 400, 8, 1.4, sgn, sgn * 30.0, M['gld'], 0.5, 1))
        for k in range(4): p.append(mat(bevel(cprism('fg', cp(rrect(790 + k * 3, 360 + k * 26, 804 + k * 3, 368 + k * 26, 3), 0.3), 2.0, 0.6, sgn * 27.0), 0.2, 1), M['rb']))
    return J('Grip', snapdec([q for q in p if q]))

def build_stock():                        # strut between grip and mag well
    p = [mat(bevel(cprism('Stock', cp([(852, 288), (884, 288), (874, 470), (856, 470)], 3), 18.0, 4.0), 0.4, 1), M['slv'])]
    for sgn in (1, -1): p += dscrews([(866, 300), (864, 456)], sgn, 18.0, 2.0, M['gld'], 1.0)
    return J('Stock', p)

def build_optic():                        # holo: body, glass pane front, mount to rail
    p = [mat(bevel(cprism('Optic', cp([(690, 22), (816, 18), (822, 30), (822, 66), (810, 72), (690, 72)], 4), 18.0, 5.0), 0.5, 1), M['blk'])]
    pocket(p[0], rrect(704, 30, 800, 60, 4), 20.0, 2.0, (1, -1), 0.6)
    p.append(mat(bevel(cprism('of', cp([(628, 10), (692, 14), (692, 76), (636, 72)], 2), 22.0, 2.0), 0.3, 1), M['slv']))
    through(p[-1], rrect(636, 18, 686, 68, 3), ch=0.4, hw=40)
    p.append(mat(bevel(cprism('mp', cp(rrect(692, 88, 810, 102, 3), 1), 14.0, 3.0), 0.3, 1), M['slv']))
    for u in (712, 790): p.append(mat(bevel(cprism('mt', cp([(u - 12, 72), (u + 12, 72), (u + 16, 100), (u - 16, 100)], 1), 16.0, 3.0), 0.3, 1), M['slv']))
    for sgn in (1, -1): p += dscrews([(712, 86), (790, 86)], sgn, 16.0, 2.0, M['gld'], 1.0); p.append(mat(textw('VX-2', 30.0, 760, Z(45), sgn, lambda x, z: 18.2, 0.15), M['gld']))
    gl = mat(bevel(cprism('OpticGlass', cp(rrect(633, 15, 689, 71, 3), 0.4), 12.0, 0.5), 0.1, 1), M['cy'])
    return J('Optic', p), gl

TRG = [(732, 290), (742, 290), (746, 322), (736, 330), (732, 326), (736, 316)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = J('Body', [build_body()] + build_cage()); O['Receiver'] = J('Receiver', [build_receiver()] + build_tubes())
    O['Sleeve'] = build_sleeve(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Optic'], O['OpticGlass'] = build_optic()
    mg = mat(bevel(cprism('Magazine', cp([(876, 282), (1004, 282), (990, 470), (988, 488), (870, 488), (880, 470)], 6), 30.0, 8.0), 0.5, 1), M['tar'])
    O['Magazine'] = J('Magazine', [mg, mat(bevel(cprism('bp', cp(rrect(866, 484, 996, 500, 4), 1), 33.0, 4.0), 0.4, 1), M['slv'])] +
                      [mat(bevel(cprism('mr', cp(rrect(890, 300 + k * 34, 980, 304 + k * 34, 1), 0.3), 31.4, 0.6), 0.1, 1), M['slv']) for k in range(5)])
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 5.0, 1.2), 0.2, 1), M['gld'])
    O['SpinCore'] = mat(bevel(plathe('SpinCore', [(X(646), 0), (X(646), 34.0), (X(882), 34.0), (X(882), 0)], 24, Z(160), 0.0), 0.4, 1), M['vg'])
    for u in (700, 764, 828): O['SpinCore'] = J('SpinCore', [O['SpinCore'], mat(bevel(plathe('cb', [(X(u), 0), (X(u), 36.0), (X(u + 10), 36.0), (X(u + 10), 0)], 24, Z(160), 0.0), 0.3, 1), M['slv'])])
    O.update(TUBE_OBJS)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(736, 300), 'SpinCore': P3(764, 160), 'Magazine': P3(936, 300)})

run(build_all, 'mgd')
