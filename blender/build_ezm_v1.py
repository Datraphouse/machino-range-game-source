# EZMG ("EZMG-EXE") - steampunk-tech copper/black SMG (Legendary Grade). Ref: Legendary Grade/EZMG Ref.jpg left profile,
# crop 60,230,900,705 x1.25 (refs/leg/ezm_grid.png). Muzzle px 10, bore y 160, ~1020 px -> ~870 mm.
# Identity: forked chevron nose shroud with emblem, four glowing copper energy cells with copper feed pipes, flip-up holo sight,
# lower barrel tube, open triangular lattice frame, angled front grip with orange glow slot, diagonal copper coil spring,
# long receiver with rail + EZMG-EXE text, copper drum/dial on top, long horizontal woven pipe with elbow, tall mag with glow
# windows, braided hose looping from mag base to stock with pressure gauge, skeleton stock with triangle cutout + butt plate.
# FX: orange cell/grip/mag glow + copper arcs between the cells.
import os, random
from mathutils import Matrix, Vector
GID, ASSETS, GLB = 'ezm', 'assets_leg_ezm', 'ezm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 160, 0.85
C0 = (-0.43, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.1, 1.5, 0.4), C0),
         'q_front_hi': (rel(1.2, 1.1, 0.8), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.9), C0),
         'q_front_low': (rel(1.1, -1.2, -0.45), C0), 'q_rear_right': (rel(-1.1, -1.4, 0.35), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.5), C0), 'under': (rel(0.0, 0.002, -2.5), C0)}
GROUPS = {'upper': ['Shroud', 'Receiver', 'Barrel', 'Decals'], 'lower': ['Frame', 'Stock', 'Pipes'], 'attach': ['Mag', 'Trigger', 'Drum', 'Sight', 'Coil']}

def materials():
    base_materials()
    shiny('ezm', body='#1b1b1d', dark='#101011', trim='#b8693a', seed=8100, rough=0.3)
    M['blk'] = worn('ezm_blk', '#1d1d1f', '#161617', metal=0.6, rough=0.45, wear='#555558', wear_rough=0.35, edge=0.6, patch=0.2, scratch=0.35, dirt=0.3, seed=8110)
    M['cu'] = worn('ezm_cu', '#b8693a', '#9a5530', metal=1.0, rough=0.2, wear='#e8a070', wear_rough=0.12, edge=0.5, patch=0.25, scratch=0.3, dirt=0.25, seed=8111)
    M['weave'] = worn('ezm_wv', '#2a2a2b', '#3a3a3a', metal=0.4, rough=0.6, wear='#6a6a6a', wear_rough=0.5, edge=0.3, patch=0.4, scratch=0.5, dirt=0.3, seed=8112)
    M['pin'] = simple('ezm_pin', '#c88a5a', metal=1.0, rough=0.25)
    M['glass'] = simple('ezm_gl', '#ffc890', metal=0.0, rough=0.05)
    energy('org', '#ff8a1a', 9.0)
    M['decal'] = M['pin']

def V(px, py, y=0.0): return Vector((X(px), y, Z(py)))

def build_shroud():
    st = [(X(30), Z(150), Z(112), 30.0, 8, 6), (X(70), Z(196), Z(104), 40.0, 10, 8), (X(120), Z(198), Z(108), 44.0, 11, 9),
          (X(330), Z(198), Z(108), 44.0, 11, 9), (X(345), Z(196), Z(112), 36.0, 9, 8), (X(385), Z(192), Z(118), 32.0, 8, 7)]
    s = oloft('Shroud', st, crown=0.74, sh=0.5)
    cut(s, tprism('notch', cp([(20, 150), (70, 140), (70, 160)], 0), 60.0, top=0, bot=0, ends=0))     # forked nose V
    through(s, [(100, 116), (118, 116), (118, 136), (100, 136)], ch=2)
    parts = [mat(bevel(s, 0.5, 1), M['blk'])]
    parts.append(mat(bevel(oloft('rail', [(X(60), Z(110), Z(96), 22.0, 4, 2), (X(380), Z(110), Z(96), 22.0, 4, 2)], crown=0.8), 0.4, 1), M['gm']))
    for k in range(12): parts.append(mat(bevel(box('rt', X(76 + 25 * k), X(66 + 25 * k), -11.5, 11.5, Z(98), Z(92)), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(90, 122), (380, 122), (380, 128), (90, 128)], sgn, 22.0, 1.6, M['cu'], ch=1))
        parts.append(kplate([(330, 110), (370, 110), (378, 190), (334, 194)], sgn, 20.0, 3.0, M['blk'], ch=4))     # rear clamp plate
        for x in (90, 345, 365): parts.append(kpin((x, 132), sgn, 22.0, 2.4, M['cu']))
        for k in range(10): parts.append(kplate([(110 + 22 * k, 104), (118 + 22 * k, 104), (118 + 22 * k, 112), (110 + 22 * k, 112)], sgn, 20.0, 2.6, M['gm'], ch=1))
    return belt(join('Shroud', parts), Z(140), Z(144), 2.5)

def build_cells():
    cells, pipes = [], []
    for k, x0 in enumerate((125, 180, 232, 282)):
        for sgn in (1, -1):
            c = tprism('cell', cp([(x0, 150), (x0 + 44, 150), (x0 + 44, 202), (x0, 202)], 4), 16.0, top=3, bot=3, ends=3)
            c.location.y += sgn * 24.0 * 0.001 / 0.001 if False else 0
            for v in c.data.vertices: v.co.y += sgn * 30.0
            cells.append(mat(bevel(c, 0.4, 1), M['cu']))
            cells.append(mat(box('cg', X(x0 + 36), X(x0 + 6), *sorted((sgn * 38.2, sgn * 38.8)), Z(192), Z(158)), M['org']))
            pipes.append(tube_path('fp', [V(x0 + 20, 150, sgn * 30), V(x0 + 22, 132, sgn * 32), V(x0 + 10, 112, sgn * 22), V(x0 - 4, 104, sgn * 12)], 1.8, M['cu'], 6))
            pipes.append(mat(lathe('cap', [(X(x0 + 20) + 4, 0), (X(x0 + 20) + 4, 4.2), (X(x0 + 20) - 4, 4.2), (X(x0 + 20) - 4, 0)], 10, (sgn * 30, Z(148))), M['gm']))
    return join('GlowCells', cells), pipes

def build_barrel():
    b = lathe('Barrel', [(X(10), 0), (X(10), 11), (X(40), 11), (X(42), 9), (X(380), 9), (X(380), 0)], 14, (0, Z(228)))
    cut(b, cyl('bore', (0, Z(228)), 5.0, X(60), X(0), 'X', 12))
    parts = [mat(bevel(b, 0.5, 1), M['blk'])]
    for x in (60, 140, 220, 300): parts.append(mat(bevel(lathe('cl', [(X(x), 8), (X(x), 11.5), (X(x + 14), 11.5), (X(x + 14), 8)], 14, (0, Z(228))), 0.4, 1), M['cu']))
    return join('Barrel', parts)

def build_frame():
    F = [(60, 200), (380, 200), (380, 330), (330, 330), (250, 250), (130, 250), (80, 240)]
    f = tprism('Frame', cp(F, 6), 18.0, top=4, bot=4, ends=4)
    through(f, [(280, 212), (360, 212), (360, 300)], ch=3)
    through(f, [(200, 212), (262, 212), (292, 242), (230, 242)], ch=3)
    through(f, [(100, 212), (180, 212), (180, 238), (110, 236)], ch=3)
    parts = [mat(bevel(f, 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        for x, y in ((120, 225), (300, 222), (365, 318)): parts.append(kpin((x, y), sgn, 18.0, 2.0, M['cu']))
    g = tprism('grip', cp([(130, 246), (200, 240), (262, 410), (262, 428), (212, 446), (196, 440), (160, 330), (138, 290)], 10), 26.0, top=2, bot=8, ends=6)
    pocket(g, [(160, 290), (182, 286), (236, 420), (214, 424)], 26.0, depth=3.0, ch=2)
    parts.append(mat(bevel(g, 0.6, 1), M['rub']))
    for k in range(0): parts.append(kplate([(136 + 8 * k, 300 + 24 * k), (150 + 8 * k, 296 + 24 * k), (152 + 8 * k, 304 + 24 * k), (138 + 8 * k, 308 + 24 * k)], 1, 26.0, 1.4, M['rub'], ch=0, bev=0.3))
    return join('Frame', parts)

def build_coil():
    a, b = V(242, 236), V(372, 350); ax = (b - a); L = ax.length; ax.normalize()
    n = Vector((ax.z, 0, -ax.x)); m = Vector((0, 1, 0)); pts = []
    for i in range(150):
        t = i / 149; ang = t * 2 * pi * 11
        pts.append(a + ax * (L * t) + n * (13 * cos(ang)) + m * (13 * sin(ang)))
    core = tube_path('cc', [a, b], 6.0, M['gm'], 8)
    return join('Coil', [tube_path('coil', pts, 3.4, M['cu'], 6), core])

def build_receiver():
    st = [(X(370), Z(200), Z(112), 34.0, 8, 6), (X(500), Z(200), Z(108), 36.0, 9, 6), (X(640), Z(200), Z(108), 34.0, 9, 6),
          (X(660), Z(196), Z(124), 30.0, 8, 6), (X(830), Z(196), Z(124), 30.0, 8, 6)]
    r = oloft('Receiver', st, crown=0.74, sh=0.5)
    pocket(r, [(560, 128), (640, 128), (640, 150), (560, 150)], 36.0, depth=2.4, ch=2)
    through(r, [(700, 160), (790, 160), (790, 178), (700, 178)], ch=2)
    parts = [mat(bevel(r, 0.5, 1), M['blk'])]
    parts.append(mat(bevel(oloft('rr', [(X(390), Z(112), Z(98), 24.0, 4, 2), (X(640), Z(112), Z(98), 24.0, 4, 2)], crown=0.8), 0.4, 1), M['gm']))
    for k in range(9): parts.append(mat(bevel(box('rt', X(410 + 25 * k), X(400 + 25 * k), -12.5, 12.5, Z(100), Z(92)), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(400, 150), (500, 150), (500, 156), (400, 156)], sgn, 36.0, 1.6, M['cu'], ch=1))
        parts.append(kplate([(530, 176), (620, 176), (620, 186), (530, 186)], sgn, 34.0, 1.2, M['pin'], ch=0, bev=0.2))    # yellow warning label
        parts.append(kplate([(660, 130), (830, 130), (830, 140), (660, 140)], sgn, 30.0, 2.4, M['gm'], ch=1))
        for k in range(10): parts.append(kplate([(668 + 16 * k, 142), (676 + 16 * k, 142), (676 + 16 * k, 156), (668 + 16 * k, 156)], sgn, 30.0, 2.6, M['cu'], ch=1))
        for x in (420, 500, 560, 640, 680, 800): parts.append(kpin((x, 120), sgn, 34.0, 2.2, M['cu']))
        parts.append(kplate([(470, 158), (560, 158), (560, 164), (470, 164)], sgn, 36.0, 3.0, M['gm'], ch=1))     # side rod
    return belt(join('Receiver', parts), Z(166), Z(170), 2.5)

def build_drum():
    d = lathe('Drum', [(-20, 0), (-20, 40), (-14, 46), (14, 46), (20, 40), (20, 0)], 24, (0, 0))
    for v in d.data.vertices: v.co = Vector((v.co.x, v.co.y, v.co.z))
    parts = [mat(bevel(d, 0.5, 1), M['cu'])]
    for k in range(5): parts.append(mat(lathe('rg', [(-22 + 11 * k, 40), (-22 + 11 * k, 47.5), (-18 + 11 * k, 47.5), (-18 + 11 * k, 40)], 24, (0, 0)), M['gm']))
    hub = lathe('hub', [(20, 0), (20, 14), (26, 12), (26, 0)], 16, (0, 0))
    hub2 = lathe('hub2', [(-20, 0), (-20, 14), (-26, 12), (-26, 0)], 16, (0, 0))
    parts += [mat(bevel(hub, 0.4, 1), M['blk']), mat(bevel(hub2, 0.4, 1), M['blk'])]
    o = join('Drum', parts)
    # lathe axis is X: rotate so drum axis is Y, then place
    for v in o.data.vertices: v.co = Vector((v.co.z, v.co.x, v.co.y)) if False else Vector((v.co.y, v.co.x, v.co.z))
    for v in o.data.vertices: v.co = Vector((v.co.x + X(705), v.co.y, v.co.z + Z(145)))
    o.data.update()
    return o

def build_pipes():
    P_ = []
    P_.append(tube_path('mp', [V(380, 214), V(840, 214)], 10.0, M['weave'], 12))
    P_.append(tube_path('el', [V(380, 214), V(372, 200), V(372, 160), V(384, 150)], 10.0, M['blk'], 12))
    P_.append(tube_path('el2', [V(840, 214), V(866, 224), V(872, 248)], 10.0, M['blk'], 12))
    for x in (400, 600, 820): P_.append(mat(lathe('pc', [(X(x), 9), (X(x), 12), (X(x + 10), 12), (X(x + 10), 9)], 14, (0, Z(214))), M['cu']))
    hose = [V(575, 445, 6), V(640, 425, 10), V(690, 380, 10), V(730, 320, 6), V(800, 280, 4), V(850, 250, 2)]
    P_.append(tube_path('hose', hose, 11.0, M['weave'], 12))
    for t in (1, 2, 3, 4): P_.append(mat(lathe('hc', [(-5, 10), (-5, 13), (5, 13), (5, 10)], 14, (0, 0)), M['cu'])); o = P_[-1]; o.data.transform(Matrix.Translation(hose[t]))
    P_.append(tube_path('cl', [V(560, 400, 18), V(640, 390, 18), V(700, 330, 18), V(760, 300, 16)], 2.4, M['cu'], 6))
    g = lathe('gauge', [(-4, 0), (-4, 12), (4, 12), (4, 0)], 20, (0, 0))
    for v in g.data.vertices: v.co = Vector((v.co.y, v.co.x, v.co.z))
    g.data.transform(Matrix.Translation(V(625, 385, 22))); P_.append(mat(g, M['cu']))
    return join('Pipes', P_)

def build_mag():
    w = tprism('Mag', cp([(490, 200), (578, 200), (578, 420), (560, 440), (500, 440), (490, 420)], 6), 30.0, top=1, bot=6, ends=5)
    through(w, [(560, 260), (578, 260), (578, 420), (560, 420)], ch=0)
    parts = [mat(bevel(w, 0.5, 1), M['blk'])]
    lo = tprism('mg', cp([(492, 422), (578, 422), (575, 585), (500, 585)], 6), 26.0, top=2, bot=6, ends=4)
    pocket(lo, [(520, 444), (550, 444), (550, 540), (520, 540)], 26.0, depth=2.4, ch=2)
    parts.append(mat(bevel(lo, 0.5, 1), M['blk']))
    for sgn in (1, -1):
        parts.append(kplate([(495, 420), (580, 420), (580, 432), (495, 432)], sgn, 28.0, 2.6, M['cu'], ch=1))
        parts.append(kplate([(505, 300), (540, 290), (540, 380), (505, 390)], sgn, 30.0, 2.0, M['gm'], ch=3))
    return belt(join('Mag', parts), Z(340), Z(344), 2.0)

def build_stock():
    S = [(820, 196), (980, 122), (1030, 116), (1030, 335), (985, 335), (880, 262), (840, 250)]
    s = tprism('Stock', cp(S, 8), 22.0, top=6, bot=6, ends=5)
    through(s, [(900, 222), (970, 180), (972, 290)], ch=4)
    parts = [mat(bevel(s, 0.5, 1), M['blk'])]
    bp = tprism('butt', cp([(985, 116), (1040, 112), (1040, 340), (988, 340)], 6), 34.0, top=6, bot=6, ends=4)
    for k in range(7): pocket(bp, [(1028, 130 + 28 * k), (1036, 130 + 28 * k), (1036, 148 + 28 * k), (1028, 148 + 28 * k)], 34.0, depth=2.0, ch=1)
    parts.append(mat(bevel(bp, 0.6, 1), M['rub']))
    for sgn in (1, -1):
        for x, y in ((830, 205), (960, 140), (990, 320)): parts.append(kpin((x, y), sgn, 22.0, 2.2, M['cu']))
        parts.append(kplate([(920, 300), (950, 300), (935, 280)], sgn, 22.0, 0.8, M['cu'], ch=0, bev=0.2))
    return belt(join('Stock', parts), Z(200), Z(204), 2.0)

def build_sight():
    parts = [mat(bevel(tprism('sb', cp([(200, 100), (330, 96), (330, 108), (200, 108)], 2), 16.0, top=2, bot=0, ends=2), 0.3, 1), M['gm'])]
    fr = tprism('fr', cp([(232, 10), (246, 4), (326, 72), (316, 80)], 2), 18.0, top=1, bot=1, ends=1)
    through(fr, [(246, 18), (252, 14), (312, 66), (306, 70)], ch=0)
    parts.append(mat(bevel(fr, 0.3, 1), M['cu']))
    parts.append(mat(box('post', X(216), X(210), -1.5, 1.5, Z(96), Z(10)), M['gm']))
    parts.append(mat(box('knob', X(532), X(520), -6, 6, Z(100), Z(62)), M['gm']))
    return join('Sight', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['GlowCells'], pipes = build_cells(); O['Barrel'] = build_barrel(); O['Frame'] = build_frame(); log('front')
    O['Coil'] = build_coil(); O['Receiver'] = build_receiver(); O['Drum'] = build_drum(); O['Pipes'] = join('Pipes', [build_pipes()] + pipes)
    O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['Sight'] = build_sight()
    gl = [mat(box('gg', X(232), X(176), *sorted((13.3, 13.9)), Z(420), Z(300)), M['org']),
          mat(box('gm1', X(556), X(512), -15.6, 15.6, Z(575), Z(452)), M['org']),
          mat(box('gm2', X(530), X(510), -15.4, 15.4, Z(330), Z(260)), M['org']),
          mat(box('hg', X(320), X(244), -0.6, 0.6, Z(70), Z(14)), M['glass'])]
    O['GlowOrange'] = join('GlowOrange', gl)
    random.seed(3)
    O['GlowArc'] = join('GlowArc', sum([bolt(V(146, 176, 39), V(203, 176, 39), M['org'], 1, 0.5, 5, 3),
                                    bolt(V(253, 176, -39), V(303, 176, -39), M['org'], 2, 0.5, 5, 3),
                                    bolt(V(198, 176, 39), V(253, 176, 39), M['org'], 3, 0.4, 5, 4)], []))
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(462, 200), (472, 200), (474, 222), (466, 236), (460, 232), (464, 214)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['cu'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('EZMG-EXE', 70), lambda u, v, s=sgn: ((X(420) if s > 0 else X(490)) - s * u, s * 18.3, Z(152) + v)))
    for o in d: mat(o, M['pin'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'EZMG', dict(Decals='Receiver', GlowCells='Shroud', GlowOrange='Frame', GlowArc='Shroud'), {'Trigger': P3(466, 200), 'Mag': P3(534, 420), 'Drum': P3(705, 145)})

run(build_all, 'ezm')
