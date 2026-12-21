# MARKSMAN'S MOST VALUABLE - crimson DMR: faceted iridescent crystal suppressor, gunmetal gas block + gas tube over the barrel,
# crimson receiver with carbon lower panels and an exposed violet/cyan energy conduit, top rail with crimson scope (holo lens rings),
# NEXUS-style stamp plate, carbon pistol grip with crimson web, thumbhole skeleton stock with carbon cheek riser, translucent mag with
# glowing rounds forward of the grip (the mag well sits under the rear receiver like a bullpup-leaning DMR).
# Part research (designated marksman rifle, gas-operated): barrel -> gas block with a gas tube running back over the barrel into the
# receiver (AK/SVD layout), handguard around both, receiver with top rail for the optic mount (rings + clamp screws), detachable box
# magazine in a well, thumbhole stock with adjustable cheek riser and butt pad; suppressor threaded onto the muzzle. All connected.
# Ref: Legendary Grade/Marksman's Most Valuable.jpg (faces left, levelled shear 0.06). 1310 px ~ 1100 mm -> 0.84 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'mmv', 'assets_leg_mmv', 'mmv.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 25, 258, 0.84
C0 = (-0.55, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.4, 1.7, 0.55), C0),
         'q_front_hi': (rel(1.4, 1.2, 0.95), C0), 'q_rear_hi': (rel(-1.4, 1.2, 0.95), C0),
         'q_front_low': (rel(1.4, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.4, -1.4, 0.5), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.6), C0), 'under': (rel(0.0, 0.001, -2.6), C0)}
GROUPS = {'upper': ['Barrel', 'Suppressor', 'Receiver', 'Optic'], 'lower': ['Grip', 'Magazine', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['red'] = wornH('mmv_red', '#7a1a28', '#6a1420', metal=0.9, rough=0.2, wear='#d07080', edge=0.6, patch=0.4, scratch=0.3, seed=10401)
    M['gm'] = wornH('mmv_gm', '#5a5c62', '#4a4c52', metal=1.0, rough=0.28, wear='#b0b4ba', edge=0.6, patch=0.4, scratch=0.4, seed=10402)
    M['carb'] = wornH('mmv_carb', '#1c1c20', '#26262a', metal=0.3, rough=0.45, wear='#505058', edge=0.4, seed=10403)
    M['iri'] = wornH('mmv_iri', '#8a7aa8', '#6a8aa8', metal=1.0, rough=0.12, wear='#e0d0f0', edge=0.5, patch=0.6, seed=10404)
    M['dk'] = wornH('mmv_dk', '#141418', '#101014', metal=0.7, rough=0.4, wear='#50505a', edge=0.7, seed=10405)
    M['glass'] = wornH('mmv_gl', '#6a6a90', '#5a6a88', metal=0.2, rough=0.1, wear='#c0c0e0', edge=0.2, seed=10406)
    M['brass'] = wornH('mmv_br', '#c08a50', '#b07a40', metal=1.0, rough=0.25, wear='#f0c890', edge=0.4, seed=10407)
    M['sil'] = wornH('mmv_sil', '#c8ccd2', '#b8bcc2', metal=1.0, rough=0.25, wear='#ffffff', edge=0.4, seed=10408)
    energy('vio', '#a060ff', 2.4)

GLOW = []
BZ = 258
def ring(name, a, b, r, zr, m, segs=24):
    return mat(plathe(name, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(zr)), m)
def build_barrel():
    parts = [ring('Barrel', 340, 600, 9.0, BZ, M['gm'])]
    gb = cprism('gblock', cp([(385, 200), (440, 200), (440, 280), (385, 280)], 4), 13.0, 4.0)
    parts.append(mat(bevel(gb, 0.4, 1), M['gm']))
    parts.append(ring('gtube', 440, 590, 9.0, 213, M['gm']))
    for x in (450, 520): parts.append(ring('gr', x, x + 10, 10.5, 213, M['dk']))
    parts.append(ring('thr', 340, 380, 12.0, BZ, M['gm']))
    for x in range(345, 375, 7): parts.append(ring('tr', x, x + 3, 13.0, BZ, M['dk']))
    fs = cprism('fsp', cp([(375, 280), (395, 280), (392, 295), (370, 295)], 2), 4.0, 1.0)
    parts.append(mat(bevel(fs, 0.2, 1), M['gm']))
    for x in (395, 425): parts.append(mat(cyl('pin', P(x, 240), 3.0, -14.5, 14.5, 'Y', 8), M['dk']))
    parts.append(ring('col', 570, 600, 16.0, 235, M['red']))
    return join('Barrel', parts)
def build_suppressor():
    prof = [(X(25), 0), (X(25), 22.0), (X(35), 30.0), (X(150), 30.0), (X(165), 27.0), (X(180), 30.0), (X(240), 30.0), (X(250), 26.0),
            (X(262), 31.0), (X(345), 29.0), (X(352), 22.0), (X(352), 0)]
    s = plathe('Suppressor', prof, 8, Z(BZ))
    cut(s, plathe('bore', [(X(20), 0), (X(20), 8.0), (X(60), 8.0), (X(60), 0)], 12, Z(BZ)))
    parts = [mat(bevel(s, 0.8, 1), M['iri'])]
    for (a, b) in ((240, 250), (255, 262)): parts.append(ring('sr', a, b, 31.5, BZ, M['sil'], 16))
    GLOW.append(ring('sg', 250, 255, 30.5, BZ, M['vio'], 16))
    GLOW.append(ring('sg2', 300, 340, 25.0, BZ, M['vio'], 16))
    return join('Suppressor', parts)
REC = [(580, 195), (740, 192), (1060, 200), (1100, 230), (1100, 300), (1010, 320), (900, 315), (740, 335), (640, 345), (590, 320)]
def build_receiver():
    r = cprism('Receiver', cp(REC, 10), 13.0, 8.0)
    parts = [mat(bevel(r, 1.5, 1), M['red'])]
    hb = sband('hb', cp(REC, 10), 17.0, 9.0, 200, 270)
    for x in range(780, 1060, 28): pocket(hb, rrect(x, 205, x + 10, 222, 3), 17.0, depth=2.0, sides=(1, -1), ch=0.3)
    parts.append(mat(bevel(hb, 2.0, 1), M['red']))
    lb = sband('lb', cp([(600, 270), (900, 270), (900, 330), (740, 335), (640, 345), (600, 320)], 8), 15.0, 7.0, 275, 345)
    parts.append(mat(bevel(lb, 1.5, 1), M['carb']))
    for sgn in (1, -1):
        parts.append(mat(tube_path('cond', [Vector((X(x), sgn * 17.5, Z(y))) for x, y in ((640, 240), (760, 240), (800, 270), (1060, 268), (1110, 260), (1160, 265), (1185, 290))], 3.0, M['vio'], 8), M['vio']))
        parts.append(mat(tube_path('cnd2', [Vector((X(x), sgn * 15.5, Z(y))) for x, y in ((640, 240), (760, 240), (800, 270), (1060, 268), (1100, 262))], 4.5, M['gm'], 8), M['gm']))
        for x in (640, 700): parts.append(mat(gbox('cl', X(x + 30), X(x), *yy(sgn, 16.5, 19.5), Z(246), Z(234)), M['gm']))
        np_ = cprism('np', cp([(975, 215), (1045, 215), (1045, 238), (975, 238)], 4), 1.4, 0.5, sgn * 17.0)
        parts.append(mat(bevel(np_, 0.2, 1), M['sil']))
        parts += dstamp(['NEXUS', 'INDUSTRIES'], 1010, 225, sgn, 18.0, 25.0, M['red'])
        parts += dstamp(['MMV DMR // .338 ARC'], 830, 212, sgn, 17.0, 50.0, M['sil'])
        dp = cprism('dp', cp([(965, 295), (1005, 295), (1005, 318), (965, 318)], 3), 1.2, 0.4, sgn * 13.0)
        parts.append(mat(bevel(dp, 0.2, 1), M['dk']))
        GLOW.append(mat(gbox('dpg', X(998), X(972), *yy(sgn, 14.0, 14.6), Z(312), Z(302)), M['vio']))
        parts += dscrews([(615, 230), (1080, 240), (870, 245)], sgn, 17.0, 2.0, M['gm'], 0.5)
        sel = cprism('sel', cp([(930, 300), (965, 296), (968, 304), (932, 308)], 2), 1.2, 0.4, sgn * 13.5)
        parts.append(mat(bevel(sel, 0.2, 1), M['gm']))
    tg = cprism('tg', cp([(940, 315), (1020, 315), (1015, 360), (955, 360), (945, 345), (1005, 348), (1008, 325), (940, 325)], 3), 5.0, 1.0)
    parts.append(mat(bevel(tg, 0.2, 1), M['gm']))
    rail = cprism('rail', cp([(735, 182), (1055, 186), (1055, 200), (735, 196)], 2), 11.0, 2.0)
    parts.append(mat(bevel(rail, 0.2, 1), M['red']))
    for x in range(745, 1050, 18): parts.append(mat(gbox('rt', X(x + 9), X(x), -11.5, 11.5, Z(188), Z(180)), M['dk']))
    return join('Receiver', parts)
def build_optic():
    parts = [mat(plathe('Optic', [(X(820), 0), (X(820), 22.0), (X(840), 27.0), (X(1000), 27.0), (X(1015), 30.0), (X(1030), 30.0), (X(1030), 0)], 24, Z(145)), M['red'])]
    parts.append(ring('ep', 1000, 1030, 32.0, 145, M['dk']))
    parts.append(ring('ob', 800, 822, 30.0, 145, M['gm']))
    for (a, b, r) in ((775, 785, 34.0), (790, 798, 31.0)): parts.append(ring('holo', a, b, r, 145, M['glass']))
    parts.append(mat(gbox('hb', X(800), X(770), -3.0, 3.0, Z(150), Z(140)), M['gm']))
    GLOW.append(ring('hg', 785, 790, 20.0, 145, M['vio']))
    for x in (850, 960):
        mt = cprism('mt', cp([(x, 165), (x + 40, 165), (x + 45, 185), (x - 5, 185)], 3), 12.0, 3.0)
        parts.append(mat(bevel(mt, 0.3, 1), M['dk']))
        for sgn in (1, -1): parts.append(mat(cyl('ms', P(x + 20, 175), 3.0, *yy(sgn, 11.5, 14.0), 'Y', 6), M['gm']))
    for sgn in (1, -1):
        dp = cprism('odp', cp([(880, 128), (960, 128), (960, 158), (880, 158)], 4), 1.2, 0.4, sgn * 25.5)
        parts.append(mat(bevel(dp, 0.2, 1), M['dk']))
        GLOW.append(mat(gbox('og', X(950), X(890), *yy(sgn, 26.0, 26.8), Z(146), Z(140)), M['vio']))
    parts.append(mat(cyl('turr', P(940, 110), 9.0, -9.0, 9.0, 'Z', 12) if False else plathe('tu', [(X(930), 0), (X(930), 9.0), (X(950), 9.0), (X(950), 0)], 12, Z(112)), M['dk']))
    return join('Optic', parts)
GRIP = [(1030, 310), (1110, 320), (1120, 400), (1090, 450), (1040, 450), (1030, 400)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 14.0, 8.0)
    parts = [mat(bevel(g, 1.5, 1), M['red'])]
    for sgn in (1, -1): parts.append(dknurl(1040, 1100, 340, 440, sgn, 14.0, 12, M['carb'], vertical=False))
    return join('Grip', parts)
def build_mag():
    m = cprism('Magazine', cp([(1095, 400), (1150, 395), (1210, 410), (1160, 545), (1110, 555), (1065, 525)], 6), 13.0, 5.0)
    parts = [mat(bevel(m, 1.5, 1), M['glass'])]
    for k in range(6):
        x = 1112 - k * 4; y = 420 + k * 20
        parts.append(mat(cyl('rnd', P(x, y), 6.0, -10.0, 10.0, 'Y', 8) if False else gbox('rnd', X(x + 40), X(x + 5), -9.0, 9.0, Z(y + 8), Z(y)), M['brass']))
        GLOW.append(mat(gbox('rg', X(x + 30), X(x + 18), -9.5, 9.5, Z(y + 7), Z(y + 1)), M['vio']))
    bp = cprism('mbp', cp([(1060, 520), (1110, 550), (1105, 565), (1055, 535)], 3), 14.0, 3.0)
    parts.append(mat(bevel(bp, 0.3, 1), M['gm']))
    return join('Magazine', parts)
STOCK = [(1100, 230), (1160, 220), (1290, 240), (1335, 290), (1335, 420), (1200, 465), (1110, 455), (1120, 330)]
def build_stock():
    s = cprism('Stock', cp(STOCK, 10), 12.0, 7.0)
    through(s, rrect(1255, 275, 1302, 355, 18), ch=0.6, hw=30)
    through(s, rrect(1140, 300, 1225, 345, 18), ch=0.6, hw=30)
    parts = [mat(bevel(s, 1.5, 1), M['red'])]
    sb = sband('sb', cp(STOCK, 10), 16.0, 8.0, 360, 445)
    parts.append(mat(bevel(sb, 1.5, 1), M['red']))
    ck = cprism('cheek', cp([(1160, 215), (1280, 215), (1290, 245), (1165, 248)], 8), 15.0, 6.0)
    parts.append(mat(bevel(ck, 1.0, 1), M['carb']))
    parts.append(mat(cyl('ckn', P(1185, 232), 12.0, -16.0, 16.0, 'Y', 12), M['gm']))
    pad = cprism('pad', cp([(1325, 280), (1345, 285), (1345, 420), (1325, 425)], 3), 13.0, 3.0)
    parts.append(mat(bevel(pad, 0.4, 1), M['dk']))
    for sgn in (1, -1):
        ip = cprism('sip', cp([(1050, 360), (1140, 360), (1170, 420), (1080, 440)], 6), 1.4, 0.5, sgn * 16.0)
        parts.append(mat(bevel(ip, 0.2, 1), M['carb']))
        dp = cprism('sdp', cp([(1260, 368), (1315, 368), (1315, 382), (1260, 382)], 2), 1.0, 0.3, sgn * 16.0)
        parts.append(mat(bevel(dp, 0.1, 1), M['dk']))
        parts += dstamp(['CUSTOM', 'GRADE ONE'], 1200, 350, sgn, 12.0, 30.0, M['sil'])
        for y in range(380, 440, 12): parts.append(mat(gbox('sr', X(1320), X(1240), *yy(sgn, 15.0, 16.8), Z(y + 4), Z(y)), M['dk']))
    return join('Stock', parts)
TRG = [(975, 318), (987, 318), (990, 350), (977, 345)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Suppressor'] = build_suppressor(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Grip'] = build_grip(); O['Magazine'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gm'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(980, 318), 'Magazine': P3(1130, 400)})

run(build_all, 'mmv')
