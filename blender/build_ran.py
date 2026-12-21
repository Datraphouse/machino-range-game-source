# RUSTY AZZ NUKE ("Crappy Exploder") scrap rocket launcher (Uncommon Grade). Ref: Uncommon Grade/Rusty Azz Nuke ref.jpg (top-left
# LEFT PROFILE, muzzle/warhead left) + Rusty Azz Nuke.jpg (3/4). Traced on refs/uncommon/ran_grid.png (crop 255,80-1085,350, x1.5).
# Scale: 1225 px warhead tip -> exhaust rim = 1164 mm. Warhead axis (bore) at grid y 172, launch tube axis y 140.
# Identity: spiked scrap-plate armour round the warhead, dented olive casing wrapped in canvas straps with buckles, rusty launch tube
# with a copper-stained exhaust bell and carry handle, diamond truss under the casing, olive trigger housing with stencil,
# cloth-wrapped fore grip and pistol grip, tall rear aperture sight, brass name plates.
# Run: blender -b --python build_ran.py -- [render] [bake] [quick]
import os, random
GID, ASSETS, GLB = 'ran', 'assets_uc_ran', 'ran.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2, radians
random.seed(41)

PX0, PY0, MMPX = 5, 172, 0.95
C0 = (-0.58, 0, -0.02)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.8, 2.3, 0.55), C0), 'side': (rel(0.0, 3.6, 0.0), C0), 'rear': (rel(-1.8, 2.1, 0.65), C0),
         'right': (rel(1.8, -2.7, 0.5), C0), 'detail': (rel(0.3, 0.8, 0.15), (-0.2, 0, 0.03))}
GROUPS = {'upper': ['Tube', 'Casing', 'Armour', 'Decals'], 'lower': ['Lower', 'Grip', 'Fore', 'Truss'], 'attach': ['Mag', 'Trigger', 'Straps']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
TZ = Z(140)                                                       # launch tube axis

def materials():
    base_materials()
    M['od'] = worn('ran_od', '#59613f', '#4a5134', metal=0.3, rough=0.68, wear='#b6b4a6', edge=2.8, patch=1.0, scratch=1.0, dirt=1.0, rust=0.45, pits=0.6, gouge=0.6, seed=901)
    M['rst'] = worn('ran_rust', '#4a3a30', '#3a2e26', metal=0.7, rough=0.62, wear='#8a7e72', edge=1.6, patch=0.6, scratch=0.9, dirt=1.0, rust=0.55, pits=1.0, gouge=0.8, rust_lo=0.6, seed=903)
    M['scrap'] = worn('ran_scrap', '#6e6c66', '#55524c', metal=1.0, rough=0.42, wear='#c8c6c0', wear_rough=0.22, edge=2.4, patch=0.9, scratch=1.0, dirt=0.9, rust=0.7, pits=0.8, gouge=0.9, rust_lo=0.5, seed=905)
    M['cu'] = worn('ran_cu', '#7a4a28', '#5e3a20', metal=1.0, rough=0.45, wear='#c08a5a', edge=1.4, patch=0.6, scratch=0.8, dirt=0.9, rust=0.3, seed=907)
    M['canvas'] = worn('ran_canvas', '#8a845e', '#6e6a4a', rough=0.9, wear='#b8b290', wear_metal=0.0, wear_rough=0.9, edge=1.2, patch=0.8, scratch=0.5, dirt=1.0, grain=0.2, seed=909)
    M['cloth'] = worn('ran_cloth', '#b8ae90', '#968c70', rough=0.92, wear='#d8d0b8', wear_metal=0.0, wear_rough=0.9, edge=1.0, patch=0.9, scratch=0.3, dirt=1.0, grain=0.3, seed=911)

def spike(base, d, L, r, m):
    """cone from base point (x,y,z) along unit direction d"""
    c = lathe('sp', [(0, 0), (0, r), (L * 0.15, r * 0.8), (L, 0.4), (L, 0)], 8)
    d = Vector(d).normalized(); q = Vector((1, 0, 0)).rotation_difference(d)
    for v in c.data.vertices: v.co = Vector(base) + q @ v.co
    return mat(c, m)

def ring_pts(cx, cz, r, n=12, jitter=0.0):
    return [(cx + (r + random.uniform(-jitter, jitter)) * cos(2 * pi * i / n), cz + (r + random.uniform(-jitter, jitter)) * sin(2 * pi * i / n)) for i in range(n)]

# ------------------------------------------------------------------ rusty launch tube, exhaust bell, carry handle
def build_tube():
    parts = [mat(lathe('Tube', [(X(1232), 44), (X(1232), 56), (X(1100), 56), (X(1092), 51), (X(540), 51), (X(540), 0)], 40, (0, TZ)), M['rst'])]
    parts.append(mat(lathe('bell', [(X(1232), 44.5), (X(1232), 57.5), (X(1110), 57.5), (X(1104), 52), (X(1104), 44.5)], 40, (0, TZ)), M['cu']))
    parts.append(mat(cyl('inner', (0, TZ), 44.6, X(1240), X(1100), 'X', 32), M['dark']))
    for x in (880, 960):                                           # weld seams / clamp rings
        parts.append(mat(lathe('seam', [(X(x + 8), 0), (X(x + 8), 52.6), (X(x), 52.6), (X(x), 0)], 40, (0, TZ)), M['rst']))
    for sgn in (1, -1):
        parts.append(mat(bevel(box('post', X(1210), X(1196), *yy(sgn, 4, 10), Z(92), Z(70)), 0.6, 1), M['dark']))
        parts.append(mat(bevel(box('post', X(1146), X(1132), *yy(sgn, 4, 10), Z(92), Z(70)), 0.6, 1), M['dark']))
    parts.append(mat(bevel(box('handle', X(1214), X(1128), -10, 10, Z(76), Z(68)), 0.8, 2), M['dark']))
    return join('Tube', parts)

# ------------------------------------------------------------------ olive casing: dented drum with damage plates + brass plate
def build_casing():
    prof = [(X(860), 0), (X(860), 58), (X(845), 66)]
    for i, px in enumerate(range(830, 300, -40)):
        prof.append((X(px), 70 + random.uniform(-3, 3)))
    prof += [(X(300), 66), (X(286), 56), (X(286), 0)]
    c = lathe('Casing', prof, 36, (0, Z(128)))
    for v in c.data.vertices:                                     # dents
        n = random.uniform(-1, 1)
        if random.random() < 0.18: v.co.y *= 1 - 0.06 * abs(n); v.co.z = Z(128) + (v.co.z - Z(128)) * (1 - 0.05 * abs(n))
    parts = [mat(bevel(c, 1.2, 1), M['od'])]
    for sgn in (1, -1):                                           # torn overlapping plates
        for px0 in (320, 440, 580, 700):
            w = random.uniform(90, 130); h = random.uniform(40, 70); top = random.uniform(56, 80)
            pts = [(px0, top), (px0 + w * 0.5, top - 6), (px0 + w, top + 4), (px0 + w - 8, top + h), (px0 + w * 0.4, top + h + 10), (px0 + 6, top + h - 4)]
            pl = _flat_prism('pl', PP(pts), 'Y', *yy(sgn, 62, 66))
            for v in pl.data.vertices:                             # wrap the plate onto the drum
                zr = v.co.z - Z(128); yr = v.co.y; ang = zr / 68.0
                rad = 68.0 + (abs(yr) - 62.0) + 2
                v.co.y = sgn * rad * cos(ang); v.co.z = Z(128) + rad * sin(ang)
            parts.append(mat(bevel(pl, 0.6, 1), M['od'] if px0 != 440 else M['scrap']))
            for k in range(3):
                cx = px0 + random.uniform(10, w - 10); cz = top + random.uniform(8, h)
                a = (Z(cz) - Z(128)) / 68.0
                parts.append(mat(cyl('rv', (0, 0), 2.6, 0, 3, 'Y', 8), M['steel']))
                rv = parts[-1]
                for v in rv.data.vertices:
                    rad = 70.5 + v.co.y; v.co.y = sgn * rad * cos(a); v.co.x += X(cx); v.co.z = Z(128) + rad * sin(a) + v.co.z
    # brass name plate (left)
    pl = kplate([(536, 92), (612, 92), (612, 118), (536, 118)], 1, 66, 1.6, M['brass'], ch=2)
    parts.append(pl)
    return join('Casing', parts)

# ------------------------------------------------------------------ scrap armour round the warhead + spikes
def build_armour():
    parts = []
    for k in range(14):                                            # jagged plates fanned round the warhead casing
        a0 = 2 * pi * k / 14 + random.uniform(-0.15, 0.15)
        L0, L1 = random.uniform(66, 100), random.uniform(260, 305)
        pts = [(X(L1), -20), (X(L1 - 30), 24), (X((L0 + L1) / 2), 32 + random.uniform(-6, 6)), (X(L0 + 10), 18), (X(L0), -12), (X((L0 + L1) / 2), -30)]
        pl = _flat_prism('ap', pts, 'Z', 0, 2.5)
        for v in pl.data.vertices:
            x, y, z = v.co.x, v.co.y, v.co.z
            t = (x - X(70)) / (X(300) - X(70))                     # radius grows toward the casing
            rad = 52 + 22 * min(max(t, 0), 1) + z
            ang = a0 + y / 70.0
            v.co.y = rad * cos(ang); v.co.z = Z(150) + rad * sin(ang)
        parts.append(mat(bevel(pl, 0.5, 1), M['scrap'] if k % 3 else M['rst']))
    parts.append(mat(lathe('ring', [(X(300), 0), (X(300), 58), (X(80), 46), (X(80), 0)], 32, (0, Z(150))), M['rst']))
    for k in range(22):                                            # spikes
        x = random.uniform(70, 300) if k < 14 else random.uniform(320, 840)
        ang = random.uniform(-0.3, pi + 0.3) if k >= 14 else random.uniform(0, 2 * pi)
        if k >= 14: ang = random.uniform(0.35, pi - 0.35)          # casing spikes point up-ish
        rad = 50 + 22 * min(max((x - 70) / 230, 0), 1) if k < 14 else 66
        cz = Z(150) if k < 14 else Z(128)
        base = (X(x), rad * cos(ang), cz + rad * sin(ang))
        d = (random.uniform(0.6, 1.2) if k < 14 else random.uniform(-0.2, 0.8), cos(ang), sin(ang))
        parts.append(spike(base, d, random.uniform(45, 85), random.uniform(3.5, 6), M['rst']))
    return join('Armour', parts)

# ------------------------------------------------------------------ warhead (the 'magazine': reloaded from the front)
def build_mag():
    parts = [mat(lathe('Mag', [(X(300), 0), (X(300), 30), (X(90), 30), (X(80), 26), (X(80), 0)], 32, (0, 0)), M['cu'])]
    parts.append(mat(lathe('nose', [(X(82), 0), (X(82), 24), (X(40), 14), (X(8), 3), (X(5), 0)], 32, (0, 0)), M['steel']))
    parts.append(mat(lathe('band', [(X(130), 0), (X(130), 31.2), (X(118), 31.2), (X(118), 0)], 32, (0, 0)), M['dark']))
    return join('Mag', parts)

# ------------------------------------------------------------------ diamond truss under the casing
def build_truss():
    parts = []
    for sgn in (1, -1):
        t = _flat_prism('tr', PP([(200, 178), (550, 178), (550, 222), (200, 222)]), 'Y', *yy(sgn, 44, 50))
        cs = []
        for i in range(7):
            x = 225 + 46 * i
            cs.append(_flat_prism('c', PP([(x, 200), (x + 18, 184), (x + 36, 200), (x + 18, 216)]), 'Y', *yy(sgn, 30, 60)))
        cut(t, *cs)
        parts.append(mat(bevel(t, 0.8, 1), M['rst']))
    parts.append(mat(bevel(box('keel', X(550), X(200), -46, 46, Z(224), Z(216)), 0.8, 1), M['rst']))
    return join('Truss', parts)

# ------------------------------------------------------------------ olive trigger housing, guard, grips
def build_lower():
    lw = prism('Lower', cp([(500, 196), (890, 196), (890, 222), (862, 240), (760, 240), (740, 290), (600, 290), (580, 244), (500, 236)], 5), 'Y', -36, 36)
    parts = [mat(bevel(lw, 1.6, 2), M['od'])]
    g = prism('guard', cp([(600, 288), (600, 300), (606, 330), (690, 330), (690, 320), (614, 320), (612, 288)], 2), 'Y', -6, 6)
    parts.append(mat(bevel(g, 0.8, 2), M['od']))
    for sgn in (1, -1):
        parts.append(kplate([(520, 204), (590, 204), (590, 228), (520, 228)], sgn, 35.8, 1.2, M['brass'], ch=2))
        for c in ((510, 206), (880, 206), (610, 282), (730, 282), (880, 232)):
            parts.append(kpin(c, sgn, 36, 2.8, M['steel']))
        parts.append(kplate([(800, 200), (870, 200), (870, 232), (800, 232)], sgn, 35.8, 1.2, M['dark'], ch=3))
    rs = prism('rsight', cp([(770, 66), (798, 66), (796, 30), (790, 4), (776, 4), (772, 30)], 2), 'Y', -4, 4)        # tall rear aperture
    cut(rs, cyl('c', P(783, 22), 5.5, -10, 10, 'Y', 16))
    parts.append(mat(bevel(rs, 0.5, 2), M['dark']))
    parts.append(mat(bevel(box('rsb', X(810), X(756), -12, 12, Z(70), Z(60)), 0.6, 2), M['dark']))
    fs = prism('fsight', cp([(300, 60), (316, 60), (312, 22), (304, 22)], 1), 'Y', -3, 3)          # scrap front post, tip on the aperture line
    parts.append(mat(bevel(fs, 0.4, 1), M['dark']))
    return join('Lower', parts)

def wrap_grip(name, pts, hw, m_body):
    g = prism(name, smooth(PP(pts), 1), 'Y', -hw, hw)
    parts = [mat(bevel(g, 2.4, 3), m_body)]
    return parts

def build_grip():
    parts = wrap_grip('Grip', [(690, 286), (742, 286), (774, 382), (770, 396), (724, 398), (706, 372)], 17, M['cloth'])
    for k in range(5):                                             # bandage turns (raised bands)
        a = 300 + 18 * k
        parts.append(mat(bevel(prism('wr', PP([(694 + 0.33 * (a - 286), a), (746 + 0.33 * (a - 286), a - 4), (748 + 0.33 * (a - 286), a + 6), (696 + 0.33 * (a - 286), a + 10)]), 'Y', -18.4, 18.4), 1.2, 2), M['cloth']))
    parts.append(mat(bevel(box('cap', X(772), X(722), -16, 16, Z(400), Z(388)), 1.0, 2), M['dark']))
    return join('Grip', parts)

def vlathe(name, z0, z1, r, cx, m, segs=20):
    """vertical solid of revolution (axis Z through x = cx) from z0 to z1"""
    o = lathe(name, [(min(z0, z1), 0), (min(z0, z1), r), (max(z0, z1), r), (max(z0, z1), 0)], segs, (0, 0))
    for v in o.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z
        v.co.x, v.co.y, v.co.z = cx + z, -y, x
    return mat(o, m)

def build_fore():
    parts = [vlathe('Fore', Z(392), Z(232), 17, X(435), M['cloth'])]
    parts.append(mat(bevel(box('mount', X(462), X(408), -22, 22, Z(240), Z(214)), 1.0, 2), M['rst']))
    for k in range(6):
        zz = Z(256 + 22 * k)
        parts.append(vlathe('wr', zz - 5, zz + 5, 18.6, X(435), M['cloth']))
    parts.append(vlathe('cap', Z(402), Z(390), 18, X(435), M['dark']))
    return join('Fore', parts)

# ------------------------------------------------------------------ canvas straps + buckles
def build_straps():
    parts = []
    for px, cz, r in ((228, Z(150), 74), (340, Z(128), 72), (708, Z(128), 72), (1024, TZ, 54), (1084, TZ, 54)):
        parts.append(mat(lathe('st', [(X(px + 12), 0), (X(px + 12), r), (X(px - 12), r), (X(px - 12), 0)], 32, (0, cz)), M['canvas']))
        parts.append(mat(bevel(box('buckle', X(px + 14), X(px - 14), r - 2, r + 4, cz - 14, cz + 14), 0.6, 1), M['steel']))
        cut(parts[-1], box('c', X(px + 8), X(px - 8), r - 6, r + 8, cz - 8, cz + 8))
    for px, top, ln in ((228, 210, 70), (1024, 190, 40)):           # hanging tails
        parts.append(mat(bevel(box('tail', X(px + 11), X(px - 11), 52, 56, Z(top + ln), Z(top)), 0.6, 1), M['canvas']))
    return join('Straps', parts)

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Casing'] = build_casing(); O['Armour'] = build_armour(); O['Mag'] = build_mag(); O['Truss'] = build_truss(); log('upper')
    O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Fore'] = build_fore(); O['Straps'] = build_straps(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(640, 286), (650, 286), (656, 304), (650, 318), (642, 316), (646, 302)]), 1), 'Y', -3, 3), 0.5, 2), M['steel'])
    d = [place(text_mesh('CRAPPY', 48), lambda u, v: (X(574) - u, 67.8, Z(100) + v)), place(text_mesh('EXPLODER', 56), lambda u, v: (X(574) - u, 67.8, Z(111) + v))]
    for sgn in (1, -1):
        d.append(place(text_mesh('CRAPPY EXPLODER', 80), lambda u, v, s=sgn: (X(680) - s * u, s * 36.15, Z(212) + v)))
        d.append(place(text_mesh('SU MK-4  // RAN-45', 64), lambda u, v, s=sgn: (X(680) - s * u, s * 36.15, Z(224) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(783), 1), round(Z(22), 1))
    return finish(O, 'RustyAzzNuke', dict(Decals='Casing'), {'Trigger': P3(644, 286), 'Mag': P3(300, 172)})

run(build_all, 'ran')
