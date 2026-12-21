# PORTABLE ATOMIZER energy rifle (Rare Grade). Ref: Rare Grade/Portable Atomizer.jpg, crop 60,40,1320,620, de-sheared k=0.03,
# x0.85 (refs/rare/pat_grid.png). Muzzle px 5, bore (nozzle) y 270, ~1065 px -> ~1010 mm.
# Identity: twin grey prongs (upper + lower) with cyan slots and perforated panels, central nozzle into a glass cell drum,
# ribbed hoses, a long glass cell tube, blue frame with an open bay, holo sight panel, top capsule, box mag, thumbhole stock.
# Third-party text replaced with original decals.
import os
GID, ASSETS, GLB = 'pat', 'assets_rare_pat', 'pat.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 270, 0.95
C0 = (-0.5, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.2, 1.55, 0.42), C0),
         'q_front_hi': (rel(1.25, 1.12, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.95), C0),
         'q_front_low': (rel(1.25, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.4, 0.4), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.5), C0), 'under': (rel(0.0, 0.002, -2.5), C0)}
GROUPS = {'upper': ['Body', 'ProngUp', 'ProngLo', 'Holo', 'Decals'], 'lower': ['Stock', 'Mag', 'Trigger'],
          'attach': ['Core', 'Hoses', 'CellTube', 'CoreGlass']}

def materials():
    base_materials()
    metals('pat', body='#2c4597', dark='#3b3e43', seed=7500)
    M['steel'] = worn('pat_steel', '#7c8086', '#6c7076', metal=1.0, rough=0.3, wear='#c4c8cc', wear_rough=0.15, edge=1.0, patch=0.3, scratch=0.6, dirt=0.4, seed=7508)
    M['white'] = simple('pat_white', '#d9dde2', metal=0.4, rough=0.35)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def prong(name, pts, slots_y, perf, hw):
    p = tprism(name, cp(pts, 6), hw, top=17, bot=21, ends=8)
    pocket(p, perf, hw, depth=3.0, ch=2)
    parts = [mat(bevel(p, 0.5, 1), M['steel'])]
    for sgn in (1, -1):
        for k in range(3):
            a = 120 + 95 * k
            parts.append(kplate([(a, slots_y), (a + 60, slots_y), (a + 60, slots_y + 9), (a, slots_y + 9)], sgn, hw, 1.4, M['cyan'], ch=1))
        (x0, y0), (x1, y1) = perf[0], perf[2]
        for i in range(int((x1 - x0) // 12)):
            for j in range(3):
                parts.append(kplate([(x0 + 6 + 12 * i, y0 + 8 + 12 * j), (x0 + 11 + 12 * i, y0 + 8 + 12 * j),
                                     (x0 + 11 + 12 * i, y0 + 13 + 12 * j), (x0 + 6 + 12 * i, y0 + 13 + 12 * j)], sgn, hw - 3.0, 1.2, M['an'], ch=0))
        parts.append(kplate([(x0 + (x1 - x0) // 2 - 2, y0 + 2), (x0 + (x1 - x0) // 2 + 2, y0 + 2), (x0 + (x1 - x0) // 2 + 2, y1 - 2), (x0 + (x1 - x0) // 2 - 2, y1 - 2)], sgn, hw - 3.0, 2.6, M['gm'], ch=1))
    for sgn in (1, -1):
        for x in range(20, 400, 36):
            yt = pts[0][1] + 6
            parts.append(kplate([(x, yt), (x + 5, yt), (x + 5, yt + 22), (x, yt + 22)], sgn, hw, 2.6, M['gm'], ch=1))
            yb = perf[2][1] + 2
            if False: parts.append(kplate([(x + 18, yb), (x + 23, yb), (x + 23, yb + 8), (x + 18, yb + 8)], sgn, hw, 2.6, M['an'], ch=1))
    xs = [q[0] for q in pts]; x0p, x1p = max(min(xs), 30), max(xs) - 20
    ytop = min(q[1] for q in pts); ybot = max(q[1] for q in pts)
    for x in range(int(x0p) + 10, int(x1p), 45):
        parts.append(mat(bevel(box('pcap', X(x + 30), X(x), -hw * 0.55, hw * 0.55, Z(ytop) + 5, Z(ytop) - 4), 2.0, 1), M['gm']))
    for x in (60, 390):
        parts.append(mat(bevel(box('pclamp', X(x + 14), X(x), -hw - 2, hw + 2, Z(ytop + 3), Z(ytop + 40)), 2.0, 1), M['an']))
    return join(name, parts)

def build_prongs():
    up = prong('ProngUp', [(5, 118), (380, 117), (410, 125), (410, 238), (130, 245), (60, 242), (20, 215), (5, 160)],
               150, [(140, 192), (380, 192), (380, 238), (140, 238)], 26.0)
    lo = prong('ProngLo', [(130, 315), (410, 318), (410, 402), (380, 406), (60, 440), (25, 432), (25, 392), (60, 330)],
               390, [(150, 322), (385, 322), (385, 368), (150, 368)], 24.0)
    return up, lo

BODY = [(400, 115), (830, 110), (850, 133), (980, 130), (1062, 138), (1070, 282), (1040, 296), (880, 318), (800, 330),
        (780, 398), (430, 410), (400, 398)]
def build_body():
    b = tprism('Body', cp(BODY, 8), 40.0, top=22, bot=28, ends=10)
    through(b, [(425, 200), (835, 188), (848, 300), (425, 305)], ch=4)                         # open bay
    pocket(b, [(870, 210), (1040, 205), (1045, 262), (870, 268)], 40.0, depth=3.0, ch=2)
    parts = [mat(bevel(b, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(430, 140), (560, 135), (540, 158), (430, 162)], sgn, 40.0, 1.6, M['white'], ch=1))
        parts.append(kplate([(570, 138), (640, 136), (620, 150), (560, 152)], sgn, 40.0, 1.6, M['cyan'], ch=1))
        parts.append(kplate([(430, 340), (560, 330), (580, 345), (440, 352)], sgn, 40.0, 1.6, M['white'], ch=1))
        parts.append(kplate([(600, 338), (760, 330), (760, 340), (600, 346)], sgn, 40.0, 1.4, M['cyan'], ch=1))
        parts.append(kplate([(900, 275), (1050, 268), (1050, 276), (900, 283)], sgn, 40.0, 1.4, M['cyan'], ch=0))
        parts.append(kplate([(985, 155), (1050, 152), (1050, 175), (985, 178)], sgn, 40.0, 2.6, M['gm'], ch=2))
        for k in range(5):
            parts.append(kplate([(990 + 12 * k, 158), (995 + 12 * k, 158), (995 + 12 * k, 172), (990 + 12 * k, 172)], sgn, 42.6, 1.2, M['white'], ch=0))
        parts.append(kplate([(420, 175), (840, 168), (840, 184), (420, 190)], sgn, 40.0, 2.6, M['an'], ch=2))
        parts.append(kplate([(420, 312), (840, 306), (840, 320), (420, 326)], sgn, 40.0, 2.6, M['an'], ch=2))
        for x, y in ((440, 182), (820, 175), (440, 318), (820, 312), (880, 195), (1030, 190)):
            parts.append(kpin((x, y), sgn, 42.6, 2.4, M['bare']))
    for sgn in (1, -1):
        for x in range(440, 830, 40):
            for (ya, yb_) in ((122, 168), (330, 392)):
                parts.append(kplate([(x, ya), (x + 6, ya), (x + 6, yb_), (x, yb_)], sgn, 40.0, 2.6, M['gm'], ch=1))
        for x in range(880, 1060, 40):
            parts.append(kplate([(x, 222), (x + 6, 222), (x + 6, 255), (x, 255)], sgn, 40.0, 2.6, M['gm'], ch=1))
    for x in range(870, 1050, 40):
        parts.append(mat(bevel(box('tcap', X(x + 28), X(x), -22, 22, Z(128), Z(136)), 2.0, 1), M['an']))
    for x in range(430, 830, 45):
        parts.append(mat(bevel(box('bcap', X(x + 30), X(x), -24, 24, Z(400), Z(410)), 2.0, 1), M['an']))
    for x in (520, 660, 800):                                                                  # top ribs
        parts.append(mat(bevel(box('trib', X(x + 16), X(x), -30, 30, Z(104), Z(112)), 2.0, 1), M['an']))
    return belt(belt(join('Body', parts), Z(250), Z(253), 1.5), Z(180), Z(183), 1.5)

def build_core():
    parts = [mat(bevel(plathe('Core', [(X(330), 0), (X(330), 22), (X(340), 28), (X(400), 28), (X(405), 34), (X(410), 42),
                                       (X(500), 42), (X(505), 36), (X(505), 0)], 12, Z(270)), 0.5, 1), M['steel'])]
    cut(parts[0], plathe('bore', [(X(320), 0), (X(320), 14), (X(380), 14), (X(380), 0)], 12, Z(270)))
    for x in (500, 625):
        parts.append(mat(bevel(plathe('cring', [(X(x), 0), (X(x), 50), (X(x + 10), 50), (X(x + 10), 0)], 12, Z(270)), 0.5, 1), M['gm']))
    for k in range(6):                                                                         # cage bars
        a = 2 * pi * k / 6 + pi / 6
        parts.append(rod(Vector((X(505), 46 * cos(a), Z(270) + 46 * sin(a))), Vector((X(628), 46 * cos(a), Z(270) + 46 * sin(a))), 2.5, M['an'], 6))
    parts.append(mat(bevel(plathe('cback', [(X(630), 0), (X(630), 40), (X(660), 34), (X(660), 0)], 12, Z(270)), 0.5, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(mat(cyl('cboss', (sgn * 42, Z(265)), 7.0, X(470), X(455), 'X', 12), M['gm']))
    glass = mat(plathe('CoreGlass', [(X(508), 0), (X(508), 44), (X(625), 44), (X(625), 0)], 24, Z(270)), M['glass'])
    glow = []
    for i in range(4):
        for k in range(8):
            a = 2 * pi * k / 8
            c = box('cell', X(518 + 27 * i + 22), X(518 + 27 * i), -9, 9, Z(270) + 4, Z(270) - 4)
            c.location = (0, 0, 0)
            glow.append(mat(rod(Vector((X(520 + 27 * i), 36 * cos(a), Z(270) + 36 * sin(a))), Vector((X(540 + 27 * i), 36 * cos(a), Z(270) + 36 * sin(a))), 6.0, M['cyan'], 6), M['cyan']))
            bpy.data.objects.remove(c)
    return join('Core', parts), glass, join('GlowCore', glow)

def build_hoses():
    out = []
    for k, (zf, zr, y) in enumerate(((235, 180, 20), (255, 230, 26), (290, 300, 26), (310, 330, 20))):
        pts = [(X(620), y, Z(zf)), (X(680), y, Z(zf + (zr - zf) * 0.2)), (X(760), y, Z(zr)), (X(800), y, Z(zr - 10 if zr < 260 else zr + 10))]
        for a, b in zip(pts, pts[1:]):
            out.append(rod(Vector(a), Vector(b), 7.0, M['steel'], 8))
        for t in (0.25, 0.5, 0.75):
            p = Vector(pts[1]).lerp(Vector(pts[2]), t)
            out.append(mat(cyl('hring', (p.y, p.z), 8.5, p.x + 3, p.x - 3, 'X', 8), M['cyan'] if t == 0.5 else M['an']))
    return join('Hoses', out)

def build_celltube():
    t = plathe('CellTube', [(X(660), 0), (X(660), 26), (X(680), 30), (X(900), 30), (X(910), 26), (X(950), 26), (X(950), 0)], 12, Z(240))
    for sgn in (1, -1):
        cut(t, box('cwin', X(880), X(700), *sorted((sgn * 8, sgn * 40)), Z(232), Z(252)))
    parts = [mat(bevel(t, 0.4, 1), M['steel'])]
    for x in range(690, 945, 28):
        parts.append(mat(bevel(plathe('tring', [(X(x), 0), (X(x), 32), (X(x + 8), 32), (X(x + 8), 0)], 12, Z(240)), 0.4, 1), M['gm']))
    glow = [mat(cyl('GlowTube', (0, Z(240)), 20.0, X(880), X(700), 'X', 12), M['cyan'])]
    return join('CellTube', parts), join('GlowTube', glow)

def build_holo():
    parts = [mat(bevel(box('hmount', X(720), X(580), -16, 16, Z(102), Z(112)), 2.0, 1), M['an'])]
    parts.append(mat(bevel(tprism('hpost', cp([(650, 95), (680, 95), (690, 105), (640, 105)], 2), 10.0, top=2, bot=0, ends=2), 0.3, 1), M['gm']))
    ring = plathe('hsight', [(X(722), 0), (X(722), 16), (X(745), 16), (X(745), 0)], 12, Z(85))
    cut(ring, plathe('hsh', [(X(718), 0), (X(718), 11), (X(750), 11), (X(750), 0)], 12, Z(85)))
    parts.append(mat(bevel(ring, 0.3, 1), M['gm']))
    parts.append(mat(bevel(box('hsbase', X(745), X(720), -10, 10, Z(100), Z(104)), 1.5, 1), M['an']))
    glow = mat(box('GlowHolo', X(690), X(585), -0.6, 0.6, Z(35), Z(95)), M['cyan'])
    return join('Holo', parts), glow

def build_capsule():
    c = plathe('Capsule', [(X(850), 0), (X(850), 10), (X(860), 13), (X(930), 13), (X(940), 10), (X(940), 0)], 12, Z(158))
    parts = [mat(c, M['glass'])]
    for x in (850, 932):
        parts.append(mat(bevel(plathe('capr', [(X(x), 0), (X(x), 15), (X(x + 8), 15), (X(x + 8), 0)], 12, Z(158)), 0.3, 1), M['gm']))
    parts.append(mat(bevel(box('capmt', X(935), X(855), -10, 10, Z(166), Z(173)), 1.5, 1), M['an']))
    return join('Capsule', parts)

def build_mag():
    m = tprism('Mag', cp([(612, 398), (700, 395), (698, 495), (614, 495)], 5), 22.0, top=6, bot=6, ends=5)
    pocket(m, [(625, 420), (690, 420), (690, 470), (625, 470)], 22.0, depth=2.5, ch=2)
    parts = [mat(bevel(m, 0.5, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(615, 478), (697, 478), (697, 485), (615, 485)], sgn, 22.0, 2.0, M['bare'], ch=1))
        for k in range(4):
            parts.append(kplate([(668 + 6 * k, 426), (671 + 6 * k, 426), (671 + 6 * k, 462), (668 + 6 * k, 462)], sgn, 19.5, 2.2, M['gm'], ch=0))
    return join('Mag', parts)

STOCK = [(860, 300), (1066, 282), (1068, 330), (1040, 352), (895, 455), (860, 455), (845, 425), (850, 360)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 8), 18.0, top=9, bot=9, ends=8)
    through(s, [(905, 340), (1020, 325), (1015, 345), (920, 412), (898, 405)], ch=4)           # thumbhole
    parts = [mat(bevel(s, 0.5, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(852, 365), (885, 345), (890, 440), (862, 445)], sgn, 18.0, 2.6, M['rub'], ch=3))
        parts.append(kplate([(1050, 290), (1066, 288), (1066, 328), (1050, 340)], sgn, 18.0, 2.4, M['gm'], ch=2))
        for x in range(910, 1040, 26):
            parts.append(kplate([(x, 296 - (x - 860) * 0.09), (x + 5, 296 - (x - 860) * 0.09), (x + 5, 318 - (x - 860) * 0.09), (x, 318 - (x - 860) * 0.09)], sgn, 18.0, 2.6, M['gm'], ch=1))
    return belt(join('Stock', parts), Z(330), Z(333), 1.5)

def build_all():
    materials()
    O = {}
    O['ProngUp'], O['ProngLo'] = build_prongs(); O['Body'] = build_body(); log('front')
    O['Core'], O['CoreGlass'], O['GlowCore'] = build_core(); O['Hoses'] = build_hoses()
    O['CellTube'], O['GlowTube'] = build_celltube(); O['Holo'], O['GlowHolo'] = build_holo(); O['Capsule'] = build_capsule()
    O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(795, 335), (808, 335), (812, 358), (804, 372), (797, 370), (800, 356)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('ATOM-9 CORE', 30), lambda u, v, s=sgn: ((X(620) if s > 0 else X(760)) - s * u, s * 41.8, Z(150) + v)))
        d.append(place(text_mesh('PA-RARE', 26), lambda u, v, s=sgn: ((X(600) if s > 0 else X(720)) - s * u, s * 41.8, Z(372) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'PortableAtomizer', dict(Decals='Body', ProngUp='Body', ProngLo='Body', Core='Body', CoreGlass='Body', GlowCore='Body',
                                               Hoses='Body', CellTube='Body', GlowTube='Body', Holo='Body', GlowHolo='Body', Capsule='Body', Stock='Body'),
                  {'Trigger': P3(800, 335), 'Mag': P3(655, 398)})

run(build_all, 'pat')
