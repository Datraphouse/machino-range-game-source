# GUNBLADE - Mythic dieselpunk sidearm with an under-slung energy longsword. Ref: "Gunblade ref.jpg" side/top/rear sheet
# (+ "Gunblade.jpg" 3/4), traced on refs/myth/gbl_gridA/B_grid.png. Image px U = x, V = y. Upper bore V 103.
#  over-under octagonal barrels 747-800 (V 103 / 148, r 20/18) + guide rod 723-900 (V 130); knurled jacket 800-980 (V 73-180)
#  with bronze collars; slide 980-1243 (V 87-153) with slash vents, GUNBLADE stamp, bronze U-strap 1113-1123, rear sight
#  1150, hammer disc 1153/130, swept spike horn + tail ledge; frame 975-1100 + trigger guard 987-1080 (V 193-243);
#  walnut grip 1080-1218 down to V 383 with checkered panel + medallion; power housing 753-1000 (V 180-393) with arch cut;
#  bronze linkage (ball joint 923/180, twin bars, piston); guard + octagonal collar 700-790; blade 52-720 (V 303-360,
#  centre 331) with fuller, vent slits, plasma core; plasma conduit 720-965 curving down to a terminal.
# Moving parts: RecoilSlide (racks each shot), RecoilHammer, Mag (baseplate), Trigger. 1191 px ~ 584 mm -> 0.49 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'gbl', 'assets_leg_gbl', 'gbl.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 747, 103, 0.49
C0 = (0.05, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 0.95, C0[1] + dy * 0.95, C0[2] + dz * 0.95)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Shroud', 'RecoilSlide', 'RecoilHammer', 'Linkage'], 'lower': ['Frame', 'Housing', 'Trigger', 'Mag'], 'attach': ['Grip', 'Blade']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ, BZ2 = 103, 148

def checker(m, light, scale):
    nt = m.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale
    nt.links.new(tc.outputs['Object'], ck.inputs['Vector'])
    ck.inputs['Color1'].default_value = (0, 0, 0, 1); ck.inputs['Color2'].default_value = (1, 1, 1, 1)
    src = bs.inputs['Base Color'].links[0].from_socket if bs.inputs['Base Color'].links else None
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(ck.outputs['Fac'], mx.inputs[0])
    if src: nt.links.new(src, mx.inputs[6])
    else: mx.inputs[6].default_value = bs.inputs['Base Color'].default_value
    h = light.lstrip('#'); c = [((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (0, 2, 4)]
    mx.inputs[7].default_value = (*c, 1); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; nt.links.new(ck.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m

def materials():
    base_materials()
    M['gm'] = wornH('gbl_gm', '#323335', '#26272a', metal=0.85, rough=0.48, wear='#5c5e62', edge=0.45, scratch=0.25, dirt=0.55, seed=19101)
    M['stl'] = wornH('gbl_stl', '#4a4c50', '#3a3c40', metal=0.95, rough=0.4, wear='#76787c', edge=0.45, scratch=0.3, dirt=0.5, seed=19102)
    M['knurl'] = checker(wornH('gbl_kn', '#222325', '#1a1b1d', metal=0.85, rough=0.5, wear='#55575b', edge=0.4, dirt=0.5, seed=19103), '#3e4044', 900.0)
    M['bron'] = wornH('gbl_bron', '#7a6038', '#5c4828', metal=0.88, rough=0.35, wear='#d8bc88', edge=0.7, dirt=0.55, seed=19104)
    M['cu'] = wornH('gbl_cu', '#6a4228', '#4e301c', metal=0.6, rough=0.45, wear='#b07a58', edge=0.6, dirt=0.5, seed=19105)
    M['wood'] = wornH('gbl_wood', '#4a2a1a', '#3a2014', metal=0.0, rough=0.48, wear='#7a4e34', edge=0.5, dirt=0.4, seed=19106)
    M['chk'] = checker(wornH('gbl_chk', '#3e2216', '#301a10', metal=0.0, rough=0.6, wear='#6a4430', edge=0.4, dirt=0.4, seed=19107), '#5a3424', 700.0)
    M['blade'] = wornH('gbl_blade', '#6a6c70', '#4a4c50', metal=0.9, rough=0.3, wear='#6e7074', edge=0.2, scratch=0.25, dirt=0.4, seed=19108)
    M['blk'] = wornH('gbl_blk', '#161617', '#101011', metal=0.5, rough=0.5, wear='#505256', edge=0.6, seed=19109)
    energy('plasma', '#38e2ff', 6.0)

GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GP if m == M['plasma'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=6): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.0, m=None, n=6): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', n), 0.3, 1), m or M['stl'])
def ring(x0, x1, r, m, z, seg=24, lip=0.8, r0=0.0, y=0.0):
    return mat(bevel(plathe('rg', [(X(x0), r0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), r0)], seg, Z(z), y), 0.3, 1), m)
def ball(x, py, y, r, m): return mat(plathe('bl', [(X(x) + r * math.cos(math.pi * k / 8), r * math.sin(math.pi * k / 8)) for k in range(9)], 16, Z(py), y), m)

def strut(path, w, y, t, m):
    """flat chamfered strap following a px path (ref: sculpted linkage bars, not tubes)"""
    L, Rr = [], []
    for i, (x, py) in enumerate(path):
        a = path[max(i - 1, 0)]; b = path[min(i + 1, len(path) - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n * w / 2, dx / n * w / 2; L.append((x + nx, py + ny)); Rr.append((x - nx, py - ny))
    return mat(bevel(cprism('st', cp(L + Rr[::-1], 1.0), t, min(t * 0.6, 1.2), y), 0.2, 1), m)

# ------------------------------------------------------------------ over-under octagonal barrels + guide rod
def build_barrels():
    p = []
    for (z, r) in ((BZ, 9.8), (BZ2, 8.8)):
        b = plathe('br', [(X(747), r - 2.5), (X(747), r - 1.0), (X(749), r), (X(810), r), (X(810), 0), (X(747) - 6, 0), (X(747) - 6, r - 2.5)], 8, Z(z))
        p.append(mat(bevel(b, 0.6, 1), M['gm']))
        p.append(mat(plathe('bo', [(X(748), 0), (X(748), r - 2.4), (X(752), r - 2.4), (X(752), 0)], 16, Z(z)), M['blk']))
    p.append(mat(bevel(cprism('bw', cp([(752, 118), (800, 118), (800, 134), (752, 134)], 1.5), 6.0, 1.5), 0.3, 1), M['gm']))
    for sgn in (1, -1): p.append(mat(bevel(plathe('rod', [(X(723), 0), (X(723), 2.4), (X(905), 2.4), (X(905), 0)], 10, Z(127), sgn * 7.5), 0.2, 1), M['stl']))
    p.append(ring(722, 726, 2.9, M['stl'], 127, seg=10, lip=0.3, y=7.5)); p.append(ring(722, 726, 2.9, M['stl'], 127, seg=10, lip=0.3, y=-7.5))
    return J('Barrels', p)

# ------------------------------------------------------------------ knurled barrel jacket with bronze collars
def build_shroud():
    st = ostep(800, 810, 76, 178, 15.5, 10, 8, 17.0, 73, 180) + ostep(810, 970, 73, 180, 17.0, 11, 8, 17.0, 73, 180) + ostep(970, 982, 73, 180, 17.0, 11, 8, 15.5, 76, 178)
    s = oloft('Shroud', st, crown=0.85, sh=0.6)
    p = [mat(s, M['knurl'])]
    for (a, b) in ((800, 812), (968, 982)):
        p.append(mat(oloft('cl', ostep(a, b, 70, 183, 18.6, 11, 8, 18.6, 70, 183), crown=0.85, sh=0.6), M['bron']))
    for sgn in (1, -1):
        p.append(PL(rrect(830, 108, 960, 122, 4), sgn, 17.2, M['gm'], 1.0, 0.4))
        for x in (840, 950): p.append(scr(x, 115, sgn, 16.5, 19.0, 2.2, M['bron']))
        p.append(PL([(815, 150), (965, 150), (965, 155), (815, 155)], sgn, 17.0, M['gm'], 0.8, 0.3))
    return J('Shroud', p)

# ------------------------------------------------------------------ slide: vents, stamp, U-strap, spike, rear sight
def build_slide():
    st = ostep(980, 1000, 90, 153, 11.0, 4, 3, 12.0, 87, 153) + ostep(1000, 1180, 87, 153, 12.0, 4, 3, 12.0, 87, 153) + ostep(1180, 1200, 87, 153, 12.0, 4, 3, 11.0, 92, 150)
    s = oloft('RecoilSlide', st, crown=0.7, sh=0.55)
    for k in range(4): through(s, [(1085 + k * 9, 113), (1091 + k * 9, 113), (1099 + k * 9, 93), (1093 + k * 9, 93)], ch=0.3, hw=60) if False else None
    for k in range(4): pocket(s, [(1085 + k * 10, 116), (1092 + k * 10, 116), (1102 + k * 10, 90), (1095 + k * 10, 90)], 12.0, depth=3.0, sides=(1, -1), ch=0.3)
    p = [mat(s, M['stl'])]
    p.append(mat(oloft('tr', ostep(1000, 1140, 82, 90, 7.0, 2, 1, 7.0, 82, 90), crown=0.9), M['stl']))
    for sgn in (1, -1):
        for k in range(4): p.append(PL([(1085 + k * 9, 113), (1091 + k * 9, 113), (1099 + k * 9, 93), (1093 + k * 9, 93)], sgn, 11.8, M['blk'], 1.0, 0.3))
        p.append(PL(rrect(995, 104, 1075, 120, 3), sgn, 11.6, M['gm'], 1.2, 0.4))
        p += dstamp(['GUNBLADE'], 1000, 116, sgn, 12.6, 34.0, M['stl'])
        p.append(PL([(1010, 132), (1140, 132), (1140, 146), (1010, 146)], sgn, 11.6, M['gm'], 1.4, 0.5))
        p.append(PL(rrect(1060, 126, 1080, 134, 2), sgn, 12.8, M['blk'], 0.8, 0.3))
        for x in (1010, 1130): p.append(scr(x, 139, sgn, 11.0, 14.2, 1.6))
    # bronze U-strap around the slide
    us = cprism('us', cp([(1112, 77), (1124, 77), (1124, 148), (1112, 148)], 2), 13.8, 2.0)
    cut(us, cprism('ui', cp([(1100, 82), (1140, 82), (1140, 160), (1100, 160)], 1), 11.6, 0.5))
    p.append(mat(bevel(us, 0.3, 1), M['bron']))
    # rear sight with ears
    p.append(mat(bevel(cprism('rsb', cp([(1138, 80), (1166, 80), (1166, 88), (1138, 88)], 1.5), 7.0, 1.5), 0.2, 1), M['gm']))
    for sgn in (1, -1): p.append(mat(bevel(cprism('rse', cp([(1142, 66), (1160, 66), (1164, 80), (1140, 80)], 2), 1.8, 0.5, sgn * 4.5), 0.2, 1), M['gm']))
    # swept spike horn + tail ledge
    p.append(mat(bevel(cprism('sp', cp([(1180, 96), (1215, 80), (1250, 64), (1222, 86), (1200, 100)], 1), 5.0, 2.0), 0.2, 1), M['gm']))
    p.append(mat(bevel(cprism('tl', cp([(1180, 118), (1240, 118), (1246, 126), (1240, 134), (1180, 134)], 2), 9.0, 2.0), 0.3, 1), M['gm']))
    return J('RecoilSlide', p)

def build_hammer():
    h = plathe('hm', [(X(1150) + 8.0, 0), (X(1150) + 8.0, 7.0), (X(1150) + 7.0, 8.5), (X(1150) - 7.0, 8.5), (X(1150) - 8.0, 7.0), (X(1150) - 8.0, 0)], 20, Z(130)) if False else cyl('hm', P(1153, 128), 12.0, -5.0, 5.0, 'Y', 24)
    p = [mat(bevel(h, 0.4, 1), M['gm'])]
    for k in range(16):
        a = k / 16 * 2 * math.pi
        p.append(mat(gbox('kn', X(1153) + 11.6 * math.cos(a) - 0.7, X(1153) + 11.6 * math.cos(a) + 0.7, -5.3, 5.3, Z(128) + 11.6 * math.sin(a) - 0.7, Z(128) + 11.6 * math.sin(a) + 0.7), M['stl']))
    return J('RecoilHammer', p)

# ------------------------------------------------------------------ frame + trigger guard
def build_frame():
    fr = [(975, 150), (1120, 150), (1110, 196), (1085, 200), (1082, 238), (1070, 246), (1004, 246), (988, 240), (980, 226), (979, 206), (975, 196)]
    f = cprism('Frame', cp(fr, 6), 10.5, 5.0)
    through(f, [(996, 200), (1072, 200), (1072, 228), (1064, 236), (1008, 236), (998, 230), (994, 214)], ch=0.6, hw=30)
    p = [mat(bevel(f, 0.4, 1), M['gm'])]
    for sgn in (1, -1):
        p.append(PL(rrect(985, 158, 1100, 190, 6), sgn, 10.6, M['stl'], 1.0, 0.4))
        p.append(mat(bevel(cprism('tk', cp([(1000, 170), (1040, 166), (1044, 176), (1004, 180)], 2), 1.4, 0.4, sgn * 11.8), 0.2, 1), M['stl']))
        p.append(scr(1092, 175, sgn, 10.0, 12.8, 4.0, M['gm'], 14))
    return J('Frame', p)

TRG = [(1032, 198), (1042, 198), (1046, 210), (1044, 222), (1036, 232), (1024, 236), (1026, 230), (1034, 222), (1036, 210)]

# ------------------------------------------------------------------ walnut grip + checkered panel + medallion
GR = [(1080, 150), (1176, 145), (1196, 156), (1204, 190), (1210, 250), (1216, 310), (1222, 352), (1214, 380), (1115, 383), (1110, 350), (1108, 300), (1106, 250), (1096, 222), (1092, 200)]
def build_grip():
    g = cprism('Grip', cp(GR, 10), 12.0, 6.5)
    p = [mat(bevel(g, 0.5, 1), M['gm'])]
    for sgn in (1, -1):
        p.append(PL([(1092, 162), (1188, 160), (1200, 210), (1210, 285), (1212, 352), (1200, 372), (1124, 372), (1118, 340), (1112, 262), (1098, 205)], sgn, 12.6, M['wood'], 2.0, 1.2))
        p.append(PL([(1110, 176), (1182, 176), (1192, 220), (1200, 290), (1198, 330), (1170, 340), (1130, 352), (1124, 300), (1118, 230)], sgn, 14.2, M['chk'], 0.8, 0.3))
        p.append(mat(bevel(cyl('md', P(1187, 297), 6.5, *yy(sgn, 13.6, 16.4), 'Y', 18), 0.4, 1), M['gm']))
        p.append(mat(bevel(cyl('md2', P(1187, 297), 3.5, *yy(sgn, 15.8, 17.0), 'Y', 12), 0.2, 1), M['bron']))
        p.append(scr(1150, 168, sgn, 13.6, 15.4, 2.0, M['bron']))
    return J('Grip', p)

def build_mag():
    p = [mat(bevel(cprism('mb', cp([(1110, 382), (1208, 382), (1212, 396), (1106, 396)], 3), 13.0, 3.0), 0.4, 1), M['blk'])]
    p.append(mat(bevel(cprism('mb2', cp([(1114, 394), (1206, 394), (1206, 400), (1114, 400)], 1.5), 11.0, 1.5), 0.3, 1), M['stl']))
    return J('Mag', p)

# ------------------------------------------------------------------ power housing (under the jacket) with arch cut
def build_housing():
    hp = [(753, 182), (912, 182), (914, 244), (928, 278), (948, 296), (1000, 300), (1000, 392), (790, 392), (753, 360)]
    h = cprism('Housing', cp(hp, 10), 16.0, 8.5)
    pocket(h, rrect(770, 200, 900, 270, 6), 16.0, depth=2.0, sides=(1, -1), ch=0.6)
    pocket(h, rrect(940, 312, 992, 380, 5), 16.0, depth=2.0, sides=(1, -1), ch=0.6)
    p = [mat(bevel(h, 0.6, 1), M['gm'])]
    for sgn in (1, -1):
        # copper diagonal bands (ref: brown chevrons across the housing)
        p.append(PL([(756, 214), (776, 214), (874, 392), (854, 392)], sgn, 16.0, M['cu'], 1.0, 0.4))
        p.append(PL([(930, 300), (950, 300), (884, 392), (864, 392)], sgn, 16.0, M['cu'], 1.0, 0.4))
        p.append(PL([(800, 205), (840, 205), (840, 232), (800, 232)], sgn, 14.6, M['stl'], 1.0, 0.4))
        p.append(PL(rrect(806, 210, 834, 228, 3), sgn, 15.6, M['blk'], 0.6, 0.2))
        for (x, y) in ((772, 198), (896, 198), (772, 345), (982, 314), (982, 378), (806, 378)): p.append(scr(x, y, sgn, 15.0, 18.2, 2.6, M['stl'], 6))
        # latch block (ref: hinged buckle near the front)
        p.append(PL(rrect(752, 270, 790, 300, 3), sgn, 17.0, M['stl'], 2.0, 0.6))
        p.append(PL(rrect(958, 340, 996, 372, 3), sgn, 17.2, M['stl'], 2.0, 0.6))
        p.append(PL(rrect(964, 346, 990, 366, 2), sgn, 19.0, M['gm'], 0.8, 0.3))
        p.append(PL([(916, 250), (930, 280), (950, 298), (950, 306), (926, 290), (910, 258)], sgn, 14.2, M['bron'], 1.0, 0.4))
        p.append(PL([(760, 300), (905, 300), (905, 312), (760, 312)], sgn, 16.2, M['stl'], 1.0, 0.4))
        p.append(PL([(770, 318), (900, 318), (900, 384), (790, 384), (770, 364)], sgn, 15.4, M['gm'], 1.6, 0.8))
        p.append(PL(rrect(764, 240, 790, 262, 3), sgn, 16.6, M['gm'], 1.6, 0.6))
        for k in range(3): p.append(PL(rrect(768, 246 + k * 5, 786, 248 + k * 5, 1), sgn, 18.2, M['blk'], 0.4, 0.15))
        p.append(scr(976, 356, sgn, 19.0, 21.6, 1.8, M['bron'], 8))
    return J('Housing', p)

# ------------------------------------------------------------------ bronze linkage: ball joint, twin bars, piston damper
def build_linkage():
    p = []
    for sgn in (1, -1):
        y = sgn * 19.5
        p.append(strut([(833, 96), (828, 140), (826, 200), (834, 270), (846, 330), (850, 392)], 9, y, 1.8, M['gm']))
        p.append(strut([(858, 128), (846, 170), (852, 240), (868, 310), (874, 370), (868, 396)], 10, sgn * 21.8, 1.8, M['gm']))
        p.append(strut([(882, 126), (856, 134), (846, 158), (856, 184), (884, 194), (906, 196)], 8, sgn * 20.6, 1.6, M['bron']))
        p.append(mat(bevel(cyl('pw', P(850, 392), 9.0, *yy(sgn, 17.0, 21.0), 'Y', 18), 0.5, 1), M['bron']))
        p.append(mat(bevel(cyl('pw2', P(850, 392), 4.0, *yy(sgn, 20.5, 22.4), 'Y', 10), 0.3, 1), M['gm']))
        p.append(ball(923, 180, sgn * 21.0, 6.5, M['bron']))
        p.append(mat(bevel(cyl('bj', P(905, 196), 6.0, *yy(sgn, 16.0, 22.0), 'Y', 16), 0.4, 1), M['gm']))
        p.append(wire([(905, 196), (918, 186)], sgn * 21.0, M['bron'], 2.4, 8))
        for (x, py) in ((845, 124), (856, 392)): p.append(scr(x, py, sgn, 16.0, 21.6, 3.6, M['gm'], 12))
        p.append(scr(845, 124, sgn, 21.0, 23.0, 1.8, M['bron'], 8))
        # piston damper angled behind the bars
        p.append(wire([(808, 330), (832, 290)], sgn * 18.0, M['stl'], 3.2, 10))
        p.append(wire([(832, 290), (850, 258)], sgn * 18.0, M['stl'], 1.4, 8))
    return J('Linkage', p)

# ------------------------------------------------------------------ blade, guard, collar, plasma core + conduit
BC = 331
def build_blade():
    bl = [(52, 331), (140, 304), (700, 303), (722, 300), (722, 362), (700, 360), (140, 359)]
    import bmesh
    bm = bmesh.new(); rings = []
    for (px, zt, zb, hw, bv) in ((54, 330, 332, 0.3, 0.6), (140, 304, 359, 3.0, 6.0), (640, 303, 360, 3.0, 6.0), (680, 296, 362, 3.0, 6.0), (706, 280, 366, 3.1, 6.0)):
        x = X(px); t, b_ = Z(zt), Z(zb); bv = min(bv, (t - b_) * 0.45)
        rings.append([bm.verts.new(v) for v in ((x, 0, t), (x, hw, t - bv), (x, hw, b_ + bv), (x, 0, b_), (x, -hw, b_ + bv), (x, -hw, t - bv))])
    for a, c in zip(rings, rings[1:]):
        for k in range(6): bm.faces.new((a[k], a[(k + 1) % 6], c[(k + 1) % 6], c[k]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('bl'); bm.to_mesh(me); bm.free(); b = bpy.data.objects.new('bl', me); bpy.context.collection.objects.link(b)
    for (a, c) in ((372, 382), (386, 396), (480, 490)):
        through(b, [(a, 314), (a + 6, 314), (c + 4, 300 + 4), (c - 2, 300 + 4)], ch=0.3, hw=20) if False else None
    p = [mat(bevel(b, 0.2, 1), M['blade'])]
    for sgn in (1, -1):
        p.append(PL([(170, 326), (690, 326), (690, 336), (170, 336)], sgn, 3.0, M['blk'], 0.4, 0.15))
        p.append(wire([(180, 320), (360, 320), (380, 314), (420, 314)], sgn * 2.9, M['blk'], 0.5, 4))
        p.append(wire([(180, 342), (360, 342), (380, 348), (420, 348)], sgn * 2.9, M['blk'], 0.5, 4))
        for (a, c) in ((372, 390), (388, 406), (476, 494)):
            p.append(PL([(a, 318), (a + 5, 318), (c + 5, 306), (c, 306)], sgn, 2.4, M['blk'], 0.6, 0.2))
        GP.append(mat(_flat_prism('pc', PP([(560, 331), (580, 327), (722, 327), (722, 335), (580, 335)]), 'Y', *yy(sgn, 3.2, 3.8)), M['plasma']))
    # guard with swept fangs
    for pts in ([(704, 300), (790, 304), (790, 358), (704, 362)],                       # central clamp block
                [(676, 278), (712, 278), (744, 290), (770, 300), (704, 302), (690, 292)],   # upper swept fang
                [(704, 360), (770, 362), (744, 374), (712, 386), (680, 388), (692, 372)]):   # lower swept fang
        p.append(mat(bevel(cprism('gd', cp(pts, 1.2), 6.0, 2.4), 0.3, 1), M['gm']))
    p.append(mat(bevel(plathe('oc', [(X(770), 0), (X(770), 12.0), (X(772), 13.0), (X(790), 13.0), (X(792), 12.0), (X(792), 0)], 8, Z(BC)), 0.3, 1), M['stl']))
    for sgn in (1, -1):
        for py in (314, 348): p.append(scr(735, py, sgn, 6.5, 9.0, 2.0, M['bron'], 6))
        p.append(PL([(722, 300), (770, 300), (770, 306), (722, 306)], sgn, 7.0, M['bron'], 0.8, 0.3))
        p.append(PL([(722, 356), (770, 356), (770, 362), (722, 362)], sgn, 7.0, M['bron'], 0.8, 0.3))
        # electric arcs crackling off the plasma core near the blade root
        R_ = random.Random(5 + (sgn > 0))
        for (x0, y0, dx, dy) in ((700, 328, -22, -20), (712, 334, -18, 22), (760, 330, 12, -24), (690, 331, -30, 4)):
            pts = [(x0 + dx * k / 4 + R_.uniform(-3, 3), y0 + dy * k / 4 + R_.uniform(-3, 3)) for k in range(5)]
            GP.append(wire(pts, sgn * 3.6 if x0 < 722 else sgn * 7.4, M['plasma'], 0.45, 4))
    # plasma conduit: blade root -> collar -> curve down to the terminal
    path = [(722, 331), (800, 331), (860, 333), (900, 350), (925, 366), (958, 366)]
    for sgn in (1, -1):
        GP.append(wire(path, sgn * 17.0, M['plasma'], 2.4, 10))
        p.append(mat(bevel(cyl('ec', P(880, 340), 5.0, *yy(sgn, 14.0, 20.0), 'Y', 8), 0.3, 1), M['stl']))
    return J('Blade', p)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Shroud'] = build_shroud(); O['RecoilSlide'] = build_slide(); O['RecoilHammer'] = build_hammer()
    O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Housing'] = build_housing()
    O['Linkage'] = build_linkage(); O['Blade'] = build_blade()
    O['GlowCore'] = join('GlowCore', GP)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 2.5, 0.8), 0.2, 1), M['stl'])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(1034, 200), 'Mag': P3(1160, 388), 'RecoilSlide': P3(1110, 120), 'RecoilHammer': P3(1153, 130)})

run(build_all, 'gbl')
