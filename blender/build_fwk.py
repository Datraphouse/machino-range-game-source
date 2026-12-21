# FIREWORKS - Mythic celestial firework launcher (showcase kit). Ref: Mythic Grade/Fireworks.jpg (3/4 side, de-sheared 0.06,
# grid refs/myth/fwk_grid.png, 0.74 mm/px, bore V 370, muzzle left). Parts: crimson octagonal launch tube w/ brass muzzle ring +
# star-wheel (SpinCore), gold trim rails + constellation engraving, see-through window holding a glowing firework rocket; lower
# crimson pump w/ stitched plum leather panel, brass nose cap, amber glow bar; receiver w/ gold glyph panel (triangle, sun,
# hexagon - lit), scrolls, charging slide (RecoilBolt); rail + holo twin-fin sight; gold guard + trigger; crimson pistol grip w/
# leather inlay; angled strut stock w/ carbon panel + upright butt with gold border + stars.
# ELECTRIC ACCELERATOR - Mythic engraved arc SMG (showcase detail kit). Ref: Mythic Grade/Electric Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'fwk', 'assets_leg_fwk', 'fwk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 370, 0.74
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Tube', 'Receiver', 'Optic', 'GlowVents', 'GlowLens', 'SpinCore', 'RecoilBolt'], 'lower': ['Pump', 'Trigger', 'Guard'], 'attach': ['Stock', 'Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9191)

def materials():
    base_materials()
    M['slv'] = wornH('fwk_red', '#8a0e18', '#a01822', metal=0.85, rough=0.18, wear='#d84050', edge=1.2, scratch=0.5, dirt=0.3, seed=91911)
    M['tar'] = wornH('fwk_lth', '#22101e', '#2c1626', metal=0.0, rough=0.55, wear='#5a3a50', edge=0.8, scratch=0.3, dirt=0.4, seed=91816)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d4a848', '#b08830', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#ff7040', 0.6); energy('vg', '#ffa020', 3.6); energy('cy', '#ff6010', 2.0); energy('tp', '#fff0c0', 3.4); energy('gem', '#ffb030', 2.0); energy('amy', '#ff4040', 1.4)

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


def gem(u, v, y, m, s=8):
    return mat(bevel(cprism('gm', [(X(u), Z(v - s)), (X(u + s * 0.7), Z(v)), (X(u), Z(v + s)), (X(u - s * 0.7), Z(v))], abs(y) + 1.5, 0.0, 0.0), 0.3, 1), m) if False else \
        mat(bevel(cprism('gm', cp([(u, v - s), (u + s * 0.7, v), (u, v + s), (u - s * 0.7, v)], 0.3), 2.0, 0.8, y), 0.2, 1), m)


def stars(box, sgn, y, seed, n=14):                      # constellation engraving: star dots joined by fine lines + 4-point stars
    random.seed(seed); u0, v0, u1, v1 = box; out = []; pts = [(random.uniform(u0, u1), random.uniform(v0, v1)) for _ in range(n)]
    pts.sort()
    for i in range(len(pts) - 1):
        if random.random() < 0.7: out.append(line([pts[i], pts[i + 1]], y, M['gld'], 0.3))
    for (u, v) in pts:
        out.append(blob('st', u, v, y, 1.6, 0.5, 1.6, M['gld'], 6))
        if random.random() < 0.35: out += [line([(u - 5, v), (u + 5, v)], y, M['gld'], 0.3), line([(u, v - 5), (u, v + 5)], y, M['gld'], 0.3)]
    return out

TB = [(22, 308, 432, 40.0), (60, 304, 434, 44.0), (300, 302, 432, 44.0), (600, 300, 430, 44.0), (700, 298, 440, 42.0)]
def build_tube():                                        # crimson octagonal launch tube, see-through window with glowing firework rocket
    p = []
    tb = oloft('Tube', [(X(u), Z(vt), Z(vb), hw, 14.0, 12.0) for u, vt, vb, hw in TB], crown=0.6, sh=0.42)
    through(tb, rrect(100, 350, 600, 410, 16), ch=1.0, hw=80)
    p.append(mat(tb, M['slv']))
    p.append(mat(bevel(plathe('mz', [(X(14), 26.0), (X(14), 46.0), (X(24), 48.0), (X(60), 48.0), (X(64), 44.0), (X(64), 26.0)], 28, Z(370), 0.0), 0.6, 1), M['gld']))
    p.append(mat(plathe('mi', [(X(12), 0), (X(12), 27.0), (X(30), 27.0), (X(30), 0)], 24, Z(370), 0.0), M['blk']))
    for u in (80, 610): p.append(band(u - 6, u + 6, 302, 434, 44.0, M['gld'], 1.4, 4.0))
    for sgn in (1, -1):
        p.append(PL(rrect(90, 318, 600, 342, 6), sgn, 40.0, M['gld'], 0.8, 0.2)); p.append(PL(rrect(96, 322, 594, 338, 4), sgn, 40.8, M['slv'], 0.6, 0.2))
        p.append(PL(rrect(90, 414, 690, 426, 4), sgn, 40.0, M['gld'], 0.8, 0.2))
        p += stars((120, 322, 590, 346), sgn, sgn * 41.4, 3 + (sgn > 0), 18)
        p += stars((620, 360, 676, 400), sgn, sgn * 39.6, 7 + (sgn > 0), 8)
        p += scrolls((24, 310, 88, 430), sgn, sgn * 41.0, 11 + (sgn > 0), 2, 13)
        GP.append(line([(330, 412), (400, 352), (470, 404), (520, 360), (580, 400)], sgn * 38.0, M['gld'], 0.8))
    rk = [(X(108), 0), (X(108), 9.0), (X(140), 11.0), (X(300), 11.0), (X(320), 15.0), (X(420), 15.0), (X(440), 11.0), (X(590), 11.0), (X(596), 0)]
    GP.append(mat(plathe('rk', rk, 16, Z(380), 0.0), M['vg']))
    for u in (180, 260, 360, 500): GP.append(mat(plathe('rf', [(X(u - 6), 0), (X(u - 6), 18.0), (X(u + 6), 18.0), (X(u + 6), 0)], 12, Z(380), 0.0), M['tp']))
    p.append(mat(tube_path('rr', [V3(100, 380, 0), V3(600, 380, 0)], 3.0, M['gld'], 8), M['gld']))
    return J('Tube', [q for q in p if q])

def build_pump():                                        # lower crimson pump/fore with dark stitched leather panel + brass nose cap
    p = [mat(oloft('Pump', ostep(34, 590, 426, 508, 36.0, 16.0, 18.0, 34.0, 422, 512), crown=0.6, sh=0.42), M['slv'])]
    p.append(mat(bevel(plathe('nc', [(X(4), 0), (X(4), 16.0), (X(12), 20.0), (X(40), 20.0), (X(40), 0)], 20, Z(450), 0.0), 0.5, 1), M['gld']))
    for u in (150, 250, 350, 450, 560): p.append(band(u - 5, u + 5, 426, 508, 36.0, M['gld'], 1.2, 5.0))
    for sgn in (1, -1):
        p.append(PL([(100, 450), (300, 450), (330, 470), (410, 470), (440, 446), (570, 446), (580, 490), (100, 500)], sgn, 36.0, M['tar'], 1.6, 0.3))
        p.append(line([(104, 456), (298, 456), (328, 476), (412, 476), (442, 452), (566, 452)], sgn * 37.8, M['gld'], 0.35))
        GP.append(mat(bevel(cprism('gs', cp(rrect(530, 426, 690, 446, 6), 0.4), 1.4, 0.4, sgn * 41.0), 0.2, 1), M['vg']))
    return J('Pump', [q for q in p if q])

RC = [(690, 296, 446, 42.0), (720, 290, 452, 44.0), (980, 312, 456, 40.0), (1030, 340, 440, 34.0)]
def build_receiver():
    p = []
    rc = oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 13.0, 11.0) for u, vt, vb, hw in RC], crown=0.6, sh=0.42)
    p.append(mat(rc, M['slv']))
    for sgn in (1, -1):
        p.append(PL([(740, 330), (980, 336), (980, 348), (740, 342)], sgn, 41.0, M['gld'], 0.8, 0.2))
        p.append(PL(rrect(812, 360, 970, 426, 10), sgn, 40.0, M['gld'], 0.8, 0.2)); p.append(PL(rrect(818, 366, 964, 420, 8), sgn, 40.8, M['slv'], 0.6, 0.2))
        y = sgn * 42.2
        GP.append(line([(836, 406), (850, 380), (864, 406), (836, 406)], y, M['vg'], 1.1)); GP.append(line([(850, 380), (850, 406)], y, M['vg'], 0.6))
        GP.append(ring(895, 393, 7, y, M['vg'], 1.0, 16))
        for k in range(8): GP.append(line([(895 + 9 * math.cos(k * math.pi / 4), 393 + 9 * math.sin(k * math.pi / 4)), (895 + 15 * math.cos(k * math.pi / 4), 393 + 15 * math.sin(k * math.pi / 4))], y, M['vg'], 0.8))
        GP.append(line([(943 + 13 * math.cos(k * math.pi / 3 + math.pi / 6), 393 + 13 * math.sin(k * math.pi / 3 + math.pi / 6)) for k in range(7)], y, M['vg'], 1.0))
        GP.append(line([(943 + 13 * math.cos(math.pi / 6), 393 + 13 * math.sin(math.pi / 6)), (943 - 13 * math.cos(math.pi / 6), 393 - 13 * math.sin(math.pi / 6))], y, M['vg'], 0.6))
        p += scrolls((700, 330, 800, 440), sgn, sgn * 42.0, 21 + (sgn > 0), 2, 13)
        p += stars((994, 370, 1010, 410), sgn, sgn * 34.0, 29 + (sgn > 0), 5)
        p.append(mat(bevel(cprism('sl', cp(rrect(696, 426, 746, 438), 2) if False else cp(rrect(696, 424, 746, 438, 6), 1), 2.0, 0.6, sgn * 43.0), 0.3, 1), M['gld']))
    p.append(drail(840, 940, 300, 12.0, M['slv'], 20, 3.0))
    return J('Receiver', [q for q in p if q])

def build_optic():                                       # holo fin sight: gold base + twin translucent orange fins
    p = [mat(bevel(cprism('Optic', cp([(700, 300), (846, 300), (846, 284), (830, 276), (704, 280)], 3), 16.0, 4.0), 0.4, 1), M['gld'])]
    for y in (-6.0, 6.0):
        GL.append(mat(bevel(cprism('fin', cp([(730, 282), (840, 282), (830, 240), (800, 236), (760, 262)], 2), 2.2, 0.4, y), 0.2, 1), M['lens']))
        GP.append(ring(805, 262, 8, y * 1.45, M['vg'], 0.4, 16))
    return J('Optic', p)

def build_guard():
    return J('Guard', [mat(bevel(cprism('Guard', cp([(906, 448), (950, 448), (972, 470), (1000, 470), (996, 490), (960, 494), (930, 470), (906, 466)], 3), 10.0, 3.0), 0.4, 1), M['gld'])])

GRIP = [(960, 440), (1040, 430), (1068, 520), (1104, 574), (1096, 590), (1040, 620), (1010, 610), (1000, 520)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 24.0, 8.0), 0.5, 1), M['slv'])]
    for sgn in (1, -1):
        p.append(PL([(990, 470), (1040, 460), (1060, 590), (1024, 600)], sgn, 24.0, M['tar'], 1.4, 0.3))
        p.append(line([(994, 476), (1036, 466), (1054, 584), (1026, 594), (994, 476)], sgn * 25.6, M['gld'], 0.35))
        p += scrolls((966, 446, 1030, 476), sgn, sgn * 24.6, 41 + (sgn > 0), 2, 13)
    return J('Grip', [q for q in p if q])

def build_stock():                                       # angled strut stock w/ carbon panel + upright butt w/ gold border + stars
    p = [mat(bevel(cprism('Stock', cp([(1000, 330), (1050, 340), (1280, 470), (1300, 540), (1250, 540), (1120, 450), (1020, 420)], 12), 24.0, 8.0), 0.5, 1), M['slv'])]
    p.append(mat(bevel(cprism('bt', cp([(1270, 320), (1360, 316), (1350, 570), (1300, 572), (1290, 470)], 10), 26.0, 8.0), 0.5, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL([(1120, 396), (1260, 476), (1260, 500), (1120, 420)], sgn, 24.0, M['blk'], 1.2, 0.3))
        p.append(line([(1130, 412), (1280, 500)], sgn * 25.4, M['gld'], 0.5))
        p.append(PL([(1300, 326), (1350, 324), (1340, 560), (1310, 560)], sgn, 26.0, M['blk'], 1.2, 0.3))
        p += stars((1312, 340, 1336, 520), sgn, sgn * 27.4, 51 + (sgn > 0), 4)
        p += scrolls((1020, 344, 1080, 412), sgn, sgn * 24.6, 55 + (sgn > 0), 2, 13)
    return J('Stock', [q for q in p if q])

def build_spin():                                        # glowing star-wheel at the muzzle (spins on fire)
    p = [mat(bevel(plathe('SpinCore', [(X(8), 27.0), (X(8), 34.0), (X(14), 34.0), (X(14), 27.0)], 24, Z(370), 0.0), 0.3, 1), M['gld'])]
    return J('SpinCore', p)

TRG = [(936, 448), (950, 448), (954, 472), (944, 490), (936, 486), (942, 470)]
def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Pump'] = build_pump(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Guard'] = build_guard()
    O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['SpinCore'] = build_spin()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(696, 424, 746, 438, 6), 0.6), 44.0, 2.0), 0.2, 1), M['gld'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(943, 450), 'RecoilBolt': P3(721, 431), 'SpinCore': P3(11, 370)})

run(build_all, 'fwk')
