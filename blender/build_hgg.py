# HIGH GRADE GRADUATE - iridescent teal/violet bullpup marksman rifle with gold filigree and carbon furniture.
# Part research (bullpup layout): the action + magazine sit BEHIND the pistol grip inside the stock body, so the magazine seats into a
# mag well cut in the stock and the trigger reaches the sear through a transfer bar running back along the lower receiver; the receiver
# body is the stock (cheek riser on top, butt plate behind); the handguard clamps to the barrel nut at the receiver front; the scope sits
# in rings on a base screwed to the top rail. Each part here meets its parent at one of those joints (conn_check = 0 floats).
# Identity: brass muzzle brake with cyan-lit ports, knurled barrel, octagonal open-front handguard with oval + round holes and a top window
# over green/cyan glow tubes, gold filigree strip with small blocks, engraved receiver with a bolt handle, carbon cheek riser, thumbhole
# stock with a gold owl-and-gear crest, carbon grip with gold trim, carbon magazine with gold bands and a teal base, carbon scope with brass
# turrets on a two-ring mount.
# Ref: Legendary Grade/High Grade Graduate.jpg (3/4; cropped 170,210,1100,540, x2, levelled shear 0.17 -> refs/leg/hgg_grid.png).
# Scale: 1810 grid px ~ 800 mm -> 0.44 mm/px (rear is nearer the camera, so the stock reads ~10% large).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'hgg', 'assets_leg_hgg', 'hgg.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 25, 490, 0.44
C0 = (-0.4, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.5, 0.45), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.4), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.4), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Handguard', 'Receiver', 'Scope'], 'lower': ['Grip', 'Magazine', 'Trigger'], 'attach': ['Stock', 'Muzzle']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('hgg', body='#2a8a9a', dark='#1a1c22', trim='#c8a050', seed=10040, rough=0.18)
    M['teal'] = wornH('hgg_teal', '#2a8aa0', '#5a4aa8', metal=1.0, rough=0.16, wear='#a0e0f0', wear_rough=0.1, edge=0.9, patch=0.6, scratch=0.3, dirt=0.15, seed=10041)
    M['vio'] = wornH('hgg_vio', '#4a3ea0', '#2a6aa0', metal=1.0, rough=0.16, wear='#b0a8f0', wear_rough=0.1, edge=0.9, patch=0.6, scratch=0.3, dirt=0.15, seed=10042)
    M['gold'] = wornH('hgg_gold', '#c8a050', '#a8843a', metal=1.0, rough=0.18, wear='#f0dca0', edge=0.8, seed=10043)
    M['carb'] = wornH('hgg_carb', '#1a1c20', '#2a2c30', metal=0.3, rough=0.3, wear='#4a4e52', wear_metal=0.0, edge=0.6, patch=0.2, scratch=0.3, dirt=0.2, seed=10044)
    M['stl'] = wornH('hgg_stl', '#8a8e96', '#70747c', metal=1.0, rough=0.2, wear='#d0d4da', edge=1.0, seed=10045)
    M['dk'] = wornH('hgg_dk', '#1c2026', '#15181c', metal=0.9, rough=0.3, wear='#70767e', edge=1.0, seed=10046)
    energy('cyan', '#30f0e0', 6.0)
    energy('green', '#30ff80', 5.0)

GLOW = []
ZB = Z(490)
def build_muzzle():
    mz = plathe('Muzzle', [(X(25), 9.0), (X(25), 20.0), (X(40), 23.0), (X(290), 23.0), (X(300), 18.0), (X(300), 9.0)], 24, ZB)
    cut(mz, *[gbox('c', X(x + 18), X(x), -30, 30, ZB - 9, ZB + 9) for x in (105, 145)])
    parts = [mat(bevel(mz, 0.3, 1), M['gold'])]
    for x in (105, 145): GLOW.append(mat(plathe('pg', [(X(x + 18), 0), (X(x + 18), 10.0), (X(x), 10.0), (X(x), 0)], 16, ZB), M['cyan']))
    for x in (200, 230, 260): parts.append(mat(plathe('gr', [(X(x), 0), (X(x), 23.6), (X(x + 6), 23.6), (X(x + 6), 0)], 24, ZB), M['dk']))
    GLOW.append(mat(plathe('bore', [(X(20), 0), (X(20), 9.5), (X(30), 9.5), (X(30), 0)], 16, ZB), M['cyan']))
    return join('Muzzle', parts)
def build_handguard():
    parts = [mat(plathe('brl', [(X(290), 0), (X(290), 10.0), (X(1020), 10.0), (X(1020), 0)], 16, ZB), M['stl'])]
    for k in range(8): parts.append(mat(plathe('kn', [(X(320 + k * 8), 0), (X(320 + k * 8), 11.0), (X(324 + k * 8), 11.0), (X(324 + k * 8), 0)], 16, ZB), M['dk']))
    h = cprism('Handguard', cp([(400, 400), (450, 345), (1000, 338), (1010, 570), (420, 572), (400, 540)], 8), 28.0, 11.0)
    through(h, rrect(410, 380, 480, 560, 30), ch=0.6, hw=40)                          # open front loop
    for k in range(7):
        x = 525 + k * 48
        through(h, rrect(x, 398, x + 26, 446, 12), ch=0.5, hw=40)
        through(h, rrect(x + 5, 522, x + 21, 550, 8), ch=0.5, hw=40)
    pocket(h, rrect(770, 338, 1000, 395, 10), 28.0, depth=18.0, sides=(1, -1), ch=0.5)
    parts.append(mat(bevel(h, 0.4, 1), M['vio']))
    for (x0, x1, z, m) in ((780, 990, 360, 'green'), (800, 980, 378, 'cyan')):
        GLOW.append(mat(plathe('gt', [(X(x0), 0), (X(x0), 7.0), (X(x1), 7.0), (X(x1), 0)], 12, Z(z), 0.0), M[m]))
    parts.append(mat(gbox('cradle', X(1000), X(770), -6.0, 6.0, Z(392), Z(370)), M['dk']))  # tubes rest on a cradle tied to the pocket floor
    for sgn in (1, -1):
        parts.append(plate([(495, 470), (860, 470), (860, 502), (495, 502)], 1.2, 0.5, 'gold', sgn * 28.0))
        for x in (600, 660, 730): parts.append(mat(gbox('blk', X(x + 40), X(x), *yy(sgn, 28.0, 32.0), Z(505), Z(468)), M['dk']))
        parts.append(mat(tube_path('fl', [Vector((X(x), sgn * 29.3, Z(y))) for x, y in ((505, 486), (530, 476), (555, 494), (580, 480))], 0.6, M['dk'], 6), M['dk']))
        parts += dscrews([(495, 378), (752, 372), (972, 538), (495, 542)], sgn, 28.0, 2.6, M['gold'], 0.9)
    parts.append(mat(gbox('nut', X(1030), X(995), -24.0, 24.0, Z(560), Z(350)), M['teal']))
    return join('Handguard', parts)
REC = [(990, 345), (1350, 330), (1470, 345), (1470, 590), (1390, 592), (1180, 568), (990, 568)]
def build_receiver():
    r = cprism('Receiver', cp(REC, 8), 26.0, 10.0)
    for sgn in (1, -1):
        pocket(r, rrect(1100, 520, 1160, 548, 10), 26.0, depth=2.0, sides=(sgn,), ch=0.4)
        dseams(r, [[(1000, 470), (1460, 470)], [(1170, 380), (1170, 560)]], sgn, 26.0, w=0.8, d=0.6)
    parts = [mat(bevel(r, 0.4, 1), M['teal'])]
    for sgn in (1, -1):
        parts.append(plate([(1180, 488), (1305, 488), (1295, 562), (1185, 560)], 1.0, 0.4, 'gold', sgn * 26.0))
        for ln in ([(1190, 495), (1240, 555), (1295, 495)], [(1190, 555), (1240, 495), (1295, 555)]):
            parts.append(mat(tube_path('en', [Vector((X(x), sgn * 27.3, Z(y))) for x, y in ln], 0.5, M['teal'], 6), M['teal']))
        parts.append(flat([(880, 418), (980, 418), (1000, 455), (900, 455)], sgn, 28.0, 0.8, M['gold']))
        parts += dstamp(['HGG MARKSMAN', 'MODEL GRAD-9', 'SER 26-0451', 'CAL 7.62 HV'], 1370, 505, sgn, 26.0, 38.0, M['dk'])
        parts += dscrews([(1028, 378), (1028, 535), (1440, 378), (1438, 560), (1320, 540)], sgn, 26.0, 2.4, M['gold'], 0.8)
        parts += drivets(1020, 1160, 18, 455, sgn, 26.0, 1.2, M['gold'])
    parts.append(mat(plathe('bolt', [(X(1250), 0), (X(1250), 9.0), (X(1340), 9.0), (X(1340), 0)], 14, Z(440), 26.5), M['teal']))
    parts.append(mat(cyl('bk', P(1292, 440), 11.0, 30.0, 40.0, 'Y', 18), M['teal']))
    parts.append(mat(tube_path('tbar', [Vector((X(1220), 0.0, Z(585))), Vector((X(1470), 0.0, Z(585)))], 3.0, M['dk'], 8), M['dk']))
    gd = cprism('gd', cp([(1180, 565), (1295, 565), (1290, 662), (1185, 662)], 6), 6.0, 2.0)
    through(gd, rrect(1200, 585, 1275, 648, 10), ch=0.4, hw=10)
    parts.append(mat(bevel(gd, 0.3, 1), M['teal']))
    parts.append(drail(1010, 1330, 335, 9.0, M['dk'], pitch_px=18, h=4.0))
    return join('Receiver', parts)
def build_stock():
    s = cprism('Stock', cp([(1460, 350), (1830, 352), (1842, 380), (1838, 690), (1700, 702), (1650, 700), (1650, 640), (1470, 640), (1465, 600)], 10), 24.0, 9.0)
    through(s, rrect(1722, 392, 1812, 560, 20), ch=0.6, hw=40)
    for sgn in (1, -1):
        pocket(s, rrect(1560, 440, 1700, 660, 30), 24.0, depth=2.0, sides=(sgn,), ch=0.5)
    parts = [mat(bevel(s, 0.4, 1), M['vio'])]
    ck = cprism('cheek', cp([(1480, 352), (1495, 330), (1760, 330), (1775, 352)], 6), 20.0, 7.0)
    parts.append(mat(bevel(ck, 0.4, 1), M['carb']))
    parts.append(plate([(1828, 352), (1852, 352), (1852, 700), (1828, 700)], 25.0, 5.0, 'gold'))
    for sgn in (1, -1):
        crest = cyl('crest', P(1630, 545), 50.0 * MMPX, *yy(sgn, 21.5, 23.0), 'Y', 32)
        parts.append(mat(bevel(crest, 0.2, 1), M['gold']))
        parts.append(mat(cyl('ci', P(1630, 545), 40.0 * MMPX, *yy(sgn, 22.8, 23.4), 'Y', 32), M['vio']))
        owl = [(1630, 490), (1648, 515), (1690, 495), (1672, 545), (1650, 595), (1630, 615), (1610, 595), (1588, 545), (1570, 495), (1612, 515)]
        parts.append(flat(owl, sgn, 23.2, 0.8, M['gold']))
        parts += dscrews([(1490, 600), (1812, 392), (1805, 662)], sgn, 24.0, 2.4, M['gold'], 0.8)
        parts.append(dlever([(1712, 420), (1724, 412), (1726, 520), (1714, 525)], sgn, 24.0, M['dk']))
        parts.append(dloop((1760, 680), sgn, 24.0, 7.0, M['gold']))
        parts.append(plate([(1415, 420), (1560, 420), (1560, 460), (1415, 460)], 1.0, 0.4, 'carb', sgn * 26.2))
        parts.append(dknurl(1425, 1550, 425, 455, sgn, 26.6, 12, M['carb']))
    return join('Stock', parts)
def build_grip():
    g = cprism('Grip', cp([(1285, 570), (1390, 575), (1472, 835), (1420, 860), (1345, 850), (1300, 700)], 10), 15.0, 8.0)
    parts = [mat(bevel(g, 0.4, 1), M['carb'])]
    for sgn in (1, -1):
        parts.append(mat(tube_path('gt', [Vector((X(x), sgn * 15.4, Z(y))) for x, y in ((1305, 650), (1330, 700), (1360, 760), (1410, 840))], 1.1, M['gold'], 6), M['gold']))
        parts.append(dknurl(1330, 1430, 600, 820, sgn, 15.0, 12, M['carb'], vertical=False))
    return join('Grip', parts)
def build_magazine():
    mg = cprism('Magazine', cp([(1475, 625), (1648, 625), (1648, 905), (1470, 885)], 6), 14.0, 5.0)
    parts = [mat(bevel(mg, 0.3, 1), M['carb'])]
    for k in range(4): parts.append(plate([(1480, 680 + k * 50), (1600, 668 + k * 50), (1600, 676 + k * 50), (1480, 688 + k * 50)], 15.0, 1.5, 'gold'))
    parts.append(plate([(1458, 858), (1655, 880), (1652, 918), (1455, 895)], 16.0, 4.0, 'teal'))
    return join('Magazine', parts)
def build_scope():
    zs = Z(280)
    parts = [mat(plathe('Scope', [(X(1015), 30.0), (X(1015), 40.0), (X(1030), 42.0), (X(1110), 42.0), (X(1130), 26.0), (X(1300), 24.0), (X(1320), 28.0), (X(1345), 28.0), (X(1345), 20.0)], 24, zs), M['carb'])]
    for (a, b) in ((1030, 1040), (1100, 1110), (1300, 1310), (1335, 1345)): parts.append(mat(plathe('gb', [(X(a), 0), (X(a), 42.8 if a < 1200 else 28.8), (X(b), 42.8 if a < 1200 else 28.8), (X(b), 0)], 24, zs), M['gold']))
    GLOW.append(mat(plathe('lens', [(X(1012), 0), (X(1012), 31.0), (X(1020), 31.0), (X(1020), 0)], 24, zs), M['cyan']))
    parts.append(mat(plathe('turT', [(0, 0)], 4, zs) if False else cyl('turT', (X(1210), zs + 32.0), 10.0, -10.0, 10.0, 'Y', 18), M['gold']))
    tt = lathe('tt', [(0, 0), (0, 10.0), (14.0, 10.0), (14.0, 0)], 18)
    for v in tt.data.vertices: v.co.x, v.co.y, v.co.z = X(1210) + v.co.y, v.co.z, zs + 20.0 + v.co.x
    parts.append(mat(tt, M['gold']))
    for sgn in (1, -1):
        st = lathe('st', [(0, 0), (0, 10.0), (14.0, 10.0), (14.0, 0)], 18)
        for v in st.data.vertices: v.co.x, v.co.y, v.co.z = X(1245) + v.co.y, sgn * (20.0 + v.co.x), zs + v.co.z
        parts.append(mat(st, M['gold']))
    for xr in (1060, 1260):
        ring = cprism('ring', cp([(xr - 22, 240), (xr + 22, 240), (xr + 22, 345), (xr - 22, 345)], 4), 30.0 if xr < 1200 else 20.0, 3.0)
        cut(ring, plathe('c', [(X(xr - 30), 0), (X(xr - 30), (41.0 if xr < 1200 else 23.5)), (X(xr + 30), (41.0 if xr < 1200 else 23.5)), (X(xr + 30), 0)], 24, zs))
        parts.append(mat(bevel(ring, 0.3, 1), M['teal']))
        for sgn in (1, -1): parts.append(dscrew((xr, 330), sgn, 30.0 if xr < 1200 else 20.0, 2.0, M['gold'], 0.6))
    return join('Scope', parts)
TRG = [(1235, 575), (1252, 575), (1256, 630), (1240, 632)]

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); O['Stock'] = build_stock()
    O['Grip'] = build_grip(); O['Magazine'] = build_magazine(); O['Scope'] = build_scope()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1240, 575), 'Magazine': P3(1560, 630)})

run(build_all, 'hgg')
