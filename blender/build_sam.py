# SMALL AND MIGHTY - "Voidfall Foundry / Model Voidhawk" crystal-core compact pistol (gunmetal, gold, violet).
# The photo is a 3/4 view tilted ~9 deg, so it was levelled first (refs/leg/sam_level.png); coordinates come from sam_z1.
# Part analysis:
#  compensator: octagonal gunmetal block 330-530 (py 240-415) - front face with an upper violet port and a lower dark bore,
#    side windows (rounded slot, triangle, slot) showing violet glow, gold eagle + "VOIDFALL FOUNDRY" stamp.
#  slide front: section 529-640 with its own seam, gold eagle and model text.
#  slide: gunmetal slide 640-980 (top py 228) with a gold lattice frame holding three hex violet crystals (712-885),
#    a gold triangle truss at 600-680, gold beavertail/hammer at the rear.
#  optic: gunmetal mini red-dot 772-949 with a cyan screen + gold hawk emblem, side button plate.
#  frame: violet frame 690-985 with gold filigree, model text; exposed gold trigger; gold thumb lever.
#  grip: violet grip with a dark rubber back panel, gold base plate + pin.
# 650 px ~ 230 mm -> 0.354 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'sam', 'assets_leg_sam', 'sam.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 330, 300, 0.354
C0 = (-0.12, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 1.6, C0[1] + dy * 1.6, C0[2] + dz * 1.6)
SHOTS = {'side': (rel(0.0, 0.75, 0.0), C0), 'hero': (rel(0.42, 0.5, 0.18), C0),
         'q_front_hi': (rel(0.42, 0.35, 0.28), C0), 'q_rear_hi': (rel(-0.42, 0.35, 0.28), C0),
         'q_front_low': (rel(0.42, -0.38, -0.15), C0), 'q_rear_right': (rel(-0.42, -0.42, 0.15), C0),
         'front': (rel(0.75, 0.0, 0.0), C0), 'rear': (rel(-0.75, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.75), C0), 'under': (rel(0.0, 0.001, -0.75), C0)}
GROUPS = {'upper': ['Slide', 'Comp', 'Optic'], 'lower': ['Frame', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['gm'] = wornH('sam_gm', '#5a5c62', '#4a4c52', metal=1.0, rough=0.3, wear='#b8bac0', edge=0.6, scratch=0.6, seed=12201)
    M['gld'] = wornH('sam_gld', '#c8a058', '#b08840', metal=1.0, rough=0.22, wear='#f0dca0', edge=0.5, seed=12202)
    M['vio'] = wornH('sam_vio', '#4a2a7a', '#3e2268', metal=0.3, rough=0.45, wear='#9a80c8', edge=0.4, seed=12203)
    M['dk'] = wornH('sam_dk', '#1c1c22', '#16161a', metal=0.4, rough=0.55, wear='#4a4a52', edge=0.4, seed=12204)
    M['cry'] = wornH('sam_cry', '#7a40d0', '#6030b0', metal=0.3, rough=0.1, wear='#d0b0ff', edge=0.3, seed=12205)
    energy('vglow', '#9a50ff', 2.6); energy('cyan', '#40f0f0', 2.0)

GLOW = []; GLOWC = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=40): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.5, n=4): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def eagle(cx, cy, sgn, d, s=1.0):
    out = [PL([(cx - 4 * s, cy - 4 * s), (cx + 4 * s, cy - 4 * s), (cx + 3 * s, cy + 10 * s), (cx, cy + 14 * s), (cx - 3 * s, cy + 10 * s)], sgn, d, M['gld'], 0.6, 0.1)]
    for f in (1, -1):
        out.append(PL([(cx + f * 3 * s, cy - 2 * s), (cx + f * 22 * s, cy - 12 * s), (cx + f * 18 * s, cy - 2 * s), (cx + f * 12 * s, cy + 6 * s), (cx + f * 3 * s, cy + 4 * s)], sgn, d, M['gld'], 0.6, 0.1))
    return out

def build_comp():
    st = ostep(330, 340, 250, 405, 12.0, 6, 6, 16.0, 240, 415) + ostep(340, 528, 240, 415, 16.0, 7, 7, 16.0, 240, 415)
    c = oloft('Comp', st, crown=0.65, sh=0.55)
    through(c, rrect(398, 285, 436, 326, 7), ch=0.4, hw=30)
    CUT(c, [(445, 326), (472, 285), (499, 326)])
    through(c, rrect(482, 285, 518, 326, 7), ch=0.4, hw=30) if False else through(c, rrect(505, 285, 520, 326, 5), ch=0.4, hw=30)
    cut(c, plathe('pt', [(X(320), 0), (X(320), 9.5), (X(345), 9.5), (X(345), 0)], 20, Z(292)))
    cut(c, plathe('bo', [(X(320), 0), (X(320), 8.0), (X(345), 8.0), (X(345), 0)], 20, Z(355)))
    parts = [mat(c, M['gm'])]
    GLOW.append(mat(gbox('wg', X(522), X(396), -6.0, 6.0, Z(328), Z(283)), M['vglow']))
    GLOW.append(mat(plathe('pg', [(X(338), 0), (X(338), 9.6), (X(346), 9.6), (X(346), 0)], 20, Z(292)), M['vglow']))
    parts.append(mat(plathe('bi', [(X(343), 0), (X(343), 8.1), (X(349), 8.1), (X(349), 0)], 20, Z(355)), M['dk']))
    for sgn in (1, -1):
        parts += eagle(418, 363, sgn, 16.2, 0.75)
        parts += dstamp(['VOIDFALL FOUNDRY'], 470, 350, sgn, 16.2, 40.0, M['gld'])
        parts += dstamp(['MODEL VOIDHAWK'], 470, 362, sgn, 16.2, 34.0, M['gld'])
    return join('Comp', parts)

def build_slide():
    st = ostep(528, 640, 240, 345, 15.5, 6, 3, 15.5, 236, 345) + ostep(640, 655, 236, 345, 14.0, 6, 3, 15.0, 228, 345) + ostep(655, 965, 228, 345, 15.0, 6, 3, 14.0, 228, 342) + ostep(965, 980, 228, 342, 12.0, 5, 3, 10.0, 232, 335)
    s = oloft('Slide', st, crown=0.7, sh=0.55)
    for x in range(905, 960, 10): cut(s, gbox('ser', X(x + 4), X(x), 12.0, 20.0, Z(330), Z(240))); cut(s, gbox('ser2', X(x + 4), X(x), -20.0, -12.0, Z(330), Z(240)))
    hexes = [(752, 293), (807, 293), (860, 293)]
    for (cx, cy) in hexes:
        through(s, cp([(cx - 20, cy - 24), (cx + 20, cy - 24), (cx + 28, cy), (cx + 20, cy + 24), (cx - 20, cy + 24), (cx - 28, cy)], 3) and rrect(cx - 22, cy - 24, cx + 22, cy + 24, 10), ch=0.4, hw=30)
    parts = [mat(s, M['gm'])]
    for (cx, cy) in hexes:
        cr = plathe('cry', [(X(cx - 18), 0), (X(cx - 18), 7.0), (X(cx - 8), 9.5), (X(cx + 8), 9.5), (X(cx + 18), 7.0), (X(cx + 18), 0)], 7, Z(cy))
        parts.append(mat(cr, M['cry']))
        GLOW.append(mat(plathe('cg', [(X(cx - 5), 0), (X(cx - 5), 9.9), (X(cx + 5), 9.9), (X(cx + 5), 0)], 7, Z(cy)), M['vglow']))
    for sgn in (1, -1):
        for (cx, cy) in hexes:
            hx = [(cx - 22, cy - 26), (cx + 22, cy - 26), (cx + 31, cy), (cx + 22, cy + 26), (cx - 22, cy + 26), (cx - 31, cy)]
            parts.append(wire(hx + [hx[0]], sgn, 15.2, M['gld'], 1.4, 5))
        parts.append(wire([(705, 262), (890, 262), (950, 238), (935, 318), (705, 320), (705, 262)], sgn, 15.0, M['gld'], 1.2, 4))
        parts.append(wire([(600, 335), (640, 278), (680, 335), (600, 335)], sgn, 15.3, M['gld'], 1.3, 4))
        parts.append(wire([(615, 330), (640, 295), (665, 330)], sgn, 15.3, M['gld'], 0.7, 4))
        parts += eagle(565, 300, sgn, 15.8, 0.8)
        parts += dstamp(['VOIDHAWK VIV'], 585, 282, sgn, 15.2, 38.0, M['gld'])
    # beavertail / hammer gold
    parts.append(mat(bevel(cprism('bt', cp([(940, 325), (972, 312), (985, 318), (975, 345), (945, 345)], 3), 9.0, 2.0), 0.4, 1), M['gld']))
    return join('Slide', parts)

def build_optic():
    b = oloft('Optic', ostep(772, 790, 175, 228, 12.0, 4, 1, 13.0, 140, 228) + ostep(790, 930, 140, 228, 13.0, 5, 1, 13.0, 150, 228) + ostep(930, 950, 160, 228, 12.0, 4, 1, 11.0, 175, 228), crown=0.75)
    through(b, rrect(782, 150, 850, 205, 6), ch=0.3, hw=30)
    parts = [mat(b, M['gm'])]
    GLOWC.append(mat(gbox('scr', X(850), X(782), -1.0, 1.0, Z(205), Z(150)), M['cyan']))
    for sgn in (1, -1):
        parts.append(PL([(830, 192), (920, 192), (920, 220), (830, 220)], sgn, 13.0, M['dk'], 1.2))
        for x in (848, 880): parts.append(mat(bevel(cyl('ob', P(x, 206), 4.5, *yy(sgn, 13.5, 15.5), 'Y', 12), 0.3, 1), M['gm']))
        GLOWC.append(mat(gbox('hk', X(872), X(858), *yy(sgn, 12.9, 13.6), Z(180), Z(160)), M['cyan']))
    return join('Optic', parts)

def build_frame():
    st = ostep(690, 705, 345, 400, 10.0, 4, 3, 14.0, 340, 420) + ostep(705, 985, 340, 420, 14.0, 5, 4, 13.0, 340, 400)
    f = oloft('Frame', st, crown=0.82, sh=0.55)
    parts = [mat(f, M['vio'])]
    for sgn in (1, -1):
        parts.append(wire([(705, 345), (760, 360), (800, 395), (850, 360), (900, 395), (950, 360)], sgn, 14.3, M['gld'], 0.9))
        parts.append(wire([(860, 365), (920, 420), (960, 370)], sgn, 14.3, M['gld'], 0.9))
        parts += dstamp(['VOIDFALL VOIDHAWK'], 905, 368, sgn, 13.5, 36.0, M['gld'])
        for (x, y) in ((746, 352), (800, 352)): parts.append(mat(bevel(cyl('pn', P(x, y), 2.5, *yy(sgn, 12.0, 14.8), 'Y', 10), 0.3, 1), M['gm']))
        parts.append(mat(bevel(gbox('thl', X(860), X(822), *yy(sgn, 13.5, 17.0), Z(496), Z(478)), 0.6, 1), M['gld']))
    return join('Frame', parts)

GRIP = [(765, 420), (960, 400), (965, 540), (980, 675), (968, 712), (830, 712), (828, 600), (805, 520), (770, 470)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 14), 14.0, 5.0)
    parts = [mat(bevel(g, 0.8, 1), M['vio'])]
    for sgn in (1, -1):
        parts.append(PL([(892, 425), (958, 420), (962, 625), (900, 630)], sgn, 14.0, M['dk'], 1.6, 0.6))
        parts.append(PL([(905, 620), (958, 618), (960, 665), (905, 668)], sgn, 14.0, M['gld'], 1.2, 0.4))
        parts.append(wire([(908, 664), (930, 625), (956, 664)], sgn, 15.4, M['vio'], 0.6))
        parts.append(mat(bevel(cyl('gpn', P(905, 685), 4.0, *yy(sgn, 13.0, 15.6), 'Y', 12), 0.3, 1), M['gld']))
        for y in range(440, 610, 12): parts.append(mat(gbox('st', X(952), X(900), *yy(sgn, 15.4, 16.0), Z(y + 4), Z(y)), M['dk']))
    parts.append(mat(bevel(gbox('gb', X(975), X(825), -15.5, 15.5, Z(718), Z(705)), 0.8, 1), M['vio']))
    return join('Grip', parts)
TRG = [(760, 420), (782, 418), (788, 445), (775, 478), (762, 482), (772, 448)]

def build_all():
    materials()
    O = {}
    O['Comp'] = build_comp(); O['Slide'] = build_slide(); O['Optic'] = build_optic(); O['Frame'] = build_frame(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gld'])
    O['GlowVio'] = join('GlowVio', GLOW); O['GlowCyan'] = join('GlowCyan', GLOWC)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(770, 420), 'Slide': P3(800, 290)})

run(build_all, 'sam')
