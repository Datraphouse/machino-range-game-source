# ANARCHIST heavy rifle (Rare Grade). Ref: Rare Grade/Anarchist.jpg, crop 0,100,1365,680, de-sheared y' = y + 0.09 x
# (refs/rare/anr_grid.png). Muzzle px 18, bore y 277, 1322 px -> 1005 mm (rifle band, upper).
# Identity: fat fluted suppressor on a neck, a gas tube cap above, an under-tube with a knurled cap inside a blue handguard
# with a ribbed rubber insert; a grey core receiver under a swept blue top shell with white slash stripes; slatted side plate;
# floating cyan holo panel on an emitter; blue guard shelf; tall box mag; angled grip; skeleton stock (blue strut + post)
# with a big see-through opening; teal cables at the rear. Anti-slab: oloft sections + belts (skill anti-slab-weapon-sculpting).
import os
GID, ASSETS, GLB = 'anr', 'assets_rare_anr', 'anr.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 18, 277, 0.76
C0 = (-0.5, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.2, 1.6, 0.4), C0),
         'q_front_hi': (rel(1.3, 1.15, 0.9), C0), 'q_rear_hi': (rel(-1.35, 1.05, 1.0), C0),
         'q_front_low': (rel(1.25, -1.35, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.5, 0.42), C0),
         'front': (rel(2.7, 0.0, 0.0), C0), 'rear': (rel(-2.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.7), C0), 'under': (rel(0.0, 0.002, -2.7), C0)}
GROUPS = {'upper': ['Supp', 'Tubes', 'Core', 'Cover', 'Emitter', 'Decals'], 'lower': ['Guard', 'Grip', 'Stock', 'Hand'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    metals('anr', body='#2c4a8a', dark='#3b3e42', seed=4200)     # body = painted cobalt blue metal
    M['core'] = worn('anr_core', '#5a5d61', '#4c4f53', metal=0.9, rough=0.4, wear='#a6aaae', wear_rough=0.22, edge=1.0, patch=0.3, scratch=0.5, dirt=0.5, seed=4207)
    M['stripe'] = simple('anr_stripe', '#d8dadc', metal=0.3, rough=0.45)
    M['teal'] = worn('anr_teal', '#2fa8a0', None, metal=0.0, rough=0.5, wear='#5fd0c8', wear_metal=0.0, edge=0.3, patch=0.2, scratch=0.1, dirt=0.3, seed=4208)

# ------------------------------------------------------------------ suppressor + tubes
def build_supp():
    s = lathe('Supp', [(X(18), 0), (X(18), 21), (X(24), 24.5), (X(300), 24.5), (X(308), 20), (X(320), 20), (X(320), 0)], 24, (0, 0))
    cut(s, cyl('bore', (0, 0), 6, X(0), X(40), 'X', 16))
    parts = [mat(bevel(s, 0.5, 1), M['an'])]
    for k in range(8):                                    # flutes: flat 45-deg facets cut along the can
        a = 2 * pi * k / 8
        for x0, x1 in ((60, 140), (160, 250)):
            c = box('fl', X(x1), X(x0), -2.2, 2.2, 22.4, 28)
            c.rotation_euler = (a, 0, 0); bpy.context.view_layer.update()
            bpy.ops.object.select_all(action='DESELECT'); c.select_set(True); bpy.context.view_layer.objects.active = c
            bpy.ops.object.transform_apply(rotation=True)
            cut(parts[0], c)
    for x in (52, 100, 148, 196, 244, 286):                                       # raised bands (rhythm along the can)
        parts.append(mat(lathe('band', [(X(x), 0), (X(x), 26.5), (X(x + 8), 26.5), (X(x + 8), 0)], 24, (0, 0)), M['gm']))
    parts.append(mat(lathe('neck', [(X(318), 0), (X(318), 14), (X(326), 16), (X(384), 16), (X(384), 0)], 16, (0, 0)), M['gm']))
    parts.append(mat(lathe('ring', [(X(18), 6), (X(18), 22), (X(28), 22), (X(28), 6)], 24, (0, 0)), M['bare']))
    return join('Supp', parts)

def build_tubes():
    zt = Z(230); zu = Z(392)
    t = lathe('gas', [(X(296), 0), (X(296), 10), (X(302), 13), (X(334), 13), (X(334), 10), (X(400), 10), (X(400), 0)], 16, (0, zt))
    u = lathe('under', [(X(345), 0), (X(345), 17), (X(352), 19.5), (X(410), 19.5), (X(410), 16), (X(700), 16), (X(700), 0)], 20, (0, zu))
    parts = [mat(bevel(t, 0.4, 1), M['gm']), mat(bevel(u, 0.4, 1), M['an'])]
    for k in range(12):   # knurled caps: flat ridges (rhythm)
        a = 2 * pi * k / 12
        parts.append(mat(box('kn', X(330), X(304), -1.4, 1.4, 12.6, 14.6), M['gm']))
        o = parts[-1]; o.rotation_euler = (a, 0, 0); o.location = (0, 0, zt - 0)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.transform_apply(location=True, rotation=True)
        parts.append(mat(box('kn2', X(370), X(350), -1.6, 1.6, 18.6, 21.0), M['gm']))
        o = parts[-1]; o.rotation_euler = (a, 0, 0); o.location = (0, 0, zu)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.transform_apply(location=True, rotation=True)
    return join('Tubes', parts)

# ------------------------------------------------------------------ core receiver (grey) + blue top shell
def build_core():
    st = [(X(376), Z(186), Z(352), 24.0, 14, 9), (X(400), Z(186), Z(356), 26.0, 15, 10), (X(720), Z(190), Z(356), 27.0, 15, 10),
          (X(720), Z(196), Z(380), 29.0, 15, 10), (X(900), Z(196), Z(384), 29.0, 15, 10), (X(900), Z(214), Z(402), 26.0, 14, 9),
          (X(1100), Z(220), Z(402), 26.0, 14, 9), (X(1100), Z(226), Z(368), 24.0, 14, 9), (X(1140), Z(226), Z(368), 24.0, 14, 9)]
    c = oloft('Core', st, crown=0.8, sh=0.5)
    pocket(c, [(520, 300), (720, 300), (720, 346), (520, 346)], 27.0, depth=3.5, ch=4)       # slatted bay
    pocket(c, [(740, 300), (860, 296), (860, 334), (740, 338)], 29.0, depth=2.5, ch=4)
    pocket(c, [(960, 296), (1094, 296), (1094, 340), (960, 340)], 26.0, depth=4.0, ch=5)    # cable channel
    parts = [mat(bevel(c, 0.6, 1), M['core'])]
    for sgn in (1, -1):
        for k in range(9):                                                                      # slats (rhythm)
            x0 = 530 + 21 * k
            parts.append(kplate([(x0, 304), (x0 + 9, 304), (x0 + 9, 342), (x0, 342)], sgn, 23.5, 3.0, M['gm'], ch=1.5))
        parts.append(kplate([(400, 250), (500, 250), (500, 296), (400, 296)], sgn, 26.0, 2.4, M['gm'], ch=6))
        parts.append(kplate([(760, 340), (880, 340), (880, 372), (760, 372)], sgn, 29.0, 2.0, M['an'], ch=4))
        for x, y in ((412, 262), (488, 262), (412, 288), (790, 356), (850, 356), (1040, 350), (1120, 300)):
            parts.append(kpin((x, y), sgn, 29.0 if 700 < x < 900 else 26.0, 2.4, M['bare']))
        parts.append(kpin((842, 364), sgn, 31.0, 6.0, M['gm'], h=3.0))                         # selector boss
    return join('Core', parts)

def build_shell():
    st = [(X(384), Z(172), Z(250), 31.0, 13, 5), (X(470), Z(170), Z(300), 33.0, 15, 5), (X(600), Z(166), Z(300), 33.5, 16, 5),
          (X(690), Z(150), Z(298), 34.0, 17, 5), (X(880), Z(152), Z(296), 34.0, 17, 5), (X(880), Z(176), Z(296), 31.0, 14, 5),
          (X(1100), Z(236), Z(286), 31.0, 10, 5)]
    s = oloft('Cover', st, crown=0.7, sh=0.4)
    through(s, [(474, 214), (544, 214), (544, 226), (474, 226)], ch=5)                         # front slot
    cut(s, box('notch', X(900), X(860), -40, 40, Z(250), Z(150)))                               # gap at the emitter post
    for k in range(6):                                                                           # cover vent row (rhythm)
        x0 = 560 + 26 * k
        pocket(s, [(x0, 262), (x0 + 14, 262), (x0 + 14, 286), (x0, 286)], 33.5, depth=2.6, ch=2)
    pocket(s, [(400, 282), (870, 282), (870, 290), (400, 290)], 33.0, depth=2.2, ch=1)            # lower lip groove
    def top_px(x): return 166 - (x - 600) * 16 / 90 if x < 690 else 150 + (x - 690) * 2 / 190
    for k in range(7):                                                                           # top vents (top-view layers)
        x0 = 700 + 24 * k
        zt = Z(top_px(x0 + 6))
        cut(s, box('tv', X(x0 + 12), X(x0), -9, 9, zt - 3.0, zt + 10))
    for k in range(5):
        x0 = 410 + 36 * k
        cut(s, box('tv2', X(x0 + 18), X(x0), -14, -4, Z(176) - 3.0, Z(176) + 12))
    parts = [mat(bevel(s, 0.6, 1), M['body'])]
    rail = tprism('rail', cp([(388, 160), (620, 160), (620, 176), (388, 176)], 2), 11.0, top=2, bot=0, ends=2)
    for k in range(15):
        cut(rail, box('c', X(396 + 15 * k + 7), X(396 + 15 * k), -14, 14, Z(168), Z(154)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    for sgn in (1, -1):   # white slash stripes (thin proud decals on the shell sides)
        for x0 in (775, 805):
            parts.append(kplate([(x0 - 9, 240), (x0 + 5, 240), (x0 - 6, 282), (x0 - 20, 282)], sgn, 34.0, 0.5, M['stripe'], ch=0, bev=0.2))
    return join('Cover', parts)

def build_emitter():
    e = tprism('Emitter', cp([(890, 166), (1040, 166), (1056, 196), (1056, 250), (886, 250)], 6), 22.0, top=8, bot=2, ends=5)
    through(e, [(950, 200), (1030, 200), (1030, 236), (950, 236)], ch=6)                       # see-through bay under the panel
    parts = [mat(bevel(e, 0.5, 1), M['body'])]
    parts.append(mat(bevel(tprism('post', cp([(900, 156), (960, 156), (966, 172), (900, 172)], 3), 12.0, top=3, bot=0, ends=2), 0.4, 1), M['gm']))
    parts.append(mat(bevel(tprism('post2', cp([(988, 156), (1030, 156), (1036, 172), (988, 172)], 3), 12.0, top=3, bot=0, ends=2), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        for k in range(4):
            parts.append(kplate([(910 + 10 * k, 206), (916 + 10 * k, 206), (916 + 10 * k, 240), (910 + 10 * k, 240)], sgn, 22.0, 1.4, M['gm'], ch=0.6))
    return join('Emitter', parts)

# ------------------------------------------------------------------ handguard, guard shelf, mag, grip, stock
def build_hand():
    h = oloft('Hand', [(X(412), Z(352), Z(436), 27.0, 10, 12), (X(690), Z(352), Z(430), 28.0, 10, 12)], crown=0.95, sh=0.5)
    parts = [mat(bevel(h, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(456, 364), (672, 364), (672, 428), (456, 428)], sgn, 26.0, 2.6, M['rub'], ch=8))
        for k in range(6):
            x0 = 482 + 32 * k
            parts.append(kplate([(x0, 372), (x0 + 12, 372), (x0 + 12, 420), (x0, 420)], sgn, 28.6, 2.4, M['rub'], ch=4))
    return belt(join('Hand', parts), Z(396), Z(402), 4.0)

def build_guard():
    g = tprism('Guard', cp([(722, 352), (936, 380), (936, 440), (900, 440), (900, 400), (790, 400), (790, 440), (722, 440)], 6), 27.0, top=6, bot=6, ends=8)
    parts = [mat(bevel(g, 0.6, 1), M['body'])]
    return join('Guard', parts)

def build_mag():
    m = oloft('Mag', [(X(770), Z(400), Z(600), 16.0, 4, 6), (X(900), Z(400), Z(600), 16.0, 4, 6)], crown=1.0, sh=0.5)
    parts = [mat(bevel(m, 0.6, 1), M['an'])]
    parts.append(mat(bevel(oloft('base', [(X(762), Z(598), Z(618), 18.5, 4, 5), (X(906), Z(598), Z(618), 18.5, 4, 5)]), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(800, 470), (880, 470), (880, 590), (800, 590)], sgn, 16.0, 1.8, M['gm'], ch=6, rim=2.0, depth=1.0))
        parts.append(kplate([(830, 420), (842, 450), (854, 420)], sgn, 16.0, 1.2, M['stripe'], ch=0, bev=0.2))
        for k in range(8):
            parts.append(kplate([(886, 416 + 18 * k), (898, 416 + 18 * k), (898, 424 + 18 * k), (886, 424 + 18 * k)], sgn, 16.0, 1.2, M['gm'], ch=0.5))
    return belt(join('Mag', parts), Z(450), Z(454), 2.5)

def build_grip():
    g = tprism('Grip', smooth(PP([(992, 398), (1060, 398), (1080, 450), (1098, 532), (1042, 536), (1026, 490), (1000, 440)]), 1), 16.0, top=0, bot=8, ends=8)
    parts = [mat(bevel(g, 0.8, 1), M['gm'])]
    for sgn in (1, -1):
        parts.append(kplate([(1006, 422), (1058, 420), (1084, 516), (1046, 520)], sgn, 16.0, 1.6, M['rub'], ch=5, rim=2.0, depth=0.8))
    return belt(join('Grip', parts), Z(440), Z(445), 3.0)

def build_stock():
    b = oloft('Stock', [(X(1128), Z(228), Z(362), 23.0, 14, 8), (X(1300), Z(232), Z(360), 21.0, 14, 8), (X(1300), Z(236), Z(436), 19.0, 12, 8),
                        (X(1342), Z(246), Z(430), 18.0, 12, 8)], crown=0.78, sh=0.5)
    pocket(b, [(1180, 250), (1290, 250), (1290, 340), (1180, 340)], 22.0, depth=3.5, ch=8)
    parts = [mat(bevel(b, 0.6, 1), M['body'])]
    s = tprism('strut', cp([(930, 552), (1300, 412), (1312, 436), (948, 586)], 4), 12.0, top=5, bot=5, ends=4)
    parts.append(mat(bevel(s, 0.5, 1), M['body']))
    parts.append(mat(bevel(tprism('pad', cp([(1330, 244), (1348, 244), (1348, 432), (1330, 432)], 4), 19.0, top=5, bot=5, ends=3), 0.5, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(1190, 260), (1280, 260), (1280, 330), (1190, 330)], sgn, 18.5, 2.4, M['core'], ch=6))
        for k in range(5):
            parts.append(kplate([(1316, 300 + 24 * k), (1326, 300 + 24 * k), (1326, 312 + 24 * k), (1316, 312 + 24 * k)], sgn, 19.0, 1.2, M['gm'], ch=0.6))
        for x, y in ((1140, 240), (1140, 350), (1294, 350), (1110, 494), (1290, 430)):
            parts.append(kpin((x, y), sgn, 22.0 if y < 400 else 12.0, 2.2, M['bare']))
    return join('Stock', parts)

def build_cables():
    out = []
    for dz in (0, 10):
        out.append(tube_path('cab', [(X(a), 23.0, Z(b + dz)) for a, b in [(964, 330), (1000, 312), (1040, 320), (1080, 306), (1124, 316)]], 2.6, M['teal'], 8))
    for x in (980, 1060):
        out.append(mat(bevel(box('clip', X(x + 8), X(x), 20, 27, Z(340), Z(300)), 0.3, 1), M['gm']))
    return join('Cables', out)

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['Tubes'] = build_tubes(); O['Core'] = build_core(); O['Cover'] = build_shell(); log('upper')
    O['Emitter'] = build_emitter(); O['Cables'] = build_cables()
    pan = tprism('GlowHolo', cp([(926, 100), (996, 100), (1002, 116), (1002, 176), (926, 176)], 4), 1.0, top=0, bot=0, ends=0)
    for v in pan.data.vertices:   # stand the panel up facing the shooter: x (thin) <-> y (wide)
        v.co.x, v.co.y = X(964) + v.co.y, (v.co.x - X(964))
    O['GlowHolo'] = mat(pan, M['cyan'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(138)), 1.5, X(964) - 1.4, X(964) + 1.4, 'X', 16), M['dot'])
    O['Hand'] = build_hand(); O['Guard'] = build_guard(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(962, 392), (978, 392), (984, 414), (974, 432), (966, 430), (970, 412)]), 1), 'Y', -3.2, 3.2), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('ANARCHIST', 60), lambda u, v, s=sgn: (X(1196) - s * u, s * 21.0, Z(282) + v)))
        d.append(place(text_mesh('HX-04 FREEFIRE', 80), lambda u, v, s=sgn: (X(1000) - s * u, s * 26.2, Z(392) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(964), 1), round(Z(138), 1))
    return finish(O, 'Anarchist', dict(Decals='Core', GlowHolo='Emitter', OpticDot='Emitter', Cables='Core'),
                  {'Trigger': P3(966, 392), 'Mag': P3(836, 400)})

run(build_all, 'anr')
