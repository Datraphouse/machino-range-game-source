# READ EM N WEEP - "AEGIS-6 // EXOTIC PRIME" long-barrel energy revolver.
# Part analysis (traced from the photo, gridded zooms rew_z1/z2):
#  barrel: round blued barrel with a full-length vent rib on top + front sight ramp; engraved muzzle sleeve (px 50-205) with a
#    cyan Y-split energy line; collar step at 205; long slot window (380-590) showing a cyan rod; ribbed collar ring at 590-610;
#    cyan line continues to the frame; under-lug/ejector shroud with a steel trim strip and dense scroll engraving (200-720),
#    lower edge sloping up toward the muzzle.
#  barrel extension: violet->gold sleeve (720-890) with two rail clamps + screws on top.
#  cylinder: fluted dark cylinder (890-1060) with cyan cell capsules in the flutes, cyan front-face cell dots, gold
#    "AEGIS 6" / "EXOTIC PRIME" stamp + winged scarab badge, cyan compass star on the frame in front of it.
#  frame: brushed steel lower frame, cylinder-release disc (845,355) with slotted violet knob, side screws, hammer spur at the
#    rear, square open-bottom trigger guard, curved trigger.
#  optic: violet red-dot with hood, glass, reticle, two-screw mount on a rail.
#  grip: big carbon grip with a dark side panel and two pearl diamond inlays, flared butt.
# Method: oloft chamfered sections, plathe lathes, layered plates, rrect/_flat_prism cuts, tube_path engraving.
# 1290 px ~ 375 mm -> 0.29 mm/px; bore axis py 215.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'rew', 'assets_leg_rew', 'rew.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 50, 215, 0.29
C0 = (-0.19, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 1.8, C0[1] + dy * 1.8, C0[2] + dz * 1.8)
SHOTS = {'side': (rel(0.0, 0.75, 0.0), C0), 'hero': (rel(0.42, 0.5, 0.18), C0),
         'q_front_hi': (rel(0.42, 0.35, 0.28), C0), 'q_rear_hi': (rel(-0.42, 0.35, 0.28), C0),
         'q_front_low': (rel(0.42, -0.38, -0.15), C0), 'q_rear_right': (rel(-0.42, -0.42, 0.15), C0),
         'front': (rel(0.75, 0.0, 0.0), C0), 'rear': (rel(-0.75, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.75), C0), 'under': (rel(0.0, 0.001, -0.75), C0)}
GROUPS = {'upper': ['Barrel', 'Optic', 'Hammer'], 'lower': ['Frame', 'Cylinder', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['blu'] = wornH('rew_blu', '#1c1e26', '#141620', metal=1.0, rough=0.18, wear='#7a7e90', edge=0.6, scratch=0.4, seed=11701)
    M['vio'] = wornH('rew_vio', '#5a3a8a', '#4a2e78', metal=1.0, rough=0.2, wear='#b8a0e0', edge=0.5, seed=11702)
    M['gld'] = wornH('rew_gld', '#c8a050', '#b08838', metal=1.0, rough=0.22, wear='#f0dca0', edge=0.5, seed=11703)
    M['stl'] = wornH('rew_stl', '#a8aab0', '#9a9ca4', metal=1.0, rough=0.26, wear='#e8eaf0', edge=0.6, scratch=0.5, seed=11704)
    M['eng'] = wornH('rew_eng', '#c0c4cc', '#b0b4bc', metal=1.0, rough=0.3, wear='#ffffff', edge=0.5, seed=11705)
    M['carb'] = wornH('rew_carb', '#1a1a1e', '#26262c', metal=0.3, rough=0.4, wear='#55555c', edge=0.4, seed=11706)
    M['prl'] = wornH('rew_prl', '#e8eef0', '#d0e0e8', metal=0.3, rough=0.15, wear='#ffffff', edge=0.3, seed=11707)
    M['dk'] = wornH('rew_dk', '#101014', '#0a0a0e', metal=0.6, rough=0.4, wear='#404048', edge=0.5, seed=11708)
    M['glass'] = wornH('rew_gl', '#6a50a8', '#5a4098', metal=0.5, rough=0.05, wear='#c0b0f0', edge=0.2, seed=11709)
    energy('cyan', '#30f0e8', 2.6)

GLOW = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def eng(pts, sgn, y, m=None, r=0.3, n=4): return mat(tube_path('en', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m or M['eng'], n), m or M['eng'])
def curl(cx, cy, s, sgn, y, flip=1):
    return eng([(cx + flip * s * math.cos(t * 0.7) * (1 - t / 14), cy + s * math.sin(t * 0.7) * (1 - t / 14)) for t in range(12)], sgn, y)
def rcurl(cx, cy, sz, sgn, R, zc=215, flip=1):
    pts = []
    for t in range(12):
        x = cx + flip * sz * math.cos(t * 0.7) * (1 - t / 14); y = cy + sz * math.sin(t * 0.7) * (1 - t / 14)
        dz = (zc - y) * MMPX; pts.append(Vector((X(x), sgn * (math.sqrt(max(R * R - dz * dz, 1)) + 0.15), Z(y))))
    return mat(tube_path('en', pts, 0.3, M['eng'], 4), M['eng'])
def cline(pts, sgn, y, r=0.9): GLOW.append(mat(tube_path('cl', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, M['cyan'], 6), M['cyan']))

def build_barrel():
    # main barrel tube
    b = plathe('Barrel', [(X(52), 0), (X(52), 16.5), (X(720), 15.0), (X(720), 0)], 32, Z(215))
    cut(b, plathe('bore', [(X(40), 0), (X(40), 7.5), (X(120), 7.5), (X(120), 0)], 20, Z(215)))
    for sg in (1, -1): cut(b, cut_box := gbox('win', X(590), X(380), sg * 9.0, sg * 20.0, Z(212), Z(195)))
    parts = [mat(b, M['blu'])]
    # engraved muzzle sleeve, collar ring
    sl = plathe('sl', [(X(48), 7.6), (X(48), 17.8), (X(55), 18.8), (X(200), 18.8), (X(205), 17.5), (X(205), 7.6)], 32, Z(215))
    parts.append(mat(bevel(sl, 0.3, 1), M['blu']))
    for x in range(592, 612, 5): parts.append(mat(bevel(plathe('cr', [(X(x), 0), (X(x), 16.0), (X(x + 3), 16.0), (X(x + 3), 0)], 24, Z(215)), 0.2, 1), M['stl']))
    GLOW.append(mat(plathe('rod', [(X(385), 0), (X(385), 2.2), (X(588), 2.2), (X(588), 0)], 10, Z(204)), M['cyan']))
    parts.append(mat(gbox('wfl', X(590), X(380), -9.5, 9.5, Z(213), Z(210)), M['dk']))
    # vent rib + front sight ramp
    rib = oloft('rib', ostep(55, 720, 140, 168, 6.0, 2, 1, 7.0, 135, 170), crown=0.8)
    for x in range(110, 700, 24): through(rib, rrect(x, 146, x + 14, 158, 3), ch=0.2, hw=20)
    parts.append(mat(rib, M['blu']))
    parts.append(mat(oloft('fs', ostep(75, 145, 128, 145, 3.0, 1, 1, 3.0, 138, 145), crown=0.8), M['blu']))
    for sgn in (1, -1):
        # sleeve engraving: scroll curls + X lines, cyan Y-split
        for cx, cy in ((95, 190), (150, 188), (95, 250), (150, 255), (120, 220), (180, 195), (180, 240)): parts.append(rcurl(cx, cy, 9, sgn, 18.8, 215, 1 if cx < 130 else -1))
        cline([(175, 215), (140, 215), (115, 195), (95, 180)], sgn, 19.0, 0.7)
        cline([(140, 215), (115, 240), (95, 262)], sgn, 19.0, 0.7)
        cline([(210, 213), (380, 210), (600, 205), (700, 203)], sgn, 15.8, 0.8)
    return join('Barrel', parts)

def build_frame():
    # under-lug / ejector shroud + frame, one chamfered loft; lower edge rises toward the muzzle
    st = ostep(200, 215, 245, 262, 9.0, 3, 2, 12.0, 240, 290) + ostep(215, 600, 240, 282, 12.0, 4, 3, 13.0, 238, 312)
    st += ostep(600, 720, 238, 315, 13.0, 4, 3, 14.0, 236, 338) + ostep(720, 890, 236, 345, 14.0, 4, 3, 16.0, 232, 400)
    st += ostep(890, 1060, 330, 400, 16.0, 4, 3, 16.0, 330, 400) + ostep(1060, 1080, 150, 400, 16.0, 4, 3, 15.0, 160, 400)
    st += ostep(1080, 1150, 160, 400, 15.0, 4, 3, 13.0, 205, 330) + ostep(1150, 1165, 205, 330, 13.0, 4, 3, 10.0, 225, 300)
    f = oloft('Frame', st, crown=0.72, sh=0.55)
    through(f, rrect(1064, 175, 1076, 330, 4), ch=0.2, hw=6) if False else None
    parts = [mat(f, M['blu'])]
    for sgn in (1, -1):
        # steel trim strip along the lug top, steel lower frame plate
        parts.append(PL([(215, 244), (720, 238), (720, 246), (215, 252)], sgn, 12.6, M['stl'], 1.0))
        parts.append(PL([(760, 330), (1085, 330), (1090, 392), (780, 395), (760, 372)], sgn, 15.8, M['stl'], 1.2))
        # engraved panel: dense scrolls
        parts.append(PL([(230, 256), (715, 250), (715, 330), (620, 318), (230, 292)], sgn, 12.4, M['dk'], 0.9))
        for i, x in enumerate(range(260, 700, 34)):
            y0 = 272 + (x - 230) * 0.04
            parts.append(curl(x, y0, 7 + (i % 3) * 2, sgn, 13.35, 1 if i % 2 else -1))
            parts.append(eng([(x - 10, y0 + 10), (x + 6, y0 + 4), (x + 24, y0 + 10)], sgn, 13.35))
        for cx, cy in ((660, 290), (690, 260), (630, 270)): parts.append(curl(cx, cy, 12, sgn, 13.35))
        cline([(640, 250), (690, 258), (705, 290), (740, 300), (760, 280)], sgn, 13.6, 0.8)
        # compass star (cyan) + hub
        for k in range(8):
            a = k * math.pi / 4; L = 22 if k % 2 == 0 else 12
            cline([(850, 265), (850 + L * math.cos(a), 265 + L * math.sin(a))], sgn, 14.6, 0.6)
        GLOW.append(mat(cyl('sh', P(850, 265), 2.2, *yy(sgn, 14.0, 15.4), 'Y', 12), M['cyan']))
        # cylinder-release disc + slotted knob
        parts.append(mat(bevel(cyl('rd', P(845, 355), 10.5, *yy(sgn, 15.0, 17.6), 'Y', 24), 0.5, 1), M['stl']))
        kn = bevel(cyl('kn', P(845, 355), 6.5, *yy(sgn, 17.0, 19.4), 'Y', 20), 0.4, 1)
        cut(kn, gbox('ks', X(851), X(839), *yy(sgn, 18.6, 20.0), Z(345), Z(365)) if False else gbox('ks', X(860), X(830), *yy(sgn, 18.8, 20.0), Z(357), Z(353)))
        parts.append(mat(kn, M['vio']))
        for (x, y) in ((1100, 235), (1095, 318), (1052, 325), (790, 345)):
            parts.append(mat(bevel(cyl('scr', P(x, y), 2.6, *yy(sgn, 12.0, 17.2 if x < 1000 else 15.0), 'Y', 12), 0.3, 1), M['vio']))
    # trigger guard: square, open-bottom loop
    tg = cprism('tg', cp([(910, 395), (1012, 395), (1012, 468), (910, 468)], 4), 5.0, 1.5)
    through(tg, rrect(922, 395, 1000, 455, 6), ch=0.3, hw=20)
    cut(tg, gbox('tgo', X(1010), X(975), -20.0, 20.0, Z(470), Z(452)))
    parts.append(mat(bevel(tg, 0.4, 1), M['blu']))
    return join('Frame', parts)

def build_cylinder():
    c = plathe('Cylinder', [(X(890), 0), (X(890), 24.0), (X(898), 26.5), (X(1052), 26.5), (X(1060), 24.0), (X(1060), 0)], 36, Z(260))
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        fl = plathe('fl', [(X(920), 0), (X(920), 5.0), (X(1030), 5.0), (X(1030), 0)], 12, Z(260) + 26.5 * math.sin(a), 26.5 * math.cos(a))
        cut(c, fl)
    parts = [mat(c, M['blu'])]
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        GLOW.append(mat(plathe('cell', [(X(925), 0), (X(925), 3.2), (X(1025), 3.2), (X(1025), 0)], 10, Z(260) + 23.0 * math.sin(a), 23.0 * math.cos(a)), M['cyan']))
        a2 = k * math.pi / 3
        GLOW.append(mat(plathe('fd', [(X(886), 0), (X(886), 4.0), (X(892), 4.0), (X(892), 0)], 12, Z(260) + 15.0 * math.sin(a2), 15.0 * math.cos(a2)), M['cyan']))
    # forward sleeve (violet->gold) + rail clamps
    sv = plathe('sv', [(X(720), 0), (X(720), 15.5), (X(726), 16.5), (X(884), 16.5), (X(890), 15.5), (X(890), 0)], 32, Z(207))
    parts.append(mat(bevel(sv, 0.3, 1), M['vio']))
    parts.append(mat(plathe('svg', [(X(800), 0), (X(800), 16.8), (X(884), 16.8), (X(884), 0)], 32, Z(207)), M['gld']))
    for x in (760, 850):
        parts.append(mat(bevel(gbox('clp', X(x + 14), X(x - 14), -9.0, 9.0, Z(170), Z(150)), 0.5, 1), M['dk']))
        parts.append(mat(bevel(cyl('cs', P(x, 160), 2.4, -11.0, 11.0, 'Y', 12), 0.3, 1), M['stl']))
    for sgn in (1, -1):
        parts += dstamp(['AEGIS 6'], 975, 245, sgn, 26.6, 34.0, M['gld'])
        parts += dstamp(['EXOTIC PRIME'], 975, 262, sgn, 26.6, 32.0, M['gld'])
        # winged scarab badge
        parts.append(mat(bevel(cyl('scb', P(1030, 235), 4.5, *yy(sgn, 25.5, 27.2), 'Y', 14), 0.3, 1), M['gld']))
        for s2 in (1, -1): parts.append(PL([(1030, 232), (1030 + s2 * 18, 218), (1030 + s2 * 16, 240)], sgn, 25.8, M['gld'], 1.0, 0.2))
    return join('Cylinder', parts)

def build_optic():
    rail = oloft('Optic', ostep(780, 1045, 126, 152, 9.0, 3, 1), crown=0.8)
    for x in range(800, 1035, 14): cut(rail, gbox('rt', X(x + 7), X(x), -20.0, 20.0, Z(130), Z(124)))
    parts = [mat(rail, M['dk'])]
    body = oloft('rd', ostep(860, 875, 60, 126, 11.0, 4, 1, 12.0, 30, 126) + ostep(875, 1040, 30, 126, 12.0, 5, 1, 12.0, 80, 126), crown=0.75)
    through(body, rrect(868, 42, 965, 110, 8), ch=0.3, hw=30)
    parts.append(mat(body, M['vio']))
    parts.append(mat(gbox('gl', X(965), X(868), -1.2, 1.2, Z(110), Z(42)), M['glass']))
    for k in range(4):
        a = k * math.pi / 2
        GLOW.append(mat(gbox('rx', X(938 + 8 * math.cos(a) + 1), X(938 + 3 * math.cos(a) - 1), -1.5, -1.3, Z(70 + 8 * math.sin(a) + 1), Z(70 + 3 * math.sin(a) - 1)), M['gld']))
    for sgn in (1, -1):
        parts.append(PL([(960, 108), (1040, 108), (1040, 124), (960, 124)], sgn, 12.0, M['dk'], 1.0))
        for x in (978, 1010): parts.append(mat(bevel(cyl('os', P(x, 116), 2.5, *yy(sgn, 12.5, 13.8), 'Y', 12), 0.3, 1), M['stl']))
    return join('Optic', parts)

def build_hammer():
    h = cprism('Hammer', cp([(1075, 165), (1095, 150), (1120, 148), (1122, 160), (1100, 170), (1100, 220), (1078, 225)], 4), 4.0, 1.2)
    parts = [mat(bevel(h, 0.3, 1), M['stl'])]
    for x in range(1100, 1122, 5): cut(parts[0], gbox('hk', X(x + 2), X(x), -10.0, 10.0, Z(150), Z(145)))
    return join('Hammer', parts)

GRIP = [(1100, 280), (1170, 268), (1210, 285), (1245, 340), (1290, 500), (1325, 630), (1330, 690), (1210, 720), (1150, 715), (1130, 640), (1112, 540), (1088, 450), (1050, 400), (1060, 330)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 24), 15.0, 5.5)
    parts = [mat(bevel(g, 0.8, 1), M['carb'])]
    for sgn in (1, -1):
        parts.append(PL([(1190, 350), (1215, 330), (1300, 640), (1205, 690), (1180, 500)], sgn, 15.0, M['dk'], 1.2, 0.6))
        for (cx, cy) in ((1215, 470), (1250, 545)):
            parts.append(PL([(cx, cy - 45), (cx + 18, cy), (cx, cy + 45), (cx - 18, cy)], sgn, 16.0, M['prl'], 1.0, 0.3))
        for k in range(-6, 10):
            pts = [(x, 300 + k * 30 + (x - 1060) * 0.7) for x in range(1065, 1200, 12)]
            pts = [(x, y) for x, y in pts if 300 < y < 700 and 1060 + (y - 300) * 0.2 < x < 1180 + (y - 300) * 0.3]
            if len(pts) > 2: parts.append(eng(pts, sgn, 15.1, M['dk'], 0.5, 3))
    return join('Grip', parts)
TRG = [(985, 392), (998, 392), (1002, 425), (990, 440), (980, 438), (990, 422)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder(); O['Optic'] = build_optic()
    O['Hammer'] = build_hammer(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['stl'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(990, 392), 'Cylinder': P3(975, 260), 'Hammer': P3(1090, 220)})

run(build_all, 'rew')
