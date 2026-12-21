# THE OLDEN DAYS ("Soldier Order") - Mythic bayonet battle rifle. Ref: "The Olden Days ref.jpg" (flipped). Grid refs/myth/old_grid.png (0.8x), 1.05 mm/px, bore V 62.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'old', 'assets_leg_old', 'old.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 345, 62, 1.05
C0 = (-0.55, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.7, C0[1] + dy * 1.7, C0[2] + dz * 1.7)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'GlowVents'], 'lower': ['Mag', 'Trigger', 'RecoilBolt', 'Blade'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9904)

def materials():
    base_materials()
    M['stl'] = wornH('old_stl', '#5c6064', '#474a4e', metal=1.0, rough=0.42, wear='#b8bcc0', edge=0.9, scratch=0.9, dirt=0.8, seed=99401)
    M['brs'] = wornH('old_brs', '#9a8044', '#7a6230', metal=1.0, rough=0.38, wear='#dcc48a', edge=0.7, scratch=0.6, dirt=0.7, seed=99402)
    M['wd'] = wornH('old_wd', '#4a2f1e', '#3a2416', metal=0.0, rough=0.6, wear='#7a5a40', edge=0.6, scratch=0.6, dirt=0.6, seed=99403)
    M['cl'] = wornH('old_cl', '#a89a78', '#8a7c5c', metal=0.0, rough=0.85, wear='#cfc4a4', edge=0.5, dirt=0.8, seed=99404)
    M['bld'] = wornH('old_bld', '#9aa0a6', '#7a8086', metal=1.0, rough=0.3, wear='#e0e4e8', edge=0.6, scratch=1.0, dirt=0.6, seed=99405)
    M['blk'] = wornH('old_blk', '#1e1f21', '#161718', metal=0.6, rough=0.5, wear='#55585e', edge=0.5, scratch=0.4, seed=99406)
    energy('lens', '#ffd090', 0.3); energy('vg', '#ff9a20', 4.0); energy('cy', '#ffd070', 6.0); energy('tp', '#ffb040', 3.0)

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
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 1.7, X(x) + r * 1.7, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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

def build_barrels():
    p = []
    p.append(xtube(345, 420, 62, 15.0, 0, M['stl'])); p.append(xtube(345, 360, 62, 17.0, 0, M['brs'])); p.append(xtube(400, 412, 62, 17.5, 0, M['brs']))
    p.append(mat(plathe('bo', [(X(343), 0), (X(343), 8.0), (X(380), 8.0), (X(380), 0)], 20, Z(62)), M['blk']))
    hg = oloft('hg', ostep(420, 770, 40, 84, 26.0, 12, 12, 28.0, 38, 86), crown=0.8, sh=0.5)
    for k in range(3): through(hg, rrect(430 + k * 26, 56, 446 + k * 26, 66, 4), ch=0.3, hw=40)
    p.append(mat(hg, M['wd']))
    p.append(mat(bevel(gbox('rl', X(1000), X(540), -12.0, 12.0, Z(40), Z(34)), 0.4, 1), M['stl']))
    for k in range(20): p.append(mat(bevel(gbox('rt', X(548 + k * 22) - 3, X(548 + k * 22) + 3, -12.6, 12.6, Z(34), Z(31)), 0.3, 1), M['stl']))
    for sgn in (1, -1):
        p.append(PL(rrect(560, 48, 760, 76, 6), sgn, 28.0, M['brs'], 0.8, 0.3))
        p.append(PL(rrect(566, 52, 754, 72, 5), sgn, 28.8, M['wd'], 0.8, 0.3))
        p.append(text_plate('SOLDIER ORDER', 660, 62, 18, sgn, 29.8, M['brs'], 0.25))
    # lower handguard tube + cloth wraps
    lw = oloft('lw', ostep(360, 700, 88, 136, 24.0, 12, 12, 26.0, 86, 138), crown=0.8, sh=0.5)
    p.append(mat(lw, M['wd'])); p.append(xtube(350, 362, 112, 21.0, 0, M['brs']))
    for sgn in (1, -1):
        p.append(PL(rrect(400, 96, 520, 128, 6), sgn, 25.0, M['brs'], 0.8, 0.3))
        for k in range(4): p.append(mat(bevel(gbox('gv', X(410 + k * 26), X(424 + k * 26), *yy(sgn, 24.0, 26.6), Z(102), Z(124)), 0.3, 1), M['blk']))
    for (u0, u1, v0, v1) in ((450, 480, 36, 140), (480, 520, 36, 140), (500, 540, 36, 140), (460, 540, 60, 120)):
        p.append(mat(bevel(cprism('wr', cp([(u0, v0), (u0 + 18, v0), (u1 + 18, v1), (u1, v1)], 2), 31.0, 2.0), 0.6, 1), M['cl']))
    return J('Barrels', p)

def build_blade():                                                    # bayonet (attach group) - can be inspected
    p = []
    bl = cprism('Blade', cp([(0, 105), (40, 96), (330, 98), (346, 100), (346, 112), (330, 114), (40, 112)], 0.5), 3.0, 1.4)
    p.append(mat(bevel(bl, 0.3, 1), M['bld']))
    for sgn in (1, -1): p.append(mat(bevel(gbox('fu', X(320), X(60), *yy(sgn, 1.2, 3.4), Z(103), Z(107)), 0.2, 1), M['blk']))
    p.append(mat(bevel(cprism('cg', cp([(346, 84), (360, 84), (360, 142), (346, 142), (340, 138), (340, 88)], 1), 6.0, 1.5), 0.3, 1), M['brs']))
    p.append(mat(bevel(cyl('cgr', P(353, 140), 5.0, -2.0, 2.0, 'Y', 12), 0.3, 1), M['brs']))
    return J('Blade', p)

def build_frame():
    p = []
    st = ostep(700, 760, 40, 150, 24.0, 12, 12, 28.0, 38, 150) + ostep(760, 1000, 38, 150, 28.0, 14, 14, 28.0, 38, 156) + ostep(1000, 1030, 38, 156, 28.0, 14, 14, 26.0, 40, 150)
    rx = oloft('Frame', st, crown=0.8, sh=0.5)
    through(rx, rrect(776, 50, 1000, 82, 8), ch=0.5, hw=60)                                                # glow tube window (see-through)
    p.append(mat(rx, M['stl']))
    # glowing cells in the window
    for u0, u1 in ((786, 850), (870, 934), (950, 992)):
        p.append(xtube(u0 - 6, u0, 66, 13.0, 0, M['brs'])); p.append(xtube(u1, u1 + 6, 66, 13.0, 0, M['brs']))
        p.append(xtube(u0, u1, 66, 11.0, 0, M['glass']))
        for k in range(int((u1 - u0) / 9)): GP.append(xtube(u0 + 4 + k * 9, u0 + 7 + k * 9, 66, 9.0, 0, M['vg'], 16))
    p.append(xtube(776, 1000, 66, 4.0, 0, M['brs'], 10))
    for sgn in (1, -1):
        p.append(PL(rrect(710, 90, 990, 146, 8), sgn, 28.0, M['stl'], 1.6, 0.5))
        p.append(PL(rrect(1004, 50, 1030, 150, 4), sgn, 27.0, M['brs'], 1.2, 0.4))
        p.append(mat(bevel(cyl('gg', P(925, 92), 16.0, *yy(sgn, 28.0, 33.0), 'Y', 28), 0.6, 1), M['brs']))       # pressure gauge
        p.append(mat(cyl('gf', P(925, 92), 12.5, *yy(sgn, 32.6, 33.6), 'Y', 24), M['decal']))
        p.append(mat(gbox('gn', X(925) - 0.6, X(925) + 0.6, *yy(sgn, 33.4, 34.2), Z(92), Z(82)), M['blk']))
        for (u, v) in ((720, 100), (720, 140), (980, 100), (980, 140), (870, 146)): p.append(mat(bevel(cyl('rv', P(u, v), 3.0, *yy(sgn, 28.0, 31.6), 'Y', 10), 0.3, 1), M['brs']))
        p.append(mat(bevel(cyl('sel', P(880, 120), 8.0, *yy(sgn, 28.0, 32.4), 'Y', 6), 0.4, 1), M['brs']))
    for k in range(3):                                                                                       # hanging shell cells
        u = 795 + k * 24
        p.append(mat(bevel(gbox('scl', X(u + 9), X(u - 9), -10.0, 10.0, Z(80), Z(92)), 0.4, 1), M['brs']))
        GP.append(xtube(u - 1, u + 1, 110, 1.0, 0, M['vg']) if False else mat(bevel(cyl('sc', P(u, 112), 9.0, -9.0, 9.0, 'Z', 16), 0.6, 1), M['vg']) if False else None)
        p.append(mat(bevel(gbox('sgl', X(u + 8), X(u - 8), -8.0, 8.0, Z(92), Z(130)), 1.5, 1), M['glass']))
        GP.append(mat(bevel(gbox('sgc', X(u + 5), X(u - 5), -5.0, 5.0, Z(91), Z(131)), 1.0, 1), M['vg']))
        p.append(mat(bevel(gbox('scb', X(u + 9), X(u - 9), -9.0, 9.0, Z(130), Z(136)), 0.4, 1), M['brs']))
    # rear sight
    p.append(mat(bevel(cprism('rs', cp([(830, 38), (862, 38), (856, 14), (848, 4), (840, 4), (834, 14)], 1), 8.0, 1.5), 0.3, 1), M['stl']))
    through(p[-1], [(842, 26), (850, 26), (850, 12), (842, 12)], ch=0.2, hw=20)
    p.append(mat(bevel(cprism('fsg', cp([(1040, 40), (1062, 40), (1058, 28), (1046, 28)], 1), 6.0, 1.0), 0.3, 1), M['stl']))
    p.append(mat(bevel(cprism('cbl', cp([(1000, 30), (1070, 30), (1070, 38), (1000, 38)], 1), 3.0, 0.6), 0.2, 1), M['brs']))
    # trigger guard
    p += strip([(900, 150), (896, 172), (910, 180), (940, 178), (946, 156)], 6, 5.0, M['stl'])
    return J('Frame', p)

def build_stock():
    p = []
    st = ostep(1030, 1110, 44, 160, 26.0, 14, 14, 24.0, 46, 168) + ostep(1110, 1180, 46, 168, 24.0, 14, 14, 26.0, 42, 175)
    sk = oloft('Stock', st, crown=0.8, sh=0.5)
    p.append(mat(sk, M['wd']))
    p.append(mat(bevel(cprism('bp', cp([(1180, 36), (1222, 30), (1228, 40), (1214, 120), (1220, 176), (1180, 178)], 3), 28.0, 10.0), 0.5, 1), M['brs']))
    for sgn in (1, -1):
        p.append(PL(rrect(1040, 70, 1170, 90, 6), sgn, 24.0, M['stl'], 2.4, 0.4))
        p.append(PL([(1040, 110), (1170, 110), (1176, 150), (1050, 150)], sgn, 24.0, M['wd'], 3.0, 0.6))
    p.append(mat(bevel(plathe('sw', [(X(1124), 4.0), (X(1124), 6.0), (X(1140), 6.0), (X(1140), 4.0)], 12, Z(182)), 0.3, 1), M['brs']))
    p.append(mat(bevel(gbox('swp', X(1135), X(1129), -3.0, 3.0, Z(162), Z(178)), 0.3, 1), M['brs']))
    return J('Stock', p)

GRIP = [(906, 150), (978, 150), (1000, 210), (980, 220), (954, 214), (932, 170)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(spl(GRIP, 3), 0.3), 18.0, 9.0), 0.4, 1), M['wd'])]
    for sgn in (1, -1): p.append(PL([(944, 168), (970, 164), (986, 206), (962, 210)], sgn, 18.0, M['brs'], 0.8, 0.3))
    return J('Grip', p)

def build_mag():
    p = [mat(bevel(cprism('Mag', cp([(770, 150), (856, 150), (858, 236), (850, 252), (776, 252), (770, 236)], 4), 22.0, 10.0), 0.5, 1), M['stl'])]
    for sgn in (1, -1):
        for k in range(3): p.append(PL(rrect(780 + k * 24, 162, 796 + k * 24, 240, 4), sgn, 22.0, M['stl'], 1.6, 0.5))
    p.append(mat(bevel(cprism('mb', cp([(772, 244), (858, 244), (858, 254), (772, 254)], 2), 24.0, 2.0), 0.4, 1), M['brs']))
    return J('Mag', p)

def build_bolt():                                                    # charging handle on the right side
    p = [mat(bevel(gbox('RecoilBolt', X(1000), X(940), 28.0, 34.0, Z(46), Z(56)), 0.6, 1), M['stl'])]
    p.append(mat(bevel(cyl('ck', P(1000, 51), 7.0, 28.0, 42.0, 'Y', 14), 0.6, 1), M['brs']))
    return J('RecoilBolt', p)

TRG = [(914, 150), (926, 150), (932, 168), (922, 176), (918, 172), (922, 160)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Blade'] = build_blade(); O['Frame'] = build_frame(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['RecoilBolt'] = build_bolt()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(918, 154), 'Mag': P3(812, 200), 'RecoilBolt': P3(970, 51)})

run(build_all, 'old')
