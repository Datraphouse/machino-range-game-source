# PREMUIM HAMMER - "Aetherine Foundry Solaris-67 Prime" champagne-pearl long hand cannon: long engraved pearl barrel shroud that sweeps
# up into a ridge rail, scrollwork filigree along every edge, phoenix-gear emblem, open side window showing a copper twist coil with
# violet glow, angular copper cylinder with violet pip lights, rear frame with recoil shield, hammer spur, open spur trigger and a
# front cocking lever, flared carbon-fibre grip with pearl border.
# Part research (revolver / hand cannon): barrel + under-lug, top strap/rib over the cylinder window, cylinder on a crane, recoil
# shield and hammer at the rear, trigger with spur guard, grip frame with panels; energy version swaps the bore for a twist coil.
# Every part touches its neighbour (conn_check = 0).
# Ref: Legendary Grade/Premuim Hammer.jpg (faces left, side view). 1320 px ~ 520 mm -> 0.4 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'phm', 'assets_leg_phm', 'phm.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 20, 330, 0.4
C0 = (-0.26, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 0.55, C0[1] + dy * 0.55, C0[2] + dz * 0.55)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.45, 0.48), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.42), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Shroud', 'Lower', 'Coil'], 'lower': ['Frame', 'Cylinder', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['prl'] = wornH('phm_prl', '#e4d4c8', '#d8c8bc', metal=0.9, rough=0.18, wear='#fff4ec', edge=0.5, patch=0.4, scratch=0.3, seed=11301)
    M['cop'] = wornH('phm_cop', '#b07a68', '#a06a5a', metal=1.0, rough=0.22, wear='#f0c0a8', edge=0.5, seed=11302)
    M['carb'] = wornH('phm_carb', '#1c1c22', '#26262c', metal=0.3, rough=0.45, wear='#505058', edge=0.4, seed=11303)
    M['dk'] = wornH('phm_dk', '#2a2224', '#201a1c', metal=0.7, rough=0.4, wear='#605054', edge=0.6, seed=11304)
    energy('vglow', '#b060ff', 2.4)

GLOW = []
def scroll(pts, sgn, y, m, r=0.6): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def build_shroud():
    st = ostep(30, 60, 430, 455, 9.0, 4, 3, 12.0, 410, 458) + ostep(60, 200, 410, 458, 12.0, 5, 3, 14.5, 322, 412)
    st += ostep(200, 500, 322, 412, 14.5, 7, 4, 17.0, 264, 408) + ostep(500, 512, 264, 408, 17.0, 7, 4, 19.0, 258, 408)
    st += ostep(512, 700, 258, 408, 19.0, 9, 5, 20.0, 206, 402) + ostep(700, 1000, 206, 402, 20.0, 10, 5, 20.0, 192, 390)
    st += ostep(1000, 1012, 192, 390, 20.0, 10, 5, 17.0, 196, 222) + ostep(1012, 1190, 196, 222, 17.0, 5, 3, 16.0, 175, 214)
    s = oloft('Shroud', st, crown=0.68, sh=0.62)
    for (x0, y0, x1, y1) in ((530, 345, 640, 400), (600, 320, 760, 398), (720, 305, 880, 380)): through(s, rrect(x0, y0, x1, y1, 12), ch=0.6, hw=40)
    cut(s, plathe('bore', [(X(10), 0), (X(10), 12.0), (X(80), 12.0), (X(80), 0)], 16, Z(432)))
    parts = [mat(s, M['prl'])]
    rib = oloft('rib', ostep(540, 1190, 250, 262, 7.0, 3, 1, 7.0, 168, 180), crown=0.7)
    parts.append(mat(rib, M['prl']))
    parts.append(mat(oloft('rr', ostep(1030, 1188, 160, 176, 9.0, 3, 1), crown=0.75), M['prl']))
    for sgn in (1, -1):
        # stepped engraved side plates (rear) and front cheek plate
        parts.append(PL([(860, 300), (1000, 250), (1000, 380), (900, 388)], sgn, 19.2, M['prl'], 1.4))
        parts.append(PL([(80, 430), (330, 360), (500, 330), (500, 400), (100, 445)], sgn, 15.2, M['prl'], 1.2))
        parts.append(PL([(600, 220), (990, 202), (990, 222), (610, 245)], sgn, 18.8, M['prl'], 1.0))
        for c in (((90, 432), (130, 405), (200, 395), (260, 420), (330, 400)), ((360, 385), (420, 380), (480, 360)),
                  ((600, 238), (700, 226), (850, 214), (980, 210)), ((870, 345), (920, 300), (970, 290), (995, 330)), ((900, 372), (950, 345), (990, 372))):
            parts.append(scroll(list(c), sgn, 20.3 if c[0][0] > 550 else 16.3, M['cop'] if False else M['prl'], 0.9))
        # phoenix-gear emblem: copper disc, teeth, inner ring
        parts.append(mat(bevel(cyl('gear', P(390, 372), 18.0, *yy(sgn, 14.0, 17.4), 'Y', 24), 0.6, 1), M['cop']))
        parts.append(mat(bevel(cyl('gin', P(390, 372), 12.5, *yy(sgn, 15.0, 18.2), 'Y', 24), 0.5, 1), M['prl']))
        parts.append(mat(cyl('gc', P(390, 372), 6.0, *yy(sgn, 15.5, 19.0), 'Y', 5), M['cop']))
        for k in range(12):
            a = k * math.pi / 6; parts.append(mat(gbox('gt', X(390 + 48 * math.cos(a) + 6), X(390 + 48 * math.cos(a) - 6), *yy(sgn, 13.5, 16.6), Z(372 + 48 * math.sin(a) + 6), Z(372 + 48 * math.sin(a) - 6)), M['cop']))
        parts.append(PL([(690, 268), (840, 262), (840, 298), (690, 302)], sgn, 16.0, M['prl'], 4.0, 1.0))
        parts += dstamp(['AETHERINE FOUNDRY'], 765, 284, sgn, 20.1, 90.0, M['dk'])
        parts += dstamp(['SOLARIS 67 PRIME'], 930, 262, sgn, 18.0, 48.0, M['dk'])
    return join('Shroud', parts)
def build_lower():
    st = ostep(20, 40, 450, 500, 11.0, 4, 4, 15.0, 446, 515) + ostep(40, 596, 446, 515, 15.0, 6, 6, 16.0, 410, 470)
    st += ostep(596, 604, 410, 470, 14.0, 4, 4, 14.0, 408, 470) + ostep(604, 1005, 408, 470, 16.5, 6, 6, 16.5, 392, 450)
    l = oloft('Lower', st, crown=0.85, sh=0.5)
    parts = [mat(l, M['prl'])]
    lug = cprism('lug', cp([(940, 440), (1000, 440), (995, 520), (955, 478)], 8), 13.0, 6.0)
    parts.append(mat(bevel(lug, 1.0, 1), M['prl']))
    for sgn in (1, -1):
        parts += dstamp(['LEGENDARY MASTERWORK'], 790, 412, sgn, 17.1, 95.0, M['dk'])
        parts.append(mat(bevel(cyl('pin', P(180, 485), 10.0, *yy(sgn, 12.0, 17.0), 'Y', 14), 0.8, 1), M['prl']))
        parts.append(mat(cyl('pinc', P(180, 485), 4.0, *yy(sgn, 13.0, 17.6), 'Y', 8), M['dk']))
        parts.append(PL([(620, 412), (980, 398), (980, 412), (620, 425)], sgn, 16.0, M['prl'], 1.0))
    return join('Lower', parts)
def build_coil():
    pts = [Vector((X(520 + t * 4), 9.0 * math.cos(t * 0.45), Z(360) + 9.0 * math.sin(t * 0.45))) for t in range(92)]
    parts = [mat(tube_path('Coil', pts, 4.0, M['cop'], 8), M['cop'])]
    parts.append(mat(plathe('core', [(X(515), 0), (X(515), 6.0), (X(890), 6.0), (X(890), 0)], 12, Z(360)), M['dk']))
    GLOW.append(mat(plathe('cg', [(X(530), 0), (X(530), 7.0), (X(870), 7.0), (X(870), 0)], 12, Z(372)), M['vglow']))
    return join('Coil', parts)
def build_cylinder():
    c = cprism('Cylinder', cp([(1030, 225), (1205, 225), (1205, 345), (1030, 345)], 28), 21.0, 10.0)
    for y in (250, 300):
        pocket(c, rrect(1045, y - 8, 1195, y + 8, 6), 21.0, depth=3.0, sides=(1, -1), ch=0.6)
    parts = [mat(bevel(c, 1.0, 1), M['cop'])]
    for sgn in (1, -1):
        for (x, y) in ((1080, 250), (1110, 250), (1140, 250), (1095, 300), (1125, 300), (1160, 275)):
            GLOW.append(mat(cyl('pip', P(x, y), 6.0, *yy(sgn, 17.0, 21.8), 'Y', 10), M['vglow']))
    parts.append(mat(plathe('ax', [(X(1020), 0), (X(1020), 8.0), (X(1215), 8.0), (X(1215), 0)], 12, Z(285)), M['dk']))
    return join('Cylinder', parts)
def build_frame():
    st = ostep(1000, 1012, 200, 400, 18.0, 8, 5, 20.0, 198, 400) + ostep(1012, 1210, 198, 400, 20.0, 9, 5, 19.0, 200, 395)
    st += ostep(1210, 1222, 200, 395, 21.0, 8, 5, 21.0, 205, 330) + ostep(1222, 1290, 215, 320, 16.0, 6, 4, 9.0, 262, 275)
    f = oloft('Frame', st, crown=0.7, sh=0.55)
    through(f, rrect(1030, 222, 1205, 348, 10), ch=0.3, hw=40)
    parts = [mat(f, M['prl'])]
    for sgn in (1, -1):
        parts.append(PL([(1025, 355), (1205, 355), (1205, 392), (1025, 392)], sgn, 20.0, M['prl'], 1.2))
        parts.append(scroll([(1040, 372), (1100, 365), (1160, 378), (1200, 368)], sgn, 21.4, M['prl'], 0.8))
        parts.append(scroll([(1225, 240), (1255, 262), (1285, 268)], sgn, 12.5, M['prl'], 0.8))
        parts += dscrews([(1015, 380), (1214, 300)], sgn, 20.0, 3.2, M['prl'], 0.6)
    sp = cprism('spur', cp([(1210, 205), (1235, 188), (1258, 196), (1248, 214), (1220, 216)], 4), 5.0, 2.0)
    parts.append(mat(bevel(sp, 0.4, 1), M['prl']))
    lv = cprism('lever', cp([(1040, 395), (1062, 395), (1068, 468), (1046, 470)], 4), 4.5, 1.8)
    parts.append(mat(bevel(lv, 0.4, 1), M['prl']))
    return join('Frame', parts)
GRIP = [(1170, 380), (1250, 380), (1330, 520), (1342, 600), (1300, 632), (1260, 622), (1240, 520), (1185, 440)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 14), 15.0, 9.0)
    parts = [mat(bevel(g, 1.2, 1), M['prl'])]
    for sgn in (1, -1):
        ip = cprism('gp', cp([(1200, 360), (1245, 360), (1320, 520), (1330, 590), (1300, 612), (1270, 605), (1250, 520), (1200, 430)], 8), 1.6, 0.6, sgn * 15.0)
        parts.append(mat(bevel(ip, 0.2, 1), M['carb']))
        parts.append(scroll([(1240, 380), (1290, 470), (1320, 560), (1300, 600)], sgn, 16.6, M['prl'], 0.8))
        parts += dscrews([(1305, 505)], sgn, 16.4, 3.0, M['prl'], 0.5)
    return join('Grip', parts)
TRG = [(1125, 398), (1170, 393), (1152, 470), (1128, 472), (1145, 425)]

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Lower'] = build_lower(); O['Coil'] = build_coil(); O['Cylinder'] = build_cylinder()
    O['Frame'] = build_frame(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['prl'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(1150, 396), 'Cylinder': P3(1117, 285)})

run(build_all, 'phm')
