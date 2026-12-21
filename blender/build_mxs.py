# MAX SECURITY ("MAXIMUM SECURITY - RIOT SUPPRESSION UNIT") - revolving-drum riot grenade launcher (Legendary Grade).
# Ref: Legendary Grade/Max Security Ref.jpg, top-left profile crop 260,25,1030,335 x2 (refs/leg/mxs_grid.png). Muzzle px 20, bore py 200,
# 0.66 mm/px (~1000 mm). Identity: ported round muzzle brake, silver angular upper with top rail + under rail, red/blue police lights,
# holo sight, huge egg-shaped six-chamber drum with blue bands + cyan chamber rings, silver rear block with blue dials, skeleton stock
# with tall butt, angled skeleton foregrip + bottom frame loop back to the pistol grip.
# FX: cyan chamber rings + blue light (Glow, GCOL cyan) alternating with the red police light (GlowAlt, GCOL2 red).
import os
from mathutils import Vector, Matrix
from math import atan2, pi, cos, sin
GID, ASSETS, GLB = 'mxs', 'assets_leg_mxs', 'mxs.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 200, 0.66
C0 = (-0.52, 0, -0.10)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 3.0, 0.0), C0), 'hero': (rel(1.4, 1.9, 0.6), C0),
         'q_front_hi': (rel(1.5, 1.3, 1.0), C0), 'q_rear_hi': (rel(-1.5, 1.3, 1.0), C0),
         'q_front_low': (rel(1.5, -1.5, -0.6), C0), 'q_rear_right': (rel(-1.5, -1.6, 0.5), C0),
         'front': (rel(2.8, 0.0, 0.0), C0), 'rear': (rel(-2.8, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 3.0), C0), 'under': (rel(0.0, 0.001, -3.0), C0)}
GROUPS = {'upper': ['Brake', 'Upper', 'Optic', 'Decals'], 'lower': ['Rear', 'Stock', 'Grip', 'Frame', 'Foregrip', 'Trigger'], 'attach': ['Drum']}

def materials():
    base_materials()
    shiny('mxs', body='#b8bec4', dark='#2e3238', trim='#1e3a8a', seed=9970, rough=0.26)
    M['silver'] = worn('mxs_silver', '#b4bac0', '#a6acb2', metal=0.9, rough=0.24, wear='#e4e8ec', wear_rough=0.12, edge=0.6, patch=0.2, scratch=0.35, dirt=0.25, seed=9971)
    M['dark'] = worn('mxs_dark', '#30353c', '#292d33', metal=0.7, rough=0.34, wear='#8e959c', wear_rough=0.2, edge=0.7, patch=0.25, scratch=0.4, dirt=0.3, seed=9972)
    M['gun'] = worn('mxs_gun', '#565d66', '#4d535b', metal=0.85, rough=0.3, wear='#b0b6bc', wear_rough=0.18, edge=0.7, patch=0.25, scratch=0.4, dirt=0.3, seed=9973)
    M['blue'] = worn('mxs_blue', '#1d3f9a', '#183484', metal=0.85, rough=0.22, wear='#6c8ce0', wear_rough=0.15, edge=0.5, patch=0.15, scratch=0.25, dirt=0.2, seed=9974)
    M['shellm'] = worn('mxs_sh', '#9aa0a6', '#8c9298', metal=0.95, rough=0.2, wear='#e0e4e8', wear_rough=0.1, edge=0.5, patch=0.15, scratch=0.3, dirt=0.2, seed=9975)
    M['wht'] = worn('mxs_wht', '#1c2026', None, metal=0.0, rough=0.5, wear='#40464c', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9976)
    M['glass'] = simple('GLASS', '#9ad8c8', rough=0.02, transmission=1.0)
    energy('cyan', '#30e8ff', 1.3)
    energy('redl', '#ff2a3a', 1.3)
    M['decal'] = M['wht']

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def rrect(x0, y0, x1, y1, r, n=4):
    c = [(x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)]
    return [(cx + r * cos(a0 + pi / 2 * i / n), cy + r * sin(a0 + pi / 2 * i / n)) for cx, cy, a0 in c for i in range(n + 1)]
def circ(cx, cy, r, n=16): return [(cx + r * cos(2 * pi * k / n), cy + r * sin(2 * pi * k / n)) for k in range(n)]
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
def rodp(name, p0, p1, r, m, n=10):
    a, b = P(*p0), P(*p1); L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
    t = lathe(name, [(0, 0), (0, r), (L, r), (L, 0)], n, (0, 0))
    t.rotation_euler = (0, -atan2(b[1] - a[1], b[0] - a[0]), 0); t.location = (a[0], 0, a[1])
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return mat(t, m)

GLOW, ALT, DEC = [], [], []

def build_brake():
    zc = 0.0
    b = plathe('Brake', [(X(20), 9.0), (X(20), 20.0), (X(26), 23.0), (X(108), 23.0), (X(112), 20.0), (X(112), 9.0)], 12, zc)
    for k in range(3):
        for a in range(4): cut(b, cyl('ph', (X(40 + 26 * k), zc), 4.6, -30.0, 30.0, 'Y', 10) if a == 0 else cyl('pv', (X(40 + 26 * k), 0.0), 4.6, -30.0, 30.0, 'Z', 10))
    parts = [mat(bevel(b, 0.4, 1), M['dark'])]
    parts.append(mat(bevel(plathe('col', [(X(110), 0), (X(110), 17.0), (X(116), 19.0), (X(175), 19.0), (X(180), 16.0), (X(180), 0)], 16, zc), 0.4, 1), M['silver']))
    for a, b2 in ((125, 130), (150, 155)): parts.append(mat(plathe('cr', [(X(a), 0), (X(a), 19.6), (X(b2), 19.6), (X(b2), 0)], 16, zc), M['dark']))
    return join('Brake', parts)

UP = [(165, 178), (205, 128), (1010, 120), (1010, 142), (948, 162), (948, 200), (760, 202), (600, 256), (240, 256), (165, 236)]
def build_upper():
    u = cprism('Upper', cp(UP, 8), 30.0, 8.0)
    for sgn in (1, -1):
        pocket(u, rrect(240, 148, 330, 166, 4), 30.0, depth=2.0, sides=(sgn,), ch=0.5)
        pocket(u, [(385, 135), (560, 135), (480, 240), (385, 240)], 30.0, depth=2.2, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(u, 0.5, 1), M['silver'])]
    rail = cprism('rail', cp([(385, 104), (1005, 104), (1005, 122), (385, 122)], 3), 12.0, 3.0)
    for k in range(30): cut(rail, gbox('rt', X(392 + 20.5 * k), X(392 + 20.5 * k) - 6.0, -14.0, 14.0, Z(108), Z(98)))
    parts.append(mat(bevel(rail, 0.3, 1), M['dark']))
    ur = cprism('ur', cp([(230, 252), (480, 252), (480, 300), (240, 300)], 4), 18.0, 4.0)
    for k in range(12): cut(ur, gbox('ut', X(240 + 20 * k), X(240 + 20 * k) - 7.0, -20.0, 20.0, Z(304), Z(290)))
    parts.append(mat(bevel(ur, 0.3, 1), M['dark']))
    parts.append(mat(cyl('rod', (0.0, Z(255)), 4.0, X(250), X(55), 'X', 10), M['gun']))
    for sgn in (1, -1):
        parts.append(kplate([(560, 135), (1005, 128), (945, 160), (945, 196), (770, 196), (600, 250), (500, 250)], sgn, 30.0, 2.6, M['gun'], ch=1, bev=0.3))
        for c in ((410, 150), (180, 185), (515, 225), (905, 182)): parts.append(kpin(c, sgn, 30.0, 4.0, M['dark'], h=1.8))
        GLOW.append(flat([(735, 152), (778, 152), (778, 160), (735, 160)], sgn, 32.6, 0.8, M['cyan']))
        ALT.append(flat([(620, 152), (665, 152), (665, 160), (620, 160)], sgn, 32.6, 0.8, M['redl']))
        DEC.append(mat(textw('MAXIMUM SECURITY', 80.0, 730, Z(134), sgn, lambda x, z: 32.6), M['wht']))
        DEC.append(mat(textw('RIOT SUPPRESSION UNIT', 66.0, 315, Z(193), sgn, lambda x, z: 30.0), M['wht']))
    return join('Upper', parts)
def build_optic():
    o = cprism('Optic', cp([(818, 40), (1000, 40), (1000, 104), (818, 104)], 6), 22.0, 5.0)
    cut(o, gbox('win', X(880), X(990), -18.0, 18.0, Z(98), Z(46)))
    parts = [mat(bevel(o, 0.4, 1), M['dark'])]
    hood = cprism('hood', cp([(870, 15), (958, 15), (958, 42), (870, 42)], 4), 18.0, 4.0)
    cut(hood, gbox('hw', X(876), X(952), -14.0, 14.0, Z(38), Z(19)))
    parts.append(mat(bevel(hood, 0.3, 1), M['dark']))
    for sgn in (1, -1): parts.append(kpin((835, 72), sgn, 22.0, 6.0, M['gun'], h=2.0))
    glass = mat(_flat_prism('HoloGlass', PP([(879, 22), (950, 22), (950, 95), (879, 95)]), 'X', -16.0, 16.0) if False else gbox('HoloGlass', X(914), X(912), -16.0, 16.0, Z(96), Z(22)), M['glass'])
    glass.name = 'HoloGlass'
    return join('Optic', parts), glass

# ---------------- six-chamber drum
DRX0, DRX1, DZ = 600, 945, 360
def build_drum():
    zc = Z(DZ); R = 105.0
    prof = [(X(600), 20.0), (X(602), 70.0), (X(615), 92.0), (X(650), 102.0), (X(760), R), (X(880), 100.0), (X(925), 88.0), (X(945), 60.0), (X(945), 20.0)]
    d = plathe('Drum', prof, 24, zc)
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6; cy_, cz_ = 64.0 * cos(a), zc + 64.0 * sin(a)
        cut(d, mat(cyl('ch', (cy_, cz_), 22.0, X(640), X(590), 'X', 16), M['dark']) if False else cyl('ch', (cy_, cz_), 22.0, X(640), X(590), 'X', 16))
    parts = [mat(bevel(d, 0.6, 1), M['gun'])]
    for k in range(6):
        a = 2 * pi * k / 6 + pi / 6; cy_, cz_ = 64.0 * cos(a), zc + 64.0 * sin(a)
        sh = lathe('gs', [(0, 0), (0, 26.0), (40, 29.0), (160, 29.0), (190, 21.0), (205, 9.0), (210, 0)], 14, (0, 0))   # grenade shells (bulging lobes)
        sh.location = (X(905), cy_ * 1.32, zc + (cz_ - zc) * 1.32)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); sh.select_set(True)
        bpy.context.view_layer.objects.active = sh; bpy.ops.object.transform_apply(location=True, rotation=True)
        parts.append(mat(sh, M['shellm']))
        rg = lathe('rg', [(0, 18.0), (0, 23.0), (3.0, 23.0), (3.0, 18.0)], 18, (0, 0)); rg.location = (X(604), cy_, cz_)
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); rg.select_set(True)
        bpy.context.view_layer.objects.active = rg; bpy.ops.object.transform_apply(location=True, rotation=True)
        GLOW.append(mat(rg, M['cyan']))
    for a, b in ((640, 662), (900, 935)): parts.append(mat(bevel(plathe('band', [(X(a), 0), (X(a), R + 4.0 if a > 700 else 104.0), (X(b), R + 4.0 if a > 700 else 104.0), (X(b), 0)], 24, zc), 0.6, 1), M['blue']))
    parts.append(mat(bevel(plathe('hub', [(X(585), 0), (X(585), 18.0), (X(600), 22.0), (X(960), 22.0), (X(960), 0)], 16, zc), 0.4, 1), M['dark']))
    for sgn in (1, -1):
        for x0 in (): GLOW.append(mat(_flat_prism('cl', PP([(x0, 260), (x0 + 6, 260), (x0 + 6, 470), (x0, 470)]), 'Y', *yy(sgn, 106.0, 107.0)), M['cyan']))
        DEC.append(mat(textw('MAX-SEC', 70.0, 805, Z(345), sgn, lambda x, z: R + 1.5), M['wht']))
    return join('Drum', parts)

# ---------------- rear block, stock, grip, skeleton frame, foregrip
REAR = [(945, 188), (1010, 178), (1100, 186), (1340, 212), (1345, 300), (1250, 332), (1000, 312), (945, 300)]
def build_rear():
    r = cprism('Rear', cp(REAR, 10), 28.0, 7.0)
    parts = [mat(bevel(r, 0.5, 1), M['silver'])]
    for sgn in (1, -1):
        for (cx, cy), rr in (((1075, 205), 28), ((1140, 240), 38)):
            parts.append(kpin((cx, cy), sgn, 28.0, rr * MMPX, M['blue'], h=3.0))
            parts.append(kpin((cx, cy), sgn, 31.0, rr * MMPX * 0.55, M['dark'], h=2.0))
        parts.append(kplate(rrect(1240, 248, 1335, 290, 5), sgn, 28.0, 2.0, M['dark'], ch=0.8, bev=0.2))
        GLOW.append(flat([(1255, 270), (1320, 270), (1320, 280), (1255, 280)], sgn, 30.0, 0.6, M['cyan']))
        DEC.append(mat(textw('MAX-SEC', 26.0, 1060, Z(288), sgn, lambda x, z: 28.0), M['wht']))
        parts.append(kpin((1020, 245), sgn, 28.0, 4.0, M['dark'], h=1.6))
    hk = cprism('hk', cp([(1170, 210), (1230, 196), (1246, 210), (1200, 232)], 2), 8.0, 2.0)
    parts.append(mat(bevel(hk, 0.3, 1), M['dark']))
    return join('Rear', parts)
def build_stock():
    s = cprism('Stock', cp([(1335, 216), (1500, 216), (1515, 230), (1515, 500), (1470, 508), (1440, 440), (1430, 470), (1350, 330), (1335, 300)], 8), 18.0, 5.0)
    through(s, [(1360, 262), (1465, 262), (1465, 430), (1440, 400)], ch=1.0)
    parts = [mat(bevel(s, 0.4, 1), M['dark'])]
    for sgn in (1, -1): parts.append(kplate(rrect(1468, 250, 1512, 490, 6), sgn, 18.0, 2.4, M['gun'], ch=1, bev=0.3))
    return join('Stock', parts)
def build_grip():
    g = cprism('Grip', cp([(1030, 320), (1110, 330), (1160, 470), (1150, 560), (1110, 560), (1080, 460), (1040, 400)], 6), 15.0, 4.0)
    parts = [mat(bevel(g, 0.4, 1), M['dark'])]
    gd = cprism('gd', cp([(955, 320), (1040, 320), (1045, 410), (970, 412), (955, 390)], 3), 7.0, 2.0)
    through(gd, rrect(970, 340, 1030, 398, 14), ch=0.8)
    parts.append(mat(bevel(gd, 0.3, 1), M['gun']))
    for sgn in (1, -1):
        for k in range(6): kgroove(parts[0], [(1075 + 8 * k, 400 + 25 * k), (1125 + 6 * k, 395 + 25 * k)], sgn, 15.0, w=2.0, d=1.8)
    return join('Grip', parts)
TRG = [(990, 345), (1002, 345), (1012, 368), (1008, 388), (998, 392), (996, 380), (1000, 366)]
def build_frame():
    f = cprism('Frame', cp([(470, 520), (920, 520), (1100, 545), (1150, 560), (1150, 590), (900, 600), (520, 600), (470, 570)], 8), 16.0, 4.5)
    parts = [mat(bevel(f, 0.4, 1), M['dark'])]
    for sgn in (1, -1):
        parts.append(kplate(rrect(620, 525, 900, 560, 8), sgn, 16.0, 2.4, M['gun'], ch=1, bev=0.3))
        for c in ((520, 560), (910, 560), (1110, 565)): parts.append(kpin(c, sgn, 16.0, 7.0, M['silver'], h=2.0))
    for p0, p1 in (((1120, 340), (1240, 520)), ((1250, 330), (1380, 470))): parts.append(rodp('st', p0, p1, 6.0, M['dark']))
    return join('Frame', parts)
def build_foregrip():
    parts = [rodp('fg', (400, 320), (490, 590), 13.0, M['dark'], 12)]
    for k in range(5):
        t0 = 0.25 + 0.12 * k; p = (400 + 90 * t0, 320 + 270 * t0); q = (400 + 90 * (t0 + 0.06), 320 + 270 * (t0 + 0.06))
        parts.append(rodp('fk', p, q, 14.2, M['gun'], 12))
    cl = cprism('fc', cp([(380, 296), (450, 296), (450, 340), (395, 345)], 3), 14.0, 3.0)
    parts.append(mat(bevel(cl, 0.3, 1), M['gun']))
    cw = cprism('cw', cp([(545, 320), (600, 320), (600, 440), (560, 430), (548, 380)], 3), 9.0, 2.0)
    parts.append(mat(bevel(cw, 0.3, 1), M['dark']))
    return join('Foregrip', parts)

def build_all():
    materials()
    O = {}
    O['Brake'] = build_brake(); O['Upper'] = build_upper(); O['Optic'], O['HoloGlass'] = build_optic(); O['Drum'] = build_drum(); log('drum')
    O['Rear'] = build_rear(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Frame'] = build_frame(); O['Foregrip'] = build_foregrip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.3, 1), M['silver'])
    O['Decals'] = join('Decals', DEC)
    O['GlowRings'] = join('GlowRings', GLOW)
    O['GlowAltPolice'] = join('GlowAltPolice', ALT)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Upper' for n in O if n != 'Upper'}
    return finish(O, 'MaxSecurity', par, {'Trigger': P3(996, 345), 'Drum': P3(770, DZ)})

for _f in ('rdrum_kit.py', 'rd_mxs.py'): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), _f), encoding='utf8').read())
run(build_all, 'mxs')
