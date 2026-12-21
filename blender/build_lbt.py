# LASER BLASTA - pearl-mint + black energy rifle with a visible glowing coil chamber, gold trim, finned legs and a battery base.
# Part research (laser construction): pump source + gain medium inside an optical resonator, a power supply feeding the pump, and a
# cooling loop (heat exchanger, pump, piping) around the gain module; the beam leaves through the resonator's output optic. Mapped here:
# battery base under the grip = power supply, the glowing coil = pump around the gain rod, front lens + rear mirror disc bound the
# resonator, the perforated shroud = heat exchanger over the beam tube, the coolant line runs along it. All are carried by the black
# receiver; the mint chassis wraps under it; stock and legs bolt on (conn_check = 0 floats).
# Identity: long black perforated shroud with a glowing beam line and chevron nose, mint lower chassis with a front fin leg and a rear
# fin leg, AETHEREAL FOUNDRY plate, humped mint upper with a gold-framed window, exposed coil chamber with lens + mirror discs, carbon
# grip, gold trigger-guard sweep, mint battery base with glow strip, angled stock pad, gold/teal red-dot and a gold front blade.
# Ref: Legendary Grade/Laser Blasta.jpg (levelled shear 0.083). 1350 px ~ 840 mm -> 0.62 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'lbt', 'assets_leg_lbt', 'lbt.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 265, 0.62
C0 = (-0.42, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.5, 0.48), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.82), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.82), C0),
         'q_front_low': (rel(1.2, -1.1, -0.43), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.43), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Shroud', 'Upper', 'Core', 'Optic'], 'lower': ['Receiver', 'Chassis', 'Grip', 'Trigger'], 'attach': ['Stock', 'Battery']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('lbt', body='#9ad0c4', dark='#16181c', trim='#c8b080', seed=10090, rough=0.2)
    M['mint'] = wornH('lbt_mint', '#9ad0c4', '#a8b8d8', metal=1.0, rough=0.16, wear='#e0f4f0', wear_rough=0.1, edge=0.6, patch=0.6, scratch=0.2, dirt=0.1, seed=10091)
    M['blk'] = wornH('lbt_blk', '#16181c', '#1c1f24', metal=0.8, rough=0.25, wear='#5a6068', edge=0.8, seed=10092)
    M['gold'] = wornH('lbt_gold', '#c8b080', '#b09868', metal=1.0, rough=0.2, wear='#f0e4c0', edge=0.6, seed=10093)
    M['stl'] = wornH('lbt_stl', '#a8acb4', '#9498a0', metal=1.0, rough=0.18, wear='#e0e4ea', edge=0.7, seed=10094)
    M['carb'] = wornH('lbt_carb', '#1a1c20', '#2a2c30', metal=0.3, rough=0.3, wear='#4a4e52', wear_metal=0.0, edge=0.5, seed=10095)
    energy('cyan', '#30f0d0', 2.5)

GLOW = []
ZB = Z(265)
def build_shroud():
    s = cprism('Shroud', cp([(30, 205), (580, 198), (745, 215), (745, 300), (30, 300)], 6), 13.0, 8.0)
    for k in range(14):
        x = 120 + k * 42
        through(s, rrect(x, 234, x + 22, 246, 6), ch=0.4, hw=30)
        through(s, rrect(x + 10, 284, x + 30, 294, 5), ch=0.4, hw=30)
    parts = [mat(bevel(s, 0.4, 1), M['blk'])]
    parts.append(mat(plathe('tube', [(X(40), 0), (X(40), 8.0), (X(745), 8.0), (X(745), 0)], 16, ZB), M['stl']))
    GLOW.append(mat(plathe('beam', [(X(200), 0), (X(200), 3.0), (X(740), 3.0), (X(740), 0)], 10, ZB), M['cyan']))
    parts.append(mat(plathe('mz', [(X(10), 7.0), (X(10), 17.0), (X(40), 17.0), (X(40), 7.0)], 20, ZB), M['blk']))
    parts.append(mat(plathe('mzi', [(X(8), 0), (X(8), 7.4), (X(16), 7.4), (X(16), 0)], 14, ZB), M['cyan']))
    for sgn in (1, -1):
        for k in range(3):
            parts.append(mat(tube_path('ch', [Vector((X(x), sgn * 13.4, Z(y))) for x, y in ((115 + k * 14, 245), (135 + k * 14, 265), (115 + k * 14, 285))], 1.4, M['blk'], 6), M['blk']))
        parts.append(mat(rod(Vector((X(210), sgn * 12.0, Z(267))), Vector((X(730), sgn * 12.0, Z(267))), 1.6, M['stl'], 8), M['stl']))
        parts += dscrews([(60, 222), (720, 285)], sgn, 13.0, 1.8, M['stl'], 0.6)
    for k in range(7):
        x = 145 + k * 84
        bd = cprism('bd', cp([(x, 202), (x + 13, 202), (x + 13, 298), (x, 298)], 3), 15.0, 5.0)
        parts.append(mat(bevel(bd, 0.3, 1), M['blk']))
    parts.append(drail(40, 580, 200, 7.0, M['blk'], pitch_px=22, h=3.0))
    return join('Shroud', parts)
def build_chassis():
    c = cprism('Chassis', cp([(30, 302), (820, 300), (900, 380), (880, 470), (800, 590), (790, 570), (830, 460), (790, 395), (300, 385), (200, 390), (140, 420), (95, 475), (85, 470), (90, 380), (28, 320)], 14), 11.0, 6.0)
    cb = cprism('cb', cp([(32, 304), (815, 302), (815, 382), (300, 380), (200, 386), (40, 330)], 8), 15.5, 6.0)
    parts = [mat(bevel(c, 0.4, 1), M['mint']), mat(bevel(cb, 0.4, 1), M['mint'])]
    for sgn in (1, -1):
        pn = cprism('pn', cp([(185, 312), (815, 308), (815, 360), (300, 362), (185, 385)], 6), 1.2, 0.5, sgn * 16.0)
        parts.append(mat(bevel(pn, 0.2, 1), M['blk']))
        parts.append(mat(tube_path('gl', [Vector((X(x), sgn * 16.4, Z(y))) for x, y in ((295, 380), (310, 362), (650, 352), (800, 346), (850, 380))], 0.9, M['gold'], 6), M['gold']))
        parts += dstamp(['AETHEREAL FOUNDRY'], 270, 332, sgn, 17.2, 40.0, M['mint'])
        parts += dstamp(['PDS-9 // 0451', 'POWER 18 KJ'], 770, 325, sgn, 17.2, 34.0, M['mint'])
        parts += dscrews([(850, 465)], sgn, 11.0, 2.0, M['stl'], 0.7)
        parts += dscrews([(120, 335)], sgn, 15.5, 2.0, M['stl'], 0.7)
    return join('Chassis', parts)
def build_receiver():
    r = cprism('Receiver', cp([(740, 205), (1270, 225), (1280, 345), (1100, 352), (900, 350), (740, 300)], 8), 17.0, 9.0)
    through(r, rrect(745, 222, 1010, 300, 14), ch=0.6, hw=40)
    parts = [mat(bevel(r, 0.4, 1), M['blk'])]
    for sgn in (1, -1):
        parts.append(mat(gbox('scr', X(895), X(845), *yy(sgn, 16.6, 18.0), Z(345), Z(322)), M['stl']))
        GLOW.append(mat(gbox('sg', X(888), X(852), *yy(sgn, 17.6, 18.4), Z(340), Z(328)), M['cyan']))
        parts.append(mat(rod(Vector((X(1160), sgn * 17.5, Z(310))), Vector((X(1240), sgn * 17.5, Z(255))), 4.5, M['stl'], 10), M['stl']))
        parts.append(mat(cyl('emb', P(1235, 320), 9.0, *yy(sgn, 16.5, 18.8), 'Y', 20), M['gold']))
        parts.append(mat(cyl('dial', P(1050, 325), 9.0, *yy(sgn, 16.5, 19.5), 'Y', 16), M['gold']))
        for k in range(4): parts.append(mat(gbox('vt', X(1105 + k * 10), X(1100 + k * 10), *yy(sgn, 16.0, 17.6), Z(320), Z(290)), M['stl']))
    return join('Receiver', parts)
def build_upper():
    u = cprism('Upper', cp([(580, 195), (600, 182), (720, 178), (870, 150), (1050, 160), (1270, 225), (1340, 232), (1340, 250), (1260, 245), (1040, 205), (760, 210), (600, 222)], 12), 24.0, 11.0)
    parts = [mat(bevel(u, 0.4, 1), M['mint'])]
    for sgn in (1, -1):
        wn = cprism('wn', cp([(790, 195), (1040, 195), (1040, 215), (790, 215)], 4), 1.0, 0.4, sgn * 22.0)
        parts.append(mat(bevel(wn, 0.2, 1), M['gold']))
        GLOW.append(mat(gbox('wg', X(980), X(840), *yy(sgn, 21.8, 22.9), Z(212), Z(198)), M['cyan']))
        parts.append(mat(tube_path('gt', [Vector((X(x), sgn * 24.3, Z(y))) for x, y in ((740, 210), (760, 190), (1030, 185), (1150, 230))], 0.8, M['gold'], 6), M['gold']))
        parts += dscrews([(615, 205), (1230, 233)], sgn, 24.0, 1.8, M['gold'], 0.6)
    return join('Upper', parts)
CZ = Z(262)
def build_core():
    parts = [mat(plathe('Core', [(X(745), 0), (X(745), 18.0), (X(1010), 18.0), (X(1010), 0)], 20, CZ), M['blk'])]
    for k in range(14):
        x = 845 + k * 11
        GLOW.append(mat(plathe('coil', [(X(x), 0), (X(x), 24.0), (X(x + 6), 24.0), (X(x + 6), 0)], 20, CZ), M['cyan']))
    GLOW.append(mat(plathe('lens', [(X(752), 0), (X(752), 20.0), (X(778), 20.0), (X(778), 0)], 24, CZ), M['cyan']))
    for (a, b) in ((780, 800), (815, 840), (1000, 1010)): parts.append(mat(plathe('rg', [(X(a), 0), (X(a), 22.0), (X(b), 22.0), (X(b), 0)], 24, CZ), M['stl']))
    for sgn in (1, -1): parts.append(mat(gbox('rail', X(1008), X(747), *yy(sgn, 15.0, 17.5), CZ - 3, CZ + 3), M['stl']))
    return join('Core', parts)
def build_grip():
    g = cprism('Grip', cp([(1020, 345), (1100, 345), (1140, 500), (1085, 505), (1040, 430), (1020, 390)], 8), 13.0, 7.0)
    parts = [mat(bevel(g, 0.4, 1), M['carb'])]
    for sgn in (1, -1): parts.append(dknurl(1045, 1125, 370, 490, sgn, 13.0, 14, M['carb'], vertical=False))
    gd = [Vector((X(x), 0, Z(y))) for x, y in ((905, 352), (900, 400), (930, 440), (1000, 490), (1080, 505))]
    parts.append(mat(tube_path('gd', gd, 4.5, M['gold'], 8), M['gold']))
    return join('Grip', parts)
def build_battery():
    b = cprism('Battery', cp([(920, 498), (1150, 500), (1155, 540), (1120, 570), (1000, 600), (930, 580)], 10), 22.0, 10.0)
    parts = [mat(bevel(b, 0.4, 1), M['mint'])]
    for sgn in (1, -1):
        GLOW.append(mat(gbox('bg', X(1140), X(1080), *yy(sgn, 15.8, 16.8), Z(535), Z(522)), M['cyan']))
        parts.append(mat(gbox('bgf', X(1145), X(1075), *yy(sgn, 15.0, 16.0), Z(540), Z(517)), M['blk']))
        for k in range(3): parts.append(mat(gbox('vt', X(950 + k * 12), X(944 + k * 12), *yy(sgn, 21.5, 22.8), Z(560), Z(520)), M['blk']))
        parts.append(mat(gbox('btn', X(1030), X(1015), *yy(sgn, 21.5, 23.5), Z(552), Z(538)), M['blk']))
    return join('Battery', parts)
def build_stock():
    s = cprism('Stock', cp([(1265, 225), (1335, 230), (1360, 245), (1350, 430), (1330, 445), (1285, 440), (1275, 330)], 8), 20.0, 9.0)
    parts = [mat(bevel(s, 0.4, 1), M['mint'])]
    for sgn in (1, -1): parts.append(plate([(1290, 280), (1330, 285), (1330, 300), (1290, 296)], 0.8, 0.3, 'blk', sgn * 20.0))
    parts.append(plate([(1348, 250), (1362, 250), (1352, 430), (1338, 432)], 20.5, 3.0, 'blk'))
    return join('Stock', parts)
def build_optic():
    m = cprism('Optic', cp([(955, 148), (1060, 148), (1060, 162), (955, 162)], 3), 9.0, 2.5)
    parts = [mat(bevel(m, 0.3, 1), M['stl'])]
    hd = cprism('hd', cp([(975, 105), (1010, 100), (1035, 130), (1030, 148), (975, 148)], 6), 10.0, 3.0)
    through(hd, rrect(982, 112, 1022, 142, 6), ch=0.4, hw=20)
    parts.append(mat(bevel(hd, 0.3, 1), M['gold']))
    GLOW.append(mat(gbox('gl', X(1022), X(982), -1.0, 1.0, Z(142), Z(112)), M['cyan']))
    bl = cprism('blade', cp([(870, 150), (880, 120), (892, 125), (900, 150)], 3), 4.0, 1.0)
    parts.append(mat(bevel(bl, 0.2, 1), M['gold']))
    parts.append(mat(gbox('bb', X(950), X(865), -6.0, 6.0, Z(160), Z(148)), M['gold']))
    return join('Optic', parts)
TRG = [(1030, 352), (1045, 352), (1052, 400), (1035, 398)]

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Chassis'] = build_chassis(); O['Receiver'] = build_receiver(); O['Upper'] = build_upper()
    O['Core'] = build_core(); O['Grip'] = build_grip(); O['Battery'] = build_battery(); O['Stock'] = build_stock(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1035, 352), 'Battery': P3(1040, 500)})

run(build_all, 'lbt')
