# LITESHOW - Mythic gold engraved SMG (showcase kit). Ref: Mythic Grade/Liteshow.jpg (3/4 side, level, grid refs/myth/lsw_grid.png,
# 0.55 mm/px, bore V 255, muzzle left). Parts: black ported barrel; gold front body w/ dark engraved inlays + gold scrolls, teal crystal
# core window, top loop frame w/ triangular cut-through; big angled gold foregrip w/ carbon finger ribs; black receiver w/ glowing
# ORIGINAL glyphs (eye-in-triangle, sun, compass star - ref slogan text not copied, 'LITESHOW' instead); pearl rear cover; pearl/gold
# pistol grip w/ carbon + engraved inlays holding a black stick mag; gold stock w/ drum bottom + carbon butt; ring post + holo panel.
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
GID, ASSETS, GLB = 'lsw', 'assets_leg_lsw', 'lsw.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 255, 0.55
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
random.seed(9281)

def materials():
    base_materials()
    M['slv'] = wornH('lsw_blk', '#111214', '#1a1b1e', metal=0.5, rough=0.2, wear='#5a5c62', edge=1.6, scratch=1.0, dirt=0.6, seed=92611)
    M['eng'] = M['slv']
    M['wd'] = wornH('lsw_prl', '#e8e2d4', '#f4efe4', metal=0.2, rough=0.18, wear='#ffffff', edge=1.2, scratch=0.5, dirt=0.6, seed=92614)
    M['red'] = wornH('lsw_red', '#7a1018', '#5a0a10', metal=0.4, rough=0.3, wear='#c04048', edge=1.0, scratch=0.4, dirt=0.3, seed=92615)
    M['tar'] = wornH('lsw_cf', '#16171a', '#22242a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#60ffe0', 0.5); energy('vg', '#50ffd8', 2.8); energy('cy', '#10c0a0', 1.8); energy('tp', '#ff4030', 3.0); energy('gem', '#30e8ff', 1.4); energy('amy', '#30ff80', 2.0)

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






def build_muzzle():                       # black barrel w/ ported slot + flared crown
    zc = Z(255); p = [mat(bevel(plathe('Muzzle', [(X(50), 9.0), (X(50), 24.0), (X(60), 22.0), (X(330), 22.0), (X(330), 9.0)], 24, zc, 0.0), 0.5, 1), M['slv'])]
    for sgn in (1, -1): pocket(p[0], rrect(110, 236, 232, 254, 8), 22.0, 6.0, (sgn,), 0.6)
    p.append(mat(bevel(plathe('bore', [(X(48), 0), (X(48), 10.0), (X(52), 10.0), (X(52), 0)], 16, zc, 0.0), 0.2, 1), M['tar']))
    for u in (70, 250, 300): p.append(mat(bevel(plathe('mc', [(X(u), 0), (X(u), 24.5), (X(u + 12), 24.5), (X(u + 12), 0)], 24, zc, 0.0), 0.4, 1), M['slv']))
    return J('Muzzle', p)

FB = [(312, 150, 352, 30.0), (340, 140, 360, 40.0), (600, 140, 350, 44.0), (770, 150, 330, 40.0)]
def build_body():                         # gold front body w/ dark engraved inlay panels + gold scrolls, crystal window, top loop frame
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 26.0, 20.0) for u, vt, vb, hw in FB], crown=0.74, sh=0.45), M['gld'])]
    pocket(p[0], [(366, 228), (640, 248), (650, 296), (372, 296)], 44.0, 14.0, (1, -1), 0.8)
    for sgn in (1, -1):
        for box in ((350, 156, 600, 220), (604, 104, 720, 320), (318, 300, 356, 354)):
            p.append(PL(rrect(*box, 6), sgn, 42.0 if box[0] > 330 else 36.0, M['blk'], 1.0, 0.3))
            p += scrolls((box[0] + 4, box[1] + 4, box[2] - 4, box[3] - 4), sgn, sgn * (43.2 if box[0] > 330 else 37.2), 2811 + box[0] + (sgn > 0), 3, 34)
        p.append(line([(372, 222), (640, 242), (652, 300), (372, 300), (372, 222)], sgn * 44.6, M['gld'], 1.2))
        for k, d in enumerate((45.4, 47.0, 48.6)): p.append(PL([(530 + k * 8, 236 + k * 6), (590 - k * 8, 236 + k * 6), (600 - k * 10, 280 - k * 6), (520 + k * 10, 280 - k * 6)], sgn, d - 1.6, [M['gld'], M['blk'], M['gld']][k], 1.6, 0.5))
        for k in range(14): p.append(mat(bevel(cprism('rb', cp(rrect(372 + k * 26, 312, 384 + k * 26, 340, 2), 0.4), 2.0, 0.5, sgn * 41.4), 0.2, 1), M['gld']))
        p += dscrews([(560, 330), (752, 320)], sgn, 40.0, 2.0, M['gld'], 0.9)
        for k, (u0, v0, u1, v1) in enumerate(((680, 300, 760, 340), (690, 306, 750, 334), (700, 312, 740, 328))): p.append(PL(rrect(u0, v0, u1, v1, 4), sgn, 40.0 + k * 2.2, M['gld'] if k % 2 == 0 else M['blk'], 2.2, 0.6))
        p.append(mat(textw('LITESHOW', 60.0, 470, Z(330), sgn, lambda x, z: 40.7, 0.15), M['blk']))
    for k in range(9):                                                            # glowing crystal strands inside the window
        GP.append(mat(tube_path('cs', [Vector((X(380 + t * 26), (k - 4) * 3.0, Z(266 + 18 * math.sin(t * 0.8 + k) - k * 1.5))) for t in range(11)], 2.0, M['vg'], 6), M['vg']))
    GL.append(mat(bevel(cprism('cw', cp([(370, 232), (642, 250), (648, 296), (372, 296)], 2), 30.0, 1.0), 0.2, 1), M['cy']))
    tb = mat(bevel(cprism('tb', cp([(316, 104), (580, 70), (762, 70), (762, 104), (680, 104), (760, 330), (700, 330), (630, 150), (350, 150), (316, 150)], 6), 26.0, 8.0), 0.6, 1), M['gld'])
    through(tb, [(366, 140), (560, 98), (612, 140)], ch=1.0, hw=40); p.append(tb)
    for (u0, u1, t) in ((330, 760, 30.0), (360, 740, 24.0), (400, 700, 18.0), (440, 660, 12.0), (480, 620, 6.0)): p.append(mat(bevel(cprism('tr', cp(rrect(u0, 64 - (30 - t) * 0.5, u1, 72, 3), 1), t, 3.0), 0.4, 1), M['gld']))
    return J('Body', [q for q in p if q])

def build_frame():                        # big angled gold foregrip w/ carbon finger ribs + engraved inlay
    p = [mat(bevel(cprism('Frame', cp([(480, 340), (660, 340), (740, 560), (730, 600), (690, 646), (610, 640), (560, 470), (490, 380)], 10), 30.0, 15.0), 0.6, 1), M['gld'])]
    for sgn in (1, -1):
        for k in range(5): p.append(PL(rrect(548 + k * 8, 470 + k * 26, 612 + k * 8, 486 + k * 26, 6), sgn, 30.0, M['tar'], 1.6, 0.4))
        for k in range(3): p.append(PL([(500 + k * 10, 352 + k * 6), (650 - k * 8, 352 + k * 6), (660 - k * 8, 400 - k * 4), (530 + k * 10, 400 - k * 4)], sgn, 30.0 + k * 2.0, M['gld'] if k % 2 else M['blk'], 2.0, 0.6))
        p.append(PL([(652, 430), (690, 420), (738, 570), (716, 590)], sgn, 30.0, M['blk'], 1.0, 0.3)); p += scrolls((664, 440, 724, 576), sgn, sgn * 31.2, 2821 + (sgn > 0), 2, 34)
    return J('Frame', [q for q in p if q])

RC = [(760, 128, 330, 38.0), (900, 136, 320, 40.0), (1120, 138, 300, 36.0)]
def build_receiver():                     # black receiver: glowing glyphs (own symbols: eye-in-triangle, sun, compass star), pearl rear cover, carbon top
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 26.0, 20.0) for u, vt, vb, hw in RC], crown=0.74, sh=0.45), M['slv'])]
    for (u0, u1, t) in ((770, 960, 34.0), (790, 940, 26.0), (810, 920, 18.0)): p.append(mat(bevel(cprism('rs', cp(rrect(u0, 120 - (34 - t) * 0.5, u1, 132, 3), 1), t, 3.0), 0.4, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL(rrect(770, 240, 880, 320, 6), sgn, 38.0, M['blk'], 2.4, 0.6)); p.append(PL(rrect(780, 250, 870, 310, 4), sgn, 40.4, M['slv'], 1.4, 0.4))
    p.append(mat(oloft('pc', [(X(u), Z(vt), Z(vb), hw, 24.0, 18.0) for u, vt, vb, hw in [(880, 268, 300, 41.0), (1000, 200, 300, 42.0), (1150, 146, 300, 40.0)]], crown=0.8, sh=0.5), M['wd']))
    for (u0, u1, t) in ((960, 1150, 32.0), (990, 1120, 24.0)): p.append(mat(bevel(cprism('cf', cp(rrect(u0, 130 - (32 - t) * 0.5, u1, 140, 3), 1), t, 3.0), 0.4, 1), M['tar']))
    p.append(drail(960, 1150, 124, 14.0, M['slv'], 14, 3.0))
    for sgn in (1, -1):
        p.append(PL(rrect(778, 170, 962, 236, 8), sgn, 37.6, M['blk'], 2.6, 0.6))
        y = sgn * 40.4; c1, c2, c3 = (812, 202), (872, 200), (932, 200)
        GP.append(line([(c1[0] - 24, 222), (c1[0], 178), (c1[0] + 24, 222), (c1[0] - 24, 222)], y, M['vg'], 1.0))
        GP.append(line([(c1[0] - 12 + 24 * t / 10, 206 - 8 * math.sin(math.pi * t / 10)) for t in range(11)] + [(c1[0] + 12 - 24 * t / 10, 206 + 8 * math.sin(math.pi * t / 10)) for t in range(11)], y, M['vg'], 0.8))
        GP.append(mat(bevel(cprism('pu', cp([(c1[0] + 4 * math.cos(k * math.pi / 4), 206 + 4 * math.sin(k * math.pi / 4)) for k in range(8)], 0.2), 1.0, 0.3, y), 0.1, 1), M['vg']))
        GP.append(line([(c2[0] + 12 * math.cos(k * math.pi / 8), c2[1] + 12 * math.sin(k * math.pi / 8)) for k in range(17)], y, M['vg'], 0.9))
        for k in range(12): a = k * math.pi / 6; GP.append(line([(c2[0] + 15 * math.cos(a), c2[1] + 15 * math.sin(a)), (c2[0] + 24 * math.cos(a), c2[1] + 24 * math.sin(a))], y, M['vg'], 0.7))
        for k in range(8):
            a = k * math.pi / 4; L = 26 if k % 2 == 0 else 14
            GP.append(line([(c3[0], c3[1]), (c3[0] + L * math.cos(a), c3[1] + L * math.sin(a))], y, M['vg'], 0.8))
        GP.append(line([(c3[0] + 10 * math.cos(k * math.pi / 8), c3[1] + 10 * math.sin(k * math.pi / 8)) for k in range(17)], y, M['vg'], 0.6))
        p.append(line([(890, 296), (1000, 214), (1150, 160)], sgn * 40.4, M['gld'], 1.2))
        p += dscrews([(902, 270), (1020, 268)], sgn, 40.4, 2.0, M['gld'], 0.9)
        for k in range(4): p.append(PL(rrect(1040 + k * 10, 240 + k * 8, 1110 - k * 6, 296 - k * 4, 4), sgn, 40.0 + k * 1.6, [M['slv'], M['gld'], M['tar'], M['gld']][k], 1.6, 0.4))
    return J('Receiver', [q for q in p if q])

def build_optic():                        # ring front post (glass disc) + holographic panel sight on a black mount
    p = [mat(bevel(cprism('Optic', cp([(784, 104), (880, 104), (880, 128), (784, 128)], 3), 16.0, 3.0), 0.4, 1), M['slv'])]
    p.append(mat(bevel(cprism('hp', cp(rrect(790, 98, 820, 108, 2), 0.5), 8.0, 2.0), 0.3, 1), M['slv']))
    GL.append(mat(bevel(cprism('holo', cp([(782, 28), (880, 28), (886, 40), (886, 96), (786, 100)], 4), 14.0, 2.0), 0.4, 1), M['lens']))
    for sgn in (1, -1): GP.append(line([(820 + 16 * math.cos(k * math.pi / 8), 62 + 16 * math.sin(k * math.pi / 8)) for k in range(17)], sgn * 14.8, M['vg'], 0.5))
    p.append(mat(bevel(cprism('fp', cp(rrect(706, 50, 732, 72, 3), 0.5), 10.0, 2.0), 0.4, 1), M['slv']))
    t = mat(bevel(plathe('fr', [(0.0, 0), (0.0, 13.0), (2.0, 13.0), (2.0, 0)], 20, 0.0, 0.0), 0.2, 1), M['lens']); t.rotation_euler = (0, 0, math.pi / 2); t.location = (X(718), -1.0, Z(36)); GL.append(t)
    p.append(mat(bevel(cprism('fs', cp(rrect(712, 48, 724, 70, 2), 0.4), 4.0, 1.0), 0.2, 1), M['slv']))
    return J('Optic', p)

GRIP = [(836, 300), (960, 300), (952, 560), (946, 610), (890, 600), (850, 520), (830, 400)]
def build_grip():                         # pearl + gold pistol grip w/ carbon + engraved gold inlays
    p = [mat(bevel(cprism('Grip', cp(GRIP, 12), 30.0, 15.0), 0.6, 1), M['wd'])]
    for sgn in (1, -1):
        p.append(PL([(880, 400), (948, 396), (946, 600), (900, 590), (880, 500)], sgn, 30.0, M['gld'], 1.6, 0.5))
        p.append(PL([(904, 420), (940, 418), (938, 580), (912, 574)], sgn, 31.6, M['tar'], 1.0, 0.3))
        for k, d in enumerate((33.2, 34.8, 36.4)): p.append(PL(rrect(912 + k * 4, 440 + k * 10, 934 - k * 4, 480 - k * 8, 3), sgn, d - 1.6, [M['gld'], M['slv'], M['gld']][k], 1.6, 0.5))
        p.append(PL([(884, 420), (900, 420), (906, 572), (890, 560)], sgn, 31.6, M['blk'], 1.0, 0.3)); p += scrolls((884, 424, 904, 568), sgn, sgn * 32.8, 2831 + (sgn > 0), 2, 34)
    return J('Grip', [q for q in p if q])

def build_stock():                        # gold stock w/ rounded drum bottom, pearl top, carbon butt
    p = [mat(bevel(cprism('Stock', cp([(1110, 160), (1260, 136), (1300, 140), (1306, 300), (1300, 400), (1280, 440), (1150, 440), (1118, 400), (1116, 300)], 12), 34.0, 13.0), 0.6, 1), M['gld'])]
    d = mat(bevel(plathe('drum', [(-30.0, 0), (-30.0, 36.0), (30.0, 36.0), (30.0, 0)], 28, 0.0, 0.0), 0.8, 1), M['gld']); d.data.transform(Matrix.Rotation(math.pi / 2, 4, 'Z')); d.location = (X(1160), 0.0, Z(392)); p.append(d)
    for (u0, u1, t) in ((1130, 1290, 30.0), (1150, 1270, 24.0), (1170, 1250, 18.0), (1190, 1230, 12.0)): p.append(mat(bevel(cprism('sc', cp(rrect(u0, 128 - (30 - t) * 0.5, u1, 140, 3), 1), t, 3.0), 0.4, 1), M['gld']))
    for sgn in (1, -1):
        p.append(PL([(1210, 140), (1300, 140), (1306, 420), (1290, 440), (1250, 300)], sgn, 34.0, M['tar'], 1.6, 0.5))
        p.append(line([(1244, 150), (1262, 300), (1290, 430)], sgn * 35.8, M['gld'], 0.9))
        for k in range(4): p.append(mat(bevel(cprism('sg', cp(rrect(1126, 372 + k * 8, 1200, 376 + k * 8, 1), 0.3), 1.6, 0.4, sgn * 34.6), 0.1, 1), M['tar']))
        for k in range(4): p.append(PL([(1122 + k * 8, 252 + k * 6), (1200 - k * 6, 252 + k * 6), (1200 - k * 6, 340 - k * 6), (1122 + k * 8, 360 - k * 6)], sgn, 34.0 + k * 1.8, [M['wd'], M['gld'], M['tar'], M['gld']][k], 1.8, 0.5))
        p.append(PL([(1120, 170), (1200, 156), (1200, 220), (1120, 240)], sgn, 34.0, M['wd'], 1.4, 0.4))
    return J('Stock', [q for q in p if q])

TRG = [(806, 304), (826, 304), (836, 340), (828, 384), (812, 388), (816, 344)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = build_body(); O['Frame'] = build_frame(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Magazine'] = mat(bevel(cprism('Magazine', cp([(852, 560), (938, 560), (934, 744), (928, 760), (852, 752), (848, 700)], 4), 18.0, 5.0), 0.5, 1), M['slv'])
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 5.0, 1.2), 0.2, 1), M['slv'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(980, 250, 1040, 262, 3), 0.6), 86.0, 2.0), 0.2, 1), M['gld'])
    O['SpinCore'] = mat(bevel(plathe('SpinCore', [(X(380), 0), (X(380), 10.0), (X(640), 10.0), (X(640), 0)], 12, Z(268), 0.0), 0.3, 1), M['gld'])
    for k, f in (('Frame', 0.88), ('Grip', 1.1), ('Stock', 1.07), ('Magazine', 1.3)): O[k].data.transform(Matrix.Scale(f, 4, (0, 1, 0)))   # distinct side depths per part
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(816, 306), 'RecoilBolt': P3(1010, 256), 'SpinCore': P3(510, 268), 'Magazine': P3(894, 562)})

run(build_all, 'lsw')
