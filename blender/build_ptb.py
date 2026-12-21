# NOTE 2026-12-13: restored from build_ptb_v1.py after an id clash overwrote this file; shipped ptb.glb/textures restored from cloud packs. Groups match the shipped model.
# POINT BLANK - "Sol Foundry Crimson Vanguard" over/under pump shotgun: candy-crimson body with violet fade, gold-trimmed pearl
# wave panels with filigree, three cyan slash vents, cyan light bars, under magazine tube with gold-ringed cap, pearl pump with a
# row of cyan-lit slots, red-dot holo optic with bronze knobs on a gold rail, circuit window with cyan traces, phoenix crest,
# crimson swept grip frame running into a pearl/carbon thumbhole stock.
# Part research (pump shotgun): barrel over a tubular magazine joined by a barrel clamp, slide-action fore-end on twin action bars,
# receiver with ejection port/rail for the optic, trigger group + safety, buttstock joined to the receiver tang via the grip
# frame. Every shell touches its neighbour (conn_check = 0).
# Ref: Legendary Grade/Point Blank.jpg (faces left, levelled shear 0.17). 1310 px ~ 950 mm -> 0.72 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'ptb', 'assets_leg_ptb', 'ptb.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 30, 275, 0.72
C0 = (-0.48, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.3, 0.0), C0), 'hero': (rel(1.25, 1.5, 0.5), C0),
         'q_front_hi': (rel(1.25, 1.05, 0.85), C0), 'q_rear_hi': (rel(-1.25, 1.05, 0.85), C0),
         'q_front_low': (rel(1.25, -1.15, -0.45), C0), 'q_rear_right': (rel(-1.25, -1.25, 0.45), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.3), C0), 'under': (rel(0.0, 0.001, -2.3), C0)}
GROUPS = {'upper': ['Body', 'Barrel', 'Optic'], 'lower': ['MagTube', 'Pump', 'Trigger'], 'attach': ['Stock', 'Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['red'] = wornH('ptb_red', '#8a1838', '#5a1a6a', metal=0.85, rough=0.16, wear='#e08098', edge=0.6, patch=0.6, scratch=0.3, seed=11001)
    M['pearl'] = wornH('ptb_pearl', '#e0dce8', '#d4dce8', metal=0.7, rough=0.16, wear='#ffffff', edge=0.4, patch=0.3, seed=11002)
    M['gold'] = wornH('ptb_gold', '#c8a058', '#b89048', metal=1.0, rough=0.2, wear='#f0dca8', edge=0.5, seed=11003)
    M['dk'] = wornH('ptb_dk', '#1a1a22', '#14141a', metal=0.7, rough=0.4, wear='#50505a', edge=0.7, seed=11004)
    M['carb'] = wornH('ptb_carb', '#1c1c22', '#26262c', metal=0.3, rough=0.45, wear='#505058', edge=0.4, seed=11005)
    M['brz'] = wornH('ptb_brz', '#a87048', '#986040', metal=1.0, rough=0.3, wear='#e0b090', edge=0.5, seed=11006)
    M['glass'] = wornH('ptb_gl', '#40a8a8', '#309898', metal=0.2, rough=0.1, wear='#a0e0e0', edge=0.2, seed=11007)
    energy('cyan', '#30f0e0', 2.4)

GLOW = []
def scroll(pts, sgn, y, m, r=0.5): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
def ring(n, a, b, r, z, m, segs=24): return mat(plathe(n, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(z)), m)
BODY = [(60, 235), (700, 270), (760, 280), (1100, 300), (1140, 340), (1150, 450), (1100, 460), (700, 470), (180, 470), (180, 440), (60, 430)]
def build_body():
    b = cprism('Body', cp(BODY, 10), 10.0, 7.5)
    parts = [mat(bevel(b, 1.5, 1), M['red'])]
    ub = sband('ub', cp(BODY, 10), 18.0, 14.0, 250, 350)
    for (a, c) in ((280, 300), (310, 330), (340, 360)):
        through(ub, cp([(a, 330), (a + 20, 262), (c + 30, 262), (c + 10, 330)], 3), ch=0.4, hw=30) if False else pocket(ub, cp([(a, 325), (a + 22, 265), (c + 26, 265), (c + 4, 325)], 3), 18.0, depth=4.0, sides=(1, -1), ch=0.4)
    parts.append(mat(bevel(ub, 2.0, 1), M['red']))
    lb = sband('lb', cp(BODY, 10), 16.0, 12.0, 395, 465)
    parts.append(mat(bevel(lb, 1.5, 1), M['red']))
    for sgn in (1, -1):
        for (a, c) in ((280, 300), (310, 330), (340, 360)):
            GLOW.append(mat(tube_path('sl', [Vector((X(a + 6), sgn * 15.0, Z(320))), Vector((X(a + 24), sgn * 15.0, Z(272)))], 3.0, M['cyan'], 6), M['cyan']))
        wp = cprism('wp', cp([(220, 250), (420, 262), (440, 330), (230, 335)], 6), 1.4, 0.5, sgn * 18.0)
        parts.append(mat(bevel(wp, 0.2, 1), M['gold']))
        pw = cprism('pw', cp([(420, 330), (460, 300), (520, 290), (580, 305), (610, 340)], 8), 1.6, 0.6, sgn * 18.0)
        parts.append(mat(bevel(pw, 0.2, 1), M['pearl']))
        pw2 = cprism('pw2', cp([(620, 300), (740, 290), (900, 320), (910, 390), (740, 400), (680, 390)], 8), 1.6, 0.6, sgn * 18.0)
        parts.append(mat(bevel(pw2, 0.2, 1), M['pearl']))
        for c in (((240, 300), (270, 320), (300, 335)), ((500, 315), (540, 325), (580, 315)), ((640, 330), (680, 310), (720, 330)), ((840, 330), (870, 360), (900, 340))):
            parts.append(scroll(list(c), sgn, 19.8, M['gold']))
        GLOW.append(mat(gbox('cb', X(820), X(700), *yy(sgn, 19.5, 20.6), Z(372), Z(364)), M['cyan']))
        GLOW.append(mat(gbox('cb2', X(270), X(215), *yy(sgn, 15.5, 16.6), Z(436), Z(428)), M['cyan']))
        GLOW.append(mat(gbox('cb3', X(690), X(610), *yy(sgn, 15.5, 16.6), Z(440), Z(432)), M['cyan']))
        win = cprism('win', cp([(955, 360), (1060, 360), (1065, 390), (955, 390)], 4), 1.2, 0.4, sgn * 18.0)
        parts.append(mat(bevel(win, 0.2, 1), M['dk']))
        GLOW.append(mat(tube_path('tr', [Vector((X(x), sgn * 19.3, Z(y))) for x, y in ((965, 380), (990, 372), (1010, 380), (1040, 370))], 1.0, M['cyan'], 6), M['cyan']))
        parts.append(mat(cyl('crest', P(1100, 375), 18.0, *yy(sgn, 12.0, 15.0), 'Y', 6), M['gold']))
        parts += dstamp(['SOL FOUNDRY - MODEL: CRIMSON VANGUARD'], 980, 436, sgn, 16.0, 220.0, M['gold'])
        parts.append(mat(gbox('gl', X(1130), X(840), *yy(sgn, 15.5, 17.0), Z(452), Z(446)), M['gold']))
        parts.append(mat(gbox('sel', X(770), X(740), *yy(sgn, 15.0, 17.5), Z(435), Z(418)), M['gold']))
        parts += dscrews([(960, 318), (1050, 330)], sgn, 18.0, 2.4, M['gold'], 0.5)
    for sgn in (1, -1):
        for x in range(200, 700, 24): parts.append(mat(gbox('br', X(x + 8), X(x), *yy(sgn, 9.0, 11.5), Z(390), Z(355)), M['dk']))
        for x in range(720, 1100, 30): parts.append(mat(gbox('lr', X(x + 10), X(x), *yy(sgn, 12.0, 16.4), Z(425), Z(410)), M['gold']))
    for sgn in (1, -1):
        for (x0, x1, y0, y1, d, m) in ((220, 420, 340, 352, 18.4, M['gold']), (450, 700, 380, 392, 17.0, M['dk']), (960, 1130, 300, 318, 18.6, M['red']), (120, 200, 300, 400, 11.4, M['dk'])):
            pl = cprism('lp', cp([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 3), 1.2, 0.4, sgn * d)
            parts.append(mat(bevel(pl, 0.15, 1), m))
    rail = cprism('rail', cp([(745, 270), (1000, 285), (1000, 300), (745, 285)], 2), 10.0, 2.0)
    for x in range(755, 990, 18): pocket(rail, rrect(x, 268, x + 8, 278, 2), 10.0, depth=0.0, sides=(), ch=0.1) if False else None
    parts.append(mat(bevel(rail, 0.3, 1), M['gold']))
    for x in range(755, 995, 18): parts.append(mat(gbox('rt', X(x + 9), X(x), -10.5, 10.5, Z(277 + (x - 745) * 0.06), Z(268 + (x - 745) * 0.06)), M['gold']))
    fs = cprism('fsight', cp([(60, 210), (90, 225), (90, 240), (60, 240)], 2), 3.0, 1.0)
    parts.append(mat(bevel(fs, 0.2, 1), M['gold']))
    return join('Body', parts)
def build_barrel():
    parts = [ring('Barrel', 25, 120, 26.0, 278, M['red'])]
    parts.append(ring('mz', 22, 32, 28.0, 278, M['gold']))
    cut(parts[0], plathe('bore', [(X(10), 0), (X(10), 16.0), (X(60), 16.0), (X(60), 0)], 20, Z(278)))
    return join('Barrel', parts)
def build_magtube():
    parts = [ring('MagTube', 60, 280, 24.0, 418, M['red'])]
    parts.append(ring('cap', 45, 70, 26.0, 418, M['gold']))
    parts.append(ring('cap2', 85, 100, 27.0, 418, M['gold']))
    cut(parts[0], plathe('mb', [(X(40), 0), (X(40), 12.0), (X(70), 12.0), (X(70), 0)], 16, Z(418)))
    for sgn in (1, -1): parts.append(mat(gbox('slot', X(170), X(120), *yy(sgn, 22.0, 25.0), Z(440), Z(428)), M['dk']))
    return join('MagTube', parts)
PUMP = [(240, 420), (620, 410), (665, 495), (640, 505), (260, 510), (240, 480)]
def build_pump():
    p = cprism('Pump', cp(PUMP, 10), 15.0, 11.0)
    parts = [mat(bevel(p, 1.5, 1), M['pearl'])]
    pb = sband('pb', cp(PUMP, 10), 22.0, 12.0, 455, 505)
    for x in range(305, 590, 20): through(pb, rrect(x, 462, x + 8, 498, 4), ch=0.3, hw=30)
    parts.append(mat(bevel(pb, 1.5, 1), M['pearl']))
    for x in range(305, 590, 20): GLOW.append(mat(gbox('pg', X(x + 6), X(x + 2), -18.0, 18.0, Z(505), Z(500)), M['cyan']))
    for sgn in (1, -1):
        parts.append(scroll([(250, 425), (615, 415), (660, 495)], sgn, 15.4, M['gold'], 1.0))
        for c in (((270, 440), (300, 455), (290, 480)), ((540, 425), (580, 430), (610, 440))): parts.append(scroll(list(c), sgn, 15.4, M['gold']))
    return join('Pump', parts)
def build_optic():
    o = cprism('Optic', cp([(865, 280), (1040, 285), (1040, 230), (1010, 200), (935, 200), (865, 240)], 4), 15.0, 5.0)
    through(o, rrect(905, 218, 1020, 258, 8), ch=0.3, hw=30)
    parts = [mat(bevel(o, 0.8, 1), M['dk'])]
    parts.append(mat(gbox('lens', X(905), X(898), -13.0, 13.0, Z(258), Z(212)), M['glass']))
    for (x, y) in ((960, 290), (995, 285), (1025, 270)):
        for sgn in (1, -1): parts.append(mat(cyl('kn', P(x, y), 12.0, *yy(sgn, 14.0, 20.0), 'Y', 16), M['brz']))
    return join('Optic', parts)
GRIP = [(940, 455), (1080, 460), (1060, 520), (1080, 640), (1070, 670), (990, 670), (980, 600), (960, 530)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 13.0, 8.0)
    parts = [mat(bevel(g, 1.5, 1), M['red'])]
    gb = sband('gb', cp(GRIP, 10), 16.0, 10.0, 540, 660)
    parts.append(mat(bevel(gb, 1.5, 1), M['red']))
    for sgn in (1, -1):
        ip = cprism('gip', cp([(985, 580), (1050, 570), (1060, 650), (995, 655)], 6), 1.2, 0.5, sgn * 16.0)
        parts.append(mat(bevel(ip, 0.2, 1), M['carb']))
    parts.append(mat(gbox('gpad', X(1075), X(990), -17.0, 17.0, Z(680), Z(660)), M['red']))
    tg = cprism('tg', cp([(900, 455), (950, 455), (960, 530), (940, 530), (930, 470), (900, 470)], 2), 6.0, 1.5)
    parts.append(mat(bevel(tg, 0.3, 1), M['red']))
    return join('Grip', parts)
STOCK = [(1130, 340), (1200, 325), (1330, 340), (1340, 515), (1300, 520), (1290, 470), (1110, 640), (1080, 630), (1120, 520), (1150, 450)]
def build_stock():
    s = cprism('Stock', cp(STOCK, 10), 8.0, 6.0)
    through(s, cp([(1170, 470), (1260, 440), (1150, 560)], 10), ch=0.6, hw=30)
    parts = [mat(bevel(s, 1.5, 1), M['pearl'])]
    sb = sband('sb', cp(STOCK, 10), 12.0, 9.0, 330, 440)
    parts.append(mat(bevel(sb, 1.5, 1), M['pearl']))
    for sgn in (1, -1):
        cpn = cprism('cpn', cp([(1190, 335), (1320, 340), (1325, 420), (1220, 420)], 6), 1.4, 0.5, sgn * 12.0)
        parts.append(mat(bevel(cpn, 0.2, 1), M['carb']))
        parts.append(mat(gbox('sl2', X(1300), X(1270), *yy(sgn, 7.0, 9.0), Z(470), Z(455)), M['dk']))
        parts.append(mat(tube_path('arm', [Vector((X(x), sgn * 6.0, Z(y))) for x, y in ((1150, 470), (1120, 560), (1095, 625))], 6.0, M['red'], 8), M['red']))
    parts.append(mat(gbox('pad', X(1345), X(1328), -11.0, 11.0, Z(520), Z(340)), M['carb']))
    return join('Stock', parts)
TRG = [(935, 465), (947, 465), (950, 505), (937, 500)]

def build_all():
    materials()
    O = {}
    O['Body'] = build_body(); O['Barrel'] = build_barrel(); O['MagTube'] = build_magtube(); O['Pump'] = build_pump()
    O['Optic'] = build_optic(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Body' for n in O if n != 'Body'}
    return finish(O, 'Rifle', par, {'Trigger': P3(940, 465), 'Pump': P3(450, 450)})

run(build_all, 'ptb')
