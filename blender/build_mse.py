# MISSLE EAGLE rocket launcher (Rare Grade). Ref: Rare Grade/Missle Eagle.jpg, crop 90,60,1300,680, de-sheared k=0.055,
# x0.85 (refs/rare/mse_grid.png). Muzzle px 0, bore y 240, ~1020 px -> ~970 mm (perspective: the front is enlarged).
# Identity: faceted octagonal muzzle shroud, main 12-sided tube with long side windows showing glowing cyan coolant
# lines, stepped blue armour plates with white stripes, central ring block, octagonal rear cap with stripe bands,
# looped front grip and thumbhole rear grip on a lower frame, holo sight on a rail block. Third-party marks replaced.
import os
GID, ASSETS, GLB = 'mse', 'assets_rare_mse', 'mse.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 240, 0.95
C0 = (-0.48, 0, -0.1)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.2, 1.55, 0.42), C0),
         'q_front_hi': (rel(1.25, 1.12, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.95), C0),
         'q_front_low': (rel(1.25, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.4, 0.4), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.5), C0), 'under': (rel(0.0, 0.002, -2.5), C0)}
GROUPS = {'upper': ['Tube', 'Muzzle', 'Armor', 'Block', 'Sight', 'Decals'], 'lower': ['Frame', 'Foregrip', 'Grip'],
          'attach': ['Cap', 'Lines', 'Trigger']}

def materials():
    base_materials()
    metals('mse', body='#1d3f96', dark='#3e4247', seed=7200)
    M['white'] = worn('mse_white', '#d8dadc', '#c8cacc', metal=0.6, rough=0.35, wear='#8a8e93', wear_rough=0.3, edge=0.6, patch=0.2, scratch=0.3, dirt=0.25, seed=7208)
    M['holo'] = simple('mse_holo', '#5ff0ff', rough=0.2, emit='#40e0ff', alpha=0.45)

def poly_lathe(name, prof, seg, z):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); t.select_set(True); bpy.context.view_layer.objects.active = t
    bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_tube():
    t = poly_lathe('Tube', [(X(250), 0), (X(250), 40), (X(910), 40), (X(910), 0)], 12, Z(240))
    for sgn in (1, -1):
        cut(t, box('win', X(850), X(275), *sorted((sgn * 20, sgn * 60)), Z(218), Z(292)))
    parts = [mat(bevel(t, 0.5, 1), M['gm'])]
    for x0, x1 in ((840, 870), (885, 905)):
        parts.append(mat(bevel(poly_lathe('stripe', [(X(x0), 0), (X(x0), 41.5), (X(x1), 41.5), (X(x1), 0)], 12, Z(240)), 0.4, 1), M['white']))
    for sgn in (1, -1):
        for x in (275, 850):
            parts.append(mat(bevel(box('wf', X(x + 8), X(x - 8) if x == 850 else X(x), *sorted((sgn * 34, sgn * 42)), Z(212), Z(298)), 1.5, 1), M['an']))
    for x in (700, 740, 780, 820):
        parts.append(mat(bevel(poly_lathe('tr', [(X(x), 0), (X(x), 43), (X(x + 8), 43), (X(x + 8), 0)], 12, Z(240)), 0.4, 1), M['an']))
    return belt(join('Tube', parts), Z(212), Z(215), 1.5)

def build_muzzle():
    m = poly_lathe('Muzzle', [(X(0), 0), (X(0), 64), (X(10), 70), (X(100), 70), (X(108), 66), (X(250), 66), (X(300), 46), (X(300), 0)], 8, Z(240))
    cut(m, cyl('mouth', (0, Z(240)), 46.0, X(-5), X(200), 'X', 8))
    parts = [mat(bevel(m, 0.6, 1), M['body'])]
    parts.append(mat(bevel(poly_lathe('lip', [(X(-4), 0), (X(-4), 68), (X(14), 73), (X(20), 73), (X(20), 0)], 8, Z(240)), 0.5, 1), M['gm']))
    cut(parts[-1], cyl('mouth2', (0, Z(240)), 46.0, X(-10), X(30), 'X', 8))
    parts.append(mat(bevel(poly_lathe('band', [(X(100), 0), (X(100), 68), (X(112), 68), (X(112), 0)], 8, Z(240)), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(140, 205), (250, 205), (250, 210), (140, 210)], sgn, 61.0, 0.5, M['white'], ch=0))
    return join('Muzzle', parts)

def build_armor():
    up = tprism('Armor', cp([(160, 140), (300, 130), (470, 120), (660, 130), (690, 175), (660, 200), (300, 200), (260, 175)], 6), 44.0, top=14, bot=6, ends=10)
    parts = [mat(bevel(up, 0.5, 1), M['body'])]
    lo = tprism('lowarm', cp([(300, 290), (700, 290), (720, 330), (640, 345), (380, 345), (300, 320)], 6), 42.0, top=6, bot=13, ends=10)
    parts.append(mat(bevel(lo, 0.5, 1), M['body']))
    for sgn in (1, -1):
        parts.append(kplate([(240, 140), (290, 136), (330, 198), (290, 198)], sgn, 44.0, 2.2, M['white'], ch=2))
        parts.append(kplate([(480, 295), (520, 295), (550, 342), (510, 342)], sgn, 42.0, 2.2, M['white'], ch=2))
        parts.append(kplate([(470, 160), (530, 160), (530, 198), (470, 198)], sgn, 44.0, 3.2, M['gm'], ch=3))
        parts.append(kplate([(330, 150), (450, 140), (450, 160), (330, 168)], sgn, 44.0, 1.4, M['an'], ch=1))
        parts.append(kplate([(560, 300), (690, 300), (690, 320), (560, 320)], sgn, 42.0, 1.4, M['an'], ch=1))
        for x, y in ((200, 160), (640, 150), (330, 330), (690, 315)):
            parts.append(kpin((x, y), sgn, 44.0, 2.0, M['bare']))
    for sgn in (1, -1):
        for x in (350, 380, 410, 600, 625):
            parts.append(kplate([(x, 165), (x + 8, 165), (x + 8, 196), (x, 196)], sgn, 44.0, 2.6, M['an'], ch=1))
        for x in (330, 360, 420, 450, 640):
            parts.append(kplate([(x, 296), (x + 8, 296), (x + 8, 336), (x, 336)], sgn, 42.0, 2.6, M['an'], ch=1))
    for (a, b, z, w) in ((180, 300, 133, 30), (330, 460, 120, 26), (540, 640, 120, 18)):
        parts.append(mat(bevel(box('atop', X(b), X(a), -w, w, Z(z - 8), Z(z + 2)), 2.5, 1), M['gm']))
    return belt(belt(join('Armor', parts), Z(185), Z(188), 2.0), Z(310), Z(313), 2.0)

def build_block():
    b = tprism('Block', cp([(520, 190), (630, 190), (645, 205), (645, 300), (630, 315), (520, 315), (510, 300), (510, 205)], 8), 56.0, top=12, bot=12, ends=8)
    cut(b, cyl('bb', (0, Z(240)), 49.0, X(500), X(660), 'X', 24))
    pocket(b, [(530, 205), (620, 205), (620, 300), (530, 300)], 56.0, depth=4.0, ch=3)
    parts = [mat(bevel(b, 0.5, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(545, 215), (605, 215), (605, 290), (545, 290)], sgn, 52.0, 3.0, M['body'], ch=3))
        for y in (230, 270):
            parts.append(kpin((575, y), sgn, 55.0, 2.0, M['bare']))
    return belt(join('Block', parts), Z(250), Z(253), 2.0)

def build_cap():
    c = poly_lathe('Cap', [(X(900), 0), (X(900), 50), (X(910), 54), (X(1012), 54), (X(1020), 50), (X(1020), 0)], 8, Z(240))
    parts = [mat(bevel(c, 0.6, 1), M['body'])]
    parts.append(mat(bevel(poly_lathe('capring', [(X(990), 0), (X(990), 56), (X(1020), 56), (X(1020), 0)], 8, Z(240)), 0.5, 1), M['gm']))
    return join('Cap', parts)

def build_lines():
    out = []
    for sgn in (1, -1):
        for k, z in enumerate((232, 258)):
            out.append(rod(Vector((X(280), sgn * 28, Z(z))), Vector((X(520), sgn * 28, Z(z))), 5.0, M['cyan'], 10))
        import math
        for k, z in enumerate((236, 262)):
            pts = [Vector((X(660 + 12 * i), sgn * 28, Z(z) + 9 * math.sin(i * 0.9 + k))) for i in range(16)]
            for a, b in zip(pts, pts[1:]):
                out.append(rod(a, b, 3.5, M['cyan'], 8))
    for o in out: mat(o, M['cyan'])
    g = join('GlowLines', out)
    clamps = []
    for sgn in (1, -1):
        for x in (300, 390, 480):
            clamps.append(mat(bevel(box('lc', X(x + 10), X(x), *sorted((sgn * 22, sgn * 35)), Z(222), Z(270)), 1.0, 1), M['an']))
    return g, join('Lines', clamps)

FRAME = [(380, 338), (720, 330), (725, 372), (640, 420), (480, 420), (400, 380)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 6), 16.0, top=6, bot=6, ends=6)
    pocket(f, [(480, 350), (620, 348), (610, 400), (490, 400)], 16.0, depth=2.0, ch=3)
    parts = [mat(bevel(f, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(540, 352), (600, 352), (600, 398), (540, 398)], sgn, 14.0, 0.6, M['white'], ch=0))
        parts.append(kplate([(380, 345), (420, 342), (420, 370), (390, 372)], sgn, 16.0, 2.2, M['an'], ch=2))
    for sgn in (1, -1):
        for x in (440, 465, 630, 655):
            parts.append(kplate([(x, 360), (x + 7, 360), (x + 7, 400), (x, 400)], sgn, 16.0, 2.6, M['an'], ch=1))
    return belt(join('Frame', parts), Z(360), Z(363), 1.5)

FG = [(235, 355), (420, 345), (470, 380), (450, 540), (395, 548), (370, 460), (300, 420), (240, 410)]
G = [(620, 330), (820, 310), (812, 420), (730, 500), (670, 500), (630, 420)]
def build_grips():
    f = tprism('Foregrip', smooth(PP(FG), 1), 18.0, top=0, bot=8, ends=8)
    through(f, [(270, 370), (400, 365), (385, 400), (300, 404)], ch=3)
    fp = [mat(bevel(f, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        fp.append(kplate([(385, 420), (445, 400), (440, 520), (405, 530)], sgn, 18.0, 2.8, M['rub'], ch=3))
        fp.append(kplate([(240, 380), (265, 380), (265, 405), (245, 405)], sgn, 18.0, 2.0, M['an'], ch=1))
    fore = belt(join('Foregrip', fp), Z(440), Z(443), 1.5)
    g = tprism('Grip', smooth(PP(G), 1), 17.0, top=0, bot=8, ends=8)
    through(g, [(690, 335), (795, 330), (790, 410), (735, 470), (700, 430)], ch=4)
    gp = [mat(bevel(g, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        gp.append(kplate([(636, 400), (668, 400), (690, 490), (668, 492)], sgn, 17.0, 2.6, M['rub'], ch=2))
        gp.append(kplate([(795, 340), (815, 335), (810, 410), (790, 410)], sgn, 17.0, 2.4, M['gm'], ch=2))
    grip = belt(join('Grip', gp), Z(380), Z(383), 1.5)
    return fore, grip

def build_sight():
    s = tprism('Sight', cp([(545, 140), (560, 112), (600, 112), (610, 125), (650, 125), (660, 160), (545, 160)], 4), 14.0, top=4, bot=0, ends=3)
    parts = [mat(bevel(s, 0.4, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(570, 120), (595, 120), (595, 140), (570, 140)], sgn, 14.0, 2.0, M['gm'], ch=1))
    return join('Sight', parts)

def build_holo():
    p = tprism('GlowHolo', cp([(480, 42), (550, 42), (552, 118), (482, 120)], 2), 0.6, top=0, bot=0, ends=0)
    return mat(p, M['holo'])

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Muzzle'] = build_muzzle(); O['Armor'] = build_armor(); O['Block'] = build_block(); log('front')
    O['Cap'] = build_cap(); O['GlowLines'], O['Lines'] = build_lines(); O['Frame'] = build_frame()
    O['Foregrip'], O['Grip'] = build_grips(); O['Sight'] = build_sight(); O['GlowHolo'] = build_holo()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(655, 372), (668, 372), (674, 396), (666, 414), (658, 412), (662, 396)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('EAGLE M-7', 42), lambda u, v, s=sgn: ((X(690) if s > 0 else X(840)) - s * u, s * 38.8, Z(205) + v)))
        d.append(place(text_mesh('ME-7', 30), lambda u, v, s=sgn: ((X(480) if s > 0 else X(530)) - s * u, s * 47.4, Z(185) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'MissleEagle', dict(Decals='Tube', Muzzle='Tube', Armor='Tube', Block='Tube', GlowLines='Tube', Lines='Tube',
                                         GlowHolo='Sight', Sight='Armor', Cap='Tube'),
                  {'Trigger': P3(661, 372)})

run(build_all, 'mse')
