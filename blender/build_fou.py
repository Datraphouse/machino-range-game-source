# FINEST OF USES - pearl-white luxury energy rifle: sweeping pearl shroud with a rose-gold arch band over open glowing cyan windows,
# violet front cap with a glowing teal emitter, black stippled ribbed handguard pad, rose-gold side stripe, carbon receiver window,
# violet-hooded red-dot on a grey mount, violet rail strip, clear violet magazine with glowing cyan rounds, carbon grip, gold
# winged-sun emblem, glowing side slot, black stippled stock pad with violet butt plate.
# Ref: Legendary Grade/Finest Of Uses.jpg (faces right; traced from refs/leg/fou_mirror.jpg levelled shear 0.125, crop 130,150,1180,620).
# Scale: muzzle -> butt 1020 px ~ 850 mm -> 0.83 mm/px. Showcase kit (leg_detail.py).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'fou', 'assets_leg_fou', 'fou.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 20, 268, 0.83
C0 = (-0.43, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.3, 0.0), C0), 'hero': (rel(1.25, 1.6, 0.5), C0),
         'q_front_hi': (rel(1.25, 1.1, 0.85), C0), 'q_rear_hi': (rel(-1.25, 1.1, 0.85), C0),
         'q_front_low': (rel(1.25, -1.2, -0.45), C0), 'q_rear_right': (rel(-1.25, -1.25, 0.45), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.3), C0), 'under': (rel(0.0, 0.001, -2.3), C0)}
GROUPS = {'upper': ['Body', 'Optic'], 'lower': ['Grip', 'Magazine', 'Trigger', 'Handguard'], 'attach': ['Stock', 'Cap']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('fou', body='#e6e4ea', dark='#2a2a30', trim='#c89a8a', seed=10010, rough=0.18)
    M['pearl'] = wornH('fou_pearl', '#e4e0ee', '#d6e0ea', metal=0.6, rough=0.1, wear='#b8b4c0', wear_metal=0.6, wear_rough=0.15, edge=1.0, patch=0.3, scratch=0.5, dirt=0.25, seed=10011)
    M['rose'] = wornH('fou_rose', '#c8968a', '#b07e74', metal=1.0, rough=0.18, wear='#f0d0c4', wear_rough=0.1, edge=1.0, patch=0.3, scratch=0.4, dirt=0.2, seed=10012)
    M['vio'] = wornH('fou_vio', '#6a4ab0', '#5a3c98', metal=0.8, rough=0.2, wear='#b0a0e0', edge=1.0, patch=0.3, scratch=0.4, dirt=0.2, seed=10013)
    M['carb'] = wornH('fou_carb', '#1c1c20', '#26262c', metal=0.2, rough=0.5, wear='#4a4a52', wear_metal=0.0, edge=0.8, patch=0.2, scratch=0.3, dirt=0.3, seed=10014)
    M['gold'] = wornH('fou_gold', '#c8a050', '#a8843a', metal=1.0, rough=0.2, wear='#f0dca0', edge=0.8, seed=10015)
    M['grey'] = wornH('fou_grey', '#7a7c80', '#66686c', metal=1.0, rough=0.3, wear='#c0c2c4', edge=1.2, seed=10016)
    M['clr'] = wornH('fou_clr', '#8a78c8', '#7464b0', metal=0.1, rough=0.05, wear='#d0c8f0', edge=0.3, patch=0.1, scratch=0.2, dirt=0.1, seed=10017)
    energy('cyan', '#40f0ff', 6.0)
    energy('reticle', '#40c0ff', 3.0)

GLOW = []
ZB = Z(268)
def build_cap():
    c = cprism('Cap', cp([(60, 242), (150, 240), (162, 252), (162, 345), (120, 365), (70, 358)], 8), 20.0, 8.0)
    parts = [mat(bevel(c, 0.4, 1), M['vio'])]
    for sgn in (1, -1):
        dseams(c, [[(70, 300), (155, 300)]], sgn, 20.0, w=0.8, d=0.5)
        parts += dscrews([(80, 255), (145, 255), (90, 345)], sgn, 20.0, 1.8, M['grey'], 0.8)
        parts.append(plate([(95, 315), (150, 315), (150, 340), (100, 345)], 1.0, 0.4, 'carb', sgn * 20.0))
        parts += dstamp(['S1'], 125, 328, sgn, 21.0, 10.0, M['gold'])
    GLOW.append(mat(plathe('emit', [(X(18), 0), (X(18), 10.0), (X(62), 10.0), (X(62), 0)], 16, ZB), M['cyan']))
    parts.append(mat(plathe('er', [(X(55), 0), (X(55), 13.0), (X(64), 13.0), (X(64), 0)], 16, ZB), M['grey']))
    return join('Cap', parts)
BODY = [(150, 248), (200, 222), (330, 200), (460, 190), (600, 188), (640, 205), (860, 212), (955, 228), (978, 245), (978, 330),
        (870, 332), (830, 348), (720, 382), (590, 382), (560, 362), (530, 345), (210, 302), (160, 350)]
def build_body():
    core = cprism('Body', cp(BODY, 6), 18.0, 13.0)
    side = cprism('bs', cp([(165, 264), (480, 258), (530, 236), (600, 215), (960, 240), (965, 322), (870, 325), (830, 340), (720, 372), (595, 372), (215, 296)], 8), 24.0, 7.0)
    through(core, rrect(230, 222, 470, 252, 14), ch=0.6, hw=40)
    through(core, rrect(330, 205, 450, 222, 8), ch=0.6, hw=40)
    for sgn in (1, -1):
        pocket(side, rrect(605, 268, 690, 300, 10), 24.0, depth=4.0, sides=(sgn,), ch=0.4)
        pocket(side, rrect(870, 266, 938, 282, 7), 24.0, depth=4.0, sides=(sgn,), ch=0.3)
        dseams(side, [[(560, 300), (720, 330)], [(720, 250), (720, 330)], [(860, 240), (860, 325)]], sgn, 24.0, w=0.8, d=0.5)
        dside_slots(side, sgn, 24.0, [(885, 296, 950, 304), (885, 309, 950, 317)], depth=2.5, r=3.5)
    parts = [mat(bevel(core, 0.4, 1), M['pearl']), mat(bevel(side, 0.4, 1), M['pearl'])]
    GLOW.append(mat(plathe('core', [(X(165), 0), (X(165), 7.0), (X(470), 7.0), (X(470), 0)], 12, Z(238)), M['cyan']))
    for sgn in (1, -1):
        arch = [(150, 350), (165, 300), (205, 255), (260, 228), (330, 212), (420, 200), (470, 196), (490, 205), (430, 218), (330, 232), (250, 260), (215, 300), (190, 352)]
        parts.append(flat(arch, sgn, 24.0, 1.5, M['rose']))
        parts.append(flat([(300, 300), (560, 310), (720, 335), (720, 342), (560, 318), (300, 308)], sgn, 24.0, 1.0, M['rose']))
        parts.append(plate([(605, 268), (690, 268), (690, 300), (605, 300)], 1.0, 0.3, 'carb', sgn * 20.5))
        parts.append(dknurl(620, 680, 272, 296, sgn, 20.5, 8, M['carb']))
        GLOW.append(mat(gbox('slot', X(935), X(873), *yy(sgn, 18.5, 21.5), Z(280), Z(268)), M['cyan']))
        parts += dscrews([(180, 300), (615, 232), (930, 258), (900, 292), (700, 362)], sgn, 24.0, 1.8, M['grey'], 0.8)
        parts += drivets(610, 930, 14, 248, sgn, 24.0, 1.1, M['grey'])
        parts += drivets(610, 840, 14, 312, sgn, 24.0, 1.1, M['grey'])
        parts += drivets(280, 500, 18, 287, sgn, 24.0, 1.0, M['rose'])
        parts.append(mat(cyl('btn', P(705, 358), 8.0, *yy(sgn, 23.0, 26.0), 'Y', 16), M['vio']))
        parts += dstamp(['SOLARIS ARMS'], 470, 298, sgn, 24.0, 85.0, M['gold'])
        parts += dstamp(['S.A / LEGENDARY / MODEL S1'], 640, 352, sgn, 24.0, 70.0, M['carb'])
        sun = [(815, 248), (822, 262), (838, 258), (830, 272), (845, 282), (830, 286), (835, 300), (815, 292), (795, 300), (800, 286), (785, 282), (800, 272), (792, 258), (808, 262)]
        parts.append(flat(sun, sgn, 24.0, 0.8, M['gold']))
        for wsg in (1, -1):
            w = [(815 + wsg * 20, 285), (815 + wsg * 60, 270), (815 + wsg * 55, 285), (815 + wsg * 35, 297)]
            parts.append(flat(w if wsg > 0 else w[::-1], sgn, 24.0, 0.6, M['gold']))
    parts.append(mat(gbox('rail', X(800), X(730), -8.0, 8.0, Z(212), Z(200)), M['vio']))
    for (x0, x1, top, hw, m) in ((820, 950, 207, 10.0, 'vio'), (480, 590, 183, 12.0, 'pearl'), (500, 570, 179, 6.0, 'grey'), (845, 930, 203, 5.0, 'grey')):
        z0 = Z(top + 14)
        parts.append(mat(bevel(cprism('ts', cp([(x0, top), (x1, top), (x1 + 8, top + 14), (x0 - 8, top + 14)], 2), hw, 2.5), 0.3, 1), M[m]))
    for k in range(6): parts.append(mat(gbox('rt', X(738 + k * 11), X(733 + k * 11), -9.0, 9.0, Z(202), Z(196)), M['vio']))
    gd = cprism('gd', cp([(705, 372), (790, 360), (785, 390), (720, 400)], 6), 6.0, 2.0); through(gd, rrect(722, 372, 775, 390, 7), ch=0.4, hw=10)
    parts.append(mat(bevel(gd, 0.3, 1), M['pearl']))
    return join('Body', parts)
def build_handguard():
    h = cprism('Handguard', cp([(205, 300), (530, 300), (532, 385), (215, 385)], 10), 27.0, 16.0)
    parts = [mat(bevel(h, 0.4, 1), M['carb'])]
    for k in range(12):
        x = 225 + k * 26
        parts.append(mat(bevel(cprism('rib', cp([(x, 305), (x + 16, 305), (x + 16, 380), (x, 380)], 4), 28.5, 10.0), 0.3, 1), M['carb']))
    for sgn in (1, -1): parts += dscrews([(228, 340), (512, 340)], sgn, 27.0, 2.0, M['grey'], 0.8)
    return join('Handguard', parts)
def build_optic():
    m = cprism('Optic', cp([(612, 182), (735, 182), (735, 198), (612, 198)], 3), 11.0, 3.0)
    parts = [mat(bevel(m, 0.3, 1), M['grey'])]
    hd = cprism('hood', cp([(615, 182), (628, 135), (690, 128), (705, 182)], 6), 13.0, 4.0)
    through(hd, rrect(632, 140, 690, 175, 10), ch=0.4, hw=20)
    parts.append(mat(bevel(hd, 0.3, 1), M['vio']))
    parts.append(mat(gbox('glass', X(692), X(630), -1.2, 1.2, Z(176), Z(140)), M['clr']))
    GLOW.append(mat(cyl('ret', P(660, 157), 3.0, -1.6, 1.6, 'Y', 12), M['reticle']))
    for sgn in (1, -1):
        parts += dscrews([(625, 190), (725, 190)], sgn, 11.0, 1.6, M['vio'], 0.6)
        parts.append(dknurl(705, 730, 184, 196, sgn, 11.0, 5, M['grey']))
    return join('Optic', parts)
def build_grip():
    g = cprism('Grip', cp([(760, 345), (835, 345), (862, 440), (848, 470), (812, 470), (782, 400)], 8), 14.0, 8.0)
    parts = [mat(bevel(g, 0.4, 1), M['pearl'])]
    for sgn in (1, -1):
        parts.append(plate([(795, 385), (840, 375), (856, 440), (822, 462)], 1.4, 0.6, 'carb', sgn * 14.0))
        parts.append(dknurl(810, 845, 395, 445, sgn, 15.2, 7, M['carb'], vertical=False))
    return join('Grip', parts)
def build_magazine():
    mg = cprism('Magazine', cp([(578, 380), (690, 380), (688, 522), (582, 522)], 6), 12.0, 5.0)
    through(mg, rrect(600, 392, 668, 490, 8), ch=0.4, hw=20)
    parts = [mat(bevel(mg, 0.3, 1), M['clr'])]
    for k in range(5): GLOW.append(mat(plathe('rd', [(X(608), 0), (X(608), 5.0), (X(662), 5.0), (X(662), 0)], 10, Z(400 + k * 19)), M['cyan']))
    parts.append(mat(gbox('spine', X(668), X(600), -2.0, 2.0, Z(492), Z(390)), M['grey']))
    parts.append(plate([(575, 505), (695, 505), (695, 528), (575, 528)], 13.5, 3.0, 'vio'))
    for sgn in (1, -1):
        parts.append(flat([(660, 495), (680, 495), (670, 478)], sgn, 12.0, 0.6, M['gold']))
    return join('Magazine', parts)
def build_stock():
    s = cprism('Stock', cp([(975, 232), (1028, 235), (1042, 250), (1042, 410), (1000, 418), (980, 398), (978, 330)], 8), 15.0, 8.0)
    parts = [mat(bevel(s, 0.4, 1), M['carb'])]
    for sgn in (1, -1): parts.append(dknurl(990, 1030, 260, 390, sgn, 15.0, 10, M['carb'], vertical=False))
    parts.append(plate([(1036, 300), (1050, 300), (1050, 412), (1036, 412)], 16.0, 4.0, 'vio'))
    for sgn in (1, -1):
        parts.append(plate([(992, 300), (1010, 300), (1010, 330), (992, 330)], 1.0, 0.3, 'vio', sgn * 15.5))
        parts.append(dloop((1000, 395), sgn, 15.0, 5.0, M['grey']))
    return join('Stock', parts)
TRG = [(742, 362), (752, 362), (750, 385), (740, 384)]

def build_all():
    materials()
    O = {}
    O['Cap'] = build_cap(); O['Body'] = build_body(); O['Handguard'] = build_handguard(); O['Optic'] = build_optic()
    O['Grip'] = build_grip(); O['Magazine'] = build_magazine(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['vio'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Body' for n in O if n != 'Body'}
    return finish(O, 'Rifle', par, {'Trigger': P3(745, 362), 'Magazine': P3(630, 385)})

run(build_all, 'fou')
