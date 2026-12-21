# EZMG ("EZMG-EXE") - steampunk-tech copper/black SMG (Legendary Grade). Ref: Legendary Grade/EZMG Ref.jpg left profile,
# crop 60,230,900,705 x1.25 (refs/leg/ezm_grid.png); widths from the top view (refs/leg/ezmtop_grid.png, 0.86 mm/px).
# Muzzle px 10, bore y 160, ~1020 px -> ~870 mm. Half-widths: shroud 42, cells out to 59.5, receiver 30 / rear 21, drum 30, stock 20,
# butt 34, mag well 17, mag 14, front grip 14, frame 12, twin side pipes at +-31.
# Identity: forked chevron nose with a diamond emblem badge, four copper energy cells per side with amber diamond windows and
# copper feed pipes into top manifolds, flip-up holo sight (glass pane + hinged copper frame), lower barrel, open lattice frame,
# angled front grip with a glowing slot, diagonal copper coil, receiver with EZMG-EXE plate / yellow warning label / side rod,
# copper drum dial, rear receiver with copper comb, twin woven side pipes with elbows, mag well with a glowing slot + X brace,
# diagonal strut, mag with a long amber window, braided hose with copper bands and a pressure gauge, skeleton stock, butt pad.
# FX: amber glow (cells, grip slot, well slot, mag window) + arcs jumping between the cells.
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
GROUPS = {'upper': ['Shroud', 'Cells', 'Receiver', 'Barrel', 'Decals'], 'lower': ['Frame', 'Well', 'Stock', 'Pipes'],
          'attach': ['Mag', 'Trigger', 'Drum', 'Sight', 'Coil']}

def materials():
    base_materials()
    shiny('ezm', body='#1b1b1d', dark='#101011', trim='#b8693a', seed=8100, rough=0.3)
    M['blk'] = worn('ezm_blk', '#1d1d1f', '#161617', metal=0.6, rough=0.42, wear='#55555a', wear_rough=0.3, edge=0.6, patch=0.2, scratch=0.35, dirt=0.3, seed=8110)
    M['cu'] = worn('ezm_cu', '#b8693a', '#9a5530', metal=1.0, rough=0.18, wear='#f0a878', wear_rough=0.1, edge=0.5, patch=0.25, scratch=0.3, dirt=0.25, seed=8111)
    M['weave'] = worn('ezm_wv', '#2a2a2c', '#46464a', metal=0.5, rough=0.55, wear='#78787c', wear_rough=0.4, edge=0.3, patch=0.5, scratch=0.6, dirt=0.3, seed=8112)
    M['pin'] = simple('ezm_pin', '#c88a5a', metal=1.0, rough=0.25)
    M['wht'] = simple('ezm_wht', '#d8d8d4', metal=0.6, rough=0.3)
    M['ylw'] = simple('ezm_ylw', '#d9b42a', metal=0.2, rough=0.45)
    M['face'] = simple('ezm_face', '#e8e2d2', metal=0.0, rough=0.4)
    M['glass'] = simple('ezm_gl', '#ffd8a8', metal=0.0, rough=0.05)
    energy('org', '#e8600c', 1.1)
    M['decal'] = M['pin']

def V(px, py, y=0.0): return Vector((X(px), y, Z(py)))
def gbox(n, x0, x1, y0, y1, z0, z1): return _flat_prism(n, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], 'Y', min(y0, y1), max(y0, y1))
def bar(p, q, w):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = max((dx * dx + dy * dy) ** 0.5, 1e-6); nx, ny = -dy / L * w / 2, dx / L * w / 2
    return [(p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), (q[0] - nx, q[1] - ny), (p[0] - nx, p[1] - ny)]

def mkwall(st, crown, sh, belts=()):
    """y of an oloft side wall at (x, z) mm, incl. belt insets -> plates conform to leaning walls (never float / bury)"""
    def f(x, z):
        prm = None
        for a, b in zip(st, st[1:]):
            if abs(a[0] - b[0]) < 1e-6: continue
            t = (x - a[0]) / (b[0] - a[0])
            if -1e-6 <= t <= 1 + 1e-6: prm = [a[i] + (b[i] - a[i]) * t for i in range(1, 6)]; break
        if prm is None: prm = list(min(st, key=lambda s: abs(s[0] - x))[1:6])
        zt, zb, hw, ct, cb = prm
        R = _osec(hw, zt, zb, ct, cb, crown, sh)[:7]
        y = R[0][0] if z <= R[0][1] else R[-1][0]
        for (y0, z0), (y1, z1) in zip(R, R[1:]):
            if z0 <= z <= z1 and z1 > z0: y = y0 + (y1 - y0) * (z - z0) / (z1 - z0); break
        for zh, zl, ins in belts: y -= ins * min(1.0, max(0.0, (zh - z) / (zh - zl)))
        return y
    return f

def kpw(pts, sgn, wall, t, m, sink=0.35, **kw):
    pl = kplate(pts, sgn, 100.0, t, m, **kw)
    for v in pl.data.vertices:
        d = abs(v.co.y) - 100.0
        v.co.y = sgn * (wall(v.co.x, v.co.z) - sink + d)
    pl.data.update(); return pl

def kpinw(c, sgn, wall, r, m, h=1.8):
    x, z = P(*c); return kpin(c, sgn, wall(x, z) - 0.3, r, m, h)

# ---------------- front: shroud, cells, barrel, frame, grip, coil ----------------
SH_ST = [(X(30), Z(112), Z(196), 26.0, 7, 6), (X(45), Z(106), Z(198), 38.0, 10, 8), (X(120), Z(104), Z(198), 42.0, 11, 9),
         (X(330), Z(104), Z(198), 42.0, 11, 9), (X(345), Z(108), Z(196), 36.0, 9, 8), (X(385), Z(112), Z(194), 31.0, 8, 7)]
SHW = mkwall(SH_ST, 0.74, 0.5)
CELLS = (125, 180, 232, 282)

def build_shroud():
    s = oloft('Shroud', SH_ST, crown=0.74, sh=0.5)
    cut(s, tprism('notch', cp([(18, 136), (72, 150), (18, 164)], 0), 60.0, top=0, bot=0, ends=0))     # forked nose V
    parts = [mat(bevel(s, 0.5, 1), M['blk'])]
    rail = oloft('rail', [(X(60), Z(97), Z(105), 9.0, 3, 1), (X(380), Z(97), Z(105), 9.0, 3, 1)], crown=0.85)
    parts.append(mat(bevel(rail, 0.4, 1), M['gm']))
    for k in range(12): parts.append(mat(bevel(gbox('rt', X(76 + 25 * k), X(68 + 25 * k), -9.6, 9.6, Z(99), Z(93)), 0.4, 1), M['gm']))
    for pts in ([(95, 84), (112, 84), (114, 100), (93, 100)], [(318, 78), (338, 78), (340, 100), (316, 100)]):
        parts.append(mat(bevel(tprism('boss', cp(pts, 3), 8.0, top=3, bot=0, ends=2), 0.3, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(mat(bevel(gbox('mf', X(330), X(110), sgn * 12, sgn * 20, Z(105), Z(97)), 0.6, 1), M['gm']))     # cell feed manifold
        parts.append(kpw([(100, 122), (380, 122), (380, 127), (100, 127)], sgn, SHW, 1.4, M['cu'], ch=1))
        parts.append(kpw([(332, 112), (378, 116), (378, 192), (334, 194)], sgn, SHW, 2.6, M['blk'], ch=4))         # rear clamp plate
        for y in (124, 150, 180): parts.append(kpinw((356, y), sgn, SHW, 2.4, M['cu']))
        for x in (110, 160, 210, 260, 310): parts.append(kpinw((x, 140), sgn, SHW, 2.2, M['cu']))
        # nose emblem badge: dark plate, white diamond outline + inner diamond + chevrons
        parts.append(kpw([(48, 152), (96, 152), (96, 180), (48, 180)], sgn, SHW, 1.0, M['gm'], ch=3))
        c = (72, 166)
        dia = [(c[0], c[1] - 11), (c[0] + 11, c[1]), (c[0], c[1] + 11), (c[0] - 11, c[1])]
        for a, b in zip(dia, dia[1:] + dia[:1]): parts.append(kpw(bar(a, b, 2.2), sgn, SHW, 0.5, M['wht'], sink=-0.6, ch=0, bev=0.1))
        parts.append(kpw([(c[0], c[1] - 4), (c[0] + 4, c[1]), (c[0], c[1] + 4), (c[0] - 4, c[1])], sgn, SHW, 0.5, M['wht'], sink=-0.6, ch=0, bev=0.1))
        for d in (-1, 1):
            q = [(c[0] + d * 15, c[1] - 7), (c[0] + d * 20, c[1]), (c[0] + d * 15, c[1] + 7)]
            for a, b in zip(q, q[1:]): parts.append(kpw(bar(a, b, 2.0), sgn, SHW, 0.5, M['wht'], sink=-0.6, ch=0, bev=0.1))
    return join('Shroud', parts)

def build_cells():
    body, glow, pipes = [], [], []
    for k, x0 in enumerate(CELLS):
        for sgn in (1, -1):
            c = tprism('cell', cp([(x0, 150), (x0 + 44, 150), (x0 + 44, 202), (x0, 202)], 4), 9.0, top=3, bot=3, ends=2.5, yc=sgn * 50.5)
            pocket(c, [(x0 + 6, 158), (x0 + 38, 158), (x0 + 38, 194), (x0 + 6, 194)], 59.5, depth=2.0, sides=(sgn,), ch=2)
            body.append(mat(bevel(c, 0.4, 1), M['cu']))
            glow.append(mat(gbox('gw', X(x0 + 37), X(x0 + 7), sgn * 57.3, sgn * 57.9, Z(193), Z(159)), M['org']))
            cx, cz = x0 + 22, 176
            dia = [(cx, cz - 13), (cx + 11, cz), (cx, cz + 13), (cx - 11, cz)]
            for a, b in zip(dia, dia[1:] + dia[:1]): body.append(kplate(bar(a, b, 2.0), sgn, 57.9, 0.6, M['cu'], ch=0, bev=0.12))
            body.append(kplate([(cx, cz - 4), (cx + 4, cz), (cx, cz + 4), (cx - 4, cz)], sgn, 57.9, 0.6, M['cu'], ch=0, bev=0.12))
            body.append(mat(bevel(cyl('cap', (X(x0 + 22), sgn * 50.5), 5.0, Z(152), Z(143), 'Z', 12), 0.4, 1), M['gm']))
            pipes.append(tube_path('fp', [V(x0 + 22, 144, sgn * 50.5), V(x0 + 24, 128, sgn * 50), V(x0 + 18, 112, sgn * 40),
                                          V(x0 + 8, 103, sgn * 24), V(x0 + 2, 101, sgn * 16)], 1.9, M['cu'], 6))
    return join('Cells', body + pipes), join('GlowCells', glow)

def build_barrel():
    b = lathe('Barrel', [(X(10), 0), (X(10), 11), (X(40), 11), (X(42), 9), (X(380), 9), (X(380), 0)], 14, (0, Z(228)))
    cut(b, cyl('bore', (0, Z(228)), 5.0, X(60), X(0), 'X', 12))
    parts = [mat(bevel(b, 0.5, 1), M['blk'])]
    for x in (60, 140, 220, 300): parts.append(mat(bevel(lathe('cl', [(X(x), 8), (X(x), 11.5), (X(x + 14), 11.5), (X(x + 14), 8)], 14, (0, Z(228))), 0.4, 1), M['cu']))
    return join('Barrel', parts)

def build_frame():
    F = [(60, 198), (380, 198), (380, 330), (330, 330), (250, 252), (130, 252), (80, 240)]
    f = tprism('Frame', cp(F, 6), 12.0, top=4, bot=4, ends=3)
    through(f, [(284, 212), (366, 212), (366, 304)], ch=3)
    through(f, [(196, 212), (262, 212), (290, 240), (224, 240)], ch=3)
    through(f, [(96, 212), (176, 212), (176, 238), (106, 236)], ch=3)
    parts = [mat(bevel(f, 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        for x, y in ((120, 225), (300, 222), (365, 318), (190, 246)): parts.append(kpin((x, y), sgn, 12.0, 2.0, M['cu']))
    g = tprism('grip', cp([(130, 246), (200, 240), (262, 410), (262, 428), (212, 446), (196, 440), (160, 330), (138, 290)], 10), 14.0, top=2, bot=6, ends=4)
    through(g, [(166, 286), (184, 280), (242, 414), (224, 422)], ch=3)
    parts.append(mat(bevel(g, 0.6, 1), M['rub']))
    d = Vector((60, 135)).normalized(); n = Vector((d.y, -d.x))
    for t in (0.3, 0.62):
        c = Vector((175 + 58 * t, 284 + 135 * t))
        for sgn in (1, -1):
            a, b = c + n * 12 - d * 14, c - n * 12 + d * 14
            parts.append(tube_path('xb', [V(a.x, a.y, sgn * 11.5), V(b.x, b.y, sgn * 11.5)], 1.6, M['blk'], 6))
    return join('Frame', parts)

def build_coil():
    a, b = V(242, 236), V(372, 350); ax = (b - a); L = ax.length; ax.normalize()
    n = Vector((ax.z, 0, -ax.x)); m = Vector((0, 1, 0)); pts = []
    for i in range(89):
        t = i / 88; ang = t * 2 * pi * 11
        pts.append(a + ax * (L * t) + n * (13 * cos(ang)) + m * (13 * sin(ang)))
    core = tube_path('cc', [a, b], 6.0, M['gm'], 8)
    return join('Coil', [tube_path('coil', pts, 3.4, M['cu'], 6), core])

# ---------------- middle: receiver, drum, well, pipes ----------------
RF_ST = [(X(370), Z(110), Z(200), 30.0, 9, 6), (X(500), Z(108), Z(200), 31.0, 9, 6), (X(645), Z(108), Z(200), 30.0, 9, 6)]
RF_B = [(Z(166), Z(170), 2.5)]
RFW = mkwall(RF_ST, 0.74, 0.5, RF_B)
RR_ST = [(X(640), Z(124), Z(196), 21.0, 7, 5), (X(862), Z(124), Z(196), 21.0, 7, 5)]
RR_B = [(Z(178), Z(182), 2.0)]
RRW = mkwall(RR_ST, 0.78, 0.72, RR_B)

def build_receiver():
    r = oloft('rf', RF_ST, crown=0.74, sh=0.5); belt(r, *RF_B[0])
    rr = oloft('rr', RR_ST, crown=0.78, sh=0.72); belt(rr, *RR_B[0])
    through(rr, [(764, 186), (830, 186), (830, 194), (764, 194)], ch=1)
    parts = [mat(bevel(r, 0.5, 1), M['blk']), mat(bevel(rr, 0.5, 1), M['blk'])]
    parts.append(mat(bevel(oloft('rtop', [(X(390), Z(97), Z(110), 11.0, 3, 1), (X(640), Z(97), Z(110), 11.0, 3, 1)], crown=0.85), 0.4, 1), M['gm']))
    for k in range(9): parts.append(mat(bevel(gbox('rt', X(410 + 25 * k), X(402 + 25 * k), -11.6, 11.6, Z(99), Z(92)), 0.4, 1), M['gm']))
    parts.append(mat(bevel(cyl('kn', (X(527), 0), 5.5, Z(106), Z(72), 'Z', 12), 0.4, 1), M['gm']))
    parts.append(mat(bevel(cyl('kn2', (X(527), 0), 7.0, Z(74), Z(62), 'Z', 12), 0.6, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kpw([(404, 136), (488, 136), (488, 158), (404, 158)], sgn, RFW, 0.9, M['gm'], ch=2))               # EZMG-EXE plate
        parts.append(kpw([(492, 148), (556, 148), (556, 154), (492, 154)], sgn, RFW, 1.4, M['cu'], ch=1))
        parts.append(kpw([(530, 176), (620, 176), (620, 186), (530, 186)], sgn, RFW, 0.7, M['ylw'], ch=0, bev=0.15))    # warning label
        parts.append(kpw([(560, 122), (640, 122), (640, 146), (560, 146)], sgn, RFW, 1.2, M['gm'], ch=3, rim=2.0, depth=0.7))
        for x in (474, 588): parts.append(kpw([(x, 155), (x + 12, 155), (x + 12, 167), (x, 167)], sgn, RFW, 3.6, M['gm'], ch=1))
        yr = RFW(X(530), Z(161)) + 3.2
        parts.append(tube_path('rod', [V(470, 161, sgn * yr), V(604, 161, sgn * yr)], 2.3, M['gm'], 8))
        for x in (420, 500, 600, 640): parts.append(kpinw((x, 120), sgn, RFW, 2.2, M['cu']))
        for x in (400, 620): parts.append(kpinw((x, 188), sgn, RFW, 2.2, M['cu']))
        # rear receiver: copper comb + bar, warning triangle, pins
        parts.append(kpw([(740, 138), (862, 138), (862, 144), (740, 144)], sgn, RRW, 2.0, M['cu'], ch=1))
        for k in range(8): parts.append(kpw([(746 + 14 * k, 146), (754 + 14 * k, 146), (754 + 14 * k, 162), (746 + 14 * k, 162)], sgn, RRW, 2.6, M['cu'], ch=1))
        parts.append(kpw([(650, 176), (664, 176), (657, 163)], sgn, RRW, 0.6, M['ylw'], ch=0, bev=0.12))
        for x, y in ((652, 150), (858, 170), (760, 172)): parts.append(kpinw((x, y), sgn, RRW, 2.0, M['cu']))
    return join('Receiver', parts)

def build_drum():
    d = lathe('Drum', [(-30, 0), (-30, 33), (-27, 40), (27, 40), (30, 33), (30, 0)], 28, (0, 0))
    parts = [mat(bevel(d, 0.5, 1), M['cu'])]
    for x in (-21, -9, 3, 15): parts.append(mat(lathe('rg', [(x, 39), (x, 41.6), (x + 4, 41.6), (x + 4, 39)], 28, (0, 0)), M['gm']))
    for s in (1, -1):
        parts.append(mat(bevel(lathe('fa', [(s * 29, 20), (s * 29, 27), (s * 32, 27), (s * 32, 20)], 28, (0, 0)), 0.3, 1), M['gm']))
        parts.append(mat(bevel(lathe('hub', [(s * 29, 0), (s * 29, 12), (s * 35, 10), (s * 36, 0)], 16, (0, 0)), 0.4, 1), M['blk']))
        parts.append(mat(bevel(lathe('hub2', [(s * 35, 0), (s * 35, 5), (s * 39, 4), (s * 39, 0)], 12, (0, 0)), 0.3, 1), M['cu']))
    o = join('Drum', parts)
    for v in o.data.vertices: v.co = Vector((v.co.y + X(705), v.co.x, v.co.z + Z(135)))
    o.data.update()
    st = []
    for i in range(12):
        a = i * pi / 6 + 0.26
        for s in (1, -1):
            st.append(mat(cyl('st', (X(705) + 31 * cos(a), Z(135) + 31 * sin(a)), 1.8, *sorted((s * 29.5, s * 31.8)), 'Y', 8), M['wht']))
    return join('Drum', [o] + st)

def build_well():
    w = tprism('Well', cp([(490, 198), (580, 198), (580, 420), (490, 420)], 6), 17.0, top=1, bot=4, ends=4)
    pocket(w, [(504, 254), (530, 254), (530, 300), (504, 300)], 17.0, depth=2.5, ch=2)
    for sgn in (1, -1):
        kgroove(w, [(500, 312), (570, 404)], sgn, 17.0, w=2.4, d=1.4)
        kgroove(w, [(570, 312), (500, 404)], sgn, 17.0, w=2.4, d=1.4)
    belt(w, Z(408), Z(412), 1.5)
    parts = [mat(bevel(w, 0.5, 1), M['blk'])]
    parts.append(mat(bevel(tprism('strut', cp([(566, 392), (586, 404), (704, 240), (684, 226)], 3), 9.0, top=3, bot=3, ends=2.5), 0.4, 1), M['blk']))
    parts.append(mat(bevel(tprism('brk', cp([(686, 192), (724, 192), (724, 220), (686, 220)], 4), 16.0, top=1, bot=4, ends=3), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        parts.append(kplate([(494, 206), (576, 206), (576, 212), (494, 212)], sgn, 17.0, 1.4, M['cu'], ch=1))
        for x, y in ((498, 236), (572, 236), (705, 206)): parts.append(kpin((x, y), sgn, 17.0 if x < 600 else 16.0, 2.0, M['cu']))
    return join('Well', parts)

def build_mag():
    m = tprism('Mag', cp([(494, 420), (576, 420), (573, 585), (500, 585)], 6), 14.0, top=2, bot=6, ends=4)
    pocket(m, [(518, 446), (554, 446), (554, 566), (518, 566)], 14.0, depth=3.0, ch=3)
    parts = [mat(bevel(m, 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        parts.append(kplate([(492, 418), (580, 418), (580, 432), (492, 432)], sgn, 13.8, 2.4, M['cu'], ch=1))
        parts.append(kplate([(498, 572), (576, 572), (574, 588), (500, 588)], sgn, 13.8, 1.6, M['gm'], ch=2))
        for y in (452, 506, 560): parts.append(kpin((508, y), sgn, 14.0, 1.6, M['cu']))
    return join('Mag', parts)

def build_pipes():
    P_ = []
    for s in (1, -1):
        path = [V(392, 152, s * 28), V(380, 156, s * 37), V(371, 172, s * 42), V(372, 194, s * 41), V(386, 209, s * 35), V(412, 213, s * 31),
                V(820, 213, s * 31), V(846, 220, s * 28), V(866, 236, s * 22), V(872, 252, s * 16)]
        P_.append(tube_path('mp', path, 10.0, M['weave'], 12))
        for x in (430, 530, 630, 730, 810):
            P_.append(mat(bevel(lathe('pc', [(X(x), 9), (X(x), 12.4), (X(x + 10), 12.4), (X(x + 10), 9)], 16, (s * 31, Z(213))), 0.4, 1), M['cu']))
        for x in (470, 700):
            P_.append(mat(bevel(gbox('sad', X(x + 12), X(x), s * 24, s * 34, Z(206), Z(196)), 0.5, 1), M['gm']))
    hose = [V(575, 446, 8), V(610, 440, 10), V(650, 420, 12), V(690, 380, 12), V(718, 330, 10), V(760, 290, 8), V(810, 262, 6), V(850, 248, 4)]
    P_.append(tube_path('hose', hose, 10.0, M['weave'], 12))
    for i in (0, 2, 3, 5, 6):
        a, b = hose[i], hose[i + 1]; c = a.lerp(b, 0.5); dd = (b - a) * 0.07
        P_.append(tube_path('hb', [c - dd, c + dd], 12.0, M['cu'], 12))
    P_.append(tube_path('cl', [V(560, 400, 18), V(640, 390, 18), V(700, 330, 18), V(760, 300, 16)], 2.4, M['cu'], 6))
    # pressure gauge on a stem off the hose
    P_.append(tube_path('gst', [V(628, 426, 12), V(626, 404, 16)], 2.4, M['cu'], 8))
    P_.append(mat(bevel(cyl('gb', (X(625), Z(385)), 10.5, 15.0, 23.5, 'Y', 20), 0.6, 1), M['cu']))
    P_.append(mat(cyl('gf', (X(625), Z(385)), 8.8, 23.5, 24.1, 'Y', 20), M['face']))
    P_.append(mat(gbox('nd', X(625) - 0.6, X(625) + 0.6, 24.1, 24.5, Z(385) - 1, Z(385) + 7.5), M['blk']))
    for i in range(8):
        a = i * pi / 5.6 - 0.6
        P_.append(mat(gbox('tk', X(625) + 7 * cos(a) - 0.4, X(625) + 7 * cos(a) + 0.4, 24.1, 24.4, Z(385) + 7 * sin(a) - 0.4, Z(385) + 7 * sin(a) + 0.4), M['blk']))
    return join('Pipes', P_)

def build_stock():
    S = [(830, 124), (990, 118), (990, 335), (965, 335), (880, 262), (836, 250)]
    s = tprism('Stock', cp(S, 8), 20.0, top=8, bot=6, ends=5)
    through(s, [(906, 244), (972, 208), (972, 302)], ch=4)
    belt(s, Z(200), Z(204), 2.0)
    parts = [mat(bevel(s, 0.5, 1), M['blk'])]
    bp = tprism('butt', cp([(985, 116), (1040, 112), (1040, 340), (988, 340)], 6), 34.0, top=6, bot=6, ends=4)
    for k in range(7): pocket(bp, [(1026, 130 + 28 * k), (1036, 130 + 28 * k), (1036, 148 + 28 * k), (1026, 148 + 28 * k)], 34.0, depth=2.0, ch=1)
    parts.append(mat(bevel(bp, 0.6, 1), M['rub']))
    for sgn in (1, -1):
        for x, y, w in ((850, 140, 20.0), (960, 136, 20.0), (975, 320, 18.0), (900, 262, 18.0)): parts.append(kpin((x, y), sgn, w - 0.3, 2.2, M['cu']))
        parts.append(kplate([(918, 304), (950, 304), (934, 280)], sgn, 17.7, 0.8, M['cu'], ch=0, bev=0.2))
        parts.append(kplate([(860, 150), (976, 140), (976, 148), (860, 158)], sgn, 19.7, 1.2, M['cu'], ch=1))
    return join('Stock', parts)

GLOWRET = []
def build_sight():
    parts = [mat(bevel(gbox('pb', X(236), X(218), -7, 7, Z(100), Z(82)), 0.5, 1), M['gm'])]
    for s in (1, -1): parts.append(mat(bevel(gbox('pp', X(236), X(220), s * 20, s * 23.5, Z(84), Z(6)), 0.4, 1), M['cu']))
    for z0, z1 in ((Z(12), Z(5)), (Z(86), Z(79))): parts.append(mat(bevel(gbox('pt', X(236), X(220), -23.5, 23.5, z0, z1), 0.4, 1), M['cu']))
    for s in (1, -1): parts.append(mat(bevel(tprism('fr', cp([(236, 8), (250, 2), (334, 72), (324, 80)], 1), 2.0, top=0.5, bot=0.5, ends=0.5, yc=s * 19.5), 0.3, 1), M['cu']))
    for c in ((243, 6), (329, 76)): parts.append(mat(bevel(cyl('cb', P(*c), 3.2, -21.5, 21.5, 'Y', 10), 0.3, 1), M['cu']))
    parts.append(mat(bevel(tprism('hinge', cp([(306, 76), (338, 70), (340, 100), (310, 100)], 3), 14.0, top=3, bot=0, ends=2), 0.4, 1), M['cu']))
    # reticle diamond on the pane (copper wire)
    xr = X(225); zc = Z(44)
    o = join('Sight', parts)
    ret = [tube_path('ret', [Vector((xr, 0, zc + 14)), Vector((xr, 11, zc)), Vector((xr, 0, zc - 14)), Vector((xr, -11, zc)), Vector((xr, 0, zc + 14))], 0.9, M['org'], 4),
           mat(cyl('dot', (0, zc), 1.4, xr - 0.8, xr + 0.8, 'X', 10), M['org'])]
    GLOWRET.append(join('GlowReticle', ret))
    lens = [mat(gbox('pane', X(229), X(226), -20.2, 20.2, Z(80), Z(10)), M['glass']),
            mat(_flat_prism('fl', PP([(240, 8), (248, 5), (328, 73), (322, 77)]), 'Y', -17.6, 17.6), M['glass'])]
    return o, join('OpticLens', lens)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Cells'], O['GlowCells'] = build_cells(); O['Barrel'] = build_barrel(); O['Frame'] = build_frame(); log('front')
    O['Coil'] = build_coil(); O['Receiver'] = build_receiver(); O['Drum'] = build_drum(); O['Well'] = build_well(); O['Pipes'] = build_pipes()
    O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['Sight'], O['OpticLens'] = build_sight(); log('rest')
    O['GlowReticle'] = GLOWRET[0]
    gl = [mat(tube_path('gr', [V(176, 292), V(232, 412)], 5.2, M['org'], 10), M['org']),
          mat(gbox('gw1', X(528), X(506), 14.2, 14.8, Z(298), Z(256)), M['org']), mat(gbox('gw2', X(528), X(506), -14.8, -14.2, Z(298), Z(256)), M['org'])]
    O['GlowOrange'] = join('GlowOrange', gl)
    O['GlowMag'] = join('GlowMag', [mat(gbox('gm', X(552), X(520), s * 10.8, s * 11.3, Z(564), Z(448)), M['org']) for s in (1, -1)])
    arcs_ = []
    for sgn in (1, -1):
        for k in range(3):
            a, b = CELLS[k], CELLS[k + 1]
            arcs_ += bolt(V(a + 34, 170 + 6 * k, sgn * 60.4), V(b + 10, 182 - 6 * k, sgn * 60.4), M['org'], 11 * k + (sgn > 0), 0.5, 6, 3.0)
    O['GlowArc'] = join('GlowArc', arcs_)
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(462, 200), (472, 200), (474, 222), (466, 236), (460, 232), (464, 214)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['cu'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('EZMG-EXE', 62), lambda u, v, s=sgn: (X(446) - s * u, s * (RFW(X(446) - s * u, Z(152) + v) + 0.75), Z(152) + v)))
        d.append(place(text_mesh('DANGER HV', 34), lambda u, v, s=sgn: (X(700) - s * u, s * (RRW(X(700) - s * u, Z(174) + v) + 0.15), Z(174) + v)))
    for o in d: mat(o, M['wht'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'EZMG', dict(Decals='Receiver', Cells='Shroud', GlowCells='Shroud', GlowArc='Shroud', GlowOrange='Frame', GlowMag='Mag', OpticLens='Sight', GlowReticle='Sight'),
                  {'Trigger': P3(466, 200), 'Mag': P3(534, 420), 'Drum': P3(705, 135)})

def _post(O):
    # GlowMag rides the mag (which has its own origin): keep its world placement under the moved parent
    bpy.context.view_layer.update(); O['GlowMag'].matrix_parent_inverse = O['Mag'].matrix_world.inverted()
POST = _post
run(build_all, 'ezm')
