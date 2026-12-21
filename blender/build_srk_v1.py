# SHOOTIN RAWKET - Mythic micro-rocket revolver rifle.  Refs: "Shootin Rawket ref.jpg" left profile (refs/myth/srk_gridA/B.png x3.2,
# U = (img_x - 35) * 3.2, V = (img_y - 245) * 3.2) + "Shootin Rawket ref 2.jpg" + user hero shot (S-shaped glowing EXHAUST PORTS on top).
#  prong muzzle brake 15-200 (V 180-250) with a micro-rocket nose inside; barrel 200-320; under-tube 20-390 (V 228-275)
#  front sight post 318-350 (V 85-180, red tip); handguard 380-940 (rail V 120-140, body to V 245) with 8 S exhaust ports 500-830;
#  lower vent housing 275-900 (V 245-345) with the vent array; revolver drum 1060-1200 (V 165-300) holding visible rockets;
#  receiver 940-1500 (V 130-300), rear sight 1200-1255; grip 1260-1360 -> V 440; trigger guard 1390-1500;
#  walnut cheek stock 1480-1900 (V 160-390); skeleton bar under it to the leather buttpad 1860-1950 (V 170-470).
# Moving parts: Mag (drum housing, swapped on reload) > SpinDrum (cylinder indexes on every shot), RecoilHammer, GlowPorts.
# 1935 U ~ 1005 mm -> 0.52 mm/U.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'srk', 'assets_leg_srk', 'srk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 190, 0.52
C0 = (-0.5, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 1.1, C0[1] + dy * 1.1, C0[2] + dz * 1.1)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrel', 'Fore', 'Receiver', 'RecoilHammer'], 'lower': ['Lower', 'Trigger', 'Mag', 'SpinDrum'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['gm'] = wornH('srk_gm', '#2c2d30', '#24252a', metal=1.0, rough=0.34, wear='#9a9ca4', edge=0.85, scratch=0.7, dirt=0.35, seed=14101)
    M['blk'] = wornH('srk_blk', '#18181b', '#121214', metal=0.75, rough=0.42, wear='#5c5e66', edge=0.7, scratch=0.5, seed=14102)
    M['stl'] = wornH('srk_stl', '#7c7e82', '#64666a', metal=1.0, rough=0.28, wear='#dcdee2', edge=0.6, scratch=0.8, seed=14103)
    M['brass'] = wornH('srk_brass', '#b08a3c', '#9a7430', metal=1.0, rough=0.24, wear='#f0d890', edge=0.6, dirt=0.3, seed=14104)
    M['cop'] = wornH('srk_cop', '#a85a30', '#8a4626', metal=1.0, rough=0.26, wear='#f0a070', edge=0.6, seed=14105)
    M['wal'] = wornH('srk_wal', '#5a2c18', '#43200f', metal=0.0, rough=0.42, wear='#9a5a34', edge=0.5, scratch=0.3, dirt=0.3, seed=14106)
    M['lea'] = wornH('srk_lea', '#3e2c20', '#30221a', metal=0.0, rough=0.7, wear='#6e5440', edge=0.6, dirt=0.4, seed=14107)
    M['red'] = wornH('srk_red', '#8a2418', '#6e1a12', metal=0.6, rough=0.35, wear='#d06050', edge=0.4, seed=14108)
    energy('fire', '#ff7a1c', 7.0)
    energy('fib', '#ff2a1a', 5.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['fib'] else GP if m == M['fire'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.4, m=None): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', 10), 0.3, 1), m or M['stl'])

def filigree(x0, x1, ymid, amp, y, seed, r=0.6):
    R = random.Random(seed); out = []; pts = []
    for i in range(15):
        x = x0 + (x1 - x0) * i / 14; pts.append((x, ymid + amp * math.sin(i * 1.3 + seed)))
    out.append(wire(pts, y, M['brass'], r))
    for i in range(1, 14, 2):
        x, py = pts[i]; s = R.choice((-1, 1)); c = []
        for k in range(6):
            a = k / 5 * 4.2; rr = 10 * (1 - k / 7); c.append((x + rr * math.cos(a) * 0.9, py + s * rr * math.sin(a)))
        out.append(wire(c, y, M['brass'], r * 0.75))
    return out

def rocket_mesh(x0, x1, zc, r, yc=0.0):
    """a micro-rocket lying along the bore: brass case, copper band, red ogive nose"""
    L = x1 - x0
    body = plathe('rk', [(X(x0), 0), (X(x0), r * 0.8), (X(x0 + 4), r), (X(x0 + L * 0.62), r), (X(x0 + L * 0.66), r * 0.9),
                         (X(x0 + L * 0.66), 0)], 12, Z(zc), yc)
    band = plathe('rb', [(X(x0 + L * 0.5), 0), (X(x0 + L * 0.5), r * 1.06), (X(x0 + L * 0.56), r * 1.06), (X(x0 + L * 0.56), 0)], 12, Z(zc), yc)
    nose = plathe('rn', [(X(x0 + L * 0.66), 0), (X(x0 + L * 0.66), r * 0.9), (X(x0 + L * 0.8), r * 0.75), (X(x0 + L * 0.93), r * 0.35), (X(x1), 0)], 12, Z(zc), yc)
    return [mat(body, M['brass']), mat(band, M['cop']), mat(nose, M['red'])]

def build_barrel():
    parts = []
    # prong muzzle brake: two jaws with a slot between, ported, micro-rocket nose peeking out
    for (t, b) in ((178, 204), (226, 250)):
        j = cprism('jaw', cp([(15, t + 4), (40, t), (200, t), (200, b), (40, b), (22, b - 6)], 4), 14.0, 4.0)
        for x in (60, 95, 130): cut(j, gbox('pt', X(x + 14), X(x), -30.0, 30.0, Z(b - 6), Z(t + 6)))
        parts.append(mat(bevel(j, 0.4, 1), M['gm']))
    parts += rocket_mesh(70, 215, 215, 7.5)
    parts.append(mat(bevel(cprism('jw', cp([(150, 200), (215, 200), (215, 232), (150, 232)], 2), 10.0, 2.0), 0.3, 1), M['blk']))
    # barrel + collars
    parts.append(mat(bevel(plathe('br', [(X(200), 0), (X(200), 12.0), (X(330), 12.0), (X(330), 0)], 16, Z(192)), 0.4, 1), M['stl']))
    for x0, x1, r in ((200, 245, 16.0), (255, 275, 14.0), (290, 322, 17.0)):
        parts.append(mat(bevel(plathe('cl', [(X(x0), 0), (X(x0), r - 1.5), (X(x0 + 2), r), (X(x1 - 2), r), (X(x1), r - 1.5), (X(x1), 0)], 16, Z(192)), 0.4, 1), M['gm']))
    # under-tube with its own cap + flashlight-style end block
    parts.append(mat(bevel(plathe('ut', [(X(160), 0), (X(160), 11.0), (X(390), 11.0), (X(390), 0)], 16, Z(240)), 0.4, 1), M['gm']))
    parts.append(mat(bevel(plathe('uc', [(X(225), 0), (X(225), 15.0), (X(232), 16.0), (X(320), 16.0), (X(330), 14.0), (X(330), 0)], 16, Z(240)), 0.5, 1), M['blk']))
    for x in range(240, 320, 10): parts.append(mat(plathe('kn', [(X(x), 0), (X(x), 16.6), (X(x + 4), 16.6), (X(x + 4), 0)], 16, Z(240)), M['gm']))
    parts.append(mat(bevel(cprism('ub', cp([(330, 228), (390, 228), (390, 262), (330, 262)], 4), 16.0, 4.0), 0.4, 1), M['blk']))
    # front sight block + post + red fiber
    parts.append(mat(bevel(cprism('fb', cp([(305, 150), (392, 150), (392, 210), (305, 210)], 6), 20.0, 6.0), 0.5, 1), M['gm']))
    post = cprism('fp', cp([(318, 150), (322, 92), (346, 92), (352, 150)], 3), 6.0, 1.5)
    cut(post, gbox('fw', X(342), X(326), -8.0, 8.0, Z(130), Z(108)))
    parts.append(mat(bevel(post, 0.3, 1), M['blk']))
    parts.append(mat(gbox('fo', X(340), X(328), -2.0, 2.0, Z(100), Z(86)), M['fib']))
    return J('Barrel', parts)

def build_fore():
    """handguard: wide stepped shell, top rail, 8 S-shaped exhaust ports with glowing throats, lower vent housing"""
    st = (ostep(380, 440, 150, 245, 22.0, 10, 8, 27.0, 138, 248) + ostep(440, 900, 138, 248, 28.0, 12, 10, 29.0, 138, 250)
          + ostep(900, 960, 138, 250, 29.0, 12, 10, 30.0, 136, 252))
    f = oloft('Fore', st, crown=0.68, sh=0.5)
    # exhaust ports: S-shaped slots through the top crown (they read as S from the side and the top)
    for i in range(8):
        x = 505 + i * 42
        s = [(x, 140), (x + 12, 140), (x + 22, 152), (x + 12, 168), (x + 22, 182), (x + 12, 182), (x + 2, 168), (x + 12, 152)]
        for sgn in (1, -1): pocket(f, s, 29.0, depth=9.0, sides=(sgn,), ch=0.6)
    parts = [mat(f, M['gm'])]
    for i in range(8):
        x = 505 + i * 42
        for sgn in (1, -1):
            c = [(x + 6, 142), (x + 16, 150), (x + 8, 166), (x + 17, 180)]
            parts.append(wire(c, sgn * 21.5, M['fire'], 2.6, 6))
            parts.append(wire([(x - 4, 146), (x + 26, 146)], sgn * 23.5, M['cop'], 1.8, 6))
    # top rail
    rl = oloft('rl', ostep(435, 935, 118, 140, 16.0, 4, 2), crown=0.8)
    for x in range(445, 930, 16): cut(rl, gbox('rt', X(x + 8), X(x), -20.0, 20.0, Z(124), Z(116)))
    parts.append(mat(rl, M['blk']))
    # lower vent housing
    lo = oloft('lo', ostep(275, 330, 250, 300, 22.0, 8, 10, 26.0, 248, 320) + ostep(330, 880, 248, 320, 26.0, 9, 14, 27.0, 248, 345)
               + ostep(880, 905, 248, 345, 27.0, 9, 14, 22.0, 250, 330), crown=0.85, sh=0.45)
    for sgn in (1, -1):
        for x in range(430, 830, 40): pocket(lo, rrect(x, 300, x + 26, 312, 3), 27.0, depth=5.0, sides=(sgn,), ch=0.5)
    parts.append(mat(lo, M['blk']))
    for sgn in (1, -1):
        for x in range(430, 830, 40): parts.append(mat(gbox('GlowVent', X(x + 24), X(x + 2), sgn * 22.0, sgn * 22.8, Z(310), Z(302)), M['fire']))
        # X-lattice engraved panel on the housing + brass filigree
        parts.append(PL([(420, 262), (860, 262), (850, 292), (430, 292)], sgn, 26.0, M['gm'], 2.0, 0.6))
        for x in range(440, 840, 36):
            parts.append(wire([(x, 266), (x + 34, 288)], sgn * 28.1, M['brass'], 0.5)); parts.append(wire([(x, 288), (x + 34, 266)], sgn * 28.1, M['brass'], 0.5))
        parts += filigree(450, 880, 205, 4, sgn * 29.2, 5 + (sgn > 0))
        parts.append(PL([(560, 195), (760, 195), (760, 206), (560, 206)], sgn, 28.0, M['stl'], 2.0, 0.6))
        parts.append(PL([(450, 210), (520, 210), (520, 232), (450, 232)], sgn, 28.4, M['blk'], 2.6, 0.6))
        for x in range(456, 516, 12): parts.append(PL([(x, 214), (x + 6, 214), (x + 6, 228), (x, 228)], sgn, 30.6, M['gm'], 1.2, 0.2))
        for x in (400, 920): parts.append(scr(x, 230, sgn, 20.0, 30.6))
    return J('Fore', parts)

def build_receiver():
    st = ostep(940, 1060, 132, 300, 30.0, 12, 10, 32.0, 132, 300) + ostep(1060, 1210, 132, 300, 32.0, 12, 10, 32.0, 132, 300) + ostep(1210, 1500, 140, 285, 30.0, 12, 10, 26.0, 160, 280)
    r = oloft('Receiver', st, crown=0.7, sh=0.5)
    # drum window: the cylinder sits in an open frame
    through(r, rrect(1058, 160, 1205, 300, 10), ch=0.8, hw=80)
    pocket(r, rrect(1270, 175, 1440, 200, 6), 30.0, depth=6.0, sides=(1, -1), ch=0.5)
    parts = [mat(r, M['gm'])]
    parts.append(mat(bevel(cprism('top', cp([(1040, 118), (1260, 118), (1260, 134), (1040, 134)], 3), 18.0, 3.0), 0.3, 1), M['blk']))
    for x in range(1050, 1250, 16): parts.append(mat(gbox('rt', X(x + 8), X(x), -18.5, 18.5, Z(122), Z(116)), M['blk']))
    rs = cprism('rs', cp([(1195, 116), (1205, 62), (1250, 62), (1262, 116)], 3), 12.0, 3.0)
    cut(rs, gbox('rn', X(1235), X(1222), -20.0, 20.0, Z(85), Z(60)))
    parts.append(mat(bevel(rs, 0.3, 1), M['blk']))
    for sgn in (1, -1):
        parts.append(mat(gbox('fo', X(1214), X(1208), sgn * 0.0, sgn * 13.0, Z(80), Z(68)), M['fib']))
        parts.append(mat(gbox('fo', X(1250), X(1244), sgn * 0.0, sgn * 13.0, Z(80), Z(68)), M['fib']))
        parts += dstamp(['SHOOTIN RAWKET'], 1120, 146, sgn, 20.6, 95.0, M['brass'])
        parts += filigree(1270, 1460, 225, 8, sgn * 30.4, 9 + (sgn > 0))
        parts += filigree(960, 1050, 260, 6, sgn * 32.4, 13 + (sgn > 0))
        parts.append(PL([(1270, 240), (1470, 240), (1460, 270), (1280, 270)], sgn, 29.0, M['blk'], 2.2, 0.8))
        # winged emblem (own design: brass disc + swept feather plates)
        parts.append(mat(bevel(cyl('em', P(1000, 225), 14.0, *yy(sgn, 30.0, 34.0), 'Y', 20), 0.4, 1), M['brass']))
        for k in range(4):
            parts.append(PL([(990 - k * 10, 214 + k * 4), (975 - k * 14, 205 + k * 7), (970 - k * 14, 212 + k * 7), (988 - k * 10, 222 + k * 4)], sgn, 32.0, M['brass'], 2.0, 0.4))
        for (x, y) in ((1048, 285), (1218, 285), (1480, 200)): parts.append(scr(x, y, sgn, 22.0, 33.6, 3.0, M['brass']))
        # ejection/vent port at the drum front (smoke vents here in the hero shot)
        parts.append(PL([(940, 205), (1000, 205), (1000, 218), (940, 218)], sgn, 31.0, M['blk'], 2.2, 0.6))
        parts.append(mat(gbox('GlowSide', X(996), X(944), sgn * 32.0, sgn * 32.8, Z(216), Z(207)), M['fire']))
    # drum axle + frame bars above/below the window
    parts.append(mat(bevel(plathe('ax', [(X(1040), 0), (X(1040), 6.0), (X(1225), 6.0), (X(1225), 0)], 12, Z(232)), 0.3, 1), M['stl']))
    return J('Receiver', parts)

def build_hammer():
    h = cprism('hm', cp([(1262, 128), (1300, 112), (1312, 118), (1290, 134), (1276, 150), (1262, 150)], 3), 6.0, 2.0)
    return J('RecoilHammer', [mat(bevel(h, 0.3, 1), M['stl'])])

def build_drum():
    """revolver drum: 6 chambers, each with a micro-rocket, fluted, brass rims; spins about the axle (bore-parallel)"""
    zc, R = 232, 34.0
    d = plathe('SpinDrum', [(X(1066), 0), (X(1066), 13.0), (X(1200), 13.0), (X(1200), 0)], 16, Z(zc))
    for k in range(6):
        a = k * math.pi / 3
        cut(d, gbox('fl', X(1190), X(1076), 11.0 * math.cos(a) - 2, 11.0 * math.cos(a) + 2, Z(zc) + 11.0 * math.sin(a) - 2, Z(zc) + 11.0 * math.sin(a) + 2))
    parts = [mat(bevel(d, 0.4, 1), M['gm'])]
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        cy, cz = 20.0 * math.cos(a), 232 - 20.0 * math.sin(a) / MMPX
        parts += rocket_mesh(1050, 1218, cz, 7.0, cy)
    for x0, m in ((1062, M['brass']), (1100, M['gm']), (1190, M['brass'])):
        rim = plathe('rim', [(X(x0), 0), (X(x0), R - 1.0), (X(x0 + 1), R), (X(x0 + 9), R), (X(x0 + 10), R - 1.0), (X(x0 + 10), 0)], 24, Z(zc))
        parts.append(mat(bevel(rim, 0.4, 1), m))
    return J('SpinDrum', parts)

def build_mag():
    """drum crane + cap: the swappable housing that carries the drum on reload"""
    parts = [mat(bevel(cprism('cr', cp([(1080, 292), (1190, 292), (1190, 312), (1080, 312)], 4), 18.0, 4.0), 0.4, 1), M['blk'])]
    parts.append(mat(bevel(plathe('cap', [(X(1206), 0), (X(1206), 12.0), (X(1226), 10.0), (X(1226), 0)], 16, Z(232)), 0.4, 1), M['brass']))
    parts.append(mat(bevel(plathe('cap2', [(X(1040), 0), (X(1040), 10.0), (X(1058), 12.0), (X(1058), 0)], 16, Z(232)), 0.4, 1), M['brass']))
    return J('Mag', parts)

def build_lower():
    g = cprism('Lower', cp([(1250, 285), (1330, 285), (1360, 330), (1345, 440), (1310, 450), (1270, 330)], 12), 17.0, 11.0)
    parts = [mat(bevel(g, 0.6, 1), M['blk'])]
    for sgn in (1, -1):
        parts.append(PL([(1278, 305), (1322, 305), (1338, 335), (1325, 428), (1306, 432), (1290, 335)], sgn, 17.0, M['gm'], 2.2, 0.8))
        for y in range(330, 430, 12): parts.append(PL([(1300 + (y - 330) * 0.1, y), (1325 + (y - 330) * 0.1, y), (1325 + (y - 330) * 0.1, y + 4), (1300 + (y - 330) * 0.1, y + 4)], sgn, 19.0, M['blk'], 1.2, 0.2))
    tg = cprism('tg', cp([(1390, 285), (1500, 285), (1500, 300), (1480, 340), (1400, 340), (1390, 310)], 6), 8.0, 3.0)
    cut(tg, cprism('th', cp([(1405, 298), (1478, 298), (1466, 326), (1412, 326)], 4), 12.0, 1.0))
    parts.append(mat(bevel(tg, 0.4, 1), M['blk']))
    return J('Lower', parts)

def build_stock():
    ck = [(1480, 196), (1530, 214), (1575, 248), (1620, 254), (1660, 200), (1705, 172), (1880, 165), (1890, 395), (1760, 385), (1640, 356), (1560, 322), (1490, 292)]
    s = cprism('Stock', cp(ck, 18), 21.0, 12.0)
    through(s, rrect(1600, 300, 1700, 325, 8), ch=0.6, hw=40) if False else None
    parts = [mat(bevel(s, 0.6, 1), M['wal'])]
    pad = cprism('pad', cp([(1712, 170), (1880, 162), (1888, 300), (1700, 292), (1690, 210)], 14), 23.0, 10.0)
    parts.append(mat(bevel(pad, 0.5, 1), M['lea']))
    bp = cprism('bp', cp([(1880, 170), (1950, 166), (1958, 180), (1950, 470), (1890, 475), (1878, 400)], 8), 24.0, 9.0)
    parts.append(mat(bevel(bp, 0.5, 1), M['lea']))
    bar = [(1300, 440), (1330, 500), (1380, 505), (1560, 410), (1600, 405), (1860, 450), (1890, 470), (1880, 480), (1600, 425), (1570, 430),
           (1390, 520), (1320, 520), (1290, 460)]
    parts.append(mat(bevel(cprism('bar', cp(bar, 6), 10.0, 4.0), 0.4, 1), M['blk']))
    parts.append(mat(bevel(cprism('st', cp([(1840, 380), (1860, 380), (1880, 460), (1860, 462)], 3), 8.0, 2.0), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        parts += filigree(1500, 1660, 255, 7, sgn * 21.4, 17 + (sgn > 0))
        for (x, y) in ((1740, 270), (1810, 268), (1610, 290)): parts.append(mat(bevel(cyl('cn', P(x, y), 7.0, *yy(sgn, 18.0, 24.4), 'Y', 16), 0.4, 1), M['brass']))
        for x in range(1712, 1880, 14): parts.append(scr(x, 186, sgn, 12.0, 24.2, 1.6, M['brass']))
        parts.append(mat(bevel(cyl('cm', P(1600, 250), 12.0, *yy(sgn, 19.0, 22.6), 'Y', 20), 0.3, 1), M['brass']))
    return J('Stock', parts)
TRG = [(1428, 290), (1440, 290), (1446, 318), (1434, 330), (1428, 324), (1434, 312)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Fore'] = build_fore(); O['Receiver'] = build_receiver(); O['RecoilHammer'] = build_hammer()
    O['SpinDrum'] = build_drum(); O['Mag'] = build_mag(); O['Lower'] = build_lower(); O['Stock'] = build_stock()
    O['GlowPorts'] = join('GlowPorts', GP)
    O['GlowFiber'] = join('GlowFiber', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1434, 292), 'Mag': P3(1133, 232), 'SpinDrum': P3(1133, 232), 'RecoilHammer': P3(1280, 140), 'GlowPorts': P3(670, 160)})

run(build_all, 'srk')
