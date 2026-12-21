# KABLEW revolving grenade launcher (Rare Grade). Ref: Rare Grade/Kablew.jpg, crop 80,90,1290,670, x0.9
# (refs/rare/kbl_grid.png). Muzzle px 5, bore y 225, ~1080 px -> ~750 mm.
# Identity: fat blue barrel with etched lines, slotted barrel housing with cyan vents and a top rail, huge revolving drum
# with see-through windows (rounds inside) and cyan seams, blue receiver, holographic range panel on a bridge mount,
# angled foregrip, pistol grip, black stock with button pad and sling loop. Third-party marks replaced with KBL decals.
import os
GID, ASSETS, GLB = 'kbl', 'assets_rare_kbl', 'kbl.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 225, 0.70
C0 = (-0.38, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(0.9, 1.25, 0.32), C0),
         'q_front_hi': (rel(1.0, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.05, 0.8, 0.75), C0),
         'q_front_low': (rel(1.0, -1.05, -0.4), C0), 'q_rear_right': (rel(-1.0, -1.1, 0.3), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.0), C0), 'under': (rel(0.0, 0.002, -2.0), C0)}
GROUPS = {'upper': ['Barrel', 'Housing', 'Receiver', 'Mount', 'Decals'], 'lower': ['Stock', 'Grip', 'Foregrip'],
          'attach': ['Drum', 'Ammo', 'Trigger']}

def materials():
    base_materials()
    metals('kbl', body='#22365e', dark='#1f2226', seed=6700)
    M['steel'] = worn('kbl_steel', '#6e7378', '#5e6368', metal=1.0, rough=0.32, wear='#b8bcc2', wear_rough=0.15, edge=0.9, patch=0.25, scratch=0.5, dirt=0.35, seed=6708)
    M['round'] = worn('kbl_round', '#2b4f9a', '#244482', metal=0.9, rough=0.3, wear='#8fa8d8', wear_rough=0.2, edge=0.6, patch=0.2, scratch=0.3, dirt=0.2, seed=6709)

def build_barrel():
    b = lathe('Barrel', [(X(5), 0), (X(5), 30), (X(12), 32), (X(60), 32), (X(64), 30.5), (X(200), 30.5), (X(204), 32), (X(212), 32),
                         (X(216), 30.5), (X(300), 30.5), (X(300), 0)], 32, (0, Z(225)))
    cut(b, cyl('bore', (0, Z(225)), 24.0, X(0), X(80), 'X', 32))
    parts = [mat(bevel(b, 0.4, 1), M['body'])]
    for x in (60, 130, 205):
        parts.append(mat(bevel(lathe('collar', [(X(x), 0), (X(x), 31.5), (X(x + 3), 33), (X(x + 9), 33), (X(x + 12), 31.5), (X(x + 12), 0)], 32, (0, Z(225))), 0.3, 1), M['an']))
    return join('Barrel', parts)

def build_housing():
    h = tprism('Housing', cp([(260, 170), (440, 160), (450, 300), (380, 330), (340, 300), (260, 260)], 6), 28.0, top=9, bot=8, ends=8)
    for k in range(4):
        x = 280 + 36 * k
        pocket(h, [(x, 177), (x + 24, 177), (x + 24, 186), (x, 186)], 28.0, depth=3.0, ch=1)
    pocket(h, [(290, 200), (420, 200), (420, 225), (290, 225)], 28.0, depth=2.0, ch=2)
    parts = [mat(bevel(h, 0.4, 1), M['body'])]
    rail = tprism('rail', cp([(160, 140), (450, 140), (450, 158), (160, 158)], 2), 10.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(rail, 0.3, 1), M['an']))
    for k in range(18):
        x = 168 + 15.5 * k
        parts.append(mat(bevel(box('rt', X(x + 8), X(x), -10.5, 10.5, Z(134), Z(141)), 0.4, 1), M['an']))
    for sgn in (1, -1):
        for k in range(4):
            x = 280 + 36 * k
            parts.append(kplate([(x + 3, 179), (x + 21, 179), (x + 21, 184), (x + 3, 184)], sgn, 25.0, 0.5, M['cyan'], ch=0))
        parts.append(kplate([(290, 204), (410, 204), (410, 222), (290, 222)], sgn, 26.0, 3.0, M['an'], ch=2))
        for k in range(5):
            parts.append(kplate([(298 + 22 * k, 206), (306 + 22 * k, 206), (306 + 22 * k, 220), (298 + 22 * k, 220)], sgn, 29.0, 1.6, M['gm'], ch=0, bev=0.3))
        parts.append(kplate([(350, 240), (400, 240), (400, 252), (350, 252)], sgn, 28.0, 2.0, M['gm'], ch=1))
        for x, y in ((270, 190), (430, 175), (430, 280)):
            parts.append(kpin((x, y), sgn, 28.0, 1.8, M['bare']))
    return belt(belt(join('Housing', parts), Z(195), Z(198), 2.0), Z(262), Z(266), 2.0)

def build_drum():
    d = lathe('Drum', [(X(445), 0), (X(445), 70), (X(452), 82), (X(462), 87), (X(630), 87), (X(642), 80), (X(650), 68), (X(650), 0)], 36, (0, Z(255)))
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6
        g = box('win', X(612), X(482), -14, 14, 60, 100); g.rotation_euler = (a, 0, 0)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); g.select_set(True)
        bpy.context.view_layer.objects.active = g; bpy.ops.object.transform_apply(rotation=True)
        g.location.z = Z(255); cut(d, g)
    cut(d, cyl('core', (0, Z(255)), 72.0, X(470), X(625), 'X', 36))
    parts = [mat(bevel(d, 0.4, 1), M['gm'])]
    for x in (452, 642):
        parts.append(mat(bevel(lathe('ring', [(X(x), 60), (X(x), 88), (X(x - 6), 89), (X(x - 6), 60)], 36, (0, Z(255))), 0.3, 1), M['body']))
    parts.append(mat(cyl('axle', (0, Z(255)), 14.0, X(440), X(656), 'X', 20), M['steel']))
    return join('Drum', parts)

def build_rounds():
    r = []
    for k in range(6):
        a = 2 * pi * k / 6
        c = (52 * cos(a), Z(255) + 52 * sin(a))
        r.append(lathe('rnd', [(X(615), 0), (X(615), 15), (X(600), 19), (X(490), 19), (X(482), 16), (X(476), 8), (X(474), 0)], 16, c))
    for o in r: mat(o, M['round'])
    return join('Ammo', r)

def build_glow():
    g = []
    for sgn in (1, -1):
        for x in (462, 630):
            g.append(box('gs', X(x + 4), X(x), *sorted((sgn * 80, sgn * 86)), Z(300), Z(210)))
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6
        g.append(cyl('ge', (86 * cos(a + 0.18), Z(255) + 86 * sin(a + 0.18)), 1.4, X(610), X(484), 'X', 8))
    for o in g: mat(o, M['cyan'])
    return join('GlowSeams', g)

def build_receiver():
    r = oloft('Receiver', [(X(640), Z(120), Z(330), 24.0, 7, 6), (X(700), Z(108), Z(330), 25.0, 8, 6), (X(780), Z(104), Z(300), 22.0, 8, 6),
                           (X(860), Z(104), Z(250), 20.0, 7, 6), (X(870), Z(110), Z(240), 18.0, 6, 5)], crown=0.7, sh=0.5)
    pocket(r, [(660, 130), (760, 130), (760, 150), (660, 150)], 22.0, depth=6.0, ch=1.5)
    pocket(r, [(700, 170), (820, 170), (820, 240), (700, 240)], 22.0, depth=2.0, ch=3)
    parts = [mat(bevel(r, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(705, 175), (815, 175), (815, 235), (705, 235)], sgn, 20.0, 2.6, M['an'], ch=3))
        parts.append(mat(bevel(cyl('emb', (sgn * 23.5, Z(185)), 9.0, X(760), X(740), 'Y', 18), 0.3, 1), M['gm'])) if False else None
        parts.append(kplate([(740, 176), (765, 176), (765, 200), (740, 200)], sgn, 22.6, 1.4, M['steel'], ch=2))
        for k in range(3):
            parts.append(kplate([(745 + 14 * k, 216), (754 + 14 * k, 216), (754 + 14 * k, 224), (745 + 14 * k, 224)], sgn, 23.0, 0.6, M['cyan'], ch=0))
        for k in range(5):
            parts.append(kplate([(664 + 18 * k, 300), (672 + 18 * k, 300), (672 + 18 * k, 326), (664 + 18 * k, 326)], sgn, 24.0, 2.6, M['an'], ch=1))
        for x, y in ((650, 130), (850, 120), (690, 315), (800, 185)):
            parts.append(kpin((x, y), sgn, 22.0, 1.8, M['bare']))
    for k in range(10):
        x = 690 + 15 * k
        parts.append(mat(bevel(box('rr', X(x + 8), X(x), -9, 9, Z(98), Z(106)), 0.4, 1), M['an']))
    return belt(belt(join('Receiver', parts), Z(160), Z(163), 2.0), Z(280), Z(284), 2.0)

def build_mount():
    m = tprism('Mount', cp([(420, 100), (620, 100), (632, 112), (620, 122), (420, 122), (410, 112)], 4), 30.0, top=5, bot=3, ends=4)
    through(m, [(440, 106), (600, 106), (600, 116), (440, 116)], ch=1)
    parts = [mat(bevel(m, 0.4, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(tprism('leg', cp([(430, 118), (450, 118), (470, 160), (450, 160)], 2), 4.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])) if False else None
        for x in (440, 600):
            parts.append(mat(bevel(box('clamp', X(x + 14), X(x), *sorted((sgn * 26, sgn * 34)), Z(170), Z(118)), 0.6, 1), M['steel']))
    return join('Mount', parts)

def build_holo():
    # thin vertical panel standing on the mount, tilted back
    pts = [(430, 5), (560, 5), (600, 100), (430, 100)]
    p = tprism('GlowHolo', cp(pts, 2), 0.6, top=0, bot=0, ends=0)
    return mat(p, M['holo'] if 'holo' in M else M['cyan'])

def build_stock():
    s = tprism('Stock', cp([(830, 165), (880, 150), (1070, 150), (1085, 170), (1085, 370), (1060, 385), (980, 380), (920, 300), (870, 260), (830, 240)], 10), 20.0, top=9, bot=9, ends=8)
    pocket(s, [(960, 185), (1060, 185), (1060, 340), (970, 340), (950, 270)], 20.0, depth=2.5, ch=4)
    parts = [mat(bevel(s, 0.6, 1), M['rub'])]
    parts.append(mat(bevel(box('pad', X(1094), X(1084), -17, 17, Z(160), Z(376)), 0.8, 1), M['an']))
    for sgn in (1, -1):
        for k in range(3):
            y = 205
            parts.append(kplate([(970 + 32 * k, y), (996 + 32 * k, y), (996 + 32 * k, y + 50), (970 + 32 * k, y + 50)], sgn, 17.5, 3.6, M['an'], ch=3))
            parts.append(kplate([(980 + 32 * k, y + 14), (986 + 32 * k, y + 14), (986 + 32 * k, y + 36), (980 + 32 * k, y + 36)], sgn, 21.1, 0.6, M['cyan'], ch=0))
        parts.append(kplate([(840, 175), (900, 165), (920, 200), (870, 240), (840, 230)], sgn, 20.0, 2.0, M['an'], ch=3))
    lp = tprism('loop', cp([(975, 355), (1040, 362), (1036, 384), (985, 380)], 6), 2.5, top=0, bot=0, ends=0)
    through(lp, [(984, 362), (1030, 368), (1028, 378), (990, 375)], ch=0)
    parts.append(mat(lp, M['steel']))
    return belt(belt(join('Stock', parts), Z(180), Z(184), 2.0), Z(350), Z(354), 2.0)

GRIP = [(720, 300), (790, 290), (830, 330), (830, 400), (800, 425), (765, 420), (750, 360)]
FGRIP = [(150, 250), (300, 250), (310, 300), (280, 330), (340, 440), (330, 480), (290, 508), (262, 500), (220, 420), (200, 360), (160, 330)]
def build_grips():
    out = []
    for nm, pts, hw in (('Grip', GRIP, 15.0), ('Foregrip', FGRIP, 16.0)):
        g = tprism(nm, smooth(PP(pts), 1), hw, top=0, bot=7, ends=7)
        parts = [mat(bevel(g, 0.6, 1), M['rub'])]
        ys = [p[1] for p in pts]; y0, y1 = min(ys) + 40, max(ys) - 20
        xs = [p[0] for p in pts]; xm = sum(xs) / len(xs)
        for sgn in (1, -1):
            for k in range(5):
                y = y0 + (y1 - y0) * k / 5
                parts.append(kplate([(xm - 22, y), (xm + 22, y - 6), (xm + 22, y + 3), (xm - 22, y + 9)], sgn, hw - 0.5, 2.4, M['an'], ch=1))
        out.append(belt(join(nm, parts), Z(y0 - 10), Z(y0 - 6), 2.0))
    return out

def build_all():
    materials()
    if 'holo' not in M:
        M['holo'] = simple('kbl_holo', '#5ff0ff', rough=0.2, emit='#40e0ff', alpha=0.45)
    O = {}
    O['Barrel'] = build_barrel(); O['Housing'] = build_housing(); O['Drum'] = build_drum(); O['Ammo'] = build_rounds()
    O['GlowSeams'] = build_glow(); log('front')
    for k in ('Drum', 'Ammo', 'GlowSeams'):
        o = O[k]; o.scale.y = 1.0
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    O['Receiver'] = build_receiver(); O['Mount'] = build_mount(); O['GlowHolo'] = build_holo()
    O['Stock'] = build_stock(); O['Grip'], O['Foregrip'] = build_grips()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(700, 300), (712, 300), (716, 330), (708, 350), (700, 348), (704, 330)]), 1), 'Y', -3.0, 3.0), 0.3, 1), M['bare'])
    O['Guard'] = mat(bevel(tprism('Guard', cp([(670, 290), (730, 290), (730, 300), (690, 360), (670, 360)], 3), 6.0, top=1, bot=1, ends=1), 0.3, 1), M['gm'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('KBL MK IV', 40), lambda u, v, s=sgn: ((X(760) if s > 0 else X(860)) - s * u, s * 22.4, Z(130) + v)))
        d.append(place(text_mesh('KABLEW', 46), lambda u, v, s=sgn: ((X(965) if s > 0 else X(1075)) - s * u, s * 20.2, Z(178) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Kablew', dict(Decals='Receiver', Mount='Receiver', GlowHolo='Mount', GlowSeams='Barrel', Guard='Receiver',
                                    Housing='Barrel'),
                  {'Trigger': P3(706, 300), 'Drum': P3(548, 255), 'Ammo': P3(548, 255)})

for _f in ('rdrum_kit.py', 'rd_kbl.py'): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), _f), encoding='utf8').read())
run(build_all, 'kbl')
