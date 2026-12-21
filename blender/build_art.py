# ARTHUR'S BLADE - mossy stone & aged-bronze relic revolver: cracked stone barrel blocks with twin muzzle spikes, rune glass reliquary
# on top, glowing crystal blade inlay, open bronze cylinder window with glowing rounds, knotwork bronze frame + stone grip (Legendary Grade).
# Ref: Legendary Grade/Arthur's Sword Ref.jpg, right profile crop 815,90,1560,495 (muzzle left). Muzzle px 55, bore py 155, 0.42 mm/px (~300 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'art', 'assets_leg_art', 'art.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 55, 155, 0.42
C0 = (-0.13, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 0.9, 0.0), C0), 'hero': (rel(0.45, 0.6, 0.2), C0),
         'q_front_hi': (rel(0.45, 0.42, 0.32), C0), 'q_rear_hi': (rel(-0.45, 0.42, 0.32), C0),
         'q_front_low': (rel(0.45, -0.46, -0.18), C0), 'q_rear_right': (rel(-0.45, -0.5, 0.16), C0),
         'front': (rel(0.9, 0.0, 0.0), C0), 'rear': (rel(-0.9, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.9), C0), 'under': (rel(0.0, 0.001, -0.9), C0)}
GROUPS = {'upper': ['Barrel', 'Reliquary', 'Decals'], 'lower': ['Frame', 'Grip', 'Trigger'], 'attach': ['Cylinder', 'Spikes']}

def materials():
    base_materials()
    shiny('art', body='#7a7e70', dark='#5a4630', trim='#a08060', seed=9830, rough=0.5)
    M['stone'] = worn('art_stone', '#5e6258', '#4a5a36', metal=0.0, rough=0.75, wear='#a8aca0', wear_rough=0.6, wear_metal=0.0, edge=0.6, patch=0.6, scratch=0.5, dirt=0.6, seed=9831)
    M['moss'] = worn('art_moss', '#4a6a28', '#3e5a22', metal=0.0, rough=0.85, wear='#6a8a3a', wear_rough=0.8, wear_metal=0.0, edge=0.3, patch=0.6, scratch=0.1, dirt=0.4, seed=9832)
    M['bronze'] = worn('art_bronze', '#6a4c34', '#5a4a36', metal=1.0, rough=0.36, wear='#c09060', wear_rough=0.18, edge=0.7, patch=0.4, scratch=0.4, dirt=0.5, seed=9833)
    M['steel'] = worn('art_steel', '#8a8c90', '#7a7c80', metal=1.0, rough=0.22, wear='#e0e2e6', wear_rough=0.1, edge=0.6, patch=0.2, scratch=0.3, dirt=0.2, seed=9834)
    M['glass'] = worn('art_glass', '#9ab0b8', '#8aa0a8', metal=0.2, rough=0.1, wear='#d0e0e8', wear_rough=0.1, edge=0.3, scratch=0.1, dirt=0.15, seed=9835)
    M['wht'] = worn('art_wht', '#2e2a24', None, metal=0.0, rough=0.6, wear='#4a4640', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9836)
    energy('cyan', '#60d8ff', 1.7)
    energy('gold', '#ffc040', 1.4)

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

GLOW, GLOW2, DEC = [], [], []
import random
RNG = random.Random(9837)

def build_barrel():
    fb = cprism('Barrel', cp([(55, 82), (180, 80), (182, 236), (58, 238)], 10), 22.0, 8.0)
    cut(fb, cyl('bore', (X(100), Z(155)), 7.0, X(200), X(40), 'X', 14))
    for xs in (85, 95, 105): through(fb, rrect(xs, 86, xs + 6, 100, 2), ch=0.4)
    parts = [mat(bevel(fb, 0.5, 1), M['stone'])]
    ub = cprism('ub', cp([(178, 78), (470, 76), (470, 150), (178, 152)], 8), 19.0, 7.0)
    through(ub, rrect(250, 113, 380, 125, 5), ch=0.6)
    for xs in (215, 228, 400, 415): through(ub, [(xs, 100), (xs + 6, 100), (xs + 6, 106), (xs, 106)], ch=0.3)
    parts.append(mat(bevel(ub, 0.5, 1), M['stone']))
    lb = cprism('lb', cp([(178, 150), (470, 150), (470, 236), (240, 236), (178, 236)], 9), 20.0, 7.5)
    for sgn in (1, -1): pocket(lb, [(300, 178), (420, 172), (420, 208), (300, 210)], 20.0, depth=2.5, sides=(sgn,), ch=1.0)
    parts.append(mat(bevel(lb, 0.5, 1), M['stone']))
    for sgn in (1, -1):                                                     # cracks (shallow cut seams) + moss patches
        for _ in range(6):
            x0 = RNG.uniform(70, 450); y0 = RNG.uniform(90, 225); k = 0 if x0 < 180 else (1 if y0 < 150 else 2)
            hb = (22.0, 19.0, 20.0)[k]; a, b = sorted((sgn * (hb - 1.0), sgn * (hb + 3.0)))
            cut(parts[k], gbox('ck', X(x0 + RNG.uniform(10, 30)), X(x0), a, b, Z(y0 + 1.5), Z(y0)))
        for _ in range(16):
            x0 = RNG.uniform(70, 450); y0 = RNG.uniform(85, 225); w = RNG.uniform(12, 35); h = RNG.uniform(6, 16)
            yb = 22.0 if x0 < 180 else (19.0 if y0 < 150 else 20.0)
            parts.append(flat([(x0, y0), (x0 + w, y0 + h * 0.2), (x0 + w * 0.8, y0 + h), (x0 + w * 0.1, y0 + h * 0.8)], sgn, yb, 0.8, M['moss']))
        DEC.append(mat(textw("ARTHUR'S BLADE", 80.0, 300, Z(140), sgn, lambda x, z: 19.3), M['wht']))
    for xs in (205, 440):                                                   # bronze straps
        parts.append(mat(bevel(cprism('bs', cp([(xs, 72), (xs + 18, 72), (xs + 18, 240), (xs, 240)], 3), 23.5, 4.0), 0.3, 1), M['bronze']))
    for sgn in (1, -1):
        GLOW.append(mat(flat([(320, 192), (360, 182), (402, 192), (360, 202)], sgn, 20.0, 1.6, M['cyan']), M['cyan']))
        parts.append(flat([(305, 192), (322, 184), (322, 200)], sgn, 20.0, 1.2, M['bronze']))
    GLOW.append(mat(plathe('orb', [(X(140), 0), (X(140), 6.0), (X(148), 10.0), (X(176), 10.0), (X(184), 6.0), (X(184), 0)], 12, Z(70)), M['cyan']))
    parts.append(mat(bevel(cprism('ob', cp([(140, 72), (185, 72), (185, 82), (140, 82)], 2), 9.0, 2.5), 0.2, 1), M['bronze']))
    return join('Barrel', parts)
def build_spikes():
    parts = []
    for py in (125, 185):
        parts.append(mat(plathe('sk', [(X(10), 0), (X(30), 2.0), (X(50), 3.2), (X(58), 4.0), (X(58), 0)], 8, Z(py)), M['steel']))
        parts.append(mat(plathe('sb', [(X(40), 0), (X(40), 4.5), (X(58), 4.5), (X(58), 0)], 8, Z(py)), M['bronze']))
    return join('Spikes', parts)
def build_reliquary():
    r = cprism('Reliquary', cp([(330, 12), (505, 12), (505, 70), (330, 70)], 6), 15.0, 5.0)
    for sgn in (1, -1): pocket(r, rrect(345, 22, 490, 60, 5), 15.0, depth=3.0, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(r, 0.3, 1), M['bronze'])]
    for sgn in (1, -1):
        parts.append(flat(rrect(347, 24, 488, 58, 4), sgn, 12.5, 0.8, M['glass']))
        for k in range(7):                                                  # rune glyphs: alternating cyan / gold strokes
            x0 = 355 + 19 * k; m = M['cyan'] if k % 2 else M['gold']; L = GLOW if k % 2 else GLOW2
            L.append(mat(flat([(x0, 30), (x0 + 3, 30), (x0 + 3, 50), (x0, 50)], sgn, 13.4, 0.4, m), m))
            L.append(mat(flat([(x0, 30), (x0 + 12, 37), (x0 + 12, 40), (x0, 33)], sgn, 13.4, 0.4, m), m))
    for xs in (360, 470): parts.append(mat(bevel(cprism('rf', cp([(xs, 68), (xs + 12, 68), (xs + 12, 80), (xs, 80)], 2), 8.0, 2.0), 0.2, 1), M['bronze']))
    for k in range(3): parts.append(mat(tube_path('wr', [Vector((X(px), 6.0 * (k - 1), Z(py))) for px, py in ((480, 50), (510, 60), (530, 80), (545, 95))], 1.0, M['dark'] if 'dark' in M else M['bronze'], 5), M['bronze']))
    return join('Reliquary', parts)
def build_frame():
    f = cprism('Frame', cp([(440, 76), (600, 80), (612, 100), (590, 190), (570, 250), (540, 255), (500, 300), (440, 300), (330, 270), (232, 240), (440, 236)], 10), 18.0, 7.0)
    through(f, rrect(462, 108, 562, 198, 10), ch=1.2)
    through(f, rrect(470, 208, 550, 250, 14), ch=1.2)
    through(f, [(450, 258), (500, 275), (495, 285), (445, 268)], ch=0.8)
    for sgn in (1, -1):
        pocket(f, [(260, 245), (430, 250), (430, 280), (330, 268)], 18.0, depth=1.0, sides=(sgn,), ch=0.4)
        pocket(f, [(570, 110), (600, 105), (590, 180), (568, 180)], 18.0, depth=1.0, sides=(sgn,), ch=0.4)
    parts = [mat(bevel(f, 0.4, 1), M['bronze'])]
    for sgn in (1, -1):                                                    # knotwork: interlaced raised strands
        for k in range(5):
            parts.append(flat([(270 + 30 * k, 246), (290 + 30 * k, 246), (298 + 30 * k, 258), (278 + 30 * k, 258)], sgn, 17.0, 1.4, M['bronze']))
        for k in range(3): parts.append(flat([(573, 115 + 22 * k), (595, 112 + 22 * k), (592, 128 + 22 * k), (571, 130 + 22 * k)], sgn, 17.0, 1.4, M['bronze']))
    fin = cprism('fin', cp([(530, 75), (548, 5), (565, 15), (575, 45), (605, 75)], 3), 5.0, 1.8); parts.append(mat(bevel(fin, 0.2, 1), M['bronze']))
    sp = cprism('sp', cp([(600, 95), (640, 98), (650, 120), (612, 118)], 3), 6.0, 2.0); parts.append(mat(bevel(sp, 0.2, 1), M['bronze']))
    return join('Frame', parts)
def build_cylinder():
    zc = Z(152)
    c = plathe('Cylinder', [(X(462), 0), (X(462), 14.0), (X(468), 17.5), (X(560), 17.5), (X(560), 0)], 12, zc)
    for k in range(6):
        a = k * pi / 3; y, z = 17.5 * cos(a), zc + 17.5 * sin(a)
        cut(c, cyl('ch', (y, z), 5.0, X(560), X(470), 'X', 10) if False else gbox('ch', X(555), X(475), y - 4.0, y + 4.0, z - 4.0, z + 4.0))
    parts = [mat(bevel(c, 0.3, 1), M['bronze'])]
    for k in range(6):
        a = k * pi / 3; y, z = 13.5 * cos(a), zc + 13.5 * sin(a)
        GLOW.append(mat(plathe('rd', [(X(468), 0), (X(468), 2.8), (X(478), 3.6), (X(552), 3.6), (X(552), 0)], 8, z, y), M['cyan']))
    return join('Cylinder', parts)
GRIP = [(568, 178), (650, 150), (700, 208), (742, 385), (612, 396), (602, 300), (562, 250)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 12), 20.0, 7.5)
    for sgn in (1, -1): pocket(g, [(615, 210), (680, 200), (715, 370), (630, 380)], 20.0, depth=2.0, sides=(sgn,), ch=1.0)
    parts = [mat(bevel(g, 0.4, 1), M['stone'])]
    for sgn in (1, -1):
        for k in range(4):
            parts.append(flat([(630 + 8 * k, 220 + 40 * k), (675 + 8 * k, 214 + 40 * k), (680 + 8 * k, 245 + 40 * k), (635 + 8 * k, 250 + 40 * k)], sgn, 18.0, 1.4, M['bronze'] if k % 2 else M['moss']))
    parts.append(mat(bevel(cprism('cap', cp([(608, 385), (745, 375), (748, 400), (610, 405)], 3), 21.0, 4.0), 0.3, 1), M['bronze']))
    return join('Grip', parts)
TRG = [(522, 212), (532, 212), (535, 248), (525, 250)]

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Spikes'] = build_spikes(); O['Reliquary'] = build_reliquary(); O['Frame'] = build_frame()
    O['Cylinder'] = build_cylinder(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['bronze'])
    O['Decals'] = join('Decals', DEC)
    O['GlowRunes'] = join('GlowRunes', GLOW)
    O['Glow2Gold'] = join('Glow2Gold', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Revolver', par, {'Trigger': P3(525, 214), 'Cylinder': P3(510, 152)})

run(build_all, 'art')
