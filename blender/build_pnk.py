# PORTABLE NUKABOOM shoulder launcher (Rare Grade). Ref: Rare Grade/Portable Nukaboom.jpg, crop 15,50,1366,740, flipped,
# sheared k=-0.04, x0.8 (refs/rare/pnk_grid.png). Muzzle px 10, tube axis y 178, ~1050 px -> ~1100 mm.
# Identity: long launch tube with a flared muzzle cap and etched plates, open cable bay with copper braids, big faceted
# optic box with an angled eyepiece, skeletal rear cage with triangular windows ending in an open ring, lower chassis with
# a front handle block, trigger guard and an angled pistol grip. Third-party text replaced with original decals.
import os
GID, ASSETS, GLB = 'pnk', 'assets_rare_pnk', 'pnk.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 178, 1.05
C0 = (-0.55, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.25, 1.6, 0.45), C0),
         'q_front_hi': (rel(1.3, 1.15, 0.95), C0), 'q_rear_hi': (rel(-1.35, 1.05, 1.0), C0),
         'q_front_low': (rel(1.3, -1.35, -0.5), C0), 'q_rear_right': (rel(-1.3, -1.45, 0.4), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.6), C0), 'under': (rel(0.0, 0.002, -2.6), C0)}
GROUPS = {'upper': ['Tube', 'Bay', 'Optic', 'Decals'], 'lower': ['Cage', 'Chassis', 'Grip', 'Trigger'],
          'attach': ['Cables', 'OpticGlass']}

def materials():
    base_materials()
    metals('pnk', body='#56677c', dark='#34383e', seed=7600)
    M['steel'] = worn('pnk_steel', '#6e747b', '#5f656c', metal=1.0, rough=0.34, wear='#bfc4c9', wear_rough=0.15, edge=1.0, patch=0.35, scratch=0.6, dirt=0.5, seed=7608)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

ZT = None
def build_tube():
    zt = Z(178)
    t = plathe('Tube', [(X(10), 0), (X(10), 34), (X(16), 38), (X(46), 38), (X(52), 32), (X(60), 29), (X(380), 29),
                        (X(390), 34), (X(440), 34), (X(440), 0)], 12, zt)
    cut(t, plathe('tbore', [(X(0), 0), (X(0), 27), (X(450), 27), (X(450), 0)], 12, zt))
    for sgn in (1, -1):                                                                        # longitudinal flutes
        cut(t, box('flute', X(360), X(70), *sorted((sgn * 24, sgn * 40)), zt + 3, zt - 3))
    parts = [mat(bevel(t, 0.5, 1), M['body'])]
    for x in (60, 150, 250, 340, 395, 425):
        parts.append(mat(bevel(plathe('tr', [(X(x), 0), (X(x), 32), (X(x + 9), 32), (X(x + 9), 0)], 12, zt), 0.4, 1), M['gm'] if x < 390 else M['an']))
    for sgn in (1, -1):
        for (a, b) in ((240, 300), (300, 350)):
            parts.append(kplate([(a, 160), (b, 160), (b, 192), (a, 192)], sgn, 29.5, 2.2, M['steel'], ch=2))
        parts.append(kplate([(260, 168), (330, 168), (330, 174), (260, 174)], sgn, 31.7, 1.2, M['an'], ch=0))
    return join('Tube', parts)

BAY = [(420, 140), (705, 135), (710, 252), (420, 250)]
def build_bay():
    b = tprism('Bay', cp(BAY, 7), 38.0, top=12, bot=8, ends=6)
    through(b, [(435, 152), (600, 150), (605, 235), (440, 238)], ch=4)
    pocket(b, [(620, 160), (695, 158), (695, 235), (620, 238)], 38.0, depth=3.0, ch=2)
    parts = [mat(bevel(b, 0.5, 1), M['body'])]
    parts.append(mat(bevel(plathe('bcore', [(X(430), 0), (X(430), 22), (X(610), 22), (X(610), 0)], 12, Z(205)), 0.4, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(610, 195), (665, 195), (665, 240), (610, 240)], sgn, 38.0, 6.0, M['gm'], ch=3))   # latch box
        parts.append(kplate([(620, 205), (655, 205), (655, 212), (620, 212)], sgn, 44.0, 1.4, M['an'], ch=0))
        for x in range(450, 600, 30):
            parts.append(kplate([(x, 140), (x + 6, 140), (x + 6, 150), (x, 150)], sgn, 38.0, 2.6, M['gm'], ch=1))
            parts.append(kplate([(x, 238), (x + 6, 238), (x + 6, 248), (x, 248)], sgn, 38.0, 2.6, M['gm'], ch=1))
        for x, y in ((430, 145), (700, 145), (430, 245), (700, 245)):
            parts.append(kpin((x, y), sgn, 38.0, 2.4, M['bare']))
    return belt(join('Bay', parts), Z(200), Z(203), 1.5)

def build_cables():
    out = []
    for k, (y, z0, z1) in enumerate(((10, 175, 200), (16, 180, 205), (22, 210, 225), (-12, 215, 230))):
        pts = [(X(440), y, Z(z0)), (X(480), y, Z(z0 + 8)), (X(530), y, Z(z1)), (X(600), y, Z(z1 - 15))]
        for a, b in zip(pts, pts[1:]):
            out.append(rod(Vector(a), Vector(b), 5.0 if k < 2 else 3.0, M['copper'] if k < 2 else M['steel'], 8))
    return join('Cables', out)

OPTIC = [(440, 100), (520, 72), (585, 45), (600, 28), (790, 25), (808, 45), (812, 125), (790, 140), (440, 140)]
def build_optic():
    o = tprism('Optic', cp(OPTIC, 6), 34.0, top=12, bot=6, ends=8)
    pocket(o, [(500, 95), (640, 92), (640, 125), (500, 128)], 34.0, depth=3.0, ch=2)
    parts = [mat(bevel(o, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(590, 40), (700, 38), (700, 70), (600, 72)], sgn, 34.0, 3.0, M['gm'], ch=3))
        parts.append(kplate([(520, 100), (630, 98), (630, 118), (520, 120)], sgn, 31.0, 2.6, M['an'], ch=2))
        for x in (660, 690):
            parts.append(kplate([(x, 80), (x + 6, 80), (x + 6, 132), (x, 132)], sgn, 34.0, 2.6, M['gm'], ch=1))
        parts.append(kpin((705, 100), sgn, 34.0, 3.0, M['bare']))
    hood = tprism('ohood', cp([(780, 30), (815, 38), (820, 132), (780, 138)], 4), 30.0, top=8, bot=8, ends=4)
    cut(hood, box('ohole', X(830), X(800), -22, 22, Z(48), Z(122)))
    parts.append(mat(bevel(hood, 0.4, 1), M['an']))
    for x in range(470, 790, 40):
        parts.append(mat(bevel(box('ocap', X(x + 24), X(x), -18, 18, Z(30 if x > 590 else 90 - (x - 470) * 0.4), Z(20 if x > 590 else 80 - (x - 470) * 0.4)), 2.0, 1), M['an']))
    glass = mat(box('OpticGlass', X(812), X(806), -22, 22, Z(48), Z(122)), M['glass'])
    glow = mat(box('GlowReticle', X(813), X(812.5), -6, 6, Z(80), Z(90)), M['cyan'])
    return join('Optic', parts), glass, glow

CAGE = [(700, 140), (985, 145), (1000, 150), (1000, 290), (700, 292)]
def build_cage():
    c = tprism('Cage', cp(CAGE, 6), 46.0, top=12, bot=10, ends=6)
    cut(c, plathe('cbore', [(X(690), 0), (X(690), 38), (X(1010), 38), (X(1010), 0)], 12, Z(218)))
    for tri in ([(735, 165), (800, 165), (765, 205)], [(805, 165), (870, 165), (838, 205)], [(875, 165), (945, 165), (910, 205)],
                [(770, 215), (835, 215), (800, 175)], [(843, 215), (905, 215), (873, 175)], [(740, 230), (840, 230), (840, 270), (760, 270)],
                [(850, 230), (960, 230), (960, 270), (850, 270)]):
        through(c, tri, ch=3)
    parts = [mat(bevel(c, 0.5, 1), M['steel'])]
    ring = plathe('cring', [(X(985), 0), (X(985), 75), (X(1060), 75), (X(1060), 0)], 12, Z(218))
    cut(ring, plathe('crh', [(X(980), 0), (X(980), 66), (X(1070), 66), (X(1070), 0)], 12, Z(218)))
    parts.append(mat(bevel(ring, 0.5, 1), M['an']))
    for x in (990, 1048):
        parts.append(mat(bevel(plathe('crl', [(X(x), 0), (X(x), 78), (X(x + 6), 78), (X(x + 6), 0)], 12, Z(218)), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(700, 140), (985, 145), (985, 154), (700, 150)], sgn, 46.0, 2.6, M['an'], ch=1))
        parts.append(kplate([(700, 282), (1000, 282), (1000, 292), (700, 292)], sgn, 46.0, 2.6, M['an'], ch=1))
        for x in (720, 950):
            parts.append(kplate([(x, 200), (x + 12, 200), (x + 12, 260), (x, 260)], sgn, 46.0, 3.0, M['gm'], ch=2))
    return belt(join('Cage', parts), Z(225), Z(228), 1.5)

CHASSIS = [(320, 250), (700, 252), (930, 292), (935, 345), (650, 352), (640, 380), (545, 385), (540, 430), (470, 430),
           (330, 330)]
def build_chassis():
    c = tprism('Chassis', cp(CHASSIS, 8), 30.0, top=9, bot=9, ends=8)
    through(c, [(485, 300), (540, 300), (538, 360), (490, 358)], ch=4)                           # handle hole
    through(c, [(565, 330), (630, 330), (630, 350), (568, 360)], ch=3)                           # trigger guard
    pocket(c, [(345, 300), (470, 300), (470, 400), (380, 390)], 30.0, depth=3.0, ch=3)
    parts = [mat(bevel(c, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        for k in range(3):
            parts.append(kplate([(375, 310 + 18 * k), (440, 310 + 18 * k), (440, 320 + 18 * k), (375, 320 + 18 * k)], sgn, 27.0, 2.6, M['an'], ch=1))
        parts.append(kplate([(480, 370), (540, 370), (538, 425), (480, 425)], sgn, 30.0, 2.6, M['rub'], ch=2))
        parts.append(kplate([(660, 300), (900, 300), (900, 312), (660, 312)], sgn, 30.0, 1.6, M['gm'], ch=1))
        for x in range(340, 700, 40):
            parts.append(kplate([(x, 258), (x + 6, 258), (x + 6, 290), (x, 290)], sgn, 30.0, 2.6, M['gm'], ch=1))
        for x, y in ((700, 330), (900, 330), (350, 270)):
            parts.append(kpin((x, y), sgn, 30.0, 2.2, M['bare']))
    return belt(join('Chassis', parts), Z(280), Z(283), 1.5)

GRIP = [(765, 350), (850, 350), (940, 510), (925, 550), (860, 545), (790, 400)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 8), 17.0, top=6, bot=6, ends=6)
    parts = [mat(bevel(g, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(800, 380), (845, 375), (905, 500), (870, 520)], sgn, 17.0, 2.6, M['rub'], ch=3))
        for k in range(4):
            y = 400 + 30 * k
            parts.append(kplate([(815 + 0.55 * (y - 400), y), (855 + 0.55 * (y - 400), y - 3), (858 + 0.55 * (y - 400), y + 5), (818 + 0.55 * (y - 400), y + 8)], sgn, 19.6, 1.6, M['an'], ch=1))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Bay'] = build_bay(); O['Cables'] = build_cables(); log('front')
    O['Optic'], O['OpticGlass'], O['GlowReticle'] = build_optic(); O['Cage'] = build_cage(); O['Chassis'] = build_chassis(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(595, 330), (607, 330), (612, 352), (604, 366), (597, 364), (600, 350)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('NK-4 FOUNDRY', 30), lambda u, v, s=sgn: ((X(480) if s > 0 else X(660)) - s * u, s * 30.2, Z(272) + v)))
        d.append(place(text_mesh('NUKA', 26), lambda u, v, s=sgn: ((X(520) if s > 0 else X(600)) - s * u, s * 34.2, Z(115) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'PortableNukaboom', dict(Decals='Chassis', Tube='Bay', Cables='Bay', Optic='Bay', OpticGlass='Optic', GlowReticle='Bay',
                                               Cage='Bay', Bay='Chassis', Grip='Chassis'),
                  {'Trigger': P3(600, 330)})

run(build_all, 'pnk')
