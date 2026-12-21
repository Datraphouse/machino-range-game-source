# GOD RAY - Mythic celestial lightning ray rifle (showcase kit). Ref: Mythic Grade/God Ray.jpg (3/4 side, de-sheared 0.05, grid
# refs/myth/gry_grid.png, 0.74 mm/px, bore V 390, muzzle left). Parts: black grille front block; gunmetal body w/ gold top plate +
# constellation panel; see-through main glass lightning chamber; engraved spinning drum (SpinCore) w/ glowing glass slots; receiver
# w/ ribbed coil, glass slot, gem plate, scroll plate; long gold rail; glass holo plate sight + green fibre rear sight; gold lower
# rail plate + star-chart underbody; carbon strut loop carrying a big glass energy canister w/ gold band + metal end caps; carbon
# grip; collared rear tube + carbon C-stock w/ gold plate. Glass chambers get live lightning in game (TUBEDEF gry).
# ELECTRIC ACCELERATOR - Mythic engraved arc SMG (showcase detail kit). Ref: Mythic Grade/Electric Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'gry', 'assets_leg_gry', 'gry.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 390, 0.74
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Receiver', 'Optic', 'GlowVents', 'GlowLens', 'SpinCore', 'RecoilBolt', 'GlassTubes', 'GlowArcTubes'], 'lower': ['Frame', 'Canister', 'Trigger'], 'attach': ['Stock', 'Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9211)

def materials():
    base_materials()
    M['slv'] = wornH('gry_slv', '#3c4046', '#2e3238', metal=1.0, rough=0.26, wear='#9aa0a8', edge=1.6, scratch=0.8, dirt=0.5, seed=92111)
    M['tar'] = wornH('gry_cf', '#16181c', '#22252a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#40d8ff', 0.5); energy('vg', '#30e8ff', 3.4); energy('cy', '#1a6878', 0.35); energy('tp', '#e0fcff', 3.2); energy('gem', '#30e8ff', 1.4); energy('amy', '#30ff80', 2.0)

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
def glass(name, u0, u1, v, r, arcs_r=1.0, ns=3):            # glass chamber + arc filaments (static) - live lightning added in game
    pts = tpts([(u0, v, 0), ((u0 + u1) / 2, v, 0), (u1, v, 0)], 16)
    g = mat(tube_path('GlassTube', pts, r, M['cy'], 20), M['cy'])
    arcs = []
    for k in range(ns):
        random.seed(k * 7 + int(u0))
        arcs.append(mat(tube_path('GlowArcT', [(p[0], p[1] + random.uniform(-0.6, 0.6) * r, p[2] + random.uniform(-0.6, 0.6) * r) for p in tpts([(u0 + 4, v, 0), (u1 - 4, v, 0)], 18)], arcs_r, M['tp'], 5), M['tp']))
    return g, arcs

def build_body():                                         # front block w/ grille, gold top plate w/ constellations, main glass chamber, cradle
    p = [mat(oloft('Body', ostep(24, 470, 246, 452, 40.0, 12.0, 10.0, 34.0, 242, 456), crown=0.6, sh=0.42), M['slv'])]
    through(p[0], rrect(112, 352, 444, 446, 30), ch=1.0, hw=80)
    p.append(mat(bevel(cprism('fb', cp([(24, 268), (104, 262), (110, 460), (30, 462)], 6), 42.0, 8.0), 0.5, 1), M['blk']))
    for k in range(7): pocket(p[-1], rrect(34, 300 + k * 20, 96, 310 + k * 20, 4), 42.0, 3.0, (1, -1), 0.4)
    for sgn in (1, -1):
        p.append(PL([(80, 268), (450, 268), (470, 290), (430, 350), (100, 350), (80, 330)], sgn, 40.0, M['gld'], 1.2, 0.3))
        p.append(PL([(116, 280), (424, 280), (408, 338), (126, 338)], sgn, 41.2, M['blk'], 0.8, 0.2))
        p += stars((132, 288, 400, 332), sgn, sgn * 42.2, 3 + (sgn > 0), 18)
        p += scrolls((84, 452, 470, 470), sgn, sgn * 34.2, 5 + (sgn > 0), 2, 13) if False else []
        p += dscrews([(450, 300)], sgn, 41.2, 1.4, M['gld'], 0.8)
    g, a = glass('main', 112, 444, 398, 30.0, 1.0, 3)
    TUBE_OBJS.setdefault('g', []).append(g); TUBE_OBJS.setdefault('a', []).extend(a)
    for u in (114, 442): p.append(mat(bevel(plathe('gc', [(X(u - 6), 0), (X(u - 6), 34.0), (X(u + 6), 34.0), (X(u + 6), 0)], 24, Z(398), 0.0), 0.5, 1), M['slv']))
    return J('Body', [q for q in p if q])

def build_drum():                                         # engraved spinning drum with glowing glass slots
    zc = Z(386); p = [mat(bevel(plathe('SpinCore', [(X(446), 20.0), (X(446), 44.0), (X(454), 48.0), (X(630), 48.0), (X(638), 44.0), (X(638), 20.0)], 32, zc, 0.0), 0.6, 1), M['slv'])]
    for u in (470, 540, 612): p.append(mat(bevel(plathe('dr', [(X(u - 6), 47.0), (X(u - 6), 50.0), (X(u + 6), 50.0), (X(u + 6), 47.0)], 32, zc, 0.0), 0.4, 1), M['gld']))
    for k in range(6):
        a = k * math.pi / 3
        for (u0, u1) in ((480, 534), (548, 604)):
            GP.append(mat(tube_path('ds', [(X(u0), 48.2 * math.sin(a), zc + 48.2 * math.cos(a)), (X(u1), 48.2 * math.sin(a), zc + 48.2 * math.cos(a))], 4.5, M['vg'], 8), M['vg']))
    return J('SpinCore', p)

RC = [(630, 246, 470, 38.0), (660, 240, 474, 40.0), (900, 270, 470, 36.0), (930, 290, 460, 32.0)]
def build_receiver():
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 12.0, 10.0) for u, vt, vb, hw in RC], crown=0.6, sh=0.42), M['slv'])]
    for sgn in (1, -1):
        p.append(PL(rrect(470, 270, 640, 298, 6), sgn, 40.0, M['blk'], 0.8, 0.2)) if False else None
        p.append(PL(rrect(696, 384, 760, 430, 8), sgn, 40.0, M['gld'], 1.0, 0.3)); p.append(gem(728, 407, sgn * 41.6, M['gem'], 9))
        p.append(PL(rrect(780, 356, 880, 410, 6), sgn, 40.0, M['gld'], 1.0, 0.3)); p += scrolls((786, 362, 874, 404), sgn, sgn * 41.4, 15 + (sgn > 0), 2, 13)
        GL.append(mat(bevel(cprism('sw', cp(rrect(700, 348, 782, 372, 10), 0.3), 0.6, 0.1, sgn * 40.4), 0.1, 1), M['cy']))
        GP.append(mat(bevel(cprism('swg', cp(rrect(706, 354, 776, 366, 6), 0.3), 0.6, 0.1, sgn * 40.8), 0.1, 1), M['vg']))
        p.append(PL([(676, 262), (836, 262), (836, 340), (676, 340)], sgn, 40.0, M['gld'], 1.2, 0.3))
        p += scrolls((684, 268, 828, 334), sgn, sgn * 41.4, 41 + (sgn > 0), 3, 13)
        p.append(PL([(700, 436), (840, 436), (840, 470), (700, 470)], sgn, 40.0, M['gld'], 1.0, 0.3))
        p += stars((706, 440, 834, 466), sgn, sgn * 41.4, 45 + (sgn > 0), 6)
        p.append(PL(rrect(840, 280, 900, 470, 6), sgn, 36.0, M['blk'], 1.2, 0.3))
        p += dscrews([(860, 300), (880, 450)], sgn, 37.2, 1.3, M['gld'], 0.7)
    for k in range(8): p.append(mat(bevel(plathe('cl', [(X(714 + k * 14), 0), (X(714 + k * 14), 22.0 if k % 2 else 25.0), (X(728.5 + k * 14), 22.0 if k % 2 else 25.0), (X(728.5 + k * 14), 0)], 24, Z(320), 0.0), 0.3, 1), M['slv'] if k % 2 else M['gld']))
    p.append(drail(90, 770, 236, 14.0, M['gld'], 50, 5.0))
    return J('Receiver', [q for q in p if q])

def build_optic():                                        # glass holo plate w/ reticle + rear peep sight
    p = [mat(bevel(cprism('Optic', cp([(492, 238), (592, 238), (592, 226), (560, 216), (512, 216)], 3), 18.0, 5.0), 0.4, 1), M['slv'])]
    GL.append(mat(bevel(cprism('hp', cp([(506, 222), (572, 222), (576, 130), (564, 116), (514, 116), (504, 130)], 6), 1.6, 0.3, 0.0), 0.2, 1), M['lens']))
    for sgn in (1, -1):
        GP.append(ring(540, 170, 22, sgn * 1.6, M['vg'], 0.5, 24)); GP.append(ring(540, 170, 12, sgn * 1.6, M['vg'], 0.4, 20))
        GP.append(line([(512, 170), (568, 170)], sgn * 1.6, M['vg'], 0.35)); GP.append(line([(540, 140), (540, 200)], sgn * 1.6, M['vg'], 0.35))
    p.append(mat(bevel(cprism('rs', cp([(612, 240), (680, 240), (680, 214), (660, 196), (630, 196), (612, 214)], 3), 14.0, 4.0), 0.4, 1), M['gld']))
    p.append(mat(bevel(cprism('rp', cp(rrect(628, 178, 646, 200, 3), 1), 4.0, 1.0), 0.3, 1), M['blk'])); GP.append(blob('fo', 637, 182, 4.6, 2.2, 1.0, 2.2, M['amy'], 8))
    return J('Optic', p)

def build_frame():                                        # lower gold rail plate, underbody plate, carbon strut loop that carries the canister
    p = [mat(bevel(cprism('Frame', cp([(40, 452), (480, 452), (560, 480), (712, 490), (712, 540), (560, 540), (480, 500), (60, 500), (40, 480)], 8), 30.0, 7.0), 0.5, 1), M['slv'])]
    p.append(mat(bevel(cprism('st', cp([(540, 520), (600, 520), (600, 620), (900, 600), (910, 640), (560, 660), (540, 640)], 8), 22.0, 6.0), 0.5, 1), M['tar']))
    p.append(mat(bevel(cprism('cr', cp([(540, 640), (900, 626), (906, 650), (560, 666)], 4), 30.0, 6.0), 0.5, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL([(60, 472), (470, 470), (556, 498), (704, 500), (704, 530), (560, 530), (470, 494), (60, 494)], sgn, 30.0, M['gld'], 1.2, 0.3))
        p += stars((570, 502, 690, 526), sgn, sgn * 31.4, 21 + (sgn > 0), 8)
        GP.append(line([(586, 600), (610, 576), (634, 600), (610, 624), (586, 600)], sgn * 22.6, M['gld'], 0.6))
        p += dscrews([(496, 484), (650, 520)], sgn, 31.4, 1.5, M['gld'], 0.8)
    return J('Frame', [q for q in p if q])

def build_canister():                                     # big under-slung glass energy canister w/ gold band, metal end caps, cradle plate
    zc = Z(716); p = []
    p.append(mat(bevel(plathe('Canister', [(X(506), 0), (X(506), 26.0), (X(520), 44.0), (X(572), 54.0), (X(586), 54.0), (X(586), 0)], 28, zc, 0.0), 0.6, 1), M['slv']))
    p.append(mat(bevel(plathe('ce', [(X(880), 0), (X(880), 54.0), (X(910), 54.0), (X(944), 36.0), (X(946), 0)], 28, zc, 0.0), 0.6, 1), M['slv']))
    p.append(mat(bevel(plathe('cb', [(X(700), 52.0), (X(700), 57.0), (X(736), 57.0), (X(736), 52.0)], 28, zc, 0.0), 0.4, 1), M['gld']))
    p.append(mat(bevel(cprism('cp', cp([(556, 760), (860, 750), (860, 772), (566, 786)], 4), 26.0, 5.0), 0.4, 1), M['slv']))
    for k in range(3): GP.append(mat(bevel(cprism('cl', [(X(518) + 4 * math.cos(a * math.pi / 6), Z(690 + k * 24) + 4 * math.sin(a * math.pi / 6)) for a in range(12)], 1.0, 0.0, 40.0 - k * 4), 0.2, 1), M['vg']))
    g, a = glass('can', 584, 882, 716, 52.0, 1.4, 4)
    TUBE_OBJS.setdefault('g', []).append(g); TUBE_OBJS.setdefault('a', []).extend(a)
    return J('Canister', p)

GRIP = [(770, 446), (870, 446), (896, 600), (850, 624), (804, 520)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 24.0, 8.0), 0.5, 1), M['tar'])]
    p.append(mat(bevel(cprism('tg', cp([(690, 470), (780, 470), (780, 486), (700, 492)], 3), 12.0, 3.0), 0.4, 1), M['slv']))
    return J('Grip', p)

def build_stock():                                        # rear collared tube + carbon C-stock w/ gold diagonal plate
    p = [mat(bevel(plathe('Stock', [(X(924), 0), (X(924), 22.0), (X(1000), 22.0), (X(1000), 0)], 20, Z(320), 0.0), 0.4, 1), M['slv'])]
    for u in (940, 984): p.append(mat(bevel(plathe('sc', [(X(u - 8), 21.0), (X(u - 8), 25.0), (X(u + 8), 25.0), (X(u + 8), 21.0)], 20, Z(320), 0.0), 0.4, 1), M['gld']))
    p.append(mat(bevel(cprism('sf', cp([(996, 300), (1100, 296), (1130, 320), (1110, 520), (1050, 560), (900, 640), (880, 600), (1030, 510), (1040, 360), (996, 350)], 12), 26.0, 8.0), 0.5, 1), M['tar']))
    p.append(mat(bevel(cprism('sb', cp([(990, 296), (1050, 296), (1050, 350), (990, 350)], 4), 24.0, 5.0), 0.4, 1), M['gld']))
    for sgn in (1, -1):
        p.append(PL([(910, 600), (1040, 520), (1050, 540), (920, 620)], sgn, 26.0, M['gld'], 1.0, 0.3))
        p += scrolls((960, 556, 1030, 586), sgn, sgn * 27.4, 31 + (sgn > 0), 2, 13) if False else []
    return J('Stock', [q for q in p if q])

TRG = [(762, 446), (776, 446), (778, 470), (770, 488), (762, 484), (768, 468)]
def build_all():
    materials()
    O = {}
    O['Body'] = build_body(); O['SpinCore'] = build_drum(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Frame'] = build_frame()
    O['Canister'] = build_canister(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(800, 296, 830, 316, 4), 0.6), 30.0, 2.0), 0.2, 1), M['gld'])
    O['GlassTubes'] = join('GlassTubes', TUBE_OBJS['g']); O['GlowArcTubes'] = join('GlowArcTubes', TUBE_OBJS['a'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values():
        if o and o.type == 'MESH': o.data.transform(Matrix.Scale(1.12, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(769, 448), 'RecoilBolt': P3(815, 306), 'SpinCore': P3(542, 386)})

run(build_all, 'gry')
