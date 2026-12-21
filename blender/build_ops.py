# OPP STOPPA anti-materiel rifle (Rare Grade). Ref: Rare Grade/Opp Stoppa.jpg, crop 15,60,1360,610, de-sheared k=0.07,
# x0.8 (refs/rare/ops_grid.png). Front px 0, bore y 205, ~1060 px -> ~1000 mm (perspective: the front bell is enlarged).
# Identity: flared ribbed bell with a pinched mouth, faceted collar tube with an open cable bay, long rear tube with
# etched panels and an end cap, top rail with a ring sight and a long scope on two rings, lower chassis with folded
# bipod and spring, thumbhole grip frame and a big box magazine. Third-party marks replaced with original decals.
import os
GID, ASSETS, GLB = 'ops', 'assets_rare_ops', 'ops.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 205, 0.95
C0 = (-0.5, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.2, 1.55, 0.42), C0),
         'q_front_hi': (rel(1.25, 1.12, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.95), C0),
         'q_front_low': (rel(1.25, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.4, 0.4), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.5), C0), 'under': (rel(0.0, 0.002, -2.5), C0)}
GROUPS = {'upper': ['Bell', 'Collar', 'RearTube', 'Rail', 'Scope', 'Decals'], 'lower': ['Chassis', 'Stock', 'Bipod'],
          'attach': ['Mag', 'Cables', 'Trigger']}

def materials():
    base_materials()
    metals('ops', body='#4d5a6a', dark='#33373c', seed=7400)
    M['steel'] = worn('ops_steel', '#7a7f85', '#6a6f75', metal=1.0, rough=0.32, wear='#c2c6ca', wear_rough=0.15, edge=1.0, patch=0.35, scratch=0.6, dirt=0.5, seed=7408)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_bell():
    b = plathe('Bell', [(X(0), 0), (X(0), 66), (X(10), 68), (X(60), 60), (X(120), 52), (X(300), 46), (X(300), 0)], 12, Z(205))
    cut(b, plathe('mouth', [(X(-10), 0), (X(-10), 60), (X(10), 60), (X(60), 52), (X(120), 40), (X(160), 0)], 12, Z(205)))
    for sgn in (1, -1):                                                                       # pinched mouth notches
        cut(b, box('pinch', X(40), X(-10), *sorted((sgn * 20, sgn * 80)), Z(195), Z(215)) if False else box('pinch', X(25), X(-10), -18, 18, Z(134) if sgn > 0 else Z(258), Z(152) if sgn > 0 else Z(276)))
    parts = [mat(bevel(b, 0.6, 1), M['body'])]
    for k in range(14):                                                                       # longitudinal fins
        a = 2 * pi * k / 14
        parts.append(rod(Vector((X(120), 53 * cos(a), Z(205) + 53 * sin(a))), Vector((X(288), 47.5 * cos(a), Z(205) + 47.5 * sin(a))), 2.8, M['an'], 6))
    for x in (290, 330):
        parts.append(mat(bevel(plathe('bring', [(X(x), 0), (X(x), 50), (X(x + 20), 50), (X(x + 20), 0)], 12, Z(205)), 0.5, 1), M['gm']))
    return join('Bell', parts)

def build_collar():
    c = plathe('Collar', [(X(300), 0), (X(300), 46), (X(660), 46), (X(660), 0)], 12, Z(205))
    for sgn in (1, -1):
        cut(c, box('bay', X(645), X(500), *sorted((sgn * 9, sgn * 60)), Z(150), Z(245)))
    parts = [mat(bevel(c, 0.5, 1), M['steel'])]
    for x in (360, 420, 480, 650):
        parts.append(mat(bevel(plathe('cr', [(X(x), 0), (X(x), 48), (X(x + 10), 48), (X(x + 10), 0)], 12, Z(205)), 0.4, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(395, 200), (470, 200), (470, 265), (395, 265)], sgn, 44.0, 4.0, M['gm'], ch=3))
        parts.append(kplate([(405, 215), (460, 215), (460, 225), (405, 225)], sgn, 48.0, 2.0, M['an'], ch=1))
    return belt(join('Collar', parts), Z(205), Z(208), 1.5)

def build_cables():
    out = []
    for sgn in (1, -1):
        for k in range(4):
            y = sgn * (12 + 4 * k)
            pts = [(X(505), y, Z(175 + 6 * k)), (X(560), y, Z(165 + 4 * k)), (X(600), y, Z(195 + 6 * k)), (X(640), y, Z(170 + 5 * k))]
            for a, b in zip(pts, pts[1:]):
                out.append(rod(Vector(a), Vector(b), 2.2, M['copper'] if k < 2 else M['steel'], 8))
    return join('Cables', out)

def build_rear():
    t = plathe('RearTube', [(X(660), 0), (X(660), 34), (X(1000), 34), (X(1000), 0)], 12, Z(205))
    parts = [mat(bevel(t, 0.4, 1), M['steel'])]
    parts.append(mat(bevel(plathe('cap', [(X(995), 0), (X(995), 38), (X(1003), 41), (X(1055), 41), (X(1062), 37), (X(1062), 0)], 12, Z(205)), 0.5, 1), M['body']))
    for x in (690, 860):
        parts.append(mat(bevel(plathe('tr', [(X(x), 0), (X(x), 36), (X(x + 14), 36), (X(x + 14), 0)], 12, Z(205)), 0.4, 1), M['an']))
    for sgn in (1, -1):
        for (a, b, y0, y1) in ((740, 800, 175, 195), (760, 840, 200, 215), (800, 830, 180, 195), (730, 760, 200, 218)):
            parts.append(kplate([(a, y0), (b, y0), (b, y1), (a, y1)], sgn, 33.0, 1.6, M['body'], ch=1))
        parts.append(kplate([(690, 225), (990, 225), (990, 232), (690, 232)], sgn, 33.0, 1.2, M['an'], ch=0))
    return belt(join('RearTube', parts), Z(185), Z(188), 1.2)

def build_rail():
    r = tprism('Rail', cp([(270, 130), (660, 128), (660, 152), (270, 155)], 3), 14.0, top=4, bot=0, ends=3)
    parts = [mat(bevel(r, 0.4, 1), M['an'])]
    for k in range(22):
        x = 280 + 17 * k
        parts.append(mat(bevel(box('rt', X(x + 9), X(x), -14, 14, Z(122 - (k % 5 == 0) * 3), Z(131)), 2.0, 1), M['an']))
    return join('Rail', parts)

def build_scope():
    s = lathe('Scope', [(X(372), 0), (X(372), 33), (X(380), 36), (X(440), 36), (X(470), 26), (X(650), 26), (X(670), 32), (X(730), 32), (X(735), 26), (X(735), 0)], 24, (0, Z(75)))
    parts = [mat(bevel(s, 0.4, 1), M['steel'])]
    for x in (540, 625):
        rg = tprism('ring', cp([(x, 40), (x + 22, 40), (x + 22, 130), (x, 130)], 3), 20.0, top=6, bot=3, ends=2)
        cut(rg, cyl('rh', (0, Z(75)), 25.0, X(x + 30), X(x - 10), 'X', 20))
        parts.append(mat(bevel(rg, 0.4, 1), M['gm']))
    ring = lathe('sight', [(X(318), 0), (X(318), 44), (X(332), 44), (X(332), 0)], 24, (0, Z(78)))
    cut(ring, cyl('sh', (0, Z(78)), 38.0, X(340), X(310), 'X', 24))
    parts.append(mat(bevel(ring, 0.3, 1), M['gm']))
    parts.append(mat(bevel(tprism('sbase', cp([(300, 120), (345, 120), (345, 130), (300, 130)], 2), 12.0, top=2, bot=0, ends=2), 0.3, 1), M['an']))
    glass = [mat(cyl('ScopeGlass', (0, Z(75)), 30.0, X(375), X(373), 'X', 24), M['glass']),
             mat(cyl('ringglass', (0, Z(78)), 38.0, X(326), X(324), 'X', 24), M['glass'])]
    return join('Scope', parts), join('ScopeGlass', glass)

CHASSIS = [(155, 270), (760, 255), (760, 295), (600, 300), (440, 330), (430, 355), (160, 355)]
def build_chassis():
    c = tprism('Chassis', cp(CHASSIS, 8), 30.0, top=10, bot=10, ends=8)
    pocket(c, [(180, 280), (420, 280), (420, 340), (180, 340)], 30.0, depth=2.5, ch=3)
    parts = [mat(bevel(c, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(190, 290), (260, 290), (260, 330), (190, 330)], sgn, 27.5, 2.6, M['gm'], ch=2))
        for k in range(4):
            parts.append(kplate([(300 + 28 * k, 286), (308 + 28 * k, 286), (308 + 28 * k, 336), (300 + 28 * k, 336)], sgn, 27.5, 2.6, M['an'], ch=1))
        parts.append(kplate([(470, 262), (740, 260), (740, 272), (470, 274)], sgn, 30.0, 1.6, M['gm'], ch=1))
        for x, y in ((180, 345), (420, 300), (740, 285)):
            parts.append(kpin((x, y), sgn, 30.0, 2.0, M['bare']))
    return belt(belt(join('Chassis', parts), Z(320), Z(323), 2.0), Z(275), Z(278), 1.5)

def build_bipod():
    out = []
    for sgn in (1, -1):
        out.append(rod(Vector(P3(420, 380)) + Vector((0, sgn * 16, 0)), Vector(P3(175, 390)) + Vector((0, sgn * 16, 0)), 6.0, M['gm'], 10))
        out.append(rod(Vector(P3(260, 392)) + Vector((0, sgn * 16, 0)), Vector(P3(160, 396)) + Vector((0, sgn * 16, 0)), 8.0, M['an'], 10))
    out.append(mat(bevel(box('bmount', X(430), X(340), -22, 22, Z(355), Z(380)), 1.5, 1), M['gm']))
    for k in range(14):
        x = 330 + 6 * k
        out.append(mat(lathe('spr', [(X(x), 0), (X(x), 3.2), (X(x + 3), 3.2), (X(x + 3), 0)], 10, (0, Z(388 + 1.2 * k))), M['steel']))
    return join('Bipod', out)

STOCK = [(430, 300), (600, 295), (760, 290), (760, 310), (720, 320), (620, 330), (600, 440), (545, 440), (520, 380), (440, 380), (430, 340)]
def build_stock():
    segs = [[(430, 300), (600, 295), (760, 290), (760, 310), (720, 320), (620, 330), (548, 326), (455, 326), (430, 320)],
            [(430, 320), (458, 324), (462, 362), (440, 382), (430, 350)],
            [(440, 362), (548, 360), (560, 382), (440, 382)],
            [(548, 326), (620, 330), (600, 440), (545, 440), (520, 380), (548, 362)]]
    parts = [mat(bevel(tprism('St%d' % i, cp(sg, 5), 22.0 - 2 * (i % 2), top=7, bot=7, ends=7), 0.5, 1), M['an']) for i, sg in enumerate(segs)]
    for sgn in (1, -1):
        parts.append(kplate([(550, 360), (590, 340), (585, 425), (556, 430)], sgn, 22.0, 2.6, M['rub'], ch=3))
    return belt(join('Stock', parts), Z(360), Z(363), 1.5)

def build_mag():
    m = tprism('Mag', cp([(615, 300), (735, 300), (730, 460), (620, 460)], 6), 20.0, top=6, bot=6, ends=6)
    pocket(m, [(630, 340), (690, 340), (690, 440), (630, 440)], 20.0, depth=2.5, ch=2)
    parts = [mat(bevel(m, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        for k in range(2):
            parts.append(kplate([(630, 312 + 14 * k), (690, 312 + 14 * k), (690, 320 + 14 * k), (630, 320 + 14 * k)], sgn, 20.0, 2.4, M['an'], ch=1))
        for x in (650, 670, 705, 718):
            parts.append(kplate([(x, 350), (x + 6, 350), (x + 6, 440), (x, 440)], sgn, 17.5, 2.6, M['gm'], ch=1))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Bell'] = build_bell(); O['Collar'] = build_collar(); O['Cables'] = build_cables(); O['RearTube'] = build_rear(); log('front')
    O['Rail'] = build_rail(); O['Scope'], O['ScopeGlass'] = build_scope(); O['Chassis'] = build_chassis(); O['Bipod'] = build_bipod()
    O['Stock'] = build_stock(); O['Mag'] = build_mag()
    O['GlowReticle'] = mat(cyl('GlowReticle', (0, Z(75)), 1.2, X(376), X(375), 'X', 12), M['cyan'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(500, 330), (512, 330), (518, 352), (510, 368), (502, 366), (506, 352)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('OS-50 STOPPA', 36), lambda u, v, s=sgn: ((X(480) if s > 0 else X(640)) - s * u, s * 30.2, Z(284) + v)))
        d.append(place(text_mesh('OPP', 30), lambda u, v, s=sgn: ((X(195) if s > 0 else X(250)) - s * u, s * 30.4, Z(300) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'OppStoppa', dict(Decals='Chassis', Bell='Collar', RearTube='Collar', Rail='Collar', Cables='Collar', Scope='Rail',
                                       ScopeGlass='Scope', GlowReticle='Scope', Bipod='Chassis', Stock='Chassis'),
                  {'Trigger': P3(506, 330), 'Mag': P3(675, 300)})

run(build_all, 'ops')
