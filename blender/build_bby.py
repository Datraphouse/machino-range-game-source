# BABY BOUNCER compact grenade launcher (Rare Grade). Ref: Rare Grade/Baby Bouncer.jpg, crop 220,100,1070,600, de-sheared
# y' = y + 0.13 x, x1.4 (refs/rare/bby_grid.png). Muzzle px 30, bore y 395, 1135 px -> 760 mm (compact band).
# Identity: fat blue perforated launch tube with a finned dark muzzle collar and a dark top cover; grey receiver block with a
# glass chamber window showing a copper shell, cyan screens and a blue-button keypad module; skeletal grey front frame with an
# angled rubber fore-grip and a bottom rail bar; orange thumbhole bullpup stock under a blue top band with white stripes;
# floating holo panel on an emitter. Third-party marks replaced ("BOUNCER WORKS"). Anti-slab: oloft + belts.
import os
GID, ASSETS, GLB = 'bby', 'assets_rare_bby', 'bby.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 30, 395, 0.67
C0 = (-0.38, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.2, 0.0), C0), 'hero': (rel(1.0, 1.35, 0.35), C0),
         'q_front_hi': (rel(1.1, 1.0, 0.8), C0), 'q_rear_hi': (rel(-1.15, 0.9, 0.85), C0),
         'q_front_low': (rel(1.05, -1.15, -0.45), C0), 'q_rear_right': (rel(-1.05, -1.25, 0.36), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.3), C0), 'under': (rel(0.0, 0.002, -2.3), C0)}
GROUPS = {'upper': ['Tube', 'Cover', 'Receiver', 'Module', 'Emitter', 'Decals'], 'lower': ['Frame', 'Stock', 'Grip'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    metals('bby', body='#28448e', dark='#2c2f33', seed=4400)
    M['core'] = worn('bby_core', '#62666b', '#55595e', metal=0.9, rough=0.4, wear='#aeb2b6', wear_rough=0.22, edge=1.0, patch=0.3, scratch=0.5, dirt=0.5, seed=4407)
    M['or'] = worn('bby_or', '#b5581c', '#9c4a16', metal=0.85, rough=0.34, wear='#e09a62', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.45, dirt=0.5, seed=4408)
    M['stripe'] = simple('bby_stripe', '#e2e4e6', metal=0.3, rough=0.45)
    M['key'] = worn('bby_key', '#2d64c8', None, metal=0.6, rough=0.35, wear='#8fb0e8', edge=0.6, patch=0.2, scratch=0.2, dirt=0.3, seed=4409)

# ------------------------------------------------------------------ launch tube + muzzle collar + top cover
def build_tube():
    t = lathe('Tube', [(X(96), 26), (X(96), 36), (X(104), 38), (X(250), 38), (X(256), 41), (X(330), 41), (X(336), 44), (X(500), 44), (X(508), 40), (X(508), 26)], 16, (0, 0))
    for k in range(6):                                            # perforation field (rhythm, through holes into the bore)
        for j in range(3):
            cut(t, cyl('h', P(370 + 22 * k, 352 + 22 * j), 2.4, 30, 60, 'Y', 8))
            cut(t, cyl('h', P(370 + 22 * k, 352 + 22 * j), 2.4, -60, -30, 'Y', 8))
    parts = [mat(bevel(t, 0.5, 1), M['body'])]
    c = lathe('collar', [(X(30), 30), (X(30), 44), (X(38), 48), (X(96), 48), (X(104), 44), (X(104), 30)], 16, (0, 0))
    for k in range(12):                                           # muzzle fins: grooves around the collar
        a = 2 * pi * k / 12
        g = box('g', X(90), X(40), -2.0, 2.0, 44, 52)
        g.rotation_euler = (a, 0, 0); bpy.context.view_layer.update()
        bpy.ops.object.select_all(action='DESELECT'); g.select_set(True); bpy.context.view_layer.objects.active = g
        bpy.ops.object.transform_apply(rotation=True); cut(c, g)
    parts.append(mat(bevel(c, 0.5, 1), M['an']))
    parts.append(mat(lathe('bore', [(X(34), 24), (X(34), 30), (X(520), 30), (X(520), 24)], 16, (0, 0)), M['gm']))
    for k in range(5):                                            # rifling vanes in the mouth
        a = 2 * pi * k / 5
        v = box('v', X(90), X(36), -1.6, 1.6, 8, 26)
        v.rotation_euler = (a, 0, 0); bpy.context.view_layer.update()
        bpy.ops.object.select_all(action='DESELECT'); v.select_set(True); bpy.context.view_layer.objects.active = v
        bpy.ops.object.transform_apply(rotation=True); parts.append(mat(v, M['gm']))
    for x in (130, 170, 210, 300, 380, 440, 480):
        parts.append(mat(lathe('band', [(X(x), 40), (X(x), 46), (X(x + 10), 46), (X(x + 10), 40)], 16, (0, 0)), M['gm']))
    return join('Tube', parts)

def build_cover():
    st = [(X(30), Z(282), Z(338), 32.0, 12, 4), (X(140), Z(280), Z(336), 32.0, 12, 4), (X(140), Z(290), Z(334), 22.0, 10, 4), (X(250), Z(290), Z(334), 22.0, 10, 4), (X(250), Z(286), Z(334), 28.0, 10, 4),
          (X(366), Z(286), Z(334), 28.0, 10, 4), (X(366), Z(300), Z(336), 20.0, 8, 4), (X(430), Z(300), Z(336), 20.0, 8, 4), (X(430), Z(294), Z(336), 24.0, 8, 4), (X(500), Z(296), Z(336), 24.0, 8, 4)]
    c = oloft('Cover', st, crown=0.72, sh=0.4)
    for k in range(16):
        cut(c, box('v', X(150 + 20 * k + 10), X(150 + 20 * k), -14, 14, Z(286) - 3, Z(286) + 6))
    return mat(bevel(c, 0.5, 1), M['an'])

# ------------------------------------------------------------------ receiver block, chamber window, module, screens
def build_receiver():
    st = [(X(500), Z(296), Z(650), 34.0, 14, 10), (X(560), Z(290), Z(650), 37.0, 15, 12), (X(820), Z(290), Z(650), 37.0, 15, 12),
          (X(820), Z(300), Z(600), 33.0, 13, 10), (X(900), Z(300), Z(600), 31.0, 12, 10)]
    r = oloft('Receiver', st, crown=0.78, sh=0.55)
    pocket(r, [(616, 336), (806, 336), (806, 434), (616, 434)], 37.0, depth=10.0, ch=8)      # chamber window bay
    pocket(r, [(520, 340), (600, 340), (600, 620), (520, 620)], 37.0, depth=3.0, ch=8)       # side door
    for k in range(9):
        pocket(r, [(830 + 7 * k, 470), (834 + 7 * k, 470), (834 + 7 * k, 590), (830 + 7 * k, 590)], 33.0, depth=2.5, ch=1)
        cut(r, box('tv', X(640 + 18 * k + 8), X(640 + 18 * k), -20, 20, Z(290) - 3, Z(290) + 4))
    parts = [mat(bevel(r, 0.6, 1), M['core'])]
    for sgn in (1, -1):
        parts.append(kplate([(530, 350), (590, 350), (590, 610), (530, 610)], sgn, 34.0, 2.6, M['an'], ch=6, rim=3.0, depth=1.4))
        parts.append(kplate([(616, 436), (806, 436), (806, 470), (616, 470)], sgn, 37.0, 2.0, M['an'], ch=3))
        for k in range(4):
            parts.append(kplate([(604 + 60 * k, 576), (630 + 60 * k, 576), (630 + 60 * k, 640), (604 + 60 * k, 640)], sgn, 37.0, 2.6, M['an'], ch=3))
        for x, y in ((612, 330), (812, 330), (612, 480), (812, 480), (540, 630), (880, 620)):
            parts.append(kpin((x, y), sgn, 37.0, 2.4, M['bare']))
    return join('Receiver', parts)

def build_chamber():
    shell = rod((X(640), 0, Z(388)), (X(720), 0, Z(388)), 20.0, M['brass'], 20)
    cap = rod((X(720), 0, Z(388)), (X(744), 0, Z(388)), 16.0, M['copper'], 20)
    glass = mat(box('ChamberGlass', X(806), X(616), -28.5, 28.5, Z(434), Z(336)), M['glass'])
    return join('Mag', [shell, cap]), glass

def build_module():
    m = oloft('Module', [(X(650), Z(486), Z(566), 46.0, 8, 8), (X(890), Z(486), Z(566), 46.0, 8, 8)], crown=0.9, sh=0.5)
    parts = [mat(bevel(m, 0.6, 1), M['an'])]
    keys = []
    for sgn in (1, -1):
        for j in range(2):
            for k in range(7):
                x0 = 668 + 31 * k; y0 = 500 + 30 * j
                keys.append(kplate([(x0, y0), (x0 + 20, y0), (x0 + 20, y0 + 16), (x0, y0 + 16)], sgn, 46.0, 2.4, M['key'], ch=3))
    parts += keys
    return join('Module', parts)

def build_screens():
    out = []
    for sgn in (1, -1):
        for x0, y0, w, h in ((716, 440, 50, 34), (782, 440, 44, 34), (808, 364, 22, 40)):
            out.append(mat(box('s', X(x0 + w), X(x0), *yy(sgn, 37.0, 37.6), Z(y0 + h), Z(y0)), M['cyan']))
    return join('GlowScreens', out)

# ------------------------------------------------------------------ front frame + grip, stock, emitter, rail
FRAME = [(212, 462), (500, 462), (500, 640), (660, 640), (900, 620), (900, 668), (420, 742), (380, 736), (300, 530), (240, 500)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 6), 20.0, top=6, bot=8, ends=8)
    through(f, [(330, 494), (470, 494), (470, 640), (448, 662), (418, 662)], ch=8)          # big fore-grip window
    through(f, [(520, 650), (640, 650), (640, 660), (520, 664)], ch=2)
    for k in range(14):
        x0 = 510 + 26 * k
        pocket(f, [(x0, 646), (x0 + 12, 646), (x0 + 12, 660), (x0, 660)], 20.0, depth=2.5, ch=1)
    for k in range(6):
        pocket(f, [(220 + 18 * k, 470), (230 + 18 * k, 470), (230 + 18 * k, 486), (220 + 18 * k, 486)], 20.0, depth=2.5, ch=1)
    parts = [mat(bevel(f, 0.6, 1), M['core'])]
    for sgn in (1, -1):
        for x, y in ((400, 712), (560, 690), (760, 668), (230, 480), (490, 480)):
            parts.append(kpin((x, y), sgn, 20.0, 2.6, M['bare']))
        parts.append(kplate([(380, 470), (480, 470), (480, 488), (380, 488)], sgn, 20.0, 1.4, M['an'], ch=2))
    return belt(join('Frame', parts), Z(560), Z(566), 4.0)

def build_grip():
    g = tprism('Grip', smooth(PP([(296, 520), (340, 520), (426, 710), (390, 724), (352, 716)]), 1), 19.0, top=0, bot=8, ends=8)
    parts = [mat(bevel(g, 0.8, 1), M['rub'])]
    for sgn in (1, -1):
        for k in range(8):
            y0 = 548 + 20 * k; x0 = 312 + 0.45 * (y0 - 520)
            parts.append(kplate([(x0, y0), (x0 + 30, y0), (x0 + 34, y0 + 9), (x0 + 4, y0 + 9)], sgn, 19.0, 2.0, M['rub'], ch=2))
    return join('Grip', parts)

STOCK = [(820, 336), (1120, 314), (1150, 340), (1150, 560), (1100, 572), (920, 650), (790, 690), (780, 640), (840, 620), (900, 560), (880, 450)]
def build_stock():
    s = tprism('Stock', smooth(PP(STOCK), 1), 16.0, top=14, bot=10, ends=10)
    through(s, [(896, 444), (960, 444), (966, 500), (906, 504)], ch=14)                     # thumbhole
    through(s, [(1010, 540), (1060, 490), (1080, 510), (1028, 558)], ch=4)                   # slanted slot
    pocket(s, [(1020, 420), (1060, 420), (1060, 470), (1020, 470)], 16.0, depth=3.0, ch=4)   # latch recess
    for k in range(6):
        pocket(s, [(860 + 30 * k, 590 - 10 * k), (876 + 30 * k, 590 - 10 * k), (876 + 30 * k, 616 - 10 * k), (860 + 30 * k, 616 - 10 * k)], 16.0, depth=2.5, ch=2)
    parts = [mat(bevel(s, 0.6, 1), M['or'])]
    band = oloft('band', [(X(820), Z(284), Z(340), 32.0, 13, 4), (X(960), Z(286), Z(338), 32.0, 13, 4), (X(960), Z(296), Z(338), 24.0, 10, 4), (X(1120), Z(298), Z(338), 22.0, 9, 4), (X(1150), Z(304), Z(338), 20.0, 8, 4)], crown=0.72, sh=0.4)
    for k in range(8):
        cut(band, box('bv', X(830 + 15 * k + 7), X(830 + 15 * k), -10, 10, Z(284) - 3.5, Z(284) + 4))
        cut(band, box('bw', X(980 + 18 * k + 8), X(980 + 18 * k), -8, 8, Z(296) - 2, Z(296) + 4))
    parts.append(mat(bevel(band, 0.5, 1), M['body']))
    pad = tprism('pad', cp([(1124, 300), (1166, 306), (1170, 560), (1130, 568)], 6), 20.0, top=8, bot=8, ends=6)
    for k in range(8):
        pocket(pad, [(1150, 380 + 22 * k), (1172, 380 + 22 * k), (1172, 390 + 22 * k), (1150, 390 + 22 * k)], 16.0, depth=2.5, ch=1)
    parts.append(mat(bevel(pad, 0.5, 1), M['body']))
    for sgn in (1, -1):
        parts.append(kplate([(1000, 342), (1016, 342), (992, 412), (976, 412)], sgn, 16.0, 0.5, M['stripe'], ch=0, bev=0.2))
        parts.append(kplate([(1032, 342), (1048, 342), (1024, 412), (1008, 412)], sgn, 16.0, 0.5, M['stripe'], ch=0, bev=0.2))
        parts.append(kplate([(840, 360), (920, 360), (920, 400), (840, 400)], sgn, 16.0, 1.6, M['an'], ch=4))
        for k in range(6):
            x0 = 990 + 22 * k
            parts.append(kplate([(x0, 430), (x0 + 9, 430), (x0 + 9, 540 - 6 * k), (x0, 540 - 6 * k)], sgn, 16.0, 2.6, M['gm'], ch=2))
        for x, y in ((1100, 450), (1100, 470)):
            parts.append(kplate([(x - 10, y - 6), (x + 10, y - 6), (x + 10, y + 6), (x - 10, y + 6)], sgn, 16.0, 1.6, M['gm'], ch=1))
    return belt(join('Stock', parts), Z(420), Z(426), 4.0)

def build_emitter():
    e = tprism('Emitter', cp([(738, 238), (870, 238), (884, 258), (884, 290), (730, 290)], 6), 18.0, top=6, bot=2, ends=4)
    parts = [mat(bevel(e, 0.5, 1), M['an'])]
    parts.append(mat(bevel(cyl('knob', P(820, 258), 9.0, 18, 23, 'Y', 16), 0.5, 1), M['gm']))
    rail = tprism('rail', cp([(500, 276), (880, 276), (880, 296), (500, 296)], 2), 13.0, top=3, bot=0, ends=2)
    for k in range(22):
        cut(rail, box('c', X(510 + 16 * k + 8), X(510 + 16 * k), -16, 16, Z(284), Z(270)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    for x0 in (600, 690):                                     # flip-up iron sights
        parts.append(mat(bevel(tprism('ir', cp([(x0, 254), (x0 + 36, 254), (x0 + 42, 278), (x0 - 6, 278)], 4), 10.0, top=3, bot=0, ends=3), 0.3, 1), M['gm']))
    return join('Emitter', parts)

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Cover'] = build_cover(); O['Receiver'] = build_receiver(); log('upper')
    O['Mag'], O['ChamberGlass'] = build_chamber(); O['Module'] = build_module(); O['GlowScreens'] = build_screens(); O['Emitter'] = build_emitter()
    pan = tprism('GlowHolo', cp([(666, 110), (782, 110), (790, 126), (790, 226), (670, 216)], 4), 0.8, top=0, bot=0, ends=0)
    for v in pan.data.vertices:
        v.co.x, v.co.y = X(728) + v.co.y, (v.co.x - X(728))
    O['GlowHolo'] = mat(pan, M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(168)), 1.6, X(728) - 1.2, X(728) + 1.2, 'X', 16), M['dot'])
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(318, 492), (334, 492), (340, 512), (330, 528), (322, 526), (326, 510)]), 1), 'Y', -3.2, 3.2), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('BOUNCER WORKS - PROJECT 9', 150), lambda u, v, s=sgn: (X(140) - s * u, s * 44.4, Z(360) + v)))
        d.append(place(text_mesh('BB-40', 26), lambda u, v, s=sgn: (X(1020) - s * u, s * 30.2, Z(476) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(728), 1), round(Z(168), 1))
    return finish(O, 'BabyBouncer', dict(Decals='Tube', GlowHolo='Emitter', OpticDot='Emitter', GlowScreens='Receiver', ChamberGlass='Receiver'),
                  {'Trigger': P3(322, 492), 'Mag': P3(690, 388)})

run(build_all, 'bby')
