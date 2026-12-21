# HEAD POPPA ("Junk Flanker" pump shotgun, Uncommon Grade). Ref: Uncommon Grade/head poppa ref.jpg (top-left LEFT PROFILE, muzzle left)
# + head poppa.jpg (3/4). Traced on refs/uncommon/hpp_grid.png (crop 12,100-680,305, x2). Muzzle face px 66, bore y 130.
# Scale: 1250 px muzzle -> butt = 1000 mm (full-length pump gun band).
# Identity: barrel buried in a lumpy crusted-rust shroud studded with rusty spikes and welded rhombus frames, two crossed dark-green
# canvas straps, dark steel shield-shaped muzzle cap (big bore over the magazine-tube bore), olive receiver with a stamped side plate,
# olive pump forend with dimples on the magazine tube, olive pistol grip with dark rubber panel, slanted stock tube wrapped in a
# dark sleeve, grey sheet-steel box stock with a top cheek bar, strap, screws, slot and rubber butt pad.
# Emblem: the ref's stock logo is a third-party trademark -> replaced by an original stencilled 'JF' mark.
# Run: blender -b --python build_hpp.py -- [render] [bake] [quick]
import os, random
GID, ASSETS, GLB = 'hpp', 'assets_uc_hpp', 'hpp.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())
from math import atan2, exp
random.seed(77)

PX0, PY0, MMPX = 66, 130, 0.8
C0 = (-0.48, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(1.5, 1.95, 0.45), C0), 'side': (rel(0.0, 3.0, 0.0), C0), 'rear': (rel(-1.5, 1.8, 0.55), C0),
         'right': (rel(1.5, -2.3, 0.42), C0), 'detail': (rel(0.45, 0.6, 0.12), (-0.12, 0, 0.0))}
GROUPS = {'upper': ['Shroud', 'Front', 'Receiver', 'Spikes', 'Decals'], 'lower': ['Stock', 'Grip', 'Tube', 'Straps'], 'attach': ['Pump', 'Trigger']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]
def cp(pts, ch): return chamfer_poly(PP(pts), ch)
CZ, R = Z(139), 49.0                                                 # shroud axis / radius
MZ = Z(217)                                                          # magazine tube axis

def materials():
    base_materials()
    M['crust'] = worn('hpp_crust', '#4a2420', '#2c1512', metal=0.2, rough=0.82, wear='#6a4038', wear_metal=0.3, edge=1.2, patch=1.0, scratch=0.6, dirt=1.0, rust=0.6, pits=1.0, gouge=1.0, rust_lo=0.55, seed=1101)
    M['od'] = worn('hpp_od', '#5a5c3e', '#4a4c32', metal=0.35, rough=0.55, wear='#b4b2a2', edge=2.4, patch=0.8, scratch=1.0, dirt=0.9, rust=0.2, seed=1103)
    M['cap'] = worn('hpp_cap', '#3e4246', '#30343a', metal=1.0, rough=0.42, wear='#a8acb0', wear_rough=0.24, edge=2.2, patch=0.6, scratch=1.0, dirt=0.8, rust=0.25, pits=0.6, seed=1105)
    M['sheet'] = worn('hpp_sheet', '#808280', '#686a68', metal=1.0, rough=0.38, wear='#d4d6d4', wear_rough=0.2, edge=2.0, patch=0.9, scratch=1.0, dirt=0.9, rust=0.3, pits=0.5, seed=1107)
    M['spike'] = worn('hpp_spike', '#5a4030', '#40302a', metal=0.8, rough=0.55, wear='#9a8a7a', edge=1.4, patch=0.6, scratch=0.8, dirt=0.9, rust=0.7, pits=0.8, rust_lo=0.5, seed=1109)
    M['strap'] = worn('hpp_strap', '#343b2e', '#262c22', rough=0.92, wear='#6a7458', wear_metal=0.0, wear_rough=0.9, edge=1.2, patch=0.9, scratch=0.4, dirt=1.0, grain=0.25, seed=1111)

def rod(p0, p1, r, m, segs=24, prof=None):
    """solid of revolution between two points (prof = [(t 0..1, r)] optional)"""
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length
    pr = [(0, 0)] + [(t * L, rr) for t, rr in (prof or [(0, r), (1, r)])] + [(L, 0)]
    o = lathe('rod', pr, segs)
    q = Vector((1, 0, 0)).rotation_difference((p1 - p0).normalized())
    for v in o.data.vertices: v.co = p0 + q @ v.co
    return mat(o, m)

def spike(base, d, L, r, m):
    c = lathe('sp', [(0, 0), (0, r), (L * 0.15, r * 0.8), (L, 0.35), (L, 0)], 8)
    d = Vector(d).normalized(); q = Vector((1, 0, 0)).rotation_difference(d)
    for v in c.data.vertices: v.co = Vector(base) + q @ v.co
    return mat(c, m)

def wrap(ob, sgn, rad0=R):
    """map a flat Y-prism lying at |y|~rad onto the shroud cylinder (side sgn)"""
    for v in ob.data.vertices:
        zr = v.co.z - CZ; a = zr / rad0; rad = abs(v.co.y)
        v.co.y = sgn * rad * cos(a); v.co.z = CZ + rad * sin(a)
    return ob

# ------------------------------------------------------------------ crusted rust shroud (lumpy lathe + blobs)
def build_shroud():
    prof = [(X(930), 0), (X(945), 18), (X(938), 34), (X(915), 45)]
    for px in range(900, 74, -6): prof.append((X(px), R))
    prof += [(X(74), R - 3), (X(70), 0)]
    s = lathe('Shroud', prof, 72, (0, CZ))
    blobs = []
    for k in range(560):                                             # crust nodules (+) and corroded pits (-)
        bx = random.uniform(80, 935); ba = random.uniform(-pi, pi)
        h = random.uniform(1.8, 6.5) if k % 3 else -random.uniform(1.5, 3.5)
        blobs.append((X(bx), ba, random.uniform(3.0, 9.0), h))
    for v in s.data.vertices:
        dy, dz = v.co.y, v.co.z - CZ; rr = (dy * dy + dz * dz) ** 0.5
        if rr < 20: continue
        a = atan2(dz, dy); add = 0.0
        for bx, ba, bw, h in blobs:
            ddx = v.co.x - bx
            if abs(ddx) > 2.5 * bw: continue
            da = (a - ba + pi) % (2 * pi) - pi
            d2 = ddx * ddx + (da * R) ** 2
            if d2 < 6.25 * bw * bw: add += h * exp(-d2 / (bw * bw))
        add += 0.6 * sin(v.co.x * 0.21 + a * 5.0) * sin(v.co.x * 0.07 - a * 3.0)
        f = (rr + add) / rr
        v.co.y = dy * f; v.co.z = CZ + dz * f
    parts = [mat(s, M['crust'])]
    for sgn in (1, -1):                                              # welded rhombus frames (bar outline)
        for cx, cy, w, h in (((325, 135, 58, 18) if sgn > 0 else (360, 128, 52, 17)), ((605, 104, 46, 14) if sgn > 0 else (650, 112, 46, 15))):
            out = PP([(cx - w, cy), (cx, cy - h), (cx + w, cy), (cx, cy + h)])
            fr = _flat_prism('rh', out, 'Y', *yy(sgn, R + 2.2, R + 5.4))
            cut(fr, _flat_prism('c', PP([(cx - w + 13, cy), (cx, cy - h + 5), (cx + w - 13, cy), (cx, cy + h - 5)]), 'Y', *yy(sgn, R - 2, R + 9)))
            parts.append(mat(bevel(wrap(fr, sgn), 0.5, 1), M['spike']))
        for pts in ([(765, 150), (812, 142), (820, 170), (790, 186), (770, 176)], [(150, 104), (186, 98), (196, 120), (160, 126)]):    # scrap plates
            pl = _flat_prism('pl', PP(pts), 'Y', *yy(sgn, R + 1.5, R + 3.6))
            parts.append(mat(bevel(wrap(pl, sgn), 0.5, 1), M['sheet']))
            for c in pts[:2]:
                parts.append(mat(bevel(wrap(_flat_prism('rv', circ(P(c[0] + 8, c[1] + 8)[0], P(c[0] + 8, c[1] + 8)[1], 1.8, 8), 'Y', *yy(sgn, R + 3.2, R + 4.6)), sgn), 0.3, 1), M['steel']))
    fin = prism('fin', PP([(640, 84), (690, 70), (672, 128)]), 'Y', -1.6, 1.6)          # upright triangular shard on top
    parts.append(mat(bevel(fin, 0.4, 1), M['sheet']))
    rs = prism('rsight', cp([(792, 80), (832, 80), (830, 56), (794, 56)], 2), 'Y', -11, 11)  # rear notch block welded to the crust
    cut(rs, box('c', X(840), X(786), -2.6, 2.6, Z(66), Z(48)))
    parts.append(mat(bevel(rs, 0.5, 2), M['cap']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ dark steel muzzle cap: shield shape, bore over tube bore
def shield():
    pts = []
    for i in range(15):                                              # round top around the bore
        a = pi * i / 14
        pts.append((38 * cos(a), 38 * sin(a)))
    pts += [(-38, -20), (-26, Z(232) + 6), (-22, Z(262)), (22, Z(262)), (26, Z(232) + 6), (38, -20)]
    return pts

def build_front():
    f = prism('Front', chamfer_poly(shield(), 4), 'X', X(102), X(66))
    cut(f, cyl('c', (0, 0), 11.5, X(140), X(60), 'X', 32), cyl('c', (0, MZ), 6.2, X(140), X(60), 'X', 20))
    parts = [mat(bevel(f, 1.6, 3), M['cap'])]
    parts.append(mat(lathe('crown', [(X(64), 11.5), (X(64), 17.5), (X(70), 17.5), (X(72), 11.5)], 32, (0, 0)), M['steel']))
    parts.append(mat(lathe('mcrown', [(X(64), 6.2), (X(64), 10.5), (X(70), 10.5), (X(72), 6.2)], 20, (0, MZ)), M['steel']))
    parts.append(mat(cyl('bore', (0, 0), 11.6, X(400), X(80), 'X', 24), M['dark']))
    for sgn in (1, -1):
        for c in ((84, 150), (84, 240)):
            parts.append(kpin(c, sgn, 24 if c[1] > 200 else 37.6, 2.2, M['steel']))
    fp = prism('fpost', cp([(84, 84), (100, 84), (97, 60), (88, 60)], 1), 'Y', -2.2, 2.2)      # front post, tip level with the notch shoulders (y 60 sight line)
    parts.append(mat(bevel(fp, 0.3, 1), M['cap']))
    parts.append(mat(bevel(box('fpb', X(108), X(78), -7, 7, Z(88), Z(80)), 0.6, 1), M['cap']))
    return join('Front', parts)

# ------------------------------------------------------------------ magazine tube + pump forend
def build_tube():
    parts = [mat(lathe('Tube', [(X(100), 0), (X(100), 16.5), (X(884), 16.5), (X(884), 0)], 32, (0, MZ)), M['od'])]
    for x in (130, 860):
        parts.append(mat(lathe('band', [(X(x + 8), 0), (X(x + 8), 17.6), (X(x), 17.6), (X(x), 0)], 32, (0, MZ)), M['cap']))
    return join('Tube', parts)

def build_pump():
    p = prism('Pump', chamfer_poly([(-30, Z(196)), (30, Z(196)), (34, Z(206)), (34, Z(232)), (24, Z(244)), (-24, Z(244)), (-34, Z(232)), (-34, Z(206))], 3), 'X', X(442), X(262))
    cut(p, cyl('c', (0, MZ), 16.8, X(460), X(240), 'X', 32))
    cs = []
    for sgn in (1, -1):
        for i in range(8):
            for j, zz in enumerate((210, 222, 234)):
                cx = 285 + 19 * i + (9 if j == 1 else 0)
                if cx > 425: continue
                cs.append(cyl('c', P(cx, zz), 2.0, *yy(sgn, 33.0, 40), 'Y', 8))
    cut(p, *cs)
    for sgn in (1, -1):
        kgroove(p, [(268, 202), (436, 202)], sgn, 34, 1.2, 0.8)
    parts = [mat(bevel(p, 1.6, 3), M['od'])]
    for x in (262, 434):
        parts.append(mat(bevel(prism('pr', chamfer_poly([(-31, Z(195)), (31, Z(195)), (35, Z(206)), (35, Z(233)), (25, Z(245.5)), (-25, Z(245.5)), (-35, Z(233)), (-35, Z(206))], 3), 'X', X(x + 8), X(x)), 0.6, 2), M['od']))
    return join('Pump', parts)

# ------------------------------------------------------------------ olive receiver, side plate, guard
def build_receiver():
    r = prism('Receiver', cp([(600, 172), (890, 108), (944, 104), (1040, 158), (1042, 212), (1004, 232), (880, 238), (600, 238)], 5), 'Y', -26, 26)
    cut(r, prism('c', cp([(905, 188), (975, 188), (975, 204), (905, 204)], 3), 'Y', *yy(-1, 20, 40)))      # ejection port (right)
    for sgn in (1, -1):
        kgroove(r, [(890, 226), (1000, 226)], sgn, 26, 1.2, 0.8)
    parts = [mat(bevel(r, 1.4, 2), M['od'])]
    for sgn in (1, -1):
        parts.append(kplate([(640, 180), (772, 180), (772, 214), (640, 214)], sgn, 25.8, 1.0, M['cap'], ch=2))      # stamped side plate
        parts.append(kplate([(930, 140), (1000, 166), (1000, 182), (930, 182)], sgn, 25.8, 0.8, M['od'], ch=3, rim=1.2, depth=0.5))
        parts.append(kpin((960, 156), sgn, 26.4, 3.4, M['cap'])); parts.append(kpin((1020, 200), sgn, 26, 2.2, M['steel']))
        parts.append(kpin((895, 230), sgn, 26, 2.2, M['steel']))
    parts.append(mat(bevel(box('bolt', X(972), X(908), -22, -20, Z(202), Z(190)), 0.4, 1), M['steel']))
    g = prism('guard', cp([(866, 228), (878, 228), (886, 244), (932, 246), (946, 232), (954, 236), (938, 256), (888, 256), (876, 266), (864, 264)], 2), 'Y', -5, 5)
    cut(g, prism('c', cp([(884, 236), (940, 236), (930, 250), (890, 250)], 3), 'Y', -8, 8))
    parts.append(mat(bevel(g, 0.7, 2), M['od']))
    return join('Receiver', parts)

def build_grip():
    g = prism('Grip', smooth(PP([(928, 236), (1004, 230), (1012, 262), (1042, 360), (1036, 384), (992, 394), (978, 380), (954, 304), (944, 292), (950, 276), (936, 266), (924, 252)]), 1), 'Y', -16, 16)
    parts = [mat(bevel(g, 2.4, 3), M['od'])]
    for sgn in (1, -1):
        pl = kplate([(972, 274), (1000, 266), (1026, 360), (1000, 372)], sgn, 15.6, 1.4, M['rubber'], ch=4)
        cut(pl, *[_flat_prism('c', [(P(990 + 0.27 * (zz - 270), zz)[0] - 12, P(0, zz)[1]), (P(990 + 0.27 * (zz - 270), zz)[0] + 12, P(0, zz)[1]), (P(990 + 0.27 * (zz - 270), zz)[0] + 12, P(0, zz + 3)[1]), (P(990 + 0.27 * (zz - 270), zz)[0] - 12, P(0, zz + 3)[1])], 'Y', *yy(sgn, 16.4, 20)) for zz in range(282, 360, 9)])
        parts.append(pl)
    parts.append(mat(bevel(box('cap', X(1040), X(990), -14, 14, Z(394), Z(386)), 0.8, 2), M['cap']))
    return join('Grip', parts)

# ------------------------------------------------------------------ stock tube + grey sheet-steel box stock
def build_stock():
    parts = [rod(P3(1030, 186), P3(1160, 216), 14, M['od'], 28)]
    parts.append(rod(P3(1030, 184), P3(1080, 196), 17.5, M['strap'], 28))       # dark sleeve wrap
    for k in range(3):
        a = 1034 + 15 * k
        parts.append(rod(P3(a, 185 + 0.24 * (a - 1030)), P3(a + 5, 186 + 0.24 * (a - 1030)), 18.6, M['strap'], 28))
    s = prism('Stock', cp([(1106, 90), (1302, 86), (1314, 98), (1316, 326), (1302, 340), (1256, 340), (1134, 270), (1134, 150), (1110, 148), (1102, 120)], 8), 'Y', -34, 34)
    cut(s, prism('c', cp([(1150, 100), (1290, 100), (1290, 136), (1150, 136)], 6), 'Y', *yy(1, 30, 40)),
        prism('c', cp([(1150, 100), (1290, 100), (1290, 136), (1150, 136)], 6), 'Y', *yy(-1, 30, 40)))           # cheek-bar side recess
    for sgn in (1, -1):
        kgroove(s, [(1140, 148), (1300, 148)], sgn, 34, 1.4, 1.0)
        kgroove(s, [(1150, 232), (1296, 232)], sgn, 34, 1.2, 0.8)
    parts.append(mat(bevel(s, 2.0, 3), M['sheet']))
    for sgn in (1, -1):
        parts.append(kplate([(1150, 240), (1300, 240), (1300, 322), (1258, 330), (1150, 272)], sgn, 33.8, 1.2, M['sheet'], ch=4))
        parts.append(kslot((1206, 262), 26, 8, sgn, 34.8, 1.0, M['dark']))
        for c in ((1290, 250), (1272, 296), (1292, 112), (1160, 160)):
            parts.append(screw('ss', P(*c), 3.0, *yy(sgn, 35.0, 36.4), M['dark']))
        parts.append(kplate([(1230, 160), (1300, 160), (1300, 222), (1230, 222)], sgn, 33.8, 0.8, M['sheet'], ch=4, rim=1.2, depth=0.5))
    pad = prism('pad', chamfer_poly([(-30, Z(92)), (30, Z(92)), (32, Z(110)), (32, Z(334)), (22, Z(342)), (-22, Z(342)), (-32, Z(334)), (-32, Z(110))], 6), 'X', X(1328), X(1314))
    cut(pad, *[box('c', X(1340), X(1324), -26, 26, Z(116 + 14 * k + 5), Z(116 + 14 * k)) for k in range(16) if k != 7])
    parts.append(mat(bevel(pad, 1.2, 2), M['rubber']))
    # diagonal canvas strap round the stock
    band = [(1176, 82), (1224, 82), (1146, 274), (1102, 266)]
    st = prism('st', PP(band), 'Y', -36.2, 36.2)
    cut(st, prism('c', PP([(1092, 150), (1133, 151), (1133, 290), (1092, 290)]), 'Y', -40, 40))
    parts.append(mat(bevel(st, 0.6, 1), M['strap']))
    return join('Stock', parts)

# ------------------------------------------------------------------ crossed canvas straps round shroud + magazine tube
def build_straps():
    parts = []
    zc = (Z(76) + Z(240)) / 2; rv = (Z(76) - Z(240)) / 2 + 2.5; rh = R + 3.5
    for px, k in ((200, -0.34), (540, 0.36)):
        st = lathe('st', [(X(px + 26), rv), (X(px - 26), rv), (X(px - 26), rv - 3.6), (X(px + 26), rv - 3.6)], 48, (0, zc))
        for v in st.data.vertices:
            v.co.y *= rh / rv
            v.co.x += (v.co.z - zc) * k
        st.data.polygons.foreach_set('use_smooth', [False] * len(st.data.polygons))
        parts.append(mat(bevel(st, 0.5, 1), M['strap']))
    return join('Straps', parts)

# ------------------------------------------------------------------ rusty spikes
def build_spikes():
    parts = []
    def on(px, ang, rad=R + 1): return (X(px), rad * cos(ang), CZ + rad * sin(ang))
    for k in range(13):                                              # muzzle-end crown, raking forward
        ang = 2 * pi * k / 13 + random.uniform(-0.2, 0.2)
        if abs(ang - 3 * pi / 2) < 0.4 or abs(ang - 3 * pi / 2 - 2 * pi) < 0.4: continue
        px = random.uniform(84, 150)
        d = (random.uniform(0.9, 1.6), cos(ang), sin(ang))
        parts.append(spike(on(px, ang), d, random.uniform(55, 95), random.uniform(4.5, 6.5), M['spike']))
    for k in range(12):                                              # flanks, raking back
        sgn = 1 if k % 2 else -1
        ang = (0 if sgn > 0 else pi) + random.uniform(-0.7, 0.9) * (1 if sgn > 0 else -1)
        px = random.uniform(240, 760)
        d = (-random.uniform(0.6, 1.4), cos(ang), sin(ang) + 0.2)
        parts.append(spike(on(px, ang), d, random.uniform(40, 75), random.uniform(3.6, 5.2), M['spike']))
    for k in range(8):                                               # rear crown, up/back
        ang = random.uniform(0.25, pi - 0.25)
        if abs(ang - pi / 2) < 0.2: ang += 0.35
        px = random.uniform(830, 905)
        d = (-random.uniform(0.6, 1.3), cos(ang), sin(ang))
        parts.append(spike(on(px, ang, R - 2), d, random.uniform(45, 75), random.uniform(4.0, 5.6), M['spike']))
    return join('Spikes', parts)

def build_all():
    materials()
    O = {}
    O['Shroud'] = build_shroud(); O['Front'] = build_front(); O['Spikes'] = build_spikes(); log('upper')
    O['Tube'] = build_tube(); O['Pump'] = build_pump(); O['Straps'] = build_straps(); log('mid')
    O['Receiver'] = build_receiver(); O['Grip'] = build_grip(); O['Stock'] = build_stock(); log('lower')
    O['Trigger'] = mat(bevel(prism('Trigger', smooth(PP([(900, 226), (908, 226), (914, 240), (910, 250), (903, 249), (906, 240)]), 1), 'Y', -2.4, 2.4), 0.4, 2), M['steel'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('JUNK FLANKER', 92), lambda u, v, s=sgn: (X(706) - s * u, s * 26.95, Z(192) + v)))
        d.append(place(text_mesh('HP-12 // SCRAPWORKS', 96), lambda u, v, s=sgn: (X(706) - s * u, s * 26.95, Z(203) + v)))
        d.append(place(text_mesh('JF', 34), lambda u, v, s=sgn: (X(1265) - s * u, s * 34.85, Z(188) + v)))
        d.append(place(text_mesh('SAFE  FIRE', 36), lambda u, v, s=sgn: (X(966) - s * u, s * 26.95, Z(172) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    log('sight', round(X(812), 1), round(Z(60), 1))
    return finish(O, 'HeadPoppa', dict(Decals='Receiver'), {'Trigger': P3(904, 226), 'Pump': P3(352, 196)})

run(build_all, 'hpp')
