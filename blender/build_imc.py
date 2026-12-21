# IMPROVISED COUNTERMEASURES - cobalt-blue compact SMG with a huge angled fore-block, carry-handle loop, purple crystal cells, holo sight.
# Part research (SMG anatomy): the receiver/frame houses the action and is the parent of everything; the magazine feeds up THROUGH the
# pistol grip into the receiver (mag well inside the grip, catch at its base); the barrel screws into a trunnion at the receiver front;
# a carry handle bridges front sight block to rear receiver; the front vertical grip / fore-block hangs off the receiver front; the stock
# butts onto the receiver rear. Each part here meets its parent at one of those joints (conn_check = 0 floats).
# Identity: steel barrel with a teal muzzle and slot, grey trunnion collar, big blue fore-block with white stripe livery and a hex outline,
# grey fore-block side rails, cyan voronoi grille window, grey carry-handle loop, grey mid-receiver with three hex purple crystal cells
# + purple circuit panel, holo emitter + floating glass, blue stock with grey pads and a small screen, blue grip with grey panel,
# dark stick magazine through the grip.
# Ref: Legendary Grade/Improvised Countermeasures.jpg (near side, level). 1260 px ~ 600 mm -> 0.48 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'imc', 'assets_leg_imc', 'imc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 50, 255, 0.48
C0 = (-0.3, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.6, 0.0), C0), 'hero': (rel(0.9, 1.1, 0.35), C0),
         'q_front_hi': (rel(0.9, 0.75, 0.6), C0), 'q_rear_hi': (rel(-0.9, 0.75, 0.6), C0),
         'q_front_low': (rel(0.9, -0.8, -0.3), C0), 'q_rear_right': (rel(-0.9, -0.9, 0.3), C0),
         'front': (rel(1.6, 0.0, 0.0), C0), 'rear': (rel(-1.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.6), C0), 'under': (rel(0.0, 0.001, -1.6), C0)}
GROUPS = {'upper': ['Receiver', 'Fore', 'Barrel', 'Optic'], 'lower': ['Grip', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('imc', body='#1f48c8', dark='#2a2e34', trim='#e8ecf0', seed=10050, rough=0.3)
    M['blu'] = wornH('imc_blu', '#1f48c8', '#1a3eb0', metal=0.2, rough=0.32, wear='#7a9af0', wear_metal=0.5, edge=0.7, patch=0.3, scratch=0.3, dirt=0.12, seed=10051)
    M['gry'] = wornH('imc_gry', '#6a6e76', '#5a5e66', metal=0.9, rough=0.3, wear='#c0c4ca', edge=1.0, seed=10052)
    M['dk'] = wornH('imc_dk', '#2a2e34', '#22252a', metal=0.4, rough=0.5, wear='#70757c', wear_metal=0.3, edge=0.8, seed=10053)
    M['wht'] = wornH('imc_wht', '#e8ecf0', '#d8dce2', metal=0.0, rough=0.4, wear='#ffffff', wear_metal=0.0, edge=0.3, seed=10054)
    M['stl'] = wornH('imc_stl', '#a8acb4', '#9498a0', metal=1.0, rough=0.18, wear='#e0e4ea', edge=0.8, seed=10055)
    M['tealm'] = wornH('imc_tl', '#2a9ab0', '#20889c', metal=1.0, rough=0.2, wear='#80e0f0', edge=0.6, seed=10056)
    energy('cyan', '#30e8f0', 3.5)
    energy('purple', '#7a2aff', 2.2)

GLOW = []
ZB = Z(255)
def build_barrel():
    b = plathe('Barrel', [(X(50), 13.0), (X(50), 21.0), (X(320), 19.0), (X(320), 13.0)], 24, ZB)
    cut(b, rrect_box := gbox('slot', X(245), X(110), 15.0, 40.0, ZB - 4.5, ZB + 4.5))
    parts = [mat(bevel(b, 0.3, 1), M['stl'])]
    parts.append(mat(plathe('mz', [(X(48), 13.0), (X(48), 21.8), (X(140), 21.0), (X(140), 13.0)], 24, ZB), M['tealm']))
    parts.append(mat(plathe('col', [(X(310), 0), (X(310), 26.0), (X(340), 28.0), (X(345), 0)], 24, ZB), M['gry']))
    for x in (160, 190, 220, 260, 290): parts.append(mat(plathe('rg', [(X(x), 0), (X(x), 20.6), (X(x + 6), 20.6), (X(x + 6), 0)], 24, ZB), M['gry']))
    GLOW.append(mat(plathe('bore', [(X(46), 0), (X(46), 13.5), (X(56), 13.5), (X(56), 0)], 16, ZB), M['dk']))
    return join('Barrel', parts)
REC = [(320, 165), (600, 140), (760, 140), (1000, 150), (1000, 300), (840, 330), (760, 340), (320, 360)]
def build_receiver():
    r = cprism('Receiver', cp(REC, 8), 24.0, 11.0)
    for sgn in (1, -1):
        pocket(r, rrect(365, 215, 640, 300, 30), 24.0, depth=4.0, sides=(sgn,), ch=0.5)
        pocket(r, rrect(760, 170, 990, 295, 18), 24.0, depth=5.0, sides=(sgn,), ch=0.5)
        dseams(r, [[(330, 315), (750, 315)], [(650, 150), (760, 330)]], sgn, 24.0, w=0.8, d=0.6)
    parts = [mat(bevel(r, 0.4, 1), M['gry'])]
    for sgn in (1, -1):
        # blue side panel over the grey core, with white livery
        bp = cprism('bp', cp([(350, 160), (620, 150), (680, 260), (650, 330), (350, 340)], 10), 1.4, 0.6, sgn * 24.4)
        through(bp, rrect(365, 215, 640, 300, 30), ch=0.3, hw=40)
        parts.append(mat(bevel(bp, 0.2, 1), M['blu']))
        for st in ([(520, 215), (690, 205), (690, 215), (525, 225)], [(500, 305), (650, 305), (650, 318), (500, 318)]):
            parts.append(flat(st, sgn, 26.0, 0.4, M['wht']))
        # voronoi grille: cyan floor + dark web bars
        GLOW.append(mat(gbox('gf', X(640), X(365), *yy(sgn, 19.6, 20.6), Z(300), Z(215)), M['cyan']))
        for k in range(9):
            x = 380 + k * 30
            parts.append(mat(rod(Vector((X(x), sgn * 21.0, Z(220 + (k % 3) * 10))), Vector((X(x + 26), sgn * 21.0, Z(295 - (k % 2) * 25))), 1.3, M['dk'], 6), M['dk']))
        parts.append(mat(rod(Vector((X(370), sgn * 21.0, Z(258))), Vector((X(635), sgn * 21.0, Z(258))), 1.3, M['dk'], 6), M['dk']))
        # crystal cells: purple floor + hex cages + gem bumps
        GLOW.append(mat(gbox('pf', X(990), X(760), *yy(sgn, 18.4, 19.4), Z(295), Z(170)), M['purple']))
        for (cx, cy) in ((815, 195), (875, 195), (935, 195)):
            hexp = [(cx + 30 * cos(a * pi / 3), cy + 30 * sin(a * pi / 3)) for a in range(6)]
            parts.append(mat(tube_path('hx', [Vector((X(x), sgn * 19.8, Z(y))) for x, y in hexp + [hexp[0]]], 1.6, M['dk'], 6), M['dk']))
            gem = cyl('gem', P(cx, cy), 20.0 * MMPX, *yy(sgn, 19.0, 22.5), 'Y', 6)
            GLOW.append(mat(bevel(gem, 1.0, 1), M['purple']))
        for (a, b2) in (((780, 240), (860, 290)), ((860, 240), (960, 280)), ((800, 270), (900, 250))):
            parts.append(mat(rod(Vector((X(a[0]), sgn * 19.6, Z(a[1]))), Vector((X(b2[0]), sgn * 19.6, Z(b2[1]))), 0.6, M['dk'], 6), M['dk']))
        parts += dscrews([(345, 190), (345, 330), (740, 165), (740, 315)], sgn, 24.0, 2.2, M['stl'], 0.8)
    # carry handle loop (grey frame) bridging front block to the receiver top
    h = cprism('handle', cp([(315, 105), (580, 70), (660, 90), (660, 150), (600, 150), (580, 105), (360, 135), (360, 175), (315, 175)], 4), 10.0, 3.0)
    parts.append(mat(bevel(h, 0.3, 1), M['gry']))
    parts.append(drail(600, 760, 130, 9.0, M['dk'], pitch_px=16, h=3.0))
    bt = cprism('btop', cp([(600, 70), (760, 70), (760, 140), (600, 140)], 6), 14.0, 4.0)
    parts.append(mat(bevel(bt, 0.3, 1), M['blu']))
    for (a, b2, hw) in ((330, 600, 18.0), (760, 1000, 16.0)):
        st = cprism('tstep', cp([(a, 152), (b2, 145), (b2, 175), (a, 182)], 4), hw, 4.0)
        parts.append(mat(bevel(st, 0.3, 1), M['gry']))
    for x in range(780, 1000, 22): parts.append(mat(gbox('tr', X(x + 10), X(x), -12.0, 12.0, Z(150), Z(138)), M['dk']))
    return join('Receiver', parts)
FORE = [(330, 365), (655, 340), (700, 380), (745, 580), (735, 615), (490, 740), (460, 725), (335, 400)]
def build_fore():
    f = cprism('Fore', cp(FORE, 12), 20.0, 9.0)
    fb = cprism('fb', cp([(360, 372), (650, 360), (728, 590), (500, 705), (372, 420)], 10), 30.0, 5.0)
    for sgn in (1, -1):
        pocket(fb, rrect(650, 420, 725, 600, 14), 30.0, depth=3.0, sides=(sgn,), ch=0.5)
        dseams(fb, [[(350, 420), (480, 700)], [(500, 390), (620, 680)]], sgn, 30.0, w=0.8, d=0.6)
    parts = [mat(bevel(f, 0.4, 1), M['blu']), mat(bevel(fb, 0.4, 1), M['blu'])]
    for sgn in (1, -1):
        parts.append(plate([(655, 430), (720, 430), (720, 595), (660, 595)], 1.0, 0.4, 'dk', sgn * 27.5))
        parts.append(dknurl(665, 712, 440, 588, sgn, 28.5, 10, M['dk'], vertical=False))
        hx = [(420, 435), (480, 425), (505, 470), (490, 500), (440, 505), (420, 470), (420, 435)]
        parts.append(mat(tube_path('ho', [Vector((X(x), sgn * 30.6, Z(y))) for x, y in hx], 1.4, M['wht'], 6), M['wht']))
        for st in ([(595, 380), (610, 380), (560, 520), (545, 520)], [(560, 450), (580, 450), (650, 620), (630, 620)], [(520, 600), (540, 600), (570, 700), (550, 705)]):
            parts.append(flat(st, sgn, 30.0, 0.4, M['wht']))
        rl = cprism('srail', cp([(385, 425), (400, 425), (505, 700), (490, 705)], 3), 1.2, 0.4, sgn * 29.4)
        parts.append(mat(bevel(rl, 0.2, 1), M['gry']))
        parts += dscrews([(430, 420), (640, 400), (495, 670)], sgn, 30.0, 2.2, M['stl'], 0.8)
    return join('Fore', parts)
def build_stock():
    s = cprism('Stock', cp([(990, 160), (1140, 140), (1290, 135), (1300, 250), (1308, 420), (1270, 440), (1140, 425), (1120, 300), (990, 300)], 12), 13.0, 6.0)
    sb = cprism('sb', cp([(1000, 172), (1285, 158), (1292, 412), (1110, 412), (1110, 290), (1000, 288)], 10), 18.0, 5.0)
    parts = [mat(bevel(s, 0.4, 1), M['blu']), mat(bevel(sb, 0.4, 1), M['blu'])]
    for sgn in (1, -1):
        for pn in ([(1210, 180), (1250, 175), (1250, 300), (1210, 290)], [(1255, 180), (1280, 180), (1285, 260), (1258, 258)]):
            parts.append(plate(pn, 1.0, 0.4, 'dk', sgn * 18.0))
        parts.append(plate([(1120, 315), (1155, 315), (1155, 400), (1120, 400)], 1.0, 0.4, 'dk', sgn * 18.0))
        GLOW.append(mat(gbox('scr', X(1150), X(1126), *yy(sgn, 18.4, 19.2), Z(395), Z(325)), M['cyan']))
        parts += dstamp(['HAWKE MUNITIONS - PROJECT AZURE - MK VII', 'SERIAL 26-AZ-0451'], 1110, 245, sgn, 18.0, 85.0, M['wht'])
        parts += dscrews([(1030, 200), (1265, 175), (1262, 388)], sgn, 18.0, 2.2, M['stl'], 0.8)
    parts.append(plate([(1295, 140), (1312, 140), (1315, 425), (1298, 430)], 19.0, 4.0, 'dk'))
    return join('Stock', parts)
def build_grip():
    g = cprism('Grip', cp([(840, 300), (960, 300), (950, 600), (940, 625), (860, 600), (830, 380)], 10), 15.0, 7.0)
    through(g, rrect(860, 470, 935, 600, 8), ch=0.5, hw=4.0)                           # mag well opening (mag fills it)
    parts = [mat(bevel(g, 0.4, 1), M['blu'])]
    for sgn in (1, -1):
        parts.append(plate([(885, 330), (945, 330), (945, 560), (885, 545)], 1.0, 0.4, 'dk', sgn * 15.0))
        parts.append(dknurl(892, 938, 340, 540, sgn, 16.0, 10, M['dk'], vertical=False))
    return join('Grip', parts)
def build_magazine():
    m = cprism('Magazine', cp([(860, 320), (935, 320), (945, 750), (850, 755)], 4), 12.0, 3.0)
    parts = [mat(bevel(m, 0.3, 1), M['dk'])]
    parts.append(plate([(845, 735), (950, 732), (950, 760), (845, 765)], 14.0, 3.0, 'dk'))
    for sgn in (1, -1): parts.append(flat([(855, 700), (885, 715), (870, 725)], sgn, 12.0, 0.5, M['gry']))
    return join('Magazine', parts)
def build_optic():
    em = cprism('Optic', cp([(790, 105), (850, 105), (860, 145), (780, 145)], 4), 9.0, 2.5)
    parts = [mat(bevel(em, 0.3, 1), M['gry'])]
    GLOW.append(mat(gbox('beam', X(845), X(795), -2.0, 2.0, Z(105), Z(98)), M['cyan']))
    parts.append(mat(gbox('mast', X(822), X(818), -1.2, 1.2, Z(98), Z(40)), M['gry']))
    GLOW.append(mat(gbox('glass', X(860), X(780), -0.6, 0.6, Z(95), Z(20)), M['cyan']))
    rd = cprism('rdot', cp([(700, 20), (735, 20), (740, 65), (700, 65)], 10), 1.0, 0.4)
    GLOW.append(mat(rd, M['cyan']))
    parts.append(mat(gbox('rdp', X(722), X(714), -2.0, 2.0, Z(72), Z(60)), M['gry']))
    return join('Optic', parts)
TRG = [(805, 320), (820, 320), (830, 362), (812, 362)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); O['Fore'] = build_fore(); O['Stock'] = build_stock()
    O['Grip'] = build_grip(); O['Magazine'] = build_magazine(); O['Optic'] = build_optic()
    tg = cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8)
    gd = cprism('tgd', cp([(780, 325), (850, 325), (850, 380), (800, 395), (780, 370)], 4), 4.0, 1.2)
    through(gd, rrect(790, 335, 840, 375, 8), ch=0.3, hw=8)
    O['Trigger'] = join('Trigger', [mat(bevel(tg, 0.2, 1), M['gry']), mat(bevel(gd, 0.2, 1), M['gry'])])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'SMG', par, {'Trigger': P3(810, 320), 'Magazine': P3(895, 470)})

run(build_all, 'imc')
