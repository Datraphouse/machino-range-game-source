# RO9UEL1KE ("Roguelike") - Mythic long blaster pistol. Ref: "RO9UEL1KE (Rougelike) ref.jpg" (3/4 view, traced as side). Grid refs/myth/rgl_grid.png, 0.5 mm/px, bore V 160.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'rgl', 'assets_leg_rgl', 'rgl.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 160, 0.5
C0 = (-0.3, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 1.15, C0[1] + dy * 1.15, C0[2] + dz * 1.15)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'GlowVents', 'GlowLens'], 'lower': ['SpinCore', 'Mag', 'Trigger', 'RecoilBolt'], 'attach': ['Grip', 'Cowl']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9905)

def materials():
    base_materials()
    M['sil'] = wornH('rgl_sil', '#b8bcc2', '#9a9ea4', metal=1.0, rough=0.3, wear='#e8eaec', edge=0.5, scratch=0.5, dirt=0.3, seed=99501)
    M['dk'] = wornH('rgl_dk', '#2a2c32', '#1e2026', metal=0.7, rough=0.4, wear='#6a6e76', edge=0.5, scratch=0.4, seed=99502)
    M['pur'] = wornH('rgl_pur', '#1c2c8c', '#56247a', metal=0.9, rough=0.14, wear='#8a7ad0', edge=0.25, scratch=0.12, dirt=0.05, seed=99503)
    M['org'] = wornH('rgl_org', '#d8781e', '#b8601a', metal=0.2, rough=0.4, wear='#f0a050', edge=0.3, seed=99504)
    M['crt'] = wornH('rgl_crt', '#5a5c60', '#4a4c50', metal=0.0, rough=0.6, wear='#8a8c90', edge=0.5, scratch=0.4, seed=99505)
    M['pcb'] = wornH('rgl_pcb', '#1e5a32', '#164628', metal=0.3, rough=0.5, wear='#4a8a5a', edge=0.3, seed=99506)
    energy('lens', '#9ad8ff', 0.25); energy('vg', '#ffd040', 5.0); energy('cy', '#40a8ff', 5.0); energy('tp', '#bfe8ff', 2.5)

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
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 1.15, X(x) + r * 1.15, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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

# ------------------------------------------------------------------ voxel-stepped front block (pixel "glitch" muzzle)
def build_barrels():
    p = []
    for (u0, u1, v0, v1, hw) in ((110, 200, 98, 160, 15.0), (200, 360, 98, 160, 18.0), (130, 250, 186, 262, 15.0), (250, 360, 186, 262, 18.0), (40, 120, 120, 240, 13.0), (20, 50, 100, 260, 11.0), (10, 24, 80, 120, 7.0),
                                 (60, 110, 100, 130, 16.0), (60, 110, 230, 262, 16.0), (120, 360, 160, 186, 12.0)):
        p.append(blk(u0, u1, v0, v1, hw, M['sil'] if hw > 14 else M['dk'], 4.0 if hw > 10 else 1.5))
    for u in (130, 170, 230, 290, 340): p.append(blk(u, u + 8, 94, 164, 17.0 if u < 200 else 20.0, M['dk'], 2.0)); p.append(blk(u, u + 8, 182, 266, 17.0 if u < 250 else 20.0, M['dk'], 2.0))
    p.append(mat(plathe('bo', [(X(8), 0), (X(8), 9.0), (X(60), 9.0), (X(60), 0)], 20, Z(180)), M['dk']))
    for sgn in (1, -1):
        for pts in ([(126, 108), (296, 108), (296, 120), (290, 140), (126, 140)], [(150, 196), (360, 196), (360, 230), (150, 230)]):
            p.append(PL(pts, sgn, 15.0 if pts[0][0] < 200 else 18.0, M['sil'], 1.6, 0.4))
        for seg in (((130, 120), (290, 120), (300, 132), (350, 132)), ((300, 214), (350, 214), (360, 200), (420, 200)), ((180, 246), (300, 246), (330, 236))):
            for (a, b), (c, d) in zip(seg, seg[1:]):
                p.append(mat(bevel(cprism('ol', cp([(a, b - 2), (c, d - 2), (c, d + 2), (a, b + 2)], 0.2), 0.6, 0.1, sgn * (15.4 if a < 200 else 18.4)), 0.1, 1), M['org']))
        for k in range(4): p.append(mat(gbox('vt', X(300), X(262), *yy(sgn, 18.0, 19.6), Z(210 + k * 6), Z(208 + k * 6)), M['dk']))
        GP.append(mat(gbox('bl', X(120), X(20), *yy(sgn, 13.0, 14.0), Z(102), Z(98)), M['cy'])); GP.append(mat(gbox('bl2', X(118), X(40), *yy(sgn, 13.0, 14.0), Z(244), Z(240)), M['cy']))
        p.append(mat(bevel(gbox('pcb', X(350), X(190), *yy(sgn, 11.0, 13.0), Z(166), Z(180)), 0.2, 1), M['pcb']))
        for k in range(10): p.append(mat(gbox('chip', X(200 + k * 15), X(208 + k * 15), *yy(sgn, 12.6, 13.8), Z(168), Z(176)), M['dk']))
    return J('Barrels', p)

def build_core():                                                    # energy chamber - core twists while firing
    p = []; zc = Z(152)
    p.append(xtube(360, 372, 152, 30.0, 0, M['dk'])); p.append(xtube(520, 534, 152, 30.0, 0, M['dk']))
    p.append(mat(plathe('gls', [(X(372), 0), (X(372), 26.0), (X(520), 26.0), (X(520), 0)], 32, zc), M['glass']))
    for k in range(5): GP.append(mat(plathe('arc', [(X(380 + k * 30), 0), (X(390 + k * 30), 10.0 - abs(k - 2) * 2), (X(406 + k * 30), 10.0 - abs(k - 2) * 2), (X(410 + k * 30), 0)], 12, zc), M['vg']))
    for u in (390, 500): GP.append(mat(plathe('rg', [(X(u - 3), 22.0), (X(u - 3), 27.0), (X(u + 3), 27.0), (X(u + 3), 22.0)], 28, zc), M['cy']))
    return J('SpinCore', p)

def build_frame():
    p = []
    st = ostep(530, 700, 92, 214, 22.0, 6, 6, 24.0, 86, 214) + ostep(700, 900, 86, 214, 24.0, 7, 7, 24.0, 84, 220) + ostep(900, 1100, 84, 220, 24.0, 8, 8, 22.0, 90, 230)
    rx = oloft('Frame', st, crown=0.8, sh=0.5)
    through(rx, rrect(560, 118, 700, 140, 4), ch=0.3, hw=60)
    p.append(mat(rx, M['sil']))
    for sgn in (1, -1):
        p.append(PL([(560, 150), (900, 150), (900, 200), (560, 200)], sgn, 24.0, M['dk'], 1.6, 0.5))
        for k in range(5): p.append(mat(gbox('vs', X(820), X(700), *yy(sgn, 25.4, 26.4), Z(170 + k * 6), Z(168 + k * 6)), M['sil']))
        for (u, v) in ((580, 100), (626, 108), (840, 96), (870, 96), (760, 116), (780, 116), (640, 150)):
            GP.append(mat(bevel(gbox('led', X(u + 6), X(u - 6), *yy(sgn, 18.0, 25.6), Z(v + 5), Z(v - 5)), 0.3, 1), M['org']) if False else mat(bevel(gbox('led', X(u + 6), X(u - 6), *yy(sgn, 18.0, 25.6), Z(v + 5), Z(v - 5)), 0.3, 1), M['org']))
    # top deck + rail + HUD mounts
    p.append(blk(560, 1000, 76, 88, 18.0, M['dk'], 3.0)); p.append(blk(600, 960, 82, 92, 21.0, M['sil'], 3.0))
    for (u0, u1) in ((570, 640), (660, 730), (900, 990)): p.append(blk(u0, u1, 64, 72, 10.0, M['sil'], 2.0))
    for k in range(14): p.append(blk(570 + k * 30, 586 + k * 30, 70, 76, 16.0, M['dk'], 0.3))
    p.append(blk(840, 880, 40, 76, 8.0, M['dk'])); p.append(blk(700, 720, 44, 76, 6.0, M['dk']))
    p.append(mat(bevel(cprism('pin', cp([(906, 40), (922, 40), (930, 76), (898, 76)], 2), 6.0, 1.5), 0.3, 1), M['org']))
    # holo HUD panels (glass) with pixel heart / d-pad / text bars
    for (u0, u1, v0, v1) in ((606, 716, 10, 76), (866, 946, 8, 64)):
        GL.append(mat(bevel(gbox('hud', X(u1), X(u0), -1.0, 1.0, Z(v1), Z(v0)), 0.2, 1), M['lens']))
        p.append(mat(bevel(gbox('hfr', X(u1 + 2), X(u0 - 2), -1.6, 1.6, Z(v1 + 2), Z(v1 - 1)), 0.2, 1), M['dk']))
    for (u, v) in ((634, 34), (622, 34), (646, 34), (634, 22), (634, 46)): GP.append(mat(gbox('dp', X(u + 5), X(u - 5), -1.4, 1.4, Z(v + 5), Z(v - 5)), M['tp']))
    for (u, v) in ((682, 24), (690, 24), (686, 30), (678, 30), (694, 30), (686, 36)): GP.append(mat(gbox('ht', X(u + 4), X(u - 4), -1.4, 1.4, Z(v + 4), Z(v - 4)), M['tp']))
    for k in range(4): GP.append(mat(gbox('tb', X(930 - k * 4), X(876), -1.4, 1.4, Z(22 + k * 10), Z(18 + k * 10)), M['tp']))
    return J('Frame', p)

def sweep(name, secs, n=18, sub=4, ex=2.0):
    """smooth organic loft: secs = [(u, v, yc, hy, hz)] in px/mm, rings in the YZ plane, shaded smooth"""
    import bmesh
    pts = []
    for A, B in zip(secs, secs[1:]):
        for k in range(sub): t = k / sub; t = t * t * (3 - 2 * t) if False else t; pts.append([A[i] + (B[i] - A[i]) * t for i in range(5)])
    pts.append(list(secs[-1]))
    for _ in range(2): pts = [pts[0]] + [[(pts[i - 1][j] + 2 * pts[i][j] + pts[i + 1][j]) / 4 for j in range(5)] for i in range(1, len(pts) - 1)] + [pts[-1]]
    bm = bmesh.new(); rings = []
    for (u, v, yc, hy, hz) in pts:
        r = []
        for i in range(n):
            t = 2 * math.pi * (i + 0.5) / n; c, s_ = math.cos(t), math.sin(t)
            r.append(bm.verts.new((X(u), yc + max(hy, 0.3) * math.copysign(abs(c) ** (2 / ex), c), Z(v) + max(hz, 0.3) * math.copysign(abs(s_) ** (2 / ex), s_))))
        rings.append(r)
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((r0[i], r0[(i + 1) % n], r1[(i + 1) % n], r1[i]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for pg in me.polygons: pg.use_smooth = True
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return ob

def build_shell():                                                   # flowing purple organic shell + swept tendrils
    p = []
    cs = [(300, 257, 0, 6, 5), (420, 254, 0, 12, 14), (520, 249, 0, 18, 23), (640, 243, 0, 24, 29), (760, 234, 0, 28, 36), (860, 205, 0, 30, 55), (940, 179, 0, 30, 69), (1020, 163, 0, 30, 73), (1110, 155, 0, 26, 73)]
    p.append(mat(sweep('Cowl', cs, 24, 4, 2.2), M['pur']))
    for (pts, y) in (([(150, 298), (250, 270), (380, 240), (520, 226), (640, 222)], 18.0), ([(220, 300), (330, 284), (460, 260), (600, 246)], 22.0),
                     ([(310, 298), (420, 276), (560, 252), (700, 236)], 26.0), ([(380, 196), (520, 180), (660, 150), (800, 104), (960, 84)], 28.0)):
        N = len(pts) - 1
        for sgn in (1, -1):
            secs = [(u, v, sgn * (y - 3.0 - 3.0 * (i / N)), 0.6 + 3.2 * (i / N), 1.0 + 11.0 * (i / N) ** 0.8) for i, (u, v) in enumerate(pts)]
            p.append(mat(sweep('td', secs, 14, 4, 2.0), M['pur']))
    # rear head + swept horn (smooth)
    p.append(mat(sweep('hd', [(960, 160, 0, 26, 60), (1020, 128, 0, 26, 56), (1080, 104, 0, 22, 38), (1140, 96, 0, 15, 22), (1190, 98, 0, 8, 10), (1220, 103, 0, 1.5, 2)], 20, 5, 2.2), M['pur']))
    for sgn in (1, -1):
        p.append(mat(sweep('fin', [(1010, 190, sgn * 22.0, 1.0, 2.0), (1050, 160, sgn * 28.0, 3.0, 9.0), (1090, 120, sgn * 27.0, 3.0, 12.0), (1130, 100, sgn * 22.0, 1.5, 6.0), (1160, 92, sgn * 16.0, 0.6, 1.5)], 12, 4), M['pur']))
        for k in range(3): p.append(mat(bevel(cprism('rib', cp([(1010 + k * 26, 120 + k * 4), (1022 + k * 26, 116 + k * 4), (1040 + k * 26, 170), (1028 + k * 26, 174)], 1), 1.4, 0.4, sgn * 26.4), 0.2, 1), M['dk']))
    return J('Cowl', p)

GRIP = [(1090, 200), (1170, 190), (1196, 260), (1214, 330), (1226, 380), (1220, 404), (1170, 408), (1150, 360), (1120, 280)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(spl(GRIP, 3), 0.3), 18.0, 8.0), 0.4, 1), M['pur'])]
    for sgn in (1, -1):
        for (u, v) in ((1172, 236), (1206, 310), (1212, 360)): p.append(mat(bevel(cyl('gs', P(u, v), 3.0, *yy(sgn, 8.0, 16.0), 'Y', 10), 0.3, 1), M['sil']))
        for (a, b, c, d) in ((1182, 256, 1206, 262), (1191, 247, 1197, 271)): p.append(mat(bevel(gbox('dpad', X(c), X(a), *yy(sgn, 17.0, 20.0), Z(d), Z(b)), 0.3, 1), M['dk']))
    p.append(xtube(1196, 1206, 412, 3.0, 0, M['sil'], 10))
    p.append(mat(bevel(gbox('pin', X(1206), X(1196), -3.0, 3.0, Z(404), Z(424)), 0.3, 1), M['sil']))
    return J('Grip', p)

def build_mag():                                                     # game cartridge on top = the "mag"
    p = [mat(bevel(cprism('Mag', cp([(726, 14), (826, 14), (826, 66), (816, 76), (736, 76), (726, 66)], 3), 15.0, 3.0), 0.4, 1), M['crt'])]
    for sgn in (1, -1):
        p.append(mat(bevel(gbox('lbl', X(816), X(748), *yy(sgn, 15.0, 16.0), Z(66), Z(20)), 0.2, 1), M['org']))
        for (u, v, c) in ((770, 34, 'cy'), (790, 46, 'vg'), (760, 52, 'tp')): GP.append(mat(gbox('px', X(u + 5), X(u - 5), *yy(sgn, 15.8, 16.6), Z(v + 5), Z(v - 5)), M[c]))
        for k in range(5): p.append(mat(gbox('gr', X(740), X(732), *yy(sgn, 15.0, 15.8), Z(24 + k * 8), Z(20 + k * 8)), M['dk']))
    return J('Mag', p)

def build_bolt():                                                    # rear hammer block
    p = [blk(1000, 1050, 54, 86, 8.0, M['dk'])]
    p.append(mat(bevel(cprism('hm', cp([(1030, 54), (1062, 40), (1070, 48), (1044, 64)], 2), 6.0, 1.5), 0.3, 1), M['sil']))
    return J('RecoilBolt', p)

TRG = [(1060, 224), (1074, 224), (1084, 258), (1072, 270), (1066, 264), (1072, 246)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['SpinCore'] = build_core(); O['Frame'] = build_frame(); O['Cowl'] = build_shell(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['RecoilBolt'] = build_bolt()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['sil'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(1066, 228), 'Mag': P3(776, 46), 'RecoilBolt': P3(1025, 70), 'SpinCore': P3(446, 152)})

run(build_all, 'rgl')
