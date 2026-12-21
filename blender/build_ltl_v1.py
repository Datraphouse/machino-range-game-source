# LET THERE BE LIGHT - Mythic radiant pump shotgun (showcase kit). Ref: Mythic Grade/Let There Be Light.jpg (3/4 side, level, grid
# refs/myth/ltl_grid.png, 0.92 mm/px, bore V 285, muzzle left). Parts: steel upper shroud w/ 4 flame windows + gold constellation bands;
# carbon mid body w/ red/gold chevrons + glowing vent box; angled black lower nose w/ gold constellation engraving + glowing front slot;
# wood pump + glowing tube; steel receiver w/ glowing gold chamber cylinder window, 3 brass shell caps, plaque, rail; red-dot;
# trigger guard; wood grip w/ gold cap; wood stock w/ original gold medallion + butt bracket.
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
GID, ASSETS, GLB = 'ltl', 'assets_leg_ltl', 'ltl.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 285, 0.92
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
random.seed(9261)

def materials():
    base_materials()
    M['slv'] = wornH('ltl_stl', '#a4a8ae', '#888c92', metal=1.0, rough=0.22, wear='#e0e4ea', edge=1.6, scratch=1.0, dirt=0.6, seed=92611)
    M['eng'] = M['slv']
    M['wd'] = wornH('ltl_wd', '#5a1e12', '#3c120a', metal=0.0, rough=0.42, wear='#8a4a30', edge=1.2, scratch=0.5, dirt=0.6, seed=92614)
    M['red'] = wornH('ltl_red', '#7a1018', '#5a0a10', metal=0.4, rough=0.3, wear='#c04048', edge=1.0, scratch=0.4, dirt=0.3, seed=92615)
    M['tar'] = wornH('ltl_cf', '#16171a', '#22242a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#ff3020', 0.9); energy('vg', '#ffb030', 3.0); energy('cy', '#ff8a10', 2.2); energy('tp', '#ff4030', 3.0); energy('gem', '#30e8ff', 1.4); energy('amy', '#30ff80', 2.0)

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




SH = [(166, 246, 328, 26.0), (200, 238, 334, 34.0), (420, 236, 334, 40.0), (700, 232, 334, 36.0), (860, 228, 334, 44.0), (870, 228, 330, 38.0)]
def build_body():                         # upper steel shroud w/ 4 flame windows + glow behind, engraved gold top band, carbon mid body, chevrons, vent box
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 30.0, 22.0) for u, vt, vb, hw in SH], crown=0.72, sh=0.42), M['slv'])]
    for (u0, u1) in ((276, 380), (394, 490), (506, 596), (610, 692)):
        pocket(p[0], rrect(u0, 252, u1, 298, 6), 36.0, 10.0, (1, -1), 0.8)
        for sgn in (1, -1): GP.append(mat(bevel(cprism('fl', cp(rrect(u0 + 4, 256, u1 - 4, 294, 4), 0.3), 1.0, 0.3, sgn * 26.4), 0.1, 1), M['cy']))
    p.append(mat(oloft('mid', [(X(u), Z(vt), Z(vb), hw, 14.0, 16.0) for u, vt, vb, hw in [(220, 330, 432, 24.0), (500, 330, 434, 32.0), (860, 330, 432, 28.0)]], crown=0.7, sh=0.4), M['tar']))
    for (u0, u1, t) in ((210, 850, 30.0), (240, 820, 24.0), (300, 760, 18.0)):          # stepped top ribs
        p.append(mat(bevel(cprism('tr', cp(rrect(u0, 226 + (30 - t) * 0.25, u1, 240, 3), 1), t, 4.0), 0.5, 1), M['slv']))
    for (u0, u1, t) in ((330, 700, 12.0), (400, 640, 7.0)):
        p.append(mat(bevel(cprism('tr', cp(rrect(u0, 224, u1, 230, 2), 1), t, 2.5), 0.4, 1), M['gld']))
    for u in (264, 386, 500, 602, 700):                                                    # collars between windows
        p.append(mat(bevel(cprism('cl', cp(rrect(u, 240, u + 8, 330, 2), 0.6), 39.0, 3.0), 0.4, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL(rrect(204, 244, 272, 316, 6), sgn, 36.0, M['gld'], 1.0, 0.3)); p += stars((206, 246, 270, 314), sgn, sgn * 37.2, 2611 + (sgn > 0))
        p.append(PL(rrect(696, 240, 858, 300, 6), sgn, 36.0, M['blk'], 1.0, 0.3)); p += stars((700, 244, 854, 296), sgn, sgn * 37.2, 2613 + (sgn > 0))
        p.append(line([(204, 248), (860, 236)], sgn * 36.6, M['gld'], 1.0))
        p.append(PL(rrect(316, 334, 452, 430, 6), sgn, 30.0, M['slv'], 3.0, 0.8))
        for k in range(5): GP.append(mat(bevel(cprism('sl', cp(rrect(344 + k * 20, 362, 354 + k * 20, 404, 2), 0.3), 1.0, 0.3, sgn * 33.4), 0.1, 1), M['vg']))
        for (u, v, m) in ((560, 340, 'red'), (596, 322, 'gld'), (632, 322, 'red'), (668, 322, 'gld'), (580, 372, 'gld'), (616, 372, 'red'), (652, 372, 'gld'), (688, 372, 'red')):
            cv = [(u, v), (u + 30, v), (u + 44, v + 30), (u + 14, v + 30)] if v != 340 else [(u, v + 4), (u + 26, v - 14), (u + 26, v + 64), (u, v + 46)]
            p.append(PL(cv, sgn, 30.0, M[m], 1.4, 0.4))
        p.append(PL(rrect(704, 300, 830, 310, 2), sgn, 36.0, M['blk'], 0.8, 0.2))
    return J('Body', [q for q in p if q])

def build_muzzle():                       # angled lower nose block w/ constellation engraving + glowing front slot, muzzle face + bores
    p = [mat(bevel(cprism('Muzzle', cp([(160, 446), (196, 418), (520, 426), (520, 488), (240, 504), (196, 560), (160, 556)], 8), 22.0, 13.0), 0.8, 1), M['blk'])]
    p.append(mat(bevel(cprism('nf', cp([(218, 332), (250, 332), (250, 420), (218, 420)], 4), 26.0, 4.0), 0.5, 1), M['slv']))
    zc = Z(282)
    p.append(mat(bevel(plathe('mz', [(X(160), 0), (X(160), 22.0), (X(168), 24.0), (X(204), 24.0), (X(204), 0)], 20, zc, 0.0), 0.6, 1), M['slv']))
    p.append(mat(bevel(plathe('bore', [(X(158), 0), (X(158), 13.0), (X(162), 13.0), (X(162), 0)], 16, zc, 0.0), 0.2, 1), M['blk']))
    GP.append(mat(bevel(cprism('ns', cp(rrect(236, 344, 264, 412, 4), 0.3), 1.0, 0.3, 26.6), 0.1, 1), M['vg']))
    GP.append(mat(bevel(cprism('ns', cp(rrect(236, 344, 264, 412, 4), 0.3), 1.0, 0.3, -26.6), 0.1, 1), M['vg']))
    for sgn in (1, -1):
        p.append(PL([(196, 424), (512, 432), (512, 482), (244, 496), (200, 548), (168, 548), (168, 452)], sgn, 22.0, M['blk'], 0.8, 0.2))
        p += stars((206, 436, 506, 490), sgn, sgn * 23.2, 2621 + (sgn > 0), 22); p += stars((170, 460, 236, 540), sgn, sgn * 23.2, 2623 + (sgn > 0), 8)
        for r in (26, 18): p.append(line([(270 + r * math.cos(t * math.pi / 16), 470 + r * math.sin(t * math.pi / 16)) for t in range(33)], sgn * 23.4, M['gld'], 0.6))
        p.append(line([(176, 452), (198, 430), (510, 436)], sgn * 23.0, M['gld'], 0.9))
    for (u0, u1, t) in ((210, 500, 22.0), (240, 470, 15.0)): p.append(mat(bevel(cprism('nt', cp([(u0, 426 - (22 - t) * 0.3), (u1, 432 - (22 - t) * 0.3), (u1, 440), (u0, 434)], 1), t, 3.0), 0.5, 1), M['blk']))
    return J('Muzzle', [q for q in p if q])

def build_pump():                         # wood pump w/ grip grooves + glowing tube strip behind
    p = [mat(bevel(cprism('Pump', cp([(510, 428), (712, 428), (712, 478), (700, 490), (522, 490), (510, 478)], 8), 42.0, 17.0), 0.6, 1), M['wd'])]
    for sgn in (1, -1):
        for k in range(4): p.append(mat(bevel(cprism('pg', cp(rrect(560 + k * 30, 444, 574 + k * 30, 474, 4), 0.4), 1.2, 0.4, sgn * 41.6), 0.2, 1), M['blk']))
    GP.append(mat(bevel(plathe('tube', [(X(712), 0), (X(712), 8.0), (X(790), 8.0), (X(790), 0)], 14, Z(428), 0.0), 0.2, 1), M['vg']))
    p.append(mat(bevel(plathe('tc', [(X(790), 0), (X(790), 12.0), (X(860), 12.0), (X(860), 0)], 14, Z(428), 0.0), 0.4, 1), M['slv']))
    p.append(mat(bevel(cprism('pt', cp(rrect(530, 424, 692, 434, 3), 1), 30.0, 4.0), 0.5, 1), M['wd']))
    return J('Pump', p)

RC = [(860, 222, 418, 40.0), (960, 220, 420, 42.0), (1076, 230, 414, 36.0)]
def build_receiver():                     # steel receiver: glowing gold chamber cylinder window, 3 brass shell caps, gold medallion plates, plaque, gold rail
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 30.0, 22.0) for u, vt, vb, hw in RC], crown=0.72, sh=0.42), M['slv'])]
    pocket(p[0], rrect(866, 296, 1032, 386, 12), 36.0, 16.0, (1, -1), 1.0)
    for (u0, u1, t) in ((850, 1050, 34.0), (870, 1030, 26.0), (890, 1010, 18.0)): p.append(mat(bevel(cprism('rt', cp(rrect(u0, 214 + (30 - t) * 0.3, u1, 226, 3), 1), t, 4.0), 0.5, 1), M['slv']))
    p.append(drail(856, 1000, 210, 12.0, M['slv'], 10, 3.0))
    for (u0, u1, t) in ((1040, 1072, 26.0), (1050, 1068, 18.0)): p.append(mat(bevel(cprism('rs', cp(rrect(u0, 222, u1, 236, 2), 1), t, 3.0), 0.4, 1), M['slv']))
    for k in range(3):
        for sgn in (1, -1):
            p.append(mat(bevel(plathe('cap', [(0.0, 0), (0.0, 13.0), (6.0, 13.0), (6.0, 0)], 20, 0.0, 0.0), 0.5, 1), M['gld'])); o = p[-1]
            o.rotation_euler = (0, math.pi / 2, 0); o.location = (X(934 + k * 40), sgn * 36.0 + (0 if sgn > 0 else -6.0), Z(266))
            p.append(mat(bevel(plathe('pr', [(0.0, 0), (0.0, 4.0), (6.6, 4.0), (6.6, 0)], 12, 0.0, 0.0), 0.3, 1), M['slv'])); o = p[-1]
            o.rotation_euler = (0, math.pi / 2, 0); o.location = (X(934 + k * 40), sgn * 36.0 + (0 if sgn > 0 else -6.6), Z(266))
    for sgn in (1, -1):
        p.append(PL(rrect(1034, 310, 1074, 370, 4), sgn, 34.6, M['blk'], 1.0, 0.3))
        for r in (16, 10): p.append(line([(1054 + r * math.cos(t * math.pi / 12), 340 + r * math.sin(t * math.pi / 12)) for t in range(25)], sgn * 35.8, M['gld'], 0.6))
        p.append(PL(rrect(800, 400, 856, 432, 3), sgn, 30.6, M['blk'], 1.0, 0.3)); p.append(line([(804, 404), (852, 404), (852, 428), (804, 428), (804, 404)], sgn * 31.8, M['gld'], 0.5))
        p.append(mat(textw('LET THERE BE LIGHT', 88.0, 960, Z(404), sgn, lambda x, z: 36.0, 0.15), M['gld']))
    return J('Receiver', [q for q in p if q])

def build_core():                         # gold chamber cylinder w/ glowing rings in the window (spins)
    zc = Z(340); p = [mat(bevel(plathe('SpinCore', [(X(872), 0), (X(872), 30.0), (X(1026), 30.0), (X(1026), 0)], 20, zc, 0.0), 0.6, 1), M['gld'])]
    for u in (900, 940, 980, 1010):
        p.append(mat(bevel(plathe('cr', [(X(u), 0), (X(u), 33.0), (X(u + 8), 33.0), (X(u + 8), 0)], 20, zc, 0.0), 0.4, 1), M['brz']))
    for u in (918, 958, 996):
        GP.append(mat(bevel(plathe('cg', [(X(u), 0), (X(u), 31.0), (X(u + 10), 31.0), (X(u + 10), 0)], 20, zc, 0.0), 0.2, 1), M['cy']))
    return J('SpinCore', p)

def build_optic():                        # red-dot: steel hood, glass, mount + knobs
    p = [mat(bevel(cprism('Optic', cp([(840, 156), (900, 150), (952, 170), (958, 212), (836, 214)], 6), 22.0, 6.0), 0.6, 1), M['blk'])]
    p.append(mat(bevel(cprism('om', cp(rrect(830, 196, 964, 220, 3), 1), 26.0, 5.0), 0.6, 1), M['slv']))
    GL.append(mat(bevel(cprism('gl', cp(rrect(856, 162, 900, 200, 6), 0.3), 20.0, 1.0), 0.2, 1), M['lens']))
    for sgn in (1, -1): p += dscrews([(880, 208), (936, 208)], sgn, 26.4, 2.4, M['slv'], 1.0)
    return J('Optic', p)

def build_frame():                        # steel trigger guard + lower receiver
    p = [mat(bevel(cprism('Frame', cp([(930, 400), (1040, 400), (1040, 418), (1010, 420), (996, 438), (950, 438), (930, 418)], 6), 20.0, 5.0), 0.5, 1), M['slv'])]
    through(p[0], [(952, 414), (990, 414), (986, 430), (956, 430)], ch=0.8, hw=30)
    return J('Frame', p)

GRIP = [(1000, 396), (1044, 392), (1064, 440), (1082, 490), (1052, 500), (1028, 470), (1008, 430)]
def build_grip():                         # wood pistol grip w/ gold cap
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 22.0, 10.0), 0.6, 1), M['wd'])]
    p.append(mat(bevel(cprism('gc', cp([(1024, 488), (1084, 482), (1084, 504), (1030, 512)], 4), 25.0, 5.0), 0.5, 1), M['gld']))
    return J('Grip', p)

def build_stock():                        # wood stock w/ gold medallion (own design) + gold butt bracket
    p = [mat(bevel(cprism('Stock', cp([(1070, 250), (1240, 250), (1256, 262), (1250, 400), (1230, 406), (1120, 380), (1070, 340)], 14), 22.0, 12.0), 0.8, 1), M['wd'])]
    for sgn in (1, -1):
        p.append(PL([(1210, 290), (1244, 290), (1244, 350), (1210, 350), (1220, 320)], sgn, 22.0, M['gld'], 1.6, 0.5))
        p += dscrews([(1232, 300), (1232, 340)], sgn, 23.8, 2.0, M['gld'], 0.8)
        p.append(mat(bevel(plathe('md', [(0.0, 0), (0.0, 24.0), (1.6, 24.0), (1.6, 0)], 28, 0.0, 0.0), 0.4, 1), M['gld'])); o = p[-1]; o.rotation_euler = (0, 0, math.pi / 2); o.location = (X(1176), 21.8 if sgn > 0 else -23.4, Z(318))
        for r in (18, 12): p.append(line([(1176 + r * math.cos(t * math.pi / 12), 318 + r * math.sin(t * math.pi / 12)) for t in range(25)], sgn * 23.8, M['wd'], 0.5))
    for (u0, u1, t) in ((1090, 1236, 22.0), (1110, 1220, 15.0), (1130, 1200, 9.0)): p.append(mat(bevel(cprism('cm', cp(rrect(u0, 244 - (22 - t) * 0.2, u1, 256, 3), 1), t, 3.0), 0.5, 1), M['wd']))
    return J('Stock', [q for q in p if q])

TRG = [(960, 404), (972, 404), (976, 420), (968, 432), (962, 430), (966, 418)]
def build_all():
    materials()
    O = {}
    O['Body'] = build_body(); O['Muzzle'] = build_muzzle(); O['Pump'] = build_pump(); O['Receiver'] = build_receiver(); O['SpinCore'] = build_core()
    O['Optic'] = build_optic(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gld'])
    O['Magazine'] = mat(bevel(cprism('Magazine', cp(rrect(880, 386, 1020, 402, 3), 1), 24.0, 3.0), 0.4, 1), M['slv'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values(): o.data.transform(Matrix.Scale(1.3, 4, (0, 1, 0)))   # stocky: 1.3x wider everywhere
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(964, 406), 'Pump': P3(610, 430), 'SpinCore': P3(950, 340), 'Magazine': P3(950, 388)})

run(build_all, 'ltl')
