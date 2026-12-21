# LIL SHOCKA JR - Mythic arc target sidearm. Ref: "Lil Shocka ref.jpg" (side, top, rear elevations).
# Traced on refs/myth/lsk_grid.png (muzzle left, 1.3x): 0.32 mm/px (grip 120 mm tall), bore V 120.
# Signature: long brass bull barrel with slotted muzzle brake, engraved collar, black rings, "LIL SHOCKA JR" + scroll engraving and a gas slot;
# brass receiver box with a purple lightning cell behind a glass window held by riveted end clamps, three post sights with cyan tips,
# copper conduit lines, stepped rear block with scroll engraving, lower brass rail strip, black frame, big brass loop trigger guard with
# hook trigger, raked black grip with horizontal ribs, brass medallion, brass base coin + lanyard hole.
# Modern FPS detail: chamfered sections, flutes, rivets, slotted screws, knurling, glass, conduit, ribs.  Moving: RecoilBolt, Trigger, Mag.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'lsk', 'assets_leg_lsk', 'lsk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 8, 120, 0.32
C0 = (-0.2, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 0.85, C0[1] + dy * 0.85, C0[2] + dz * 0.85)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'RecoilBolt', 'GlowVents'], 'lower': ['Mag', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(8801)

def materials():
    base_materials()
    M['brs'] = wornH('lsk_brs', '#97763a', '#7a5e2a', metal=1.0, rough=0.38, wear='#d9bd7c', edge=0.6, scratch=0.5, dirt=0.6, seed=88101)
    M['blk'] = wornH('lsk_blk', '#1c1d20', '#141517', metal=0.7, rough=0.45, wear='#55585e', edge=0.55, scratch=0.4, dirt=0.35, seed=88102)
    M['rub'] = wornH('lsk_rub', '#202124', '#17181a', metal=0.0, rough=0.78, wear='#4a4c50', edge=0.45, dirt=0.4, seed=88103)
    M['cu'] = wornH('lsk_cu', '#9a5c36', '#7a4528', metal=1.0, rough=0.3, wear='#e0a07a', edge=0.5, seed=88104)
    M['stl'] = wornH('lsk_stl', '#8f9297', '#7a7d82', metal=1.0, rough=0.25, wear='#d8dbe0', edge=0.45, seed=88105)
    energy('lens', '#c9a0ff', 1.0); energy('vg', '#7a2cff', 2.0); energy('cy', '#e6d0ff', 5.0); energy('tp', '#6fe8ff', 4.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['vg'], M['cy'], M['tp']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.12, 1), m)
def wire(pts, y, m, r=0.4, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.4, m=None, n=10): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 3.0, b), 'Y', n), 0.2, 1), m or M['stl'])
def slot_screw(x, y, sgn, d, r=1.6, m=None):
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 0.85, X(x) + r * 0.85, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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

# ------------------------------------------------------------------ bull barrel + muzzle brake + collar
def build_barrels():
    p = []; zc = Z(120); R = 35 * MMPX
    st = ostep(100, 130, 86, 154, 14.0, 5, 5, 20.0, 86, 154) + ostep(130, 700, 86, 154, 24.0, 7, 7, 24.0, 86, 154) + ostep(700, 770, 86, 154, 24.0, 7, 7, 20.0, 88, 152)
    bl = oloft('Barrels', st, crown=0.8, sh=0.5); R = 24.0
    for k in range(5): through(bl, rrect(250 + k * 50, 112, 282 + k * 50, 128, 6), ch=0.3, hw=40)          # side lightening ports
    p.append(mat(bl, M['brs']))
    p.append(mat(plathe('core', [(X(250), 0), (X(250), 9.0), (X(500), 9.0), (X(500), 0)], 20, zc), M['blk']))      # inner barrel seen through ports
    for k in range(6): p.append(mat(bevel(gbox('tr', X(560 - k * 60), X(530 - k * 60), -10.0, 10.0, Z(88), Z(84)), 0.4, 1), M['blk']))   # top rib teeth
    p.append(mat(plathe('bo', [(X(4), 0), (X(4), 4.6), (X(120), 4.6), (X(120), 0)], 18, zc), M['blk']))
    # slotted muzzle brake: stepped body + side ports cut through
    mb = plathe('mb', [(X(8), 4.6), (X(8), 11.0), (X(14), 12.4), (X(96), 12.4), (X(100), 11.0), (X(100), 4.6)], 28, zc)
    for (u0, u1) in ((30, 52), (60, 82)): through(mb, rrect(u0, 104, u1, 136, 4), ch=0.3, hw=30)
    p.append(mat(bevel(mb, 0.4, 1), M['brs']))
    for (u0, u1) in ((30, 52), (60, 82)): p.append(mat(gbox('bk', X(u1 - 2), X(u0 + 2), -7.0, 7.0, Z(132), Z(108)), M['blk']))     # baffle cores
    p.append(mat(plathe('rg', [(X(100), 10.0), (X(100), 12.2), (X(130), 12.2), (X(130), 10.0)], 28, zc), M['blk']))                  # black rings
    p.append(mat(plathe('rg2', [(X(740), 10.0), (X(740), 12.6), (X(770), 12.6), (X(770), 10.0)], 28, zc), M['blk']))
    p.append(mat(bevel(plathe('col', [(X(130), 10.0), (X(130), 12.6), (X(184), 12.6), (X(184), 10.0)], 32, zc), 0.4, 1), M['brs']))   # engraved collar
    for k in range(16):
        a = 2 * math.pi * k / 16; b = gbox('kn', X(180), X(134), -0.7, 0.7, zc + 12.3, zc + 13.3); p.append(rotX(mat(b, M['brs']), a, zc))
    for sgn in (1, -1):
        p.append(text_plate('LIL SHOCKA JR', 655, 100, 13, sgn, R - 0.6, M['blk'], 0.12))
        p.append(PL(rrect(578, 114, 700, 126, 5), sgn, R - 1.5, M['blk'], 1.6, 0.3))                                                  # gas slot
        for k in range(7): p.append(mat(gbox('gs', X(586 + k * 16) - 0.6, X(586 + k * 16) + 0.6, *yy(sgn, R - 2.0, R + 0.2), Z(124), Z(116)), M['brs']))
        sc = [(500 + 30 * t / 9, 120 - 14 * math.sin(t / 9 * 4.2) * (1 - t / 12)) for t in range(10)]
        p.append(wire(sc, sgn * (R - 0.9), M['cu'], 0.45)); p.append(wire([(u, 2 * 120 - v) for u, v in sc], sgn * (R - 0.9), M['cu'], 0.45))
    return J('Barrels', p)

# ------------------------------------------------------------------ receiver box, cell window, sights, rail strip, frame, guard
def build_frame():
    p = []
    st = (ostep(770, 800, 76, 172, 20.0, 6, 5, 24.0, 72, 172) + ostep(800, 990, 72, 172, 24.0, 7, 5, 24.0, 72, 172)
          + ostep(990, 1100, 66, 172, 24.0, 7, 5, 24.0, 66, 172) + ostep(1100, 1200, 80, 172, 22.0, 6, 5, 20.0, 84, 172))
    rx = oloft('Frame', st, crown=0.85, sh=0.5)
    through(rx, rrect(862, 94, 1058, 150, 6), ch=0.5, hw=40)                                     # cell window (see-through to the cell)
    p.append(mat(rx, M['brs']))
    GP.append(mat(bevel(cprism('cell', cp([(856, 122), (882, 98), (1038, 98), (1064, 122), (1038, 146), (882, 146)], 1), 14.0, 3.0), 0.4, 1), M['vg']))   # hex crystal
    for sgn in (1, -1):
        d = 24.0
        GL.append(mat(cyl('gl', P(960, 122), 1.0, 0, 0, 'Y', 4), M['lens']) if False else None)
        for k in range(3):                                                                                                            # lightning arcs over the cell
            pts = [(880 + i * 17, 122 + (random.uniform(-12, 12) if 0 < i < 10 else 0) + (k - 1) * 6) for i in range(11)]
            GP.append(wire(pts, sgn * 14.2, M['cy'], 0.45, 4))
        for u in (848, 1072):                                                                                                         # riveted end clamps
            p.append(PL([(u - 20, 92), (u + 20, 92), (u + 26, 122), (u + 20, 152), (u - 20, 152), (u - 26, 122)], sgn, d, M['brs'], 2.0, 0.6))
            for (du, dv) in ((-8, 104), (8, 104), (-12, 122), (12, 122), (-8, 140), (8, 140)): p.append(mat(bevel(cyl('rv', P(u + du, dv), 2.4, *yy(sgn, d + 1.6, d + 2.8), 'Y', 8), 0.3, 1), M['blk']))
        p.append(PL([(1110, 96), (1180, 96), (1180, 168), (1110, 168)], sgn, d - 1.5, M['brs'], 1.4, 0.5))                             # rear scroll plate
        for k in range(3):
            sc = [(1120 + k * 18 + 16 * math.cos(t / 9 * 5), 140 - 16 * math.sin(t / 9 * 5) * (1 - t / 12)) for t in range(10)]
            p.append(wire(sc, sgn * (d - 0.2 + 0.4), M['cu'], 0.4))
        p.append(PL(rrect(858, 172, 1180, 198, 4), sgn, d - 2.0, M['brs'], 2.6, 0.8))                                                  # lower rail strip
        p.append(mat(bevel(cyl('rsb', P(940, 186), 6.0, *yy(sgn, d + 0.4, d + 2.2), 'Y', 14), 0.4, 1), M['brs']))                         # takedown button
        p += slot_screw(1000, 186, sgn, d + 0.6); p += slot_screw(1160, 186, sgn, d + 0.6)
        p.append(wire([(780, 100), (820, 100), (845, 108)], sgn * (d - 0.6), M['cu'], 0.6)); p.append(wire([(780, 140), (820, 140), (845, 134)], sgn * (d - 0.6), M['cu'], 0.6))   # conduit
    # three post sights with cyan tips
    for (u, v0) in ((790, 74), (945, 70), (1065, 66)):
        p.append(mat(bevel(cprism('ps', cp([(u - 12, v0 + 2), (u + 12, v0 + 2), (u + 8, v0 - 10), (u - 8, v0 - 10)], 1), 8.0, 1.5), 0.3, 1), M['blk']))
        p.append(mat(bevel(gbox('pp', X(u) - 1.2, X(u) + 1.2, -1.4, 1.4, Z(v0 - 10), Z(v0 - 46)), 0.3, 1), M['blk']))
        GP.append(mat(bevel(gbox('pt', X(u) - 1.4, X(u) + 1.4, -1.6, 1.6, Z(v0 - 46), Z(v0 - 58)), 0.4, 1), M['tp']))
    # black frame under the receiver
    fr = cprism('fr', cp([(820, 168), (1200, 168), (1200, 210), (1160, 246), (900, 236), (850, 232), (820, 214)], 5), 21.0, 5.0)
    p.append(mat(bevel(fr, 0.4, 1), M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(860, 214, 896, 230, 3), sgn, 21.0, M['brs'], 1.0, 0.3)); p += slot_screw(950, 225, sgn, 21.0, 2.2, M['brs'])
    # brass loop trigger guard
    tg = [(850, 226), (800, 236), (752, 262), (738, 296), (748, 330), (790, 346), (860, 352), (900, 338), (912, 300), (906, 246)]
    p += strip(tg, 10, 4.0, M['brs'])
    p.append(mat(bevel(cyl('tgp', P(796, 236), 5.0, -6.0, 6.0, 'Y', 12), 0.4, 1), M['brs']))
    return J('Frame', p)

def build_bolt():                                                    # black rear breech block (cocking piece) - slides back on fire
    p = [mat(bevel(cprism('RecoilBolt', cp([(1170, 86), (1204, 86), (1210, 96), (1210, 182), (1170, 182)], 2), 13.0, 3.0), 0.3, 1), M['blk'])]
    for k in range(6): p.append(mat(bevel(gbox('sr', X(1206), X(1196), -13.6, 13.6, Z(104 + k * 12), Z(100 + k * 12)), 0.3, 1), M['stl']))
    return J('RecoilBolt', p)

GRIP = [(902, 226), (1160, 236), (1182, 300), (1206, 400), (1222, 500), (1226, 556), (1212, 592), (1046, 596), (1030, 560), (1004, 470), (970, 380), (936, 300)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(spl(GRIP, 3), 0.3), 17.0, 6.0), 0.4, 1), M['blk'])]
    pan = [(950, 262), (1150, 262), (1188, 400), (1204, 520), (1196, 568), (1060, 570), (1028, 470), (990, 370)]
    for sgn in (1, -1):
        p.append(PL(pan, sgn, 17.0, M['rub'], 1.6, 0.6))
        for k in range(22):                                                                                                        # horizontal ribs
            v = 276 + k * 13
            us = [u for u, vv in [(950 + (v - 262) * 0.37, v)]]; u0 = us[0] + 8; u1 = 1146 + (v - 262) * 0.18 - 6
            if 1060 < u0 + 60 and not (1040 < u0 < 1140 and 374 < v < 466): pass
            p.append(mat(bevel(gbox('rb', X(u1), X(u0), *yy(sgn, 18.4, 19.6), Z(v + 3), Z(v - 3)), 0.4, 1), M['rub']))
        p.append(mat(bevel(cyl('med', P(1090, 420), 14.0, *yy(sgn, 18.6, 20.8), 'Y', 32), 0.5, 1), M['brs']))                       # medallion
        for k in range(8):
            a = 2 * math.pi * k / 8; p.append(mat(bevel(cyl('mr', (X(1090) + 9 * math.cos(a), Z(420) + 9 * math.sin(a)), 1.2, *yy(sgn, 20.6, 21.6), 'Y', 6), 0.2, 1), M['brs']))
        p.append(mat(bevel(cyl('mc', P(1090, 420), 4.0, *yy(sgn, 20.6, 22.2), 'Y', 12), 0.3, 1), M['cu']))
    return J('Grip', p)

def build_mag():
    p = [mat(bevel(cprism('Mag', cp([(1040, 586), (1214, 582), (1218, 604), (1044, 608)], 2), 15.0, 3.0), 0.3, 1), M['brs'])]
    p.append(mat(bevel(cyl('coin', P(1162, 582), 8.2, -16.0, 16.0, 'Y', 28), 0.5, 1), M['brs']))
    for k in range(3): p.append(mat(cyl('cr', P(1162, 582), 6.6 - k * 2.0, -16.6 - k * 0.2, 16.6 + k * 0.2, 'Y', 24), M['blk'] if k % 2 == 0 else M['brs']))
    ring = mat(bevel(plathe('lr', [(X(1040), 3.6), (X(1040), 5.4), (X(1060), 5.4), (X(1060), 3.6)], 14, Z(586)), 0.3, 1), M['stl'])
    p.append(ring)
    return J('Mag', p)

TRG = [(862, 236), (884, 236), (900, 270), (896, 310), (870, 336), (858, 330), (878, 300), (874, 262)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Frame'] = build_frame(); O['RecoilBolt'] = build_bolt(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(870, 240), 'Mag': P3(1120, 590), 'RecoilBolt': P3(1190, 130)})

run(build_all, 'lsk')
