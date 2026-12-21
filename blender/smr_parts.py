# SAINT MARCHING parts (exec'd by build_smr.py after the plt helper header). Ref is a true ortho turnaround (side/top/rear):
# grid refs/myth/smr_grid.png = raw image, side view, 0.45 mm/px, bore V 190, muzzle left. Hammered-steel body with slotted top rail,
# gold knotwork + rune bands, bronze-ringed amber orb, open window with revolver cylinder + bronze gear train, hammered rear receiver
# with cross stamp, dark lower frame + trigger guard, carved wood grip with bronze knot inlay, bronze crossbow limbs deployed per the
# top view with a glowing string to the cylinder, front sling hook. Moving: Trigger, SpinCore (cylinder + gears), RecoilBolt.
exec(open(os.path.join(_d, 'rmp_parts.py'), encoding='utf8').read().split('def build_muzzle')[0].replace('BV = 325', 'BV = 190'))
exec(open(os.path.join(_d, 'engrave.py'), encoding='utf8').read())
def OL(name, st, m, cr=0.55): return mat(oloft(name, [(X(u), Z(vt), Z(vb), hw, ct, cb) for u, vt, vb, hw, ct, cb in st], crown=cr, sh=0.4), m)
def V(u, y, v): return Vector((X(u), y, Z(v)))
HW = 26.0


def knot(box, y, seed, per=120.0):
    """interlaced knotwork: three braided sine strands with teardrop loops at the ends"""
    u0, v0, u1, v1 = box; vc = (v0 + v1) / 2; A = (v1 - v0) * 0.42; out = []
    for j in range(3):
        ph = j * 2.094
        pts = [(u, vc + A * math.sin(ph + (u - u0) / per * 6.283)) for u in [u0 + (u1 - u0) * i / 48 for i in range(49)]]
        out.append(line(pts, y, M['gld'], 0.65))
    for (cu, d) in ((u0 + 6, 1), (u1 - 6, -1)):
        out.append(line([(cu, vc), (cu + d * A * 0.8, vc - A * 0.9), (cu + d * A * 1.6, vc), (cu + d * A * 0.8, vc + A * 0.9), (cu, vc)], y, M['gld'], 0.6))
    return out

def runes(u0, u1, v, y, seed, s=6, step=16):
    out = []
    for k, u in enumerate(range(int(u0), int(u1), step)): out.append(rune(u, v, y, seed + k, s))
    return out

def build_body():
    p = [OL('Receiver', [(150, 125, 255, HW - 2, 7.0, 6.0), (170, 122, 255, HW, 9.0, 7.0), (630, 122, 255, HW, 9.0, 7.0)], M['stl'])]
    p.append(mat(bevel(cprism('nose', cp([(110, 145), (152, 140), (152, 242), (110, 238)], 6), HW - 4, 6.0), 0.5, 1), M['blk']))
    p.append(mat(bevel(plathe('bore', [(X(104), 0), (X(104), 15.0), (X(112), 16.0), (X(112), 0)], 24, Z(BV)), 0.3, 1), M['blk']))
    p.append(mat(plathe('bi', [(X(103), 9.0), (X(103), 12.0), (X(130), 12.0), (X(130), 9.0)], 20, Z(BV)), M['blk']))
    rail = mat(bevel(cprism('rail', cp([(130, 108), (825, 108), (830, 126), (130, 126)], 3), 16.0, 4.0), 0.4, 1), M['blk'])
    for a, b in ((165, 235), (255, 325), (345, 415), (432, 470)): through(rail, rrect(a, 112, b, 121, 4), ch=0.5, hw=30)
    p.append(rail)
    p.append(mat(bevel(cprism('lr', cp([(118, 235), (632, 235), (632, 258), (118, 258)], 3), HW + 0.5, 4.0), 0.4, 1), M['blk']))
    p.append(mat(bevel(cprism('ur', cp([(120, 300), (305, 300), (305, 325), (120, 325)], 3), 12.0, 3.0), 0.4, 1), M['blk']))
    p.append(mat(bevel(cprism('lk', cp([(130, 255), (300, 255), (300, 302), (130, 302)], 3), 14.0, 3.0), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        y = sgn * (HW + 0.3)
        p.append(PL(rrect(160, 135, 620, 230, 6), sgn, HW, M['stl2'], 1.0, 0.5))
        p.append(line([(165, 140), (615, 140), (615, 226), (165, 226), (165, 140)], y + sgn * 1.0, M['gld'], 0.55))
        p += knot((172, 146, 328, 222), y + sgn * 1.0, 901)
        p += knot((444, 146, 556, 222), y + sgn * 1.0, 911, 112.0)
        p.append(PL(rrect(330, 186, 440, 210, 3), sgn, HW + 1.0, M['blk'], 1.05, 0.3))
        p += runes(340, 432, 198, y + sgn * 1.9, 921 + 50 * (sgn > 0), 8, 15)
        p.append(PL(rrect(620, 112, 828, 132, 3), sgn, HW - 8.0, M['gld'], 0.8, 0.3))
        cu, cv = 595, 200                                          # amber orb
        p.append(mat(bevel(cprism('ob', cp(circ(cu, cv, 36, 28), 0.0), 3.0, 1.2, y + sgn * 1.6), 0.3, 1), M['brz']))
        p.append(ring(cu, cv, 33, y + sgn * 4.8, M['gld'], 0.8))
        for k in range(12):
            a = 2 * math.pi * k / 12; p.append(blob('ok', cu + 29 * math.cos(a), cv + 29 * math.sin(a), y + sgn * 4.6, 1.6, 1.0, 1.6, M['brz'], 6))
        GP.append(blob('orb', cu, cv, y + sgn * 3.0, 11.5, 5.5, 11.5, M['tp'], 20)); GP.append(blob('oh', cu - 4, cv - 4, y + sgn * 7.0, 5.0, 2.0, 5.0, M['cy'], 12))
        p += dscrews([(160, 245), (620, 245), (140, 160), (140, 225)], sgn, HW + 0.8, 1.6, M['brz'], 0.9)
    hook = [mat(bevel(cprism('hk', cp(rrect(160, 322, 182, 345, 3), 0.5), 4.0, 1.0), 0.2, 1), M['blk']), ring(171, 355, 9, 0.0, M['brz'], 2.2)]
    hook[1].rotation_euler = (0, 0, 0); p += hook
    return J('Receiver', snap2(p))

def build_window():                       # open frame around cylinder + gears
    p = [mat(bevel(cprism('Window', cp([(628, 122), (836, 122), (836, 292), (628, 292)], 4), HW, 6.0), 0.5, 1), M['stl'])]
    through(p[0], rrect(645, 138, 825, 282, 6), ch=1.0, hw=60)
    p.append(mat(bevel(gbox('wb', X(826), X(644), -10.0, 10.0, Z(284), Z(276)), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        p.append(line([(640, 134), (830, 134), (830, 288), (640, 288), (640, 134)], sgn * (HW + 0.4), M['brz'], 0.8))
        p += dscrews([(636, 130), (830, 130), (636, 286), (830, 286)], sgn, HW + 0.6, 1.5, M['brz'], 0.8)
    return J('Window', snap2(p))

def build_spin():                         # revolver cylinder + gear train (SpinCore rotates about the bore axis of the cylinder)
    cz = 205; p = [mat(bevel(plathe('SpinCore', [(X(654), 0), (X(654), 25.0), (X(660), 28.0), (X(735), 28.0), (X(740), 25.0), (X(740), 0)], 36, Z(cz)), 0.5, 1), M['stl'])]
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.5; o = mat(bevel(gbox('fl', X(732), X(662), -4.0, 4.0, -3.0, 3.0), 0.5, 1), M['blk'])
        o.data.transform(Matrix.Translation((0, 0, Z(cz))) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, 27.0))); p.append(o)
    for k in range(6):
        a = 2 * math.pi * k / 6; o = mat(cyl('ch', (0.0, 0.0), 5.5, X(653), X(650), 'X', 14), M['blk'])
        o.data.transform(Matrix.Translation((0, 0, Z(cz))) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, 16.0))); p.append(o)
    for (u, v, r, n) in ((770, 175, 22, 16), (800, 230, 18, 14), (770, 250, 14, 12), (810, 170, 12, 10)):
        for yy in (-12.0, 4.0):
            g = mat(bevel(cprism('gr', cp([(u + (r + (2.5 if k % 2 else 0)) * math.cos(2 * math.pi * k / (2 * n)), v + (r + (2.5 if k % 2 else 0)) * math.sin(2 * math.pi * k / (2 * n))) for k in range(2 * n)], 0.0), 2.5, 0.4, yy), 0.2, 1), M['brz'])
            p.append(g); p.append(mat(bevel(cyl('ax', P(u, v), 3.0, yy - 3.0, yy + 3.0, 'Y', 10), 0.2, 1), M['gld']))
    p.append(mat(bevel(plathe('st', [(X(745), 0), (X(745), 6.0), (X(828), 6.0), (X(828), 0)], 12, Z(cz)), 0.2, 1), M['gld']))
    return join('SpinCore', p)

def build_rear():                         # hammered rear receiver with cross stamp
    p = [OL('Rear', [(832, 160, 292, HW + 1.0, 8.0, 6.0), (930, 165, 290, HW + 1.0, 9.0, 7.0), (986, 176, 282, HW - 1.0, 9.0, 7.0)], M['stl'])]
    p.append(mat(bevel(plathe('rc', [(X(986), 0), (X(986), 18.0), (X(998), 18.0), (X(998), 0)], 24, Z(225)), 0.3, 1), M['brz']))
    p.append(mat(bevel(cprism('hm', cp([(960, 150), (990, 156), (994, 176), (962, 176)], 2), 8.0, 2.0), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        y = sgn * (HW + 1.0)
        p.append(PL(rrect(848, 192, 922, 232, 4), sgn, HW + 1.0, M['blk'], 1.05, 0.3))
        p.append(PL([(866, 198), (874, 198), (874, 208), (884, 208), (884, 216), (874, 216), (874, 226), (866, 226), (866, 216), (856, 216), (856, 208), (866, 208)], sgn, HW + 2.2, M['stl2'], 0.6, 0.2))
        p.append(PL([(896, 200), (902, 200), (902, 210), (910, 210), (910, 216), (902, 216), (902, 226), (896, 226), (896, 216), (888, 216), (888, 210), (896, 210)], sgn, HW + 2.2, M['stl2'], 0.6, 0.2))
        p.append(PL(rrect(842, 268, 900, 276, 2), sgn, HW + 1.0, M['brz'], 0.8, 0.3))
        p += dscrews([(852, 185), (940, 262)], sgn, HW + 1.4, 1.5, M['brz'], 0.8)
    return J('Rear', snap2(p))

def build_frame():                        # dark lower frame + trigger guard
    p = [mat(bevel(cprism('Frame', cp([(630, 285), (850, 285), (850, 330), (700, 330), (690, 380), (660, 380), (650, 330), (630, 320)], 6), 18.0, 5.0), 0.5, 1), M['blk'])]
    g = mat(bevel(cprism('tg', cp([(690, 320), (845, 320), (845, 400), (760, 404), (700, 392)], 6), 9.0, 2.5), 0.4, 1), M['blk'])
    through(g, rrect(712, 330, 834, 388, 14), ch=0.5, hw=20); p.append(g)
    for sgn in (1, -1): p += dscrews([(665, 300), (835, 300)], sgn, 18.4, 1.4, M['brz'], 0.8)
    return J('Frame', snap2(p))

GRIP = [(840, 268), (960, 255), (1000, 300), (1075, 480), (1068, 500), (945, 525), (930, 505), (895, 400), (850, 330)]
TRG = [(800, 322), (814, 322), (820, 350), (812, 382), (796, 386), (804, 352)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 18), 22.0, 9.0), 0.6, 1), M['wd'])]
    p.append(mat(bevel(cprism('gc', cp([(932, 500), (1070, 478), (1076, 494), (945, 522)], 4), 23.0, 4.0), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        y = sgn * 22.0
        pan = [(908, 365), (965, 355), (1010, 470), (955, 482)]
        p.append(PL(pan, sgn, 22.0, M['wd2'], 1.0, 0.5))
        p.append(line(pan + [pan[0]], y + sgn * 1.0, M['brz'], 0.8))
        cx, cy = 958, 418
        for k in range(3):
            p.append(line([(cx - 20 + k * 3, cy - 40 + k * 10), (cx + 18, cy - 10 + k * 8), (cx - 14 + k * 4, cy + 20 + k * 6), (cx + 12, cy + 42)], y + sgn * 1.0, M['brz'], 0.7))
        p.append(spiral(cx - 6, cy - 22, 9, 1.4, sgn, y + sgn * 1.0, M['brz'], 0.6, 1)); p.append(spiral(cx + 4, cy + 26, 9, 1.4, sgn, y + sgn * 1.0, M['brz'], 0.6, -1))
        for k in range(10): p.append(line([(880 + k * 12, 270 + k * 2), (930 + k * 12, 500 - k * 3)], y + sgn * 0.3, M['wd2'], 0.35) if k % 3 == 0 else None)
    return J('Grip', snap2([q for q in p if q]))

def limb(sgn):
    """bronze crossbow limb, deployed per the top view: from the front pivot sweeping out and back to the tip"""
    zc = Z(270)
    path = [V(160, sgn * 30.0, 270), V(230, sgn * 58.0, 270), V(330, sgn * 82.0, 270), V(430, sgn * 92.0, 270), V(510, sgn * 90.0, 270)]
    pts = tpts([(160, 270, sgn * 30.0), (240, 270, sgn * 62.0), (340, 270, sgn * 84.0), (430, 270, sgn * 93.0), (510, 270, sgn * 90.0)], 40)
    bm = bmesh.new(); rings = []; n = len(pts)
    for i, c in enumerate(pts):
        t = i / (n - 1); w = 7.0 * (1 - t) + 4.5 * t; h = 8.0 * (1 - t) + 5.5 * t
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); s = Vector((0, 0, 1)).cross(d).normalized()
        prof = [(-w, -h * 0.6), (-w * 0.6, -h), (w * 0.6, -h), (w, -h * 0.6), (w, h * 0.6), (w * 0.6, h), (-w * 0.6, h), (-w, h * 0.6)]
        rings.append([bm.verts.new(c + s * a + Vector((0, 0, b))) for a, b in prof])
    for i in range(n - 1):
        for k in range(8): bm.faces.new((rings[i][k], rings[i][(k + 1) % 8], rings[i + 1][(k + 1) % 8], rings[i + 1][k]))
    bm.faces.new(rings[0]); bm.faces.new(list(reversed(rings[-1])))
    o = [mat(mk('lb', bm), M['brz'])]
    for i in range(4, n - 4, 6):
        c = pts[i]; o.append(mat(tube_path('cw', [c + Vector((0, 0, -9.5)), c + Vector((0, 0, 9.5))], 1.4, M['blk'], 6), M['blk']))
    tip = pts[-1]; o.append(mat(bevel(cyl('tp', (tip.x, tip.y), 8.0, tip.z - 11.0, tip.z + 11.0, 'Z', 16), 0.4, 1), M['brz']))
    o.append(mat(bevel(cyl('pv', (pts[0].x, pts[0].y), 10.0, pts[0].z - 14.0, pts[0].z + 14.0, 'Z', 18), 0.4, 1), M['brz']))
    o.append(mat(bevel(gbox('ar', pts[0].x + 6, pts[0].x - 6, *sorted((sgn * 10.0, sgn * 34.0)), zc - 8, zc + 8), 0.4, 1), M['blk']))
    gl = pts[n // 5]; GP.append(mat(bevel(gbox('lg', gl.x + 8, gl.x - 8, gl.y - 3, gl.y + 3, gl.z + 7.5, gl.z + 10.5), 0.3, 1), M['vg']))
    GP.append(mat(tube_path('str', [tip + Vector((0, -sgn * 6.0, 0)), V(752, sgn * 14.0, 235)], 0.8, M['vg'], 6), M['vg']))
    return o

def build_bow():
    p = limb(1) + limb(-1)
    p.append(mat(bevel(gbox('ns', X(780), X(745), -14.0, 14.0, Z(245), Z(225)), 0.4, 1), M['brz']))   # string nock block
    return J('Bow', p)

def build_all():
    materials()
    O = {}
    for n, f in (('Receiver', build_body), ('Window', build_window), ('Rear', build_rear), ('Frame', build_frame), ('Grip', build_grip), ('Bow', build_bow)): O[n] = f()
    O['SpinCore'] = build_spin()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.5), 4.0, 1.0), 0.2, 1), M['brz'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp([(950, 140), (985, 150), (985, 160), (950, 156)], 1), 6.0, 1.5), 0.3, 1), M['brz'])
    conform_glow(O)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(806, 326), 'RecoilBolt': P3(968, 150), 'SpinCore': P3(697, 205)})
