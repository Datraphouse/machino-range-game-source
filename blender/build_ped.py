# PERFECT EDGE suppressed pistol with folding blade (Uncommon Grade). Ref: Uncommon Grade/Perfect Edge.jpg (single front-left 3/4
# photo; sheared level with y' = y - 0.08 x, then each column squashed about the bore by 0.75 -> 1.0 to remove the near-muzzle
# perspective -> refs/uncommon/ped_grid.png). Muzzle face px 8, bore y 225. Scale: 690 px slide = 193 mm -> 0.28 mm/px.
# Identity: long worn-steel suppressor with knurled front ring, knurled rear grip section and collar; olive striker-style slide with
# two lightening cuts, front sight, rear serrations and a raised mini red-dot (hood + adjustment knobs); tan/olive two-tone frame with
# dust-cover serial plate, under-barrel module carrying a folding tanto blade (fuller slot, pivot screws) and a gear badge; squared
# trigger guard, stippled grip with finger grooves, extended base plate; braided copper wire clipped along the slide.
# Original markings ("JF FOUNDRY // CELL-07", "PERFECT EDGE", "SN-JF0912") replace the reference's text and maker mark.
# Run: blender -b --python build_ped.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'ped', 'assets_uc_ped', 'ped.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 225, 0.28
C0 = (-0.18, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.55, 0.75, 0.17), C0), 'side': (rel(0.0, 1.15, 0.0), C0), 'rear': (rel(-0.55, 0.7, 0.2), C0),
         'right': (rel(0.55, -0.9, 0.15), C0), 'detail': (rel(0.18, 0.25, 0.05), (-0.25, 0, 0.0))}
GROUPS = {'upper': ['Supp', 'Slide', 'Optic', 'Decals'], 'lower': ['Frame', 'Grip', 'Blade', 'Wire'], 'attach': ['Trigger', 'Mag']}
SW = 12.5                                                             # slide half width
FW = 13.5                                                             # frame half width
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
def V3(px, py, y=0.0): return Vector((X(px), y, Z(py)))
OZ = Z(62)

def materials():
    base_materials()
    M['od'] = worn('ped_od', '#5a5c40', '#50523a', metal=0.3, rough=0.5, wear='#b8b8a0', wear_rough=0.3, edge=1.7, patch=0.7, scratch=1.0, dirt=0.9, seed=2601)
    M['tan'] = worn('ped_tan', '#8a7c5a', '#7c6f50', metal=0.0, rough=0.6, wear='#c4b898', wear_metal=0.0, wear_rough=0.5, edge=1.4, patch=0.6, scratch=0.7, dirt=0.9, seed=2603)
    M['st'] = worn('ped_st', '#8a8c8e', '#76787a', metal=1.0, rough=0.4, wear='#c8cacc', wear_rough=0.2, edge=1.2, patch=0.8, scratch=1.2, dirt=0.9, rust=0.3, seed=2605)
    M['gm'] = worn('ped_gm', '#3e4042', '#35373a', metal=1.0, rough=0.4, wear='#8e9296', wear_rough=0.22, edge=1.3, patch=0.4, scratch=0.6, dirt=0.6, seed=2607)
    M['cu'] = worn('ped_cu', '#b07048', '#965c3a', metal=1.0, rough=0.32, wear='#e8b898', edge=0.8, patch=0.3, scratch=0.3, dirt=0.5, seed=2609)
    M['stip'] = worn('ped_stip', '#4a4c36', metal=0.0, rough=0.8, wear='#8a8c76', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.6, seed=2611)
    M['wh'] = simple('ped_white', '#e0e0d8', 0.5)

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
        prev = ring
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    for f in o.data.polygons: f.use_smooth = True
    return mat(o, m)

def gear_badge(cx, cy, sgn, y, R, m):
    out = []
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.78) * cos(2 * pi * k / 28), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.78) * sin(2 * pi * k / 28)) for k in range(28)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.2))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.5 * cos(2 * pi * k / 24), Z(cy) + R * 0.5 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    out.append(g)
    out.append(_flat_prism('ctr', [(X(cx) + R * 0.22 * cos(2 * pi * k / 16), Z(cy) + R * 0.22 * sin(2 * pi * k / 16)) for k in range(16)], 'Y', *yy(sgn, y, y + 0.2)))
    return [mat(o, m) for o in out]

# ------------------------------------------------------------------ suppressor
def build_supp():
    R = 23.0
    prof = [(X(525), 0), (X(525), 7), (X(520), 20.5), (X(492), 21.5), (X(490), R - 0.4), (X(372), R - 0.4), (X(368), R - 1.2),
            (X(102), R - 1.2), (X(98), R), (X(14), R), (X(8), R - 2), (X(8), 5.0), (X(40), 5.0), (X(40), 0)]
    s = lathe('Supp', prof, 56, (0, 0))
    parts = [mat(bevel(s, 0.3, 1), M['st'])]
    for (a, b) in ((372, 488), (12, 96)):
        kn = [(X(b), 0)]
        n = int((b - a) / 7)
        for k in range(n):
            x0 = b - 7 * k
            kn += [(X(x0), R + 0.2), (X(x0 - 3.5), R - 0.5)]
        kn += [(X(a), R - 0.5), (X(a), 0)]
        parts.append(mat(lathe('kn', kn, 72, (0, 0)), M['gm']))
    return join('Supp', parts)

# ------------------------------------------------------------------ slide + optic
SLIDE = [(500, 138), (520, 128), (1150, 98), (1185, 104), (1188, 245), (510, 245), (495, 225), (495, 160)]
def build_slide():
    s = prism('Slide', cp(SLIDE, 3), 'Y', -SW, SW)
    cs = []
    for x0, x1 in ((635, 682), (705, 752)):
        cs.append(_flat_prism('c', stadium(X((x0 + x1) / 2), Z(146), (x1 - x0) * MMPX, 10 * MMPX, 8), 'Y', *yy(1, SW - 3, SW + 2)))
        cs.append(_flat_prism('c', stadium(X((x0 + x1) / 2), Z(146), (x1 - x0) * MMPX, 10 * MMPX, 8), 'Y', *yy(-1, SW - 3, SW + 2)))
    cut(s, *cs)
    for sgn in (1, -1):
        for k in range(8):
            kgroove(s, [(1105 + 10 * k, 120), (1105 + 10 * k, 236)], sgn, SW, 1.0, 0.7)
        kgroove(s, [(520, 175), (1000, 160)], sgn, SW, 0.8, 0.5)
    parts = [mat(bevel(s, 0.6, 2), M['od'])]
    parts.append(mat(bevel(prism('fs', cp([(522, 118), (548, 114), (550, 130), (522, 132)], 1.5), 'Y', -2.5, 2.5), 0.3, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(1000, 230), (1030, 228), (1030, 248), (1000, 248)], sgn, SW, 1.6, M['gm'], ch=0.8))   # slide stop
    return join('Slide', parts)

def build_optic():
    parts = [mat(bevel(prism('Optic', cp([(905, 112), (1150, 98), (1150, 118), (905, 124)], 2), 'Y', -11, 11), 0.4, 1), M['gm'])]
    hood = prism('hood', cp([(905, 112), (915, 8), (1000, 6), (1010, 118)], 4), 'Y', -12.5, 12.5)
    inner = [(-9.5, OZ - 9), (9.5, OZ - 9), (9.5, OZ + 11), (-9.5, OZ + 11)]
    cut(hood, prism('c', chamfer_poly(inner, 2), 'X', X(1020), X(895)))
    parts.append(mat(bevel(hood, 0.5, 2), M['od']))
    body = prism('ob', cp([(995, 60), (1135, 68), (1160, 80), (1160, 118), (995, 120)], 3), 'Y', -11, 11)
    parts.append(mat(bevel(body, 0.5, 2), M['od']))
    for sgn in (1, -1):
        for cx, cy, r in ((1015, 100, 5.5), (1050, 98, 6.5), (1100, 92, 5.0)):
            parts.append(mat(bevel(cyl('kn', P(cx, cy), r, *yy(sgn, 11, 13), 'Y', 18), 0.3, 1), M['gm']))
        t = [(X(1005) - 8, Z(52)), (X(1005), Z(30)), (X(1005) + 8, Z(52))]
        tri = _flat_prism('tri', t, 'Y', *yy(sgn, 12.5, 12.8))
        cut(tri, _flat_prism('c', [(X(1005) - 5, Z(49)), (X(1005), Z(36)), (X(1005) + 5, Z(49))], 'Y', *yy(sgn, 12, 13.5)))
        parts.append(mat(tri, M['wh']))
    return join('Optic', parts), inner

# ------------------------------------------------------------------ frame, guard, grip, base plate
FRAME = [(540, 245), (1188, 245), (1192, 300), (1050, 330), (960, 395), (950, 395), (938, 300), (790, 300), (790, 285), (545, 285)]
def build_frame():
    f = prism('Frame', cp(FRAME, 3), 'Y', -FW, FW)
    for sgn in (1, -1):
        kgroove(f, [(560, 262), (780, 262)], sgn, FW, 0.8, 0.5)
    parts = [mat(bevel(f, 0.8, 2), M['tan'])]
    gd = prism('gd', cp([(790, 290), (950, 290), (958, 385), (820, 392), (790, 370)], 6), 'Y', -5, 5)
    cut(gd, prism('c', smooth(PP([(808, 308), (935, 305), (940, 375), (830, 380), (808, 360)]), 1), 'Y', -8, 8))
    parts.append(mat(bevel(gd, 0.8, 2), M['tan']))
    for sgn in (1, -1):
        parts.append(kplate([(555, 268), (720, 266), (720, 282), (555, 284)], sgn, FW, 0.4, M['od'], ch=1))
        parts.append(kplate([(720, 250), (830, 248), (830, 290), (720, 292)], sgn, FW, 0.8, M['od'], ch=2))
        for k in range(6):
            kp = kplate([(738 + 14 * k, 255), (746 + 14 * k, 255), (746 + 14 * k, 282), (738 + 14 * k, 282)], sgn, FW + 0.8, 0.6, M['gm'], ch=0.5)
            parts.append(kp)
        parts.append(kplate([(840, 248), (870, 248), (870, 280), (840, 280)], sgn, FW, 1.2, M['gm'], ch=1))     # takedown
    return join('Frame', parts)

GRIP = [(950, 300), (1192, 298), (1200, 360), (1198, 560), (1190, 600), (1005, 600), (992, 520), (960, 420), (952, 340)]
def build_grip():
    g = prism('Grip', smooth(PP(GRIP), 1), 'Y', -FW, FW)
    for sgn in (1, -1):
        for y in (430, 480, 530):
            kgroove(g, [(985, y), (1015, y + 6)], sgn, FW, 1.2, 0.9)
    parts = [mat(bevel(g, 1.4, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(1035, 350), (1150, 330), (1170, 360), (1175, 580), (1060, 590), (1030, 480)], sgn, FW, 0.8, M['stip'], ch=6))
        parts.append(kplate([(1160, 310), (1192, 305), (1196, 580), (1180, 590)], sgn, FW, 0.6, M['tan'], ch=3))
        parts.append(kplate([(985, 380), (1020, 368), (1028, 392), (992, 400)], sgn, FW, 1.8, M['gm'], ch=1))     # mag release
    return join('Grip', parts)

def build_mag():
    b = prism('Mag', cp([(1000, 598), (1188, 598), (1190, 650), (1005, 650)], 4), 'Y', -FW - 1, FW + 1)
    for sgn in (1, -1):
        for k in range(4):
            kgroove(b, [(1040 + 35 * k, 612), (1065 + 35 * k, 640)], sgn, FW + 1, 1.0, 0.6)
    return mat(bevel(b, 1.0, 2), M['gm'])

# ------------------------------------------------------------------ under-barrel blade module
def build_blade():
    mod = prism('Blade', cp([(455, 305), (800, 300), (800, 420), (760, 440), (560, 470), (520, 470), (455, 400)], 6), 'Y', -FW - 2, FW + 2)
    for sgn in (1, -1):
        kgroove(mod, [(560, 330), (800, 330)], sgn, FW + 2, 1.0, 0.7)
        kgroove(mod, [(560, 330), (560, 465)], sgn, FW + 2, 1.0, 0.7)
    parts = [mat(bevel(mod, 1.0, 2), M['od'])]
    for sgn in (1, -1):
        parts.extend(gear_badge(718, 382, sgn, FW + 2.0, 13, M['wh']))
        parts.append(kplate([(765, 322), (790, 322), (790, 360), (765, 360)], sgn, FW + 2, 2.0, M['gm'], ch=1))     # switch
        for cx, cy, r in ((520, 357, 7), (630, 385, 6), (605, 315, 3.5), (690, 312, 3.5)):
            parts.append(mat(bevel(cyl('pv', P(cx, cy), r * MMPX * 1.4, *yy(sgn, FW + 1.5, FW + 3.2), 'Y', 18), 0.25, 1), M['gm']))
    bl = prism('bl', cp([(165, 366), (300, 350), (470, 344), (470, 420), (380, 440), (265, 455), (195, 425)], 2), 'Y', -1.6, 1.6)
    cut(bl, _flat_prism('c', stadium(X(368), Z(374), 120 * MMPX, 12 * MMPX, 8), 'Y', -3, 3))
    parts.append(mat(bevel(bl, 0.35, 1), M['st']))
    for sgn in (1, -1):
        edge = _flat_prism('edge', PP([(170, 368), (300, 360), (300, 370), (190, 385)]), 'Y', *yy(sgn, 1.55, 1.75))
        parts.append(mat(edge, M['steel']))
    return join('Blade', parts)

def build_wire():
    y = SW + 1.8
    pts = [V3(535, 228, y - 2), V3(650, 218, y), V3(760, 214, y), V3(880, 190, y), V3(1000, 155, y), V3(1110, 138, y), V3(1175, 150, y - 2)]
    parts = [tube_path('Wire', pts, 1.4, M['cu'], 8)]
    pts2 = [V3(540, 233, y - 2), V3(650, 223, y), V3(760, 220, y), V3(880, 196, y), V3(1000, 162, y), V3(1110, 144, y), V3(1175, 156, y - 2)]
    parts.append(tube_path('w2', pts2, 1.0, M['cu'], 6))
    for x, yc in ((637, 218), (752, 216), (925, 176), (1085, 140)):
        parts.append(mat(bevel(box('clip', X(x + 7), X(x - 7), SW - 0.5, y + 2.0, Z(yc) - 4.5, Z(yc) + 6), 0.4, 1), M['steel']))
    return join('Wire', parts)

def build_all():
    materials()
    O = {}
    O['Supp'] = build_supp(); O['Slide'] = build_slide(); log('front')
    O['Optic'], inner = build_optic()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', X(958), X(957)), M['glass'])
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, OZ), 0.4, X(960), X(959.8), 'X', 12), M['dot'])])
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Blade'] = build_blade(); O['Wire'] = build_wire(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(872, 318), (888, 318), (896, 350), (890, 385), (880, 385), (884, 350)]), 1), 'Y', -2.4, 2.4), 0.4, 2), M['gm'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JF FOUNDRY // CELL-07', 72), lambda u, v, s=sgn: (X(600) - s * u, s * (SW + 0.15), Z(200) + v)))
        d.append(place(text_mesh('PERFECT EDGE', 52), lambda u, v, s=sgn: (X(880) - s * u, s * (SW + 0.15), Z(212) + v)))
        d.append(place(text_mesh('SN-JF0912', 34), lambda u, v, s=sgn: (X(600) - s * u, s * (FW + 0.55), Z(278) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(960), 1), round(OZ, 1))
    return finish(O, 'PerfectEdge', dict(Decals='Slide', OpticLens='Optic', OpticDot='Optic'), {'Trigger': P3(880, 318), 'Mag': P3(1095, 598)})

run(build_all, 'ped')
