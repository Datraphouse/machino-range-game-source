# FLAMING ACCELERATOR - Mythic engraved fire SMG (fire twin of eac) (showcase detail kit). Ref: Mythic Grade/Flaming Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'fac', 'assets_leg_fac', 'fac.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 270, 0.60
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Muzzle', 'Receiver', 'Optic', 'SpinCore', 'GlowVents', 'GlowLens', 'GlassTubes', 'GlowArcTubes'], 'lower': ['Frame', 'Trigger', 'Mag', 'RecoilBolt', 'Rear'], 'attach': ['Stock', 'Grip', 'Fore']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9201)

def materials():
    base_materials()
    M['slv'] = wornH('fac_slv', '#4a525c', '#3a4048', metal=1.0, rough=0.32, wear='#9aa4ae', edge=1.8, scratch=1.0, dirt=0.8, seed=91611)
    M['brz'] = wornH('fac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('fac_gld', '#b8964e', '#8e7032', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('fac_lth', '#3a2a22', '#2a1e18', metal=0.0, rough=0.62, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('fac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#1a0a04', 1.0); energy('vg', '#ff9a20', 3.6); energy('cy', '#ff7a10', 1.6); energy('tp', '#ffe8a0', 3.4)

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
        for i in range(4, 60, 7):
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

HW = 30.0
TUBES = [[(836, 366, 30), (870, 336, 40), (905, 300, 42), (940, 290, 42), (1000, 288, 26), (1102, 288, 20)], [(944, 238, 30), (980, 238, 30), (1040, 238, 22), (1102, 238, 18)], [(934, 330, 30), (1000, 330, 24), (1102, 330, 18)], [(836, 366, -30), (870, 336, -40), (905, 300, -42), (940, 290, -42), (1000, 288, -26), (1102, 288, -20)], [(944, 238, -30), (980, 238, -30), (1040, 238, -22), (1102, 238, -18)], [(934, 330, -30), (1000, 330, -24), (1102, 330, -18)]]
TR = [9.0, 7.8, 6.0, 9.0, 7.8, 6.0]
TUBE_OBJS = {}
def build_tubes():
    glass, arcs, p = [], [], []
    for tb, r in zip(TUBES, TR):
        pts = tpts(tb, 30)
        glass.append(mat(tube_path('GlassTube', pts, r, M['cy'], 14), M['cy'])); arcs.append(mat(tube_path('GlowArcT', pts, 1.2, M['tp'], 6), M['tp']))
        for (u, v, y) in (tb[0], tb[-1]):
            p.append(mat(bevel(plathe('sk', [(X(u - 6), r - 0.6), (X(u - 6), r + 2.2), (X(u + 6), r + 2.2), (X(u + 6), r - 0.6)], 18, Z(v), y), 0.3, 1), M['brz']))
    TUBE_OBJS['GlassTubes'] = join('GlassTubes', glass); TUBE_OBJS['GlowArcTubes'] = join('GlowArcTubes', arcs)
    return p

def build_muzzle():                                          # bronze brake with ports + rune band, honeycomb handguard
    p = []
    br = oloft('Muzzle', ostep(18, 150, 224, 322, 24.0, 8.0, 8.0, 26.0, 222, 324), crown=0.6, sh=0.42)
    for (u, v) in ((52, 244), (86, 244), (120, 244)): through(br, [(u - 12 + 12 * math.cos(a * math.pi / 6), v + 9 * math.sin(a * math.pi / 6)) for a in range(12)], ch=0.6, hw=40)
    p.append(mat(br, M['brz']))
    p.append(mat(plathe('mb', [(X(14), 0), (X(14), 14.0), (X(20), 14.0), (X(20), 0)], 18, Z(272)), M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(40, 276, 140, 304, 3), sgn, 25.0, M['blk'], 0.8, 0.2))
        for k in range(6): GP.append(rune(54 + k * 16, 290, sgn * 26.1, k + (sgn > 0) * 7) if 'rune' in globals() else None)
    hg = oloft('hg', ostep(145, 355, 212, 338, 28.0, 10.0, 10.0, 29.0, 210, 340), crown=0.6, sh=0.42)
    for row, v in enumerate((236, 256, 276, 296, 316)):
        for k in range(10):
            u = 166 + k * 18 + (9 if row % 2 else 0)
            if u > 342: continue
            pocket(hg, [(u + 7 * math.cos(a * math.pi / 3), v + 7 * math.sin(a * math.pi / 3)) for a in range(6)], 29.0, 5.0, (1, -1), 0.4)
            if (k + row) % 3 == 0 and v in (276, 296):
                for sgn in (1, -1): GP.append(mat(cprism('hc', [(X(u + 3 * math.cos(a * math.pi / 3)), Z(v + 3 * math.sin(a * math.pi / 3))) for a in range(6)], 0.6, 0.0, sgn * 23.6), M['vg']))
    p.append(mat(hg, M['brz']))
    return J('Muzzle', [q for q in p if q])

def rune(u, v, y, seed, s=6):
    random.seed(seed); pts = [(u, v + s), (u, v - s)]
    out = [line(pts, y, M['vg'], 0.5)]
    for _ in range(2):
        a = random.choice((-1, 1)); vv = v + random.uniform(-s, s * 0.4)
        out.append(line([(u, vv), (u + a * s * 0.7, vv - s * 0.6)], y, M['vg'], 0.5))
    return join('rn', out)

RC = [(352, 196, 350, 30.0), (380, 194, 352, 33.0), (930, 194, 352, 33.0), (960, 210, 352, 30.0)]
def build_receiver():
    p = []
    rc = oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 12.0, 9.0) for u, vt, vb, hw in RC], crown=0.6, sh=0.42)
    pocket(rc, rrect(380, 268, 606, 294, 8), 33.0, 6.0, (1, -1), 0.6)
    pocket(rc, rrect(618, 236, 860, 308, 14), 33.0, 4.0, (1, -1), 0.6)
    p.append(mat(rc, M['slv']))
    for sgn in (1, -1):
        for (box, sd) in (((362, 212, 610, 264), 11), ((366, 298, 610, 348), 13), ((862, 246, 934, 300), 15)):
            p.append(PL(rrect(*box, 4), sgn, 33.0, M['gld'], 1.2, 0.3))
            p += scrolls((box[0] + 6, box[1] + 5, box[2] - 6, box[3] - 5), sgn, sgn * 34.4, sd + (sgn > 0), 4, 7)
        GP.append(mat(bevel(cprism('ch', cp(rrect(382, 270, 604, 292, 7), 0.3), 0.6, 0.1, sgn * 27.4), 0.1, 1), M['cy']))
        GP.append(zap(390, 596, 281, 6, sgn * 28.0, 3 + (sgn > 0), 0.9, 18) if True else None)
        GL.append(mat(bevel(cprism('dw', cp(rrect(620, 238, 858, 306, 12), 0.4), 0.6, 0.1, sgn * 29.4), 0.1, 1), M['lens']))
        for i in range(6):                                   # LED display grid
            for j in range(5):
                if (i * 7 + j * 3) % 5 == 0: continue
                c = M['vg'] if (i + j) % 3 else M['tp']
                GP.append(mat(bevel(cprism('ld', cp(rrect(668 + i * 9, 256 + j * 9, 674 + i * 9, 262 + j * 9, 1), 0.2), 0.6, 0.1, sgn * 30.0), 0.1, 1), c))
        GP.append(ring(770, 272, 10, sgn * 30.0, M['vg'], 0.6, 16))
        for (u, c) in ((800, M['tp']), (820, M['vg'])): GP.append(blob('pl', u, 282, sgn * 30.2, 5.0, 1.0, 3.0, c, 10))
        for i in range(9):
            for j in range(3): GP.append(mat(cprism('dt', cp(rrect(745 + i * 9, 250 + j * 9, 748 + i * 9, 253 + j * 9, 0.5), 0.1), 0.6, 0.1, sgn * 30.0), M['tp'])) if (i + j) % 2 else None
        p += dscrews([(372, 330), (612, 216), (612, 332)], sgn, 33.0, 1.4, M['brz'], 0.8)
    p.append(drail(330, 960, 194, 11.0, M['slv'], 34, 4.0))
    p.append(mat(bevel(gbox('cb', X(620), X(545), -12.0, 12.0, Z(196), Z(182)), 0.6, 1), M['slv']))
    p += build_tubes()
    return J('Receiver', [q for q in p if q])

def build_optic():
    p = [mat(bevel(cprism('Optic', cp([(738, 186), (900, 186), (900, 170), (888, 160), (742, 160)], 3), 22.0, 6.0), 0.5, 1), M['slv'])]
    p.append(mat(bevel(cprism('oh', cp([(770, 160), (888, 160), (882, 104), (870, 94), (790, 94), (776, 104)], 5), 20.0, 6.0), 0.5, 1), M['slv']))
    through(p[-1], rrect(786, 108, 876, 150, 6), ch=0.6, hw=40)
    GL.append(mat(bevel(cprism('og', cp(rrect(786, 108, 876, 150, 6), 0.5), 0.8, 0.2, 0.0), 0.1, 1), M['lens']))
    for sgn in (1, -1):
        GP.append(ring(808, 128, 10, sgn * 1.0, M['vg'], 0.5, 16)); GP.append(ring(852, 128, 8, sgn * 1.0, M['vg'], 0.5, 12))
        for k in range(8): GP.append(line([(852 + 6 * math.cos(k * math.pi / 4), 128 + 6 * math.sin(k * math.pi / 4)), (852 + 13 * math.cos(k * math.pi / 4), 128 + 13 * math.sin(k * math.pi / 4))], sgn * 1.0, M['vg'], 0.5))
        p += dscrews([(752, 178), (888, 178)], sgn, 22.0, 1.2, M['brz'], 0.7)
        p.append(PL(rrect(870, 172, 890, 182, 2), sgn, 22.0, M['gld'], 0.8, 0.2))
    p.append(mat(bevel(cprism('rs', cp([(900, 196), (940, 196), (940, 182), (930, 166), (910, 166)], 2), 10.0, 3.0), 0.4, 1), M['slv']))
    return J('Optic', p)

def build_frame():                                           # lower rail + trigger housing
    p = [mat(bevel(cprism('Frame', cp([(345, 356), (1000, 356), (1000, 384), (600, 384), (580, 408), (440, 434), (390, 420), (345, 386)], 5), 24.0, 6.0), 0.5, 1), M['slv'])]
    p.append(mat(plathe('fb', [(X(346), 0), (X(346), 8.0), (X(360), 8.0), (X(360), 0)], 16, Z(372)), M['blk']))
    for sgn in (1, -1):
        p.append(PL([(420, 386), (580, 386), (560, 404), (440, 426)], sgn, 24.0, M['lth'], 1.4, 0.3))
        p += dscrews([(470, 396), (560, 396), (652, 370), (980, 370)], sgn, 24.0, 1.4, M['brz'], 0.8)
    return J('Frame', p)

def build_fore():                                            # slanted leather fore grip + bottom loop tube + ring
    p = [mat(bevel(cprism('Fore', cp([(598, 384), (676, 384), (744, 616), (720, 650), (690, 640)], 8), 20.0, 7.0), 0.5, 1), M['lth'])]
    p.append(mat(tube_path('lp', [V3(720, 640, 0), V3(760, 650, 0), V3(830, 644, 0), V3(880, 630, 0)], 11.0, M['slv'], 12), M['slv']))
    p.append(mat(tube_path('rg', [V3(716 + 13 * math.cos(a), 676 + 13 * math.sin(a), 0) for a in [i * 2 * math.pi / 20 for i in range(21)]], 1.8, M['brz'], 8), M['brz']))
    p.append(mat(bevel(gbox('rl', X(724), X(708), -4.0, 4.0, Z(664), Z(646)), 0.4, 1), M['brz']))
    for sgn in (1, -1):
        p += dscrews([(660, 486), (716, 600)], sgn, 20.0, 1.4, M['brz'], 0.8)
        p.append(line([(616, 400), (690, 620)], sgn * 20.2, M['brz'], 0.5))
    return J('Fore', p)

GRIP = [(846, 386), (958, 386), (976, 640), (900, 640), (848, 470)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 8), 22.0, 7.0), 0.5, 1), M['lth'])]
    p.append(mat(bevel(cprism('gp', cp([(900, 600), (976, 600), (978, 642), (900, 642)], 3), 24.0, 5.0), 0.5, 1), M['brz']))
    for sgn in (1, -1):
        p.append(line([(856, 470), (972, 470)], sgn * 22.3, M['brz'], 0.6))
        p += dscrews([(870, 440), (950, 520)], sgn, 22.0, 1.3, M['brz'], 0.7)
    return J('Grip', p)

def build_rear():                                            # leather-clad rear block the tubes plug into
    p = [mat(oloft('Rear', ostep(1095, 1262, 218, 362, 32.0, 14.0, 12.0, 30.0, 214, 366), crown=0.6, sh=0.42), M['lth'])]
    for sgn in (1, -1):
        p.append(PL(rrect(1100, 290, 1160, 316, 3), sgn, 32.0, M['gld'], 1.0, 0.3))
        p += dscrews([(1190, 318)], sgn, 31.6, 1.4, M['brz'], 0.8)
        p.append(line([(1100, 330), (1256, 330)], sgn * 31.8, M['brz'], 0.5))
    return J('Rear', p)

def build_stock():                                           # leather butt pad + bronze rim + diagonal wrapped strut
    p = [mat(bevel(cprism('Stock', cp([(1250, 210), (1334, 206), (1338, 530), (1290, 538), (1248, 520)], 10), 26.0, 8.0), 0.5, 1), M['lth'])]
    p.append(mat(bevel(cprism('bp', cp([(1318, 200), (1350, 204), (1350, 534), (1320, 540)], 6), 28.0, 6.0), 0.5, 1), M['brz']))
    p.append(mat(tube_path('st', [V3(900, 620, 0), V3(980, 586, 0), V3(1100, 520, 0), V3(1250, 470, 0)], 14.0, M['lth'], 12), M['lth']))
    for k in range(4):
        u = 1010 + k * 48; v = 574 - (u - 990) * 0.42
        p.append(mat(tube_path('sw', [V3(u, v, 0), V3(u + 10, v - 4.2, 0)], 15.4, M['blk'] if k % 2 else M['brz'], 12), M['blk'] if k % 2 else M['brz']))
    return J('Stock', p)

def build_mag():
    p = [mat(bevel(cprism('Mag', cp([(850, 600), (936, 600), (936, 790), (850, 790)], 4), 16.0, 5.0), 0.5, 1), M['blk'])]
    p.append(mat(bevel(cprism('mb', cp(rrect(846, 786, 940, 804, 4), 2), 18.0, 4.0), 0.5, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL(rrect(862, 640, 924, 760, 4), sgn, 16.0, M['slv'], 0.6, 0.2))
        for k in range(4): p.append(mat(bevel(gbox('mr', X(924), X(862), *yy(sgn, 16.0, 17.0), Z(660 + k * 26 + 4), Z(660 + k * 26)), 0.2, 1), M['blk']))
    return J('Mag', p)

def build_spin():                                            # glowing capacitor ring at the tube junction (spins)
    p = [mat(plathe('SpinCore', [(X(900), 6.0), (X(900), 13.0), (X(912), 13.0), (X(912), 6.0)], 18, Z(300), 0.0), M['brz'])]
    GP.append(mat(plathe('sg', [(X(902), 12.5), (X(902), 14.0), (X(910), 14.0), (X(910), 12.5)], 18, Z(300), 0.0), M['vg']))
    return J('SpinCore', p)

TRG = [(816, 384), (832, 384), (834, 412), (826, 444), (816, 440), (822, 412)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Frame'] = build_frame(); O['Fore'] = build_fore()
    O['Grip'] = build_grip(); O['Rear'] = build_rear(); O['Stock'] = build_stock(); O['Mag'] = build_mag(); O['SpinCore'] = build_spin()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['slv'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(560, 182, 610, 192, 3), 1.0), 8.0, 1.0), 0.2, 1), M['blk'])
    O.update(TUBE_OBJS)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values():
        if o and o.type == 'MESH': o.data.transform(Matrix.Scale(1.2, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(824, 386), 'Mag': P3(893, 600), 'RecoilBolt': P3(585, 187), 'SpinCore': P3(906, 300)})

run(build_all, 'fac')
