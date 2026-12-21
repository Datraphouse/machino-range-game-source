# PORTABLE BLACK LAUNCHER - Mythic void-orb shoulder launcher (showcase kit). Ref: Mythic Grade/Portable Black Launcher.jpg (front 3/4
# perspective only -> drawn in mm, PX0=0 PY0=300 MMPX=1, bore v 300, orb at the front). Parts: engraved iridescent orb (r 160) with
# glowing honeycomb cells top + bottom, gold filigree band + rings, bore ring w/ glowing void core (SpinCore); carbon neck w/ ribs;
# bronze drum w/ carbon wraps + purple glow wires; black rear cone w/ gold ring; bronze pipe cage (carry handle w/ carbon sleeve, top
# rail w/ glow runes, side rails converging on the cone tip); holo sight on a rail block; angled carbon fore-grip + pistol grip.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'pbl', 'assets_leg_pbl', 'pbl.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 300, 1.0
C0 = (-0.47, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 1.5, C0[1] + dy * 1.5, C0[2] + dz * 1.5)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.55, 0.6, 0.05), (-0.55, 0, 0.0)), 'zfront': ((-0.17, 0.62, 0.05), (-0.17, 0, 0.0)), 'zrear': ((-0.85, 0.6, 0.05), (-0.85, 0, 0.0))}
GROUPS = {'upper': ['Orb', 'Drum', 'Cone', 'GlowVents', 'GlowLens'], 'lower': ['Frame', 'Grip', 'Fore', 'Trigger', 'RecoilBolt', 'SpinCore', 'Optic'], 'attach': ['Cage', 'Neck']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9291)

def materials():
    base_materials()
    M['orb'] = wornH('pbl_orb', '#1c1624', '#2a1f36', metal=0.85, rough=0.32, wear='#5a4a70', edge=1.6, scratch=0.7, dirt=0.6, seed=97111)
    M['brz'] = wornH('pbl_brz', '#7a5a3a', '#5e4228', metal=1.0, rough=0.35, wear='#c09060', edge=1.8, scratch=0.9, dirt=0.9, pits=0.3, seed=97112)
    M['gld'] = wornH('pbl_gld', '#a8823e', '#8a6a2c', metal=1.0, rough=0.3, wear='#e8c880', edge=1.5, scratch=0.5, dirt=0.8, seed=97113)
    M['blk'] = wornH('pbl_cf', '#161618', '#222226', metal=0.35, rough=0.5, wear='#46464c', edge=1.0, scratch=0.4, dirt=0.5, seed=97114)
    M['grp'] = wornH('pbl_grp', '#18181a', '#26262a', metal=0.1, rough=0.75, wear='#4a4a50', edge=1.0, dirt=0.6, seed=97115)
    M['stl'] = wornH('pbl_stl', '#3a3a40', '#2c2c32', metal=0.9, rough=0.4, wear='#8a8a94', edge=1.6, scratch=0.8, dirt=0.6, seed=97116)
    M['scl'] = M['orb']; M['tar'] = M['blk']; M['slv'] = M['stl']; M['gun'] = M['stl']; M['eng'] = M['gld']; M['rb'] = M['grp']
    energy('lens', '#c070ff', 1.6); energy('vg', '#a040ff', 6.0); energy('cy', '#8a30e0', 2.6); energy('tp', '#e0b0ff', 5.0); energy('gem', '#c070ff', 3.0)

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


def W(u, v, y=0.0): return Vector((X(u), y, Z(v)))
def disc(c, n, r, d, m, seg=10):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=d); o = mk('dc', bm)
    o.data.transform(Matrix.Translation(c) @ Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4()); return mat(o, m)
def pipe(pts, r, m, y=0.0, n=10): return mat(tube_path('pp', [W(u, v, y) for u, v in pts], r, m, n), m)
def arcpts(c, a, b, k=24): return [c + (b - c) * 0 for _ in range(0)]
OC, OR = 170.0, 160.0
def odir(th, ph): return Vector((math.cos(th), math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph)))
def ocen(): return W(OC, 300)

def build_orb():
    t0 = math.asin(44.0 / OR); p = [mat(bevel(plathe('Orb', [(X(OC - OR * math.cos(t)), OR * math.sin(t)) for t in [t0 + (math.pi - t0) * k / 28 for k in range(29)]], 40, Z(300)), 0.3, 1), M['orb'])]
    p.append(mat(bevel(plathe('br', [(X(-4), 40.0), (X(-4), 66.0), (X(8), 70.0), (X(30), 72.0), (X(30), 40.0)], 40, Z(300)), 0.6, 1), M['blk']))
    p.append(mat(plathe('bi', [(X(-4), 40.0), (X(-4), 46.0), (X(84), 46.0), (X(84), 40.0), (X(-4), 40.0)], 32, Z(300)), M['blk']))
    p.append(mat(plathe('bf', [(X(76), 0), (X(76), 44.0), (X(84), 44.0), (X(84), 0)], 32, Z(300)), M['blk']))
    for k in range(4): GP.append(mat(plathe('bgl', [(X(16 + k * 14), 37.5), (X(16 + k * 14), 40.5), (X(20 + k * 14), 40.5), (X(20 + k * 14), 37.5)], 32, Z(300)), M['cy']))
    for k in range(3): p.append(mat(bevel(plathe('bg', [(X(2 + k * 9), 66.0), (X(2 + k * 9), 73.0), (X(6 + k * 9), 73.0), (X(6 + k * 9), 66.0)], 40, Z(300)), 0.2, 1), M['gld']))
    c0 = ocen(); band = 0.36
    for th_d, cnt in ((36, 10), (48, 14), (60, 17), (72, 19), (84, 20)):
        th = math.radians(th_d)
        for k in range(cnt):
            ph = 2 * math.pi * (k + 0.5 * (th_d // 12 % 2)) / cnt
            if abs(math.sin(ph)) < band: continue
            d = odir(th, ph); rr = OR * 0.115 * (0.8 + 0.2 * math.sin(th))
            p.append(disc(c0 + d * (OR - 1.0), d, rr, 5.0, M['blk'], 10))
            GP.append(disc(c0 + d * (OR + 1.6), d, rr * 0.78, 1.4, M['cy'], 10))
            GP.append(disc(c0 + d * (OR + 2.4), d, rr * 0.3, 0.8, M['tp'], 8))
    for sp in (band, -band):                                     # gold filigree band edges + scroll ticks
        for side in (1, -1):
            ph0 = math.asin(sp) if side > 0 else math.pi - math.asin(sp)
            pts = [c0 + odir(math.radians(t), ph0) * (OR + 0.6) for t in range(26, 92, 3)]
            p.append(mat(tube_path('fl', pts, 1.3, M['gld'], 6), M['gld']))
            for t0 in (40, 58, 76):
                q = [c0 + odir(math.radians(t0 + 6 * math.sin(a)), ph0 - (sp / abs(sp)) * (0.05 + 0.14 * a / 3)) * (OR + 0.6) for a in [i * 0.3 for i in range(11)]]
                p.append(mat(tube_path('sc', q, 0.9, M['gld'], 6), M['gld']))
    for t_d in (26, 90):
        th = math.radians(t_d); p.append(mat(tube_path('rg', [c0 + odir(th, 2 * math.pi * i / 48) * (OR + 0.8) for i in range(49)], 1.6, M['gld'], 6), M['gld']))
    for side in (1, -1):                                         # star + arrow motif in the band
        cc = c0 + odir(math.radians(60), 0 if side > 0 else math.pi) * (OR + 0.6)
        for a in range(4):
            v = Vector((math.cos(a * math.pi / 4) * 14, 0, math.sin(a * math.pi / 4) * 14)); p.append(mat(tube_path('st', [cc - v, cc + v], 0.9, M['gld'], 6), M['gld']))
        p.append(mat(tube_path('ar', [c0 + odir(math.radians(t), 0 if side > 0 else math.pi) * (OR + 0.6) for t in range(30, 52, 2)], 1.0, M['gld'], 6), M['gld']))
    for side in (1, -1):                                         # side switch plate at the orb's rear
        p.append(mat(bevel(cprism('sw', cp(rrect(282, 250, 300, 360, 4), 2), 150.0, 6.0), 0.5, 1), M['stl']) if side > 0 else None)
        for v in (270, 300, 330): p.append(mat(bevel(cyl('kb', P(291, v), 6.0, *sorted((side * 140.0, side * 156.0)), 'Y', 12), 0.3, 1), M['blk']))
    for side in (1, -1):                                         # layered side medallion on the orb band
        n = Vector((0, side, 0)); c = ocen()
        for (r, off, m) in ((46.0, OR - 4.0, M['stl']), (34.0, OR + 1.5, M['gld']), (22.0, OR + 5.0, M['orb']), (10.0, OR + 8.0, M['gld'])):
            p.append(disc(c + n * off, n, r, 6.0, m, 20))
    return J('Orb', [q for q in p if q])

def build_neck():
    p = [mat(bevel(plathe('Neck', [(X(290), 0), (X(290), 74.0), (X(390), 74.0), (X(390), 0)], 32, Z(300)), 0.5, 1), M['blk'])]
    for k in range(7): p.append(mat(bevel(plathe('nr', [(X(300 + k * 13), 73.0), (X(300 + k * 13), 79.0), (X(308 + k * 13), 79.0), (X(308 + k * 13), 73.0)], 32, Z(300)), 0.4, 1), M['grp']))
    for y in (1, -1): p.append(pipe([(290, 260), (330, 250), (380, 262)], 7.0, M['blk'], y * 78.0))
    p.append(mat(bevel(gbox('npl', X(384), X(296), -44.0, 44.0, Z(232), Z(224)), 1.0, 1), M['brz']))
    return J('Neck', p)

def build_drum():
    R = 118.0
    p = [mat(bevel(plathe('Drum', [(X(380), 0), (X(380), R - 6), (X(392), R), (X(690), R), (X(704), R - 6), (X(704), 0)], 40, Z(300)), 0.6, 1), M['brz'])]
    for (a, b) in ((400, 432), (448, 470), (600, 618)): p.append(mat(bevel(plathe('cw', [(X(a), R - 1), (X(a), R + 6), (X(b), R + 6), (X(b), R - 1)], 40, Z(300)), 0.6, 1), M['blk']))
    for u in (520, 660): p.append(mat(bevel(plathe('rr', [(X(u - 4), R - 1), (X(u - 4), R + 2.5), (X(u + 4), R + 2.5), (X(u + 4), R - 1)], 40, Z(300)), 0.3, 1), M['gld']))
    for y in (1, -1):
        GP.append(pipe([(480, 230), (530, 250), (560, 300), (620, 320), (680, 280)], 2.2, M['vg'], y * (R + 1.5)))
        GP.append(pipe([(500, 350), (560, 330), (640, 350)], 1.8, M['vg'], y * (R + 1.5)))
        for (u, v) in ((560, 300), (560, 340)): p.append(blob('kn', u, v, y * (R + 1.0), 9.0, 4.0, 6.0, M['blk'], 10))
    for y in (1, -1):                                           # stepped side armour stack: 6 proud levels, each a visible ring
        for k in range(6):
            a0, b0, v0, v1 = 404 + k * 12, 696 - k * 12, 236 + k * 11, 364 - k * 11
            p.append(mat(bevel(cprism('sa', cp(rrect(a0, v0, b0, v1, 8), 3), 2.5, 1.0, y * (108.0 + k * 4.5)), 0.3, 1), (M['brz'], M['blk'], M['brz'], M['gld'], M['blk'], M['brz'])[k]))
        p += dscrews([(412, 244), (688, 244), (412, 356), (688, 356)], y, 111.0, 2.6, M['gld'], 1.2)
    for k in range(9):                                          # stepped top armour spine: 9 levels under the sight
        a0, b0, hw = 404 + k * 12, 696 - k * 12, 76.0 - k * 7.0
        p.append(mat(bevel(gbox('tpl', X(b0), X(a0), -hw, hw, Z(188 - k * 5), Z(180 - k * 5)), 1.2, 1), (M['brz'], M['blk'], M['brz'], M['gld'], M['blk'], M['brz'], M['blk'], M['gld'], M['brz'])[k]))
    p.append(mat(bevel(gbox('btp', X(690), X(410), -54.0, 54.0, Z(424), Z(410)), 1.2, 1), M['brz']))
    return J('Drum', snapdec([q for q in p if q]))

def build_cone():
    p = [mat(bevel(plathe('Cone', [(X(700), 0), (X(700), 112.0), (X(880), 46.0), (X(936), 30.0), (X(946), 0)], 36, Z(300)), 0.5, 1), M['blk'])]
    p.append(mat(bevel(plathe('cr', [(X(700), 108.0), (X(700), 121.0), (X(716), 117.0), (X(716), 104.0)], 36, Z(300)), 0.4, 1), M['gld']))
    rc = lambda u: 112.0 - (u - 700) * 66.0 / 180.0
    for k in range(4): u = 740 + k * 40; p.append(mat(bevel(plathe('ck', [(X(u), rc(u) - 3), (X(u), rc(u) + 4), (X(u + 12), rc(u + 12) + 4), (X(u + 12), rc(u + 12) - 3)], 36, Z(300)), 0.3, 1), M['brz']))
    for (u0, u1, v, hw, m) in ((716, 790, 196, 62.0, M['brz']), (790, 850, 214, 48.0, M['blk']), (850, 900, 232, 36.0, M['brz'])):   # stepped cone-top plates
        p.append(mat(bevel(gbox('cpl', X(u1), X(u0), -hw, hw, Z(v + 8), Z(v)), 1.0, 1), m))
        for y in (1, -1): p.append(blob('cps', (u0 + u1) / 2, v - 1, y * (hw - 8), 3.0, 3.0, 2.0, M['gld'], 8))
    return J('Cone', p)

def build_cage():                         # bronze pipe cage + carry handle
    r = 8.0; p = []
    p.append(pipe([(330, 210), (330, 150), (340, 128), (360, 120), (500, 120), (520, 128), (528, 150), (528, 182)], r, M['brz']))
    p.append(mat(bevel(plathe('hs', [(X(360), 0), (X(360), 13.0), (X(470), 13.0), (X(470), 0)], 20, Z(120)), 0.5, 1), M['grp']))
    for k in range(9): p.append(mat(bevel(plathe('hk', [(X(364 + k * 12), 12.5), (X(364 + k * 12), 14.5), (X(370 + k * 12), 14.5), (X(370 + k * 12), 12.5)], 20, Z(120)), 0.2, 1), M['blk']))
    p.append(pipe([(528, 168), (620, 168), (720, 172), (840, 210), (920, 270), (940, 300)], r, M['brz']))
    for y in (1, -1):
        p.append(mat(tube_path('sr', [W(340, 300, y * 132.0), W(400, 306, y * 132.0), W(700, 306, y * 132.0), W(800, 304, y * 120.0), W(870, 302, y * 80.0), W(920, 300, y * 40.0), W(938, 300, y * 26.0)], r, M['brz'], 10), M['brz']))
        p.append(pipe([(400, 306), (400, 300)], r, M['brz'], y * 124.0))
        for u in (420, 700): p.append(mat(bevel(cyl('cs', P(u, 306), 7.0, *sorted((y * 112.0, y * 140.0)), 'Y', 12), 0.3, 1), M['brz']))
        for k in range(4): GP.append(mat(bevel(gbox('rn', X(580 + k * 26), X(570 + k * 26), *sorted((y * 139.0, y * 141.0)), Z(312), Z(300)), 0.2, 1), M['vg']))
        for (a, b) in ((470, 520), (760, 820)): p.append(mat(tube_path('wr', [W(a, 306, y * 132.0), W(b, 306, y * 132.0)], 11.0, M['grp'], 10), M['grp']))
    for k in range(6): GP.append(mat(bevel(gbox('rt', X(640 + k * 26), X(630 + k * 26), -2.0, 2.0, Z(176), Z(162)), 0.2, 1), M['vg']))
    p.append(pipe([(330, 210), (330, 186)], r, M['brz']))
    return J('Cage', [q for q in p if q])

def build_optic():
    p = [mat(bevel(cprism('Optic', cp(rrect(500, 150, 610, 184, 4), 3), 26.0, 5.0), 0.5, 1), M['blk'])]
    p.append(mat(bevel(cprism('ob', cp(rrect(512, 118, 540, 152, 3), 2), 16.0, 3.0), 0.4, 1), M['stl']))
    fr = mat(bevel(cprism('of', cp(rrect(506, 70, 546, 122, 4), 1), 3.0, 1.0), 0.3, 1), M['brz']); through(fr, rrect(512, 76, 540, 116, 3), ch=0.4, hw=10); p.append(fr)
    GL.append(mat(gbox('og', X(540), X(512), -0.8, 0.8, Z(116), Z(76)), M['lens']))
    p.append(mat(bevel(plathe('oe', [(X(550), 0), (X(550), 20.0), (X(600), 20.0), (X(600), 0)], 20, Z(112)), 0.5, 1), M['blk']))
    GL.append(mat(plathe('oel', [(X(548), 0), (X(548), 15.0), (X(551), 15.0), (X(551), 0)], 20, Z(112)), M['lens']))
    p.append(mat(bevel(cprism('om', cp(rrect(556, 128, 596, 152, 3), 2), 14.0, 3.0), 0.4, 1), M['stl']))
    for y in (1, -1): p.append(mat(bevel(cyl('ok', P(585, 112), 6.0, *sorted((y * 16.0, y * 24.0)), 'Y', 12), 0.3, 1), M['brz']))
    return J('Optic', p)

TRG = [(588, 430), (598, 430), (600, 462), (590, 472), (585, 466), (592, 452)]
def build_frame():
    p = [mat(bevel(cprism('Frame', cp([(560, 400), (690, 400), (690, 432), (560, 432)], 4), 22.0, 6.0), 0.5, 1), M['stl'])]
    p.append(pipe([(560, 432), (566, 480), (640, 486)], 5.0, M['brz'], 0.0))
    p.append(pipe([(430, 412), (430, 460), (500, 470), (640, 470)], 6.0, M['brz'], 30.0)); p.append(pipe([(430, 412), (430, 460), (500, 470), (640, 470)], 6.0, M['brz'], -30.0))
    for k in range(4): GP.append(mat(bevel(cprism('fg', cp(rrect(510 + k * 30, 462, 524 + k * 30, 478, 4), 1), 31.0, 1.0), 0.2, 1), M['vg']))
    p.append(mat(bevel(cprism('fp', cp(rrect(500, 456, 640, 484, 4), 2), 24.0, 4.0), 0.4, 1), M['brz']))
    for k in range(4): through(p[-1], rrect(510 + k * 30, 462, 524 + k * 30, 478, 4), ch=0.3, hw=40)
    return J('Frame', p)

def build_fore():
    p = [mat(bevel(cprism('Fore', cp([(410, 405), (450, 405), (420, 600), (380, 600)], 6), 17.0, 6.0), 0.5, 1), M['grp'])]
    for k in range(8): p.append(mat(bevel(cprism('fk', cp([(408 - k * 4, 430 + k * 20), (448 - k * 4, 430 + k * 20), (447 - k * 4, 434 + k * 20), (407 - k * 4, 434 + k * 20)], 0.3), 17.8, 0.6), 0.1, 1), M['blk']))
    p.append(mat(bevel(cprism('fc', cp([(376, 596), (424, 596), (422, 612), (374, 612)], 2), 19.0, 3.0), 0.4, 1), M['brz']))
    return J('Fore', p)

GRIP = [(620, 428), (680, 428), (726, 590), (686, 600)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 8), 20.0, 7.0), 0.6, 1), M['grp'])]
    for k in range(8): p.append(mat(bevel(cprism('gk', cp([(628 + k * 6, 446 + k * 18), (684 + k * 6, 446 + k * 18), (685 + k * 6, 450 + k * 18), (629 + k * 6, 450 + k * 18)], 0.3), 20.8, 0.6), 0.1, 1), M['blk']))
    p.append(mat(bevel(cprism('gc', cp([(682, 592), (730, 582), (734, 600), (688, 610)], 2), 22.0, 3.0), 0.4, 1), M['brz']))
    GP.append(mat(bevel(cprism('gl', cp(rrect(640, 432, 676, 440, 3), 0.5), 21.0, 0.5), 0.1, 1), M['vg']))
    return J('Grip', p)

def build_all():
    materials()
    O = {}
    O['Orb'] = build_orb(); O['Neck'] = build_neck(); O['Drum'] = build_drum(); O['Cone'] = build_cone(); O['Cage'] = build_cage()
    O['Optic'] = build_optic(); O['Frame'] = build_frame(); O['Fore'] = build_fore(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['brz'])
    O['SpinCore'] = mat(plathe('SpinCore', [(X(50), 0), (X(50), 18.0), (X(60), 30.0), (X(77), 34.0), (X(77), 0)], 12, Z(300)), M['tp'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(640, 168, 690, 186, 4), 2), 14.0, 3.0), 0.3, 1), M['brz'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Drum' for n in O if n != 'Drum'}
    return finish(O, 'Rifle', par, {'Trigger': P3(592, 432), 'SpinCore': P3(64, 300), 'RecoilBolt': P3(665, 177)})

run(build_all, 'pbl')
