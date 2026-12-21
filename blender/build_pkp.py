# PACKIN PISTUL - violet chameleon energy pistol: big oval emitter mouth with champagne-gold collar and inner fins, bulbous front
# shroud with two rows of cyan port lights, gold circuit-engraved side panel wrapping the shroud, cyan light seam along the slide,
# silver winged-star crest plate, small cyan status screen, rear sight block, skeletal trigger guard, silver skeleton trigger,
# hex takedown nut, finger-groove grip with gold piping and stippled panels, flared gold-trimmed baseplate.
# Part research (pistol layout): slide/upper over the barrel with front + rear sights, frame with dust cover, trigger guard,
# trigger + trigger bar, takedown lever above the guard, grip frame with backstrap, grip panels and magazine baseplate; on an energy
# pistol the barrel becomes an emitter with a heat-sink collar and cooling ports. Every part touches (conn_check = 0).
# Ref: Legendary Grade/Packin Pistul.jpg (faces left, side view). 1120 px ~ 280 mm -> 0.25 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'pkp', 'assets_leg_pkp', 'pkp.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 265, 0.25
C0 = (-0.14, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 1.6, C0[1] + dy * 1.6, C0[2] + dz * 1.6)
SHOTS = {'side': (rel(0.0, 0.75, 0.0), C0), 'hero': (rel(0.42, 0.5, 0.18), C0),
         'q_front_hi': (rel(0.42, 0.35, 0.28), C0), 'q_rear_hi': (rel(-0.42, 0.35, 0.28), C0),
         'q_front_low': (rel(0.42, -0.38, -0.15), C0), 'q_rear_right': (rel(-0.42, -0.42, 0.15), C0),
         'front': (rel(0.75, 0.0, 0.0), C0), 'rear': (rel(-0.75, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.75), C0), 'under': (rel(0.0, 0.001, -0.75), C0)}
GROUPS = {'upper': ['Slide', 'Emitter', 'Shroud'], 'lower': ['Frame', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['vio'] = wornH('pkp_vio', '#4a2a7a', '#2a5a6a', metal=0.9, rough=0.18, wear='#a090d0', edge=0.6, patch=0.6, scratch=0.3, seed=10801)
    M['gold'] = wornH('pkp_gold', '#c8b080', '#b8a070', metal=1.0, rough=0.25, wear='#f0e4c0', edge=0.5, patch=0.4, seed=10802)
    M['sil'] = wornH('pkp_sil', '#b8bcc4', '#a8acb4', metal=1.0, rough=0.25, wear='#ffffff', edge=0.5, seed=10803)
    M['dk'] = wornH('pkp_dk', '#1a1626', '#141020', metal=0.7, rough=0.4, wear='#50486a', edge=0.7, seed=10804)
    M['navy'] = wornH('pkp_navy', '#1e2a48', '#18223e', metal=0.8, rough=0.3, wear='#6a7aa0', edge=0.6, seed=10805)
    energy('cyan', '#30f0e0', 2.4)

GLOW = []
def scroll(pts, sgn, y, m, r=0.35): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
SL = [(150, 40), (470, 30), (740, 50), (1000, 45), (1110, 55), (1120, 110), (1090, 200), (900, 215), (740, 245), (500, 250), (150, 250)]
def build_slide():
    s = oloft('Slide', ostep(150, 470, 42, 250, 12.0, 7, 4, 13.5, 30, 250) + ostep(470, 740, 30, 250, 13.5, 8, 4, 13.5, 50, 245) + ostep(740, 1000, 50, 245, 13.5, 8, 4, 13.0, 45, 210) + ostep(1000, 1110, 45, 210, 13.0, 8, 4, 11.0, 55, 200) + ostep(1110, 1122, 60, 195, 11.0, 6, 4, 8.0, 110, 190), crown=0.7, sh=0.55)
    parts = [mat(s, M['vio'])]
    sb = sband('sb', cp(SL, 10), 16.0, 8.0, 80, 200)
    for x in range(760, 900, 14): pocket(sb, rrect(x, 70, x + 6, 110, 2), 16.0, depth=1.2, sides=(1, -1), ch=0.2)
    parts.append(mat(bevel(sb, 1.0, 1), M['vio']))
    for sgn in (1, -1):
        ep = cprism('ep', cp([(215, 120), (260, 80), (470, 75), (500, 100), (720, 165), (720, 230), (600, 260), (560, 210), (480, 190), (215, 190)], 8), 1.0, 0.4, sgn * 16.0)
        parts.append(mat(bevel(ep, 0.2, 1), M['gold']))
        ip = cprism('ip', cp([(230, 125), (270, 92), (460, 90), (480, 110), (490, 180), (230, 180)], 8), 0.8, 0.3, sgn * 17.0)
        parts.append(mat(bevel(ip, 0.15, 1), M['navy']))
        for pts in (((250, 140), (300, 140), (320, 120), (400, 120)), ((260, 165), (350, 165), (380, 140), (470, 140)), ((520, 160), (560, 190), (620, 190), (660, 210)),
                    ((540, 180), (600, 230), (680, 230)), ((300, 105), (360, 105))):
            parts.append(scroll(list(pts), sgn, 17.9, M['gold']))
        parts.append(mat(tube_path('seam', [Vector((X(x), sgn * 16.1, Z(y))) for x, y in ((470, 35), (500, 85), (730, 140), (750, 165), (900, 165))], 0.8, M['cyan'], 6), M['cyan']))
        crest = cprism('crest', cp([(830, 60), (1010, 55), (1000, 170), (930, 205), (880, 190), (820, 120)], 6), 1.2, 0.4, sgn * 16.0)
        parts.append(mat(bevel(crest, 0.2, 1), M['sil']))
        parts.append(mat(cyl('star', P(935, 125), 7.0, *yy(sgn, 16.8, 18.4), 'Y', 5), M['gold']))
        parts.append(mat(cyl('gear', P(935, 140), 10.0, *yy(sgn, 16.6, 17.6), 'Y', 12), M['gold']))
        for k in range(4): parts.append(scroll([(895 - k * 8, 125 + k * 6), (860 - k * 6, 95 + k * 8)], sgn, 17.4, M['gold'], 0.5))
        for k in range(4): parts.append(scroll([(975 + k * 8, 125 + k * 6), (1010 + k * 6, 95 + k * 8)], sgn, 17.4, M['gold'], 0.5))
        scr = cprism('scr', cp([(1020, 130), (1095, 130), (1095, 180), (1020, 180)], 3), 1.0, 0.3, sgn * 16.0)
        parts.append(mat(bevel(scr, 0.1, 1), M['dk']))
        GLOW.append(mat(gbox('scrg', X(1088), X(1028), *yy(sgn, 16.8, 17.4), Z(172), Z(138)), M['cyan']))
        parts += dscrews([(760, 120)], sgn, 16.0, 1.0, M['sil'], 0.3)
    rs = cprism('rsight', cp([(990, 30), (1030, 25), (1035, 45), (990, 50)], 2), 6.0, 1.0)
    parts.append(mat(bevel(rs, 0.2, 1), M['dk']))
    return join('Slide', parts)
def build_shroud():
    sh = oloft('Shroud', ostep(140, 160, 200, 330, 17.0, 8, 8, 20.0, 195, 332) + ostep(160, 400, 195, 332, 20.0, 14, 14, 22.0, 194, 334) + ostep(400, 560, 194, 334, 22.0, 14, 14, 19.0, 200, 300) + ostep(560, 592, 200, 300, 19.0, 12, 10, 13.0, 230, 260), crown=0.72, sh=0.5)
    parts = [mat(sh, M['vio'])]
    for (x, y) in ((325, 253), (370, 258), (412, 255), (305, 318), (350, 310), (395, 305), (437, 297)):
        for sgn in (1, -1):
            parts.append(mat(cyl('port', P(x, y), 4.5, *yy(sgn, 14.0, 19.0), 'Y', 12), M['dk']))
            GLOW.append(mat(cyl('pg', P(x, y), 3.2, *yy(sgn, 18.0, 19.4), 'Y', 12), M['cyan']))
    for sgn in (1, -1):
        lp = cprism('lp', cp([(250, 350), (500, 340), (640, 360), (520, 420), (260, 415)], 8), 1.0, 0.4, sgn * 15.0)
        parts.append(mat(bevel(lp, 0.2, 1), M['gold']))
        for pts in (((280, 395), (400, 390), (450, 370), (560, 370)), ((300, 375), (380, 372), (420, 355))):
            parts.append(scroll(list(pts), sgn, 15.9, M['gold']))
    lw = cprism('lower', cp([(140, 330), (520, 330), (640, 360), (520, 430), (180, 440), (140, 400)], 8), 14.0, 7.0)
    parts.append(mat(bevel(lw, 0.8, 1), M['vio']))
    return join('Shroud', parts)
def _sqy(o, sy):
    for v in o.data.vertices: v.co.y *= sy
    return o
def build_emitter():
    parts = []
    col = _sqy(plathe('Emitter', [(X(150), 34.0), (X(150), 46.0), (X(140), 50.0), (X(75), 50.0), (X(65), 46.0), (X(65), 34.0)], 24, Z(235)), 0.55)
    parts.append(mat(bevel(col, 0.8, 1), M['gold']))
    lip = _sqy(plathe('lip', [(X(65), 30.0), (X(65), 44.0), (X(40), 42.0), (X(15), 40.0), (X(12), 34.0), (X(15), 30.0)], 24, Z(235)), 0.55)
    parts.append(mat(bevel(lip, 0.6, 1), M['sil']))
    for k in range(10):
        a = k * math.pi / 5
        f = mat(gbox('fin', X(60), X(22), -1.2, 1.2, Z(235) - 2.0, Z(235) + 31.0), M['dk'])
        import mathutils
        f.data.transform(mathutils.Matrix.Translation((0, 0, Z(235))) @ mathutils.Matrix.Rotation(a, 4, 'X') @ mathutils.Matrix.Translation((0, 0, -Z(235))))
        _sqy(f, 0.55); parts.append(f)
    GLOW.append(_sqy(mat(plathe('mg', [(X(70), 0), (X(70), 31.0), (X(60), 31.0), (X(60), 0)], 24, Z(235)), M['cyan']), 0.55))
    parts.append(_sqy(mat(plathe('hub', [(X(62), 0), (X(62), 9.0), (X(30), 7.0), (X(26), 0)], 16, Z(235)), M['gold']), 0.55))
    for z in (185, 280): parts.append(mat(bevel(plathe('band', [(X(140), 0), (X(140), 8.0), (X(185), 8.0), (X(185), 0)], 12, Z(z)), 0.4, 1), M['gold']))
    for sgn in (1, -1): parts.append(mat(cyl('pin', P(110, 235), 6.0, *yy(sgn, 26.0, 30.0), 'Y', 12), M['sil']))
    return join('Emitter', parts)
FR = [(560, 250), (900, 215), (880, 300), (860, 395), (640, 395), (560, 390)]
def build_frame():
    f = oloft('Frame', ostep(560, 575, 252, 390, 10.0, 5, 4, 12.0, 250, 392) + ostep(575, 860, 250, 392, 12.0, 6, 5, 12.5, 222, 395) + ostep(860, 900, 222, 395, 12.5, 6, 5, 10.0, 216, 300), crown=0.8, sh=0.5)
    parts = [mat(f, M['vio'])]
    tg = cprism('tg', cp([(560, 385), (590, 385), (665, 480), (840, 450), (850, 470), (660, 515), (640, 505), (560, 420)], 3), 7.0, 2.0)
    for x in range(680, 820, 34): through(tg, rrect(x, 478, x + 22, 492, 3), ch=0.2, hw=20)
    parts.append(mat(bevel(tg, 0.4, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(mat(cyl('tk', P(915, 430), 10.0, *yy(sgn, 11.0, 15.0), 'Y', 6), M['sil']))
        parts.append(mat(cyl('pin2', P(720, 285), 2.5, *yy(sgn, 11.5, 13.0), 'Y', 8), M['sil']))
        parts.append(mat(cyl('sel', P(800, 345), 4.0, *yy(sgn, 11.5, 13.5), 'Y', 8), M['dk']))
    return join('Frame', parts)
GRIP = [(840, 300), (990, 290), (1040, 320), (1095, 600), (1080, 640), (900, 670), (880, 600), (880, 480), (840, 430)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 13.0, 7.0)
    parts = [mat(bevel(g, 1.0, 1), M['vio'])]
    gb = sband('gb', cp(GRIP, 10), 16.0, 8.0, 420, 640)
    parts.append(mat(bevel(gb, 1.0, 1), M['vio']))
    for sgn in (1, -1):
        sp = cprism('stip', cp([(1000, 420), (1060, 460), (1090, 600), (1020, 610)], 6), 0.8, 0.3, sgn * 16.0)
        parts.append(mat(bevel(sp, 0.1, 1), M['dk']))
        sp2 = cprism('stip2', cp([(890, 480), (970, 470), (980, 600), (895, 620)], 6), 0.8, 0.3, sgn * 16.0)
        parts.append(mat(bevel(sp2, 0.1, 1), M['dk']))
        for pts in (((980, 330), (1000, 420), (1020, 520), (1040, 640)), ((890, 520), (950, 500), (980, 480)), ((890, 590), (950, 570), (990, 560)), ((880, 650), (1000, 640), (1060, 620))):
            parts.append(scroll(list(pts), sgn, 16.8, M['gold'], 0.5))
        for k in range(3):
            parts.append(mat(gbox('fg', X(905), X(880), *yy(sgn, 12.0, 15.0), Z(520 + k * 50), Z(500 + k * 50)), M['vio']))
    bp = cprism('base', cp([(875, 650), (1085, 630), (1095, 670), (880, 690)], 3), 16.0, 3.0)
    parts.append(mat(bevel(bp, 0.4, 1), M['vio']))
    parts.append(mat(gbox('btrim', X(1080), X(1000), -15.0, 15.0, Z(662), Z(640)), M['gold']))
    return join('Grip', parts)
TRG = [(770, 370), (810, 365), (820, 390), (795, 420), (790, 455), (760, 455), (765, 400)]

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Shroud'] = build_shroud(); O['Emitter'] = build_emitter(); O['Frame'] = build_frame(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 2.0), 3.0, 1.0), 0.2, 1), M['sil'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(790, 380), 'Slide': P3(600, 140)})

run(build_all, 'pkp')
