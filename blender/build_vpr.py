# VIPER-9X FANG bullpup SMG (series 3, #18). Ref: refs/series3/19.jpg (traced in image px, near side view).
# Working layout: brake + barrel, dark upper receiver with rail + charging handle, holo sight, tan lower with angled foregrip,
# pistol grip + trigger, magazine behind the grip (bullpup, removable), thumbhole stock with mesh butt pad, cyan ammo display.
# Run: blender -b --python build_vpr.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'vpr', 'assets_vp', 'vpr.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])
SEAMS = False

PX0, PY0, MMPX = 40, 300, 0.55
C0 = (-0.36, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.85, 1.15, 0.32), C0), 'side': (rel(0.0, 1.85, 0.0), C0), 'rear': (rel(-0.85, 1.0, 0.32), C0),
         'right': (rel(0.85, -1.2, 0.3), C0), 'detail': (rel(0.05, 0.55, 0.1), (-0.4, 0, 0.0))}
GROUPS = {'upper': ['Upper', 'Barrel', 'Sight'], 'lower': ['Lower', 'Stock'], 'attach': ['Mag', 'Trigger', 'Charger', 'Display']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
HWU, HWL, HWS = 17.0, 21.0, 23.0

def materials():
    base_materials()
    M['tan'] = worn('vpr_tan', '#a8916c', '#97815e', rough=0.62, wear='#5e5548', wear_metal=0.6, edge=1.6, patch=0.8, scratch=0.9, dirt=1.4, grain=0.15, seed=191)
    M['dk'] = worn('vpr_dk', '#333537', '#2a2c2e', metal=0.75, rough=0.45, wear='#8a8c8e', edge=1.8, patch=0.8, scratch=1.0, dirt=1.1, seed=193)
    M['bbl'] = worn('vpr_bbl', '#3c3d3e', '#323334', metal=0.9, rough=0.38, wear='#a7a9aa', edge=2.2, patch=1.0, scratch=1.0, dirt=1.4, seed=195)
    M['cyan'] = simple('VCYAN', '#40f0e0', rough=0.3, emit='#20e8d8')
    M['cyan'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 7.0
    M['glass'] = simple('VGLASS', '#06110f', rough=0.08)

def side(sgn, hw, d=0.15): return yy(sgn, hw, hw + d)

# ---------------------------------------------------------------- barrel + brake (bore at py 300)
def build_barrel():
    r = lambda px: px * MMPX
    parts = []
    br = lathe('brake', [(X(40), 0), (X(40), 20), (X(240), 20), (X(240), 0)], 8)
    spin(br, pi / 8, 0)
    cut(br, cyl('c', (0, 0), 6.5, X(260), X(20), 'X', 24))
    for sgn in (1, -1):
        for j in range(2): cut(br, prism('c', smooth(PP([(70 + j * 70, 280), (120 + j * 70, 280), (125 + j * 70, 320), (65 + j * 70, 320)]), 1), 'Y', *yy(sgn, 4, 30)))
    parts.append(mat(bevel(br, 1.2, 2), M['dk']))
    for x0 in (200, 225):
        parts.append(mat(bevel(lathe('ring', [(X(x0), 0), (X(x0), 21.5), (X(x0 + 14), 21.5), (X(x0 + 14), 0)], 40), 0.6, 2), M['dk']))
    parts.append(mat(lathe('bbl', [(X(240), 0), (X(240), 14), (X(560), 14), (X(560), 0)], 40), M['bbl']))
    parts.append(mat(bevel(lathe('col', [(X(360), 0), (X(360), 19), (X(470), 19), (X(470), 0)], 40), 1.0, 2), M['bbl']))
    kn = lathe('kn', [(X(470), 0), (X(470), 24)] + [(X(472 + k * 3), 24 + (1.0 if k % 2 else 0)) for k in range(14)] + [(X(515), 24), (X(515), 0)], 48)
    parts.append(mat(kn, M['dk']))
    return join('Barrel', parts)

# ---------------------------------------------------------------- dark upper receiver + rail
def build_upper():
    u = plof('Upper', [(540, 212), (560, 196), (1000, 196), (1025, 212)], [(540, 330), (1025, 315)], HWU, 540, 1025, 36, 36, 0.4)
    for sgn in (1, -1):
        kgroove(u, [(800, 235), (1000, 235)], sgn, HWU, 3.0, 1.6)          # charging-handle slot
        kgroove(u, [(560, 280), (1010, 270)], sgn, HWU, 1.2, 0.8)
    parts = [mat(u, M['dk'])]
    rail = box('rail', X(1000), X(560), -12, 12, Z(196), Z(176))
    cut(rail, *[box('c', X(575 + k * 22 + 10), X(575 + k * 22), -14, 14, Z(183), Z(170)) for k in range(19)])
    parts.append(mat(bevel(rail, 0.6, 1), M['dk']))
    for sgn in (1, -1):
        for x in (640, 700, 920): parts.append(kpin((x, 230), sgn, HWU, 2.6, M['bbl']))
        # ejection / side cover
        parts.append(mat(rshell('cov', smooth(PP([(700, 250), (810, 250), (815, 330), (705, 330)]), 2), 'Y', *yy(sgn, HWU - 0.5, HWU + 4.5), R=1.6, crown=0.8, K=3), M['tan']))
        parts.append(mat(rshell('cov2', smooth(PP([(720, 268), (790, 268), (790, 290), (720, 290)]), 1), 'Y', *yy(sgn, HWU + 4.2, HWU + 5.6), R=0.6, K=3), M['tan']))
    return join('Upper', parts)

def build_charger():
    c = lathe('Charger', [(X(0), 0), (X(0), 9), (X(4), 9), (X(4), 0)], 1)
    parts = []
    h = rshell('Charger', smooth(PP([(670, 215), (720, 205), (735, 245), (700, 255), (670, 248)]), 2), 'Y', HWU + 2, HWU + 16, R=2.4, crown=1.0, K=3)
    for k in range(6): cut(h, box('c', X(680 + k * 8 + 2), X(680 + k * 8), HWU + 13, HWU + 20, Z(260), Z(200)))
    bpy.data.objects.remove(c)
    parts.append(mat(h, M['dk']))
    parts.append(mat(cyl('stem', P(700, 235), 4, HWU - 2, HWU + 3, 'Y', 16), M['bbl']))
    return join('Charger', parts)

# ---------------------------------------------------------------- holo sight
def build_sight():
    parts = []
    base = rshell('sb', smooth(PP([(570, 165), (930, 165), (930, 150), (900, 140), (600, 140), (570, 150)]), 2), 'Y', -15, 15, R=2, K=3)
    parts.append(mat(base, M['dk']))
    rear = rshell('rear', smooth(PP([(570, 140), (780, 140), (790, 110), (590, 110), (575, 120)]), 2), 'Y', -14, 14, R=3, crown=0.8, K=4)
    parts.append(mat(rear, M['dk']))
    parts.append(mat(lathe('knob', [(X(565), 0), (X(565), 8), (X(585), 8), (X(585), 0)], 24, (0, Z(125))), M['dk']))
    hood = rshell('hood', smooth(PP([(760, 140), (930, 140), (930, 60), (905, 40), (790, 40), (760, 60)]), 3), 'Y', -18, 18, R=3, crown=1.0, K=4)
    cut(hood, box('c', X(940), X(750), -12, 12, Z(118), Z(52)))
    parts.append(mat(hood, M['tan']))
    gl = box('gl', X(860), X(856), -12, 12, Z(118), Z(52))
    globals()['_VLENS'] = mat(gl, M['glass'])
    # reticle: ring + cross, emissive, on the window glass (visible from the rear and sides)
    ring = lathe('ret', [(X(855.5), 5.2), (X(855.5), 6.2), (X(855), 6.2), (X(855), 5.2)], 32, (0, Z(85)))
    spin(ring, 0, 0)
    parts.append(mat(ring, M['cyan']))
    parts.append(mat(box('rh', X(855.6), X(854.8), -8, 8, Z(85.6), Z(84.4)), M['cyan']))
    parts.append(mat(box('rv', X(855.6), X(854.8), -0.6, 0.6, Z(100), Z(70)), M['cyan']))
    for sgn in (1, -1):
        for k in range(3): parts.append(mat(bevel(prism('fin', PP([(800 + k * 18, 135), (812 + k * 18, 110), (818 + k * 18, 110), (806 + k * 18, 135)]), 'Y', *yy(sgn, 17.5, 19)), 0.3, 1), M['dk']))
        parts.append(mat(bevel(box('btn', X(918), X(898), *yy(sgn, 17.6, 20.5), Z(135), Z(120)), 0.6, 2), M['dk']))
        parts.append(kpin((880, 152), sgn, 15.2, 2.2, M['bbl']))
        # window frame on the side (cyan screen edge like the ref)
        fr = rshell('wf', smooth(PP([(770, 55), (835, 55), (835, 118), (770, 118)]), 2), 'Y', *yy(sgn, 17.4, 18.8), R=0.8, K=3)
        cut(fr, box('c', X(830), X(775), *yy(sgn, 16, 21), Z(113), Z(60)))
        parts.append(mat(fr, M['dk']))
        parts.append(mat(box('wg', X(830), X(775), *yy(sgn, 17.0, 17.5), Z(113), Z(60)), M['glass']))
        parts.append(mat(bevel(cyl('rr', P(802, 86), 14, *yy(sgn, 17.55, 17.8), 'Y', 40), 0.05, 1), M['cyan']))
        parts.append(mat(cyl('rri', P(802, 86), 12.5, *yy(sgn, 17.5, 17.9), 'Y', 40), M['glass']))
        parts.append(mat(box('rx', X(816), X(788), *yy(sgn, 17.85, 18.0), Z(87), Z(85)), M['cyan']))
        parts.append(mat(box('ry', X(803), X(801), *yy(sgn, 17.85, 18.0), Z(100), Z(72)), M['cyan']))
    sg = join('Sight', parts)
    cx, cz = P(780, 165)
    for v in sg.data.vertices:                     # 1.3x larger, 50 px forward, seated on the rail (rail top py 176)
        v.co.x = cx + (v.co.x - cx) * 1.3 + 50 * MMPX; v.co.y *= 1.3; v.co.z = cz + (v.co.z - cz) * 1.3 - 30 * MMPX
    return sg

# ---------------------------------------------------------------- tan lower: receiver hull, angled foregrip, bottom bar, pistol grip
def build_lower():
    parts = []
    hull = rshell('Lower', smooth(PP([(320, 350), (560, 305), (700, 318), (995, 300), (995, 392), (700, 392), (560, 425), (470, 445), (330, 470), (315, 420)]), 3), 'Y', -HWL, HWL, R=5, crown=2.0, K=5)
    for k in range(3):                                                         # diamond vents in the front shroud
        cx = 495 + k * 55
        cut(hull, prism('c', PP([(cx - 18, 345), (cx, 328), (cx + 18, 345), (cx, 362)]), 'Y', -40, 40))
    for sgn in (1, -1):
        kgroove(hull, [(330, 420), (470, 395), (640, 390)], sgn, HWL + 1.6, 2.0, 1.4)
        kgroove(hull, [(360, 440), (500, 415), (600, 412)], sgn, HWL + 1.6, 2.0, 1.4)
    parts.append(mat(hull, M['tan']))
    fg = rshell('fg', smooth(PP([(330, 440), (470, 420), (560, 425), (640, 560), (668, 700), (645, 738), (605, 705), (585, 610), (525, 525), (425, 475), (340, 472)]), 3), 'Y', -16, 16, R=5, crown=2.0, K=5)
    for k in range(6):                                                         # angled finger slots
        y0 = 510 + k * 34
        for sgn in (1, -1): cut(fg, prism('c', PP([(540 + k * 10, y0), (650 + k * 6, y0 + 22), (650 + k * 6, y0 + 30), (540 + k * 10, y0 + 8)]), 'Y', *yy(sgn, 14, 30)))
    parts.append(mat(fg, M['tan']))
    bar = rshell('bar', smooth(PP([(620, 690), (945, 638), (958, 668), (640, 745)]), 2), 'Y', -12, 12, R=4, crown=1.0, K=4)
    parts.append(mat(bar, M['tan']))
    pg = rshell('pg', smooth(PP([(858, 392), (990, 392), (978, 560), (988, 648), (946, 668), (905, 612), (878, 540), (866, 470), (858, 440)]), 4), 'Y', -16.5, 16.5, R=6, crown=2.4, K=5)
    swell(pg, 915, 520, 70, 120, 0.85, 0.18)
    parts.append(mat(pg, M['tan']))
    for sgn in (1, -1):
        parts.append(kpin((690, 712), sgn, 12.5, 2.4, M['dk']))
        parts.append(kpin((930, 655), sgn, 12.5, 2.4, M['dk']))
        parts.append(kpin((870, 410), sgn, HWL + 1.6, 2.4, M['dk']))
        parts.append(mat(bevel(box('sel', X(1010), X(990), *yy(sgn, HWL + 1.5, HWL + 3.5), Z(345), Z(338)), 0.4, 1), M['dk']))        # selector
        parts.append(mat(bevel(box('led', X(1060), X(1030), *yy(sgn, HWS + 1.6, HWS + 2.4), Z(318), Z(313)), 0.3, 1), M['cyan']))
    return join('Lower', parts)

def build_trigger():
    t = prism('Trigger', smooth(PP([(818, 392), (836, 392), (842, 425), (834, 462), (818, 470), (812, 462), (824, 425)]), 1), 'Y', -3.5, 3.5)
    return mat(bevel(t, 0.7, 2), M['dk'])

# ---------------------------------------------------------------- stock (thumbhole + mesh butt)
def build_stock():
    parts = []
    s = rshell('Stock', smooth(PP([(995, 300), (1020, 185), (1290, 155), (1310, 165), (1300, 520), (1270, 525), (1110, 498), (1100, 392), (995, 392)]), 4), 'Y', -HWS, HWS, R=6, crown=2.4, K=5)
    cut(s, prism('c', smooth(PP([(1125, 330), (1245, 305), (1260, 455), (1140, 468)]), 4), 'Y', -40, 40))
    for sgn in (1, -1):
        kgroove(s, [(1030, 240), (1280, 210)], sgn, HWS + 2.0, 1.4, 1.0)
    parts.append(mat(s, M['tan']))
    cheek = rshell('chk', smooth(PP([(1130, 470), (1250, 462), (1275, 500), (1135, 495)]), 2), 'Y', -HWS - 1.5, HWS + 1.5, R=2, K=3)
    parts.append(mat(cheek, M['rubber']))
    bp = box('butt', X(1340), X(1305), -HWS - 1, HWS + 1, Z(530), Z(150))
    cut(bp, *[box('c', X(1345), X(1335), -HWS + 2 + k * 4.4, -HWS + 4 + k * 4.4, Z(520), Z(160)) for k in range(10)])
    parts.append(mat(bevel(bp, 2.0, 2), M['rubber']))
    for sgn in (1, -1):
        sw = lathe('sw', [(0, 0), (0, 9), (3, 9), (3, 0)], 24)
        for v in sw.data.vertices: v.co.x, v.co.y = v.co.y + X(1265), sgn * (HWS + 2) + sgn * v.co.x
        for v in sw.data.vertices: v.co.z += Z(230)
        parts.append(mat(sw, M['dk']))
    return join('Stock', parts)

# ---------------------------------------------------------------- magazine (bullpup, behind the grip)
def build_mag():
    m = rshell('Mag', smooth(PP([(998, 300), (1098, 300), (1100, 650), (1000, 652)]), 2), 'Y', -11, 11, R=2.4, crown=0.6, K=4)
    cut(m, *[box('c', X(1090), X(1080), *yy(s, 10, 14), Z(560), Z(340)) for s in (1, -1)])
    parts = [mat(m, M['dk'])]
    parts.append(mat(bevel(box('fp', X(1104), X(994), -12.5, 12.5, Z(660), Z(640)), 1.0, 2), M['dk']))
    return join('Mag', parts)

def build_display():
    d = rshell('Display', smooth(PP([(815, 262), (972, 262), (972, 318), (815, 318)]), 2), 'Y', HWL - 0.5, HWL + 3, R=1.6, K=3)
    parts = [mat(d, M['dk'])]
    parts.append(mat(box('scr', X(965), X(822), HWL + 2.9, HWL + 3.1, Z(312), Z(268)), M['glass']))
    t = place(text_mesh('32/96', 44), lambda u, v: (X(894) - u, HWL + 6.2, Z(292) + v))
    parts.append(mat(t, M['cyan']))
    return join('Display', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Upper'] = build_upper(); O['Charger'] = build_charger(); O['Sight'] = build_sight(); O['OpticLens'] = _VLENS; log('upper')
    O['Lower'] = build_lower(); O['Trigger'] = build_trigger(); O['Stock'] = build_stock(); O['Mag'] = build_mag(); O['Display'] = build_display(); log('lower')
    def both(txt, w, cpx, py, y):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('VIPER-9X', 70, 1150, 245, HWS + 2.6) + both('FANG', 26, 1120, 268, HWS + 2.6) + both('C-CAL 9mm AP', 46, 890, 345, HWL + 2.2)
    d += [place(text_mesh('V-9X MAG', 30), lambda u, v: (X(1050) - u, 11.6, Z(620) + v))]
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'ViperSMG', dict(Decals='Lower'),
                  {'Mag': P3(1050, 305), 'Trigger': P3(830, 398), 'Charger': P3(700, 235), 'Display': P3(890, 290)})

run(build_all, 'vpr')
