# TIMES UP ("Time's Up") - Mythic chrono sidearm. Ref: "Times Up ref.jpg" (left/right profile, top, bottom, muzzle, rear).
# Traced on refs/myth/tmu_grid.png = left profile (muzzle left) at 1.7x: 0.314 mm/px (grip 110 mm tall), bore V 150.
# Signature: white ceramic slide box with brass clockwork filigree + "TIME'S UP - VEX CHRONOMETRIC DIVISION", twin drilled mount brackets,
# stepped rear slide with an integrated chronometer (20:05:11 dial behind glass in a brass bezel), rear cooling fins + pips, cyan glow strips,
# gunmetal frame + rail, adaptive under-barrel module (light with two knurled brass rings), brass slide-release lever,
# rubber pistol grip, and the chronon plasma loop - a white arc from the frame front down to the grip base, with cyan plasma windows.
# Modern FPS detail: chamfered slide, front/rear serrations, ejection port, extractor, sights with tritium dots, mag base plate,
# slotted screws, rail teeth, knurling, takedown lever, stippled grip.  Moving parts: RecoilSlide, Trigger, Mag, SpinLight (knurled rings).
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'tmu', 'assets_leg_tmu', 'tmu.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 20, 150, 0.314
C0 = (-0.18, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx * 0.85, C0[1] + dy * 0.85, C0[2] + dz * 0.85)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'RecoilSlide', 'GlowVents', 'GlowLens'], 'lower': ['Frame', 'Mag', 'Trigger', 'SpinLight'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(7701)

def materials():
    base_materials()
    M['wh'] = wornH('tmu_wh', '#d6d4ce', '#c2c0ba', metal=0.15, rough=0.34, wear='#7d8086', edge=0.8, scratch=0.45, dirt=0.4, seed=77101)   # white ceramic
    M['gm'] = wornH('tmu_gm', '#34363a', '#2a2c30', metal=0.9, rough=0.36, wear='#8f9399', edge=0.6, scratch=0.45, dirt=0.35, seed=77102)
    M['blk'] = wornH('tmu_blk', '#18191b', '#111213', metal=0.75, rough=0.45, wear='#4d5055', edge=0.5, dirt=0.35, seed=77103)
    M['rub'] = wornH('tmu_rub', '#1f2022', '#161718', metal=0.0, rough=0.8, wear='#45474b', edge=0.45, dirt=0.4, seed=77104)
    M['brs'] = wornH('tmu_brs', '#b99355', '#94743e', metal=1.0, rough=0.26, wear='#f0d89c', edge=0.55, scratch=0.4, dirt=0.35, seed=77105)
    M['stl'] = wornH('tmu_stl', '#9c9fa4', '#86898e', metal=1.0, rough=0.25, wear='#dcdfe3', edge=0.45, scratch=0.3, seed=77106)
    M['dial'] = wornH('tmu_dial', '#0f3a3c', '#0b2e30', metal=0.2, rough=0.3, wear='#2a6a6c', edge=0.2, seed=77107)
    energy('lens', '#6fe8ff', 1.2); energy('vg', '#36f0ff', 3.6); energy('tri', '#9bff6a', 3.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['vg'], M['tri']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.12, 1), m)
def wire(pts, y, m, r=0.4, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.4, m=None, n=10): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 3.0, b), 'Y', n), 0.2, 1), m or M['stl'])
def slot_screw(x, y, sgn, d, r=1.8, m=None):
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 0.85, X(x) + r * 0.85, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
def rotX(o, a, zc, yc=0.0):
    o.data.transform(Matrix.Translation((0, yc, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, -yc, -zc))); return o
def rotY(o, a, xc, zc):
    o.data.transform(Matrix.Translation((xc, 0, zc)) @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation((-xc, 0, -zc))); return o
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
def gear(u, v, sgn, d, r, teeth, m):                                  # flat filigree cog proud of the slide
    out = [mat(bevel(cyl('cg', P(u, v), r - 1.4, *yy(sgn, d, d + 0.8), 'Y', 20), 0.2, 1), m)]
    xc, zc = X(u), Z(v)
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; b = gbox('ct', xc - 0.8, xc + 0.8, *yy(sgn, d, d + 0.8), zc + r - 1.8, zc + r + 0.4); out.append(rotY(mat(b, m), a, xc, zc))
    out.append(mat(cyl('ch', P(u, v), r * 0.35, *yy(sgn, d + 0.2, d + 1.0), 'Y', 10), M['gm'])); return out

# ------------------------------------------------------------------ front slide box (fixed shroud): white ceramic + brass filigree + text, drilled brackets
def build_barrels():
    p = []
    st = (ostep(20, 40, 30, 220, 20.0, 6, 5, 24.0, 15, 220) + ostep(40, 680, 15, 220, 24.0, 7, 5, 24.0, 15, 220))
    bx = oloft('Barrels', st, crown=0.86, sh=0.5)
    p.append(mat(bx, M['wh']))
    p.append(mat(plathe('bo', [(X(16), 0), (X(16), 5.8), (X(90), 5.8), (X(90), 0)], 18, Z(150)), M['blk']))                        # 9 mm-class bore
    p.append(mat(bevel(plathe('bc', [(X(18), 5.8), (X(18), 8.4), (X(22), 8.4), (X(22), 5.8)], 18, Z(150)), 0.3, 1), M['stl']))     # crown
    for sgn in (1, -1):
        d = 24.0
        p.append(PL(rrect(150, 150, 560, 176, 12), sgn, d, M['gm'], 0.6, 0.2))                                                     # engraved slot
        p.append(text_plate("TIME'S UP - VEX CHRONOMETRIC DIVISION", 350, 120, 13, sgn, d + 0.1, M['gm'], 0.12))
        for (u0, u1) in ((26, 66), (588, 656)): p.append(PL(rrect(u0, 154, u1, 176, 9), sgn, d, M['brs'], 1.4, 0.5))               # brass end caps
        for k in range(3): p.append(PL(rrect(84 + k * 18, 158, 96 + k * 18, 166, 2), sgn, d, M['gm'], 0.5, 0.2))                    # pips
        for k in range(2): p.append(PL(rrect(84 + k * 18, 168, 96 + k * 18, 176, 2), sgn, d, M['gm'], 0.5, 0.2))
        p.append(PL([(26, 196), (676, 196), (676, 206), (26, 206)], sgn, d, M['brs'], 0.7, 0.2))                                  # brass trim line
        # filigree: scroll border + cogs + leaf scrolls
        p.append(wire([(32, 28), (660, 28), (668, 40), (668, 92), (32, 92), (32, 28)], sgn * (d + 0.15), M['brs'], 0.55))
        for (u, v, r, n) in ((70, 50, 9, 12), (130, 74, 6, 9), (390, 58, 12, 14), (520, 50, 7, 10), (640, 76, 6, 9)): p += gear(u, v, sgn, d - 0.2, r * MMPX * 1.15, n, M['brs'])
        for k in range(8):
            u = 170 + k * 60 if k < 3 or k > 4 else 0
            if not u: continue
            pts = [(u + 32 * math.cos(t / 9 * 4.0) * (1 - t / 14), 60 - 18 * math.sin(t / 9 * 4.0) * (1 - t / 14)) for t in range(10)]
            p.append(wire(pts, sgn * (d - 1.6), M['brs'], 0.6))
        p.append(mat(bevel(cyl('fsc', P(632, 58), 8.0, *yy(sgn, d - 0.6, d + 1.0), 'Y', 16), 0.3, 1), M['brs']))                    # brass corner screw-boss
        # drilled mount brackets (white) under the box
        for (u0, u1) in ((96, 262), (478, 640)):
            p.append(PL([(u0, 220), (u1, 220), (u1 - 26, 300), (u0 + 26, 300)], sgn, d - 1.0, M['wh'], 2.0, 0.6))
            for k in range(2): p.append(mat(cyl('bh', P(u0 + 50 + k * 70, 268), 3.6 if k == 0 else 3.0, *yy(sgn, d - 2.0, d + 1.1), 'Y', 14), M['blk']))
            p += slot_screw(u0 + 40, 238, sgn, d + 1.0, 1.3); p += slot_screw(u1 - 40, 238, sgn, d + 1.0, 1.3)
    # top: raised vent rib with see-through slots (top-down view), brass edge inlays, stepped cover plates
    rib = cprism('rib', cp([(84, 15), (300, 15), (300, 6), (90, 6)], 2), 9.0, 2.5)
    p.append(mat(bevel(rib, 0.3, 1), M['wh']))
    for k in range(5): p.append(mat(bevel(gbox('rs', X(110 + k * 36), X(96 + k * 36), -13.0, 13.0, Z(15.5), Z(4)), 0.4, 1), M['gm']))   # vent fins over the bore
    for k in range(3): p.append(mat(bevel(gbox('tp', X(340 + k * 100), X(316 + k * 100), -16.0, 16.0, Z(16), Z(11 - k * 2)), 0.5, 1), M['wh']))   # stepped top plates
    for sgn in (1, -1): p.append(mat(bevel(gbox('ti', X(660), X(320), *sorted((sgn * 13.0, sgn * 15.5)), Z(16), Z(14.2)), 0.2, 1), M['brs']))
    p.append(mat(bevel(gbox('tc', X(676), X(600), -12.0, 12.0, Z(16), Z(9)), 0.5, 1), M['gm']))                                       # rear cap block
    # front sight with tritium dot
    p.append(mat(bevel(cprism('fs', cp([(44, 16), (50, 2), (72, 2), (78, 16)], 1.5), 2.4, 0.6), 0.2, 1), M['blk']))
    GP.append(mat(cyl('ft', P(61, 8), 1.1, -2.7, 2.7, 'X', 8) if False else bevel(cyl('ft', P(61, 8), 1.0, 2.2, 2.9, 'Y', 8), 0.1, 1), M['tri']))
    return J('Barrels', p)

# ------------------------------------------------------------------ rear slide (RecoilSlide): chronometer window, fins, serrations, sights, port
def build_slide():
    p = []
    st = (ostep(680, 700, 120, 220, 21.0, 6, 4, 22.0, 112, 220) + ostep(700, 1090, 112, 220, 22.0, 6, 4, 22.0, 112, 220)
          + ostep(1090, 1168, 112, 220, 22.0, 6, 4, 20.0, 120, 214))
    sl = oloft('RecoilSlide', st, crown=0.84, sh=0.5)
    p.append(mat(sl, M['wh']))
    for k in range(7): p.append(mat(bevel(gbox('tsr', X(1086 - k * 9), X(1080 - k * 9), -12.0, 12.0, Z(113), Z(109)), 0.3, 1), M['gm']))   # top serrations
    p.append(mat(bevel(gbox('trb', X(1030), X(880), -8.0, 8.0, Z(113), Z(106)), 0.4, 1), M['wh']))                                     # top rib over the chronometer
    p.append(mat(bevel(gbox('trp', X(860), X(700), -14.0, 14.0, Z(113), Z(109)), 0.4, 1), M['gm']))                                    # loaded-chamber plate
    p.append(mat(bevel(cprism('rsg', cp([(1090, 112), (1100, 96), (1148, 96), (1158, 112)], 2), 10.0, 2.0), 0.3, 1), M['blk']))       # rear sight
    p.append(mat(gbox('rsn', X(1128), X(1118), -2.0, 2.0, Z(104), Z(95)), M['wh']))
    # ejection port + extractor on the right side
    p.append(mat(bevel(cprism('ep', cp(rrect(700, 120, 790, 150, 3), 1.0), 2.0, 0.6, -22.6), 0.2, 1), M['blk']))
    p.append(mat(bevel(cprism('ex', cp(rrect(786, 136, 830, 144, 2), 0.5), 1.0, 0.3, -21.9), 0.2, 1), M['stl']))
    for sgn in (1, -1):
        d = 22.0
        p.append(PL([(882, 128), (1032, 128), (1032, 214), (882, 214), (870, 170)], sgn, d, M['brs'], 1.4, 0.5))                     # brass chronometer bezel
        p.append(mat(bevel(cyl('dz', P(964, 170), 13.4, *yy(sgn, d, d + 2.2), 'Y', 32), 0.5, 1), M['brs']))
        p.append(mat(cyl('dial', P(964, 170), 11.8, *yy(sgn, d + 1.6, d + 2.5), 'Y', 32), M['dial']))
        for k in range(12):                                                                                                          # hour marks
            a = 2 * math.pi * k / 12; b = gbox('hm', X(964) - 0.35, X(964) + 0.35, *yy(sgn, d + 2.45, d + 2.7), Z(170) + 9.0, Z(170) + 10.8)
            GP.append(rotY(mat(b, M['vg']), a, X(964), Z(170)))
        for (a, L, w) in ((math.radians(20 * 30 - 90 + 2.5), 6.0, 0.6), (math.radians(5 * 6), 9.0, 0.45), (math.radians(11 * 6 + 180), 9.6, 0.25)):   # 20:05:11 hands
            b = gbox('hd', X(964) - w, X(964) + w, *yy(sgn, d + 2.6, d + 2.9), Z(170), Z(170) + L); GP.append(rotY(mat(b, M['vg']), -a, X(964), Z(170)))
        p.append(text_plate('20:05:11', 964, 184, 4, sgn, d + 2.6, M['vg'], 0.08))
        for k in range(5): p.append(PL([(1040 + k * 14, 168), (1048 + k * 14, 168), (1048 + k * 14, 214), (1040 + k * 14, 214)], sgn, d + 0.4, M['gm'], 1.2, 0.4))   # cooling fins
        for k in range(3):
            p.append(PL(rrect(1110, 178 + k * 9, 1128, 184 + k * 9, 2), sgn, d - 1.0, M['gm'], 0.8, 0.2)); p.append(PL(rrect(1134, 178 + k * 9, 1150, 184 + k * 9, 2), sgn, d - 1.4, M['gm'], 0.8, 0.2))
        for k in range(4): p.append(PL([(714 + k * 12, 180), (720 + k * 12, 180), (720 + k * 12, 214), (714 + k * 12, 214)], sgn, d + 0.3, M['gm'], 0.7, 0.3))     # front serrations
        GP.append(PL(rrect(690, 182, 782, 192, 5), sgn, d + 0.2, M['vg'], 0.6, 0.2))                                                     # cyan glow strip
        p.append(wire([(890, 134), (950, 134)], sgn * (d + 1.5), M['brs'], 0.6))
    return J('RecoilSlide', p)

# ------------------------------------------------------------------ frame: rail, dust cover, trigger guard, slide lever, plasma loop
LOOP_O = [(420, 392), (446, 500), (510, 608), (608, 680), (730, 718), (880, 724)]
LOOP_I = [(880, 690), (740, 684), (630, 650), (540, 588), (486, 500), (464, 392)]
def build_frame():
    p = []
    fr = cprism('Frame', cp([(10, 220), (1040, 220), (1060, 250), (1020, 300), (780, 320), (700, 320), (620, 345), (10, 345)], 5), 20.0, 5.0)
    p.append(mat(bevel(fr, 0.4, 1), M['gm']))
    for k in range(14): p.append(mat(bevel(gbox('rt', X(40 + k * 34) - 5, X(40 + k * 34) + 5, -16.0, 16.0, Z(350), Z(342)), 0.3, 1), M['blk']))   # rail teeth
    p.append(mat(bevel(gbox('rb', X(520), X(20), -14.0, 14.0, Z(348), Z(340)), 0.3, 1), M['gm']))
    for sgn in (1, -1):
        d = 20.0
        p.append(PL(rrect(300, 236, 470, 290, 6), sgn, d, M['blk'], 1.0, 0.3))                                                           # dust-cover recess
        GP.append(mat(bevel(cyl('cl', P(452, 272), 5.0, *yy(sgn, d - 1, d + 1.6), 'Y', 16), 0.3, 1), M['vg']))                               # cyan status lights
        GP.append(mat(bevel(cyl('cl2', P(462, 352), 3.8, *yy(sgn, 13, 15.8), 'Y', 14), 0.3, 1), M['vg']))
        GP.append(PL(rrect(180, 318, 420, 326, 3), sgn, d, M['vg'], 0.5, 0.15))
        p.append(PL(rrect(500, 312, 610, 336, 4), sgn, d, M['blk'], 1.0, 0.3))                                                           # grip-texture block
        for k in range(6): p.append(PL(rrect(508 + k * 17, 316, 516 + k * 17, 332, 2), sgn, d + 0.8, M['rub'], 0.6, 0.2))
        for (u, v) in ((40, 240), (1000, 240), (640, 330)): p += slot_screw(u, v, sgn, d)
        p.append(mat(bevel(cyl('tdl', P(828, 274), 6.0, *yy(sgn, d, d + 3.0), 'Y', 14), 0.4, 1), M['brs']))                                 # takedown pivot
        p.append(mat(bevel(cyl('tdi', P(828, 274), 3.0, *yy(sgn, d + 2.5, d + 3.6), 'Y', 10), 0.3, 1), M['stl']))
    p.append(mat(bevel(cprism('lv', cp([(828, 266), (890, 262), (896, 274), (832, 282)], 2), 1.4, 0.4, 23.6), 0.2, 1), M['brs']))          # slide-release lever
    # trigger guard (squared combat guard with front hook) as flat strips
    tgp = [(690, 318), (700, 400), (716, 414), (800, 414), (830, 380)]
    for k in range(len(tgp) - 1):
        (u0, v0), (u1, v1) = tgp[k], tgp[k + 1]; L = math.hypot(u1 - u0, v1 - v0); nu, nv = -(v1 - v0) / L * 9, (u1 - u0) / L * 9
        p.append(mat(bevel(cprism('tg', cp([(u0 - nu * 0.5, v0 - nv * 0.5), (u1 - nu * 0.5, v1 - nv * 0.5), (u1 + nu * 0.5, v1 + nv * 0.5), (u0 + nu * 0.5, v0 + nv * 0.5)], 0.6), 6.0, 1.6), 0.3, 1), M['gm']))
    # chronon plasma loop: white arc frame front -> grip base, cyan windows inside
    B = [(446, 380), (452, 610), (610, 722), (908, 700)]
    def bz(t, o=0.0):
        a = [(1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3]
        u = sum(a[i] * B[i][0] for i in range(4)); v = sum(a[i] * B[i][1] for i in range(4))
        da = [-3 * (1 - t) ** 2, 3 * (1 - t) ** 2 - 6 * t * (1 - t), 6 * t * (1 - t) - 3 * t * t, 3 * t * t]
        du = sum(da[i] * B[i][0] for i in range(4)); dv = sum(da[i] * B[i][1] for i in range(4)); L = math.hypot(du, dv)
        return (u - dv / L * o, v + du / L * o)
    N = 28
    for k in range(N):
        t0, t1 = max(0.0, (k - 0.08) / N), min(1.0, (k + 1.08) / N)
        seg = cprism('loop', cp([bz(t0, -18), bz(t1, -18), bz(t1, 18), bz(t0, 18)], 0.2), 11.0, 3.4)
        p.append(mat(bevel(seg, 0.4, 1), M['wh']))
    for sgn in (1, -1):
        for (t0, t1) in ((0.06, 0.2), (0.25, 0.4), (0.45, 0.62), (0.67, 0.82), (0.86, 0.95)):
            ts = [t0 + (t1 - t0) * k / 6 for k in range(7)]
            GP.append(mat(bevel(cprism('lw', cp([bz(t, -6) for t in ts] + [bz(t, 6) for t in reversed(ts)], 0.2), 0.6, 0.15, sgn * 11.0), 0.1, 1), M['vg']))
            p.append(mat(bevel(cprism('lr', cp([bz(t, -10) for t in ts] + [bz(t, 10) for t in reversed(ts)], 0.2), 0.6, 0.2, sgn * 10.6), 0.1, 1), M['gm']))   # dark window frame
        for t in (0.225, 0.43, 0.645, 0.84): p += slot_screw(*bz(t), sgn, 11.0, 1.4)
    p.append(mat(bevel(cprism('lb', cp([(404, 330), (470, 330), (470, 396), (420, 396)], 3), 12.0, 3.0), 0.3, 1), M['gm']))                 # loop front socket
    return J('Frame', p)

# ------------------------------------------------------------------ under-barrel module: body + light tube; knurled brass rings spin (SpinLight)
def build_light_body():
    p = []; zc = Z(472)
    p.append(mat(bevel(cprism('ub', cp([(24, 354), (290, 354), (300, 380), (300, 430), (24, 430)], 5), 18.0, 4.0), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        for (u, v) in ((110, 382), (220, 382)): p.append(mat(bevel(cyl('ubk', P(u, v), 6.5, *yy(sgn, 17.0, 19.4), 'Y', 16), 0.4, 1), M['gm']))   # mode buttons
    p.append(mat(bevel(plathe('lt', [(X(22), 0), (X(22), 22.0), (X(28), 24.4), (X(384), 24.4), (X(384), 0)], 32, zc), 0.6, 1), M['gm']))
    for k in range(6): p.append(mat(plathe('lr', [(X(30 + k * 10), 23.8), (X(30 + k * 10), 25.6), (X(36 + k * 10), 25.6), (X(36 + k * 10), 23.8)], 32, zc), M['stl']))   # cooling rings
    GL.append(mat(plathe('lens', [(X(19), 0), (X(19), 20.0), (X(23), 20.0), (X(23), 0)], 28, zc), M['lens']))
    p.append(mat(bevel(plathe('rf', [(X(20), 18.0), (X(20), 22.4), (X(24), 22.4), (X(24), 18.0)], 28, zc), 0.3, 1), M['stl']))
    p.append(mat(bevel(cyl('ubb', P(216, 456), 6.0, -27.0, 27.0, 'Y', 14), 0.4, 1), M['brs']))                                           # brass cross-bolt
    return p

def build_spin():
    p = []; zc = Z(472)
    for (u0, u1) in ((150, 200), (300, 380)):
        p.append(mat(bevel(plathe('SpinLight', [(X(u0), 20.0), (X(u0), 25.6), (X(u0 + 3), 26.6), (X(u1 - 3), 26.6), (X(u1), 25.6), (X(u1), 20.0)], 40, zc), 0.4, 1), M['brs']))
        for k in range(24):                                                                                                          # knurling
            a = 2 * math.pi * k / 24; b = gbox('kn', X(u1 - 4), X(u0 + 4), -0.9, 0.9, zc + 26.2, zc + 27.4); p.append(rotX(mat(b, M['brs']), a, zc))
    return J('SpinLight', p)

GRIP = [(780, 300), (1020, 250), (1062, 330), (1082, 450), (1100, 560), (1112, 640), (1100, 662), (932, 664), (904, 560), (874, 452), (846, 370), (790, 334)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(spl(GRIP, 3), 0.3), 16.0, 6.0), 0.4, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(PL([(880, 330), (1020, 300), (1052, 400), (1074, 560), (1080, 630), (950, 634), (920, 540), (892, 440)], sgn, 16.0, M['rub'], 1.4, 0.5))
        for r in range(10):
            for c in range(5):
                u = 902 + c * 30 + r * 16 + (14 if r % 2 else 0); v = 350 + r * 28
                if u < 1050 + (r - 2) * 4 and u > 892 + r * 6: p.append(mat(bevel(cyl('st', P(u, v), 2.0, *yy(sgn, 16.8, 18.0), 'Y', 6), 0.25, 1), M['rub']))
        p.append(PL([(900, 300), (1010, 276), (1020, 300), (906, 322)], sgn, 16.4, M['gm'], 1.0, 0.4))                                   # beaver-tail plate
    p.append(mat(bevel(cprism('fsw', cp([(846, 370), (866, 364), (878, 420), (860, 430)], 2), 16.4, 4.0), 0.3, 1), M['rub']))
    return J('Grip', p)

def build_mag():
    p = [mat(bevel(cprism('Mag', cp([(916, 640), (1108, 634), (1136, 660), (1130, 690), (900, 696), (890, 668)], 4), 18.0, 4.0), 0.4, 1), M['wh'])]
    p.append(mat(bevel(cprism('mt', cp([(1108, 640), (1176, 600), (1196, 590), (1200, 606), (1134, 664)], 3), 8.0, 2.0), 0.3, 1), M['wh']))    # tail hook
    for sgn in (1, -1):
        for k in range(2): GP.append(PL(rrect(1000 + k * 40, 656, 1022 + k * 40, 678, 4), sgn, 18.0, M['vg'], 0.6, 0.2))                  # round-count lights
        p += slot_screw(950, 668, sgn, 18.0, 1.6)
    GP.append(mat(bevel(cyl('mtl', P(1184, 600), 3.0, -9.0, 9.0, 'Y', 12), 0.3, 1), M['vg']))
    return J('Mag', p)

TRG = [(716, 312), (736, 312), (748, 350), (742, 390), (726, 396), (730, 356)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['RecoilSlide'] = build_slide(); O['Frame'] = J('Frame', [build_frame()] + build_light_body())
    O['SpinLight'] = build_spin(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.2, 0.8), 0.2, 1), M['stl'])
    O['GlowVents'] = join('GlowVents', GP); O['GlowLens'] = join('GlowLens', GL)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(726, 324), 'Mag': P3(1010, 660), 'SpinLight': P3(260, 472), 'RecoilSlide': P3(920, 170)})

run(build_all, 'tmu')
