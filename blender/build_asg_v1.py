# A.S.G (ADAPTIVE SUPER GUN) - Mythic gold/carbon bullpup. Ref: "A.S.G (Adaptive Super Gun).jpg" (3/4 view, de-skewed 0.08). Grid refs/myth/asg_grid.png, 0.7 mm/px, bore V 270.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'asg', 'assets_leg_asg', 'asg.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 270, 0.7
C0 = (-0.37, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 1.6, C0[1] + dy * 1.6, C0[2] + dz * 1.6)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'GlowVents', 'GlowLens', 'Optic'], 'lower': ['SpinRing', 'Mag', 'Trigger', 'RecoilSlide'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9908)

def materials():
    base_materials()
    M['gld'] = wornH('asg_gld', '#c8a048', '#a88436', metal=1.0, rough=0.22, wear='#f4dc90', edge=0.45, scratch=0.3, dirt=0.15, seed=99801)
    M['cf'] = wornH('asg_cf', '#1c1d21', '#2a2c32', metal=0.25, rough=0.32, wear='#4a4c54', edge=0.35, scratch=0.25, dirt=0.15, seed=99802)
    M['blk'] = wornH('asg_blk', '#222428', '#18191c', metal=0.85, rough=0.3, wear='#6a6e76', edge=0.5, scratch=0.4, seed=99803)
    M['pol'] = wornH('asg_pol', '#26272a', '#1c1d20', metal=0.0, rough=0.55, wear='#55575c', edge=0.4, seed=99804)
    energy('lens', '#ffb050', 0.5); energy('vg', '#ff9a20', 6.0); energy('cy', '#ffc060', 4.0); energy('tp', '#fff0c0', 2.5)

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






def xtube(u0, u1, v, r, y, m, n=24): return mat(bevel(plathe('xt', [(X(u0), 0), (X(u0), r), (X(u1), r), (X(u1), 0)], n, Z(v), y), 0.5, 1), m)
def blk(u0, u1, v0, v1, hw, m, ch=0.6): return mat(bevel(gbox('bk', X(u1), X(u0), -hw, hw, Z(v1), Z(v0)), ch, 1), m)
def ring(u0, u1, v, r0, r1, m, n=28): return mat(bevel(plathe('rg', [(X(u0), r0), (X(u0), r1), (X(u1), r1), (X(u1), r0)], n, Z(v)), 0.4, 1), m)

def build_barrels():                                                 # gold upper shroud + carbon lower handguard with claw nose
    p = []
    sh = oloft('sh', ostep(10, 40, 248, 300, 15.0, 8, 6, 24.0, 244, 302) + ostep(40, 160, 244, 302, 24.0, 12, 9, 25.0, 242, 302) + ostep(160, 300, 238, 302, 26.0, 13, 9, 27.0, 238, 302) + ostep(300, 420, 234, 302, 27.0, 13, 9, 27.0, 234, 302) + ostep(420, 620, 240, 302, 27.0, 13, 9, 28.0, 236, 302), crown=0.7, sh=0.5)
    p.append(mat(sh, M['gld']))
    for k in range(5): p += [PL(rrect(120 + k * 60, 250, 150 + k * 60, 264, 3), sgn, 24.2, M['blk'], 1.8, 0.4) for sgn in (1, -1)]
    for (u0, u1) in ((60, 150), (170, 300), (320, 420), (440, 560)): p.append(PL(rrect(u0, 246, u1, 258, 3), 1, 0, M['blk'], 0, 0) if False else blk(u0, u1, 236, 246, 9.0, M['blk'], 1.6))
    for sgn in (1, -1):
        for k in range(8, 36): p.append(PL(rrect(48 + k * 16, 270 + (k % 2) * 6, 54 + k * 16, 296, 2), sgn, 25.6, M['blk'], 2.2, 0.3))
    for u in (150, 300, 380): p.append(blk(u, u + 4, 236, 304, 27.6, M['blk'], 0.4))
    p.append(xtube(0, 14, 272, 9.0, 0, M['blk'], 20))
    hg = oloft('hg', ostep(20, 60, 304, 446, 20.0, 10, 10, 26.0, 302, 458) + ostep(60, 160, 302, 458, 26.0, 14, 14, 37.0, 302, 466) + ostep(160, 500, 302, 466, 37.0, 20, 18, 37.0, 302, 446), crown=0.7, sh=0.5)
    through(hg, [(20, 330), (60, 330), (90, 370), (40, 395), (20, 395)], ch=0.5, hw=60)
    p.append(mat(hg, M['cf']))
    for sgn in (1, -1):
        p.append(PL(rrect(150, 340, 460, 424, 10), sgn, 36.8, M['blk'], 1.6, 0.6))
        for k in range(8):
            u = 166 + k * 37
            p.append(PL(rrect(u + 1, 340, u + 34, 422, 6), sgn, 38.2, M['blk'], 3.2, 1.4))
            GP.append(mat(bevel(cprism('cell', cp(rrect(u + 7, 346, u + 28, 366, 3), 1), 1.0, 0.3, sgn * 41.6), 0.1, 1), M['vg']))
            GP.append(mat(bevel(cprism('cl2', cp(rrect(u + 7, 378, u + 28, 389, 2), 1), 1.0, 0.3, sgn * 41.6), 0.1, 1), M['cy']))
            GP.append(mat(bevel(cprism('cl3', cp(rrect(u + 11, 404, u + 24, 410, 2), 1), 1.0, 0.3, sgn * 41.6), 0.1, 1), M['vg']))
        for k in range(26): p.append(PL(rrect(100 + k * 18, 384, 106 + k * 18, 394, 1.5), sgn, 37.6, M['gld'], 0.8, 0.3)) if False else None
        for k in range(4, 20): p.append(PL(rrect(170 + k * 15, 306, 176 + k * 15, 318, 1.5), sgn, 32.6, M['blk'], 2.4, 0.3))
        for k in range(20): p.append(PL(rrect(170 + k * 15, 428, 176 + k * 15, 438, 1.5), sgn, 33.0, M['gld'] if k % 2 else M['blk'], 2.4, 0.3))
        p.append(PL([(100, 440), (500, 426), (500, 432), (100, 446)], sgn, 35.0, M['gld'], 0.8, 0.2))
        p.append(PL([(110, 318), (480, 314), (480, 320), (110, 324)], sgn, 35.4, M['gld'], 0.8, 0.2))
    return J('Barrels', p)

def build_frame():
    p = []
    st = ostep(480, 620, 236, 414, 34.0, 18, 16, 38.0, 236, 410) + ostep(620, 940, 236, 340, 38.0, 18, 12, 36.0, 236, 340)
    rx = oloft('Frame', st, crown=0.7, sh=0.5)
    p.append(mat(rx, M['blk']))
    for sgn in (1, -1):
        p.append(PL([(484, 240), (618, 240), (618, 330), (590, 420), (500, 410), (484, 330)], sgn, 34.6, M['gld'], 2.4, 1.2))
        p.append(PL(rrect(630, 276, 700, 302, 10), sgn, 38.4, M['gld'], 1.6, 0.6))
        for k in range(3):
            for j in range(6): p.append(mat(bevel(cyl('dt', P(642 + j * 9, 282 + k * 8), 1.6, *yy(sgn, 39.0, 41.0), 'Y', 8), 0.2, 1), M['blk']))
        for k in range(12): p.append(PL(rrect(486 + k * 11, 250 + (k % 3) * 8, 492 + k * 11, 290, 1.5), sgn, 35.6, M['blk'], 2.2, 0.3)) if False else None
        for k in range(10): p.append(PL(rrect(712 + k * 15, 306, 718 + k * 15, 334, 1.5), sgn, 36.6, M['gld'] if k % 2 else M['blk'], 2.2, 0.3))
        p.append(PL(rrect(720, 290, 860, 300, 4), sgn, 38.0, M['gld'], 1.0, 0.3))
        text_plate('A.S.G // ADAPTIVE', 556, 300, 8, sgn, 36.6, M['blk'])
        for (u, v) in ((500, 250), (600, 250), (920, 250), (920, 320), (700, 300)): p.append(mat(bevel(cyl('sc', P(u, v), 2.4, *yy(sgn, 26.0, 39.6), 'Y', 10), 0.3, 1), M['gld']))
    # top optic base / carry rail (gold, engraved) with see-through window
    rb = oloft('rb', ostep(520, 580, 166, 190, 14.0, 5, 4, 20.0, 160, 248) + ostep(580, 880, 160, 248, 20.0, 6, 5, 20.0, 156, 246), crown=0.75, sh=0.5)
    through(rb, rrect(800, 196, 860, 236, 8), ch=0.6, hw=40)
    through(rb, rrect(600, 200, 640, 236, 10), ch=0.6, hw=40)
    p.append(mat(rb, M['gld']))
    for sgn in (1, -1):
        p.append(PL(rrect(660, 200, 790, 240, 6), sgn, 20.4, M['gld'], 1.0, 0.4))
        text_plate('CELESTIAL INCENDIARY FORGE', 740, 186, 7, sgn, 20.6, M['blk'])
        for (u, v, r) in ((720, 215, 9.0), (755, 215, 9.0)): p.append(mat(bevel(cyl('emb', P(u, v), r, *yy(sgn, 20.0, 22.0), 'Y', 6), 0.3, 1), M['gld']))
        for k in range(20): p.append(PL(rrect(590 + k * 14, 166, 596 + k * 14, 196, 1.5), sgn, 20.4, M['gld'] if k % 2 else M['blk'], 2.2, 0.3)) if not 640 < 590 + k * 14 < 800 else None
        for k in range(10): p.append(mat(bevel(cyl('rs', P(600 + k * 30, 242), 2.2, *yy(sgn, 19.0, 22.6), 'Y', 8), 0.3, 1), M['blk']))
        GL.append(mat(cyl('lw', P(620, 218), 16.0, *yy(sgn, 19.0, 21.0), 'Y', 24), M['lens']))
    for k in range(9): p.append(blk(590 + k * 30, 572 + k * 30, 152, 160, 14.0, M['gld'], 1.0))
    p.append(mat(bevel(cprism('hump', cp([(872, 244), (890, 196), (912, 184), (934, 190), (946, 244)], 3), 16.0, 5.0), 0.6, 1), M['blk']))
    return J('Frame', p)

def build_optic():                                                   # gold scope with glowing reticle lens
    p = []
    p.append(mat(bevel(plathe('sc', [(X(570), 0), (X(570), 27.0), (X(600), 26.6), (X(612), 21.0), (X(690), 21.0), (X(700), 23.8), (X(760), 23.8), (X(770), 26.6), (X(786), 26.6), (X(786), 0)], 32, Z(92)), 0.6, 1), M['gld']))
    for u in (612, 640, 668): p.append(ring(u, u + 10, 92, 0, 22.5, M['blk']))
    p.append(mat(bevel(plathe('tur', [(X(712), 0), (X(712), 10.0), (X(738), 10.0), (X(738), 0)], 20, Z(64)), 0.6, 1), M['gld']))
    for sgn in (1, -1): p.append(mat(bevel(cyl('wt', P(725, 92), 11.0, *yy(sgn, 21.0, 31.0), 'Y', 24), 0.6, 1), M['gld']))
    GL.append(mat(plathe('obj', [(X(566), 0), (X(566), 23.8), (X(572), 23.8), (X(572), 0)], 32, Z(92)), M['lens']))
    GP.append(mat(plathe('ret', [(X(568), 0), (X(568), 7.0), (X(571), 7.0), (X(571), 0)], 16, Z(92)), M['vg']))
    p.append(blk(630, 750, 128, 160, 14.0, M['blk'], 2.0))
    for u in (640, 730): p.append(blk(u, u + 14, 122, 160, 20.0, M['blk'], 1.5))
    return J('Optic', p)

def build_stock():                                                   # carbon bullpup thumbhole stock + gold skeleton butt
    p = []
    st = ostep(680, 800, 240, 460, 36.0, 20, 18, 40.0, 236, 450) + ostep(800, 950, 236, 450, 40.0, 20, 18, 34.0, 232, 428) + ostep(950, 1060, 228, 428, 28.0, 12, 12, 16.0, 236, 410)
    sk = oloft('Stock', st, crown=0.7, sh=0.5)
    through(sk, [(736, 350), (775, 332), (822, 336), (842, 370), (828, 410), (790, 426), (746, 410)], ch=1.0, hw=60)
    through(sk, [(955, 300), (1042, 312), (1046, 392), (958, 384)], ch=1.0, hw=60)
    p.append(mat(sk, M['cf']))
    for sgn in (1, -1):
        for k in range(14): p.append(PL(rrect(684 + k * 18, 252, 692 + k * 18, 326, 2), sgn, 34.6 if k < 7 else 36.4, M['blk'] if k % 2 else M['gld'], 2.2, 0.3))
    for sgn in (1, -1):
        p.append(PL([(940, 244), (1062, 244), (1062, 410), (940, 396), (950, 384), (1050, 392), (1046, 304), (950, 296)], sgn, 21.0, M['gld'], 1.6, 0.8))
        for k in range(6): p.append(PL(rrect(850 + k * 14, 424 - k * 4, 858 + k * 14, 440 - k * 4, 1.5), sgn, 33.6, M['gld'], 2.2, 0.3))
        for k in range(8): p.append(PL(rrect(842 + k * 12, 384 + k * 2, 848 + k * 12, 420 - k * 2, 1.5), sgn, 38.6, M['gld'] if k % 2 else M['blk'], 2.2, 0.3)) if False else None
        for k in range(5): p.append(PL(rrect(956 + k * 18, 396, 964 + k * 18, 410, 1.5), sgn, 23.4, M['blk'], 2.2, 0.3))
        p.append(PL([(850, 360), (930, 330), (930, 410), (860, 432)], sgn, 35.0, M['blk'], 1.0, 0.4))
        for k in range(4): p.append(mat(bevel(cyl('circ', P(890, 382), 26.0 - k * 6, *yy(sgn, 35.6 + k * 0.4, 36.0 + k * 0.4), 'Y', 28), 0.2, 1), M['gld'] if k % 2 == 0 else M['cf']))
    p.append(mat(bevel(cprism('pad', cp([(1060, 236), (1080, 240), (1080, 416), (1060, 414)], 3), 18.0, 4.0), 0.6, 1), M['pol']))
    return J('Stock', p)

GRIP = [(686, 420), (746, 414), (800, 432), (808, 480), (790, 520), (750, 588), (712, 572), (696, 500)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 3), 20.0, 7.0), 0.6, 1), M['cf'])]
    for sgn in (1, -1):
        p.append(PL([(704, 440), (780, 444), (784, 480), (760, 540), (722, 540), (710, 490)], sgn, 18.4, M['blk'], 1.0, 0.4))
        for k in range(9): p.append(PL(rrect(712 + k * 2, 470 + k * 12, 772 - k * 4, 476 + k * 12, 1.5), sgn, 20.2, M['cf'], 2.2, 0.4))
        for k in range(4): p.append(PL([(714 + k * 4, 456 + k * 20), (770 - k * 6, 460 + k * 20), (768 - k * 6, 464 + k * 20), (714 + k * 4, 460 + k * 20)], sgn, 19.8, M['gld'], 0.6, 0.2))
    return J('Grip', p)

def build_mag():                                                     # clear drum with gold rounds
    p = [mat(bevel(cyl('drum', P(830, 538), 52.0, -30.0, 30.0, 'Y', 40), 2.0, 1), M['glass'])]
    p.append(mat(bevel(cprism('mw', cp([(780, 470), (836, 474), (846, 498), (786, 500)], 2), 22.0, 3.0), 0.5, 1), M['cf']))
    for k in range(9):
        a = k * 2 * math.pi / 9
        p.append(mat(bevel(cyl('rd', P(830 + 34 * math.cos(a), 538 + 34 * math.sin(a)), 9.0, -26.0, 26.0, 'Y', 14), 0.4, 1), M['gld']))
    for sgn in (1, -1):
        for k in range(12):
            t = k * 2 * math.pi / 12
            p.append(mat(bevel(cyl('dr', P(830 + 46 * math.cos(t), 538 + 46 * math.sin(t)), 3.0, *yy(sgn, 29.0, 33.0), 'Y', 8), 0.3, 1), M['blk']))
    for sgn in (1, -1): p.append(mat(bevel(cyl('cap', P(830, 538), 16.0, *yy(sgn, 29.0, 33.0), 'Y', 24), 0.6, 1), M['blk']))
    return J('Mag', p)

def build_ring():                                                    # glowing rotor inside the drum (spins on fire)
    GP.append(mat(cyl('rot', P(830, 538), 22.0, -24.0, 24.0, 'Y', 24), M['vg']))
    return J('SpinRing', [mat(bevel(cyl('hub', P(830, 538), 10.0, -28.0, 28.0, 'Y', 16), 0.4, 1), M['blk'])])

def build_handle():                                                  # side charging knob
    return J('RecoilSlide', [mat(bevel(cyl('ch', P(880, 300), 7.0, 32.0, 46.0, 'Y', 14), 0.6, 1), M['blk']), blk(860, 900, 294, 306, 34.6, M['blk'], 1.0)])

TRG = [(614, 400), (630, 400), (640, 440), (630, 450), (622, 444), (626, 428)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Frame'] = build_frame(); O['Optic'] = build_optic(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['SpinRing'] = build_ring(); O['RecoilSlide'] = build_handle()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gld'])
    gd = strip([(572, 400), (568, 450), (600, 480), (650, 478), (690, 450)], 10.0, 11.0, M['blk'], 1.5)
    O['Frame'] = join('Frame', [O['Frame']] + gd)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(620, 414), 'Mag': P3(830, 538), 'RecoilSlide': P3(880, 300), 'SpinRing': P3(830, 538)})

run(build_all, 'asg')
