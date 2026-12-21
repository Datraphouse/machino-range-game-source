# LAZZER BLAZZER energy carbine (Rare Grade). Ref: Rare Grade/Lazzer Blazzer.jpg, crop 0,30,1125,800, x0.95
# (refs/rare/lzb_grid.png). Muzzle px 10, bore y 300, ~1060 px -> ~600 mm.
# Identity: stepped knurled emitter muzzle, blue receiver with four glass cell windows (cyan coils) and a vertical fin
# stack, long grey top rail frame with an under-rod, knurled focus tube, grey lower chassis sweeping down into a strut,
# pistol grip, big battery pack under the rear with cyan cells, skeleton stock tube with pad, holo sight on a riser.
import os
GID, ASSETS, GLB = 'lzb', 'assets_rare_lzb', 'lzb.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 300, 0.56
C0 = (-0.3, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.6, 0.0), C0), 'hero': (rel(0.75, 1.0, 0.27), C0),
         'q_front_hi': (rel(0.8, 0.72, 0.6), C0), 'q_rear_hi': (rel(-0.85, 0.65, 0.62), C0),
         'q_front_low': (rel(0.8, -0.85, -0.33), C0), 'q_rear_right': (rel(-0.8, -0.9, 0.25), C0),
         'front': (rel(1.6, 0.0, 0.0), C0), 'rear': (rel(-1.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 1.6), C0), 'under': (rel(0.0, 0.002, -1.6), C0)}
GROUPS = {'upper': ['Muzzle', 'Receiver', 'Rail', 'Focus', 'Mount', 'Decals'], 'lower': ['Chassis', 'Grip', 'Battery', 'Stock'],
          'attach': ['Cells', 'Trigger']}

def materials():
    base_materials()
    metals('lzb', body='#233c78', dark='#55595f', seed=6800)
    M['steel'] = worn('lzb_steel', '#8a8e93', '#7a7e84', metal=1.0, rough=0.28, wear='#cdd1d5', wear_rough=0.14, edge=0.9, patch=0.25, scratch=0.5, dirt=0.35, seed=6808)
    M['holo'] = simple('lzb_holo', '#5ff0ff', rough=0.2, emit='#40e0ff', alpha=0.45)

def build_muzzle():
    m = lathe('Muzzle', [(X(10), 0), (X(10), 7), (X(14), 8), (X(30), 8), (X(32), 10), (X(55), 10), (X(60), 14), (X(120), 14), (X(124), 16.5),
                         (X(238), 16.5), (X(238), 0)], 8, (0, Z(300)))
    cut(m, cyl('bore', (0, Z(300)), 4.0, X(0), X(30), 'X', 16))
    parts = [mat(bevel(m, 0.3, 1), M['steel'])]
    for k in range(10):
        x = 64 + 5.5 * k
        parts.append(mat(lathe('kn', [(X(x), 13), (X(x), 15), (X(x + 3), 15), (X(x + 3), 13)], 28, (0, Z(300))), M['an']))
    for x in (130, 225):
        parts.append(mat(bevel(lathe('col', [(X(x), 0), (X(x), 17.5), (X(x + 2), 18.5), (X(x + 8), 18.5), (X(x + 10), 17.5), (X(x + 10), 0)], 8, (0, Z(300))), 0.2, 1), M['gm']))
    return join('Muzzle', parts)

def build_receiver():
    r = oloft('Receiver', [(X(238), Z(238), Z(372), 17.0, 8, 7), (X(540), Z(238), Z(372), 18.0, 8, 7), (X(545), Z(232), Z(372), 20.0, 9, 8),
                           (X(640), Z(232), Z(372), 20.0, 9, 8), (X(645), Z(165), Z(400), 21.0, 10, 8), (X(880), Z(165), Z(380), 19.0, 10, 8)],
              crown=0.7, sh=0.5)
    for k in range(4):                                                                       # cell windows
        x = 265 + 70 * k
        pocket(r, [(x, 250), (x + 58, 250), (x + 58, 356), (x, 356)], 17.0, depth=10.0, ch=3)
    for k in range(4):                                                                       # fin slots
        x = 546 + 22 * k
        pocket(r, [(x, 240), (x + 12, 240), (x + 12, 352), (x, 352)], 20.0, depth=7.0, ch=1.5)
    through(r, [(722, 180), (866, 180), (866, 236), (722, 236)], ch=2)                       # focus tube window
    pocket(r, [(650, 232), (720, 232), (720, 262), (650, 262)], 21.0, depth=3.0, ch=1.5)
    pocket(r, [(720, 280), (800, 280), (800, 330), (720, 330)], 21.0, depth=2.0, ch=2)
    parts = [mat(bevel(r, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        for k in range(4):
            x = 265 + 70 * k
            parts.append(kplate([(x - 4, 244), (x + 62, 244), (x + 62, 250), (x - 4, 250)], sgn, 17.0, 1.4, M['gm'], ch=1))
            parts.append(kplate([(x + 12, 360), (x + 46, 360), (x + 46, 365), (x + 12, 365)], sgn, 17.0, 0.6, M['decal'], ch=0))
        parts.append(kplate([(650, 236), (716, 236), (716, 258), (650, 258)], sgn, 18.0, 4.0, M['steel'], ch=3))
        parts.append(kplate([(728, 250), (800, 250), (800, 258), (728, 258)], sgn, 21.0, 0.6, M['cyan'], ch=0))
        parts.append(mat(bevel(cyl('knob', (sgn * 22.5, Z(305)), 9.0, X(745), X(775), 'Y', 18), 0.3, 1), M['an'])) if False else None
        parts.append(kplate([(700, 285), (760, 285), (760, 330), (700, 330)], sgn, 21.0, 3.0, M['gm'], ch=4))
        parts.append(kplate([(820, 300), (870, 300), (870, 330), (820, 330)], sgn, 19.0, 2.0, M['gm'], ch=2))
        for x, y in ((250, 250), (250, 360), (660, 180), (860, 180), (860, 360)):
            parts.append(kpin((x, y), sgn, 19.0, 1.5, M['bare']))
    for k in range(4):                                                                       # fins
        x = 560 + 20 * k
        parts.append(mat(bevel(tprism('fin', cp([(x, 236), (x + 6, 236), (x + 10, 294), (x + 6, 352), (x, 352), (x + 4, 294)], 1), 22.0, top=6, bot=6, ends=1), 0.3, 1), M['steel']))
    for sgn in (1, -1):
        for x in (250, 330, 400, 470, 540):
            parts.append(kplate([(x - 6, 260), (x, 260), (x, 350), (x - 6, 350)], sgn, 17.0, 2.6, M['gm'], ch=1)) if x != 540 else None
    for sgn in (1, -1):
        for (a, b, h) in ((245, 400, 2.5), (400, 540, 4.5), (548, 636, 1.5)):
            parts.append(mat(bevel(box('sh', X(b), X(a), *sorted((sgn * 11.5, sgn * 15.5)), Z(238) + h, Z(238) - 1), 1.5, 1), M['gm']))
        parts.append(mat(bevel(box('sh2', X(880), X(650), *sorted((sgn * 13, sgn * 17)), Z(165) + 9, Z(165) - 1), 1.8, 1), M['steel']))
    for (a, b, h, w) in ((650, 870, 3.0, 12), (700, 860, 6.0, 6)):
        parts.append(mat(bevel(box('rtop', X(b), X(a), -w, w, Z(165) + h, Z(165) - 1), 2.2, 1), M['gm']))
    return belt(belt(belt(belt(belt(join('Receiver', parts), Z(375), Z(378), 1.5), Z(200), Z(203), 1.5), Z(340), Z(343), 1.5), Z(270), Z(273), 1.5), Z(310), Z(313), 1.5)

def build_cells():
    c = []
    for k in range(4):
        xc = 265 + 70 * k + 29
        c.append(lathe('cl', [(X(xc - 22), 0), (X(xc - 22), 6), (X(xc - 20), 8), (X(xc + 20), 8), (X(xc + 22), 6), (X(xc + 22), 0)], 16, (0, Z(303))))
    for k in range(3):
        xc = 720 + 80 * k + 30
        c.append(lathe('bc', [(X(xc - 30), 0), (X(xc - 30), 9), (X(xc + 30), 9), (X(xc + 30), 0)], 16, (0, Z(585))))
    for o in c:
        o.rotation_euler = (0, 0, 0)
    g = join('GlowCells', c)
    g.scale.y = 1.4
    return mat(g, M['cyan'])

def build_rail():
    r = tprism('Rail', cp([(100, 142), (800, 142), (800, 165), (230, 165), (215, 220), (100, 190)], 4), 11.0, top=6, bot=5, ends=4)
    through(r, [(130, 170), (200, 170), (200, 185), (130, 185)], ch=1)
    parts = [mat(bevel(r, 0.4, 1), M['gm'])]
    for k in range(32):
        x = 205 + 18.5 * k
        parts.append(mat(bevel(box('rt', X(x + 10), X(x), -10, 10, Z(132 - (k % 4 == 0) * 4), Z(143)), 2.2, 1), M['an']))
    parts.append(rod(Vector(P3(225, 208)), Vector(P3(440, 208)), 6.5, M['steel'], 16))
    parts.append(mat(bevel(tprism('rs', cp([(230, 195), (640, 190), (640, 238), (230, 238)], 3), 13.0, top=5, bot=5, ends=3), 0.3, 1), M['an']))
    for sgn in (1, -1):
        for x in (240, 500, 780):
            parts.append(kpin((x, 155), sgn, 11.0, 1.4, M['bare']))
    for (a, b, z, y0, y1) in ((110, 170, 150, 11, 16), (170, 220, 163, 11, 15), (260, 340, 158, 11, 15), (340, 420, 168, 11, 14), (440, 520, 154, 11, 17), (520, 600, 172, 11, 15), (620, 700, 160, 11, 14), (700, 790, 176, 11, 16)):
        for sgn in (1, -1):
            parts.append(mat(bevel(box('ledge', X(b), X(a), *sorted((sgn * y0, sgn * y1)), Z(z + 9), Z(z)), 2.0, 1), M['steel']))
    parts.append(mat(bevel(box('cap', X(130), X(100), -8, 8, Z(125), Z(143)), 0.5, 1), M['steel']))
    parts.append(mat(bevel(box('cap2', X(800), X(770), -8, 8, Z(128), Z(143)), 0.5, 1), M['steel']))
    return belt(belt(join('Rail', parts), Z(152), Z(155), 1.2), Z(225), Z(228), 1.2)

def build_focus():
    f = lathe('Focus', [(X(720), 0), (X(720), 10), (X(724), 13), (X(860), 13), (X(864), 10), (X(864), 0)], 8, (0, Z(212)))
    parts = [mat(bevel(f, 0.3, 1), M['steel'])]
    for k in range(12):
        x = 750 + 9 * k
        parts.append(mat(lathe('fr', [(X(x), 12), (X(x), 14.5), (X(x + 5), 14.5), (X(x + 5), 12)], 24, (0, Z(212))), M['an']))
    return join('Focus', parts)

def build_chassis():
    c = tprism('Chassis', cp([(110, 370), (560, 370), (760, 395), (760, 440), (720, 470), (720, 560), (570, 560), (560, 470), (500, 420), (200, 450), (110, 450)], 6),
               10.0, top=6, bot=6, ends=5)
    pocket(c, [(580, 440), (700, 440), (700, 545), (590, 545)], 10.0, depth=2.0, ch=3)
    parts = [mat(bevel(c, 0.4, 1), M['gm'])]
    for y in (375, 410):
        parts.append(rod(Vector(P3(110, y + 15)), Vector(P3(210, y + 15)), 9.0, M['an'], 14))
    for sgn in (1, -1):
        parts.append(kplate([(230, 375), (560, 375), (700, 396), (700, 410), (500, 395), (230, 400)], sgn, 10.0, 2.2, M['body'], ch=2))
        parts.append(kplate([(590, 470), (700, 470), (700, 540), (600, 540)], sgn, 8.5, 2.0, M['body'], ch=3))
        for k in range(3):
            parts.append(kplate([(480 + 14 * k, 380), (490 + 14 * k, 380), (510 + 14 * k, 410), (500 + 14 * k, 410)], sgn, 12.2, 0.6, M['decal'], ch=0))
        parts.append(mat(bevel(cyl('dial', (sgn * 16, Z(380)), 8.0, X(612), X(640), 'Y', 18), 0.3, 1), M['steel'])) if False else None
        for x, y in ((130, 380), (700, 405), (700, 525), (640, 500)):
            parts.append(kpin((x, y), sgn, 10.0, 1.6, M['bare']))
    for sgn in (1, -1):
        for k in range(6):
            x = 240 + 40 * k
            parts.append(kplate([(x, 396), (x + 8, 396), (x + 8, 420), (x, 420)], sgn, 10.0, 2.6, M['an'], ch=1))
    return belt(belt(belt(belt(join('Chassis', parts), Z(400), Z(404), 2.0), Z(500), Z(504), 2.0), Z(430), Z(433), 1.5), Z(385), Z(388), 1.2)

GRIP = [(800, 355), (880, 360), (930, 400), (950, 520), (870, 525), (850, 450), (830, 390)]
def build_grip():
    g = tprism('Grip', smooth(PP(GRIP), 1), 12.0, top=0, bot=7, ends=7)
    parts = [mat(bevel(g, 0.6, 1), M['rub'])]
    for sgn in (1, -1):
        parts.append(kplate([(870, 400), (912, 410), (930, 500), (884, 505)], sgn, 12.0, 2.2, M['an'], ch=3))
    return belt(belt(join('Grip', parts), Z(450), Z(454), 2.0), Z(395), Z(398), 1.5)

def build_battery():
    b = tprism('Battery', cp([(530, 555), (690, 548), (700, 530), (960, 520), (970, 600), (930, 640), (740, 640), (740, 720), (530, 720)], 8), 22.0, top=10, bot=11, ends=9)
    pocket(b, [(698, 560), (940, 552), (940, 625), (698, 630)], 22.0, depth=9.0, ch=3)
    pocket(b, [(540, 600), (580, 600), (580, 650), (540, 650)], 22.0, depth=2.0, ch=1)
    parts = [mat(bevel(b, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(530, 660), (600, 660), (600, 715), (530, 715)], sgn, 22.0, 2.0, M['rub'], ch=2))
        parts.append(kplate([(690, 525), (960, 515), (965, 545), (690, 550)], sgn, 22.0, 2.5, M['gm'], ch=2))
        parts.append(kplate([(830, 560), (845, 560), (845, 628), (830, 628)], sgn, 22.0, 1.5, M['gm'], ch=1))
        parts.append(kplate([(625, 590), (650, 590), (650, 640), (625, 640)], sgn, 22.0, 1.0, M['an'], ch=1))
        for k in range(4):
            parts.append(kplate([(630, 596 + 11 * k), (645, 596 + 11 * k), (645, 602 + 11 * k), (630, 602 + 11 * k)], sgn, 23.0, 0.5, M['cyan'], ch=0))
        parts.append(kplate([(670, 655), (735, 655), (735, 680), (670, 680)], sgn, 22.0, 2.4, M['steel'], ch=3))
        for x, y in ((870, 610), (910, 610)):
            parts.append(kplate([(x, y), (x + 30, y), (x + 30, y + 6), (x, y + 6)], sgn, 22.0, 0.6, M['cyan'], ch=0))
    parts.append(mat(bevel(box('dock', X(960), X(560), -10, 10, Z(522), Z(510)), 0.6, 1), M['gm']))
    for sgn in (1, -1):
        for k in range(4):
            x = 545 + 46 * k
            parts.append(kplate([(x, 560), (x + 8, 560), (x + 8, 595), (x, 595)], sgn, 22.0, 2.6, M['an'], ch=1)) if k else None
        for x in (760, 800, 880, 920):
            parts.append(kplate([(x, 640), (x + 8, 640), (x + 8, 632), (x, 632)], sgn, 22.0, 2.6, M['an'], ch=1))
    for (a, b, h, w) in ((560, 680, 3.0, 14), (720, 940, 4.0, 10), (780, 900, 7.0, 5)):
        parts.append(mat(bevel(box('btop', X(b), X(a), -w, w, Z(520) + h, Z(520) - 1), 2.5, 1), M['gm']))
    return belt(belt(belt(join('Battery', parts), Z(570), Z(574), 2.0), Z(690), Z(694), 2.0), Z(650), Z(653), 1.5)

def build_stock():
    s = tprism('Stock', cp([(870, 175), (1010, 175), (1010, 240), (960, 240), (950, 300), (1030, 300), (1030, 325), (930, 325), (900, 260), (870, 240)], 4), 12.0, top=4, bot=4, ends=4)
    through(s, [(905, 245), (945, 245), (935, 295), (918, 270)], ch=1.5)
    parts = [mat(bevel(s, 0.4, 1), M['gm'])]
    parts.append(lathe('tube', [(X(940), 0), (X(940), 15), (X(1010), 15), (X(1010), 0)], 8, (0, Z(205))))
    mat(parts[-1], M['body'])
    pad = tprism('pad', cp([(1012, 170), (1050, 170), (1060, 190), (1060, 320), (1040, 330), (1012, 330)], 6), 16.0, top=5, bot=5, ends=4)
    parts.append(mat(bevel(pad, 0.5, 1), M['rub']))
    for sgn in (1, -1):
        for k in range(5):
            parts.append(kplate([(1020, 200 + 24 * k), (1052, 200 + 24 * k), (1052, 210 + 24 * k), (1020, 210 + 24 * k)], sgn, 16.0, 1.6, M['an'], ch=0))
    for (a, b, h, w) in ((880, 940, 3, 9), (950, 1000, 6, 6)):
        parts.append(mat(bevel(box('stop', X(b), X(a), -w, w, Z(175) + h, Z(175) - 1), 2.0, 1), M['steel']))
    return belt(belt(join('Stock', parts), Z(210), Z(213), 1.5), Z(300), Z(303), 1.5)

def build_mount():
    m = tprism('Mount', cp([(600, 160), (610, 128), (640, 112), (690, 118), (700, 160)], 4), 13.0, top=4, bot=0, ends=3)
    parts = [mat(bevel(m, 0.4, 1), M['body'])]
    parts.append(mat(bevel(cyl('lens', (0, Z(105)), 7.0, X(650), X(668), 'X', 18), 0.3, 1), M['steel']))
    parts.append(mat(bevel(box('mstep', X(690), X(640), -7, 7, Z(106), Z(118)), 0.5, 1), M['gm']))
    return belt(join('Mount', parts), Z(140), Z(143), 1.2)

def build_holo():
    p = tprism('GlowHolo', cp([(545, 20), (640, 20), (640, 95), (600, 105), (545, 95)], 3), 0.6, top=0, bot=0, ends=0)
    return mat(p, M['holo'])

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Receiver'] = build_receiver(); O['GlowCells'] = build_cells(); log('front')
    O['Rail'] = build_rail(); O['Focus'] = build_focus(); O['Chassis'] = build_chassis(); O['Grip'] = build_grip()
    O['Battery'] = build_battery(); O['Stock'] = build_stock(); O['Mount'] = build_mount(); O['GlowHolo'] = build_holo()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(800, 360), (814, 360), (820, 385), (812, 405), (804, 402), (808, 385)]), 1), 'Y', -2.6, 2.6), 0.3, 1), M['bare'])
    O['Guard'] = mat(bevel(tprism('Guard', cp([(760, 400), (800, 400), (850, 450), (840, 460), (790, 420), (760, 420)], 3), 5.0, top=1, bot=1, ends=1), 0.3, 1), M['gm'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('LZB-9', 28), lambda u, v, s=sgn: ((X(590) if s > 0 else X(660)) - s * u, s * 15.2, Z(500) + v)) if False else None)
        d.append(place(text_mesh('LZB-9 BLAZE', 26), lambda u, v, s=sgn: ((X(545) if s > 0 else X(680)) - s * u, s * 22.2, Z(700) + v)))
        d.append(place(text_mesh('LZ', 30), lambda u, v, s=sgn: ((X(655) if s > 0 else X(690)) - s * u, s * 22.1, Z(258) + v)))
    d = [o for o in d if o]
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'LazzerBlazzer', dict(Decals='Receiver', GlowCells='Receiver', GlowHolo='Mount', Mount='Rail', Focus='Receiver',
                                           Guard='Chassis', Muzzle='Receiver'),
                  {'Trigger': P3(806, 360)})

run(build_all, 'lzb')
