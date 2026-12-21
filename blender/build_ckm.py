# CACKLING KAMALA ("The Cackling Hyena") - Mythic hyena-skull heavy machine gun, non-glowing metallic.
# Refs: "Cackling Kamala Ref.jpg" (turnaround: middle row = full side view, front + back views on the left) and
# "Cackling Kamala.jpg" (3/4). Traced on refs/myth/ckm_gridA/B (2x) and ckm_gridF (front/back, 1x). Image px U, V.
# Side: muzzle U 30 -> butt 935 (905 px ~ 1160 mm -> 1.28 mm/px). Upper barrel axis V 347, lower barrel V 398.
# WIDTH (user rule, never flat) from the front/back views (scale 0.78 to side px): skull ~94 px -> hw 58 mm,
# receiver ~60 px -> hw 38 mm, twin drums side by side, each r ~58 mm, centred y +-60 mm.
# Moving parts: Mag (twin drums), SpinDrum (drum faces spin while firing), RecoilJaw (feed-jaw teeth rack), Trigger.
import os, math, random
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'ckm', 'assets_leg_ckm', 'ckm.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 30, 347, 1.28
C0 = (-0.58, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx * 1.5, C0[1] + dy * 1.5, C0[2] + dz * 1.5)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Skull', 'Handguard', 'Receiver', 'RecoilJaw', 'Optic'], 'lower': ['Lower', 'Mag', 'SpinDrum', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ, BZ2 = 347, 398

def materials():
    base_materials()
    M['gm'] = wornH('ckm_gm', '#2a3140', '#20262f', metal=0.85, rough=0.42, wear='#6c7686', edge=0.55, scratch=0.4, dirt=0.45, seed=21101)
    M['st'] = wornH('ckm_st', '#4c4f54', '#3a3d42', metal=0.95, rough=0.36, wear='#a2a6ac', edge=0.5, scratch=0.4, dirt=0.4, seed=21102)
    M['dk'] = wornH('ckm_dk', '#1e2024', '#16181b', metal=0.8, rough=0.45, wear='#5a5e64', edge=0.45, dirt=0.4, seed=21103)
    M['brz'] = wornH('ckm_brz', '#5a3a26', '#3e281a', metal=0.95, rough=0.45, wear='#b0805a', edge=0.7, scratch=0.3, dirt=0.55, seed=21104)
    M['bra'] = wornH('ckm_bra', '#9a8660', '#76664a', metal=1.0, rough=0.36, wear='#d0c4a0', edge=0.6, scratch=0.3, dirt=0.45, seed=21105)
    M['cu'] = wornH('ckm_cu', '#9a5a34', '#7a4426', metal=1.0, rough=0.3, wear='#e0a070', edge=0.4, dirt=0.3, seed=21106)
    M['wood'] = wornH('ckm_wood', '#4a3324', '#36241a', metal=0.0, rough=0.62, wear='#7a5a40', edge=0.4, dirt=0.5, seed=21107)
    M['bone'] = wornH('ckm_bone', '#8a7a62', '#6a5c48', metal=0.2, rough=0.55, wear='#c8b898', edge=0.5, dirt=0.6, seed=21108)
    M['cab'] = wornH('ckm_cab', '#6a6458', '#4e4a40', metal=0.7, rough=0.5, wear='#a8a090', edge=0.3, dirt=0.4, seed=21109)

def J(name, parts): return join(name, [o for o in parts if o is not None])
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=6): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def wire3(pts, m, r=0.7, n=6): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, y, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.0, m=None, n=6): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', n), 0.3, 1), m or M['st'])
def ring(x0, x1, r, m, z=BZ, seg=16, lip=1.0, r0=0.0, y=0.0):
    return mat(bevel(plathe('rg', [(X(x0), r0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), r0)], seg, Z(z), y), 0.3, 1), m)
def strut(path, w, y, t, m, ch=None):
    L, Rr = [], []
    for i, (x, py) in enumerate(path):
        a = path[max(i - 1, 0)]; b = path[min(i + 1, len(path) - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        ww = w[i] if isinstance(w, (list, tuple)) else w
        nx, ny = -dy / n * ww / 2, dx / n * ww / 2; L.append((x + nx, py + ny)); Rr.append((x - nx, py - ny))
    return mat(bevel(cprism('st', cp(L + Rr[::-1], 1.0), t, ch if ch is not None else min(t * 0.5, 3.0), y), 0.3, 1), m)
def filigree(x0, x1, yc, h, sgn, d, seed, m=None):
    """own-design engraved scrollwork: a running vine with alternating curls"""
    m = m or M['bra']; R_ = random.Random(seed); out = []; n = max(4, int((x1 - x0) / 8))
    out.append(wire([(x0 + (x1 - x0) * i / 20, yc + h * 0.25 * math.sin(i * 0.9)) for i in range(21)], sgn * d, m, 0.35, 4))
    for k in range(n):
        cx = x0 + (x1 - x0) * (k + 0.5) / n; s = 1 if k % 2 else -1; rr = h * R_.uniform(0.28, 0.42)
        out.append(wire([(cx + rr * math.cos(t * 0.5), yc + s * (rr - rr * math.sin(t * 0.5 + 1.57)) * 0.9) for t in range(0, 11)], sgn * d, m, 0.3, 4))
    return out

# ------------------------------------------------------------------ twin barrels: upper with brake + figurine, lower slotted tube
def build_barrels():
    p = []
    b = plathe('Barrels', [(X(30), 4.5), (X(30), 15.0), (X(33), 16.5), (X(74), 16.5), (X(77), 12.0), (X(77), 4.5)], 8, Z(BZ))
    for x in (38, 54): cut(b, gbox('pt', X(x + 12), X(x), -30.0, 30.0, Z(BZ) - 5.0, Z(BZ) + 5.0))       # side brake slots
    p.append(mat(bevel(b, 0.6, 1), M['st']))
    p.append(mat(bevel(plathe('b1', [(X(76), 0), (X(76), 10.5), (X(176), 10.5), (X(176), 0)], 16, Z(BZ)), 0.3, 1), M['st']))
    for (a, c, r) in ((86, 102, 14.0), (118, 124, 12.5), (136, 160, 15.5)): p.append(ring(a, c, r, M['st'], BZ, 12, 1.4))
    p.append(mat(bevel(plathe('bo', [(X(29), 0), (X(29), 6.0), (X(36), 6.0), (X(36), 0)], 12, Z(BZ)), 0.2, 1), M['dk']))
    # lower barrel: slotted shroud tube
    lb = plathe('lb', [(X(100), 4.0), (X(100), 13.5), (X(104), 15.0), (X(150), 15.0), (X(154), 13.0), (X(214), 13.0), (X(214), 4.0)], 12, Z(BZ2))
    for k in range(3): cut(lb, gbox('ls', X(112 + k * 12 + 7), X(112 + k * 12), -30.0, 30.0, Z(BZ2) - 4.0, Z(BZ2) + 4.0))
    p.append(mat(bevel(lb, 0.5, 1), M['st']))
    p.append(mat(plathe('lbo', [(X(99), 0), (X(99), 5.0), (X(106), 5.0), (X(106), 0)], 12, Z(BZ2)), M['dk']))
    p.append(ring(158, 174, 15.5, M['dk'], BZ2, 12, 1.2))
    # sight clamp + hyena figurine (own stylised prowling silhouette)
    p.append(mat(bevel(cprism('cl', cp([(92, 330), (146, 330), (146, 340), (92, 340)], 1.5), 8.0, 2.0), 0.3, 1), M['st']))
    p.append(mat(bevel(cprism('cs', cp([(100, 340), (110, 340), (110, 352), (100, 352)], 1), 9.0, 1.5), 0.3, 1), M['st']))
    p.append(mat(bevel(cprism('hy', cp([(104, 312), (114, 306), (128, 308), (140, 312), (140, 320), (126, 322), (110, 322)], 2), 4.5, 1.6), 0.3, 1), M['brz']))   # sloped body (high shoulders)
    p.append(mat(bevel(cprism('hyh', cp([(94, 304), (102, 300), (110, 304), (112, 312), (104, 316), (96, 312), (90, 310)], 1.5), 3.4, 1.2), 0.3, 1), M['brz']))   # head
    for sgn in (1, -1): p.append(mat(bevel(cprism('hye', cp([(104, 302), (108, 296), (110, 302)], 0.5), 1.0, 0.3, sgn * 2.4), 0.1, 1), M['brz']))   # ears
    for (x0, x1, y) in ((108, 106, 2.6), (114, 116, -2.6), (132, 130, 2.6), (138, 140, -2.6)):
        p.append(mat(tube_path('lg', [Vector((X(x0), y, Z(320))), Vector((X((x0 + x1) / 2 + 1), y, Z(326))), Vector((X(x1), y, Z(331)))], 1.4, M['brz'], 6), M['brz']))
    p.append(mat(tube_path('tl', [Vector((X(140), 0, Z(314))), Vector((X(146), 0, Z(320))), Vector((X(147), 0, Z(326)))], 1.2, M['brz'], 6), M['brz']))
    return J('Barrels', p)

# ------------------------------------------------------------------ hyena-skull front shroud (wide), open jaws with teeth
def build_skull():
    """traced from refs/myth/ckm_skull_grid (4x): cranium V312-366, deep eye + temple sockets, open mouth V367-397,
    cheekbone arch round the jaw muscle, hooked lower jaw with a chin point to V445, long front fangs"""
    p = []
    st = (ostep(172, 190, 334, 362, 13.0, 5, 4, 22.0, 320, 366) + ostep(190, 230, 320, 366, 22.0, 8, 6, 38.0, 312, 370)
          + ostep(230, 262, 312, 370, 38.0, 12, 8, 46.0, 312, 382) + ostep(262, 292, 312, 382, 46.0, 12, 8, 38.0, 322, 404))
    s_ = oloft('Skull', st, crown=0.8, sh=0.5)
    p.append(mat(s_, M['brz']))
    p.append(mat(bevel(cprism('th', cp([(184, 364), (240, 364), (250, 396), (186, 398)], 2), 20.0, 3.0), 0.3, 1), M['dk']))   # dark throat
    for sgn in (1, -1):
        # recessed eye + temple sockets: dark discs set into the side, ringed by raised bone rims
        for (pts, d) in (([(206, 326), (226, 323), (230, 338), (212, 343), (204, 336)], 27.0), ([(232, 318), (246, 316), (250, 334), (236, 340)], 37.0)):
            p.append(mat(bevel(cprism('so', cp(pts, 3), 4.0, 1.0, sgn * d), 0.2, 1), M['dk']))
            rim = pts + [pts[0]]
            p.append(mat(tube_path('rm', [Vector((X(x), sgn * (d + 3.2), Z(py))) for x, py in rim], 1.6, M['brz'], 6), M['brz']))
        # brow ridge + cheekbone arch wrapping the jaw muscle (curved bone bands)
        p.append(mat(tube_path('bw', [Vector((X(x), sgn * y, Z(py))) for x, py, y in ((194, 324, 20.0), (214, 318, 28.0), (236, 313, 37.0), (262, 314, 44.0))], 2.6, M['brz'], 8), M['brz']))
        p.append(mat(tube_path('zy', [Vector((X(x), sgn * y, Z(py))) for x, py, y in ((212, 348, 30.0), (232, 352, 40.0), (250, 364, 45.5), (256, 382, 46.5), (246, 398, 40.0), (230, 404, 30.0))], 4.0, M['brz'], 8), M['brz']))
        p.append(mat(tube_path('ms', [Vector((X(x), sgn * y, Z(py))) for x, py, y in ((240, 366, 40.0), (244, 378, 42.0), (238, 392, 36.0))], 2.2, M['dk'], 6), M['dk']))   # jaw muscle groove
    # hooked lower jaw with chin point (wraps the lower barrel)
    p.append(mat(bevel(cprism('lj', cp([(186, 396), (236, 392), (254, 402), (246, 414), (234, 412), (228, 430), (216, 446), (206, 444), (198, 420), (188, 408)], 3), 22.0, 7.0), 0.4, 1), M['brz']))
    p.append(mat(bevel(cprism('lj2', cp([(206, 414), (226, 414), (220, 438), (210, 438)], 2), 23.5, 2.0), 0.3, 1), M['dk']))   # chin groove
    # teeth: upper row + lower row, long front fangs
    for k in range(6):
        x = 184 + k * 8.5; hw = 12.0 + k * 3.0
        p.append(mat(bevel(cprism('tu', cp([(x, 362), (x + 6, 362), (x + 3, 371 + (3 if k % 2 else 0))], 0.5), hw, 2.0), 0.2, 1), M['bone']))
        p.append(mat(bevel(cprism('tl', cp([(x + 2, 397), (x + 7, 397), (x + 4.5, 389 - (3 if k % 2 == 0 else 0))], 0.5), hw, 2.0), 0.2, 1), M['bone']))
    for sgn in (1, -1):
        p.append(mat(bevel(cprism('fg', cp([(176, 358), (184, 358), (182, 372), (178, 386), (176, 372)], 0.6), 2.4, 1.0, sgn * 9.0), 0.2, 1), M['bone']))
        p.append(mat(bevel(cprism('fl', cp([(188, 398), (195, 398), (191, 382)], 0.5), 2.2, 0.9, sgn * 12.0), 0.2, 1), M['bone']))
    # snout ridge + nose
    p.append(mat(tube_path('sr', [Vector((X(x), 0, Z(py))) for x, py in ((176, 334), (200, 320), (240, 312), (284, 313))], 4.0, M['brz'], 8), M['brz']))
    p.append(mat(bevel(cprism('ns', cp([(172, 334), (182, 330), (184, 344), (174, 346)], 1), 8.0, 3.0), 0.3, 1), M['dk']))
    return J('Skull', p)

# ------------------------------------------------------------------ handguard with sinew straps + braided cable + lower copper rail
def build_handguard():
    st = ostep(270, 420, 312, 408, 34.0, 10, 8, 36.0, 310, 410) + ostep(420, 520, 310, 410, 36.0, 10, 8, 38.0, 304, 412)
    h = oloft('Handguard', st, crown=0.85, sh=0.6)
    pocket(h, [(300, 350), (420, 350), (420, 366), (300, 366)], 36.0, depth=5.0, sides=(1, -1), ch=1.0)   # dark side slot
    pocket(h, [(440, 362), (500, 358), (506, 372), (440, 374)], 37.0, depth=4.0, sides=(1, -1), ch=1.0)   # rear oval slot
    p = [mat(h, M['gm'])]
    p.append(mat(bevel(cprism('cr', cp([(286, 404), (512, 404), (522, 424), (300, 428)], 4), 30.0, 6.0), 0.4, 1), M['cu']))
    for k in range(9): p.append(mat(bevel(cprism('crg', cp(rrect(318 + k * 22, 408, 330 + k * 22, 422, 1.5), 0.6), 31.0, 1.0), 0.2, 1), M['dk']))   # lower copper rail / pump
    for sgn in (1, -1):
        p.append(PL(rrect(296, 348, 402, 382, 4), sgn, 35.4, M['dk'], 1.4, 0.4))
        p.append(PL(rrect(398, 348, 500, 382, 4), sgn, 37.0, M['dk'], 1.4, 0.4))
        for (a, b, d) in ((316, 360, 36.6), (372, 396, 36.9), (432, 476, 38.2)): p.append(PL(rrect(a, 360, b, 370, 4), sgn, d, M['st'], 0.8, 0.3))
        for x in (330, 360, 390): p.append(mat(bevel(cyl('pn', P(x, 358), 3.0, *yy(sgn, 30.0, 33.6), 'Y', 8), 0.2, 1), M['st']))
        # sinew / tendon straps flowing back from the skull over the shroud
        for k, path in enumerate(([(280, 318), (330, 314), (380, 322), (440, 314), (500, 318)],
                                  [(284, 336), (340, 340), (390, 334), (450, 342)],
                                  [(278, 392), (320, 384), (360, 396), (410, 388)])):
            n_ = len(path); p.append(strut(path, [4 + (12 - k * 2) * math.sin(math.pi * (i + 0.5) / n_) for i in range(n_)], sgn * 35.6, 2.2, M['brz'], 1.0))
            p.append(mat(tube_path('sw', [Vector((X(x), sgn * 37.6, Z(py))) for x, py in path], 0.9, M['brz'], 6), M['brz']))
        p.append(PL(rrect(436, 380, 508, 388, 2), sgn, 37.0, M['bra'], 0.8, 0.3))
        for (x, y) in ((298, 342), (510, 330), (510, 398)): p.append(scr(x, y, sgn, 31.0, 38.0, 2.6, M['bra'], 6))
    # braided cable: from the skull cheek, sagging under the handguard, up to the medallion
    cab = [(290, 386, 38.0), (360, 398, 41.0), (440, 404, 41.0), (520, 396, 40.0), (580, 384, 40.0), (620, 372, 42.0)]
    p.append(wire3([(x, y, Z(z)) for x, y, z in [(a, c, b) for a, b, c in cab]], M['cab'], 3.2, 8) if False else None)
    p.append(mat(tube_path('cb', [Vector((X(x), y, Z(py))) for x, py, y in cab], 5.0, M['cab'], 8), M['cab']))
    for k in range(10):                                                      # braid bands
        t = k / 9; i = min(int(t * (len(cab) - 1)), len(cab) - 2); f = t * (len(cab) - 1) - i
        x = cab[i][0] + (cab[i + 1][0] - cab[i][0]) * f; py = cab[i][1] + (cab[i + 1][1] - cab[i][1]) * f; y = cab[i][2] + (cab[i + 1][2] - cab[i][2]) * f
        p.append(mat(bevel(plathe('bb', [(-1.2, 0), (-1.2, 5.6), (1.2, 5.6), (1.2, 0)], 8, 0.0), 0.2, 1), M['bra']))
        p[-1].location = (X(x), y, Z(py))
    return J('Handguard', p)

# ------------------------------------------------------------------ receiver: engraved gunmetal + brass panels, feed mouth, medallion, top rail
def build_receiver():
    st = ostep(518, 560, 302, 414, 38.0, 10, 8, 40.0, 300, 416) + ostep(560, 700, 300, 416, 40.0, 10, 8, 40.0, 300, 412) + ostep(700, 762, 300, 412, 40.0, 10, 8, 34.0, 306, 396)
    r = oloft('Receiver', st, crown=0.85, sh=0.6)
    pocket(r, [(578, 350), (640, 350), (640, 412), (578, 412)], 40.0, depth=14.0, sides=(1, -1), ch=1.5)   # open feed windows (rounds visible)
    p = [mat(r, M['gm'])]
    for sgn in (1, -1):
        for pts in ([(522, 304), (574, 304), (574, 346), (522, 346)], [(644, 304), (758, 306), (758, 338), (644, 338)], [(522, 380), (574, 380), (574, 410), (522, 410)]):
            p.append(PL(pts, sgn, 38.6, M['bra'], 1.4, 0.5))
        p += filigree(526, 570, 320, 12, sgn, 40.4, 3 + (sgn > 0))
        p += filigree(650, 752, 316, 10, sgn, 40.4, 7 + (sgn > 0)); p += filigree(650, 752, 330, 8, sgn, 40.4, 9 + (sgn > 0)); p += filigree(526, 570, 336, 8, sgn, 40.4, 13 + (sgn > 0))
        p += filigree(526, 570, 395, 12, sgn, 40.4, 11 + (sgn > 0))
        p.append(PL([(574, 336), (640, 336), (640, 342), (574, 342)], sgn, 39.0, M['bra'], 1.0, 0.4))
        # medallion with hyena face (own stylised mask)
        p.append(mat(bevel(cyl('md', P(680, 360), 18.0, *yy(sgn, 38.0, 44.0), 'Y', 24), 0.6, 1), M['bra']))
        p.append(mat(bevel(cyl('md2', P(680, 360), 14.0, *yy(sgn, 43.5, 45.0), 'Y', 24), 0.3, 1), M['gm']))
        p.append(PL([(670, 350), (676, 346), (680, 352), (684, 346), (690, 350), (688, 364), (680, 372), (672, 364)], sgn, 45.0, M['bra'], 1.2, 0.4))
        p.append(PL(rrect(702, 344, 744, 374, 3), sgn, 40.0, M['dk'], 1.6, 0.5))              # side box
        for (x, y) in ((710, 352), (736, 352), (710, 366), (736, 366)): p.append(scr(x, y, sgn, 40.0, 42.6, 1.8, M['st'], 6))
        for (x, y) in ((528, 344), (528, 372), (744, 340)): p.append(scr(x, y, sgn, 34.0, 41.0, 2.4, M['st'], 6))
    # hyena head over the feed mouth (own stylised snarling head), teeth hanging over the rounds
    hd = [(572, 330), (580, 318), (596, 310), (606, 300), (614, 306), (626, 302), (640, 312), (644, 334), (636, 350), (600, 348), (588, 340)]
    p.append(mat(bevel(cprism('hh', cp(hd, 5), 44.0, 12.0), 0.5, 1), M['brz']))
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('he', P(600, 322), 3.6, *yy(sgn, 34.0, 45.0), 'Y', 8), 0.3, 1), M['dk']))
        p.append(mat(tube_path('hb', [Vector((X(x), sgn * 44.0, Z(py))) for x, py in ((590, 318), (604, 314), (618, 318))], 1.6, M['brz'], 6), M['brz']))   # brow
        p.append(mat(tube_path('hm', [Vector((X(x), sgn * 44.0, Z(py))) for x, py in ((576, 336), (592, 340), (612, 344), (632, 340))], 1.4, M['dk'], 6), M['dk']))   # lip line
    for sgn in (1, -1): p.append(mat(bevel(cprism('hear', cp([(612, 304), (620, 292), (626, 304)], 1), 4.0, 1.2, sgn * 22.0), 0.2, 1), M['brz']))
    for k in range(7):
        x = 584 + k * 7.5
        p.append(mat(bevel(cprism('ht', cp([(x, 346), (x + 5.5, 346), (x + 2.7, 358 + (6 if k in (1, 5) else 0))], 0.5), 40.0, 1.6), 0.2, 1), M['bone']))
    # rounds in the feed window (horizontal, pointing forward), with a brass guide rail
    for k in range(4):
        y = 362 + k * 15
        for yy_ in (-31.0, 31.0):
            p.append(mat(bevel(plathe('rd', [(X(638), 0), (X(638), 7.4), (X(604), 7.4), (X(596), 5.8), (X(588), 2.6), (X(584), 0)], 12, Z(y), yy_), 0.2, 1), M['cu']))
            p.append(mat(plathe('rc', [(X(642), 0), (X(642), 7.8), (X(638), 7.8), (X(638), 0)], 12, Z(y), yy_), M['bra']))
    # top rail (picatinny) + rear sight (non-glowing optic)
    p.append(mat(bevel(cprism('tr', cp([(486, 296), (640, 296), (640, 304), (486, 304)], 1.5), 12.0, 2.5), 0.3, 1), M['st']))
    for k in range(12): p.append(mat(bevel(cprism('rt', cp(rrect(490 + k * 12.5, 290, 497 + k * 12.5, 297, 1), 0.6), 12.0, 1.5), 0.2, 1), M['st']))
    # stock connector + strap mount
    p.append(mat(bevel(cprism('sc', cp([(746, 300), (790, 300), (790, 312), (746, 312)], 1.5), 20.0, 3.0), 0.3, 1), M['st']))
    return J('Receiver', p)

def build_jaw():
    """metal feed jaws: row of curved fangs on top of the handguard/receiver joint (racks back on reload)"""
    p = [mat(bevel(cprism('RecoilJaw', cp([(410, 296), (500, 296), (504, 306), (406, 306)], 1.5), 14.0, 3.0), 0.3, 1), M['st'])]
    for k in range(7):
        x = 414 + k * 12
        p.append(mat(bevel(cprism('jf', cp([(x, 306), (x + 7, 306), (x + 2, 318), (x - 2, 316)], 1), 5.0, 1.5), 0.2, 1), M['bone']))
    return J('RecoilJaw', p)

def build_optic():
    p = [mat(bevel(cprism('ob', cp([(596, 296), (628, 296), (624, 288), (600, 288)], 1.5), 10.0, 2.0), 0.3, 1), M['st'])]
    rs = cprism('rs', cp([(604, 288), (604, 272), (610, 266), (616, 266), (622, 272), (622, 288)], 2), 4.0, 1.2)
    through(rs, rrect(608, 270, 618, 280, 4), ch=0.4, hw=20)
    p.append(mat(bevel(rs, 0.3, 1), M['st']))
    return J('Optic', p)

# ------------------------------------------------------------------ lower: trigger guard + carved wood pistol grip
def build_lower():
    """trigger guard + one-piece carved wood grip and lower stock beam (thumbhole between beam and stock block)"""
    p = []
    p.append(mat(bevel(cprism('tg', cp([(648, 412), (662, 412), (664, 440), (692, 448), (700, 456), (652, 452)], 2), 10.0, 3.0), 0.4, 1), M['st']))
    wd = [(690, 412), (744, 412), (738, 424), (740, 436), (752, 440), (810, 412), (848, 400), (866, 436), (800, 458), (752, 476), (746, 488), (712, 490), (702, 466), (690, 440)]
    p.append(mat(bevel(cprism('gr', cp(wd, 6), 20.0, 7.0), 0.5, 1), M['wood']))
    R_ = random.Random(77)
    for sgn in (1, -1):                                                          # carved swirl grain (own pattern)
        for k in range(7):
            y = 420 + k * 9
            p.append(wire([(694 + (y - 412) * 0.12, y), (712, y + 4), (730, y - 2), (740, y + 2)], sgn * 19.4, M['dk'], 0.85, 4))
        for k in range(5):
            o = k * 6
            p.append(wire([(750, 452 + o * 0.8), (780, 440 + o * 0.85), (812, 426 + o * 0.9), (846, 412 + o)], sgn * 19.4, M['dk'], 0.85, 4))
        for k in range(8):
            cx, cy = R_.uniform(712, 840), 0; cy = 470 - (cx - 712) * 0.33 + R_.uniform(-10, 4)
            if cx < 745: cy = R_.uniform(420, 480)
            p.append(wire([(cx + 5 * math.cos(t * 0.7), cy + 4 * math.sin(t * 0.7)) for t in range(10)], sgn * 19.5, M['dk'], 0.7, 4))
    return p

TRG = [(668, 418), (676, 418), (678, 432), (672, 444), (666, 440), (670, 430)]

# ------------------------------------------------------------------ twin drum magazines (side by side, the width of the gun)
DR = 52.0; DY = 58.0; DZ = 450; DX0, DX1 = 548, 642
def build_mag():
    p = []
    for sgn in (1, -1):
        d = plathe('dr', [(X(DX0), 0), (X(DX0), DR - 6), (X(DX0) - 4, DR), (X(DX1) + 4, DR), (X(DX1), DR - 6), (X(DX1), 0)], 28, Z(DZ), sgn * DY)
        p.append(mat(bevel(d, 0.6, 1), M['gm']))
        for x in (558, 632): p.append(ring(x - 3, x + 3, DR + 1.2, M['cu'], DZ, 28, 0.8, y=sgn * DY))   # copper bands
        # outer-side vent grille (louvres) on each drum's outside flank
        for k in range(5):
            z = DZ - 20 + k * 10
            p.append(mat(bevel(cprism('lv', cp(rrect(574, z - 2.5, 620, z + 2.5, 1), 0.6), 6.0, 1.6, sgn * (DY + DR - 4.0)), 0.2, 1), M['dk']))
        p.append(mat(bevel(cprism('lvf', cp(rrect(568, DZ - 28, 626, DZ + 30, 4), 2), 3.0, 1.0, sgn * (DY + DR - 7.0)), 0.3, 1), M['st']))
        # feed neck up into the receiver
        p.append(mat(bevel(cprism('nk', cp([(572, 404), (636, 404), (630, 420), (578, 420)], 2), 14.0, 4.0, sgn * 26.0), 0.4, 1), M['gm']))
    p.append(mat(bevel(cprism('br', cp([(560, 404), (640, 404), (640, 420), (560, 420)], 2), 30.0, 5.0), 0.4, 1), M['st']))   # bridge
    return J('Mag', p)

def build_spin():
    """drum front faces (paw emblem plates) - spin while firing"""
    p = []
    for sgn in (1, -1):
        f = plathe('SpinDrum', [(X(DX0) + 6, 0), (X(DX0) + 6, DR - 8), (X(DX0) + 2, DR - 10), (X(DX0) + 2, 0)], 28, Z(DZ), sgn * DY)
        p.append(mat(bevel(f, 0.3, 1), M['bra']))
        # paw print: pad + 4 toes (own simple emblem) on the drum face, facing forward (-X face plane)
        for (dy, dz, r) in ((0, -6, 9.0), (-10, 8, 4.0), (-4, 14, 4.0), (4, 14, 4.0), (10, 8, 4.0)):
            c = cyl('paw', P(PX0, PY0), r, -0.5, 0.5, 'Y', 12)
            c.rotation_euler = (0, 0, math.pi / 2); c.location = (X(DX0) + 6.5, sgn * DY + dy, Z(DZ) + dz)
            p.append(mat(c, M['dk']))
        for k in range(8):
            a = k / 8 * 2 * math.pi
            c = cyl('rv', P(PX0, PY0), 2.0, -0.8, 0.8, 'Y', 6); c.rotation_euler = (0, 0, math.pi / 2)
            c.location = (X(DX0) + 6.6, sgn * DY + (DR - 14) * math.cos(a), Z(DZ) + (DR - 14) * math.sin(a)); p.append(mat(c, M['st']))
    return J('SpinDrum', p)

# ------------------------------------------------------------------ skeleton stock: steel top bar, carved wood lower beam, buttpad, plaque
def build_stock():
    """traced from refs/myth/ckm_stock_grid (3x): black polymer block (top V322, raised slotted rail V312), triangular window,
    brass plaque V330-350, buttpad U897-936; the carved-wood grip + lower beam is built in build_lower (thumbhole between)"""
    p = []
    top = cprism('Stock', cp([(758, 304), (790, 322), (897, 320), (900, 436), (862, 438), (822, 384), (792, 366), (758, 362)], 5), 28.0, 8.0)
    through(top, [(842, 360), (888, 358), (858, 384)], ch=1.0, hw=60)                     # triangular window
    p.append(mat(bevel(top, 0.5, 1), M['gm']))
    rl = cprism('rl', cp([(774, 324), (780, 311), (862, 311), (868, 324)], 2), 9.0, 2.5)
    through(rl, rrect(790, 314, 850, 320, 2.5), ch=0.5, hw=30)
    p.append(mat(bevel(rl, 0.3, 1), M['st']))
    bp = cprism('bp', cp([(896, 318), (930, 318), (937, 330), (937, 430), (930, 440), (896, 440)], 5), 30.0, 7.0)
    p.append(mat(bevel(bp, 0.5, 1), M['dk']))
    for k in range(11): p.append(mat(bevel(cprism('bt', cp(rrect(934, 328 + k * 10, 939, 334 + k * 10, 1), 0.6), 28.0, 2.0), 0.2, 1), M['dk']))
    for sgn in (1, -1):
        p.append(PL(rrect(806, 330, 874, 350, 3), sgn, 28.2, M['bra'], 1.4, 0.5))           # brass name plaque
        for k in range(3): p.append(PL(rrect(814, 334 + k * 4.8, 866 - k * 10, 336 + k * 4.8, 0.5), sgn, 29.4, M['dk'], 0.4, 0.1))
        for (x, y) in ((810, 340), (870, 340)): p.append(scr(x, y, sgn, 28.0, 30.4, 1.6, M['st'], 6))
        p.append(PL([(852, 392), (892, 392), (892, 430), (870, 430)], sgn, 28.0, M['dk'], 1.2, 0.5))   # recessed lower panel
        p.append(scr(912, 424, sgn, 30.0, 33.0, 4.0, M['st'], 12))
        for k in range(6): p.append(scr(902, 340 + k * 16, sgn, 29.0, 31.6, 1.3, M['st'], 6))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Skull'] = build_skull(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver()
    O['RecoilJaw'] = build_jaw(); O['Optic'] = build_optic(); O['Lower'] = J('Lower', build_lower()); O['Mag'] = build_mag()
    O['SpinDrum'] = build_spin(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['st'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(670, 418), 'Mag': P3(595, 420), 'SpinDrum': P3(DX0, DZ), 'RecoilJaw': P3(455, 300)})

run(build_all, 'ckm')
