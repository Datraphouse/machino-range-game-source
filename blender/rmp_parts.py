
# RAMPARTER parts (exec'd by build_rmp.py after the plt helper header). Grid refs/myth/rmp_grid.png crop 20,60 shear 0.06, 0.85 mm/px,
# bore V 325, muzzle left. Engraved gold shroud with see-through barrel window + glowing coils, twin gold coil bands, slanted gold
# receiver with own sun-wing medallion, black text plates (own text), gold mag, carbon hex stock skeleton, brass scope.
BV = 325

def snap2(p, maxt=1.9, emb=0.25):        # seat thin decals (lines, screws, text, glow inlays) on the nearest surface, plates included
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); bm = bmesh.new(); dec = []
    for o in p:
        if not o or o.type != 'MESH': continue
        ys = [(o.matrix_world @ v.co).y for v in o.data.vertices]
        if ys and max(ys) - min(ys) <= maxt and abs(sum(ys) / len(ys)) > 8: dec.append(o); continue
        me = o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    tree = BVHTree.FromBMesh(bm)
    for o in dec:
        ws = [o.matrix_world @ v.co for v in o.data.vertices]; ys = [w.y for w in ws]; sgn = 1 if sum(ys) > 0 else -1
        inner = min(ys) if sgn > 0 else max(ys); best = None
        for w in ws[::max(1, len(ws) // 16)]:
            h = tree.ray_cast(Vector((w.x, sgn * 400.0, w.z)), Vector((0, -sgn, 0)), 800.0)
            if h[0] is not None and (best is None or sgn * h[0].y > sgn * best): best = h[0].y
        if best is None: continue
        d = best - inner - sgn * emb
        if abs(d) < 12.0: o.location.y += d
    bm.free(); return [o for o in p if o]
def lat(name, prof, seg=24, v=BV): return plathe(name, [(X(u), r) for u, r in prof], seg, Z(v))

def build_muzzle():
    p = [mat(bevel(lat('Muzzle', [(8, 0), (8, 17.0), (14, 21.5), (46, 21.5), (50, 18.0), (60, 18.0), (60, 0)]), 0.4, 1), M['blk'])]
    p.append(mat(plathe('bo', [(X(6), 7.0), (X(6), 10.0), (X(40), 10.0), (X(40), 7.0)], 20, Z(BV)), M['blk']))
    for k in range(4): p.append(mat(bevel(lat('mr', [(18 + k * 7, 21.0), (18 + k * 7, 23.0), (21 + k * 7, 23.0), (21 + k * 7, 21.0)]), 0.2, 1), M['gld']))
    return J('Muzzle', p)

def build_barrel():                       # barrel seen through the shroud window: black collars + glowing core
    p = [mat(bevel(lat('Barrel', [(56, 0), (56, 11.0), (460, 11.0), (460, 0)], 20), 0.3, 1), M['stl'])]
    for (a, b, r) in ((160, 205, 21.0), (235, 290, 22.0), (370, 420, 22.0), (440, 455, 19.0)):
        p.append(mat(bevel(lat('cl', [(a, 0), (a, r - 2), (a + 4, r), (b - 4, r), (b, r - 2), (b, 0)], 24), 0.3, 1), M['blk']))
        for u in (a + 8, b - 8): p.append(mat(bevel(lat('cr', [(u - 2, r - 0.5), (u - 2, r + 1.2), (u + 2, r + 1.2), (u + 2, r - 0.5)], 24), 0.2, 1), M['gld']))
    for (a, b) in ((100, 160), (205, 235), (290, 370), (420, 440)): GP.append(mat(lat('gw', [(a, 0), (a, 14.0), (b, 14.0), (b, 0)], 16), M['vg']))
    return J('Barrel', p)

def OL(name, st, m, cr=0.55): return mat(oloft(name, [(X(u), Z(vt), Z(vb), hw, ct, cb) for u, vt, vb, hw, ct, cb in st], crown=cr, sh=0.4), m)
FW, RW = 35.0, 42.0                       # front barrel shroud half-width, rear shroud half-width (width step at u 470)
def build_shroud():
    f = OL('Shroud', [(40, 262, 358, 28.0, 8.0, 8.0), (100, 238, 410, FW, 11.0, 11.0), (472, 226, 410, FW, 12.0, 12.0)], M['gld'])
    r = OL('sr', [(468, 226, 410, RW, 15.0, 13.0), (680, 226, 410, RW, 15.0, 13.0), (745, 190, 410, RW, 16.0, 13.0), (800, 190, 410, RW, 16.0, 13.0)], M['gld'])
    through(f, rrect(100, 298, 455, 352, 10), ch=1.2, hw=60)                 # see-through barrel window
    through(r, rrect(560, 268, 720, 300, 8), ch=1.0, hw=60)                  # glowing coil slot
    p = [f, r]
    GP.append(mat(bevel(gbox('cw', X(716), X(564), -34, 34, Z(272), Z(296)), 0.3, 1), M['cy']))
    p.append(mat(bevel(cprism('top', cp([(110, 220), (680, 220), (690, 232), (100, 232)], 2), 26.0, 6.0), 0.4, 1), M['scl']))  # stepped top rail
    p.append(mat(bevel(cprism('top2', cp([(150, 212), (640, 212), (648, 222), (142, 222)], 2), 16.0, 4.0), 0.4, 1), M['gld']))
    p.append(mat(bevel(cprism('lip', cp([(100, 400), (790, 400), (790, 418), (100, 418)], 2), 30.0, 3.0), 0.3, 1), M['scl']))
    for sgn in (1, -1):
        p.append(PL(rrect(112, 246, 462, 288, 6), sgn, FW, M['scl'], 1.2, 0.5))             # upper engraved strip
        p.append(PL(rrect(478, 246, 560, 288, 6), sgn, RW, M['scl'], 1.2, 0.5))
        p.append(PL(rrect(478, 304, 790, 390, 8), sgn, RW, M['scl'], 1.4, 0.5))             # rear panel
        p.append(PL(rrect(112, 360, 455, 392, 6), sgn, FW, M['scl'], 1.2, 0.5))             # lower strip
        p.append(PL([(595, 300), (725, 300), (740, 315), (725, 330), (595, 330), (580, 315)], sgn, RW + 1.4, M['blk'], 1.0, 0.4))
        GP.append(PL([(600, 306), (720, 306), (730, 315), (720, 324), (600, 324), (590, 315)], sgn, RW + 2.5, M['vg'], 0.5, 0.2))
        p += filigree((116, 249, 458, 285), sgn, sgn * (FW + 1.3), 501 + sgn, 9)
        p += filigree((482, 336, 785, 386), sgn, sgn * (RW + 1.5), 511 + sgn, 11)
        p += filigree((116, 363, 451, 389), sgn, sgn * (FW + 1.3), 521 + sgn, 8)
        for u in range(130, 440, 26): p.append(blob('dt', u, 398, sgn * (FW + 0.4), 1.4, 0.6, 1.4, M['blk'], 6))
        p += dscrews([(106, 300), (106, 350), (462, 300), (462, 350)], sgn, FW + 1.2, 1.6, M['gld'], 0.9)
        p += dscrews([(785, 320), (485, 296)], sgn, RW + 1.2, 1.6, M['gld'], 0.9)
        p.append(PL(rrect(150, 224, 178, 236, 2), sgn, 26.5, M['blk'], 1.0, 0.3))
    p.append(mat(bevel(cprism('rb', cp(rrect(55, 240, 65, 405, 3), 1), FW + 1.6, 2.4), 0.3, 1), M['gld']))
    for u in (470, 560, 790): p.append(mat(bevel(cprism('rb', cp(rrect(u - 5, 228, u + 5, 412, 3), 1), RW + 2.5, 2.4), 0.3, 1), M['gld']))
    return J('Shroud', snap2(p))

def build_coils():                        # coil housing with two gold bands + glowing coil bars
    p = [mat(bevel(lat('Coils', [(700, 0), (700, 26.0), (710, 30.0), (930, 30.0), (940, 26.0), (940, 0)], 28, 240), 0.4, 1), M['blk'])]
    for (a, b) in ((735, 795), (835, 905)):
        p.append(mat(bevel(lat('bd', [(a, 0), (a, 33.0), (a + 5, 37.0), (b - 5, 37.0), (b, 33.0), (b, 0)], 28, 240), 0.4, 1), M['gld']))
        for u in (a + 10, b - 10): p.append(mat(bevel(lat('br', [(u - 3, 36.5), (u - 3, 38.5), (u + 3, 38.5), (u + 3, 36.5)], 28, 240), 0.2, 1), M['scl']))
    for (a, b) in ((712, 733), (797, 833), (907, 928)):
        for k in range(3): GP.append(mat(lat('cg', [(a + k * (b - a) / 3 + 1, 0), (a + k * (b - a) / 3 + 1, 31.0), (a + (k + 1) * (b - a) / 3 - 1, 31.0), (a + (k + 1) * (b - a) / 3 - 1, 0)], 24, 240), M['vg']))
    p.append(mat(bevel(lat('pp', [(900, 0), (900, 10.0), (1040, 10.0), (1040, 0)], 16, 200), 0.3, 1), M['blk']))
    return J('Coils', p)

RC = [(800, 300), (890, 212), (1080, 205), (1105, 245), (1105, 400), (880, 400), (800, 380)]
def build_receiver():
    p = [mat(bevel(cprism('Receiver', cp(RC, 8), 44.0, 16.0), 0.5, 1), M['gld'])]
    through(p[0], rrect(1020, 232, 1080, 262, 8), ch=0.8, hw=60)
    GP.append(mat(bevel(gbox('rw', X(1078), X(1022), -36, 36, Z(260), Z(234)), 0.3, 1), M['cy']))
    p.append(mat(bevel(cprism('rtop', cp([(895, 200), (1080, 196), (1090, 210), (888, 214)], 2), 28.0, 5.0), 0.4, 1), M['scl']))
    for sgn in (1, -1):
        p.append(PL([(815, 300), (895, 222), (1010, 220), (1010, 270), (900, 270), (870, 300), (870, 390), (815, 380)], sgn, 44.0, M['scl'], 1.4, 0.5))
        p += filigree((900, 226, 1005, 266), sgn, sgn * 45.6, 611 + sgn, 9)
        cu, cv = 860, 330                                          # own sun-wing medallion
        p.append(mat(bevel(cprism('md', cp(circ(cu, cv, 42, 28), 0.0), 2.0, 1.0, sgn * 45.5), 0.3, 1), M['gld']))
        p.append(ring(cu, cv, 40, sgn * 47.6, M['scl'], 0.8)); p.append(ring(cu, cv, 33, sgn * 47.6, M['gld'], 0.5))
        p.append(mat(bevel(cprism('sun', cp(circ(cu, cv - 6, 9, 16), 0.0), 1.4, 0.4, sgn * 47.6), 0.2, 1), M['gld']))
        for k in range(5):
            a = math.pi * (0.15 + 0.175 * k); p.append(line([(cu, cv - 6), (cu - 28 * math.cos(a), cv - 6 - 22 * math.sin(a) * 0.9)], sgn * 47.7, M['gld'], 0.9))
            p.append(line([(cu, cv - 6), (cu + 28 * math.cos(a), cv - 6 - 22 * math.sin(a) * 0.9)], sgn * 47.7, M['gld'], 0.9))
        p.append(line([(cu - 12, cv + 22), (cu, cv + 6), (cu + 12, cv + 22)], sgn * 47.7, M['gld'], 0.9))
        p += dscrews([(1095, 255), (1095, 390), (890, 392)], sgn, 45.2, 1.6, M['gld'], 0.9)
    return J('Receiver', snap2(p))

def build_plates():                       # black side plates with own markings
    p = [mat(bevel(cprism('Plates', cp([(905, 278), (1170, 278), (1175, 400), (905, 400)], 6), 47.0, 10.0), 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(PL(rrect(920, 284, 1080, 330, 5), sgn, 47.0, M['scl'], 1.0, 0.4))
        p.append(mat(textw('RAMPARTER', 110.0, 1000, Z(300), sgn, lambda x, z: 47.9, 0.5), M['gld']))
        p.append(mat(textw('BASTION FORGE MK I', 92.0, 1000, Z(320), sgn, lambda x, z: 47.9, 0.35), M['gld']))
        p.append(PL(rrect(920, 358, 1060, 390, 5), sgn, 47.0, M['blk'], 1.2, 0.4))
        p.append(line([(924, 362), (1056, 362), (1056, 386), (924, 386), (924, 362)], sgn * 48.4, M['gld'], 0.5))
        p.append(mat(textw('WARDEN OF THE LINE', 92.0, 990, Z(374), sgn, lambda x, z: 47.9, 0.35), M['gld']))
        p.append(PL(rrect(1090, 284, 1165, 345, 5), sgn, 47.0, M['scl'], 1.0, 0.4))
        p.append(mat(textw('UNIT 001', 52.0, 1127, Z(314), sgn, lambda x, z: 47.9, 0.35), M['gld']))
        for k in range(10): p.append(line([(925 + k * 13, 334), (925 + k * 13, 352)], sgn * 48.0, M['scl'], 0.6))
        p += dscrews([(912, 290), (912, 392), (1168, 290), (1168, 392)], sgn, 47.6, 1.5, M['gld'], 0.8)
    p.append(mat(bevel(lat('ch', [(1100, 0), (1100, 26.0), (1170, 26.0), (1170, 0)], 20, 300), 0.4, 1), M['blk']))   # charging housing
    for u in (1110, 1160): p.append(mat(bevel(lat('cr', [(u - 4, 25.0), (u - 4, 28.0), (u + 4, 28.0), (u + 4, 25.0)], 20, 300), 0.2, 1), M['gld']))
    return J('Plates', snap2(p))

def build_rear():                         # black rear receiver + top rail + glow window
    p = [mat(bevel(cprism('Rear', cp([(1100, 235), (1315, 235), (1315, 345), (1240, 345), (1100, 345)], 8), 30.0, 9.0), 0.5, 1), M['blk'])]
    through(p[0], rrect(1185, 272, 1300, 312, 10), ch=0.8, hw=60)
    GP.append(mat(bevel(gbox('gw', X(1296), X(1189), -22, 22, Z(308), Z(276)), 0.3, 1), M['cy']))
    p.append(mat(bevel(gbox('rail', X(1310), X(1100), -14.0, 14.0, Z(235), Z(218)), 0.5, 1), M['stl']))
    for u in range(1108, 1305, 12): p.append(mat(bevel(gbox('rt', X(u + 6), X(u), -15.0, 15.0, Z(220), Z(212)), 0.3, 1), M['stl']))
    for sgn in (1, -1):
        p.append(PL(rrect(1110, 245, 1180, 335, 5), sgn, 30.0, M['scl'], 1.2, 0.4))
        p.append(line([(1190, 268), (1305, 268)], sgn * 31.4, M['gld'], 0.6)); p.append(line([(1190, 318), (1305, 318)], sgn * 31.4, M['gld'], 0.6))
        p += dscrews([(1120, 255), (1170, 325)], sgn, 31.2, 1.4, M['gld'], 0.8)
    return J('Rear', snap2(p))

def build_rail():                         # under-barrel skeleton bar with long slot + front loop
    p = [mat(bevel(cprism('LowRail', cp([(295, 405), (880, 405), (880, 440), (650, 440), (640, 485), (300, 485)], 8), 17.0, 6.0), 0.5, 1), M['blk'])]
    through(p[0], rrect(370, 422, 640, 464, 20), ch=1.0, hw=40)
    through(p[0], rrect(306, 422, 340, 462, 12), ch=0.8, hw=40)
    for sgn in (1, -1):
        p.append(line([(660, 420), (870, 420)], sgn * 17.4, M['gld'], 0.6))
        p += dscrews([(700, 425), (850, 425)], sgn, 17.2, 1.4, M['scl'], 0.8)
    return J('LowRail', snap2(p))

def build_optic():                        # brass scope with orange reticle lens
    p = [mat(bevel(plathe('Optic', [(X(1035), 0), (X(1035), 36.0), (X(1042), 40.0), (X(1100), 40.0), (X(1112), 26.0), (X(1150), 22.0), (X(1230), 22.0),
                                        (X(1245), 30.0), (X(1310), 36.0), (X(1316), 32.0), (X(1316), 0)], 32, Z(145)), 0.5, 1), M['gld'])]
    for (a, b, r) in ((1050, 1062, 41.5), (1080, 1090, 41.5), (1250, 1262, 35.5), (1290, 1300, 37.0)):
        p.append(mat(bevel(plathe('or', [(X(a), r - 2), (X(a), r), (X(b), r), (X(b), r - 2)], 32, Z(145)), 0.2, 1), M['blk']))
    p.append(mat(bevel(plathe('oc', [(X(1150), 0), (X(1150), 24.0), (X(1225), 24.0), (X(1225), 0)], 24, Z(145)), 0.3, 1), M['blk']))
    for sgn in (1, -1): p.append(mat(bevel(cyl('tu', P(1235 - 25 * (sgn < 0), 145), 13.0, *(sorted((sgn * 20.0, sgn * 34.0))), 'Y', 20), 0.3, 1), M['gld']))
    p.append(mat(bevel(gbox('tt', X(1198), X(1178), -9.0, 9.0, Z(120), Z(100)), 0.4, 1), M['gld']))
    GL.append(mat(plathe('gl', [(X(1033), 0), (X(1033), 34.0), (X(1036), 34.0), (X(1036), 0)], 32, Z(145)), M['lens']))
    for (u0, u1) in ((1135, 1170), (1205, 1240)):
        p.append(mat(bevel(cprism('rg', cp([(u0, 160), (u1, 160), (u1 + 4, 215), (u0 - 4, 215)], 3), 18.0, 3.0), 0.4, 1), M['blk']))
        p.append(mat(bevel(cyl('rs', P((u0 + u1) / 2, 200), 4.0, 18.0, 20.0, 'Y', 12), 0.2, 1), M['gld']))
    return J('Optic', [q for q in p if q])

def build_reticle():
    rr = []
    y = 0.0
    for (a, b) in (((-26, 0), (26, 0)), ((0, -26), (0, 26))):
        rr.append(mat(tube_path('rc', [Vector((X(1031), a[0], Z(145) + a[1])), Vector((X(1031), b[0], Z(145) + b[1]))], 0.6, M['vg'], 5), M['vg']))
    pts = [Vector((X(1031), 18 * math.cos(2 * math.pi * k / 32), Z(145) + 18 * math.sin(2 * math.pi * k / 32))) for k in range(33)]
    rr.append(mat(tube_path('rc', pts, 0.6, M['vg'], 5), M['vg']))
    GP.extend(rr)

GRIP = [(1250, 345), (1305, 345), (1330, 470), (1290, 475), (1255, 400)]
TRG = [(1222, 352), (1232, 352), (1236, 392), (1226, 404), (1220, 396), (1226, 382)]
def build_frame():
    p = [mat(bevel(cprism('Frame', cp([(1170, 340), (1260, 340), (1260, 380), (1170, 380)], 6), 24.0, 6.0), 0.5, 1), M['stl'])]
    g = mat(bevel(cprism('gd', cp([(1190, 375), (1262, 375), (1262, 425), (1205, 425), (1190, 405)], 6), 12.0, 3.0), 0.4, 1), M['gld'])
    through(g, rrect(1202, 380, 1252, 418, 8), ch=0.6, hw=20); p.append(g)
    return J('Frame', p)

def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 22.0, 9.0), 0.6, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(PL([(1268, 360), (1300, 360), (1318, 455), (1292, 458)], sgn, 23.0, M['grp'], 1.2, 0.5))
        for k in range(6): p.append(line([(1275 + k * 2, 372 + k * 14), (1302 + k * 2, 372 + k * 14)], sgn * 24.4, M['blk'], 0.5))
    return J('Grip', snap2(p))

def hexes(box, sgn, y, r=20):
    u0, v0, u1, v1 = box; out = []; row = 0; v = v0 + r
    while v <= v1 - r * 0.8:
        u = u0 + r + (r * 0.9 if row % 2 else 0)
        while u <= u1 - r * 0.8:
            h = [(u + r * math.cos(math.pi / 3 * k), v + r * 0.88 * math.sin(math.pi / 3 * k)) for k in range(6)]
            out.append(PL(cp(h, 0.2), sgn, y, M['grp'], 1.4, 0.6)); out.append(line(h + [h[0]], sgn * (y + 1.4), M['vg'] if (row + int(u)) % 5 == 0 else M['gld'], 0.5))
            u += r * 1.8
        v += r * 1.55; row += 1
    return out

def build_stock():
    p = [mat(oloft('Stock', [(X(u), Z(vt), Z(vb), hw, 10.0, 8.0) for u, vt, vb, hw in [(1300, 238, 340, 29.0), (1340, 236, 340, 28.0), (1470, 230, 330, 25.0), (1490, 228, 330, 24.0)]], crown=0.55, sh=0.4), M['blk'])]
    p.append(mat(bevel(cprism('strut', cp([(1290, 440), (1330, 420), (1470, 380), (1475, 410), (1340, 445), (1300, 478)], 6), 18.0, 6.0), 0.5, 1), M['blk']))
    p.append(mat(bevel(cprism('post', cp([(1300, 340), (1330, 340), (1340, 430), (1310, 440)], 4), 18.0, 6.0), 0.5, 1), M['blk']))
    p.append(mat(bevel(cprism('butt', cp([(1470, 215), (1520, 210), (1535, 240), (1535, 430), (1500, 440), (1470, 410)], 10), 27.0, 9.0), 0.5, 1), M['blk']))
    p.append(mat(bevel(cprism('pad', cp([(1522, 215), (1540, 222), (1540, 436), (1522, 440)], 4), 26.0, 5.0), 0.4, 1), M['grp']))
    for sgn in (1, -1):
        p += hexes((1310, 240, 1468, 332), sgn, 29.5)
        p.append(line([(1480, 250), (1495, 265), (1510, 250)], sgn * 28.2, M['gld'], 0.8)); p.append(ring(1495, 255, 10, sgn * 28.2, M['gld'], 0.6))
        p.append(line([(1488, 290), (1495, 310), (1502, 290)], sgn * 28.2, M['gld'], 0.8))
        p += dscrews([(1480, 400), (1300, 455)], sgn, 27.6, 1.4, M['gld'], 0.8)
    return J('Stock', snap2(p))

def build_mag():
    p = [mat(bevel(cprism('Magazine', cp([(1058, 395), (1185, 395), (1190, 455), (1180, 465), (1065, 465), (1055, 455)], 5), 24.0, 6.0), 0.4, 1), M['gld'])]
    for sgn in (1, -1):
        p.append(PL(rrect(1070, 405, 1120, 455, 5), sgn, 24.0, M['blk'], 1.0, 0.4))
        for i in range(5):
            for j in range(4): p.append(blob('sp', 1078 + i * 9, 413 + j * 10, sgn * 25.3, 1.6, 0.6, 1.6, M['blk'], 6))
        p += [line([(1128, 405), (1178, 405), (1178, 455), (1128, 455), (1128, 405)], sgn * 25.0, M['scl'], 0.6), spiral(1153, 430, 16, 1.6, sgn, sgn * 25.0, M['scl'], 0.6, 1)]
    return J('Magazine', snap2(p))

def build_all():
    materials()
    O = {}
    for n, f in (('Muzzle', build_muzzle), ('Barrel', build_barrel), ('Shroud', build_shroud), ('Coils', build_coils), ('Receiver', build_receiver),
                 ('Plates', build_plates), ('Rear', build_rear), ('LowRail', build_rail), ('Optic', build_optic), ('Frame', build_frame),
                 ('Grip', build_grip), ('Stock', build_stock), ('Magazine', build_mag)): O[n] = f()
    build_reticle()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp([(1176, 286), (1200, 286), (1214, 300), (1200, 314), (1176, 314)], 2), 34.0, 3.0), 0.3, 1), M['gld'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1226, 356), 'RecoilBolt': P3(1188, 300), 'Magazine': P3(1120, 395)})
