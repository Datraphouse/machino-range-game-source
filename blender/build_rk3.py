# ROCKET III - "Celestial Forge" void-core rocket launcher (lavender steel, violet, gold filigree).
# Part analysis (gridded zooms rk3_z1/z2):
#  muzzle: steel cup (px 20-160) with a violet glowing core, three side port slots and a recessed lip.
#  launch tube: lavender steel tube 160-1000 centred py 312 (r ~88 px), gold-engraved collar rings at 160-230, 660-700, 960-1000.
#  side truss: proud dark panel 230-660 py 320-395 with gold-edged X/triangle truss and violet hex-mesh glow cells behind.
#  upper windows: slot windows 495-625 and 870-950 (py 262-300) with violet hex glow.
#  top: dark rectangular box 40-375 py 205-260 with a brass screw; violet engraved top cover 380-830 with slot + ramp.
#  under: toothed bottom rail 200-640, vertical foregrip 520-580; engraved lower receiver 630-1000 with brass pins,
#    mag well, square trigger guard with gold trigger, violet-panel pistol grip; braided violet cable loop 800-1000.
#  rear: violet dimpled tube 995-1330 py 215-305 with ribbed pads + end cap, rear hoop sight; violet stock with
#    thumbhole, gold filigree border and cyan spec screen ("CALIBER / PROJECTILE / FOUNDRY").
#  optic: violet hooded holo sight 760-940 with cyan screen; cyan holographic reticle frame 660-755.
# Method: plathe lathes, oloft sections, layered plates, rrect/_flat_prism cuts. 1310 px ~ 1110 mm -> 0.85 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'rk3', 'assets_leg_rk3', 'rk3.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 20, 312, 0.85
C0 = (-0.55, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.2, 1.45, 0.5), C0),
         'q_front_hi': (rel(1.2, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.2, 1.0, 0.8), C0),
         'q_front_low': (rel(1.2, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.2, -1.2, 0.42), C0),
         'front': (rel(2.2, 0.0, 0.0), C0), 'rear': (rel(-2.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.2), C0), 'under': (rel(0.0, 0.001, -2.2), C0)}
GROUPS = {'upper': ['Tube', 'Top', 'Optic'], 'lower': ['Lower', 'Trigger', 'Rear'], 'attach': ['Grips']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['lav'] = wornH('rk3_lav', '#9a96b8', '#8a86a8', metal=1.0, rough=0.22, wear='#e0dcf0', edge=0.6, scratch=0.4, seed=11801)
    M['vio'] = wornH('rk3_vio', '#5a3aa8', '#4a2e98', metal=0.6, rough=0.3, wear='#a890e0', edge=0.5, seed=11802)
    M['gld'] = wornH('rk3_gld', '#c8a868', '#b09050', metal=1.0, rough=0.24, wear='#f0e0b0', edge=0.5, seed=11803)
    M['dk'] = wornH('rk3_dk', '#2a2a32', '#202028', metal=0.8, rough=0.35, wear='#70707c', edge=0.6, scratch=0.4, seed=11804)
    M['blk'] = wornH('rk3_blk', '#141418', '#0e0e12', metal=0.4, rough=0.5, wear='#404048', edge=0.4, seed=11805)
    energy('vglow', '#a050ff', 3.0); energy('cyan', '#40f0ff', 2.2)

GLOW = []; GLOWC = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=200): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.5, n=3): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def scrolls(x0, x1, y, sgn, d, step=22, s=6):
    step = int(step * 1.35)
    out = []
    for i, x in enumerate(range(x0, x1, step)):
        f = 1 if i % 2 else -1
        out.append(wire([(x + f * s * math.cos(t * 0.75) * (1 - t / 13), y + s * math.sin(t * 0.75) * (1 - t / 13)) for t in range(11)], sgn, d, M['gld'], 0.45))
    return out
TR = 74.0   # tube radius mm

def build_tube():
    t = plathe('Tube', [(X(160), 0), (X(160), TR), (X(1000), TR), (X(1000), 0)], 40, Z(312))
    for xa, xb in ((495, 625), (870, 950)): through(t, rrect(xa, 262, xb, 300, 10), ch=0.4, hw=90)
    parts = [mat(t, M['lav'])]
    for xa, xb in ((495, 625), (870, 950)): GLOW.append(mat(gbox('wg', X(xb), X(xa), -40.0, 40.0, Z(300), Z(262)), M['vglow']))
    # muzzle cup + core + ports
    mz = plathe('mz', [(X(20), 62.0), (X(20), TR + 5), (X(30), TR + 8), (X(160), TR + 8), (X(165), TR + 2), (X(165), 62.0)], 40, Z(312))
    for a in (0.0, 0.5, -0.5, math.pi, math.pi + 0.5, math.pi - 0.5):
        zc = 312 - (TR + 8) * math.sin(a) / MMPX
        if abs(math.sin(a)) > 0.4 or True:
            through(mz, rrect(65, int(zc) - 6, 140, int(zc) + 6, 5), ch=0.3, hw=120) if False else None
    for zc in (255, 320, 380): through(mz, rrect(60, zc - 7, 140, zc + 7, 6), ch=0.3, hw=120)
    parts.append(mat(bevel(mz, 0.6, 1), M['lav']))
    parts.append(mat(plathe('core', [(X(40), 0), (X(40), 60.0), (X(165), 60.0), (X(165), 0)], 32, Z(312)), M['blk']))
    GLOW.append(mat(plathe('cg', [(X(45), 0), (X(45), 42.0), (X(52), 42.0), (X(52), 0)], 24, Z(312)), M['vglow']))
    parts.append(mat(plathe('chub', [(X(40), 0), (X(40), 18.0), (X(46), 18.0), (X(46), 0)], 16, Z(312)), M['vio']))
    # engraved gold collars
    for xa, xb in ((160, 230), (660, 700), (960, 1000)):
        parts.append(mat(bevel(plathe('col', [(X(xa), 0), (X(xa), TR + 2.5), (X(xb), TR + 2.5), (X(xb), 0)], 40, Z(312)), 0.5, 1), M['lav']))
        for x in range(xa + 6, xb - 4, 10):
            parts.append(mat(plathe('cg', [(X(x), 0), (X(x), TR + 3.2), (X(x + 3), TR + 3.2), (X(x + 3), 0)], 40, Z(312)), M['gld']))
    for sgn in (1, -1):
        # side truss panel: dark proud box, truss through-cut windows, hex glow behind
        pn = cprism('tp', cp([(230, 322), (660, 322), (660, 395), (230, 395)], 4), 10.0, 2.0, sgn * (TR - 3.0))
        for tri in ([(250, 330), (400, 330), (325, 385)], [(410, 385), (560, 385), (485, 330)], [(570, 330), (650, 330), (650, 385)], [(240, 340), (240, 385), (300, 385)]):
            CUT(pn, tri)
        parts.append(mat(bevel(pn, 0.4, 1), M['dk']))
        GLOW.append(mat(gbox('hx', X(655), X(235), *yy(sgn, TR - 9.0, TR - 7.5), Z(390), Z(326)), M['vglow']))
        for a, b in (((230, 322), (660, 322)), ((230, 395), (660, 395)), ((250, 330), (325, 385)), ((325, 385), (400, 330)), ((410, 385), (485, 330)), ((485, 330), (560, 385))):
            parts.append(wire([a, b], sgn, TR + 6.6, M['gld'], 1.0))
        # engraved upper filigree arches
        for cx in (300, 430, 760):
            parts.append(wire([(cx - 60, 300), (cx - 30, 280), (cx, 262), (cx + 30, 280), (cx + 60, 300)], sgn, math.sqrt(TR * TR - ((312 - 280) * MMPX) ** 2) + 0.3, M['gld'], 0.8))
    return join('Tube', parts)

def build_top():
    bx = oloft('Top', ostep(40, 200, 205, 262, 34.0, 10, 4, 34.0, 205, 262) + ostep(200, 215, 205, 262, 30.0, 9, 4, 30.0, 207, 260) + ostep(215, 375, 207, 260, 30.0, 9, 4), crown=0.75)
    for x in range(60, 360, 40): cut(bx, gbox('bs', X(x + 22), X(x), -40.0, 40.0, Z(262), Z(255)))
    parts = [mat(bx, M['dk'])]
    for sgn in (1, -1): parts.append(mat(bevel(cyl('bs', P(95, 228), 3.5, *yy(sgn, 33.0, 36.5), 'Y', 12), 0.4, 1), M['gld']))
    cv = oloft('cov', ostep(375, 385, 205, 250, 30.0, 6, 3, 36.0, 190, 250) + ostep(385, 720, 190, 250, 36.0, 8, 3, 36.0, 192, 250) + ostep(720, 830, 192, 250, 36.0, 8, 3, 20.0, 240, 252), crown=0.7)
    through(cv, rrect(480, 222, 690, 230, 3), ch=0.3, hw=60)
    parts.append(mat(cv, M['vio']))
    for sgn in (1, -1):
        parts.append(PL([(390, 198), (710, 198), (710, 240), (390, 240)], sgn, 35.5, M['lav'], 1.0))
        parts += scrolls(400, 700, 215, sgn, 36.7, 24, 7)
        parts.append(mat(bevel(gbox('gp', X(760), X(730), *yy(sgn, 30.0, 34.0), Z(245), Z(238)), 0.3, 1), M['gld']))
    for x in range(60, 365, 14): parts.append(mat(bevel(gbox('tt', X(x + 8), X(x), -14.0, 14.0, Z(205), Z(199)), 0.3, 1), M['dk']))
    parts.append(mat(gbox('trb', X(370), X(50), -15.0, 15.0, Z(207), Z(203)), M['dk']))
    parts.append(PL([(400, 190), (700, 190), (700, 194), (400, 194)], 1, 0.0, M['gld'], 22.0, 0.6))
    for x in range(410, 700, 36): parts.append(mat(bevel(cyl('tsc', P(x + 18, 189), 2.2, -3.0, 3.0, 'Y', 10), 0.2, 1), M['gld']) if False else mat(bevel(gbox('tst', X(x + 26), X(x + 10), -8.0, 8.0, Z(190), Z(186)), 0.3, 1), M['dk']))
    return join('Top', parts)

def build_optic():
    base = oloft('Optic', ostep(780, 930, 190, 205, 16.0, 3, 1), crown=0.8)
    parts = [mat(base, M['dk'])]
    parts.append(mat(oloft('om', ostep(830, 870, 195, 215, 8.0, 2, 1), crown=0.8), M['dk']))
    hood = oloft('hood', ostep(760, 790, 160, 195, 20.0, 5, 2, 22.0, 115, 195) + ostep(790, 940, 115, 195, 22.0, 6, 2, 21.0, 110, 190), crown=0.75)
    through(hood, rrect(790, 120, 860, 165, 8), ch=0.3, hw=40)
    parts.append(mat(hood, M['vio']))
    GLOWC.append(mat(gbox('osc', X(860), X(790), -1.0, 1.0, Z(165), Z(120)), M['cyan']))
    for sgn in (1, -1):
        parts.append(wire([(762, 190), (785, 160), (800, 118), (930, 112), (940, 130), (940, 188)], sgn, 22.3, M['gld'], 1.3))
        parts.append(PL([(870, 170), (935, 170), (935, 188), (870, 188)], sgn, 21.5, M['dk'], 1.0))
    # holo reticle frame (cyan wire)
    for y in (-14.0, 14.0):
        GLOWC.append(mat(tube_path('hf', [Vector((X(x), y * 0.0, Z(py))) for x, py in ((662, 92), (752, 88), (755, 180), (665, 182), (662, 92))], 0.8, M['cyan'], 4), M['cyan'])) if y > 0 else None
    GLOWC.append(mat(tube_path('hr', [Vector((X(707 + 20 * math.cos(t * 0.4)), 0.0, Z(135 + 20 * math.sin(t * 0.4)))) for t in range(17)], 0.6, M['cyan'], 4), M['cyan']))
    GLOWC.append(mat(gbox('hp', X(712), X(702), -1.0, 1.0, Z(192), Z(180)), M['cyan']))
    GLOWC.append(mat(tube_path('hv', [Vector((X(707), 0.0, Z(90))), Vector((X(707), 0.0, Z(182)))], 0.6, M['cyan'], 4), M['cyan']))
    GLOWC.append(mat(tube_path('hh', [Vector((X(663), 0.0, Z(135))), Vector((X(754), 0.0, Z(135)))], 0.6, M['cyan'], 4), M['cyan']))
    parts.append(mat(bevel(gbox('hpost', X(714), X(700), -3.0, 3.0, Z(195), Z(189)), 0.3, 1), M['dk']))
    return join('Optic', parts)

def build_lower():
    rl = oloft('Lower', ostep(195, 640, 395, 440, 30.0, 9, 7), crown=0.8)
    for x in range(215, 630, 16): cut(rl, gbox('rt', X(x + 8), X(x), -40.0, 40.0, Z(445), Z(434)))
    parts = [mat(rl, M['dk'])]
    lr = oloft('lr', ostep(630, 645, 395, 440, 26.0, 8, 6, 30.0, 392, 455) + ostep(645, 760, 392, 455, 30.0, 10, 8, 30.0, 392, 455) + ostep(760, 775, 392, 455, 26.0, 8, 6, 26.0, 392, 448) + ostep(775, 1000, 392, 448, 26.0, 9, 7, 24.0, 392, 440), crown=0.8)
    parts.append(mat(lr, M['dk']))
    mw = oloft('mw', ostep(715, 780, 452, 520, 20.0, 7, 5), crown=0.85)
    tgd = cprism('tg', cp([(780, 455), (840, 455), (840, 505), (780, 505)], 5), 8.0, 2.0)
    through(tgd, rrect(788, 455, 832, 496, 6), ch=0.3, hw=20)
    parts += [mat(mw, M['dk']), mat(bevel(tgd, 0.4, 1), M['dk'])]
    for sgn in (1, -1):
        parts.append(PL([(200, 400), (640, 400), (640, 420), (200, 420)], sgn, 30.0, M['lav'], 1.0))
        parts += scrolls(210, 630, 410, sgn, 31.2, 20, 5)
        parts.append(PL([(670, 400), (780, 400), (780, 450), (670, 450)], sgn, 29.5, M['lav'], 1.2))
        parts += scrolls(680, 775, 425, sgn, 30.9, 20, 8)
        for (x, y) in ((570, 418), (720, 418), (740, 432)): parts.append(mat(bevel(cyl('pin', P(x, y), 4.0, *yy(sgn, 28.0, 33.0), 'Y', 14), 0.4, 1), M['gld']))
        parts.append(PL([(722, 460), (772, 460), (772, 515), (722, 515)], sgn, 20.0, M['vio'], 1.0))
    # braided cable loop
    pts = [Vector((X(x), 42.0, Z(y))) for x, y in ((800, 345), (805, 375), (840, 395), (900, 392), (950, 370), (1000, 350))]
    parts.append(mat(tube_path('cab', pts, 4.0, M['vio'], 8), M['vio']))
    for x in (800, 1000): parts.append(mat(bevel(cyl('cc', P(x, 348), 6.0, 34.0, 46.0, 'Y', 12), 0.4, 1), M['gld']))
    return join('Lower', parts)

def build_rear():
    rt = plathe('Rear', [(X(995), 0), (X(995), 46.0), (X(1005), 48.0), (X(1280), 48.0), (X(1280), 0)], 32, Z(260))
    parts = [mat(rt, M['vio'])]
    parts.append(mat(bevel(plathe('rc', [(X(1278), 0), (X(1278), 50.0), (X(1330), 50.0), (X(1334), 44.0), (X(1334), 0)], 32, Z(260)), 0.6, 1), M['vio']))
    for x in range(1020, 1270, 50):
        for a in (-0.5, 0.0, 0.5):
            zc = 260 - 48.5 * math.sin(a) / MMPX
            for sgn in (1, -1):
                parts.append(mat(bevel(gbox('pad', X(x + 36), X(x), *yy(sgn, 48.0 * math.cos(a) - 2.0, 48.0 * math.cos(a) + 1.8), Z(zc + 9), Z(zc - 9)), 0.8, 1), M['vio']))
    parts.append(mat(bevel(plathe('rr', [(X(990), 0), (X(990), 52.0), (X(1003), 52.0), (X(1003), 0)], 32, Z(260)), 0.5, 1), M['dk']))
    # rear hoop sight
    for x in (1262, 1318): parts.append(mat(bevel(gbox('hp', X(x + 6), X(x), -12.0, 12.0, Z(212), Z(182)), 0.3, 1), M['dk']))
    parts.append(mat(bevel(gbox('hpt', X(1324), X(1262), -12.0, 12.0, Z(186), Z(180)), 0.3, 1), M['dk']))
    parts.append(mat(gbox('hb', X(1330), X(1255), -12.0, 12.0, Z(215), Z(210)), M['dk']))
    # stock
    st = oloft('stk', ostep(995, 1010, 305, 450, 36.0, 8, 6, 42.0, 300, 468) + ostep(1010, 1240, 300, 468, 42.0, 10, 8, 40.0, 300, 462) + ostep(1240, 1330, 300, 462, 40.0, 10, 8, 36.0, 305, 455), crown=0.75)
    through(st, rrect(1140, 412, 1235, 452, 8), ch=0.6, hw=60)
    parts.append(mat(st, M['vio']))
    for sgn in (1, -1):
        bd = cprism('bd', cp([(1120, 318), (1280, 318), (1280, 470), (1120, 470)], 4), 1.6, 0.4, sgn * 41.0)
        through(bd, rrect(1135, 330, 1265, 455, 6), ch=0.2, hw=60)
        parts.append(mat(bevel(bd, 0.2, 1), M['gld']))
        parts.append(PL([(1140, 335), (1260, 335), (1260, 405), (1140, 405)], sgn, 41.2, M['blk'], 1.2, 0.3))
        GLOWC.append(mat(gbox('scr', X(1252), X(1148), *yy(sgn, 41.9, 42.5), Z(398), Z(342)), M['cyan']))
        parts += dstamp(['CALIBER VOID', 'PROJECTILE CORE', 'FOUNDRY CELESTIAL'], 1200, 368, sgn, 42.6, 90.0, M['blk'])
        parts += scrolls(1130, 1275, 325, sgn, 41.8, 20, 5)
    rr = oloft('rrl', ostep(1000, 1260, 205, 214, 14.0, 3, 1), crown=0.8)
    for x in range(1010, 1255, 14): cut(rr, gbox('rrt', X(x + 7), X(x), -20.0, 20.0, Z(209), Z(203)))
    parts.append(mat(rr, M['dk']))
    return join('Rear', parts)

def build_grips():
    fg = oloft('Grips', ostep(520, 580, 445, 580, 13.0, 4, 3, 12.0, 445, 580), crown=0.85)
    for y in range(470, 575, 14): cut(fg, gbox('fr', X(522), X(512), -20.0, 20.0, Z(y + 6), Z(y)))
    parts = [mat(fg, M['dk'])]
    parts.append(mat(bevel(plathe('fgc', [(X(528), 0), (X(528), 9.0), (X(572), 9.0), (X(572), 0)], 16, Z(598)), 0.5, 1), M['lav']) if False else mat(bevel(cyl('fgc', P(550, 588), 11.0, -11.0, 11.0, 'Y', 16), 0.5, 1), M['lav']))
    g = cprism('pg', cp([(845, 450), (905, 450), (925, 575), (915, 600), (860, 605), (850, 560)], 10), 14.0, 5.0)
    parts.append(mat(bevel(g, 0.6, 1), M['dk']))
    for sgn in (1, -1):
        parts.append(PL([(865, 480), (905, 478), (915, 570), (870, 580)], sgn, 13.5, M['vio'], 1.2, 0.5))
        parts.append(PL([(530, 470), (570, 470), (570, 560), (530, 560)], sgn, 12.0, M['vio'], 1.0))
    return join('Grips', parts)
TRG = [(800, 440), (812, 440), (818, 490), (806, 494)]

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Top'] = build_top(); O['Optic'] = build_optic(); O['Lower'] = build_lower(); O['Rear'] = build_rear(); O['Grips'] = build_grips()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gld'])
    O['GlowVio'] = join('GlowVio', GLOW); O['GlowCyan'] = join('GlowCyan', GLOWC)
    tri_report(O)
    par = {n: 'Lower' for n in O if n != 'Lower'}
    return finish(O, 'Rifle', par, {'Trigger': P3(806, 460)})

run(build_all, 'rk3')
