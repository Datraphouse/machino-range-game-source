# DARK DRAGOON - Mythic dragon sniper (showcase detail kit). Ref: Mythic Grade/Dark Dragoon.jpg (turnaround: side, top, front, back;
# side grid refs/myth/ddg_grid.png 1 px = 1 ref px, 1.2 mm/px, bore V 110 = dragon mouth, muzzle left). Part list read off the sheet:
#  HEAD (muzzle): black scaled skull tapering to the snout, open jaw (upper + lower) with steel teeth, bore + purple glow ring in the
#    mouth, void turbine in the throat (SpinCore), 4 glowing purple eyes (two per side, "multiple-eye gaze"), brow ridges, nostrils,
#    crest of back-swept horns, front nose horn, chin hook, long under-jaw spikes sweeping back, cheek spikes and a radial frill
#    (front view starburst), diamond scales on the cheeks, gunmetal collar where it meets the barrel.
#  BARREL: long square chamfered shroud, angled side vents, purple void-lightning channel along the lower side, dorsal spine row
#    (hooked back, growing toward the receiver), ventral spikes, engraved BLACK DRAGOON stamp, rear collar.
#  RECEIVER: tapered front with slanted name plate + 2 screws + white LED strip, purple lightning inlay panel in a gunmetal frame,
#    ammo display (glowing digits), black dragon-scale plating (side patch + diamond scales on top), optic rail with teeth,
#    magwell collar, huge black spikes sweeping down under the front, charging handle (RecoilBolt) on the right.
#  OPTIC: long scope tube with objective bell + hood + lens, eyepiece bell + lens, knurl rings, saddle with top + side turrets,
#    two rings with legs, diamond dragon-scale skin, spikes along the top (and fanned at +-35 deg).
#  MAG: ornate engraved box (border, inner frame, chevron knot columns), purple window, flared base. TRIGGER + guard loop.
#  STOCK: thumbhole stock (upper beam, rear stock, grip), purple inlay panel, scale patch, stamp, rubber butt pad with ribs,
#    toe step, sling loop, black spiky crest behind the optic.
# Moving: Trigger, Mag, RecoilBolt (charging handle), SpinCore (throat turbine).
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'ddg', 'assets_leg_ddg', 'ddg.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 110, 1.2
C0 = (-0.59, 0, 0.02)
def rel(dx, dy, dz): return (C0[0] + dx * 1.5, C0[1] + dy * 1.5, C0[2] + dz * 1.5)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zhead': ((0.16, 0.36, 0.16), (-0.13, 0, 0.0)), 'zrcv': ((-0.70, 0.52, 0.16), (-0.90, 0, 0.0)), 'zrear': ((-0.98, 0.52, 0.06), (-1.08, 0, -0.04))}
GROUPS = {'upper': ['Head', 'Barrel', 'Optic', 'GlowVents', 'GlowLens'], 'lower': ['Receiver', 'Trigger', 'Guard', 'RecoilBolt', 'SpinCore'], 'attach': ['Stock', 'Grip', 'Mag']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(4471)

def materials():
    base_materials()
    M['scl'] = wornH('ddg_scl', '#121216', '#1a1a20', metal=0.8, rough=0.24, wear='#3e3e4a', edge=0.9, scratch=0.4, dirt=0.3, seed=44711)
    M['gun'] = wornH('ddg_gun', '#3c3e44', '#2e3036', metal=0.9, rough=0.32, wear='#a4a8b0', edge=1.8, scratch=1.0, dirt=0.6, seed=44712)
    M['blk'] = wornH('ddg_blk', '#151517', '#0d0d0f', metal=0.7, rough=0.36, wear='#55565e', edge=1.4, scratch=0.7, seed=44713)
    M['pur'] = wornH('ddg_pur', '#3a2472', '#22134a', metal=0.35, rough=0.22, wear='#8a6ae0', edge=0.8, scratch=0.4, dirt=0.3, seed=44714)
    M['stl'] = wornH('ddg_stl', '#8c8e94', '#6c6e74', metal=1.0, rough=0.26, wear='#d4d6dc', edge=1.4, scratch=0.8, dirt=0.5, seed=44715)
    M['grp'] = wornH('ddg_grp', '#18181c', '#222228', metal=0.1, rough=0.66, wear='#4a4a52', edge=1.2, seed=44716)
    energy('lens', '#1c1630', 0.6); energy('vg', '#9a66ff', 7.0); energy('cy', '#6a3cff', 3.0); energy('tp', '#d8e2ff', 5.0)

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

# ---------------------------------------------------------------- HEAD (muzzle)
HEAD = [(12, 90, 104, 8), (40, 83, 106, 15), (70, 79, 108, 21), (110, 75, 112, 27), (150, 75, 116, 30), (196, 80, 120, 27)]
def hw_head(u):
    for (a, _, _, h0), (b, _, _, h1) in zip(HEAD, HEAD[1:]):
        if a <= u <= b: return (h0 + (h1 - h0) * (u - a) / (b - a)) * MMPX
    return HEAD[-1][3] * MMPX
BV = 110
def build_head():
    p = []
    st = [(X(u), Z(vt), Z(vb), hw * MMPX, hw * MMPX * 0.42, hw * MMPX * 0.3) for u, vt, vb, hw in HEAD]
    p.append(mat(oloft('Head', st, crown=0.8, sh=0.5), M['scl']))
    jaw = [(16, 117, 127, 7), (60, 115, 136, 14), (110, 112, 136, 20), (150, 108, 128, 22)]
    p.append(mat(oloft('jaw', [(X(u), Z(vt), Z(vb), hw * MMPX, hw * MMPX * 0.3, hw * MMPX * 0.4) for u, vt, vb, hw in jaw], crown=0.7, sh=0.5), M['scl']))
    p.append(mat(plathe('bore', [(X(20), 0), (X(20), 10.0), (X(150), 10.0), (X(150), 0)], 24, Z(BV)), M['blk']))
    p.append(mat(plathe('bh', [(X(19.4), 0), (X(19.4), 6.0), (X(21), 6.0), (X(21), 0)], 20, Z(BV)), M['blk']))
    GP.append(mat(plathe('mr', [(X(17), 7.0), (X(17), 12.0), (X(22), 12.0), (X(22), 7.0)], 28, Z(BV)), M['vg']))
    p.append(mat(bevel(cprism('cl', cp(rrect(188, 74, 204, 126, 3), 1.0), 33.0, 10.0), 0.4, 1), M['gun']))
    p.append(blob('snr', 52, 82, 0.0, 34.0, 7.0, 5.0, M['scl'], 16, 0.08))          # snout ridge plate
    p.append(blob('skc', 128, 76, 0.0, 44.0, 16.0, 7.0, M['scl'], 18, 0.02))        # skull cap
    for sgn in (1, -1):
        # sculpted skull: brow ridges over each eye, cheekbone ridge, jaw plate, temple plate
        for (eu, ev, ry) in ((37, 93, 3.4), (64, 90, 4.0)):
            y = sgn * (hw_head(eu) - 1.2)
            p.append(blob('sk', eu, ev, y, 6.6, 2.6, 4.8, M['blk'], 12))
            GP.append(blob('eye', eu, ev, y + sgn * 1.1, ry, 2.3, ry * 0.75, M['vg'], 12))
            p.append(blob('brow', eu + 4, ev - 6.5, y - sgn * 0.4, 10.0, 3.6, 3.2, M['scl'], 12, -0.28))
        p.append(blob('chk', 112, 101, sgn * (hw_head(112) - 1.0), 46.0, 4.6, 6.0, M['scl'], 18, 0.06))
        p.append(blob('tmp', 150, 86, sgn * (hw_head(150) - 2.0), 30.0, 5.0, 9.0, M['scl'], 16, -0.12))
        p.append(blob('jp', 70, 128, sgn * 15.0, 42.0, 4.0, 7.0, M['scl'], 16, 0.12))
        p.append(blob('ns', 12.2, 95, sgn * 4.0, 2.4, 1.6, 1.6, M['blk'], 8))
        # teeth (dark steel)
        for k in range(9):
            u = 24 + k * 9; y = sgn * (hw_head(u) * 0.78)
            p.append(spk((u, 102), (u + 1, 108), (u + 2, 114.5), 2.8, M['gun'], y, flat=0.75, sides=5))
            if u < 104: p.append(spk((u + 4, 120), (u + 4.5, 115), (u + 5, 109.5), 2.5, M['gun'], sgn * (hw_head(u) * 0.66), flat=0.75, sides=5))
        p.append(spk((22, 103), (21, 109), (20, 116), 3.4, M['gun'], sgn * 6.0, flat=0.75, sides=5))       # fangs
        p.append(spk((24, 121), (24, 114), (23, 107), 3.0, M['gun'], sgn * 6.5, flat=0.75, sides=5))
        # cheek diamond scales
        p += scale_patch(74, 186, 86, 106, sgn, lambda u: hw_head(u) - 0.3, M['scl'], 6, 4.5, 1.0)
        # crest mane: three rows of heavy blades swept back
        for (b, md, tp, r) in (((95, 80), (118, 64), (150, 56), 9.0), ((125, 78), (160, 56), (210, 48), 11.0), ((180, 84), (230, 74), (280, 70), 7.0), ((60, 82), (78, 70), (98, 64), 6.0)):
            p.append(spk(b, md, tp, r, M['scl'], sgn * 9.0, sgn * 11.0, sgn * 12.0, flat=0.36))
        for (b, md, tp, r) in (((110, 84), (140, 70), (178, 60), 8.0), ((150, 86), (185, 74), (225, 66), 7.0), ((80, 86), (100, 74), (124, 68), 5.5)):
            p.append(spk(b, md, tp, r, M['scl'], sgn * 20.0, sgn * 28.0, sgn * 36.0, flat=0.36))
        for (b, md, tp, r, y0, y1) in (((110, 100), (140, 101), (172, 104), 6.5, 28.0, 50.0), ((130, 108), (165, 112), (202, 120), 6.5, 30.0, 56.0), ((150, 96), (180, 96), (214, 98), 6.0, 32.0, 58.0)):
            p.append(spk(b, md, tp, r, M['scl'], sgn * y0, sgn * (y0 + y1) / 2, sgn * y1, flat=0.36))
        for (b, md, tp, r) in (((100, 128), (150, 150), (205, 175), 9.0), ((125, 126), (180, 140), (232, 150), 7.5), ((145, 122), (210, 132), (280, 150), 7.0), ((75, 132), (110, 152), (150, 165), 6.0)):
            p.append(spk(b, md, tp, r, M['scl'], sgn * 12.0, sgn * 14.0, sgn * 16.0, flat=0.36))
        # radial frill (front-view starburst)
        for (uc, rad, out, back, n0) in ((138, 1.0, 50.0, 75, 0), (96, 0.92, 34.0, 50, 1)):
            for th in (-55, -25, 5, 35, 62):
                a = math.radians(th + n0 * 12); ry_, rz_ = hw_head(uc) * 0.85 * rad, 22.0 * rad
                b3 = Vector((X(uc), sgn * ry_ * math.cos(a), Z(96) + rz_ * math.sin(a)))
                dr = Vector((0, sgn * math.cos(a), math.sin(a)))
                m3 = b3 + dr * out * 0.55 + Vector((-back * 0.4 * MMPX, 0, 0)); t3 = b3 + dr * out + Vector((-back * MMPX, 0, 0))
                p.append(horn(bez(b3, m3, t3), 7.0 if rad == 1.0 else 5.0, M['scl'], 0.38))
    p.append(spk((24, 90), (22, 74), (18, 58), 7.0, M['scl'], 0.0, flat=0.5))
    p.append(spk((40, 84), (48, 74), (60, 70), 4.5, M['scl'], 0.0, flat=0.45))
    p.append(spk((160, 78), (178, 66), (198, 62), 7.0, M['scl'], 0.0, flat=0.4))
    p.append(spk((26, 124), (24, 140), (22, 160), 5.5, M['scl'], 0.0, flat=0.5))
    return J('Head', p)

def build_spin():                                                     # void turbine in the mouth, spins around the bore
    p = [mat(plathe('hub', [(X(16.5), 0), (X(16.5), 3.2), (X(20.5), 3.2), (X(20.5), 0)], 16, Z(BV)), M['gun'])]
    for k in range(6):
        f = mat(bevel(gbox('fin', X(20.4), X(17.2), -0.8, 0.8, Z(BV) + 2.6, Z(BV) + 7.2), 0.15, 1), M['stl'])
        p.append(rotX(f, k * math.pi / 3 + 0.3, Z(BV)))
    return J('SpinCore', p)

# ---------------------------------------------------------------- BARREL
def build_barrel():
    p = []
    br = oloft('Barrel', ostep(196, 556, 80, 120, 31.0, 10.0, 8.0), crown=0.7, sh=0.5)
    for k in range(14):
        u = 222 + k * 7.6
        pocket(br, [(u, 101), (u + 3.6, 101), (u + 8.6, 89), (u + 5.0, 89)], 31.0, 2.4, (1, -1), 0.4)
    pocket(br, rrect(206, 106, 550, 113, 2), 31.0, 3.0, (1, -1), 0.6)
    dseams(br, [[(340, 92), (540, 92)], [(340, 99), (540, 99)]], 1, 31.0, 0.8, 0.6); dseams(br, [[(340, 92), (540, 92)], [(340, 99), (540, 99)]], -1, 31.0, 0.8, 0.6)
    p.append(mat(br, M['scl']))
    for sgn in (1, -1):
        p.append(PL(rrect(208, 107, 548, 112, 2), sgn, 28.6, M['pur'], 0.8, 0.2))
        zap(212, 380, 109.5, 1.8, sgn * 29.5, 3 + (sgn > 0), 0.55, 30); zap(380, 544, 109.5, 1.8, sgn * 29.5, 5 + (sgn > 0), 0.55, 30)
        p += dstamp(['BLACK DRAGOON'], 440, 103.3, sgn, 31.0, 40.0, M['stl'])
        p += dscrews([(212, 103.5), (540, 103.5)], sgn, 31.0, 1.3, M['stl'], 0.8)
    p.append(mat(bevel(cprism('cl2', cp(rrect(548, 76, 562, 124, 3), 1.0), 34.0, 10.0), 0.4, 1), M['gun']))
    for k in range(14):                                               # dorsal spines, hooked back
        u = 262 + k * 23; h = 10 + k * 0.6
        p.append(spk((u, 84), (u + 5, 80 - h * 0.6), (u + 15, 80 - h), 3.2 + k * 0.08, M['scl'], 0.0, flat=0.42))
    for k in range(5):
        u = 205 + k * 18
        p.append(spk((u, 116), (u + 10, 126), (u + 22, 134), 3.0, M['scl'], 0.0, flat=0.45))
    for k in range(3):
        u = 452 + k * 18
        p.append(spk((u, 116), (u + 7, 123), (u + 14, 128), 2.4, M['scl'], 0.0, flat=0.45))
    return J('Barrel', p)

# ---------------------------------------------------------------- RECEIVER
RCV = [(552, 74, 126, 41.0), (640, 64, 128, 44.0), (822, 64, 128, 44.0)]
def hw_rcv(u):
    if u <= 640: return 41.0 + 3.0 * (u - 552) / 88
    return 44.0
def build_receiver():
    p = []
    rc = oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 12.0, 9.0) for u, vt, vb, hw in RCV], crown=0.62, sh=0.42)
    pocket(rc, rrect(780, 88, 808, 98, 2), 44.0, 4.0, (-1,), 0.4)
    p.append(mat(rc, M['gun']))
    p.append(mat(bevel(cprism('mw', cp(rrect(644, 118, 752, 134, 3), 1.0), 26.0, 6.0), 0.4, 1), M['gun']))
    for sgn in (1, -1):
        p.append(PL([(566, 88), (646, 72), (650, 82), (570, 98)], sgn, 43.0, M['gun'], 1.7, 0.5))
        p += dscrews([(596, 85), (632, 78)], sgn, 44.7, 1.6, M['stl'], 1.0)
        p.append(text_plate('DRAGOON', 612, 85.5, 5.0, sgn, 41.75, M['stl'], 0.12) if False else None)
        GP.append(mat(tube_path('led', [V3(566, 104, sgn * 42.2), V3(606, 104, sgn * 43.6)], 1.2, M['tp'], 6), M['tp']))
        p.append(PL(rrect(610, 76, 772, 122, 5), sgn, 44.0, M['gun'], 1.2, 0.5))
        p.append(PL(rrect(616, 81, 766, 117, 4), sgn, 45.0, M['pur'], 0.8, 0.3))
        lightning((620, 84, 762, 114), sgn * 45.9, 21 + (sgn > 0), 6, 0.6)
        p.append(PL(rrect(688, 84, 736, 93, 1.5), sgn, 46.0, M['blk'], 0.8, 0.2))
        p.append(text_plate('07 05', 712, 88.5, 6.0, sgn, 46.9, M['vg'], 0.15))
        p += scale_patch(774, 820, 76, 122, sgn, 44.0, M['scl'], 5, 4, 1.2)
        for (b, md, tp, r) in (((500, 114), (536, 140), (566, 172), 5.5), ((516, 116), (548, 136), (574, 160), 4.8), ((534, 118), (560, 132), (582, 150), 4.2), ((486, 112), (518, 140), (546, 162), 4.6)):
            p.append(spk(b, md, tp, r, M['scl'], sgn * 9.0, sgn * 10.0, sgn * 11.0, flat=0.45))
    ztop = Z(64)
    for i in range(6):
        u = 572 + i * 14
        for j in range(-2, 3):
            if u < 640 and abs(j) == 2: continue
            p.append(diamond_top(u + (7 if j % 2 else 0), j * 10.0, Z(74 - (u - 552) * 10 / 88) if u < 640 else ztop, 7.0, 5.2, M['scl']))
    p.append(drail(664, 806, 61, 13.0, M['blk'], 8, 4.5))
    p.append(mat(bevel(cyl('kn', P(794, 93), 5.0, -54.0, -38.0, 'Y', 16), 0.6, 1), M['stl']) if False else None)
    return J('Receiver', p)

def build_bolt():                                                     # charging handle, right side
    p = [mat(bevel(gbox('cs', X(806), X(782), -44.5, -40.0, Z(97), Z(89)), 0.4, 1), M['gun']),
         mat(bevel(cyl('kn', P(800, 93), 4.0, -55.0, -43.0, 'Y', 16), 0.4, 1), M['stl']),
         blob('kb', 800, 93, -57.0, 6.0, 4.0, 6.0, M['scl'], 14)]
    return J('RecoilBolt', p)

# ---------------------------------------------------------------- OPTIC
OV = 36
def build_optic():
    p = []
    prof = [(626, 0), (626, 22), (628, 25), (662, 25), (668, 18), (672, 16.5), (806, 16.5), (810, 19), (814, 22), (848, 22), (851, 19), (851, 0)]
    p.append(mat(plathe('Optic', [(X(u), r * MMPX) for u, r in prof], 40, Z(OV)), M['gun']))
    p.append(mat(plathe('hood', [(X(616), 21.5 * MMPX), (X(616), 25.6 * MMPX), (X(628), 25.6 * MMPX), (X(628), 21.5 * MMPX)], 40, Z(OV)), M['blk']))
    GL.append(mat(plathe('ol', [(X(623), 0), (X(623), 21.8 * MMPX), (X(626.6), 21.8 * MMPX), (X(626.6), 0)], 32, Z(OV)), M['lens']))
    GL.append(mat(plathe('el', [(X(850), 0), (X(850), 17 * MMPX), (X(852), 17 * MMPX), (X(852), 0)], 32, Z(OV)), M['lens']))
    for k in range(7): p.append(mat(plathe('kr', [(X(632 + k * 4), 24 * MMPX), (X(632 + k * 4), 25.8 * MMPX), (X(634 + k * 4), 25.8 * MMPX), (X(634 + k * 4), 24 * MMPX)], 32, Z(OV)), M['blk']))
    for k in range(7): p.append(mat(plathe('kr', [(X(818 + k * 4), 21 * MMPX), (X(818 + k * 4), 22.8 * MMPX), (X(820 + k * 4), 22.8 * MMPX), (X(820 + k * 4), 21 * MMPX)], 32, Z(OV)), M['blk']))
    p.append(mat(bevel(cprism('sd', cp(rrect(728, 14, 756, 58, 4), 1.5), 24.0, 6.0), 0.5, 1), M['gun']))
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('tw', P(742, OV), 10.8, *yy(sgn, 22.0, 34.0), 'Y', 24), 0.5, 1), M['gun']))
        p.append(mat(bevel(cyl('tc', P(742, OV), 12.4, *yy(sgn, 33.0, 39.0), 'Y', 24), 0.6, 1), M['blk']))
        p += dscrews([(732, 52), (752, 52)], sgn, 24.0, 1.2, M['stl'], 0.8)
    p.append(mat(bevel(cyl('tt', (X(742), 0), 10.0, Z(16), Z(5), 'Z', 24), 0.5, 1), M['gun']))
    p.append(mat(bevel(cyl('ttc', (X(742), 0), 11.6, Z(8), Z(2), 'Z', 24), 0.6, 1), M['blk']))
    for uc in (690, 790):
        p.append(mat(plathe('rg', [(X(uc - 7), 15.5 * MMPX), (X(uc - 7), 20.5 * MMPX), (X(uc + 7), 20.5 * MMPX), (X(uc + 7), 15.5 * MMPX)], 32, Z(OV)), M['blk']))
        p.append(mat(bevel(cprism('lg', cp(rrect(uc - 7, 50, uc + 7, 62, 2), 0.6), 14.0, 3.0), 0.3, 1), M['blk']))
        for sgn in (1, -1): p += dscrews([(uc, 56)], sgn, 14.0, 1.4, M['stl'], 0.8)
    rt = 16.5 * MMPX
    for (ua, ub) in ((676, 722), (762, 802)):
        col = 0; u = ua
        while u <= ub:
            for k in range(14):
                a = (k + (0.5 if col % 2 else 0)) * 2 * math.pi / 14
                d = diamond_top(u, 0.0, Z(OV) + rt, 5.0, 4.4, M['scl'], 1.4)
                p.append(rotX(d, a, Z(OV)))
            u += 7.5; col += 1
    for u in list(range(636, 724, 14)) + list(range(764, 806, 14)):
        rr_ = 25 if u < 664 else 16.5
        for a in (0.0, 0.6, -0.6):
            h = 0.6 if a else 1.0
            s_ = spk((u, OV - rr_ + 3), (u + 5, OV - rr_ - 9 * h), (u + 14, OV - rr_ - 19 * h), 4.0 if not a else 3.0, M['scl'], 0.0, flat=0.45)
            p.append(rotX(s_, a, Z(OV)) if a else s_)
    return J('Optic', p)

# ---------------------------------------------------------------- MAG, TRIGGER, GUARD, GRIP
MAG = [(652, 124), (742, 124), (744, 214), (738, 222), (656, 222), (650, 214)]
def build_mag():
    p = [mat(bevel(cprism('Mag', cp(MAG, 4), 18.0, 6.0), 0.4, 1), M['gun'])]
    for sgn in (1, -1):
        y = sgn * 18.1
        p.append(line([(662, 134), (734, 134), (734, 208), (662, 208), (662, 134)], y, M['stl'], 0.6))
        p.append(line([(668, 140), (728, 140), (728, 202), (668, 202), (668, 140)], y, M['stl'], 0.45))
        for cu in (676, 720):
            for v in range(146, 198, 9):
                p.append(line([(cu - 4, v), (cu, v + 4.5), (cu + 4, v)], y, M['stl'], 0.4))
                p.append(line([(cu - 4, v + 4.5), (cu, v + 9), (cu + 4, v + 4.5)], y, M['stl'], 0.4))
        p.append(PL(rrect(692, 148, 704, 194, 2), sgn, 18.0, M['pur'], 0.9, 0.2))
        GP.append(mat(tube_path('mw', [V3(698, 152, sgn * 19.0), V3(697, 170, sgn * 19.0), V3(699, 190, sgn * 19.0)], 0.6, M['vg'], 5), M['vg']))
    p.append(mat(bevel(cprism('bs', cp(rrect(646, 214, 748, 226, 3), 0.8), 21.0, 4.0), 0.3, 1), M['scl']))
    return J('Mag', p)

GRIP = [(792, 124), (840, 124), (860, 170), (852, 190), (838, 198), (812, 198), (804, 184)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 6), 17.0, 6.0), 0.5, 1), M['grp'])]
    for sgn in (1, -1):
        for k in range(6): p.append(mat(tube_path('gr', [V3(808 + k * 3, 140 + k * 9, sgn * 17.0), V3(836 + k * 3, 140 + k * 9, sgn * 17.0)], 0.7, M['blk'], 5), M['blk']))
        p.append(PL(rrect(812, 192, 846, 197, 1), sgn, 16.0, M['gun'], 1.0, 0.2) if False else None)
    return J('Grip', [q for q in p if q])

def build_guard():
    pts = [(752, 128), (754, 150), (766, 161), (796, 161), (803, 150)]
    out = []
    for k in range(len(pts) - 1):
        (u0, v0), (u1, v1) = pts[k], pts[k + 1]; L = math.hypot(u1 - u0, v1 - v0); nu, nv = -(v1 - v0) / L * 3, (u1 - u0) / L * 3
        tu, tv = (u1 - u0) / L * 1.5, (v1 - v0) / L * 1.5
        q = [(u0 - tu - nu, v0 - tv - nv), (u1 + tu - nu, v1 + tv - nv), (u1 + tu + nu, v1 + tv + nv), (u0 - tu + nu, v0 - tv + nv)]
        out.append(mat(bevel(cprism('gd', cp(q, 0.2), 8.0, 2.0), 0.25, 1), M['gun']))
    return J('Guard', out)
TRG = [(772, 128), (780, 128), (782, 142), (776, 154), (770, 150), (774, 140)]

# ---------------------------------------------------------------- STOCK
SR = [(866, 64), (975, 68), (981, 74), (981, 176), (972, 182), (920, 182), (916, 172), (880, 180), (856, 176), (888, 132), (866, 128)]
def build_stock():
    p = []
    p.append(mat(bevel(cprism('Stock', cp([(930, 64), (975, 68), (981, 74), (981, 176), (972, 182), (858, 182), (852, 176)], 6), 41.0, 11.0), 0.5, 1), M['gun']))
    p.append(mat(bevel(cprism('bm', cp([(812, 64), (936, 64), (888, 132), (838, 132), (812, 128)], 5), 41.0, 11.0), 0.5, 1), M['gun']))
    p.append(mat(bevel(cprism('toe', cp(rrect(918, 176, 974, 188, 3), 1.0), 30.0, 7.0), 0.4, 1), M['blk']))
    p.append(mat(bevel(cprism('pad', cp(rrect(974, 70, 988, 182, 4), 2), 39.0, 10.0), 0.5, 1), M['grp']))
    for k in range(9): p.append(mat(bevel(gbox('pr', X(990), X(986), -30.0, 30.0, Z(80 + k * 11.5), Z(84 + k * 11.5)), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(912, 92, 968, 166, 5), sgn, 41.0, M['scl'], 1.2, 0.5))
        p.append(PL(rrect(918, 97, 962, 161, 4), sgn, 42.0, M['pur'], 0.8, 0.3))
        lightning((922, 100, 958, 158), sgn * 42.9, 61 + (sgn > 0), 4, 0.55)
        p += dscrews([(916, 96), (964, 96), (916, 162), (964, 162)], sgn, 42.2, 1.3, M['stl'], 0.8)
        p += scale_patch(818, 870, 74, 124, sgn, 41.0, M['scl'], 5, 4, 1.2)
        p += dstamp(['ORBITAL DRAGOON MK IX', 'VOID .408   DGN-7'], 948, 76, sgn, 41.0, 44.0, M['stl'])
        p += drivets(904, 968, 11, 173, sgn, 41.0, 0.9, M['stl'], 0.6)
    p.append(dloop((944, 186), -1, 20.0, 6.0, M['blk']))
    for k in range(7):                                                # black spiky crest behind the optic
        u = 790 + k * 18; y = (1 if k % 2 else -1) * (6.0 + k * 1.2)
        p.append(spk((u, 70), (u + 14, 62 - k * 0.3), (u + 34, 58 - k * 0.6), 5.0, M['scl'], y, y * 1.2, y * 1.5, flat=0.45))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Head'] = build_head(); O['SpinCore'] = build_spin(); O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Stock'] = build_stock(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Guard'] = build_guard()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['stl'])
    O['RecoilBolt'] = build_bolt()
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(776, 130), 'Mag': P3(698, 124), 'RecoilBolt': P3(800, 93), 'SpinCore': P3(32, BV)})

run(build_all, 'ddg')
