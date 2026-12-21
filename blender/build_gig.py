# GIGANTO bullpup heavy coil rifle (Uncommon Grade). Ref: Uncommon Grade/Giganto.jpg (single steep front-left view, muzzle toward
# the camera). Rotated -17.5 deg to level the bore and cropped to content -> refs/uncommon/gig_grid.png. Heights are scaled about
# the bore by s(x) = 0.75 -> 1.0 from muzzle to receiver to undo the near-end magnification. Muzzle tip px 20, bore y 205.
# Scale: 1100 px tip -> butt = 900 mm (bullpup heavy band) -> 0.82 mm/px. Proportions are approximate (single steep view).
# Identity: forked steel muzzle brake with triangle and round ports, grooved compensator rings, olive top cover over a long window
# full of slanted steel coil ribs around a dark core, steel side rail with brass screws, dark worn lower block, braided copper
# cables in clips running along the side and up the rear, triangular optic with a round green-rimmed lens, olive rear body with a
# side port, dark polymer pistol grip, ribbed steel magazine with hazard label behind it, hanging chevron-ribbed butt pad.
# Run: blender -b --python build_gig.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'gig', 'assets_uc_gig', 'gig.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 205, 0.82
C0 = (-0.45, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.45, 1.9, 0.42), C0), 'side': (rel(0.0, 2.9, 0.0), C0), 'rear': (rel(-1.45, 1.7, 0.52), C0),
         'right': (rel(1.45, -2.3, 0.4), C0), 'detail': (rel(0.45, 0.6, 0.12), (-0.6, 0, 0.0))}
GROUPS = {'upper': ['Brake', 'Cover', 'Coil', 'Optic', 'Decals'], 'lower': ['Lower', 'Rear', 'Grip', 'Butt', 'Cables'], 'attach': ['Mag', 'Trigger']}
HW = 26.0
def X(px): return P(px, 0)[0]
def sc(px): return 0.75 + 0.25 * min(max((px - 20) / 900, 0), 1)
def Zq(px, py): return (PY0 - py) * sc(px) * MMPX * 0.85
def Pq(px, py): return (X(px), Zq(px, py))
def PPq(pts): return [Pq(x, y) for x, y in pts]
def cq(pts, ch): return chamfer_poly(PPq(pts), ch)
OZ = Zq(915, 42)

def materials():
    base_materials()
    M['ol'] = worn('gig_ol', '#5a6044', '#4e543a', metal=0.25, rough=0.5, wear='#b0b4a0', edge=1.8, patch=0.6, scratch=1.0, dirt=0.8, seed=1901)
    M['st'] = worn('gig_st', '#7a7e82', '#66696c', metal=1.0, rough=0.38, wear='#c4c8cc', wear_rough=0.2, edge=1.4, patch=0.8, scratch=1.0, dirt=1.0, rust=0.15, pits=0.4, seed=1903)
    M['blk'] = worn('gig_blk', '#262728', '#1e1f20', metal=0.3, rough=0.6, wear='#8a8c8e', wear_metal=0.6, edge=1.6, patch=0.8, scratch=1.2, dirt=0.9, seed=1905)
    M['cu'] = worn('gig_cu', '#a06038', '#8a5230', metal=1.0, rough=0.35, wear='#d8946a', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.3, dirt=0.5, seed=1907)
    M['brz'] = worn('gig_brz', '#a0843e', metal=1.0, rough=0.35, wear='#d4b870', edge=0.8, patch=0.2, scratch=0.3, dirt=0.4, seed=1909)
    M['grn'] = simple('GlowGig', '#50e890', 0.3, emit='#50e890')
    M['yel'] = simple('gig_hazard', '#e0b020', 0.5)

def V3(px, py, y=0.0): return Vector((X(px), y, Zq(px, py)))

def tube_path(name, pts, r, m, sides=8):
    P_ = [Vector(p) for p in pts]; ext = [P_[0]] + P_ + [P_[-1]]; dense = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(8):
            t = k / 8
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    dense.append(P_[-1])
    bm = bmesh.new(); prev = None
    for i, p in enumerate(dense):
        T = (dense[min(i + 1, len(dense) - 1)] - dense[max(i - 1, 0)]).normalized()
        N1 = Vector((0, 1, 0)); N1 = (N1 - T * N1.dot(T)); N1 = N1.normalized() if N1.length > 1e-4 else Vector((0, 0, 1)); N2 = T.cross(N1)
        ring = [bm.verts.new(p + r * (cos(2 * pi * j / sides) * N1 + sin(2 * pi * j / sides) * N2)) for j in range(sides)]
        if prev:
            for j in range(sides): bm.faces.new((prev[j], prev[(j + 1) % sides], ring[(j + 1) % sides], ring[j]))
        else: bm.faces.new(ring[::-1])
        prev = ring
    bm.faces.new(prev)
    return mat(mk(name, bm), m)

# ------------------------------------------------------------------ brake, compensator, barrel
def build_brake():
    R = 24.0
    b = lathe('Brake', [(X(250), 0), (X(250), R), (X(22), R), (X(22), 0)], 40, (0, 0))
    cs = [cyl('c', (0, 0), 11, X(270), X(0), 'X', 28),
          box('c', X(120), X(0), -R - 2, R + 2, -6, 6)]                      # fork slot between the two prongs
    for sgn in (1, -1):
        for k in range(4):
            x = 120 + 28 * k
            cs.append(_flat_prism('c', [Pq(x, 172), Pq(x + 22, 172), Pq(x + 11, 186)], 'Y', *yy(sgn, 0, R + 4)))
        for x in (165, 195, 225):
            cs.append(cyl('c', Pq(x, 222), 5.5, *yy(sgn, 0, R + 4), 'Y', 16))
    cut(b, *cs)
    parts = [mat(bevel(b, 0.6, 2), M['st'])]
    parts.append(mat(lathe('comp', [(X(330), 0), (X(330), 30), (X(250), 30), (X(250), 0)], 40, (0, 0)), M['st']))
    for k in range(7):
        x0 = 255 + 10 * k
        parts.append(mat(lathe('cg', [(X(x0 + 6), 0), (X(x0 + 6), 32), (X(x0), 32), (X(x0), 0)], 40, (0, 0)), M['st']))
    parts.append(mat(lathe('bar', [(X(820), 0), (X(440), 26), (X(330), 26), (X(330), 0)], 40, (0, 0)), M['st']))
    return join('Brake', parts)

# ------------------------------------------------------------------ cover with coil window + ribs
def build_cover():
    c = prism('Cover', cq([(312, 128), (560, 102), (800, 84), (860, 74), (960, 74), (1060, 118), (1110, 160), (1110, 230), (840, 245), (330, 262), (312, 240)], 8), 'Y', -HW, HW)
    win = cq([(420, 128), (790, 98), (800, 245), (440, 258)], 10)
    cut(c, _flat_prism('c', win, 'Y', -HW - 2, HW + 2))
    for sgn in (1, -1):
        kgroove(c, [(820, 160), (1100, 168)], sgn, HW, 1.0, 0.7)
    parts = [mat(bevel(c, 1.2, 2), M['ol'])]
    for sgn in (1, -1):
        for x, y in ((470, 124), (900, 126), (980, 150)):
            parts.append(screw('cs', Pq(x, y), 2.4, *yy(sgn, HW, HW + 0.8), M['brz']))
        parts.append(kplate([(990, 200), (1060, 198), (1060, 232), (990, 234)], sgn, HW, 1.0, M['blk'], ch=2))
        for k in range(4):
            parts.append(mat(box('pv', X(1000 + 15 * k + 10), X(1000 + 15 * k), *yy(sgn, HW + 0.8, HW + 1.4), Zq(1000, 228), Zq(1000, 206)), M['dark']))
    return join('Cover', parts)

def build_coil():
    parts = [mat(lathe('Coil', [(X(800), 0), (X(800), 19), (X(430), 19), (X(430), 0)], 36, (0, Zq(600, 180))), M['dark'])]
    for k in range(12):
        x = 450 + 29 * k
        rib = prism('rib', smooth(PPq([(x, 100), (x + 15, 100), (x - 10, 180), (x - 34, 258), (x - 49, 258), (x - 25, 180)]), 1), 'Y', -HW + 1.5, HW - 1.5)
        parts.append(mat(bevel(rib, 1.0, 2), M['st']))
    return join('Coil', parts)

# ------------------------------------------------------------------ lower, rear body, cables
def build_lower():
    rail = prism('Lower', cq([(340, 258), (845, 240), (848, 285), (345, 300)], 3), 'Y', -HW - 2, HW + 2)
    parts = [mat(bevel(rail, 0.8, 2), M['st'])]
    blk = prism('blk', cq([(312, 290), (840, 282), (835, 330), (780, 345), (360, 390), (312, 370)], 5), 'Y', -HW + 2, HW - 2)
    for sgn in (1, -1):
        kgroove(blk, [(400, 372), (760, 338)], sgn, HW - 2, 1.4, 0.8)
    parts.append(mat(bevel(blk, 1.4, 3), M['blk']))
    for sgn in (1, -1):
        for x in (480, 640, 760):
            parts.append(screw('rs', Pq(x, 272), 2.6, *yy(sgn, HW + 2, HW + 2.8), M['brz']))
    return join('Lower', parts)

def build_rear():
    r = prism('Rear', cq([(820, 230), (1110, 220), (1100, 260), (1010, 270), (1000, 300), (900, 310), (850, 335), (830, 320)], 5), 'Y', -HW + 2, HW - 2)
    parts = [mat(bevel(r, 1.2, 2), M['ol'])]
    gd = prism('gd', cq([(780, 300), (840, 300), (845, 340), (790, 345)], 3), 'Y', -4, 4)
    parts.append(mat(bevel(gd, 0.5, 2), M['st']))
    return join('Rear', parts)

def build_cables():
    parts = []
    for sgn in (1, -1):
        for dz, off in ((0, 0), (-3.5, 2.6)):
            pts = [V3(345, 262, sgn * (HW + 4 + off)) + Vector((0, 0, dz)), V3(380, 300, sgn * (HW + 4 + off)) + Vector((0, 0, dz)),
                   V3(450, 338, sgn * (HW + 1 + off)) + Vector((0, 0, dz)), V3(600, 318, sgn * (HW + 4 + off)) + Vector((0, 0, dz)),
                   V3(760, 280, sgn * (HW + 4 + off)) + Vector((0, 0, dz)), V3(900, 215, sgn * (HW + 4 + off)) + Vector((0, 0, dz)),
                   V3(970, 212, sgn * (HW + 3 + off)) + Vector((0, 0, dz)), V3(995, 150, sgn * (HW + 2 + off)) + Vector((0, 0, dz)),
                   V3(985, 95, sgn * (HW - 4 + off)) + Vector((0, 0, dz))]
            parts.append(tube_path('Cables' if not parts else 'cab', pts, 2.1, M['cu']))
        for x, y in ((540, 322), (690, 292), (880, 222), (990, 175)):
            parts.append(mat(bevel(box('clip', X(x + 8), X(x - 8), *yy(sgn, HW + 1, HW + 9), Zq(x, y) - 5, Zq(x, y) + 5), 0.5, 1), M['ol']))
    return join('Cables', parts)

# ------------------------------------------------------------------ optic, grip, mag, butt
def build_optic():
    tri = prism('Optic', cq([(862, 80), (975, 80), (950, 20), (920, 8), (890, 20)], 8), 'Y', -14, 14)
    inner = circ(0, OZ, 13, 32)
    cut(tri, _flat_prism('c', inner, 'X', X(990), X(850)))
    parts = [mat(bevel(tri, 1.0, 2), M['ol'])]
    parts.append(mat(lathe('rim', [(X(870), 13), (X(870), 15.5), (X(862), 15.5), (X(862), 13)], 32, (0, OZ)), M['grn']))
    parts.append(mat(bevel(box('mnt', X(960), X(860), -10, 10, Zq(900, 88), Zq(900, 74)), 0.6, 2), M['blk']))
    return join('Optic', parts), inner

def build_grip():
    g = prism('Grip', smooth(PPq([(838, 300), (902, 298), (900, 360), (888, 460), (862, 470), (830, 460), (828, 360)]), 1), 'Y', -16, 16)
    return mat(bevel(g, 2.6, 3), M['blk'])

def build_mag():
    m = prism('Mag', cq([(910, 262), (1000, 262), (995, 480), (915, 490)], 4), 'Y', -14, 14)
    for sgn in (1, -1):
        for k in range(5):
            kgroove(m, [(925 + 14 * k, 280), (925 + 14 * k, 470)], sgn, 14, 2.4, 1.0)
    parts = [mat(bevel(m, 1.0, 2), M['st'])]
    for sgn in (1, -1):
        parts.append(kplate([(960, 380), (985, 370), (995, 392), (970, 402)], sgn, 14, 0.4, M['yel'], ch=1))
    return join('Mag', parts)

def build_butt():
    b = prism('Butt', cq([(1010, 255), (1095, 245), (1085, 390), (1040, 400), (1010, 380)], 6), 'Y', -18, 18)
    for sgn in (1, -1):
        for k in range(6):
            kgroove(b, [(1030, 280 + 18 * k), (1055, 290 + 18 * k), (1078, 280 + 18 * k)], sgn, 18, 2.4, 1.0)
    return mat(bevel(b, 1.6, 3), M['blk'])

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Cover'] = build_cover(); O['Coil'] = build_coil(); log('front')
    O['Lower'] = build_lower(); O['Rear'] = build_rear(); O['Cables'] = build_cables(); log('mid')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(_flat_prism('OpticLens', inner, 'X', X(916), X(915)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.7, X(940), X(939.8), 'X', 12), M['dot'])])
    O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Butt'] = build_butt(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PPq([(804, 300), (816, 300), (820, 318), (814, 332), (806, 330), (810, 318)]), 1), 'Y', -2.6, 2.6), 0.4, 2), M['st'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('GIGANTO // JF-HCR 01M', 110), lambda u, v, s=sgn: (X(930) - s * u, s * (HW + 0.15), Zq(930, 165) + v)))
        d.append(place(text_mesh('COIL ASSY 12 // JF FOUNDRY', 100), lambda u, v, s=sgn: (X(600) - s * u, s * (HW + 2.15), Zq(600, 290) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('optic dot', round(X(940), 1), round(OZ, 1))
    return finish(O, 'Giganto', dict(Decals='Cover', OpticLens='Optic', OpticDot='Optic'),
                  {'Trigger': (X(810), 0, Zq(810, 300)), 'Mag': (X(955), 0, Zq(955, 262))})

run(build_all, 'gig')
