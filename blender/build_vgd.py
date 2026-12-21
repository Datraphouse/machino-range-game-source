# VANGUARD long revolver (Rare Grade). Ref: Rare Grade/Vanguard.jpg traced directly in ref px (1365x768), 0.36 mm/px.
# Feature list (1:1 target): stepped grey upper barrel shroud with muzzle lug + front screw + twin long slots, dark lower
# rail, blue honeycomb lower shroud (2 rows hex cells, brass inner tube, cyan glow), stepped lower rails, blue frame top
# with top picatinny rail, red-dot with cyan glass + chevron, grey frame side plate with speaker grille, round boss,
# screw and FORGE decal, fluted cylinder with blue panels, cyan chamber rings and front chamber holes, under-cylinder
# rod with collars, blue trigger frame with decal, long trigger guard, trigger, dark rear frame + hammer, blue grip with
# black textured panel, grip screw and triangle logo.
import os
GID, ASSETS, GLB = 'vgd', 'assets_rare_vgd', 'vgd.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 265, 0.36
C0 = (-0.24, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.2, 0.0), C0), 'hero': (rel(0.6, 0.75, 0.22), C0),
         'q_front_hi': (rel(0.62, 0.52, 0.44), C0), 'q_rear_hi': (rel(-0.64, 0.5, 0.46), C0),
         'q_front_low': (rel(0.62, -0.62, -0.26), C0), 'q_rear_right': (rel(-0.62, -0.66, 0.2), C0),
         'front': (rel(1.2, 0.0, 0.0), C0), 'rear': (rel(-1.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.2), C0), 'under': (rel(0.0, 0.001, -1.2), C0)}
GROUPS = {'upper': ['Shroud', 'Frame', 'Sight', 'Decals', 'Rail'], 'lower': ['Comb', 'TFrame', 'Grip', 'Trigger', 'Hammer'],
          'attach': ['Cylinder', 'Core', 'Rod', 'SightGlass']}

def materials():
    base_materials()
    metals('vgd', body='#2e4a86', dark='#3a3d42', seed=9100)
    M['grey'] = worn('vgd_grey', '#6a6e74', '#5a5e64', metal=1.0, rough=0.38, wear='#c4c7cb', wear_rough=0.18, edge=1.3, patch=0.6, scratch=0.8, dirt=0.6, seed=9104)
    M['steel'] = worn('vgd_steel', '#4a4d52', '#3c3f44', metal=1.0, rough=0.32, wear='#b8bcc2', wear_rough=0.15, edge=1.2, patch=0.4, scratch=0.7, dirt=0.5, seed=9106)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

# ---------------- upper barrel shroud (grey/dark, stepped at x260)
SH_F = [(40, 172), (262, 172), (275, 185), (275, 305), (40, 305), (32, 290), (32, 190)]
SH_R = [(262, 185), (690, 185), (720, 215), (740, 250), (740, 300), (262, 300)]
def build_shroud():
    f = tprism('Shroud', cp(SH_F, 7), 19.0, top=7, bot=3, ends=5)
    r = tprism('shr', cp(SH_R, 7), 16.5, top=6, bot=3, ends=5)
    for ob, hw in ((f, 19.0), (r, 16.5)):
        pocket(ob, [(175, 214), (500, 214), (510, 232), (500, 250), (175, 250), (165, 232)], hw, depth=3.0, ch=3)
    pocket(r, [(515, 212), (690, 212), (700, 228), (690, 244), (515, 244)], 16.5, depth=3.0, ch=3)
    parts = [mat(bevel(f, 0.5, 1), M['steel']), mat(bevel(r, 0.5, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(195, 222), (390, 222), (390, 242), (195, 242)], sgn, 16.0, 2.4, M['gm']))          # slot inner bars
        parts.append(kplate([(400, 222), (490, 222), (490, 242), (400, 242)], sgn, 16.0, 2.4, M['gm']))
        parts.append(kplate([(525, 220), (680, 220), (680, 238), (525, 238)], sgn, 13.6, 2.4, M['gm']))
        parts.append(kpin((95, 212), sgn, 19.0, 4.5, M['grey']))                                              # front screw
        parts.append(kplate([(45, 262), (740, 262), (740, 272), (45, 272)], sgn, 16.5, 1.2, M['an'], ch=0))    # lower step line
    parts.append(mat(bevel(box('srail', X(740), X(120), -14, 14, Z(290), Z(312)), 2.0, 1), M['an']))         # dark lower rail
    for x in range(140, 740, 40):
        parts.append(mat(box('srib', X(x + 6), X(x), -14.6, 14.6, Z(295), Z(308)), M['gm']))
    lug = plathe('lug', [(X(14), 0), (X(14), 9), (X(20), 11), (X(40), 11), (X(40), 0)], 12, Z(242))
    cut(lug, plathe('lb', [(X(5), 0), (X(5), 5), (X(50), 5), (X(50), 0)], 12, Z(242)))
    parts.append(mat(bevel(lug, 0.4, 1), M['an']))
    sh = join('Shroud', parts)
    return belt(sh, Z(255), Z(257), 0.8)

# ---------------- blue honeycomb lower shroud
COMB = [(95, 330), (690, 305), (706, 340), (706, 420), (690, 432), (110, 432), (95, 420)]
def hexpts(cx, cy, w, h):
    return [(cx - w / 2, cy), (cx - w / 4, cy - h / 2), (cx + w / 4, cy - h / 2), (cx + w / 2, cy), (cx + w / 4, cy + h / 2), (cx - w / 4, cy + h / 2)]
def build_comb():
    c = tprism('Comb', cp(COMB, 7), 16.0, top=3, bot=5, ends=5)
    TOP = [[(100,125),(205,120),(205,170),(165,195),(110,190)], [(235,118),(330,112),(330,150),(290,185),(240,170)],
           [(360,108),(455,100),(455,140),(420,170),(365,150)], [(485,100),(575,95),(580,130),(540,160),(490,140)],
           [(605,92),(695,88),(695,125),(655,155),(610,130)], [(725,85),(810,80),(810,120),(775,145),(730,120)],
           [(840,75),(920,72),(920,110),(890,135),(845,110)], [(950,68),(1030,64),(1035,105),(1000,125),(955,100)],
           [(1065,62),(1140,58),(1145,100),(1110,118),(1065,95)]]
    BOT = [[(45,230),(70,205),(130,210),(140,240),(110,265),(45,265)], [(180,215),(240,195),(265,225),(250,255),(180,255)],
           [(305,200),(345,180),(395,215),(390,240),(310,245)], [(430,195),(470,170),(515,200),(515,230),(430,235)],
           [(555,185),(600,160),(640,190),(640,220),(555,225)], [(675,175),(720,150),(760,180),(760,210),(675,215)],
           [(790,165),(835,140),(870,170),(870,200),(790,205)], [(905,155),(945,135),(985,160),(985,190),(905,195)],
           [(1015,150),(1055,125),(1095,150),(1090,180),(1015,185)], [(1125,140),(1160,120),(1195,135),(1170,175),(1125,178)]]
    cells = [[(90 + x / 2, 290 + y / 2) for x, y in c] for c in TOP + BOT]
    WIN = [(102, 422), (128, 345), (688, 312), (697, 352), (680, 410), (110, 428)]
    pocket(c, WIN, 16.0, depth=3.0, ch=2)
    for pts in cells: through(c, pts, ch=1)
    parts = [mat(bevel(c, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        lat = kplate(WIN, sgn, 12.6, 2.0, M['gm'], ch=2, bev=0.6)                                           # dark lattice frame
        for pts in cells: through(lat, pts, ch=1)
        parts.append(lat)
        parts.append(kplate([(100, 318), (695, 300), (700, 314), (105, 330)], sgn, 16.0, 2.0, M['grey'], ch=2))   # top trim
        parts.append(kpin((112, 350), sgn, 16.0, 2.2, M['bare']))
        parts.append(kpin((695, 325), sgn, 16.0, 2.2, M['bare']))
    # lower stepped rails
    parts.append(mat(bevel(tprism('lrail', cp([(60, 430), (300, 430), (300, 465), (70, 470), (60, 460)], 4), 12.0, top=2, bot=3, ends=3), 0.4, 1), M['an']))
    parts.append(mat(bevel(tprism('lrail2', cp([(260, 425), (660, 410), (660, 438), (270, 450)], 4), 13.5, top=2, bot=3, ends=3), 0.4, 1), M['grey']))
    for sgn in (1, -1):
        parts.append(kplate([(320, 428), (600, 418), (600, 428), (320, 438)], sgn, 13.5, 1.6, M['gm'], ch=0))
    return belt(join('Comb', parts), Z(380), Z(382), 0.8)

def build_core():
    out = [mat(cyl('Core', (0, Z(372)), 11.0, X(690), X(110), 'X', 12), M['brass'])]
    for x in range(140, 690, 56):
        out.append(mat(cyl('cc', (0, Z(372)), 12.5, X(x + 12), X(x), 'X', 12), M['brass']))
    out.append(mat(cyl('core2', (0, Z(408)), 9.0, X(680), X(110), 'X', 10), M['brass']))
    out.append(mat(cyl('core3', (0, Z(352)), 7.0, X(685), X(130), 'X', 10), M['an']))
    for x in range(120, 690, 56):
        out.append(mat(cyl('cc2', (0, Z(408)), 10.5, X(x + 10), X(x), 'X', 10), M['an']))
    return join('Core', out)

# ---------------- frame (blue top + grey side plate + dark rear)
FRAME = [(650, 150), (1040, 135), (1130, 140), (1140, 200), (1170, 262), (1255, 272), (1272, 300), (1240, 340), (1110, 345), (1100, 395),
         (720, 400), (700, 300), (650, 210)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 9), 20.0, top=6, bot=4, ends=6)
    through(f, [(905, 205), (1100, 200), (1110, 360), (905, 360)], ch=6)                 # cylinder window
    through(f, [(760, 336), (905, 336), (905, 390), (765, 390)], ch=4)                   # rod window
    parts = [mat(bevel(f, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(712, 205), (875, 188), (898, 205), (898, 300), (866, 320), (730, 325), (708, 298)], sgn, 20.0, 3.0, M['grey']))   # side plate
        parts.append(kplate([(780, 205), (870, 200), (870, 222), (780, 228)], sgn, 22.5, 1.8, M['an'], ch=2))       # grille
        parts.append(kplate([(820, 150), (1040, 140), (1040, 165), (840, 172)], sgn, 20.0, 2.2, M['grey']))           # top plate
        parts.append(kplate([(1110, 150), (1150, 160), (1175, 300), (1120, 300)], sgn, 20.0, 2.6, M['steel']))        # rear dark plate
        parts.append(kpin((805, 255), sgn, 23.0, 7.5, M['grey']))                                                     # round boss
        parts.append(kpin((885, 295), sgn, 23.0, 3.2, M['an']))
        parts.append(kpin((1180, 285), sgn, 20.0, 2.6, M['cyan']))
    fr = join('Frame', parts)
    for sgn in (1, -1):
        for x in range(788, 866, 8):
            kgroove(fr, [(x, 207), (x, 222)], sgn, 24.3, w=1.0, d=1.0)
    return fr

def build_rail():
    r = tprism('Rail', cp([(660, 120), (1080, 115), (1085, 135), (660, 140)], 3), 11.0, top=2, bot=0, ends=3)
    parts = [mat(bevel(r, 0.4, 1), M['an'])]
    for x in range(670, 1070, 22):
        parts.append(mat(bevel(box('rt', X(x + 12), X(x), -12, 12, Z(110), Z(118)), 0.5, 1), M['an']))
    return join('Rail', parts)

def build_sight():
    s = tprism('Sight', cp([(905, 92), (910, 45), (925, 35), (990, 35), (1005, 55), (1005, 80), (1065, 80), (1070, 112), (905, 118)], 4), 13.0, top=6, bot=1, ends=4)
    cut(s, box('swin', X(1000), X(918), -10.5, 10.5, Z(44), Z(84)))
    cut(s, box('swin2', X(1000), X(990), -16, 16, Z(48), Z(78)))
    parts = [mat(bevel(s, 0.4, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(1010, 88), (1062, 88), (1065, 108), (1010, 108)], sgn, 13.0, 2.0, M['an'], ch=2))
        parts.append(kplate([(905, 112), (1070, 108), (1070, 122), (905, 124)], sgn, 13.0, 2.4, M['an'], ch=2))
        parts.append(kplate([(1012, 92), (1050, 92), (1050, 100), (1012, 100)], sgn, 15.0, 1.0, M['gm'], ch=0))
        parts.append(kpin((955, 118), sgn, 13.0, 1.6, M['bare']))
        parts.append(kpin((1035, 118), sgn, 13.0, 1.6, M['bare']))
    glass = mat(box('SightGlass', X(922), X(918), -10, 10, Z(46), Z(82)), M['glass'])
    cs = []
    for sg in (1, -1):
        b = mat(box('cv', X(921.5), X(920.5), -0.6, 0.6, -3.5, 3.5), M['cyan'])
        b.rotation_euler = (sg * 0.7, 0, 0); b.location = (0, sg * 2.2, Z(64)); cs.append(b)
    chev = join('GlowChev', cs)
    return join('Sight', parts), glass, chev

# ---------------- cylinder
def build_cylinder():
    zc = Z(278)
    c = plathe('Cylinder', [(X(915), 0), (X(915), 25), (X(923), 29), (X(1092), 29), (X(1100), 25), (X(1100), 0)], 24, zc)
    for k in range(6):
        a = 2 * pi * k / 6
        cut(c, cyl('flute', (29 * cos(a), zc + 29 * sin(a)), 5.5, X(1080), X(1015), 'X', 8))
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6
        cut(c, cyl('ch', (18 * cos(a), zc + 18 * sin(a)), 6.4, X(905), X(945), 'X', 12))
    parts = [mat(bevel(c, 0.3, 1), M['steel'])]
    for k in range(6):                                                                        # blue panels between flutes
        a = 2 * pi * k / 6 + pi / 6
        p = mat(bevel(box('cp', X(1005), X(935), -8, 8, -1.5, 1.5), 0.4, 1), M['body'])
        p.rotation_euler = (a - pi / 2, 0, 0); p.location = (0, 29.3 * cos(a), zc + 29.3 * sin(a)); parts.append(p)
        r = mat(plathe('cr', [(X(912), 0), (X(912), 6.8), (X(916), 6.8), (X(916), 0)], 12, 0), M['cyan'])
        cut(r, plathe('crh', [(X(905), 0), (X(905), 5.4), (X(925), 5.4), (X(925), 0)], 12, 0))
        r.location = (0, 18 * cos(a), zc + 18 * sin(a)); parts.append(r)
    for x in (1010, 1050):                                                                    # cyan bands
        parts.append(mat(plathe('cb', [(X(x), 0), (X(x), 29.6), (X(x + 6), 29.6), (X(x + 6), 0)], 12, zc), M['cyan']))
    parts.append(mat(cyl('axle', (0, zc), 5.0, X(1110), X(895), 'X', 10), M['an']))
    return join('Cylinder', parts)

def build_rod():
    zr = Z(362)
    parts = [mat(plathe('Rod', [(X(760), 0), (X(760), 11), (X(905), 11), (X(905), 0)], 12, zr), M['steel'])]
    for x in (775, 800, 825, 850, 875):
        parts.append(mat(bevel(plathe('rc', [(X(x), 0), (X(x), 13), (X(x + 8), 13), (X(x + 8), 0)], 12, zr), 0.4, 1), M['grey']))
    return join('Rod', parts)

# ---------------- trigger frame + guard
TFR = [(700, 400), (1100, 392), (1115, 420), (1070, 455), (905, 460), (870, 520), (790, 522), (725, 470)]
GUARD = [(880, 455), (1110, 420), (1120, 470), (1100, 520), (1045, 545), (890, 545), (875, 520)]
def build_tframe():
    t = tprism('TFrame', cp(TFR, 7), 15.0, top=3, bot=5, ends=5)
    parts = [mat(bevel(t, 0.5, 1), M['body'])]
    g = tprism('guard', cp(GUARD, 6), 7.0, top=2, bot=2, ends=2)
    through(g, [(905, 462), (1095, 440), (1100, 490), (1050, 530), (905, 530)], ch=3)
    parts.append(mat(bevel(g, 0.4, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(kplate([(730, 410), (900, 405), (900, 420), (735, 425)], sgn, 15.0, 2.0, M['grey'], ch=1))
        parts.append(kplate([(975, 370), (1030, 368), (1030, 395), (975, 397)], sgn, 20.0, 2.0, M['steel'], ch=1))
        parts.append(kpin((940, 460), sgn, 15.0, 3.0, M['an']))
        parts.append(kpin((840, 490), sgn, 15.0, 1.8, M['bare']))
    return belt(join('TFrame', parts), Z(430), Z(432), 0.8)

GRIP = [(1100, 345), (1180, 330), (1268, 330), (1296, 370), (1318, 430), (1330, 520), (1336, 620), (1322, 665),
        (1250, 688), (1198, 665), (1168, 590), (1150, 520), (1132, 450), (1105, 420)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 12), 15.0, top=6, bot=6, ends=8)
    parts = [mat(bevel(g, 0.5, 1), M['body'])]
    parts.append(mat(bevel(tprism('gbase', cp([(1225, 672), (1335, 660), (1338, 680), (1255, 698)], 4), 18.0, top=3, bot=4, ends=3), 0.4, 1), M['grey']))
    for sgn in (1, -1):
        pnl = [(1215, 462), (1255, 425), (1295, 442), (1322, 540), (1322, 618), (1290, 628), (1252, 580), (1225, 520)]
        parts.append(kplate(pnl, sgn, 15.0, 2.6, M['rub'], ch=3, bev=2.0))
        parts.append(kplate([(1125, 352), (1200, 342), (1215, 450), (1195, 520), (1142, 520)], sgn, 15.0, 2.0, M['grey'], ch=3))
        for i in range(7):
            for j in range(10):
                cx, cy = 1228 + 15 * i + (7 if j % 2 else 0), 450 + 18 * j
                if 1212 + 0.3 * (cy - 440) < cx < 1316 and cy < 620 and not (cx > 1300 and cy < 470):
                    parts.append(kplate([(cx, cy - 6), (cx + 6, cy), (cx, cy + 6), (cx - 6, cy)], sgn, 17.6, 1.0, M['rub'], ch=0))
        parts.append(kpin((1245, 435), sgn, 18.0, 4.0, M['steel']))
        parts.append(kplate([(1170, 340), (1265, 315), (1275, 345), (1180, 365)], sgn, 15.0, 2.0, M['grey'], ch=2))
    return join('Grip', parts)

def build_hammer():
    h = tprism('Hammer', cp([(1140, 210), (1150, 180), (1185, 165), (1200, 175), (1175, 200), (1170, 220)], 2), 4.5, top=1, bot=1, ends=1)
    return mat(bevel(h, 0.4, 1), M['steel'])

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Comb'] = build_comb(); O['Core'] = build_core(); log('front')
    O['Frame'] = build_frame(); O['Rail'] = build_rail(); O['Sight'], O['SightGlass'], O['GlowChev'] = build_sight()
    O['Cylinder'] = build_cylinder(); O['Rod'] = build_rod(); O['TFrame'] = build_tframe(); O['Grip'] = build_grip()
    O['Hammer'] = build_hammer()
    O['Trigger'] = mat(bevel(tprism('Trigger', cp([(1025, 430), (1045, 428), (1060, 465), (1050, 500), (1038, 500), (1040, 465)], 2), 3.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])
    O['GlowComb'] = mat(box('GlowComb', X(690), X(110), -3, 3, Z(392), Z(398)), M['cyan'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('FORGE-BORN', 9), lambda u, v, s=sgn: ((X(790) if s > 0 else X(880)) - s * u, s * 23.2, Z(320) + v)))
        d.append(place(text_mesh('UNIT 6A', 8), lambda u, v, s=sgn: ((X(790) if s > 0 else X(850)) - s * u, s * 23.2, Z(340) + v)))
        d.append(place(text_mesh('VNG-RD', 8), lambda u, v, s=sgn: ((X(790) if s > 0 else X(860)) - s * u, s * 15.2, Z(450) + v)))
        d.append(place(text_mesh('/\\', 10), lambda u, v, s=sgn: ((X(1195) if s > 0 else X(1225)) - s * u, s * 19.4, Z(365) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Vanguard', dict(Decals='Frame', Shroud='Frame', Comb='Frame', Core='Comb', Rail='Frame', Sight='Rail',
                                      SightGlass='Sight', GlowChev='Sight', Rod='Frame', TFrame='Frame', Grip='Frame', GlowComb='Comb'),
                  {'Trigger': P3(1035, 430), 'Hammer': P3(1165, 210), 'Cylinder': P3(1008, 278)})

run(build_all, 'vgd')
