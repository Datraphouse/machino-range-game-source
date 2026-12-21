# KINGSMAN PORTABLE - gunmetal + violet over-under hand cannon (revolver) with gold scroll engraving and void-lightning glass.
# Part research (revolver anatomy, same sources as Generous Donator): the frame is the parent; the top strap bridges the cylinder window
# into the barrel shroud; the cylinder turns on a centre pin through the window walls; the crane carries it from below; trigger in the
# guard, hammer at the frame rear; grip panels and butt cap screw to the grip frame; the optic sits on a mount plate on the top strap.
# Under-barrel module = clamped to the shroud's lower lug (like a rail-mounted accessory) - every part touches its parent there.
# Identity: long slab shroud with a void-glass top slot and a chevron vent row, twin bore holes at its nose, violet lower barrel tube
# with gold arrow filigree, violet capsule side-module with gold scroll border + VOIDFALL ARMS crest, violet under-barrel with 4 glowing
# cells, frame plate with gold phoenix scroll and stamped text, glass cylinder with violet lightning, gold hammer/trigger, violet grip
# with stippling and a gold-framed LED panel, gunmetal butt cap, violet red-dot with teal glass.
# Ref: Legendary Grade/Kingsman Portable.jpg (levelled shear 0.1). 1340 px ~ 470 mm -> 0.35 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'kgp', 'assets_leg_kgp', 'kgp.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 365, 0.35
C0 = (-0.23, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.2, 0.0), C0), 'hero': (rel(0.68, 0.85, 0.28), C0),
         'q_front_hi': (rel(0.68, 0.57, 0.48), C0), 'q_rear_hi': (rel(-0.68, 0.57, 0.48), C0),
         'q_front_low': (rel(0.68, -0.62, -0.25), C0), 'q_rear_right': (rel(-0.68, -0.68, 0.25), C0),
         'front': (rel(1.2, 0.0, 0.0), C0), 'rear': (rel(-1.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.2), C0), 'under': (rel(0.0, 0.001, -1.2), C0)}
GROUPS = {'upper': ['Barrel', 'Optic', 'Under'], 'lower': ['Frame', 'Grip', 'Trigger', 'Hammer'], 'attach': ['Cylinder']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('kgp', body='#6a6e76', dark='#2a2c32', trim='#c8a050', seed=10080, rough=0.25)
    M['gm'] = wornH('kgp_gm', '#6a6e76', '#5e626a', metal=1.0, rough=0.24, wear='#c0c4ca', edge=0.9, patch=0.3, scratch=0.35, dirt=0.15, seed=10081)
    M['vio'] = wornH('kgp_vio', '#4a2aa0', '#3e2288', metal=0.9, rough=0.2, wear='#a890f0', edge=0.8, patch=0.3, seed=10082)
    M['gold'] = wornH('kgp_gold', '#c8a050', '#a8843a', metal=1.0, rough=0.2, wear='#f0dca0', edge=0.7, seed=10083)
    M['dk'] = wornH('kgp_dk', '#2a2c32', '#222428', metal=0.9, rough=0.3, wear='#70757c', edge=1.0, seed=10084)
    energy('void', '#7a3aff', 1.6)
    energy('teal', '#30e0e0', 2.5)

GLOW = []
def scroll(pts, sgn, y, m, r=0.45): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
ZB = Z(365)
def build_barrel():
    s = cprism('Barrel', cp([(315, 205), (330, 195), (990, 205), (1000, 300), (330, 310), (315, 290)], 6), 17.0, 7.0)
    through(s, rrect(515, 228, 930, 258, 10), ch=0.4, hw=30)
    for sgn in (1, -1): pocket(s, rrect(420, 268, 920, 300, 6), 17.0, depth=4.0, sides=(sgn,), ch=0.4)
    parts = [mat(bevel(s, 0.4, 1), M['gm'])]
    GLOW.append(mat(gbox('vg', X(928), X(517), -6.0, 6.0, Z(256), Z(230)), M['void']))
    parts.append(mat(gbox('vgb', X(930), X(515), -7.0, 7.0, Z(262), Z(255)), M['dk']))
    for sgn in (1, -1):
        GLOW.append(mat(gbox('vv', X(918), X(422), *yy(sgn, 12.4, 13.2), Z(298), Z(270)), M['void']))
        for k in range(12):
            x = 430 + k * 40
            parts.append(mat(rod(Vector((X(x), sgn * 13.4, Z(298))), Vector((X(x + 20), sgn * 13.4, Z(270))), 1.6, M['gm'], 6), M['gm']))
            parts.append(mat(rod(Vector((X(x + 20), sgn * 13.4, Z(270))), Vector((X(x + 40), sgn * 13.4, Z(298))), 1.6, M['gm'], 6), M['gm']))
        parts += dscrews([(390, 225), (480, 230), (960, 262)], sgn, 17.0, 2.0, M['dk'], 0.7)
    for z in (225, 262): parts.append(mat(plathe('bh', [(X(312), 0), (X(312), 7.0), (X(330), 7.0), (X(330), 0)], 14, Z(z)), M['dk']))
    tb = plathe('tube', [(X(15), 11.0), (X(15), 16.0), (X(340), 16.0), (X(340), 11.0)], 24, ZB)
    parts.append(mat(bevel(tb, 0.3, 1), M['vio']))
    parts.append(mat(plathe('tbi', [(X(14), 0), (X(14), 12.8), (X(30), 12.8), (X(30), 0)], 16, ZB), M['dk']))
    for sgn in (1, -1):
        parts.append(scroll([(215, 375), (260, 355), (300, 335), (325, 335)], sgn, 16.3, M['gold']))
        parts.append(scroll([(215, 375), (260, 392), (300, 405), (325, 405)], sgn, 16.3, M['gold']))
    mb = cprism('mid', cp([(330, 300), (900, 300), (905, 440), (345, 440)], 6), 18.0, 6.0)
    parts.append(mat(bevel(mb, 0.4, 1), M['gm']))
    cap = cprism('cap', cp([(440, 322), (800, 320), (808, 345), (808, 455), (800, 470), (440, 470), (432, 455), (432, 345)], 14), 22.0, 9.0)
    parts.append(mat(bevel(cap, 0.4, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(scroll([(490, 385), (770, 385), (770, 465), (490, 465), (490, 385)], sgn, 22.2, M['gold'], 0.6))
        parts.append(scroll([(500, 400), (540, 420), (580, 400), (610, 430)], sgn, 22.2, M['gold']))
        parts.append(scroll([(760, 400), (720, 420), (690, 400), (660, 430)], sgn, 22.2, M['gold']))
        parts.append(flat([(580, 345), (595, 340), (610, 345), (595, 365)], sgn, 22.0, 0.6, M['gold']))
        parts += dstamp(['VOIDFALL ARMS'], 655, 355, sgn, 22.0, 40.0, M['gold'])
        parts.append(scroll([(350, 320), (420, 315), (435, 330), (350, 430), (420, 435)], sgn, 18.2, M['gold']))
        parts += dstamp(['PROJECT VOID-REACH', 'CAL 10.16 MM', 'SERIAL VA-LB-101'], 845, 335, sgn, 18.0, 34.0, M['gold'])
    return join('Barrel', parts)
def build_under():
    u = cprism('Under', cp([(345, 470), (745, 470), (745, 525), (600, 540), (350, 555)], 8), 15.0, 6.0)
    for x in (410, 470, 530, 590): through(u, rrect(x, 490, x + 35, 540, 8), ch=0.4, hw=30)
    parts = [mat(bevel(u, 0.4, 1), M['vio'])]
    for x in (410, 470, 530, 590):
        GLOW.append(mat(plathe('cell', [(X(x + 33), 0), (X(x + 33), 8.0), (X(x + 2), 8.0), (X(x + 2), 0)], 12, Z(515)), M['void']))
    parts.append(mat(gbox('spine', X(745), X(345), -4.0, 4.0, Z(525), Z(505)), M['dk']))
    parts.append(mat(plathe('mz2', [(X(342), 0), (X(342), 13.0), (X(360), 13.0), (X(360), 0)], 14, Z(510)), M['dk']))
    parts.append(mat(gbox('lug', X(720), X(470), -8.0, 8.0, Z(472), Z(438)), M['dk']))
    for sgn in (1, -1): parts += dscrews([(650, 495), (720, 495)], sgn, 15.0, 1.8, M['dk'], 0.6)
    return join('Under', parts)
FRAME = [(895, 240), (1000, 205), (1060, 240), (1205, 240), (1230, 300), (1250, 340), (1180, 420), (1180, 520), (1060, 525), (920, 520), (895, 470)]
def build_frame():
    f = cprism('Frame', cp(FRAME, 6), 19.0, 7.0)
    through(f, rrect(1030, 270, 1205, 450, 20), ch=0.6, hw=40)
    for sgn in (1, -1):
        dseams(f, [[(1010, 240), (1010, 510)], [(900, 450), (1020, 450)]], sgn, 19.0, w=0.8, d=0.6)
    parts = [mat(bevel(f, 0.4, 1), M['gm'])]
    for sgn in (1, -1):
        pl = cprism('pl', cp([(910, 300), (1000, 300), (1000, 420), (910, 420)], 6), 1.2, 0.5, sgn * 19.4)
        parts.append(mat(bevel(pl, 0.2, 1), M['gm']))
        parts.append(scroll([(925, 320), (960, 340), (985, 330), (970, 370), (990, 400), (940, 395), (925, 320)], sgn, 20.8, M['gold']))
        parts.append(scroll([(1105, 255), (1160, 248), (1200, 260)], sgn, 19.2, M['gold']))
        parts += dstamp(['AETHEREAL FOUNDRY'], 955, 485, sgn, 19.0, 36.0, M['gold'])
        parts += dstamp(['AETHEREAL FOUNDRY'], 1150, 262, sgn, 19.0, 34.0, M['gold'])
        parts.append(flat([(855, 370), (885, 370), (885, 395), (855, 395)], sgn, 18.0, 0.8, M['gold']))
        parts.append(mat(cyl('piv', P(1065, 285), 6.0, *yy(sgn, 18.5, 21.0), 'Y', 16), M['gm']))
        parts += dscrews([(920, 440), (1100, 500), (945, 290)], sgn, 19.0, 1.8, M['dk'], 0.6)
    gd = cprism('gd', cp([(1040, 450), (1180, 450), (1170, 545), (1080, 548), (1040, 510)], 8), 6.0, 2.2)
    through(gd, rrect(1058, 462, 1160, 530, 22), ch=0.5, hw=10)
    parts.append(mat(bevel(gd, 0.3, 1), M['gm']))
    return join('Frame', parts)
CYZ = Z(360)
def build_cylinder():
    parts = [mat(plathe('Cylinder', [(X(1035), 4.0), (X(1035), 26.0), (X(1042), 29.0), (X(1198), 29.0), (X(1205), 26.0), (X(1205), 4.0)], 36, CYZ), M['vio'])]
    for k in range(6):
        t = k * pi / 3 + pi / 6
        GLOW.append(mat(rod(Vector((X(1050), 29.0 * cos(t), CYZ + 29.0 * sin(t))), Vector((X(1190), 29.0 * cos(t), CYZ + 29.0 * sin(t))), 6.5, M['void'], 10), M['void']))
    for (a, b) in ((1040, 1048), (1190, 1198)): parts.append(mat(plathe('band', [(X(a), 0), (X(a), 30.0), (X(b), 30.0), (X(b), 0)], 36, CYZ), M['dk']))
    parts.append(mat(plathe('pin', [(X(1020), 0), (X(1020), 4.5), (X(1215), 4.5), (X(1215), 0)], 14, CYZ), M['gm']))
    return join('Cylinder', parts)
def build_hammer():
    h = cprism('Hammer', cp([(1205, 285), (1225, 268), (1255, 258), (1240, 275), (1230, 300), (1210, 305)], 3), 4.5, 1.4)
    return join('Hammer', [mat(bevel(h, 0.3, 1), M['gold'])])
GRIP = [(1180, 330), (1250, 300), (1300, 380), (1338, 520), (1340, 680), (1220, 690), (1200, 600), (1180, 450)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 15.0, 7.0)
    parts = [mat(bevel(g, 0.4, 1), M['vio'])]
    for sgn in (1, -1):
        parts.append(dknurl(1220, 1300, 470, 660, sgn, 15.0, 14, M['vio'], vertical=False))
        oval = cprism('ov', cp([(1290, 530), (1325, 530), (1330, 640), (1295, 640)], 14), 1.0, 0.4, sgn * 15.4)
        parts.append(mat(bevel(oval, 0.2, 1), M['gold']))
        for z in (595, 610, 625): GLOW.append(mat(cyl('led', P(1310, z), 2.2, *yy(sgn, 16.0, 17.2), 'Y', 10), M['void']))
        parts.append(mat(gbox('scr', X(1320), X(1300), *yy(sgn, 16.0, 16.8), Z(585), Z(545)), M['dk']))
    bc = cprism('butt', cp([(1210, 680), (1350, 670), (1355, 730), (1220, 735)], 6), 16.0, 5.0)
    parts.append(mat(bevel(bc, 0.3, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(scroll([(1240, 720), (1290, 708), (1340, 700)], sgn, 16.3, M['gold']))
        parts.append(dscrew((1325, 700), sgn, 16.0, 2.0, M['dk'], 0.6))
    return join('Grip', parts)
def build_optic():
    m = cprism('Optic', cp([(1030, 225), (1200, 222), (1200, 242), (1030, 245)], 3), 9.0, 2.5)
    parts = [mat(bevel(m, 0.3, 1), M['dk'])]
    hood = cprism('hood', cp([(1022, 135), (1035, 125), (1090, 130), (1100, 200), (1025, 205)], 6), 11.0, 3.5)
    through(hood, rrect(1030, 140, 1085, 195, 8), ch=0.4, hw=20)
    parts.append(mat(bevel(hood, 0.3, 1), M['vio']))
    GLOW.append(mat(gbox('glass', X(1088), X(1028), -1.2, 1.2, Z(197), Z(138)), M['teal']))
    body = cprism('ob', cp([(1095, 185), (1195, 190), (1200, 225), (1095, 225)], 4), 9.5, 2.5)
    parts.append(mat(bevel(body, 0.3, 1), M['vio']))
    for sgn in (1, -1): parts += dscrews([(1120, 210), (1170, 210)], sgn, 9.5, 1.3, M['gm'], 0.4)
    return join('Optic', parts)
TRG = [(1120, 460), (1140, 460), (1150, 525), (1125, 520)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Under'] = build_under(); O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder()
    O['Hammer'] = build_hammer(); O['Grip'] = build_grip(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'HandCannon', par, {'Trigger': P3(1125, 460), 'Cylinder': P3(1120, 360), 'Hammer': P3(1210, 290)})

run(build_all, 'kgp')
