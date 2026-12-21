# JUMPING JACKRABBIT - Mythic purple bullpup (showcase kit). Ref: Mythic Grade/Jumping Jackrabbit.jpg (3/4 side, de-sheared 0.12,
# grid refs/myth/jjr_grid.png, 0.56 mm/px, bore V 385, muzzle left). Parts: bronze 3-port brake + barrel, gas block w/ rabbit-ear
# front sight; rounded purple front body w/ engraved side panel (ORIGINAL leaping-hare emblem + scrollwork - the ref's cartoon
# character art and name plate are not copied); textured ribs; bullpup receiver w/ ported bronze bolt + spring windows, runic
# engraving, bronze 'JACKRABBIT' plate; boxy red-dot w/ status screen; D-guard frame; grip; brass-plated mag w/ hare emblem; butt pad.
# ELECTRIC ACCELERATOR - Mythic engraved arc SMG (showcase detail kit). Ref: Mythic Grade/Electric Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'jjr', 'assets_leg_jjr', 'jjr.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 385, 0.56
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Receiver', 'Optic', 'GlowVents', 'GlowLens', 'SpinCore'], 'lower': ['Muzzle', 'Frame', 'Magazine', 'Trigger', 'RecoilBolt'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9241)

def materials():
    base_materials()
    M['slv'] = wornH('jjr_pur', '#5a3c9a', '#4a3088', metal=0.15, rough=0.5, wear='#8a72c8', edge=1.0, scratch=0.4, dirt=0.4, seed=92411)
    M['brz'] = wornH('jjr_brz', '#8a5a3a', '#6e4428', metal=1.0, rough=0.34, wear='#d0a080', edge=1.6, scratch=0.8, dirt=0.6, seed=92412)
    M['eng'] = wornH('jjr_eng', '#8a8494', '#6a6474', metal=0.9, rough=0.35, wear='#c8c2d2', edge=1.4, scratch=0.6, dirt=0.7, seed=92413)
    M['tar'] = wornH('jjr_tex', '#4a3082', '#553a90', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#ff2a20', 0.9); energy('vg', '#60c8ff', 1.6); energy('cy', '#203850', 0.4); energy('tp', '#ff4030', 3.0); energy('gem', '#30e8ff', 1.4); energy('amy', '#30ff80', 2.0)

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



def hare(cx, cy, s, y, m):                                   # original leaping-hare silhouette (own design): body, head, long ears, legs
    out = []
    body = [(cx - 40 * s, cy + 6 * s), (cx - 20 * s, cy - 10 * s), (cx + 10 * s, cy - 14 * s), (cx + 30 * s, cy - 22 * s), (cx + 40 * s, cy - 18 * s),
            (cx + 34 * s, cy - 8 * s), (cx + 18 * s, cy + 2 * s), (cx - 10 * s, cy + 10 * s), (cx - 34 * s, cy + 14 * s)]
    out.append(mat(bevel(cprism('hb', cp(body, 0.3), 1.0, 0.3, y), 0.1, 1), m))
    for ex in (0, 7):
        out.append(mat(bevel(cprism('he', cp([(cx + (30 + ex) * s, cy - 20 * s), (cx + (24 + ex) * s, cy - 52 * s), (cx + (30 + ex) * s, cy - 54 * s), (cx + (36 + ex) * s, cy - 22 * s)], 0.3), 1.0, 0.3, y), 0.1, 1), m))
    out.append(line([(cx - 34 * s, cy + 12 * s), (cx - 58 * s, cy + 26 * s), (cx - 66 * s, cy + 22 * s)], y, m, 0.9))
    out.append(line([(cx + 12 * s, cy), (cx + 26 * s, cy + 18 * s), (cx + 40 * s, cy + 22 * s)], y, m, 0.9))
    return out

def build_muzzle():                                       # bronze 3-port brake, bronze barrel, gas block w/ rabbit-ear front sight + upper rod
    zc = Z(385); p = [mat(bevel(plathe('Muzzle', [(X(36), 16.0), (X(36), 34.0), (X(44), 36.0), (X(250), 36.0), (X(250), 16.0)], 24, zc, 0.0), 0.8, 1), M['brz'])]
    for (u0, u1) in ((70, 108), (128, 166), (186, 222)): through(p[0], rrect(u0, 340, u1, 430, 12), ch=0.8, hw=60)
    p.append(mat(bevel(plathe('bar', [(X(246), 0), (X(246), 26.0), (X(446), 26.0), (X(446), 0)], 20, Z(410), 0.0), 0.5, 1), M['brz']))
    p.append(mat(bevel(plathe('rod', [(X(300), 0), (X(300), 12.0), (X(440), 12.0), (X(440), 0)], 16, Z(305), 0.0), 0.4, 1), M['brz']))
    p.append(mat(bevel(cprism('gb', cp([(250, 280), (330, 280), (330, 480), (300, 492), (250, 480)], 4), 22.0, 4.0), 0.5, 1), M['brz']))
    for sgn in (1, -1):
        p += dscrews([(268, 300), (310, 330), (268, 460)], sgn, 22.3, 1.6, M['brz'], 0.8)
        p.append(PL(rrect(262, 380, 322, 400, 4), sgn, 22.0, M['brz'], 1.0, 0.3))
    for (ox, lean) in ((0, -0.1), (40, 0.12)):                                 # rabbit ears (front sight wings)
        p.append(mat(bevel(cprism('ear', cp([(256 + ox, 282), (246 + ox + lean * 100, 210), (252 + ox + lean * 120, 160), (272 + ox + lean * 120, 168), (290 + ox + lean * 100, 226), (286 + ox, 282)], 2), 4.0, 1.4, (ox - 20) * 0.08), 0.4, 1), M['brz']))
        p.append(mat(bevel(cprism('eari', cp([(262 + ox, 270), (256 + ox + lean * 100, 214), (262 + ox + lean * 115, 180), (272 + ox + lean * 112, 184), (280 + ox + lean * 100, 228), (278 + ox, 270)], 2), 1.0, 0.3, (ox - 20) * 0.08 + 4.6), 0.1, 1), M['eng']))
    return J('Muzzle', p)

FB = [(338, 290, 600, 44.0), (380, 258, 618, 48.0), (790, 256, 612, 50.0), (806, 262, 600, 48.0)]
def build_body():                                         # front body: rounded nose, engraved side panel w/ original hare emblem + scrollwork, textured ribs
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 40.0, 40.0) for u, vt, vb, hw in FB], crown=0.88, sh=0.4), M['slv'])]
    for sgn in (1, -1):
        p.append(PL(rrect(434, 300, 796, 522, 10), sgn, 48.0, M['eng'], 1.4, 0.4))
        p.append(PL(rrect(446, 312, 784, 510, 6), sgn, 49.4, M['slv'], 0.6, 0.2))
        p += scrolls((450, 316, 780, 506), sgn, sgn * 50.2, 111 + (sgn > 0), 5, 22)
        p += hare(624, 418, 1.7, sgn * 50.4, M['eng'])
        for k in range(10): p.append(mat(bevel(cprism('rib', cp(rrect(480 + k * 22, 556, 492 + k * 22, 586, 4), 0.5), 1.4, 0.4, sgn * 45.8), 0.2, 1), M['tar']))
        p += dscrews([(452, 540), (770, 540)], sgn, 48.8, 2.0, M['brz'], 0.9)
    for (u0, u1, t) in ((380, 790, 34.0), (420, 760, 26.0), (470, 720, 18.0)):          # stepped top spine (3 layers)
        p.append(mat(bevel(cprism('ts', cp(rrect(u0, 248 - (34 - t) * 0.22, u1, 262, 4), 1), t, 4.0), 0.5, 1), M['slv']))
    for u in (400, 430, 800):                                                             # transverse bands / seams
        p.append(mat(bevel(cprism('bd', cp(rrect(u, 262, u + 10, 600, 3), 0.6), 50.6, 2.0), 0.3, 1), M['tar']))
    return J('Body', [q for q in p if q])

RC = [(796, 254, 600, 46.0), (1060, 290, 600, 44.0), (1110, 330, 600, 42.0), (1366, 350, 640, 38.0)]
def build_receiver():                                     # bullpup receiver/stock: bronze ported bolt window, spring window, runic engraving, bronze name plate
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 36.0, 36.0) for u, vt, vb, hw in RC], crown=0.88, sh=0.4), M['slv'])]
    for (u0, u1) in ((818, 952), (958, 1078)): pocket(p[0], rrect(u0, 380, u1, 472, 14), 44.0, 26.0, (1, -1), 0.8)
    for (u0, u1, t, v) in ((796, 1056, 36.0, 286), (806, 1046, 28.0, 280)):                # stepped rail riser
        p.append(mat(bevel(cprism('rr', cp(rrect(u0, v, u1, v + 12, 3), 1), t, 4.0), 0.5, 1), M['slv']))
    p.append(drail(790, 1052, 270, 16.0, M['slv'], 14, 4.0))
    for sgn in (1, -1):
        p.append(PL(rrect(1094, 402, 1330, 478, 10), sgn, 42.0, M['brz'], 2.0, 0.6))
        p.append(mat(textw('JACKRABBIT', 108.0, 1212, Z(452), sgn, lambda x, z: 44.0, 0.15), M['blk']))
        p += dscrews([(1104, 412), (1320, 412), (1104, 468), (1320, 468)], sgn, 44.2, 1.6, M['brz'], 0.8)
        p.append(PL(rrect(1240, 500, 1340, 620, 10), sgn, 38.0, M['tar'], 1.0, 0.3))
        p += dscrews([(830, 520), (1090, 520)], sgn, 44.6, 2.2, M['slv'], 1.0)
        p.append(PL(rrect(840, 500, 884, 514, 4), sgn, 44.0, M['brz'], 1.6, 0.4)); p.append(PL(rrect(936, 496, 980, 516, 6), sgn, 44.0, M['brz'], 2.0, 0.5))
    for (u0, u1, t) in ((1100, 1360, 30.0), (1140, 1330, 22.0), (1180, 1300, 14.0)):     # stepped stock comb
        p.append(mat(bevel(cprism('sc', cp(rrect(u0, 334 - (30 - t) * 0.3, u1, 352, 4), 1), t, 4.0), 0.5, 1), M['slv']))
    for u in (1080, 1236, 1346):
        p.append(mat(bevel(cprism('rb', cp(rrect(u, 352, u + 10, 600, 3), 0.6), 44.6, 2.0), 0.3, 1), M['tar']))
    p.append(mat(bevel(plathe('gr', [(X(954), 0), (X(954), 4.0), (X(1082), 4.0), (X(1082), 0)], 12, Z(424), 0.0), 0.2, 1), M['brz']))   # spring guide rod
    for k in range(2): p.append(mat(tube_path('spr', [(X(966 + i * 4.5), (6 - k * 12) * 1.0 + 4 * math.sin(i * 1.4), Z(424) + 9 * math.cos(i * 1.4)) for i in range(24)], 3.2, M['brz'], 6), M['brz']))
    return J('Receiver', [q for q in p if q])

def build_bolt():                                         # bronze ported bolt carrier seen through the front window (spins on fire)
    zc = Z(426); p = [mat(bevel(plathe('SpinCore', [(X(822), 0), (X(822), 34.0), (X(948), 34.0), (X(948), 0)], 20, zc, 0.0), 0.6, 1), M['brz'])]
    for k in range(4):
        for a in (0.0, math.pi):
            p.append(mat(bevel(plathe('ph', [(X(850 + k * 22 - 6), 0), (X(850 + k * 22 - 6), 7.0), (X(850 + k * 22 + 6), 7.0), (X(850 + k * 22 + 6), 0)], 12, zc + 30 * math.cos(a), 30 * math.sin(a) if False else 0.0), 0.2, 1), M['blk']))
    return J('SpinCore', p)

def build_optic():                                        # boxy red-dot: hood, red lens, side status screen, mount + clamp knob
    p = [mat(bevel(cprism('Optic', cp([(806, 160), (986, 160), (990, 270), (806, 270)], 10), 34.0, 7.0), 0.6, 1), M['slv'])]
    p.append(mat(bevel(cprism('om', cp([(840, 266), (970, 266), (970, 292), (840, 292)], 4), 26.0, 5.0), 0.5, 1), M['slv']))
    GL.append(mat(bevel(cprism('rl', cp(rrect(822, 168, 896, 226, 10), 0.3), 32.0, 1.0), 0.2, 1), M['lens']))
    for sgn in (1, -1):
        GL.append(mat(bevel(cprism('scr', cp(rrect(904, 180, 976, 236, 4), 0.3), 0.6, 0.1, sgn * 34.4), 0.1, 1), M['cy']))
        for k in range(4): GP.append(line([(910, 192 + k * 10), (966 - k * 6, 192 + k * 10)], sgn * 34.9, M['vg'], 0.6))
        p += dscrews([(920, 276)], sgn, 26.6, 2.6, M['slv'], 1.0)
    return J('Optic', p)

def build_frame():                                        # big D trigger guard loop + lower frame
    p = [mat(bevel(cprism('Frame', cp([(730, 596), (1000, 596), (1000, 640), (990, 812), (870, 826), (840, 820), (800, 720), (760, 640)], 10), 22.0, 6.0), 0.6, 1), M['slv'])]
    through(p[0], [(790, 640), (890, 640), (900, 780), (850, 790), (820, 720)], ch=1.0, hw=40)
    return J('Frame', p)

GRIP = [(880, 560), (1000, 560), (1006, 700), (1014, 790), (960, 790), (936, 700), (900, 620)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 12), 24.0, 7.0), 0.6, 1), M['slv'])]
    for sgn in (1, -1): p.append(PL([(920, 590), (990, 590), (996, 760), (958, 760), (930, 680)], sgn, 24.0, M['tar'], 1.0, 0.3))
    return J('Grip', p)

def build_mag():                                          # mag w/ brass plate + original leaping-hare emblem + scroll border
    p = [mat(bevel(cprism('Magazine', cp([(1046, 590), (1220, 590), (1214, 800), (1040, 780)], 6), 26.0, 6.0), 0.6, 1), M['slv'])]
    for sgn in (1, -1):
        p.append(PL(rrect(1100, 590, 1214, 780, 6), sgn, 26.0, M['gld'], 1.4, 0.4))
        p += scrolls((1106, 596, 1208, 618), sgn, sgn * 27.6, 121 + (sgn > 0), 2, 22); p += scrolls((1106, 752, 1208, 774), sgn, sgn * 27.6, 123 + (sgn > 0), 2, 22)
        p += hare(1156, 690, 1.0, sgn * 27.8, M['brz'])
    return J('Magazine', p)

def build_stock():                                        # butt pad
    p = [mat(bevel(cprism('Stock', cp(rrect(1352, 346, 1376, 646, 8), 1), 40.0, 6.0), 0.5, 1), M['blk'])]
    return J('Stock', p)

TRG = [(838, 516), (858, 516), (866, 556), (860, 602), (848, 602), (850, 556)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = build_body(); O['Receiver'] = build_receiver(); O['SpinCore'] = build_bolt(); O['Optic'] = build_optic()
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Magazine'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['brz'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(1084, 368, 1104, 380, 4), 0.6), 54.0, 2.0), 0.2, 1), M['brz'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(848, 518), 'RecoilBolt': P3(1094, 374), 'SpinCore': P3(885, 426), 'Magazine': P3(1130, 592)})

run(build_all, 'jjr')
