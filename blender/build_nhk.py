# NIGHTHAWK ("Hawkeye") - Mythic scoped .50 revolver. Refs: "Nighthawk.jpg" (left/right profile, top, bottom, muzzle, rear; 420 x 180 x 70 mm)
# + "Nighthawk Ref.jpg" (exploded diagram). Traced on refs/myth/nhk_grid.png = right profile (muzzle left) at 1.6x: 0.43 mm/px, upper bore V 192.
# Signature features: twin-tube brushed barrel shroud (upper .50 bore + lower tube) with a cyan ammo/telemetry display and a stepped bracket joint,
# under-rail, dark navy frame with carbon-fibre top/lower panels and a silver hawk emblem, stamped caption, brass trim line + 3 rubber side buttons,
# fluted steel cylinder with brass rim, brass hammer spur, curved trigger, black rubber finger-groove grip with brass medallion + brass inlay,
# full-length sniper scope with turrets, two rings, flip-up caps, on a rail mount. WIDTH: shroud hw 26, frame 28, cylinder R 26.5, grip 21.
# Moving parts: SpinCyl (indexes on fire, spins on reload), RecoilHammer, Trigger, Mag (ejector star).
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'nhk', 'assets_leg_nhk', 'nhk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 5, 192, 0.43
C0 = (-0.2, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx * 0.95, C0[1] + dy * 0.95, C0[2] + dz * 0.95)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'RecoilHammer', 'Optic'], 'lower': ['SpinCyl', 'Mag', 'Trigger', 'GlowDisplay', 'GlowLens'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
CYV, CYR = 228, 26.5            # cylinder axis (grid V) and radius (mm); top chamber lines up with the bore at V 190
SZ = 85                         # scope axis (grid V)
random.seed(5501)

def materials():
    base_materials()
    M['sil'] = wornH('nhk_sil', '#a8aaae', '#94969a', metal=1.0, rough=0.2, wear='#dcdee2', edge=0.3, scratch=0.18, dirt=0.1, seed=55101)   # brushed shroud
    M['gm'] = wornH('nhk_gm', '#56585e', '#46484e', metal=1.0, rough=0.28, wear='#b0b2b8', edge=0.7, scratch=0.5, dirt=0.4, seed=55102)
    M['nav'] = wornH('nhk_nav', '#1e2a3c', '#16202e', metal=0.9, rough=0.24, wear='#5a6a82', edge=0.55, scratch=0.35, dirt=0.3, seed=55103)  # dark navy frame
    M['cf'] = wornH('nhk_cf', '#24262a', '#1a1c1f', metal=0.3, rough=0.32, wear='#55585e', edge=0.3, dirt=0.2, seed=55104)
    M['blk'] = wornH('nhk_blk', '#141518', '#0e0f11', metal=0.85, rough=0.38, wear='#4a4c52', edge=0.5, dirt=0.3, seed=55105)
    M['brs'] = wornH('nhk_brs', '#c09a52', '#9c7a3a', metal=1.0, rough=0.22, wear='#f0d898', edge=0.5, scratch=0.4, dirt=0.3, seed=55106)
    M['rub'] = wornH('nhk_rub', '#1b1b1d', '#121214', metal=0.0, rough=0.78, wear='#44464a', edge=0.5, dirt=0.35, seed=55107)
    M['cst'] = wornH('nhk_cst', '#b0b2b6', '#9c9ea2', metal=1.0, rough=0.2, wear='#e4e6ea', edge=0.4, scratch=0.25, dirt=0.15, seed=55108)   # cylinder steel
    carbon(M['cf'])
    energy('lens', '#2a6a8a', 1.2); energy('scr', '#38e0ff', 3.2); energy('scr2', '#9af4ff', 4.0); energy('red', '#ff3030', 3.0)

def carbon(m, scale=380.0):
    nt = m.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale
    nt.links.new(tc.outputs['Object'], ck.inputs['Vector']); ck.inputs['Color1'].default_value = (0.012, 0.013, 0.015, 1); ck.inputs['Color2'].default_value = (0.05, 0.052, 0.058, 1)
    nt.links.new(ck.outputs['Color'], bs.inputs['Base Color'])

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['scr'], M['scr2'], M['red']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.2, ch=0.5): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.5, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.6, m=None, n=10): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 4.0, b), 'Y', n), 0.25, 1), m or M['blk'])
def ngon(cx, cy, r, n=10): return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
def rotX(o, a, zc):
    o.data.transform(Matrix.Translation((0, 0, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, -zc))); return o
def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.25):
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

# ------------------------------------------------------------------ twin-tube barrel shroud + display + rail
def build_barrels():
    p = []
    # housing that wraps both tubes (wide, chamfered, steps down at the bracket joint)
    st = (ostep(34, 60, 154, 300, 22.0, 10, 8, 25.0, 152, 302) + ostep(60, 322, 152, 302, 25.0, 11, 9, 25.5, 152, 302)
          + ostep(322, 322, 152, 302, 25.5, 11, 9, 23.0, 158, 296) + ostep(322, 360, 158, 296, 23.0, 9, 8, 23.0, 158, 296))
    b = oloft('Barrels', st, crown=0.82, sh=0.5)
    for k in range(5): through(b, rrect(80 + k * 46, 232, 112 + k * 46, 238, 2), ch=0.4, hw=60)   # slot row in the seam between the tubes
    p.append(mat(b, M['sil']))
    # protruding tube ends: upper bore (r 17) with knurled cap ring, lower tube (r 13.3)
    p.append(mat(bevel(plathe('ut', [(X(5), 9.0), (X(5), 15.6), (X(8), 17.0), (X(40), 17.0), (X(40), 9.0)], 36, Z(192)), 0.4, 1), M['gm']))
    p.append(mat(plathe('kn', [(X(10), 16.0), (X(10), 17.6), (X(30), 17.6), (X(30), 16.0)], 48, Z(192)), M['blk']))
    for k in range(24):                                                                                   # knurl teeth on the cap ring
        a = k * 2 * math.pi / 24; t = gbox('kt', X(29), X(11), -0.9, 0.9, Z(192) + 17.3, Z(192) + 18.4); p.append(mat(rotX(t, a, Z(192)), M['gm']))
    p.append(mat(plathe('ubo', [(X(4), 0), (X(4), 6.6), (X(60), 6.6), (X(60), 0)], 20, Z(192)), M['blk']))   # .50 bore
    p.append(mat(bevel(plathe('lt', [(X(15), 6.0), (X(15), 12.2), (X(18), 13.3), (X(42), 13.3), (X(42), 6.0)], 32, Z(269)), 0.4, 1), M['blk']))
    p.append(mat(plathe('lbo', [(X(14), 0), (X(14), 6.2), (X(60), 6.2), (X(60), 0)], 18, Z(269)), M['blk']))
    for sgn in (1, -1):
        d = 25.6
        # brushed panels with an engraved seam; stepped bracket at the frame joint
        p.append(PL([(46, 158), (300, 158), (322, 168), (322, 228), (46, 228)], sgn, d, M['sil'], 1.0, 0.4))
        p.append(PL([(46, 240), (300, 240), (322, 250), (322, 294), (46, 294)], sgn, d, M['sil'], 1.0, 0.4))
        p.append(wire([(300, 156), (330, 156), (338, 166), (338, 296)], sgn * (d + 0.9), M['brs'], 0.55))      # brass bracket outline
        p.append(PL([(326, 160), (356, 160), (356, 228), (340, 236), (340, 296), (326, 296)], sgn, 23.6, M['gm'], 1.6, 0.5))
        p.append(scr(355, 210, sgn, 23.0, 25.6, 4.6, M['blk'], 16))                                         # bracket pivot (round boss)
        p.append(scr(355, 210, sgn, 25.0, 26.2, 2.2, M['gm'], 10))
        # display: bezel + glowing screen + readout cells
        p.append(PL(rrect(232, 176, 326, 220, 4), sgn, d + 0.6, M['blk'], 1.2, 0.4))
        p.append(PL(rrect(238, 181, 320, 215, 2), sgn, d + 1.7, M['scr'], 0.3, 0.05))
        for k in range(4): p.append(PL(rrect(244 + k * 15, 199, 256 + k * 15, 211, 1), sgn, d + 2.0, M['scr2'], 0.25, 0.05))
        p.append(PL(rrect(306, 199, 318, 211, 1), sgn, d + 2.0, M['red'], 0.25, 0.05))
        p.append(text_plate('NHK-50  SYNC 98%', 276, 189, 9, sgn, d + 2.05, M['blk'], 0.15))
        p.append(text_plate('LONG RANGE // HAWKEYE', 190, 262, 9, sgn, d + 1.05, M['gm'], 0.2))
        for (x, y) in ((52, 172), (40, 214), (40, 260), (300, 262), (300, 172)): p.append(scr(x, y, sgn, d - 1, d + 1.4, 1.5))
        p.append(PL([(60, 300), (440, 300), (440, 306), (60, 306)], sgn, 18.0, M['gm'], 1.0, 0.3))
    # under-rail with cross slots (law 6 rhythm)
    p.append(mat(bevel(gbox('rail', X(440), X(44), -11.0, 11.0, Z(318), Z(300)), 0.6, 1), M['blk']))
    for k in range(19): p.append(mat(gbox('rt', X(64 + k * 20), X(54 + k * 20), -11.6, 11.6, Z(320), Z(310)), M['blk']))
    for k in range(18): through(p[-20], rrect(66 + k * 20, 312, 70 + k * 20, 320, 0.5), ch=0.2, hw=20) if False else None
    p.append(mat(bevel(gbox('ej', X(320), X(60), -4.0, 4.0, Z(236), Z(228)), 0.5, 1), M['gm']))       # ejector rod housing between tubes
    return J('Barrels', p)

# ------------------------------------------------------------------ frame: navy body, carbon panels, hawk emblem, cylinder window, brass trim, buttons
def build_frame():
    p = []
    st = ostep(356, 400, 150, 330, 26.0, 9, 8, 28.0, 140, 334) + ostep(400, 640, 140, 334, 28.0, 10, 8, 28.0, 140, 334)
    p.append(mat(oloft('fbody', st, crown=0.84, sh=0.5), M['nav']))
    # cylinder frame + recoil shield + top strap (window cut through for the cylinder)
    fr = cprism('Frame', cp([(630, 140), (820, 152), (842, 168), (846, 300), (812, 334), (636, 338)], 5), 28.5, 9.0)
    through(fr, rrect(642, 164, 786, 292, 8), ch=1.0, hw=60)
    p.append(mat(bevel(fr, 0.4, 1), M['gm']))
    p.append(mat(bevel(gbox('strap', X(820), X(560), -16.0, 16.0, Z(150), Z(132)), 0.8, 1), M['nav']))          # top strap under the scope rail
    for sgn in (1, -1):
        d = 28.4
        cfp = [(402, 144), (628, 144), (636, 158), (590, 166), (540, 160), (470, 168), (402, 168)]
        p.append(PL(cfp, sgn, d, M['cf'], 1.0, 0.4))                                                               # carbon top panel
        p.append(PL([(358, 236), (440, 236), (440, 300), (358, 300)], sgn, d - 1.0, M['cf'], 1.0, 0.4))            # carbon lower panel
        p.append(PL([(540, 168), (620, 166), (632, 210), (596, 214), (560, 196)], sgn, d, M['cf'], 1.2, 0.5))       # carbon swoop by the cylinder
        p.append(wire([(402, 170), (470, 170), (540, 162), (590, 168), (636, 160)], sgn * (d + 0.7), M['brs'], 0.5)) # brass pinstripe
        # hawk emblem: two swept wings + head
        for s_ in (-1, 1):
            p.append(PL([(428, 192), (428 + s_ * 20, 176), (428 + s_ * 26, 178), (428 + s_ * 16, 190), (428 + s_ * 8, 196)], sgn, d + 0.8, M['sil'], 0.6, 0.2))
        p.append(PL([(424, 190), (432, 190), (430, 202), (426, 202)], sgn, d + 0.8, M['sil'], 0.6, 0.2))
        p.append(text_plate('NIGHTHAWK // SNIPER PISTOL // CALIBER .50', 528, 248, 7, sgn, d + 0.25, M['sil'], 0.15))
        p.append(scr(454, 212, sgn, d - 1, d + 1.4, 2.0, M['gm']))
        p.append(PL([(500, 284), (630, 284), (630, 292), (500, 292)], sgn, d + 0.2, M['brs'], 0.8, 0.3))           # brass trim line
        for k in range(3):                                                                                       # 3 rubber side buttons on a brass base
            x0 = 512 + k * 40
            p.append(PL(rrect(x0, 296, x0 + 34, 328, 3), sgn, d - 2.0, M['rub'], 3.0, 1.0))
            for g in range(3): p.append(PL(rrect(x0 + 8 + g * 8, 304, x0 + 11 + g * 8, 320, 1), sgn, d + 1.0, M['blk'], 0.4, 0.1))
        p.append(PL([(506, 330), (640, 330), (640, 338), (506, 338)], sgn, d - 3.0, M['brs'], 1.2, 0.4))
        p.append(PL([(790, 168), (838, 172), (840, 296), (790, 296)], sgn, d + 0.4, M['gm'], 0.8, 0.3))             # recoil shield plate
        for (x, y) in ((640, 326), (818, 180), (818, 290), (700, 154), (802, 160)): p.append(scr(x, y, sgn, d - 1, d + 1.6, 2.2, M['brs'] if x == 640 else M['blk']))
    return J('Frame', p)

# ------------------------------------------------------------------ fluted cylinder (spins) + ejector
def build_cyl():
    zc = Z(CYV); x0, x1 = 646, 782; R = CYR
    p = [mat(bevel(plathe('SpinCyl', [(X(x0), 5.0), (X(x0), R - 2.4), (X(x0 + 8), R), (X(x1 - 14), R), (X(x1 - 14), R - 0.8), (X(x1), R - 0.8), (X(x1), 5.0)], 36, zc), 0.4, 1), M['cst'])]
    p.append(mat(bevel(plathe('crim', [(X(x1 - 13), R - 2.0), (X(x1 - 13), R + 0.6), (X(x1 - 1), R + 0.6), (X(x1 - 1), R - 2.0)], 36, zc), 0.3, 1), M['brs']))   # brass rear rim
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        fl = gbox('fl', X(x1 - 22), X(x0 + 18), -4.8, 4.8, zc + R - 2.8, zc + R + 0.6); p.append(mat(rotX(fl, a, zc), M['gm']))      # flute (dark recess)
        sw = gbox('sw', X(x1 - 30), X(x0 + 40), -1.0, 1.0, zc + R - 0.2, zc + R + 0.9)
        sw.data.transform(Matrix.Translation((X((x0 + x1) / 2), 0, zc + R)) @ Matrix.Rotation(0.42, 4, 'Z') @ Matrix.Translation((-X((x0 + x1) / 2), 0, -(zc + R))))
        p.append(mat(rotX(sw, a + math.pi / 6, zc), M['gm']))                                                             # engraved swoosh between flutes
        ch = plathe('chm', [(X(x0 - 0.5), 0), (X(x0 - 0.5), 5.2), (X(x0 + 16), 5.2), (X(x0 + 16), 0)], 12, 0)
        ch.data.transform(Matrix.Translation((0, 16.0 * math.cos(a + math.pi / 6), zc + 16.0 * math.sin(a + math.pi / 6)))); p.append(mat(ch, M['blk']))
    return J('SpinCyl', p)

def build_mag():
    p = [mat(bevel(plathe('Mag', [(X(646), 0), (X(646), 10.0), (X(640), 10.0), (X(640), 0)], 6, Z(CYV)), 0.4, 1), M['gm'])]
    p.append(mat(plathe('ax', [(X(790), 0), (X(790), 4.5), (X(632), 4.5), (X(632), 0)], 12, Z(CYV)), M['gm']))
    return J('Mag', p)

# ------------------------------------------------------------------ hammer, trigger
def build_hammer():
    p = [mat(bevel(cprism('RecoilHammer', cp([(840, 200), (848, 178), (868, 166), (894, 166), (910, 174), (904, 184), (880, 182), (862, 196), (852, 212)], 2), 5.0, 1.6), 0.3, 1), M['brs'])]
    for k in range(5): p.append(mat(bevel(cprism('hk', cp(rrect(872 + k * 7, 165, 875 + k * 7, 172, 0.5), 0.2), 5.2, 0.3), 0.1, 1), M['blk']))
    return J('RecoilHammer', p)
TRG = [(760, 324), (776, 322), (790, 348), (792, 380), (780, 394), (772, 388), (780, 366), (772, 340)]

# ------------------------------------------------------------------ scope on a rail mount
def build_optic():
    p = []; zc = Z(SZ)
    prof = [(380, 0), (380, 15.0), (384, 16.6), (444, 16.6), (452, 15.0), (478, 11.0), (560, 11.0), (566, 12.6), (606, 12.6), (606, 11.0), (712, 11.0), (712, 12.6), (760, 12.6),
            (766, 11.0), (826, 11.0), (842, 13.6), (900, 14.2), (905, 13.0), (905, 0)]
    p.append(mat(bevel(plathe('Optic', [(X(x), r) for x, r in prof], 36, zc), 0.4, 1), M['blk']))
    for x in (392, 436, 848, 892): p.append(mat(plathe('sb', [(X(x), 0), (X(x), 17.2 if x < 500 else 14.8), (X(x - 3), 17.2 if x < 500 else 14.8), (X(x - 3), 0)], 36, zc), M['gm']))   # trim bands
    p.append(mat(plathe('zm', [(X(850), 14.4), (X(850), 15.2), (X(880), 15.2), (X(880), 14.4)], 40, zc), M['rub']))                   # zoom ring
    for k in range(20):
        a = k * 2 * math.pi / 20; t = gbox('zt', X(878), X(852), -0.9, 0.9, zc + 15.0, zc + 15.9); p.append(mat(rotX(t, a, zc), M['rub']))
    # turrets: elevation (top) + windage (side), knurled caps
    p.append(mat(bevel(cyl('tb', P(664, SZ), 13.5, -13.5, 13.5, 'Y', 28), 0.5, 1), M['blk']))
    tz = cyl('tt', (X(664), 0), 7.8, zc + 11.0, zc + 24.0, 'Z', 24); p.append(mat(bevel(tz, 0.4, 1), M['blk']))
    for k in range(16):
        a = k * 2 * math.pi / 16; t = gbox('tk', X(664) + 0.9, X(664) - 0.9, 7.2, 8.4, zc + 17.0, zc + 23.6)
        t.data.transform(Matrix.Translation((X(664), 0, 0)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((-X(664), 0, 0))); p.append(mat(t, M['gm']))
    for sgn in (1, -1): p.append(mat(bevel(cyl('tw', P(664, SZ), 7.0, *yy(sgn, 12.0, 22.0), 'Y', 20), 0.4, 1), M['blk']))
    # rings + bases + rail mount
    for xr in (586, 736):
        p.append(mat(bevel(plathe('rg', [(X(xr + 14), 11.0), (X(xr + 14), 15.0), (X(xr - 14), 15.0), (X(xr - 14), 11.0)], 32, zc), 0.4, 1), M['blk']))
        p.append(mat(bevel(gbox('rb', X(xr + 12), X(xr - 12), -9.0, 9.0, zc - 11.0, Z(122)), 0.5, 1), M['blk']))
        for sgn in (1, -1): p.append(scr(xr, 104, sgn, 8.0, 10.4, 2.0, M['gm']))
    p.append(mat(bevel(gbox('mnt', X(800), X(428), -11.0, 11.0, Z(122), Z(134)), 0.6, 1), M['blk']))
    for k in range(18): p.append(mat(gbox('mt', X(440 + k * 20) - 1.4, X(440 + k * 20) + 1.4, -11.5, 11.5, Z(122), Z(126)), M['gm']))
    # flip-up caps (hinged, open), front + rear
    for (xh, sg) in ((382, -1), (902, 1)):
        hz = Z(SZ) + 15.0
        p.append(mat(bevel(cyl('ch', P(xh, SZ - 36), 2.2, -6.0, 6.0, 'Y', 10), 0.2, 1), M['gm']))
        cap = gbox('cap', X(xh + 2), X(xh - 2), -14.0, 14.0, hz - 1.0, hz + 26.0)
        cap.data.transform(Matrix.Translation((X(xh), 0, hz)) @ Matrix.Rotation(sg * 1.45, 4, 'Y') @ Matrix.Translation((-X(xh), 0, -hz))); p.append(mat(bevel(cap, 0.5, 1), M['blk']))
    GL.append(mat(plathe('OpticLens', [(X(381), 0), (X(381), 14.6), (X(384), 14.6), (X(384), 0)], 32, zc), M['lens']))
    GL.append(mat(plathe('OpticLens2', [(X(904), 0), (X(904), 12.4), (X(906), 12.4), (X(906), 0)], 32, zc), M['lens']))
    return J('Optic', p)

# ------------------------------------------------------------------ rubber finger-groove grip, brass medallion + inlay
def build_grip():
    p = []
    g = spl([(800, 300), (812, 236), (842, 212), (900, 210), (926, 236), (950, 292), (978, 360), (992, 430), (990, 478), (966, 502), (904, 506),
             (870, 498), (858, 462), (850, 438), (840, 414), (832, 394), (820, 368), (808, 340)], 3)
    p.append(mat(bevel(cprism('Grip', cp(g, 0.4), 19.0, 8.0), 0.5, 1), M['rub']))
    p.append(mat(bevel(cprism('gf', cp([(806, 300), (842, 220), (900, 214), (922, 236), (900, 250), (860, 262), (830, 310)], 2), 21.0, 6.0), 0.4, 1), M['gm']))   # steel grip frame
    p.append(mat(bevel(cprism('bp', cp([(872, 496), (966, 496), (976, 508), (880, 516)], 2), 18.0, 4.0), 0.3, 1), M['gm']))                     # butt cap
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('md', P(912, 322), 7.0, *yy(sgn, 18.6, 21.6), 'Y', 24), 0.6, 1), M['brs']))                                          # brass medallion
        p.append(mat(bevel(cyl('mdi', P(912, 322), 4.0, *yy(sgn, 21.0, 22.2), 'Y', 18), 0.3, 1), M['gm']))
        p.append(PL([(846, 268), (874, 262), (878, 270), (850, 276)], sgn, 19.6, M['brs'], 1.0, 0.3))                                                 # brass inlay
        p.append(PL([(930, 452), (956, 446), (958, 456), (932, 462)], sgn, 19.2, M['brs'], 1.0, 0.3))
        for k in range(9): p.append(PL([(872 + k * 4, 350 + k * 14), (916 + k * 6, 344 + k * 14), (918 + k * 6, 350 + k * 14), (874 + k * 4, 356 + k * 14)], sgn, 18.8, M['blk'], 0.8, 0.2))   # grip texture ribs
    for k, (x, y) in enumerate(((834, 400), (846, 430), (856, 458))): p.append(mat(bevel(cyl('fg', P(x, y), 7.0, -18.0, 18.0, 'Y', 16), 0.6, 1), M['rub']))   # finger swells
    return J('Grip', p)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Frame'] = build_frame(); O['SpinCyl'] = build_cyl(); O['Mag'] = build_mag()
    O['RecoilHammer'] = build_hammer(); O['Optic'] = build_optic(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.2, 0.8), 0.2, 1), M['brs'])
    O['GlowDisplay'] = join('GlowDisplay', GP); O['GlowLens'] = join('GlowLens', GL)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(772, 330), 'Mag': P3(700, CYV), 'SpinCyl': P3(700, CYV), 'RecoilHammer': P3(846, 206)})

run(build_all, 'nhk')
