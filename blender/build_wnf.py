# WONDERFOUL - "AO4-5" suppressed compact SMG (worn gunmetal, tan cerakote, orange accents, knurled can).
# Near-level side photo. Part analysis (wnf_grid / wnf_z1):
#  suppressor: fat can 10-605 (r 92 px, bore centre py 305): steel front cap 10-60 with a ringed bore, tan body 60-465 with
#    two rows of angled vent windows, screwed raised panels, knurled rear sleeve 465-600 between copper rings.
#  front block: 600-700 with a folding front sight 630-690, sling loop 600-640, tan lower guard 650-760.
#  receiver: worn gunmetal receiver 690-1000 (py 160-345) with "AO4-5" stamps, L/R selector plate 780-860, emblem,
#    angled panel seams; orange rear upper 1000-1210 with a charging slot + handle 990-1140, rear rail 1115-1200.
#  optic: compact prism optic 770-1000 (py 40-160) with a hooded front bell, top knob, side button pad, mount.
#  lower: forward-raked front grip 710-890 with panels, trigger guard 900-1000, mag-in-grip 985-1110 with a long mag
#    1000-1095 down to py 715.
#  stock: folded skeleton stock 1210-1360 with an orange butt brace.
# 1350 px ~ 715 mm -> 0.53 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'wnf', 'assets_leg_wnf', 'wnf.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 10, 305, 0.53
C0 = (-0.36, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 0.85, C0[1] + dy * 0.85, C0[2] + dz * 0.85)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Can', 'Receiver', 'Optic'], 'lower': ['Lower', 'Trigger', 'Mag'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'weave.py'), encoding='utf8').read())

def materials():
    base_materials()
    M['gm'] = wornH('wnf_gm', '#4a4a48', '#3e3e3c', metal=0.8, rough=0.42, wear='#a8a8a0', edge=0.7, scratch=0.7, dirt=0.4, seed=12801)
    M['tan'] = wornH('wnf_tan', '#a08a6a', '#8e7a5c', metal=0.2, rough=0.5, wear='#d8c8a8', edge=0.6, scratch=0.5, dirt=0.3, seed=12802)
    M['org'] = wornH('wnf_org', '#c87828', '#b06820', metal=0.2, rough=0.45, wear='#f0b870', edge=0.6, scratch=0.5, seed=12803)
    M['stl'] = wornH('wnf_stl', '#6a6c70', '#5a5c60', metal=1.0, rough=0.32, wear='#c0c2c8', edge=0.6, scratch=0.6, seed=12804)
    M['cu'] = wornH('wnf_cu', '#b86a38', '#9a5428', metal=1.0, rough=0.3, wear='#f0b088', edge=0.5, seed=12805)
    M['dk'] = wornH('wnf_dk', '#222224', '#1a1a1c', metal=0.3, rough=0.6, wear='#55555a', edge=0.5, seed=12806)
    M['knr'] = wornH('wnf_knurl', '#2a2a2e', '#222226', metal=0.7, rough=0.45, wear='#9a9aa2', edge=0.6, seed=12811)
    add_weave(M['knr'], 1.3, '#6a6a72', 0.7, bump=0.9)
    M['lens'] = wornH('wnf_lens', '#202840', '#182030', metal=0.6, rough=0.05, wear='#405070', edge=0.2, seed=12807)

def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=80): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.4, n=3): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def ring(a, b, r, zc, m, seg=32): return mat(bevel(plathe('rg', [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], seg, Z(zc)), 0.4, 1), m)
def surf(r, py, zc=305): dz = (zc - py) * MMPX; return math.sqrt(max(r * r - dz * dz, 1.0))

def build_can():
    rc = 88 * MMPX
    c = plathe('Can', [(X(58), rc - 4), (X(58), rc - 2), (X(64), rc), (X(465), rc), (X(465), rc - 4)], 12, Z(305))
    for (a, b2, ya, yb) in ((195, 225, 225, 262), (232, 262, 222, 262), (270, 300, 225, 262)):
        through(c, [(a + 6, ya), (b2, ya), (b2 - 6, yb), (a, yb)], ch=0.6, hw=30) if False else None
        for sgn in (1, -1): cut(c, _flat_prism('vw', PP([(a + 6, ya), (b2, ya), (b2 - 6, yb), (a, yb)]), 'Y', sgn * 2.0, sgn * (rc + 10)))
    for (a, b2, ya, yb) in ((190, 220, 345, 388), (228, 258, 345, 392), (268, 298, 345, 392)):
        for sgn in (1, -1): cut(c, _flat_prism('vw2', PP([(a, ya), (b2 - 6, ya), (b2, yb), (a + 6, yb)]), 'Y', sgn * 2.0, sgn * (rc + 10)))
    parts = [mat(bevel(c, 0.5, 1), M['tan'])]
    # baffle stack inside the hollow can, seen through the vent windows
    parts.append(mat(plathe('bcore', [(X(58), 0), (X(58), 10.5), (X(465), 10.5), (X(465), 0)], 20, Z(305)), M['dk']))
    for x in range(75, 455, 22):
        parts.append(mat(plathe('bf', [(X(x), 10.0), (X(x), rc - 3.6), (X(x + 3), rc - 3.6), (X(x + 15), 10.0)], 32, Z(305)), M['stl']))
    fc = plathe('fc', [(X(10), 0), (X(10), rc - 8), (X(18), rc), (X(60), rc), (X(62), rc - 3), (X(62), 0)], 12, Z(305))
    cut(fc, plathe('fcb', [(X(4), 0), (X(4), 9.0), (X(30), 9.0), (X(30), 0)], 24, Z(305)))
    parts.append(mat(bevel(fc, 0.5, 1), M['stl']))
    for x in (22, 34): parts.append(mat(bevel(plathe('fr', [(X(x - 1), rc - 26), (X(x - 1), rc - 18), (X(x + 2), rc - 18), (X(x + 2), rc - 26)], 32, Z(305)), 0.3, 1), M['stl']) if False else ring(x, x + 3, rc + 0.8, 305, M['stl']))
    parts.append(mat(plathe('fcd', [(X(28), 0), (X(28), 9.2), (X(31), 9.2), (X(31), 0)], 24, Z(305)), M['dk']))
    kn = plathe('kn', [(X(465), 0), (X(465), rc - 2), (X(600), rc - 2), (X(600), 0)], 12, Z(305))
    parts.append(mat(kn, M['knr']))
    for k in range(14):
        a = 2 * math.pi * k / 14
        for x in range(470, 596, 12):
            parts.append(mat(bevel(gbox('kd', X(x + 9), X(x), -2.2, 2.2, -1.2, 1.2), 0.3, 1), M['dk']) if False else None) if False else None
    for x in (500, 560): parts.append(ring(x, x + 3, rc - 1.0, 305, M['dk'], 40))
    for x in (458, 596): parts.append(ring(x, x + 8, rc + 1.4, 305, M['cu'], 40))
    for sgn in (1, -1):
        # raised top/bottom panels with screws
        for (xa, xb) in ((60, 185), (308, 350)):
            parts.append(mat(bevel(cprism('rp', cp([(xa, 228), (xb, 228), (xb + 10, 245), (xb, 262), (xa, 262)], 4), 2.0, 0.6, sgn * surf(rc, 245)), 0.2, 1), M['stl']))
        for (xa, xb) in ((60, 180), (306, 440)):
            parts.append(mat(bevel(cprism('rp2', cp([(xa, 338), (xb, 338), (xb + 10, 352), (xb, 368), (xa, 368)], 4), 2.0, 0.6, sgn * surf(rc, 353)), 0.2, 1), M['stl']))
        for (x, y) in ((110, 305), (260, 298), (395, 288), (450, 330), (180, 355), (325, 345)):
            parts.append(mat(bevel(cyl('cs', P(x, y), 4.5, *yy(sgn, surf(rc, y) - 3.0, surf(rc, y) + 1.4), 'Y', 14), 0.3, 1), M['stl']))
        parts.append(wire([(64, 282), (330, 282), (360, 268)], sgn, surf(rc, 282), M['dk'], 0.6))
    return join('Can', parts)

def build_receiver():
    st = ostep(600, 620, 165, 345, 22.0, 7, 5, 26.0, 160, 350) + ostep(620, 700, 160, 350, 26.0, 11, 8, 26.0, 160, 345) + ostep(700, 715, 160, 345, 24.0, 11, 8, 24.0, 160, 345) + ostep(715, 990, 160, 345, 24.0, 11, 8, 24.0, 160, 345) + ostep(990, 1005, 160, 345, 26.0, 11, 8, 26.0, 160, 300) + ostep(1005, 1200, 160, 300, 26.0, 11, 8, 22.0, 185, 300)
    r = oloft('Receiver', st, crown=0.66, sh=0.5)
    pocket(r, rrect(985, 205, 1150, 245, 8), 26.0, depth=8.0, sides=(1,), ch=0.6)
    for x in range(720, 980, 40):
        for sg in (1, -1): cut(r, gbox('rg', X(x + 4), X(x), sg * 21.5, sg * 40.0, Z(345), Z(300)))
    parts = [mat(r, M['gm'])]
    parts.append(mat(bevel(gbox('ch', X(1140), X(1040), 18.0, 30.0, Z(240), Z(214)), 0.6, 1), M['stl']))
    parts.append(mat(bevel(cyl('chk', P(1000, 228), 6.0, 18.0, 32.0, 'Y', 14), 0.5, 1), M['dk']))
    for sgn in (1, -1):
        parts.append(PL([(1000, 165), (1205, 165), (1205, 230), (1160, 230), (1150, 205), (1000, 205)], sgn, 26.0, M['org'], 2.4, 1.7))
        parts.append(PL([(650, 300), (760, 300), (760, 345), (650, 345)], sgn, 26.0, M['tan'], 2.4, 1.7))
        parts.append(PL([(700, 200), (830, 200), (860, 230), (860, 250), (700, 250)], sgn, 24.0, M['gm'], 2.0, 1.4))
        parts.append(PL([(780, 255), (860, 255), (860, 325), (780, 325)], sgn, 24.0, M['dk'], 2.0, 1.4))
        for x in (800, 840): parts.append(mat(bevel(cyl('sel', P(x, 295), 8.0, *yy(sgn, 24.5, 27.5), 'Y', 16), 0.5, 1), M['gm']))
        parts += dstamp(['AO4-5'], 800, 215, sgn, 26.0, 40.0, M['tan'])
        parts += dstamp(['AO4-5'], 975, 290, sgn, 24.2, 38.0, M['tan'])
        parts.append(PL([(940, 255), (975, 255), (958, 295)], sgn, 24.0, M['org'], 0.8, 0.2))
        parts.append(PL([(880, 240), (950, 210), (965, 222), (895, 255)], sgn, 24.0, M['gm'], 2.0, 1.4))
        for (x, y) in ((765, 238), (1175, 180), (640, 270)): parts.append(mat(bevel(cyl('rs', P(x, y), 4.0, *yy(sgn, 20.0, 27.6), 'Y', 12), 0.3, 1), M['stl']))
    # front sight
    fs = cprism('fs', cp([(630, 126), (688, 126), (695, 170), (625, 170)], 4), 12.0, 4.5)
    parts.append(mat(bevel(fs, 0.4, 1), M['tan']))
    parts.append(mat(bevel(gbox('fsp', X(668), X(648), -4.0, 4.0, Z(128), Z(116)), 0.3, 1), M['tan']))
    # rail on top
    rl = oloft('rl', ostep(700, 1000, 152, 162, 14.0, 3, 1), crown=0.8)
    for x in range(710, 995, 14): cut(rl, gbox('rt', X(x + 7), X(x), -20.0, 20.0, Z(156), Z(150)))
    parts.append(mat(rl, M['dk']))
    rr = oloft('rr', ostep(1115, 1200, 143, 182, 14.0, 3, 1), crown=0.8)
    for x in range(1120, 1195, 14): cut(rr, gbox('rt2', X(x + 7), X(x), -20.0, 20.0, Z(148), Z(141)))
    parts.append(mat(rr, M['dk']))
    parts.append(mat(bevel(cyl('kb', P(1058, 145), 9.0, -9.0, 9.0, 'Z', 16), 0.4, 1), M['dk']) if False else mat(bevel(plathe('kb', [(X(1040), 0), (X(1040), 8.0), (X(1075), 8.0), (X(1075), 0)], 16, Z(150)), 0.4, 1), M['dk']))
    # sling loop
    parts.append(mat(tube_path('sl', [Vector((X(x), 0.0, Z(y))) for x, y in ((610, 350), (604, 380), (618, 404), (635, 380), (628, 350))], 2.0, M['stl'], 8), M['stl']))
    return join('Receiver', parts)

def build_optic():
    o = plathe('Optic', [(X(770), 0), (X(770), 26.0), (X(775), 27.5), (X(860), 27.5), (X(866), 21.0), (X(980), 21.0), (X(1000), 17.0), (X(1000), 0)], 32, Z(92))
    cut(o, plathe('oh', [(X(765), 0), (X(765), 20.0), (X(800), 20.0), (X(800), 0)], 28, Z(92)))
    parts = [mat(bevel(o, 0.4, 1), M['gm'])]
    parts.append(mat(plathe('ol', [(X(796), 0), (X(796), 20.2), (X(800), 20.2), (X(800), 0)], 28, Z(92)), M['lens']))
    parts.append(mat(plathe('orl', [(X(998), 0), (X(998), 14.0), (X(1003), 14.0), (X(1003), 0)], 24, Z(92)), M['lens']))
    for x in (840, 940): parts.append(ring(x, x + 10, 22.5 if x > 860 else 28.8, 92, M['dk']))
    parts.append(mat(bevel(plathe('okn', [(X(950), 0), (X(950), 8.0), (X(972), 8.0), (X(972), 0)], 16, Z(50)), 0.4, 1), M['dk']) if False else mat(bevel(gbox('okn', X(972), X(950), -8.0, 8.0, Z(60), Z(45)), 0.4, 1), M['dk']))
    for sgn in (1, -1):
        parts.append(mat(bevel(gbox('obp', X(945), X(905), *yy(sgn, 17.0, 24.0), Z(108), Z(86)), 0.5, 1), M['dk']))
        for y in (92, 100): parts.append(mat(bevel(gbox('obr', X(940), X(910), *yy(sgn, 23.5, 24.6), Z(y + 2), Z(y)), 0.2, 1), M['stl']))
    mt = oloft('om', ostep(840, 940, 118, 155, 16.0, 4, 2), crown=0.8)
    through(mt, rrect(862, 125, 918, 142, 5), ch=0.4, hw=30)
    parts.append(mat(mt, M['gm']))
    for x in (860, 925):
        for sgn in (1, -1): parts.append(mat(bevel(cyl('oms', P(x, 147), 3.0, *yy(sgn, 14.0, 17.5), 'Y', 10), 0.3, 1), M['stl']))
    return join('Optic', parts)

def build_lower():
    fg = cprism('Lower', cp([(715, 345), (790, 345), (820, 380), (888, 500), (890, 520), (815, 570), (790, 560), (745, 440), (712, 380)], 12), 15.0, 7.0)
    parts = [mat(bevel(fg, 0.8, 1), M['dk'])]
    for sgn in (1, -1):
        parts.append(PL([(760, 400), (810, 395), (860, 495), (825, 530)], sgn, 15.0, M['gm'], 1.4, 0.5))
        for y in range(410, 520, 12): parts.append(wire([(764 + (y - 400) * 0.45, y), (812 + (y - 395) * 0.45, y - 3)], sgn, 16.5, M['dk'], 0.4))
        parts.append(mat(bevel(cyl('gs', P(852, 490), 3.0, *yy(sgn, 13.0, 16.5), 'Y', 10), 0.3, 1), M['stl']))
    # trigger guard + mag-in-grip
    tg = cprism('tg', cp([(880, 345), (1110, 345), (1110, 500), (985, 500), (985, 410), (905, 412), (880, 380)], 10), 16.0, 6.5)
    through(tg, [(905, 350), (985, 350), (985, 395), (945, 400), (912, 392)] if False else rrect(905, 350, 980, 398, 22), ch=0.6, hw=30)
    parts.append(mat(bevel(tg, 0.6, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(1000, 420), (1100, 420), (1100, 492), (1000, 492)], sgn, 16.0, M['dk'], 1.4, 0.5))
        parts.append(mat(bevel(cyl('ps', P(1025, 385), 5.0, *yy(sgn, 13.0, 17.8), 'Y', 14), 0.4, 1), M['stl']))
        parts.append(mat(bevel(cyl('ps2', P(1092, 465), 3.0, *yy(sgn, 13.0, 17.8), 'Y', 12), 0.3, 1), M['stl']))
    return join('Lower', parts)

def build_mag():
    m = cprism('Mag', cp([(1000, 495), (1095, 495), (1092, 700), (1085, 712), (1005, 712), (1000, 700)], 6), 12.0, 4.8)
    parts = [mat(bevel(m, 0.5, 1), M['dk'])]
    parts.append(mat(bevel(cprism('mb', cp([(998, 685), (1092, 685), (1090, 715), (1000, 715)], 4), 14.0, 3.0), 0.4, 1), M['tan']))
    for sgn in (1, -1):
        for (a, b2) in ((1015, 1040), (1055, 1080)): parts.append(PL([(a, 520), (b2, 520), (b2, 670), (a, 670)], sgn, 12.0, M['gm'], 1.0, 0.3))
        parts.append(PL([(1030, 625), (1045, 645), (1060, 625), (1060, 640), (1045, 660), (1030, 640)], sgn, 13.0, M['stl'], 0.6, 0.1))
    return join('Mag', parts)

def build_stock():
    s = cprism('Stock', cp([(1200, 190), (1330, 190), (1355, 215), (1360, 300), (1340, 390), (1300, 390), (1290, 330), (1210, 330), (1200, 300)], 8), 14.0, 6.5)
    through(s, rrect(1225, 300, 1290, 322, 8), ch=0.6, hw=30)
    through(s, [(1300, 330), (1335, 315), (1325, 375), (1305, 375)], ch=0.6, hw=30)
    parts = [mat(bevel(s, 0.6, 1), M['gm'])]
    for sgn in (1, -1):
        parts.append(PL([(1290, 230), (1345, 230), (1352, 300), (1340, 385), (1302, 385), (1295, 330)], sgn, 14.0, M['org'], 2.0, 0.8))
        parts.append(PL([(1215, 240), (1285, 240), (1285, 285), (1215, 285)], sgn, 14.0, M['dk'], 1.4, 0.5))
        parts.append(mat(bevel(cyl('sp', P(1340, 240), 4.5, *yy(sgn, 12.0, 16.5), 'Y', 14), 0.3, 1), M['stl']))
    return join('Stock', parts)
TRG = [(940, 338), (952, 338), (955, 380), (945, 392), (938, 388), (946, 375)]

def build_all():
    materials()
    O = {}
    O['Can'] = build_can(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Lower'] = build_lower()
    O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(945, 350), 'Mag': P3(1045, 495)})

run(build_all, 'wnf')
