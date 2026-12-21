# VALKYRIE-32 - "Valkyr Foundry" over-under revolver hand cannon (violet chrome, steel, cyan lights, brass, carbon grip).
# Close side photo, near level. Part analysis (vk3_grid):
#  front: steel end block 20-120 (py 105-440) with the upper bore ring (centre py 240) and lower tube muzzle with cyan glow.
#  upper: violet barrel housing 100-880 (py 95-340) with a steel top strip 100-500 carrying cyan light slots,
#    side accessory rail block 140-360 (py 220-300) with brass screws and cyan lights, engraved "VALKYR FOUNDRY" + serial.
#  lower: violet under-tube 110-665 (r 70 px, centre py 375) with steel collars, cyan glow window, toothed under-rail 180-580,
#    lanyard loop 120-170.
#  cylinder: revolver cylinder 840-1120 (centre py 250) with a window showing brass/cyan rounds, steel cradle.
#  rear: steel/violet rear block 1090-1280 with a shield emblem, hammer, rear sight 940-1060.
#  lower frame: violet frame 840-1100 with trigger guard, gold trigger, serial text; angled grip 1080-1350 with a carbon
#    panel and gold base plate.
# 1330 px ~ 345 mm -> 0.26 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'vk3', 'assets_leg_vk3', 'vk3.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 20, 240, 0.26
C0 = (-0.17, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 0.4, C0[1] + dy * 0.4, C0[2] + dz * 0.4)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrel', 'Cylinder', 'Rear'], 'lower': ['Frame', 'Trigger', 'Under'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'weave.py'), encoding='utf8').read())

def materials():
    base_materials()
    M['vio'] = wornH('vk3_vio', '#2a2a6a', '#22225a', metal=1.0, rough=0.18, wear='#9a9ad8', edge=0.5, scratch=0.3, seed=12701)
    M['stl'] = wornH('vk3_stl', '#9a9ca2', '#8a8c92', metal=1.0, rough=0.28, wear='#e0e2e8', edge=0.6, scratch=0.5, seed=12702)
    M['brs'] = wornH('vk3_brs', '#c8a060', '#a88040', metal=1.0, rough=0.22, wear='#f0d8a0', edge=0.5, seed=12703)
    M['carb'] = wornH('vk3_carb', '#3a3a3e', '#2a2a2e', metal=0.4, rough=0.35, wear='#8a8a90', edge=0.4, pits=0.6, seed=12704)
    add_weave(M['carb'], 1.6, '#8a8a96', 0.6)
    M['dk'] = wornH('vk3_dk', '#16161a', '#101014', metal=0.5, rough=0.45, wear='#45454e', edge=0.4, seed=12705)
    energy('cyan', '#30e8f0', 2.6)

GLOW = []
def PL(pts, sgn, d, m, t=0.6, ch=0.25): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.1, 1), m)
def CUT(ob, pts, h=40): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.25, n=3): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def ring(a, b, r, zc, m, seg=28): return mat(bevel(plathe('rg', [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], seg, Z(zc)), 0.25, 1), m)

def build_barrel():
    st = ostep(100, 120, 100, 335, 14.0, 4, 3, 16.0, 95, 340) + ostep(120, 370, 95, 340, 16.0, 5, 3, 16.0, 96, 340) + ostep(370, 382, 96, 340, 16.0, 5, 3, 16.5, 100, 344) + ostep(382, 500, 100, 344, 16.5, 5, 3, 16.5, 98, 344) + ostep(500, 515, 98, 344, 17.5, 5, 3, 17.5, 98, 344) + ostep(515, 600, 98, 344, 17.5, 5, 3, 17.5, 94, 344) + ostep(600, 612, 94, 344, 17.5, 5, 3, 17.0, 90, 352) + ostep(612, 860, 90, 352, 17.0, 5, 3, 17.0, 86, 352)
    b = oloft('Barrel', st, crown=0.62, sh=0.5)
    pocket(b, rrect(560, 190, 840, 280, 6), 17.5, depth=2.2, sides=(1, -1), ch=0.3)
    parts = [mat(b, M['vio'])]
    # front end block
    fb = oloft('fb', ostep(20, 40, 125, 420, 14.0, 4, 3, 17.0, 105, 440) + ostep(40, 120, 105, 440, 17.0, 5, 4, 17.0, 105, 440), crown=0.7)
    cut(fb, plathe('fbo', [(X(10), 0), (X(10), 8.0), (X(60), 8.0), (X(60), 0)], 24, Z(240)))
    parts.append(mat(fb, M['stl']))
    parts.append(ring(10, 22, 11.0, 240, M['stl']))
    parts.append(mat(plathe('fbd', [(X(55), 0), (X(55), 8.1), (X(60), 8.1), (X(60), 0)], 24, Z(240)), M['dk']))
    # top strip with cyan slots
    ts = oloft('ts', ostep(100, 500, 92, 165, 14.0, 4, 2), crown=0.75)
    parts.append(mat(ts, M['stl']))
    for sgn in (1, -1):
        for (a, b2, y) in ((170, 290, 125), (300, 500, 117), (120, 235, 150), (275, 380, 142), (415, 500, 133)):
            through(ts, rrect(a, y - 5, b2, y + 5, 4), ch=0.2, hw=30) if sgn == 1 else None
            GLOW.append(mat(gbox('cs', X(b2), X(a), *yy(sgn, 13.0, 14.4), Z(y + 3), Z(y - 3)), M['cyan']))
        # side rail block
        parts.append(PL([(140, 222), (360, 222), (360, 300), (140, 300)], sgn, 16.0, M['stl'], 2.4, 0.8))
        for x in range(200, 350, 26): parts.append(mat(bevel(gbox('rt', X(x + 14), X(x), *yy(sgn, 17.5, 19.4), Z(298), Z(224)), 0.2, 1), M['stl']))
        for x in (180, 525): parts.append(mat(bevel(cyl('bs', P(x, 245), 4.5, *yy(sgn, 15.0, 19.6), 'Y', 16), 0.25, 1), M['brs']))
        for x in (380, 495, 755): parts.append(mat(bevel(cyl('bs2', P(x, 300), 2.2, *yy(sgn, 15.0, 18.0), 'Y', 12), 0.2, 1), M['brs']))
        for (a, b2) in ((210, 232), (260, 282), (305, 330)): GLOW.append(mat(gbox('rl', X(b2), X(a), *yy(sgn, 18.5, 19.6), Z(270), Z(262)), M['cyan']))
        parts.append(PL([(345, 195), (500, 195), (500, 225), (345, 225)], sgn, 16.0, M['vio'], 2.4, 0.6))
        parts.append(PL([(505, 200), (560, 200), (560, 270), (505, 270)], sgn, 17.5, M['stl'], 2.2, 0.6))
        parts += dstamp(['VALKYR'], 735, 225, sgn, 16.55, 36.0, M['brs'])
        parts += dstamp(['FOUNDRY'], 735, 245, sgn, 16.55, 30.0, M['brs'])
        parts += dstamp(['SERIAL V32 0088'], 815, 293, sgn, 17.2, 20.0, M['stl'])
        parts.append(PL([(815, 228), (852, 228), (852, 238), (815, 238)], sgn, 17.0, M['brs'], 0.6, 0.15))
    return join('Barrel', parts)

def build_under():
    ru = 70 * MMPX
    # stepped under-tube like the ref: lens head, steel sleeve (wider), violet body, stepped neck, fluted end cap
    u = plathe('Under', [(X(108), 0), (X(108), ru - 3), (X(115), ru), (X(262), ru), (X(268), ru - 2.5), (X(300), ru - 2.5), (X(306), ru + 1.8),
                         (X(380), ru + 1.8), (X(386), ru - 0.6), (X(515), ru - 0.6), (X(522), ru - 3.0), (X(548), ru - 3.0), (X(554), ru + 0.8),
                         (X(665), ru + 0.8), (X(665), 0)], 32, Z(375))
    for k in range(8):   # body grooves (axial) on the violet section
        a = 2 * math.pi * k / 8 + 0.2
        cut(u, gbox('gv', X(505), X(400), -1.6, 1.6, Z(375) + ru - 1.4, Z(375) + ru + 2.0)) if False else None
    for x in range(400, 505, 21):   # circumferential grip grooves
        cut(u, plathe('gr', [(X(x), ru - 1.6), (X(x), ru + 3), (X(x + 6), ru + 3), (X(x + 6), ru - 1.6)], 32, Z(375)))
    for k in range(10):  # end-cap flutes
        a = 2 * math.pi * k / 10
        fl = gbox('fl', X(650), X(570), -1.8, 1.8, -4.0, 4.0); fl.data.transform(__import__('mathutils').Matrix.Translation((0, 0, ru + 0.8)))
        fl.data.transform(__import__('mathutils').Matrix.Rotation(a, 4, 'X')); fl.data.transform(__import__('mathutils').Matrix.Translation((0, 0, Z(375))))
        cut(u, fl)
    parts = [mat(bevel(u, 0.3, 1), M['vio'])]
    parts.append(mat(bevel(plathe('slv', [(X(306), ru + 1.0), (X(306), ru + 2.2), (X(380), ru + 2.2), (X(380), ru + 1.0)], 32, Z(375)), 0.3, 1), M['stl']))
    for (a, b2, dr) in ((268, 300, -1.0), (520, 552, -1.5), (655, 668, 2.2)): parts.append(ring(a, b2, ru + dr, 375, M['stl']))
    parts.append(ring(105, 120, ru + 0.6, 375, M['stl']))
    GLOW.append(mat(plathe('mg', [(X(102), 0), (X(102), ru - 4), (X(108), ru - 4), (X(108), 0)], 28, Z(375)), M['cyan']))
    parts.append(mat(plathe('md', [(X(100), 0), (X(100), ru - 8), (X(103), ru - 8), (X(103), 0)], 24, Z(375)), M['dk']))
    for sgn in (1, -1):
        GLOW.append(mat(gbox('uw', X(385), X(350), *yy(sgn, ru - 2.0, ru + 0.4), Z(392), Z(378)), M['cyan']))
    ur = oloft('ur', ostep(170, 585, 415, 440, 9.0, 2, 2), crown=0.8)
    for x in range(185, 580, 34): cut(ur, gbox('ut', X(x + 16), X(x), -12.0, 12.0, Z(462), Z(438)))
    parts.append(mat(ur, M['stl']))
    for x in range(185, 580, 34): parts.append(mat(bevel(gbox('utt', X(x + 32), X(x + 16), -8.0, 8.0, Z(458), Z(438)), 0.25, 1), M['stl']))
    # lanyard
    parts.append(mat(bevel(gbox('ly', X(170), X(120), -5.0, 5.0, Z(470), Z(440)), 0.3, 1), M['stl']))
    lp = [Vector((X(145) + 7 * math.sin(t * 0.5), 0.0, Z(520) - 7 * math.cos(t * 0.5) - 5)) for t in range(14)]
    parts.append(mat(tube_path('lp', [Vector((X(145), 0.0, Z(470)))] + lp, 1.2, M['dk'], 6), M['dk']))
    return join('Under', parts)

def build_cylinder():
    rc = 28.0
    c = plathe('Cylinder', [(X(845), 0), (X(845), rc - 3), (X(855), rc), (X(1105), rc), (X(1115), rc - 3), (X(1115), 0)], 36, Z(250))
    for k in range(6):
        a = 2 * math.pi * k / 6
        fl = gbox('fl', X(1092), X(1008), -3.2, 3.2, Z(250) + rc - 2.6, Z(250) + rc + 4.0)
        from mathutils import Matrix as _Mx
        fl.data.transform(_Mx.Translation((0, 0, Z(250))) @ _Mx.Rotation(a + math.pi / 6, 4, 'X') @ _Mx.Translation((0, 0, -Z(250))))
        cut(c, fl)
    through(c, rrect(880, 165, 1000, 330, 10), ch=0.4, hw=40)
    parts = [mat(bevel(c, 0.3, 1), M['vio'])]
    parts.append(mat(plathe('cc', [(X(850), 0), (X(850), rc - 8), (X(1110), rc - 8), (X(1110), 0)], 24, Z(250)), M['dk']))
    for zz in (185, 270):
        for sgn in (1, -1):
            o = plathe('rd', [(X(895), 0), (X(895), 5.0), (X(990), 5.0), (X(990), 0)], 16, Z(zz))
            o.data.transform(__import__('mathutils').Matrix.Translation((0, sgn * 14.0, 0)))
            parts.append(mat(o, M['brs']))
            g = plathe('rg', [(X(935), 0), (X(935), 5.3), (X(960), 5.3), (X(960), 0)], 16, Z(zz))
            g.data.transform(__import__('mathutils').Matrix.Translation((0, sgn * 14.0, 0)))
            GLOW.append(mat(g, M['cyan']))
    for x in (845, 1100): parts.append(ring(x, x + 12, rc + 1.2, 250, M['stl'], 36))
    # cradle
    for sgn in (1, -1):
        parts.append(PL([(830, 120), (870, 120), (870, 350), (830, 350)], sgn, 18.5, M['stl'], 2.0, 0.6))
    return join('Cylinder', parts)

def build_rear():
    st = ostep(1090, 1105, 110, 300, 17.0, 5, 4, 19.0, 100, 305) + ostep(1105, 1250, 100, 305, 19.0, 6, 5, 18.0, 160, 300) + ostep(1250, 1282, 170, 295, 16.0, 5, 4, 12.0, 185, 280)
    r = oloft('Rear', st, crown=0.65, sh=0.5)
    parts = [mat(r, M['stl'])]
    for sgn in (1, -1):
        parts.append(PL([(1130, 190), (1240, 190), (1240, 285), (1130, 285)], sgn, 18.3, M['vio'], 2.0, 0.5))
        parts.append(PL([(1165, 210), (1205, 210), (1200, 245), (1185, 270), (1170, 245)], sgn, 20.1, M['stl'], 1.0, 0.2))
        parts.append(wire([(1175, 218), (1185, 262), (1195, 218)], sgn, 19.9, M['vio'], 0.3))
        parts.append(mat(bevel(cyl('rs', P(1218, 262), 2.4, *yy(sgn, 17.0, 19.8), 'Y', 12), 0.2, 1), M['brs']))
        parts.append(PL([(1140, 250), (1160, 250), (1160, 270), (1140, 270)], sgn, 19.0, M['dk'], 0.8, 0.2))
    hm = cprism('hm', cp([(1100, 120), (1130, 100), (1200, 150), (1210, 170), (1170, 175)], 4), 7.0, 2.0)
    parts.append(mat(bevel(hm, 0.3, 1), M['dk']))
    rs = oloft('rsg', ostep(940, 1060, 60, 92, 9.0, 3, 1), crown=0.8)
    parts.append(mat(rs, M['stl']))
    parts.append(mat(bevel(cyl('rsp', P(1045, 72), 3.0, -10.0, 10.0, 'Y', 12), 0.3, 1), M['brs']))
    parts.append(mat(oloft('rsb', ostep(880, 1090, 88, 100, 15.0, 3, 1), crown=0.8), M['stl']))
    return join('Rear', parts)

def build_frame():
    f = cprism('Frame', cp([(830, 335), (1105, 335), (1105, 380), (1080, 400), (1070, 500), (1000, 520), (950, 520), (890, 495), (850, 470), (840, 400)], 10), 15.0, 4.0)
    through(f, [(925, 405), (1060, 405), (1055, 485), (1000, 495), (960, 495), (925, 470)], ch=0.5, hw=30)
    parts = [mat(bevel(f, 0.4, 1), M['vio'])]
    st = oloft('fst', ostep(820, 1105, 338, 400, 17.0, 5, 4, 17.0, 335, 395), crown=0.7)
    parts.append(mat(st, M['stl']))
    for sgn in (1, -1):
        parts += dstamp(['SERIAL V32 0088', 'SECTOR 5098668'], 985, 382, sgn, 17.1, 24.0, M['dk'])
        for (x, y) in ((922, 395), (850, 360)): parts.append(mat(bevel(cyl('fsc', P(x, y), 2.4, *yy(sgn, 13.0, 17.6), 'Y', 12), 0.2, 1), M['brs']))
        parts.append(PL([(1105, 322), (1150, 322), (1150, 338), (1105, 338)], sgn, 16.0, M['brs'], 1.8, 0.4))
    return join('Frame', parts)

GRIP = [(1085, 290), (1245, 285), (1282, 298), (1296, 322), (1290, 350), (1342, 590), (1350, 650), (1330, 705), (1300, 715), (1210, 718), (1180, 690), (1140, 500), (1105, 420), (1080, 380)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 12), 15.0, 5.0)
    parts = [mat(bevel(g, 0.4, 1), M['vio'])]
    for sgn in (1, -1):
        parts.append(PL([(1180, 470), (1272, 460), (1320, 640), (1310, 680), (1225, 685)], sgn, 15.0, M['carb'], 2.0, 0.5))
        for y in range(478, 680, 10): parts.append(wire([(1185 + (y - 470) * 0.21, y), (1275 + (y - 460) * 0.2, y - 2)], sgn, 17.0, M['dk'], 0.25))
        parts.append(PL([(1250, 672), (1310, 665), (1312, 690), (1252, 697)], sgn, 15.0, M['brs'], 0.8, 0.25))
    for y in range(480, 600, 16):
        xf = 1105 + (y - 420) * 0.42
        for sg in (1, -1): cut(g, gbox('fgv', X(xf + 26), X(xf - 6), sg * 12.5, sg * 30.0, Z(y + 4), Z(y)))
    return join('Grip', parts)
TRG = [(1005, 390), (1040, 390), (1050, 430), (1040, 470), (1020, 490), (1002, 488), (1025, 455), (1025, 425)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Under'] = build_under(); O['Cylinder'] = build_cylinder(); O['Rear'] = build_rear()
    O['Frame'] = build_frame(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.0, 0.5), 0.15, 1), M['brs'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(1010, 400), 'Cylinder': P3(980, 250)})

run(build_all, 'vk3')
