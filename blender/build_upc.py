# UPPER CLASS - "Aegis Core" iridescent bullpup drum rifle (violet-teal chrome, steel, carbon weave, violet rounds).
# 3/4 photo tilted ~6.8 deg -> levelled refs/leg/upc_level.png. Coordinates from upc_z1 mapped back to the level grid.
# Part analysis:
#  muzzle: octagonal steel muzzle block 241-299 with a ringed bore (centre py 327).
#  barrel: iridescent barrel tube 291-591 (py 299-366) with a dotted vent field, shield emblem + model text;
#    upper shroud 249-591 (py 252-299) with glowing violet script channel.
#  top: flat steel top rail 484-1041 (py 245-274), front post 666-691, red-dot body 731-870 with holo reticle.
#  drum: revolving drum 577-656 with six violet-tipped rounds on its front face, framed by an engraved plate 620-691.
#  receiver: window 663-777 showing a violet core cylinder in a brass cradle, rear receiver 777-1041 with an engraved steel
#    insert, LEDs and knob; butt end 1006-1070.
#  lower: skeleton frame - forward-raked front grip with carbon panel and an opening, carbon recoil rod 684-856,
#    thumbhole 841-891, rear carbon stock panel 856-1027, bottom bar sloping from (463,577) to (1041,441).
# 830 px ~ 760 mm -> 0.92 mm/px.
import os, math
from mathutils import Vector
GID, ASSETS, GLB = 'upc', 'assets_leg_upc', 'upc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 241, 327, 0.92
C0 = (-0.39, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.8, 0.0), C0), 'hero': (rel(1.0, 1.15, 0.42), C0),
         'q_front_hi': (rel(1.0, 0.8, 0.62), C0), 'q_rear_hi': (rel(-1.0, 0.8, 0.62), C0),
         'q_front_low': (rel(1.0, -0.9, -0.35), C0), 'q_rear_right': (rel(-1.0, -1.0, 0.35), C0),
         'front': (rel(1.8, 0.0, 0.0), C0), 'rear': (rel(-1.8, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.8), C0), 'under': (rel(0.0, 0.001, -1.8), C0)}
GROUPS = {'upper': ['Barrel', 'Receiver', 'Optic'], 'lower': ['Frame', 'Trigger', 'Drum'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'weave.py'), encoding='utf8').read())

def materials():
    base_materials()
    M['iri'] = wornH('upc_iri', '#3a3a8a', '#1e5a6a', metal=1.0, rough=0.18, wear='#b0a8e8', edge=0.5, scratch=0.3, seed=12601)
    M['stl'] = wornH('upc_stl', '#9a9ca4', '#8a8c94', metal=1.0, rough=0.25, wear='#e0e2ea', edge=0.6, scratch=0.5, seed=12602)
    M['carb'] = wornH('upc_carb', '#5a5a78', '#3a3a52', metal=0.4, rough=0.35, wear='#c8c8e0', edge=0.4, scratch=0.2, pits=0.6, seed=12603)
    add_weave(M['carb'], 3.2, '#a8a8d8', 0.6)
    M['brs'] = wornH('upc_brs', '#c8a868', '#a88848', metal=1.0, rough=0.25, wear='#f0dcb0', edge=0.5, seed=12604)
    M['dk'] = wornH('upc_dk', '#18181e', '#121216', metal=0.5, rough=0.45, wear='#45454e', edge=0.4, seed=12605)
    M['cry'] = wornH('upc_cry', '#6a30c0', '#5020a0', metal=0.3, rough=0.1, wear='#c8a0ff', edge=0.3, seed=12606)
    energy('vglow', '#a060ff', 2.8)

GLOW = []
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def CUT(ob, pts, h=80): cut(ob, _flat_prism('c', PP(pts), 'Y', -h, h))
def wire(pts, sgn, y, m, r=0.5, n=3): return mat(tube_path('w', [Vector((X(x), sgn * y, Z(py))) for x, py in pts], r, m, n), m)
def ring(a, b, r, zc, m, seg=28): return mat(bevel(plathe('rg', [(X(a), 0), (X(a), r), (X(b), r), (X(b), 0)], seg, Z(zc)), 0.5, 1), m)

def build_barrel():
    rb = 33 * MMPX
    t = plathe('Barrel', [(X(291), 0), (X(291), rb), (X(591), rb), (X(591), 0)], 32, Z(333))
    parts = [mat(bevel(t, 0.6, 1), M['iri'])]
    # dotted vent field: shallow drilled dimples via small cylinders cut in rows
    for row, zz in enumerate((322, 334, 346)):
        for x in range(440, 585, 9):
            dz = (333 - zz) * MMPX
            yy0 = math.sqrt(max(rb * rb - dz * dz, 1))
            for sgn in (1, -1): cut(t, cyl('vd', P(x + (row % 2) * 4, zz), 1.6, *yy(sgn, yy0 - 1.2, yy0 + 3), 'Y', 8))
    mb = oloft('mb', ostep(241, 299, 296, 372, 30.0, 10, 9), crown=0.7)
    cut(mb, plathe('bo', [(X(236), 0), (X(236), 15.0), (X(270), 15.0), (X(270), 0)], 24, Z(330)))
    parts.append(mat(mb, M['stl']))
    parts.append(ring(236, 242, 19.0, 330, M['stl']))
    parts.append(mat(plathe('bd', [(X(268), 0), (X(268), 15.2), (X(272), 15.2), (X(272), 0)], 24, Z(330)), M['dk']))
    sh = oloft('sh', ostep(249, 265, 258, 300, 22.0, 9, 5, 26.0, 252, 300) + ostep(265, 591, 252, 300, 26.0, 11, 5, 26.0, 252, 300), crown=0.6, sh=0.5)
    pocket(sh, rrect(320, 262, 500, 290, 6), 26.0, depth=4.0, sides=(1, -1), ch=0.5)
    parts.append(mat(sh, M['iri']))
    for sgn in (1, -1):
        for (a, b2, y) in ((330, 400, 268), (410, 470, 268), (330, 380, 283), (392, 495, 283)):
            GLOW.append(mat(gbox('gs', X(b2), X(a), *yy(sgn, 21.5, 22.6), Z(y + 3), Z(y - 3)), M['vglow']))
        parts.append(PL([(325, 340), (350, 335), (360, 352), (348, 368), (325, 362)], sgn, rb - 3.0, M['stl'], 1.0, 0.3) if False else PL([(326, 342), (352, 342), (352, 360), (339, 368), (326, 360)], sgn, 26.0, M['stl'], 0.8, 0.2))
        parts += dstamp(['AEGIS CORE  MOD 6'], 400, 340, sgn, 29.5, 70.0, M['stl'])
    for x in (299, 340, 380, 420, 585): parts.append(ring(x, x + 8, rb + 2.5 if x in (299, 585) else rb + 1.6, 333, M['stl']))
    return join('Barrel', parts)

def build_receiver():
    st = ostep(577, 591, 255, 375, 28.0, 12, 9, 32.0, 245, 380) + ostep(591, 777, 245, 380, 32.0, 14, 11, 32.0, 245, 375) + ostep(777, 790, 245, 375, 36.0, 15, 11, 36.0, 245, 360) + ostep(790, 1006, 245, 360, 36.0, 15, 11, 34.0, 245, 356) + ostep(1006, 1070, 245, 440, 34.0, 14, 11, 30.0, 248, 438)
    r = oloft('Receiver', st, crown=0.6, sh=0.5)
    for x in range(600, 1000, 34):
        if 655 < x < 785: continue
        for sg in (1, -1): cut(r, gbox('sg', X(x + 6), X(x), sg * 28.0, sg * 50.0, Z(372), Z(336)))
    through(r, rrect(663, 284, 777, 366, 10), ch=0.8, hw=60)
    pocket(r, rrect(890, 280, 1000, 330, 6), 36.0, depth=5.0, sides=(1, -1), ch=0.6)
    parts = [mat(r, M['iri'])]
    parts.append(mat(plathe('cc', [(X(672), 0), (X(672), 22.0), (X(768), 22.0), (X(768), 0)], 24, Z(325)), M['cry']))
    GLOW.append(mat(plathe('ccg', [(X(690), 0), (X(690), 22.8), (X(750), 22.8), (X(750), 0)], 24, Z(325)), M['vglow']))
    parts.append(mat(bevel(gbox('cr', X(776), X(664), -26.0, 26.0, Z(366), Z(350)), 0.6, 1), M['brs']))
    for x in (672, 760): parts.append(mat(bevel(gbox('crb', X(x + 8), X(x), -26.0, 26.0, Z(352), Z(300)), 0.5, 1), M['brs']))
    rail = oloft('rail', ostep(484, 1041, 236, 252, 8.0, 3, 1), crown=0.8)
    for x in range(500, 1030, 16): cut(rail, gbox('rt', X(x + 8), X(x), -30.0, 30.0, Z(243), Z(236)))
    parts.append(mat(rail, M['stl']))
    for (a, b2, h, w) in ((600, 660, 6, 24.0), (790, 880, 4, 28.0), (890, 1000, 8, 26.0), (1006, 1060, 3, 22.0), (300, 470, 5, 16.0), (320, 400, 2, 22.0), (400, 470, 9, 10.0), (668, 728, 11, 16.0), (900, 960, 12, 14.0), (1010, 1050, 7, 14.0), (262, 292, 10, 12.0), (500, 540, 14, 10.0), (560, 590, 16, 8.0)):
        parts.append(mat(oloft('tp', ostep(a, b2, 245 - h if a > 480 else 252 - h, 246 if a > 480 else 253, w, 3, 1), crown=0.85), M['stl']))
    for sgn in (1, -1):
        parts.append(PL([(780, 255), (885, 255), (885, 280), (780, 280)], sgn, 36.0, M['stl'], 1.2, 0.4))
        for x in range(790, 880, 12): parts.append(wire([(x, 276), (x + 6, 260), (x + 12, 276)], sgn, 37.3, M['dk'], 0.5))
        parts.append(PL([(895, 285), (995, 285), (995, 325), (895, 325)], sgn, 31.0, M['stl'], 1.6, 0.5))
        for x in range(905, 990, 14): parts.append(wire([(x, 320), (x + 7, 292), (x + 14, 320)], sgn, 32.7, M['dk'], 0.5))
        parts.append(mat(bevel(cyl('kn', P(868, 302), 6.0, *yy(sgn, 33.0, 39.0), 'Y', 16), 0.5, 1), M['brs']))
        for k in range(3): GLOW.append(mat(gbox('led', X(848), X(838), *yy(sgn, 30.0, 36.6), Z(292 + k * 10), Z(286 + k * 10)), M['vglow']))
        parts.append(PL([(1006, 250), (1066, 252), (1066, 436), (1006, 436)], sgn, 30.0, M['stl'], 2.0, 0.8))
    # front post + optic
    parts.append(mat(bevel(gbox('fp', X(691), X(666), -8.0, 8.0, Z(240), Z(227)), 0.6, 1), M['stl']))
    return join('Receiver', parts)

def build_optic():
    o = oloft('Optic', ostep(731, 750, 222, 240, 16.0, 5, 3, 20.0, 213, 240) + ostep(750, 870, 213, 240, 20.0, 6, 4, 18.0, 216, 240), crown=0.7)
    through(o, rrect(760, 218, 800, 236, 4), ch=0.4, hw=40)
    parts = [mat(o, M['dk'])]
    for x in (812, 850): parts.append(mat(bevel(cyl('ok', P(x, 226), 5.0, -22.0, 22.0, 'Y', 16), 0.4, 1), M['stl']))
    fr = [(722, 192), (750, 162), (800, 160), (832, 190), (790, 212), (760, 212), (722, 192)]
    GLOW.append(mat(tube_path('hr', [Vector((X(x), 0.0, Z(y))) for x, y in fr], 0.7, M['vglow'], 4), M['vglow']))
    for a, b in (((750, 162), (775, 212)), ((800, 160), (775, 212)), ((722, 192), (832, 190))):
        GLOW.append(mat(tube_path('hl', [Vector((X(a[0]), 0.0, Z(a[1]))), Vector((X(b[0]), 0.0, Z(b[1])))], 0.5, M['vglow'], 4), M['vglow']))
    parts.append(mat(bevel(gbox('opost', X(779), X(771), -2.0, 2.0, Z(216), Z(210)), 0.3, 1), M['dk']))
    return join('Optic', parts)

def build_drum():
    rd = 68.0; DZ = 446
    d = plathe('Drum', [(X(562), 0), (X(562), rd - 9), (X(570), rd - 2), (X(585), rd - 2), (X(592), rd + 2), (X(628), rd + 2), (X(636), rd - 4), (X(650), rd - 4), (X(656), rd - 6), (X(656), 0)], 40, Z(DZ))
    parts = [mat(bevel(d, 0.6, 1), M['stl'])]
    for k in range(6):
        a = 2 * math.pi * k / 6 + math.pi / 6
        cy, cz = rd * 0.62 * math.sin(a), Z(DZ) + rd * 0.62 * math.cos(a)
        rnd = plathe('rd', [(X(574), 0), (X(574), 13.0), (X(586), 13.0), (X(586), 0)], 20, cz, cy) if False else None
        rr = cyl('rd', (X(580), cy, cz), 14.5, 0, 0, 'X', 20) if False else None
        o = plathe('rd', [(X(554), 0), (X(554), rd * 0.24), (X(572), rd * 0.24), (X(572), 0)], 20, cz)
        o.location.y += cy
        o.data.transform(__import__('mathutils').Matrix.Translation((0, cy, 0))); o.location.y -= cy
        parts.append(mat(o, M['brs']))
        g = plathe('rg', [(X(552), 0), (X(552), rd * 0.17), (X(556), rd * 0.17), (X(556), 0)], 20, cz)
        g.data.transform(__import__('mathutils').Matrix.Translation((0, cy, 0)))
        GLOW.append(mat(g, M['vglow']))
    for x in (563, 607, 642): parts.append(ring(x, x + 6, rd + (3.5 if x == 607 else 0.5), DZ, M['brs'], 40))
    # engraved frame plate behind the drum
    for sgn in (1, -1):
        p = cprism('dp', cp([(620, 300), (691, 300), (691, 520), (620, 520)], 6), 4.0, 1.2, sgn * 34.0)
        parts.append(mat(bevel(p, 0.4, 1), M['iri']))
        parts.append(PL([(632, 330), (680, 330), (680, 505), (632, 505)], sgn, 36.0, M['stl'], 1.0, 0.3))
        for y in range(340, 500, 18): parts.append(wire([(638, y + 8), (656, y), (674, y + 8)], sgn, 37.2, M['dk'], 0.5))
    return join('Drum', parts)

def build_frame():
    # skeleton lower: front raked grip, bottom bar, thumbhole, trigger opening
    fr = cprism('Frame', cp([(400, 366), (591, 366), (591, 400), (560, 400), (560, 520), (650, 520), (650, 490), (1041, 441), (1041, 480), (700, 560), (540, 590), (480, 590), (462, 570), (405, 400)], 12), 22.0, 6.0)
    through(fr, [(482, 395), (545, 395), (545, 505), (515, 520)], ch=0.8, hw=40)
    for x in range(720, 1030, 30):
        zt = 441 + (1041 - x) * 0.17
        for sg in (1, -1): cut(fr, gbox('fg', X(x + 6), X(x), sg * 19.5, sg * 40.0, Z(zt + 30), Z(zt + 6)))
    parts = [mat(bevel(fr, 0.8, 1), M['iri'])]
    for sgn in (1, -1):
        parts.append(PL([(415, 405), (470, 400), (505, 540), (478, 568)], sgn, 22.0, M['carb'], 2.0, 0.8))
        for y in range(415, 560, 9): parts.append(wire([(420 + (y - 405) * 0.38, y), (468 + (y - 400) * 0.25, y - 4)], sgn, 24.15, M['dk'], 0.3))
        parts.append(PL([(560, 545), (700, 530), (700, 548), (565, 565)], sgn, 22.0, M['carb'], 1.6, 0.6))
        parts += dstamp(['CLASS A'], 640, 548, sgn, 23.7, 40.0, M['stl'])
        for (x, y) in ((475, 575), (600, 560), (1020, 455)): parts.append(mat(bevel(cyl('fs', P(x, y), 4.0, *yy(sgn, 19.0, 24.5), 'Y', 12), 0.3, 1), M['brs']))
    # carbon recoil rod
    rod = plathe('rod', [(X(684), 0), (X(684), 22.0), (X(700), 24.0), (X(856), 24.0), (X(856), 0)], 28, Z(410))
    parts.append(mat(bevel(rod, 0.5, 1), M['carb']))
    for x in (684, 760, 850): parts.append(ring(x, x + 8, 25.5, 410, M['stl']))
    return join('Frame', parts)

def build_stock():
    s = cprism('Stock', cp([(790, 356), (1006, 356), (1027, 440), (1027, 470), (870, 485), (856, 440), (841, 406), (891, 406), (891, 363), (841, 363)], 10), 26.0, 6.0)
    through(s, rrect(841, 363, 891, 406, 18), ch=0.8, hw=40)
    for x in range(800, 845, 14):
        for sg in (1, -1): cut(s, gbox('sgv', X(x + 5), X(x), sg * 23.5, sg * 40.0, Z(470), Z(360)))
    parts = [mat(bevel(s, 0.8, 1), M['iri'])]
    for (a, b2, h, w) in ((800, 850, 4, 20.0), (900, 1000, 7, 18.0)):
        parts.append(mat(oloft('stp', ostep(a, b2, 356 - h, 357, w, 3, 1), crown=0.85), M['stl']))
    for sgn in (1, -1):
        parts.append(PL([(900, 365), (1000, 365), (1015, 440), (905, 465)], sgn, 26.0, M['carb'], 2.0, 0.8))
        for y in range(372, 460, 9): parts.append(wire([(904, y), (1002 + (y - 365) * 0.15, y)], sgn, 28.15, M['dk'], 0.3))
        parts.append(PL([(960, 410), (990, 405), (995, 430), (965, 435)], sgn, 28.0, M['dk'], 1.2, 0.4))
    return join('Stock', parts)
TRG = [(800, 441), (812, 441), (816, 470), (804, 482), (798, 478), (806, 465)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Drum'] = build_drum()
    O['Frame'] = build_frame(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['brs'])
    O['GlowVio'] = join('GlowVio', GLOW)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(805, 441), 'Drum': P3(618, 446)})

run(build_all, 'upc')
