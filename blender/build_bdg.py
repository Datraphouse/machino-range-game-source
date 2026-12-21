# BULLDAWG energy bullpup (Rare Grade). Ref: Rare Grade/Bulldawg.jpg, crop 0,140,1366,560, de-sheared y' = y + 0.1 x
# (refs/rare/bdg_grid.png). Muzzle px 8, bore y 277, 1337 px -> 882 mm (rifle band).
# Identity: long square-section shroud with two rows of stadium slots, a clawed 3-window muzzle brake, braided copper lines
# with brass ferrules, a blue-steel bullpup receiver with a cradle window holding a glowing cyan cell, a 4-bar ammo counter,
# a hooded holo optic on a riser, a dark anodised lower with a hook hand-stop, a through trigger guard, rubber side panels,
# a skeletal stepped stock top and a gear badge. Anti-slab: built from oloft chamfered sections (skill anti-slab-weapon-sculpting).
# Run: blender -b --python build_bdg.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'bdg', 'assets_rare_bdg', 'bdg.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 277, 0.66
C0 = (-0.45, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.2, 1.6, 0.4), C0),
         'q_front_hi': (rel(1.3, 1.15, 0.9), C0), 'q_rear_hi': (rel(-1.35, 1.05, 1.0), C0),
         'q_front_low': (rel(1.25, -1.35, -0.5), C0), 'q_rear_right': (rel(-1.25, -1.5, 0.42), C0),
         'front': (rel(2.7, 0.0, 0.0), C0), 'rear': (rel(-2.7, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.7), C0), 'under': (rel(0.0, 0.002, -2.7), C0)}
GROUPS = {'upper': ['Brake', 'Shroud', 'Lines', 'Receiver', 'Rail', 'Optic', 'Decals'], 'lower': ['Lower', 'Grip', 'Panels'],
          'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    metals('bdg', body='#435060', dark='#262a2f', seed=4100)

# ------------------------------------------------------------------ muzzle brake (clawed, 3 windows)
def build_brake():
    st = [(X(8), Z(236), Z(326), 17.0, 9, 7), (X(60), Z(236), Z(326), 18.5, 9, 7), (X(60), Z(240), Z(322), 17.0, 8, 6),
          (X(182), Z(240), Z(322), 17.0, 8, 6), (X(182), Z(236), Z(326), 19.5, 9, 7), (X(200), Z(236), Z(326), 19.5, 9, 7)]
    b = oloft('Brake', st, crown=0.8)
    cut(b, cyl('bore', (0, 0), 7.0, X(0), X(210), 'X', 20))
    through(b, [(14, 256), (44, 256), (44, 304), (14, 304)], ch=4)                       # claw mouth
    for x0 in (74, 110, 144):
        through(b, [(x0, 246), (x0 + 20, 246), (x0 + 26, 304), (x0 + 6, 304)], ch=3)     # slanted windows
    cut(b, box('notch', X(36), X(6), -30, 30, Z(236), Z(244)))                            # top claw step
    parts = [mat(bevel(b, 0.6, 1), M['gm'])]
    parts.append(mat(bevel(oloft('ring', [(X(196), Z(232), Z(330), 21.5, 4, 4), (X(212), Z(232), Z(330), 21.5, 4, 4)], crown=0.92), 0.4, 1), M['bare']))
    return join('Brake', parts)

# ------------------------------------------------------------------ shroud (hollow square beam, 2 slot rows, inner barrel)
def build_shroud():
    st = [(X(205), Z(241), Z(320), 15.5, 11, 8), (X(470), Z(238), Z(319), 16.5, 11, 8), (X(470), Z(236), Z(321), 17.5, 12, 8),
          (X(805), Z(232), Z(320), 18.5, 12, 8)]
    s = oloft('Shroud', st, crown=0.72, sh=0.45)
    cut(s, oloft('hollow', [(X(200), Z(250), Z(310), 11.5, 6, 6), (X(800), Z(250), Z(310), 12.5, 6, 6)], crown=1.0))
    mat(s, M['body'])
    fr = []
    for sgn in (1, -1):              # raised slot frames: width steps along the shroud (law 5), slots cut through them too
        for x0 in (300, 400, 500):
            fr.append(kplate([(x0, 248), (x0 + 84, 248), (x0 + 84, 318), (x0, 318)], sgn, 16.5, 2.2, M['gm'], ch=6, rim=3.0, depth=1.4))
    s = join('Shroud', [s] + fr)
    for x0 in (308, 408, 508):
        through(s, [(x0, 254), (x0 + 68, 254), (x0 + 68, 266), (x0, 266)], ch=5)
        through(s, [(x0 + 4, 299), (x0 + 72, 299), (x0 + 72, 311), (x0 + 4, 311)], ch=5)
    for x0 in (230, 640, 720):   # small vent pairs keep the rhythm under 40 mm
        through(s, [(x0, 256), (x0 + 22, 256), (x0 + 22, 264), (x0, 264)], ch=3)
    parts = [bevel(s, 0.6, 1)]
    sp = oloft('spine', [(X(330), Z(234), Z(244), 5.0, 2.5, 0), (X(780), Z(229), Z(244), 6.0, 2.5, 0)], crown=0.8)   # raised top spine
    parts.append(mat(bevel(sp, 0.3, 1), M['gm']))
    parts.append(mat(lathe('barrel', [(X(830), 0), (X(830), 7.5), (X(200), 7.5), (X(200), 0)], 20), M['bare']))
    for x in (300, 400, 500, 600):  # barrel support spiders inside
        parts.append(mat(box('sp', X(x + 6), X(x), -12.5, 12.5, -3, 3), M['gm']))
    for k in range(16):              # pin row between the slot rows (rhythm), outside the frames
        x = 240 + 36 * k
        if 296 < x < 388 or 396 < x < 488 or 496 < x < 588: continue
        for sgn in (1, -1):
            parts.append(kpin((x, 284), sgn, 17.0, 2.2, M['bare'], h=2.4))
    for sgn in (1, -1):              # top-edge strips + side rib below the slots
        parts.append(kplate([(220, 283), (800, 283), (800, 289), (220, 289)], sgn, 17.0, 1.6, M['gm'], ch=2))
    for x in (215, 795, 600, 700):
        parts.append(mat(bevel(oloft('col', [(X(x - 6), Z(233), Z(323), 20.5, 4, 4), (X(x + 6), Z(233), Z(323), 20.5, 4, 4)]), 0.4, 1), M['gm']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ braided lines (+y side, as in the ref)
def build_lines():
    y = 22.0; out = []
    up = [(600, 262), (640, 254), (668, 234), (720, 240), (768, 262), (800, 266), (884, 266)]
    lo = [(600, 302), (650, 306), (700, 309), (748, 300), (790, 292), (884, 292)]
    for pts in (up, lo):
        out.append(tube_path('line', [(X(a), y, Z(b)) for a, b in pts], 3.6, M['copper'], 10))
        out.append(tube_path('line', [(X(a), -y, Z(b)) for a, b in pts[:2] + pts[-3:]], 3.6, M['copper'], 10))
        for (a, b) in (pts[0], pts[-2], pts[-1]):
            out.append(rod((X(a + 8), y, Z(b)), (X(a - 14), y, Z(b)), 4.8, M['brass'], 12))
    for x in (640, 760):
        out.append(mat(bevel(box('clip', X(x + 8), X(x), 14, 26, Z(318), Z(304)), 0.3, 1), M['gm']))
    return join('Lines', out)

# ------------------------------------------------------------------ receiver (stepped bullpup body with the cell cradle)
def build_receiver():
    st = [(X(790), Z(246), Z(332), 25.0, 12, 7), (X(890), Z(246), Z(332), 26.0, 12, 7), (X(890), Z(246), Z(332), 28.5, 13, 7),
          (X(990), Z(244), Z(332), 29.0, 13, 7), (X(990), Z(226), Z(332), 29.0, 14, 7), (X(1100), Z(198), Z(332), 30.0, 15, 7),
          (X(1260), Z(214), Z(332), 29.0, 15, 7), (X(1260), Z(216), Z(332), 27.0, 14, 7), (X(1340), Z(226), Z(332), 26.0, 13, 7),
          (X(1347), Z(236), Z(330), 24.0, 11, 6)]
    r = oloft('Receiver', st, crown=0.68, sh=0.5)
    through(r, [(1000, 232), (1248, 232), (1248, 306), (1000, 306)], ch=8)           # cell cradle window
    pocket(r, [(1220, 308), (1292, 308), (1292, 326), (1220, 326)], 29.0, depth=1.8, ch=2)
    pocket(r, [(1262, 236), (1336, 244), (1336, 322), (1262, 322)], 27.0, depth=2.5, ch=5)   # badge recess
    parts = [mat(bevel(r, 0.6, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(796, 252), (888, 252), (888, 326), (796, 326)], sgn, 26.0, 2.4, M['gm'], ch=4))     # forward side armour
        parts.append(kplate([(896, 258), (986, 258), (986, 318), (896, 318)], sgn, 28.5, 1.6, M['an'], ch=3))     # counter bezel
        parts.append(kplate([(1004, 308), (1246, 308), (1246, 318), (1004, 318)], sgn, 29.0, 1.4, M['gm'], ch=2))  # cradle sill
        parts.extend(gear_badge(1312, 286, sgn, 24.6, 13.0, M['bare']))
        for x, y in ((802, 258), (802, 320), (882, 258), (882, 320), (1010, 316), (1240, 316), (1300, 250), (1330, 318)):
            parts.append(kpin((x, y), sgn, 29.0 if x > 990 else 28.4, 2.0, M['bare']))
    # cradle bars over the cell (top & bottom rails crossing the window)
    for sgn in (1, -1):   # cradle rods on the window edges, clear of the cell
        for z in (236, 302):
            parts.append(rod((X(1000), sgn * 24, Z(z)), (X(1248), sgn * 24, Z(z)), 2.6, M['gm'], 8))
    return join('Receiver', parts)

def build_cell():
    zc = Z(268)
    cap = lathe('Mag', [(X(1004), 0), (X(1004), 28), (X(1010), 31), (X(1040), 31), (X(1046), 26), (X(1046), 0)], 24, (0, zc))
    cap2 = lathe('cap2', [(X(1176), 0), (X(1176), 26), (X(1184), 30), (X(1236), 30), (X(1244), 24), (X(1244), 0)], 24, (0, zc))
    parts = [mat(bevel(cap, 0.5, 1), M['bare']), mat(bevel(cap2, 0.5, 1), M['bare'])]
    for x in (1046, 1170):   # thin retaining rings only, the glow stays visible
        parts.append(mat(lathe('band', [(X(x), 0), (X(x), 26), (X(x + 5), 26), (X(x + 5), 0)], 24, (0, zc)), M['gm']))
    mag = join('Mag', parts)
    glow = mat(lathe('GlowCell', [(X(1044), 0), (X(1044), 24), (X(1178), 24), (X(1178), 0)], 24, (0, zc)), M['cyan'])
    return mag, glow

# ------------------------------------------------------------------ top rail
def build_rail():
    t = tprism('Rail', cp([(970, 184), (1112, 184), (1112, 200), (970, 200)], 2), 10.0, top=2, bot=0, ends=2)
    for k in range(9):
        cut(t, box('c', X(980 + 14 * k + 7), X(980 + 14 * k), -14, 14, Z(192), Z(180)))
    return mat(bevel(t, 0.3, 1), M['gm'])

# ------------------------------------------------------------------ optic (hooded holo on a riser, tunnel along X)
def build_optic():
    h = tprism('Optic', cp([(838, 104), (962, 104), (986, 132), (986, 202), (816, 202), (816, 138)], 8), 19.0, top=7, bot=2, ends=4)
    cut(h, box('tunnel', X(1000), X(800), -13.5, 13.5, Z(178), Z(118)))
    pocket(h, [(900, 150), (976, 150), (976, 194), (900, 194)], 19.0, depth=2.0, ch=3)
    parts = [mat(bevel(draft(h, 0.0, 0.18), 0.6, 1), M['gm'])]
    parts.append(mat(bevel(tprism('riser', cp([(800, 200), (980, 200), (980, 248), (800, 248)], 6), 20.0, top=4, bot=1, ends=4), 0.5, 1), M['an']))
    parts.append(mat(bevel(cyl('knob', P(828, 222), 10.0, 20, 27, 'Y', 16), 0.6, 1), M['bare']))
    parts.append(tube_path('wire', [(X(a), 20.5, Z(b)) for a, b in [(905, 140), (930, 122), (960, 128), (950, 160), (980, 190), (990, 230)]], 1.6, M['copper'], 8))
    for x, y in ((850, 190), (960, 190), (826, 240), (968, 240)):
        parts.append(kpin((x, y), 1, 19.5 if y < 200 else 20.0, 1.8, M['bare']))
        parts.append(kpin((x, y), -1, 19.5 if y < 200 else 20.0, 1.8, M['bare']))
    for k in range(4):
        parts.append(kpin((848 + 9 * k, 236), 1, 20.0, 1.4, M['bare']))
    return join('Optic', parts)

# ------------------------------------------------------------------ lower frame, grip, trigger, panels
LZR = None
LOWER = [(572, 318), (1347, 318), (1347, 434), (1112, 434), (1092, 452), (1000, 452), (990, 432), (960, 426),
         (936, 470), (906, 490), (832, 490), (764, 442), (792, 416), (762, 352), (644, 352), (602, 396), (574, 394)]
def build_lower():
    l = tprism('Lower', smooth(PP(LOWER[:2]) + [P(*q) for q in LOWER[2:]], 1), 22.0, top=3, bot=10, ends=9)
    through(l, [(882, 380), (990, 380), (990, 420), (930, 420), (882, 410)], ch=6)          # trigger guard
    through(l, [(1130, 340), (1250, 340), (1250, 356), (1130, 356)], ch=4)                  # stock lightening slot
    pocket(l, [(786, 340), (1336, 340), (1336, 350), (786, 350)], 22.0, depth=2.0, ch=1)    # seam groove
    for k in range(9):                                                                       # vent row (rhythm)
        x0 = 1010 + 34 * k
        if x0 > 1090 and x0 < 1112: continue
        pocket(l, [(x0, 330), (x0 + 18, 330), (x0 + 18, 338), (x0, 338)], 22.0, depth=2.2, ch=1)
    parts = [mat(bevel(l, 0.6, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(1100, 366), (1338, 366), (1338, 430), (1100, 430)], sgn, 22.0, 1.8, M['an'], ch=6))
        parts.append(kplate([(800, 330), (1000, 330), (1000, 372), (800, 372)], sgn, 22.0, 1.4, M['gm'], ch=4))
        for x, y in ((612, 368), (784, 432), (900, 478), (1120, 420), (1328, 420), (1328, 378), (1240, 380)):
            parts.append(kpin((x, y), sgn, 23.8 if x > 1090 else 22.0, 2.0, M['bare']))
    return belt(belt(join('Lower', parts), Z(356), Z(362), 5.0), Z(440), Z(446), 4.0)

def build_grip():
    g = tprism('Grip', smooth(PP([(982, 432), (1030, 382), (1120, 398), (1112, 500), (1020, 506), (1000, 466)]), 1), 16.0, top=0, bot=8, ends=8)
    parts = [mat(bevel(g, 0.8, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kplate([(1012, 440), (1040, 410), (1100, 420), (1096, 490), (1028, 494)], sgn, 16.0, 1.6, M['rub'], ch=4, rim=2.0, depth=0.8))
    return belt(belt(join('Grip', parts), Z(356), Z(362), 5.0), Z(440), Z(446), 4.0)

def build_panels():
    out = []
    for sgn in (1, -1):
        out.append(kplate([(818, 380), (878, 380), (884, 468), (828, 474), (810, 430)], sgn, 22.0, 2.2, M['rub'], ch=6, rim=2.0, depth=1.0))
        out.append(kplate([(1124, 378), (1234, 378), (1234, 424), (1124, 424)], sgn, 23.8, 1.8, M['rub'], ch=5, rim=2.0, depth=1.0))
    return belt(belt(join('Panels', out), Z(356), Z(362), 5.0), Z(440), Z(446), 4.0)

def build_all():
    global LZR
    LZR = (Z(508), Z(318))
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Shroud'] = build_shroud(); O['Lines'] = build_lines(); log('front')
    O['Receiver'] = build_receiver(); O['Mag'], O['GlowCell'] = build_cell(); O['Rail'] = build_rail(); O['Optic'] = build_optic(); log('upper')
    O['OpticLens'] = mat(box('OpticLens', X(902), X(900), -13, 13, Z(176), Z(120)), M['glass'])
    O['OpticDot'] = mat(cyl('OpticDot', (0, Z(148)), 1.2, X(900) - 0.1, X(900) + 0.3, 'X', 12), M['dot'])
    O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Panels'] = build_panels(); log('lower')
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(958, 384), (972, 384), (978, 404), (968, 420), (960, 418), (964, 402)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    bars = [mat(box('b', X(906 + 17 * k + 12), X(906 + 17 * k), 29.9, 30.6, Z(300), Z(276)), M['cyan']) for k in range(4)]
    O['GlowCounter'] = join('GlowCounter', bars)
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('BULLDAWG ARMS', 70), lambda u, v, s=sgn: (X(1225) - s * u, s * 29.2, Z(318) + v)))
        d.append(place(text_mesh('FC-9 CELL', 54), lambda u, v, s=sgn: (X(800) - s * u, s * 28.6, Z(332) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(901), 1), round(Z(148), 1))
    return finish(O, 'Bulldawg', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic', GlowCounter='Receiver'),
                  {'Trigger': P3(962, 384), 'Mag': P3(1124, 268)})

run(build_all, 'bdg')
