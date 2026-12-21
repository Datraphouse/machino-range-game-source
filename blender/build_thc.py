# THUNDERCATS big-bore launcher (Rare Grade). Ref: Rare Grade/Thundercats.jpg, crop 40,20,1070,860, sheared k=0.22, x0.85
# (refs/rare/thc_grid.png). Strong perspective in the ref; modelled at believable orthographic size.
# Muzzle px 5, bore y 390, ~865 px -> ~780 mm.
# v2 (fidelity pass): lofted faceted cat head (tapering snout, nose bridge, brow, jutting lower jaw, open mouth corners,
# big fangs, slit eyes, swept-back ears, layered mane plates), tall flip-up holo range card with reticle scale,
# grey top/bottom trim + grey vent ring + engraved panel seams on the body, finger-grooved foregrip and pistol grip.
import os
GID, ASSETS, GLB = 'thc', 'assets_rare_thc', 'thc.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 390, 0.9
C0 = (-0.39, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.0, 1.3, 0.36), C0),
         'q_front_hi': (rel(1.05, 0.95, 0.75), C0), 'q_rear_hi': (rel(-1.1, 0.85, 0.8), C0),
         'q_front_low': (rel(1.05, -1.1, -0.42), C0), 'q_rear_right': (rel(-1.05, -1.15, 0.35), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.0), C0), 'under': (rel(0.0, 0.002, -2.0), C0)}
GROUPS = {'upper': ['Head', 'Body', 'Sight', 'Decals'], 'lower': ['Foregrip', 'Grip', 'Stock', 'Trigger'],
          'attach': ['Bore', 'Rails', 'Ring']}

def materials():
    base_materials()
    metals('thc', body='#2b4fa8', dark='#33363c', seed=8200)
    M['steel'] = worn('thc_steel', '#8a9098', '#787e86', metal=1.0, rough=0.28, wear='#d0d4d8', wear_rough=0.12, edge=1.0, patch=0.3, scratch=0.6, dirt=0.4, seed=8208)
    M['white'] = simple('thc_white', '#dfe3e8', metal=0.3, rough=0.4)
    M['trim'] = worn('thc_trim', '#4a4f57', '#40454c', metal=1.0, rough=0.36, wear='#a4a9b0', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.5, dirt=0.5, seed=8212)

_kp = kplate
def kplate(pts_px, sgn, y0, t, m, **k):
    k.setdefault('bev', 2.0 if t >= 2.4 else 0.6)                    # outer plates get real chamfers (hull facets)
    return _kp(pts_px, sgn, y0, t, m, **k)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def tri(name, pts_px, hw, yc, m, ch=1.0, top=1.0):
    return mat(bevel(tprism(name, cp(pts_px, ch), hw, top=top, bot=0.5, ends=0.5, yc=yc), 0.3, 1), m)

# ---------------------------------------------------------------- cat head
def build_head():
    zb = Z(390)
    st = [(X(0), Z(292), Z(492), 42, 20, 20), (X(30), Z(266), Z(506), 52, 26, 24), (X(110), Z(244), Z(514), 58, 30, 26),
          (X(190), Z(252), Z(510), 60, 30, 26), (X(245), Z(286), Z(492), 54, 24, 22), (X(275), Z(312), Z(468), 46, 16, 16)]
    h = oloft('Head', st, crown=0.72, sh=0.5)
    cut(h, cyl('mouth', (0, zb), 47.0, X(-20), X(115), 'X', 12))
    for sgn in (1, -1):                                                                        # snarl: open mouth corners
        cut(h, _flat_prism('corner', PP([(-10, 372), (70, 380), (95, 392), (70, 404), (-10, 412)]), 'Y', *yy(sgn, 32, 90)))
    parts = [mat(bevel(h, 0.6, 1), M['steel'])]
    nose = oloft('nose', [(X(-8), Z(286), Z(312), 20, 6, 4), (X(40), Z(258), Z(286), 30, 9, 4), (X(140), Z(236), Z(262), 40, 10, 4)], crown=0.6, sh=0.4)
    parts.append(mat(bevel(nose, 0.5, 1), M['steel']))
    parts.append(mat(bevel(oloft('nosetip', [(X(-12), Z(292), Z(318), 16, 5, 5), (X(14), Z(290), Z(320), 18, 5, 5)], crown=0.7), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(tri('brow', [(85, 300), (175, 282), (185, 300), (100, 318)], 12.0, sgn * 44, M['steel'], ch=2, top=4))
    jaw = oloft('jaw', [(X(-14), Z(452), Z(488), 36, 4, 10), (X(30), Z(456), Z(510), 50, 4, 14), (X(120), Z(466), Z(518), 58, 4, 16)], crown=0.9, sh=0.5)
    parts.append(mat(bevel(jaw, 0.5, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(kplate([(40, 330), (100, 318), (120, 360), (95, 372), (45, 368)], sgn, 50.0, 7.0, M['steel'], ch=4))
        parts.append(kplate([(40, 410), (95, 412), (120, 425), (100, 450), (45, 452)], sgn, 50.0, 7.0, M['steel'], ch=4))
        parts.append(kplate([(125, 340), (210, 320), (240, 360), (230, 430), (130, 440)], sgn, 57.0, 8.0, M['steel'], ch=6))
        parts.append(kplate([(150, 360), (215, 350), (220, 410), (155, 420)], sgn, 65.0, 2.6, M['trim'], ch=3))
        parts.append(kplate([(110, 318), (170, 300), (172, 312), (118, 330)], sgn, 55.0, 3.0, M['gm'], ch=1))
        parts.append(kplate([(122, 318), (162, 306), (163, 313), (126, 323)], sgn, 57.6, 1.5, M['cyan'], ch=0.5))
        for k, (a, b) in enumerate(((228, 262), (248, 270), (266, 278))):
            parts.append(kplate([(a, 280 + 6 * k), (b, 292 + 6 * k), (b, 470 - 6 * k), (a, 485 - 6 * k)], sgn, 50.0 - 4 * k, 6.0, M['steel'] if k % 2 == 0 else M['trim'], ch=4))
        parts.append(tri('ear', [(150, 258), (205, 175), (230, 262)], 11.0, sgn * 40, M['steel'], ch=2, top=3))
        parts.append(tri('earin', [(168, 252), (204, 196), (218, 255)], 12.5, sgn * 40, M['gm'], ch=1))
    for sgn in (1, -1):
        parts.append(kplate([(60, 270), (140, 252), (150, 280), (70, 300)], sgn, 30.0, 14.0, M['trim'], ch=4))              # forehead plates
        parts.append(kplate([(130, 445), (215, 438), (225, 470), (140, 495)], sgn, 50.0, 8.0, M['steel'], ch=5))            # jowl
        parts.append(kplate([(190, 270), (240, 285), (240, 330), (200, 320)], sgn, 46.0, 7.0, M['trim'], ch=4))             # temple
    # faceted silhouette (ref: layered crown ridges, swept mane spikes, jaw spikes)
    for yc in (24, -24):
        parts.append(tri('crown', [(30, 285), (85, 250), (120, 262)], 9.0, yc, M['trim'], ch=1.5))
        parts.append(tri('crown', [(95, 252), (160, 238), (175, 258)], 9.0, yc, M['trim'], ch=1.5))
    for yc in (44, -44):
        parts.append(tri('mane', [(225, 262), (300, 248), (262, 305)], 7.0, yc, M['trim'], ch=1.5))
        parts.append(tri('mane', [(238, 318), (318, 322), (258, 368)], 7.0, yc, M['trim'], ch=1.5))
        parts.append(tri('mane', [(236, 418), (312, 448), (250, 470)], 7.0, yc, M['trim'], ch=1.5))
    for yc in (34, -34):
        parts.append(tri('jaw', [(120, 505), (190, 510), (140, 545)], 8.0, yc, M['trim'], ch=1.5))
        parts.append(tri('jaw', [(40, 490), (100, 500), (60, 530)], 7.0, yc, M['trim'], ch=1.5))
    for sgn in (1, -1):
        parts.append(kplate([(20, 300), (70, 290), (80, 330), (30, 338)], sgn, 40.0, 6.0, M['trim'], ch=3))
        parts.append(kplate([(150, 395), (210, 385), (230, 420), (160, 432)], sgn, 55.0, 6.0, M['trim'], ch=3))
    for y, ln, w in ((-30, 30, 7), (30, 30, 7), (-14, 13, 4), (-4, 11, 4), (6, 11, 4), (16, 13, 4)):
        parts.append(tri('fang', [(2, 344), (2 + w * 2, 344), (2 + w, 344 + ln)], 3.2, y, M['bare'], ch=0.6))
    for y in (-26, 26):
        parts.append(tri('lfang', [(-6, 452), (8, 452), (1, 428)], 3.2, y, M['bare'], ch=0.6))
    for y in (-12, 0, 12):
        parts.append(tri('linc', [(-4, 452), (4, 452), (0, 442)], 2.6, y, M['bare'], ch=0.4))
    return join('Head', parts)

def build_bore():
    zb = Z(390)
    t = plathe('Bore', [(X(15), 0), (X(15), 47), (X(170), 47), (X(170), 0)], 12, zb)
    cut(t, plathe('bin', [(X(0), 0), (X(0), 40), (X(160), 40), (X(160), 0)], 12, zb))
    parts = [mat(bevel(t, 0.3, 1), M['an'])]
    for k in range(10):
        x = 20 + 14 * k
        parts.append(mat(plathe('rifl', [(X(x), 0), (X(x), 41), (X(x + 4), 41), (X(x + 4), 0)], 12, zb), M['gm']))
    parts.append(mat(bevel(plathe('bring', [(X(25), 0), (X(25), 50), (X(42), 50), (X(42), 0)], 12, zb), 0.4, 1), M['steel']))
    return join('Bore', parts)

BODY = [(240, 300), (560, 285), (760, 300), (770, 470), (700, 490), (320, 505), (245, 495)]
def build_body():
    b = tprism('Body', cp(BODY, 10), 44.0, top=26, bot=22, ends=10)
    through(b, [(420, 365), (600, 360), (600, 410), (420, 415)], ch=4)
    pocket(b, [(640, 330), (750, 330), (750, 460), (640, 465)], 44.0, depth=3.0, ch=3)
    for sgn in (1, -1):
        kgroove(b, [(300, 300), (285, 500)], sgn, 44.0)
        kgroove(b, [(470, 292), (470, 362)], sgn, 44.0)
        kgroove(b, [(470, 418), (455, 505)], sgn, 44.0)
        kgroove(b, [(250, 430), (545, 425)], sgn, 44.0)
        kgroove(b, [(632, 300), (632, 490)], sgn, 44.0)
        kgroove(b, [(700, 300), (700, 330)], sgn, 44.0)
    parts = [mat(bevel(b, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        for k in range(3):
            parts.append(kplate([(330 + 30 * k, 305), (350 + 30 * k, 305), (320 + 30 * k, 360), (300 + 30 * k, 360)], sgn, 44.0, 1.4, M['white'], ch=1))
            parts.append(kplate([(345 + 25 * k, 440), (360 + 25 * k, 440), (340 + 25 * k, 480), (325 + 25 * k, 480)], sgn, 44.0, 1.4, M['white'], ch=1))
        parts.append(kplate([(650, 345), (735, 342), (735, 452), (655, 455)], sgn, 41.0, 2.0, M['gm'], ch=2))
        parts.append(kplate([(262, 322), (545, 314), (545, 326), (264, 334)], sgn, 44.0, 2.6, M['trim'], ch=1.5))
        parts.append(kplate([(640, 322), (750, 326), (750, 336), (640, 333)], sgn, 44.0, 2.6, M['trim'], ch=1.5))
        parts.append(kplate([(290, 462), (545, 458), (545, 472), (295, 476)], sgn, 44.0, 2.6, M['trim'], ch=1.5))
        parts.append(kplate([(255, 330), (290, 325), (290, 420), (258, 420)], sgn, 44.0, 2.4, M['trim'], ch=2))
        for k in range(5):
            parts.append(kplate([(480 + 13 * k, 445), (488 + 13 * k, 445), (478 + 13 * k, 474), (470 + 13 * k, 474)], sgn, 41.6, 2.0, M['an'], ch=0))
        for x, y in ((262, 340), (262, 405), (755, 320), (690, 480)):
            parts.append(kpin((x, y), sgn, 44.0, 2.6, M['bare']))
    return belt(join('Body', parts), Z(420), Z(423), 1.5)

def build_ring():
    r = tprism('Ring', cp([(552, 282), (632, 286), (632, 492), (552, 496)], 6), 47.0, top=26, bot=22, ends=5)
    for k in range(4):
        through(r, [(562 + 16 * k, 312), (571 + 16 * k, 312), (571 + 16 * k, 352), (562 + 16 * k, 352)], ch=1.5)
        through(r, [(560 + 16 * k, 430), (569 + 16 * k, 430), (569 + 16 * k, 470), (560 + 16 * k, 470)], ch=1.5)
    parts = [mat(bevel(r, 0.5, 1), M['trim'])]
    for sgn in (1, -1):
        parts.append(kplate([(552, 360), (632, 360), (632, 420), (552, 420)], sgn, 47.0, 1.6, M['gm'], ch=1))
    return join('Ring', parts)

def build_rails():
    out = []
    for sgn in (1, -1):
        for (a, b) in ((290, 410), (480, 550)):
            out.append(kplate([(a, 375), (b, 375), (b, 415), (a, 415)], sgn, 44.0, 6.0, M['an'], ch=2))
            for x in range(a + 10, b - 5, 16):
                out.append(kplate([(x, 372), (x + 8, 372), (x + 8, 418), (x, 418)], sgn, 50.0, 2.0, M['an'], ch=1))
            out.append(kpin((a + 8, 395), sgn, 50.0, 3.0, M['bare']))
    t = tprism('Rails', cp([(300, 278), (700, 285), (700, 300), (300, 300)], 2), 14.0, top=3, bot=0, ends=2)
    out.append(mat(bevel(t, 0.3, 1), M['an']))
    for k in range(22):
        x = 310 + 18 * k
        out.append(mat(bevel(box('rt', X(x + 9), X(x), -14, 14, Z(272), Z(280)), 1.5, 1), M['an']))
    out.append(mat(bevel(box('lrail', X(620), X(290), -18, 18, Z(505), Z(520)), 1.5, 1), M['an']))
    for k in range(18):
        x = 300 + 18 * k
        out.append(mat(bevel(box('lrt', X(x + 9), X(x), -18, 18, Z(520), Z(526)), 1.0, 1), M['an']))
    return join('Rails', out)

def build_wires():
    out = []
    for k, y in enumerate((-20, -6, 8, 22)):
        pts = [(X(425), y, Z(395 - 4 * k)), (X(470), y, Z(385 + 5 * k)), (X(520), y, Z(395)), (X(560), y, Z(380 + 4 * k)), (X(598), y, Z(390))]
        for a, b in zip(pts, pts[1:]):
            out.append(rod(Vector(a), Vector(b), 2.8, M['cyan'], 6))
    return join('GlowWires', out)

def build_sight():
    parts = [mat(bevel(box('sbase', X(470), X(345), -24, 24, Z(255), Z(282)), 2.0, 1), M['an'])]
    parts.append(mat(bevel(box('sblock', X(520), X(470), -18, 18, Z(262), Z(282)), 1.5, 1), M['body']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('spost', X(456), X(444), *sorted((sgn * 18, sgn * 27)), Z(140), Z(258)), 1.0, 1), M['an']))
        parts.append(mat(bevel(box('spost2', X(366), X(354), *sorted((sgn * 18, sgn * 27)), Z(150), Z(258)), 1.0, 1), M['an']))
        parts.append(kpin((430, 262), sgn, 24.0, 5.0, M['gm']))
        parts.append(kpin((380, 262), sgn, 24.0, 3.5, M['bare']))
    parts.append(mat(bevel(box('sframe', X(446), X(364), -1.6, 1.6, Z(218), Z(226)), 0.4, 1), M['an']))
    marks = [box('rl', X(408), X(406), -1.4, 1.4, Z(100), Z(212))]
    for k in range(9):
        z = 105 + 12 * k; w = 14 if k % 2 == 0 else 8
        marks.append(box('rt', X(407 + w), X(407 - w), -1.4, 1.4, Z(z), Z(z + 1.6)))
    for x in (372, 438):
        marks.append(box('rc', X(x + 1), X(x - 1), -1.4, 1.4, Z(102), Z(210)))
    parts.append(mat(join('Reticle', marks), M['white']))
    glow = mat(box('GlowHolo', X(445), X(365), -0.8, 0.8, Z(92), Z(222)), M['cyan'])
    return join('Sight', parts), glow

FG = [(338, 516), (440, 516), (438, 560), (432, 700), (446, 712), (330, 714), (338, 700), (326, 680), (342, 662), (326, 642),
      (342, 622), (326, 602), (342, 582), (330, 562)]
def build_foregrip():
    g = tprism('Foregrip', cp(FG, 4), 22.0, top=8, bot=14, ends=8)
    parts = [mat(bevel(g, 0.4, 1), M['body'])]
    parts.append(mat(bevel(box('fgmount', X(452), X(325), -24, 24, Z(506), Z(522)), 1.5, 1), M['an']))
    for sgn in (1, -1):
        for k in range(4):
            y0 = 566 + 20 * k
            parts.append(kplate([(346, y0), (392, y0), (392, y0 + 15), (348, y0 + 15)], sgn, 22.0, 2.4, M['rub'], ch=2))
        parts.append(kplate([(346, 646), (392, 646), (392, 698), (348, 698)], sgn, 22.0, 2.4, M['rub'], ch=3))
        for k in range(8):
            parts.append(kplate([(402, 548 + 18 * k), (430, 548 + 18 * k), (430, 558 + 18 * k), (402, 558 + 18 * k)], sgn, 22.0, 2.2, M['an'], ch=1))
        parts.append(kpin((388, 532), sgn, 22.0, 3.0, M['bare']))
    return join('Foregrip', parts)

GRIP = [(648, 482), (722, 478), (742, 530), (760, 590), (760, 625), (742, 648), (690, 646), (688, 625), (674, 610),
        (680, 590), (666, 574), (672, 554), (658, 538), (662, 515)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 4), 18.0, top=6, bot=7, ends=6)
    parts = [mat(bevel(g, 0.4, 1), M['body'])]
    parts.append(mat(bevel(tprism('guard', cp([(598, 478), (660, 482), (666, 536), (640, 545), (612, 532)], 3), 8.0, top=2, bot=2, ends=2), 0.3, 1), M['an']))
    parts.append(mat(bevel(tprism('gbase', cp([(686, 636), (762, 618), (764, 640), (744, 656), (686, 652)], 3), 20.0, top=3, bot=4, ends=3), 0.3, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(708, 520), (734, 515), (752, 606), (722, 620), (704, 575)], sgn, 18.0, 2.4, M['rub'], ch=3))
        parts.append(kplate([(726, 486), (740, 486), (742, 500), (728, 502)], sgn, 18.0, 2.0, M['gm'], ch=1))
    return join('Grip', parts)

STOCK = [(760, 315), (850, 318), (868, 330), (868, 495), (835, 498), (820, 420), (790, 440), (770, 470)]
def build_stock():
    s = tprism('Stock', cp(STOCK, 8), 24.0, top=15, bot=15, ends=10)
    through(s, [(790, 360), (825, 360), (820, 400), (795, 410)], ch=3)
    parts = [mat(bevel(s, 0.4, 1), M['body'])]
    parts.append(mat(bevel(tprism('pad', cp([(855, 320), (875, 325), (875, 500), (855, 500)], 4), 26.0, top=12, bot=12, ends=5), 0.3, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(790, 330), (845, 330), (845, 350), (790, 350)], sgn, 24.0, 2.0, M['white'], ch=1))
        parts.append(kplate([(770, 440), (812, 415), (835, 490), (800, 492)], sgn, 24.0, 2.0, M['trim'], ch=2))
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Head'] = build_head(); O['Bore'] = build_bore(); O['Body'] = build_body(); O['Ring'] = build_ring(); O['Rails'] = build_rails(); log('front')
    O['GlowWires'] = build_wires(); O['Sight'], O['GlowHolo'] = build_sight(); O['Foregrip'] = build_foregrip(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(622, 485), (634, 485), (638, 505), (630, 522), (624, 520), (627, 504)]), 1), 'Y', -2.4, 2.4), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('TC-09', 30), lambda u, v, s=sgn: ((X(470) if s > 0 else X(545)) - s * u, s * 44.2, Z(330) + v)))
        d.append(place(text_mesh('THUNDER', 22), lambda u, v, s=sgn: ((X(655) if s > 0 else X(735)) - s * u, s * 44.2, Z(318) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Thundercats', dict(Decals='Body', Head='Body', Bore='Body', Ring='Body', Rails='Body', GlowWires='Body', Sight='Body', GlowHolo='Body',
                                          Foregrip='Body', Grip='Body', Stock='Body'),
                  {'Trigger': P3(627, 485)})

for _f in ('rdrum_kit.py', 'rd_thc.py'): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), _f), encoding='utf8').read())
run(build_all, 'thc')
