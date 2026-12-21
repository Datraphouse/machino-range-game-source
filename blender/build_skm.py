# SKYMASTER - "Aetherborn rocket launcher / Foundry Aetherial" iridescent teal-violet launcher.
# Reference is shot slightly from below-front, so it was levelled first (rotated -5.3 deg -> refs/leg/skm_level.png) and all
# coordinates are traced off the levelled grid (skm_grid / skm_z1 / skm_z2).
# Part analysis:
#  muzzle: rose-copper flared bell (px 22-100) with an oval side port and inner lip.
#  tube: iridescent teal->violet tube 100-1360 on axis py 290 (r ~72 px); steel bands at 165-190, raised steel collars at
#    340-395, 485-520, 655-690; shield emblem + "FOUNDRY / AETHERIAL" stamp, thin filigree engravings.
#  side rail: ribbed steel slide plate 200-370 with two screws; long steel under-rail 195-640.
#  carry handle: steel posts at 510-560 and 800-840 with a dark padded bar 570-800.
#  optic: twin-lens scope tube 700-900 (blue lenses) with a cyan screen box 820-900; two cyan glowing arc rings at
#    905-925 and 945-975 wrapping the tube and running down into the receiver.
#  rear: violet rear tube 1000-1360 with a clipped top rail, steel bands, dark rear cap, under-bracket + lug.
#  receiver: dark receiver block 625-910 with a cyan bar, stamped spec plate, button display; trigger guard with a small
#    cyan display; carbon pistol grip in a steel frame; steel/carbon vertical foregrip with a dark cap.
# 1340 px ~ 1200 mm -> 0.9 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'skm', 'assets_leg_skm', 'skm.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 22, 290, 0.9
C0 = (-0.6, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.4, 0.0), C0), 'hero': (rel(1.3, 1.55, 0.55), C0),
         'q_front_hi': (rel(1.3, 1.1, 0.85), C0), 'q_rear_hi': (rel(-1.3, 1.1, 0.85), C0),
         'q_front_low': (rel(1.3, -1.2, -0.45), C0), 'q_rear_right': (rel(-1.3, -1.3, 0.45), C0),
         'front': (rel(2.4, 0.0, 0.0), C0), 'rear': (rel(-2.4, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.4), C0), 'under': (rel(0.0, 0.001, -2.4), C0)}
GROUPS = {'upper': ['Tube', 'Handle', 'Optic'], 'lower': ['Receiver', 'Trigger', 'Rear'], 'attach': ['Grips']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['teal'] = wornH('skm_teal', '#1a5a62', '#2a3a72', metal=1.0, rough=0.18, wear='#80c8d0', edge=0.5, patch=0.35, seed=12101)
    M['vio'] = wornH('skm_vio', '#3a2a62', '#4a3478', metal=1.0, rough=0.2, wear='#a890d8', edge=0.5, patch=0.3, seed=12102)
    M['stl'] = wornH('skm_stl', '#b4b8c0', '#a4a8b0', metal=1.0, rough=0.22, wear='#eef0f4', edge=0.6, scratch=0.5, seed=12103)
    M['cop'] = wornH('skm_cop', '#c08a6a', '#a87458', metal=1.0, rough=0.24, wear='#f0c8b0', edge=0.6, seed=12104)
    M['dk'] = wornH('skm_dk', '#16181e', '#101218', metal=0.6, rough=0.4, wear='#4a4e58', edge=0.5, seed=12105)
    M['carb'] = wornH('skm_carb', '#1c1e22', '#2a2c32', metal=0.3, rough=0.4, wear='#5a5e66', edge=0.4, seed=12106)
    M['lens'] = wornH('skm_lens', '#1a2a9a', '#2a3ab0', metal=0.4, rough=0.05, wear='#8090ff', edge=0.2, seed=12107)
    energy('cyan', '#30f4f0', 2.6)

GLOW = []
TR = 65.0
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, sgn, y, m, r=0.5, n=3): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def ring(n, a, b, r, m, z=290, segs=40): return mat(bevel(plathe(n, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(z)), 0.5, 1), m)
def surf_y(py, r=TR, z=290): dz = (z - py) * MMPX; return math.sqrt(max(r * r - dz * dz, 1.0))

def build_tube():
    t = plathe('Tube', [(X(100), 0), (X(100), TR), (X(1000), TR), (X(1000), 0)], 40, Z(290))
    parts = [mat(t, M['teal'])]
    parts.append(mat(plathe('tv', [(X(400), 0), (X(400), TR + 0.3), (X(485), TR + 0.3), (X(485), 0)], 40, Z(290)), M['vio']))
    # bell
    bl = plathe('bell', [(X(22), 55.0), (X(22), 76.0), (X(30), 78.0), (X(60), 72.0), (X(100), 68.0), (X(104), 55.0)], 40, Z(302))
    for sg in (1, -1): through(bl, rrect(80, 272, 112, 332, 14), ch=0.4, hw=90) if sg > 0 else None
    parts.append(mat(bevel(bl, 0.6, 1), M['cop']))
    parts.append(mat(plathe('bin', [(X(30), 0), (X(30), 56.0), (X(104), 56.0), (X(104), 0)], 32, Z(302)), M['dk']))
    parts.append(mat(plathe('blip', [(X(26), 0), (X(26), 30.0), (X(31), 30.0), (X(31), 0)], 24, Z(302)), M['cop']))
    # bands + collars
    parts.append(ring('b1', 165, 190, TR + 1.5, M['stl']))
    for a, b in ((340, 395), (485, 520), (655, 690)):
        parts.append(ring('col', a, b, TR + 4.0, M['stl']))
        parts.append(ring('colg', a + 6, b - 6, TR + 5.0, M['stl']))
    for sgn in (1, -1):
        # shield emblem + stamp
        parts.append(PL([(568, 250), (592, 240), (618, 250), (612, 285), (592, 302), (572, 285)], sgn, surf_y(270) - 0.4, M['stl'], 1.4, 0.4))
        parts.append(PL([(584, 258), (592, 252), (600, 258), (596, 285), (592, 292), (588, 285)], sgn, surf_y(270) + 0.8, M['teal'], 0.8, 0.2))
        parts += dstamp(['FOUNDRY'], 602, 322, sgn, surf_y(322) + 0.2, 70.0, M['stl'])
        parts += dstamp(['AETHERIAL'], 602, 337, sgn, surf_y(337) + 0.2, 55.0, M['stl'])
        # filigree swirls
        for cx, cy in ((440, 300), (470, 270), (640, 260), (650, 345), (430, 345)):
            pts = [(cx + 10 * math.cos(t * 0.7) * (1 - t / 13), cy + 10 * math.sin(t * 0.7) * (1 - t / 13)) for t in range(11)]
            parts.append(mat(tube_path('fg', [Vector((X(x), sgn * (surf_y(y) + 0.2), Z(y))) for x, y in pts], 0.45, M['stl'], 3), M['stl']))
        parts.append(mat(tube_path('fl', [Vector((X(x), sgn * (surf_y(300) + 0.2), Z(300))) for x in (410, 470)], 0.5, M['stl'], 3), M['stl']))
        # ribbed side slide + screws
        sl = cprism('sl', cp([(200, 296), (372, 296), (372, 330), (200, 330)], 4), 4.0, 1.0, sgn * (surf_y(313) + 1.5))
        parts.append(mat(bevel(sl, 0.3, 1), M['stl']))
        for x in range(240, 350, 14): parts.append(mat(bevel(gbox('rb', X(x + 7), X(x), *yy(sgn, surf_y(313) + 3.0, surf_y(313) + 6.0), Z(326), Z(300)), 0.3, 1), M['stl']))
        for x in (215, 358): parts.append(mat(bevel(cyl('ss', P(x, 313), 3.5, *yy(sgn, surf_y(313) + 3.0, surf_y(313) + 5.5), 'Y', 12), 0.3, 1), M['dk']))
        # cyan arc rings running down into the receiver
        for xa in (912, 958):
            pts = [Vector((X(xa + 6 * math.sin(a)), sgn * (TR + 3.0) * math.cos(a), Z(290) + (TR + 3.0) * math.sin(a))) for a in [k * 0.2 for k in range(9)]]
            pts = [Vector((X(xa), 0, Z(290) + TR + 3.0))] + [p for p in reversed(pts)] if False else pts
            pts += [Vector((X(xa - 12), sgn * (TR + 1.5), Z(350))), Vector((X(xa - 20), sgn * (TR - 8.0), Z(372)))]
            GLOW.append(mat(tube_path('arc', pts, 2.2, M['cyan'], 6), M['cyan']))
    for xa in (912, 958): parts.append(ring('arcr', xa - 6, xa + 8, TR + 2.0, M['dk']))
    # under rail
    ur = oloft('ur', ostep(195, 640, 362, 395, 12.0, 3, 2, 12.0, 365, 410), crown=0.8)
    for x in range(215, 620, 22): cut(ur, gbox('ut', X(x + 10), X(x), -20.0, 20.0, Z(412), Z(402)))
    parts.append(mat(ur, M['stl']))
    for x in (260, 420, 580): parts.append(mat(bevel(gbox('urp', X(x + 16), X(x), -14.0, 14.0, Z(366), Z(350)), 0.5, 1), M['stl']))
    return join('Tube', parts)

def build_handle():
    parts = []
    for a, b in ((510, 560), (800, 840)):
        p = oloft('Handle' if a == 510 else 'hp', ostep(a, b, 170, 228, 7.0, 2, 1), crown=0.8)
        CUT_pts = [(a + 8, 182), (b - 8, 182), (b - 8, 215), (a + 8, 215)]
        through(p, rrect(a + 12, 185, b - 12, 212, 6), ch=0.2, hw=20)
        parts.append(mat(p, M['stl']))
    bar = plathe('bar', [(X(560), 0), (X(560), 12.0), (X(805), 12.0), (X(805), 0)], 20, Z(178))
    parts.append(mat(bar, M['teal']))
    for x in range(580, 800, 24): parts.append(mat(plathe('bg', [(X(x), 0), (X(x), 12.8), (X(x + 3), 12.8), (X(x + 3), 0)], 20, Z(178)), M['dk']))
    return join('Handle', parts)

def build_optic():
    mt = cprism('Optic', cp([(715, 300), (790, 300), (790, 322), (715, 322)], 3), 7.0, 1.5, TR + 1.0)
    parts = [mat(bevel(mt, 0.4, 1), M['dk'])]
    sc = plathe('sc', [(X(700), 0), (X(700), 19.0), (X(735), 19.0), (X(740), 15.0), (X(800), 15.0), (X(800), 0)], 28, Z(310), TR + 12.0)
    parts.append(mat(bevel(sc, 0.4, 1), M['vio']))
    parts.append(mat(plathe('l1', [(X(697), 0), (X(697), 14.0), (X(702), 14.0), (X(702), 0)], 24, Z(310), TR + 12.0), M['lens']))
    parts.append(mat(plathe('l1r', [(X(700), 0), (X(700), 19.5), (X(708), 19.5), (X(708), 0)], 28, Z(310), TR + 12.0), M['cop']))
    sc2 = plathe('sc2', [(X(795), 0), (X(795), 13.0), (X(830), 13.0), (X(830), 0)], 24, Z(315), TR + 12.0)
    parts.append(mat(sc2, M['dk']))
    parts.append(mat(plathe('l2', [(X(792), 0), (X(792), 8.0), (X(796), 8.0), (X(796), 0)], 20, Z(315), TR + 12.0), M['lens']))
    for sgn in (1, -1):
        parts.append(mat(bevel(gbox('sbx', X(900), X(820), *yy(sgn, TR - 10.0, TR + 8.0), Z(320), Z(250)), 1.0, 1), M['dk']))
        GLOW.append(mat(gbox('scr', X(892), X(828), *yy(sgn, TR + 8.0, TR + 8.6), Z(312), Z(258)), M['cyan']))
        parts.append(mat(bevel(gbox('sbr', X(900), X(820), *yy(sgn, TR + 7.0, TR + 9.4), Z(256), Z(250)), 0.3, 1), M['stl']))
    parts.append(mat(bevel(gbox('smt', X(830), X(800), TR - 6.0, TR + 6.0, Z(330), Z(318)), 0.4, 1), M['dk']))
    return join('Optic', parts)

def build_receiver():
    st = ostep(625, 640, 360, 420, 24.0, 6, 5, 28.0, 355, 445) + ostep(640, 900, 355, 445, 28.0, 7, 6, 26.0, 355, 445) + ostep(900, 912, 355, 445, 22.0, 6, 5, 20.0, 360, 400)
    r = oloft('Receiver', st, crown=0.8, sh=0.55)
    parts = [mat(r, M['dk'])]
    tg = cprism('tg', cp([(700, 440), (830, 440), (830, 505), (700, 505)], 8), 10.0, 2.5)
    through(tg, rrect(745, 445, 815, 492, 8), ch=0.3, hw=20)
    parts.append(mat(bevel(tg, 0.5, 1), M['dk']))
    parts.append(mat(bevel(gbox('tgb', X(830), X(700), -11.0, 11.0, Z(508), Z(498)), 0.5, 1), M['stl']))
    for sgn in (1, -1):
        parts.append(PL([(690, 355), (800, 355), (800, 375), (690, 375)], sgn, 28.0, M['stl'], 1.0))
        GLOW.append(mat(gbox('cb', X(792), X(700), *yy(sgn, 28.6, 29.6), Z(372), Z(358)), M['cyan']))
        parts.append(PL([(756, 378), (888, 378), (888, 432), (756, 432)], sgn, 27.6, M['dk'], 1.0))
        parts += dstamp(['AETHERBORN LAUNCHER', 'MODEL SKY 7', 'SER 2CA0DE'], 822, 400, sgn, 28.3, 115.0, M['stl'])
        parts.append(PL([(718, 393), (756, 393), (756, 436), (718, 436)], sgn, 27.6, M['stl'], 1.2))
        for k in range(3): GLOW.append(mat(gbox('bt', X(752), X(722), *yy(sgn, 28.8, 29.6), Z(401 + k * 12), Z(397 + k * 12)), M['cyan']))
        GLOW.append(mat(gbox('td', X(735), X(712), *yy(sgn, 10.0, 10.8), Z(480), Z(455)), M['cyan']))
        for (x, y) in ((660, 400), (895, 375), (895, 430), (685, 440)): parts.append(mat(bevel(cyl('scr', P(x, y), 2.6, *yy(sgn, 21.0, 29.4 if x > 650 else 27.0), 'Y', 10), 0.3, 1), M['stl']))
    return join('Receiver', parts)

def build_rear():
    rt = plathe('Rear', [(X(990), 0), (X(990), TR - 6.0), (X(1340), TR - 6.0), (X(1340), 0)], 40, Z(280))
    parts = [mat(rt, M['vio'])]
    for a, b in ((990, 1012), (1150, 1172), (1295, 1318)): parts.append(ring('rb', a, b, TR - 3.0, M['stl'], 280))
    parts.append(mat(bevel(plathe('cap', [(X(1318), 0), (X(1318), TR - 10.0), (X(1360), TR - 12.0), (X(1362), 0)], 32, Z(282)), 0.6, 1), M['dk']))
    tr = oloft('trl', ostep(1000, 1320, 210, 224, 12.0, 3, 1), crown=0.8)
    parts.append(mat(tr, M['stl']))
    for x in (1050, 1150, 1240, 1270, 1290):
        parts.append(mat(bevel(gbox('clip', X(x + 10), X(x), -16.0, 16.0, Z(222), Z(205)), 0.4, 1), M['stl']))
    br = cprism('br', cp([(1120, 330), (1200, 330), (1190, 345), (1130, 345)], 3), 22.0, 3.0)
    parts.append(mat(bevel(br, 0.4, 1), M['stl']))
    lg = cprism('lg', cp([(1003, 335), (1035, 335), (1030, 390), (1010, 385)], 4), 6.0, 1.5)
    parts.append(mat(bevel(lg, 0.4, 1), M['dk']))
    for sgn in (1, -1):
        for cx in (1040, 1080, 1230, 1335):
            pts = [(cx + 8 * math.cos(t * 0.7) * (1 - t / 13), 275 + 8 * math.sin(t * 0.7) * (1 - t / 13)) for t in range(11)]
            parts.append(mat(tube_path('fg', [Vector((X(x), sgn * (surf_y(y, TR - 6.0, 280) + 0.2), Z(y))) for x, y in pts], 0.45, M['stl'], 3), M['stl']))
    return join('Rear', parts)

def build_grips():
    fg = oloft('Grips', ostep(505, 560, 400, 570, 14.0, 4, 3, 13.0, 400, 570), crown=0.85)
    for y in range(440, 560, 12): cut(fg, gbox('fr', X(507), X(497), -20.0, 20.0, Z(y + 6), Z(y)))
    parts = [mat(fg, M['stl'])]
    parts.append(mat(bevel(plathe('fc', [(X(512), 0), (X(512), 10.0), (X(552), 10.0), (X(552), 0)], 16, Z(582)), 0.5, 1), M['dk']) if False else mat(bevel(gbox('fc', X(552), X(512), -12.0, 12.0, Z(596), Z(566)), 1.0, 1), M['dk']))
    parts.append(mat(bevel(cyl('fs', P(560, 405), 4.0, -16.0, 16.0, 'Y', 12), 0.4, 1), M['stl']))
    g = cprism('pg', cp([(815, 445), (885, 445), (905, 560), (895, 600), (850, 600), (840, 560), (825, 500)], 10), 14.0, 5.0)
    parts.append(mat(bevel(g, 0.8, 1), M['stl']))
    for sgn in (1, -1):
        parts.append(PL([(520, 450), (550, 450), (550, 560), (520, 560)], sgn, 14.0, M['carb'], 1.2))
        parts.append(PL([(840, 480), (880, 478), (893, 580), (855, 585)], sgn, 13.6, M['carb'], 1.4, 0.5))
    return join('Grips', parts)
TRG = [(785, 445), (797, 445), (802, 475), (790, 485)]

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Handle'] = build_handle(); O['Optic'] = build_optic(); O['Receiver'] = build_receiver()
    O['Rear'] = build_rear(); O['Grips'] = build_grips()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(790, 445)})

run(build_all, 'skm')
