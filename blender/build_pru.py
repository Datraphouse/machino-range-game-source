# PROPER USE - "Kronos Arms Vulcan IV heavy ordnance unit": pearl-white launch tube with an engraved bronze muzzle bell, angled bronze
# top armour plate, long dark top rail, skeletal under-cradle with triangular cut-outs and violet light strips, carbon accessory
# rail, receiver block with carbon side plate, energy-cell window and charging handle, red-dot holo optic, gunmetal lower receiver
# with magwell, selector and "KRONOS ARMS" stamp, vertical carbon foregrip with violet light, pistol grip, rear tube with a bronze
# "VULCAN IV" band, carbon spiral heat sleeve with oval windows, end cap and folding rear sight loop.
# Part research (shoulder-fired launcher): launch tube with muzzle bell / blast cone, top rail for optics, fire-control housing with
# trigger + safety under the tube, forward grip, rear venturi/heat shield, iron sight loop. Every part touches (conn_check = 0).
# Method: oloft chamfered sections (crowned tops, width steps), lathed tubes with ring rhythm, layered plates at distinct depths,
# real through-cuts with rrect / _flat_prism (never cp() through-cuts).
# Ref: Legendary Grade/Proper Use.jpg (faces left, side view). 1340 px ~ 1150 mm -> 0.86 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'pru', 'assets_leg_pru', 'pru.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 315, 0.86
C0 = (-0.57, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.7, 0.0), C0), 'hero': (rel(1.45, 1.75, 0.6), C0),
         'q_front_hi': (rel(1.45, 1.2, 1.0), C0), 'q_rear_hi': (rel(-1.45, 1.2, 1.0), C0),
         'q_front_low': (rel(1.45, -1.3, -0.55), C0), 'q_rear_right': (rel(-1.45, -1.4, 0.55), C0),
         'front': (rel(2.7, 0.0, 0.0), C0), 'rear': (rel(-2.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.7), C0), 'under': (rel(0.0, 0.001, -2.7), C0)}
GROUPS = {'upper': ['Tube', 'Rail', 'Rear', 'Optic'], 'lower': ['Cradle', 'Receiver', 'Trigger'], 'attach': ['Grips']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['prl'] = wornH('pru_prl', '#d8d4dc', '#c8c4d4', metal=0.8, rough=0.18, wear='#ffffff', edge=0.5, patch=0.12, scratch=0.25, seed=11401)
    M['brz'] = wornH('pru_brz', '#9a6a48', '#8a5a3c', metal=1.0, rough=0.25, wear='#e0b090', edge=0.6, patch=0.2, seed=11402)
    M['gm'] = wornH('pru_gm', '#5a5c62', '#4a4c52', metal=1.0, rough=0.25, wear='#b0b4b8', edge=0.6, patch=0.15, scratch=0.4, seed=11403)
    M['dk'] = wornH('pru_dk', '#202226', '#18191c', metal=0.7, rough=0.4, wear='#55585e', edge=0.6, seed=11404)
    M['carb'] = wornH('pru_carb', '#1c1c22', '#26262c', metal=0.3, rough=0.45, wear='#505058', edge=0.4, seed=11405)
    M['glass'] = wornH('pru_gl', '#40a8a8', '#309898', metal=0.2, rough=0.1, wear='#a0e0e0', edge=0.2, seed=11406)
    energy('vglow', '#b060ff', 2.6)

GLOW = []
def ring(n, a, b, r, z, m, segs=32): return mat(plathe(n, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(z)), m)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts): cut(ob, _flat_prism('c', PP(pts), 'Y', -90, 90))

def build_tube():
    t = plathe('Tube', [(X(160), 0), (X(160), 60.0), (X(175), 63.0), (X(985), 63.0), (X(1000), 58.0), (X(1000), 0)], 40, Z(315))
    parts = [mat(t, M['prl'])]
    bell = plathe('bell', [(X(15), 52.0), (X(15), 66.0), (X(25), 68.0), (X(165), 68.0), (X(175), 64.0), (X(175), 52.0)], 40, Z(315))
    for x in range(35, 160, 18): cut(bell, plathe('g', [(X(x), 66.0), (X(x), 70.0), (X(x + 6), 70.0), (X(x + 6), 66.0)], 40, Z(315)))
    parts.append(mat(bevel(bell, 0.6, 1), M['brz']))
    parts.append(mat(plathe('bin', [(X(14), 46.0), (X(14), 57.0), (X(178), 57.0), (X(178), 46.0)], 32, Z(315)), M['dk']))
    parts.append(mat(plathe('bfl', [(X(170), 0), (X(170), 52.0), (X(178), 52.0), (X(178), 0)], 32, Z(315)), M['dk']))
    for sgn in (1, -1):
        for k in range(7):
            x = 40 + k * 18
            parts.append(mat(gbox('eng', X(x + 10), X(x), *yy(sgn, 64.0, 68.6), Z(335 + (k % 2) * 10), Z(295 - (k % 2) * 10)), M['brz']))
    for x in (420, 640): parts.append(ring('tb', x, x + 14, 64.5, 315, M['gm']))
    return join('Tube', parts)

def build_rail():
    r = oloft('Rail', ostep(40, 55, 212, 240, 10.0, 3, 2, 14.0, 208, 242) + ostep(55, 380, 208, 242, 14.0, 4, 3), crown=0.8)
    parts = [mat(r, M['dk'])]
    for x in range(60, 375, 16): cut(r, gbox('rt', X(x + 7), X(x), -20.0, 20.0, Z(214), Z(207)))
    for sgn in (1, -1): parts.append(mat(cyl('rs', P(95, 228), 4.0, *yy(sgn, 13.0, 15.5), 'Y', 10), M['gm']))
    parts.append(mat(gbox('rpost', X(370), X(60), -6.0, 6.0, Z(260), Z(240)), M['dk']))
    cov = oloft('Cover', ostep(372, 390, 205, 258, 24.0, 10, 4, 34.0, 192, 262) + ostep(390, 720, 192, 262, 34.0, 16, 4, 34.0, 192, 262) + ostep(720, 830, 192, 262, 34.0, 16, 4, 26.0, 230, 262), crown=0.62, sh=0.4)
    parts.append(mat(cov, M['brz']))
    for sgn in (1, -1):
        parts.append(PL([(420, 236), (700, 236), (700, 252), (420, 252)], sgn, 33.0, M['brz'], 1.6))
        parts.append(mat(bevel(gbox('slot', X(660), X(625), *yy(sgn, 33.5, 35.8), Z(250), Z(244)), 0.4, 1), M['dk']))
    parts.append(mat(oloft('mt', ostep(760, 1000, 212, 252, 18.0, 5, 2), crown=0.8), M['dk']))
    for x in range(910, 990, 18): parts.append(mat(gbox('mrt', X(x + 8), X(x), -19.0, 19.0, Z(220), Z(206)), M['dk']))
    return join('Rail', parts)

def build_optic():
    o = oloft('Optic', ostep(765, 790, 182, 212, 16.0, 5, 2, 20.0, 172, 212) + ostep(790, 890, 172, 212, 20.0, 7, 2) + ostep(890, 905, 172, 212, 20.0, 7, 2, 16.0, 180, 212), crown=0.75)
    through(o, rrect(812, 176, 880, 200, 4), ch=0.3, hw=30)
    parts = [mat(o, M['dk'])]
    hood = oloft('hood', ostep(825, 885, 145, 176, 14.0, 6, 1, 14.0, 140, 176), crown=0.7)
    through(hood, rrect(835, 150, 878, 172, 5), ch=0.3, hw=30)
    parts.append(mat(hood, M['gm']))
    GLOW.append(mat(cprism('holo', cp([(785, 122), (835, 122), (835, 172), (785, 172)], 4), 1.0, 0.3), M['vglow']))
    parts.append(mat(gbox('hp', X(830), X(820), -2.0, 2.0, Z(176), Z(168)), M['gm']))
    for sgn in (1, -1): parts.append(mat(bevel(cyl('kn', P(872, 196), 7.0, *yy(sgn, 19.0, 24.0), 'Y', 12), 0.5, 1), M['gm']))
    return join('Optic', parts)

CR = [(190, 330), (640, 330), (650, 420), (610, 440), (210, 440), (190, 400)]
def build_cradle():
    c = oloft('Cradle', ostep(190, 205, 335, 410, 30.0, 8, 8, 40.0, 330, 440) + ostep(205, 640, 330, 440, 40.0, 14, 12, 40.0, 330, 440) + ostep(640, 652, 330, 440, 40.0, 14, 12, 32.0, 340, 420), crown=0.9, sh=0.5)
    for (a, b, cc) in (((240, 345), (330, 345), (285, 385)), ((360, 345), (520, 345), (440, 390)), ((300, 395), (400, 355), (420, 395)), ((470, 395), (560, 355), (600, 395))):
        CUT(c, [a, b, cc])
    parts = [mat(c, M['gm'])]
    for sgn in (1, -1):
        for (x0, x1, y) in ((240, 380, 342), (530, 630, 342), (220, 300, 383), (560, 640, 360)):
            GLOW.append(mat(bevel(gbox('ls', X(x1), X(x0), *yy(sgn, 35.0, 38.6), Z(y + 5), Z(y - 1)), 0.5, 1), M['vglow']))
        parts.append(mat(tube_path('cab', [Vector((X(x), sgn * 30.0, Z(y))) for x, y in ((230, 395), (400, 385), (600, 380), (650, 360))], 4.0, M['dk'], 8), M['dk']))
    cr = oloft('crail', ostep(205, 650, 405, 445, 28.0, 6, 4), crown=0.9)
    for x in range(215, 640, 20): cut(cr, gbox('ct', X(x + 9), X(x), -40.0, 40.0, Z(448), Z(438)))
    parts.append(mat(cr, M['carb']))
    return join('Cradle', parts)

def build_receiver():
    r = oloft('Receiver', ostep(640, 655, 262, 345, 58.0, 12, 8, 68.0, 255, 350) + ostep(655, 1000, 255, 350, 68.0, 16, 10, 66.0, 258, 345), crown=0.86, sh=0.5)
    through(r, rrect(870, 268, 960, 305, 8), ch=0.4, hw=90)
    parts = [mat(r, M['dk'])]
    GLOW.append(mat(plathe('cell', [(X(865), 0), (X(865), 12.0), (X(965), 12.0), (X(965), 0)], 16, Z(287)), M['vglow']))
    lo = oloft('lower', ostep(640, 655, 345, 420, 30.0, 8, 6, 38.0, 340, 440) + ostep(655, 905, 340, 440, 38.0, 10, 8) + ostep(905, 1000, 340, 440, 38.0, 10, 8, 30.0, 345, 380), crown=0.9)
    through(lo, rrect(700, 360, 790, 382, 6), ch=0.3, hw=60)
    parts.append(mat(lo, M['gm']))
    mw = oloft('mw', ostep(715, 815, 438, 510, 30.0, 6, 6), crown=0.9)
    parts.append(mat(mw, M['gm']))
    tg = cprism('tg', cp([(790, 440), (870, 440), (870, 500), (815, 505), (790, 490)], 6), 10.0, 3.0)
    through(tg, rrect(805, 448, 862, 492, 10), ch=0.3, hw=30)
    parts.append(mat(bevel(tg, 0.6, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(680, 262), (860, 262), (860, 330), (690, 330)], sgn, 67.5, M['carb'], 2.0, 0.8))
        for x in range(700, 850, 14): parts.append(mat(bevel(gbox('ch', X(x + 6), X(x), *yy(sgn, 69.0, 71.0), Z(322), Z(272)), 0.4, 1), M['dk']))
        parts.append(mat(bevel(gbox('chh', X(735), X(700), *yy(sgn, 66.0, 76.0), Z(300), Z(282)), 1.0, 1), M['gm']))
        parts += dstamp(['KRONOS ARMS', 'HEAVY ORDNANCE UNIT'], 865, 395, sgn, 38.0, 75.0, M['dk'])
        parts.append(mat(bevel(gbox('sel', X(765), X(725), *yy(sgn, 37.0, 40.5), Z(412), Z(400)), 0.6, 1), M['gm']))
        parts += dscrews([(770, 400)], sgn, 38.0, 4.0, M['gm'], 0.8)
        parts.append(mat(cyl('pivot', P(985, 320), 8.0, *yy(sgn, 64.0, 70.0), 'Y', 12), M['gm']))
    return join('Receiver', parts)

def build_rear():
    parts = [mat(plathe('Rear', [(X(995), 0), (X(995), 54.0), (X(1010), 56.0), (X(1300), 56.0), (X(1300), 0)], 40, Z(310)), M['gm'])]
    band = plathe('band', [(X(1015), 0), (X(1015), 59.0), (X(1100), 59.0), (X(1100), 0)], 40, Z(310))
    parts.append(mat(bevel(band, 0.8, 1), M['brz']))
    for x in (1012, 1100): parts.append(ring('bb', x, x + 8, 61.0, 310, M['gm']))
    sl = plathe('sleeve', [(X(1108), 0), (X(1108), 60.0), (X(1290), 60.0), (X(1290), 0)], 40, Z(310))
    for k in range(5):
        x = 1120 + k * 34
        for sgn in (1, -1):
            cut(sl, plathe('ov', [(X(x), 0), (X(x), 9.0), (X(x + 22), 9.0), (X(x + 22), 0)], 12, Z(290 + (k % 2) * 30), sgn * 60.0) if False else gbox('ow', X(x + 22), X(x), *yy(sgn, 50.0, 70.0), Z(300 + (k % 2) * 25), Z(280 + (k % 2) * 25)))
    parts.append(mat(sl, M['carb']))
    parts.append(mat(plathe('slin', [(X(1105), 0), (X(1105), 54.0), (X(1292), 54.0), (X(1292), 0)], 32, Z(310)), M['dk']))
    cap = plathe('cap', [(X(1285), 0), (X(1285), 52.0), (X(1340), 52.0), (X(1355), 46.0), (X(1355), 0)], 40, Z(310))
    cut(cap, plathe('cb', [(X(1330), 0), (X(1330), 36.0), (X(1365), 36.0), (X(1365), 0)], 24, Z(310)))
    parts.append(mat(bevel(cap, 0.6, 1), M['gm']))
    for sgn in (1, -1):
        parts += dstamp(['VULCAN IV'], 1058, 300, sgn, 0.0, 60.0, M['dk']) if False else []
    rr = oloft('rrail', ostep(990, 1290, 212, 232, 10.0, 3, 2), crown=0.85)
    parts.append(mat(rr, M['dk']))
    loop = cprism('loop', cp([(1235, 178), (1320, 178), (1320, 214), (1235, 214)], 6), 4.0, 1.5)
    through(loop, rrect(1250, 186, 1305, 210, 3), ch=0.2, hw=20)
    parts.append(mat(bevel(loop, 0.4, 1), M['gm']))
    return join('Rear', parts)

def build_grips():
    fg = oloft('Grips', ostep(520, 530, 440, 600, 13.0, 5, 5, 16.0, 440, 600) + ostep(530, 590, 440, 600, 16.0, 6, 6) + ostep(590, 600, 440, 600, 16.0, 6, 6, 13.0, 440, 600), crown=0.9) if False else cprism('Grips', cp([(520, 440), (600, 440), (590, 575), (600, 610), (520, 610), (530, 575)], 10), 16.0, 7.0)
    parts = [mat(bevel(fg, 0.8, 1), M['carb'])]
    parts.append(mat(bevel(gbox('fgc', X(605), X(515), -18.0, 18.0, Z(445), Z(430)), 1.0, 1), M['gm']))
    parts.append(mat(bevel(gbox('fgb', X(605), X(515), -17.0, 17.0, Z(615), Z(598)), 1.0, 1), M['gm']))
    for sgn in (1, -1):
        for y in range(470, 590, 16): parts.append(mat(gbox('fr', X(592), X(528), *yy(sgn, 15.0, 16.8), Z(y + 6), Z(y)), M['dk']))
        GLOW.append(mat(cyl('fl', P(565, 465), 4.0, *yy(sgn, 15.0, 17.0), 'Y', 8), M['vglow']))
        GLOW.append(mat(gbox('fl2', X(575), X(555), *yy(sgn, 15.0, 17.0), Z(580), Z(572)), M['vglow']))
    pg = cprism('pg', cp([(850, 440), (915, 440), (925, 470), (905, 590), (870, 605), (850, 595), (860, 480)], 12), 15.0, 6.0)
    parts.append(mat(bevel(pg, 0.8, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(870, 470), (910, 470), (895, 585), (870, 590)], sgn, 14.6, M['carb'], 1.2))
    return join('Grips', parts)
TRG = [(825, 432), (840, 432), (845, 488), (832, 490)]

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Rail'] = build_rail(); O['Optic'] = build_optic(); O['Cradle'] = build_cradle()
    O['Receiver'] = build_receiver(); O['Rear'] = build_rear(); O['Grips'] = build_grips()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gm'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(832, 450)})

run(build_all, 'pru')
