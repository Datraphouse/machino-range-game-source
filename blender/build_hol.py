# HAND OF THE LAW ("HK-44 PEACEKEEPER") - tactical police revolver (Legendary Grade). Ref: Legendary Grade/Hand Of The Law Ref.jpg,
# right-hand side profile crop 780,135,1345,395 x2.0 (refs/leg/hol_grid.png); widths from the top view (refs/leg/holtop_grid.png) and
# front/back views (refs/leg/holfr_grid.png). Muzzle px 10, bore y 130, ~1100 px -> ~380 mm (0.345 mm/px).
# Half-widths: navy barrel housing 19.5, grey top shroud 13.5 / top strap 16.5, frame 20, cylinder r 27.6, grip 18, butt 21.
# Identity: long polished grey top shroud with two long glowing slots, screws, front port + cyan LED, dark zig-zag truss strip under it,
# deep navy barrel housing with outlined inset panel, gold 7-point sheriff star, HAND OF THE LAW lettering, HK-44 PEACEKEEPER plate
# with a red/blue light, big bore with a steel crown, navy frame with grey crane (knurled) and recoil shield, large fluted grey
# cylinder with seam bands, grey hammer with gold serrated spur, rear sight blade, navy oval trigger guard, curved trigger, black
# checkered rubber grip with a silver police badge, grey/navy flared butt. FX: cyan slot/LED glow + red GlowAlt lights that flash
# alternately with the cyan (police lights), surging on every shot.
import os, random
from mathutils import Matrix, Vector
GID, ASSETS, GLB = 'hol', 'assets_leg_hol', 'hol.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 130, 0.345
C0 = (-0.19, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.0, 0.0), C0), 'hero': (rel(0.5, 0.62, 0.18), C0),
         'q_front_hi': (rel(0.52, 0.44, 0.36), C0), 'q_rear_hi': (rel(-0.54, 0.42, 0.38), C0),
         'q_front_low': (rel(0.52, -0.52, -0.22), C0), 'q_rear_right': (rel(-0.52, -0.55, 0.17), C0),
         'front': (rel(1.0, 0.0, 0.0), C0), 'rear': (rel(-1.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.0), C0), 'under': (rel(0.0, 0.001, -1.0), C0)}
GROUPS = {'upper': ['Shroud', 'Truss', 'Body', 'Frame', 'Decals'], 'lower': ['Grip', 'Guard', 'Butt', 'Trigger', 'Hammer'],
          'attach': ['Cylinder', 'Sight']}

def materials():
    base_materials()
    shiny('hol', body='#18264a', dark='#24272c', trim='#a8acb2', seed=9300, rough=0.22)
    M['navy'] = M['body']
    M['grey'] = worn('hol_grey', '#8c9096', '#7c8086', metal=1.0, rough=0.2, wear='#d4d7da', wear_rough=0.1, edge=0.7, patch=0.25, scratch=0.45, dirt=0.25, seed=9310)
    M['gold'] = worn('hol_gold', '#caa23e', '#b88f30', metal=1.0, rough=0.18, wear='#f2d886', wear_rough=0.1, edge=0.4, patch=0.15, scratch=0.25, dirt=0.15, seed=9311)
    M['silver'] = worn('hol_silv', '#9da2a9', '#8e939a', metal=1.0, rough=0.34, wear='#dfe2e5', wear_rough=0.12, edge=0.5, patch=0.15, scratch=0.3, dirt=0.35, seed=9312)
    M['gun'] = worn('hol_gun', '#5b5f66', '#4e5258', metal=1.0, rough=0.24, wear='#b9bcc0', wear_rough=0.1, edge=0.6, patch=0.2, scratch=0.4, dirt=0.3, seed=9313)
    M['wht'] = simple('hol_wht', '#e6e8ea', metal=0.3, rough=0.35)
    energy('cyan', '#30d8ff', 1.4)
    energy('red', '#ff2a2a', 1.6)
    M['decal'] = M['wht']

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def star(cx, cy, R, r, n, a0=-pi / 2):
    return [(cx + (R if i % 2 == 0 else r) * cos(a0 + pi * i / n), cy + (R if i % 2 == 0 else r) * sin(a0 + pi * i / n)) for i in range(2 * n)]
def chk(pts, it=2):
    for _ in range(it):
        out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        pts = out
    return pts
def hatch(ob, sgn, ysurf, x0, x1, y0, y1, step, w=1.0, d=0.6):
    # checkering: two passes of parallel diagonal grooves, each pass joined into one cutter (one boolean per direction)
    for dirn in (1, -1):
        cs = []
        for xa in range(int(x0 - (y1 - y0)), int(x1 + (y1 - y0)), step):
            (ax, az), (bx, bz) = P(xa, y0), P(xa + dirn * (y1 - y0), y1)
            dx, dz = bx - ax, bz - az; L = (dx * dx + dz * dz) ** 0.5; nx, nz = -dz / L * w / 2, dx / L * w / 2
            q = [(ax + nx, az + nz), (bx + nx, bz + nz), (bx - nx, bz - nz), (ax - nx, az - nz)]
            cs.append(_flat_prism('c', q, 'Y', *yy(sgn, ysurf - d, ysurf + 6)))
        cut(ob, join('c', cs))
    return ob
def rrect(x0, y0, x1, y1, r, n=4):
    c = [(x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)]
    return [(cx + r * cos(a0 + pi / 2 * i / n), cy + r * sin(a0 + pi / 2 * i / n)) for cx, cy, a0 in c for i in range(n + 1)]
def circ_px(cx, cy, r, n=16): return [(cx + r * cos(2 * pi * i / n), cy + r * sin(2 * pi * i / n)) for i in range(n)]

GLOW, ALT = [], []          # cyan (main gcol) and red (GlowAlt) FX bits

# ---------------- grey top shroud + top strap
SH_ST = [(X(10), Z(16), Z(58), 11.0, 4, 2), (X(20), Z(10), Z(58), 13.5, 5, 2), (X(596), Z(10), Z(58), 13.5, 5, 2),
         (X(600), Z(4), Z(44), 15.5, 5, 2), (X(630), Z(0), Z(42), 16.5, 6, 2), (X(860), Z(0), Z(42), 16.5, 6, 2), (X(884), Z(14), Z(42), 14.0, 5, 2)]
SH_B = [(Z(50), Z(52), 0.8)]
SHW = mkwall(SH_ST, 0.8, 0.45, SH_B)
SLOTS = [[(170, 28), (400, 28), (405, 34), (400, 40), (170, 40), (165, 34)], [(412, 28), (540, 28), (545, 34), (540, 40), (412, 40), (407, 34)]]
def build_shroud():
    s = oloft('Shroud', SH_ST, crown=0.8, sh=0.45); belt(s, *SH_B[0])
    for pts in SLOTS: pocket(s, pts, 13.5, depth=2.6, ch=2)
    parts = [mat(bevel(s, 0.4, 1), M['grey'])]
    parts.append(mat(bevel(gbox('rib', X(580), X(30), -2.4, 2.4, Z(10) - 0.3, Z(10) + 1.2), 0.3, 1), M['an']))
    port = plathe('port', [(X(4), 2.4), (X(4), 5.0), (X(12), 5.6), (X(30), 5.6), (X(30), 2.4)], 14, Z(34))
    parts.append(mat(bevel(port, 0.3, 1), M['an']))
    GLOW.append(mat(cyl('lens', (0, Z(34)), 2.6, X(14), X(5), 'X', 12), M['cyan']))
    for sgn in (1, -1):
        for pts in SLOTS:
            xs = [p[0] for p in pts]; GLOW.append(mat(gbox('gs', X(max(xs) - 6), X(min(xs) + 6), sgn * 10.6, sgn * 11.2, Z(38), Z(30)), M['cyan']))
        for c in ((55, 34), (135, 34), (690, 27), (800, 27)): parts.append(kpinw(c, sgn, SHW, 2.0, M['an']))
        GLOW.append(mat(gbox('led', X(36), X(26), sgn * (SHW(X(31), Z(48)) - 0.2), sgn * (SHW(X(31), Z(48)) + 0.5), Z(51), Z(45)), M['cyan']))
        GLOW.append(mat(gbox('led2', X(390), X(380), sgn * (SHW(X(385), Z(50)) - 0.2), sgn * (SHW(X(385), Z(50)) + 0.5), Z(53), Z(47)), M['cyan']))
        ALT.append(mat(gbox('rl', X(556), X(548), sgn * (SHW(X(552), Z(34)) - 0.2), sgn * (SHW(X(552), Z(34)) + 0.5), Z(38), Z(30)), M['red']))
        parts.append(kpw([(600, 8), (880, 8), (880, 14), (600, 14)], sgn, SHW, 1.0, M['an'], ch=1))          # top strap edge band
    # rear sight blade with a notch
    rs = tprism('rsight', cp([(834, 0), (838, -14), (872, -14), (878, 0)], 2), 6.0, top=1.5, bot=0, ends=1.5)
    cut(rs, gbox('notch', X(869), X(841), -1.6, 1.6, Z(-8), Z(-16)))
    parts.append(mat(bevel(rs, 0.3, 1), M['an']))
    return join('Shroud', parts)

def build_truss():
    t = tprism('Truss', cp([(88, 60), (598, 60), (598, 84), (88, 84)], 2), 18.0, top=0.6, bot=0.6, ends=1.5)
    for k in range(10):                                         # zig-zag webs: alternating triangle pockets
        xa = 100 + 45 * k
        tri = [(xa + 3, 64), (xa + 47, 64), (xa + 25, 80)] if k % 2 == 0 else [(xa + 3, 80), (xa + 47, 80), (xa + 25, 64)]
        pocket(t, tri, 18.0, depth=3.2, ch=1)
    pocket(t, [(560, 80), (575, 64), (590, 80)], 18.0, depth=3.2, ch=1)
    return mat(bevel(t, 0.3, 1), M['an'])

# ---------------- navy barrel housing (front body)
BD_ST = [(X(10), Z(60), Z(206), 17.0, 2, 6), (X(18), Z(58), Z(210), 19.5, 2, 7), (X(455), Z(58), Z(210), 19.5, 2, 7), (X(490), Z(58), Z(232), 19.5, 2, 7),
         (X(530), Z(58), Z(262), 20.0, 2, 7), (X(570), Z(58), Z(284), 20.0, 2, 7), (X(606), Z(58), Z(292), 20.0, 2, 7)]
BD_B = [(Z(198), Z(202), 1.0)]
BDW = mkwall(BD_ST, 0.9, 0.5, BD_B)
def build_body():
    b = oloft('Body', BD_ST, crown=0.9, sh=0.5); belt(b, *BD_B[0])
    pocket(b, [(88, 60), (598, 60), (598, 84), (88, 84)], 19.5, depth=2.6, ch=1)       # truss channel
    cut(b, cyl('bore', (0, 0), 7.4, X(60), X(0), 'X', 16))
    parts = [mat(bevel(b, 0.5, 1), M['navy'])]
    crown_ = plathe('crown', [(X(4), 7.4), (X(4), 10.6), (X(8), 11.4), (X(22), 11.4), (X(22), 7.4)], 18, 0.0)
    parts.append(mat(bevel(crown_, 0.3, 1), M['grey']))
    parts.append(mat(cyl('rifl', (0, 0), 7.5, X(40), X(20), 'X', 16), M['an']))
    for sgn in (1, -1):
        parts.append(kpw(rrect(95, 92, 410, 204, 16), sgn, BDW, 0.8, M['navy'], ch=0, rim=1.6, depth=0.5))    # outlined inset panel
        parts.append(kpw([(30, 140), (70, 140), (70, 146), (30, 146)], sgn, BDW, 0.6, M['an'], ch=1))
        parts.append(kpw(rrect(452, 136, 502, 204, 8), sgn, BDW, 0.6, M['navy'], ch=0, rim=1.2, depth=0.4))
        parts.append(kpw(rrect(508, 92, 596, 206, 10), sgn, BDW, 1.3, M['navy'], ch=0))           # HK-44 plate
        # gold 7-point sheriff star: star plate, raised disc, 5-point inner star, ball tips
        parts.append(kpw(star(322, 128, 34, 19, 7), sgn, BDW, 1.4, M['gold'], ch=0, bev=0.3))
        parts.append(kpw(circ_px(322, 128, 15, 20), sgn, BDW, 0.7, M['gold'], sink=-1.0, ch=0, bev=0.2))
        parts.append(kpw(circ_px(322, 128, 12, 20), sgn, BDW, 0.4, M['an'], sink=-1.5, ch=0, bev=0.1))
        parts.append(kpw(star(322, 128, 10.5, 4.2, 5), sgn, BDW, 0.6, M['gold'], sink=-1.8, ch=0, bev=0.1))
        for i in range(7):
            a = -pi / 2 + 2 * pi * i / 7
            parts.append(kpinw((322 + 36 * cos(a), 128 + 36 * sin(a)), sgn, BDW, 1.3, M['gold'], h=1.6))
        for c in ((470, 110), (470, 186)): parts.append(kpinw(c, sgn, BDW, 1.6, M['an']))
        # red/blue light on the HK-44 plate
        y0 = BDW(X(572), Z(108)) + 1.0
        GLOW.append(mat(gbox('fb', X(584), X(562), sgn * y0, sgn * (y0 + 0.6), Z(106), Z(100)), M['cyan']))
        ALT.append(mat(gbox('fr', X(584), X(562), sgn * y0, sgn * (y0 + 0.6), Z(114), Z(108)), M['red']))
    return join('Body', parts)

# ---------------- frame (navy) around the cylinder, grip frame
FRAME = [(596, 40), (884, 38), (905, 75), (945, 118), (992, 132), (1003, 150), (955, 198), (905, 222), (872, 242), (705, 242), (700, 296), (600, 292)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 8), 20.0, top=4, bot=4, ends=5); belt(f, Z(226), Z(230), 1.0)
    through(f, [(640, 44), (857, 44), (857, 202), (640, 202)], ch=6)
    parts = [mat(bevel(f, 0.5, 1), M['navy'])]
    for sgn in (1, -1):
        cr = kplate([(599, 100), (640, 100), (640, 204), (602, 206)], sgn, 20.0, 1.8, M['grey'], ch=3)       # crane
        for x in range(606, 636, 6): kgroove(cr, [(x, 112), (x, 194)], sgn, 21.8, w=1.4, d=0.9)
        parts.append(cr)
        parts.append(kplate([(857, 46), (900, 62), (906, 200), (857, 202)], sgn, 20.0, 2.0, M['grey'], ch=3))   # recoil shield
        parts.append(kplate([(640, 206), (857, 206), (857, 214), (640, 214)], sgn, 20.0, 1.2, M['an'], ch=1))
        for c in ((620, 220), (848, 228), (880, 120)): parts.append(kpin(c, sgn, 20.0, 1.8, M['an']))
        hp = kplate(circ_px(922, 122, 12, 16), sgn, 20.0, 1.6, M['grey'], ch=0, bev=0.4)            # hammer pivot boss
        kgroove(hp, [(912, 122), (932, 122)], sgn, 21.6, w=1.2, d=0.6); parts.append(hp)
        GLOW.append(mat(gbox('rled', X(922), X(912), sgn * 20.0, sgn * 20.7, Z(98), Z(90)), M['cyan']))
        for (x, y) in ((640, 66), (948, 156), (858, 222)):
            ALT.append(mat(gbox('rl', X(x + 4), X(x - 4), sgn * 20.0, sgn * 20.7, Z(y + 3), Z(y - 3)), M['red']))
        lat = kplate([(866, 168), (896, 168), (900, 173), (896, 178), (866, 178), (862, 173)], sgn, 21.8, 2.2, M['grey'], ch=1, bev=0.4)   # cylinder latch
        parts.append(lat)
    return join('Frame', parts)

# ---------------- cylinder
def build_cylinder():
    zc = Z(122)
    c = plathe('Cylinder', [(X(645), 0), (X(645), 22), (X(651), 27.6), (X(847), 27.6), (X(853), 24), (X(853), 0)], 30, zc)
    for k in range(6):                                         # flutes between lands; a land faces the viewer like the ref
        a = 2 * pi * k / 6 + pi / 6
        cut(c, cyl('flute', (32 * cos(a), zc + 32 * sin(a)), 7.0, X(838), X(672), 'X', 10))
    for k in range(6):
        a = 2 * pi * k / 6
        cut(c, cyl('ch', (14 * cos(a), zc + 14 * sin(a)), 4.8, X(660), X(640), 'X', 12))
    parts = [mat(bevel(c, 0.3, 1), M['gun'])]
    parts.append(mat(bevel(plathe('fr', [(X(628), 0), (X(628), 17), (X(645), 20.5), (X(645), 0)], 24, zc), 0.3, 1), M['grey']))
    for x in (655, 838):                                                       # bright seam bands at both ends
        parts.append(mat(plathe('band', [(X(x), 0), (X(x), 27.9), (X(x + 3), 27.9), (X(x + 3), 0)], 30, zc), M['silver']))
    for k in range(6):                                                         # stop notches: 2 per land, front + rear
        for da in (-0.38, 0.38):
            a = 2 * pi * k / 6 + da
            for x0 in (690, 815):
                n = mat(bevel(gbox('stop', X(x0 + 12), X(x0), -2.0, 2.0, -1.4, 1.0), 0.2, 1), M['an'])
                n.rotation_euler = (a - pi / 2, 0, 0); n.location = (0, 27.0 * cos(a), zc + 27.0 * sin(a)); parts.append(n)
    parts.append(mat(cyl('axle', (0, zc), 4.0, X(866), X(622), 'X', 10), M['an']))
    return join('Cylinder', parts)

# ---------------- guard, trigger, hammer
GUARD = chk([(700, 226), (770, 218), (852, 222), (878, 258), (870, 302), (830, 332), (760, 334), (712, 314), (698, 280)], 2)
def build_guard():
    g = tprism('Guard', PP(GUARD), 6.5, top=2, bot=2.5, ends=2)
    through(g, chk([(722, 246), (800, 240), (850, 260), (844, 294), (805, 318), (760, 316), (726, 290)], 2), ch=0.3)
    return mat(bevel(g, 0.4, 1), M['navy'])

def build_hammer():
    # big angular grey hammer: body rises from the pivot, spur sweeps back and up; serrations + a cyan glow block at its base
    h = tprism('Hammer', cp([(884, 70), (880, 40), (886, 20), (900, 10), (920, 12), (936, 28), (950, 38), (976, 40), (994, 48), (990, 60),
                             (966, 60), (950, 64), (950, 88), (938, 104), (918, 110), (898, 100)], 2), 5.0, top=1.5, bot=1, ends=1.5)
    for sgn in (1, -1):
        for x in (958, 967, 976, 985): kgroove(h, [(x, 36), (x - 4, 64)], sgn, 5.0, w=1.1, d=0.7)
        kgroove(h, [(890, 30), (928, 26)], sgn, 5.0, w=1.0, d=0.5)
    GLOW.append(mat(bevel(tprism('hg', cp([(942, 80), (968, 74), (980, 92), (970, 110), (946, 112)], 2), 7.0, top=1.5, bot=1, ends=1.5), 0.3, 1), M['cyan']))
    return mat(bevel(h, 0.3, 1), M['grey'])

# ---------------- grip + butt
GRIP = chk([(884, 206), (922, 172), (958, 148), (988, 135), (1006, 134), (1026, 150), (1044, 186), (1060, 245), (1078, 300), (1092, 360),
            (1104, 425), (1106, 468), (1030, 474), (955, 472), (942, 440), (930, 395), (918, 340), (906, 292), (894, 258), (882, 232)], 2)
PANEL = chk([(924, 226), (962, 190), (996, 166), (1018, 172), (1036, 206), (1052, 262), (1070, 330), (1082, 390), (1088, 430), (1040, 436),
             (972, 436), (960, 400), (948, 352), (936, 300)], 2)
def build_grip():
    g = tprism('Grip', PP(GRIP), 18.0, top=6, bot=6, ends=8)
    parts = [mat(bevel(g, 0.5, 1), M['rub'])]
    for sgn in (1, -1):
        pn = kplate(PANEL, sgn, 18.0, 1.4, M['rub'], ch=0, bev=0.6)
        hatch(pn, sgn, 19.4, 925, 1090, 160, 440, 11, w=1.0, d=0.6)          # fine diamond checkering
        parts.append(pn)
        # silver police badge: shield, ring, star, ribbon bar
        sh = [(952, 284), (968, 276), (985, 268), (1002, 276), (1018, 284), (1021, 312), (1013, 338), (985, 364), (957, 338), (949, 312)]
        parts.append(kplate(sh, sgn, 19.0, 1.8, M['silver'], ch=2, bev=0.4))
        rg = kplate(circ_px(985, 316, 18, 20), sgn, 20.8, 0.6, M['silver'], ch=0, bev=0.15)
        cut(rg, _flat_prism('c', PP(circ_px(985, 316, 14, 20)), 'Y', *yy(sgn, 21.0, 23))); parts.append(rg)
        parts.append(kplate(circ_px(985, 316, 14, 20), sgn, 20.8, 0.2, M['an'], ch=0, bev=0.05))
        parts.append(kplate(star(985, 316, 11, 4.6, 5), sgn, 21.4, 0.5, M['silver'], ch=0, bev=0.1))
        parts.append(kplate([(962, 290), (1008, 290), (1008, 298), (962, 298)], sgn, 20.8, 0.6, M['silver'], ch=0, bev=0.15))
        parts.append(kpin((975, 205), sgn, 18.0, 2.2, M['an']))
    return join('Grip', parts)

def build_butt():
    b = tprism('Butt', cp([(938, 432), (1100, 425), (1112, 468), (1108, 505), (948, 505), (938, 470)], 6), 21.0, top=3, bot=5, ends=5)
    parts = [mat(bevel(b, 0.5, 1), M['grey'])]
    for sgn in (1, -1):
        parts.append(kplate([(955, 442), (1094, 437), (1100, 462), (958, 468)], sgn, 21.0, 1.0, M['navy'], ch=3))
        parts.append(kpin((1078, 480), sgn, 21.0, 2.0, M['an']))
    return join('Butt', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Truss'] = build_truss(); O['Body'] = build_body(); O['Frame'] = build_frame(); log('front')
    O['Cylinder'] = build_cylinder(); O['Guard'] = build_guard(); O['Hammer'] = build_hammer(); O['Grip'] = build_grip(); O['Butt'] = build_butt()
    O['Trigger'] = mat(bevel(tprism('Trigger', cp([(812, 240), (828, 240), (837, 270), (833, 305), (822, 322), (813, 318), (822, 290), (818, 262)], 2), 3.0, top=1, bot=1, ends=1), 0.3, 1), M['grey'])
    O['GlowLed'] = join('GlowLed', GLOW)
    O['GlowAltRed'] = join('GlowAltRed', ALT)
    d = []
    for sgn in (1, -1):
        d.append(textw('HAND OF THE LAW', 62, 314, Z(184), sgn, BDW))
        d.append(textw('HK-44', 18, 548, Z(160), sgn, lambda x, z: BDW(x, z) + 0.8))
        d.append(textw('PEACEKEEPER', 21, 548, Z(176), sgn, lambda x, z: BDW(x, z) + 0.8))
    for o in d: mat(o, M['wht'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'HandOfTheLaw', dict(Decals='Body', Truss='Shroud', Body='Frame', Shroud='Frame', Guard='Frame', Grip='Frame', Butt='Grip',
                                          GlowLed='Frame', GlowAltRed='Frame'),
                  {'Trigger': P3(818, 242), 'Hammer': P3(922, 96), 'Cylinder': P3(749, 122)})

run(build_all, 'hol')
