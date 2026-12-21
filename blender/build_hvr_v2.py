# HV-50 heavy revolver, v2 remodel (HARROW method, Weapon DNA hand-cannon numbers, no reference geometry).
# Identity kept: gunmetal + bronze + olive grip, full underlug shroud, ported compensator, swing-out crane, latch.
# New anchors vs the other v2 cannons: tapered full-lug shroud with a ported bronze comp, finger-groove square-butt grip,
# stepped top strap with an adjustable rear sight.
# Run: blender -b --python build_hvr_v2.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'hvr_v2', 'assets_hv', 'hvr.glb'
_h = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_h, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_h, 'hc_common.py'), encoding='utf8').read())

BZ, CYZ, CR = 142.0, 123.0, 32.0
C0 = (0.18, 0, 0.05)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.58, 0.76, 0.2), C0), 'side': (rel(0.0, 1.1, 0.0), C0), 'rear': (rel(-0.58, 0.7, 0.26), C0),
         'right': (rel(0.62, -0.9, 0.2), C0), 'detail': (rel(0.12, 0.36, 0.08), (0.08, 0, 0.12))}
GROUPS = {'upper': ['Shroud', 'Frame', 'Decals'], 'lower': ['Grip', 'Crane'], 'attach': ['Muzzle', 'Cylinder', 'Hammer', 'Trigger', 'Latch']}
gm = gripmap((-2.0, 98.0), 18)

def materials():
    base_materials()
    M['gm'] = worn('hvr_gm', '#55575a', '#47494c', metal=0.85, rough=0.42, wear='#b9bbbd', wear_rough=0.25, edge=2.0, patch=1.0, scratch=1.1, dirt=1.3, pits=0.25, seed=181)
    M['dk'] = worn('hvr_dk', '#2a2c2e', '#232527', metal=0.7, rough=0.5, wear='#77797b', edge=1.4, patch=0.6, scratch=0.8, dirt=1.0, seed=187)
    M['bronze'] = worn('hvr_bronze', '#8a5a36', '#6c452a', metal=1.0, rough=0.33, wear='#d39a6a', edge=1.6, patch=0.6, scratch=0.8, dirt=0.9, seed=183)
    M['olive'] = worn('hvr_olive', '#545241', '#474535', rough=0.7, wear='#8c8a78', wear_metal=0.1, edge=1.0, patch=0.6, scratch=0.4, dirt=1.1, grain=0.2, seed=185)
    M['cyl'] = worn('hvr_cyl', '#4b4d50', '#3e4043', metal=0.95, rough=0.3, wear='#c9cbcd', wear_rough=0.2, edge=2.6, patch=0.8, scratch=1.0, dirt=0.9, seed=189)

def build_frame():
    F = [(-26, 130), (-16, 156, 1), (6, 166, 1), (40, 168, 1), (166, 168, 1), (176, 162), (176, 100), (162, 88, 1), (60, 82, 1), (24, 88), (-2, 96), (-20, 110)]
    f = prism('Frame', smooth(F, 2), 'Y', -16.5, 16.5)
    cut(f, box('c', 58, 154, -40, 40, 89, 157), prism('c', [(-14, 150), (14, 150), (14, 172), (-14, 172)], 'Y', -5, 5),
        prism('c', [(-30, 138), (-6, 162), (-30, 162)], 'Y', -20, 20))
    parts = [mat(bevel(f, 2.4, 3), M['gm'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('sp', [(4, 100), (54, 96), (54, 152), (16, 154), (2, 136)], 'Y', *yy(sgn, 16.2, 17.8)), 0.6, 2), M['dk']))
        for c in ((12, 106), (12, 144), (46, 104)):
            parts.append(screw('fs', c, 2.4, *yy(sgn, 17.4, 18.8), M['bronze']))
    rs = prism('rs', smooth([(-8, 166), (30, 166), (30, 176, 1), (20, 182, 1), (-8, 182, 1)], 1), 'Y', -11, 11)    # adjustable rear sight
    cut(rs, box('c', -12, 34, -2.6, 2.6, 176, 186))
    parts.append(mat(bevel(rs, 0.6, 2), M['dk']))
    parts.append(mat(cyl('rsk', (10, 175), 2.4, 10.5, 13.5, 'Y', 16), M['bronze']))
    parts.append(mat(bevel(box('strap', 30, 166, -7, 7, 167, 171), 0.8, 2), M['dk']))
    parts.append(mat(lathe('shield', [(50, 0), (50, 35), (58, 35), (58, 0)], 40, (0, CYZ)), M['dk']))
    return join('Frame', parts)

def build_shroud():
    S = [(166, 168, 1), (424, 166, 1), (432, 160), (432, 104), (420, 96, 1), (180, 90, 1), (166, 96)]
    s = prism('Shroud', smooth(S, 2), 'Y', -15, 15)
    cut(s, cyl('c', (0, BZ), 9, 150, 450, 'X', 32), cyl('c', (0, 104), 5.2, 160, 300, 'X', 20))
    for v in s.data.vertices:                                   # tapered toward the muzzle, crowned top
        k = 1.0 - 0.14 * max(0.0, (v.co.x - 190) / 242); v.co.y *= k
        if v.co.z > 156: v.co.y *= 1.0 - 0.3 * min(1.0, (v.co.z - 156) / 12)
    parts = [mat(bevel(s, 2.0, 3, 40), M['gm'])]
    rib = box('rib', 168, 426, -6, 6, 166, 171)
    cut(rib, *[box('c', 176 + 12 * i, 182 + 12 * i, -8, 8, 169, 174) for i in range(21)])
    parts.append(mat(bevel(rib, 0.4, 1), M['dk']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('fl', [(200, 120), (398, 122), (398, 132), (200, 132)], 'Y', *yy(sgn, 13.6, 15.4)), 0.6, 2), M['dk']))   # flat flute insert
        parts.append(screw('ss', (184, 112), 2.4, *yy(sgn, 14.0, 16.2), M['bronze']))
    parts.append(mat(lathe('rod', [(296, 0), (296, 4.6), (326, 4.6), (328, 0)], 20, (0, 104)), M['steel']))
    parts.append(mat(bevel(prism('front', smooth([(406, 170), (426, 170), (426, 184, 1), (416, 186, 1)], 1), 'Y', -2.2, 2.2), 0.4, 2), M['dk']))
    parts.append(mat(cyl('fsi', (420, 181), 1.3, -2.4, 2.4, 'Y', 12), M['red']))
    return join('Shroud', parts)

def build_muzzle():
    m = prism('Muzzle', smooth([(432, 160, 1), (476, 160, 1), (480, 154), (480, 112), (476, 104, 1), (432, 104, 1)], 1), 'Y', -14, 14)
    cs = [cyl('c', (0, BZ), 9.5, 420, 490, 'X', 32)]
    for i in range(3):
        cs.append(box('c', 440 + 12 * i, 447 + 12 * i, -20, 20, BZ - 7, BZ + 7))       # side ports
        cs.append(box('c', 440 + 12 * i, 447 + 12 * i, -5, 5, BZ + 6, 170))            # top ports
    cut(m, *cs)
    return mat(bevel(m, 1.2, 3), M['bronze'])

def build_crane():
    c = prism('Crane', smooth([(56, 94), (156, 94), (160, 100), (156, 106), (56, 106)], 1), 'Y', -12, 12)
    parts = [mat(bevel(c, 0.8, 2), M['dk'])]
    parts.append(mat(cyl('pin', (0, 98), 4.5, 52, 162, 'X', 16), M['steel']))
    return join('Crane', parts)

def build_all():
    materials()
    O = {}
    O['Frame'] = join('Frame', [build_frame(), hc_guard(40, 132, 86, 40, M['gm'])]); O['Shroud'] = build_shroud(); O['Muzzle'] = build_muzzle(); O['Crane'] = build_crane()
    O['Grip'] = hc_grip(gm, L=134, hw=17, body=M['olive'], panel=None, style='square', grooves=2)
    O['Cylinder'] = hc_cylinder(CYZ, CR, 62, 152, 'flute', M['cyl'])
    O['Hammer'] = hc_hammer(0, 128, M['cyl'], 1.0)
    O['Trigger'] = hc_trigger(70, 84, M['cyl'])
    O['Latch'] = mat(bevel(prism('Latch', smooth([(18, 114), (46, 112), (48, 124), (20, 126)], 1), 'Y', -21, -16.5), 0.6, 2), M['bronze'])
    d = hc_side_text('HV-50', 40, 30, 126, 17.95) + hc_side_text('.500 HEAVY // 6', 64, 310, 126, 15.55)
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'HeavyRevolverHV', dict(Decals='Shroud'),
                  {'Cylinder': Vector((0, 0, CYZ)), 'Hammer': Vector((0, 0, 128)), 'Trigger': Vector((70, 0, 84)), 'Latch': Vector((32, -18, 119))})

run(build_all, 'hvr_v2')
