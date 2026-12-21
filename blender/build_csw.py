# CANT STOP WINNING ("Gambling Addict") - Mythic slot-machine hand cannon.
# Refs: "Cant Stop Winning Ref.jpg" (tech sheet: left side view U 45-715, top, right side, front/back) and "Cant Stop Winning.jpg" (3/4).
# Traced on refs/myth/csw_gridA/B (2x). 335 mm long -> 0.5 mm/px. Bore + cylinder axis V 268.
# WIDTH (user rule, never flat): barrel block 54 mm, top strap 50 mm, cylinder 50 mm, grip 48 mm - wider than a real revolver
# on purpose (first-person readability, see research), front view proportions kept.
# Moving parts: SpinReel (slot reels spin on fire), RecoilHammer, Trigger, Mag (ejector star + axle, reload).
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'csw', 'assets_leg_csw', 'csw.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 45, 268, 0.5
C0 = (-0.17, 0, -0.045)
def rel(dx, dy, dz): return (C0[0] + dx * 0.8, C0[1] + dy * 0.8, C0[2] + dz * 0.8)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'RecoilHammer', 'Optic'], 'lower': ['Reel1', 'Reel2', 'Reel3', 'Mag', 'Trigger', 'Crane'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 268

def materials():
    base_materials()
    M['gold'] = wornH('csw_gold', '#b8923a', '#94742c', metal=1.0, rough=0.28, wear='#f0d488', edge=0.45, scratch=0.35, dirt=0.15, seed=22101)
    M['red'] = wornH('csw_red', '#6e1220', '#520c18', metal=0.7, rough=0.32, wear='#b03848', edge=0.35, scratch=0.2, dirt=0.15, seed=22102)
    M['st'] = wornH('csw_st', '#a8acb2', '#8a8e94', metal=1.0, rough=0.24, wear='#e0e4e8', edge=0.4, scratch=0.35, dirt=0.15, seed=22103)
    M['dk'] = wornH('csw_dk', '#1c1c20', '#141418', metal=0.8, rough=0.4, wear='#505058', edge=0.3, dirt=0.2, seed=22104)
    M['wood'] = wornH('csw_wood', '#4e2416', '#3a1a10', metal=0.0, rough=0.42, wear='#7a4430', edge=0.3, dirt=0.25, seed=22105)
    M['lea'] = wornH('csw_lea', '#2a1c16', '#1e140f', metal=0.0, rough=0.7, wear='#4a3428', edge=0.2, dirt=0.3, seed=22106)
    M['grn'] = wornH('csw_grn', '#1a6a2c', '#125020', metal=0.3, rough=0.3, wear='#40a050', edge=0.1, seed=22107)
    M['blu'] = wornH('csw_blu', '#1c3aa8', '#142a80', metal=0.3, rough=0.3, wear='#5070d0', edge=0.1, seed=22108)
    M['rde'] = wornH('csw_rde', '#c41a1a', '#901010', metal=0.3, rough=0.3, wear='#f05050', edge=0.1, seed=22109)
    energy('g7', '#ff9a18', 3.2); energy('gch', '#ff2a30', 3.2); energy('gdi', '#30b0ff', 3.2); energy('gbar', '#ffd040', 3.2)
    energy('rdot', '#ff2020', 4.0); energy('bulb', '#fff0b8', 3.0)
    M['ivo'] = wornH('csw_ivo', '#ece2c8', '#d8ccae', metal=0.1, rough=0.35, wear='#fff8e8', edge=0.1, dirt=0.15, seed=22110)

def J(name, parts): return join(name, [o for o in parts if o is not None])
def PL(pts, sgn, d, m, t=1.2, ch=0.5): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.5, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.6, m=None, n=8): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', n), 0.25, 1), m or M['st'])
def arc(cx, cy, r, a0, a1, n=14): return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.25):
    """own engraved lettering: Blender text -> mesh on the side wall"""
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)

# ------------------------------------------------------------------ crimson barrel block with deco panel, gold top strap, muzzle
def WD(x): return 18.0 + (x - 60) / 140 * 5 if x < 200 else 23.0 + (x - 200) / 110 * 4 if x < 310 else 27.0
def build_barrels():
    p = []
    st = (ostep(44, 49, 244, 318, 17.0, 10, 10, 26.0, 238, 324) + ostep(49, 310, 238, 324, 26.0, 12, 5, 27.0, 237, 325)
          + ostep(310, 386, 237, 325, 27.0, 12, 6, 24.0, 237, 368))
    b = oloft('Barrels', st, crown=0.8, sh=0.5)
    p.append(mat(b, M['red']))
    p.append(mat(bevel(plathe('mz', [(X(44), 6.5), (X(44), 11.5), (X(46), 12.5), (X(56), 12.5), (X(56), 6.5)], 24, Z(BZ)), 0.4, 1), M['st']))   # muzzle crown
    p.append(mat(plathe('bo', [(X(43), 0), (X(43), 6.6), (X(60), 6.6), (X(60), 0)], 20, Z(BZ)), M['dk']))
    for sgn in (1, -1):
        # grey sawtooth strip under the strap
        p.append(PL(rrect(58, 228, 384, 238, 1.5), sgn, 26.4, M['st'], 1.2, 0.5))
        for k in range(13):
            x = 66 + k * 24
            p.append(PL([(x, 236), (x + 8, 230), (x + 16, 236)], sgn, 27.4, M['dk'], 0.4, 0.15))
        # deco panel: gold border, art-deco lattice box, card suits, roulette fan, heart
        p.append(PL(rrect(50, 256, 314, 321, 3), sgn, 27.2, M['red'], 0.6, 0.2))
        for pts in (rrect(50, 256, 314, 321, 3) + [(50 + 3, 256)], rrect(54, 260, 94, 317, 2) + [(56, 260)], rrect(98, 260, 310, 317, 3) + [(101, 260)]):
            p.append(wire(pts, sgn * 27.9, M['gold'], 0.7))
        for (a, b) in (((56, 262), (92, 315)), ((92, 262), (56, 315)), ((74, 262), (92, 288)), ((56, 288), (74, 315)), ((74, 262), (56, 288)), ((92, 288), (74, 315))):
            p.append(wire([a, b], sgn * 27.9, M['gold'], 0.45))
        for r_ in (16, 26, 36, 46):                                                   # roulette fan
            p.append(wire(arc(206, 316, r_, 4, 176), sgn * 27.9, M['gold'], 0.45))
        for k in range(13):
            a = math.radians(8 + k * 13.6)
            p.append(wire([(206 + 16 * math.cos(a), 316 - 16 * math.sin(a)), (206 + 46 * math.cos(a), 316 - 46 * math.sin(a))], sgn * 27.9, M['gold'], 0.35))
        for k in range(12):                                                         # red / black pockets on the fan
            a0 = 8 + k * 13.6
            pk = arc(206, 316, 46, a0 + 1.5, a0 + 12, 3) + arc(206, 316, 36, a0 + 12, a0 + 1.5, 3)[::1][::-1][::-1]
            pk = arc(206, 316, 46, a0 + 1.5, a0 + 12, 3) + list(reversed(arc(206, 316, 36, a0 + 1.5, a0 + 12, 3)))
            p.append(PL(pk, sgn, 27.6, M['rde'] if k % 2 else M['dk'], 0.3, 0.1))
        for (cx, side) in ((124, -1), (262, 1)):                                    # scroll curls
            p.append(wire(arc(cx, 290, 14, 0, 300, 16), sgn * 27.9, M['gold'], 0.45))
        # suits: club (green), spade (blue), diamond (red), heart (gold outline)
        for (x, y) in ((116, 282), (124, 282), (120, 275)): p.append(mat(bevel(cyl('cb', P(x, y), 4.2, *yy(sgn, 27.0, 28.4), 'Y', 12), 0.2, 1), M['grn']))
        p.append(PL([(119, 284), (121, 284), (123, 294), (117, 294)], sgn, 27.6, M['grn'], 0.7, 0.2))
        p.append(PL([(196, 268), (204, 282), (200, 288), (196, 284), (192, 288), (188, 282)], sgn, 27.7, M['blu'], 0.8, 0.2))
        p.append(PL([(195, 286), (197, 286), (199, 294), (193, 294)], sgn, 27.7, M['blu'], 0.7, 0.2))
        p.append(PL([(222, 264), (230, 278), (222, 292), (214, 278)], sgn, 27.7, M['rde'], 0.8, 0.2))
        p.append(wire([(286 - 0.75 * 16 * math.sin(t) ** 3, 286 - 0.75 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [k * 2 * math.pi / 32 for k in range(33)]], sgn * 27.9, M['gold'], 0.55))   # heart
        p.append(text_plate('GAMBLING ADDICT', 220, 247, 11, sgn, 27.0, M['gold'], 0.5))
        for (x, y) in ((340, 300), (362, 290)): p.append(PL(rrect(x - 8, y - 6, x + 8, y + 6, 2), sgn, 27.0 - (x - 310) / 76 * 3 - 0.4, M['red'], 0.8, 0.3))
    return J('Barrels', p)

# ------------------------------------------------------------------ gold frame: top strap with slots, cylinder window, rear frame, guard
def build_frame():
    p = []
    st = ostep(48, 200, 199, 238, 14.0, 9, 3, 19.0, 197, 238) + ostep(200, 470, 197, 238, 19.0, 9, 3, 25.0, 197, 238) + ostep(470, 500, 197, 238, 25.0, 8, 3, 25.0, 186, 236) + ostep(500, 594, 186, 236, 25.0, 8, 3, 23.0, 190, 226)
    f = oloft('Frame', st, crown=0.8, sh=0.5)
    for a, b in ((140, 310), (316, 392)): through(f, rrect(a, 206, b, 213, 3), ch=0.8, hw=60)   # long side slots
    p.append(mat(f, M['gold']))
    # cylinder window surround + rear frame + lower frame round the trigger guard
    fr = cprism('fr', cp([(462, 214), (590, 214), (606, 230), (628, 254), (652, 272), (640, 300), (606, 334), (594, 342), (470, 342), (462, 330)], 4), 29.0, 8.0)
    through(fr, [(472, 217), (578, 217), (578, 321), (472, 321)], ch=1.0, hw=60)
    p.append(mat(bevel(fr, 0.4, 1), M['gold']))
    p.append(mat(tube_path('tg', [Vector((X(x), 0, Z(py))) for x, py in ((490, 340), (492, 372), (514, 400), (560, 406), (586, 392), (596, 362), (598, 338))], 4.0, M['gold'], 10), M['gold']))
    for sgn in (1, -1):
        p.append(PL([(468, 322), (582, 322), (582, 334), (472, 336)], sgn, 29.4, M['red'], 0.8, 0.3))
        for k in range(10): p.append(mat(bevel(cyl('bl', P(477 + k * 11, 328), 2.0, *yy(sgn, 29.6, 31.6), 'Y', 10), 0.4, 1), M['bulb']))
        p.append(mat(tube_path('pay', [Vector((X(472.5), sgn * (RR + 2.4), Z(BZ))), Vector((X(577.5), sgn * (RR + 2.4), Z(BZ)))], 0.7, M['rde'], 6), M['rde']))
        for (x, y) in ((96, 216), (168, 216)): hw_ = 14.0 + (x - 48) / 152 * 5; p.append(scr(x, y, sgn, hw_ - 3, hw_ + 1.4, 2.6, M['st'], 10))
        for (x, y) in ((586, 236), (632, 272)): p.append(scr(x, y, sgn, 26.0, 30.6, 2.6, M['st'], 10))
        p.append(scr(484, 204, sgn, 22.0, 26.6, 3.4, M['st'], 12))
    return J('Frame', p)

def build_crane():
    """silver cylinder crane / yoke + release, forward of the cylinder"""
    p = []
    c = cprism('Crane', cp([(380, 240), (452, 232), (470, 240), (470, 322), (460, 330), (460, 372), (392, 372), (384, 340)], 4), 23.0, 7.0)
    p.append(mat(bevel(c, 0.4, 1), M['st']))
    for sgn in (1, -1):
        p.append(PL([(392, 246), (440, 242), (450, 262), (450, 300), (400, 300)], sgn, 23.4, M['st'], 0.8, 0.4))
        p.append(PL(rrect(398, 338, 448, 364, 3), sgn, 23.4, M['dk'], 0.7, 0.3))
        p.append(PL(rrect(402, 342, 444, 360, 2), sgn, 23.8, M['st'], 0.6, 0.2))
        p.append(scr(400, 318, sgn, 22.0, 24.8, 2.4, M['st'], 10))
        p.append(PL(rrect(452, 256, 468, 280, 2), sgn, 23.0, M['st'], 1.2, 0.4))         # release latch
    return J('Crane', p)

# ------------------------------------------------------------------ slot-machine reels: 3 independent drums (spun one by one on reload)
# Each reel strip holds 10 symbols every 36 deg (5 per side), so any stop that is a multiple of 36 deg lands a symbol on the payline.
# Strip order is mirrored in fp.js (CSW_STRIP) so the game knows which symbol is on the payline: index k sits at angle k*36 deg
# (0 = payline on the +Y side, 180 = payline on the -Y side).
STRIP = [['7', 'ch', 'di', 'bar', 'ch', '7', 'bar', 'di', 'ch', 'bar'],
         ['ch', '7', 'bar', 'di', '7', 'ch', 'di', 'bar', '7', 'ch'],
         ['di', 'bar', '7', 'ch', 'bar', 'di', 'ch', '7', 'bar', '7']]
REELS = [(474.5, 507.0), (508.5, 541.5), (543.0, 577.5)]; RR = 24.0
def rotX(o, a):
    o.data.transform(Matrix.Translation((0, 0, Z(BZ))) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, -Z(BZ))))
    return o
def symbol(kind, ux, sgn):
    """symbol facing the +/-Y payline, mirrored on -Y so it reads correctly from that side"""
    c = BZ; d = sgn * (RR + 0.25)
    def q(pts): return [(ux + dx * sgn, c + dy) for dx, dy in pts]
    o = []
    if kind == '7':
        o.append(mat(cprism('s7', cp(q([(-6, -7), (6, -7), (6, -4.5), (1, 7), (-3.5, 7), (1.6, -3.8), (-6, -3.8)]), 0.4), 0.55, 0.15, d), M['g7']))
        o.append(mat(cprism('s7b', cp(q([(-7, -8.2), (7, -8.2), (7, -7.4), (-7, -7.4)]), 0.1), 0.45, 0.1, d), M['rde']))
    elif kind == 'ch':
        for (dx, dy) in ((-3.6, 3.6), (3.4, 4.6)):
            cc = q([(dx, dy)])[0]; o.append(mat(cyl('sch', P(*cc), 2.7, *yy(sgn, RR - 0.4, RR + 0.8), 'Y', 12), M['gch']))
        o.append(mat(cprism('sst', cp(q([(-4, 1.5), (-3, 1.5), (2, -7), (5, -7), (5, -5.5), (3, -5.5), (4, 2.5), (3, 2.5), (2.4, -5.2)]), 0.2), 0.45, 0.1, d), M['grn']))
    elif kind == 'di':
        o.append(mat(cprism('sdi', cp(q([(0, -7.5), (7, -1.5), (0, 7.5), (-7, -1.5)]), 0.3), 0.55, 0.15, d), M['gdi']))
        o.append(mat(cprism('sdl', cp(q([(-7, -1.5), (7, -1.5), (6.2, -0.6), (-6.2, -0.6)]), 0.1), 0.65, 0.1, d), M['st']))
    else:
        o.append(mat(cprism('sba', cp(q([(-6.5, -3.5), (6.5, -3.5), (8.5, 4.5), (-8.5, 4.5)]), 0.4), 0.55, 0.15, d), M['gbar']))
        o.append(mat(cprism('sbl', cp(q([(-4.5, -0.6), (4.5, -0.6), (4.5, 0.6), (-4.5, 0.6)]), 0.1), 0.65, 0.1, d), M['dk']))
    return o

def build_reel(i):
    x0, x1 = REELS[i]; ux = (x0 + x1) / 2
    p = [mat(bevel(plathe('Reel%d' % (i + 1), [(X(x0), 6.0), (X(x0), RR - 1.2), (X(x0) - 1.0, RR), (X(x1) + 1.0, RR), (X(x1), RR - 1.2), (X(x1), 6.0)], 40, Z(BZ)), 0.3, 1), M['ivo'])]
    for k, kind in enumerate(STRIP[i]):
        a = math.radians(k * 36)
        for o in symbol(kind, ux, 1): p.append(rotX(o, a))          # one-way strip: upright when it reaches the left-side payline
        b = gbox('sep', X(x1) + 0.4, X(x0) - 0.4, -0.5, 0.5, Z(BZ) + RR - 0.4, Z(BZ) + RR + 0.35)      # thin line between symbol cells
        p.append(mat(rotX(b, a + math.radians(18) - math.pi / 2), M['dk']))
    for x in (x0 + 1.2, x1 - 1.2):                                                    # chrome rims
        p.append(mat(bevel(plathe('rim', [(X(x + 0.8), 6.0), (X(x + 0.8), RR + 0.8), (X(x - 0.8), RR + 0.8), (X(x - 0.8), 6.0)], 40, Z(BZ)), 0.2, 1), M['st']))
    if i == 0:                                                                        # ratchet gear on the front face
        p.append(mat(bevel(plathe('gr', [(X(472.5), 4.0), (X(472.5), 20.0), (X(466), 20.0), (X(466), 4.0)], 30, Z(BZ)), 0.3, 1), M['gold']))
        for k in range(18):
            t = gbox('gt', X(472.5), X(466), -1.6, 1.6, Z(BZ) + 19.0, Z(BZ) + 23.0)
            p.append(mat(rotX(t, k * 2 * math.pi / 18), M['gold']))
    return join('Reel%d' % (i + 1), p)

def build_mag():
    p = [mat(bevel(plathe('Mag', [(X(463), 0), (X(463), 6.0), (X(458), 6.0), (X(458), 0)], 16, Z(BZ)), 0.3, 1), M['st'])]
    p.append(mat(plathe('ax', [(X(580), 0), (X(580), 6.5), (X(458), 6.5), (X(458), 0)], 16, Z(BZ)), M['st']))
    for x in (507.75, 542.25): p.append(mat(bevel(plathe('dv', [(X(x + 0.6), 0), (X(x + 0.6), RR + 2.0), (X(x - 0.6), RR + 2.0), (X(x - 0.6), 0)], 40, Z(BZ)), 0.2, 1), M['st']))
    return J('Mag', p)

# ------------------------------------------------------------------ hammer, sights, trigger
def build_hammer():
    p = [mat(bevel(cprism('RecoilHammer', cp([(590, 218), (604, 206), (618, 204), (628, 210), (616, 220), (610, 250), (594, 252)], 1.5), 5.0, 1.6), 0.3, 1), M['st'])]
    for k in range(4): p.append(mat(bevel(cprism('hk', cp(rrect(606 + k * 4, 203, 608 + k * 4, 207, 0.4), 0.2), 5.2, 0.3), 0.1, 1), M['dk']))
    return J('RecoilHammer', p)

def build_optic():
    p = []
    p.append(mat(bevel(cprism('Optic', cp([(58, 197), (60, 184), (80, 182), (84, 197)], 1), 4.5, 1.2), 0.3, 1), M['st']))   # front sight blade
    for k in range(4): p.append(mat(bevel(cprism('fs', cp(rrect(62 + k * 5, 184, 64 + k * 5, 194, 0.4), 0.2), 4.7, 0.3), 0.1, 1), M['dk']))
    p.append(mat(bevel(cyl('dot', P(74, 190), 1.4, *yy(1, 4.4, 5.2), 'Y', 8), 0.1, 1), M['st']))
    rs = cprism('rs', cp([(556, 187), (558, 178), (594, 178), (594, 188)], 1), 9.0, 1.5)        # rear sight / red-dot housing
    through(rs, rrect(568, 180, 582, 186, 1), ch=0.3, hw=30)
    p.append(mat(bevel(rs, 0.3, 1), M['st']))
    p.append(mat(bevel(cyl('rd', P(575, 183), 1.6, -1.5, 1.5, 'Y', 10), 0.1, 1), M['rdot']))
    return J('Optic', p)

TRG = [(552, 340), (560, 340), (566, 356), (564, 378), (556, 392), (552, 390), (556, 372), (554, 352)]

# ------------------------------------------------------------------ walnut grip with leather inlay, poker-chip medallion, gold butt cap
def build_grip():
    p = []
    g = [(600, 300), (604, 335), (608, 395), (620, 470), (626, 488), (712, 484), (714, 446), (704, 370), (686, 302), (660, 272), (638, 268), (620, 282)]
    p.append(mat(bevel(cprism('Grip', cp(g, 6), 20.0, 8.0), 0.5, 1), M['wood']))
    p.append(mat(bevel(cprism('bc', cp([(618, 482), (712, 476), (720, 492), (714, 530), (626, 534), (616, 510)], 4), 25.0, 6.0), 0.4, 1), M['gold']))
    for sgn in (1, -1):
        p.append(PL([(612, 330), (628, 322), (640, 360), (644, 420), (640, 472), (628, 476), (618, 420)], sgn, 19.6, M['lea'], 1.0, 0.4))   # leather inlay
        for k in range(10): p.append(wire([(618 + k * 0.6, 336 + k * 14), (636, 332 + k * 14)], sgn * 20.6, M['dk'], 0.35, 4))
        # 100 poker chip
        p.append(mat(bevel(cyl('chp', P(664, 416), 13.5, *yy(sgn, 18.0, 22.4), 'Y', 32), 0.5, 1), M['gold']))
        p.append(mat(bevel(cyl('ch2', P(664, 416), 9.0, *yy(sgn, 22.0, 23.0), 'Y', 32), 0.3, 1), M['gold']))
        for k in range(8):
            a = k * math.pi / 4
            p.append(PL(rrect(664 + 11 * math.cos(a) - 1.4, 416 - 11 * math.sin(a) - 1.4, 664 + 11 * math.cos(a) + 1.4, 416 - 11 * math.sin(a) + 1.4, 0.4), sgn, 22.6, M['dk'], 0.3, 0.1))
        p.append(text_plate('100', 664, 416, 9, sgn, 23.4, M['dk'], 0.4))
        p.append(PL([(630, 488), (704, 484), (708, 502), (632, 506)], sgn, 25.2, M['red'], 0.6, 0.2))     # red inset in the butt cap
        p.append(scr(708, 512, sgn, 24.0, 26.6, 2.0, M['st'], 8))
    return J('Grip', p)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Frame'] = build_frame(); O['Crane'] = build_crane(); O['Reel1'] = build_reel(0); O['Reel2'] = build_reel(1); O['Reel3'] = build_reel(2)
    O['Mag'] = build_mag(); O['RecoilHammer'] = build_hammer(); O['Optic'] = build_optic(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['st'])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(554, 342), 'Mag': P3(526, BZ), 'Reel1': P3(491, BZ), 'Reel2': P3(525, BZ), 'Reel3': P3(560, BZ), 'RecoilHammer': P3(602, 250)})

run(build_all, 'csw')
