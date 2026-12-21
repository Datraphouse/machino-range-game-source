# BEARCAT BLOWER - iridescent teal panther-head grenade launcher: snarling armoured cat head around a gold chevron grille muzzle,
# winged cheek guards, flip-up ladder sight, gold-slat vented body, carbon rails, long vertical foregrip, skeleton stock (Legendary Grade).
# Ref: Legendary Grade/Bearcat Blower.jpg (single front-3/4 image, strong perspective) - profile re-drawn as an orthographic side in grid px
# from crop 20,0,1100,890 shear 0.22 scale 0.8 (rear de-foreshortened by eye). Muzzle px 0, bore py 370, 0.92 mm/px (~790 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'bcb', 'assets_leg_bcb', 'bcb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 370, 0.92
C0 = (-0.4, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.35, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.95, 0.75), C0), 'q_rear_hi': (rel(-1.1, 0.95, 0.75), C0),
         'q_front_low': (rel(1.1, -1.0, -0.4), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.35), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Head', 'Wings', 'Sight', 'Decals'], 'lower': ['Body', 'Grip', 'Trigger', 'Stock'], 'attach': ['Foregrip', 'Grille']}

def materials():
    base_materials()
    shiny('bcb', body='#1a7a6a', dark='#1e2224', trim='#c8a860', seed=9860, rough=0.2)
    M['teal'] = worn('bcb_teal', '#1a9a88', '#6a58a8', metal=1.0, rough=0.16, wear='#90f0e0', wear_rough=0.1, edge=0.5, patch=0.35, scratch=0.25, dirt=0.15, seed=9861)
    M['gold'] = worn('bcb_gold', '#c8a860', '#b89850', metal=1.0, rough=0.2, wear='#f8e0a8', wear_rough=0.1, edge=0.5, patch=0.2, scratch=0.3, dirt=0.2, seed=9862)
    M['carbon'] = worn('bcb_carbon', '#202224', '#2c2e30', metal=0.4, rough=0.3, wear='#6a6c70', wear_rough=0.3, edge=0.4, patch=0.4, scratch=0.2, dirt=0.2, seed=9863)
    M['steel'] = worn('bcb_steel', '#a0a4a8', '#9094a0', metal=1.0, rough=0.2, wear='#e0e4e8', wear_rough=0.1, edge=0.5, patch=0.2, scratch=0.3, dirt=0.2, seed=9864)
    M['ivory'] = worn('bcb_ivory', '#d8d4c4', '#c8c4b4', metal=0.6, rough=0.25, wear='#f0ece0', wear_rough=0.15, edge=0.4, scratch=0.2, dirt=0.3, seed=9865)
    M['wht'] = worn('bcb_wht', '#eef0f0', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9866)
    energy('amber', '#ffb030', 1.7)
    energy('eye', '#ffe070', 1.4)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=3):
    c = [(x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)]
    return [(cx + r * cos(a0 + pi / 2 * i / n), cy + r * sin(a0 + pi / 2 * i / n)) for cx, cy, a0 in c for i in range(n + 1)]
def flat(pts_px, sgn, y0, t, m): return mat(_flat_prism('fp', PP(pts_px), 'Y', *yy(sgn, y0, y0 + t)), m)
def cprism(name, pts, hw, ch, yc=0.0):
    inner = _offset(pts, ch); bm = bmesh.new(); n = len(pts)
    A1 = [bm.verts.new((x, yc + hw - ch, z)) for x, z in pts]; A2 = [bm.verts.new((x, yc - (hw - ch), z)) for x, z in pts]
    B1 = [bm.verts.new((x, yc + hw, z)) for x, z in inner]; B2 = [bm.verts.new((x, yc - hw, z)) for x, z in inner]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((A1[i], A1[j], A2[j], A2[i])); bm.faces.new((A1[i], B1[i], B1[j], A1[j])); bm.faces.new((A2[i], A2[j], B2[j], B2[i]))
    bm.faces.new(B1); bm.faces.new(B2)
    return mk(name, bm)
def plate(pts, hw, ch, m, yc=0.0, b=0.3): return mat(bevel(cprism('pl', cp(pts, 3), hw, ch, yc), b, 1), M[m])

GLOW, GLOW2, DEC = [], [], []

def build_head():
    # skull core: tapered toward the snout, jaw drops below the grille
    sk = cprism('Head', cp([(30, 240), (150, 222), (250, 245), (290, 300), (290, 470), (230, 515), (120, 525), (40, 505), (25, 470), (40, 430), (25, 300)], 14), 46.0, 18.0)
    cut(sk, cyl('mouth', (X(0), Z(370)), 70.0, X(60), X(-20), 'X', 24))
    parts = [mat(bevel(sk, 0.5, 1), M['teal'])]
    for sgn in (1, -1):
        parts.append(plate([(40, 232), (150, 212), (215, 232), (150, 255), (60, 262)], 8.0, 3.5, 'teal', sgn * 40.0))        # brow plate
        parts.append(plate([(150, 255), (215, 232), (255, 262), (215, 290), (165, 288)], 7.0, 3.0, 'gold', sgn * 50.0))       # eye ridge
        GLOW2.append(mat(flat([(168, 262), (205, 252), (222, 266), (195, 280), (172, 278)], sgn, 54.5, 2.5, M['eye']), M['eye']))
        parts.append(plate([(40, 280), (120, 300), (180, 330), (170, 380), (120, 420), (50, 440)], 8.0, 3.0, 'teal', sgn * 58.0))   # cheek
        parts.append(plate([(180, 330), (260, 320), (285, 360), (250, 420), (180, 440), (170, 380)], 8.0, 3.0, 'gold', sgn * 58.0))
        parts.append(plate([(50, 470), (150, 470), (230, 500), (200, 520), (60, 515)], 7.0, 3.0, 'teal', sgn * 38.0))          # jaw plate
        for k in range(3): parts.append(plate([(200 + 18 * k, 248), (226 + 18 * k, 252), (246 + 18 * k, 212 - 10 * k), (214 + 18 * k, 222 - 8 * k)], 4.0, 1.5, 'teal', sgn * (30.0 + 9 * k)))   # ear tufts
    parts.append(plate([(20, 300), (70, 296), (80, 330), (25, 335)], 18.0, 6.0, 'teal'))
    for (yc, fy, h) in ((-34.0, 286, 1), (34.0, 286, 1), (-14.0, 284, 0.7), (14.0, 284, 0.7), (-30.0, 456, -1), (30.0, 456, -1)):   # fangs over the grille
        tip = fy + h * 48
        F = cprism('fg', [(X(4), Z(fy)), (X(18), Z(fy)), (X(8), Z(tip))] if h > 0 else [(X(4), Z(fy)), (X(8), Z(tip)), (X(18), Z(fy))], 5.0, 2.0, yc)
        parts.append(mat(bevel(F, 0.3, 1), M['ivory']))
    for k in range(6):                                                     # crest ridge plates over the skull
        parts.append(plate([(45 + 38 * k, 226 - 3 * (k < 3)), (85 + 38 * k, 222), (80 + 38 * k, 240), (50 + 38 * k, 244)], 12.0 - 1.0 * k, 4.0, 'gold' if k % 2 else 'teal'))                                         # snout bridge
    return join('Head', parts)
def build_grille():
    parts = [mat(plathe('rim', [(X(10), 52.0), (X(10), 72.0), (X(25), 76.0), (X(70), 76.0), (X(70), 52.0)], 28, Z(370)), M['gold'])]
    parts.append(mat(plathe('back', [(X(55), 0), (X(55), 54.0), (X(62), 54.0), (X(62), 0)], 28, Z(370)), M['carbon']))
    for k in range(9):                                                      # chevron grille bars
        zz = Z(370) + (k - 4) * 13.0
        for sgn in (1, -1):
            pts = [Vector((X(28), 0.0, zz + 6.0)), Vector((X(28), sgn * 48.0 * (1 - abs(k - 4) / 6.0), zz - 4.0))]
            parts.append(mat(tube_path('gb', pts, 3.0, M['gold'], 6), M['gold']))
    GLOW.append(mat(plathe('glo', [(X(48), 0), (X(48), 50.0), (X(52), 50.0), (X(52), 0)], 24, Z(370)), M['amber']))
    return join('Grille', parts)
def build_wings():
    parts = []
    for sgn in (1, -1):
        for k in range(6):                                                  # feather fan, layered outward
            a0 = 0.15 + 0.17 * k
            tip = (300 + 140 * cos(a0), 360 - 90 * sin(a0) + 20)
            parts.append(plate([(285, 380 + 4 * k), (tip[0] - 20, tip[1] - 10), (tip[0], tip[1]), (tip[0] - 25, tip[1] + 14), (290, 400 + 4 * k)], 2.5, 1.0, 'gold' if k % 2 else 'teal', sgn * (53.0 + 3.0 * k)))
        parts.append(plate([(270, 320), (330, 300), (420, 330), (430, 345), (330, 330), (280, 345)], 4.0, 1.5, 'gold', sgn * 54.0))
    return join('Wings', parts)
def build_body():
    b = cprism('Body', cp([(280, 292), (520, 300), (720, 318), (722, 440), (520, 452), (280, 460)], 12), 46.0, 13.0)
    cut(b, cyl('bore', (X(400), Z(370)), 30.0, X(730), X(270), 'X', 20))
    for k in range(9):
        x0 = 485 + 24 * k
        through(b, [(x0, 330), (x0 + 12, 330), (x0 + 32, 420), (x0 + 20, 420)], ch=1.0)
    parts = [mat(bevel(b, 0.5, 1), M['teal'])]
    parts.append(mat(plathe('gcore', [(X(480), 0), (X(480), 36.0), (X(715), 36.0), (X(715), 0)], 16, Z(372)), M['gold']))
    for xs in (300, 340, 380, 425, 465, 715): parts.append(mat(plathe('bd', [(X(xs), 0), (X(xs), 54.0), (X(xs + 4), 58.0), (X(xs + 10), 58.0), (X(xs + 14), 54.0), (X(xs + 14), 0)], 8, Z(375)), M['gold']))
    for k in range(5):
        parts.append(plate([(470 + 50 * k, 300 + 3 * k), (505 + 50 * k, 302 + 3 * k), (500 + 50 * k, 315 + 3 * k), (475 + 50 * k, 315 + 3 * k)], 14.0 - k, 4.0, 'carbon'))
    rl = cprism('rail', cp([(230, 440), (700, 445), (700, 478), (240, 474)], 4), 30.0, 6.0)
    for xs in range(245, 690, 10): cut(rl, gbox('rr', X(xs + 4), X(xs), -31.0, 31.0, Z(476), Z(450)))
    parts.append(mat(bevel(rl, 0.3, 1), M['carbon']))
    for sgn in (1, -1):                                                     # stepped side armour: three depth layers
        parts.append(plate([(300, 330), (470, 326), (470, 440), (300, 444)], 3.0, 1.5, 'teal', sgn * 47.0))
        parts.append(plate([(320, 345), (455, 342), (455, 425), (320, 428)], 2.5, 1.2, 'gold', sgn * 50.0))
        parts.append(plate([(340, 360), (440, 358), (440, 410), (340, 412)], 2.0, 1.0, 'teal', sgn * 52.5))
        for k in range(6): parts.append(plate([(480 + 40 * k, 425), (505 + 40 * k, 425), (505 + 40 * k, 440), (480 + 40 * k, 440)], 2.5, 1.0, 'gold', sgn * 46.5))
    for sgn in (1, -1):
        DEC.append(mat(textw('AURA-CORP [PULSAR-7]', 160.0, 600, Z(318), sgn, lambda x, z: 46.0), M['wht']))
        DEC.append(mat(flat([(420, 345), (445, 330), (470, 345), (455, 360), (445, 385), (435, 360)], sgn, 52.0, 0.5, M['wht']), M['wht']))
    for (xs, w) in ((245, 60), (600, 90)):
        parts.append(plate([(xs, 268), (xs + w, 262), (xs + w + 10, 290), (xs - 5, 295)], 26.0, 8.0, 'carbon'))
    for k, xs in enumerate(range(460, 720, 26)):                         # stepped top fins of varying height
        parts.append(plate([(xs, 296 - 4 * (k % 3)), (xs + 12, 296 - 4 * (k % 3)), (xs + 14, 312), (xs - 2, 312)], 5.0 + 2 * (k % 2), 1.5, 'gold' if k % 2 else 'teal'))
    for xs in (520, 600, 680):                                             # side bosses (width steps)
        for sgn in (1, -1): parts.append(mat(cyl('bs', (X(xs), Z(440)), 7.0, sgn * 44.0, sgn * 52.0, 'Y', 8), M['gold']))
    return join('Body', parts)
def build_sight():
    parts = [plate([(345, 278), (430, 280), (430, 306), (345, 304)], 18.0, 5.0, 'gold')]
    parts.append(mat(cyl('hg', (X(430), Z(285)), 10.0, -20.0, 20.0, 'Y', 14), M['gold']))
    fr = cprism('fr', cp([(350, 92), (425, 92), (432, 282), (345, 282)], 2), 3.0, 1.0)
    through(fr, [(358, 100), (418, 100), (424, 250), (352, 250)], ch=0.5)
    parts.append(mat(bevel(fr, 0.2, 1), M['steel']))
    for yy_ in (140, 170, 200, 230): GLOW2.append(mat(gbox('rt', X(400), X(372), -0.6, 0.6, Z(yy_ + 2), Z(yy_)), M['eye']))
    return join('Sight', parts)
def build_foregrip():
    parts = [plate([(325, 470), (430, 470), (440, 520), (320, 520)], 26.0, 7.0, 'teal')]
    g = plathe('Foregrip', [(X(375) - 0.0, 0), (X(375), 0)], 4, Z(0)) if False else None
    t = cprism('fg', cp([(338, 515), (418, 515), (415, 740), (342, 740)], 10), 30.0, 12.0)
    for sgn in (1, -1): pocket(t, rrect(350, 560, 405, 720, 8), 30.0, depth=2.0, sides=(sgn,), ch=0.8)
    parts.append(mat(bevel(t, 0.4, 1), M['carbon']))
    for (y0, y1, m) in ((735, 750, 'gold'), (750, 790, 'teal'), (790, 800, 'gold')):
        parts.append(plate([(334, y0), (422, y0), (422, y1), (334, y1)], 33.0, 8.0, m))
    return join('Foregrip', parts)
def build_stock():
    s = cprism('Stock', cp([(718, 305), (845, 325), (852, 490), (805, 482), (785, 410), (730, 405)], 10), 30.0, 10.0)
    through(s, [(750, 340), (820, 350), (822, 440), (800, 438), (790, 380), (752, 378)], ch=2.0)
    parts = [mat(bevel(s, 0.4, 1), M['teal'])]
    parts.append(plate([(840, 320), (860, 322), (862, 495), (842, 492)], 32.0, 5.0, 'carbon'))
    parts.append(plate([(700, 300), (760, 296), (765, 330), (705, 332)], 24.0, 6.0, 'gold'))
    for (y0, hw) in ((340, 34.0), (380, 36.0), (420, 34.0), (460, 36.0)):
        parts.append(plate([(842, y0), (866, y0), (866, y0 + 18), (842, y0 + 18)], hw, 4.0, 'gold'))
    for xs in (735, 770): parts.append(plate([(xs, 296), (xs + 18, 296), (xs + 18, 312), (xs, 312)], 18.0, 3.0, 'carbon'))
    return join('Stock', parts)
GRIP = [(638, 440), (705, 436), (722, 605), (708, 620), (668, 618), (655, 540)]
def build_grip():
    parts = [mat(bevel(cprism('Grip', cp(GRIP, 10), 24.0, 8.5), 0.4, 1), M['teal'])]
    gd = cprism('gd', cp([(600, 455), (650, 455), (650, 505), (612, 505)], 6), 11.0, 3.0); through(gd, rrect(612, 462, 642, 495, 8), ch=0.6)
    parts.append(mat(bevel(gd, 0.2, 1), M['gold']))
    return join('Grip', parts)
TRG = [(622, 462), (634, 462), (636, 492), (625, 494)]

def build_all():
    materials()
    O = {}
    O['Head'] = build_head(); O['Grille'] = build_grille(); O['Wings'] = build_wings(); O['Body'] = build_body()
    O['Sight'] = build_sight(); O['Foregrip'] = build_foregrip(); O['Stock'] = build_stock(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    O['Decals'] = join('Decals', DEC)
    O['GlowGrille'] = join('GlowGrille', GLOW)
    O['Glow2Eyes'] = join('Glow2Eyes', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Body' for n in O if n != 'Body'}
    return finish(O, 'Launcher', par, {'Trigger': P3(625, 464)})

for _f in ('rdrum_kit.py', 'rd_bcb.py'): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), _f), encoding='utf8').read())
run(build_all, 'bcb')
