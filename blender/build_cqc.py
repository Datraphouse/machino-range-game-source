# CQC (CLOSE QUARTERS) - Mythic hand cannon / pump-shotgun hybrid. Ref: "CQC (Close.Quarters.Combat).jpg" side/top/rear sheet
# (+ ref 2, 3/4 view), traced on refs/myth/cqc_gridA/B/T/R_grid.png. Image px U = x, V = y (side elevation). Bore V 190.
#  dark front block 88-335 (V 126-222) with carry loop 122-232 (V 109-126), oval slot, vent row, brass swoosh lines;
#  glowing brass shroud 300-560 rising to V 95, sun-burst emblem + arch rings (glow); ribbed brass top 560-832 (V 91-122)
#  with dark tiger stripes, side link bars + discs; cylinder 690-812 (centre V 210, r 56) with a front collar; dark lower
#  frame 520-832 (V 266-322), red-copper rod 590-650; trigger guard 645-801 (V 316-400); hammer 850-890; black rubber grip
#  832-1001 down to V 519 with brass side panels; shotgun tube 88-560 (centre V 278, r 30) + ribbed pump 200-397.
# Moving parts: SpinCylinder (indexes each shot), RecoilPump (forend racks after each shot), RecoilHammer, Mag (crane), Trigger.
# 913 px ~ 500 mm -> 0.55 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'cqc', 'assets_leg_cqc', 'cqc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 88, 190, 0.55
C0 = (-0.24, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 0.8, C0[1] + dy * 0.8, C0[2] + dz * 0.8)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Muzzle', 'Shroud', 'Receiver', 'RecoilHammer'], 'lower': ['Shotgun', 'RecoilPump', 'SpinCylinder', 'Mag', 'Trigger'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 190; SZ = 278; SR = 30 * MMPX

def materials():
    base_materials()
    M['gm'] = wornH('cqc_gm', '#262729', '#1c1d1f', metal=0.6, rough=0.62, wear='#8a8c90', edge=0.55, scratch=0.4, dirt=0.6, rust=0.25, seed=18101)
    M['stl'] = wornH('cqc_stl', '#5c5d5f', '#48494b', metal=1.0, rough=0.38, wear='#c8cacc', edge=0.85, scratch=0.9, dirt=0.55, seed=18102)
    M['brass'] = wornH('cqc_brass', '#9a7a44', '#7a5e32', metal=1.0, rough=0.34, wear='#e0c890', edge=0.7, scratch=0.6, dirt=0.55, seed=18103)
    M['gold'] = wornH('cqc_gold', '#b8944e', '#987636', metal=1.0, rough=0.26, wear='#f0dcaa', edge=0.6, dirt=0.4, seed=18104)
    M['blk'] = wornH('cqc_blk', '#1a1a1b', '#121213', metal=0.5, rough=0.5, wear='#55575b', edge=0.7, dirt=0.5, seed=18105)
    M['rub'] = wornH('cqc_rub', '#202021', '#18181a', metal=0.0, rough=0.75, wear='#48494c', edge=0.5, dirt=0.4, seed=18106)
    M['red'] = wornH('cqc_red', '#6a2a22', '#4e1e18', metal=0.8, rough=0.36, wear='#c07a60', edge=0.6, dirt=0.4, seed=18107)
    energy('sun', '#ffa030', 2.2)
    energy('lens', '#ffb040', 3.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m == M['sun'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.0, m=None): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', 10), 0.3, 1), m or M['stl'])
def ring(x0, x1, r, m, z, seg=24, lip=1.0, r0=0.0):
    return mat(bevel(plathe('rg', [(X(x0), r0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), r0)], seg, Z(z)), 0.3, 1), m)
def arc(cx, cy, r, a0, a1, n=14): return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
def band(cx, cy, r0, r1, a0, a1, sgn, d, m, n=14):
    pts = arc(cx, cy, r1, a0, a1, n) + arc(cx, cy, r0, a1, a0, n)
    return mat(_flat_prism('bd', PP(pts), 'Y', *yy(sgn, d, d + 0.8)), m)

def filigree(x0, x1, ymid, amp, y, seed, r=0.6, m=None, n=4):
    R_ = random.Random(seed); out = []; pts = []
    for i in range(11):
        x = x0 + (x1 - x0) * i / 10; pts.append((x, ymid + amp * math.sin(i * 1.3 + seed)))
    out.append(wire(pts, y, m or M['brass'], r, n))
    for i in range(1, 10, 2):
        x, py = pts[i]; sg = R_.choice((-1, 1)); c = []
        for k in range(6):
            a = k / 5 * 4.2; rr = 7 * (1 - k / 7); c.append((x + rr * math.cos(a) * 0.9, py + sg * rr * math.sin(a)))
        out.append(wire(c, y, m or M['brass'], r * 0.75, n))
    return out

# ------------------------------------------------------------------ dark front block (hand-cannon barrel housing)
def build_muzzle():
    st = (ostep(88, 100, 132, 218, 14.0, 5, 5, 17.0, 126, 222) + ostep(100, 335, 126, 222, 17.0, 6, 5, 17.5, 126, 228))
    b = oloft('Muzzle', st, crown=0.6, sh=0.55)
    cut(b, plathe('bore', [(X(80), 0), (X(80), 8.0), (X(120), 8.0), (X(120), 0)], 16, Z(BZ - 28)))
    cut(b, plathe('b2', [(X(80), 0), (X(80), 6.0), (X(110), 6.0), (X(110), 0)], 12, Z(BZ + 10)))
    pocket(b, rrect(150, 138, 250, 154, 7), 17.5, depth=3.0, sides=(1, -1), ch=0.5)
    p = [mat(b, M['gm'])]
    # carry loop with slot (see-through)
    lp = cprism('lp', cp([(118, 128), (130, 108), (226, 108), (238, 128)], 4), 8.0, 2.4)
    through(lp, rrect(140, 113, 216, 122, 4), ch=0.4, hw=20)
    p.append(mat(bevel(lp, 0.4, 1), M['gm']))
    p.append(ring(84, 92, 9.5, M['stl'], BZ - 28, lip=0.6))
    for sgn in (1, -1):
        for k in range(5): p.append(PL(rrect(262 + k * 8, 170, 266 + k * 8, 184, 2), sgn, 17.2, M['blk'], 0.6, 0.2))
        p.append(PL([(100, 200), (330, 200), (330, 204), (100, 204)], sgn, 17.4, M['stl'], 0.6, 0.2))
        # brass swoosh lines (curved inlays) sweeping back to the shroud
        p.append(wire([(100, 150), (160, 168), (230, 185), (300, 190), (335, 178)], sgn * 17.9, M['brass'], 1.3, 4))
        p.append(wire([(120, 214), (180, 208), (250, 196), (310, 160), (335, 140)], sgn * 17.9, M['brass'], 1.3, 4))
        p.append(wire([(96, 134), (200, 132), (300, 140)], sgn * 17.6, M['brass'], 1.0, 4))
        p.append(wire([(140, 222), (200, 218), (270, 206), (320, 186)], sgn * 17.9, M['brass'], 1.0, 4))
        p.append(wire([(100, 176), (150, 186), (210, 200), (260, 214)], sgn * 17.9, M['brass'], 0.9, 4))
        p.append(wire([(240, 150), (290, 162), (330, 160)], sgn * 17.9, M['brass'], 0.9, 4))
        for x in (110, 320): p.append(scr(x, 212, sgn, 16.0, 19.2, 2.2))
        p.append(PL(rrect(96, 128, 112, 220, 3), sgn, 17.0, M['stl'], 1.4, 0.5))
    # clamp bands down to the shotgun tube
    for (a, b2) in ((140, 158), (318, 334)):
        cl = cprism('cl', cp([(a, 210), (b2, 210), (b2, 262), (a, 262)], 3), 14.0, 2.5)
        p.append(mat(bevel(cl, 0.4, 1), M['gm']))
        for sgn in (1, -1): p.append(scr((a + b2) / 2, 252, sgn, 13.0, 16.4, 3.0))
    return J('Muzzle', p)

# ------------------------------------------------------------------ glowing brass shroud with sun emblem + ribbed brass top
def build_shroud():
    st = (ostep(300, 340, 132, 236, 17.5, 6, 5, 21.0, 112, 238) + ostep(340, 470, 112, 238, 21.0, 8, 5, 22.0, 98, 240)
          + ostep(470, 560, 98, 240, 22.0, 8, 5, 20.0, 95, 236) + ostep(560, 690, 95, 160, 18.0, 7, 3, 16.0, 92, 152)
          + ostep(690, 835, 92, 152, 16.0, 7, 3, 14.0, 96, 150))
    s = oloft('Shroud', st, crown=0.75, sh=0.6)
    pocket(s, rrect(600, 104, 650, 118, 5), 18.0, depth=2.5, sides=(1, -1), ch=0.4)
    p = [mat(s, M['brass'])]
    CX, CY = 545, 248
    for sgn in (1, -1):
        hw = 22.0
        # arch rings + sun-burst (glow) inside darker engraved fields
        p.append(band(CX, CY, 96, 132, 8, 172, sgn, hw, M['gm'], 20))
        GP.append(band(CX, CY, 102, 110, 12, 168, sgn, hw + 0.4, M['sun'], 20))
        GP.append(band(CX, CY, 118, 126, 14, 166, sgn, hw + 0.4, M['sun'], 20))
        p.append(band(CX, CY, 40, 62, 0, 180, sgn, hw, M['gm'], 14))
        GP.append(band(CX, CY, 46, 56, 4, 176, sgn, hw + 0.4, M['sun'], 14))
        GP.append(band(CX, CY, 0, 22, 0, 180, sgn, hw + 0.4, M['sun'], 10))
        for k in range(9):                                      # flame petals of the sun
            a = math.radians(14 + k * 19); r0, r1 = 24, 40 + 6 * (k % 2)
            pts = [(CX + r0 * math.cos(a - 0.12), CY - r0 * math.sin(a - 0.12)), (CX + r1 * math.cos(a), CY - r1 * math.sin(a)), (CX + r0 * math.cos(a + 0.12), CY - r0 * math.sin(a + 0.12))]
            GP.append(mat(_flat_prism('pt', PP(pts), 'Y', *yy(sgn, hw + 0.2, hw + 1.0)), M['sun']))
        p.append(PL([(345, 224), (560, 224), (560, 236), (345, 236)], sgn, 21.4, M['gm'], 1.2, 0.4))
        p += filigree(345, 410, 160, 6, sgn * 21.9, 3 + (sgn > 0), 0.55, M['gm'])
        p += filigree(345, 410, 205, 5, sgn * 22.0, 5 + (sgn > 0), 0.55, M['gm'])
        p += filigree(660, 820, 140, 3, sgn * 17.0, 7 + (sgn > 0), 0.5, M['gm'])
        p.append(wire([(352, 140), (380, 126), (420, 116)], sgn * 18.9, M['gm'], 0.8, 4))
        # tiger stripes on the ribbed top (dark diagonal bands)
        for k in range(9):
            x = 470 + k * 38; p.append(PL([(x, 100), (x + 10, 99), (x - 6, 150), (x - 16, 150)], sgn, 18.6 - 0.25 * k, M['blk'], 0.8, 0.3))
        # vent slots in the shroud flank
        for k in range(4): p.append(PL(rrect(568 + k * 14, 124, 576 + k * 14, 146, 3), sgn, 18.3, M['blk'], 0.8, 0.3))
        # link bar with discs (ref: bar + two round bosses across the frame)
        p.append(mat(bevel(cprism('lb', cp(rrect(625, 112, 790, 124, 6), 1.5), 1.6, 0.5, sgn * 18.6), 0.2, 1), M['stl']))
        for x in (632, 785): p.append(mat(bevel(cyl('ds', P(x, 118), 9.0, *yy(sgn, 17.0, 21.0), 'Y', 16), 0.5, 1), M['stl']))
        p.append(mat(bevel(cyl('dl', P(640, 212), 12.0, *yy(sgn, 21.0, 25.0), 'Y', 18), 0.5, 1), M['stl']))
        p.append(mat(bevel(cyl('dl2', P(640, 212), 5.0, *yy(sgn, 24.0, 26.4), 'Y', 12), 0.3, 1), M['gm']))
    # top rib ridges along the ribbed top
    for k in range(10): p.append(mat(bevel(cprism('rr', cp([(568 + k * 26, 90), (582 + k * 26, 90), (582 + k * 26, 96), (568 + k * 26, 96)], 1.5), 9.0, 2.5), 0.2, 1), M['brass']))
    def top(x): t = (x - 340) / 130.0; return 112 - 14 * t, 21.0 + t
    for (a, b, m, d) in ((420, 446, 'gm', 0.5), (426, 434, 'sun', 0.9), (438, 442, 'sun', 0.9), (480, 506, 'gm', 0.5), (486, 494, 'sun', 0.9), (498, 502, 'sun', 0.9)):
        ta, ha = top(a); tb, hb = top(b) if b <= 470 else (98, 22.0)
        o = oloft('wb', ostep(a, b, ta - d / MMPX, 205, ha + d, 8, 3, hb + d, tb - d / MMPX, 205), crown=0.75, sh=0.6)
        (GP if m == 'sun' else p).append(mat(o, M[m]))
    p.append(mat(bevel(cprism('fs', cp([(330, 130), (346, 112), (354, 112), (354, 132)], 2), 4.0, 1.0), 0.2, 1), M['gm']))
    return J('Shroud', p)

# ------------------------------------------------------------------ frame + cylinder window + rear sight
def build_receiver():
    fr = [(560, 152), (690, 152), (690, 160), (812, 160), (832, 150), (860, 160), (870, 250), (840, 300), (832, 322), (520, 322), (520, 266), (560, 240)]
    r = cprism('Receiver', cp(fr, 8), 16.0, 6.0)
    through(r, rrect(688, 162, 814, 262, 10), ch=1.0, hw=40)
    p = [mat(bevel(r, 0.6, 1), M['gm'])]
    for sgn in (1, -1):
        p.append(PL([(530, 270), (830, 270), (826, 316), (530, 316)], sgn, 16.0, M['stl'], 1.6, 0.6))
        p.append(PL([(540, 278), (650, 278), (650, 310), (540, 310)], sgn, 17.4, M['gm'], 1.0, 0.4))
        p += dstamp(['CLOSE QUARTERS'], 548, 300, sgn, 18.4, 46.0, M['stl'])
        for (x, y) in ((535, 290), (690, 300), (820, 290), (845, 175)): p.append(scr(x, y, sgn, 16.0, 19.4, 2.4))
        p.append(mat(bevel(cyl('pv', P(765, 290), 5.0, *yy(sgn, 16.0, 19.6), 'Y', 12), 0.3, 1), M['brass']))
        # cylinder-side guard plate (rear elevation shows octagonal side guards)
        p.append(PL([(816, 170), (840, 170), (846, 200), (846, 250), (816, 258)], sgn, 22.0, M['gm'], 7.0, 2.5))
        p.append(PL([(818, 176), (838, 176), (842, 200), (842, 246), (818, 252)], sgn, 29.4, M['brass'], 0.9, 0.4))
        p.append(PL(rrect(826, 186, 840, 206, 3), sgn, 29.8, M['stl'], 1.4, 0.5))
    # red-copper ejector rod housing under the cylinder front
    p.append(mat(bevel(plathe('rd', [(X(580), 0), (X(580), 9.0), (X(660), 9.0), (X(660), 0)], 16, Z(262)), 0.4, 1), M['red']))
    p.append(ring(570, 584, 10.5, M['gm'], 262, lip=0.6)); p.append(ring(656, 672, 10.5, M['gm'], 262, lip=0.6))
    # trigger guard (see-through)
    tg = cprism('tg', cp([(645, 318), (800, 318), (796, 380), (780, 400), (680, 400), (648, 378)], 8), 6.0, 2.0)
    cut(tg, cprism('th', cp([(662, 322), (782, 322), (776, 372), (764, 386), (690, 386), (666, 368)], 7), 10.0, 1.0))
    p.append(mat(bevel(tg, 0.4, 1), M['gm']))
    # rear sight block + notched blade
    rs = cprism('rs', cp([(800, 140), (846, 140), (846, 152), (800, 152)], 2), 10.0, 2.0)
    p.append(mat(bevel(rs, 0.3, 1), M['gm']))
    for sgn in (1, -1): p.append(mat(bevel(cprism('rsb', cp(rrect(812, 128, 838, 142, 2), 1), 2.5, 0.6, sgn * 4.5), 0.2, 1), M['stl']))
    GP.append(mat(gbox('rdot', X(826), X(824), -1.0, 1.0, Z(141), Z(132)), M['sun']))
    return J('Receiver', p)

def build_hammer():
    h = cprism('hm', cp([(846, 168), (870, 120), (884, 112), (896, 122), (884, 134), (876, 150), (866, 176)], 3), 4.5, 1.4)
    p = [mat(bevel(h, 0.3, 1), M['gm'])]
    return J('RecoilHammer', p)

# ------------------------------------------------------------------ cylinder + crane
CZ, CR = 210, 56 * MMPX
def build_cylinder():
    d = plathe('SpinCylinder', [(X(694), 0), (X(694), CR - 3), (X(700), CR), (X(806), CR), (X(812), CR - 3), (X(812), 0)], 32, Z(CZ))
    for k in range(6):
        a = k / 6 * 2 * math.pi + math.pi / 6
        cut(d, gbox('fl', X(790), X(712), CR * math.cos(a) - 4.0, CR * math.cos(a) + 4.0, Z(CZ) + CR * math.sin(a) - 4.0, Z(CZ) + CR * math.sin(a) + 4.0))
        b = a + math.pi / 6
        cut(d, plathe('ch', [(X(686), 0), (X(686), 7.5), (X(712), 7.5), (X(712), 0)], 12, Z(CZ) + 19 * math.sin(b), 19 * math.cos(b)))
    p = [mat(bevel(d, 0.5, 1), M['stl'])]
    p.append(ring(740, 760, CR + 1.2, M['gm'], CZ, seg=32, lip=0.6))   # locking band (ref: belt + bolts)
    for k in range(6):
        a = k / 6 * 2 * math.pi + math.pi / 3
        p.append(mat(plathe('cs', [(X(690), 0), (X(690), 7.2), (X(698), 7.2), (X(698), 0)], 12, Z(CZ) + 19 * math.sin(a), 19 * math.cos(a)), M['brass']))
        p.append(mat(plathe('lb', [(X(746), 0), (X(746), 2.4), (X(754), 2.4), (X(754), 0)], 8, Z(CZ) + (CR + 1.4) * math.sin(a), (CR + 1.4) * math.cos(a)), M['stl']))
    return J('SpinCylinder', p)

def build_mag():
    p = [mat(bevel(cprism('cr', cp([(680, 252), (720, 252), (720, 266), (680, 266)], 3), 10.0, 2.5), 0.4, 1), M['gm'])]
    p.append(mat(bevel(plathe('ej', [(X(812), 0), (X(812), 6.0), (X(826), 6.0), (X(826), 0)], 12, Z(CZ)), 0.3, 1), M['stl']))
    return J('Mag', p)

# ------------------------------------------------------------------ shotgun tube + pump
def build_shotgun():
    t = plathe('Shotgun', [(X(88), 0), (X(88), SR - 1.5), (X(92), SR), (X(560), SR), (X(560), 0)], 32, Z(SZ))
    cut(t, plathe('sb', [(X(80), 0), (X(80), SR - 4.0), (X(130), SR - 4.0), (X(130), 0)], 24, Z(SZ)))
    p = [mat(bevel(t, 0.5, 1), M['stl'])]
    p.append(ring(88, 104, SR + 1.6, M['gm'], SZ, seg=32, lip=0.8, r0=SR - 4.0))
    for k in range(6):                                          # notched muzzle crown (ref: breaching teeth)
        a = k / 6 * 2 * math.pi
        cut(p[-1], gbox('nt', X(86), X(94), (SR + 3) * math.cos(a) - 2.5, (SR + 3) * math.cos(a) + 2.5, Z(SZ) + (SR + 3) * math.sin(a) - 2.5, Z(SZ) + (SR + 3) * math.sin(a) + 2.5))
    for sgn in (1, -1): p.append(mat(bevel(cyl('ph', P(112, 286), 3.0, *yy(sgn, SR - 2, SR + 3), 'Y', 10), 0.2, 1), M['blk']))
    for x in (400, 470, 540): p.append(ring(x, x + 10, SR + 1.0, M['gm'], SZ, lip=0.5))
    # magazine tube under the barrel, visible behind the pump
    p.append(mat(bevel(plathe('mt', [(X(400), 0), (X(400), 12.0), (X(580), 12.0), (X(580), 0)], 16, Z(SZ + 22)), 0.4, 1), M['gm']))
    for x in (430, 500): p.append(ring(x, x + 8, 13.0, M['stl'], SZ + 22, seg=16, lip=0.5))
    return J('Shotgun', p)

def build_pump():
    st = ostep(200, 216, 262, 330, 19.0, 4, 6, 21.0, 258, 334) + ostep(216, 380, 258, 334, 21.0, 4, 6, 21.0, 258, 334) + ostep(380, 397, 258, 334, 21.0, 4, 6, 19.0, 262, 330)
    pm = oloft('RecoilPump', st, crown=0.5, sh=0.55)
    p = [mat(pm, M['gm'])]
    for k in range(7):                                          # finger grooves (raised ribs)
        x = 238 + k * 20
        for sgn in (1, -1): p.append(PL(rrect(x, 290, x + 10, 334, 5), sgn, 21.0, M['gm'], 1.8, 0.8))
    for sgn in (1, -1):
        p.append(PL([(206, 280), (392, 280), (392, 286), (206, 286)], sgn, 19.2, M['stl'], 1.2, 0.4))
        p.append(scr(225, 300, sgn, 20.0, 23.0, 2.4))
    p.append(mat(bevel(cprism('pb', cp([(374, 236), (392, 236), (392, 262), (374, 262)], 2), 9.0, 2.0), 0.3, 1), M['gm']))
    return J('RecoilPump', p)

TRG = [(732, 322), (744, 322), (750, 350), (744, 376), (734, 372), (738, 350)]

# ------------------------------------------------------------------ grip: black rubber + brass side panels
def build_grip():
    g = [(832, 247), (920, 247), (946, 300), (979, 380), (1018, 456), (1028, 498), (1005, 512), (907, 520), (893, 492), (869, 452), (859, 420), (866, 398), (848, 372), (827, 340)]
    gr = oloft('Grip', [(X(830), Z(247), Z(330), 13.0, 3, 3)], crown=0.6) if False else cprism('Grip', cp(g, 14), 15.0, 7.0)
    p = [mat(bevel(gr, 0.6, 1), M['rub'])]
    for sgn in (1, -1):
        # upper brass panel (forward, around the web) + lower heel panel, with a 1.5 mm gap lip
        p.append(PL([(890, 262), (932, 268), (944, 300), (913, 336), (916, 400), (904, 470), (890, 470), (870, 400), (862, 330)], sgn, 15.0, M['brass'], 2.2, 0.8))
        p.append(PL([(939, 440), (1013, 452), (1023, 492), (1001, 506), (931, 512), (931, 480)], sgn, 15.0, M['brass'], 2.2, 0.8))
        p.append(PL([(913, 340), (950, 320), (985, 392), (1010, 446), (939, 436), (922, 400)], sgn, 15.4, M['rub'], 2.0, 1.0))
        for (x, y) in ((900, 300), (981, 480)): p.append(scr(x, y, sgn, 16.0, 18.8, 3.0))
        for k in range(4): p.append(PL([(938 + k * 14, 360 + k * 18), (936 + k * 12, 358 + k * 18), (950 + k * 12, 400 + k * 18), (944 + k * 12, 402 + k * 18)], sgn, 16.6, M['blk'], 0.5, 0.2))
    p.append(mat(bevel(cprism('bp', cp([(905, 508), (1006, 498), (1031, 506), (1013, 526), (908, 530)], 4), 14.0, 4.0), 0.4, 1), M['rub']))
    for (a, b2) in ((909, 917), (923, 929)): p.append(mat(bevel(cprism('bs', cp([(a, 512), (b2, 510), (b2, 528), (a, 529)], 1), 14.6, 2.0), 0.2, 1), M['brass']))
    return J('Grip', p)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Shroud'] = build_shroud(); O['Receiver'] = build_receiver(); O['RecoilHammer'] = build_hammer()
    O['SpinCylinder'] = build_cylinder(); O['Mag'] = build_mag(); O['Shotgun'] = build_shotgun(); O['RecoilPump'] = build_pump()
    O['Grip'] = build_grip()
    O['GlowSun'] = join('GlowSun', GP)
    if GL: O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Pistol', par, {'Trigger': P3(738, 322), 'Mag': P3(752, CZ), 'SpinCylinder': P3(752, CZ), 'RecoilHammer': P3(860, 170), 'RecoilPump': P3(300, SZ)})

run(build_all, 'cqc')
