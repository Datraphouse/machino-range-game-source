# ENIGMATIC LUCK - Mythic engraved void-coil SMG (showcase kit). Ref: Mythic Grade/Engimatic Luck.jpg (3/4 side, de-sheared
# 0.12, grid refs/myth/elk_grid.png, 0.60 mm/px, bore V 345, muzzle left). Parts: black brake + gold spin ring; steel front block w/
# sight post, hinge + sling loop; silver receiver w/ gold filigree plates, cyan channels, lightning bolts, see-through coil window
# holding a glass chamber with gold coil rings + live arcs; L/R gold dials; display window w/ gold charging slide (RecoilBolt);
# rail + red-dot w/ bolt glyphs; angled black fore grip with gold-edged panel; guard loop; black lacquer grip w/ gold scroll +
# bolt medallion + knurled pin; tall mag with cyan streaks; folding skeleton stock with lit display + butt pad.
# ELECTRIC ACCELERATOR - Mythic engraved arc SMG (showcase detail kit). Ref: Mythic Grade/Electric Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'elk', 'assets_leg_elk', 'elk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 345, 0.60
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Muzzle', 'Receiver', 'Optic', 'SpinCore', 'GlowVents', 'GlowLens', 'GlassTubes', 'GlowArcTubes', 'Coil'], 'lower': ['Front', 'Trigger', 'Mag', 'RecoilBolt', 'Guard'], 'attach': ['Stock', 'Grip', 'Fore']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9171)

def materials():
    base_materials()
    M['slv'] = wornH('elk_slv', '#9aa0a8', '#80868e', metal=1.0, rough=0.26, wear='#d8dce0', edge=1.6, scratch=0.8, dirt=0.5, seed=91711)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#c8a050', '#9a7832', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#0c0418', 1.0); energy('vg', '#9a30ff', 3.4); energy('cy', '#3a1060', 1.2); energy('tp', '#e8c8ff', 3.2)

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


TUBES = [[(240, 342, 0), (330, 342, 0), (420, 342, 0), (520, 342, 0)]]
TR = [22.0]
TUBE_OBJS = {}
def build_tubes():
    glass, arcs = [], []
    for tb, r in zip(TUBES, TR):
        pts = tpts(tb, 20)
        glass.append(mat(tube_path('GlassTube', pts, r, M['cy'], 18), M['cy']))
        for k, off in enumerate((-6.0, 0.0, 6.0)):
            arcs.append(mat(tube_path('GlowArcT', [(p[0], p[1] + off * math.sin(i * 1.7 + k), p[2] + off * math.cos(i * 1.3 + k)) for i, p in enumerate(pts)], 0.9, M['tp'], 6), M['tp']))
    TUBE_OBJS['GlassTubes'] = join('GlassTubes', glass); TUBE_OBJS['GlowArcTubes'] = join('GlowArcTubes', arcs)

def build_coil():                                            # gold coil rings + end caps in the window
    p = []
    for k in range(7):
        u = 300 + k * 30
        p.append(mat(bevel(plathe('cr', [(X(u - 7), 23.0), (X(u - 7), 30.0), (X(u + 7), 30.0), (X(u + 7), 23.0)], 20, 0.0, 0.0), 0.5, 1), M['gld']))
    for u0, u1 in ((236, 262), (512, 534)):
        p.append(mat(bevel(plathe('ce', [(X(u0), 0), (X(u0), 31.0), (X(u1), 31.0), (X(u1), 0)], 20, 0.0, 0.0), 0.6, 1), M['gld']))
    for a in range(6):
        ang = a * math.pi / 3
        p.append(mat(tube_path('cs', [V3(262, 345 - 26 * math.sin(ang) / MMPX, 26 * math.cos(ang)), V3(512, 345 - 26 * math.sin(ang) / MMPX, 26 * math.cos(ang))], 2.2, M['gld'], 6), M['gld']))
    return J('Coil', p)

def build_muzzle():
    p = [mat(bevel(plathe('Muzzle', [(X(12), 6.0), (X(12), 19.0), (X(30), 21.0), (X(70), 21.0), (X(78), 17.0), (X(84), 17.0), (X(88), 20.0), (X(118), 20.0), (X(124), 14.0), (X(150), 14.0), (X(150), 6.0)], 20, 0.0, 0.0), 0.5, 1), M['blk'])]
    for k in range(3):
        for a in range(4): p.append(mat(bevel(gbox('mp', X(36 + k * 12), X(30 + k * 12), -3.0, 3.0, 13.0, 22.0), 0.3, 1), M['blk']) if False else None)
    return J('Muzzle', [q for q in p if q])

FRONT = [(130, 228), (300, 262), (300, 470), (210, 470), (186, 500), (140, 500), (132, 420)]
def build_front():                                           # steel front block: sight post, under-hinge, sling loop
    fb = oloft('Front', ostep(132, 300, 262, 470, 28.0, 10.0, 10.0, 30.0, 258, 474), crown=0.6, sh=0.42)
    p = [mat(fb, M['slv'])]
    p.append(mat(bevel(cprism('fs', cp([(150, 300), (204, 300), (204, 218), (186, 218), (160, 250), (150, 250)], 3), 16.0, 4.0), 0.4, 1), M['slv']))
    p.append(mat(bevel(cprism('fh', cp([(130, 410), (176, 410), (176, 500), (140, 520), (130, 470)], 3), 18.0, 4.0), 0.4, 1), M['slv']))
    p.append(mat(tube_path('sl', [V3(146 + 12 * math.cos(a), 502 + 14 * math.sin(a), 0) for a in [i * 2 * math.pi / 18 for i in range(19)]], 2.4, M['blk'], 8), M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(166, 236, 206, 296, 4), sgn, 16.0, M['gld'], 0.8, 0.2))
        GP.append(zap(176, 196, 266, 18, sgn * 17.0, 5 + (sgn > 0), 0.8, 4))
        p.append(PL(rrect(150, 318, 296, 410, 8), sgn, 30.0, M['gld'], 1.0, 0.3))
        p += scrolls((156, 324, 290, 404), sgn, sgn * 31.2, 21 + (sgn > 0), 2, 13)
        p.append(PL(rrect(196, 420, 296, 462, 6), sgn, 30.0, M['gld'], 1.0, 0.3))
        p += dscrews([(284, 452)], sgn, 31.2, 1.4, M['slv'], 0.8)
    return J('Front', [q for q in p if q])

RC = [(290, 262, 468, 33.0), (330, 258, 470, 36.0), (560, 260, 472, 38.0), (900, 276, 452, 34.0), (940, 300, 440, 30.0)]
def build_receiver():
    p = []
    rc = oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 12.0, 10.0) for u, vt, vb, hw in RC], crown=0.6, sh=0.42)
    through(rc, rrect(236, 292, 534, 398, 30), ch=1.0, hw=60)
    pocket(rc, rrect(618, 336, 742, 394, 10), 38.0, 5.0, (1, -1), 0.6)
    p.append(mat(rc, M['slv']))
    for sgn in (1, -1):
        for (box, sd) in (((540, 290, 760, 330), 31), ((760, 300, 920, 340), 33), ((300, 402, 600, 452), 35), ((740, 360, 880, 412), 37)):
            p.append(PL(rrect(*box, 6), sgn, 36.0, M['gld'], 1.2, 0.3))
            p += scrolls((box[0] + 6, box[1] + 5, box[2] - 6, box[3] - 5), sgn, sgn * 37.4, sd + (sgn > 0), 4, 13)
        p.append(PL([(560, 340), (610, 334), (610, 470), (560, 470)], sgn, 36.0, M['lth'], 1.2, 0.3))
        GP.append(line([(612, 404), (640, 404), (690, 360), (900, 360)], sgn * 37.2, M['vg'], 1.6))
        GP.append(line([(300, 420), (440, 420), (480, 440), (480, 480)], sgn * 37.2, M['vg'], 1.6))
        GP.append(line([(860, 360), (880, 420), (910, 420)], sgn * 37.2, M['vg'], 1.2))
        GP.append(zap(580, 620, 400, 18, sgn * 37.6, 7 + (sgn > 0), 1.2, 4))
        GL.append(mat(bevel(cprism('dw', cp(rrect(620, 338, 740, 392, 8), 0.4), 0.6, 0.1, sgn * 33.4), 0.1, 1), M['lens']))
        GP.append(mat(bevel(cprism('db', cp(rrect(650, 352, 690, 376, 6), 0.3), 0.6, 0.1, sgn * 34.0), 0.1, 1), M['gld']))
        for k in range(4): GP.append(mat(bevel(cprism('dl', cp(rrect(700, 346 + k * 9, 730, 351 + k * 9, 1), 0.2), 0.6, 0.1, sgn * 34.0), 0.1, 1), M['vg']))
        for (u, sd) in ((378, 1), (428, 2)):                   # L/R dials under the coil
            p.append(mat(bevel(plathe('dk', [(sgn * 37.0, 0), (sgn * 37.0, 15.0), (sgn * 43.0, 15.0), (sgn * 43.0, 0)], 18, Z(412), 0.0, ax='y', u=X(u)) if False else cprism('dk', [(X(u) + 15 * math.cos(a * math.pi / 9), Z(412) + 15 * math.sin(a * math.pi / 9)) for a in range(18)], 3.0, 0.0, sgn * 39.0), 0.6, 1), M['gld']))
            GP.append(line([(u, 412), (u + 8, 404)], sgn * 42.2, M['blk'], 0.8))
        p.append(PL(rrect(350, 384, 460, 440, 8), sgn, 36.0, M['lth'], 1.2, 0.3))
        p += dscrews([(300, 446), (620, 456)], sgn, 36.0, 1.4, M['gld'], 0.8)
        GP.append(ring(880, 344, 9, sgn * 37.4, M['gld'], 0.6, 16) if False else None)
    p.append(drail(330, 910, 262, 12.0, M['slv'], 34, 4.0))
    p.append(mat(bevel(cprism('ch', cp([(342, 262), (342, 252), (380, 248), (380, 262)], 2), 10.0, 2.0), 0.3, 1), M['slv']))
    build_tubes()
    return J('Receiver', [q for q in p if q])

def build_optic():
    p = [mat(bevel(cprism('Optic', cp([(660, 290), (830, 290), (830, 270), (790, 258), (662, 258)], 3), 22.0, 6.0), 0.5, 1), M['blk'])]
    p.append(mat(bevel(cprism('oh', cp([(660, 262), (760, 262), (760, 214), (740, 200), (672, 200), (660, 214)], 5), 20.0, 6.0), 0.5, 1), M['blk']))
    through(p[-1], rrect(668, 212, 752, 256, 6), ch=0.6, hw=40)
    GL.append(mat(bevel(cprism('og', cp(rrect(668, 212, 752, 256, 6), 0.5), 0.8, 0.2, 0.0), 0.1, 1), M['lens']))
    for sgn in (1, -1):
        GP.append(zap(684, 700, 234, 14, sgn * 1.0, 9 + (sgn > 0), 0.6, 3)); GP.append(ring(724, 234, 10, sgn * 1.0, M['vg'], 0.5, 16))
        GP.append(zap(718, 730, 234, 10, sgn * 1.0, 11 + (sgn > 0), 0.5, 3))
        p += dscrews([(690, 282), (800, 282)], sgn, 22.0, 1.2, M['slv'], 0.7)
    return J('Optic', p)

def build_fore():                                            # angled black fore grip with gold-edged panel
    p = [mat(bevel(cprism('Fore', cp([(272, 470), (440, 470), (508, 680), (480, 700), (410, 730), (384, 680), (360, 560), (290, 520)], 10), 20.0, 7.0), 0.5, 1), M['lth'])]
    for sgn in (1, -1):
        p.append(PL([(310, 490), (430, 490), (490, 670), (420, 700)], sgn, 20.0, M['gld'], 0.8, 0.2))
        p.append(PL([(326, 500), (420, 500), (476, 660), (424, 684)], sgn, 20.8, M['lth'], 1.0, 0.2))
        p += scrolls((290, 476, 430, 500), sgn, sgn * 20.6, 41 + (sgn > 0), 2, 13)
        p += dscrews([(456, 650), (300, 500)], sgn, 20.0, 1.4, M['slv'], 0.8)
    return J('Fore', p)

def build_guard():                                           # trigger guard loop
    p = [mat(bevel(cprism('Guard', cp([(500, 468), (520, 468), (540, 560), (690, 570), (690, 586), (528, 582), (506, 520)], 3), 14.0, 4.0), 0.4, 1), M['slv'])]
    return J('Guard', p)

GRIP = [(688, 466), (790, 456), (808, 688), (666, 700), (680, 590), (674, 520)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 24.0, 8.0), 0.5, 1), M['lth'])]
    p.append(mat(bevel(cprism('gc', cp([(650, 680), (812, 676), (810, 710), (656, 716)], 4), 28.0, 6.0), 0.5, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL([(704, 480), (784, 470), (798, 668), (700, 676)], sgn, 24.0, M['gld'], 0.8, 0.2))
        p.append(PL([(714, 494), (774, 486), (786, 654), (712, 660)], sgn, 24.8, M['lth'], 1.0, 0.2))
        p += scrolls((716, 500, 782, 650), sgn, sgn * 26.0, 51 + (sgn > 0), 2, 13)
        GP.append(ring(752, 520, 16, sgn * 26.2, M['gld'], 0.9, 20)); GP.append(zap(744, 760, 520, 22, sgn * 26.4, 13 + (sgn > 0), 1.0, 4))
        p.append(mat(bevel(cprism('kn', [(X(690) + 9 * math.cos(a * math.pi / 8), Z(550) + 9 * math.sin(a * math.pi / 8)) for a in range(16)], 3.0, 0.0, sgn * 25.0), 0.5, 1), M['gld']))
        p.append(mat(bevel(cprism('sel', cp([(722, 452), (744, 446), (746, 494), (724, 500)], 2), 3.0, 0.0, sgn * 37.0), 0.4, 1), M['blk']))
    return J('Grip', p)

def build_mag():
    p = [mat(bevel(cprism('Mag', cp([(684, 700), (786, 700), (782, 890), (684, 890)], 5), 17.0, 5.0), 0.5, 1), M['lth'])]
    p.append(mat(bevel(cprism('mb', cp(rrect(676, 884, 790, 916, 5), 2), 20.0, 4.0), 0.5, 1), M['blk']))
    for sgn in (1, -1):
        for k in range(4): GP.append(line([(724 + k * 10, 836), (722 + k * 10 + (k - 1.5) * 4, 890)], sgn * 17.2, M['vg'], 0.9))
        GP.append(line([(682, 892), (786, 888)], sgn * 20.2, M['vg'], 1.0))
        p.append(line([(756, 716), (752, 820)], sgn * 17.2, M['gld'], 0.5))
    return J('Mag', p)

def build_stock():                                           # folding skeleton stock + black cheek body + butt pad
    p = [mat(oloft('Stock', ostep(930, 1090, 340, 440, 30.0, 12.0, 10.0, 26.0, 336, 444), crown=0.6, sh=0.42), M['lth'])]
    p.append(mat(bevel(cprism('sa', cp([(940, 440), (1080, 430), (1096, 470), (950, 490)], 4), 18.0, 5.0), 0.5, 1), M['slv']))
    p.append(mat(bevel(cprism('bp', cp([(1080, 410), (1118, 416), (1114, 600), (1060, 604), (1056, 520)], 6), 24.0, 6.0), 0.5, 1), M['slv']))
    through(p[-1], rrect(1070, 470, 1100, 560, 10), ch=0.6, hw=40)
    for sgn in (1, -1):
        p.append(PL(rrect(944, 352, 1080, 404, 6), sgn, 30.0, M['gld'], 1.0, 0.3))
        p += scrolls((950, 358, 1074, 398), sgn, sgn * 31.2, 61 + (sgn > 0), 2, 13)
        GL.append(mat(bevel(cprism('sd', cp(rrect(1010, 458, 1080, 476, 4), 0.3), 0.6, 0.1, sgn * 18.4), 0.1, 1), M['lens']))
        GP.append(line([(1016, 467), (1074, 467)], sgn * 18.8, M['vg'], 0.7))
        p += dscrews([(960, 470), (1090, 434)], sgn, 18.0, 1.3, M['gld'], 0.7)
    return J('Stock', p)

def build_spin():
    return J('SpinCore', [mat(bevel(plathe('SpinCore', [(X(122), 14.0), (X(122), 24.0), (X(140), 24.0), (X(140), 14.0)], 20, 0.0, 0.0), 0.4, 1), M['gld'])])

TRG = [(612, 460), (630, 460), (632, 530), (620, 560), (608, 556), (616, 528)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Front'] = build_front(); O['Receiver'] = build_receiver(); O['Coil'] = build_coil(); O['Optic'] = build_optic()
    O['Fore'] = build_fore(); O['Guard'] = build_guard(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['SpinCore'] = build_spin()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(650, 352, 690, 376, 6), 0.4), 4.0, 0.5, 33.0), 0.2, 1), M['gld'])
    O.update(TUBE_OBJS)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values():
        if o and o.type == 'MESH': o.data.transform(Matrix.Scale(1.2, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(620, 502), 'Mag': P3(735, 700), 'RecoilBolt': P3(670, 364), 'SpinCore': P3(131, 345)})

run(build_all, 'elk')
