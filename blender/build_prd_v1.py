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
RCV = [(460, 300), (840, 300), (870, 330), (1000, 330), (1000, 460), (800, 460), (520, 460), (490, 410)]
def build_receiver():
    r = cprism('Receiver', cp(RCV, 10), 13.0, 8.0)
    parts = [mat(bevel(r, 1.5, 1), M['vio'])]
    ub = sband('ub', cp(RCV, 10), 18.0, 12.0, 380, 455)
    for x in range(625, 785, 16): through(ub, rrect(x, 388, x + 8, 418, 3), ch=0.3, hw=30)
    parts.append(mat(bevel(ub, 1.5, 1), M['vio']))
    GLOW.append(mat(gbox('rg', X(790), X(620), -12.0, 12.0, Z(416), Z(390)), M['vglow']))
    for sgn in (1, -1):
        parts.append(scroll([(500, 330), (840, 330), (860, 360)], sgn, 13.8, M['gold'], 1.0))
        parts.append(scroll([(535, 440), (620, 420), (800, 420)], sgn, 18.6, M['gold'], 1.0))
        parts.append(mat(cyl('rnd', P(575, 350), 22.0, *yy(sgn, 12.0, 15.0), 'Y', 20), M['gold']))
        parts.append(mat(cyl('rnd2', P(575, 350), 17.0, *yy(sgn, 13.5, 15.8), 'Y', 20), M['vio']))
        parts.append(mat(gbox('rbar', X(590), X(560), *yy(sgn, 15.0, 17.0), Z(355), Z(345)), M['sil']))
        parts += dstamp(['AETHERIS ARMS MK V', 'VOIDSTRIKER'], 920, 350, sgn, 13.0, 70.0, M['gold'])
        parts.append(scroll([(960, 340), (990, 380), (975, 440)], sgn, 13.8, M['gold'], 1.0))
        parts += dscrews([(520, 440), (980, 345)], sgn, 13.0, 2.6, M['sil'], 0.5)
    for x0, x1, z in ((500, 690, 287), (860, 1000, 318)):
        parts.append(mat(gbox('tt', X(x1), X(x0), -9.0, 9.0, Z(z + 14), Z(z - 14)), M['crys']))
        GLOW.append(mat(gbox('tg', X(x1 - 6), X(x0 + 6), -9.5, 9.5, Z(z + 4), Z(z - 4)), M['vglow']))
    fs = cprism('fs', cp([(445, 262), (500, 262), (505, 305), (450, 305)], 3), 8.0, 2.0)
    parts.append(mat(bevel(fs, 0.4, 1), M['sil']))
    parts.append(mat(gbox('fp', X(485), X(475), -1.5, 1.5, Z(265), Z(245)), M['sil']))
    return join('Receiver', parts)
def build_optic():
    o = cprism('Optic', cp([(960, 300), (965, 245), (1080, 240), (1085, 300), (1040, 330), (960, 332)], 6), 14.0, 5.0)
    through(o, rrect(990, 260, 1060, 290, 6), ch=0.3, hw=30)
    parts = [mat(bevel(o, 0.8, 1), M['gold'])]
    sc = cprism('scr', cp([(805, 155), (915, 168), (918, 288), (808, 280)], 6), 2.5, 1.0)
    parts.append(mat(bevel(sc, 0.3, 1), M['gold']))
    GLOW.append(mat(gbox('sg', X(905), X(815), -2.8, 2.8, Z(278), Z(172)), M['vglow']))
    arm = cprism('arm', cp([(905, 270), (970, 250), (975, 268), (910, 292)], 2), 4.0, 1.0)
    parts.append(mat(bevel(arm, 0.3, 1), M['gold']))
    parts.append(mat(gbox('omt', X(1070), X(960), -10.0, 10.0, Z(335), Z(325)), M['dk']))
    return join('Optic', parts)
def build_bipod():
    parts = [mat(gbox('Bipod', X(560), X(510), -12.0, 12.0, Z(475), Z(455)), M['sil'])]
    for sgn, foot in ((1, (255, 545)), (-1, (320, 610))):
        parts.append(mat(tube_path('leg', [Vector((X(530), sgn * 8.0, Z(470))), Vector((X(foot[0] + 15), sgn * 14.0, Z(foot[1] - 10)))], 6.0, M['sil'], 6), M['sil']))
        parts.append(mat(gbox('ft', X(foot[0] + 22), X(foot[0] - 2), *yy(sgn, 6.0, 26.0), Z(foot[1] + 25), Z(foot[1] - 25)), M['sil']))
    parts.append(mat(cyl('piv', P(540, 465), 10.0, -14.0, 14.0, 'Y', 12), M['sil']))
    return join('Bipod', parts)
STOCK = [(800, 455), (1000, 400), (1200, 330), (1290, 340), (1360, 340), (1340, 450), (1325, 545), (1290, 540), (1270, 460), (1200, 460), (1050, 500), (950, 545), (905, 540), (905, 470)]
def build_stock():
    s = cprism('Stock', cp(STOCK, 10), 13.0, 8.0)
    through(s, rrect(932, 452, 990, 515, 22), ch=0.5, hw=30)
    through(s, rrect(1040, 420, 1120, 470, 20), ch=0.5, hw=30)
    parts = [mat(bevel(s, 1.5, 1), M['vio'])]
    sb = sband('sb', cp(STOCK, 10), 17.0, 11.0, 345, 420)
    parts.append(mat(bevel(sb, 1.5, 1), M['vio']))
    for sgn in (1, -1):
        cpk = cprism('cpk', cp([(1290, 340), (1355, 345), (1340, 445), (1300, 440)], 6), 1.6, 0.6, sgn * 17.0)
        parts.append(mat(bevel(cpk, 0.2, 1), M['gold']))
        parts.append(scroll([(1020, 450), (1060, 500), (1080, 540)], sgn, 13.8, M['gold'], 1.0))
        parts.append(mat(cyl('ins', P(1265, 435), 14.0, *yy(sgn, 12.0, 14.6), 'Y', 4), M['gold']))
        parts.append(mat(gbox('pill', X(1230), X(1185), *yy(sgn, 12.0, 14.8), Z(442), Z(425)), M['sil']))
    parts.append(mat(gbox('pad', X(1345), X(1320), -13.0, 13.0, Z(545), Z(450)), M['dk']))
    return join('Stock', parts)
MAG = [(1010, 470), (1200, 470), (1230, 600), (1230, 680), (1100, 680), (1050, 620), (1010, 560)]
def build_mag():
    m = cprism('Magazine', cp(MAG, 10), 14.0, 8.0)
    parts = [mat(bevel(m, 1.2, 1), M['vio'])]
    for y in range(560, 660, 22): pocket(m, rrect(1110, y, 1200, y + 10, 4), 14.0, depth=2.5, sides=(1, -1), ch=0.3) if False else None
    for sgn in (1, -1):
        parts.append(mat(tube_path('strap', [Vector((X(x), sgn * 14.5, Z(y))) for x, y in ((1050, 625), (1110, 535), (1200, 520), (1210, 600))], 2.5, M['sil'], 6), M['sil']))
        for y in range(560, 660, 22): parts.append(mat(gbox('mr', X(1205), X(1115), *yy(sgn, 13.0, 15.5), Z(y + 10), Z(y)), M['dk']))
    parts.append(mat(gbox('mb', X(1235), X(1095), -15.0, 15.0, Z(690), Z(672)), M['dk']))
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
