# NO MANS GUN - ornate compact PDW: champagne-gold engraved muzzle shroud with lattice cut-outs, teal/indigo upper with cyan light
# strips and gold filigree corners, raised optic rail with a long iron-sight bar, pearl-white angled lower frame with griffin crest
# and a round boss, angled carbon/pearl box magazine raked forward, carbon pistol grip with gold piping, skeleton folding stock with
# cyan strip, side charging knob, hinge hub at the stock joint.
# Part research (PDW / compact SMG with folding stock): barrel inside a ventilated shroud on the upper receiver; top rail with sight
# bar; charging handle on the side of the upper; the magazine well sits in the lower frame (here raked forward like a P90/Kriss
# style angled feed); folding stock on a hinge hub with a latch button; trigger group in the lower ahead of the pistol grip.
# Ref: Legendary Grade/No Mans Gun.jpg (faces left, near-side view). 1260 px ~ 650 mm -> 0.52 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'nmg', 'assets_leg_nmg', 'nmg.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 65, 245, 0.52
C0 = (-0.33, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.7, 0.0), C0), 'hero': (rel(0.95, 1.15, 0.4), C0),
         'q_front_hi': (rel(0.95, 0.8, 0.65), C0), 'q_rear_hi': (rel(-0.95, 0.8, 0.65), C0),
         'q_front_low': (rel(0.95, -0.85, -0.35), C0), 'q_rear_right': (rel(-0.95, -0.95, 0.35), C0),
         'front': (rel(1.7, 0.0, 0.0), C0), 'rear': (rel(-1.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.7), C0), 'under': (rel(0.0, 0.001, -1.7), C0)}
GROUPS = {'upper': ['Upper', 'Shroud', 'Sights'], 'lower': ['Lower', 'Grip', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['teal'] = wornH('nmg_teal', '#2a4a62', '#3a3a6a', metal=0.9, rough=0.2, wear='#90b0c8', edge=0.6, patch=0.5, scratch=0.3, seed=10601)
    M['pearl'] = wornH('nmg_pearl', '#dcdce6', '#d0d4e0', metal=0.7, rough=0.18, wear='#ffffff', edge=0.4, patch=0.3, seed=10602)
    M['gold'] = wornH('nmg_gold', '#c8a868', '#b89858', metal=1.0, rough=0.22, wear='#f0e0b0', edge=0.5, patch=0.4, seed=10603)
    M['carb'] = wornH('nmg_carb', '#1c1e22', '#26282c', metal=0.3, rough=0.45, wear='#505458', edge=0.4, seed=10604)
    M['dk'] = wornH('nmg_dk', '#16181e', '#101218', metal=0.7, rough=0.4, wear='#50545a', edge=0.7, seed=10605)
    M['stl'] = wornH('nmg_stl', '#9aa0a8', '#8a9098', metal=1.0, rough=0.28, wear='#e0e4ea', edge=0.5, seed=10606)
    energy('cyan', '#30f0e0', 2.4)

GLOW = []
def scroll(pts, sgn, y, m, r=0.45): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
UP = [(130, 130), (450, 128), (480, 100), (790, 100), (800, 175), (1000, 170), (1010, 300), (900, 310), (790, 300), (520, 300), (480, 285), (130, 160)]
def build_upper():
    u = cprism('Upper', cp(UP, 10), 11.0, 7.0)
    parts = [mat(bevel(u, 1.5, 1), M['teal'])]
    ub = sband('ub', cp(UP, 10), 17.0, 10.0, 105, 255)
    for x in range(505, 780, 26): pocket(ub, rrect(x, 110, x + 9, 128, 3), 17.0, depth=2.0, sides=(1, -1), ch=0.3)
    for x in range(505, 600, 18): pocket(ub, rrect(x, 175, x + 8, 230, 3), 17.0, depth=2.5, sides=(1, -1), ch=0.3)
    for x in range(640, 790, 18): pocket(ub, rrect(x, 185, x + 8, 225, 3), 17.0, depth=4.0, sides=(1, -1), ch=0.3)
    parts.append(mat(bevel(ub, 2.0, 1), M['teal']))
    pb = sband('pb', cp([(800, 175), (1000, 170), (1010, 300), (900, 310), (790, 300)], 8), 14.0, 7.0, 180, 300)
    through(pb, rrect(810, 210, 890, 240, 6), ch=0.4, hw=30)
    parts.append(mat(bevel(pb, 1.5, 1), M['pearl']))
    for sgn in (1, -1):
        GLOW.append(mat(gbox('s1', X(480), X(265), *yy(sgn, 10.5, 12.0), Z(170), Z(162)), M['cyan']))
        GLOW.append(mat(gbox('s2', X(740), X(600), *yy(sgn, 10.5, 12.0), Z(276), Z(268)), M['cyan']))
        GLOW.append(mat(gbox('s3', X(880), X(810), *yy(sgn, 13.5, 15.0), Z(282), Z(274)), M['cyan']))
        for c in (((495, 120), (500, 140), (520, 135), (540, 140)), ((495, 230), (520, 215), (545, 222)), ((620, 160), (622, 220), (700, 225), (780, 230)),
                  ((760, 110), (770, 125), (785, 120))):
            parts.append(scroll(list(c), sgn, 17.8, M['gold']))
        parts += dstamp(['N/M'], 680, 185, sgn, 17.0, 40.0, M['gold'])
        parts += dscrews([(215, 172), (560, 160), (770, 170)], sgn, 17.0 if True else 11.0, 2.4, M['stl'], 0.5)
        parts.append(mat(cyl('knob', P(870, 262), 8.0, *yy(sgn, 13.5, 24.0), 'Y', 10), M['dk']))
    for sgn in (1, -1):
        for (x0, x1, y0, y1, d, m) in ((600, 780, 140, 175, 17.6, M['teal']), (610, 770, 146, 168, 18.8, M['dk']), (590, 750, 240, 262, 18.0, M['pearl']),
                                       (600, 740, 245, 257, 19.2, M['teal']), (140, 470, 138, 152, 11.8, M['dk']), (150, 460, 141, 149, 13.0, M['teal'])):
            pl = cprism('lp', cp([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 3), 1.2, 0.4, sgn * d)
            parts.append(mat(bevel(pl, 0.15, 1), m))
        for x in range(820, 1000, 18): parts.append(mat(gbox('pr', X(x + 8), X(x), *yy(sgn, 12.5, 14.5), Z(300), Z(250)), M['dk']))
        for x in range(150, 470, 20): parts.append(mat(gbox('ur', X(x + 8), X(x), *yy(sgn, 9.0, 11.6), Z(158), Z(140)), M['dk']))
    return join('Upper', parts)
def build_shroud():
    s = plathe('Shroud', [(X(95), 0), (X(95), 27.0), (X(105), 31.0), (X(470), 31.0), (X(480), 26.0), (X(480), 0)], 28, Z(245))
    for k, x in enumerate((215, 290, 370)):
        for sgn in (1, -1):
            cut(s, cyl('lc', P(x, 225 if k % 2 else 235), 12.0, *yy(sgn, 20.0, 60.0), 'Y', 8))
            cut(s, cyl('lc2', P(x + 35, 268), 9.0, *yy(sgn, 20.0, 60.0), 'Y', 8))
    parts = [mat(bevel(s, 0.5, 1), M['gold'])]
    for (a, b) in ((110, 125), (140, 146), (158, 164), (175, 185), (425, 431), (440, 446), (455, 470)): parts.append(mat(plathe('sr', [(X(a), 0), (X(a), 32.5), (X(b), 32.5), (X(b), 0)], 28, Z(245)), M['gold']))
    parts.append(mat(plathe('mz', [(X(65), 0), (X(65), 14.0), (X(100), 14.0), (X(100), 0)], 20, Z(245)), M['stl']))
    GLOW.append(mat(plathe('core', [(X(180), 0), (X(180), 14.0), (X(450), 14.0), (X(450), 0)], 16, Z(245)), M['cyan']))
    for sgn in (1, -1):
        for c in (((130, 210), (150, 240), (135, 280)),):
            parts.append(scroll(list(c), sgn, 31.6, M['gold'], 0.6))
    return join('Shroud', parts)
def build_sights():
    parts = [mat(bevel(cprism('mount', cp([(540, 45), (700, 52), (700, 100), (540, 100)], 4), 10.0, 3.0), 0.3, 1), M['teal'])]
    bar = cprism('bar', cp([(570, 55), (800, 58), (800, 72), (570, 70)], 2), 4.0, 1.0)
    parts.append(mat(bevel(bar, 0.2, 1), M['dk']))
    rs = cprism('rs', cp([(765, 40), (800, 40), (805, 58), (765, 58)], 2), 6.0, 1.0)
    parts.append(mat(bevel(rs, 0.2, 1), M['dk']))
    for x in range(700, 790, 8): parts.append(mat(gbox('tk', X(x + 3), X(x), -4.5, 4.5, Z(72), Z(66)), M['stl']))
    for sgn in (1, -1): parts += dstamp(['RANGE 50 100 200'], 620, 75, sgn, 10.0, 60.0, M['stl'])
    return join('Sights', parts)
LOW = [(220, 305), (620, 300), (700, 330), (790, 330), (700, 440), (560, 590), (510, 580), (300, 420), (220, 400)]
def build_lower():
    l = cprism('Lower', cp(LOW, 10), 12.0, 8.0)
    parts = [mat(bevel(l, 1.5, 1), M['teal'])]
    lb = sband('lb', cp(LOW, 10), 16.0, 9.0, 310, 500)
    for x in range(240, 560, 22): pocket(lb, rrect(x, 312, x + 8, 330, 3), 16.0, depth=2.0, sides=(1, -1), ch=0.3)
    parts.append(mat(bevel(lb, 2.0, 1), M['pearl']))
    for (y0, hw) in ((300, 13.5), (292, 15.0)):
        st = cprism('lst', cp([(230, y0), (610, y0 - 2), (610, y0 + 8), (230, y0 + 10)], 2), hw, 1.0)
        parts.append(mat(bevel(st, 0.2, 1), M['teal']))
    for sgn in (1, -1):
        parts.append(mat(cyl('boss', P(570, 425), 26.0, *yy(sgn, 15.0, 19.0), 'Y', 20), M['teal']))
        parts.append(mat(cyl('boss2', P(570, 425), 14.0, *yy(sgn, 18.0, 21.0), 'Y', 20), M['dk']))
        parts.append(mat(cyl('pin', P(505, 390), 7.0, *yy(sgn, 15.0, 17.5), 'Y', 12), M['pearl']))
        parts += dstamp(['GRYPHON'], 450, 360, sgn, 16.0, 50.0, M['gold'])
        parts.append(scroll([(420, 335), (440, 350), (470, 340), (485, 360), (460, 390), (430, 385)], sgn, 16.8, M['gold']))
        parts.append(scroll([(340, 330), (380, 325), (410, 340)], sgn, 16.8, M['gold']))
        GLOW.append(mat(gbox('lg', X(460), X(370), *yy(sgn, 11.5, 13.0), Z(470) if False else Z(435), Z(420)), M['cyan']))
        parts += dscrews([(600, 515), (650, 490)], sgn, 12.0, 2.0, M['stl'], 0.5)
    for sgn in (1, -1):
        for (pts, d, m) in (([(320, 330), (500, 330), (520, 410), (340, 405)], 17.4, M['pearl']), ([(240, 340), (300, 340), (420, 470), (360, 470)], 13.4, M['teal']),
                            ([(600, 340), (690, 340), (650, 400), (600, 400)], 17.6, M['teal'])):
            pl = cprism('lpl', cp(pts, 4), 1.2, 0.5, sgn * d)
            parts.append(mat(bevel(pl, 0.2, 1), m))
    for sgn in (1, -1):
        for k in range(10):
            x0 = 330 + k * 22
            parts.append(mat(gbox('lr', X(x0 + 9), X(x0), *yy(sgn, 10.0, 12.8), Z(min(590, 440 + k * 12)), Z(420 + k * 10)), M['dk']))
    lv = cprism('lever', cp([(190, 410), (240, 400), (250, 410), (200, 425)], 3), 4.0, 1.0)
    parts.append(mat(bevel(lv, 0.2, 1), M['stl']))
    return join('Lower', parts)
MAG = [(610, 470), (690, 420), (935, 595), (905, 640), (820, 750), (770, 720), (650, 560)]
def build_mag():
    m = cprism('Magazine', cp(MAG, 8), 12.0, 7.0)
    parts = [mat(bevel(m, 1.5, 1), M['pearl'])]
    for sgn in (1, -1):
        ip = cprism('mip', cp([(640, 520), (690, 480), (880, 610), (790, 720)], 6), 1.4, 0.5, sgn * 12.0)
        parts.append(mat(bevel(ip, 0.2, 1), M['carb']))
        parts.append(scroll([(700, 465), (900, 600), (800, 730)], sgn, 12.3, M['gold'], 0.6))
    bp = cprism('mbp', cp([(760, 715), (825, 745), (835, 760), (770, 735)], 2), 14.0, 3.0) if False else cprism('mbp', cp([(810, 735), (930, 600), (940, 610), (822, 748)], 2), 14.0, 2.5)
    parts.append(mat(bevel(bp, 0.3, 1), M['gold']))
    for sgn in (1, -1):
        for k in range(9):
            x0 = 660 + k * 24; z0 = 480 + k * 16
            parts.append(mat(gbox('mr', X(x0 + 8), X(x0), *yy(sgn, 11.0, 14.0), Z(z0 + 40), Z(z0)), M['gold'] if k % 3 == 0 else M['dk']))
    return join('Magazine', parts)
GRIP = [(790, 330), (905, 320), (965, 520), (930, 560), (895, 550), (840, 420), (800, 410)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 11.0, 7.0)
    parts = [mat(bevel(g, 1.5, 1), M['teal'])]
    for sgn in (1, -1):
        ip = cprism('gip', cp([(860, 390), (900, 380), (945, 520), (920, 540)], 6), 1.4, 0.5, sgn * 11.0)
        parts.append(mat(bevel(ip, 0.2, 1), M['carb']))
        parts.append(scroll([(850, 385), (900, 375), (950, 525)], sgn, 11.5, M['gold'], 0.6))
    tg = cprism('tg', cp([(790, 330), (800, 400), (835, 410), (835, 395), (812, 390), (805, 330)], 2), 5.0, 1.0)
    parts.append(mat(bevel(tg, 0.2, 1), M['dk']))
    for sgn in (1, -1):
        for k in range(8): parts.append(mat(gbox('gr', X(870 + k * 9 + 5), X(870 + k * 9), *yy(sgn, 10.0, 12.4), Z(420 + k * 16 + 12), Z(420 + k * 16)), M['dk']))
    return join('Grip', parts)
def build_stock():
    parts = []
    hub = cprism('Stock', cp([(940, 180), (1020, 180), (1025, 275), (940, 275)], 6), 15.0, 7.0)
    parts.append(mat(bevel(hub, 1.5, 1), M['teal']))
    for sgn in (1, -1):
        parts.append(mat(cyl('hinge', P(980, 225), 20.0, *yy(sgn, 14.0, 18.0), 'Y', 20), M['gold']))
        parts.append(mat(cyl('h2', P(980, 225), 10.0, *yy(sgn, 17.0, 20.0), 'Y', 16), M['dk']))
    for (pts, hw) in (([(1015, 180), (1220, 130), (1235, 150), (1020, 205)], 8.0), ([(1015, 245), (1250, 215), (1255, 235), (1020, 270)], 8.0),
                      ([(1215, 125), (1320, 120), (1330, 140), (1225, 148)], 8.0), ([(1290, 130), (1325, 130), (1300, 355), (1250, 350)], 10.0),
                      ([(1135, 200), (1160, 195), (1265, 345), (1240, 355)], 7.0)):
        st = cprism('st', cp(pts, 4), hw, 3.0)
        parts.append(mat(bevel(st, 0.5, 1), M['teal']))
    for sgn in (1, -1):
        GLOW.append(mat(tube_path('sg', [Vector((X(1040), sgn * 8.0, Z(250))), Vector((X(1230), sgn * 8.0, Z(227)))], 1.2, M['cyan'], 6), M['cyan']))
        GLOW.append(mat(gbox('sg2', X(1275), X(1265), *yy(sgn, 9.5, 10.5), Z(330), Z(240)), M['cyan']))
    for sgn in (1, -1):
        pl = cprism('hpl', cp([(950, 190), (1010, 190), (1012, 265), (950, 265)], 4), 1.2, 0.5, sgn * 16.4)
        parts.append(mat(bevel(pl, 0.2, 1), M['pearl']))
    parts.append(mat(gbox('pad', X(1310), X(1295), -11.0, 11.0, Z(355), Z(150)), M['dk']))
    for sgn in (1, -1):
        for x in range(1040, 1220, 20):
            zt = 248 - (x - 1015) * 0.128
            parts.append(mat(gbox('sr', X(x + 8), X(x), *yy(sgn, 7.0, 9.8), Z(zt + 4), Z(zt - 12)), M['dk']))
    return join('Stock', parts)
TRG = [(815, 298), (826, 298), (830, 385), (817, 380)]

def build_all():
    materials()
    O = {}
    O['Upper'] = build_upper(); O['Shroud'] = build_shroud(); O['Sights'] = build_sights(); O['Lower'] = build_lower()
    O['Magazine'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Upper' for n in O if n != 'Upper'}
    return finish(O, 'Rifle', par, {'Trigger': P3(820, 345), 'Magazine': P3(680, 430)})

run(build_all, 'nmg')
