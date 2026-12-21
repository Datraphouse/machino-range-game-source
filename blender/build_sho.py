# SHINING ONE - "AURORA ARMS // VANGUARD-7" pearlescent rifle with gold trim and cyan crystal channels.
# Part analysis (sho_z1 / sho_z2):
#  muzzle: short steel muzzle stub 15-75 (py 320-360) with a ring collar, set into a gold-edged square nose cap 70-110.
#  front housing: sweeping pearl shroud - top rises from py 275 (x 115) to py 200 (x 700); bottom flat at py 475;
#    cyan crystal channels inset in two branching lines (upper 230-650, lower 330-690), gold pinstripe sweeping from the
#    nose bottom up to the receiver; carbon lower panel 265-690 with 9 vertical slot grooves.
#  receiver: pearl receiver 690-1100 with the gold charging rail on top (720-1060, slotted, with sight block at 995-1045),
#    dark ejection slot 540-800, gold vent grille 980-1075, gold-framed logo plate 780-935 ("AURORA ARMS // VANGUARD-7",
#    delta logo, screws, round bolt-release button), side charging slot 940-1010.
#  magazine: translucent steel magazine 760-885 with two gold bands, flared base.
#  lower: carbon lower behind the mag, silver trigger, raked carbon pistol grip with gold frame.
#  stock: pearl skeleton stock 1100-1340 with a stamped info plate, gold L-frame, carbon cheek pad, butt pad.
# 1320 px ~ 900 mm -> 0.68 mm/px; bore py 340.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'sho', 'assets_leg_sho', 'sho.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 20, 340, 0.68
C0 = (-0.45, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Front', 'Receiver', 'Rail'], 'lower': ['Lower', 'Trigger', 'Mag'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['prl'] = wornH('sho_prl', '#d8dcec', '#c8e0e8', metal=0.8, rough=0.16, wear='#ffffff', edge=0.4, patch=0.3, seed=12001)
    M['gld'] = wornH('sho_gld', '#c8a868', '#b8964e', metal=1.0, rough=0.2, wear='#f4e4b8', edge=0.5, seed=12002)
    M['carb'] = wornH('sho_carb', '#26282e', '#33363c', metal=0.3, rough=0.38, wear='#6a6e78', edge=0.4, seed=12003)
    M['stl'] = wornH('sho_stl', '#b0b4bc', '#a0a4ac', metal=1.0, rough=0.24, wear='#e8eaf0', edge=0.6, scratch=0.5, seed=12004)
    M['mag'] = wornH('sho_mag', '#c4c8cc', '#b4b8bc', metal=0.7, rough=0.3, wear='#f0f0f4', edge=0.5, scratch=0.4, seed=12005)
    M['dk'] = wornH('sho_dk', '#1a1c22', '#14161a', metal=0.5, rough=0.4, wear='#505460', edge=0.4, seed=12006)
    energy('cyan', '#70f0ff', 2.0)

GLOW = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=80): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.6, n=4): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)

def build_front():
    st = ostep(100, 115, 300, 470, 18.0, 8, 6, 22.0, 290, 475)
    for xa, xb, za, zb, wa, wb in ((115, 230, 268, 268, 22.0, 25.0), (230, 245, 250, 250, 27.0, 27.0), (245, 420, 250, 250, 27.0, 28.0),
                                   (420, 435, 228, 228, 30.0, 30.0), (435, 600, 228, 228, 30.0, 30.5), (600, 615, 208, 208, 32.0, 32.0), (615, 700, 208, 200, 32.0, 32.0)):
        st += ostep(xa, xb, za, 475, wa, 24, 22, wb, zb, 470 if xb < 700 else 445)
    f = oloft('Front', st, crown=0.6, sh=0.5)
    pocket(f, rrect(270, 350, 690, 478, 12), 30.0, depth=7.0, sides=(1, -1), ch=2.0)
    for x in range(130, 690, 42):
        for sg in (1, -1): cut(f, gbox('sgv', X(x + 4), X(x), sg * 26.0, sg * 40.0, Z(345), Z(300)))
    def topz(x):
        pts = [(115, 268), (230, 268), (231, 250), (420, 250), (421, 228), (600, 228), (601, 208), (700, 200)]
        for (xa, za), (xb, zb) in zip(pts, pts[1:]):
            if xa <= x <= xb: return za + (zb - za) * (x - xa) / (xb - xa)
        return pts[-1][1]
    for x in range(140, 690, 30): cut(f, gbox('tg', X(x + 5), X(x), -9.0, 9.0, Z(topz(x) + 4), Z(topz(x) - 3)))
    # crystal channels: carve shallow grooves then fill with glow
    parts = [mat(f, M['prl'])]
    up = [(230, 310), (300, 300), (340, 285), (420, 265), (470, 250), (500, 235), (640, 232), (690, 225)]
    lo = [(330, 335), (460, 330), (520, 322), (560, 315), (650, 318), (690, 312)]
    for sgn in (1, -1):
        for line in (up, lo):
            wz = [(x, y) for x, y in line]
            ys = [math.sqrt(max(30.5 ** 2 - (0.0) ** 2, 1)) for _ in wz]
            parts.append(wire(wz, sgn, 30.0, M['stl'], 2.8, 6))
            GLOW.append(mat(tube_path('gc', [Vector((X(x), sgn * 32.0, Z(y))) for x, y in wz], 1.9, M['cyan'], 6), M['cyan']))
        parts.append(wire([(140, 440), (200, 435), (240, 395), (300, 370), (500, 340), (700, 305)], sgn, 31.0, M['gld'], 1.4, 5))
        # carbon panel with slot grooves
        cpn = cprism('cpn', cp([(275, 355), (680, 345), (690, 420), (680, 470), (275, 478)], 10), 1.6, 0.4, sgn * 24.2)
        parts.append(mat(cpn, M['carb']))
        for x in range(300, 640, 38):
            parts.append(mat(bevel(gbox('sg', X(x + 12), X(x), *yy(sgn, 24.6, 27.4), Z(420), Z(370)), 0.8, 1), M['carb']))
        parts.append(mat(bevel(cyl('scr', P(145, 433), 2.5, *yy(sgn, 20.0, 26.5), 'Y', 10), 0.3, 1), M['stl']))
    for x in range(130, 690, 28):
        z = topz(x + 10)
        parts.append(mat(oloft('sp', ostep(x, x + 22, z - 2, z + 6, 12.0, 2, 1), crown=0.85), M['prl']))
    for i, x in enumerate(range(160, 680, 60)):
        z = topz(x + 20)
        parts.append(mat(oloft('tp', ostep(x, x + 40, z - 6, z + 3, 7.0 if i % 2 else 5.0, 2, 1), crown=0.85), M['gld'] if i % 2 else M['stl']))
    # nose cap + muzzle
    nc = oloft('nc', ostep(70, 102, 315, 445, 22.0, 6, 5), crown=0.8)
    parts.append(mat(nc, M['stl']))
    for sgn in (1, -1): parts.append(PL([(74, 330), (100, 330), (100, 440), (74, 440)], sgn, 22.0, M['gld'], 1.0))
    parts.append(mat(bevel(plathe('mz', [(X(15), 0), (X(15), 12.0), (X(70), 12.0), (X(70), 0)], 24, Z(340)), 0.6, 1), M['stl']))
    parts.append(mat(plathe('mzb', [(X(12), 0), (X(12), 6.0), (X(16), 6.0), (X(16), 0)], 16, Z(340)), M['dk']))
    for x in (28, 50): parts.append(mat(bevel(plathe('mr', [(X(x), 0), (X(x), 13.5), (X(x + 6), 13.5), (X(x + 6), 0)], 24, Z(340)), 0.3, 1), M['stl']))
    return join('Front', parts)

def build_receiver():
    st = ostep(690, 700, 205, 430, 30.0, 22, 16, 32.0, 200, 432) + ostep(700, 900, 200, 432, 32.0, 22, 16, 31.0, 210, 432) + ostep(900, 915, 205, 345, 29.0, 18, 12, 28.0, 205, 345) + ostep(915, 1100, 205, 345, 28.0, 18, 12, 27.0, 200, 340)
    r = oloft('Receiver', st, crown=0.6, sh=0.5)
    through(r, rrect(545, 236, 800, 250, 6), ch=0.4, hw=90) if False else None
    pocket(r, rrect(700, 234, 800, 250, 6), 32.0, depth=6.0, sides=(1, -1), ch=0.6)
    pocket(r, rrect(940, 325, 1010, 340, 6), 30.0, depth=5.0, sides=(1, -1), ch=0.5)
    parts = [mat(r, M['prl'])]
    for sg in (1, -1):
        lg = oloft('led', ostep(905, 1090, 196, 214, 5.0, 1.5, 1), crown=0.85); lg.location.y = sg * 16.0; parts.append(mat(lg, M['stl']))
    for x in list(range(705, 775, 22)) + list(range(1020, 1095, 22)):
        for sg in (1, -1): cut(r, gbox('rgv', X(x + 4), X(x), sg * 24.0, sg * 40.0, Z(420 if x < 900 else 335), Z(262)))
    for sgn in (1, -1):
        bd = cprism('lpb', cp([(778, 318), (935, 318), (935, 430), (790, 430), (778, 420)], 8), 1.4, 0.4, sgn * 31.6)
        parts.append(mat(bd, M['gld']))
        parts.append(PL([(786, 324), (928, 324), (928, 424), (786, 424)], sgn, 32.6, M['prl'], 1.0))
        parts += dstamp(['AURORA ARMS'], 845, 402, sgn, 33.2, 60.0, M['dk'])
        parts += dstamp(['VANGUARD 7'], 845, 416, sgn, 33.2, 50.0, M['dk'])
        for tri in ([(822, 385), (845, 340), (868, 385), (858, 385), (845, 360), (832, 385)],):
            parts.append(PL(tri, sgn, 33.2, M['dk'], 0.8, 0.2))
        parts.append(mat(bevel(cyl('bb', P(912, 410), 7.0, *yy(sgn, 32.0, 35.0), 'Y', 16), 0.6, 1), M['stl']))
        parts.append(mat(bevel(cyl('bs', P(912, 335), 3.0, *yy(sgn, 32.0, 34.4), 'Y', 10), 0.3, 1), M['stl']))
        parts.append(mat(bevel(cyl('fs', P(712, 385), 3.0, *yy(sgn, 31.0, 33.2), 'Y', 10), 0.3, 1), M['stl']))
        # gold vent grille with dots
        gv = cprism('gv', cp([(978, 240), (1078, 240), (1078, 252), (978, 252)], 5), 1.4, 0.4, sgn * 22.5)
        for x in range(984, 1074, 7): through(gv, rrect(x, 243, x + 4, 249, 2), ch=0.1, hw=50)
        parts.append(mat(gv, M['gld']))
        parts.append(wire([(705, 305), (900, 305)], sgn, 31.4, M['gld'], 1.2))
        parts.append(mat(bevel(gbox('chg', X(1010), X(990), *yy(sgn, 27.0, 34.0), Z(330), Z(320)), 0.6, 1), M['dk']))
    return join('Receiver', parts)

def build_rail():
    rl = oloft('Rail', ostep(705, 1065, 188, 232, 14.0, 4, 2, 13.0, 190, 232), crown=0.8)
    through(rl, rrect(735, 212, 1030, 222, 4), ch=0.3, hw=40)
    for x in range(760, 1000, 42): cut(rl, gbox('rn', X(x + 3), X(x), -20.0, 20.0, Z(205), Z(186)))
    parts = [mat(rl, M['gld'])]
    parts.append(mat(oloft('sb', ostep(995, 1045, 176, 192, 8.0, 2, 1), crown=0.8), M['gld']))
    parts.append(mat(bevel(cyl('ch', P(820, 228), 7.0, -16.0, 16.0, 'Y', 14), 0.5, 1), M['gld']))
    return join('Rail', parts)

def build_mag():
    m = oloft('Mag', ostep(765, 880, 430, 610, 18.0, 4, 3, 17.0, 430, 612), crown=0.85)
    for x in range(780, 870, 18): pocket(m, rrect(x, 455, x + 8, 590, 3), 18.0, depth=1.5, sides=(1, -1), ch=0.3)
    parts = [mat(m, M['mag'])]
    for y in (545, 572): parts.append(mat(bevel(gbox('mb', X(884), X(760), -19.5, 19.5, Z(y + 8), Z(y)), 0.5, 1), M['gld']))
    parts.append(mat(bevel(gbox('mbp', X(886), X(758), -20.0, 20.0, Z(618), Z(606)), 0.6, 1), M['stl']))
    return join('Mag', parts)

def build_lower():
    st = ostep(700, 760, 425, 470, 20.0, 6, 4, 22.0, 425, 470) + ostep(885, 1090, 335, 400, 24.0, 7, 5, 22.0, 335, 395)
    l = oloft('Lower', st, crown=0.8)
    parts = [mat(l, M['carb'])]
    mw = oloft('mw', ostep(755, 890, 425, 470, 21.0, 6, 4), crown=0.82)
    parts.append(mat(mw, M['prl']))
    g = cprism('grip', cp([(975, 395), (1040, 390), (1080, 480), (1105, 520), (1095, 535), (1050, 535), (1000, 450), (980, 420)], 10), 15.0, 5.0)
    parts.append(mat(bevel(g, 0.8, 1), M['carb']))
    for sgn in (1, -1):
        parts.append(wire([(1035, 395), (1050, 430), (1095, 510), (1100, 528)], sgn, 15.0, M['gld'], 1.6, 5))
        parts.append(wire([(985, 420), (1000, 450), (1045, 530)], sgn, 15.0, M['gld'], 1.4, 5))
    tg = cprism('tg', cp([(930, 395), (985, 395), (985, 440), (935, 440)], 6), 5.0, 1.5)
    through(tg, rrect(940, 395, 978, 432, 8), ch=0.3, hw=20)
    parts.append(mat(bevel(tg, 0.4, 1), M['prl']))
    return join('Lower', parts)

def build_stock():
    st = ostep(1095, 1110, 200, 340, 24.0, 16, 12, 26.0, 195, 345) + ostep(1110, 1220, 195, 345, 26.0, 16, 12, 24.0, 195, 342) + ostep(1220, 1290, 212, 342, 21.0, 14, 10, 19.0, 212, 340) + ostep(1290, 1340, 205, 440, 19.0, 12, 10, 17.0, 215, 442)
    s = oloft('Stock', st, crown=0.6, sh=0.5)
    parts = [mat(s, M['prl'])]
    for x in range(1225, 1290, 16):
        for sg in (1, -1): cut(s, gbox('sgv', X(x + 5), X(x), sg * 16.0, sg * 40.0, Z(335), Z(225)))
    lw = oloft('slow', ostep(1100, 1290, 330, 345, 22.0, 4, 3) + ostep(1250, 1300, 330, 440, 22.0, 6, 5), crown=0.8)
    parts.append(mat(lw, M['carb']))
    for sgn in (1, -1):
        parts.append(PL([(1115, 235), (1215, 235), (1218, 340), (1120, 340)], sgn, 26.0, M['prl'], 1.2, 0.5))
        parts += dstamp(['VANGUARD SERIES'], 1165, 272, sgn, 27.3, 50.0, M['dk'])
        parts.append(mat(bevel(gbox('pll', X(1195), X(1130), *yy(sgn, 26.5, 28.2), Z(278), Z(266)), 0.4, 1), M['dk']))
        for x in (1135, 1160, 1185): parts.append(mat(bevel(gbox('mk', X(x + 12), X(x), *yy(sgn, 26.5, 28.0), Z(298), Z(288)), 0.3, 1), M['dk']))
        parts.append(wire([(1215, 230), (1300, 215), (1330, 240), (1330, 440)], sgn, 18.8, M['gld'], 3.0, 6))
        parts.append(PL([(1295, 290), (1312, 290), (1312, 430), (1295, 430)], sgn, 17.8, M['stl'], 1.0))
    parts.append(mat(oloft('stp', ostep(1115, 1290, 190, 202, 10.0, 3, 1, 8.0, 198, 208), crown=0.85), M['gld']))
    for x in range(1125, 1280, 30): parts.append(mat(bevel(gbox('stn', X(x + 10), X(x), -3.0, 3.0, Z(198), Z(184)), 0.4, 1), M['prl']))
    for x in range(1105, 1160, 11): parts.append(mat(gbox('tv', X(x + 7), X(x), -12.0, 12.0, Z(200), Z(195)), M['dk']))
    parts.append(mat(bevel(gbox('bp', X(1345), X(1328), -19.0, 19.0, Z(445), Z(215)), 1.5, 1), M['dk']))
    return join('Stock', parts)
TRG = [(955, 380), (968, 380), (975, 410), (962, 432), (955, 428), (963, 408)]

def build_all():
    materials()
    O = {}
    O['Front'] = build_front(); O['Receiver'] = build_receiver(); O['Rail'] = build_rail(); O['Mag'] = build_mag()
    O['Lower'] = build_lower(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(960, 380), 'Mag': P3(820, 430)})

run(build_all, 'sho')
