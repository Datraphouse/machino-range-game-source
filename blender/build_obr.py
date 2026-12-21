# ONE BARREL ("One Barren") - Mythic single-shot breech revolver. Ref: "One Barrel ref.jpg" (left/right profile, top, muzzle, rear).
# Traced on refs/myth/obr_grid.png = left profile flipped (muzzle left) at 2x: 0.29 mm/px (grip 120 mm tall), bore V 140, cylinder axis V 185.
# Signature: angular crimson hex barrel shroud with engraved line work + "ONE BARREN", orange vapour-chamber vents (sides + top edges),
# stepped top strap with precision sight mounts, gunmetal frame, silver engraved cylinder showing ONE brass cartridge, rear hammer/breech actuator,
# under-rail with white slots, multi-element energy capacitor (emitter, "1/BARREN" status display, orange ring, coiled cable),
# rubberised stippled grip panels with 3 blue indicator lights.
# Modern FPS detail pass: chamfered hex shroud, sight post + notch, flutes, ejector rod, cylinder release, crane seam, slotted screws,
# rail slots, rubber stipple, finger swell, lanyard ring.  Moving parts: SpinCyl, RecoilHammer, Trigger, Mag (cartridge + ejector).
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'obr', 'assets_leg_obr', 'obr.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 12, 140, 0.29
C0 = (-0.17, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 0.8, C0[1] + dy * 0.8, C0[2] + dz * 0.8)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'RecoilHammer', 'GlowVents', 'GlowLens'], 'lower': ['SpinCyl', 'Mag', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
CYU0, CYU1, CYV, CYR = 708, 902, 185, 26.0
random.seed(6301)

def materials():
    base_materials()
    M['red'] = wornH('obr_red', '#8e1f1c', '#6e1715', metal=0.9, rough=0.26, wear='#d9a08a', edge=0.6, scratch=0.35, dirt=0.25, seed=63101)   # crimson alloy
    M['gm'] = wornH('obr_gm', '#4a4c51', '#3b3d41', metal=0.95, rough=0.32, wear='#a5a8ae', edge=0.7, scratch=0.5, dirt=0.4, seed=63102)
    M['stl'] = wornH('obr_stl', '#a3a6aa', '#8d9094', metal=1.0, rough=0.22, wear='#e0e2e6', edge=0.45, scratch=0.3, dirt=0.25, seed=63103)
    M['blk'] = wornH('obr_blk', '#1a1b1e', '#121315', metal=0.8, rough=0.42, wear='#4f5257', edge=0.55, dirt=0.35, seed=63104)
    M['rub'] = wornH('obr_rub', '#1d1e20', '#141516', metal=0.0, rough=0.82, wear='#45474b', edge=0.5, dirt=0.4, seed=63105)
    M['brs'] = wornH('obr_brs', '#b98f4c', '#94703a', metal=1.0, rough=0.25, wear='#efd497', edge=0.5, scratch=0.35, dirt=0.3, seed=63106)
    M['cu'] = wornH('obr_cu', '#9a5a3a', '#7a452c', metal=1.0, rough=0.3, wear='#e0a07a', edge=0.5, seed=63107)          # engraving inlay copper
    M['wht'] = wornH('obr_wht', '#d8d8d4', '#c0c0bc', metal=0.2, rough=0.4, wear='#ffffff', edge=0.3, seed=63108)
    energy('lens', '#ffb070', 1.4); energy('vg', '#ff8a2a', 3.6); energy('scr', '#5ad8ff', 3.0); energy('bl', '#3a8cff', 4.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['vg'], M['scr'], M['bl']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.12, 1), m)
def wire(pts, y, m, r=0.4, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.4, m=None, n=10): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 3.0, b), 'Y', n), 0.2, 1), m or M['stl'])
def slot_screw(x, y, sgn, d, r=1.8):
    return [scr(x, y, sgn, d, d + 0.8, r), mat(gbox('ss', X(x) - r * 0.85, X(x) + r * 0.85, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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

# ------------------------------------------------------------------ crimson hex shroud (upper bore box + lower red box), vents, engraving, rail
def build_barrels():
    p = []
    st = (ostep(12, 30, 80, 220, 20.0, 7, 7, 24.0, 72, 220) + ostep(30, 480, 72, 220, 24.0, 7, 7, 24.0, 72, 220)
          + ostep(480, 530, 72, 220, 24.0, 7, 7, 24.0, 62, 220) + ostep(530, 700, 62, 220, 24.0, 7, 7, 24.0, 62, 220))
    sh = oloft('Barrels', st, crown=0.84, sh=0.5)
    for k in range(3): through(sh, rrect(560, 120 + k * 32, 660, 132 + k * 32, 5), ch=0.4, hw=60)   # vapour-chamber vents (see-through)
    p.append(mat(sh, M['red']))
    for k in range(3): p.append(mat(bevel(gbox('vk', X(664), X(556), -18.0, 18.0, Z(132 + k * 32), Z(120 + k * 32)), 0.3, 1), M['blk']))     # vent baffles inside
    p.append(mat(plathe('bo', [(X(10), 0), (X(10), 7.0), (X(80), 7.0), (X(80), 0)], 18, Z(140)), M['blk']))                                 # .50 bore
    p.append(mat(bevel(plathe('cr', [(X(12), 7.0), (X(12), 10.5), (X(16), 10.5), (X(16), 7.0)], 18, Z(140)), 0.3, 1), M['stl']))             # crown ring
    for sgn in (1, -1):
        d = 24.0
        for k in range(3): GP.append(mat(gbox('vg', X(661), X(559), *yy(sgn, d - 4.0, d - 0.6), Z(129 + k * 32), Z(123 + k * 32)), M['vg']))   # orange glow behind the vents
        GP.append(mat(bevel(gbox('vg2', X(668), X(612), *yy(sgn, d - 1.0, d + 0.3), Z(236), Z(232)), 0.2, 1), M['vg']) if False else None)
        p.append(text_plate('ONE BARREN', 120, 186, 14, sgn, d + 0.1, M['wht'], 0.12))
        # engraved line work (copper inlay): long rails + X diamonds
        p.append(wire([(30, 96), (480, 96), (530, 88), (700, 88)], sgn * (d - 3.6), M['cu'], 0.6))
        p.append(wire([(30, 160), (540, 160)], sgn * (d - 0.4), M['cu'], 0.45))
        for k in range(5):
            u = 60 + k * 90
            p.append(wire([(u, 100), (u + 60, 152)], sgn * (d - 0.3), M['cu'], 0.35)); p.append(wire([(u, 152), (u + 60, 100)], sgn * (d - 0.3), M['cu'], 0.35))
        p.append(PL([(36, 196), (520, 196), (540, 212), (36, 212)], sgn, d, M['red'], 0.8, 0.3))                                         # lower side plate
        for (u, v) in ((470, 176), (690, 100), (690, 200)): p += slot_screw(u, v, sgn, d)
    # top-edge vent lights (top-down view) + front sight post + mounts on the top strap
    for sgn in (1, -1):
        for k in range(2): GP.append(mat(bevel(gbox('tv', X(650 - k * 70), X(590 - k * 70), *sorted((sgn * 14.0, sgn * 19.0)), Z(63), Z(60)), 0.3, 1), M['vg']))
    p.append(mat(bevel(cprism('fsp', cp([(28, 72), (34, 54), (54, 54), (60, 72)], 2), 2.2, 0.6), 0.2, 1), M['blk']))
    p.append(mat(bevel(gbox('fsb', X(64), X(22), -6.0, 6.0, Z(74), Z(70)), 0.3, 1), M['gm']))
    # under-rail with white slots
    ur = cprism('ur', cp([(60, 220), (700, 220), (700, 282), (80, 282), (60, 262)], 5), 17.0, 4.0)
    p.append(mat(bevel(ur, 0.4, 1), M['gm']))
    for (u0, u1) in ((140, 268), (360, 438), (540, 618)):
        for sgn in (1, -1): p.append(PL(rrect(u0, 236, u1, 246, 4), sgn, 17.0, M['wht'], 0.6, 0.2))
    for k in range(10): p.append(mat(bevel(gbox('rt', X(100 + k * 20) - 2.0, X(100 + k * 20) + 2.0, -12.0, 12.0, Z(286), Z(280)), 0.3, 1), M['blk']))   # picatinny teeth under
    return J('Barrels', p)

# ------------------------------------------------------------------ frame: top strap, cylinder window, crane, trigger guard, capacitor module
def build_frame():
    p = []
    st = (ostep(520, 700, 52, 96, 18.0, 5, 4, 18.0, 52, 96) + ostep(700, 920, 52, 96, 18.0, 5, 4, 18.0, 52, 96))
    p.append(mat(oloft('Frame', st, crown=0.85, sh=0.5), M['gm']))                                                                      # top strap
    fr = cprism('fr', cp([(680, 92), (708, 92), (708, 280), (902, 280), (902, 92), (930, 96), (960, 150), (960, 260), (930, 310), (640, 310), (640, 220), (680, 220)], 5), 19.0, 5.0)
    p.append(mat(bevel(fr, 0.4, 1), M['gm']))
    tgp = [(714, 300), (744, 372), (800, 436), (866, 452), (900, 428), (906, 360), (904, 300)]
    for k in range(len(tgp) - 1):                                                                                                       # trigger guard bow (flat chamfered strip)
        (u0, v0), (u1, v1) = tgp[k], tgp[k + 1]; L = math.hypot(u1 - u0, v1 - v0); nu, nv = -(v1 - v0) / L * 9, (u1 - u0) / L * 9
        p.append(mat(bevel(cprism('tg', cp([(u0 - nu * 0.5, v0 - nv * 0.5), (u1 - nu * 0.5, v1 - nv * 0.5), (u1 + nu * 0.5, v1 + nv * 0.5), (u0 + nu * 0.5, v0 + nv * 0.5)], 0.6), 4.5, 1.2), 0.3, 1), M['gm']))
        p.append(mat(bevel(cyl('tgj', P(u1, v1), 4.6 * MMPX / 0.29 * 0.29 * 3.6 / 3.6 * 1.0 if False else 1.3, -4.5, 4.5, 'Y', 10), 0.2, 1), M['gm']) if False else None)
    # precision sight mounts + rear notch on the top strap
    p.append(mat(bevel(cprism('rs', cp([(860, 54), (868, 38), (900, 38), (906, 54)], 2), 7.0, 1.6), 0.25, 1), M['blk']))
    p.append(mat(gbox('rn', X(888), X(876), -1.6, 1.6, Z(46), Z(37)), M['red']))
    for k in range(4): p.append(mat(bevel(gbox('sm', X(560 + k * 70) - 8, X(560 + k * 70) + 8, -12.0, 12.0, Z(54), Z(48)), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        d = 19.0
        p.append(wire([(708, 92), (708, 280), (902, 280), (902, 92)], sgn * (d + 0.2), M['stl'], 0.5))                                    # crane seam
        p.append(PL([(912, 110), (952, 150), (952, 250), (912, 250)], sgn, d, M['gm'], 1.0, 0.3))                                      # side plate
        p += slot_screw(930, 170, sgn, d + 1.0); p += slot_screw(930, 230, sgn, d + 1.0); p += slot_screw(660, 290, sgn, d)
        p.append(mat(bevel(cyl('crl', P(930, 140), 4.0, *yy(sgn, d, d + 3.0), 'Y', 12), 0.3, 1), M['stl']) if sgn > 0 else None)         # cylinder release
        p.append(wire([(916, 120), (940, 112), (952, 128)], sgn * (d + 0.5), M['cu'], 0.4))                                              # engraving flourish
    # ejector rod housing under the cylinder
    p.append(mat(bevel(plathe('ejh', [(X(700), 0), (X(700), 5.0), (X(708), 5.5), (X(708), 0)], 12, Z(262)), 0.2, 1), M['stl']))
    # multi-element energy capacitor: emitter + body + display + orange ring + coiled cable to the frame
    zc = Z(340)
    p.append(mat(bevel(plathe('em', [(X(330), 0), (X(330), 9.0), (X(334), 11.5), (X(382), 11.5), (X(382), 0)], 24, zc), 0.4, 1), M['blk']))
    for k in range(6): p.append(mat(plathe('emr', [(X(338 + k * 7), 11.0), (X(338 + k * 7), 12.4), (X(342 + k * 7), 12.4), (X(342 + k * 7), 11.0)], 24, zc), M['gm']))   # grip rings
    GL.append(mat(plathe('lens', [(X(328), 0), (X(328), 8.0), (X(331), 8.0), (X(331), 0)], 20, zc), M['lens']))
    cb = cprism('cb', cp([(382, 302), (612, 302), (612, 380), (382, 380)], 5), 13.0, 3.5)
    p.append(mat(bevel(cb, 0.4, 1), M['gm']))
    for sgn in (1, -1):
        p.append(PL(rrect(432, 312, 522, 352, 4), sgn, 13.0, M['blk'], 0.8, 0.3))
        GP.append(PL(rrect(438, 318, 516, 346, 3), sgn, 13.6, M['scr'], 0.4, 0.1))                                                       # status display
        p.append(text_plate('1/BARREN', 478, 332, 9, sgn, 14.1, M['blk'], 0.1))
        for k in range(4): p.append(PL(rrect(392 + k * 9, 316, 397 + k * 9, 366, 2), sgn, 13.0, M['rub'], 1.0, 0.3))                  # rubberised pads
        for (u, v) in ((560, 310), (600, 372)): p += slot_screw(u, v, sgn, 13.0, 1.4)
    GP.append(mat(plathe('cring', [(X(524), 0), (X(524), 13.0), (X(540), 13.0), (X(540), 0)], 24, zc), M['vg']))                        # orange capacitor ring
    p.append(mat(bevel(gbox('cm', X(560), X(470), -6.0, 6.0, Z(302), Z(282)), 0.4, 1), M['gm']))                                        # rail clamp
    cab = []
    for k in range(40):
        t = k / 39; u = 612 + 100 * t; v = 350 + 40 * math.sin(math.pi * t * 0.6) - 30 * t
        cab.append(Vector((X(u) + 0.0, -9.0 + 2.2 * math.sin(t * 40), Z(v) + 2.2 * math.cos(t * 40))))
    p.append(mat(tube_path('cab', cab, 1.6, M['blk'], 6), M['blk']))
    return J('Frame', p)

# ------------------------------------------------------------------ cylinder (fluted, engraved) + single brass cartridge (Mag)
def build_cyl():
    p = []; zc = Z(CYV)
    p.append(mat(bevel(plathe('SpinCyl', [(X(CYU0), 6.0), (X(CYU0), CYR - 3), (X(CYU0 + 8), CYR), (X(CYU1 - 8), CYR), (X(CYU1), CYR - 3), (X(CYU1), 6.0)], 36, zc), 0.4, 1), M['stl']))
    for k in range(6):
        a = 2 * math.pi * k / 6 + math.pi / 6
        f = gbox('fl', X(CYU1 - 24), X(CYU0 + 24), -3.2, 3.2, zc + CYR - 3.2, zc + CYR + 2); p.append(rotX(mat(bevel(f, 1.0, 1), M['blk']), a, zc))   # flutes
        c = plathe('ch', [(X(CYU0 - 0.5), 0), (X(CYU0 - 0.5), 6.6), (X(CYU0 + 30), 6.6), (X(CYU0 + 30), 0)], 14, zc + 15.6 * math.cos(a), 15.6 * math.sin(a)) if k else None
        if c: p.append(mat(c, M['blk']))                                                                                                     # chamber mouths
    for sgn in (1, -1):                                                                                                                      # engraved cartouche
        p.append(wire([(760, 140), (850, 140), (870, 185), (850, 230), (760, 230), (740, 185), (760, 140)], sgn * (CYR + 0.1), M['cu'], 0.4))
    p.append(mat(bevel(plathe('cr', [(X(CYU1), 5.0), (X(CYU1), CYR - 1.5), (X(CYU1 + 4), CYR - 1.5), (X(CYU1 + 4), 5.0)], 36, zc), 0.3, 1), M['brs']))   # brass rear rim
    return J('SpinCyl', p)

def build_mag():                                                    # the ONE cartridge in the top chamber, visible through the window + ejector star
    p = []; zc = Z(140)
    p.append(mat(bevel(plathe('Mag', [(X(722), 0), (X(722), 3.0), (X(740), 6.0), (X(760), 7.2), (X(760), 0)], 18, zc), 0.3, 1), M['cu']))          # bullet
    p.append(mat(bevel(plathe('cs', [(X(760), 0), (X(760), 7.6), (X(900), 7.6), (X(904), 8.6), (X(908), 8.6), (X(908), 0)], 18, zc), 0.3, 1), M['brs']))
    p.append(mat(bevel(plathe('ej', [(X(904), 2.0), (X(904), 12.0), (X(908), 12.0), (X(908), 2.0)], 6, Z(CYV)), 0.3, 1), M['stl']))                # ejector star
    p.append(mat(bevel(plathe('er', [(X(640), 0), (X(640), 3.0), (X(708), 3.0), (X(708), 0)], 10, Z(262)), 0.2, 1), M['stl']))                     # ejector rod
    p.append(mat(bevel(plathe('erk', [(X(632), 0), (X(632), 4.4), (X(642), 4.4), (X(642), 0)], 12, Z(262)), 0.3, 1), M['stl']))
    return J('Mag', p)

def build_hammer():
    p = [mat(bevel(cprism('RecoilHammer', cp([(960, 170), (988, 136), (1016, 84), (1040, 80), (1046, 96), (1024, 148), (1004, 176)], 2), 5.0, 1.4), 0.3, 1), M['gm'])]
    for k in range(4): p.append(mat(gbox('hk', X(1042 - k * 5) - 1, X(1042 - k * 5) + 1, -5.4, 5.4, Z(86 + k * 4), Z(92 + k * 4)), M['blk']))  # spur checkering
    return J('RecoilHammer', p)

GRIP = [(902, 306), (906, 240), (960, 182), (1060, 170), (1110, 186), (1100, 214), (1082, 226), (1120, 300), (1170, 400), (1214, 520),
        (1224, 608), (1200, 648), (1082, 650), (1052, 602), (1022, 522), (972, 452), (934, 404), (908, 340)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(spl(GRIP, 3), 0.3), 16.0, 6.0), 0.4, 1), M['gm'])]
    for sgn in (1, -1):
        p.append(PL([(958, 250), (1060, 236), (1120, 330), (1178, 470), (1196, 590), (1100, 620), (1062, 560), (1010, 440), (966, 380)], sgn, 16.2, M['rub'], 1.6, 0.6))   # rubber panel
        pan = [(958, 250), (1060, 236), (1120, 330), (1178, 470), (1196, 590), (1100, 620), (1062, 560), (1010, 440), (966, 380)]
        def inside(u, v):
            c = False
            for i in range(len(pan)):
                (x1, y1), (x2, y2) = pan[i], pan[i - 1]
                if (y1 > v) != (y2 > v) and u < (x2 - x1) * (v - y1) / (y2 - y1) + x1: c = not c
            return c
        for r in range(12):
            for c in range(8):
                u = 960 + c * 30 + r * 12 + (15 if r % 2 else 0); v = 262 + r * 30
                if inside(u, v) and inside(u + 8, v + 8) and inside(u - 8, v - 8) and not (1050 < u < 1100 and 470 < v < 560): p.append(mat(bevel(cyl('st', P(u, v), 2.2, *yy(sgn, 17.2, 18.6), 'Y', 6), 0.3, 1), M['rub']))          # stipple diamonds
        for k in range(3): GP.append(mat(cyl('gl', P(1072 + k * 6, 486 + k * 26), 2.4, *yy(sgn, 17.0, 18.8), 'Y', 10), M['bl']))       # blue indicator lights
        p.append(mat(bevel(cyl('med', P(1130, 506), 7.0, *yy(sgn, 17.0, 18.8), 'Y', 16), 0.4, 1), M['gm']))                           # grip screw medallion
        p += slot_screw(1046, 270, sgn, 17.6, 2.4)
    p.append(mat(bevel(cprism('fsw', cp([(908, 340), (930, 330), (944, 380), (926, 400)], 2), 16.4, 4.0), 0.3, 1), M['rub']))              # finger swell
    p.append(mat(bevel(plathe('lr', [(X(1150), 0), (X(1150), 5.0), (X(1160), 5.0), (X(1160), 0)], 12, Z(654)), 0.3, 1), M['stl']))          # lanyard ring
    return J('Grip', p)

TRG = [(850, 300), (878, 300), (874, 360), (858, 410), (842, 420), (840, 404), (856, 366)]
def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Frame'] = build_frame(); O['SpinCyl'] = build_cyl(); O['Mag'] = build_mag()
    O['RecoilHammer'] = build_hammer(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    O['GlowVents'] = join('GlowVents', GP); O['GlowLens'] = join('GlowLens', GL)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(862, 320), 'Mag': P3(800, CYV), 'SpinCyl': P3(800, CYV), 'RecoilHammer': P3(980, 170)})

run(build_all, 'obr')
