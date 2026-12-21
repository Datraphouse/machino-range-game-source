# ANTIMATTER PROTOTYPE - Mythic bronze rune SMG with slanted crystal mag. Ref: "Antimatter Prototype.jpg" (3/4 view, de-skewed 0.05). Grid refs/myth/amp_grid.png, 0.74 mm/px, bore V 187.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'amp', 'assets_leg_amp', 'amp.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 185, 0.74
C0 = (-0.35, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 1.6, C0[1] + dy * 1.6, C0[2] + dz * 1.6)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'GlowVents', 'GlowLens', 'Optic'], 'lower': ['SpinCore', 'Mag', 'Trigger', 'RecoilBolt'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9909)

def materials():
    base_materials()
    M['brz'] = wornH('amp_brz', '#8a6646', '#6e5036', metal=1.0, rough=0.38, wear='#d4a676', edge=0.5, scratch=0.35, dirt=0.25, seed=99901)
    M['gun'] = wornH('amp_gun', '#3e4046', '#2e3034', metal=0.9, rough=0.32, wear='#8a8e96', edge=0.5, scratch=0.4, dirt=0.2, seed=99902)
    M['blk'] = wornH('amp_blk', '#1e1f22', '#151618', metal=0.7, rough=0.35, wear='#5a5e66', edge=0.45, scratch=0.35, seed=99903)
    M['cf'] = wornH('amp_cf', '#1c1d21', '#2a2c32', metal=0.2, rough=0.4, wear='#4a4c54', edge=0.35, seed=99904)
    energy('lens', '#b070ff', 0.6); energy('vg', '#9a40ff', 6.0); energy('cy', '#c890ff', 3.5); energy('tp', '#e8d0ff', 2.5)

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
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 1.6, X(x) + r * 1.6, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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







def xtube(u0, u1, v, r, m, n=24): return mat(bevel(plathe('xt', [(X(u0), 0), (X(u0), r), (X(u1), r), (X(u1), 0)], n, Z(v)), 0.5, 1), m)
def blk(u0, u1, v0, v1, hw, m, ch=0.6): return mat(bevel(gbox('bk', X(u1), X(u0), -hw, hw, Z(v1), Z(v0)), ch, 1), m)

def build_barrels():                                                 # front cap + muzzle + vented rune body with coil window
    p = []
    p.append(xtube(0, 40, 187, 13.0, M['blk'], 24)); p.append(xtube(8, 30, 187, 15.0, M['gun'], 24))
    cap = oloft('cap', ostep(36, 70, 104, 330, 28.0, 14, 14, 34.0, 100, 336) + ostep(70, 112, 100, 336, 34.0, 17, 17, 34.0, 100, 318), crown=0.62, sh=0.5)
    through(cap, [(70, 290), (100, 290), (100, 330), (84, 352)], ch=0.5, hw=60)
    p.append(mat(cap, M['gun']))
    p.append(mat(bevel(cprism('spur', cp([(70, 318), (100, 318), (92, 360), (78, 356)], 5), 16.0, 6.0), 0.5, 1), M['gun']))
    for sgn in (1, -1):
        for k in range(10): p.append(PL(rrect(44, 130 + k * 16, 66, 136 + k * 16, 1.5), sgn, 29.6, M['blk'], 2.2, 0.3))
        p.append(mat(bevel(cyl('emb', P(96, 190), 11.0, *yy(sgn, 33.0, 36.4), 'Y', 6), 0.4, 1), M['brz']))
        for (u, v) in ((80, 150), (80, 280), (100, 130)): p.append(mat(bevel(cyl('sc', P(u, v), 2.4, *yy(sgn, 26.0, 36.0), 'Y', 10), 0.3, 1), M['brz']))
    st = ostep(108, 360, 100, 266, 31.0, 26, 12, 31.0, 100, 266) + ostep(360, 560, 100, 266, 31.0, 26, 12, 29.0, 100, 262)
    bd = oloft('body', st, crown=0.8, sh=0.3)
    lw = oloft('lw', ostep(108, 360, 258, 322, 21.0, 4, 14, 21.0, 258, 318) + ostep(360, 520, 258, 318, 21.0, 4, 14, 20.0, 256, 300), crown=0.62, sh=0.5)
    p.append(mat(lw, M['gun']))
    through(bd, rrect(136, 168, 304, 208, 8), ch=0.8, hw=60)                # coil window (see-through)
    pass
    p.append(mat(bd, M['gun']))
    for sgn in (1, -1):
        for k in range(4): p.append(PL([(146 + k * 54, 126), (190 + k * 54, 126), (182 + k * 54, 144), (138 + k * 54, 144)], sgn, 26.0, M['blk'], 2.6, 0.6))
        p.append(PL([(112, 150), (360, 150), (360, 160), (112, 160)], sgn, 31.2, M['brz'], 2.2, 0.6))
        p.append(PL([(112, 216), (360, 216), (360, 226), (112, 226)], sgn, 31.2, M['brz'], 2.2, 0.6))
        p.append(PL([(112, 236), (420, 236), (420, 248), (112, 248)], sgn, 30.6, M['brz'], 2.2, 0.6))
        for (a, b) in (((310, 160), (360, 216)), ((310, 216), (360, 160))): p.append(PL([a, (a[0] + 8, a[1]), (b[0] + 8, b[1]), b], sgn, 31.2, M['brz'], 2.0, 0.4))
        p.append(PL([(370, 170), (520, 150), (560, 180), (500, 260), (380, 280)], sgn, 31.0, M['brz'], 3.0, 1.4))
        p.append(PL(rrect(150, 272, 420, 310, 6), sgn, 20.6, M['cf'], 1.6, 0.6))
        for k in range(8): p.append(PL(rrect(156 + k * 32, 276, 180 + k * 32, 304, 3), sgn, 22.0, M['cf'], 2.2, 0.6))
        GP.append(mat(bevel(cprism('pl', cp([(128, 262), (390, 258), (470, 300), (466, 310), (386, 268), (128, 272)], 1), 1.0, 0.3, sgn * 33.4), 0.1, 1), M['vg']))
        for k in range(12): p.append(PL(rrect(372 + k * 15, 276, 378 + k * 15, 298, 1.5), sgn, 20.4, M['blk'] if k % 2 else M['brz'], 2.2, 0.3))
        text_plate('RUNE PROTOCOL', 460, 128, 9, sgn, 33.6, M['blk'])
        for k in range(10): p.append(mat(bevel(cyl('rv', P(130 + k * 40, 155), 2.0, *yy(sgn, 32.0, 34.6), 'Y', 8), 0.3, 1), M['brz']))
    return J('Barrels', p)

def build_core():                                                    # 8 glowing coils inside the window (spin on fire)
    p = []
    p.append(mat(bevel(plathe('ax', [(X(132), 0), (X(132), 6.0), (X(308), 6.0), (X(308), 0)], 16, Z(188)), 0.4, 1), M['gun']))
    for k in range(8):
        u = 146 + k * 20
        GP.append(mat(plathe('cl', [(X(u), 0), (X(u), 13.0), (X(u + 10), 13.0), (X(u + 10), 0)], 20, Z(188)), M['vg']))
        p.append(mat(bevel(plathe('cr', [(X(u + 10), 0), (X(u + 10), 11.0), (X(u + 20), 11.0), (X(u + 20), 0)], 20, Z(188)), 0.4, 1), M['blk']))
    return J('SpinCore', p)

def build_frame():                                                   # receiver + top rail + rear fin + lower bar
    p = []
    rx = oloft('Frame', ostep(552, 640, 100, 300, 29.0, 24, 16, 28.0, 104, 262) + ostep(640, 772, 104, 262, 28.0, 22, 16, 24.0, 112, 232), crown=0.62, sh=0.5)
    p.append(mat(rx, M['gun']))
    for sgn in (1, -1):
        p.append(PL([(556, 110), (640, 104), (690, 112), (690, 160), (600, 168), (556, 150)], sgn, 28.8, M['brz'], 2.6, 1.2))
        p.append(PL([(686, 150), (770, 140), (770, 190), (700, 200)], sgn, 26.6, M['brz'], 2.4, 1.0))
        p.append(PL(rrect(570, 178, 652, 194, 6), sgn, 28.4, M['blk'], 1.6, 0.6))
        GP.append(mat(bevel(cprism('rg', cp(rrect(576, 182, 646, 190, 3), 1), 1.0, 0.3, sgn * 30.6), 0.1, 1), M['vg']))
        GL.append(mat(cyl('rw', P(610, 140), 14.0, *yy(sgn, 26.0, 29.4), 'Y', 24), M['lens']))
        for k in range(9): p.append(PL(rrect(560 + k * 12, 200, 566 + k * 12, 226, 1.5), sgn, 28.2, M['blk'] if k % 2 else M['brz'], 2.2, 0.3))
        for k in range(6): p.append(PL(rrect(700 + k * 11, 196, 705 + k * 11, 222, 1.5), sgn, 25.6, M['blk'], 2.2, 0.3))
        text_plate('VAP-BTY', 590, 232, 9, sgn, 29.0, M['cy'])
        for (u, v) in ((566, 250), (680, 240), (740, 222), (600, 116)): p.append(mat(bevel(cyl('sc', P(u, v), 2.4, *yy(sgn, 22.0, 30.6), 'Y', 10), 0.3, 1), M['brz']))
    p.append(mat(bevel(cprism('fin', cp([(690, 116), (780, 120), (690, 138)], 2), 10.0, 3.0), 0.5, 1), M['brz']))
    # picatinny top rail
    p.append(blk(112, 570, 88, 100, 12.0, M['blk'], 1.0))
    for k in range(29): p.append(blk(118 + k * 15.6, 126 + k * 15.6, 82, 90, 11.0, M['blk'], 0.8))
    # lower bar from mag to grip foot with a loop
    lb = oloft('lb', ostep(440, 520, 392, 470, 14.0, 9, 9, 18.0, 388, 470) + ostep(520, 752, 388, 470, 18.0, 9, 9, 18.0, 382, 462), crown=0.65, sh=0.5)
    through(lb, rrect(690, 400, 736, 446, 8), ch=0.6, hw=40)
    p.append(mat(lb, M['gun']))
    for sgn in (1, -1):
        p.append(PL(rrect(520, 392, 690, 412, 4), sgn, 18.4, M['brz'], 2.4, 0.8))
        GP.append(mat(bevel(cprism('lbg', cp(rrect(600, 386, 740, 392, 2), 1), 1.0, 0.3, sgn * 19.6), 0.1, 1), M['cy']))
        text_plate('RUNE CELL 9', 600, 402, 8, sgn, 21.0, M['blk'])
    gd = strip([(620, 262), (618, 300), (650, 312), (680, 300)], 8.0, 8.0, M['blk'], 1.2)
    return join('Frame', [J('Frame', p)] + gd)

def build_mag():                                                     # slanted crystal magazine in a bronze cage
    p = []
    MG = [(470, 290), (600, 290), (520, 528), (380, 500)]
    sh = cprism('mg', cp(MG, 6), 22.0, 9.0)
    through(sh, [(486, 312), (570, 312), (500, 500), (412, 486)], ch=0.8, hw=40)
    p.append(mat(bevel(sh, 0.6, 1), M['brz']))
    GP.append(mat(bevel(cprism('cry', cp([(490, 316), (566, 316), (498, 496), (418, 482)], 4), 12.0, 3.0), 0.4, 1), M['vg']))
    for sgn in (1, -1):
        for k in range(4): p.append(PL([(478 - k * 26, 340 + k * 42), (586 - k * 24, 340 + k * 42), (582 - k * 24, 350 + k * 42), (474 - k * 26, 350 + k * 42)], sgn, 22.0, M['brz'], 2.4, 0.6))
        p.append(PL([(380, 470), (440, 488), (430, 510), (384, 500)], sgn, 22.4, M['gun'], 2.0, 0.8))
        text_plate('ANTIMATTER', 470, 430, 7, sgn, 24.6, M['blk'])
    p.append(mat(bevel(cprism('mb', cp([(378, 492), (522, 520), (516, 540), (372, 512)], 3), 24.0, 7.0), 0.6, 1), M['gun']))
    return J('Mag', p)

GRIP = [(650, 262), (722, 256), (744, 350), (712, 372), (690, 368), (672, 318)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 3), 17.0, 7.5), 0.6, 1), M['cf'])]
    for sgn in (1, -1):
        for k in range(6): p.append(PL(rrect(676 + k * 5, 280 + k * 14, 716 + k * 3, 286 + k * 14, 1.5), sgn, 16.4, M['blk'], 2.2, 0.4))
    return J('Grip', p)

def build_stock():                                                   # tube + skeleton stock with bronze side plates
    p = [xtube(770, 860, 184, 12.0, M['blk'], 20)]
    for u in (790, 830): p.append(xtube(u, u + 8, 184, 14.0, M['brz'], 20))
    p.append(mat(bevel(cprism('stk', cp([(806, 164), (934, 178), (934, 208), (806, 202)], 4), 20.0, 8.0), 0.6, 1), M['gun']))
    p.append(mat(bevel(cprism('str', cp([(842, 196), (880, 196), (930, 310), (930, 324), (900, 324)], 4), 16.0, 6.0), 0.6, 1), M['gun']))
    for sgn in (1, -1):
        p.append(PL([(810, 170), (900, 180), (896, 206), (840, 206)], sgn, 20.4, M['brz'], 2.4, 1.0))
        p.append(PL([(868, 236), (888, 236), (920, 312), (904, 316)], sgn, 16.4, M['brz'], 2.4, 1.0))
    p.append(mat(bevel(cprism('pad', cp([(930, 184), (950, 186), (950, 322), (930, 320)], 3), 22.0, 7.0), 0.6, 1), M['blk']))
    for k in range(8): p.append(blk(934, 952, 196 + k * 15, 204 + k * 15, 23.0, M['cf'], 0.6))
    return J('Stock', p)

def build_optic():                                                   # red-dot with purple reticle glass
    p = []
    od = cprism('od', cp([(470, 40), (560, 36), (588, 72), (590, 98), (470, 98)], 4), 18.0, 4.0)
    p.append(mat(bevel(od, 0.6, 1), M['blk']))
    [GL.append(mat(cprism('gl', cp([(484, 50), (548, 48), (548, 82), (484, 82)], 4), 1.0, 0.0, sgn * 18.4), M['lens'])) for sgn in (1, -1)]
    GP.append(mat(plathe('ret', [(X(515), 0), (X(515), 3.0), (X(517), 3.0), (X(517), 0)], 12, Z(66)), M['vg']))
    p.append(blk(478, 584, 94, 106, 14.0, M['gun'], 1.0))
    for sgn in (1, -1): p.append(mat(bevel(cyl('kn', P(570, 84), 6.0, *yy(sgn, 18.0, 26.0), 'Y', 16), 0.4, 1), M['gun']))
    return J('Optic', p)

def build_bolt():
    return J('RecoilBolt', [mat(bevel(cyl('ch', P(760, 156), 6.0, 22.0, 36.0, 'Y', 14), 0.6, 1), M['brz']), blk(740, 782, 150, 162, 23.0, M['blk'], 1.0)])

TRG = [(630, 262), (644, 262), (652, 290), (642, 298), (636, 292), (638, 276)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['SpinCore'] = build_core(); O['Frame'] = build_frame(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Optic'] = build_optic(); O['RecoilBolt'] = build_bolt()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['brz'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(634, 266), 'Mag': P3(490, 410), 'RecoilBolt': P3(760, 156), 'SpinCore': P3(220, 188)})

run(build_all, 'amp')
