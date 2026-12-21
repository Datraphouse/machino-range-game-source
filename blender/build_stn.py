# SATANUS - crimson slab-sided revolver: vented upper slide, glowing energy-weave flanks + cyan core strip, windowed cylinder,
# stencilled lower rail with chisel nose, textile grip (Legendary Grade).
# Ref: Legendary Grade/Satanus ref.jpg, side crop 400,195,1290,650 (muzzle left), x1 grid px. Muzzle px 10, bore py 85, 0.30 mm/px (263.5 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'stn', 'assets_leg_stn', 'stn.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 85, 0.30
C0 = (-0.13, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 0.8, 0.0), C0), 'hero': (rel(0.4, 0.55, 0.18), C0),
         'q_front_hi': (rel(0.4, 0.38, 0.3), C0), 'q_rear_hi': (rel(-0.4, 0.38, 0.3), C0),
         'q_front_low': (rel(0.4, -0.42, -0.16), C0), 'q_rear_right': (rel(-0.4, -0.45, 0.15), C0),
         'front': (rel(0.8, 0.0, 0.0), C0), 'rear': (rel(-0.8, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 0.8), C0), 'under': (rel(0.0, 0.001, -0.8), C0)}
GROUPS = {'upper': ['Slide', 'Rear', 'Decals'], 'lower': ['Frame', 'Grip', 'Trigger', 'Rail'], 'attach': ['Cylinder', 'Muzzle']}

def materials():
    base_materials()
    shiny('stn', body='#8a1e2a', dark='#5a1219', trim='#c04050', seed=9780, rough=0.3)
    M['red'] = worn('stn_red', '#8e2030', '#7a1a28', metal=0.85, rough=0.32, wear='#d87080', wear_rough=0.18, edge=0.6, patch=0.3, scratch=0.45, dirt=0.3, seed=9781)
    M['redd'] = worn('stn_redd', '#5a141c', '#4a1018', metal=0.85, rough=0.35, wear='#b05060', wear_rough=0.2, edge=0.6, patch=0.3, scratch=0.4, dirt=0.35, seed=9782)
    M['steel'] = worn('stn_steel', '#3a3c40', '#323438', metal=0.95, rough=0.3, wear='#a0a4a8', wear_rough=0.15, edge=0.7, patch=0.25, scratch=0.45, dirt=0.35, seed=9783)
    M['grip'] = worn('stn_grip', '#2a2c34', '#3a2430', metal=0.1, rough=0.7, wear='#5a5e68', wear_rough=0.6, edge=0.4, patch=0.4, scratch=0.2, dirt=0.4, seed=9784)
    M['wht'] = worn('stn_wht', '#e8d8dc', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9785)
    energy('cyan', '#40f0ff', 1.6)
    energy('mag', '#ff3080', 1.3)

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

def build_slide():
    s = cprism('Slide', cp([(15, 32), (520, 30), (540, 40), (540, 128), (100, 130), (15, 125)], 6), 15.0, 5.5)
    cut(s, cyl('bore', (X(300), Z(85)), 5.5, X(560), X(0), 'X', 14))
    for sgn in (1, -1):
        pocket(s, [(75, 70), (115, 70), (115, 100), (75, 100)], 15.0, depth=3.0, sides=(sgn,), ch=1.0)
        pocket(s, rrect(130, 45, 330, 62, 4), 15.0, depth=1.2, sides=(sgn,), ch=0.5)
        pocket(s, rrect(270, 70, 500, 118, 8), 15.0, depth=2.0, sides=(sgn,), ch=0.8)
    for xs in (150, 400): through(s, rrect(xs, 50, xs + 60, 62, 3), ch=0.6)
    for px in list(range(80, 150, 22)) + list(range(185, 260, 22)) + list(range(290, 480, 27)):
        for yh in (-6.0, 6.0): cut(s, cyl('vh', (X(px), yh), 2.6, Z(48), Z(20), 'Z', 10))
    parts = [mat(bevel(s, 0.3, 1), M['red'])]
    for xs in (220, 340, 460): parts.append(mat(bevel(cprism('sl', cp([(xs, 26), (xs + 6, 26), (xs + 6, 60), (xs, 60)], 1.5), 15.6, 1.0), 0.2, 1), M['redd']))
    parts.append(mat(bevel(cprism('fs', cp([(30, 30), (60, 30), (55, 10), (40, 10)], 2), 3.0, 1.0), 0.2, 1), M['redd']))
    parts.append(mat(bevel(cprism('rs', cp([(640, 30), (668, 30), (668, 10), (650, 8)], 2), 6.0, 1.5), 0.2, 1), M['steel']))
    for sgn in (1, -1):
        GLOW.append(mat(gbox('cs', X(480), X(100), sgn * 15.0, sgn * 15.6, Z(132), Z(126)), M['cyan']))
        for k in range(7):                                                # energy weave lines on the flank
            pts = [Vector((X(280 + 25 * t), sgn * 13.6, Z(115 - 6 * k - 10 * sin(t * 0.9 + k * 0.6)))) for t in range(10)]
            GLOW.append(mat(tube_path('ew', pts, 0.35, M['cyan'], 4), M['cyan']))
    return join('Slide', parts)
def build_muzzle():
    parts = [mat(bevel(cprism('mb', cp([(2, 58), (22, 58), (22, 112), (2, 112)], 3), 11.0, 3.0), 0.3, 1), M['steel'])]
    for k in range(4): parts.append(mat(plathe('rb', [(X(4 + 5 * k), 0), (X(4 + 5 * k), 12.0), (X(6 + 5 * k), 12.0), (X(6 + 5 * k), 0)], 8, Z(85)), M['steel']))
    return join('Muzzle', parts)
def build_rear():
    r = cprism('Rear', cp([(520, 30), (650, 28), (700, 50), (830, 92), (830, 148), (680, 165), (680, 50), (530, 50)], 6), 16.0, 5.5)
    for sgn in (1, -1): pocket(r, [(720, 80), (790, 90), (790, 135), (720, 135)], 16.0, depth=1.2, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(r, 0.3, 1), M['red'])]
    for sgn in (1, -1):
        DEC.append(mat(textw('SATANUS', 22.0, 755, Z(112), sgn, lambda x, z: 16.2), M['wht']))
        parts.append(flat([(700, 152), (730, 152), (730, 168), (700, 168)], sgn, 16.0, 1.6, M['steel']))
        GLOW2.append(mat(cyl('led', (X(800), Z(105)), 2.0, sgn * 16.0, sgn * 16.9, 'Y', 10), M['mag']))
    hm = cprism('hm', cp([(805, 88), (850, 70), (858, 82), (825, 100)], 2), 4.0, 1.3); parts.append(mat(bevel(hm, 0.2, 1), M['steel']))
    return join('Rear', parts)
def build_cylinder():
    zc = Z(115)
    prof = [(X(522), 0), (X(522), 15.0), (X(528), 18.5), (X(668), 18.5), (X(675), 15.0), (X(675), 0)]
    c = plathe('Cylinder', prof, 12, zc)
    for k in range(6):
        a = k * pi / 3 + pi / 6; y, z = 18.5 * cos(a), zc + 18.5 * sin(a)
        cut(c, gbox('fl', X(650), X(545), y - 2.5, y + 2.5, z - 2.5, z + 2.5))
    parts = [mat(bevel(c, 0.3, 1), M['redd'])]
    parts.append(mat(plathe('ax', [(X(510), 0), (X(510), 4.0), (X(690), 4.0), (X(690), 0)], 8, zc), M['steel']))
    for sgn in (1, -1):                                                     # glowing window frame around the cylinder
        GLOW.append(mat(tube_path('wf', [Vector((X(px), sgn * 19.4, Z(py))) for px, py in ((525, 55), (670, 55), (680, 65), (680, 165), (670, 178), (530, 178), (520, 168), (520, 65), (525, 55))], 0.6, M['cyan'], 4), M['cyan']))
    return join('Cylinder', parts)
def build_rail():
    r = cprism('Rail', cp([(30, 150), (530, 145), (530, 215), (100, 215), (30, 160)], 6), 13.0, 4.5)
    for sgn in (1, -1): pocket(r, rrect(110, 180, 500, 208, 5), 13.0, depth=1.5, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(r, 0.3, 1), M['redd'])]
    for sgn in (1, -1):
        DEC.append(mat(textw('SATANUS // H29 9AS', 30.0, 200, Z(195), sgn, lambda x, z: 11.6), M['wht']))
        parts.append(flat(rrect(270, 157, 320, 170, 3), sgn, 13.0, 1.8, M['steel']))
    return join('Rail', parts)
def build_frame():
    f = cprism('Frame', cp([(500, 130), (700, 150), (830, 150), (830, 200), (700, 215), (690, 282), (520, 282), (520, 245), (480, 215)], 6), 14.0, 5.0)
    through(f, rrect(545, 215, 680, 272, 14), ch=1.5)
    through(f, rrect(520, 50, 680, 178, 12), ch=1.0)
    return mat(bevel(f, 0.3, 1), M['red'])
def build_grip():
    g = cprism('Grip', cp([(700, 205), (830, 195), (845, 240), (880, 400), (870, 425), (750, 435), (735, 330), (705, 280)], 12), 16.0, 6.0)
    for sgn in (1, -1): pocket(g, [(745, 250), (815, 240), (850, 395), (770, 410)], 16.0, depth=1.8, sides=(sgn,), ch=1.0)
    parts = [mat(bevel(g, 0.3, 1), M['grip'])]
    for sgn in (1, -1):
        for k in range(6): parts.append(flat([(755 + 4 * k, 270 + 22 * k), (825 + 4 * k, 262 + 22 * k), (827 + 4 * k, 268 + 22 * k), (757 + 4 * k, 276 + 22 * k)], sgn, 14.2, 2.0, M['grip']))
    bp = cprism('bp', cp([(745, 420), (875, 410), (885, 440), (750, 450)], 3), 17.0, 3.0); parts.append(mat(bevel(bp, 0.2, 1), M['steel']))
    return join('Grip', parts)
TRG = [(630, 222), (645, 222), (662, 262), (655, 272), (642, 268), (633, 245)]

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Muzzle'] = build_muzzle(); O['Rear'] = build_rear(); O['Cylinder'] = build_cylinder()
    O['Rail'] = build_rail(); O['Frame'] = build_frame(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['steel'])
    O['Decals'] = join('Decals', DEC)
    O['GlowWeave'] = join('GlowWeave', GLOW)
    O['GlowAltLed'] = join('GlowAltLed', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Revolver', par, {'Trigger': P3(635, 225), 'Cylinder': P3(600, 115)})

run(build_all, 'stn')
