# MAMA'S TOYS arc launcher (Rare Grade). Ref: Rare Grade/Mama's Toys.jpg, crop 130,60,1290,620, de-sheared k=0.036,
# x0.9 (refs/rare/mam_grid.png). Muzzle px 10, bore y 215, ~1020 px -> ~800 mm.
# Identity: long box upper housing with diagonal slat ribs and an open square muzzle, blue receiver with vents, a glass
# capsule tube under the barrel with a crackling cyan arc, cable run, silver rail strip, blue handguard with a rubber
# pad, pistol grip, transparent glowing magazine, rear block with a glowing coil window, box sight with long holo bars.
# Third-party marks replaced with original decals.
import os
GID, ASSETS, GLB = 'mam', 'assets_rare_mam', 'mam.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 215, 0.78
C0 = (-0.4, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(0.95, 1.25, 0.33), C0),
         'q_front_hi': (rel(1.0, 0.9, 0.72), C0), 'q_rear_hi': (rel(-1.05, 0.8, 0.75), C0),
         'q_front_low': (rel(1.0, -1.05, -0.4), C0), 'q_rear_right': (rel(-1.0, -1.1, 0.3), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.0), C0), 'under': (rel(0.0, 0.002, -2.0), C0)}
GROUPS = {'upper': ['Housing', 'Receiver', 'RearBlock', 'Sight', 'Decals'], 'lower': ['Handguard', 'Grip', 'Frame'],
          'attach': ['Tube', 'Mag', 'Trigger']}

def materials():
    base_materials()
    metals('mam', body='#1f4f9c', dark='#4c5056', seed=7100)
    M['steel'] = worn('mam_steel', '#b7bcc2', '#a6abb2', metal=1.0, rough=0.25, wear='#e2e5e8', wear_rough=0.12, edge=0.7, patch=0.2, scratch=0.4, dirt=0.25, seed=7108)
    M['holo'] = simple('mam_holo', '#5ff0ff', rough=0.2, emit='#40e0ff', alpha=0.4)
    M['clear'] = simple('mam_clear', '#9fb8c8', rough=0.05, transmission=1.0)

def build_housing():
    h = oloft('Housing', [(X(10), Z(172), Z(266), 10.5, 6, 5), (X(60), Z(172), Z(266), 10.5, 6, 5), (X(62), Z(165), Z(272), 18.0, 8, 7), (X(200), Z(165), Z(272), 18.0, 8, 7),
          (X(202), Z(162), Z(274), 20.5, 9, 8), (X(380), Z(162), Z(274), 20.5, 9, 8), (X(382), Z(158), Z(275), 22.5, 10, 8), (X(500), Z(156), Z(275), 22.5, 12, 11)], crown=0.7, sh=0.5)
    cut(h, box('mouth', X(40), X(0), -6.5, 6.5, Z(185), Z(252)))
    parts = [mat(bevel(h, 0.4, 1), M['gm'])]
    for sgn in (1, -1):
        for k in range(22):                                                                  # diagonal slats
            x = 40 + 20 * k
            hw = 10.5 if x + 15 < 60 else 18.0 if x + 15 < 200 else 20.5 if x + 15 < 380 else 22.5
            if x + 30 > 495: continue
            parts.append(kplate([(x + 22, 182), (x + 30, 182), (x + 8, 260), (x, 260)], sgn, hw, 2.6, M['an'], ch=1))
        parts.append(kplate([(205, 165), (490, 162), (490, 172), (205, 175)], sgn, 20.5, 1.4, M['steel'], ch=1))
        parts.append(kplate([(15, 174), (58, 174), (58, 178), (15, 178)], sgn, 10.5, 0.4, M['cyan'], ch=0))
    for (a, b, z, w) in ((20, 90, 150, 10), (580, 640, 148, 12)):
        parts.append(mat(bevel(box('tsq', X(b), X(a), -w, w, Z(z), Z(z + 12)), 2.0, 1), M['an']))
    return belt(belt(join('Housing', parts), Z(268), Z(271), 2.0), Z(200), Z(203), 1.5)

RECV = [(490, 165), (800, 160), (830, 175), (830, 300), (790, 330), (560, 330), (490, 290)]
def build_receiver():
    r = tprism('Receiver', cp(RECV, 8), 23.0, top=12, bot=12, ends=9)
    for (a, b, y0, y1) in ((540, 610, 228, 252), (620, 690, 228, 252), (720, 760, 222, 246), (770, 800, 222, 246)):
        pocket(r, [(a, y0), (b, y0), (b - 6, y1), (a + 6, y1)], 23.0, depth=3.5, ch=1.2)
    pocket(r, [(560, 262), (820, 258), (820, 295), (560, 298)], 23.0, depth=8.0, ch=2)          # cable channel
    parts = [mat(bevel(r, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        for (a, b, y0) in ((540, 610, 228), (620, 690, 228), (720, 760, 222), (770, 800, 222)):
            for k in range(3):
                parts.append(kplate([(a + 8, y0 + 5 + 6 * k), (b - 8, y0 + 5 + 6 * k), (b - 8, y0 + 7 + 6 * k), (a + 8, y0 + 7 + 6 * k)], sgn, 19.5, 2.0, M['an'], ch=0, bev=0.2))
        parts.append(kplate([(500, 180), (620, 178), (620, 188), (500, 190)], sgn, 23.0, 1.2, M['steel'], ch=1))
        parts.append(kplate([(680, 240), (700, 230), (712, 230), (692, 240)], sgn, 23.0, 0.6, M['decal'], ch=0))
        for x, y in ((505, 200), (505, 285), (815, 190), (815, 290)):
            parts.append(kpin((x, y), sgn, 23.0, 1.8, M['bare']))
    cab = []
    for k in range(4):
        y = -10 + 6.5 * k
        cab.append(rod(Vector((X(560), y, Z(275 + 4 * k))), Vector((X(820), y, Z(272 + 4 * k))), 2.4, M['body'] if k % 2 else M['an'], 8))
    parts.append(join('cab', cab))
    parts.append(mat(bevel(tprism('coup', cp([(730, 265), (790, 262), (790, 298), (730, 300)], 3), 17.0, top=3, bot=3, ends=2), 0.3, 1), M['gm']))
    for sgn in (1, -1):
        for x in (520, 700, 712):
            parts.append(kplate([(x, 192), (x + 7, 192), (x + 7, 222), (x, 222)], sgn, 23.0, 2.6, M['gm'], ch=1))
    return belt(join('Receiver', parts), Z(210), Z(213), 1.8)

def build_rear():
    r = tprism('RearBlock', cp([(820, 158), (1015, 152), (1032, 168), (1032, 300), (1015, 318), (940, 325), (830, 330)], 10), 33.0, top=11, bot=10, ends=9)
    through(r, [(950, 188), (1010, 186), (1012, 272), (950, 272)], ch=3)                       # coil window
    pocket(r, [(840, 180), (930, 178), (930, 300), (840, 300)], 33.0, depth=2.5, ch=3)
    parts = [mat(bevel(r, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(900, 178), (940, 176), (940, 220), (900, 222)], sgn, 33.0, 2.6, M['steel'], ch=2))
        parts.append(kplate([(845, 190), (895, 190), (895, 210), (845, 210)], sgn, 30.5, 2.0, M['an'], ch=1))
        for k in range(3):
            parts.append(kplate([(852 + 14 * k, 215), (862 + 14 * k, 215), (857 + 14 * k, 225)], sgn, 30.5, 1.0, M['an'], ch=0))
        parts.append(kplate([(940, 300), (1015, 296), (1015, 304), (940, 308)], sgn, 33.0, 1.4, M['gm'], ch=1))
    for sgn in (1, -1):
        for x in (836, 848, 1018):
            parts.append(kplate([(x, 230), (x + 7, 230), (x + 7, 290), (x, 290)], sgn, 33.0, 2.6, M['an'], ch=1))
    parts.append(mat(bevel(box('rtop', X(1015), X(820), -18, 18, Z(146), Z(158)), 2.2, 1), M['gm']))
    return belt(belt(join('RearBlock', parts), Z(240), Z(243), 2.0), Z(285), Z(288), 1.8)

def build_tube():
    t = lathe('Tube', [(X(20), 0), (X(20), 17), (X(28), 22), (X(40), 23), (X(555), 23), (X(555), 0)], 8, (0, 0))
    t.rotation_euler = (pi / 12, 0, 0); t.location.z = Z(330); bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); t.select_set(True); bpy.context.view_layer.objects.active = t
    bpy.ops.object.transform_apply(location=True, rotation=True)
    cut(t, cyl('in', (0, Z(330)), 20.5, X(30), X(560), 'X', 24))
    parts = [mat(t, M['clear'])]
    for x in (90, 170, 250, 330, 410, 490, 545):
        r = lathe('clamp', [(X(x), 0), (X(x), 24.5), (X(x + 3), 27), (X(x + 11), 27), (X(x + 14), 24.5), (X(x + 14), 0)], 8, (0, 0))
        r.rotation_euler = (pi / 12, 0, 0); r.location.z = Z(330); bpy.context.view_layer.update()
        bpy.ops.object.select_all(action='DESELECT'); r.select_set(True); bpy.context.view_layer.objects.active = r
        bpy.ops.object.transform_apply(location=True, rotation=True)
        cut(r, cyl('ci', (0, Z(330)), 22.5, X(x - 2), X(x + 16), 'X', 24))
        parts.append(mat(bevel(r, 0.3, 1), M['gm']))
    return join('Tube', parts)

def build_arcs():
    import random
    rnd = random.Random(7)
    out = []
    for lane in (-6, 6):
        pts = []
        for k in range(26):
            x = 40 + 20 * k
            pts.append(Vector((X(x), lane + rnd.uniform(-14, 14), Z(330) + rnd.uniform(-20, 20))))
        for a, b in zip(pts, pts[1:]):
            out.append(rod(a, b, 0.9, M['cyan'], 6))
    out.append(cyl('core', (0, Z(330)), 3.0, X(560), X(40), 'X', 12))
    for o in out: mat(o, M['cyan'])
    return join('GlowArcs', out)

def build_handguard():
    h = tprism('Handguard', cp([(245, 345), (560, 345), (560, 395), (510, 420), (330, 420), (290, 430), (255, 425)], 6), 12.0, top=8, bot=9, ends=7)
    pocket(h, [(350, 378), (505, 380), (495, 412), (360, 412)], 15.0, depth=3.0, ch=2)
    parts = [mat(bevel(h, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(355, 382), (500, 384), (492, 408), (365, 408)], sgn, 12.0, 2.2, M['rub'], ch=2))
        parts.append(kplate([(260, 360), (300, 360), (300, 415), (265, 415)], sgn, 15.0, 2.4, M['gm'], ch=2))
        for x, y in ((280, 400), (540, 360)):
            parts.append(kpin((x, y), sgn, 15.0, 1.8, M['bare']))
    for sgn in (1, -1):
        for x in (310, 330, 520, 540):
            parts.append(kplate([(x, 352), (x + 7, 352), (x + 7, 405), (x, 405)], sgn, 15.0, 2.6, M['an'], ch=1))
    return belt(join('Handguard', parts), Z(370), Z(373), 1.5)

def build_frame():
    f = tprism('Frame', cp([(520, 318), (800, 320), (800, 345), (730, 380), (560, 380), (540, 360)], 4), 16.0, top=7, bot=8, ends=5)
    through(f, [(610, 352), (700, 352), (690, 372), (620, 372)], ch=2)                          # trigger opening
    parts = [mat(bevel(f, 0.4, 1), M['gm'])]
    parts.append(mat(bevel(tprism('strip', cp([(520, 322), (800, 322), (800, 340), (520, 340)], 3), 17.5, top=3, bot=3, ends=2), 0.3, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(kplate([(650, 326), (675, 326), (675, 336), (650, 336)], sgn, 17.5, 0.6, M['an'], ch=0))
    parts.append(mat(bevel(tprism('strut', cp([(790, 330), (820, 320), (790, 480), (770, 480)], 2), 6.0, top=1, bot=1, ends=1), 0.3, 1), M['steel']))
    return join('Frame', parts)

GRIP = [(650, 345), (790, 340), (800, 380), (786, 440), (776, 500), (712, 506), (692, 440), (666, 380)]
def build_grip():
    g = tprism('Grip', smooth(PP(GRIP), 1), 14.0, top=0, bot=7, ends=7)
    parts = [mat(bevel(g, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(680, 385), (770, 378), (764, 470), (726, 490), (700, 440)], sgn, 14.0, 2.6, M['rub'], ch=3))
    return belt(join('Grip', parts), Z(420), Z(423), 1.5)

def build_mag():
    m = tprism('Mag', cp([(800, 318), (900, 318), (905, 500), (895, 520), (810, 520), (795, 500)], 6), 14.0, top=5, bot=5, ends=5)
    mat(bevel(m, 0.4, 1), M['clear'])
    base = mat(bevel(box('mbase', X(895), X(805), -15, 15, Z(512), Z(524)), 1.2, 1), M['an'])
    return join('Mag', [m, base])

def build_magglow():
    g = []
    for k in range(5):
        g.append(box('mc', X(885), X(815), -8, 8, Z(340 + 34 * k), Z(362 + 34 * k)))
    for o in g: mat(o, M['cyan'])
    return join('GlowMagCells', g)

def build_sight():
    b = tprism('Sight', cp([(620, 98), (735, 96), (748, 108), (748, 128), (735, 138), (620, 138)], 5), 15.0, top=5, bot=5, ends=5)
    parts = [mat(bevel(b, 0.4, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(655, 102), (715, 102), (715, 120), (655, 120)], sgn, 15.0, 0.8, M['an'], ch=1))
        parts.append(kplate([(720, 100), (732, 100), (742, 134), (730, 134)], sgn, 15.0, 1.4, M['body'], ch=0))
    for x in (680, 720):
        parts.append(mat(bevel(box('leg', X(x + 12), X(x), -6, 6, Z(138), Z(158)), 1.0, 1), M['an']))
    return join('Sight', parts)

def build_holo():
    a = tprism('hbar', cp([(45, 115), (620, 115), (620, 138), (45, 138)], 2), 0.6, top=0, bot=0, ends=0)
    b = tprism('hpan', cp([(520, 30), (600, 30), (630, 98), (630, 130), (520, 130)], 2), 0.6, top=0, bot=0, ends=0)
    for o in (a, b): mat(o, M['holo'])
    return join('GlowHolo', [a, b])

def build_coilglow():
    g = []
    for k in range(4):
        g.append(rod(Vector((X(955), 0, Z(198 + 20 * k))), Vector((X(1005), 0, Z(205 + 20 * k))), 3.0, M['cyan'], 8))
    return join('GlowCoil', g)

def build_all():
    materials()
    O = {}
    O['Housing'] = build_housing(); O['Receiver'] = build_receiver(); O['RearBlock'] = build_rear(); log('front')
    O['Tube'] = build_tube(); O['GlowArcs'] = build_arcs(); O['Handguard'] = build_handguard(); O['Frame'] = build_frame()
    O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['GlowMagCells'] = build_magglow()
    O['Sight'] = build_sight(); O['GlowHolo'] = build_holo(); O['GlowCoil'] = build_coilglow()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(668, 345), (680, 345), (686, 362), (680, 378), (672, 376), (675, 362)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('MAMA\'S TOYS', 44), lambda u, v, s=sgn: ((X(620) if s > 0 else X(770)) - s * u, s * 23.2, Z(200) + v)))
        d.append(place(text_mesh('MT-08 ARC', 28), lambda u, v, s=sgn: ((X(505) if s > 0 else X(600)) - s * u, s * 23.2, Z(214) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'MamasToys', dict(Decals='Receiver', GlowArcs='Housing', GlowHolo='Sight', GlowCoil='Receiver',
                                       GlowMagCells='Frame', Tube='Housing', Sight='Receiver', Housing='Receiver'),
                  {'Trigger': P3(674, 345), 'Mag': P3(850, 320)})

run(build_all, 'mam')
