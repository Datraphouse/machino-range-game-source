# "HOME DEFENDER" pump shotgun. Ref: refs/weapons2/home_defender.jpg   (mm, x forward, bore z = 0)
# Run: blender -b --python build_defender.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'defender', 'assets_hd', 'defender.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2

C0 = (0.1, 0, -0.04)
SHOTS = {'hero': ((1.3, 1.5, 0.28), C0), 'side': ((0.1, 2.1, -0.04), C0), 'rear': ((-1.1, 1.5, 0.55), C0),
         'right': ((1.3, -1.9, 0.4), C0), 'detail': ((0.55, 0.7, 0.2), (0.05, 0, 0.0))}
GROUPS = {'upper': ['Receiver', 'Barrel'], 'lower': ['Stock', 'Grip', 'Trigger', 'Safety', 'Forend'], 'attach': ['MagTube', 'Ejector', 'Shell']}
HW = 19.0
MZ = -40.0                     # magazine tube axis

def build_receiver():
    R = [(-34, 38), (150, 42), (205, 40), (205, -38), (150, -40), (60, -40), (40, -52), (-20, -52), (-34, -30)]
    r = prism('Receiver', smooth(R, 1), 'Y', -HW, HW)
    cut(r, box('c', 64, 116, HW - 4, HW + 2, 19, 27),                                   # ejection port (brass cover slides over it)
        prism('c', stadium(-8, -45, 30, 6), 'Y', -HW - 2, HW + 2))
    parts = [mat(bevel(r, 2.0, 3), M['gun'])]
    for sgn in (1, -1):
        # recessed long slot panel + brass slot window like the ref
        parts.append(mat(bevel(prism('pn', smooth([(66, 4), (176, 4), (180, 10), (180, 24), (70, 24)], 1), 'Y', *yy(sgn, HW - 0.3, HW + 0.9)), 0.5, 2), M['dark']))
        parts.append(mat(bevel(prism('pl', [(-20, -10), (60, -10), (60, -34), (-14, -34)], 'Y', *yy(sgn, HW - 0.2, HW + 0.8)), 0.4, 2), M['gun']))
        for c in ((-24, 28), (196, 30), (196, -28), (40, -44), (150, -32)):
            parts.append(screw('pin', c, 2.2, *yy(sgn, HW + 0.5, HW + 1.8), M['dark']))
        parts.append(mat(bevel(prism('swoosh', [(150, -10), (190, -6), (196, -2), (150, -4)], 'Y', *yy(sgn, HW, HW + 1.0)), 0.3, 1), M['olive']))
        parts.append(mat(bevel(box('pinb', 100, 112, *yy(sgn, HW, HW + 1.2), -26, -18), 0.3, 1), M['brass']))
    # top rail
    rail = box('rail', -10, 150, -11, 11, 40, 49)
    cut(rail, *[box('c', -6 + 9 * i, -2 + 9 * i, -13, 13, 45, 51) for i in range(17)])
    parts.append(mat(bevel(rail, 0.4, 1), M['dark']))
    # ghost-ring rear sight
    # (leftover blade-sight prism removed: it was never used and exported unscaled)
    rs = prism('rs', smooth([(-12, 48), (12, 48), (12, 58), (7, 66), (-7, 66), (-12, 58)], 1), 'X', -26, -12)
    cut(rs, box('c', -30, -8, -3.5, 3.5, 56, 70))
    parts.append(mat(bevel(rs, 0.6, 2), M['dark']))
    for sgn in (1, -1): parts.append(mat(bevel(box('dot', -12.4, -11.6, *yy(sgn, 3.6, 6.2), 60, 62.4), 0.2, 1), M['led']))
    # trigger guard
    g = prism('guard', smooth([(-6, -50), (70, -50), (66, -64), (54, -82), (4, -86), (-6, -72)], 2), 'Y', -5.5, 5.5)
    cut(g, prism('c', smooth([(2, -50), (62, -50), (52, -76), (8, -79), (2, -70)], 2), 'Y', -8, 8))
    parts.append(mat(bevel(g, 1.2, 3), M['gun']))
    return join('Receiver', parts)

def build_barrel():
    # olive top shroud over the barrel (flat sides, rounded top), muzzle steel crown
    st = [(x, 30 - 3 * (x - 200) / 330, -22, 22 - 2 * (x - 200) / 330) for x in [200 + 330 * i / 16 for i in range(17)]]
    s = loft('Barrel', st, 32, 0.45)
    cut(s, cyl('c', (0, 0), 15, 190, 540, 'X', 32))
    parts = [mat(bevel(s, 1.0, 2, 40), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('ln', [(250, 6), (520, 4), (520, 7), (250, 9)], 'Y', *yy(sgn, 19.6, 21.0)), 0.3, 1), M['olive']))
        parts.append(mat(bevel(prism('chev', [(206, -18), (300, -18), (320, -6), (206, -6)], 'Y', *yy(sgn, 20.5, 21.4)), 0.4, 1), M['olive']))
    parts.append(mat(lathe('bore', [(195, 0), (195, 15), (532, 15), (534, 17), (546, 17), (548, 14), (548, 11.5), (520, 11.5), (520, 0)], 40), M['gun']))
    # front sight blade
    fs = prism('fs', smooth([(512, 26), (530, 26), (530, 34), (524, 44), (516, 44)], 1), 'Y', -6, 6)
    cut(fs, box('c', 508, 534, -2.2, 2.2, 36, 48))
    parts.append(mat(bevel(fs, 0.4, 2), M['dark']))
    parts.append(mat(bevel(box('fsp', 519, 523, -1.4, 1.4, 34, 44), 0.2, 1), M['led']))
    return join('Barrel', parts)

def build_magtube():
    parts = [mat(lathe('MagTube', [(190, 0), (190, 15), (500, 15), (502, 16.5), (528, 16.5), (530, 14.5), (546, 14.5), (548, 12), (548, 0)], 32, (0, MZ)), M['gun'])]
    parts.append(mat(bevel(box('clamp', 470, 488, -17, 17, MZ - 6, 18), 1.0, 2), M['dark']))
    for sgn in (1, -1): parts.append(screw('cs', (479, -6), 2.2, *yy(sgn, 16.5, 18), M['steel']))
    for i in range(10):                               # knurl rings on the cap
        x = 530 + 1.6 * i
        parts.append(mat(lathe('k', [(x, 0), (x, 15.2), (x + 0.8, 15.2), (x + 0.8, 0)], 32, (0, MZ)), M['dark']))
    return join('MagTube', parts)

def build_forend():
    st = [(x, MZ + 22, MZ - 30 + 6 * ((x - 160) / 270) ** 2 * 0, 25) for x in [160 + 270 * i / 18 for i in range(19)]]
    f = loft('Forend', st, 32, 0.5)
    cut(f, cyl('c', (0, MZ), 16.5, 140, 450, 'X', 32),
        *[box('c', 200 + 17 * i, 208 + 17 * i, -30, 30, MZ - 34, MZ - 22) for i in range(13)])
    parts = [mat(bevel(f, 1.2, 2, 40), M['olive'])]
    for sgn in (1, -1):
        for i in range(13):
            parts.append(mat(bevel(box('rib', 200 + 17 * i, 208 + 17 * i, *yy(sgn, 23, 27), MZ - 18, MZ + 10), 1.4, 3), M['olive']))
        parts.append(mat(bevel(prism('lip', [(160, MZ + 16), (186, MZ + 24), (186, MZ - 30), (160, MZ - 24)], 'Y', *yy(sgn, 22, 25.5)), 1.0, 2), M['olive']))
    # action bars ride from the forend back into the receiver
    for sgn in (1, -1):
        parts.append(mat(bevel(box('bar', 100, 170, *yy(sgn, 12, 15), MZ - 2, MZ + 4), 0.4, 1), M['steel']))
    return join('Forend', parts)

def build_grip():
    G0 = Vector((-12, 0, -50)); G1 = Vector((-98, 0, -150))
    d = (G1 - G0).normalized(); f = Vector((-d.z, 0, d.x))
    if f.x < 0: f = -f
    st = []
    for i in range(17):
        k = i / 16
        st.append(((G1 - G0).length * k, 28 + 5 * sin(pi * k), -28 - 2 * k, 16 + 2 * sin(pi * k)))
    g = loft('Grip', st, 28, 0.62)
    for v in g.data.vertices:
        t, s = v.co.x, v.co.z; p = G0 + d * t + f * s; v.co.x, v.co.z = p.x, p.z
    parts = [mat(g, M['olive'])]
    for i in range(6):
        k = 0.22 + 0.11 * i; p = G0 + d * ((G1 - G0).length * k)
        for sgn in (1, -1):
            parts.append(mat(bevel(box('gt', p.x - 11, p.x + 9, *yy(sgn, 14.2, 16.4), p.z - 3.2, p.z + 3.2), 0.9, 2), M['olive2']))
    cap = G1 + f * -2
    parts.append(mat(bevel(box('gc', cap.x - 22, cap.x + 20, -16, 16, cap.z - 7, cap.z + 3), 2.0, 3), M['olive2']))
    return join('Grip', parts)

def build_stock():
    # short, deep stock: narrow wrist flaring to a tall butt (ref px 950-1090), rounded superellipse sections
    st = []
    for i in range(25):
        k = i / 24; x = -30 - 150 * k
        top = 30 - 6 * (k ** 1.2)                      # comb drops toward the butt so the eye clears it in ADS
        bot = -36 - 30 * (k ** 1.2)                    # bottom line drops
        if k < 0.18: top -= 8 * (1 - k / 0.18)         # wrist dip behind the receiver
        st.append((x, top, bot, 17 + 4 * k))
    s = loft('Stock', st, 36, 0.3)
    # through-window for the sling / thumbhole like the ref's recessed side panel
    parts = [mat(bevel(s, 1.2, 3), M['olive'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('sp', smooth([(-92, 22), (-168, 18), (-168, -52), (-100, -46)], 1), 'Y', *yy(sgn, 19.0, 22.6)), 1.0, 3), M['olive2']))
        parts.append(mat(bevel(prism('slot', smooth([(-120, -20), (-150, -24), (-150, -40), (-120, -36)], 1), 'Y', *yy(sgn, 21.8, 23.4)), 0.5, 2), M['dark']))
        for c in ((-100, 30), (-160, 12), (-160, -46)):
            parts.append(screw('ss', c, 2.0, *yy(sgn, 22.0, 23.6), M['dark']))
    parts.append(mat(bevel(prism('butt', smooth([(-176, 26), (-190, 24), (-190, -70), (-176, -68)], 1), 'Y', -22, 22), 2.0, 3), M['rubber']))
    for i in range(8):
        parts.append(mat(bevel(box('br', -193, -189, -20, 20, -64 + 12 * i, -59 + 12 * i), 0.6, 1), M['rubber']))
    return join('Stock', parts)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'defender_detail.py'), encoding='utf8').read(), globals())

def build_all():
    base_materials()
    O = {}
    O['Receiver'] = build_receiver(); O['Barrel'] = build_barrel(); O['MagTube'] = build_magtube(); O['Forend'] = build_forend(); log('front')
    O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth([(28, -50), (30, -62), (26, -72), (32, -76), (38, -66), (36, -50)], 2), 'Y', -3.2, 3.2), 0.9, 3), M['brass'])
    O['Safety'] = mat(bevel(cyl('Safety', (0, -34), 4.5, -22, 22, 'Y', 20), 0.6, 2), M['brass'])
    ej = prism('Ejector', smooth([(62, 18), (118, 18), (122, 23), (118, 28), (62, 28), (58, 23)], 1), 'Y', HW + 0.6, HW + 2.4)
    O['Ejector'] = mat(bevel(ej, 0.6, 2), M['brass'])
    O['Shell'] = join('Shell', [mat(lathe('sh', [(0, 0), (0, 10.4), (14, 10.4), (14, 9.6), (70, 9.6), (70, 0)], 24), M['red']),
                                mat(lathe('hd', [(-1, 0), (-1, 11.2), (1, 11.2), (1, 10.4), (14, 10.4), (14, 0)], 24), M['brass'])])
    O['Shell'].location = Vector((60, -90, -190))
    sg = strip_mesh([gear((0, 0), 12, 10, 8.5, 8), gear((0, 0), 4, 3.2, 1.6, 4)])
    yD = HW + 1.0
    d = [place(sg, lambda u, v: (190 - u, yD, -2 + v)),
         place(text_mesh('300 GA.22ABT', 46), lambda u, v: (138 - u, yD, 2 + v)),
         place(text_mesh('CAL 1364 OTIL', 48), lambda u, v: (138 - u, yD, -6 + v)),
         place(text_mesh('HOME DEFENDER', 70), lambda u, v: (420 - u, 21.6, -4 + v))]
    O['Decal_Receiver'] = join('Decal_Receiver', d)
    chev = strip_mesh([([(0, 0), (8, 6), (0, 12), (-3, 12), (5, 6), (-3, 0)], [(2, 6)] * 6), ([(10, 0), (18, 6), (10, 12), (7, 12), (15, 6), (7, 0)], [(12, 6)] * 6)])
    O['Decal_Stock'] = place(chev, lambda u, v: (-200 - u, 21.4, 4 + v))
    return finish(O, 'HomeDefender', dict(Decal_Receiver='Receiver', Decal_Stock='Stock'),
                  {'Trigger': (32, 0, -50), 'Safety': (0, 0, -34), 'Forend': (300, 0, MZ), 'Ejector': (96, 0, 14)})

def POST(O):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conform.py'), encoding='utf8').read(), globals())
    (lambda *a, **k: None)(O, GID, [('grip', (-122, -8, -168, -42), ['Grip']), ('body', (-312, 560, -60, 75), ['Stock', 'Receiver', 'Barrel', 'MagTube', 'Forend', 'Decal_Receiver', 'Decal_Stock', 'Ejector', 'Safety'])], log=log)
run(build_all, 'defender')
