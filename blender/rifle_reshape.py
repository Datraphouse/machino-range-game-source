# Rebuild stock, optic and barrel in the frozen reference mm frame (read off renders/look/rifle_grid*.png), after conform.
def _swap(name, new):
    for v in new.data.vertices: v.co *= 0.001
    old = O[name]; od = old.data; old.data = new.data; bpy.data.objects.remove(new); bpy.data.meshes.remove(od)
    old.data.name = name; normals(old)
def _child(name, new, parent):
    if name in O: bpy.data.objects.remove(O[name])
    for v in new.data.vertices: v.co *= 0.001
    new.name = name; new.parent = O[parent]; new.matrix_parent_inverse = O[parent].matrix_world.inverted(); O[name] = new
# ---- stock: skeleton butt with long top bar, angled lower strut, big opening, rear recess
S = [(-52, 23, 1), (-310, 23), (-327, 12), (-327, -121), (-312, -135), (-276, -135, 1), (-90, -109), (-66, -100), (-60, -60, 1), (-54, -8, 1)]
st = prism('Stock2', smooth(S, 3), 'Y', -16, 16)
cut(st, prism('c', [(-230, -10), (-72, -10), (-66, -30), (-70, -78), (-134, -84), (-186, -86), (-216, -60), (-230, -40)], 'Y', -20, 20))
for sgn in (1, -1):
    cut(st, prism('c', [(-284, -9), (-240, -9), (-240, -68), (-284, -68)], 'Y', *yy(sgn, 10, 20)))
parts = [mat(bevel(st, 4.0, 4, 40), M['wood'])]
for (x0, za, zb) in ((-222, -112, 24.5), (-168, -9, 24.5)):
    parts.append(mat(bevel(box('band', x0, x0 + 11, -17.4, 17.4, za, zb), 0.7, 2), M['barrel']))
parts.append(mat(bevel(box('butt', -331, -324, -16.6, 16.6, -132, 20), 1.2, 3), M['barrel']))
for sgn in (1, -1):
    for c in ((-216, -50), (-216, -104), (-162, 8)): parts.append(screw('bs', c, 2.4, *yy(sgn, 17.2, 18.4), M['dark']))
_swap('Stock', join('Stock2', parts))
# ---- optic: low rail base, back-up irons, compact closed reflex housing with round front tunnel
parts = [mat(bevel(box('base', 68, 192, -11, 11, 47, 56), 0.8, 2), M['dark'])]
rail = box('rail', 104, 190, -8, 8, 56, 59); cut(rail, *[box('c', 108 + 8 * i, 111 + 8 * i, -9, 9, 57.5, 60) for i in range(10)])
parts.append(mat(bevel(rail, 0.3, 1), M['dark']))
for x0 in (70, 92):
    parts.append(mat(bevel(prism('irn', [(x0, 56), (x0 + 10, 56), (x0 + 8, 68), (x0 + 2, 68)], 'Y', -9, 9), 0.6, 2), M['dark']))
H = [(124, 58, 1), (188, 58, 1), (192, 64), (192, 86), (184, 93), (142, 93), (128, 78)]
hs = prism('hous', smooth(H, 2), 'Y', -14, 14)
cut(hs, cyl('c', (0, 75), 10.5, 118, 200, 'X', 28), box('c', 152, 176, -16, 16, 64, 86))
parts.append(mat(bevel(hs, 1.2, 3), M['sight']))
for sgn in (1, -1):
    for c in ((134, 66), (180, 64), (170, 88)): parts.append(screw('ss', c, 1.9, *yy(sgn, 13.6, 15.2), M['dark']))
    parts.append(mat(bevel(box('knob', 140, 150, *yy(sgn, 14, 19), 68, 78), 0.6, 2), M['dark']))
_swap('Sight', join('Sight2', parts))
_child('OpticLens', mat(cyl('OpticLens', (0, 75), 10.6, 182, 182.6, 'X', 28), M['glass']), 'Sight')
_child('OpticDot', mat(cyl('OpticDot', (0, 75), 0.8, 181.5, 181.6, 'X', 12), M['dot']), 'Sight')
# ---- barrel + muzzle device out to x 700, bore at z -1
BZ2 = -1
prof = [(225, 0), (225, 7.2), (588, 7.2), (590, 8.6), (602, 8.6), (604, 6.4), (636, 6.4), (638, 10.5), (650, 10.5), (652, 11.8), (660, 11.8), (662, 10.2),
        (666, 10.2), (668, 11.8), (676, 11.8), (678, 10.2), (682, 10.2), (684, 11.8), (696, 11.8), (699, 10), (699, 5), (690, 5), (690, 0)]
parts = [mat(lathe('Barrel2', prof, 32, (0, BZ2)), M['barrel'])]
parts.append(mat(lathe('gas', [(160, 0), (160, 4.6), (560, 4.6), (560, 0)], 16, (0, 37)), M['barrel']))
parts.append(mat(bevel(box('gb', 548, 562, -8, 8, -6, 42), 1.6, 3), M['gun']))
for i in range(6):
    a = i * pi / 3; parts.append(mat(cyl('port', (11.8 * cos(a), BZ2 + 11.8 * sin(a)), 1.6, 686, 694, 'X', 8), M['dark']))
_swap('Barrel', join('Barrel2', parts))
# ---- receiver: upper box + magwell lower + steel window bracket, in reference mm
for n in ('Decal_Receiver', 'Decal_Handguard'):
    if n in O: bpy.data.objects.remove(O.pop(n))
import numpy as _np
def _lin(pts, x): return float(_np.interp(x, [p[0] for p in pts], [p[1] for p in pts]))
_UT = [(-66, 20), (-60, 30), (-44, 42), (-30, 46), (234, 47), (240, 41)]
up = loft('up', [(x, _lin(_UT, x), -10, 19 - 2.5 * sstep(-40, -66, x)) for x in _np.linspace(-66, 240, 40)], 32, 0.22)
parts = [mat(bevel(up, 1.6, 3), M['olive'])]
_LB = [(-20, -24), (20, -30), (58, -30), (80, -40), (96, -66), (150, -66), (222, -62), (240, -30)]
lw = loft('lw', [(x, -8, _lin(_LB, x), 17) for x in _np.linspace(-20, 240, 44)], 32, 0.22)
cut(lw, box('c', 110, 210, -11, 11, -70, -30))
parts.append(mat(bevel(lw, 1.4, 3), M['olive']))
parts.append(mat(bevel(box('tc', 0, 205, -12, 12, 46, 51), 0.6, 2), M['dark']))
parts.append(mat(bevel(box('trun', 206, 242, -20.5, 20.5, -12, 46), 1.2, 3), M['gun']))
for sgn in (1, -1):
    br = prism('br', [(56, -18), (172, -18), (172, 50), (56, 50)], 'Y', *yy(sgn, 18.6, 22.5))
    cut(br, box('c', 70, 160, *yy(sgn, 17, 24), 2, 34))
    parts.append(mat(bevel(br, 0.8, 2), M['gun']))
    parts.append(ribbed('kn', 104, 136, 12, 24, *yy(sgn, 16.5, 20.5), 8, M['dark']))
    parts.append(mat(bevel(box('sl', 70, 160, *yy(sgn, 18.4, 19.6), -13, -7), 0.3, 1), M['dark']))
    parts.append(mat(bevel(box('lev', -20, 2, *yy(sgn, 18.6, 21.4), 10, 17), 0.5, 2), M['dark']))
    parts.append(mat(bevel(box('tag', 92, 150, *yy(sgn, 16.6, 18), -52, -40), 0.4, 1), M['gun']))
    for c in ((-50, 0), (40, -2), (180, 30), (180, -2), (225, -50), (66, 40), (162, 40)):
        parts.append(screw('pin', c, 2.3, *yy(sgn, 18.2 if c[0] < 56 or c[0] > 172 else 22.0, 19.8 if c[0] < 56 or c[0] > 172 else 23.2), M['dark']))
g = prism('guard', smooth([(28, -28), (62, -28), (66, -40), (60, -56), (36, -58), (26, -44)], 3), 'Y', -5, 5)
cut(g, prism('c', smooth([(33, -33), (57, -33), (60, -41), (55, -52), (38, -53), (31, -44)], 2), 'Y', -7, 7))
parts.append(mat(bevel(g, 1.0, 2), M['olive']))
_swap('Receiver', join('Recv2', parts))
for i, x0 in enumerate((126, 143, 160)):
    o = O['OpticLed%d' % (i + 1)]; o.data = mat(bevel(box('led', x0, x0 + 9, 19.0, 19.8, 36, 40), 0.2, 1), M['led']).data
for i in range(1, 4):
    for v in O['OpticLed%d' % i].data.vertices: v.co *= 0.001
o = O['OpticLed4']; o.data = mat(bevel(box('led', -34, -26, 19.0, 19.8, 6, 12), 0.2, 1), M['led']).data
for v in o.data.vertices: v.co *= 0.001
for n in ('OpticLed1', 'OpticLed2', 'OpticLed3', 'OpticLed4'): O[n].matrix_parent_inverse = O['Receiver'].matrix_world.inverted()
# ---- handguard: flat-topped shell, deep rear belly, ribbed underside, two slots
HG = [(234, 45, 1), (530, 45), (548, 30), (548, -10), (536, -38), (500, -42), (340, -40), (300, -57), (272, -55), (250, -30), (234, -12, 1)]
_HT = [(280, 38), (290, 45), (530, 45), (548, 30)]; _HB = [(280, -40), (288, -55), (304, -57), (340, -40), (500, -42), (536, -38), (548, -10)]
h = loft('hg', [(x, _lin(_HT, x), -6, 22 - 3 * sstep(480, 548, x) - 3 * sstep(292, 280, x)) for x in _np.linspace(280, 548, 54)], 32, 0.32)
cut(h, *[prism('c', stadium(cx, 13, 38, 10), 'Y', -30, 30) for cx in (417, 471)], cyl('c', (0, -1), 10, 220, 560, 'X', 24))
parts = [mat(bevel(h, 0.8, 2, 40), M['olive'])]
bl = loft('belly', [(x, -2, _lin(_HB, x), 20.5 - 3 * sstep(480, 548, x)) for x in _np.linspace(282, 546, 54)], 32, 0.5)
cut(bl, *[box('c', 338 + k * 9.5, 342.5 + k * 9.5, -30, 30, -60, -12) if False else box('c', 338 + k * 9.5, 342 + k * 9.5, -30, 30, _lin(_HB, 340 + k * 9.5) - 2, -12) for k in range(17)])
parts.append(mat(bevel(bl, 0.6, 2, 40), M['olive']))
band = loft('band', [(x, 49, 41, 14) for x in _np.linspace(296, 524, 30)], 24, 0.35)
parts.append(mat(bevel(band, 0.5, 2, 40), M['olive']))
cap = prism('cap', [(526, 47), (552, 30), (552, -12), (540, -40), (526, -42)], 'Y', -19, 19)
cut(cap, cyl('c', (0, -1), 9, 500, 560, 'X', 24))
parts.append(mat(bevel(cap, 2.0, 3), M['gun']))
for sgn in (1, -1):
    for c in ((380, 10), (512, 2), (300, -22)): parts.append(screw('hs', c, 2.6, *yy(sgn, 21.6, 23.2), M['dark']))
_swap('Handguard', join('Hg2', parts))
def _fit(name, x0, x1, z0, z1):
    o = O[name]; mw = o.matrix_world; vs = [mw @ v.co for v in o.data.vertices]
    ax0, ax1 = min(v.x for v in vs), max(v.x for v in vs); az0, az1 = min(v.z for v in vs), max(v.z for v in vs)
    inv = mw.inverted()
    for v, w in zip(o.data.vertices, vs):
        w.x = x0 / 1000 + (w.x - ax0) * (x1 - x0) / 1000 / (ax1 - ax0); w.z = z0 / 1000 + (w.z - az0) * (z1 - z0) / 1000 / (az1 - az0)
        v.co = inv @ w
st = []
for i in range(15):
    t = 118 * i / 14; k = t / 118
    st.append((t, 24 + 2 * k + 3 * sin(pi * k), -24 - 4 * k, 15.5 + 1.5 * sin(pi * k)))
g = loft('Grip2', st, 24, 0.6)
G0 = (2.0, -30.0); d = (-0.40, -0.917); f = (0.917, -0.40)
for v in g.data.vertices:
    t, z = v.co.x, v.co.z
    v.co.x = G0[0] + t * d[0] + z * f[0]; v.co.z = G0[1] + t * d[1] + z * f[1]
_swap('Grip', mat(g, M['cloth']))
O['Grip'].location = (0, 0, 0)
mg = O['Magazine']; mw = mg.matrix_world; inv = mw.inverted()
for v in mg.data.vertices:
    w = mw @ v.co; w.x -= 0.008; w.z = -0.020 + (w.z + 0.020) * 1.12; v.co = inv @ w
# gas tube + exposed barrel section between receiver and handguard
for n in ('led', 'led.001', 'led.002', 'led.003', 'fs', 'gb'):
    if n in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[n])
lg = strip_mesh([gear((0, 0), 13, 10.4, 8.8, 12), quad(-5.5, -2.8, -6.5, 0), quad(-1.3, 1.3, -6.5, 5), quad(2.8, 5.5, -6.5, 2), quad(-6.5, 6.5, -8, -7)])
dr = [place(lg, lambda u, v: (150 - u, 17.15, -42 + v)),
      place(text_mesh('CITY ARMORY', 44), lambda u, v: (48 - u, 19.15, 31 + v)), place(text_mesh('MASS-PROD', 36), lambda u, v: (44 - u, 19.15, 23 + v))]
O['Decal_Receiver'] = join('Decal_Receiver', dr); O['Decal_Receiver'].parent = O['Receiver']
dh = [place(text_mesh('MODEL C-G / PROD-UTIL', 70), lambda u, v: (352 - u, 22.25, 26 + v)),
      place(text_mesh('SN: DK-6784-B', 44), lambda u, v: (352 - u, 22.25, 18 + v)),
      place(text_mesh('CAL: 12.7mm E-AUTO', 60), lambda u, v: (352 - u, 22.25, 10 + v))]
O['Decal_Handguard'] = join('Decal_Handguard', dh); O['Decal_Handguard'].parent = O['Handguard']
for n in ('Decal_Receiver', 'Decal_Handguard'):
    for v in O[n].data.vertices: v.co *= 0.001
    O[n].matrix_parent_inverse = O[n].parent.matrix_world.inverted(); mat(O[n], M['decal']) if 'decal' in M else None
log('reshaped stock / optic / barrel')
