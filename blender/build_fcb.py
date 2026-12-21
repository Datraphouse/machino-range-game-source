# FACE BLASTER - plasma pump shotgun: red anodised octagonal shroud with round / triangle / round hole rows over a violet plasma
# core, two glass windows with arcs, black ribbed pump with violet rings, mag tube with slotted cap, gunmetal receiver with a cutaway
# window showing the bolt and amber shells, top rail, ghost-ring rear sight, LED strip, iridescent receiver loop, black stippled grip
# and sporter stock. Ref: Legendary Grade/Face Blaster.jpg (3/4 photo, levelled with shear 0.075, crop 0,160,1360,600).
# Scale: muzzle -> butt 1345 px ~ 1000 mm -> 0.75 mm/px. Built with the showcase detail kit (leg_detail.py).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'fcb', 'assets_leg_fcb', 'fcb.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 5, 212, 0.75
C0 = (-0.5, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.5, 0.45), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.4), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.4), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Shroud', 'Receiver'], 'lower': ['Pump', 'Tube', 'Grip', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('fcb', body='#6a6c70', dark='#2a2b2e', trim='#9a40ff', seed=9980, rough=0.3)
    M['red'] = wornH('fcb_red', '#8a2a22', '#6e1f1a', metal=1.0, rough=0.32, wear='#d0a090', wear_rough=0.2, edge=1.4, patch=0.5, seed=9981)
    M['gm'] = wornH('fcb_gm', '#4e5054', '#3e4044', metal=1.0, rough=0.3, wear='#c8cacc', wear_rough=0.18, edge=1.6, patch=0.6, pits=0.3, seed=9982)
    M['dk'] = wornH('fcb_dk', '#2a2b2e', '#202124', metal=0.85, rough=0.45, wear='#909090', edge=1.2, seed=9983)
    M['poly'] = wornH('fcb_poly', '#1c1c1e', '#161618', rough=0.7, wear='#4a4a4c', wear_metal=0.0, wear_rough=0.6, edge=1.0, patch=0.3, scratch=0.5, dirt=0.4, seed=9984)
    M['iri'] = wornH('fcb_iri', '#5a7a9a', '#8a5aa0', metal=1.0, rough=0.15, wear='#d0c0ff', wear_rough=0.1, edge=0.8, patch=0.5, seed=9985)
    energy('plasma', '#9a40ff', 9.0)
    energy('amber', '#ffa030', 5.0)
    energy('led', '#c080ff', 4.0)

GLOW, GLOW2 = [], []
ZB = Z(212)
def build_shroud():
    parts = []
    for (x0, x1) in ((30, 345), (440, 580)):
        s = plathe('sh', [(X(x0), 22.5), (X(x0), 28.0), (X(x0 + 4), 30.5), (X(x1 - 4), 30.5), (X(x1), 28.0), (X(x1), 22.5)], 8, ZB)
        for k in range(int((x1 - x0 - 30) / 26)):
            cx = x0 + 25 + k * 26
            through(s, rrect(cx - 7, 188, cx + 7, 202, 6.5), ch=0.6)
            through(s, [(cx - 9, 212), (cx + 9, 212), (cx, 230)] if k % 2 == 0 else [(cx, 212), (cx + 9, 230), (cx - 9, 230)], ch=0.6)
            through(s, rrect(cx - 5, 236, cx + 5, 246, 4.5), ch=0.6)
        for sgn in (1, -1): pass
        parts.append(mat(bevel(s, 0.4, 1), M['red']))
        for sgn in (1, -1): parts += dscrews([(x0 + 12, 212), (x1 - 12, 212)], sgn, 28.5, 2.0, M['dk'])
    for (x0, x1) in ((340, 445), (575, 665)):
        parts.append(mat(plathe('gl', [(X(x0), 0), (X(x0), 27.0), (X(x0 + 6), 29.0), (X(x1 - 6), 29.0), (X(x1), 27.0), (X(x1), 0)], 20, ZB), M['iri']))
        for xx in (x0, x1 - 6): parts.append(mat(plathe('rg', [(X(xx), 0), (X(xx), 31.0), (X(xx + 6), 31.0), (X(xx + 6), 0)], 20, ZB), M['dk']))
    GLOW.append(mat(plathe('core', [(X(25), 0), (X(25), 20.0), (X(670), 20.0), (X(670), 0)], 16, ZB), M['plasma']))
    for k in range(10):
        x0 = (350 if k < 6 else 585) + (k % 6) * 14
        GLOW.extend(bolt(V(x0, 196, 28.6), V(x0 + 12, 228, 28.6), M['plasma'], seed=k, r=0.6, kinks=5, amp=3.0, fork=False))
    parts.append(mat(plathe('mz', [(X(5), 10.0), (X(5), 22.0), (X(32), 22.0), (X(32), 10.0)], 18, ZB), M['dk']))
    return join('Shroud', parts)
ZT = Z(312)
def build_tube():
    parts = [mat(plathe('tb', [(X(150), 0), (X(150), 17.0), (X(640), 17.0), (X(640), 0)], 18, ZT), M['dk'])]
    parts.append(mat(plathe('cap', [(X(55), 0), (X(55), 18.0), (X(62), 22.0), (X(150), 22.0), (X(158), 18.0), (X(158), 0)], 18, ZT), M['dk']))
    for k in range(6): parts.append(mat(gbox('cs', X(70 + k * 14), X(64 + k * 14), -23.0, 23.0, ZT - 4, ZT + 4), M['poly']))
    return join('Tube', parts)
def build_pump():
    p = plathe('Pump', [(X(150), 17.5), (X(150), 24.0), (X(160), 28.0), (X(540), 28.0), (X(550), 24.0), (X(550), 17.5)], 8, ZT)
    parts = [mat(bevel(p, 0.4, 1), M['poly'])]
    for k in range(17):
        x = 195 + k * 20
        parts.append(mat(plathe('rb', [(X(x + 8), 20.0), (X(x + 8), 29.5), (X(x), 29.5), (X(x), 20.0)], 8, ZT), M['poly']))
        if k % 2 == 0: GLOW2.append(mat(plathe('pr', [(X(x + 14), 20.0), (X(x + 14), 28.6), (X(x + 10), 28.6), (X(x + 10), 20.0)], 8, ZT), M['led']))
    return join('Pump', parts)
def build_receiver():
    r = cprism('Receiver', cp([(570, 182), (980, 178), (1000, 195), (1000, 300), (860, 300), (850, 335), (640, 335), (640, 262), (570, 262)], 6), 20.0, 9.0)
    sp = cprism('rside', cp([(600, 196), (990, 196), (990, 288), (860, 288), (845, 318), (655, 318), (655, 262), (600, 262)], 6), 26.0, 6.0)
    through(sp, rrect(665, 205, 830, 255, 5), ch=0.5, hw=30)
    pocket(r, rrect(665, 205, 830, 255, 5), 20.0, depth=8.0, sides=(1, -1), ch=0.5)
    for sgn in (1, -1): dseams(sp, [[(660, 270), (840, 270), (860, 288)], [(700, 305), (840, 305)]], sgn, 26.0)
    pocket(sp, rrect(900, 225, 985, 248, 9), 26.0, depth=2.0, sides=(1, -1), ch=0.4)
    parts = [mat(bevel(r, 0.4, 1), M['gm']), mat(bevel(sp, 0.4, 1), M['gm'])]
    parts.append(mat(plathe('bolt', [(X(680), 0), (X(680), 10.0), (X(820), 10.0), (X(820), 0)], 14, Z(230)), M['gm']))
    GLOW2.append(mat(plathe('shell', [(X(700), 0), (X(700), 7.0), (X(730), 7.0), (X(730), 0)], 12, Z(214)), M['amber']))
    GLOW2.append(mat(plathe('shell2', [(X(775), 0), (X(775), 6.0), (X(800), 6.0), (X(800), 0)], 12, Z(214)), M['amber']))
    parts.append(drail(630, 835, 182, 9.0, M['dk'], pitch_px=11))
    rs = cprism('rs', cp([(870, 182), (905, 168), (968, 168), (968, 182)], 4), 9.0, 2.5)
    parts.append(mat(bevel(rs, 0.3, 1), M['dk']))
    for yv in (6.0, -6.0): parts.append(mat(gbox('ear', X(948), X(918), yv - 2.5, yv + 2.5, Z(170), Z(148)), M['dk']))
    parts.append(mat(cyl('aperture', P(933, 158), 4.0, -4.0, 4.0, 'Y', 12), M['dk']))
    for sgn in (1, -1):
        parts += dscrews([(585, 200), (585, 245)], sgn, 20.0, 2.2, M['dk'])
        parts += dscrews([(665, 310), (975, 210), (975, 278), (905, 262)], sgn, 26.0, 2.2, M['dk'])
        parts += drivets(880, 975, 14, 280, sgn, 26.0, 1.1, M['dk'])
        parts += dlever([(840, 262), (865, 258), (866, 268), (842, 270)], sgn, 26.0, M['dk'])
        parts.append(dknurl(705, 760, 285, 300, sgn, 26.0, 5, M['dk']))
        for x in (870, 890, 910, 930): GLOW2.append(dled((x, 282), sgn, 26.0, 2.2, M['led']))
        parts += dstamp(['FACE BLASTER MK.7', 'PLASMA SHOT 12GA'], 760, 276, sgn, 26.0, 70.0, M['dk'])
        parts += dstamp(['SINCERE'], 940, 262, sgn, 26.0, 26.0, M['dk'])
    lp = [(985, 290), (975, 240), (985, 185), (1030, 180), (1048, 215), (1045, 290)]
    for yv in (22.0, -22.0):
        parts.append(mat(tube_path('loop', [Vector((X(x), yv, Z(y))) for x, y in lp], 5.0, M['iri'], 10), M['iri']))
    gd = cprism('gd', cp([(845, 315), (935, 315), (930, 360), (850, 360)], 6), 7.0, 2.2); through(gd, rrect(860, 320, 922, 350, 8), ch=0.5)
    parts.append(mat(bevel(gd, 0.3, 1), M['dk']))
    return join('Receiver', parts)
def build_grip():
    g = cprism('Grip', cp([(930, 300), (1000, 300), (1075, 460), (1050, 485), (990, 485), (945, 390)], 10), 15.0, 9.0)
    parts = [mat(bevel(g, 0.4, 1), M['poly'])]
    for sgn in (1, -1): parts.append(dknurl(990, 1040, 360, 450, sgn, 15.0, 9, M['poly'], vertical=False))
    return join('Grip', parts)
def build_stock():
    w = cprism('wrist', cp([(995, 192), (1150, 192), (1150, 322), (1130, 300), (995, 300)], 8), 14.0, 10.0)
    s = cprism('Stock', cp([(1140, 192), (1345, 192), (1345, 378), (1290, 380), (1240, 345), (1140, 315)], 14), 13.0, 9.0)
    mid = cprism('smid', cp([(1150, 222), (1335, 222), (1335, 335), (1290, 345), (1240, 322), (1150, 300)], 10), 21.0, 8.0)
    for sgn in (1, -1):
        dseams(mid, [[(1300, 225), (1300, 335)]], sgn, 21.0)
        pocket(mid, rrect(1175, 235, 1275, 300, 12), 21.0, depth=2.0, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(s, 0.4, 1), M['poly']), mat(bevel(w, 0.4, 1), M['poly']), mat(bevel(mid, 0.4, 1), M['poly'])]
    parts.append(plate([(1330, 192), (1358, 192), (1358, 380), (1330, 380)], 14.0, 6.0, 'dk'))
    for sgn in (1, -1):
        parts.append(dknurl(1040, 1110, 205, 290, sgn, 14.0, 8, M['poly']))
        parts.append(dloop((1265, 368), sgn, 13.0, 6.0, M['dk']))
    return join('Stock', parts)
TRG = [(888, 318), (898, 318), (904, 345), (892, 346)]

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Tube'] = build_tube(); O['Pump'] = build_pump(); O['Receiver'] = build_receiver()
    O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['dk'])
    O['GlowPlasma'] = join('GlowPlasma', GLOW)
    O['Glow2Led'] = join('Glow2Led', GLOW2)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(890, 320), 'Pump': P3(350, 312)})

run(build_all, 'fcb')
