# "CHEAP BUT ACCEPTABLE" service pistol (series 3, #1). Ref: refs/series3/01.jpg (hero), 02.jpg (turnaround).
# Traced off the right profile of 02.jpg, cropped (860,30)-(1370,400) and scaled x2 = refs/series3/02_side_grid.png (grid px).
# Run: blender -b --python build_cba.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'cba', 'assets_cb', 'cba.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 40, 100, 0.21           # muzzle face at grid x 40, bore at grid y 100; slide 880 px = 185 mm
C0 = (-0.1, 0, -0.055)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.36, 0.47, 0.13), C0), 'side': (rel(0.0, 0.66, 0.0), C0), 'rear': (rel(-0.33, 0.45, 0.17), C0),
         'right': (rel(0.39, -0.58, 0.13), C0), 'detail': (rel(0.2, 0.24, 0.06), (-0.06, 0, -0.01))}
GROUPS = {'upper': ['Slide', 'Barrel', 'Decal_Slide'], 'lower': ['Frame', 'Grip', 'Guard'], 'attach': ['Trigger', 'Lever', 'Mag', 'Button']}
HW, FW, GW = 12.5, 11.5, 14.5          # half widths: slide, frame, grip (mm)
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

def materials():
    base_materials()
    M['khaki'] = worn('cba_khaki', '#77735c', '#625f4c', metal=0.3, rough=0.55, wear='#a9a79c', edge=2.8, patch=1.0, scratch=1.0, dirt=1.3, rust=1.0, pits=0.5, gouge=0.4, seed=31)
    M['rusttop'] = worn('cba_rust', '#b0622c', '#8a4a22', metal=0.25, rough=0.65, wear='#8f8c80', edge=2.8, patch=1.0, scratch=1.0, dirt=1.2, rust=1.0, pits=0.4, seed=33)
    M['stencil'] = simple('STENCIL', '#2b2b24', rough=0.7)

def build_slide():
    s = plof('Slide', [(40, 50), (60, 45), (900, 45), (920, 52)], [(40, 168), (920, 168)], [(40, HW - 1), (120, HW), (920, HW)], 40, 920, 30, 32, 0.22)
    cut(s, cyl('c', (0, Z(100)), 5.2, X(30), X(200), 'X', 24))                       # bore
    for x in (672, 707, 742, 777, 812, 847):                                             # rear serrations
        for sgn in (1, -1): kgroove(s, [(x, 52), (x, 164)], sgn, HW, 3.4, 1.3)
    for sgn in (1, -1): kgroove(s, [(40, 150), (215, 150)], sgn, HW, 1.4, 0.8)          # lower seam line
    cut(s, box('c', X(420), X(240), -6, 6, Z(60), Z(30)))                               # ejection / barrel window on top
    parts = [mat(bevel(s, 1.2, 2), M['khaki'])]
    for sgn in (1, -1):    # rusty orange upper band (paint worn down to primer), split by the serrations
        pl = kplate([(662, 47), (918, 47), (918, 150), (662, 150)], sgn, HW - 0.4, 0.7, M['rusttop'], ch=0)
        for x in (672, 707, 742, 777, 812, 847): kgroove(pl, [(x, 40), (x, 170)], sgn, HW + 0.3, 3.4, 2.2)
        parts.append(pl)
    parts.append(mat(bevel(box('top', X(900), X(60), -HW + 2, HW - 2, Z(48), Z(44)), 0.6, 2), M['rusttop']))
    # sights
    parts.append(mat(bevel(prism('fs', PP([(68, 46), (72, 24), (100, 24), (104, 46)]), 'Y', -2.6, 2.6), 0.4, 2), M['dark']))
    rs = prism('rs', PP([(862, 46), (868, 22), (902, 22), (906, 46)]), 'Y', -8, 8); cut(rs, box('c', X(904), X(860), -1.8, 1.8, Z(34), Z(18)))
    parts.append(mat(bevel(rs, 0.4, 2), M['dark']))
    # serial plate (raised rim box)
    parts.append(kplate([(538, 90), (655, 90), (655, 130), (538, 130)], 1, HW - 0.3, 0.5, M['khaki'], ch=1, rim=1.2, depth=0.4, bev=0.2))
    return join('Slide', parts)

def build_barrel():
    bz = Z(100)
    parts = [mat(lathe('Barrel', [(X(30), 0), (X(30), 6.8), (X(38), 7.2), (X(400), 7.2), (X(400), 0)], 32, (0, bz)), M['steel'])]
    # recoil spring guide rod head (lower muzzle circle)
    parts.append(mat(lathe('rod', [(X(32), 0), (X(32), 4.6), (X(40), 5.4), (X(120), 5.4), (X(120), 0)], 24, (0, Z(195))), M['steel']))
    return join('Barrel', parts)

def build_frame():
    f = plof('Frame', [(215, 168), (920, 168)], [(215, 300), (430, 300), (560, 302), (690, 300), (920, 268)], FW, 215, 920, 26, 32, 0.25)
    dust = plof('dust', [(40, 170), (215, 170)], [(40, 268), (215, 268)], FW - 1.5, 40, 215, 8, 28, 0.3)   # dust cover under the slide nose
    for sgn in (1, -1): kgroove(dust, [(40, 222), (215, 222)], sgn, FW - 1.5, 1.6, 1.0)
    blk = plof('blk', [(215, 172), (400, 172)], [(215, 300), (400, 300)], FW + 1.6, 215, 400, 6, 28, 0.2)   # boxy rail block
    parts = [mat(bevel(f, 1.0, 2), M['khaki']), mat(bevel(dust, 1.0, 2), M['khaki']), mat(bevel(blk, 1.4, 2), M['khaki'])]
    for sgn in (1, -1):
        kgroove(f, [(440, 175), (520, 175), (560, 300)], sgn, FW, 1.4, 0.9)                # diagonal frame panel line
        parts.append(kplate([(500, 175), (690, 175), (700, 250), (560, 300), (530, 300)], sgn, FW - 0.3, 0.8, M['khaki'], ch=6))
        parts.append(mat(bevel(box('sl', X(426), X(412), *yy(sgn, FW - 0.6, FW + 0.6), Z(258), Z(212)), 0.4, 2), M['dark']))   # small slot
        for cc in ((440, 290), (520, 287), (640, 210), (705, 240)):
            parts.append(kpin(cc, sgn, FW + 0.2, 1.5, M['steel']))
    return join('Frame', parts)

def build_guard():
    g = prism('Guard', smooth([(*P(x, y), f) for x, y, f in [(440, 296, 1), (450, 430, 0), (470, 452, 0), (700, 452, 0), (712, 420, 1), (690, 300, 1)]], 2), 'Y', -5.5, 5.5)
    cut(g, prism('c', smooth(PP([(500, 312), (505, 428), (620, 428), (625, 316)]), 1), 'Y', -8, 8))
    return mat(bevel(g, 1.2, 3), M['khaki'])

def build_grip():
    out = smooth(PP([(690, 300), (700, 200), (920, 180), (935, 205), (912, 262), (930, 330), (985, 600), (992, 640), (735, 640), (712, 420)]), 1)
    g = prism('Grip', out, 'Y', -GW, GW)
    parts = [mat(bevel(g, 3.0, 3), M['khaki'])]
    for sgn in (1, -1):    # rubber checker panel with two screws
        pnl = [(728, 232), (872, 224), (882, 272), (938, 575), (944, 602), (768, 606), (740, 420)]
        parts.append(kplate(pnl, sgn, GW - 0.6, 1.2, M['rubber'], ch=8))
        cs = []
        for i in range(36):
            for j in range(62):
                if (i + j) % 2: continue
                px, py = 712 + i * 7.0, 215 + j * 7.0
                if not _inside(pnl, (px + 2.5, py + 2.5)): continue
                cs.append(box('ck', X(px + 7), X(px), *yy(sgn, GW + 0.5, GW + 1.1), Z(py + 7), Z(py)))
        parts.append(mat(join('ck', cs), M['rubber']))
        for cc in ((780, 320), (865, 600)):
            sc = kpin(cc, sgn, GW + 0.5, 2.6, M['steel'], 1.2); parts.append(sc)
            parts.append(mat(box('slot', X(cc[0]) - 2.4, X(cc[0]) + 2.4, *yy(sgn, GW + 1.4, GW + 1.9), Z(cc[1]) - 0.35, Z(cc[1]) + 0.35), M['dark']))
    return join('Grip', parts)

def _inside(poly, p):
    x, y = p; c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Barrel'] = build_barrel(); log('upper')
    O['Frame'] = build_frame(); O['Guard'] = build_guard(); O['Grip'] = build_grip(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(585, 322), (604, 320), (622, 370), (612, 418), (596, 420), (604, 372)]), 2), 'Y', -2.8, 2.8), 0.6, 3), M['steel'])
    O['Mag'] = mat(bevel(prism('Mag', smooth(PP([(732, 636), (992, 612), (1000, 690), (752, 722)]), 1), 'Y', -GW + 1, GW - 1), 1.6, 3), M['dark'])
    lv = []
    for sgn in (1, -1):    # slide stop lever
        lv.append(mat(bevel(prism('lv', smooth(PP([(530, 200), (660, 188), (690, 196), (680, 214), (540, 218)]), 2), 'Y', *yy(sgn, FW + 0.2, FW + 2.6)), 0.6, 2), M['steel']))
    O['Lever'] = join('Lever', lv)
    bt = []
    for sgn in (1, -1):    # knurled takedown button
        bt.append(mat(bevel(cyl('bt', (X(675), Z(262)), 3.8, *yy(sgn, FW, FW + 2.4), 'Y', 18), 0.5, 2), M['steel']))
    O['Button'] = join('Button', bt)
    yS = HW + 0.15
    lg = lambda: strip_mesh([gear((0, 0), 6, 5.2, 4.0, 10), gear((0, 0), 2.4, 1.8, 1.0, 6)])
    def both(txt, w, cpx, py, dy=0.0):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, yS + dy, Z(py) + v)),
                place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -yS - dy, Z(py) + v))]
    d = both('CHEAP BUT ACCEPTABLE', 84, 300, 118) + both('SER. NO. CBA-901', 21, 594, 102, 0.5) + both('LOT: 72F', 11, 568, 119, 0.5)
    d2 = []
    O['Decal_Slide'] = mat(join('Decal_Slide', d + d2), M['stencil'])
    O['Decal_Frame'] = mat(join('Decal_Frame', [place(lg(), lambda u, v: (X(470) - u, FW + 0.95, Z(230) + v)),
                                                  place(lg(), lambda u, v: (X(470) + u, -FW - 0.95, Z(230) + v))]), M['stencil'])
    return finish(O, 'CheapButAcceptable', dict(Barrel='Slide', Decal_Slide='Slide', Decal_Frame='Frame'),
                  {'Trigger': P3(590, 322), 'Mag': P3(860, 640), 'Lever': P3(540, 208)})

run(build_all, 'cba')
