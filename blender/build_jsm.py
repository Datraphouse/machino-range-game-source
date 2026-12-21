# JERUSULEM - iridescent teal/violet skeletal PDW with a triangular carbon frame, gold trim, steel shroud and a glowing core window.
# Part research (folding PDW / compact SMG): the upper receiver carries the barrel/shroud and the top cover with the charging handle
# and sight rail; the lower chassis (here a skeletal triangle) carries the fire-control group, the pistol grip with the magazine
# feeding up through it, and the stock; a folding vertical foregrip pivots off a hinge plate at the receiver front (SUB-SDP / ZEV
# folding-chassis layouts). Joints here: shroud into the receiver nose, gold hinge plate bolted to the nose with the fold leg pinned to
# it, triangle bars running grip->front and grip->stock, mag inside the grip, stock pad on the rear bar end, sights on the top cover.
# Identity: steel two-step shroud with round ports and a U-notched muzzle, gold folding fore-leg with a slot, chameleon receiver with gold
# trim line, cyan circuit window, star-and-wings crest, AETHER-CORE lettering, carbon frame panels with gold edging, carbon stock pad
# with a cord loop, steel stick mag, holo glass on a top cover, gold trigger.
# Ref: Legendary Grade/Jerusulem.jpg (levelled shear 0.08). 1100 px ~ 600 mm -> 0.55 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'jsm', 'assets_leg_jsm', 'jsm.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 300, 0.55
C0 = (-0.3, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.7, 0.0), C0), 'hero': (rel(0.95, 1.15, 0.38), C0),
         'q_front_hi': (rel(0.95, 0.8, 0.65), C0), 'q_rear_hi': (rel(-0.95, 0.8, 0.65), C0),
         'q_front_low': (rel(0.95, -0.85, -0.35), C0), 'q_rear_right': (rel(-0.95, -0.95, 0.35), C0),
         'front': (rel(1.7, 0.0, 0.0), C0), 'rear': (rel(-1.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.7), C0), 'under': (rel(0.0, 0.001, -1.7), C0)}
GROUPS = {'upper': ['Receiver', 'Barrel', 'Optic', 'Fold'], 'lower': ['Frame', 'Grip', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('jsm', body='#3a8a9a', dark='#1a1c20', trim='#c8a058', seed=10070, rough=0.2)
    M['chm'] = wornH('jsm_chm', '#2e8a9a', '#6a4aa8', metal=1.0, rough=0.18, wear='#a0d8e8', wear_rough=0.1, edge=0.6, patch=0.8, scratch=0.2, dirt=0.1, seed=10071)
    M['gold'] = wornH('jsm_gold', '#c8a058', '#b08a48', metal=1.0, rough=0.2, wear='#f0dca0', edge=0.6, seed=10072)
    M['stl'] = wornH('jsm_stl', '#b8bcc2', '#a8acb2', metal=1.0, rough=0.16, wear='#e8eaee', edge=0.6, seed=10073)
    M['carb'] = wornH('jsm_carb', '#1a1c20', '#2a2c30', metal=0.3, rough=0.3, wear='#4a4e52', wear_metal=0.0, edge=0.5, seed=10074)
    M['dk'] = wornH('jsm_dk', '#202328', '#1a1c20', metal=0.8, rough=0.35, wear='#70757c', edge=0.8, seed=10075)
    energy('cyan', '#30f0e0', 2.0)

GLOW = []
ZB = Z(300)
def build_barrel():
    s1 = plathe('Barrel', [(X(15), 15.0), (X(15), 23.0), (X(140), 23.0), (X(140), 15.0)], 24, ZB)
    cut(s1, gbox('u', X(15) + 6, X(15) - 4, -30, 30, ZB - 8, ZB + 8))
    for (x, z) in ((90, 315), (120, 288)): cut(s1, cyl('h', P(x, z), 3.6, -40, 40, 'Y', 12))
    parts = [mat(bevel(s1, 0.3, 1), M['stl'])]
    s2 = plathe('s2', [(X(135), 0), (X(135), 26.0), (X(290), 26.0), (X(290), 0)], 24, ZB)
    parts.append(mat(bevel(s2, 0.3, 1), M['stl']))
    for x in (150, 280): parts.append(mat(plathe('cl', [(X(x), 0), (X(x), 27.0), (X(x + 6), 27.0), (X(x + 6), 0)], 24, ZB), M['stl']))
    parts.append(mat(plathe('bore', [(X(20), 0), (X(20), 15.5), (X(40), 15.5), (X(40), 0)], 16, ZB), M['dk']))
    return join('Barrel', parts)
REC = [(270, 210), (300, 190), (600, 185), (800, 200), (930, 220), (1060, 250), (1060, 320), (940, 335), (600, 355), (280, 360), (265, 300)]
def build_receiver():
    r = cprism('Receiver', cp(REC, 14), 20.0, 9.0)
    pocket(r, rrect(495, 205, 760, 268, 22), 20.0, depth=7.0, sides=(1, -1), ch=0.5)
    parts = [mat(bevel(r, 0.4, 1), M['chm'])]
    hump = cprism('hump', cp([(480, 192), (780, 198), (850, 230), (830, 250), (500, 215)], 10), 15.0, 6.0)
    through(hump, rrect(495, 205, 760, 268, 22), ch=0.5, hw=40)
    parts.append(mat(bevel(hump, 0.3, 1), M['chm']))
    for sgn in (1, -1):
        GLOW.append(mat(gbox('wf', X(758), X(497), *yy(sgn, 12.4, 13.4), Z(266), Z(208)), M['cyan']))
        for (a, b) in (((520, 225), (600, 225)), ((600, 225), (640, 250)), ((640, 250), (740, 250)), ((560, 245), (700, 230))):
            parts.append(mat(rod(Vector((X(a[0]), sgn * 13.6, Z(a[1]))), Vector((X(b[0]), sgn * 13.6, Z(b[1]))), 1.2, M['dk'], 6), M['dk']))
        parts.append(mat(tube_path('gt', [Vector((X(x), sgn * 20.6, Z(y))) for x, y in ((275, 352), (560, 350), (585, 335), (650, 325), (950, 280), (1040, 255))], 1.0, M['gold'], 6), M['gold']))
        parts.append(mat(tube_path('gt2', [Vector((X(x), sgn * 20.6, Z(y))) for x, y in ((640, 312), (800, 300), (950, 255))], 0.8, M['gold'], 6), M['gold']))
        star = [(370, 280), (380, 310), (430, 300), (390, 320), (385, 350), (370, 330), (355, 350), (350, 320), (310, 300), (360, 310)]
        parts.append(flat(star, sgn, 23.0, 0.6, M['gold']))
        parts += dstamp(['AETHER-CORE'], 745, 305, sgn, 20.0, 80.0, M['gold'])
        parts.append(mat(gbox('sl', X(395), X(352), *yy(sgn, 19.0, 21.0), Z(262), Z(250)), M['dk']))
        parts.append(mat(cyl('bt', P(625, 322), 8.0, *yy(sgn, 19.5, 23.5), 'Y', 4), M['dk']))
        parts += dscrews([(410, 256), (330, 335)], sgn, 20.0, 1.8, M['stl'], 0.6)
    sb = cprism('sb', cp([(300, 270), (480, 268), (480, 345), (300, 350)], 6), 23.0, 5.0)
    parts.append(mat(bevel(sb, 0.3, 1), M['chm']))
    rb = cprism('rb', cp([(860, 268), (1050, 262), (1050, 315), (940, 325), (860, 320)], 6), 23.5, 5.0)
    parts.append(mat(bevel(rb, 0.3, 1), M['chm']))
    tc = cprism('top', cp([(305, 168), (530, 165), (600, 182), (600, 192), (305, 192)], 3), 12.0, 3.0)
    parts.append(mat(bevel(tc, 0.3, 1), M['stl']))
    ch = cprism('chh', cp([(450, 158), (525, 156), (528, 172), (450, 172)], 3), 14.0, 2.5)
    parts.append(mat(bevel(ch, 0.3, 1), M['stl']))
    return join('Receiver', parts)
def build_fold():
    hp = cprism('Fold', cp([(225, 255), (300, 250), (300, 360), (240, 395), (225, 380)], 5), 25.0, 5.0)
    parts = [mat(bevel(hp, 0.3, 1), M['gold'])]
    lg = cprism('leg', cp([(215, 390), (262, 395), (205, 525), (168, 520)], 6), 9.0, 3.0)
    through(lg, rrect(203, 432, 222, 482, 6), ch=0.4, hw=20)
    parts.append(mat(bevel(lg, 0.3, 1), M['gold']))
    parts.append(mat(cyl('pin', P(238, 393), 7.0, -27.0, 27.0, 'Y', 16), M['stl']))
    for sgn in (1, -1): parts += dscrews([(262, 280), (262, 340)], sgn, 25.0, 2.0, M['stl'], 0.6)
    return join('Fold', parts)
def build_frame():
    parts = []
    lb = cprism('Frame', cp([(260, 360), (600, 360), (650, 380), (640, 690), (600, 690), (380, 470), (290, 420)], 12), 12.0, 5.0)
    cut(lb, cprism('tri', cp([(455, 492), (622, 492), (622, 645)], 10), 40.0, 0.5))
    through(lb, rrect(588, 368, 628, 448, 10), ch=0.4, hw=40)
    parts.append(mat(bevel(lb, 0.4, 1), M['chm']))
    for sgn in (1, -1):
        cp1 = cprism('cp', cp([(300, 430), (380, 480), (625, 640), (625, 680), (600, 680), (370, 500), (300, 450)], 6), 1.0, 0.4, sgn * 12.0)
        parts.append(mat(bevel(cp1, 0.2, 1), M['carb']))
        parts.append(mat(tube_path('ge', [Vector((X(x), sgn * 13.0, Z(y))) for x, y in ((300, 425), (380, 470), (630, 630), (635, 690))], 0.9, M['gold'], 6), M['gold']))
        parts.append(plate([(380, 372), (578, 372), (578, 478), (440, 478)], 1.0, 0.4, 'carb', sgn * 12.0))
        parts.append(dknurl(395, 570, 380, 470, sgn, 13.0, 14, M['carb'], vertical=False))
        parts += dstamp(['XE-26 0451'], 290, 385, sgn, 12.0, 30.0, M['stl'])
    rear = [Vector((X(700), 0, Z(625))), Vector((X(900), 0, Z(520))), Vector((X(1050), 0, Z(400)))]
    parts.append(mat(tube_path('rbar', rear, 13.0, M['chm'], 8), M['chm']))
    parts.append(mat(tube_path('ubar', [Vector((X(1050), 0, Z(400))), Vector((X(1055), 0, Z(320)))], 13.0, M['chm'], 8), M['chm']))
    nd = cprism('node', cp([(600, 580), (740, 580), (740, 690), (600, 700)], 8), 17.0, 6.0)
    parts.append(mat(bevel(nd, 0.4, 1), M['chm']))
    return join('Frame', parts)
def build_grip():
    g = cprism('Grip', cp([(630, 355), (725, 355), (722, 595), (632, 595)], 8), 14.0, 6.0)
    parts = [mat(bevel(g, 0.4, 1), M['carb'])]
    for sgn in (1, -1): parts.append(dknurl(645, 712, 380, 580, sgn, 14.0, 14, M['carb'], vertical=False))
    return join('Grip', parts)
def build_magazine():
    m = cprism('Magazine', cp([(640, 680), (710, 680), (708, 880), (635, 885)], 4), 11.0, 3.0)
    parts = [mat(bevel(m, 0.3, 1), M['stl'])]
    for sgn in (1, -1):
        parts += dstamp(['9X19 // 30RD', 'LOT 26-0451'], 675, 760, sgn, 11.0, 30.0, M['dk'])
        for z in (800, 830): parts.append(mat(gbox('w', X(690), X(682), *yy(sgn, 10.5, 11.6), Z(z + 6), Z(z)), M['dk']))
    return join('Magazine', parts)
def build_stock():
    s = cprism('Stock', cp([(1040, 200), (1080, 178), (1110, 185), (1112, 460), (1080, 475), (1045, 460), (1040, 400)], 8), 27.0, 9.0)
    parts = [mat(bevel(s, 0.4, 1), M['carb'])]
    for sgn in (1, -1): parts.append(dknurl(1055, 1100, 220, 440, sgn, 27.0, 14, M['carb'], vertical=False))
    parts.append(mat(tube_path('cord', [Vector((X(x), 0, Z(y))) for x, y in ((1050, 205), (1000, 230), (960, 245), (930, 238))], 2.5, M['carb'], 8), M['carb']))
    return join('Stock', parts)
def build_optic():
    mt = cprism('Optic', cp([(415, 150), (475, 150), (475, 168), (415, 168)], 3), 10.0, 2.5)
    parts = [mat(bevel(mt, 0.3, 1), M['stl'])]
    GLOW.append(mat(gbox('glass', X(468), X(420), -0.8, 0.8, Z(152), Z(62)), M['cyan']))
    parts.append(mat(gbox('gf', X(472), X(416), -2.0, 2.0, Z(156), Z(148)), M['stl']))
    rs = cprism('rs', cp([(685, 170), (720, 168), (722, 192), (685, 192)], 3), 8.0, 2.0)
    through(rs, rrect(693, 172, 712, 184, 4), ch=0.3, hw=20)
    parts.append(mat(bevel(rs, 0.3, 1), M['stl']))
    return join('Optic', parts)
TRG = [(610, 362), (632, 362), (630, 430), (612, 438), (620, 400)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); O['Fold'] = build_fold(); O['Frame'] = build_frame()
    O['Grip'] = build_grip(); O['Magazine'] = build_magazine(); O['Stock'] = build_stock(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'SMG', par, {'Trigger': P3(620, 362), 'Magazine': P3(675, 600), 'Fold': P3(238, 393)})

run(build_all, 'jsm')
