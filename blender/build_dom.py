# DOMESTIC ASSAULTER energy bullpup rifle (Rare Grade). Ref: Rare Grade/Domestic Assaulter.jpg, crop 20,90,1350,640,
# de-sheared k=0.05 (refs/rare/dom_grid.png). Muzzle px 5, bore y 240, 1305 px -> ~915 mm.
# Identity: ported muzzle brake with a cyan-lit collar, slim exposed barrel, grey front block with a dark top cover,
# angular hand-stop with a slot, long blue bullpup body with white stripes, glass window showing three cyan energy cells,
# a cable looping over the body, a grip loop and a thumbhole, big lower grip module with cyan strips, slotted rear stock,
# compact emitter + holo panel on the rear top.
import os
GID, ASSETS, GLB = 'dom', 'assets_rare_dom', 'dom.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 240, 0.70
C0 = (-0.45, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.5, 0.0), C0), 'hero': (rel(1.1, 1.5, 0.4), C0),
         'q_front_hi': (rel(1.25, 1.1, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.95), C0),
         'q_front_low': (rel(1.2, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.2, -1.4, 0.4), C0),
         'front': (rel(2.5, 0.0, 0.0), C0), 'rear': (rel(-2.5, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.5), C0), 'under': (rel(0.0, 0.002, -2.5), C0)}
GROUPS = {'upper': ['Body', 'Front', 'Barrel', 'Emitter', 'Decals'], 'lower': ['Lower', 'Stop', 'Grip'],
          'attach': ['Mag', 'Trigger', 'Cells']}

def materials():
    base_materials()
    metals('dom', body='#25458f', dark='#2a2d33', seed=5700)
    M['grey'] = worn('dom_grey', '#6f7680', '#646b74', metal=0.85, rough=0.38, wear='#b8bec5', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.45, dirt=0.4, seed=5707)
    M['stripe'] = simple('dom_stripe', '#e4e6e8', metal=0.3, rough=0.45)

def build_barrel():
    b = lathe('Barrel', [(X(140), 0), (X(140), 14), (X(148), 18), (X(218), 18), (X(224), 13), (X(400), 12), (X(408), 15), (X(430), 15), (X(430), 0)], 20, (0, 0))
    parts = [mat(bevel(b, 0.4, 1), M['gm'])]
    mz = lathe('mz', [(X(5), 6), (X(5), 18), (X(12), 23), (X(132), 23), (X(140), 18), (X(140), 6)], 8, (0, 0))
    for k in range(3):
        cut(mz, cyl('p', (0, 0), 8.0, X(40 + 30 * k + 8), X(40 + 30 * k - 8), 'Y', 12) if False else _flat_prism('p', cp([(28 + 30 * k, 222), (48 + 30 * k, 222), (48 + 30 * k, 258), (28 + 30 * k, 258)], 6), 'Y', -30, 30))
    cut(mz, cyl('b', (0, 0), 6.0, X(0), X(150), 'X', 16))
    parts.append(mat(bevel(mz, 0.4, 1), M['an']))
    for x in (160, 190):
        parts.append(mat(lathe('cr', [(X(x), 17), (X(x), 19.5), (X(x + 5), 19.5), (X(x + 5), 17)], 20, (0, 0)), M['cyan']))
    return join('Barrel', parts)

def build_front():
    st = [(X(430), Z(196), Z(290), 26.0, 9, 7), (X(470), Z(192), Z(294), 30.0, 11, 8), (X(640), Z(192), Z(294), 30.0, 11, 8), (X(660), Z(200), Z(286), 26.0, 9, 7)]
    f = oloft('Front', st, crown=0.74, sh=0.5)
    pocket(f, [(450, 210), (640, 210), (640, 248), (450, 248)], 30.0, depth=2.5, ch=4)
    parts = [mat(bevel(f, 0.5, 1), M['grey'])]
    top = oloft('top', [(X(420), Z(158), Z(198), 22.0, 8, 3), (X(560), Z(158), Z(198), 22.0, 8, 3), (X(610), Z(184), Z(198), 22.0, 6, 3)], crown=0.7, sh=0.4)
    for k in range(4):
        cut(top, box('g', X(470 + 30 * k + 3), X(470 + 30 * k), -26, 26, Z(150), Z(165)))
    parts.append(mat(bevel(top, 0.5, 1), M['an']))
    for sgn in (1, -1):
        for k in range(4):
            parts.append(kplate([(474 + 30 * k, 256), (490 + 30 * k, 256), (490 + 30 * k, 284), (474 + 30 * k, 284)], sgn, 30.0, 2.6, M['an'], ch=2))
        parts.append(mat(bevel(cyl('knob', P(625, 222), 9.0, *sorted((sgn * 30, sgn * 35)), 'Y', 16), 0.4, 1), M['gm']))
        parts.append(mat(bevel(cyl('knob2', P(450, 222), 11.0, *sorted((sgn * 30, sgn * 35)), 'Y', 16), 0.4, 1), M['an']))
    return belt(join('Front', parts), Z(270), Z(276), 3.0)

def build_stop():
    s = tprism('Stop', cp([(380, 290), (490, 300), (490, 340), (440, 410), (400, 412), (380, 400), (380, 344), (290, 344), (284, 322), (380, 318)], 4), 13.0, top=5, bot=5, ends=5)
    through(s, [(300, 328), (370, 328), (370, 336), (300, 336)], ch=1)
    return mat(bevel(s, 0.5, 1), M['an'])

BODY_TOP = [(600, 184), (1150, 180), (1200, 214), (1300, 214), (1312, 240), (1312, 380), (1260, 400), (1160, 420), (1150, 400),
            (980, 400), (960, 420), (870, 420), (850, 380), (700, 380), (500, 332), (480, 296), (600, 296)]
def build_body():
    st = [(X(480), Z(296), Z(334), 24.0, 8, 8), (X(600), Z(184), Z(340), 30.0, 13, 10), (X(700), Z(180), Z(380), 32.0, 14, 11),
          (X(860), Z(180), Z(384), 33.0, 14, 11), (X(870), Z(180), Z(330), 33.0, 14, 11), (X(990), Z(180), Z(330), 33.0, 14, 11), (X(1005), Z(180), Z(400), 33.0, 14, 11), (X(1150), Z(180), Z(400), 33.0, 14, 11), (X(1150), Z(214), Z(410), 30.0, 13, 10),
          (X(1310), Z(214), Z(390), 28.0, 12, 10)]
    b = oloft('Body', st, crown=0.74, sh=0.55)
    through(b, [(686, 284), (850, 284), (856, 300), (856, 378), (700, 378)], ch=4)            # cell window
    through(b, [(1024, 326), (1100, 326), (1110, 360), (1080, 392), (1030, 388)], ch=10)     # thumbhole
    through(b, [(1210, 330), (1280, 316), (1284, 330), (1214, 346)], ch=3)                    # rear slot
    for k in range(8):
        cut(b, box('tv', X(1160 + 16 * k + 7), X(1160 + 16 * k), -10, 10, Z(214) - 3, Z(214) + 4))
    parts = [mat(bevel(b, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(880, 290), (1150, 286), (1160, 316), (880, 318)], sgn, 33.0, 2.4, M['grey'], ch=4))
        parts.append(kplate([(1160, 260), (1300, 260), (1300, 300), (1160, 300)], sgn, 30.0, 2.2, M['grey'], ch=4))
        parts.append(kplate([(1160, 360), (1300, 340), (1300, 380), (1180, 400)], sgn, 30.0, 2.4, M['an'], ch=4))
        for x0 in (760, 790, 1220, 1245):
            parts.append(kplate([(x0, 188), (x0 + 14, 188), (x0 - 8, 278 if x0 < 1000 else 248), (x0 - 22, 278 if x0 < 1000 else 248)], sgn, 33.0, 0.5, M['stripe'], ch=0, bev=0.2))
        for k in range(6):
            x0 = 1000 + 22 * k
            parts.append(kplate([(x0, 196), (x0 + 10, 196), (x0 + 10, 276), (x0, 276)], sgn, 33.0, 2.6, M['body'], ch=2))
        for x, y in ((1000, 230), (1100, 270), (980, 310), (1290, 300)):
            parts.append(kpin((x, y), sgn, 33.0, 2.4, M['bare']))
    return belt(join('Body', parts), Z(330), Z(336), 3.0)

def build_cells():
    out = [mat(box('CellGlass', X(856), X(686), -28.5, 28.5, Z(378), Z(284)), M['glass'])]
    for (x0, x1, y) in ((700, 760, 300), (770, 840, 300), (730, 820, 350)):
        out.append(rod((X(x0), 0, Z(y)), (X(x1), 0, Z(y)), 12.0, M['cyan'], 16))
        out.append(rod((X(x0) + 4, 0, Z(y)), (X(x0), 0, Z(y)), 13.5, M['bare'], 16))
    return out[0], join('GlowCells', out[1:])

def build_lower():
    g = tprism('Grip', cp([(866, 316), (990, 316), (970, 420), (950, 456), (880, 456), (860, 420)], 8), 22.0, top=6, bot=8, ends=8)
    through(g, [(890, 336), (950, 336), (952, 392), (896, 396)], ch=8)
    parts = [belt(mat(bevel(g, 0.6, 1), M['rub']), Z(420), Z(426), 3.0)]
    t = tprism('ThumbBody', cp([(992, 308), (1180, 308), (1288, 332), (1288, 408), (1180, 424), (1060, 416), (992, 398)], 8), 24.0, top=8, bot=9, ends=9)
    through(t, [(1026, 330), (1080, 322), (1096, 350), (1082, 384), (1036, 392), (1020, 362)], ch=7)
    pocket(t, [(1196, 350), (1270, 344), (1270, 360), (1196, 368)], 24.0, depth=3.0, ch=2)
    parts.append(belt(mat(bevel(t, 0.6, 1), M['body']), Z(402), Z(407), 2.5))
    for sgn in (1, -1):
        parts.append(kplate([(1110, 330), (1180, 330), (1190, 400), (1116, 404)], sgn, 24.0, 2.2, M['rub'], ch=3))
        parts.append(kplate([(1210, 352), (1260, 348), (1260, 354), (1210, 358)], sgn, 24.0, 0.5, M['cyan'], ch=0, bev=0.2))
    m = tprism('Mag', cp([(980, 396), (1150, 400), (1150, 570), (1100, 590), (1050, 590), (990, 520)], 8), 26.0, top=6, bot=10, ends=10)
    for k in range(5):
        pocket(m, [(1010 + 26 * k, 430), (1022 + 26 * k, 430), (1022 + 26 * k, 560), (1010 + 26 * k, 560)], 26.0, depth=2.6, ch=1)
    mg = [belt(belt(mat(bevel(m, 0.6, 1), M['body']), Z(470), Z(476), 3.0), Z(530), Z(536), 3.0)]
    for sgn in (1, -1):
        mg.append(kplate([(1086, 450), (1136, 450), (1140, 560), (1096, 570)], sgn, 26.0, 2.4, M['rub'], ch=3))
        mg.append(kplate([(1040, 514), (1046, 514), (1046, 532), (1040, 532)], sgn, 26.0, 0.5, M['cyan'], ch=0, bev=0.2))
        mg.append(kplate([(1124, 460), (1130, 460), (1130, 520), (1124, 520)], sgn, 28.4, 0.5, M['cyan'], ch=0, bev=0.2))
    return join('Grip', parts), join('Mag', mg)

def build_emitter():
    e = tprism('Emitter', cp([(940, 180), (1060, 180), (1060, 196), (940, 196)], 3), 20.0, top=4, bot=0, ends=3)
    parts = [mat(bevel(e, 0.4, 1), M['an'])]
    hood = tprism('hood', cp([(964, 120), (1004, 120), (1012, 140), (1012, 180), (958, 180), (958, 140)], 4), 12.0, top=3, bot=0, ends=3)
    through(hood, [(970, 128), (1000, 128), (1004, 160), (968, 160)], ch=2)
    parts.append(mat(bevel(hood, 0.3, 1), M['an']))
    return join('Emitter', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Front'] = build_front(); O['Stop'] = build_stop(); O['Body'] = build_body(); log('upper')
    O['CellGlass'], O['GlowCells'] = build_cells()
    O['Grip'], O['Mag'] = build_lower(); O['Emitter'] = build_emitter()
    O['Cable'] = mat(join('Cable', [rod(a, b, 3.0, M['rub'], 8) for a, b in zip(
        [(X(650), 31, Z(230)), (X(700), 34, Z(232)), (X(780), 35, Z(256)), (X(860), 35, Z(290)), (X(910), 34, Z(300))],
        [(X(700), 34, Z(232)), (X(780), 35, Z(256)), (X(860), 35, Z(290)), (X(910), 34, Z(300)), (X(950), 34, Z(290))])]), M['rub'])
    pan = tprism('GlowHolo', cp([(856, 56), (928, 56), (930, 152), (858, 156)], 4), 0.8, top=0, bot=0, ends=0)
    for v in pan.data.vertices:
        v.co.x, v.co.y = X(985) + v.co.y, (v.co.x - X(892))
    O['GlowHolo'] = mat(pan, M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(105)), 1.4, X(985) - 1.0, X(985) + 1.0, 'X', 12), M['dot'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(868, 330), (880, 330), (884, 350), (874, 366), (868, 364), (872, 350)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('HEARTHGUARD', 110), lambda u, v, s=sgn: ((X(980) if s > 0 else X(850)) - s * u, s * 33.2, Z(224) + v)))
        d.append(place(text_mesh('HOME DEFENSE LINE', 110), lambda u, v, s=sgn: ((X(980) if s > 0 else X(850)) - s * u, s * 33.2, Z(240) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'DomesticAssaulter', dict(Decals='Body', CellGlass='Body', GlowCells='Body', GlowHolo='Emitter', OpticDot='Emitter', Cable='Body'),
                  {'Trigger': P3(870, 330), 'Mag': P3(1060, 400)})

run(build_all, 'dom')
