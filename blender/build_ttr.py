# TOTALLY TUBULAR ROCKET - "First Timer JR-02" toy-style spring launcher (lime green, orange, clear blue, white).
# Orthographic asset sheet: side view 295-1355 px, top view under it gives widths, front view on the left.
# Part analysis (ttr_z1):
#  muzzle: grey ringed muzzle cap 295-312 (r 35 px) on the barrel tube.
#  barrel: lime tube shell 312-730 (py 143-240) with a long clear-blue window 330-1060 showing a lime + orange spring
#    stack (380-700) around a blue core, caution decal + warning triangle, screw, top shroud with swept fin 700-760.
#  body: lime lower body 505-800 (py 205-300) with "FIRST TIMER" lettering, sloped nose.
#  foregrip: orange vertical grip 440-500 (py 248-390) with a grey grip panel, small screw.
#  receiver: clear section 760-1065 with orange + lime gears, blue canister 935-1050, LED bar, cable, lightning decal.
#  lower: white trigger guard 693-830, orange trigger, orange angled pistol grip 780-860 with grey panel,
#    orange rail 830-1100 with arrow decal, lime button.
#  stock: lime stock 1060-1290 with "JR-02", white side frame window 1245-1330, orange butt pad 1310-1355.
#  optic: lime/orange scope 758-905 on an orange riser mount with a front fin.
# 1060 px ~ 900 mm -> 0.85 mm/px. Widths from the top view: barrel ~70 px, stock ~80 px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'ttr', 'assets_leg_ttr', 'ttr.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 295, 191, 0.85
C0 = (-0.45, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrel', 'Receiver', 'Optic'], 'lower': ['Body', 'Trigger', 'Fore'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['lime'] = wornH('ttr_lime', '#8acc30', '#7aba28', metal=0.0, rough=0.42, wear='#c8f080', edge=0.35, scratch=0.2, seed=12501)
    M['org'] = wornH('ttr_org', '#f07018', '#e06010', metal=0.0, rough=0.45, wear='#ffb070', edge=0.35, seed=12502)
    M['wht'] = wornH('ttr_wht', '#e8eaee', '#d8dade', metal=0.0, rough=0.4, wear='#ffffff', edge=0.3, seed=12503)
    M['blu'] = wornH('ttr_blu', '#3a90d8', '#2a78c0', metal=0.1, rough=0.12, wear='#a0d0ff', edge=0.3, seed=12504)
    M['gry'] = wornH('ttr_gry', '#707278', '#606268', metal=0.6, rough=0.35, wear='#b0b2b8', edge=0.4, seed=12505)
    M['dk'] = wornH('ttr_dk', '#1c1c20', '#16161a', metal=0.3, rough=0.5, wear='#45454e', edge=0.3, seed=12506)
    M['clr'] = simple('ttr_clear', '#78bcff', rough=0.05, transmission=1.0)
    energy('led', '#60ff40', 2.0); energy('ledr', '#ff5020', 2.0)

GLOW = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=80): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.5, n=3): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def ring(a, b, r, zc, m, seg=28): return mat(bevel(plathe('rg', [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], seg, Z(zc)), 0.5, 1), m)
def helix(x0, x1, r, zc, pitch_px, m, rw=2.2):
    n = int((x1 - x0) / pitch_px * 8)
    pts = [Vector((X(x0 + (x1 - x0) * i / n), r * math.sin(i * math.pi / 4), Z(zc) + r * math.cos(i * math.pi / 4))) for i in range(n + 1)]
    return mat(tube_path('hx', pts, rw, m, 4), m)

def build_barrel():
    rs = 48 * MMPX
    sh = plathe('Barrel', [(X(312), 0), (X(312), rs - 4), (X(318), rs), (X(1060), rs), (X(1060), 0)], 32, Z(191))
    through(sh, rrect(392, 165, 720, 232, 10), ch=0.8, hw=80)
    through(sh, rrect(760, 172, 1050, 232, 10), ch=0.8, hw=80)
    parts = [mat(bevel(sh, 0.8, 1), M['lime'])]
    # muzzle cap
    mc = plathe('mc', [(X(293), 0), (X(293), 33.0), (X(305), 33.0), (X(305), 36.0), (X(314), 36.0), (X(314), 0)], 28, Z(193))
    parts.append(mat(bevel(mc, 0.5, 1), M['gry']))
    parts.append(mat(plathe('mb', [(X(290), 0), (X(290), 22.0), (X(295), 22.0), (X(295), 0)], 24, Z(193)), M['dk']))
    # inner core + spring stack seen through the windows
    parts.append(mat(plathe('core', [(X(318), 0), (X(318), 18.0), (X(1056), 18.0), (X(1056), 0)], 20, Z(195)), M['blu']))
    parts.append(helix(380, 545, 30.0, 196, 16, M['lime'], 2.6))
    parts.append(helix(545, 700, 30.0, 196, 13, M['org'], 2.4))
    for x in (380, 545, 700): parts.append(ring(x - 4, x + 4, 33.0, 196, M['gry']))
    for x in (330, 1052): parts.append(ring(x - 3, x + 3, 32.0, 196, M['gry']))
    parts.append(mat(plathe('can', [(X(935), 0), (X(935), 30.0), (X(1050), 30.0), (X(1050), 0)], 24, Z(210)), M['blu']))
    parts.append(ring(925, 937, 32.0, 210, M['wht']))
    # gears
    for (cx, cy, r, m) in ((860, 218, 22, M['org']), (900, 207, 20, M['lime'])):
        g = cyl('gear', P(cx, cy), r * MMPX, -10.0, 10.0, 'Y', 24)
        for k in range(12):
            a = 2 * math.pi * k / 12
            cut(g, gbox('gt', X(cx) - 2, X(cx) + 2, -12.0, 12.0, Z(cy) + r * MMPX - 3, Z(cy) + r * MMPX + 2) if False else None) if False else None
        parts.append(mat(bevel(g, 0.4, 1), m))
        for k in range(12):
            a = 2 * math.pi * k / 12
            tx, tz = X(cx) + (r * MMPX + 1.5) * math.cos(a), Z(cy) + (r * MMPX + 1.5) * math.sin(a)
            parts.append(mat(bevel(gbox('gt', tx - 2.0, tx + 2.0, -8.0, 8.0, tz - 2.0, tz + 2.0), 0.3, 1), m))
    for sgn in (1, -1):
        parts.append(PL([(312, 143), (705, 143), (760, 128), (765, 150), (712, 165), (312, 165)], sgn, 39.0, M['lime'], 3.0, 1.0))
        parts.append(PL([(340, 150), (470, 150), (470, 158), (340, 158)], sgn, 41.8, M['dk'], 0.6))
        parts += dstamp(['CAUTION  KEEP CLEAR OF BARREL'], 400, 154, sgn, 42.4, 105.0, M['org'])
        parts.append(PL([(346, 198), (360, 176), (374, 198)], sgn, 40.5, M['org'], 1.0, 0.2))
        parts.append(mat(bevel(cyl('bs', P(322, 182), 3.0, *yy(sgn, 36.0, 41.5), 'Y', 10), 0.3, 1), M['gry']))
        for k in range(4):
            GLOW.append(mat(gbox('led', X(790 + k * 9), X(782 + k * 9), *yy(sgn, 40.5, 41.4), Z(186), Z(178)), M['led'] if k < 3 else M['ledr']))
        parts.append(PL([(778, 174), (822, 174), (822, 190), (778, 190)], sgn, 40.0, M['dk'], 0.8))
        parts.append(mat(tube_path('cab', [Vector((X(x), sgn * 28.0, Z(y))) for x, y in ((720, 235), (760, 225), (800, 222), (840, 232))], 1.8, M['org'], 6), M['org']))
    return join('Barrel', parts)

def build_body():
    st = ostep(505, 545, 250, 300, 24.0, 6, 5, 30.0, 205, 300) + ostep(545, 600, 205, 300, 30.0, 8, 6, 30.0, 205, 300) + ostep(600, 610, 205, 300, 34.0, 9, 7, 34.0, 205, 298) + ostep(610, 690, 205, 298, 34.0, 9, 7, 34.0, 205, 298) + ostep(690, 700, 205, 298, 28.0, 8, 6, 28.0, 205, 290) + ostep(700, 800, 205, 290, 28.0, 8, 6, 24.0, 210, 250)
    b = oloft('Body', st, crown=0.75, sh=0.55)
    pocket(b, rrect(600, 260, 690, 290, 6), 30.0, depth=3.0, sides=(1, -1), ch=0.5)
    parts = [mat(b, M['lime'])]
    for sgn in (1, -1):
        parts += dstamp(['FIRST', 'TIMER'], 572, 252, sgn, 30.15, 62.0, M['wht'])
        parts.append(mat(bevel(cyl('ps', P(705, 262), 3.0, *yy(sgn, 26.0, 31.5), 'Y', 10), 0.3, 1), M['gry']))
    # white trigger guard frame
    tg = cprism('tg', cp([(693, 252), (830, 252), (830, 270), (790, 290), (760, 325), (715, 325), (700, 300)], 6), 14.0, 4.0)
    through(tg, [(712, 285), (765, 285), (752, 312), (722, 312)], ch=0.5, hw=40)
    parts.append(mat(bevel(tg, 0.6, 1), M['wht']))
    # orange rail
    rl = oloft('rail', ostep(800, 1100, 238, 270, 22.0, 5, 4), crown=0.75)
    parts.append(mat(rl, M['org']))
    for sgn in (1, -1):
        parts.append(PL([(892, 255), (908, 247), (908, 263)], sgn, 22.0, M['blu'], 0.8, 0.2))
        parts.append(PL([(905, 251), (925, 251), (925, 259), (905, 259)], sgn, 22.0, M['blu'], 0.8, 0.2))
        parts.append(PL([(838, 245), (848, 245), (842, 255), (850, 255), (836, 268), (840, 257), (832, 257)], sgn, 22.0, M['ledr'] if False else M['dk'], 0.8, 0.1))
        parts.append(mat(bevel(gbox('btn', X(980), X(948), *yy(sgn, 20.0, 25.0), Z(252), Z(236)), 0.8, 1), M['lime']))
    # pistol grip
    gp = cprism('gp', cp([(780, 300), (838, 290), (862, 375), (855, 390), (815, 392), (800, 345)], 10), 14.0, 5.0)
    parts.append(mat(bevel(gp, 0.8, 1), M['org']))
    for sgn in (1, -1):
        parts.append(PL([(808, 312), (835, 305), (848, 362), (825, 370)], sgn, 14.0, M['gry'], 1.4, 0.5))
        for y in range(318, 362, 9): parts.append(wire([(812 + (y - 312) * 0.3, y), (838 + (y - 305) * 0.2, y - 4)], sgn, 15.2, M['dk'], 0.5))
    return join('Body', parts)

def build_fore():
    f = cprism('Fore', cp([(440, 250), (500, 250), (498, 375), (490, 390), (448, 390), (440, 375)], 8), 15.0, 5.0)
    parts = [mat(bevel(f, 0.8, 1), M['org'])]
    parts.append(mat(bevel(gbox('fm', X(510), X(400), -14.0, 14.0, Z(252), Z(232)), 0.8, 1), M['gry']))
    for sgn in (1, -1):
        parts.append(PL([(470, 272), (494, 272), (494, 360), (470, 360)], sgn, 15.0, M['gry'], 1.4, 0.5))
        for y in range(280, 356, 10): parts.append(wire([(472, y), (492, y)], sgn, 16.6, M['dk'], 0.5))
        parts.append(mat(bevel(cyl('fs', P(452, 262), 3.0, *yy(sgn, 12.0, 16.5), 'Y', 10), 0.3, 1), M['gry']))
    for x in (400, 415): parts.append(mat(bevel(gbox('fb', X(x + 4), X(x), -10.0, 10.0, Z(275), Z(250)), 0.4, 1), M['blu']))
    return join('Fore', parts)

def build_stock():
    st = ostep(1060, 1075, 165, 270, 24.0, 7, 6, 28.0, 160, 275) + ostep(1075, 1140, 160, 275, 28.0, 9, 7, 28.0, 160, 300) + ostep(1140, 1150, 160, 300, 34.0, 10, 8, 34.0, 160, 305) + ostep(1150, 1245, 160, 305, 34.0, 10, 8, 37.0, 160, 340) + ostep(1245, 1255, 160, 340, 32.0, 9, 7, 32.0, 155, 345) + ostep(1255, 1310, 155, 345, 32.0, 9, 7, 28.0, 155, 345)
    s = oloft('Stock', st, crown=0.7, sh=0.55)
    through(s, [(1258, 215), (1300, 205), (1300, 315), (1258, 300)], ch=0.8, hw=60)
    pocket(s, rrect(1155, 180, 1230, 205, 6), 35.5, depth=3.0, sides=(1, -1), ch=0.5)
    parts = [mat(s, M['lime'])]
    for sgn in (1, -1):
        parts += dstamp(['JR-02'], 1192, 228, sgn, 35.3, 82.0, M['wht'])
        parts.append(PL([(1150, 240), (1235, 240), (1235, 244), (1150, 244)], sgn, 35.8, M['wht'], 0.6, 0.1))
        fr = cprism('fr', cp([(1245, 160), (1318, 160), (1318, 345), (1245, 345), (1245, 160)], 6), 3.0, 1.0, sgn * 32.5)
        through(fr, [(1258, 215), (1300, 205), (1300, 315), (1258, 300)], ch=0.4, hw=60)
        parts.append(mat(bevel(fr, 0.4, 1), M['wht']))
        parts.append(PL([(1100, 210), (1115, 210), (1115, 222), (1100, 222)], sgn, 28.2, M['org'], 0.8))
    bp = oloft('bp', ostep(1310, 1356, 150, 348, 36.0, 9, 7, 30.0, 158, 340), crown=0.72)
    parts.append(mat(bp, M['org']))
    for y in range(175, 330, 18): parts.append(mat(bevel(gbox('bpr', X(1358), X(1350), -24.0, 24.0, Z(y + 6), Z(y)), 0.3, 1), M['org']))
    return join('Stock', parts)

def build_optic():
    o = plathe('Optic', [(X(758), 0), (X(758), 24.0), (X(770), 26.0), (X(850), 26.0), (X(860), 20.0), (X(890), 20.0), (X(890), 0)], 24, Z(103))
    parts = [mat(bevel(o, 0.5, 1), M['lime'])]
    for x in (815, 845): parts.append(ring(x, x + 8, 27.0, 103, M['org']))
    parts.append(mat(plathe('oe', [(X(886), 0), (X(886), 20.5), (X(905), 20.5), (X(905), 0)], 24, Z(103)), M['org']))
    parts.append(mat(plathe('ol', [(X(756), 0), (X(756), 21.0), (X(760), 21.0), (X(760), 0)], 24, Z(103)), M['blu']))
    for x in range(864, 886, 5): parts.append(ring(x, x + 2, 21.2, 103, M['gry']))
    parts.append(mat(bevel(gbox('ot', X(820), X(770), -10.0, 10.0, Z(80), Z(72)), 0.5, 1), M['lime']))
    mt = cprism('mt', cp([(720, 133), (770, 130), (860, 130), (860, 160), (840, 160), (835, 140), (785, 140), (775, 160), (760, 160), (720, 140)], 4), 14.0, 3.0)
    through(mt, rrect(745, 133, 770, 139, 2), ch=0.4, hw=30)
    through(mt, rrect(795, 132, 828, 137, 2), ch=0.4, hw=30)
    parts.append(mat(bevel(mt, 0.5, 1), M['org']))
    for x in (790, 835): parts.append(mat(bevel(gbox('ms', X(x + 10), X(x), -10.0, 10.0, Z(132), Z(127)), 0.4, 1), M['org']))
    return join('Optic', parts)
TRG = [(750, 250), (762, 250), (766, 298), (754, 305), (748, 300), (756, 292)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Body'] = build_body(); O['Fore'] = build_fore(); O['Stock'] = build_stock(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['org'])
    O['GlowLed'] = join('GlowLed', GLOW)
    rs = 48 * MMPX
    tint = []
    for a, b in ((390, 722), (758, 1052)):
        tint.append(mat(plathe('OpticTint', [(X(a), rs - 7.0), (X(a), rs - 5.8), (X(b), rs - 5.8), (X(b), rs - 7.0)], 40, Z(191)), M['clr']))
    O['OpticTint'] = join('OpticTint', tint)
    lab = []
    for sgn in (1, -1): lab += dstamp(['FORCEGRID'], 1015, 180, sgn, 33.6, 52.0, M['wht'])
    O['Decal'] = join('Decal', lab)
    # ref top view: barrel shell is an upright oval (~60 mm wide vs 82 mm tall) - squeeze the barrel group sideways
    import mathutils
    for n in ('Barrel', 'GlowLed', 'OpticTint', 'Decal'):
        ob = O[n]; ob.data.transform(mathutils.Matrix.Diagonal((1.0, 0.8, 1.0, 1.0))); ob.location.y *= 0.8
    # clear-blue side pods at the receiver (ref top + front views): oval shells bulging past the barrel, orange knob on each
    pods = []
    for sgn in (1, -1):
        for a, b, r0, zc in ((735, 1050, 15.0, 203), (980, 1045, 11.0, 178)):
            pr = [(X(a), 0), (X(a), r0 * 0.6), (X(a + 12), r0), (X(b - 12), r0), (X(b), r0 * 0.6), (X(b), 0)]
            o = plathe('pod', pr, 20, Z(zc)); o.data.transform(mathutils.Matrix.Translation((0, sgn * 33.0, 0)))
            pods.append(mat(bevel(o, 0.4, 1), M['clr']))
        k = plathe('knob', [(X(796), 0), (X(796), 7.0), (X(814), 7.0), (X(814), 0)], 16, Z(200)); k.data.transform(mathutils.Matrix.Translation((0, sgn * 45.0, 0)))
        pods.append(mat(bevel(k, 0.5, 1), M['org']))
    O['Pods'] = join('Pods', pods)
    tri_report(O)
    par = {n: 'Barrel' for n in O if n != 'Barrel'}
    return finish(O, 'Rifle', par, {'Trigger': P3(755, 272)})

run(build_all, 'ttr')
