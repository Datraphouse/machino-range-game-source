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
SHR = [(30, 440), (200, 320), (500, 262), (560, 250), (700, 200), (1190, 172), (1190, 212), (1030, 216), (1000, 385), (600, 402), (520, 410), (40, 470)]
def build_shroud():
    s = cprism('Shroud', cp(SHR, 8), 13.0, 9.0)
    through(s, cp([(525, 395), (560, 330), (650, 305), (880, 300), (860, 345), (800, 380), (600, 395)], 10), ch=0.6, hw=30)
    parts = [mat(bevel(s, 1.5, 1), M['prl'])]
    rib = cprism('rib', cp([(560, 248), (700, 198), (1190, 168), (1190, 185), (710, 215), (580, 262)], 3), 7.0, 3.0)
    parts.append(mat(bevel(rib, 0.5, 1), M['prl']))
    rr = cprism('rr', cp([(1030, 165), (1185, 160), (1190, 175), (1035, 180)], 2), 9.0, 2.0)
    parts.append(mat(bevel(rr, 0.4, 1), M['prl']))
    sb = sband('sb', cp(SHR, 8), 16.0, 11.0, 270, 330)
    parts.append(mat(bevel(sb, 1.5, 1), M['prl']))
    cut(parts[0], plathe('bore', [(X(10), 0), (X(10), 12.0), (X(80), 12.0), (X(80), 0)], 16, Z(410)))
    for sgn in (1, -1):
        for c in (((70, 440), (130, 400), (200, 390), (260, 420), (330, 400)), ((230, 345), (260, 330), (290, 335)), ((500, 290), (530, 320), (520, 380)),
                  ((590, 270), (700, 250), (850, 230), (1000, 215)), ((880, 340), (930, 300), (980, 290), (1010, 330)), ((900, 360), (960, 330), (990, 370))):
            parts.append(scroll(list(c), sgn, 16.6 if (c[0][1] <= 330 and c[0][0] > 450) else 13.6, M['prl']))
        gear = cprism('gear', cp([(350, 330), (430, 330), (430, 410), (350, 410)], 30), 1.4, 0.5, sgn * 13.0)
        parts.append(mat(bevel(gear, 0.2, 1), M['cop']))
        for k in range(10):
            a = k * math.pi / 5; parts.append(mat(gbox('gt', X(390 + 45 * math.cos(a) + 5), X(390 + 45 * math.cos(a) - 5), *yy(sgn, 12.6, 14.0), Z(370 + 45 * math.sin(a) + 5), Z(370 + 45 * math.sin(a) - 5)), M['cop']))
        parts += dstamp(['AETHERINE FOUNDRY'], 750, 296, sgn, 16.0, 90.0, M['dk'])
        parts += dstamp(['SOLARIS 67 PRIME'], 925, 262, sgn, 13.0, 48.0, M['dk'])
    return join('Shroud', parts)
LOW = [(20, 455), (520, 412), (1000, 392), (1010, 440), (985, 450), (995, 520), (955, 475), (600, 470), (100, 520), (25, 500)]
def build_lower():
    l = cprism('Lower', cp(LOW, 8), 12.0, 8.0)
    parts = [mat(bevel(l, 1.5, 1), M['prl'])]
    for sgn in (1, -1):
        parts += dstamp(['LEGENDARY MASTERWORK'], 790, 430, sgn, 12.0, 95.0, M['dk'])
        parts.append(mat(cyl('pin', P(180, 480), 9.0, *yy(sgn, 10.0, 13.5), 'Y', 14), M['prl']))
        parts.append(mat(gbox('seam', X(600), X(596), *yy(sgn, 11.0, 12.6), Z(468), Z(412)), M['dk']))
    return join('Lower', parts)
def build_coil():
    pts = [Vector((X(520 + t * 4), 9.0 * math.cos(t * 0.45), Z(360) + 9.0 * math.sin(t * 0.45))) for t in range(92)]
    parts = [mat(tube_path('Coil', pts, 4.0, M['cop'], 8), M['cop'])]
    parts.append(mat(plathe('core', [(X(515), 0), (X(515), 6.0), (X(890), 6.0), (X(890), 0)], 12, Z(360)), M['dk']))
    GLOW.append(mat(plathe('cg', [(X(530), 0), (X(530), 7.0), (X(870), 7.0), (X(870), 0)], 12, Z(372)), M['vglow']))
    return join('Coil', parts)
def build_cylinder():
    c = cprism('Cylinder', cp([(1030, 225), (1205, 225), (1205, 345), (1030, 345)], 18), 18.0, 12.0)
    parts = [mat(bevel(c, 1.0, 1), M['cop'])]
    for sgn in (1, -1):
        for (x, y) in ((1080, 245), (1105, 245), (1130, 245), (1095, 293), (1120, 293), (1045, 270)):
            GLOW.append(mat(cyl('pip', P(x, y), 5.0, *yy(sgn, 15.0, 18.8), 'Y', 10), M['vglow']))
        parts.append(mat(gbox('flt', X(1200), X(1035), *yy(sgn, 15.0, 18.4), Z(282), Z(276)), M['dk']))
    return join('Cylinder', parts)
FRM = [(1000, 205), (1215, 205), (1290, 268), (1225, 322), (1210, 395), (1000, 400)]
def build_frame():
    f = cprism('Frame', cp(FRM, 8), 12.0, 8.0)
    through(f, rrect(1030, 222, 1205, 348, 10), ch=0.3, hw=30)
    parts = [mat(bevel(f, 1.2, 1), M['prl'])]
    for sgn in (1, -1):
        parts.append(scroll([(1220, 240), (1260, 265), (1290, 268)], sgn, 12.6, M['prl']))
        parts.append(scroll([(1040, 370), (1120, 375), (1200, 368)], sgn, 12.6, M['prl']))
        parts += dscrews([(1015, 380), (1210, 300)], sgn, 12.0, 3.0, M['prl'], 0.5)
    sp = cprism('spur', cp([(1210, 205), (1235, 190), (1255, 200), (1245, 215), (1220, 215)], 3), 4.0, 1.2)
    parts.append(mat(bevel(sp, 0.3, 1), M['prl']))
    lv = cprism('lever', cp([(1040, 395), (1060, 395), (1065, 465), (1048, 468)], 2), 3.5, 1.0)
    parts.append(mat(bevel(lv, 0.3, 1), M['prl']))
    return join('Frame', parts)
GRIP = [(1170, 380), (1250, 380), (1330, 520), (1342, 600), (1300, 632), (1260, 622), (1240, 520), (1185, 440)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 13.0, 8.0)
    parts = [mat(bevel(g, 1.2, 1), M['prl'])]
    for sgn in (1, -1):
        ip = cprism('gp', cp([(1200, 360), (1245, 360), (1320, 520), (1330, 590), (1300, 612), (1270, 605), (1250, 520), (1200, 430)], 8), 1.6, 0.6, sgn * 13.0)
        parts.append(mat(bevel(ip, 0.2, 1), M['carb']))
        parts.append(scroll([(1240, 380), (1290, 470), (1320, 560), (1300, 600)], sgn, 14.8, M['prl'], 0.8))
        parts += dscrews([(1305, 505)], sgn, 14.6, 3.0, M['prl'], 0.5)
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
