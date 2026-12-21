# DA BLASTOO (Blastoo'd) - scrap-built box blaster (Legendary Grade). Ref: Legendary Grade/Blastoo'd ref.jpg, right profile crop
# 68,45,800,335 at x1.4 (refs/leg/bls_grid.png). Muzzle px 8, bore y 105, ~1000 px -> ~1000 mm.
# Identity: rusted riveted steel box body in two stacked tubes (charred muzzle opening above, speaker grille + lens below),
# twine rope lashings with knots, dangling dog tags, "DA BLASTOO" plate + red/yellow/blue stripe, copper coil ring with hose
# clamps and brass fittings, soda bottle caps nailed on, ribbed bellows mag + block, reclaimed hickory wood stock with a steel
# butt plate, waffle-knurled wood pistol grip, little floating cyan holo sight. FX: holo frame + coil glow copper-orange.
import os, random
GID, ASSETS, GLB = 'bls', 'assets_leg_bls', 'bls.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 8, 105, 1.0
C0 = (-0.5, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.8, 0.0), C0), 'hero': (rel(1.3, 1.7, 0.5), C0),
         'q_front_hi': (rel(1.4, 1.2, 1.0), C0), 'q_rear_hi': (rel(-1.5, 1.1, 1.0), C0),
         'q_front_low': (rel(1.3, -1.4, -0.5), C0), 'q_rear_right': (rel(-1.3, -1.6, 0.4), C0),
         'front': (rel(2.8, 0.0, 0.0), C0), 'rear': (rel(-2.8, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.8), C0), 'under': (rel(0.0, 0.002, -2.8), C0)}
GROUPS = {'upper': ['Body', 'Rope', 'Tags', 'Caps', 'Decals', 'Sight'], 'lower': ['Coil', 'Stock', 'Grip'], 'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    shiny('bls', body='#8a8a86', dark='#3a332c', trim='#a6a8aa', seed=7500, rough=0.4)
    M['rsteel'] = worn('bls_rsteel', '#7a7670', '#6a4a34', metal=0.95, rough=0.42, wear='#c8c8c4', wear_rough=0.2, edge=1.4, patch=1.0, scratch=0.9, dirt=0.9, rust=1.0, pits=0.9, gouge=0.6, seed=7510)
    M['char'] = worn('bls_char', '#3a3430', '#26221f', metal=0.6, rough=0.6, wear='#6a6058', edge=1.2, patch=0.9, dirt=1.0, rust=0.8, seed=7511)
    M['wood'] = worn('bls_wood', '#5e3a22', '#7a5032', metal=0.0, rough=0.55, wear='#a87850', wear_metal=0.0, wear_rough=0.45, edge=1.4, patch=0.8, scratch=0.8, dirt=0.7, grain=0.25, seed=7512)
    M['twine'] = worn('bls_twine', '#a8875a', '#8a6c44', metal=0.0, rough=0.85, wear='#c8a878', wear_metal=0.0, wear_rough=0.8, edge=0.6, patch=0.6, dirt=0.6, grain=0.3, seed=7513)
    M['tag'] = simple('bls_tag', '#c8cacc', metal=1.0, rough=0.22)
    M['capr'] = simple('bls_capr', '#b02a2a', metal=0.8, rough=0.3); M['capb'] = simple('bls_capb', '#2c5aa8', metal=0.8, rough=0.3)
    M['stY'] = simple('bls_sy', '#d8b030', rough=0.5); M['stR'] = simple('bls_sr', '#b03028', rough=0.5); M['stB'] = simple('bls_sb', '#3a6aa8', rough=0.5)
    energy('cy', '#40f0e0', 8.0); energy('cu', '#ff9040', 2.5)
    M['decal'] = simple('bls_decal', '#2a2622', rough=0.6); M['plate'] = simple('bls_plate', '#d8d0bc', rough=0.55)

def rope_band(x, z0, z1, hw, sgn_knot=1, w=14):
    """twine lashing: 3 thick rope loops around the box section (rounded-rect path) + a knot lump"""
    out = []; zt, zb = Z(z0) + 4.5, Z(z1) - 4.5; Y = hw + 4.0
    for k in range(3):
        xx = X(x) - k * 5.0; c = 7.0
        pts = [Vector((xx, Y - c, zt)), Vector((xx, Y, zt - c)), Vector((xx + 0.8, Y, zb + c)), Vector((xx, Y - c, zb)), Vector((xx, -Y + c, zb)),
               Vector((xx + 0.8, -Y, zb + c)), Vector((xx, -Y, zt - c)), Vector((xx, -Y + c, zt)), Vector((xx, Y - c, zt))]
        out.append(tube_path('wrap', pts, 3.2, M['twine'], 6))
    kz = (zt + zb) / 2 + 12
    out.append(mat(bevel(cyl('knot', (X(x) - 5, kz), 8.0, *sorted((sgn_knot * (Y - 2), sgn_knot * (Y + 7))), 'Y', 8), 2.5, 1), M['twine']))
    out.append(tube_path('tail', [Vector((X(x) - 5, sgn_knot * (Y + 3), kz)), Vector((X(x) - 2, sgn_knot * (Y + 4), kz - 22)), Vector((X(x) - 8, sgn_knot * (Y + 3), kz - 40))], 2.6, M['twine'], 6))
    return out

def build_body():
    up = oloft('Body', [(X(8), Z(62), Z(140), 34.0, 22, 2), (X(600), Z(62), Z(140), 34.0, 22, 2)], crown=0.8)
    cut(up, box('bore', X(-5), X(40), -22, 22, Z(128), Z(76)))
    parts = [mat(bevel(up, 0.8, 1), M['rsteel'])]
    lo = oloft('lo', [(X(8), Z(140), Z(222), 36.0, 2, 24), (X(430), Z(140), Z(222), 36.0, 2, 24)], crown=0.97)
    parts.append(mat(bevel(lo, 0.8, 1), M['rsteel']))
    # charred muzzle frame + speaker grille + lens
    fr = tprism('fr', cp([(4, 60), (30, 60), (30, 142), (4, 142)], 10), 38.0, top=12, bot=10, ends=3)
    cut(fr, box('o', X(-5), X(40), -24, 24, Z(130), Z(74)))
    parts.append(mat(bevel(fr, 0.8, 1), M['char']))
    face = box('face', X(10), X(4), -30, 30, Z(216), Z(146)); parts.append(mat(bevel(face, 1.0, 1), M['char']))
    for k in range(7): parts.append(mat(box('gr', X(6), X(3), -24, 4, Z(156 + 6 * k), Z(153 + 6 * k)), M['an']))
    parts.append(mat(bevel(cyl('lens', (8, Z(198)), 9.0, X(4), X(1), 'X', 16), 0.6, 1), M['gm']))
    for sgn in (1, -1):
        for x0, x1 in ((40, 220), (220, 420), (420, 600)):
            parts.append(kplate([(x0 + 4, 66), (x1 - 4, 66), (x1 - 4, 100), (x0 + 4, 100)], sgn, 28.5, 1.6, M['rsteel'], ch=2))
            for xx in range(x0 + 12, x1 - 6, 22):
                parts.append(kpin((xx, 96), sgn, 31.0, 1.6, M['bare']))
        parts.append(kplate([(120, 132), (250, 132), (250, 152), (120, 152)], sgn, 36.0, 1.2, M['plate'], ch=1))          # DA BLASTOO plate
        for i, m in enumerate((M['stR'], M['stY'], M['stB'])):
            parts.append(kplate([(260, 150 + 8 * i), (420, 150 + 8 * i), (420, 157 + 8 * i), (260, 157 + 8 * i)], sgn, 36.0, 0.6, m, ch=0, bev=0.15))
        for x0 in (40, 260):
            parts.append(kplate([(x0, 186), (x0 + 150, 186), (x0 + 150, 214), (x0, 214)], sgn, 36.0, 1.6, M['rsteel'], ch=2))
        for k in range(5): parts.append(kplate([(220 + 30 * k, 110), (238 + 30 * k, 110), (238 + 30 * k, 116), (220 + 30 * k, 116)], sgn, 34.0, 1.0, M['an'], ch=0, bev=0.2))
    rec = oloft('rec', [(X(420), Z(60), Z(300), 32.0, 22, 18), (X(600), Z(60), Z(300), 32.0, 22, 18)], crown=0.8)
    pocket(rec, [(440, 230), (580, 230), (580, 290), (440, 290)], 32.0, depth=3.0, ch=3)
    parts.append(mat(bevel(rec, 0.8, 1), M['rsteel']))
    for x in (590, 604): parts.append(mat(bevel(box('lug', X(x + 10), X(x), -10, 10, Z(100), Z(58)), 1.0, 1), M['rsteel']))
    b = join('Body', parts)
    for zh, zl, ins in ((Z(118), Z(124), 4.0), (Z(150), Z(156), 4.0), (Z(176), Z(182), 4.0), (Z(204), Z(210), 4.0), (Z(250), Z(256), 4.0)): belt(b, zh, zl, ins)
    return b

def build_rope():
    parts = []
    for x, z0, z1, hw in ((40, 62, 222, 36.0), (180, 62, 222, 36.0), (280, 62, 222, 36.0), (396, 62, 222, 36.0), (460, 60, 300, 32.0)):
        parts += rope_band(x, z0, z1, hw)
    parts.append(tube_path('diag', [P3(70, 200) + Vector((0, 38, 0)), P3(200, 150) + Vector((0, 38, 0)), P3(330, 120) + Vector((0, 38, 0)), P3(420, 100) + Vector((0, 38, 0))], 4.0, M['twine'], 6))
    for k in range(4):   # rope wraps on the stock
        parts.append(tube_path('sw', [P3(640 + 70 * k, 98) + Vector((0, 26, 0)), P3(650 + 70 * k, 160) + Vector((0, 27, 0)), P3(660 + 70 * k, 220) + Vector((0, 26, 0))], 3.2, M['twine'], 6))
    return join('Rope', parts)

def build_tags():
    parts = []
    for i, (x, y) in enumerate(((50, 120), (62, 150), (48, 176))):
        t = tprism('tag', cp([(x, y), (x + 26, y), (x + 26, y + 38), (x, y + 38)], 6), 0.8, top=0, bot=0, ends=0, yc=40.0 + i * 1.5)
        parts.append(mat(bevel(t, 0.4, 1), M['tag']))
        parts.append(tube_path('ch', [P3(x + 13, y) + Vector((0, 40 + i, 0)), P3(x + 20, y - 30) + Vector((0, 39, 0)), P3(70, 64) + Vector((0, 38, 0))], 0.8, M['tag'], 4))
    return join('Tags', parts)

def build_caps():
    parts = []; R = random.Random(3)
    for (x, y, s) in ((470, 105, 1), (604, 140, 1), (742, 128, 1), (768, 120, 1), (440, 300, 1), (500, 306, 1), (580, 150, -1), (700, 130, -1)):
        c = cyl('cap', P(x, y), 13.0, *sorted((s * 33.5, s * 37.5)), 'Y', 21)
        parts.append(mat(bevel(c, 0.8, 1), M['capr'] if R.random() < 0.6 else M['capb']))
        parts.append(mat(cyl('ci', P(x, y), 9.0, *sorted((s * 37.4, s * 38.0)), 'Y', 16), M['plate']))
    return join('Caps', parts)

def build_coil():
    parts = []; cx, cz = X(500), Z(232)
    pts = [Vector((cx + 72 * cos(a), 36.0, cz + 72 * sin(a))) for a in [2 * pi * i / 24 for i in range(25)]]
    parts.append(tube_path('ring', pts, 5.0, M['copper'], 10))
    for k in range(10):
        a = 2 * pi * k / 10
        parts.append(mat(bevel(lathe('clamp', [(-3, 0), (-3, 7.5), (3, 7.5), (3, 0)], 12, (0, 0)), 0.4, 1), M['bare'] if k % 2 else M['brass']))
        o = parts[-1]
        for v in o.data.vertices:
            x, y, z = v.co.x, v.co.y, v.co.z; t = Vector((-sin(a), 0, cos(a)))
            p = Vector((cx + 72 * cos(a), 36.0, cz + 72 * sin(a))) + t * x + Vector((0, 1, 0)) * y + Vector((cos(a), 0, sin(a))) * z
            v.co = p
    hel = [Vector((cx + (72 + 6.5 * cos(t * 22)) * cos(t), 36.0 + 6.5 * sin(t * 22), cz + (72 + 6.5 * cos(t * 22)) * sin(t))) for t in [2 * pi * i / 400 for i in range(401)]]
    parts.append(tube_path('helix', hel[::5], 1.6, M['copper'], 4))
    parts.append(tube_path('hose', [P3(470, 200) + Vector((0, 34, 0)), P3(500, 230) + Vector((0, 40, 0)), P3(520, 280) + Vector((0, 40, 0)), P3(480, 300) + Vector((0, 36, 0))], 2.8, M['hose'], 8))
    for x, y in ((520, 140), (548, 280), (430, 282)):
        parts.append(mat(bevel(cyl('fit', P(x, y), 9.0, 33.0, 44.0, 'Y', 12), 0.6, 1), M['brass']))
    return join('Coil', parts)

def build_mag():
    parts = []
    for k in range(8):
        z = 300 + 6 * k
        parts.append(mat(bevel(tprism('rib', cp([(436, z), (584, z), (584, z + 4), (436, z + 4)], 1), 20.0 if k % 2 else 17.0, top=1.5, bot=1.5, ends=1.5), 0.3, 1), M['an']))
    blk = tprism('Mag', cp([(430, 348), (590, 348), (590, 398), (430, 398)], 5), 22.0, top=4, bot=10, ends=4)
    pocket(blk, [(450, 360), (570, 360), (570, 388), (450, 388)], 22.0, depth=2.4, ch=2)
    parts.append(mat(bevel(blk, 0.8, 1), M['rsteel']))
    return join('Mag', parts)

def build_stock():
    s = oloft('Stock', [(X(600), Z(100), Z(200), 24.0, 14, 10), (X(690), Z(100), Z(204), 24.0, 14, 10), (X(940), Z(98), Z(240), 24.0, 14, 10), (X(990), Z(98), Z(245), 24.0, 14, 10)], crown=0.75)
    hump = oloft('hump', [(X(940), Z(64), Z(104), 20.0, 10, 2), (X(990), Z(62), Z(104), 20.0, 10, 2)], crown=0.7)
    for k in range(6): kgroove(s, [(640 + 50 * k, 120), (700 + 50 * k, 124)], 1, 24.0, w=1.2, d=0.8); kgroove(s, [(640 + 50 * k, 150), (700 + 50 * k, 146)], -1, 24.0, w=1.2, d=0.8)
    parts = [mat(bevel(s, 0.6, 1), M['wood']), mat(bevel(hump, 0.6, 1), M['wood'])]
    butt = tprism('butt', cp([(976, 60), (1010, 62), (1012, 246), (978, 248)], 6), 28.0, top=12, bot=12, ends=4)
    parts.append(mat(bevel(butt, 0.6, 1), M['rsteel']))
    for sgn in (1, -1):
        for x, y in ((990, 80), (990, 230), (620, 110)): parts.append(kpin((x, y), sgn, 28.0, 2.6, M['bare']))
    return join('Stock', parts)

def build_grip():
    G = [(588, 200), (690, 204), (720, 220), (782, 372), (760, 388), (728, 380), (688, 260), (664, 250)]
    g = tprism('Grip', cp(G, 8), 13.0, top=5, bot=7, ends=7)
    guard = tprism('guard', cp([(590, 204), (650, 204), (660, 250), (640, 252), (636, 214), (598, 214)], 3), 5.0, top=1, bot=1, ends=1)
    parts = [mat(bevel(g, 0.6, 1), M['wood']), mat(bevel(guard, 0.4, 1), M['rsteel'])]
    for sgn in (1, -1):
        pl = kplate([(690, 260), (712, 252), (764, 366), (744, 376)], sgn, 13.0, 1.8, M['wood'], ch=3)
        for i in range(6):          # waffle knurl
            kgroove(pl, [(700 + 8 * i, 262), (740 + 8 * i, 372)], sgn, 14.8, w=1.4, d=1.0)
            kgroove(pl, [(696, 280 + 18 * i), (730, 268 + 18 * i)], sgn, 14.8, w=1.4, d=1.0)
        parts.append(pl)
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Body'] = build_body(); O['Rope'] = build_rope(); O['Tags'] = build_tags(); O['Caps'] = build_caps(); log('upper')
    O['Coil'] = build_coil(); O['Mag'] = build_mag(); O['Stock'] = build_stock(); O['Grip'] = build_grip()
    sg = tprism('sight', cp([(534, 8), (552, 8), (552, 46), (534, 46)], 4), 7.0, top=0, bot=0, ends=0)
    through(sg, [(538, 12), (548, 12), (548, 42), (538, 42)], ch=3)
    for v in sg.data.vertices: v.co.x, v.co.y = X(540) + v.co.y, v.co.x - X(543)
    O['GlowHolo'] = mat(sg, M['cy'])
    O['Sight'] = mat(bevel(box('Sight', X(552), X(530), -6, 6, Z(62), Z(54)), 0.6, 1), M['gm'])
    O['GlowCoil'] = join('GlowCoil', [tube_path('gc', [Vector((X(500) + 64 * cos(a), 36.0, Z(232) + 64 * sin(a))) for a in [2 * pi * i / 24 for i in range(25)]], 2.0, M['cu'], 10)])
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(612, 208), (622, 208), (626, 228), (618, 240), (612, 236), (616, 222)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('DA BLASTOO', 110), lambda u, v, s=sgn: ((X(128) if s > 0 else X(242)) - s * u, s * 37.4, Z(146) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'DaBlastoo', dict(Decals='Body', GlowHolo='Sight', GlowCoil='Coil'), {'Trigger': P3(614, 208), 'Mag': P3(510, 300)})

run(build_all, 'bls')
