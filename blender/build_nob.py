# NIGHT OPS BLASTER RIFLE - "First Timer" JR-03 foam-style bullpup blaster: black shell, lime slide cover with orange piping and
# FIRST TIMER lettering, aluminium muzzle with orange tip, translucent blue gearbox window (lime + copper gears, coil springs),
# LED ammo bar, flip-up orange-tipped front sight on a short rail, long under-fore-end, bullpup mag behind the grip, open-frame
# skeleton butt with folded cheek wings.
# Part research (spring/flywheel blaster): a priming slide (top cover) cocks a plunger tube with a main spring; gears in the
# gearbox drive the plunger on electric models; the mag sits behind the trigger in bullpup layouts with a long trigger bar forward;
# ammo counter LEDs read a hall sensor at the mag well. All shells touch (conn_check = 0).
# Ref: Legendary Grade/Night Ops Blaster Rifle.jpg (faces left, levelled shear 0.1). 1250 px ~ 800 mm -> 0.64 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'nob', 'assets_leg_nob', 'nob.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 60, 240, 0.64
C0 = (-0.4, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.35, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.75), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.75), C0),
         'q_front_low': (rel(1.1, -1.0, -0.4), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.4), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Body', 'Slide', 'Gearbox', 'Sights', 'Muzzle'], 'lower': ['Fore', 'Grip', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['blk'] = wornH('nob_blk', '#1a1a1e', '#202024', metal=0.1, rough=0.55, wear='#606068', edge=0.5, patch=0.3, seed=10501)
    M['lime'] = wornH('nob_lime', '#9ad028', '#8ac020', metal=0.0, rough=0.4, wear='#d0f080', edge=0.4, seed=10502)
    M['org'] = wornH('nob_org', '#f07a18', '#e06a10', metal=0.0, rough=0.4, wear='#ffc080', edge=0.4, seed=10503)
    M['alu'] = wornH('nob_alu', '#c0c4ca', '#b0b4ba', metal=1.0, rough=0.25, wear='#ffffff', edge=0.4, seed=10504)
    M['blue'] = wornH('nob_blue', '#2a7ac8', '#2a6ab8', metal=0.1, rough=0.1, wear='#a0d0ff', edge=0.2, seed=10505)
    M['cu'] = wornH('nob_cu', '#c06a30', '#b05a28', metal=1.0, rough=0.3, wear='#f0b080', edge=0.4, seed=10506)
    M['gr'] = wornH('nob_gr', '#40c040', '#30b030', metal=0.0, rough=0.4, wear='#a0f0a0', edge=0.3, seed=10507)
    M['wht'] = wornH('nob_wht', '#e8e8e8', '#d8d8d8', metal=0.0, rough=0.4, wear='#ffffff', edge=0.2, seed=10508)
    energy('led', '#40ff60', 2.4)
    energy('ledo', '#ff9a20', 2.4)

GLOW = []
BODY = [(100, 190), (520, 195), (700, 205), (1030, 225), (1190, 232), (1200, 330), (1150, 400), (700, 410), (700, 430), (360, 335), (140, 335), (100, 320)]
def build_body():
    b = cprism('Body', cp(BODY, 10), 9.0, 7.0)
    through(b, rrect(705, 220, 1020, 395, 10), ch=0.6, hw=30)
    parts = [mat(bevel(b, 1.5, 1), M['blk'])]
    mb = sband('mb', cp(BODY, 10), 17.0, 9.0, 255, 330)
    through(mb, rrect(705, 220, 1020, 395, 10), ch=0.6, hw=30)
    for x in range(150, 690, 26): pocket(mb, rrect(x, 300, x + 10, 325, 3), 17.0, depth=2.0, sides=(1, -1), ch=0.3)
    parts.append(mat(bevel(mb, 2.0, 1), M['blk']))
    for sgn in (1, -1):
        for x in range(520, 600, 12): parts.append(mat(gbox('vt', X(x + 6), X(x), *yy(sgn, 16.0, 17.6), Z(335), Z(318)), M['blk']))
        for k, x in enumerate((600, 625, 650, 675)):
            parts.append(mat(gbox('tri', X(x + 14), X(x), *yy(sgn, 16.5, 18.0), Z(305 if k % 2 else 300), Z(292)), M['blk']))
        parts += dstamp(['JR-03'], 1125, 370, sgn, 9.0, 70.0, M['wht'])
        bar = cprism('ledb', cp([(1050, 285), (1150, 285), (1150, 310), (1050, 310)], 3), 1.5, 0.5, sgn * 17.0)
        parts.append(mat(bevel(bar, 0.2, 1), M['blk']))
        for k in range(7):
            GLOW.append(mat(gbox('led', X(1060 + k * 12 + 9), X(1060 + k * 12), *yy(sgn, 18.0, 19.0), Z(305), Z(290)), M['led'] if k < 4 else M['ledo']))
        parts += dscrews([(1180, 290), (1050, 330), (380, 300)], sgn, 17.0, 2.0, M['blk'], 0.5)
        pl = cprism('pl', cp([(180, 275), (330, 275), (330, 290), (180, 290)], 2), 1.0, 0.4, sgn * 17.0)
        parts.append(mat(bevel(pl, 0.1, 1), M['blk']))
    tg = cprism('tg', cp([(745, 415), (875, 420), (875, 480), (690, 490), (690, 475), (860, 467), (860, 432), (745, 428)], 3), 6.0, 1.0)
    parts.append(mat(bevel(tg, 0.3, 1), M['blk']))
    return join('Body', parts)
def build_slide():
    s = cprism('Slide', cp([(120, 192), (520, 197), (790, 208), (790, 222), (700, 230), (360, 255), (120, 255)], 8), 15.0, 9.0)
    parts = [mat(bevel(s, 1.5, 1), M['lime'])]
    for sgn in (1, -1):
        parts.append(mat(tube_path('pipe', [Vector((X(x), sgn * 15.5, Z(y))) for x, y in ((120, 258), (345, 258), (380, 233), (550, 230), (790, 222))], 1.4, M['org'], 6), M['org']))
        parts += dstamp(['FIRST TIMER'], 250, 225, sgn, 15.0, 150.0, M['wht'])
    pr = cprism('prime', cp([(380, 250), (690, 252), (700, 272), (390, 272)], 6), 14.0, 5.0)
    parts.append(mat(bevel(pr, 1.0, 1), M['lime']))
    for sgn in (1, -1):
        parts.append(mat(gbox('ps', X(690), X(395), *yy(sgn, 12.0, 15.0), Z(268), Z(260)), M['org']))
        parts.append(mat(gbox('nb', X(520), X(510), *yy(sgn, 13.5, 16.0), Z(270), Z(255)), M['org']))
    return join('Slide', parts)
def build_gearbox():
    parts = []
    gb = cprism('Gearbox', cp([(705, 220), (1020, 225), (1020, 395), (705, 395)], 6), 12.6, 4.0)
    parts.append(mat(bevel(gb, 1.0, 1), M['blue']))
    for sgn in (1, -1):
        for (x, y, r, m, n) in ((800, 300, 22.0, M['gr'], 12), (858, 300, 18.0, M['cu'], 12), (752, 285, 11.0, M['gr'], 10)):
            g = cyl('g', P(x, y), r * 0.64 / 0.64, *yy(sgn, 12.6, 14.5), 'Y', n * 2)
            parts.append(mat(g, m))
            for k in range(n):
                a = 2 * math.pi * k / n
                parts.append(mat(gbox('gt', X(x + (r / 0.64 + 3) * math.cos(a) + 3), X(x + (r / 0.64 + 3) * math.cos(a) - 3), *yy(sgn, 12.6, 14.5),
                                      Z(y + (r / 0.64 + 3) * math.sin(a) + 3), Z(y + (r / 0.64 + 3) * math.sin(a) - 3)), m))
        parts.append(mat(gbox('blk', X(890), X(840), *yy(sgn, 12.6, 15.0), Z(385), Z(340)), M['cu']))
    for (a, b, z) in ((720, 840, 362), (880, 1010, 362)):
        parts.append(mat(plathe('spr', [(X(a), 0), (X(a), 11.0), (X(b), 11.0), (X(b), 0)], 12, Z(z)), M['alu']))
        for x in range(a, b, 9): parts.append(mat(plathe('coil', [(X(x), 0), (X(x), 12.5), (X(x + 3), 12.5), (X(x + 3), 0)], 12, Z(z)), M['alu']))
    parts.append(mat(plathe('cyl', [(X(900), 0), (X(900), 15.0), (X(1010), 15.0), (X(1010), 0)], 16, Z(255)), M['alu']))
    for sgn in (1, -1): parts.append(mat(cyl('lev', P(855, 380), 5.0, *yy(sgn, 12.6, 20.0), 'Y', 8), M['blk']))
    return join('Gearbox', parts)
def build_muzzle():
    parts = [mat(plathe('Muzzle', [(X(55), 0), (X(55), 16.0), (X(62), 18.0), (X(110), 18.0), (X(110), 0)], 24, Z(240)), M['alu'])]
    parts.append(mat(plathe('tip', [(X(52), 0), (X(52), 9.0), (X(60), 10.0), (X(60), 0)], 16, Z(240)), M['org']))
    parts.append(mat(plathe('ring', [(X(105), 0), (X(105), 19.5), (X(125), 19.5), (X(125), 0)], 24, Z(240)), M['org']))
    return join('Muzzle', parts)
def build_sights():
    parts = [mat(bevel(cprism('rail', cp([(525, 188), (780, 198), (780, 210), (525, 200)], 2), 8.0, 2.0), 0.2, 1), M['blk'])]
    for x in range(535, 775, 28): parts.append(mat(gbox('rt', X(x + 14), X(x), -8.5, 8.5, Z(195 + (x - 525) * 0.04), Z(187 + (x - 525) * 0.04)), M['blk']))
    fs = cprism('fs', cp([(850, 215), (950, 218), (935, 190), (905, 185), (895, 135), (885, 135), (870, 195)], 3), 9.0, 2.0)
    parts.append(mat(bevel(fs, 0.3, 1), M['blk']))
    parts.append(mat(gbox('ft', X(912), X(898), -4.0, 4.0, Z(175), Z(145)), M['org']))
    parts.append(mat(gbox('fb', X(905), X(780), -2.0, 2.0, Z(212), Z(206)), M['blk']))
    return join('Sights', parts)
FORE = [(270, 335), (700, 340), (700, 495), (660, 495), (600, 420), (420, 385), (285, 385), (270, 360)]
def build_fore():
    f = cprism('Fore', cp(FORE, 12), 10.0, 7.0)
    parts = [mat(bevel(f, 1.5, 1), M['blk'])]
    fb = sband('fb', cp(FORE, 12), 15.0, 8.0, 340, 390)
    parts.append(mat(bevel(fb, 2.0, 1), M['blk']))
    for sgn in (1, -1):
        for x in range(290, 580, 14): parts.append(mat(gbox('fr', X(x + 6), X(x), *yy(sgn, 14.0, 15.8), Z(380), Z(345)), M['blk']))
    return join('Fore', parts)
GRIP = [(800, 420), (890, 420), (970, 545), (960, 590), (905, 600), (880, 530), (830, 480)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 11.0, 8.0)
    parts = [mat(bevel(g, 1.5, 1), M['blk'])]
    for sgn in (1, -1): parts.append(dknurl(880, 950, 470, 580, sgn, 11.0, 12, M['blk'], vertical=False))
    return join('Grip', parts)
def build_mag():
    m = cprism('Magazine', cp([(985, 400), (1120, 400), (1105, 560), (985, 560)], 4), 10.0, 6.0)
    parts = [mat(bevel(m, 1.5, 1), M['blk'])]
    for sgn in (1, -1):
        for x in range(1000, 1100, 22): parts.append(mat(gbox('mr', X(x + 8), X(x), *yy(sgn, 9.0, 10.8), Z(540), Z(420)), M['blk']))
    bp = cprism('mbp', cp([(980, 555), (1110, 555), (1108, 585), (982, 585)], 3), 15.0, 4.0)
    parts.append(mat(bevel(bp, 0.4, 1), M['blk']))
    return join('Magazine', parts)
def build_stock():
    parts = []
    hub = cprism('Stock', cp([(1185, 232), (1250, 222), (1300, 230), (1300, 400), (1250, 420), (1200, 390), (1195, 330)], 8), 11.0, 8.0)
    through(hub, rrect(1215, 300, 1280, 380, 12), ch=0.6, hw=30)
    parts.append(mat(bevel(hub, 1.5, 1), M['blk']))
    for sgn in (1, -1):
        w = cprism('wing', cp([(1235, 225), (1255, 205), (1260, 232)], 2), 3.0, 1.0, sgn * 10.0)
        parts.append(mat(bevel(w, 0.3, 1), M['blk']))
        w2 = cprism('wing2', cp([(1290, 232), (1305, 210), (1310, 236)], 2), 3.0, 1.0, sgn * 10.0)
        parts.append(mat(bevel(w2, 0.3, 1), M['blk']))
    parts.append(mat(gbox('pad', X(1312), X(1298), -12.0, 12.0, Z(420), Z(232)), M['blk']))
    for sgn in (1, -1): parts.append(mat(gbox('ptag', X(1200), X(1186), *yy(sgn, 9.0, 12.0), Z(360), Z(330)), M['org']))
    return join('Stock', parts)
TRG = [(785, 425), (797, 425), (800, 465), (787, 460)]

def build_all():
    materials()
    O = {}
    O['Body'] = build_body(); O['Slide'] = build_slide(); O['Gearbox'] = build_gearbox(); O['Muzzle'] = build_muzzle()
    O['Sights'] = build_sights(); O['Fore'] = build_fore(); O['Grip'] = build_grip(); O['Magazine'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['org'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Body' for n in O if n != 'Body'}
    return finish(O, 'Rifle', par, {'Trigger': P3(790, 425), 'Magazine': P3(1050, 400), 'Slide': P3(400, 200)})

run(build_all, 'nob')
