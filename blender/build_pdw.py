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
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts): cut(ob, _flat_prism('c', PP(pts), 'Y', -40, 40))
def build_slide():
    st = ostep(40, 70, 140, 245, 8.0, 3, 3, 11.0, 128, 252) + ostep(70, 560, 128, 252, 11.0, 5, 3, 12.0, 116, 252)
    st += ostep(560, 572, 116, 252, 12.0, 5, 3, 13.0, 112, 254) + ostep(572, 722, 112, 254, 13.0, 6, 3)
    s = oloft('Slide', st, crown=0.66, sh=0.6)
    for i in range(8): through(s, rrect(165 + i * 30, 132, 187 + i * 30, 146, 6), ch=0.3, hw=40)
    for i in range(8): CUT(s, [(214 + i * 28, 228), (228 + i * 28, 168), (242 + i * 28, 168), (228 + i * 28, 228)])
    cut(s, plathe('bore', [(X(20), 0), (X(20), 7.0), (X(90), 7.0), (X(90), 0)], 16, Z(188)))
    parts = [mat(s, M['carb'])]
    GLOW.append(mat(plathe('vg', [(X(190), 0), (X(190), 6.5), (X(480), 6.5), (X(480), 0)], 12, Z(198)), M['vglow']))
    parts.append(mat(plathe('mz', [(X(36), 0), (X(36), 10.0), (X(60), 10.0), (X(60), 0)], 20, Z(188)), M['sil']))
    for sgn in (1, -1):
        parts.append(PL([(560, 150), (700, 140), (700, 225), (560, 230)], sgn, 12.0, M['carb'], 1.2))
        parts.append(PL([(110, 232), (520, 228), (520, 246), (120, 250)], sgn, 11.5, M['sil'], 1.0))
        for x in range(590, 690, 14): parts.append(mat(gbox('ser', X(x + 6), X(x), *yy(sgn, 12.5, 14.2), Z(222), Z(155)), M['carb']))
    return join('Slide', parts)
def build_receiver():
    st = ostep(718, 730, 104, 258, 12.0, 5, 3, 14.0, 100, 260) + ostep(730, 1012, 100, 260, 14.0, 7, 4, 13.0, 102, 258)
    r = oloft('Receiver', st, crown=0.7, sh=0.55)
    through(r, rrect(745, 148, 920, 202, 6), ch=0.3, hw=40)
    parts = [mat(r, M['sil'])]
    GLOW.append(mat(plathe('wg', [(X(750), 0), (X(750), 9.0), (X(915), 9.0), (X(915), 0)], 12, Z(175)), M['vglow']))
    parts.append(mat(plathe('wb', [(X(745), 0), (X(745), 4.0), (X(920), 4.0), (X(920), 0)], 8, Z(175)), M['blk']))
    for sgn in (1, -1):
        parts.append(PL([(725, 108), (935, 106), (935, 140), (725, 142)], sgn, 12.0, M['carb'], 1.4))
        parts.append(PL([(725, 208), (935, 208), (935, 238), (725, 240)], sgn, 13.2, M['carb'], 1.4))
        parts += dstamp(['AXION DYNAMICS PLASMALYTIC CORE'], 850, 248, sgn, 13.6, 45.0, M['blk'])
        parts.append(mat(bevel(cyl('crest', P(972, 168), 8.0, *yy(sgn, 12.0, 15.0), 'Y', 3), 0.4, 1), M['blk']))
        parts += dscrews([(960, 224), (900, 224)], sgn, 13.4, 2.4, M['gold'], 0.5)
    sight = cprism('rs', cp([(855, 84), (910, 84), (915, 106), (850, 106)], 3), 7.0, 2.5)
    through(sight, rrect(872, 86, 892, 98, 2), ch=0.1, hw=20)
    parts.append(mat(bevel(sight, 0.3, 1), M['blk']))
    fr = cprism('hf', cp([(915, 25), (995, 25), (995, 85), (915, 85)], 4), 1.5, 0.5)
    through(fr, rrect(922, 32, 988, 78, 3), ch=0.1, hw=20)
    parts.append(mat(fr, M['gold']))
    GLOW.append(mat(cprism('holo', cp([(920, 30), (990, 30), (990, 80), (920, 80)], 3), 0.5, 0.1), M['vglow']))
    parts.append(mat(gbox('hpost', X(962), X(948), -1.5, 1.5, Z(101), Z(82)), M['sil']))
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
def build_frame():
    st = ostep(55, 70, 256, 322, 8.0, 3, 3, 11.0, 252, 330) + ostep(70, 660, 252, 330, 11.0, 5, 4)
    st += ostep(660, 1220, 252, 322, 12.5, 5, 4, 12.0, 256, 300)
    f = oloft('Frame', st, crown=0.85, sh=0.5)
    for x in range(95, 460, 36): cut(f, gbox('notch', X(x + 14), X(x), -20.0, 20.0, Z(334), Z(318)))
    parts = [mat(f, M['blk'])]
    tg = cprism('tg', cp([(655, 320), (880, 320), (880, 360), (800, 500), (690, 500), (655, 462)], 8), 9.0, 4.0)
    through(tg, rrect(688, 338, 790, 468, 14), ch=0.4, hw=30)
    parts.append(mat(bevel(tg, 0.8, 1), M['blk']))
    for sgn in (1, -1):
        parts.append(PL([(480, 254), (1060, 254), (1000, 316), (620, 316)], sgn, 12.0, M['sil'], 1.6, 0.6))
        parts.append(PL([(680, 268), (830, 268), (830, 292), (680, 292)], sgn, 13.4, M['blk'], 1.0))
        parts.append(mat(bevel(gbox('led_r', X(722), X(700), *yy(sgn, 14.0, 15.6), Z(285), Z(275)), 0.5, 1), M['red']))
        parts.append(mat(bevel(gbox('led_b', X(762), X(740), *yy(sgn, 14.0, 15.6), Z(285), Z(275)), 0.5, 1), M['blu']))
        parts += dstamp(['LEGENDARY / TIER 5'], 900, 285, sgn, 13.4, 45.0, M['blk'])
        parts.append(mat(bevel(cyl('saf', P(915, 415), 6.0, *yy(sgn, 10.0, 15.0), 'Y', 8), 0.5, 1), M['gold']))
    return join('Frame', parts)
GRIP = [(860, 315), (1050, 305), (1040, 420), (1085, 610), (1030, 700), (920, 710), (890, 560), (870, 420)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 16), 15.0, 8.0)
    hexp = [(900, 340), (1020, 330), (1015, 430), (1050, 600), (1000, 670), (935, 680), (905, 550)]
    pocket(g, cp(hexp, 8), 15.0, depth=2.5, sides=(1, -1), ch=0.6)
    parts = [mat(bevel(g, 1.2, 1), M['blk'])]
    for sgn in (1, -1):
        for row in range(14):
            for col in range(5):
                x = 915 + col * 22 + (11 if row % 2 else 0) + row * 3; y = 350 + row * 23
                if x < 1035 + row * 2.5: parts.append(mat(cyl('hx', P(x, y), 3.2, *yy(sgn, 12.0, 13.6), 'Y', 6), M['blk']))
        for (x, y) in ((990, 350), (1000, 630), (915, 600)): parts.append(mat(bevel(cyl('gs', P(x, y), 3.5, *yy(sgn, 13.0, 16.2), 'Y', 10), 0.4, 1), M['gold']))
        GLOW.append(mat(cyl('led', P(975, 395), 3.0, *yy(sgn, 13.0, 15.4), 'Y', 8), M['vglow']))
    bp = cprism('base', cp([(900, 690), (1310, 480), (1340, 500), (960, 740), (910, 730)], 8), 22.0, 9.0)
    parts.append(mat(bevel(bp, 1.0, 1), M['blk']))
    bp2 = cprism('base2', cp([(960, 700), (1290, 535), (1300, 545), (975, 715)], 3), 24.0, 3.0)
    parts.append(mat(bevel(bp2, 0.5, 1), M['sil']))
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
