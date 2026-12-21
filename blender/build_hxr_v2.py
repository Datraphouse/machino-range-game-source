# MODEL C-UTIL "04" hex-cylinder revolver, v2 remodel (HARROW method, Weapon DNA hand-cannon numbers, no reference geometry).
# Identity kept: olive-grey utility paint, hexagonal cylinder, long barrel. New anchors: hex barrel with a flat top rib,
# exposed ejector rod + short underlug, bird's-head grip, tall square rear sight.
# Run: blender -b --python build_hxr_v2.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'hxr_v2', 'assets_hx', 'hxr.glb'
_h = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_h, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_h, 'hc_common.py'), encoding='utf8').read())

BZ, CYZ, CR = 140.0, 121.0, 33.0
C0 = (0.17, 0, 0.05)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.55, 0.72, 0.2), C0), 'side': (rel(0.0, 1.05, 0.0), C0), 'rear': (rel(-0.55, 0.66, 0.26), C0),
         'right': (rel(0.6, -0.86, 0.2), C0), 'detail': (rel(0.12, 0.36, 0.08), (0.08, 0, 0.12))}
GROUPS = {'upper': ['Barrel', 'Frame', 'Decals'], 'lower': ['Grip', 'Lower'], 'attach': ['Cylinder', 'Hammer', 'Trigger', 'Latch']}
gm = gripmap((-4.0, 98.0), 20)

def materials():
    base_materials()
    M['od'] = worn('hxr_od', '#5c5c48', '#4d4d3c', metal=0.45, rough=0.48, wear='#a8a79e', edge=2.6, patch=0.9, scratch=1.0, dirt=0.9, pits=0.3, seed=91)
    M['od2'] = worn('hxr_od2', '#666652', '#575745', metal=0.4, rough=0.5, wear='#b0afa6', edge=2.2, patch=0.8, scratch=0.9, dirt=0.8, seed=93)
    M['wood'] = worn('hxr_wood', '#5a3a24', '#47301e', rough=0.6, wear='#8a6a4a', wear_metal=0.0, edge=1.0, patch=0.5, scratch=0.6, dirt=0.7, grain=0.3, seed=95)

def build_frame():
    F = [(-24, 128), (-12, 154, 1), (10, 164, 1), (160, 162, 1), (170, 156), (170, 104), (156, 92, 1), (60, 84, 1), (22, 88), (-2, 96), (-18, 110)]
    f = prism('Frame', smooth(F, 2), 'Y', -16, 16)
    cut(f, box('c', 58, 150, -40, 40, 88, 156), prism('c', [(-14, 148), (14, 148), (14, 170), (-14, 170)], 'Y', -5, 5),
        prism('c', [(-30, 136), (-8, 158), (-30, 158)], 'Y', -20, 20))
    for v in f.data.vertices:                                     # crowned top strap: faces lean in above z 150
        if v.co.z > 150: v.co.y *= 1.0 - 0.35 * min(1.0, (v.co.z - 150) / 14)
    parts = [mat(bevel(f, 2.0, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('sp', [(6, 100), (54, 98), (54, 148), (18, 150), (4, 134)], 'Y', *yy(sgn, 15.6, 17.0)), 0.5, 2), M['od2']))
        for c in ((14, 108), (14, 140), (46, 106), (162, 110), (162, 146)):
            parts.append(screw('fs', c, 2.3, *yy(sgn, 16.6, 18.0), M['dark']))
    rs = box('rs', -6, 16, -10, 10, 160, 180)
    cut(rs, box('c', -10, 20, -2.4, 2.4, 172, 184))
    parts.append(mat(bevel(rs, 0.6, 2), M['dark']))
    parts.append(mat(lathe('shield', [(50, 0), (50, 36), (58, 36), (58, 0)], 40, (0, CYZ)), M['dark']))
    return join('Frame', parts)

def build_barrel():
    HX = [(17.5 * cos(i * pi / 3), BZ + 17.5 * sin(i * pi / 3)) for i in range(6)]
    b = prism('Barrel', HX, 'X', 158, 430)
    cut(b, cyl('c', (0, BZ), 7.5, 150, 440, 'X', 28))
    parts = [mat(bevel(b, 1.0, 2), M['steel'])]
    parts.append(mat(bevel(box('rib', 158, 428, -7, 7, BZ + 14, BZ + 20), 0.8, 2), M['od']))
    for i in range(14):
        parts.append(mat(box('rg', 176 + 17 * i, 180 + 17 * i, -7.2, 7.2, BZ + 18.6, BZ + 20.4), M['dark']))
    parts.append(mat(bevel(prism('lug', smooth([(158, 132, 1), (290, 128, 1), (300, 120), (290, 104, 1), (158, 100, 1)], 2), 'Y', -10, 10), 1.2, 3), M['od']))
    parts.append(mat(lathe('rod', [(290, 0), (290, 4.2), (360, 4.2), (362, 5.5), (372, 5.5), (374, 0)], 20, (0, 113)), M['steel']))
    parts.append(mat(bevel(prism('front', smooth([(404, BZ + 19), (426, BZ + 19), (426, BZ + 35, 1), (414, BZ + 37, 1)], 1), 'Y', -2.0, 2.0), 0.4, 2), M['dark']))
    parts.append(mat(cyl('fsi', (420, BZ + 32), 1.3, -2.2, 2.2, 'Y', 12), M['yellow']))
    parts.append(mat(lathe('crown', [(424, 0), (424, 18.6), (432, 18.6), (434, 12), (434, 0)], 6, (0, BZ)), M['dark']))
    return join('Barrel', parts)

def build_all():
    materials()
    O = {}
    O['Frame'] = build_frame(); O['Barrel'] = build_barrel()
    O['Lower'] = hc_guard(40, 130, 86, 42, M['od'])
    O['Grip'] = hc_grip(gm, L=124, hw=16, body=M['wood'], panel=None, style='bird', grooves=0)
    O['Cylinder'] = hc_cylinder(CYZ, CR, 62, 148, 'hex', M['steel'])
    O['Hammer'] = hc_hammer(0, 128, M['steel'], 0.9)
    O['Trigger'] = hc_trigger(70, 84, M['steel'])
    O['Latch'] = mat(bevel(prism('Latch', smooth([(18, 116), (44, 114), (46, 126), (20, 128)], 1), 'Y', -20, -16), 0.6, 2), M['steel'])
    yS = 17.15
    d = hc_side_text('MODEL C-UTIL', 30, 32, 122, yS) + hc_side_text('04', 12, 160, 128, yS) + hc_side_text('HEX-6  .50', 36, 228, 124, 10.15)
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'HexRevolver04', dict(Decals='Frame'),
                  {'Cylinder': Vector((0, 0, CYZ)), 'Hammer': Vector((0, 0, 128)), 'Trigger': Vector((70, 0, 84)), 'Latch': Vector((32, -18, 121))})

run(build_all, 'hxr_v2')
