# LUCIFER (sheet titled "BELIAL") - crimson arc-core energy auto rifle (Legendary Grade). Ref: Legendary Grade/Lucifer ref.jpg,
# right side profile crop 975,440,1555,645 x2 (refs/leg/lcf_grid.png; muzzle on the left). Muzzle px 15, bore py 160, 0.8 mm/px (~900 mm).
# Identity: dark box muzzle brake, crimson core housing with a glass capsule over a copper coil + purple arcs, long top rod,
# dark lower rail under the core, crimson receiver with inverted-triangle winged-gear emblem panel and grey sensor box, tall flip-up
# twin-prong rear sight, angular slab-sided magwell plate, box mag, skeleton thumbhole grip frame with ribbed pistol grip,
# skeleton stock bar with slot, lower stock block, tall butt plate.
# FX: core arcs + coil glow (GlowArc flares on fire), steady purple core light (Glow).
import os
from mathutils import Vector, Matrix
from math import atan2, pi, cos, sin
GID, ASSETS, GLB = 'lcf', 'assets_leg_lcf', 'lcf.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 15, 160, 0.8
C0 = (-0.46, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.2, 1.6, 0.5), C0),
         'q_front_hi': (rel(1.3, 1.1, 0.9), C0), 'q_rear_hi': (rel(-1.3, 1.1, 0.9), C0),
         'q_front_low': (rel(1.3, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.3, -1.4, 0.4), C0),
         'front': (rel(2.4, 0.0, 0.0), C0), 'rear': (rel(-2.4, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.6), C0), 'under': (rel(0.0, 0.001, -2.6), C0)}
GROUPS = {'upper': ['Brake', 'Core', 'Receiver', 'Sight', 'Rod', 'Decals'], 'lower': ['Rail', 'Lower', 'Grip', 'Stock', 'Trigger'], 'attach': ['Mag']}

def materials():
    base_materials()
    shiny('lcf', body='#7a1e22', dark='#26282c', trim='#8a8f95', seed=9960, rough=0.3)
    M['red'] = worn('lcf_red', '#7c2026', '#6a1a20', metal=0.6, rough=0.34, wear='#c0a8a0', wear_rough=0.2, edge=0.8, patch=0.35, scratch=0.5, dirt=0.4, seed=9961)
    M['dark'] = worn('lcf_dark', '#2c2f34', '#25282c', metal=0.75, rough=0.36, wear='#8e959c', wear_rough=0.2, edge=0.8, patch=0.3, scratch=0.5, dirt=0.4, seed=9962)
    M['grey'] = worn('lcf_grey', '#4e545a', '#454a50', metal=0.7, rough=0.38, wear='#a8aeb4', wear_rough=0.25, edge=0.7, patch=0.3, scratch=0.5, dirt=0.4, seed=9963)
    M['copper'] = worn('lcf_cu', '#a8582e', '#924a26', metal=1.0, rough=0.28, wear='#e09060', wear_rough=0.15, edge=0.5, patch=0.2, scratch=0.3, dirt=0.3, seed=9964)
    M['steel'] = worn('lcf_steel', '#8a9097', '#7c8188', metal=0.95, rough=0.26, wear='#d0d4d8', wear_rough=0.12, edge=0.6, patch=0.2, scratch=0.4, dirt=0.3, seed=9965)
    M['wht'] = worn('lcf_wht', '#d8d4cc', None, metal=0.0, rough=0.5, wear='#a09a90', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9966)
    M['glass'] = simple('GLASS', '#c8b0ff', rough=0.04, transmission=1.0)
    energy('arc', '#c060ff', 1.4)
    energy('core', '#8a50ff', 1.0)
    M['decal'] = M['wht']

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=4):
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

GLOW, ARC, DEC = [], [], []
ZC = Z(160)

def build_brake():
    b = cprism('Brake', cp([(15, 130), (150, 130), (150, 196), (15, 196)], 8), 24.0, 6.0)
    cut(b, cyl('bore', (0, ZC), 8.0, X(60), X(5), 'X', 16))
    for sgn in (1, -1):
        for x0 in (30, 62, 94): through(b, rrect(x0, 142, x0 + 20, 184, 5), ch=1.0) if False else pocket(b, rrect(x0, 142, x0 + 20, 184, 5), 24.0, depth=6.0, sides=(sgn,), ch=1.0)
    parts = [mat(bevel(b, 0.5, 1), M['dark'])]
    parts.append(mat(bevel(plathe('bc', [(X(150), 0), (X(150), 22.0), (X(160), 24.0), (X(175), 24.0), (X(175), 0)], 16, ZC), 0.4, 1), M['grey']))
    return join('Brake', parts)

# ---------------- arc core: front collar, glass capsule, copper coil, rear collar
def build_core():
    zc = Z(160)
    parts = []
    parts.append(mat(bevel(plathe('cf', [(X(160), 0), (X(160), 30.0), (X(166), 33.0), (X(200), 33.0), (X(205), 30.0), (X(205), 0)], 16, zc), 0.5, 1), M['red']))
    parts.append(mat(bevel(plathe('cr', [(X(440), 0), (X(440), 30.0), (X(446), 33.0), (X(470), 33.0), (X(470), 0)], 16, zc), 0.5, 1), M['red']))
    parts.append(mat(plathe('cax', [(X(200), 0), (X(200), 8.0), (X(445), 8.0), (X(445), 0)], 12, zc), M['steel']))
    for k in range(22):
        a = 220 + k * 10
        parts.append(mat(plathe('coil', [(X(a), 8.0), (X(a), 17.0), (X(a + 6), 17.0), (X(a + 6), 8.0)], 16, zc), M['copper']))
    for sgn in (1, -1):                                       # top spine + side ribs holding the capsule
        parts.append(mat(bevel(gbox('rib', X(205), X(440), *yy(sgn, 22.0, 30.0), Z(126), Z(132)), 0.6, 1), M['red']))
        parts.append(mat(bevel(gbox('rib2', X(205), X(440), *yy(sgn, 22.0, 30.0), Z(190), Z(196)), 0.6, 1), M['red']))
    GLOW.append(mat(plathe('cg', [(X(212), 0), (X(212), 6.5), (X(436), 6.5), (X(436), 0)], 12, zc), M['core']))
    for sgn in (1, -1):
        ARC.extend(arcs(X(215), X(435), zc - 15.0, zc + 15.0, sgn * 18.0, M['arc'], n=5, seed=30 + sgn))
        ARC.extend(arcs(X(160), X(440), zc - 25.0, zc + 28.0, sgn * 33.5, M['arc'], n=3, seed=40 + sgn))
    gl = plathe('OpticLensCore', [(X(203), 0), (X(203), 26.0), (X(212), 29.0), (X(434), 29.0), (X(442), 26.0), (X(442), 0)], 24, zc)
    return join('Core', parts), mat(gl, M['glass'])

# ---------------- receiver + emblem + sensor box, top rod, sight
REC = [(465, 100), (870, 100), (870, 205), (660, 212), (475, 210), (465, 196)]
def build_receiver():
    r = cprism('Receiver', cp(REC, 6), 26.0, 6.0)
    for sgn in (1, -1):
        pocket(r, rrect(890 - 120, 140, 860, 160, 6), 26.0, depth=3.0, sides=(sgn,), ch=0.8)
        for k in range(6): kgroove(r, [(780 + 12 * k, 175), (780 + 12 * k, 195)], sgn, 26.0, w=2.0, d=1.8)
    parts = [mat(bevel(r, 0.5, 1), M['red'])]
    for sgn in (1, -1):
        parts.append(kplate([(595, 112), (760, 112), (690, 190), (665, 190)], sgn, 26.0, 2.4, M['red'], ch=1, bev=0.3))
        parts.append(kplate(rrect(500, 124, 620, 178, 6), sgn, 26.0, 4.0, M['grey'], ch=1.5, bev=0.3))
        for c in ((520, 140), (548, 140), (576, 140)): parts.append(kpin(c, sgn, 30.0, 3.0, M['steel'], h=1.4))
        parts.append(kplate(rrect(526, 155, 596, 172, 3), sgn, 30.0, 0.6, M['dark'], ch=0.4, bev=0.1))
        parts.append(kplate(rrect(480, 196, 650, 214, 3), sgn, 26.0, 2.0, M['dark'], ch=0.8, bev=0.2))
        # winged gear emblem (raised wings + gear ring + V)
        parts.append(kpin((678, 145), sgn, 28.4, 9.0, M['wht'], h=0.6))
        parts.append(kpin((678, 145), sgn, 29.0, 6.0, M['red'], h=0.6))
        for wsg in (1, -1):
            parts.append(flat([(678 + wsg * 10, 140), (678 + wsg * 34, 132), (678 + wsg * 30, 140), (678 + wsg * 12, 150)], sgn, 28.4, 0.6, M['wht']))
        DEC.append(mat(textw('BL-01-K-5', 30.0, 678, Z(172), sgn, lambda x, z: 28.5), M['wht']))
    return join('Receiver', parts)
def build_rod():
    parts = [mat(cyl('rod', (0.0, Z(104)), 4.0, X(1100), X(160), 'X', 12), M['steel'])]
    for x in (170, 470): parts.append(mat(bevel(gbox('rc', X(x), X(x + 16), -8.0, 8.0, Z(98), Z(128)), 0.4, 1), M['dark']))
    parts.append(mat(bevel(cprism('rl', cp([(640, 88), (800, 88), (800, 100), (640, 100)], 2), 12.0, 3.0), 0.3, 1), M['dark']))
    for k in range(10): pass
    return join('Rod', parts)
def build_sight():
    parts = []
    base = cprism('sb', cp([(680, 70), (790, 70), (790, 90), (680, 90)], 3), 14.0, 3.0)
    parts.append(mat(bevel(base, 0.3, 1), M['dark']))
    for yc in (-6.5, 6.5):
        p = cprism('pr', cp([(705, 12), (725, 12), (740, 72), (712, 72)], 2), 3.0, 1.0, yc=yc)
        parts.append(mat(bevel(p, 0.2, 1), M['dark']))
    for sgn in (1, -1): parts.append(kpin((760, 80), sgn, 14.0, 4.0, M['steel'], h=1.4))
    return join('Sight', parts)

# ---------------- lower: rail under the core, magwell plate, grip frame, mag, stock
def build_rail():
    r = cprism('Rail', cp([(110, 196), (440, 196), (440, 245), (130, 245), (110, 225)], 5), 20.0, 5.0)
    for sgn in (1, -1):
        for x0 in range(150, 420, 45): pocket(r, rrect(x0, 208, x0 + 30, 234, 4), 20.0, depth=2.5, sides=(sgn,), ch=0.6)
    return mat(bevel(r, 0.4, 1), M['dark'])
LOWER = [(475, 205), (700, 205), (720, 250), (725, 345), (640, 345), (560, 290), (480, 290)]
def build_lower():
    l = cprism('Lower', cp(LOWER, 8), 24.0, 7.0)
    parts = [mat(bevel(l, 0.5, 1), M['grey'])]
    for sgn in (1, -1):
        parts.append(kplate([(495, 215), (600, 215), (600, 260), (495, 260)], sgn, 24.0, 2.0, M['dark'], ch=0.8, bev=0.2))
        DEC.append(mat(textw('ARC 7.62', 22.0, 545, Z(232), sgn, lambda x, z: 26.1), M['wht']))
        parts.append(kplate([(570, 285), (610, 265), (625, 290), (585, 310)], sgn, 24.0, 2.4, M['red'], ch=0.6, bev=0.2))
        kgroove(parts[0], [(640, 345), (720, 260)], sgn, 24.0, w=2.0, d=1.8)
    return join('Lower', parts)
GRIPF = [(720, 228), (880, 228), (870, 330), (880, 355), (720, 360), (700, 340)]
def build_grip():
    f = cprism('Grip', cp(GRIPF, 6), 14.0, 4.0)
    through(f, rrect(735, 268, 810, 330, 14), ch=1.0)            # thumbhole / trigger opening
    parts = [mat(bevel(f, 0.4, 1), M['dark'])]
    pg = cprism('pg', cp([(800, 226), (860, 226), (868, 335), (830, 340), (818, 290)], 4), 15.0, 4.0)
    for sgn in (1, -1):
        for k in range(8): kgroove(pg, [(822 + 2 * k, 250 + 10 * k), (858, 250 + 10 * k)], sgn, 15.0, w=2.0, d=1.8)
    parts.append(mat(bevel(pg, 0.4, 1), M['red']))
    return join('Grip', parts)
TRG = [(745, 236), (760, 236), (774, 258), (770, 272), (758, 274), (756, 262), (748, 250)]
def build_mag():
    m = cprism('Mag', cp([(490, 290), (650, 290), (648, 405), (492, 405)], 6), 17.0, 4.0)
    for sgn in (1, -1):
        for y in (320, 350, 380): kgroove(m, [(505, y), (635, y)], sgn, 17.0, w=2.0, d=1.8)
    parts = [mat(bevel(m, 0.4, 1), M['dark'])]
    parts.append(mat(bevel(cprism('mb', cp([(486, 396), (654, 396), (654, 412), (486, 412)], 3), 19.0, 3.0), 0.3, 1), M['grey']))
    return join('Mag', parts)
def build_stock():
    s = cprism('Stock', cp([(870, 102), (1105, 102), (1105, 200), (1020, 200), (1020, 168), (870, 168)], 6), 18.0, 5.0)
    for sgn in (1, -1): pocket(s, rrect(900, 132, 1060, 152, 8), 18.0, depth=6.0, sides=(sgn,), ch=1.0)
    parts = [mat(bevel(s, 0.4, 1), M['red'])]
    lb = cprism('lb', cp([(1020, 160), (1100, 160), (1100, 245), (1040, 245), (1020, 215)], 6), 20.0, 6.0)
    parts.append(mat(bevel(lb, 0.4, 1), M['dark']))
    bp = cprism('bp', cp([(1100, 72), (1140, 72), (1142, 278), (1100, 278)], 6), 23.0, 6.0)
    parts.append(mat(bevel(bp, 0.5, 1), M['dark']))
    for sgn in (1, -1):
        for k in range(10): kgroove(parts[-1], [(1102, 90 + 18 * k), (1138, 90 + 18 * k)], sgn, 23.0, w=2.0, d=1.8)
    return join('Stock', parts)

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Core'], O['OpticLensCore'] = build_core(); log('core')
    O['Receiver'] = build_receiver(); O['Rod'] = build_rod(); O['Sight'] = build_sight()
    O['Rail'] = build_rail(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.3, 1), M['steel'])
    O['Decals'] = join('Decals', DEC)
    O['GlowCore'] = join('GlowCore', GLOW)
    O['GlowArcCore'] = join('GlowArcCore', ARC)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Lucifer', par, {'Trigger': P3(752, 240), 'Mag': P3(570, 290)})

run(build_all, 'lcf')
