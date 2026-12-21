# TEAMAKER bullpup rifle with under-launcher (Rare Grade). Ref: Rare Grade/Teamaker.jpg, crop 120,60,1350,560, sheared k=0.1,
# x0.85 (refs/rare/tmk_grid.png). Muzzle px 5, bore y 225, ~1040 px -> ~990 mm.
# Identity: prong flash hider, twin-port muzzle block, long upper shroud with a slot, slotted handguard over an exposed
# wire bay, under-launcher with knurled cap and finger grooves, deployed bipod, bullpup receiver with brass bolt parts,
# skeletal grip frame, curved mag, red-dot and a tall butt pad. Third-party text replaced with original decals.
import os
GID, ASSETS, GLB = 'tmk', 'assets_rare_tmk', 'tmk.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 225, 0.95
C0 = (-0.5, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.4, 0.0), C0), 'hero': (rel(1.2, 1.55, 0.42), C0),
         'q_front_hi': (rel(1.25, 1.12, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.0, 0.95), C0),
         'q_front_low': (rel(1.25, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.4, 0.4), C0),
         'front': (rel(2.4, 0.0, 0.0), C0), 'rear': (rel(-2.4, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.4), C0), 'under': (rel(0.0, 0.002, -2.4), C0)}
GROUPS = {'upper': ['Muzzle', 'Shroud', 'Receiver', 'Optic', 'Decals'], 'lower': ['Launcher', 'Frame', 'Mag', 'Trigger', 'Bipod'],
          'attach': ['Wires', 'Bolt', 'OpticGlass']}

def materials():
    base_materials()
    metals('tmk', body='#5a6676', dark='#33363b', seed=8100)
    M['steel'] = worn('tmk_steel', '#6e737a', '#5f646b', metal=1.0, rough=0.33, wear='#c0c5ca', wear_rough=0.15, edge=1.0, patch=0.35, scratch=0.6, dirt=0.5, seed=8108)
    M['brass'] = worn('tmk_brass', '#8c7550', '#7a6544', metal=1.0, rough=0.3, wear='#d8c090', wear_rough=0.15, edge=0.9, patch=0.3, scratch=0.5, dirt=0.5, seed=8110)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_muzzle():
    zb = Z(225)
    h = plathe('fh', [(X(5), 0), (X(5), 11), (X(45), 11), (X(50), 14), (X(80), 14), (X(80), 0)], 12, zb)
    cut(h, plathe('fhb', [(X(-5), 0), (X(-5), 7), (X(60), 7), (X(60), 0)], 12, zb))
    for sgn in (1, -1):
        cut(h, box('prong', X(35), X(-5), -3, 3, *((zb + 14, zb + 2) if sgn > 0 else (zb - 2, zb - 14))))
        cut(h, box('prongs', X(35), X(-5), *sorted((sgn * 2, sgn * 14)), zb + 3, zb - 3))
    parts = [mat(bevel(h, 0.3, 1), M['steel'])]
    blk = tprism('Muzzle', cp([(75, 140), (160, 135), (165, 275), (75, 270)], 6), 21.0, top=8, bot=9, ends=6)
    cut(blk, cyl('mport', (0, Z(165)), 17.0, X(60), X(120), 'X', 12))
    parts.insert(0, mat(bevel(blk, 0.4, 1), M['an']))
    parts.append(mat(bevel(plathe('mport_ring', [(X(70), 0), (X(70), 22), (X(85), 22), (X(85), 0)], 12, Z(165)), 0.3, 1), M['steel']))
    for x in (90, 130):
        for sgn in (1, -1):
            parts.append(kplate([(x, 150), (x + 8, 150), (x + 8, 260), (x, 260)], sgn, 21.0, 2.6, M['gm'], ch=1))
    return join('Muzzle', parts)

SHROUD = [(150, 120), (170, 110), (380, 112), (440, 120), (700, 118), (720, 128), (720, 200), (150, 200)]
def build_shroud():
    s = tprism('Shroud', cp(SHROUD, 8), 27.0, top=12, bot=0, ends=6)
    pocket(s, [(450, 168), (700, 166), (700, 178), (450, 180)], 30.0, depth=4.0, ch=1)
    parts = [mat(bevel(s, 0.4, 1), M['body'])]
    parts.append(mat(bevel(box('scap', X(440), X(390), -22, 22, Z(104), Z(116)), 2.0, 1), M['steel']))
    for x in range(180, 700, 55):
        parts.append(mat(bevel(box('stop', X(x + 30), X(x), -14, 14, Z(106 + (x > 440) * 6), Z(114 + (x > 440) * 6)), 2.0, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kplate([(175, 150), (440, 150), (440, 180), (180, 184)], sgn, 27.0, 2.0, M['gm'], ch=2))
        for x in range(180, 720, 45):
            parts.append(kplate([(x, 186), (x + 5, 186), (x + 5, 200), (x, 200)], sgn, 27.0, 2.6, M['an'], ch=1))
        parts.append(kpin((200, 175), sgn, 27.0, 5.0, M['steel']))
    # slotted handguard below the bay
    h = tprism('hg', cp([(160, 232), (520, 232), (520, 282), (160, 282)], 5), 32.0, top=3, bot=8, ends=5)
    for k in range(8):
        through(h, [(215 + 38 * k, 245), (240 + 38 * k, 245), (240 + 38 * k, 255), (215 + 38 * k, 255)], ch=2)
        through(h, [(225 + 38 * k, 262), (250 + 38 * k, 262), (250 + 38 * k, 270), (225 + 38 * k, 270)], ch=2)
    parts.append(mat(bevel(h, 0.4, 1), M['an']))
    parts.append(mat(bevel(plathe('barrel', [(X(140), 0), (X(140), 13), (X(560), 13), (X(560), 0)], 12, Z(225)), 0.3, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('bayrail', X(560), X(160), *sorted((sgn * 24, sgn * 30)), Z(200), Z(206)), 1.0, 1), M['gm']))
    return belt(join('Shroud', parts), Z(140), Z(142), 1.2)

def build_wires():
    out = []
    for k in range(5):
        y = -16 + 8 * k
        pts = [(X(200 + 6 * k), y, Z(212)), (X(260), y, Z(222 - 3 * k)), (X(330), y, Z(210 + 2 * k)), (X(400), y, Z(222)), (X(480), y, Z(212 + k)), (X(560), y, Z(220))]
        for a, b in zip(pts, pts[1:]):
            out.append(rod(Vector(a), Vector(b), 2.0, M['copper'], 6))
    for x in (345, 430):
        out.append(mat(bevel(box('clip', X(x + 10), X(x), -26, 26, Z(205), Z(230)), 0.8, 1), M['brass']))
    return join('Wires', out)

def build_launcher():
    zl = Z(330)
    t = plathe('Launcher', [(X(160), 0), (X(160), 31), (X(170), 35), (X(470), 35), (X(480), 31), (X(540), 31), (X(540), 0)], 12, zl)
    for k in range(7):
        x = 300 + 20 * k
        for sgn in (1, -1):
            cut(t, box('groove', X(x + 8), X(x), *sorted((sgn * 24, sgn * 40)), zl - 5, zl - 28))
    for sgn in (1, -1):
        cut(t, box('lwin', X(410), X(320), *sorted((sgn * 24, sgn * 40)), zl + 22, zl + 8))
    parts = [mat(bevel(t, 0.4, 1), M['body'])]
    parts.append(mat(bevel(plathe('lcap', [(X(150), 0), (X(150), 24), (X(160), 29), (X(215), 29), (X(215), 0)], 12, zl), 0.3, 1), M['steel']))
    for k in range(8):
        parts.append(mat(bevel(plathe('knurl', [(X(165 + 6 * k), 0), (X(165 + 6 * k), 31), (X(168 + 6 * k), 31), (X(168 + 6 * k), 0)], 12, zl), 0.2, 1), M['an']))
    for x in range(230, 470, 30):
        parts.append(mat(bevel(plathe('lrib', [(X(x), 0), (X(x), 36.5), (X(x + 5), 36.5), (X(x + 5), 0)], 12, zl), 0.2, 1), M['gm']))
    parts.append(mat(cyl('lshell', (0, zl + 14), 9.0, X(405), X(325), 'X', 12), M['brass']))
    for x in (480, 535):
        parts.append(mat(bevel(plathe('lring', [(X(x), 0), (X(x), 34), (X(x + 10), 34), (X(x + 10), 0)], 12, zl), 0.3, 1), M['gm']))
    parts.append(mat(bevel(box('lmount', X(520), X(200), -20, 20, Z(280), Z(292)), 1.5, 1), M['gm']))
    return join('Launcher', parts)

def build_bipod():
    out = [mat(bevel(box('bphinge', X(220), X(185), -24, 24, Z(368), Z(392)), 1.5, 1), M['gm'])]
    for sgn, foot in ((1, (70, 560)), (-1, (150, 575))):
        a = Vector(P3(200, 385)) + Vector((0, sgn * 18, 0)); b = Vector(P3(*foot)) + Vector((0, sgn * 26, 0))
        out.append(rod(a, b, 7.0, M['an'], 6))
        out.append(rod(a.lerp(b, 0.15), a.lerp(b, 0.7), 8.5, M['body'], 6))
        out.append(mat(bevel(box('foot', b.x + 25, b.x - 25, b.y - 10, b.y + 10, b.z + 6, b.z - 6), 1.5, 1), M['rub']))
    return join('Bipod', out)

RECV = [(500, 120), (720, 118), (820, 130), (960, 125), (975, 140), (975, 300), (840, 300), (500, 300)]
def build_receiver():
    r = tprism('Receiver', cp(RECV, 8), 43.0, top=16, bot=10, ends=8)
    through(r, [(560, 210), (800, 205), (800, 245), (570, 250)], ch=4)                        # bolt window
    pocket(r, [(840, 210), (960, 208), (960, 285), (845, 285)], 34.0, depth=3.0, ch=3)
    parts = [mat(bevel(r, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(730, 175), (820, 172), (820, 195), (735, 198)], sgn, 43.0, 2.6, M['gm'], ch=2))
        parts.append(kplate([(850, 150), (960, 148), (960, 185), (855, 188)], sgn, 43.0, 3.0, M['gm'], ch=3))
        parts.append(kplate([(865, 225), (950, 222), (950, 275), (870, 278)], sgn, 40.0, 2.0, M['an'], ch=2))
        for x in range(510, 970, 40):
            parts.append(kplate([(x, 285), (x + 6, 285), (x + 6, 300), (x, 300)], sgn, 43.0, 2.6, M['gm'], ch=1))
        for x, y in ((510, 135), (965, 140), (510, 280), (830, 290)):
            parts.append(kpin((x, y), sgn, 43.0, 2.4, M['bare']))
    for x in range(520, 960, 40):
        parts.append(mat(bevel(box('rcap', X(x + 22), X(x), -18, 18, Z(112 if x < 720 else 120), Z(122 if x < 720 else 130)), 2.0, 1), M['an']))
    pad = tprism('pad', cp([(975, 145), (1040, 150), (1042, 330), (975, 330)], 4), 36.0, top=7, bot=7, ends=5)
    parts.append(mat(bevel(pad, 0.4, 1), M['rub']))
    return belt(join('Receiver', parts), Z(240), Z(243), 1.5)

def build_bolt():
    out = [mat(cyl('bolt', (0, Z(228)), 11.0, X(780), X(580), 'X', 12), M['steel'])]
    out.append(mat(bevel(box('bcarrier', X(760), X(650), -14, 14, Z(212), Z(242)), 1.0, 1), M['brass']))
    out.append(mat(bevel(box('chandle', X(720), X(690), 14, 40, Z(225), Z(235)), 1.0, 1), M['brass']))
    return join('Bolt', out)

FRAME = [(520, 300), (716, 300), (724, 360), (750, 448), (700, 456), (560, 350), (520, 332)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 8), 22.0, top=6, bot=8, ends=8)
    through(f, [(590, 335), (705, 330), (712, 425)], ch=5)
    parts = [mat(bevel(f, 0.4, 1), M['body'])]
    g = tprism('grip', cp([(712, 305), (775, 305), (788, 440), (748, 448), (722, 360)], 6), 17.0, top=5, bot=5, ends=5)
    parts.append(mat(bevel(g, 0.4, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(735, 330), (765, 325), (775, 420), (748, 425)], sgn, 17.0, 2.0, M['an'], ch=2))
        parts.append(kplate([(540, 305), (640, 305), (630, 320), (545, 322)], sgn, 22.0, 2.0, M['gm'], ch=1))
    return join('Frame', parts)

def build_mag():
    m = tprism('Mag', cp([(830, 298), (935, 298), (930, 470), (850, 465)], 6), 20.0, top=6, bot=6, ends=6)
    parts = [mat(bevel(m, 0.4, 1), M['an'])]
    for sgn in (1, -1):
        for k in range(5):
            parts.append(kplate([(845, 330 + 26 * k), (915, 330 + 26 * k), (915, 340 + 26 * k), (848, 340 + 26 * k)], sgn, 20.0, 2.0, M['rub'], ch=1))
        parts.append(kplate([(918, 330), (928, 330), (926, 440), (916, 440)], sgn, 18.0, 2.0, M['brass'], ch=0))
    return join('Mag', parts)

def build_optic():
    o = tprism('Optic', cp([(705, 95), (720, 78), (775, 76), (790, 95), (790, 125), (705, 125)], 3), 16.0, top=4, bot=0, ends=3)
    cut(o, box('owin', X(775), X(712), -20, 20, Z(84), Z(112)))
    parts = [mat(bevel(o, 0.3, 1), M['an'])]
    parts.append(mat(bevel(box('omount', X(800), X(700), -14, 14, Z(122), Z(130)), 1.2, 1), M['gm']))
    glass = mat(box('OpticGlass', X(744), X(741), -14, 14, Z(84), Z(112)), M['glass'])
    glow = mat(box('GlowRet', X(742), X(741.5), -3, 3, Z(96), Z(100)), M['cyan'])
    return join('Optic', parts), glass, glow

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Shroud'] = build_shroud(); O['Wires'] = build_wires(); O['Launcher'] = build_launcher(); O['Bipod'] = build_bipod(); log('front')
    O['Receiver'] = build_receiver(); O['Bolt'] = build_bolt(); O['Frame'] = build_frame(); O['Mag'] = build_mag()
    O['Optic'], O['OpticGlass'], O['GlowRet'] = build_optic()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(690, 318), (700, 318), (704, 336), (697, 348), (691, 346), (694, 334)]), 1), 'Y', -2.4, 2.4), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('TEAMAKER // T-7', 24), lambda u, v, s=sgn: ((X(230) if s > 0 else X(420)) - s * u, s * 27.2, Z(140) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Teamaker', dict(Decals='Shroud', Muzzle='Shroud', Shroud='Receiver', Wires='Shroud', Launcher='Receiver', Bipod='Launcher',
                                      Frame='Receiver', Optic='Receiver', OpticGlass='Optic', GlowRet='Receiver'),
                  {'Trigger': P3(695, 318), 'Mag': P3(880, 298), 'Bolt': P3(680, 228)})

run(build_all, 'tmk')
