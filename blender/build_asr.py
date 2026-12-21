# A.S.R (Auto-aim Sniper Ray) - oil-slick purple & gold sniper: chevron-cut gold suppressor with glowing cyan core, railed handguard with
# copper rail panel, ornate scope + holo shield, glass storm-battery with copper fins, copper lines, carbon skeleton stock (Legendary Grade).
# Ref: Legendary Grade/A.S.R (Auto Aim Sniper Ray.jpg (single 3/4 image), crop 25,190,1345,600 shear 0.085 scale 0.85. Muzzle px 5, bore py 205, 1.15 mm/px.
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'asr', 'assets_leg_asr', 'asr.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 205, 1.15
C0 = (-0.64, 0, -0.02)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.8, 0.0), C0), 'hero': (rel(1.5, 1.9, 0.6), C0),
         'q_front_hi': (rel(1.5, 1.3, 1.0), C0), 'q_rear_hi': (rel(-1.5, 1.3, 1.0), C0),
         'q_front_low': (rel(1.5, -1.4, -0.55), C0), 'q_rear_right': (rel(-1.5, -1.5, 0.5), C0),
         'front': (rel(2.8, 0.0, 0.0), C0), 'rear': (rel(-2.8, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.8), C0), 'under': (rel(0.0, 0.001, -2.8), C0)}
GROUPS = {'upper': ['Suppressor', 'Scope', 'Battery', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Stock', 'Mag'], 'attach': ['Handguard', 'Lines']}

def materials():
    base_materials()
    shiny('asr', body='#2e2a6a', dark='#1c1a3a', trim='#c8a050', seed=9840, rough=0.25)
    M['slick'] = worn('asr_slick', '#2c2870', '#5a3a6a', metal=0.95, rough=0.22, wear='#b08a50', wear_rough=0.15, edge=0.5, patch=0.6, scratch=0.3, dirt=0.2, seed=9841)
    M['gold'] = worn('asr_gold', '#b89850', '#a88a48', metal=1.0, rough=0.24, wear='#f0d898', wear_rough=0.12, edge=0.6, patch=0.25, scratch=0.35, dirt=0.3, seed=9842)
    M['copper'] = worn('asr_copper', '#b06a3e', '#a05e36', metal=1.0, rough=0.24, wear='#f0b080', wear_rough=0.12, edge=0.5, patch=0.2, scratch=0.3, dirt=0.25, seed=9843)
    M['dark'] = worn('asr_dark', '#202226', '#1a1c20', metal=0.85, rough=0.32, wear='#6a6c70', wear_rough=0.2, edge=0.6, patch=0.3, scratch=0.4, dirt=0.35, seed=9844)
    M['carbon'] = worn('asr_carbon', '#26272a', '#303134', metal=0.4, rough=0.3, wear='#6a6c70', wear_rough=0.3, edge=0.4, patch=0.4, scratch=0.2, dirt=0.2, seed=9845)
    M['glass'] = worn('asr_glass', '#a8c8e0', '#98b8d0', metal=0.2, rough=0.08, wear='#e0f0ff', wear_rough=0.08, edge=0.3, scratch=0.1, dirt=0.1, seed=9846)
    M['wht'] = worn('asr_wht', '#e8dcb8', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9847)
    energy('cyan', '#40c8ff', 1.7)
    energy('red', '#ff3030', 1.3)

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
def pipe(pts_px, y, r=3.0, m='copper'): return mat(tube_path('pp', [Vector((P(*p)[0], y, P(*p)[1])) for p in pts_px], r, M[m], 6), M[m])

GLOW, GLOW2, DEC = [], [], []

def build_suppressor():
    s = cprism('Suppressor', cp([(8, 162), (375, 160), (380, 175), (380, 245), (370, 256), (8, 256)], 10), 50.0, 17.0)
    cut(s, cyl('bore', (X(100), Z(208)), 12.0, X(390), X(0), 'X', 16))
    for k in range(5):                                                      # chevron windows
        x0 = 45 + 58 * k
        through(s, [(x0, 180), (x0 + 40, 180), (x0 + 22, 205), (x0 + 40, 230), (x0, 230), (x0 + 18, 205)], ch=1.2)
    parts = [mat(bevel(s, 0.5, 1), M['gold'])]
    GLOW.append(mat(plathe('core', [(X(30), 0), (X(30), 26.0), (X(330), 26.0), (X(330), 0)], 12, Z(208)), M['cyan']))
    parts.append(mat(plathe('cap', [(X(0), 14.0), (X(0), 40.0), (X(25), 44.0), (X(25), 14.0)], 12, Z(208)), M['dark']))
    for sgn in (1, -1): parts.append(flat([(320, 175), (350, 172), (355, 200), (322, 202)], sgn, 50.0, 1.2, M['gold']))
    return join('Suppressor', parts)
def build_handguard():
    parts = [mat(plathe('brl', [(X(370), 0), (X(370), 14.0), (X(480), 14.0), (X(480), 0)], 12, Z(208)), M['dark'])]
    parts.append(mat(plathe('rod', [(X(388), 0), (X(388), 7.0), (X(470), 7.0), (X(470), 0)], 10, Z(232)), M['dark']))
    for xs in (395, 430): parts.append(mat(plathe('cl', [(X(xs), 0), (X(xs), 19.0), (X(xs + 12), 19.0), (X(xs + 12), 0)], 12, Z(210)), M['steel'] if 'steel' in M else M['dark']))
    h = cprism('Handguard', cp([(462, 182), (690, 178), (690, 285), (480, 285), (462, 265)], 10), 40.0, 13.0)
    for sgn in (1, -1):
        pocket(h, rrect(510, 193, 680, 210, 6), 40.0, depth=4.0, sides=(sgn,), ch=1.0)
        pocket(h, rrect(505, 255, 640, 275, 4), 40.0, depth=1.2, sides=(sgn,), ch=0.4)
    parts.append(mat(bevel(h, 0.4, 1), M['slick']))
    r = cprism('rail', cp([(470, 170), (690, 168), (690, 184), (470, 184)], 2), 20.0, 3.0)
    for xs in range(478, 685, 14): cut(r, gbox('rt', X(xs + 7), X(xs), -21.0, 21.0, Z(176), Z(166)))
    parts.append(mat(bevel(r, 0.3, 1), M['dark']))
    for sgn in (1, -1):
        rp = cprism('rp', cp([(515, 220), (600, 220), (600, 245), (515, 245)], 3), 3.0, 1.5, sgn * 41.0)
        parts.append(mat(bevel(rp, 0.2, 1), M['copper']))
        for xs in range(522, 596, 11): parts.append(mat(gbox('rr', X(xs + 6), X(xs), sgn * 43.5 - 1.5, sgn * 43.5 + 1.5, Z(242), Z(223)), M['copper']))
        DEC.append(mat(textw('NEXUS FOUNDRY // KINETIC-SYNTH', 170.0, 580, Z(268), sgn, lambda x, z: 40.2), M['wht']))
    return join('Handguard', parts)
def build_receiver():
    r = cprism('Receiver', cp([(680, 168), (905, 165), (915, 205), (910, 300), (700, 300), (680, 280)], 10), 42.0, 14.0)
    parts = [mat(bevel(r, 0.4, 1), M['slick'])]
    for xs in (735, 770, 805, 840):                                           # gold pouches along the top
        parts.append(mat(bevel(cprism('pc', cp([(xs, 162), (xs + 28, 162), (xs + 28, 200), (xs, 200)], 4), 10.0, 3.0, 40.0), 0.3, 1), M['gold']))
        parts.append(mat(bevel(cprism('pc', cp([(xs, 162), (xs + 28, 162), (xs + 28, 200), (xs, 200)], 4), 10.0, 3.0, -40.0), 0.3, 1), M['gold']))
    lb = cprism('lb', cp([(635, 280), (700, 280), (700, 335), (635, 335)], 6), 30.0, 9.0); parts.append(mat(bevel(lb, 0.3, 1), M['gold']))
    for sgn in (1, -1): parts.append(flat(rrect(830, 205, 900, 250, 4), sgn, 42.0, 1.4, M['dark']))
    return join('Receiver', parts)
def build_mag():
    m = cprism('Mag', cp([(785, 300), (885, 300), (882, 390), (788, 390)], 8), 30.0, 9.0)
    for sgn in (1, -1): pocket(m, rrect(800, 315, 870, 380, 5), 30.0, depth=2.0, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(m, 0.4, 1), M['dark'])]
    parts.append(mat(bevel(cprism('bp', cp([(780, 388), (890, 388), (888, 408), (782, 408)], 4), 33.0, 5.0), 0.3, 1), M['gold']))
    return join('Mag', parts)
def build_scope():
    t = plathe('Scope', [(X(640), 0), (X(640), 32.0), (X(648), 38.0), (X(850), 38.0), (X(850), 0)], 16, Z(122))
    parts = [mat(bevel(t, 0.3, 1), M['slick'])]
    for xs in (690, 790, 840): parts.append(mat(plathe('sr', [(X(xs), 0), (X(xs), 40.0), (X(xs + 8), 40.0), (X(xs + 8), 0)], 16, Z(122)), M['gold']))
    parts.append(mat(plathe('lr', [(X(632), 24.0), (X(632), 36.0), (X(645), 36.0), (X(645), 24.0)], 16, Z(122)), M['gold']))
    parts.append(mat(plathe('lens', [(X(640), 0), (X(640), 24.0), (X(646), 24.0), (X(646), 0)], 16, Z(122)), M['glass']))
    for xs in (680, 800): parts.append(mat(bevel(cprism('mt', cp([(xs, 158), (xs + 25, 158), (xs + 25, 172), (xs, 172)], 2), 16.0, 3.0), 0.2, 1), M['gold']))
    sh = cprism('sh', cp([(590, 92), (600, 88), (612, 160), (600, 162)], 2), 34.0, 4.0); parts.append(mat(sh, M['glass']))
    for (dy, dz) in ((-8, 0), (0, 0), (8, 0), (0, 10)): GLOW2.append(mat(cyl('rd', (dy, Z(122) - dz), 2.2, X(601) - 1.0, X(601) + 1.0, 'X', 8) if False else gbox('rd', X(603), X(600), dy - 2.0, dy + 2.0, Z(125) - dz - 2.0, Z(125) - dz + 2.0), M['red']))
    parts.append(mat(bevel(cprism('shm', cp([(600, 155), (640, 155), (640, 170), (605, 170)], 2), 8.0, 2.0), 0.2, 1), M['gold']))
    return join('Scope', parts)
def build_battery():
    b = cprism('Battery', cp([(845, 92), (1008, 92), (1010, 150), (845, 152)], 8), 26.0, 8.0)
    parts = [mat(bevel(b, 0.3, 1), M['glass'])]
    for k in range(5):
        pts = [Vector((X(890 + 22 * k + 6 * (t % 2)), (t - 2) * 6.0, Z(100 + 11 * t))) for t in range(5)]
        GLOW.append(mat(tube_path('bolt', pts, 1.2, M['cyan'], 4), M['cyan']))
    GLOW.append(mat(plathe('bc', [(X(880), 0), (X(880), 8.0), (X(1000), 8.0), (X(1000), 0)], 10, Z(122)), M['cyan']))
    for xs in (850, 1000): parts.append(mat(bevel(cprism('ec', cp([(xs - 6, 88), (xs + 8, 88), (xs + 8, 156), (xs - 6, 156)], 3), 28.0, 4.0), 0.3, 1), M['gold']))
    for k in range(4): parts.append(mat(plathe('cn', [(X(930 + 14 * k), 0), (X(930 + 14 * k), 4.0), (X(936 + 14 * k), 4.0), (X(936 + 14 * k), 0)], 8, Z(82)), M['gold']))
    for k in range(5): parts.append(mat(bevel(cprism('fn', cp([(918 + 13 * k, 150), (928 + 13 * k, 150), (928 + 13 * k, 192), (918 + 13 * k, 192)], 2), 30.0, 3.0), 0.2, 1), M['copper']))
    for k in range(8): parts.append(mat(plathe('sc', [(X(846 - 6 * k), 0), (X(846 - 6 * k), 18.0), (X(849 - 6 * k), 18.0), (X(849 - 6 * k), 0)], 12, Z(122)), M['gold']))
    return join('Battery', parts)
def build_stock():
    s = cprism('Stock', cp([(900, 200), (1020, 195), (1062, 200), (1112, 205), (1108, 312), (1062, 302), (1010, 266), (940, 262), (905, 240)], 10), 26.0, 9.0)
    through(s, [(950, 215), (1010, 212), (1040, 245), (1010, 252), (960, 245)], ch=2.0)
    through(s, rrect(1050, 225, 1090, 285, 8), ch=1.5)
    parts = [mat(bevel(s, 0.4, 1), M['carbon'])]
    parts.append(mat(bevel(cprism('pad', cp([(1095, 200), (1118, 200), (1118, 318), (1095, 318)], 4), 28.0, 5.0), 0.3, 1), M['gold']))
    parts.append(mat(bevel(cprism('cr', cp([(1000, 192), (1070, 190), (1070, 206), (1000, 208)], 3), 22.0, 4.0), 0.3, 1), M['gold']))
    return join('Stock', parts)
GRIP = [(930, 296), (975, 288), (1012, 368), (990, 382), (960, 376)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 20.0, 7.0)
    parts = [mat(bevel(g, 0.3, 1), M['carbon'])]
    gd = cprism('gd', cp([(895, 280), (945, 280), (945, 300), (905, 305)], 4), 9.0, 2.5); through(gd, rrect(905, 284, 935, 298, 3), ch=0.4)
    parts.append(mat(bevel(gd, 0.2, 1), M['gold']))
    return join('Grip', parts)
def build_lines():
    parts = []
    for sgn in (1, -1):
        y = sgn * 44.0
        for k, xs in enumerate((750, 785, 820, 855)):
            parts.append(pipe([(xs + 10, 200), (xs + 5, 240), (xs - 40, 290), (700 - 15 * k, 296)], y, 2.6))
        parts.append(pipe([(1000, 200), (1040, 210), (1030, 240)], y * 0.7, 2.2))
    return join('Lines', parts)
TRG = [(915, 282), (926, 282), (930, 300), (918, 302)]

def build_all():
    materials()
    O = {}
    O['Suppressor'] = build_suppressor(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); O['Mag'] = build_mag()
    O['Scope'] = build_scope(); O['Battery'] = build_battery(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Lines'] = build_lines()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    O['Decals'] = join('Decals', DEC)
    O['GlowStorm'] = join('GlowStorm', GLOW)
    O['Glow2Dots'] = join('Glow2Dots', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Sniper', par, {'Trigger': P3(918, 284), 'Mag': P3(835, 300)})

run(build_all, 'asr')
