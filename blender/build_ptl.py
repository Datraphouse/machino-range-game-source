# PLATINUM LASER - "AF-M4 Voidstrider" violet bullpup laser rifle: violet front nose block with twin bore openings and gold filigree,
# gunmetal upper laser tube with ribbed collar, faceted violet crystal capacitor sleeve, lower secondary emitter tube with a knurled
# coupler, long gunmetal sweep frame curving up into the receiver, violet roundel plate "Aetheris Foundry", braided violet power
# cables, red-dot optic with holo reticle, crystal stock cell, violet butt with gold trim, carbon/crystal power-cell magazine behind
# the grip, violet pistol grip with gold piping.
# Part research (bullpup laser/energy rifle): emitter + focusing lens assembly at the front, beam tube to a capacitor bank, power
# cell inserted behind the trigger (bullpup), cables from cell to capacitor, trigger linkage bar running forward to the grip,
# optic on the receiver top rail, butt with recoil pad. Every part touches its neighbour (conn_check = 0).
# Ref: Legendary Grade/Platinum Laser.jpg (faces left, levelled shear 0.12). 1340 px ~ 900 mm -> 0.67 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'ptl', 'assets_leg_ptl', 'ptl.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 265, 0.67
C0 = (-0.45, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.45, 0.48), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.42), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Nose', 'Tubes', 'Frame', 'Optic'], 'lower': ['Grip', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['vio'] = wornH('ptl_vio', '#4a22a0', '#3a1a88', metal=0.85, rough=0.18, wear='#a090e0', edge=0.6, patch=0.4, scratch=0.3, seed=10901)
    M['gm'] = wornH('ptl_gm', '#5a5c60', '#4a4c50', metal=1.0, rough=0.25, wear='#b0b4b8', edge=0.6, patch=0.4, scratch=0.5, seed=10902)
    M['gold'] = wornH('ptl_gold', '#c8a860', '#b89850', metal=1.0, rough=0.2, wear='#f0e0b0', edge=0.5, seed=10903)
    M['dk'] = wornH('ptl_dk', '#18181e', '#121218', metal=0.7, rough=0.4, wear='#505058', edge=0.7, seed=10904)
    M['crys'] = wornH('ptl_crys', '#6a3ac0', '#8a4ad0', metal=0.3, rough=0.08, wear='#d0b0ff', edge=0.3, seed=10905)
    M['glass'] = wornH('ptl_gl', '#40a8a8', '#309898', metal=0.2, rough=0.1, wear='#a0e0e0', edge=0.2, seed=10906)
    energy('vglow', '#a050ff', 2.2)

GLOW = []
def scroll(pts, sgn, y, m, r=0.5): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
def ring(n, a, b, r, z, m, segs=24): return mat(plathe(n, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(z)), m)
NOSE = [(15, 210), (150, 215), (300, 400), (390, 420), (390, 490), (15, 490)]
def build_nose():
    n = oloft('Nose', ostep(15, 30, 214, 486, 15.0, 8, 8, 18.0, 210, 490) + ostep(30, 150, 210, 490, 18.0, 12, 12, 18.0, 216, 490) + ostep(150, 300, 216, 490, 18.0, 12, 12, 18.0, 395, 490) + ostep(300, 392, 395, 490, 18.0, 10, 10, 15.0, 420, 488), crown=0.78, sh=0.45)
    for z in (300, 440): cut(n, cyl('bore', P(15, z), 12.0, -9.0, 9.0, 'X', 16) if False else plathe('bore', [(X(5), 0), (X(5), 12.0), (X(60), 12.0), (X(60), 0)], 16, Z(z)))
    parts = [mat(n, M['vio'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(cprism('np1', cp([(40, 240), (140, 244), (270, 400), (370, 425), (370, 470), (40, 470)], 8), 1.6, 0.6, sgn * 18.0), 0.2, 1), M['vio']))
        parts.append(mat(bevel(cprism('np2', cp([(60, 380), (300, 430), (360, 440), (360, 462), (60, 462)], 6), 1.4, 0.5, sgn * 19.4), 0.2, 1), M['vio']))
        for k in range(6): parts.append(mat(bevel(gbox('ng', X(300 + k * 10 + 5), X(300 + k * 10), *yy(sgn, 19.0, 21.6), Z(458), Z(436)), 0.4, 1), M['dk']))
        parts.append(mat(gbox('nt', X(370), X(40), *yy(sgn, 18.5, 20.2), Z(476), Z(470)), M['gold']))
    for sgn in (1, -1):
        for c in (((80, 230), (130, 235), (160, 260)), ((85, 380), (100, 420), (150, 440), (270, 430)), ((210, 410), (260, 400), (290, 420))):
            parts.append(scroll(list(c), sgn, 18.6, M['gold']))
        parts.append(mat(gbox('sw', X(185), X(100), *yy(sgn, 17.5, 20.0), Z(335), Z(318)), M['gold']))
        for (x, y) in ((60, 265), (75, 265), (68, 278)): parts.append(mat(cyl('vh', P(x, y), 3.0, *yy(sgn, 15.5, 18.6), 'Y', 8), M['dk']))
        parts.append(mat(gbox('slot', X(70), X(60), *yy(sgn, 16.5, 18.6), Z(440), Z(380)), M['dk']))
    parts.append(ring('ring1', 15, 30, 16.0, 300, M['gm']))
    parts.append(ring('ring2', 15, 30, 16.0, 440, M['gm']))
    return join('Nose', parts)
def build_tubes():
    parts = [ring('Tubes', 150, 400, 24.0, 260, M['gm'])]
    for x in range(320, 395, 10): parts.append(ring('rb', x, x + 5, 26.5, 260, M['gm']))
    parts.append(mat(plathe('cr', [(X(395), 0), (X(395), 24.0), (X(410), 32.0), (X(760), 32.0), (X(775), 24.0), (X(775), 0)], 6, Z(270)), M['crys']))
    GLOW.append(ring('cg', 420, 750, 20.0, 270, M['vglow'], 12))
    for ph in (0.0, 2.1, 4.2):
        GLOW.append(mat(tube_path('sw', [Vector((X(420 + t * 4), 31.2 * math.cos(ph + t * 0.09), Z(270) + 31.2 * math.sin(ph + t * 0.09))) for t in range(82)], 1.6, M['vglow'], 6), M['vglow']))
    for x in (395, 760): parts.append(ring('cc', x, x + 18, 33.5, 270, M['gold']))
    parts.append(ring('t2', 210, 420, 14.0, 345, M['gm']))
    for x in range(360, 420, 8): parts.append(ring('kn', x, x + 4, 17.0, 345, M['gm']))
    parts.append(ring('t2b', 420, 700, 10.0, 345, M['dk']))
    parts.append(mat(gbox('brace', X(620), X(600), -10.0, 10.0, Z(345), Z(300)), M['dk']))
    return join('Tubes', parts)
FR = [(300, 380), (600, 360), (760, 290), (800, 240), (1000, 235), (1010, 450), (900, 470), (700, 470), (690, 455), (390, 470)]
def build_frame():
    f = oloft('Frame', ostep(300, 320, 384, 470, 10.0, 5, 4, 13.0, 382, 470) + ostep(320, 600, 382, 470, 13.0, 7, 5, 14.0, 362, 470) + ostep(600, 760, 362, 470, 14.0, 8, 5, 16.0, 292, 470) + ostep(760, 800, 292, 470, 16.0, 9, 6, 17.0, 242, 462) + ostep(800, 1010, 242, 462, 17.0, 10, 6, 17.0, 236, 452), crown=0.72, sh=0.5)
    parts = [mat(bevel(f, 1.5, 1), M['gm'])]
    fb = sband('fb', cp(FR, 10), 17.0, 10.0, 395, 465)
    parts.append(mat(bevel(fb, 1.5, 1), M['vio']))
    for sgn in (1, -1):
        rd = cprism('rd', cp([(820, 260), (900, 245), (1000, 255), (1000, 420), (900, 430), (830, 380)], 10), 1.6, 0.6, sgn * 13.0)
        parts.append(mat(bevel(rd, 0.3, 1), M['vio']))
        parts.append(scroll([(780, 330), (820, 270), (900, 250), (990, 250)], sgn, 14.6, M['gold'], 1.2))
        parts.append(scroll([(810, 400), (850, 430), (990, 430)], sgn, 14.6, M['gold'], 1.2))
        parts.append(mat(cyl('rdl', P(885, 345), 22.0, *yy(sgn, 14.0, 15.4), 'Y', 24), M['vio']))
        parts.append(mat(cyl('rdl2', P(885, 345), 16.0, *yy(sgn, 15.0, 16.0), 'Y', 24), M['gold']))
        parts += dstamp(['AETHERIS', 'FOUNDRY'], 885, 380, sgn, 14.6, 40.0, M['gold'])
        parts += dstamp(['AF-M4 VOIDSTRIDER // LEGENDARY GRADE'], 500, 425, sgn, 17.0, 170.0, M['gold'])
        parts += dstamp(['SERIAL NO. 883-921'], 630, 405, sgn, 17.0, 80.0, M['gold'])
        parts += dstamp(['AF-M4 VOIDSTRIDER'], 940, 296, sgn, 14.6, 70.0, M['gold'])
        ej = cprism('ej', cp([(915, 310), (1000, 310), (1000, 345), (915, 345)], 3), 1.2, 0.4, sgn * 14.6)
        parts.append(mat(bevel(ej, 0.2, 1), M['gm']))
        parts.append(scroll([(330, 405), (600, 392)], sgn, 13.6, M['gold'], 0.8))
        parts += dscrews([(770, 410), (980, 440)], sgn, 17.0, 2.2, M['gm'], 0.5)
    tg = cprism('tg', cp([(760, 455), (880, 455), (870, 540), (800, 545), (780, 530), (855, 525), (855, 470), (770, 470)], 3), 6.0, 1.5)
    parts.append(mat(bevel(tg, 0.3, 1), M['gm']))
    return join('Frame', parts)
def build_optic():
    o = cprism('Optic', cp([(820, 205), (960, 205), (960, 175), (935, 140), (880, 140), (850, 180)], 4), 13.0, 4.0)
    through(o, rrect(870, 150, 950, 195, 10), ch=0.3, hw=30)
    parts = [mat(bevel(o, 0.6, 1), M['gm'])]
    parts.append(mat(gbox('lens', X(872), X(866), -11.0, 11.0, Z(195), Z(150)), M['glass']))
    mt = cprism('omt', cp([(775, 210), (980, 205), (985, 240), (780, 245)], 3), 13.0, 3.0)
    parts.append(mat(bevel(mt, 0.4, 1), M['dk']))
    for sgn in (1, -1): parts.append(mat(cyl('knob', P(955, 200), 8.0, *yy(sgn, 13.0, 17.0), 'Y', 12), M['dk']))
    GLOW.append(mat(gbox('reti', X(870), X(868), -1.0, 1.0, Z(176), Z(170)), M['vglow']))
    return join('Optic', parts)
GRIP = [(870, 470), (940, 460), (1010, 650), (990, 665), (925, 665), (880, 560)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 13.0, 8.0)
    parts = [mat(bevel(g, 1.5, 1), M['vio'])]
    gb = sband('gb', cp(GRIP, 10), 16.0, 10.0, 520, 640)
    parts.append(mat(bevel(gb, 1.5, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(scroll([(935, 470), (930, 520), (995, 650)], sgn, 16.6, M['gold'], 0.8))
        parts.append(scroll([(885, 560), (925, 655)], sgn, 13.6, M['gold'], 0.8))
    parts.append(mat(gbox('gpad', X(1015), X(915), -15.0, 15.0, Z(670), Z(650)), M['gm']))
    return join('Grip', parts)
def build_mag():
    m = cprism('Magazine', cp([(1030, 440), (1150, 440), (1150, 670), (1120, 695), (1020, 690)], 4), 15.0, 6.0)
    through(m, rrect(1045, 470, 1100, 660, 8), ch=0.4, hw=30)
    parts = [mat(bevel(m, 1.2, 1), M['vio'])]
    parts.append(mat(gbox('cell', X(1105), X(1040), -10.0, 10.0, Z(665), Z(465)), M['crys']))
    for k in range(6):
        GLOW.append(mat(gbox('cg', X(1095), X(1050), -10.5, 10.5, Z(490 + k * 30 + 4), Z(490 + k * 30)), M['vglow']))
    for sgn in (1, -1): parts.append(scroll([(1030, 450), (1145, 450), (1145, 665), (1120, 688), (1025, 685)], sgn, 15.5, M['gold'], 1.0))
    for sgn in (1, -1):
        parts.append(mat(tube_path('cab', [Vector((X(x), sgn * 12.0, Z(y))) for x, y in ((1050, 450), (1030, 400), (1050, 340), (1100, 280))], 4.0, M['vio'], 8), M['vio']))
        parts.append(mat(tube_path('cab2', [Vector((X(x), sgn * 8.0, Z(y))) for x, y in ((1080, 450), (1070, 400), (1090, 340), (1120, 290))], 3.0, M['crys'], 8), M['crys']))
    return join('Magazine', parts)
STOCK = [(1000, 235), (1140, 245), (1300, 290), (1350, 290), (1335, 490), (1270, 495), (1260, 420), (1010, 420)]
def build_stock():
    s = oloft('Stock', ostep(1000, 1140, 236, 420, 15.0, 9, 6, 14.0, 246, 420) + ostep(1140, 1300, 246, 420, 14.0, 9, 6, 12.0, 290, 418), crown=0.72, sh=0.5)
    parts = [mat(s, M['gm'])]
    cr = cprism('scell', cp([(1060, 245), (1140, 245), (1290, 290), (1290, 370), (1080, 370)], 8), 17.0, 10.0)
    parts.append(mat(bevel(cr, 1.0, 1), M['crys']))
    GLOW.append(mat(gbox('sg', X(1270), X(1100), -14.0, 14.0, Z(355), Z(300)), M['vglow']))
    bt = cprism('butt', cp([(1280, 290), (1355, 285), (1340, 495), (1270, 500), (1260, 420)], 14), 17.0, 7.0)
    parts.append(mat(bevel(bt, 1.5, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(scroll([(1300, 300), (1310, 420), (1285, 490)], sgn, 16.6, M['gold'], 1.2))
        parts.append(mat(gbox('rail', X(1300), X(1100), *yy(sgn, 11.5, 14.5), Z(415), Z(395)), M['gold']))
        for x in range(1110, 1290, 16): parts.append(mat(gbox('rk', X(x + 6), X(x), *yy(sgn, 14.0, 15.5), Z(412), Z(398)), M['dk']))
    parts.append(mat(gbox('pad', X(1360), X(1345), -14.0, 14.0, Z(495), Z(285)), M['dk']))
    return join('Stock', parts)
TRG = [(815, 455), (828, 455), (832, 505), (818, 498)]

def build_all():
    materials()
    O = {}
    O['Nose'] = build_nose(); O['Tubes'] = build_tubes(); O['Frame'] = build_frame(); O['Optic'] = build_optic()
    O['Grip'] = build_grip(); O['Magazine'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(820, 455), 'Magazine': P3(1090, 440)})

run(build_all, 'ptl')
