# PRECISION DEFINED - "Voidstriker" violet bullpup marksman rifle: perforated silver suppressor, violet barrel sleeve, crystal energy
# cell collar with knurled silver rings, upper guide rod, front sight post, violet receiver with gold filigree borders and a
# roundel, slotted energy window with silver ribs, crystal plasma tubes along the top, gold-and-violet holographic scope plate on a
# gold optic housing, folding silver bipod, bullpup stock with trigger loop, gold trigger, large magazine with silver strap,
# gold-engraved cheek piece and violet butt.
# Part research (bullpup marksman): suppressor -> barrel -> gas/energy block with guide rod -> receiver behind the trigger (bullpup),
# magazine behind the grip, optic rail on the receiver top, bipod clamped at the receiver front, butt with cheek riser.
# Every part touches its neighbour (conn_check = 0).
# Ref: Legendary Grade/Precision Defined.jpg (faces left, levelled shear 0.13). 1355 px ~ 1080 mm -> 0.8 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'prd', 'assets_leg_prd', 'prd.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 5, 370, 0.8
C0 = (-0.54, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.35, 1.6, 0.55), C0),
         'q_front_hi': (rel(1.35, 1.1, 0.9), C0), 'q_rear_hi': (rel(-1.35, 1.1, 0.9), C0),
         'q_front_low': (rel(1.35, -1.2, -0.5), C0), 'q_rear_right': (rel(-1.35, -1.3, 0.5), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.5), C0), 'under': (rel(0.0, 0.001, -2.5), C0)}
GROUPS = {'upper': ['Barrel', 'Receiver', 'Optic', 'Bipod'], 'lower': ['Stock', 'Trigger'], 'attach': ['Magazine']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['vio'] = wornH('prd_vio', '#3a1a70', '#2a1260', metal=0.85, rough=0.2, wear='#9a80d0', edge=0.6, patch=0.4, scratch=0.3, seed=11201)
    M['sil'] = wornH('prd_sil', '#b8bcc4', '#a8acb4', metal=1.0, rough=0.22, wear='#ffffff', edge=0.5, scratch=0.4, seed=11202)
    M['gold'] = wornH('prd_gold', '#c8a058', '#b89048', metal=1.0, rough=0.2, wear='#f0dca8', edge=0.5, seed=11203)
    M['dk'] = wornH('prd_dk', '#18141e', '#120e18', metal=0.7, rough=0.4, wear='#50485a', edge=0.7, seed=11204)
    M['crys'] = wornH('prd_crys', '#6a3ac0', '#8a4ad0', metal=0.3, rough=0.08, wear='#d0b0ff', edge=0.3, seed=11205)
    energy('vglow', '#a050ff', 2.4)

GLOW = []
def scroll(pts, sgn, y, m, r=0.6): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
def ring(n, a, b, r, z, m, segs=24): return mat(plathe(n, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(z)), m)
def build_barrel():
    sup = mat(plathe('Barrel', [(X(5), 0), (X(5), 24.0), (X(200), 24.0), (X(260), 13.0), (X(262), 0)], 24, Z(372)), M['sil'])
    cut(sup, plathe('bore', [(X(-5), 0), (X(-5), 15.0), (X(40), 15.0), (X(40), 0)], 20, Z(372)))
    for i in range(7):
        for k, z in enumerate((352, 372, 392)):
            for sgn in (1, -1): cut(sup, cyl('h', P(40 + i * 24 + (12 if k == 1 else 0), z), 4.5, *yy(sgn, 14.0, 30.0), 'Y', 10))
    parts = [sup, mat(plathe('bin', [(X(10), 0), (X(10), 16.0), (X(195), 16.0), (X(195), 0)], 20, Z(372)), M['vio'])]
    parts.append(ring('bar', 255, 340, 14.0, 372, M['vio']))
    parts.append(ring('col', 335, 500, 20.0, 372, M['sil']))
    for x in range(440, 495, 9): parts.append(ring('kn', x, x + 5, 22.5, 372, M['sil']))
    GLOW.append(ring('cell', 370, 432, 21.0, 380, M['vglow'], 16))
    parts.append(ring('rod', 300, 500, 6.0, 330, M['sil']))
    parts.append(mat(gbox('rc', X(312), X(300), -8.0, 8.0, Z(372), Z(325)), M['sil']))
    return join('Barrel', parts)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def build_receiver():
    st = []
    st += ostep(478, 492, 305, 452, 13.0, 5, 4, 16.0, 300, 458)
    st += ostep(492, 520, 300, 458, 16.0, 6, 5, 19.0, 298, 462)
    st += ostep(520, 600, 298, 462, 19.0, 8, 7)
    st += ostep(600, 700, 296, 466, 20.5, 8, 8)
    st += ostep(700, 832, 298, 462, 19.0, 8, 7)
    st += ostep(832, 856, 286, 470, 22.5, 9, 8)
    st += ostep(856, 1000, 312, 462, 20.0, 9, 7, 19.5, 328, 455)
    r = oloft('Receiver', st, crown=0.72, sh=0.5)
    parts = [mat(r, M['vio'])]
    for sgn in (1, -1):
        # layered side plates at distinct depths with gold borders
        parts.append(PL([(530, 315), (820, 315), (830, 375), (540, 378)], sgn, 18.6 * 0.9 + 2.0, M['vio'], 1.2))
        parts.append(PL([(540, 425), (830, 425), (845, 452), (560, 455)], sgn, 20.0, M['vio'], 1.4))
        parts.append(scroll([(530, 314), (820, 314), (832, 376), (540, 379), (530, 314)], sgn, 19.9, M['gold'], 1.0))
        parts.append(scroll([(540, 424), (830, 424), (846, 453), (558, 456)], sgn, 21.5, M['gold'], 1.0))
        # energy window: dark recess, glow, silver ribs
        parts.append(PL([(615, 384), (795, 384), (795, 420), (615, 420)], sgn, 19.5, M['dk'], 0.8))
        GLOW.append(PL([(622, 390), (788, 390), (788, 414), (622, 414)], sgn, 20.4, M['vglow'], 0.3, 0.1))
        for x in range(626, 786, 14): parts.append(mat(bevel(gbox('rib', X(x + 7), X(x), *yy(sgn, 19.0, 22.2), Z(420), Z(384)), 0.6, 1), M['sil']))
        # roundel: gold ring, violet disc, silver latch
        parts.append(mat(bevel(cyl('rnd', P(575, 347), 24.0, *yy(sgn, 18.0, 21.6), 'Y', 16), 0.8, 1), M['gold']))
        parts.append(mat(bevel(cyl('rnd2', P(575, 347), 18.0, *yy(sgn, 19.0, 22.4), 'Y', 16), 0.8, 1), M['vio']))
        parts.append(mat(bevel(gbox('rbar', X(595), X(555), *yy(sgn, 21.0, 24.0), Z(354), Z(340)), 0.8, 1), M['sil']))
        parts += dstamp(['AETHERIS ARMS MK V', 'VOIDSTRIKER'], 925, 352, sgn, 19.6, 70.0, M['gold'])
        parts.append(PL([(868, 330), (995, 330), (995, 400), (875, 405)], sgn, 18.6, M['vio'], 1.0))
        parts.append(scroll([(960, 335), (990, 380), (975, 440)], sgn, 20.2, M['gold'], 1.0))
        parts += dscrews([(520, 440), (845, 300), (980, 445)], sgn, 19.5, 2.8, M['sil'], 0.6)
        # side crystal energy tube (ref: long glowing tube along the upper receiver)
        parts.append(mat(plathe('stb', [(X(640), 0), (X(640), 8.0), (X(828), 8.0), (X(828), 0)], 12, Z(338), sgn * 19.0), M['crys']))
        GLOW.append(mat(plathe('stg', [(X(648), 0), (X(648), 5.5), (X(820), 5.5), (X(820), 0)], 8, Z(338), sgn * 21.0), M['vglow']))
        for xc in (634, 822): parts.append(mat(bevel(plathe('stc', [(X(xc), 0), (X(xc), 10.0), (X(xc + 12), 10.0), (X(xc + 12), 0)], 12, Z(338), sgn * 19.0), 0.6, 1), M['sil']))
        for c in (((545, 330), (565, 322), (590, 326), (610, 318)), ((560, 372), (600, 365), (640, 370)), ((560, 440), (590, 432), (620, 440), (650, 432)),
                  ((870, 390), (900, 380), (930, 392), (960, 382)), ((880, 345), (905, 338), (930, 346))):
            parts.append(scroll(list(c), sgn, 20.3 if c[0][1] < 400 else 21.6, M['gold'], 0.7))
        # collar ring detail
        parts.append(mat(bevel(gbox('cl', X(852), X(836), *yy(sgn, 20.0, 24.0), Z(468), Z(288)), 1.2, 1), M['sil']))
    # top crystal tubes: round, clamped, silver caps
    for x0, x1, z in ((505, 690, 282), (870, 1000, 312)):
        parts.append(mat(plathe('tt', [(X(x0), 0), (X(x0), 9.0), (X(x1), 9.0), (X(x1), 0)], 16, Z(z)), M['crys']))
        GLOW.append(mat(plathe('tg', [(X(x0 + 8), 0), (X(x0 + 8), 6.0), (X(x1 - 8), 6.0), (X(x1 - 8), 0)], 10, Z(z)), M['vglow']))
        for xc in (x0 - 6, x1 - 6): parts.append(mat(bevel(plathe('cap', [(X(xc), 0), (X(xc), 11.5), (X(xc + 12), 11.5), (X(xc + 12), 0)], 12, Z(z)), 0.6, 1), M['sil']))
        for xc in range(x0 + 40, x1 - 20, 60): parts.append(mat(gbox('clamp', X(xc + 8), X(xc), -7.0, 7.0, Z(z + 14), Z(z)), M['sil']))
    fs = cprism('fs', cp([(445, 262), (500, 262), (505, 308), (450, 308)], 6), 9.0, 4.0)
    parts.append(mat(bevel(fs, 0.6, 1), M['sil']))
    for sgn in (1, -1): parts.append(mat(gbox('fe', X(492), X(452), *yy(sgn, 3.0, 8.0), Z(262), Z(240)), M['sil']))
    # silver lower handguard strip under the receiver
    parts.append(mat(oloft('hgs', ostep(790, 1000, 452, 476, 15.0, 5, 4), crown=0.85), M['sil']))
    return join('Receiver', parts)
def build_optic():
    st = ostep(955, 972, 252, 332, 15.0, 6, 3, 19.0, 240, 332) + ostep(972, 1060, 240, 332, 19.0, 8, 3) + ostep(1060, 1088, 240, 300, 19.0, 8, 3, 15.0, 252, 300)
    o = oloft('Optic', st, crown=0.7, sh=0.45)
    through(o, rrect(1000, 262, 1050, 290, 5), ch=0.3, hw=30)
    parts = [mat(o, M['gold'])]
    for sgn in (1, -1): parts.append(PL([(985, 300), (1055, 300), (1055, 322), (985, 322)], sgn, 18.2, M['dk'], 1.0))
    # holo screen: gold frame + glowing face + reticle rings
    fr = cprism('frame', cp([(800, 150), (918, 165), (922, 292), (804, 284)], 8), 4.0, 1.5)
    through(fr, rrect(816, 178, 906, 270, 4), ch=0.3, hw=30)
    parts.append(mat(bevel(fr, 0.4, 1), M['gold']))
    GLOW.append(mat(cprism('sg', cp([(812, 164), (908, 176), (911, 280), (815, 274)], 4), 1.0, 0.3), M['vglow']))
    for r in (14.0, 26.0):
        pts = [Vector((X(862) + r * math.cos(t * math.pi / 12), 1.6, Z(222) + r * math.sin(t * math.pi / 12))) for t in range(25)]
        parts.append(mat(tube_path('ret', pts, 0.6, M['gold'], 6), M['gold']))
    for (x0, y0, x1, y1) in ((822, 148, 858, 162), (870, 280, 912, 296)): parts.append(mat(bevel(gbox('hinge', X(x1), X(x0), -6.0, 6.0, Z(y1), Z(y0)), 0.5, 1), M['gold']))
    arm = cprism('arm', cp([(905, 268), (972, 250), (978, 272), (912, 294)], 3), 5.0, 1.5)
    parts.append(mat(bevel(arm, 0.4, 1), M['gold']))
    parts.append(mat(oloft('omt', ostep(955, 1080, 328, 340, 12.0, 3, 2), crown=0.85), M['dk']))
    return join('Optic', parts)
def build_bipod():
    parts = [mat(bevel(gbox('Bipod', X(565), X(505), -14.0, 14.0, Z(478), Z(455)), 2.0, 1), M['sil'])]
    parts.append(mat(cyl('piv', P(540, 468), 11.0, -16.0, 16.0, 'Y', 12), M['sil']))
    for sgn, foot in ((1, (255, 545)), (-1, (320, 610))):
        a = Vector((X(535), sgn * 9.0, Z(470))); b = Vector((X(foot[0] + 18), sgn * 15.0, Z(foot[1] - 12)))
        m = a.lerp(b, 0.55)
        parts.append(mat(tube_path('leg', [a, m], 7.0, M['sil'], 4), M['sil']))
        parts.append(mat(tube_path('leg2', [m, b], 5.0, M['sil'], 4), M['sil']))
        parts.append(mat(tube_path('lock', [a.lerp(b, 0.5), a.lerp(b, 0.6)], 7.6, M['dk'], 6), M['dk']))
        parts.append(mat(bevel(gbox('ft', X(foot[0] + 24), X(foot[0] - 4), *yy(sgn, 4.0, 28.0), Z(foot[1] + 26), Z(foot[1] - 26)), 2.0, 1), M['sil']))
        parts.append(mat(cyl('fk', P(foot[0] + 18, foot[1] - 12), 6.5, *yy(sgn, 8.0, 22.0), 'Y', 10), M['dk']))
    return join('Bipod', parts)
def build_stock():
    st = ostep(998, 1200, 328, 425, 19.5, 9, 6, 17.5, 330, 460) + ostep(1200, 1288, 330, 460, 17.5, 8, 6, 15.5, 338, 462)
    st += ostep(1288, 1300, 334, 548, 15.5, 7, 6, 18.5, 334, 548) + ostep(1300, 1358, 334, 548, 18.5, 8, 6, 16.0, 340, 545)
    s = oloft('Stock', st, crown=0.74, sh=0.5)
    through(s, rrect(1060, 405, 1150, 445, 18), ch=0.5, hw=40)
    parts = [mat(s, M['vio'])]
    lo = cprism('lo', cp([(800, 455), (1000, 420), (1050, 500), (950, 548), (905, 542), (905, 470)], 10), 16.0, 9.0)
    through(lo, rrect(932, 452, 990, 515, 22), ch=0.5, hw=30)
    parts.append(mat(bevel(lo, 1.5, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(PL([(1292, 342), (1352, 346), (1340, 445), (1300, 440)], sgn, 18.6, M['gold'], 1.4, 0.6))
        for k in range(5): parts.append(mat(gbox('kn', X(1345), X(1298), *yy(sgn, 19.0, 20.6), Z(356 + k * 18 + 6), Z(356 + k * 18)), M['dk']))
        parts.append(scroll([(1020, 450), (1060, 500), (1080, 540)], sgn, 16.6, M['gold'], 1.0))
        parts.append(mat(bevel(cyl('ins', P(1255, 400), 16.0, *yy(sgn, 15.0, 18.6), 'Y', 4), 0.6, 1), M['gold']))
        parts.append(mat(bevel(gbox('pill', X(1232), X(1182), *yy(sgn, 16.0, 19.5), Z(446), Z(426)), 1.5, 1), M['sil']))
        parts.append(PL([(1170, 345), (1280, 352), (1280, 380), (1170, 375)], sgn, 16.2, M['vio'], 1.0))
        for c in (((1020, 365), (1060, 357), (1100, 367), (1140, 359)), ((1160, 395), (1200, 388), (1230, 398)), ((1010, 400), (1040, 392), (1060, 402))):
            parts.append(scroll(list(c), sgn, 18.4, M['gold'], 0.7))
        parts.append(mat(bevel(gbox('sr', X(1290), X(1010), *yy(sgn, 14.0, 17.5), Z(470), Z(460)), 0.8, 1), M['sil']))
    parts.append(mat(bevel(gbox('pad', X(1362), X(1340), -15.0, 15.0, Z(550), Z(336)), 1.5, 1), M['dk']))
    return join('Stock', parts)
MAG = [(1010, 470), (1200, 470), (1230, 600), (1230, 680), (1100, 680), (1050, 620), (1010, 560)]
def build_mag():
    m = cprism('Magazine', cp(MAG, 14), 15.0, 7.0)
    for y in range(565, 660, 22): pocket(m, rrect(1112, y, 1205, y + 11, 4), 15.0, depth=3.0, sides=(1, -1), ch=0.6)
    parts = [mat(bevel(m, 1.2, 1), M['vio'])]
    for sgn in (1, -1):
        parts.append(mat(tube_path('strap', [Vector((X(x), sgn * 15.6, Z(y))) for x, y in ((1050, 625), (1110, 535), (1200, 520), (1212, 600))], 3.0, M['sil'], 6), M['sil']))
        parts.append(PL([(1020, 480), (1100, 480), (1100, 600), (1040, 560)], sgn, 15.0, M['vio'], 1.2))
    parts.append(mat(bevel(gbox('mb', X(1238), X(1092), -16.5, 16.5, Z(692), Z(672)), 2.0, 1), M['dk']))
    return join('Magazine', parts)
TRG = [(960, 440), (980, 440), (990, 482), (975, 488), (968, 462)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Bipod'] = build_bipod()
    O['Stock'] = build_stock(); O['Magazine'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(970, 440), 'Magazine': P3(1100, 470), 'Bipod': P3(540, 465)})

run(build_all, 'prd')
