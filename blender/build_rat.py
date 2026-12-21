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
def scroll(pts, sgn, y, m, r=0.4): return mat(tube_path('sc', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, 4), m)
def _sqy(o, sy):
    for v in o.data.vertices: v.co.y *= sy
    return o

def build_slide():
    st = ostep(318, 330, 182, 300, 12.0, 4, 3, 15.0, 176, 305) + ostep(330, 520, 176, 305, 13.0, 6, 4, 13.0, 173, 305) + ostep(520, 700, 173, 305, 16.5, 6, 4, 16.5, 170, 305) + ostep(700, 1000, 170, 305, 12.5, 5, 4, 12.0, 175, 300)
    s = oloft('Slide', st, crown=0.72, sh=0.55)
    for x in range(860, 990, 14): cut(s, gbox('ser', X(x + 6), X(x), -40.0, 40.0, Z(290), Z(205)) if False else gbox('ser', X(x + 6), X(x), 14.0, 20.0, Z(290), Z(210)))
    for x in range(860, 990, 14): cut(s, gbox('ser2', X(x + 6), X(x), -20.0, -14.0, Z(290), Z(210)))
    for x in range(355, 430, 12):
        cut(s, gbox('fser', X(x + 5), X(x), 14.0, 20.0, Z(298), Z(225))); cut(s, gbox('fser2', X(x + 5), X(x), -20.0, -14.0, Z(298), Z(225)))
    for sg in (1, -1): cut(s, gbox('chan', X(350), X(990), sg * 4.0, sg * 40.0, Z(198), Z(285)))
    parts = [mat(s, M['vio'])]
    parts.append(mat(gbox('chfl', X(352), X(988), -14.0, 14.0, Z(290), Z(280)), M['dk']))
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
    """sculpted crawling rat: smooth lathed body (14 segs), tapered pointed snout, layered engraved back plates,
    big round ears, glowing eyes, four legs gripping the slide, long tapered tail"""
    L = x1 - x0; parts = []; yc = sgn_side * 2.0
    zc = ztop
    R = size * MMPX
    # body: haunch-heavy teardrop, smooth
    prof = [(X(x0 + L * 0.26), 0)]
    for k in range(13):
        u = k / 12
        r = R * (0.42 + 0.58 * math.sin(math.pi * min(1.0, 0.15 + u * 0.95)) ** 0.7) * (0.8 + 0.25 * u)
        prof.append((X(x0 + L * (0.26 + 0.68 * u)), r))
    prof.append((X(x1 - L * 0.04), 0))
    parts.append(mat(bevel(_sqy(plathe('rb', prof, 14, Z(zc), yc), 1.05), 0.3, 1), M['sil']))
    # neck + pointed snout (cone)
    hp = [(X(x0), 0), (X(x0), R * 0.05), (X(x0 + L * 0.06), R * 0.2), (X(x0 + L * 0.15), R * 0.38), (X(x0 + L * 0.24), R * 0.5), (X(x0 + L * 0.32), R * 0.55), (X(x0 + L * 0.34), 0)]
    parts.append(mat(bevel(_sqy(plathe('rh', hp, 12, Z(zc + size * 0.1), yc), 0.95), 0.2, 1), M['sil']))
    parts.append(mat(cyl('nose', P(x0 - 1, zc + size * 0.1), R * 0.09, yc - R * 0.09, yc + R * 0.09, 'Y', 8), M['dk']))
    # engraved back plates: overlapping brass/silver shells with gaps (scale armour)
    for k in range(7):
        xs = x0 + L * (0.33 + k * 0.085)
        u = (xs - x0 - L * 0.26) / (L * 0.68)
        r = R * (0.42 + 0.58 * math.sin(math.pi * min(1.0, 0.15 + u * 0.95)) ** 0.7) * (0.8 + 0.25 * u) * 1.06
        shell = _sqy(plathe('sh', [(X(xs), 0), (X(xs), r * 0.9), (X(xs + L * 0.02), r), (X(xs + L * 0.07), r * 0.97), (X(xs + L * 0.07), 0)], 14, Z(zc), yc), 1.05)
        cut(shell, gbox('shc', X(xs - 5), X(xs + L * 0.1), yc - 40.0, yc + 40.0, Z(zc + size * 0.15), Z(zc + size * 2)))
        parts.append(mat(bevel(shell, 0.25, 1), M['brs'] if k % 2 else M['sil']))
        # engraved spine ridge stud
        parts.append(mat(bevel(cyl('sp', P(xs + L * 0.035, zc - r / MMPX * 1.0), r * 0.12, yc - r * 0.12, yc + r * 0.12, 'Y', 8), 0.2, 1), M['brs']))
    # scroll engraving lines along the flank
    for s2 in (1, -1):
        pts = [Vector((X(x0 + L * (0.35 + t * 0.04)), yc + s2 * R * (0.98 + 0.05 * math.sin(t)), Z(zc + size * (0.1 * math.sin(t * 1.3))))) for t in range(14)]
        parts.append(mat(tube_path('eng', pts, 0.35, M['brs'], 4), M['brs']))
    # ears + eyes
    for s2 in (1, -1):
        ey = yc + s2 * R * 0.32
        ear = cyl('ear', P(x0 + L * 0.27, zc - size * 0.42), R * 0.3, ey - 0.8, ey + 0.8, 'Y', 14)
        parts.append(mat(bevel(ear, 0.2, 1), M['brs']))
        parts.append(mat(cyl('eari', P(x0 + L * 0.27, zc - size * 0.42), R * 0.2, ey - 1.2, ey + 1.2, 'Y', 12), M['vio']))
        GLOW.append(mat(cyl('eye', P(x0 + L * 0.17, zc + size * 0.0), R * 0.08, yc + s2 * R * 0.36 - 0.8, yc + s2 * R * 0.36 + 0.8, 'Y', 8), M['cyan']))
        # legs gripping down onto the slide
        for fx in (0.36, 0.82):
            lx = x0 + L * fx
            lp = [Vector((X(lx), yc + s2 * R * 0.7, Z(zc + size * 0.2))), Vector((X(lx - 6), yc + s2 * R * 1.05, Z(zc + size * 0.55))), Vector((X(lx - 12), yc + s2 * R * 1.0, Z(zc + size * 0.85)))]
            parts.append(mat(tube_path('leg', lp, R * 0.1, M['sil'], 6), M['sil']))
    tail = [Vector((X(x1 - L * 0.06 + t * 6), yc + 4.0 * math.sin(t * 0.45), Z(zc + size * 0.25) - 1.5 * t * 0.2)) for t in range(16)]
    parts.append(mat(tube_path('tail', tail, R * 0.07, M['sil'], 6), M['sil']))
    return parts
def build_rats():
    parts = []
    parts += rat(350, 585, 232, 50, 1)
    parts += rat(575, 800, 228, 52, -1)
    parts += rat(790, 985, 226, 54, 1)
    o = join('Rats', parts)
    return o

def build_frame():
    st = ostep(318, 330, 310, 470, 12.0, 5, 4, 16.0, 305, 472) + ostep(330, 470, 305, 472, 15.6, 5, 4, 15.6, 305, 468) + ostep(470, 740, 305, 468, 16.0, 7, 6, 16.0, 305, 462) + ostep(740, 905, 305, 462, 16.0, 7, 6, 14.0, 300, 380)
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
        for x0 in range(495, 715, 22):
            parts.append(scroll([(x0, 425), (x0 + 6, 410), (x0 + 14, 405), (x0 + 20, 414), (x0 + 14, 422), (x0 + 8, 418)], sgn, 18.1, M['brs'], 0.35))
            parts.append(scroll([(x0, 440), (x0 + 11, 432), (x0 + 22, 440)], sgn, 18.1, M['brs'], 0.3))
        for x0 in range(860, 1000, 26): parts.append(scroll([(x0, 360), (x0 + 8, 340), (x0 + 18, 335), (x0 + 22, 348), (x0 + 14, 352)], sgn, 16.5, M['dk'], 0.35))
        pts = [(380, 368), (420, 360), (440, 370), (480, 355), (520, 368), (560, 358), (600, 366), (650, 356), (700, 366), (730, 360)]
        GLOW.append(mat(tube_path('bolt', [Vector((X(x), sgn * 16.3, Z(y))) for x, y in pts], 1.3, M['cyan'], 6), M['cyan']))
        parts.append(PL([(370, 340), (735, 330), (735, 345), (370, 352)], sgn, 15.0, M['dk'], 1.6))
        parts.append(mat(bevel(cyl('pin', P(820, 322), 5.0, *yy(sgn, 12.0, 17.0), 'Y', 10), 0.4, 1), M['sil']))
        parts.append(PL([(850, 300), (1020, 290), (1010, 370), (920, 390), (850, 360)], sgn, 15.0, M['brs'], 1.4))
        parts.append(mat(bevel(cyl('wing', P(960, 335), 18.0 * MMPX * 2.2, *yy(sgn, 15.5, 17.6), 'Y', 10), 0.3, 1), M['vio']))
    return join('Frame', parts)

GRIP = [(880, 330), (1030, 330), (1060, 420), (1090, 545), (1080, 640), (1000, 670), (960, 660), (940, 600), (900, 470)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 18), 12.5, 5.0)
    parts = [mat(bevel(g, 0.8, 1), M['carb'])]
    for sgn in (1, -1):
        for k in range(-4, 9):
            for d in (0.55, -0.55):
                pts = [(x, 380 + k * 26 + (x - 900) * d + (x - 900) * 0.35) for x in range(905, 1075, 15)]
                pts = [(x, y) for x, y in pts if 360 < y < 548 and 905 + (y - 330) * 0.18 < x < 1028 + (y - 330) * 0.27]
                if len(pts) > 2: parts.append(mat(tube_path('st', [Vector((X(x), sgn * 12.7, Z(y))) for x, y in pts], 0.7, M['brs'], 4), M['brs']))
    band = cprism('band', cp([(930, 560), (1090, 540), (1095, 575), (940, 610)], 6), 14.5, 3.0)
    parts.append(mat(bevel(band, 0.4, 1), M['brs']))
    cap = cprism('cap', cp([(950, 625), (1060, 615), (1040, 665), (990, 675), (960, 662)], 10), 14.0, 4.0)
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
