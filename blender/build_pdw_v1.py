# PORTABLE DEFENSE WEAPON - "Axion Dynamics Plasmalytic Core" violet carbon energy pistol: chamfered violet carbon slide with a top
# row of oval ports and a lower row of glowing slanted vents, carbon receiver block with a lit window, silver receiver with crest,
# spiral violet plasma core in a glass tube with a silver rear cap and hammer spur, holo reticle sight, silver lower trim plate
# with red/blue status lights and "LEGENDARY / TIER 5", black dust cover, angular open trigger guard, silver trigger, gold
# ambidextrous safety, hex-stippled black grip with gold screws and a green LED, wide flat stabiliser baseplate.
# Part research (pistol layout): slide over the barrel/emitter, frame with dust cover + trigger guard, trigger and trigger bar,
# safety lever, grip frame with panels and screws, magazine baseplate; energy core replaces the hammer/chamber at the rear.
# Every part touches its neighbour (conn_check = 0).
# Ref: Legendary Grade/Portable Defense Weapon.jpg (faces left, side view). 1210 px ~ 280 mm -> 0.23 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'pdw', 'assets_leg_pdw', 'pdw.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 40, 180, 0.23
C0 = (-0.14, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 1.6, C0[1] + dy * 1.6, C0[2] + dz * 1.6)
SHOTS = {'side': (rel(0.0, 0.75, 0.0), C0), 'hero': (rel(0.42, 0.5, 0.18), C0),
         'q_front_hi': (rel(0.42, 0.35, 0.28), C0), 'q_rear_hi': (rel(-0.42, 0.35, 0.28), C0),
         'q_front_low': (rel(0.42, -0.38, -0.15), C0), 'q_rear_right': (rel(-0.42, -0.42, 0.15), C0),
         'front': (rel(0.75, 0.0, 0.0), C0), 'rear': (rel(-0.75, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.75), C0), 'under': (rel(0.0, 0.001, -0.75), C0)}
GROUPS = {'upper': ['Slide', 'Receiver', 'Core'], 'lower': ['Frame', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['carb'] = wornH('pdw_carb', '#3a2a6a', '#1e4a5a', metal=0.6, rough=0.22, wear='#9080c0', edge=0.5, patch=0.6, scratch=0.3, seed=11101)
    M['sil'] = wornH('pdw_sil', '#c0bcd0', '#a8a4c0', metal=1.0, rough=0.22, wear='#ffffff', edge=0.5, seed=11102)
    M['blk'] = wornH('pdw_blk', '#18181c', '#121216', metal=0.3, rough=0.5, wear='#505058', edge=0.6, seed=11103)
    M['gold'] = wornH('pdw_gold', '#c8a058', '#b89048', metal=1.0, rough=0.2, wear='#f0dca8', edge=0.5, seed=11104)
    M['crys'] = wornH('pdw_crys', '#7040c0', '#9050e0', metal=0.3, rough=0.08, wear='#d0b0ff', edge=0.3, seed=11105)
    M['red'] = wornH('pdw_red', '#c02030', '#a01020', metal=0.2, rough=0.3, wear='#ff8080', edge=0.2, seed=11106)
    M['blu'] = wornH('pdw_blu', '#3060d0', '#2050c0', metal=0.2, rough=0.3, wear='#80a0ff', edge=0.2, seed=11107)
    energy('vglow', '#b070ff', 2.4)

GLOW = []
def ring(n, a, b, r, z, m, segs=24): return mat(plathe(n, [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], segs, Z(z)), m)
SLIDE = [(40, 128), (720, 112), (722, 250), (120, 255), (60, 240)]
def build_slide():
    s = cprism('Slide', cp(SLIDE, 4), 8.0, 6.0)
    parts = [mat(bevel(s, 1.0, 1), M['carb'])]
    ub = sband('ub', cp(SLIDE, 4), 12.0, 9.0, 120, 230)
    for i in range(8): pocket(ub, rrect(170 + i * 30, 128, 190 + i * 30, 142, 6), 12.0, depth=3.0, sides=(1, -1), ch=0.3)
    for i in range(8): through(ub, cp([(220 + i * 28, 225), (232 + i * 28, 170), (246 + i * 28, 170), (234 + i * 28, 225)], 2), ch=0.2, hw=30)
    parts.append(mat(bevel(ub, 0.8, 1), M['carb']))
    GLOW.append(mat(gbox('vg', X(470), X(200), -6.0, 6.0, Z(228), Z(168)), M['vglow']))
    parts.append(ring('mz', 36, 60, 9.0, 185, M['sil']))
    for sgn in (1, -1):
        parts.append(mat(gbox('st', X(640), X(560), *yy(sgn, 11.5, 12.6), Z(205), Z(195)), M['sil']))
    return join('Slide', parts)
RCV = [(720, 102), (1012, 100), (1012, 258), (720, 258)]
def build_receiver():
    r = cprism('Receiver', cp(RCV, 4), 10.0, 7.0)
    parts = [mat(bevel(r, 1.0, 1), M['sil'])]
    cb = cprism('cb', cp([(725, 110), (930, 108), (930, 235), (725, 235)], 4), 13.0, 10.0)
    through(cb, rrect(745, 150, 920, 200, 4), ch=0.3, hw=30)
    parts.append(mat(bevel(cb, 0.8, 1), M['carb']))
    GLOW.append(mat(gbox('wg', X(915), X(750), -11.0, 11.0, Z(188), Z(178)), M['vglow']))
    for sgn in (1, -1):
        parts += dstamp(['AXION DYNAMICS PLASMALYTIC CORE'], 850, 246, sgn, 9.8, 45.0, M['blk'])
        parts.append(mat(cyl('crest', P(970, 165), 6.0, *yy(sgn, 9.5, 10.8), 'Y', 3), M['blk']))
    sight = cprism('rs', cp([(860, 85), (905, 85), (910, 106), (855, 106)], 2), 7.0, 2.0)
    parts.append(mat(bevel(sight, 0.3, 1), M['blk']))
    GLOW.append(mat(gbox('holo', X(990), X(920), -0.4, 0.4, Z(80), Z(30)), M['vglow']))
    parts.append(mat(gbox('hpost', X(960), X(950), -1.0, 1.0, Z(101), Z(78)), M['sil']))
    return join('Receiver', parts)
def build_core():
    parts = [ring('Core', 1010, 1140, 12.0, 160, M['crys'])]
    GLOW.append(mat(tube_path('sp', [Vector((X(1015 + t * 3), 7.0 * math.cos(t * 0.35), Z(160) + 7.0 * math.sin(t * 0.35))) for t in range(42)], 2.0, M['vglow'], 6), M['vglow']))
    parts.append(ring('cap', 1135, 1200, 14.0, 160, M['sil']))
    for x in (1150, 1170): parts.append(ring('cr', x, x + 6, 15.5, 160, M['sil']))
    parts.append(ring('cf', 1005, 1018, 14.5, 160, M['sil']))
    sp = cprism('spur', cp([(1195, 140), (1240, 110), (1250, 120), (1200, 175)], 2), 3.0, 1.0)
    parts.append(mat(bevel(sp, 0.3, 1), M['sil']))
    parts.append(mat(gbox('cbase', X(1210), X(1005), -9.0, 9.0, Z(262), Z(195)), M['sil']))
    return join('Core', parts)
FRAME = [(55, 250), (500, 255), (1220, 258), (1210, 300), (1050, 310), (880, 320), (880, 360), (800, 500), (690, 500), (655, 460), (660, 330), (70, 330)]
def build_frame():
    f = cprism('Frame', cp(FRAME, 4), 9.0, 7.0)
    through(f, cp([(690, 345), (790, 345), (775, 470), (700, 465)], 6), ch=0.4, hw=30)
    parts = [mat(bevel(f, 1.0, 1), M['blk'])]
    tp = cprism('trim', cp([(480, 252), (1060, 252), (1000, 318), (620, 318)], 4), 12.0, 9.0)
    parts.append(mat(bevel(tp, 0.8, 1), M['sil']))
    for x in range(90, 460, 40): parts.append(mat(gbox('dr', X(x + 14), X(x), -10.0, 10.0, Z(325), Z(300)), M['blk']))
    for sgn in (1, -1):
        parts.append(mat(gbox('panel', X(820), X(680), *yy(sgn, 11.0, 12.6), Z(290), Z(270)), M['blk']))
        parts.append(mat(gbox('led_r', X(722), X(700), *yy(sgn, 12.6, 13.4), Z(284), Z(276)), M['red']))
        parts.append(mat(gbox('led_b', X(762), X(740), *yy(sgn, 12.6, 13.4), Z(284), Z(276)), M['blu']))
        parts += dstamp(['LEGENDARY / TIER 5'], 900, 272, sgn, 12.0, 45.0, M['blk'])
        parts.append(mat(cyl('saf', P(915, 415), 5.0, *yy(sgn, 9.0, 13.0), 'Y', 8), M['gold']))
    return join('Frame', parts)
GRIP = [(860, 315), (1050, 305), (1040, 420), (1085, 610), (1030, 700), (920, 710), (890, 560), (870, 420)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 8), 12.0, 8.0)
    parts = [mat(bevel(g, 1.2, 1), M['blk'])]
    for sgn in (1, -1):
        hp = cprism('hex', cp([(900, 340), (1020, 330), (1015, 430), (1050, 600), (1000, 670), (935, 680), (905, 550)], 6), 1.4, 0.5, sgn * 12.0)
        parts.append(mat(bevel(hp, 0.2, 1), M['blk']))
        for (x, y) in ((990, 350), (1000, 630), (915, 600)): parts.append(mat(cyl('gs', P(x, y), 3.5, *yy(sgn, 11.0, 13.5), 'Y', 10), M['gold']))
        GLOW.append(mat(cyl('led', P(975, 395), 3.0, *yy(sgn, 11.5, 13.0), 'Y', 8), M['vglow']))
    bp = cprism('base', cp([(900, 690), (1310, 480), (1340, 500), (960, 740), (910, 730)], 4), 16.0, 12.0)
    parts.append(mat(bevel(bp, 1.0, 1), M['blk']))
    return join('Grip', parts)
TRG = [(745, 300), (770, 300), (790, 450), (772, 458), (760, 400)]

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Receiver'] = build_receiver(); O['Core'] = build_core()
    O['Frame'] = build_frame(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['sil'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(757, 335), 'Slide': P3(400, 180)})

run(build_all, 'pdw')
