# FIRST RESPONSE energy pulse hand cannon, v2 remodel (HARROW method, Weapon DNA hand-cannon numbers, no reference geometry).
# Identity kept: revolving energy-cell cylinder, perforated pulse barrel, cyan glow, under-barrel module with a screen.
# Shape logic: bulbous-tech lofted top housing ("Slide") over a hard frame; surface: clean white ceramic + charcoal + cyan accents.
# Run: blender -b --python build_response_v2.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'response_v2', 'assets_rs', 'response.glb'
_h = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_h, 'gun2_common.py'), encoding='utf8').read())
exec(open(os.path.join(_h, 'hc_common.py'), encoding='utf8').read())

BZ, CYZ, CR = 140.0, 117.0, 30.0
C0 = (0.16, 0, 0.05)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.55, 0.72, 0.2), C0), 'side': (rel(0.0, 1.0, 0.0), C0), 'rear': (rel(-0.55, 0.66, 0.26), C0),
         'right': (rel(0.6, -0.86, 0.2), C0), 'detail': (rel(0.12, 0.36, 0.08), (0.08, 0, 0.12))}
GROUPS = {'upper': ['Slide', 'Barrel', 'Module'], 'lower': ['Frame', 'Grip', 'Trigger', 'Latch'], 'attach': ['Cylinder', 'Cell']}
gm = gripmap((-4.0, 98.0), 19)

def materials():
    base_materials()
    M['white'] = worn('rs_white', '#d8dbd6', '#c4c8c2', rough=0.38, wear='#8e9296', wear_metal=1.0, wear_rough=0.3, edge=0.8, patch=0.3, scratch=0.4, dirt=0.35, seed=71)
    M['char'] = worn('rs_char', '#25272a', '#1c1e20', rough=0.55, wear='#6a6d70', wear_metal=0.4, wear_rough=0.45, edge=0.9, patch=0.3, scratch=0.5, dirt=0.5, grain=0.04, seed=72)
    M['teal'] = worn('rs_teal', '#2f7f7a', '#286c68', metal=0.3, rough=0.4, wear='#9fd6d0', edge=0.8, patch=0.3, scratch=0.4, dirt=0.4, seed=73)

def build_frame():
    F = [(-22, 128), (-14, 148, 1), (172, 148, 1), (176, 140), (176, 100), (162, 88, 1), (60, 82, 1), (22, 88), (-2, 96), (-18, 110)]
    f = prism('Frame', smooth(F, 2), 'Y', -15, 15)
    cut(f, box('c', 58, 152, -40, 40, 88, 152))
    parts = [mat(bevel(f, 2.0, 3), M['char'])]
    parts.append(hc_guard(40, 132, 86, 42, M['char'], 'guard'))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('sp', [(4, 100), (54, 98), (54, 144), (8, 144), (2, 130)], 'Y', *yy(sgn, 14.6, 16.4)), 0.8, 3), M['white']))
        parts.append(mat(bevel(box('tl', 156, 172, *yy(sgn, 14.6, 16.0), 104, 140), 0.5, 2), M['teal']))
    parts.append(mat(lathe('shield', [(50, 0), (50, 32), (58, 32), (58, 0)], 40, (0, CYZ)), M['char']))
    return join('Frame', parts)

def build_slide():
    st = []
    for i in range(20):
        x = -22 + 322 * i / 19; k = (x + 22) / 322
        st.append((x, 178 - 9 * k - (6 * (1 - (x + 22) / 20) if x < -2 else 0), 146, 17.5 - 3.0 * k))
    s = loft('Slide', st, 32, 0.45)
    cut(s, *[box('c', 190 + 22 * i, 202 + 22 * i, -30, 30, 160, 170) for i in range(4)],     # heat vents
        prism('c', [(-12, 150), (14, 150), (14, 184), (-12, 184)], 'Y', -5, 5))               # hammer slot
    parts = [mat(bevel(s, 1.2, 2), M['white'])]
    parts.append(mat(bevel(box('top', 0, 292, -5, 5, 174, 178), 0.8, 2), M['char']))
    rs = box('rs', -2, 18, -9, 9, 175, 184); cut(rs, box('c', -6, 22, -2.2, 2.2, 179, 188))
    parts.append(mat(bevel(rs, 0.5, 2), M['char']))
    fs = prism('fs', smooth([(274, 168), (292, 168), (292, 182, 1), (282, 184, 1)], 1), 'Y', -2.0, 2.0)
    parts.append(mat(bevel(fs, 0.4, 2), M['char']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('stripe', [(20, 160), (250, 157), (250, 161), (20, 164)], 'Y', *yy(sgn, 16.6 - 0.0, 17.8)), 0.3, 1), M['teal']))
    return join('Slide', parts)

def build_barrel():
    b = lathe('Barrel', [(290, 0), (290, 15), (300, 15), (300, 13.5), (404, 13.5), (408, 15.5), (420, 15.5), (424, 12), (424, 0)], 40, (0, BZ))
    cs = [cyl('c', (0, BZ), 8, 280, 440, 'X', 32)]
    for i in range(7):                                    # perforations, staggered rows
        x = 312 + 13 * i
        for j in range(6):
            a = (j + 0.5 * (i % 2)) * pi / 3
            c = cyl('c', (0, 0), 3.0, 0, 30, 'Z', 12)
            for v in c.data.vertices:
                y, z = v.co.y, v.co.z
                v.co.x += x; v.co.y, v.co.z = y * cos(a) - z * sin(a), BZ + y * sin(a) + z * cos(a)
            cs.append(c)
    cut(b, *cs)
    parts = [mat(bevel(b, 0.4, 1), M['char'])]
    parts.append(mat(lathe('liner', [(300, 0), (300, 9.6), (404, 9.6), (404, 0)], 24, (0, BZ)), M['cyan']))
    return join('Barrel', parts)

def build_module():
    st = [(x, 128, 92 + 8 * max(0, (x - 250) / 50) ** 2, 13.5) for x in [164 + 136 * i / 12 for i in range(13)]]
    m = loft('Module', st, 28, 0.5)
    parts = [mat(bevel(m, 0.8, 2), M['white'])]
    parts.append(mat(bevel(box('scr', 196, 246, 13.4, 14.4, 102, 118), 0.4, 2), M['char']))
    parts.append(mat(box('GlowScreen', 200, 242, 14.3, 14.6, 105, 115), M['cyan']))
    for x in (182, 270):
        parts.append(mat(bevel(box('band', x, x + 8, -14.5, 14.5, 90, 130), 0.8, 2), M['char']))
    return join('Module', parts)

def build_all():
    materials()
    O = {}
    O['Frame'] = build_frame(); O['Slide'] = build_slide(); O['Barrel'] = build_barrel(); O['Module'] = build_module()
    O['Grip'] = hc_grip(gm, L=128, hw=16, body=M['char'], panel=M['white'], style='square')
    O['Cylinder'] = join('Cylinder', [hc_cylinder(CYZ, CR, 62, 150, 'cells', M['white']), mat(lathe('core', [(150, 0), (150, 7), (156, 5), (158, 0)], 24, (0, CYZ)), M['cyan'])])
    O['Cell'] = mat(lathe('Cell', [(0, 0), (0, 6.5), (40, 6.5), (44, 4), (44, 0)], 16, (0, 0)), M['cyan'])
    O['Trigger'] = hc_trigger(70, 84, M['char'])
    O['Latch'] = mat(bevel(prism('Latch', smooth([(-10, 132), (14, 128), (18, 136), (-6, 142)], 1), 'Y', -19, -14.5), 0.6, 2), M['teal'])
    d = hc_side_text('FIRST RESPONSE', 56, 132, 152, 17.95) + hc_side_text('PULSE // 6-CELL', 40, 26, 122, 16.55)
    O['Decal_Slide'] = mat(join('Decal_Slide', d), M['decal'])
    O['Cell'].location = Vector((0, 0, 0))
    return finish(O, 'FirstResponse', dict(Decal_Slide='Slide'),
                  {'Cylinder': Vector((0, 0, CYZ)), 'Trigger': Vector((70, 0, 84)), 'Latch': Vector((4, -17, 135))})

run(build_all, 'response_v2')
