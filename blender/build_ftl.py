# FINE TOOLED - luxury compact SMG: teal enamel frame with engraved circuit filigree, white ceramic inlays, brass trim, ported brass
# muzzle, open front shroud with cyan-lit windows, angled stippled foregrip with brass toe, cylindrical teal optic with glowing lens on a
# clamp mount, rear sight, charging block, brass winged-star emblem + stamped text, brass trigger guard, carbon grip with teal frame,
# clear-window magazine in the grip, block stock with white panel, carbon cheek strap + brass D-ring, brass-framed carbon butt pad.
# Ref: Legendary Grade/Fine Tooled.jpg (near side view, slight 3/4). 1125 px ~ 600 mm -> 0.53 mm/px. Showcase kit (leg_detail.py).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'ftl', 'assets_leg_ftl', 'ftl.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 345, 0.53
C0 = (-0.3, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.5, 0.0), C0), 'hero': (rel(0.85, 1.05, 0.35), C0),
         'q_front_hi': (rel(0.85, 0.75, 0.6), C0), 'q_rear_hi': (rel(-0.85, 0.75, 0.6), C0),
         'q_front_low': (rel(0.85, -0.8, -0.3), C0), 'q_rear_right': (rel(-0.85, -0.85, 0.3), C0),
         'front': (rel(1.5, 0.0, 0.0), C0), 'rear': (rel(-1.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.5), C0), 'under': (rel(0.0, 0.001, -1.5), C0)}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Optic'], 'lower': ['Grip', 'Magazine', 'Trigger', 'Foregrip'], 'attach': ['Stock', 'Muzzle']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('ftl', body='#1f6f73', dark='#1a2a2c', trim='#c8a25a', seed=9990, rough=0.22)
    M['teal'] = wornH('ftl_teal', '#1f6f73', '#185a5e', metal=0.9, rough=0.22, wear='#8ad0cc', wear_rough=0.15, edge=1.2, patch=0.4, scratch=0.6, dirt=0.3, seed=9991)
    M['wht'] = wornH('ftl_wht', '#e4e6e4', '#d4d8d6', metal=0.1, rough=0.25, wear='#b0b4b2', wear_metal=0.0, edge=0.8, patch=0.3, scratch=0.4, dirt=0.3, seed=9992)
    M['gold'] = wornH('ftl_gold', '#c8a25a', '#a8843e', metal=1.0, rough=0.2, wear='#f0dca0', wear_rough=0.12, edge=1.0, patch=0.4, scratch=0.5, dirt=0.3, seed=9993)
    M['carb'] = wornH('ftl_carb', '#1a1c1e', '#25282a', metal=0.3, rough=0.35, wear='#4a4e52', wear_metal=0.0, edge=0.8, patch=0.2, scratch=0.4, dirt=0.3, seed=9994)
    M['dk'] = wornH('ftl_dk', '#1a2a2c', '#142022', metal=0.85, rough=0.35, wear='#709090', edge=1.0, seed=9995)
    M['clr'] = wornH('ftl_clr', '#4a8a8a', '#3a7070', metal=0.2, rough=0.05, wear='#a0e0e0', edge=0.4, patch=0.1, scratch=0.2, dirt=0.1, seed=9996)
    energy('cyan', '#30f0ff', 6.0)
    energy('lens', '#40e0ff', 4.0)

GLOW = []
ZB = Z(345)
def build_muzzle():
    parts = [mat(plathe('Muzzle', [(X(10), 9.0), (X(10), 18.0), (X(18), 19.0), (X(150), 19.0), (X(160), 17.0), (X(160), 9.0)], 20, ZB), M['gold'])]
    hs = []
    for k in range(4):
        for a in range(6):
            t = a * pi / 3
            c = cyl('c', (X(40 + k * 18), ZB + 19.0 * sin(t)), 2.2, -30, 30, 'Y', 8) if a in (0, 3) else None
            if c: hs.append(c)
    for k in range(4): hs.append(gbox('c', X(46 + k * 18), X(36 + k * 18), -30, 30, ZB - 3, ZB + 3))
    cut(parts[0], *hs)
    parts.append(mat(plathe('cr', [(X(155), 0), (X(155), 21.0), (X(170), 21.0), (X(170), 0)], 20, ZB), M['dk']))
    return join('Muzzle', parts)
def build_shroud():
    core = cprism('Shroud', cp([(70, 228), (150, 215), (360, 215), (445, 248), (445, 420), (300, 470), (140, 520), (130, 420), (140, 300)], 8), 17.0, 11.0)
    side = cprism('sd', cp([(150, 240), (430, 260), (430, 410), (300, 455), (150, 500), (150, 420), (155, 300)], 6), 22.0, 9.0)
    for ob in (core, side):
        through(ob, rrect(225, 325, 420, 382, 14), ch=0.6, hw=40)
        through(ob, rrect(215, 270, 300, 300, 10), ch=0.6, hw=40)
    for sgn in (1, -1):
        dseams(side, [[(160, 400), (300, 395), (330, 430)], [(160, 310), (210, 310), (220, 325)], [(320, 300), (420, 300)]], sgn, 22.0, w=0.8, d=0.5)
        pocket(side, rrect(330, 390, 420, 412, 6), 22.0, depth=1.2, sides=(sgn,), ch=0.3)
    parts = [mat(bevel(core, 0.4, 1), M['teal']), mat(bevel(side, 0.4, 1), M['teal'])]
    for sgn in (1, -1):
        parts.append(plate([(200, 255), (380, 262), (395, 302), (210, 300)], 1.0, 0.4, 'wht', sgn * 22.5))
        parts.append(plate([(150, 430), (300, 420), (420, 418), (420, 470), (300, 480), (150, 520)], 1.0, 0.4, 'wht', sgn * 22.5))
        parts += dscrews([(180, 275), (415, 280), (180, 465), (310, 330), (395, 380)], sgn, 22.0, 1.8, M['gold'], 0.8)
        parts.append(mat(cyl('boss', P(320, 345), 9.0, *yy(sgn, 21.5, 23.0), 'Y', 18), M['gold']))
        parts.append(mat(cyl('bossi', P(320, 345), 5.0, *yy(sgn, 22.8, 23.6), 'Y', 18), M['dk']))
    GLOW.append(mat(plathe('core', [(X(160), 0), (X(160), 9.0), (X(440), 9.0), (X(440), 0)], 12, ZB), M['cyan']))
    parts.append(mat(plathe('brl', [(X(150), 0), (X(150), 11.0), (X(450), 11.0), (X(450), 0)], 16, Z(345)), M['dk']))
    return join('Shroud', parts)
def build_foregrip():
    f = cprism('Foregrip', cp([(185, 495), (420, 470), (430, 650), (392, 655), (250, 590)], 8), 15.0, 10.0)
    parts = [mat(bevel(f, 0.4, 1), M['carb'])]
    for sgn in (1, -1): parts.append(dknurl(260, 400, 500, 600, sgn, 15.0, 12, M['carb']))
    parts.append(plate([(385, 595), (432, 590), (432, 657), (390, 657)], 16.5, 3.0, 'gold'))
    parts.append(plate([(225, 525), (255, 525), (255, 545), (225, 545)], 16.5, 2.0, 'gold'))
    return join('Foregrip', parts)
def build_receiver():
    r = cprism('Receiver', cp([(440, 245), (850, 235), (855, 420), (600, 425), (445, 425)], 6), 16.0, 11.0)
    sp = cprism('rsd', cp([(600, 258), (845, 250), (848, 400), (600, 405)], 8), 20.0, 8.0)
    for sgn in (1, -1):
        dseams(sp, [[(610, 270), (700, 262), (760, 275), (840, 262)], [(780, 300), (840, 300)], [(610, 390), (840, 385)]], sgn, 20.0, w=0.8, d=0.5)
    parts = [mat(bevel(r, 0.4, 1), M['teal']), mat(bevel(sp, 0.4, 1), M['teal'])]
    parts.append(plate([(600, 400), (850, 398), (850, 422), (600, 425)], 20.5, 3.0, 'gold'))
    cb = cprism('cb', cp([(490, 300), (600, 302), (612, 340), (600, 372), (495, 372)], 7), 24.0, 12.0)
    parts.append(mat(bevel(cb, 0.4, 1), M['teal']))
    for sgn in (1, -1):
        parts += dscrews([(615, 280), (830, 280), (615, 390), (830, 380)], sgn, 20.0, 2.0, M['gold'], 0.9)
        parts += drivets(480, 585, 15, 396, sgn, 16.0, 1.0, M['gold'])
        parts += dscrews([(470, 265)], sgn, 16.0, 2.0, M['gold'], 0.9)
        parts += dstamp(['FINE TOOLED', 'AETHER-WORKS', 'CHRONOS-7', 'SER AC-36-77B14'], 765, 345, sgn, 20.0, 55.0, M['gold'])
        star = [(690, 290), (700, 330), (740, 335), (708, 352), (720, 390), (690, 365), (660, 390), (672, 352), (640, 335), (680, 330)]
        parts.append(flat(star, sgn, 20.0, 0.8, M['gold']))
        for wsg in (1, -1):
            wing = [(690 + wsg * 15, 340), (690 + wsg * 75, 315), (690 + wsg * 70, 330), (690 + wsg * 60, 342), (690 + wsg * 40, 355)]
            parts.append(flat(wing if wsg > 0 else wing[::-1], sgn, 20.0, 0.6, M['gold']))
        parts.append(dlever([(470, 380), (500, 375), (502, 388), (472, 392)], sgn, 16.0, M['gold']))
        GLOW.append(mat(tube_path('cab', [Vector((X(x), sgn * 20.6, Z(y))) for x, y in ((600, 262), (650, 268), (700, 258), (760, 272), (845, 258))], 1.0, M['cyan'], 6), M['cyan']))
        GLOW.append(mat(tube_path('cab2', [Vector((X(x), sgn * 16.6, Z(y))) for x, y in ((450, 400), (520, 395), (590, 380))], 1.0, M['cyan'], 6), M['cyan']))
    rs = cprism('rs', cp([(615, 245), (620, 205), (650, 205), (655, 245)], 3), 6.0, 1.5)
    through(rs, rrect(625, 212, 645, 228, 4), ch=0.3, hw=10)
    parts.append(mat(bevel(rs, 0.2, 1), M['teal']))
    gd = cprism('gd', cp([(455, 425), (600, 425), (598, 505), (480, 512), (455, 470)], 8), 6.0, 2.0)
    through(gd, rrect(475, 430, 585, 495, 14), ch=0.5, hw=10)
    parts.append(mat(bevel(gd, 0.3, 1), M['gold']))
    return join('Receiver', parts)
def build_optic():
    zo = Z(155)
    parts = [mat(plathe('Optic', [(X(380), 26.0), (X(380), 30.0), (X(395), 32.0), (X(545), 32.0), (X(560), 28.0), (X(560), 20.0)], 20, zo), M['teal'])]
    parts.append(mat(plathe('hood', [(X(360), 24.0), (X(360), 31.0), (X(392), 31.0), (X(392), 24.0)], 20, zo), M['dk']))
    for a, b in ((470, 478), (500, 508)): parts.append(mat(plathe('rg', [(X(a), 0), (X(a), 33.5), (X(b), 33.5), (X(b), 0)], 20, zo), M['gold']))
    GLOW.append(mat(plathe('lens', [(X(358), 0), (X(358), 27.0), (X(366), 27.0), (X(366), 0)], 20, zo), M['lens']))
    m = cprism('mount', cp([(420, 200), (575, 200), (575, 245), (420, 245)], 4), 14.0, 6.0)
    parts.append(mat(bevel(m, 0.3, 1), M['teal']))
    for sgn in (1, -1):
        parts.append(mat(cyl('knob', P(440, 205), 10.0, *yy(sgn, 30.0, 38.0), 'Y', 18), M['dk']))
        parts.append(dknurl(430, 450, 196, 214, sgn, 38.0, 6, M['dk']))
        parts += dscrews([(440, 235), (560, 235)], sgn, 14.0, 1.8, M['gold'], 0.8)
    return join('Optic', parts)
def build_grip():
    g = cprism('Grip', cp([(560, 420), (700, 420), (692, 690), (572, 692), (565, 600)], 8), 15.0, 10.0)
    parts = [mat(bevel(g, 0.4, 1), M['teal'])]
    for sgn in (1, -1):
        parts.append(plate([(580, 500), (690, 490), (684, 650), (588, 655)], 1.4, 0.6, 'carb', sgn * 15.0))
        parts.append(dknurl(600, 670, 510, 640, sgn, 16.0, 10, M['carb'], vertical=False))
        parts.append(plate([(620, 505), (655, 505), (655, 520), (620, 520)], 1.2, 0.5, 'gold', sgn * 17.2))
        GLOW.append(mat(tube_path('ge', [Vector((X(x), sgn * 15.4, Z(y))) for x, y in ((578, 500), (575, 600), (585, 660))], 0.9, M['cyan'], 6), M['cyan']))
    parts.append(plate([(565, 660), (695, 660), (695, 690), (565, 690)], 16.0, 3.0, 'gold'))
    return join('Grip', parts)
def build_magazine():
    mg = cprism('Magazine', cp([(578, 690), (684, 690), (680, 840), (580, 840)], 5), 12.0, 6.0)
    through(mg, rrect(600, 710, 660, 815, 8), ch=0.4, hw=20)
    parts = [mat(bevel(mg, 0.3, 1), M['teal'])]
    parts.append(mat(gbox('win', X(662), X(598), -10.0, 10.0, Z(817), Z(708)), M['clr']))
    parts.append(mat(gbox('spine', X(662), X(598), -2.0, 2.0, Z(817), Z(708)), M['gold']))
    for k in range(4): parts.append(mat(plathe('rd', [(X(605), 0), (X(605), 4.5), (X(655), 4.5), (X(655), 0)], 10, Z(722 + k * 24)), M['gold']))
    parts.append(plate([(570, 830), (692, 830), (692, 862), (570, 862)], 13.5, 3.0, 'teal'))
    for sgn in (1, -1): parts += dscrews([(590, 846), (672, 846)], sgn, 13.5, 1.6, M['gold'], 0.6)
    return join('Magazine', parts)
def build_stock():
    s = cprism('Stock', cp([(850, 232), (1060, 228), (1060, 520), (1000, 540), (800, 540), (800, 400), (850, 400)], 8), 17.0, 11.0)
    pw = cprism('pw', cp([(860, 245), (1050, 240), (1050, 510), (860, 520)], 8), 22.0, 9.0)
    for sgn in (1, -1):
        pocket(pw, rrect(880, 260, 955, 380, 8), 22.0, depth=3.0, sides=(sgn,), ch=0.4)
        dseams(pw, [[(865, 390), (1045, 390)], [(960, 250), (960, 505)]], sgn, 22.0, w=0.8, d=0.5)
    parts = [mat(bevel(s, 0.4, 1), M['teal']), mat(bevel(pw, 0.4, 1), M['teal'])]
    for sgn in (1, -1):
        parts.append(plate([(965, 250), (1045, 245), (1045, 505), (965, 510)], 1.0, 0.4, 'wht', sgn * 22.5))
        parts.append(plate([(860, 400), (960, 400), (960, 520), (860, 525)], 1.0, 0.4, 'wht', sgn * 22.5))
        parts.append(mat(cyl('lug', P(1020, 280), 8.0, *yy(sgn, 22.0, 25.0), 'Y', 16), M['gold']))
        parts.append(mat(cyl('lug2', P(1092, 320), 7.0, *yy(sgn, 20.5, 23.5), 'Y', 16), M['teal']))
        parts += dscrews([(878, 265), (878, 495), (1030, 490)], sgn, 22.5, 1.8, M['gold'], 0.8)
        parts.append(dknurl(805, 845, 410, 470, sgn, 17.0, 6, M['dk']))
        parts.append(mat(cyl('pin', P(960, 470), 5.0, *yy(sgn, 23.0, 24.5), 'Y', 14), M['dk']))
    bp = cprism('bp', cp([(1060, 225), (1125, 228), (1125, 520), (1060, 525)], 6), 21.0, 12.0)
    parts.append(mat(bevel(bp, 0.4, 1), M['gold']))
    for sgn in (1, -1): parts.append(plate([(1080, 240), (1115, 240), (1115, 505), (1080, 505)], 1.2, 0.5, 'carb', sgn * 21.0))
    parts.append(plate([(1118, 235), (1135, 235), (1135, 515), (1118, 515)], 18.0, 4.0, 'carb'))
    st = cprism('strap', cp([(880, 232), (950, 232), (955, 385), (885, 390)], 3), 24.0, 1.5)
    parts.append(mat(bevel(st, 0.2, 1), M['carb']))
    for sgn in (1, -1):
        parts.append(mat(tube_path('dr', [Vector((X(x), sgn * 25.5, Z(y))) for x, y in ((890, 370), (892, 400), (945, 400), (948, 370))], 2.2, M['gold'], 8), M['gold']))
    return join('Stock', parts)
TRG = [(528, 418), (545, 418), (552, 478), (536, 480)]

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Shroud'] = build_shroud(); O['Foregrip'] = build_foregrip(); O['Receiver'] = build_receiver()
    O['Optic'] = build_optic(); O['Grip'] = build_grip(); O['Magazine'] = build_magazine(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['wht'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(535, 440), 'Magazine': P3(630, 700)})

run(build_all, 'ftl')
