# MOAR BOOLETZ ("Too Many Booletz") - Mythic drum-fed automatic combat shotgun.
# Refs: "MOAR BOOLETZ ref.jpg" (left/right profile, front, rear) + "MOAR BOOLETZ.jpg". Traced on refs/myth/mbz_grid.png (left profile x2, muzzle left).
# Scale: muzzle U5 -> butt U1555 = 1550 px ~ 1000 mm (AA-12 class: 966 mm) -> 0.645 mm/px. Bore V 150 (upper tube).
# REAL-GUN SIZING: 12 ga bore 18.5 mm, pistol grip ~105 mm x 48 x 30, trigger guard 42 mm opening, receiver 60 mm wide, drum ~172 mm dia
# (20-round 12 ga drums are 160-190 mm), fore-shroud = support-hand grip under the brass handguard.
# Modern FPS detail pass (research: 80.lv weapon breakdowns, Room8 AAA FPS standards, CGMA hard-surface details):
#  ported muzzle brake, flip front sight, picatinny rails with real slot pitch (10 mm), QD sling cups, ejection port with bolt face,
#  charging handle, mag/drum release, selector, stippled + wrapped grip, rivet rows (riveted gunmetal frame), slotted screws,
#  engraved text + V stamps, tri-colour stripe, exposed clockwork gears, drum indexing gear + shell heads on the rotary face,
#  folding-stock hinge + latch button, ribbed butt pad.  Moving parts: Mag (drum + fore-shroud), SpinDrum (drum face), RecoilBolt
#  (charging handle), Trigger, Spin (clockwork gear).
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'mbz', 'assets_leg_mbz', 'mbz.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 5, 150, 0.645
C0 = (-0.5, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx * 1.3, C0[1] + dy * 1.3, C0[2] + dz * 1.3)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Handguard', 'Receiver', 'RecoilBolt', 'Optic', 'GlowVents', 'GlowLens', 'Clockwork'], 'lower': ['Lower', 'Mag', 'SpinDrum', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
DU0, DU1, DCV, DR = 772, 880, 345, 86.0       # drum: front/rear face U, centre V, radius mm (axis = bore axis)
random.seed(5120)

def materials():
    base_materials()
    M['gm'] = wornH('mbz_gm', '#4a4c50', '#3a3c40', metal=0.95, rough=0.38, wear='#a3a7ad', edge=0.85, scratch=0.6, dirt=0.6, rust=0.25, seed=51201)
    M['stl'] = wornH('mbz_stl', '#6c6f73', '#55585c', metal=1.0, rough=0.32, wear='#c4c8cc', edge=0.9, scratch=0.7, dirt=0.55, rust=0.3, seed=51202)
    M['brs'] = wornH('mbz_brs', '#a7843f', '#7d6230', metal=1.0, rough=0.34, wear='#e4c983', edge=0.7, scratch=0.5, dirt=0.55, seed=51203)
    M['org'] = wornH('mbz_org', '#c8662a', '#a9521f', metal=0.2, rough=0.45, wear='#8e9196', edge=1.1, scratch=0.7, dirt=0.4, seed=51204)
    M['wd'] = wornH('mbz_wd', '#5a2a1e', '#43201a', metal=0.0, rough=0.55, wear='#8a4a32', edge=0.6, dirt=0.45, seed=51205)
    M['lth'] = wornH('mbz_lth', '#5b2f22', '#3e1f17', metal=0.0, rough=0.7, wear='#8b5a44', edge=0.7, dirt=0.5, seed=51206)
    M['wht'] = wornH('mbz_wht', '#d9d6cc', '#bdb9ad', metal=0.1, rough=0.5, wear='#8e9196', edge=0.6, dirt=0.4, seed=51207)
    M['blu'] = wornH('mbz_blu', '#22345e', '#1a2849', metal=0.2, rough=0.45, wear='#8e9196', edge=0.6, dirt=0.35, seed=51208)
    M['red'] = wornH('mbz_red', '#9b2320', '#7c1b19', metal=0.2, rough=0.45, wear='#8e9196', edge=0.6, dirt=0.35, seed=51209)
    M['blk'] = wornH('mbz_blk', '#1d1e20', '#151617', metal=0.8, rough=0.45, wear='#56595e', edge=0.6, scratch=0.4, dirt=0.4, seed=51210)
    M['hul'] = wornH('mbz_hul', '#8f1f1a', '#6d1814', metal=0.0, rough=0.5, wear='#c55a48', edge=0.4, seed=51211)   # shotshell hulls
    energy('lens', '#ffb347', 1.2); energy('vg', '#ffa030', 3.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m == M['vg'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.4, ch=0.5): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.8, m=None, n=8): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 3.0, b), 'Y', n), 0.25, 1), m or M['blk'])
def slot_screw(x, y, sgn, d, r=2.4, m=None):                       # slotted screw head + slot
    out = [scr(x, y, sgn, d, d + 1.2, r, m or M['stl'], 10)]
    out.append(mat(gbox('ss', X(x) - r * 0.9, X(x) + r * 0.9, *yy(sgn, d + 0.9, d + 1.4), Z(y) - 0.35, Z(y) + 0.35), M['blk'])); return out
def rivet(x, y, sgn, d, r=1.4, m=None): return mat(bevel(cyl('rv', P(x, y), r, *yy(sgn, d - 2.0, d + 0.9), 'Y', 8), 0.4, 1), m or M['brs'])
def rotX(o, a, zc, yc=0.0):
    o.data.transform(Matrix.Translation((0, yc, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, -yc, -zc))); return o
def rotY(o, a, xc, zc):
    o.data.transform(Matrix.Translation((xc, 0, zc)) @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation((-xc, 0, -zc))); return o
def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.25):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)
def spl(pts, n=4):
    P_ = pts + pts[:3]; out = []
    for i in range(len(pts)):
        p0, p1, p2, p3 = P_[i], P_[i + 1], P_[i + 2], P_[i + 3]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out
def gear(name, u, v, sgn, d0, d1, r, teeth, m):                      # spur gear facing +-Y: disc + teeth + hub + spokes cut look
    out = [mat(bevel(cyl(name, P(u, v), r - 1.6, *yy(sgn, d0, d1), 'Y', 24), 0.3, 1), m)]
    xc, zc = X(u), Z(v)
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; b = gbox('gt', xc - 1.1, xc + 1.1, *yy(sgn, d0 + 0.3, d1 - 0.3), zc + r - 2.2, zc + r + 0.6)
        b.data.transform(Matrix.Translation((xc, 0, zc)) @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation((-xc, 0, -zc))); out.append(mat(b, m))
    out.append(mat(bevel(cyl('gh', P(u, v), r * 0.28, *yy(sgn, d0, d1 + 0.8), 'Y', 12), 0.3, 1), M['stl']))
    return out

# ------------------------------------------------------------------ upper tube: barrel shroud, ported muzzle brake, front sight, rivets, brass sleeve
def build_barrels():
    p = []; zc = Z(150); R = 35.0
    p.append(mat(bevel(plathe('Barrels', [(X(40), 10.0), (X(40), R - 2), (X(44), R), (X(588), R), (X(588), 10.0)], 28, zc), 0.6, 1), M['stl']))
    # muzzle brake: chunky block with chamfered nose, 3 side ports each side (see-through), bore
    mb = cprism('mb', cp([(0, 104), (46, 100), (46, 200), (0, 196)], 6), 33.0, 8.0)
    for k in range(3): through(mb, rrect(8 + k * 12, 128, 15 + k * 12, 172, 2), ch=0.5, hw=60)
    p.append(mat(bevel(mb, 0.6, 1), M['gm']))
    p.append(mat(plathe('bo', [(X(-2), 0), (X(-2), 10.5), (X(60), 10.5), (X(60), 0)], 20, zc), M['blk']))
    p.append(mat(plathe('bi', [(X(16), 0), (X(16), 9.3), (X(34), 9.3), (X(34), 0)], 20, zc), M['gm']))       # baffle seen through the ports
    for k in range(4): p.append(mat(bevel(plathe('rg', [(X(60 + k * 30), R - 1), (X(60 + k * 30), R + 1.6), (X(72 + k * 30), R + 1.6), (X(72 + k * 30), R - 1)], 28, zc), 0.4, 1), M['gm']))   # cooling rings
    # front sight: base clamp + flip-up ears + post
    p.append(mat(bevel(cprism('fsb', cp([(18, 98), (64, 98), (64, 112), (18, 112)], 2), 12.0, 2.5), 0.4, 1), M['gm']))
    for sgn in (1, -1): p.append(mat(bevel(cprism('fse', cp([(22, 64), (32, 64), (34, 100), (20, 100)], 1.5), 2.2, 0.6, sgn * 8.0), 0.3, 1), M['gm']))
    p.append(mat(bevel(gbox('fsp', X(29), X(25), -1.6, 1.6, Z(98), Z(70)), 0.3, 1), M['blk']))
    p.append(mat(bevel(cyl('fsk', P(41, 106), 3.0, -14.0, 14.0, 'Y', 10), 0.3, 1), M['stl']))               # windage drum
    # brass armour sleeve at the rear of the tube (signature) + flag stripe + slots + rivet rows
    p.append(mat(bevel(plathe('bs', [(X(588), 10), (X(588), R + 1.5), (X(594), R + 3.5), (X(796), R + 3.5), (X(796), 10)], 28, zc), 0.6, 1), M['brs']))
    for u in (640, 700, 760): p.append(mat(plathe('bsg', [(X(u), R + 3.0), (X(u), R + 4.2), (X(u + 4), R + 4.2), (X(u + 4), R + 3.0)], 28, zc), M['blk']))   # sleeve seams
    for sgn in (1, -1):
        d = R + 0.2
        for k, m in enumerate((M['red'], M['wht'], M['blu'])):
            p.append(mat(bevel(gbox('fl', X(452), X(530), *yy(sgn, 20.0, math.sqrt(R * R - ((150 - 119 - k * 6) * MMPX) ** 2) + 0.5), Z(116 + k * 6), Z(122 + k * 6)), 0.15, 1), m))   # tri-colour stripe
        for k in range(8): p.append(mat(bevel(gbox('vs', X(232 + k * 38), X(258 + k * 38), *yy(sgn, d - 4, d + 0.4), Z(146), Z(154)), 0.3, 1), M['blk']))   # vent slots
        for k in range(26):
            u = 66 + k * 20
            for v in (122, 178): p.append(rivet(u, v, sgn, math.sqrt(R * R - ((150 - v) * MMPX) ** 2) + 0.3, 1.4, M['stl']))
        p.append(mat(bevel(gbox('chev', X(740), X(770), *yy(sgn, R + 2.5, R + 4.4), Z(146), Z(158)), 0.3, 1), M['gm']))
    for k in range(4): p.append(rotX(mat(bevel(cyl('csl', P(620 + k * 50, 150), 2.0, 37.0, 40.0, 'Y', 8), 0.3, 1), M['stl']), math.pi / 2, zc))   # top screws on sleeve
    return J('Barrels', p)

# ------------------------------------------------------------------ lower tube (wood) + riveted brass handguard plate
def build_handguard():
    p = []; zc = Z(236); R = 22.5
    p.append(mat(bevel(plathe('Handguard', [(X(12), 6.0), (X(12), R - 3), (X(18), R), (X(780), R), (X(780), 6.0)], 24, zc), 0.6, 1), M['wd']))
    p.append(mat(bevel(plathe('tc', [(X(8), 0), (X(8), 12), (X(14), 16), (X(14), 0)], 20, zc), 0.4, 1), M['gm']))       # tube cap
    p.append(mat(bevel(cyl('tcb', P(30, 236), 5.0, -27.0, 27.0, 'Y', 12), 0.4, 1), M['stl']))                      # cross bolt
    # brass plate: chamfered front, sits proud on both sides and wraps underneath
    hg = cprism('hp', cp([(226, 262), (262, 216), (698, 214), (704, 222), (704, 330), (244, 336), (226, 318)], 5), 37.0, 8.0)
    for k in range(6): through(hg, rrect(300 + k * 60, 300, 330 + k * 60, 312, 3), ch=0.4, hw=60)   # cooling slots (see-through)
    p.append(mat(bevel(hg, 0.5, 1), M['brs']))
    for sgn in (1, -1):
        d = 37.0
        for (u, v, r) in ((272, 248, 6.5), (294, 238, 4.0), (290, 262, 4.0)): p.append(mat(cyl('hh', P(u, v), r, *yy(sgn, d - 3.0, d + 0.4), 'Y', 14), M['blk']))   # lightening holes
        for k in range(20):
            u = 312 + k * 20
            for v in ((226, 244, 288, 318) if u < 640 else (226, 244, 288)): p.append(rivet(u, v, sgn, d))
        for (u, v) in ((240, 290), (240, 306)): p.append(rivet(u, v, sgn, d))
        p.append(mat(bevel(gbox('sm', X(698), X(320), *yy(sgn, d - 1, d + 0.5), Z(268), Z(272)), 0.2, 1), M['blk']))   # plate seam
    return J('Handguard', p)

# ------------------------------------------------------------------ receiver: orange top cover, stripe band, text, ejection port, clockwork recess, rails
def build_receiver():
    p = []
    st = (ostep(790, 836, 92, 292, 38.0, 12, 10, 38.0, 92, 292) + ostep(836, 836, 92, 292, 38.0, 12, 10, 35.0, 104, 270)
          + ostep(836, 1000, 104, 270, 35.0, 12, 10, 35.0, 104, 270) + ostep(1000, 1000, 104, 270, 35.0, 12, 10, 34.0, 104, 276)
          + ostep(1000, 1150, 104, 276, 34.0, 12, 10, 34.0, 104, 276) + ostep(1150, 1150, 104, 276, 34.0, 12, 10, 30.0, 108, 230)
          + ostep(1150, 1232, 108, 230, 30.0, 10, 8, 25.0, 112, 196))
    rc = oloft('Receiver', st, crown=0.8, sh=0.45)
    through(rc, rrect(1058, 202, 1146, 266, 8), ch=0.8, hw=60)        # clockwork window (gears visible both sides)
    p.append(mat(rc, M['gm']))
    p.append(mat(bevel(gbox('cwb', X(1148), X(1056), -3.0, 3.0, Z(268), Z(200)), 0.3, 1), M['blk']))   # gear bulkhead
    for sgn in (1, -1):
        d = 35.2
        p.append(PL([(840, 106), (1150, 106), (1150, 160), (1172, 166), (840, 166)], sgn, d, M['org'], 1.2, 0.4))      # orange top cover
        p.append(PL([(840, 168), (1172, 168), (1172, 178), (840, 178)], sgn, d, M['wht'], 0.9, 0.3))                   # stripe band
        p.append(PL([(840, 178), (1172, 178), (1172, 186), (840, 186)], sgn, d, M['blu'], 0.9, 0.3))
        p.append(PL([(840, 186), (1172, 186), (1172, 192), (840, 192)], sgn, d, M['red'], 0.9, 0.3))
        p.append(text_plate('TOO MANY BOOLETZ', 960, 182, 10, sgn, d + 1.1, M['wht'], 0.2))
        p.append(PL([(1140, 126), (1162, 148), (1140, 170), (1118, 148)], sgn, d + 0.9, M['wht'], 1.0, 0.3))          # diamond badge
        p.append(PL([(1131, 146), (1140, 138), (1149, 146), (1140, 160)], sgn, d + 1.6, M['blu'], 0.6, 0.2))          # V inside badge
        for k in range(3): p.append(PL([(880 + k * 9, 130), (886 + k * 9, 130), (894 + k * 9, 146), (888 + k * 9, 146)], sgn, d + 1.0, M['blk'], 0.6, 0.2))   # V stamp chevrons
        for k in range(3): p.append(PL([(902 + k * 9, 146), (908 + k * 9, 146), (900 + k * 9, 130), (894 + k * 9, 130)], sgn, d + 1.0, M['blk'], 0.6, 0.2) if False else None)
        p.append(PL(rrect(1078, 208, 1124, 260, 6), sgn, d + 0.2, M['brs'], 1.2, 0.5) if False else None)
        p.append(wire([(1056, 199), (1148, 199), (1148, 269), (1056, 269), (1056, 199)], sgn * (d + 0.3), M['brs'], 1.3, 6))  # window bezel
        for (u, v) in ((850, 116), (1140, 116), (850, 200), (1000, 200), (850, 262), (1030, 268)): p += slot_screw(u, v, sgn, d)
        for k in range(14): p.append(rivet(846 + k * 16, 198, sgn, d - 0.4, 1.2, M['stl']))                                  # riveted frame row
        p.append(mat(bevel(cyl('qd', P(812, 230), 6.0, *yy(sgn, 37.0, 40.0), 'Y', 14), 0.4, 1), M['stl']))                     # QD sling cup
        p.append(mat(cyl('qdi', P(812, 230), 3.4, *yy(sgn, 37.5, 40.6), 'Y', 10), M['blk']))
        for k in range(6): p.append(mat(bevel(gbox('fr', X(800 + k * 6), X(803 + k * 6), *yy(sgn, 35.5, 38.4), Z(110), Z(170)), 0.3, 1), M['stl']))   # collar grip ribs
    # ejection port (right side, -Y) with bolt face + port cover hinge
    p.append(mat(bevel(cprism('ep', cp(rrect(904, 112, 1000, 158, 4), 1.5), 2.0, 0.6, -35.6), 0.3, 1), M['blk']))
    p.append(mat(bevel(cprism('bf', cp(rrect(930, 118, 990, 152, 3), 1.0), 2.0, 0.5, -36.6), 0.3, 1), M['stl']))
    p.append(mat(bevel(cyl('eh', P(952, 160), 2.0, -33.0, -29.0, 'X', 8), 0.2, 1), M['stl']) if False else None)
    # picatinny rail (10 mm slot pitch -> 15.5 px) + rear aperture sight
    p.append(mat(bevel(gbox('tr', X(1132), X(938), -11.0, 11.0, Z(104), Z(96)), 0.5, 1), M['blk']))
    for k in range(12): p.append(mat(bevel(gbox('tt', X(946 + k * 15.5) - 3.0, X(946 + k * 15.5) + 3.0, -11.6, 11.6, Z(97), Z(91)), 0.4, 1), M['gm']))
    return J('Receiver', p)

def build_optic():                                                   # rear aperture sight block on the rail
    p = []
    o = cprism('Optic', cp([(1004, 92), (1012, 62), (1090, 62), (1100, 70), (1100, 92)], 3), 15.0, 3.0)
    through(o, rrect(1030, 70, 1072, 84, 4), ch=0.6, hw=60)
    p.append(mat(bevel(o, 0.4, 1), M['blk']))
    p.append(mat(bevel(gbox('ocl', X(1096), X(1010), -15.6, 15.6, Z(96), Z(88)), 0.4, 1), M['gm']))
    for sgn in (1, -1): p += slot_screw(1050, 92, sgn, 15.6, 2.4)
    p.append(mat(bevel(cyl('owd', P(1090, 76), 4.0, -18.0, 18.0, 'Y', 12), 0.3, 1), M['stl']))
    zc = Z(52)
    p.append(mat(bevel(plathe('ap', [(X(1090), 3.0), (X(1090), 9.0), (X(1100), 9.0), (X(1100), 3.0)], 16, zc), 0.4, 1), M['gm']))   # aperture ring
    p.append(mat(bevel(gbox('apb', X(1100), X(1088), -4.0, 4.0, Z(64), Z(58)), 0.3, 1), M['gm']))
    GL.append(mat(plathe('OpticLens', [(X(1092), 0), (X(1092), 3.6), (X(1096), 3.6), (X(1096), 0)], 12, zc), M['lens']))
    return J('Optic', p)

def build_bolt():                                                    # top-mounted non-reciprocating charging handle (AA-12 style), left knob
    p = [mat(bevel(cprism('RecoilBolt', cp(rrect(856, 100, 900, 108, 2), 0.5), 8.0, 1.5), 0.3, 1), M['stl'])]
    p.append(mat(bevel(cyl('ckn', P(866, 96), 5.0, 6.0, 26.0, 'Y', 12), 0.4, 1), M['stl']))
    p.append(mat(bevel(cyl('ck2', P(866, 96), 7.0, 22.0, 30.0, 'Y', 14), 0.6, 1), M['blk']))
    return J('RecoilBolt', p)

def build_spin():                                                    # exposed chronometric clockwork (turns while firing)
    p = []
    for sgn in (1, -1):
        p += gear('Clockwork', 1100, 234, sgn, 3.0, 9.0, 19.0, 20, M['brs'])
        p += gear('g2', 1072, 214, sgn, 9.5, 14.0, 8.0, 11, M['stl'])
        p += gear('g3', 1130, 254, sgn, 9.5, 14.0, 7.0, 10, M['stl'])
    p.append(mat(bevel(cyl('ax', P(1100, 234), 2.4, -16.0, 16.0, 'Y', 10), 0.3, 1), M['stl']))
    GP.append(mat(cyl('cg', P(1100, 234), 3.0, -16.4, 16.4, 'Y', 12), M['vg']))                                       # glowing escapement jewel
    return J('Clockwork', p)

# ------------------------------------------------------------------ lower: trigger guard + leather-wrapped pistol grip (real size)
GRIP = [(1030, 272), (1108, 272), (1134, 300), (1162, 360), (1184, 410), (1204, 430), (1196, 454), (1104, 456), (1092, 430), (1080, 400),
        (1084, 380), (1066, 350), (1052, 322), (1040, 300)]
TRG = [(1010, 278), (1020, 278), (1024, 296), (1020, 312), (1012, 314), (1013, 298)]
def build_lower():
    p = []
    tg = cprism('tg', cp([(964, 270), (1050, 270), (1050, 326), (980, 326), (964, 312)], 4), 9.0, 2.5)
    through(tg, rrect(978, 280, 1044, 318, 9), ch=0.8, hw=30)
    p.append(mat(bevel(tg, 0.4, 1), M['gm']))
    p.append(mat(bevel(cprism('Lower', cp(spl(GRIP, 3), 0.3), 16.0, 6.5), 0.5, 1), M['lth']))
    p.append(mat(bevel(cprism('gc', cp([(1028, 266), (1108, 266), (1112, 282), (1030, 282)], 2), 19.0, 3.0), 0.4, 1), M['gm']))   # grip collar
    p.append(mat(bevel(cprism('gbp', cp([(1104, 446), (1192, 444), (1206, 458), (1104, 462)], 2), 18.0, 4.0), 0.4, 1), M['gm']))  # grip base plate
    for k in range(7):                                                                                                           # leather wraps
        v = 300 + k * 20; u0 = 1046 + (v - 300) * 0.48; u1 = 1124 + (v - 300) * 0.5
        p.append(mat(bevel(cprism('wr', cp([(u0, v), (u1, v), (u1 + 3, v + 8), (u0 + 3, v + 8)], 1.0), 17.2, 3.0), 0.3, 1), M['wd']))
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('sel', P(1060, 252), 5.0, *yy(sgn, 33.0, 37.0), 'Y', 12), 0.4, 1), M['stl']))                   # selector
        p.append(mat(bevel(cprism('sl', cp([(1060, 246), (1084, 244), (1086, 252), (1060, 258)], 2), 1.2, 0.3, sgn * 37.4), 0.2, 1), M['stl']))
    p.append(mat(bevel(cprism('mr', cp(rrect(936, 266, 960, 284, 3), 1.0), 36.0, 2.0), 0.3, 1), M['stl']))                     # drum release paddle
    return p

# ------------------------------------------------------------------ drum magazine (Mag): drum disc on the bore axis + fore-shroud grip
def build_mag():
    p = []; zc = Z(DCV); r = DR
    p.append(mat(bevel(plathe('Mag', [(X(DU0), 0), (X(DU0), r - 8), (X(DU0 + 8), r), (X(DU1 - 8), r), (X(DU1), r - 8), (X(DU1), 0)], 40, zc), 0.6, 1), M['gm']))
    for u in (DU0 + 14, DU1 - 20): p.append(mat(bevel(plathe('db', [(X(u), r - 1), (X(u), r + 2.2), (X(u + 8), r + 2.2), (X(u + 8), r - 1)], 40, zc), 0.4, 1), M['brs']))  # brass bands
    for k in range(24):                                                                                                       # rim rivets
        a = 2 * math.pi * k / 24; b = cyl('drv', P(DU0 + 40, DCV), 1.6, 0.0, 2.0, 'Y', 8)
        b.data.transform(Matrix.Translation((0, r - 0.6, 0))); p.append(rotX(mat(b, M['stl']), a, zc))
        b2 = cyl('drv', P(DU0 + 70, DCV), 1.6, 0.0, 2.0, 'Y', 8); b2.data.transform(Matrix.Translation((0, r - 0.6, 0))); p.append(rotX(mat(b2, M['stl']), a + math.pi / 24, zc))
    for k in range(4):                                                                                                        # wind-key + latch blocks
        a = k * math.pi / 2 + math.pi / 4; b = gbox('dl', X(DU0 + 34), X(DU0 + 60), -5.0, 5.0, zc + r - 2, zc + r + 3.4); p.append(rotX(mat(bevel(b, 0.5, 1), M['stl']), a, zc))
    # fore-shroud (support-hand grip): drum-shaped housing running forward under the brass plate
    fs = cprism('fs', cp(spl([(436, 352), (470, 334), (560, 330), (690, 332), (780, 336), (782, 468), (650, 470), (570, 456), (500, 430), (452, 396)], 3), 3), 43.0, 13.0)
    p.append(mat(bevel(fs, 0.6, 1), M['gm']))
    for sgn in (1, -1):
        for k in range(9): p.append(mat(bevel(cprism('gt', cp(rrect(560 + k * 22, 370, 570 + k * 22, 440, 3), 1.0), 1.4, 0.5, sgn * 43.2), 0.2, 1), M['blk']))   # grip texturing
        p.append(PL([(470, 344), (780, 344), (780, 356), (470, 356)], sgn, 43.0, M['brs'], 1.2, 0.4))                         # brass armour strip
        for k in range(10): p.append(rivet(480 + k * 30, 350, sgn, 44.2, 1.3, M['stl']))
    # feed interface: shell stack climbing into the receiver (visible behind the brass plate) + feed lips
    for k in range(5):
        v = 236 + k * 18
        p.append(mat(plathe('fh', [(X(746), 0), (X(746), 8.6), (X(772), 8.6), (X(772), 0)], 14, Z(v)), M['hul']))
        p.append(mat(bevel(plathe('fb', [(X(772), 0), (X(772), 9.6), (X(780), 9.6), (X(780), 0)], 14, Z(v)), 0.3, 1), M['brs']))
    for sgn in (1, -1): p.append(mat(bevel(gbox('fl', X(790), X(740), *yy(sgn, 11.0, 14.0), Z(330), Z(226)), 0.4, 1), M['gm']))
    return J('Mag', p)

def build_spin_drum():                                               # rotary face on the drum front: indexing gear, ammo pathways, shell heads
    p = []; zc = Z(DCV); xf = X(DU0)
    p.append(mat(bevel(plathe('SpinDrum', [(xf + 3.5, 0), (xf + 3.5, DR - 10), (xf + 0.5, DR - 12), (xf + 0.5, 0)], 40, zc), 0.4, 1), M['gm']))
    for k in range(3):                                                                                                        # concentric pathway ribs
        rr = 30 + k * 16; p.append(mat(plathe('pr', [(xf + 4.5, rr - 1.5), (xf + 4.5, rr + 1.5), (xf + 3.0, rr + 1.5), (xf + 3.0, rr - 1.5)], 40, zc), M['brs']))
    for k in range(10):                                                                                                       # shell heads in the outer pathway
        a = 2 * math.pi * k / 10; yc, zz = 62 * math.cos(a), zc + 62 * math.sin(a)
        c = mat(bevel(cyl('sh', (xf, 0), 8.4, 0.0, 1.0, 'X', 14), 0.3, 1) if False else plathe('sh', [(xf + 5.5, 0), (xf + 5.5, 8.6), (xf + 3.0, 8.6), (xf + 3.0, 0)], 14, zz, yc), M['brs'])
        p.append(c); p.append(mat(plathe('pp', [(xf + 6.0, 0), (xf + 6.0, 2.6), (xf + 5.0, 2.6), (xf + 5.0, 0)], 10, zz, yc), M['stl']))
    p.append(mat(bevel(plathe('ig', [(xf + 7.0, 0), (xf + 7.0, 16), (xf + 3.0, 18), (xf + 3.0, 0)], 24, zc), 0.4, 1), M['stl']))   # indexing gear hub
    for k in range(14):
        a = 2 * math.pi * k / 14; b = gbox('it', xf + 3.0, xf + 6.5, -1.6, 1.6, zc + 17, zc + 21); p.append(rotX(mat(b, M['stl']), a, zc))
    p.append(mat(plathe('ic', [(xf + 8.0, 0), (xf + 8.0, 5), (xf + 6.5, 5), (xf + 6.5, 0)], 12, zc), M['brs']))
    return J('SpinDrum', p)

# ------------------------------------------------------------------ folding stock: orange tube, hinge + latch, brown lower strut, brass butt + pad
def build_stock():
    p = []; zc = Z(124)
    p.append(mat(bevel(plathe('Stock', [(X(1232), 0), (X(1232), 13.0), (X(1236), 15.0), (X(1470), 15.0), (X(1476), 12.0), (X(1476), 0)], 20, zc), 0.4, 1), M['org']))
    p.append(mat(bevel(plathe('hc', [(X(1170), 0), (X(1170), 16.0), (X(1178), 19.0), (X(1226), 19.0), (X(1234), 16.0), (X(1234), 0)], 20, zc), 0.5, 1), M['brs']))   # hinge collar
    for u in (1186, 1204, 1222): p.append(mat(plathe('hr', [(X(u), 18.5), (X(u), 20.0), (X(u + 4), 20.0), (X(u + 4), 18.5)], 20, zc), M['gm']))
    p.append(mat(bevel(cyl('hp', P(1200, 148), 5.0, -22.0, 22.0, 'Y', 12), 0.4, 1), M['stl']))                                  # hinge pin
    p.append(mat(bevel(cprism('lb', cp(rrect(1190, 150, 1214, 162, 3), 1.0), 6.0, 1.5, 0.0), 0.3, 1), M['org']) if False else None)
    p.append(mat(bevel(cyl('lbt', P(1160, 124), 5.0, 18.0, 25.0, 'Y', 12), 0.4, 1), M['red']))                                  # folding-stock latch button
    p.append(mat(bevel(cprism('lst', cp([(1232, 168), (1440, 164), (1452, 196), (1232, 204)], 4), 13.0, 4.0), 0.4, 1), M['wd']))   # lower strut
    p.append(mat(bevel(cprism('dst', cp([(1420, 186), (1452, 176), (1508, 282), (1484, 296)], 3), 11.0, 3.5), 0.4, 1), M['brs']))   # diagonal brace
    bp = cprism('bp', cp([(1470, 104), (1532, 108), (1548, 126), (1552, 296), (1500, 298), (1488, 270), (1514, 250), (1514, 140), (1470, 134)], 5), 26.0, 8.0)
    p.append(mat(bevel(bp, 0.5, 1), M['brs']))
    for k in range(9): p.append(mat(bevel(cprism('rb', cp(rrect(1550, 118 + k * 19, 1560, 130 + k * 19, 2), 0.6), 24.0, 3.0), 0.3, 1), M['lth']))   # wearable rear pad ribs
    p.append(mat(bevel(cprism('pad', cp([(1548, 112), (1556, 116), (1556, 294), (1548, 296)], 2), 22.0, 4.0), 0.4, 1), M['lth']))
    for sgn in (1, -1):
        for (u, v) in ((1480, 118), (1534, 128), (1536, 284), (1506, 284)): p.append(rivet(u, v, sgn, 26.0, 1.6, M['stl']))
        for (u, v) in ((1260, 186), (1420, 182)): p += slot_screw(u, v, sgn, 13.0, 2.2)
        p.append(mat(bevel(cyl('sqd', P(1463, 232), 5.5, *yy(sgn, 9.0, 13.0), 'Y', 14), 0.4, 1), M['stl']))                    # rear QD cup
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); O['RecoilBolt'] = build_bolt()
    O['Optic'] = build_optic(); O['Lower'] = J('Lower', build_lower()); O['Mag'] = build_mag(); O['SpinDrum'] = build_spin_drum()
    O['Clockwork'] = build_spin(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['stl'])
    O['GlowVents'] = join('GlowVents', GP); O['GlowLens'] = join('GlowLens', GL)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1016, 280), 'Mag': P3(DU0 + 54, 300), 'SpinDrum': P3(DU0, DCV), 'RecoilBolt': P3(878, 104), 'Clockwork': P3(1100, 234)})

run(build_all, 'mbz')
