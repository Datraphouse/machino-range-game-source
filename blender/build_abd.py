# ABBADON - void-core sniper rifle (Legendary Grade). Ref: Legendary Grade/Abbadon ref.jpg, left profile crop 315,180,1345,475
# (refs/leg/abd_grid.png). Muzzle px 8, bore y 85, ~1000 px -> ~1220 mm.
# Identity: crimson-rust receiver/stock + weathered gunmetal; long open-frame handguard with an EXPOSED void-purple energy core
# (arcing lightning, coils, cables); angled grey muzzle shroud over a twin tube muzzle + thin under-rod; long under-rail ending in a
# down-swept spur; twin rear sight fins; boxy offset optic; glowing bolt rod into a boxy stock with a horned insignia; tall
# back-swept butt plate; thumbhole lower; side magazine under the stock.
import os
GID, ASSETS, GLB = 'abd', 'assets_leg_abd', 'abd.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 85, 1.22
C0 = (-0.6, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 3.2, 0.0), C0), 'hero': (rel(1.4, 1.9, 0.5), C0),
         'q_front_hi': (rel(1.6, 1.4, 1.1), C0), 'q_rear_hi': (rel(-1.7, 1.3, 1.2), C0),
         'q_front_low': (rel(1.5, -1.6, -0.6), C0), 'q_rear_right': (rel(-1.5, -1.8, 0.5), C0),
         'front': (rel(3.2, 0.0, 0.0), C0), 'rear': (rel(-3.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 3.2), C0), 'under': (rel(0.0, 0.002, -3.2), C0)}
GROUPS = {'upper': ['Muzzle', 'Frame', 'Core', 'Receiver', 'Scope', 'Decals'], 'lower': ['Rail', 'Stock', 'Lower', 'Bolt'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    shiny('abd', body='#7a2a26', dark='#2a2c30', trim='#8c9096', seed=7100, rough=0.34)
    M['crim'] = M['body']
    M['gun2'] = worn('abd_gun2', '#4a4e54', '#3c4046', metal=1.0, rough=0.3, wear='#c4c8cc', wear_rough=0.14, edge=1.0, patch=0.4, scratch=0.5, dirt=0.5, rust=0.12, seed=7110)
    M['rustx'] = worn('abd_rust', '#6a2420', '#4e1c1a', metal=0.9, rough=0.42, wear='#b07060', wear_rough=0.2, edge=1.4, patch=0.8, scratch=0.6, dirt=0.7, rust=0.5, pits=0.5, seed=7111)
    energy('void', '#c050ff', 10.0)
    energy('voidc', '#f0c0ff', 16.0)
    M['decal'] = simple('abd_decal', '#c8c4bc', rough=0.6)

def build_muzzle():
    parts = []
    for z, r in ((Z(78), 11.0), (Z(94), 11.0)):          # twin muzzle tubes (front view: stacked bores)
        t = lathe('t', [(X(6), 6), (X(6), r), (X(10), r + 1.2), (X(150), r + 1.2), (X(156), r)], 8, (0, 0))
        t.rotation_euler.x = pi / 8; bpy.context.view_layer.update()
        bpy.ops.object.select_all(action='DESELECT'); t.select_set(True); bpy.context.view_layer.objects.active = t
        bpy.ops.object.transform_apply(rotation=True); t.location.z = z; bpy.ops.object.transform_apply(location=True)
        cut(t, cyl('b', (0, z), 6.0, X(0), X(170), 'X', 16))
        parts.append(mat(bevel(t, 0.4, 1), M['gm']))
    for k in range(3):
        parts.append(mat(bevel(box('band', X(30 + 34 * k + 8), X(30 + 34 * k), -14, 14, Z(102), Z(70)), 1.2, 1), M['an']))
    sh = tprism('shroud', cp([(128, 74), (230, 66), (238, 70), (238, 104), (200, 104), (150, 98), (128, 90)], 4), 17.0, top=7, bot=3, ends=4)
    through(sh, [(176, 80), (214, 76), (214, 92), (176, 94)], ch=3)
    parts.append(mat(bevel(sh, 0.5, 1), M['bare']))
    rod = lathe('rod', [(X(40), 0), (X(40), 4.5), (X(48), 5.5), (X(70), 5.5), (X(74), 4), (X(232), 4), (X(232), 0)], 8, (0, Z(117)))
    parts.append(mat(bevel(rod, 0.3, 1), M['gm']))
    parts.append(mat(bevel(cyl('rodtip', (0, Z(117)), 6.5, X(42), X(60), 'X', 8), 0.5, 1), M['an']))
    return join('Muzzle', parts)

def build_frame():
    # long open frame: top spine plate + lower crimson rail beam; the core sits in the open window between
    top = oloft('top', [(X(230), Z(66), Z(72), 15.0, 3, 1), (X(250), Z(58), Z(72), 20.0, 4, 2), (X(560), Z(58), Z(72), 20.0, 4, 2)], crown=0.75)
    parts = [mat(bevel(top, 0.5, 1), M['bare'])]
    for k in range(6):
        parts.append(mat(bevel(cyl('scr', P(270 + 50 * k, 62), 2.0, -21.5, 21.5, 'Y', 10), 0.3, 1), M['an']))
    low = oloft('low', [(X(140), Z(100), Z(128), 18.0, 5, 4), (X(170), Z(98), Z(130), 22.0, 9, 8), (X(560), Z(98), Z(130), 22.0, 9, 8)], crown=0.82)
    for k in range(5):
        pocket(low, [(190 + 70 * k, 106), (240 + 70 * k, 106), (240 + 70 * k, 122), (190 + 70 * k, 122)], 22.0, depth=2.2, ch=2)
    parts.append(mat(bevel(low, 0.6, 1), M['rustx']))
    for sgn in (1, -1):
        parts.append(kplate([(240, 72), (540, 72), (540, 76), (240, 76)], sgn, 19.0, 3.0, M['gm'], ch=0, bev=0.3))     # window lip top
        parts.append(kplate([(240, 95), (540, 95), (540, 99), (240, 99)], sgn, 19.0, 3.0, M['gm'], ch=0, bev=0.3))     # window lip bottom
        for x in (300, 380, 460):                                                                                 # window ribs
            parts.append(kplate([(x, 72), (x + 10, 72), (x + 10, 99), (x, 99)], sgn, 18.0, 3.6, M['an'], ch=1))
        for k in range(8):
            parts.append(kpin((160 + 52 * k, 124), sgn, 22.0, 1.8, M['bare']))
    return belt(join('Frame', parts), Z(112), Z(116), 3.0)

def build_core():
    """exposed void core: inner cylinder, coil rings, cable bundle (static), lightning is separate (GlowArcs)"""
    parts = []
    c = lathe('core', [(X(245), 0), (X(245), 9), (X(535), 9), (X(535), 0)], 12, (0, Z(85)))
    parts.append(mat(c, M['an']))
    for k in range(14):
        x = 255 + 20 * k
        parts.append(mat(lathe('coil', [(X(x), 9), (X(x), 12.5), (X(x + 6), 12.5), (X(x + 6), 9)], 10, (0, Z(85))), M['copper' if k % 3 else 'bare']))
    for sgn in (1, -1):
        for j, zz in enumerate((79, 91)):
            parts.append(tube_path('cab', [P3(250, zz) + Vector((0, sgn * (11 + 2 * j), 0)), P3(340, zz + 3) + Vector((0, sgn * (12 + j), 0)),
                                           P3(430, zz - 2) + Vector((0, sgn * (12 + 2 * j), 0)), P3(530, zz) + Vector((0, sgn * (11 + j), 0))], 1.8, M['hose'], 6))
    parts.append(mat(bevel(box('spine', X(535), X(245), -4, 4, Z(99), Z(72)), 0.5, 1), M['an']))
    return join('Core', parts)

def build_receiver():
    st = [(X(540), Z(66), Z(130), 22.0, 8, 6), (X(560), Z(48), Z(132), 26.0, 16, 10), (X(700), Z(48), Z(132), 26.0, 16, 10),
          (X(720), Z(60), Z(118), 22.0, 8, 6), (X(760), Z(70), Z(104), 18.0, 6, 5)]
    r = oloft('Receiver', st, crown=0.74, sh=0.5)
    pocket(r, [(600, 62), (680, 60), (690, 92), (600, 94)], 26.0, depth=3.0, ch=4)          # insignia recess (left)
    parts = [mat(bevel(r, 0.6, 1), M['crim'])]
    for sgn in (1, -1):
        parts.append(kplate([(600, 74), (650, 66), (672, 74), (650, 84), (600, 84)], sgn, 23.6, 2.0, M['gm'], ch=2))   # arrow insignia
        parts.append(kplate([(560, 98), (700, 98), (700, 128), (560, 128)], sgn, 26.0, 2.4, M['gm'], ch=4))
        parts.append(kplate([(704, 100), (742, 92), (742, 112), (704, 118)], sgn, 22.0, 2.0, M['an'], ch=2))
        for x, y in ((566, 56), (694, 56), (566, 122), (694, 122)): parts.append(kpin((x, y), sgn, 26.0, 2.2, M['bare']))
    for x0, h in ((462, 40), (506, 30)):                                                                          # sight fins
        f = tprism('fin', cp([(x0, h + 6), (x0 + 22, h), (x0 + 40, h), (x0 + 40, 60), (x0, 60)], 3), 7.0, top=3, bot=0, ends=2)
        parts.append(mat(bevel(f, 0.4, 1), M['crim']))
    ch = tprism('chl', cp([(720, 64), (760, 64), (760, 74), (720, 74)], 2), 10.0, top=2, bot=1, ends=1)
    parts.append(mat(bevel(ch, 0.3, 1), M['bare']))
    return belt(join('Receiver', parts), Z(94), Z(98), 3.0)

def build_scope():
    s = tprism('Scope', cp([(596, 8), (700, 4), (706, 12), (706, 44), (596, 46)], 5), 22.0, top=13, bot=8, ends=5)
    cut(s, box('lensbay', X(590), X(610), -15, 15, Z(38), Z(14)))
    cut(s, box('epbay', X(700), X(712), -13, 13, Z(36), Z(14)))
    for k in range(4):
        pocket(s, [(626 + 18 * k, 16), (634 + 18 * k, 16), (634 + 18 * k, 38), (626 + 18 * k, 38)], 22.0, depth=2.0, ch=1)
    parts = [mat(bevel(s, 0.6, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(640, 34), (700, 34), (700, 46), (640, 46)], sgn, 22.0, 2.4, M['crim'], ch=2))
        parts.append(mat(bevel(cyl('knob', P(680, 26), 6.0, *sorted((sgn * 22, sgn * 28)), 'Y', 12), 0.4, 1), M['bare']))
    mount = tprism('mount', cp([(612, 46), (700, 46), (690, 60), (620, 60)], 3), 12.0, top=2, bot=0, ends=2)
    parts.append(mat(bevel(mount, 0.4, 1), M['gm']))
    return join('Scope', parts)

def build_rail():
    r = oloft('Rail', [(X(135), Z(132), Z(148), 14.0, 4, 3), (X(150), Z(130), Z(150), 16.0, 6, 8), (X(540), Z(130), Z(150), 16.0, 6, 8)], crown=0.85)
    for k in range(14):
        cut(r, box('tooth', X(160 + 27 * k + 10), X(160 + 27 * k), -18, 18, Z(152), Z(146)))
    parts = [mat(bevel(r, 0.5, 1), M['gun2'])]
    spur = tprism('spur', cp([(490, 148), (545, 148), (545, 160), (530, 186), (514, 186), (506, 160)], 4), 13.0, top=3, bot=3, ends=3)
    parts.append(mat(bevel(spur, 0.5, 1), M['crim']))
    for sgn in (1, -1):
        parts.append(kplate([(180, 135), (480, 135), (480, 139), (180, 139)], sgn, 16.0, 0.6, M['decal'], ch=0, bev=0.2))
    return belt(join('Rail', parts), Z(140), Z(143), 2.5)

def build_lower():
    G = [(560, 130), (700, 132), (700, 142), (660, 142), (650, 182), (700, 186), (720, 160), (740, 150), (800, 150), (830, 196),
         (830, 206), (760, 214), (690, 236), (650, 262), (640, 282), (576, 282), (566, 250), (560, 160)]
    g = tprism('Lower', cp(G, 10), 21.0, top=10, bot=10, ends=8)
    through(g, [(652, 146), (690, 148), (690, 176), (656, 178)], ch=6)              # trigger guard window
    through(g, [(730, 160), (790, 158), (810, 196), (760, 204), (712, 214), (708, 190)], ch=8)   # thumbhole
    for k in range(3):
        pocket(g, [(584 + 14 * k, 200), (590 + 14 * k, 200), (590 + 14 * k, 270), (584 + 14 * k, 270)], 21.0, depth=2.4, ch=1)
    parts = [mat(bevel(g, 0.7, 1), M['gun2'])]
    for sgn in (1, -1):
        parts.append(kplate([(572, 144), (640, 144), (640, 186), (572, 186)], sgn, 21.0, 3.0, M['crim'], ch=4, rim=3, depth=1.4))
        parts.append(kplate([(690, 216), (760, 206), (820, 200), (822, 206), (760, 214), (700, 232)], sgn, 21.0, 2.0, M['an'], ch=2))
        for x, y in ((580, 140), (636, 190), (596, 276), (700, 140)): parts.append(kpin((x, y), sgn, 21.0, 2.0, M['bare']))
    return belt(belt(join('Lower', parts), Z(196), Z(200), 3.0), Z(250), Z(254), 3.0)

def build_stock():
    S = [(780, 72), (980, 66), (986, 72), (986, 200), (840, 204), (820, 150), (790, 140), (780, 110)]
    s = tprism('Stock', cp(S, 12), 31.0, top=16, bot=10, ends=8)
    for x in (880, 930):
        kgroove(s, [(x, 80), (x, 190)], 1, 26.0); kgroove(s, [(x, 80), (x, 190)], -1, 26.0)
    parts = [mat(bevel(s, 0.6, 1), M['gun2'])]
    top = oloft('scap', [(X(770), Z(66), Z(86), 24.0, 8, 2), (X(930), Z(62), Z(86), 31.0, 11, 2), (X(980), Z(62), Z(86), 31.0, 11, 2)], crown=0.75)
    parts.append(mat(bevel(top, 0.5, 1), M['crim']))
    butt = tprism('butt', cp([(984, 52), (1000, 40), (1008, 44), (1004, 200), (996, 214), (984, 206)], 3), 35.0, top=10, bot=10, ends=4)
    parts.append(mat(bevel(butt, 0.5, 1), M['rub']))
    for sgn in (1, -1):
        parts.append(kplate([(820, 96), (980, 92), (980, 198), (846, 200), (826, 150)], sgn, 31.0, 2.0, M['an'], ch=5, rim=4, depth=1.2))
        # horned insignia (raised): central post + two horns + crossbar
        parts.append(kplate([(856, 104), (862, 104), (862, 150), (856, 150)], sgn, 31.6, 1.2, M['bare'], ch=0, bev=0.25))
        parts.append(kplate([(836, 110), (884, 110), (884, 116), (836, 116)], sgn, 31.6, 1.2, M['bare'], ch=0, bev=0.25))
        parts.append(kplate([(836, 116), (842, 116), (846, 140), (840, 140)], sgn, 31.6, 1.2, M['bare'], ch=0, bev=0.25))
        parts.append(kplate([(876, 116), (882, 116), (878, 140), (872, 140)], sgn, 31.6, 1.2, M['bare'], ch=0, bev=0.25))
        parts.append(kplate([(842, 96), (848, 96), (858, 110), (852, 110)], sgn, 31.6, 1.2, M['bare'], ch=0, bev=0.25))
        parts.append(kplate([(876, 96), (870, 96), (860, 110), (866, 110)], sgn, 31.6, 1.2, M['bare'], ch=0, bev=0.25))
        for x, y in ((830, 100), (972, 100), (972, 192), (850, 194)): parts.append(kpin((x, y), sgn, 33.0, 2.0, M['bare']))
    return belt(belt(join('Stock', parts), Z(150), Z(154), 3.0), Z(184), Z(188), 3.0)

def build_bolt():
    b = lathe('Bolt', [(X(700), 0), (X(700), 4.0), (X(780), 4.0), (X(780), 0)], 10, (0, Z(88)))
    parts = [mat(b, M['bare'])]
    for x in (712, 766):
        parts.append(mat(bevel(lathe('nut', [(X(x), 0), (X(x), 7.5), (X(x + 12), 7.5), (X(x + 12), 0)], 8, (0, Z(88))), 0.5, 1), M['gm']))
    return join('Bolt', parts)

def build_mag():
    m = tprism('Mag', cp([(826, 204), (912, 202), (916, 250), (828, 250)], 5), 20.0, top=2, bot=9, ends=5)
    for k in range(4):
        pocket(m, [(840 + 18 * k, 212), (848 + 18 * k, 212), (848 + 18 * k, 240), (840 + 18 * k, 240)], 20.0, depth=2.4, ch=1)
    return belt(mat(bevel(m, 0.5, 1), M['an']), Z(236), Z(240), 2.0)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Frame'] = build_frame(); O['Core'] = build_core(); O['Receiver'] = build_receiver(); log('upper')
    O['Scope'] = build_scope(); O['Rail'] = build_rail(); O['Lower'] = build_lower(); O['Stock'] = build_stock()
    O['Bolt'] = build_bolt(); O['Mag'] = build_mag()
    a = []
    for sgn in (1, -1):
        a += arcs(X(250), X(530), Z(76), Z(94), sgn * 13.5, M['void'], n=5, seed=3 + (sgn > 0))
    a += bolt(P3(700, 88) + Vector((0, 0, 0)), P3(706, 88) + Vector((0, 0, 3)), M['voidc'], 9, r=0.6, kinks=4, fork=False)
    O['GlowArcs'] = join('GlowArcs', a)
    O['GlowCore'] = mat(lathe('GlowCore', [(X(248), 0), (X(248), 9.6), (X(532), 9.6), (X(532), 0)], 12, (0, Z(85))), M['void'])
    O['GlowTips'] = join('GlowTips', [mat(cyl('tip', (0, Z(88)), 5.0, X(x) - 2, X(x) + 2, 'X', 12), M['voidc']) for x in (700, 780)])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(26)), 1.4, X(604) - 1.0, X(604) + 1.0, 'X', 12), M['dot'])
    O['GlowLens'] = mat(cyl('GlowLens', (0, Z(26)), 10.0, X(603) - 0.5, X(603) + 0.5, 'X', 16), M['void'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(664, 142), (674, 142), (676, 160), (668, 172), (662, 170), (666, 158)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('ABBADON // VOID CORE', 150), lambda u, v, s=sgn: ((X(260) if s > 0 else X(410)) - s * u, s * 22.3, Z(114) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Abbadon', dict(Decals='Frame', GlowArcs='Frame', GlowCore='Frame', GlowTips='Receiver', GlowLens='Scope', OpticDot='Scope'),
                  {'Trigger': P3(666, 142), 'Mag': P3(870, 204), 'Bolt': P3(740, 88)})

run(build_all, 'abd')
