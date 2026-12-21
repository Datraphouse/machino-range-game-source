# DADDY'S GIRLS magazine-fed auto shotgun (Uncommon Grade). Ref: Uncommon Grade/Daddy's Girls.jpg (single front-left 3/4 photo,
# strong front perspective). Traced on refs/uncommon/dgs_grid.png (crop 0,50-1600,720, x1) with a rail-levelling deskew
# yq = y + 0.0176 (x - 300). Muzzle face px 20, bore y 241. Scale: 1560 px muzzle -> butt = 1000 mm -> 0.64 mm/px.
# Identity: slate-grey octagonal shroud with skeleton triangle cut-outs and slot rows, full-length top rail with flip-up front and
# rear sights, grey lower tube cover, dark ribbed polymer forend, forest-green receiver with a white stripe, big green box
# magazine with a gear/city badge, vented grey connector, angled grip with stippling, skeleton truss stock with a butt plate.
# Original markings only (JF, "DADDY'S GIRLS", "AUTO-SHOT JF-12", gear/city badge redrawn).
# Run: blender -b --python build_dgs.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'dgs', 'assets_uc_dgs', 'dgs.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 20, 241, 0.64
K, X0 = 0.0176, 300
C0 = (-0.5, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.5, 2.0, 0.45), C0), 'side': (rel(0.0, 3.1, 0.0), C0), 'rear': (rel(-1.5, 1.8, 0.55), C0),
         'right': (rel(1.5, -2.4, 0.42), C0), 'detail': (rel(0.45, 0.6, 0.12), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Shroud', 'Receiver', 'Sights', 'Decals'], 'lower': ['Lower', 'Grip', 'Stock', 'Forend'], 'attach': ['Mag', 'Trigger']}
HW = 26.0                                                             # shroud half width
RW = 24.0                                                             # receiver half width
def X(px): return P(px, 0)[0]
def Q(pts): return [(x, y + K * (x - X0)) for x, y in pts]
def Zq(px, py): return P(0, py + K * (px - X0))[1]
def Pq(px, py): return (X(px), Zq(px, py))
def cq(pts, ch): return chamfer_poly(PP(Q(pts)), ch)

def stip_custom(nt, c):
    s = nt.noise(c['P'], 2.0, 2, 0.5)
    return dict(base=nt.mixc(nt.mr(s, 0.4, 0.6), lin('#22252a'), lin('#30343a')), bump=nt.mul(nt.mr(s, 0.35, 0.65), 0.25))

def materials():
    base_materials()
    M['sl'] = worn('dgs_sl', '#3e4550', '#363c46', metal=0.6, rough=0.42, wear='#9aa2ae', wear_rough=0.25, edge=1.3, patch=0.3, scratch=0.5, dirt=0.4, seed=1601)
    M['gr'] = worn('dgs_gr', '#2c4a32', '#26412b', metal=0.2, rough=0.48, wear='#8aa894', edge=1.2, patch=0.3, scratch=0.5, dirt=0.4, seed=1603)
    M['pol'] = worn('dgs_pol', '#2a2d31', '#24272a', metal=0.0, rough=0.62, wear='#5a5e64', wear_metal=0.0, wear_rough=0.5, edge=0.9, patch=0.3, scratch=0.4, dirt=0.5, seed=1605)
    M['stip'] = worn('dgs_stip', '#25282c', metal=0.0, rough=0.8, wear='#4a4e52', wear_metal=0.0, wear_rough=0.7, edge=0.6, patch=0.3, scratch=0.2, dirt=0.5, custom=stip_custom, seed=1607)
    M['bl'] = worn('dgs_bl', '#26292d', '#202326', metal=1.0, rough=0.36, wear='#80868c', wear_rough=0.2, edge=1.2, patch=0.3, scratch=0.4, dirt=0.5, seed=1609)
    M['wh'] = simple('dgs_white', '#e6e8e4', 0.5)

# ------------------------------------------------------------------ barrel + muzzle
def build_barrel():
    parts = [mat(lathe('Barrel', [(X(700), 0), (X(700), 15), (X(60), 15), (X(60), 0)], 36, (0, 0)), M['bl'])]
    mz = lathe('mz', [(X(100), 0), (X(100), 25), (X(30), 25), (X(20), 22), (X(20), 0)], 44, (0, 0))
    cut(mz, cyl('c', (0, 0), 15.5, X(140), X(0), 'X', 32))
    parts.append(mat(bevel(mz, 0.8, 2), M['sl']))
    return join('Barrel', parts)

# ------------------------------------------------------------------ octagonal skeleton shroud
SHR = [(92, 125), (130, 112), (660, 106), (662, 330), (120, 330), (92, 300)]
def build_shroud():
    s = prism('Shroud', cq(SHR, 10), 'Y', -HW, HW)
    cs = [prism('c', cq([(150, 140), (650, 136), (650, 318), (150, 318)], 4), 'Y', -HW + 3, HW - 3),
          cyl('c', (0, 0), 26, X(700), X(60), 'X', 40)]
    tris = [[(165, 150), (230, 150), (180, 185)], [(235, 175), (290, 152), (300, 192)], [(320, 152), (390, 150), (330, 195)],
            [(400, 192), (412, 150), (470, 150)], [(480, 152), (540, 150), (500, 195)], [(520, 192), (590, 150), (610, 192)],
            [(600, 150), (640, 150), (640, 180)]]
    for sgn in (1, -1):
        for t in tris:
            cs.append(_flat_prism('c', PP(Q(t)), 'Y', *yy(sgn, HW - 5, HW + 3)))
        for x0, x1 in ((248, 270), (285, 310), (325, 390), (405, 470), (490, 570), (585, 640)):
            cs.append(prism('c', cq([(x0, 228), (x1, 228), (x1, 246), (x0, 246)], 3), 'Y', *yy(sgn, HW - 5, HW + 3)))
        for x0, x1 in ((180, 240), (260, 330), (350, 420), (440, 520), (540, 620)):
            cs.append(prism('c', cq([(x0, 288), (x1, 288), (x1, 302), (x0, 302)], 3), 'Y', *yy(sgn, HW - 5, HW + 3)))
    cut(s, *cs)
    parts = [mat(bevel(s, 1.0, 2), M['sl'])]
    parts.append(mat(prism('core', cq([(150, 140), (650, 136), (650, 318), (150, 318)], 4), 'Y', -HW + 6, HW - 6), M['dark']))   # dark interior behind the cut-outs
    return join('Shroud', parts)

# ------------------------------------------------------------------ lower tube cover + forend
def build_lower():
    lw = prism('Lower', cq([(72, 335), (870, 332), (870, 395), (300, 405), (110, 430), (80, 420)], 6), 'Y', -HW + 2, HW - 2)
    parts = [mat(bevel(lw, 1.0, 2), M['sl'])]
    for sgn in (1, -1):
        kgroove(lw, [(100, 345), (860, 342)], sgn, HW - 2, 1.0, 0.7)
        for x in (238, 252, 266):
            parts.append(kplate([(x, 335), (x + 6, 335), (x + 6, 360), (x, 360)], sgn, HW - 2, 0.8, M['bl'], ch=1))
        for k in range(4):                                                # vented connector
            parts.append(mat(box('cv', X(830 + 18 * k + 10), X(830 + 18 * k), *yy(sgn, RW - 6, RW - 4), Zq(870, 320), Zq(870, 292)), M['dark']))
    parts.append(mat(bevel(prism('conn', cq([(820, 285), (910, 285), (910, 335), (820, 335)], 3), 'Y', -RW + 4, RW - 4), 0.8, 2), M['sl']))
    return join('Lower', parts)

def build_forend():
    f = prism('Forend', smooth(PP(Q([(255, 425), (320, 312), (780, 310), (840, 330), (840, 420), (700, 470), (640, 505), (330, 505), (270, 480)])), 1), 'Y', -HW - 2, HW + 2)
    for sgn in (1, -1):
        for k in range(14):
            kgroove(f, [(470 + 20 * k, 362), (470 + 20 * k, 440 - 2 * k)], sgn, HW + 2, 3.0, 1.2)
        kgroove(f, [(330, 340), (780, 335)], sgn, HW + 2, 1.0, 0.7)
    return mat(bevel(f, 2.6, 3), M['pol'])

# ------------------------------------------------------------------ receiver + rail + sights
RECV = [(640, 118), (1240, 122), (1252, 140), (1252, 262), (1110, 292), (905, 292), (905, 252), (640, 252)]
def build_receiver():
    r = prism('Receiver', cq(RECV, 6), 'Y', -RW, RW)
    for sgn in (1, -1):
        kgroove(r, [(880, 125), (895, 250)], sgn, RW, 1.0, 0.7)
        kgroove(r, [(650, 240), (900, 240)], sgn, RW, 0.8, 0.6)
    parts = [mat(bevel(r, 1.2, 2), M['gr'])]
    for sgn in (1, -1):
        parts.append(kplate([(830, 160), (1240, 140), (1240, 148), (830, 168)], sgn, RW, 0.4, M['wh'], ch=0.5))
        parts.append(kplate([(1150, 195), (1180, 195), (1180, 215), (1150, 215)], sgn, RW, 1.0, M['bl'], ch=1.5))
        parts.append(kpin((1125, 210), sgn, RW, 3.0, M['bl']))
        parts.append(kpin((1255, 195), sgn, RW - 4, 3.0, M['bl']))
    rail = prism('rail', cq([(260, 100), (1175, 100), (1175, 118), (260, 118)], 1), 'Y', -11, 11)
    parts.append(mat(bevel(rail, 0.5, 1), M['bl']))
    for k in range(52):
        x = 270 + 17.5 * k
        parts.append(mat(box('rt', X(x + 9), X(x), -12, 12, Zq(x, 100) - 0.2, Zq(x, 100) + 2.6), M['bl']))
    return join('Receiver', parts)

def flip_sight(name, x0, x1, ytop, rear):
    xm = (x0 + x1) / 2
    base = prism(name, cq([(x0, 100), (x1, 100), (x1 - 10, 78), (x0 + 10, 78)], 2), 'Y', -14, 14)
    post = prism('p', cq([(xm - 22, 80), (xm + 22, 80), (xm + 18, ytop), (xm - 18, ytop)], 4), 'Y', -12, 12)
    if rear: cut(post, cyl('c', Pq(xm, ytop + 22), 5.0, -16, 16, 'Y', 20))
    else: cut(post, prism('c', cq([(xm - 12, ytop + 6), (xm + 12, ytop + 6), (xm + 12, ytop + 40), (xm - 12, ytop + 40)], 2), 'Y', -3, 3))
    knob = cyl('k', Pq(xm + 10, 92), 4.5, -17, 17, 'Y', 20)
    return [mat(bevel(base, 0.5, 2), M['bl']), mat(bevel(post, 0.6, 2), M['bl']), mat(bevel(knob, 0.4, 1), M['steel'])]

def build_sights():
    return join('Sights', flip_sight('fs', 345, 450, 22, False) + flip_sight('rs', 1035, 1120, 18, True))

# ------------------------------------------------------------------ magazine, grip, stock
def build_mag():
    m = prism('Mag', cq([(905, 158), (1110, 158), (1112, 330), (1110, 470), (870, 470), (852, 450), (852, 330), (905, 320)], 6), 'Y', -RW - 4, RW + 4)
    parts = [mat(bevel(m, 1.6, 3), M['gr'])]
    for sgn in (1, -1):
        parts.append(kplate([(930, 175), (1095, 175), (1095, 245), (1010, 250), (930, 240)], sgn, RW + 4, 1.2, M['gr'], ch=4))
        parts.append(kplate([(985, 195), (1090, 195), (1090, 240), (985, 240)], sgn, RW + 5.2, 0.8, M['bl'], ch=3))
        kgroove(m, [(860, 340), (1105, 340)], sgn, RW + 4, 1.0, 0.7)
        kgroove(m, [(940, 255), (1100, 255)], sgn, RW + 4, 0.8, 0.6)
    return join('Mag', parts)

GRIP = [(1130, 300), (1215, 300), (1232, 370), (1262, 440), (1300, 505), (1268, 552), (1188, 556), (1172, 500), (1150, 420), (1135, 350)]
def build_grip():
    g = prism('Grip', smooth(PP(Q(GRIP)), 1), 'Y', -16, 16)
    parts = [mat(bevel(g, 2.6, 3), M['pol'])]
    for sgn in (1, -1):
        parts.append(kplate(Q([(1160, 350), (1215, 345), (1255, 450), (1280, 510), (1200, 530)]), sgn, 16, 0.8, M['stip'], ch=4))
    gd = prism('gd', cq([(1110, 290), (1135, 290), (1135, 345), (1090, 340)], 2), 'Y', -3.5, 3.5)
    parts.append(mat(bevel(gd, 0.5, 2), M['bl']))
    return join('Grip', parts)

def strut(name, a, b, w, hw):
    """flat bar of width w (px) from a to b (trace px), half-thickness hw (mm)"""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay; L = (dx * dx + dy * dy) ** 0.5; nx, ny = -dy / L * w / 2, dx / L * w / 2
    return prism(name, cq([(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], 1.5), 'Y', -hw, hw)

def build_stock():
    parts = [mat(bevel(prism('Stock', cq([(1245, 125), (1520, 125), (1520, 172), (1245, 178)], 4), 'Y', -16, 16), 1.0, 2), M['gr'])]
    tr = prism('truss', cq([(1255, 172), (1520, 172), (1520, 262), (1440, 262), (1300, 225), (1255, 225)], 3), 'Y', -12, 12)
    cut(tr, *[_flat_prism('c', PP(Q(t)), 'Y', -20, 20) for t in (
        [(1310, 186), (1370, 186), (1340, 214)], [(1382, 186), (1440, 186), (1412, 226)], [(1452, 186), (1505, 186), (1505, 245), (1470, 240)])])
    parts.append(mat(bevel(tr, 0.8, 2), M['pol']))
    for nm, a, b, w in (('s1', (1262, 505), (1530, 372), 30), ('s2', (1258, 296), (1440, 250), 22), ('s3', (1252, 220), (1262, 300), 26)):
        parts.append(mat(bevel(strut(nm, a, b, w, 12), 0.8, 2), M['pol']))
    parts.append(mat(bevel(prism('butt', cq([(1520, 122), (1560, 122), (1582, 140), (1582, 390), (1520, 400)], 5), 'Y', -18, 18), 1.4, 3), M['pol']))
    for sgn in (1, -1):
        parts.append(kplate([(1270, 132), (1300, 132), (1300, 138), (1270, 138)], sgn, 16, 0.3, M['wh'], ch=0.3))
        for x in (1460, 1475):
            parts.append(kplate([(x, 128), (x + 8, 128), (x + 8, 140), (x, 140)], sgn, 16, 0.3, M['wh'], ch=0.3))
        parts.append(kpin((1530, 230), sgn, 18, 4.0, M['bl']))
        parts.append(kpin((1300, 300), sgn, 12, 3.0, M['bl']))
    return join('Stock', parts)

def gear_badge(cx, cy, sgn, y):
    """original gear + city skyline badge (decal plates)"""
    out = []
    pts = []
    for k in range(24):
        a = 2 * pi * k / 24; r = 23.0 if (k // 2) % 2 == 0 else 19.0
        pts.append((P(cx, 0)[0] + r * cos(a), Zq(cx, cy) + r * sin(a)))
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.3))
    cut(g, _flat_prism('c', [(P(cx, 0)[0] + 14 * cos(2 * pi * k / 24), Zq(cx, cy) + 14 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    out.append(g)
    for dx, h in ((-7, 13), (-2, 19), (3, 10), (7.5, 16)):
        out.append(_flat_prism('bld', [(P(cx, 0)[0] + dx - 2, Zq(cx, cy) - 9), (P(cx, 0)[0] + dx + 2, Zq(cx, cy) - 9), (P(cx, 0)[0] + dx + 2, Zq(cx, cy) - 9 + h), (P(cx, 0)[0] + dx - 2, Zq(cx, cy) - 9 + h)], 'Y', *yy(sgn, y, y + 0.3)))
    return out

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shroud'] = build_shroud(); O['Lower'] = build_lower(); O['Forend'] = build_forend(); log('front')
    O['Receiver'] = build_receiver(); O['Sights'] = build_sights(); O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('rear')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP(Q([(1118, 300), (1130, 300), (1134, 318), (1128, 330), (1120, 328), (1124, 316)])), 1), 'Y', -2.6, 2.6), 0.4, 2), M['bl'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh("DADDY'S GIRLS  //  JF ARMORY", 110), lambda u, v, s=sgn: (X(760) - s * u, s * (RW + 0.15), Zq(760, 172) + v)))
        d.append(place(text_mesh('AUTO-SHOT JF-12', 70), lambda u, v, s=sgn: (X(1170) - s * u, s * (RW + 0.15), Zq(1170, 184) + v)))
        d.append(place(text_mesh('SN 00-DG-12', 34), lambda u, v, s=sgn: (X(150) - s * u, s * (HW - 2 + 0.15), Zq(150, 388) + v)))
        for o in gear_badge(1060, 345, sgn, RW + 4.15): d.append(o)
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(1078), 1), round(Zq(1078, 40), 1))
    return finish(O, 'DaddysGirls', dict(Decals='Receiver'), {'Trigger': P3(1124, 300), 'Mag': P3(1000, 300)})

run(build_all, 'dgs')
