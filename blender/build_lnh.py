# LIONHUNTER - Mythic engraved marksman rifle (showcase kit). Ref: Mythic Grade/Lionhunter.jpg (3/4 side, de-sheared 0.06, grid
# refs/myth/lnh_grid.png, 0.88 mm/px, bore V 390, muzzle left). Parts: gold suppressor w/ ORIGINAL spiral-vine engraving + bands + knurled
# collar; twin barrel rods w/ gold wraps; gas block; dark-wood handguard w/ steel rails, blue glow slots, carved chevron plates; steel
# receiver w/ wood panel + ORIGINAL gold lion-head medallion (ref text 'SILENT CADENCE' replaced by own 'LIONHUNTER'); carbon magwell;
# engraved steel 20-rd mag; scope w/ blue lens, gold rings, turret; ring trigger guard; wood grip w/ stipple; skeleton stock + emblem.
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
GID, ASSETS, GLB = 'lnh', 'assets_leg_lnh', 'lnh.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 390, 0.88
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Receiver', 'Optic', 'GlowVents', 'GlowLens'], 'lower': ['Muzzle', 'Frame', 'Magazine', 'Trigger', 'RecoilBolt'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9271)

def materials():
    base_materials()
    M['slv'] = wornH('lnh_stl', '#3a3c40', '#2c2e32', metal=1.0, rough=0.3, wear='#9a9ea6', edge=1.6, scratch=1.0, dirt=0.6, seed=92611)
    M['eng'] = M['slv']
    M['wd'] = wornH('lnh_wd', '#3e1416', '#2a0c0e', metal=0.0, rough=0.42, wear='#8a4a30', edge=1.2, scratch=0.5, dirt=0.6, seed=92614)
    M['red'] = wornH('lnh_red', '#7a1018', '#5a0a10', metal=0.4, rough=0.3, wear='#c04048', edge=1.0, scratch=0.4, dirt=0.3, seed=92615)
    M['tar'] = wornH('lnh_cf', '#16171a', '#22242a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#2a30ff', 0.9); energy('vg', '#5a50ff', 3.0); energy('cy', '#3a30d0', 1.6); energy('tp', '#ff4030', 3.0); energy('gem', '#30e8ff', 1.4); energy('amy', '#30ff80', 2.0)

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





def build_muzzle():                       # gold suppressor: banded can w/ own spiral-vine engraving wrapped around it, knurled collar; twin barrel rods + gold wraps, gas block
    zc = Z(390); R = 30.0
    p = [mat(bevel(plathe('Muzzle', [(X(36), 8.0), (X(36), R - 3), (X(44), R), (X(392), R), (X(398), R - 2), (X(398), 8.0)], 28, zc, 0.0), 0.6, 1), M['gld'])]
    for u in (44, 56, 380): p.append(mat(bevel(plathe('bd', [(X(u), 0), (X(u), R + 1.2), (X(u + 6), R + 1.2), (X(u + 6), 0)], 28, zc, 0.0), 0.3, 1), M['brz']))
    for k in range(6):                                                           # vines: helices + counter-helices with curl leaves
        a0 = k * math.pi / 3; sg = 1 if k % 2 == 0 else -1
        pts = [Vector((X(66 + t * 5.0), (R + 0.3) * math.sin(a0 + sg * t * 0.09), zc + (R + 0.3) * math.cos(a0 + sg * t * 0.09))) for t in range(63)]
        p.append(mat(tube_path('vn', pts, 0.9, M['brz'], 5), M['brz']))
        for t in range(6, 60, 9):
            a = a0 + sg * t * 0.09; u = 66 + t * 5.0
            cur = [Vector((X(u + 6 * math.cos(q) * 1.0), (R + 0.3) * math.sin(a + 0.12 * math.sin(q)), zc + (R + 0.3) * math.cos(a + 0.12 * math.sin(q)))) for q in [i * 0.5 for i in range(11)]]
            p.append(mat(tube_path('lf', cur, 0.6, M['brz'], 4), M['brz']))
    p.append(mat(bevel(plathe('col', [(X(398), 0), (X(398), 24.0), (X(446), 24.0), (X(446), 0)], 24, zc, 0.0), 0.5, 1), M['gld']))
    for u in range(402, 444, 5): p.append(mat(bevel(plathe('kn', [(X(u), 0), (X(u), 25.2), (X(u + 2), 25.2), (X(u + 2), 0)], 24, zc, 0.0), 0.2, 1), M['brz']))
    for (vv, r) in ((382, 9.0), (420, 7.0)):
        p.append(mat(bevel(plathe('rod', [(X(444), 0), (X(444), r), (X(548), r), (X(548), 0)], 14, Z(vv), 0.0), 0.3, 1), M['slv']))
        p.append(mat(tube_path('wr', [Vector((X(490 + t * 0.6), (r + 0.6) * math.sin(t * 0.35), Z(vv) + (r + 0.6) * math.cos(t * 0.35))) for t in range(90)], 0.9, M['gld'], 5), M['gld']))
    p.append(mat(bevel(cprism('gb', cp([(458, 360), (488, 360), (488, 432), (458, 432)], 4), 18.0, 4.0), 0.5, 1), M['blk']))
    return J('Muzzle', p)

HG = [(546, 352, 462, 30.0), (600, 348, 468, 34.0), (980, 346, 472, 36.0), (1000, 346, 470, 34.0)]
def build_body():                         # wood handguard: steel top rail, blue glow slots, steel side rail, carved wood chevron plates w/ gold rims
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 22.0, 16.0) for u, vt, vb, hw in HG], crown=0.74, sh=0.45), M['wd'])]
    for (u0, u1) in ((590, 670), (684, 772), (786, 862), (876, 990)):
        pocket(p[0], rrect(u0, 370, u1, 390, 8), 36.0, 8.0, (1, -1), 0.6)
        for sgn in (1, -1): GP.append(mat(bevel(cprism('bs', cp(rrect(u0 + 4, 373, u1 - 4, 387, 6), 0.3), 1.0, 0.3, sgn * 28.6), 0.1, 1), M['vg']))
    for (u0, u1, t) in ((556, 1000, 28.0), (570, 990, 22.0)): p.append(mat(bevel(cprism('tr', cp(rrect(u0, 340 + (28 - t) * 0.3, u1, 352, 3), 1), t, 4.0), 0.5, 1), M['slv']))
    p.append(drail(560, 1000, 334, 16.0, M['slv'], 22, 4.0))
    for sgn in (1, -1):
        p.append(PL(rrect(592, 396, 742, 434, 4), sgn, 34.0, M['slv'], 3.0, 0.8))
        for k in range(7): p.append(mat(bevel(cprism('sr', cp(rrect(600 + k * 20, 398, 610 + k * 20, 432, 1), 0.3), 2.0, 0.4, sgn * 37.0), 0.2, 1), M['slv']))
        for k, u in enumerate((760, 846, 932)):
            cv = [(u, 400), (u + 72, 400), (u + 36, 440)]
            p.append(PL(cv, sgn, 35.0, M['slv'], 1.4, 0.4)); p.append(line(cv + [cv[0]], sgn * 35.9, M['gld'], 0.6))
        p.append(PL(rrect(560, 444, 990, 462, 3), sgn, 34.0, M['blk'], 1.0, 0.3))
        p += dscrews([(752, 410), (580, 452), (980, 452)], sgn, 34.4, 2.2, M['gld'], 1.0)
        p.append(mat(textw('LIONHUNTER', 92.0, 860, Z(454), sgn, lambda x, z: 35.2, 0.15), M['gld']))
    return J('Body', [q for q in p if q])

def lion(cx, cy, r, y, m):                # original stylised lion-head medallion: disc, sun-ray mane, face shield, brow + muzzle
    out = [mat(bevel(cprism('ld', cp([(cx + r * math.cos(k * math.pi / 8), cy + r * math.sin(k * math.pi / 8)) for k in range(16)], 0.3), 1.6, 0.4, y), 0.2, 1), m)]
    sgn = 1 if y > 0 else -1
    for k in range(14):
        a = k * 2 * math.pi / 14
        out.append(mat(bevel(cprism('mr', cp([(cx + r * 0.5 * math.cos(a - 0.15), cy + r * 0.5 * math.sin(a - 0.15)), (cx + r * 0.95 * math.cos(a), cy + r * 0.95 * math.sin(a)), (cx + r * 0.5 * math.cos(a + 0.15), cy + r * 0.5 * math.sin(a + 0.15))], 0.2), 1.0, 0.3, y + sgn * 1.4), 0.1, 1), m))
    out.append(mat(bevel(cprism('fc', cp([(cx - r * 0.35, cy - r * 0.3), (cx + r * 0.35, cy - r * 0.3), (cx + r * 0.25, cy + r * 0.3), (cx, cy + r * 0.48), (cx - r * 0.25, cy + r * 0.3)], 0.3), 1.6, 0.4, y + sgn * 1.6), 0.15, 1), m))
    out.append(line([(cx - r * 0.25, cy - r * 0.1), (cx - r * 0.08, cy - r * 0.04)], y + sgn * 3.4, M['brz'], 0.5)); out.append(line([(cx + r * 0.25, cy - r * 0.1), (cx + r * 0.08, cy - r * 0.04)], y + sgn * 3.4, M['brz'], 0.5))
    out.append(line([(cx - r * 0.1, cy + r * 0.25), (cx, cy + r * 0.34), (cx + r * 0.1, cy + r * 0.25)], y + sgn * 3.4, M['brz'], 0.5))
    return out

RC = [(996, 344, 470, 36.0), (1100, 346, 470, 38.0), (1196, 352, 462, 34.0)]
def build_receiver():                     # steel receiver w/ wood side panel, gold lion medallion, gold bolt slot, carbon magwell lower, scope mount
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 22.0, 16.0) for u, vt, vb, hw in RC], crown=0.74, sh=0.45), M['slv'])]
    p.append(drail(1000, 1170, 334, 16.0, M['slv'], 9, 4.0))
    p.append(mat(oloft('lw', [(X(u), Z(vt), Z(vb), hw, 10.0, 14.0) for u, vt, vb, hw in [(770, 446, 494, 28.0), (1080, 446, 498, 30.0)]], crown=0.9, sh=0.5), M['tar']))
    for sgn in (1, -1):
        p.append(PL([(1000, 360), (1180, 360), (1190, 440), (1000, 440)], sgn, 37.0, M['wd'], 1.6, 0.5))
        p += lion(1040, 398, 26, sgn * 38.8, M['gld'])
        p.append(PL(rrect(1110, 420, 1180, 432, 3), sgn, 38.2, M['gld'], 1.2, 0.3))
        p += dscrews([(1010, 368), (1172, 368), (1010, 432), (1172, 432)], sgn, 38.8, 2.0, M['gld'], 0.9)
        for k in range(8): p.append(mat(bevel(cprism('cf', cp(rrect(800 + k * 32, 456, 822 + k * 32, 486, 3), 0.4), 1.0, 0.3, sgn * 29.6), 0.1, 1), M['blk']))
    return J('Receiver', [q for q in p if q])

def build_optic():                        # scope: tube, objective bell w/ blue lens, eyepiece, turret + gold rings, mount
    zc = Z(316); p = [mat(bevel(plathe('Optic', [(X(944), 0), (X(944), 22.0), (X(990), 22.0), (X(1004), 15.0), (X(1140), 15.0), (X(1150), 19.0), (X(1172), 19.0), (X(1172), 0)], 24, zc, 0.0), 0.6, 1), M['slv'])]
    for u in (958, 986, 1148): p.append(mat(bevel(plathe('gr', [(X(u), 0), (X(u), 22.8 if u < 1000 else 19.8), (X(u + 4), 22.8 if u < 1000 else 19.8), (X(u + 4), 0)], 24, zc, 0.0), 0.2, 1), M['gld']))
    GL.append(mat(bevel(plathe('ob', [(X(942), 0), (X(942), 19.0), (X(944), 19.0), (X(944), 0)], 24, zc, 0.0), 0.2, 1), M['lens']))
    t = mat(bevel(plathe('tur', [(0.0, 0), (0.0, 10.0), (18.0, 10.0), (18.0, 0)], 16, 0.0, 0.0), 0.5, 1), M['slv']); t.rotation_euler = (0, -math.pi / 2, 0); t.location = (X(1070), 0.0, zc + 13.0); p.append(t)
    t = mat(bevel(plathe('tc', [(0.0, 0), (0.0, 11.0), (3.0, 11.0), (3.0, 0)], 16, 0.0, 0.0), 0.3, 1), M['gld']); t.rotation_euler = (0, -math.pi / 2, 0); t.location = (X(1070), 0.0, zc + 30.0); p.append(t)
    for u in (1030, 1110):
        p.append(mat(bevel(cprism('rg', cp(rrect(u - 10, 300, u + 10, 344, 4), 0.6), 18.0, 3.0), 0.4, 1), M['slv']))
        p.append(mat(bevel(plathe('rr', [(X(u - 8), 0), (X(u - 8), 17.0), (X(u + 8), 17.0), (X(u + 8), 0)], 24, zc, 0.0), 0.3, 1), M['gld']))
    return J('Optic', p)

def build_frame():                        # round trigger-guard ring + gold trigger housing
    p = [mat(bevel(plathe('Frame', [(-9.0, 15.0), (-9.0, 21.0), (9.0, 21.0), (9.0, 15.0)], 24, 0.0, 0.0), 0.5, 1), M['slv'])]
    p[0].rotation_euler = (math.pi / 2, 0, math.pi / 2); p[0].rotation_euler = (0, 0, 0)
    o = p[0]; o.data.transform(Matrix.Rotation(math.pi / 2, 4, 'Z') @ Matrix.Rotation(math.pi / 2, 4, 'X')); o.location = (X(1100), 0.0, Z(476))
    p.append(mat(bevel(cprism('fh', cp(rrect(1076, 456, 1124, 470, 3), 1), 16.0, 3.0), 0.4, 1), M['slv']))
    return J('Frame', p)

GRIP = [(1120, 468), (1176, 468), (1190, 510), (1212, 556), (1196, 578), (1160, 574), (1140, 530)]
def build_grip():                         # wood grip w/ black stipple panel
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 24.0, 9.0), 0.6, 1), M['wd'])]
    for sgn in (1, -1):
        p.append(PL([(1150, 500), (1180, 498), (1196, 548), (1180, 562), (1164, 540)], sgn, 22.0, M['tar'], 1.4, 0.4))
        for k in range(6): p.append(mat(bevel(cprism('st', cp(rrect(1158 + (k % 2) * 10, 506 + k * 8, 1166 + (k % 2) * 10, 510 + k * 8, 1), 0.2), 0.8, 0.2, sgn * 23.2), 0.1, 1), M['blk']))
    return J('Grip', p)

def build_stock():                        # skeleton stock: wood cheek block w/ gold lion emblem, steel strut + toe, butt pad
    p = [mat(bevel(cprism('Stock', cp([(1180, 366), (1300, 372), (1324, 380), (1324, 414), (1200, 420), (1180, 404)], 8), 26.0, 10.0), 0.6, 1), M['wd'])]
    p.append(mat(bevel(cprism('st', cp([(1196, 420), (1214, 420), (1320, 486), (1320, 500), (1296, 500), (1196, 440)], 4), 20.0, 5.0), 0.5, 1), M['slv']))
    p.append(mat(bevel(cprism('bp', cp(rrect(1316, 374, 1346, 504, 8), 1), 28.0, 6.0), 0.5, 1), M['blk']))
    for sgn in (1, -1):
        p += lion(1262, 392, 18, sgn * 27.0, M['gld'])
        p += dscrews([(1200, 380), (1300, 386)], sgn, 26.0, 1.8, M['gld'], 0.8)
    return J('Stock', [q for q in p if q])

TRG = [(1094, 464), (1104, 464), (1106, 484), (1098, 494), (1094, 490), (1098, 480)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = build_body(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Magazine'] = mat(bevel(cprism('Magazine', cp([(962, 494), (1066, 494), (1062, 600), (1056, 612), (966, 612), (962, 600)], 6), 22.0, 6.0), 0.6, 1), M['slv'])
    mg = []
    for sgn in (1, -1):
        mg.append(PL(rrect(1000, 504, 1058, 590, 6), sgn, 22.0, M['blk'], 1.0, 0.3)); mg += scrolls((1004, 508, 1054, 586), sgn, sgn * 23.2, 2711 + (sgn > 0), 3, 22)
        for k in range(4): mg.append(mat(bevel(cprism('mr', cp(rrect(970 + k * 8, 600, 974 + k * 8, 610, 1), 0.2), 1.0, 0.3, sgn * 22.0), 0.1, 1), M['slv']))
    O['Magazine'] = J('Magazine', [O['Magazine']] + [q for q in mg if q])
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(1116, 420, 1176, 430, 3), 0.6), 78.0, 2.0), 0.2, 1), M['gld'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for k in ('Body', 'Receiver', 'Stock', 'Grip', 'Magazine', 'Frame', 'GlowVents', 'RecoilBolt'): O[k].data.transform(Matrix.Scale(1.35, 4, (0, 1, 0)))   # chunky chassis
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1098, 466), 'RecoilBolt': P3(1146, 425), 'Magazine': P3(1014, 496)})

run(build_all, 'lnh')
