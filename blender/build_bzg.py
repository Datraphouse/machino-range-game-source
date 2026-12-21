# BLAZING GATLER - Mythic hot-lead gatling ("HOT LEAD GATLING" stamp). Ref: "Blazing Gatler.jpg" (3/4 view, traced on
# refs/myth/bzg_gridA/B/C.png in image px: U = img x, V = img y). Bore axis V 345.
#  ported blued muzzle shroud 48-175 (r 72) with 10 peripheral muzzles + big centre bore; brass collar 175-200; engraved
#  brass/red band 200-290; red ring 290-320; 6 exposed barrels 320-560 around a glowing heat core; brass heat bands 560-590;
#  brass gear crown 590-690; red ring 690-705; carbon drum receiver 705-1000 (r 100) with a window 780-990 on the spinning
#  gear core; top rib + red rail 850-1000, holo sight 830-985 (orange glass, sun reticle); carbon stock 1000-1320 with 4
#  slanted glowing heat vents and a 3-cell ammo cassette; red butt pad. Lower: forend 85-560 with glowing slots, gold frame
#  560-1000 ("HOT LEAD GATLING"), red-wrapped front grip, carbon pistol grip with glow slots, gold thumbhole loop + strut.
# Moving parts: SpinBarrels (whole barrel group spins about the bore), SpinCore (gears in the window), Mag (cell cassette),
# Trigger. 1280 px ~ 1150 mm -> 0.9 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'bzg', 'assets_leg_bzg', 'bzg.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 45, 345, 0.9
C0 = (-0.58, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['SpinBarrels', 'Receiver', 'SpinCore', 'Optic'], 'lower': ['Lower', 'Fore', 'Trigger', 'Mag'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()   # lighter tube_path: 3 samples per span (wires are thin)
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 345

def materials():
    base_materials()
    M['cf'] = wornH('bzg_cf', '#1a1b1e', '#232428', metal=0.35, rough=0.32, wear='#5a5c62', edge=0.6, scratch=0.4, dirt=0.25, seed=15101)
    M['blue'] = wornH('bzg_blue', '#3a4a7a', '#7a5a3a', metal=1.0, rough=0.22, wear='#c8a060', edge=0.7, scratch=0.5, seed=15102)
    M['stl'] = wornH('bzg_stl', '#55575c', '#45474c', metal=1.0, rough=0.3, wear='#c8cace', edge=0.7, scratch=0.7, dirt=0.3, seed=15103)
    M['brass'] = wornH('bzg_brass', '#c9a24a', '#a8823a', metal=1.0, rough=0.2, wear='#f6e2a0', edge=0.55, dirt=0.35, seed=15104)
    M['gold'] = wornH('bzg_gold', '#d8b048', '#b8902e', metal=1.0, rough=0.16, wear='#fff0b8', edge=0.5, dirt=0.2, seed=15105)
    M['red'] = wornH('bzg_red', '#7a1e26', '#5e161c', metal=0.6, rough=0.3, wear='#c25a60', edge=0.5, seed=15106)
    M['blk'] = wornH('bzg_blk', '#141416', '#0e0e10', metal=0.7, rough=0.4, wear='#55575e', edge=0.6, scratch=0.4, seed=15107)
    M['lea'] = wornH('bzg_lea', '#5a1e18', '#461612', metal=0.0, rough=0.6, wear='#9a4a3a', edge=0.6, dirt=0.3, seed=15108)
    energy('fire', '#ff6a14', 8.0)
    energy('lens', '#ffa424', 3.0)
    energy('grn', '#40ff60', 5.0)
    energy('blu', '#4a6aff', 5.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m in (M['lens'], M['grn'], M['blu']) else GP if m == M['fire'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.4, m=None): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', 10), 0.3, 1), m or M['stl'])
def ring(x0, x1, r, m, z=BZ, seg=32, lip=1.2):
    return mat(bevel(plathe('rg', [(X(x0), 0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), 0)], seg, Z(z)), 0.3, 1), m)

def filigree(x0, x1, ymid, amp, y, seed, r=0.6, m=None, n=4, curls=True):
    R = random.Random(seed); out = []; pts = []
    for i in range(15):
        x = x0 + (x1 - x0) * i / 14; pts.append((x, ymid + amp * math.sin(i * 1.3 + seed)))
    out.append(wire(pts, y, m or M['brass'], r, n))
    for i in (range(1, 14, 2) if curls else ()):
        x, py = pts[i]; s = R.choice((-1, 1)); c = []
        for k in range(6):
            a = k / 5 * 4.2; rr = 9 * (1 - k / 7); c.append((x + rr * math.cos(a) * 0.9, py + s * rr * math.sin(a)))
        out.append(wire(c, y, m or M['brass'], r * 0.75, n))
    return out

def ring_scroll(x0, x1, r, seed, n=10, m=None):
    """engraved scrollwork wrapped around a cylinder: short brass wires following the surface"""
    R = random.Random(seed); out = []
    for k in range(n):
        a0 = k / n * 2 * math.pi; pts = []
        for i in range(9):
            u = i / 8; x = x0 + (x1 - x0) * u; a = a0 + 0.35 * math.sin(u * 6.3 + seed + k)
            pts.append(Vector((X(x), (r + 0.4) * math.cos(a), Z(BZ) + (r + 0.4) * math.sin(a))))
        out.append(mat(tube_path('rs', pts, 0.7, m or M['brass'], 4), m or M['brass']))
        xc = x0 + (x1 - x0) * R.uniform(0.25, 0.75); a = a0 + 0.3; c = []
        for i in range(7):
            t = i / 6 * 4.0; rr = 7 * (1 - i / 8); aa = a + rr * math.sin(t) / r
            c.append(Vector((X(xc + rr * math.cos(t)), (r + 0.4) * math.cos(aa), Z(BZ) + (r + 0.4) * math.sin(aa))))
        out.append(mat(tube_path('rc', c, 0.5, m or M['brass'], 4), m or M['brass']))
    return out

# ------------------------------------------------------------------ spinning barrel group
RB, BR = 42.0, 9.5        # barrel ring radius, barrel radius (mm)
def build_barrels():
    p = []
    # muzzle shroud: blued tube with 10 peripheral muzzles on the face, side ports, centre bore
    sh = plathe('sh', [(X(48), 0), (X(48), 62.0), (X(52), 66.0), (X(170), 66.0), (X(175), 63.0), (X(175), 0)], 40, Z(BZ))
    cut(sh, plathe('bo', [(X(40), 0), (X(40), 22.0), (X(120), 22.0), (X(120), 0)], 24, Z(BZ)))
    for k in range(10):
        a = k / 10 * 2 * math.pi
        cut(sh, plathe('mz', [(X(40), 0), (X(40), 6.0), (X(70), 6.0), (X(70), 0)], 12, Z(BZ) + 48 * math.sin(a), 48 * math.cos(a)))
    for k in range(8):                                     # long ports around the shroud
        a = k / 8 * 2 * math.pi + 0.2; ca, sa = math.cos(a), math.sin(a)
        for x in (78, 128):
            b = gbox('pt', X(x + 34), X(x), -8.0, 8.0, -80.0, 80.0); b.rotation_euler = (a + math.pi / 2, 0, 0)
            b.location = (0, 0, Z(BZ)); bpy.context.view_layer.update()
            bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.context.view_layer.objects.active = b
            bpy.ops.object.transform_apply(location=True, rotation=True)
            cut(sh, b)
    p.append(mat(bevel(sh, 0.5, 1), M['blue']))
    for k in range(10):                                    # muzzle tubes proud of the face
        a = k / 10 * 2 * math.pi
        p.append(mat(bevel(plathe('mt', [(X(40), 4.5), (X(40), 7.6), (X(58), 7.6), (X(58), 4.5)], 14, Z(BZ) + 48 * math.sin(a), 48 * math.cos(a)), 0.4, 1), M['stl']))
    p.append(mat(bevel(plathe('cb', [(X(44), 17.0), (X(44), 25.0), (X(60), 25.0), (X(60), 17.0)], 28, Z(BZ)), 0.5, 1), M['stl']))
    # brass collar, engraved band with red inlay, red knurled ring
    p.append(ring(175, 202, 69.0, M['brass']))
    for x in range(178, 200, 6): p.append(ring(x, x + 3, 70.5, M['gold'], seg=32, lip=0.6))
    p.append(ring(202, 292, 66.0, M['red']))
    p.append(ring(206, 212, 68.0, M['gold'])); p.append(ring(282, 288, 68.0, M['gold']))
    p += ring_scroll(214, 280, 66.0, 3, 12, M['gold'])
    p.append(ring(292, 320, 74.0, M['red'], lip=2.0))
    for x in range(295, 318, 5): p.append(ring(x, x + 2, 75.0, M['red'], lip=0.5))
    # 6 barrels around the core, each with fluting rings; front + rear spider plates
    for k in range(6):
        a = k / 6 * 2 * math.pi + math.pi / 6; y, z = RB * math.cos(a), Z(BZ) + RB * math.sin(a)
        p.append(mat(bevel(plathe('bl', [(X(300), 0), (X(300), BR), (X(600), BR), (X(600), 0)], 18, z, y), 0.3, 1), M['stl']))
        for x in (340, 420, 500): p.append(mat(bevel(plathe('bc', [(X(x), 0), (X(x), BR + 2.0), (X(x + 10), BR + 2.0), (X(x + 10), 0)], 18, z, y), 0.3, 1), M['blk']))
        for x in (562, 574): p.append(mat(plathe('hb', [(X(x), 0), (X(x), BR + 1.6), (X(x + 7), BR + 1.6), (X(x + 7), 0)], 18, z, y), M['fire']))
    for x0, x1 in ((328, 340), (455, 467)):
        sp = plathe('spd', [(X(x0), 0), (X(x0), RB + BR + 3), (X(x1), RB + BR + 3), (X(x1), 0)], 6, Z(BZ))
        for k in range(6):
            a = k / 6 * 2 * math.pi; cut(sp, plathe('sh', [(X(x0 - 5), 0), (X(x0 - 5), 10.0), (X(x1 + 5), 10.0), (X(x1 + 5), 0)], 10, Z(BZ) + 33 * math.sin(a), 33 * math.cos(a)))
        p.append(mat(bevel(sp, 0.6, 1), M['blk']))
    # brass heat bands + gear crown tapering into the drum
    p.append(ring(588, 600, 58.0, M['brass']))
    cr = plathe('cr', [(X(598), 0), (X(598), 56.0), (X(640), 64.0), (X(690), 80.0), (X(690), 0)], 24, Z(BZ))
    p.append(mat(bevel(cr, 0.6, 1), M['brass']))
    for k in range(24):                                    # gear teeth on the crown's rear lip
        a = k / 24 * 2 * math.pi; t = gbox('gt', X(690), X(676), -4.5, 4.5, Z(BZ) + 78, Z(BZ) + 87)
        t.rotation_euler = (a, 0, 0); t.location = (0, 0, 0); bpy.context.view_layer.update()
        p.append(mat(bevel(t, 0.4, 1), M['gold']))
    for k in range(6):                                     # crown petals (the crown shape in the ref)
        a = k / 6 * 2 * math.pi; ca, sa = math.cos(a), math.sin(a)
        pts = [Vector((X(600), 58 * ca, Z(BZ) + 58 * sa)), Vector((X(630), 66 * ca, Z(BZ) + 66 * sa)), Vector((X(660), 74 * ca, Z(BZ) + 74 * sa))]
        p.append(mat(tube_path('pe', pts, 3.2, M['gold'], 6), M['gold']))
    p += ring_scroll(610, 680, 70.0, 7, 8, M['gold'])
    return join('SpinBarrels', p)

def build_core():
    """the glowing heat core between the barrels + the spinning gear stack seen through the drum window"""
    p = [mat(bevel(plathe('core', [(X(318), 0), (X(318), 20.0), (X(592), 20.0), (X(592), 0)], 24, Z(BZ)), 0.4, 1), M['blk'])]
    for k in range(6):
        a = k / 6 * 2 * math.pi; y, z = 30 * math.cos(a), Z(BZ) + 30 * math.sin(a)
        GP.append(mat(plathe('gs', [(X(345), 0), (X(345), 2.6), (X(585), 2.6), (X(585), 0)], 8, z, y), M['fire']))
    for x0, x1, r, m in ((770, 800, 62.0, M['gold']), (800, 860, 54.0, M['stl']), (860, 885, 66.0, M['gold']), (885, 935, 58.0, M['brass']), (935, 960, 64.0, M['gold'])):
        g = plathe('gr', [(X(x0), 0), (X(x0), r), (X(x1), r), (X(x1), 0)], 36, Z(BZ))
        p.append(mat(bevel(g, 0.5, 1), m))
        if x1 - x0 >= 40:                                   # slotted cage teeth
            for k in range(18):
                a = k / 18 * 2 * math.pi; t = gbox('ct', X(x1 - 4), X(x0 + 4), -2.5, 2.5, Z(BZ) + r - 1, Z(BZ) + r + 3.5)
                t.rotation_euler = (a, 0, 0); bpy.context.view_layer.update(); p.append(mat(t, M['blk']))
    for x in range(888, 932, 6): GP.append(mat(plathe('gb', [(X(x), 0), (X(x), 59.2), (X(x + 2.5), 59.2), (X(x + 2.5), 0)], 36, Z(BZ)), M['fire']))
    return join('SpinCore', p)

# ------------------------------------------------------------------ receiver drum + top rib + optic
RD = 92.0
def build_receiver():
    p = []
    d = plathe('Receiver', [(X(690), 0), (X(690), 80.0), (X(696), 86.0), (X(706), RD), (X(990), RD), (X(1000), RD - 6), (X(1000), 0)], 48, Z(BZ))
    through(d, rrect(780, 280, 990, 405, 12), ch=1.2, hw=120)        # window on the gear core (both sides)
    cut(d, plathe('hol', [(X(686), 0), (X(686), 66.0), (X(1004), 66.0), (X(1004), 0)], 32, Z(BZ)))   # hollow
    p.append(mat(bevel(d, 0.8, 1), M['cf']))
    p.append(ring(690, 706, 88.0, M['red'], lip=2.0))
    p.append(ring(708, 722, RD + 1.6, M['brass']))
    p.append(ring(722, 770, RD + 0.8, M['gold'])); p += ring_scroll(724, 768, RD + 0.8, 11, 14, M['brass'])
    p.append(ring(770, 778, RD + 2.0, M['brass']))
    p.append(ring(992, 1002, RD + 1.6, M['brass']))
    for sgn in (1, -1):
        # brass window frame + engraved side plates + status LED
        fr = cprism('wf', cp(rrect(772, 272, 998, 413, 16), 4), 3.0, 1.0, sgn * (RD - 6))
        cut(fr, cprism('wh', cp(rrect(782, 282, 988, 403, 10), 3), 8.0, 1.0, sgn * (RD - 6)))
        p.append(mat(bevel(fr, 0.4, 1), M['gold']))
        p.append(mat(gbox('led', X(806), X(796), sgn * (RD - 2), sgn * (RD + 1), Z(330), Z(306)), M['grn']))
        p.append(mat(bevel(cprism('lb', cp(rrect(790, 300, 812, 336, 4), 2), 2.0, 0.6, sgn * (RD - 3)), 0.2, 1), M['brass']))
        for (x, y) in ((785, 276), (985, 276), (785, 409), (985, 409)): p.append(scr(x, y, sgn, RD - 10, RD + 0.5, 3.0, M['brass']))
    # top rib (carries the rail + optic), red top rail, rear red shroud sweeping into the stock
    rib = oloft('rib', ostep(830, 1000, 228, 270, 30.0, 10, 4, 34.0, 214, 270), crown=0.7, sh=0.5)
    p.append(mat(rib, M['cf']))
    rl = oloft('rl', ostep(860, 1000, 210, 230, 16.0, 4, 2, 17.0, 206, 230), crown=0.85)
    for x in range(866, 996, 12): cut(rl, gbox('rt', X(x + 6), X(x), -20.0, 20.0, Z(216), Z(206)))
    p.append(mat(rl, M['red']))
    for sgn in (1, -1):
        p += filigree(840, 990, 252, 5, sgn * 32.6, 3 + (sgn > 0), 0.6, M['gold'])
        p.append(PL([(835, 262), (995, 262), (995, 268), (835, 268)], sgn, 31.0, M['gold'], 2.0, 0.5))
    return J('Receiver', p)

def build_optic():
    p = []
    base = cprism('ob', cp([(838, 200), (985, 200), (985, 212), (838, 212)], 3), 20.0, 3.0)
    p.append(mat(bevel(base, 0.4, 1), M['stl']))
    for x in (850, 960): p.append(mat(bevel(cprism('cl', cp([(x, 196), (x + 18, 196), (x + 18, 214), (x, 214)], 2), 23.0, 2.0), 0.3, 1), M['blk']))
    hood = cprism('oh', cp([(840, 150), (930, 150), (975, 168), (985, 200), (838, 200), (832, 176)], 8), 22.0, 4.0)
    through(hood, rrect(850, 160, 925, 194, 6), ch=0.8, hw=40)
    p.append(mat(bevel(hood, 0.5, 1), M['stl']))
    p.append(mat(bevel(cprism('ow', cp([(930, 155), (982, 172), (988, 198), (930, 198)], 4), 23.5, 1.5), 0.3, 1), M['cf']))
    for sgn in (1, -1):
        p.append(PL([(845, 156), (925, 156), (925, 160), (845, 160)], sgn, 22.0, M['gold'], 1.4, 0.4))
        p.append(PL([(940, 180), (975, 180), (975, 192), (940, 192)], sgn, 23.2, M['blk'], 1.2, 0.3))
        p.append(scr(955, 186, sgn, 22.0, 25.2, 3.4, M['gold']))
    lens = mat(gbox('OpticLens', X(926), X(922), -17.0, 17.0, Z(192), Z(162)), M['lens'])
    GL.append(lens)
    # sun reticle (own design): ring + 8 rays floating just behind the glass
    sun = [mat(bevel(plathe('sun', [(X(921.5), 3.0), (X(921.5), 5.0), (X(921.0), 5.0), (X(921.0), 3.0)], 16, Z(177)), 0.05, 1), M['fire'])]
    GP.extend(sun)
    return J('Optic', p)

# ------------------------------------------------------------------ forend + frame + grips
def build_fore():
    st = ostep(85, 110, 425, 470, 18.0, 8, 10, 26.0, 418, 474) + ostep(110, 560, 418, 474, 28.0, 8, 9, 30.0, 416, 474)
    f = oloft('Fore', st, crown=0.7, sh=0.5)
    for x in range(330, 560, 42):
        pocket(f, rrect(x, 448, x + 26, 462, 6), 30.0, depth=8.0, sides=(1, -1), ch=0.6)
    p = [mat(f, M['cf'])]
    for sgn in (1, -1):
        for x in range(330, 560, 42): p.append(mat(gbox('GlowVent', X(x + 25), X(x + 1), sgn * 23.0, sgn * 23.8, Z(461), Z(449)), M['fire']))
        p.append(PL([(105, 430), (300, 430), (300, 466), (105, 466)], sgn, 28.4, M['blue'], 2.0, 0.6))
        for k, y in enumerate((440, 456)): p += filigree(150, 296, y, 2, sgn * 30.6, 81 + k * 2 + (sgn > 0), 0.4, M['brass'], 3)
        p.append(scr(130, 448, sgn, 26.0, 31.2, 8.0, M['stl'])); p.append(scr(130, 448, sgn, 30.0, 31.8, 3.0, M['blk']))
        p.append(scr(280, 440, sgn, 26.0, 31.4, 3.0, M['brass']))
        p.append(PL([(320, 432), (560, 432), (560, 440), (320, 440)], sgn, 30.0, M['gold'], 1.6, 0.4))
    rail = oloft('rail', ostep(170, 700, 410, 420, 26.0, 2, 2, 28.0, 408, 420), crown=0.9)
    p.append(mat(rail, M['gold']))
    return J('Fore', p)

def build_lower():
    p = []
    fr = oloft('Lower', ostep(560, 700, 392, 436, 32.0, 8, 8, 34.0, 392, 438) + ostep(700, 1000, 392, 438, 34.0, 8, 8, 36.0, 390, 436), crown=0.75, sh=0.5)
    pocket(fr, rrect(620, 402, 700, 426, 5), 34.0, depth=4.0, sides=(1, -1), ch=0.5)
    p.append(mat(fr, M['gold']))
    for sgn in (1, -1):
        p += dstamp(['HOT LEAD GATLING'], 740, 404, sgn, 35.4, 120.0, M['blk'])
        p += filigree(575, 720, 420, 5, sgn * 35.6, 21 + (sgn > 0), 0.6, M['brass'])
        p += filigree(575, 720, 400, 3, sgn * 35.6, 25 + (sgn > 0), 0.45, M['brass'], 3)
        p += filigree(740, 990, 432, 2, sgn * 37.0, 27 + (sgn > 0), 0.45, M['brass'], 3, False)
        p.append(PL([(735, 420), (990, 420), (990, 428), (735, 428)], sgn, 35.0, M['blk'], 1.6, 0.4))
        for x in (565, 995): p.append(scr(x, 414, sgn, 30.0, 37.6, 3.0, M['brass']))
    # front grip: angled post, red leather wrap rings, gold cap
    fg = cprism('fg', cp([(690, 432), (742, 432), (770, 500), (762, 512), (742, 512), (712, 446)], 6), 15.0, 5.0)
    p.append(mat(bevel(fg, 0.5, 1), M['lea']))
    for k in range(5):
        y = 452 + k * 11; x = 714 + (y - 446) * 0.47
        p.append(mat(bevel(cprism('wr', cp([(x - 2, y), (x + 30, y), (x + 32, y + 5), (x, y + 5)], 1.5), 16.2, 1.2), 0.2, 1), M['red']))
    p.append(mat(bevel(cprism('fc', cp([(740, 506), (772, 506), (776, 520), (744, 522)], 3), 16.0, 3.0), 0.3, 1), M['gold']))
    # pistol grip: carbon, slanted, glowing slots down the front strap
    gp = cprism('gp', cp([(845, 436), (930, 436), (942, 500), (962, 580), (972, 612), (960, 630), (908, 634), (896, 606), (884, 560), (872, 528), (878, 500), (860, 470)], 16), 18.0, 7.0)
    p.append(mat(bevel(gp, 0.6, 1), M['cf']))
    for sgn in (1, -1):
        for k in range(8):
            y = 470 + k * 17; x = 866 + (y - 440) * 0.26
            p.append(mat(gbox('gs', X(x + 22), X(x + 6), sgn * 17.0, sgn * 18.6, Z(y + 7), Z(y + 2)), M['fire']))
        p.append(PL([(902, 600), (962, 598), (962, 626), (912, 630)], sgn, 17.6, M['gold'], 1.4, 0.4))
    # gold thumbhole loop (trigger guard frame) + rear strut down from the stock
    loop = [(936, 446), (990, 452), (1050, 448), (1092, 442), (1084, 480), (1062, 530), (1036, 580), (1008, 620), (972, 634), (950, 624)]
    p.append(wire(loop, 0.0, M['gold'], 12.5, 10))
    for sgn in (1, -1): p.append(wire([(x, y + (4 if i else 0)) for i, (x, y) in enumerate(loop[1:8])], sgn * 12.8, M['brass'], 1.3, 5))
    p.append(mat(bevel(cprism('lb', cp([(940, 606), (1000, 612), (996, 640), (944, 640)], 6), 13.0, 4.0), 0.4, 1), M['gold']))
    for sgn in (1, -1): p += filigree(985, 1070, 452, 3, sgn * 12.6, 31 + (sgn > 0), 0.5, M['brass'])
    p.append(wire([(1120, 410), (1095, 470), (1062, 540), (1035, 600), (1010, 632)], 0.0, M['cf'], 14.0, 10))
    for k in range(4):
        y = 500 + k * 26; x = 1080 - (y - 440) * 0.55
        for sgn in (1, -1): p.append(mat(bevel(cyl('sd', P(x, y), 3.6, *yy(sgn, 14.0, 16.8), 'Y', 10), 0.3, 1), M['fire']))
    p.append(mat(bevel(cprism('tg', cp([(940, 436), (952, 436), (958, 470), (950, 474)], 2), 3.5, 1.0), 0.3, 1), M['gold']))
    return J('Lower', p)

TRG = [(966, 440), (978, 440), (982, 468), (976, 484), (968, 478), (972, 462)]

# ------------------------------------------------------------------ stock + cassette
def build_stock():
    st = (ostep(1000, 1040, 205, 395, 38.0, 14, 14, 42.0, 202, 400) + ostep(1040, 1200, 202, 400, 42.0, 16, 16, 40.0, 208, 432)
          + ostep(1200, 1300, 208, 432, 40.0, 16, 18, 34.0, 214, 458))
    s = oloft('Stock', st, crown=0.65, sh=0.5)
    vents = []
    for k in range(4):
        x = 1172 + k * 30
        v = [(x - 2, 262), (x + 6, 256), (x + 20, 262), (x + 4, 346), (x - 6, 352), (x - 18, 346)]
        vents.append(v)
    p = [mat(s, M['stl'])]
    for sgn in (1, -1):
        for v in vents:
            for j in range(4):                              # honeycomb-like glowing grille bars inside each vent
                f = j / 4 + 0.1
                a = (v[0][0] * (1 - f) + v[5][0] * f - 2, v[0][1] * (1 - f) + v[5][1] * f); b = (v[2][0] * (1 - f) + v[3][0] * f + 2, a[1])
                p.append(wire([(a[0] + 1, a[1]), (b[0] - 1, b[1])], sgn * 46.6, M['blk'], 1.2, 6))
            p.append(mat(bevel(cprism('vb', cp(v, 3), 1.0, 0.3, sgn * 45.0), 0.1, 1), M['fire']))
            o = [(v[0][0] - 5, v[0][1] - 2), (v[1][0], v[1][1] - 6), (v[2][0] + 6, v[2][1]), (v[3][0] + 5, v[3][1] + 2), (v[4][0], v[4][1] + 6), (v[5][0] - 6, v[5][1])]
            fr = cprism('vf', cp(o, 3), 2.0, 0.6, sgn * 45.6); cut(fr, cprism('vh', cp(v, 2), 6.0, 0.5, sgn * 45.6))
            p.append(mat(bevel(fr, 0.3, 1), M['cf']))
        # engraved steel side plates with scrollwork + gold rim
        p.append(PL([(1040, 214), (1290, 222), (1290, 250), (1040, 244)], sgn, 44.0, M['cf'], 2.2, 0.7))
        p.append(PL([(1005, 260), (1150, 265), (1150, 380), (1005, 372)], sgn, 44.0, M['cf'], 2.0, 0.8))
        p += filigree(1050, 1280, 232, 4, sgn * 46.4, 41 + (sgn > 0), 0.6, M['gold'])
        p.append(PL([(1180, 366), (1292, 368), (1292, 446), (1200, 428)], sgn, 37.0, M['cf'], 2.2, 0.7))
        p += filigree(1175, 1280, 385, 6, sgn * 46.4, 51 + (sgn > 0), 0.6, M['gold'])
        p.append(PL([(1010, 380), (1150, 392), (1150, 400), (1010, 388)], sgn, 44.6, M['gold'], 1.4, 0.4))
        for k, y in enumerate((285, 315, 345)):
            p += filigree(1012, 1088, y, 3, sgn * 46.3, 61 + k * 2 + (sgn > 0), 0.5, M['brass'], 3)
        for k, y in enumerate((392, 416)):
            p += filigree(1200 + k * 6, 1286, y, 3, sgn * 39.5, 71 + k * 2 + (sgn > 0), 0.5, M['brass'], 3)
        p.append(PL([(1008, 262), (1148, 267), (1148, 271), (1008, 266)], sgn, 46.2, M['gold'], 1.0, 0.3))
        p.append(PL([(1008, 374), (1148, 378), (1148, 382), (1008, 378)], sgn, 46.2, M['gold'], 1.0, 0.3))
        p.append(scr(1290, 236, sgn, 30.0, 38.6, 3.0, M['gold'])); p.append(scr(1290, 440, sgn, 30.0, 39.6, 3.0, M['gold']))
    # top: red cheek ridge + gold sweep from the receiver
    ck = oloft('ck', ostep(1010, 1300, 192, 212, 22.0, 6, 2, 26.0, 196, 214), crown=0.8)
    p.append(mat(ck, M['red']))
    p.append(mat(bevel(cprism('sw', cp([(985, 205), (1080, 196), (1110, 216), (1000, 222)], 6), 30.0, 4.0), 0.4, 1), M['gold']))
    # butt pad
    bp = oloft('bp', ostep(1300, 1312, 212, 460, 36.0, 12, 12, 36.0, 210, 462) + ostep(1312, 1326, 210, 462, 36.0, 14, 14, 30.0, 218, 452), crown=0.7)
    p.append(mat(bp, M['red']))
    return J('Stock', p)

def build_mag():
    """ammo cell cassette slotted through the stock: frame + 3 glowing cells (green / orange / blue) + latch"""
    p = [mat(bevel(cprism('mf', cp(rrect(1098, 290, 1152, 376, 4), 2), 47.0, 2.5), 0.4, 1), M['stl'])]
    for sgn in (1, -1):
        for j, m in enumerate((M['grn'], M['fire'], M['blu'])):
            x = 1104 + j * 16
            p.append(mat(bevel(cprism('cw', cp(rrect(x, 298, x + 12, 368, 3), 2), 1.2, 0.4, sgn * 47.0), 0.1, 1), M['blk']))
            p.append(mat(gbox('cell', X(x + 10), X(x + 2), sgn * 47.5, sgn * 48.3, Z(362), Z(304)), m))
    p.append(mat(bevel(cprism('lt', cp([(1100, 270), (1150, 270), (1150, 290), (1100, 290)], 3), 30.0, 3.0), 0.3, 1), M['brass']))
    return J('Mag', p)

def build_all():
    materials()
    O = {}
    O['SpinBarrels'] = build_barrels(); O['SpinCore'] = build_core(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Fore'] = build_fore(); O['Lower'] = build_lower(); O['Stock'] = build_stock(); O['Mag'] = build_mag()
    O['GlowHeat'] = join('GlowHeat', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(972, 460), 'Mag': P3(1125, 330), 'SpinBarrels': P3(400, BZ), 'SpinCore': P3(860, BZ)})

run(build_all, 'bzg')
