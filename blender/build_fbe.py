# FLAMEBURST ENGINE - Mythic engine-driven rocket launcher. Ref: "Flameburst Engine ref.jpg" (left profile). Grid refs/myth/fbe_grid.png, 1.0 mm/px, bore V 187.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'fbe', 'assets_leg_fbe', 'fbe.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 187, 1.0
C0 = (-0.56, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 2.3, C0[1] + dy * 2.3, C0[2] + dz * 2.3)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'GlowVents'], 'lower': ['SpinCore', 'Mag', 'Trigger', 'RecoilBolt'], 'attach': ['Grip', 'Leg', 'GlowLens']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9906)

def materials():
    base_materials()
    M['red'] = wornH('fbe_red', '#9a1a16', '#7a1412', metal=0.35, rough=0.38, wear='#c8c8c8', edge=0.9, scratch=0.7, dirt=0.4, seed=99601)
    M['chr'] = wornH('fbe_chr', '#c4c6ca', '#a8aab0', metal=1.0, rough=0.18, wear='#f0f0f0', edge=0.4, scratch=0.4, dirt=0.2, seed=99602)
    M['dk'] = wornH('fbe_dk', '#34363a', '#26282c', metal=0.8, rough=0.42, wear='#7a7e86', edge=0.6, scratch=0.5, dirt=0.4, seed=99603)
    M['pol'] = wornH('fbe_pol', '#26272a', '#1c1d20', metal=0.0, rough=0.62, wear='#55575c', edge=0.5, scratch=0.3, dirt=0.4, seed=99604)
    M['cu'] = wornH('fbe_cu', '#b86a3a', '#9a5430', metal=1.0, rough=0.3, wear='#e0a070', edge=0.4, scratch=0.3, seed=99605)
    M['brs'] = wornH('fbe_brs', '#b8963a', '#9a7a2e', metal=1.0, rough=0.28, wear='#e6c870', edge=0.4, seed=99606)
    M['burn'] = wornH('fbe_burn', '#8a8c94', '#4a5a90', metal=1.0, rough=0.3, wear='#c8a070', edge=0.6, scratch=0.4, dirt=0.3, seed=99607)
    M['rub'] = wornH('fbe_rub', '#1e1f22', '#151618', metal=0.0, rough=0.8, wear='#3a3c40', edge=0.3, seed=99608)
    energy('lens', '#ff5030', 0.6); energy('vg', '#ff7a20', 6.0); energy('cy', '#ff3020', 4.0); energy('tp', '#ffb060', 3.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['vg'], M['cy'], M['tp']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.0, ch=0.4):
    return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.12, 1), m)
def wire(pts, y, m, r=0.4, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.4, m=None, n=10): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 3.0, b), 'Y', n), 0.2, 1), m or M['stl'])
def slot_screw(x, y, sgn, d, r=1.6, m=None):
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 2.3, X(x) + r * 2.3, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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
def spl(pts, n=4):
    P_ = pts + pts[:3]; out = []
    for i in range(len(pts)):
        p0, p1, p2, p3 = P_[i], P_[i + 1], P_[i + 2], P_[i + 3]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out
def strip(pts, w, hw, m, ch=1.0):                                    # flat band along a polyline (guards, loops)
    out = []
    for k in range(len(pts) - 1):
        (u0, v0), (u1, v1) = pts[k], pts[k + 1]; L = math.hypot(u1 - u0, v1 - v0) or 1; nu, nv = -(v1 - v0) / L * w / 2, (u1 - u0) / L * w / 2
        tu, tv = (u1 - u0) / L * 1.5, (v1 - v0) / L * 1.5
        q = [(u0 - tu - nu, v0 - tv - nv), (u1 + tu - nu, v1 + tv - nv), (u1 + tu + nu, v1 + tv + nv), (u0 - tu + nu, v0 - tv + nv)]
        out.append(mat(bevel(cprism('sp', cp(q, 0.2), hw, ch), 0.25, 1), m))
    return out






def xtube(u0, u1, v, r, y, m, n=24): return mat(bevel(plathe('xt', [(X(u0), 0), (X(u0), r), (X(u1), r), (X(u1), 0)], n, Z(v), y), 0.5, 1), m)
def blk(u0, u1, v0, v1, hw, m, ch=0.6): return mat(bevel(gbox('bk', X(u1), X(u0), -hw, hw, Z(v1), Z(v0)), ch, 1), m)
def dens(pts, n=4):
    out = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        for k in range(n): t = k / n; out.append((a + (c - a) * t, b + (d - b) * t))
    out.append(pts[-1]); return out
def tube(pts, r, m, n=10): return mat(tube_path('tb', [Vector((X(u), y, Z(v))) for u, v, y in pts], r, m, n), m)

def build_barrels():                                                 # burnt exhaust bell (front) + finned engine head (rear)
    p = []
    p.append(mat(bevel(plathe('bell', [(X(10), 50.0), (X(10), 58.0), (X(26), 57.0), (X(60), 50.0), (X(100), 46.0), (X(100), 40.0), (X(60), 44.0), (X(16), 51.0)], 40, Z(187)), 0.6, 1), M['burn']))
    for u in (92, 104): p.append(mat(bevel(plathe('cl', [(X(u), 0), (X(u), 50.0), (X(u + 8), 50.0), (X(u + 8), 0)], 36, Z(187)), 0.8, 1), M['dk']))
    p.append(mat(bevel(plathe('eh', [(X(1010), 0), (X(1010), 52.0), (X(1030), 52.0), (X(1030), 44.0), (X(1110), 44.0), (X(1110), 50.0), (X(1132), 50.0), (X(1140), 40.0), (X(1140), 0)], 36, Z(190)), 0.8, 1), M['chr']))
    for k in range(8): p.append(mat(bevel(plathe('fin', [(X(1036 + k * 9), 44.0), (X(1036 + k * 9), 54.0), (X(1041 + k * 9), 54.0), (X(1041 + k * 9), 44.0)], 36, Z(190)), 0.4, 1), M['dk']))
    p.append(mat(bevel(plathe('bc', [(X(1140), 0), (X(1140), 22.0), (X(1146), 18.0), (X(1146), 0)], 24, Z(190)), 0.5, 1), M['dk']))
    p.append(mat(bevel(cyl('knob', P(1060, 124), 12.0, -12.0, 12.0, 'Z', 18), 0.8, 1), M['chr']))
    p.append(mat(bevel(cyl('knb', P(1060, 134), 7.0, -7.0, 7.0, 'Z', 14), 0.5, 1), M['dk']))
    for sgn in (1, -1):
        p.append(blk(1040, 1100, 228, 246, 10.0, M['dk'], 2.0))
        for u in (1050, 1090): p.append(mat(bevel(cyl('hb', P(u, 190), 7.0, *yy(sgn, 46.0, 56.0), 'Y', 12), 0.6, 1), M['chr']))
    return J('Barrels', p)

def build_core():                                                    # exposed engine: pulleys + belt spin when firing
    p = []
    p.append(mat(bevel(cyl('pu1', P(250, 200), 26.0, -30.0, 30.0, 'Y', 28), 1.2, 1), M['dk']))
    p.append(mat(bevel(cyl('pu2', P(330, 178), 18.0, -24.0, 24.0, 'Y', 24), 1.0, 1), M['chr']))
    p.append(mat(bevel(cyl('pu3', P(380, 205), 13.0, -20.0, 20.0, 'Y', 20), 0.8, 1), M['dk']))
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('hub', P(250, 200), 10.0, *yy(sgn, 29.0, 34.0), 'Y', 16), 0.6, 1), M['chr']))
        for k in range(6):
            a = k * math.pi / 3
            p.append(mat(bevel(cyl('sp', P(250 + 17 * math.cos(a), 200 + 17 * math.sin(a)), 4.0, *yy(sgn, 29.0, 31.5), 'Y', 8), 0.3, 1), M['dk']))
        belt = [(250 + 28 * math.cos(t), 200 + 28 * math.sin(t)) for t in [math.pi * (0.5 + i / 8) for i in range(9)]] + [(330 + 20 * math.cos(t), 178 + 20 * math.sin(t)) for t in [math.pi * (1.5 + i / 8) for i in range(9)]]
        p.append(tube([(u, v, sgn * 26.0) for u, v in belt + [belt[0]]], 2.4, M['rub'], 6))
    return J('SpinCore', p)

ST = [(95, 104, 272, 66), (130, 90, 282, 78), (200, 78, 290, 86), (300, 72, 296, 90), (400, 70, 298, 90), (500, 72, 296, 89), (600, 77, 290, 86), (660, 81, 285, 82),
      (700, 86, 280, 76), (800, 98, 274, 66), (900, 112, 270, 57), (960, 122, 266, 52), (1020, 134, 262, 47)]
EXP = 2.4
def _st(u):
    for (a, b) in zip(ST, ST[1:]):
        if a[0] <= u <= b[0]:
            t = (u - a[0]) / (b[0] - a[0]); return [a[i] + (b[i] - a[i]) * t for i in range(4)]
    return list(ST[0] if u < ST[0][0] else ST[-1])
def shw(u, v):                                                       # half-width of the egg body at (u, v)
    _, vt, vb, hw = _st(u); zc = (vt + vb) / 2; hz = (vb - vt) / 2; d = min(0.999, abs(v - zc) / hz)
    return hw * (1 - d ** EXP) ** (1 / EXP)
def on_body(o, vt, vb, uc, sgn):                                     # tilt a flat side plate onto the curved shell
    yt, yb = shw(uc, vt), shw(uc, vb); a = math.atan2(yb - yt, (vb - vt) * MMPX)
    rotX(o, sgn * a, Z((vt + vb) / 2), sgn * shw(uc, (vt + vb) / 2)); return o
def eloft(name, n=28):
    import bmesh
    bm = bmesh.new(); rings = []
    for (u, vt, vb, hw) in ST:
        zc = (Z(vt) + Z(vb)) / 2; hz = (Z(vt) - Z(vb)) / 2; r = []
        for i in range(n):
            t = 2 * math.pi * (i + 0.5) / n; c, s_ = math.cos(t), math.sin(t)
            r.append(bm.verts.new((X(u), hw * math.copysign(abs(c) ** (2 / EXP), c), zc + hz * math.copysign(abs(s_) ** (2 / EXP), s_))))
        rings.append(r)
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((r0[i], r0[(i + 1) % n], r1[(i + 1) % n], r1[i]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for pg in me.polygons: pg.use_smooth = True
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return ob

def build_frame():
    p = []
    bd = eloft('Frame')
    through(bd, rrect(125, 140, 410, 236, 10), ch=1.0, hw=110)
    p.append(mat(bd, M['red']))
    # engine bay internals visible through the window
    p.append(xtube(108, 420, 200, 12.0, 0, M['dk'])); p.append(blk(170, 232, 150, 232, 30.0, M['dk'], 3.0))
    for k in range(6): p.append(blk(172 + k * 10, 178 + k * 10, 144, 238, 33.0, M['chr'], 1.0))
    p.append(xtube(100, 132, 187, 6.0, 0, M['cu'], 12)); GP.append(mat(plathe('spk', [(X(96), 0), (X(96), 9.0), (X(104), 4.0), (X(110), 0)], 14, Z(187)), M['vg']))
    p.append(blk(130, 410, 232, 244, 60.0, M['dk'], 2.0)); p.append(blk(130, 410, 132, 144, 56.0, M['dk'], 2.0))
    # carry handle
    p.append(tube([(270, 66, 0), (276, 26, 0), (290, 12, 0), (450, 12, 0), (464, 26, 0), (468, 62, 0)], 6.0, M['chr'], 12))
    p.append(xtube(306, 440, 12, 10.5, 0, M['rub'], 18))
    for k in range(10): p.append(xtube(310 + k * 13, 316 + k * 13, 12, 11.6, 0, M['rub'], 18))
    for u in (262, 462): p.append(blk(u, u + 20, 62, 84, 14.0, M['dk'], 2.0))
    for sgn in (1, -1):
        # louvred vent grille with glow behind
        d0 = shw(353, 112)
        p.append(on_body(PL(rrect(284, 90, 422, 134, 18), sgn, d0 + 0.5, M['chr'], 3.0, 1.0), 90, 134, 353, sgn))
        GP.append(on_body(mat(bevel(cprism('vgl', cp(rrect(294, 98, 412, 126, 12), 2), 1.0, 0.2, sgn * (d0 + 2.4)), 0.1, 1), M['vg']), 98, 126, 353, sgn))
        for k in range(6): p.append(on_body(mat(bevel(cprism('lv', cp([(300 + k * 19, 99), (310 + k * 19, 99), (304 + k * 19, 125), (294 + k * 19, 125)], 1), 3.0, 0.5, sgn * (d0 + 3.6)), 0.3, 1), M['chr']), 99, 125, 353, sgn))
        # gauge plate + 2 red gauges + engine text
        p.append(PL(rrect(424, 160, 652, 226, 24), sgn, shw(652, 193) + 1.0, M['dk'], 3.0, 1.0)); p.append(PL(rrect(432, 166, 644, 220, 20), sgn, shw(652, 193) + 4.0, M['chr'], 1.0, 0.6))
        for (u, v, r) in ((452, 194, 16.0), (496, 194, 20.0)):
            p.append(mat(bevel(cyl('gr', P(u, v), r + 3.0, *yy(sgn, shw(652, 193) + 3.0, shw(652, 193) + 7.0), 'Y', 28), 0.8, 1), M['chr']))
            GP.append(mat(cyl('gf', P(u, v), r, *yy(sgn, shw(652, 193) + 6.0, shw(652, 193) + 7.6), 'Y', 28), M['cy']))
            p.append(mat(bevel(gbox('nd', X(u + r * 0.7), X(u), *yy(sgn, shw(652, 193) + 7.2, shw(652, 193) + 8.0), Z(v + 1.2), Z(v - 1.2)), 0.1, 1), M['dk']))
        text_plate('FLAMEBURST ENGINE // FB-7', 590, 188, 9, sgn, shw(652, 193) + 5.0, M['dk'])
        for k in range(5): p.append(mat(gbox('rb', X(646), X(528), *yy(sgn, shw(652, 193) + 5.0, shw(652, 193) + 6.4), Z(204 + k * 4), Z(202 + k * 4)), M['dk']))
        # brass cap + rail rod + copper lines
        p.append(mat(bevel(cyl('bc', P(704, 185), 13.0, *yy(sgn, shw(704, 185) - 6.0, shw(704, 185) + 5.0), 'Y', 24), 1.0, 1), M['brs']))
        p.append(xtube(740, 862, 186, 6.0, sgn * (shw(800, 186) + 1.0), M['chr'], 14))
        for u in (744, 856): p.append(mat(bevel(cyl('rbk', P(u, 186), 9.0, *yy(sgn, shw(u, 186) - 8.0, shw(u, 186) + 3.0), 'Y', 14), 0.6, 1), M['dk']))
        p.append(tube([(u, v, sgn * (shw(u, v) + 2.2)) for u, v in dens([(580, 238), (580, 230), (664, 230), (680, 150), (840, 150), (856, 162), (856, 238)])], 2.8, M['cu'], 8))
        p.append(tube([(u, v, sgn * (shw(u, v) + 1.8)) for u, v in dens([(470, 150), (520, 138), (650, 138)])], 2.2, M['cu'], 8))
        # panel seams / proud plates on the red shell
        for (u0, u1, vt, vb) in ((440, 690, 238, 262), (720, 990, 206, 236), (150, 240, 106, 126), (720, 990, 138, 160)):
            uc = (u0 + u1) / 2; p.append(on_body(PL(rrect(u0, vt, u1, vb, 6), sgn, shw(uc, (vt + vb) / 2) + 0.4, M['red'], 2.0, 0.8), vt, vb, uc, sgn))
        for (u, v) in ((140, 120), (160, 120), (430, 170), (430, 220), (720, 222), (990, 222), (880, 150), (700, 150)): p.append(mat(bevel(cyl('rv', P(u, v), 2.6, *yy(sgn, shw(u, v) - 5.0, shw(u, v) + 1.6), 'Y', 10), 0.3, 1), M['chr']))
        p.append(blk(1000, 1016, 140, 248, 49.0, M['dk'], 2.0)) if sgn > 0 else None
    # lower polymer housing (thumbhole), red insert
    p.append(mat(bevel(cprism('rail', cp([(370, 256), (715, 254), (712, 302), (372, 302)], 2), 26.0, 7.0), 0.8, 1), M['pol']))
    p.append(mat(bevel(cprism('rblk', cp([(556, 300), (712, 300), (700, 395), (600, 412), (568, 412), (548, 358)], 2), 24.0, 7.0), 0.8, 1), M['pol']))
    p += strip([(424, 300), (434, 332), (456, 348), (502, 352), (530, 374)], 12.0, 13.0, M['pol'], 2.0)
    for sgn in (1, -1):
        p.append(PL([(574, 306), (700, 306), (690, 386), (606, 398), (586, 380), (566, 340)], sgn, 24.5, M['red'], 2.4, 1.0))
        p.append(PL([(380, 266), (700, 262), (700, 290), (390, 294)], sgn, 26.5, M['dk'], 1.6, 0.6))
        for u in (400, 430, 620, 680): p.append(mat(bevel(cyl('ls', P(u, 278), 3.0, *yy(sgn, 24.0, 28.6), 'Y', 10), 0.3, 1), M['chr']))
    p.append(mat(bevel(cprism('tg', cp([(420, 300), (452, 300), (456, 310), (430, 344), (410, 336)], 2), 9.0, 3.0), 0.4, 1), M['pol']))
    return J('Frame', p)

def build_stacks():                                                  # 4 exhaust stacks per side, kick back on fire
    p = []
    for sgn in (1, -1):
        for k in range(4):
            u = 512 + k * 34
            pts = [(u, 170, sgn * 50.0), (u + 2, 140, sgn * 78.0), (u + 5, 108, sgn * 96.0), (u + 7, 84, sgn * 104.0), (u + 8, 70, sgn * 106.0)]
            p.append(tube(pts, 13.0, M['burn'], 20))
            p.append(tube([(u + 6, 96, sgn * 101.0), (u + 7, 84, sgn * 104.0), (u + 8, 68, sgn * 106.0)], 13.2, M['chr'], 20))
            GP.append(mat(tube_path('fl', [Vector((X(u + 7.6), sgn * 105.4, Z(76))), Vector((X(u + 8), sgn * 106.0, Z(69)))], 12.4, M['vg'], 14), M['vg']))
        p.append(on_body(mat(bevel(cprism('man', cp(rrect(500, 150, 660, 172, 8), 2), 3.0, 1.0, sgn * (shw(580, 161) + 0.5)), 0.4, 1), M['dk']), 150, 172, 580, sgn))
    return J('RecoilBolt', p)

def build_mag():                                                     # warhead seated in the bell
    p = [mat(bevel(plathe('wh', [(X(40), 0), (X(42), 18.0), (X(60), 34.0), (X(96), 36.0), (X(96), 0)], 32, Z(187)), 0.6, 1), M['dk'])]
    GP.append(mat(plathe('wt', [(X(34), 0), (X(34), 10.0), (X(42), 18.0), (X(46), 0)], 20, Z(187)), M['vg']))
    for u in (70, 84): p.append(mat(bevel(plathe('wr', [(X(u), 35.0), (X(u), 37.6), (X(u + 4), 37.6), (X(u + 4), 35.0)], 32, Z(187)), 0.3, 1), M['brs']))
    return J('Mag', p)

GRIP = [(488, 402), (520, 385), (548, 356), (566, 412), (560, 420), (492, 420)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 2), 18.0, 6.0), 0.6, 1), M['pol'])]
    for sgn in (1, -1):
        for k in range(5): p.append(mat(bevel(cprism('gk', cp([(500 + k * 10, 406 - k * 8), (506 + k * 10, 400 - k * 8), (514 + k * 10, 414), (508 + k * 10, 416)], 1), 1.4, 0.3, sgn * 18.6), 0.2, 1), M['rub']))
    return J('Grip', p)

def build_leg():                                                     # fold-down front leg / support grip
    p = []
    a0, a1 = (196, 298), (112, 476)
    dx, dy = a1[0] - a0[0], a1[1] - a0[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * 17, dx / L * 17
    bar = [(a0[0] + nx, a0[1] + ny), (a1[0] + nx, a1[1] + ny), (a1[0] - nx, a1[1] - ny), (a0[0] - nx, a0[1] - ny)]
    lg = bevel(cprism('Leg', cp(bar[::-1], 1), 12.0, 3.0), 0.6, 1)
    for sgn in (1, -1):
        for t in (0.25, 0.48, 0.71):
            cx, cy = a0[0] + dx * t, a0[1] + dy * t; ex, ey = dx / L * 14, dy / L * 14
            p.append(mat(bevel(cprism('lw', cp([(cx - ex + nx * 0.5, cy - ey + ny * 0.5), (cx + ex + nx * 0.5, cy + ey + ny * 0.5), (cx + ex - nx * 0.5, cy + ey - ny * 0.5), (cx - ex - nx * 0.5, cy - ey - ny * 0.5)][::-1], 1), 1.6, 0.4, sgn * 12.4), 0.2, 1), M['pol']))
    p.append(mat(lg, M['dk']))
    p.append(mat(bevel(cyl('lp', P(196, 298), 13.0, -16.0, 16.0, 'Y', 18), 0.8, 1), M['chr']))
    p.append(mat(bevel(cprism('lb', cp([(170, 270), (230, 268), (222, 306), (180, 310)], 2), 16.0, 4.0), 0.5, 1), M['pol']))
    p.append(mat(bevel(cyl('foot', P(114, 474), 12.0, -14.0, 14.0, 'Y', 16), 0.6, 1), M['rub']))
    return J('Leg', p)

TRG = [(470, 302), (480, 302), (490, 326), (482, 334), (476, 328), (480, 316)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['SpinCore'] = build_core(); O['Frame'] = build_frame(); O['RecoilBolt'] = build_stacks(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Leg'] = build_leg()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['chr'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(474, 304), 'Mag': P3(60, 187), 'RecoilBolt': P3(580, 140), 'SpinCore': P3(250, 200), 'Leg': P3(196, 298)})

run(build_all, 'fbe')
