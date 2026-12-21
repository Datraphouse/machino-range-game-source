# MALWARE - Mythic green & black cyber-virus SMG ("Anti-Gravitar" sheet). Ref: "Malware.jpg" side/top/rear sheet
# (+ "Malware 34.jpg"), traced on refs/myth/mlw_gridA/B_grid.png. Image px U = x, V = y. Bore V 228.
#  forked muzzle brake 72-198 (V 197-258) + slotted glowing cage; olive collar 198-218; front shroud 218-537 (V 155-301)
#  with glowing side grilles + serpent engraving; handstop fang 202-248 down to V 358; rail 256-322; angled foregrip
#  383-521 down to V 505 with 6 charge bars; receiver 537-848 (V 147-278), optic base 448-660 + hood 568-595 (V 85-139);
#  vent grid, trigger hook 578-617, grip 640-740 down to V 447; stock strut 848-1052 (V 155-224) with glow window, rear
#  member to V 301, buttpad 1052-1094 (V 170-339); diagonal brace from (1040,301) to the grip base, continuing as an
#  under-slung blade to the tip at (475,562). 1022 px ~ 715 mm -> 0.70 mm/px.
# Moving parts: SpinCage (barrel cage spins while firing), RecoilHandle (charging knob), Mag (foregrip energy cell), Trigger.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'mlw', 'assets_leg_mlw', 'mlw.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 72, 228, 0.70
C0 = (-0.34, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx * 1.0, C0[1] + dy * 1.0, C0[2] + dz * 1.0)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Muzzle', 'SpinCage', 'Shroud', 'Receiver', 'Optic', 'RecoilHandle'], 'lower': ['Lower', 'Mag', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 228

def materials():
    base_materials()
    M['ti'] = wornH('mlw_ti', '#24272a', '#1b1e20', metal=0.9, rough=0.34, wear='#5c6266', edge=0.5, scratch=0.3, dirt=0.25, seed=20101)
    M['dk'] = wornH('mlw_dk', '#16181a', '#101213', metal=0.7, rough=0.45, wear='#50565a', edge=0.5, dirt=0.4, seed=20102)
    M['ol'] = wornH('mlw_ol', '#465742', '#36442f', metal=0.6, rough=0.4, wear='#8ea080', edge=0.6, dirt=0.45, seed=20103)
    M['poly'] = wornH('mlw_poly', '#1a1b1c', '#141516', metal=0.0, rough=0.7, wear='#44474a', edge=0.4, dirt=0.4, seed=20104)
    M['stl'] = wornH('mlw_stl', '#3c4044', '#30343a', metal=0.9, rough=0.34, wear='#7a8086', edge=0.5, scratch=0.3, dirt=0.2, seed=20107)
    M['eng'] = wornH('mlw_eng', '#5a6066', '#454a50', metal=1.0, rough=0.3, wear='#a8b0b6', edge=0.4, dirt=0.3, seed=20105)
    M['amb'] = wornH('mlw_amb', '#d8a020', '#b08018', metal=0.2, rough=0.5, wear='#f0d070', edge=0.2, seed=20106)
    energy('vir', '#10e050', 2.4)
    energy('lens', '#40ff80', 3.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m == M['vir'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=6): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.0, m=None, n=6): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', n), 0.3, 1), m or M['ti'])
def ring(x0, x1, r, m, z=BZ, seg=24, lip=0.8, r0=0.0):
    return mat(bevel(plathe('rg', [(X(x0), r0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), r0)], seg, Z(z)), 0.3, 1), m)
def glowp(pts, sgn, d, t=0.4): return mat(_flat_prism('gl', PP(pts), 'Y', *yy(sgn, d, d + t)), M['vir'])
def strut(path, w, y, t, m, ch=None):
    L, Rr = [], []
    for i, (x, py) in enumerate(path):
        a = path[max(i - 1, 0)]; b = path[min(i + 1, len(path) - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        ww = w[i] if isinstance(w, (list, tuple)) else w
        nx, ny = -dy / n * ww / 2, dx / n * ww / 2; L.append((x + nx, py + ny)); Rr.append((x - nx, py - ny))
    return mat(bevel(cprism('st', cp(L + Rr[::-1], 1.0), t, ch if ch is not None else min(t * 0.5, 3.0), y), 0.3, 1), m)
def serpent(x0, x1, ymid, amp, sgn, d, seed, m=None):
    """own-design serpent: tapered coiled body (two edge lines), staggered diamond scales, open-jawed head with eye + fangs"""
    m = m or M['eng']; out = []; N = 24
    sp = [(x0 + (x1 - x0) * i / N, ymid + amp * math.sin(i / N * 2.6 * math.pi + seed)) for i in range(N + 1)]
    w = [2.2 + 4.5 * min(i / 4, 1) * (1 - 0.6 * i / N) for i in range(N + 1)]      # thick behind the head, thin to the tail
    def off(k):
        res = []
        for i, (x, y) in enumerate(sp):
            a = sp[max(i - 1, 0)]; b = sp[min(i + 1, N)]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
            res.append((x - dy / n * w[i] * k, y + dx / n * w[i] * k))
        return res
    out.append(wire(off(1), sgn * d, m, 0.45, 4)); out.append(wire(off(-1), sgn * d, m, 0.45, 4))
    for i in range(2, N, 1):                                     # scales: two staggered diamond rows
        x, y = sp[i]; s_ = w[i] * 0.42
        if i % 2: continue
        for k in ((0.45,) if i % 4 else (-0.45,)):
            cx, cy = x, y + k * w[i]
            out.append(PL([(cx - s_, cy), (cx, cy - s_ * 0.8), (cx + s_, cy), (cx, cy + s_ * 0.8)], sgn, d - 0.7, m, 0.9, 0.12))
    hx, hy = sp[0]
    out.append(PL([(hx + 1, hy - 5), (hx - 12, hy - 7), (hx - 22, hy - 4), (hx - 12, hy - 1.5), (hx + 1, hy + 1)], sgn, d - 0.2, m, 0.6, 0.2))   # upper jaw
    out.append(PL([(hx + 1, hy + 2), (hx - 10, hy + 2), (hx - 18, hy + 6), (hx - 8, hy + 6), (hx + 1, hy + 5)], sgn, d - 0.2, m, 0.6, 0.2))   # lower jaw (open)
    out.append(PL([(hx - 16, hy - 2.5), (hx - 15, hy + 1.5), (hx - 14, hy - 2.5)], sgn, d - 0.1, m, 0.5, 0.1))                                # fang
    out.append(PL([(hx - 12, hy - 1.5), (hx - 11, hy + 1.5), (hx - 10, hy - 1.5)], sgn, d - 0.1, m, 0.5, 0.1))
    out.append(mat(bevel(cyl('eye', P(hx - 6, hy - 4.5), 1.2, *yy(sgn, d - 0.2, d + 0.5), 'Y', 8), 0.1, 1), M['vir']))                   # glowing eye
    for i in range(3, N, 6):                                     # 45-degree cyber circuit traces branching off the body
        x, y = sp[i]; e = off(1 if i % 12 == 3 else -1)[i]; t = 1 if e[1] > y else -1
        out.append(wire([e, (e[0] + 6, e[1] + 6 * t), (e[0] + 16, e[1] + 6 * t)], sgn * d, m, 0.35, 4))
    return out

# ------------------------------------------------------------------ forked muzzle brake + inner barrel
def build_muzzle():
    b = cprism('Muzzle', cp([(72, 206), (84, 200), (198, 200), (198, 256), (84, 256), (72, 250), (78, 240), (106, 235), (106, 221), (78, 216)][::-1], 2), 18.0, 6.0)
    p = [mat(bevel(b, 0.4, 1), M['ti'])]
    for sgn in (1, -1):
        p.append(PL(rrect(110, 218, 190, 238, 4), sgn, 18.0, M['dk'], 0.8, 0.3))
        for k in range(6): x = 116 + k * 13; GP.append(glowp(rrect(x, 221, x + 6, 235, 1.5), sgn, 18.6, 0.5))
        p.append(PL([(84, 201), (198, 201), (198, 205), (88, 205)], sgn, 17.6, M['ol'], 0.6, 0.2))
    p.append(mat(bevel(plathe('ib', [(X(74), 0), (X(74), 8.6), (X(104), 8.6), (X(104), 0)], 16, Z(BZ)), 0.3, 1), M['dk']))
    p.append(mat(plathe('bo', [(X(73), 0), (X(73), 5.0), (X(80), 5.0), (X(80), 0)], 12, Z(BZ)), M['poly']))
    p.append(ring(198, 218, 25.0, M['dk'], lip=1.6))                                      # dark collar
    for sgn in (1, -1): p.append(PL(rrect(200, 203, 216, 208, 2.5), sgn, 0.0, M['ol'], 0.1, 0.0) if False else None)
    return J('Muzzle', p)

def build_cage():
    c = plathe('SpinCage', [(X(108), 0), (X(108), 12.6), (X(192), 12.6), (X(192), 0)], 12, Z(BZ))
    for k in range(6): cut(c, gbox('sl', X(116 + k * 13 + 6), X(116 + k * 13), -14.0, 14.0, Z(BZ) - 14.0, Z(BZ) - 9.0))
    return join('SpinCage', [mat(bevel(c, 0.3, 1), M['vir'])])

# ------------------------------------------------------------------ front shroud: grilles, cheek cutouts, serpent, fang, rail
def build_shroud():
    st = (ostep(218, 236, 162, 268, 18.0, 11, 6, 21.0, 156, 290) + ostep(236, 300, 156, 290, 21.0, 13, 7, 22.0, 155, 306)
          + ostep(300, 470, 155, 306, 22.0, 13, 8, 22.0, 155, 296) + ostep(470, 540, 155, 296, 22.0, 13, 8, 21.0, 152, 262))
    s = oloft('Shroud', st, crown=0.8, sh=0.6)
    pocket(s, [(236, 182), (420, 182), (420, 202), (236, 202)], 22.0, depth=4.0, sides=(1, -1), ch=0.8)   # upper grille
    pocket(s, [(300, 214), (530, 214), (530, 232), (300, 232)], 22.0, depth=4.0, sides=(1, -1), ch=0.8)   # lower grille
    p = [mat(s, M['ti'])]
    for sgn in (1, -1):
        # upper recess: dark engraved panel framed by a glow seam (ref: snake head inside)
        p.append(PL(rrect(240, 182, 420, 202, 2), sgn, 18.0, M['dk'], 0.8, 0.2))
        GP.append(wire([(240, 180), (484, 180)], sgn * 20.4, M['vir'], 0.7, 4))
        GP.append(wire([(240, 180), (240, 204), (420, 204)], sgn * 19.0, M['vir'], 0.55, 4))
        GP.append(glowp(rrect(450, 208, 472, 216, 1.5), sgn, 21.4, 0.6))
        p += serpent(330, 418, 192, 2, sgn, 19.0, 21 + (sgn > 0))
        # lower micro-glow ticks (two rows) behind the slab
        p.append(PL(rrect(364, 212, 532, 238, 2), sgn, 18.0, M['dk'], 0.8, 0.2))
        for row, (ya, yb) in enumerate(((214, 222), (227, 236))):
            for k in range(22):
                x = 368 + k * 7.4 + (3 if row else 0)
                if random.Random(k * 7 + row).random() < 0.8: GP.append(glowp(rrect(x, ya, x + 2.6 + 2 * (k % 3 == 0), yb, 0.5), sgn, 18.6, 0.6))
        # proud steel slab across the front, angled tail, one screw + chevron mark
        p.append(PL([(222, 208), (372, 208), (386, 222), (372, 238), (222, 238)], sgn, 22.6, M['stl'], 3.2, 1.2))
        p.append(scr(330, 223, sgn, 22.6, 26.4, 2.4, M['dk'], 8))
        p.append(PL([(228, 214), (238, 214), (230, 226)], sgn, 25.6, M['ol'], 0.4, 0.1))
        # big lower panel: glow border down the front and along the curved belly, diagonal plate seams, serpent body
        GP.append(wire([(234, 240), (234, 266), (262, 286), (300, 297), (400, 299), (480, 296), (532, 262)], sgn * 22.2, M['vir'], 0.8, 4))
        p.append(PL([(240, 244), (360, 244), (420, 290), (300, 292), (262, 282), (240, 266)], sgn, 21.6, M['ti'], 1.4, 0.5))
        p.append(PL([(366, 244), (446, 244), (470, 260), (440, 292), (426, 290)], sgn, 21.6, M['ti'], 1.4, 0.5))
        p += serpent(440, 528, 266, 9, sgn, 23.2, 3 + (sgn > 0))
        p.append(PL([(222, 166), (450, 166), (460, 176), (222, 176)], sgn, 19.6, M['ti'], 1.6, 0.6))   # upper armour band
        p.append(PL([(222, 180), (234, 180), (234, 270), (222, 262)], sgn, 20.6, M['ol'], 1.4, 0.5))
        for (x, y) in ((262, 188), (440, 280)): p.append(scr(x, y, sgn, 18.0, 23.4, 2.4, M['ti'], 6))
    # top cooling louvre grate ahead of the optic
    for k in range(8): p.append(mat(bevel(cprism('lv', cp(rrect(330 + k * 12, 155.6, 336 + k * 12, 159, 1), 0.6), 8.0, 1.0), 0.2, 1), M['dk']))
    # handstop fang + rail
    p.append(mat(bevel(cprism('fg', cp([(212, 262), (252, 262), (250, 290), (204, 358)], 1.5), 4.0, 1.6), 0.3, 1), M['ti']))
    p.append(mat(bevel(cprism('lip', cp([(195, 157), (222, 155), (222, 172), (200, 170)], 1.5), 14.0, 3.0), 0.3, 1), M['ol']))   # front top lip over the collar
    p.append(mat(bevel(cprism('rl', cp([(256, 298), (322, 298), (322, 308), (256, 308)], 1.5), 10.0, 2.0), 0.3, 1), M['dk']))
    for k in range(5): p.append(mat(bevel(cprism('rt', cp(rrect(260 + k * 13, 306, 268 + k * 13, 314, 1), 0.8), 10.0, 1.5), 0.2, 1), M['dk']))
    return J('Shroud', p)

# ------------------------------------------------------------------ receiver: vent grid, plates, controls
def build_receiver():
    st = ostep(536, 560, 150, 301, 21.0, 8, 6, 20.0, 147, 280) + ostep(560, 770, 147, 290, 20.0, 8, 6, 19.0, 147, 290) + ostep(770, 850, 147, 290, 19.0, 8, 6, 18.0, 147, 226)
    r = oloft('Receiver', st, crown=0.8, sh=0.6)
    for i in range(3):
        for j in range(3): pocket(r, rrect(548 + i * 9, 186 + j * 10, 554 + i * 9, 192 + j * 10, 3), 20.0, depth=3.0, sides=(1, -1), ch=0.3)
    pocket(r, [(612, 182), (836, 182), (836, 210), (612, 210)], 19.0, depth=4.0, sides=(1, -1), ch=0.8)
    p = [mat(r, M['ti'])]
    for sgn in (1, -1):
        p.append(PL(rrect(612, 182, 836, 210, 3), sgn, 14.2, M['dk'], 0.8, 0.2))
        for x in (668, 724, 780): p.append(PL(rrect(x - 3, 182, x + 3, 210, 1), sgn, 15.2, M['dk'], 1.8, 0.4))
        R_ = random.Random(7 + (sgn > 0))
        for (a, b) in ((614, 666), (670, 722), (726, 778), (782, 834)):     # each cell: 3 twisted plasma tendrils crossing in an X
            for st in range(3):
                ph = R_.uniform(0, 6.3); amp = R_.uniform(5.5, 9.5); fr = R_.uniform(0.8, 1.6); n = 12
                pts = [(a + (b - a) * t / n, 196 + amp * math.sin(t / n * math.pi * fr * 2 + ph) * math.sin(t / n * math.pi)) for t in range(n + 1)]
                GP.append(wire(pts, sgn * (15.0 + st * 0.5), M['vir'], R_.uniform(0.5, 1.0), 4))
            GP.append(mat(bevel(cyl('core', P((a + b) / 2, 196), 2.4, *yy(sgn, 14.8, 15.6), 'Y', 8), 0.1, 1), M['vir']))
        p.append(PL([(608, 176), (842, 176), (842, 180), (608, 180)], sgn, 19.4, M['ol'], 0.8, 0.3))
        p.append(PL([(608, 212), (842, 212), (842, 216), (608, 216)], sgn, 19.4, M['ol'], 0.8, 0.3))
        p.append(PL(rrect(570, 222, 620, 236, 3), sgn, 20.2, M['eng'], 1.0, 0.4))                # foundry plate
        p.append(PL(rrect(624, 254, 650, 262, 2), sgn, 20.4, M['dk'], 1.0, 0.4))                # fire selector
        p.append(PL([(598, 262), (606, 262), (602, 255)], sgn, 20.4, M['amb'], 0.4, 0.1))       # caution triangle
        p.append(scr(700, 240, sgn, 19.0, 21.4, 4.0, M['dk'], 14))                              # mag release
        for (x, y) in ((660, 230), (760, 232), (812, 238)): p.append(scr(x, y, sgn, 18.0, 20.6, 2.8, M['ti'], 12))
        p += serpent(640, 760, 252, 5, sgn, 19.6, 11 + (sgn > 0))
        R2 = random.Random(77 + (sgn > 0))
        for k in range(9):                                          # 45-degree cyber circuit traces with pads
            x0 = R2.uniform(612, 770); y0 = R2.uniform(218, 236); d1 = R2.uniform(6, 14); t = R2.choice((1, -1)); L2 = R2.uniform(14, 40)
            pts = [(x0, y0), (x0 + d1, y0), (x0 + d1 + 8, y0 + 8 * t), (x0 + d1 + 8 + L2, y0 + 8 * t)]
            p.append(wire(pts, sgn * 19.5, M['eng'], 0.4, 4))
            p.append(mat(bevel(cyl('pad', P(*pts[-1]), 1.4, *yy(sgn, 19.2, 20.1), 'Y', 8), 0.1, 1), M['eng']))
        for rr in (6, 11, 16, 21): p.append(wire([(792 + rr * math.cos(t / 20 * 6.283), 240 + rr * math.sin(t / 20 * 6.283)) for t in range(21)], sgn * 19.4, M['eng'], 0.45, 4))   # coiled-serpent disc
        p.append(PL([(540, 266), (690, 266), (690, 272), (540, 272)], sgn, 18.0, M['ol'], 0.8, 0.3))
    # top deck: olive side rails + scale engraving along the spine
    for sgn in (1, -1): p.append(mat(bevel(cprism('tr', cp([(660, 146), (848, 146), (848, 152), (660, 152)], 1), 2.0, 0.6, sgn * 15.0), 0.2, 1), M['ol']))
    for k in range(10): p.append(mat(bevel(cprism('sc', cp([(668 + k * 18, 145), (676 + k * 18, 143), (684 + k * 18, 145), (676 + k * 18, 147)], 0.5), 6.0, 0.8), 0.1, 1), M['eng']))
    return J('Receiver', p)

def build_handle():
    h = cyl('RecoilHandle', P(820, 168), 6.0, 18.0, 30.0, 'Y', 16)
    p = [mat(bevel(h, 0.5, 1), M['ol'])]
    p.append(mat(bevel(cyl('hs', P(820, 168), 3.0, 14.0, 19.0, 'Y', 10), 0.2, 1), M['ti']))
    return J('RecoilHandle', p)

# ------------------------------------------------------------------ reflex optic
def build_optic():
    p = [mat(bevel(cprism('ob', cp([(448, 146), (470, 136), (660, 136), (664, 146)], 2), 16.0, 3.0), 0.4, 1), M['ti'])]
    p.append(mat(bevel(cprism('or', cp([(560, 136), (604, 136), (596, 128), (566, 128)], 1.5), 12.0, 2.0), 0.3, 1), M['dk']))
    hd = cprism('hd', cp([(560, 136), (568, 92), (576, 82), (594, 82), (604, 96), (610, 136)], 3), 13.0, 3.5)
    through(hd, [(570, 128), (575, 94), (580, 88), (592, 88), (598, 98), (602, 128)], ch=0.6, hw=30)
    p.append(mat(bevel(hd, 0.4, 1), M['ol']))
    for sgn in (1, -1): p.append(PL([(566, 100), (600, 100), (600, 104), (566, 104)], sgn, 13.0, M['ti'], 0.8, 0.3))
    GL.append(mat(gbox('OpticLens', X(584), X(581), -12.8, 12.8, Z(122), Z(94)), M['lens']))
    GP.append(mat(bevel(plathe('ret', [(X(580.5), 4.0), (X(580.5), 5.4), (X(580.0), 5.4), (X(580.0), 4.0)], 16, Z(108)), 0.05, 1), M['vir']))
    for sgn in (1, -1): GP.append(mat(gbox('rh', X(580.5), X(580.0), sgn * 1.0, sgn * 7.0, Z(108) - 0.3, Z(108) + 0.3), M['vir']))
    GP.append(mat(gbox('rv', X(580.5), X(580.0), -0.3, 0.3, Z(108) - 7.0, Z(108) + 7.0), M['vir']))
    return J('Optic', p)

# ------------------------------------------------------------------ lower: trigger hook, pistol grip
def build_lower():
    p = []
    p.append(mat(bevel(cprism('tg', cp([(574, 276), (590, 276), (586, 334), (606, 352), (600, 362), (572, 340)], 2), 5.0, 1.6), 0.3, 1), M['ti']))
    g = [(640, 282), (712, 288), (726, 336), (748, 410), (744, 426), (692, 432), (660, 424), (646, 384), (638, 360), (588, 368), (632, 344), (638, 320)]
    gr = cprism('gr', cp(g, 5), 14.0, 5.0)                                   # rear grip with forward finger spur
    p.append(mat(bevel(gr, 0.5, 1), M['poly']))
    for sgn in (1, -1):
        pan = [(656, 376), (732, 368), (740, 414), (688, 422), (664, 414)]     # lower honeycomb panel inside a lip
        p.append(PL(pan, sgn, 14.0, M['poly'], 1.2, 0.6))
        for j in range(4):
            for i in range(7):
                cx = 664 + i * 10 + (5 if j % 2 else 0); cy = 380 + j * 10
                if cx > 734 or cx < 660 + (cy - 376) * 0.2: continue
                p.append(mat(bevel(cyl('hx', P(cx, cy), 3.0, *yy(sgn, 14.6, 15.8), 'Y', 6), 0.2, 1), M['poly']))
        p.append(PL([(650, 338), (676, 338), (663, 360)], sgn, 14.6, M['ol'], 1.0, 0.4))          # triangle accent
        p.append(PL([(642, 286), (706, 290), (712, 304), (646, 302)], sgn, 14.4, M['ol'], 0.8, 0.3))  # olive thumb bevel
        for k in range(4): p.append(PL(rrect(700 + k * 2, 312 + k * 12, 716 + k * 2, 316 + k * 12, 1), sgn, 14.4, M['poly'], 0.8, 0.3))   # backstrap ribs
    p.append(mat(bevel(cprism('gb', cp([(684, 424), (746, 416), (750, 428), (690, 438)], 1.5), 15.0, 3.0), 0.3, 1), M['ti']))
    return p

TRG = [(594, 276), (602, 276), (602, 286), (602, 286), (606, 304), (600, 326), (592, 324), (596, 304)]

# ------------------------------------------------------------------ angled foregrip = energy cell (Mag)
def build_mag():
    f = [(383, 300), (456, 300), (470, 340), (522, 456), (518, 474), (436, 502), (426, 490), (420, 440), (400, 360)]
    fg = cprism('Mag', cp(f, 5), 15.0, 5.0)
    pocket(fg, [(440, 350), (462, 344), (488, 420), (466, 428)], 15.0, depth=3.0, sides=(1, -1), ch=0.5)
    p = [mat(bevel(fg, 0.5, 1), M['poly'])]
    for sgn in (1, -1):
        for k in range(6):
            y = 356 + k * 12; x0 = 444 + (y - 350) * 0.36; p.append(glowp([(x0, y), (x0 + 16, y - 4), (x0 + 17, y), (x0 + 1, y + 4)], sgn, 12.4, 0.8))
        for k in range(8):
            y = 318 + k * 22; x0 = 392 + (y - 300) * 0.42
            if y > 345 and y < 430: continue
            p.append(PL([(x0, y), (x0 + 40, y), (x0 + 42, y + 5), (x0 + 2, y + 5)], sgn, 15.0, M['poly'], 1.0, 0.5))
        p.append(PL([(386, 300), (452, 300), (458, 314), (392, 314)], sgn, 15.2, M['ol'], 0.8, 0.3))
    p.append(mat(bevel(cprism('spur', cp([(424, 490), (436, 500), (428, 524), (418, 516)], 1), 10.0, 2.0), 0.3, 1), M['ti']))
    return J('Mag', p)

# ------------------------------------------------------------------ skeleton stock + buttpad + brace + blade
def build_stock():
    p = []
    st = ostep(848, 1052, 155, 186, 15.0, 5, 4, 14.0, 157, 184)
    s = oloft('Stock', st, crown=0.8, sh=0.6)
    p.append(mat(s, M['ti']))
    rm = cprism('rm', cp([(870, 180), (1052, 180), (1052, 306), (1026, 306), (1026, 262)], 4), 12.0, 4.0)
    through(rm, [(936, 194), (1010, 194), (1010, 236)], ch=0.6, hw=30)                 # skeleton opening
    p.append(mat(bevel(rm, 0.4, 1), M['ti']))
    p.append(mat(bevel(cprism('bp', cp([(1050, 168), (1088, 170), (1096, 182), (1096, 330), (1088, 340), (1050, 340)], 4), 18.0, 5.0), 0.4, 1), M['poly']))
    for sgn in (1, -1):
        p.append(PL([(862, 174), (1026, 174), (1026, 178), (862, 178)], sgn, 15.2, M['ol'], 0.8, 0.3))
        p += serpent(870, 1030, 166, 3, sgn, 15.6, 41 + (sgn > 0))
        p.append(scr(1040, 300, sgn, 11.0, 15.0, 4.0, M['ti'], 14))
        p.append(PL([(1016, 216), (1046, 216), (1046, 290), (1030, 290)], sgn, 13.2, M['ol'], 1.0, 0.4))
    for k in range(12): p.append(mat(bevel(cprism('bt', cp(rrect(1092, 186 + k * 12, 1098, 192 + k * 12, 1), 0.6), 16.0, 1.5), 0.2, 1), M['poly']))
    # rear sling loop
    p.append(mat(tube_path('sl', [Vector((X(1094), 0, Z(300))), Vector((X(1104), 0, Z(306))), Vector((X(1104), 0, Z(320))), Vector((X(1094), 0, Z(326)))], 2.0, M['ti'], 8), M['ti']))
    # diagonal brace (with glowing channel + coupler) and the under-slung blade continuing on the same line
    path = [(1040, 304), (900, 372), (780, 430), (720, 452)]
    p.append(strut(path, [30, 36, 38, 34], 0.0, 10.0, M['ti'], 6.0))
    for sgn in (1, -1):
        GP.append(wire([(1026, 312), (990, 328), (960, 346), (930, 356), (900, 372), (840, 402), (780, 430), (742, 446)], sgn * 10.3, M['vir'], 1.2, 6))
        p.append(strut([(1036, 300), (780, 418)], 4, sgn * 10.0, 0.8, M['ol'], 0.3))
    cpl = plathe('cp', [(-14, 0), (-12, 13.0), (12, 13.0), (14, 0)], 14, 0.0)
    import mathutils
    a = math.atan2(Z(368) - Z(432), X(900) - X(760)); cpl.matrix_world = mathutils.Matrix.Translation((X(880), 0, Z(377))) @ mathutils.Matrix.Rotation(a, 4, 'Y').inverted()
    p.append(mat(bevel(cpl, 0.4, 1), M['ol']))
    # thin parallel rod above the brace (ref: hydraulic line)
    p.append(mat(tube_path('rd', [Vector((X(1000), 0, Z(320))), Vector((X(900), 0, Z(345))), Vector((X(736), 0, Z(424)))], 2.2, M['dk'], 8), M['dk']))
    import mathutils as _mu
    ang = math.atan2(Z(345) - Z(424), X(900) - X(736))
    for (fx, L_, r_) in ((860, 10, 4.6), (852, 4, 5.6), (800, 8, 4.2), (740, 6, 4.0)):
        fy = 345 + (900 - fx) * 0.482
        f = plathe('ft', [(-L_ / 2, 0), (-L_ / 2, r_), (L_ / 2, r_), (L_ / 2, 0)], 10, 0.0)
        f.matrix_world = _mu.Matrix.Translation((X(fx), 0, Z(fy))) @ _mu.Matrix.Rotation(-ang, 4, 'Y')
        p.append(mat(bevel(f, 0.3, 1), M['ol'] if L_ != 4 else M['ti']))
    p.append(mat(tube_path('rs', [Vector((X(1000), 0, Z(320))), Vector((X(1008), 0, Z(306)))], 2.0, M['ti'], 8), M['ti']))   # rod mount into the stock
    # blade
    bl = [(744, 420), (762, 440), (704, 476), (610, 518), (478, 568), (470, 560), (560, 508), (640, 466), (700, 434)]
    p.append(mat(bevel(cprism('bl', cp(bl, 2.0), 8.0, 4.5), 0.3, 1), M['ti']))
    for sgn in (1, -1): p.append(PL([(716, 446), (744, 432), (750, 450), (722, 464)], sgn, 8.0, M['ol'], 1.6, 0.6))   # grip-base clamp
    for sgn in (1, -1):
        p.append(PL([(690, 452), (600, 494), (530, 524), (528, 528), (600, 500), (692, 458)], sgn, 3.0, M['ol'], 0.6, 0.2))
        for (x, y) in ((690, 456), (640, 478)): p.append(scr(x, y, sgn, 4.0, 6.2, 2.4, M['ti'], 6))
        p.append(PL([(660, 466), (690, 452), (694, 460), (664, 474)], sgn, 4.4, M['dk'], 0.8, 0.3))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['SpinCage'] = build_cage(); O['Shroud'] = build_shroud(); O['Receiver'] = build_receiver()
    O['RecoilHandle'] = build_handle(); O['Optic'] = build_optic(); O['Lower'] = J('Lower', build_lower()); O['Mag'] = build_mag()
    O['Stock'] = build_stock()
    O['GlowVirus'] = join('GlowVirus', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['ol'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(598, 286), 'Mag': P3(420, 300), 'SpinCage': P3(174, BZ), 'RecoilHandle': P3(820, 168)})

run(build_all, 'mlw')
