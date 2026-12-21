# JACKKER GUN - navy-blue AR-pattern carbine with gold rail teeth, cyan-lit angled handguard slots, carbon grip.
# Part research (AR-15 anatomy): two halves - the UPPER receiver carries the barrel (held by a barrel nut), the handguard (free-floats
# over the barrel, bolted to the barrel nut), charging handle, forward assist and dust cover; the LOWER receiver holds the fire-control
# group, the magazine well, the pistol grip and the buffer tube (locked by a castle nut) that the stock slides on. Joints here: barrel
# into barrel nut collar, handguard onto that collar, upper on lower, mag inside the flared well, grip/tube/stock on the lower, sights on
# the top rail (conn_check = 0 floats).
# Identity: black muzzle brake with two square ports, ribbed barrel collars, gas-block front post, quad-rail handguard with gold teeth
# and 2 rows of slanted cyan slots, middle rail with a glow strip, navy upper with forward assist / charging handle / dust cover, lower
# with gold "A" crest + stamp, flared gold mag-well lip, selector, mag release, bolt catch, gold end plate, buffer tube, adjustable stock
# with gold strip, smoked mag with ribs and navy baseplate, carbon grip, holo front sight + small rear aperture with brass rings.
# Ref: Legendary Grade/Jackker Gun.jpg (levelled shear 0.07, crop y 80..680). 1340 px ~ 860 mm -> 0.64 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'jkg', 'assets_leg_jkg', 'jkg.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 5, 285, 0.64
C0 = (-0.43, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.3, 0.0), C0), 'hero': (rel(1.25, 1.55, 0.5), C0),
         'q_front_hi': (rel(1.25, 1.05, 0.85), C0), 'q_rear_hi': (rel(-1.25, 1.05, 0.85), C0),
         'q_front_low': (rel(1.25, -1.15, -0.45), C0), 'q_rear_right': (rel(-1.25, -1.25, 0.45), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.3), C0), 'under': (rel(0.0, 0.001, -2.3), C0)}
GROUPS = {'upper': ['Handguard', 'Upper', 'Barrel', 'Optic'], 'lower': ['Lower', 'Grip', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    shiny('jkg', body='#2c3e5e', dark='#1a1c20', trim='#c0a060', seed=10060, rough=0.3)
    M['nav'] = wornH('jkg_nav', '#2c3e5e', '#26364f', metal=0.6, rough=0.3, wear='#8aa0c0', edge=0.9, patch=0.3, scratch=0.35, dirt=0.15, seed=10061)
    M['gold'] = wornH('jkg_gold', '#c0a060', '#a88a48', metal=1.0, rough=0.22, wear='#f0dca0', edge=0.8, seed=10062)
    M['blk'] = wornH('jkg_blk', '#1c1e22', '#151619', metal=0.9, rough=0.3, wear='#6a7078', edge=1.0, seed=10063)
    M['carb'] = wornH('jkg_carb', '#1a1c20', '#2a2c30', metal=0.3, rough=0.3, wear='#4a4e52', wear_metal=0.0, edge=0.6, seed=10064)
    M['smk'] = wornH('jkg_smk', '#2a2c30', '#34363a', metal=0.2, rough=0.25, wear='#60646a', wear_metal=0.0, edge=0.5, seed=10065)
    energy('cyan', '#30e8f0', 3.5)

GLOW = []
ZB = Z(285)
def build_barrel():
    parts = [mat(plathe('Barrel', [(X(150), 0), (X(150), 9.0), (X(300), 9.0), (X(300), 0)], 24, ZB), M['blk'])]
    mz = plathe('mz', [(X(5), 7.0), (X(5), 15.0), (X(150), 15.0), (X(160), 11.0), (X(160), 7.0)], 8, ZB)
    for x in (30, 90): cut(mz, gbox('p', X(x + 28), X(x), -30, 30, ZB - 8, ZB + 8))
    parts.append(mat(bevel(mz, 0.6, 1), M['blk']))
    for (a, b, r) in ((165, 195, 13.0), (200, 240, 14.0)):
        parts.append(mat(plathe('col', [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], 16, ZB), M['blk']))
        for k in range(3): parts.append(mat(plathe('rb', [(X(a + 4 + k * 9), 0), (X(a + 4 + k * 9), r + 1.0), (X(a + 8 + k * 9), r + 1.0), (X(a + 8 + k * 9), 0)], 16, ZB), M['blk']))
    gb = cprism('gblk', cp([(215, 215), (250, 215), (255, 300), (215, 300)], 3), 9.0, 2.5)
    parts.append(mat(bevel(gb, 0.3, 1), M['blk']))
    nut = plathe('nut', [(X(245), 0), (X(245), 48.0), (X(300), 52.0), (X(300), 0)], 24, Z(275))
    parts.append(mat(bevel(nut, 0.4, 1), M['blk']))
    for k in range(12):
        t = k * pi / 6
        parts.append(mat(gbox('nt', X(262), X(252), 50.0 * cos(t) - 2, 50.0 * cos(t) + 2, Z(275) + 50.0 * sin(t) - 2, Z(275) + 50.0 * sin(t) + 2), M['blk']))
    return join('Barrel', parts)
def build_handguard():
    h = cprism('Handguard', cp([(290, 185), (705, 180), (705, 378), (295, 378)], 8), 17.0, 9.0)
    band = cprism('hb', cp([(300, 195), (700, 192), (700, 368), (300, 368)], 8), 23.0, 9.0)
    for k in range(9):
        x = 335 + k * 37
        for (ya, yb) in ((205, 245), (318, 360)):
            cut(band, cprism('c', cp([(x + 12, ya), (x + 24, ya), (x + 12, yb), (x, yb)], 5), 30.0, 0.5))
            for sgn in (1, -1):
                GLOW.append(mat(_flat_prism('sl', PP([(x + 12, ya + 2), (x + 23, ya + 2), (x + 12, yb - 2), (x + 1, yb - 2)]), 'Y', *yy(sgn, 16.0, 17.6)), M['cyan']))
    parts = [mat(bevel(h, 0.4, 1), M['nav']), mat(bevel(band, 0.3, 1), M['nav'])]
    for sgn in (1, -1):
        mr = cprism('mr', cp([(335, 262), (700, 262), (700, 300), (335, 300)], 3), 3.5, 1.0, sgn * 25.5)
        parts.append(mat(bevel(mr, 0.2, 1), M['blk']))
        for k in range(11): parts.append(mat(gbox('mt', X(350 + k * 32 + 14), X(350 + k * 32), *yy(sgn, 27.0, 29.0), Z(300), Z(262)), M['gold']))
        GLOW.append(mat(gbox('gs', X(690), X(370), *yy(sgn, 28.4, 29.2), Z(287), Z(282)), M['cyan']))
        parts += dscrews([(320, 215), (320, 345), (685, 330)], sgn, 23.0, 2.4, M['gold'], 0.8)
    for (z0, z1) in ((172, 186), (376, 390)):
        parts.append(mat(gbox('rl', X(700), X(300), -8.0, 8.0, Z(z1), Z(z0)), M['blk']))
        for k in range(13): parts.append(mat(gbox('rt', X(310 + k * 30 + 14), X(310 + k * 30), -10.0, 10.0, Z(z1 + 2) if z0 > 300 else Z(z1 - 2), Z(z0 - 6) if z0 < 300 else Z(z0 + 6)), M['gold']))
    return join('Handguard', parts)
def build_upper():
    u = cprism('Upper', cp([(695, 190), (1100, 192), (1105, 300), (695, 300)], 6), 19.0, 10.0)
    for sgn in (1, -1):
        pocket(u, rrect(905, 262, 1040, 292, 6), 19.0, depth=3.0, sides=(sgn,), ch=0.4)
        dseams(u, [[(700, 300), (1100, 300)], [(860, 200), (860, 300)]], sgn, 19.0, w=0.8, d=0.6)
    parts = [mat(bevel(u, 0.4, 1), M['nav'])]
    st = cprism('ust', cp([(700, 205), (1095, 205), (1095, 255), (700, 255)], 4), 21.5, 8.0)
    parts.append(mat(bevel(st, 0.3, 1), M['nav']))
    parts.append(drail(870, 1100, 190, 9.0, M['blk'], pitch_px=18, h=4.0))
    for sgn in (1, -1):
        parts.append(mat(gbox('dc', X(1035), X(910), *yy(sgn, 15.0, 16.5), Z(292), Z(265)), M['blk']))
        parts.append(mat(cyl('fa', P(975, 290), 7.0, *yy(sgn, 15.5, 24.0), 'Y', 14), M['gold']))
    parts.append(mat(gbox('ch', X(830), X(760), -10.0, 10.0, Z(206), Z(195)), M['nav']))
    parts.append(mat(gbox('ep', X(1125), X(1095), -22.0, 22.0, Z(320), Z(200)), M['gold']))
    return join('Upper', parts)
def build_lower():
    l = cprism('Lower', cp([(700, 298), (1100, 298), (1100, 360), (990, 380), (960, 410), (870, 410), (700, 405)], 6), 18.0, 10.0)
    for sgn in (1, -1):
        dseams(l, [[(890, 300), (890, 405)]], sgn, 18.0, w=0.8, d=0.6)
    lb = cprism('lb', cp([(705, 305), (1095, 305), (1095, 352), (705, 352)], 6), 20.5, 8.0)
    parts = [mat(bevel(l, 0.4, 1), M['nav']), mat(bevel(lb, 0.3, 1), M['nav'])]
    lip = cprism('lip', cp([(685, 380), (915, 395), (915, 412), (690, 420)], 4), 21.0, 3.0)
    parts.append(mat(bevel(lip, 0.3, 1), M['gold']))
    for sgn in (1, -1):
        parts.append(flat([(745, 345), (775, 325), (805, 345), (795, 352), (775, 337), (755, 352)], sgn, 18.0, 0.6, M['gold']))
        parts += dstamp(['AURORA ARMS', 'MODEL JK-15 // CAL 5.56', 'SER 26-JKR-0451'], 775, 368, sgn, 18.0, 70.0, M['gold'])
        parts.append(dlever([(990, 338), (1012, 330), (1020, 340), (998, 348)], sgn, 18.0, M['blk']))
        parts.append(mat(cyl('mr', P(855, 335), 6.0, *yy(sgn, 17.5, 21.0), 'Y', 12), M['blk']))
        parts.append(dlever([(905, 280), (918, 278), (918, 318), (905, 320)], sgn, 18.0, M['blk']))
        parts += dscrews([(720, 312), (1080, 312), (945, 345)], sgn, 18.0, 2.0, M['gold'], 0.7)
    gd = cprism('gd', cp([(870, 395), (985, 380), (985, 412), (872, 412)], 3), 6.0, 1.6)
    parts.append(mat(bevel(gd, 0.2, 1), M['gold']))
    return join('Lower', parts)
def build_grip():
    g = cprism('Grip', cp([(985, 330), (1060, 330), (1110, 510), (1075, 540), (1025, 530)], 8), 14.0, 8.0)
    parts = [mat(bevel(g, 0.4, 1), M['carb'])]
    for sgn in (1, -1): parts.append(dknurl(1010, 1085, 360, 510, sgn, 14.0, 12, M['carb'], vertical=False))
    return join('Grip', parts)
def build_magazine():
    m = cprism('Magazine', cp([(705, 395), (885, 400), (880, 590), (712, 590)], 6), 13.0, 7.0)
    parts = [mat(bevel(m, 0.3, 1), M['smk'])]
    for sgn in (1, -1):
        for x in (740, 775, 810, 845): parts.append(mat(gbox('rb', X(x + 6), X(x), *yy(sgn, 12.8, 14.6), Z(585), Z(425)), M['smk']))
    bp = cprism('bp', cp([(705, 585), (885, 585), (880, 615), (710, 615)], 4), 15.5, 3.0)
    parts.append(mat(bevel(bp, 0.3, 1), M['nav']))
    return join('Magazine', parts)
def build_stock():
    parts = [mat(plathe('tube', [(X(1110), 0), (X(1110), 19.0), (X(1170), 19.0), (X(1170), 0)], 12, Z(245)), M['blk'])]
    parts.append(mat(plathe('cn', [(X(1118), 0), (X(1118), 22.0), (X(1132), 22.0), (X(1132), 0)], 8, Z(245)), M['blk']))
    s = cprism('Stock', cp([(1150, 215), (1320, 210), (1350, 225), (1345, 410), (1320, 420), (1300, 330), (1190, 330), (1160, 300)], 8), 18.0, 11.0)
    through(s, rrect(1215, 330, 1300, 395, 18), ch=0.5, hw=40)
    for sgn in (1, -1): pocket(s, rrect(1180, 230, 1300, 280, 10), 18.0, depth=3.0, sides=(sgn,), ch=0.4)
    parts.append(mat(bevel(s, 0.4, 1), M['nav']))
    for sgn in (1, -1):
        parts.append(plate([(1190, 292), (1330, 290), (1330, 308), (1190, 310)], 1.0, 0.4, 'gold', sgn * 18.0))
        for x in (1210, 1250, 1290): parts.append(mat(gbox('h', X(x + 14), X(x), *yy(sgn, 18.5, 19.5), Z(304), Z(296)), M['blk']))
        parts += dscrews([(1190, 300), (1325, 230)], sgn, 18.0, 2.2, M['gold'], 0.7)
    parts.append(plate([(1335, 222), (1352, 225), (1347, 410), (1330, 415)], 19.0, 3.0, 'blk'))
    return join('Stock', parts)
def build_optic():
    parts = []
    for (x0, x1) in ((875, 960), (990, 1060)):
        b = cprism('ob', cp([(x0, 160), (x1, 160), (x1, 190), (x0, 190)], 4), 12.0, 3.0)
        parts.append(mat(bevel(b, 0.3, 1), M['nav']))
    for (cx, r) in ((935, 18.0), (1045, 13.0)):
        rg = plathe('ring', [(0, r - 4), (0, r), (8, r), (8, r - 4)], 20, 0.0)
        for v in rg.data.vertices: v.co.x, v.co.y, v.co.z = X(cx) + v.co.y * 0 + v.co.x * 0 + (v.co.x - 0) * 0 + 0, v.co.y, v.co.z
        parts.append(mat(plathe('rg', [(X(cx + 6), r - 4), (X(cx + 6), r), (X(cx - 6), r), (X(cx - 6), r - 4)], 20, Z(135)), M['gold']))
        parts.append(mat(gbox('rp', X(cx + 5), X(cx - 5), -4.0, 4.0, Z(162), Z(135) - r + 2), M['nav']))
        bpy.data.objects.remove(rg)
    GLOW.append(mat(gbox('glass', X(915), X(878), -0.8, 0.8, Z(165), Z(108)), M['cyan']))
    parts.append(mat(gbox('gp', X(900), X(892), -3.0, 3.0, Z(161), Z(150)), M['nav']))
    return join('Optic', parts)
TRG = [(935, 345), (948, 345), (952, 392), (938, 392)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Handguard'] = build_handguard(); O['Upper'] = build_upper(); O['Lower'] = build_lower()
    O['Grip'] = build_grip(); O['Magazine'] = build_magazine(); O['Stock'] = build_stock(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Lower' for n in O if n != 'Lower'}
    return finish(O, 'Rifle', par, {'Trigger': P3(940, 345), 'Magazine': P3(795, 400)})

run(build_all, 'jkg')
