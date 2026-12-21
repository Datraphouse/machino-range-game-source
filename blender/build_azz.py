# AZAZEL - void heavy grenade launcher (Legendary Grade). Ref: Legendary Grade/Azazel ref.jpg (sheet titled "Asmodeus", matches
# Azazel.jpg). Left profile crop 405,160,1220,395 at x1.3 (refs/leg/azz_grid.png). Muzzle px 8, bore y 105, ~1040 px -> ~1200 mm.
# Identity: crimson-rust etched body + weathered gunmetal; open box muzzle device with a spiked top; long wedge top shroud with
# engraved runes; exposed void core (purple coil stack behind a lattice cage); ram-skull medallion; receiver with two glowing
# purple windows + ASMOD-GL-79 plate; long under rail + low foregrip bar with a down grip; TWIN side-by-side drum magazines;
# swept pistol grip; skeleton stock (top bar + diagonal strut) with a hooked butt; red reflex sight.
import os
GID, ASSETS, GLB = 'azz', 'assets_leg_azz', 'azz.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 105, 1.15
C0 = (-0.58, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 3.2, 0.0), C0), 'hero': (rel(1.4, 1.9, 0.5), C0),
         'q_front_hi': (rel(1.6, 1.4, 1.1), C0), 'q_rear_hi': (rel(-1.7, 1.3, 1.2), C0),
         'q_front_low': (rel(1.5, -1.6, -0.6), C0), 'q_rear_right': (rel(-1.5, -1.8, 0.5), C0),
         'front': (rel(3.2, 0.0, 0.0), C0), 'rear': (rel(-3.2, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 3.2), C0), 'under': (rel(0.0, 0.002, -3.2), C0)}
GROUPS = {'upper': ['Muzzle', 'Shroud', 'Core', 'Receiver', 'Sight', 'Decals'], 'lower': ['Rail', 'Fore', 'Grip', 'Stock'],
          'attach': ['Drum', 'Trigger']}

def materials():
    base_materials()
    shiny('azz', body='#6e2622', dark='#2a2b2f', trim='#8c9096', seed=7300, rough=0.34)
    M['crim'] = M['body']
    M['gun2'] = worn('azz_gun2', '#3e4248', '#33373c', metal=1.0, rough=0.3, wear='#c0c4c8', wear_rough=0.14, edge=1.0, patch=0.4, scratch=0.5, dirt=0.5, rust=0.1, seed=7310)
    energy('void', '#b048ff', 10.0); energy('voidc', '#f0b8ff', 15.0)
    M['decal'] = simple('azz_decal', '#d0ccc4', rough=0.6)

def runes(sgn, y, x0, x1, z0, z1, seed):
    """engraved rune band: a line of small raised glyph slivers between two rails"""
    import random; R = random.Random(seed); out = [kplate([(x0, z0), (x1, z0), (x1, z0 + 2), (x0, z0 + 2)], sgn, y, 0.6, M['gm'], ch=0, bev=0.15),
                                                   kplate([(x0, z1 - 2), (x1, z1 - 2), (x1, z1), (x0, z1)], sgn, y, 0.6, M['gm'], ch=0, bev=0.15)]
    x = x0 + 6
    while x < x1 - 10:
        w = R.choice((3, 4, 8)); h0, h1 = z0 + 4, z1 - 4
        if R.random() < 0.5: out.append(kplate([(x, h0), (x + 3, h0), (x + w + 3, h1), (x + w, h1)], sgn, y, 0.5, M['gm'], ch=0, bev=0.12))
        else: out.append(kplate([(x, (h0 + h1) / 2 - 1.5), (x + w + 4, (h0 + h1) / 2 - 1.5), (x + w + 4, (h0 + h1) / 2 + 1.5), (x, (h0 + h1) / 2 + 1.5)], sgn, y, 0.5, M['gm'], ch=0, bev=0.12))
        x += w + R.randint(8, 16)
    return out

def build_muzzle():
    m = tprism('Muzzle', cp([(8, 88), (110, 84), (130, 80), (126, 92), (110, 96), (110, 124), (8, 126)], 4), 22.0, top=10, bot=10, ends=4)
    through(m, [(30, 97), (100, 97), (100, 114), (30, 114)], ch=3)
    cut(m, cyl('bore', (0, Z(105)), 15.0, X(-5), X(30), 'X', 20))
    parts = [mat(bevel(m, 0.6, 1), M['gun2'])]
    for sgn in (1, -1): parts.append(kplate([(14, 90), (104, 88), (104, 94), (14, 95)], sgn, 22.0, 1.6, M['crim'], ch=1))
    return join('Muzzle', parts)

def build_shroud():
    st = [(X(100), Z(84), Z(100), 18.0, 5, 2), (X(300), Z(68), Z(100), 22.0, 12, 2), (X(530), Z(56), Z(100), 25.0, 15, 3), (X(560), Z(56), Z(100), 25.0, 15, 3)]
    s = oloft('Shroud', st, crown=0.72)
    parts = [mat(bevel(s, 0.6, 1), M['crim'])]
    low = oloft('low', [(X(110), Z(100), Z(142), 20.0, 4, 11), (X(560), Z(100), Z(142), 22.0, 4, 11)], crown=0.95)
    pocket(low, [(130, 106), (270, 106), (270, 118), (130, 118)], 22.0, depth=2.6, ch=2)
    through(low, [(288, 92), (440, 92), (440, 134), (288, 134)], ch=6)      # core window
    parts.append(mat(bevel(low, 0.6, 1), M['crim']))
    for sgn in (1, -1):
        parts += runes(sgn, 19.6, 330, 520, 70, 86, 5 + sgn)
        parts.append(kplate([(200, 84), (300, 74), (300, 80), (200, 90)], sgn, 20.6, 1.0, M['gm'], ch=0, bev=0.2))
        parts.append(kplate([(450, 104), (520, 100), (540, 112), (520, 126), (450, 124)], sgn, 22.0, 1.8, M['gm'], ch=2))    # arrow plate
        for k in range(6): parts.append(kpin((150 + 70 * k, 138), sgn, 22.0, 1.8, M['bare']))
    return belt(join('Shroud', parts), Z(118), Z(122), 3.0)

def build_core():
    parts = [mat(lathe('core', [(X(290), 0), (X(290), 12), (X(440), 12), (X(440), 0)], 12, (0, Z(112))), M['an'])]
    for k in range(6):
        x = 335 + 16 * k
        parts.append(mat(lathe('coil', [(X(x), 12), (X(x), 19), (X(x + 7), 19), (X(x + 7), 12)], 16, (0, Z(112))), M['gun2']))
    for sgn in (1, -1):                                                       # lattice cage (diamond grid)
        cage = tprism('cage', cp([(284, 112), (300, 94), (330, 92), (334, 132), (300, 130)], 2), 1.2, top=0, bot=0, ends=0, yc=sgn * 21.0)
        for i in range(3):
            for j in range(2):
                through(cage, [(300 + 9 * i, 104 + 12 * j), (304 + 9 * i, 100 + 12 * j), (308 + 9 * i, 104 + 12 * j), (304 + 9 * i, 108 + 12 * j)], ch=0)
        parts.append(mat(bevel(cage, 0.2, 1), M['crim']))
    return join('Core', parts)

def build_receiver():
    st = [(X(560), Z(52), Z(170), 27.0, 16, 13), (X(820), Z(48), Z(170), 27.0, 16, 13), (X(840), Z(60), Z(150), 25.0, 14, 11), (X(1000), Z(70), Z(128), 22.0, 12, 9)]
    r = oloft('Receiver', st, crown=0.78)
    through(r, [(628, 84), (708, 84), (708, 108), (628, 108)], ch=3)
    through(r, [(628, 122), (708, 122), (708, 162), (628, 162)], ch=3)
    for k in range(3): pocket(r, [(840 + 50 * k, 88), (880 + 50 * k, 88), (880 + 50 * k, 100), (840 + 50 * k, 100)], 25.0, depth=2.2, ch=2)
    parts = [mat(bevel(r, 0.6, 1), M['crim'])]
    rail = tprism('rail', cp([(560, 44), (820, 40), (820, 50), (560, 54)], 2), 12.0, top=3, bot=0, ends=2)
    for k in range(14): cut(rail, box('t', X(570 + 18 * k + 8), X(570 + 18 * k), -15, 15, Z(47), Z(38)))
    parts.append(mat(bevel(rail, 0.3, 1), M['gm']))
    for sgn in (1, -1):
        # ram-skull medallion: shield + curled horns + snout
        parts.append(kplate([(566, 84), (612, 84), (616, 120), (590, 152), (564, 120)], sgn, 27.0, 3.0, M['crim'], ch=5, rim=3, depth=1.4))
        for hx in (570, 606):
            parts.append(mat(bevel(cyl('horn', P(hx, 100), 9.0, *sorted((sgn * 28.6, sgn * 31.4)), 'Y', 12), 0.5, 1), M['gun2']))
        parts.append(kplate([(584, 104), (594, 104), (596, 142), (582, 142)], sgn, 28.6, 2.0, M['gun2'], ch=2))
        parts.append(kplate([(720, 118), (800, 118), (800, 142), (720, 142)], sgn, 27.0, 1.6, M['gm'], ch=2))   # ASMOD plate
        parts.append(kplate([(720, 150), (820, 150), (820, 168), (720, 168)], sgn, 27.0, 2.2, M['gun2'], ch=3))
        parts += runes(sgn, 20.8, 850, 990, 86, 100, 9 + sgn)
        parts.append(mat(bevel(cyl('bolt', P(790, 112), 5.0, *sorted((sgn * 27, sgn * 36)), 'Y', 10), 0.4, 1), M['bare']))
        for x, y in ((622, 60), (812, 60), (622, 166), (812, 166)): parts.append(kpin((x, y), sgn, 27.0, 2.2, M['bare']))
    for k in range(4):
        for zc, rr in ((104, 15), (142, 17)):
            parts.append(mat(lathe('rc', [(X(640 + 18 * k), rr), (X(640 + 18 * k), rr + 5), (X(648 + 18 * k), rr + 5), (X(648 + 18 * k), rr)], 16, (0, Z(zc))), M['gun2']))
    return belt(join('Receiver', parts), Z(140), Z(144), 3.0)

def build_rail():
    r = oloft('Rail', [(X(110), Z(146), Z(166), 13.0, 7, 7), (X(600), Z(146), Z(166), 13.0, 7, 7)], crown=0.9)
    for k in range(10): pocket(r, [(140 + 44 * k, 150), (166 + 44 * k, 150), (166 + 44 * k, 162), (140 + 44 * k, 162)], 13.0, depth=2.0, ch=1)
    return mat(bevel(r, 0.5, 1), M['gun2'])

def build_fore():
    f = tprism('Fore', cp([(395, 180), (600, 178), (600, 206), (395, 208)], 4), 18.0, top=9, bot=9, ends=4)
    for k in range(4): pocket(f, [(410 + 44 * k, 186), (440 + 44 * k, 186), (440 + 44 * k, 200), (410 + 44 * k, 200)], 18.0, depth=2.2, ch=2)
    parts = [mat(bevel(f, 0.5, 1), M['gun2'])]
    v = tprism('vg', cp([(560, 204), (594, 204), (590, 250), (572, 254), (566, 230)], 4), 14.0, top=3, bot=4, ends=4)
    parts.append(mat(bevel(v, 0.5, 1), M['crim']))
    for x in (440, 540):
        parts.append(mat(bevel(box('hang', X(x + 12), X(x), -10, 10, Z(178), Z(164)), 0.6, 1), M['crim']))
    return join('Fore', parts)

def build_drum():
    parts = []
    for sgn in (1, -1):
        d = lathe('d', [(-30, 0), (-30, 52), (-26, 56), (26, 56), (30, 52), (30, 0)], 16, (0, 0))
        for v in d.data.vertices: x, y, z = v.co.x, v.co.y, v.co.z; v.co.x, v.co.y, v.co.z = X(668) + y, sgn * 38 + x, Z(250) + z
        parts.append(mat(bevel(d, 0.6, 1), M['gun2']))
        cap = cyl('cap', P(668, 250), 42.0, *sorted((sgn * 68, sgn * 71)), 'Y', 16)
        for a in range(4):
            c, s_ = cos(a * pi / 2 + pi / 4), sin(a * pi / 2 + pi / 4)
            cut(cap, _flat_prism('c', [(X(668) + c * 14 - s_ * 6, Z(250) + s_ * 14 + c * 6), (X(668) + c * 34 - s_ * 6, Z(250) + s_ * 34 + c * 6),
                                         (X(668) + c * 34 + s_ * 6, Z(250) + s_ * 34 - c * 6), (X(668) + c * 14 + s_ * 6, Z(250) + s_ * 14 - c * 6)], 'Y', -80, 80))
        parts.append(mat(bevel(cap, 0.5, 1), M['an']))
        parts.append(mat(bevel(cyl('hub', P(668, 250), 10.0, *sorted((sgn * 68, sgn * 74)), 'Y', 12), 0.6, 1), M['bare']))
        for k in range(3):
            parts.append(mat(lathe('rib', [(-30 + 22 * k, 0), (-30 + 22 * k, 57.4), (-26 + 22 * k, 57.4), (-26 + 22 * k, 0)], 16, (0, 0)), M['crim']))
            o = parts[-1]
            for v in o.data.vertices: x, y, z = v.co.x, v.co.y, v.co.z; v.co.x, v.co.y, v.co.z = X(668) + y, sgn * 38 + x, Z(250) + z
    hub = tprism('feed', cp([(618, 168), (718, 168), (718, 200), (618, 200)], 4), 30.0, top=8, bot=6, ends=3)
    parts.append(mat(bevel(hub, 0.5, 1), M['gun2']))
    return join('Drum', parts)

def build_grip():
    g = tprism('Grip', cp([(742, 168), (800, 168), (806, 180), (796, 262), (768, 266), (760, 230), (744, 196)], 6), 15.0, top=7, bot=9, ends=6)
    for k in range(4): pocket(g, [(770, 196 + 16 * k), (792, 194 + 16 * k), (790, 202 + 16 * k), (768, 204 + 16 * k)], 15.0, depth=1.6, ch=1)
    guard = tprism('guard', cp([(716, 168), (744, 168), (744, 200), (736, 200), (736, 176), (716, 176)], 2), 6.0, top=1, bot=1, ends=1)
    return join('Grip', [mat(bevel(g, 0.5, 1), M['crim']), mat(bevel(guard, 0.3, 1), M['gun2'])])

def build_stock():
    parts = []
    top = oloft('Stock', [(X(820), Z(82), Z(124), 22.0, 13, 9), (X(1000), Z(80), Z(120), 20.0, 13, 9)], crown=0.8)
    pocket(top, [(840, 96), (990, 94), (990, 110), (840, 112)], 22.0, depth=2.4, ch=2)
    parts.append(mat(bevel(top, 0.5, 1), M['gun2']))
    strut = tprism('strut', cp([(800, 200), (820, 206), (1004, 172), (1004, 158)], 3), 10.0, top=3, bot=3, ends=2)
    parts.append(mat(bevel(strut, 0.4, 1), M['gun2']))
    butt = tprism('butt', cp([(996, 74), (1022, 62), (1040, 60), (1030, 74), (1030, 210), (1004, 214), (996, 200)], 4), 22.0, top=10, bot=10, ends=4)
    parts.append(mat(bevel(butt, 0.5, 1), M['rub']))
    for sgn in (1, -1): parts.append(kplate([(860, 128), (990, 126), (990, 136), (860, 138)], sgn, 8.0, 2.0, M['crim'], ch=1))
    return join('Stock', parts)

def build_sight():
    s = tprism('Sight', cp([(630, 52), (700, 52), (700, 40), (676, 40), (668, 10), (650, 4), (640, 10), (636, 40), (630, 40)], 3), 12.0, top=3, bot=0, ends=2)
    through(s, [(644, 14), (664, 14), (668, 36), (640, 36)], ch=3)
    return mat(bevel(s, 0.4, 1), M['crim'])

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Shroud'] = build_shroud(); O['Core'] = build_core(); O['Receiver'] = build_receiver(); log('upper')
    O['Rail'] = build_rail(); O['Fore'] = build_fore(); O['Drum'] = build_drum(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); O['Sight'] = build_sight()
    a = []
    for sgn in (1, -1):
        a += arcs(X(300), X(436), Z(96), Z(128), sgn * 17.0, M['void'], n=4, seed=7 + (sgn > 0))
        a += arcs(X(632), X(704), Z(126), Z(158), sgn * 24.0, M['void'], n=3, seed=17 + (sgn > 0))
    O['GlowArcs'] = join('GlowArcs', a)
    O['GlowCore'] = join('GlowCore', [mat(lathe('gc', [(X(292), 0), (X(292), 13), (X(438), 13), (X(438), 0)], 12, (0, Z(112))), M['void'])] +
                         [mat(lathe('w', [(X(706), 0), (X(706), 14), (X(630), 14), (X(630), 0)], 12, (0, Z(104))), M['void']), mat(lathe('w2', [(X(706), 0), (X(706), 16), (X(630), 16), (X(630), 0)], 12, (0, Z(142))), M['void'])])
    O['GlowSight'] = mat(box('GlowSight', X(656) - 0.4, X(656) + 0.4, -9, 9, Z(34), Z(16)), M['voidc'])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(728, 172), (736, 172), (738, 186), (732, 194), (728, 192), (730, 182)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('ASMOD-GL-79  UNIT: S-OLY', 70), lambda u, v, s=sgn: ((X(724) if s > 0 else X(796)) - s * u, s * 28.8, Z(134) + v)))
        d.append(place(text_mesh('AZAZEL', 40), lambda u, v, s=sgn: ((X(850) if s > 0 else X(890)) - s * u, s * 25.6, Z(118) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Azazel', dict(Decals='Receiver', GlowArcs='Shroud', GlowCore='Shroud', GlowSight='Sight'),
                  {'Trigger': P3(730, 172), 'Drum': P3(668, 200)})

for _f in ('rdrum_kit.py', 'rd_azz.py'): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), _f), encoding='utf8').read())
run(build_all, 'azz')
