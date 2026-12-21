# GODSLAYER GX - Mythic celestial arc sniper (showcase kit). Ref: Mythic Grade/Godslayer GX.jpg (3/4 perspective, de-sheared 0.08,
# grid refs/myth/gsx_grid.png, ~1.0 mm/px, bore V 418, muzzle left). Parts: long suppressor (silver cap + blue segments + glow slits),
# barrel w/ collars + under rod; blue handguard w/ rail, glow arc slots, carbon panel; blue receiver w/ gold constellation plates +
# rings, 6 silver cooling fins w/ glowing arc cables looping down the side; box scope (display module, glyph-grid boxes, glass coupler,
# knobs) + projected holo reticle; carbon mag w/ gold emblem ring; blue grip; skeleton stock. Original design elements only.
# ELECTRIC ACCELERATOR - Mythic engraved arc SMG (showcase detail kit). Ref: Mythic Grade/Electric Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'gsx', 'assets_leg_gsx', 'gsx.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 415, 1.0
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Receiver', 'Optic', 'GlowVents', 'GlowLens', 'GlassTubes', 'GlowArcTubes'], 'lower': ['Muzzle', 'Frame', 'Magazine', 'Trigger', 'RecoilBolt'], 'attach': ['Stock', 'Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9221)

def materials():
    base_materials()
    M['slv'] = wornH('gsx_blu', '#1a3cb0', '#1430a0', metal=0.75, rough=0.28, wear='#90a8e8', edge=1.4, scratch=0.6, dirt=0.4, seed=92211)
    M['stl'] = wornH('gsx_stl', '#b8bcc4', '#a4a8b0', metal=1.0, rough=0.22, wear='#e4e8ee', edge=1.2, scratch=0.6, dirt=0.3, seed=92212)
    M['tar'] = wornH('gsx_cf', '#16181c', '#22252a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#40d8ff', 0.5); energy('vg', '#50c8ff', 3.4); energy('cy', '#2a70c0', 0.4); energy('tp', '#e0fcff', 3.2); energy('gem', '#30e8ff', 1.4); energy('amy', '#80d8ff', 2.0)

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


TUBE_OBJS = {}
def cable(pts, r=4.5):                                     # glowing glass arc cable w/ bright inner filament
    P = tpts(pts, 24); TUBE_OBJS.setdefault('g', []).append(mat(tube_path('GlassTube', P, r, M['cy'], 12), M['cy']))
    TUBE_OBJS.setdefault('a', []).append(mat(tube_path('GlowArcT', P, r * 0.32, M['tp'], 6), M['tp']))

def build_muzzle():                                       # long suppressor: silver end cap, blue segmented body, glow slits, barrel + collar + under rod
    zc = Z(418); p = [mat(bevel(plathe('Muzzle', [(X(30), 16.0), (X(30), 44.0), (X(40), 50.0), (X(205), 50.0), (X(205), 16.0)], 12, zc, 0.0), 1.6, 1), M['stl'])]
    p.append(mat(bevel(plathe('sb', [(X(205), 20.0), (X(205), 48.0), (X(345), 48.0), (X(345), 20.0)], 12, zc, 0.0), 1.4, 1), M['slv']))
    p.append(mat(bevel(plathe('sb2', [(X(347), 20.0), (X(347), 46.0), (X(455), 46.0), (X(468), 38.0), (X(468), 14.0)], 12, zc, 0.0), 1.4, 1), M['slv']))
    p.append(mat(bevel(plathe('bore', [(X(26), 0), (X(26), 16.0), (X(34), 16.0), (X(34), 0)], 16, zc, 0.0), 0.3, 1), M['blk']))
    for u0 in (90, 432):
        for k in range(3): GP.append(mat(bevel(cprism('gs', cp(rrect(u0 + k * 8, 412, u0 + k * 8 + 4, 432, 2), 0.3), 1.2, 0.2, 49.6 if u0 < 300 else 45.4), 0.1, 1), M['vg']))
    p.append(mat(bevel(plathe('bar', [(X(466), 0), (X(466), 14.0), (X(600), 14.0), (X(600), 0)], 16, zc, 0.0), 0.4, 1), M['stl']))
    for u in (500, 530): p.append(mat(bevel(plathe('col', [(X(u - 10), 13.0), (X(u - 10), 21.0), (X(u + 10), 21.0), (X(u + 10), 13.0)], 16, zc, 0.0), 0.6, 1), M['stl']))
    p.append(mat(bevel(plathe('rod', [(X(486), 0), (X(486), 8.0), (X(600), 8.0), (X(600), 0)], 12, Z(440), 0.0), 0.4, 1), M['stl']))
    p.append(mat(bevel(cprism('gb', cp(rrect(500, 410, 524, 446, 4), 1), 22.0, 4.0), 0.4, 1), M['stl']))
    return J('Muzzle', p)

HG = [(586, 372, 486, 26.0), (610, 358, 496, 34.0), (800, 354, 498, 34.0), (812, 352, 500, 36.0)]
def build_body():                                         # handguard: rounded nose, top rail, glow arc slot row, carbon side panel, blue lip
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 10.0, 8.0) for u, vt, vb, hw in HG], crown=0.6, sh=0.42), M['slv'])]
    p.append(drail(612, 800, 352, 12.0, M['stl'], 24, 4.0))
    for sgn in (1, -1):
        p.append(PL([(620, 400), (800, 400), (800, 446), (620, 446)], sgn, 34.0, M['tar'], 1.2, 0.3))
        p += dscrews([(658, 422), (790, 430)], sgn, 35.4, 2.2, M['stl'], 1.0)
        for u0, u1 in ((636, 716), (730, 810)):
            GL.append(mat(bevel(cprism('sl', cp(rrect(u0, 372, u1, 392, 8), 0.3), 0.6, 0.1, sgn * 34.4), 0.1, 1), M['cy']))
            GP.append(line([(u0 + 6, 382), (u0 + 20, 376), (u0 + 34, 388), (u0 + 48, 376), (u0 + 62, 386), (u1 - 6, 380)], sgn * 34.9, M['vg'], 0.9))
        p.append(PL([(620, 478), (800, 478), (800, 494), (630, 494)], sgn, 34.0, M['stl'], 0.8, 0.2))
    return J('Body', [q for q in p if q])

RC = [(806, 352, 560, 40.0), (1000, 350, 560, 42.0), (1110, 360, 500, 38.0), (1212, 372, 470, 30.0)]
def build_receiver():                                     # blue receiver w/ gold-line constellation plates, finned arc block, cables, gold stamp plate
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 12.0, 10.0) for u, vt, vb, hw in RC], crown=0.6, sh=0.42), M['slv'])]
    for sgn in (1, -1):
        p.append(PL([(812, 404), (970, 404), (970, 552), (812, 552)], sgn, 40.0, M['slv'], 1.4, 0.3))
        p += stars((820, 412, 962, 544), sgn, sgn * 41.6, 51 + (sgn > 0), 14)
        GP.append(ring(870, 520, 40, sgn * 41.6, M['gld'], 0.6, 32)); GP.append(ring(870, 520, 26, sgn * 41.7, M['gld'], 0.5, 28))
        p.append(PL(rrect(1060, 430, 1104, 486, 6), sgn, 40.0, M['blk'], 1.0, 0.3)); p += scrolls((1064, 434, 1100, 482), sgn, sgn * 41.4, 55 + (sgn > 0), 2, 13)
        p.append(PL([(1110, 380), (1206, 384), (1206, 400), (1110, 398)], sgn, 29.4, M['tar'], 0.8, 0.2))
        p += dscrews([(820, 410), (960, 410), (820, 546), (960, 546), ], sgn, 41.4, 2.0, M['gld'], 0.9)
    for k in range(6):                                    # cooling fins + clamps
        u = 912 + k * 30
        p.append(mat(bevel(cprism('fin', cp(rrect(u, 336, u + 22, 404, 3), 1.0), 46.0, 6.0), 0.6, 1), M['stl']))
        GP.append(mat(bevel(cprism('fl', cp(rrect(u + 6, 366, u + 16, 374, 2), 0.3), 47.0, 0.4), 0.1, 1), M['vg']))
    for k, u in enumerate((928, 958, 988, 1018)):
        for sgn in (1, -1):
            cable([(u, 400, sgn * 47.0), (u - 20, 452 + k * 6, sgn * 56.0), (u - 70, 470 + k * 4, sgn * 52.0), (u - 110, 440, sgn * 42.0)], 4.0)
    cable([(1100, 372, 32.0), (1160, 360, 34.0), (1200, 384, 30.0), (1210, 420, 26.0)], 4.0)
    return J('Receiver', [q for q in p if q])

def build_optic():                                        # box scope: display module, two engraved glyph boxes, glass coupler, knobs, holo reticle
    p = [mat(bevel(cprism('Optic', cp([(786, 252), (1212, 262), (1212, 352), (786, 352)], 6), 44.0, 8.0), 0.6, 1), M['blk'])]
    p.append(mat(bevel(cprism('dm', cp(rrect(786, 252, 870, 352, 8), 1), 46.0, 6.0), 0.5, 1), M['stl']))
    for sgn in (1, -1):
        GL.append(mat(bevel(cprism('scr', cp(rrect(796, 266, 846, 334, 4), 0.3), 0.6, 0.1, sgn * 46.4), 0.1, 1), M['lens']))
        for k in range(5): GP.append(line([(802, 274 + k * 10), (838, 274 + k * 10)], sgn * 46.9, M['vg'], 0.7))
        for (u0, u1) in ((874, 1016), (1098, 1186)):
            p.append(PL(rrect(u0, 262, u1, 346, 4), sgn, 44.0, M['slv'], 1.0, 0.3))
            for i in range((u1 - u0) // 30):
                for j in range(3):
                    GP.append(line([(u0 + 6 + i * 30, 272 + j * 24), (u0 + 18 + i * 30, 284 + j * 24)], sgn * 45.6, M['vg'], 0.6))
                    GP.append(line([(u0 + 18 + i * 30, 272 + j * 24), (u0 + 6 + i * 30, 284 + j * 24)], sgn * 45.6, M['vg'], 0.6))
        p += scrolls((1188, 266, 1208, 342), sgn, sgn * 45.4, 61 + (sgn > 0), 2, 13)
        p += scrolls((874, 266, 900, 342), sgn, sgn * 45.4, 63 + (sgn > 0), 2, 13)
    p.append(mat(bevel(plathe('cpl', [(X(1018), 0), (X(1018), 38.0), (X(1096), 38.0), (X(1096), 0)], 24, Z(300), 0.0), 0.6, 1), M['stl']))
    g, a = None, None
    TUBE_OBJS.setdefault('g', []).append(mat(bevel(plathe('GlassTube', [(X(1030), 0), (X(1030), 39.0), (X(1076), 39.0), (X(1076), 0)], 24, Z(300), 0.0), 0.3, 1), M['cy']))
    p.append(mat(bevel(plathe('rg', [(X(1078), 38.0), (X(1078), 42.0), (X(1094), 42.0), (X(1094), 38.0)], 24, Z(300), 0.0), 0.4, 1), M['gld']))
    for u in (950, 980, 1040, 1100, 1130):
        p.append(mat(bevel(plathe('kn', [(X(u - 8), 0), (X(u - 8), 10.0), (X(u + 8), 10.0), (X(u + 8), 0)], 12, Z(244), 0.0, axis='Z') if False else cprism('kn', cp(rrect(u - 7, 240, u + 7, 262, 3), 1), 8.0, 2.0), 0.4, 1), M['blk']))
    cable([(1030, 242, 0), (1070, 240, 0)], 3.0)
    p.append(mat(bevel(cprism('hb', cp(rrect(842, 222, 880, 254, 4), 1), 10.0, 2.0), 0.4, 1), M['stl']))
    GL.append(mat(bevel(cprism('hd', cp(rrect(848, 206, 874, 222, 6), 0.3), 4.0, 1.0, 0.0), 0.2, 1), M['lens']))
    for sgn in (1, -1):
        GP.append(ring(861, 160, 40, sgn * 0.6, M['vg'], 0.7, 40)); GP.append(ring(861, 160, 26, sgn * 0.6, M['vg'], 0.5, 32))
        GP.append(line([(816, 160), (906, 160)], sgn * 0.6, M['vg'], 0.5)); GP.append(line([(861, 114), (861, 206)], sgn * 0.6, M['vg'], 0.5))
    return J('Optic', [q for q in p if q])

def build_frame():                                        # lower receiver box + trigger guard
    p = [mat(bevel(cprism('Frame', cp([(776, 494), (976, 494), (976, 560), (776, 560)], 8), 38.0, 8.0), 0.5, 1), M['slv'])]
    p.append(mat(bevel(cprism('tgd', cp([(1076, 500), (1150, 500), (1150, 520), (1090, 524)], 3), 12.0, 3.0), 0.4, 1), M['slv']))
    for sgn in (1, -1): p += dscrews([(786, 504), (786, 550)], sgn, 38.4, 2.0, M['gld'], 0.9)
    return J('Frame', p)

def build_mag():                                          # carbon box mag w/ gold 'emblem' ring + base plate
    p = [mat(bevel(cprism('Magazine', cp([(948, 520), (1064, 520), (1060, 620), (952, 620)], 6), 28.0, 6.0), 0.5, 1), M['tar'])]
    p.append(mat(bevel(cprism('mb', cp(rrect(942, 616, 1070, 632, 4), 1), 32.0, 5.0), 0.4, 1), M['stl']))
    for sgn in (1, -1):
        GP.append(ring(1006, 566, 30, sgn * 28.6, M['gld'], 0.9, 32)); GP.append(ring(1006, 566, 20, sgn * 28.7, M['gld'], 0.6, 28))
        GP.append(line([(1006, 534), (1006, 598)], sgn * 28.7, M['gld'], 0.6)); GP.append(line([(974, 566), (1038, 566)], sgn * 28.7, M['gld'], 0.6))
    return J('Magazine', p)

GRIP = [(1120, 470), (1186, 470), (1206, 560), (1196, 590), (1160, 590), (1146, 520)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 22.0, 7.0), 0.5, 1), M['slv'])]
    for sgn in (1, -1): p += stars((1152, 500, 1192, 570), sgn, sgn * 21.6, 71 + (sgn > 0), 5)
    return J('Grip', p)

def build_stock():                                        # skeleton stock w/ constellation plate, carbon cheek, butt pad
    p = [mat(bevel(cprism('Stock', cp([(1206, 372), (1300, 372), (1330, 384), (1332, 510), (1306, 518), (1256, 510), (1210, 470)], 10), 26.0, 8.0), 0.5, 1), M['slv'])]
    through(p[0], rrect(1236, 448, 1290, 496, 10), ch=1.0, hw=40)
    p.append(mat(bevel(cprism('bp', cp(rrect(1318, 380, 1340, 516, 6), 1), 30.0, 5.0), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        p.append(PL([(1220, 380), (1310, 380), (1316, 440), (1230, 440)], sgn, 26.0, M['slv'], 1.0, 0.3)); p += stars((1228, 386, 1306, 434), sgn, sgn * 27.4, 75 + (sgn > 0), 8)
        p.append(PL([(1250, 500), (1318, 500), (1318, 512), (1256, 512)], sgn, 26.0, M['tar'], 0.8, 0.2))
    return J('Stock', [q for q in p if q])

TRG = [(1112, 472), (1124, 472), (1126, 496), (1118, 512), (1110, 508), (1116, 492)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = build_body(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Frame'] = build_frame()
    O['Magazine'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['stl'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(1120, 404, 1150, 420, 5), 0.6), 52.0, 2.0), 0.2, 1), M['stl'])
    O['GlassTubes'] = join('GlassTubes', TUBE_OBJS['g']); O['GlowArcTubes'] = join('GlowArcTubes', TUBE_OBJS['a'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values():
        if o and o.type == 'MESH': o.data.transform(Matrix.Scale(1.12, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1118, 474), 'RecoilBolt': P3(1135, 412), 'Magazine': P3(1006, 522)})

run(build_all, 'gsx')
