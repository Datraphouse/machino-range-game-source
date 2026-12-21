# MONSTEROUS DESTROYER - Mythic dragon-scale shoulder launcher (showcase kit). Ref: Mythic Grade/Monsterous Destroyer.jpg (3/4 side,
# grid refs/myth/msd_grid.png, crop 20,150, 0.95 mm/px, bore V 190, launch tube left, exhaust right). Parts: wide launch tube w/ dark
# bore, ribbed muzzle collar, circuit engraving, 2 spiked diamond scales + glowing dragon eye; two-step scaled top shroud with pointed
# snout + 6 gold horns; scaled under rail w/ 3 hanging horns; receiver w/ side sight tube, plate, knobs; offset exhaust barrel w/ collar,
# cyan glyph rings, engraved swirl section, toothed glowing nozzle + rear fin; trigger housing + guard; knurled foregrip; scaled grip.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'msd', 'assets_leg_msd', 'msd.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 190, 0.95
C0 = (-0.63, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 1.5, C0[1] + dy * 1.5, C0[2] + dz * 1.5)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.7, 0.42, 0.05), (-0.7, 0, 0.0)), 'zfront': ((-0.25, 0.46, 0.05), (-0.25, 0, 0.0)), 'zrear': ((-1.1, 0.4, 0.05), (-1.1, 0, 0.06))}
GROUPS = {'upper': ['Tube', 'Shroud', 'Receiver', 'Optic', 'GlowVents', 'GlowLens'], 'lower': ['Rail', 'Frame', 'Trigger', 'Fore', 'RecoilBolt', 'SpinCore'], 'attach': ['Grip', 'Exhaust']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9291)

def materials():
    base_materials()
    M['stl'] = wornH('msd_stl', '#2e2e32', '#232326', metal=0.85, rough=0.4, wear='#8a8a90', edge=1.8, scratch=1.0, dirt=0.8, pits=0.4, seed=95111)
    M['scl'] = wornH('msd_scl', '#1e1d1b', '#2a2824', metal=0.85, rough=0.42, wear='#8a7a58', edge=2.2, scratch=0.8, dirt=1.0, pits=0.5, seed=95112)
    M['gld'] = wornH('msd_gld', '#9a7a3e', '#7a5c28', metal=1.0, rough=0.3, wear='#e0c080', edge=1.6, scratch=0.6, dirt=0.9, seed=95113)
    M['blk'] = wornH('msd_blk', '#161618', '#1e1e22', metal=0.5, rough=0.5, wear='#55565c', edge=1.2, scratch=0.6, dirt=0.6, seed=95114)
    M['grp'] = wornH('msd_grp', '#1a1a1c', '#242428', metal=0.1, rough=0.75, wear='#4a4a50', edge=1.0, dirt=0.6, seed=95115)
    M['tar'] = M['blk']; M['slv'] = M['stl']; M['gun'] = M['stl']; M['eng'] = M['gld']; M['brz'] = M['gld']; M['rb'] = M['grp']
    energy('lens', '#a0f4ff', 2.0); energy('vg', '#30e8ff', 4.0); energy('cy', '#40d0ff', 2.0); energy('tp', '#c8faff', 4.0); energy('gem', '#30e8ff', 1.4)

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

def horns(pts, m, r0=20.0, up=1):
    out = []
    for (u, v, y) in pts:
        b = (u - 4, v + up * 4); md = (u + 2, v - up * 22); tp = (u + 22, v - up * 34)
        out.append(spk(b, md, tp, r0, m, y, y, y, 0.85, 10))
        c = mat(bevel(plathe('hb', [(-r0 * 1.3, 0), (-r0 * 1.3, 4.0), (r0 * 1.3, 4.0), (r0 * 1.3, 0)], 14, 0.0), 0.5, 1), M['scl'])
        c.data.transform(Matrix.Translation((X(u - 2), y, Z(v + up * 2))) @ Matrix.Rotation(math.pi / 2, 4, 'Y'))
        out.append(c)
    return out

def build_tube():
    R = 57 * MMPX
    p = [mat(bevel(plathe('Tube', [(X(62), R * 0.86), (X(62), R + 3), (X(78), R + 3), (X(80), R), (X(650), R), (X(650), R * 0.6)], 40, Z(192)), 0.5, 1), M['stl'])]
    p[0].data.materials[0] if p[0].data.materials else None
    p.append(mat(plathe('bore', [(X(58), R * 0.8), (X(58), R * 0.86), (X(160), R * 0.86), (X(160), R * 0.8)], 40, Z(192)), M['blk']))
    for k in range(6): p.append(mat(bevel(plathe('rb', [(X(100 + k * 10), R - 1), (X(100 + k * 10), R + 4), (X(106 + k * 10), R + 4), (X(106 + k * 10), R - 1)], 40, Z(192)), 0.4, 1), M['stl']))
    for u in (160, 640): p.append(mat(bevel(plathe('cl', [(X(u - 8), R - 1), (X(u - 8), R + 5), (X(u + 8), R + 5), (X(u + 8), R - 1)], 40, Z(192)), 0.5, 1), M['scl']))
    for sgn in (1, -1):
        y0 = R
        for pts in ([(180, 175), (230, 175), (250, 160), (300, 160)], [(180, 205), (240, 205), (260, 220), (330, 220), (350, 205), (450, 205)], [(330, 165), (360, 150), (420, 150), (440, 165), (470, 165)],
                    [(520, 165), (560, 150), (600, 150), (620, 165)], [(470, 215), (520, 215), (540, 225), (620, 225)], [(200, 190), (280, 190)], [(520, 195), (620, 195)]):
            p.append(line(pts, sgn * y0, M['gld'], 0.7))
        for (u, v) in ((310, 182), (410, 180)):
            p.append(diamond_side(u, v, sgn, y0 - 1.0, 24, 16, M['scl'], 3.0))
            p.append(spk((u, v), (u + 10, v + 4), (u + 26, v + 2), 6.0, M['gld'], sgn * (y0 + 3), sgn * (y0 + 10), sgn * (y0 + 14), 0.7, 8))
        p.append(diamond_side(500, 178, sgn, y0 - 1.0, 26, 18, M['scl'], 3.0))
        GL.append(blob('eye', 500, 178, sgn * (y0 + 2.5), 9.0, 3.0, 7.0, M['lens'], 14))
        GP.append(mat(bevel(cprism('pu', cp([(498, 170), (502, 170), (503, 178), (502, 186), (498, 186), (497, 178)], 0.2), 0.6, 0.1, sgn * (y0 + 5.0)), 0.05, 1), M['blk']))
    return J('Tube', snapdec([q for q in p if q]))

def build_shroud():                       # scaled armour over the tube: long snout plate + raised rear plate, gold horns
    p = [mat(oloft('Shroud', [(X(u), Z(vt), Z(vb), hw, 10.0, 6.0) for u, vt, vb, hw in [(6, 98, 108, 8.0), (60, 84, 150, 50.0), (300, 80, 156, 60.0), (470, 82, 156, 61.0), (640, 92, 150, 56.0)]], crown=0.62, sh=0.4), M['scl'])]
    p.append(mat(oloft('sh2', [(X(u), Z(vt), Z(vb), hw, 10.0, 6.0) for u, vt, vb, hw in [(460, 70, 92, 30.0), (600, 58, 96, 40.0), (800, 62, 100, 40.0), (906, 72, 92, 12.0)]], crown=0.7, sh=0.4), M['scl']))
    for sgn in (1, -1):
        p += scale_patch(70, 620, 92, 146, sgn, lambda u: 50.0 + min(1, (u - 60) / 240) * 10.0, M['scl'], 15, 9, 1.8)
        p += scale_patch(480, 880, 66, 94, sgn, 38.0, M['scl'], 12, 7, 1.6)
        p.append(line([(10, 108), (300, 152), (640, 148)], sgn * 60.0, M['gld'], 0.8))
        p += dscrews([(270, 150), (553, 95), (775, 95)], sgn, 49.0, 2.4, M['gld'], 1.0)
    p += horns([(165, 82, 0.0), (265, 80, 0.0), (355, 80, 0.0), (553, 60, 0.0), (630, 56, 0.0), (700, 56, 0.0)], M['gld'])
    return J('Shroud', snapdec([q for q in p if q]))

def build_rail():                         # scaled under rail w/ hanging horns
    p = [mat(oloft('Rail', [(X(u), Z(vt), Z(vb), hw, 6.0, 8.0) for u, vt, vb, hw in [(30, 270, 278, 8.0), (80, 262, 294, 30.0), (400, 258, 292, 34.0), (660, 254, 286, 32.0)]], crown=0.7, sh=0.4), M['scl'])]
    for sgn in (1, -1): p += scale_patch(90, 640, 264, 288, sgn, 31.0, M['scl'], 12, 7, 1.4)
    p += horns([(175, 292, 0.0), (258, 294, 0.0), (338, 292, 0.0)], M['gld'], 14.0, -1)
    for sgn in (1, -1): p.append(mat(bevel(cprism('st', cp(rrect(140, 240, 640, 262, 4), 1), 1.0, 0.0, 0.0), 0.3, 1), M['stl']) if False else None)
    p.append(mat(bevel(cprism('br', cp(rrect(120, 238, 660, 262, 4), 1), 40.0, 6.0), 0.4, 1), M['stl']))
    return J('Rail', snapdec([q for q in p if q]))

def build_receiver():
    p = [mat(bevel(plathe('Receiver', [(X(640), 0), (X(640), 52.0), (X(910), 52.0), (X(910), 0)], 32, Z(170)), 0.6, 1), M['stl'])]
    p.append(mat(bevel(cprism('rb', cp(rrect(660, 160, 930, 250, 10), 2), 44.0, 10.0), 0.6, 1), M['stl']))
    for u in (690, 760, 830, 900): p.append(mat(bevel(plathe('rr', [(X(u - 5), 51), (X(u - 5), 55.0), (X(u + 5), 55.0), (X(u + 5), 51)], 32, Z(170)), 0.4, 1), M['scl']))
    for sgn in (1, -1):
        p.append(PL(rrect(710, 178, 802, 200, 3), sgn, 45.0, M['blk'], 1.4, 0.4))
        p.append(mat(textw('DRAKE FORGE', 80.0, 756, Z(189), sgn, lambda x, z: 46.6, 0.15), M['gld']))
        for (u, v) in ((815, 190), (845, 190)): p.append(mat(bevel(plathe('kn', [(X(u - 8), 0), (X(u - 8), 0.1), (X(u + 8), 0.1), (X(u + 8), 0)], 16, Z(v), 0), 0.2, 1), M['stl']) if False else None)
        for (u, v) in ((815, 190), (845, 190), (785, 242)): p.append(blob('kn', u, v, sgn * 46.0, 8.0, 3.0, 8.0, M['scl'], 12))
        for k in range(5): p.append(line([(860 + k * 8, 150), (860 + k * 8, 160)], sgn * 52.0, M['gld'], 0.5))
        p += dscrews([(672, 230), (918, 230)], sgn, 44.0, 2.2, M['gld'], 1.0)
    p.append(mat(bevel(cprism('lug', cp([(900, 236), (926, 236), (926, 270), (912, 272), (904, 256)], 2), 10.0, 3.0), 0.4, 1), M['stl']))
    return J('Receiver', snapdec([q for q in p if q]))

def build_optic():                        # side sight tube on the near (left) side of the receiver
    y = 62.0; p = []
    o = mat(bevel(plathe('Optic', [(X(632), 0), (X(632), 17.0), (X(645), 19.0), (X(780), 15.0), (X(800), 17.0), (X(812), 15.0), (X(812), 0)], 24, Z(138), 0), 0.5, 1), M['stl'])
    o.data.transform(Matrix.Translation((0, y, 0))); p.append(o)
    for u in (680, 760): p.append(mat(bevel(cprism('om', cp(rrect(u - 10, 140, u + 10, 165, 2), 0.5), 10.0, 2.0, y * 0.68), 0.3, 1), M['stl']))
    gl = mat(plathe('ol', [(X(630), 0), (X(630), 14.0), (X(632), 14.0), (X(632), 0)], 24, Z(138), 0), M['lens']); gl.data.transform(Matrix.Translation((0, y, 0))); GL.append(gl)
    tt = mat(bevel(cyl('tu', P(716, 112), 8.0, -70.0, -54.0, 'Z', 16), 0.3, 1), M['scl']) if False else None
    p.append(mat(bevel(gbox('tu', X(726), X(706), y - 8, y + 8, Z(126), Z(112)), 0.4, 1), M['scl']))
    return J('Optic', p)

def build_exhaust():                      # offset rear exhaust barrel w/ glyph rings + toothed glowing nozzle
    v = 128; r = 40.0
    p = [mat(bevel(plathe('Exhaust', [(X(900), 0), (X(900), 46.0), (X(990), 46.0), (X(1000), r), (X(1180), r), (X(1190), r + 4), (X(1228), r + 4), (X(1236), r + 8), (X(1300), r + 8), (X(1306), r), (X(1306), 0)], 36, Z(v)), 0.6, 1), M['stl'])]
    for u in (1000, 1120): GP.append(mat(plathe('cr', [(X(u - 3), r - 0.5), (X(u - 3), r + 1.2), (X(u + 3), r + 1.2), (X(u + 3), r - 0.5)], 36, Z(v)), M['vg']))
    for k in range(4): p.append(mat(bevel(plathe('rg', [(X(1196 + k * 9), r + 3), (X(1196 + k * 9), r + 7), (X(1201 + k * 9), r + 7), (X(1201 + k * 9), r + 3)], 36, Z(v)), 0.3, 1), M['scl']))
    GP.append(mat(plathe('nz', [(X(1296), 0), (X(1296), r + 6), (X(1307), r + 6), (X(1307), 0)], 36, Z(v)), M['cy']))
    for sgn in (1, -1):
        for (cu, f) in ((1040, 1), (1150, -1)): p.append(spiral(cu, v, 18, 1.6, sgn, sgn * r, M['gld'], 0.8, f))
        p.append(line([(1010, v - 20), (1060, v - 30), (1100, v - 18), (1170, v - 26)], sgn * r, M['gld'], 0.7)); p.append(line([(1010, v + 20), (1060, v + 30), (1100, v + 18), (1170, v + 26)], sgn * r, M['gld'], 0.7))
        for (a, b) in ((1100, 1108), (1112, 1120), (1124, 1132)): GP.append(mat(bevel(cprism('gy', cp(rrect(a, v - 10, b, v + 10, 2), 0.3), 1.0, 0.2, sgn * (r - 0.4)), 0.1, 1), M['vg']))
        for k in range(5):                                  # nozzle teeth: glowing jaw zig-zag
            u = 1244 + k * 11; GP.append(mat(bevel(cprism('th', [(X(u), Z(v - 14)), (X(u + 11), Z(v - 14)), (X(u + 5.5), Z(v + 2))], 1.2, 0.2, sgn * (r + 8.2)), 0.1, 1), M['cy']))
            GP.append(mat(bevel(cprism('tb', [(X(u + 5.5), Z(v + 14)), (X(u + 16.5), Z(v + 14)), (X(u + 11), Z(v - 2))], 1.2, 0.2, sgn * (r + 8.2)), 0.1, 1), M['cy']))
    p.append(mat(bevel(cprism('fin', cp([(1180, 90), (1192, 62), (1200, 62), (1204, 90)], 1), 4.0, 1.0), 0.3, 1), M['stl']))
    return J('Exhaust', snapdec([q for q in p if q]))

TRG = [(758, 300), (768, 300), (772, 326), (762, 334), (758, 330), (762, 318)]
def build_frame():                        # trigger housing + guard
    p = [mat(bevel(cprism('Frame', cp([(700, 240), (880, 240), (880, 290), (790, 300), (700, 300)], 4), 26.0, 7.0), 0.5, 1), M['stl'])]
    g = mat(bevel(cprism('gd', cp([(712, 294), (800, 294), (800, 346), (730, 346), (712, 320)], 6), 12.0, 3.0), 0.4, 1), M['stl'])
    through(g, rrect(726, 300, 790, 338, 8), ch=0.6, hw=20); p.append(g)
    for sgn in (1, -1):
        p.append(PL(rrect(820, 250, 872, 280, 3), sgn, 26.0, M['blk'], 1.0, 0.3))
        for k in range(3): p.append(line([(826, 256 + k * 9), (866, 256 + k * 9)], sgn * 27.4, M['gld'], 0.4))
    return J('Frame', snapdec([q for q in p if q]))

def build_fore():
    p = [mat(bevel(cprism('Fore', cp([(516, 300), (580, 300), (578, 440), (570, 450), (520, 450), (514, 440)], 10), 24.0, 8.0), 0.5, 1), M['grp'])]
    p.append(mat(bevel(cprism('fm', cp(rrect(522, 250, 574, 304, 6), 1.5), 20.0, 4.0), 0.4, 1), M['stl']))
    p.append(mat(bevel(cyl('fk', P(550, 248), 14.0, -30.0, 30.0, 'Y', 20), 0.5, 1), M['stl']))
    for sgn in (1, -1):
        for k in range(10): p.append(mat(bevel(cprism('kn', cp(rrect(520, 314 + k * 12, 576, 318 + k * 12, 1), 0.3), 1.2, 0.3, sgn * 24.0), 0.1, 1), M['blk']))
    return J('Fore', snapdec([q for q in p if q]))

GRIP = [(800, 288), (862, 288), (872, 330), (886, 420), (882, 434), (836, 440), (820, 420), (808, 340)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 26.0, 9.0), 0.6, 1), M['grp'])]
    for sgn in (1, -1):
        p += [mat(bevel(cprism('gk', cp([(818 + k * 1.2, 304 + k * 14), (866 + k * 1.6, 304 + k * 14), (868 + k * 1.6, 309 + k * 14), (820 + k * 1.2, 309 + k * 14)], 0.3), 1.0, 0.3, sgn * 26.0), 0.1, 1), M['blk']) for k in range(7)]
        p.append(PL(rrect(840, 400, 870, 428, 4), sgn, 26.5, M['blk'], 1.0, 0.3))
        p += [line([(855, 404), (855, 424)], sgn * 28.0, M['gld'], 0.5), line([(845, 410), (855, 418), (865, 410)], sgn * 28.0, M['gld'], 0.5)]
    return J('Grip', snapdec([q for q in p if q]))

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Shroud'] = build_shroud(); O['Rail'] = build_rail(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Exhaust'] = build_exhaust(); O['Frame'] = build_frame(); O['Fore'] = build_fore(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 5.0, 1.2), 0.2, 1), M['gld'])
    O['SpinCore'] = mat(bevel(plathe('SpinCore', [(X(1004), r0 := 0), (X(1004), 38.0), (X(1176), 38.0), (X(1176), 0)], 24, Z(128)), 0.2, 1), M['blk'])
    O['RecoilBolt'] = mat(bevel(gbox('RecoilBolt', X(900), X(860), -10, 10, Z(118), Z(100)), 0.6, 1), M['stl'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(762, 302), 'SpinCore': P3(1090, 128), 'RecoilBolt': P3(880, 109)})

run(build_all, 'msd')
