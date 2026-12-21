# POPCORN POPPER - Mythic grenade launcher. Ref: "Popcorn Popper ref.jpg". Grid refs/myth/ppc_grid.png (1.5x), 0.72 mm/px, bore V 160.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'ppc', 'assets_leg_ppc', 'ppc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 160, 0.72
C0 = (-0.42, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 1.7, C0[1] + dy * 1.7, C0[2] + dz * 1.7)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'GlowVents', 'GlowLens'], 'lower': ['SpinDrum', 'Mag', 'Trigger', 'RecoilBolt'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9901)

def materials():
    base_materials()
    M['red'] = wornH('ppc_red', '#8c1f1b', '#6e1714', metal=0.3, rough=0.42, wear='#c86a50', edge=0.7, scratch=0.6, dirt=0.6, seed=99101)
    M['brs'] = wornH('ppc_brs', '#a8843e', '#86672c', metal=1.0, rough=0.34, wear='#e0c784', edge=0.6, scratch=0.5, dirt=0.6, seed=99102)
    M['blk'] = wornH('ppc_blk', '#24262a', '#1a1b1e', metal=0.75, rough=0.42, wear='#5d6066', edge=0.55, scratch=0.4, dirt=0.35, seed=99103)
    M['rub'] = wornH('ppc_rub', '#1e1f21', '#161718', metal=0.0, rough=0.8, wear='#4a4c50', edge=0.45, dirt=0.4, seed=99104)
    M['stl'] = wornH('ppc_stl', '#8f9297', '#7a7d82', metal=1.0, rough=0.25, wear='#d8dbe0', edge=0.45, seed=99105)
    M['blu'] = wornH('ppc_blu', '#3c4456', '#5a4a3a', metal=1.0, rough=0.22, wear='#b08a60', edge=0.7, scratch=0.4, seed=99106)
    energy('lens', '#ffe2b0', 0.12); energy('vg', '#ffa22a', 2.2); energy('cy', '#ff6a1e', 5.0); energy('tp', '#ffb040', 3.5)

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


def ball(u, v, y, r, m):
    x, z = X(u), Z(v); prof = [(x + r * math.cos(math.pi - math.pi * k / 6), r * math.sin(math.pi * k / 6)) for k in range(7)]
    return mat(plathe('bl', prof, 10, z, y), m)

# ------------------------------------------------------------------ red upper housing + muzzle
def build_barrels():
    p = []; zc = Z(160)
    st = ostep(78, 110, 96, 206, 26.0, 16, 14, 32.0, 92, 206) + ostep(110, 200, 92, 206, 32.0, 18, 16, 34.0, 92, 206) + ostep(200, 330, 92, 206, 36.0, 18, 16, 36.0, 92, 206) + ostep(330, 420, 88, 210, 38.0, 18, 16, 40.0, 84, 214)
    hb = oloft('Barrels', st, crown=0.62, sh=0.5)
    through(hb, rrect(196, 128, 330, 146, 8), ch=0.3, hw=12)                                                  # lit vent slot channel (not through)
    p.append(mat(hb, M['red']))
    for k in range(10): GP.append(mat(bevel(gbox('vs', X(206 + k * 12.4) - 2.2, X(206 + k * 12.4) + 2.2, -36.6, 36.6, Z(145), Z(129)), 0.4, 1), M['tp']))   # glowing slots
    # brass bands + rods
    for u in (150, 320, 400):
        p.append(mat(bevel(cprism('bd', cp(rrect(u - 6, 80, u + 6, 222, 3), 1), 39.0, 1.5), 0.4, 1), M['brs']))
    for sgn in (1, -1):
        p.append(mat(bevel(plathe('rod', [(X(120), 0), (X(120), 4.0), (X(400), 4.0), (X(400), 0)], 12, Z(172), sgn * 37.0), 0.3, 1), M['brs']))
        p.append(PL(rrect(100, 96, 410, 104, 3), sgn, 33.0, M['brs'], 1.2, 0.3))
        for u in (120, 260, 390): p.append(mat(bevel(cyl('rv', P(u, 196), 2.6, *yy(sgn, 35.0, 37.4), 'Y', 8), 0.3, 1), M['brs']))
        p.append(PL(rrect(120, 200, 400, 210, 3), sgn, 34.0, M['blk'], 2.0, 0.4))
    # top ledge + front sight block
    p.append(mat(bevel(gbox('tl', X(400), X(70), -22.0, 22.0, Z(84), Z(76)), 0.8, 1), M['red']))
    p.append(mat(bevel(cprism('fs', cp([(84, 76), (106, 76), (102, 64), (88, 64)], 1), 6.0, 1.0), 0.3, 1), M['brs']))
    # muzzle: brass multi-port shroud + blued tip with holes
    ms = plathe('ms', [(X(78), 0), (X(78), 28.0), (X(84), 31.0), (X(150), 31.0), (X(156), 28.0), (X(156), 0)], 32, zc)
    p.append(mat(bevel(ms, 0.6, 1), M['brs']))
    tip = plathe('tip', [(X(12), 10.0), (X(12), 20.0), (X(18), 22.0), (X(78), 22.0), (X(78), 10.0)], 32, zc)
    p.append(mat(bevel(tip, 0.6, 1), M['blu']))
    p.append(mat(plathe('bore', [(X(10), 0), (X(10), 10.5), (X(40), 10.5), (X(40), 0)], 24, zc), M['blk']))
    for k in range(12):
        a = 2 * math.pi * k / 12
        for u in (36, 56):
            o = mat(bevel(cyl('mh', (X(u), zc + 0.0), 2.6, 20.0, 23.0, 'Y', 8), 0.2, 1), M['blk']); p.append(rotX(o, a, zc))
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3; o = mat(bevel(cyl('sh', (X(118), zc), 6.0, 28.0, 32.4, 'Y', 12), 0.4, 1), M['blk']); p.append(rotX(o, a, zc))
    return J('Barrels', p)

# ------------------------------------------------------------------ drum (glass hopper of popcorn rounds) - spins on fire
def build_drum():
    p = []; zc = Z(245); R = 60.0
    p.append(mat(plathe('gl', [(X(440), 0), (X(440), R - 8), (X(452), R), (X(662), R), (X(678), R - 10), (X(678), 0)], 40, zc), M['glass']))
    p.append(mat(bevel(plathe('cap0', [(X(410), 0), (X(410), R + 4), (X(444), R + 4), (X(444), 0)], 40, zc), 0.8, 1), M['brs']))
    p.append(mat(bevel(plathe('cap1', [(X(672), 0), (X(672), R + 2), (X(700), R - 6), (X(700), 0)], 40, zc), 0.8, 1), M['brs']))
    for u in (520, 600): p.append(mat(bevel(plathe('rib', [(X(u - 5), R - 1), (X(u - 5), R + 2.5), (X(u + 5), R + 2.5), (X(u + 5), R - 1)], 40, zc), 0.4, 1), M['brs']))
    p.append(mat(plathe('core', [(X(444), 0), (X(444), 26.0), (X(672), 26.0), (X(672), 0)], 24, zc), M['blk']))
    for u in range(560, 668, 18): GP.append(mat(plathe('coil', [(X(u), 46.0), (X(u), 52.0), (X(u + 6), 52.0), (X(u + 6), 46.0)], 32, zc), M['cy']))
    for ring in range(2):                                                                                   # popcorn rounds packed in rings around the core
        rr = 36 + ring * 10; n = int(2 * math.pi * rr / 15)
        for u in range(462, 660, 17):
            for i in range(n):
                if random.random() < 0.45 and ring: continue
                a = 2 * math.pi * (i + 0.5 * (u // 16 % 2)) / n
                GP.append(ball(u + random.uniform(-2, 2), 245 - rr * math.sin(a) / MMPX, rr * math.cos(a), 9.0, M['vg']))
    for sgn in (1, -1):                                                                                     # brass inner panel with mesh + gauge
        p.append(PL([(450, 215), (560, 215), (575, 230), (575, 330), (450, 330)], sgn, R - 6, M['brs'], 3.0, 0.8))
        for a in range(4):
            for b in range(5): p.append(mat(cyl('mesh', P(470 + b * 20, 245 + a * 22), 5.0, *yy(sgn, R - 3.2, R - 2.2), 'Y', 6), M['blk']))
    p.append(mat(bevel(cyl('gauge', P(575, 148), 13.0, -8.0, 8.0, 'Y', 24), 0.6, 1), M['brs']))
    p.append(mat(cyl('gf', P(575, 148), 10.0, -8.6, 8.6, 'Y', 24), M['decal']))
    p.append(mat(gbox('gn', X(575) - 0.8, X(575) + 0.8, -9.2, 9.2, Z(148), Z(140)), M['blk']))
    return J('SpinDrum', p)

# ------------------------------------------------------------------ red foregrip / stock skeleton, top rail, rods
def build_frame():
    p = []
    fg = cprism('fg', cp([(206, 210), (420, 210), (420, 346), (352, 346), (224, 236), (200, 222)], 6), 30.0, 12.0)
    through(fg, [(352, 318), (388, 318), (388, 224), (316, 224)], ch=0.6, hw=60)
    p.append(mat(bevel(fg, 0.5, 1), M['red']))
    stk = cprism('stk', cp([(700, 108), (900, 100), (1000, 112), (1146, 150), (1150, 386), (1100, 390), (900, 452), (836, 452), (816, 330), (760, 250), (700, 220)], 6), 30.0, 12.0)
    through(stk, [(846, 214), (1128, 214), (1128, 302), (904, 392), (878, 392), (856, 300)], ch=0.6, hw=60)
    through(stk, [(702, 238), (760, 238), (770, 300), (712, 300)], ch=0.5, hw=60)              # trigger guard opening
    p.append(mat(bevel(stk, 0.5, 1), M['red']))
    for sgn in (1, -1):
        for pts in ([(856, 192), (1140, 200), (1140, 208), (856, 200)], [(900, 446), (1140, 372), (1140, 382), (904, 456)], [(838, 440), (850, 320), (858, 320), (846, 440)]):
            p.append(PL(pts, sgn, 30.0, M['brs'], 1.0, 0.3))
        for k in range(4): p.append(PL([(930 + k * 20, 440), (960 + k * 20, 400), (968 + k * 20, 400), (938 + k * 20, 440)], sgn, 30.0, M['brs'], 1.0, 0.3))
        p.append(PL([(1000, 140), (1120, 172), (1120, 196), (1000, 166)], sgn, 30.0, M['red'], 2.2, 0.8))
        p.append(PL([(912, 404), (1110, 324), (1120, 350), (930, 428)], sgn, 30.0, M['red'], 2.6, 0.8))
        p.append(PL([(860, 300), (880, 300), (890, 430), (868, 432)], sgn, 30.0, M['blk'], 2.0, 0.6))
        p.append(PL([(236, 236), (300, 236), (330, 330), (306, 334)], sgn, 30.0, M['red'], 2.6, 0.8))
        p.append(PL([(704, 120), (820, 112), (840, 140), (720, 150)], sgn, 30.0, M['red'], 2.0, 0.6))
        p.append(PL(rrect(892, 160, 980, 182, 10), sgn, 30.0, M['blk'], 2.4, 0.6))                    # side slot block
        p.append(PL(rrect(960, 120, 990, 130, 3), sgn, 30.0, M['brs'], 1.4, 0.3))
        for (u, v) in ((900, 432), (1100, 186), (820, 150), (1120, 360)): p.append(mat(bevel(cyl('rv', P(u, v), 3.0, *yy(sgn, 30.0, 32.2), 'Y', 10), 0.3, 1), M['brs']))
    for sgn in (1, -1):                                                                     # stepped side armour, 3 tiers
        for pts, ds in (([(860, 116), (1000, 122), (1136, 160), (1136, 206), (860, 206)], (30.0, 31.8, 33.6, 35.4, 37.2, 39.0)),
                        ([(890, 420), (1136, 318), (1136, 376), (900, 446)], (30.0, 33.5, 37.0)),
                        ([(820, 214), (850, 214), (870, 330), (880, 440), (844, 444), (830, 330)], (30.0, 34.0)),
                        ([(206, 214), (312, 214), (350, 300), (360, 340), (330, 342), (226, 236)], (30.0, 32.0, 34.0, 36.0)),
                        ([(1146, 140), (1226, 144), (1226, 376), (1146, 380)], (34.0, 38.0, 42.0))):
            cx = sum(u for u, v in pts) / len(pts); cy = sum(v for u, v in pts) / len(pts)
            for k, d in enumerate(ds):
                f_ = 1.0 - 0.11 * k; q = [(cx + (u - cx) * f_, cy + (v - cy) * f_) for u, v in pts]
                hw_ = (d + 2.9 - 29.0) / 2; p.append(mat(bevel(cprism('ar', cp(q, 3), hw_, 0.9, sgn * (29.0 + hw_)), 0.2, 1), M['red'] if k % 2 == 0 else M['brs'] if k == 1 and d < 34 else M['red']))
        for pts, ds in (([(112, 108), (400, 108), (400, 194), (112, 194)], (36.0, 39.0, 42.0, 45.0)),):
            cx = sum(u for u, v in pts) / len(pts); cy = sum(v for u, v in pts) / len(pts)
            for k, d in enumerate(ds):
                f_ = 1.0 - 0.14 * k; q = [(cx + (u - cx) * f_, cy + (v - cy) * f_) for u, v in pts]
                hw_ = (d + 2.9 - 29.0) / 2; p.append(mat(bevel(cprism('ar', cp(q, 3), hw_, 0.9, sgn * (29.0 + hw_)), 0.2, 1), M['red']))
    for (u0, u1, w, h) in ((880, 1130, 24.0, 3.0), (900, 1100, 18.0, 6.0), (930, 1060, 12.0, 9.0), (120, 400, 30.0, 2.5), (150, 360, 22.0, 5.0), (190, 320, 14.0, 7.5), (960, 1030, 7.0, 11.5), (220, 290, 8.0, 10.0), (1150, 1222, 30.0, 4.0), (1165, 1210, 22.0, 8.0), (868, 902, 10.0, 13.0), (100, 140, 20.0, 12.0), (1175, 1200, 14.0, 12.0), (1000, 1020, 5.0, 14.5), (250, 270, 5.0, 15.5)):
        v = 130 if u0 > 1140 else (112 + (u0 - 880) * 0.12 if u0 > 800 else 92)
        p.append(mat(bevel(gbox('tp', X(u1), X(u0), -w, w, Z(v), Z(v) + h), 0.6, 1), M['red'] if h % 3 else M['brs']))
    # dark receiver plate / top rail + rear sight + knob
    p.append(mat(bevel(cprism('rp', cp([(590, 84), (830, 84), (870, 104), (880, 150), (820, 220), (780, 240), (700, 200), (590, 100)], 4), 16.0, 3.0), 0.4, 1), M['blk']))
    p.append(mat(bevel(gbox('rail', X(840), X(420), -14.0, 14.0, Z(96), Z(84)), 0.5, 1), M['blk']))
    for k in range(9): p.append(mat(bevel(gbox('rt', X(432 + k * 44) - 3.0, X(432 + k * 44) + 3.0, -14.5, 14.5, Z(84), Z(80)), 0.3, 1), M['blk']))
    p.append(mat(bevel(cprism('rs', cp([(806, 84), (830, 84), (836, 14), (826, 14), (816, 50)], 1), 6.0, 1.0), 0.3, 1), M['blk']))
    p.append(mat(bevel(cyl('kn', P(730, 64), 4.0, -4.0, 4.0, 'Y', 12), 0.3, 1), M['brs']))
    p.append(mat(bevel(plathe('knb', [(X(714), 0), (X(714), 4.0), (X(746), 4.0), (X(746), 0)], 12, Z(56)), 0.3, 1), M['brs']))
    p.append(mat(bevel(gbox('kp', X(732), X(728), -2.0, 2.0, Z(80), Z(60)), 0.3, 1), M['brs']))
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('emb', P(855, 116), 12.0, *yy(sgn, 15.0, 17.6), 'Y', 6), 0.5, 1), M['brs']))
    # feed canister (glass tube of rounds), angled
    cz = Z(166); cu = X(742)
    can = []
    can.append(mat(bevel(plathe('cn0', [(X(700), 0), (X(700), 20.0), (X(716), 20.0), (X(716), 0)], 24, Z(166)), 0.5, 1), M['brs']))
    can.append(mat(bevel(plathe('cn1', [(X(770), 0), (X(770), 20.0), (X(784), 18.0), (X(784), 0)], 24, Z(166)), 0.5, 1), M['brs']))
    can.append(mat(plathe('cng', [(X(716), 0), (X(716), 18.0), (X(770), 18.0), (X(770), 0)], 24, Z(166)), M['glass']))
    for k in range(5): can.append(ball(722 + k * 11, 166 + (k % 2) * 8 - 4, random.uniform(-6, 6), 7.0, M['vg']))
    for o in can:
        o.data.transform(Matrix.Translation((cu, 0, cz)) @ Matrix.Rotation(math.radians(-32), 4, 'Y') @ Matrix.Translation((-cu, 0, -cz)))
        (GL if o.data.materials[0] == M['lens'] else GP if o.data.materials[0] == M['vg'] else p).append(o)
    # lower rod + side handles
    p.append(mat(bevel(plathe('lr', [(X(416), 0), (X(416), 12.0), (X(846), 12.0), (X(846), 0)], 20, Z(432)), 0.4, 1), M['blk']))
    for u in (520, 668): p.append(mat(bevel(plathe('lc', [(X(u - 10), 0), (X(u - 10), 14.0), (X(u + 10), 14.0), (X(u + 10), 0)], 20, Z(432)), 0.4, 1), M['brs']))
    p.append(mat(bevel(cprism('lb', cp([(540, 380), (640, 380), (660, 430), (520, 430)], 6), 12.0, 2.0), 0.4, 1), M['blk']))
    through(p[-1], [(556, 392), (628, 392), (640, 418), (544, 418)], ch=0.4, hw=20)
    p.append(mat(bevel(cprism('lb2', cp([(760, 330), (790, 330), (850, 436), (820, 440)], 3), 10.0, 2.0), 0.4, 1), M['blk']))
    return J('Frame', p)

def build_handles():                                                                   # black side handles (cocking / charge) - RecoilBolt
    p = []
    for sgn in (1, -1):
        y = sgn * 70.0
        p.append(mat(bevel(plathe('hd', [(X(494), 0), (X(494), 13.0), (X(500), 15.0), (X(640), 15.0), (X(646), 13.0), (X(646), 0)], 20, Z(270), y), 0.6, 1), M['rub']))
        p.append(mat(bevel(plathe('hc', [(X(646), 0), (X(646), 10.0), (X(716), 10.0), (X(716), 0)], 16, Z(270), y), 0.4, 1), M['stl']))
        p.append(mat(bevel(plathe('hk', [(X(650), 0), (X(650), 17.0), (X(662), 17.0), (X(662), 0)], 20, Z(270), y), 0.4, 1), M['brs']))
        for k in range(6): p.append(mat(plathe('hr', [(X(510 + k * 22), 14.6), (X(510 + k * 22), 16.0), (X(516 + k * 22), 16.0), (X(516 + k * 22), 14.6)], 20, Z(270), y), M['blk']))
        p.append(mat(bevel(gbox('hs', X(712), X(700), *yy(sgn, 56.0, 70.0), Z(262), Z(278)), 0.4, 1), M['stl']))
    return J('RecoilBolt', p)

GRIP = [(770, 244), (812, 252), (840, 330), (852, 446), (806, 452), (790, 360), (764, 300)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(spl(GRIP, 3), 0.3), 22.0, 10.0), 0.4, 1), M['red'])]
    for sgn in (1, -1):
        p.append(PL([(782, 290), (816, 296), (832, 420), (812, 424)], sgn, 18.0, M['rub'], 1.6, 0.5))
        for k in range(8): p.append(mat(bevel(gbox('gr', X(828), X(796), *yy(sgn, 19.0, 20.0), Z(306 + k * 14), Z(302 + k * 14)), 0.3, 1), M['rub']))
    return J('Grip', p)

def build_mag():                                                                       # red forward ammo block
    p = [mat(bevel(cprism('Mag', cp([(282, 366), (410, 366), (414, 446), (282, 446)], 6), 28.0, 10.0), 0.4, 1), M['red'])]
    for sgn in (1, -1):
        p.append(PL(rrect(292, 378, 404, 386, 3), sgn, 28.0, M['brs'], 1.0, 0.3))
        for k, d in enumerate((31.0, 33.5, 36.0, 38.5)):
            p.append(mat(bevel(cprism('mt', cp(rrect(296 + k * 10, 392 + k * 6, 400 - k * 10, 440 - k * 6, 4), 2), (d - 27.0) / 2, 0.8, sgn * (27.0 + (d - 27.0) / 2)), 0.2, 1), M['red'] if k % 2 == 0 else M['brs']))
        p.append(PL(rrect(300, 398, 396, 434, 6), sgn, 28.0, M['red'], 1.6, 0.6))
    p.append(mat(bevel(plathe('mb', [(X(330), 0), (X(330), 10.0), (X(370), 10.0), (X(370), 0)], 16, Z(366)), 0.3, 1), M['brs']))
    return J('Mag', p)

BUTT = [(1146, 126), (1224, 130), (1232, 160), (1232, 360), (1222, 388), (1146, 388)]
TRG = [(744, 262), (760, 262), (772, 290), (760, 304), (752, 300), (758, 284)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['SpinDrum'] = build_drum(); O['Frame'] = build_frame(); O['RecoilBolt'] = build_handles(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    bp = [mat(bevel(cprism('bp', cp(BUTT, 6), 34.0, 12.0), 0.5, 1), M['rub'])]
    for k in range(9): bp.append(mat(bevel(gbox('br', X(1236), X(1226), -30.0, 30.0, Z(150 + k * 26), Z(140 + k * 26)), 0.4, 1), M['rub']))
    for u in (1158, 1172): bp.append(mat(bevel(cprism('bb', cp(rrect(u - 4, 132, u + 4, 384, 2), 1), 32.6, 1.0), 0.3, 1), M['brs']))
    O['Frame'] = join('Frame', [O['Frame']] + bp)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['blk'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(750, 266), 'Mag': P3(348, 400), 'RecoilBolt': P3(570, 270), 'SpinDrum': P3(560, 245)})

run(build_all, 'ppc')
