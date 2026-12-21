# KINGKILLER - Mythic glossy-black bolt sniper (showcase kit). Ref: Mythic Grade/Kingkiller.jpg (strong 3/4 perspective, de-sheared 0.145,
# grid refs/myth/kgk_grid.png, 0.9 mm/px, bore V 478, muzzle left; suppressor radius perspective-corrected to 34 mm, stock end stretched
# by perspective). Parts: big steel suppressor w/ ported end cap, slotted vent band + green crackle glow, stepped knurled collars; long
# fluted gloss-black barrel w/ green light strip, port row, gold barrel collars, hanging fin; receiver w/ gold trim, green circuit glow,
# gold constellation engraving, gold rail + bolt knob; angular scope w/ green holo ring; carbon hook chin + frame; thumbhole stock w/
# original gold arcane-circle emblem; butt pad.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'kgk', 'assets_leg_kgk', 'kgk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 478, 0.9
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Receiver', 'Optic', 'GlowVents', 'GlowLens', 'Barrel'], 'lower': ['Muzzle', 'Frame', 'Trigger', 'RecoilBolt', 'Magazine'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9251)

def materials():
    base_materials()
    M['slv'] = wornH('kgk_blk', '#0e0f12', '#17181c', metal=0.55, rough=0.16, wear='#4a4c54', edge=1.0, scratch=0.5, dirt=0.3, seed=92511)
    M['stl'] = wornH('kgk_stl', '#9ea2a8', '#82868c', metal=1.0, rough=0.24, wear='#d8dce2', edge=1.6, scratch=1.0, dirt=0.5, seed=92512)
    M['eng'] = M['stl']
    M['tar'] = wornH('kgk_cf', '#141518', '#24262a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#40ff90', 0.6); energy('vg', '#30ff70', 2.6); energy('cy', '#0e3a20', 0.4); energy('tp', '#a0ffc0', 3.0); energy('gem', '#30e8ff', 1.4); energy('amy', '#30ff80', 2.0)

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




def build_muzzle():
    n0 = len(GP); o = _muzzle(); S = Matrix.Translation((0, 0, Z(478))) @ Matrix.Diagonal((1, 1.27, 1.27, 1)) @ Matrix.Translation((0, 0, -Z(478)))
    for q in [o] + GP[n0:]:
        if q: q.data.transform(S)
    return o

def _muzzle():                       # big steel suppressor: end cap w/ ports, body, slotted vent band w/ green glow, stepped collars
    zc = Z(478); p = [mat(bevel(plathe('Muzzle', [(X(14), 6.0), (X(14), 30.0), (X(22), 34.0), (X(250), 34.0), (X(256), 32.0), (X(372), 32.0), (X(380), 35.0), (X(400), 35.0),
        (X(404), 33.0), (X(424), 33.0), (X(428), 36.0), (X(452), 36.0), (X(460), 22.0), (X(460), 6.0)], 28, zc, 0.0), 0.6, 1), M['stl'])]
    for (u, d) in ((380, 35.6), (428, 36.6)):
        for k in range(3): p.append(mat(bevel(plathe('ck', [(X(u + 4 + k * 5), 0), (X(u + 4 + k * 5), d + 0.6), (X(u + 6 + k * 5), d + 0.6), (X(u + 6 + k * 5), 0)], 28, zc, 0.0), 0.2, 1), M['stl']))
    for (vv, y) in ((468, 0), (488, 0)):
        p.append(mat(bevel(plathe('hole', [(X(13), 0), (X(13), 3.0), (X(15), 3.0), (X(15), 0)], 10, Z(vv), 0.0), 0.1, 1), M['blk']))
    for sgn in (1, -1):
        GP.append(zap(40, 250, 478, 5.0, sgn * 33.6, 2511 + (sgn > 0), 0.7, 18))
        for k in range(5): GP.append(zap(262, 352, 460 + k * 9, 1.5, sgn * (math.sqrt(max(32.0 ** 2 - ((18 - k * 9) * 0.9) ** 2, 1)) - 0.2), 25 + k + (sgn > 0) * 9, 0.7, 8))
    return J('Muzzle', [q for q in p if q])

def build_barrel():                       # long glossy black fluted barrel w/ green light strip + port row, hanging fin
    zc = Z(478); p = [mat(bevel(plathe('Barrel', [(X(452), 0), (X(452), 15.0), (X(990), 15.0), (X(990), 0)], 16, zc, 0.0), 0.4, 1), M['slv'])]
    for sgn in (1, -1):
        p.append(PL(rrect(470, 470, 980, 486, 4), sgn, 14.0, M['slv'], 2.0, 0.6))
        GP.append(mat(bevel(cprism('gs', cp(rrect(500, 474, 965, 481, 2), 0.2), 0.8, 0.2, sgn * 16.0), 0.1, 1), M['vg']))
        for k in range(4): p.append(mat(bevel(cprism('bp', cp(rrect(560 + k * 16, 466, 570 + k * 16, 470, 1), 0.3), 1.0, 0.3, sgn * 15.2), 0.1, 1), M['blk']))
    p.append(mat(bevel(cprism('fin', cp([(664, 488), (678, 488), (676, 520), (672, 540), (666, 540)], 1), 3.0, 0.8), 0.3, 1), M['stl']))
    for u in (520, 720, 900): p.append(mat(bevel(plathe('bc', [(X(u), 0), (X(u), 16.4), (X(u + 12), 16.4), (X(u + 12), 0)], 16, zc, 0.0), 0.3, 1), M['gld']))
    return J('Barrel', p)

RC = [(972, 446, 540, 30.0), (1000, 440, 548, 34.0), (1200, 446, 548, 34.0), (1236, 458, 540, 30.0)]
def build_receiver():                     # gloss black receiver: gold trim plates, green circuit glow, constellation engraving, gold bolt knob, stamped text
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 10.0, 8.0) for u, vt, vb, hw in RC], crown=0.84, sh=0.45), M['slv'])]
    for (u0, u1, t) in ((996, 1210, 26.0), (1010, 1196, 20.0)):
        p.append(mat(bevel(cprism('rt', cp(rrect(u0, 432 - (26 - t) * 0.4, u1, 446, 3), 1), t, 4.0), 0.5, 1), M['slv']))
    p.append(drail(1000, 1200, 428, 14.0, M['gld'], 12, 3.0))
    for sgn in (1, -1):
        p.append(PL(rrect(1004, 456, 1196, 532, 8), sgn, 34.0, M['blk'], 1.2, 0.4))
        p.append(line([(1008, 460), (1192, 460)], sgn * 35.0, M['gld'], 1.0)); p.append(line([(1008, 528), (1192, 528)], sgn * 35.0, M['gld'], 1.0))
        lightning((1020, 468, 1180, 520), sgn * 35.6, 2521 + (sgn > 0), 5, 0.8)
        p += stars((1010, 458, 1190, 530), sgn, sgn * 35.4, 2531 + (sgn > 0)) if 'stars' in globals() else []
        p += dscrews([(1012, 464), (1188, 464), (1012, 526), (1188, 526)], sgn, 35.2, 2.0, M['gld'], 0.9)
        p.append(mat(textw('KINGKILLER', 60.0, 1100, Z(540), sgn, lambda x, z: 33.6, 0.15), M['gld']))
    p.append(mat(bevel(plathe('knob', [(0.0, 0), (0.0, 8.0), (14.0, 8.0), (14.0, 0)], 14, 0.0, 0.0), 0.6, 1), M['gld']))
    p[-1].rotation_euler = (math.pi / 2, 0, 0); p[-1].location = (X(1082), 34.0, Z(490))
    return J('Receiver', [q for q in p if q])

def build_optic():                        # angular black scope housing w/ gold lines + knob, glowing green holo ring (rune) at the front
    p = [mat(bevel(cprism('Optic', cp([(978, 346), (1010, 352), (1186, 404), (1190, 430), (1000, 432), (976, 404)], 6), 26.0, 8.0), 0.8, 1), M['slv'])]
    p.append(mat(bevel(cprism('om', cp([(1030, 428), (1160, 428), (1160, 444), (1030, 444)], 3), 18.0, 4.0), 0.5, 1), M['slv']))
    zc = Z(392)
    p.append(mat(bevel(plathe('ob', [(X(1000), 0), (X(1000), 24.0), (X(1012), 26.0), (X(1012), 0)], 24, zc, 0.0), 0.4, 1), M['gld']))
    GL.append(mat(bevel(plathe('lens', [(X(998), 0), (X(998), 21.0), (X(1000), 21.0), (X(1000), 0)], 24, zc, 0.0), 0.2, 1), M['lens']))
    for (u, r) in ((940, 40.0), (944, 30.0)):
        GP.append(mat(bevel(plathe('hr', [(X(u), r - 1.2), (X(u), r), (X(u + 1.5), r), (X(u + 1.5), r - 1.2)], 40, zc, 0.0), 0.1, 1), M['vg']))
    GP.append(mat(tube_path('hc', [Vector((X(941 + 58 * t), 0, zc + 39.4 - 16 * t)) for t in (0, 1)], 0.6, M['vg'], 5), M['vg']))
    GP.append(mat(tube_path('hc', [Vector((X(945 + 54 * t), 0, zc - 29.4 + 6 * t)) for t in (0, 1)], 0.6, M['vg'], 5), M['vg']))
    GP.append(mat(tube_path('hc', [Vector((X(941 + 58 * t), 0, zc - 39.4 + 16 * t)) for t in (0, 1)], 0.6, M['vg'], 5), M['vg']))
    for sgn in (1, -1):
        GP.append(zap(1060, 1150, 394, 4.0, sgn * 26.6, 2551 + (sgn > 0), 0.9, 10))
        p.append(mat(bevel(plathe('tk', [(0.0, 0), (0.0, 6.0), (10.0, 6.0), (10.0, 0)], 12, 0.0, 0.0), 0.4, 1), M['gld'])); p[-1].rotation_euler = (math.pi / 2, 0, 0); p[-1].location = (X(1126), sgn * 26.0, Z(410))
    return J('Optic', [q for q in p if q])

def build_frame():                        # carbon hooked forward chin + lower frame w/ trigger guard
    p = [mat(bevel(cprism('Frame', cp([(980, 520), (1010, 540), (1180, 548), (1186, 612), (1150, 616), (1118, 600), (1040, 590), (1000, 586), (920, 580), (900, 576), (902, 556), (930, 530)], 8), 30.0, 7.0), 0.6, 1), M['tar'])]
    through(p[0], [(1100, 552), (1150, 552), (1150, 590), (1110, 596)], ch=1.0, hw=40)
    for sgn in (1, -1):
        for k in range(6): p.append(mat(bevel(cprism('cr', cp(rrect(940 + k * 22, 560, 950 + k * 22, 574, 2), 0.3), 1.0, 0.3, sgn * 30.0), 0.1, 1), M['blk']))
        p += dscrews([(1060, 560), (1170, 604)], sgn, 30.4, 1.8, M['gld'], 0.8)
    return J('Frame', p)

GRIP = [(1150, 548), (1200, 548), (1198, 600), (1186, 616), (1150, 616)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 6), 26.0, 6.0), 0.6, 1), M['tar'])]
    return J('Grip', p)

def build_stock():                        # thumbhole stock w/ gold arcane circle emblem (own design), carbon, butt pad
    p = [mat(bevel(cprism('Stock', cp([(1196, 456), (1250, 456), (1290, 462), (1340, 460), (1344, 620), (1300, 626), (1250, 600), (1196, 600)], 8), 30.0, 7.0), 0.6, 1), M['tar'])]
    through(p[0], [(1212, 510), (1240, 470), (1262, 476), (1262, 560), (1236, 574), (1214, 560)], ch=1.2, hw=40)
    p.append(mat(bevel(cprism('bp', cp(rrect(1336, 456, 1354, 626, 6), 1), 32.0, 5.0), 0.5, 1), M['blk']))
    for sgn in (1, -1):
        for r in (40, 34, 22):
            p.append(line([(1304 + r * math.cos(t * math.pi / 24), 545 + r * math.sin(t * math.pi / 24)) for t in range(49)], sgn * 30.4, M['gld'], 0.6))
        p.append(line([(1304 + 16 * math.cos(k * math.pi / 3 + 0.5), 545 + 16 * math.sin(k * math.pi / 3 + 0.5)) for k in range(7)], sgn * 30.4, M['gld'], 0.7))
        for k in range(12): p.append(rune(1304 + 37 * math.cos(k * math.pi / 6), 545 + 37 * math.sin(k * math.pi / 6), sgn * 30.4, 2561 + k, 2.4)) if False else None
        p.append(line([(1200, 470), (1330, 470)], sgn * 30.4, M['gld'], 0.8))
    return J('Stock', [q for q in p if q])

TRG = [(1120, 548), (1132, 548), (1136, 570), (1126, 588), (1120, 584), (1124, 566)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(1060, 482, 1100, 494, 4), 0.6), 70.0, 2.0), 0.2, 1), M['gld'])
    O['Magazine'] = mat(bevel(cprism('Magazine', cp(rrect(1060, 540, 1100, 562, 3), 1), 22.0, 4.0), 0.4, 1), M['blk'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for k in ('Receiver', 'Frame', 'Stock', 'Grip', 'Optic'): O[k].data.transform(Matrix.Scale(1.6, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1124, 550), 'RecoilBolt': P3(1080, 488), 'Magazine': P3(1080, 542)})

run(build_all, 'kgk')
