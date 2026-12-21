# ALL-AMERICAN COMPENSATOR - Mythic patriotic pump shotgun. Ref: "All-American Compensator ref .jpg" (left side view, flipped). Grid refs/myth/aac_grid.png, 0.95 mm/px, bore V 68.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'aac', 'assets_leg_aac', 'aac.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 5, 68, 0.95
C0 = (-0.5, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 2.0, C0[1] + dy * 2.0, C0[2] + dz * 2.0)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'GlowVents', 'GlowLens'], 'lower': ['SpinRing', 'Mag', 'Trigger', 'RecoilSlide'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9907)

def materials():
    base_materials()
    M['red'] = wornH('aac_red', '#9a2026', '#7e1a20', metal=0.4, rough=0.36, wear='#d0d0d0', edge=0.6, scratch=0.5, dirt=0.3, seed=99701)
    M['nav'] = wornH('aac_nav', '#1e2a4a', '#18223c', metal=0.3, rough=0.45, wear='#5a6a90', edge=0.5, scratch=0.4, dirt=0.3, seed=99702)
    M['wht'] = wornH('aac_wht', '#dadad4', '#c8c8c0', metal=0.1, rough=0.4, wear='#ffffff', edge=0.3, dirt=0.3, seed=99703)
    M['gld'] = wornH('aac_gld', '#c49440', '#a07830', metal=1.0, rough=0.26, wear='#f0d080', edge=0.5, scratch=0.3, seed=99704)
    M['chr'] = wornH('aac_chr', '#c0c4ca', '#a4a8ae', metal=1.0, rough=0.18, wear='#f4f4f4', edge=0.4, scratch=0.4, seed=99705)
    M['pol'] = wornH('aac_pol', '#262729', '#1c1d1f', metal=0.0, rough=0.62, wear='#56585c', edge=0.5, scratch=0.3, dirt=0.4, seed=99706)
    M['dk'] = wornH('aac_dk', '#34363c', '#282a30', metal=0.8, rough=0.4, wear='#7a7e86', edge=0.5, scratch=0.4, seed=99707)
    energy('lens', '#80c8ff', 0.4); energy('vg', '#ff3040', 5.0); energy('cy', '#40a0ff', 5.0); energy('tp', '#ffffff', 2.5)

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
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 2.0, X(x) + r * 2.0, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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
def ring(u0, u1, v, r0, r1, m, n=28): return mat(bevel(plathe('rg', [(X(u0), r0), (X(u0), r1), (X(u1), r1), (X(u1), r0)], n, Z(v)), 0.4, 1), m)

def build_barrels():                                                 # chrome barrel + compensator, under tube with navy bands
    p = [xtube(30, 300, 69, 10.5, 0, M['chr'], 28)]
    p.append(mat(bevel(plathe('cmp', [(X(4), 0), (X(4), 11.0), (X(10), 13.0), (X(38), 13.0), (X(38), 0)], 28, Z(69)), 0.8, 1), M['chr']))
    for k in range(4): p.append(mat(gbox('port', X(12 + k * 7), X(8 + k * 7), -14.0, 14.0, Z(64), Z(62)), M['dk']))
    for (u0, u1, m) in ((40, 48, M['nav']), (52, 70, M['nav']), (74, 80, M['gld']), (84, 92, M['nav'])): p.append(ring(u0, u1, 69, 0, 13.0, m))
    p.append(xtube(66, 300, 110, 15.0, 0, M['chr'], 28))
    for (u0, u1, m) in ((64, 74, M['dk']), (80, 92, M['nav']), (96, 100, M['gld']), (104, 116, M['nav']), (186, 200, M['nav']), (204, 210, M['gld'])): p.append(ring(u0, u1, 110, 0, 17.4, m))
    p.append(ring(214, 232, 110, 0, 18.0, M['dk']))
    p.append(blk(255, 300, 70, 112, 9.0, M['dk'], 2.0))
    return J('Barrels', p)

def build_ring():                                                    # glowing tube window = the spinning "ring"
    p = []
    GP.append(mat(plathe('gw', [(X(120), 0), (X(120), 15.6), (X(182), 15.6), (X(182), 0)], 28, Z(110)), M['cy']))
    for u in (118, 182): p.append(ring(u, u + 4, 110, 0, 17.0, M['gld']))
    for k in range(4): p.append(mat(bevel(gbox('cg', X(126 + k * 14 + 3), X(126 + k * 14), -17.2, 17.2, Z(96), Z(124)), 0.3, 1), M['dk']))
    return J('SpinRing', p)

def build_pump():                                                    # wide ribbed black pump + navy guard
    p = []
    st = ostep(232, 250, 92, 150, 26.0, 12, 12, 37.0, 88, 160) + ostep(250, 500, 88, 160, 37.0, 20, 20, 37.0, 88, 162) + ostep(500, 516, 88, 162, 37.0, 12, 12, 28.0, 92, 152)
    p.append(mat(oloft('RecoilSlide', st, crown=0.8, sh=0.55), M['pol']))
    for sgn in (1, -1):
        for k in range(16): p.append(mat(bevel(gbox('rib', X(264 + k * 14 + 5), X(264 + k * 14), *yy(sgn, 33.0, 38.6), Z(108), Z(142)), 0.4, 1), M['pol']))
    p.append(mat(bevel(cprism('pg', cp([(228, 140), (260, 160), (510, 168), (520, 186), (300, 186), (236, 168)], 2), 30.0, 6.0), 0.6, 1), M['nav']))
    for sgn in (1, -1): p.append(PL([(250, 166), (500, 172), (506, 180), (290, 180)], sgn, 30.4, M['gld'], 1.8, 0.3))
    return J('RecoilSlide', p)

def build_frame():
    p = []
    # vented navy handguard shroud + red receiver
    hg = oloft('hg', ostep(262, 420, 42, 90, 30.0, 14, 12, 32.0, 40, 90), crown=0.8, sh=0.5)
    for k in range(6): through(hg, rrect(290 + k * 20, 52, 302 + k * 20, 62, 4), ch=0.3, hw=50)
    for k in range(5): through(hg, rrect(300 + k * 20, 70, 312 + k * 20, 80, 4), ch=0.3, hw=50)
    p.append(mat(hg, M['nav']))
    st = (ostep(410, 520, 42, 90, 26.0, 8, 7, 27.0, 40, 92) + ostep(520, 700, 40, 140, 27.0, 18, 16, 28.0, 44, 180)
          + ostep(700, 870, 44, 180, 28.0, 18, 16, 26.0, 46, 170))
    rx = oloft('Frame', st, crown=0.82, sh=0.55)
    through(rx, rrect(700, 120, 770, 160, 8), ch=0.6, hw=60)
    p.append(mat(rx, M['red']))
    # top LED strip: blue / red / blue glow bars
    p.append(blk(420, 560, 30, 42, 22.0, M['dk'], 2.0))
    for k in range(10): GP.append(mat(bevel(gbox('led', X(428 + k * 13 + 8), X(428 + k * 13), -20.0, 20.0, Z(34), Z(29)), 0.4, 1), M['cy'] if k < 4 or k > 7 else M['vg']))
    for sgn in (1, -1):
        GP.append(mat(bevel(cprism('lb', cp(rrect(424, 48, 556, 56, 3), 1), 4.0, 0.2, sgn * 31.0), 0.1, 1), M['cy']))
        GP.append(mat(bevel(cprism('lr', cp(rrect(470, 60, 556, 66, 3), 1), 1.0, 0.2, sgn * 35.4), 0.1, 1), M['vg']))
        # layered armour side panels over the receiver core (gives the gun its width, like the ref's stacked plates)
        for (u0, u1, vt) in ((522, 636, 62), (642, 756, 62), (762, 866, 64)): p.append(PL([(u0, vt), (u1, vt), (u1, 136), (u0 + (18 if u0 == 522 else 0), 130), (u0, 110 if u0 == 522 else 130)], sgn, 31.0, M['red'], 4.2, 3.6))
        for (u0, u1) in ((544, 620), (626, 698)): p.append(PL([(u0, 140), (u1, 140), (u1, 170), (u0 + 8, 170)], sgn, 31.0, M['nav'], 4.2, 3.4))
        p.append(PL([(420, 46), (520, 46), (520, 90), (420, 90)], sgn, 29.0, M['red'], 3.2, 1.6))
        for (u0, u1) in ((524, 528), (866, 870)): p.append(PL([(u0, 50), (u1, 50), (u1, 178), (u0, 178)], sgn, 32.6, M['gld'], 3.0, 0.6))
        # white swoosh + gold pinstripes
        sw = [(560, 104), (640, 96), (700, 84), (870, 76), (870, 92), (708, 98), (650, 110), (570, 120)]
        p.append(PL(sw, sgn, 35.6, M['wht'], 1.6, 0.5))
        p.append(PL([(560, 122), (650, 112), (708, 100), (870, 94), (870, 98), (710, 104), (652, 116), (562, 126)], sgn, 35.6, M['gld'], 1.2, 0.3))
        p.append(PL([(540, 140), (700, 140), (700, 180), (560, 182)], sgn, 36.2, M['nav'], 1.6, 0.6))
        # gold eagle medallion + text
        p.append(mat(bevel(cyl('med', P(620, 78), 20.0, *yy(sgn, 35.0, 38.0), 'Y', 28), 0.6, 1), M['gld']))
        for (a, b) in (((604, 72), (590, 62)), ((636, 72), (650, 62))): p.append(mat(bevel(cprism('wing', cp([a, b, (b[0] + (4 if b[0] < 620 else -4), b[1] + 14), (a[0], a[1] + 10)], 1), 1.4, 0.4, sgn * 38.4), 0.2, 1), M['gld']))
        text_plate('LIBERTY // A-A COMP', 760, 68, 10, sgn, 35.6, M['gld'])
        text_plate('AMERICAN ARMORY', 780, 122, 7, sgn, 36.0, M['wht'])
        # ammo counter window (glow) in a gold frame
        p.append(PL(rrect(570, 146, 660, 182, 6), sgn, 36.8, M['gld'], 1.6, 0.5))
        GP.append(mat(bevel(cprism('cnt', cp(rrect(578, 152, 652, 176, 4), 1), 1.0, 0.2, sgn * 38.4), 0.1, 1), M['vg']))
        for k in range(5): p.append(mat(gbox('dg', X(586 + k * 13 + 6), X(586 + k * 13), *yy(sgn, 38.6, 39.4), Z(156), Z(172)), M['dk']))
        for (u, v) in ((540, 70), (540, 120), (860, 90), (860, 150), (700, 70)): p.append(mat(bevel(cyl('sc', P(u, v), 2.6, *yy(sgn, 27.0, 37.6), 'Y', 10), 0.3, 1), M['gld']))
    # gold rear sight + ladder on top
    p.append(mat(bevel(cprism('rs', cp([(668, 42), (750, 42), (748, 30), (720, 26), (700, 10), (684, 8), (676, 26)], 2), 18.0, 3.0), 0.4, 1), M['gld']))
    through(p[-1], rrect(686, 14, 698, 30, 2), ch=0.2, hw=20)
    p.append(mat(bevel(cyl('kn', P(706, 36), 6.0, -12.0, 12.0, 'Y', 14), 0.4, 1), M['dk']))
    for k in range(8): p.append(blk(560 + k * 14, 568 + k * 14, 36, 48, 12.0, M['gld'], 1.0))
    # front sight post on barrel clamp
    p.append(blk(255, 270, 50, 60, 4.0, M['gld'], 1.0))
    return J('Frame', p)

def build_stock():
    p = []
    st = ostep(860, 900, 46, 170, 33.0, 20, 18, 34.0, 44, 176) + ostep(900, 1030, 44, 176, 34.0, 20, 18, 30.0, 50, 186)
    sk = oloft('Stock', st, crown=0.8, sh=0.55)
    through(sk, [(900, 120), (990, 130), (1000, 160), (940, 168), (900, 150)], ch=0.6, hw=60)
    p.append(mat(sk, M['nav']))
    for sgn in (1, -1):
        p.append(PL([(870, 50), (1020, 50), (1024, 96), (900, 100), (870, 76)], sgn, 32.0, M['red'], 2.0, 0.8))
        p.append(PL([(870, 52), (1018, 52), (1018, 56), (874, 56)], sgn, 34.2, M['gld'], 1.0, 0.3))
        p.append(PL([(1000, 100), (1024, 100), (1028, 176), (1000, 180)], sgn, 30.0, M['red'], 2.0, 0.8))
        p.append(PL(rrect(900, 64, 930, 84, 3), sgn, 34.4, M['gld'], 1.0, 0.3))
    for k in range(5): p.append(blk(884 + k * 26, 892 + k * 26, 44, 50, 26.0, M['gld'], 1.0))
    p.append(mat(bevel(cprism('pad', cp([(1030, 50), (1062, 56), (1066, 186), (1032, 188)], 3), 32.0, 6.0), 0.8, 1), M['pol']))
    for k in range(6): p.append(blk(1040 + 0, 1066, 66 + k * 20, 70 + k * 20, 32.6, M['dk'], 0.6))
    return J('Stock', p)

GRIP = [(780, 166), (858, 164), (870, 200), (878, 250), (866, 266), (820, 266), (800, 230)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(spl(GRIP, 3), 0.5), 17.0, 5.0), 0.6, 1), M['pol'])]
    for sgn in (1, -1):
        for k in range(6): p.append(mat(bevel(cprism('gt', cp([(808 + k * 3, 190 + k * 12), (850 + k * 3, 188 + k * 12), (852 + k * 3, 194 + k * 12), (810 + k * 3, 196 + k * 12)], 1), 1.6, 0.3, sgn * 16.6), 0.2, 1), M['dk']))
    return J('Grip', p)

def build_mag():                                                     # shell carrier in the receiver window
    p = [blk(704, 766, 124, 156, 14.0, M['dk'], 2.0)]
    for k in range(4): p.append(mat(bevel(cyl('sh', P(712 + k * 15, 140), 6.0, -15.0, 15.0, 'Y', 14), 0.4, 1), M['red'] if k % 2 else M['nav']))
    for k in range(4): p.append(mat(bevel(cyl('hd', P(712 + k * 15, 140), 6.4, *yy(1, 15.0, 17.0), 'Y', 14), 0.3, 1), M['gld']))
    return J('Mag', p)

TRG = [(756, 166), (768, 166), (774, 190), (764, 198), (760, 192), (762, 178)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['SpinRing'] = build_ring(); O['RecoilSlide'] = build_pump(); O['Frame'] = build_frame(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gld'])
    gd = strip([(740, 166), (742, 204), (790, 206), (800, 186)], 6.0, 6.0, M['gld'], 1.0)
    O['Frame'] = join('Frame', [O['Frame']] + gd)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(760, 168), 'Mag': P3(735, 140), 'RecoilSlide': P3(380, 120), 'SpinRing': P3(150, 110)})

run(build_all, 'aac')
