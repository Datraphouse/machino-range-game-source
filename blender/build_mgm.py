# MAGIC MISSILE - polished gold + violet arcane launcher: blade top rail, keel underbody, open rail window, glowing core tube, engraved
# stock tube, slim fore-grip and swept pistol grip.
# Part research (railgun layout): two parallel conducting rails with an armature between them, held apart by insulators inside a
# containment barrel; a capacitor bank / power supply feeds the rails at the breech. Mapped here: the gold blade (upper rail) and the
# violet keel (lower rail) run the full length and are bridged by insulator posts around the open front window; the glowing core tube
# at the breech = capacitor bank feeding them; the engraved rear tube = power pack / stock. Grips hang off the keel (conn_check = 0).
# Identity: knife-edge gold top blade, pointed violet keel with gold stripe + LEGENDARY ARCANE ORDNANCE stamp, open gold front frame,
# gold core cylinder with violet light strips, engraved caps and OMOLON-style roundel, violet rings, ribbed engraved gold rear tube
# with violet end cap + small fin, violet fore-grip with gold engraved bands, swept violet pistol grip, gold trigger.
# Ref: Legendary Grade/Magic Missile.jpg (faces left, levelled shear 0.16). 1350 px ~ 800 mm -> 0.6 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'mgm', 'assets_leg_mgm', 'mgm.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 20, 300, 0.6
C0 = (-0.4, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.1, 0.0), C0), 'hero': (rel(1.15, 1.4, 0.46), C0),
         'q_front_hi': (rel(1.15, 0.95, 0.78), C0), 'q_rear_hi': (rel(-1.15, 0.95, 0.78), C0),
         'q_front_low': (rel(1.15, -1.05, -0.41), C0), 'q_rear_right': (rel(-1.15, -1.15, 0.41), C0),
         'front': (rel(2.1, 0.0, 0.0), C0), 'rear': (rel(-2.1, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.1), C0), 'under': (rel(0.0, 0.001, -2.1), C0)}
GROUPS = {'upper': ['Blade', 'Core', 'Frame'], 'lower': ['Keel', 'Grip', 'Fore', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('mgm', body='#d8b860', dark='#2a1a50', trim='#d8b860', seed=10110, rough=0.12)
    M['gold'] = wornH('mgm_gold', '#d8b860', '#c8a448', metal=1.0, rough=0.12, wear='#fff0c0', wear_rough=0.08, edge=0.5, patch=0.3, scratch=0.15, dirt=0.08, seed=10111)
    M['egold'] = wornH('mgm_eg', '#a88a40', '#c8a850', metal=1.0, rough=0.3, wear='#f0dca0', edge=0.8, patch=0.8, seed=10112)
    M['vio'] = wornH('mgm_vio', '#2a1a50', '#1a2a50', metal=0.9, rough=0.16, wear='#7060b0', edge=0.6, patch=0.6, seed=10113)
    M['dk'] = wornH('mgm_dk', '#1a1420', '#141018', metal=0.8, rough=0.3, wear='#605870', edge=0.8, seed=10114)
    energy('void', '#9a4aff', 2.2)

GLOW = []
ZB = Z(300)
def build_blade():
    b = cprism('Blade', cp([(20, 193), (400, 185), (720, 186), (900, 195), (1060, 213), (1000, 222), (720, 230), (400, 225), (200, 212)], 4), 9.0, 4.0)
    parts = [mat(bevel(b, 0.3, 1), M['gold'])]
    rd = cprism('ridge', cp([(720, 184), (880, 186), (1000, 205), (880, 196), (720, 194)], 3), 4.0, 1.5)
    parts.append(mat(bevel(rd, 0.2, 1), M['egold']))
    for sgn in (1, -1):
        for k in range(8): parts.append(mat(gbox('en', X(760 + k * 28 + 8), X(760 + k * 28), *yy(sgn, 8.6, 9.4), Z(212), Z(200)), M['egold']))
    return join('Blade', parts)
def build_keel():
    k = cprism('Keel', cp([(55, 297), (300, 310), (700, 330), (1000, 330), (1090, 345), (1000, 375), (880, 395), (720, 412), (520, 400), (400, 360), (200, 330)], 8), 11.0, 5.0)
    parts = [mat(bevel(k, 0.4, 1), M['vio'])]
    kb = sband('kb', cp([(55, 297), (300, 310), (700, 330), (1000, 330), (1090, 345), (1000, 375), (880, 395), (720, 412), (520, 400), (400, 360), (200, 330)], 8), 14.0, 5.0, 330, 395)
    parts.append(mat(bevel(kb, 0.3, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(mat(tube_path('gs', [Vector((X(x), sgn * 14.3, Z(y))) for x, y in ((400, 355), (430, 345), (900, 350), (1000, 345))], 1.2, M['gold'], 6), M['gold']))
        parts += dstamp(['LEGENDARY', 'ARCANE ORDNANCE', '// UNIT 001'], 560, 372, sgn, 14.0, 46.0, M['gold'])
        parts += dstamp(['CHAMBER 01 // AETHER CELL'], 760, 380, sgn, 14.0, 60.0, M['gold'])
        GLOW.append(mat(gbox('kg', X(800), X(735), *yy(sgn, 13.6, 14.6), Z(378), Z(368)), M['void']))
        GLOW.append(mat(gbox('kg2', X(930), X(880), *yy(sgn, 13.6, 14.6), Z(378), Z(368)), M['void']))
        parts += dscrews([(310, 330), (720, 350), (1020, 352)], sgn, 14.0, 1.6, M['gold'], 0.5)
    return join('Keel', parts)
def build_frame():
    f = cprism('Frame', cp([(195, 215), (490, 222), (495, 305), (200, 300)], 4), 13.0, 4.0)
    through(f, rrect(255, 252, 470, 290, 6), ch=0.4, hw=30)
    parts = [mat(bevel(f, 0.3, 1), M['gold'])]
    for x in (225, 480):
        parts.append(mat(gbox('post', X(x + 12), X(x - 12), -12.0, 12.0, Z(320), Z(205)), M['gold']))
    GLOW.append(mat(plathe('arm', [(X(250), 0), (X(250), 6.0), (X(480), 6.0), (X(480), 0)], 12, Z(272)), M['void']))
    for sgn in (1, -1): parts += dstamp(['CORE 01'], 300, 238, sgn, 13.0, 25.0, M['egold'])
    return join('Frame', parts)
def build_core():
    parts = [mat(plathe('Core', [(X(490), 0), (X(490), 26.0), (X(500), 29.0), (X(1000), 29.0), (X(1005), 26.0), (X(1005), 0)], 32, Z(292)), M['gold'])]
    for (a, b) in ((495, 505), (880, 910), (985, 1005)):
        parts.append(mat(plathe('vr', [(X(a), 0), (X(a), 31.0), (X(b), 31.0), (X(b), 0)], 32, Z(292)), M['vio']))
    for (a, b) in ((620, 640), (700, 760), (760, 800)):
        parts.append(mat(plathe('cap', [(X(a), 0), (X(a), 32.0), (X(b), 32.0), (X(b), 0)], 32, Z(292)), M['egold']))
    for sgn in (1, -1):
        GLOW.append(mat(gbox('cs', X(620), X(510), *yy(sgn, 27.0, 29.8), Z(294), Z(282)), M['void']))
        GLOW.append(mat(gbox('cs2', X(900), X(810), *yy(sgn, 27.0, 29.8), Z(305), Z(292)), M['void']))
        rd = cyl('rnd', P(690, 300), 18.0, *yy(sgn, 27.0, 32.0), 'Y', 28)
        parts.append(mat(rd, M['egold']))
        for k in range(4): parts.append(mat(gbox('kn', X(818 + k * 18 + 10), X(818 + k * 18), *yy(sgn, 20.0, 32.0), Z(330), Z(316)), M['gold']))
    return join('Core', parts)
def build_stock():
    parts = [mat(plathe('Stock', [(X(1000), 0), (X(1000), 32.0), (X(1300), 30.0), (X(1345), 24.0), (X(1350), 0)], 32, Z(312)), M['gold'])]
    for k in range(9):
        x = 1030 + k * 32
        parts.append(mat(plathe('rib', [(X(x), 0), (X(x), 33.0 - k * 0.3), (X(x + 8), 33.0 - k * 0.3), (X(x + 8), 0)], 32, Z(312)), M['egold']))
    parts.append(mat(plathe('cap', [(X(1335), 0), (X(1335), 25.0), (X(1352), 18.0), (X(1352), 0)], 24, Z(312)), M['vio']))
    for (x, z) in ((1030, 300), (1055, 300)):
        for sgn in (1, -1): parts.append(mat(cyl('gem', P(x, z), 5.0, *yy(sgn, 29.0, 33.5), 'Y', 6), M['vio']))
    fin = cprism('fin', cp([(1300, 360), (1330, 360), (1320, 395), (1305, 385)], 3), 3.0, 1.0)
    parts.append(mat(bevel(fin, 0.2, 1), M['gold']))
    return join('Stock', parts)
def build_fore():
    f = cprism('Fore', cp([(530, 395), (585, 395), (580, 520), (565, 560), (548, 560), (535, 520)], 10), 11.0, 5.0)
    parts = [mat(bevel(f, 0.4, 1), M['vio'])]
    for (a, b) in ((410, 440), (465, 510)):
        bd = cprism('bd', cp([(528, a), (587, a), (585, b), (530, b)], 3), 12.5, 3.0)
        parts.append(mat(bevel(bd, 0.3, 1), M['egold']))
    return join('Fore', parts)
def build_grip():
    g = cprism('Grip', cp([(805, 400), (875, 400), (900, 520), (890, 590), (865, 590), (830, 500), (790, 490)], 10), 12.0, 5.0)
    parts = [mat(bevel(g, 0.4, 1), M['vio'])]
    for sgn in (1, -1): parts.append(dknurl(840, 885, 430, 560, sgn, 12.0, 12, M['vio'], vertical=False))
    return join('Grip', parts)
TRG = [(795, 400), (812, 400), (808, 480), (792, 470)]

def build_all():
    materials()
    O = {}
    O['Blade'] = build_blade(); O['Keel'] = build_keel(); O['Frame'] = build_frame(); O['Core'] = build_core()
    O['Stock'] = build_stock(); O['Fore'] = build_fore(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Keel' for n in O if n != 'Keel'}
    return finish(O, 'Rifle', par, {'Trigger': P3(800, 400)})

run(build_all, 'mgm')
