# MAGMA CANNON - Mythic volcanic pump shotgun-cannon (showcase kit). Ref: Mythic Grade/Magma Cannon.jpg (3/4 side, de-sheared 0.03,
# grid refs/myth/mgc_grid.png, 0.78 mm/px, bore V 330, muzzle left). Parts: steel nose block w/ twin bores + glowing lip + flame horn;
# steel barrel housing w/ 4 flame windows + stepped top; rock-clad lower body (chamfered rock chunks over a lava glow plate = cracks);
# vent panel w/ 5 glow slots; under vent box w/ coil slots; rock pump; receiver w/ glowing core chamber + 3 pressure caps + rail fins;
# own 'MAGMA' glyph text (ref runes not copied); bronze grip; rock stock w/ steel butt rim. Vent fire added in game (FIREDEF).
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
GID, ASSETS, GLB = 'mgc', 'assets_leg_mgc', 'mgc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 330, 0.78
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Receiver', 'Optic', 'GlowVents', 'GlowLens', 'SpinCore'], 'lower': ['Muzzle', 'Frame', 'Pump', 'Trigger', 'Magazine'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9291)

def materials():
    base_materials()
    M['slv'] = wornH('mgc_stl', '#5a5450', '#3c3a3e', metal=1.0, rough=0.34, wear='#c0a080', edge=1.6, scratch=1.0, dirt=0.6, seed=92611)
    M['eng'] = M['slv']
    M['wd'] = wornH('mgc_rock', '#1e1c1c', '#2c2828', metal=0.0, rough=0.78, wear='#5a5250', edge=1.2, scratch=0.5, dirt=0.6, seed=92614)
    M['red'] = wornH('mgc_red', '#7a1018', '#5a0a10', metal=0.4, rough=0.3, wear='#c04048', edge=1.0, scratch=0.4, dirt=0.3, seed=92615)
    M['tar'] = wornH('mgc_cf', '#16171a', '#22242a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#ff8a20', 3.0); energy('vg', '#ff4a08', 2.4); energy('cy', '#ff7010', 2.6); energy('tp', '#ff4030', 3.0); energy('gem', '#30e8ff', 1.4); energy('amy', '#30ff80', 2.0)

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






def rocks(box, sgn, y0, seed, cell=34, rise=(3.0, 8.0), keep=None):   # jittered-grid rock chunks w/ chamfered facets; lava glow plate underneath shows in the cracks
    random.seed(seed); u0, v0, u1, v1 = box; out = []
    GP.append(mat(bevel(cprism('lv', cp(rrect(u0 + 6, v0 + 6, u1 - 6, v1 - 6, 4), 0.3), 1.0, 0.2, sgn * (y0 + 0.4)), 0.1, 1), M['vg']))
    nu = max(1, int((u1 - u0) / cell)); nv = max(1, int((v1 - v0) / cell)); du = (u1 - u0) / nu; dv = (v1 - v0) / nv
    for i in range(nu):
        for j in range(nv):
            cu = u0 + (i + 0.5) * du + random.uniform(-0.15, 0.15) * du; cv = v0 + (j + 0.5) * dv + random.uniform(-0.15, 0.15) * dv
            if keep and not keep(cu, cv): continue
            n = random.choice((5, 6, 7)); a0 = random.uniform(0, 6.28)
            pts = [(min(u1 - 1, max(u0 + 1, cu + du * 0.64 * random.uniform(0.85, 1.1) * math.cos(a0 + k * 6.283 / n))), min(v1 - 1, max(v0 + 1, cv + dv * 0.64 * random.uniform(0.85, 1.1) * math.sin(a0 + k * 6.283 / n)))) for k in range(n)]
            t = random.uniform(*rise)
            out.append(mat(bevel(cprism('rk', cp(pts, 0.4), t, t * 0.45, sgn * (y0 + 1.0)), 0.3, 1), M['wd']))
    return out

def build_muzzle():                       # steel nose block: twin bores, glowing lip, flame-tip horn
    p = [mat(bevel(cprism('Muzzle', cp([(70, 282), (200, 290), (200, 480), (140, 480), (70, 400)], 8), 60.0, 14.0), 0.6, 1), M['slv'])]
    for sgn in (1, -1): through(p[0], rrect(150, 420, 190, 470, 6), ch=1.0, hw=40)
    for vv in (330, 380):
        b = mat(bevel(plathe('bo', [(X(66), 0), (X(66), 14.0), (X(76), 14.0), (X(76), 0)], 18, Z(vv), 0.0), 0.3, 1), M['tar']); p.append(b)
        GP.append(mat(bevel(plathe('bl', [(X(64), 13.0), (X(64), 17.0), (X(68), 17.0), (X(68), 13.0)], 18, Z(vv), 0.0), 0.2, 1), M['vg']))
    GL.append(mat(bevel(cprism('ft', cp([(70, 270), (110, 258), (122, 280), (100, 296), (72, 296)], 3), 30.0, 6.0), 0.4, 1), M['lens']))
    for sgn in (1, -1): p += dscrews([(130, 360), (170, 340)], sgn, 59.6, 2.4, M['slv'], 1.0)
    return J('Muzzle', p)

def build_body():                         # top steel barrel housing w/ 4 flame windows, rock-clad lower body w/ lava cracks + runes, vent panel
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 24.0, 18.0) for u, vt, vb, hw in [(196, 288, 410, 30.0), (450, 282, 420, 32.0), (700, 276, 420, 34.0)]], crown=0.74, sh=0.45), M['slv'])]
    for (u0, u1) in ((212, 300), (344, 440), (472, 564), (594, 680)):
        pocket(p[0], rrect(u0, 314, u1, 360, 6), 40.0, 14.0, (1, -1), 0.8)
        GP.append(mat(bevel(cprism('fw', cp(rrect(u0 + 2, 316, u1 - 2, 358, 5), 0.3), 46.0, 0.3), 0.1, 1), M['cy']))
    for (u0, u1, t) in ((200, 700, 26.0), (230, 680, 18.0), (260, 660, 10.0)): p.append(mat(bevel(cprism('tp', cp(rrect(u0, 276 - (26 - t) * 0.5, u1, 290, 3), 1), t, 3.0), 0.4, 1), M['slv']))
    rk = mat(oloft('rb', [(X(u), Z(vt), Z(vb), hw, 22.0, 18.0) for u, vt, vb, hw in [(130, 470, 660, 34.0), (260, 400, 600, 38.0), (600, 370, 560, 40.0), (880, 360, 520, 38.0)]], crown=0.7, sh=0.5), M['tar']); p.append(rk)
    for sgn in (1, -1):
        p += rocks((236, 372, 880, 556), sgn, 37.0, 2911 + (sgn > 0), 36, keep=lambda u, v: not (240 < u < 404 and 412 < v < 524) and not (488 < u < 704 and v > 500))
        p += rocks((134, 476, 256, 600), sgn, 33.0, 2921 + (sgn > 0), 30)
        p.append(PL(rrect(240, 412, 404, 524, 6), sgn, 38.0, M['slv'], 3.0, 1.0))
        for k in range(5): pocket(p[-1], rrect(280 + k * 24, 440, 290 + k * 24, 494, 3), 41.5, 2.5, (sgn,), 0.4); GP.append(mat(bevel(cprism('vs', cp(rrect(281 + k * 24, 441, 289 + k * 24, 493, 2), 0.2), 1.0, 0.2, sgn * 39.4), 0.1, 1), M['cy']))
        p += dscrews([(252, 420), (392, 420), (252, 516), (392, 516)], sgn, 41.0, 2.4, M['slv'], 1.0)
        rn = runes((620, 448, 870, 466), sgn, sgn * 40.4, 2931 + (sgn > 0)) if 'runes' in globals() else []
        p += rn
    return J('Body', [q for q in p if q])

def build_frame():                        # under vent box w/ glowing coil slots
    p = [mat(bevel(cprism('Frame', cp(rrect(488, 500, 704, 562, 8), 2), 56.0, 10.0), 0.6, 1), M['slv'])]
    for k in range(4):
        for sgn in (1, -1): GP.append(mat(bevel(cprism('cs', cp(rrect(530 + k * 40, 518, 552 + k * 40, 546, 3), 0.3), 1.0, 0.3, sgn * 56.2), 0.1, 1), M['vg']))
        for j in range(5): p.append(mat(bevel(cprism('cr', cp(rrect(530 + k * 40, 520 + j * 6, 552 + k * 40, 522 + j * 6, 1), 0.2), 58.0, 0.5), 0.1, 1), M['brz']))
    return J('Frame', p)

def build_receiver():                     # steel receiver: core chamber w/ 3 pressure caps, top rail w/ fins, rune plate, side slot
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 24.0, 18.0) for u, vt, vb, hw in [(690, 266, 450, 36.0), (900, 262, 456, 40.0), (1100, 272, 440, 38.0)]], crown=0.72, sh=0.45), M['slv'])]
    pocket(p[0], rrect(892, 344, 1040, 440, 10), 44.0, 16.0, (1, -1), 0.8)
    for (u0, u1, t) in ((610, 1010, 22.0), (630, 990, 14.0)): p.append(mat(bevel(cprism('rl', cp(rrect(u0, 250 - (22 - t) * 0.5, u1, 268, 3), 1), t, 3.0), 0.4, 1), M['slv']))
    for u in (700, 960, 996): p.append(mat(bevel(cprism('fn', cp([(u - 6, 268), (u + 6, 268), (u + 10, 240), (u + 2, 238)], 0.5), 6.0, 1.5), 0.3, 1), M['brz']))
    for u in (968, 1016, 1058):
        c = mat(bevel(plathe('cap', [(0.0, 0), (0.0, 15.0), (14.0, 15.0), (20.0, 10.0), (20.0, 0)], 20, 0.0, 0.0), 0.5, 1), M['brz']); c.rotation_euler = (math.pi / 2, 0, 0); c.location = (X(u), 34.0, Z(318)); p.append(c)
        c2 = mat(bevel(plathe('cap', [(0.0, 0), (0.0, 15.0), (14.0, 15.0), (20.0, 10.0), (20.0, 0)], 20, 0.0, 0.0), 0.5, 1), M['brz']); c2.rotation_euler = (-math.pi / 2, 0, 0); c2.location = (X(u), -34.0, Z(318)); p.append(c2)
        for y in (49.6, -49.6): GP.append(mat(bevel(cprism('cg', cp([(u + 6 * math.cos(k * 0.785), 318 + 6 * math.sin(k * 0.785)) for k in range(8)], 0.2), 1.0, 0.3, y), 0.1, 1), M['vg']))
    for sgn in (1, -1):
        p.append(PL(rrect(1076, 360, 1170, 388, 4), sgn, 38.0, M['tar'], 1.6, 0.5))
        p.append(mat(textw('MAGMA', 70.0, 1122, Z(374), sgn, lambda x, z: 39.8, 0.15), M['vg']))
        p.append(PL(rrect(1086, 308, 1150, 322, 5), sgn, 38.0, M['tar'], 1.4, 0.4)); GP.append(mat(bevel(cprism('sl', cp(rrect(1092, 311, 1144, 319, 3), 0.2), 1.0, 0.2, sgn * 39.6), 0.1, 1), M['vg']))
        p += dscrews([(744, 350), (1060, 336)], sgn, 35.3, 2.2, M['slv'], 1.0)
        for k in range(3): p.append(PL(rrect(704 + k * 8, 380 + k * 6, 880 - k * 8, 446 - k * 6, 4), sgn, 38.0 + k * 1.6, [M['slv'], M['brz'], M['slv']][k], 1.6, 0.4))
    return J('Receiver', [q for q in p if q])

def build_optic():                        # front + rear rail sights
    p = [mat(bevel(cprism('Optic', cp([(684, 250), (700, 250), (724, 232), (716, 228)], 0.6), 8.0, 2.0), 0.3, 1), M['brz'])]
    p.append(mat(bevel(cprism('rs', cp([(950, 250), (962, 250), (962, 236), (950, 236)], 0.6), 12.0, 2.0), 0.3, 1), M['brz']))
    return J('Optic', p)

GRIP = [(1000, 440), (1080, 440), (1100, 500), (1132, 560), (1112, 586), (1066, 584), (1040, 500)]
def build_grip():                         # bronze grip w/ finger grooves + rune band
    p = [mat(bevel(cprism('Grip', cp(GRIP, 12), 30.0, 11.0), 0.6, 1), M['brz'])]
    for sgn in (1, -1):
        for k in range(4): p.append(mat(bevel(cprism('fg', cp(rrect(1048 + k * 6, 500 + k * 20, 1060 + k * 6, 508 + k * 20, 3), 0.3), 2.0, 0.6, sgn * 30.0), 0.2, 1), M['blk']))
        p.append(PL([(1070, 470), (1100, 474), (1118, 548), (1092, 556)], sgn, 30.0, M['tar'], 1.4, 0.4))
    return J('Grip', [q for q in p if q])

def build_stock():                        # rock-clad stock over steel core, steel butt rim
    p = [mat(bevel(cprism('Stock', cp([(1090, 296), (1310, 288), (1330, 300), (1330, 450), (1310, 466), (1170, 466), (1090, 420)], 12), 58.0, 16.0), 0.6, 1), M['tar'])]
    for sgn in (1, -1): p += rocks((1100, 300, 1318, 456), sgn, 57.4, 2941 + (sgn > 0), 32)
    p.append(mat(bevel(cprism('bp', cp(rrect(1322, 296, 1340, 458, 6), 1), 62.0, 6.0), 0.5, 1), M['slv']))
    return J('Stock', [q for q in p if q])

TRG = [(996, 446), (1006, 446), (1010, 470), (1000, 478), (996, 474), (1000, 464)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = build_body(); O['Frame'] = build_frame(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Pump'] = mat(bevel(cprism('Pump', cp(rrect(720, 450, 900, 500, 10), 3), 64.0, 14.0), 0.6, 1), M['tar'])
    for sgn in (1, -1): O['Pump'] = J('Pump', [O['Pump']] + rocks((728, 456, 892, 494), sgn, 63.4, 2951 + (sgn > 0), 28))
    O['Magazine'] = mat(bevel(cprism('Magazine', cp(rrect(910, 436, 1030, 450, 3), 1), 30.0, 3.0), 0.4, 1), M['slv'])
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 5.0, 1.2), 0.2, 1), M['brz'])
    O['SpinCore'] = mat(bevel(plathe('SpinCore', [(X(900), 0), (X(900), 30.0), (X(1034), 30.0), (X(1034), 0)], 20, Z(392), 0.0), 0.4, 1), M['cy'])
    for u in (920, 960, 1000): O['SpinCore'] = J('SpinCore', [O['SpinCore'], mat(bevel(plathe('cb', [(X(u), 0), (X(u), 31.5), (X(u + 8), 31.5), (X(u + 8), 0)], 20, Z(392), 0.0), 0.3, 1), M['slv'])])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1000, 448), 'Pump': P3(810, 475), 'SpinCore': P3(967, 392), 'Magazine': P3(970, 443)})

run(build_all, 'mgc')
