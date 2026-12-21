# ANACONDREAD - gunmetal & void-purple pump shotgun: cage muzzle brake + underbarrel tube brake, gold-filigree shroud with a glowing
# void-coil window, three octagon crystal ports, purple holo optic, scalloped purple pump, skeleton stock (Legendary Grade).
# Ref: Legendary Grade/Anacondread.jpg (single 3/4 image), crop 10,140,1350,580 shear 0.055 scale 0.85. Muzzle px 5, bore py 185, 0.88 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'ana', 'assets_leg_ana', 'ana.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 185, 0.88
C0 = (-0.5, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.3, 0.0), C0), 'hero': (rel(1.25, 1.55, 0.5), C0),
         'q_front_hi': (rel(1.25, 1.05, 0.82), C0), 'q_rear_hi': (rel(-1.25, 1.05, 0.82), C0),
         'q_front_low': (rel(1.25, -1.15, -0.45), C0), 'q_rear_right': (rel(-1.25, -1.25, 0.4), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.3), C0), 'under': (rel(0.0, 0.001, -2.3), C0)}
GROUPS = {'upper': ['Shroud', 'Optic', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Stock'], 'attach': ['Pump', 'Brakes']}

def materials():
    base_materials()
    shiny('ana', body='#3e4044', dark='#2a2236', trim='#b89a5a', seed=9850, rough=0.28)
    M['gun'] = worn('ana_gun', '#404246', '#36383c', metal=0.95, rough=0.28, wear='#9a9ca0', wear_rough=0.15, edge=0.6, patch=0.25, scratch=0.4, dirt=0.3, seed=9851)
    M['purple'] = worn('ana_purple', '#2e2440', '#261e36', metal=0.3, rough=0.45, wear='#5a4a74', wear_rough=0.35, edge=0.5, patch=0.35, scratch=0.25, dirt=0.35, seed=9852)
    M['dark'] = worn('ana_dark', '#1e1f22', '#18191c', metal=0.85, rough=0.32, wear='#66686c', wear_rough=0.2, edge=0.6, patch=0.3, scratch=0.4, dirt=0.35, seed=9853)
    M['gold'] = worn('ana_gold', '#c0a060', '#b09050', metal=1.0, rough=0.22, wear='#f0d8a0', wear_rough=0.12, edge=0.5, patch=0.2, scratch=0.3, dirt=0.2, seed=9854)
    M['glass'] = worn('ana_glass', '#6a40b0', '#5a38a0', metal=0.2, rough=0.08, wear='#a080e0', wear_rough=0.08, edge=0.3, scratch=0.1, dirt=0.1, seed=9855)
    M['wht'] = worn('ana_wht', '#e8e6ee', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9856)
    energy('void', '#a040ff', 1.8)
    energy('holo', '#9060ff', 1.2)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=3):
    c = [(x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)]
    return [(cx + r * cos(a0 + pi / 2 * i / n), cy + r * sin(a0 + pi / 2 * i / n)) for cx, cy, a0 in c for i in range(n + 1)]
def flat(pts_px, sgn, y0, t, m): return mat(_flat_prism('fp', PP(pts_px), 'Y', *yy(sgn, y0, y0 + t)), m)
def cprism(name, pts, hw, ch, yc=0.0):
    inner = _offset(pts, ch); bm = bmesh.new(); n = len(pts)
    A1 = [bm.verts.new((x, yc + hw - ch, z)) for x, z in pts]; A2 = [bm.verts.new((x, yc - (hw - ch), z)) for x, z in pts]
    B1 = [bm.verts.new((x, yc + hw, z)) for x, z in inner]; B2 = [bm.verts.new((x, yc - hw, z)) for x, z in inner]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((A1[i], A1[j], A2[j], A2[i])); bm.faces.new((A1[i], B1[i], B1[j], A1[j])); bm.faces.new((A2[i], A2[j], B2[j], B2[i]))
    bm.faces.new(B1); bm.faces.new(B2)
    return mk(name, bm)
def octo(cx, cy, r): return [(cx + r * cos(pi / 8 + k * pi / 4), cy + r * sin(pi / 8 + k * pi / 4)) for k in range(8)]

GLOW, GLOW2, DEC = [], [], []

def build_brakes():
    b = plathe('Brakes', [(X(5), 14.0), (X(5), 33.0), (X(15), 36.0), (X(95), 36.0), (X(105), 30.0), (X(105), 14.0)], 8, Z(183))
    for k in range(3):
        for a in range(4):
            yy_ = 36.0 * cos(a * pi / 2 + pi / 4); zz = Z(183) + 36.0 * sin(a * pi / 2 + pi / 4)
            cut(b, gbox('bw', X(25 + 25 * k), X(12 + 25 * k), yy_ - 12.0, yy_ + 12.0, zz - 12.0, zz + 12.0))
    parts = [mat(bevel(b, 0.3, 1), M['dark'])]
    lb = plathe('lb', [(X(5), 10.0), (X(5), 20.0), (X(12), 22.0), (X(130), 22.0), (X(130), 10.0)], 10, Z(258))
    for xs in (20, 45): cut(lb, gbox('lw', X(xs + 12), X(xs), -30.0, 30.0, Z(262), Z(254)))
    parts.append(mat(bevel(lb, 0.3, 1), M['dark']))
    for xs in (100, 118): parts.append(mat(plathe('gr', [(X(xs), 0), (X(xs), 23.5), (X(xs + 5), 23.5), (X(xs + 5), 0)], 10, Z(258)), M['gold']))
    return join('Brakes', parts)
def build_shroud():
    s = cprism('Shroud', cp([(100, 160), (140, 142), (500, 140), (820, 138), (820, 240), (110, 242)], 10), 27.0, 12.0)
    cut(s, cyl('bore', (X(300), Z(185)), 14.0, X(830), X(90), 'X', 16))
    through(s, [(180, 190), (290, 186), (330, 205), (380, 195), (420, 182), (480, 190), (480, 228), (180, 228)], ch=1.5)
    for sgn in (1, -1):
        pocket(s, rrect(250, 147, 490, 160, 5), 27.0, depth=1.5, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(s, 0.4, 1), M['gun'])]
    for sgn in (1, -1):
        y = sgn * 29.0
        GLOW.append(mat(plathe('vc', [(X(185), 0), (X(185), 12.0), (X(478), 12.0), (X(478), 0)], 12, Z(208), y * 0.0) if sgn > 0 else plathe('vc2', [(X(185), 0), (X(185), 1.0), (X(186), 1.0), (X(186), 0)], 4, Z(208)), M['void']))
        for k in range(14):                                                 # coil turns in the window
            parts.append(mat(cyl('ct', (X(195 + 20 * k), Z(208)), 15.0 - 3.0 * (k % 2), sgn * 26.0, sgn * 27.5, 'Y', 12) if False else plathe('ct', [(X(195 + 20 * k), 12.0), (X(195 + 20 * k), 16.0), (X(199 + 20 * k), 16.0), (X(199 + 20 * k), 12.0)], 12, Z(208)), M['gold']))
        for (a, b) in (((150, 168), (500, 165)), ((150, 236), (480, 236)), ((180, 186), (290, 182))):
            parts.append(mat(tube_path('fl', [Vector((X(a[0]), sgn * 27.1, Z(a[1]))), Vector((X(b[0]), sgn * 27.1, Z(b[1])))], 0.6, M['gold'], 4), M['gold']))
    for xs in (140, 180, 230, 290, 350, 420, 485, 560, 640):
        parts.append(mat(bevel(cprism('bd', cp([(xs, 136), (xs + 10, 136), (xs + 10, 244), (xs, 244)], 2), 29.5 if xs < 500 else 31.0, 4.5), 0.2, 1), M['dark']))
    return join('Shroud', parts)
def build_pump():
    p = cprism('Pump', cp([(125, 248), (500, 245), (505, 275), (470, 318), (440, 298), (400, 318), (360, 298), (320, 318), (280, 298), (240, 318), (200, 298), (150, 318), (125, 300)], 8), 33.0, 13.0)
    for sgn in (1, -1): pocket(p, [(210, 258), (420, 256), (390, 280), (240, 282)], 30.0, depth=2.0, sides=(sgn,), ch=0.8)
    return mat(bevel(p, 0.4, 1), M['purple'])
def build_receiver():
    r = cprism('Receiver', cp([(500, 140), (820, 136), (880, 150), (905, 185), (900, 262), (770, 268), (500, 250)], 10), 30.0, 13.0)
    for (cx) in (710, 752, 794): through(r, octo(cx, 212, 17), ch=1.0)
    parts = [mat(bevel(r, 0.4, 1), M['gun'])]
    for cx in (710, 752, 794):
        GLOW.append(mat(cprism('cr', cp(octo(cx, 212, 15), 1.0), 26.0, 5.0), M['void']))
        for sgn in (1, -1): GLOW.append(mat(flat(octo(cx, 212, 14), sgn, 29.0, 2.5, M['void']), M['void']))
        for sgn in (1, -1): parts.append(mat(cprism('cf', [P(*p) for p in octo(cx, 212, 20)], 1.0, 0.6, sgn * 34.5), M['dark']) if False else flat([(cx - 18, 194), (cx + 18, 194), (cx + 18, 197), (cx - 18, 197)], sgn, 30.0, 1.0, M['gold']))
    for sgn in (1, -1):
        DEC.append(mat(textw('VOIDFALL FOUNDRY - MARK III', 120.0, 755, Z(178), sgn, lambda x, z: 30.2), M['wht']))
        for (ex) in (685, 805): DEC.append(mat(flat([(ex - 18, 160), (ex, 150), (ex + 18, 160), (ex + 6, 168), (ex, 180), (ex - 6, 168)], sgn, 30.0, 0.5, M['wht']), M['wht']))
    rl = cprism('rl', cp([(580, 128), (760, 126), (760, 140), (580, 142)], 2), 14.0, 3.0); parts.append(mat(bevel(rl, 0.2, 1), M['dark']))
    return join('Receiver', parts)
def build_optic():
    b = cprism('Optic', cp([(590, 105), (750, 105), (752, 128), (590, 130)], 4), 20.0, 5.0)
    parts = [mat(bevel(b, 0.3, 1), M['dark'])]
    fr = cprism('fr', cp([(612, 105), (615, 55), (700, 52), (725, 75), (712, 105)], 3), 18.0, 4.0)
    through(fr, [(622, 98), (625, 62), (695, 60), (712, 78), (705, 98)], ch=0.6)
    parts.append(mat(bevel(fr, 0.3, 1), M['dark']))
    GLOW2.append(mat(cprism('gl', cp([(622, 98), (625, 62), (695, 60), (712, 78), (705, 98)], 1.0), 1.0, 0.4), M['glass']))
    return join('Optic', parts)
def build_stock():
    s = cprism('Stock', cp([(880, 165), (1080, 145), (1095, 132), (1139, 136), (1139, 330), (1112, 332), (1100, 300), (990, 265), (900, 262)], 12), 17.0, 7.0)
    through(s, [(940, 190), (1075, 168), (1095, 280), (1000, 248), (945, 240)], ch=2.0)
    parts = [mat(bevel(s, 0.4, 1), M['gun'])]
    for sgn in (1, -1): parts.append(flat([(1100, 160), (1130, 150), (1132, 310), (1105, 300)], sgn, 17.0, 1.8, M['purple']))
    return join('Stock', parts)
GRIP = [(800, 258), (880, 250), (935, 368), (930, 395), (880, 406), (855, 390), (835, 320)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 16.0, 7.0)
    parts = [mat(bevel(g, 0.3, 1), M['gun'])]
    for sgn in (1, -1): parts.append(mat(bevel(cprism('gp', cp([(845, 280), (880, 272), (920, 370), (880, 390)], 5), 1.5, 1.0, sgn * 16.5), 0.2, 1), M['purple']))
    gd = cprism('gd', cp([(770, 250), (820, 255), (820, 300), (790, 300)], 4), 9.0, 2.5); through(gd, [(782, 262), (812, 264), (810, 290), (795, 290)], ch=0.5)
    parts.append(mat(bevel(gd, 0.2, 1), M['gun']))
    return join('Grip', parts)
TRG = [(795, 262), (806, 262), (808, 292), (798, 294)]

def build_all():
    materials()
    O = {}
    O['Brakes'] = build_brakes(); O['Shroud'] = build_shroud(); O['Pump'] = build_pump(); O['Receiver'] = build_receiver()
    O['Optic'] = build_optic(); O['Stock'] = build_stock(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['dark'])
    O['Decals'] = join('Decals', DEC)
    O['GlowVoid'] = join('GlowVoid', GLOW)
    O['Glow2Holo'] = join('Glow2Holo', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Shotgun', par, {'Trigger': P3(798, 264), 'Pump': P3(310, 280)})

run(build_all, 'ana')
