# HALLELUJAH - Mythic gilded holy-fire revolver (showcase kit). Ref: Mythic Grade/Hallelujah.jpg (3/4 side, de-sheared 0.2, grid
# refs/myth/hlj_grid.png, 0.45 mm/px, bore V 470, muzzle left). Parts: flared gold muzzle shroud w/ glowing slot; tall steel barrel
# shroud w/ glowing top windows + a through-cut side channel of glowing glyph bars on gold inlays, gold scroll panels; top strap,
# gold rear sight + glowing cross front sight; glowing cylinder (steel drum, amber flutes, gold rings, lit chamber ports) in an
# engraved frame window; hammer + gold gear stack; trigger guard; bone grip w/ gold medallion panel + steel backstrap.
# ELECTRIC ACCELERATOR - Mythic engraved arc SMG (showcase detail kit). Ref: Mythic Grade/Electric Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'hlj', 'assets_leg_hlj', 'hlj.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 450, 0.45
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Muzzle', 'GlowVents', 'GlowLens', 'SpinCore'], 'lower': ['Frame', 'Trigger', 'RecoilBolt'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9231)

def materials():
    base_materials()
    M['slv'] = wornH('hlj_slv', '#5a5e64', '#4a4e54', metal=1.0, rough=0.3, wear='#b4b8be', edge=1.8, scratch=1.0, dirt=0.7, seed=92311)
    M['bone'] = wornH('hlj_bone', '#c8bc98', '#a89a72', metal=0.0, rough=0.55, wear='#e8e0c8', edge=1.2, scratch=0.5, dirt=0.9, seed=92312)
    M['tar'] = wornH('hlj_cf', '#16181c', '#22252a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#ffd890', 0.6); energy('vg', '#ff9a20', 3.6); energy('cy', '#ff7a10', 1.4); energy('tp', '#ffe8b0', 3.2); energy('gem', '#ffb030', 1.4); energy('amy', '#fff0c0', 3.0)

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



def build_muzzle():                                       # flared gold muzzle shroud w/ glowing slot + engraved rim
    zc = Z(470); p = [mat(bevel(plathe('Muzzle', [(X(190), 18.0), (X(190), 46.0), (X(206), 50.0), (X(270), 48.0), (X(300), 42.0), (X(300), 18.0)], 10, zc, 0.0), 0.8, 1), M['gld'])]
    p.append(mat(bevel(plathe('mb', [(X(184), 0), (X(184), 18.0), (X(196), 18.0), (X(196), 0)], 16, zc, 0.0), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        GP.append(mat(bevel(cprism('ms', cp(rrect(224, 430, 236, 486, 5), 0.3), 1.0, 0.2, sgn * 47.8), 0.1, 1), M['vg']))
        p += scrolls((248, 400, 296, 540), sgn, sgn * 47.0, 81 + (sgn > 0), 2, 26)
    return J('Muzzle', p)

BS = [(240, 356, 545, 30.0), (600, 380, 548, 30.0), (690, 352, 556, 32.0), (770, 352, 560, 34.0)]
def build_body():                                         # barrel shroud: top windows, side through-cut channel w/ glowing glyph bars, gold scroll panels, top strap
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 9.0, 8.0) for u, vt, vb, hw in BS], crown=0.6, sh=0.42), M['slv'])]
    for (u0, u1) in ((368, 456), (526, 600)):
        p.append(mat(bevel(cprism('tw', cp(rrect(u0, 366, u1, 392, 8), 0.4), 20.0, 2.0), 0.3, 1), M['blk']))
        GL.append(mat(bevel(cprism('twg', cp(rrect(u0 + 4, 370, u1 - 4, 388, 6), 0.3), 18.0, 1.0), 0.1, 1), M['cy']))
    for sgn in (1, -1):
        p.append(PL([(320, 430), (700, 430), (730, 470), (700, 510), (330, 510), (310, 470)], sgn, 30.0, M['blk'], 1.6, 0.4))
        for (u0, u1, v) in ((346, 420, 452), (440, 520, 470), (540, 640, 452), (560, 700, 490), (380, 470, 494), (650, 700, 466)):
            GP.append(mat(bevel(cprism('gb', cp(rrect(u0, v - 5, u1, v + 5, 4), 0.3), 1.2, 0.2, sgn * 30.6), 0.1, 1), M['vg']))
            p.append(mat(bevel(cprism('gi', cp(rrect(u0 - 3, v - 8, u1 + 3, v + 8, 6), 0.4), 0.8, 0.2, sgn * 30.4), 0.1, 1), M['gld']))
        p.append(PL([(500, 400), (640, 394), (720, 362), (770, 362), (770, 420), (700, 430), (500, 424)], sgn, 30.0, M['gld'], 1.0, 0.3))
        p += scrolls((510, 398, 764, 426), sgn, sgn * 31.4, 85 + (sgn > 0), 4, 26)
        p.append(PL([(300, 514), (720, 518), (740, 544), (300, 540)], sgn, 30.0, M['gld'], 1.0, 0.3))
        p += scrolls((310, 518, 716, 538), sgn, sgn * 31.4, 87 + (sgn > 0), 5, 26)
        p += scrolls((300, 368, 330, 530), sgn, sgn * 31.4, 89 + (sgn > 0), 2, 26)
    p.append(mat(bevel(cprism('ts', cp([(700, 352), (940, 356), (940, 380), (700, 376)], 4), 22.0, 4.0), 0.4, 1), M['slv']))
    p.append(mat(bevel(cprism('rsg', cp(rrect(910, 384, 990, 440, 6), 1), 16.0, 3.0), 0.4, 1), M['gld']))
    return J('Body', [q for q in p if q])

def build_cyl():                                          # glowing cylinder: steel drum w/ amber flutes, gold rings, glowing chamber ports
    zc = Z(480); p = [mat(bevel(plathe('SpinCore', [(X(796), 18.0), (X(796), 56.0), (X(806), 62.0), (X(930), 62.0), (X(940), 56.0), (X(940), 18.0)], 24, zc, 0.0), 0.8, 1), M['slv'])]
    for u in (812, 924): p.append(mat(bevel(plathe('cr', [(X(u - 5), 60.0), (X(u - 5), 64.0), (X(u + 5), 64.0), (X(u + 5), 60.0)], 24, zc, 0.0), 0.4, 1), M['gld']))
    for k in range(6):
        a = k * math.pi / 3 + 0.3
        GP.append(mat(tube_path('cf', [(X(826), 62.6 * math.sin(a), zc + 62.6 * math.cos(a)), (X(860), 62.6 * math.sin(a + 0.25), zc + 62.6 * math.cos(a + 0.25)), (X(910), 62.6 * math.sin(a), zc + 62.6 * math.cos(a))], 5.0, M['vg'], 8), M['vg']))
        GL.append(mat(bevel(plathe('cp', [(X(940), 0), (X(940), 9.0), (X(944), 9.0), (X(944), 0)], 12, zc + 36 * math.cos(a), 36 * math.sin(a)), 0.2, 1), M['cy']))
    return J('SpinCore', p)

def build_frame():                                        # engraved frame around the cylinder window, hammer + gear stack, trigger guard
    p = [mat(bevel(cprism('Frame', [(X(u), Z(v)) for u, v in _cr([(760, 380), (900, 378), (962, 384), (1010, 430), (1034, 490), (1046, 560), (1010, 594), (940, 606), (860, 610), (760, 560)], 4)], 26.0, 7.0), 0.6, 1), M['slv'])]
    through(p[0], rrect(800, 410, 940, 556, 30), ch=1.0, hw=40)
    for sgn in (1, -1):
        p += scrolls((766, 386, 800, 556), sgn, sgn * 27.4, 91 + (sgn > 0), 3, 26)
        p += scrolls((940, 470, 1030, 590), sgn, sgn * 27.4, 93 + (sgn > 0), 3, 26)
        p.append(PL([(770, 560), (900, 600), (840, 610), (770, 590)], sgn, 26.0, M['gld'], 1.0, 0.3))
        for (u, v, r) in ((972, 520, 22), (1000, 540, 14), (990, 500, 10)):
            p.append(mat(bevel(cprism('gr', [(X(u) + (r if i % 2 else r * 0.8) * MMPX * math.cos(i * math.pi / 8), Z(v) + (r if i % 2 else r * 0.8) * MMPX * math.sin(i * math.pi / 8)) for i in range(16)], 1.6, 0.3, sgn * 27.6), 0.2, 1), M['gld']))
    p.append(mat(bevel(cprism('tgd', cp([(880, 600), (960, 600), (960, 690), (900, 690), (880, 650)], 4), 10.0, 3.0), 0.4, 1), M['slv']))
    through(p[-1], rrect(896, 610, 946, 676, 18), ch=0.8, hw=20)
    return J('Frame', [q for q in p if q])

def _cr(P, n=6):                                         # closed Catmull-Rom through the control points -> smooth curved outline
    out = []
    for i in range(len(P)):
        p0, p1, p2, p3 = P[i - 1], P[i], P[(i + 1) % len(P)], P[(i + 2) % len(P)]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out
# ref grip: backstrap rises in a rounded hump behind the hammer, palm swell bulges rearward, front strap is concave (finger
# curve) under the guard, butt flares and is cut at an angle - traced off hlj_grid.png
GRIP = _cr([(950, 578), (1004, 556), (1050, 572), (1072, 616), (1080, 662), (1100, 712), (1140, 760), (1176, 800), (1182, 840),
            (1150, 866), (1108, 866), (1074, 838), (1042, 790), (1012, 734), (984, 676), (958, 624)], 5)   # banana: top drops steep, lower half kicks rearward; backstrap hump
def build_grip():                                         # bone grip w/ gold medallion + scroll panel, curved steel backstrap
    p = [mat(bevel(cprism('Grip', [(X(u), Z(v)) for u, v in GRIP], 22.0, 7.0), 0.6, 1), M['bone'])]
    for sgn in (1, -1):
        p.append(PL(_cr([(1006, 646), (1044, 640), (1070, 700), (1124, 776), (1150, 818), (1128, 840), (1090, 812), (1046, 752), (1018, 694)], 3), sgn, 22.0, M['gld'], 1.0, 0.3))
        p.append(gem(1076, 744, sgn * 23.6, M['gld'], 16)); p += scrolls((1030, 660, 1120, 820), sgn, sgn * 23.4, 95 + (sgn > 0), 3, 26)
    bs = _cr([(1004, 560), (1048, 570), (1074, 616), (1084, 664), (1106, 712), (1146, 758), (1180, 800), (1168, 810), (1132, 772), (1090, 724), (1068, 672), (1056, 624), (1030, 584)], 3)
    p.append(mat(bevel(cprism('bs', [(X(u), Z(v)) for u, v in bs], 18.0, 3.0), 0.4, 1), M['slv']))
    return J('Grip', p)

TRG = [(912, 606), (926, 606), (932, 640), (922, 660), (914, 654), (918, 632)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = build_body(); O['SpinCore'] = build_cyl(); O['Frame'] = build_frame(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp([(990, 440), (1030, 460), (1020, 476), (984, 470)], 0.6), 8.0, 2.0), 0.2, 1), M['slv'])   # hammer
    GP.append(mat(bevel(cprism('fsx', cp([(900, 326), (914, 326), (914, 340), (928, 340), (928, 352), (914, 352), (914, 360), (900, 360), (900, 352), (886, 352), (886, 340), (900, 340)], 0.3), 3.0, 0.4), 0.1, 1), M['amy']))
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(919, 608), 'RecoilBolt': P3(990, 470), 'SpinCore': P3(868, 480)})

run(build_all, 'hlj')
