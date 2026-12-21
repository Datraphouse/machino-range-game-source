# TARGETMASTER - "Voidfall Foundry Mark IX" thumbhole marksman carbine (violet, brushed steel, gold filigree).
# Part analysis (tgm_z1 / tgm_z2):
#  muzzle: slotted claw muzzle brake 50-120 (py 340-407), ringed collar 120-163, knurled barrel nut 197-240, barrel.
#  handguard: violet handguard 293-573 (py 273-400) with a toothed top rail (293-780), four glowing violet slots, an open coil
#    window with a gold-ringed spring + braided cable, vertical rib blocks under it, screws; gold-trimmed steel bar 573-780.
#  under: steel lower guard 360-780 (sloped front) with a front plate 273-367 and a knurled violet flashlight 247-360.
#  receiver: violet receiver 740-1077 (py 235-360) with a gold-framed "VOIDFALL FOUNDRY / MARK IX" plate, phoenix emblem,
#    "CAL VOID 9mm // SERIAL" line, side window, gold filigree, bolt release.
#  magazine: angled violet magazine 777-865 (py 404-654) with grey top lip and steel base.
#  lower: gunmetal skeleton lower with a trigger opening + knurled pistol grip + thumbhole (990-1096), exposed trigger.
#  stock: brushed-steel stock 1040-1327 (py 241-454) with a screwed side plate, gold corner filigree, black butt pad,
#    violet under-pad with a gold crest.
#  optic: violet post sight 859-896 on a gold base, violet holographic reticle frame 765-852.
# 1275 px ~ 900 mm -> 0.7 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'tgm', 'assets_leg_tgm', 'tgm.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 50, 370, 0.7
C0 = (-0.45, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrel', 'Guard', 'Receiver', 'Optic'], 'lower': ['Lower', 'Trigger', 'Mag'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())

def materials():
    base_materials()
    M['vio'] = wornH('tgm_vio', '#4a2a9a', '#3e2288', metal=0.9, rough=0.22, wear='#a890e8', edge=0.5, scratch=0.3, seed=12301)
    M['stl'] = wornH('tgm_stl', '#8a8c92', '#7a7c82', metal=1.0, rough=0.3, wear='#dadce2', edge=0.6, scratch=0.6, seed=12302)
    M['gm'] = wornH('tgm_gm', '#3a3c42', '#303238', metal=0.9, rough=0.3, wear='#90949c', edge=0.6, scratch=0.4, seed=12303)
    M['gld'] = wornH('tgm_gld', '#c8a058', '#b08840', metal=1.0, rough=0.22, wear='#f0dca0', edge=0.5, seed=12304)
    M['dk'] = wornH('tgm_dk', '#17171c', '#111116', metal=0.5, rough=0.45, wear='#45454e', edge=0.4, seed=12305)
    energy('vglow', '#a050ff', 3.0)

GLOW = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=60): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.5, n=3): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def filig(x0, y0, sgn, d, s=10, n=3):
    out = []
    for k in range(n):
        cx, cy = x0 + k * s * 1.6, y0 + (k % 2) * s * 0.6
        out.append(wire([(cx + s * math.cos(t * 0.75) * (1 - t / 13), cy + s * math.sin(t * 0.75) * (1 - t / 13)) for t in range(11)], sgn, d, M['gld'], 0.45))
    return out

def build_barrel():
    b = plathe('Barrel', [(X(160), 0), (X(160), 8.5), (X(300), 8.5), (X(300), 0)], 20, Z(370))
    parts = [mat(b, M['vio'])]
    mb = plathe('mb', [(X(50), 0), (X(50), 15.0), (X(120), 15.0), (X(120), 0)], 24, Z(373))
    for zc in (356, 390): through(mb, rrect(62, zc - 4, 105, zc + 4, 3), ch=0.3, hw=40)
    for sg in (1, -1): cut(mb, gbox('mf', X(58), X(44), -20.0, 20.0, Z(366), Z(380)))
    parts.append(mat(bevel(mb, 0.5, 1), M['vio']))
    parts.append(mat(plathe('mbb', [(X(47), 0), (X(47), 6.0), (X(52), 6.0), (X(52), 0)], 16, Z(373)), M['dk']))
    for a, b2, r, m in ((120, 163, 14.0, M['vio']), (138, 146, 14.8, M['gld']), (197, 240, 18.0, M['vio']), (240, 262, 13.0, M['vio']), (270, 293, 11.0, M['dk'])):
        o = plathe('c', [(X(a), 0), (X(a), r), (X(b2), r), (X(b2), 0)], 24, Z(370))
        parts.append(mat(bevel(o, 0.4, 1), m))
        if r == 18.0:
            for x in range(200, 238, 5): parts.append(mat(plathe('kn', [(X(x), 0), (X(x), r + 0.9), (X(x + 2), r + 0.9), (X(x + 2), 0)], 24, Z(370)), m))
    for sgn in (1, -1): parts.append(mat(bevel(cyl('bs', P(270, 378), 3.0, *yy(sgn, 10.0, 12.5), 'Y', 10), 0.3, 1), M['stl']))
    # flashlight
    fl = plathe('fl', [(X(247), 0), (X(247), 19.0), (X(290), 19.0), (X(296), 14.0), (X(360), 14.0), (X(360), 0)], 24, Z(440))
    parts.append(mat(bevel(fl, 0.4, 1), M['vio']))
    for x in range(252, 288, 5): parts.append(mat(plathe('fk', [(X(x), 0), (X(x), 19.9), (X(x + 2), 19.9), (X(x + 2), 0)], 24, Z(440)), M['vio']))
    parts.append(mat(plathe('lens', [(X(244), 0), (X(244), 14.0), (X(248), 14.0), (X(248), 0)], 20, Z(440)), M['dk']))
    return join('Barrel', parts)

def build_guard():
    g = oloft('Guard', ostep(293, 305, 275, 395, 16.0, 7, 6, 20.0, 273, 400) + ostep(305, 385, 273, 400, 20.0, 14, 10, 20.0, 273, 400) + ostep(385, 395, 273, 400, 24.0, 13, 10, 24.0, 273, 400) + ostep(395, 510, 273, 400, 24.0, 13, 10, 24.0, 273, 400) + ostep(510, 520, 273, 400, 21.0, 13, 10, 21.0, 273, 400) + ostep(520, 575, 273, 400, 21.0, 13, 10, 21.0, 273, 400), crown=0.65, sh=0.5)
    for x in (340, 393, 446, 499): through(g, rrect(x, 297, x + 42, 313, 7), ch=0.4, hw=40)
    pocket(g, rrect(390, 314, 505, 342, 8), 24.0, depth=8.0, sides=(1, -1), ch=0.6)
    for x in range(395, 570, 26): cut(g, gbox('rb', X(x + 8), X(x), -30.0, 30.0, Z(395), Z(345)) if False else gbox('rb', X(x + 6), X(x), 20.0, 30.0, Z(392), Z(345)))
    for x in range(395, 570, 26): cut(g, gbox('rb2', X(x + 6), X(x), -30.0, -20.0, Z(392), Z(345)))
    parts = [mat(g, M['vio'])]
    for x in (340, 393, 446, 499): GLOW.append(mat(gbox('sg', X(x + 42), X(x), -8.0, 8.0, Z(313), Z(297)), M['vglow']))
    rail = oloft('rail', ostep(293, 780, 255, 274, 14.0, 3, 1), crown=0.8)
    for x in range(300, 775, 14): cut(rail, gbox('rt', X(x + 7), X(x), -20.0, 20.0, Z(260), Z(252)))
    parts.append(mat(rail, M['dk']))
    for sgn in (1, -1):
        sp = [Vector((X(395 + t * 1.8), sgn * 18.0 + 6.0 * math.cos(t * 0.7), Z(328) + 6.0 * math.sin(t * 0.7))) for t in range(60)]
        parts.append(mat(tube_path('spr', sp, 1.5, M['stl'], 5), M['stl']))
        for x in (410, 440, 470, 495): parts.append(mat(bevel(cyl('gr', P(x, 328), 8.0, *yy(sgn, 15.0, 19.0), 'Y', 16) if False else plathe('gr', [(X(x), 0), (X(x), 8.5), (X(x + 3), 8.5), (X(x + 3), 0)], 16, Z(328), sgn * 18.0), 0.2, 1), M['gld']))
        parts.append(wire([(300, 318), (320, 318), (345, 318), (385, 318)], sgn, 20.0, M['gld'], 0.7))
        parts.append(wire([(540, 300), (560, 320), (580, 300), (600, 320), (620, 300)], sgn, 24.3, M['gld'], 0.7))
        for (x, y) in ((340, 330), (360, 345), (520, 330)): parts.append(mat(bevel(cyl('scr', P(x, y), 3.2, *yy(sgn, 16.0, 25.5), 'Y', 12), 0.3, 1), M['stl']))
    parts.append(mat(tube_path('cab', [Vector((X(x), 0.0, Z(y))) for x, y in ((505, 330), (540, 318), (575, 310), (620, 312))], 4.0, M['vio'], 8), M['vio']))
    # gold-trimmed steel bar
    bar = oloft('bar', ostep(573, 780, 318, 372, 25.0, 4, 3), crown=0.8)
    parts.append(mat(bar, M['stl']))
    for sgn in (1, -1):
        parts.append(PL([(590, 330), (775, 326), (775, 342), (590, 346)], sgn, 25.0, M['dk'], 0.8))
        parts += filig(600, 336, sgn, 25.9, 6, 9)
        parts.append(mat(bevel(cyl('bs2', P(600, 337), 5.0, *yy(sgn, 24.0, 27.5), 'Y', 12), 0.4, 1), M['stl']))
    return join('Guard', parts)

def build_lower():
    st = ostep(360, 380, 410, 470, 18.0, 5, 4, 22.0, 405, 500) + ostep(380, 700, 405, 500, 22.0, 6, 5, 22.0, 400, 485) + ostep(700, 780, 400, 485, 22.0, 6, 5, 22.0, 400, 440)
    l = oloft('Lower', st, crown=0.75, sh=0.55)
    pocket(l, rrect(420, 430, 690, 470, 12), 22.0, depth=4.0, sides=(1, -1), ch=0.6)
    for x in range(395, 700, 24):
        for sg in (1, -1): cut(l, gbox('lg', X(x + 5), X(x), sg * 19.0, sg * 40.0, Z(500), Z(472)))
    parts = [mat(l, M['gm'])]
    fp = cprism('fp', cp([(273, 475), (330, 462), (392, 462), (392, 500), (367, 515), (330, 527), (285, 527)], 6), 18.0, 3.0)
    parts.append(mat(bevel(fp, 0.5, 1), M['stl']))
    # skeleton lower: trigger opening + grip + thumbhole
    sk = cprism('sk', cp([(865, 400), (1040, 360), (1100, 420), (1100, 520), (1000, 545), (950, 565), (900, 565), (880, 500), (865, 440)], 14), 15.0, 5.0)
    through(sk, rrect(888, 425, 940, 545, 18), ch=0.6, hw=30)
    through(sk, rrect(990, 372, 1092, 462, 40), ch=0.6, hw=30)
    parts.append(mat(bevel(sk, 0.6, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(948, 470), (995, 470), (1005, 540), (958, 548)], sgn, 15.0, M['dk'], 1.4, 0.5))
        parts += filig(960, 400, sgn, 15.4, 7, 3)
        parts.append(wire([(950, 480), (975, 520), (990, 555)], sgn, 15.3, M['gld'], 0.6))
    return join('Lower', parts)

def build_receiver():
    st = ostep(573, 590, 250, 360, 22.0, 8, 6, 24.0, 236, 362) + ostep(590, 820, 236, 362, 24.0, 13, 10, 24.0, 236, 370) + ostep(820, 832, 236, 370, 28.0, 11, 8, 28.0, 236, 372) + ostep(832, 980, 236, 372, 28.0, 11, 8, 28.0, 236, 375) + ostep(980, 990, 236, 375, 24.0, 13, 10, 24.0, 236, 375) + ostep(990, 1060, 236, 375, 24.0, 13, 10, 23.0, 236, 375) + ostep(1060, 1078, 240, 360, 19.0, 8, 6, 17.0, 250, 350)
    r = oloft('Receiver', st, crown=0.65, sh=0.5)
    pocket(r, rrect(1000, 305, 1060, 322, 5), 26.0, depth=5.0, sides=(1, -1), ch=0.5)
    parts = [mat(r, M['vio'])]
    parts.append(mat(oloft('rtp', ostep(980, 1072, 228, 238, 14.0, 3, 1, 12.0, 230, 238), crown=0.8), M['gld']))
    parts.append(mat(oloft('rtp2', ostep(995, 1060, 222, 230, 7.0, 2, 1), crown=0.85), M['vio']))
    for sgn in (1, -1):
        bd = cprism('bd', cp([(827, 250), (977, 250), (977, 335), (827, 335)], 6), 1.2, 0.3, sgn * 27.6)
        parts.append(mat(bd, M['gld']))
        parts.append(PL([(832, 255), (972, 255), (972, 330), (832, 330)], sgn, 28.4, M['vio'], 0.8))
        parts += dstamp(['VOIDFALL', 'FOUNDRY'], 925, 282, sgn, 29.0, 58.0, M['gld'])
        parts += dstamp(['MARK IX'], 925, 318, sgn, 29.0, 26.0, M['gld'])
        parts += dstamp(['CAL VOID 9mm  SERIAL VF Y318'], 900, 348, sgn, 28.2, 120.0, M['gld'])
        # phoenix
        parts.append(PL([(855, 270), (866, 262), (877, 270), (872, 300), (866, 312), (860, 300)], sgn, 29.0, M['gld'], 0.6, 0.1))
        for f in (1, -1): parts.append(PL([(866 + f * 3, 275), (866 + f * 26, 262), (866 + f * 22, 280), (866 + f * 6, 290)], sgn, 29.0, M['gld'], 0.6, 0.1))
        parts += filig(600, 380, sgn, 22.6, 8, 4) if False else []
        parts.append(mat(bevel(cyl('br', P(905, 345), 5.0, *yy(sgn, 25.0, 29.0), 'Y', 14), 0.4, 1), M['gld']))
        parts.append(mat(bevel(gbox('sw', X(1060), X(990), *yy(sgn, 21.0, 27.0), Z(330), Z(298)), 0.6, 1), M['dk']) if False else mat(bevel(gbox('sw', X(1040), X(1004), *yy(sgn, 20.5, 22.0), Z(318), Z(308)), 0.3, 1), M['vio']))
    return join('Receiver', parts)

def build_mag():
    m = cprism('Mag', cp([(782, 404), (868, 404), (850, 600), (815, 654), (765, 645), (762, 600)], 10), 15.0, 4.0)
    parts = [mat(bevel(m, 0.6, 1), M['vio'])]
    parts.append(mat(bevel(cprism('mt', cp([(780, 404), (870, 404), (866, 432), (780, 432)], 4), 17.0, 3.0), 0.4, 1), M['stl']))
    parts.append(mat(bevel(cprism('mbs', cp([(765, 612), (818, 612), (812, 652), (772, 656)], 5), 16.5, 3.0), 0.4, 1), M['stl']))
    for sgn in (1, -1):
        for y in range(450, 590, 26): parts.append(PL([(790 - (y - 440) * 0.06, y), (852 - (y - 440) * 0.08, y), (850 - (y - 440) * 0.08, y + 8), (790 - (y - 440) * 0.06, y + 8)], sgn, 15.0, M['gm'], 0.8))
        parts += filig(795, 470, sgn, 15.6, 6, 2)
    return join('Mag', parts)

def build_stock():
    st = ostep(1040, 1055, 245, 450, 16.0, 7, 6, 19.0, 241, 454) + ostep(1055, 1110, 241, 454, 19.0, 9, 8, 19.0, 241, 454) + ostep(1110, 1120, 241, 454, 23.0, 13, 10, 23.0, 241, 454) + ostep(1120, 1290, 241, 454, 23.0, 13, 10, 22.0, 241, 454) + ostep(1290, 1327, 238, 458, 26.0, 13, 10, 26.0, 238, 458)
    s = oloft('Stock', st, crown=0.65, sh=0.5)
    CUT(s, [(1040, 360), (1092, 372), (1096, 454), (1040, 454)])
    parts = [mat(s, M['stl'])]
    for x in range(1130, 1285, 22): parts.append(mat(oloft('stt', ostep(x, x + 14, 233, 242, 8.0, 2, 1), crown=0.85), M['gm']))
    for sgn in (1, -1):
        parts.append(PL([(1120, 315), (1285, 315), (1285, 440), (1130, 440)], sgn, 24.0, M['stl'], 1.6, 0.6))
        parts.append(PL([(1142, 395), (1240, 395), (1250, 405), (1150, 405)], sgn, 25.4, M['gm'], 0.6, 0.2))
        for (x, y) in ((1135, 330), (1275, 352), (1265, 415), (1140, 430)): parts.append(mat(bevel(cyl('ss', P(x, y), 3.4, *yy(sgn, 24.0, 27.6), 'Y', 12), 0.3, 1), M['stl']))
        parts += filig(1215, 335, sgn, 25.8, 7, 3)
        parts += filig(1090, 290, sgn, 24.3, 6, 3)
    bp = oloft('bp', ostep(1290, 1328, 236, 460, 26.5, 6, 5), crown=0.82)
    parts.append(mat(bp, M['dk']))
    pad = cprism('pad', cp([(1090, 450), (1205, 450), (1210, 540), (1190, 560), (1095, 558)], 8), 16.0, 4.0)
    parts.append(mat(bevel(pad, 0.5, 1), M['vio']))
    for sgn in (1, -1):
        parts.append(PL([(1170, 480), (1185, 500), (1170, 535), (1155, 500)], sgn, 16.0, M['gld'], 1.0, 0.3))
    parts.append(mat(oloft('srl', ostep(1050, 1280, 236, 246, 12.0, 3, 1), crown=0.8), M['gm']))
    return join('Stock', parts)

def build_optic():
    base = oloft('Optic', ostep(852, 965, 200, 230, 12.0, 3, 1), crown=0.8)
    parts = [mat(base, M['gld'])]
    post = oloft('post', ostep(858, 896, 150, 202, 9.0, 3, 1, 10.0, 160, 202), crown=0.8)
    parts.append(mat(post, M['vio']))
    GLOW.append(mat(gbox('pg', X(890), X(864), -10.6, 10.6, Z(195), Z(160)), M['vglow']))
    fr = [(767, 125), (850, 125), (850, 228), (767, 228), (767, 125)]
    GLOW.append(mat(tube_path('hf', [Vector((X(x), 0.0, Z(y))) for x, y in fr], 0.8, M['vglow'], 4), M['vglow']))
    for a, b in (((808, 125), (808, 228)), ((767, 172), (850, 172)), ((808, 130), (838, 172)), ((838, 172), (808, 215)), ((808, 215), (778, 172)), ((778, 172), (808, 130))):
        GLOW.append(mat(tube_path('hr', [Vector((X(a[0]), 0.0, Z(a[1]))), Vector((X(b[0]), 0.0, Z(b[1])))], 0.6, M['vglow'], 4), M['vglow']))
    parts.append(mat(bevel(gbox('hpost', X(812), X(804), -3.0, 3.0, Z(236), Z(226)), 0.3, 1), M['dk']))
    return join('Optic', parts)
TRG = [(888, 425), (902, 425), (905, 455), (893, 468), (886, 462), (896, 450)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Guard'] = build_guard(); O['Lower'] = build_lower(); O['Receiver'] = build_receiver()
    O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gld'])
    O['GlowVio'] = join('GlowVio', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(892, 425), 'Mag': P3(820, 404)})

run(build_all, 'tgm')
