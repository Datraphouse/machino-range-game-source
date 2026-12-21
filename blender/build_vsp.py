# VEIST SERPENT sniper (Rare Grade). Ref: Rare Grade/Veist Serpent.jpg, mirrored (refs/rare/vsp_grid.png, absolute px),
# 0.75 mm/px, muzzle px 25, bore y 305 -> ~1160 mm. Third-party brand text replaced with original decals.
# Feature list: box brake (2 windows + hex front port), long slotted barrel shroud (13 angled slots, orange tag), clamp block
# with screws + gas tube, slotted dark under-handguard with blue strip, hanging accessory block, blue receiver with grey
# diagonal brace, top cover, exposed segmented bolt + knob, scope (blue vented objective hood w/ cyan glow, tube, drum +
# top turrets, eyepiece w/ cyan rim) on a tower mount, blue mag well + ribbed mag, trigger guard, grey raked grip,
# thumbhole blue stock with cheek plate, grey lower strut, black ribbed butt pad.
import os
GID, ASSETS, GLB = 'vsp', 'assets_rare_vsp', 'vsp.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 25, 305, 0.75
C0 = (-0.58, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.7, 0.0), C0), 'hero': (rel(1.3, 1.65, 0.45), C0),
         'q_front_hi': (rel(1.35, 1.2, 0.95), C0), 'q_rear_hi': (rel(-1.4, 1.1, 1.0), C0),
         'q_front_low': (rel(1.35, -1.4, -0.5), C0), 'q_rear_right': (rel(-1.35, -1.5, 0.4), C0),
         'front': (rel(2.7, 0.0, 0.0), C0), 'rear': (rel(-2.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.7), C0), 'under': (rel(0.0, 0.002, -2.7), C0)}
GROUPS = {'upper': ['Barrel', 'Brake', 'Receiver', 'Decals', 'Mount'], 'lower': ['Hand', 'Mag', 'Grip', 'Stock', 'Trigger'],
          'attach': ['Scope', 'Bolt', 'ScopeGlass']}

def materials():
    base_materials()
    metals('vsp', body='#365487', dark='#383b40', seed=9300)
    M['grey'] = worn('vsp_grey', '#767a80', '#62666c', metal=1.0, rough=0.36, wear='#c6c9cd', wear_rough=0.18, edge=1.3, patch=0.6, scratch=0.8, dirt=0.6, rust=0.3, seed=9304)
    M['steel'] = worn('vsp_steel', '#45484d', '#383b40', metal=1.0, rough=0.34, wear='#b4b8be', wear_rough=0.16, edge=1.1, patch=0.4, scratch=0.7, dirt=0.5, seed=9306)
    M['lgrey'] = worn('vsp_lgrey', '#a3a8ae', '#8f949a', metal=1.0, rough=0.32, wear='#d6d9dc', wear_rough=0.16, edge=1.0, patch=0.4, scratch=0.6, dirt=0.4, seed=9310)
    M['orange'] = simple('ORANGEDECAL', '#c87a20', rough=0.5)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

_kp = kplate
def kplate(pts_px, sgn, y0, t, m, **k):
    k.setdefault('bev', 2.0 if t >= 2.4 else 0.6)
    return _kp(pts_px, sgn, y0, t, m, **k)

def build_brake():
    b = tprism('Brake', cp([(25, 280), (258, 278), (262, 290), (262, 325), (250, 333), (25, 333)], 5), 19.5, top=12, bot=12, ends=6)
    for (a, c) in ((40, 100), (150, 210)):
        through(b, [(a, 290), (c, 290), (c, 322), (a, 322)], ch=3)
    cut(b, cyl('hexp', (0, Z(306)), 9.0, X(262), X(225), 'X', 6))
    cut(b, cyl('bore', (0, Z(306)), 6.0, X(30), X(-10), 'X', 10))
    parts = [mat(bevel(b, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(110, 284), (140, 284), (140, 330), (110, 330)], sgn, 19.5, 1.6, M['steel'], ch=1))
    return join('Brake', parts)

def build_barrel():
    s = tprism('Barrel', cp([(258, 274), (640, 262), (640, 330), (600, 332), (300, 322), (275, 318)], 6), 17.5, top=11, bot=10, ends=6)
    parts = [mat(bevel(s, 0.5, 1), M['grey'])]
    sl = []
    for k in range(13):
        x = 340 + 16 * k
        sl.append([(x, 318), (x + 6, 318), (x + 16, 288), (x + 10, 288)])
    for sgn in (1, -1):
        p = kplate([(320, 284), (545, 280), (545, 322), (320, 324)], sgn, 17.5, 1.8, M['grey'], ch=2)
        for pts in sl: cut(p, _flat_prism('sc', PP(pts), 'Y', -40, 40))
        parts.append(p)
        parts.append(kplate([(300, 300), (338, 300), (338, 307), (300, 307)], sgn, 18.1, 0.8, M['orange'], ch=0))
        parts.append(kplate([(560, 300), (590, 300), (590, 308), (560, 308)], sgn, 17.5, 1.2, M['steel'], ch=0))
    for pts in sl: through(s, pts, ch=0)
    parts.append(mat(cyl('gas', (0, Z(268)), 7.0, X(790), X(640), 'X', 10), M['steel']))
    return belt(join('Barrel', parts), Z(305), Z(307), 0.8)

def build_receiver():
    r = tprism('Receiver', cp([(640, 248), (720, 245), (860, 238), (1240, 238), (1255, 260), (1255, 345), (700, 345), (640, 345)], 8), 20.0, top=13, bot=10, ends=7)
    through(r, [(905, 290), (1230, 290), (1230, 332), (905, 332)], ch=3)                       # bolt window
    parts = [mat(bevel(r, 0.5, 1), M['body'])]
    parts.append(mat(bevel(tprism('clamp', cp([(640, 245), (720, 245), (725, 345), (640, 348)], 5), 23.0, top=4, bot=4, ends=4), 0.4, 1), M['grey']))
    for sgn in (1, -1):
        parts.append(kplate([(700, 300), (880, 240), (1000, 238), (1000, 252), (890, 262), (730, 318)], sgn, 20.0, 3.0, M['grey']))   # diagonal brace
        parts.append(kplate([(860, 238), (1200, 236), (1200, 252), (860, 254)], sgn, 20.0, 2.0, M['body'], ch=2))                   # top cover
        parts.append(kplate([(1150, 255), (1250, 255), (1250, 285), (1150, 285)], sgn, 20.0, 2.0, M['steel'], ch=2))
        parts.append(kplate([(880, 345), (1040, 345), (1040, 350), (880, 350)], sgn, 20.0, 1.2, M['an'], ch=0))
        parts.append(kplate([(735, 292), (900, 292), (900, 336), (745, 336)], sgn, 20.0, 1.6, M['steel'], ch=2))          # dark band
        for x in (760, 800, 840):
            parts.append(kplate([(x, 300), (x + 25, 300), (x + 25, 330), (x, 330)], sgn, 21.6, 1.4, M['an'], ch=1))
        parts.append(kplate([(1240, 290), (1255, 290), (1255, 340), (1240, 340)], sgn, 20.0, 2.0, M['grey'], ch=1))
        for x in (655, 680):
            parts.append(kpin((x, 262), sgn, 23.0, 3.0, M['bare']))
        parts.append(kpin((1225, 335), sgn, 20.0, 2.0, M['bare']))
    return belt(join('Receiver', parts), Z(300), Z(302), 0.8)

def build_bolt():
    zb = Z(311)
    parts = [mat(plathe('Bolt', [(X(910), 0), (X(910), 13), (X(1225), 13), (X(1225), 0)], 12, zb), M['steel'])]
    for x in (935, 985, 1010, 1060, 1110):
        parts.append(mat(bevel(plathe('bs', [(X(x), 0), (X(x), 16), (X(x + 18), 16), (X(x + 18), 0)], 12, zb), 0.5, 1), M['an']))
    parts.append(mat(cyl('knob', (X(1080), Z(320)), 6.0, 20, 36, 'Y', 12), M['grey']))
    return join('Bolt', parts)

def build_hand():
    h = tprism('Hand', cp([(640, 345), (990, 345), (990, 430), (700, 430), (640, 400)], 6), 18.0, top=10, bot=10, ends=6)
    for y in (360, 385, 410):
        pocket(h, [(720, y), (980, y), (980, y + 10), (720, y + 10)], 17.0, depth=2.0, ch=1)
    parts = [mat(bevel(h, 0.5, 1), M['steel'])]
    for sgn in (1, -1):
        parts.append(kplate([(700, 400), (870, 400), (870, 425), (700, 425)], sgn, 18.0, 2.0, M['body'], ch=2))
        parts.append(kplate([(900, 352), (985, 352), (985, 428), (905, 428)], sgn, 18.0, 2.4, M['grey'], ch=2))
    parts.append(mat(bevel(tprism('acc', cp([(570, 365), (640, 365), (640, 435), (575, 435)], 4), 14.0, top=2, bot=3, ends=3), 0.4, 1), M['steel']))
    for sgn in (1, -1):
        for x in range(580, 630, 10):
            parts.append(kplate([(x, 405), (x + 5, 405), (x + 5, 425), (x, 425)], sgn, 14.0, 1.0, M['an'], ch=0))
    return belt(join('Hand', parts), Z(390), Z(392), 0.8)

def build_mag():
    w = tprism('Mag', cp([(880, 345), (1045, 345), (1045, 420), (1035, 545), (890, 545), (885, 420)], 6), 15.0, top=9, bot=9, ends=5)
    parts = [mat(bevel(w, 0.5, 1), M['body'])]
    parts.append(mat(bevel(tprism('mbase', cp([(885, 538), (1040, 538), (1035, 560), (890, 560)], 4), 16.5, top=3, bot=3, ends=3), 0.4, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(kplate([(890, 420), (1030, 420), (1028, 432), (890, 432)], sgn, 15.0, 1.6, M['an'], ch=0))
        for x in (930, 960):
            parts.append(kplate([(x, 465), (x + 18, 465), (x + 18, 500), (x, 500)], sgn, 15.0, 1.8, M['steel'], ch=2))
        parts.append(kplate([(1000, 440), (1030, 440), (1030, 530), (1000, 530)], sgn, 15.0, 2.0, M['body'], ch=2))
    return join('Mag', parts)

def build_grip():
    g = tprism('Grip', cp([(1045, 345), (1240, 345), (1250, 395), (1245, 430), (1225, 470), (1232, 515), (1185, 520), (1170, 470),
                          (1150, 400), (1130, 398), (1045, 400)], 8), 14.0, top=7, bot=7, ends=5)
    through(g, [(1075, 355), (1135, 355), (1130, 388), (1080, 390)], ch=4)                    # trigger guard
    parts = [mat(bevel(g, 0.5, 1), M['grey'])]
    for sgn in (1, -1):
        parts.append(kplate([(1165, 410), (1215, 400), (1225, 470), (1195, 500), (1180, 460)], sgn, 14.0, 2.0, M['rub'], ch=3))
        for j in range(6):
            for i in range(3):
                cx, cy = 1180 + 12 * i + (6 if j % 2 else 0) + 0.25 * (12 * j), 420 + 12 * j
                parts.append(kplate([(cx, cy - 4), (cx + 4, cy), (cx, cy + 4), (cx - 4, cy)], sgn, 16.0, 0.8, M['rub'], ch=0))
        parts.append(kpin((1100, 368), sgn, 14.0, 2.0, M['bare']))
    return join('Grip', parts)

def build_stock():
    st = tprism('Stock', cp([(1240, 255), (1300, 245), (1490, 238), (1495, 500), (1450, 505), (1330, 440), (1250, 430), (1245, 345)], 10), 18.0, top=14, bot=12, ends=8)
    through(st, [(1252, 298), (1330, 292), (1300, 345), (1278, 392), (1250, 400)], ch=8)                    # thumbhole
    parts = [mat(bevel(st, 0.5, 1), M['body'])]
    strut = tprism('strut', cp([(1200, 470), (1330, 430), (1500, 420), (1500, 445), (1340, 455), (1225, 500)], 4), 11.0, top=3, bot=3, ends=3)
    parts.append(mat(bevel(strut, 0.4, 1), M['grey']))
    for sgn in (1, -1):
        parts.append(kplate([(1300, 255), (1480, 248), (1480, 285), (1300, 290)], sgn, 18.0, 2.4, M['body']))      # comb
        parts.append(kplate([(1410, 275), (1450, 273), (1452, 298), (1410, 300)], sgn, 20.4, 1.6, M['grey'], ch=1))
        parts.append(kplate([(1300, 300), (1330, 296), (1300, 395), (1272, 398)], sgn, 18.0, 2.6, M['grey']))                  # thumbhole rim
        parts.append(kplate([(1340, 320), (1395, 302), (1420, 330), (1370, 390), (1345, 392)], sgn, 18.0, 2.6, M['grey']))    # Z strut
        parts.append(kplate([(1330, 405), (1400, 390), (1490, 395), (1490, 420), (1340, 430)], sgn, 18.0, 2.6, M['grey']))   # lower rail
        parts.append(kplate([(1395, 255), (1470, 252), (1470, 270), (1395, 273)], sgn, 20.4, 1.6, M['steel'], ch=1))
        parts.append(kplate([(1400, 345), (1480, 340), (1480, 420), (1420, 425)], sgn, 18.0, 2.0, M['body']))
        for x in (1420, 1450):
            parts.append(kplate([(x, 480), (x + 15, 480), (x + 15, 492), (x, 492)], sgn, 11.0, 2.0, M['an'], ch=0))
    pad = tprism('pad', cp([(1490, 232), (1555, 238), (1570, 260), (1570, 500), (1550, 515), (1490, 510)], 8), 20.0, top=12, bot=12, ends=7)
    parts.append(mat(bevel(pad, 0.4, 1), M['rub']))
    for sgn in (1, -1):
        for y in range(270, 500, 18):
            parts.append(kplate([(1540, y), (1566, y), (1566, y + 4), (1540, y + 4)], sgn, 20.0, 1.0, M['rub'], ch=0))
    return belt(join('Stock', parts), Z(370), Z(372), 0.8)

def build_mount():
    m = tprism('Mount', cp([(1070, 262), (1088, 200), (1092, 172), (1140, 172), (1142, 205), (1150, 245), (1200, 248), (1205, 262)], 4), 12.0, top=3, bot=1, ends=3)
    through(m, [(1100, 215), (1132, 213), (1138, 245), (1098, 248)], ch=3)
    return mat(bevel(m, 0.4, 1), M['steel'])

def build_scope():
    za = Z(160)
    t = plathe('Scope', [(X(980), 0), (X(980), 20), (X(1235), 20), (X(1235), 0)], 16, za)
    parts = [mat(t, M['lgrey'])]
    hood = tprism('hood', cp([(765, 112), (850, 102), (955, 106), (985, 132), (985, 190), (960, 214), (775, 214), (765, 200)], 6), 34.0, top=14, bot=12, ends=6)
    cut(hood, plathe('hi', [(X(755), 0), (X(755), 30), (X(800), 30), (X(800), 0)], 16, za))
    parts.append(mat(bevel(hood, 0.5, 1), M['body']))
    for sgn in (1, -1):
        parts.append(kplate([(800, 130), (930, 125), (950, 150), (930, 195), (800, 195)], sgn, 34.0, 2.4, M['body']))   # side facet plate
        parts.append(kplate([(940, 135), (975, 140), (975, 185), (940, 190)], sgn, 34.0, 2.0, M['grey'], ch=2))
    for k in range(3):
        parts.append(mat(box('vent', X(800 + 10 * k + 4), X(800 + 10 * k), -30, 30, za + 40, za + 48), M['an']))
    eye = plathe('eye', [(X(1225), 0), (X(1225), 22), (X(1245), 22), (X(1250), 28), (X(1275), 28), (X(1275), 0)], 16, za)
    cut(eye, plathe('ei', [(X(1260), 0), (X(1260), 22), (X(1290), 22), (X(1290), 0)], 16, za))
    parts.append(mat(bevel(eye, 0.4, 1), M['steel']))
    for x in range(1250, 1272, 5):
        parts.append(mat(plathe('er', [(X(x), 0), (X(x), 28.6), (X(x + 2), 28.6), (X(x + 2), 0)], 16, za), M['an']))
    drum = cyl('drum', (X(1030), za), 21.0, 16, 30, 'Y', 16)
    parts.append(mat(bevel(drum, 0.6, 1), M['steel']))
    for k in range(12):
        a = 2 * pi * k / 12
        parts.append(mat(box('dr', X(1030) + 21 * cos(a) - 1.5, X(1030) + 21 * cos(a) + 1.5, 16, 30, za + 21 * sin(a) - 1.5, za + 21 * sin(a) + 1.5), M['an']))
    top = cyl('topt', (X(1035), 0), 18.0, za + 18, za + 44, 'Z', 16)
    parts.append(mat(bevel(top, 0.6, 1), M['steel']))
    parts.append(mat(cyl('topt2', (X(1175), 0), 12.0, za + 18, za + 34, 'Z', 16), M['steel']))
    parts.append(mat(plathe('ring', [(X(1120), 0), (X(1120), 23), (X(1150), 23), (X(1150), 0)], 16, za), M['an']))
    glass = mat(plathe('ScopeGlass', [(X(780), 0), (X(780), 31), (X(782), 31), (X(782), 0)], 16, za), M['glass'])
    g1 = mat(plathe('GlowObj', [(X(772), 0), (X(772), 35), (X(776), 35), (X(776), 0)], 16, za), M['cyan'])
    cut(g1, plathe('g1i', [(X(765), 0), (X(765), 30), (X(785), 30), (X(785), 0)], 16, za))
    g2 = mat(plathe('GlowEye', [(X(1270), 0), (X(1270), 25), (X(1274), 25), (X(1274), 0)], 16, za), M['cyan'])
    cut(g2, plathe('g2i', [(X(1265), 0), (X(1265), 20), (X(1280), 20), (X(1280), 0)], 16, za))
    return join('Scope', parts), glass, g1, g2

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Barrel'] = build_barrel(); O['Receiver'] = build_receiver(); log('front')
    O['Bolt'] = build_bolt(); O['Hand'] = build_hand(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Mount'] = build_mount(); O['Scope'], O['ScopeGlass'], O['GlowObj'], O['GlowEye'] = build_scope()
    O['Trigger'] = mat(bevel(tprism('Trigger', cp([(1100, 358), (1110, 358), (1112, 380), (1100, 386), (1104, 372)], 1), 3.0, top=1, bot=1, ends=1), 0.3, 1), M['steel'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('V-114', 16), lambda u, v, s=sgn: ((X(900) if s > 0 else X(1010)) - s * u, s * 15.2, Z(490) + v)))
        d.append(place(text_mesh('SERPENT', 10), lambda u, v, s=sgn: ((X(920) if s > 0 else X(1010)) - s * u, s * 20.2, Z(380) + v)))
        d.append(place(text_mesh('VS-114 / SNR', 8), lambda u, v, s=sgn: ((X(900) if s > 0 else X(1040)) - s * u, s * 22.2, Z(250) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'VeistSerpent', dict(Decals='Receiver', Brake='Barrel', Barrel='Receiver', Hand='Receiver', Mag='Receiver',
                                          Grip='Receiver', Stock='Receiver', Mount='Receiver', Scope='Mount', ScopeGlass='Scope',
                                          GlowObj='Scope', GlowEye='Scope'),
                  {'Trigger': P3(1105, 358), 'Bolt': P3(1080, 311)})

run(build_all, 'vsp')
