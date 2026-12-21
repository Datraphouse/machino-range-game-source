# THE WALL ("The Big Great Wall") - Mythic slug shotgun. Ref: "The Wall Ref.jpg" (flipped). Grid refs/myth/twl_grid.png, 0.78 mm/px, bore V 100.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'twl', 'assets_leg_twl', 'twl.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 4, 110, 0.78
C0 = (-0.42, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 1.7, C0[1] + dy * 1.7, C0[2] + dz * 1.7)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'GlowVents', 'GlowLens'], 'lower': ['SpinRing', 'Mag', 'Trigger', 'RecoilSlide'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9903)

def materials():
    base_materials()
    M['olv'] = wornH('twl_olv', '#4a4d34', '#3c3f2a', metal=0.35, rough=0.48, wear='#9a9a80', edge=0.8, scratch=0.7, dirt=0.7, seed=99301)
    M['stl'] = wornH('twl_stl', '#8c8f94', '#73767b', metal=1.0, rough=0.3, wear='#d8dbe0', edge=0.5, scratch=0.6, seed=99302)
    M['brs'] = wornH('twl_brs', '#a08440', '#80672e', metal=1.0, rough=0.34, wear='#e0c784', edge=0.6, scratch=0.5, seed=99303)
    M['lea'] = wornH('twl_lea', '#4a3426', '#3a281c', metal=0.0, rough=0.7, wear='#7a5a44', edge=0.6, scratch=0.4, dirt=0.5, seed=99304)
    M['blk'] = wornH('twl_blk', '#1e1f21', '#161718', metal=0.6, rough=0.5, wear='#55585e', edge=0.5, scratch=0.4, seed=99305)
    M['rub'] = wornH('twl_rub', '#262820', '#1c1d18', metal=0.0, rough=0.78, wear='#55584a', edge=0.5, dirt=0.5, seed=99306)
    energy('lens', '#a8ffb0', 0.5); energy('vg', '#ff9a2a', 4.0); energy('cy', '#ffc060', 6.0); energy('tp', '#40ff60', 4.0)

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
def dens(pts, n=4):
    out = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        for k in range(n): t = k / n; out.append((a + (c - a) * t, b + (d - b) * t))
    out.append(pts[-1])
    return [out[0]] + [((out[i - 1][0] + 2 * out[i][0] + out[i + 1][0]) / 4, (out[i - 1][1] + 2 * out[i][1] + out[i + 1][1]) / 4) for i in range(1, len(out) - 1)] + [out[-1]]

# ------------------------------------------------------------------ vented upper shroud + barrel + straps
def build_barrels():
    p = []
    st = ostep(4, 30, 52, 136, 30.0, 10, 8, 36.0, 46, 140) + ostep(30, 600, 46, 140, 36.0, 12, 8, 36.0, 46, 140)
    sh = oloft('Barrels', st, crown=0.6, sh=0.5)
    for k in range(5): through(sh, rrect(22 + k * 46, 40, 58 + k * 46, 62, 10), ch=0.4, hw=10)        # top scallops (shallow)
    for k in range(3): through(sh, rrect(20, 90 + k * 14, 210, 96 + k * 14, 3), ch=0.3, hw=60)       # side slots, see-through
    p.append(mat(sh, M['olv']))
    p.append(mat(plathe('bore', [(X(0), 0), (X(0), 18.0), (X(60), 18.0), (X(60), 0)], 28, Z(100)), M['blk']))
    p.append(mat(bevel(plathe('mz', [(X(0), 17.0), (X(0), 22.0), (X(10), 24.0), (X(30), 24.0), (X(30), 17.0)], 28, Z(100)), 0.5, 1), M['stl']))
    for sgn in (1, -1):
        p.append(PL(rrect(220, 60, 590, 130, 10), sgn, 36.0, M['olv'], 2.0, 0.8))
        p.append(PL(rrect(240, 70, 570, 120, 8), sgn, 38.0, M['stl'], 1.2, 0.4))
        p.append(mat(bevel(cyl('badge', P(160, 108), 16.0, *yy(sgn, 36.0, 38.6), 'Y', 6), 0.6, 1), M['stl']))
        p.append(mat(bevel(cyl('badge2', P(470, 92), 13.0, *yy(sgn, 39.0, 41.4), 'Y', 6), 0.5, 1), M['stl']))
        p.append(mat(bevel(cyl('bc', P(160, 108), 8.0, *yy(sgn, 38.0, 40.0), 'Y', 16), 0.3, 1), M['brs']))
        for (u0, u1) in ((240, 290), (330, 380), (430, 480), (520, 570)):                                 # leather straps wrap diagonally
            for (va, vb, d) in ((40, 140, 37.0),):
                p.append(mat(bevel(cprism('lst', cp([(u0, va), (u0 + 24, va), (u1 + 24, vb), (u1, vb)], 1), 1.6, 0.4, sgn * (d + 0.9)), 0.2, 1), M['lea']))
    for (u0, u1) in ((240, 290), (330, 380), (430, 480), (520, 570)):
        p.append(mat(bevel(gbox('stt', X(u0 + 24), X(u0), -38.6, 38.6, Z(46) + 0.2, Z(46) + 1.8), 0.3, 1), M['lea']))
        p.append(mat(bevel(cyl('bk', P(u0 + 12, 36), 10.0, -6.0, 6.0, 'Y', 16), 0.6, 1), M['stl']))      # buckle loops on top
        p.append(mat(cyl('bkh', P(u0 + 12, 36), 5.5, -6.4, 6.4, 'Y', 12), M['blk']))
    return J('Barrels', p)

def build_slide():                                                   # lower pump tube with scallop grips
    p = []
    p.append(xtube(10, 300, 168, 26.0, 0, M['olv'])); p.append(xtube(300, 600, 168, 27.5, 0, M['stl']))
    for k in range(4): p.append(mat(bevel(plathe('sg', [(X(70 + k * 50), 26.0), (X(70 + k * 50), 28.5), (X(100 + k * 50), 28.5), (X(100 + k * 50), 26.0)], 24, Z(168)), 0.4, 1), M['stl']))
    for u in (300, 440, 600): p.append(mat(bevel(plathe('rgs', [(X(u - 5), 26.0), (X(u - 5), 29.8), (X(u + 5), 29.8), (X(u + 5), 26.0)], 24, Z(168)), 0.4, 1), M['brs']))
    for sgn in (1, -1):
        p.append(xtube(80, 320, 150, 4.5, sgn * 30.0, M['stl'], 10))                                          # side rods
        for k in range(8): p.append(mat(plathe('rr', [(X(360 + k * 8), 4.2), (X(360 + k * 8), 6.0), (X(364 + k * 8), 6.0), (X(364 + k * 8), 4.2)], 10, Z(150), sgn * 30.0), M['stl']))
    return J('RecoilSlide', p)

def build_frame():
    p = []
    st = (ostep(600, 640, 44, 200, 36.0, 12, 10, 38.0, 42, 200) + ostep(640, 1090, 42, 200, 38.0, 12, 10, 36.0, 42, 190)
          + ostep(1090, 1180, 46, 182, 34.0, 12, 12, 28.0, 66, 168) + ostep(1180, 1228, 66, 168, 28.0, 12, 12, 18.0, 96, 150))
    rx = oloft('Frame', st, crown=0.6, sh=0.5)
    through(rx, rrect(880, 86, 1040, 116, 6), ch=0.4, hw=60)                                              # ejection window (see-through)
    p.append(mat(rx, M['olv']))
    for sgn in (1, -1):
        p.append(PL(rrect(640, 50, 860, 130, 10), sgn, 38.0, M['olv'], 2.0, 0.8))
        p.append(PL(rrect(660, 60, 850, 122, 8), sgn, 40.0, M['brs'], 0.8, 0.3))
        p.append(PL(rrect(670, 66, 840, 116, 8), sgn, 40.6, M['olv'], 0.8, 0.3))
        p.append(text_plate('PATROL UNIT 1775', 755, 76, 13, sgn, 41.6, M['brs'], 0.2))
        p.append(text_plate('SECTOR 1', 755, 96, 11, sgn, 41.6, M['brs'], 0.2))
        p.append(PL(rrect(870, 76, 1050, 126, 8), sgn, 38.0, M['stl'], 1.6, 0.5))
        p.append(PL(rrect(860, 136, 1080, 160, 6), sgn, 37.0, M['olv'], 2.0, 0.6))
        p.append(text_plate('The Big Great Wall', 970, 148, 15, sgn, 39.8, M['brs'], 0.2))
        p.append(PL([(1100, 70), (1170, 64), (1210, 100), (1214, 140), (1100, 150)], sgn, 32.0, M['brs'], 0.8, 0.3))
        p.append(PL([(1112, 80), (1166, 76), (1198, 104), (1200, 134), (1112, 140)], sgn, 32.6, M['olv'], 1.0, 0.3))
        for (u, v) in ((620, 120), (620, 180), (1080, 180), (880, 180)): p.append(mat(bevel(cyl('rv', P(u, v), 3.2, *yy(sgn, 33.0, 40.4), 'Y', 10), 0.3, 1), M['brs']))
        p.append(mat(bevel(cyl('eg', P(1150, 106), 14.0, *yy(sgn, 31.0, 34.6), 'Y', 6), 0.5, 1), M['brs']))   # eagle crest boss
    for (u, sz) in ((1000, 11.0), (1040, 9.0), (1070, 9.0)):
        p.append(mat(bevel(cyl('tk', P(u, 40), sz, -sz, sz, 'Y', 16), 0.5, 1), M['stl']))                      # top knobs / screws
        p.append(mat(bevel(plathe('tkp', [(X(u - sz), 0), (X(u - sz), 2.0), (X(u + sz), 2.0), (X(u + sz), 0)], 16, Z(42)), 0.3, 1), M['stl']))
    # red-dot optic
    p.append(mat(bevel(cprism('od', cp([(888, 44), (976, 44), (968, 26), (940, 4), (912, 6), (896, 24)], 3), 14.0, 3.0), 0.5, 1), M['blk']))
    through(p[-1], [(910, 34), (956, 34), (950, 14), (916, 14)], ch=0.4, hw=30)
    GL.append(mat(cprism('ol', cp([(912, 32), (954, 32), (948, 16), (918, 16)], 1), 0.6, 0.1, 0), M['lens']))
    GP.append(mat(bevel(cyl('dot', P(933, 24), 1.4, -0.9, 0.9, 'Y', 8), 0.2, 1), M['tp']))
    # loading gate block
    p.append(mat(bevel(cprism('lg', cp([(600, 196), (880, 196), (880, 214), (640, 214)], 4), 30.0, 6.0), 0.5, 1), M['olv']))
    # glowing conduit from the ring to the barrel
    for sgn in (1, -1):
        cpts = dens([(812, 100), (760, 112), (700, 128), (640, 140), (560, 128), (480, 138), (420, 150), (330, 150)])
        GP.append(wire(cpts, sgn * 40.5, M['vg'], 2.6, 8))
        p.append(wire([(u, v + 9) for u, v in cpts], sgn * 39.0, M['brs'], 1.6, 6))
    # trigger guard loop
    p += strip([(900, 196), (880, 230), (900, 270), (960, 300), (1010, 316), (1040, 310), (1046, 290)], 10, 6.0, M['olv'])
    p.append(mat(bevel(cyl('gp', P(1046, 300), 6.0, -8.0, 8.0, 'Y', 12), 0.4, 1), M['brs']))
    return J('Frame', p)

def build_ring():                                                    # glowing chrono ring - spins on fire
    p = []
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('rg', P(830, 86), 30.0, *yy(sgn, 38.0, 44.0), 'Y', 40), 0.8, 1), M['brs']))
        p.append(mat(cyl('rgi', P(830, 86), 22.0, *yy(sgn, 43.2, 44.6), 'Y', 36), M['blk']))
        for k in range(6):
            a = 2 * math.pi * k / 6
            GP.append(mat(bevel(cprism('sw', cp([(830 + 6 * math.cos(a), 86 + 6 * math.sin(a)), (830 + 22 * math.cos(a + 0.5), 86 + 22 * math.sin(a + 0.5)), (830 + 18 * math.cos(a + 0.9), 86 + 18 * math.sin(a + 0.9))], 0.2), 0.7, 0.1, sgn * 44.8), 0.1, 1), M['vg']))
        GP.append(mat(cyl('rgc', P(830, 86), 6.0, *yy(sgn, 44.0, 45.4), 'Y', 16), M['cy']))
    return J('SpinRing', p)

GRIP = [(880, 196), (1080, 196), (1110, 260), (1130, 320), (1080, 330), (1040, 300), (990, 250), (920, 220)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(spl(GRIP, 3), 0.3), 24.0, 9.0), 0.4, 1), M['olv'])]
    for sgn in (1, -1):
        p.append(PL([(1010, 236), (1080, 226), (1108, 290), (1112, 316), (1080, 320), (1050, 290)], sgn, 24.0, M['rub'], 1.8, 0.6))
        for k in range(6): p.append(mat(bevel(gbox('gt', X(1100 - k * 4), X(1050 - k * 4), *yy(sgn, 25.6, 26.6), Z(244 + k * 12), Z(240 + k * 12)), 0.3, 1), M['rub']))
        p.append(mat(bevel(cyl('ge', P(1085, 282), 7.0, *yy(sgn, 26.0, 27.6), 'Y', 6), 0.3, 1), M['brs']))
    return J('Grip', p)

def build_mag():                                                     # under-tube shell carrier / gate
    p = [mat(bevel(cprism('Mag', cp([(700, 214), (860, 214), (852, 232), (708, 232)], 4), 24.0, 5.0), 0.5, 1), M['stl'])]
    for k in range(4): p.append(mat(bevel(cyl('sh', P(724 + k * 36, 223), 6.0, -25.0, 25.0, 'Y', 12), 0.4, 1), M['brs']))
    return J('Mag', p)

TRG = [(944, 214), (960, 214), (968, 246), (956, 262), (950, 256), (956, 236)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['RecoilSlide'] = build_slide(); O['Frame'] = build_frame(); O['SpinRing'] = build_ring(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(950, 220), 'Mag': P3(780, 222), 'RecoilSlide': P3(450, 168), 'SpinRing': P3(830, 86)})

run(build_all, 'twl')
