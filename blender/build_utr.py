# "FOUNDRY UTILITARIAN" UT-99834-B heavy revolver with under-barrel tube (series 3, #3). Ref: refs/series3/04.jpg
# Traced on 04_grid.png (= image px - (20, 280)); the ref is a 3/4 view so the side profile is an estimate.
# Run: blender -b --python build_utr.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'utr', 'assets_ut', 'utr.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

from math import atan2
PX0, PY0, MMPX = 20, 130, 0.38          # muzzle face grid x 20, bore grid y 130; 985 px = 375 mm
C0 = (-0.19, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.6, 0.78, 0.2), C0), 'side': (rel(0.0, 1.12, 0.0), C0), 'rear': (rel(-0.58, 0.72, 0.28), C0),
         'right': (rel(0.62, -0.92, 0.2), C0), 'detail': (rel(0.18, 0.4, 0.08), (-0.2, 0, 0.0))}
GROUPS = {'upper': ['Frame', 'Shroud', 'Decals'], 'lower': ['Lower', 'Grip', 'Tube'], 'attach': ['Cylinder', 'Hammer', 'Trigger', 'Mesh']}
HW = 19.0
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
CYZ = Z(150)

def materials():
    base_materials()
    M['od'] = worn('utr_od', '#5a5f45', '#4c5039', metal=0.35, rough=0.5, wear='#aaa9a0', edge=2.4, patch=0.85, scratch=1.0, dirt=0.9, pits=0.25, seed=51)
    M['od2'] = worn('utr_od2', '#646a4f', '#555a42', metal=0.3, rough=0.52, wear='#b0afa6', edge=2.0, patch=0.8, scratch=0.9, dirt=0.8, seed=53)

def build_shroud():
    s = plof('Shroud', [(20, 98), (285, 92)], [(20, 205), (285, 205)], [(20, HW - 1), (285, HW)], 20, 285, 12, 32, 0.2)
    cut(s, cyl('c', (0, Z(130)), 7.5, X(120), X(10), 'X', 24))
    for sgn in (1, -1): kgroove(s, [(270, 95), (270, 205)], sgn, HW, 1.8, 1.2)
    parts = [mat(bevel(s, 1.6, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(40, 112), (262, 110), (262, 198), (40, 198)], sgn, HW - 0.3, 0.8, M['od2'], ch=4, rim=1.6, depth=0.5))
    parts.append(mat(bevel(prism('fs', PP([(88, 95), (98, 58), (140, 58), (148, 95)]), 'Y', -3, 3), 0.5, 2), M['dark']))
    return join('Shroud', parts)

def build_frame():
    f = plof('Frame', [(285, 92), (330, 60), (850, 52), (945, 85)], [(285, 205), (560, 205), (700, 220), (945, 225)], HW, 285, 945, 40, 32, 0.22)
    cut(f, box('c', X(845), X(690), -40, 40, Z(78), Z(222)))                              # cylinder window
    cut(f, prism('c', smooth(PP([(440, 175), (470, 118), (578, 112), (578, 182)]), 1), 'Y', -40, 40))   # copper mesh window
    for sgn in (1, -1):
        kgroove(f, [(330, 82), (690, 78)], sgn, HW, 1.6, 1.0)
        kgroove(f, [(400, 150), (420, 135), (400, 120)], sgn, HW, 1.8, 1.0)
        kgroove(f, [(425, 150), (445, 135), (425, 120)], sgn, HW, 1.8, 1.0)
    parts = [mat(bevel(f, 1.6, 2), M['od'])]
    rl = [mat(bevel(box('rl', X(750), X(345), -10, 10, Z(56), Z(46)), 0.6, 1), M['dark'])]
    for k in range(int((750 - 355) / 14)):
        x = 355 + k * 14; rl.append(mat(box('rt', X(x + 8), X(x), -10, 10, Z(46), Z(40)), M['dark']))
    parts += rl
    for sgn in (1, -1):
        parts.append(mat(bevel(box('acc', X(680), X(590), *yy(sgn, HW, HW + 6), Z(145), Z(100)), 1.0, 2), M['dark']))
        for k in range(3): parts.append(mat(box('accr', X(598 + k * 28 + 14), X(598 + k * 28), *yy(sgn, HW + 6, HW + 8), Z(145), Z(100)), M['dark']))
        for cc in ((280, 185), (545, 165), (690, 75), (845, 75), (905, 125), (922, 142), (888, 142)):
            parts.append(kpin(cc, sgn, HW - 0.2, 2.8 if cc[0] < 880 else 2.2, M['dark']))
    return join('Frame', parts)

def build_mesh():
    m = box('Mesh', X(575), X(445), -3, 3, Z(180), Z(112))
    parts = [mat(m, M['dark'])]
    for sgn in (1, -1):
        for k in range(4):     # copper wires bowing across the window, plus a grille
            pts = [P(455 + i * 10.5, 168 - k * 11 - 18 * sin(pi * i / 10)) for i in range(11)]
            for a, b in zip(pts, pts[1:]):
                L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5; cx, cz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
                o = cyl('cw', (0, cz), 1.5, cx - L / 2, cx + L / 2, 'X', 8)
                ang = atan2(b[1] - a[1], b[0] - a[0])
                for v in o.data.vertices:
                    x, z = v.co.x - cx, v.co.z - cz
                    v.co.x, v.co.z = cx + x * cos(ang) - z * sin(ang), cz + x * sin(ang) + z * cos(ang)
                    v.co.y += sgn * (6 + k * 2.5)
                parts.append(mat(o, M['copper']))
        for k in range(12):
            parts.append(mat(box('gr', X(450 + k * 11 + 2), X(450 + k * 11), *yy(sgn, 3, 4.2), Z(180), Z(112)), M['dark']))
    return join('Mesh', parts)

def build_tube():
    tz = Z(255)
    parts = [mat(lathe('Tube', [(X(45), 0), (X(45), 9), (X(50), 11), (X(200), 11), (X(205), 12.5), (X(560), 12.5), (X(560), 0)], 32, (0, tz)), M['steel'])]
    for px in (205, 290, 360, 440, 500):
        parts.append(mat(lathe('tr', [(X(px + 8), 0), (X(px + 8), 13.4), (X(px), 13.4), (X(px), 0)], 32, (0, tz)), M['gun']))
    cut(parts[0], cyl('c', (0, tz), 5, X(80), X(30), 'X', 20))
    parts.append(mat(bevel(box('clamp', X(470), X(430), -9, 9, Z(232), Z(205)), 1.0, 2), M['dark']))
    return join('Tube', parts)

def build_lower():
    lw = plof('Lower', [(560, 205), (860, 215)], [(560, 290), (600, 300), (860, 270)], HW - 2, 560, 860, 16, 28, 0.25)
    parts = [mat(bevel(lw, 1.4, 2), M['od'])]
    g = prism('guard', smooth(PP([(640, 282), (660, 322), (790, 322), (808, 282)]), 1), 'Y', -5, 5)
    cut(g, prism('c', PP([(668, 282), (676, 312), (780, 312), (792, 282)]), 'Y', -8, 8))
    parts.append(mat(bevel(g, 1.2, 2), M['steel']))
    for sgn in (1, -1): parts.append(kpin((700, 270), sgn, HW - 2.2, 2.6, M['dark']))
    return join('Lower', parts)

def build_cylinder():
    c = lathe('Cylinder', [(X(840), 0), (X(840), 27), (X(830), 31), (X(705), 31), (X(695), 27), (X(695), 0)], 48, (0, CYZ))
    cs = []
    for k in range(6):
        a = k * pi / 3
        cs.append(box('fl', X(822), X(718), -4, 4, CYZ + 27, CYZ + 36))
        cs[-1].rotation_euler = (a, 0, 0)
    for o in cs:
        bpy.context.view_layer.objects.active = o; o.select_set(True)
        o.location = (0, 0, 0)
    for o in cs:
        # rotate flute cutters about the cylinder axis
        for v in o.data.vertices:
            y, z = v.co.y, v.co.z - CYZ; a = o.rotation_euler[0]
            v.co.y, v.co.z = y * cos(a) - z * sin(a), CYZ + y * sin(a) + z * cos(a)
        o.rotation_euler = (0, 0, 0)
    cut(c, *cs)
    return mat(bevel(c, 0.8, 2), M['steel'])

def build_grip():
    g = prism('Grip', smooth(PP([(862, 185), (945, 172), (972, 215), (1040, 368), (1036, 424), (940, 442), (892, 332), (850, 250)]), 2), 'Y', -16, 16)
    parts = [mat(bevel(g, 3.6, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(882, 205), (940, 196), (1012, 362), (1008, 412), (948, 424), (902, 322)], sgn, 15.4, 1.2, M['od2'], ch=8))
        parts.append(kpin((942, 250), sgn, 16.4, 3.0, M['dark']))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Frame'] = build_frame(); O['Mesh'] = build_mesh(); log('upper')
    O['Tube'] = build_tube(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Cylinder'] = build_cylinder(); log('lower')
    O['Hammer'] = mat(bevel(prism('Hammer', smooth(PP([(850, 85), (872, 48), (900, 40), (895, 58), (880, 90)]), 1), 'Y', -4, 4), 0.6, 2), M['steel'])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(768, 238), (790, 240), (800, 270), (790, 302), (780, 300), (784, 272)]), 1), 'Y', -2.6, 2.6), 0.5, 2), M['steel'])
    yS = HW + 0.15
    def both(txt, w, cpx, py, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    lg = lambda: strip_mesh([gear((0, 0), 7, 5.6, 4.0, 10), gear((0, 0), 2.6, 2.0, 1.2, 6)])
    yG = 15.4 + 1.2 + 0.15
    d = (both('SN: UT-99834-B', 30, 105, 125) + both('FOUNDRY UTILITARIAN', 46, 125, 145) + both('CAL: 12.7mm', 24, 92, 172)
         + both('CAUTION: OVERSIZED CYLINDER', 34, 132, 193) + both('CAUTION: OVERSIZED CYLINDER', 26, 420, 70)
         + [place(lg(), lambda u, v: (X(975) - u, yG, Z(310) + v)), place(lg(), lambda u, v: (X(975) + u, -yG, Z(310) + v))])
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'FoundryUtilitarian', dict(Decals='Frame'),
                  {'Cylinder': Vector((0, 0, CYZ)), 'Hammer': P3(870, 88), 'Trigger': P3(780, 240)})

run(build_all, 'utr')
