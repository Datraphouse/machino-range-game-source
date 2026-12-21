# OUTLANDER 2 assault rifle (Uncommon Grade). Ref: Uncommon Grade/Outlander 2 ref.jpg (left profile, rotated) + Outlander 2.jpg (3/4).
# Traced on refs/uncommon/ol2_grid.png (crop 60,10-340,600 of the ref, rotated 90 CCW, x2). Muzzle left, bore at grid y 258.
# Scale: 1147 px muzzle->butt pad = 975 mm (DNA rifle band 0.78-1.12 m). Part rules from dna/part_audit (rifle): barrel/handguard
# group ~0.6 L ahead of the grip, mag ~141 x 37 mm, optic over the grip, stock 172 x 53 mm.
# Run: blender -b --python build_ol2.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'ol2', 'assets_uc_ol2', 'ol2.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2

PX0, PY0, MMPX = 15, 258, 0.85
C0 = (-0.49, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.5, 1.95, 0.5), C0), 'side': (rel(0.0, 3.0, 0.0), C0), 'rear': (rel(-1.5, 1.8, 0.6), C0),
         'right': (rel(1.5, -2.3, 0.45), C0), 'detail': (rel(0.25, 0.7, 0.12), (-0.25, 0, 0.0))}
GROUPS = {'upper': ['Receiver', 'Frame', 'Shroud', 'Barrel', 'Optic', 'Decals'], 'lower': ['Lower', 'Stock', 'Grip', 'UTube'],
          'attach': ['Mag', 'Trigger', 'Bolt']}
HW = 26.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
BZ = 0.0

def materials():
    base_materials()
    M['od'] = worn('ol2_od', '#5d5a3f', '#4e4c35', metal=0.3, rough=0.52, wear='#b0ab98', edge=2.4, patch=0.9, scratch=1.0, dirt=0.95, pits=0.2, seed=401)
    M['od2'] = worn('ol2_od2', '#67644a', '#57553e', metal=0.3, rough=0.5, wear='#b8b3a0', edge=2.0, patch=0.8, scratch=0.9, dirt=0.85, seed=403)
    M['gm'] = worn('ol2_gm', '#3b3d3e', '#2e3031', metal=0.85, rough=0.45, wear='#b4b6b8', wear_rough=0.25, edge=2.0, patch=0.9, scratch=1.0, dirt=0.9, pits=0.4, seed=405)
    M['glass'] = simple('GLASS', '#9ad8ff', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#ff3020', rough=0.4, emit='#ff2010')
    M['dot'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0

# ------------------------------------------------------------------ muzzle: slotted hider, stepped body, collar
def build_barrel():
    parts = []
    hider = lathe('hider', [(X(15), 0), (X(15), 11.5), (X(52), 11.5), (X(52), 0)], 24, (0, BZ))
    cut(hider, box('c', X(45), X(8), -1.8, 1.8, BZ - 20, BZ + 20), box('c', X(45), X(8), -20, 20, BZ - 1.8, BZ + 1.8), cyl('c', (0, BZ), 7, X(60), X(5), 'X', 20))
    parts.append(mat(bevel(hider, 0.4, 1), M['dark']))
    parts.append(mat(lathe('body', [(X(50), 0), (X(50), 14.5), (X(118), 14.5), (X(118), 0)], 28, (0, BZ)), M['gm']))
    for x in range(60, 112, 9):                                   # knurl rings on the muzzle body
        parts.append(mat(lathe('kr', [(X(x), 0), (X(x), 15.3), (X(x + 3), 15.3), (X(x + 3), 0)], 28, (0, BZ)), M['dark']))
    parts.append(mat(lathe('collar', [(X(116), 0), (X(116), 19.5), (X(182), 19.5), (X(182), 0)], 8, (0, BZ)), M['dark']))
    for x in (132, 160):
        parts.append(mat(lathe('cr', [(X(x), 0), (X(x), 20.6), (X(x + 4), 20.6), (X(x + 4), 0)], 8, (0, BZ)), M['gm']))
    return join('Barrel', parts)

# ------------------------------------------------------------------ dark inner shroud the truss frame wraps around
def build_shroud():
    s = plof('Shroud', [(185, 205), (300, 210), (430, 216), (500, 226), (560, 226), (645, 200)], [(185, 300), (645, 300)], 20, 185, 645, 30, 28, 0.28)
    cs = []
    for i in range(3):                                            # three slanted vents (ref grid x 235-265)
        x = 236 + 11 * i
        cs.append(prism('c', PP([(x, 252), (x + 6, 252), (x + 1, 272), (x - 5, 272)]), 'Y', -30, 30))
    for i in range(6):                                            # long cooling slots under the diagonal
        x = 420 + 26 * i
        cs.append(prism('c', PP([(x, 256), (x + 16, 256), (x + 16, 262), (x, 262)]), 'Y', -30, 30))
    cut(s, *cs)
    parts = [mat(bevel(s, 1.2, 2), M['gm'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('knob', P(342, 240), 10, *yy(sgn, 18, 24), 'Y', 24), 1.0, 2), M['dark']))
        parts.append(kplate([(270, 222), (330, 222), (330, 245), (270, 245)], sgn, 19.7, 1.0, M['dark'], ch=3))
        parts.append(kpin((205, 288), sgn, 19.8, 3.0, M['steel']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ olive truss: top beam + rail, front slope, diagonal brace, bottom rail
def build_frame():
    parts = []
    beam = plof('beam', [(250, 142), (665, 142)], [(250, 162), (665, 162)], HW - 2, 250, 665, 20, 24, 0.24)
    parts.append(mat(bevel(beam, 1.2, 2), M['od']))
    blk = prism('blk', smooth(PP([(300, 160), (432, 160), (432, 176), (414, 190), (300, 190)]), 1), 'Y', -16, 16)
    parts.append(mat(bevel(blk, 1.2, 2), M['od']))
    blk2 = prism('blk2', smooth(PP([(430, 160), (645, 160), (645, 205), (548, 208), (508, 190), (440, 176)]), 1), 'Y', -18, 18)
    parts.append(mat(bevel(blk2, 1.2, 2), M['od']))
    rail = box('rail', X(480), X(300), -10, 10, Z(142), Z(134))
    cut(rail, *[box('c', X(305 + 12 * k + 6), X(305 + 12 * k), -12, 12, Z(138), Z(132)) for k in range(14)])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    front = prism('front', smooth(PP([(188, 200), (240, 142), (262, 142), (270, 162), (220, 232), (188, 232)]), 1), 'Y', -HW + 1, HW - 1)
    parts.append(mat(bevel(front, 1.6, 2), M['od']))
    cap = prism('cap', smooth(PP([(150, 202), (186, 202), (192, 300), (152, 300)]), 1), 'Y', -HW + 4, HW - 4)
    cut(cap, *[box('c', X(186), X(150), *yy(s, HW - 7, HW), Z(285), Z(278)) for s in (1, -1)])
    parts.append(mat(bevel(cap, 1.6, 2), M['od']))
    for sgn in (1, -1):
        parts.append(kplate([(154, 204), (182, 204), (182, 232), (154, 232)], sgn, HW - 4.2, 1.6, M['dark'], ch=3))   # square nose plate
        parts.append(mat(cyl('ns', P(168, 218), 4, *yy(sgn, HW - 2.6, HW - 1.4), 'Y', 6), M['steel']))
        parts.append(kplate([(300, 272), (384, 272), (508, 182), (430, 168)], sgn, 19.5, 6.0, M['gm'], ch=4, bev=1.0))   # diagonal brace (dark)
        parts.append(kplate([(262, 160), (302, 160), (302, 272), (262, 272)], sgn, 19.5, 5.4, M['gm'], ch=3, bev=0.9))   # vertical band of the Z
        fp = kplate([(190, 232), (262, 232), (262, 278), (190, 278)], sgn, 19.5, 5.6, M['od'], ch=3, bev=0.9)
        cut(fp, *[prism('c', PP([(236 + 11 * i, 248), (242 + 11 * i, 248), (237 + 11 * i, 272), (231 + 11 * i, 272)]), 'Y', -40, 40) for i in range(3)])
        parts.append(fp)
        parts.append(kplate([(186, 278), (606, 278), (612, 302), (186, 302)], sgn, 19.5, 5.0, M['od'], ch=3, bev=0.9))  # bottom rail
        parts.append(kplate([(560, 162), (650, 162), (650, 240), (600, 240), (560, 200)], sgn, 19.5, 5.0, M['od2'], ch=4, bev=0.9))
        for c in ((235, 290), (435, 290), (500, 290), (330, 262), (470, 196)):
            parts.append(kpin(c, sgn, 24.4 if c[1] > 270 else 25.4, 2.6, M['steel']))
        kgroove(parts[0], [(270, 152), (640, 152)], sgn, HW - 2, 1.2, 0.8)
    return join('Frame', parts)

# ------------------------------------------------------------------ receiver: olive block with angled armour faces, cable, port
def build_receiver():
    r = plof('Receiver', [(640, 142), (665, 128), (860, 128), (880, 150), (905, 176)], [(640, 322), (740, 322), (760, 288), (905, 288)],
             [(640, HW), (760, HW + 3), (905, HW - 2)], 640, 905, 32, 32, 0.24)
    cut(r, prism('c', PP([(700, 170), (770, 170), (770, 205), (700, 205)]), 'Y', HW - 3, HW + 10))      # ejection port (right)
    for sgn in (1, -1):
        kgroove(r, [(660, 245), (735, 245), (760, 225), (900, 225)], sgn, HW + 2, 1.4, 1.0)
        kgroove(r, [(650, 195), (700, 150)], sgn, HW, 1.2, 0.8)
    parts = [mat(bevel(r, 1.6, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(668, 140), (740, 140), (780, 180), (780, 238), (668, 238)], sgn, HW + 1.6, 1.4, M['od2'], ch=6))
        parts.append(kplate([(800, 150), (860, 150), (890, 185), (890, 215), (800, 215)], sgn, HW + 1.0, 1.2, M['od2'], ch=5, rim=1.6, depth=0.6))
        parts.append(kplate([(640, 160), (660, 160), (660, 250), (640, 250)], sgn, HW - 0.6, 1.0, M['dark'], ch=2))
        for c in ((762, 160), (688, 160), (680, 228), (870, 270)):
            parts.append(kpin(c, sgn, HW + 2.8 if c[0] < 790 else HW + 1.2, 2.4, M['steel']))
        parts.append(kslot((865, 212), 22, 7, sgn, HW + 2.0, 1.0, M['dark']))
    parts.append(mat(bevel(cyl('drum', P(764, 160), 9, HW + 2, HW + 7, 'Y', 20), 0.8, 2), M['dark']))   # right-side drum
    # cable that loops over the receiver from the front frame into the stock collar (left side)
    pts = [P(640, 186), P(690, 174), P(760, 200), P(820, 224), P(880, 232)]
    for a, b in zip(pts, pts[1:]):
        d = Vector((b[0] - a[0], 0, b[1] - a[1])); ang = atan2(d.z, d.x)
        c = lathe('cab', [(0, 0), (0, 2.4), (d.length, 2.4), (d.length, 0)], 10)
        for v in c.data.vertices:
            x, y, z = v.co.x, v.co.y, v.co.z
            v.co.x, v.co.y, v.co.z = a[0] + x * cos(ang) - z * sin(ang), -(HW + 4.2) + y, a[1] + x * sin(ang) + z * cos(ang)
        parts.append(mat(c, M['hose']))
    for p in pts[1:4]:
        parts.append(mat(bevel(box('clip', p[0] - 4, p[0] + 4, -(HW + 7), -(HW + 2), p[1] - 4, p[1] + 4), 0.6, 2), M['copper']))
    return join('Receiver', parts)

# ------------------------------------------------------------------ compact box optic on a riser (ADS sight)
OZ = Z(92)
def build_optic():
    parts = [mat(bevel(box('riser', X(848), X(772), -12, 12, Z(133), Z(120)), 0.6, 2), M['dark'])]
    outer = smooth([(-16, Z(122)), (16, Z(122)), (16, Z(62)), (-16, Z(62))], 2)
    body = prism('body', outer, 'X', X(845), X(772))
    inner = [(-11, OZ - 13), (11, OZ - 13), (11, OZ + 13), (-11, OZ + 13)]
    cut(body, prism('c', inner, 'X', X(860), X(760)))
    parts.append(mat(bevel(body, 1.4, 3), M['od']))
    hood = prism('hood', [(-16.5, Z(124)), (16.5, Z(124)), (16.5, Z(60)), (-16.5, Z(60))], 'X', X(784), X(770))
    cut(hood, prism('c', [(-12, OZ - 14), (12, OZ - 14), (12, OZ + 14), (-12, OZ + 14)], 'X', X(800), X(760)))
    parts.append(mat(bevel(hood, 1.0, 2), M['dark']))
    for sgn in (1, -1):
        parts.append(mat(bevel(cyl('turret', P(818, 90), 9.5, *yy(sgn, 16, 21), 'Y', 24), 0.8, 2), M['dark']))
        parts.append(mat(cyl('tcap', P(818, 90), 5.5, *yy(sgn, 20.5, 22), 'Y', 16), M['steel']))
    parts.append(mat(bevel(box('top', X(830), X(790), -8, 8, Z(62), Z(57)), 0.6, 2), M['dark']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ under-barrel tube + slotted lower housing
def build_utube():
    tz = Z(333)
    parts = [mat(lathe('tube', [(X(72), 0), (X(72), 14.5), (X(205), 14.5), (X(205), 0)], 28, (0, tz)), M['gm'])]
    cut(parts[0], cyl('c', (0, tz), 9, X(80), X(60), 'X', 20))
    for x in (90, 150, 185):
        parts.append(mat(lathe('band', [(X(x), 0), (X(x), 15.6), (X(x + 6), 15.6), (X(x + 6), 0)], 28, (0, tz)), M['dark']))
    hb = plof('hb', [(195, 302), (600, 302)], [(195, 352), (260, 362), (560, 378), (600, 370)], 21, 195, 600, 24, 24, 0.3)
    parts.append(mat(bevel(hb, 1.2, 2), M['gm']))
    for sgn in (1, -1):
        for i in range(5):                                        # five raised pads along the housing
            x = 335 + 44 * i
            parts.append(kplate([(x, 322), (x + 34, 322), (x + 34, 346), (x, 346)], sgn, 20.4, 1.6, M['dark'], ch=3))
        parts.append(kplate([(212, 318), (290, 318), (296, 334), (212, 334)], sgn, 20.4, 1.4, M['od'], ch=4))
    return join('UTube', parts)

# ------------------------------------------------------------------ lower: olive mag-well flare, guard, skeleton brace
def build_lower():
    mw = prism('Lower', smooth(PP([(560, 318), (745, 318), (745, 374), (588, 374), (560, 350)]), 1), 'Y', -HW + 2, HW - 2)
    cut(mw, prism('c', PP([(596, 352), (734, 352), (734, 390), (596, 390)]), 'Y', -18, 18))
    parts = [mat(bevel(mw, 1.6, 2), M['od'])]
    lr = prism('lr', smooth(PP([(735, 284), (905, 284), (905, 300), (872, 318), (812, 326), (770, 332), (735, 332)]), 1), 'Y', -HW + 4, HW - 4)
    cut(lr, prism('c', PP([(768, 318), (812, 318), (812, 340), (768, 340)]), 'Y', -4, 4))
    parts.append(mat(bevel(lr, 1.6, 2), M['od']))
    g = prism('guard', smooth(PP([(742, 330), (742, 378), (828, 378), (830, 366), (756, 366), (756, 330)]), 1), 'Y', -6, 6)
    parts.append(mat(bevel(g, 1.0, 2), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(572, 326), (735, 326), (735, 346), (586, 346)], sgn, HW - 2.2, 1.2, M['od2'], ch=4))
    br = prism('brace', smooth(PP([(740, 504), (886, 454), (894, 472), (740, 526)]), 1), 'Y', -9, 9)   # grip -> mag-well skeleton bar
    parts.append(mat(bevel(br, 1.2, 2), M['gm']))
    parts.append(mat(bevel(prism('post', PP([(736, 374), (748, 374), (748, 526), (736, 526)]), 'Y', -8, 8), 1.0, 2), M['gm']))
    return join('Lower', parts)

def build_grip():
    gg = prism('Grip', smooth(PP([(808, 318), (872, 312), (906, 380), (936, 450), (928, 466), (886, 476), (852, 410), (818, 350)]), 2), 'Y', -15, 15)
    for sgn in (1, -1):
        cut(gg, prism('c', PP([(846, 352), (872, 346), (910, 430), (890, 440)]), 'Y', *yy(sgn, 13.4, 20)))   # side panel pocket
    parts = [mat(bevel(gg, 2.6, 3), M['rubber'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('gp', PP([(849, 356), (869, 351), (904, 428), (891, 434)]), 'Y', *yy(sgn, 13.0, 14.4)), 0.4, 2), M['dark']))
    return join('Grip', parts)

def build_stock():
    s = prism('Stock', smooth(PP([(900, 182), (1000, 178), (1120, 174), (1124, 356), (1104, 356), (1080, 338), (960, 298), (930, 294), (900, 290)]), 2), 'Y', -19, 19)
    for sg in (1, -1): cut(s, prism('c', smooth(PP([(960, 225), (1060, 214), (1080, 270), (1000, 268)]), 1), 'Y', *yy(sg, 15.5, 24)))   # recessed side panel
    parts = [mat(bevel(s, 2.2, 3), M['od'])]
    parts.append(mat(bevel(prism('pad', smooth(PP([(1120, 170), (1158, 170), (1166, 182), (1166, 350), (1154, 360), (1120, 360)]), 3), 'Y', -22, 22), 2.4, 3), M['od2']))
    parts.append(mat(bevel(box('rpad', X(1170), X(1163), -18, 18, Z(352), Z(178)), 1.6, 2), M['rubber']))
    parts.append(mat(bevel(box('collar', X(940), X(898), -21, 21, Z(290), Z(180)), 1.4, 2), M['gm']))
    parts.append(mat(bevel(box('latch', X(940), X(905), -8, 8, Z(176), Z(166)), 0.8, 2), M['dark']))
    for sgn in (1, -1):
        parts.append(kplate([(955, 192), (1110, 186), (1110, 206), (955, 212)], sgn, 18.7, 1.2, M['od2'], ch=4))
        parts.append(kplate([(960, 300), (1080, 340), (1104, 352), (1104, 320), (1060, 290), (980, 288)], sgn, 18.7, 1.4, M['dark'], ch=4))
        parts.append(kpin((938, 270), sgn, 21.2, 3.0, M['steel']))
        parts.append(kpin((1040, 280), sgn, 19.8, 2.4, M['steel']))
    return join('Stock', parts)

def build_mag():
    m = prism('Mag', smooth(PP([(596, 352), (734, 352), (738, 540), (728, 552), (600, 552), (590, 540)]), 1), 'Y', -17, 17)
    parts = [mat(bevel(m, 1.6, 2), M['gm'])]
    for sgn in (1, -1):
        parts.append(kplate([(604, 392), (726, 392), (726, 520), (604, 520)], sgn, 16.7, 1.0, M['dark'], ch=5, rim=1.6, depth=0.6))
        for i in range(4):                                         # diagonal stiffening ribs (ref: slanted lines on the mag face)
            x = 612 + 26 * i
            parts.append(kplate([(x, 400), (x + 8, 400), (x + 30, 512), (x + 22, 512)], sgn, 16.0, 1.6, M['gm'], ch=0, bev=0.3))
        parts.append(kplate([(592, 530), (736, 530), (736, 550), (592, 550)], sgn, 16.7, 1.4, M['dark'], ch=3))
    return join('Mag', parts)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shroud'] = build_shroud(); O['Frame'] = build_frame(); O['Receiver'] = build_receiver(); log('upper')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(812), X(811)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 1.0, X(822), X(821.8), 'X', 12), M['dot'])])
    O['UTube'] = build_utube(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Mag'] = build_mag(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(782, 330), (794, 330), (806, 352), (800, 370), (792, 368), (796, 352)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    O['Bolt'] = mat(bevel(box('Bolt', X(888), X(860), -HW - 9, -HW + 2, Z(222), Z(208)), 1.0, 2), M['steel'])     # charging handle (left)
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('OUTLANDER 2', 66, 642, 268, HW + 1.75) + both('OL2-45 // FIELD ISSUE', 70, 832, 236, HW + 2.3) + both('SN 0L2-0457', 40, 1030, 236, 19.0 + 1.35)
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Outlander2', dict(Decals='Receiver', OpticLens='Optic', OpticDot='Optic'),
                  {'Trigger': P3(788, 330), 'Mag': P3(665, 352), 'Bolt': P3(874, 215)})

run(build_all, 'ol2')
