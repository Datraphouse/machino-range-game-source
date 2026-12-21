# SN1PR-EXE - carbon coil sniper: long chisel shroud, hex receiver with four copper coil packs under hooded covers, slanted optic with
# amber window, coolant canister underslung, purple glow sphere, skeleton grip + adjustable stock (Legendary Grade).
# Ref: Legendary Grade/SN1PR Ref.jpg, left profile crop 45,255,1135,475 (muzzle left). Muzzle px 10, bore py 92, 1.2 mm/px (~1280 mm).
import os
from mathutils import Vector
from math import pi, cos, sin
GID, ASSETS, GLB = 'snp', 'assets_leg_snp', 'snp.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 10, 92, 1.2
C0 = (-0.64, 0, -0.01)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.8, 0.0), C0), 'hero': (rel(1.5, 1.9, 0.6), C0),
         'q_front_hi': (rel(1.5, 1.3, 1.0), C0), 'q_rear_hi': (rel(-1.5, 1.3, 1.0), C0),
         'q_front_low': (rel(1.5, -1.4, -0.55), C0), 'q_rear_right': (rel(-1.5, -1.5, 0.5), C0),
         'front': (rel(2.8, 0.0, 0.0), C0), 'rear': (rel(-2.8, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.8), C0), 'under': (rel(0.0, 0.001, -2.8), C0)}
GROUPS = {'upper': ['Shroud', 'Optic', 'Decals'], 'lower': ['Receiver', 'Grip', 'Trigger', 'Stock', 'Mag'], 'attach': ['Coils', 'Canister', 'Lines']}

def materials():
    base_materials()
    shiny('snp', body='#2e2e30', dark='#222224', trim='#808084', seed=9800, rough=0.3)
    M['carbon'] = worn('snp_carbon', '#2c2d30', '#36373a', metal=0.55, rough=0.34, wear='#808286', wear_rough=0.2, edge=0.6, patch=0.35, scratch=0.45, dirt=0.35, seed=9801)
    M['dark'] = worn('snp_dark', '#1e1f21', '#18191b', metal=0.8, rough=0.35, wear='#64666a', wear_rough=0.2, edge=0.6, patch=0.3, scratch=0.4, dirt=0.35, seed=9802)
    M['steel'] = worn('snp_steel', '#4c4e52', '#424448', metal=0.95, rough=0.28, wear='#b0b2b6', wear_rough=0.15, edge=0.7, patch=0.25, scratch=0.45, dirt=0.3, seed=9803)
    M['copper'] = worn('snp_copper', '#a8683a', '#985c32', metal=1.0, rough=0.24, wear='#f0b080', wear_rough=0.12, edge=0.5, patch=0.2, scratch=0.3, dirt=0.25, seed=9804)
    M['wht'] = worn('snp_wht', '#d8dadc', None, metal=0.0, rough=0.45, wear='#a4a6a8', wear_metal=0.0, edge=0.2, scratch=0.1, dirt=0.1, seed=9805)
    energy('amber', '#ff9a20', 1.6)
    energy('purple', '#b040ff', 1.6)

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
def pipe(pts_px, y, r=2.5, m='copper'): return mat(tube_path('pp', [Vector((P(*p)[0], y, P(*p)[1])) for p in pts_px], r, M[m], 6), M[m])

GLOW, GLOW2, DEC = [], [], []
COILS = (520, 585, 655, 725)

def build_shroud():
    s = cprism('Shroud', cp([(10, 64), (470, 60), (470, 124), (10, 122), (32, 93)], 12), 22.0, 13.0)
    cut(s, cyl('bore', (X(300), Z(92)), 10.0, X(480), X(0), 'X', 16))
    for sgn in (1, -1):
        cut(s, gbox('sp', X(470), X(25), sgn * 22.0 - 1.5, sgn * 22.0 + 1.5, Z(94), Z(90)))
        pocket(s, rrect(60, 70, 440, 84, 4), 22.0, depth=1.5, sides=(sgn,), ch=0.6)
        pocket(s, rrect(60, 100, 440, 114, 4), 22.0, depth=1.5, sides=(sgn,), ch=0.6)
    parts = [mat(bevel(s, 0.4, 1), M['carbon'])]
    for xs in (95, 250, 400):
        parts.append(mat(bevel(cprism('cl', cp([(xs, 56), (xs + 10, 56), (xs + 10, 128), (xs, 128)], 2), 23.5, 2.0), 0.2, 1), M['steel']))
    for sgn in (1, -1):
        parts.append(mat(cyl('pr', (X(5), Z(92) + sgn * 7.0), 2.6, X(-8) , X(20), 'X', 8) if False else plathe('pr', [(X(-6), 0), (X(-6), 2.6), (X(22), 2.6), (X(22), 0)], 8, Z(92) + sgn * 8.0), M['copper']))
        DEC.append(mat(textw('SN1PR-EXE', 70.0, 200, Z(92), sgn, lambda x, z: 22.2), M['wht']))
    return join('Shroud', parts)
def build_receiver():
    r = cprism('Receiver', cp([(460, 95), (490, 50), (820, 48), (852, 90), (832, 132), (482, 132)], 10), 34.0, 17.0)
    for sgn in (1, -1): pocket(r, rrect(745, 60, 835, 88, 6), 34.0, depth=2.0, sides=(sgn,), ch=0.8)
    parts = [mat(bevel(r, 0.4, 1), M['dark'])]
    for sgn in (1, -1):
        for cx in COILS:                                                       # hooded hex covers over each coil
            hood = cprism('hd', cp([(cx - 30, 70), (cx - 15, 52), (cx + 15, 52), (cx + 30, 70), (cx + 22, 85), (cx - 22, 85)], 4), 6.0, 2.0, sgn * 38.0)
            parts.append(mat(bevel(hood, 0.3, 1), M['carbon']))
        DEC.append(mat(textw('SN1PR-EXE', 50.0, 790, Z(70), sgn, lambda x, z: 34.2), M['wht']))
        parts.append(flat([(770, 95), (800, 95), (785, 115)], sgn, 34.0, 1.2, M['steel']))
    return join('Receiver', parts)
def build_coils():
    parts = []
    for cx in COILS:
        for sgn in (1, -1):
            yc = sgn * 40.0
            parts.append(mat(bevel(cprism('cb', cp([(cx - 20, 88), (cx + 20, 88), (cx + 20, 122), (cx - 20, 122)], 4), 6.0, 2.0, yc), 0.3, 1), M['copper']))
            for k in range(4): parts.append(mat(gbox('cr', X(cx + 18), X(cx - 18), yc - 7.5, yc + 7.5, Z(96 + 7 * k) - 1.2, Z(96 + 7 * k) + 1.2), M['copper']))
            GLOW.append(mat(gbox('cg', X(cx + 14), X(cx - 14), yc - 6.8, yc + 6.8, Z(118), Z(112)), M['amber']))
            parts.append(pipe([(cx - 15, 88), (cx - 10, 70), (cx + 5, 62), (cx + 25, 70)], yc * 0.92, 2.2))
    return join('Coils', parts)
def build_optic():
    o = cprism('Optic', cp([(510, 40), (530, 6), (780, 4), (826, 14), (820, 40)], 6), 22.0, 7.0)
    parts = [mat(bevel(o, 0.3, 1), M['carbon'])]
    for xs in (600, 680, 760): parts.append(mat(bevel(cprism('rb', cp([(xs, 2), (xs + 8, 2), (xs - 6, 42), (xs - 14, 42)], 2), 23.0, 1.8), 0.2, 1), M['dark']))
    for xs in (560, 760): parts.append(mat(bevel(cprism('mt', cp([(xs, 38), (xs + 30, 38), (xs + 30, 52), (xs, 52)], 2), 14.0, 2.5), 0.2, 1), M['steel']))
    for sgn in (1, -1): GLOW.append(mat(flat([(535, 12), (590, 12), (585, 34), (535, 34)], sgn, 22.0, 0.8, M['amber']), M['amber']))
    GLOW.append(mat(gbox('lens', X(512), X(508), -14.0, 14.0, Z(36), Z(14)), M['amber']))
    return join('Optic', parts)
def build_canister():
    c = plathe('Canister', [(X(450), 0), (X(450), 12.0), (X(458), 17.0), (X(780), 17.0), (X(790), 12.0), (X(790), 0)], 14, Z(143))
    parts = [mat(bevel(c, 0.3, 1), M['steel'])]
    for xs in (480, 520, 690, 750): parts.append(mat(plathe('cr', [(X(xs), 0), (X(xs), 18.5), (X(xs + 8), 18.5), (X(xs + 8), 0)], 14, Z(143)), M['dark']))
    GLOW.append(mat(plathe('cw', [(X(570), 0), (X(570), 17.6), (X(612), 17.6), (X(612), 0)], 14, Z(143)), M['amber']))
    for xs in (500, 740): parts.append(mat(bevel(cprism('hg', cp([(xs, 128), (xs + 14, 128), (xs + 14, 140), (xs, 140)], 2), 8.0, 2.0), 0.2, 1), M['dark']))
    return join('Canister', parts)
def build_stock():
    t = plathe('tube', [(X(850), 0), (X(850), 11.0), (X(965), 11.0), (X(965), 0)], 12, Z(88))
    parts = [mat(t, M['steel'])]
    GLOW2.append(mat(plathe('sph', [(X(915) + 28.0 * cos(a * pi / 10), 28.0 * sin(a * pi / 10)) for a in range(11)], 14, Z(80)), M['purple']))
    for k in range(6): parts.append(mat(plathe('sc', [(X(872 + 4 * k), 0), (X(872 + 4 * k), 15.0), (X(874 + 4 * k), 15.0), (X(874 + 4 * k), 0)], 10, Z(84)), M['copper']))
    s = cprism('Stock', cp([(960, 60), (1060, 55), (1078, 72), (1070, 132), (1040, 134), (1038, 100), (995, 104), (975, 125), (960, 120)], 7), 20.0, 6.5)
    through(s, rrect(985, 72, 1048, 90, 5), ch=1.0)
    for sgn in (1, -1): pocket(s, [(1050, 100), (1062, 100), (1060, 125), (1048, 125)], 20.0, depth=1.5, sides=(sgn,), ch=0.5)
    parts.append(mat(bevel(s, 0.4, 1), M['dark']))
    parts.append(mat(bevel(cprism('pad', cp([(1070, 60), (1085, 60), (1085, 136), (1070, 136)], 3), 22.0, 4.0), 0.3, 1), M['carbon']))
    parts.append(mat(bevel(cprism('ch', cp([(985, 50), (1050, 46), (1050, 58), (985, 60)], 3), 15.0, 3.0), 0.2, 1), M['carbon']))
    return join('Stock', parts)
def build_mag():
    m = cprism('Mag', cp([(760, 132), (825, 132), (820, 200), (765, 200)], 6), 18.0, 5.5)
    for sgn in (1, -1): pocket(m, rrect(772, 150, 812, 188, 4), 18.0, depth=1.5, sides=(sgn,), ch=0.6)
    return mat(bevel(m, 0.3, 1), M['dark'])
GRIP = [(870, 125), (930, 120), (955, 200), (945, 212), (905, 212), (880, 160)]
def build_grip():
    g = cprism('Grip', cp(GRIP, 6), 17.0, 5.5)
    for hole in ([(895, 140), (920, 136), (925, 170)], [(900, 180), (930, 175), (938, 200), (915, 202)]): through(g, hole, ch=2.0)
    parts = [mat(bevel(g, 0.3, 1), M['dark'])]
    lw = cprism('lw', cp([(830, 128), (960, 118), (965, 128), (835, 140)], 4), 20.0, 5.0); parts.append(mat(bevel(lw, 0.3, 1), M['steel']))
    gd = cprism('gd', cp([(840, 135), (880, 135), (880, 160), (850, 160)], 3), 8.0, 2.5); through(gd, rrect(848, 140, 875, 156, 3), ch=0.5)
    parts.append(mat(bevel(gd, 0.2, 1), M['steel']))
    return join('Grip', parts)
def build_lines():
    parts = []
    for sgn in (1, -1):
        parts.append(pipe([(800, 125), (840, 140), (880, 128), (900, 100)], sgn * 22.0, 2.4, 'steel'))
        parts.append(pipe([(490, 128), (600, 133), (760, 130), (850, 112)], sgn * 30.0, 1.8))
    return join('Lines', parts)
TRG = [(855, 138), (866, 138), (870, 158), (860, 160)]

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Receiver'] = build_receiver(); O['Coils'] = build_coils(); O['Optic'] = build_optic()
    O['Canister'] = build_canister(); O['Stock'] = build_stock(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Lines'] = build_lines()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['steel'])
    O['Decals'] = join('Decals', DEC)
    O['GlowCoil'] = join('GlowCoil', GLOW)
    O['Glow2Sphere'] = join('Glow2Sphere', GLOW2)
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Sniper', par, {'Trigger': P3(858, 140), 'Mag': P3(792, 132)})

run(build_all, 'snp')
