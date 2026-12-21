# MARCHING TO DAETH - "Chrono-Armory" clockwork SMG: indigo receiver with carbon inlays and engraved top cover, exposed clockwork
# chamber (spring coil, brass gears, glowing core) in a side window, gear/clock badge plate, CHRONO-ARMORY stamp, bronze-framed carbon
# pistol grip, angled carbon fore-grip, translucent cyan-lit magazine in the grip, cyan-lit flash hider, front sight block, rear ring
# sight, top rail, collapsing skeleton stock with bronze rods.
# Part research (compact SMG / PDW): short barrel inside a front trunnion with a sight tower, a top Picatinny rail over the upper
# receiver, charging handle on the side, magazine fed through the pistol grip (MP7/Uzi layout), angled fore-grip, telescoping stock
# on twin guide rods locked by a latch; sling loop under the trunnion. Every part touches its neighbour (conn_check = 0).
# Ref: Legendary Grade/Marching To Daeth.jpg (faces left, levelled shear 0.1). 1150 px ~ 600 mm -> 0.52 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'mtd', 'assets_leg_mtd', 'mtd.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 140, 245, 0.52
C0 = (-0.3, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.7, 0.0), C0), 'hero': (rel(0.95, 1.15, 0.4), C0),
         'q_front_hi': (rel(0.95, 0.8, 0.65), C0), 'q_rear_hi': (rel(-0.95, 0.8, 0.65), C0),
         'q_front_low': (rel(0.95, -0.85, -0.35), C0), 'q_rear_right': (rel(-0.95, -0.95, 0.35), C0),
         'front': (rel(1.7, 0.0, 0.0), C0), 'rear': (rel(-1.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.7), C0), 'under': (rel(0.0, 0.001, -1.7), C0)}
GROUPS = {'upper': ['Receiver', 'Muzzle', 'Chamber', 'Sights'], 'lower': ['Grip', 'Fore', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['ind'] = wornH('mtd_ind', '#2a2e5a', '#3a2a5a', metal=0.9, rough=0.22, wear='#8a90c0', edge=0.6, patch=0.5, scratch=0.3, seed=10301)
    M['carb'] = wornH('mtd_carb', '#1c1e26', '#26242c', metal=0.3, rough=0.4, wear='#50546a', edge=0.4, seed=10302)
    M['brz'] = wornH('mtd_brz', '#a07848', '#8a6a40', metal=1.0, rough=0.25, wear='#e0c090', edge=0.6, patch=0.4, seed=10303)
    M['gold'] = wornH('mtd_gold', '#c8a050', '#b89040', metal=1.0, rough=0.2, wear='#f0dca0', edge=0.5, seed=10304)
    M['stl'] = wornH('mtd_stl', '#9aa0aa', '#8a909a', metal=1.0, rough=0.25, wear='#e0e4ea', edge=0.5, seed=10305)
    M['dk'] = wornH('mtd_dk', '#14141c', '#101018', metal=0.7, rough=0.4, wear='#50505a', edge=0.7, seed=10306)
    M['glass'] = wornH('mtd_gl', '#2a6a70', '#20585e', metal=0.2, rough=0.1, wear='#80c0c8', edge=0.2, seed=10307)
    energy('cyan', '#30f0e0', 2.4)

GLOW = []
def scroll(pts, sgn, y, m, r=0.45): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
BZ = 245
REC = [(250, 140), (330, 125), (820, 150), (980, 185), (1000, 230), (990, 345), (900, 350), (870, 330), (720, 340), (560, 375), (380, 365), (300, 400), (260, 395), (250, 300)]
def build_receiver():
    r = cprism('Receiver', cp(REC, 10), 10.0, 7.0)
    through(r, rrect(690, 225, 900, 268, 10), ch=0.5, hw=30)
    through(r, cp([(580, 345), (700, 345), (710, 405), (640, 420), (590, 400)], 8), ch=0.5, hw=30)
    parts = [mat(bevel(r, 0.4, 1), M['ind'])]
    tb = sband('tb', cp(REC, 10), 14.0, 9.0, 160, 300)
    tb2 = sband('tb2', cp(REC, 10), 18.0, 10.0, 180, 255)
    through(tb2, rrect(370, 185, 640, 245, 14), ch=0.5, hw=30)
    through(tb2, rrect(690, 225, 900, 268, 10), ch=0.5, hw=30)
    for x in range(660, 960, 30): pocket(tb2, rrect(x, 190, x + 10, 215, 3), 18.0, depth=2.0, sides=(1, -1), ch=0.3)
    parts.append(mat(bevel(tb2, 2.0, 1), M['ind']))
    through(tb, rrect(370, 185, 640, 245, 14), ch=0.5, hw=30)
    through(tb, rrect(690, 225, 900, 268, 10), ch=0.5, hw=30)
    for x in range(660, 960, 24): pocket(tb, rrect(x, 270, x + 10, 295, 3), 15.0, depth=2.0, sides=(1, -1), ch=0.3)
    parts.append(mat(bevel(tb, 2.0, 1), M['ind']))
    for sgn in (1, -1):
        ci = cprism('ci', cp([(450, 160), (800, 160), (830, 190), (700, 250), (450, 250)], 6), 1.0, 0.4, sgn * 17.8)
        parts.append(mat(bevel(ci, 0.2, 1), M['carb']))
        for pts in (((460, 170), (560, 170), (600, 200), (680, 200)), ((620, 245), (700, 210), (790, 180)), ((470, 235), (520, 210), (560, 230))):
            parts.append(scroll(list(pts), sgn, 19.0, M['gold']))
        bp = cprism('bp', cp([(445, 255), (555, 255), (555, 330), (445, 330)], 10), 4.0, 1.2, sgn * 15.0)
        parts.append(mat(bevel(bp, 0.3, 1), M['brz']))
        for (x, y) in ((478, 295), (522, 295)):
            parts.append(mat(cyl('gb', P(x, y), 12.0, *yy(sgn, 19.0, 20.5), 'Y', 10), M['dk']))
            parts.append(mat(cyl('gb2', P(x, y), 8.0, *yy(sgn, 20.0, 21.4), 'Y', 10), M['gold']))
        GLOW.append(mat(gbox('bg', X(545), X(455), *yy(sgn, 18.8, 19.8), Z(270), Z(262)), M['cyan']))
        parts += dstamp(['CHRONO-ARMORY', 'CAL. 9MM REP.', 'SERIAL: CR-K77'], 690, 290, sgn, 10.0, 55.0, M['gold'])
        lg = cprism('lg', cp([(625, 285), (675, 285), (675, 330), (625, 330)], 3), 0.8, 0.3, sgn * 10.0)
        parts.append(mat(bevel(lg, 0.1, 1), M['gold']))
        rp = cprism('rp', cp([(800, 190), (970, 190), (990, 230), (830, 235)], 8), 1.6, 0.6, sgn * 18.0)
        parts.append(mat(bevel(rp, 0.3, 1), M['brz']))
        parts += dscrews([(930, 210), (395, 285), (300, 290)], sgn, 14.0, 1.8, M['stl'], 0.5)
        ch = cprism('chh', cp([(930, 290), (970, 290), (970, 305), (930, 305)], 2), 5.0, 1.0, sgn * 18.0)
        parts.append(mat(bevel(ch, 0.2, 1), M['brz']))
    for x in range(270, 560, 26):
        for sgn in (1, -1): parts.append(mat(gbox('lr', X(x + 10), X(x), *yy(sgn, 9.0, 11.5), Z(355), Z(310)), M['dk']))
    for (y0, hw) in ((340, 12.5), (350, 11.0)):
        st = cprism('lst', cp([(300, y0), (560, y0 + 5), (560, y0 + 12), (300, y0 + 8)], 2), hw, 1.0)
        parts.append(mat(bevel(st, 0.2, 1), M['ind']))
    for sgn in (1, -1):
        for (x0, x1, y0, y1, d, m) in ((330, 440, 260, 300, 15.6, M['carb']), (340, 430, 268, 292, 16.8, M['ind']), (570, 660, 255, 280, 15.6, M['carb']), (580, 650, 260, 275, 16.8, M['gold'])):
            pl = cprism('lp', cp([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 3), 1.2, 0.4, sgn * d)
            parts.append(mat(bevel(pl, 0.15, 1), m))
    for x in range(400, 650, 22):
        pocket(r, rrect(x, 250, x + 8, 270, 2), 10.0, depth=1.5, sides=(1, -1), ch=0.3) if False else None
    for sgn in (1, -1):
        for x in range(260, 340, 16): parts.append(mat(gbox('fr', X(x + 8), X(x), *yy(sgn, 13.0, 15.5), Z(300), Z(215)), M['dk']))
    tg = cprism('tg', cp([(580, 360), (720, 360), (720, 440), (700, 445), (700, 372), (580, 372)], 3), 5.0, 1.0)
    parts.append(mat(bevel(tg, 0.2, 1), M['ind']))
    loop = cprism('sling', cp([(250, 355), (275, 355), (275, 400), (250, 400)], 4), 3.0, 1.0)
    through(loop, rrect(255, 365, 270, 392, 4), ch=0.2, hw=20)
    parts.append(mat(bevel(loop, 0.2, 1), M['dk']))
    return join('Receiver', parts)
def build_chamber():
    parts = []
    parts.append(mat(plathe('spring', [(X(380), 0), (X(380), 16.0), (X(470), 16.0), (X(470), 0)], 16, Z(213)), M['carb']))
    for k in range(6): parts.append(mat(plathe('coil', [(X(380 + k * 15), 0), (X(380 + k * 15), 17.5), (X(386 + k * 15), 17.5), (X(386 + k * 15), 0)], 16, Z(213)), M['stl']))
    parts.append(mat(gearmesh('g1', P(520, 213), 22.0, 12, 4.0, -12.0, 12.0), M['gold']) if 'gearmesh' in globals() else mat(cyl('g1', P(520, 213), 22.0, -12.0, 12.0, 'Y', 12), M['gold']))
    parts.append(mat(plathe('drum', [(X(540), 0), (X(540), 18.0), (X(620), 18.0), (X(620), 0)], 16, Z(213)), M['stl']))
    for k in range(4): parts.append(mat(plathe('dr', [(X(548 + k * 18), 0), (X(548 + k * 18), 19.5), (X(554 + k * 18), 19.5), (X(554 + k * 18), 0)], 16, Z(213)), M['dk']))
    GLOW.append(mat(plathe('cg', [(X(372), 0), (X(372), 12.0), (X(381), 12.0), (X(381), 0)], 12, Z(213)), M['cyan']))
    for sgn in (1, -1):
        parts.append(mat(cyl('gw', P(745, 245), 16.0, *yy(sgn, 2.0, 10.0), 'Y', 12), M['gold']))
        parts.append(mat(cyl('gw2', P(720, 255), 11.0, *yy(sgn, 2.0, 10.0), 'Y', 10), M['brz']))
    parts.append(mat(gbox('gax', X(760), X(705), -10.0, 10.0, Z(258), Z(242)), M['dk']))
    GLOW.append(mat(gbox('tube', X(895), X(780), -4.0, 4.0, Z(250), Z(242)), M['cyan']))
    parts.append(mat(gbox('tb2', X(900), X(775), -3.0, 3.0, Z(254), Z(238)), M['glass']))
    return join('Chamber', parts)
def build_muzzle():
    parts = [mat(plathe('Muzzle', [(X(140), 0), (X(140), 20.0), (X(150), 30.0), (X(240), 30.0), (X(250), 18.0), (X(255), 0)], 24, Z(BZ)), M['ind'])]
    for x in (165, 195, 225):
        parts.append(mat(plathe('mr', [(X(x), 0), (X(x), 31.5), (X(x + 8), 31.5), (X(x + 8), 0)], 24, Z(BZ)), M['dk']))
    for sgn in (1, -1): GLOW.append(mat(gbox('mg', X(232), X(175), *yy(sgn, 20.0, 30.0), Z(BZ + 6), Z(BZ - 6)), M['cyan']))
    return join('Muzzle', parts)
def build_sights():
    parts = [mat(bevel(cprism('rail', cp([(380, 130), (830, 152), (830, 165), (380, 143)], 2), 10.0, 2.0), 0.2, 1), M['ind'])]
    for x in range(400, 820, 50): parts.append(mat(gbox('rt', X(x + 25), X(x), -10.5, 10.5, Z(136 + (x - 380) * 0.05), Z(126 + (x - 380) * 0.05)), M['dk']))
    fs = cprism('fs', cp([(255, 140), (325, 120), (330, 200), (260, 210)], 4), 11.0, 3.0)
    parts.append(mat(bevel(fs, 0.3, 1), M['ind']))
    rs = cprism('rs', cp([(720, 152), (790, 152), (785, 100), (770, 85), (740, 85), (725, 100)], 4), 5.0, 1.5)
    through(rs, rrect(738, 96, 772, 130, 15), ch=0.3, hw=20)
    parts.append(mat(bevel(rs, 0.2, 1), M['dk']))
    parts.append(mat(cyl('knob', P(797, 140), 10.0, -10.0, 10.0, 'Z', 16) if False else plathe('kn', [(X(790), 0), (X(790), 9.0), (X(806), 9.0), (X(806), 0)], 12, Z(140)), M['brz']))
    hr = cprism('hr', cp([(865, 160), (955, 160), (955, 178), (865, 178)], 2), 9.0, 1.5)
    parts.append(mat(bevel(hr, 0.2, 1), M['dk']))
    return join('Sights', parts)
GRIP = [(770, 320), (850, 305), (865, 330), (860, 545), (720, 555), (740, 420)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 15.0, 8.0)
    parts = [mat(bevel(g, 0.4, 1), M['brz'])]
    gb = sband('gb', cp(GRIP, 10), 18.0, 11.0, 330, 520)
    parts.append(mat(bevel(gb, 2.0, 1), M['brz']))
    for sgn in (1, -1):
        ip = cprism('ip', cp([(790, 340), (845, 330), (848, 520), (745, 525), (765, 420)], 8), 1.4, 0.5, sgn * 18.0)
        parts.append(mat(bevel(ip, 0.2, 1), M['carb']))
        parts += dscrews([(835, 440)], sgn, 19.4, 1.6, M['stl'], 0.4)
    fl = cprism('flare', cp([(715, 540), (865, 535), (865, 560), (720, 570)], 3), 17.0, 4.0)
    parts.append(mat(bevel(fl, 0.3, 1), M['brz']))
    return join('Grip', parts)
FORE = [(370, 365), (520, 370), (550, 400), (595, 545), (590, 560), (500, 605), (475, 590), (400, 420)]
def build_fore():
    f = cprism('Fore', cp(FORE, 10), 13.0, 8.0)
    parts = [mat(bevel(f, 0.4, 1), M['brz'])]
    fb = sband('fb', cp(FORE, 10), 16.0, 10.0, 420, 560)
    parts.append(mat(bevel(fb, 2.0, 1), M['brz']))
    for sgn in (1, -1):
        ip = cprism('ip', cp([(405, 420), (520, 420), (575, 545), (500, 590), (480, 575)], 8), 1.4, 0.5, sgn * 16.0)
        parts.append(mat(bevel(ip, 0.2, 1), M['carb']))
        parts += dscrews([(548, 520)], sgn, 17.4, 1.6, M['stl'], 0.4)
    return join('Fore', parts)
def build_mag():
    m = cprism('Magazine', cp([(745, 555), (840, 555), (838, 745), (742, 745)], 4), 11.0, 4.0)
    parts = [mat(bevel(m, 2.0, 1), M['glass'])]
    for sgn in (1, -1):
        GLOW.append(mat(gbox('mg', X(825), X(790), *yy(sgn, 8.0, 11.4), Z(720), Z(580)), M['cyan']))
        for z in range(585, 735, 16): parts.append(mat(gbox('mr', X(842), X(740), *yy(sgn, 10.0, 12.0), Z(z + 5), Z(z)), M['dk']))
    bp = cprism('bp', cp([(738, 740), (845, 740), (840, 772), (742, 772)], 3), 13.0, 3.0)
    parts.append(mat(bevel(bp, 0.3, 1), M['dk']))
    return join('Magazine', parts)
def build_stock():
    parts = []
    for (z, m) in ((290, M['brz']), (320, M['brz'])): parts.append(mat(plathe('rod', [(X(990), 0), (X(990), 5.0), (X(1215), 5.0), (X(1215), 0)], 12, Z(z)), m))
    hub = cprism('Stock', cp([(985, 200), (1110, 225), (1110, 350), (985, 350)], 8), 15.0, 8.0)
    pocket(hub, rrect(1000, 250, 1095, 330, 8), 15.0, depth=2.5, sides=(1, -1), ch=0.4)
    for x in range(1005, 1090, 14): pocket(hub, rrect(x, 210, x + 7, 240, 2), 15.0, depth=2.0, sides=(1, -1), ch=0.3)
    parts.append(mat(bevel(hub, 2.0, 1), M['carb']))
    cheek = cprism('cheek', cp([(1110, 235), (1240, 235), (1255, 270), (1110, 275)], 8), 9.0, 4.0)
    parts.append(mat(bevel(cheek, 0.4, 1), M['carb']))
    cr = cprism('cr', cp([(1110, 225), (1240, 228), (1240, 238), (1110, 236)], 2), 10.0, 2.0)
    parts.append(mat(bevel(cr, 0.2, 1), M['brz']))
    bp = cprism('butt', cp([(1205, 240), (1265, 245), (1280, 270), (1270, 450), (1210, 450), (1200, 420)], 8), 8.0, 4.0)
    through(bp, cp([(1220, 300), (1250, 290), (1255, 400), (1225, 405)], 6), ch=0.4, hw=30)
    parts.append(mat(bevel(bp, 0.4, 1), M['ind']))
    for sgn in (1, -1):
        parts.append(mat(gbox('latch', X(970), X(925), *yy(sgn, 14.0, 17.0), Z(305), Z(285)), M['gold']))
        parts += dscrews([(1100, 290)], sgn, 12.5, 1.6, M['stl'], 0.4)
    for x in range(1125, 1235, 16):
        for sgn in (1, -1): parts.append(mat(gbox('cr2', X(x + 7), X(x), *yy(sgn, 8.0, 10.2), Z(272), Z(240)), M['dk']))
    for (y0, hw) in ((250, 10.0), (262, 11.5), (274, 13.0)):
        st = cprism('cst', cp([(1120, y0), (1235, y0), (1235, y0 + 8), (1120, y0 + 8)], 2), hw, 1.5)
        parts.append(mat(bevel(st, 0.3, 1), M['carb'] if hw < 12 else M['brz']))
    return join('Stock', parts)
TRG = [(660, 360), (672, 360), (676, 410), (662, 405)]

def build_all():
    materials()
    O = {}
    O['Receiver'] = build_receiver(); O['Chamber'] = build_chamber(); O['Muzzle'] = build_muzzle(); O['Sights'] = build_sights()
    O['Grip'] = build_grip(); O['Fore'] = build_fore(); O['Magazine'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(665, 360), 'Magazine': P3(790, 555)})

run(build_all, 'mtd')
