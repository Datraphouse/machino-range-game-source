# "BIG DADY" 1974 hand cannon, v2 remodel (HARROW method, Weapon DNA hand-cannon numbers, no reference geometry).
# Identity kept: blue-grey paint, octagonal barrel, under-barrel cable module, tall cyan reflex optic.
# Modelled in true mm (grip frame), then remapped into the old BigDady rig frame (bore z 0, /1.38) so the Machino skeleton's
# revolver sockets (hammer, trigger, cylinder on the crane, muzzle, optic height) still line up; anim.js scales it back x1.38.
# Run: blender -b --python build_revolver_v2.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'revolver_v2', 'assets_rv', 'revolver.glb'
_h = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_h, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_h, 'hc_common.py'), encoding='utf8').read())

K = 1.38
BZ, CYZ, CR = 142.0, 120.0, 30.0                 # true mm; hammer pivot (0, 128), trigger pivot (72, 63)
C0 = (0.11, 0, -0.01)                            # render target in the OLD frame (metres)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.42, 0.55, 0.15), C0), 'side': (rel(0.0, 0.8, 0.0), C0), 'rear': (rel(-0.42, 0.5, 0.2), C0),
         'right': (rel(0.45, -0.65, 0.15), C0), 'detail': (rel(0.1, 0.27, 0.06), (0.04, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Module'], 'lower': ['Frame', 'Grip', 'Trigger', 'Hammer'], 'attach': ['Cylinder', 'Cables', 'Sight']}
gm = gripmap((14.0, 86.0), 21)

def materials():
    base_materials()
    M['blue'] = worn('bluegrey', '#455362', '#374451', rough=0.5, edge=2.0, patch=0.95, scratch=1.0, dirt=0.85, seed=2)
    M['cyl'] = worn('cylsteel', '#484b4e', '#333538', metal=1.0, rough=0.4, wear='#b6b7b9', wear_rough=0.25, edge=1.8, patch=0.85, scratch=1.0, dirt=0.7, seed=6)
    M['glass'] = simple('GLASS', '#40d8d0', rough=0.02, transmission=1.0)
    M['dot'] = simple('DOT', '#20fff0', rough=0.4, emit='#20f0e0')
    M['dot'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0

def build_frame():
    F = [(-24, 126), (-14, 152, 1), (8, 162, 1), (160, 162, 1), (170, 156), (170, 96), (156, 82, 1), (100, 72, 1), (40, 68, 1), (22, 74), (6, 84), (-18, 106)]
    f = prism('Frame', smooth(F, 2), 'Y', -15.5, 15.5)
    cut(f, box('c', 60, 152, -40, 40, 86, 152), prism('c', [(-14, 146), (14, 146), (14, 168), (-14, 168)], 'Y', -5, 5),
        prism('c', [(-30, 132), (-8, 156), (-30, 156)], 'Y', -20, 20))
    parts = [mat(bevel(f, 2.2, 3), M['blue'])]
    parts.append(hc_guard(42, 120, 70, 24, M['blue'], 'guard'))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('sp', [(8, 92), (56, 90), (56, 146), (16, 148), (4, 128)], 'Y', *yy(sgn, 15.2, 16.8)), 0.6, 2), M['gun']))
        for c in ((16, 100), (16, 138), (48, 98), (162, 100), (162, 146)):
            parts.append(screw('fs', c, 2.3, *yy(sgn, 16.4, 17.8), M['dark']))
    parts.append(mat(lathe('shield', [(52, 0), (52, 33), (60, 33), (60, 0)], 40, (0, CYZ)), M['dark']))
    parts.append(mat(cyl('crane', (-9, 84), 6, 58, 156, 'X', 20), M['dark']))
    return join('Frame', parts)

OCT = [(17 * cos(pi / 8 + i * pi / 4), BZ + 17 * sin(pi / 8 + i * pi / 4)) for i in range(8)]
def build_barrel():
    b = prism('Barrel', OCT, 'X', 160, 384)
    cut(b, cyl('c', (0, BZ), 8, 150, 410, 'X', 28))
    parts = [mat(bevel(b, 1.0, 2), M['gun'])]
    br = prism('brake', [(p[0] * 1.14, BZ + (p[1] - BZ) * 1.14) for p in OCT], 'X', 376, 398)
    cut(br, cyl('c', (0, BZ), 8, 360, 410, 'X', 28), *[box('c', 380 + 7 * i, 384 + 7 * i, -30, 30, BZ - 6, BZ + 6) for i in range(2)])
    parts.append(mat(bevel(br, 0.8, 2), M['dark']))
    parts.append(mat(bevel(box('rib', 160, 376, -6, 6, BZ + 15, BZ + 20), 0.6, 2), M['blue']))
    parts.append(mat(bevel(prism('front', smooth([(356, BZ + 19), (372, BZ + 19), (372, BZ + 31, 1), (362, BZ + 33, 1)], 1), 'Y', -2, 2), 0.4, 2), M['dark']))
    return join('Barrel', parts)

def build_module():
    m = prism('Module', smooth([(164, 124, 1), (320, 122, 1), (334, 112), (330, 96, 1), (176, 94, 1), (164, 104)], 2), 'Y', -13, 13)
    cut(m, *[box('c', 200 + 20 * i, 210 + 20 * i, -20, 20, 98, 104) for i in range(5)])
    parts = [mat(bevel(m, 1.4, 3), M['blue'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(box('pl', 186, 300, *yy(sgn, 12.6, 14.2), 106, 118), 0.5, 2), M['gun']))
        parts.append(screw('ms', (176, 112), 2.0, *yy(sgn, 13.0, 14.8), M['dark']))
    parts.append(mat(cyl('port', (0, 108), 5, 330, 338, 'X', 16), M['copper']))
    return join('Module', parts)

def build_cables():
    parts = []
    for sgn, z in ((1, 104), (-1, 112)):
        parts.append(mat(cyl('h', (sgn * 14.5, z), 3.2, 150, 186, 'X', 12), M['hoseb' if sgn > 0 else 'hose']))
        parts.append(mat(bevel(box('clip', 150, 158, *yy(sgn, 12, 18.5), z - 5, z + 5), 0.6, 2), M['copper']))
    return join('Cables', parts)

def build_sight():
    parts = [mat(bevel(box('base', 40, 120, -10, 10, 162, 170), 0.6, 2), M['dark'])]
    body = prism('body', smooth([(46, 168), (118, 168), (118, 180, 1), (80, 186), (46, 182)], 1), 'Y', -14, 14)
    parts.append(mat(bevel(body, 1.2, 3), M['blue']))
    outer = [(-18, 180), (18, 180), (18, 222), (12, 230), (-12, 230), (-18, 222)]
    inner = [(-14, 186), (14, 186), (14, 220), (9, 226), (-9, 226), (-14, 220)]
    hood = prism('hood', outer, 'X', 64, 100)
    cut(hood, prism('c', inner, 'X', 56, 108))
    parts.append(mat(bevel(hood, 0.9, 3), M['blue']))
    for sgn in (1, -1):
        parts.append(screw('ss', (90, 196), 1.8, *yy(sgn, 17.4, 19.0), M['dark']))
    return join('Sight', parts), inner

def build_all():
    materials()
    O = {}
    O['Frame'] = build_frame(); O['Barrel'] = build_barrel(); O['Module'] = build_module(); O['Cables'] = build_cables()
    O['Grip'] = hc_grip(gm, L=118, hw=16, body=M['rubber'], panel=M['blue'], style='square')
    O['Cylinder'] = hc_cylinder(CYZ, CR, 64, 150, 'flute', M['cyl'])
    O['Hammer'] = hc_hammer(0, 128, M['cyl'], 0.9)
    O['Trigger'] = hc_trigger(72, 63, M['cyl'])
    O['Sight'], inner = build_sight()
    O['OpticLens'] = mat(prism('OpticLens', inner, 'X', 82, 82.8), M['glass'])
    dz = 208.0
    O['OpticDot'] = join('OpticDot', [mat(cyl('r', (0, dz), 1.0, 81.6, 81.7, 'X', 12), M['dot']),
                                       mat(box('r', 81.6, 81.7, -0.4, 0.4, dz + 3, dz + 7), M['dot'])])
    d = hc_side_text('BIG DADY', 30, 32, 118, 16.95) + hc_side_text('CF-A4 // UNIT 71', 60, 250, 109, 14.35)
    O['Decal_Frame'] = mat(join('Decal_Frame', d), M['decal'])
    # true mm -> old BigDady frame: hammer pivot (0,128) -> (-22,-10), scale 1/1.38
    fn = lambda p: (p[0] / K - 22.0, (p[1] - 128.0) / K - 10.0); fn.k = K
    org = hc_remap(O, {'Cylinder': (69, 0, CYZ), 'Hammer': (0, 0, 128), 'Trigger': (72, 0, 63)}, fn)
    log('remapped pivots', {n: tuple(round(c, 1) for c in v) for n, v in org.items()}, 'muzzle old x', round(fn((398, BZ))[0], 1), 'bore z', round(fn((0, BZ))[1], 1), 'dot', fn((81.6, dz)))
    return finish(O, 'BigDady', dict(OpticLens='Sight', OpticDot='Sight', Decal_Frame='Frame'), org)

run(build_all, 'revolver_v2')
