# ONE OF THE BEST - "Aetheris Forge" void pump shotgun: violet heat shield with gold filigree and two window cut-outs showing glowing
# violet coil tubes behind a chevron lattice, ventilated top rib, gunmetal barrel shroud, under magazine tube with gold cap and clamp,
# hex-textured violet pump with twin gold bands, violet receiver with ejection port, gold plate, red-dot sight with holo reticle,
# pistol-grip only (no stock) with gold engraving.
# Part research (pump shotgun / shroud): barrel inside a ventilated heat shield with a top vent rib; tubular magazine under the
# barrel capped by a magazine cap + barrel clamp; slide-action fore-end on action bars; receiver with ejection port, shell lifter
# and loading port underneath, safety button behind the trigger, optic on a receiver rail. All parts touch (conn_check = 0).
# Ref: Legendary Grade/One Of The Best.jpg (faces left, levelled shear 0.06). 1310 px ~ 800 mm -> 0.6 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'otb', 'assets_leg_otb', 'otb.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 35, 300, 0.6
C0 = (-0.4, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.35, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.75), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.75), C0),
         'q_front_low': (rel(1.1, -1.0, -0.4), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.4), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Shield', 'Barrel', 'Receiver', 'Optic'], 'lower': ['MagTube', 'Pump', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['vio'] = wornH('otb_vio', '#4a2a8a', '#3a2278', metal=0.85, rough=0.25, wear='#a090d0', edge=0.6, patch=0.4, scratch=0.3, seed=10701)
    M['gm'] = wornH('otb_gm', '#4a4c52', '#3e4046', metal=1.0, rough=0.3, wear='#a0a4aa', edge=0.6, patch=0.4, scratch=0.5, seed=10702)
    M['gold'] = wornH('otb_gold', '#c8a050', '#b89040', metal=1.0, rough=0.2, wear='#f0dca0', edge=0.5, seed=10703)
    M['dk'] = wornH('otb_dk', '#18181e', '#121218', metal=0.7, rough=0.4, wear='#505058', edge=0.7, seed=10704)
    M['glass'] = wornH('otb_gl', '#40a8a8', '#309898', metal=0.2, rough=0.1, wear='#a0e0e0', edge=0.2, seed=10705)
    energy('vglow', '#b060ff', 2.6)
    energy('cyan', '#40f0f0', 1.6)

GLOW = []
def scroll(pts, sgn, y, m, r=0.5): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
SH = [(60, 215), (730, 220), (740, 245), (1000, 245), (1000, 360), (60, 370)]
def build_shield():
    s = cprism('Shield', cp(SH, 8), 11.0, 8.0)
    through(s, cp([(160, 265), (330, 265), (440, 300), (430, 340), (170, 345)], 10), ch=0.6, hw=30)
    through(s, cp([(490, 265), (690, 265), (690, 345), (485, 345), (530, 300)], 10), ch=0.6, hw=30)
    parts = [mat(bevel(s, 1.5, 1), M['vio'])]
    sb = sband('sb', cp(SH, 8), 18.0, 14.0, 230, 360)
    through(sb, cp([(160, 265), (330, 265), (440, 300), (430, 340), (170, 345)], 10), ch=0.6, hw=30)
    through(sb, cp([(490, 265), (690, 265), (690, 345), (485, 345), (530, 300)], 10), ch=0.6, hw=30)
    through(sb, rrect(740, 255, 1010, 365, 4), ch=0.4, hw=30)
    parts.append(mat(bevel(sb, 2.0, 1), M['vio']))
    gp = sband('gp', cp([(600, 260), (1000, 255), (1000, 360), (620, 360)], 6), 15.0, 11.0, 255, 360)
    parts.append(mat(bevel(gp, 1.0, 1), M['gm']))
    for sgn in (1, -1):
        for k in range(4):
            o = k * 10
            parts.append(scroll([(340 + o, 262 + o * 0.6), (380, 300 - o * 0.2), (420 - o, 262 + o * 0.6)], sgn, 16.5, M['gm'], 1.6))
        for c in (((70, 280), (120, 320), (90, 360), (140, 350)), ((90, 260), (150, 330)), ((780, 290), (830, 300), (870, 290)),
                  ((180, 240), (330, 240)), ((470, 240), (690, 240))):
            parts.append(scroll(list(c), sgn, 18.4, M['gold']))
        pl = cprism('afp', cp([(790, 270), (990, 265), (990, 340), (790, 345)], 6), 1.4, 0.5, sgn * 16.0)
        parts.append(mat(bevel(pl, 0.2, 1), M['vio']))
        parts += dstamp(['AETHERIS', 'FORGE'], 900, 295, sgn, 17.4, 90.0, M['gold'])
        parts.append(mat(gbox('gbar', X(990), X(780), *yy(sgn, 15.5, 17.6), Z(350), Z(343)), M['gold']))
        parts += dscrews([(90, 300), (140, 300), (715, 300)], sgn, 17.0, 2.4, M['gold'], 0.5)
    rib = cprism('rib', cp([(60, 185), (735, 190), (735, 215), (60, 215)], 3), 9.0, 2.0)
    for x in range(140, 700, 100): through(rib, rrect(x, 192, x + 60, 205, 5), ch=0.3, hw=20)
    parts.append(mat(bevel(rib, 0.4, 1), M['gm']))
    parts.append(mat(gbox('ribcap', X(75), X(60), -10.0, 10.0, Z(215), Z(195)), M['gm']))
    return join('Shield', parts)
def build_barrel():
    parts = [mat(plathe('Barrel', [(X(20), 0), (X(20), 18.0), (X(1000), 18.0), (X(1000), 0)], 24, Z(300)), M['dk'])]
    parts.append(mat(plathe('mz', [(X(15), 0), (X(15), 26.0), (X(60), 26.0), (X(60), 0)], 24, Z(300)), M['gold']))
    for k in range(3):
        cut(parts[-1], gbox('mzs', X(30), X(10), -3.0, 3.0, Z(300 + 30), Z(300 + 15)) if False else gbox('mzs', X(25 + k * 12 + 5), X(25 + k * 12), -30.0, 30.0, Z(330), Z(320)))
    for sgn in (1, -1):
        for k in range(6):
            x = 200 + k * 40
            GLOW.append(mat(tube_path('coil', [Vector((X(x + dx), sgn * 6.0, Z(300 + 25 * math.sin(dx / 40 * 2 * math.pi)))) for dx in range(0, 41, 5)], 3.0, M['vglow'], 6), M['vglow']))
        for k in range(4):
            x = 500 + k * 45
            GLOW.append(mat(tube_path('coil2', [Vector((X(x + dx), sgn * 6.0, Z(300 + 25 * math.sin(dx / 45 * 2 * math.pi)))) for dx in range(0, 46, 5)], 3.0, M['vglow'], 6), M['vglow']))
    return join('Barrel', parts)
def build_magtube():
    parts = [mat(plathe('MagTube', [(X(40), 0), (X(40), 20.0), (X(50), 24.0), (X(330), 24.0), (X(330), 0)], 24, Z(415)), M['dk'])]
    parts.append(mat(plathe('cap', [(X(30), 0), (X(30), 16.0), (X(42), 22.0), (X(55), 22.0), (X(55), 0)], 24, Z(415)), M['gm']))
    parts.append(mat(gbox('clamp', X(330), X(250), -16.0, 16.0, Z(440), Z(370)), M['gm']))
    for sgn in (1, -1): parts.append(mat(cyl('cring', P(225, 410), 28.0, *yy(sgn, 8.0, 14.0), 'Y', 24), M['gold']))
    parts.append(mat(gbox('cl2', X(345), X(310), -14.0, 14.0, Z(470), Z(400)), M['gold']))
    return join('MagTube', parts)
PUMP = [(320, 390), (800, 390), (800, 430), (760, 470), (550, 515), (360, 500), (320, 450)]
def build_pump():
    p = cprism('Pump', cp(PUMP, 10), 18.0, 8.0)
    parts = [mat(bevel(p, 1.5, 1), M['vio'])]
    pb = sband('pb', cp(PUMP, 10), 21.0, 15.0, 425, 505)
    for x in range(380, 760, 40):
        for (ya, yb) in ((435, 465), (470, 498)):
            xo = x + (20 if ya > 450 else 0)
            pocket(pb, cp([(xo, ya + 8), (xo + 12, ya), (xo + 28, ya), (xo + 36, ya + 8), (xo + 28, yb - 2), (xo + 12, yb - 2)], 2), 21.0, depth=2.0, sides=(1, -1), ch=0.5) if xo + 36 < 770 else None
    parts.append(mat(bevel(pb, 1.5, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(scroll([(340, 420), (360, 410), (780, 410)], sgn, 18.8, M['gold']))
        parts += dstamp(['MODEL VOIDHAWK-P // LEGENDARY GRADE', 'SERIAL NUMBER'], 640, 412, sgn, 18.0, 180.0, M['gold'])
    for (a, b) in ((805, 830), (840, 870)):
        bd = cprism('band', cp([(a, 380), (b, 380), (b, 485), (a, 485)], 3), 21.0, 4.0)
        parts.append(mat(bevel(bd, 0.6, 1), M['gold']))
    parts.append(mat(gbox('pcore', X(890), X(795), -15.0, 15.0, Z(480), Z(385)), M['vio']))
    for sgn in (1, -1): parts.append(mat(gbox('abar', X(1000), X(885), *yy(sgn, 10.0, 13.0), Z(385), Z(372)), M['gm']))
    return join('Pump', parts)
REC = [(990, 220), (1290, 230), (1330, 270), (1330, 380), (1300, 390), (1100, 395), (990, 395)]
def build_receiver():
    r = cprism('Receiver', cp(REC, 10), 11.0, 8.0)
    parts = [mat(bevel(r, 1.5, 1), M['vio'])]
    rb = sband('rb', cp(REC, 10), 19.0, 14.0, 240, 330)
    through(rb, rrect(1045, 278, 1145, 305, 6), ch=0.4, hw=30)
    parts.append(mat(bevel(rb, 2.0, 1), M['vio']))
    lb = sband('lb', cp(REC, 10), 16.0, 12.0, 330, 395)
    for x in range(1150, 1290, 14): pocket(lb, rrect(x, 345, x + 120 if False else x + 7, 365, 2), 17.0, depth=1.5, sides=(1, -1), ch=0.2)
    parts.append(mat(bevel(lb, 1.5, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(gbox('port', X(1140), X(1050), *yy(sgn, 10.0, 12.0), Z(300), Z(283)), M['dk']))
        parts.append(mat(cyl('gb', P(1185, 290), 14.0, *yy(sgn, 18.5, 22.0), 'Y', 12), M['gold']))
        parts.append(mat(cyl('gb2', P(1190, 295), 6.0, *yy(sgn, 21.5, 23.5), 'Y', 10), M['dk']))
        for c in (((1010, 245), (1030, 270), (1010, 310)), ((1210, 260), (1260, 270), (1300, 300))):
            parts.append(scroll(list(c), sgn, 19.4, M['gold']))
        parts += dstamp(['MODEL VOIDHAWK-P // LEGENDARY GRADE'], 1145, 345, sgn, 16.0, 130.0, M['gold'])
        parts.append(mat(cyl('safe', P(1055, 355), 8.0, *yy(sgn, 16.5, 20.0), 'Y', 12), M['gold']))
        parts += dscrews([(1000, 250), (1320, 300), (1010, 380)], sgn, 11.0, 2.0, M['gold'], 0.5)
    tg = cprism('tg', cp([(1110, 390), (1200, 390), (1200, 445), (1130, 445), (1120, 435), (1185, 435), (1185, 400), (1110, 400)], 3), 6.0, 1.0)
    parts.append(mat(bevel(tg, 0.3, 1), M['dk']))
    rail = cprism('rail', cp([(1040, 215), (1260, 222), (1260, 235), (1040, 228)], 2), 10.0, 2.0)
    parts.append(mat(bevel(rail, 0.3, 1), M['gold']))
    return join('Receiver', parts)
def build_optic():
    o = cprism('Optic', cp([(1040, 215), (1100, 215), (1100, 185), (1085, 170), (1050, 170), (1040, 185)], 4), 12.0, 4.0)
    through(o, rrect(1050, 178, 1092, 205, 6), ch=0.3, hw=30)
    parts = [mat(bevel(o, 0.5, 1), M['dk'])]
    parts.append(mat(gbox('lens', X(1048), X(1043), -10.0, 10.0, Z(208), Z(175)), M['glass']))
    mt = cprism('omt', cp([(1095, 210), (1200, 213), (1200, 225), (1095, 225)], 3), 11.0, 2.0)
    parts.append(mat(bevel(mt, 0.3, 1), M['gold']))
    GLOW.append(mat(gbox('reti', X(1050), X(1046), -1.0, 1.0, Z(194), Z(190)), M['cyan']))
    return join('Optic', parts)
GRIP = [(1190, 390), (1300, 380), (1330, 540), (1340, 570), (1240, 585), (1225, 565), (1250, 530), (1200, 430)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 12.0, 9.0)
    parts = [mat(bevel(g, 1.5, 1), M['vio'])]
    gb = sband('gb', cp(GRIP, 10), 17.0, 13.0, 420, 560)
    parts.append(mat(bevel(gb, 1.5, 1), M['vio']))
    for sgn in (1, -1):
        for c in (((1215, 420), (1250, 410), (1290, 440), (1260, 480)), ((1260, 480), (1300, 520), (1320, 560)), ((1225, 440), (1260, 540))):
            parts.append(scroll(list(c), sgn, 17.5, M['gold']))
        parts.append(dknurl(1260, 1320, 450, 550, sgn, 17.0, 10, M['vio'], vertical=False))
    pad = cprism('gpad', cp([(1225, 570), (1340, 560), (1340, 595), (1235, 605)], 3), 15.0, 3.0)
    parts.append(mat(bevel(pad, 0.4, 1), M['vio']))
    return join('Grip', parts)
TRG = [(1155, 395), (1167, 395), (1170, 430), (1157, 425)]

def build_all():
    materials()
    O = {}
    O['Shield'] = build_shield(); O['Barrel'] = build_barrel(); O['MagTube'] = build_magtube(); O['Pump'] = build_pump()
    O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1160, 395), 'Pump': P3(560, 420)})

run(build_all, 'otb')
