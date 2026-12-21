# CELEBRATION OF WAR ("Celebratory") - arc trace rifle (Legendary Grade). Ref: Legendary Grade/Celebration of War ref.jpg, left
# profile crop 555,150,1260,425 at x1.4 (refs/leg/cel_grid.png). Muzzle px 5, bore y 158, ~970 px -> ~920 mm.
# Identity: three-prong muzzle (top + bottom mauve-purple polished prongs with perforated tips, open middle prong with two
# magenta energy rods + a slashed vent window); swept festival-striped cowling (red / blue / yellow) rising to a hump with a ring
# vent; bronze eight-point star emblem with sun + crescent moon; gold receiver plates (C. RIFLE // TRACE // ARC, CELEBRATORY);
# navy box mag with blue/yellow stripe; ring trigger guard; navy swept thumbhole stock with a hook butt.
import os
GID, ASSETS, GLB = 'cel', 'assets_leg_cel', 'cel.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 158, 0.95
C0 = (-0.46, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.6, 0.0), C0), 'hero': (rel(1.2, 1.6, 0.45), C0),
         'q_front_hi': (rel(1.3, 1.2, 0.9), C0), 'q_rear_hi': (rel(-1.4, 1.1, 1.0), C0),
         'q_front_low': (rel(1.2, -1.3, -0.5), C0), 'q_rear_right': (rel(-1.2, -1.5, 0.4), C0),
         'front': (rel(2.6, 0.0, 0.0), C0), 'rear': (rel(-2.6, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.6), C0), 'under': (rel(0.0, 0.002, -2.6), C0)}
GROUPS = {'upper': ['Prongs', 'Cowl', 'Receiver', 'Emblem', 'Decals'], 'lower': ['Stock'], 'attach': ['Mag', 'Trigger']}

def materials():
    base_materials()
    shiny('cel', body='#7a4a72', dark='#24304a', trim='#a8a4b0', seed=7600, rough=0.22)
    M['mauve'] = M['body']
    M['navy'] = worn('cel_navy', '#26324e', '#1e2840', metal=0.7, rough=0.32, wear='#8a96b0', wear_rough=0.2, edge=1.0, patch=0.4, scratch=0.6, dirt=0.4, seed=7610)
    M['red'] = worn('cel_red', '#c0302a', None, metal=0.6, rough=0.28, wear='#e0a090', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.6, dirt=0.3, seed=7611)
    M['blue'] = worn('cel_blue', '#2a7ac0', None, metal=0.6, rough=0.28, wear='#a0c0e0', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.6, dirt=0.3, seed=7612)
    M['yel'] = worn('cel_yel', '#e0b020', None, metal=0.6, rough=0.28, wear='#f0e0a0', wear_rough=0.2, edge=1.0, patch=0.3, scratch=0.6, dirt=0.3, seed=7613)
    M['gold'] = worn('cel_gold', '#b0985a', '#9a8248', metal=1.0, rough=0.22, wear='#e8d8a0', wear_rough=0.12, edge=0.8, patch=0.3, scratch=0.5, dirt=0.3, seed=7614)
    M['bronze'] = worn('cel_bronze', '#a0603a', '#7a4a2c', metal=1.0, rough=0.26, wear='#e0a070', wear_rough=0.14, edge=1.4, patch=0.6, scratch=0.5, dirt=0.6, seed=7615)
    energy('mg', '#ff3cd8', 10.0)
    M['decal'] = simple('cel_decal', '#e8e4ea', rough=0.6); M['ink'] = simple('cel_ink', '#1a1a20', rough=0.6)

def prong(name, z0, z1, x0=5, x1=430, hw=22.0, holes=True, open_mid=False):
    p = oloft(name, [(X(x0), Z(z0 + 3), Z(z1), hw - 4, 4, 4), (X(x0 + 20), Z(z0), Z(z1), hw, 7, 6), (X(x1), Z(z0 - 4), Z(z1 + 2), hw + 5, 10, 8)], crown=0.72)
    if holes:
        for sgn in (1, -1):
            for i in range(5):
                for j in range(2):
                    cut(p, cyl('h', P(14 + 8 * i, z0 + 10 + 9 * j), 2.2, *sorted((sgn * (hw - 8), sgn * (hw + 6))), 'Y', 8))
    return p

def build_prongs():
    parts = []
    top = prong('top', 95, 132); parts.append(mat(bevel(top, 0.5, 1), M['mauve']))
    bot = prong('bot', 186, 222); parts.append(mat(bevel(bot, 0.5, 1), M['mauve']))
    mid = oloft('mid', [(X(30), Z(138), Z(178), 20.0, 5, 5), (X(430), Z(136), Z(180), 24.0, 6, 6)], crown=0.9)
    through(mid, [(60, 144), (420, 144), (420, 172), (60, 172)], ch=4)          # open slot: rods visible through it
    parts.append(mat(bevel(mid, 0.5, 1), M['gm']))
    for x in (40, 430): parts.append(mat(bevel(box('tie', X(x + 14), X(x), -27, 27, Z(186), Z(132)), 1.2, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(260, 120), (330, 120), (330, 124), (260, 124)], sgn, 25.0, 0.6, M['decal'], ch=0, bev=0.15))
    for sgn in (1, -1):
        for k in range(8):
            for zz in ((198, 214), (110, 126)):
                parts.append(kplate([(250 + 18 * k, zz[0]), (258 + 18 * k, zz[0]), (258 + 18 * k, zz[1]), (250 + 18 * k, zz[1])], sgn, 24.6, 2.4, M['gm'], ch=1))
    return join('Prongs', parts)

def build_cowl():
    st = [(X(300), Z(98), Z(132), 22.0, 8, 2), (X(400), Z(70), Z(132), 26.0, 12, 2), (X(470), Z(40), Z(134), 40.0, 20, 2),
          (X(520), Z(32), Z(134), 40.0, 20, 2), (X(600), Z(56), Z(134), 28.0, 14, 2), (X(700), Z(86), Z(134), 26.0, 10, 2), (X(900), Z(98), Z(130), 24.0, 8, 2)]
    c = oloft('Cowl', st, crown=0.6, sh=0.45)
    cut(c, cyl('ring', P(510, 62), 26.0, -40, 40, 'Y', 24));
    parts = [mat(bevel(c, 0.5, 1), M['red'])]
    parts.append(mat(bevel(lathe('rv', [(-8, 18), (-8, 26), (8, 26), (8, 18)], 24, (0, 0)), 0.5, 1), M['gm']))
    o = parts[-1]
    for v in o.data.vertices: x, y, z = v.co.x, v.co.y, v.co.z; v.co.x, v.co.y, v.co.z = X(510) + y, x, Z(62) + z
    # festival stripes painted INTO the cowl faces (material zones by diagonal bands), never stuck-on fins
    bm = bmesh.new(); bm.from_mesh(c.data)
    for px in range(300, 900, 8):
        g = bm.verts[:] + bm.edges[:] + bm.faces[:]; bmesh.ops.bisect_plane(bm, geom=g, plane_co=(X(px), 0, 0), plane_no=(1, 0, 0))
    bm.to_mesh(c.data); bm.free()
    me = c.data
    for m in (M['blue'], M['yel']): me.materials.append(m)
    for f in me.polygons:
        cx_, cz_ = f.center.x, f.center.z
        u = (X(5) - cx_) / MMPX + (Z(158) - cz_) / MMPX * 0.7          # px along the gun, sheared so bands run diagonally
        if u > 820: f.material_index = 1 if int((u - 820) / 14) % 2 == 0 else 2
        elif 430 < u < 470 or 590 < u < 640: f.material_index = 1
        elif 520 < u < 575 or 660 < u < 730: f.material_index = 2
    for sgn in (1, -1):
        parts.append(kplate([(400, 186), (440, 186), (450, 236), (410, 236)], sgn, 26.0, 1.4, M['red'], ch=2))
        parts.append(kplate([(440, 186), (470, 186), (480, 236), (450, 236)], sgn, 26.0, 1.4, M['blue'], ch=2))
        parts.append(kplate([(470, 186), (500, 186), (504, 236), (480, 236)], sgn, 26.0, 1.4, M['yel'], ch=2))
    return join('Cowl', parts)

def build_receiver():
    st = [(X(400), Z(128), Z(236), 26.0, 10, 14), (X(500), Z(126), Z(222), 28.0, 12, 15), (X(940), Z(110), Z(222), 28.0, 12, 15)]
    r = oloft('Receiver', st, crown=0.74, sh=0.5)
    pocket(r, [(560, 130), (760, 130), (760, 150), (560, 150)], 28.0, depth=3.0, ch=2)
    parts = [mat(bevel(r, 0.6, 1), M['navy'])]
    for sgn in (1, -1):
        parts.append(kplate([(560, 152), (800, 150), (800, 168), (560, 170)], sgn, 28.0, 2.0, M['gold'], ch=2))
        parts.append(kplate([(520, 182), (650, 180), (660, 192), (650, 204), (520, 206)], sgn, 28.0, 2.6, M['gold'], ch=3))   # CELEBRATORY tag
        parts.append(kplate([(680, 168), (760, 166), (760, 178), (680, 180)], sgn, 28.0, 1.6, M['gold'], ch=1))
        parts.append(kplate([(860, 120), (900, 120), (900, 150), (860, 150)], sgn, 28.0, 1.2, M['gm'], ch=3))
        for x, y in ((520, 136), (930, 120), (930, 206)): parts.append(kpin((x, y), sgn, 28.0, 2.0, M['bare']))
        for k in range(6): parts.append(kplate([(810 + 18 * k, 180), (818 + 18 * k, 180), (818 + 18 * k, 214), (810 + 18 * k, 214)], sgn, 28.0, 2.6, M['gm'], ch=1))
    rod = lathe('rod', [(X(560), 0), (X(560), 3.5), (X(780), 3.5), (X(780), 0)], 8, (0, Z(140)))
    for sgn in (1, -1):
        o = rod.copy(); o.data = rod.data.copy(); bpy.context.collection.objects.link(o)
        for v in o.data.vertices: v.co.y += sgn * 27.0
        parts.append(mat(o, M['bare']))
    bpy.data.objects.remove(rod)
    end = tprism('end', cp([(920, 104), (944, 104), (944, 160), (920, 160)], 3), 26.0, top=4, bot=3, ends=3)
    parts.append(mat(bevel(end, 0.4, 1), M['bare']))
    return belt(join('Receiver', parts), Z(196), Z(200), 3.0)

def build_emblem():
    parts = []; cx, cz = X(470), Z(156)
    for sgn in (1, -1):
        pts = []
        for i in range(16):
            a = pi / 2 + 2 * pi * i / 16; r = 50.0 if i % 2 == 0 else 30.0
            pts.append((cx + r * cos(a), cz + r * sin(a)))
        st = _flat_prism('star', pts, 'Y', *yy(sgn, 28.0, 32.0)); parts.append(mat(bevel(st, 0.8, 1), M['bronze']))
        parts.append(mat(bevel(cyl('disc', (cx, cz), 30.0, *sorted((sgn * 30.0, sgn * 34.5)), 'Y', 24), 0.8, 1), M['bronze']))
        parts.append(mat(bevel(cyl('sun', (cx - 6, cz + 6), 9.0, *sorted((sgn * 34.0, sgn * 36.0)), 'Y', 16), 0.4, 1), M['gold']))
        moon = cyl('moon', (cx + 10, cz - 6), 10.0, *sorted((sgn * 34.0, sgn * 36.0)), 'Y', 16)
        cut(moon, cyl('mc', (cx + 14, cz - 3), 8.0, *sorted((sgn * 33.0, sgn * 37.0)), 'Y', 16))
        parts.append(mat(bevel(moon, 0.3, 1), M['bare']))
        for k in range(12):
            a = 2 * pi * k / 12
            parts.append(mat(box('ray', cx - 6 + 11 * cos(a) - 1, cx - 6 + 11 * cos(a) + 1, *sorted((sgn * 34.0, sgn * 35.4)), cz + 6 + 11 * sin(a) - 1, cz + 6 + 11 * sin(a) + 1), M['gold']))
    return join('Emblem', parts)

def build_mag():
    m = tprism('Mag', cp([(506, 222), (634, 222), (632, 354), (510, 356)], 6), 16.0, top=2, bot=7, ends=6)
    pocket(m, [(520, 240), (590, 240), (590, 340), (520, 340)], 16.0, depth=2.0, ch=3)
    parts = [mat(bevel(m, 0.5, 1), M['navy'])]
    for sgn in (1, -1):
        parts.append(kplate([(600, 236), (606, 236), (606, 344), (600, 344)], sgn, 16.0, 0.8, M['blue'], ch=0, bev=0.2))
        parts.append(kplate([(608, 236), (612, 236), (612, 344), (608, 344)], sgn, 16.0, 0.8, M['yel'], ch=0, bev=0.2))
    return belt(join('Mag', parts), Z(300), Z(304), 2.0)

def build_stock():
    S = [(640, 206), (940, 112), (948, 160), (974, 166), (978, 196), (962, 270), (930, 300), (880, 318), (800, 336), (760, 370), (730, 372), (716, 346),
         (700, 280), (680, 240), (650, 222)]
    s = tprism('Stock', cp(S, 12), 17.0, top=12, bot=12, ends=8)
    through(s, [(744, 222), (900, 196), (920, 230), (880, 266), (800, 286), (770, 270)], ch=12)
    parts = [mat(bevel(s, 0.6, 1), M['navy'])]
    for sgn in (1, -1):
        parts.append(kplate([(700, 330), (760, 312), (770, 340), (720, 356)], sgn, 19.0, 2.6, M['gm'], ch=3))
        for k in range(5): parts.append(kplate([(860 + 14 * k, 290 - 6 * k), (868 + 14 * k, 288 - 6 * k), (868 + 14 * k, 304 - 8 * k), (860 + 14 * k, 306 - 8 * k)], sgn, 19.0, 2.6, M['gm'], ch=1))
        parts.append(kplate([(940, 170), (970, 172), (966, 250), (940, 256)], sgn, 19.0, 1.6, M['gm'], ch=3))
    ring = lathe('tg', [(-3, 9), (-3, 14), (3, 14), (3, 9)], 20, (0, 0))
    for v in ring.data.vertices: x, y, z = v.co.x, v.co.y, v.co.z; v.co.x, v.co.y, v.co.z = X(664) + y, x, Z(232) + z
    parts.append(mat(bevel(ring, 0.4, 1), M['bare']))
    return belt(join('Stock', parts), Z(250), Z(254), 3.0)

def build_all():
    materials()
    O = {}
    O['Prongs'] = build_prongs(); O['Cowl'] = build_cowl(); O['Receiver'] = build_receiver(); O['Emblem'] = build_emblem(); log('upper')
    O['Mag'] = build_mag(); O['Stock'] = build_stock()
    rods = [mat(lathe('r', [(X(x0), 0), (X(x0), 3.2), (X(x1), 3.2), (X(x1), 0)], 10, (0, Z(z))), M['mg']) for (x0, x1, z) in ((70, 400, 150), (30, 300, 166))]
    for sgn in (1, -1):
        for k in range(18):
            rods.append(mat(box('sl', X(240 + 7 * k + 4), X(240 + 7 * k), *sorted((sgn * 21.0, sgn * 22.0)), Z(156), Z(146)), M['mg']))
            o = rods[-1]
            for v in o.data.vertices: v.co.x += (v.co.z - Z(151)) * 0.5
    O['GlowRods'] = join('GlowRods', rods)
    for sgn in (1, -1): pass
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(654, 224), (662, 224), (664, 238), (658, 246), (654, 244), (656, 234)]), 1), 'Y', -3.0, 3.0), 0.4, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('CELEBRATORY', 100), lambda u, v, s=sgn: ((X(528) if s > 0 else X(640)) - s * u, s * 30.8, Z(198) + v)))
        d.append(place(text_mesh('C. RIFLE // TRACE // ARC', 160), lambda u, v, s=sgn: ((X(570) if s > 0 else X(790)) - s * u, s * 30.2, Z(164) + v)))
        d.append(place(text_mesh('LIGHTNING ROD FOUNDRY', 150), lambda u, v, s=sgn: ((X(230) if s > 0 else X(388)) - s * u, s * 25.4, Z(124) + v)))
    for k, o in enumerate(d): mat(o, M['ink'] if k % 3 < 2 else M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'Celebratory', dict(Decals='Receiver', GlowRods='Prongs'), {'Trigger': P3(656, 224), 'Mag': P3(570, 222)})

run(build_all, 'cel')
