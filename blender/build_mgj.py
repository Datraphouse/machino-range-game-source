# MAGNETIC JOY - drum-fed pump shotgun: navy barrel with cyan inlay, rose-copper ported brake, bronze collars, under-tube magazine
# with copper end cap, carbon/brushed pump, engraved navy receiver with silver side frame, flip-up sights on a rail, hex drum mag,
# carbon pistol grip, skeleton adjustable stock with cyan-lit cheek pad.
# Part research (pump-action shotgun): barrel over a tubular magazine, both held by a barrel clamp / magazine cap; the fore-end (pump)
# slides on the mag tube and drives twin action bars back into the receiver to cycle the bolt; receiver carries the trigger group,
# top rail and sights; box/drum mags on magazine-fed pumps seat in a well under the receiver ahead of the trigger guard; adjustable
# stocks slide on a buffer tube with a lock lever. All parts below touch their neighbour (conn_check = 0).
# Ref: Legendary Grade/Magnetic Joy.jpg (faces left, levelled shear 0.14). 1330 px ~ 900 mm -> 0.68 mm/px.
import os
from mathutils import Vector
GID, ASSETS, GLB = 'mgj', 'assets_leg_mgj', 'mgj.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 45, 315, 0.68
C0 = (-0.45, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.45, 0.48), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.42), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Barrel', 'Brake', 'Receiver', 'Sights'], 'lower': ['MagTube', 'Pump', 'Drum', 'Grip', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['navy'] = wornH('mgj_navy', '#28303e', '#1e2632', metal=0.9, rough=0.22, wear='#8090a0', edge=0.6, patch=0.4, scratch=0.3, seed=10201)
    M['cu'] = wornH('mgj_cu', '#c08a78', '#b07a68', metal=1.0, rough=0.25, wear='#f0c0a8', edge=0.6, patch=0.4, seed=10202)
    M['brz'] = wornH('mgj_brz', '#a89060', '#988050', metal=1.0, rough=0.25, wear='#e0d0a0', edge=0.6, patch=0.4, seed=10203)
    M['sil'] = wornH('mgj_sil', '#9aa0a6', '#8a9096', metal=1.0, rough=0.3, wear='#e0e4e8', edge=0.6, patch=0.4, seed=10204)
    M['brsh'] = wornH('mgj_brsh', '#5a6878', '#4a5868', metal=1.0, rough=0.35, wear='#a0b0c0', edge=0.5, patch=0.6, scratch=0.6, seed=10205)
    M['carb'] = wornH('mgj_carb', '#1c1e22', '#24262a', metal=0.2, rough=0.5, wear='#505458', edge=0.4, seed=10206)
    M['dk'] = wornH('mgj_dk', '#16181c', '#101216', metal=0.7, rough=0.4, wear='#50545a', edge=0.7, seed=10207)
    M['gold'] = wornH('mgj_gold', '#c8a050', '#b89040', metal=1.0, rough=0.2, wear='#f0dca0', edge=0.5, seed=10208)
    energy('cyan', '#30f0e0', 2.4)

GLOW = []
def scroll(pts, sgn, y, m, r=0.5): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
BZ = 300   # barrel centre row
MZ = 410   # mag tube centre row
def ring(name, a, b, r, zr, m, segs=32):
    return mat(plathe(name, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(zr)), m)
def build_barrel():
    parts = [ring('Barrel', 290, 830, 20.0, BZ, M['navy'])]
    parts.append(ring('col', 295, 360, 25.0, BZ, M['brz']))
    parts.append(ring('col2', 795, 840, 25.0, BZ - 5, M['brz']))
    for sgn in (1, -1):
        GLOW.append(mat(gbox('inl', X(815), X(360), *yy(sgn, 19.0, 21.2), Z(BZ - 8), Z(BZ - 13)), M['cyan']))
    for k in range(6): parts.append(ring('vr', 400 + k * 65, 404 + k * 65, 20.8, BZ, M['dk']))
    return join('Barrel', parts)
def build_brake():
    b = plathe('Brake', [(X(45), 0), (X(45), 18.0), (X(50), 27.0), (X(290), 27.0), (X(295), 18.0), (X(295), 0)], 24, Z(BZ + 10))
    for x in (95, 160, 225):
        cut(b, cyl('pc', P(x, BZ + 10), 9.0, -40.0, 40.0, 'Y', 6))
        for (xx, z) in ((x - 30, BZ - 8), (x + 20, BZ - 8), (x - 30, BZ + 28), (x + 20, BZ + 28)):
            cut(b, cyl('ph', P(xx, z), 3.5, -40.0, 40.0, 'Y', 8))
    cut(b, plathe('bore', [(X(40), 0), (X(40), 11.0), (X(80), 11.0), (X(80), 0)], 16, Z(BZ + 10)))
    parts = [mat(bevel(b, 0.6, 1), M['cu'])]
    GLOW.append(mat(plathe('core', [(X(80), 0), (X(80), 6.0), (X(260), 6.0), (X(260), 0)], 12, Z(BZ + 10)), M['cyan']))
    return join('Brake', parts)
def build_magtube():
    parts = [ring('MagTube', 300, 830, 15.0, MZ, M['navy'])]
    parts.append(mat(plathe('cap', [(X(245), 0), (X(245), 12.0), (X(255), 17.0), (X(330), 17.0), (X(335), 0)], 24, Z(MZ)), M['cu']))
    parts.append(ring('bc', 330, 375, 19.0, MZ, M['brz']))
    parts.append(ring('bc2', 400, 440, 18.0, MZ, M['brz']))
    parts.append(mat(gbox('clamp', X(375), X(330), -12.0, 12.0, Z(MZ - 10), Z(BZ + 10)), M['brz']))
    return join('MagTube', parts)
PUMP = [(440, 345), (720, 330), (745, 360), (740, 450), (470, 490), (440, 470)]
def build_pump():
    p = cprism('Pump', cp(PUMP, 10), 18.0, 7.0)
    parts = [mat(bevel(p, 0.4, 1), M['brsh'])]
    pb = sband('pb', cp(PUMP, 10), 21.0, 6.0, 380, 465)
    parts.append(mat(bevel(pb, 0.3, 1), M['carb']))
    for x in range(480, 720, 30): pocket(pb, rrect(x, 395, x + 14, 450, 5), 21.0, depth=2.5, sides=(1, -1), ch=0.4)
    for sgn in (1, -1):
        for x in range(470, 620, 40): parts.append(mat(gbox('sl', X(x + 25), X(x), *yy(sgn, 15.0, 18.6), Z(372), Z(365)), M['dk']))
    bar = cprism('abar', cp([(740, 365), (880, 355), (880, 365), (740, 375)], 2), 10.0, 1.0)
    parts.append(mat(bevel(bar, 0.2, 1), M['sil']))
    return join('Pump', parts)
REC = [(830, 225), (1080, 230), (1105, 270), (1100, 345), (1040, 380), (900, 385), (835, 360)]
def build_receiver():
    r = cprism('Receiver', cp(REC, 8), 16.0, 6.0)
    through(r, rrect(1005, 375, 1050, 430, 14), ch=0.5, hw=30)
    parts = [mat(bevel(r, 0.4, 1), M['navy'])]
    fr = sband('fr', cp([(930, 230), (1080, 232), (1105, 270), (1100, 345), (1040, 378), (960, 380)], 8), 19.0, 6.0, 230, 345)
    through(fr, rrect(960, 255, 1075, 330, 10), ch=0.5, hw=30)
    parts.append(mat(bevel(fr, 0.3, 1), M['sil']))
    for sgn in (1, -1):
        pl = cprism('pl', cp([(965, 260), (1070, 260), (1070, 325), (965, 325)], 6), 1.2, 0.5, sgn * 16.0)
        parts.append(mat(bevel(pl, 0.2, 1), M['navy']))
        parts.append(scroll([(975, 300), (1000, 280), (1030, 270), (1060, 285)], sgn, 17.2, M['gold']))
        parts.append(scroll([(975, 310), (1005, 318), (1035, 312), (1062, 300)], sgn, 17.2, M['gold']))
        parts += dstamp(['FENRIR WORKS', 'PATTERN 7'], 885, 285, sgn, 16.0, 40.0, M['gold'])
        parts += dscrews([(860, 245), (860, 355), (1090, 280)], sgn, 16.0, 1.8, M['sil'], 0.5)
        GLOW.append(mat(gbox('rg', X(860), X(780), *yy(sgn, 15.5, 16.8), Z(330), Z(322)), M['cyan']))
        parts.append(mat(gbox('rgb', X(865), X(775), *yy(sgn, 13.0, 15.6), Z(334), Z(318)), M['dk']))
    tg = cprism('tg', cp([(990, 380), (1060, 380), (1065, 440), (1000, 440), (995, 430), (1050, 430), (1050, 390), (990, 390)], 3), 5.0, 1.0)
    parts.append(mat(bevel(tg, 0.2, 1), M['sil']))
    return join('Receiver', parts)
def build_sights():
    parts = [mat(bevel(cprism('rail', cp([(830, 210), (1030, 210), (1030, 228), (830, 228)], 3), 10.0, 2.0), 0.2, 1), M['navy'])]
    for x in range(845, 1020, 14): parts.append(mat(gbox('rt', X(x + 7), X(x), -10.5, 10.5, Z(214), Z(206)), M['dk']))
    fs = cprism('fs', cp([(825, 210), (880, 210), (875, 150), (860, 140), (845, 150), (840, 175), (830, 170)], 3), 7.0, 1.5)
    through(fs, rrect(848, 160, 866, 195, 6), ch=0.3, hw=20)
    parts.append(mat(bevel(fs, 0.2, 1), M['dk']))
    rs = cprism('rs2', cp([(950, 210), (1035, 210), (1025, 170), (1000, 160), (975, 175)], 3), 8.0, 1.5)
    parts.append(mat(bevel(rs, 0.2, 1), M['dk']))
    parts.append(mat(gbox('pin', X(862), X(855), -2.0, 2.0, Z(195), Z(165)), M['gold']))
    return join('Sights', parts)
def build_drum():
    d = cyl('Drum', P(905, 480), 85.0, -26.0, 26.0, 'Y', 8)
    parts = [mat(bevel(d, 3.0, 1), M['sil'])]
    for sgn in (1, -1):
        parts.append(mat(cyl('ring', P(905, 480), 62.0, *yy(sgn, 25.5, 29.0), 'Y', 8), M['dk']))
        parts.append(mat(cyl('hub', P(895, 485), 40.0, *yy(sgn, 28.5, 31.5), 'Y', 24), M['brz']))
        parts.append(mat(cyl('hub2', P(895, 485), 22.0, *yy(sgn, 31.0, 33.5), 'Y', 24), M['sil']))
        for k in range(8):
            import math
            a = k * math.pi / 4 + math.pi / 8
            parts.append(mat(cyl('bolt', P(905 + 72 * math.cos(a), 480 + 72 * math.sin(a)), 4.0, *yy(sgn, 25.5, 28.5), 'Y', 6), M['brz']))
        GLOW.append(mat(gbox('dg', X(975), X(955), *yy(sgn, 20.0, 27.0), Z(470), Z(420)), M['cyan']))
    parts.append(mat(gbox('neck', X(930), X(860), -14.0, 14.0, Z(410), Z(375)), M['dk']))
    return join('Drum', parts)
GRIP = [(1050, 360), (1110, 360), (1140, 520), (1150, 555), (1090, 565), (1075, 540), (1060, 440)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 15.0, 6.0)
    parts = [mat(bevel(g, 0.4, 1), M['carb'])]
    for sgn in (1, -1): parts.append(dknurl(1075, 1130, 400, 530, sgn, 15.0, 14, M['carb'], vertical=False))
    return join('Grip', parts)
def build_stock():
    parts = [ring('Stock', 1095, 1300, 11.0, 285, M['sil'], 16)]
    parts.append(ring('rod', 1105, 1300, 5.0, 322, M['brz'], 12))
    for (pts, hw) in (([(1180, 250), (1345, 250), (1345, 272), (1190, 275)], 9.0), ([(1325, 255), (1350, 255), (1350, 460), (1322, 460)], 10.0),
                      ([(1200, 330), (1222, 322), (1330, 440), (1310, 452)], 7.0), ([(1290, 435), (1345, 435), (1345, 460), (1290, 460)], 9.0)):
        st = cprism('sfr', cp(pts, 4), hw, 3.0)
        parts.append(mat(bevel(st, 0.3, 1), M['sil']))
    cp_ = cprism('cheek', cp([(1160, 228), (1300, 222), (1320, 260), (1170, 262)], 8), 17.0, 6.0)
    parts.append(mat(bevel(cp_, 0.4, 1), M['carb']))
    pad = cprism('pad', cp([(1340, 250), (1368, 255), (1368, 460), (1345, 460)], 4), 14.0, 4.0)
    parts.append(mat(bevel(pad, 0.4, 1), M['dk']))
    for sgn in (1, -1):
        GLOW.append(mat(gbox('sg', X(1310), X(1230), *yy(sgn, 16.0, 17.5), Z(252), Z(246)), M['cyan']))
        parts.append(mat(gbox('lock', X(1250), X(1225), *yy(sgn, 5.0, 9.0), Z(370), Z(345)), M['dk']))
    return join('Stock', parts)
TRG = [(1020, 385), (1032, 385), (1030, 425), (1018, 418)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Brake'] = build_brake(); O['MagTube'] = build_magtube(); O['Pump'] = build_pump()
    O['Receiver'] = build_receiver(); O['Sights'] = build_sights(); O['Drum'] = build_drum(); O['Grip'] = build_grip()
    O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['sil'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1025, 385), 'Pump': P3(590, 400), 'Drum': P3(905, 400)})

run(build_all, 'mgj')
