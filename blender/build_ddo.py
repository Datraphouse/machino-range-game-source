# DIDDLY DOO - lavender-chrome bullpup plasma rifle: heat-tinted slotted flash hider + under tube, rising carbon-topped handguard with
# gold glyphs, violet glowing lattice windows, exposed violet coil, skeletal bullpup stock with cable-filled cut-outs, carbon butt block,
# angled pistol grip, violet holo sight. Ref: Legendary Grade/Diddly Doo.jpg (strong 3/4 perspective) -> side profile re-drawn
# orthographically in mm (PX0=0, PY0=0, MMPX=1: "px" = mm rearwards / downwards, bore at 0).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'ddo', 'assets_leg_ddo', 'ddo.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.48, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.1, 0.0), C0), 'hero': (rel(1.15, 1.45, 0.5), C0),
         'q_front_hi': (rel(1.15, 1.0, 0.75), C0), 'q_rear_hi': (rel(-1.15, 1.0, 0.75), C0),
         'q_front_low': (rel(1.15, -1.05, -0.4), C0), 'q_rear_right': (rel(-1.15, -1.15, 0.35), C0),
         'front': (rel(2.1, 0.0, 0.0), C0), 'rear': (rel(-2.1, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.1), C0), 'under': (rel(0.0, 0.001, -2.1), C0)}
GROUPS = {'upper': ['Muzzle', 'Handguard', 'Sight', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Coil'], 'attach': ['Stock']}

def materials():
    base_materials()
    shiny('ddo', body='#6a6894', dark='#24223a', trim='#c8a860', seed=9950, rough=0.15)
    M['lav'] = worn('ddo_lav', '#7270a0', '#5e6090', metal=1.0, rough=0.15, wear='#c0c0e8', wear_rough=0.1, edge=0.4, patch=0.3, scratch=0.25, dirt=0.1, seed=9951)
    M['carb'] = worn('ddo_carb', '#2a2848', '#36345a', metal=0.4, rough=0.3, wear='#5a5888', wear_rough=0.25, edge=0.3, patch=0.6, scratch=0.2, dirt=0.15, seed=9952)
    M['blk'] = worn('ddo_blk', '#18171f', '#121118', metal=0.6, rough=0.35, wear='#4a4860', wear_rough=0.3, edge=0.4, patch=0.3, scratch=0.3, dirt=0.2, seed=9953)
    M['heat'] = worn('ddo_heat', '#5a6a8a', '#8a6a5a', metal=1.0, rough=0.2, wear='#c8b8a0', wear_rough=0.12, edge=0.5, patch=0.6, scratch=0.3, dirt=0.15, seed=9954)
    M['gold'] = worn('ddo_gold', '#c8a458', '#b8944a', metal=1.0, rough=0.2, wear='#f0dca0', wear_rough=0.1, edge=0.5, patch=0.2, scratch=0.25, dirt=0.15, seed=9955)
    M['wht'] = M['gold']
    energy('vio', '#a040ff', 2.2)
    energy('vio2', '#c880ff', 1.4)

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
def plate(pts, hw, ch, m, yc=0.0, b=0.3): return mat(bevel(cprism('pl', cp(pts, 3), hw, ch, yc), b, 1), M[m])
ZC = Z(0)
GLOW, GLOW2, DEC = [], [], []

def build_muzzle():
    m = plathe('Muzzle', [(X(0), 9.0), (X(0), 14.0), (X(4), 16.0), (X(110), 16.0), (X(110), 9.0)], 12, ZC)
    cut(m, gbox('sl', X(85), X(20), -30.0, 30.0, Z(3), Z(-3)))
    cut(m, gbox('sl2', X(85), X(20), -3.0, 3.0, Z(30), Z(-30)))
    parts = [mat(bevel(m, 0.2, 1), M['heat'])]
    parts.append(mat(plathe('bl', [(X(105), 0), (X(105), 11.0), (X(180), 11.0), (X(180), 0)], 12, ZC), M['blk']))
    parts.append(mat(plathe('ut', [(X(70), 4.0), (X(70), 10.0), (X(74), 11.0), (X(130), 11.0), (X(130), 4.0)], 12, Z(40)), M['blk']))
    for xs in (80, 92, 104): parts.append(mat(plathe('ur', [(X(xs), 0), (X(xs), 12.0), (X(xs + 4), 12.0), (X(xs + 4), 0)], 12, Z(40)), M['heat']))
    return join('Muzzle', parts)
def build_handguard():
    h = cprism('Handguard', cp([(120, -32), (300, -52), (440, -68), (480, -64), (480, 72), (300, 62), (120, 52)], 12), 18.0, 15.0)
    parts = [mat(bevel(h, 0.3, 1), M['lav'])]
    for sgn in (1, -1): parts.append(plate([(130, -22), (300, -40), (470, -52), (470, 50), (300, 46), (130, 38)], 4.0, 3.0, 'lav', sgn * 19.0))
    parts.append(plate([(140, -40), (300, -58), (430, -72), (440, -62), (140, -28)], 18.0, 6.0, 'carb'))
    for sgn in (1, -1):
        parts.append(plate([(150, 20), (210, 10), (225, 45), (170, 50)], 1.5, 0.6, 'carb', sgn * 25.0))
        parts.append(plate([(290, 18), (420, 5), (440, 50), (300, 58)], 1.5, 0.6, 'carb', sgn * 25.0))
        parts.append(mat(tube_path('gl', [Vector((X(x), sgn * 25.4, Z(y))) for x, y in ((160, 8), (300, -10), (440, -30))], 0.7, M['gold'], 4), M['gold']))
        for (px, py) in ((140, -10), (460, -40), (460, 50)): parts.append(mat(cyl('sc', (X(px), Z(py)), 2.2, sgn * 25.0, sgn * 26.5, 'Y', 8), M['blk']))
    return join('Handguard', parts)
def build_receiver():
    r = cprism('Receiver', cp([(470, -66), (640, -82), (705, -72), (705, 70), (470, 74)], 10), 22.0, 18.0)
    for sgn in (1, -1):
        for w in ([(500, -20), (540, -35), (545, -5), (505, 5)], [(555, -40), (600, -50), (600, -10), (560, -5)], [(510, 15), (560, 5), (565, 40), (515, 45)], [(575, 10), (620, 0), (620, 40), (580, 45)]):
            pocket(r, w, 22.0, depth=6.0, sides=(sgn,), ch=0.6)
            GLOW.append(flat(w, sgn, 16.5, 0.8, M['vio']))
        pocket(r, rrect(620, -40, 705, 20, 8), 22.0, depth=15.0, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(r, 0.3, 1), M['lav'])]
    for sgn in (1, -1):
        parts.append(plate([(480, -60), (495, -62), (495, 66), (480, 66)], 8.0, 4.0, 'lav', sgn * 28.0))
        parts.append(plate([(470, 48), (610, 40), (705, 42), (705, 66), (470, 70)], 7.0, 3.0, 'carb', sgn * 27.0))
    parts.append(plate([(560, -76), (700, -92), (705, -78), (560, -66)], 22.0, 7.0, 'carb'))
    for sgn in (1, -1):
        parts.append(mat(tube_path('gl', [Vector((X(x), sgn * 22.4, Z(y))) for x, y in ((480, 30), (560, 50), (600, 20), (700, 20))], 0.7, M['gold'], 4), M['gold']))
    return join('Receiver', parts)
def build_coil():
    GLOW2.append(mat(plathe('core', [(X(630), 0), (X(630), 12.0), (X(705), 12.0), (X(705), 0)], 12, Z(-10)), M['vio2']))
    parts = []
    for xs in range(632, 704, 9): parts.append(mat(plathe('cr', [(X(xs), 0), (X(xs), 15.0), (X(xs + 3), 15.0), (X(xs + 3), 0)], 12, Z(-10)), M['blk']))
    return join('Coil', parts)
def build_stock():
    s = cprism('Stock', cp([(700, -90), (930, -112), (965, -105), (965, 70), (905, 200), (820, 205), (800, 120), (700, 72)], 12), 20.0, 17.0)
    for w in ([(760, -60), (860, -75), (880, -20), (780, 5)], [(890, -50), (940, -60), (945, 20), (895, 10)], [(820, 30), (900, 25), (870, 90), (830, 95)]):
        through(s, w, ch=0.8)
    parts = [mat(bevel(s, 0.3, 1), M['lav'])]
    def tp(x): return -40 - 0.11 * (x - 140)
    for k, (x0, h) in enumerate(((150, 5), (200, 9), (250, 3), (300, 7), (350, 11), (395, 4))):
        parts.append(plate([(x0, tp(x0) - h), (x0 + 30, tp(x0 + 30) - h), (x0 + 30, tp(x0 + 30) + 3), (x0, tp(x0) + 3)], 4.0 + 1.5 * (k % 3), 1.5, 'blk'))
    for k in range(5):                                                       # cables visible through the cut-outs
        pts = [Vector((X(750 + 40 * k), (k - 2) * 6.0, Z(-70 + 10 * k))), Vector((X(820 + 30 * k), (k - 2) * 6.0, Z(-10 + 15 * k))), Vector((X(870 + 15 * k), (k - 2) * 6.0, Z(60)))]
        parts.append(mat(tube_path('cb', pts, 3.0, M['blk'], 6), M['blk']))
    for sgn in (1, -1): parts.append(plate([(710, -70), (930, -92), (940, -70), (720, -40)], 5.0, 3.5, 'carb', sgn * 21.0))
    parts.append(plate([(880, 80), (962, 75), (960, 200), (905, 210)], 33.0, 26.0, 'carb'))   # carbon butt block
    parts.append(plate([(920, -110), (965, -112), (968, 72), (950, 75)], 18.0, 14.0, 'carb'))
    for sgn in (1, -1): parts.append(plate([(915, 110), (950, 108), (950, 130), (915, 132)], 1.2, 0.5, 'blk', sgn * 33.0))
    return join('Stock', parts)
GRIP = [(640, 60), (705, 62), (735, 200), (712, 215), (685, 212), (665, 140)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 10), 17.0, 13.0)
    parts = [mat(bevel(g, 0.3, 1), M['blk'])]
    gd = cprism('gd', cp([(600, 60), (650, 60), (640, 110), (610, 100)], 5), 8.0, 2.5); through(gd, rrect(612, 70, 636, 96, 6), ch=0.5)
    parts.append(mat(bevel(gd, 0.3, 1), M['lav']))
    for sgn in (1, -1): parts.append(plate([(675, 90), (712, 88), (730, 195), (700, 205)], 1.2, 0.6, 'carb', sgn * 17.0))
    return join('Grip', parts)
def build_sight():
    parts = [plate([(680, -92), (770, -100), (770, -88), (680, -82)], 14.0, 4.0, 'blk')]
    h = cprism('hood', cp([(690, -95), (705, -122), (745, -126), (760, -100)], 3), 13.0, 3.5); through(h, [(700, -98), (710, -118), (742, -121), (752, -101)], ch=0.4)
    parts.append(mat(bevel(h, 0.2, 1), M['blk']))
    GLOW2.append(mat(bevel(cprism('lens', cp([(700, -98), (710, -118), (742, -121), (752, -101)], 1), 0.6, 0.2), 0.1, 1), M['vio2']))
    return join('Sight', parts)
TRG = [(618, 72), (628, 72), (632, 94), (620, 95)]
def build_decals():
    for sgn in (1, -1):
        DEC.append(mat(textw('DIDDLY DOO', 120.0, 200, Z(-5), sgn, lambda x, z: 25.6), M['gold']))
        DEC.append(mat(textw('PROTOTYPE 0D', 60.0, 760, Z(-95), sgn, lambda x, z: 24.6), M['gold']))
    return join('Decals', DEC)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); O['Coil'] = build_coil()
    O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Sight'] = build_sight()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.7), 0.2, 1), M['gold'])
    O['Decals'] = build_decals()
    O['GlowLattice'] = join('GlowLattice', GLOW)
    O['Glow2Coil'] = join('Glow2Coil', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(620, 74)})

run(build_all, 'ddo')
