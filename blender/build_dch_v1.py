# DEAD CROW HUNTER - Mythic thunderbird bullpup (showcase detail kit). Ref: Mythic Grade/Dead Crow Hunter.jpg (3/4 side, de-sheared 0.065,
# grid refs/myth/dch_grid.png, 0.62 mm/px, bore V 250, muzzle left). Parts: purple Celtic-wrapped muzzle tube + gold collars; black front
# block with gold hook sight; upper shroud with two gold knot blocks, purple bar vent, gold-bordered rune band, engraved plate (constellation
# ring, moon phases, THUNDERBIRD text, screws); lower handguard with purple core tubes behind windows, cloth wraps, silver Celtic bands, toothed
# rail; black receiver with stamps; gold-rimmed wing with 4 rows of black/gold feathers, purple vein, sapphires; thunderbird head (gold beak,
# glowing eyes, crest spikes) on the spine; hologram star sight (SpinCore); bolt (RecoilBolt); gold/black feathered grip; long skeleton brace
# guard; stock with silver Celtic wraps, purple knot band, roundel emblem, gold butt plate; rear mag with purple windows + gold base.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'dch', 'assets_leg_dch', 'dch.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 250, 0.62
C0 = (-0.41, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 1.05, C0[1] + dy * 1.05, C0[2] + dz * 1.05)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zbird': ((-0.48, 0.32, 0.12), (-0.60, 0, 0.07)), 'zfront': ((-0.02, 0.36, 0.06), (-0.20, 0, -0.02)), 'zrear': ((-0.62, -0.38, 0.06), (-0.72, 0, -0.06))}
GROUPS = {'upper': ['Barrel', 'Shroud', 'Wing', 'Bird', 'GlowVents', 'GlowLens', 'SpinCore'], 'lower': ['Receiver', 'Handguard', 'Trigger', 'Guard', 'RecoilBolt'], 'attach': ['Stock', 'Grip', 'Mag']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(5121)

def materials():
    base_materials()
    M['blk'] = wornH('dch_blk', '#0f0f12', '#18181c', metal=0.6, rough=0.16, wear='#45454e', edge=0.9, scratch=0.4, dirt=0.3, seed=51211)
    M['gld'] = wornH('dch_gld', '#c09048', '#9a6e2c', metal=1.0, rough=0.22, wear='#f4d896', edge=1.5, scratch=0.6, dirt=0.5, seed=51212)
    M['slv'] = wornH('dch_slv', '#b8b8bc', '#8e8e94', metal=1.0, rough=0.28, wear='#eeeef2', edge=1.2, scratch=0.7, dirt=0.6, seed=51213)
    M['clo'] = wornH('dch_clo', '#c8c2b0', '#aea896', metal=0.0, rough=0.85, wear='#e4dfd0', edge=0.6, scratch=0.2, dirt=1.0, seed=51214)
    M['pur'] = wornH('dch_pur', '#3c2478', '#26144e', metal=0.3, rough=0.25, wear='#8a6ae0', edge=0.6, seed=51215)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['blk']
    M['gem'] = wornH('dch_gem', '#1c34c8', '#10208a', metal=0.2, rough=0.08, wear='#5a78ff', edge=0.3, seed=51216)
    energy('lens', '#203a8a', 0.8); energy('vg', '#8a50ff', 2.4); energy('cy', '#2a50ff', 1.6); energy('tp', '#ffd070', 6.0)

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

# ---------------------------------------------------------------- helpers for this gun
def knot_block(u0, u1, v0, v1, sgn, y, m, step=14):
    """gold Celtic knot lattice: diagonal over-under lines + border inside a box"""
    out = [line([(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)], y, m, 0.45)]
    u = u0
    while u < u1:
        out.append(line([(u, v0 + 2), (min(u + step, u1), v1 - 2)], y, m, 0.4))
        out.append(line([(min(u + step, u1), v0 + 2), (u, v1 - 2)], y, m, 0.4))
        u += step
    return out
def rune(u, v, sgn, y, m, seed, h=9):
    random.seed(seed); out = [line([(u, v - h / 2), (u, v + h / 2)], y, m, 0.38)]
    for k in range(random.randint(1, 2)):
        a = random.uniform(-h / 2, h / 4); d = random.choice((-1, 1))
        out.append(line([(u, v + a), (u + d * 4, v + a + random.uniform(2, 4))], y, m, 0.34))
    return out
def arc(t, P=((605, 330), (800, 200), (1075, 170))):
    (a, b), (c, d), (e, f) = P; return (a * (1 - t) ** 2 + 2 * c * (1 - t) * t + e * t * t, b * (1 - t) ** 2 + 2 * d * (1 - t) * t + f * t * t)
def leaf(base, tip, w):
    (bu, bv), (tu, tv) = base, tip; L = math.hypot(tu - bu, tv - bv); nu, nv = -(tv - bv) / L * w / 2, (tu - bu) / L * w / 2
    mu, mv = bu + (tu - bu) * 0.35, bv + (tv - bv) * 0.35
    return [(bu, bv), (mu + nu, mv + nv), (tu, tv), (mu - nu, mv - nv)]
def band(u0, u1, vt, vb, hw, m, grow=1.4, ch=3.0):
    return mat(oloft('bd', ostep(u0, u1, vt - grow / MMPX, vb + grow / MMPX, hw + grow, ch, ch), crown=0.6, sh=0.45), m)

HW = 30.0
def build_barrel():                                                   # muzzle tube with purple Celtic wrap + gold collars
    p = [mat(plathe('Barrel', [(X(8), 0), (X(8), 8.2), (X(150), 8.2), (X(150), 0)], 28, Z(250)), M['blk'])]
    p.append(mat(plathe('bo', [(X(7), 0), (X(7), 4.2), (X(9), 4.2), (X(9), 0)], 20, Z(250)), M['blk']))
    for (u0, u1, r) in ((8, 20, 9.4), (140, 152, 10.4), (148, 162, 14.0)):
        p.append(mat(bevel(plathe('gc', [(X(u0), 0), (X(u0), r), (X(u1), r), (X(u1), 0)], 28, Z(250)), 0.4, 1), M['gld']))
    for k in range(10):                                               # lattice spiral wrap
        a0 = k * 2 * math.pi / 10
        for dirn in (1, -1):
            pts = [Vector((X(24 + i * 11), 8.6 * math.cos(a0 + dirn * i * 0.55), Z(250) + 8.6 * math.sin(a0 + dirn * i * 0.55))) for i in range(11)]
            GP.append(mat(tube_path('cw', pts, 0.55, M['vg'], 5), M['vg']))
    return J('Barrel', p)

def build_shroud():                                                   # front block + upper shroud with knot blocks, vent, rune band, engraved plate
    p = []
    fb = oloft('fb', ostep(160, 232, 205, 332, 24.0, 6.0, 6.0, HW, 200, 335), crown=0.6, sh=0.45); p.append(mat(fb, M['blk']))
    sh = oloft('Shroud', ostep(230, 640, 185, 332, HW, 13.0, 9.0, HW, 185, 330), crown=0.62, sh=0.42)
    through(sh, rrect(348, 196, 418, 228, 3), ch=0.6, hw=120)
    p.append(mat(sh, M['blk']))
    for k in range(9): GP.append(mat(bevel(gbox('vb', X(354 + k * 7.5), X(350 + k * 7.5), -HW + 2, HW - 2, Z(232), Z(192)), 0.3, 1), M['vg']))
    for (u0, u1) in ((236, 338), (422, 540)):
        p.append(mat(bevel(cprism('kb', cp(rrect(u0, 172, u1, 232, 4), 2.0), HW + 2.0, 6.0), 0.5, 1), M['blk']))
        for sgn in (1, -1): p += knot_block(u0 + 5, u1 - 5, 180, 226, sgn, sgn * (HW + 2.1), M['gld'], 12)
        p += knot_block(u0 + 6, u1 - 6, -12 / MMPX + 0, 12 / MMPX, 1, 0, M['gld'])[:0]
    p.append(mat(plathe('tt', [(X(540), 0), (X(540), 9.0), (X(650), 9.0), (X(650), 0)], 24, Z(196)), M['blk']))
    for sgn in (1, -1):
        y = sgn * HW
        p.append(PL(rrect(262, 233, 640, 262, 2), sgn, HW, M['gld'], 1.0, 0.3))
        p.append(PL(rrect(266, 236, 636, 259, 2), sgn, HW + 0.9, M['blk'], 0.5, 0.2))
        for i in range(30): p += rune(276 + i * 12.2, 247.5, sgn, sgn * (HW + 1.5), M['gld'], 700 + i + (sgn > 0) * 50, 10)
        p.append(PL(rrect(262, 266, 600, 330, 3), sgn, HW, M['gld'], 1.0, 0.3))
        p.append(PL(rrect(266, 270, 596, 326, 3), sgn, HW + 0.9, M['blk'], 0.5, 0.2))
        yy_ = sgn * (HW + 1.5)
        p.append(ring(330, 300, 22, yy_, M['gld'], 0.45)); p.append(ring(330, 300, 15, yy_, M['gld'], 0.3))
        random.seed(30 + (sgn > 0)); st = [(330 + random.uniform(-14, 14), 300 + random.uniform(-14, 14)) for _ in range(5)]
        p.append(line(st, yy_, M['gld'], 0.3)); p += [blob('st', u, v, yy_, 0.9, 0.5, 0.9, M['gld'], 8) for u, v in st]
        for (cu, ph) in ((392, 0.25), (418, 0.5), (444, 1.0), (470, 0.0)):        # moon phases
            p.append(ring(cu, 296, 10, yy_, M['gld'], 0.5))
            if ph: p.append(blob('mn', cu - (1 - ph) * 5, 296, yy_, 6.0 * ph, 0.6, 6.0, M['gld'], 12))
        p += dstamp(['THUNDERBIRD //', 'SACRED ARSENAL', 'EXOTIC RAID', 'COSMIC ALIGNMENT'], 545, 280, sgn, HW + 1.0, 34.0, M['gld'])
        p += dscrews([(272, 240), (628, 240), (272, 322), (590, 322)], sgn, HW + 1.0, 1.0, M['gld'], 0.6)
    p.append(mat(tube_path('hk', [V3(176, 212, 0), V3(174, 190, 0), V3(178, 172, 0), V3(190, 160, 0), V3(204, 168, 0), V3(198, 182, 0)], 2.3, M['gld'], 8), M['gld']))
    return J('Shroud', p)

def build_handguard():                                                # lower handguard: purple core tubes, cloth wraps, Celtic bands, rail
    p = []
    hg = oloft('Handguard', ostep(180, 600, 332, 412, 26.0, 8.0, 10.0, 26.0, 332, 418), crown=0.7, sh=0.45)
    for k in range(6): through(hg, rrect(246 + k * 56, 346, 286 + k * 56, 396, 4), ch=0.6, hw=120)
    p.append(mat(hg, M['blk']))
    for z in (358, 382):
        GP.append(mat(plathe('pt', [(X(240), 0), (X(240), 6.0), (X(580), 6.0), (X(580), 0)], 16, Z(z), 12.0), M['vg']))
        GP.append(mat(plathe('pt', [(X(240), 0), (X(240), 6.0), (X(580), 6.0), (X(580), 0)], 16, Z(z), -12.0), M['vg']))
    for (u0, u1) in ((372, 404), (414, 438)): p.append(band(u0, u1, 332, 414, 26.0, M['clo'], 2.0))
    for (u0, u1) in ((292, 310), (318, 336), (448, 470), (476, 494)):
        p.append(band(u0, u1, 332, 414, 26.0, M['slv'], 1.2))
        for sgn in (1, -1): p += [mat(tube_path('cb', [V3(u0 + 2 + (i % 2) * (u1 - u0 - 4), 336 + i * 7, sgn * 27.4) for i in range(12)], 0.45, M['vg'], 5), M['vg'])]
    p.append(mat(bevel(cprism('rl', cp(rrect(280, 412, 600, 426, 3), 0.8), 16.0, 4.0), 0.4, 1), M['blk']))
    for k in range(20): p.append(mat(bevel(gbox('rt', X(290 + k * 15.5), X(284 + k * 15.5), -16.5, 16.5, Z(428), Z(422)), 0.3, 1), M['blk']))
    return J('Handguard', p)

def build_receiver():                                                 # black body under the wing + rear top tube
    p = []
    rc = oloft('Receiver', ostep(600, 1090, 188, 360, HW, 13.0, 11.0, HW + 1.0, 180, 392), crown=0.62, sh=0.42)
    p.append(mat(rc, M['blk']))
    p.append(mat(plathe('rt', [(X(718), 0), (X(718), 10.0), (X(1090), 10.0), (X(1090), 0)], 24, Z(190)), M['blk']))
    for sgn in (1, -1):
        p += dstamp(['TB-7 // SACRED', 'NO. 0413 CROW'], 1000, 345, sgn, HW + 0.5, 30.0, M['gld'])
    return J('Receiver', p)

def build_wing():                                                     # gold-rimmed wing with black/gold feather rows, purple vein, sapphires
    p = []
    for sgn in (1, -1):
        y0 = sgn * (HW + 1.0)
        rim = [arc(i / 20) for i in range(21)]
        top = [(u - 4, v - 26) for u, v in rim]; bot = [(u, v + 6) for u, v in rim]
        p.append(mat(bevel(cprism('wr', cp(top + bot[::-1], 1.0), 1.6, 0.5, y0 + sgn * 0.6), 0.2, 1), M['gld']))
        p.append(line([(u, v - 10) for u, v in rim], y0 + sgn * 2.4, M['blk'], 0.6))
        cov = [(u, v + 4) for u, v in rim] + [(u + 10, min(v + 46, 380)) for u, v in rim[::-1]]
        p.append(mat(bevel(cprism('cv', cp(cov, 1.0), 1.2, 0.4, y0 + sgn * 0.3), 0.2, 1), M['gld']))
        for k in range(14):
            t = 0.08 + k * 0.062; bu, bv = arc(t); tu, tv = arc(max(0, t - 0.09))
            p.append(mat(bevel(cprism('cf', cp(leaf((bu + 8, bv + 10), (tu - 2, tv + 34), 16), 0.5), 0.8, 0.3, y0 + sgn * 1.5), 0.12, 1), M['gld']))
            p.append(line([(bu + 8, bv + 10), (tu - 2, tv + 34)], y0 + sgn * 2.4, M['blk'], 0.3))
        GP.append(mat(tube_path('wv', [V3(u + 6, v + 12, y0 + sgn * 2.6) for u, v in [arc(0.05 + i * 0.9 / 16) for i in range(17)]], 0.9, M['vg'], 6), M['vg']))
        for j in range(4):                                            # feather rows, overlapping toward the body
            for k in range(13):
                t = 0.04 + k * 0.07
                bu, bv = arc(t); tu, tv = arc(max(0, t - 0.15))
                dv = 44 + j * 20; base = (bu + 6, bv + dv); tip = (tu - 6 - j * 4, tv + dv + 30 + j * 6)
                if tip[1] > 396 or base[1] > 388: continue
                m = M['gld'] if (k + j) % 2 else M['blk']
                p.append(mat(bevel(cprism('fe', cp(leaf(base, tip, 24 - j * 2), 0.6), 0.9, 0.35, y0 + sgn * (1.2 - j * 0.25)), 0.15, 1), m))
                p.append(line([base, tip], y0 + sgn * (2.2 - j * 0.25), M['gld'] if m == M['blk'] else M['blk'], 0.3))
                if m == M['blk']: lf = leaf(base, tip, 24 - j * 2); p.append(line(lf + lf[:1], y0 + sgn * (2.1 - j * 0.25), M['gld'], 0.45))
        for k in range(9):
            u, v = arc(0.12 + k * 0.095); p.append(blob('gm', u - 2, v - 13, y0 + sgn * 2.0, 2.6, 1.6, 2.6, M['gem'], 12))
        p.append(blob('gm', 690, 330, y0 + sgn * 2.2, 4.0, 2.2, 4.0, M['gem'], 14)); p.append(ring(690, 330, 6.5, y0 + sgn * 2.0, M['gld'], 0.8))
        p.append(blob('gm', 668, 270, y0 + sgn * 2.2, 3.2, 2.0, 3.2, M['gem'], 14)); p.append(ring(668, 270, 5.5, y0 + sgn * 2.0, M['gld'], 0.7))
    for k in range(6):                                                # top crest feathers along the spine
        u = 880 + k * 30
        p.append(spk((u, 184), (u + 14, 172), (u + 34, 168), 4.0, M['blk'] if k % 2 else M['gld'], 0.0, flat=0.35))
    return J('Wing', p)

def build_bird():                                                     # thunderbird head on the spine, gold beak, glowing eyes
    p = []
    p.append(blob('nk', 968, 165, 0.0, 22.0, 15.0, 16.0, M['blk'], 18, -0.4))
    p.append(blob('hd', 964, 126, 0.0, 19.0, 11.0, 10.5, M['blk'], 18, 0.22))
    p.append(spk((950, 124), (930, 122), (922, 140), 5.5, M['gld'], 0.0, flat=0.6, sides=6))
    p.append(blob('bk', 944, 128, 0.0, 8.0, 5.0, 4.5, M['gld'], 14, 0.15))
    for sgn in (1, -1):
        p.append(blob('ey', 954, 122, sgn * 9.8, 2.4, 1.6, 2.2, M['tp'], 10))
        p.append(blob('br', 952, 118, sgn * 7.5, 9.0, 2.6, 2.2, M['gld'], 10, -0.35))
        for (b, md, tp) in (((972, 118), (988, 112), (1006, 112)), ((978, 124), (994, 120), (1012, 122)), ((982, 132), (998, 130), (1014, 134))):
            p.append(spk(b, md, tp, 3.0, M['blk'], sgn * 6.0, sgn * 7.0, sgn * 8.0, flat=0.45))
        for i in range(5): p.append(blob('sf', 962 + i * 8, 150 + i * 6, sgn * 11.5, 5.0, 2.0, 4.0, M['blk'], 10, -0.5))
    p.append(blob('gb', 886, 180, 0.0, 6.0, 6.0, 5.0, M['gem'], 14)); p.append(mat(bevel(plathe('gr', [(X(878), 0), (X(878), 8.0), (X(894), 8.0), (X(894), 0)], 20, Z(186)), 0.3, 1), M['gld']))
    for o in p:
        if o: o.data.transform(Matrix.Translation((X(965), 0, Z(150))) @ Matrix.Scale(1.4, 4) @ Matrix.Translation((-X(965), 0, -Z(150))))
    return J('Bird', p)

def build_spin():                                                     # hologram star sight (spins)
    p = [mat(plathe('hs', [(X(884), 0), (X(884), 2.0), (X(888), 2.0), (X(888), 0)], 12, Z(176)), M['gld'])]
    GP.append(mat(cprism('hd', [(X(885) + 18 * math.cos(i * math.pi / 12), Z(105) + 18 * math.sin(i * math.pi / 12)) for i in range(24)], 0.3, 0.0), M['cy']))
    star = []
    for i in range(16):
        r = 15 if i % 2 == 0 else 4; a = i * math.pi / 8
        star.append((X(885) + r * math.cos(a), Z(105) + r * math.sin(a)))
    GP.append(mat(cprism('hst', star, 0.8, 0.0), M['tp']))
    p.append(mat(tube_path('hp', [V3(886, 178, 0), V3(886, 150, 0), V3(885, 134, 0)], 0.8, M['gld'], 6), M['gld']))
    return J('SpinCore', p)

GRIP = [(948, 340), (1000, 340), (1032, 470), (1030, 496), (996, 498), (976, 440)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 6), 15.0, 6.0), 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(PL([(962, 360), (994, 356), (1018, 456), (998, 462)], sgn, 15.0, M['gld'], 1.0, 0.3))
        for k in range(5): p.append(mat(bevel(cprism('gf', cp(leaf((976 + k * 6, 372 + k * 18), (998 + k * 6, 392 + k * 18), 8), 0.4), 0.7, 0.3, sgn * 16.3), 0.1, 1), M['blk']))
    return J('Grip', p)

def build_guard():                                                    # long skeleton brace from the handguard to the grip foot
    pts = [(760, 392), (800, 420), (880, 462), (944, 492), (990, 496)]
    out = []
    for k in range(len(pts) - 1):
        (u0, v0), (u1, v1) = pts[k], pts[k + 1]; L = math.hypot(u1 - u0, v1 - v0); nu, nv = -(v1 - v0) / L * 7, (u1 - u0) / L * 7
        tu, tv = (u1 - u0) / L * 3, (v1 - v0) / L * 3
        q = [(u0 - tu - nu, v0 - tv - nv), (u1 + tu - nu, v1 + tv - nv), (u1 + tu + nu, v1 + tv + nv), (u0 - tu + nu, v0 - tv + nv)]
        out.append(mat(bevel(cprism('gd', cp(q, 0.3), 10.0, 3.0), 0.3, 1), M['blk']))
    out.append(mat(bevel(cprism('gt', cp([(880, 376), (948, 372), (952, 410), (884, 404)], 0.6), 8.0, 2.0), 0.3, 1), M['blk']))
    for sgn in (1, -1): out.append(line([(764, 394), (800, 420), (878, 461)], sgn * 9.5, M['gld'], 0.5))
    return J('Guard', out)
TRG = [(906, 352), (916, 352), (918, 372), (910, 388), (904, 384), (908, 370)]

def build_stock():                                                    # stock with silver Celtic wraps, purple knot band, roundel emblem
    p = []
    stp = oloft('Stock', ostep(1080, 1300, 170, 398, HW + 2.0, 15.0, 13.0, HW + 1.0, 176, 392) + ostep(1300, 1314, 176, 392, HW + 1.0, 15.0, 13.0, HW - 3.0, 182, 388), crown=0.6, sh=0.42)
    p.append(mat(stp, M['blk']))
    for (u0, u1) in ((1110, 1150), (1170, 1210), (1240, 1290)): p.append(band(u0, u1, 172, 396, HW + 1.5, M['slv'], 1.2))
    p.append(band(1100, 1300, 326, 346, HW + 1.5, M['clo'], 0.9)) if False else None
    for sgn in (1, -1):
        y = sgn * (HW + 3.0)
        for (u0, u1) in ((1110, 1150), (1170, 1210), (1240, 1290)): p += knot_block(u0 + 3, u1 - 3, 190, 380, sgn, y + sgn * 0.2, M['blk'], 10)
        p.append(PL(rrect(1090, 326, 1300, 346, 2), sgn, HW + 2.6, M['slv'], 1.0, 0.3))
        for (a0, a1) in ((1092, 1236), (1150, 1300)):
            p.append(PL([(a0, 186), (a0 + 26, 186), (a1, 318), (a1 - 26, 318)], sgn, HW + 3.4, M['clo'], 0.9, 0.3))
            p.append(PL([(a1 - 26, 186), (a1, 186), (a0 + 26, 318), (a0, 318)], sgn, HW + 4.2, M['slv'], 0.9, 0.3))
        GP.append(mat(tube_path('kb', [V3(1094 + i * 6.5, 330 + (i % 2) * 12, y) for i in range(32)], 0.55, M['vg'], 5), M['vg']))
        p.append(mat(bevel(cyl('em', P(1180, 270), 18.0, *yy(sgn, HW + 2.0, HW + 4.6), 'Y', 32), 0.5, 1), M['slv']))
        p.append(mat(bevel(cyl('ei', P(1180, 270), 14.0, *yy(sgn, HW + 4.0, HW + 5.2), 'Y', 32), 0.3, 1), M['pur']))
        p.append(bolt_bird(1180, 270, sgn * (HW + 5.4)))
    p.append(mat(bevel(cprism('bp', cp(rrect(1308, 178, 1320, 392, 4), 2), HW - 3.0, 8.0), 0.4, 1), M['gld']))
    return J('Stock', [q for q in p if q])
def bolt_bird(u, v, y):                                               # tiny spread-wing glyph on the roundel
    pts = [(u - 11, v - 4), (u - 3, v - 2), (u, v - 9), (u + 3, v - 2), (u + 11, v - 4), (u + 4, v + 3), (u + 2, v + 9), (u - 2, v + 9), (u - 4, v + 3)]
    return mat(bevel(cprism('bb', cp(pts, 0.3), 0.5, 0.2, y), 0.1, 1), M['slv'])

MAG = [(1046, 394), (1164, 394), (1166, 486), (1048, 486)]
def build_mag():
    p = [mat(bevel(cprism('Mag', cp(MAG, 4), 18.0, 6.0), 0.4, 1), M['blk'])]
    for sgn in (1, -1):
        for k in range(3):
            p.append(PL(rrect(1060 + k * 34, 404, 1082 + k * 34, 476, 3), sgn, 18.0, M['pur'], 0.8, 0.2))
            GP.append(mat(tube_path('mg', [V3(1071 + k * 34, 410, sgn * 18.9), V3(1071 + k * 34, 470, sgn * 18.9)], 0.6, M['vg'], 5), M['vg']))
        for k in range(6): p.append(mat(bevel(gbox('mr', X(1058), X(1052), *yy(sgn, 17.5, 19.0), Z(408 + k * 12), Z(404 + k * 12)), 0.2, 1), M['gld']))
    p.append(mat(bevel(cprism('mb', cp(rrect(1028, 484, 1172, 522, 4), 1.5), 21.0, 5.0), 0.4, 1), M['gld']))
    p.append(mat(bevel(cprism('mb2', cp(rrect(1040, 490, 1160, 514, 3), 1.0), 22.0, 2.0), 0.3, 1), M['blk']))
    return J('Mag', p)

def ring(cu, cv, r, y, m, rr=0.5, n=40): return mat(tube_path('rg', [V3(cu + r * math.cos(i * 2 * math.pi / n), cv + r * math.sin(i * 2 * math.pi / n), y) for i in range(n + 1)], rr, m, 6), m)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shroud'] = build_shroud(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver()
    O['Wing'] = build_wing(); O['Bird'] = build_bird(); O['SpinCore'] = build_spin(); O['Grip'] = build_grip(); O['Guard'] = build_guard()
    O['Stock'] = build_stock(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = J('RecoilBolt', [mat(bevel(plathe('cb', [(X(700), 0), (X(700), 7.0), (X(724), 7.0), (X(724), 0)], 20, Z(190)), 0.4, 1), M['gld']),
                                       mat(bevel(cyl('ch', P(712, 190), 3.0, -24.0, 24.0, 'Y', 12), 0.3, 1), M['gld'])])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(910, 354), 'Mag': P3(1105, 394), 'RecoilBolt': P3(712, 190), 'SpinCore': P3(885, 140)})

run(build_all, 'dch')
