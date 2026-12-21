# GIGANTIC IRON - long blued-steel hand cannon (revolver) with copper scrollwork.
# Part research (revolver anatomy): frame is the base; the TOP STRAP bridges the cylinder window into the barrel; the cylinder turns on a
# centre pin carried by the CRANE under its front (here a copper crane block); the hammer spur pivots at the frame rear; grip panels and
# the butt cap screw to the grip frame; the optic sits on a mount plate screwed to the top strap. Every part touches its parent at one of
# those joints (conn_check = 0 floats).
# Identity: full-length slab barrel/shroud with two top slots, a segmented cyan chevron light strip, a proud side panel with copper
# scroll borders, a copper muzzle ring; frame with a copper L-plate + gear-and-wings emblem; fluted cylinder with copper bands, a copper
# gear on its rear face and a cyan ring; copper crane block; curved hammer spur; copper trigger; carbon grip panel with a polished
# medallion; flared butt cap with copper trim; teal red-dot with a hood.
# Ref: Legendary Grade/Gigantic Iron.jpg (near side, levelled shear 0.0375). 1340 px ~ 430 mm -> 0.32 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'gti', 'assets_leg_gti', 'gti.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 30, 285, 0.32
C0 = (-0.21, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.1, 0.0), C0), 'hero': (rel(0.62, 0.78, 0.26), C0),
         'q_front_hi': (rel(0.62, 0.52, 0.44), C0), 'q_rear_hi': (rel(-0.62, 0.52, 0.44), C0),
         'q_front_low': (rel(0.62, -0.57, -0.23), C0), 'q_rear_right': (rel(-0.62, -0.62, 0.23), C0),
         'front': (rel(1.1, 0.0, 0.0), C0), 'rear': (rel(-1.1, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.1), C0), 'under': (rel(0.0, 0.001, -1.1), C0)}
GROUPS = {'upper': ['Barrel', 'Optic'], 'lower': ['Frame', 'Grip', 'Trigger', 'Hammer'], 'attach': ['Cylinder']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('gti', body='#4a5a6e', dark='#22262c', trim='#b88a5a', seed=10030, rough=0.2)
    M['blu'] = wornH('gti_blu', '#4a5a6e', '#3e4c5e', metal=1.0, rough=0.2, wear='#a8b8c8', wear_rough=0.12, edge=0.8, patch=0.2, scratch=0.25, dirt=0.12, seed=10031)
    M['cu'] = wornH('gti_cu', '#b88a5a', '#9a7048', metal=1.0, rough=0.2, wear='#f0c8a0', wear_rough=0.12, edge=0.9, patch=0.3, seed=10032)
    M['dk'] = wornH('gti_dk', '#22262c', '#1a1d22', metal=0.9, rough=0.3, wear='#7a8088', edge=1.0, seed=10033)
    M['sil'] = wornH('gti_sil', '#b8bcc4', '#a4a8b0', metal=1.0, rough=0.12, wear='#e8eaee', edge=0.6, seed=10034)
    M['carb'] = wornH('gti_carb', '#1a1c20', '#26282c', metal=0.3, rough=0.35, wear='#4a4e52', wear_metal=0.0, edge=0.6, patch=0.2, scratch=0.3, dirt=0.2, seed=10035)
    energy('cyan', '#30f0e0', 6.0)

GLOW = []
def scroll(pts, sgn, y, m, r=0.55): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
def build_barrel():
    b = cprism('Barrel', cp([(38, 155), (790, 153), (830, 142), (870, 140), (870, 412), (42, 402), (30, 380)], 6), 17.0, 8.0)
    through(b, rrect(228, 176, 550, 190, 7), ch=0.4, hw=30)
    through(b, rrect(568, 176, 740, 190, 7), ch=0.4, hw=30)
    for sgn in (1, -1):
        pocket(b, rrect(128, 220, 722, 244, 6), 17.0, depth=3.5, sides=(sgn,), ch=0.4)
        pocket(b, rrect(638, 312, 678, 346, 5), 17.0, depth=2.0, sides=(sgn,), ch=0.3)
        pocket(b, rrect(60, 267, 102, 283, 3), 17.0, depth=2.0, sides=(sgn,), ch=0.3)
        dseams(b, [[(40, 205), (790, 205)], [(40, 262), (700, 262)]], sgn, 17.0, w=0.7, d=0.5)
    parts = [mat(bevel(b, 0.4, 1), M['blu'])]
    for sgn in (1, -1):
        for k in range(14):                                                        # chevron light cells sitting on the strip floor
            x = 140 + k * 41
            pts = [(x, 226), (x + 30, 226), (x + 36, 238), (x + 6, 238)] if k < 12 else [(x + 14, 226), (x + 34, 226), (x + 24, 240)]
            GLOW.append(mat(_flat_prism('chev', PP(pts), 'Y', *yy(sgn, 13.2, 15.6)), M['cyan']))
        pn = cprism('pn', cp([(140, 272), (578, 272), (578, 410), (140, 404)], 10), 1.2, 0.5, sgn * 17.4)
        parts.append(mat(bevel(pn, 0.2, 1), M['blu']))
        parts.append(scroll([(150, 282), (568, 282), (568, 400), (150, 396), (150, 282)], sgn, 18.7, M['cu'], 0.7))
        for (cx, cy, dx, dy) in ((160, 292, 1, 1), (558, 292, -1, 1), (160, 386, 1, -1), (558, 386, -1, -1)):
            parts.append(scroll([(cx, cy), (cx + dx * 18, cy + dy * 4), (cx + dx * 30, cy + dy * 14), (cx + dx * 22, cy + dy * 24), (cx + dx * 8, cy + dy * 20)], sgn, 18.7, M['cu'], 0.5))
        parts += dscrews([(85, 180), (185, 180), (775, 228)], sgn, 17.0, 2.2, M['cu'], 0.8)
    parts.append(mat(plathe('mzr', [(X(22), 9.0), (X(22), 13.5), (X(40), 13.5), (X(40), 9.0)], 20, Z(322)), M['cu']))
    parts.append(mat(plathe('mzi', [(X(26), 0), (X(26), 9.2), (X(36), 9.2), (X(36), 0)], 16, Z(322)), M['dk']))
    return join('Barrel', parts)
FRAME = [(800, 152), (900, 140), (1130, 140), (1140, 190), (1215, 240), (1245, 265), (1180, 300), (1140, 360), (1110, 400),
         (1090, 470), (940, 470), (900, 482), (800, 486), (722, 470), (705, 420), (700, 250), (780, 200)]
def build_frame():
    f = cprism('Frame', cp(FRAME, 6), 19.0, 8.0)
    through(f, rrect(890, 200, 1122, 390, 22), ch=0.6, hw=40)
    for sgn in (1, -1):
        pocket(f, rrect(720, 405, 840, 445, 8), 19.0, depth=2.5, sides=(sgn,), ch=0.4)
        dseams(f, [[(705, 400), (880, 400)], [(940, 470), (1090, 470)], [(1135, 200), (1135, 360)]], sgn, 19.0, w=0.8, d=0.6)
    parts = [mat(bevel(f, 0.4, 1), M['blu'])]
    for sgn in (1, -1):
        lp = cprism('lp', cp([(700, 255), (740, 255), (745, 360), (850, 360), (850, 395), (700, 395)], 4), 1.0, 0.4, sgn * 19.5)
        parts.append(mat(bevel(lp, 0.2, 1), M['cu']))
        parts.append(scroll([(800, 175), (880, 165), (930, 178), (880, 190), (820, 195)], sgn, 19.6, M['cu'], 0.8))
        gear = cyl('gear', P(785, 318), 10.0, *yy(sgn, 19.0, 21.0), 'Y', 24)
        cut(gear, *[gbox('c', X(785) + 11 * cos(k * pi / 4) - 1.4, X(785) + 11 * cos(k * pi / 4) + 1.4, -30, 30,
                         Z(318) + 11 * sin(k * pi / 4) - 1.4, Z(318) + 11 * sin(k * pi / 4) + 1.4) for k in range(8)])
        parts.append(mat(bevel(gear, 0.2, 1), M['sil']))
        parts.append(flat([(765, 305), (785, 296), (805, 305), (800, 325), (785, 334), (770, 325)], sgn, 20.8, 0.7, M['cu']))
        parts.append(mat(cyl('pivot', P(918, 172), 7.0, *yy(sgn, 18.5, 21.0), 'Y', 18), M['cu']))
        parts += dscrews([(775, 225), (945, 398), (1180, 260), (733, 385)], sgn, 19.0, 2.0, M['cu'], 0.8)
        parts += dstamp(['MODEL AEGIS-7A // CAL OMNI-REACH', 'SER 26-AEGIS-0451'], 1032, 175, sgn, 19.0, 48.0, M['cu'])
        parts.append(dlever([(1130, 345), (1160, 340), (1160, 352), (1132, 356)], sgn, 19.0, M['cu']))
        parts.append(mat(cyl('ring', P(1180, 260), 9.0, *yy(sgn, 18.5, 19.8), 'Y', 20), M['cu']))
    gd = cprism('gd', cp([(930, 395), (1110, 400), (1100, 522), (990, 528), (928, 470)], 8), 6.5, 2.5)
    through(gd, rrect(955, 414, 1090, 505, 24), ch=0.5, hw=10)
    parts.append(mat(bevel(gd, 0.3, 1), M['blu']))
    for sgn in (1, -1): parts.append(scroll([(1100, 420), (1095, 470), (1080, 505)], sgn, 6.9, M['cu'], 0.5))
    parts.append(drail(960, 1125, 140, 7.0, M['dk'], pitch_px=20, h=3.0))
    return join('Frame', parts)
CYZ = Z(290)
def build_cylinder():
    parts = [mat(plathe('Cylinder', [(X(902), 4.0), (X(902), 24.0), (X(910), 27.5), (X(1105), 27.5), (X(1112), 24.0), (X(1112), 4.0)], 36, CYZ), M['dk'])]
    for k in range(6):
        t = k * pi / 3 + pi / 6
        parts.append(mat(rod(Vector((X(915), 28.0 * cos(t), CYZ + 28.0 * sin(t))), Vector((X(1100), 28.0 * cos(t), CYZ + 28.0 * sin(t))), 3.2, M['blu'], 8), M['blu']))
        y, z = 15.0 * cos(t - pi / 6), CYZ + 15.0 * sin(t - pi / 6)
        parts.append(mat(plathe('mouth', [(X(896), 0), (X(896), 6.0), (X(904), 6.0), (X(904), 0)], 14, z, y), M['blu']))
        GLOW.append(mat(plathe('mi', [(X(894), 0), (X(894), 4.0), (X(898), 4.0), (X(898), 0)], 12, z, y), M['cyan']))
    for (a, b2) in ((925, 935), (1020, 1030)): parts.append(mat(plathe('band', [(X(a), 0), (X(a), 28.6), (X(b2), 28.6), (X(b2), 0)], 36, CYZ), M['cu']))
    GLOW.append(mat(plathe('cring', [(X(1055), 0), (X(1055), 28.8), (X(1066), 28.8), (X(1066), 0)], 36, CYZ), M['cyan']))
    parts.append(mat(plathe('pin', [(X(880), 0), (X(880), 4.5), (X(1124), 4.5), (X(1124), 0)], 14, CYZ), M['sil']))
    crane = cprism('crane', cp([(830, 228), (895, 225), (895, 355), (830, 352)], 6), 21.5, 5.0)
    parts.append(mat(bevel(crane, 0.3, 1), M['cu']))
    for sgn in (1, -1): parts.append(dknurl(838, 888, 240, 340, sgn, 21.5, 7, M['cu'], vertical=False))
    return join('Cylinder', parts)
def build_hammer():
    h = cprism('Hammer', cp([(1125, 200), (1145, 185), (1170, 176), (1208, 180), (1180, 192), (1160, 212), (1135, 222)], 3), 5.0, 1.5)
    return join('Hammer', [mat(bevel(h, 0.3, 1), M['cu'])])
GRIP = [(1150, 290), (1245, 262), (1300, 380), (1340, 560), (1342, 648), (1182, 668), (1150, 560), (1110, 420)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 16.0, 8.0)
    parts = [mat(bevel(g, 0.4, 1), M['blu'])]
    for sgn in (1, -1):
        pn = cprism('pn', cp([(1175, 410), (1298, 392), (1334, 590), (1255, 640), (1192, 560)], 10), 1.4, 0.6, sgn * 16.4)
        parts.append(mat(bevel(pn, 0.3, 1), M['carb']))
        parts.append(dknurl(1200, 1320, 420, 600, sgn, 17.0, 14, M['carb'], vertical=False))
        md = cprism('med', cp([(1250, 440), (1278, 470), (1272, 560), (1250, 620), (1222, 560), (1222, 470)], 8), 1.2, 0.5, sgn * 18.6)
        parts.append(mat(bevel(md, 0.2, 1), M['sil']))
        parts.append(mat(cyl('mb', P(1262, 488), 7.0, *yy(sgn, 19.0, 22.0), 'Y', 18), M['dk']))
        parts.append(scroll([(1232, 520), (1250, 545), (1240, 575), (1255, 600)], sgn, 19.9, M['cu'], 0.5))
    bc = cprism('butt', cp([(1170, 640), (1350, 628), (1358, 690), (1178, 700)], 6), 18.0, 5.0)
    parts.append(mat(bevel(bc, 0.3, 1), M['blu']))
    for sgn in (1, -1):
        parts.append(scroll([(1240, 690), (1290, 672), (1340, 660)], sgn, 18.3, M['cu'], 0.6))
        parts.append(dscrew((1320, 650), sgn, 18.0, 2.4, M['cu'], 0.8))
    return join('Grip', parts)
def build_optic():
    m = cprism('Optic', cp([(945, 125), (1118, 122), (1118, 142), (945, 145)], 3), 9.0, 2.5)
    parts = [mat(bevel(m, 0.3, 1), M['dk'])]
    hood = cprism('hood', cp([(938, 70), (950, 62), (985, 62), (995, 125), (940, 128)], 6), 12.0, 4.0)
    through(hood, rrect(945, 72, 985, 120, 8), ch=0.4, hw=20)
    parts.append(mat(bevel(hood, 0.3, 1), M['blu']))
    parts.append(mat(gbox('glass', X(986), X(944), -1.5, 1.5, Z(122), Z(70)), M['cyan']))
    body = cprism('ob', cp([(990, 92), (1105, 100), (1112, 124), (990, 125)], 4), 10.0, 2.5)
    parts.append(mat(bevel(body, 0.3, 1), M['blu']))
    for sgn in (1, -1):
        parts += dscrews([(1000, 134), (1050, 133), (1100, 132)], sgn, 9.0, 1.4, M['sil'], 0.5)
        parts.append(mat(cyl('kn', P(1060, 108), 5.0, *yy(sgn, 9.5, 13.0), 'Y', 14), M['dk']))
    return join('Optic', parts)
TRG = [(1040, 405), (1062, 405), (1078, 490), (1050, 500)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder()
    O['Hammer'] = build_hammer(); O['Grip'] = build_grip(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['cu'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'HandCannon', par, {'Trigger': P3(1045, 405), 'Cylinder': P3(1005, 290), 'Hammer': P3(1135, 205)})

run(build_all, 'gti')
