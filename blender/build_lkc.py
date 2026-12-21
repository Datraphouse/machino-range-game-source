# LEKTRIC C1T1 - navy + brushed-silver arc rifle with twin steel prongs, a glowing coil tube, a gold-ringed star reactor and filigree.
# Part research (same laser/energy layout as Laser Blasta - pump around a gain rod inside a resonator, power supply, cooling): the
# reactor ring = power supply, mounted in the receiver with gold end caps on the beam axis; the coil tube = pump/gain module, held in
# the silver shroud window between the reactor and the emitter ball; the twin prongs are the output electrodes bolted to the shroud
# nose. Receiver carries grip, mag (cell) well, stock and optic mount (conn_check = 0 floats).
# Identity: twin forked steel prongs with slots, cyan emitter ball, silver shroud with a long cyan coil window and pill vents, navy top
# cover + lower handguard with carbon inlay, gold reactor ring with glowing star, phoenix crest panel, carbon grip + guard loop,
# skeleton stock with carbon top + gold struts, faceted navy red-dot with gold frame.
# Ref: Legendary Grade/Lektric C1t1.jpg (levelled shear 0.12). 1280 px ~ 760 mm -> 0.6 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'lkc', 'assets_leg_lkc', 'lkc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 65, 395, 0.6
C0 = (-0.38, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.35, 0.44), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.75), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.75), C0),
         'q_front_low': (rel(1.1, -1.0, -0.4), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.4), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Shroud', 'Prongs', 'Optic', 'Core'], 'lower': ['Receiver', 'Grip', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('lkc', body='#2e3a58', dark='#1a1c20', trim='#c8a050', seed=10100, rough=0.25)
    M['nav'] = wornH('lkc_nav', '#2e3a58', '#3a3a64', metal=0.9, rough=0.22, wear='#8a98c0', edge=0.8, patch=0.4, scratch=0.3, dirt=0.12, seed=10101)
    M['sil'] = wornH('lkc_sil', '#c0c4cc', '#b0b4bc', metal=1.0, rough=0.14, wear='#eceef2', edge=0.6, seed=10102)
    M['stl'] = wornH('lkc_stl', '#7a7e86', '#6a6e76', metal=1.0, rough=0.24, wear='#c8ccd2', edge=0.9, seed=10103)
    M['gold'] = wornH('lkc_gold', '#c8a050', '#a8843a', metal=1.0, rough=0.2, wear='#f0dca0', edge=0.7, seed=10104)
    M['carb'] = wornH('lkc_carb', '#1a1c20', '#2a2c30', metal=0.3, rough=0.3, wear='#4a4e52', wear_metal=0.0, edge=0.5, seed=10105)
    M['dk'] = wornH('lkc_dk', '#1c1f24', '#16181c', metal=0.9, rough=0.3, wear='#6a7078', edge=0.9, seed=10106)
    energy('cyan', '#30f0e0', 2.5)

GLOW = []
ZB = Z(395)
def scroll(pts, sgn, y, m, r=0.45): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
def build_prongs():
    parts = []
    for (pts, slot) in (([(65, 315), (90, 300), (290, 285), (330, 300), (330, 350), (200, 345), (130, 345), (70, 340)], rrect(195, 305, 290, 322, 6)),
                        ([(65, 425), (130, 418), (330, 420), (330, 480), (290, 495), (90, 470), (70, 455)], rrect(195, 465, 290, 480, 6))):
        p = cprism('pr', cp(pts, 6), 9.0, 6.0)
        through(p, slot, ch=0.4, hw=30)
        parts.append(mat(bevel(p, 0.3, 1), M['stl']))
    for sgn in (1, -1):
        for z in (320, 450): parts.append(mat(gbox('pg', X(250), X(120), *yy(sgn, 8.5, 10.0), Z(z + 4), Z(z - 4)), M['dk']))
    for sgn in (1, -1):
        for x in range(110, 320, 26):
            for (za, zb) in ((300, 312), (458, 470)):
                parts.append(mat(gbox('pn', X(x + 8), X(x), *yy(sgn, 8.5, 10.2), Z(zb), Z(za)), M['dk']))
    for (pts, hw) in (([(120, 295), (300, 285), (320, 300), (130, 305)], 6.0), ([(120, 480), (300, 488), (320, 475), (130, 470)], 6.0)):
        st = cprism('pst', cp(pts, 3), hw, 1.5)
        parts.append(mat(bevel(st, 0.2, 1), M['stl']))
    for (y0, hw) in ((282, 4.0),):
        st = cprism('pt2', cp([(150, y0 + 8), (290, y0), (300, y0 + 6), (155, y0 + 14)], 2), hw, 1.0)
        parts.append(mat(bevel(st, 0.2, 1), M['stl']))
    pr = join('Prongs', parts)
    return pr
def build_shroud():
    s = cprism('Shroud', cp([(280, 270), (360, 255), (780, 300), (800, 330), (800, 470), (760, 540), (320, 520), (280, 470)], 10), 11.0, 8.0)
    sb3 = sband('sb3', cp([(280, 270), (360, 255), (780, 300), (800, 330), (800, 470), (760, 540), (320, 520), (280, 470)], 10), 16.0, 9.0, 300, 495)
    through(sb3, rrect(360, 355, 640, 440, 18), ch=0.6, hw=40)
    for x in range(300, 790, 28):
        for (ya, yb) in ((305, 348), (447, 490)): pocket(sb3, rrect(x, ya, x + 8, yb, 3), 16.0, depth=2.5, sides=(1, -1), ch=0.3)
    through(s, rrect(360, 355, 640, 440, 18), ch=0.6, hw=40)
    for sgn in (1, -1): pocket(s, rrect(650, 375, 720, 420, 8), 20.0, depth=4.0, sides=(sgn,), ch=0.4)
    parts = [mat(bevel(s, 0.4, 1), M['sil']), mat(bevel(sb3, 0.3, 1), M['sil'])]
    for sgn in (1, -1):
        fr = cprism('fr', cp([(340, 340), (660, 338), (660, 457), (340, 457)], 8), 1.6, 0.6, sgn * 16.8)
        through(fr, rrect(360, 355, 640, 440, 18), ch=0.3, hw=40)
        parts.append(mat(bevel(fr, 0.2, 1), M['sil']))
        sb = cprism('sb', cp([(300, 300), (760, 320), (760, 340), (300, 330)], 4), 1.4, 0.5, sgn * 16.6)
        parts.append(mat(bevel(sb, 0.2, 1), M['stl']))
    for x in range(370, 760, 40):
        parts.append(mat(gbox('rib', X(x + 10), X(x), -8.0, 8.0, Z(262) if x < 600 else Z(250), Z(215) if x > 560 else Z(235)), M['nav']))
    tc = cprism('top', cp([(350, 260), (600, 220), (760, 225), (790, 300), (760, 322), (400, 310)], 10), 10.0, 7.0)
    parts.append(mat(bevel(tc, 0.4, 1), M['nav']))
    for x in range(340, 740, 36):
        parts.append(mat(gbox('brib', X(x + 12), X(x), -8.0, 8.0, Z(570), Z(555)), M['dk']))
    hg = cprism('hg', cp([(310, 495), (740, 480), (760, 520), (740, 560), (330, 565)], 8), 11.0, 7.0)
    parts.append(mat(bevel(hg, 0.4, 1), M['nav']))
    parts.append(mat(plathe('tube', [(X(350), 0), (X(350), 20.0), (X(660), 20.0), (X(660), 0)], 20, ZB), M['dk']))
    GLOW.append(mat(plathe('beam', [(X(365), 0), (X(365), 8.0), (X(630), 8.0), (X(630), 0)], 14, ZB), M['cyan']))
    for k in range(9):
        x = 420 + k * 26
        GLOW.append(mat(plathe('cl', [(X(x), 0), (X(x), 21.5), (X(x + 9), 21.5), (X(x + 9), 0)], 20, ZB), M['cyan']))
    for sgn in (1, -1):
        parts.append(plate([(400, 505), (720, 500), (720, 535), (400, 545)], 1.0, 0.4, 'carb', sgn * 11.0))
        parts.append(dknurl(410, 710, 508, 538, sgn, 12.0, 16, M['carb']))
        for (x, z) in ((435, 328), (460, 330), (440, 463), (465, 461)):
            parts.append(mat(cyl('pv', P(x, z), 3.0, *yy(sgn, 14.5, 17.0), 'Y', 10), M['dk']))
        parts.append(scroll([(320, 520), (360, 510), (390, 520), (420, 508)], sgn, 11.2, M['gold']))
        parts.append(scroll([(650, 500), (690, 495), (720, 510), (740, 525)], sgn, 11.2, M['gold']))
        parts += dscrews([(320, 300), (770, 450)], sgn, 16.0, 2.0, M['dk'], 0.7)
    parts.append(mat(plathe('emit', [(X(220), 0), (X(220), 18.0), (X(232), 26.0), (X(300), 26.0), (X(300), 0)], 20, ZB), M['dk']))
    GLOW.append(mat(plathe('eb', [(X(215), 0), (X(215), 14.0), (X(228), 20.0), (X(240), 14.0), (X(240), 0)], 20, ZB), M['cyan']))
    parts.append(mat(gbox('nk', X(340), X(290), -10.0, 10.0, Z(430), Z(355)), M['dk']))
    for (pts, hw) in (([(380, 250), (600, 214), (760, 219), (760, 230), (600, 226), (380, 262)], 6.0), ([(450, 236), (600, 208), (720, 212), (720, 220), (600, 218), (450, 246)], 3.5)):
        st = cprism('tst', cp(pts, 4), hw, 1.5)
        parts.append(mat(bevel(st, 0.2, 1), M['nav']))
    for sgn in (1, -1):
        for x in range(340, 740, 30):
            parts.append(mat(gbox('hr', X(x + 8), X(x), *yy(sgn, 10.5, 12.6), Z(560), Z(545)), M['dk']))
        for x in range(300, 780, 32):
            parts.append(mat(gbox('sr', X(x + 6), X(x), *yy(sgn, 15.5, 17.2), Z(478), Z(462)), M['stl']))
    tb = sband('tb', cp([(350, 260), (600, 220), (760, 225), (790, 300), (760, 322), (400, 310)], 10), 13.0, 7.0, 255, 300)
    parts.append(mat(bevel(tb, 0.3, 1), M['nav']))
    hb = sband('hb', cp([(310, 495), (740, 480), (760, 520), (740, 560), (330, 565)], 8), 13.5, 6.0, 470, 545)
    parts.append(mat(bevel(hb, 0.3, 1), M['nav']))
    for sgn in (1, -1):
        np_ = cprism('np', cp([(665, 335), (790, 335), (790, 465), (665, 465)], 6), 1.6, 0.6, sgn * 17.0)
        parts.append(mat(bevel(np_, 0.2, 1), M['sil']))
        np2 = cprism('np2', cp([(690, 360), (770, 360), (770, 440), (690, 440)], 6), 1.2, 0.5, sgn * 19.0)
        parts.append(mat(bevel(np2, 0.2, 1), M['stl']))
    return join('Shroud', parts)
RCZ = Z(400)
def build_core():
    rg = plathe('Core', [(X(840 + 40), 70.0 * MMPX * 0 + 44.0), (X(840 + 40), 54.0), (X(840 - 40), 54.0), (X(840 - 40), 44.0)], 36, RCZ)
    for v in rg.data.vertices:                                                            # turn the lathe ring to face +Y (disc in XZ)
        x, y, z = v.co.x - X(840), v.co.y, v.co.z - RCZ
        v.co.x, v.co.y, v.co.z = X(850) + y, x * 0.45, RCZ + z
    parts = [mat(bevel(rg, 0.3, 1), M['gold'])]
    parts.append(mat(cyl('dsc', P(850, 400), 46.0, -9.0, 9.0, 'Y', 36), M['dk']))
    parts.append(mat(cyl('ds2', P(850, 400), 40.0, -14.0, 14.0, 'Y', 36), M['dk']))
    parts.append(mat(cyl('ds3', P(850, 400), 50.0, -5.0, 5.0, 'Y', 36), M['gold']))
    for sgn in (1, -1):
        GLOW.append(mat(cyl('glo', P(850, 400), 40.0, *yy(sgn, 14.0, 15.0), 'Y', 36), M['cyan']))
        pts = [(850 + 70 * cos(pi / 2 + k * 4 * pi / 5) / 1.0, 400 - 70 * sin(pi / 2 + k * 4 * pi / 5)) for k in range(6)]
        parts.append(mat(tube_path('star', [Vector((X(x), sgn * 15.6, Z(y))) for x, y in pts], 1.6, M['gold'], 6), M['gold']))
        parts.append(mat(tube_path('hx', [Vector((X(850 + 72 * cos(k * pi / 3)), sgn * 15.6, Z(400 + 72 * sin(k * pi / 3)))) for k in range(7)], 1.4, M['gold'], 6), M['gold']))
    for (a, b) in ((705, 775), (910, 945)): parts.append(mat(plathe('cap', [(X(a), 0), (X(a), 18.0), (X(b), 18.0), (X(b), 0)], 24, RCZ), M['gold']))
    return join('Core', parts)
def build_receiver():
    r = cprism('Receiver', cp([(780, 275), (950, 250), (1040, 300), (1045, 440), (960, 445), (935, 600), (1100, 600), (1110, 660), (920, 700), (800, 700), (790, 520)], 8), 9.0, 6.5)
    rb2 = sband('rb2', cp([(780, 275), (950, 250), (1040, 300), (1045, 440), (960, 445), (935, 600), (1100, 600), (1110, 660), (920, 700), (800, 700), (790, 520)], 8), 14.0, 8.0, 330, 470)
    through(rb2, rrect(930, 462, 1000, 570, 14), ch=0.5, hw=40)
    through(rb2, rrect(790, 345, 905, 455, 40), ch=0.5, hw=40)
    for x in range(915, 1040, 26): pocket(rb2, rrect(x, 335, x + 8, 465, 3), 14.0, depth=2.5, sides=(1, -1), ch=0.3)
    through(r, rrect(930, 462, 1000, 570, 14), ch=0.5, hw=40)
    through(r, cprism('cw', cp([(850, 400)], 1), 1, 0.1) if False else rrect(790, 345, 905, 455, 40), ch=0.5, hw=40)
    parts = [mat(bevel(r, 0.4, 1), M['nav']), mat(bevel(rb2, 0.3, 1), M['nav'])]
    for sgn in (1, -1):
        cr = cprism('cr', cp([(805, 520), (915, 520), (915, 690), (840, 690), (805, 650)], 6), 1.2, 0.5, sgn * 9.4)
        parts.append(mat(bevel(cr, 0.2, 1), M['nav']))
        bird = [(860, 560), (875, 590), (905, 570), (885, 610), (870, 650), (860, 665), (850, 650), (835, 610), (815, 570), (845, 590)]
        parts.append(flat(bird, sgn, 10.6, 0.6, M['gold']))
        parts += dstamp(['AETHERINS'], 860, 540, sgn, 10.6, 30.0, M['gold'])
        parts.append(scroll([(920, 330), (980, 340), (1020, 370), (990, 420), (1030, 440)], sgn, 14.2, M['gold']))
        parts.append(scroll([(925, 640), (960, 670), (1000, 660), (1060, 640)], sgn, 9.2, M['gold']))
        parts.append(mat(cyl('sel', P(1022, 425), 6.0, *yy(sgn, 13.0, 18.0), 'Y', 12), M['sil']))
        parts += dscrews([(825, 352)], sgn, 14.0, 2.0, M['dk'], 0.7)
    rb = cprism('rb', cp([(800, 290), (1035, 305), (1035, 345), (800, 335)], 6), 12.0, 5.0)
    parts.append(mat(bevel(rb, 0.3, 1), M['nav']))
    for sgn in (1, -1):
        up = cprism('up', cp([(930, 300), (1035, 310), (1040, 430), (930, 435)], 8), 1.6, 0.6, sgn * 14.6)
        parts.append(mat(bevel(up, 0.2, 1), M['nav']))
        lp = cprism('lp', cp([(935, 605), (1100, 605), (1105, 655), (940, 660)], 6), 1.4, 0.5, sgn * 9.5)
        parts.append(mat(bevel(lp, 0.2, 1), M['nav']))
    for (y0, hw) in ((298, 10.0), (292, 7.0)):
        st = cprism('rst', cp([(800, y0 + 6), (950, y0 - 22), (965, y0 - 18), (815, y0 + 12)], 2), hw, 1.0)
        parts.append(mat(bevel(st, 0.2, 1), M['nav']))
    rs = cprism('rs', cp([(955, 272), (1030, 280), (1042, 330), (965, 325)], 6), 12.0, 3.5)
    through(rs, rrect(968, 285, 1025, 312, 8), ch=0.4, hw=20)
    parts.append(mat(bevel(rs, 0.3, 1), M['nav']))
    return join('Receiver', parts)
def build_grip():
    g = cprism('Grip', cp([(990, 455), (1060, 455), (1110, 620), (1060, 640), (1000, 560)], 8), 10.0, 7.0)
    parts = [mat(bevel(g, 0.4, 1), M['nav'])]
    for sgn in (1, -1):
        parts.append(plate([(1020, 480), (1060, 480), (1095, 610), (1060, 620)], 1.0, 0.4, 'carb', sgn * 10.0))
        parts.append(dknurl(1035, 1085, 500, 600, sgn, 11.0, 12, M['carb'], vertical=False))
    return join('Grip', parts)
def build_magazine():
    m = cprism('Magazine', cp([(725, 600), (805, 600), (895, 690), (890, 760), (722, 735)], 6), 9.0, 6.0)
    for x in range(745, 880, 24): pocket(m, rrect(x, 615, x + 8, 720, 3), 9.0, depth=2.0, sides=(1, -1), ch=0.3)
    parts = [mat(bevel(m, 0.3, 1), M['nav'])]
    parts.append(plate([(720, 725), (895, 750), (893, 770), (718, 745)], 9.5, 3.0, 'sil'))
    for sgn in (1, -1): parts.append(mat(gbox('ln', X(830), X(822), *yy(sgn, 8.7, 10.1), Z(720), Z(640)), M['dk']))
    return join('Magazine', parts)
def build_stock():
    s = cprism('Stock', cp([(1040, 310), (1300, 305), (1340, 325), (1330, 570), (1290, 580), (1270, 560), (1200, 470), (1045, 440)], 8), 8.0, 5.5)
    sb2 = sband('sb2', cp([(1040, 310), (1300, 305), (1340, 325), (1330, 570), (1290, 580), (1270, 560), (1200, 470), (1045, 440)], 8), 13.0, 7.0, 350, 545)
    cut(sb2, cprism('sh2', cp([(1172, 425), (1278, 425), (1282, 545)], 10), 40.0, 0.5))
    for x in range(1050, 1300, 26): pocket(sb2, rrect(x, 352, x + 8, 418, 3), 13.0, depth=2.5, sides=(1, -1), ch=0.3)
    through(s, cprism('sh', cp([(1175, 430), (1275, 430), (1280, 545)], 10), 40.0, 0.5), ch=0.0, hw=0) if False else cut(s, cprism('sh', cp([(1172, 425), (1278, 425), (1282, 545)], 10), 40.0, 0.5))
    parts = [mat(bevel(s, 0.4, 1), M['nav']), mat(bevel(sb2, 0.3, 1), M['nav'])]
    ck = cprism('ck', cp([(1080, 305), (1310, 302), (1325, 330), (1095, 345)], 6), 9.0, 4.0)
    ck.location.z += 0.0
    parts.append(mat(bevel(ck, 0.3, 1), M['carb']))
    for x in range(810, 1030, 30): parts.append(mat(gbox('rtr', X(x + 10), X(x), -9.0, 9.0, Z(290), Z(300) if x > 940 else Z(270)), M['dk']))
    for sgn in (1, -1):
        for st in ([(1160, 350), (1190, 350), (1190, 360), (1160, 360)], [(1250, 385), (1300, 385), (1300, 398), (1250, 398)]):
            parts.append(flat(st, sgn, 13.0, 0.7, M['gold']))
        parts.append(plate([(1060, 400), (1250, 395), (1250, 412), (1060, 418)], 1.0, 0.4, 'carb', sgn * 13.0))
    for sgn in (1, -1):
        for x in range(1060, 1300, 30):
            parts.append(mat(gbox('kr', X(x + 8), X(x), *yy(sgn, 12.5, 14.2), Z(380), Z(360)), M['carb']))
    for (y0, hw) in ((300, 6.5), (295, 4.0), (290, 2.0)):
        st = cprism('sst', cp([(1100, y0), (1290, y0 - 2), (1295, y0 + 8), (1105, y0 + 10)], 2), hw, 1.0)
        parts.append(mat(bevel(st, 0.2, 1), M['carb']))
    for (y0, hw) in ((565, 7.0), (572, 4.5)):
        st = cprism('sbt', cp([(1290, y0), (1325, y0), (1325, y0 + 10), (1290, y0 + 10)], 2), hw, 1.0)
        parts.append(mat(bevel(st, 0.2, 1), M['nav']))
    for sgn in (1, -1):
        rp = cprism('rp', cp([(1285, 330), (1325, 330), (1322, 520), (1290, 515)], 6), 1.6, 0.6, sgn * 13.6)
        parts.append(mat(bevel(rp, 0.2, 1), M['nav']))
    parts.append(plate([(1322, 320), (1342, 325), (1333, 570), (1315, 575)], 16.0, 3.0, 'gold'))
    return join('Stock', parts)
def build_optic():
    m = cprism('Optic', cp([(800, 228), (985, 240), (985, 255), (800, 250)], 3), 9.0, 3.0)
    parts = [mat(bevel(m, 0.3, 1), M['gold'])]
    hd = cprism('hd', cp([(770, 185), (800, 130), (910, 125), (955, 180), (950, 232), (780, 230)], 10), 11.0, 7.0)
    through(hd, rrect(790, 140, 900, 220, 20), ch=0.4, hw=40)
    parts.append(mat(bevel(hd, 0.4, 1), M['nav']))
    for sgn in (1, -1):
        parts.append(mat(tube_path('gf', [Vector((X(x), sgn * 11.2, Z(y))) for x, y in ((780, 180), (805, 135), (905, 130), (950, 182), (945, 228), (785, 225), (780, 180))], 1.0, M['gold'], 6), M['gold']))
        parts.append(mat(cyl('kn', P(915, 222), 6.0, *yy(sgn, 10.0, 13.5), 'Y', 14), M['dk']))
    GLOW.append(mat(gbox('gl', X(898), X(792), -1.0, 1.0, Z(218), Z(142)), M['cyan']))
    return join('Optic', parts)
TRG = [(955, 450), (972, 450), (975, 525), (958, 528)]

def build_all():
    materials()
    O = {}
    O['Prongs'] = build_prongs(); O['Shroud'] = build_shroud(); O['Core'] = build_core(); O['Receiver'] = build_receiver()
    O['Grip'] = build_grip(); O['Magazine'] = build_magazine(); O['Stock'] = build_stock(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['sil'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(960, 470), 'Magazine': P3(800, 605)})

run(build_all, 'lkc')
