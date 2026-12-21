# RATGUN - violet-and-brass engraved pistol with a pack of sculpted silver rats crawling along the slide: front cluster of four small
# bores, slatted front vent block, rat bodies (segmented engraved backs, pointed heads, ears, tails) wrapping over the slide top,
# cyan lightning line along the frame, brass filigree side plates, round trigger guard, carbon-weave grip with brass band and cap,
# brass optic rail with a violet red-dot housing and cyan screen, brass rear claw hammer with a cyan glow panel.
# Part research (pistol): slide over barrel/bores, frame + dust cover, trigger guard, trigger, grip frame with panels, baseplate,
# optic plate + red dot, hammer at the rear. Rats are rigid sculpt shells parented to the slide.
# Method: oloft sections, plathe lathed capsules (faceted, _sqy for ovals), layered plates, rrect/_flat_prism cuts.
# Ref: Legendary Grade/Ratgun.jpg (faces left, side view). 790 px ~ 260 mm -> 0.33 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'rat', 'assets_leg_rat', 'rat.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 300, 250, 0.33
C0 = (-0.13, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 1.6, C0[1] + dy * 1.6, C0[2] + dz * 1.6)
SHOTS = {'side': (rel(0.0, 0.75, 0.0), C0), 'hero': (rel(0.42, 0.5, 0.18), C0),
         'q_front_hi': (rel(0.42, 0.35, 0.28), C0), 'q_rear_hi': (rel(-0.42, 0.35, 0.28), C0),
         'q_front_low': (rel(0.42, -0.38, -0.15), C0), 'q_rear_right': (rel(-0.42, -0.42, 0.15), C0),
         'front': (rel(0.75, 0.0, 0.0), C0), 'rear': (rel(-0.75, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.75), C0), 'under': (rel(0.0, 0.001, -0.75), C0)}
GROUPS = {'upper': ['Slide', 'Rats', 'Optic'], 'lower': ['Frame', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['vio'] = wornH('rat_vio', '#4a3a6a', '#3a2e58', metal=0.9, rough=0.22, wear='#a898c8', edge=0.6, patch=0.2, scratch=0.4, seed=11601)
    M['brs'] = wornH('rat_brs', '#a88a58', '#98784a', metal=1.0, rough=0.25, wear='#e8d4a8', edge=0.6, patch=0.2, seed=11602)
    M['sil'] = wornH('rat_sil', '#9a9ca4', '#8a8c94', metal=1.0, rough=0.3, wear='#e0e2e8', edge=0.7, scratch=0.5, seed=11603)
    M['dk'] = wornH('rat_dk', '#1e1c24', '#16141c', metal=0.7, rough=0.4, wear='#55505e', edge=0.6, seed=11604)
    M['carb'] = wornH('rat_carb', '#1c1c22', '#26262c', metal=0.3, rough=0.45, wear='#505058', edge=0.4, seed=11605)
    energy('cyan', '#30f0ff', 2.4)

GLOW = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def scroll(pts, sgn, y, m, r=0.4): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 6), m)
def _sqy(o, sy):
    for v in o.data.vertices: v.co.y *= sy
    return o

def build_slide():
    st = ostep(318, 330, 182, 300, 12.0, 4, 3, 15.0, 176, 305) + ostep(330, 700, 176, 305, 15.0, 6, 4, 15.5, 170, 305) + ostep(700, 1000, 170, 305, 15.5, 6, 4, 14.0, 175, 300)
    s = oloft('Slide', st, crown=0.72, sh=0.55)
    for x in range(860, 990, 14): cut(s, gbox('ser', X(x + 6), X(x), -40.0, 40.0, Z(290), Z(205)) if False else gbox('ser', X(x + 6), X(x), 14.0, 20.0, Z(290), Z(210)))
    for x in range(860, 990, 14): cut(s, gbox('ser2', X(x + 6), X(x), -20.0, -14.0, Z(290), Z(210)))
    for x in range(355, 430, 12):
        cut(s, gbox('fser', X(x + 5), X(x), 14.0, 20.0, Z(298), Z(225))); cut(s, gbox('fser2', X(x + 5), X(x), -20.0, -14.0, Z(298), Z(225)))
    parts = [mat(s, M['vio'])]
    for (y, zc) in ((-5.0, 240), (5.0, 240), (-5.0, 280), (5.0, 280)):
        parts.append(mat(plathe('bore', [(X(300), 0), (X(300), 5.5), (X(322), 5.5), (X(322), 0)], 12, Z(zc), y), M['sil']))
        parts.append(mat(plathe('bi', [(X(297), 0), (X(297), 3.0), (X(301), 3.0), (X(301), 0)], 10, Z(zc), y), M['dk']))
    for sgn in (1, -1):
        parts.append(scroll([(620, 290), (680, 280), (740, 292), (800, 280), (860, 292)], sgn, 15.2, M['brs']))
        parts.append(mat(bevel(gbox('ts', X(345), X(322), *yy(sgn, 6.0, 12.0), Z(192), Z(164)), 0.4, 1), M['brs']))
    parts.append(mat(bevel(gbox('fs', X(420), X(380), -3.0, 3.0, Z(178), Z(158)), 0.4, 1), M['brs']))
    GLOW.append(mat(gbox('fsg', X(352), X(342), -1.2, 1.2, Z(178), Z(160)), M['cyan']))
    return join('Slide', parts)

def rat(x0, x1, ztop, size, sgn_side):
    """one crawling rat: faceted segmented body capsule, pointed head, ears, eyes, tail"""
    L = x1 - x0; parts = []
    zc = ztop + size * 0.4
    prof = [(X(x0 + L * 0.28), 0)]
    for k in range(9):
        u = k / 8; r = size * (0.55 + 0.45 * math.sin(math.pi * u)) * MMPX
        prof.append((X(x0 + L * (0.28 + 0.72 * u)), r))
    prof.append((X(x1), 0))
    body = _sqy(plathe('rb', prof, 8, Z(zc), sgn_side * 3.0), 1.5)
    parts.append(mat(bevel(body, 0.3, 1), M['sil']))
    for k in range(5):
        xs = x0 + L * (0.35 + k * 0.12)
        r = size * (0.85 + 0.15 * math.sin(math.pi * (0.1 + k * 0.17))) * MMPX
        band = _sqy(plathe('seg', [(X(xs), 0), (X(xs), r * 1.04), (X(xs + 6), r * 1.04), (X(xs + 6), 0)], 8, Z(zc), sgn_side * 3.0), 1.5)
        parts.append(mat(bevel(band, 0.3, 1), M['brs']))
    head = _sqy(plathe('rh', [(X(x0), 0), (X(x0), size * 0.12 * MMPX), (X(x0 + L * 0.12), size * 0.4 * MMPX), (X(x0 + L * 0.3), size * 0.62 * MMPX), (X(x0 + L * 0.32), 0)], 8, Z(zc + size * 0.15), sgn_side * 3.0), 1.1)
    parts.append(mat(bevel(head, 0.3, 1), M['sil']))
    for s2 in (1, -1):
        parts.append(mat(bevel(cyl('ear', P(x0 + L * 0.24, zc - size * 0.45), size * 0.22 * MMPX, sgn_side * 3.0 + s2 * size * 0.35 * MMPX - 1.0, sgn_side * 3.0 + s2 * size * 0.35 * MMPX + 1.0, 'Y', 8), 0.2, 1), M['brs']))
        if False: GLOW.append(mat(cyl('eye', P(x0 + L * 0.14, zc + size * 0.02), size * 0.06 * MMPX, sgn_side * 3.0 + s2 * size * 0.22 * MMPX - 0.6, sgn_side * 3.0 + s2 * size * 0.22 * MMPX + 0.6, 'Y', 6), M['cyan']))
    tail = [Vector((X(x1 - 4 + t * 4), sgn_side * 3.0 + 3.0 * math.sin(t * 0.5), Z(zc + size * 0.2) + 2.0 * math.sin(t * 0.3))) for t in range(14)]
    parts.append(mat(tube_path('tail', tail, size * 0.08 * MMPX, M['sil'], 6), M['sil']))
    return parts
def build_rats():
    parts = []
    parts += rat(350, 580, 185, 42, 1)
    parts += rat(560, 790, 180, 44, -1)
    parts += rat(770, 960, 170, 52, 1)
    o = join('Rats', parts)
    return o

def build_frame():
    st = ostep(318, 330, 310, 470, 12.0, 5, 4, 16.0, 305, 472) + ostep(330, 740, 305, 472, 16.0, 7, 6, 16.0, 305, 462) + ostep(740, 905, 305, 462, 16.0, 7, 6, 14.0, 300, 380)
    f = oloft('Frame', st, crown=0.85, sh=0.5)
    for y in range(345, 470, 12): cut(f, gbox('vs', X(345), X(316), -40.0, 40.0, Z(y + 6), Z(y)))
    for x in range(350, 740, 26): cut(f, gbox('fn', X(x + 10), X(x), -40.0, 40.0, Z(476), Z(462)))
    parts = [mat(f, M['vio'])]
    tg = cprism('tg', cp([(760, 360), (880, 360), (880, 440), (850, 465), (780, 465), (760, 430)], 18), 10.0, 3.0)
    through(tg, rrect(790, 378, 850, 442, 26), ch=0.4, hw=30)
    parts.append(mat(bevel(tg, 0.5, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(PL([(480, 372), (740, 372), (720, 440), (470, 455)], sgn, 16.0, M['dk'], 1.2))
        parts.append(PL([(490, 380), (590, 380), (610, 392), (725, 392), (705, 435), (480, 448)], sgn, 17.0, M['brs'], 1.0))
        for c in (((500, 420), (530, 400), (560, 420), (590, 405)), ((620, 420), (650, 405), (690, 418))): parts.append(scroll(list(c), sgn, 18.1, M['brs']))
        pts = [(380, 368), (420, 360), (440, 370), (480, 355), (520, 368), (560, 358), (600, 366), (650, 356), (700, 366), (730, 360)]
        GLOW.append(mat(tube_path('bolt', [Vector((X(x), sgn * 16.3, Z(y))) for x, y in pts], 1.3, M['cyan'], 6), M['cyan']))
        parts.append(PL([(370, 340), (735, 330), (735, 345), (370, 352)], sgn, 16.0, M['dk'], 1.0))
        parts.append(mat(bevel(cyl('pin', P(820, 322), 5.0, *yy(sgn, 12.0, 17.0), 'Y', 10), 0.4, 1), M['sil']))
        parts.append(PL([(850, 300), (1020, 290), (1010, 370), (920, 390), (850, 360)], sgn, 15.0, M['brs'], 1.4))
        parts.append(mat(bevel(cyl('wing', P(960, 335), 18.0 * MMPX * 2.2, *yy(sgn, 15.5, 17.6), 'Y', 10), 0.3, 1), M['vio']))
    return join('Frame', parts)

GRIP = [(880, 330), (1030, 330), (1060, 420), (1090, 545), (1080, 640), (1000, 670), (960, 660), (940, 600), (900, 470)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 18), 15.0, 6.0)
    parts = [mat(bevel(g, 0.8, 1), M['carb'])]
    for sgn in (1, -1):
        for k in range(10):
            y = 400 + k * 20
            parts.append(mat(tube_path('st', [Vector((X(x), sgn * 15.1, Z(y + (x - 900) * 0.25))) for x in range(925 + k * 3, 1060, 30)], 0.5, M['brs'], 4), M['brs']))
    band = cprism('band', cp([(930, 560), (1090, 540), (1095, 575), (940, 610)], 6), 17.5, 4.0)
    parts.append(mat(bevel(band, 0.4, 1), M['brs']))
    cap = cprism('cap', cp([(950, 625), (1060, 615), (1040, 665), (990, 675), (960, 662)], 10), 16.5, 5.0)
    parts.append(mat(bevel(cap, 0.5, 1), M['brs']))
    return join('Grip', parts)

def build_optic():
    rail = oloft('Optic', ostep(700, 970, 140, 168, 12.0, 4, 2), crown=0.8)
    for x in range(720, 840, 16): cut(rail, gbox('rt', X(x + 8), X(x), -20.0, 20.0, Z(146), Z(138)))
    parts = [mat(rail, M['brs'])]
    h = oloft('rd', ostep(850, 870, 110, 142, 13.0, 6, 2, 16.0, 80, 142) + ostep(870, 970, 80, 142, 16.0, 8, 2, 15.0, 75, 142), crown=0.7)
    through(h, rrect(878, 82, 925, 118, 5), ch=0.3, hw=30)
    parts.append(mat(h, M['vio']))
    GLOW.append(mat(gbox('scr', X(925), X(878), -1.0, 1.0, Z(118), Z(82)), M['cyan']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('dial', P(945, 110), 6.0, *yy(sgn, 14.5, 17.5), 'Y', 16), 0.4, 1), M['brs']))
        GLOW.append(mat(cyl('dg', P(945, 110), 3.0, *yy(sgn, 16.0, 18.0), 'Y', 12), M['cyan']))
    claw = cprism('claw', cp([(990, 175), (1060, 175), (1080, 190), (1070, 240), (1055, 225), (1040, 200), (1000, 205)], 6), 10.0, 3.0)
    parts.append(mat(bevel(claw, 0.4, 1), M['brs']))
    GLOW.append(mat(gbox('cg', X(1040), X(1000), -8.0, 8.0, Z(222), Z(180)), M['cyan']))
    return join('Optic', parts)
TRG = [(805, 378), (820, 378), (828, 425), (812, 428)]

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Rats'] = build_rats(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['brs'])
    O['GlowCyan'] = join('GlowCyan', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(812, 378), 'Slide': P3(650, 240)})

run(build_all, 'rat')
