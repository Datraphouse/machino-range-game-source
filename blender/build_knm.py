# KNIGHTMARE ("THUNDERHAWK") - rocket launcher (Legendary Grade). Ref: Legendary Grade/Knightmare ref.jpg, left profile crop 50,75,910,420 x2
# (refs/leg/knm_grid.png), front/back views knmfr/knmbk (~2.1x / 1.8x the side scale). Muzzle px 20 (front of the cage), tube axis y 250,
# 1670 px -> ~1100 mm (0.66 mm/px). Half-widths: cage frame 16, receiver shell 49, skid 45, front tube r 33, rear tube r 53, bell r 78 (octagon),
# optic block 25 (+ side holo screen out to 67), lower 30, grip 13, stock bar 20, foregrip r 14.
# Identity: blue-grey cage frame with a carry handle + gold stripes, open front tube with ring, receiver shell with a long window onto a
# blue/gold striped core with cyan rings, vertical vent grille, cyan top light, optic block + side holo screen, rear mechanism block,
# olive neck + long grey rear tube with panels + decal strip, red brackets, octagonal exhaust bell with a turbine fan, U-guard, folding
# angled foregrip on a claw hinge, lower housing, pistol grip, skeleton stock bar + strut with THUNDERHAWK lettering.
# FX: cyan core rings / lights (Glow, pulse + surge), holo screen (Glow2), exhaust fan glow on fire (GlowArc).
import os
from mathutils import Vector, Matrix
from math import atan2, pi, cos, sin
GID, ASSETS, GLB = 'knm', 'assets_leg_knm', 'knm.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 250, 0.66
C0 = (-0.55, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 3.2, 0.0), C0), 'hero': (rel(1.5, 2.0, 0.6), C0),
         'q_front_hi': (rel(1.5, 1.3, 1.1), C0), 'q_rear_hi': (rel(-1.5, 1.3, 1.1), C0),
         'q_front_low': (rel(1.5, -1.5, -0.6), C0), 'q_rear_right': (rel(-1.5, -1.6, 0.5), C0),
         'front': (rel(3.0, 0.0, 0.0), C0), 'rear': (rel(-3.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 3.0), C0), 'under': (rel(0.0, 0.001, -3.0), C0)}
GROUPS = {'upper': ['Frame', 'Hull', 'Core', 'Skid', 'Optic', 'Mech', 'Decals'], 'lower': ['Lower', 'Guard', 'Grip', 'Stock', 'Foregrip', 'Trigger', 'Spine'],
          'attach': ['Tube', 'Bell']}

def materials():
    base_materials()
    shiny('knm', body='#4a5666', dark='#2b2e33', trim='#9aa0a6', seed=9800, rough=0.32)
    M['body'] = worn('knm_body', '#4b5767', '#434e5d', metal=0.7, rough=0.34, wear='#a8b0b8', wear_rough=0.2, edge=0.8, patch=0.3, scratch=0.45, dirt=0.4, seed=9801)
    M['steel'] = worn('knm_steel', '#7d8389', '#71777d', metal=0.9, rough=0.3, wear='#c6cacd', wear_rough=0.15, edge=0.7, patch=0.3, scratch=0.5, dirt=0.4, seed=9802)
    M['olive'] = worn('knm_olive', '#3e3f39', '#36372f', metal=0.6, rough=0.42, wear='#8a8c84', wear_rough=0.3, edge=0.7, patch=0.35, scratch=0.4, dirt=0.5, seed=9803)
    M['grey'] = worn('knm_grey', '#6c7277', '#62686d', metal=0.6, rough=0.38, wear='#b4b9bd', wear_rough=0.25, edge=0.7, patch=0.35, scratch=0.5, dirt=0.5, seed=9804)
    M['core'] = worn('knm_core', '#33435a', '#2d3b50', metal=0.6, rough=0.3, wear='#8094ad', wear_rough=0.2, edge=0.5, patch=0.2, scratch=0.3, dirt=0.3, seed=9805)
    M['gold'] = worn('knm_gold', '#a8894f', '#9a7c45', metal=0.6, rough=0.36, wear='#d8c08a', wear_rough=0.25, edge=0.6, patch=0.2, scratch=0.3, dirt=0.3, seed=9806)
    M['red'] = worn('knm_red', '#7a1d1d', '#6a1818', metal=0.5, rough=0.4, wear='#b85a50', wear_rough=0.3, edge=0.7, patch=0.2, scratch=0.3, dirt=0.4, seed=9807)
    M['screen'] = worn('knm_scr', '#0e2a3a', None, metal=0.2, rough=0.1, wear='#2a5a70', wear_metal=0.0, edge=0.3, scratch=0.05, dirt=0.0, seed=9808)
    M['wht'] = simple('knm_wht', '#c9ced3', metal=0.1, rough=0.45)
    M['ylw'] = simple('knm_ylw', '#b8902e', metal=0.1, rough=0.45)
    energy('cyan', '#40e8ff', 1.4)
    energy('holo', '#7fd8ff', 0.9)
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
def rodp(name, p0, p1, prof, seg, m):
    """lathe along the px segment p0->p1 (profile = [(t 0..1, r mm)]) - angled foregrip, struts"""
    a, b = Vector((*P(*p0),)), Vector((*P(*p1),)); L = (b - a).length
    t = lathe(name, [(L * u, r) for u, r in prof], seg, (0, 0))
    ang = atan2(b[1] - a[1], b[0] - a[0])
    t.rotation_euler = (0, -ang, 0); t.location = (a[0], 0, a[1])
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return mat(t, m)

GLOW, GLOW2, ARC, DEC = [], [], [], []

# ---------------- cage frame: carry handle, front post, rear post (U shape, open underneath -> see-through window)
FRAME = [(15, 75), (32, 60), (828, 13), (868, 28), (875, 165), (815, 165), (815, 62), (102, 104), (102, 165), (15, 165)]
def build_frame():
    f = cprism('Frame', cp(FRAME, 4), 16.0, 4.0)
    parts = [mat(bevel(f, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(150, 74), (210, 70), (210, 84), (150, 88)], sgn, 16.0, 0.8, M['gold'], ch=0.5, bev=0.15))
        parts.append(kplate([(240, 70), (420, 59), (420, 73), (240, 84)], sgn, 16.0, 0.8, M['gold'], ch=0.5, bev=0.15))
        kgroove(parts[0], [(110, 80), (800, 36)], sgn, 16.0, w=1.4, d=1.0)
        for c in ((45, 95), (850, 90), (845, 140), (60, 140)): parts.append(kpin(c, sgn, 16.0, 6.0 if c[0] > 800 else 4.5, M['steel'], h=2.0))
    return join('Frame', parts)

# ---------------- receiver hull around the core: top deck, shell with a long window, vent grille, lower skid
HU_ST = [(X(140), Z(195), Z(305), 34, 10, 10), (X(150), Z(190), Z(308), 38, 12, 12), (X(250), Z(185), Z(312), 49, 14, 14), (X(880), Z(185), Z(312), 49, 14, 14)]
HUW = mkwall(HU_ST, 0.9, 0.55)
def build_hull():
    h = oloft('Hull', HU_ST, crown=0.9, sh=0.55)
    cut(h, cyl('bore', (0, 0), 36.0, X(260), X(130), 'X', 24))
    for sgn in (1, -1): pocket(h, rrect(272, 214, 566, 290, 22), 49, depth=22.0, sides=(sgn,), ch=2.0)   # long window onto the core
    parts = [mat(bevel(h, 0.5, 1), M['grey'])]
    deck = cprism('deck', cp([(40, 172), (150, 156), (880, 156), (880, 192), (150, 200), (40, 206)], 3), 34.0, 7.0)
    parts.append(mat(bevel(deck, 0.4, 1), M['body']))
    for sgn in (1, -1):
        g = kpw(rrect(208, 222, 246, 296, 10), sgn, HUW, 2.2, M['an'], ch=1, bev=0.3)                       # vertical vent grille
        for y in range(232, 290, 7): kgroove(g, [(215, y), (239, y)], sgn, HUW(*P(227, y)) + 1.6, w=2.6, d=1.6)
        parts.append(g)
        parts.append(kpw([(270, 196), (560, 196), (560, 205), (270, 205)], sgn, HUW, 1.2, M['an'], ch=0.5, bev=0.2))
        for c in ((300, 300), (520, 300), (640, 210), (760, 300)): parts.append(kpinw(c, sgn, HUW, 2.2, M['an'], h=1.0))
    skid = cprism('skid', cp([(30, 308), (520, 308), (520, 330), (400, 343), (75, 352), (40, 322)], 3), 28.0, 6.0)
    parts.append(mat(bevel(skid, 0.4, 1), M['body']))
    # front tube mouth ring (open bore) + top cyan light block
    parts.append(mat(bevel(plathe('mouth', [(X(150), 33.0), (X(150), 40.0), (X(156), 42.0), (X(196), 42.0), (X(200), 38.0), (X(200), 33.0)], 32, 0.0), 0.4, 1), M['an']))
    lb = cprism('lb', cp([(400, 135), (580, 135), (580, 160), (400, 160)], 3), 24.0, 4.0)
    parts.append(mat(bevel(lb, 0.3, 1), M['an']))
    for sgn in (1, -1): GLOW.append(flat([(452, 140), (494, 140), (494, 152), (452, 152)], sgn, 24.0, 0.6, M['cyan']))
    for sgn in (1, -1): GLOW.append(flat([(505, 293), (650, 293), (650, 297), (505, 297)], sgn, 49.0, 0.5, M['cyan']))
    return join('Hull', parts)
def build_core():
    zc = 0.0
    c = plathe('Core', [(X(130), 30.0), (X(880), 30.0), (X(880), 0), (X(130), 0)], 32, zc)
    parts = [mat(c, M['core'])]
    for a, b in ((290, 330), (420, 440), (600, 612)): parts.append(mat(plathe('gs', [(X(a), 0), (X(a), 30.6), (X(b), 30.6), (X(b), 0)], 32, zc), M['gold']))
    for a, b in ((330, 345), (470, 478), (560, 566), (720, 726)): parts.append(mat(plathe('cr', [(X(a), 0), (X(a), 31.8), (X(a) - 2, 33.0), (X(b) + 2, 33.0), (X(b), 31.8), (X(b), 0)], 32, zc), M['an']))
    for a, b in ((540, 548), (598, 604), (705, 712)): GLOW.append(mat(plathe('gr', [(X(a), 0), (X(a), 31.2), (X(b), 31.2), (X(b), 0)], 32, zc), M['cyan']))
    return join('Core', parts)

# ---------------- optic block + side holo screen, rear mechanism block
def build_optic():
    o = cprism('Optic', cp([(670, 105), (800, 105), (800, 225), (670, 225)], 4), 25.0, 5.0)
    parts = [mat(bevel(o, 0.4, 1), M['an'])]
    for sgn in (1, -1): parts.append(kplate(rrect(690, 125, 790, 200, 6), sgn, 25.0, 1.6, M['grey'], ch=1, bev=0.3))
    scr = cprism('scr', cp([(676, 112), (800, 112), (800, 205), (676, 205)], 6), 3.0, 1.2, yc=63.0)    # left-side holo screen
    parts.append(mat(bevel(scr, 0.3, 1), M['an']))
    parts.append(mat(bevel(gbox('arm', X(760), X(720), 25.0, 62.0, Z(200), Z(180)), 0.4, 1), M['an']))
    parts.append(mat(_flat_prism('sp', chamfer_poly(PP([(684, 120), (792, 120), (792, 197), (684, 197)]), 4), 'Y', 66.0, 66.2), M['screen']))
    g2 = [mat(_flat_prism('ui', PP(q), 'Y', 66.2, 66.45), M['holo']) for q in
          (bar((700, 160), (776, 160), 1.6), bar((738, 132), (738, 188), 1.6), bar((690, 128), (720, 128), 2.4), bar((752, 190), (786, 190), 2.4))]
    ring = mat(plathe('rg', [(-0.1, 9.0), (-0.1, 11.0), (0.15, 11.0), (0.15, 9.0)], 24, 0.0), M['holo'])
    ring.rotation_euler = (0, 0, pi / 2); ring.location = (X(738), 66.3, Z(160)); bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); ring.select_set(True); bpy.context.view_layer.objects.active = ring
    bpy.ops.object.transform_apply(location=True, rotation=True)
    GLOW2.extend(g2 + [ring])
    return join('Optic', parts)
def build_mech():
    m = cprism('Mech', cp([(790, 70), (960, 70), (1040, 138), (1040, 165), (790, 165)], 4), 30.0, 6.0)
    parts = [mat(bevel(m, 0.4, 1), M['an'])]
    lo = cprism('ml', cp([(800, 165), (1040, 165), (1040, 330), (800, 330)], 4), 40.0, 8.0)
    parts.append(mat(bevel(lo, 0.4, 1), M['grey']))
    for sgn in (1, -1):
        parts.append(kplate(rrect(820, 180, 900, 320, 6), sgn, 34.0, 2.0, M['an'], ch=1, bev=0.3))
        for y in (200, 230, 260, 290): parts.append(mat(cyl('rod', (sgn * 37.0, Z(y)), 2.6, X(1040), X(900), 'X', 10), M['steel']))
        parts.append(kpin((860, 92), sgn, 30.0, 9.0, M['steel'], h=3.0))
        parts.append(kpin((990, 120), sgn, 30.0, 4.0, M['steel'], h=1.6))
        parts.append(kpin((1000, 260), sgn, 34.0, 6.0, M['an'], h=2.0))
        parts.append(mat(bevel(plathe('knob', [(0, 0), (0, 7.0), (6, 7.0), (6, 0)], 16, Z(240), sgn * 34.0), 0.5, 1), M['an']) if False else kpin((880, 335), sgn, 34.0, 5.0, M['steel'], h=2.0))
    return join('Mech', parts)

# ---------------- olive neck + grey rear tube + octagonal exhaust bell with turbine fan, red brackets
def build_tube():
    zc = Z(255)
    t = plathe('Tube', [(X(1030), 0), (X(1030), 42.0), (X(1100), 44.0), (X(1160), 46.0), (X(1165), 0)], 24, zc)
    parts = [mat(bevel(t, 0.4, 1), M['olive'])]
    rt = plathe('rt', [(X(1162), 0), (X(1162), 50.0), (X(1168), 53.0), (X(1598), 53.0), (X(1602), 50.0), (X(1602), 0)], 8, zc)   # octagonal rear tube
    parts.append(mat(bevel(rt, 0.6, 1), M['grey']))
    for a, b in ((1290, 1296), (1440, 1450), (1560, 1566)): parts.append(mat(plathe('band', [(X(a), 0), (X(a), 54.2), (X(b), 54.2), (X(b), 0)], 8, zc), M['an']))
    for a, b in ((1060, 1070), (1110, 1118)): parts.append(mat(plathe('nb', [(X(a), 0), (X(a), 46.5), (X(b), 46.5), (X(b), 0)], 24, zc), M['an']))
    for sgn in (1, -1):
        parts.append(kplate(rrect(1180, 190, 1430, 230, 5), sgn, 48.0, 1.6, M['steel'], ch=1, bev=0.3))
        for y in (200, 214): kgroove(parts[-1], [(1195, y), (1290, y)], sgn, 49.6, w=1.4, d=0.8)
        parts.append(kplate(rrect(1180, 280, 1440, 312, 5), sgn, 48.0, 1.2, M['an'], ch=1, bev=0.2))
        DEC.append(mat(_flat_prism('ys', PP([(1290, 290), (1420, 290), (1420, 298), (1290, 298)]), 'Y', *yy(sgn, 49.25, 49.4)), M['ylw']))
        parts.append(kplate([(1500, 190), (1590, 175), (1590, 230), (1500, 230)], sgn, 48.0, 1.0, M['gold'], ch=0.5, bev=0.15))
    return join('Tube', parts)
def build_bell():
    zc = Z(247)
    b = plathe('Bell', [(X(1598), 40.0), (X(1598), 66.0), (X(1606), 76.0), (X(1615), 79.0), (X(1680), 79.0), (X(1690), 72.0), (X(1690), 62.0), (X(1640), 60.0), (X(1640), 40.0)], 8, zc)
    parts = [mat(bevel(b, 0.6, 1), M['an'])]
    hub = plathe('hub', [(X(1680), 0), (X(1680), 18.0), (X(1650), 22.0), (X(1640), 22.0), (X(1640), 0)], 16, zc)
    parts.append(mat(hub, M['steel']))
    for k in range(18):                                                                 # turbine fan blades
        a = 2 * pi * k / 18
        bl = gbox('bl', X(1662), X(1656), -3.0, 3.0, 20.0, 58.0)
        bl.rotation_euler = (a, 0, 0); bl.location.z = zc
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); bl.select_set(True)
        bpy.context.view_layer.objects.active = bl; bpy.ops.object.transform_apply(location=True, rotation=True)
        parts.append(mat(bl, M['steel']))
    for sgn in (1, -1):                                                                 # red brackets top + bottom
        for zz in (157, 336):
            parts.append(mat(bevel(gbox('rb', X(1604), X(1550), *yy(sgn, 30.0, 36.0), Z(zz + 4), Z(zz - 4)), 0.4, 1), M['red']))
        parts.append(mat(bevel(gbox('rv', X(1556), X(1548), *yy(sgn, 30.0, 36.0), Z(336), Z(157)), 0.4, 1), M['red']))
    ARC.append(mat(plathe('fx', [(X(1648), 0), (X(1648), 60.0), (X(1646), 60.0), (X(1646), 0)], 16, zc), M['cyan']))
    return join('Bell', parts)

# ---------------- lower: U-guard, folding foregrip, lower housing, pistol grip, stock bar + strut
def build_guard():
    g = cprism('Guard', cp([(195, 350), (392, 350), (392, 472), (210, 472), (195, 455)], 4), 20.0, 4.0)
    through(g, rrect(238, 364, 388, 406, 8), ch=1.0)
    parts = [mat(bevel(g, 0.4, 1), M['body'])]
    for sgn in (1, -1): parts.append(flat([(220, 440), (236, 440), (236, 452), (220, 452)], sgn, 20.0, 0.6, M['red']))
    return join('Guard', parts)
def build_foregrip():
    parts = [rodp('fg', (402, 478), (218, 648), [(0, 0), (0, 10.0), (0.06, 12.0), (0.18, 12.0), (0.2, 14.0), (0.94, 14.0), (0.98, 12.0), (1.0, 8.0), (1.0, 0)], 16, M['an'])]
    for u in range(4):
        a = 0.3 + 0.12 * u; p = (402 + (218 - 402) * a, 478 + (648 - 478) * a); q = (402 + (218 - 402) * (a + 0.06), 478 + (648 - 478) * (a + 0.06))
        parts.append(rodp('kn', p, q, [(0, 0), (0, 14.6), (1, 14.6), (1, 0)], 16, M['rub']))
    claw = cprism('claw', cp([(378, 440), (440, 440), (462, 470), (468, 520), (450, 530), (440, 500), (420, 500), (395, 505), (375, 480)], 3), 14.0, 3.0)
    parts.append(mat(bevel(claw, 0.4, 1), M['an']))
    for sgn in (1, -1): parts.append(kpin((405, 478), sgn, 14.0, 9.0, M['steel'], h=2.4))
    return join('Foregrip', parts)
LOWER = [(392, 330), (700, 330), (700, 410), (690, 420), (690, 500), (680, 562), (530, 566), (440, 505), (430, 430), (392, 420)]
def build_lower():
    l = cprism('Lower', PP(LOWER), 30.0, 6.0)
    parts = [mat(bevel(l, 0.4, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(505, 410), (670, 410), (670, 545), (540, 548), (505, 500)], sgn, 30.0, 1.6, M['an'], ch=1, bev=0.3))
        DEC.append(mat(_flat_prism('wl', PP([(520, 424), (570, 424), (570, 430), (520, 430)]), 'Y', *yy(sgn, 31.6, 31.75)), M['wht']))
        parts.append(kpin((620, 350), sgn, 30.0, 4.0, M['steel'], h=1.4))
    return join('Lower', parts)
GRIPP = [(720, 340), (805, 340), (805, 420), (840, 470), (882, 598), (862, 626), (800, 626), (790, 562), (768, 502), (735, 470)]
def build_grip():
    g = cprism('Grip', cp(GRIPP, 3), 13.0, 4.0)
    parts = [mat(bevel(g, 0.4, 1), M['body'])]
    for sgn in (1, -1): parts.append(kplate([(800, 470), (832, 470), (862, 590), (820, 600)], sgn, 13.0, 1.4, M['rub'], ch=1, bev=0.3))
    return join('Grip', parts)
def build_stock():
    s = cprism('Stock', cp([(840, 358), (1200, 358), (1255, 376), (1266, 420), (1232, 426), (1200, 406), (840, 406)], 3), 20.0, 5.0)
    st = cprism('strut', cp([(1214, 398), (1252, 418), (1010, 592), (940, 597), (900, 582)], 3), 16.0, 4.0)
    br = cprism('brace', cp([(1040, 404), (1080, 404), (1090, 470), (1065, 480)], 2), 12.0, 3.0)
    parts = [mat(bevel(s, 0.4, 1), M['body']), mat(bevel(st, 0.4, 1), M['an']), mat(bevel(br, 0.3, 1), M['an'])]
    for sgn in (1, -1):
        parts.append(kpin((1190, 410), sgn, 20.0, 4.0, M['steel'], h=1.6))
        parts.append(kpin((950, 585), sgn, 16.0, 4.0, M['steel'], h=1.6))
        DEC.append(mat(textw('THUNDERHAWK', 100.0, 1080, Z(385), sgn, lambda x, z: 20.0), M['wht']))
    return join('Stock', parts)
def build_spine():
    sp = cprism('Spine', cp([(380, 300), (1050, 300), (1050, 340), (1000, 368), (700, 368), (690, 345), (380, 345)], 3), 26.0, 6.0)
    parts = [mat(bevel(sp, 0.4, 1), M['an'])]
    rl = cprism('rail', cp([(170, 150), (640, 150), (640, 160), (170, 160)], 2), 11.0, 3.0)   # top picatinny-style rail on the deck
    for k in range(24): cut(rl, gbox('tn', X(180 + 19 * k), X(180 + 19 * k) - 5.0, -14.0, 14.0, Z(152), Z(140)))
    parts.append(mat(bevel(rl, 0.3, 1), M['steel']))
    for k in range(6):
        x0 = 900 + 22 * k; parts.append(mat(bevel(gbox('fin', X(x0), X(x0) - 6.0, -22.0, 22.0, Z(70), Z(55)), 0.4, 1), M['an']))
    zt = Z(255) + 53.0
    for k, (a, b, h) in enumerate(((1180, 1280, 3.0), (1300, 1420, 5.0), (1460, 1540, 2.0))):   # stepped top plates on the rear tube
        parts.append(mat(bevel(gbox('tp', X(a), X(b), -14.0 + 2 * k, 14.0 - 2 * k, zt - 4, zt + h), 0.5, 1), M['an']))
    for x in (1200, 1260, 1320, 1400): parts.append(mat(cyl('tb', (X(x), 0.0), 4.0, zt + 5.0, zt + 9.0, 'Z', 10), M['steel']))
    for x, h in ((300, 4.0), (360, 7.0), (590, 3.0), (630, 9.0)): parts.append(mat(bevel(gbox('db', X(x), X(x) - 22.0, -18.0, 18.0, Z(150) - 1, Z(150) + h), 0.6, 1), M['an']))
    for x in (870, 930, 1000): parts.append(mat(cyl('mb', (X(x), 12.0), 5.0, Z(70) - 1, Z(70) + 4.0 + (x % 7), 'Z', 10), M['steel']))
    return join('Spine', parts)
TRG = [(696, 440), (710, 440), (722, 462), (720, 486), (708, 496), (704, 488), (710, 472), (704, 455)]

def build_all():
    materials()
    O = {}
    O['Frame'] = build_frame(); O['Hull'] = build_hull(); O['Core'] = build_core(); O['Optic'] = build_optic(); O['Mech'] = build_mech(); log('upper')
    O['Tube'] = build_tube(); O['Bell'] = build_bell(); log('tube')
    O['Guard'] = build_guard(); O['Foregrip'] = build_foregrip(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Spine'] = build_spine()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.3, 1), M['steel'])
    O['Decals'] = join('Decals', DEC)
    O['GlowCore'] = join('GlowCore', GLOW)
    O['Glow2Screen'] = join('Glow2Screen', GLOW2)
    O['GlowArcFan'] = join('GlowArcFan', ARC)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Hull' for n in O if n != 'Hull'}
    return finish(O, 'Knightmare', par, {'Trigger': P3(708, 450)})

run(build_all, 'knm')
