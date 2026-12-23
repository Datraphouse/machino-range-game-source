# BABY BOUNCER compact grenade launcher (game id bby, build id bbx). Traced through the solved photo camera (refcam/bbx_vp.py) on Rare Grade/Baby Bouncer.jpg. Lettering and marks are our own.
# Moving: Trigger, Magazine (window cassette with its shells slides out along the leaning face).
_v = open(os.path.join(_d, 'vgx_parts.py'), encoding='utf8').read().split('\ndef build_barrel()')[0]
exec(_v.replace("\"'vgx_vp.py'\"", "\"'bbx_vp.py'\""))
def _grab(fn, *names):
    t = open(os.path.join(_d, fn), encoding='utf8').read().split('\n')
    for n in names:
        i = next(k for k, l in enumerate(t) if l.startswith('def ' + n + '(')); j = i + 1
        while j < len(t) and t[j].startswith((' ', '\t')): j += 1
        exec('\n'.join(t[i:j]), globals())
_grab('ptx_parts.py', 'st', 'solid', 'soft', 'ibox'); _grab('vgx_parts.py', 'tryf'); _grab('dbx_parts.py', 'brush'); _grab('ltx_parts.py', 'mv', 'plan', 'seam', 'rings', 'dome_', 'xinv', 'braid'); _grab('lox_parts.py', 'solid', 'txs', 'wedge', 'sc', 'gear', 'spl', 'drum_', 'ins2', 'smoothp', 'ball_'); _grab('ptx_parts.py', '_dup2')
XF, XB, XR = -277.0, -307.6, -442.8                                                        # chamber box: front plane, end of the grey band, rear plane
CZ = 0.0; GLW = []; GPN = []; PLH = []; PLC = []; GLB_ = []; GDR = []; OPX = {}
def decal(o, P, Y, m, e=.12):                                                              # paint that follows the surface: slice of the body pushed out a hair
    q = _dup2(o); q = cut(q, yprism(tri(mx(P, Y)), -70, 70, m), op='INTERSECT'); me = q.data; me.update(); k = (at3(1, 0, 0) - at3(0, 0, 0)).length
    n = [v.normal.copy() for v in me.vertices]
    for v, a in zip(me.vertices, n): v.co += a * e * k
    me.materials.clear(); me.materials.append(m)
    for f in me.polygons: f.material_index = 0
    return q
def crown(o, LV, sh=.42):                                                                  # narrows a finished part with height: LV = [(z, width factor)], facets split at every level so plates and screws stay on the surface
    O0, Xa, Ya, Za = at3(0, 0, 0), at3(1, 0, 0), at3(0, 1, 0), at3(0, 0, 1); ex, ey, ez = Xa - O0, Ya - O0, Za - O0; k2 = ez.length_squared; bm = bmesh.new(); bm.from_mesh(o.data)
    for z, _ in LV[:-1]: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=O0 + ez * z, plane_no=ez.normalized(), dist=1e-7)
    for v in bm.verts:
        d = v.co - O0; y, z = d.dot(ey) / k2, d.dot(ez) / k2
        if z <= LV[0][0]: continue
        for (a, fa), (b, fb) in zip(LV, LV[1:]):
            if z <= b or b == LV[-1][0]: g = fa + (fb - fa) * min(1.0, (z - a) / (b - a)); break
        dy = y * (g - 1); v.co += ey * dy - ex * abs(dy) * sh * 0
    bm.normal_update(); bm.to_mesh(o.data); bm.free(); return o
def pill(a, b, w):                                                                         # stadium outline (px) from centre a to centre b, half height w
    t = math.atan2(b[1] - a[1], b[0] - a[0]); return [(a[0] + w * math.cos(t + math.pi / 2 + math.pi * i / 6), a[1] + w * math.sin(t + math.pi / 2 + math.pi * i / 6)) for i in range(7)] + [(b[0] + w * math.cos(t - math.pi / 2 + math.pi * i / 6), b[1] + w * math.sin(t - math.pi / 2 + math.pi * i / 6)) for i in range(7)]
def wing(u, v, k, Y, s, m):                                                                # our own mark: split shield with three stepped feathers a side
    out = [pl([(u - .16 * k, v - .1 * k), (u, v - .42 * k), (u + .16 * k, v - .1 * k), (u + .1 * k, v + .36 * k), (u, v + .55 * k), (u - .1 * k, v + .36 * k)], Y, .25, .02, m, s, .1)]
    for g in (1, -1):
        for i, (a, b) in enumerate(((1.0, -.62), (.8, -.3), (.55, .02))): out.append(pl([(u + g * .22 * k, v + (.02 + i * .16) * k), (u + g * a * k, v + b * k), (u + g * (a - .06) * k, v + (b + .22) * k), (u + g * .22 * k, v + (.13 + i * .16) * k)], Y, .25, .02, m, s, .1))
    return out
def Q3(u, v, y): q = CAM.at_y(u, v, y); return at3(q[0], y, q[1])
def yl(u, v, Y, prof, m, s=1, n=64):                                                        # lathe about a cross axis; prof = [(y mm, r)], centre read on plane Y
    q = CAM.at_y(u, v, Y); y0, y1 = prof[0][0], prof[-1][0]
    if y1 == y0: y1 = y0 + 1e-3
    return lathe3(at3(q[0], s * y0, q[1]), at3(q[0], s * y1, q[1]), [((y - y0) / (y1 - y0), r) for y, r in prof], m, n)
def limb(L, r, m, n=40):                                                                   # rounded strut through (u, v, y[, r]) points with a blended radius, both sides
    out = []
    for s in (1, -1):
        C = smoothp([mir(Q3(*q[:3]), s) for q in L], 8); k = (at3(1, 0, 0) - at3(0, 0, 0)).length; R_ = [(q[3] if len(q) > 3 else r) for q in L]; V = []; F = []; N = None; K_ = len(C)
        for i, p in enumerate(C):
            T = (C[min(i + 1, K_ - 1)] - C[max(i - 1, 0)]).normalized(); N = (N - T * N.dot(T)).normalized() if N else T.orthogonal().normalized(); B_ = T.cross(N); t = i / (K_ - 1) * (len(R_) - 1); j = min(int(t), len(R_) - 2); r_ = (R_[j] + (R_[j + 1] - R_[j]) * (t - j)) * k
            V += [tuple(p + (N * math.cos(2 * math.pi * g / n) + B_ * math.sin(2 * math.pi * g / n)) * r_) for g in range(n)]
        for i in range(K_ - 1): F += [(i * n + g, i * n + (g + 1) % n, (i + 1) * n + (g + 1) % n, (i + 1) * n + g) for g in range(n)]
        F += [tuple(range(n))[::-1], tuple(range((K_ - 1) * n, K_ * n))]; out.append(fix_(mat(_mesh('limb', V, F, m), m)))
    return out
def drape(o, T, s, h=.45):                                                                 # lay a thin sticker on a leaning wall
    k = (at3(0, 1, 0) - at3(0, 0, 0)).length; ys = [abs(v.co.y) for v in o.data.vertices]; mid = (min(ys) + max(ys)) / 2
    for v in o.data.vertices:
        h_ = T.ray_cast(Vector((v.co.x, s * 200 * k, v.co.z)), Vector((0, -s, 0)))
        if h_[0] is not None: v.co.y = h_[0].y + s * k * (h if abs(v.co.y) > mid else -.35)
    return o
def flare(o, L, Y, d, w, m, k=5):                                                          # rounded scoop round a through opening: outline L grows by w over the last d mm of depth
    P = [Vector((a, b)) for a, b in mx(cr(L, 2, .22), Y)]; n = len(P); ar = sum(P[i].x * P[(i + 1) % n].y - P[(i + 1) % n].x * P[i].y for i in range(n)); g = 1 if ar > 0 else -1; N = []
    for i in range(n): t = (P[(i + 1) % n] - P[i - 1]).normalized(); N.append(Vector((t.y, -t.x)) * g)
    N = [(N[i - 1] + N[i] * 2 + N[(i + 1) % n]).normalized() for i in range(n)]; lv = [(w * (1 - math.cos(math.pi / 2 * j / k)), Y - d + d * math.sin(math.pi / 2 * j / k)) for j in range(k + 1)] + [(w, Y + 6)]
    for s in (1, -1):
        V = [tuple(at3((P[i] + N[i] * e).x, s * y, (P[i] + N[i] * e).y)) for e, y in lv for i in range(n)]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(lv) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(lv) - 1) * n, len(lv) * n))]
        b = fix_(mat(_mesh('flr', V, F, m), m)); bm = bmesh.new(); bm.from_mesh(b.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method='EAR_CLIP'); bm.to_mesh(b.data); bm.free(); cut(o, b)
    return o
def strip(L, R_): return [[L[i], R_[i], R_[i + 1], L[i + 1]] for i in range(len(L) - 1)]
def bolt(u, v, Y, r, s, p, m=None): p += [disc(u, v, Y + .1, r * 1.28, 1.2, s, M['blk'], 36), disc(u, v, Y + .7, r, 1.8, s, m or M['stl2'], 36), disc(u, v, Y + .85, r * .5, 1.4, s, M['blk'], 6)]
def _ax(): O0 = at3(0, 0, 0); return O0, at3(1, 0, 0) - O0, at3(0, 1, 0) - O0, at3(0, 0, 1) - O0
def sl(u, v):                                                                              # photo px on the leaning face y + z = 73 -> (x, -t), t = mm down the lean
    r = CAM.ray(u, v); A = np.array([CAM.X, CAM.Z - CAM.Y, -r]).T; q = np.linalg.solve(A, -(CAM.T + CAM.Y * 73.0)); return float(q[0]), -(28.0 - float(q[1])) * math.sqrt(2)
def lean(o, s=1):                                                                          # stand a flat piece (x, height, -t) up on the leaning face
    O0, ex, ey, ez = _ax(); k2 = ez.length_squared; c = math.sqrt(.5)
    for v in o.data.vertices: d = v.co - O0; h, t = d.dot(ey) / k2, -d.dot(ez) / k2; v.co = O0 + ex * (d.dot(ex) / k2) + ey * s * (45 + c * (h + t)) + ez * (28 + c * (h - t))
    return fix_(o)
def slp(P, h0, h1, m, s=1): return lean(yprism(tri([sl(*q) for q in P]), h0, h1, m), s)
def slt(st_, a, b, m, h, s=1): A, B = sl(*a), sl(*b); return lean(txm(st_, A, B, .1, m, h), s)
def txm(st_, A, B, Y, m, h):                                                               # lettering straight in mm on the side plane
    pa, pb = CAM.proj(A[0], Y, A[1]), CAM.proj(B[0], Y, B[1]); return txr(st_, tuple(pa[:2]), tuple(pb[:2]), Y, 1, m, h)
def fx(P, x=None): return [CAM.at_x(u, v, XF if x is None else x) for u, v in P]
def xp2(P, x0, x1, m): return [xprism(P, x0, x1, m), xprism([(-y, z) for y, z in P][::-1], x0, x1, m)]    # both halves
def cylx(y, z, x0, x1, r, m, c=1.0, n=48): return lathe3(at3(x0, y, z), at3(x1, y, z), [(0, 0), (0, r - c), (c / abs(x1 - x0), r), (1 - c / abs(x1 - x0), r), (1, r - c), (1, 0)], m, n)
def tread(P, Y, s, m, st=3.2, r=.75):                                                      # raised pip grid inside an outline: rubber and mesh pads
    Q = mx(P, Y); X_ = [q[0] for q in Q]; Z_ = [q[1] for q in Q]; V, F = [], []
    ins = lambda x, z: sum(((Q[i][1] > z) != (Q[i - 1][1] > z)) and x < (Q[i - 1][0] - Q[i][0]) * (z - Q[i][1]) / (Q[i - 1][1] - Q[i][1]) + Q[i][0] for i in range(len(Q))) % 2
    z, k = min(Z_), 0
    while z < max(Z_):
        x = min(X_) + (k % 2) * st / 2
        while x < max(X_):
            if all(ins(x + a, z + b) for a, b in ((r * 1.3, 0), (-r * 1.3, 0), (0, r * 1.3), (0, -r * 1.3))):
                n = len(V); V += [tuple(at3(x + r * f * math.cos(j * math.pi / 3), s * (Y + e), z + r * f * math.sin(j * math.pi / 3))) for f, e in ((1, -.3), (.62, .5)) for j in range(6)]; F += [(n + j, n + (j + 1) % 6, n + 6 + (j + 1) % 6, n + 6 + j) for j in range(6)] + [tuple(range(n + 6, n + 12))]
            x += st
        z += st * .87; k += 1
    return fix_(mat(_mesh('trd', V, F, m), m))
def build_barrel():
    B, B2, G, D, K, S2, W, H = M['blu'], M['bl2'], M['gry'], M['gyd'], M['blk'], M['stl2'], M['wht'], M['drk']; p = []
    OC = [(17, 31), (28, 30), (42, 15.9), (42, -18.6), (30, -30.6), (16, -32)]; x0, x1 = -15.0, -262.0
    o = xprism(hs(OC), x0, x1, B); o = bevel(o, 1.2, 2, 20); T = tree(o); o0 = _dup2(o)
    P = [(658, 0)]; ST = mv([(533, 301), (565, 297), (568, 313), (548, 362), (538, 372), (500, 382), (514, 368), (536, 317)], 40, 42)
    for s in (1, -1):                                                                      # 16 x 6 vent holes, long groove, seam at the nose
        for i in range(16):
            for j in range(6):
                u, v = 468.2 + i * 6.66, 336.6 + j * 6.9 - i * 1.02; q = CAM.at_y(u, v, 42); p.append(ycm(q[0], q[1], 1.65, s, 41.7, 42.42, K, 10)); p.append(ycm(q[0], q[1], 2.05, s, 41.7, 42.32, B2, 12))
        addp(p, lnC(T, [(305, 370.6), (430, 349.6), (434, 352), (434, 358), (430, 361.6), (306, 381.6)], s, K, .85, .0, 4), lnC(T, [(305, 370), (305.6, 382)], s, K, .7, .0, 2), lnC(T, [(307, 384), (432, 363.6)], s, M['ble'], .3, .0, 4), lnC(T, [(297.6, 341), (299.6, 352), (300.4, 368)], s, M['ble'], .35, .0, 3))
        t = txr('BABY BOUNCER . SOFT LOAD', (324, 344), (458, 324.4), 35.4, s, W, 6.6); p.append(drape(t, T, s, .3))
    p.append(decal(o0, ST, 42, W, .2)); bpy.data.objects.remove(o0); p.append(o)
    u_ = xprism(hs([(25, -29), (30, -30), (26, -33), (18, -35.6)]), -22, -262, H); p.append(bevel(u_, 1.0, 2, 28))
    # muzzle: slatted mouth, lip, two collars, clamp foot
    p.append(bevel(lx(0, 0, [(0, 22.6), (0, 26.4), (-1.6, 28.4), (-7, 30.4), (-9, 30.4), (-9, 22.6)], D, 96), .5, 2, 30)); p.append(lx(0, 0, [(-7, 0), (-7, 23), (-9, 23), (-9, 0)], K, 72)); p.append(lx(0, 0, [(.2, 22.7), (.2, 23.9), (-3, 23.9), (-3, 22.7)], S2, 96))
    for a, b, r in ((-8.6, -11.4, 33.6), (-12.2, -15.6, 35.4), (-16.2, -18.6, 34.0)): q = xprism(hs([(r * .42, r * .92), (r, r * .40), (r, -r * .46), (r * .62, -r * .92)]), a, b, G); p.append(bevel(q, .7, 2, 30))
    for i in range(-6, 7): z = i * 3.35; w = math.sqrt(max(1, 22.4 ** 2 - z * z)); p.append(bevel(xprism([(-w, z - .45), (w, z - .45), (w, z + .45), (-w, z + .45)], -3.0, -7.4, M['slt']), .15, 1, 30))
    f = xprism(hs([(12, -24), (25, -26), (26, -29.6), (19, -33.6), (12, -34.4)]), -1.5, -13, D); p.append(bevel(f, .9, 2, 30)); p.append(bevel(pl([(280.6, 407), (287.6, 405), (292, 413), (282, 418)], 27.4, 5, 1.2, M['lgr'], 1, .8), .4, 2, 30)); p.append(bevel(pl([(280.6, 407), (287.6, 405), (292, 413), (282, 418)], 27.4, 5, 1.2, M['lgr'], -1, .8), .4, 2, 30))
    return J('Barrel', p)
def build_ridge():                                                                         # hood, long side ridge with its light chamfer, top rail, second blue rail, grey shell
    G, L, D, K, S2, B, B2, H = M['gry'], M['lgr'], M['gyd'], M['blk'], M['stl2'], M['blu'], M['bl2'], M['drk']; p = []; x = lambda u, v, y=26: Xp(u, v, y)
    h = xprism(hs([(8, 52.6), (15.6, 46.4), (17.4, 39), (25.4, 32.4), (26, 21), (15, 19)]), -3.2, x(330, 300), G); cut(h, hull_x([(26.1, 60, 0), (40, 60, -14)], h)) if 0 else None; p.append(bevel(h, 1.0, 3, 26))
    f = xprism(hs([(7, 45), (17, 37.6), (24, 31.4), (24, 14), (10, 14)]), 0, -5, H); cut(f, lx(0, 0, [(6, 0), (6, 29), (-8, 29), (-8, 0)], K, 64)); p.append(bevel(f, .8, 2, 30))
    r = xprism(hs([(14, 40), (18, 39), (26, 32.2), (26.4, 22), (15, 19)]), x(328, 310), x(779, 255), G); p.append(bevel(r, .8, 2, 26)); T = tree(r)
    e = [lathe3(at3(x(779, 262) + 1, s * 13, 30), at3(x(779, 262) - 7, s * 13, 30), [(0, 0), (0, 13), (.5, 12), (1, 8), (1, 0)], G, 40) for s in (1, -1)]; p += e
    xa, xb = x(332, 330), x(486, 300)                                                       # dark scalloped vents between ridge and blue cover
    p.append(xprism(hs([(24, 32), (28.6, 31), (31.4, 28), (31, 24), (20, 20)]), xa, xb, K))
    for i in range(10): c = xa - 9 - i * (xa - xb - 16) / 9.6; q = xprism(hs([(25, 33), (29.4, 32), (33.2, 28), (32.6, 24), (24, 21)]), c + 5.4, c - 5.4, D); p.append(bevel(q, 1.4, 2, 30))
    # upper cover with the dotted seam, screws and end cap
    c = xprism(hs([(7, 48.6), (14.4, 44), (15.4, 39.4), (14, 38)]), x(325, 296, 15), x(478, 266, 15), G); p.append(bevel(c, .8, 2, 26)); Tc = tree(c)
    for s in (1, -1):
        for i in range(46): u = 330 + i * 3.1; q = CAM.at_y(u, 308.6 - (u - 330) * .134, 15.6); p.append(ycm(q[0], q[1] + .6, .55, s, 15.2, 16.0, M['bed'], 6))
        addp(p, lnC(Tc, [(456, 280), (459, 288), (458, 294)], s, K, .5, .0, 2), lnC(T, [(481, 291), (483, 303)], s, K, .9, .0, 2))
        for u, v in ((379.5, 298.6), (431, 291.6), (448.6, 289.6), (467, 288)): bolt(u, v, 15.4, 1.9, s, p)
    # blue upper rail and the segmented dark spine
    b = xprism(hs([(9, 52.6), (14.6, 48.6), (17, 43), (17, 37), (12, 36)]), x(474, 268, 15), x(771, 236, 15), B); p.append(bevel(b, .9, 2, 26)); Tb = tree(b)
    for s in (1, -1): addp(p, lnC(Tb, [(478, 284), (600, 268), (765, 246)], s, M['ble'], .35, .0, 5), lnC(Tb, [(587, 258), (592, 268)], s, K, .6, .0, 2))
    x0 = x(587, 252, 8); x1 = x(716, 236, 8)
    for i in range(6): a = x0 + (x1 - x0) * i / 6; q = xprism(hs([(5.4, 57), (9.4, 54.4), (10, 50), (6, 49)]), a - .5, a + (x1 - x0) / 6 + .5, D); p.append(bevel(q, .6, 2, 30))
    # light grey shell over the receiver
    g = cq([(774, 238.4), (858, 223), (862, 232), (867, 262), (862, 266), (812, 274), (805, 270), (794, 252)], 25, 25, 5.5, M['she'], r=2); g = soft(g, 2.6, 22); p.append(g)
    for s in (1, -1):
        for u, v in ((804.6, 260.4), (838, 256)): p += [disc(u, v, 25.1, 3.0, 1.2, s, H, 28), disc(u, v, 25.2, 2.2, 1.2, s, K, 28)]
    p.append(bevel(cq([(783, 246), (795, 262), (800, 276), (800, 300), (786, 300), (778, 262)], 27, 27, 3, G, r=1.4), .7, 2, 28)); return J('Ridge', p)
def cassette(s, p, gl):                                                                      # window cassette: carrier plate, three soft-load shells, clear cover
    OR, OR2, S2, G, L, K = M['shl'], M['sh2'], M['stl2'], M['gry'], M['lgr'], M['blk']; c = math.sqrt(.5)
    w = [(658.6, 286), (740, 271.6), (756, 275.4), (773, 307), (766, 332.6), (692.4, 344.6)]
    if 1:                                                                                  # rectangular box: floor, end walls, side rails
        q = lean(yprism(tri([(XB - 5, -12), (XR + 36, -12), (XR + 36, -46), (XB - 5, -46)]), -34, -30.5, K), s); p.append(q)
        for a, b in ((XB - 5, XB - 8), (XR + 38, XR + 35)): q = lean(yprism(tri([(a, -6), (b, -6), (b, -52), (a, -52)]), -33, -5, M['gyd']), s); p.append(bevel(q, .5, 2, 30))
        for a, b in ((-8, -11), (-49, -52)): q = lean(yprism(tri([(XB - 5, a), (XR + 36, a), (XR + 36, b), (XB - 5, b)]), -33 if a > -20 else -27, -8, M['gyd']), s); p.append(bevel(q, .5, 2, 30))
        a, b = sl(681, 317), sl(744, 304); print('SHELL', [round(k, 1) for k in a + b]) if s > 0 else None; ax = -(a[1] + b[1]) / 2; xa, xb = a[0], b[0]
        for t in (ax,): 
            C = lambda x, h=-13.5: at3(x, s * (45 + c * (h - 3.4 + t)), 28 + c * (h - 3.4 - t)); L_ = abs(xb - xa)
            p.append(lathe3(C(xa), C(xb), [(0, 0), (.0, 7), (.02, 11), (.05, 13), (.09, 13.6), (.09, 0)], M['she'], 64)); p.append(bevel(lathe3(C(xa), C(xb), [(.085, 0), (.085, 13.9), (.1, 14.4), (.78, 14.4), (.79, 13.7), (.82, 13.7), (.83, 14.6), (.88, 14.6), (.89, 13.6), (.92, 13.6), (.93, 14.9), (1, 14.9), (1, 0)], OR, 64), .25, 1, 30))
            p.append(bevel(lathe3(C(xb), C(xb - 17), [(0, 0), (0, 12.4), (1, 12.4), (1, 0)], S2, 8), .8, 2, 30))
        for P in ([(664, 297), (718, 286), (723, 301), (674, 311)], [(690, 334), (739, 323.6), (745, 334), (696, 343)]): q = slp(P, -11, -5, L, s); p.append(bevel(q, .8, 2, 30))
        for u, v in ((681, 301), (705, 337)): a = sl(u, v); q = lean(yprism([(a[0] + 2.4 * math.cos(i * math.pi / 8), a[1] + 2.4 * math.sin(i * math.pi / 8)) for i in range(16)], -5.4, -4.4, S2), s); p.append(q); q = lean(yprism([(a[0] + 1.3 * math.cos(i * math.pi / 3), a[1] + 1.3 * math.sin(i * math.pi / 3)) for i in range(6)], -5, -4.2, K), s); p.append(q)
        gl.append(slp(w, -1.6, -.6, M['lens'], s))
def build_magazine(): p = []; cassette(1, p, GDR); return J('Magazine', p)
def build_module():                                                                        # 180 mm wide eight-sided chamber box; the photo shows both side edges
    G, L, D, K, S2, H, C, B2 = M['gry'], M['lgr'], M['gyd'], M['blk'], M['stl2'], M['drk'], M['crb'], M['bl2']; p = []
    OC = [(18, 32), (45, 28), (90, -17), (90, -114), (84, -121), (32, -171.5), (10, -176)]; sh = lambda d: [(y - d if y > 20 else y, z - d if z > 0 else z + d) for y, z in OC]
    f = xprism(hs(sh(2.0)), XF, XF - 8, H); p.append(bevel(f, 2.2, 2, 28))
    b = xprism(hs(OC[:4] + [(90, -113), (86, -117), (70, -118), (70, -20), (30, 20)]), XF - 5.4, XB, L); p.append(bevel(b, 2.0, 3, 28))
    d = xprism(hs([(60, -100), (88, -112), (86, -119), (32, -171.5), (10, -176)]), XF - 5, XB, H); p.append(bevel(d, 1.6, 2, 28))
    i_ = xprism(hs([(18, 28), (40, 24), (78, -14), (78, -112), (72, -124), (32, -160), (10, -163)]), XB + 3, XR + 4, D); w = [(657, 285), (740, 270), (757, 274), (775, 307), (767, 334), (692, 346)]
    for s in (1, -1): cut(i_, slp(w, -34, 12, K, s))
    p.append(bevel(i_, 1.0, 2, 28))
    # leaning frame round the window, rear end frame
    for s in (1, -1):
        q = lean(yprism(tri([(XB + .4, .6), (XR, .6), (XR, -63.4), (XB + .4, -63.4)]), -7, 0, L), s); cut(q, slp(w, -20, 12, K, s)); p.append(bevel(q, .8, 2, 30))
        p.append(slp([(655, 283), (741, 267.6), (759, 272), (778, 307), (769, 337), (691, 349), (692, 346), (767, 334), (775, 307), (757, 274.6), (740, 270.6), (657, 286)], -.6, .5, M['tea'], s))
    r = xprism(hs(OC[:5] + [(74, -128), (70, -118), (74, -20), (36, 18), (18, 20)]), XR + 9, XR - 3, G); p.append(bevel(r, 1.6, 2, 28)); r = xprism(hs(sh(5)), XR + 2, XR - 9, H); p.append(bevel(r, 3, 2, 28))
    # front plate: mesh panels, corner screws in their notches
    HX = fx([(620, 364), (638, 389), (638.6, 441), (617.6, 470), (607.6, 466), (607.6, 380)]); 
    for q in xp2(HX, XF + .8, XF - 1, C): p.append(bevel(q, .5, 1, 30))
    for q in xp2(fx([(619.6, 367), (636, 390), (636.4, 440), (616.6, 467), (609, 463), (609, 382)]), XF + 1.1, XF - 1, M['msh']): p.append(q)
    c = [sum(a) / len(HX) for a in zip(*HX)]; pts = [(c[0] + (i - 9) * 2.6 + (j % 2) * 1.3, c[1] + (j - 26) * 2.3) for j in range(53) for i in range(19)]; ins = lambda x, z: sum(((HX[i][1] > z) != (HX[i - 1][1] > z)) and x < (HX[i - 1][0] - HX[i][0]) * (z - HX[i][1]) / (HX[i - 1][1] - HX[i][1]) + HX[i][0] for i in range(len(HX))) % 2
    V, F = [], []
    for y, z in pts:
        if not all(ins(y + a, z + b_) for a, b_ in ((2.6, 0), (-2.6, 0), (0, 2.8), (0, -2.8))): continue
        for s in (1, -1): n = len(V); V += [tuple(at3(XF + e, s * (y + r_ * math.cos(j * math.pi / 3)), z + r_ * math.sin(j * math.pi / 3))) for r_, e in ((.95, 1.0), (.5, 1.8)) for j in range(6)]; F += [(n + j, n + (j + 1) % 6, n + 6 + (j + 1) % 6, n + 6 + j) for j in range(6)] + [tuple(range(n + 6, n + 12))]
    p.append(fix_(mat(_mesh('msh', V, F, C), C)))
    for s in (1, -1):
        for y, z in ((73.6, -10.5), (73, -118.5)): p += [cylx(s * y, z, XF + 1.4, XF - 6, 7.8, K), cylx(s * y, z, XF + 2.6, XF - 4, 5.2, S2), cylx(s * y, z, XF + 2.9, XF - 2, 2.4, K, .3, 6)]
        # outer band marks: punched dots, lettering, white dash
        for j in range(18):
            for i in range(2): q = CAM.at_y(666.4 + i * 2.6 + (j % 2) * 1.2, 371 + j * 2.1, 90); p.append(ycm(q[0], q[1], .5, s, 89.7, 90.12, K, 8))
        t = pl([(684, 401), (686.6, 400), (687, 421), (684.6, 420.6)], 90.2, .5, .05, M['wht'], s, .4); p.append(t); t = txr('LOAD 40', (684, 368), (690, 367), 90, s, M['wht'], 3.0); p.append(t); t = txr('SOFT', (684, 380), (690, 379), 90, s, M['wht'], 3.0); p.append(t)
        q = pl([(692, 443), (816, 416), (816, 424), (692, 452)], 86, 9, 1.6, G, s, 1); p.append(bevel(q, .6, 2, 30))                       # lip rail below the console
        q = pl([(692, 456), (772, 439), (776, 441), (776, 450), (748, 478), (694, 492)], 80, 4, 2, H, s, 1); p.append(bevel(q, .8, 2, 30))
    # lower braces to the frame
    for a, b_ in (((742, 476), (768, 497)),): p.append(bevel(cq([(738, 478), (752, 472), (806, 430), (812, 440), (796, 470), (770, 494), (760, 494), (748, 484)], 30, 30, 4, H, r=1.4), .8, 2, 28)); p.append(bevel(cq([(786, 454), (797, 444), (797.6, 468), (787, 473)], 20, 20, 2.4, G, r=1), .5, 2, 28))
    # receiver neck to the stock and the stepped rear wall (hidden in the photo, seen by the shooter)
    n = xprism(hs([(14, 34), (21, 27), (22.5, 10), (22.5, -52), (18, -82), (12, -88)]), XR + 4, -556, H); p.append(bevel(n, 1.6, 2, 28))
    for x0, x1, w in ((XR - 8, XR - 18, 27), (XR - 26, XR - 31, 25)): q = xprism(hs([(16, 35), (w, 25), (w, -56), (w - 6, -80), (12, -91)]), x0, x1, G); p.append(bevel(q, 1.4, 2, 28))
    q = xprism(hs(sh(17)), XR - 8, XR - 13.5, D); p.append(bevel(q, 2.2, 2, 28)); q = xprism(hs(sh(27)), XR - 13, XR - 17, G); p.append(bevel(q, 1.6, 2, 28))
    for s in (1, -1):
        for y, z in ((56, -8), (62, -60), (54, -112)): p += [cylx(s * y, z, XR - 16, XR - 19.4, 6.4, K), cylx(s * y, z, XR - 16, XR - 21, 4.6, S2), cylx(s * y, z, XR - 18, XR - 21.3, 2.2, K, .3, 6)]
        for i in range(5): q = xprism([(s * 34, -26 - i * 13), (s * 50, -26 - i * 13), (s * 50, -33 - i * 13), (s * 34, -33 - i * 13)][::s], XR - 16, XR - 18.6, H); p.append(bevel(q, .8, 1, 30))
    p.append(cylx(0, -118, XR - 10, XR - 24, 24, D, 3, 64)); p.append(cylx(0, -118, XR - 20, XR - 26, 17, S2, 1.4, 56)); p.append(cylx(0, -118, XR - 24, XR - 26.6, 10, K, .6, 6))
    cassette(-1, p, GPN); return J('Module', p)
def build_console():                                                                       # fold-out keyboard tray and screens on the loader's side only (the photo's far side has none)
    G, L, D, K, S2, H, C, B, B2, CY = M['gry'], M['lgr'], M['gyd'], M['blk'], M['stl2'], M['drk'], M['crb'], M['blu'], M['bl2'], M['cyn']; p = []; Y = 131.0; YP_ = 83.0
    q = pl([(692, 356), (800, 334), (806, 334), (806, 390), (692, 412)], YP_ - 1.4, 5, .6, H, 1, .5); p.append(q); q = pl([(693, 357), (724, 350), (712, 367), (693, 371)], YP_ - .6, 2, .4, C, 1, .5); p.append(q); p.append(tread([(694, 358), (723, 351.6), (711.6, 366), (694, 369.6)], YP_ - .5, 1, C, 2.4, .6))
    q = pl([(727, 352), (800, 337.6), (800, 372), (730, 389), (720, 385), (693, 376), (693, 371), (713, 367)], YP_, 3, .7, D, 1, .8); p.append(bevel(q, .4, 2, 30))
    yk = YP_ + .25
    for i in range(5):
        for j in range(3): a, b = 731 + i * 5.3, 354.4 + j * 7.9 - i * 1.12; GLW.append(pl([(a, b), (a + 4.4, b - .9), (a + 4.4, b + 5.4), (a, b + 6.4)], yk, .5, .05, CY, 1, .2))
    bar = lambda a, b, w=.45: GLW.append(mat(tube_path('ln', [at3(CAM.at_y(*c, yk)[0], yk, CAM.at_y(*c, yk)[1]) for c in (a, b)], w, CY, 6), CY))
    A, B_, Cc, Dd = (777, 346.6), (799, 341.4), (799, 360), (777, 365.6); lp = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for a, b in ((A, B_), (B_, Cc), (Cc, Dd), (Dd, A)): bar(a, b, .6)
    for t in (.2, .4, .6, .8): bar(lp(A, B_, t), lp(Dd, Cc, t), .3)
    for t in (.25, .5, .75): bar(lp(A, Dd, t), lp(B_, Cc, t), .3)
    for st_, a, b, h in (('47', (765, 357.6), (771, 356.2), 4.2), ('10', (764.6, 366), (771, 364.6), 4.2), ('ARM', (731, 382), (738, 380.6), 2.6), ('VENT', (742, 379.6), (750, 378), 2.6), ('SET', (754, 377), (760, 375.6), 2.6), ('F2', (766, 374.6), (771, 373.4), 2.6), ('CAL', (777, 371.6), (782, 370.4), 2.6), ('MIX', (787, 369.6), (792, 368.4), 2.6), ('OK', (796, 367.6), (800, 366.6), 2.6)): GLW.append(txr(st_, a, b, yk - .1, 1, CY, h))
    # tray: open box, rounded face with the key field
    F_ = [(737, 385), (846, 363), (854, 365), (858, 372), (857, 397), (850, 405), (738, 432), (730, 430), (728, 424), (728, 392)]; xs = [CAM.at_y(u, v, Y)[0] for u, v in F_]; zz = [CAM.at_y(u, v, Y)[1] for u, v in F_]; xl, xr, zt, zb = max(xs), min(xs), max(zz), min(zz); print('TRAY', round(xl, 1), round(xr, 1), round(zt, 1), round(zb, 1))
    t = yprism(tri(mx(cr(F_, 2, .25), Y)), 74, Y, G); cut(t, ibox(xl - 5, xr + 5, 200, zt - 26, zt + 40, K, .1)) if 0 else None; c = yprism([(xl - 4, zt + 20), (xl - 4, zt - 25), (xr + 5, zt - 25), (xr + 5, zt + 20)], 70, Y - 7, H); cut(t, c); p.append(bevel(t, 1.8, 3, 28))
    for i, (u, v) in enumerate(((745, 396.4), (767, 391), (780.4, 388), (793.4, 385.4), (806.6, 382), (819.6, 379.4), (832.6, 376.4))):                   # two rows of blue keys on a dark bed
        w = 15.6 if i in (0, 6) else 8.6
        for dv in (0, 27.4 - i * .55):
            a, b = u, v + dv; P = [(a, b - 1), (a + w, b - 1 - w * .22), (a + w, b + 7.4 - w * .22), (a, b + 7.4)]; p.append(pl([(a - 1.6, b - 2), (a + w + 1.4, b - 2.2 - w * .22), (a + w + 1.4, b + 9 - w * .22), (a - 1.6, b + 9)], Y + .35, 1.2, .2, B2, 1, .8)); k = pl(P, Y + 4.6, 5, 2.2, B, 1, 1.2); p.append(bevel(k, .6, 2, 30))
    p.append(pl([(744.6, 390.4), (747, 389.6), (747, 429), (744.6, 429.6)], Y + .5, 1.2, .2, B2, 1, .4)); p.append(pl([(848, 372), (856.6, 369.6), (856, 396.6), (848, 399)], Y + .5, 1.2, .3, M['ckb'], 1, .8)); p.append(pl([(806.6, 396), (810.6, 395), (810.6, 404), (806.6, 405)], Y + .4, 1, .1, M['ckb'], 1, .3))
    c = CAM.at_y(761.6, 411.6, Y); p.append(ycm(c[0], c[1], 3.0, 1, Y - 1, Y + 1.0, B2, 28)); GLB_.append(ycm(c[0], c[1], 2.1, 1, Y - 1, Y + 1.5, M['ebl'], 24)); c = CAM.at_y(834.6, 393, Y); GLB_.append(ycm(c[0], c[1], 1.3, 1, Y - 1, Y + .5, M['ebl'], 16))
    # hinge arms holding the tray to the chamber
    for x in (xl - 1.4, xr + 1.6): q = yprism([(x + 2, zt - 3), (x - 2, zt - 3), (x - 2, zt - 24), (x + 2, zt - 24)], 74, Y - 6, G); p.append(bevel(q, .6, 2, 30))
    # glowing marks on the leaning face beside the window
    for st_, a, b, h in (('EJECT', (764, 280), (770, 279), 5.0), ('40', (786, 316), (796, 314), 8.0), ('03 16', (782, 326), (800, 322), 7.0)): GLW.append(slt(st_, a, b, CY, h))
    for j in range(9):
        for i in range(4): a, b = 768 + j * 2.6 + i * 2.6, 287 + j * 3.6 - i * .55; GLW.append(slp([(a, b), (a + 1.5, b - .3), (a + 2.1, b + 1.1), (a + .6, b + 1.4)], -.2, .25, CY))
    return J('Console', p)
def build_frame():                                                                         # foregrip loop, arm block, slotted strip, bottom rail
    G, L, D, K, S2, H, B, C = M['gry'], M['lgr'], M['gyd'], M['blk'], M['stl2'], M['drk'], M['blu'], M['crb']; p = []; Y = 17.0
    P = [(398, 404), (590, 374), (601, 374), (601, 571), (540, 590), (520, 586), (502, 576), (488, 556), (469.6, 508), (456.6, 458), (451, 440), (441, 424), (424, 416.6), (398, 424)]; HL = [(494, 413), (500, 402), (520, 397.6), (560, 390.6), (567, 394), (569, 420), (568, 500), (562, 516), (551, 523), (541, 520.6), (536, 512)]
    o = cq(P, Y, Y, 4.6, G, r=1.4); o = cut(o, yprism(tri(mx(cr(HL, 2, .24), Y)), -90, 90, G)); o = soft(o, 1.8, 24); flare(o, HL, Y, 8, 8.5, G); o = tidy(o); p.append(o); T = tree(o)
    p.append(bevel(cq([(376, 407), (398, 403.6), (399, 425), (392, 428), (381, 424), (374, 415)], 15, 15, 3, H, r=1.4), .8, 2, 28))
    GP = [(464, 457.6), (471, 453), (479, 452), (486, 457), (512, 520), (513.6, 530), (508, 541), (498, 548.6), (491, 549.6)]
    for s in (1, -1):
        p.append(mat(tube_path('trm', [at3(x, s * (Y + .3), z) for x, z in mx(GP, Y)], 1.0, B, 8), B))
        for a, b, c_, d_, e, f in ((466, 459, 481, 455.6, 484, 462), (470, 478, 488, 473, 491, 484), (478, 502, 497, 496.6, 501, 508), (484, 526, 505, 519, 510, 531)): pass
        for Q in ([(462, 460), (478, 455), (482, 458), (479, 465), (466, 471)], [(468, 480), (484, 473), (490, 478), (489, 487), (474, 495)], [(476, 502), (494, 495.6), (500, 502), (498, 511), (484, 518)], [(484, 526), (503, 518.6), (510, 527), (505, 538), (494, 545)]): q = pl(Q, Y + 1.6, 3, 1.0, M['rub'], s, 1.2); p.append(bevel(q, .5, 2, 28)); p.append(tread(Q, Y + 1.6, s, M['rub'], 2.6, .65))
        for i, tt in enumerate(('DO NOT DROP', 'KEEP DRY', 'SOFT LOAD ONLY')): p.append(txr(tt, (452 + i, 400.6 + i * 4), (479, 396.4 + i * 4), Y + .15, s, M['bed'], 2.4))
        bolt(511.6, 570.6, Y, 5.4, s, p); q = lnC(T, [(530, 586), (531, 572), (524, 560), (512, 557)], s, K, .8, .0, 3); addp(p, q); addp(p, lnC(T, [(400, 407), (588, 377)], s, L, .3, .0, 6), lnC(T, [(530, 540), (560, 543), (600, 534)], s, K, .5, .0, 3))
    F = [(462, 455), (480, 510), (493, 551)]                                               # rubber wrap round the front strap: four finger ribs
    for a, b in (((464, 461), (468, 474)), ((470, 481), (476, 497)), ((478, 503), (485, 520)), ((486, 526), (494, 546))):
        q = cq([(a[0] - 8.4, a[1] + 1), (a[0] + 6, a[1] - 2), (b[0] + 6, b[1] - 2), (b[0] - 8.0, b[1] + 1), ((a[0] + b[0]) / 2 - 10.6, (a[1] + b[1]) / 2)], Y + .6, Y + .6, 3.4, M['rub'], r=1.4); p.append(bevel(q, 1.0, 2, 26))
    # arm block that carries the chamber box
    a = xprism(hs([(20, 30), (30, 24), (44, 3), (44, -26), (30, -48), (16, -52)]), XF + 24, XF - 2, G); p.append(bevel(a, 1.6, 2, 28)); a = xprism(hs([(20, 28), (40, 3), (43, -24), (28, -50), (16, -56), (16, -30)]), XF + 30, XF + 20, K); p.append(bevel(a, 1.4, 2, 28))
    a = xprism(hs([(17, -40), (27, -52), (27, -156), (20, -164), (12, -166)]), XF + 26, XF - 2, G); p.append(bevel(a, 1.2, 2, 28))
    for s in (1, -1):
        c = CAM.at_y(615, 321, 44.4); p += [ycm(c[0], c[1], 3.6, s, 42, 44.6, K, 28), ycm(c[0], c[1], 2.4, s, 42, 45.0, S2, 28)]
        q = pl([(593, 422), (600, 427), (600, 457), (595, 461)], 27.6, 1.2, .3, M['bl2'], s, .6); p.append(q)
        for i in range(7): p.append(pl([(597.4, 430 + i * 3.8), (599.2, 429.6 + i * 3.8), (599.2, 431.4 + i * 3.8), (597.4, 431.8 + i * 3.8)], 28, .8, .1, M['wht'], s, .1))
    # bottom rail with its polished groove
    R = [(600, 536), (672, 507), (736, 487), (757, 490), (764, 497), (765, 522), (600, 566)]; o = cq(R, 19, 19, 4.4, D, r=1.4); o = soft(o, 1.4, 24); p.append(o); T = tree(o)
    p.append(bevel(cq([(601, 560), (770, 514), (770, 521), (601, 568)], 14, 14, 2, H, r=1), .5, 2, 28)); p.append(bevel(cq([(764, 494), (777, 490.6), (777, 513), (764, 517)], 18.4, 18.4, 3, G, r=1), .6, 2, 28))
    for s in (1, -1):
        q = pl([(655, 521), (750, 492), (757, 494), (752, 497.6), (655, 525.6)], 19.7, 2, .8, M['stl2'], s, .6); p.append(bevel(q, .4, 2, 30)); bolt(771.6, 505, 18.4, 3.0, s, p); bolt(608, 552, 19, 3.6, s, p); bolt(627, 545.6, 19, 3.6, s, p)
    p.append(bevel(cq([(750, 498), (802, 483), (802, 504), (750, 518)], 12.5, 12.5, 2.4, K, r=1), .5, 2, 28)); return J('Frame', p)
def build_trigger(): return J('Trigger', [bevel(cq([(817, 411), (828, 409), (829, 428), (826, 446), (820, 452), (814, 450), (819, 438), (820, 424)], 5, 5, 1.6, M['stl2'], r=1.4), .8, 3, 28)])
def build_optic():                                                                         # low projector block, front loop, side dial badge; throws the ranging screen
    G, L, D, K, S2, H, B, W = M['gry'], M['lgr'], M['gyd'], M['blk'], M['stl2'], M['drk'], M['blu'], M['wht']; p = []; Y = 15.0
    o = cq([(785, 217), (799, 204), (803, 200), (836, 193), (841, 194), (847, 208), (848, 219), (842, 222), (787, 229)], Y, Y, 2.6, G, r=1.4); cut(o, cq([(770, 190), (812, 184), (812, 206), (770, 214)], 8.5, 8.5, .5, K, r=.6)); p.append(bevel(o, .7, 2, 28)); p.append(bevel(cq([(742, 219), (788, 213), (789, 232), (743, 240)], Y - 1.4, Y - 1.4, 2.2, D, r=1), .6, 2, 28)); p.append(bevel(cq([(756, 215), (788, 211), (788, 218), (758, 221)], 10, 10, 2, H, r=1), .5, 2, 28))
    x = lambda u: Xp(u, 229, 12); zc = Zp(735, 236, 14); q = lx(0, zc, [(x(732), 11.6), (x(732), 15.4), (x(734), 16.4), (x(741), 16.4), (x(743), 15.4), (x(743), 11.6)], G, 72); p.append(bevel(q, .5, 2, 28)); p.append(bevel(cq([(706, 236), (728, 228), (728, 243), (706, 246)], 9, 9, 2, D, r=1.4), .5, 2, 28)); p.append(bevel(cq([(700, 239), (744, 232), (745, 247), (702, 253)], 12.6, 12.6, 2.4, H, r=1), .5, 2, 28))
    q = lx(0, zc, [(x(734), 0), (x(734), 12), (x(741), 12), (x(741), 0)], M['tdk'], 48); p.append(q)
    for s in (1, -1):
        c = CAM.at_y(804, 210.6, Y); V = lambda r, a: (c[0] + r * math.cos(a), c[1] + r * math.sin(a)); ring = [V(6.8, i * math.pi / 20) for i in range(40)] + [V(5.9, -i * math.pi / 20) for i in range(41)]
        for k in range(36): a, b = k * math.pi / 18, (k + 1) * math.pi / 18; p.append(yprism([V(6.8, a), V(6.8, b), V(5.8, b), V(5.8, a)], *((Y - .3, Y + .15) if s > 0 else (-Y - .15, .3 - Y)), W))
        for k in range(6): a = k * math.pi / 3; p.append(yprism([V(5.2, a - .2), V(5.2, a + .2), V(2.6, a + .16), V(2.6, a - .16)], *((Y - .3, Y + .15) if s > 0 else (-Y - .15, .3 - Y)), W))
        p.append(ycm(c[0], c[1], 1.4, s, Y - .3, Y + .15, W, 20)); bolt(836.6, 200.6, Y, 2.8, s, p); addp(p, lnC(tree(o), [(787, 226.6), (846, 218.6)], s, M['bed'], .5, .0, 3))
        p.append(bevel(pl([(850, 206), (854, 206), (854, 222), (850, 222)], 11, 4, .6, S2, s, .6), .3, 1, 30))
    GPN.append(slab_([(764, 209), (775, 195), (812, 189.6), (817, 194), (802, 203), (788, 214)], 8.2, M['lens']))
    xs = -446.0; a = lambda u, v: CAM.at_x(u, v, xs); yl_, yr_ = a(694, 150)[0], a(779.6, 150)[0]; W_ = (yr_ - yl_) / 2; zt = (a(700, 117)[1] + a(772, 121)[1]) / 2; zb = (a(700, 191)[1] + a(772, 197)[1]) / 2; c = a(735.5, 156.5)[1]; OPX['c'] = (0.0, c); OPX['x'] = xs; print('SCREEN W', round(W_, 1), 'y', round(yl_, 1), round(yr_, 1), 'z', round(zt, 1), round(zb, 1), 'cross', round(c, 1))
    out = [(W_, zt - 7), (W_ - 5, zt), (-W_ + 5, zt), (-W_, zt - 7), (-W_, zb + 7), (-W_ + 5, zb), (W_ - 5, zb), (W_, zb + 7)]; GPN.append(xprism(out, xs + .4, xs - .4, M['lens'])); CY = M['cyn']
    def bar(P, Q, w): dy, dz = Q[0] - P[0], Q[1] - P[1]; L_ = math.hypot(dy, dz); ny, nz = -dz / L_ * w / 2, dy / L_ * w / 2; GLW.append(xprism([(P[0] + ny, P[1] + nz), (Q[0] + ny, Q[1] + nz), (Q[0] - ny, Q[1] - nz), (P[0] - ny, P[1] - nz)], xs + .8, xs - .8, CY))
    for s in (1, -1):
        bar((s * W_, zt - 7), (s * (W_ - 5), zt), 1.0); bar((s * (W_ - 5), zt), (s * (W_ - 22), zt), 1.0); bar((s * W_, zt - 7), (s * W_, c + 3), 1.0); bar((s * W_, c - 8), (s * W_, zb + 7), .8); bar((s * W_, zb + 7), (s * (W_ - 5), zb), .8); bar((s * (W_ - 5), zb), (s * (W_ - 18), zb), .8)
        for k in (1, 2, 3): bar((s * k * W_ * .27, zt - 4), (s * k * W_ * .27, c - 3), .45)
        for k in range(2, 17): bar((s * k * W_ * .056, c - (1.8 if k % 4 == 0 else 1.1)), (s * k * W_ * .056, c + (1.8 if k % 4 == 0 else 1.1)), .4)
        bar((s * W_ * .92, c), (s * 4, c), .5)
    for z in (zt - (zt - c) * .28, zt - (zt - c) * .64): bar((-W_ * .92, z), (W_ * .92, z), .45)
    for i in range(5): bar((0, c + 4 + i * 7), (0, c + 8.4 + i * 7), .8) if c + 8.4 + i * 7 < zt else None
    for i, w in enumerate((4.6, 4, 6, 4, 7, 3.6)): z = c - 5 - i * 6; bar((-w, z), (w, z), .9) if z > zb + 2 else None
    bar((0, c - 3), (0, zb + 4), .5); bar((-1.0, c), (1.0, c), 2.0)
    return J('Optic', p)
def slab_(P, w, m): return yprism(tri(mx(P, w)), -w, w, m)
def build_stock():
    O_, O2, G, L, D, K, S2, H, W, C, B, B2 = M['org'], M['or2'], M['gry'], M['lgr'], M['gyd'], M['blk'], M['stl2'], M['drk'], M['wht'], M['crb'], M['blu'], M['bl2']; p = []; Y = 17.0; YU = 21.5
    # lower orange body: grip, thumbhole, belly
    HL = [(866, 341), (878, 337), (896, 334.6), (900, 343), (899, 354), (892, 368), (882, 378), (872, 381), (865, 374), (862, 360), (862, 346)]
    P = [(812, 336), (850, 327), (1024, 299), (1024, 338), (985, 386), (946, 430), (895, 463), (858, 492), (778, 514), (778, 491), (836, 475), (847, 468), (852, 456), (846, 414), (836, 402), (812, 402)]
    o = cq(P, Y, Y, 5.4, O_, r=1.6); o = cut(o, yprism(tri(mx(cr(HL, 2, .24), Y)), -90, 90, O_)); o0 = _dup2(o); o = soft(o, 3.0, 22); flare(o, HL, Y, 10, 7, O_)
    for Q in ([(948, 388), (960, 374), (968, 394), (957, 407)], [(964, 370), (974, 354), (983, 375), (972, 388)]): pocket(o, Q, Y, 5, K)
    o = tidy(o); p.append(o); T = tree(o)
    # upper orange body with its inset panel
    u = cq([(850, 316), (880, 262), (940, 249), (988, 240), (995, 243), (998, 254), (996, 282), (988, 297), (960, 304), (850, 327)], YU, YU, 6.0, O_, r=1.8); u0 = _dup2(u); u = soft(u, 2.4, 24); p.append(u); Tu = tree(u)
    for Q in ([(942, 249), (958, 246), (936, 303.6), (920, 307)],): p.append(decal(u0, Q, YU, W, .25))
    p.append(decal(o0, [(911, 311), (927, 308), (923, 316), (906, 320.6)], Y, W, .25)); [bpy.data.objects.remove(q) for q in (o0, u0)]
    for s in (1, -1):
        q = pl([(884, 268), (928, 257.6), (930.6, 262), (929, 274), (920, 304), (866, 315)], YU + .9, 3, 1.4, O2, s, 1.4); p.append(bevel(q, .6, 2, 28)); addp(p, lnC(T, [(852, 332), (1022, 303)], s, K, 1.0, .0, 6), lnC(T, [(818, 343), (1022, 308)], s, O2, .5, .0, 6))
        # grip strap, belly mesh wedge, windows
        q = pl([(848, 409), (858, 405), (866, 406), (877, 460), (876, 468), (868, 476), (861, 473)], Y + 1.2, 3, 1.2, C, s, 1.2); p.append(bevel(q, .5, 2, 28)); p.append(tread([(850, 411), (864, 407.6), (875, 461), (868, 473), (862, 471)], Y + 1.2, s, C, 2.7, .7))
        q = pl([(955, 423), (1008, 352), (1014, 356), (1015, 382), (1010, 392), (958, 424)], Y + .9, 4, 1.4, D, s, 1.0); p.append(bevel(q, .5, 2, 28)); p.append(tread([(964, 416), (1005, 359), (1012, 362), (1011, 384)], Y + .9, s, C, 2.7, .7))
        q = pl([(995, 314.6), (1019, 309), (1018, 337), (993.6, 343)], Y + 1.4, 3, 1.0, H, s, 1.4); p.append(bevel(q, .5, 2, 28)); q = pl([(998, 317.6), (1016, 313.4), (1015.4, 334), (997, 338.6)], Y + 1.7, 2, .4, D, s, .8); p.append(q); q = CAM.at_y(1009.6, 332, Y + 1.8); p.append(ycm(q[0], q[1], 2.4, s, Y, Y + 2.4, M['ckb'], 24))
        for a, b in (((999, 322), (1006, 320.4)), ((999, 327), (1003, 326)), ((1007, 323.6), (1014, 322))): addp(p, lnC(T, [a, b], s, M['bed'], .5, .0, 2)) if 0 else p.append(mat(tube_path('ck', [at3(CAM.at_y(*c, Y + 1.8)[0], s * (Y + 1.8), CAM.at_y(*c, Y + 1.8)[1]) for c in (a, b)], .4, M['bed'], 6), M['bed']))
        for Q in ([(948, 388), (960, 374), (968, 394), (957, 407)], [(964, 370), (974, 354), (983, 375), (972, 388)]): p.append(rim(Q + Q[:1], Y + .1, s, M['shl'], .55))
        p.append(txr('CHECK', (946, 395), (955, 409), Y, s, K, 3.0)); p.append(txr('LOADED', (975, 351), (987, 370), Y, s, K, 3.0))
        q = pl([(873, 474), (897, 459), (900, 460), (880, 473.6)], Y + .5, 2, .5, O2, s, .5); p.append(q); bolt(877, 473, Y - 1, 3, s, p)
        # rear grey corner plate
        q = pl([(1009, 224), (1027, 213), (1028.6, 284), (995, 291), (993, 285), (1000, 254)], Y + 2.6, 5, 1.2, G, s, 1.0); p.append(bevel(q, .5, 2, 28)); q = pl([(990, 292), (1028, 283.6), (1028, 297), (976, 306)], Y + 3.0, 5, 1.2, D, s, .8); p.append(bevel(q, .5, 2, 28)); bolt(1023.6, 291, Y + 3.0, 2.6, s, p); p.append(txr('BB-40', (1010, 278), (1026, 275), Y + 2.6, s, M['bed'], 5.0))
        # control pod: recessed pill with a key pad, two lit buttons, dial
        q = pl([(797, 281), (866, 269), (875, 271), (881, 279), (881, 292), (876, 301), (868, 305), (797, 322)], YU + 3.4, 8, 2.0, D, s, 1.6); p.append(bevel(q, .8, 2, 28)); q = pl([(799, 285), (866, 273), (873, 275), (877, 282), (877, 290), (872, 298), (866, 301), (799, 315)], YU + 3.9, 2, .5, H, s, 1.4); p.append(bevel(q, .3, 2, 28)); Yp = YU + 4.0
        q = pl([(798, 288), (816, 284.6), (816, 310), (799, 314)], Yp + .1, 1, .1, M['tdk'], s, .4); p.append(q)
        for i in range(4):
            for j in range(4): a, b = 800 + i * 4.0, 291 + j * 5.6 - i * .75; GLW.append(pl([(a, b), (a + 2.6, b - .5), (a + 2.6, b + 3), (a, b + 3.5)], Yp + .3, .4, .05, M['cyn'], s, .3))
        for v in (289.4, 304.8): q = pl([(824, v - 3.4), (833, v - 5), (833.4, v + 3), (824, v + 4.8)], Yp + .4, 2, .4, H, s, 1); p.append(q); GLB_.append(pl([(825, v - 2.2), (832, v - 3.6), (832.4, v + 2), (825, v + 3.4)], Yp + 1.2, 2, .4, M['ebl'], s, .8))
        c = CAM.at_y(846.4, 293.4, Yp); p.append(ycm(c[0], c[1], 8.4, s, Yp - 1, Yp + 1.0, S2, 56)); p.append(ycm(c[0], c[1], 7.4, s, Yp - 1, Yp + 1.2, K, 56)); p.append(ycm(c[0], c[1], 6.4, s, Yp - 1, Yp + 2.2, G, 56)); GLW.append(txr('FUZE', (857.6, 292), (870, 289.4), Yp + .1, s, M['cyn'], 3.6))
        q = pl([(797, 319), (842, 311), (842, 319), (797, 328)], YU + 1.4, 4, 1.2, L, s, .8); p.append(bevel(q, .5, 2, 28)); q = pl([(842, 311), (861, 307.4), (858, 316), (842, 319)], YU + 1.5, 4, 1.2, B, s, .8); p.append(bevel(q, .5, 2, 28))
    c = cq([(850, 262), (892, 240), (1021, 217), (1026, 306), (850, 334)], 14.5, 14.5, 2, K, r=1); p.append(c); c = cq([(792, 262), (872, 262), (880, 300), (850, 326), (806, 336), (792, 332)], 19, 19, 3, H, r=1); p.append(bevel(c, .8, 2, 28)); p.append(bevel(cq([(806, 332), (818, 330), (826, 352), (832, 366), (830, 414), (808, 416)], 13, 13, 3, H, r=1.4), .8, 2, 28)); p.append(bevel(cq([(830, 360), (846, 354), (856, 358), (860, 368), (850, 372), (834, 372)], 15.6, 15.6, 3, C, r=1.4), .8, 2, 28))
    return J('Stock', p)
def build_top():                                                                           # long blue cheek rail, tube, hinge ring
    B, B2, K, S2, D, W = M['blu'], M['bl2'], M['blk'], M['stl2'], M['gyd'], M['wht']; p = []; Y = 21.0
    o = cq([(860, 224), (930, 214.6), (1014, 203), (1021, 206), (1024, 212), (1023, 222), (1018, 227.6), (892, 247), (890, 258), (868, 266), (864, 240)], Y, Y, 6.4, B, r=1.8); o0 = _dup2(o); o = soft(o, 2.6, 22); p.append(o); p.append(decal(o0, [(935, 219.6), (952, 217), (956, 238), (940, 241)], Y, W, .25)); p.append(decal(o0, mv([(934, 213), (950, 211), (952, 217), (935, 219.6)], 15, Y), Y, W, .25)); bpy.data.objects.remove(o0)
    A, E = CAM.at_y(868, 221, 8), CAM.at_y(1022, 209, 8); a, b = at3(A[0], 0, A[1]), at3(E[0], 0, E[1]); p.append(bevel(lathe3(a, b, [(0, 0), (0, 11.4), (.14, 11.4), (.15, 12.4), (.94, 12.4), (.97, 11.4), (1, 9), (1, 0)], B2, 64), .4, 2, 28))
    for s in (1, -1): A, E = CAM.at_y(893, 216, 11), CAM.at_y(1012, 206, 11); p.append(lathe3(at3(A[0], s * 8, A[1] + 1), at3(E[0], s * 8, E[1] + 1), [(0, 0), (0, 3.0), (.02, 3.6), (.98, 3.6), (1, 3), (1, 0)], B, 24)); bolt(864, 222.6, 15.4, 3.6, s, p)
    x = lambda u: Xp(u, 214, 14); zc = Zp(860, 219, 14); p.append(bevel(lx(0, zc, [(x(846), 0), (x(846), 13.4), (x(849), 15.4), (x(856), 15.8), (x(866), 15.8), (x(869), 14.4), (x(869), 0)], B, 72), .5, 2, 28)); p.append(lx(0, zc, [(x(843), 0), (x(843), 12.4), (x(847), 12.4), (x(847), 0)], K, 56))
    return J('Top', p)
def build_butt():
    B, B2, D, K, H = M['blu'], M['bl2'], M['pad'], M['blk'], M['drk']; p = []; Y = 14.6
    P0_ = [(1032, 200), (1043, 203), (1051, 211), (1055.4, 224), (1055, 244), (1053, 262), (1045, 370), (1041, 385), (1034, 391.6), (1026, 392), (1032, 384), (1035, 372), (1046, 262), (1047, 232), (1044, 217), (1036, 207)]
    o = cq(cr([(1020, 199), (1040, 202), (1051, 211), (1055.4, 226), (1053, 264), (1045, 370), (1041, 385), (1033, 391.6), (1012, 392), (1006, 388), (1018, 370), (1026, 340), (1026, 230), (1016, 206)], 2, .2), Y, Y, 4.2, D, r=1.4); o = soft(o, 2.0, 24); p.append(o)
    for off, m, y in ((0, B, Y + 1.6), (6.4, B2, Y + 1.0)):                                     # two blue bands following the rounded edge
        for s in (1, -1):
            C_ = [(1018 + off, 207), (1028 + off, 213), (1033 + off, 226), (1033 + off, 260), (1025 + off * .9, 366), (1018 + off * .9, 382), (1008 + off, 388)]; p.append(mat(tube_path('bnd', [at3(x, s * (y - 1.6), z) for x, z in mx(smoothp(C_, 5) if 0 else C_, Y)], 2.7, m, 12), m))
        q = CAM.at_y(1018 + off, 205, Y); 
    for s in (1, -1):
        for i in range(8): u, v = 1050.6 - i * 1.15, 236 + i * 17.4; q = pl([(u - 2, v), (u + 2.2, v - 1), (u + 1.4, v + 9.4), (u - 2.8, v + 10.6)], Y + .5, 1.4, .3, K, s, .6); p.append(q)
    p.append(bevel(cq([(1012, 388), (1026, 372), (1032, 376), (1030, 390), (1016, 392)], Y + .6, Y + .6, 3, H, r=1.2), .7, 2, 28)); return J('Butt', p)
def build_all():
    materials(); global normals
    W_ = lambda n, a, b, sd, **k: wornH('bbx_' + n, a, b, **{**dict(metal=.8, rough=.42, wear='#b8b6ae', edge=1.0, scratch=.35, dirt=.35, patch=.05, pits=.12, rust=0), **k}, seed=sd)
    for i, (n, a, b, k) in enumerate((('blu', '#3c5b9c', '#34508b', dict(metal=.35, rough=.42, wear='#7f9cd4', scratch=.12)), ('bl2', '#182c5c', '#132450', dict(metal=.35, rough=.46, wear='#4a66a8', scratch=.1)), ('ble', '#8fb0e6', '#7a9cd6', dict(metal=.3, rough=.4, dirt=0, patch=0)), ('gry', '#77776f', '#6a6a63', dict(metal=.8, rough=.42)), ('lgr', '#a3a19a', '#94928b', dict(metal=.8, rough=.4, wear='#d2d0c8')), ('she', '#a5a5aa', '#97979c', dict(metal=.45, rough=.4, wear='#dadade')), ('gyd', '#4a4b48', '#40413f', dict(wear='#7c7b74')), ('drk', '#262726', '#202120', dict(metal=.6, rough=.5, wear='#5f605c')), ('stl2', '#8f9196', '#7f8186', dict(metal=.92, rough=.32, wear='#dedfe2')), ('slt', '#504e4a', '#454440', dict(metal=.85, rough=.36)), ('org', '#aa621e', '#985619', dict(metal=.15, rough=.44, wear='#dc9a5c', scratch=.15)), ('or2', '#bb7026', '#a96320', dict(metal=.15, rough=.42, wear='#e2a468', scratch=.15)), ('shl', '#d08a3a', '#bd7a30', dict(metal=.5, rough=.36, wear='#f2c27c', scratch=.2)), ('sh2', '#8a5820', '#744a1a', {}), ('wht', '#e2e3e4', '#d2d3d5', dict(metal=.05, rough=.5, wear='#97a0ac', scratch=.3, patch=.04)), ('bed', '#c4c2ba', '#b0aea6', dict(rough=.4, dirt=.2, patch=0)), ('crb', '#3a3b3a', '#323332', dict(metal=.2, rough=.6, wear='#6e6f6c')), ('msh', '#1c1d1d', '#171818', dict(metal=.2, rough=.7, scratch=0)), ('rub', '#2f302e', '#282927', dict(metal=.05, rough=.66, wear='#666762')), ('pad', '#2f302f', '#282928', dict(metal=.05, rough=.66, wear='#575856')), ('tea', '#5fcfc6', '#4bbab2', dict(metal=.2, rough=.3, wear='#c4fff8', scratch=.1)), ('tdk', '#0b2e2e', '#082626', dict(metal=.1, rough=.4, scratch=0, wear='#1c5a58')), ('ckb', '#2f7ea6', '#286d91', dict(metal=.3, rough=.4, wear='#7cc0dc')), ('blk', '#111212', '#0d0e0e', dict(metal=0, rough=.9, wear='#2a2b2c', edge=.2, scratch=0)))): M[n] = W_(n, a, b, 99140 + i, **k)
    energy('cyn', '#38e6dc', 1.0); energy('ebl', '#2f86ff', 1.0); M['lens'] = simple('bbx_frs_gls', '#a4ece8', rough=.05); M['pin'] = M['dk'] = M['gyd']; O = {}; [L.clear() for L in (GLW, GPN, GLB_, GDR)]
    for n, f in (('Barrel', build_barrel), ('Ridge', build_ridge), ('Module', build_module), ('Console', build_console), ('Magazine', build_magazine), ('Frame', build_frame), ('Trigger', build_trigger), ('Optic', build_optic), ('Stock', build_stock), ('Top', build_top), ('Butt', build_butt)): O[n] = tryf(f, n); O[n].name = n; print('PART', n, len(O[n].data.polygons))
    for n, k in (('GlowCyan', GLW), ('GlowBlue', GLB_), ('OpticGlass', GPN), ('OpticGlassDrum', GDR)):
        if k: O[n] = join(n, [q for q in k if q]); O[n].name = n
    for o in O.values():
        b_ = bmesh.new(); b_.from_mesh(o.data); ng = [f for f in b_.faces if len(f.verts) > 4]
        if ng: bmesh.ops.triangulate(b_, faces=ng, quad_method='BEAUTY', ngon_method='EAR_CLIP')
        bmesh.ops.delete(b_, geom=[f for f in b_.faces if f.calc_area() < 1e-12], context='FACES'); b_.to_mesh(o.data); b_.free()
    pr = lambda n, px, py, y=0: print(n, round(Xp(px, py, y), 1), round(Zp(px, py, y), 1)); pr('GRIP', 860, 440); pr('TRIG', 822, 430); pr('FORE', 482, 505); print('SIGHT', round(float(OPX.get('x', 0)), 1), round(float(OPX.get('c', (0, 0))[1]), 1)); tri_report(O)
    return finish(O, 'BABY BOUNCER', {}, {'Trigger': at3(Xp(822, 412), 0, Zp(822, 412)), 'Magazine': at3((XB + XR) / 2, 58, -4), 'OpticGlassDrum': at3((XB + XR) / 2, 58, -4)})
_nrm0 = normals
def normals(o, *a, **k): return _nrm0(o, 32)
