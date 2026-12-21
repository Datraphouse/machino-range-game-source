# GENEROUS DONATOR - violet & gold void hand cannon (revolver).
# Part research (revolver anatomy): frame is the base everything bolts to; the TOP STRAP bridges over the cylinder window and joins
# the barrel; the cylinder turns on a centre pin carried by the CRANE (yoke) under its front; the EJECTOR ROD runs forward from the
# cylinder under the barrel; the hammer pivots in the rear of the frame; grip panels screw to the grip frame; an optic sits on a
# mount plate screwed to the top strap. Every part below is built to touch its parent at one of those joints (conn_check = 0 floats).
# Identity: violet upper barrel slab with twin long slots, gunmetal lower shroud with a holed window and two glowing violet rings,
# twin muzzle bores, frame with gold filigree plate + grille slot, clear cylinder with glowing violet rounds, knurled ejector-rod head,
# hammer, open trigger guard, violet grip panel with knurling + glow slot + LED, gold-engraved grip cap, teal red-dot on a clamp mount.
# Ref: Legendary Grade/Generous Donator.jpg (3/4, levelled shear 0.047, crop 0,30). 1340 px ~ 400 mm -> 0.30 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'gdn', 'assets_leg_gdn', 'gdn.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 40, 290, 0.30
C0 = (-0.19, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.05, 0.0), C0), 'hero': (rel(0.6, 0.75, 0.25), C0),
         'q_front_hi': (rel(0.6, 0.5, 0.42), C0), 'q_rear_hi': (rel(-0.6, 0.5, 0.42), C0),
         'q_front_low': (rel(0.6, -0.55, -0.22), C0), 'q_rear_right': (rel(-0.6, -0.6, 0.22), C0),
         'front': (rel(1.05, 0.0, 0.0), C0), 'rear': (rel(-1.05, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.05), C0), 'under': (rel(0.0, 0.001, -1.05), C0)}
GROUPS = {'upper': ['Barrel', 'Shroud', 'Optic'], 'lower': ['Frame', 'Grip', 'Trigger', 'Hammer'], 'attach': ['Cylinder']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('gdn', body='#4a3a7a', dark='#2a2c32', trim='#c8a050', seed=10020, rough=0.2)
    M['vio'] = wornH('gdn_vio', '#4e3c86', '#3e2f6e', metal=0.9, rough=0.2, wear='#a898d8', wear_rough=0.12, edge=1.2, patch=0.4, scratch=0.6, dirt=0.3, seed=10021)
    M['gm'] = wornH('gdn_gm', '#3a3c44', '#33353c', metal=1.0, rough=0.16, wear='#a4a6ae', wear_rough=0.1, edge=0.8, patch=0.25, scratch=0.3, dirt=0.15, seed=10022)
    M['gold'] = wornH('gdn_gold', '#c8a050', '#a8843a', metal=1.0, rough=0.18, wear='#f0dca0', edge=0.8, seed=10023)
    M['dk'] = wornH('gdn_dk', '#22242a', '#1a1c20', metal=0.9, rough=0.35, wear='#80828a', edge=1.0, seed=10024)
    M['clr'] = wornH('gdn_clr', '#8a7ac8', '#7464b0', metal=0.1, rough=0.04, wear='#d0c8f0', edge=0.3, patch=0.1, scratch=0.2, dirt=0.1, seed=10025)
    energy('void', '#a040ff', 7.0)
    energy('teal', '#30e0d0', 3.5)

GLOW = []
ZB = Z(290)
def build_barrel():
    b = cprism('Barrel', cp([(40, 150), (650, 158), (700, 185), (705, 300), (40, 300)], 6), 15.0, 7.0)
    for sgn in (1, -1):
        pocket(b, rrect(170, 205, 490, 240, 16), 15.0, depth=3.0, sides=(sgn,), ch=0.4)
        pocket(b, rrect(505, 205, 655, 240, 16), 15.0, depth=3.0, sides=(sgn,), ch=0.4)
        dseams(b, [[(60, 262), (690, 265)], [(265, 160), (265, 190)]], sgn, 15.0, w=0.7, d=0.5)
    parts = [mat(bevel(b, 0.4, 1), M['vio'])]
    for sgn in (1, -1):
        for (a, c) in ((180, 480), (515, 645)):                                    # rods lying in the slot pockets, touching the floor
            parts.append(mat(rod(Vector((X(a), sgn * 12.5, Z(222))), Vector((X(c), sgn * 12.5, Z(222))), 3.4, M['gm'], 12), M['gm']))
        parts.append(mat(cyl('bolt', P(98, 188), 7.0, *yy(sgn, 14.0, 16.5), 'Y', 18), M['gm']))
        parts.append(mat(cyl('bolti', P(98, 188), 4.0, *yy(sgn, 16.3, 17.0), 'Y', 18), M['dk']))
    parts.append(mat(plathe('mz', [(X(22), 0), (X(22), 6.5), (X(44), 6.5), (X(44), 0)], 16, Z(215)), M['gm']))
    parts.append(mat(plathe('mzi', [(X(18), 0), (X(18), 3.5), (X(24), 3.5), (X(24), 0)], 12, Z(215)), M['dk']))
    return join('Barrel', parts)
def build_shroud():
    s = cprism('Shroud', cp([(40, 298), (700, 298), (722, 330), (705, 440), (265, 452), (60, 442), (40, 410)], 6), 18.0, 7.0)
    sd = cprism('sd', cp([(270, 300), (560, 300), (560, 402), (270, 402)], 10), 20.0, 4.0)
    for k in range(2):
        for j in range(8 - k):
            through(sd, rrect(310 + j * 30 + k * 15 - 7, 330 + k * 30, 310 + j * 30 + k * 15 + 7, 346 + k * 30, 6.5), ch=0.4, hw=30)
    for sgn in (1, -1):
        for cx in (205, 615):
            pocket(s, rrect(cx - 38, 307, cx + 38, 383, 36), 18.0, depth=4.0, sides=(sgn,), ch=0.5)
        dseams(s, [[(300, 418), (560, 418)], [(590, 418), (640, 418)]], sgn, 18.0, w=0.8, d=0.6)
    parts = [mat(bevel(s, 0.4, 1), M['gm']), mat(bevel(sd, 0.4, 1), M['vio'])]
    GLOW.append(mat(plathe('core', [(X(300), 0), (X(300), 7.0), (X(560), 7.0), (X(560), 0)], 12, Z(350)), M['void']))
    for sgn in (1, -1):
        for cx in (205, 615):
            ring = cyl('ring', P(cx, 345), 10.5, *yy(sgn, 13.5, 18.8), 'Y', 28)
            cut(ring, cyl('c', P(cx, 345), 7.0, -30, 30, 'Y', 24))
            parts.append(mat(bevel(ring, 0.3, 1), M['gm']))
            GLOW.append(mat(cyl('vglow', P(cx, 345), 7.2, *yy(sgn, 13.5, 16.8), 'Y', 24), M['void']))
            for dx in (-50, 50):
                parts.append(dscrew((cx + dx, 345), sgn, 18.0, 1.5, M['dk'], 0.6))
        parts += drivets(80, 250, 20, 425, sgn, 18.0, 0.9, M['dk'])
    parts.append(mat(plathe('mzl', [(X(22), 0), (X(22), 9.0), (X(44), 9.0), (X(44), 0)], 16, Z(372)), M['gm']))
    parts.append(mat(plathe('mzli', [(X(18), 0), (X(18), 5.0), (X(24), 5.0), (X(24), 0)], 12, Z(372)), M['dk']))
    return join('Shroud', parts)
FRAME = [(640, 158), (1130, 140), (1138, 190), (1200, 212), (1212, 300), (1150, 330), (1130, 400), (1100, 455), (905, 455),
         (870, 520), (790, 528), (720, 515), (700, 440), (722, 330), (705, 185)]
def build_frame():
    f = cprism('Frame', cp(FRAME, 6), 19.0, 8.0)
    through(f, rrect(905, 198, 1112, 385, 22), ch=0.6, hw=40)                     # cylinder window under the top strap
    for sgn in (1, -1):
        pocket(f, rrect(790, 205, 875, 232, 12), 19.0, depth=4.0, sides=(sgn,), ch=0.4)
        dseams(f, [[(720, 400), (900, 400)], [(905, 455), (1100, 455)], [(1130, 160), (1130, 330)]], sgn, 19.0, w=0.8, d=0.6)
    parts = [mat(bevel(f, 0.4, 1), M['gm'])]
    for sgn in (1, -1):
        pl = cprism('fp', cp([(705, 190), (900, 178), (900, 385), (830, 390), (720, 330)], 6), 1.0, 0.4, sgn * 19.5)
        parts.append(mat(bevel(pl, 0.2, 1), M['vio']))
        fil = [[(715, 200), (895, 188)], [(895, 188), (895, 380)], [(720, 320), (830, 385), (895, 380)], [(740, 250), (790, 300), (845, 255)],
               [(790, 300), (800, 360)], [(845, 255), (870, 320)], [(760, 215), (790, 250)]]
        for ln in fil:
            parts.append(mat(tube_path('fl', [Vector((X(x), sgn * 20.6, Z(y))) for x, y in ln], 0.55, M['gold'], 6), M['gold']))
        parts.append(mat(cyl('med', P(800, 265), 9.0, *yy(sgn, 20.0, 21.6), 'Y', 24), M['gold']))
        parts.append(mat(cyl('medi', P(800, 265), 6.0, *yy(sgn, 21.4, 22.0), 'Y', 24), M['vio']))
        for k in range(5): parts.append(mat(gbox('gr', X(800 + k * 15 + 8), X(800 + k * 15), *yy(sgn, 14.5, 17.0), Z(228), Z(209)), M['dk']))
        parts += dscrews([(735, 470), (860, 500), (1120, 200), (1190, 290), (930, 425)], sgn, 19.0, 1.7, M['gold'], 0.7)
        parts += dstamp(['VOIDFALL FOUNDRY'], 815, 425, sgn, 19.0, 50.0, M['gold'])
        parts += dstamp(['CALIBER VOID-CORE 7.5mm', 'SER GD-0451'], 805, 470, sgn, 19.0, 40.0, M['gold'])
        parts.append(dlever([(1000, 395), (1040, 392), (1040, 405), (1000, 408)], sgn, 19.0, M['dk']))
    gd = cprism('gd', cp([(905, 452), (1105, 452), (1100, 535), (1000, 548), (905, 525)], 8), 6.0, 2.5)
    through(gd, rrect(930, 462, 1078, 528, 18), ch=0.5, hw=10)
    parts.append(mat(bevel(gd, 0.3, 1), M['gm']))
    parts.append(drail(950, 1100, 140, 7.0, M['dk'], pitch_px=20, h=3.0))
    return join('Frame', parts)
CYZ = Z(290)
def build_cylinder():
    parts = [mat(plathe('Cylinder', [(X(912), 3.5), (X(912), 26.0), (X(918), 28.0), (X(930), 28.0), (X(930), 3.5)], 30, CYZ), M['gm'])]
    parts.append(mat(plathe('cyr', [(X(1090), 3.5), (X(1090), 28.0), (X(1102), 28.0), (X(1108), 26.0), (X(1108), 3.5)], 30, CYZ), M['gm']))
    for k in range(6):                                                              # flute bars between the chambers tie the end caps together
        t = k * pi / 3
        parts.append(mat(rod(Vector((X(928), 25.0 * cos(t), CYZ + 25.0 * sin(t))), Vector((X(1092), 25.0 * cos(t), CYZ + 25.0 * sin(t))), 3.0, M['vio'], 8), M['vio']))
    parts.append(mat(plathe('pin', [(X(895), 0), (X(895), 4.0), (X(1118), 4.0), (X(1118), 0)], 14, CYZ), M['gm']))   # centre pin through both window walls
    for k in range(6):
        t = k * pi / 3 + pi / 6
        y, z = 16.0 * cos(t), CYZ + 16.0 * sin(t)
        GLOW.append(mat(plathe('rnd', [(X(920), 0), (X(920), 5.5), (X(1100), 5.5), (X(1100), 0)], 12, z, y), M['void']))
        parts.append(mat(plathe('ch', [(X(908), 0), (X(908), 6.5), (X(914), 6.5), (X(914), 0)], 12, z, y), M['dk']))
    parts.append(mat(plathe('erod', [(X(780), 0), (X(780), 4.0), (X(912), 4.0), (X(912), 0)], 12, Z(365)), M['gm']))  # ejector rod
    parts.append(mat(plathe('ehead', [(X(835), 0), (X(835), 7.5), (X(900), 7.5), (X(900), 0)], 16, Z(365)), M['gm']))
    for k in range(8): parts.append(mat(plathe('eh', [(X(840 + k * 8), 0), (X(840 + k * 8), 8.3), (X(844 + k * 8), 8.3), (X(844 + k * 8), 0)], 16, Z(365)), M['dk']))
    return join('Cylinder', parts)
def build_hammer():
    h = cprism('Hammer', cp([(1120, 165), (1165, 150), (1200, 180), (1205, 210), (1150, 215), (1125, 200)], 4), 5.0, 1.6)
    parts = [mat(bevel(h, 0.3, 1), M['gm'])]
    for sgn in (1, -1): parts.append(dknurl(1165, 1198, 160, 190, sgn, 5.0, 6, M['dk']))
    return join('Hammer', parts)
GRIP = [(1150, 300), (1272, 296), (1300, 400), (1345, 600), (1335, 700), (1215, 712), (1140, 560), (1130, 400)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 16.0, 8.0)
    parts = [mat(bevel(g, 0.4, 1), M['gm'])]
    for sgn in (1, -1):
        pn = cprism('pn', cp([(1185, 430), (1290, 400), (1330, 620), (1325, 670), (1255, 660), (1180, 540)], 10), 1.4, 0.6, sgn * 16.4)
        parts.append(mat(bevel(pn, 0.3, 1), M['vio']))
        parts.append(dknurl(1150, 1230, 530, 690, sgn, 16.0, 12, M['dk'], vertical=False))
        GLOW.append(mat(gbox('gs', X(1292), X(1265), *yy(sgn, 15.0, 18.4), Z(612), Z(500)), M['void']))
        GLOW.append(dled((1240, 462), sgn, 17.4, 4.0, M['void']))
        cap = cprism('gc', cp([(1150, 302), (1270, 298), (1285, 360), (1215, 440), (1150, 420)], 6), 1.2, 0.5, sgn * 16.4)
        parts.append(mat(bevel(cap, 0.2, 1), M['gm']))
        for ln in ([(1160, 310), (1265, 305), (1275, 355), (1210, 432), (1160, 415), (1160, 310)], [(1180, 330), (1230, 380), (1260, 320)]):
            parts.append(mat(tube_path('gf', [Vector((X(x), sgn * 17.8, Z(y))) for x, y in ln], 0.6, M['gold'], 6), M['gold']))
        parts += dscrews([(1300, 640), (1200, 480)], sgn, 17.6, 1.6, M['gold'], 0.6)
    parts.append(plate([(1210, 690), (1340, 680), (1340, 712), (1215, 718)], 17.0, 4.0, 'dk'))
    return join('Grip', parts)
def build_optic():
    m = cprism('Optic', cp([(915, 132), (1100, 128), (1100, 146), (915, 150)], 3), 9.0, 2.5)
    parts = [mat(bevel(m, 0.3, 1), M['gm'])]
    body = cprism('ob', cp([(875, 62), (985, 58), (1000, 100), (1000, 135), (880, 135)], 8), 12.0, 4.0)
    through(body, rrect(890, 72, 925, 125, 6), ch=0.4, hw=20)
    parts.append(mat(bevel(body, 0.3, 1), M['gm']))
    parts.append(mat(gbox('glass', X(926), X(888), -1.5, 1.5, Z(127), Z(70)), M['teal']))
    cl = cprism('clamp', cp([(1000, 100), (1095, 108), (1098, 132), (1000, 135)], 4), 10.0, 2.5)
    parts.append(mat(bevel(cl, 0.3, 1), M['gm']))
    for sgn in (1, -1):
        parts += dscrews([(930, 141), (1085, 138)], sgn, 9.0, 1.4, M['gold'], 0.5)
        parts.append(mat(cyl('knob', P(1040, 118), 5.0, *yy(sgn, 9.5, 13.0), 'Y', 14), M['dk']))
    return join('Optic', parts)
TRG = [(1030, 455), (1050, 455), (1072, 515), (1055, 520)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shroud'] = build_shroud(); O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder()
    O['Hammer'] = build_hammer(); O['Grip'] = build_grip(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gm'])
    O['GlowVoid'] = join('GlowVoid', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'HandCannon', par, {'Trigger': P3(1035, 455), 'Cylinder': P3(1010, 290), 'Hammer': P3(1140, 200)})

run(build_all, 'gdn')
